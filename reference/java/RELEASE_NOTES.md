# Release Notes

All notable changes to the PhiSQL Java reference implementation (the `ai.philterd:phisql` artifact on Maven Central) are recorded here. Versions follow [Semantic Versioning](https://semver.org/).

The implementation version is independent of the PhiSQL policy schema version it implements (exposed through `PolicySchema.getSupportedSchemaVersion()`). Specification-level changes (grammar, schema, catalog, examples) are recorded in the repository [release notes](../../RELEASE_NOTES.md).

## Unreleased

## 1.9.0 - 2026-12-29

Implements PhiSQL 1.8.0. Targets policy schema 1.5.0, a new schema version with new normalization rules for keyed tokens. See the repository [release notes](../../RELEASE_NOTES.md).

**This release breaks existing input** ([#92](https://github.com/philterd/phisql/issues/92), [#128](https://github.com/philterd/phisql/issues/128), [#131](https://github.com/philterd/phisql/issues/131), [#134](https://github.com/philterd/phisql/issues/134), [#136](https://github.com/philterd/phisql/issues/136), [#114](https://github.com/philterd/phisql/issues/114), [#139](https://github.com/philterd/phisql/issues/139), [#141](https://github.com/philterd/phisql/issues/141), [#142](https://github.com/philterd/phisql/issues/142), [#42](https://github.com/philterd/phisql/issues/42)):

- A second `DEFINE IDENTIFIER` for a classification no longer compiles when its pattern, `GROUP`, or `CASE` is different. Before, it replaced the first pattern without any warning, so the values only that pattern matched were left in the text. **To migrate:** combine the patterns into one with an alternation, such as `'\b(?:[0-9]{6}|[A-Z]{2}[0-9]{6})\b'`, or use one classification per pattern.
- `OPTIONS` on a custom identifier can no longer set `classification`, `pattern`, `groupNumber`, or `caseSensitive`. **To migrate:** set them in `DEFINE IDENTIFIER`, with the classification, `MATCHING`, `GROUP`, and `CASE`.
- `GROUP` with a negative number no longer compiles. Its policy was never valid, since the schema's minimum for `groupNumber` is 0. **To migrate:** use the number of a capture group, or 0 or no `GROUP` for the whole match.
- A strategy argument that sets a property the strategy does not have no longer compiles ([#131](https://github.com/philterd/phisql/issues/131)). Examples are `MASK(char='#')`, `TRUNCATE(digits=3)`, and `MASK(caseSensitive=true)` on `DATE`, and an unknown setting in a column rule's strategies. Before, it was written to the policy, where Phileas ignored it, so a value could be redacted differently than the script says. **To migrate:** use the name of the argument or schema property you meant, or remove the argument. Removing it gives the same output as before, except for `conditions`, an old name for `condition` that only phileas-python reads: write a `WHERE` clause instead. Correcting it can change what is redacted, so check the result.
- A strategy argument named `strategy` no longer compiles ([#134](https://github.com/philterd/phisql/issues/134)). Before, it replaced the strategy named in the statement, so `MASK(strategy='REDACT')` compiled to `REDACT`. **To migrate:** remove the argument, and name the strategy you want after `WITH` or `AS`.
- A value of the wrong type no longer compiles in `OPTIONS` or `shiftKey` ([#136](https://github.com/philterd/phisql/issues/136)). `OPTIONS` can no longer set a filter's strategies, `ignored`, or `ignoredPatterns` to a value that is not a list when a later statement adds to it, and a `shiftKey` argument of `SHIFT` must be a setting list, whose `filter` and `classification` are strings. **To migrate:** write a list or a setting list, or remove the value. Before, most of these ended with an uncaught exception, and the rest were already compile errors with another message.
- `ABBREVIATE` and `MAP_REPLACE` on `DATE` no longer compile ([#139](https://github.com/philterd/phisql/issues/139)). The schema does not allow either for a date, so their policy was never valid. Phileas Java redacted the date instead. **To migrate:** use `REDACT`, or `TRUNCATE_TO_YEAR` to keep the year.
- `OPTIONS` on `DEFINE GENERATOR` can no longer set `'type'` ([#114](https://github.com/philterd/phisql/issues/114)). It replaced the generator's `TYPE` without any warning. **To migrate:** set it with `TYPE`.
- The `TYPE` of `DEFINE GENERATOR` must be a type the schema allows, which is only `ollama`, and the `fallbackStrategy` of `MAP_REPLACE` must be a strategy the schema allows there ([#141](https://github.com/philterd/phisql/issues/141)). Before, any other value compiled to a policy the schema refuses. A `fallbackStrategy` in lower case, such as `'redact'`, now compiles to upper case. **To migrate:** use an allowed value.
- A strategy argument with a value the schema does not allow no longer compiles ([#142](https://github.com/philterd/phisql/issues/142)). Examples are `TRUNCATE(truncateDirection='NOPE')`, `MASK(salt='x')`, `MASK(mask_char='##')`, and `MAP_REPLACE(mappings=('a'=1))`, and the same values in a column rule's strategies. Before, each compiled to a policy the schema refuses. A wrong value is refused even when a later argument or a `WHERE` clause replaces it. Phileas Java does not check a policy against the schema, so it may load that policy today. **To migrate:** use a value the schema allows, which the error names. The settings inside `shiftKey` are checked too, as they are in the compiled policy, and a name the schema does not have there is refused, such as `shiftKey=('whenMising'='REDACT', ...)`. Other values set in `OPTIONS` are still not checked, but a `shiftKey` there is.
- Schema `1.5.0` no longer has `config.analysis.identification` ([#42](https://github.com/philterd/phisql/issues/42)), so it refuses a policy that sets it. No Phileas runtime ever acted on the setting, so nothing is redacted differently without it. The compilers do not check the names in `CONFIGURE ANALYSIS`, so `CONFIGURE ANALYSIS (identification = FALSE)` still compiles, to a policy the schema refuses. phileas-dotnet and Philter Batch validate a policy when they load it, so each refuses it once it uses schema `1.5.0`. **To migrate:** remove `identification`. Schema `1.4.0` still has it.

No compiled output changes for a script that still compiles, except a `fallbackStrategy` that was not in upper case, whose policy the schema refused.

### Added

- **`POPULATION`, `TOKEN`, `CONTEXT`, and `TOKEN IS [NOT]` in `WHERE`** ([#49](https://github.com/philterd/phisql/issues/49)). Compile to the Phileas conditions `population`, `token`, `context`, and `token is [not] "<class>"`. Compiling rejects an unknown predicate, operator, or class; `POPULATION` on anything but `ZIP_CODE`, and a class on anything but `DATE`; and a string that contains a double quote, a backslash, or a line break. `TOKEN IS` adds a compile warning, because only the Java Phileas runtime evaluates it today. `Catalog` exposes the predicates and classes through `getPredicate` and `getConditionClass`. See the repository [release notes](../../RELEASE_NOTES.md).
- **`TOKEN IS [NOT]` with the address classes** ([#50](https://github.com/philterd/phisql/issues/50)). `RESIDENTIAL`, `ORGANIZATIONAL`, and `ROLE_UNKNOWN` on `STREET_ADDRESS` and `ZIP_CODE`. The bundled schema `1.4.0` gains `classCues`.
- **`DEFINE CLASSIFIER` and `classifications`** ([#56](https://github.com/philterd/phisql/issues/56)). Compiles `DEFINE CLASSIFIER '<name>' TYPE 'decision-model' OPTIONS (...)` to the top-level `classifiers`, and checks every filter's `classifications` against `classifiers.yaml`: an undeclared classifier, an unsupported or missing option or key, a `bearerToken` that is not `env:` and a variable name, two classes with the same answer, an answer class the filter does not have, answers without `role-unknown`, and a threshold outside 0 to 1 are compile errors. Warns that only Phileas Java 4.7.0 and later supports classifiers. The bundled schema `1.4.0` gains `classifiers` and `classifications`.
- **Warning for a `SHIFT` with no offset** ([#115](https://github.com/philterd/phisql/pull/115)). Compiling adds a warning when a `SHIFT` has no `random=TRUE`, no key, and no `days`, `months`, or `years` other than 0, since it moves dates by zero days and leaves them in the text. The warning is given once. The compiled output and the exit code do not change.
- **Warnings for a `SHIFT` key that can leak** ([#112](https://github.com/philterd/phisql/pull/112)). Compiling adds a warning when a keyed date shift's `key` is not an `env:` reference, so the secret is written into the policy, and when it is the same as the `hmac` key from `CONFIGURE HMAC KEY`, so an `HMAC_SHA256` token of the identifier would reveal the shift. Each warning is given once. The compiled output and the exit code do not change.
- **`FINANCIAL_ACCOUNT` entity type** ([#55](https://github.com/philterd/phisql/issues/55)). Compiles to `financialAccount`, with `cueWords`, `defaultCueWords`, and `patterns` set through `OPTIONS`. A `redact` column rule's `filterType` also takes `financialAccount`. The bundled schema `1.4.0` gains the filter.
- **`CONFIGURE OCR (textSource = ...)`** ([#123](https://github.com/philterd/phisql/issues/123)). Compiles to `config.ocr.textSource`, `'digital'` or `'ocr'`. An unknown setting and any other value are compile errors. `'ocr'` adds a compile warning, because only Phileas Java 4.7.0 and later supports it. `OCR` is matched as an identifier, so it is not a reserved keyword. The bundled schema `1.4.0` gains `config.ocr`.
- **`cueWords` on `DEFINE IDENTIFIER`** ([#90](https://github.com/philterd/phisql/issues/90)). Compiling rejects a blank cue word, and warns when an identifier has `cueWords`, because only Phileas Java 4.7.0 and later supports them. The bundled schema `1.4.0` gains `cueWords` on `filterIdentifier`.
- **Warning for `terms` on a filter with a bundled word list** ([#65](https://github.com/philterd/phisql/issues/65)). `OPTIONS ('terms' = [...])` on `CITY`, `COUNTY`, `STATE`, `HOSPITAL`, `FIRST_NAME`, or `SURNAME` adds a compile warning, because only Phileas Java 4.4.0 and later supports it. The bundled schema gains `terms` on these filters. The compiled output does not change.

### Changed

- **The bundled schema is `1.5.0`** ([#119](https://github.com/philterd/phisql/issues/119)). It has every addition to `1.4.0` listed above, and new rules for normalizing a value before `HMAC_SHA256_REPLACE` hashes it. The compiled output does not change, and a policy valid against `1.4.0` is valid against `1.5.0`, unless it sets `config.analysis.identification` ([#42](https://github.com/philterd/phisql/issues/42)) or a filter strategy has a key the schema does not define ([#131](https://github.com/philterd/phisql/issues/131)). See the repository [release notes](../../RELEASE_NOTES.md) for the rules and which tokens can change.

### Fixed

- **A strategy name that is not a string crashed the compiler** ([#134](https://github.com/philterd/phisql/issues/134)). A date strategy written in `OPTIONS` with an object or a list as its name, and a `shiftKey`, ended with an uncaught exception. It is now a compile error.
- **A large whole number crashed the compiler** ([#113](https://github.com/philterd/phisql/issues/113)). In an `OPTIONS` or `CONFIGURE` value, an integer strategy argument, or a `GROUP`, a number that does not fit in 32 bits ended with an uncaught exception. It is now a compile error. See the repository [release notes](../../RELEASE_NOTES.md).
- **A number that must be whole crashed the compiler when it was not** ([#128](https://github.com/philterd/phisql/issues/128)). `GROUP 1.0` and integer strategy arguments such as `SHIFT(days = 1.5)` or `SHIFT(days = 'ten')` ended the reference compilers with an uncaught exception. They are now compile errors that name the `GROUP` or the argument, as are a negative `GROUP` and a number that does not fit in 32 bits. See the repository [release notes](../../RELEASE_NOTES.md).
- **A second `DEFINE IDENTIFIER` replaced the first one's pattern** (RFC [#92](https://github.com/philterd/phisql/issues/92)). Compiling rejects a `DEFINE IDENTIFIER` for a classification that already has a pattern unless its pattern, `GROUP`, and `CASE` are the same, a left-out `GROUP` or `CASE` counting as its default; before, it overwrote the pattern, so the values only the first pattern matched were no longer redacted. Repeating the same definition adds its strategy as before. `OPTIONS` on a custom identifier can no longer set `classification`, `pattern`, `groupNumber`, or `caseSensitive`, which could replace the pattern in the same way. See the repository [release notes](../../RELEASE_NOTES.md).

## 1.8.0 - 2026-12-07

Implements PhiSQL 1.7.0. Targets policy schema 1.4.0, extended in place with `shiftKey`, `HMAC_SHA256_REPLACE`, `hmac`, `hmacLength`, `hmacFormat`, and `filterType` on column rules. Some input that compiled before is now rejected (the `HMAC` and `HMAC_SHA256` keywords, `WHERE` without `WITH`, `REDACT PERSON;`, and `SHIFT` with `scope` and without `random=TRUE`), and `REDACT` without `WITH` now compiles to a filter that redacts. See the repository [release notes](../../RELEASE_NOTES.md).

### Added

- **Random date shift per context** ([#102](https://github.com/philterd/phisql/issues/102)). `SHIFT(random=TRUE, scope=CONTEXT)` compiles `scope` to `replacementScope`, as for `RANDOM_REPLACE` and `STATIC_REPLACE`; before, it passed through as `"scope"`, which the schema rejects. Compiling rejects `scope` unless `random=TRUE` is also given, which also rejects it with `key`, and a value other than `DOCUMENT` or `CONTEXT`. `SHIFT(replacementScope=...)` through the passthrough compiles as before. `scope` on `SHIFT` no longer draws the passthrough warning.
- **Filter type for a redact column rule** ([#108](https://github.com/philterd/phisql/issues/108)). A tabular column rule accepts `filterType`, the `identifiers` key of the filter whose type of value the column holds, such as `ssn`. Compiling rejects it on a rule whose `action` is not `redact`, and a value that is not the key of a single filter (`pheyes`, `identifiers`, `dictionaries`, and `sections` are not).
- **HMAC token template** ([#107](https://github.com/philterd/phisql/issues/107)). `HMAC_SHA256(format='[%t-%h]')` compiles to `hmacFormat`. Compiling rejects an `hmacFormat` that is not a string, that does not contain `%h`, or that contains `%v`, and one on a strategy whose `strategy` and `fallbackStrategy` are not `HMAC_SHA256_REPLACE`.
- **Keyed hash strategy** ([#105](https://github.com/philterd/phisql/issues/105)). `CONFIGURE HMAC KEY FROM ENV '<name>'` compiles to the policy's `hmac` object (`"key": "env:<name>"`), and `HMAC_SHA256(length=16)` to `HMAC_SHA256_REPLACE` with `hmacLength`. Compiling rejects an `hmacLength` that is not a whole number from 16 to 64, and one on a strategy whose `strategy` and `fallbackStrategy` are not `HMAC_SHA256_REPLACE`.
- **Keyed date shift** ([#101](https://github.com/philterd/phisql/issues/101)). `SHIFT` compiles `key`, `filter` or `classification`, `min_days`, `max_days`, `when_missing`, and `when_ambiguous` into the strategy's `shiftKey` object, writing `filter=SSN` as `"filter": "ssn"`. Compiling rejects `key` with `days`, `months`, `years`, or `random`; both or neither of `filter` and `classification`; a missing or empty `key`; a missing `min_days` or `max_days`, or one less than 1, or `min_days` greater than `max_days`; a `filter` the policy does not redact; and a `classification` no custom identifier in the policy has. The parser accepts `key` as an argument name and `REDACT` as a bare argument value. `Catalog.StrategyArg.phileasField()` can be a dotted name.
- **Warning for an unknown strategy argument** ([#103](https://github.com/philterd/phisql/issues/103)). A strategy argument that is not in the catalog still passes through to the strategy object under its own name, but when that name is not a property of the strategy's schema definition (`baseFilterStrategy`, or the `phileas_strategy_def` the catalog names), compiling adds a warning naming the strategy, the argument, and its line, for example `SHIFT(scope=CONTEXT)`, whose schema property is `replacementScope`. Names are matched case-sensitively. The compiled output and the exit code do not change. `Catalog.getStrategyDef` and `Catalog.strategyDefs` return the schema definition of a strategy.

### Fixed

- **`REDACT` without `WITH` redacted nothing** (RFC [#106](https://github.com/philterd/phisql/issues/106)). A `REDACT` without `WITH` now creates each entity's filter with no strategies, which the runtime redacts with the default format; strategies from other statements are unchanged. Compiling rejects `WHERE` without `WITH`, which was dropped, and `REDACT PERSON;`, which compiled to nothing.

## 1.7.0 - 2026-12-01

Implements PhiSQL 1.6.0. Targets policy schema 1.4.0, a new schema version that removes `stateAbbreviation` and `medicalCondition`, limits `config.splitting.method` to the implemented methods, and adds the ZIP code strategies, so some input valid under earlier versions is now rejected. See the repository [release notes](../../RELEASE_NOTES.md) for the migration.

### Added

- **`ZERO_LEADING` and `SAFE_HARBOR` strategies** ([#40](https://github.com/philterd/phisql/issues/40)). `REDACT ZIP_CODE WITH ZERO_LEADING` and `REDACT ZIP_CODE WITH SAFE_HARBOR` compile to a `zipCode` filter with that strategy. On any other target, or in a `tabular` column, either fails with a semantic error (`... is a ZIP code-only strategy ...`). Both are now reserved keywords, so a policy named `safe_harbor` or `zero_leading` no longer parses. See the repository [release notes](../../RELEASE_NOTES.md).
- **`leftoverCheck` in `CONFIGURE REVIEW`** (#86). `CONFIGURE REVIEW (leftoverCheck = (mode = '...', using = '...'))` compiles to `config.review.leftoverCheck`. A `leftoverCheck` that is not a setting list, an unknown key inside it, and a `mode` (`off`, `onRequest`, `always`) or `using` (`broad`, `samePolicy`) value outside its list are compile errors. The check itself runs in the Phileas runtime, not here. See the repository [release notes](../../RELEASE_NOTES.md).
- **`CONFIGURE CSV ( ... )` and `CONFIGURE TABULAR SHEET ( ... )`** (#80). Compile to `config.csv` (`delimiter`, `quote`, `encoding`) and to one entry of the top-level `tabular.sheets` per statement (`worksheet`, `headerRows`, `unlistedColumns`, `unlistedStrategies`, `columns`). `CSV`, `TABULAR`, and `SHEET` are matched as identifiers, so they are not reserved keywords; the parser is regenerated for the identifier-named `CONFIGURE` form's optional second identifier. Column rules are checked after the whole script is compiled, so a `filters` name may refer to an identifier defined later in the script. Invalid sheet entries, column rules, and CSV settings are compile errors. Column redaction happens in the Phileas runtime, not here. See the repository [release notes](../../RELEASE_NOTES.md).
- **`CONFIGURE WORD ( ... )` and `CONFIGURE EXCEL ( ... )`** (#88). Compile to `config.word` (`headersFooters`, `comments`, `trackedChanges`, `hiddenText`, `charts`, `uninspectableObjects`, `removeDocumentProperties`, `highlight`) and `config.excel` (`printHeadersFooters`, `charts`, `formulaCaches`, `pivotCaches`, `uninspectableObjects`, `removeDocumentProperties`). `WORD` and `EXCEL` are matched as identifiers, so they are not reserved keywords. An unknown key, a value outside a setting's list, and a boolean setting that is not `TRUE` or `FALSE` are compile errors. Document redaction happens in the Phileas runtime, not here. See the repository [release notes](../../RELEASE_NOTES.md).
- **`CONFIGURE EMAIL ( ... )`** (#87). Compiles to `config.email`: `headers` (`removeTechnical`, `removeIdentity`, `removeDate`, `removeSubject`), `attachments` (`keep`, `remove`, `redact`; default `remove`), and `inlineImages` (`keep`, `remove`; default `remove`) (#94). `EMAIL` is matched as an identifier, so it is not a reserved keyword. An unknown key, a header setting that is not `TRUE` or `FALSE`, and an `attachments` or `inlineImages` value outside its list are compile errors. Email redaction happens in the Phileas runtime, not here. See the repository [release notes](../../RELEASE_NOTES.md).
- **`CONFIGURE REVIEW (samplingRate = ...)`** (#84). Compiles to `config.review.samplingRate`, the probability that a filter request is selected for human spot review. `REVIEW` is matched as an identifier, so it is not a reserved keyword; any other identifier after `CONFIGURE` is a compile error (`Unknown config block`). A `samplingRate` outside `0.0` to `1.0`, or one that is not a number, is a compile error. Selection happens in the Phileas runtime, not here. See the repository [release notes](../../RELEASE_NOTES.md).

### Changed

- **Targets policy schema `1.4.0`** (#93, #41, #70), which is schema `1.3.0` without `identifiers.stateAbbreviation` and `identifiers.medicalCondition`, and with `config.splitting.method` limited to `newline`, `width`, `characters`, and `character`. `PolicySchema` reports `1.4.0`.
- **`CONFIGURE SPLITTING` checks `method`** ([#70](https://github.com/philterd/phisql/issues/70)). A value other than `newline`, `width`, `characters`, or `character`, including a different case such as `'Newline'`, now fails with a semantic error instead of compiling.
- **Discovery statements are reported instead of skipped silently** (#71). `FIND PII`, `DISCOVER ENTITIES`, `SCAN`, and `SELECT ... FROM findings` are still not compiled, but each one now adds a compile warning that names it and its line (`FIND PII at line 3 was skipped: discovery statements are not compiled to a redaction policy yet.`), which the CLI prints to stderr. A script made only of discovery statements, with or without a `POLICY` declaration, now raises `CompileException` (CLI exit 3) instead of compiling to `{"identifiers": {}}`, which Philter refuses to save.
- **Jackson 3** (#77). The compiler and catalog use Jackson 3 (`tools.jackson.core:jackson-databind` and `tools.jackson.dataformat:jackson-dataformat-yaml` 3.1.8, the release Spring Boot manages) instead of Jackson 2, so a project already on Jackson 3 no longer gets Jackson 2 through phisql. The only `com.fasterxml.jackson` artifact left is `jackson-annotations`, which Jackson 3 itself depends on. The YAML reader moves from SnakeYAML to SnakeYAML Engine. Compiled policy JSON and the `toJsonString()` formatting are unchanged.
- **The `CompileResult` constructors are package-private** (#77). They took a Jackson `ObjectNode`, and only `Compiler` creates a `CompileResult`.

### Removed

- **`STATE_ABBREVIATION` entity type** ([#93](https://github.com/philterd/phisql/issues/93)). `REDACT STATE_ABBREVIATION WITH ...` now fails with a semantic error instead of compiling to a `stateAbbreviation` filter. Phileas for Java matched ordinary English words such as "or" and "in" as state codes. Delete the statement; use `STATE` for full state names, or a custom identifier if codes must be redacted. See the repository [release notes](../../RELEASE_NOTES.md).
- **`MEDICAL_CONDITION` entity type** ([#41](https://github.com/philterd/phisql/issues/41)). `REDACT MEDICAL_CONDITION WITH ...` now fails with a semantic error instead of compiling to a `medicalCondition` filter, which no Phileas runtime implemented. Use `DETECT PHEYE LABELS ('medical condition')`, or a custom dictionary for a fixed list. See the repository [release notes](../../RELEASE_NOTES.md).
- **`CompileResult.policyJson()`** (#77). It returned a Jackson `ObjectNode`, which tied callers to the Jackson version phisql uses. Call `toJsonString()` instead; it returns the same policy as a pretty-printed JSON string. No Jackson type is part of the public API now, so later Jackson upgrades do not affect callers.

## 1.6.0 - 2026-10-21

Implements PhiSQL 1.5.0. Targets policy schema 1.3.0, which gains an optional `leniency` on the phone number filter in place in 1.5.0 (additive and backward-compatible).

### Added

- **`leniency` option on the phone number filter** (philterd/phileas#422). `REDACT PHONE_NUMBER ... OPTIONS (leniency = 'VALID')` compiles to a `phoneNumber` filter with `"leniency": "VALID"`. The value is one of `POSSIBLE` (the default), `VALID`, `STRICT_GROUPING`, or `EXACT_GROUPING`.

The option comes from the bundled schema, with no compiler code change. Matching is implemented in Phileas, not here: a Phileas runtime that does not support `leniency` accepts the policy but matches with `POSSIBLE`. See the repository [release notes](../../RELEASE_NOTES.md) for which runtimes support it.

## 1.5.0 - 2026-10-08

Implements PhiSQL 1.4.0. Targets policy schema 1.3.0, which gains two entity types in place in 1.4.0 (additive and backward-compatible).

### Added

- **`ITIN` entity type** (#59), for the U.S. Individual Taxpayer Identification Number. `REDACT ITIN WITH ...` compiles to an `itin` filter with an `itinFilterStrategies` array; the optional `onlyValidRanges` flag is set through `OPTIONS (onlyValidRanges = TRUE)`.
- **`CANADA_SIN` entity type** (#61), for the Canadian Social Insurance Number. `REDACT CANADA_SIN WITH ...` compiles to a `canadaSin` filter with a `canadaSinFilterStrategies` array; the optional `onlyValidPrefixes` flag is set through `OPTIONS (onlyValidPrefixes = TRUE)`.
- **Compile warnings** (RFC #58). `CompileResult.warnings()` lists problems that do not stop compilation; the CLI prints each to stderr as `warning: ...` and still exits 0. The first warnings flag a `WHERE` that uses `OR` or parentheses, which only phileas-python evaluates today (RFC #15).

The two entity types come from the catalog and the bundled schema, with no compiler code change. Detection is implemented in Phileas, not here: until a Phileas release implements the `itin` and `canadaSin` filters, a policy using them compiles and validates but nothing is detected. See the repository [release notes](../../RELEASE_NOTES.md) for the detection contract.

### Fixed

- **`WHERE CONFIDENCE = n` now compiles to `confidence == n`** (RFC #58), the operator every Phileas runtime evaluates. The old `confidence = n` crashed the Java runtime and was applied unconditionally by .NET. This changes compiled output for existing input; recompile policies that use `WHERE CONFIDENCE =`.

### Changed

- **The bundled schema documents what happens when no strategy's condition is satisfied** (RFC #57). Every `*FilterStrategies` array and both `condition` descriptions state the rule: strategies are evaluated in order and the first with no condition or a satisfied condition is applied; if every strategy has a condition and none is satisfied, the value is left unchanged; with no strategies, the value is redacted. Description text only; validation is unchanged.
- Jackson upgraded from 2.21.5 to 2.21.7.

## 1.4.0 - 2026-09-02

Targets policy schema 1.3.0. **This release breaks existing input**: a document using `REDACT PHYSICIAN_NAME ...` no longer compiles. Read the migration note below before upgrading.

### Added

- **Support for policy schema 1.3.0**, implementing the PhiSQL 1.3.0 language surface: the removal of `PHYSICIAN_NAME`, the renamed `zipCodeFilterStrategies`, and the optional top-level `metadata` object. See the repository [release notes](../../RELEASE_NOTES.md) for the specification-level detail.
- **`DESCRIPTION` now compiles to `metadata.description`** (#23). The clause on a `POLICY` declaration previously had nowhere to go in the policy JSON, so a caller who wanted to keep the text wrote it somewhere else. It is now written into the compiled policy, so a description survives export, import, and sharing. `CompileResult.description()` still returns it as well, so callers that keep a description elsewhere are unaffected, and a policy without a `DESCRIPTION` clause compiles to the same JSON as before (no empty `metadata` object).

### Changed

- `PolicySchema.getSupportedSchemaVersion()` now returns `1.3.0`, and the bundled schema advances accordingly (`redaction.policy.schema.version`).
- **The zip-code filter now emits `zipCodeFilterStrategies` (plural)** (philterd/phileas#337), matching every other filter and the `1.3.0` schema. The compiler reads the name from the catalog, which also records `zipCodeFilterStrategy` as a deprecated alias an engine must still accept.
- **`Catalog.EntityType` gained a fourth component**, `List<String> phileasStrategiesFieldAliases`, holding earlier names for the strategies array that an engine must still read. Code that constructs the record directly needs the extra argument; code that only reads the accessors is unaffected.

### Removed

- **`PHYSICIAN_NAME` entity type** (RFC #35). `REDACT PHYSICIAN_NAME WITH ...` now fails with a semantic error instead of compiling to a `physicianName` filter, and the compiled JSON no longer carries `identifiers.physicianName` (which schema `1.3.0` rejects). It was the one rules-based entity no conforming implementation could be held to, so it had no portable behavior to preserve.

### Migration

Physician-name detection moves to PhEye (AI/NER), the same path `PERSON` was deferred to in v1.0. Replace

```sql
REDACT PHYSICIAN_NAME WITH REDACT;
```

with

```sql
DETECT PHEYE LABELS ('physician name') WITH REDACT;
```

## 1.3.0 - 2026-07-13

Targets policy schema 1.2.0.

### Added

- **Support for policy schema 1.2.0**, implementing the PhiSQL 1.2.0 language surface: `overlap` on `config.splitting`, filter and strategy `id` labels, `spanDisambiguation` on `config.analysis`, phone `region`, the `MAP_REPLACE` strategy with the top-level `generators` block and `DEFINE GENERATOR` statement, strategy `color`, and the `EIN` entity type. See the repository [release notes](../../RELEASE_NOTES.md) for the specification-level detail.

### Changed

- `PolicySchema.getSupportedSchemaVersion()` now returns `1.2.0`, and the bundled schema advances accordingly (`redaction.policy.schema.version`).
- **`STATIC_REPLACE` now requires its `value` argument.** A `STATIC_REPLACE` strategy written without `value` fails with a semantic error instead of compiling an empty substitution.

### Fixed

- **A `WHERE` clause now compiles to `condition` (singular).** The compiler previously emitted `conditions` (plural), which the schema does not define and the Phileas runtimes ignore, so a `WHERE` clause was silently dropped.

## 1.2.0 - 2026-06-22

Targets policy schema 1.1.0 (unchanged from 1.1.0).

### Changed

- Lowered the Java baseline from 25 to 17. The `ai.philterd:phisql` artifact now compiles to Java 17 bytecode, so it can be embedded in Java 17 and Java 21 runtimes (for example as a transitive dependency of Phileas inside OpenSearch and Elasticsearch plugins) that could not load the previous Java 25 build. There are no API or language changes; consumers on Java 21 or newer are unaffected.

## 1.1.0 - 2026-06-17

Targets policy schema 1.1.0. The Java sources moved from `reference/` to `reference/java/` in this release, alongside the new Python and .NET reference implementations.

### Added

- **Support for policy schema 1.1.0**, implementing the PhiSQL 1.1.0 language surface: the `MODEL` clause for local GLiNER inference in `DETECT PHEYE`, identifier `validator` support through the `OPTIONS(...)` passthrough, and the widened `maskLength`. See the repository [release notes](../../RELEASE_NOTES.md) for the specification-level detail.
- The `validators.yaml` catalog is bundled into the jar as a resource alongside the other catalogs.

### Changed

- `PolicySchema.getSupportedSchemaVersion()` now returns `1.1.0`, and the bundled schema advances accordingly (`redaction.policy.schema.version`).
- **Date-only strategies are now enforced.** The compiler rejects `SHIFT`, `TRUNCATE_TO_YEAR`, and `RELATIVE` applied to any target other than the `DATE` entity, with a clear semantic error. `REDACT SSN WITH SHIFT(days=30)` previously compiled and now fails.

## 1.0.0 - 2026-06-01

First stable release of the Java reference parser and compiler, targeting policy schema 1.0.0.

### Added

- **`ai.philterd:phisql` published to Maven Central**, with attached sources and javadoc jars and GPG signing via the `sign` profile.
- **PhiSQL parser and compiler.** Parses PhiSQL (an ANTLR4 grammar generated from `spec/v1.0/grammar/PhiSQL.g4` at build time) and compiles it to Phileas JSON, driven by the specification catalog YAML files, which are bundled inside the jar as resources.
- **`PolicySchema` API.** Exposes the canonical redaction policy schema bundled in the jar (`getSupportedSchemaVersion()`, `getSchema()`), so dependents read the schema without checking out this repository.
- **Targets policy schema 1.0.0**, implementing the frozen PhiSQL 1.0 language surface. See the repository [release notes](../../RELEASE_NOTES.md) for the specification-level detail.
