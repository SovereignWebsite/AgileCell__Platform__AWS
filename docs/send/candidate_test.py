"""Offline acceptance tests. Run python3 -B candidate_test.py PATH_TO_522192cd."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


HERE = Path(__file__).resolve().parent
CHECKER = HERE / 'verify-send.py'
MANIFEST = HERE / 'candidate.json'
CHECKOUT = os.environ.get('SEND_SOURCE_DIR')


def invoke(*args, root=None):
    return subprocess.run([sys.executable, '-B', CHECKER, root or CHECKOUT, *args], capture_output=True)


class CandidateReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not CHECKOUT:
            raise unittest.SkipTest('Set SEND_SOURCE_DIR to the pinned Send checkout')

    def test_fixed_source(self):
        result = invoke('--candidate', MANIFEST)
        self.assertEqual(result.returncode, 0)
        review = json.loads(result.stdout)
        self.assertTrue(review['candidate_matches'])
        self.assertFalse(review['deployable'])
        self.assertEqual(review['files_checked'], 10)
        self.assertEqual(review['append_handlers'], 12)

    def test_reproducible_and_review_only(self):
        expected = MANIFEST.read_bytes()
        for _ in range(2):
            self.assertEqual(invoke('--emit-candidate').stdout, expected)
        candidate = json.loads(expected)
        self.assertEqual(candidate['pilot']['functions'], ['User'])
        self.assertIsNone(candidate['pilot']['approvedAccount'])
        self.assertIsNone(candidate['pilot']['approvedRegion'])
        self.assertTrue(candidate['missingReleaseEvidence'])
        self.assertFalse(candidate['deployable'])
        self.assertEqual(len(candidate['source']['reviewedFilesSha256']), 7)
        self.assertEqual(len(candidate['upstreamBuild']['requirements']), 6)
        fixture = candidate['exampleOnly']
        self.assertEqual(fixture['bucket'], f"sws-send-{fixture['account']}-{fixture['region']}")

    def reject(self, old, new):
        baseline = MANIFEST.read_bytes()
        self.assertEqual(baseline.count(old), 1)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'other.json'
            path.write_bytes(baseline.replace(old, new))
            result = invoke('--candidate', path)
            self.assertEqual(result.returncode, 1)
            review = json.loads(result.stdout)
            self.assertFalse(review['candidate_matches'])
            self.assertTrue(review['source_matches'])
            self.assertFalse(review['matches'])
            self.assertNotIn(new, result.stdout + result.stderr)

    def test_scope_changes(self):
        self.reject(b'"User"', b'"User", "Admin"')
        self.reject(b'"approvedAccount": null', b'"approvedAccount": "other"')
        self.reject(b'"approvedRegion": null', b'"approvedRegion": "us-east-1"')
        self.reject(b'sws-send-twin-new-us-east-1', b'sws-send-twin-new-us-west-2')

    def test_untrusted_build(self):
        self.reject(b'cp313', b'cp312')
        self.reject(b'fastapi-mcp==0.4.0', b'other-package')
        self.reject(b'522192cdb262551bd495452b4503869ce306690c', b'unreviewed-commit')

    def test_no_self_approval(self):
        self.reject(b'"deployable": false', b'"deployable": true')
        self.reject(b'"deployable": false', b'"deployable": true, "deployable": false')
        self.reject(b'"simulated": true', b'"simulated": true, "extra": "do-not-echo"')

    def test_missing_source_emits_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = invoke('--emit-candidate', root=tmp)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, b'')


if __name__ == '__main__':
    if len(sys.argv) > 1 and not sys.argv[1].startswith('-'):
        CHECKOUT = Path(sys.argv.pop(1)).resolve(strict=True)
    if not CHECKOUT:
        raise SystemExit('Supply the pinned Send checkout or set SEND_SOURCE_DIR')
    unittest.main()
