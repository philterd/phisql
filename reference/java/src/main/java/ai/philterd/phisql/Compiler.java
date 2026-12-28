/*
 * Copyright 2026 Philterd, LLC.
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *     http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */

package ai.philterd.phisql;

import ai.philterd.phisql.grammar.PhiSQLParser;
import org.antlr.v4.runtime.tree.TerminalNode;
import tools.jackson.databind.JsonNode;
import tools.jackson.databind.ObjectMapper;
import tools.jackson.databind.node.ArrayNode;
import tools.jackson.databind.node.ObjectNode;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;

/**
 * Compiles a parsed PhiSQL document into a Phileas JSON policy.
 *
 * <p>The compiler is driven by {@link Catalog}, which loads the
 * spec/v1.0/catalog/*.yaml files. Translation rules are defined by those
 * files; this class implements the traversal.
 *
 * <p><b>Scope.</b> This compiler targets the redaction subset of PhiSQL
 * (REDACT, DEIDENTIFY, IGNORE, DEFINE IDENTIFIER, DEFINE DICTIONARY,
 * DEFINE SECTION, DETECT PHEYE, and the CONFIGURE forms) and emits Phileas
 * JSON. Discovery statements (FIND PII, DISCOVER ENTITIES, SCAN, SELECT FROM
 * findings) parse successfully but are not compiled; they target a separate
 * discovery-query JSON schema documented in the spec examples, and a discovery
 * compiler will land in a follow-up. Each one is skipped with a compile
 * warning that names it and its line, and a script with nothing but discovery
 * statements (and an optional POLICY declaration) is a compile error, since it
 * has no redaction policy to produce.
 */
public final class Compiler {

    private static final ObjectMapper MAPPER = new ObjectMapper();

    /** Allowed values for the dictionary FUZZY SENSITIVITY clause (schema sensitivityLevel enum). */
    private static final Set<String> SENSITIVITY_LEVELS = Set.of("auto", "off", "low", "medium", "high");

    /** config.splitting.method values in the schema enum; "character" is an alias for "characters". */
    private static final List<String> SPLIT_METHODS = List.of("newline", "width", "characters", "character");

    private final Catalog catalog;
    /** Properties of each strategy $def in the bundled schema, for checking the names and values of arguments. */
    private final Map<String, JsonNode> strategyProperties;
    /** Strategy enums the bundled schema allows for each filter with its own strategy $def. */
    private final Map<String, Set<String>> fieldStrategyEnums;
    /** Generator types the bundled schema allows. */
    private final List<String> generatorTypes;

    public Compiler() {
        this(Catalog.loadDefault());
    }

    /**
     * The schema definition of the strategies on a filter: the definition for the
     * filter's identifiers key here, or the base definition for every other filter.
     */
    private static final String BASE_STRATEGY_DEF = "baseFilterStrategy";
    private static final Map<String, String> FIELD_STRATEGY_DEFS =
            Map.of("date", "dateFilterStrategy", "zipCode", "zipCodeFilterStrategy");
    private static final List<String> STRATEGY_DEFS =
            List.of(BASE_STRATEGY_DEF, "dateFilterStrategy", "zipCodeFilterStrategy");

    /** The bundled schema's $defs, parsed once: the schema is a fixed resource. */
    private static final class SchemaDefs {
        static final JsonNode DEFS = MAPPER.readTree(PolicySchema.getSchema()).path("$defs");
    }

    public Compiler(Catalog catalog) {
        this.catalog = catalog;
        JsonNode defs = SchemaDefs.DEFS;
        Map<String, JsonNode> properties = new java.util.HashMap<>();
        for (String def : STRATEGY_DEFS) {
            properties.put(def, defs.path(def).path("properties"));
        }
        this.strategyProperties = Map.copyOf(properties);
        Map<String, Set<String>> enums = new java.util.HashMap<>();
        FIELD_STRATEGY_DEFS.forEach((field, def) -> {
            Set<String> allowed = new HashSet<>();
            defs.path(def).path("properties").path("strategy").path("enum").forEach(e -> allowed.add(e.asString()));
            enums.put(field, allowed);
        });
        this.fieldStrategyEnums = Map.copyOf(enums);
        List<String> types = new java.util.ArrayList<>();
        defs.path("generator").path("properties").path("type").path("enum").forEach(e -> types.add(e.asString()));
        this.generatorTypes = List.copyOf(types);
    }

    /**
     * Compiles PhiSQL from a string with no filename context. The policy name
     * comes from the {@code POLICY} declaration if present; otherwise null.
     */
    public CompileResult compile(String source) {
        return compile(PhiSQL.parse(source), null);
    }

    /**
     * Compiles PhiSQL from a file. The policy name is the file's basename
     * (with {@code .phisql} stripped). If the file contains a {@code POLICY}
     * declaration, its name must match the basename after normalization
     * (hyphens and underscores are treated as equivalent). Defined in
     * spec/v1.0/catalog/policy.yaml.
     *
     * @throws CompileException on a POLICY/filename mismatch.
     */
    public CompileResult compile(Path file) throws IOException {
        String source = Files.readString(file);
        return compile(PhiSQL.parse(source), basenameWithoutExtension(file));
    }

    /**
     * Compiles PhiSQL from a string with an explicit expected name. This is
     * the form used when the source did not come from a file but the caller
     * still knows what the policy should be named (e.g., an HTTP upload
     * carrying a {@code name} parameter).
     */
    public CompileResult compile(String source, String expectedName) {
        return compile(PhiSQL.parse(source), expectedName);
    }

    public CompileResult compile(PhiSQLParser.DocumentContext document, String expectedName) {
        ObjectNode policyJson = MAPPER.createObjectNode();
        ObjectNode identifiers = policyJson.putObject("identifiers");

        String declaredName = null;
        String description = null;
        List<String> skippedDiscovery = new java.util.ArrayList<>();

        for (PhiSQLParser.StatementContext stmt : document.statement()) {
            if (stmt.discoveryStmt() != null) {
                skippedDiscovery.add(describeDiscovery(stmt.discoveryStmt()));
            } else if (stmt.policyDecl() != null) {
                PhiSQLParser.PolicyDeclContext p = stmt.policyDecl();
                declaredName = p.policyName.getText();
                if (p.description != null) {
                    description = unquoteString(p.description.getText());
                }
            } else if (stmt.redactStmt() != null) {
                compileRedact(stmt.redactStmt(), identifiers);
            } else if (stmt.deidentifyStmt() != null) {
                compileDeidentify(stmt.deidentifyStmt(), identifiers);
            } else if (stmt.ignoreStmt() != null) {
                compileIgnore(stmt.ignoreStmt(), identifiers, policyJson);
            } else if (stmt.defineIdentifierStmt() != null) {
                compileDefineIdentifier(stmt.defineIdentifierStmt(), identifiers);
            } else if (stmt.defineDictionaryStmt() != null) {
                compileDefineDictionary(stmt.defineDictionaryStmt(), identifiers);
            } else if (stmt.defineSectionStmt() != null) {
                compileDefineSection(stmt.defineSectionStmt(), identifiers);
            } else if (stmt.defineGeneratorStmt() != null) {
                compileDefineGenerator(stmt.defineGeneratorStmt(), policyJson);
            } else if (stmt.defineClassifierStmt() != null) {
                compileDefineClassifier(stmt.defineClassifierStmt(), policyJson);
            } else if (stmt.detectStmt() != null) {
                compileDetect(stmt.detectStmt(), identifiers);
            } else if (stmt.configureStmt() != null) {
                compileConfigure(stmt.configureStmt(), policyJson);
            }
        }

        if (!skippedDiscovery.isEmpty() && document.statement().stream()
                .allMatch(s -> s.policyDecl() != null || s.discoveryStmt() != null)) {
            throw new CompileException("The script has only discovery statements ("
                    + String.join(", ", skippedDiscovery) + "), and discovery statements are not "
                    + "compiled to a redaction policy yet.");
        }

        String policyName = resolvePolicyName(expectedName, declaredName);
        Set<String> dateOnly = catalog.dateOnlyStrategyEnums();
        Set<String> zipCodeOnly = catalog.zipCodeOnlyStrategyEnums();
        enforceEntityOnlyStrategies(policyJson, dateOnly, "DATE", "date", "date-only");
        enforceEntityOnlyStrategies(policyJson, zipCodeOnly, "ZIP_CODE", "zipCode", "ZIP code-only");
        enforceFieldStrategies(policyJson);
        checkStrategyArguments(document);
        // Strategy enum -> kind, for the strategies a whole-column rule cannot use.
        Map<String, String> restricted = new java.util.HashMap<>();
        dateOnly.forEach(e -> restricted.put(e, "date-only"));
        zipCodeOnly.forEach(e -> restricted.put(e, "ZIP code-only"));
        Set<String> columnStrategies = new HashSet<>(catalog.strategyEnums());
        columnStrategies.removeAll(restricted.keySet());
        validateTabular(policyJson, columnStrategies, restricted, strategyProperties.get(BASE_STRATEGY_DEF));
        validateShiftKeys(policyJson, SchemaDefs.DEFS.path("dateShiftKey").path("properties"));
        validateHmacFields(policyJson);
        validateClassifications(policyJson);

        // DESCRIPTION travels in the policy itself, so it survives export and sharing.
        // It stays on CompileResult as well for callers that write it elsewhere.
        if (description != null) {
            policyJson.putObject("metadata").put("description", description);
        }

        List<String> warnings = new java.util.ArrayList<>();
        for (String skipped : skippedDiscovery) {
            warnings.add(skipped + " was skipped: " + DISCOVERY_WARNING);
        }
        warnings.addAll(conditionWarnings(document));
        if (hasShiftWithoutOffset(policyJson)) {
            warnings.add(SHIFT_WITHOUT_OFFSET_WARNING);
        }
        if (policyJson.has("classifiers")) {
            warnings.add(CLASSIFIER_WARNING);
        }
        if (policyJson.path("config").path("ocr").path("textSource").asString("").equals("ocr")) {
            warnings.add(OCR_TEXT_WARNING);
        }
        for (JsonNode identifier : policyJson.path("identifiers").path("identifiers")) {
            if (identifier.has("cueWords")) {
                warnings.add(IDENTIFIER_CUE_WORDS_WARNING);
                break;
            }
        }
        for (String field : DICTIONARY_FIELDS) {
            JsonNode terms = policyJson.path("identifiers").path(field).path("terms");
            if (terms.isArray() && !terms.isEmpty()) {
                warnings.add(DICTIONARY_TERMS_WARNING);
                break;
            }
        }
        warnings.addAll(shiftKeyWarnings(policyJson));
        return new CompileResult(policyName, description, policyJson, warnings);
    }

    /**
     * Rejects a catalogued strategy that the schema does not allow for a filter with
     * its own strategy definition, such as ABBREVIATE on DATE (#139).
     */
    private void enforceFieldStrategies(ObjectNode policyJson) {
        for (String field : List.of("date", "zipCode")) {
            Set<String> refused = new HashSet<>(catalog.strategyEnums());
            refused.removeAll(fieldStrategyEnums.get(field));
            for (Map.Entry<String, JsonNode> entry : policyJson.path("identifiers").path(field).properties()) {
                if (!(entry.getKey().endsWith("FilterStrategies") && entry.getValue().isArray())) continue;
                for (JsonNode strategy : entry.getValue()) {
                    String name = strategy.path("strategy").asString(null);
                    if (name != null && refused.contains(name)) {
                        String target = catalog.entityNameForField(field);
                        throw new CompileException(name + " cannot be applied to " + (target == null ? field : target));
                    }
                }
            }
        }
    }

    /**
     * Date-only strategies (SHIFT, TRUNCATE_TO_YEAR, RELATIVE) may target only the
     * DATE entity, and ZIP code-only strategies (ZERO_LEADING, SAFE_HARBOR) only the
     * ZIP_CODE entity. The catalog marks them dateFilterStrategy and
     * zipCodeFilterStrategy; reject them on any other target (another entity, a
     * custom identifier, a dictionary, a section, or PhEye), which the Phileas
     * runtime would not apply meaningfully.
     */
    private void enforceEntityOnlyStrategies(ObjectNode policyJson, java.util.Set<String> restricted,
                                             String entity, String defaultField, String kind) {
        if (restricted.isEmpty()) return;
        Catalog.EntityType allowedEntity = catalog.getEntity(entity);
        String allowedField = allowedEntity != null ? allowedEntity.phileasField() : defaultField;

        JsonNode identifiers = policyJson.get("identifiers");
        if (identifiers == null) return;
        for (java.util.Map.Entry<String, JsonNode> entry : identifiers.properties()) {
            String key = entry.getKey();
            if (key.equals(allowedField)) continue;

            java.util.List<JsonNode> filters = new java.util.ArrayList<>();
            if (entry.getValue().isArray()) entry.getValue().forEach(filters::add);
            else filters.add(entry.getValue());

            for (JsonNode filt : filters) {
                if (!filt.isObject()) continue;
                for (java.util.Map.Entry<String, JsonNode> fe : filt.properties()) {
                    if (!(fe.getKey().endsWith("FilterStrategies") && fe.getValue().isArray())) continue;
                    for (JsonNode strat : fe.getValue()) {
                        String enumVal = strat.path("strategy").asString(null);
                        if (enumVal != null && restricted.contains(enumVal)) {
                            String target = catalog.entityNameForField(key);
                            if (target == null) target = key;
                            throw new CompileException(
                                    enumVal + " is a " + kind + " strategy and cannot be applied to " + target);
                        }
                    }
                }
            }
        }
    }

    /** Backwards-compatible single-arg form (no expected name). */
    public CompileResult compile(PhiSQLParser.DocumentContext document) {
        return compile(document, null);
    }

    /**
     * Compiles a CONFIGURE statement. The CRYPTO, FPE, and HMAC forms write the
     * policy's top-level {@code crypto}/{@code fpe}/{@code hmac} blocks, with secrets stored
     * as {@code env:} references Phileas resolves at runtime (never inline). The
     * SPLITTING/PDF/POSTFILTERS/ANALYSIS forms write the corresponding
     * {@code config} sub-block, REVIEW, EMAIL, WORD, EXCEL, CSV, and
     * OCR write {@code config.review}, {@code config.email}, {@code config.word},
     * {@code config.excel}, {@code config.csv}, and {@code config.ocr}, and
     * GRAPHICAL BOX appends a fixed bounding box to
     * {@code graphical.boundingBoxes}.
     */
    private void compileConfigure(PhiSQLParser.ConfigureStmtContext ctx, ObjectNode policyJson) {
        if (ctx.cryptoKeyEnv != null) {
            policyJson.putObject("crypto")
                    .put("key", "env:" + unquoteString(ctx.cryptoKeyEnv.getText()));
        } else if (ctx.fpeKeyEnv != null) {
            ObjectNode fpe = policyJson.putObject("fpe");
            fpe.put("key", "env:" + unquoteString(ctx.fpeKeyEnv.getText()));
            fpe.put("tweak", "env:" + unquoteString(ctx.fpeTweakEnv.getText()));
        } else if (ctx.hmacKeyEnv != null) {
            policyJson.putObject("hmac")
                    .put("key", "env:" + unquoteString(ctx.hmacKeyEnv.getText()));
        } else if (ctx.configBlock != null) {
            String block = switch (ctx.configBlock.getType()) {
                case PhiSQLParser.SPLITTING -> "splitting";
                case PhiSQLParser.PDF -> "pdf";
                case PhiSQLParser.POSTFILTERS -> "postFilters";
                case PhiSQLParser.ANALYSIS -> "analysis";
                default -> throw new CompileException(
                        "Unknown config block: " + ctx.configBlock.getText());
            };
            ObjectNode config = getOrCreateObject(policyJson, "config");
            ObjectNode settings = getOrCreateObject(config, block);
            applySettings(settings, ctx.settingList());
            JsonNode method = settings.get("method");
            if (block.equals("splitting") && method != null
                    && (!method.isString() || !SPLIT_METHODS.contains(method.asString()))) {
                throw new CompileException("splitting method must be one of "
                        + String.join(", ", SPLIT_METHODS) + ": " + method);
            }
        } else if (ctx.blockName != null) {
            // A block named by one or two identifiers, so the names are not reserved keywords.
            String written = ctx.subName == null
                    ? ctx.blockName.getText()
                    : ctx.blockName.getText() + " " + ctx.subName.getText();
            String name = written.toUpperCase(Locale.ROOT);
            if (name.equals("REVIEW")) {
                ObjectNode review = getOrCreateObject(getOrCreateObject(policyJson, "config"), "review");
                applySettings(review, ctx.settingList());
                JsonNode rate = review.get("samplingRate");
                if (rate != null && (!rate.isNumber() || rate.asDouble() < 0 || rate.asDouble() > 1)) {
                    throw new CompileException(
                            "samplingRate must be a number from 0.0 to 1.0: " + rate);
                }
                JsonNode leftoverCheck = review.get("leftoverCheck");
                if (leftoverCheck != null) {
                    validateLeftoverCheck(leftoverCheck);
                }
            } else if (name.equals("EMAIL")) {
                ObjectNode email = getOrCreateObject(getOrCreateObject(policyJson, "config"), "email");
                applySettings(email, ctx.settingList());
                validateEmail(email);
            } else if (name.equals("WORD") || name.equals("EXCEL")) {
                String block = name.toLowerCase(Locale.ROOT);
                ObjectNode settings = getOrCreateObject(getOrCreateObject(policyJson, "config"), block);
                applySettings(settings, ctx.settingList());
                validateDocumentSettings(block, settings,
                        name.equals("WORD") ? WORD_SETTINGS : EXCEL_SETTINGS);
            } else if (name.equals("CSV")) {
                ObjectNode csv = getOrCreateObject(getOrCreateObject(policyJson, "config"), "csv");
                applySettings(csv, ctx.settingList());
                validateCsv(csv);
            } else if (name.equals("OCR")) {
                ObjectNode ocr = getOrCreateObject(getOrCreateObject(policyJson, "config"), "ocr");
                applySettings(ocr, ctx.settingList());
                validateDocumentSettings("ocr", ocr, OCR_SETTINGS);
            } else if (name.equals("TABULAR SHEET")) {
                // Each statement adds a sheet entry. Its rules are checked by
                // validateTabular once every statement is compiled, since a
                // column's filters may name identifiers defined later in the script.
                ObjectNode tabular = getOrCreateObject(policyJson, "tabular");
                ArrayNode sheets = getOrCreateArray(tabular, "sheets");
                applySettings(sheets.addObject(), ctx.settingList());
            } else {
                throw new CompileException("Unknown config block: " + written);
            }
        } else {
            // GRAPHICAL BOX ( ... ): append a fixed bounding box.
            ObjectNode graphical = getOrCreateObject(policyJson, "graphical");
            ArrayNode boxes = getOrCreateArray(graphical, "boundingBoxes");
            applySettings(boxes.addObject(), ctx.settingList());
        }
    }

    /** Checks {@code config.review.leftoverCheck}, as {@link #validateEmail} does for email. */
    private static void validateLeftoverCheck(JsonNode leftoverCheck) {
        if (!leftoverCheck.isObject()) {
            throw new CompileException("leftoverCheck must be a setting list: " + leftoverCheck);
        }
        for (String key : leftoverCheck.propertyNames()) {
            JsonNode value = leftoverCheck.get(key);
            switch (key) {
                case "mode" -> {
                    if (!value.isString() || !Set.of("off", "onRequest", "always").contains(value.asString())) {
                        throw new CompileException(
                                "leftoverCheck mode must be one of off, onRequest, always: " + value);
                    }
                }
                case "using" -> {
                    if (!value.isString() || !Set.of("broad", "samePolicy").contains(value.asString())) {
                        throw new CompileException(
                                "leftoverCheck using must be one of broad, samePolicy: " + value);
                    }
                }
                default -> throw new CompileException("Unknown leftoverCheck setting: " + key);
            }
        }
    }

    /** Checks {@code config.csv}, as {@link #validateEmail} does for email. */
    private static void validateCsv(ObjectNode csv) {
        for (String key : csv.propertyNames()) {
            JsonNode value = csv.get(key);
            switch (key) {
                case "delimiter", "quote" -> {
                    if (!isSingleCharacter(value)) {
                        throw new CompileException(
                                "csv " + key + " must be a single character other than a line break: " + value);
                    }
                }
                case "encoding" -> {
                    if (!value.isString() || value.asString().isBlank()) {
                        throw new CompileException("csv encoding must be a non-empty string: " + value);
                    }
                }
                default -> throw new CompileException("Unknown csv setting: " + key);
            }
        }
        String delimiter = csv.has("delimiter") ? csv.get("delimiter").asString() : ",";
        String quote = csv.has("quote") ? csv.get("quote").asString() : "\"";
        if (delimiter.equals(quote)) {
            throw new CompileException("csv delimiter and quote must be different characters");
        }
    }

    private static boolean isSingleCharacter(JsonNode value) {
        if (!value.isString()) return false;
        String s = value.asString();
        return s.codePointCount(0, s.length()) == 1 && !s.equals("\r") && !s.equals("\n");
    }

    private static final Set<String> SHEET_SETTINGS =
            Set.of("worksheet", "headerRows", "unlistedColumns", "unlistedStrategies", "columns");
    private static final Set<String> COLUMN_SETTINGS =
            Set.of("header", "index", "action", "strategies", "filters", "filterType");
    private static final Set<String> UNLISTED_COLUMNS = Set.of("identifiers", "ignore", "redact");
    private static final Set<String> COLUMN_ACTIONS = Set.of("redact", "ignore", "filter");
    // The identifiers keys a redact column rule's filterType can name: every key
    // that holds a single filter (not pheyes, identifiers, dictionaries, or sections).
    private static final Set<String> COLUMN_FILTER_TYPES = Set.of(
            "age", "bankRoutingNumber", "bitcoinAddress", "canadaSin", "city", "county",
            "creditCard", "currency", "date", "deaNumber", "deviceIdentifier", "driversLicense",
            "ein", "emailAddress", "financialAccount", "firstName", "healthPlanMemberId", "hospital", "ibanCode",
            "ipAddress", "itin", "macAddress", "mbi", "medicalRecordNumber", "npi",
            "passportNumber", "person", "phoneNumber", "phoneNumberExtension", "ssn", "state",
            "streetAddress", "surname", "trackingNumber", "url", "vin", "zipCode");

    private static boolean isWholeNumber(JsonNode value, int minimum) {
        return value.isIntegralNumber() && value.canConvertToLong() && value.asLong() >= minimum;
    }

    // The SHIFT arguments a keyed shift cannot be combined with, by Phileas field.
    private static final Map<String, String> FIXED_SHIFT_FIELDS = new LinkedHashMap<>(Map.of(
            "shiftDays", "days", "shiftMonths", "months", "shiftYears", "years", "shiftRandom", "random"));

    // Schema objects whose keys are user-chosen names (a mapping's detected
    // values, a generator's name), so a key there is never a strategy's
    // hmacLength or hmacFormat.
    private static final Set<String> FREE_FORM_KEYS =
            Set.of("metadata", "mappings", "generators", "classifiers", "params", "thresholds");

    /**
     * Checks every {@code hmacLength} and {@code hmacFormat} in the policy. Each
     * must be on a strategy whose {@code strategy} or {@code fallbackStrategy}
     * is HMAC_SHA256_REPLACE; the length must be a whole number from 16 to 64,
     * and the format a string that contains %h and not %v.
     */
    private static void validateHmacFields(JsonNode node) {
        if (node.isArray()) {
            for (JsonNode item : node) {
                validateHmacFields(item);
            }
            return;
        }
        if (!node.isObject()) {
            return;
        }
        boolean isHmac = "HMAC_SHA256_REPLACE".equals(node.path("strategy").asText(null))
                || "HMAC_SHA256_REPLACE".equals(node.path("fallbackStrategy").asText(null));
        if (node.has("hmacLength")) {
            JsonNode length = node.get("hmacLength");
            if (!isHmac) {
                throw new CompileException(strategyLabel(node)
                        + " does not take an HMAC length; only HMAC_SHA256 does");
            }
            if (!isWholeNumber(length, 16) || length.asLong() > 64) {
                throw new CompileException("HMAC_SHA256 length must be from 16 to 64; got " + length);
            }
        }
        if (node.has("hmacFormat")) {
            JsonNode format = node.get("hmacFormat");
            if (!isHmac) {
                throw new CompileException(strategyLabel(node)
                        + " does not take an HMAC format; only HMAC_SHA256 does");
            }
            if (!format.isTextual()) {
                throw new CompileException("HMAC_SHA256 format must be a string; got " + format);
            }
            if (!format.asText().contains("%h")) {
                throw new CompileException("HMAC_SHA256 format must contain %h, the token; got " + format);
            }
            if (format.asText().contains("%v")) {
                throw new CompileException(
                        "HMAC_SHA256 format must not contain %v, which would write the original value; got " + format);
            }
        }
        for (Map.Entry<String, JsonNode> entry : node.properties()) {
            if (!FREE_FORM_KEYS.contains(entry.getKey())) {
                validateHmacFields(entry.getValue());
            }
        }
    }

    /**
     * A compiled strategy's name for an error message. OPTIONS can set it to any
     * value, so one that is not a string is written as JSON.
     */
    private static String strategyLabel(JsonNode strategy) {
        JsonNode name = strategy.get("strategy");
        if (name == null) return "REDACT";  // the schema default
        return name.isString() ? name.asString() : name.toString();
    }

    /**
     * Checks each keyed date shift (SHIFT with key) against its schema definition,
     * whose {@code properties} are given, and against the rest of the policy, which
     * the schema cannot: the filter it names must be configured, and the
     * classification it names must be a custom identifier's. Runs after every
     * statement, once {@code identifiers} is complete.
     */
    private static void validateShiftKeys(ObjectNode policyJson, JsonNode properties) {
        JsonNode identifiers = policyJson.path("identifiers");
        JsonNode strategies = identifiers.path("date").path("dateFilterStrategies");
        if (!strategies.isArray()) {
            return;
        }
        for (JsonNode strategy : strategies) {
            if (!strategy.isObject() || !strategy.has("shiftKey")) {
                continue;
            }
            JsonNode shiftKey = strategy.get("shiftKey");
            if (!"SHIFT".equals(strategy.path("strategy").asText(null))) {
                throw new CompileException(strategyLabel(strategy) + " does not take a key; only SHIFT does");
            }
            if (!shiftKey.isObject()) {
                throw new CompileException("shiftKey must be a setting list");
            }
            List<String> combined = new ArrayList<>();
            for (Map.Entry<String, String> fixed : FIXED_SHIFT_FIELDS.entrySet()) {
                if (strategy.has(fixed.getKey())) {
                    combined.add(fixed.getValue());
                }
            }
            if (!combined.isEmpty()) {
                throw new CompileException("SHIFT with key cannot also take " + String.join(", ", combined));
            }
            boolean hasFilter = shiftKey.has("filter");
            boolean hasClassification = shiftKey.has("classification");
            if (hasFilter == hasClassification) {
                throw new CompileException("SHIFT with key needs exactly one of filter and classification, and has "
                        + (hasFilter ? "both" : "neither"));
            }
            for (String field : List.of("filter", "classification")) {
                if (shiftKey.has(field) && !shiftKey.get(field).isString()) {
                    throw new CompileException("SHIFT " + field + " must be a string");
                }
            }
            JsonNode key = shiftKey.path("key");
            if (!key.isTextual() || key.asText().isEmpty()) {
                throw new CompileException("SHIFT needs a non-empty key with filter or classification");
            }
            JsonNode minDays = shiftKey.path("minDays");
            JsonNode maxDays = shiftKey.path("maxDays");
            if (!isWholeNumber(minDays, 1) || !isWholeNumber(maxDays, 1)) {
                throw new CompileException("SHIFT with key needs min_days and max_days, each at least 1");
            }
            if (minDays.asLong() > maxDays.asLong()) {
                throw new CompileException("SHIFT min_days (" + minDays.asLong() + ") is greater than max_days ("
                        + maxDays.asLong() + ")");
            }
            for (String name : shiftKey.propertyNames()) {
                if (!properties.has(name)) {
                    throw new CompileException("Unknown setting in shiftKey: " + name);
                }
                String expected = expectedValue(name, shiftKey.get(name), properties.get(name));
                if (expected != null) {
                    throw new CompileException("SHIFT " + name + " must be " + expected);
                }
            }
            if (hasFilter && !identifiers.has(shiftKey.get("filter").asText())) {
                throw new CompileException("SHIFT filter " + shiftKey.get("filter").asText()
                        + " is not redacted by the policy; add a statement for it");
            }
            if (hasClassification) {
                String classification = shiftKey.get("classification").asText();
                boolean defined = false;
                for (JsonNode identifier : identifiers.path("identifiers")) {
                    defined |= classification.equals(identifier.path("classification").asText(null));
                }
                if (!defined) {
                    throw new CompileException("SHIFT classification '" + classification
                            + "' is not a custom identifier the policy defines");
                }
            }
        }
    }

    static final String SHIFT_WITHOUT_OFFSET_WARNING = "SHIFT has no offset, so the dates it applies to are left "
            + "unchanged; give it days, months, or years, random=TRUE, or a key with filter or classification.";

    /**
     * Whether a date strategy is a SHIFT by zero days: not random, with no key,
     * and with days, months, and years each absent or 0. Every Phileas runtime
     * applies it and writes the same date back, so the date stays in the text.
     */
    private static boolean hasShiftWithoutOffset(ObjectNode policyJson) {
        for (JsonNode strategy : policyJson.path("identifiers").path("date").path("dateFilterStrategies")) {
            if ("SHIFT".equals(strategy.path("strategy").asText(null)) && !strategy.has("shiftKey")
                    && !strategy.path("shiftRandom").asBoolean(false)
                    && isAbsentOrZero(strategy.path("shiftDays"))
                    && isAbsentOrZero(strategy.path("shiftMonths"))
                    && isAbsentOrZero(strategy.path("shiftYears"))) {
                return true;
            }
        }
        return false;
    }

    private static boolean isAbsentOrZero(JsonNode node) {
        return node.isMissingNode() || (node.isNumber() && node.asDouble() == 0);
    }

    static final String OCR_TEXT_WARNING = "CONFIGURE OCR has textSource = 'ocr', which only Phileas Java 4.7.0 "
            + "and later supports; the Python and .NET Phileas runtimes do not support it yet.";

    static final String IDENTIFIER_CUE_WORDS_WARNING = "DEFINE IDENTIFIER has cueWords, which only Phileas Java 4.7.0 "
            + "and later supports; the Python and .NET Phileas runtimes do not support them yet "
            + "and may redact every match of the pattern.";

    static final String DICTIONARY_TERMS_WARNING = "OPTIONS sets terms on a filter that has its own word list, which only "
            + "Phileas Java 4.4.0 and later supports; the Python and .NET Phileas runtimes do not support it yet "
            + "and may leave the terms in the text.";

    /** The filters with a bundled word list, which terms replaces (RFC #65). An empty list has no effect. */
    private static final List<String> DICTIONARY_FIELDS =
            List.of("city", "county", "state", "hospital", "firstName", "surname");

    /** The fields that DEFINE IDENTIFIER sets, which OPTIONS cannot (RFC #92). */
    private static final Set<String> IDENTIFIER_DEFINITION_FIELDS =
            Set.of("classification", "pattern", "groupNumber", "caseSensitive");

    /**
     * Rejects a blank cue word on a custom identifier. An identifier has no default cue words,
     * so with only blank ones it would never match and its values would be left in the text.
     */
    private static void validateIdentifierCueWords(String classification, JsonNode cueWords) {
        for (JsonNode cueWord : cueWords) {
            // The same characters are whitespace in all three compilers.
            if (cueWord.isString() && cueWord.asString().codePoints()
                    .allMatch(c -> Character.isWhitespace(c) || Character.isSpaceChar(c) || c == 0x85)) {
                throw new CompileException("Custom identifier '" + classification + "' has a blank cue word");
            }
        }
    }

    static final String LITERAL_SHIFT_KEY_WARNING = "SHIFT key is written into the policy, so anyone with the "
            + "policy can compute each subject's date offset; read it from an environment variable with key='env:NAME'.";

    static String sharedShiftKeyWarning(String key) {
        return "SHIFT key " + key + " is also the HMAC key; give SHIFT its own key, since an HMAC_SHA256 "
                + "token made with it can reveal the date offset of the identifier it replaces.";
    }

    /**
     * Warns when a keyed date shift's key can leak: when it is written into the
     * policy instead of read with env:, or when it is also the HMAC key, since
     * the offset is computed from the first 8 bytes of the HMAC that
     * HMAC_SHA256 writes as its token. Each warning is given once. Runs after
     * {@link #validateShiftKeys}.
     */
    private static List<String> shiftKeyWarnings(ObjectNode policyJson) {
        List<String> warnings = new ArrayList<>();
        JsonNode strategies = policyJson.path("identifiers").path("date").path("dateFilterStrategies");
        if (!strategies.isArray()) {
            return warnings;
        }
        String hmacKey = policyJson.path("hmac").path("key").asText(null);
        for (JsonNode strategy : strategies) {
            JsonNode shiftKey = strategy.path("shiftKey");
            if (!shiftKey.isObject()) {
                continue;
            }
            String key = shiftKey.path("key").asText();
            List<String> found = new ArrayList<>();
            if (!key.startsWith("env:")) {
                found.add(LITERAL_SHIFT_KEY_WARNING);
            }
            if (key.equals(hmacKey)) {
                found.add(sharedShiftKeyWarning(key));
            }
            for (String warning : found) {
                if (!warnings.contains(warning)) {
                    warnings.add(warning);
                }
            }
        }
        return warnings;
    }

    /**
     * Checks the tabular sheets here rather than leaving it to schema
     * validation, so a mistake in a column rule fails at compile time instead
     * of leaving a column unredacted. Runs after every statement, once
     * {@code identifiers} is complete.
     */
    private static void validateTabular(ObjectNode policyJson, Set<String> columnStrategies,
                                        Map<String, String> restricted, JsonNode properties) {
        JsonNode tabular = policyJson.get("tabular");
        if (tabular == null) return;
        JsonNode identifiers = policyJson.path("identifiers");
        Set<String> worksheets = new HashSet<>();
        boolean unnamed = false;
        for (JsonNode sheet : tabular.get("sheets")) {
            for (String key : sheet.propertyNames()) {
                if (!SHEET_SETTINGS.contains(key)) {
                    throw new CompileException("Unknown tabular sheet setting: " + key);
                }
            }
            if (sheet.has("worksheet")) {
                JsonNode worksheet = sheet.get("worksheet");
                if (!worksheet.isString() || worksheet.asString().isBlank()) {
                    throw new CompileException("tabular sheet worksheet must be a non-empty string: " + worksheet);
                }
                // Worksheet names match case-insensitively, as Excel compares them.
                if (!worksheets.add(worksheet.asString().toLowerCase(Locale.ROOT))) {
                    throw new CompileException(
                            "More than one tabular sheet for worksheet '" + worksheet.asString() + "'");
                }
            } else if (unnamed) {
                throw new CompileException("More than one tabular sheet without a worksheet");
            } else {
                unnamed = true;
            }
            JsonNode headerRowsNode = sheet.get("headerRows");
            if (headerRowsNode != null && !isWholeNumber(headerRowsNode, 0)) {
                throw new CompileException(
                        "tabular sheet headerRows must be a whole number of 0 or more: " + headerRowsNode);
            }
            long headerRows = headerRowsNode == null ? 1 : headerRowsNode.asLong();
            JsonNode unlistedNode = sheet.get("unlistedColumns");
            if (unlistedNode != null
                    && (!unlistedNode.isString() || !UNLISTED_COLUMNS.contains(unlistedNode.asString()))) {
                throw new CompileException(
                        "tabular sheet unlistedColumns must be one of identifiers, ignore, redact: " + unlistedNode);
            }
            String unlisted = unlistedNode == null ? "identifiers" : unlistedNode.asString();
            if (sheet.has("unlistedStrategies")) {
                if (!unlisted.equals("redact")) {
                    throw new CompileException("unlistedStrategies applies only when unlistedColumns is 'redact'");
                }
                validateColumnStrategies("unlistedStrategies", sheet.get("unlistedStrategies"),
                        columnStrategies, restricted, properties);
            }
            if (!sheet.has("columns")) continue;
            JsonNode columns = sheet.get("columns");
            if (!columns.isArray()) {
                throw new CompileException("tabular sheet columns must be a list of column rules: " + columns);
            }
            Set<String> selected = new HashSet<>();
            for (JsonNode column : columns) {
                validateColumn(column, headerRows, identifiers, columnStrategies, restricted, properties);
                String selector = column.has("header")
                        ? "header '" + column.get("header").asString().strip() + "'"
                        : "index " + column.get("index").asLong();
                if (!selected.add(selector)) {
                    throw new CompileException("More than one column rule for " + selector);
                }
            }
        }
    }

    private static void validateColumn(JsonNode column, long headerRows, JsonNode identifiers,
                                       Set<String> columnStrategies, Map<String, String> restricted, JsonNode properties) {
        if (!column.isObject()) {
            throw new CompileException("A tabular column rule must be a setting list: " + column);
        }
        for (String key : column.propertyNames()) {
            if (!COLUMN_SETTINGS.contains(key)) {
                throw new CompileException("Unknown tabular column setting: " + key);
            }
        }
        if (column.has("header") == column.has("index")) {
            throw new CompileException("A tabular column rule needs exactly one of header or index");
        }
        if (column.has("header")) {
            JsonNode header = column.get("header");
            if (!header.isString() || header.asString().isBlank()) {
                throw new CompileException("tabular column header must be a non-empty string: " + header);
            }
            if (headerRows == 0) {
                throw new CompileException("The column rule for header '" + header.asString()
                        + "' needs headerRows of 1 or more");
            }
        } else if (!isWholeNumber(column.get("index"), 1)) {
            throw new CompileException(
                    "tabular column index must be a whole number of 1 or more: " + column.get("index"));
        }
        if (!column.has("action")) {
            throw new CompileException("A tabular column rule needs an action");
        }
        JsonNode actionNode = column.get("action");
        if (!actionNode.isString() || !COLUMN_ACTIONS.contains(actionNode.asString())) {
            throw new CompileException(
                    "tabular column action must be one of redact, ignore, filter: " + actionNode);
        }
        String action = actionNode.asString();
        if (action.equals("redact")) {
            if (!column.has("strategies")) {
                throw new CompileException("A redact column rule needs strategies");
            }
            validateColumnStrategies("column strategies", column.get("strategies"), columnStrategies, restricted, properties);
        } else if (column.has("strategies")) {
            throw new CompileException("strategies apply only to a redact column rule");
        }
        if (action.equals("filter")) {
            if (!column.has("filters")) {
                throw new CompileException("A filter column rule needs filters");
            }
            JsonNode filters = column.get("filters");
            Set<String> names = new HashSet<>();
            boolean valid = filters.isArray() && !filters.isEmpty();
            if (valid) {
                for (JsonNode f : filters) {
                    if (!f.isString() || !names.add(f.asString())) {
                        valid = false;
                        break;
                    }
                }
            }
            if (!valid) {
                throw new CompileException(
                        "column filters must be a non-empty list of distinct identifiers names: " + filters);
            }
            for (JsonNode f : filters) {
                if (!identifiers.has(f.asString())) {
                    throw new CompileException("column filter '" + f.asString() + "' is not defined in identifiers");
                }
            }
        } else if (column.has("filters")) {
            throw new CompileException("filters apply only to a filter column rule");
        }
        if (column.has("filterType")) {
            if (!"redact".equals(action)) {
                throw new CompileException("filterType applies only to a redact column rule");
            }
            JsonNode filterType = column.get("filterType");
            if (!filterType.isString() || !COLUMN_FILTER_TYPES.contains(filterType.asString())) {
                throw new CompileException("tabular column filterType must be the identifiers key of a single filter, such as ssn or driversLicense: " + filterType);
            }
        }
    }

    private static void validateColumnStrategies(String where, JsonNode strategies,
                                                 Set<String> columnStrategies, Map<String, String> restricted, JsonNode properties) {
        boolean valid = strategies.isArray() && !strategies.isEmpty();
        if (valid) {
            for (JsonNode s : strategies) {
                if (!s.isObject()) {
                    valid = false;
                    break;
                }
            }
        }
        if (!valid) {
            throw new CompileException(where + " must be a non-empty list of strategies: " + strategies);
        }
        for (JsonNode strategy : strategies) {
            if (strategy.has("condition")) {
                throw new CompileException(
                        where + " cannot have a condition: a whole-column strategy replaces every cell");
            }
            JsonNode name = strategy.get("strategy");
            if (name == null) {  // the schema default, REDACT
                checkColumnStrategyKeys(where, strategy, properties);
                continue;
            }
            if (name.isString() && restricted.containsKey(name.asString())) {
                throw new CompileException(name.asString() + " is a " + restricted.get(name.asString())
                        + " strategy and cannot be applied to a column");
            }
            if (!name.isString() || !columnStrategies.contains(name.asString())) {
                throw new CompileException("Unknown strategy in " + where + ": " + name);
            }
            checkColumnStrategyKeys(where, strategy, properties);
        }
    }

    private static void checkColumnStrategyKeys(String where, JsonNode strategy, JsonNode properties) {
        for (String key : strategy.propertyNames()) {
            if (!properties.has(key)) {
                throw new CompileException("Unknown setting in " + where + ": " + key);
            }
            String expected = expectedValue(key, strategy.get(key), properties.get(key));
            if (expected != null) {
                throw new CompileException("Setting '" + key + "' in " + where + " must be " + expected);
            }
        }
    }

    /** Marks a boolean setting in {@link #WORD_SETTINGS} and {@link #EXCEL_SETTINGS}. */
    private static final List<String> BOOLEAN = List.of();

    /** {@code config.word} settings and their allowed values, or {@link #BOOLEAN}. */
    private static final Map<String, List<String>> WORD_SETTINGS = Map.of(
            "headersFooters", List.of("redact", "keep"),
            "comments", List.of("remove", "redact"),
            "trackedChanges", List.of("accept", "redact"),
            "hiddenText", List.of("remove", "redact"),
            "charts", List.of("redact", "keep"),
            "uninspectableObjects", List.of("remove", "keep"),
            "removeDocumentProperties", BOOLEAN,
            "highlight", BOOLEAN);

    /** {@code config.excel} settings and their allowed values, or {@link #BOOLEAN}. */
    private static final Map<String, List<String>> EXCEL_SETTINGS = Map.of(
            "printHeadersFooters", List.of("redact", "keep"),
            "charts", List.of("redact", "keep"),
            "formulaCaches", List.of("redact", "keep"),
            "pivotCaches", List.of("redact", "keep"),
            "uninspectableObjects", List.of("remove", "keep"),
            "removeDocumentProperties", BOOLEAN);

    /** {@code config.ocr} settings and their allowed values. */
    private static final Map<String, List<String>> OCR_SETTINGS = Map.of(
            "textSource", List.of("digital", "ocr"));

    /** Checks {@code config.word}, {@code config.excel}, or {@code config.ocr}, as {@link #validateEmail} does for email. */
    private static void validateDocumentSettings(String block, ObjectNode settings,
                                                 Map<String, List<String>> allowed) {
        for (String key : settings.propertyNames()) {
            JsonNode value = settings.get(key);
            List<String> values = allowed.get(key);
            if (values == null) {
                throw new CompileException("Unknown " + block + " setting: " + key);
            }
            if (values.isEmpty()) {
                if (!value.isBoolean()) {
                    throw new CompileException(block + " setting " + key + " must be TRUE or FALSE: " + value);
                }
            } else if (!value.isString() || !values.contains(value.asString())) {
                throw new CompileException(block + " setting " + key + " must be one of "
                        + String.join(", ", values) + ": " + value);
            }
        }
    }

    private static final Set<String> EMAIL_HEADER_SETTINGS =
            Set.of("removeTechnical", "removeIdentity", "removeDate", "removeSubject");

    /**
     * Checks {@code config.email} here rather than leaving it to schema
     * validation, so a misspelled setting fails at compile time with a clear
     * message instead of silently changing what an email keeps.
     */
    private static void validateEmail(ObjectNode email) {
        for (String key : email.propertyNames()) {
            JsonNode value = email.get(key);
            switch (key) {
                case "headers" -> {
                    if (!value.isObject()) {
                        throw new CompileException("email headers must be a setting list: " + value);
                    }
                    for (String header : value.propertyNames()) {
                        if (!EMAIL_HEADER_SETTINGS.contains(header)) {
                            throw new CompileException("Unknown email header setting: " + header);
                        }
                        if (!value.get(header).isBoolean()) {
                            throw new CompileException("email header setting " + header
                                    + " must be TRUE or FALSE: " + value.get(header));
                        }
                    }
                }
                case "attachments" -> {
                    if (!value.isString() || !Set.of("keep", "remove", "redact").contains(value.asString())) {
                        throw new CompileException(
                                "attachments must be one of keep, remove, redact: " + value);
                    }
                }
                case "inlineImages" -> {
                    if (!value.isString() || !Set.of("keep", "remove").contains(value.asString())) {
                        throw new CompileException("inlineImages must be one of keep, remove: " + value);
                    }
                }
                default -> throw new CompileException("Unknown email setting: " + key);
            }
        }
    }

    /**
     * Applies an optional {@code OPTIONS ( ... )} clause to the filter object a
     * statement produces. No-op when the clause is absent.
     */
    private void applyOptions(ObjectNode target, PhiSQLParser.OptionsClauseContext options) {
        if (options != null) {
            applySettings(target, options.settingList());
        }
    }

    /**
     * Writes each {@code key = value} setting onto {@code target}. Keys are the
     * Phileas schema property names (quoted when they collide with a keyword);
     * values may be scalars, nested objects {@code ( ... )}, or arrays
     * {@code [ ... ]}, so any schema structure is expressible. The schema (which
     * forbids additional properties) rejects an unknown key at validation time.
     */
    private void applySettings(ObjectNode target, PhiSQLParser.SettingListContext settings) {
        for (PhiSQLParser.SettingContext s : settings.setting()) {
            setOrMerge(target, settingKeyText(s.settingKey()), buildValue(s.settingValue()));
        }
    }

    /** Builds the JSON value for a setting: scalar, nested object, or array. */
    private JsonNode buildValue(PhiSQLParser.SettingValueContext value) {
        if (value.objectValue() != null) {
            ObjectNode obj = MAPPER.createObjectNode();
            applySettings(obj, value.objectValue().settingList());
            return obj;
        }
        if (value.arrayValue() != null) {
            ArrayNode arr = MAPPER.createArrayNode();
            for (PhiSQLParser.SettingValueContext element : value.arrayValue().settingValue()) {
                arr.add(buildValue(element));
            }
            return arr;
        }
        PhiSQLParser.LiteralContext literal = value.literal();
        if (literal.BOOLEAN_LITERAL() != null) {
            return MAPPER.getNodeFactory().booleanNode(Boolean.parseBoolean(literal.getText()));
        }
        if (literal.NUMERIC_LITERAL() != null) {
            String text = literal.getText();
            return text.contains(".")
                    ? MAPPER.getNodeFactory().numberNode(Double.parseDouble(text))
                    : MAPPER.getNodeFactory().numberNode(wholeNumber("Setting value", text));
        }
        if (literal.STRING_LITERAL() != null) {
            return MAPPER.getNodeFactory().stringNode(unquoteString(literal.getText()));
        }
        // Bare identifier: treated as a string value.
        return MAPPER.getNodeFactory().stringNode(literal.getText());
    }

    /** Sets key=value, merging into an existing object (so DETECT's
     * phEyeConfiguration and an OPTIONS phEyeConfiguration combine, for example). */
    private void setOrMerge(ObjectNode target, String key, JsonNode value) {
        JsonNode existing = target.get(key);
        if (value.isObject() && existing != null && existing.isObject()) {
            ((ObjectNode) existing).setAll((ObjectNode) value);
        } else {
            target.set(key, value);
        }
    }

    private String settingKeyText(PhiSQLParser.SettingKeyContext key) {
        return key.ID() != null ? key.ID().getText() : unquoteString(key.STRING_LITERAL().getText());
    }

    /**
     * The object at {@code field}, created when absent. OPTIONS and a strategy argument
     * can set a field to any value, so another type is an error (#136).
     */
    private static ObjectNode getOrCreateObject(ObjectNode parent, String field) {
        JsonNode existing = parent.get(field);
        if (existing == null) return parent.putObject(field);
        if (existing instanceof ObjectNode object) return object;
        throw new CompileException(field + " must be a setting list");
    }

    /** The list at {@code field}, created when absent; another type is an error (#136). */
    private static ArrayNode getOrCreateArray(ObjectNode parent, String field) {
        JsonNode existing = parent.get(field);
        if (existing == null) return parent.putArray(field);
        if (existing instanceof ArrayNode array) return array;
        throw new CompileException(field + " must be a list");
    }

    /**
     * Resolves the filter object an entity reference maps to, so an OPTIONS
     * clause can set its leaf properties. A simple entity maps to its
     * {@code identifiers.<field>} object; a custom-identifier reference maps to
     * its entry in {@code identifiers.identifiers[]}.
     */
    private ObjectNode resolveFilterNode(ObjectNode identifiers,
                                         PhiSQLParser.EntityTypeContext entityCtx) {
        if (entityCtx instanceof PhiSQLParser.SimpleEntityTypeContext simple) {
            Catalog.EntityType entity = catalog.getEntity(simple.getText());
            if (entity == null) {
                throw new CompileException("Unknown entity type: " + simple.getText());
            }
            return getOrCreateObject(identifiers, entity.phileasField());
        }
        if (entityCtx instanceof PhiSQLParser.CustomIdentifierContext custom) {
            return getOrCreateIdentifierEntry(
                    identifiers, unquoteString(custom.STRING_LITERAL().getText()));
        }
        throw new CompileException("Unsupported entity type form: " + entityCtx.getText());
    }

    private ObjectNode getOrCreateIdentifierEntry(ObjectNode identifiers, String classification) {
        ArrayNode list = getOrCreateArray(identifiers, "identifiers");
        for (int i = 0; i < list.size(); i++) {
            ObjectNode candidate = (ObjectNode) list.get(i);
            if (classification.equals(candidate.path("classification").asString())) {
                return candidate;
            }
        }
        ObjectNode entry = list.addObject();
        entry.put("classification", classification);
        return entry;
    }

    /**
     * Resolves the policy name from the expected name (typically a filename
     * basename) and the declared name (from the POLICY statement). Implements
     * the policy-naming rule defined in spec/v1.0/catalog/policy.yaml.
     */
    private static String resolvePolicyName(String expected, String declared) {
        if (expected != null && declared != null) {
            if (!normalizePolicyName(expected).equals(normalizePolicyName(declared))) {
                throw new CompileException(
                        "POLICY declaration name '" + declared
                                + "' does not match the expected name '" + expected
                                + "'. Either omit the POLICY statement or change it to match.");
            }
            return expected;
        }
        if (expected != null) return expected;
        return declared;
    }

    private static String normalizePolicyName(String name) {
        return name.replace('-', '_');
    }

    private static String basenameWithoutExtension(Path file) {
        String name = file.getFileName().toString();
        int dot = name.lastIndexOf('.');
        return dot > 0 ? name.substring(0, dot) : name;
    }

    // ------------------------------------------------------------------
    // REDACT
    // ------------------------------------------------------------------

    /**
     * Compiles a REDACT statement. Without WITH, each entity's filter is created
     * with no strategies, which every runtime redacts with the default format,
     * and strategies from other statements are left as they are (RFC #106).
     */
    private void compileRedact(PhiSQLParser.RedactStmtContext ctx, ObjectNode identifiers) {
        ObjectNode strategyJson = null;
        if (ctx.strategyExpr() != null) {
            strategyJson = buildStrategyObject(ctx.strategyExpr());
            if (ctx.predicate() != null) {
                strategyJson.put("condition", compilePredicate(ctx.predicate(), entityLabels(ctx.entityList())));
            }
        } else if (ctx.predicate() != null) {
            throw new CompileException("REDACT without WITH cannot have a WHERE clause: a condition belongs to a strategy, so write WITH REDACT WHERE ... or name another strategy");
        }
        for (PhiSQLParser.EntityTypeContext entityCtx : ctx.entityList().entityType()) {
            if (strategyJson != null) {
                appendStrategy(identifiers, entityCtx, strategyJson.deepCopy());
            }
            ObjectNode filter = resolveFilterNode(identifiers, entityCtx);
            if (ctx.optionsClause() != null) {
                if (entityCtx instanceof PhiSQLParser.CustomIdentifierContext) {
                    rejectIdentifierDefinitionOptions(ctx.optionsClause());
                }
                applyOptions(filter, ctx.optionsClause());
            }
        }
    }

    // ------------------------------------------------------------------
    // DEIDENTIFY
    // ------------------------------------------------------------------

    private void compileDeidentify(PhiSQLParser.DeidentifyStmtContext ctx, ObjectNode identifiers) {
        for (PhiSQLParser.EntityAssignmentContext assignment : ctx.entityAssignment()) {
            ObjectNode strategyJson = buildStrategyObject(assignment.strategyExpr());
            appendStrategy(identifiers, assignment.entityType(), strategyJson);
            if (assignment.optionsClause() != null) {
                if (assignment.entityType() instanceof PhiSQLParser.CustomIdentifierContext) {
                    rejectIdentifierDefinitionOptions(assignment.optionsClause());
                }
                applyOptions(resolveFilterNode(identifiers, assignment.entityType()),
                        assignment.optionsClause());
            }
        }
    }

    // ------------------------------------------------------------------
    // IGNORE
    // ------------------------------------------------------------------

    private void compileIgnore(PhiSQLParser.IgnoreStmtContext ctx,
                               ObjectNode identifiers,
                               ObjectNode policyJson) {
        boolean isTerms = ctx.TERMS() != null;
        boolean scoped = ctx.entityList() != null;

        if (scoped && ctx.optionsClause() != null) {
            // A scoped IGNORE writes a bare string into the entity's `ignored`
            // array (or a {pattern} object); there is no object to carry options.
            throw new CompileException(
                    "OPTIONS is not supported on a scoped IGNORE ... FOR; set per-filter "
                            + "options on the entity's REDACT/DEIDENTIFY statement instead.");
        }

        if (isTerms) {
            List<String> terms = ctx.stringList().STRING_LITERAL().stream()
                    .map(TerminalNode::getText)
                    .map(Compiler::unquoteString)
                    .toList();
            if (scoped) {
                for (PhiSQLParser.EntityTypeContext entityCtx : ctx.entityList().entityType()) {
                    ObjectNode entityNode = getOrCreateEntityNode(identifiers, entityCtx);
                    ArrayNode ignored = getOrCreateArray(entityNode, "ignored");
                    for (String term : terms) {
                        ignored.add(term);
                    }
                }
            } else {
                // Scope-less IGNORE TERMS compiles to the top-level `ignored` array,
                // which is a list of named term-list objects per the Phileas schema.
                // OPTIONS set the object's other leaf fields (name, caseSensitive, files).
                ArrayNode topLevel = getOrCreateArray(policyJson, "ignored");
                ObjectNode termsObject = topLevel.addObject();
                ArrayNode termsArray = termsObject.putArray("terms");
                for (String term : terms) {
                    termsArray.add(term);
                }
                applyOptions(termsObject, ctx.optionsClause());
            }
            return;
        }

        // PATTERN
        String pattern = unquoteString(ctx.STRING_LITERAL().getText());
        if (scoped) {
            for (PhiSQLParser.EntityTypeContext entityCtx : ctx.entityList().entityType()) {
                ObjectNode entityNode = getOrCreateEntityNode(identifiers, entityCtx);
                ArrayNode ignoredPatterns = getOrCreateArray(entityNode, "ignoredPatterns");
                ignoredPatterns.addObject().put("pattern", pattern);
            }
        } else {
            ArrayNode topLevel = getOrCreateArray(policyJson, "ignoredPatterns");
            ObjectNode patternObject = topLevel.addObject();
            patternObject.put("pattern", pattern);
            // OPTIONS set the ignoredPattern object's other leaf field (name).
            applyOptions(patternObject, ctx.optionsClause());
        }
    }

    // ------------------------------------------------------------------
    // DEFINE IDENTIFIER (custom regex identifiers)
    // ------------------------------------------------------------------

    private void compileDefineIdentifier(PhiSQLParser.DefineIdentifierStmtContext ctx,
                                         ObjectNode identifiers) {
        String classification = unquoteString(ctx.classification.getText());
        String pattern = unquoteString(ctx.pattern.getText());
        rejectIdentifierDefinitionOptions(ctx.optionsClause());
        int group = groupNumber(ctx);

        ObjectNode strategyJson = buildStrategyObject(ctx.strategyExpr());
        if (ctx.predicate() != null) {
            strategyJson.put("condition", compilePredicate(ctx.predicate(), List.of("custom identifiers")));
        }

        ArrayNode identifierList = getOrCreateArray(identifiers, "identifiers");

        // Reuse an existing entry with this classification if present.
        ObjectNode entry = null;
        for (int i = 0; i < identifierList.size(); i++) {
            ObjectNode candidate = (ObjectNode) identifierList.get(i);
            if (classification.equals(candidate.path("classification").asString())) {
                entry = candidate;
                break;
            }
        }
        if (entry == null) {
            entry = identifierList.addObject();
            entry.put("classification", classification);
        } else if (entry.has("pattern")) {
            checkSameIdentifierDefinition(entry, classification, pattern, group, ctx);
        }
        entry.put("pattern", pattern);
        if (ctx.groupNumber != null) {
            entry.put("groupNumber", group);
        }
        if (ctx.sensitivity != null) {
            entry.put("caseSensitive", ctx.sensitivity.getType() == PhiSQLParser.SENSITIVE);
        }

        ArrayNode strategies = getOrCreateArray(entry, "identifierFilterStrategies");
        strategies.add(strategyJson);
        applyOptions(entry, ctx.optionsClause());
        validateIdentifierCueWords(classification, entry.path("cueWords"));
    }

    /**
     * Rejects an OPTIONS key that would change what a custom identifier matches or
     * its classification (RFC #92). It would replace the DEFINE IDENTIFIER's own
     * value without any warning. Only the keys of the OPTIONS clause itself count,
     * not keys in a nested value such as {@code ignoredPatterns}.
     */
    private void rejectIdentifierDefinitionOptions(PhiSQLParser.OptionsClauseContext options) {
        if (options == null) {
            return;
        }
        for (PhiSQLParser.SettingContext setting : options.settingList().setting()) {
            String key = settingKeyText(setting.settingKey());
            if (IDENTIFIER_DEFINITION_FIELDS.contains(key)) {
                throw new CompileException("OPTIONS cannot set '" + key + "' on a custom identifier. "
                        + "Set it in DEFINE IDENTIFIER: the classification, MATCHING, GROUP, and CASE.");
            }
        }
    }

    /**
     * Reads a number that must be whole, or throws a compile error. It must fit in
     * 32 bits, as the Java and .NET Phileas runtimes read it into an int.
     */
    private static int wholeNumber(String name, String text) {
        if (!text.matches("-?[0-9]+")) {
            throw new CompileException(name + " must be a whole number; got " + text);
        }
        try {
            return Integer.parseInt(text);
        } catch (NumberFormatException e) {
            throw new CompileException(name + " is out of range; got " + text);
        }
    }

    /** The GROUP of a DEFINE IDENTIFIER, or the schema default of 0 when left out. */
    private static int groupNumber(PhiSQLParser.DefineIdentifierStmtContext ctx) {
        if (ctx.groupNumber == null) {
            return 0;
        }
        String text = ctx.groupNumber.getText();
        int group = wholeNumber("GROUP", text);
        if (group < 0) {
            throw new CompileException("GROUP must be 0 or more; got " + text);
        }
        return group;
    }

    /**
     * A classification has one pattern (RFC #92). A later DEFINE IDENTIFIER for
     * a classification that already has one must repeat its pattern, GROUP, and
     * CASE; otherwise it would replace the earlier pattern, and the values only
     * that pattern matches would no longer be redacted. A left-out GROUP or CASE
     * counts as its schema default (0 and sensitive).
     */
    private static void checkSameIdentifierDefinition(ObjectNode entry, String classification,
                                                      String pattern, int group,
                                                      PhiSQLParser.DefineIdentifierStmtContext ctx) {
        String differs = null;
        if (!MAPPER.getNodeFactory().stringNode(pattern).equals(entry.get("pattern"))) {
            differs = "pattern";
        } else if (!jsonText(entry.get("groupNumber"), "0").equals(String.valueOf(group))) {
            differs = "GROUP";
        } else if (!jsonText(entry.get("caseSensitive"), "true").equals(ctx.sensitivity == null
                ? "true" : String.valueOf(ctx.sensitivity.getType() == PhiSQLParser.SENSITIVE))) {
            differs = "CASE";
        }
        if (differs != null) {
            throw new CompileException("Custom identifier '" + classification
                    + "' is already defined with a different " + differs
                    + ". A classification has one pattern: combine the patterns into one,"
                    + " or use a different classification.");
        }
    }

    private static String jsonText(JsonNode node, String whenMissing) {
        return node == null ? whenMissing : node.toString();
    }

    // ------------------------------------------------------------------
    // DEFINE DICTIONARY (custom dictionary filters)
    // ------------------------------------------------------------------

    private void compileDefineDictionary(PhiSQLParser.DefineDictionaryStmtContext ctx,
                                         ObjectNode identifiers) {
        ArrayNode dictionaries = getOrCreateArray(identifiers, "dictionaries");
        ObjectNode entry = dictionaries.addObject();
        entry.put("classification", unquoteString(ctx.classification.getText()));

        ArrayNode terms = entry.putArray("terms");
        for (TerminalNode t : ctx.stringList().STRING_LITERAL()) {
            terms.add(unquoteString(t.getText()));
        }

        if (ctx.FUZZY() != null) {
            entry.put("fuzzy", true);
            if (ctx.sensitivity != null) {
                String level = ctx.sensitivity.getText().toLowerCase(Locale.ROOT);
                if (!SENSITIVITY_LEVELS.contains(level)) {
                    throw new CompileException(
                            "SENSITIVITY must be one of " + SENSITIVITY_LEVELS + "; got '" + level + "'");
                }
                entry.put("sensitivity", level);
            }
        }
        if (ctx.capitalized != null) {
            entry.put("capitalized", true);
        }

        entry.putArray("customFilterStrategies").add(buildStrategyObject(ctx.strategyExpr()));
        applyOptions(entry, ctx.optionsClause());
    }

    // ------------------------------------------------------------------
    // DEFINE SECTION (start/end pattern redaction)
    // ------------------------------------------------------------------

    private void compileDefineSection(PhiSQLParser.DefineSectionStmtContext ctx,
                                      ObjectNode identifiers) {
        ArrayNode sections = getOrCreateArray(identifiers, "sections");
        ObjectNode entry = sections.addObject();
        entry.put("startPattern", unquoteString(ctx.startPattern.getText()));
        entry.put("endPattern", unquoteString(ctx.endPattern.getText()));
        entry.putArray("sectionFilterStrategies").add(buildStrategyObject(ctx.strategyExpr()));
        applyOptions(entry, ctx.optionsClause());
    }

    // ------------------------------------------------------------------
    // DEFINE GENERATOR (named, reusable replacement generator)
    // ------------------------------------------------------------------

    private void compileDefineGenerator(PhiSQLParser.DefineGeneratorStmtContext ctx,
                                        ObjectNode policyJson) {
        ObjectNode generators = getOrCreateObject(policyJson, "generators");
        String name = unquoteString(ctx.generatorName.getText());
        if (generators.has(name)) {
            throw new CompileException("Duplicate generator name: '" + name + "'");
        }
        if (ctx.optionsClause() != null && ctx.optionsClause().settingList().setting().stream()
                .anyMatch(s -> settingKeyText(s.settingKey()).equals("type"))) {
            throw new CompileException("OPTIONS cannot set 'type' on a generator. Set it with TYPE.");
        }
        String generatorType = unquoteString(ctx.generatorType.getText());
        if (!generatorTypes.contains(generatorType)) {
            throw new CompileException("Generator type must be one of " + String.join(", ", generatorTypes)
                    + "; got '" + generatorType + "'");
        }
        ObjectNode generator = generators.putObject(name);
        generator.put("type", generatorType);
        applyOptions(generator, ctx.optionsClause());
    }

    // ------------------------------------------------------------------
    // DEFINE CLASSIFIER (named decision model, RFC #56)
    // ------------------------------------------------------------------

    static final String CLASSIFIER_WARNING = "DEFINE CLASSIFIER declares a decision model, which only Phileas "
            + "Java 4.7.0 and later supports; the Python and .NET Phileas runtimes do not support it yet.";

    /**
     * Compiles DEFINE CLASSIFIER into the top-level classifiers, checking its type
     * and options against spec/v1.0/catalog/classifiers.yaml. CLASSIFIER is matched
     * as an identifier, so any other word in its place is rejected here.
     */
    private void compileDefineClassifier(PhiSQLParser.DefineClassifierStmtContext ctx, ObjectNode policyJson) {
        String keyword = ctx.classifierKeyword.getText();
        if (!"CLASSIFIER".equalsIgnoreCase(keyword)) {
            throw new CompileException("Unknown DEFINE statement '" + keyword
                    + "': DEFINE takes CLASSIFIER, DICTIONARY, GENERATOR, IDENTIFIER, or SECTION");
        }
        ObjectNode classifiers = getOrCreateObject(policyJson, "classifiers");
        String name = unquoteString(ctx.classifierName.getText());
        if (classifiers.has(name)) {
            throw new CompileException("Duplicate classifier name: '" + name + "'");
        }
        String typeName = unquoteString(ctx.classifierType.getText());
        Catalog.ClassifierType type = catalog.classifiers().types().get(typeName);
        if (type == null) {
            throw new CompileException("Unknown classifier type '" + typeName + "' for classifier '" + name
                    + "'; the types are: " + String.join(", ", catalog.classifiers().types().keySet()));
        }
        ObjectNode classifier = classifiers.putObject(name);
        classifier.put("type", typeName);
        applyOptions(classifier, ctx.optionsClause());
        // A quoted 'type' in OPTIONS would replace the TYPE clause's value.
        if (!typeName.equals(classifier.path("type").asString(null))) {
            throw new CompileException("Unsupported classifier option 'type' on classifier '" + name + "'");
        }

        for (Map.Entry<String, JsonNode> option : classifier.properties()) {
            if (option.getKey().equals("type")) {
                continue;
            }
            Catalog.ClassifierOption spec = type.options().get(option.getKey());
            if (spec == null) {
                throw new CompileException("Unsupported classifier option '" + option.getKey()
                        + "' on classifier '" + name + "'");
            }
            JsonNode value = option.getValue();
            boolean valid = "integer".equals(spec.type())
                    ? isWholeNumber(value, spec.minimum() == null ? Integer.MIN_VALUE : spec.minimum().intValue())
                    : value.isString() && !value.asString().isBlank();
            if (!valid) {
                throw new CompileException("Invalid classifier option '" + option.getKey() + "' on classifier '"
                        + name + "': must be " + ("integer".equals(spec.type())
                        ? "a whole number of at least " + spec.minimum() : "a non-empty string"));
            }
            if (spec.pattern() != null && !value.asString().matches(spec.pattern())) {
                throw new CompileException("Invalid classifier option '" + option.getKey() + "' on classifier '"
                        + name + "': must be " + spec.must());
            }
        }
        for (Catalog.ClassifierOption spec : type.options().values()) {
            if (spec.required() && !classifier.has(spec.name())) {
                throw new CompileException("Missing classifier option '" + spec.name() + "' on classifier '"
                        + name + "'");
            }
        }
    }

    /**
     * Checks every filter's classifications against spec/v1.0/catalog/classifiers.yaml,
     * after all statements, so a classifier may be defined after the filter that names it.
     */
    private void validateClassifications(ObjectNode policyJson) {
        Catalog.Classifiers spec = catalog.classifiers();
        JsonNode declared = policyJson.path("classifiers");
        for (Map.Entry<String, JsonNode> identifier : policyJson.path("identifiers").properties()) {
            List<JsonNode> filters = new ArrayList<>();
            if (identifier.getValue().isArray()) identifier.getValue().forEach(filters::add);
            else filters.add(identifier.getValue());
            for (JsonNode filter : filters) {
                if (filter.isObject() && filter.has("classifications")) {
                    validateClassifications(identifier.getKey(), filter.get("classifications"), spec, declared);
                }
            }
        }
    }

    private static void validateClassifications(String field, JsonNode classifications, Catalog.Classifiers spec,
                                                JsonNode declared) {
        Catalog.ClassificationFilter filter = spec.filters().get(field);
        if (filter == null) {
            throw new CompileException("Filter '" + field + "' does not support classifications");
        }
        String invalid = "Invalid classifications on '" + field + "': ";
        if (!classifications.isArray() || classifications.size() != 1 || !classifications.get(0).isObject()) {
            throw new CompileException(invalid + "must be a list of one entry, written classifications = [( ... )]");
        }
        JsonNode entry = classifications.get(0);
        for (String key : entry.propertyNames()) {
            if (!spec.entryRequired().contains(key) && !spec.entryOptional().contains(key)) {
                throw new CompileException(invalid + "unsupported key '" + key + "'");
            }
        }
        for (String key : spec.entryRequired()) {
            if (!entry.has(key)) {
                throw new CompileException(invalid + "missing '" + key + "'");
            }
        }
        for (String key : List.of("classifier", "question")) {
            if (!entry.get(key).isString() || entry.get(key).asString().isBlank()) {
                throw new CompileException(invalid + "'" + key + "' must be a non-empty string");
            }
        }
        if (entry.has("mode") && !entry.get("mode").isString()) {
            throw new CompileException(invalid + "'mode' must be one of: " + String.join(", ", spec.modes()));
        }
        if (entry.has("mode") && !spec.modes().contains(entry.get("mode").asString())) {
            throw new CompileException(invalid + "unknown mode '" + entry.get("mode").asString()
                    + "'; the modes are: " + String.join(", ", spec.modes()));
        }

        List<String> classes = new ArrayList<>(filter.classes());
        classes.add(filter.unknown());
        JsonNode answers = entry.get("answers");
        if (!answers.isObject()) {
            throw new CompileException(invalid + "'answers' must be a setting list");
        }
        // The model's choice is the answer's text, so two classes with the same text could not be told apart.
        Map<String, String> classOfText = new java.util.HashMap<>();
        for (Map.Entry<String, JsonNode> answer : answers.properties()) {
            if (!classes.contains(answer.getKey())) {
                throw new CompileException(invalid + "answers has a class '" + answer.getKey() + "' that "
                        + field + " does not have; its classes are: " + String.join(", ", classes));
            }
            if (!answer.getValue().isString() || answer.getValue().asString().isBlank()) {
                throw new CompileException(invalid + "the answer for '" + answer.getKey()
                        + "' must be a non-empty string");
            }
            String other = classOfText.putIfAbsent(answer.getValue().asString(), answer.getKey());
            if (other != null) {
                throw new CompileException(invalid + "the answers for '" + other + "' and '" + answer.getKey()
                        + "' are the same, so the model's choice would not say which class it means");
            }
        }
        if (!answers.has(filter.unknown())) {
            throw new CompileException(invalid + "answers must include '" + filter.unknown() + "'");
        }
        if (answers.size() < 2) {
            throw new CompileException(invalid + "answers needs a class other than '" + filter.unknown() + "'");
        }

        if (entry.has("thresholds")) {
            JsonNode thresholds = entry.get("thresholds");
            if (!thresholds.isObject()) {
                throw new CompileException(invalid + "'thresholds' must be a setting list");
            }
            for (Map.Entry<String, JsonNode> threshold : thresholds.properties()) {
                String cls = threshold.getKey();
                if (cls.equals(filter.unknown())) {
                    throw new CompileException(invalid + "'" + cls + "' takes no threshold");
                }
                if (!answers.has(cls)) {
                    throw new CompileException(invalid + "the threshold for '" + cls + "' has no answer");
                }
                JsonNode value = threshold.getValue();
                if (!value.isNumber() || value.asDouble() < 0 || value.asDouble() > 1) {
                    throw new CompileException(invalid + "the threshold for '" + cls
                            + "' must be a number from 0 to 1");
                }
            }
        }

        String classifier = entry.get("classifier").asString();
        if (!declared.has(classifier)) {
            throw new CompileException("Undeclared classifier '" + classifier + "' in the classifications of '"
                    + field + "'");
        }
    }

    // ------------------------------------------------------------------
    // DETECT PHEYE (AI / NER detection)
    // ------------------------------------------------------------------

    private void compileDetect(PhiSQLParser.DetectStmtContext ctx, ObjectNode identifiers) {
        ObjectNode strategyJson = buildStrategyObject(ctx.strategyExpr());
        if (ctx.predicate() != null) {
            strategyJson.put("condition", compilePredicate(ctx.predicate(), List.of("DETECT PHEYE")));
        }

        ArrayNode pheyes = getOrCreateArray(identifiers, "pheyes");
        ObjectNode pheye = pheyes.addObject();
        pheye.putArray("phEyeFilterStrategies").add(strategyJson);

        boolean hasLabels = ctx.stringList() != null;
        boolean hasEndpoint = ctx.endpoint != null;
        boolean hasModel = ctx.model != null;
        if (hasLabels || hasEndpoint || hasModel) {
            ObjectNode config = pheye.putObject("phEyeConfiguration");
            if (hasEndpoint) {
                config.put("endpoint", unquoteString(ctx.endpoint.getText()));
            }
            if (hasLabels) {
                ArrayNode labels = config.putArray("labels");
                for (TerminalNode t : ctx.stringList().STRING_LITERAL()) {
                    labels.add(unquoteString(t.getText()));
                }
            }
            if (hasModel) {
                config.put("modelPath", unquoteString(ctx.model.getText()));
            }
        }
        applyOptions(pheye, ctx.optionsClause());
    }

    // ------------------------------------------------------------------
    // Strategy translation
    // ------------------------------------------------------------------

    private ObjectNode buildStrategyObject(PhiSQLParser.StrategyExprContext ctx) {
        String strategyName = ctx.strategyName().getText();
        Catalog.Strategy strategy = catalog.getStrategy(strategyName);
        if (strategy == null) {
            throw new CompileException("Unknown strategy: " + strategyName);
        }

        ObjectNode out = MAPPER.createObjectNode();
        out.put("strategy", strategy.phileasEnum());
        boolean scopeGiven = false;

        if (ctx.strategyArgs() != null) {
            for (PhiSQLParser.NamedArgContext argCtx : ctx.strategyArgs().namedArg()) {
                String argName = argCtx.argName.getText();
                Catalog.StrategyArg arg = strategy.findArg(argName);
                if (arg != null && argCtx.settingValue().literal() != null) {
                    // Catalogued argument with a scalar value: validate and map it
                    // (handles aliases like days -> shiftDays and enum checks).
                    placeArgValue(out, arg, argCtx.settingValue().literal());
                    scopeGiven |= "scope".equals(arg.name());
                } else if (argName.equals("strategy")) {
                    // A schema property, but the strategy is already named (#134).
                    throw new CompileException(strategy.name() + " argument 'strategy' at line "
                            + argCtx.argName.getLine() + " is not allowed: the strategy is already "
                            + strategy.name());
                } else {
                    // Any other strategy property (salt, condition, truncateDirection,
                    // anonymizationCandidates, ...) passes through by its schema name.
                    setOrMerge(out, argName, buildValue(argCtx.settingValue()));
                }
            }
        }

        // STATIC_REPLACE has nothing to substitute without a value; the catalog
        // marks the argument required (strategies.yaml). Reject the omission
        // rather than emitting a malformed strategy.
        if ("STATIC_REPLACE".equals(strategy.phileasEnum()) && !out.has("staticReplacement")) {
            throw new CompileException("STATIC_REPLACE requires argument 'value'");
        }
        // A fixed or keyed shift is the same in every scope, so SHIFT's scope
        // only means something with random=TRUE. The passthrough spelling
        // (replacementScope=) is left alone.
        if ("SHIFT".equals(strategy.phileasEnum()) && scopeGiven
                && !out.path("shiftRandom").asBoolean(false)) {
            throw new CompileException("SHIFT argument 'scope' needs random=TRUE");
        }
        return out;
    }

    private void placeArgValue(ObjectNode strategyObj,
                               Catalog.StrategyArg arg,
                               PhiSQLParser.LiteralContext literal) {
        String text = literal.getText();
        String type = arg.type() == null ? "string" : arg.type();

        // A dotted field (shiftKey.key) sets a property of an object property.
        String[] path = arg.phileasField().split("\\.");
        ObjectNode target = strategyObj;
        for (int i = 0; i < path.length - 1; i++) {
            target = getOrCreateObject(target, path[i]);
        }
        String field = path[path.length - 1];

        switch (type) {
            case "string" -> target.put(field, parseStringLiteral(text));
            case "integer" -> target.put(field, wholeNumber("Argument '" + arg.name() + "'", text));
            case "boolean" -> target.put(field, Boolean.parseBoolean(text));
            case "enum", "entity" -> {
                String raw = stripQuotesIfPresent(text);
                // Only ASCII is folded: Unicode upper-casing can turn other letters into ASCII ones.
                String value = raw.chars().allMatch(c -> c < 128) ? raw.toUpperCase(Locale.ROOT) : raw;
                if (!arg.enumValues().contains(value)) {
                    throw new CompileException(
                            "Argument '" + arg.name() + "' must be one of "
                                    + arg.enumValues() + "; got '" + value + "'");
                }
                // An entity argument is written as the entity type's Phileas key.
                target.put(field, type.equals("entity") ? catalog.getEntity(value).phileasField() : value);
            }
            default -> throw new CompileException("Unsupported argument type: " + type);
        }
    }

    // ------------------------------------------------------------------
    // Entity placement
    // ------------------------------------------------------------------

    private void appendStrategy(ObjectNode identifiers,
                                PhiSQLParser.EntityTypeContext entityCtx,
                                ObjectNode strategyObj) {
        if (entityCtx instanceof PhiSQLParser.SimpleEntityTypeContext simple) {
            Catalog.EntityType entity = catalog.getEntity(simple.getText());
            if (entity == null) {
                throw new CompileException("Unknown entity type: " + simple.getText());
            }
            ObjectNode entityNode = (ObjectNode) identifiers.get(entity.phileasField());
            if (entityNode == null) {
                entityNode = identifiers.putObject(entity.phileasField());
            }
            ArrayNode strategies = getOrCreateArray(entityNode, entity.phileasStrategiesField());
            strategies.add(strategyObj);
            return;
        }
        if (entityCtx instanceof PhiSQLParser.CustomIdentifierContext custom) {
            String classification = unquoteString(custom.STRING_LITERAL().getText());
            ArrayNode identifierList = getOrCreateArray(identifiers, "identifiers");
            // Reuse the entry with this classification if it already exists.
            ObjectNode entry = null;
            for (int i = 0; i < identifierList.size(); i++) {
                ObjectNode candidate = (ObjectNode) identifierList.get(i);
                if (classification.equals(candidate.path("classification").asString())) {
                    entry = candidate;
                    break;
                }
            }
            if (entry == null) {
                entry = identifierList.addObject();
                entry.put("classification", classification);
            }
            ArrayNode strategies = getOrCreateArray(entry, "identifierFilterStrategies");
            strategies.add(strategyObj);
            return;
        }
        throw new CompileException("Unsupported entity type form: " + entityCtx.getText());
    }

    private ObjectNode getOrCreateEntityNode(ObjectNode identifiers,
                                             PhiSQLParser.EntityTypeContext entityCtx) {
        if (entityCtx instanceof PhiSQLParser.SimpleEntityTypeContext simple) {
            Catalog.EntityType entity = catalog.getEntity(simple.getText());
            if (entity == null) {
                throw new CompileException("Unknown entity type: " + simple.getText());
            }
            ObjectNode entityNode = (ObjectNode) identifiers.get(entity.phileasField());
            if (entityNode == null) {
                entityNode = identifiers.putObject(entity.phileasField());
            }
            return entityNode;
        }
        throw new CompileException(
                "IGNORE clauses scoped to custom identifiers are not supported in v1.0.");
    }

    // ------------------------------------------------------------------
    // Predicate translation
    // ------------------------------------------------------------------

    /**
     * Compiles a WHERE predicate on a strategy applied to {@code targets}, which name
     * entity types or the kind of target a statement redacts.
     */
    private String compilePredicate(PhiSQLParser.PredicateContext ctx, List<String> targets) {
        if (ctx instanceof PhiSQLParser.ConfidencePredicateContext c) {
            return "confidence " + phileasCompareOp(c.compareOp().getText()) + " " + c.NUMERIC_LITERAL().getText();
        }
        if (ctx instanceof PhiSQLParser.FieldPredicateContext f) {
            return compileFieldPredicate(f, targets);
        }
        if (ctx instanceof PhiSQLParser.ClassPredicateContext c) {
            return compileClassPredicate(c, targets);
        }
        if (ctx instanceof PhiSQLParser.ParenPredicateContext p) {
            return "( " + compilePredicate(p.predicate(), targets) + " )";
        }
        if (ctx instanceof PhiSQLParser.LogicalPredicateContext l) {
            String op = l.AND() != null ? "and" : "or";
            return compilePredicate(l.predicate(0), targets) + " " + op + " "
                    + compilePredicate(l.predicate(1), targets);
        }
        throw new CompileException("Unsupported predicate form: " + ctx.getText());
    }

    private String compileFieldPredicate(PhiSQLParser.FieldPredicateContext ctx, List<String> targets) {
        Catalog.Predicate predicate = requirePredicate(ctx.field.getText());
        String name = predicate.name();
        String op = ctx.fieldOp().getText().toUpperCase(Locale.ROOT);
        if (predicate.classOps().contains(op)) {
            throw new CompileException(name + " " + op + " takes a class name without quotes, such as BIRTHDATE");
        }
        if (!predicate.compareOps().contains(op)) {
            throw new CompileException(name + " does not support the operator " + op);
        }
        checkApplies(name, predicate.entities(), targets);
        String value = ctx.value.getText();
        boolean isString = value.startsWith("'");
        if ("string".equals(predicate.valueType())) {
            if (!isString) {
                throw new CompileException(name + " compares with a string, not a number");
            }
            value = unquoteString(value);
            if (value.chars().anyMatch(c -> "\"\\\r\n".indexOf(c) >= 0)) {
                throw new CompileException(name + " compares with a string that contains a double quote, a backslash, "
                        + "or a line break, which a Phileas condition cannot hold");
            }
        } else {
            if (isString) {
                throw new CompileException(name + " compares with a number, not a string");
            }
            if ("integer".equals(predicate.valueType()) && !value.matches("[0-9]+")) {
                throw new CompileException(name + " compares with a whole number of 0 or more, not " + value);
            }
        }
        return predicate.phileasTemplate().replace("{op}", predicate.phileasOp(op)).replace("{value}", value);
    }

    private String compileClassPredicate(PhiSQLParser.ClassPredicateContext ctx, List<String> targets) {
        Catalog.Predicate predicate = requirePredicate(ctx.field.getText());
        String written = ctx.notOp == null ? ctx.isOp.getText() : ctx.isOp.getText() + " " + ctx.notOp.getText();
        String op = written.toUpperCase(Locale.ROOT);
        if (!predicate.classOps().contains(op)) {
            throw new CompileException(predicate.name() + " does not support the operator " + op);
        }
        String className = ctx.conditionClass().children.stream()
                .map(org.antlr.v4.runtime.tree.ParseTree::getText)
                .collect(java.util.stream.Collectors.joining(" "));
        Catalog.ConditionClass conditionClass = catalog.getConditionClass(predicate.name(), className);
        if (conditionClass == null) {
            throw new CompileException("Unknown class for " + predicate.name() + " " + op + ": " + className);
        }
        checkApplies(predicate.name() + " " + op + " " + conditionClass.name(), conditionClass.entities(), targets);
        return predicate.classTemplate().replace("{op}", predicate.phileasOp(op))
                .replace("{class}", conditionClass.phileasClass());
    }

    private Catalog.Predicate requirePredicate(String name) {
        Catalog.Predicate predicate = catalog.getPredicate(name);
        if (predicate == null) throw new CompileException("Unknown predicate: " + name);
        return predicate;
    }

    /** Names each member of an entity list for the predicate checks, as the catalog writes it. */
    private static List<String> entityLabels(PhiSQLParser.EntityListContext ctx) {
        return ctx.entityType().stream()
                .map(e -> e instanceof PhiSQLParser.CustomIdentifierContext
                        ? "custom identifiers" : e.getText().toUpperCase(Locale.ROOT))
                .toList();
    }

    /** Rejects a predicate on a target it does not apply to; no entities means every target. */
    private static void checkApplies(String what, List<String> entities, List<String> targets) {
        for (String target : targets) {
            if (!entities.isEmpty() && !entities.contains(target)) {
                throw new CompileException(what + " applies only to " + String.join(", ", entities)
                        + ", not " + target);
            }
        }
    }

    /**
     * PhiSQL writes equality as {@code =}; the Phileas condition grammar spells it
     * {@code ==} (spec/v1.0/catalog/predicates.yaml, phileas_ops; RFC #58).
     */
    private static String phileasCompareOp(String op) {
        return "=".equals(op) ? "==" : op;
    }

    static final String DISCOVERY_WARNING = "discovery statements are not compiled to a redaction policy yet.";

    /** Names a discovery statement and its line, e.g. {@code FIND PII at line 3}. */
    private static String describeDiscovery(PhiSQLParser.DiscoveryStmtContext ctx) {
        String verb;
        if (ctx instanceof PhiSQLParser.FindPiiStmtContext) verb = "FIND PII";
        else if (ctx instanceof PhiSQLParser.DiscoverEntitiesStmtContext) verb = "DISCOVER ENTITIES";
        else if (ctx instanceof PhiSQLParser.ScanStmtContext) verb = "SCAN";
        else verb = "SELECT ... FROM findings";
        return verb + " at line " + ctx.getStart().getLine();
    }

    /**
     * Rejects a strategy argument that sets a property the strategy definition of the
     * filter being redacted does not have (RFC #131), or sets one to a value the
     * definition does not allow (RFC #142), in source order.
     */
    private void checkStrategyArguments(org.antlr.v4.runtime.tree.ParseTree node) {
        if (node instanceof PhiSQLParser.RedactStmtContext redact) {
            if (redact.strategyExpr() == null) return;
            for (PhiSQLParser.EntityTypeContext entity : redact.entityList().entityType()) {
                checkArguments(redact.strategyExpr(), strategyDef(entity));
            }
        } else if (node instanceof PhiSQLParser.EntityAssignmentContext assignment) {
            checkArguments(assignment.strategyExpr(), strategyDef(assignment.entityType()));
        } else if (node instanceof PhiSQLParser.StrategyExprContext expr) {
            checkArguments(expr, BASE_STRATEGY_DEF);
        } else {
            for (int i = 0; i < node.getChildCount(); i++) {
                checkStrategyArguments(node.getChild(i));
            }
        }
    }

    /** Strategy properties with their own checks, validateHmacFields and validateShiftKeys. */
    private static final Set<String> SEPARATELY_CHECKED = Set.of("hmacLength", "hmacFormat", "shiftKey");

    /**
     * What a strategy property's schema allows, when it does not allow {@code value};
     * null when it does (RFC #142).
     */
    private static String expectedValue(String name, JsonNode value, JsonNode schema) {
        if (SEPARATELY_CHECKED.contains(name)) return null;
        if (schema.has("enum")) {
            List<String> allowed = new java.util.ArrayList<>();
            schema.get("enum").forEach(e -> allowed.add(e.asString()));
            return value.isString() && allowed.contains(value.asString()) ? null : "one of " + String.join(", ", allowed);
        }
        List<String> types = new java.util.ArrayList<>();
        if (schema.path("type").isArray()) schema.get("type").forEach(t -> types.add(t.asString()));
        else types.add(schema.path("type").asString());
        if (types.stream().anyMatch(t -> valueMatches(value, t, schema))) return null;
        return String.join(" or ", types.stream().map(t -> describeType(t, schema)).toList());
    }

    private static boolean valueMatches(JsonNode value, String type, JsonNode schema) {
        return switch (type) {
            case "string" -> {
                if (!value.isString()) yield false;
                String text = value.asString();
                int length = text.codePointCount(0, text.length());
                yield length >= schema.path("minLength").asInt(0)
                        && (!schema.has("maxLength") || length <= schema.get("maxLength").asInt());
            }
            case "integer" -> value.isNumber() && Double.isFinite(value.asDouble())
                    && value.asDouble() == Math.rint(value.asDouble())
                    && (!schema.has("minimum") || value.asDouble() >= schema.get("minimum").asInt())
                    && (!schema.has("maximum") || value.asDouble() <= schema.get("maximum").asInt());
            case "boolean" -> value.isBoolean();
            case "array", "object" -> {
                boolean strings = type.equals("array") ? value.isArray() : value.isObject();
                for (JsonNode item : value) strings &= item.isString();
                yield strings;
            }
            default -> throw new IllegalStateException("Unsupported schema type: " + type);
        };
    }

    private static String describeType(String type, JsonNode schema) {
        return switch (type) {
            case "string" -> {
                if (schema.path("minLength").asInt(0) == 1) yield "a non-empty string";
                int limit = schema.path("maxLength").asInt(-1);
                yield limit < 0 ? "a string" : "a string of at most " + limit + (limit == 1 ? " character" : " characters");
            }
            case "integer" -> "a whole number"
                    + (schema.has("minimum") ? " of at least " + schema.get("minimum") : "")
                    + (schema.has("maximum") ? " of at most " + schema.get("maximum") : "");
            case "boolean" -> "TRUE or FALSE";
            case "array" -> "a list of strings";
            default -> "a setting list with string values";
        };
    }

    /** The schema definition of the strategies on an entity's filter. */
    private String strategyDef(PhiSQLParser.EntityTypeContext entity) {
        if (entity instanceof PhiSQLParser.SimpleEntityTypeContext simple) {
            String field = catalog.getEntity(simple.getText()).phileasField();
            return FIELD_STRATEGY_DEFS.getOrDefault(field, BASE_STRATEGY_DEF);
        }
        return BASE_STRATEGY_DEF;
    }

    private void checkArguments(PhiSQLParser.StrategyExprContext expr, String def) {
        if (expr.strategyArgs() == null) return;
        Catalog.Strategy strategy = catalog.getStrategy(expr.strategyName().getText());
        for (PhiSQLParser.NamedArgContext argCtx : expr.strategyArgs().namedArg()) {
            String argName = argCtx.argName.getText();
            Catalog.StrategyArg arg = strategy.findArg(argName);
            // A catalogued argument with a single value is mapped to its field
            // (placeArgValue); anything else passes through under its own name.
            boolean mapped = arg != null && argCtx.settingValue().literal() != null;
            String property = mapped ? arg.phileasField().split("\\.")[0] : argName;
            if (!strategyProperties.get(def).has(property)) {
                throw new CompileException(strategy.name() + " argument '" + argName + "' at line "
                        + argCtx.argName.getLine() + " is not a property of " + def
                        + " in the redaction policy schema");
            }
            JsonNode value;
            if (mapped) {
                ObjectNode placed = MAPPER.createObjectNode();
                placeArgValue(placed, arg, argCtx.settingValue().literal());
                value = placed.get(property);
            } else {
                value = buildValue(argCtx.settingValue());
            }
            String expected = expectedValue(property, value, strategyProperties.get(def).get(property));
            if (expected != null) {
                throw new CompileException(strategy.name() + " argument '" + argName + "' at line "
                        + argCtx.argName.getLine() + " must be " + expected);
            }
        }
    }

    static final String OR_WARNING = "WHERE uses OR, which only phileas-python evaluates today; "
            + "the Java and .NET Phileas runtimes do not support it yet (RFC #15).";
    static final String PAREN_WARNING = "WHERE uses parentheses, which only phileas-python evaluates today; "
            + "the Java and .NET Phileas runtimes do not support them yet (RFC #15).";
    static final String CLASS_WARNING = "WHERE uses TOKEN IS, which only the Java Phileas runtime evaluates today; "
            + "the Python and .NET Phileas runtimes do not support it yet.";

    /** Warns once per document for each WHERE construct not every runtime supports. */
    private static List<String> conditionWarnings(PhiSQLParser.DocumentContext document) {
        boolean[] found = new boolean[3]; // [0] OR, [1] parentheses, [2] TOKEN IS
        for (PhiSQLParser.StatementContext stmt : document.statement()) {
            PhiSQLParser.PredicateContext predicate = null;
            if (stmt.redactStmt() != null) predicate = stmt.redactStmt().predicate();
            else if (stmt.defineIdentifierStmt() != null) predicate = stmt.defineIdentifierStmt().predicate();
            else if (stmt.detectStmt() != null) predicate = stmt.detectStmt().predicate();
            scanPredicate(predicate, found);
        }
        List<String> warnings = new java.util.ArrayList<>();
        if (found[0]) warnings.add(OR_WARNING);
        if (found[1]) warnings.add(PAREN_WARNING);
        if (found[2]) warnings.add(CLASS_WARNING);
        return warnings;
    }

    private static void scanPredicate(PhiSQLParser.PredicateContext ctx, boolean[] found) {
        if (ctx instanceof PhiSQLParser.ParenPredicateContext p) {
            found[1] = true;
            scanPredicate(p.predicate(), found);
        } else if (ctx instanceof PhiSQLParser.LogicalPredicateContext l) {
            if (l.OR() != null) found[0] = true;
            scanPredicate(l.predicate(0), found);
            scanPredicate(l.predicate(1), found);
        } else if (ctx instanceof PhiSQLParser.ClassPredicateContext) {
            found[2] = true;
        }
    }

    // ------------------------------------------------------------------
    // Helpers
    // ------------------------------------------------------------------

    private static String unquoteString(String text) {
        if (text.length() >= 2 && text.charAt(0) == '\'' && text.charAt(text.length() - 1) == '\'') {
            String inner = text.substring(1, text.length() - 1);
            return inner.replace("\\'", "'").replace("\\n", "\n").replace("\\\\", "\\");
        }
        return text;
    }

    private static String parseStringLiteral(String text) {
        if (text.length() >= 2 && text.startsWith("'") && text.endsWith("'")) {
            return unquoteString(text);
        }
        return text;
    }

    private static String stripQuotesIfPresent(String text) {
        if (text.length() >= 2 && text.charAt(0) == '\'' && text.charAt(text.length() - 1) == '\'') {
            return text.substring(1, text.length() - 1);
        }
        return text;
    }

    /** Thrown when a parsed PhiSQL document cannot be compiled. */
    public static final class CompileException extends RuntimeException {
        public CompileException(String message) { super(message); }
    }
}
