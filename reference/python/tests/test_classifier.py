# Copyright 2026 Philterd, LLC.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""DEFINE CLASSIFIER and a filter's classifications (RFC #56), checked against classifiers.yaml."""

import pytest

from phisql import CompileException, Compiler
from phisql.compiler import CLASSIFIER_WARNING


def test_compiles_classifier_and_classifications():
    result = Compiler().compile("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS WITH REDACT WHERE TOKEN IS NOT ORGANIZATIONAL OPTIONS (classifications = [(classifier = 'd', question = 'Whose address is in double brackets?', answers = (residential = 'a home', organizational = 'a business', 'role-unknown' = 'cannot tell'), thresholds = (organizational = 0.95))]);")
    policy = result.policy_json()
    assert policy["classifiers"]["d"] == {"type": "decision-model", "endpoint": "http://localhost:8000",
                                          "model": "m", "timeoutMs": 2000}
    entry = policy["identifiers"]["streetAddress"]["classifications"][0]
    assert entry["answers"]["role-unknown"] == "cannot tell"
    assert entry["thresholds"] == {"organizational": 0.95}
    assert CLASSIFIER_WARNING in result.warnings()


def test_classifier_is_not_reserved():
    policy = Compiler().compile("POLICY classifier;\ndefine classifier 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'x', 'model' = 'm', timeoutMs = 1);\nREDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'd', question = 'q', answers = (residential = 'a home', organizational = 'a business', 'role-unknown' = 'cannot tell'))]);").policy_json()
    assert "d" in policy["classifiers"]


def test_compiles_env_bearer_token():
    policy = Compiler().compile(
        "DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'https://decider:8443', 'model' = 'm', "
        "timeoutMs = 1, bearerToken = 'env:DECIDER_TOKEN');").policy_json()
    assert policy["classifiers"]["d"]["bearerToken"] == "env:DECIDER_TOKEN"


@pytest.mark.parametrize("source, message", [
    ("DEFINE CLASSIFERS 'd' TYPE 'decision-model' OPTIONS (timeoutMs = 1);",
     "Unknown DEFINE statement 'CLASSIFERS'"),
    ("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nDEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);",
     "Duplicate classifier name: 'd'"),
    ("DEFINE CLASSIFIER 'd' TYPE 'cues' OPTIONS (timeoutMs = 1);",
     "Unknown classifier type 'cues'"),
    ("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'x', 'model' = 'm', timeoutMs = 1, prompt = 'p');",
     "Unsupported classifier option 'prompt'"),
    ("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'x', timeoutMs = 1);",
     "Missing classifier option 'model'"),
    ("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'x', 'model' = 'm', timeoutMs = '2000');",
     "Invalid classifier option 'timeoutMs'"),
    ("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = '', 'model' = 'm', timeoutMs = 1);",
     "Invalid classifier option 'endpoint'"),
    ("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT ZIP_CODE OPTIONS (classifications = [(classifier = 'd', question = 'Whose address is in double brackets?', answers = (residential = 'a home', organizational = 'a business', 'role-unknown' = 'cannot tell'))]);",
     "Filter 'zipCode' does not support classifications"),
    ("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS OPTIONS (classifications = (classifier = 'd', question = 'Whose address is in double brackets?', answers = (residential = 'a home', organizational = 'a business', 'role-unknown' = 'cannot tell')));",
     'must be a list of one entry'),
    ("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'd', question = 'Whose address is in double brackets?', answers = (residential = 'a home', organizational = 'a business', 'role-unknown' = 'cannot tell'), scope = 'span')]);",
     "unsupported key 'scope'"),
    ("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'd', answers = (residential = 'a home', organizational = 'a business', 'role-unknown' = 'cannot tell'))]);",
     "missing 'question'"),
    ("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'd', question = 'Whose address is in double brackets?', mode = 'cues', answers = (residential = 'a home', organizational = 'a business', 'role-unknown' = 'cannot tell'))]);",
     "unknown mode 'cues'"),
    ("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'd', question = 'Whose address is in double brackets?', answers = (minor = 'a child', 'role-unknown' = 'cannot tell'))]);",
     "answers has a class 'minor'"),
    ("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'd', question = 'Whose address is in double brackets?', answers = (residential = 'a home', organizational = 'a business'))]);",
     "answers must include 'role-unknown'"),
    ("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'd', question = 'Whose address is in double brackets?', answers = ('role-unknown' = 'cannot tell'))]);",
     "answers needs a class other than 'role-unknown'"),
    ("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'd', question = 'Whose address is in double brackets?', answers = (residential = 'a home', organizational = 'a business', 'role-unknown' = 'cannot tell'), thresholds = ('role-unknown' = 0.5))]);",
     "'role-unknown' takes no threshold"),
    ("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'd', question = 'Whose address is in double brackets?', answers = (residential = 'a home', 'role-unknown' = 'cannot tell'), thresholds = (organizational = 0.5))]);",
     "the threshold for 'organizational' has no answer"),
    ("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'd', question = 'Whose address is in double brackets?', answers = (residential = 'a home', organizational = 'a business', 'role-unknown' = 'cannot tell'), thresholds = (organizational = 1.5))]);",
     'must be a number from 0 to 1'),
    ("REDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'other', question = 'q', answers = (residential = 'a home', organizational = 'a business', 'role-unknown' = 'cannot tell'))]);",
     "Undeclared classifier 'other'"),
    ("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'd', question = 'Whose address is in double brackets?', mode = (a = 'b'), answers = (residential = 'a home', organizational = 'a business', 'role-unknown' = 'cannot tell'))]);",
     "'mode' must be one of: cues-then-model, model"),
    ("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'x', 'model' = 'm', timeoutMs = 1, 'type' = 'other');",
     "Unsupported classifier option 'type'"),
    ("DEFINE GENERATER 'g' TYPE 'ollama' OPTIONS (timeoutMs = 1);",
     'DEFINE takes CLASSIFIER, DICTIONARY, GENERATOR'),
    ("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'x', 'model' = 'm', timeoutMs = 1, bearerToken = 's3cr3t');",
     "Invalid classifier option 'bearerToken' on classifier 'd': must be env: and the name of an environment variable"),
    ("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'x', 'model' = 'm', timeoutMs = 1, bearerToken = 'env:');",
     "Invalid classifier option 'bearerToken'"),
    ("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'x', 'model' = 'm', timeoutMs = 1, bearerToken = 'env:TOKEN\\n');",
     "Invalid classifier option 'bearerToken'"),
    ("DEFINE CLASSIFIER 'd' TYPE 'decision-model' OPTIONS ('endpoint' = 'http://localhost:8000', 'model' = 'm', timeoutMs = 2000);\nREDACT STREET_ADDRESS WITH REDACT OPTIONS (classifications = [(classifier = 'd', question = 'Whose address is in double brackets?', answers = (residential = 'a home', organizational = 'a home', 'role-unknown' = 'cannot tell'))]);",
     "the answers for 'residential' and 'organizational' are the same"),
])
def test_rejects_invalid_classifiers(source, message):
    with pytest.raises(CompileException) as exc:
        Compiler().compile(source)
    assert message in str(exc.value)
