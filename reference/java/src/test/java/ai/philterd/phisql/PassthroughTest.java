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
import org.junit.jupiter.params.provider.ValueSource;
import tools.jackson.databind.JsonNode;
import tools.jackson.databind.ObjectMapper;

import java.util.List;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

/**
 * Verifies the warning for a strategy argument passed through under a name that is
 * not a property of the strategy's schema definition (issue #103). The argument
 * still passes through unchanged; only the warning is new.
 */
class PassthroughTest {

    private static final ObjectMapper MAPPER = new ObjectMapper();

    private static List<String> passthroughWarnings(CompileResult result) {
        return result.warnings().stream().filter(w -> w.contains("was passed through")).toList();
    }

    @Test
    void unknownArgumentOnABaseStrategyWarns() {
        CompileResult r = new Compiler().compile("REDACT SSN WITH MASK(bogus='x');");
        assertEquals(List.of("MASK argument 'bogus' at line 1 was passed through, but it is not a property of"
                + " baseFilterStrategy in the redaction policy schema; Phileas may reject or ignore it."),
                r.warnings());
        // The output is unchanged: the argument still passes through.
        JsonNode strategy = MAPPER.readTree(r.toJsonString()).path("identifiers").path("ssn")
                .path("ssnFilterStrategies").get(0);
        assertEquals("x", strategy.path("bogus").asString());
    }

    @Test
    void unknownArgumentOnADateStrategyNamesItsDefinition() {
        List<String> warnings = passthroughWarnings(
                new Compiler().compile("POLICY p;\nREDACT DATE WITH SHIFT(days=3, foo=1);"));
        assertEquals(1, warnings.size());
        assertTrue(warnings.get(0).startsWith("SHIFT argument 'foo' at line 2 was passed through"), warnings.get(0));
        assertTrue(warnings.get(0).contains("dateFilterStrategy"), warnings.get(0));
    }

    @Test
    void scopeOnShiftWarnsBecauseTheSchemaNamesItReplacementScope() {
        List<String> warnings = passthroughWarnings(
                new Compiler().compile("REDACT DATE WITH SHIFT(random=TRUE, scope=CONTEXT);"));
        assertEquals(1, warnings.size());
        assertTrue(warnings.get(0).contains("'scope'"), warnings.get(0));
    }

    @ParameterizedTest
    @ValueSource(strings = {
            "REDACT DATE WITH SHIFT(random=TRUE, replacementScope=CONTEXT);",
            "REDACT SURNAME WITH MAP_REPLACE(mappings = ('Smith' = 'Jones'), caseSensitive = FALSE);",
            "REDACT EMAIL_ADDRESS WITH MASK(salt=TRUE);",
            "REDACT SSN WITH STATIC_REPLACE(value='X', scope=CONTEXT);",
            "REDACT DATE WITH SHIFT(days=30);",
    })
    void schemaPropertiesAndCatalogArgumentsDoNotWarn(String source) {
        assertEquals(List.of(), new Compiler().compile(source).warnings());
    }

    @Test
    void catalogArgumentWithAListValuePassesThroughAndWarns() {
        // A catalogued argument is mapped only from a single value; a list passes through by name.
        CompileResult r = new Compiler().compile("REDACT DATE WITH SHIFT(days=[3]);");
        assertEquals(3, MAPPER.readTree(r.toJsonString()).path("identifiers").path("date")
                .path("dateFilterStrategies").get(0).path("days").get(0).asInt());
        assertEquals(List.of("SHIFT argument 'days' at line 1 was passed through, but it is not a property of"
                + " dateFilterStrategy in the redaction policy schema; Phileas may reject or ignore it."),
                passthroughWarnings(r));
    }

    @Test
    void argumentNamesAreMatchedToTheSchemaCaseSensitively() {
        // Phileas reads properties by exact name, so a wrongly cased one is not applied.
        assertEquals(1, passthroughWarnings(new Compiler().compile(
                "REDACT DATE WITH SHIFT(random=TRUE, ReplacementScope=CONTEXT);")).size());
    }

    @ParameterizedTest
    @ValueSource(strings = {
            "DEIDENTIFY SSN AS MASK(bogus=1);",
            "DEFINE IDENTIFIER 'mrn' MATCHING '\\bMRN\\d+\\b' WITH REDACT(bogus=1);",
            "DEFINE DICTIONARY 'meds' TERMS ('aspirin') WITH REDACT(bogus=1);",
            "DEFINE SECTION START 'a' END 'b' WITH REDACT(bogus=1);",
            "DETECT PHEYE LABELS ('PERSON') WITH REDACT(bogus=1);",
    })
    void everyStatementWithAStrategyIsChecked(String source) {
        assertEquals(1, passthroughWarnings(new Compiler().compile(source)).size());
    }

    @Test
    void warningsFollowSourceOrder() {
        CompileResult r = new Compiler().compile("REDACT SSN WITH MASK(first=1);\n"
                + "DEIDENTIFY EMAIL_ADDRESS AS MASK(second=1), PHONE_NUMBER AS MASK(third=1);");
        List<String> names = passthroughWarnings(r).stream().map(w -> w.split("'")[1]).toList();
        assertEquals(List.of("first", "second", "third"), names);
    }
}
