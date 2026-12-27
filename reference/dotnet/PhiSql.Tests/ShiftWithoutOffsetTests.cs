// Copyright 2026 Philterd, LLC.
//
// Licensed under the Apache License, Version 2.0 (the "License").
// See ../../../LICENSE.

using Xunit;

namespace Philterd.PhiSql.Tests;

/// <summary>
/// Verifies the warning for a SHIFT that moves dates by zero days, which every
/// Phileas runtime applies by leaving the dates in the text. The compiled output
/// does not change.
/// </summary>
public class ShiftWithoutOffsetTests
{
    private const string NoOffset = "SHIFT has no offset, so the dates it applies to are left unchanged; give it days, "
        + "months, or years, random=TRUE, or a key with filter or classification.";

    [Theory]
    [InlineData("SHIFT", """[{"strategy":"SHIFT"}]""")]
    [InlineData("SHIFT(days=0)", """[{"strategy":"SHIFT","shiftDays":0}]""")]
    [InlineData("SHIFT(days=0, months=0, years=0)",
        """[{"strategy":"SHIFT","shiftDays":0,"shiftMonths":0,"shiftYears":0}]""")]
    [InlineData("SHIFT(random=FALSE)", """[{"strategy":"SHIFT","shiftRandom":false}]""")]
    [InlineData("SHIFT(futureDates=TRUE)", """[{"strategy":"SHIFT","futureDates":true}]""")]
    public void ShiftWithoutAnOffsetWarns(string strategy, string compiled)
    {
        CompileResult r = new Compiler().Compile($"REDACT DATE WITH {strategy};");
        Assert.Equal(new[] { NoOffset }, r.Warnings);
        // The output is unchanged.
        Assert.Equal(compiled, r.PolicyJson["identifiers"]!["date"]!["dateFilterStrategies"]!.ToJsonString());
    }

    [Fact]
    public void DeidentifyWithAShiftWithoutAnOffsetWarns()
    {
        Assert.Equal(new[] { NoOffset }, new Compiler().Compile("DEIDENTIFY DATE AS SHIFT;").Warnings);
    }

    [Fact]
    public void MisspelledOffsetWarnsAboutTheNameAndTheDates()
    {
        var warnings = new Compiler().Compile("REDACT DATE WITH SHIFT(day=30);").Warnings;
        Assert.Equal(2, warnings.Count);
        Assert.StartsWith("SHIFT argument 'day' at line 1 was passed through", warnings[0]);
        Assert.Equal(NoOffset, warnings[1]);
    }

    [Fact]
    public void WarningIsGivenOnce()
    {
        CompileResult r = new Compiler().Compile(
            "REDACT DATE WITH SHIFT WHERE CONFIDENCE > 0.9;\n"
            + "REDACT DATE WITH SHIFT(days=0);");
        Assert.Equal(new[] { NoOffset }, r.Warnings);
    }

    [Theory]
    [InlineData("REDACT DATE WITH SHIFT(days=30);")]
    [InlineData("REDACT DATE WITH SHIFT(days=-30);")]
    [InlineData("REDACT DATE WITH SHIFT(days=0, months=2);")]
    [InlineData("REDACT DATE WITH SHIFT(years=-1);")]
    [InlineData("REDACT DATE WITH SHIFT(shiftDays=30);")]
    [InlineData("REDACT DATE WITH SHIFT(random=TRUE);")]
    [InlineData("REDACT DATE WITH SHIFT(random=TRUE, scope=CONTEXT);")]
    [InlineData("REDACT SSN WITH REDACT;\n"
        + "REDACT DATE WITH SHIFT(key='env:DATE_SHIFT_KEY', filter=SSN, min_days=30, max_days=365);")]
    [InlineData("REDACT DATE WITH RELATIVE;")]
    [InlineData("REDACT DATE;")]
    public void ShiftWithAnOffsetDoesNotWarn(string source)
    {
        Assert.Empty(new Compiler().Compile(source).Warnings);
    }
}
