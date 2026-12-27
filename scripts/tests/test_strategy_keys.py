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
"""The schema refuses an unknown key on a strategy and accepts every documented one (RFC #131)."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import validate_spec  # noqa: E402

SCHEMA = validate_spec.load_schema()
VALIDATOR = validate_spec.Draft202012Validator(SCHEMA)

VALUES = {
    "string": "x", "integer": 1, "number": 1, "boolean": True, "array": [], "object": {},
}
SPECIFIC = {
    "hmacLength": 16, "color": "red", "shiftKey": {"key": "env:K", "filter": "ssn", "minDays": 1, "maxDays": 30},
}


def _policy(target, strategy):
    if target == "column":
        sheet = {"columns": [{"header": "A", "action": "redact", "strategies": [strategy]}]}
        return {"identifiers": {}, "tabular": {"sheets": [sheet]}}
    return {"identifiers": {target: {f"{target}FilterStrategies": [strategy]}}}


TARGETS = {
    "ssn": "baseFilterStrategy",
    "zipCode": "zipCodeFilterStrategy",
    "date": "dateFilterStrategy",
    "column": "baseFilterStrategy",
}


@pytest.mark.parametrize("target", TARGETS)
def test_unknown_key_is_refused(target):
    assert VALIDATOR.is_valid(_policy(target, {"strategy": "MASK"}))
    errors = list(VALIDATOR.iter_errors(_policy(target, {"strategy": "MASK", "maskChar": "#"})))
    assert len(errors) == 1
    assert "'maskChar' was unexpected" in errors[0].message


@pytest.mark.parametrize("target, name", [
    (target, name)
    for target, definition in TARGETS.items()
    for name in SCHEMA["$defs"][definition]["properties"]
    if not (target == "column" and name == "condition")  # a column strategy has no condition
])
def test_every_documented_key_is_accepted(target, name):
    prop = SCHEMA["$defs"][TARGETS[target]]["properties"][name]
    kind = prop.get("type")
    kind = kind[0] if isinstance(kind, list) else kind
    value = SPECIFIC.get(name, prop["enum"][0] if "enum" in prop else VALUES.get(kind, "x"))
    # A few keys also need a certain strategy or another key; only the key itself is checked here.
    errors = [e.message for e in VALIDATOR.iter_errors(_policy(target, {name: value}))
              if e.validator == "additionalProperties"]
    assert errors == []
