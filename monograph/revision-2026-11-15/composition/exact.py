"""Exact finite correctness experiments, using only the Python standard library."""
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
import json
from pathlib import Path


@dataclass(frozen=True)
class Atom:
    value: int
    token: int
    mass: Fraction


@dataclass(frozen=True)
class Stage:
    latent: tuple[int, ...]
    table: tuple[int, ...]
    decoder: tuple[int | None, ...]
    standalone: tuple[Atom, ...]


def probability(atoms, predicate):
    return sum((atom.mass for atom in atoms if predicate(atom)), Fraction())


def validate_atoms(atoms, stage):
    if not atoms or any(atom.mass < 0 for atom in atoms):
        raise ValueError('Atoms must be nonempty and nonnegative')
    if sum(atom.mass for atom in atoms) != 1:
        raise ValueError('Atom masses must sum to one')
    if any(not (0 <= atom.value < len(stage.latent)
                and 0 <= atom.token < len(stage.table)) for atom in atoms):
        raise ValueError('Atom outside declared domain')


def analyze(initial, stages):
    if not stages:
        raise ValueError('At least one stage is required')
    for stage in stages:
        if not stage.table or any(not 0 <= token < len(stage.decoder)
                                  for token in stage.table):
            raise ValueError('Table must be total into the decoder domain')
        validate_atoms(stage.standalone, stage)
    for first, second in zip(stages, stages[1:]):
        if len(first.decoder) != len(second.table):
            raise ValueError('Token widths must match at a boundary')
        if any(not 0 <= value < len(second.latent) for value in first.latent):
            raise ValueError('Latent interfaces must match')
    validate_atoms(initial, stages[0])
    records = []
    for atom in initial:
        value, token = atom.value, atom.token
        correctness = []
        for stage in stages:
            value, token = stage.latent[value], stage.table[token]
            correctness.append(stage.decoder[token] == value)
        records.append((atom.mass, tuple(correctness)))
    survival = [Fraction(1)]
    for length in range(1, len(stages) + 1):
        survival.append(sum((mass for mass, flags in records
                             if all(flags[:length])), Fraction()))
    conditional = [None if previous == 0 else 1 - current / previous
                   for previous, current in zip(survival, survival[1:])]
    standalone = [probability(stage.standalone, lambda atom:
                              stage.decoder[stage.table[atom.token]]
                              != stage.latent[atom.value]) for stage in stages]
    advertised = Fraction(1)
    for error in standalone:
        advertised *= 1 - error
    final_error = sum((mass for mass, flags in records if not flags[-1]), Fraction())
    masking = sum((mass for mass, flags in records if flags[-1] and not all(flags)), Fraction())
    return {'standalone_errors': standalone, 'conditional_errors': conditional,
            'prefix_survival': survival, 'final_error': final_error,
            'all_good_failure': 1 - survival[-1], 'masked_failure': masking,
            'unsupported_standalone_product': 1 - advertised,
            'atoms': len(initial)}


def atom_from_json(raw):
    return Atom(raw['value'], raw['token'], Fraction(raw['mass']))


def load_scenario(raw):
    stages = tuple(Stage(tuple(stage['latent']), tuple(stage['table']),
                         tuple(stage['decoder']), tuple(map(atom_from_json, stage['standalone'])))
                   for stage in raw['stages'])
    return tuple(map(atom_from_json, raw['initial'])), stages


def independent_flags(rates):
    """Exact outcome quotient of independent Bernoulli failures."""
    if any(not 0 <= rate <= 1 for rate in rates):
        raise ValueError('Rates must be probabilities')
    worlds = []
    for flags in product((False, True), repeat=len(rates)):
        mass = Fraction(1)
        for failure, rate in zip(flags, rates):
            mass *= rate if failure else 1 - rate
        worlds.append((flags, mass))
    return worlds


def flag_results(rates):
    worlds = independent_flags(rates)
    return {'rates': rates, 'worlds': [{'failures': flags, 'mass': mass}
                                     for flags, mass in worlds],
            'absorbing_error': sum((mass for flags, mass in worlds if any(flags)), Fraction()),
            'bit_flip_error': sum((mass for flags, mass in worlds if sum(flags) % 2), Fraction()),
            'masking_mass': sum((mass for flags, mass in worlds
                                if any(flags) and not sum(flags) % 2), Fraction())}


def run(config_path):
    config = json.loads(Path(config_path).read_text())
    return {'method': 'exhaustive finite enumeration with rational arithmetic; no random seed',
            'scenarios': {raw['name']: analyze(*load_scenario(raw)) for raw in config['scenarios']},
            'independent_flag_models': [flag_results(tuple(Fraction(rate) for rate in rates))
                                        for rates in config['independent_rates']]}


if __name__ == '__main__':
    print(json.dumps(run(Path(__file__).with_name('config.json')), default=str, indent=2))
