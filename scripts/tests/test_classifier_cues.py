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
"""The classifier cue check in validate_spec.py accepts the catalog and reports each kind of mistake."""

from __future__ import annotations

import copy
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import validate_spec  # noqa: E402

CATALOG = validate_spec.load_yaml(validate_spec.SPEC_DIR / "catalog" / "classifier-cues.yaml")
PREDICATES = validate_spec.load_yaml(validate_spec.SPEC_DIR / "catalog" / "predicates.yaml")
SCHEMA = validate_spec.load_schema()
FILTERS = set(SCHEMA["$defs"]["identifiers"]["properties"])
FIELDS = {e["name"]: e["phileas_field"] for e in validate_spec.load_yaml(
    validate_spec.SPEC_DIR / "catalog" / "entity-types.yaml")["entities"]}


def by_name(catalog, name):
    return next(c for c in catalog["classes"] if c["name"] == name)


def test_catalog_is_valid():
    assert validate_spec.classifier_cue_errors(CATALOG, PREDICATES, FILTERS) == []


@pytest.mark.parametrize("change, message", [
    (lambda c: by_name(c, "residential")["filters"].append("streetAdress"), "unknown filter 'streetAdress'"),
    (lambda c: by_name(c, "residential").update(match="word"), "unknown match 'word'"),
    (lambda c: by_name(c, "organizational").update(position="after"), "unknown position 'after'"),
    (lambda c: by_name(c, "organizational").update(cues=[]), "no cues"),
    (lambda c: by_name(c, "organizational")["cues"].append("llp"), "cue 'llp' is listed twice"),
    (lambda c: by_name(c, "organizational")["cues"].append({"phrase": "SBN", "then": "digits"}), "cue 'SBN' needs"),
    (lambda c: by_name(c, "residential")["cues"].append(12), "a cue has no letter or digit: 12"),
    (lambda c: by_name(c, "residential")["cues"].append("#"), "a cue has no letter or digit: '#'"),
    (lambda c: by_name(c, "birthdate")["cues"].append("D.O.B."), "substring cue 'D.O.B.'"),
    (lambda c: by_name(c, "residential").update(match_position="window"), "unknown keys ['match_position']"),
    (lambda c: by_name(c, "role-unknown").update(cues=["x"]), "a default class has no"),
    (lambda c: c["classes"].remove(by_name(c, "role-unknown")), "filter 'streetAddress' has no default class"),
    (lambda c: c["classes"].append(dict(by_name(c, "role-unknown"), name="other")), "already has the default"),
    (lambda c: c["classes"].append(by_name(c, "residential")), "listed twice"),
    (lambda c: c["classes"].remove(by_name(c, "deathdate")), "no class 'deathdate'"),
])
def test_mistake_is_reported(change, message):
    catalog = copy.deepcopy(CATALOG)
    change(catalog)
    errors = validate_spec.classifier_cue_errors(catalog, PREDICATES, FILTERS)
    assert any(message in e for e in errors), errors


def test_filters_agree_across_catalogs_and_schema():
    assert validate_spec.class_filter_errors(CATALOG, PREDICATES, FIELDS, SCHEMA) == []


def test_class_missing_from_the_predicate_catalog_is_reported():
    predicates = copy.deepcopy(PREDICATES)
    predicates["classes"] = [c for c in predicates["classes"] if c["name"] != "ROLE_UNKNOWN"]
    errors = validate_spec.class_filter_errors(CATALOG, predicates, FIELDS, SCHEMA)
    assert errors == ["classifier-cues.yaml: class role-unknown: not in predicates.yaml"]


def test_class_on_different_filters_is_reported():
    predicates = copy.deepcopy(PREDICATES)
    next(c for c in predicates["classes"] if c["name"] == "RESIDENTIAL")["entities"] = ["STREET_ADDRESS"]
    errors = validate_spec.class_filter_errors(CATALOG, predicates, FIELDS, SCHEMA)
    assert len(errors) == 1 and "do not match the entities ['STREET_ADDRESS']" in errors[0]


def test_class_missing_from_class_cues_is_reported():
    schema = copy.deepcopy(SCHEMA)
    del schema["$defs"]["filterDate"]["properties"]["classCues"]["properties"]["deathdate"]
    errors = validate_spec.class_filter_errors(CATALOG, PREDICATES, FIELDS, schema)
    assert len(errors) == 1 and "classCues of 'date' lists ['birthdate']" in errors[0]


@pytest.mark.parametrize("filter_name, class_cues, valid", [
    ("streetAddress", {"organizational": {"cueWords": ["chambers"]}}, True),
    ("streetAddress", {"organizational": {"cueWords": ["LLP"], "defaultCueWords": False}}, True),
    ("streetAddress", {"organizational": {"defaultCueWords": False}}, False),
    ("streetAddress", {"organizational": {"cueWords": [], "defaultCueWords": False}}, False),
    ("streetAddress", {"organizational": {"cueWords": [""]}}, False),
    ("streetAddress", {"organizational": {"removeCueWords": ["LLP"]}}, False),
    ("streetAddress", {"role-unknown": {"cueWords": ["x"]}}, False),
    ("streetAddress", {"birthdate": {"cueWords": ["x"]}}, False),
    ("date", {"birthdate": {"cueWords": ["nacido"]}}, True),
    ("date", {"residential": {"cueWords": ["x"]}}, False),
    ("zipCode", {"residential": {"cueWords": ["x"]}}, False),
    ("ssn", {"residential": {"cueWords": ["x"]}}, False),
])
def test_schema_accepts_class_cues_only_where_they_apply(filter_name, class_cues, valid):
    policy = {"identifiers": {filter_name: {"classCues": class_cues}}}
    assert validate_spec.Draft202012Validator(SCHEMA).is_valid(policy) is valid
