"""Run the pinned BA skill shipped with this workspace (Python standard library)."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
LOCK = Path('ba/skill-lock.json')


def skill_name(value):
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', value):
        raise ValueError('Invalid skill name')
    return value


def skill_files(folder):
    result = {}
    for file in sorted(folder.rglob('*')):
        relative = file.relative_to(folder)
        if '__pycache__' in relative.parts or file.suffix == '.pyc':
            continue
        if file.is_symlink():
            raise ValueError(f'Symlink not allowed in skill: {relative}')
        if file.is_file():
            result[relative.as_posix()] = hashlib.sha256(file.read_bytes()).hexdigest()
    return result


def verify(root=ROOT):
    lock = json.loads((root / LOCK).read_text(encoding='utf-8'))
    for name, entry in lock['skills'].items():
        folder = root / '.agents/skills' / skill_name(name)
        if skill_files(folder) != entry['files']:
            raise ValueError(f'{name}: snapshot differs from ba/skill-lock.json; preserve local edits before syncing from a reviewed workshop commit.')
    return lock


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['verify', 'check', 'doctor', 'package', 'render', 'audit'])
    parser.add_argument('--skill', default='bpmn-drawio', type=skill_name)
    args, extra = parser.parse_known_args()
    lock = verify()
    if args.command == 'verify':
        if extra:
            parser.error('verify does not accept extra arguments')
        print('Pinned skill snapshots: PASS')
        return
    if args.skill not in lock['skills']:
        raise ValueError(f'No pinned skill named {args.skill}')
    tools = {'check': 'run_checks.py', 'doctor': 'doctor.py', 'package': 'package_skill.py', 'render': 'render_drawio.py', 'audit': 'audit_drawio.py'}
    script = ROOT / '.agents/skills' / args.skill / 'scripts' / tools[args.command]
    raise SystemExit(subprocess.call([sys.executable, '-B', str(script), *extra], cwd=ROOT))


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, KeyError) as error:
        print(f'[ba] {error}', file=sys.stderr)
        raise SystemExit(1)
