"""Use the full local BA-Exam factory; export only packaged skill products."""
import argparse
import os
from pathlib import Path
import re
import subprocess
import sys

from ba_skills import ROOT, skill_name


def run_factory(command, root=ROOT, factory=None, published=None, name='bpmn-drawio', extra=()):
    name = skill_name(name)
    factory = Path(factory or os.environ.get('BA_FACTORY_ROOT') or root / 'workshops/BA-Exam').resolve()
    exporter = factory / 'phat-hanh/dong_bo_repo_cong_khai.py'
    if not (factory / '.git').exists() or not (factory / 'AGENTS.md').is_file() or not exporter.is_file():
        raise ValueError('Full local BA-Exam factory not found. Import it separately or pass --factory PATH / BA_FACTORY_ROOT. It is intentionally not included in GitHub clones.')
    skill = factory / 'skills' / name
    if command == 'check':
        args = [skill / 'scripts/run_checks.py', *extra]
    elif command in ('diagram', 'packet'):
        args = [skill / 'scripts' / ('diagrams.py' if command == 'diagram' else 'packet.py'), *extra]
    elif command == 'package':
        version = (skill / 'VERSION').read_text(encoding='utf-8').strip()
        if not re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+(?:-[a-z0-9.]+)?', version):
            raise ValueError('Invalid skill version')
        args = [skill / 'scripts/package_skill.py', '--output-dir', factory / 'phat-hanh' / name / version, *extra]
    elif command == 'export':
        if extra:
            raise ValueError('Export accepts --factory/--published/--skill only; examples are not exported by this adapter')
        published = Path(published or root / 'workshops/drawio-diagram-skills').resolve()
        if not (published / '.git').exists():
            raise ValueError('Published skill Git repository not found')
        if published == factory:
            raise ValueError('Factory and published repository must be different folders')
        args = [exporter, '--repo', published, '--skill', name, '--khong-vi-du']
    elif command == 'doctor':
        drawio = factory / 'vendor/drawio'
        if not drawio.is_dir():
            raise ValueError('Factory draw.io source is missing. Transfer the vendor checkout or fetch the pinned commit explicitly; no automatic download was performed.')
        args = [skill / 'scripts/doctor.py', '--drawio-root', drawio, '--output-dir', root / 'ba-output/factory-doctor', *extra]
    elif command in ['eval-validate', 'eval-plan', 'eval-docs']:
        script = factory / 'bo-ba-agent-eval/scripts/kit.py'
        if not script.is_file():
            raise ValueError('Local BA evaluation design kit has not been initialized in this factory')
        operation = {'eval-validate': 'validate', 'eval-plan': 'plan', 'eval-docs': 'render-docs'}[command]
        args = [script, operation, '--workspace', root, *extra]
    else:
        raise ValueError('Unknown factory command')
    subprocess.run([sys.executable, '-B', *map(str, args)], cwd=factory, check=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['check', 'diagram', 'packet', 'package', 'export', 'doctor', 'eval-validate', 'eval-plan', 'eval-docs'])
    parser.add_argument('--factory', type=Path)
    parser.add_argument('--published', type=Path)
    parser.add_argument('--skill', type=skill_name, default='bpmn-drawio')
    args, extra = parser.parse_known_args()
    try:
        run_factory(args.command, factory=args.factory, published=args.published, name=args.skill, extra=extra)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        print(f'[ba-factory] {error}', file=sys.stderr)
        raise SystemExit(1)
