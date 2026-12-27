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
"""The default cue word check in validate_spec.py accepts the catalog and reports each kind of mistake."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import validate_spec  # noqa: E402

DEFS = validate_spec.load_schema()["$defs"]
ENTITIES = {e["name"]: e for e in validate_spec.load_yaml(
    validate_spec.SPEC_DIR / "catalog" / "entity-types.yaml")["entities"]}


def test_financial_account_is_valid():
    entry = ENTITIES["FINANCIAL_ACCOUNT"]
    assert entry["default_cue_words"]
    assert validate_spec.default_cue_word_errors(entry, DEFS["filterFinancialAccount"]) == []


def test_entity_without_cue_words_is_valid():
    assert validate_spec.default_cue_word_errors(ENTITIES["SSN"], DEFS["filterSsn"]) == []


@pytest.mark.parametrize("cues, message", [
    ([], "at least one cue word"),
    ("account", "at least one cue word"),
    (["account", "Account"], "'Account' is listed twice"),
    (["account", "#"], "a cue word has no letter or digit: '#'"),
    (["account", 12], "a cue word has no letter or digit: 12"),
])
def test_mistake_is_reported(cues, message):
    entry = dict(ENTITIES["FINANCIAL_ACCOUNT"], default_cue_words=cues)
    errors = validate_spec.default_cue_word_errors(entry, DEFS["filterFinancialAccount"])
    assert any(message in e for e in errors), errors


def test_cue_words_on_another_filter_are_reported():
    entry = dict(ENTITIES["SSN"], default_cue_words=["SSN"])
    errors = validate_spec.default_cue_word_errors(entry, DEFS["filterSsn"])
    assert any("'ssn' is not a cue word filter" in e for e in errors), errors
