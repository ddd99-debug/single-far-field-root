"""Mechanical, project-scoped archive and fresh-remote byte verification.

This does not assess mathematics, fabricate acceptance, or publish a branch.
Run only after actual reports/decision and stopped-stage delivery exist.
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

OPS = Path('/home/ddd/src/Pharos/runtime/ops/20261010T193451Z')
STAGE = json.loads((OPS / 'stage.json').read_text())
PROJECT = Path(STAGE['project_dir'])
CURRENT_STAGE = Path(STAGE['stage_dir'])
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
    # Stage-owned material only. Native current-run actor/fact records are
    # selected separately by actual timestamp/provenance before archive commit.
    entries=[]
    if (CURRENT_STAGE/'delivery').exists():
        for f in sorted((CURRENT_STAGE/'delivery').rglob('*')):
            if f.is_symlink(): raise RuntimeError('Refusing archive symlink: '+str(f))
            if f.is_file():
                rel=f.relative_to(CURRENT_STAGE/'delivery')
                if rel!=Path('CHECKSUMS.sha256'): entries.append((f,rel))
                if len(rel.parts)==1:
                    entries.append((f,Path('evidence/delivery_originals')/rel))
    for f in sorted(CURRENT_STAGE.rglob('*')):
        rel=f.relative_to(CURRENT_STAGE)
        if rel.parts[0]=='delivery':continue
        if f.is_symlink():raise RuntimeError('Refusing archive symlink: '+str(f))
        if f.is_file():
            dest=rel if rel.parts[0]=='inputs' else Path('evidence/stage')/rel
            entries.append((f,dest))
    return entries

def copy_stage():
    check_scope()
    mandatory=['RESULT.md','STATE_DELTA.json','GO_DECISION.md','ROUTES.md','STATEMENT.md','PROOF.md']
    absent=[p for p in mandatory if not (CURRENT_STAGE/'delivery'/p).is_file()]
    # Readiness is not a prerequisite for stopping. An incomplete-gate delivery
    # explicitly records missing reports; it must never invent them.
    if absent or not (OPS/'STOPPED.json').is_file():
        raise RuntimeError('Stopped-stage delivery is not reviewable: '+repr(absent))
    if DEST.exists() and any(DEST.iterdir()):
        raise RuntimeError('Archive already populated; review before resync')
    manifest=[];seen=set()
    for f,rel in included_files():
        data=f.read_bytes();out=DEST/rel
        if str(rel) in seen:
            if out.read_bytes()!=data:raise RuntimeError('Conflicting archive path '+str(rel))
            continue
        seen.add(str(rel))
        out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(data)
        manifest.append({'source':str(f.relative_to(CURRENT_STAGE)),'archive':rel.as_posix(),'bytes':len(data),'sha256':digest(data)})
    write_json(DEST/'evidence/ARCHIVE_COPY_MANIFEST.json',{'at':now(),'stage':STAGE['stage_id'],'files':manifest})
    return {'copied':len(manifest),'destination':str(DEST)}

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
    manifest=json.loads((CURRENT_STAGE/'INPUT_MANIFEST.json').read_text())
    records=[]
    for r in manifest['files']:
        path=PROJECT/r['project_path'];data=path.read_bytes()
        good=len(data)==r['bytes'] and digest(data)==r['sha256']
        records.append({'project_path':r['project_path'],'expected_sha256':r['sha256'],'actual_sha256':digest(data),'match':good})
    packet=CURRENT_STAGE/'inputs/task_packet'
    for line in (packet/'CHECKSUMS.sha256').read_text().splitlines():
        h,rel=line.split('  ',1);data=(packet/rel).read_bytes()
        records.append({'packet_path':rel,'expected_sha256':h,'actual_sha256':digest(data),'match':h==digest(data)})
    r={'at':now(),'task_commit':STAGE['task_commit'],'mathematical_baseline':STAGE['baseline'],'files':records,'all_hashes_match':all(x['match'] for x in records)}
    write_json(OPS/'staged-input-readback.json',r)
    if not r['all_hashes_match']:raise RuntimeError('Immutable stage input changed')
    return {'files_checked':len(records),'all_hashes_match':True}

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
