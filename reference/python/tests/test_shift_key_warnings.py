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
"""
Verifies the warnings for a keyed date shift whose key can leak: a key written
into the policy instead of read with env:, and a key that is also the HMAC key.
The compiled output does not change.
"""

import pytest

from phisql import Compiler

LITERAL = ("SHIFT key is written into the policy, so anyone with the policy can compute each "
           "subject's date offset; read it from an environment variable with key='env:NAME'.")
SHARED = ("SHIFT key env:PHI_KEY is also the HMAC key; give SHIFT its own key, since an HMAC_SHA256 "
          "token made with it can reveal the date offset of the identifier it replaces.")


def _shift_key(result):
    return result.policy_json()["identifiers"]["date"]["dateFilterStrategies"][0]["shiftKey"]


def test_shift_key_that_is_the_hmac_key_warns():
    r = Compiler().compile(
        "CONFIGURE HMAC KEY FROM ENV 'PHI_KEY';\n"
        "REDACT SSN WITH HMAC_SHA256(length=16);\n"
        "REDACT DATE WITH SHIFT(key='env:PHI_KEY', filter=SSN, min_days=1, max_days=365);")
    assert r.warnings() == [SHARED]
    assert r.policy_json()["hmac"] == {"key": "env:PHI_KEY"}
    assert _shift_key(r)["key"] == "env:PHI_KEY"


def test_hmac_key_configured_after_the_shift_warns():
    r = Compiler().compile(
        "REDACT SSN WITH HMAC_SHA256;\n"
        "REDACT DATE WITH SHIFT(key='env:PHI_KEY', filter=SSN, min_days=1, max_days=365);\n"
        "CONFIGURE HMAC KEY FROM ENV 'PHI_KEY';")
    assert r.warnings() == [SHARED]


def test_shared_key_warns_without_an_hmac_strategy():
    r = Compiler().compile(
        "CONFIGURE HMAC KEY FROM ENV 'PHI_KEY';\n"
        "REDACT SSN WITH REDACT;\n"
        "REDACT DATE WITH SHIFT(key='env:PHI_KEY', filter=SSN, min_days=1, max_days=365);")
    assert r.warnings() == [SHARED]


def test_shift_key_written_into_the_policy_warns():
    r = Compiler().compile(
        "REDACT SSN WITH REDACT;\n"
        "REDACT DATE WITH SHIFT(key='DATE_SHIFT_KEY', filter=SSN, min_days=30, max_days=365);")
    assert r.warnings() == [LITERAL]
    # The output is unchanged: the key is still written as given.
    assert _shift_key(r)["key"] == "DATE_SHIFT_KEY"


def test_shift_key_through_the_passthrough_warns():
    r = Compiler().compile(
        "REDACT SSN WITH REDACT;\n"
        "REDACT DATE WITH SHIFT(shiftKey=('key'='secret', filter='ssn', minDays=30, maxDays=365));")
    assert r.warnings() == [LITERAL]


def test_each_warning_is_given_once():
    r = Compiler().compile(
        "REDACT SSN WITH REDACT;\n"
        "REDACT DATE WITH SHIFT(key='secret', filter=SSN, min_days=1, max_days=30) WHERE CONFIDENCE > 0.9;\n"
        "REDACT DATE WITH SHIFT(key='secret', filter=SSN, min_days=1, max_days=30);")
    assert r.warnings() == [LITERAL]


@pytest.mark.parametrize("source", [
    "REDACT SSN WITH REDACT;\n"
    "REDACT DATE WITH SHIFT(key='env:DATE_SHIFT_KEY', filter=SSN, min_days=30, max_days=365);",
    "CONFIGURE HMAC KEY FROM ENV 'HMAC_KEY';\n"
    "REDACT SSN WITH HMAC_SHA256;\n"
    "REDACT DATE WITH SHIFT(key='env:DATE_SHIFT_KEY', filter=SSN, min_days=30, max_days=365);",
    "CONFIGURE HMAC KEY FROM ENV 'HMAC_KEY';\n"
    "REDACT SSN WITH HMAC_SHA256;\n"
    "REDACT DATE WITH SHIFT(days=30);",
])
def test_own_key_from_the_environment_does_not_warn(source):
    assert Compiler().compile(source).warnings() == []
