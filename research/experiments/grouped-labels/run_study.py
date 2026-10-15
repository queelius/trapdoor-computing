"""Run only the predeclared bounded grouped-label comparisons, exactly."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass, fields, is_dataclass
from enum import Enum
from fractions import Fraction
import hashlib
import importlib.util
from itertools import combinations
import json
from pathlib import Path
import sys


_PATH = Path(__file__).resolve().with_name('grouped.py')
_NAME = 'research_grouped_labels'
if _NAME not in sys.modules:
    _SPEC = importlib.util.spec_from_file_location(_NAME, _PATH)
    _MODULE = importlib.util.module_from_spec(_SPEC)
    sys.modules[_NAME] = _MODULE
    _SPEC.loader.exec_module(_MODULE)
grouped = sys.modules[_NAME]
if Path(grouped.__file__).resolve() != _PATH:
    raise ImportError('grouped-label module was loaded from a different file')
geometry, inverse = grouped.geometry, grouped.inverse


@dataclass(frozen=True, slots=True)
class StudyConfig:
    schema_version: int = 1
    sparse_widths: tuple[int, ...] = (1, 2, 3)
    graph_vertices: int = 5
    quadratic_ms: tuple[int, ...] = (0, 1, 2)
    witness_m: int = 3
    check_quadratic_rank_three: bool = True

    def __post_init__(self) -> None:
        grouped.integer(self.schema_version, 'schema version')
        if self.schema_version != 1:
            raise ValueError('unsupported configuration schema')
        for name, low, high in (('sparse_widths', 1, 3), ('quadratic_ms', 0, 2)):
            values = getattr(self, name)
            if not isinstance(values, (tuple, list)):
                raise TypeError(f'{name} must be an array')
            for value in values:
                grouped.integer(value, name)
                if not low <= value <= high:
                    raise ValueError(f'{name} exceeds the predeclared bounds')
            if len(set(values)) != len(values):
                raise ValueError(f'{name} must not repeat an experiment')
            object.__setattr__(self, name, tuple(sorted(values)))
        grouped.integer(self.graph_vertices, 'graph vertices')
        grouped.integer(self.witness_m, 'witness m')
        if not 3 <= self.graph_vertices <= 5 or self.witness_m > 3:
            raise ValueError('graph/witness parameters exceed the predeclared bounds')
        if not isinstance(self.check_quadratic_rank_three, bool):
            raise TypeError('refinement switch must be Boolean')


def read_config(payload: object) -> StudyConfig:
    if not isinstance(payload, dict):
        raise TypeError('configuration must be a JSON object')
    return StudyConfig(**payload)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


@dataclass(frozen=True, slots=True)
class SourceCheck:
    basis: tuple[int, ...]
    rank: int
    probability: Fraction
    prefix_probability: Fraction
    leaf_masses: tuple[Fraction, ...]
    inverse_rank: int | None


def check_source(codec: grouped.GroupedCodec, source: geometry.Subspace,
                 semantic_probability: Fraction | None = None, *, check_inverse: bool = False) -> SourceCheck:
    masses = geometry.rank_law(codec.tree, source)
    counted = grouped.counting_probability(codec, source)
    projected = grouped.prefix_probability(codec, source)
    require(counted == projected, 'prefix fibers disagree with semantic word counting')
    if semantic_probability is not None:
        require(counted == semantic_probability, 'trie grouping disagrees with the defining function')
    inverse_rank = None
    if check_inverse:
        result = inverse.synthesize(codec.tree, masses)
        require(isinstance(result, inverse.Realization), 'frozen inverse rejected a witnessed leaf law')
        inverse_rank = result.space.rank
        require(geometry.counting_law(codec.tree, result.space) == masses,
                'frozen inverse witness does not have the specified leaf law')
        require(grouped.counting_probability(codec, result.space) == counted,
                'frozen inverse witness changed the semantic law')
    return SourceCheck(source.basis, source.rank, counted, projected, masses, inverse_rank)


@dataclass(frozen=True, slots=True)
class RefinementCheck:
    support: tuple[int, ...]
    accepted: bool
    obstruction: inverse.FailureKind | None
    obstruction_depth: int | None
    xor_closed: bool


def check_refinement(codec: grouped.GroupedCodec, support: tuple[int, ...]) -> RefinementCheck:
    out = grouped.synthesize_support(codec, support)
    accepted = isinstance(out, inverse.Realization)
    xor_closed = grouped.support_is_linear(support)
    require(accepted == xor_closed, 'frozen inverse disagrees with independent XOR closure')
    if accepted:
        require(set(out.space.words) == set(support), 'inverse changed the full-depth support')
        require(1 << out.space.rank == len(support), 'inverse rank differs from point-support size')
    return RefinementCheck(support, accepted, None if accepted else out.kind,
                           None if accepted else out.depth, xor_closed)


@dataclass(frozen=True, slots=True)
class LeafRecord:
    prefix: int
    length: int
    label: grouped.Label


@dataclass(frozen=True, slots=True)
class SparseTarget:
    k: int
    target: Fraction
    minimum_rank: int | None
    avoiding_basis: tuple[int, ...] | None
    refinements: tuple[RefinementCheck, ...]


@dataclass(frozen=True, slots=True)
class SparseRecord:
    width: int
    forbidden: tuple[int, ...]
    leaves: tuple[LeafRecord, ...]
    sources: tuple[SourceCheck, ...]
    targets: tuple[SparseTarget, ...]


def sparse_study(widths: tuple[int, ...]) -> tuple[SparseRecord, ...]:
    records = []
    for width in widths:
        spaces = geometry.all_subspaces(width)
        nonzero = tuple(range(1, 1 << width))
        for mask in range(1 << len(nonzero)):
            forbidden = tuple(x for index, x in enumerate(nonzero) if mask >> index & 1)
            excluded = frozenset(forbidden)
            codec = grouped.sparse_forbidden_codec(width, forbidden)
            expanded = grouped.full_depth_expansion(codec)
            sources = tuple(check_source(codec, source, Fraction(
                sum(x != 0 and x not in excluded for x in source.words), 1 << source.rank))
                for source in spaces)
            targets = []
            for k in range(1, width + 1):
                target = 1 - Fraction(1, 1 << k)
                ranks = [source.rank for source in sources if source.probability == target]
                minimum = min(ranks, default=None)
                avoiding = next((space for space in spaces
                                 if space.rank == k and excluded.isdisjoint(space.words)), None)
                require((minimum is not None) == (avoiding is not None),
                        'unrestricted grouped feasibility escaped k-space avoidance')
                require(minimum is None or minimum == k, 'sparse target has an unexpected minimum rank')
                allowed = tuple(x for x in nonzero if x not in excluded)
                refinements = tuple(check_refinement(expanded, (0,) + rest)
                                    for rest in combinations(allowed, (1 << k) - 1))
                require(any(record.accepted for record in refinements) == (minimum is not None),
                        'full-depth refinement search disagrees with original-trie feasibility')
                targets.append(SparseTarget(k, target, minimum, None if avoiding is None else avoiding.basis,
                                            refinements))
            leaves = tuple(LeafRecord(leaf.prefix, leaf.length, label)
                           for leaf, label in zip(codec.tree.leaves, codec.labels))
            records.append(SparseRecord(width, forbidden, leaves, sources, tuple(targets)))
    return tuple(records)


@dataclass(frozen=True, slots=True)
class SpaceRecord:
    rank: int
    basis: tuple[int, ...]
    words: tuple[int, ...]


@dataclass(frozen=True, slots=True)
class GraphRecord:
    index: int
    edges: tuple[tuple[int, int], ...]
    forbidden: tuple[int, ...]
    minimum_rank: int | None
    coloring: tuple[int, ...] | None
    avoiding_basis: tuple[int, ...] | None
    one_counts: tuple[int, ...]
    prefix_checks: tuple[SourceCheck, ...]


@dataclass(frozen=True, slots=True)
class GraphData:
    vertices: int
    k: int
    target: Fraction
    spaces: tuple[SpaceRecord, ...]
    records: tuple[GraphRecord, ...]


def graph_study(vertices: int) -> GraphData:
    edges = tuple(combinations(range(vertices), 2))
    spaces = geometry.all_subspaces(vertices)
    spaces_record = tuple(SpaceRecord(space.rank, space.basis, space.words) for space in spaces)
    k = vertices - 2
    target = 1 - Fraction(1, 1 << k)
    full = geometry.Subspace(vertices, tuple(1 << j for j in range(vertices)))
    records = []
    for mask in range(1 << len(edges)):
        graph = grouped.Graph(vertices, tuple(edge for index, edge in enumerate(edges) if mask >> index & 1))
        forbidden = frozenset(graph.forbidden_words)
        one_counts = tuple(sum(x != 0 and x not in forbidden for x in source.words) for source in spaces_record)
        hits = [source for source, count in zip(spaces_record, one_counts)
                if Fraction(count, 1 << source.rank) == target]
        minimum = min((source.rank for source in hits), default=None)
        avoiding = next((source for source in spaces_record
                         if source.rank == k and forbidden.isdisjoint(source.words)), None)
        coloring = grouped.proper_coloring(graph, 4)
        require((minimum is not None) == (coloring is not None) == (avoiding is not None),
                'graph coloring, avoidance, and grouped feasibility disagree')
        require(minimum is None or minimum == k, 'graph target minimum is not k')
        codec = grouped.sparse_forbidden_codec(vertices, graph.forbidden_words)
        checks = [check_source(codec, full, Fraction(one_counts[-1], 1 << vertices))]
        if avoiding is not None:
            checks.append(check_source(codec, geometry.Subspace(vertices, avoiding.basis), target))
        records.append(GraphRecord(mask, graph.edges, graph.forbidden_words, minimum, coloring,
                                   None if avoiding is None else avoiding.basis, one_counts, tuple(checks)))
    return GraphData(vertices, k, target, spaces_record, tuple(records))


@dataclass(frozen=True, slots=True)
class QuadraticRecord:
    m: int
    sources: tuple[SourceCheck, ...]
    spectrum: tuple[grouped.LawRank, ...]
    predicted_spectrum: tuple[grouped.LawRank, ...]


def quadratic_study(ms: tuple[int, ...]) -> tuple[QuadraticRecord, ...]:
    records = []
    for m in ms:
        codec = grouped.hyperbolic_codec(m)
        sources = tuple(check_source(codec, space, check_inverse=True)
                        for space in geometry.all_subspaces(2 * m))
        best: dict[Fraction, int] = {}
        for source in sources:
            best[source.probability] = min(best.get(source.probability, source.rank), source.rank)
        spectrum = tuple(grouped.LawRank(p, best[p]) for p in sorted(best))
        predicted = grouped.quadratic_predictions(m)
        require(spectrum == predicted, 'quadratic spectrum/minimum ranks contradict the classical table')
        require(all(source.inverse_rank == source.rank for source in sources),
                'full-depth inverse changed the dimension of a witnessed support')
        records.append(QuadraticRecord(m, sources, spectrum, predicted))
    return tuple(records)


def quadratic_rank_three_refinements() -> tuple[RefinementCheck, ...]:
    """All C(6,3)*C(10,5) candidate supports, including those missing zero."""
    codec = grouped.hyperbolic_codec(2)
    ones = tuple(x for x in range(1 << codec.tree.width) if codec.label(x) is grouped.Label.ONE)
    zeros = tuple(x for x in range(1 << codec.tree.width) if codec.label(x) is grouped.Label.ZERO)
    results = tuple(check_refinement(codec, tuple(sorted(one_part + zero_part)))
                    for one_part in combinations(ones, 3) for zero_part in combinations(zeros, 5))
    require(not any(record.accepted for record in results), 'rank-three source attained quadratic 3/8')
    return results


@dataclass(frozen=True, slots=True)
class WitnessCheck:
    branch: grouped.Bias
    s: int | None
    expected_probability: Fraction
    source: SourceCheck


def quadratic_witness_checks(m: int) -> tuple[WitnessCheck, ...]:
    codec = grouped.hyperbolic_codec(m)
    results = []
    for witness in grouped.quadratic_witnesses(m):
        source = check_source(codec, witness.space, witness.expected_probability, check_inverse=True)
        require(source.inverse_rank == source.rank, 'full-depth witness inverse changed the rank')
        results.append(WitnessCheck(witness.branch, witness.s, witness.expected_probability, source))
    return tuple(results)


@dataclass(frozen=True, slots=True)
class RawData:
    sparse: tuple[SparseRecord, ...]
    graphs: GraphData
    quadratic: tuple[QuadraticRecord, ...]
    quadratic_refinements: tuple[RefinementCheck, ...]
    quadratic_witnesses: tuple[WitnessCheck, ...]


@dataclass(frozen=True, slots=True)
class SparseSummary:
    instances: int
    targets: int
    space_target_checks: int
    prefix_checks: int
    feasible_targets: int
    refinements_checked: int
    refinements_accepted: int


@dataclass(frozen=True, slots=True)
class GraphSummary:
    instances: int
    subspaces: int
    space_checks: int
    feasible_instances: int
    prefix_checks: int


@dataclass(frozen=True, slots=True)
class ObstructionCount:
    kind: inverse.FailureKind
    count: int


@dataclass(frozen=True, slots=True)
class QuadraticSummary:
    subspaces_checked: int
    refinements_checked: int
    refinements_accepted: int
    refinements_without_zero: int
    refinement_obstructions: tuple[ObstructionCount, ...]
    witnesses_checked: int
    inverse_witness_checks: int


@dataclass(frozen=True, slots=True)
class FileDigest:
    path: str
    sha256: str


@dataclass(frozen=True, slots=True)
class Summary:
    schema_version: int
    config: StudyConfig
    assumptions: tuple[str, ...]
    source_files: tuple[FileDigest, ...]
    sparse: SparseSummary
    graphs: GraphSummary
    quadratic: QuadraticSummary
    mismatches: int


@dataclass(frozen=True, slots=True)
class StudyResult:
    summary: Summary
    raw: RawData


def summarize(config: StudyConfig, raw: RawData) -> Summary:
    targets = tuple(target for record in raw.sparse for target in record.targets)
    refinements = tuple(refinement for target in targets for refinement in target.refinements)
    obstruction_counts = Counter(record.obstruction for record in raw.quadratic_refinements)
    quadratic_sources = tuple(source for record in raw.quadratic for source in record.sources)
    all_sources = (tuple(source for record in raw.sparse for source in record.sources)
                   + tuple(source for record in raw.graphs.records for source in record.prefix_checks)
                   + quadratic_sources + tuple(witness.source for witness in raw.quadratic_witnesses))
    mismatches = sum(source.probability != source.prefix_probability for source in all_sources)
    mismatches += sum(record.accepted != record.xor_closed for record in refinements + raw.quadratic_refinements)
    paths = (Path(grouped.__file__), Path(geometry.__file__), Path(inverse.__file__), Path(__file__))
    repo = Path(__file__).resolve().parents[3]
    digests = tuple(FileDigest(str(path.relative_to(repo)), hashlib.sha256(path.read_bytes()).hexdigest()) for path in paths)
    return Summary(1, config, (
        'Uniform homogeneous GF(2) subspaces only; zero is always sampled with positive mass.',
        'Leaf identities remain distinct in frozen geometry; the explicit immutable grouping is the observer.',
        'The first coordinate is the least significant integer bit.',
        'Sparse original tries are checked directly; full-depth expansion is validation only, at widths at most three.',
        'The quadratic grouping uses explicit full-depth trees, not a succinct-input encoding.',
        'Graphs use ordinary four-color backtracking independently of all linear-algebra checks.',
        'All graph subspaces at the configured width are counted; original-trie prefix checks use full space and a found witness.',
        'The larger quadratic case checks explicit witnesses only; no width-six subspace enumeration occurs.',
        'Finite checks validate the bounded instances only; they establish no novelty, performance, or native-query guarantee.',
    ), digests,
        SparseSummary(len(raw.sparse), len(targets), sum(len(record.sources) * len(record.targets) for record in raw.sparse),
                      sum(len(record.sources) for record in raw.sparse), sum(t.minimum_rank is not None for t in targets),
                      len(refinements), sum(record.accepted for record in refinements)),
        GraphSummary(len(raw.graphs.records), len(raw.graphs.spaces), len(raw.graphs.records) * len(raw.graphs.spaces),
                     sum(record.minimum_rank is not None for record in raw.graphs.records),
                     sum(len(record.prefix_checks) for record in raw.graphs.records)),
        QuadraticSummary(len(quadratic_sources), len(raw.quadratic_refinements),
                         sum(record.accepted for record in raw.quadratic_refinements),
                         sum(0 not in record.support for record in raw.quadratic_refinements),
                         tuple(ObstructionCount(kind, count) for kind, count in sorted(
                             obstruction_counts.items(), key=lambda item: item[0].value)),
                         len(raw.quadratic_witnesses),
                         sum(source.inverse_rank is not None for source in all_sources)), mismatches)


def run_study(config: StudyConfig) -> StudyResult:
    raw = RawData(sparse_study(config.sparse_widths), graph_study(config.graph_vertices),
                  quadratic_study(config.quadratic_ms),
                  quadratic_rank_three_refinements() if config.check_quadratic_rank_three else (),
                  quadratic_witness_checks(config.witness_m))
    return StudyResult(summarize(config, raw), raw)


def json_value(value: object) -> object:
    if isinstance(value, Fraction):
        return {'numerator': value.numerator, 'denominator': value.denominator}
    if isinstance(value, Enum):
        return value.value
    if is_dataclass(value):
        return {field.name: json_value(getattr(value, field.name)) for field in fields(value)}
    if isinstance(value, (tuple, list)):
        return [json_value(item) for item in value]
    return value


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', type=Path, default=Path(__file__).with_name('config.json'))
    parser.add_argument('--output-dir', type=Path, default=Path(__file__).parent)
    args = parser.parse_args(argv)
    config = read_config(json.loads(args.config.read_text(encoding='utf-8')))
    result = run_study(config)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for filename, value, indent in (('results.json', result.summary, 2), ('raw-results.json', result.raw, None)):
        args.output_dir.joinpath(filename).write_text(
            json.dumps(json_value(value), indent=indent, sort_keys=True) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
