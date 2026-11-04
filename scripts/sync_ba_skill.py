"""Refresh a runtime snapshot from the clean, committed published-skill repo."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import urlsplit
from zipfile import ZipFile

from ba_skills import ROOT, LOCK, skill_name, verify


def git(source, *args):
    return subprocess.check_output(['git', '-C', str(source), *args], text=True).strip()


def sync(root, source, name='bpmn-drawio'):
    name = skill_name(name)
    lock = verify(root)  # Refuse to overwrite unrecorded runtime edits.
    source = source.resolve()
    if not (source / '.git').exists():
        raise ValueError('Published skill source must be an independent Git repository/submodule')
    if git(source, 'status', '--porcelain'):
        raise ValueError('Published skill source has local changes; review and commit them before sync')
    commit = git(source, 'rev-parse', 'HEAD')
    remote = git(source, 'remote', 'get-url', 'origin')
    url = urlsplit(remote)
    if not re.fullmatch(r'git@[A-Za-z0-9.-]+:[A-Za-z0-9_./-]+', remote):
        if url.scheme != 'https' or not url.hostname or url.username or url.password or url.query or url.fragment:
            raise ValueError('Published skill origin must be an SSH Git URL or HTTPS URL without credentials; local machine paths cannot be recorded')
    skill = source / 'skills' / name
    version = (skill / 'VERSION').read_text(encoding='utf-8').strip()
    subprocess.run([sys.executable, '-B', str(skill / 'scripts/run_checks.py')], cwd=source, check=True, stdout=subprocess.DEVNULL)
    parent = root / '.agents/skills'
    with tempfile.TemporaryDirectory(prefix='.ba-sync-', dir=parent) as temp:
        temp = Path(temp)
        output = temp / 'candidate'
        subprocess.run([sys.executable, '-B', str(skill / 'scripts/package_skill.py'), '--output-dir', str(output)], cwd=source, check=True, stdout=subprocess.DEVNULL)
        archive = output / f'{name}-{version}-candidate.zip'
        stage = temp / name
        stage.mkdir()
        with ZipFile(archive) as package:
            manifest = json.loads(package.read(f'{name}/MANIFEST.json'))
            hashes = manifest['files']
            if manifest['name'] != name or manifest['version'] != version:
                raise ValueError('Candidate identity differs from published source')
            if set(package.namelist()) != set(hashes) | {f'{name}/MANIFEST.json'}:
                raise ValueError('Candidate contains undeclared files')
            files = {}
            for path, digest in hashes.items():
                parts = PurePosixPath(path).parts
                if not parts or parts[0] != name or '..' in parts or len(parts) < 2:
                    raise ValueError('Unsafe candidate path')
                data = package.read(path)
                if hashlib.sha256(data).hexdigest() != digest:
                    raise ValueError('Candidate hash mismatch')
                relative = Path(*parts[1:])
                target = stage / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
                files[relative.as_posix()] = digest
        lock['skills'][name] = {'repository': remote, 'commit': commit, 'version': version, 'files': files}
        pending = temp / 'skill-lock.json'
        pending.write_text(json.dumps(lock, indent=2) + '\n', encoding='utf-8')
        destination = parent / name
        backup = temp / 'previous'
        previous = destination.exists()
        if previous:
            destination.rename(backup)
        try:
            stage.rename(destination)
            os.replace(pending, root / LOCK)
        except Exception:
            if destination.exists():
                shutil.rmtree(destination)
            if previous:
                backup.rename(destination)
            raise
    print(f'Synced {name} at {commit}. Review runtime/lock diffs; no push, tag or release performed.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=ROOT / 'workshops/drawio-diagram-skills')
    parser.add_argument('--skill', type=skill_name, default='bpmn-drawio')
    args = parser.parse_args()
    try:
        sync(ROOT, args.source, args.skill)
    except (ValueError, OSError, KeyError, subprocess.CalledProcessError) as error:
        print(f'[ba-sync] {error}', file=sys.stderr)
        raise SystemExit(1)
