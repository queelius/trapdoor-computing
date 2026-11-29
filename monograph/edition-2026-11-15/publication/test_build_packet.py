"""The archived bytes must be the bytes verified against the source commit."""
import hashlib
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
import zipfile

import build_packet


class SnapshotChecks(unittest.TestCase):
    def test_concurrent_source_mutation_cannot_change_verified_payload(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            here = root / 'monograph/edition/publication'
            here.mkdir(parents=True)
            original = b'verified source bytes'
            (root / 'payload').write_bytes(original)
            (here / 'packet-spec.json').write_text(json.dumps({
                'files': [{'source': 'payload', 'destination': 'payload'}],
                'directories': [], 'extensions': [], 'excluded_names': [],
                'excluded_suffixes': []}))

            def concurrent_change(*args, **kwargs):
                (root / 'payload').write_bytes(b'changed after read')
                return SimpleNamespace(returncode=0, stdout=original)

            output = root / 'output'
            with patch.object(build_packet, '__file__', str(here / 'build_packet.py')), \
                    patch('sys.argv', ['build_packet.py', str(output)]), \
                    patch.object(build_packet.subprocess, 'check_output', return_value='a' * 40), \
                    patch.object(build_packet.subprocess, 'run', side_effect=concurrent_change):
                build_packet.main()
            self.assertEqual((output / 'payload').read_bytes(), original)
            pins = json.loads((output / 'SOURCE-PINS.json').read_text())
            self.assertEqual(pins['files'][0]['sha256'], hashlib.sha256(original).hexdigest())
            with zipfile.ZipFile(output.with_suffix('.zip')) as archive:
                self.assertEqual(archive.read('payload'), original)


if __name__ == '__main__':
    unittest.main()
