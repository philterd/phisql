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
Compiler/parser coverage for grammar features the spec examples do not exercise.

The example round-trip tests (test_compiler.py) are the primary correctness
assertion, but the bundled examples happen not to use string escapes, negative
numbers, the ``=`` comparison operator, boolean/parenthesised redaction
predicates, the ``DETECT ... ENDPOINT`` clause, or several catalogued strategy
arguments. These tests cover those paths directly so a regression in the
generated parser, the AST builder, or the compiler's translation is caught.
"""

import pytest

from phisql import CompileException, Compiler


@pytest.fixture
def compiler():
    return Compiler()


def _strategy(compiler, source, field, strategies_field, index=0):
    """Compiles a single REDACT/DEIDENTIFY and returns the index-th strategy object."""
    identifiers = compiler.compile(source).policy_json()["identifiers"]
    return identifiers[field][strategies_field][index]


# --- case-insensitive keywords compile correctly ----------------------------


def test_lowercase_keywords_compile(compiler):
    strategy = _strategy(compiler, "redact ssn with mask;", "ssn", "ssnFilterStrategies")
    assert strategy == {"strategy": "MASK"}


# --- string escapes through the compiler ------------------------------------


def test_escaped_single_quote_is_unquoted(compiler):
    strategy = _strategy(
        compiler, r"REDACT SSN WITH STATIC_REPLACE(value='O\'Brien');",
        "ssn", "ssnFilterStrategies")
    assert strategy["staticReplacement"] == "O'Brien"


def test_escaped_newline_is_unquoted(compiler):
    strategy = _strategy(
        compiler, r"REDACT SSN WITH STATIC_REPLACE(value='a\nb');",
        "ssn", "ssnFilterStrategies")
    assert strategy["staticReplacement"] == "a\nb"


def test_escaped_backslash_is_collapsed(compiler):
    strategy = _strategy(
        compiler, r"REDACT SSN WITH STATIC_REPLACE(value='a\\b');",
        "ssn", "ssnFilterStrategies")
    assert strategy["staticReplacement"] == "a\\b"  # the two-char source \\ -> one backslash


# --- numeric forms ----------------------------------------------------------


def test_negative_integer_argument(compiler):
    strategy = _strategy(compiler, "REDACT DATE WITH SHIFT(days=-30);",
                         "date", "dateFilterStrategies")
    assert strategy["shiftDays"] == -30


def test_decimal_passthrough_argument(compiler):
    # An uncatalogued numeric arg with a fraction infers a float.
    strategy = _strategy(compiler, "REDACT SSN WITH MASK(weight=0.25);",
                         "ssn", "ssnFilterStrategies")
    assert strategy["weight"] == 0.25


# --- redaction WHERE predicates ---------------------------------------------


def test_equals_comparison_operator(compiler):
    strategy = _strategy(compiler, "REDACT SSN WITH MASK WHERE CONFIDENCE = 0.5;",
                         "ssn", "ssnFilterStrategies")
    # PhiSQL `=` compiles to the Phileas `==` operator (RFC #58).
    assert strategy["condition"] == "confidence == 0.5"


def test_parenthesised_and_predicate(compiler):
    strategy = _strategy(
        compiler,
        "REDACT SSN WITH MASK WHERE (CONFIDENCE > 0.5) AND CONFIDENCE < 0.9;",
        "ssn", "ssnFilterStrategies")
    assert strategy["condition"] == "( confidence > 0.5 ) and confidence < 0.9"


def test_or_predicate(compiler):
    strategy = _strategy(
        compiler,
        "REDACT SSN WITH MASK WHERE CONFIDENCE > 0.9 OR CONFIDENCE < 0.1;",
        "ssn", "ssnFilterStrategies")
    assert strategy["condition"] == "confidence > 0.9 or confidence < 0.1"


# --- DETECT PHEYE ENDPOINT ---------------------------------------------------


def test_detect_endpoint_and_labels(compiler):
    pheye = compiler.compile(
        "DETECT PHEYE LABELS ('PER') ENDPOINT 'http://pheye:8080' WITH REDACT;"
    ).policy_json()["identifiers"]["pheyes"][0]
    assert pheye["phEyeConfiguration"] == {
        "endpoint": "http://pheye:8080",
        "labels": ["PER"],
    }


def test_detect_with_confidence_predicate(compiler):
    pheye = compiler.compile(
        "DETECT PHEYE LABELS ('PER') WITH REDACT WHERE CONFIDENCE > 0.7;"
    ).policy_json()["identifiers"]["pheyes"][0]
    assert pheye["phEyeFilterStrategies"][0]["condition"] == "confidence > 0.7"


# --- multi-statement accumulation -------------------------------------------


def test_strategies_accumulate_across_statements(compiler):
    strategies = compiler.compile(
        "REDACT EMAIL_ADDRESS WITH HASH_SHA256;\n"
        "REDACT EMAIL_ADDRESS WITH MASK;"
    ).policy_json()["identifiers"]["emailAddress"]["emailAddressFilterStrategies"]
    assert [s["strategy"] for s in strategies] == ["HASH_SHA256_REPLACE", "MASK"]


def test_custom_identifier_reuses_entry_by_classification(compiler):
    identifiers = compiler.compile(
        "REDACT IDENTIFIER('acct') WITH LAST_4;\n"
        "REDACT IDENTIFIER('acct') WITH MASK;"
    ).policy_json()["identifiers"]["identifiers"]
    assert len(identifiers) == 1
    assert identifiers[0]["classification"] == "acct"
    assert len(identifiers[0]["identifierFilterStrategies"]) == 2


# --- numbers that must be whole (#128) ----------------------------------------


@pytest.mark.parametrize("src, message", [
    ("DEFINE IDENTIFIER 'm' MATCHING 'M-([0-9]+)' GROUP 1.0 WITH MASK;", "GROUP must be a whole number; got 1.0"),
    ("DEFINE IDENTIFIER 'm' MATCHING 'M-([0-9]+)' GROUP -1 WITH MASK;", "GROUP must be 0 or more; got -1"),
    ("DEFINE IDENTIFIER 'm' MATCHING 'M-([0-9]+)' GROUP 99999999999999999999 WITH MASK;", "GROUP is out of range; got 99999999999999999999"),
    ("REDACT DATE WITH SHIFT(days = 1.5);", "Argument 'days' must be a whole number; got 1.5"),
    ("REDACT DATE WITH SHIFT(days = 'ten');", "Argument 'days' must be a whole number; got 'ten'"),
    ("REDACT DATE WITH SHIFT(days = TRUE);", "Argument 'days' must be a whole number; got TRUE"),
    ("REDACT DATE WITH SHIFT(days = -99999999999999999999);", "Argument 'days' is out of range; got -99999999999999999999"),
])
def test_a_number_that_must_be_whole_is_a_compile_error(compiler, src, message):
    with pytest.raises(CompileException) as exc:
        compiler.compile(src)
    assert message in str(exc.value)


def test_a_negative_integer_argument_compiles(compiler):
    policy = compiler.compile("REDACT DATE WITH SHIFT(days = -30);").policy_json()
    assert policy["identifiers"]["date"]["dateFilterStrategies"][0]["shiftDays"] == -30


@pytest.mark.parametrize("src", [
    "REDACT SSN WITH MASK OPTIONS (windowSize = %s);",
    "CONFIGURE SPLITTING (threshold = %s);",
    "CONFIGURE GRAPHICAL BOX (x = %s, y = 1, w = 1, h = 1);",
    "REDACT SSN WITH MASK(anonymizationCandidates = [%s]);",
])
def test_a_whole_number_in_a_setting_must_fit_in_64_bits(compiler, src):
    for number in ("99999999999", "9223372036854775807", "-9223372036854775808"):
        assert number in compiler.compile(src % number).to_json_string()
    with pytest.raises(CompileException) as exc:
        compiler.compile(src % "9223372036854775808")
    assert "Setting value is out of range; got 9223372036854775808" in str(exc.value)


# --- a classification has one pattern (RFC #92) ------------------------------


@pytest.mark.parametrize("second, differs", [
    (r"DEFINE IDENTIFIER 'mrn' MATCHING '\b[A-Z]{2}[0-9]{6}\b' WITH REDACT;", "pattern"),
    (r"DEFINE IDENTIFIER 'mrn' MATCHING '\b[0-9]{6}\b' GROUP 1 WITH REDACT;", "GROUP"),
    (r"DEFINE IDENTIFIER 'mrn' MATCHING '\b[0-9]{6}\b' CASE INSENSITIVE WITH REDACT;", "CASE"),
])
def test_define_identifier_with_a_second_definition_is_rejected(compiler, second, differs):
    with pytest.raises(CompileException) as exc:
        compiler.compile(r"DEFINE IDENTIFIER 'mrn' MATCHING '\b[0-9]{6}\b' WITH REDACT;" + "\n" + second)
    assert f"Custom identifier 'mrn' is already defined with a different {differs}" in str(exc.value)


def test_define_identifier_does_not_carry_a_validator_onto_a_new_pattern(compiler):
    with pytest.raises(CompileException):
        compiler.compile(
            r"DEFINE IDENTIFIER 'account' MATCHING '\b[0-9]{16}\b' WITH REDACT OPTIONS (validator = 'luhn');"
            "\n"
            r"DEFINE IDENTIFIER 'account' MATCHING '\b[0-9]{4}-[0-9]{6}\b' WITH REDACT;")


@pytest.mark.parametrize("option, key", [
    ("classification = 'other'", "classification"),
    ("'pattern' = '[A-Z]{6}'", "pattern"),
    ("groupNumber = 1", "groupNumber"),
    ("caseSensitive = FALSE", "caseSensitive"),
])
@pytest.mark.parametrize("statement", [
    "DEFINE IDENTIFIER 'mrn' MATCHING '[0-9]{6}' WITH REDACT OPTIONS (%s);",
    "REDACT IDENTIFIER('mrn') WITH REDACT OPTIONS (%s);",
    "REDACT SSN, IDENTIFIER('mrn') OPTIONS (validator = 'luhn', %s);",
    "DEIDENTIFY IDENTIFIER('mrn') AS REDACT OPTIONS (%s);",
])
def test_options_cannot_change_an_identifier_definition(compiler, statement, option, key):
    with pytest.raises(CompileException) as exc:
        compiler.compile(statement % option)
    assert f"OPTIONS cannot set '{key}' on a custom identifier" in str(exc.value)


def test_define_identifier_repeated_adds_its_strategy(compiler):
    identifiers = compiler.compile(
        "DEFINE IDENTIFIER 'mrn' MATCHING 'MRN-([0-9]+)' GROUP 1 CASE INSENSITIVE WITH MASK;\n"
        "DEFINE IDENTIFIER 'mrn' MATCHING 'MRN-([0-9]+)' GROUP 1 CASE INSENSITIVE WITH LAST_4;"
    ).policy_json()["identifiers"]["identifiers"]
    assert len(identifiers) == 1
    assert identifiers[0]["pattern"] == "MRN-([0-9]+)"
    assert [s["strategy"] for s in identifiers[0]["identifierFilterStrategies"]] == ["MASK", "LAST_4"]


def test_define_identifier_left_out_group_and_case_match_their_defaults(compiler):
    identifiers = compiler.compile(
        "DEFINE IDENTIFIER 'mrn' MATCHING '[0-9]{6}' WITH MASK;\n"
        "DEFINE IDENTIFIER 'mrn' MATCHING '[0-9]{6}' GROUP 0 CASE SENSITIVE WITH LAST_4;"
    ).policy_json()["identifiers"]["identifiers"]
    assert len(identifiers) == 1
    assert len(identifiers[0]["identifierFilterStrategies"]) == 2


def test_define_identifier_after_a_reference_fills_in_the_pattern(compiler):
    identifiers = compiler.compile(
        "REDACT IDENTIFIER('mrn') WITH MASK;\n"
        "DEFINE IDENTIFIER 'mrn' MATCHING '[0-9]{6}' WITH LAST_4;"
    ).policy_json()["identifiers"]["identifiers"]
    assert len(identifiers) == 1
    assert identifiers[0]["pattern"] == "[0-9]{6}"
    assert len(identifiers[0]["identifierFilterStrategies"]) == 2


# --- scoped-IGNORE error paths ----------------------------------------------


def test_scoped_ignore_with_options_is_rejected(compiler):
    with pytest.raises(CompileException) as exc:
        compiler.compile("IGNORE TERMS ('x') FOR SSN OPTIONS (name='n');")
    assert "OPTIONS is not supported on a scoped IGNORE" in str(exc.value)


def test_ignore_scoped_to_custom_identifier_is_rejected(compiler):
    # IGNORE ... FOR a custom identifier is not supported in v1.0.
    with pytest.raises(CompileException):
        compiler.compile(
            "DEFINE IDENTIFIER 'acct' MATCHING '[0-9]+' WITH MASK;\n"
            "IGNORE TERMS ('x') FOR IDENTIFIER('acct');"
        )


# --- scope-less IGNORE TERMS and PATTERN top-level placement -----------------


def test_scopeless_ignore_terms_goes_to_top_level(compiler):
    policy = compiler.compile("IGNORE TERMS ('a', 'b');").policy_json()
    assert policy["ignored"] == [{"terms": ["a", "b"]}]


def test_scopeless_ignore_pattern_goes_to_top_level(compiler):
    policy = compiler.compile("IGNORE PATTERN '[0-9]+';").policy_json()
    assert policy["ignoredPatterns"] == [{"pattern": "[0-9]+"}]
