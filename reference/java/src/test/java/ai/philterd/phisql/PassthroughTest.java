/*
 * Copyright 2026 Philterd, LLC.
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *     http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */

package ai.philterd.phisql;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import org.junit.jupiter.params.provider.ValueSource;
import tools.jackson.databind.ObjectMapper;

import java.util.List;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

/**
 * Verifies that a strategy argument must set a property of the strategy definition
 * of the filter being redacted (RFC #131), and that any such property passes through.
 */
class PassthroughTest {

    private static String error(String source) {
        return assertThrows(Compiler.CompileException.class, () -> new Compiler().compile(source)).getMessage();
    }

    @Test
    void unknownArgumentIsRejected() {
        assertEquals("MASK argument 'bogus' at line 2 is not a property of baseFilterStrategy"
                + " in the redaction policy schema", error("POLICY p;\nREDACT SSN WITH MASK(bogus='x');"));
    }

    @ParameterizedTest
    @CsvSource(delimiter = '|', quoteCharacter = '"', value = {
            "REDACT DATE WITH SHIFT(days=3, foo=1);|foo|dateFilterStrategy",
            "REDACT ZIP_CODE WITH TRUNCATE(digits=3);|digits|zipCodeFilterStrategy",
            // Base strategy properties that a date strategy does not have.
            "REDACT DATE WITH MASK(caseSensitive=true);|caseSensitive|dateFilterStrategy",
            "REDACT DATE WITH MASK(mappings=('a'='b'));|mappings|dateFilterStrategy",
            // A date strategy property that a base strategy does not have.
            "REDACT SSN WITH MASK(shiftDays=3);|shiftDays|baseFilterStrategy",
            // Each entity is checked against its own filter.
            "REDACT SSN, DATE WITH MASK(caseSensitive=true);|caseSensitive|dateFilterStrategy",
            "DEIDENTIFY SSN AS MASK(caseSensitive=true), DATE AS MASK(caseSensitive=true);"
                    + "|caseSensitive|dateFilterStrategy",
    })
    void argumentIsCheckedAgainstTheFilterBeingRedacted(String source, String argument, String definition) {
        String message = error(source);
        assertTrue(message.contains("argument '" + argument + "' at line 1 is not a property of "
                + definition + " "), message);
    }

    @ParameterizedTest
    @ValueSource(strings = {
            "REDACT DATE WITH SHIFT(random=TRUE, replacementScope=CONTEXT);",
            "REDACT DATE WITH SHIFT(random=TRUE, scope=CONTEXT);",
            "REDACT SSN WITH REDACT; REDACT DATE WITH SHIFT(key='env:K', filter=SSN, min_days=1, max_days=30);",
            "REDACT DATE WITH MASK(shiftDays=3);",
            "REDACT ZIP_CODE WITH MASK(caseSensitive=true);",
            "REDACT SURNAME WITH MAP_REPLACE(mappings = ('Smith' = 'Jones'), caseSensitive = FALSE);",
            "REDACT EMAIL_ADDRESS WITH MASK(salt=TRUE);",
            "REDACT SSN WITH STATIC_REPLACE(value='X', scope=CONTEXT);",
            "REDACT DATE WITH SHIFT(days=30);",
    })
    void schemaPropertiesAndCatalogArgumentsAreAccepted(String source) {
        assertEquals(List.of(), new Compiler().compile(source).warnings());
    }

    @Test
    void catalogArgumentWithAListValueIsRejected() {
        // A catalogued argument is mapped only from a single value; a list passes through by name.
        String message = error("REDACT DATE WITH SHIFT(days=[3]);");
        assertTrue(message.contains("SHIFT argument 'days' at line 1"), message);
    }

    @Test
    void argumentNamesAreMatchedToTheSchemaCaseSensitively() {
        // Phileas reads properties by exact name, so a wrongly cased one is not applied.
        String message = error("REDACT DATE WITH SHIFT(random=TRUE, ReplacementScope=CONTEXT);");
        assertTrue(message.contains("'ReplacementScope'"), message);
    }

    @ParameterizedTest
    @ValueSource(strings = {
            "DEIDENTIFY SSN AS MASK(bogus=1);",
            "REDACT IDENTIFIER('mrn') WITH REDACT(bogus=1);",
            "DEFINE IDENTIFIER 'mrn' MATCHING '\\bMRN\\d+\\b' WITH REDACT(bogus=1);",
            "DEFINE DICTIONARY 'meds' TERMS ('aspirin') WITH REDACT(bogus=1);",
            "DEFINE SECTION START 'a' END 'b' WITH REDACT(bogus=1);",
            "DETECT PHEYE LABELS ('PERSON') WITH REDACT(bogus=1);",
    })
    void everyStatementWithAStrategyIsChecked(String source) {
        String message = error(source);
        assertTrue(message.contains("'bogus' at line 1 is not a property of baseFilterStrategy"), message);
    }

    @ParameterizedTest
    @CsvSource(delimiter = '|', quoteCharacter = '"', value = {
            "columns = [(header = 'SSN', action = 'redact', strategies = [(strategy = 'MASK', bogus = 1)])]"
                    + "|column strategies",
            "columns = [(header = 'SSN', action = 'redact', strategies = [(bogus = 1)])]|column strategies",
            "unlistedColumns = 'redact', unlistedStrategies = [(strategy = 'MASK', bogus = 1)]|unlistedStrategies",
    })
    void unknownSettingOnAColumnStrategyIsRejected(String sheet, String where) {
        assertEquals("Unknown setting in " + where + ": bogus",
                error("REDACT EMAIL_ADDRESS WITH REDACT;\nCONFIGURE TABULAR SHEET (" + sheet + ");"));
    }

    @ParameterizedTest
    @ValueSource(strings = {
            "REDACT SSN WITH MASK(strategy=1);",
            "REDACT SSN WITH MASK(strategy=('a'='b'));",
            "REDACT SSN WITH MASK(strategy='REDACT');",
            "DEIDENTIFY SSN AS MASK(strategy='MASK');",
    })
    void argumentNamedStrategyIsRejected(String source) {
        assertEquals("MASK argument 'strategy' at line 1 is not allowed: the strategy is already MASK", error(source));
    }

    // OPTIONS is not checked (docs/using.md), but no value there may crash the compiler.
    @ParameterizedTest
    @ValueSource(strings = {
            "REDACT SSN OPTIONS (ssnFilterStrategies = [(strategy = 1)]);",
            "REDACT SSN OPTIONS (ssnFilterStrategies = [(strategy = ('a' = 'b'))]);",
            "REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = [1])]);",
            "REDACT DATE OPTIONS (dateFilterStrategies = [1]);",
            "REDACT DATE OPTIONS (dateFilterStrategies = 1);",
    })
    void malformedStrategiesInOptionsDoNotCrash(String source) {
        new Compiler().compile(source);
    }

    @ParameterizedTest
    @CsvSource(delimiter = '|', quoteCharacter = '~', value = {
            "REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = 1, shiftKey = 1)]);"
                    + "|1 does not take a key; only SHIFT does",
            "REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = 1, hmacLength = 16)]);"
                    + "|1 does not take an HMAC length; only HMAC_SHA256 does",
            "REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = 1, hmacFormat = '%h')]);"
                    + "|1 does not take an HMAC format; only HMAC_SHA256 does",
            "REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = ('a' = 'b'), shiftKey = 1)]);"
                    + "|{\"a\":\"b\"} does not take a key; only SHIFT does",
            "REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = ('a' = 'b'), hmacLength = 16)]);"
                    + "|{\"a\":\"b\"} does not take an HMAC length; only HMAC_SHA256 does",
            "REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = ('a' = 'b'), hmacFormat = '%h')]);"
                    + "|{\"a\":\"b\"} does not take an HMAC format; only HMAC_SHA256 does",
            "REDACT DATE OPTIONS (dateFilterStrategies = [(shiftKey = 1)]);"
                    + "|REDACT does not take a key; only SHIFT does",
            "REDACT DATE OPTIONS (dateFilterStrategies = [(hmacLength = 16)]);"
                    + "|REDACT does not take an HMAC length; only HMAC_SHA256 does",
            "REDACT DATE OPTIONS (dateFilterStrategies = [(hmacFormat = '%h')]);"
                    + "|REDACT does not take an HMAC format; only HMAC_SHA256 does",
    })
    void strategyInOptionsIsNamedInErrors(String source, String message) {
        assertEquals(message, error(source));
    }

    @ParameterizedTest
    @CsvSource(delimiter = '|', quoteCharacter = '~', value = {
            "REDACT SSN OPTIONS (ssnFilterStrategies = 1); REDACT SSN WITH MASK;"
                    + "|ssnFilterStrategies must be a list",
            "REDACT SSN OPTIONS (ssnFilterStrategies = 'x'); REDACT SSN WITH MASK;"
                    + "|ssnFilterStrategies must be a list",
            "REDACT SSN OPTIONS (ssnFilterStrategies = TRUE); REDACT SSN WITH MASK;"
                    + "|ssnFilterStrategies must be a list",
            "REDACT SSN OPTIONS (ssnFilterStrategies = ('a' = 'b')); REDACT SSN WITH MASK;"
                    + "|ssnFilterStrategies must be a list",
            "REDACT SSN OPTIONS (ssnFilterStrategies = 1); DEIDENTIFY SSN AS MASK;"
                    + "|ssnFilterStrategies must be a list",
            "DEFINE IDENTIFIER 'mrn' MATCHING 'M[0-9]+' WITH MASK OPTIONS (identifierFilterStrategies = 1); REDACT IDENTIFIER('mrn') WITH REDACT;"
                    + "|identifierFilterStrategies must be a list",
            "REDACT SSN OPTIONS (ignored = 1); IGNORE TERMS ('a') FOR SSN;"
                    + "|ignored must be a list",
            "REDACT SSN OPTIONS (ignoredPatterns = 1); IGNORE PATTERN 'a' FOR SSN;"
                    + "|ignoredPatterns must be a list",
            "REDACT SSN; REDACT DATE WITH SHIFT(shiftKey=1, filter=SSN, key='env:K', min_days=1, max_days=30);"
                    + "|shiftKey must be a setting list",
            "REDACT SSN; REDACT DATE WITH SHIFT(shiftKey='x', filter=SSN, key='env:K', min_days=1, max_days=30);"
                    + "|shiftKey must be a setting list",
            "REDACT SSN; REDACT DATE WITH SHIFT(shiftKey=['a'], filter=SSN, key='env:K', min_days=1, max_days=30);"
                    + "|shiftKey must be a setting list",
            "REDACT SSN; REDACT DATE WITH SHIFT(filter=SSN, key='env:K', min_days=1, max_days=30, shiftKey=1);"
                    + "|shiftKey must be a setting list",
            "REDACT SSN; REDACT DATE WITH SHIFT(key='env:K', min_days=1, max_days=30, shiftKey=(filter=['ssn']));"
                    + "|SHIFT filter must be a string",
            "REDACT DATE WITH SHIFT(key='env:K', min_days=1, max_days=30, shiftKey=(classification=1));"
                    + "|SHIFT classification must be a string",
    })
    void valueOfTheWrongTypeIsRejected(String source, String message) {
        assertEquals(message, error(source));
    }

    @Test
    void shiftKeyAsASettingListIsAccepted() {
        String json = new Compiler().compile(
                "REDACT SSN; REDACT DATE WITH SHIFT(shiftKey=(filter='ssn'), key='env:K', min_days=1, max_days=30);")
                .toJsonString();
        assertEquals("{\"filter\":\"ssn\",\"key\":\"env:K\",\"minDays\":1,\"maxDays\":30}",
                new ObjectMapper().readTree(json).path("identifiers").path("date").path("dateFilterStrategies").get(0)
                        .path("shiftKey").toString());
    }

    @ParameterizedTest
    @CsvSource(delimiter = '|', quoteCharacter = '~', value = {
            "REDACT DATE WITH ABBREVIATE;"
                    + "|ABBREVIATE cannot be applied to DATE",
            "REDACT DATE WITH MAP_REPLACE(generator='g');"
                    + "|MAP_REPLACE cannot be applied to DATE",
            "REDACT SSN, DATE WITH ABBREVIATE;"
                    + "|ABBREVIATE cannot be applied to DATE",
            "DEIDENTIFY DATE AS ABBREVIATE;"
                    + "|ABBREVIATE cannot be applied to DATE",
            "REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = 'ABBREVIATE')]);"
                    + "|ABBREVIATE cannot be applied to DATE",
            "DEFINE GENERATOR 'g' TYPE 'ollama' OPTIONS (prompt = 'A: {{token}}', timeoutMs = 1000, 'type' = 'other');"
                    + "|OPTIONS cannot set 'type' on a generator. Set it with TYPE.",
            "DEFINE GENERATOR 'g' TYPE 'ollama' OPTIONS ('type' = 'ollama', prompt = 'A: {{token}}', timeoutMs = 1000);"
                    + "|OPTIONS cannot set 'type' on a generator. Set it with TYPE.",
            "DEFINE GENERATOR 'g' TYPE 'other' OPTIONS (prompt = 'A: {{token}}', timeoutMs = 1000);"
                    + "|Generator type must be one of ollama; got 'other'",
            "DEFINE GENERATOR 'g' TYPE 'OLLAMA' OPTIONS (prompt = 'A: {{token}}', timeoutMs = 1000);"
                    + "|Generator type must be one of ollama; got 'OLLAMA'",
            "DEFINE GENERATOR 'g' TYPE '' OPTIONS (prompt = 'A: {{token}}', timeoutMs = 1000);"
                    + "|Generator type must be one of ollama; got ''",
    })
    void strategyOrGeneratorTypeTheSchemaRefusesIsRejected(String source, String message) {
        assertEquals(message, error(source));
    }

    @ParameterizedTest
    @ValueSource(strings = {
            "REDACT ZIP_CODE, SURNAME WITH ABBREVIATE;",
            "REDACT ZIP_CODE, SURNAME WITH MAP_REPLACE(mappings=('a'='b'));",
            "REDACT DATE OPTIONS (dateFilterStrategies = [(strategy = 'OTHER')]);",
            "DEFINE GENERATOR 'g' TYPE 'ollama' OPTIONS (prompt = 'A: {{token}}', timeoutMs = 1000, extra = ('type' = 'x'));",
    })
    void strategyAndGeneratorChecksAccept(String source) {
        new Compiler().compile(source);
    }

    @ParameterizedTest
    @ValueSource(strings = {"'NOPE'", "'SHIFT'", "'MAP_REPLACE'", "'ENCRYPT'", "'abbrev\u0131ate'", "'la\ufb06_4'", "'ma\u017fk'",
            "7", "TRUE"})
    void fallbackStrategyTheSchemaRefusesIsRejected(String value) {
        for (String entity : List.of("SURNAME", "ZIP_CODE")) {
            String message = error("REDACT " + entity + " WITH MAP_REPLACE(fallbackStrategy=" + value + ");");
            assertTrue(message.startsWith("Argument 'fallbackStrategy' must be one of "), message);
        }
    }

    @Test
    void fallbackStrategyTakesExactlyTheSchemaValues() {
        List<String> values = Catalog.loadDefault().getStrategy("MAP_REPLACE").findArg("fallbackStrategy").enumValues();
        for (String definition : List.of("baseFilterStrategy", "zipCodeFilterStrategy")) {
            List<String> allowed = new java.util.ArrayList<>();
            new ObjectMapper().readTree(PolicySchema.getSchema()).path("$defs").path(definition).path("properties")
                    .path("fallbackStrategy").path("enum").forEach(e -> allowed.add(e.asString()));
            assertEquals(allowed, values);
        }
        for (String value : values) {
            String json = new Compiler().compile("REDACT SURNAME WITH MAP_REPLACE(fallbackStrategy='"
                    + value.toLowerCase(java.util.Locale.ROOT) + "');").toJsonString();
            assertTrue(json.replace(" ", "").contains("\"fallbackStrategy\":\"" + value + "\""), json);
        }
    }

    @Test
    void everyStrategyCompilesOnlyWhereTheSchemaAllowsIt() {
        for (List<String> filter : List.of(List.of("DATE", "date", "dateFilterStrategy"),
                List.of("ZIP_CODE", "zipCode", "zipCodeFilterStrategy"), List.of("SSN", "ssn", "baseFilterStrategy"))) {
            String allowed = new ObjectMapper().readTree(PolicySchema.getSchema()).path("$defs").path(filter.get(2))
                    .path("properties").path("strategy").path("enum").toString();
            for (String strategy : Catalog.loadDefault().strategyEnums()) {
                String source = "REDACT %s OPTIONS (%sFilterStrategies = [(strategy = '%s')]);"
                        .formatted(filter.get(0), filter.get(1), strategy);
                if (allowed.contains("\"" + strategy + "\"")) {
                    new Compiler().compile(source);
                } else {
                    assertTrue(error(source).endsWith("cannot be applied to " + filter.get(0)), source);
                }
            }
        }
    }

    @Test
    void theFirstUnknownArgumentIsReported() {
        String message = error("REDACT SSN WITH MASK(first=1);\nDEIDENTIFY EMAIL_ADDRESS AS MASK(second=1);");
        assertTrue(message.contains("'first' at line 1"), message);
    }
}
