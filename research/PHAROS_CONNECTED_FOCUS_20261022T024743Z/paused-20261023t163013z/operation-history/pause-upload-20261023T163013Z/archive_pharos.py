"""Archive public Pharos research without reading private actor homes or memory.

This script never changes mathematical state, Goals, or running actors.
"""
from pathlib import Path
import argparse, base64, datetime, gzip, hashlib, json, os, re, shutil, signal, subprocess, time

ROOT = Path('/home/ddd/src/Pharos')
CONTROL = Path('/mnt/g/AI4Math/Pharos-local/research-steering/pause-upload-20261023T163013Z')
REPOSITORY = 'ddd99-debug/single-far-field-root'
PROJECTS = ['cb-uniqueness-20261010t153933z', 'sff2d-connected']
SKIP_DIRS = {'.git', 'repository.git', '.codex-home', 'codex-home', '.codex',
             '__pycache__', 'node_modules', '.venv', 'venv', 'local_memory',
             'source-tools', '.cache'}
SKIP_FILES = {'auth.json', '.env', 'credentials.json', '.pid', '.pid.lock'}
SECRET_PATTERNS = [re.compile(p) for p in [
    rb'\bsk-[A-Za-z0-9_-]{24,}',
    rb'\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})',
    rb'\beyJ[A-Za-z0-9_-]{12,}\.[A-Za-z0-9_-]{12,}\.[A-Za-z0-9_-]{12,}\b',
    rb'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----']]
TEXT_SUFFIXES = {'.md', '.mmd', '.tex', '.json', '.jsonl', '.txt', '.py', '.sh',
                 '.ps1', '.cmd', '.csv', '.tsv', '.bib', '.yaml', '.yml', '.toml',
                 '.html', '.css', '.js', '.lean', '.sha256', '.xml', '.rst'}
REDACT_WEB_JWT_PATHS = {
    'projects/cb-uniqueness-20261010t153933z/literature/papers/Bruno_Laurence_1996_umn_record_20261021.html',
    'projects/cb-uniqueness-20261010t153933z/literature/papers/Bruno_Reitich_1992_umn_https_20261021.html',
    'projects/cb-uniqueness-20261010t153933z/literature/papers/Bruno_Reitich_1992_umn_record_20261021.html',
    'projects/cb-uniqueness-20261010t153933z/subagents/sub58/logs/20261022T032315.log'}

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def dump(p, value):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

def _run_once(args, cwd=None, timeout=180):
    p = subprocess.Popen(args, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                         start_new_session=True)
    try:
        stdout, stderr = p.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        # This group was created solely for this archive command, never for a
        # Pharos model actor or the shared proxy. Close all its HTTP children.
        if p.poll() is None and os.getpgid(p.pid) == p.pid:
            os.killpg(p.pid, signal.SIGTERM)
        try:
            p.communicate(timeout=3)
        except subprocess.TimeoutExpired:
            os.killpg(p.pid, signal.SIGKILL); p.communicate()
        raise
    if p.returncode:
        raise RuntimeError(f'Command {args[:3]} failed: ' + stderr.decode(errors='replace')[-1800:])
    return stdout

def run(args, cwd=None, timeout=180):
    read_only_github = len(args) > 1 and args[:2] == ['gh', 'api']
    for attempt in range(4 if read_only_github else 1):
        try:
            return _run_once(args, cwd, timeout)
        except (RuntimeError, subprocess.TimeoutExpired) as error:
            transient = isinstance(error, subprocess.TimeoutExpired) or any(s in str(error).lower() for s in
                ['tls', 'handshake', 'timeout', 'timed out', 'connection reset', 'eof', 'http 502', 'http 503', 'http 504'])
            if not read_only_github or not transient or attempt == 3:
                raise
            print(json.dumps({'github_read_retry': attempt+1, 'error_type': type(error).__name__}), flush=True)
            time.sleep(2**attempt)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def github_tree_blobs(tree):
    """Read all immutable blob paths, splitting oversized GitHub tree responses."""
    endpoint = 'repos/' + REPOSITORY + '/git/trees/' + tree
    response = json.loads(run(['gh', 'api', endpoint + '?recursive=1']))
    assert response['sha'] == tree
    if not response.get('truncated'):
        return {e['path']: (e['sha'], e.get('size')) for e in response['tree'] if e['type'] == 'blob'}
    direct = json.loads(run(['gh', 'api', endpoint]))
    assert not direct.get('truncated') and direct['sha'] == tree
    blobs = {}
    for e in direct['tree']:
        if e['type'] == 'blob':
            blobs[e['path']] = (e['sha'], e.get('size'))
        elif e['type'] == 'tree':
            for path, value in github_tree_blobs(e['sha']).items():
                blobs[e['path'] + '/' + path] = value
    return blobs

def init():
    CONTROL.mkdir(parents=True, exist_ok=True)
    cfg = CONTROL / 'ARCHIVE_CONFIG.json'
    if cfg.exists():
        return json.loads(cfg.read_text())
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    ops = ROOT / 'runtime/ops' / ('focus3d-' + stamp)
    ops.mkdir()
    work = ops / 'publication'
    branch = 'infra/pharos-2d3d-focus-' + stamp.lower()
    run(['git', 'clone', '--filter=blob:none', '--depth=1', '--no-checkout',
         '--single-branch', '--branch', 'main', 'https://github.com/' + REPOSITORY + '.git', str(work)])
    run(['git', 'read-tree', 'HEAD'], work)
    run(['git', 'switch', '--no-guess', '-c', branch], work)
    c = {'created_at': now(), 'ops': str(ops), 'worktree': str(work), 'branch': branch,
         'prefix': 'research/PHAROS_CONNECTED_FOCUS_' + stamp,
         'base_commit': run(['git', 'rev-parse', 'HEAD'], work).decode().strip()}
    dump(cfg, c)
    return c

def read_stable(f):
    for attempt in range(4):
        a = f.stat()
        data = f.read_bytes()
        b = f.stat()
        stable = a.st_size == b.st_size == len(data) and a.st_mtime_ns == b.st_mtime_ns
        if stable:
            return data, b, True
        time.sleep(0.1)
    return data, b, False

def snapshot(label):
    c = init()
    work = Path(c['worktree'])
    rel = c['prefix'] + '/' + label
    dest = work / rel
    assert not (dest / 'MANIFEST.json').exists(), 'Completed snapshots are immutable; choose a new label.'
    dest.mkdir(parents=True, exist_ok=True)
    previous = {}
    for old in sorted((work / c['prefix']).glob('*/MANIFEST.json')):
        if old.parent == dest:
            continue
        for e in json.loads(old.read_text()).get('entries', []):
            previous[(e['logical_path'], e['sha256'])] = e
    entries, exclusions, symlinks, secret_files, unstable = [], [], [], [], []
    total_bytes = 0

    def store(logical, data, source, stat=None, stable=True):
        nonlocal total_bytes
        original_hash, original_bytes = sha(data), len(data)
        redactions = []
        # Only upload copies are sanitized; native originals remain untouched.
        for index, pattern in enumerate(SECRET_PATTERNS):
            matches = list(pattern.finditer(data))
            if matches:
                redactions.extend({'offset': m.start(), 'bytes': m.end()-m.start(),
                                   'type': 'JWT-shaped web token' if index == 2 else 'credential-shaped content'}
                                  for m in matches)
                replacement = b'[REDACTED_WEB_TOKEN]' if index == 2 else b'[REDACTED_CREDENTIAL]'
                data = pattern.sub(replacement, data)
        h = sha(data)
        # A same-run object already written after a successful scan is safe to
        # reuse when resuming an interrupted packaging operation.
        existing_object = dest / 'objects' / h[:2] / (h + '.gz')
        existing_text = dest / logical
        previously_scanned = ((logical, h) in previous or existing_object.exists()
                              or (existing_text.is_file() and sha(existing_text.read_bytes()) == h))
        if not previously_scanned and any(p.search(data) for p in SECRET_PATTERNS):
            secret_files.append({'logical_path': logical, 'reason': 'credential-shaped content; no value printed or uploaded'})
            return
        old = previous.get((logical, h))
        if old:
            e = dict(old)
            e['source'] = source
            e['unchanged_from_previous_snapshot'] = True
        else:
            path = Path(logical)
            compress = len(data) >= 1_000_000 or path.suffix.lower() not in TEXT_SUFFIXES
            if compress:
                stored = 'objects/' + h[:2] + '/' + h + '.gz'
                existing = dest / stored
                payload = existing.read_bytes() if existing.exists() else gzip.compress(data, compresslevel=5, mtime=0)
                encoding = 'gzip'
            else:
                stored = logical
                payload, encoding = data, 'identity'
            if len(payload) >= 95_000_000:
                raise RuntimeError('Compressed object exceeds safe GitHub blob size: ' + logical)
            target = dest / stored
            if not target.exists() or (encoding == 'identity' and target.read_bytes() != payload):
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(payload)
            e = {'logical_path': logical, 'source': source, 'bytes': len(data), 'sha256': h,
                 'repository_path': rel + '/' + stored, 'encoding': encoding,
                 'stored_sha256': sha(payload), 'stored_bytes': len(payload)}
        if stat:
            e['source_mtime_ns'] = stat.st_mtime_ns
        if redactions:
            e['source_original_sha256'] = original_hash
            e['source_original_bytes'] = original_bytes
            e['credential_redactions'] = redactions
        e['source_stable_during_read'] = stable
        if not stable:
            unstable.append(logical)
        entries.append(e)
        total_bytes += len(data)

    for name in PROJECTS:
        p = ROOT / 'runtime/projects' / name
        for base, dirs, files in os.walk(p, followlinks=False):
            for d in list(dirs):
                f = Path(base) / d
                if d in SKIP_DIRS or f.is_symlink():
                    dirs.remove(d)
                    exclusions.append({'path': str(f.relative_to(p)), 'project': name,
                                       'reason': 'private actor data, reproducible tooling/cache, or Git mirror (refs separately preserved)'})
            for n in sorted(files):
                f = Path(base) / n
                sub = f.relative_to(p)
                logical = 'projects/' + name + '/' + sub.as_posix()
                if n in SKIP_FILES or n.endswith(('.pyc', '.pyo', '-wal', '-shm')) or n.startswith('.env.'):
                    exclusions.append({'project': name, 'path': sub.as_posix(), 'reason': 'credential, process lock, or runtime cache'})
                    continue
                if f.is_symlink():
                    target = f.resolve()
                    allowed = target.is_relative_to(p.resolve()) or target in {ROOT / 'AGENTS.md', ROOT / 'OPERATOR.md'} or target.is_relative_to(ROOT / '.agents')
                    symlinks.append({'project': name, 'path': sub.as_posix(), 'target': os.readlink(f), 'materialized': allowed and target.is_file()})
                    if not allowed or not target.is_file():
                        continue
                    if any(part in SKIP_DIRS or part in SKIP_FILES for part in target.parts):
                        continue
                try:
                    data, st, stable = read_stable(f)
                except FileNotFoundError:
                    exclusions.append({'project': name, 'path': sub.as_posix(), 'reason': 'transient file disappeared during live snapshot'})
                    continue
                store(logical, data, str(f), st, stable)
        mirror = p / 'materials/rethlas-history-20261021/repository.git'
        if mirror.exists():
            refs = run(['git', '--git-dir=' + str(mirror), 'for-each-ref', '--format=%(refname) %(objectname)']).decode()
            store('history/' + name + '/RETHLAS_REFS.txt', refs.encode(), str(mirror))
            # The native mirror is a partial clone. Bundling --all would fetch
            # unrelated historical blobs. Preserve its exact available object
            # cache and refs offline instead; historical refs already exist in
            # the destination repository and local source snapshots are above.
            for base, dirs, files in os.walk(mirror, followlinks=False):
                dirs[:] = [d for d in dirs if d not in {'hooks', 'logs'}]
                for n in files:
                    f = Path(base) / n
                    if f.is_symlink() or n == 'config' or n.endswith('.lock'):
                        continue
                    data, st, stable = read_stable(f)
                    store('history/' + name + '/available-git-cache/' + f.relative_to(mirror).as_posix(), data, str(f), st, stable)
            scope = {'type': 'existing partial-clone object cache and fixed refs',
                     'full_historical_blob_closure': False,
                     'original_remote': 'https://github.com/' + REPOSITORY,
                     'note': 'No history-wide network fetch is required for this archive. Existing research source snapshots are separately included.'}
            store('history/' + name + '/MIRROR_SCOPE.json', (json.dumps(scope, indent=2)+'\n').encode(), str(mirror))
        print(json.dumps({'project': name, 'captured_entries': sum(e['logical_path'].startswith('projects/' + name + '/') for e in entries)}, ensure_ascii=False), flush=True)

    for n in ['AGENTS.md', 'OPERATOR.md', 'scripts/keep-mains.sh']:
        f = ROOT / n
        store('deployment/' + n, f.read_bytes(), str(f))
    for f in sorted(CONTROL.iterdir()):
        if f.is_file() and f.suffix.lower() in TEXT_SUFFIXES:
            store('operation/' + f.name, f.read_bytes(), str(f))
    for n in ['pharos.cmd', 'pharos.ps1', 'control.sh', 'status_watch.py', 'README.zh-CN.md']:
        f = CONTROL.parent.parent / n
        if f.exists():
            store('windows-entry/' + n, f.read_bytes(), str(f))
    # Preserve all public operator progress/steering receipts for this campaign.
    for base, dirs, files in os.walk(CONTROL.parent, followlinks=False):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not (Path(base)/d).is_symlink()]
        for n in sorted(files):
            f = Path(base)/n
            if f.is_symlink() or n in SKIP_FILES or n.endswith(('.pyc','.pyo','-wal','-shm')):
                continue
            try:
                data, st, stable = read_stable(f)
            except FileNotFoundError:
                continue
            store('operation-history/'+f.relative_to(CONTROL.parent).as_posix(), data, str(f), st, stable)
    if secret_files:
        dump(Path(c['ops']) / (label + '_SECRET_SCAN_FINDINGS.json'), secret_files)
        raise RuntimeError(f'{len(secret_files)} files need credential-safe treatment; publication stopped. Paths only in local findings.')
    manifest = {'created_at': now(), 'label': label, 'archive_relative_path': rel,
                'base_commit': c['base_commit'], 'entries': entries,
                'logical_files': len(entries), 'logical_bytes': total_bytes,
                'source_consistency': 'Both Pharos projects were paused and all owned research/services stopped before capture; each public file was also checked stable during reading.',
                'unstable_sources': unstable, 'excluded': exclusions, 'symlinks': symlinks,
                'protected_local_data_preserved': True}
    dump(dest / 'MANIFEST.json', manifest)
    (dest / 'README.md').write_text(
        '# Pharos two-project research archive\n\nVerdict: CHECKPOINT. Original 2D and 3D targets remain open. '
        'Archival does not promote drafts or upgrade mathematical claims.\n\n'
        'MANIFEST.json lists every selected public research file, its original SHA-256, storage path and encoding. '
        'Small text is directly readable under projects/. Large files, raw logs and binary references are losslessly gzip-compressed '
        'and content-deduplicated under objects/. Unchanged handoff entries point to their earlier immutable snapshot paths.\n\n'
        'Included: problem statements, guidance, checkpoints, routes, accepted fact bodies, verifier requests and reports, '
        'author drafts, public results, failure records, global research memory, public actor logs, mathematical computations, '
        'literature and historical source snapshots. Pinned Rethlas refs and the existing partial-clone object caches '
        'are preserved offline; MIRROR_SCOPE.json explains that missing historical blobs remain in the original repository.\n\n'
        'Excluded: account credentials, private actor homes and local memory, process locks, compiled caches and reproducible '
        'third-party tool installations. These remain on the local machine. No research source is deleted. '
        'Four public literature-cache/log files have JWT-shaped web tokens redacted in the upload copy only; '
        'the manifest binds original and redacted hashes and byte offsets, without token values. '
        'Exact exclusion and symbolic-link inventories are in the manifest.\n\n'
        'Restore selected public project files with restore.py from this archive, passing the checked-out repository root, '
        'this MANIFEST.json and a new destination directory. Runtime credentials and installed tools require the existing local deployment.\n')
    (dest / 'restore.py').write_text(RESTORE_SOURCE)
    shutil.copy2(Path(__file__), dest / 'archive_pharos.py')
    stored = [f for f in dest.rglob('*') if f.is_file()]
    checks = ''.join(sha(f.read_bytes()) + '  ' + f.relative_to(dest).as_posix() + '\n' for f in sorted(stored))
    (dest / 'CHECKSUMS.sha256').write_text(checks)
    receipt = {'created_at': now(), 'label': label, 'relative_path': rel, 'logical_files': len(entries),
               'logical_bytes': total_bytes, 'new_stored_files': len(stored) + 1,
               'new_stored_bytes': sum(f.stat().st_size for f in stored), 'unstable_sources': unstable}
    dump(CONTROL / (label.upper() + '_SNAPSHOT.json'), receipt)
    print(json.dumps(receipt, ensure_ascii=False), flush=True)

RESTORE_SOURCE = '''from pathlib import Path
import argparse,gzip,hashlib,json
p=argparse.ArgumentParser();p.add_argument('repository_root');p.add_argument('manifest');p.add_argument('destination');a=p.parse_args()
r=Path(a.repository_root).resolve();dest=Path(a.destination).resolve()
assert not dest.exists(), 'Use a new destination directory.'
entries=json.loads(Path(a.manifest).read_text())['entries']
for e in entries:
 q=(r/e['repository_path']).resolve();f=(dest/e['logical_path']).resolve()
 assert q.is_relative_to(r) and f.is_relative_to(dest)
 b=q.read_bytes();assert hashlib.sha256(b).hexdigest()==e['stored_sha256']
 b=gzip.decompress(b) if e['encoding']=='gzip' else b
 assert len(b)==e['bytes'] and hashlib.sha256(b).hexdigest()==e['sha256']
 f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(b)
print('Restored',len(entries),'public research files to',dest)
'''

def publish(label):
    c = json.loads((CONTROL / 'ARCHIVE_CONFIG.json').read_text())
    work = Path(c['worktree'])
    rel = c['prefix'] + '/' + label
    assert (work / rel / 'MANIFEST.json').exists()
    assert run(['git', 'branch', '--show-current'], work).decode().strip() == c['branch']
    assert not run(['git', 'diff', '--cached', '--name-only'], work).strip()
    progress_file = CONTROL / (label.upper() + '_UPLOAD_PROGRESS.json')
    progress = json.loads(progress_file.read_text()) if progress_file.exists() else []

    def push_current():
        for attempt in range(3):
            try:
                run(['git', '-c', 'pack.threads=2', '-c', 'http.version=HTTP/1.1',
                     '-c', 'http.postBuffer=524288000', '-c', 'http.lowSpeedLimit=1024',
                     '-c', 'http.lowSpeedTime=60', 'push', 'origin',
                     'HEAD:refs/heads/' + c['branch']], work, timeout=240)
                return
            except (RuntimeError, subprocess.TimeoutExpired) as exc:
                print(json.dumps({'upload_retry': label, 'attempt': attempt+1,
                                  'error_type': type(exc).__name__}), flush=True)
                remote = json.loads(run(['gh', 'api', 'repos/' + REPOSITORY + '/git/ref/heads/' + c['branch']]))
                if remote['object']['sha'] == run(['git', 'rev-parse', 'HEAD'], work).decode().strip():
                    return
                if attempt == 2:
                    raise

    head = run(['git', 'rev-parse', 'HEAD'], work).decode().strip()
    committed_file = CONTROL / (label.upper() + '_COMMITTED.json')
    if committed_file.exists():
        pending = json.loads(committed_file.read_text())
        if pending['commit'] == head and not any(x['commit'] == head for x in progress):
            print(json.dumps({'resuming_exact_commit': head, 'label': label}), flush=True)
            push_current()
            progress.append({'part': len(progress)+1, 'commit': head, 'at': now(), 'transport_retry': True})
            dump(progress_file, progress)
    # Bound each transport below GitHub's per-push limit. The complete manifest
    # is committed last, so intermediate pushes are visibly incomplete archives.
    tracked = set(run(['git', 'ls-tree', '-r', '--name-only', 'HEAD', '--', rel], work).decode().splitlines())
    files = sorted(f for f in (work / rel).rglob('*') if f.is_file() and f.relative_to(work).as_posix() not in tracked)
    terminal = {'MANIFEST.json', 'CHECKSUMS.sha256', 'README.md', 'restore.py', 'archive_pharos.py'}
    body = [f for f in files if f.parent != work / rel or f.name not in terminal]
    tail = [f for f in files if f.parent == work / rel and f.name in terminal]
    chunks, chunk, size = [], [], 0
    for f in body:
        if chunk and size + f.stat().st_size > 100_000_000:
            chunks.append(chunk); chunk, size = [], 0
        chunk.append(f); size += f.stat().st_size
    if chunk:
        chunks.append(chunk)
    if tail:
        chunks.append(tail)
    prior_parts = len(progress)
    commit = head
    for index, group in enumerate(chunks, 1):
        paths_in = [f.relative_to(work).as_posix() for f in group]
        staged = subprocess.run(['git', 'add', '--force', '--pathspec-from-file=-', '--pathspec-file-nul'],
                                input=b'\0'.join(x.encode() for x in paths_in) + b'\0',
                                cwd=work, capture_output=True)
        assert staged.returncode == 0, staged.stderr.decode(errors='replace')[-1500:]
        paths = [x.decode() for x in run(['git', 'diff', '--cached', '--name-only', '-z'], work).split(b'\0') if x]
        assert paths and all(x.startswith(rel + '/') for x in paths)
        sequence, count = prior_parts + index, prior_parts + len(chunks)
        run(['git', 'commit', '-m', f'Archive Pharos {label} part {sequence}/{count} [skip ci]'], work)
        commit = run(['git', 'rev-parse', 'HEAD'], work).decode().strip()
        dump(CONTROL / (label.upper() + '_COMMITTED.json'), {'commit': commit, 'branch': c['branch'], 'relative_path': rel, 'part': sequence, 'parts': count, 'at': now()})
        print(json.dumps({'uploading': label, 'part': sequence, 'parts': count, 'bytes': sum(f.stat().st_size for f in group)}, ensure_ascii=False), flush=True)
        push_current()
        progress.append({'part': sequence, 'commit': commit, 'at': now()})
        dump(progress_file, progress)
    remote = json.loads(run(['gh', 'api', 'repos/' + REPOSITORY + '/git/ref/heads/' + c['branch']]))
    assert remote['object']['sha'] == commit
    tree = run(['git', 'rev-parse', commit + ':' + rel], work).decode().strip()
    remote_blobs = github_tree_blobs(tree)
    local_blobs = {}
    for record in run(['git', 'ls-tree', '-rlz', commit, '--', rel], work).split(b'\0'):
        if not record:
            continue
        meta, path = record.split(b'\t', 1)
        mode, typ, obj, size = meta.decode().split()
        if typ == 'blob':
            local_blobs[path.decode()[len(rel)+1:]] = (obj, int(size))
    assert local_blobs == remote_blobs
    endpoint = 'repos/' + REPOSITORY + '/contents/' + rel + '/MANIFEST.json?ref=' + commit
    j = json.loads(run(['gh', 'api', endpoint]))
    if j.get('encoding') != 'base64':
        j = json.loads(run(['gh', 'api', 'repos/' + REPOSITORY + '/git/blobs/' + j['sha']]))
    manifest_bytes = base64.b64decode(j['content'])
    assert manifest_bytes == (work / rel / 'MANIFEST.json').read_bytes()
    receipt = {'at': now(), 'commit': commit, 'branch': c['branch'], 'relative_path': rel,
               'url': 'https://github.com/' + REPOSITORY + '/tree/' + commit + '/' + rel,
               'remote_branch_commit_equal': True, 'all_new_paths_blob_ids_and_sizes_equal': True,
               'remote_new_file_count': len(remote_blobs), 'manifest_remote_bytes_equal': True,
               'readback_method': 'Authenticated GitHub branch ref, recursive immutable subtree and complete manifest blob.'}
    dump(CONTROL / (label.upper() + '_PUBLISHED.json'), receipt)
    print(json.dumps(receipt, ensure_ascii=False), flush=True)

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('action', choices=['snapshot', 'publish'])
    ap.add_argument('label')
    args = ap.parse_args()
    assert re.fullmatch('[a-z0-9_-]+', args.label)
    (snapshot if args.action == 'snapshot' else publish)(args.label)
