# AGENTS.md

Instructions for AI coding agents working in this repository. `CONTRIBUTING.md` is the full guide, and it wins where the two differ.

PhiSQL is a language for writing PII redaction policies. This repository holds the language, the redaction policy schema, and three reference compilers. Phileas in Java, Python, and .NET depends on them, so a mistake here can change what is redacted in all three.

## Before you change the language

Changes to the schema, grammar, catalogs, or compiled output usually need an accepted RFC. Read "What needs an RFC" in `CONTRIBUTING.md` first. If the change needs one and no issue has the `accepted` label, stop and say so. Do not start the implementation.

## Layout

- `schema/<version>/schema.json`: the policy schema, and the source of truth for what a policy can contain.
- `spec/v1.0/grammar/`: the grammar, in `PhiSQL.g4` (used to build the parsers) and `PhiSQL.ebnf` (used for the documentation).
- `spec/v1.0/catalog/`: entity types, strategies, predicates, and keywords, as YAML.
- `spec/*/examples/`: `.phisql` files, each with the JSON it compiles to.
- `reference/java`, `reference/python`, `reference/dotnet`: the compilers. They must produce the same JSON.
- `compliance/cases/`: the conformance cases every compiler must pass.

## Build and test

Run from the root of the repository. You need JDK 25, Maven, Python 3.12, and the .NET 10 SDK.

```sh
pip install -r scripts/requirements.txt -r docs/requirements.txt -e "reference/python[test]"

# The schema, catalogs, and examples
python scripts/validate_spec.py && pytest scripts/tests -q

# Each compiler's tests
(cd reference/java && mvn -B verify)
(cd reference/python && pytest)
(cd reference/dotnet && dotnet test PhiSql.Tests -c Release)

# The conformance suite, against each compiler
(cd reference/java && mvn -B -Pcli -DskipTests package)
dotnet build reference/dotnet/PhiSql.Cli -c Release
python compliance/run.py --adapter compliance/adapters/reference.sh
python compliance/run.py --adapter compliance/adapters/reference-python.sh
python compliance/run.py --adapter compliance/adapters/reference-dotnet.sh

# The documentation
mkdocs build --strict
```

Rebuild the Java and .NET command line tools after changing a compiler. The conformance suite runs the built files, so it can pass on old code.

## Making a language change

- Change every part it affects in one pull request: the schema, both grammar files, the catalogs, all three compilers and their tests, conformance cases, an example, and `docs/`. Commit `e08623f` (HMAC) is a good one to follow.
- Never edit the generated parsers in `reference/python/phisql/_generated` and `reference/dotnet/PhiSql/Generated`. Change `PhiSQL.g4`, then run `scripts/generate_parser.sh` in `reference/python` and in `reference/dotnet`, and commit the result. Java generates its parser during the build.
- Add conformance cases for what is accepted and for what is rejected.
- Do not change the expected JSON of an existing case or example to make a compiler pass. That JSON is the contract. If it has to change, the RFC must say so.
- The schema must not declare anything Phileas does not implement. Link the Phileas issue or pull request that adds support.
- When a compiler accepts something that a Phileas runtime does not support yet, give a compile warning, as `TOKEN IS` does.
- List language changes in the root `RELEASE_NOTES.md`, and compiler changes in the `RELEASE_NOTES.md` of each compiler.

## Data and wording

- Never put real personal information in examples, cases, tests, documentation, or issues. Use invented values.
- Never put a real key or password in an example. Read it from an environment variable, as the existing examples do.
- Do not write that a policy catches all PII or makes anyone compliant. Detection is probabilistic, and users validate the output on their own data.

## Pull requests

- Sign off every commit with `git commit -s`. A required check enforces it.
- Say whether the compiled JSON changes for any existing input.
- Keep each pull request to one change.
