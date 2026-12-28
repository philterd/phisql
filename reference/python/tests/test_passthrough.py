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
Verifies that a strategy argument must set a property of the strategy definition
of the filter being redacted (RFC #131), and that any such property passes through.
"""

import pytest

from phisql import CompileException, Compiler, PolicySchema
from phisql.catalog import Catalog
from phisql.compiler import _BASE_STRATEGY_DEF, _FIELD_STRATEGY_DEFS


def _error(source):
    with pytest.raises(CompileException) as e:
        Compiler().compile(source)
    return str(e.value)


def test_unknown_argument_is_rejected():
    assert _error("POLICY p;\nREDACT SSN WITH MASK(bogus='x');") == (
        "MASK argument 'bogus' at line 2 is not a property of baseFilterStrategy "
        "in the redaction policy schema")


@pytest.mark.parametrize("source, argument, definition", [
    ("REDACT DATE WITH SHIFT(days=3, foo=1);", "foo", "dateFilterStrategy"),
    ("REDACT ZIP_CODE WITH TRUNCATE(digits=3);", "digits", "zipCodeFilterStrategy"),
    # Base strategy properties that a date strategy does not have.
    ("REDACT DATE WITH MASK(caseSensitive=true);", "caseSensitive", "dateFilterStrategy"),
    ("REDACT DATE WITH MASK(mappings=('a'='b'));", "mappings", "dateFilterStrategy"),
    # A date strategy property that a base strategy does not have.
    ("REDACT SSN WITH MASK(shiftDays=3);", "shiftDays", "baseFilterStrategy"),
    # Each entity is checked against its own filter.
    ("REDACT SSN, DATE WITH MASK(caseSensitive=true);", "caseSensitive", "dateFilterStrategy"),
    ("DEIDENTIFY SSN AS MASK(caseSensitive=true), DATE AS MASK(caseSensitive=true);",
     "caseSensitive", "dateFilterStrategy"),
])
def test_argument_is_checked_against_the_filter_being_redacted(source, argument, definition):
    assert f"argument '{argument}' at line 1 is not a property of {definition} " in _error(source)


@pytest.mark.parametrize("source", [
    "REDACT DATE WITH SHIFT(random=TRUE, replacementScope=CONTEXT);",
    "REDACT DATE WITH SHIFT(random=TRUE, scope=CONTEXT);",
    "REDACT SSN WITH REDACT; REDACT DATE WITH SHIFT(key='env:K', filter=SSN, min_days=1, max_days=30);",
    "REDACT DATE WITH MASK(shiftDays=3);",
    "REDACT ZIP_CODE WITH MASK(caseSensitive=true);",
    "REDACT SURNAME WITH MAP_REPLACE(mappings = ('Smith' = 'Jones'), caseSensitive = FALSE);",
    "REDACT EMAIL_ADDRESS WITH MASK(salt=TRUE);",
    "REDACT SSN WITH STATIC_REPLACE(value='X', scope=CONTEXT);",
    "REDACT DATE WITH SHIFT(days=30);",
])
def test_schema_properties_and_catalog_arguments_are_accepted(source):
    assert Compiler().compile(source).warnings() == []


def test_catalog_argument_with_a_list_value_is_rejected():
    # A catalogued argument is mapped only from a single value; a list passes through by name.
    assert "SHIFT argument 'days' at line 1" in _error("REDACT DATE WITH SHIFT(days=[3]);")


def test_argument_names_are_matched_to_the_schema_case_sensitively():
    # Phileas reads properties by exact name, so a wrongly cased one is not applied.
    assert "'ReplacementScope'" in _error("REDACT DATE WITH SHIFT(random=TRUE, ReplacementScope=CONTEXT);")


@pytest.mark.parametrize("source", [
    "DEIDENTIFY SSN AS MASK(bogus=1);",
    "REDACT IDENTIFIER('mrn') WITH REDACT(bogus=1);",
    "DEFINE IDENTIFIER 'mrn' MATCHING '\\bMRN\\d+\\b' WITH REDACT(bogus=1);",
    "DEFINE DICTIONARY 'meds' TERMS ('aspirin') WITH REDACT(bogus=1);",
    "DEFINE SECTION START 'a' END 'b' WITH REDACT(bogus=1);",
    "DETECT PHEYE LABELS ('PERSON') WITH REDACT(bogus=1);",
])
def test_every_statement_with_a_strategy_is_checked(source):
    assert "'bogus' at line 1 is not a property of baseFilterStrategy" in _error(source)


@pytest.mark.parametrize("sheet, where", [
    ("columns = [(header = 'SSN', action = 'redact', strategies = [(strategy = 'MASK', bogus = 1)])]",
     "column strategies"),
    ("columns = [(header = 'SSN', action = 'redact', strategies = [(bogus = 1)])]", "column strategies"),
    ("unlistedColumns = 'redact', unlistedStrategies = [(strategy = 'MASK', bogus = 1)]", "unlistedStrategies"),
])
def test_unknown_setting_on_a_column_strategy_is_rejected(sheet, where):
    source = f"REDACT EMAIL_ADDRESS WITH REDACT;\nCONFIGURE TABULAR SHEET ({sheet});"
    assert _error(source) == f"Unknown setting in {where}: bogus"


@pytest.mark.parametrize("source", [
    "REDACT SSN WITH MASK(strategy=1);",
    "REDACT SSN WITH MASK(strategy=('a'='b'));",
    "REDACT SSN WITH MASK(strategy='REDACT');",
    "DEIDENTIFY SSN AS MASK(strategy='MASK');",
])
def test_argument_named_strategy_is_rejected(source):
    assert _error(source) == "MASK argument 'strategy' at line 1 is not allowed: the strategy is already MASK"


# OPTIONS is not checked (docs/using.md), but no value there may crash the compiler.
@pytest.mark.parametrize("source", [
    "REDACT SSN OPTIONS (ssnFilterStrategies = [(strategy = 1)]);",
    "REDACT SSN OPTIONS (ssnFilterStrategies = [(strategy = ('a' = 'b'))]);",
    "REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = [1])]);",
    "REDACT DATE OPTIONS (dateFilterStrategies = [1]);",
    "REDACT DATE OPTIONS (dateFilterStrategies = 1);",
])
def test_malformed_strategies_in_options_do_not_crash(source):
    Compiler().compile(source)


@pytest.mark.parametrize("source, message", [
    ("REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = 1, shiftKey = 1)]);",
     '1 does not take a key; only SHIFT does'),
    ("REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = 1, hmacLength = 16)]);",
     '1 does not take an HMAC length; only HMAC_SHA256 does'),
    ("REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = 1, hmacFormat = '%h')]);",
     '1 does not take an HMAC format; only HMAC_SHA256 does'),
    ("REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = ('a' = 'b'), shiftKey = 1)]);",
     '{"a":"b"} does not take a key; only SHIFT does'),
    ("REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = ('a' = 'b'), hmacLength = 16)]);",
     '{"a":"b"} does not take an HMAC length; only HMAC_SHA256 does'),
    ("REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = ('a' = 'b'), hmacFormat = '%h')]);",
     '{"a":"b"} does not take an HMAC format; only HMAC_SHA256 does'),
    ("REDACT DATE OPTIONS (dateFilterStrategies = [(shiftKey = 1)]);",
     'REDACT does not take a key; only SHIFT does'),
    ("REDACT DATE OPTIONS (dateFilterStrategies = [(hmacLength = 16)]);",
     'REDACT does not take an HMAC length; only HMAC_SHA256 does'),
    ("REDACT DATE OPTIONS (dateFilterStrategies = [(hmacFormat = '%h')]);",
     'REDACT does not take an HMAC format; only HMAC_SHA256 does'),
])
def test_strategy_in_options_is_named_in_errors(source, message):
    assert _error(source) == message


@pytest.mark.parametrize("source, message", [
    ("REDACT SSN OPTIONS (ssnFilterStrategies = 1); REDACT SSN WITH MASK;",
     'ssnFilterStrategies must be a list'),
    ("REDACT SSN OPTIONS (ssnFilterStrategies = 'x'); REDACT SSN WITH MASK;",
     'ssnFilterStrategies must be a list'),
    ("REDACT SSN OPTIONS (ssnFilterStrategies = TRUE); REDACT SSN WITH MASK;",
     'ssnFilterStrategies must be a list'),
    ("REDACT SSN OPTIONS (ssnFilterStrategies = ('a' = 'b')); REDACT SSN WITH MASK;",
     'ssnFilterStrategies must be a list'),
    ("REDACT SSN OPTIONS (ssnFilterStrategies = 1); DEIDENTIFY SSN AS MASK;",
     'ssnFilterStrategies must be a list'),
    ("DEFINE IDENTIFIER 'mrn' MATCHING 'M[0-9]+' WITH MASK OPTIONS (identifierFilterStrategies = 1); REDACT IDENTIFIER('mrn') WITH REDACT;",
     'identifierFilterStrategies must be a list'),
    ("REDACT SSN OPTIONS (ignored = 1); IGNORE TERMS ('a') FOR SSN;",
     'ignored must be a list'),
    ("REDACT SSN OPTIONS (ignoredPatterns = 1); IGNORE PATTERN 'a' FOR SSN;",
     'ignoredPatterns must be a list'),
    ("REDACT SSN; REDACT DATE WITH SHIFT(shiftKey=1, filter=SSN, key='env:K', min_days=1, max_days=30);",
     'shiftKey must be a setting list'),
    ("REDACT SSN; REDACT DATE WITH SHIFT(shiftKey='x', filter=SSN, key='env:K', min_days=1, max_days=30);",
     'shiftKey must be a setting list'),
    ("REDACT SSN; REDACT DATE WITH SHIFT(shiftKey=['a'], filter=SSN, key='env:K', min_days=1, max_days=30);",
     'shiftKey must be a setting list'),
    ("REDACT SSN; REDACT DATE WITH SHIFT(filter=SSN, key='env:K', min_days=1, max_days=30, shiftKey=1);",
     'shiftKey must be a setting list'),
    ("REDACT SSN; REDACT DATE WITH SHIFT(key='env:K', min_days=1, max_days=30, shiftKey=(filter=['ssn']));",
     'SHIFT filter must be a string'),
    ("REDACT DATE WITH SHIFT(key='env:K', min_days=1, max_days=30, shiftKey=(classification=1));",
     'SHIFT classification must be a string'),
])
def test_value_of_the_wrong_type_is_rejected(source, message):
    assert _error(source) == message


def test_shift_key_as_a_setting_list_is_accepted():
    r = Compiler().compile("REDACT SSN; REDACT DATE WITH SHIFT(shiftKey=(filter='ssn'), key='env:K', min_days=1, max_days=30);")
    assert r.policy_json()["identifiers"]["date"]["dateFilterStrategies"] == [{
        "strategy": "SHIFT", "shiftKey": {"filter": "ssn", "key": "env:K", "minDays": 1, "maxDays": 30}}]


@pytest.mark.parametrize("source, message", [
    ("REDACT DATE WITH ABBREVIATE;",
     "ABBREVIATE cannot be applied to DATE"),
    ("REDACT DATE WITH MAP_REPLACE(generator='g');",
     "MAP_REPLACE cannot be applied to DATE"),
    ("REDACT SSN, DATE WITH ABBREVIATE;",
     "ABBREVIATE cannot be applied to DATE"),
    ("DEIDENTIFY DATE AS ABBREVIATE;",
     "ABBREVIATE cannot be applied to DATE"),
    ("REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = 'ABBREVIATE')]);",
     "ABBREVIATE cannot be applied to DATE"),
    ("DEFINE GENERATOR 'g' TYPE 'ollama' OPTIONS (prompt = 'A: {{token}}', timeoutMs = 1000, 'type' = 'other');",
     "OPTIONS cannot set 'type' on a generator. Set it with TYPE."),
    ("DEFINE GENERATOR 'g' TYPE 'ollama' OPTIONS ('type' = 'ollama', prompt = 'A: {{token}}', timeoutMs = 1000);",
     "OPTIONS cannot set 'type' on a generator. Set it with TYPE."),
    ("DEFINE GENERATOR 'g' TYPE 'other' OPTIONS (prompt = 'A: {{token}}', timeoutMs = 1000);",
     "Generator type must be one of ollama; got 'other'"),
    ("DEFINE GENERATOR 'g' TYPE 'OLLAMA' OPTIONS (prompt = 'A: {{token}}', timeoutMs = 1000);",
     "Generator type must be one of ollama; got 'OLLAMA'"),
    ("DEFINE GENERATOR 'g' TYPE '' OPTIONS (prompt = 'A: {{token}}', timeoutMs = 1000);",
     "Generator type must be one of ollama; got ''"),
])
def test_strategy_or_generator_type_the_schema_refuses_is_rejected(source, message):
    assert _error(source) == message


@pytest.mark.parametrize("source", [
    "REDACT ZIP_CODE, SURNAME WITH ABBREVIATE;",
    "REDACT ZIP_CODE, SURNAME WITH MAP_REPLACE(mappings=('a'='b'));",
    "REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = 'OTHER')]);",
    "DEFINE GENERATOR 'g' TYPE 'ollama' OPTIONS (prompt = 'A: {{token}}', timeoutMs = 1000, extra = ('type' = 'x'));",
])
def test_strategy_and_generator_checks_accept(source):
    Compiler().compile(source)


@pytest.mark.parametrize("value", ["'NOPE'", "'SHIFT'", "'MAP_REPLACE'", "'ENCRYPT'", "'abbrev\u0131ate'", "'la\ufb06_4'", "'ma\u017fk'", "7", "TRUE"])
@pytest.mark.parametrize("entity", ["SURNAME", "ZIP_CODE"])
def test_fallback_strategy_the_schema_refuses_is_rejected(entity, value):
    assert _error(f"REDACT {entity} WITH MAP_REPLACE(fallbackStrategy={value});").startswith(
        "Argument 'fallbackStrategy' must be one of ")


def test_fallback_strategy_takes_exactly_the_schema_values():
    defs = PolicySchema.get_schema_dict()["$defs"]
    arg = Catalog.load_default().get_strategy("MAP_REPLACE").find_arg("fallbackStrategy")
    for definition in ("baseFilterStrategy", "zipCodeFilterStrategy"):
        assert list(arg.enum_values) == defs[definition]["properties"]["fallbackStrategy"]["enum"]
    for value in arg.enum_values:
        r = Compiler().compile(f"REDACT SURNAME WITH MAP_REPLACE(fallbackStrategy='{value.lower()}');")
        assert r.policy_json()["identifiers"]["surname"]["surnameFilterStrategies"][0]["fallbackStrategy"] == value


def test_every_strategy_compiles_only_where_the_schema_allows_it():
    catalog = Catalog.load_default()
    defs = PolicySchema.get_schema_dict()["$defs"]
    checked = 0
    for entity in catalog._entities_by_name.values():
        definition = _FIELD_STRATEGY_DEFS.get(entity.phileas_field, _BASE_STRATEGY_DEF)
        allowed = defs[definition]["properties"]["strategy"]["enum"]
        for strategy in catalog._strategies_by_name.values():
            args = "(value='x')" if strategy.name == "STATIC_REPLACE" else ""  # value is required
            try:
                Compiler().compile(f"REDACT {entity.name} WITH {strategy.name}{args};")
                compiled = True
            except CompileException:
                compiled = False
            assert compiled == (strategy.phileas_enum in allowed), f"{strategy.name} on {entity.name}"
            checked += 1
    assert checked > 400


def test_the_first_unknown_argument_is_reported():
    assert "'first' at line 1" in _error(
        "REDACT SSN WITH MASK(first=1);\nDEIDENTIFY EMAIL_ADDRESS AS MASK(second=1);")


def test_strategy_definitions_match_the_schema():
    # Each filter's strategies use the definition the compiler checks arguments against.
    defs = PolicySchema.get_schema_dict()["$defs"]
    checked = 0
    for field, node in defs["identifiers"]["properties"].items():
        ref = node.get("$ref") or node.get("items", {}).get("$ref", "")
        filter_def = defs.get(ref.rsplit("/", 1)[-1], {})
        for name, prop in filter_def.get("properties", {}).items():
            if name.endswith("FilterStrategies"):
                expected = _FIELD_STRATEGY_DEFS.get(field, _BASE_STRATEGY_DEF)
                assert prop["items"]["$ref"] == f"#/$defs/{expected}", field
                checked += 1
    assert checked > 30
