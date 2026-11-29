"""Regression checks for corrupted packets and incorrect result acceptance."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from reproduce import Job, main, packet_path, run_job, same_result, verify_manifest


class PacketChecks(unittest.TestCase):
    def test_failed_rerun_does_not_leave_an_old_success_report(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / '_run').mkdir()
            report = root / '_run/report.json'
            report.write_text('{"status": "old success"}')
            (root / 'MANIFEST.json').write_text('{"files": []}')
            with patch('reproduce.__file__', str(root / 'reproduce.py')), \
                    patch('sys.argv', ['reproduce.py']), self.assertRaises(ValueError):
                main()
            self.assertFalse(report.exists())

    def test_manifest_detects_changed_bytes_and_missing_files(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'payload').write_bytes(b'original')
            (root / 'MANIFEST.json').write_text(json.dumps({'files': [
                {'path': 'payload', 'sha256': hashlib.sha256(b'original').hexdigest()}]}))
            self.assertEqual(verify_manifest(root), 1)
            (root / 'payload').write_bytes(b'modified')
            with self.assertRaises(ValueError):
                verify_manifest(root)
            (root / 'payload').unlink()
            with self.assertRaises(FileNotFoundError):
                verify_manifest(root)

    def test_paths_cannot_escape_packet(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ('../outside', '/etc/passwd'):
                with self.assertRaises(ValueError):
                    packet_path(root, name)

    def test_empty_and_duplicate_manifest_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'MANIFEST.json').write_text('{"files": []}')
            with self.assertRaises(ValueError):
                verify_manifest(root)
            (root / 'payload').write_bytes(b'x')
            entry = {'path': 'payload', 'sha256': hashlib.sha256(b'x').hexdigest()}
            (root / 'MANIFEST.json').write_text(json.dumps({'files': [entry, entry]}))
            with self.assertRaises(ValueError):
                verify_manifest(root)

    def test_exact_counts_and_declared_float_tolerance(self):
        self.assertFalse(same_result({'worlds': 493}, {'worlds': 494}))
        self.assertFalse(same_result([True], [1]))
        self.assertFalse(same_result({'a': 1}, {'a': 1, 'b': 2}))
        self.assertTrue(same_result([0.5 + 1e-14], [0.5]))
        self.assertFalse(same_result([0.5 + 1e-6], [0.5]))

    def test_successful_process_with_wrong_result_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'expected.json').write_text('{"worlds": 493}')
            job = Job('wrong', '.', ('-c', 'print(\'{"worlds": 492}\')'),
                      'expected.json')
            with self.assertRaises(ValueError):
                run_job(root, job, root / '_run')

    def test_failed_command_and_declared_metadata_difference(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            failed = Job('failed', '.', ('-c', 'raise SystemExit(3)'))
            with self.assertRaises(RuntimeError):
                run_job(root, failed, root / '_run')
            (root / 'expected.json').write_text('{"worlds": 493, "python": "old"}')
            good = Job.from_dict({'name': 'good', 'cwd': '.',
                'arguments': ['-c', 'print(\'{"worlds": 493, "python": "new"}\')'],
                'expected': 'expected.json', 'ignore_top_level': ['python']})
            self.assertTrue(run_job(root, good, root / '_run')['reference_compared'])


if __name__ == '__main__':
    unittest.main()
