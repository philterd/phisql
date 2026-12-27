// Copyright 2026 Philterd, LLC.
//
// Licensed under the Apache License, Version 2.0 (the "License").
// See ../../../LICENSE.

using System.Text.Json.Nodes;
using Xunit;

namespace Philterd.PhiSql.Tests;

/// <summary>
/// Compiler/parser coverage for grammar features the spec examples do not
/// exercise: string escapes, negative/decimal numbers, every predicate operator
/// and shape, DETECT ... ENDPOINT, multi-statement accumulation, and the
/// scoped-IGNORE error paths.
/// </summary>
public class GrammarFeaturesTests
{
    private static JsonNode Strategy(string src, string field, string strategiesField, int index = 0)
    {
        JsonNode ids = new Compiler().Compile(src).PolicyJson["identifiers"]!;
        return ids[field]![strategiesField]![index]!;
    }

    [Fact]
    public void LowercaseKeywordsCompile()
    {
        JsonNode s = Strategy("redact ssn with mask;", "ssn", "ssnFilterStrategies");
        Assert.Equal("MASK", s["strategy"]!.GetValue<string>());
    }

    [Fact]
    public void EscapedSingleQuoteIsUnquoted()
    {
        JsonNode s = Strategy(@"REDACT SSN WITH STATIC_REPLACE(value='O\'Brien');", "ssn", "ssnFilterStrategies");
        Assert.Equal("O'Brien", s["staticReplacement"]!.GetValue<string>());
    }

    [Fact]
    public void EscapedNewlineIsUnquoted()
    {
        JsonNode s = Strategy(@"REDACT SSN WITH STATIC_REPLACE(value='a\nb');", "ssn", "ssnFilterStrategies");
        Assert.Equal("a\nb", s["staticReplacement"]!.GetValue<string>());
    }

    [Fact]
    public void EscapedBackslashIsCollapsed()
    {
        JsonNode s = Strategy(@"REDACT SSN WITH STATIC_REPLACE(value='a\\b');", "ssn", "ssnFilterStrategies");
        Assert.Equal(@"a\b", s["staticReplacement"]!.GetValue<string>());
    }

    [Fact]
    public void NegativeIntegerArgument()
    {
        JsonNode s = Strategy("REDACT DATE WITH SHIFT(days=-30);", "date", "dateFilterStrategies");
        Assert.Equal(-30, s["shiftDays"]!.GetValue<long>());
    }

    [Fact]
    public void DecimalPassthroughArgument()
    {
        JsonNode s = Strategy("REDACT SSN WITH MASK(weight=0.25);", "ssn", "ssnFilterStrategies");
        Assert.Equal(0.25, s["weight"]!.GetValue<double>());
    }

    [Fact]
    public void EqualsComparisonOperator()
    {
        JsonNode s = Strategy("REDACT SSN WITH MASK WHERE CONFIDENCE = 0.5;", "ssn", "ssnFilterStrategies");
        // PhiSQL `=` compiles to the Phileas `==` operator (RFC #58).
        Assert.Equal("confidence == 0.5", s["condition"]!.GetValue<string>());
    }

    [Fact]
    public void ParenthesisedAndPredicate()
    {
        JsonNode s = Strategy("REDACT SSN WITH MASK WHERE (CONFIDENCE > 0.5) AND CONFIDENCE < 0.9;",
            "ssn", "ssnFilterStrategies");
        Assert.Equal("( confidence > 0.5 ) and confidence < 0.9", s["condition"]!.GetValue<string>());
    }

    [Fact]
    public void OrPredicate()
    {
        JsonNode s = Strategy("REDACT SSN WITH MASK WHERE CONFIDENCE > 0.9 OR CONFIDENCE < 0.1;",
            "ssn", "ssnFilterStrategies");
        Assert.Equal("confidence > 0.9 or confidence < 0.1", s["condition"]!.GetValue<string>());
    }

    [Fact]
    public void DetectEndpointAndLabels()
    {
        JsonNode pheye = new Compiler()
            .Compile("DETECT PHEYE LABELS ('PER') ENDPOINT 'http://pheye:8080' WITH REDACT;")
            .PolicyJson["identifiers"]!["pheyes"]![0]!;
        JsonNode config = pheye["phEyeConfiguration"]!;
        Assert.Equal("http://pheye:8080", config["endpoint"]!.GetValue<string>());
        Assert.Equal("PER", config["labels"]![0]!.GetValue<string>());
    }

    [Fact]
    public void StrategiesAccumulateAcrossStatements()
    {
        JsonNode strategies = new Compiler()
            .Compile("REDACT EMAIL_ADDRESS WITH HASH_SHA256;\nREDACT EMAIL_ADDRESS WITH MASK;")
            .PolicyJson["identifiers"]!["emailAddress"]!["emailAddressFilterStrategies"]!;
        Assert.Equal(2, strategies.AsArray().Count);
        Assert.Equal("HASH_SHA256_REPLACE", strategies[0]!["strategy"]!.GetValue<string>());
        Assert.Equal("MASK", strategies[1]!["strategy"]!.GetValue<string>());
    }

    [Fact]
    public void CustomIdentifierReusesEntryByClassification()
    {
        JsonNode identifiers = new Compiler()
            .Compile("REDACT IDENTIFIER('acct') WITH LAST_4;\nREDACT IDENTIFIER('acct') WITH MASK;")
            .PolicyJson["identifiers"]!["identifiers"]!;
        Assert.Single(identifiers.AsArray());
        Assert.Equal("acct", identifiers[0]!["classification"]!.GetValue<string>());
        Assert.Equal(2, identifiers[0]!["identifierFilterStrategies"]!.AsArray().Count);
    }

    // #128: these used to end in an uncaught exception, or compile.
    [Theory]
    [InlineData("DEFINE IDENTIFIER 'm' MATCHING 'M-([0-9]+)' GROUP 1.0 WITH MASK;",
        "GROUP must be a whole number; got 1.0")]
    [InlineData("DEFINE IDENTIFIER 'm' MATCHING 'M-([0-9]+)' GROUP -1 WITH MASK;",
        "GROUP must be 0 or more; got -1")]
    [InlineData("DEFINE IDENTIFIER 'm' MATCHING 'M-([0-9]+)' GROUP 99999999999999999999 WITH MASK;",
        "GROUP is out of range; got 99999999999999999999")]
    [InlineData("REDACT DATE WITH SHIFT(days = 1.5);",
        "Argument 'days' must be a whole number; got 1.5")]
    [InlineData("REDACT DATE WITH SHIFT(days = 'ten');",
        "Argument 'days' must be a whole number; got 'ten'")]
    [InlineData("REDACT DATE WITH SHIFT(days = TRUE);",
        "Argument 'days' must be a whole number; got TRUE")]
    [InlineData("REDACT DATE WITH SHIFT(days = -99999999999999999999);",
        "Argument 'days' is out of range; got -99999999999999999999")]
    public void NumberThatMustBeWholeIsACompileError(string src, string message)
    {
        var ex = Assert.Throws<CompileException>(() => new Compiler().Compile(src));
        Assert.Contains(message, ex.Message);
    }

    [Fact]
    public void NegativeIntegerArgumentCompiles() =>
        Assert.Equal(-30, new Compiler().Compile("REDACT DATE WITH SHIFT(days = -30);")
            .PolicyJson["identifiers"]!["date"]!["dateFilterStrategies"]![0]!["shiftDays"]!.GetValue<long>());

    [Theory]
    [InlineData("REDACT SSN WITH MASK OPTIONS (windowSize = {0});")]
    [InlineData("CONFIGURE SPLITTING (threshold = {0});")]
    [InlineData("CONFIGURE GRAPHICAL BOX (x = {0}, y = 1, w = 1, h = 1);")]
    [InlineData("REDACT SSN WITH MASK(anonymizationCandidates = [{0}]);")]
    public void WholeNumberInASettingMustFitIn64Bits(string statement)
    {
        foreach (string number in new[] { "99999999999", "9223372036854775807", "-9223372036854775808" })
            Assert.Contains(number, new Compiler().Compile(string.Format(statement, number)).PolicyJson.ToJsonString());
        var ex = Assert.Throws<CompileException>(
            () => new Compiler().Compile(string.Format(statement, "9223372036854775808")));
        Assert.Contains("Setting value is out of range; got 9223372036854775808", ex.Message);
    }

    // RFC #92: a classification has one pattern. A second DEFINE IDENTIFIER with
    // another pattern, GROUP, or CASE used to replace the first pattern.
    [Theory]
    [InlineData(@"DEFINE IDENTIFIER 'mrn' MATCHING '\b[A-Z]{2}[0-9]{6}\b' WITH REDACT;", "pattern")]
    [InlineData(@"DEFINE IDENTIFIER 'mrn' MATCHING '\b[0-9]{6}\b' GROUP 1 WITH REDACT;", "GROUP")]
    [InlineData(@"DEFINE IDENTIFIER 'mrn' MATCHING '\b[0-9]{6}\b' CASE INSENSITIVE WITH REDACT;", "CASE")]
    public void SecondDefinitionOfCustomIdentifierIsRejected(string second, string differs)
    {
        var ex = Assert.Throws<CompileException>(() => new Compiler().Compile(
            @"DEFINE IDENTIFIER 'mrn' MATCHING '\b[0-9]{6}\b' WITH REDACT;" + "\n" + second));
        Assert.Contains($"Custom identifier 'mrn' is already defined with a different {differs}", ex.Message);
    }

    [Theory]
    [InlineData("classification = 'other'", "classification")]
    [InlineData("'pattern' = '[A-Z]{6}'", "pattern")]
    [InlineData("groupNumber = 1", "groupNumber")]
    [InlineData("caseSensitive = FALSE", "caseSensitive")]
    public void OptionsCannotChangeAnIdentifierDefinition(string option, string key)
    {
        string[] statements =
        [
            $"DEFINE IDENTIFIER 'mrn' MATCHING '[0-9]{{6}}' WITH REDACT OPTIONS ({option});",
            $"REDACT IDENTIFIER('mrn') WITH REDACT OPTIONS ({option});",
            $"REDACT SSN, IDENTIFIER('mrn') OPTIONS (validator = 'luhn', {option});",
            $"DEIDENTIFY IDENTIFIER('mrn') AS REDACT OPTIONS ({option});",
        ];
        foreach (string statement in statements)
        {
            var ex = Assert.Throws<CompileException>(() => new Compiler().Compile(statement));
            Assert.Contains($"OPTIONS cannot set '{key}' on a custom identifier", ex.Message);
        }
    }

    [Fact]
    public void SecondDefinitionDoesNotCarryAValidatorOntoANewPattern() =>
        Assert.Throws<CompileException>(() => new Compiler().Compile(
            @"DEFINE IDENTIFIER 'account' MATCHING '\b[0-9]{16}\b' WITH REDACT OPTIONS (validator = 'luhn');" + "\n"
            + @"DEFINE IDENTIFIER 'account' MATCHING '\b[0-9]{4}-[0-9]{6}\b' WITH REDACT;"));

    [Theory]
    [InlineData("DEFINE IDENTIFIER 'mrn' MATCHING 'MRN-([0-9]+)' GROUP 1 CASE INSENSITIVE WITH MASK;\n"
        + "DEFINE IDENTIFIER 'mrn' MATCHING 'MRN-([0-9]+)' GROUP 1 CASE INSENSITIVE WITH LAST_4;")]
    // A left-out GROUP or CASE is the same as its default.
    [InlineData("DEFINE IDENTIFIER 'mrn' MATCHING '[0-9]{6}' WITH MASK;\n"
        + "DEFINE IDENTIFIER 'mrn' MATCHING '[0-9]{6}' GROUP 0 CASE SENSITIVE WITH LAST_4;")]
    // A reference before the DEFINE has no pattern yet; the DEFINE fills it in.
    [InlineData("REDACT IDENTIFIER('mrn') WITH MASK;\nDEFINE IDENTIFIER 'mrn' MATCHING '[0-9]{6}' WITH LAST_4;")]
    public void RepeatedDefinitionOfCustomIdentifierAddsItsStrategy(string src)
    {
        JsonNode identifiers = new Compiler().Compile(src).PolicyJson["identifiers"]!["identifiers"]!;
        Assert.Single(identifiers.AsArray());
        Assert.Equal(2, identifiers[0]!["identifierFilterStrategies"]!.AsArray().Count);
    }

    [Fact]
    public void ScopedIgnoreWithOptionsIsRejected()
    {
        var ex = Assert.Throws<CompileException>(
            () => new Compiler().Compile("IGNORE TERMS ('x') FOR SSN OPTIONS (name='n');"));
        Assert.Contains("OPTIONS is not supported on a scoped IGNORE", ex.Message);
    }

    [Fact]
    public void IgnoreScopedToCustomIdentifierIsRejected() =>
        Assert.Throws<CompileException>(() => new Compiler().Compile(
            "DEFINE IDENTIFIER 'acct' MATCHING '[0-9]+' WITH MASK;\nIGNORE TERMS ('x') FOR IDENTIFIER('acct');"));

    [Fact]
    public void ScopelessIgnoreTermsGoesToTopLevel()
    {
        JsonNode policy = new Compiler().Compile("IGNORE TERMS ('a', 'b');").PolicyJson;
        Assert.Equal("a", policy["ignored"]![0]!["terms"]![0]!.GetValue<string>());
        Assert.Equal("b", policy["ignored"]![0]!["terms"]![1]!.GetValue<string>());
    }

    [Fact]
    public void ScopelessIgnorePatternGoesToTopLevel()
    {
        JsonNode policy = new Compiler().Compile("IGNORE PATTERN '[0-9]+';").PolicyJson;
        Assert.Equal("[0-9]+", policy["ignoredPatterns"]![0]!["pattern"]!.GetValue<string>());
    }
}
