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

/**
 * Verifies the warnings for a keyed date shift whose key can leak: a key written
 * into the policy instead of read with env:, and a key that is also the HMAC key.
 * The compiled output does not change.
 */
class ShiftKeyWarningsTest {

    private static final ObjectMapper MAPPER = new ObjectMapper();

    private static final String LITERAL = "SHIFT key is written into the policy, so anyone with the policy can"
            + " compute each subject's date offset; read it from an environment variable with key='env:NAME'.";
    private static final String SHARED = "SHIFT key env:PHI_KEY is also the HMAC key; give SHIFT its own key,"
            + " since an HMAC_SHA256 token made with it can reveal the date offset of the identifier it replaces.";

    private static JsonNode policy(CompileResult result) {
        return MAPPER.readTree(result.toJsonString());
    }

    private static String shiftKey(CompileResult result) {
        return policy(result).path("identifiers").path("date").path("dateFilterStrategies").get(0)
                .path("shiftKey").path("key").asString();
    }

    @Test
    void shiftKeyThatIsTheHmacKeyWarns() {
        CompileResult r = new Compiler().compile(
                "CONFIGURE HMAC KEY FROM ENV 'PHI_KEY';\n"
                        + "REDACT SSN WITH HMAC_SHA256(length=16);\n"
                        + "REDACT DATE WITH SHIFT(key='env:PHI_KEY', filter=SSN, min_days=1, max_days=365);");
        assertEquals(List.of(SHARED), r.warnings());
        assertEquals("env:PHI_KEY", policy(r).path("hmac").path("key").asString());
        assertEquals("env:PHI_KEY", shiftKey(r));
    }

    @Test
    void hmacKeyConfiguredAfterTheShiftWarns() {
        CompileResult r = new Compiler().compile(
                "REDACT SSN WITH HMAC_SHA256;\n"
                        + "REDACT DATE WITH SHIFT(key='env:PHI_KEY', filter=SSN, min_days=1, max_days=365);\n"
                        + "CONFIGURE HMAC KEY FROM ENV 'PHI_KEY';");
        assertEquals(List.of(SHARED), r.warnings());
    }

    @Test
    void sharedKeyWarnsWithoutAnHmacStrategy() {
        CompileResult r = new Compiler().compile(
                "CONFIGURE HMAC KEY FROM ENV 'PHI_KEY';\n"
                        + "REDACT SSN WITH REDACT;\n"
                        + "REDACT DATE WITH SHIFT(key='env:PHI_KEY', filter=SSN, min_days=1, max_days=365);");
        assertEquals(List.of(SHARED), r.warnings());
    }

    @Test
    void shiftKeyWrittenIntoThePolicyWarns() {
        CompileResult r = new Compiler().compile(
                "REDACT SSN WITH REDACT;\n"
                        + "REDACT DATE WITH SHIFT(key='DATE_SHIFT_KEY', filter=SSN, min_days=30, max_days=365);");
        assertEquals(List.of(LITERAL), r.warnings());
        // The output is unchanged: the key is still written as given.
        assertEquals("DATE_SHIFT_KEY", shiftKey(r));
    }

    @Test
    void shiftKeyThroughThePassthroughWarns() {
        CompileResult r = new Compiler().compile(
                "REDACT SSN WITH REDACT;\n"
                        + "REDACT DATE WITH SHIFT(shiftKey=('key'='secret', filter='ssn', minDays=30, maxDays=365));");
        assertEquals(List.of(LITERAL), r.warnings());
    }

    @Test
    void eachWarningIsGivenOnce() {
        CompileResult r = new Compiler().compile(
                "REDACT SSN WITH REDACT;\n"
                        + "REDACT DATE WITH SHIFT(key='secret', filter=SSN, min_days=1, max_days=30) WHERE CONFIDENCE > 0.9;\n"
                        + "REDACT DATE WITH SHIFT(key='secret', filter=SSN, min_days=1, max_days=30);");
        assertEquals(List.of(LITERAL), r.warnings());
    }

    @ParameterizedTest
    @ValueSource(strings = {
            "REDACT SSN WITH REDACT;\n"
                    + "REDACT DATE WITH SHIFT(key='env:DATE_SHIFT_KEY', filter=SSN, min_days=30, max_days=365);",
            "CONFIGURE HMAC KEY FROM ENV 'HMAC_KEY';\nREDACT SSN WITH HMAC_SHA256;\n"
                    + "REDACT DATE WITH SHIFT(key='env:DATE_SHIFT_KEY', filter=SSN, min_days=30, max_days=365);",
            "CONFIGURE HMAC KEY FROM ENV 'HMAC_KEY';\nREDACT SSN WITH HMAC_SHA256;\nREDACT DATE WITH SHIFT(days=30);",
    })
    void ownKeyFromTheEnvironmentDoesNotWarn(String source) {
        assertEquals(List.of(), new Compiler().compile(source).warnings());
    }
}
