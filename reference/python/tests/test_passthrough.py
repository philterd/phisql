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
Verifies the warning for a strategy argument passed through under a name that is
not a property of the strategy's schema definition (issue #103). The argument
still passes through unchanged; only the warning is new.
"""

import pytest

from phisql import Compiler


def _passthrough_warnings(result):
    return [w for w in result.warnings() if "was passed through" in w]


def test_unknown_argument_on_a_base_strategy_warns():
    r = Compiler().compile("REDACT SSN WITH MASK(bogus='x');")
    assert r.warnings() == [
        "MASK argument 'bogus' at line 1 was passed through, but it is not a property of "
        "baseFilterStrategy in the redaction policy schema; Phileas may reject or ignore it."
    ]
    # The output is unchanged: the argument still passes through.
    assert r.policy_json()["identifiers"]["ssn"]["ssnFilterStrategies"][0] == {
        "strategy": "MASK", "bogus": "x"}


def test_unknown_argument_on_a_date_strategy_names_its_definition():
    r = Compiler().compile("POLICY p;\nREDACT DATE WITH SHIFT(days=3, foo=1);")
    warnings = _passthrough_warnings(r)
    assert len(warnings) == 1
    assert warnings[0].startswith("SHIFT argument 'foo' at line 2 was passed through")
    assert "dateFilterStrategy" in warnings[0]


def test_scope_on_shift_warns_because_the_schema_names_it_replacementScope():
    r = Compiler().compile("REDACT DATE WITH SHIFT(random=TRUE, scope=CONTEXT);")
    assert len(_passthrough_warnings(r)) == 1
    assert "'scope'" in _passthrough_warnings(r)[0]


@pytest.mark.parametrize("source", [
    "REDACT DATE WITH SHIFT(random=TRUE, replacementScope=CONTEXT);",
    "REDACT SURNAME WITH MAP_REPLACE(mappings = ('Smith' = 'Jones'), caseSensitive = FALSE);",
    "REDACT EMAIL_ADDRESS WITH MASK(salt=TRUE);",
    "REDACT SSN WITH STATIC_REPLACE(value='X', scope=CONTEXT);",
    "REDACT DATE WITH SHIFT(days=30);",
])
def test_schema_properties_and_catalog_arguments_do_not_warn(source):
    assert Compiler().compile(source).warnings() == []


def test_catalog_argument_with_a_list_value_passes_through_and_warns():
    # A catalogued argument is mapped only from a single value; a list passes through by name.
    r = Compiler().compile("REDACT DATE WITH SHIFT(days=[3]);")
    assert r.policy_json()["identifiers"]["date"]["dateFilterStrategies"][0]["days"] == [3]
    assert _passthrough_warnings(r) == [
        "SHIFT argument 'days' at line 1 was passed through, but it is not a property of "
        "dateFilterStrategy in the redaction policy schema; Phileas may reject or ignore it."
    ]


def test_argument_names_are_matched_to_the_schema_case_sensitively():
    # Phileas reads properties by exact name, so a wrongly cased one is not applied.
    r = Compiler().compile("REDACT DATE WITH SHIFT(random=TRUE, ReplacementScope=CONTEXT);")
    assert len(_passthrough_warnings(r)) == 1


@pytest.mark.parametrize("source", [
    "DEIDENTIFY SSN AS MASK(bogus=1);",
    "DEFINE IDENTIFIER 'mrn' MATCHING '\\bMRN\\d+\\b' WITH REDACT(bogus=1);",
    "DEFINE DICTIONARY 'meds' TERMS ('aspirin') WITH REDACT(bogus=1);",
    "DEFINE SECTION START 'a' END 'b' WITH REDACT(bogus=1);",
    "DETECT PHEYE LABELS ('PERSON') WITH REDACT(bogus=1);",
])
def test_every_statement_with_a_strategy_is_checked(source):
    assert len(_passthrough_warnings(Compiler().compile(source))) == 1


def test_warnings_follow_source_order():
    r = Compiler().compile(
        "REDACT SSN WITH MASK(first=1);\n"
        "DEIDENTIFY EMAIL_ADDRESS AS MASK(second=1), PHONE_NUMBER AS MASK(third=1);")
    names = [w.split("'")[1] for w in _passthrough_warnings(r)]
    assert names == ["first", "second", "third"]
