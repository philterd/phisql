// Copyright 2026 Philterd, LLC.
//
// Licensed under the Apache License, Version 2.0 (the "License").
// See ../../../LICENSE.

using System.Text.Json.Nodes;
using Json.Schema;
using Xunit;

namespace Philterd.PhiSql.Tests;

/// <summary>
/// Verifies that a strategy argument must set a property of the strategy definition
/// of the filter being redacted (RFC #131), and that any such property passes through.
/// </summary>
public class PassthroughTests
{
    private static string Error(string source) =>
        Assert.Throws<CompileException>(() => new Compiler().Compile(source)).Message;

    [Fact]
    public void UnknownArgumentIsRejected()
    {
        Assert.Equal("MASK argument 'bogus' at line 2 is not a property of baseFilterStrategy "
            + "in the redaction policy schema", Error("POLICY p;\nREDACT SSN WITH MASK(bogus='x');"));
    }

    [Theory]
    [InlineData("REDACT DATE WITH SHIFT(days=3, foo=1);", "foo", "dateFilterStrategy")]
    [InlineData("REDACT ZIP_CODE WITH TRUNCATE(digits=3);", "digits", "zipCodeFilterStrategy")]
    // Base strategy properties that a date strategy does not have.
    [InlineData("REDACT DATE WITH MASK(caseSensitive=true);", "caseSensitive", "dateFilterStrategy")]
    [InlineData("REDACT DATE WITH MASK(mappings=('a'='b'));", "mappings", "dateFilterStrategy")]
    // A date strategy property that a base strategy does not have.
    [InlineData("REDACT SSN WITH MASK(shiftDays=3);", "shiftDays", "baseFilterStrategy")]
    // Each entity is checked against its own filter.
    [InlineData("REDACT SSN, DATE WITH MASK(caseSensitive=true);", "caseSensitive", "dateFilterStrategy")]
    [InlineData("DEIDENTIFY SSN AS MASK(caseSensitive=true), DATE AS MASK(caseSensitive=true);",
        "caseSensitive", "dateFilterStrategy")]
    public void ArgumentIsCheckedAgainstTheFilterBeingRedacted(string source, string argument, string definition)
    {
        Assert.Contains($"argument '{argument}' at line 1 is not a property of {definition} ", Error(source));
    }

    [Theory]
    [InlineData("REDACT DATE WITH SHIFT(random=TRUE, replacementScope=CONTEXT);")]
    [InlineData("REDACT DATE WITH SHIFT(random=TRUE, scope=CONTEXT);")]
    [InlineData("REDACT SSN WITH REDACT; REDACT DATE WITH SHIFT(key='env:K', filter=SSN, min_days=1, max_days=30);")]
    [InlineData("REDACT DATE WITH MASK(shiftDays=3);")]
    [InlineData("REDACT ZIP_CODE WITH MASK(caseSensitive=true);")]
    [InlineData("REDACT SURNAME WITH MAP_REPLACE(mappings = ('Smith' = 'Jones'), caseSensitive = FALSE);")]
    [InlineData("REDACT EMAIL_ADDRESS WITH MASK(salt=TRUE);")]
    [InlineData("REDACT SSN WITH STATIC_REPLACE(value='X', scope=CONTEXT);")]
    [InlineData("REDACT DATE WITH SHIFT(days=30);")]
    public void SchemaPropertiesAndCatalogArgumentsAreAccepted(string source)
    {
        Assert.Empty(new Compiler().Compile(source).Warnings);
    }

    [Fact]
    public void CatalogArgumentWithAListValueIsRejected()
    {
        // A catalogued argument is mapped only from a single value; a list passes through by name.
        Assert.Contains("SHIFT argument 'days' at line 1", Error("REDACT DATE WITH SHIFT(days=[3]);"));
    }

    [Fact]
    public void ArgumentNamesAreMatchedToTheSchemaCaseSensitively()
    {
        // Phileas reads properties by exact name, so a wrongly cased one is not applied.
        Assert.Contains("'ReplacementScope'", Error("REDACT DATE WITH SHIFT(random=TRUE, ReplacementScope=CONTEXT);"));
    }

    [Theory]
    [InlineData("DEIDENTIFY SSN AS MASK(bogus=1);")]
    [InlineData("REDACT IDENTIFIER('mrn') WITH REDACT(bogus=1);")]
    [InlineData("DEFINE IDENTIFIER 'mrn' MATCHING '\\bMRN\\d+\\b' WITH REDACT(bogus=1);")]
    [InlineData("DEFINE DICTIONARY 'meds' TERMS ('aspirin') WITH REDACT(bogus=1);")]
    [InlineData("DEFINE SECTION START 'a' END 'b' WITH REDACT(bogus=1);")]
    [InlineData("DETECT PHEYE LABELS ('PERSON') WITH REDACT(bogus=1);")]
    public void EveryStatementWithAStrategyIsChecked(string source)
    {
        Assert.Contains("'bogus' at line 1 is not a property of baseFilterStrategy", Error(source));
    }

    [Theory]
    [InlineData("columns = [(header = 'SSN', action = 'redact', strategies = [(strategy = 'MASK', bogus = 1)])]",
        "column strategies")]
    [InlineData("columns = [(header = 'SSN', action = 'redact', strategies = [(bogus = 1)])]", "column strategies")]
    [InlineData("unlistedColumns = 'redact', unlistedStrategies = [(strategy = 'MASK', bogus = 1)]",
        "unlistedStrategies")]
    public void UnknownSettingOnAColumnStrategyIsRejected(string sheet, string where)
    {
        Assert.Equal($"Unknown setting in {where}: bogus",
            Error($"REDACT EMAIL_ADDRESS WITH REDACT;\nCONFIGURE TABULAR SHEET ({sheet});"));
    }

    [Theory]
    [InlineData("REDACT SSN WITH MASK(strategy=1);")]
    [InlineData("REDACT SSN WITH MASK(strategy=('a'='b'));")]
    [InlineData("REDACT SSN WITH MASK(strategy='REDACT');")]
    [InlineData("DEIDENTIFY SSN AS MASK(strategy='MASK');")]
    public void ArgumentNamedStrategyIsRejected(string source)
    {
        Assert.Equal("MASK argument 'strategy' at line 1 is not allowed: the strategy is already MASK", Error(source));
    }

    // OPTIONS is not checked (docs/using.md), but no value there may crash the compiler.
    [Theory]
    [InlineData("REDACT SSN OPTIONS (ssnFilterStrategies = [(strategy = 1)]);")]
    [InlineData("REDACT SSN OPTIONS (ssnFilterStrategies = [(strategy = ('a' = 'b'))]);")]
    [InlineData("REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = [1])]);")]
    [InlineData("REDACT DATE OPTIONS (dateFilterStrategies = [1]);")]
    [InlineData("REDACT DATE OPTIONS (dateFilterStrategies = 1);")]
    public void MalformedStrategiesInOptionsDoNotCrash(string source)
    {
        new Compiler().Compile(source);
    }

    [Theory]
    [InlineData("REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = 1, shiftKey = 1)]);",
        "1 does not take a key; only SHIFT does")]
    [InlineData("REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = 1, hmacLength = 16)]);",
        "1 does not take an HMAC length; only HMAC_SHA256 does")]
    [InlineData("REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = 1, hmacFormat = '%h')]);",
        "1 does not take an HMAC format; only HMAC_SHA256 does")]
    [InlineData("REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = ('a' = 'b'), shiftKey = 1)]);",
        "{\"a\":\"b\"} does not take a key; only SHIFT does")]
    [InlineData("REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = ('a' = 'b'), hmacLength = 16)]);",
        "{\"a\":\"b\"} does not take an HMAC length; only HMAC_SHA256 does")]
    [InlineData("REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = ('a' = 'b'), hmacFormat = '%h')]);",
        "{\"a\":\"b\"} does not take an HMAC format; only HMAC_SHA256 does")]
    [InlineData("REDACT DATE OPTIONS (dateFilterStrategies = [(shiftKey = 1)]);",
        "REDACT does not take a key; only SHIFT does")]
    [InlineData("REDACT DATE OPTIONS (dateFilterStrategies = [(hmacLength = 16)]);",
        "REDACT does not take an HMAC length; only HMAC_SHA256 does")]
    [InlineData("REDACT DATE OPTIONS (dateFilterStrategies = [(hmacFormat = '%h')]);",
        "REDACT does not take an HMAC format; only HMAC_SHA256 does")]
    public void StrategyInOptionsIsNamedInErrors(string source, string message)
    {
        Assert.Equal(message, Error(source));
    }

    [Theory]
    [InlineData("REDACT SSN OPTIONS (ssnFilterStrategies = 1); REDACT SSN WITH MASK;",
        "ssnFilterStrategies must be a list")]
    [InlineData("REDACT SSN OPTIONS (ssnFilterStrategies = 'x'); REDACT SSN WITH MASK;",
        "ssnFilterStrategies must be a list")]
    [InlineData("REDACT SSN OPTIONS (ssnFilterStrategies = TRUE); REDACT SSN WITH MASK;",
        "ssnFilterStrategies must be a list")]
    [InlineData("REDACT SSN OPTIONS (ssnFilterStrategies = ('a' = 'b')); REDACT SSN WITH MASK;",
        "ssnFilterStrategies must be a list")]
    [InlineData("REDACT SSN OPTIONS (ssnFilterStrategies = 1); DEIDENTIFY SSN AS MASK;",
        "ssnFilterStrategies must be a list")]
    [InlineData("DEFINE IDENTIFIER 'mrn' MATCHING 'M[0-9]+' WITH MASK OPTIONS (identifierFilterStrategies = 1); REDACT IDENTIFIER('mrn') WITH REDACT;",
        "identifierFilterStrategies must be a list")]
    [InlineData("REDACT SSN OPTIONS (ignored = 1); IGNORE TERMS ('a') FOR SSN;",
        "ignored must be a list")]
    [InlineData("REDACT SSN OPTIONS (ignoredPatterns = 1); IGNORE PATTERN 'a' FOR SSN;",
        "ignoredPatterns must be a list")]
    [InlineData("REDACT SSN; REDACT DATE WITH SHIFT(shiftKey=1, filter=SSN, key='env:K', min_days=1, max_days=30);",
        "shiftKey must be a setting list")]
    [InlineData("REDACT SSN; REDACT DATE WITH SHIFT(shiftKey='x', filter=SSN, key='env:K', min_days=1, max_days=30);",
        "shiftKey must be a setting list")]
    [InlineData("REDACT SSN; REDACT DATE WITH SHIFT(shiftKey=['a'], filter=SSN, key='env:K', min_days=1, max_days=30);",
        "shiftKey must be a setting list")]
    [InlineData("REDACT SSN; REDACT DATE WITH SHIFT(filter=SSN, key='env:K', min_days=1, max_days=30, shiftKey=1);",
        "shiftKey must be a setting list")]
    [InlineData("REDACT SSN; REDACT DATE WITH SHIFT(key='env:K', min_days=1, max_days=30, shiftKey=(filter=['ssn']));",
        "SHIFT filter must be a string")]
    [InlineData("REDACT DATE WITH SHIFT(key='env:K', min_days=1, max_days=30, shiftKey=(classification=1));",
        "SHIFT classification must be a string")]
    [InlineData("REDACT SSN; REDACT DATE WITH SHIFT(shiftKey=('key'='env:K', minDays=1, maxDays=30, filter='ssn', whenMissing='NOPE'));",
        "SHIFT whenMissing must be one of REDACT")]
    [InlineData("REDACT SSN; REDACT DATE WITH SHIFT(shiftKey=('key'='env:K', minDays=1, maxDays=30, filter='ssn', whenAmbiguous='first'));",
        "SHIFT whenAmbiguous must be one of REDACT, FIRST")]
    [InlineData("REDACT SSN; REDACT DATE WITH SHIFT(shiftKey=('key'='env:K', minDays=1, maxDays=30, filter='ssn', whenAmbiguous=TRUE));",
        "SHIFT whenAmbiguous must be one of REDACT, FIRST")]
    [InlineData("REDACT SSN; REDACT DATE WITH SHIFT(shiftKey=('key'='env:K', minDays=1, maxDays=30, filter='ssn', whenMising='REDACT'));",
        "Unknown setting in shiftKey: whenMising")]
    [InlineData("REDACT EMAIL_ADDRESS; REDACT DATE WITH SHIFT(key='env:K', min_days=1, max_days=30, shiftKey=(filter='emailAddress'));",
        "SHIFT filter must be one of ssn, itin, canadaSin, medicalRecordNumber, healthPlanMemberId, mbi, driversLicense, passportNumber")]
    [InlineData("DEFINE IDENTIFIER '' MATCHING 'a' WITH REDACT; REDACT DATE WITH SHIFT(key='env:K', classification='', min_days=1, max_days=30);",
        "SHIFT classification must be a non-empty string")]
    [InlineData("REDACT SSN; REDACT DATE OPTIONS (dateFilterStrategies = [(strategy='SHIFT', shiftKey=('key'='env:K', minDays=1, maxDays=30, filter='ssn', whenMissing='NOPE'))]);",
        "SHIFT whenMissing must be one of REDACT")]
    public void ValueOfTheWrongTypeIsRejected(string source, string message)
    {
        Assert.Equal(message, Error(source));
    }

    [Fact]
    public void ShiftKeyAsASettingListIsAccepted()
    {
        CompileResult r = new Compiler().Compile(
            "REDACT SSN; REDACT DATE WITH SHIFT(shiftKey=(filter='ssn'), key='env:K', min_days=1, max_days=30);");
        Assert.Equal("{\"filter\":\"ssn\",\"key\":\"env:K\",\"minDays\":1,\"maxDays\":30}",
            r.PolicyJson["identifiers"]!["date"]!["dateFilterStrategies"]![0]!["shiftKey"]!.ToJsonString());
    }

    [Theory]
    [InlineData("REDACT DATE WITH ABBREVIATE;",
        "ABBREVIATE cannot be applied to DATE")]
    [InlineData("REDACT DATE WITH MAP_REPLACE(generator='g');",
        "MAP_REPLACE cannot be applied to DATE")]
    [InlineData("REDACT SSN, DATE WITH ABBREVIATE;",
        "ABBREVIATE cannot be applied to DATE")]
    [InlineData("DEIDENTIFY DATE AS ABBREVIATE;",
        "ABBREVIATE cannot be applied to DATE")]
    [InlineData("REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = 'ABBREVIATE')]);",
        "ABBREVIATE cannot be applied to DATE")]
    [InlineData("DEFINE GENERATOR 'g' TYPE 'ollama' OPTIONS (prompt = 'A: {{token}}', timeoutMs = 1000, 'type' = 'other');",
        "OPTIONS cannot set 'type' on a generator. Set it with TYPE.")]
    [InlineData("DEFINE GENERATOR 'g' TYPE 'ollama' OPTIONS ('type' = 'ollama', prompt = 'A: {{token}}', timeoutMs = 1000);",
        "OPTIONS cannot set 'type' on a generator. Set it with TYPE.")]
    [InlineData("DEFINE GENERATOR 'g' TYPE 'other' OPTIONS (prompt = 'A: {{token}}', timeoutMs = 1000);",
        "Generator type must be one of ollama; got 'other'")]
    [InlineData("DEFINE GENERATOR 'g' TYPE 'OLLAMA' OPTIONS (prompt = 'A: {{token}}', timeoutMs = 1000);",
        "Generator type must be one of ollama; got 'OLLAMA'")]
    [InlineData("DEFINE GENERATOR 'g' TYPE '' OPTIONS (prompt = 'A: {{token}}', timeoutMs = 1000);",
        "Generator type must be one of ollama; got ''")]
    public void StrategyOrGeneratorTypeTheSchemaRefusesIsRejected(string source, string message)
    {
        Assert.Equal(message, Error(source));
    }

    [Theory]
    [InlineData("REDACT ZIP_CODE, SURNAME WITH ABBREVIATE;")]
    [InlineData("REDACT ZIP_CODE, SURNAME WITH MAP_REPLACE(mappings=('a'='b'));")]
    [InlineData("REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = 'OTHER')]);")]
    [InlineData("DEFINE GENERATOR 'g' TYPE 'ollama' OPTIONS (prompt = 'A: {{token}}', timeoutMs = 1000, extra = ('type' = 'x'));")]
    public void StrategyAndGeneratorChecksAccept(string source)
    {
        new Compiler().Compile(source);
    }

    [Theory]
    [InlineData("'NOPE'")]
    [InlineData("'SHIFT'")]
    [InlineData("'MAP_REPLACE'")]
    [InlineData("'ENCRYPT'")]
    [InlineData("'abbrev\u0131ate'")]
    [InlineData("'la\ufb06_4'")]
    [InlineData("'ma\u017fk'")]
    [InlineData("7")]
    [InlineData("TRUE")]
    public void FallbackStrategyTheSchemaRefusesIsRejected(string value)
    {
        foreach (string entity in new[] { "SURNAME", "ZIP_CODE" })
            Assert.StartsWith("Argument 'fallbackStrategy' must be one of ",
                Error($"REDACT {entity} WITH MAP_REPLACE(fallbackStrategy={value});"));
    }

    [Fact]
    public void FallbackStrategyTakesExactlyTheSchemaValues()
    {
        var values = Catalog.LoadDefault().GetStrategy("MAP_REPLACE")!.FindArg("fallbackStrategy")!.EnumValues.ToList();
        foreach (string definition in new[] { "baseFilterStrategy", "zipCodeFilterStrategy" })
        {
            Assert.Equal(PolicySchema.GetSchemaJson()["$defs"]![definition]!["properties"]!["fallbackStrategy"]!["enum"]!
                .AsArray().Select(e => e!.GetValue<string>()), values);
        }
        foreach (string value in values)
        {
            CompileResult r = new Compiler().Compile(
                $"REDACT SURNAME WITH MAP_REPLACE(fallbackStrategy='{value.ToLowerInvariant()}');");
            Assert.Equal(value, r.PolicyJson["identifiers"]!["surname"]!["surnameFilterStrategies"]![0]!["fallbackStrategy"]!
                .GetValue<string>());
        }
    }

    [Theory]
    [InlineData("REDACT SSN WITH TRUNCATE(truncateDirection='NOPE');",
        "TRUNCATE argument 'truncateDirection' at line 1 must be one of LEADING, TRAILING")]
    [InlineData("REDACT SSN WITH MASK(salt='x');",
        "MASK argument 'salt' at line 1 must be TRUE or FALSE")]
    [InlineData("REDACT SSN WITH MASK(mask_char='##');",
        "MASK argument 'mask_char' at line 1 must be a string of at most 1 character")]
    [InlineData("REDACT SSN WITH MASK(maskLength=1.5);",
        "MASK argument 'maskLength' at line 1 must be a string or a whole number")]
    [InlineData("REDACT SSN WITH TRUNCATE(truncateLeaveCharacters=0);",
        "TRUNCATE argument 'truncateLeaveCharacters' at line 1 must be a whole number of at least 1")]
    [InlineData("REDACT SSN WITH MASK(color=1);",
        "MASK argument 'color' at line 1 must be a string")]
    [InlineData("REDACT SSN WITH RANDOM_REPLACE(anonymizationCandidates=['a', 1]);",
        "RANDOM_REPLACE argument 'anonymizationCandidates' at line 1 must be a list of strings")]
    [InlineData("REDACT SSN WITH MAP_REPLACE(mappings=('a'=1));",
        "MAP_REPLACE argument 'mappings' at line 1 must be a setting list with string values")]
    [InlineData("REDACT SSN WITH MAP_REPLACE(fallbackStrategy=['MASK']);",
        "MAP_REPLACE argument 'fallbackStrategy' at line 1 must be one of REDACT, RANDOM_REPLACE, STATIC_REPLACE, CRYPTO_REPLACE, FPE_ENCRYPT_REPLACE, HASH_SHA256_REPLACE, HMAC_SHA256_REPLACE, LAST_4, MASK, TRUNCATE, ABBREVIATE")]
    [InlineData("REDACT SSN, DATE WITH MASK(salt=1);",
        "MASK argument 'salt' at line 1 must be TRUE or FALSE")]
    [InlineData("DEIDENTIFY SSN AS MASK(salt=1);",
        "MASK argument 'salt' at line 1 must be TRUE or FALSE")]
    [InlineData("DEFINE IDENTIFIER 'a' MATCHING 'b' WITH MASK(salt=1);",
        "MASK argument 'salt' at line 1 must be TRUE or FALSE")]
    [InlineData("DEFINE DICTIONARY 'a' TERMS ('b') WITH MASK(salt=1);",
        "MASK argument 'salt' at line 1 must be TRUE or FALSE")]
    [InlineData("DEFINE SECTION START 'a' END 'b' WITH MASK(salt=1);",
        "MASK argument 'salt' at line 1 must be TRUE or FALSE")]
    [InlineData("DETECT PHEYE ENDPOINT 'http://localhost' WITH MASK(salt=1);",
        "MASK argument 'salt' at line 1 must be TRUE or FALSE")]
    [InlineData("REDACT SSN WITH REDACT; CONFIGURE TABULAR SHEET (columns = [(header = 'A', action = 'redact', strategies = [(strategy = 'MASK', maskCharacter = '##')])]);",
        "Setting 'maskCharacter' in column strategies must be a string of at most 1 character")]
    [InlineData("REDACT SSN WITH REDACT; CONFIGURE TABULAR SHEET (unlistedColumns = 'redact', unlistedStrategies = [(strategy = 'MASK', salt = 'x')]);",
        "Setting 'salt' in unlistedStrategies must be TRUE or FALSE")]
    public void ArgumentValueTheSchemaRefusesIsRejected(string source, string message)
    {
        Assert.Equal(message, Error(source));
    }

    [Theory]
    [InlineData("")]
    [InlineData("-")]
    public void ANumberTooLargeToRepresentIsRejected(string sign)
    {
        Assert.Equal("TRUNCATE argument 'truncateLeaveCharacters' at line 1 must be a whole number of at least 1",
            Error($"REDACT SSN WITH TRUNCATE(truncateLeaveCharacters={sign}1{new string('0', 400)}.0);"));
    }

    [Theory]
    [InlineData("SSN", "ssn", "baseFilterStrategy")]
    [InlineData("DATE", "date", "dateFilterStrategy")]
    [InlineData("ZIP_CODE", "zipCode", "zipCodeFilterStrategy")]
    public void AnArgumentCompilesOnlyWhenTheSchemaAcceptsThePolicy(string entity, string field, string definition)
    {
        string[] values =
        [
            "'x'", "'xx'", "'\U0001F600'", "'LEADING'", "'DOCUMENT'", "'UUID'",
            "'MASK'", "'SHIFT'", "0", "1", "-1", "1.5",
            "2.0", "TRUE", "['x']", "['x', 1]", "('a' = 'b')", "('a' = 1)",
        ];
        var compiler = new Compiler();
        JsonSchema schema = JsonSchema.FromText(PolicySchema.GetSchema());
        foreach ((string name, JsonNode? _) in PolicySchema.GetSchemaJson()["$defs"]![definition]!["properties"]!.AsObject())
        {
            if (name is "strategy" or "hmacLength" or "hmacFormat" or "shiftKey") continue; // checked on their own
            // OPTIONS is not checked, so it gives the strategies to validate.
            string options = string.Join(", ", values.Select(v => $"(strategy = 'REDACT', '{name}' = {v})"));
            JsonArray strategies = compiler.Compile($"REDACT {entity} OPTIONS ({field}FilterStrategies = [{options}]);")
                .PolicyJson["identifiers"]![field]![field + "FilterStrategies"]!.AsArray();
            int accepted = 0;
            foreach ((string value, JsonNode? strategy) in values.Zip(strategies))
            {
                var policy = new JsonObject { ["identifiers"] = new JsonObject { [field] = new JsonObject {
                    [field + "FilterStrategies"] = new JsonArray(strategy!.DeepClone()) } } };
                string source = $"REDACT {entity} WITH REDACT({name}={value});";
                if (schema.Evaluate(policy).IsValid)
                {
                    Assert.True(JsonNode.DeepEquals(policy, compiler.Compile(source).PolicyJson), source);
                    accepted++;
                }
                else
                {
                    Assert.Contains($"argument '{name}' at line 1 must be ", Error(source));
                }
            }
            Assert.InRange(accepted, 1, values.Length - 1);
        }
    }

    [Theory]
    [InlineData("DATE", "date", "dateFilterStrategy")]
    [InlineData("ZIP_CODE", "zipCode", "zipCodeFilterStrategy")]
    [InlineData("SSN", "ssn", "baseFilterStrategy")]
    public void EveryStrategyCompilesOnlyWhereTheSchemaAllowsIt(string entity, string field, string definition)
    {
        string[] allowed = PolicySchema.GetSchemaJson()["$defs"]![definition]!["properties"]!["strategy"]!["enum"]!
            .AsArray().Select(e => e!.GetValue<string>()).ToArray();
        foreach (string strategy in Catalog.LoadDefault().StrategyEnums())
        {
            string source = $"REDACT {entity} OPTIONS ({field}FilterStrategies = [(strategy = '{strategy}')]);";
            if (allowed.Contains(strategy)) new Compiler().Compile(source);
            else Assert.EndsWith($"cannot be applied to {entity}", Error(source));
        }
    }

    [Fact]
    public void TheFirstUnknownArgumentIsReported()
    {
        Assert.Contains("'first' at line 1",
            Error("REDACT SSN WITH MASK(first=1);\nDEIDENTIFY EMAIL_ADDRESS AS MASK(second=1);"));
    }
}
