"""Isolated read-only adapter to the old pinned builder; actual-seed features."""
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[2]
OLD = HERE.parent / 'native-law-deletion'
PIN = 'be92fa6f1ea982f0758851e830e3a9aee94ee357'
NAME = 'fixed_geometry_readonly_native_adapter'
if NAME not in sys.modules:
    spec = importlib.util.spec_from_file_location(NAME, OLD / 'native.py')
    legacy = importlib.util.module_from_spec(spec)
    sys.modules[NAME] = legacy
    spec.loader.exec_module(legacy)
legacy = sys.modules[NAME]
Artifact = legacy.Artifact


def ensure_native():
    build = HERE / 'build'
    subprocess.run(['cmake', '-S', str(HERE), '-B', str(build), '-DCMAKE_BUILD_TYPE=Release'],
                   check=True, capture_output=True)
    subprocess.run(['cmake', '--build', str(build), '-j2'], check=True, capture_output=True)
    return build / 'fixed_geometry_builder'


def frozen_configurations():
    expected = json.loads((ROOT / 'research/native-law-validation.json').read_text())['experiment']['sha256']
    raw = (OLD / 'results.json').read_bytes()
    if digest(raw) != expected:
        raise ValueError('prior results differ from the independently validated frozen digest')
    report = json.loads(raw)
    configs = [c for c in report['configurations'] if c['family'] == 'long']
    if len(configs) != 4 or any(len(c['pairs']) != 64 for c in configs):
        raise ValueError('frozen four long fixture configurations required')
    return configs


class Native(legacy.Probe):
    def lookup_benchmark(self, artifact, queries, *, repeats=2):
        if not isinstance(repeats, int) or not 1 <= repeats <= 3 or not 1 <= len(queries) <= 1000000:
            raise ValueError('invalid benchmark budget')
        payload = (b'FGB1' + legacy.blob(artifact.serialize()) + legacy.u64(repeats)
                   + legacy.u64(len(queries)) + b''.join(legacy.blob(key) for key in queries))
        response = subprocess.run([str(self.executable.parent / 'fixed_geometry_lookup_benchmark')],
                                  input=payload, capture_output=True)
        if response.returncode:
            raise ValueError(response.stderr.decode().strip())
        reader = legacy.Reader(response.stdout)
        if reader.take(4) != b'FGB1' or reader.integer() != repeats:
            raise ValueError('invalid benchmark response')
        timings = tuple(reader.integer() for _ in range(repeats))
        counts = {}
        for _ in range(reader.integer()):
            value, count = reader.integer(), reader.integer()
            if value in counts or not 0 <= value < 1 << 32 or count <= 0:
                raise ValueError('invalid benchmark count')
            counts[value] = count
        reader.end()
        if sum(counts.values()) != len(queries):
            raise ValueError('benchmark query mass mismatch')
        return {'cpp_lookup_aggregation_nanoseconds': timings, 'counts': counts,
                'protocol_bytes': len(payload) + len(response.stdout)}

    def features(self, keys, *, seed, rows):
        if not isinstance(seed, int) or not 0 <= seed < 1 << 64:
            raise ValueError('uint64 actual seed required')
        if not isinstance(rows, int) or not 64 <= rows <= 1000000:
            raise ValueError('invalid rows')
        if any(not isinstance(key, bytes) for key in keys) or len(keys) > 1000000:
            raise ValueError('bounded byte keys required')
        payload = (b'FGF1' + legacy.u64(seed) + legacy.u64(rows) + legacy.u64(len(keys))
                   + b''.join(legacy.blob(key) for key in keys))
        response = subprocess.run([str(self.executable.parent / 'fixed_geometry_features')],
                                  input=payload, capture_output=True)
        if response.returncode:
            raise ValueError(response.stderr.decode().strip())
        reader = legacy.Reader(response.stdout)
        if reader.take(4) != b'FGF1' or reader.integer() != len(keys):
            raise ValueError('invalid feature response')
        features = tuple((reader.integer(), reader.integer()) for key in keys)
        reader.end()
        return features


def digest(data):
    return hashlib.sha256(data).hexdigest()
