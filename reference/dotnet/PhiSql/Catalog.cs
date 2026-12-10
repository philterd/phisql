// Copyright 2026 Philterd, LLC.
//
// Licensed under the Apache License, Version 2.0 (the "License");
// you may not use this file except in compliance with the License.
// You may obtain a copy of the License at
//
//     http://www.apache.org/licenses/LICENSE-2.0
//
// Unless required by applicable law or agreed to in writing, software
// distributed under the License is distributed on an "AS IS" BASIS,
// WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
// See the License for the specific language governing permissions and
// limitations under the License.

using YamlDotNet.Serialization;
using YamlDotNet.Serialization.NamingConventions;

namespace Philterd.PhiSql;

/// <summary>A named argument allowed on a strategy.</summary>
public sealed record StrategyArg(string Name, string? PhileasField, string? Type, IReadOnlyList<string> EnumValues);

/// <summary>Catalog entry for a filter strategy. <c>DateOnly</c> marks date-only strategies.</summary>
public sealed record Strategy(string Name, string PhileasEnum, IReadOnlyList<StrategyArg> Args, bool DateOnly = false)
{
    /// <summary>The schema $def a strategy uses when the catalog names none.</summary>
    public const string DefaultStrategyDef = "baseFilterStrategy";

    /// <summary>
    /// The schema <c>$defs</c> entry this strategy and its arguments are validated against
    /// (<c>phileas_strategy_def</c>, default <c>baseFilterStrategy</c>).
    /// </summary>
    public string StrategyDef { get; init; } = DefaultStrategyDef;

    /// <summary>Returns the strategy argument with the given (case-insensitive) name, or null.</summary>
    public StrategyArg? FindArg(string? argName)
    {
        if (argName is null) return null;
        foreach (StrategyArg arg in Args)
            if (string.Equals(arg.Name, argName, StringComparison.OrdinalIgnoreCase))
                return arg;
        return null;
    }
}

/// <summary>
/// Catalog entry for an entity type. <paramref name="PhileasStrategiesFieldAliases" /> holds
/// earlier names for the strategies array that an engine must still read; the primary name is
/// the one to emit.
/// </summary>
public sealed record EntityType(string Name, string PhileasField, string PhileasStrategiesField,
    IReadOnlyList<string> PhileasStrategiesFieldAliases);

/// <summary>
/// Catalog entry for a WHERE predicate. <c>ValueType</c> is <c>number</c>, <c>integer</c>, or
/// <c>string</c>. <c>Entities</c> is empty when the predicate applies to every target, and
/// <c>ClassOps</c> when it has no class test.
/// </summary>
public sealed record Predicate(string Name, IReadOnlyList<string> CompareOps, string ValueType,
    string PhileasTemplate, IReadOnlyDictionary<string, string> PhileasOps, IReadOnlyList<string> Entities,
    IReadOnlyList<string> ClassOps, string? ClassTemplate)
{
    /// <summary>The operator emitted for a PhiSQL operator.</summary>
    public string PhileasOp(string op) => PhileasOps.TryGetValue(op, out string? emitted) ? emitted : op;
}

/// <summary>A class that a predicate's class operators accept, and the entity types it applies to.</summary>
public sealed record ConditionClass(string Name, string Predicate, string PhileasClass,
    IReadOnlyList<string> Entities);

/// <summary>
/// In-memory view of the PhiSQL spec catalog YAML files. The catalog is the
/// single source of truth for entity types, strategies, and predicates; the compiler is
/// driven entirely by it. Lookups by name are case-insensitive.
/// </summary>
/// <summary>An option of a classifier type: <c>Type</c> is string or integer; <c>Minimum</c> applies to integers.</summary>
public sealed record ClassifierOption(string Name, string Type, long? Minimum, bool Required, string? Pattern = null,
    string? Must = null);

public sealed record ClassifierType(string Name, IReadOnlyList<ClassifierOption> Options);

/// <summary>A filter that takes classifications: the classes a model can answer, and the unknown class.</summary>
public sealed record ClassificationFilter(string Filter, IReadOnlyList<string> Classes, string Unknown);

/// <summary>The classifier types, the filters that take classifications, and the keys of an entry (classifiers.yaml).</summary>
public sealed record Classifiers(IReadOnlyList<ClassifierType> Types, IReadOnlyList<ClassificationFilter> Filters,
    IReadOnlyList<string> EntryRequired, IReadOnlyList<string> EntryOptional, IReadOnlyList<string> Modes);

public sealed class Catalog
{
    /// <summary>Catalog version (matches the spec version this catalog targets).</summary>
    public const string Version = "v1.0";

    private readonly IReadOnlyDictionary<string, EntityType> _entitiesByName;
    private readonly IReadOnlyDictionary<string, Strategy> _strategiesByName;
    // Phileas enums of the strategies the catalog marks zipCodeFilterStrategy.
    private readonly IReadOnlySet<string> _zipCodeOnlyEnums;
    private readonly IReadOnlyDictionary<string, Predicate> _predicatesByName;
    private readonly IReadOnlyList<ConditionClass> _classes;

    /// <summary>The classifier catalog (classifiers.yaml).</summary>
    public Classifiers Classifiers { get; }

    private Catalog(IReadOnlyDictionary<string, EntityType> entities,
                    IReadOnlyDictionary<string, Strategy> strategies,
                    IReadOnlySet<string> zipCodeOnlyEnums,
                    IReadOnlyDictionary<string, Predicate> predicates,
                    IReadOnlyList<ConditionClass> classes,
                    Classifiers classifiers)
    {
        Classifiers = classifiers;
        _entitiesByName = entities;
        _strategiesByName = strategies;
        _zipCodeOnlyEnums = zipCodeOnlyEnums;
        _predicatesByName = predicates;
        _classes = classes;
    }

    /// <summary>Loads the v1.0 catalog from the YAML embedded in this assembly.</summary>
    public static Catalog LoadDefault()
    {
        IDeserializer deserializer = new DeserializerBuilder()
            .WithNamingConvention(UnderscoredNamingConvention.Instance)
            .IgnoreUnmatchedProperties()
            .Build();

        var entities = new Dictionary<string, EntityType>(StringComparer.Ordinal);
        var entitiesFile = deserializer.Deserialize<EntityTypesFile>(Resources.EntityTypesYaml());
        foreach (EntityEntry e in entitiesFile.Entities ?? new())
        {
            var entity = new EntityType(e.Name!, e.PhileasField!, e.PhileasStrategiesField!,
                e.PhileasStrategiesFieldAliases ?? new List<string>());
            entities[entity.Name.ToUpperInvariant()] = entity;
        }

        var strategies = new Dictionary<string, Strategy>(StringComparer.Ordinal);
        var zipCodeOnly = new HashSet<string>(StringComparer.Ordinal);
        var strategiesFile = deserializer.Deserialize<StrategiesFile>(Resources.StrategiesYaml());
        foreach (StrategyEntry s in strategiesFile.Strategies ?? new())
        {
            var args = new List<StrategyArg>();
            foreach (ArgEntry a in s.Args ?? new())
            {
                args.Add(new StrategyArg(a.Name!, a.PhileasField, a.Type,
                    a.EnumValues ?? new List<string>()));
            }
            var strategy = new Strategy(s.Name!, s.PhileasEnum!, args,
                s.PhileasStrategyDef == "dateFilterStrategy")
            {
                StrategyDef = s.PhileasStrategyDef ?? Strategy.DefaultStrategyDef,
            };
            strategies[strategy.Name.ToUpperInvariant()] = strategy;
            if (s.PhileasStrategyDef == "zipCodeFilterStrategy")
                zipCodeOnly.Add(strategy.PhileasEnum);
        }

        var predicates = new Dictionary<string, Predicate>(StringComparer.Ordinal);
        var predicatesFile = deserializer.Deserialize<PredicatesFile>(Resources.PredicatesYaml());
        foreach (PredicateEntry p in predicatesFile.Predicates ?? new())
        {
            predicates[p.Name!.ToUpperInvariant()] = new Predicate(p.Name!, p.CompareOps!, p.ValueType!,
                p.PhileasTemplate!, p.PhileasOps ?? new(), p.Entities ?? new(), p.ClassOps ?? new(),
                p.ClassTemplate);
        }
        List<ConditionClass> classes = (predicatesFile.Classes ?? new())
            .Select(c => new ConditionClass(c.Name!, c.Predicate!, c.PhileasClass!, c.Entities!)).ToList();

        var classifiersFile = deserializer.Deserialize<ClassifiersFile>(Resources.ClassifiersYaml());
        var classifiers = new Classifiers(
            (classifiersFile.Types ?? new()).Select(t => new ClassifierType(t.Name!,
                (t.Options ?? new()).Select(o => new ClassifierOption(o.Name!, o.Type!, o.Minimum, o.Required, o.Pattern, o.Must)).ToList()))
                .ToList(),
            (classifiersFile.Classifications ?? new())
                .Select(f => new ClassificationFilter(f.Filter!, f.Classes ?? new(), f.Unknown!)).ToList(),
            classifiersFile.Entry?.Required ?? new(), classifiersFile.Entry?.Optional ?? new(),
            classifiersFile.Entry?.Modes ?? new());

        return new Catalog(entities, strategies, zipCodeOnly, predicates, classes, classifiers);
    }

    /// <summary>Returns the entity type with the given (case-insensitive) name, or null.</summary>
    public EntityType? GetEntity(string? name)
    {
        if (name is null) return null;
        return _entitiesByName.TryGetValue(name.ToUpperInvariant(), out EntityType? e) ? e : null;
    }

    /// <summary>Returns the strategy with the given (case-insensitive) name, or null.</summary>
    public Strategy? GetStrategy(string? name)
    {
        if (name is null) return null;
        return _strategiesByName.TryGetValue(name.ToUpperInvariant(), out Strategy? s) ? s : null;
    }

    /// <summary>Returns the predicate with the given (case-insensitive) name, or null.</summary>
    public Predicate? GetPredicate(string? name)
    {
        if (name is null) return null;
        return _predicatesByName.TryGetValue(name.ToUpperInvariant(), out Predicate? p) ? p : null;
    }

    /// <summary>Returns the class a predicate accepts under the given (case-insensitive) name, or null.</summary>
    public ConditionClass? GetConditionClass(string predicate, string name) =>
        _classes.FirstOrDefault(c => string.Equals(c.Predicate, predicate, StringComparison.OrdinalIgnoreCase)
                                     && string.Equals(c.Name, name, StringComparison.OrdinalIgnoreCase));

    /// <summary>Every strategy in the catalog.</summary>
    public IReadOnlyCollection<Strategy> Strategies() => _strategiesByName.Values.ToList();

    /// <summary>Every Phileas strategy enum in the catalog.</summary>
    public IReadOnlySet<string> StrategyEnums() =>
        _strategiesByName.Values.Select(s => s.PhileasEnum).ToHashSet();

    /// <summary>The Phileas strategy enums classified date-only (dateFilterStrategy).</summary>
    public IReadOnlySet<string> DateOnlyStrategyEnums() =>
        _strategiesByName.Values.Where(s => s.DateOnly).Select(s => s.PhileasEnum).ToHashSet();

    /// <summary>The Phileas strategy enums classified ZIP code-only (zipCodeFilterStrategy).</summary>
    public IReadOnlySet<string> ZipCodeOnlyStrategyEnums() => _zipCodeOnlyEnums;

    /// <summary>The PhiSQL entity name for a Phileas identifier field, or null.</summary>
    public string? EntityNameForField(string field) =>
        _entitiesByName.Values.FirstOrDefault(e => e.PhileasField == field)?.Name;

    // --- YAML DTOs (snake_case via UnderscoredNamingConvention) ---------------

    private sealed class EntityTypesFile { public List<EntityEntry>? Entities { get; set; } }

    private sealed class EntityEntry
    {
        public string? Name { get; set; }
        public string? PhileasField { get; set; }
        public string? PhileasStrategiesField { get; set; }
        public List<string>? PhileasStrategiesFieldAliases { get; set; }
    }

    private sealed class PredicatesFile
    {
        public List<PredicateEntry>? Predicates { get; set; }
        public List<ClassEntry>? Classes { get; set; }
    }

    private sealed class PredicateEntry
    {
        public string? Name { get; set; }
        public List<string>? CompareOps { get; set; }
        public string? ValueType { get; set; }
        public string? PhileasTemplate { get; set; }
        public Dictionary<string, string>? PhileasOps { get; set; }
        public List<string>? Entities { get; set; }
        public List<string>? ClassOps { get; set; }
        public string? ClassTemplate { get; set; }
    }

    private sealed class ClassEntry
    {
        public string? Name { get; set; }
        public string? Predicate { get; set; }
        public string? PhileasClass { get; set; }
        public List<string>? Entities { get; set; }
    }

    private sealed class ClassifiersFile
    {
        public List<ClassifierTypeEntry>? Types { get; set; }
        public List<ClassificationEntry>? Classifications { get; set; }
        public ClassificationKeysEntry? Entry { get; set; }
    }

    private sealed class ClassifierTypeEntry
    {
        public string? Name { get; set; }
        public List<ClassifierOptionEntry>? Options { get; set; }
    }

    private sealed class ClassifierOptionEntry
    {
        public string? Name { get; set; }
        public string? Type { get; set; }
        public long? Minimum { get; set; }
        public bool Required { get; set; }
        public string? Pattern { get; set; }
        public string? Must { get; set; }
    }

    private sealed class ClassificationEntry
    {
        public string? Filter { get; set; }
        public List<string>? Classes { get; set; }
        public string? Unknown { get; set; }
    }

    private sealed class ClassificationKeysEntry
    {
        public List<string>? Required { get; set; }
        public List<string>? Optional { get; set; }
        public List<string>? Modes { get; set; }
    }

    private sealed class StrategiesFile { public List<StrategyEntry>? Strategies { get; set; } }

    private sealed class StrategyEntry
    {
        public string? Name { get; set; }
        public string? PhileasEnum { get; set; }
        public string? PhileasStrategyDef { get; set; }
        public List<ArgEntry>? Args { get; set; }
    }

    private sealed class ArgEntry
    {
        public string? Name { get; set; }
        public string? PhileasField { get; set; }
        public string? Type { get; set; }
        public List<string>? EnumValues { get; set; }
    }
}
