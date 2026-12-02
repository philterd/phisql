# Release Notes

All notable changes to the PhiSQL specification are documented here: the language, grammar, redaction policy schema, catalog, examples, and conformance suite. Release notes for the reference implementations live alongside each one, under `reference/<language>/`.

As of v1.0.0 this project follows [Semantic Versioning](https://semver.org/): additive, backward-compatible changes bump the minor version, and changes that break existing PhiSQL or Phileas JSON require a new major version.

## [Unreleased]

### Changed

- **The strategy catalog describes the argument passthrough** ([#103](https://github.com/philterd/phisql/issues/103)). `strategies.yaml` now says that an argument not in `args` passes through under its own name, and that a compiler warns when that name is not a property of the strategy's schema definition. The reference compilers add the warning; no output changes.

## [1.6.0] - 2026-12-01

A new redaction policy schema, `1.4.0`, with healthcare identifiers (`NPI`, `DEA_NUMBER`, `MBI`, `HEALTH_PLAN_MEMBER_ID`, `DEVICE_IDENTIFIER`, `MEDICAL_RECORD_NUMBER`), review sampling and the leftover check, email, Word, RTF, and Excel options, column rules for CSV and `.xlsx`, and the ZIP code strategies `ZERO_LEADING` and `SAFE_HARBOR`.

**This release breaks existing input**, by maintainer decision on the `1.x` line:

- The `STATE_ABBREVIATION` ([#93](https://github.com/philterd/phisql/issues/93)) and `MEDICAL_CONDITION` ([#41](https://github.com/philterd/phisql/issues/41)) entity types are removed. A `.phisql` file using either no longer compiles, and a Phileas JSON policy containing `identifiers.stateAbbreviation` or `identifiers.medicalCondition` no longer validates against schema `1.4.0`.
- `config.splitting.method` accepts only `newline`, `width`, `characters`, and `character`, in lowercase ([#70](https://github.com/philterd/phisql/issues/70)).
- `ZERO_LEADING` and `SAFE_HARBOR` are reserved keywords ([#40](https://github.com/philterd/phisql/issues/40)), so a policy named `safe_harbor` or `zero_leading` no longer parses.

Schema `1.3.0` stays published, so a policy written against it keeps validating against it. Read the migration note below before upgrading.

### Removed

- **`STATE_ABBREVIATION` entity type** ([#93](https://github.com/philterd/phisql/issues/93)). Removed from the catalog (`spec/v1.0/catalog/entity-types.yaml`, where it is now listed under `removed:`), and `stateAbbreviation` / `filterStateAbbreviation` (with `stateAbbreviationFilterStrategies`) are absent from the new schema `1.4.0`. Phileas for Java matched each two-letter code case-insensitively as a whole word, so ordinary English words such as "or", "in", "me", "hi", "ok", "de", "co", and "id" were reported as states. With the leftover check's `using = 'broad'`, which runs every built-in the policy does not enable, nearly every line of English text was reported, so `broad` could not be used as a gate. Phileas for .NET matches uppercase only, which still reports "IN", "OR", and "ME" in all-caps headings, titles, and form labels. A state on its own is not an identifier the toolkit needs to find: HIPAA Safe Harbor removes geographic subdivisions *smaller* than a state (45 CFR 164.514(b)(2)(i)(B)), and the identifying parts of an address (`STREET_ADDRESS`, `CITY`, `ZIP_CODE`) have their own entity types. `STATE` (full state names) remains. The accept case `accept/entities/state-abbreviation` is replaced by `reject/semantic/state-abbreviation-removed`, which pins the compile-time rejection.
- **`MEDICAL_CONDITION` entity type** ([#41](https://github.com/philterd/phisql/issues/41)). Removed from the catalog (listed under `removed:`), and `medicalCondition` / `filterMedicalCondition` (with `medicalConditionFilterStrategies`) are absent from schema `1.4.0`. No runtime implemented it: Phileas for Java modeled the filter but never constructed it, so a policy using it redacted nothing (philterd/phileas#376), and Phileas for Python and .NET had no filter. The schema described it as PhEye detection with one label fixed, which `DETECT PHEYE LABELS ('medical condition')` already expresses. The accept case `accept/entities/medical-condition` is replaced by `reject/semantic/medical-condition-removed`.

### Added

- **`NPI`, `DEA_NUMBER`, and `MBI` entity types.** First-class identifiers for three U.S. healthcare identifiers: the National Provider Identifier, the DEA registration number, and the Medicare Beneficiary Identifier. Adds `npi`, `deaNumber`, and `mbi` identifiers and `filterNpi`, `filterDeaNumber`, and `filterMbi` definitions to schema `1.3.0` (edited in place, additive and backward-compatible) and `NPI`, `DEA_NUMBER`, and `MBI` rows to the entity-types catalog, so `REDACT NPI WITH ...` compiles to an `npi` filter with an `npiFilterStrategies` array, and likewise for the other two. None of the three has options, so no grammar change was required.
- **`spec/v1.3.0/examples/clinical-identifiers`** example pair (`.phisql` and compiled `.json`), and the `accept/entities/npi`, `accept/entities/dea-number`, and `accept/entities/mbi` conformance cases.
- **`HEALTH_PLAN_MEMBER_ID` and `DEVICE_IDENTIFIER` entity types, with cue word options** ([#78](https://github.com/philterd/phisql/issues/78)). The two HIPAA Safe Harbor identifiers that had no filter: health plan beneficiary and member IDs (item (I)) and device identifiers and serial numbers (item (M)) of 45 CFR 164.514(b)(2)(i). Adds a shared `cueWordFilterProperties` definition (`patterns`, `cueWords`, `defaultCueWords`), `healthPlanMemberId` and `deviceIdentifier` identifiers, and `filterHealthPlanMemberId` and `filterDeviceIdentifier` definitions to schema `1.3.0` (edited in place, additive and backward-compatible), and `HEALTH_PLAN_MEMBER_ID` and `DEVICE_IDENTIFIER` rows to the entity-types catalog. `patterns` replaces the filter's default pattern, `cueWords` adds to its default cue words, and `defaultCueWords = false` is only valid with at least one cue word. The options go through the existing `OPTIONS` passthrough, so no grammar change was required.
- **`spec/v1.3.0/examples/member-and-device-ids`** example pair, and the `accept/entities/health-plan-member-id` and `accept/entities/device-identifier` conformance cases.
- **Review sampling rate** ([#84](https://github.com/philterd/phisql/issues/84)). An optional `config.review.samplingRate` in schema `1.3.0` (edited in place, additive and backward-compatible): a number from `0.0` to `1.0`, default `0.0`, giving the probability that a filter request is selected for human spot review regardless of what was detected. Written `CONFIGURE REVIEW (samplingRate = 0.10)`. `REVIEW` is matched as an identifier, not a reserved keyword: the grammar gains a `CONFIGURE <identifier> ( ... )` form, the compilers accept only `REVIEW` (case-insensitive) there, and any other name is a compile error (`Unknown config block`). A `samplingRate` outside `0.0` to `1.0`, or one that is not a number, is a compile error. The catalog documents the setting in `policy.yaml` under `review_sampling`.
- **`spec/v1.3.0/examples/review-sampling`** example pair, the `accept/configure/review` conformance case, and the `reject/semantic/review-sampling-rate-out-of-range` and `reject/semantic/unknown-config-block` cases.
- **Leftover check** ([#86](https://github.com/philterd/phisql/issues/86)). An optional `config.review.leftoverCheck` in schema `1.3.0` (edited in place, additive and backward-compatible): after a request is redacted, the runtime runs detection again over the redacted output and reports anything still detectable. `mode` is `off` (default), `onRequest`, or `always`; `using` is `broad` (default) or `samePolicy`. Written `CONFIGURE REVIEW (leftoverCheck = (mode = 'always', using = 'broad'))`, with no grammar change. A `leftoverCheck` that is not a setting list, an unknown key inside it, and a `mode` or `using` value outside its list are compile errors. The catalog documents the setting and the runtime contract in `policy.yaml` under `leftover_check`.
- **`spec/v1.3.0/examples/leftover-check`** example pair, the `accept/configure/review-leftover-check` conformance case, and the `reject/semantic/leftover-check-unknown-setting`, `leftover-check-bad-mode`, and `leftover-check-bad-using` cases.
- **Email options** ([#87](https://github.com/philterd/phisql/issues/87)). An optional `config.email` in schema `1.3.0` (edited in place, additive and backward-compatible) controlling how email messages (`.eml`, and Outlook `.msg` written out as `.eml`) are redacted beyond their text: `headers.removeTechnical` (default `true`), `headers.removeIdentity` (default `true`), `headers.removeDate` (default `false`), `headers.removeSubject` (default `false`), `attachments` (`keep`, `remove`, `redact`; default `remove`), and `inlineImages` (`keep`, `remove`; default `remove`). Attachments and inline images default to `remove`, the strictest option of each, so a policy that says nothing about them does not return content nobody inspected; `keep` returns them uninspected and unredacted, and must be chosen explicitly ([#94](https://github.com/philterd/phisql/issues/94)). Written `CONFIGURE EMAIL (headers = (removeDate = TRUE), attachments = 'redact')`. `EMAIL` is matched as an identifier, not a reserved keyword, through the same `CONFIGURE <identifier> ( ... )` form as `REVIEW`. An unknown key, a header setting that is not `TRUE` or `FALSE`, and an `attachments` or `inlineImages` value outside its list are compile errors. The catalog documents the setting, the exact header groups, and the runtime contract in `policy.yaml` under `email`.
- **`spec/v1.3.0/examples/email-release`** example pair, the `accept/configure/email` and `accept/configure/email-defaults` conformance cases, and the `reject/semantic/email-unknown-setting`, `email-unknown-header-setting`, `email-header-not-boolean`, `email-bad-attachments`, and `email-bad-inline-images` cases.
- **Word, RTF, and Excel options** ([#88](https://github.com/philterd/phisql/issues/88)). Optional `config.word` (`.docx` and `.rtf`) and `config.excel` (`.xlsx`) in schema `1.3.0` (edited in place, additive and backward-compatible) controlling the parts of a document outside its body text. `config.word`: `headersFooters` (`redact`, `keep`; default `redact`), `comments` (`remove`, `redact`; default `remove`), `trackedChanges` (`accept`, `redact`; default `accept`), `hiddenText` (`remove`, `redact`; default `remove`), `charts` (`redact`, `keep`; default `redact`), `uninspectableObjects` (`remove`, `keep`; default `remove`), `removeDocumentProperties` (default `true`), and `highlight` (default `false`). `config.excel`: `printHeadersFooters`, `charts`, `formulaCaches`, and `pivotCaches` (each `redact`, `keep`; default `redact`), `uninspectableObjects` (`remove`, `keep`; default `remove`), and `removeDocumentProperties` (default `true`). The defaults are Philter Desktop's, which remove rather than redact wherever both are possible. Written `CONFIGURE WORD (comments = 'redact', trackedChanges = 'redact')` and `CONFIGURE EXCEL (formulaCaches = 'keep')`. `WORD` and `EXCEL` are matched as identifiers, not reserved keywords, through the same `CONFIGURE <identifier> ( ... )` form as `REVIEW`. An unknown key, a value outside a setting's list, and a `removeDocumentProperties` or `highlight` that is not `TRUE` or `FALSE` are compile errors. The catalog documents both blocks, the always-cleared authorship fields, and the RTF mapping in `policy.yaml` under `word` and `excel`.
- **`spec/v1.3.0/examples/office-production`** example pair, the `accept/configure/word-excel` conformance case, and the `reject/semantic/word-unknown-setting`, `word-bad-tracked-changes`, `word-highlight-not-boolean`, `excel-unknown-setting`, `excel-bad-formula-caches`, and `excel-properties-not-boolean` cases.
- **Column rules for CSV and `.xlsx`** ([#80](https://github.com/philterd/phisql/issues/80)). An optional top-level `tabular` section in schema `1.3.0` (edited in place, additive and backward-compatible) that sets rules per column: `tabular.sheets` is a list of sheet entries, each with an optional `worksheet` (matched case-insensitively; absent means every worksheet without its own entry, and a CSV), `headerRows` (default `1`), `unlistedColumns` (`identifiers`, `ignore`, `redact`; default `identifiers`), `unlistedStrategies` (only with `unlistedColumns = 'redact'`; default a single `REDACT`), and `columns`. A column rule picks its column by exactly one of `header` or `index` (from 1) and has an `action`: `redact` replaces every data cell with `strategies` and runs no detection, `ignore` leaves the column unchanged, and `filter` scans each cell with only the `filters` named, which are keys of `identifiers`. Column strategies are filter strategies without a `condition` (new `columnStrategy` definition). Also an optional `config.csv` with `delimiter` (default `,`), `quote` (default `"`), and `encoding` (default `UTF-8`). Written `CONFIGURE CSV ( ... )` and `CONFIGURE TABULAR SHEET ( ... )`, one statement per sheet entry. `CSV`, `TABULAR`, and `SHEET` are matched as identifiers, not reserved keywords: the identifier-named `CONFIGURE` form takes an optional second identifier, so the grammar changes but reserves no word. The compilers reject, among others, an unknown key, two entries for one worksheet or two without one, a column rule with both or neither of `header` and `index`, a `header` when `headerRows` is `0`, two rules for one header or index, `strategies` or `filters` on the wrong action, a `filters` name not defined in `identifiers`, a strategy with a `condition`, a date-only strategy, and a CSV `delimiter` or `quote` that is not one character or is the same character as the other. When a header rule and an index rule pick the same column, which only the document can show, the column follows the more protective rule (`redact`, then `filter`, then `ignore`); two `filter` rules scan it with the filters of both, and of two `redact` rules the first listed applies. The catalog documents both in `policy.yaml` under `csv` and `tabular`.
- **`spec/v1.3.0/examples/tabular-csv`** and **`tabular-workbook`** example pairs, the `accept/configure/csv` and `accept/configure/tabular-sheet` conformance cases, and the `reject/semantic/csv-unknown-setting`, `csv-bad-delimiter`, `csv-delimiter-equals-quote`, `tabular-unknown-config-block`, `tabular-unknown-sheet-setting`, `tabular-duplicate-worksheet`, `tabular-unlisted-strategies-without-redact`, `tabular-column-header-and-index`, `tabular-column-bad-action`, `tabular-redact-without-strategies`, `tabular-strategies-on-ignore`, `tabular-filter-undefined`, `tabular-strategy-condition`, `tabular-date-only-strategy`, `tabular-header-without-header-rows`, and `tabular-duplicate-column` cases.
- **`MEDICAL_RECORD_NUMBER` entity type** ([#83](https://github.com/philterd/phisql/issues/83)). Medical record numbers, HIPAA Safe Harbor item (H) of 45 CFR 164.514(b)(2)(i). Adds a `medicalRecordNumber` identifier and a `filterMedicalRecordNumber` definition to schema `1.3.0` (edited in place, additive and backward-compatible), built like `filterHealthPlanMemberId` on the shared `cueWordFilterProperties`, and a `MEDICAL_RECORD_NUMBER` row to the entity-types catalog. `patterns`, `cueWords`, and `defaultCueWords` work as they do for the member ID and go through the existing `OPTIONS` passthrough, so no grammar change was required.
- **`spec/v1.3.0/examples/medical-record-numbers`** example pair, and the `accept/entities/medical-record-number` conformance case.
- **`ZERO_LEADING` and `SAFE_HARBOR` strategies for ZIP codes** ([#40](https://github.com/philterd/phisql/issues/40)). Two strategies Phileas for Java already applies to ZIP codes are now part of the specification. `ZERO_LEADING` replaces the first three digits with `000` and keeps the last two, dropping a ZIP+4 extension (`90210` becomes `00010`). `SAFE_HARBOR` applies the HIPAA Safe Harbor rule for ZIP codes (45 CFR 164.514(b)(2)(i)(B)): it replaces the ZIP code with its first three digits (`90210` becomes `902`) when the U.S. Census population of all ZIP codes sharing them is greater than 20,000, and with `000` otherwise. Schema `1.4.0` (edited in place, additive and backward-compatible) adds `$defs.zipCodeFilterStrategy`, which is `baseFilterStrategy` with the two values added to its `strategy` enum, and `filterZipCode`'s `zipCodeFilterStrategies` (and the deprecated `zipCodeFilterStrategy`) now use it, so the schema accepts them on ZIP code filters only, as `dateFilterStrategy` does for date strategies. The catalog marks both `phileas_strategy_def: zipCodeFilterStrategy`, and `REDACT ZIP_CODE WITH SAFE_HARBOR` compiles to a `zipCode` filter with that strategy. The three references reject either one on any other target, and in a `tabular` column, with `<NAME> is a ZIP code-only strategy and cannot be applied to <target>`, as they do date-only strategies.
- **`spec/v1.3.0/examples/zip-safe-harbor`** example pair, the `accept/strategies/zero-leading` and `accept/strategies/safe-harbor` conformance cases, and the `reject/semantic/zip-code-only-strategy`, `zip-code-only-on-identifier`, and `tabular-zip-code-only-strategy` cases.

### Changed

- **Schema version advances to `1.4.0`.** `schema/1.4.0/schema.json` is schema `1.3.0`, including every addition listed above, without `identifiers.stateAbbreviation`, `identifiers.medicalCondition`, `$defs.filterStateAbbreviation`, and `$defs.filterMedicalCondition`, and with `config.splitting.method` limited to four values (below). Schema `1.3.0` stays published and unchanged by these changes, so a policy written against it keeps validating against it; any `1.3.0` policy that uses neither `stateAbbreviation` nor `medicalCondition`, and whose split method is one of the four, also validates against `1.4.0`. Schema `1.4.0` was published at `https://philterd.ai/schemas/redaction-policy/1.4.0/schema.json` on 2026-11-30 with `medicalCondition` still in it and `method` unconstrained. Both changes edited it in place rather than minting another version, by maintainer decision: no PhiSQL or Phileas release had targeted it, a policy setting `medicalCondition` redacted nothing in any runtime, and the Phileas runtimes that split text already refuse a method outside the four. The three references target `1.4.0` (`redaction.policy.schema.version`, `SUPPORTED_SCHEMA_VERSION`, `PolicySchema.SupportedSchemaVersion`), and `validate_spec.py` and `compliance/run.py` validate against it.
- **`config.splitting.method` is limited to the implemented methods** ([#70](https://github.com/philterd/phisql/issues/70)). In schema `1.4.0`, `method` is now an enum of `newline`, `width`, `characters`, and `character` (an alias for `characters`), and its description says what each does. The Java, Python, and .NET compilers reject any other value with a semantic error (`splitting method must be one of newline, width, characters, character`), pinned by the `reject/semantic/splitting-unknown-method` conformance case. A misspelled method used to validate and, before philterd/phileas#448 and philterd/phileas-dotnet#105, made Phileas split by `newline` without saying so; with splitting enabled, those runtimes now refuse it, Java when the policy is loaded and .NET when the first document is filtered, so schema validation and compilation catch it before either. The match is exact, as for `sensitivityLevel`: Phileas for Java and .NET accept the names in any case, so a policy written with `"Newline"` or `"CHARACTERS"` used to work and now fails validation. Phileas for Python does not apply `config.splitting` yet (philterd/phileas-python#72).
- **`truncateLeaveCharacters` declares its default and what happens to a short value** ([#63](https://github.com/philterd/phisql/issues/63)). In `baseFilterStrategy` and `dateFilterStrategy` of schema `1.3.0` (edited in place), it now declares `"default": 4`, the value Phileas uses when the field is absent, and its description says that at most `length - 1` characters are kept, so a value no longer than the setting still has at least one character replaced: with the default, `ABCD` becomes `ABC*` and `AB` becomes `A*`. Phileas for Java (philterd/phileas#418) and .NET follow this rule; Phileas for Python does not yet, and philterd/phileas-python#123 brings it there. Existing policies validate and behave as before.
- **A `parse-only` conformance case passes on exit 0 or exit 3** (#71). The Java, Python, and .NET references now reject a script made only of discovery statements with a compile error instead of compiling it to `{"identifiers": {}}`, a policy Philter refuses to save. A `parse-only` case still fails on a parse error (exit 2), so the suite keeps checking that the discovery verbs parse without requiring an implementation to compile them. The discovery examples `15` to `19` in `spec/v1.0/examples/` now say they need the discovery compiler.

### Fixed

- **`id` on a bounding box** ([#44](https://github.com/philterd/phisql/issues/44)). `boundingBox` now references `abstractFilterProperties` like every other filter definition instead of inlining a copy of it, so it accepts the optional `id` that the copy had been missing since schema `1.2.0`. Its other shared properties are unchanged. Schema `1.3.0` is edited in place, additive and backward-compatible. Adds the `spec/v1.3.0/examples/graphical-box-id` example pair and the `accept/configure/graphical-box-id` conformance case.
- **The `splitting-overlap` example used `method = 'character'`** ([#70](https://github.com/philterd/phisql/issues/70)). It now uses `characters`, the documented name. `character` stays valid as an alias.
- **The `02-hipaa-safe-harbor` example used `TRUNCATE` on dates** (pull request #95). `TRUNCATE` keeps the first four characters, so `03/15/2024` became `03/1` and the month stayed readable. The example and the `hipaa_safe_harbor` snippets in the Java, Python, and .NET READMEs now use `TRUNCATE_TO_YEAR`. The example still keeps the year of a date that indicates an age over 89, which Safe Harbor also requires removing.

### Notes

- **Breaking change in a minor version.** Under the versioning policy in [`CONTRIBUTING.md`](CONTRIBUTING.md) a removal is a major bump; these removals ship on the `1.x` line by maintainer decision, as the `PHYSICIAN_NAME` removal did in `1.3.0`. Losing `stateAbbreviation` reduces over-redaction rather than leaking data: a policy that enabled it redacted ordinary words, and the information it targeted is not an identifier on its own. `medicalCondition` never redacted anything in any runtime.
- **Two new reserved keywords.** `ZERO_LEADING` and `SAFE_HARBOR` are strategy keywords in the grammar, the EBNF, and `spec/v1.0/catalog/keywords.yaml`, so they can no longer be used as a bare name: `POLICY safe_harbor;` now fails to parse. Under [`CONTRIBUTING.md`](CONTRIBUTING.md) reserving a keyword that could have been an identifier is a major change; it ships on the `1.x` line by maintainer decision, as `RELATIVE` and `MODEL` did.
- **`ZERO_LEADING` and `SAFE_HARBOR` are runtime behaviors of Phileas for Java only.** `ZERO_LEADING` has been in Phileas since 1.0.0. `SAFE_HARBOR` is on Phileas `main` (philterd/phileas#487) and not in Phileas 4.5.0. Phileas for Python and .NET implement neither. Phileas for Java lists both as expected gaps in its schema conformance test, which fails once it builds against this schema until the entries are removed; Phileas for .NET's schema conformance test fails until it declares both strategies.
- **A leftover `medicalCondition` key.** Phileas for Java 4.5.0 and later already refuses a policy that sets it, with a message pointing to `pheyes` or a custom dictionary (philterd/phileas#409). Phileas for .NET rejects it once it bundles schema `1.4.0`, since it validates policies before loading them. Phileas for Python ignores it, as before.
- **The runtimes treat a leftover `stateAbbreviation` key differently.** Once each bundles schema `1.4.0`:
  - **Java** deserializes policies with Gson, which ignores unknown keys, and validates against the schema only when asked to (`PolicySchema.validate`). A policy still naming `stateAbbreviation` loads and stops redacting state codes rather than erroring. That is the intended outcome here, unlike for most removals.
  - **.NET** validates a policy against its bundled schema before loading it (`PolicySerializer.DeserializeFromJson`, `validate = true` by default), so such a policy is rejected with a `PolicyValidationException` until the key is removed.
  - **Python** never had a state abbreviation filter. It keeps `identifiers` as a plain dictionary and ignores a key it has no filter for, so nothing changes there.
- **Downstream.** philterd/phileas removes `StateAbbreviationFilter`, the `StateAbbreviation` policy class and `Identifiers` field, the `FilterType` entry, the data generator, and the filter from the `broad` leftover check (`LeftoverChecker`) once it targets schema `1.4.0`; philterd/phileas-dotnet removes its `StateAbbreviationFilter`, strategy, policy class, anonymization service, and `FilterType` entry. philterd/phileas-python needs no change. For `medicalCondition`, philterd/phileas keeps a placeholder `Identifiers` field only to refuse the key, which its schema conformance test flags once it targets schema `1.4.0`, and philterd/phileas-dotnet can drop its unused `FilterType.MedicalCondition` entry. Phinder's default policy, Philter Scope's policy suggestions, Philter's policy documentation, the Redaction Policy Editor's bundled schema, and the schemas published on philterd.ai are updated in their own repositories.
- Detection is a Phileas runtime behavior (philterd/phileas#456). The contract is:
  - **NPI.** Ten digits beginning with 1 or 2, the digits CMS issues NPIs with. Every match must pass the NPI check digit: the Luhn check digit of the number with the `80840` prefix (CMS, "Requirements for National Provider Identifier (NPI) and NPI Check Digit"). `1234567893` is an NPI; `1234567897`, which passes the plain Luhn check, is not.
  - **DEA number.** Two letters, or a letter and `9` for a registrant identified by a business name, followed by seven digits. The last digit of the sum of the first, third, and fifth digits plus twice the sum of the second, fourth, and sixth digits must equal the seventh digit (`AB1234563`).
  - **MBI.** Eleven characters in the format CMS publishes ("Understanding the Medicare Beneficiary Identifier (MBI) Format"): a digit from 1 to 9, then letters in the 2nd, 5th, 8th, and 9th positions, a letter or digit in the 3rd and 6th, and digits in the rest, never using S, L, O, I, B, or Z. Written unformatted or in the card's grouping (`1EG4-TE5-MK73`). The MBI has no check digit.
- A Phileas build that bundles this schema fails its schema conformance test until it implements the three filters, so the schema change and the Phileas implementation must ship together.
- Detection of `HEALTH_PLAN_MEMBER_ID` and `DEVICE_IDENTIFIER` is a Phileas runtime behavior (philterd/phileas#515). The contract is:
  - **Cue words.** Matched case-insensitively as whole words, a multi-word cue word as a phrase, and may be followed by punctuation such as `:` or `#`. A cue-matched value only counts when a cue word comes within `windowSize` tokens before it; a cue word after the value doesn't count. The cue word itself is not redacted.
  - **Health plan member ID.** Default pattern: 6 to 20 letters, digits, and hyphens, with at least one digit. Default cue words: `member ID`, `member #`, `member number`, `subscriber ID`, `subscriber #`, `subscriber number`, `beneficiary ID`, `Medicaid ID`, `insurance ID`. Span type `health-plan-member-id`.
  - **Device identifier.** Three forms, all with span type `device-identifier`:
    - A GS1 UDI in its human-readable form, with no cue word: `(01)` and a 14-digit GTIN whose GS1 mod-10 check digit is valid, with any `(11)` or `(17)` date, `(10)` lot, and `(21)` serial that follow it in the same span. `(01)00812345000016(17)270128(21)SN0042` is one device identifier; with the GTIN `00812345000017` it is none.
    - A HIBCC UDI, with no cue word: `+`, a four-character labeler code starting with a letter, the product number and a one-digit unit of measure, and a mod-43 check character over everything before it. `+H123ABC01C` is a device identifier; `+H123ABC01D` is not.
    - A serial number after a cue word. Default pattern: 4 to 20 letters, digits, and hyphens, with at least one digit. Default cue words: `serial number`, `serial no.`, `serial #`, `S/N`, `SN`, `device ID`. `patterns` replaces this pattern; the UDI checks always apply.
  - **Overlaps.** An `MBI`, `SSN`, `NPI`, phone number, or date span takes priority over an overlapping cue-matched member ID or serial number. Where values that filters of different types found after cue words overlap, the value takes the type whose cue word is nearest before it, whatever the filters' `priority`, so in `Member ID ABC12345 Serial No: SN-998877` the second value is a serial number. Only the cue words of filters in the policy count (philterd/phileas#538). The rule covers every filter that uses cue words, not only these two.
  - The `patterns` get the same load-time check and match timeout as the identifier filter's `pattern`. ISBT 128 (ICCBBA) UDIs are not detected.
- A Phileas build that bundles this schema fails its schema conformance test until it implements both filters, so this change and philterd/phileas#515 must ship together.
- Review sampling is a Phileas runtime behavior (philterd/phileas#536, philterd/phileas-python#131, philterd/phileas-dotnet#215; philterd/philter#217 surfaces it to API callers). The contract is:
  - **Selection.** Per request and stateless: a request is selected when a value drawn uniformly from [0, 1) is below `samplingRate`. The draw happens once per request, even when splitting filters the input in chunks. No count is kept per policy or shared between nodes, so the achieved rate converges on the configured one but is not exact for small volumes.
  - **Output.** Selection never changes the redacted output. The runtime reports it on the filter result as `reviewSampled`, so filter and explain results both carry it. How a server surfaces it (a response header, an audit record) is outside this spec.
  - Because `config` has `additionalProperties: false`, a runtime embedding the schema from before this change rejects a policy that sets `config.review`.
- Detection of `MEDICAL_RECORD_NUMBER` is a Phileas runtime behavior (philterd/phileas#508, philterd/phileas-python#133, philterd/phileas-dotnet#217). The contract is:
  - **Cue words.** The same rules as the health plan member ID: matched case-insensitively as whole words, a multi-word cue word as a phrase, and may be followed by punctuation such as `:` or `#`. A value only counts when a cue word comes within `windowSize` tokens before it. The cue word itself is not redacted.
  - **Default pattern.** 6 to 12 letters, digits, and hyphens, with at least one digit.
  - **Default cue words.** `MRN`, `MR #`, `med rec #`, `medical record #`, `medical record no.`, `medical record number`, `chart #`, `chart number`. In these, a `#` may follow the word with no space and a trailing `.` may be left out, so `MR#`, `MRN:`, and `Medical Record No:` are cues too. `patient ID` is not a default cue word, because some systems use it for other IDs; a policy can add it with `cueWords`.
  - **Span type.** `medical-record-number`.
  - **Overlaps.** An `MBI`, `SSN`, `NPI`, phone number, or date span takes priority over an overlapping medical record number, the same as for a member ID. Against a member ID or serial number it follows the nearest cue word rule above, so in `Member ID ABC12345 MRN: 00482913` the second value is a medical record number.
  - The `patterns` get the same load-time check and match timeout as the identifier filter's `pattern`.
- A Phileas build that bundles this schema fails its schema conformance test until it implements the filter, so this change and philterd/phileas#508 must ship together.
- The leftover check is a Phileas runtime behavior (philterd/phileas#539, philterd/phileas-python#136, philterd/phileas-dotnet#219; philterd/philter#218 surfaces it to API callers). The contract is:
  - **`broad`** runs every filter the policy defines, including custom identifiers, dictionaries, and PhEye filters, configured as written, plus every other built-in identifier at its defaults except the `firstName` and `surname` dictionaries, which match common words at their defaults and run only as the policy defines them. It is always a superset of `samePolicy`. This differs from Philter Desktop's own check, which runs only the built-ins at their defaults.
  - **Exclusions.** The values the redaction inserted and values on the policy's top-level ignore lists (`ignored`, `ignoredPatterns`) are not findings. Nothing else suppresses one: the policy's filters run with their per-filter ignore lists stripped, and strategy conditions do not hide a value.
  - **Split input.** Findings are what a scan of the reassembled output would give; a runtime that scans in pieces overlaps them so a value spanning a boundary is found.
  - **Output.** The check never changes the redacted output. The filter result reports whether it was performed (and why not: `notRequested` when the policy's mode did not call for it, `unreadableOutput` for an output with no readable text, never zero findings, or `checkFailed` for a check that failed with an error, in which case the redacted output is returned as it would be without the check), the number of findings, and each finding's type, position, and confidence. Findings in the result do not carry the matched text; a runtime library may return it in-process when the calling application asks, and a server never puts it in headers, logs, or audit records.
  - How a server surfaces the result, how a caller requests an `onRequest` check, and whether findings also select the request for review are outside this spec.
  - Because `review` has `additionalProperties: false`, a runtime embedding the schema from before this change rejects a policy that sets `config.review.leftoverCheck`.
- Email redaction is a Phileas runtime behavior (philterd/phileas#540, philterd/phileas-dotnet#220; philterd/phileas-python#137 only accepts the setting, since Phileas for Python has no email support). The contract is:
  - **Headers.** Technical: `Received`, `Return-Path`, `Message-ID`, `User-Agent`, `X-Mailer`, `X-MimeOLE`, `DKIM-Signature`, `Authentication-Results`, `Received-SPF`, `Autocrypt`, and every header beginning `X-` or `ARC-`. Identity: `Bcc`, `Reply-To`, `Sender`, `Delivered-To`, `Disposition-Notification-To`, `Return-Receipt-To`, and every header beginning `Resent-`. Header names match case-insensitively. Removing a header removes the field entirely; removed headers are not scanned, and kept headers outside the redacted set are kept as they are.
  - **Always redacted.** `Subject` and `Thread-Topic`, the copy of the subject Outlook and Exchange add (unless removed: `removeSubject` removes both), `From`, `To`, `Cc`, `Keywords`, `Comments`, and every text body part, by the policy's identifiers. HTML bodies are redacted as markup, so values in attributes such as `mailto:` links are covered.
  - **Attachments.** Under `redact`, an attachment the runtime cannot redact (an image, an archive, a legacy `.doc`) is removed and reported, not kept. The filename of an attachment that is removed or redacted, and of a forwarded message, is redacted by the policy's identifiers, since it can name a person: a redacted attachment or forwarded message keeps its redacted filename, and the report and the leftover check name a removed or redacted attachment by it. An attachment or inline image kept uninspected keeps its filename and is reported by it.
  - **Nested, signed, and encrypted messages.** A `message/rfc822` part is processed recursively with the same settings. A signed message is redacted and its signature part dropped, and the drop is reported. An encrypted message is refused with an error.
  - **Output.** A `.msg` input is written out as `.eml`. The runtime reports every attachment or inline image kept without being inspected and every attachment removed because it could not be redacted, and every dropped signature. The leftover check (#86) covers redacted attachments as part of the message's own result, each finding naming its attachment, and lists as unchecked a redacted attachment whose output has no readable text or whose own check failed.
  - Resource limits (message size, attachment count, nesting depth) stay in each server's settings.
  - Because `config` has `additionalProperties: false`, a runtime embedding the schema from before this change rejects a policy that sets `config.email`.
- Word, RTF, and Excel handling is a Phileas runtime behavior (philterd/phileas#541 and philterd/phileas#542, philterd/phileas-dotnet#221 and philterd/phileas-dotnet#222; philterd/phileas-python#138 only accepts the settings). The contract is:
  - **Always redacted.** Body text, footnotes, and endnotes in Word; cell text and comments (legacy notes and threaded comments) in Excel. Embedded Word and Excel documents are redacted in place with the same policy, whatever `uninspectableObjects` says.
  - **Authorship.** Author names and the authorship properties (`dc:creator`, `cp:lastModifiedBy`, `Company`, `Manager`, comment and revision authors, `word/people.xml`, Excel persons) are always cleared (philterd/phileas#522). No setting turns this off; `removeDocumentProperties = FALSE` clears only these fields and never keeps authorship.
  - **RTF.** Each `config.word` setting applies where RTF has the corresponding part (`\header`/`\footer`, `\annotation`, `\revised`/`\deleted`, `\v`, `\object`, `\info`). `charts` and `highlight` are ignored for RTF.
  - **Uninspected objects.** Under `uninspectableObjects = 'keep'` the runtime reports each object kept without being inspected.
  - Word and Excel redaction has not shipped in a Phileas or Philter release, so these defaults, which differ from Phileas (Java)'s current in-place handling of comments, tracked changes, and hidden text, change no released output.
  - Because `config` has `additionalProperties: false`, a runtime embedding the schema from before this change rejects a policy that sets `config.word` or `config.excel`.
- Column rules are a Phileas runtime behavior (philterd/phileas#523 for CSV; philterd/phileas#311 and philterd/phileas#319). The contract is:
  - **Sheet selection.** An `.xlsx` worksheet follows the entry that names it, or else the entry without a worksheet, if there is one. A CSV is one unnamed sheet, so only the entry without a worksheet applies to it, and `config.csv` has no effect on `.xlsx`.
  - **Headers.** Header rows are never redacted. A rule's `header` is matched against the last header row's displayed text, trimmed: a formula by its result, rich text as plain text, and a merged cell by its top-left value. When several columns share the header, the rule applies to every one of them. A header that matches no column is a warning, not an error.
  - **Processing.** Each column is handled by its own rule, all in one pass over the cells. A `redact` rule never runs detection, and `%t` in its `redactionFormat` expands to `full-column`. With an empty `identifiers` and the default `unlistedColumns`, only columns with a rule are changed.
  - **Overrides.** Per-request options that pick columns (`OoxmlRedactionOptions.worksheet` and `fullyRedactedColumns`, and interactive column pickers) override the policy's rules for that request.
  - **Unsupported runtimes.** A runtime that does not implement `tabular` must reject a policy that sets it rather than ignore it, since ignoring it would leave columns unredacted without warning. A runtime that validates policies against the schema from before this change rejects such a policy already; one that loads policies without schema validation must reject `tabular` explicitly.

### Migration

Delete each `REDACT STATE_ABBREVIATION ...` statement, and remove `identifiers.stateAbbreviation` from Phileas JSON policies. To redact full state names, use `STATE`:

```sql
REDACT STATE WITH REDACT;
```

If two-letter state codes really must be redacted, define a custom identifier with a pattern suited to the documents. For example, this one redacts an uppercase code only where it sits between a comma and a ZIP code, as in `Denver, CO 80202`:

```sql
DEFINE IDENTIFIER 'state-code' MATCHING ',\s+([A-Z]{2})\s+\d{5}\b' GROUP 1 CASE SENSITIVE WITH REDACT;
```

Replace each `REDACT MEDICAL_CONDITION ...` statement, and remove `identifiers.medicalCondition` from Phileas JSON policies. The statement never redacted anything, so a replacement adds detection the policy did not have before; check its output on your own documents. To detect medical conditions with a PhEye model that has such a label:

```sql
DETECT PHEYE LABELS ('medical condition') WITH REDACT;
```

In Phileas for Java, a PhEye label other than a person label is typed `other`, so a `%t` redaction format renders `{{{REDACTED-other}}}` (philterd/phileas#246). For a fixed list of conditions, use a custom dictionary:

```sql
DEFINE DICTIONARY 'conditions' TERMS ('diabetes', 'asthma', 'hypertension') WITH REDACT;
```

Rename a policy named `safe_harbor` or `zero_leading` (in any case), and update its file name to match, since both words are now reserved keywords.

For the split method ([#70](https://github.com/philterd/phisql/issues/70)), write `config.splitting.method` in lowercase, as one of `newline`, `width`, `characters`, or `character`. Any other value, including one Phileas for Java or .NET accepted because it matches in any case, now fails to compile and fails schema validation.

## [1.5.0] - 2026-10-21

A `leniency` option on the phone number filter. Additive and backward-compatible. The redaction policy schema stays at `1.3.0`. The option was added in place, so schema `1.3.0` as of this release is a superset of schema `1.3.0` as of spec `1.4.0`: every policy valid against the earlier one is still valid, and `phoneNumber` filters may now also set `leniency`.

### Added

- **`leniency` option on the phone number filter.** `filterPhoneNumber` in schema `1.3.0` (edited in place, additive and backward-compatible) gains an optional `leniency` string, one of `POSSIBLE`, `VALID`, `STRICT_GROUPING`, or `EXACT_GROUPING` (default `POSSIBLE`), selecting the libphonenumber leniency the runtime matches with. `VALID` drops candidates that are only possible for a region, such as short numeric identifiers or years. It is set through the existing filter `OPTIONS` passthrough (`OPTIONS (leniency = 'VALID')`), like `region`, so no grammar change was required. Phileas runtime support: philterd/phileas#423. Example `phone-leniency`.
- **`spec/v1.3.0/examples/phone-leniency`** example pair (`.phisql` and compiled `.json`).

### Notes

- Leniency is applied by the Phileas runtime, not by PhiSQL. The Java runtime supports it from philterd/phileas#423. phileas-python (philterd/phileas-python#111) and phileas-dotnet (philterd/phileas-dotnet#180) do not support it yet: they accept a policy that sets `leniency`, because it is valid against the schema, but they match with `POSSIBLE` regardless of its value.

## [1.4.0] - 2026-10-08

Two new entity types, `ITIN` and `CANADA_SIN`, and fixes to how strategy conditions compile and are documented. Additive and backward-compatible, with one exception called out below: `WHERE CONFIDENCE = n` now compiles to `confidence == n`, so recompile policies that use it. The redaction policy schema stays at `1.3.0`. The new entity types and the description changes were made in place, so schema `1.3.0` as of this release is a superset of schema `1.3.0` as tagged at `1.3.0`: every policy valid against the earlier one is still valid, and policies may now also use `itin` and `canadaSin`.

### Added

- **`ITIN` entity type** (RFC #59). A new first-class identifier for the U.S. Individual Taxpayer Identification Number, which has the SSN's shape (`9XX-XX-XXXX`) but always begins with 9. Adds an `itin` identifier and a `filterItin` definition to schema `1.3.0` (edited in place, additive and backward-compatible) and an `ITIN` row to the entity-types catalog, so `REDACT ITIN WITH ...` compiles to an `itin` filter with an `itinFilterStrategies` array. `filterItin` carries an optional `onlyValidRanges` boolean (default `false`) that, when true, keeps only ITINs whose fourth and fifth digits fall in the ranges the IRS issues. It is set through the existing filter `OPTIONS` passthrough (`OPTIONS (onlyValidRanges = TRUE)`), like `ein.onlyValidPrefixes`, so no grammar change was required. Example `itin`.
- **`spec/v1.3.0/examples/itin`** example pair (`.phisql` and compiled `.json`), and the `accept/entities/itin` conformance case.
- **`CANADA_SIN` entity type** (RFC #61). A new first-class identifier for the Canadian Social Insurance Number, so a SIN can be detected without writing a pattern for a custom identifier. Adds a `canadaSin` identifier and a `filterCanadaSin` definition to schema `1.3.0` (edited in place, additive and backward-compatible) and a `CANADA_SIN` row to the entity-types catalog, so `REDACT CANADA_SIN WITH ...` compiles to a `canadaSin` filter with a `canadaSinFilterStrategies` array. `filterCanadaSin` carries an optional `onlyValidPrefixes` boolean (default `false`) that, when true, drops values beginning with 0 or 8. It is set through the existing filter `OPTIONS` passthrough, like `ein.onlyValidPrefixes`, so no grammar change was required. Example `canada-sin`.
- **`spec/v1.3.0/examples/canada-sin`** example pair (`.phisql` and compiled `.json`), and the `accept/entities/canada-sin` conformance case.
- **`spec/v1.3.0/examples/confidence-equals`** example pair (`.phisql` and compiled `.json`).
- **Defect-fix rule in CONTRIBUTING.** A change to compiled output for existing valid input may ship within the current major version when the old output fails or misbehaves in a supported runtime and the new output means the same everywhere the old one worked.

### Fixed

- **The `04-frbp-9037` example used `TRUNCATE` on dates** (pull request #47). `TRUNCATE` keeps a set number of characters at one end of the value; it does not reduce a date to its year. The example now uses `TRUNCATE_TO_YEAR`, and the catalog's `TRUNCATE` description, which said "dates to year only", is corrected. The example still truncates every date, not only birth dates, until #49 lets PhiSQL express `token is birthdate`.
- **Three examples left some values unredacted under the no-match rule** (RFC #57). `03-pci-dss-scope-reduction`, `component-ids`, and `confidence-equals` each gated every strategy on a confidence condition, so a match outside the conditions was left unchanged; in the PCI DSS example that meant a card number at or below the 0.85 threshold kept all its digits. Each now ends with a statement that has no `WHERE`. The PCI DSS example's description also claimed full CVV redaction, which the policy never did (there is no CVV entity type); the claim is removed.
- **The generated Predicates page named the compiled field `conditions`.** It is `condition`, as compiled since 1.2.0. The Predicates and Clauses pages now also state the no-match rule (RFC #57), and that `OR` and parentheses are evaluated only by phileas-python today.
- **`WHERE CONFIDENCE = n` now compiles to `confidence == n`** (RFC #58). The compilers emitted `confidence = n`, which the Phileas condition grammar does not define: the Java runtime exhausted the heap trying to parse it (philterd/phileas#402), and .NET applied the strategy to every span regardless of confidence (philterd/phileas-dotnet#136). Python accepted both, so `==` changes nothing there. **This changes compiled output for existing input**: recompile any policy that uses `WHERE CONFIDENCE =`. It ships within v1.x under the defect-fix rule added to CONTRIBUTING. The `CONFIDENCE` entry in `predicates.yaml` records the mapping as `phileas_ops`, and the conformance cases `accept/predicates/confidence-eq` and `confidence-paren` now expect `==`. Example `confidence-equals`.
- **The schema's `condition` description documents `and` as the joiner** (RFC #58). It said conditions are joined with `&&`, which no Phileas runtime evaluates; `and`, which the compilers emit, works in all three. Description text only, edited in place in schema `1.3.0`.

### Changed

- **The schema documents what happens when no strategy's condition is satisfied** (RFC #57). Each `*FilterStrategies` array and both `condition` descriptions in schema `1.3.0` (edited in place, description text only) now state the rule: strategies are evaluated in order and the first with no condition or a satisfied condition is applied; if every strategy has a condition and none is satisfied, the value is left unchanged; if no strategies are given, the value is redacted with the default format. The descriptions recommend ending with a strategy that has no condition when every detected value must be transformed. This is the behavior of phileas (Java) and phileas-python, and of phileas-dotnet from philterd/phileas-dotnet#145; earlier .NET releases redacted the unmatched value. PhiSQL output does not change, but a policy whose `WHERE` clauses cover only some values leaves the rest as they are.
- **The reference compilers warn when a `WHERE` uses `OR` or parentheses** (RFC #58). Only phileas-python evaluates them today; the Java and .NET runtimes do not support them yet (RFC #15). The warning does not change the output or the exit code, and is removed once #15 is implemented. It is a reference-compiler behavior, not a conformance requirement.

### Notes

- ITIN detection is a Phileas runtime behavior (philterd/phileas#403, with the Python and .NET ports in philterd/phileas-python#98 and philterd/phileas-dotnet#144). The contract is:
  - **Format.** Nine digits beginning with 9, in the same forms the SSN filter accepts: hyphenated (`912-70-1234`), single-space separated (`912 70 1234`), or unformatted (`912701234`).
  - **No overlap with SSN.** The SSN filter never reports an SSN-shaped value (`NNN-NN-NNNN`, in any of those forms) beginning with 9, so a value is never reported as both `ssn` and `itin`.
  - **`onlyValidRanges`.** When true, a match is kept only if its fourth and fifth digits are in 50-65, 70-88, 90-92, or 94-99 (IRS Publication 4757; IRM 3.21.263, which also states that 89 and 93 are reserved for other programs). The default is `false`, because a range list that lags the IRS would silently drop real numbers.
  - **ATINs.** Adoption Taxpayer Identification Numbers (`9XX-93-XXXX`, IRM 3.13.40) are reported as `itin` in the default mode, so they are detected rather than missed. With `onlyValidRanges` true they are dropped, since 93 is outside the ITIN ranges.
- Canadian SIN detection is a Phileas runtime behavior (philterd/phileas#416, with the Python and .NET ports in philterd/phileas-python#101 and philterd/phileas-dotnet#157; conformance cases in philterd/phileas-conformance#4). The contract is:
  - **Format.** Nine digits, unformatted (`046454286`) or in three groups of three separated by a hyphen or a single space (`046-454-286`, `046 454 286`), with the same separator, line-wrap, and boundary handling as the SSN filter. Span type `canada-sin`.
  - **Luhn.** Every match must pass the mod-10 Luhn check. There is no option to turn it off.
  - **Temporary residents.** SINs beginning with 9, which the Social Insurance Number Regulations (SOR/2013-82) require for temporary residents, are detected like any other.
  - **`onlyValidPrefixes`.** When true, a value beginning with 0 or 8 is not detected. Neither is issued as a personal SIN, and 8 is used for CRA business numbers, whose nine-digit root also passes Luhn. This rests on secondary sources (python-stdnum, Wikipedia), not an official Government of Canada statement, so it is opt-in: in the default mode business numbers are detected as SINs, which is a known false positive.
  - **Contextual terms.** English and French: `sin`, `social insurance`, `nas`, `assurance sociale`.
  - **Overlap with SSN.** Policies that detect SINs are not expected to also enable the SSN filter. If both are enabled, the existing span disambiguation applies, with no SIN-specific rule. Hyphenated forms never collide (`NNN-NN-NNNN` and `NNN-NNN-NNN`).
- The Java Phileas build (philterd/phileas) fails its `SchemaConformanceTest` once it bundles this schema, until it implements the `itin` and `canadaSin` filters, so the phisql release and the Phileas implementation must ship together. The Python and .NET ports have no identifier conformance check against the schema.

## [1.3.0] - 2026-09-02

Removal of the `PHYSICIAN_NAME` entity type. **This breaks existing input**: a `.phisql` file using `REDACT PHYSICIAN_NAME ...` no longer compiles, and a Phileas JSON policy containing `identifiers.physicianName` no longer validates against schema `1.3.0` (`$defs.identifiers` sets `"additionalProperties": false`, so the key is rejected rather than ignored). Read the migration note below before upgrading.

### Removed

- **`PHYSICIAN_NAME` entity type** (RFC #35). Removed from the catalog (`spec/v1.0/catalog/entity-types.yaml`), and `physicianName` / `filterPhysicianName` (with `physicianNameFilterStrategies`) removed from schema `1.3.0`. It was the one rules-based entity no conforming implementation could be held to: Java Phileas implemented it as a heuristic (an n-gram scan keyed on pre-nominals such as `Dr.` and post-nominals such as `MD`, with a letter-ratio check), phileas-python had no reference to it, and phileas-dotnet carried only an unused `FilterType` entry. There was no specified detection behavior to conform to, so a policy author writing `REDACT PHYSICIAN_NAME WITH MASK;` got redaction on one runtime and silence on the others, with no error to say so. The accept case `accept/entities/physician-name` is replaced by `reject/semantic/physician-name-removed`, which pins the compile-time rejection.

### Added

- **`zipCodeFilterStrategies` on `filterZipCode`** (philterd/phileas#337). The zip-code filter was the only one whose strategies key was singular; every other filter uses the plural, so a policy that followed the convention was rejected by the schema and silently ignored by Phileas, producing a zip-code filter with no strategies. The plural is now the canonical name. `zipCodeFilterStrategy` is kept and marked `deprecated`, so policies written against `1.2.0` and earlier keep validating.

- **Optional top-level `metadata` object** (#23). A policy can now carry descriptive information about itself: `metadata.description` is defined as a string, and additional properties are allowed so the object can grow (author, timestamps, labels) without a breaking schema change. Nothing in `metadata` affects detection or redaction; an engine reads and writes it unchanged. It exists so a tool's policy description travels with the policy through export, import, and sharing instead of living in that tool's own storage. The rest of the policy root stays strict, so a misspelled key is still rejected.

- **`DESCRIPTION` now compiles to `metadata.description`.** The clause on a `POLICY` declaration previously had nowhere to go in the policy JSON, because the schema had no description field: the compiler returned the text on `CompileResult` and a caller who wanted to keep it wrote a sibling `<basename>.md`. It is now written into the policy itself, so a description survives export, import, and sharing. `CompileResult.description` is unchanged, so callers that keep a description elsewhere keep working. All three references emit it; the compiled JSON for a policy without a `DESCRIPTION` clause is unchanged (no empty `metadata` object). The four `spec/v1.0/examples` policies that declare a description now carry it in their expected JSON.

### Changed

- **Schema version advances to `1.3.0`.** The three references target it (`redaction.policy.schema.version`, `SUPPORTED_SCHEMA_VERSION`, `PolicySchema.SupportedSchemaVersion`), and `validate_spec.py` and the conformance accept-case check (`compliance/run.py`) validate against it. Schema `1.2.0` stays published, so existing policies keep validating against the version they were written for.
- **`02-hipaa-safe-harbor` no longer uses `PHYSICIAN_NAME`.** Its physician-name clause is now `DETECT PHEYE LABELS ('physician name') WITH RANDOM_REPLACE;`.

### Migration

Physician-name detection is not lost. It moves to PhEye (AI/NER), the same path `PERSON` was deferred to in v1.0. Replace

```sql
REDACT PHYSICIAN_NAME WITH REDACT;
```

with

```sql
DETECT PHEYE LABELS ('physician name') WITH REDACT;
```

See the new example `pheye-physician-name` (`spec/v1.3.0/examples/`).

### Notes

- **Breaking change in a minor version.** Under the versioning policy in [`CONTRIBUTING.md`](CONTRIBUTING.md) a removal is a major bump; this removal ships on the `1.x` line by maintainer decision, on the grounds that the removed entity was never honored by two of the three runtimes and so had no portable behavior to break.
- **Phileas degrades silently, not loudly.** Policy JSON is deserialized with Gson, which ignores unknown keys, and Phileas does not schema-validate at load time. A policy still naming `physicianName` therefore loads and simply stops redacting physician names rather than erroring. That is the main risk in this change, and the reason it is called out here and in the Phileas release notes (philterd/phileas#339).
- **Downstream.** philterd/phileas removes `PhysicianNameFilter`, `PhysicianNameFilterStrategy`, the `PhysicianName` policy class, the `Identifiers.physicianName` field, and the `FilterType` entry once it targets schema `1.3.0`; phileas-dotnet drops its unused `FilterType` entry.

## [1.2.0] - 2026-07-13

Overlapping split chunks. A splitting policy can now share a window of characters between adjacent chunks so an entity that straddles a chunk boundary is still detected instead of being missed by both chunks. Additive and backward-compatible: every 1.1.0 policy and compiled Phileas JSON remains valid and unchanged in meaning, and the default `overlap` of `0` preserves the existing non-overlapping behavior.

### Added

- **`overlap` on `config.splitting`** (RFC #19). Optional integer (characters, default `0`) in schema `1.2.0`: each split chunk includes the trailing `overlap` characters of the previous one, so an entity straddling a chunk boundary is still detected. Set via `CONFIGURE SPLITTING (... overlap = 200)`. Example `splitting-overlap`.
- **`id` on filters** (RFC #18). Optional non-PII `string` on the shared filter base (`abstractFilterProperties`), so any filter can be named in logs and diagnostics without printing content. Opaque to redaction. Set via `OPTIONS (id = '...')`. Example `component-ids`.
- **`spanDisambiguation` on `config.analysis`** (RFC #20). Optional boolean (default `true`); set `false` to skip span disambiguation (the context-vector step resolving ambiguous spans such as SSN vs. phone) for lower per-document cost. Set via `CONFIGURE ANALYSIS (spanDisambiguation = FALSE)`. Example `span-disambiguation`.
- **`region` on the phone number filter** (RFC #22). Optional ISO 3166-1 alpha-2 string or array (default `"US"`) on `filterPhoneNumber`, giving the default region(s) for phone numbers written without a `"+"` country code. Set via `OPTIONS (region = 'GB')` or `OPTIONS (region = ['US', 'GB'])`. Example `phone-region`.
- **Strategy `id` is now a plain label** (RFC #18). The existing `id` on `baseFilterStrategy` and `dateFilterStrategy` is redefined from an auto-generated UUID (`format: uuid` dropped) to an optional operator-assigned non-PII label. Still a `string`; output unchanged.
- **`MAP_REPLACE` strategy** (RFC #30). Replaces a detected value with one from a lookup table (`mappings` inline and/or `mappingFiles`) for consistent pseudonyms; a value not in the table falls to an optional `generator` then `fallbackStrategy` (default `REDACT`), so nothing is left in the clear. Added to the `strategy` enum with a `MAP_REPLACE` keyword. Usage: `WITH MAP_REPLACE(mappings = ('Smith' = 'Jones'), fallbackStrategy = 'REDACT')`. Example `map-replace`.
- **Top-level `generators` block and `DEFINE GENERATOR` statement** (RFC #30). A named, reusable generator (a local model endpoint, `type: "ollama"`, required `timeoutMs`) referenced by a `MAP_REPLACE` strategy's `generator` argument to replace a value absent from the table. Syntax: `DEFINE GENERATOR '<name>' TYPE '<type>' OPTIONS ( ... )`. Example `generator-fallback`.
- **`color` on filter strategies** (RFC #31). Optional string on `baseFilterStrategy` and `dateFilterStrategy` setting the PDF/image redaction bar color for a strategy's spans; resolves per span to the strategy `color`, then `config.pdf.redactionColor`, then black. Accepts a named color (`black`, `white`, `red`, `orange`, `yellow`, `green`, `blue`, `gray`) or 6-digit `#RRGGBB`; unrecognized values render black. No effect on text redaction. Usage: `WITH REDACT(color = 'red')`. Example `pdf-strategy-color`.
- **`EIN` entity type** (RFC #33). A first-class identifier for the U.S. Employer Identification Number (federal tax ID, `NN-NNNNNNN`). Adds `ein`/`filterEin` to schema `1.2.0` and an `EIN` catalog row, so `REDACT EIN WITH ...` compiles to an `ein` filter. Optional `onlyValidPrefixes` (default `false`) restricts matches to IRS-issued prefixes; set via `OPTIONS (onlyValidPrefixes = TRUE)`. Example `ein`.

### Changed

- **Schema version advances to `1.2.0`.** The three references target it (`redaction.policy.schema.version`, `SUPPORTED_SCHEMA_VERSION`, `PolicySchema.SupportedSchemaVersion`), and `validate_spec.py` and the conformance accept-case check (`compliance/run.py`) validate against it.
- **`namedArg` accepts the `GENERATOR` and `TYPE` keyword tokens** as argument names (in addition to `ID`), so `MAP_REPLACE`'s `generator` and `type` arguments can be written unquoted, e.g. `WITH MAP_REPLACE(generator = 'namer')`.
- **The two existing color fields document the shared color set** (RFC #31). `config.pdf.redactionColor` and `graphical.boundingBoxes[].color` now state the same named-color set, 6-digit hex form, and black fallback as the strategy `color`. Description-only.
- **`STATIC_REPLACE` now enforces its required `value` argument** (RFC #8). `STATIC_REPLACE` without `value` now fails with a semantic error instead of compiling an empty substitution; a conformance correction pinned by `reject/semantic/static-replace-missing-value`.

### Fixed

- **A `WHERE` clause now compiles to `condition` (singular)** (issue #21). The compiler previously emitted `conditions` (plural), which the schema does not define and the Phileas runtimes ignore, so a `WHERE` clause was silently dropped. Fixed across all three references, the catalog, and every affected fixture. (Remaining `OR`/parenthesis gaps tracked in #21.)

### Notes

- **No dedicated clauses.** `overlap`, `spanDisambiguation`, phone `region`, and both filter and strategy `id` have no dedicated PhiSQL syntax; each is set through the generic `CONFIGURE (...)` / `OPTIONS (...)` / strategy-argument passthrough, with value types inferred from the literal.
- **Runtime behavior lives in Phileas**, identically across the Java, Python, and .NET ports. The schema declares intent; these are implemented separately:
  - Chunk overlap: emitting overlapping chunks and de-duplicating spans at the seam.
  - `spanDisambiguation`: disambiguation runs only when the global feature is enabled and the policy has not set it `false`; a policy can turn it off but not force it on.
  - Phone `region`: used as libphonenumber's default region, scanning once per region for the array form. Multiple regions raise false positives, so a leniency option may follow.
  - EIN detection (matching `NN-NNNNNNN`, SSN disambiguation, `onlyValidPrefixes` against the IRS prefix set): philterd/phileas#325, ports philterd/phileas-dotnet#64 and philterd/phileas-python#53.
  - `color` rendering (bar color, named-set/hex to RGB, black fallback; shared with `config.pdf.redactionColor` and `graphical.boundingBoxes[].color`): philterd/phileas#324, ports philterd/phileas-dotnet#63 and philterd/phileas-python#52.
  - `MAP_REPLACE` / `generators`: map precedence (inline `mappings` over `mappingFiles`), case handling, generator call, `timeoutMs` and terminal `fallbackStrategy`, treating generator output as untrusted, and caching. The compiler enforces unique generator names (`reject/semantic/duplicate-generator`) but does not validate `endpoint`, `model`, or that a referenced generator exists.
- **Warnings.** Do not place PII in an `id` (the schema does not enforce `id` uniqueness). A generator must target an endpoint inside the deployment boundary; keep secrets out of the policy.

## [1.1.0] - 2026-06-17

Local, on-device inference for `DETECT PHEYE`. A policy can now point PhEye at a local GLiNER model for fully offline redaction, with no remote PhEye service. Additive and backward-compatible: every 1.0.0 policy and compiled Phileas JSON remains valid and unchanged in meaning.

### Added

- **Local GLiNER inference for `DETECT PHEYE`** (RFC #14). A new optional `MODEL '<path>'` clause points PhEye at a local GLiNER model directory (the ONNX model, the SentencePiece tokenizer, and the GLiNER config) instead of, or in addition to, a remote `ENDPOINT`. When `MODEL` is set, detection runs on-device, and `LABELS` is the GLiNER detection prompt. The target model is the GLiNER-based Philterd PII model exported to ONNX. Example `pheye-local-model`.
- **Schema `1.1.0`** (`schema/1.1.0/schema.json`). `phEyeConfiguration` gains two optional properties:
  - `modelPath`: filesystem path to the local GLiNER model directory.
  - `threshold`: minimum span confidence for the local model to return a detection (number, default `0.5`).
- **`MODEL` reserved keyword**, added to the grammar, the EBNF, and `spec/v1.0/catalog/keywords.yaml`.
- **`spec/v1.1.0/examples/pheye-local-model`** example pair (`.phisql` and compiled `.json`).
- **Identifier checksum and structural validation** (RFC #17). The custom `identifier` filter (`filterIdentifier`) gains an optional `validator` property in schema `1.1.0`: a named built-in validator (a `validatorName` string, or `{name, params}`) that a regex match must pass to be kept. This lets a generic regex identifier reject format-valid but checksum-invalid values (a SIN that fails Luhn, a CPF with bad check digits) without a dedicated per-identifier filter and without embedding executable code in a policy.
- **`spec/v1.0/catalog/validators.yaml`**: the source-of-truth catalog for the validator vocabulary (`luhn`, `mod11`, `mod97`, `mod23-letter`, `aba`, `verhoeff`, `damm`, `es-cif`, `de-steuerid`, `de-personalausweis`, `bic-structural`). The schema's `validatorName` enum is kept in sync with it.
- **`spec/v1.1.0/examples/identifier-validator`** example pair (`.phisql` and compiled `.json`), showing both the string and `{name, params}` validator forms set through the `OPTIONS(...)` passthrough.
- **`maskLength` accepts a number** (RFC #13). In schema `1.1.0` the `MASK` strategy's `maskLength` is widened from `"string"` to `["string", "integer"]`, matching its own description ("can also be a number for fixed-length masking") and the strategy catalog (`mask_length: integer`). `REDACT SSN WITH MASK(mask_length = 4)` already compiled to `"maskLength": 4`, which silently violated the schema; that output is now valid, unchanged. Backward-compatible (it only relaxes a constraint). The frozen `schema/1.0.0` is left untouched; the fix lands in the current `1.1.0`.

### Changed

- The current schema version advances to `1.1.0`, and the language recognizes the `MODEL` clause.
- The `validators.yaml` catalog is added alongside the other catalogs as part of the spec source of truth.
- The conformance runner (`compliance/run.py`) now validates accept-case output against the current schema version (`1.1.0`) rather than the frozen `1.0.0`. The `mask-char-length` case is no longer schema-exempt (RFC #13).
- `validate_spec.py` now cross-checks that each strategy argument's catalog `type` is compatible with the schema `type` of the `phileas_field` it maps to, so a catalog/schema type contradiction (RFC #13, `maskLength`) cannot recur silently.
- **Date-only strategies are now enforced** (RFC #9). `SHIFT`, `TRUNCATE_TO_YEAR`, and `RELATIVE` applied to any target other than the `DATE` entity (another entity, a custom identifier, a dictionary, a section, or PhEye) are a semantic error. This is a conformance correction, not a new feature: the catalog already classifies these as `dateFilterStrategy` ("DATE entities only"); the language was simply lenient. `REDACT SSN WITH SHIFT(days=30)` previously compiled and now fails. Covered by the `reject/semantic/date-only-strategy` conformance case; the matching "Known underspecified areas" note is removed.

### Notes

- `threshold` is schema-only in 1.1: there is no PhiSQL clause for it, so a policy relies on the default or filters detections with `WHERE CONFIDENCE`. Only `MODEL` is expressible in the language.
- The date-only enforcement rejects existing `.phisql` that applied one of these strategies to a non-`DATE` target. Such policies never produced a meaningful redaction (the Phileas runtime would not apply the strategy), so the practical blast radius is small; this is why it lands as a conformance correction in 1.1 rather than a major bump. Existing Phileas JSON policies are unaffected.
- `validator` has no dedicated PhiSQL clause, but like any identifier-filter property it is expressible through the generic `OPTIONS(...)` passthrough, for example `DEFINE IDENTIFIER '...' MATCHING '...' WITH <strategy> OPTIONS (validator = 'luhn')`, which compiles to the `validator` property. A dedicated clause (for example `VALIDATE WITH`) is optional sugar deferred to a later RFC. An unknown validator name is a policy error and must not be silently ignored.

## [1.0.0] - 2026-06-01

First stable release. The PhiSQL language and the redaction policy schema are versioned at 1.0.

### Added

- **First stable release of PhiSQL.** The v1.0 grammar and semantics are frozen; conforming implementations may now claim conformance to v1.0.
- **The canonical redaction policy schema (`schema/1.0.0/schema.json`) now lives in this repository** as the source of truth that PhiSQL compiles to and Phileas executes against.
- **Full schema coverage.** PhiSQL now exposes every identifier type, strategy, and top-level policy block in the schema except `PERSON` (deferred while the Phileas `pheyes` configuration surface settles). The new constructs:
  - **`RELATIVE`** date strategy (DATE entities only), alongside the existing `SHIFT` and `TRUNCATE_TO_YEAR`. Example `21-date-relative`.
  - **`DEFINE DICTIONARY '<classification>' TERMS ('a', 'b') [FUZZY [SENSITIVITY <auto|off|low|medium|high>]] [CAPITALIZED] WITH <strategy>`**: custom term-list filters, compiling to `identifiers.dictionaries[]`. Example `22-custom-dictionary`.
  - **`DEFINE SECTION START '<regex>' END '<regex>' WITH <strategy>`**: redact a block bounded by start/end patterns, compiling to `identifiers.sections[]`. Example `23-section-redaction`.
  - **`CONFIGURE SPLITTING | PDF | POSTFILTERS | ANALYSIS ( key = value, ... )`**: the global `config` blocks, with the value's JSON type inferred from the literal. Example `24-config-settings`.
  - **`CONFIGURE GRAPHICAL BOX ( x = ..., y = ..., w = ..., h = ..., [page = ...], [color = '...'] )`**: fixed bounding boxes for image/PDF redaction, compiling to `graphical.boundingBoxes[]`. Example `25-graphical-boundingbox`.
- **Field-level completeness.** Every leaf property of every filter, strategy, and config object (scalar, array, or nested object) is now expressible:
  - **`OPTIONS ( key = value, ... )`**: an optional trailing clause on `REDACT`, `DEIDENTIFY`, `DEFINE IDENTIFIER/DICTIONARY/SECTION`, `DETECT PHEYE`, and scope-less `IGNORE` that sets arbitrary leaf properties on the filter object the statement produces (`priority`, `windowSize`, `enabled`, `ignoredFiles`, entity-specific validation flags like `onlyValidCreditCardNumbers`, etc.). Example `26-filter-options`.
  - **Recursive setting values**: a setting value may be a scalar, a nested object `( k = v, ... )`, or an array `[ ... ]`, so any schema structure is expressible, including arrays of objects (`ignoredPatterns`), map objects (`thresholds`), and nested config (`phEyeConfiguration`). A key that collides with a reserved word is quoted (e.g. `'pattern'`). Example `28-nested-options`.
  - **Strategy argument passthrough**: a strategy argument the catalog does not list is no longer rejected; it passes through to the Phileas JSON by its schema property name, so any strategy field (`salt`, `condition`, `truncateDirection`, `anonymizationCandidates`, `futureDates`, ...) is settable. Catalogued arguments are still validated and aliased. Example `27-strategy-params`.
- **Coverage checks** in `scripts/validate_spec.py`: check 5 asserts the reverse of check 2 at the type/strategy/block level, and check 6 descends to every individual leaf property of every policy-bearing object. Each schema field must be exposed by PhiSQL or recorded as a deliberate, reasoned deferral; the build fails if the schema gains a feature PhiSQL neither exposes nor defers, and stale deferrals are flagged.
- `CONFIGURE CRYPTO KEY FROM ENV '<name>'` and `CONFIGURE FPE KEY FROM ENV '<name>' TWEAK FROM ENV '<name>'` statements for supplying the policy-level secrets required by the `ENCRYPT` (`CRYPTO_REPLACE`) and `FPE_ENCRYPT` (`FPE_ENCRYPT_REPLACE`) strategies, which previously had no way to be configured in PhiSQL. Secrets are referenced by environment-variable name only (never inlined) and compile to the Phileas `crypto`/`fpe` blocks using the `env:` prefix (e.g. `"crypto": { "key": "env:CRYPTO_KEY" }`). Example `20-crypto-encryption`.
- **Discovery query verbs.** Three scan verbs and one query verb were added to the grammar:
  - `FIND PII IN '<uri>' [WHERE <predicate>]`
  - `DISCOVER ENTITIES IN '<uri>' [WHERE <predicate>]`
  - `SCAN IN '<uri>' [WHERE <predicate>]`
  - `SELECT <projection> FROM <findings-ref> [WHERE ...] [GROUP BY ...] [LIMIT n]`
  These compile to a separate discovery-query JSON shape (not Phileas JSON). Conforming discovery engines such as Phinder consume the discovery-query JSON.
- **`IN '<uri>'` clause** in discovery statements, accepting URIs from the schemes declared in `spec/v1.0/catalog/sources.yaml` (S3, GCS, Azure Blob, local filesystem, PostgreSQL, MySQL, Snowflake, BigQuery).
- **Discovery WHERE predicates** over finding-row columns. Supported forms: `<column> IN ('a', 'b')`, `<column> <op> <literal>`, and `AND`/`OR`/parenthesization.
- **SELECT projection surface**: column references, `*`, and aggregates (`COUNT`, `AVG`, `SUM`, `MIN`, `MAX`).
- **`spec/v1.0/catalog/findings.yaml`** documenting the canonical findings table schema (columns, types, filterable subset, groupable subset). Sets `phinder` as the default namespace for the unqualified `findings` reference.
- **`spec/v1.0/catalog/sources.yaml`** listing the URI schemes recognized in the `IN` clause. Engines that do not support a scheme must reject statements with a clear error rather than silently no-op.
- **Reserved keywords** added: `FIND`, `PII`, `DISCOVER`, `ENTITIES`, `SCAN`, `IN`, `SELECT`, `FROM`, `BY`, `LIMIT`, `COUNT`, `AVG`, `SUM`, `MIN`, `MAX`. These reservations ship as part of the frozen 1.0.0 surface.
- **Five discovery examples** under `spec/v1.0/examples/` covering S3, GCS, Azure Blob, local filesystem, and a `SELECT ... GROUP BY` over the findings store (`15-find-pii-s3`, `16-discover-entities-gcs`, `17-scan-azure-blob`, `18-find-pii-local-filesystem`, `19-select-findings-groupby`).
- **`columnRef` accepts `CONFIDENCE`** in addition to `ID`, because `CONFIDENCE` is reserved by the redaction predicate but is a valid findings-table column.
- **Validator check** added: `scripts/validate_spec.py` now walks discovery example JSONs and verifies every column referenced resolves against `findings.yaml`. Catalog well-formedness covers `findings.yaml` and `sources.yaml`.

### Changed

- The five discovery examples are parsed but not yet compiled; a discovery compiler will land in a follow-up, and the set shrinks as it ships.

### Notes

- The RFC process described in `CONTRIBUTING.md` was intentionally skipped for the discovery additions while the project is still finding its shape. Substantial future grammar changes are expected to go through an RFC.

### Added (earlier 1.0.0 development)

- Date-shifting strategies `SHIFT` and `TRUNCATE_TO_YEAR` (DATE entities only). `SHIFT` accepts `days`, `months`, `years`, and `random` arguments, mapping to `shiftDays`/`shiftMonths`/`shiftYears`/`shiftRandom` on the Phileas `dateFilterStrategy`. Example `12-date-shift`.
- `DEFINE IDENTIFIER '<classification>' MATCHING '<regex>' [GROUP n] [CASE SENSITIVE | CASE INSENSITIVE] WITH <strategy>` statement for declaring custom regex identifiers inline (previously only referenceable via `IDENTIFIER('name')`, with no way to supply a pattern). Compiles to an entry in the Phileas `identifiers.identifiers` array. Example `13-custom-identifier`.
- `DETECT PHEYE [LABELS (...)] [ENDPOINT '<url>'] WITH <strategy>` statement for AI/NER detection via PhEye. Compiles to an entry in the Phileas `identifiers.pheyes` array with `phEyeFilterStrategies` and an optional `phEyeConfiguration` (`labels`, `endpoint`). This is the supported way to redact `PERSON` (which the catalog defers as a bare entity because it requires a PhEye block). Example `14-pheye-person-detection`.
- Catalog field `phileas_strategy_def` on strategy entries, declaring which Phileas schema `$def` a strategy validates against (defaults to `baseFilterStrategy`; date-only strategies use `dateFilterStrategy`). `scripts/validate_spec.py` now resolves each strategy against its declared def so date-specific strategies and arguments validate correctly.
- Five additional spec examples (06-10) exercising multi-strategy entities, format-preserving encryption, multiple confidence bands, policy-wide ignore patterns, and named strategy arguments.
- `spec/v1.0/catalog/policy.yaml` defining the relationship between PhiSQL `POLICY` declarations and Phileas filenames: the filename basename is canonical, `POLICY` is optional, and when present the declared name must match the basename after hyphen/underscore normalization.
- Spec example `11-policy-wide-ignore-terms` covering scope-less `IGNORE TERMS`.
- RFC process and contribution guidelines: `CONTRIBUTING.md` at the repo root, `.github/RFC_TEMPLATE.md` for new proposals, and `rfcs/` directory for the historical record.
- RFC 0001 (`rfcs/0001-scope-less-ignore-terms.md`): worked example RFC documenting the scope-less `IGNORE TERMS` change end to end, for use as a reference by future authors.

### Changed

- Repository renamed from `philterd/phisql-spec` to `philterd/phisql` to reflect that it now contains both the specification and the reference implementations.
- Restructured the v0.1 spec into machine-readable artifacts: ANTLR4 grammar (`PhiSQL.g4`), EBNF grammar (`PhiSQL.ebnf`), and YAML catalog files for entity types, strategies, keywords, and predicates. The previous prose `SPEC.md` has been removed; the artifacts are now the spec.
- The validator (`scripts/validate_spec.py`) now runs three checks on every push and PR: catalog well-formedness, catalog references resolving against the canonical Phileas schema, and example JSON validating against the same schema.
- Grammar: the `literal` production now accepts a bare identifier (`ID`) in addition to string, numeric, and boolean literals. This is required for enum-typed strategy arguments such as `scope=document`. Bare identifiers must correspond to enum values declared in `strategies.yaml` for the relevant argument.

### Fixed

- Scope-less `IGNORE TERMS (...)` (without a `FOR <entity>` clause) now compiles to the top-level `ignored` array in the Phileas schema instead of raising a compile error. The top-level `ignored` array uses the `{terms: [...]}` object shape per `$defs.ignored` in the Phileas schema.
- `BITCOIN_ADDRESS` strategies field name corrected to `bitcoinFilterStrategies` (the catalog validator caught the discrepancy with the Phileas schema).

## [v0.1-draft] - 2026-05-28

### Added

- Initial draft of the PhiSQL specification.
- Redaction subset: `POLICY`, `REDACT`, `DEIDENTIFY`, `IGNORE` statements.
- Grammar in EBNF.
- Entity type mapping aligned 1:1 with the Phileas JSON policy schema (`$defs.identifiers.properties`).
- Filter strategy mapping aligned 1:1 with `baseFilterStrategy.strategy` enum.
- Predicate support for `CONFIDENCE` comparisons in `WHERE` clauses.
- Custom identifier references via `IDENTIFIER('name')`.
- Five worked examples with side-by-side PhiSQL source and compiled Phileas JSON.
- Relationship to Phileas policy schema documented: Phileas JSON is canonical; PhiSQL compiles to it; no proprietary extensions.

### Status

- Draft. Grammar and semantics may change before v1.0.
- Implementations may track the draft but must not claim conformance until v1.0 is published.
