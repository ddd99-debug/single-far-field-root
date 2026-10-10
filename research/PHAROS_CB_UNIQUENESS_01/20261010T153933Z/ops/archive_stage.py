"""Mechanical, project-scoped archive and fresh-remote byte verification.

This does not assess mathematics, fabricate acceptance, or publish a branch.
Run only when the native project main has saved its actual delivery.
"""
from pathlib import Path
import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile

OPS = Path('/home/ddd/src/Pharos/runtime/ops/20261010T153933Z')
STAGE = json.loads((OPS / 'stage.json').read_text())
PROJECT = Path(STAGE['project_dir'])
WORKTREE = Path(STAGE['worktree'])
REL = STAGE['archive_relative_path']
DEST = WORKTREE / REL
BRANCH = STAGE['branch']
REMOTE = 'https://github.com/ddd99-debug/single-far-field-root.git'

def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()

def git(*args, cwd=WORKTREE):
    result = subprocess.run(['git', *args], cwd=cwd, capture_output=True, check=True)
    return result.stdout

def digest(data):
    return hashlib.sha256(data).hexdigest()

def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')

def check_scope():
    if git('branch', '--show-current').decode().strip() != BRANCH:
        raise RuntimeError('Archive checkout is on the wrong branch')
    git('merge-base', '--is-ancestor', STAGE['task_commit'], 'HEAD')
    changed = git('diff', '--name-only', STAGE['task_commit'], '--').decode().splitlines()
    changed += git('ls-files', '--others', '--exclude-standard').decode().splitlines()
    outside = [p for p in changed if not p.startswith(REL + '/')]
    if outside:
        raise RuntimeError('Changes outside the allowed result tree: ' + repr(outside))

def included_files():
    # Fixed mathematical and operational records only. Never traverse auth/config
    # homes, local_memory, arbitrary logs, or papers outside explicit frozen packets.
    roots = [
        ('delivery', ''),
        ('worker_report', 'evidence/worker_report'),
        ('results', 'evidence/results'),
        ('reviews', 'evidence/reviews'),
        ('review_packets', 'evidence/review_packets'),
        ('checkpoints', 'evidence/checkpoints'),
        ('control_notes', 'evidence/control_notes'),
        ('tasks', 'evidence/tasks'),
        ('fact_graph/facts', 'evidence/fact_graph/facts'),
        ('fact_graph/_revoked', 'evidence/fact_graph/_revoked'),
        ('verifier/runs', 'evidence/verifier/runs'),
        ('computation', 'evidence/computation'),
        ('literature/notes', 'evidence/literature/notes'),
        ('materials/task_packet', 'inputs/task_packet'),
    ]
    singles = [
        'PROBLEM.md', 'INPUT_SNAPSHOT.md', 'ENVIRONMENT.md', 'ROUTES.md',
        'STAGE.json', 'FINAL_READY.json', 'OPS_LAUNCH_NOTE.md',
        'literature/SURVEY.md', 'materials/INDEX.md', 'materials/INPUT_MANIFEST.json',
        'expert_guidance/INSTRUCTIONS.md', 'expert_guidance/GUIDANCE.md',
        'fact_graph/revocation_log.jsonl', 'fact_graph/glossary.json',
        'delivery/CHECKSUMS.sha256', 'delivery/STATE_DELTA.json',
        'delivery/RESULT.md', 'delivery/ENVIRONMENT.md',
    ]
    entries = []
    for src_rel, dst_rel in roots:
        src = PROJECT / src_rel
        if not src.exists():
            continue
        for f in sorted(src.rglob('*')):
            if f.is_symlink():
                # Only the pre-existing, verified material-by-id aliases may
                # be materialized. All other archive symlinks remain forbidden.
                alias_rel = f.relative_to(src)
                original = PROJECT / 'materials/by-id' / f.name
                resolved = f.resolve(strict=True)
                allowed_alias = (
                    src_rel == 'delivery'
                    and alias_rel.parent == Path('inputs/materials/by-id')
                    and resolved.is_relative_to((src / 'inputs/materials').resolve())
                    and resolved.is_file()
                    and original.is_symlink()
                    and f.read_bytes() == original.read_bytes())
                if not allowed_alias:
                    raise RuntimeError('Refusing archive symlink: ' + str(f))
            if f.is_file():
                rel = Path(dst_rel) / f.relative_to(src)
                if rel == Path('CHECKSUMS.sha256'):
                    continue  # Recomputed over the actual final archive.
                entries.append((f, rel))
    for name in singles:
        src = PROJECT / name
        if src.is_symlink():
            raise RuntimeError('Refusing archive symlink: ' + str(src))
        if src.is_file():
            rel = Path('evidence/project') / name
            entries.append((src, rel))
    return entries

def copy_stage():
    check_scope()
    mandatory = ['RESULT.md', 'STATEMENT.md', 'PROOF.md', 'STATE_DELTA.json',
                 'DEPENDENCY_GRAPH.mmd', 'INPUT_SNAPSHOT.md', 'ENVIRONMENT.md', 'ROUTES.md']
    absent = [p for p in mandatory if not (PROJECT / 'delivery' / p).is_file()]
    if absent or not (PROJECT / 'FINAL_READY.json').is_file():
        raise RuntimeError('Native delivery is not ready: ' + repr(absent))
    if DEST.exists() and any(DEST.iterdir()):
        raise RuntimeError('Archive already contains files; review explicitly before resync')
    entries = included_files()
    seen = set()
    manifest = []
    for src, rel in entries:
        if str(rel) in seen:
            raise RuntimeError('Duplicate archive destination: ' + str(rel))
        seen.add(str(rel))
        data = src.read_bytes()
        out = DEST / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(data)
        record = {'source': str(src.relative_to(PROJECT)),
                  'archive': rel.as_posix(), 'bytes': len(data), 'sha256': digest(data)}
        if src.is_symlink():
            record['original_alias_target'] = str(src.readlink())
            record['archive_representation'] = 'regular file; exact verified target bytes'
        manifest.append(record)
    write_json(DEST / 'evidence/ARCHIVE_COPY_MANIFEST.json',
               {'at': now(), 'project': STAGE['project'], 'files': manifest})
    return {'copied': len(manifest), 'destination': str(DEST)}

def checksum_stage():
    check_scope()
    files = sorted(p for p in DEST.rglob('*') if p.is_file() and p != DEST / 'CHECKSUMS.sha256')
    if any(p.is_symlink() for p in DEST.rglob('*')):
        raise RuntimeError('Archive has a symlink')
    lines = [digest(p.read_bytes()) + '  ' + p.relative_to(DEST).as_posix() for p in files]
    (DEST / 'CHECKSUMS.sha256').write_text('\n'.join(lines) + '\n')
    return {'files_hashed': len(files), 'manifest_sha256': digest((DEST / 'CHECKSUMS.sha256').read_bytes())}

def secret_scan():
    patterns = {
        'OpenAI_token_shape': re.compile(rb'\bsk-[A-Za-z0-9_-]{24,}'),
        'GitHub_token_shape': re.compile(rb'\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})'),
        'JWT_shape': re.compile(rb'\beyJ[A-Za-z0-9_-]{12,}\.[A-Za-z0-9_-]{12,}\.[A-Za-z0-9_-]{12,}\b'),
        'private_key': re.compile(rb'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----'),
    }
    alerts = []
    for p in sorted(DEST.rglob('*')):
        if p.is_file():
            for label, pattern in patterns.items():
                if pattern.search(p.read_bytes()):
                    alerts.append({'file': p.relative_to(DEST).as_posix(), 'pattern': label})
    result = {'at': now(), 'alerts': alerts, 'scope': str(DEST), 'no_secret_values_printed': True}
    write_json(OPS / 'archive-secret-scan.json', result)
    if alerts:
        raise RuntimeError('Potential secret patterns require review; see path-only scan report')
    return result

def audit_inputs():
    manifest = json.loads((PROJECT / 'materials/INPUT_MANIFEST.json').read_text())
    records = []
    for item in manifest['prompt_files']:
        path = PROJECT / item['project_path']
        data = path.read_bytes()
        records.append({'path': item['project_path'], 'sha256': digest(data),
                        'expected_sha256': item['sha256'],
                        'bytes_match': len(data) == item['bytes'],
                        'hash_match': digest(data) == item['sha256']})
    for item in manifest['sources']:
        if not item.get('loaded'):
            continue
        path = PROJECT / item['suggested_project_path']
        data = path.read_bytes()
        records.append({'source_id': item['source_id'],
                        'path': item['suggested_project_path'], 'sha256': digest(data),
                        'expected_sha256': item['sha256'],
                        'bytes_match': len(data) == item['bytes'],
                        'hash_match': digest(data) == item['sha256']})
    task = (PROJECT / 'materials/task_packet/TASK.md').read_text()
    problem = task.split('## 2. 不可变的数学目标\n', 1)[1].split('\n## 3.', 1)[0]
    directions = task.split('## 0. 操作者意图、权限与持续约束\n', 1)[1].split('\n## 1.', 1)[0]
    expected = ('# PHAROS_CB_UNIQUENESS_01 固定目标\n\n' + problem
                + '\n\n## 操作者持续约束（执行包原文）\n\n' + directions
                + '\n\n## 固定来源\n\n完整执行细则：materials/task_packet/'
                + 'TASK.md；先读 RESEARCH_REVIEW.md 和 SOURCE_MAP.json。数学输入固定为 '
                + STAGE['baseline'] + '，任务包固定为 ' + STAGE['task_commit']
                + '。材料索引：materials/INDEX.md；哈希与原始路径：materials/INPUT_MANIFEST.json。\n').encode()
    data = (PROJECT / 'PROBLEM.md').read_bytes()
    records.append({'path': 'PROBLEM.md', 'expected_basis': 'Original prepare.py recipe; verbatim TASK sections 2 and 0',
                    'sha256': digest(data), 'expected_sha256': digest(expected),
                    'bytes_match': len(data) == len(expected), 'hash_match': data == expected})
    result = {'at': now(), 'task_commit': STAGE['task_commit'],
              'mathematical_baseline': STAGE['baseline'], 'files': records,
              'all_loaded_input_hashes_match': all(r['hash_match'] and r['bytes_match'] for r in records)}
    write_json(OPS / 'staged-input-readback.json', result)
    if not result['all_loaded_input_hashes_match']:
        raise RuntimeError('An immutable input file changed')
    return {'at': result['at'], 'files_checked': len(records), 'all_loaded_input_hashes_match': True}

def remote_readback(expected, receipt_label):
    check_scope()
    if not re.fullmatch('[0-9a-f]{40}', expected):
        raise ValueError('Expected a full commit SHA')
    if git('rev-parse', 'HEAD').decode().strip() != expected:
        raise RuntimeError('Local HEAD differs from requested final commit')
    if git('status', '--porcelain').strip():
        raise RuntimeError('Archive checkout must be clean before remote readback')
    # A fresh object database proves bytes came from the remote, not local Git.
    with tempfile.TemporaryDirectory(prefix='pharos-cb-readback-', dir=str(OPS)) as temp:
        fresh = Path(temp)
        git('init', '--quiet', cwd=fresh)
        git('remote', 'add', 'origin', REMOTE, cwd=fresh)
        git('fetch', '--quiet', '--depth=1', 'origin', 'refs/heads/' + BRANCH, cwd=fresh)
        received = git('rev-parse', 'FETCH_HEAD', cwd=fresh).decode().strip()
        if received != expected:
            raise RuntimeError('Remote branch tip differs from the expected commit')
        names = git('ls-tree', '-r', '--name-only', received, '--', REL, cwd=fresh).decode().splitlines()
        local_names = sorted(REL + '/' + p.relative_to(DEST).as_posix()
                             for p in DEST.rglob('*') if p.is_file())
        if sorted(names) != local_names:
            raise RuntimeError('Remote and local file sets differ')
        records = []
        for name in sorted(names):
            remote_bytes = git('show', received + ':' + name, cwd=fresh)
            local_bytes = (WORKTREE / name).read_bytes()
            if remote_bytes != local_bytes:
                raise RuntimeError('Remote byte mismatch: ' + name)
            records.append({'path': name, 'bytes': len(remote_bytes), 'sha256': digest(remote_bytes),
                            'git_blob': git('rev-parse', received + ':' + name, cwd=fresh).decode().strip(),
                            'byte_equal': True})
        result = {'at': now(), 'remote': REMOTE, 'branch': BRANCH, 'expected_commit': expected,
                  'remote_commit': received, 'fresh_remote_fetch': True,
                  'file_count': len(records), 'all_files_byte_equal': True, 'files': records}
        write_json(OPS / (receipt_label + '.json'), result)
        return {'at': result['at'], 'commit': received, 'file_count': len(records),
                'all_files_byte_equal': True, 'receipt': str(OPS / (receipt_label + '.json'))}

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=['plan', 'copy', 'checksum', 'scan', 'input-audit', 'readback'])
    parser.add_argument('--commit')
    parser.add_argument('--receipt-label', default='remote-final-readback')
    args = parser.parse_args()
    if args.action == 'plan':
        result = {'selected_files': len(included_files()), 'destination': str(DEST)}
    elif args.action == 'copy':
        result = copy_stage()
    elif args.action == 'checksum':
        result = checksum_stage()
    elif args.action == 'scan':
        result = secret_scan()
    elif args.action == 'input-audit':
        result = audit_inputs()
    else:
        result = remote_readback(args.commit, args.receipt_label)
    print(json.dumps(result, ensure_ascii=False))
