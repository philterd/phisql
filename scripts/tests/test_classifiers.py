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
"""The classifier catalog check in validate_spec.py accepts the catalog and reports each kind of drift."""

from __future__ import annotations

import copy
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import validate_spec  # noqa: E402

CATALOG = validate_spec.load_yaml(validate_spec.SPEC_DIR / "catalog" / "classifiers.yaml")
CUES = validate_spec.load_yaml(validate_spec.SPEC_DIR / "catalog" / "classifier-cues.yaml")
SCHEMA = validate_spec.load_schema()


def option(catalog, name):
    return next(o for o in catalog["types"][0]["options"] if o["name"] == name)


def test_catalog_is_valid():
    assert validate_spec.classifiers_catalog_errors(CATALOG, CUES, SCHEMA) == []


@pytest.mark.parametrize("change, message", [
    (lambda c: c["types"].append({"name": "cues", "options": []}), "do not match the schema's classifier types"),
    (lambda c: c["types"][0]["options"].pop(), "lists options"),
    (lambda c: option(c, "windowCharacters").update(required=True), "requires"),
    (lambda c: option(c, "timeoutMs").update(minimum=0), "has minimum 0"),
    (lambda c: option(c, "endpoint").update(type="integer"), "has type 'integer'"),
    (lambda c: option(c, "bearerToken").update(pattern="^.*$"), "has pattern '^.*$'"),
    (lambda c: option(c, "bearerToken").pop("must"), "no `must` wording"),
    (lambda c: c["classifications"].append({"filter": "zipCode", "classes": [], "unknown": "role-unknown"}),
     "classifications lists"),
    (lambda c: c["classifications"][0].update(unknown="residential"), "has unknown 'residential'"),
    (lambda c: c["classifications"][0]["classes"].append("minor"), "classifier-cues.yaml has"),
    (lambda c: c["entry"]["optional"].append("scope"), "entry keys"),
    (lambda c: c["entry"]["required"].remove("question"), "entry requires"),
    (lambda c: c["entry"]["modes"].append("cues"), "modes"),
    (lambda c: c["errors"].append({"rule": "x"}), "needs a rule and a message"),
])
def test_catalog_drift_is_reported(change, message):
    catalog = copy.deepcopy(CATALOG)
    change(catalog)
    errors = validate_spec.classifiers_catalog_errors(catalog, CUES, SCHEMA)
    assert any(message in e for e in errors), errors


def test_schema_drift_is_reported():
    schema = copy.deepcopy(SCHEMA)
    schema["$defs"]["classifier"]["properties"]["timeoutMs"]["minimum"] = 10
    errors = validate_spec.classifiers_catalog_errors(CATALOG, CUES, schema)
    assert len(errors) == 1 and "the schema has 10" in errors[0]
