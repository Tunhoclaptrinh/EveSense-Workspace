from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ba_factory import run_factory


class FactoryAdapterTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.factory = self.root / 'private-factory'
        (self.factory / '.git').mkdir(parents=True)  # No remote is required.
        (self.factory / 'AGENTS.md').write_text('Private factory rules')
        self.scripts = self.factory / 'skills/bpmn-drawio/scripts'
        self.scripts.mkdir(parents=True)
        self.exporter = self.factory / 'phat-hanh/dong_bo_repo_cong_khai.py'
        self.exporter.parent.mkdir()
        self.exporter.write_text('')
        (self.scripts / 'run_checks.py').write_text('from pathlib import Path\nPath("factory-check.ok").write_text("passed")\n')
        self.published = self.root / 'published'
        (self.published / '.git').mkdir(parents=True)

    def test_full_factory_checks_run_without_origin_in_its_own_folder(self):
        run_factory('check', root=self.root, factory=self.factory)
        self.assertEqual((self.factory / 'factory-check.ok').read_text(), 'passed')
        self.assertFalse((self.root / 'factory-check.ok').exists())

    def test_missing_factory_does_not_fall_back_to_published_repo(self):
        with self.assertRaisesRegex(ValueError, 'Full local BA-Exam'):
            run_factory('check', root=self.root, factory=self.published)

    def test_export_requires_separate_product_and_preserves_private_material(self):
        private = self.factory / 'bai-tap/private.pdf'
        private.parent.mkdir()
        private.write_bytes(b'private source')
        self.exporter.write_text('''import argparse
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--repo', type=Path, required=True)
p.add_argument('--skill', required=True)
p.add_argument('--khong-vi-du', action='store_true', required=True)
a=p.parse_args()
(a.repo/'exported-skill.txt').write_text(a.skill)
''')
        run_factory('export', root=self.root, factory=self.factory, published=self.published)
        self.assertEqual((self.published / 'exported-skill.txt').read_text(), 'bpmn-drawio')
        self.assertFalse((self.published / 'bai-tap').exists())
        self.assertEqual(private.read_bytes(), b'private source')
        with self.assertRaises(ValueError):
            run_factory('export', root=self.root, factory=self.factory, published=self.factory)

    def test_missing_vendor_does_not_download_or_create_a_checkout(self):
        with self.assertRaisesRegex(ValueError, 'draw.io source is missing'):
            run_factory('doctor', root=self.root, factory=self.factory)
        self.assertFalse((self.factory / 'vendor').exists())

    def test_eval_adapter_routes_only_to_local_design_tools(self):
        with self.assertRaisesRegex(ValueError, 'has not been initialized'):
            run_factory('eval-plan', root=self.root, factory=self.factory)
        script = self.factory / 'bo-ba-agent-eval/scripts/kit.py'
        script.parent.mkdir(parents=True)
        script.write_text('''import argparse
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('command', choices=['validate','plan','render-docs'])
p.add_argument('--workspace', type=Path, required=True)
a=p.parse_args()
(a.workspace/'eval-design-check.txt').write_text(a.command)
''')
        run_factory('eval-plan', root=self.root, factory=self.factory)
        self.assertEqual((self.root / 'eval-design-check.txt').read_text(), 'plan')

    def test_diagram_adapter_uses_selected_local_skill_and_forwards_paths(self):
        scripts = self.factory / 'skills/ba-diagram-design/scripts'
        scripts.mkdir(parents=True)
        for command, filename in [('diagram', 'diagrams.py'), ('packet', 'packet.py')]:
            (scripts / filename).write_text('import sys\nfrom pathlib import Path\nPath(sys.argv[1]).write_text(sys.argv[2])\n')
            destination = self.root / f'{command}.ok'
            run_factory(command, root=self.root, factory=self.factory, name='ba-diagram-design', extra=(destination, 'forwarded argument with spaces'))
            self.assertEqual(destination.read_text(), 'forwarded argument with spaces')


if __name__ == '__main__':
    unittest.main()
