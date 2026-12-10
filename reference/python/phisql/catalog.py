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
In-memory view of the PhiSQL spec catalog YAML files.

The catalog files under ``spec/v1.0/catalog/`` are the single source of truth
for entity types, strategies, keywords, and predicate forms. The compiler is
driven entirely by them; this module loads the subset the compiler needs
(entity types, strategies, and predicates). Lookups by name are case-insensitive, matching
the language spec.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

import yaml

from . import _paths


@dataclass(frozen=True)
class StrategyArg:
    """A named argument allowed on a strategy."""

    name: str
    phileas_field: Optional[str]
    type: Optional[str]
    enum_values: tuple = ()


@dataclass(frozen=True)
class Strategy:
    """Catalog entry for a filter strategy."""

    name: str
    phileas_enum: str
    args: tuple = ()
    #: True when the catalog marks this strategy date-only
    #: (``phileas_strategy_def: dateFilterStrategy``); it may target only DATE.
    date_only: bool = False
    #: True when the catalog marks this strategy ZIP code-only
    #: (``phileas_strategy_def: zipCodeFilterStrategy``); it may target only ZIP_CODE.
    zip_code_only: bool = False
    #: The schema ``$defs`` entry this strategy and its arguments are validated
    #: against (``phileas_strategy_def``, default ``baseFilterStrategy``).
    phileas_strategy_def: str = "baseFilterStrategy"

    def find_arg(self, arg_name: Optional[str]) -> Optional[StrategyArg]:
        """Returns the strategy argument with the given name, or None."""
        if arg_name is None:
            return None
        for arg in self.args:
            if arg.name.lower() == arg_name.lower():
                return arg
        return None


@dataclass(frozen=True)
class EntityType:
    """Catalog entry for an entity type."""

    name: str
    phileas_field: str
    phileas_strategies_field: str
    #: Earlier names for the strategies array that an engine must still read. The
    #: primary name above is the one to emit.
    phileas_strategies_field_aliases: tuple = ()


@dataclass(frozen=True)
class Predicate:
    """Catalog entry for a WHERE predicate."""

    name: str
    #: Comparison operators, such as ``>`` and ``STARTSWITH``.
    compare_ops: tuple
    #: ``number``, ``integer``, or ``string``.
    value_type: str
    phileas_template: str
    #: PhiSQL operator to the operator emitted for it, when they differ.
    phileas_ops: dict
    #: Entity types it applies to; empty when it applies to every target.
    entities: tuple = ()
    #: Operators that test a class, such as ``IS``; empty when there are none.
    class_ops: tuple = ()
    class_template: Optional[str] = None

    def phileas_op(self, op: str) -> str:
        return self.phileas_ops.get(op, op)


@dataclass(frozen=True)
class ConditionClass:
    """Catalog entry for a class that a predicate's class operators accept."""

    name: str
    predicate: str
    phileas_class: str
    entities: tuple


class Catalog:
    """Loaded entity-type, strategy, and predicate catalogs, keyed case-insensitively."""

    #: Catalog version (matches the spec version this catalog targets).
    VERSION = "v1.0"

    def __init__(self, entities_by_name: dict, strategies_by_name: dict,
                 predicates_by_name: Optional[dict] = None,
                 classes_by_name: Optional[dict] = None,
                 classifiers: Optional[dict] = None):
        self._entities_by_name = entities_by_name
        self._strategies_by_name = strategies_by_name
        self._predicates_by_name = predicates_by_name or {}
        self._classes_by_name = classes_by_name or {}
        self._classifiers = classifiers or {"types": [], "classifications": [], "entry": {}}

    @classmethod
    def load_default(cls) -> "Catalog":
        """Loads the v1.0 catalog from the spec ``catalog/`` directory."""
        catalog_dir = _paths.catalog_dir()

        entities = {}
        with (catalog_dir / "entity-types.yaml").open(encoding="utf-8") as fh:
            root = yaml.safe_load(fh)
        for item in root.get("entities") or []:
            entity = EntityType(
                name=item["name"],
                phileas_field=item["phileas_field"],
                phileas_strategies_field=item["phileas_strategies_field"],
                phileas_strategies_field_aliases=tuple(
                    item.get("phileas_strategies_field_aliases") or ()
                ),
            )
            entities[entity.name.upper()] = entity

        strategies = {}
        with (catalog_dir / "strategies.yaml").open(encoding="utf-8") as fh:
            root = yaml.safe_load(fh)
        for item in root.get("strategies") or []:
            args = []
            for raw in item.get("args") or []:
                enum_values = raw.get("enum_values") or []
                args.append(
                    StrategyArg(
                        name=raw["name"],
                        phileas_field=raw.get("phileas_field"),
                        type=raw.get("type"),
                        enum_values=tuple(enum_values),
                    )
                )
            strategy = Strategy(
                name=item["name"],
                phileas_enum=item["phileas_enum"],
                args=tuple(args),
                date_only=item.get("phileas_strategy_def") == "dateFilterStrategy",
                zip_code_only=item.get("phileas_strategy_def") == "zipCodeFilterStrategy",
                phileas_strategy_def=item.get("phileas_strategy_def") or "baseFilterStrategy",
            )
            strategies[strategy.name.upper()] = strategy

        predicates = {}
        classes = {}
        with (catalog_dir / "predicates.yaml").open(encoding="utf-8") as fh:
            root = yaml.safe_load(fh)
        for item in root.get("predicates") or []:
            predicates[item["name"].upper()] = Predicate(
                name=item["name"],
                compare_ops=tuple(item["compare_ops"]),
                value_type=item["value_type"],
                phileas_template=item["phileas_template"],
                phileas_ops=item.get("phileas_ops") or {},
                entities=tuple(item.get("entities") or ()),
                class_ops=tuple(item.get("class_ops") or ()),
                class_template=item.get("class_template"),
            )
        for item in root.get("classes") or []:
            classes[(item["predicate"].upper(), item["name"].upper())] = ConditionClass(
                name=item["name"],
                predicate=item["predicate"],
                phileas_class=item["phileas_class"],
                entities=tuple(item["entities"]),
            )

        with (catalog_dir / "classifiers.yaml").open(encoding="utf-8") as fh:
            classifiers = yaml.safe_load(fh)

        return cls(entities, strategies, predicates, classes, classifiers)

    def get_entity(self, name: Optional[str]) -> Optional[EntityType]:
        """Returns the entity type with the given (case-insensitive) name, or None."""
        if name is None:
            return None
        return self._entities_by_name.get(name.upper())

    def get_strategy(self, name: Optional[str]) -> Optional[Strategy]:
        """Returns the strategy with the given (case-insensitive) name, or None."""
        if name is None:
            return None
        return self._strategies_by_name.get(name.upper())

    def get_predicate(self, name: Optional[str]) -> Optional[Predicate]:
        """Returns the predicate with the given (case-insensitive) name, or None."""
        if name is None:
            return None
        return self._predicates_by_name.get(name.upper())

    def get_class(self, predicate: str, name: str) -> Optional[ConditionClass]:
        """Returns the class a predicate accepts under the given (case-insensitive) name, or None."""
        return self._classes_by_name.get((predicate.upper(), name.upper()))

    def classifier_type(self, name: str) -> Optional[dict]:
        """The classifier type of that name in classifiers.yaml, or None."""
        return next((t for t in self._classifiers["types"] if t["name"] == name), None)

    def classifier_type_names(self) -> list:
        return [t["name"] for t in self._classifiers["types"]]

    def classification_filter(self, field: str) -> Optional[dict]:
        """The classifications entry of classifiers.yaml for a Phileas filter field, or None."""
        return next((f for f in self._classifiers["classifications"] if f["filter"] == field), None)

    def classification_entry(self) -> dict:
        """The required and optional keys and the modes of a classifications entry."""
        return self._classifiers["entry"]

    def strategies(self) -> list:
        """Every strategy in the catalog."""
        return list(self._strategies_by_name.values())

    def strategy_enums(self) -> set:
        """Every Phileas strategy enum in the catalog."""
        return {s.phileas_enum for s in self._strategies_by_name.values()}

    def date_only_strategy_enums(self) -> set:
        """The Phileas strategy enums classified date-only (dateFilterStrategy)."""
        return {s.phileas_enum for s in self._strategies_by_name.values() if s.date_only}

    def zip_code_only_strategy_enums(self) -> set:
        """The Phileas strategy enums classified ZIP code-only (zipCodeFilterStrategy)."""
        return {s.phileas_enum for s in self._strategies_by_name.values() if s.zip_code_only}

    def entity_name_for_field(self, field: str) -> Optional[str]:
        """The PhiSQL entity name for a Phileas identifier field, or None."""
        for entity in self._entities_by_name.values():
            if entity.phileas_field == field:
                return entity.name
        return None
