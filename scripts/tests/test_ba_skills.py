import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ba_skills import verify


class SnapshotProtectionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.skill = self.root / '.agents/skills/example'
        self.skill.mkdir(parents=True)
        (self.skill / 'SKILL.md').write_text('reviewed skill', encoding='utf-8')
        (self.root / 'ba').mkdir()
        lock = {'schemaVersion': 1, 'skills': {'example': {'files': {'SKILL.md': hashlib.sha256(b'reviewed skill').hexdigest()}}}}
        (self.root / 'ba/skill-lock.json').write_text(json.dumps(lock), encoding='utf-8')

    def test_reviewed_snapshot_passes_and_modified_source_is_preserved(self):
        verify(self.root)
        (self.skill / 'SKILL.md').write_text('local edits', encoding='utf-8')
        with self.assertRaises(ValueError):
            verify(self.root)
        self.assertEqual((self.skill / 'SKILL.md').read_text(), 'local edits')

    def test_missing_or_additional_files_are_rejected(self):
        (self.skill / 'private.txt').write_text('private input')
        with self.assertRaises(ValueError):
            verify(self.root)
        (self.skill / 'private.txt').unlink()
        (self.skill / 'SKILL.md').unlink()
        with self.assertRaises(ValueError):
            verify(self.root)

    def test_python_cache_is_not_part_of_runtime_snapshot(self):
        cache = self.skill / '__pycache__'
        cache.mkdir()
        (cache / 'example.pyc').write_bytes(b'cache')
        verify(self.root)

    def test_symlink_outside_snapshot_is_rejected(self):
        external = self.root / 'private.txt'
        external.write_text('not part of skill')
        (self.skill / 'private-link').symlink_to(external)
        with self.assertRaises(ValueError):
            verify(self.root)


if __name__ == '__main__':
    unittest.main()
