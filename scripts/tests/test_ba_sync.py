import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ba_skills import ROOT, skill_files, verify
from sync_ba_skill import sync


class WorkshopSyncTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        base = Path(self.temp.name)
        self.root = base / 'workspace'
        self.source = base / 'workshop'
        self.source.mkdir()
        self.name = 'bpmn-drawio'
        self.runtime = self.root / '.agents/skills' / self.name
        shutil.copytree(ROOT / '.agents/skills' / self.name, self.runtime)
        shutil.copytree(self.runtime, self.source / 'skills' / self.name)
        for args in [('init', '-b', 'main'), ('config', 'user.name', 'Test'), ('config', 'user.email', 'test@example.invalid'), ('remote', 'add', 'origin', 'git@github.com:example/skills.git'), ('add', '.')]:
            self.git(*args)
        self.git('-c', 'commit.gpgsign=false', 'commit', '-m', 'fixture')
        self.lock = self.root / 'ba/skill-lock.json'
        self.lock.parent.mkdir()
        self.lock.write_text(json.dumps({'schemaVersion': 1, 'skills': {self.name: {'files': skill_files(self.runtime)}}}), encoding='utf-8')

    def git(self, *args):
        return subprocess.check_output(['git', '-C', str(self.source), *args], text=True, stderr=subprocess.DEVNULL).strip()

    def change_source(self, commit=True):
        readme = self.source / 'skills' / self.name / 'README.md'
        with readme.open('a') as file:
            file.write('\nReviewed workshop documentation update.\n')
        if commit:
            self.git('add', '.')
            self.git('-c', 'commit.gpgsign=false', 'commit', '-m', 'reviewed update')

    def test_sync_tracks_committed_source_and_keeps_runtime_verifiable(self):
        self.change_source()
        sync(self.root, self.source)
        lock = verify(self.root)
        self.assertEqual(lock['skills'][self.name]['commit'], self.git('rev-parse', 'HEAD'))
        self.assertEqual((self.runtime / 'README.md').read_bytes(), (self.source / 'skills' / self.name / 'README.md').read_bytes())

    def test_dirty_workshop_is_rejected_before_runtime_changes(self):
        before = skill_files(self.runtime)
        self.change_source(commit=False)
        with self.assertRaisesRegex(ValueError, 'local changes'):
            sync(self.root, self.source)
        self.assertEqual(skill_files(self.runtime), before)

    def test_unrecorded_runtime_edits_are_preserved(self):
        file = self.runtime / 'README.md'
        file.write_text('local runtime edit', encoding='utf-8')
        with self.assertRaises(ValueError):
            sync(self.root, self.source)
        self.assertEqual(file.read_text(), 'local runtime edit')

    def test_failed_lock_replace_rolls_back_runtime_and_preserves_lock(self):
        before = skill_files(self.runtime)
        original = self.lock.read_bytes()
        self.change_source()
        with patch('sync_ba_skill.os.replace', side_effect=OSError('simulated lock write failure')):
            with self.assertRaises(OSError):
                sync(self.root, self.source)
        self.assertEqual(skill_files(self.runtime), before)
        self.assertEqual(self.lock.read_bytes(), original)


if __name__ == '__main__':
    unittest.main()
