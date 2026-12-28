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
"""The filters with a bundled word list accept terms, which replace it (RFC #65)."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import validate_spec  # noqa: E402

VALIDATOR = validate_spec.Draft202012Validator(validate_spec.load_schema())


@pytest.mark.parametrize("field", ["city", "county", "state", "hospital", "firstName", "surname"])
@pytest.mark.parametrize("terms, valid", [
    (["Quorlan", "Vexbridge North"], True),
    ([], True),
    ("Quorlan", False),
    ([1], False),
    ({"a": "b"}, False),
])
def test_terms_must_be_a_list_of_strings(field, terms, valid):
    assert VALIDATOR.is_valid({"identifiers": {field: {"terms": terms}}}) is valid
