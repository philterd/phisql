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
Checks the test vectors in the schema's hmac description (RFC #119).

The descriptions of hmac and dateShiftKey are the specification of how a value is
normalized before it is hashed, and the Phileas runtimes are written from them. This
file implements those rules on their own, so a wrong token in the description, or an
example that contradicts the rules, fails here.
"""

import hashlib
import hmac
import json
import re
import sys
import unicodedata
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from validate_spec import SCHEMA_VERSION  # noqa: E402

SCHEMA = json.loads(
    (Path(__file__).resolve().parents[2] / "schema" / SCHEMA_VERSION / "schema.json").read_text(encoding="utf-8"))
DEFS = SCHEMA["$defs"]
HMAC = DEFS["hmac"]["description"]
SHIFT = DEFS["dateShiftKey"]["description"]

DIGITS = {"ssn", "itin", "canadaSin", "creditCard", "ein", "zipCode", "bankRoutingNumber", "npi"}
ALPHANUMERIC = {"ibanCode", "vin", "trackingNumber", "deaNumber"}
HEX = {"macAddress"}
UPPER = {"medicalRecordNumber", "healthPlanMemberId", "mbi", "driversLicense", "passportNumber", "financialAccount"}
NAMES = {"person", "firstName", "surname", "city", "county", "state", "hospital", "dictionaries"}
EMAIL = {"emailAddress"}
# Surrounding whitespace removed, and nothing else (identifiers also has its own case rule).
TRIMMED = {"age", "bitcoinAddress", "currency", "date", "deviceIdentifier", "identifiers", "ipAddress",
           "pheyes", "phoneNumber", "phoneNumberExtension", "sections", "streetAddress", "url"}

WHITESPACE = "\\t-\\r\\x1c-\\x20\\u1680\\u2028\\u2029"
SEPARATORS = WHITESPACE + "\\x85\\u180e\\-\\xad\\u2010-\\u2015\\u2212.:"


def _trim(value):
    return re.sub(f"^[{WHITESPACE}]+|[{WHITESPACE}]+$", "", value)


def _lower(value):
    return value.lower().replace("\u03c2", "\u03c3")


def _keep(value, kept):
    if re.search(f"[{kept}]", value) and not re.search(f"[^{kept}{SEPARATORS}]", value):
        return re.sub(f"[^{kept}]", "", value)
    return None


def normalize(value, filter_key, case_sensitive=True):
    value = unicodedata.normalize("NFKC", value)
    if filter_key in DIGITS:
        kept = _keep(value, "0-9")
        return _trim(value) if kept is None else kept
    if filter_key in ALPHANUMERIC:
        kept = _keep(value, "A-Za-z0-9")
        return _trim(value) if kept is None else kept.upper()
    if filter_key in HEX:
        kept = _keep(value, "0-9A-Fa-f")
        return _trim(value) if kept is None else kept.lower()
    if filter_key in UPPER:
        return value.upper().replace(" ", "").replace("-", "")
    if filter_key in NAMES:
        return _trim(re.sub(f"[{WHITESPACE}]+", " ", _lower(value)))
    if filter_key in EMAIL:
        return _lower(_trim(value))
    value = _trim(value)
    return value if case_sensitive else _lower(value)


def token(value, filter_key, length=16, **kwargs):
    return hmac.new(b"test-key", normalize(value, filter_key, **kwargs).encode("utf-8"),
                    hashlib.sha256).hexdigest()[:length]


# Each group is one token. The values and the token must both be in the hmac description.
VECTORS = [
    ("ssn", ["123-45-6789", "123456789"]),
    ("ssn", ["234-56-7890"]),
    ("creditCard", ["4111 1111 1111 1111", "4111-1111-1111-1111", "4111111111111111"]),
    ("ibanCode", ["GB82 WEST 1234 5698 7654 32", "gb82west12345698765432"]),
    ("emailAddress", ["Jane.Doe@Example.com", "jane.doe@example.com"]),
    ("macAddress", ["00:1A:2B:3C:4D:5E", "001a.2b3c.4d5e"]),
    ("person", ["John Smith", "JOHN SMITH", "John  Smith"]),
    ("person", ["Smith, John"]),
    ("person", ["ΝΙΚΟΣ", "νικος"]),
    ("city", ["New York", "NEW YORK"]),
    ("dictionaries", ["ACME Corp", "acme corp", "ACME  Corp"]),
    ("identifiers", ["１２３４５６", "123456"]),
    ("medicalRecordNumber", ["ß-12345", "SS12345"]),
    ("zipCode", ["K1A 0B1"]),
    ("zipCode", ["V1C 0D1"]),
    ("creditCard", ["XXXX-XXXX-XXXX-1111"]),
    ("creditCard", ["1111"]),
    ("ssn", ["N/A"]),
    ("ssn", ["unknown"]),
]


@pytest.mark.parametrize("filter_key,values", VECTORS, ids=lambda v: v if isinstance(v, str) else v[0])
def test_vector_is_in_the_description(filter_key, values):
    tokens = {token(value, filter_key) for value in values}
    assert len(tokens) == 1, f"{values} give different tokens"
    # The values must come right before their token, so two swapped tokens fail.
    note = r"(?: \([^)]*\))?"
    listed = r",? (?:and )?".join(re.escape(value) + note for value in values)
    assert re.search(rf"{listed}(?: is| are)?(?: replaced)?(?: by)? {tokens.pop()}", HMAC)


def test_every_token_in_the_description_is_a_vector():
    known = {token(values[0], filter_key, 64) for filter_key, values in VECTORS}
    examples = {value for _, values in VECTORS for value in values}
    for written in set(re.findall(r"\b[0-9a-f]{16,64}\b", HMAC)) - examples:
        assert any(full.startswith(written) for full in known), f"{written} is no vector's token"


def test_different_values_have_different_tokens():
    tokens = [token(values[0], filter_key) for filter_key, values in VECTORS]
    # The custom identifier 123456 and every other vector are different values.
    assert len(set(tokens)) == len(tokens)


def test_every_filter_has_a_rule():
    groups = [DIGITS, ALPHANUMERIC, HEX, UPPER, NAMES, EMAIL, TRIMMED]
    assert sorted(key for group in groups for key in group) == sorted(DEFS["identifiers"]["properties"])
    for key in set().union(*groups) - TRIMMED:
        assert re.search(rf"\b{key}\b", HMAC), f"{key} is not in the hmac description"


def test_the_rules_are_the_same_in_both_descriptions():
    for rule in ("a value with at least one ASCII digit and nothing else but separators keeps only the ASCII digits 0 to 9",
                 "any other value of those filters only has surrounding whitespace removed",
                 "is upper-cased, with spaces (U+0020) and hyphens (U+002D) removed"):
        assert rule in HMAC and rule in SHIFT
    start, end = "Separators are ", "when it is loaded."
    shared = HMAC[HMAC.index(start):HMAC.index(end) + len(end)]
    assert shared in SHIFT


@pytest.mark.parametrize("separator", [chr(c) for c in (
    *range(0x09, 0x0E), *range(0x1C, 0x21), 0x85, 0xA0, 0xAD, 0x1680, 0x180E, *range(0x2000, 0x200B),
    *range(0x2010, 0x2016), 0x2028, 0x2029, 0x202F, 0x205F, 0x2212, 0x3000, 0xFE58, 0xFE63, 0xFF0D,
    ord("-"), ord("."), ord(":"))], ids=lambda c: f"U+{ord(c):04X}")
def test_the_rule_applies_with_every_separator_a_filter_matches(separator):
    assert normalize(f"12{separator}3456789", "ein") == "123456789"


@pytest.mark.parametrize("value", ["", "--", "N/A", "****-1111", "card 4111", "K1A 0B1"])
def test_a_value_with_other_characters_is_only_trimmed(value):
    assert normalize(f" {value} ", "creditCard") == value


@pytest.mark.parametrize("value,expected", [
    ("Σ", "σ"), ("ς", "σ"), ("\u0130", "i\u0307"), ("ABC", "abc"), (" A  B ", "a  b"), ("a\x85", "a\x85")])
def test_case_insensitive_custom_identifier(value, expected):
    assert normalize(value, "identifiers", case_sensitive=False) == expected
