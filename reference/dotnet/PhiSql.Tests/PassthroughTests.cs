// Copyright 2026 Philterd, LLC.
//
// Licensed under the Apache License, Version 2.0 (the "License").
// See ../../../LICENSE.

using Xunit;

namespace Philterd.PhiSql.Tests;

/// <summary>
/// Verifies the warning for a strategy argument passed through under a name that is
/// not a property of the strategy's schema definition (issue #103). The argument
/// still passes through unchanged; only the warning is new.
/// </summary>
public class PassthroughTests
{
    private static List<string> PassthroughWarnings(CompileResult result) =>
        result.Warnings.Where(w => w.Contains("was passed through")).ToList();

    [Fact]
    public void UnknownArgumentOnABaseStrategyWarns()
    {
        CompileResult r = new Compiler().Compile("REDACT SSN WITH MASK(bogus='x');");
        Assert.Equal(new[]
        {
            "MASK argument 'bogus' at line 1 was passed through, but it is not a property of "
            + "baseFilterStrategy in the redaction policy schema; Phileas may reject or ignore it.",
        }, r.Warnings);
        // The output is unchanged: the argument still passes through.
        Assert.Equal("x",
            r.PolicyJson["identifiers"]!["ssn"]!["ssnFilterStrategies"]![0]!["bogus"]!.GetValue<string>());
    }

    [Fact]
    public void UnknownArgumentOnADateStrategyNamesItsDefinition()
    {
        List<string> warnings = PassthroughWarnings(
            new Compiler().Compile("POLICY p;\nREDACT DATE WITH SHIFT(days=3, foo=1);"));
        string warning = Assert.Single(warnings);
        Assert.StartsWith("SHIFT argument 'foo' at line 2 was passed through", warning);
        Assert.Contains("dateFilterStrategy", warning);
    }

    [Fact]
    public void ScopeOnShiftWarnsBecauseTheSchemaNamesItReplacementScope()
    {
        string warning = Assert.Single(PassthroughWarnings(
            new Compiler().Compile("REDACT DATE WITH SHIFT(random=TRUE, scope=CONTEXT);")));
        Assert.Contains("'scope'", warning);
    }

    [Theory]
    [InlineData("REDACT DATE WITH SHIFT(random=TRUE, replacementScope=CONTEXT);")]
    [InlineData("REDACT SURNAME WITH MAP_REPLACE(mappings = ('Smith' = 'Jones'), caseSensitive = FALSE);")]
    [InlineData("REDACT EMAIL_ADDRESS WITH MASK(salt=TRUE);")]
    [InlineData("REDACT SSN WITH STATIC_REPLACE(value='X', scope=CONTEXT);")]
    [InlineData("REDACT DATE WITH SHIFT(days=30);")]
    public void SchemaPropertiesAndCatalogArgumentsDoNotWarn(string source)
    {
        Assert.Empty(new Compiler().Compile(source).Warnings);
    }

    [Fact]
    public void CatalogArgumentWithAListValuePassesThroughAndWarns()
    {
        // A catalogued argument is mapped only from a single value; a list passes through by name.
        CompileResult r = new Compiler().Compile("REDACT DATE WITH SHIFT(days=[3]);");
        Assert.Equal(3L, r.PolicyJson["identifiers"]!["date"]!["dateFilterStrategies"]![0]!["days"]![0]!.GetValue<long>());
        Assert.Equal(new[]
        {
            "SHIFT argument 'days' at line 1 was passed through, but it is not a property of "
            + "dateFilterStrategy in the redaction policy schema; Phileas may reject or ignore it.",
        }, PassthroughWarnings(r));
    }

    [Fact]
    public void ArgumentNamesAreMatchedToTheSchemaCaseSensitively()
    {
        // Phileas reads properties by exact name, so a wrongly cased one is not applied.
        Assert.Single(PassthroughWarnings(new Compiler().Compile(
            "REDACT DATE WITH SHIFT(random=TRUE, ReplacementScope=CONTEXT);")));
    }

    [Theory]
    [InlineData("DEIDENTIFY SSN AS MASK(bogus=1);")]
    [InlineData("DEFINE IDENTIFIER 'mrn' MATCHING '\\bMRN\\d+\\b' WITH REDACT(bogus=1);")]
    [InlineData("DEFINE DICTIONARY 'meds' TERMS ('aspirin') WITH REDACT(bogus=1);")]
    [InlineData("DEFINE SECTION START 'a' END 'b' WITH REDACT(bogus=1);")]
    [InlineData("DETECT PHEYE LABELS ('PERSON') WITH REDACT(bogus=1);")]
    public void EveryStatementWithAStrategyIsChecked(string source)
    {
        Assert.Single(PassthroughWarnings(new Compiler().Compile(source)));
    }

    [Fact]
    public void WarningsFollowSourceOrder()
    {
        CompileResult r = new Compiler().Compile("REDACT SSN WITH MASK(first=1);\n"
            + "DEIDENTIFY EMAIL_ADDRESS AS MASK(second=1), PHONE_NUMBER AS MASK(third=1);");
        Assert.Equal(new[] { "first", "second", "third" },
            PassthroughWarnings(r).Select(w => w.Split('\'')[1]));
    }
}
