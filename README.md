# PhiSQL

PhiSQL is the declarative query language for PII privacy operations across the Philterd toolkit. This repository holds two things that change together:

- **The redaction policy schema** ([`schema/`](schema/)): the canonical, versioned JSON Schema for a Phileas redaction policy, published at `https://philterd.ai/schemas/redaction-policy/<version>/schema.json`. PhiSQL compiles to it and Phileas executes it.
- **PhiSQL**: its specification (`spec/`) and reference parsers and compilers (`reference/`).

Adding an entity type or strategy updates the schema, grammar, and catalog in the same pull request, and CI validates every example against the schema.

## Status

> [!IMPORTANT]
> **PhiSQL is still changing.** Minor versions can include breaking changes, listed in the [release notes](RELEASE_NOTES.md). Pin your compiler version, and recompile your policies before you upgrade. Conforming implementations may claim conformance to v1.0.

v1.0 covers the full Phileas redaction policy schema. The discovery verbs (`FIND PII`, `DISCOVER ENTITIES`, `SCAN`, `SELECT`) parse but are not compiled to a policy yet; monitoring and cross-tool verbs are proposed for later versions.

## Repository layout

The spec is the machine-readable artifacts under `spec/`; there is no prose specification. The three reference implementations under `reference/` produce identical Phileas JSON from the same input, and all are driven by the catalog YAML under `spec/v1.0/catalog/`:

- [`reference/java/`](reference/java/): `ai.philterd:phisql`, used by Phileas and Phinder. Its parser is generated from `spec/v1.0/grammar/PhiSQL.g4` at build time.
- [`reference/python/`](reference/python/): the `phisql` package. Its ANTLR-generated parser is committed under `phisql/_generated/`.
- [`reference/dotnet/`](reference/dotnet/): `Philterd.PhiSql`, for .NET 8 and 10. Its ANTLR-generated parser is committed under `PhiSql/Generated/`.

The committed parsers are regenerated with each reference's `scripts/generate_parser.sh`.

## Reference implementation compatibility

Implementation versions are independent of the schema version. Use this table to find the implementation for your target schema.

| Schema version | Java jar (`ai.philterd:phisql`) | Python package (`phisql`) | .NET package (`Philterd.PhiSql`) |
|---|---|---|---|
| 1.0.0 | [1.0.0](https://central.sonatype.com/artifact/ai.philterd/phisql/1.0.0) | not published | not published |
| 1.1.0 | [1.1.0](https://central.sonatype.com/artifact/ai.philterd/phisql/1.1.0) | not published | [1.1.0](https://www.nuget.org/packages/Philterd.PhiSql/1.1.0), [1.1.1](https://www.nuget.org/packages/Philterd.PhiSql/1.1.1) |
| 1.2.0 | [1.3.0](https://central.sonatype.com/artifact/ai.philterd/phisql/1.3.0) | [1.2.0](https://pypi.org/project/phisql/1.2.0/) | [1.2.0](https://www.nuget.org/packages/Philterd.PhiSql/1.2.0) |
| 1.3.0 (as tagged at spec `1.3.0`) | [1.4.0](https://central.sonatype.com/artifact/ai.philterd/phisql/1.4.0) | [1.3.0](https://pypi.org/project/phisql/1.3.0/) | [1.3.0](https://www.nuget.org/packages/Philterd.PhiSql/1.3.0) |
| 1.3.0 (as amended in spec `1.4.0`: adds `itin` and `canadaSin`) | [1.5.0](https://central.sonatype.com/artifact/ai.philterd/phisql/1.5.0) | [1.4.0](https://pypi.org/project/phisql/1.4.0/) | [1.4.0](https://www.nuget.org/packages/Philterd.PhiSql/1.4.0) |
| 1.3.0 (as amended in spec `1.5.0`: adds `phoneNumber.leniency`) | [1.6.0](https://central.sonatype.com/artifact/ai.philterd/phisql/1.6.0) | [1.5.0](https://pypi.org/project/phisql/1.5.0/) | [1.5.0](https://www.nuget.org/packages/Philterd.PhiSql/1.5.0) |
| 1.4.0 (as tagged at spec `1.6.0`) | [1.7.0](https://central.sonatype.com/artifact/ai.philterd/phisql/1.7.0) | [1.6.0](https://pypi.org/project/phisql/1.6.0/) | [1.6.0](https://www.nuget.org/packages/Philterd.PhiSql/1.6.0) |
| 1.4.0 (as amended in spec `1.7.0`: adds `shiftKey`, `HMAC_SHA256_REPLACE`, `hmac`, `hmacLength`, `hmacFormat`, and `tabularColumn.filterType`) | [1.8.0](https://central.sonatype.com/artifact/ai.philterd/phisql/1.8.0) | [1.7.0](https://pypi.org/project/phisql/1.7.0/) | [1.7.0](https://www.nuget.org/packages/Philterd.PhiSql/1.7.0) |
| 1.5.0 (as tagged at spec `1.8.0`) | [1.9.0](https://central.sonatype.com/artifact/ai.philterd/phisql/1.9.0) | [1.8.0](https://pypi.org/project/phisql/1.8.0/) | [1.8.0](https://www.nuget.org/packages/Philterd.PhiSql/1.8.0) |

- The Python package was first published at 1.2.0 and the .NET package at 1.1.0. .NET 1.1.1 adds a .NET 8 target.
- Schema `1.3.0` was extended in place, additively, in spec `1.4.0` and `1.5.0`, so the later implementations accept every policy the earlier ones do.
- Schema `1.4.0` is a new version: it drops `stateAbbreviation` and `medicalCondition` and limits `config.splitting.method`, so a policy valid against `1.3.0` may not validate against it. See the [release notes](RELEASE_NOTES.md) for the migration.
- Schema `1.4.0` was extended in place, additively, in spec `1.7.0`, so the later implementations accept every policy the earlier ones do. Spec `1.8.0` extended it again, also additively, but its implementations bundle schema `1.5.0`.
- Schema `1.5.0` is a new version: it changes how a value is normalized before `HMAC_SHA256_REPLACE` hashes it, so tokens and the offsets of keyed date shifts can change. It also refuses an unknown key on a filter strategy and drops `config.analysis.identification`, so a policy valid against `1.4.0` may not validate against it. See the [release notes](RELEASE_NOTES.md) for the migration.
- Every push to `main` publishes the Java jar as a `-SNAPSHOT` to the [Maven Central snapshot repository](https://central.sonatype.com/repository/maven-snapshots/); see the [Java README](reference/java/README.md#snapshots). Snapshots are mutable and pruned, so pin a release for anything you need to reproduce.

Specification releases are tagged with a bare version (`1.6.0`) and listed on [GitHub Releases](https://github.com/philterd/phisql/releases). Each package release is tagged `phisql-<language>-<version>` (`java`, `python`, or `dotnet`); the early Java `1.0.0` and `1.1.0` releases reused the specification tags.

## Relationship to the redaction policy schema

The [redaction policy schema](https://philterd.ai/schemas/redaction-policy/1.0.0/schema.json) is the canonical execution contract; PhiSQL is an authoring layer that compiles to it.

```
PhiSQL source  ->  Compiler  ->  Phileas JSON policy  ->  Phileas runtime
```

- **The schema leads.** Anything PhiSQL expresses must be representable as Phileas JSON, and PhiSQL has no constructs without a JSON equivalent.
- **The runtime does not change.** Phileas executes the JSON schema it already understands.
- **The policy library stays in JSON.** [`philterd/pii-redaction-policies`](https://github.com/philterd/pii-redaction-policies) is the source of truth for distributable policies.
- **Backward compatible by default.** The exception is an accepted RFC that removes a construct no runtime can honor, which ships with a migration note in the [release notes](RELEASE_NOTES.md).

Policy identity comes from the JSON filename; the schema has no `name` field. `POLICY <name>` is optional, and when present must match the file basename after hyphen/underscore normalization (`hipaa-safe-harbor.phisql` with `POLICY hipaa_safe_harbor`); see [`spec/v1.0/catalog/policy.yaml`](spec/v1.0/catalog/policy.yaml). `DESCRIPTION '<text>'` compiles to `metadata.description`.

There is no `PERSON` entity type: the schema deprecates `person` in favor of `pheyes`, which `DETECT PHEYE` expresses. Use `FIRST_NAME` and `SURNAME` for rules-based name detection. `PHYSICIAN_NAME` was removed in 1.3.0 (RFC #35) and is likewise covered by `DETECT PHEYE`.

## Validation

- **`.github/workflows/validate.yml`** runs `scripts/validate_spec.py`, which checks that:
  - the catalogs are well-formed and every Phileas field they reference exists in the schema;
  - every example JSON validates against the schema, and discovery examples reference known findings columns;
  - PhiSQL covers every schema identifier, strategy, top-level block, and leaf field, or records a deliberate deferral.
- **`.github/workflows/reference.yml`** builds and tests the Java, Python, and .NET references. Each parses every `.phisql` example; the Python and .NET tests also compile and schema-validate them.

Run them locally:

```sh
# Spec checks
python3 -m venv .venv
.venv/bin/pip install -r scripts/requirements.txt
.venv/bin/python scripts/validate_spec.py

# Reference implementation (Java)
cd reference/java && mvn verify

# Reference implementation (Python)
cd reference/python && pip install -e ".[test]" && pytest

# Reference implementation (.NET)
cd reference/dotnet && dotnet test PhiSql.Tests
```

## Documentation site

The spec reference at **https://philterd.github.io/phisql/** is generated from the spec artifacts (grammar, catalog YAML, and examples) by `scripts/gen_docs.py` at build time, so it cannot drift from them; no generated pages are committed. `mkdocs.yml` configures the MkDocs Material site and the `mike` version selector. `.github/workflows/docs.yml` checks the build on every pull request and publishes to GitHub Pages (the `gh-pages` branch, which Pages must be set to serve) on every push to `main`.

```sh
python3 -m venv .venv
.venv/bin/pip install -r docs/requirements.txt
.venv/bin/mkdocs serve        # live preview at http://127.0.0.1:8000
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for the RFC process and versioning policy. RFCs are GitHub issues filed with the [RFC proposal form](.github/ISSUE_TEMPLATE/rfc.yml) (the `phisql-rfc` label). Bug fixes, documentation changes, and new examples of already-specified grammar need no RFC: open a pull request.

## License

"PhiSQL" is a registered trademark of Philterd, LLC. The specification is freely readable and implementable, but the name is reserved for implementations that pass the [conformance suite](compliance/).

The specification, reference implementations, and all artifacts in this repository are licensed under the [Apache License, Version 2.0](LICENSE).
