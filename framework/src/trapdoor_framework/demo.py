"""A structured, runnable four-element parity-then-NOT demonstration."""
import argparse
from fractions import Fraction
import importlib.util
import json
import os
from pathlib import Path

from .analysis import analyze_channel, analyze_program
from .backends import PhfBackend, ReferenceBackend, RibbonBackend, idealized_output_law
from .execution import ExecutionMode, compile_program
from .representations import Codebook, Space
from .semantics import FiniteFunction, FiniteType, InputRef, Node, NodeRef, Program


def run_demo(ribbon_helper: Path | None = None) -> dict:
    """Run available real backends; report unavailable dependencies explicitly."""
    helper = Path(ribbon_helper or os.environ.get('TRAPDOOR_RIBBON_BRIDGE', 'build/native/ribbon_bridge')).resolve()
    phf_available = importlib.util.find_spec('phobic') is not None
    ribbon_available = helper.is_file() and os.access(helper, os.X_OK)
    four, bit = FiniteType('four', 4), FiniteType('bit', 2)
    parity = FiniteFunction('parity', (four,), bit, (0, 1, 0, 1))
    negate = FiniteFunction('not', (bit,), bit, (1, 0))
    program = Program((four,), (Node(parity, (InputRef(0),)), Node(negate, (NodeRef(0),))), (NodeRef(1),))
    inputs = (Codebook(Space(four, 4), tuple((i.to_bytes(4, 'big'), (i + 4).to_bytes(4, 'big')) for i in range(4))),)
    # This codec deliberately uses a small GF(2) span. It implies no privacy.
    nodes = tuple(Codebook(Space(bit, 4), ((bytes(4),), (b'\x00\x00\x00\x02',))) for _ in range(2))
    law = {(i,): Fraction(1, 4) for i in range(4)}
    choices = (
        ('reference', ReferenceBackend(), True, '', ExecutionMode.PUBLIC_ONLY),
        ('phf_token', PhfBackend(), phf_available, 'phobic is not installed', ExecutionMode.PUBLIC_ONLY),
        ('phf_masked', PhfBackend(masked=True), phf_available, 'phobic is not installed', ExecutionMode.ALLOW_TRUSTED),
        ('ribbon', RibbonBackend(helper), ribbon_available, f'native helper is unavailable: {helper}', ExecutionMode.PUBLIC_ONLY),
    )
    reports = []
    masking_rejected = None
    for name, backend, available, reason, mode in choices:
        if not available:
            reports.append({'name': name, 'available': False, 'reason': reason})
            continue
        if isinstance(backend, PhfBackend) and backend.masked:
            try:
                compile_program(program, inputs, nodes, (backend, backend), ExecutionMode.PUBLIC_ONLY)
            except ValueError:
                masking_rejected = True
            else:
                raise RuntimeError('masked PHF unexpectedly compiled for public-only execution')
        plan = compile_program(program, inputs, nodes, (backend, backend), mode)
        exact = analyze_program(program, plan, inputs, nodes[-1:], law)
        executions = []
        for value in range(4):
            for word in inputs[0].representations(value):
                result = plan.run((word,))
                executions.append({'latent_input': [value], 'encoded_input': word.hex(),
                                   'expected': list(program.evaluate((value,))),
                                   'decoded': [nodes[-1].decode(output) for output in result.outputs],
                                   'public_trace': [{'node_index': event.node_index,
                                                     'inputs': [item.hex() for item in event.inputs],
                                                     'response': event.response.hex(),
                                                     'form': event.output_port.form.value} for event in result.trace]})
        report = {'name': name, 'available': True, 'cases': exact.cases,
                  'mode': mode.value, 'error_probability': str(exact.error_probability),
                  'recovery_steps': list(plan.recovery_steps), 'executions': executions,
                  'observation': {'prior_guessing': str(exact.observation.prior_guessing),
                                  'posterior_guessing': str(exact.observation.posterior_guessing),
                                  'mutual_information_bits': exact.observation.mutual_information_bits}}
        if isinstance(backend, RibbonBackend):
            report['idealized_span_laws'] = []
            for step, book in zip(plan.steps, nodes, strict=True):
                span = idealized_output_law(step.artifact.stored_words, book)
                report['idealized_span_laws'].append({'rank': span.rank, 'span_size': span.span_size,
                    'decoded_masses': [str(mass) for mass in span.decoded_masses],
                    'rejection_mass': str(span.rejection_mass),
                    'evidence_kind': span.evidence[0].kind.value,
                    'assumption': 'Uniform draw from the stored-word span; not actual ribbon non-member uniformity or adaptive security.'})
        reports.append(report)
    identity = analyze_channel({(i, i): Fraction(1, 8) for i in range(8)})
    return {'example': 'four-element parity then NOT', 'backends': reports,
            'public_only_masking_rejected': masking_rejected,
            'observation_scope': 'Conditional on the supplied finite ensemble, codebooks, fixed built artifacts and observer; no hidden-key cryptographic security claim.',
            'representation_law': 'Uniform representations per root value, conditionally independent across distinct root ports; graph reuse shares the sampled bytes.',
            'identity_channel': {'prior_guessing': str(identity.prior_guessing),
                                 'posterior_guessing': str(identity.posterior_guessing),
                                 'mutual_information_bits': identity.mutual_information_bits}}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ribbon-helper', type=Path, help='path to the compiled pinned native ribbon helper')
    args = parser.parse_args()
    print(json.dumps(run_demo(args.ribbon_helper), indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
