// Copyright 2026 Philterd, LLC.
//
// Licensed under the Apache License, Version 2.0 (the "License").
// See ../../../LICENSE.

using Xunit;

namespace Philterd.PhiSql.Tests;

/// <summary>
/// Verifies how WHERE predicates compile to Phileas conditions (RFC #58): `=` is
/// emitted as `==`, and OR and parentheses produce a compile warning.
/// </summary>
public class ConditionTests
{
    private static string Condition(CompileResult result) =>
        result.PolicyJson["identifiers"]!["ssn"]!["ssnFilterStrategies"]![0]!["condition"]!.GetValue<string>();

    [Fact]
    public void EqualsCompilesToDoubleEquals()
    {
        CompileResult r = new Compiler().Compile("REDACT SSN WITH MASK WHERE CONFIDENCE = 0.75;");
        Assert.Equal("confidence == 0.75", Condition(r));
        Assert.Empty(r.Warnings);
    }

    [Theory]
    [InlineData(">")]
    [InlineData(">=")]
    [InlineData("<")]
    [InlineData("<=")]
    public void OtherOperatorsAreUnchanged(string op)
    {
        CompileResult r = new Compiler().Compile($"REDACT SSN WITH MASK WHERE CONFIDENCE {op} 0.5;");
        Assert.Equal($"confidence {op} 0.5", Condition(r));
    }

    [Fact]
    public void AndDoesNotWarn()
    {
        CompileResult r = new Compiler().Compile("REDACT SSN WITH MASK WHERE CONFIDENCE > 0.5 AND CONFIDENCE < 0.9;");
        Assert.Equal("confidence > 0.5 and confidence < 0.9", Condition(r));
        Assert.Empty(r.Warnings);
    }

    [Fact]
    public void OrWarns()
    {
        CompileResult r = new Compiler().Compile("REDACT SSN WITH MASK WHERE CONFIDENCE < 0.2 OR CONFIDENCE > 0.9;");
        Assert.Equal(new[] { Compiler.OrWarning }, r.Warnings);
    }

    [Fact]
    public void ParenthesesAndOrWarnOnceEachPerDocument()
    {
        CompileResult r = new Compiler().Compile(
            "REDACT SSN WITH MASK WHERE (CONFIDENCE > 0.5 AND CONFIDENCE < 0.9) OR CONFIDENCE = 1.0;\n"
            + "REDACT EIN WITH MASK WHERE CONFIDENCE < 0.2 OR CONFIDENCE > 0.9;");
        Assert.Equal(new[] { Compiler.OrWarning, Compiler.ParenWarning }, r.Warnings);
    }

    [Fact]
    public void DetectAndDefineIdentifierPredicatesAreScanned()
    {
        CompileResult detect = new Compiler().Compile("DETECT PHEYE WITH REDACT WHERE CONFIDENCE < 0.2 OR CONFIDENCE > 0.9;");
        Assert.Equal(new[] { Compiler.OrWarning }, detect.Warnings);
        CompileResult identifier = new Compiler().Compile(
            "DEFINE IDENTIFIER 'acct' MATCHING '\\d{6}' WITH REDACT WHERE (CONFIDENCE > 0.5);");
        Assert.Equal(new[] { Compiler.ParenWarning }, identifier.Warnings);
    }

    [Theory]
    [InlineData("TOKEN STARTSWITH '1'")]
    [InlineData("TOKEN != '1'")]
    [InlineData("CONTEXT = 'public'")]
    public void TokenAndContextComparisonsDoNotWarn(string where)
    {
        Assert.Empty(new Compiler().Compile($"REDACT SSN WITH MASK WHERE {where};").Warnings);
    }

    [Fact]
    public void ClassTestWarnsOncePerDocument()
    {
        CompileResult r = new Compiler().Compile(
            "REDACT DATE WITH TRUNCATE_TO_YEAR WHERE TOKEN IS BIRTHDATE;\n"
            + "REDACT DATE WITH REDACT WHERE TOKEN IS NOT BIRTHDATE OR DEATHDATE;");
        Assert.Equal(new[] { Compiler.ClassWarning }, r.Warnings);
    }

    [Fact]
    public void OrAfterAClassJoinsPredicatesWhenAPredicateFollows()
    {
        CompileResult r = new Compiler().Compile("REDACT DATE WITH REDACT WHERE TOKEN IS BIRTHDATE OR TOKEN = 'x';");
        Assert.Equal("token is \"birthdate\" or token == \"x\"",
            r.PolicyJson["identifiers"]!["date"]!["dateFilterStrategies"]![0]!["condition"]!.GetValue<string>());
        Assert.Equal(new[] { Compiler.OrWarning, Compiler.ClassWarning }, r.Warnings);
    }
}
