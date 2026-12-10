// Copyright 2026 Philterd, LLC.
//
// Licensed under the Apache License, Version 2.0 (the "License").
// See ../../../LICENSE.

using System.Text.Json.Nodes;
using Xunit;

namespace Philterd.PhiSql.Tests;

/// <summary>DEFINE CLASSIFIER and a filter's classifications (RFC #56), checked against classifiers.yaml.</summary>
public class ClassifierTests
{
    [Fact]
    public void CompilesClassifierAndClassifications()
    {
        CompileResult result = new Compiler().Compile("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS WITH REDACT WHERE TOKEN IS NOT ORGANIZATIONAL OPTIONS (classifications = [(classifier = 'd', question = 'Whose address is in double brackets?', answers = (residential = 'a home', organizational = 'a business', 'role-unknown' = 'cannot tell'), thresholds = (organizational = 0.95))]);");
        JsonNode policy = result.PolicyJson;
        Assert.Equal("decision-model", policy["classifiers"]!["d"]!["type"]!.GetValue<string>());
        Assert.Equal(2000L, policy["classifiers"]!["d"]!["timeoutMs"]!.GetValue<long>());
        JsonNode entry = policy["identifiers"]!["streetAddress"]!["classifications"]![0]!;
        Assert.Equal("cannot tell", entry["answers"]!["role-unknown"]!.GetValue<string>());
        Assert.Equal(0.95, entry["thresholds"]!["organizational"]!.GetValue<double>());
        Assert.Contains(Compiler.ClassifierWarning, result.Warnings);
    }

    [Fact]
    public void ClassifierIsNotReserved()
    {
        JsonNode policy = new Compiler().Compile("POLICY classifier;\ndefine classifier 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'x', 'model' = 'm', timeoutMs = 1);\nREDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'd', question = 'q', answers = (residential = 'a home', organizational = 'a business', 'role-unknown' = 'cannot tell'))]);").PolicyJson;
        Assert.NotNull(policy["classifiers"]!["d"]);
    }

    [Fact]
    public void CompilesEnvBearerToken()
    {
        JsonNode policy = new Compiler().Compile(
            "DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'https://decider:8443', 'model' = 'm', " +
            "timeoutMs = 1, bearerToken = 'env:DECIDER_TOKEN');").PolicyJson;
        Assert.Equal("env:DECIDER_TOKEN", policy["classifiers"]!["d"]!["bearerToken"]!.GetValue<string>());
    }

    [Theory]
    [InlineData("DEFINE CLASSIFERS 'd' TYPE 'decision-model' OPTIONS (timeoutMs = 1);",
        "Unknown DEFINE statement 'CLASSIFERS'")]
    [InlineData("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nDEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);",
        "Duplicate classifier name: 'd'")]
    [InlineData("DEFINE CLASSIFIER 'd' TYPE 'cues' OPTIONS (timeoutMs = 1);",
        "Unknown classifier type 'cues'")]
    [InlineData("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'x', 'model' = 'm', timeoutMs = 1, prompt = 'p');",
        "Unsupported classifier option 'prompt'")]
    [InlineData("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'x', timeoutMs = 1);",
        "Missing classifier option 'model'")]
    [InlineData("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'x', 'model' = 'm', timeoutMs = '2000');",
        "Invalid classifier option 'timeoutMs'")]
    [InlineData("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = '', 'model' = 'm', timeoutMs = 1);",
        "Invalid classifier option 'endpoint'")]
    [InlineData("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT ZIP_CODE OPTIONS (classifications = [(classifier = 'd', question = 'Whose address is in double brackets?', answers = (residential = 'a home', organizational = 'a business', 'role-unknown' = 'cannot tell'))]);",
        "Filter 'zipCode' does not support classifications")]
    [InlineData("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS OPTIONS (classifications = (classifier = 'd', question = 'Whose address is in double brackets?', answers = (residential = 'a home', organizational = 'a business', 'role-unknown' = 'cannot tell')));",
        "must be a list of one entry")]
    [InlineData("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'd', question = 'Whose address is in double brackets?', answers = (residential = 'a home', organizational = 'a business', 'role-unknown' = 'cannot tell'), scope = 'span')]);",
        "unsupported key 'scope'")]
    [InlineData("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'd', answers = (residential = 'a home', organizational = 'a business', 'role-unknown' = 'cannot tell'))]);",
        "missing 'question'")]
    [InlineData("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'd', question = 'Whose address is in double brackets?', mode = 'cues', answers = (residential = 'a home', organizational = 'a business', 'role-unknown' = 'cannot tell'))]);",
        "unknown mode 'cues'")]
    [InlineData("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'd', question = 'Whose address is in double brackets?', answers = (minor = 'a child', 'role-unknown' = 'cannot tell'))]);",
        "answers has a class 'minor'")]
    [InlineData("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'd', question = 'Whose address is in double brackets?', answers = (residential = 'a home', organizational = 'a business'))]);",
        "answers must include 'role-unknown'")]
    [InlineData("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'd', question = 'Whose address is in double brackets?', answers = ('role-unknown' = 'cannot tell'))]);",
        "answers needs a class other than 'role-unknown'")]
    [InlineData("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'd', question = 'Whose address is in double brackets?', answers = (residential = 'a home', organizational = 'a business', 'role-unknown' = 'cannot tell'), thresholds = ('role-unknown' = 0.5))]);",
        "'role-unknown' takes no threshold")]
    [InlineData("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'd', question = 'Whose address is in double brackets?', answers = (residential = 'a home', 'role-unknown' = 'cannot tell'), thresholds = (organizational = 0.5))]);",
        "the threshold for 'organizational' has no answer")]
    [InlineData("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'd', question = 'Whose address is in double brackets?', answers = (residential = 'a home', organizational = 'a business', 'role-unknown' = 'cannot tell'), thresholds = (organizational = 1.5))]);",
        "must be a number from 0 to 1")]
    [InlineData("REDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'other', question = 'q', answers = (residential = 'a home', organizational = 'a business', 'role-unknown' = 'cannot tell'))]);",
        "Undeclared classifier 'other'")]
    [InlineData("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'd', question = 'Whose address is in double brackets?', mode = (a = 'b'), answers = (residential = 'a home', organizational = 'a business', 'role-unknown' = 'cannot tell'))]);",
        "'mode' must be one of: cues-then-model, model")]
    [InlineData("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'x', 'model' = 'm', timeoutMs = 1, 'type' = 'other');",
        "Unsupported classifier option 'type'")]
    [InlineData("DEFINE GENERATER 'g' TYPE 'ollama' OPTIONS (timeoutMs = 1);",
        "DEFINE takes CLASSIFIER, DICTIONARY, GENERATOR")]
    [InlineData("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'x', 'model' = 'm', timeoutMs = 1, bearerToken = 's3cr3t');",
        "Invalid classifier option 'bearerToken' on classifier 'd': must be env: and the name of an environment variable")]
    [InlineData("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'x', 'model' = 'm', timeoutMs = 1, bearerToken = 'env:');",
        "Invalid classifier option 'bearerToken'")]
    [InlineData("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'x', 'model' = 'm', timeoutMs = 1, bearerToken = 'env:TOKEN\\n');",
        "Invalid classifier option 'bearerToken'")]
    [InlineData("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'd', question = 'Whose address is in double brackets?', answers = (residential = 'a home', organizational = 'a home', 'role-unknown' = 'cannot tell'))]);",
        "the answers for 'residential' and 'organizational' are the same")]
    public void RejectsInvalidClassifiers(string source, string message)
    {
        var ex = Assert.Throws<CompileException>(() => new Compiler().Compile(source));
        Assert.Contains(message, ex.Message);
    }
}
