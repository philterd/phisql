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

import tools.jackson.core.JacksonException;
import tools.jackson.databind.ObjectMapper;
import tools.jackson.dataformat.yaml.YAMLMapper;

import java.io.IOException;
import java.io.InputStream;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;

/**
 * In-memory view of the PhiSQL spec catalog YAML files. The catalog files are
 * the single source of truth for entity types, strategies, keywords, and
 * predicate forms. They are packaged inside this JAR by the build, so the
 * compiler does not depend on the spec being checked out at runtime.
 *
 * <p>Lookups by name are case-insensitive, matching the language spec.
 */
public final class Catalog {

    /** Catalog version (matches the spec version this catalog targets). */
    public static final String VERSION = "v1.0";

    private static final String RESOURCE_PREFIX = "/spec/v1.0/catalog/";

    private final Map<String, EntityType> entitiesByName;
    private final Map<String, Strategy> strategiesByName;
    /** Phileas enums of the strategies the catalog marks zipCodeFilterStrategy. */
    private final java.util.Set<String> zipCodeOnlyEnums;
    /** Upper-cased strategy name to the schema $def its arguments are validated against. */
    private final Map<String, String> strategyDefsByName;
    private final Map<String, Predicate> predicatesByName;
    /** Upper-cased predicate name, then upper-cased class name, to the class. */
    private final Map<String, Map<String, ConditionClass>> classesByPredicate;
    private final Classifiers classifiers;

    /** The schema $def a strategy uses when the catalog names none. */
    public static final String DEFAULT_STRATEGY_DEF = "baseFilterStrategy";

    private Catalog(Map<String, EntityType> entitiesByName,
                    Map<String, Strategy> strategiesByName,
                    java.util.Set<String> zipCodeOnlyEnums,
                    Map<String, String> strategyDefsByName,
                    Map<String, Predicate> predicatesByName,
                    Map<String, Map<String, ConditionClass>> classesByPredicate,
                    Classifiers classifiers) {
        this.entitiesByName = entitiesByName;
        this.strategiesByName = strategiesByName;
        this.zipCodeOnlyEnums = zipCodeOnlyEnums;
        this.strategyDefsByName = strategyDefsByName;
        this.predicatesByName = predicatesByName;
        this.classesByPredicate = classesByPredicate;
        this.classifiers = classifiers;
    }

    /** Loads the v1.0 catalog from JAR resources. */
    public static Catalog loadDefault() {
        try {
            return load(RESOURCE_PREFIX);
        } catch (IOException | JacksonException e) {
            throw new IllegalStateException("Failed to load PhiSQL catalog", e);
        }
    }

    private static Catalog load(String prefix) throws IOException {
        ObjectMapper mapper = YAMLMapper.builder().findAndAddModules().build();

        Map<String, EntityType> entities = new LinkedHashMap<>();
        try (InputStream in = open(prefix + "entity-types.yaml")) {
            Map<?, ?> root = mapper.readValue(in, Map.class);
            List<?> list = (List<?>) root.get("entities");
            for (Object item : list) {
                Map<?, ?> m = (Map<?, ?>) item;
                Object rawAliases = m.get("phileas_strategies_field_aliases");
                List<String> aliases = new java.util.ArrayList<>();
                if (rawAliases instanceof List<?> aliasList) {
                    for (Object alias : aliasList) {
                        aliases.add((String) alias);
                    }
                }
                EntityType e = new EntityType(
                        (String) m.get("name"),
                        (String) m.get("phileas_field"),
                        (String) m.get("phileas_strategies_field"),
                        List.copyOf(aliases)
                );
                entities.put(e.name().toUpperCase(Locale.ROOT), e);
            }
        }

        Map<String, Strategy> strategies = new LinkedHashMap<>();
        java.util.Set<String> zipCodeOnly = new java.util.HashSet<>();
        Map<String, String> strategyDefs = new LinkedHashMap<>();
        try (InputStream in = open(prefix + "strategies.yaml")) {
            Map<?, ?> root = mapper.readValue(in, Map.class);
            List<?> list = (List<?>) root.get("strategies");
            for (Object item : list) {
                Map<?, ?> m = (Map<?, ?>) item;
                List<StrategyArg> args = new java.util.ArrayList<>();
                Object rawArgs = m.get("args");
                if (rawArgs instanceof List<?> rawList) {
                    for (Object argItem : rawList) {
                        Map<?, ?> a = (Map<?, ?>) argItem;
                        @SuppressWarnings("unchecked")
                        List<String> enumValues = (List<String>) a.get("enum_values");
                        args.add(new StrategyArg(
                                (String) a.get("name"),
                                (String) a.get("phileas_field"),
                                (String) a.get("type"),
                                enumValues == null ? Collections.emptyList() : enumValues
                        ));
                    }
                }
                Strategy s = new Strategy(
                        (String) m.get("name"),
                        (String) m.get("phileas_enum"),
                        Collections.unmodifiableList(args),
                        "dateFilterStrategy".equals(m.get("phileas_strategy_def"))
                );
                strategies.put(s.name().toUpperCase(Locale.ROOT), s);
                Object def = m.get("phileas_strategy_def");
                strategyDefs.put(s.name().toUpperCase(Locale.ROOT),
                        def == null ? DEFAULT_STRATEGY_DEF : (String) def);
                if ("zipCodeFilterStrategy".equals(m.get("phileas_strategy_def"))) {
                    zipCodeOnly.add(s.phileasEnum());
                }
            }
        }

        Map<String, Predicate> predicates = new LinkedHashMap<>();
        Map<String, Map<String, ConditionClass>> classes = new LinkedHashMap<>();
        try (InputStream in = open(prefix + "predicates.yaml")) {
            Map<?, ?> root = mapper.readValue(in, Map.class);
            for (Object item : (List<?>) root.get("predicates")) {
                Map<?, ?> m = (Map<?, ?>) item;
                Map<String, String> ops = new LinkedHashMap<>();
                if (m.get("phileas_ops") instanceof Map<?, ?> rawOps) {
                    rawOps.forEach((from, to) -> ops.put((String) from, (String) to));
                }
                Predicate p = new Predicate(
                        (String) m.get("name"),
                        strings(m.get("compare_ops")),
                        (String) m.get("value_type"),
                        (String) m.get("phileas_template"),
                        Collections.unmodifiableMap(ops),
                        strings(m.get("entities")),
                        strings(m.get("class_ops")),
                        (String) m.get("class_template")
                );
                predicates.put(p.name().toUpperCase(Locale.ROOT), p);
            }
            for (Object item : (List<?>) root.get("classes")) {
                Map<?, ?> m = (Map<?, ?>) item;
                ConditionClass c = new ConditionClass(
                        (String) m.get("name"),
                        (String) m.get("phileas_class"),
                        strings(m.get("entities"))
                );
                classes.computeIfAbsent(((String) m.get("predicate")).toUpperCase(Locale.ROOT),
                        k -> new LinkedHashMap<>()).put(c.name().toUpperCase(Locale.ROOT), c);
            }
        }

        Classifiers classifiers;
        try (InputStream in = open(prefix + "classifiers.yaml")) {
            Map<?, ?> root = mapper.readValue(in, Map.class);
            Map<String, ClassifierType> types = new LinkedHashMap<>();
            for (Object item : (List<?>) root.get("types")) {
                Map<?, ?> m = (Map<?, ?>) item;
                Map<String, ClassifierOption> options = new LinkedHashMap<>();
                for (Object o : (List<?>) m.get("options")) {
                    Map<?, ?> om = (Map<?, ?>) o;
                    ClassifierOption option = new ClassifierOption((String) om.get("name"), (String) om.get("type"),
                            om.get("minimum") == null ? null : ((Number) om.get("minimum")).longValue(),
                            Boolean.TRUE.equals(om.get("required")), (String) om.get("pattern"),
                            (String) om.get("must"));
                    options.put(option.name(), option);
                }
                types.put((String) m.get("name"), new ClassifierType((String) m.get("name"),
                        Collections.unmodifiableMap(options)));
            }
            Map<String, ClassificationFilter> filters = new LinkedHashMap<>();
            for (Object item : (List<?>) root.get("classifications")) {
                Map<?, ?> m = (Map<?, ?>) item;
                filters.put((String) m.get("filter"), new ClassificationFilter((String) m.get("filter"),
                        strings(m.get("classes")), (String) m.get("unknown")));
            }
            Map<?, ?> entry = (Map<?, ?>) root.get("entry");
            classifiers = new Classifiers(Collections.unmodifiableMap(types), Collections.unmodifiableMap(filters),
                    strings(entry.get("required")), strings(entry.get("optional")), strings(entry.get("modes")));
        }

        return new Catalog(
                Collections.unmodifiableMap(entities),
                Collections.unmodifiableMap(strategies),
                Collections.unmodifiableSet(zipCodeOnly),
                Collections.unmodifiableMap(strategyDefs),
                Collections.unmodifiableMap(predicates),
                Collections.unmodifiableMap(classes),
                classifiers
        );
    }

    /** A catalog list of strings, or an empty list when the key is absent. */
    private static List<String> strings(Object raw) {
        if (!(raw instanceof List<?> list)) return List.of();
        return list.stream().map(String.class::cast).toList();
    }

    private static InputStream open(String resource) {
        InputStream in = Catalog.class.getResourceAsStream(resource);
        if (in == null) {
            throw new IllegalStateException("Catalog resource not found: " + resource);
        }
        return in;
    }

    /** Returns the entity type with the given (case-insensitive) name, or null if unknown. */
    public EntityType getEntity(String name) {
        if (name == null) return null;
        return entitiesByName.get(name.toUpperCase(Locale.ROOT));
    }

    /** Returns the strategy with the given (case-insensitive) name, or null if unknown. */
    public Strategy getStrategy(String name) {
        if (name == null) return null;
        return strategiesByName.get(name.toUpperCase(Locale.ROOT));
    }

    /**
     * Returns the schema $def a strategy and its arguments are validated against
     * ({@code phileas_strategy_def}, default {@value #DEFAULT_STRATEGY_DEF}), or null
     * if the strategy is unknown.
     */
    public String getStrategyDef(String name) {
        if (name == null) return null;
        return strategyDefsByName.get(name.toUpperCase(Locale.ROOT));
    }

    /** Every schema $def the catalog's strategies are validated against. */
    public java.util.Set<String> strategyDefs() {
        return new java.util.HashSet<>(strategyDefsByName.values());
    }

    /** Returns the predicate with the given (case-insensitive) name, or null if unknown. */
    public Predicate getPredicate(String name) {
        if (name == null) return null;
        return predicatesByName.get(name.toUpperCase(Locale.ROOT));
    }

    /** Returns the class a predicate accepts under the given (case-insensitive) name, or null if unknown. */
    public ConditionClass getConditionClass(String predicate, String name) {
        if (predicate == null || name == null) return null;
        return classesByPredicate.getOrDefault(predicate.toUpperCase(Locale.ROOT), Map.of())
                .get(name.toUpperCase(Locale.ROOT));
    }

    /** Every Phileas strategy enum in the catalog. */
    public java.util.Set<String> strategyEnums() {
        java.util.Set<String> out = new java.util.HashSet<>();
        for (Strategy s : strategiesByName.values()) {
            out.add(s.phileasEnum());
        }
        return out;
    }

    /** The Phileas strategy enums classified date-only (dateFilterStrategy). */
    public java.util.Set<String> dateOnlyStrategyEnums() {
        java.util.Set<String> out = new java.util.HashSet<>();
        for (Strategy s : strategiesByName.values()) {
            if (s.dateOnly()) out.add(s.phileasEnum());
        }
        return out;
    }

    /** The Phileas strategy enums classified ZIP code-only (zipCodeFilterStrategy). */
    public java.util.Set<String> zipCodeOnlyStrategyEnums() {
        return zipCodeOnlyEnums;
    }

    /** The PhiSQL entity name for a Phileas identifier field, or null if unknown. */
    public String entityNameForField(String field) {
        for (EntityType e : entitiesByName.values()) {
            if (e.phileasField().equals(field)) return e.name();
        }
        return null;
    }

    /**
     * Catalog entry for an entity type. {@code phileasStrategiesFieldAliases} holds earlier
     * names for the strategies array that an engine must still read; the primary name is
     * the one to emit.
     */
    public record EntityType(String name, String phileasField, String phileasStrategiesField,
                             List<String> phileasStrategiesFieldAliases) {}

    /** Catalog entry for a filter strategy. {@code dateOnly} marks date-only strategies. */
    public record Strategy(String name, String phileasEnum, List<StrategyArg> args, boolean dateOnly) {
        /** Returns the strategy argument with the given name, or null. */
        public StrategyArg findArg(String argName) {
            if (argName == null) return null;
            for (StrategyArg a : args) {
                if (a.name().equalsIgnoreCase(argName)) return a;
            }
            return null;
        }
    }

    /**
     * Catalog entry for a WHERE predicate. {@code valueType} is {@code number}, {@code integer}, or
     * {@code string}. {@code entities} is empty when the predicate applies to every target, and
     * {@code classOps} when it has no class test.
     */
    public record Predicate(String name, List<String> compareOps, String valueType, String phileasTemplate,
                            Map<String, String> phileasOps, List<String> entities,
                            List<String> classOps, String classTemplate) {
        /** The operator emitted for a PhiSQL operator. */
        public String phileasOp(String op) {
            return phileasOps.getOrDefault(op, op);
        }
    }

    /** A class that a predicate's class operators accept, and the entity types it applies to. */
    /** The classifier types, the filters that take classifications, and the keys of an entry (classifiers.yaml). */
    public Classifiers classifiers() {
        return classifiers;
    }

    public record Classifiers(Map<String, ClassifierType> types, Map<String, ClassificationFilter> filters,
                              List<String> entryRequired, List<String> entryOptional, List<String> modes) {}

    public record ClassifierType(String name, Map<String, ClassifierOption> options) {}

    /**
     * An option of a classifier type: {@code type} is string or integer; {@code minimum} applies to integers;
     * a string with a {@code pattern} must match it whole, and {@code must} words the error when it does not.
     */
    public record ClassifierOption(String name, String type, Long minimum, boolean required, String pattern,
                                   String must) {}

    /** A filter that takes classifications: the classes a model can answer, and the unknown class. */
    public record ClassificationFilter(String filter, List<String> classes, String unknown) {}

    public record ConditionClass(String name, String phileasClass, List<String> entities) {}

    /** A named argument allowed on a strategy. */
    public record StrategyArg(String name, String phileasField, String type, List<String> enumValues) {}
}
