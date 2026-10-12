"""Exact finite identity experiments with reused or independent bit keys.

The observer sees ciphertext input bytes and declared public context. Artifact
contents are outside this projection; this makes no artifact secrecy claim.
"""
from fractions import Fraction
from itertools import product
import json
from typing import Hashable

from .backends.reference import ReferenceBackend
from .ensembles import AnalysisWorld, PublicView, analyze_ensemble
from .execution import compile_program
from .representations import Codebook, Space
from .semantics import FiniteFunction, FiniteType, InputRef, Node, NodeRef, Program


def build_identity_ensemble(
    key_groups: tuple[Hashable, ...], *, reveal_keys: bool = False,
) -> tuple[Program, tuple[AnalysisWorld, ...]]:
    """Build one identity node per input and all uniform key-group worlds.

    Equal group labels reuse a key; distinct labels draw independent keys.
    Revealed context lists keys in first-occurrence group order. Nominal spaces
    are shared across alternative hypotheses, never mixed within an execution.
    """
    key_groups = tuple(key_groups)
    if not key_groups:
        raise ValueError('an identity ensemble needs at least one input key group')
    groups = tuple(dict.fromkeys(key_groups))
    bit = FiniteType('bit', 2)
    identity = FiniteFunction('identity', (bit,), bit, (0, 1))
    program = Program(
        (bit,) * len(key_groups),
        tuple(Node(identity, (InputRef(index),)) for index in range(len(key_groups))),
        tuple(NodeRef(index) for index in range(len(key_groups))),
    )
    input_spaces = tuple(Space(bit, 1) for _ in key_groups)
    output_spaces = tuple(Space(bit, 1) for _ in key_groups)
    law = {values: Fraction(1, bit.cardinality ** len(key_groups))
           for values in product(range(bit.cardinality), repeat=len(key_groups))}
    worlds = []
    for keys in product(range(bit.cardinality), repeat=len(groups)):
        by_group = dict(zip(groups, keys, strict=True))
        words = tuple(tuple((bytes([value ^ by_group[group]]),)
                            for value in range(bit.cardinality)) for group in key_groups)
        inputs = tuple(Codebook(space, encoding) for space, encoding
                       in zip(input_spaces, words, strict=True))
        outputs = tuple(Codebook(space, encoding) for space, encoding
                        in zip(output_spaces, words, strict=True))
        plan = compile_program(program, inputs, outputs, (ReferenceBackend(),) * len(key_groups))
        worlds.append(AnalysisWorld(
            Fraction(1, bit.cardinality ** len(groups)), plan, inputs, outputs, law,
            public_context=keys if reveal_keys else (),
        ))
    return program, tuple(worlds)


def ciphertext_inputs(view: PublicView) -> tuple[Hashable, tuple[bytes, ...]]:
    """Project these identity graphs to declared context and root input bytes.

    The default PublicView also carries public responses and nominal ports.
    This deliberate projection omits them and does not hide artifacts for a
    real evaluator. Callers must declare any additional visible side information.
    """
    return view.public_context, tuple(event.inputs[0] for event in view.trace)


def run_demo() -> dict:
    """Execute the four exact finite experiments using the reference backend."""
    experiments = []
    for name, groups, reveal in (
        ('one bit, hidden key', (0,), False),
        ('one bit, revealed key', (0,), True),
        ('two bits, reused key', (0, 0), False),
        ('two bits, independent keys', (0, 1), False),
    ):
        program, worlds = build_identity_ensemble(groups, reveal_keys=reveal)
        result = analyze_ensemble(program, worlds, observer=ciphertext_inputs)
        channel = result.observation
        report = {
            'name': name, 'key_groups': list(groups), 'keys_revealed': reveal,
            'worlds': len(worlds), 'cases': result.cases,
            'error_probability': str(result.error_probability),
            'prior_guessing': str(channel.prior_guessing),
            'posterior_guessing': str(channel.posterior_guessing),
            'mutual_information_bits': channel.mutual_information_bits,
            'per_world_posterior_guessing': [str(world.observation.posterior_guessing)
                                           for world in result.per_world],
            'per_world_mutual_information_bits': [world.observation.mutual_information_bits
                                                for world in result.per_world],
            'joint_observations': [
                {'latent_input': list(latent), 'public_context': list(context),
                 'ciphertext_inputs': [word.hex() for word in ciphertext], 'mass': str(mass)}
                for (latent, (context, ciphertext)), mass in channel.joint.items()
            ],
        }
        if len(groups) == 2:
            agreement = sum((mass for (latent, (_, ciphertext)), mass in channel.joint.items()
                             if (latent[0] == latent[1]) == (ciphertext[0] == ciphertext[1])), Fraction())
            report['ciphertext_equality_agreement_probability'] = str(agreement)
        experiments.append(report)
    return {
        'observer_scope': {
            'included': ['ciphertext input bytes', 'declared public context'],
            'default_view_includes_nominal_port_metadata': True,
            'projection_includes_nominal_port_metadata': False,
        },
        'assumptions': {
            'input_law': 'Independent uniform latent bits, independent of the uniform key groups.',
            'key_law': 'Independent uniform bits per distinct key group; shared groups reuse one key.',
            'encoding': 'One byte for x XOR k, one representation per latent bit.',
            'execution': 'Reference-backed identity nodes; exact member execution and trusted decoding.',
            'nominal_spaces': 'Shared across alternative worlds, compatible within each execution.',
            'artifact_visibility': 'Artifact contents and fingerprints are outside this declared projection; no artifact secrecy is asserted.',
            'security_claim': 'Exact finite-model observations only; no general cryptographic security theorem.',
        },
        'experiments': experiments,
    }


def main() -> None:
    print(json.dumps(run_demo(), indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
