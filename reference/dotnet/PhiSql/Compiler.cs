// Copyright 2026 Philterd, LLC.
//
// Licensed under the Apache License, Version 2.0 (the "License");
// you may not use this file except in compliance with the License.
// You may obtain a copy of the License at
//
//     http://www.apache.org/licenses/LICENSE-2.0
//
// Unless required by applicable law or agreed to in writing, software
// distributed under the License is distributed on an "AS IS" BASIS,
// WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
// See the License for the specific language governing permissions and
// limitations under the License.

using System.Globalization;
using System.Text.Encodings.Web;
using System.Text.Json;
using System.Text.Json.Nodes;
using System.Text.Json.Serialization.Metadata;
using Philterd.PhiSql.Ast;

namespace Philterd.PhiSql;

/// <summary>
/// Result of compiling a PhiSQL document. <see cref="PolicyName"/> is the name
/// from the POLICY declaration (or the filename basename); <see cref="Description"/>
/// is the DESCRIPTION text; <see cref="PolicyJson"/> is the compiled Phileas JSON.
/// <see cref="Warnings"/> lists problems that do not stop compilation, such as a
/// WHERE clause that not every Phileas runtime can evaluate yet.
/// </summary>
public sealed class CompileResult
{
    private static readonly JsonSerializerOptions Pretty = new()
    {
        WriteIndented = true,
        Encoder = JavaScriptEncoder.UnsafeRelaxedJsonEscaping,
        // Required when a custom options instance serializes the JsonValue<T>
        // instances we build for array elements (e.g. string lists).
        TypeInfoResolver = new DefaultJsonTypeInfoResolver(),
    };

    public CompileResult(string? policyName, string? description, JsonObject policyJson)
        : this(policyName, description, policyJson, Array.Empty<string>())
    {
    }

    public CompileResult(string? policyName, string? description, JsonObject policyJson,
        IReadOnlyList<string> warnings)
    {
        PolicyName = policyName;
        Description = description;
        PolicyJson = policyJson;
        Warnings = warnings.ToArray();
    }

    public string? PolicyName { get; }
    public string? Description { get; }
    public JsonObject PolicyJson { get; }

    /// <summary>The compile warnings, in the order found; empty when there are none.</summary>
    public IReadOnlyList<string> Warnings { get; }

    /// <summary>Returns the policy JSON as a pretty-printed string.</summary>
    public string ToJsonString() => PolicyJson.ToJsonString(Pretty);
}

/// <summary>
/// Compiles a parsed PhiSQL document into a Phileas JSON policy, driven by the
/// <see cref="Catalog"/>. A direct port of the Java and Python reference
/// compilers. Discovery statements parse but are not translated: each one is
/// skipped with a compile warning that names it and its line, and a script with
/// nothing but discovery statements (and an optional POLICY declaration) is a
/// compile error, since it has no redaction policy to produce.
/// </summary>
public sealed class Compiler
{
    private static readonly HashSet<string> SensitivityLevels = new(StringComparer.Ordinal)
        { "auto", "off", "low", "medium", "high" };

    private static readonly Dictionary<string, string> ConfigBlocks = new(StringComparer.Ordinal)
    {
        ["SPLITTING"] = "splitting",
        ["PDF"] = "pdf",
        ["POSTFILTERS"] = "postFilters",
        ["ANALYSIS"] = "analysis",
    };

    // config.splitting.method values in the schema enum; "character" is an alias for "characters".
    private static readonly string[] SplitMethods = { "newline", "width", "characters", "character" };

    private readonly Catalog _catalog;

    public Compiler() : this(Catalog.LoadDefault()) { }

    /// <summary>Properties of each strategy $def in the bundled schema, for checking the names and values of arguments.</summary>
    private readonly IReadOnlyDictionary<string, JsonObject> _strategyProperties;

    /// <summary>Strategy enums the bundled schema allows for each filter with its own strategy $def.</summary>
    private readonly Dictionary<string, HashSet<string>> _fieldStrategyEnums = new(StringComparer.Ordinal);

    /// <summary>Generator types the bundled schema allows.</summary>
    private readonly List<string> _generatorTypes;

    /// <summary>The bundled schema's $defs, parsed once: the schema is a fixed resource.</summary>
    private static readonly Lazy<JsonObject?> SchemaDefs =
        new(() => PolicySchema.GetSchemaJson()["$defs"] as JsonObject);

    // The schema definition of the strategies on a filter: the definition for the filter's
    // identifiers key here, or the base definition for every other filter.
    private const string BaseStrategyDef = "baseFilterStrategy";
    private static readonly Dictionary<string, string> FieldStrategyDefs = new(StringComparer.Ordinal)
    {
        ["date"] = "dateFilterStrategy",
        ["zipCode"] = "zipCodeFilterStrategy",
    };

    public Compiler(Catalog catalog)
    {
        _catalog = catalog;
        JsonObject? defs = SchemaDefs.Value;
        var properties = new Dictionary<string, JsonObject>(StringComparer.Ordinal);
        foreach (string def in FieldStrategyDefs.Values.Append(BaseStrategyDef))
        {
            properties[def] = defs?[def]?["properties"] as JsonObject ?? new JsonObject();
        }
        _strategyProperties = properties;
        foreach ((string field, string def) in FieldStrategyDefs)
        {
            var allowed = defs?[def]?["properties"]?["strategy"]?["enum"] as JsonArray;
            _fieldStrategyEnums[field] = (allowed ?? []).Select(e => e!.GetValue<string>()).ToHashSet(StringComparer.Ordinal);
        }
        var types = defs?["generator"]?["properties"]?["type"]?["enum"] as JsonArray;
        _generatorTypes = (types ?? []).Select(e => e!.GetValue<string>()).ToList();
    }

    // --- Public entry points -------------------------------------------------

    /// <summary>Compiles PhiSQL from a string.</summary>
    public CompileResult Compile(string source, string? expectedName = null) =>
        CompileDocument(Parser.Parse(source), expectedName);

    /// <summary>
    /// Compiles PhiSQL from a file. The policy name is the file's basename; a
    /// POLICY declaration, if present, must match it after hyphen/underscore
    /// normalization.
    /// </summary>
    public CompileResult CompileFile(string path)
    {
        string source = File.ReadAllText(path);
        return CompileDocument(Parser.Parse(source), BasenameWithoutExtension(path));
    }

    public CompileResult CompileDocument(Document document, string? expectedName = null)
    {
        var policyJson = new JsonObject();
        var identifiers = new JsonObject();
        policyJson["identifiers"] = identifiers;

        string? declaredName = null;
        string? description = null;
        var skippedDiscovery = new List<string>();

        foreach (IStatement stmt in document.Statements)
        {
            switch (stmt)
            {
                case PolicyDecl p:
                    declaredName = p.PolicyName;
                    if (p.DescriptionRaw is not null) description = Unquote(p.DescriptionRaw);
                    break;
                case RedactStmt r: CompileRedact(r, identifiers); break;
                case DeidentifyStmt d: CompileDeidentify(d, identifiers); break;
                case IgnoreStmt ig: CompileIgnore(ig, identifiers, policyJson); break;
                case DefineIdentifierStmt di: CompileDefineIdentifier(di, identifiers); break;
                case DefineDictionaryStmt dd: CompileDefineDictionary(dd, identifiers); break;
                case DefineSectionStmt ds: CompileDefineSection(ds, identifiers); break;
                case DefineGeneratorStmt dg: CompileDefineGenerator(dg, policyJson); break;
                case DefineClassifierStmt dc: CompileDefineClassifier(dc, policyJson); break;
                case DetectStmt det: CompileDetect(det, identifiers); break;
                case ConfigureStmt c: CompileConfigure(c, policyJson); break;
                case DiscoveryStmt disc: skippedDiscovery.Add(DescribeDiscovery(disc)); break;
            }
        }

        if (skippedDiscovery.Count > 0
            && document.Statements.All(s => s is PolicyDecl or DiscoveryStmt))
        {
            throw new CompileException("The script has only discovery statements ("
                + string.Join(", ", skippedDiscovery) + "), and discovery statements are not "
                + "compiled to a redaction policy yet.");
        }

        string? policyName = ResolvePolicyName(expectedName, declaredName);
        IReadOnlySet<string> dateOnly = _catalog.DateOnlyStrategyEnums();
        IReadOnlySet<string> zipCodeOnly = _catalog.ZipCodeOnlyStrategyEnums();
        EnforceEntityOnlyStrategies(policyJson, dateOnly, "DATE", "date", "date-only");
        EnforceEntityOnlyStrategies(policyJson, zipCodeOnly, "ZIP_CODE", "zipCode", "ZIP code-only");
        EnforceFieldStrategies(policyJson);
        CheckStrategyArguments(document);
        // Strategy enum -> kind, for the strategies a whole-column rule cannot use.
        var restricted = new Dictionary<string, string>(StringComparer.Ordinal);
        foreach (string e in dateOnly) restricted[e] = "date-only";
        foreach (string e in zipCodeOnly) restricted[e] = "ZIP code-only";
        var columnStrategies = new HashSet<string>(_catalog.StrategyEnums());
        columnStrategies.ExceptWith(restricted.Keys);
        ValidateTabular(policyJson, columnStrategies, restricted, _strategyProperties[BaseStrategyDef]);
        ValidateShiftKeys(policyJson, SchemaDefs.Value?["dateShiftKey"]?["properties"] as JsonObject ?? new JsonObject());
        ValidateHmacFields(policyJson);
        ValidateClassifications(policyJson);

        // DESCRIPTION travels in the policy itself, so it survives export and sharing.
        // It stays on CompileResult as well for callers that write it elsewhere.
        if (description is not null)
        {
            policyJson["metadata"] = new JsonObject { ["description"] = description };
        }

        var warnings = skippedDiscovery.Select(s => $"{s} was skipped: {DiscoveryWarning}").ToList();
        warnings.AddRange(ConditionWarnings(document));
        if (HasShiftWithoutOffset(policyJson)) warnings.Add(ShiftWithoutOffsetWarning);
        if (policyJson.ContainsKey("classifiers")) warnings.Add(ClassifierWarning);
        if (AsString(policyJson["config"]?["ocr"]?["textSource"]) == "ocr") warnings.Add(OcrTextWarning);
        if (policyJson["identifiers"]?["identifiers"] is JsonArray custom
            && custom.Any(entry => entry is JsonObject o && o.ContainsKey("cueWords")))
            warnings.Add(IdentifierCueWordsWarning);
        if (DictionaryFields.Any(f => (policyJson["identifiers"]?[f] as JsonObject)?["terms"] is JsonArray { Count: > 0 }))
            warnings.Add(DictionaryTermsWarning);
        warnings.AddRange(ShiftKeyWarnings(policyJson));
        return new CompileResult(policyName, description, policyJson, warnings);
    }

    /// <summary>
    /// Rejects a catalogued strategy that the schema does not allow for a filter with its
    /// own strategy definition, such as ABBREVIATE on DATE (#139).
    /// </summary>
    private void EnforceFieldStrategies(JsonObject policyJson)
    {
        foreach (string field in new[] { "date", "zipCode" })
        {
            if (policyJson["identifiers"]?[field] is not JsonObject filter) continue;
            foreach (KeyValuePair<string, JsonNode?> entry in filter)
            {
                if (!entry.Key.EndsWith("FilterStrategies", StringComparison.Ordinal) || entry.Value is not JsonArray strategies)
                    continue;
                foreach (JsonNode? strategy in strategies)
                {
                    if (strategy is JsonObject obj && AsString(obj["strategy"]) is { } name
                        && _catalog.StrategyEnums().Contains(name) && !_fieldStrategyEnums[field].Contains(name))
                        throw new CompileException($"{name} cannot be applied to {_catalog.EntityNameForField(field) ?? field}");
                }
            }
        }
    }

    /// <summary>
    /// Date-only strategies (SHIFT, TRUNCATE_TO_YEAR, RELATIVE) may target only the
    /// DATE entity, and ZIP code-only strategies (ZERO_LEADING, SAFE_HARBOR) only the
    /// ZIP_CODE entity. The catalog marks them dateFilterStrategy and
    /// zipCodeFilterStrategy; reject them on any other target (another entity, a
    /// custom identifier, a dictionary, a section, or PhEye), which the Phileas
    /// runtime would not apply meaningfully.
    /// </summary>
    private void EnforceEntityOnlyStrategies(JsonObject policyJson, IReadOnlySet<string> restricted,
        string entity, string defaultField, string kind)
    {
        if (restricted.Count == 0) return;
        string allowedField = _catalog.GetEntity(entity)?.PhileasField ?? defaultField;

        if (policyJson["identifiers"] is not JsonObject identifiers) return;
        foreach (KeyValuePair<string, JsonNode?> kv in identifiers)
        {
            if (kv.Key == allowedField || kv.Value is null) continue;
            IEnumerable<JsonNode> filters = kv.Value is JsonArray arr
                ? arr.OfType<JsonNode>()
                : new JsonNode[] { kv.Value! };

            foreach (JsonNode filt in filters)
            {
                if (filt is not JsonObject fobj) continue;
                foreach (KeyValuePair<string, JsonNode?> fkv in fobj)
                {
                    if (!fkv.Key.EndsWith("FilterStrategies", StringComparison.Ordinal)
                        || fkv.Value is not JsonArray strategies) continue;
                    foreach (JsonNode? strat in strategies)
                    {
                        string? enumVal = strat is JsonObject strategy ? AsString(strategy["strategy"]) : null;
                        if (enumVal is not null && restricted.Contains(enumVal))
                        {
                            string target = _catalog.EntityNameForField(kv.Key) ?? kv.Key;
                            throw new CompileException(
                                $"{enumVal} is a {kind} strategy and cannot be applied to {target}");
                        }
                    }
                }
            }
        }
    }

    // --- CONFIGURE -----------------------------------------------------------

    private void CompileConfigure(ConfigureStmt ctx, JsonObject policyJson)
    {
        if (ctx.CryptoKeyEnvRaw is not null)
        {
            policyJson["crypto"] = new JsonObject { ["key"] = "env:" + Unquote(ctx.CryptoKeyEnvRaw) };
        }
        else if (ctx.FpeKeyEnvRaw is not null)
        {
            policyJson["fpe"] = new JsonObject
            {
                ["key"] = "env:" + Unquote(ctx.FpeKeyEnvRaw),
                ["tweak"] = "env:" + Unquote(ctx.FpeTweakEnvRaw!),
            };
        }
        else if (ctx.HmacKeyEnvRaw is not null)
        {
            policyJson["hmac"] = new JsonObject { ["key"] = "env:" + Unquote(ctx.HmacKeyEnvRaw) };
        }
        else if (ctx.ConfigBlock is not null)
        {
            string block = ConfigBlocks[ctx.ConfigBlock];
            JsonObject config = GetOrCreateObject(policyJson, "config");
            JsonObject settings = GetOrCreateObject(config, block);
            ApplySettings(settings, ctx.Settings!);
            if (block == "splitting" && settings.TryGetPropertyValue("method", out JsonNode? method)
                && !IsOneOf(method, SplitMethods))
                throw new CompileException(
                    "splitting method must be one of " + string.Join(", ", SplitMethods) + ": " + Json(method));
        }
        else if (ctx.BlockName is not null)
        {
            // A block named by one or two identifiers, so the names are not reserved keywords.
            string written = ctx.SubName is null ? ctx.BlockName : ctx.BlockName + " " + ctx.SubName;
            string name = written.ToUpperInvariant();
            if (name == "REVIEW")
            {
                JsonObject review = GetOrCreateObject(GetOrCreateObject(policyJson, "config"), "review");
                ApplySettings(review, ctx.Settings!);
                JsonNode? rate = review["samplingRate"];
                if (rate is not null && !IsRate(rate))
                    throw new CompileException(
                        "samplingRate must be a number from 0.0 to 1.0: " + rate.ToJsonString());
                if (review.TryGetPropertyValue("leftoverCheck", out JsonNode? leftoverCheck))
                    ValidateLeftoverCheck(leftoverCheck);
            }
            else if (name == "EMAIL")
            {
                JsonObject email = GetOrCreateObject(GetOrCreateObject(policyJson, "config"), "email");
                ApplySettings(email, ctx.Settings!);
                ValidateEmail(email);
            }
            else if (name is "WORD" or "EXCEL")
            {
                string block = name.ToLowerInvariant();
                JsonObject settings = GetOrCreateObject(GetOrCreateObject(policyJson, "config"), block);
                ApplySettings(settings, ctx.Settings!);
                ValidateDocumentSettings(block, settings, name == "WORD" ? WordSettings : ExcelSettings);
            }
            else if (name == "CSV")
            {
                JsonObject csv = GetOrCreateObject(GetOrCreateObject(policyJson, "config"), "csv");
                ApplySettings(csv, ctx.Settings!);
                ValidateCsv(csv);
            }
            else if (name == "OCR")
            {
                JsonObject ocr = GetOrCreateObject(GetOrCreateObject(policyJson, "config"), "ocr");
                ApplySettings(ocr, ctx.Settings!);
                ValidateDocumentSettings("ocr", ocr, OcrSettings);
            }
            else if (name == "TABULAR SHEET")
            {
                // Each statement adds a sheet entry. Its rules are checked by
                // ValidateTabular once every statement is compiled, since a
                // column's filters may name identifiers defined later in the script.
                JsonArray sheets = GetOrCreateArray(GetOrCreateObject(policyJson, "tabular"), "sheets");
                var sheet = new JsonObject();
                sheets.Add(sheet);
                ApplySettings(sheet, ctx.Settings!);
            }
            else
            {
                throw new CompileException("Unknown config block: " + written);
            }
        }
        else
        {
            // GRAPHICAL BOX ( ... ): append a fixed bounding box.
            JsonObject graphical = GetOrCreateObject(policyJson, "graphical");
            JsonArray boxes = GetOrCreateArray(graphical, "boundingBoxes");
            var box = new JsonObject();
            boxes.Add(box);
            ApplySettings(box, ctx.Settings!);
        }
    }

    // Checks config.review.leftoverCheck, as ValidateEmail does for email.
    private static void ValidateLeftoverCheck(JsonNode? leftoverCheck)
    {
        if (leftoverCheck is not JsonObject settings)
            throw new CompileException("leftoverCheck must be a setting list: " + Json(leftoverCheck));
        foreach (var (key, value) in settings)
        {
            switch (key)
            {
                case "mode":
                    if (!IsOneOf(value, "off", "onRequest", "always"))
                        throw new CompileException(
                            "leftoverCheck mode must be one of off, onRequest, always: " + Json(value));
                    break;
                case "using":
                    if (!IsOneOf(value, "broad", "samePolicy"))
                        throw new CompileException(
                            "leftoverCheck using must be one of broad, samePolicy: " + Json(value));
                    break;
                default:
                    throw new CompileException("Unknown leftoverCheck setting: " + key);
            }
        }
    }

    // Checks config.csv, as ValidateEmail does for email.
    private static void ValidateCsv(JsonObject csv)
    {
        foreach (var (key, value) in csv)
        {
            switch (key)
            {
                case "delimiter":
                case "quote":
                    if (!IsSingleCharacter(value))
                        throw new CompileException(
                            "csv " + key + " must be a single character other than a line break: " + Json(value));
                    break;
                case "encoding":
                    if (AsString(value) is not { } encoding || string.IsNullOrWhiteSpace(encoding))
                        throw new CompileException("csv encoding must be a non-empty string: " + Json(value));
                    break;
                default:
                    throw new CompileException("Unknown csv setting: " + key);
            }
        }
        string delimiter = csv.ContainsKey("delimiter") ? AsString(csv["delimiter"])! : ",";
        string quote = csv.ContainsKey("quote") ? AsString(csv["quote"])! : "\"";
        if (delimiter == quote)
            throw new CompileException("csv delimiter and quote must be different characters");
    }

    private static string? AsString(JsonNode? node) =>
        node is JsonValue v && v.TryGetValue(out string? s) ? s : null;

    // A compiled strategy's name for an error message. OPTIONS can set it to any value, so
    // one that is not a string is written as JSON.
    private static string StrategyLabel(JsonObject strategy)
    {
        if (!strategy.TryGetPropertyValue("strategy", out JsonNode? name)) return "REDACT"; // the schema default
        return AsString(name) ?? Json(name);
    }

    private static bool IsSingleCharacter(JsonNode? node) =>
        AsString(node) is { } s && s.EnumerateRunes().Count() == 1 && s != "\r" && s != "\n";

    private static readonly string[] SheetSettings =
        { "worksheet", "headerRows", "unlistedColumns", "unlistedStrategies", "columns" };
    private static readonly string[] ColumnSettings = { "header", "index", "action", "strategies", "filters", "filterType" };
    // The identifiers keys a redact column rule's filterType can name: every key that
    // holds a single filter (not pheyes, identifiers, dictionaries, or sections).
    private static readonly HashSet<string> ColumnFilterTypes = new()
    {
        "age", "bankRoutingNumber", "bitcoinAddress", "canadaSin", "city", "county",
        "creditCard", "currency", "date", "deaNumber", "deviceIdentifier", "driversLicense",
        "ein", "emailAddress", "financialAccount", "firstName", "healthPlanMemberId", "hospital", "ibanCode",
        "ipAddress", "itin", "macAddress", "mbi", "medicalRecordNumber", "npi",
        "passportNumber", "person", "phoneNumber", "phoneNumberExtension", "ssn", "state",
        "streetAddress", "surname", "trackingNumber", "url", "vin", "zipCode",
    };

    private static bool IsWholeNumber(JsonNode? node, long minimum, out long number)
    {
        number = 0;
        if (node is not JsonValue v) return false;
        if (v.GetValueKind() != JsonValueKind.Number) return false;
        if (v.TryGetValue(out long asLong)) number = asLong;
        else if (v.TryGetValue(out int asInt)) number = asInt;
        else return false;
        return number >= minimum;
    }

    // Schema objects whose keys are user-chosen names (a mapping's detected values,
    // a generator's name), so a key there is never a strategy's hmacLength or hmacFormat.
    private static readonly HashSet<string> FreeFormKeys =
        new() { "metadata", "mappings", "generators", "classifiers", "params", "thresholds" };

    // Checks every hmacLength and hmacFormat in the policy. Each must be on a strategy
    // whose strategy or fallbackStrategy is HMAC_SHA256_REPLACE; the length must be a
    // whole number from 16 to 64, and the format a string that contains %h and not %v.
    private static void ValidateHmacFields(JsonNode? node)
    {
        if (node is JsonArray array)
        {
            foreach (JsonNode? item in array) ValidateHmacFields(item);
            return;
        }
        if (node is not JsonObject obj) return;
        bool isHmac = AsString(obj["strategy"]) == "HMAC_SHA256_REPLACE" || AsString(obj["fallbackStrategy"]) == "HMAC_SHA256_REPLACE";
        if (obj.ContainsKey("hmacLength"))
        {
            JsonNode? length = obj["hmacLength"];
            if (!isHmac)
                throw new CompileException($"{StrategyLabel(obj)} does not take an HMAC length; only HMAC_SHA256 does");
            if (!IsWholeNumber(length, 16, out long value) || value > 64)
                throw new CompileException($"HMAC_SHA256 length must be from 16 to 64; got {length?.ToJsonString() ?? "null"}");
        }
        if (obj.ContainsKey("hmacFormat"))
        {
            JsonNode? format = obj["hmacFormat"];
            string shown = format?.ToJsonString() ?? "null";
            if (!isHmac)
                throw new CompileException($"{StrategyLabel(obj)} does not take an HMAC format; only HMAC_SHA256 does");
            if (AsString(format) is not { } text)
                throw new CompileException($"HMAC_SHA256 format must be a string; got {shown}");
            if (!text.Contains("%h", StringComparison.Ordinal))
                throw new CompileException($"HMAC_SHA256 format must contain %h, the token; got {shown}");
            if (text.Contains("%v", StringComparison.Ordinal))
                throw new CompileException($"HMAC_SHA256 format must not contain %v, which would write the original value; got {shown}");
        }
        foreach (var property in obj)
            if (!FreeFormKeys.Contains(property.Key)) ValidateHmacFields(property.Value);
    }

    // The SHIFT arguments a keyed shift cannot be combined with, by Phileas field.
    private static readonly (string Field, string Arg)[] FixedShiftFields =
        { ("shiftDays", "days"), ("shiftMonths", "months"), ("shiftYears", "years"), ("shiftRandom", "random") };

    // Checks each keyed date shift (SHIFT with key) against its schema definition,
    // whose properties are given, and against the rest of the policy, which the
    // schema cannot: the filter it names must be configured, and the classification
    // it names must be a custom identifier's. Runs after every statement, once
    // identifiers is complete.
    private static void ValidateShiftKeys(JsonObject policyJson, JsonObject properties)
    {
        if (policyJson["identifiers"] is not JsonObject identifiers) return;
        if (identifiers["date"] is not JsonObject date || date["dateFilterStrategies"] is not JsonArray strategies) return;
        foreach (JsonNode? node in strategies)
        {
            if (node is not JsonObject strategy || !strategy.ContainsKey("shiftKey")) continue;
            if (AsString(strategy["strategy"]) != "SHIFT")
                throw new CompileException($"{StrategyLabel(strategy)} does not take a key; only SHIFT does");
            if (strategy["shiftKey"] is not JsonObject shiftKey)
                throw new CompileException("shiftKey must be a setting list");
            var combined = FixedShiftFields.Where(f => strategy.ContainsKey(f.Field)).Select(f => f.Arg).ToList();
            if (combined.Count > 0)
                throw new CompileException("SHIFT with key cannot also take " + string.Join(", ", combined));
            bool hasFilter = shiftKey.ContainsKey("filter");
            bool hasClassification = shiftKey.ContainsKey("classification");
            if (hasFilter == hasClassification)
                throw new CompileException("SHIFT with key needs exactly one of filter and classification, and has "
                    + (hasFilter ? "both" : "neither"));
            foreach (string field in new[] { "filter", "classification" })
            {
                if (shiftKey.ContainsKey(field) && AsString(shiftKey[field]) is null)
                    throw new CompileException($"SHIFT {field} must be a string");
            }
            if (AsString(shiftKey["key"]) is not { Length: > 0 })
                throw new CompileException("SHIFT needs a non-empty key with filter or classification");
            if (!IsWholeNumber(shiftKey["minDays"], 1, out long minDays) || !IsWholeNumber(shiftKey["maxDays"], 1, out long maxDays))
                throw new CompileException("SHIFT with key needs min_days and max_days, each at least 1");
            if (minDays > maxDays)
                throw new CompileException($"SHIFT min_days ({minDays}) is greater than max_days ({maxDays})");
            foreach ((string name, JsonNode? value) in shiftKey)
            {
                if (properties[name] is not JsonObject schema)
                    throw new CompileException("Unknown setting in shiftKey: " + name);
                if (ExpectedValue(name, value, schema) is { } expected)
                    throw new CompileException($"SHIFT {name} must be {expected}");
            }
            if (hasFilter && AsString(shiftKey["filter"]) is { } filter && !identifiers.ContainsKey(filter))
                throw new CompileException($"SHIFT filter {filter} is not redacted by the policy; add a statement for it");
            if (hasClassification)
            {
                string? classification = AsString(shiftKey["classification"]);
                bool defined = identifiers["identifiers"] is JsonArray custom && custom.Any(i =>
                    i is JsonObject o && AsString(o["classification"]) == classification);
                if (!defined)
                    throw new CompileException(
                        $"SHIFT classification '{classification}' is not a custom identifier the policy defines");
            }
        }
    }

    public const string ShiftWithoutOffsetWarning = "SHIFT has no offset, so the dates it applies to are left "
        + "unchanged; give it days, months, or years, random=TRUE, or a key with filter or classification.";

    // Whether a date strategy is a SHIFT by zero days: not random, with no key, and
    // with days, months, and years each absent or 0. Every Phileas runtime applies it
    // and writes the same date back, so the date stays in the text.
    private static bool HasShiftWithoutOffset(JsonObject policyJson)
    {
        if (policyJson["identifiers"] is not JsonObject identifiers) return false;
        if (identifiers["date"] is not JsonObject date || date["dateFilterStrategies"] is not JsonArray strategies)
            return false;
        return strategies.Any(node => node is JsonObject strategy
            && AsString(strategy["strategy"]) == "SHIFT"
            && !strategy.ContainsKey("shiftKey")
            && strategy["shiftRandom"]?.GetValueKind() != JsonValueKind.True
            && IsAbsentOrZero(strategy["shiftDays"])
            && IsAbsentOrZero(strategy["shiftMonths"])
            && IsAbsentOrZero(strategy["shiftYears"]));
    }

    private static bool IsAbsentOrZero(JsonNode? node) =>
        node is null || (node.GetValueKind() == JsonValueKind.Number
            && double.Parse(node.ToJsonString(), CultureInfo.InvariantCulture) == 0);

    public const string OcrTextWarning = "CONFIGURE OCR has textSource = 'ocr', which only Phileas Java 4.7.0 "
        + "and later supports; the Python and .NET Phileas runtimes do not support it yet.";

    public const string IdentifierCueWordsWarning = "DEFINE IDENTIFIER has cueWords, which only Phileas Java 4.7.0 "
        + "and later supports; the Python and .NET Phileas runtimes do not support them yet "
        + "and may redact every match of the pattern.";

    public const string DictionaryTermsWarning = "OPTIONS sets terms on a filter that has its own word list, which only "
        + "Phileas Java 4.4.0 and later supports; the Python and .NET Phileas runtimes do not support it yet "
        + "and may leave the terms in the text.";

    // The filters with a bundled word list, which terms replaces (RFC #65). An empty list has no effect.
    private static readonly string[] DictionaryFields =
        ["city", "county", "state", "hospital", "firstName", "surname"];

    // The fields that DEFINE IDENTIFIER sets, which OPTIONS cannot (RFC #92).
    private static readonly string[] IdentifierDefinitionFields =
        ["classification", "pattern", "groupNumber", "caseSensitive"];

    // Rejects a blank cue word on a custom identifier. An identifier has no default cue words,
    // so with only blank ones it would never match and its values would be left in the text.
    private static void ValidateIdentifierCueWords(string classification, JsonNode? cueWords)
    {
        // The same characters are whitespace in all three compilers.
        if (cueWords is JsonArray words
            && words.Any(word => AsString(word) is { } text
                && text.All(c => char.IsWhiteSpace(c) || c is >= '\u001c' and <= '\u001f')))
            throw new CompileException($"Custom identifier '{classification}' has a blank cue word");
    }

    public const string LiteralShiftKeyWarning = "SHIFT key is written into the policy, so anyone with the "
        + "policy can compute each subject's date offset; read it from an environment variable with key='env:NAME'.";

    public static string SharedShiftKeyWarning(string key) =>
        $"SHIFT key {key} is also the HMAC key; give SHIFT its own key, since an HMAC_SHA256 "
        + "token made with it can reveal the date offset of the identifier it replaces.";

    // Warns when a keyed date shift's key can leak: when it is written into the
    // policy instead of read with env:, or when it is also the HMAC key, since the
    // offset is computed from the first 8 bytes of the HMAC that HMAC_SHA256 writes
    // as its token. Each warning is given once. Runs after ValidateShiftKeys.
    private static List<string> ShiftKeyWarnings(JsonObject policyJson)
    {
        var warnings = new List<string>();
        if (policyJson["identifiers"] is not JsonObject identifiers) return warnings;
        if (identifiers["date"] is not JsonObject date || date["dateFilterStrategies"] is not JsonArray strategies)
            return warnings;
        string? hmacKey = policyJson["hmac"] is JsonObject hmac ? AsString(hmac["key"]) : null;
        foreach (JsonNode? node in strategies)
        {
            if (node is not JsonObject strategy || strategy["shiftKey"] is not JsonObject shiftKey) continue;
            string key = AsString(shiftKey["key"]) ?? "";
            var found = new List<string>();
            if (!key.StartsWith("env:", StringComparison.Ordinal)) found.Add(LiteralShiftKeyWarning);
            if (key == hmacKey) found.Add(SharedShiftKeyWarning(key));
            foreach (string warning in found)
            {
                if (!warnings.Contains(warning)) warnings.Add(warning);
            }
        }
        return warnings;
    }

    // Checks the tabular sheets here rather than leaving it to schema validation,
    // so a mistake in a column rule fails at compile time instead of leaving a
    // column unredacted. Runs after every statement, once identifiers is complete.
    private static void ValidateTabular(
        JsonObject policyJson, IReadOnlySet<string> columnStrategies, IReadOnlyDictionary<string, string> restricted,
        JsonObject properties)
    {
        if (policyJson["tabular"] is not JsonObject tabular) return;
        JsonObject identifiers = policyJson["identifiers"] as JsonObject ?? new JsonObject();
        var worksheets = new HashSet<string>();
        bool unnamed = false;
        foreach (JsonNode? node in tabular["sheets"]!.AsArray())
        {
            JsonObject sheet = node!.AsObject();
            foreach (var (key, _) in sheet)
                if (Array.IndexOf(SheetSettings, key) < 0)
                    throw new CompileException("Unknown tabular sheet setting: " + key);
            if (sheet.TryGetPropertyValue("worksheet", out JsonNode? worksheetNode))
            {
                if (AsString(worksheetNode) is not { } worksheet || string.IsNullOrWhiteSpace(worksheet))
                    throw new CompileException(
                        "tabular sheet worksheet must be a non-empty string: " + Json(worksheetNode));
                // Worksheet names match case-insensitively, as Excel compares them.
                if (!worksheets.Add(worksheet.ToLowerInvariant()))
                    throw new CompileException("More than one tabular sheet for worksheet '" + worksheet + "'");
            }
            else if (unnamed)
            {
                throw new CompileException("More than one tabular sheet without a worksheet");
            }
            else
            {
                unnamed = true;
            }
            long headerRows = 1;
            if (sheet.TryGetPropertyValue("headerRows", out JsonNode? headerRowsNode)
                && !IsWholeNumber(headerRowsNode, 0, out headerRows))
                throw new CompileException(
                    "tabular sheet headerRows must be a whole number of 0 or more: " + Json(headerRowsNode));
            string unlisted = "identifiers";
            if (sheet.TryGetPropertyValue("unlistedColumns", out JsonNode? unlistedNode))
            {
                if (!IsOneOf(unlistedNode, "identifiers", "ignore", "redact"))
                    throw new CompileException(
                        "tabular sheet unlistedColumns must be one of identifiers, ignore, redact: "
                        + Json(unlistedNode));
                unlisted = AsString(unlistedNode)!;
            }
            if (sheet.TryGetPropertyValue("unlistedStrategies", out JsonNode? unlistedStrategies))
            {
                if (unlisted != "redact")
                    throw new CompileException("unlistedStrategies applies only when unlistedColumns is 'redact'");
                ValidateColumnStrategies("unlistedStrategies", unlistedStrategies, columnStrategies, restricted, properties);
            }
            if (!sheet.TryGetPropertyValue("columns", out JsonNode? columnsNode)) continue;
            if (columnsNode is not JsonArray columns)
                throw new CompileException(
                    "tabular sheet columns must be a list of column rules: " + Json(columnsNode));
            var selected = new HashSet<string>();
            foreach (JsonNode? column in columns)
            {
                long index = ValidateColumn(column, headerRows, identifiers, columnStrategies, restricted, properties);
                string selector = column!["header"] is { } header
                    ? "header '" + AsString(header)!.Trim() + "'"
                    : "index " + index;
                if (!selected.Add(selector))
                    throw new CompileException("More than one column rule for " + selector);
            }
        }
    }

    // Returns the column's index, or 0 when it is picked by header.
    private static long ValidateColumn(JsonNode? node, long headerRows, JsonObject identifiers,
        IReadOnlySet<string> columnStrategies, IReadOnlyDictionary<string, string> restricted,
        JsonObject properties)
    {
        if (node is not JsonObject column)
            throw new CompileException("A tabular column rule must be a setting list: " + Json(node));
        foreach (var (key, _) in column)
            if (Array.IndexOf(ColumnSettings, key) < 0)
                throw new CompileException("Unknown tabular column setting: " + key);
        bool hasHeader = column.ContainsKey("header");
        if (hasHeader == column.ContainsKey("index"))
            throw new CompileException("A tabular column rule needs exactly one of header or index");
        long index = 0;
        if (hasHeader)
        {
            if (AsString(column["header"]) is not { } header || string.IsNullOrWhiteSpace(header))
                throw new CompileException(
                    "tabular column header must be a non-empty string: " + Json(column["header"]));
            if (headerRows == 0)
                throw new CompileException(
                    "The column rule for header '" + header + "' needs headerRows of 1 or more");
        }
        else if (!IsWholeNumber(column["index"], 1, out index))
        {
            throw new CompileException(
                "tabular column index must be a whole number of 1 or more: " + Json(column["index"]));
        }
        if (!column.TryGetPropertyValue("action", out JsonNode? actionNode))
            throw new CompileException("A tabular column rule needs an action");
        if (!IsOneOf(actionNode, "redact", "ignore", "filter"))
            throw new CompileException(
                "tabular column action must be one of redact, ignore, filter: " + Json(actionNode));
        string action = AsString(actionNode)!;
        if (action == "redact")
        {
            if (!column.TryGetPropertyValue("strategies", out JsonNode? strategies))
                throw new CompileException("A redact column rule needs strategies");
            ValidateColumnStrategies("column strategies", strategies, columnStrategies, restricted, properties);
        }
        else if (column.ContainsKey("strategies"))
        {
            throw new CompileException("strategies apply only to a redact column rule");
        }
        if (action == "filter")
        {
            if (!column.TryGetPropertyValue("filters", out JsonNode? filtersNode))
                throw new CompileException("A filter column rule needs filters");
            var names = new HashSet<string>();
            bool valid = filtersNode is JsonArray { Count: > 0 } filters
                && filters.All(f => AsString(f) is { } name && names.Add(name));
            if (!valid)
                throw new CompileException(
                    "column filters must be a non-empty list of distinct identifiers names: " + Json(filtersNode));
            foreach (JsonNode? f in filtersNode!.AsArray())
                if (!identifiers.ContainsKey(AsString(f)!))
                    throw new CompileException("column filter '" + AsString(f) + "' is not defined in identifiers");
        }
        else if (column.ContainsKey("filters"))
        {
            throw new CompileException("filters apply only to a filter column rule");
        }
        if (column.TryGetPropertyValue("filterType", out JsonNode? filterType))
        {
            if (action != "redact")
                throw new CompileException("filterType applies only to a redact column rule");
            if (AsString(filterType) is not { } name || !ColumnFilterTypes.Contains(name))
                throw new CompileException("tabular column filterType must be the identifiers key of a single filter, such as ssn or driversLicense: " + Json(filterType));
        }
        return index;
    }

    private static void ValidateColumnStrategies(string where, JsonNode? node,
        IReadOnlySet<string> columnStrategies, IReadOnlyDictionary<string, string> restricted,
        JsonObject properties)
    {
        if (node is not JsonArray { Count: > 0 } strategies || !strategies.All(s => s is JsonObject))
            throw new CompileException(where + " must be a non-empty list of strategies: " + Json(node));
        foreach (JsonNode? s in strategies)
        {
            JsonObject strategy = s!.AsObject();
            if (strategy.ContainsKey("condition"))
                throw new CompileException(
                    where + " cannot have a condition: a whole-column strategy replaces every cell");
            if (strategy.TryGetPropertyValue("strategy", out JsonNode? nameNode)) // absent: the schema default, REDACT
            {
                string? name = AsString(nameNode);
                if (name is not null && restricted.TryGetValue(name, out string? kind))
                    throw new CompileException(name + " is a " + kind + " strategy and cannot be applied to a column");
                if (name is null || !columnStrategies.Contains(name))
                    throw new CompileException("Unknown strategy in " + where + ": " + Json(nameNode));
            }
            foreach ((string key, JsonNode? value) in strategy)
            {
                if (properties[key] is not JsonObject schema)
                    throw new CompileException("Unknown setting in " + where + ": " + key);
                if (ExpectedValue(key, value, schema) is { } expected)
                    throw new CompileException($"Setting '{key}' in {where} must be {expected}");
            }
        }
    }

    // config.word, config.excel, and config.ocr settings and their allowed values; an empty
    // array marks a boolean setting.
    private static readonly Dictionary<string, string[]> WordSettings = new()
    {
        ["headersFooters"] = new[] { "redact", "keep" },
        ["comments"] = new[] { "remove", "redact" },
        ["trackedChanges"] = new[] { "accept", "redact" },
        ["hiddenText"] = new[] { "remove", "redact" },
        ["charts"] = new[] { "redact", "keep" },
        ["uninspectableObjects"] = new[] { "remove", "keep" },
        ["removeDocumentProperties"] = Array.Empty<string>(),
        ["highlight"] = Array.Empty<string>(),
    };

    private static readonly Dictionary<string, string[]> ExcelSettings = new()
    {
        ["printHeadersFooters"] = new[] { "redact", "keep" },
        ["charts"] = new[] { "redact", "keep" },
        ["formulaCaches"] = new[] { "redact", "keep" },
        ["pivotCaches"] = new[] { "redact", "keep" },
        ["uninspectableObjects"] = new[] { "remove", "keep" },
        ["removeDocumentProperties"] = Array.Empty<string>(),
    };

    private static readonly Dictionary<string, string[]> OcrSettings = new()
    {
        ["textSource"] = new[] { "digital", "ocr" },
    };

    // Checks config.word, config.excel, or config.ocr, as ValidateEmail does for email.
    private static void ValidateDocumentSettings(
        string block, JsonObject settings, Dictionary<string, string[]> allowed)
    {
        foreach (var (key, value) in settings)
        {
            if (!allowed.TryGetValue(key, out string[]? values))
                throw new CompileException("Unknown " + block + " setting: " + key);
            if (values.Length == 0)
            {
                if (value is not JsonValue v || v.GetValueKind() is not (JsonValueKind.True or JsonValueKind.False))
                    throw new CompileException(block + " setting " + key + " must be TRUE or FALSE: " + Json(value));
            }
            else if (!IsOneOf(value, values))
            {
                throw new CompileException(
                    block + " setting " + key + " must be one of " + string.Join(", ", values) + ": " + Json(value));
            }
        }
    }

    private static readonly string[] EmailHeaderSettings =
        { "removeTechnical", "removeIdentity", "removeDate", "removeSubject" };

    // Checks config.email here rather than leaving it to schema validation, so a
    // misspelled setting fails at compile time instead of silently changing what
    // an email keeps.
    private static void ValidateEmail(JsonObject email)
    {
        foreach (var (key, value) in email)
        {
            switch (key)
            {
                case "headers":
                    if (value is not JsonObject headers)
                        throw new CompileException("email headers must be a setting list: " + Json(value));
                    foreach (var (header, flag) in headers)
                    {
                        if (Array.IndexOf(EmailHeaderSettings, header) < 0)
                            throw new CompileException("Unknown email header setting: " + header);
                        if (flag is not JsonValue v || v.GetValueKind() is not (JsonValueKind.True or JsonValueKind.False))
                            throw new CompileException(
                                "email header setting " + header + " must be TRUE or FALSE: " + Json(flag));
                    }
                    break;
                case "attachments":
                    if (!IsOneOf(value, "keep", "remove", "redact"))
                        throw new CompileException("attachments must be one of keep, remove, redact: " + Json(value));
                    break;
                case "inlineImages":
                    if (!IsOneOf(value, "keep", "remove"))
                        throw new CompileException("inlineImages must be one of keep, remove: " + Json(value));
                    break;
                default:
                    throw new CompileException("Unknown email setting: " + key);
            }
        }
    }

    private static bool IsOneOf(JsonNode? node, params string[] allowed) =>
        node is JsonValue v && v.TryGetValue(out string? s) && Array.IndexOf(allowed, s) >= 0;

    private static string Json(JsonNode? node) => node?.ToJsonString() ?? "null";

    private static bool IsRate(JsonNode node)
    {
        if (node is not JsonValue value) return false;
        double d;
        if (value.TryGetValue(out double asDouble)) d = asDouble;
        else if (value.TryGetValue(out long asLong)) d = asLong;
        else return false;
        return d >= 0 && d <= 1;
    }

    // --- OPTIONS / settings --------------------------------------------------

    private void ApplyOptions(JsonObject target, List<Setting>? options)
    {
        if (options is not null) ApplySettings(target, options);
    }

    private void ApplySettings(JsonObject target, List<Setting> settings)
    {
        foreach (Setting s in settings)
            SetOrMerge(target, SettingKeyText(s.Key), BuildValue(s.Value));
    }

    private JsonNode BuildValue(SettingValue value)
    {
        if (value.ObjectSettings is not null)
        {
            var obj = new JsonObject();
            ApplySettings(obj, value.ObjectSettings);
            return obj;
        }
        if (value.ArrayElements is not null)
        {
            var arr = new JsonArray();
            foreach (SettingValue el in value.ArrayElements) arr.Add(BuildValue(el));
            return arr;
        }
        Literal literal = value.Literal!;
        return literal.Kind switch
        {
            LiteralKind.Boolean => JsonValue.Create(string.Equals(literal.Text, "true", StringComparison.OrdinalIgnoreCase)),
            LiteralKind.Numeric => NumberNode(literal.Text),
            LiteralKind.String => JsonValue.Create(Unquote(literal.Text)),
            _ => JsonValue.Create(literal.Text), // bare identifier: string value
        };
    }

    // --- REDACT --------------------------------------------------------------

    // Compiles a REDACT statement. Without WITH, each entity's filter is created with
    // no strategies, which every runtime redacts with the default format, and
    // strategies from other statements are left as they are (RFC #106).
    private void CompileRedact(RedactStmt ctx, JsonObject identifiers)
    {
        JsonObject? strategyJson = null;
        if (ctx.Strategy is not null)
        {
            strategyJson = BuildStrategyObject(ctx.Strategy);
            if (ctx.Predicate is not null) strategyJson["condition"] = CompilePredicate(ctx.Predicate, ctx.Entities.Select(EntityLabel).ToList());
        }
        else if (ctx.Predicate is not null)
        {
            throw new CompileException("REDACT without WITH cannot have a WHERE clause: a condition belongs to a strategy, so write WITH REDACT WHERE ... or name another strategy");
        }
        foreach (IEntityType entity in ctx.Entities)
        {
            if (strategyJson is not null)
                AppendStrategy(identifiers, entity, (JsonObject)strategyJson.DeepClone());
            JsonObject filter = ResolveFilterNode(identifiers, entity);
            if (ctx.Options is not null)
            {
                if (entity is CustomIdentifier) RejectIdentifierDefinitionOptions(ctx.Options);
                ApplyOptions(filter, ctx.Options);
            }
        }
    }

    // --- DEIDENTIFY ----------------------------------------------------------

    private void CompileDeidentify(DeidentifyStmt ctx, JsonObject identifiers)
    {
        foreach (EntityAssignment assignment in ctx.Assignments)
        {
            JsonObject strategyJson = BuildStrategyObject(assignment.Strategy);
            AppendStrategy(identifiers, assignment.Entity, strategyJson);
            if (assignment.Options is not null)
            {
                if (assignment.Entity is CustomIdentifier) RejectIdentifierDefinitionOptions(assignment.Options);
                ApplyOptions(ResolveFilterNode(identifiers, assignment.Entity), assignment.Options);
            }
        }
    }

    // --- IGNORE --------------------------------------------------------------

    private void CompileIgnore(IgnoreStmt ctx, JsonObject identifiers, JsonObject policyJson)
    {
        bool isTerms = ctx.Kind == "TERMS";
        bool scoped = ctx.Entities is not null;

        if (scoped && ctx.Options is not null)
        {
            throw new CompileException(
                "OPTIONS is not supported on a scoped IGNORE ... FOR; set per-filter " +
                "options on the entity's REDACT/DEIDENTIFY statement instead.");
        }

        if (isTerms)
        {
            List<string> terms = ctx.Terms!.Select(Unquote).ToList();
            if (scoped)
            {
                foreach (IEntityType entity in ctx.Entities!)
                {
                    JsonObject entityNode = GetOrCreateEntityNode(identifiers, entity);
                    JsonArray ignored = GetOrCreateArray(entityNode, "ignored");
                    foreach (string term in terms) ignored.Add(term);
                }
            }
            else
            {
                JsonArray topLevel = GetOrCreateArray(policyJson, "ignored");
                var termsObject = new JsonObject();
                topLevel.Add(termsObject);
                termsObject["terms"] = StringArray(terms);
                ApplyOptions(termsObject, ctx.Options);
            }
            return;
        }

        // PATTERN
        string pattern = Unquote(ctx.PatternRaw!);
        if (scoped)
        {
            foreach (IEntityType entity in ctx.Entities!)
            {
                JsonObject entityNode = GetOrCreateEntityNode(identifiers, entity);
                JsonArray ignoredPatterns = GetOrCreateArray(entityNode, "ignoredPatterns");
                ignoredPatterns.Add(new JsonObject { ["pattern"] = pattern });
            }
        }
        else
        {
            JsonArray topLevel = GetOrCreateArray(policyJson, "ignoredPatterns");
            var patternObject = new JsonObject { ["pattern"] = pattern };
            topLevel.Add(patternObject);
            ApplyOptions(patternObject, ctx.Options);
        }
    }

    // --- DEFINE IDENTIFIER ---------------------------------------------------

    private void CompileDefineIdentifier(DefineIdentifierStmt ctx, JsonObject identifiers)
    {
        string classification = Unquote(ctx.ClassificationRaw);
        string pattern = Unquote(ctx.PatternRaw);
        RejectIdentifierDefinitionOptions(ctx.Options);
        long group = GroupNumber(ctx);

        JsonObject strategyJson = BuildStrategyObject(ctx.Strategy);
        if (ctx.Predicate is not null) strategyJson["condition"] = CompilePredicate(ctx.Predicate, ["custom identifiers"]);

        JsonArray identifierList = GetOrCreateArray(identifiers, "identifiers");
        JsonObject? entry = FindByClassification(identifierList, classification);
        if (entry is null)
        {
            entry = new JsonObject { ["classification"] = classification };
            identifierList.Add(entry);
        }
        else if (entry.ContainsKey("pattern"))
        {
            CheckSameIdentifierDefinition(entry, classification, pattern, group, ctx);
        }
        entry["pattern"] = pattern;
        if (ctx.GroupNumber is not null)
            entry["groupNumber"] = group;
        if (ctx.Sensitivity is not null)
            entry["caseSensitive"] = ctx.Sensitivity == "SENSITIVE";

        JsonArray strategies = GetOrCreateArray(entry, "identifierFilterStrategies");
        strategies.Add(strategyJson);
        ApplyOptions(entry, ctx.Options);
        ValidateIdentifierCueWords(classification, entry["cueWords"]);
    }

    /// <summary>
    /// Rejects an OPTIONS key that would change what a custom identifier matches or
    /// its classification (RFC #92). It would replace the DEFINE IDENTIFIER's own
    /// value without any warning. Only the keys of the OPTIONS clause itself count,
    /// not keys in a nested value such as ignoredPatterns.
    /// </summary>
    private static void RejectIdentifierDefinitionOptions(List<Setting>? options)
    {
        foreach (Setting setting in options ?? [])
        {
            string key = SettingKeyText(setting.Key);
            if (IdentifierDefinitionFields.Contains(key))
                throw new CompileException(
                    $"OPTIONS cannot set '{key}' on a custom identifier. "
                    + "Set it in DEFINE IDENTIFIER: the classification, MATCHING, GROUP, and CASE.");
        }
    }

    /// <summary>
    /// Reads a number that must be whole, or throws a compile error. It must fit in
    /// 32 bits, as the Java and .NET Phileas runtimes read it into an int.
    /// </summary>
    private static long WholeNumber(string name, string text)
    {
        if (!text.TrimStart('-').All(char.IsAsciiDigit))
            throw new CompileException($"{name} must be a whole number; got {text}");
        if (!int.TryParse(text, NumberStyles.AllowLeadingSign, CultureInfo.InvariantCulture, out int value))
            throw new CompileException($"{name} is out of range; got {text}");
        return value;
    }

    /// <summary>The GROUP of a DEFINE IDENTIFIER, or the schema default of 0 when left out.</summary>
    private static long GroupNumber(DefineIdentifierStmt ctx)
    {
        if (ctx.GroupNumber is null) return 0;
        long group = WholeNumber("GROUP", ctx.GroupNumber);
        if (group < 0) throw new CompileException($"GROUP must be 0 or more; got {ctx.GroupNumber}");
        return group;
    }

    /// <summary>
    /// A classification has one pattern (RFC #92). A later DEFINE IDENTIFIER for
    /// a classification that already has one must repeat its pattern, GROUP, and
    /// CASE; otherwise it would replace the earlier pattern, and the values only
    /// that pattern matches would no longer be redacted. A left-out GROUP or CASE
    /// counts as its schema default (0 and sensitive).
    /// </summary>
    private static void CheckSameIdentifierDefinition(
        JsonObject entry, string classification, string pattern, long group, DefineIdentifierStmt ctx)
    {
        string caseSensitive = ctx.Sensitivity is null || ctx.Sensitivity == "SENSITIVE" ? "true" : "false";

        string? differs = null;
        if (!(entry["pattern"] is JsonValue p && p.TryGetValue(out string? existing) && existing == pattern))
            differs = "pattern";
        else if (JsonText(entry["groupNumber"], "0") != group.ToString(CultureInfo.InvariantCulture))
            differs = "GROUP";
        else if (JsonText(entry["caseSensitive"], "true") != caseSensitive)
            differs = "CASE";

        if (differs is not null)
            throw new CompileException(
                $"Custom identifier '{classification}' is already defined with a different {differs}. "
                + "A classification has one pattern: combine the patterns into one, or use a different classification.");
    }

    private static string JsonText(JsonNode? node, string whenMissing) =>
        node is null ? whenMissing : node.ToJsonString();

    // --- DEFINE DICTIONARY ---------------------------------------------------

    private void CompileDefineDictionary(DefineDictionaryStmt ctx, JsonObject identifiers)
    {
        JsonArray dictionaries = GetOrCreateArray(identifiers, "dictionaries");
        var entry = new JsonObject { ["classification"] = Unquote(ctx.ClassificationRaw) };
        dictionaries.Add(entry);

        entry["terms"] = StringArray(ctx.Terms.Select(Unquote));

        if (ctx.Fuzzy)
        {
            entry["fuzzy"] = true;
            if (ctx.Sensitivity is not null)
            {
                string level = ctx.Sensitivity.ToLowerInvariant();
                if (!SensitivityLevels.Contains(level))
                {
                    throw new CompileException(
                        "SENSITIVITY must be one of [" +
                        string.Join(", ", SensitivityLevels.OrderBy(x => x)) + $"]; got '{level}'");
                }
                entry["sensitivity"] = level;
            }
        }
        if (ctx.Capitalized) entry["capitalized"] = true;

        entry["customFilterStrategies"] = new JsonArray(BuildStrategyObject(ctx.Strategy));
        ApplyOptions(entry, ctx.Options);
    }

    // --- DEFINE SECTION ------------------------------------------------------

    private void CompileDefineSection(DefineSectionStmt ctx, JsonObject identifiers)
    {
        JsonArray sections = GetOrCreateArray(identifiers, "sections");
        var entry = new JsonObject
        {
            ["startPattern"] = Unquote(ctx.StartRaw),
            ["endPattern"] = Unquote(ctx.EndRaw),
            ["sectionFilterStrategies"] = new JsonArray(BuildStrategyObject(ctx.Strategy)),
        };
        sections.Add(entry);
        ApplyOptions(entry, ctx.Options);
    }

    // --- DEFINE CLASSIFIER (RFC #56) ----------------------------------------

    public const string ClassifierWarning = "DEFINE CLASSIFIER declares a decision model, which only Phileas "
        + "Java 4.7.0 and later supports; the Python and .NET Phileas runtimes do not support it yet.";

    /// <summary>
    /// Compiles DEFINE CLASSIFIER into the top-level classifiers, checking its type and
    /// options against spec/v1.0/catalog/classifiers.yaml. CLASSIFIER is matched as an
    /// identifier, so any other word in its place is rejected here.
    /// </summary>
    private void CompileDefineClassifier(DefineClassifierStmt ctx, JsonObject policyJson)
    {
        if (!string.Equals(ctx.Keyword, "CLASSIFIER", StringComparison.OrdinalIgnoreCase))
            throw new CompileException($"Unknown DEFINE statement '{ctx.Keyword}': DEFINE takes CLASSIFIER, "
                + "DICTIONARY, GENERATOR, IDENTIFIER, or SECTION");
        JsonObject classifiers = GetOrCreateObject(policyJson, "classifiers");
        string name = Unquote(ctx.NameRaw);
        if (classifiers.ContainsKey(name))
            throw new CompileException($"Duplicate classifier name: '{name}'");
        string typeName = Unquote(ctx.TypeRaw);
        ClassifierType? type = _catalog.Classifiers.Types.FirstOrDefault(t => t.Name == typeName);
        if (type is null)
            throw new CompileException($"Unknown classifier type '{typeName}' for classifier '{name}'; the types are: "
                + string.Join(", ", _catalog.Classifiers.Types.Select(t => t.Name)));
        var classifier = new JsonObject { ["type"] = typeName };
        classifiers[name] = classifier;
        ApplyOptions(classifier, ctx.Options);
        // A quoted 'type' in OPTIONS would replace the TYPE clause's value.
        if (!(classifier["type"] is JsonValue t && t.GetValueKind() == JsonValueKind.String
              && t.GetValue<string>() == typeName))
            throw new CompileException($"Unsupported classifier option 'type' on classifier '{name}'");

        foreach (KeyValuePair<string, JsonNode?> option in classifier)
        {
            if (option.Key == "type") continue;
            ClassifierOption? spec = type.Options.FirstOrDefault(o => o.Name == option.Key);
            if (spec is null)
                throw new CompileException($"Unsupported classifier option '{option.Key}' on classifier '{name}'");
            bool valid = spec.Type == "integer"
                ? IsWholeNumber(option.Value, spec.Minimum ?? int.MinValue, out _)
                : IsNonEmptyString(option.Value);
            if (!valid)
                throw new CompileException($"Invalid classifier option '{option.Key}' on classifier '{name}': must be "
                    + (spec.Type == "integer" ? $"a whole number of at least {spec.Minimum}" : "a non-empty string"));
            if (spec.Pattern is not null)
            {
                // The whole value must match, as Java's String.matches and Python's re.fullmatch require.
                string text = option.Value!.GetValue<string>();
                System.Text.RegularExpressions.Match match = System.Text.RegularExpressions.Regex.Match(text, spec.Pattern);
                if (!match.Success || match.Index != 0 || match.Length != text.Length)
                    throw new CompileException($"Invalid classifier option '{option.Key}' on classifier '{name}': must be {spec.Must}");
            }
        }
        foreach (ClassifierOption spec in type.Options)
        {
            if (spec.Required && !classifier.ContainsKey(spec.Name))
                throw new CompileException($"Missing classifier option '{spec.Name}' on classifier '{name}'");
        }
    }

    private static bool IsNonEmptyString(JsonNode? node) =>
        node is JsonValue v && v.GetValueKind() == JsonValueKind.String
        && !string.IsNullOrWhiteSpace(v.GetValue<string>());

    /// <summary>
    /// Checks every filter's classifications against spec/v1.0/catalog/classifiers.yaml,
    /// after all statements, so a classifier may be defined after the filter that names it.
    /// </summary>
    private void ValidateClassifications(JsonObject policyJson)
    {
        JsonObject declared = policyJson["classifiers"] as JsonObject ?? new JsonObject();
        if (policyJson["identifiers"] is not JsonObject identifiers) return;
        foreach (KeyValuePair<string, JsonNode?> identifier in identifiers)
        {
            IEnumerable<JsonNode?> filters = identifier.Value is JsonArray array ? array : new[] { identifier.Value };
            foreach (JsonNode? filter in filters)
            {
                if (filter is JsonObject f && f.ContainsKey("classifications"))
                    ValidateClassification(identifier.Key, f["classifications"], declared);
            }
        }
    }

    private void ValidateClassification(string field, JsonNode? classifications, JsonObject declared)
    {
        Classifiers spec = _catalog.Classifiers;
        ClassificationFilter? filter = spec.Filters.FirstOrDefault(f => f.Filter == field);
        if (filter is null)
            throw new CompileException($"Filter '{field}' does not support classifications");
        string invalid = $"Invalid classifications on '{field}': ";
        if (classifications is not JsonArray list || list.Count != 1 || list[0] is not JsonObject entry)
            throw new CompileException(invalid + "must be a list of one entry, written classifications = [( ... )]");
        foreach (KeyValuePair<string, JsonNode?> key in entry)
        {
            if (!spec.EntryRequired.Contains(key.Key) && !spec.EntryOptional.Contains(key.Key))
                throw new CompileException(invalid + $"unsupported key '{key.Key}'");
        }
        foreach (string key in spec.EntryRequired)
        {
            if (!entry.ContainsKey(key))
                throw new CompileException(invalid + $"missing '{key}'");
        }
        foreach (string key in new[] { "classifier", "question" })
        {
            if (!IsNonEmptyString(entry[key]))
                throw new CompileException(invalid + $"'{key}' must be a non-empty string");
        }
        if (entry.ContainsKey("mode")
            && !(entry["mode"] is JsonValue m && m.GetValueKind() == JsonValueKind.String))
            throw new CompileException(invalid + "'mode' must be one of: " + string.Join(", ", spec.Modes));
        if (entry.ContainsKey("mode") && !spec.Modes.Contains(entry["mode"]!.GetValue<string>()))
            throw new CompileException(invalid + $"unknown mode '{entry["mode"]!.GetValue<string>()}'; the modes are: "
                + string.Join(", ", spec.Modes));

        var classes = new List<string>(filter.Classes) { filter.Unknown };
        if (entry["answers"] is not JsonObject answers)
            throw new CompileException(invalid + "'answers' must be a setting list");
        // The model's choice is the answer's text, so two classes with the same text could not be told apart.
        var classOfText = new Dictionary<string, string>();
        foreach (KeyValuePair<string, JsonNode?> answer in answers)
        {
            if (!classes.Contains(answer.Key))
                throw new CompileException(invalid + $"answers has a class '{answer.Key}' that {field} does not have; "
                    + "its classes are: " + string.Join(", ", classes));
            if (!IsNonEmptyString(answer.Value))
                throw new CompileException(invalid + $"the answer for '{answer.Key}' must be a non-empty string");
            string text = answer.Value!.GetValue<string>();
            if (classOfText.TryGetValue(text, out string? other))
                throw new CompileException(invalid + $"the answers for '{other}' and '{answer.Key}' are the same, "
                    + "so the model's choice would not say which class it means");
            classOfText[text] = answer.Key;
        }
        if (!answers.ContainsKey(filter.Unknown))
            throw new CompileException(invalid + $"answers must include '{filter.Unknown}'");
        if (answers.Count < 2)
            throw new CompileException(invalid + $"answers needs a class other than '{filter.Unknown}'");

        if (entry.ContainsKey("thresholds"))
        {
            if (entry["thresholds"] is not JsonObject thresholds)
                throw new CompileException(invalid + "'thresholds' must be a setting list");
            foreach (KeyValuePair<string, JsonNode?> threshold in thresholds)
            {
                if (threshold.Key == filter.Unknown)
                    throw new CompileException(invalid + $"'{threshold.Key}' takes no threshold");
                if (!answers.ContainsKey(threshold.Key))
                    throw new CompileException(invalid + $"the threshold for '{threshold.Key}' has no answer");
                if (threshold.Value is null || threshold.Value.GetValueKind() != JsonValueKind.Number
                    || !IsRate(threshold.Value))
                    throw new CompileException(invalid + $"the threshold for '{threshold.Key}' must be a number from 0 to 1");
            }
        }

        string classifier = entry["classifier"]!.GetValue<string>();
        if (!declared.ContainsKey(classifier))
            throw new CompileException($"Undeclared classifier '{classifier}' in the classifications of '{field}'");
    }

    // --- DEFINE GENERATOR ----------------------------------------------------

    private void CompileDefineGenerator(DefineGeneratorStmt ctx, JsonObject policyJson)
    {
        JsonObject generators = GetOrCreateObject(policyJson, "generators");
        string name = Unquote(ctx.NameRaw);
        if (generators.ContainsKey(name))
            throw new CompileException($"Duplicate generator name: '{name}'");
        if ((ctx.Options ?? []).Any(s => SettingKeyText(s.Key) == "type"))
            throw new CompileException("OPTIONS cannot set 'type' on a generator. Set it with TYPE.");
        string generatorType = Unquote(ctx.TypeRaw);
        if (!_generatorTypes.Contains(generatorType))
            throw new CompileException($"Generator type must be one of {string.Join(", ", _generatorTypes)}; got '{generatorType}'");
        var generator = new JsonObject { ["type"] = generatorType };
        generators[name] = generator;
        ApplyOptions(generator, ctx.Options);
    }

    // --- DETECT PHEYE --------------------------------------------------------

    private void CompileDetect(DetectStmt ctx, JsonObject identifiers)
    {
        JsonObject strategyJson = BuildStrategyObject(ctx.Strategy);
        if (ctx.Predicate is not null) strategyJson["condition"] = CompilePredicate(ctx.Predicate, ["DETECT PHEYE"]);

        JsonArray pheyes = GetOrCreateArray(identifiers, "pheyes");
        var pheye = new JsonObject { ["phEyeFilterStrategies"] = new JsonArray(strategyJson) };
        pheyes.Add(pheye);

        bool hasLabels = ctx.Labels is not null;
        bool hasEndpoint = ctx.EndpointRaw is not null;
        bool hasModel = ctx.ModelRaw is not null;
        if (hasLabels || hasEndpoint || hasModel)
        {
            var config = new JsonObject();
            pheye["phEyeConfiguration"] = config;
            if (hasEndpoint) config["endpoint"] = Unquote(ctx.EndpointRaw!);
            if (hasLabels) config["labels"] = StringArray(ctx.Labels!.Select(Unquote));
            if (hasModel) config["modelPath"] = Unquote(ctx.ModelRaw!);
        }
        ApplyOptions(pheye, ctx.Options);
    }

    // --- Strategy translation ------------------------------------------------

    private JsonObject BuildStrategyObject(StrategyExpr ctx)
    {
        Strategy? strategy = _catalog.GetStrategy(ctx.Name);
        if (strategy is null) throw new CompileException("Unknown strategy: " + ctx.Name);

        var output = new JsonObject { ["strategy"] = strategy.PhileasEnum };
        bool scopeGiven = false;

        foreach (NamedArg arg in ctx.Args)
        {
            StrategyArg? catArg = strategy.FindArg(arg.ArgName);
            if (catArg is not null && arg.Value.Literal is not null)
            {
                PlaceArgValue(output, catArg, arg.Value.Literal);
                scopeGiven |= catArg.Name == "scope";
            }
            else if (arg.ArgName == "strategy")
            {
                // A schema property, but the strategy is already named (#134).
                string atLine = arg.Line is int line ? $" at line {line}" : "";
                throw new CompileException($"{strategy.Name} argument 'strategy'{atLine} is not allowed: "
                    + $"the strategy is already {strategy.Name}");
            }
            else
                SetOrMerge(output, arg.ArgName, BuildValue(arg.Value));
        }

        // STATIC_REPLACE has nothing to substitute without a value; the catalog
        // marks the argument required (strategies.yaml). Reject the omission
        // rather than emitting a malformed strategy.
        if (strategy.PhileasEnum == "STATIC_REPLACE" && !output.ContainsKey("staticReplacement"))
            throw new CompileException("STATIC_REPLACE requires argument 'value'");
        // A fixed or keyed shift is the same in every scope, so SHIFT's scope
        // only means something with random=TRUE. The passthrough spelling
        // (replacementScope=) is left alone.
        if (strategy.PhileasEnum == "SHIFT" && scopeGiven
            && !(output["shiftRandom"] is JsonValue random && random.TryGetValue(out bool isRandom) && isRandom))
            throw new CompileException("SHIFT argument 'scope' needs random=TRUE");
        return output;
    }

    private void PlaceArgValue(JsonObject strategyObj, StrategyArg arg, Literal literal)
    {
        string text = literal.Text;
        string type = arg.Type ?? "string";

        // A dotted field (shiftKey.key) sets a property of an object property.
        string[] path = arg.PhileasField!.Split('.');
        JsonObject target = strategyObj;
        for (int i = 0; i < path.Length - 1; i++) target = GetOrCreateObject(target, path[i]);
        string field = path[^1];

        switch (type)
        {
            case "string":
                target[field] = ParseStringLiteral(text);
                break;
            case "integer":
                target[field] = WholeNumber($"Argument '{arg.Name}'", text);
                break;
            case "boolean":
                target[field] = string.Equals(text, "true", StringComparison.OrdinalIgnoreCase);
                break;
            case "enum":
            case "entity":
                string val = StripQuotesIfPresent(text);
                // Only ASCII is folded: Unicode upper-casing can turn other letters into ASCII ones.
                if (val.All(char.IsAscii)) val = val.ToUpperInvariant();
                if (!arg.EnumValues.Contains(val))
                {
                    throw new CompileException(
                        $"Argument '{arg.Name}' must be one of [" +
                        string.Join(", ", arg.EnumValues) + $"]; got '{val}'");
                }
                // An entity argument is written as the entity type's Phileas key.
                target[field] = type == "entity" ? _catalog.GetEntity(val)!.PhileasField : val;
                break;
            default:
                throw new CompileException("Unsupported argument type: " + type);
        }
    }

    // --- Entity placement ----------------------------------------------------

    private void AppendStrategy(JsonObject identifiers, IEntityType entity, JsonObject strategyObj)
    {
        if (entity is SimpleEntityType simple)
        {
            EntityType entityType = RequireEntity(simple.Name);
            JsonObject entityNode = GetOrCreateObject(identifiers, entityType.PhileasField);
            JsonArray strategies = GetOrCreateArray(entityNode, entityType.PhileasStrategiesField);
            strategies.Add(strategyObj);
            return;
        }
        if (entity is CustomIdentifier custom)
        {
            string classification = Unquote(custom.ClassificationRaw);
            JsonArray identifierList = GetOrCreateArray(identifiers, "identifiers");
            JsonObject? entry = FindByClassification(identifierList, classification);
            if (entry is null)
            {
                entry = new JsonObject { ["classification"] = classification };
                identifierList.Add(entry);
            }
            JsonArray strategies = GetOrCreateArray(entry, "identifierFilterStrategies");
            strategies.Add(strategyObj);
            return;
        }
        throw new CompileException("Unsupported entity type form");
    }

    private JsonObject ResolveFilterNode(JsonObject identifiers, IEntityType entity)
    {
        if (entity is SimpleEntityType simple)
            return GetOrCreateObject(identifiers, RequireEntity(simple.Name).PhileasField);
        if (entity is CustomIdentifier custom)
        {
            string classification = Unquote(custom.ClassificationRaw);
            JsonArray identifierList = GetOrCreateArray(identifiers, "identifiers");
            JsonObject? entry = FindByClassification(identifierList, classification);
            if (entry is null)
            {
                entry = new JsonObject { ["classification"] = classification };
                identifierList.Add(entry);
            }
            return entry;
        }
        throw new CompileException("Unsupported entity type form");
    }

    private JsonObject GetOrCreateEntityNode(JsonObject identifiers, IEntityType entity)
    {
        if (entity is SimpleEntityType simple)
            return GetOrCreateObject(identifiers, RequireEntity(simple.Name).PhileasField);
        throw new CompileException(
            "IGNORE clauses scoped to custom identifiers are not supported in v1.0.");
    }

    private EntityType RequireEntity(string name)
    {
        EntityType? entity = _catalog.GetEntity(name);
        if (entity is null) throw new CompileException("Unknown entity type: " + name);
        return entity;
    }

    // --- Predicate translation -----------------------------------------------

    // Compiles a WHERE predicate on a strategy applied to targets, which name entity
    // types or the kind of target a statement redacts.
    private string CompilePredicate(IPredicate ctx, IReadOnlyList<string> targets) => ctx switch
    {
        ConfidencePredicate c => $"confidence {PhileasCompareOp(c.Op)} {c.Number}",
        FieldPredicate f => CompileFieldPredicate(f, targets),
        ClassPredicate c => CompileClassPredicate(c, targets),
        ParenPredicate p => "( " + CompilePredicate(p.Inner, targets) + " )",
        LogicalPredicate l => CompilePredicate(l.Left, targets) + " " + (l.Op == "AND" ? "and" : "or") + " "
            + CompilePredicate(l.Right, targets),
        _ => throw new CompileException("Unsupported predicate form"),
    };

    private string CompileFieldPredicate(FieldPredicate ctx, IReadOnlyList<string> targets)
    {
        Predicate predicate = RequirePredicate(ctx.Field);
        string op = ctx.Op.ToUpperInvariant();
        if (predicate.ClassOps.Contains(op))
            throw new CompileException($"{predicate.Name} {op} takes a class name without quotes, such as BIRTHDATE");
        if (!predicate.CompareOps.Contains(op))
            throw new CompileException($"{predicate.Name} does not support the operator {op}");
        CheckApplies(predicate.Name, predicate.Entities, targets);
        string value = ctx.Value;
        bool isString = value.StartsWith('\'');
        if (predicate.ValueType == "string")
        {
            if (!isString) throw new CompileException($"{predicate.Name} compares with a string, not a number");
            value = Unquote(value);
            if (value.IndexOfAny(['"', '\\', '\r', '\n']) >= 0)
                throw new CompileException($"{predicate.Name} compares with a string that contains a double quote, "
                    + "a backslash, or a line break, which a Phileas condition cannot hold");
        }
        else
        {
            if (isString) throw new CompileException($"{predicate.Name} compares with a number, not a string");
            if (predicate.ValueType == "integer" && !value.All(char.IsAsciiDigit))
                throw new CompileException($"{predicate.Name} compares with a whole number of 0 or more, not {value}");
        }
        return predicate.PhileasTemplate.Replace("{op}", predicate.PhileasOp(op)).Replace("{value}", value);
    }

    private string CompileClassPredicate(ClassPredicate ctx, IReadOnlyList<string> targets)
    {
        Predicate predicate = RequirePredicate(ctx.Field);
        string op = ctx.Op.ToUpperInvariant();
        if (!predicate.ClassOps.Contains(op))
            throw new CompileException($"{predicate.Name} does not support the operator {op}");
        ConditionClass conditionClass = _catalog.GetConditionClass(predicate.Name, ctx.ClassName)
            ?? throw new CompileException($"Unknown class for {predicate.Name} {op}: {ctx.ClassName}");
        CheckApplies($"{predicate.Name} {op} {conditionClass.Name}", conditionClass.Entities, targets);
        return predicate.ClassTemplate!.Replace("{op}", predicate.PhileasOp(op))
            .Replace("{class}", conditionClass.PhileasClass);
    }

    private Predicate RequirePredicate(string name) =>
        _catalog.GetPredicate(name) ?? throw new CompileException("Unknown predicate: " + name);

    // Names an entity list member for the predicate checks, as the catalog writes it.
    private static string EntityLabel(IEntityType entity) =>
        entity is SimpleEntityType simple ? simple.Name.ToUpperInvariant() : "custom identifiers";

    // Rejects a predicate on a target it does not apply to; no entities means every target.
    private static void CheckApplies(string what, IReadOnlyList<string> entities, IReadOnlyList<string> targets)
    {
        foreach (string target in targets)
            if (entities.Count > 0 && !entities.Contains(target))
                throw new CompileException($"{what} applies only to {string.Join(", ", entities)}, not {target}");
    }

    // PhiSQL writes equality as `=`; the Phileas condition grammar spells it `==`
    // (spec/v1.0/catalog/predicates.yaml, phileas_ops; RFC #58).
    private static string PhileasCompareOp(string op) => op == "=" ? "==" : op;

    public const string DiscoveryWarning = "discovery statements are not compiled to a redaction policy yet.";

    private static readonly Dictionary<string, string> DiscoveryVerbs = new(StringComparer.Ordinal)
    {
        ["FIND_PII"] = "FIND PII",
        ["DISCOVER_ENTITIES"] = "DISCOVER ENTITIES",
        ["SCAN"] = "SCAN",
        ["SELECT_FINDINGS"] = "SELECT ... FROM findings",
    };

    /// <summary>Names a discovery statement and its line, e.g. <c>FIND PII at line 3</c>.</summary>
    private static string DescribeDiscovery(DiscoveryStmt stmt)
    {
        string verb = DiscoveryVerbs.GetValueOrDefault(stmt.Verb, stmt.Verb);
        return stmt.Line is int line ? $"{verb} at line {line}" : verb;
    }

    public const string OrWarning = "WHERE uses OR, which only phileas-python evaluates today; "
        + "the Java and .NET Phileas runtimes do not support it yet (RFC #15).";
    public const string ParenWarning = "WHERE uses parentheses, which only phileas-python evaluates today; "
        + "the Java and .NET Phileas runtimes do not support them yet (RFC #15).";
    public const string ClassWarning = "WHERE uses TOKEN IS, which only the Java Phileas runtime evaluates today; "
        + "the Python and .NET Phileas runtimes do not support it yet.";

    /// <summary>
    /// Rejects a strategy argument that sets a property the strategy definition of the
    /// filter being redacted does not have (RFC #131), or sets one to a value the
    /// definition does not allow (RFC #142), in source order.
    /// </summary>
    private void CheckStrategyArguments(Document document)
    {
        // Every statement the grammar gives a strategyExpr (spec/v1.0/grammar/PhiSQL.g4).
        foreach (IStatement stmt in document.Statements)
        {
            switch (stmt)
            {
                case RedactStmt { Strategy: not null } r:
                    foreach (IEntityType entity in r.Entities) CheckArguments(r.Strategy, StrategyDef(entity));
                    break;
                case DeidentifyStmt d:
                    foreach (EntityAssignment a in d.Assignments) CheckArguments(a.Strategy, StrategyDef(a.Entity));
                    break;
                case DefineIdentifierStmt di: CheckArguments(di.Strategy, BaseStrategyDef); break;
                case DefineDictionaryStmt dd: CheckArguments(dd.Strategy, BaseStrategyDef); break;
                case DefineSectionStmt ds: CheckArguments(ds.Strategy, BaseStrategyDef); break;
                case DetectStmt det: CheckArguments(det.Strategy, BaseStrategyDef); break;
            }
        }
    }

    // Strategy properties with their own checks, ValidateHmacFields and ValidateShiftKeys.
    private static readonly HashSet<string> SeparatelyChecked =
        new(StringComparer.Ordinal) { "hmacLength", "hmacFormat", "shiftKey" };

    /// <summary>
    /// What a strategy property's schema allows, when it does not allow <paramref name="value"/>;
    /// null when it does (RFC #142).
    /// </summary>
    private static string? ExpectedValue(string name, JsonNode? value, JsonObject schema)
    {
        if (SeparatelyChecked.Contains(name)) return null;
        if (schema["enum"] is JsonArray allowed)
        {
            List<string> values = allowed.Select(e => e!.GetValue<string>()).ToList();
            return AsString(value) is { } text && values.Contains(text) ? null : "one of " + string.Join(", ", values);
        }
        List<string> types = schema["type"] is JsonArray several
            ? several.Select(t => t!.GetValue<string>()).ToList()
            : [schema["type"]!.GetValue<string>()];
        return types.Any(t => ValueMatches(value, t, schema))
            ? null : string.Join(" or ", types.Select(t => DescribeType(t, schema)));
    }

    private static bool ValueMatches(JsonNode? value, string type, JsonObject schema)
    {
        switch (type)
        {
            case "string":
                return AsString(value) is { } text
                    && (schema["minLength"] is not { } least || text.EnumerateRunes().Count() >= least.GetValue<int>())
                    && (schema["maxLength"] is not { } limit || text.EnumerateRunes().Count() <= limit.GetValue<int>());
            case "integer":
                if (value is not JsonValue v || v.GetValueKind() != JsonValueKind.Number) return false;
                // A number that overflows is infinity, which cannot be written as JSON.
                if (v.TryGetValue(out double real) && !double.IsFinite(real)) return false;
                double number = double.Parse(v.ToJsonString(), CultureInfo.InvariantCulture);
                return number == Math.Floor(number)
                    && (schema["minimum"] is not { } low || number >= low.GetValue<int>())
                    && (schema["maximum"] is not { } high || number <= high.GetValue<int>());
            case "boolean":
                return value?.GetValueKind() is JsonValueKind.True or JsonValueKind.False;
            case "array":
                return value is JsonArray list && list.All(i => AsString(i) is not null);
            case "object":
                return value is JsonObject obj && obj.All(p => AsString(p.Value) is not null);
            default:
                throw new InvalidOperationException("Unsupported schema type: " + type);
        }
    }

    private static string DescribeType(string type, JsonObject schema) => type switch
    {
        "string" when schema["minLength"]?.GetValue<int>() == 1 => "a non-empty string",
        "string" => schema["maxLength"] is { } limit
            ? $"a string of at most {limit} character{(limit.GetValue<int>() == 1 ? "" : "s")}" : "a string",
        "integer" => "a whole number"
            + (schema["minimum"] is { } low ? $" of at least {low}" : "")
            + (schema["maximum"] is { } high ? $" of at most {high}" : ""),
        "boolean" => "TRUE or FALSE",
        "array" => "a list of strings",
        _ => "a setting list with string values",
    };

    /// <summary>The schema definition of the strategies on an entity's filter.</summary>
    private string StrategyDef(IEntityType entity) =>
        entity is SimpleEntityType simple
            && FieldStrategyDefs.TryGetValue(RequireEntity(simple.Name).PhileasField, out string? def)
            ? def : BaseStrategyDef;

    private void CheckArguments(StrategyExpr expr, string def)
    {
        Strategy strategy = _catalog.GetStrategy(expr.Name)!;
        foreach (NamedArg arg in expr.Args)
        {
            StrategyArg? catArg = strategy.FindArg(arg.ArgName);
            // A catalogued argument with a single value is mapped to its field
            // (PlaceArgValue); anything else passes through under its own name.
            bool mapped = catArg is not null && arg.Value.Literal is not null;
            string property = mapped ? catArg!.PhileasField!.Split('.')[0] : arg.ArgName;
            string atLine = arg.Line is int line ? $" at line {line}" : "";
            if (_strategyProperties[def][property] is not JsonObject schema)
            {
                throw new CompileException($"{strategy.Name} argument '{arg.ArgName}'{atLine} is not a property of "
                    + $"{def} in the redaction policy schema");
            }
            JsonNode? value;
            if (mapped)
            {
                var placed = new JsonObject();
                PlaceArgValue(placed, catArg!, arg.Value.Literal!);
                value = placed[property];
            }
            else
            {
                value = BuildValue(arg.Value);
            }
            if (ExpectedValue(property, value, schema) is { } expected)
                throw new CompileException($"{strategy.Name} argument '{arg.ArgName}'{atLine} must be {expected}");
        }
    }

    /// <summary>Warns once per document for each WHERE construct not every runtime supports.</summary>
    private static List<string> ConditionWarnings(Document document)
    {
        bool foundOr = false, foundParen = false, foundClass = false;

        void Scan(IPredicate? pred)
        {
            switch (pred)
            {
                case ParenPredicate p:
                    foundParen = true;
                    Scan(p.Inner);
                    break;
                case LogicalPredicate l:
                    if (l.Op == "OR") foundOr = true;
                    Scan(l.Left);
                    Scan(l.Right);
                    break;
                case ClassPredicate:
                    foundClass = true;
                    break;
            }
        }

        foreach (IStatement stmt in document.Statements)
        {
            switch (stmt)
            {
                case RedactStmt r: Scan(r.Predicate); break;
                case DefineIdentifierStmt d: Scan(d.Predicate); break;
                case DetectStmt d: Scan(d.Predicate); break;
            }
        }

        var warnings = new List<string>();
        if (foundOr) warnings.Add(OrWarning);
        if (foundParen) warnings.Add(ParenWarning);
        if (foundClass) warnings.Add(ClassWarning);
        return warnings;
    }

    // --- JSON helpers --------------------------------------------------------

    // The object at a field, created when absent. OPTIONS and a strategy argument can set a
    // field to any value, so another type is an error, not replaced (#136).
    private static JsonObject GetOrCreateObject(JsonObject parent, string field)
    {
        if (!parent.TryGetPropertyValue(field, out JsonNode? existing)) parent[field] = existing = new JsonObject();
        return existing as JsonObject
            ?? throw new CompileException($"{field} must be a setting list");
    }

    // The list at a field, created when absent; another type is an error (#136).
    private static JsonArray GetOrCreateArray(JsonObject parent, string field)
    {
        if (!parent.TryGetPropertyValue(field, out JsonNode? existing)) parent[field] = existing = new JsonArray();
        return existing as JsonArray
            ?? throw new CompileException($"{field} must be a list");
    }

    private static JsonObject? FindByClassification(JsonArray entries, string classification)
    {
        foreach (JsonNode? candidate in entries)
        {
            if (candidate is JsonObject obj
                && obj["classification"] is JsonValue v
                && v.TryGetValue(out string? s) && s == classification)
            {
                return obj;
            }
        }
        return null;
    }

    private static void SetOrMerge(JsonObject target, string key, JsonNode value)
    {
        if (value is JsonObject vObj && target[key] is JsonObject eObj)
        {
            foreach (KeyValuePair<string, JsonNode?> kv in vObj)
                eObj[kv.Key] = kv.Value?.DeepClone();
        }
        else
        {
            target[key] = value;
        }
    }

    private static JsonArray StringArray(IEnumerable<string> values)
    {
        var arr = new JsonArray();
        foreach (string v in values) arr.Add(v);
        return arr;
    }

    private static JsonNode NumberNode(string text) =>
        text.Contains('.')
            ? JsonValue.Create(double.Parse(text, CultureInfo.InvariantCulture))
            : JsonValue.Create(WholeNumber("Setting value", text));

    private static string SettingKeyText(SettingKey key) =>
        key.Kind == SettingKeyKind.Id ? key.Text : Unquote(key.Text);

    // --- Policy naming + string helpers --------------------------------------

    private static string? ResolvePolicyName(string? expected, string? declared)
    {
        if (expected is not null && declared is not null)
        {
            if (NormalizePolicyName(expected) != NormalizePolicyName(declared))
            {
                throw new CompileException(
                    $"POLICY declaration name '{declared}' does not match the expected " +
                    $"name '{expected}'. Either omit the POLICY statement or change it to match.");
            }
            return expected;
        }
        return expected ?? declared;
    }

    private static string NormalizePolicyName(string name) => name.Replace('-', '_');

    private static string BasenameWithoutExtension(string path)
    {
        string name = Path.GetFileName(path);
        int dot = name.LastIndexOf('.');
        return dot > 0 ? name[..dot] : name;
    }

    private static string Unquote(string text)
    {
        if (text.Length >= 2 && text[0] == '\'' && text[^1] == '\'')
        {
            string inner = text[1..^1];
            return inner.Replace("\\'", "'").Replace("\\n", "\n").Replace("\\\\", "\\");
        }
        return text;
    }

    private static string ParseStringLiteral(string text) =>
        text.Length >= 2 && text.StartsWith('\'') && text.EndsWith('\'') ? Unquote(text) : text;

    private static string StripQuotesIfPresent(string text) =>
        text.Length >= 2 && text[0] == '\'' && text[^1] == '\'' ? text[1..^1] : text;
}
