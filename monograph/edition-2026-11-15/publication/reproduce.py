"""Verify the local packet, then reproduce its declared finite experiments."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import hashlib
import json
import math
from pathlib import Path
import platform
import subprocess
import sys


def packet_path(root: Path, relative: str) -> Path:
    path = (root / relative).resolve()
    if not path.is_relative_to(root.resolve()) or Path(relative).is_absolute():
        raise ValueError(f'Path escapes packet: {relative}')
    return path


def verify_manifest(root: Path) -> int:
    manifest = json.loads((root / 'MANIFEST.json').read_text())
    seen = set()
    for entry in manifest['files']:
        name = entry['path']
        if name in seen:
            raise ValueError(f'Duplicate manifest entry: {name}')
        seen.add(name)
        actual = hashlib.sha256(packet_path(root, name).read_bytes()).hexdigest()
        if actual != entry['sha256']:
            raise ValueError(f'Checksum mismatch: {name}')
    if not seen:
        raise ValueError('Empty manifest')
    return len(seen)


def same_result(actual, expected) -> bool:
    """Exact structured comparison except recorded floating entropy displays."""
    if type(actual) is not type(expected):
        return False
    if isinstance(expected, dict):
        return actual.keys() == expected.keys() and all(
            same_result(actual[key], value) for key, value in expected.items())
    if isinstance(expected, list):
        return len(actual) == len(expected) and all(
            same_result(a, e) for a, e in zip(actual, expected))
    if isinstance(expected, float):
        return math.isclose(actual, expected, rel_tol=0, abs_tol=1e-12)
    return actual == expected


@dataclass(frozen=True)
class Job:
    name: str
    cwd: str
    arguments: tuple[str, ...]
    expected: str | None = None
    ignore_top_level: tuple[str, ...] = ()

    @classmethod
    def from_dict(cls, raw: dict) -> Job:
        return cls(raw['name'], raw['cwd'], tuple(raw['arguments']),
                   raw.get('expected'), tuple(raw.get('ignore_top_level', ())))


def run_job(root: Path, job: Job, output: Path) -> dict:
    process = subprocess.run([sys.executable, *job.arguments],
                             cwd=packet_path(root, job.cwd), text=True,
                             capture_output=True, timeout=600)
    output.mkdir(parents=True, exist_ok=True)
    (output / f'{job.name}.stdout').write_text(process.stdout)
    (output / f'{job.name}.stderr').write_text(process.stderr)
    if process.returncode != 0:
        raise RuntimeError(f'{job.name} exited {process.returncode}; see logs')
    if job.expected is not None:
        actual = json.loads(process.stdout)
        expected = json.loads(packet_path(root, job.expected).read_text())
        for field in job.ignore_top_level:
            del actual[field]
            del expected[field]
        if not same_result(actual, expected):
            raise ValueError(f'{job.name}: scientific results differ from reference')
    return {'name': job.name, 'returncode': 0,
            'reference_compared': job.expected is not None}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify-only', action='store_true')
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    output = root / '_run'
    if not args.verify_only:
        (output / 'report.json').unlink(missing_ok=True)
    files = verify_manifest(root)
    if args.verify_only:
        print(json.dumps({'verified_files': files}))
        return
    jobs = [Job.from_dict(raw) for raw in
            json.loads((root / 'experiments.json').read_text())['jobs']]
    names = [job.name for job in jobs]
    if len(set(names)) != len(names):
        raise ValueError('Experiment names must be unique')
    results = [run_job(root, job, output) for job in jobs]
    report = {'python': platform.python_version(), 'platform': platform.platform(),
              'verified_files': files, 'jobs': results,
              'scope': 'Finite checks only; no formal proof or native Ribbon validation'}
    (output / 'report.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
