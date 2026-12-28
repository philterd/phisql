# Using PhiSQL

PhiSQL is a specification, and the rest of this site defines the language. This page
covers the practical step the spec deliberately leaves out: turning a PhiSQL document into
a Phileas policy you can actually apply.

A PhiSQL document compiles to a
[Phileas redaction policy](https://philterd.ai/schemas/redaction-policy/1.0.0/schema.json).
Once compiled, the policy is applied by Phileas or Philter like any other policy. Nothing
downstream needs to know the policy was authored in PhiSQL.

## Reference implementations

Three implementations produce identical output from the same input.

| Language | Package | Availability |
|---|---|---|
| Java | `ai.philterd:phisql` | Maven Central |
| .NET | `Philterd.PhiSql` | NuGet |
| Python | `phisql` | PyPI |

Implementation versions and the schema version move independently. See the
[compatibility table](https://github.com/philterd/phisql#reference-implementation-compatibility)
for which implementation release targets which schema version.

## Compiling a document

Given `ssn_only.phisql`:

```sql
POLICY ssn_only;

REDACT SSN WITH MASK;
```

### Command line

Each implementation has a command-line front end that compiles a file and writes the
policy to stdout. The Python package installs it as the `phisql` command:

```sh
phisql ssn_only.phisql
```

```json
{
  "identifiers": {
    "ssn": {
      "ssnFilterStrategies": [
        {
          "strategy": "MASK"
        }
      ]
    }
  }
}
```

Redirect it to a file to hand the result to Philter or Phileas:

```sh
phisql ssn_only.phisql > ssn_only.json
```

The Java implementation publishes a self-contained jar alongside the library, with the
`cli` classifier (`phisql-<version>-cli.jar`):

```sh
java -jar phisql-<version>-cli.jar ssn_only.phisql
```

The .NET implementation includes a `PhiSql.Cli` project in the
[repository](https://github.com/philterd/phisql/tree/main/reference/dotnet):

```sh
dotnet run --project PhiSql.Cli -- ssn_only.phisql
```

All three use the same exit codes: `0` compiled, `2` parse error, `3` compile error,
`64` usage error, and `1` for other I/O errors.

### From Python

```python
from phisql import Compiler

result = Compiler().compile("POLICY ssn_only; REDACT SSN WITH MASK;")

result.policy_name()      # "ssn_only"
result.to_json_string()   # the Phileas JSON policy
```

Install the package from PyPI:

```sh
pip install phisql
```

### From Java

Add `ai.philterd:phisql` from Maven Central. Phileas can also load PhiSQL directly with
`Policy.fromPhiSQL(...)`, which compiles the document and applies the resulting policy in
one step, so a Java caller does not have to handle the JSON at all.

## Finding a value by its label

Some values have no fixed format, and only the label next to them says what they are. A
custom identifier's `cueWords` limit it to matches that come after one of those labels:

```sql
DEFINE IDENTIFIER 'w2-control-number' MATCHING '\b[0-9A-Z-]{4,}\b' WITH REDACT
  OPTIONS (cueWords = ['Control number'], windowSize = 25);
```

A match counts only when a cue word comes within `windowSize` tokens before it. In a PDF, the
cue word can be on another line of the page. Every match in the window counts, so a large
window can also redact other values near the label. Cue words are matched as whole words,
ignoring case, and are not redacted. A blank cue word is a compile error.

Only Phileas Java 4.7.0 and later supports `cueWords` on a custom identifier, so the compilers
warn when one has them. Another runtime may redact every match of the pattern.

## Using your own word list

The `CITY`, `COUNTY`, `STATE`, `HOSPITAL`, `FIRST_NAME`, and `SURNAME` filters match a word list
that comes with Phileas. `terms` replaces it with your own:

```sql
REDACT HOSPITAL WITH REDACT
  OPTIONS ('terms' = ['Kelbourne Regional Medical Center', 'Vexbridge Clinic']);
```

Only these terms are then matched, so a hospital in the bundled list that is not one of them is
left in the text. Terms are plain text, not regular expressions, and are matched as whole words,
ignoring case. Words are separated by whitespace, and punctuation around them is ignored, so
`Vexbridge Clinic,` is matched but `Vexbridge Clinic's` is not; add that form as a term if you
need it. An empty list has no effect: the bundled list is used. `TERMS` is a keyword, so
the name must be in quotes.

To match your terms as well as the bundled list, put them in a `DEFINE DICTIONARY` instead.

Only Phileas Java 4.4.0 and later supports `terms` on these filters, so the compilers warn when one
has them. Another runtime may leave your terms in the text.

## Text that came from OCR

OCR often reads every digit of a number written one digit to a box, but puts a space in only
some of the gaps, such as `51248732 9`. By default that is not detected as an SSN or ITIN.
When a policy is for documents whose text came from OCR, such as searchable scans, say so:

```sql
POLICY scanned_forms;
CONFIGURE OCR (textSource = 'ocr');
REDACT SSN, ITIN WITH REDACT;
```

| `textSource` | Effect |
|---|---|
| `'digital'` (default) | Detection is unchanged. |
| `'ocr'` | `SSN` and `ITIN` also accept nine digits with a space in any gap, when a label such as "social security number", "SSN", or "ITIN" is next to the number. |

The label must be just before the number on its line, or on the line above and directly over
it. Plain text has no positions, so there only a label on the same line counts. The digits
must not be part of a longer run or touch `-`, `.`, `,`, `/`, or `$`, and the usual SSN and
ITIN checks still apply.

These matches have a lower confidence than a number written with a space between every digit,
so a `WHERE CONFIDENCE` condition can leave them out, along with any other match of the same or
lower confidence. The looser match can also find numbers that are not SSNs or ITINs, so test it
on your own documents.

The setting does not turn OCR on. It says how to treat text that OCR has already produced.
Only Phileas Java 4.7.0 and later supports it, so the compilers warn when `textSource` is
`'ocr'`.

## Compile warnings

Some valid PhiSQL compiles but may not do what it says in every Phileas runtime. The
compilers report these cases as warnings without failing. For example, a `WHERE` clause
that uses `OR` or parentheses: only phileas-python evaluates them, and the Java and .NET
runtimes do not support them yet (RFC #15).

```sql
REDACT SSN WITH LAST_4 WHERE CONFIDENCE > 0.9 OR CONFIDENCE < 0.2;
```

```text
warning: WHERE uses OR, which only phileas-python evaluates today; the Java and .NET Phileas runtimes do not support it yet (RFC #15).
```

On the command line, warnings are printed to stderr as `warning: ...` lines, so they do not
mix with the policy on stdout. A warning does not change the compiled policy or the exit
code. From code, read them from the compile result: `result.warnings()` in Python and Java,
`result.Warnings` in .NET. The list is empty when there are none.

If you apply the policy with the Java or .NET runtime, rewrite the condition without `OR`
or parentheses, for example as separate statements with their own `WHERE` clauses.

The compilers also warn about `TOKEN IS` and `TOKEN IS NOT`, such as `REDACT DATE WITH
TRUNCATE_TO_YEAR WHERE TOKEN IS BIRTHDATE;`. Only the Java runtime evaluates them today.
With phileas-python, filtering fails when the condition is evaluated. With phileas-dotnet,
`IS` is never satisfied and `IS NOT` always is, so a date can be left unchanged or get a
different strategy than the policy says.

A strategy argument the catalog does not define is passed through to the strategy object
under its own name, so any property of the strategy in the redaction policy schema can be
set, such as `MAP_REPLACE(mappings = (...))`. An argument that sets a property the strategy
does not have is a compile error, because the schema refuses it and Phileas ignores it.
Names are matched case-sensitively. An argument named `strategy` is also a compile error,
because the statement already names the strategy.

```sql
REDACT SSN WITH MASK(mask_character='#');
```

```text
MASK argument 'mask_character' at line 1 is not a property of baseFilterStrategy in the redaction policy schema
```

Here the argument is `mask_char`, which compiles to the schema property `maskCharacter`: `MASK(mask_char='#')`.

The properties depend on the filter being redacted. The strategies of `DATE` and `ZIP_CODE`
have their own definitions in the schema, `dateFilterStrategy` and `zipCodeFilterStrategy`,
and every other filter uses `baseFilterStrategy`. For example, `caseSensitive` can be set on
an `SSN` strategy but not on a `DATE` strategy. The strategies of a column rule in
`CONFIGURE TABULAR` are checked in the same way.

The definitions also say which strategies a filter can have. `ABBREVIATE` and `MAP_REPLACE`
cannot be used on `DATE`:

```text
ABBREVIATE cannot be applied to DATE
```

The value of an argument must be one the schema allows for its property. This covers its
type, its allowed values, its minimum and maximum, and its maximum length:

```sql
REDACT SSN WITH TRUNCATE(truncateDirection='NOPE');
```

```text
TRUNCATE argument 'truncateDirection' at line 1 must be one of LEADING, TRAILING
```

An argument written under its schema name, such as `truncateDirection`, is matched with
regard to case, so `'leading'` is refused. The `fallbackStrategy` of `MAP_REPLACE` takes
the schema's names, such as `CRYPTO_REPLACE` rather than `ENCRYPT`. Like the catalog's
`scope`, it is matched without regard to case and written in upper case. The `TYPE` of
`DEFINE GENERATOR` must be `ollama`, the only type in the schema.

The settings inside `shiftKey` are checked too, both their names and their values:

```text
SHIFT whenMissing must be one of REDACT
```

The compilers do not check most names and values set in `OPTIONS`, including the
settings of a strategy written there, such as `OPTIONS (ssnFilterStrategies = [(...)])`.
Validate the compiled policy against the schema to find a mistake in one. They do refuse
a strategy there that the filter cannot have, such as `ABBREVIATE` on `DATE`, a wrong
name or value inside a `shiftKey`, and a `'type'` in the `OPTIONS` of `DEFINE GENERATOR`,
which `TYPE` sets. It is a compile error when `OPTIONS` sets a filter's strategies,
`ignored`, or `ignoredPatterns` to a value that is not a list and a later statement adds
to it.

`SHIFT` has no default offset. With no arguments, or with offsets that are all 0, it moves
each date by zero days, so the dates stay in the text. The compilers warn:

```sql
REDACT DATE WITH SHIFT;
```

```text
warning: SHIFT has no offset, so the dates it applies to are left unchanged; give it days, months, or years, random=TRUE, or a key with filter or classification.
```

The key of a keyed date shift is a secret: with it and a subject's identifier, anyone can
compute how far that subject's dates moved. The compilers warn when `SHIFT`'s `key` is
written into the policy instead of read from an environment variable with `env:`, and when
it is the same as the `CONFIGURE HMAC KEY` key, since the shift is computed from the first
8 bytes of the HMAC that `HMAC_SHA256` writes as its token.

```sql
CONFIGURE HMAC KEY FROM ENV 'PHI_KEY';
REDACT SSN WITH HMAC_SHA256(length=16);
REDACT DATE WITH SHIFT(key='env:PHI_KEY', filter=SSN, min_days=30, max_days=365);
```

```text
warning: SHIFT key env:PHI_KEY is also the HMAC key; give SHIFT its own key, since an HMAC_SHA256 token made with it can reveal the date offset of the identifier it replaces.
```

## Matching tokens across documents

`HMAC_SHA256` gives the same value the same token in every document. Policy schema `1.5.0` says
how a value is normalized first, so that the common ways of writing it give one token too.
**No released Phileas version follows these rules yet.** Phileas Java 4.6.0 follows schema
`1.4.0`, which has only the rows for `SSN` (with `ITIN` and `CANADA_SIN`) and
`MEDICAL_RECORD_NUMBER`, so its tokens can be different.

| Entity types | One token for |
|---|---|
| `SSN`, `ITIN`, `CANADA_SIN`, `CREDIT_CARD`, `EIN`, `ZIP_CODE`, `BANK_ROUTING_NUMBER`, `NPI` | `4111 1111 1111 1111` and `4111-1111-1111-1111` |
| `IBAN_CODE`, `VIN`, `TRACKING_NUMBER`, `DEA_NUMBER` | `GB82 WEST 1234 5698 7654 32` and `gb82west12345698765432` |
| `MAC_ADDRESS` | `00:1A:2B:3C:4D:5E` and `001a.2b3c.4d5e` |
| `MEDICAL_RECORD_NUMBER`, `HEALTH_PLAN_MEMBER_ID`, `MBI`, `DRIVERS_LICENSE`, `PASSPORT_NUMBER`, `FINANCIAL_ACCOUNT` | `ab-12345` and `AB 12345` |
| `EMAIL_ADDRESS` | `Jane.Doe@example.com` and `jane.doe@example.com` |
| `FIRST_NAME`, `SURNAME`, `CITY`, `COUNTY`, `STATE`, `HOSPITAL`, custom dictionaries, and `DETECT PHEYE` values labeled `person` or `name` | `John Smith` and `JOHN SMITH` |

Any other type only has surrounding spaces removed, and a custom identifier defined with
`CASE INSENSITIVE` is also lowercased. So two ways of writing one phone number get
two tokens. So do `Smith, John` and `John Smith`, and `West Virginia` and `WV`.

In a table column with a `filterType` from the first three rows, a cell that is not that type of
value, such as `N/A` or a masked card number, is only trimmed. A cell with other text around the value, such as
`card 4111 1111 1111 1111`, does not get the token of that card.

## Checking your work

Every construct on this site has a
[worked example](examples/index.md) paired with the policy JSON it compiles to. When a
statement does not produce what you expected, the example for that construct is the
fastest way to see the intended output.

CI in the specification repository parses every example with all three implementations and
validates the compiled JSON against the Phileas schema, so the examples and the language
cannot drift apart.

## Reporting a problem

A compiler that produces the wrong JSON for a documented construct is a bug in that
implementation. A gap in the language itself, or a change to the grammar, schema, or
catalogs, goes through the RFC process described in
[CONTRIBUTING.md](https://github.com/philterd/phisql/blob/main/CONTRIBUTING.md). Both start
as an issue in [philterd/phisql](https://github.com/philterd/phisql/issues).
