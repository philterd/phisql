// Copyright 2026 Philterd, LLC.
//
// Licensed under the Apache License, Version 2.0 (the "License").
// See ../../../LICENSE.

using Xunit;

namespace Philterd.PhiSql.Tests;

/// <summary>
/// Verifies the warnings for a keyed date shift whose key can leak: a key written
/// into the policy instead of read with env:, and a key that is also the HMAC key.
/// The compiled output does not change.
/// </summary>
public class ShiftKeyWarningsTests
{
    private const string Literal = "SHIFT key is written into the policy, so anyone with the policy can compute each "
        + "subject's date offset; read it from an environment variable with key='env:NAME'.";
    private const string Shared = "SHIFT key env:PHI_KEY is also the HMAC key; give SHIFT its own key, since an HMAC_SHA256 "
        + "token made with it can reveal the date offset of the identifier it replaces.";

    private static string ShiftKey(CompileResult result) =>
        result.PolicyJson["identifiers"]!["date"]!["dateFilterStrategies"]![0]!["shiftKey"]!["key"]!.GetValue<string>();

    [Fact]
    public void ShiftKeyThatIsTheHmacKeyWarns()
    {
        CompileResult r = new Compiler().Compile(
            "CONFIGURE HMAC KEY FROM ENV 'PHI_KEY';\n"
            + "REDACT SSN WITH HMAC_SHA256(length=16);\n"
            + "REDACT DATE WITH SHIFT(key='env:PHI_KEY', filter=SSN, min_days=1, max_days=365);");
        Assert.Equal(new[] { Shared }, r.Warnings);
        Assert.Equal("env:PHI_KEY", r.PolicyJson["hmac"]!["key"]!.GetValue<string>());
        Assert.Equal("env:PHI_KEY", ShiftKey(r));
    }

    [Fact]
    public void HmacKeyConfiguredAfterTheShiftWarns()
    {
        CompileResult r = new Compiler().Compile(
            "REDACT SSN WITH HMAC_SHA256;\n"
            + "REDACT DATE WITH SHIFT(key='env:PHI_KEY', filter=SSN, min_days=1, max_days=365);\n"
            + "CONFIGURE HMAC KEY FROM ENV 'PHI_KEY';");
        Assert.Equal(new[] { Shared }, r.Warnings);
    }

    [Fact]
    public void SharedKeyWarnsWithoutAnHmacStrategy()
    {
        CompileResult r = new Compiler().Compile(
            "CONFIGURE HMAC KEY FROM ENV 'PHI_KEY';\n"
            + "REDACT SSN WITH REDACT;\n"
            + "REDACT DATE WITH SHIFT(key='env:PHI_KEY', filter=SSN, min_days=1, max_days=365);");
        Assert.Equal(new[] { Shared }, r.Warnings);
    }

    [Fact]
    public void ShiftKeyWrittenIntoThePolicyWarns()
    {
        CompileResult r = new Compiler().Compile(
            "REDACT SSN WITH REDACT;\n"
            + "REDACT DATE WITH SHIFT(key='DATE_SHIFT_KEY', filter=SSN, min_days=30, max_days=365);");
        Assert.Equal(new[] { Literal }, r.Warnings);
        // The output is unchanged: the key is still written as given.
        Assert.Equal("DATE_SHIFT_KEY", ShiftKey(r));
    }

    [Fact]
    public void ShiftKeyThroughThePassthroughWarns()
    {
        CompileResult r = new Compiler().Compile(
            "REDACT SSN WITH REDACT;\n"
            + "REDACT DATE WITH SHIFT(shiftKey=('key'='secret', filter='ssn', minDays=30, maxDays=365));");
        Assert.Equal(new[] { Literal }, r.Warnings);
    }

    [Fact]
    public void EachWarningIsGivenOnce()
    {
        CompileResult r = new Compiler().Compile(
            "REDACT SSN WITH REDACT;\n"
            + "REDACT DATE WITH SHIFT(key='secret', filter=SSN, min_days=1, max_days=30) WHERE CONFIDENCE > 0.9;\n"
            + "REDACT DATE WITH SHIFT(key='secret', filter=SSN, min_days=1, max_days=30);");
        Assert.Equal(new[] { Literal }, r.Warnings);
    }

    [Theory]
    [InlineData("REDACT SSN WITH REDACT;\n"
        + "REDACT DATE WITH SHIFT(key='env:DATE_SHIFT_KEY', filter=SSN, min_days=30, max_days=365);")]
    [InlineData("CONFIGURE HMAC KEY FROM ENV 'HMAC_KEY';\nREDACT SSN WITH HMAC_SHA256;\n"
        + "REDACT DATE WITH SHIFT(key='env:DATE_SHIFT_KEY', filter=SSN, min_days=30, max_days=365);")]
    [InlineData("CONFIGURE HMAC KEY FROM ENV 'HMAC_KEY';\nREDACT SSN WITH HMAC_SHA256;\nREDACT DATE WITH SHIFT(days=30);")]
    public void OwnKeyFromTheEnvironmentDoesNotWarn(string source)
    {
        Assert.Empty(new Compiler().Compile(source).Warnings);
    }
}
