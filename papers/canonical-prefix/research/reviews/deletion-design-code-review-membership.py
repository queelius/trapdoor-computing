"""Focused re-review of affine membership and ambient-width preprocessing fix."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--root', type=Path, required=True)
parser.add_argument('--output', type=Path, required=True)
args = parser.parse_args()
path = args.root / 'research/experiments/deletion-design/design.py'
spec = importlib.util.spec_from_file_location('code_review_new_membership', path)
d = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = d
spec.loader.exec_module(d)
checks = 0
for width in range(5):
    for space in d.geometry.all_subspaces(width):
        # Raw XOR set, rather than production membership, supplies the answer.
        points = {0}
        for generator in space.basis:
            points |= {point ^ generator for point in tuple(points)}
        for value in range(1 << width):
            assert d._in_span(value, space.basis) == (value in points)
            checks += 1
assert checks == 1225
codec = d.PrefixCodec(256, (d.Leaf(0, 0),))
slot = d.AffineSlot(codec.leaves[0], 0, tuple(1 << bit for bit in range(256)))
instance = d.Instance(codec, d.Subspace(256, ()), (slot,))
result = d.optimize(instance, 1)
assert instance.choices == ((0,),)
assert (result.value, result.rows, result.transitions) == (0, (0,), 1)
report = {'passed': True, 'exhaustive_membership_checks': checks,
          'membership_widths': list(range(5)), 'high_width': 256,
          'required_rank': 0, 'affine_direction_rank': 256,
          'legal_choices': [[0]], 'optimizer_rows': list(result.rows),
          'optimizer_value': [result.value.numerator, result.value.denominator],
          'optimizer_transitions': result.transitions,
          'design_sha256': hashlib.sha256(path.read_bytes()).hexdigest()}
args.output.write_text(json.dumps(report, sort_keys=True, indent=2) + '\n')
print(json.dumps(report, sort_keys=True))
