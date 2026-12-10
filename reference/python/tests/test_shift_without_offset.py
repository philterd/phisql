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
Verifies the warning for a SHIFT that moves dates by zero days, which every
Phileas runtime applies by leaving the dates in the text. The compiled output
does not change.
"""

import pytest

from phisql import Compiler

NO_OFFSET = ("SHIFT has no offset, so the dates it applies to are left unchanged; give it days, "
             "months, or years, random=TRUE, or a key with filter or classification.")


@pytest.mark.parametrize("strategy, compiled", [
    ("SHIFT", {"strategy": "SHIFT"}),
    ("SHIFT(days=0)", {"strategy": "SHIFT", "shiftDays": 0}),
    ("SHIFT(days=0, months=0, years=0)",
     {"strategy": "SHIFT", "shiftDays": 0, "shiftMonths": 0, "shiftYears": 0}),
    ("SHIFT(random=FALSE)", {"strategy": "SHIFT", "shiftRandom": False}),
    ("SHIFT(futureDates=TRUE)", {"strategy": "SHIFT", "futureDates": True}),
])
def test_shift_without_an_offset_warns(strategy, compiled):
    r = Compiler().compile(f"REDACT DATE WITH {strategy};")
    assert r.warnings() == [NO_OFFSET]
    # The output is unchanged.
    assert r.policy_json()["identifiers"]["date"]["dateFilterStrategies"] == [compiled]


def test_deidentify_with_a_shift_without_an_offset_warns():
    assert Compiler().compile("DEIDENTIFY DATE AS SHIFT;").warnings() == [NO_OFFSET]


def test_misspelled_offset_warns_about_the_name_and_the_dates():
    warnings = Compiler().compile("REDACT DATE WITH SHIFT(day=30);").warnings()
    assert len(warnings) == 2
    assert warnings[0].startswith("SHIFT argument 'day' at line 1 was passed through")
    assert warnings[1] == NO_OFFSET


def test_warning_is_given_once():
    r = Compiler().compile(
        "REDACT DATE WITH SHIFT WHERE CONFIDENCE > 0.9;\n"
        "REDACT DATE WITH SHIFT(days=0);")
    assert r.warnings() == [NO_OFFSET]


@pytest.mark.parametrize("source", [
    "REDACT DATE WITH SHIFT(days=30);",
    "REDACT DATE WITH SHIFT(days=-30);",
    "REDACT DATE WITH SHIFT(days=0, months=2);",
    "REDACT DATE WITH SHIFT(years=-1);",
    "REDACT DATE WITH SHIFT(shiftDays=30);",
    "REDACT DATE WITH SHIFT(random=TRUE);",
    "REDACT DATE WITH SHIFT(random=TRUE, scope=CONTEXT);",
    "REDACT SSN WITH REDACT;\n"
    "REDACT DATE WITH SHIFT(key='env:DATE_SHIFT_KEY', filter=SSN, min_days=30, max_days=365);",
    "REDACT DATE WITH RELATIVE;",
    "REDACT DATE;",
])
def test_shift_with_an_offset_does_not_warn(source):
    assert Compiler().compile(source).warnings() == []
