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
Compiles a parsed PhiSQL document into a Phileas JSON policy.

The compiler is driven by :class:`~phisql.catalog.Catalog`, which loads the
``spec/v1.0/catalog/*.yaml`` files. Translation rules are defined by those
files; this module implements the traversal, a direct port of the Java
reference ``Compiler``.

**Scope.** This compiler targets the redaction subset of PhiSQL (REDACT,
DEIDENTIFY, IGNORE, DEFINE IDENTIFIER, DEFINE DICTIONARY, DEFINE SECTION,
DETECT PHEYE, and the CONFIGURE forms) and emits Phileas JSON. Discovery
statements (FIND PII, DISCOVER ENTITIES, SCAN, SELECT FROM findings) parse
successfully but are not compiled; they target a separate discovery-query JSON
schema. Each one is skipped with a compile warning that names it and its line,
and a script with nothing but discovery statements (and an optional POLICY
declaration) is a compile error, since it has no redaction policy to produce.
"""

from __future__ import annotations

import copy
import dataclasses
import json
import re
from pathlib import Path
from typing import List, Optional

from . import ast
from .catalog import Catalog
from .errors import CompileException
from .phisql import parse
from .policy_schema import PolicySchema

# Allowed values for the dictionary FUZZY SENSITIVITY clause.
# The fields that DEFINE IDENTIFIER sets, which OPTIONS cannot (RFC #92).
_IDENTIFIER_DEFINITION_FIELDS = ("classification", "pattern", "groupNumber", "caseSensitive")

_SENSITIVITY_LEVELS = frozenset({"auto", "off", "low", "medium", "high"})

# CONFIGURE config-block keyword -> Phileas `config` sub-object name.
_CONFIG_BLOCKS = {
    "SPLITTING": "splitting",
    "PDF": "pdf",
    "POSTFILTERS": "postFilters",
    "ANALYSIS": "analysis",
}

# config.splitting.method values in the schema enum. "character" is an alias for
# "characters" that the Phileas runtimes accept.
_SPLIT_METHODS = ("newline", "width", "characters", "character")


class CompileResult:
    """Result of compiling a PhiSQL document.

    ``policy_name`` is the name from the ``POLICY`` declaration (or the
    filename basename), which callers should use as the output filename
    (``<name>.json``). ``description`` is the ``DESCRIPTION '...'`` text, which
    the spec places in a sibling ``<name>.md`` file. ``policy_json`` is the
    compiled Phileas JSON policy as a Python ``dict``. ``warnings`` lists
    problems that do not stop compilation, such as a ``WHERE`` clause that not
    every Phileas runtime can evaluate yet.
    """

    def __init__(self, policy_name, description, policy_json, warnings=None):
        self._policy_name = policy_name
        self._description = description
        self._policy_json = policy_json
        self._warnings = list(warnings or [])

    def policy_name(self) -> Optional[str]:
        return self._policy_name

    def description(self) -> Optional[str]:
        return self._description

    def policy_json(self) -> dict:
        return self._policy_json

    def warnings(self) -> List[str]:
        """Returns the compile warnings, in the order found; empty when there are none."""
        return list(self._warnings)

    def to_json_string(self) -> str:
        """Returns the policy JSON as a pretty-printed string."""
        return json.dumps(self._policy_json, indent=2, ensure_ascii=False)


# The schema definition of the strategies on a filter: the definition for the
# filter's identifiers key here, or the base definition for every other filter.
_BASE_STRATEGY_DEF = "baseFilterStrategy"
_FIELD_STRATEGY_DEFS = {"date": "dateFilterStrategy", "zipCode": "zipCodeFilterStrategy"}


class Compiler:
    def __init__(self, catalog: Optional[Catalog] = None):
        self._catalog = catalog if catalog is not None else Catalog.load_default()
        # Properties of each strategy definition in the bundled schema, for checking
        # the names and values of a strategy's arguments.
        schema_defs = PolicySchema.get_schema_dict().get("$defs", {})
        self._strategy_properties = {
            name: schema_defs.get(name, {}).get("properties", {})
            for name in (_BASE_STRATEGY_DEF, *_FIELD_STRATEGY_DEFS.values())
        }
        self._shift_key_properties = schema_defs.get("dateShiftKey", {}).get("properties", {})
        # Strategy enums the bundled schema allows for each filter with its own definition.
        self._field_strategy_enums = {
            field: frozenset(schema_defs.get(name, {}).get("properties", {}).get("strategy", {}).get("enum", []))
            for field, name in _FIELD_STRATEGY_DEFS.items()
        }
        self._generator_types = (schema_defs.get("generator", {}).get("properties", {})
                                 .get("type", {}).get("enum", []))

    # --- Public entry points -------------------------------------------------

    def compile(self, source: str, expected_name: Optional[str] = None) -> CompileResult:
        """Compiles PhiSQL from a string.

        The policy name comes from the ``POLICY`` declaration if present, or
        from ``expected_name`` when supplied; if both are present they must
        match after hyphen/underscore normalization.
        """
        return self.compile_document(parse(source), expected_name)

    def compile_file(self, file) -> CompileResult:
        """Compiles PhiSQL from a file.

        The policy name is the file's basename (with the extension stripped).
        A ``POLICY`` declaration, if present, must match the basename after
        normalization (hyphens and underscores are equivalent).
        """
        path = Path(file)
        source = path.read_text(encoding="utf-8")
        return self.compile_document(parse(source), _basename_without_extension(path))

    def compile_document(self, document: ast.Document,
                         expected_name: Optional[str] = None) -> CompileResult:
        policy_json = {}
        identifiers = {}
        policy_json["identifiers"] = identifiers

        declared_name = None
        description = None
        skipped_discovery = []

        for stmt in document.statements:
            if isinstance(stmt, ast.DiscoveryStmt):
                skipped_discovery.append(_describe_discovery(stmt))
            elif isinstance(stmt, ast.PolicyDecl):
                declared_name = stmt.policy_name
                if stmt.description_raw is not None:
                    description = _unquote_string(stmt.description_raw)
            elif isinstance(stmt, ast.RedactStmt):
                self._compile_redact(stmt, identifiers)
            elif isinstance(stmt, ast.DeidentifyStmt):
                self._compile_deidentify(stmt, identifiers)
            elif isinstance(stmt, ast.IgnoreStmt):
                self._compile_ignore(stmt, identifiers, policy_json)
            elif isinstance(stmt, ast.DefineIdentifierStmt):
                self._compile_define_identifier(stmt, identifiers)
            elif isinstance(stmt, ast.DefineDictionaryStmt):
                self._compile_define_dictionary(stmt, identifiers)
            elif isinstance(stmt, ast.DefineSectionStmt):
                self._compile_define_section(stmt, identifiers)
            elif isinstance(stmt, ast.DefineGeneratorStmt):
                self._compile_define_generator(stmt, policy_json)
            elif isinstance(stmt, ast.DefineClassifierStmt):
                self._compile_define_classifier(stmt, policy_json)
            elif isinstance(stmt, ast.DetectStmt):
                self._compile_detect(stmt, identifiers)
            elif isinstance(stmt, ast.ConfigureStmt):
                self._compile_configure(stmt, policy_json)

        if skipped_discovery and all(isinstance(s, (ast.PolicyDecl, ast.DiscoveryStmt))
                                     for s in document.statements):
            raise CompileException(
                "The script has only discovery statements ("
                + ", ".join(skipped_discovery) + "), and discovery statements are not "
                "compiled to a redaction policy yet.")

        policy_name = _resolve_policy_name(expected_name, declared_name)
        date_only = self._catalog.date_only_strategy_enums()
        zip_code_only = self._catalog.zip_code_only_strategy_enums()
        self._enforce_entity_only_strategies(policy_json, date_only, "DATE", "date", "date-only")
        self._enforce_entity_only_strategies(policy_json, zip_code_only, "ZIP_CODE", "zipCode", "ZIP code-only")
        self._enforce_field_strategies(policy_json)
        self._check_strategy_arguments(document)
        # Strategy enum -> kind, for the strategies a whole-column rule cannot use.
        restricted = {**{e: "date-only" for e in date_only}, **{e: "ZIP code-only" for e in zip_code_only}}
        _validate_tabular(policy_json, self._catalog.strategy_enums() - set(restricted), restricted,
                          self._strategy_properties[_BASE_STRATEGY_DEF])
        _validate_shift_keys(policy_json, self._shift_key_properties)
        _validate_hmac_fields(policy_json)
        self._validate_classifications(policy_json)

        # DESCRIPTION travels in the policy itself, so it survives export and sharing.
        # It stays on CompileResult as well for callers that write it elsewhere.
        if description is not None:
            policy_json["metadata"] = {"description": description}

        warnings = [f"{skipped} was skipped: {DISCOVERY_WARNING}" for skipped in skipped_discovery]
        warnings.extend(_condition_warnings(document))
        if _has_shift_without_offset(policy_json):
            warnings.append(SHIFT_WITHOUT_OFFSET_WARNING)
        if "classifiers" in policy_json:
            warnings.append(CLASSIFIER_WARNING)
        if policy_json.get("config", {}).get("ocr", {}).get("textSource") == "ocr":
            warnings.append(OCR_TEXT_WARNING)
        if any("cueWords" in entry for entry in policy_json["identifiers"].get("identifiers", [])):
            warnings.append(IDENTIFIER_CUE_WORDS_WARNING)
        if _has_dictionary_terms(policy_json):
            warnings.append(DICTIONARY_TERMS_WARNING)
        warnings.extend(_shift_key_warnings(policy_json))
        return CompileResult(policy_name, description, policy_json, warnings)

    def _enforce_entity_only_strategies(self, policy_json: dict, restricted: set, entity: str,
                                        default_field: str, kind: str) -> None:
        """Date-only strategies (SHIFT, TRUNCATE_TO_YEAR, RELATIVE) may target only
        the DATE entity, and ZIP code-only strategies (ZERO_LEADING, SAFE_HARBOR) only
        the ZIP_CODE entity. The catalog marks them ``dateFilterStrategy`` and
        ``zipCodeFilterStrategy``; reject them on any other target (another entity, a
        custom identifier, a dictionary, a section, or PhEye), which the Phileas
        runtime would not apply meaningfully."""
        if not restricted:
            return
        allowed_entity = self._catalog.get_entity(entity)
        allowed_field = allowed_entity.phileas_field if allowed_entity else default_field
        for key, value in (policy_json.get("identifiers") or {}).items():
            if key == allowed_field:
                continue
            filters = value if isinstance(value, list) else [value]
            for filt in filters:
                if not isinstance(filt, dict):
                    continue
                for fkey, fval in filt.items():
                    if not (fkey.endswith("FilterStrategies") and isinstance(fval, list)):
                        continue
                    for strat in fval:
                        enum = strat.get("strategy") if isinstance(strat, dict) else None
                        if isinstance(enum, str) and enum in restricted:
                            target = self._catalog.entity_name_for_field(key) or key
                            raise CompileException(
                                f"{enum} is a {kind} strategy and cannot be applied to {target}"
                            )

    def _enforce_field_strategies(self, policy_json: dict) -> None:
        """Rejects a catalogued strategy that the schema does not allow for a filter with
        its own strategy definition, such as ABBREVIATE on DATE (#139)."""
        for field, allowed in self._field_strategy_enums.items():
            filt = (policy_json.get("identifiers") or {}).get(field) or {}
            for key, strategies in filt.items():
                if not (key.endswith("FilterStrategies") and isinstance(strategies, list)):
                    continue
                for strategy in strategies:
                    enum = strategy.get("strategy") if isinstance(strategy, dict) else None
                    if isinstance(enum, str) and enum in self._catalog.strategy_enums() - allowed:
                        target = self._catalog.entity_name_for_field(field) or field
                        raise CompileException(f"{enum} cannot be applied to {target}")

    # --- CONFIGURE -----------------------------------------------------------

    def _compile_configure(self, ctx: ast.ConfigureStmt, policy_json: dict):
        if ctx.crypto_key_env_raw is not None:
            policy_json["crypto"] = {"key": "env:" + _unquote_string(ctx.crypto_key_env_raw)}
        elif ctx.fpe_key_env_raw is not None:
            policy_json["fpe"] = {
                "key": "env:" + _unquote_string(ctx.fpe_key_env_raw),
                "tweak": "env:" + _unquote_string(ctx.fpe_tweak_env_raw),
            }
        elif ctx.hmac_key_env_raw is not None:
            policy_json["hmac"] = {"key": "env:" + _unquote_string(ctx.hmac_key_env_raw)}
        elif ctx.config_block is not None:
            block = _CONFIG_BLOCKS[ctx.config_block]
            config = _get_or_create_object(policy_json, "config")
            settings = _get_or_create_object(config, block)
            self._apply_settings(settings, ctx.settings)
            if block == "splitting" and "method" in settings:
                method = settings["method"]
                if not isinstance(method, str) or method not in _SPLIT_METHODS:
                    raise CompileException(
                        f"splitting method must be one of {', '.join(_SPLIT_METHODS)}: {json.dumps(method)}"
                    )
        elif ctx.block_name is not None:
            # A block named by one or two identifiers, so the names are not reserved keywords.
            written = ctx.block_name if ctx.sub_name is None else f"{ctx.block_name} {ctx.sub_name}"
            name = written.upper()
            if name == "REVIEW":
                review = _get_or_create_object(_get_or_create_object(policy_json, "config"), "review")
                self._apply_settings(review, ctx.settings)
                rate = review.get("samplingRate")
                if rate is not None and (isinstance(rate, bool) or not isinstance(rate, (int, float))
                                         or not 0 <= rate <= 1):
                    raise CompileException(
                        f"samplingRate must be a number from 0.0 to 1.0: {json.dumps(rate)}"
                    )
                if "leftoverCheck" in review:
                    _validate_leftover_check(review["leftoverCheck"])
            elif name == "EMAIL":
                email = _get_or_create_object(_get_or_create_object(policy_json, "config"), "email")
                self._apply_settings(email, ctx.settings)
                _validate_email(email)
            elif name in ("WORD", "EXCEL"):
                block = name.lower()
                settings = _get_or_create_object(_get_or_create_object(policy_json, "config"), block)
                self._apply_settings(settings, ctx.settings)
                _validate_document_settings(block, settings,
                                            _WORD_SETTINGS if name == "WORD" else _EXCEL_SETTINGS)
            elif name == "CSV":
                csv = _get_or_create_object(_get_or_create_object(policy_json, "config"), "csv")
                self._apply_settings(csv, ctx.settings)
                _validate_csv(csv)
            elif name == "OCR":
                ocr = _get_or_create_object(_get_or_create_object(policy_json, "config"), "ocr")
                self._apply_settings(ocr, ctx.settings)
                _validate_document_settings("ocr", ocr, _OCR_SETTINGS)
            elif name == "TABULAR SHEET":
                # Each statement adds a sheet entry. Its rules are checked by
                # _validate_tabular once every statement is compiled, since a
                # column's filters may name identifiers defined later in the script.
                sheets = _get_or_create_array(_get_or_create_object(policy_json, "tabular"), "sheets")
                sheet = {}
                sheets.append(sheet)
                self._apply_settings(sheet, ctx.settings)
            else:
                raise CompileException(f"Unknown config block: {written}")
        else:
            # GRAPHICAL BOX ( ... ): append a fixed bounding box.
            graphical = _get_or_create_object(policy_json, "graphical")
            boxes = _get_or_create_array(graphical, "boundingBoxes")
            box = {}
            boxes.append(box)
            self._apply_settings(box, ctx.settings)

    # --- OPTIONS / settings --------------------------------------------------

    def _apply_options(self, target: dict, options):
        """Applies an OPTIONS setting list to ``target``; no-op when None."""
        if options is not None:
            self._apply_settings(target, options)

    def _apply_settings(self, target: dict, settings):
        for s in settings:
            _set_or_merge(target, _setting_key_text(s.key), self._build_value(s.value))

    def _build_value(self, value: ast.SettingValue):
        """Builds the JSON value for a setting: scalar, nested object, or array."""
        if value.object_settings is not None:
            obj = {}
            self._apply_settings(obj, value.object_settings)
            return obj
        if value.array_elements is not None:
            return [self._build_value(el) for el in value.array_elements]
        literal = value.literal
        if literal.kind == "BOOLEAN":
            return literal.text.lower() == "true"
        if literal.kind == "NUMERIC":
            text = literal.text
            return float(text) if "." in text else _whole_number("Setting value", text)
        if literal.kind == "STRING":
            return _unquote_string(literal.text)
        # Bare identifier: treated as a string value.
        return literal.text

    # --- REDACT --------------------------------------------------------------

    def _compile_redact(self, ctx: ast.RedactStmt, identifiers: dict):
        """Compiles a REDACT statement. Without WITH, each entity's filter is created
        with no strategies, which every runtime redacts with the default format, and
        strategies from other statements are left as they are (RFC #106)."""
        strategy_json = None
        if ctx.strategy is not None:
            strategy_json = self._build_strategy_object(ctx.strategy)
            if ctx.predicate is not None:
                strategy_json["condition"] = self._compile_predicate(ctx.predicate, [_entity_label(e) for e in ctx.entities])
        elif ctx.predicate is not None:
            raise CompileException("REDACT without WITH cannot have a WHERE clause: a condition belongs to a strategy, so write WITH REDACT WHERE ... or name another strategy")
        for entity in ctx.entities:
            if strategy_json is not None:
                self._append_strategy(identifiers, entity, copy.deepcopy(strategy_json))
            filter_node = self._resolve_filter_node(identifiers, entity)
            if ctx.options is not None:
                if isinstance(entity, ast.CustomIdentifier):
                    _reject_identifier_definition_options(ctx.options)
                self._apply_options(filter_node, ctx.options)

    # --- DEIDENTIFY ----------------------------------------------------------

    def _compile_deidentify(self, ctx: ast.DeidentifyStmt, identifiers: dict):
        for assignment in ctx.assignments:
            strategy_json = self._build_strategy_object(assignment.strategy)
            self._append_strategy(identifiers, assignment.entity, strategy_json)
            if assignment.options is not None:
                if isinstance(assignment.entity, ast.CustomIdentifier):
                    _reject_identifier_definition_options(assignment.options)
                self._apply_options(
                    self._resolve_filter_node(identifiers, assignment.entity),
                    assignment.options)

    # --- IGNORE --------------------------------------------------------------

    def _compile_ignore(self, ctx: ast.IgnoreStmt, identifiers: dict, policy_json: dict):
        is_terms = ctx.kind == "TERMS"
        scoped = ctx.entities is not None

        if scoped and ctx.options is not None:
            raise CompileException(
                "OPTIONS is not supported on a scoped IGNORE ... FOR; set per-filter "
                "options on the entity's REDACT/DEIDENTIFY statement instead.")

        if is_terms:
            terms = [_unquote_string(t) for t in ctx.terms]
            if scoped:
                for entity in ctx.entities:
                    entity_node = self._get_or_create_entity_node(identifiers, entity)
                    ignored = _get_or_create_array(entity_node, "ignored")
                    ignored.extend(terms)
            else:
                # Scope-less IGNORE TERMS compiles to the top-level `ignored`
                # array of named term-list objects.
                top_level = _get_or_create_array(policy_json, "ignored")
                terms_object = {}
                top_level.append(terms_object)
                terms_object["terms"] = list(terms)
                self._apply_options(terms_object, ctx.options)
            return

        # PATTERN
        pattern = _unquote_string(ctx.pattern_raw)
        if scoped:
            for entity in ctx.entities:
                entity_node = self._get_or_create_entity_node(identifiers, entity)
                ignored_patterns = _get_or_create_array(entity_node, "ignoredPatterns")
                ignored_patterns.append({"pattern": pattern})
        else:
            top_level = _get_or_create_array(policy_json, "ignoredPatterns")
            pattern_object = {"pattern": pattern}
            top_level.append(pattern_object)
            self._apply_options(pattern_object, ctx.options)

    # --- DEFINE IDENTIFIER ---------------------------------------------------

    def _compile_define_identifier(self, ctx: ast.DefineIdentifierStmt, identifiers: dict):
        classification = _unquote_string(ctx.classification_raw)
        pattern = _unquote_string(ctx.pattern_raw)
        _reject_identifier_definition_options(ctx.options)
        group = _group_number(ctx)

        strategy_json = self._build_strategy_object(ctx.strategy)
        if ctx.predicate is not None:
            strategy_json["condition"] = self._compile_predicate(ctx.predicate, ["custom identifiers"])

        identifier_list = _get_or_create_array(identifiers, "identifiers")
        entry = _find_by_classification(identifier_list, classification)
        if entry is None:
            entry = {"classification": classification}
            identifier_list.append(entry)
        elif "pattern" in entry:
            _check_same_identifier_definition(entry, classification, pattern, group, ctx)
        entry["pattern"] = pattern
        if ctx.group_number is not None:
            entry["groupNumber"] = group
        if ctx.sensitivity is not None:
            entry["caseSensitive"] = ctx.sensitivity == "SENSITIVE"

        strategies = _get_or_create_array(entry, "identifierFilterStrategies")
        strategies.append(strategy_json)
        self._apply_options(entry, ctx.options)
        _validate_identifier_cue_words(classification, entry.get("cueWords"))

    # --- DEFINE DICTIONARY ---------------------------------------------------

    def _compile_define_dictionary(self, ctx: ast.DefineDictionaryStmt, identifiers: dict):
        dictionaries = _get_or_create_array(identifiers, "dictionaries")
        entry = {"classification": _unquote_string(ctx.classification_raw)}
        dictionaries.append(entry)

        entry["terms"] = [_unquote_string(t) for t in ctx.terms]

        if ctx.fuzzy:
            entry["fuzzy"] = True
            if ctx.sensitivity is not None:
                level = ctx.sensitivity.lower()
                if level not in _SENSITIVITY_LEVELS:
                    raise CompileException(
                        "SENSITIVITY must be one of "
                        f"{sorted(_SENSITIVITY_LEVELS)}; got '{level}'")
                entry["sensitivity"] = level
        if ctx.capitalized:
            entry["capitalized"] = True

        entry["customFilterStrategies"] = [self._build_strategy_object(ctx.strategy)]
        self._apply_options(entry, ctx.options)

    # --- DEFINE SECTION ------------------------------------------------------

    def _compile_define_section(self, ctx: ast.DefineSectionStmt, identifiers: dict):
        sections = _get_or_create_array(identifiers, "sections")
        entry = {
            "startPattern": _unquote_string(ctx.start_raw),
            "endPattern": _unquote_string(ctx.end_raw),
            "sectionFilterStrategies": [self._build_strategy_object(ctx.strategy)],
        }
        sections.append(entry)
        self._apply_options(entry, ctx.options)

    # --- DEFINE CLASSIFIER (RFC #56) ----------------------------------------

    def _compile_define_classifier(self, ctx: ast.DefineClassifierStmt, policy_json: dict):
        """Compiles DEFINE CLASSIFIER into the top-level classifiers, checking its type
        and options against spec/v1.0/catalog/classifiers.yaml. CLASSIFIER is matched
        as an identifier, so any other word in its place is rejected here."""
        if ctx.keyword.upper() != "CLASSIFIER":
            raise CompileException(f"Unknown DEFINE statement '{ctx.keyword}': DEFINE takes CLASSIFIER, "
                                   "DICTIONARY, GENERATOR, IDENTIFIER, or SECTION")
        classifiers = _get_or_create_object(policy_json, "classifiers")
        name = _unquote_string(ctx.name_raw)
        if name in classifiers:
            raise CompileException(f"Duplicate classifier name: '{name}'")
        type_name = _unquote_string(ctx.type_raw)
        spec = self._catalog.classifier_type(type_name)
        if spec is None:
            raise CompileException(f"Unknown classifier type '{type_name}' for classifier '{name}'; "
                                   f"the types are: {', '.join(self._catalog.classifier_type_names())}")
        classifier = {"type": type_name}
        self._apply_options(classifier, ctx.options)
        classifiers[name] = classifier
        # A quoted 'type' in OPTIONS would replace the TYPE clause's value.
        if classifier.get("type") != type_name:
            raise CompileException(f"Unsupported classifier option 'type' on classifier '{name}'")

        options = {o["name"]: o for o in spec["options"]}
        for key, value in classifier.items():
            if key == "type":
                continue
            option = options.get(key)
            if option is None:
                raise CompileException(f"Unsupported classifier option '{key}' on classifier '{name}'")
            if option["type"] == "integer":
                minimum = option.get("minimum")
                if not _is_whole_number(value, minimum if minimum is not None else -(2 ** 31)):
                    raise CompileException(f"Invalid classifier option '{key}' on classifier '{name}': "
                                           f"must be a whole number of at least {minimum}")
            elif not (isinstance(value, str) and value.strip()):
                raise CompileException(f"Invalid classifier option '{key}' on classifier '{name}': "
                                       "must be a non-empty string")
            elif option.get("pattern") and not re.fullmatch(option["pattern"], value):
                raise CompileException(f"Invalid classifier option '{key}' on classifier '{name}': "
                                       f"must be {option['must']}")
        for option in spec["options"]:
            if option.get("required") and option["name"] not in classifier:
                raise CompileException(f"Missing classifier option '{option['name']}' on classifier '{name}'")

    def _validate_classifications(self, policy_json: dict) -> None:
        """Checks every filter's classifications against spec/v1.0/catalog/classifiers.yaml,
        after all statements, so a classifier may be defined after the filter that names it."""
        declared = policy_json.get("classifiers") or {}
        for field, value in (policy_json.get("identifiers") or {}).items():
            for filt in value if isinstance(value, list) else [value]:
                if isinstance(filt, dict) and "classifications" in filt:
                    self._validate_classification(field, filt["classifications"], declared)

    def _validate_classification(self, field: str, classifications, declared: dict) -> None:
        spec = self._catalog.classification_filter(field)
        if spec is None:
            raise CompileException(f"Filter '{field}' does not support classifications")
        invalid = f"Invalid classifications on '{field}': "
        entry_spec = self._catalog.classification_entry()
        if not (isinstance(classifications, list) and len(classifications) == 1
                and isinstance(classifications[0], dict)):
            raise CompileException(invalid + "must be a list of one entry, written classifications = [( ... )]")
        entry = classifications[0]
        for key in entry:
            if key not in entry_spec["required"] and key not in entry_spec["optional"]:
                raise CompileException(invalid + f"unsupported key '{key}'")
        for key in entry_spec["required"]:
            if key not in entry:
                raise CompileException(invalid + f"missing '{key}'")
        for key in ("classifier", "question"):
            if not (isinstance(entry[key], str) and entry[key].strip()):
                raise CompileException(invalid + f"'{key}' must be a non-empty string")
        if "mode" in entry and not isinstance(entry["mode"], str):
            raise CompileException(invalid + f"'mode' must be one of: {', '.join(entry_spec['modes'])}")
        if "mode" in entry and entry["mode"] not in entry_spec["modes"]:
            raise CompileException(invalid + f"unknown mode '{entry['mode']}'; "
                                   f"the modes are: {', '.join(entry_spec['modes'])}")

        unknown = spec["unknown"]
        classes = list(spec["classes"]) + [unknown]
        answers = entry["answers"]
        if not isinstance(answers, dict):
            raise CompileException(invalid + "'answers' must be a setting list")
        # The model's choice is the answer's text, so two classes with the same text could not be told apart.
        class_of_text = {}
        for cls, text in answers.items():
            if cls not in classes:
                raise CompileException(invalid + f"answers has a class '{cls}' that {field} does not have; "
                                       f"its classes are: {', '.join(classes)}")
            if not (isinstance(text, str) and text.strip()):
                raise CompileException(invalid + f"the answer for '{cls}' must be a non-empty string")
            if text in class_of_text:
                raise CompileException(invalid + f"the answers for '{class_of_text[text]}' and '{cls}' are the same, "
                                       "so the model's choice would not say which class it means")
            class_of_text[text] = cls
        if unknown not in answers:
            raise CompileException(invalid + f"answers must include '{unknown}'")
        if len(answers) < 2:
            raise CompileException(invalid + f"answers needs a class other than '{unknown}'")

        if "thresholds" in entry:
            thresholds = entry["thresholds"]
            if not isinstance(thresholds, dict):
                raise CompileException(invalid + "'thresholds' must be a setting list")
            for cls, value in thresholds.items():
                if cls == unknown:
                    raise CompileException(invalid + f"'{cls}' takes no threshold")
                if cls not in answers:
                    raise CompileException(invalid + f"the threshold for '{cls}' has no answer")
                if isinstance(value, bool) or not isinstance(value, (int, float)) or not 0 <= value <= 1:
                    raise CompileException(invalid + f"the threshold for '{cls}' must be a number from 0 to 1")

        if entry["classifier"] not in declared:
            raise CompileException(f"Undeclared classifier '{entry['classifier']}' in the classifications "
                                   f"of '{field}'")

    # --- DEFINE GENERATOR ----------------------------------------------------

    def _compile_define_generator(self, ctx: ast.DefineGeneratorStmt, policy_json: dict):
        name = _unquote_string(ctx.name_raw)
        generators = _get_or_create_object(policy_json, "generators")
        if name in generators:
            raise CompileException("Duplicate generator name: '" + name + "'")
        if any(_setting_key_text(s.key) == "type" for s in ctx.options or []):
            raise CompileException("OPTIONS cannot set 'type' on a generator. Set it with TYPE.")
        generator_type = _unquote_string(ctx.type_raw)
        if generator_type not in self._generator_types:
            raise CompileException(f"Generator type must be one of {', '.join(self._generator_types)}; "
                                   f"got '{generator_type}'")
        generator = {"type": generator_type}
        self._apply_options(generator, ctx.options)
        generators[name] = generator

    # --- DETECT PHEYE --------------------------------------------------------

    def _compile_detect(self, ctx: ast.DetectStmt, identifiers: dict):
        strategy_json = self._build_strategy_object(ctx.strategy)
        if ctx.predicate is not None:
            strategy_json["condition"] = self._compile_predicate(ctx.predicate, ["DETECT PHEYE"])

        pheyes = _get_or_create_array(identifiers, "pheyes")
        pheye = {"phEyeFilterStrategies": [strategy_json]}
        pheyes.append(pheye)

        has_labels = ctx.labels is not None
        has_endpoint = ctx.endpoint_raw is not None
        has_model = ctx.model_raw is not None
        if has_labels or has_endpoint or has_model:
            config = {}
            pheye["phEyeConfiguration"] = config
            if has_endpoint:
                config["endpoint"] = _unquote_string(ctx.endpoint_raw)
            if has_labels:
                config["labels"] = [_unquote_string(t) for t in ctx.labels]
            if has_model:
                config["modelPath"] = _unquote_string(ctx.model_raw)
        self._apply_options(pheye, ctx.options)

    # --- Strategy translation ------------------------------------------------

    def _build_strategy_object(self, ctx: ast.StrategyExpr) -> dict:
        strategy = self._catalog.get_strategy(ctx.name)
        if strategy is None:
            raise CompileException("Unknown strategy: " + ctx.name)

        out = {"strategy": strategy.phileas_enum}
        scope_given = False

        for arg in ctx.args:
            cat_arg = strategy.find_arg(arg.arg_name)
            if cat_arg is not None and arg.value.literal is not None:
                # Catalogued argument with a scalar value: validate and map it
                # (handles aliases like days -> shiftDays and enum checks).
                self._place_arg_value(out, cat_arg, arg.value.literal)
                scope_given |= cat_arg.name == "scope"
            elif arg.arg_name == "strategy":
                # A schema property, but the strategy is already named (#134).
                at_line = f" at line {arg.line}" if arg.line is not None else ""
                raise CompileException(f"{strategy.name} argument 'strategy'{at_line} is not allowed: "
                                       f"the strategy is already {strategy.name}")
            else:
                # Any other strategy property passes through by its schema name.
                _set_or_merge(out, arg.arg_name, self._build_value(arg.value))

        # STATIC_REPLACE has nothing to substitute without a value; the catalog
        # marks the argument required (strategies.yaml). Reject the omission
        # rather than emitting a malformed strategy.
        if strategy.phileas_enum == "STATIC_REPLACE" and "staticReplacement" not in out:
            raise CompileException("STATIC_REPLACE requires argument 'value'")
        # A fixed or keyed shift is the same in every scope, so SHIFT's scope
        # only means something with random=TRUE. The passthrough spelling
        # (replacementScope=) is left alone.
        if strategy.phileas_enum == "SHIFT" and scope_given and out.get("shiftRandom") is not True:
            raise CompileException("SHIFT argument 'scope' needs random=TRUE")
        return out

    def _check_strategy_arguments(self, document: ast.Document) -> None:
        """Rejects a strategy argument that sets a property the strategy definition
        of the filter being redacted does not have (RFC #131), or sets one to a value
        the definition does not allow (RFC #142), in source order."""
        for stmt in document.statements:
            if isinstance(stmt, ast.RedactStmt):
                for entity in stmt.entities if stmt.strategy is not None else ():
                    self._check_arguments(stmt.strategy, self._strategy_def(entity))
            elif isinstance(stmt, ast.DeidentifyStmt):
                for assignment in stmt.assignments:
                    self._check_arguments(assignment.strategy, self._strategy_def(assignment.entity))
            else:
                for expr in _strategy_exprs(stmt):
                    self._check_arguments(expr, _BASE_STRATEGY_DEF)

    def _strategy_def(self, entity) -> str:
        """The schema definition of the strategies on an entity's filter."""
        if isinstance(entity, ast.SimpleEntityType):
            field = self._catalog.get_entity(entity.name).phileas_field
            return _FIELD_STRATEGY_DEFS.get(field, _BASE_STRATEGY_DEF)
        return _BASE_STRATEGY_DEF

    def _check_arguments(self, expr: ast.StrategyExpr, definition: str) -> None:
        strategy = self._catalog.get_strategy(expr.name)
        for arg in expr.args:
            cat_arg = strategy.find_arg(arg.arg_name)
            # A catalogued argument with a single value is mapped to its field
            # (_place_arg_value); anything else passes through under its own name.
            mapped = cat_arg is not None and arg.value.literal is not None
            name = cat_arg.phileas_field.split(".")[0] if mapped else arg.arg_name
            if name not in self._strategy_properties[definition]:
                at_line = f" at line {arg.line}" if arg.line is not None else ""
                raise CompileException(
                    f"{strategy.name} argument '{arg.arg_name}'{at_line} is not a property of "
                    f"{definition} in the redaction policy schema")
            if mapped:
                placed = {}
                self._place_arg_value(placed, cat_arg, arg.value.literal)
                value = placed[name]
            else:
                value = self._build_value(arg.value)
            expected = _expected_value(name, value, self._strategy_properties[definition][name])
            if expected is not None:
                at_line = f" at line {arg.line}" if arg.line is not None else ""
                raise CompileException(f"{strategy.name} argument '{arg.arg_name}'{at_line} must be {expected}")

    def _place_arg_value(self, strategy_obj: dict, arg, literal: ast.Literal):
        text = literal.text
        arg_type = arg.type or "string"

        # A dotted field (shiftKey.key) sets a property of an object property.
        *parents, field = arg.phileas_field.split(".")
        target = strategy_obj
        for parent in parents:
            target = _get_or_create_object(target, parent)

        if arg_type == "string":
            target[field] = _parse_string_literal(text)
        elif arg_type == "integer":
            target[field] = _whole_number(f"Argument '{arg.name}'", text)
        elif arg_type == "boolean":
            target[field] = text.lower() == "true"
        elif arg_type in ("enum", "entity"):
            value = _strip_quotes_if_present(text)
            # Only ASCII is folded: Unicode upper-casing can turn other letters into ASCII ones.
            value = value.upper() if value.isascii() else value
            if value not in arg.enum_values:
                raise CompileException(
                    f"Argument '{arg.name}' must be one of "
                    f"{list(arg.enum_values)}; got '{value}'")
            # An entity argument is written as the entity type's Phileas key.
            target[field] = self._catalog.get_entity(value).phileas_field if arg_type == "entity" else value
        else:
            raise CompileException("Unsupported argument type: " + arg_type)

    # --- Entity placement ----------------------------------------------------

    def _append_strategy(self, identifiers: dict, entity, strategy_obj: dict):
        if isinstance(entity, ast.SimpleEntityType):
            entity_type = self._catalog.get_entity(entity.name)
            if entity_type is None:
                raise CompileException("Unknown entity type: " + entity.name)
            entity_node = _get_or_create_object(identifiers, entity_type.phileas_field)
            strategies = _get_or_create_array(entity_node,
                                              entity_type.phileas_strategies_field)
            strategies.append(strategy_obj)
            return
        if isinstance(entity, ast.CustomIdentifier):
            classification = _unquote_string(entity.classification_raw)
            identifier_list = _get_or_create_array(identifiers, "identifiers")
            entry = _find_by_classification(identifier_list, classification)
            if entry is None:
                entry = {"classification": classification}
                identifier_list.append(entry)
            strategies = _get_or_create_array(entry, "identifierFilterStrategies")
            strategies.append(strategy_obj)
            return
        raise CompileException("Unsupported entity type form")

    def _resolve_filter_node(self, identifiers: dict, entity) -> dict:
        if isinstance(entity, ast.SimpleEntityType):
            entity_type = self._catalog.get_entity(entity.name)
            if entity_type is None:
                raise CompileException("Unknown entity type: " + entity.name)
            return _get_or_create_object(identifiers, entity_type.phileas_field)
        if isinstance(entity, ast.CustomIdentifier):
            classification = _unquote_string(entity.classification_raw)
            identifier_list = _get_or_create_array(identifiers, "identifiers")
            entry = _find_by_classification(identifier_list, classification)
            if entry is None:
                entry = {"classification": classification}
                identifier_list.append(entry)
            return entry
        raise CompileException("Unsupported entity type form")

    def _get_or_create_entity_node(self, identifiers: dict, entity) -> dict:
        if isinstance(entity, ast.SimpleEntityType):
            entity_type = self._catalog.get_entity(entity.name)
            if entity_type is None:
                raise CompileException("Unknown entity type: " + entity.name)
            return _get_or_create_object(identifiers, entity_type.phileas_field)
        raise CompileException(
            "IGNORE clauses scoped to custom identifiers are not supported in v1.0.")

    # --- Predicate translation -----------------------------------------------

    def _compile_predicate(self, ctx, targets: List[str]) -> str:
        """Compiles a WHERE predicate on a strategy applied to ``targets``, which name
        entity types or the kind of target a statement redacts."""
        if isinstance(ctx, ast.ConfidencePredicate):
            return f"confidence {_phileas_compare_op(ctx.op)} {ctx.number}"
        if isinstance(ctx, ast.FieldPredicate):
            return self._compile_field_predicate(ctx, targets)
        if isinstance(ctx, ast.ClassPredicate):
            return self._compile_class_predicate(ctx, targets)
        if isinstance(ctx, ast.ParenPredicate):
            return "( " + self._compile_predicate(ctx.inner, targets) + " )"
        if isinstance(ctx, ast.LogicalPredicate):
            op = "and" if ctx.op == "AND" else "or"
            return (self._compile_predicate(ctx.left, targets) + " " + op + " "
                    + self._compile_predicate(ctx.right, targets))
        raise CompileException("Unsupported predicate form")

    def _compile_field_predicate(self, ctx: ast.FieldPredicate, targets: List[str]) -> str:
        predicate = self._require_predicate(ctx.field)
        op = ctx.op.upper()
        if op in predicate.class_ops:
            raise CompileException(f"{predicate.name} {op} takes a class name without quotes, such as BIRTHDATE")
        if op not in predicate.compare_ops:
            raise CompileException(f"{predicate.name} does not support the operator {op}")
        _check_applies(predicate.name, predicate.entities, targets)
        is_string = ctx.value.startswith("'")
        if predicate.value_type == "string":
            if not is_string:
                raise CompileException(f"{predicate.name} compares with a string, not a number")
            value = _unquote_string(ctx.value)
            if any(c in value for c in '"\\\r\n'):
                raise CompileException(
                    f"{predicate.name} compares with a string that contains a double quote, a backslash, "
                    "or a line break, which a Phileas condition cannot hold")
        else:
            if is_string:
                raise CompileException(f"{predicate.name} compares with a number, not a string")
            value = ctx.value
            if predicate.value_type == "integer" and not value.isdigit():
                raise CompileException(f"{predicate.name} compares with a whole number of 0 or more, not {value}")
        return (predicate.phileas_template.replace("{op}", predicate.phileas_op(op))
                .replace("{value}", value))

    def _compile_class_predicate(self, ctx: ast.ClassPredicate, targets: List[str]) -> str:
        predicate = self._require_predicate(ctx.field)
        op = ctx.op.upper()
        if op not in predicate.class_ops:
            raise CompileException(f"{predicate.name} does not support the operator {op}")
        condition_class = self._catalog.get_class(predicate.name, ctx.class_name)
        if condition_class is None:
            raise CompileException(f"Unknown class for {predicate.name} {op}: {ctx.class_name}")
        _check_applies(f"{predicate.name} {op} {condition_class.name}", condition_class.entities, targets)
        return (predicate.class_template.replace("{op}", predicate.phileas_op(op))
                .replace("{class}", condition_class.phileas_class))

    def _require_predicate(self, name: str):
        predicate = self._catalog.get_predicate(name)
        if predicate is None:
            raise CompileException("Unknown predicate: " + name)
        return predicate


# --- Module-level helpers ----------------------------------------------------


def _get_or_create_object(parent: dict, field: str) -> dict:
    """The object at ``field``, created when absent. OPTIONS and a strategy argument
    can set a field to any value, so another type is an error, not replaced (#136)."""
    existing = parent.setdefault(field, {})
    if not isinstance(existing, dict):
        raise CompileException(f"{field} must be a setting list")
    return existing


def _get_or_create_array(parent: dict, field: str) -> list:
    """The list at ``field``, created when absent; another type is an error (#136)."""
    existing = parent.setdefault(field, [])
    if not isinstance(existing, list):
        raise CompileException(f"{field} must be a list")
    return existing


def _find_by_classification(entries: list, classification: str):
    for candidate in entries:
        if candidate.get("classification") == classification:
            return candidate
    return None


def _reject_identifier_definition_options(options):
    """Rejects an OPTIONS key that would change what a custom identifier matches or
    its classification (RFC #92). It would replace the DEFINE IDENTIFIER's own value
    without any warning. Only the keys of the OPTIONS clause itself count, not keys
    in a nested value such as ``ignoredPatterns``."""
    for setting in options or []:
        key = _setting_key_text(setting.key)
        if key in _IDENTIFIER_DEFINITION_FIELDS:
            raise CompileException(
                f"OPTIONS cannot set '{key}' on a custom identifier. Set it in DEFINE IDENTIFIER: "
                "the classification, MATCHING, GROUP, and CASE.")


def _whole_number(name: str, text: str) -> int:
    """Reads a number that must be whole, or raises a compile error. It must fit in
    32 bits, as the Java and .NET Phileas runtimes read it into an int."""
    if not re.fullmatch(r"-?[0-9]+", text):
        raise CompileException(f"{name} must be a whole number; got {text}")
    digits = text.lstrip("-").lstrip("0")
    if len(digits) > 10 or not -2**31 <= int(text) < 2**31:
        raise CompileException(f"{name} is out of range; got {text}")
    return int(text)


def _group_number(ctx: ast.DefineIdentifierStmt) -> int:
    """The GROUP of a DEFINE IDENTIFIER, or the schema default of 0 when left out."""
    if ctx.group_number is None:
        return 0
    group = _whole_number("GROUP", ctx.group_number)
    if group < 0:
        raise CompileException(f"GROUP must be 0 or more; got {ctx.group_number}")
    return group


def _check_same_identifier_definition(entry: dict, classification: str, pattern: str, group: int,
                                      ctx: ast.DefineIdentifierStmt):
    """A classification has one pattern (RFC #92).

    A later DEFINE IDENTIFIER for a classification that already has one must
    repeat its pattern, GROUP, and CASE; otherwise it would replace the earlier
    pattern, and the values only that pattern matches would no longer be
    redacted. A left-out GROUP or CASE counts as its schema default (0 and
    sensitive). Values are compared as JSON so the three references agree.
    """
    case_sensitive = ctx.sensitivity == "SENSITIVE" if ctx.sensitivity is not None else True
    if entry["pattern"] != pattern:
        differs = "pattern"
    elif json.dumps(entry.get("groupNumber", 0)) != json.dumps(group):
        differs = "GROUP"
    elif json.dumps(entry.get("caseSensitive", True)) != json.dumps(case_sensitive):
        differs = "CASE"
    else:
        return
    raise CompileException(
        f"Custom identifier '{classification}' is already defined with a different "
        f"{differs}. A classification has one pattern: combine the patterns into "
        "one, or use a different classification.")


def _set_or_merge(target: dict, key: str, value):
    """Sets key=value, merging into an existing object value."""
    existing = target.get(key)
    if isinstance(value, dict) and isinstance(existing, dict):
        existing.update(value)
    else:
        target[key] = value


def _setting_key_text(key: ast.SettingKey) -> str:
    return key.text if key.kind == "ID" else _unquote_string(key.text)


def _resolve_policy_name(expected: Optional[str], declared: Optional[str]) -> Optional[str]:
    if expected is not None and declared is not None:
        if _normalize_policy_name(expected) != _normalize_policy_name(declared):
            raise CompileException(
                f"POLICY declaration name '{declared}' does not match the expected "
                f"name '{expected}'. Either omit the POLICY statement or change it "
                "to match.")
        return expected
    if expected is not None:
        return expected
    return declared


def _normalize_policy_name(name: str) -> str:
    return name.replace("-", "_")


def _basename_without_extension(path: Path) -> str:
    name = path.name
    dot = name.rfind(".")
    return name[:dot] if dot > 0 else name


def _unquote_string(text: str) -> str:
    if len(text) >= 2 and text[0] == "'" and text[-1] == "'":
        inner = text[1:-1]
        return inner.replace("\\'", "'").replace("\\n", "\n").replace("\\\\", "\\")
    return text


def _parse_string_literal(text: str) -> str:
    if len(text) >= 2 and text.startswith("'") and text.endswith("'"):
        return _unquote_string(text)
    return text


def _strip_quotes_if_present(text: str) -> str:
    if len(text) >= 2 and text[0] == "'" and text[-1] == "'":
        return text[1:-1]
    return text


def _entity_label(entity) -> str:
    """Names an entity list member for the predicate checks, as the catalog writes it."""
    return entity.name.upper() if isinstance(entity, ast.SimpleEntityType) else "custom identifiers"


def _check_applies(what: str, entities: tuple, targets: List[str]) -> None:
    """Rejects a predicate on a target it does not apply to; no entities means every target."""
    for target in targets:
        if entities and target not in entities:
            raise CompileException(f"{what} applies only to {', '.join(entities)}, not {target}")


def _phileas_compare_op(op: str) -> str:
    """PhiSQL writes equality as ``=``; the Phileas condition grammar spells it
    ``==`` (spec/v1.0/catalog/predicates.yaml, phileas_ops; RFC #58)."""
    return "==" if op == "=" else op


DISCOVERY_WARNING = "discovery statements are not compiled to a redaction policy yet."

_DISCOVERY_VERBS = {
    "FIND_PII": "FIND PII",
    "DISCOVER_ENTITIES": "DISCOVER ENTITIES",
    "SCAN": "SCAN",
    "SELECT_FINDINGS": "SELECT ... FROM findings",
}


def _describe_discovery(stmt: ast.DiscoveryStmt) -> str:
    """Names a discovery statement and its line, e.g. ``FIND PII at line 3``."""
    verb = _DISCOVERY_VERBS.get(stmt.verb, stmt.verb)
    return verb if stmt.line is None else f"{verb} at line {stmt.line}"


OR_WARNING = ("WHERE uses OR, which only phileas-python evaluates today; "
              "the Java and .NET Phileas runtimes do not support it yet (RFC #15).")
PAREN_WARNING = ("WHERE uses parentheses, which only phileas-python evaluates today; "
                 "the Java and .NET Phileas runtimes do not support them yet (RFC #15).")
CLASSIFIER_WARNING = ("DEFINE CLASSIFIER declares a decision model, which only Phileas Java 4.7.0 and "
                      "later supports; the Python and .NET Phileas runtimes do not support it yet.")

OCR_TEXT_WARNING = ("CONFIGURE OCR has textSource = 'ocr', which only Phileas Java 4.7.0 and "
                    "later supports; the Python and .NET Phileas runtimes do not support it yet.")

IDENTIFIER_CUE_WORDS_WARNING = ("DEFINE IDENTIFIER has cueWords, which only Phileas Java 4.7.0 and later "
                                "supports; the Python and .NET Phileas runtimes do not support them yet "
                                "and may redact every match of the pattern.")

DICTIONARY_TERMS_WARNING = ("OPTIONS sets terms on a filter that has its own word list, which only Phileas Java "
                            "4.4.0 and later supports; the Python and .NET Phileas runtimes do not support "
                            "it yet and may leave the terms in the text.")

# The filters with a bundled word list, which terms replaces (RFC #65).
_DICTIONARY_FIELDS = ("city", "county", "state", "hospital", "firstName", "surname")


def _has_dictionary_terms(policy_json: dict) -> bool:
    """Whether a filter with a bundled word list has terms. An empty list has no effect."""
    filters = (policy_json["identifiers"].get(field) for field in _DICTIONARY_FIELDS)
    return any(isinstance(f, dict) and isinstance(f.get("terms"), list) and f["terms"] for f in filters)


CLASS_WARNING = ("WHERE uses TOKEN IS, which only the Java Phileas runtime evaluates today; "
                 "the Python and .NET Phileas runtimes do not support it yet.")


def _strategy_exprs(node):
    """Yields every strategy expression under ``node``, in source order."""
    if isinstance(node, ast.StrategyExpr):
        yield node
    elif dataclasses.is_dataclass(node):
        for f in dataclasses.fields(node):
            yield from _strategy_exprs(getattr(node, f.name))
    elif isinstance(node, (list, tuple)):
        for item in node:
            yield from _strategy_exprs(item)


def _condition_warnings(document: ast.Document) -> List[str]:
    """Warns once per document for each WHERE construct not every runtime supports."""
    found = {"or": False, "paren": False, "class": False}

    def scan(pred):
        if isinstance(pred, ast.ParenPredicate):
            found["paren"] = True
            scan(pred.inner)
        elif isinstance(pred, ast.LogicalPredicate):
            if pred.op == "OR":
                found["or"] = True
            scan(pred.left)
            scan(pred.right)
        elif isinstance(pred, ast.ClassPredicate):
            found["class"] = True

    for stmt in document.statements:
        if isinstance(stmt, (ast.RedactStmt, ast.DefineIdentifierStmt, ast.DetectStmt)):
            scan(stmt.predicate)

    warnings = []
    if found["or"]:
        warnings.append(OR_WARNING)
    if found["paren"]:
        warnings.append(PAREN_WARNING)
    if found["class"]:
        warnings.append(CLASS_WARNING)
    return warnings


def _validate_identifier_cue_words(classification: str, cue_words) -> None:
    """Rejects a blank cue word on a custom identifier. An identifier has no default cue
    words, so with only blank ones it would never match and its values would be left in
    the text."""
    if isinstance(cue_words, list) and any(isinstance(w, str) and not w.strip() for w in cue_words):
        raise CompileException(f"Custom identifier '{classification}' has a blank cue word")


_LEFTOVER_MODES = ("off", "onRequest", "always")
_LEFTOVER_USING = ("broad", "samePolicy")


def _validate_leftover_check(leftover_check) -> None:
    """Checks config.review.leftoverCheck, as _validate_email does for email."""
    if not isinstance(leftover_check, dict):
        raise CompileException(f"leftoverCheck must be a setting list: {json.dumps(leftover_check)}")
    for key, value in leftover_check.items():
        if key == "mode":
            if not isinstance(value, str) or value not in _LEFTOVER_MODES:
                raise CompileException(
                    f"leftoverCheck mode must be one of off, onRequest, always: {json.dumps(value)}"
                )
        elif key == "using":
            if not isinstance(value, str) or value not in _LEFTOVER_USING:
                raise CompileException(
                    f"leftoverCheck using must be one of broad, samePolicy: {json.dumps(value)}"
                )
        else:
            raise CompileException(f"Unknown leftoverCheck setting: {key}")


_EMAIL_HEADER_SETTINGS = ("removeTechnical", "removeIdentity", "removeDate", "removeSubject")
_EMAIL_ATTACHMENTS = ("keep", "remove", "redact")
_EMAIL_INLINE_IMAGES = ("keep", "remove")


def _validate_email(email: dict) -> None:
    """Checks config.email here rather than leaving it to schema validation, so a
    misspelled setting fails at compile time instead of silently changing what an
    email keeps."""
    for key, value in email.items():
        if key == "headers":
            if not isinstance(value, dict):
                raise CompileException(f"email headers must be a setting list: {json.dumps(value)}")
            for header, flag in value.items():
                if header not in _EMAIL_HEADER_SETTINGS:
                    raise CompileException(f"Unknown email header setting: {header}")
                if not isinstance(flag, bool):
                    raise CompileException(
                        f"email header setting {header} must be TRUE or FALSE: {json.dumps(flag)}"
                    )
        elif key == "attachments":
            if not isinstance(value, str) or value not in _EMAIL_ATTACHMENTS:
                raise CompileException(
                    f"attachments must be one of keep, remove, redact: {json.dumps(value)}"
                )
        elif key == "inlineImages":
            if not isinstance(value, str) or value not in _EMAIL_INLINE_IMAGES:
                raise CompileException(f"inlineImages must be one of keep, remove: {json.dumps(value)}")
        else:
            raise CompileException(f"Unknown email setting: {key}")


# config.word, config.excel, and config.ocr settings and their allowed values; an empty tuple
# marks a boolean setting.
_WORD_SETTINGS = {
    "headersFooters": ("redact", "keep"),
    "comments": ("remove", "redact"),
    "trackedChanges": ("accept", "redact"),
    "hiddenText": ("remove", "redact"),
    "charts": ("redact", "keep"),
    "uninspectableObjects": ("remove", "keep"),
    "removeDocumentProperties": (),
    "highlight": (),
}

_EXCEL_SETTINGS = {
    "printHeadersFooters": ("redact", "keep"),
    "charts": ("redact", "keep"),
    "formulaCaches": ("redact", "keep"),
    "pivotCaches": ("redact", "keep"),
    "uninspectableObjects": ("remove", "keep"),
    "removeDocumentProperties": (),
}

_OCR_SETTINGS = {"textSource": ("digital", "ocr")}


def _validate_document_settings(block: str, settings: dict, allowed: dict) -> None:
    """Checks config.word, config.excel, or config.ocr, as _validate_email does for email."""
    for key, value in settings.items():
        if key not in allowed:
            raise CompileException(f"Unknown {block} setting: {key}")
        values = allowed[key]
        if not values:
            if not isinstance(value, bool):
                raise CompileException(f"{block} setting {key} must be TRUE or FALSE: {json.dumps(value)}")
        elif not isinstance(value, str) or value not in values:
            raise CompileException(
                f"{block} setting {key} must be one of {', '.join(values)}: {json.dumps(value)}"
            )


def _validate_csv(csv: dict) -> None:
    """Checks config.csv, as _validate_email does for email."""
    for key, value in csv.items():
        if key in ("delimiter", "quote"):
            if not isinstance(value, str) or len(value) != 1 or value in "\r\n":
                raise CompileException(
                    f"csv {key} must be a single character other than a line break: {json.dumps(value)}"
                )
        elif key == "encoding":
            if not isinstance(value, str) or not value.strip():
                raise CompileException(f"csv encoding must be a non-empty string: {json.dumps(value)}")
        else:
            raise CompileException(f"Unknown csv setting: {key}")
    if csv.get("delimiter", ",") == csv.get("quote", '"'):
        raise CompileException("csv delimiter and quote must be different characters")


_SHEET_SETTINGS = ("worksheet", "headerRows", "unlistedColumns", "unlistedStrategies", "columns")
_COLUMN_SETTINGS = ("header", "index", "action", "strategies", "filters", "filterType")
_UNLISTED_COLUMNS = ("identifiers", "ignore", "redact")
_COLUMN_ACTIONS = ("redact", "ignore", "filter")
# The identifiers keys a redact column rule's filterType can name: every key that
# holds a single filter (not pheyes, identifiers, dictionaries, or sections).
_COLUMN_FILTER_TYPES = frozenset({
    "age", "bankRoutingNumber", "bitcoinAddress", "canadaSin", "city", "county",
    "creditCard", "currency", "date", "deaNumber", "deviceIdentifier", "driversLicense",
    "ein", "emailAddress", "financialAccount", "firstName", "healthPlanMemberId", "hospital", "ibanCode",
    "ipAddress", "itin", "macAddress", "mbi", "medicalRecordNumber", "npi",
    "passportNumber", "person", "phoneNumber", "phoneNumberExtension", "ssn", "state",
    "streetAddress", "surname", "trackingNumber", "url", "vin", "zipCode",
})


# Strategy properties with their own checks, _validate_hmac_fields and _validate_shift_keys.
_SEPARATELY_CHECKED = {"hmacLength", "hmacFormat", "shiftKey"}


def _expected_value(name: str, value, schema: dict) -> Optional[str]:
    """What a strategy property's schema allows, when it does not allow ``value``;
    None when it does (RFC #142)."""
    if name in _SEPARATELY_CHECKED:
        return None
    if "enum" in schema:
        return None if isinstance(value, str) and value in schema["enum"] else "one of " + ", ".join(schema["enum"])
    types = schema["type"] if isinstance(schema["type"], list) else [schema["type"]]
    if any(_value_matches(value, t, schema) for t in types):
        return None
    return " or ".join(_describe_type(t, schema) for t in types)


def _value_matches(value, kind: str, schema: dict) -> bool:
    if kind == "string":
        return (isinstance(value, str)
                and schema.get("minLength", 0) <= len(value) <= schema.get("maxLength", len(value)))
    if kind == "integer":
        whole = (isinstance(value, int) and not isinstance(value, bool)
                 or isinstance(value, float) and value.is_integer())
        return whole and schema.get("minimum", value) <= value <= schema.get("maximum", value)
    if kind == "boolean":
        return isinstance(value, bool)
    if kind == "array":
        return isinstance(value, list) and all(isinstance(v, str) for v in value)
    if kind == "object":
        return isinstance(value, dict) and all(isinstance(v, str) for v in value.values())
    raise ValueError("Unsupported schema type: " + kind)


def _describe_type(kind: str, schema: dict) -> str:
    if kind == "string":
        if schema.get("minLength") == 1:
            return "a non-empty string"
        limit = schema.get("maxLength")
        return "a string" if limit is None else f"a string of at most {limit} character{'' if limit == 1 else 's'}"
    if kind == "integer":
        low = f" of at least {schema['minimum']}" if "minimum" in schema else ""
        return "a whole number" + low + (f" of at most {schema['maximum']}" if "maximum" in schema else "")
    return {"boolean": "TRUE or FALSE", "array": "a list of strings",
            "object": "a setting list with string values"}[kind]


def _is_whole_number(value, minimum: int) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and value >= minimum


# The SHIFT arguments a keyed shift cannot be combined with, by Phileas field.
_FIXED_SHIFT_FIELDS = {"shiftDays": "days", "shiftMonths": "months", "shiftYears": "years", "shiftRandom": "random"}


def _strategy_label(strategy: dict) -> str:
    """A compiled strategy's name for an error message. OPTIONS can set it to any
    value, so one that is not a string is written as JSON."""
    name = strategy.get("strategy", "REDACT")  # the schema default
    return name if isinstance(name, str) else json.dumps(name, separators=(",", ":"))


def _date_strategies(policy_json: dict) -> List[dict]:
    """The date filter's strategies. OPTIONS can set them to any value, so one that
    is not a list of objects is skipped."""
    date = (policy_json.get("identifiers") or {}).get("date")
    strategies = date.get("dateFilterStrategies") if isinstance(date, dict) else None
    return [s for s in strategies if isinstance(s, dict)] if isinstance(strategies, list) else []


def _validate_shift_keys(policy_json: dict, properties: dict) -> None:
    """Checks each keyed date shift (SHIFT with key) against its schema definition,
    whose ``properties`` are given, and against the rest of the policy, which the
    schema cannot: the filter it names must be configured, and the classification it
    names must be a custom identifier's. Runs after every statement, once
    identifiers is complete."""
    identifiers = policy_json.get("identifiers") or {}
    for strategy in _date_strategies(policy_json):
        if "shiftKey" not in strategy:
            continue
        shift_key = strategy["shiftKey"]
        if strategy.get("strategy") != "SHIFT":
            raise CompileException(f"{_strategy_label(strategy)} does not take a key; only SHIFT does")
        if not isinstance(shift_key, dict):
            raise CompileException("shiftKey must be a setting list")
        combined = [arg for field, arg in _FIXED_SHIFT_FIELDS.items() if field in strategy]
        if combined:
            raise CompileException(f"SHIFT with key cannot also take {', '.join(combined)}")
        has_filter = "filter" in shift_key
        has_classification = "classification" in shift_key
        if has_filter == has_classification:
            raise CompileException(
                "SHIFT with key needs exactly one of filter and classification, and has "
                + ("both" if has_filter else "neither"))
        for field in ("filter", "classification"):
            if field in shift_key and not isinstance(shift_key[field], str):
                raise CompileException(f"SHIFT {field} must be a string")
        key = shift_key.get("key")
        if not isinstance(key, str) or not key:
            raise CompileException("SHIFT needs a non-empty key with filter or classification")
        min_days = shift_key.get("minDays")
        max_days = shift_key.get("maxDays")
        if not _is_whole_number(min_days, 1) or not _is_whole_number(max_days, 1):
            raise CompileException("SHIFT with key needs min_days and max_days, each at least 1")
        if min_days > max_days:
            raise CompileException(f"SHIFT min_days ({min_days}) is greater than max_days ({max_days})")
        for name, value in shift_key.items():
            if name not in properties:
                raise CompileException(f"Unknown setting in shiftKey: {name}")
            expected = _expected_value(name, value, properties[name])
            if expected is not None:
                raise CompileException(f"SHIFT {name} must be {expected}")
        if has_filter and shift_key["filter"] not in identifiers:
            raise CompileException(
                f"SHIFT filter {shift_key['filter']} is not redacted by the policy; add a statement for it")
        if has_classification and not any(
                isinstance(i, dict) and i.get("classification") == shift_key["classification"]
                for i in identifiers.get("identifiers") or []):
            raise CompileException(
                f"SHIFT classification '{shift_key['classification']}' is not a custom identifier the policy defines")


SHIFT_WITHOUT_OFFSET_WARNING = (
    "SHIFT has no offset, so the dates it applies to are left unchanged; give it days, "
    "months, or years, random=TRUE, or a key with filter or classification.")


def _has_shift_without_offset(policy_json: dict) -> bool:
    """Whether a date strategy is a SHIFT by zero days: not random, with no key, and
    with days, months, and years each absent or 0. Every Phileas runtime applies it
    and writes the same date back, so the date stays in the text."""
    return any(
        strategy.get("strategy") == "SHIFT"
        and "shiftKey" not in strategy and strategy.get("shiftRandom") is not True
        and all(strategy.get(field, 0) == 0 for field in ("shiftDays", "shiftMonths", "shiftYears"))
        for strategy in _date_strategies(policy_json))


LITERAL_SHIFT_KEY_WARNING = (
    "SHIFT key is written into the policy, so anyone with the policy can compute each "
    "subject's date offset; read it from an environment variable with key='env:NAME'.")


def _shared_shift_key_warning(key: str) -> str:
    return (f"SHIFT key {key} is also the HMAC key; give SHIFT its own key, since an HMAC_SHA256 "
            "token made with it can reveal the date offset of the identifier it replaces.")


def _shift_key_warnings(policy_json: dict) -> List[str]:
    """Warns when a keyed date shift's key can leak: when it is written into the
    policy instead of read with env:, or when it is also the HMAC key, since the
    offset is computed from the first 8 bytes of the HMAC that HMAC_SHA256 writes
    as its token. Each warning is given once. Runs after _validate_shift_keys."""
    hmac = policy_json.get("hmac")
    hmac_key = hmac.get("key") if isinstance(hmac, dict) else None
    warnings = []
    for strategy in _date_strategies(policy_json):
        if not isinstance(strategy.get("shiftKey"), dict):
            continue
        key = strategy["shiftKey"]["key"]
        found = []
        if not key.startswith("env:"):
            found.append(LITERAL_SHIFT_KEY_WARNING)
        if key == hmac_key:
            found.append(_shared_shift_key_warning(key))
        for warning in found:
            if warning not in warnings:
                warnings.append(warning)
    return warnings


# Schema objects whose keys are user-chosen names (a mapping's detected values, a
# generator's name), so a key there is never a strategy's hmacLength or hmacFormat.
_FREE_FORM_KEYS = frozenset({"metadata", "mappings", "generators", "classifiers", "params", "thresholds"})


def _validate_hmac_fields(node) -> None:
    """Checks every hmacLength and hmacFormat in the policy. Each must be on a
    strategy whose strategy or fallbackStrategy is HMAC_SHA256_REPLACE; the length
    must be a whole number from 16 to 64, and the format a string that contains %h
    and not %v."""
    if isinstance(node, list):
        for item in node:
            _validate_hmac_fields(item)
        return
    if not isinstance(node, dict):
        return
    is_hmac = "HMAC_SHA256_REPLACE" in (node.get("strategy"), node.get("fallbackStrategy"))
    if "hmacLength" in node:
        length = node["hmacLength"]
        if not is_hmac:
            raise CompileException(f"{_strategy_label(node)} does not take an HMAC length; only HMAC_SHA256 does")
        if not _is_whole_number(length, 16) or length > 64:
            raise CompileException(f"HMAC_SHA256 length must be from 16 to 64; got {json.dumps(length)}")
    if "hmacFormat" in node:
        fmt = node["hmacFormat"]
        if not is_hmac:
            raise CompileException(f"{_strategy_label(node)} does not take an HMAC format; only HMAC_SHA256 does")
        if not isinstance(fmt, str):
            raise CompileException(f"HMAC_SHA256 format must be a string; got {json.dumps(fmt)}")
        if "%h" not in fmt:
            raise CompileException(f"HMAC_SHA256 format must contain %h, the token; got {json.dumps(fmt)}")
        if "%v" in fmt:
            raise CompileException(
                f"HMAC_SHA256 format must not contain %v, which would write the original value; got {json.dumps(fmt)}")
    for key, value in node.items():
        if key not in _FREE_FORM_KEYS:
            _validate_hmac_fields(value)


def _validate_tabular(policy_json: dict, column_strategies: set, restricted: dict,
                      properties: dict) -> None:
    """Checks the tabular sheets here rather than leaving it to schema validation,
    so a mistake in a column rule fails at compile time instead of leaving a column
    unredacted. Runs after every statement, once identifiers is complete."""
    tabular = policy_json.get("tabular")
    if tabular is None:
        return
    identifiers = policy_json.get("identifiers") or {}
    worksheets = set()
    unnamed = False
    for sheet in tabular["sheets"]:
        for key in sheet:
            if key not in _SHEET_SETTINGS:
                raise CompileException(f"Unknown tabular sheet setting: {key}")
        if "worksheet" in sheet:
            worksheet = sheet["worksheet"]
            if not isinstance(worksheet, str) or not worksheet.strip():
                raise CompileException(
                    f"tabular sheet worksheet must be a non-empty string: {json.dumps(worksheet)}"
                )
            # Worksheet names match case-insensitively, as Excel compares them.
            if worksheet.lower() in worksheets:
                raise CompileException(f"More than one tabular sheet for worksheet '{worksheet}'")
            worksheets.add(worksheet.lower())
        elif unnamed:
            raise CompileException("More than one tabular sheet without a worksheet")
        else:
            unnamed = True
        header_rows = sheet.get("headerRows", 1)
        if not _is_whole_number(header_rows, 0):
            raise CompileException(
                f"tabular sheet headerRows must be a whole number of 0 or more: {json.dumps(header_rows)}"
            )
        unlisted = sheet.get("unlistedColumns", "identifiers")
        if not isinstance(unlisted, str) or unlisted not in _UNLISTED_COLUMNS:
            raise CompileException(
                f"tabular sheet unlistedColumns must be one of identifiers, ignore, redact: {json.dumps(unlisted)}"
            )
        if "unlistedStrategies" in sheet:
            if unlisted != "redact":
                raise CompileException("unlistedStrategies applies only when unlistedColumns is 'redact'")
            _validate_column_strategies("unlistedStrategies", sheet["unlistedStrategies"],
                                        column_strategies, restricted, properties)
        columns = sheet.get("columns", [])
        if not isinstance(columns, list):
            raise CompileException(f"tabular sheet columns must be a list of column rules: {json.dumps(columns)}")
        selected = set()
        for column in columns:
            _validate_column(column, header_rows, identifiers, column_strategies, restricted, properties)
            if "header" in column:
                selector = f"header '{column['header'].strip()}'"
            else:
                selector = f"index {column['index']}"
            if selector in selected:
                raise CompileException(f"More than one column rule for {selector}")
            selected.add(selector)


def _validate_column(column, header_rows: int, identifiers: dict,
                     column_strategies: set, restricted: dict, properties: dict) -> None:
    if not isinstance(column, dict):
        raise CompileException(f"A tabular column rule must be a setting list: {json.dumps(column)}")
    for key in column:
        if key not in _COLUMN_SETTINGS:
            raise CompileException(f"Unknown tabular column setting: {key}")
    if ("header" in column) == ("index" in column):
        raise CompileException("A tabular column rule needs exactly one of header or index")
    if "header" in column:
        header = column["header"]
        if not isinstance(header, str) or not header.strip():
            raise CompileException(f"tabular column header must be a non-empty string: {json.dumps(header)}")
        if header_rows == 0:
            raise CompileException(f"The column rule for header '{header}' needs headerRows of 1 or more")
    elif not _is_whole_number(column["index"], 1):
        raise CompileException(
            f"tabular column index must be a whole number of 1 or more: {json.dumps(column['index'])}"
        )
    if "action" not in column:
        raise CompileException("A tabular column rule needs an action")
    action = column["action"]
    if not isinstance(action, str) or action not in _COLUMN_ACTIONS:
        raise CompileException(
            f"tabular column action must be one of redact, ignore, filter: {json.dumps(action)}"
        )
    if action == "redact":
        if "strategies" not in column:
            raise CompileException("A redact column rule needs strategies")
        _validate_column_strategies("column strategies", column["strategies"], column_strategies, restricted, properties)
    elif "strategies" in column:
        raise CompileException("strategies apply only to a redact column rule")
    if action == "filter":
        if "filters" not in column:
            raise CompileException("A filter column rule needs filters")
        filters = column["filters"]
        if (not isinstance(filters, list) or not filters
                or not all(isinstance(f, str) for f in filters) or len(set(filters)) != len(filters)):
            raise CompileException(
                f"column filters must be a non-empty list of distinct identifiers names: {json.dumps(filters)}"
            )
        for name in filters:
            if name not in identifiers:
                raise CompileException(f"column filter '{name}' is not defined in identifiers")
    elif "filters" in column:
        raise CompileException("filters apply only to a filter column rule")
    if "filterType" in column:
        if action != "redact":
            raise CompileException("filterType applies only to a redact column rule")
        filter_type = column["filterType"]
        if not isinstance(filter_type, str) or filter_type not in _COLUMN_FILTER_TYPES:
            raise CompileException(
                "tabular column filterType must be the identifiers key of a single filter, such as ssn or driversLicense: " + json.dumps(filter_type))


def _validate_column_strategies(where: str, strategies, column_strategies: set, restricted: dict,
                                properties: dict) -> None:
    if (not isinstance(strategies, list) or not strategies
            or not all(isinstance(s, dict) for s in strategies)):
        raise CompileException(f"{where} must be a non-empty list of strategies: {json.dumps(strategies)}")
    for strategy in strategies:
        if "condition" in strategy:
            raise CompileException(
                f"{where} cannot have a condition: a whole-column strategy replaces every cell"
            )
        name = strategy.get("strategy", "REDACT")
        if isinstance(name, str) and name in restricted:
            raise CompileException(f"{name} is a {restricted[name]} strategy and cannot be applied to a column")
        if not isinstance(name, str) or name not in column_strategies:
            raise CompileException(f"Unknown strategy in {where}: {json.dumps(name)}")
        for key in strategy:
            if key not in properties:
                raise CompileException(f"Unknown setting in {where}: {key}")
            expected = _expected_value(key, strategy[key], properties[key])
            if expected is not None:
                raise CompileException(f"Setting '{key}' in {where} must be {expected}")
