"""Assemble the explicitly selected local author-review packet; never upload."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import zipfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path, help='New output directory; must not exist')
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    repository = here.parents[2]
    spec = json.loads((here / 'packet-spec.json').read_text())
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    selected = list(spec['files'])
    for entry in spec['directories']:
        source = repository / entry['source']
        for path in sorted(source.rglob('*')):
            relative = path.relative_to(source)
            if (path.is_file() and path.suffix in spec['extensions']
                    and not any(part in spec['excluded_names'] for part in relative.parts)
                    and not any(path.name.endswith(s) for s in spec['excluded_suffixes'])):
                selected.append({'source': str(path.relative_to(repository)),
                                 'destination': str(Path(entry['destination']) / relative)})
    destinations = set()
    pins = []
    head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=repository,
                                   text=True).strip()
    for entry in selected:
        source = (repository / entry['source']).resolve()
        destination = (output / entry['destination']).resolve()
        if not source.is_relative_to(repository) or not destination.is_relative_to(output):
            raise ValueError('Packet path escapes its declared root')
        if entry['destination'] in destinations:
            raise ValueError(f'Duplicate destination: {entry["destination"]}')
        destinations.add(entry['destination'])
        data = source.read_bytes()
        committed = subprocess.run(['git', 'show', f'{head}:{entry["source"]}'],
                                   cwd=repository, capture_output=True)
        if committed.returncode != 0 or committed.stdout != data:
            raise ValueError(f'Source not frozen at HEAD: {entry["source"]}')
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(data)
        pins.append({'source': entry['source'], 'destination': entry['destination'],
                     'sha256': hashlib.sha256(data).hexdigest()})
    provenance = {'source_commit': head, 'source_repository':
                  'https://github.com/queelius/trapdoor-computing',
                  'status': 'local author-review packet; not published', 'files': pins}
    (output / 'SOURCE-PINS.json').write_text(json.dumps(provenance, indent=2) + '\n')
    files = [{'path': str(path.relative_to(output)),
              'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}
             for path in sorted(output.rglob('*')) if path.is_file()]
    (output / 'MANIFEST.json').write_text(json.dumps(
        {'schema_version': 1, 'source_commit': head, 'files': files}, indent=2) + '\n')
    archive = output.with_suffix('.zip')
    if archive.exists():
        raise FileExistsError(archive)
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED) as bundle:
        for path in sorted(output.rglob('*')):
            if path.is_file():
                bundle.write(path, path.relative_to(output))
    print(json.dumps({'source_commit': head, 'files': len(files), 'archive': str(archive),
                      'archive_sha256': hashlib.sha256(archive.read_bytes()).hexdigest()}))


if __name__ == '__main__':
    main()
