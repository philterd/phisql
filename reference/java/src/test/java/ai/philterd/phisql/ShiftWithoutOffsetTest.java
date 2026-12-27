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
import tools.jackson.databind.JsonNode;
import tools.jackson.databind.ObjectMapper;

import java.util.List;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

/**
 * Verifies the warning for a SHIFT that moves dates by zero days, which every
 * Phileas runtime applies by leaving the dates in the text. The compiled output
 * does not change.
 */
class ShiftWithoutOffsetTest {

    private static final ObjectMapper MAPPER = new ObjectMapper();

    private static final String NO_OFFSET = "SHIFT has no offset, so the dates it applies to are left unchanged;"
            + " give it days, months, or years, random=TRUE, or a key with filter or classification.";

    private static List<String> warnings(String source) {
        return new Compiler().compile(source).warnings();
    }

    @ParameterizedTest
    @CsvSource(delimiter = '|', value = {
            "SHIFT | {\"strategy\":\"SHIFT\"}",
            "SHIFT(days=0) | {\"strategy\":\"SHIFT\",\"shiftDays\":0}",
            "SHIFT(days=0, months=0, years=0) | {\"strategy\":\"SHIFT\",\"shiftDays\":0,\"shiftMonths\":0,\"shiftYears\":0}",
            "SHIFT(random=FALSE) | {\"strategy\":\"SHIFT\",\"shiftRandom\":false}",
            "SHIFT(futureDates=TRUE) | {\"strategy\":\"SHIFT\",\"futureDates\":true}",
    })
    void shiftWithoutAnOffsetWarns(String strategy, String compiled) {
        CompileResult r = new Compiler().compile("REDACT DATE WITH " + strategy + ";");
        assertEquals(List.of(NO_OFFSET), r.warnings());
        // The output is unchanged.
        JsonNode strategies = MAPPER.readTree(r.toJsonString())
                .path("identifiers").path("date").path("dateFilterStrategies");
        assertEquals(MAPPER.readTree("[" + compiled + "]"), strategies);
    }

    @Test
    void deidentifyWithAShiftWithoutAnOffsetWarns() {
        assertEquals(List.of(NO_OFFSET), warnings("DEIDENTIFY DATE AS SHIFT;"));
    }

    @Test
    void misspelledOffsetWarnsAboutTheNameAndTheDates() {
        List<String> warnings = warnings("REDACT DATE WITH SHIFT(day=30);");
        assertEquals(2, warnings.size());
        assertTrue(warnings.get(0).startsWith("SHIFT argument 'day' at line 1 was passed through"), warnings.get(0));
        assertEquals(NO_OFFSET, warnings.get(1));
    }

    @Test
    void warningIsGivenOnce() {
        assertEquals(List.of(NO_OFFSET), warnings(
                "REDACT DATE WITH SHIFT WHERE CONFIDENCE > 0.9;\n"
                        + "REDACT DATE WITH SHIFT(days=0);"));
    }

    @ParameterizedTest
    @ValueSource(strings = {
            "REDACT DATE WITH SHIFT(days=30);",
            "REDACT DATE WITH SHIFT(days=-30);",
            "REDACT DATE WITH SHIFT(days=0, months=2);",
            "REDACT DATE WITH SHIFT(years=-1);",
            "REDACT DATE WITH SHIFT(shiftDays=30);",
            "REDACT DATE WITH SHIFT(random=TRUE);",
            "REDACT DATE WITH SHIFT(random=TRUE, scope=CONTEXT);",
            "REDACT SSN WITH REDACT;\n"
                    + "REDACT DATE WITH SHIFT(key='env:DATE_SHIFT_KEY', filter=SSN, min_days=30, max_days=365);",
            "REDACT DATE WITH RELATIVE;",
            "REDACT DATE;",
    })
    void shiftWithAnOffsetDoesNotWarn(String source) {
        assertEquals(List.of(), warnings(source));
    }
}
