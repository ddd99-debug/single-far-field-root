"""W7 authorized private stage archive after model-free real shutdown."""
from pathlib import Path
import base64, datetime, hashlib, json, os, re, sqlite3, subprocess, traceback

CFG = json.loads((Path(__file__).parent / 'CONFIG.json').read_text())
OPS = Path(CFG['ops'])
CONTROL = Path(CFG['control'])
PROJECT = Path(CFG['project_dir'])
ROOT = Path('/home/ddd/src/Pharos')
WORK = OPS / 'publication'
PREFIX = CFG['archive_prefix']
DEST = WORK / PREFIX
REPO = 'ddd99-debug/single-far-field-root'
SKIP_DIRS = {'.git', 'repository.git', '.codex-home', 'codex-home', '.codex',
             '__pycache__', 'node_modules', '.venv', 'venv', 'local_memory', 'source-tools', '.cache'}
SKIP_FILES = {'auth.json', '.env', 'credentials.json', '.pid', '.pid.lock'}
SECRETS = [re.compile(p) for p in [rb'\bsk-[A-Za-z0-9_-]{24,}',
    rb'\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})',
    rb'\beyJ[A-Za-z0-9_-]{12,}\.[A-Za-z0-9_-]{12,}\.[A-Za-z0-9_-]{12,}\b',
    rb'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----']]

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def sha(data):
    return hashlib.sha256(data).hexdigest()

def dump(p, value):
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + '.tmp')
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
    tmp.replace(p)

def run(argv, cwd=OPS, timeout=180):
    env = os.environ.copy()
    env.pop('CODEX_HOME', None)
    p = subprocess.run(argv, cwd=cwd, env=env, capture_output=True, timeout=timeout)
    if p.returncode:
        raise RuntimeError(repr(argv[:3]) + ': ' + p.stderr.decode(errors='replace')[-1800:])
    return p.stdout

def api(path):
    return json.loads(run(['gh', 'api', ('repos/' + REPO + '/' + path).rstrip('/')]))

def protected():
    return {'main': api('git/ref/heads/main')['object']['sha'],
            'PR91': api('pulls/91')['head']['sha']}

def pause_receipt():
    projects = [p for p in (ROOT / 'runtime/projects').iterdir() if p.is_dir()]
    statuses = {}
    for p in projects:
        db = p / '.codex-home/goals_1.sqlite'
        if not db.exists():
            continue
        cx = sqlite3.connect(db.as_uri() + '?mode=ro', uri=True)
        rows = [dict(zip(['status', 'time_used_seconds', 'created_at_ms', 'updated_at_ms'], row))
                for row in cx.execute('SELECT status,time_used_seconds,created_at_ms,updated_at_ms FROM thread_goals')]
        cx.close()
        assert all(x['status'] == 'paused' for x in rows), (p.name, rows)
        statuses[p.name] = rows
    owned, watch = [], []
    for p in Path('/proc').iterdir():
        if not p.name.isdigit() or int(p.name) == os.getpid():
            continue
        try:
            cwd = (p / 'cwd').resolve()
            env = (p / 'environ').read_bytes().split(b'\0')
            args = [v.decode(errors='replace') for v in (p / 'cmdline').read_bytes().split(b'\0') if v]
            if any(cwd == q or cwd.is_relative_to(q) or any(e.startswith(b'CODEX_HOME=') and str(q).encode() in e for e in env) for q in projects):
                owned.append({'pid': int(p.name), 'cwd': str(cwd)})
            if '/mnt/g/AI4Math/Pharos-local/status_watch.py' in args and '--once' not in args:
                watch.append(int(p.name))
        except OSError:
            pass
    assert not owned, owned
    assert not watch, watch
    return {'at_utc': now(), 'main_goals': statuses, 'owned_research_processes': owned,
            'all_main_goals_paused': True, 'all_project_processes_stopped': True,
            'watch_closed': True, 'goal_access': 'native SQLite read-only status/time metadata',
            'research_or_model_calls': 0}

def source_identity():
    idx = PROJECT / '.git/index'
    return {'head': run(['git', 'rev-parse', 'HEAD'], PROJECT).decode().strip(),
            'branch': run(['git', 'branch', '--show-current'], PROJECT).decode().strip(),
            'index_sha256': sha(idx.read_bytes()) if idx.exists() else None}

def finalize():
    lock = OPS / 'ARCHIVE_LOCK'
    fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    os.write(fd, str(os.getpid()).encode())
    os.close(fd)
    stopped = json.loads((PROJECT / 'control/STOPPED.json').read_text())
    request = stopped['request']
    assert stopped['all_local_stage_processes_stopped'] and not stopped['native_goal_pause_error']
    assert request['stage'] == CFG['stage'] and request['project'] == PROJECT.name
    before_pause = pause_receipt()
    native_identity = source_identity()
    repo = api('')
    assert repo['private'], 'Only the existing private repository is authorized.'
    guard = protected()
    parent = api('git/ref/heads/' + CFG['archive_branch'])['object']['sha']
    assert parent == CFG['source_commit'], 'Archive branch advanced; retain pause and ask root to reconcile without force.'
    run(['git', 'clone', '--filter=blob:none', '--depth=1', '--no-checkout', '--single-branch',
         '--branch', CFG['archive_branch'], 'https://github.com/' + REPO + '.git', str(WORK)])
    run(['git', 'read-tree', 'HEAD'], WORK)
    assert run(['git', 'rev-parse', 'HEAD'], WORK).decode().strip() == parent
    assert not run(['git', 'ls-tree', 'HEAD', '--', PREFIX], WORK).strip()
    identity_source = Path(CFG['source_worktree'])
    for key in ['user.name', 'user.email']:
        value = run(['git', 'config', '--local', '--get', key], identity_source).decode().strip()
        assert value
        run(['git', 'config', '--local', key, value], WORK)
    DEST.mkdir(parents=True)
    entries, exclusions, symlinks, blocked = [], [], [], []

    def copy_file(p, rel):
        if p.is_symlink():
            q = p.resolve()
            allowed = (q.is_relative_to(PROJECT) or q in {ROOT / 'AGENTS.md', ROOT / 'OPERATOR.md'} or
                       q.is_relative_to(ROOT / '.agents') or q.is_relative_to(ROOT / 'agents/contracts'))
            allowed = allowed and not any(x in SKIP_DIRS or x in SKIP_FILES for x in q.parts)
            symlinks.append({'path': rel, 'target': os.readlink(p), 'materialized': allowed and q.is_file()})
            if not allowed or not q.is_file():
                exclusions.append({'path': rel, 'reason': 'symlink outside public evidence scope'})
                return
        a = p.stat()
        data = p.read_bytes()
        b = p.stat()
        assert a.st_size == b.st_size == len(data) and a.st_mtime_ns == b.st_mtime_ns, rel
        if any(rx.search(data) for rx in SECRETS):
            blocked.append(rel)
            return
        assert len(data) < 95_000_000, 'Blob requires explicit lossless chunking: ' + rel
        target = DEST / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        entries.append({'path': rel, 'source': str(p), 'bytes': len(data), 'sha256': sha(data),
                        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest(),
                        'source_stable': True, 'original_bytes_preserved': True})

    for base, dirs, files in os.walk(PROJECT, followlinks=False):
        dirs.sort()
        for name in list(dirs):
            p = Path(base) / name
            if name in SKIP_DIRS or p.is_symlink():
                dirs.remove(name)
                exclusions.append({'path': 'project/' + p.relative_to(PROJECT).as_posix(),
                                   'reason': 'private actor home/local memory or reproducible tool/Git cache/symlink'})
        for name in sorted(files):
            p = Path(base) / name
            rel = 'project/' + p.relative_to(PROJECT).as_posix()
            if name in SKIP_FILES or name.endswith(('.pyc', '.pyo', '-wal', '-shm')) or name.startswith('.env.'):
                exclusions.append({'path': rel, 'reason': 'credential, lock or compiled cache'})
                continue
            copy_file(p, rel)
    for name in ['CONFIG.json', 'USER_PROMPT.md', 'PROJECT_READY.json', 'stage_control.py', 'archive_stage.py']:
        p = OPS / name
        if p.exists():
            copy_file(p, 'operations/' + name)
    if blocked:
        dump(CONTROL / 'ARCHIVE_SECRET_FINDINGS.json', {'paths_only': blocked})
        raise RuntimeError('Credential-shaped data found; sources preserved; no upload attempted.')
    dump(DEST / 'terminal_receipt/STOPPED.json', stopped)
    dump(DEST / 'terminal_receipt/PAUSE_AND_ZERO_PROCESS.json', before_pause)
    dump(DEST / 'MANIFEST.json', {'created_at_utc': now(), 'verdict': 'CHECKPOINT',
        'reported_stage_classification': request['reason'], 'original_CB': 'UNRESOLVED',
        'scope': 'private additive archive only; no mathematical or canonical claim promotion',
        'prefix': PREFIX, 'parent': parent, 'entries': entries, 'excluded': exclusions, 'symlinks': symlinks,
        'source_files': len(entries), 'source_bytes': sum(x['bytes'] for x in entries),
        'source_git': native_identity, 'protected_before': guard, 'no_research_or_model_calls': True})
    dump(DEST / 'STATE_DELTA.json', {'verdict': 'CHECKPOINT', 'reported_stage_classification': request['reason'],
        'original_CB': 'UNRESOLVED', 'first_open_arrow': request.get('first_unpaid_formula') or 'See main RESULT for the exact next consumer and scope.',
        'archive_only': True, 'canonical_control_writes': 0, 'all_research_paused': True})
    (DEST / 'DEPENDENCY_GRAPH.mmd').write_text('flowchart TD\n W4[Fixed W4 scoped result and inherited interfaces] --> W7[W7 reported finite-stage result]\n W7 -. OPEN beyond the accepted scope .-> CB[Original exact CB target]\n')
    (DEST / 'RESULT.md').write_text('# W7 私有归档结果\n\n终场结论：CHECKPOINT。main 报告的本轮分类：' + request['reason'] +
        '。本文件只记录已有研究，不进行新的数学审核或升级仓库规范声明。\n\n精确新增命题、证明、费用/再入、范围和第一未证箭头见 [项目](project/) 内 main 的 RESULT/archives 与 control/FINAL_RESPONSE.md。未审核稿、失败信息和阅读游标原样保留。历史初始源与 native BLOCKED 的边界不因归档改变。\n\n研究真实停止和原生暂停回执另存 [terminal_receipt](terminal_receipt/)。没有自动后继阶段。\n')
    (DEST / 'README.md').write_text('# Pharos W7 第二有限减半与再入：完整私有归档\n\n**CHECKPOINT：一般 CB 原题未由归档结案；所有研究保持暂停。**\n\n' +
        '- [阶段结果与范围](RESULT.md)\n- [本项目全部公开成果](project/)\n- [完整数学包](project/archives/)\n' +
        '- [完整候选与其他路线](project/results/)\n- [真实独立审核](project/verifier/)\n- [工人报告](project/worker_report/)\n' +
        '- [助手报告](project/subagents/)\n- [固定输入与历史阅读材料](project/materials/)\n' +
        '- [实际暂停/零进程终场回执](terminal_receipt/)\n- [逐文件哈希及排除清单](MANIFEST.json)\n' +
        '\n用户明确授权沿用专用私有归档分支，新增独立W7目录。原始声明、证明、审查返回和各自证据标签保持原字节；不修改main、规范control/claim ledger、PR91、C064、旧W4目录或旧Goal。私有actor会话/凭据/local_memory留在本机。\n')
    files = sorted(p for p in DEST.rglob('*') if p.is_file())
    (DEST / 'CHECKSUMS.sha256').write_text(''.join(sha(p.read_bytes()) + '  ' + p.relative_to(DEST).as_posix() + '\n' for p in files))
    assert source_identity() == native_identity
    run(['git', 'add', '--force', '--', PREFIX], WORK)
    paths = [p.decode() for p in run(['git', 'diff', '--cached', '--name-only', '-z'], WORK).split(b'\0') if p]
    assert paths and all(p.startswith(PREFIX + '/') for p in paths)
    assert api('git/ref/heads/' + CFG['archive_branch'])['object']['sha'] == parent
    assert protected() == guard
    run(['git', 'commit', '-m', 'Archive Pharos W7 full stage and terminal receipts; research paused [skip ci]'], WORK)
    commit = run(['git', 'rev-parse', 'HEAD'], WORK).decode().strip()
    dump(CONTROL / 'ARCHIVE_COMMITTED.json', {'commit': commit, 'parent': parent, 'paths': len(paths), 'at_utc': now()})
    print('PUSHING ' + commit, flush=True)
    try:
        run(['git', '-c', 'pack.threads=2', '-c', 'http.version=HTTP/1.1', '-c', 'http.postBuffer=524288000',
             'push', 'origin', 'HEAD:refs/heads/' + CFG['archive_branch']], WORK, timeout=240)
    except Exception:
        if api('git/ref/heads/' + CFG['archive_branch'])['object']['sha'] != commit:
            raise
    assert api('git/ref/heads/' + CFG['archive_branch'])['object']['sha'] == commit
    subtree = run(['git', 'rev-parse', commit + ':' + PREFIX], WORK).decode().strip()
    tree = api('git/trees/' + subtree + '?recursive=1')
    assert not tree.get('truncated')
    remote = {x['path']: (x['sha'], x['size']) for x in tree['tree'] if x['type'] == 'blob'}
    local = {}
    for row in run(['git', 'ls-tree', '-rlz', commit, '--', PREFIX], WORK).split(b'\0'):
        if row:
            meta, path = row.split(b'\t', 1)
            mode, typ, oid, size = meta.decode().split()
            local[path.decode()[len(PREFIX) + 1:]] = (oid, int(size))
    assert remote == local
    # A separate unfiltered authenticated clone supplies raw remote bytes for EVERY new path.
    readback = OPS / 'independent-remote-readback'
    run(['git', 'clone', '--depth=1', '--no-checkout', '--single-branch', '--branch', CFG['archive_branch'],
         'https://github.com/' + REPO + '.git', str(readback)], timeout=300)
    assert run(['git', 'rev-parse', 'HEAD'], readback).decode().strip() == commit
    proc = subprocess.Popen(['git', 'cat-file', '--batch'], cwd=readback, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    verified = []
    try:
        for rel, (oid, size) in sorted(local.items()):
            proc.stdin.write((oid + '\n').encode())
            proc.stdin.flush()
            header = proc.stdout.readline().decode().split()
            assert header == [oid, 'blob', str(size)]
            chunks, remaining = [], size
            while remaining:
                part = proc.stdout.read(min(remaining, 1024 * 1024))
                assert part
                chunks.append(part)
                remaining -= len(part)
            data = b''.join(chunks)
            assert proc.stdout.read(1) == b'\n'
            assert data == (DEST / rel).read_bytes(), rel
            verified.append({'path': rel, 'bytes': len(data), 'sha256': sha(data), 'git_blob': oid, 'remote_raw_bytes_equal': True})
    finally:
        proc.stdin.close()
        proc.wait(timeout=20)
    assert proc.returncode == 0 and len(verified) == len(local)
    assert protected() == guard
    after_pause = pause_receipt()
    assert source_identity() == native_identity
    raw_receipt = {'at_utc': now(), 'commit': commit, 'method': 'separate authenticated unfiltered clone + cat-file raw bytes for every new path',
                   'all_new_paths_raw_bytes_equal': True, 'files': verified}
    dump(CONTROL / 'ARCHIVE_ALL_PATH_RAW_READBACK.json', raw_receipt)
    receipt = {'at_utc': now(), 'commit': commit, 'parent': parent, 'branch': CFG['archive_branch'], 'prefix': PREFIX,
        'url': 'https://github.com/' + REPO + '/tree/' + commit + '/' + PREFIX,
        'new_paths': len(local), 'source_files': len(entries), 'all_remote_ids_sizes_equal': True,
        'all_new_paths_remote_raw_bytes_equal': True, 'readback_receipt_sha256': sha((CONTROL / 'ARCHIVE_ALL_PATH_RAW_READBACK.json').read_bytes()),
        'protected_main_PR91_unchanged': True, 'canonical_control_writes': 0,
        'all_goals_paused': after_pause['all_main_goals_paused'], 'all_research_processes_stopped': True,
        'no_model_calls': True, 'reported_stage_classification': request['reason'], 'original_CB': 'UNRESOLVED'}
    # A separate terminal commit archives the immutable first-commit readback evidence.
    terminal = ['terminal_receipt/ALL_NEW_PATHS_REMOTE_RAW_READBACK.json',
                'terminal_receipt/MATHEMATICS_ARCHIVE_PUBLISHED.json',
                'terminal_receipt/PAUSE_AFTER_PUBLICATION.json']
    for name, value in zip(terminal, [raw_receipt, receipt, after_pause]):
        dump(DEST / name, value)
    assert api('git/ref/heads/' + CFG['archive_branch'])['object']['sha'] == commit
    run(['git', 'add', '--force', '--'] + [PREFIX + '/' + x for x in terminal], WORK)
    staged = [x.decode() for x in run(['git', 'diff', '--cached', '--name-only', '-z'], WORK).split(b'\0') if x]
    assert set(staged) == {PREFIX + '/' + x for x in terminal}
    run(['git', 'commit', '-m', 'Record W7 full remote raw readback and final pause receipt [skip ci]'], WORK)
    final_commit = run(['git', 'rev-parse', 'HEAD'], WORK).decode().strip()
    run(['git', '-c', 'http.version=HTTP/1.1', 'push', 'origin', 'HEAD:refs/heads/' + CFG['archive_branch']], WORK, timeout=180)
    assert api('git/ref/heads/' + CFG['archive_branch'])['object']['sha'] == final_commit
    terminal_raw = []
    for name in terminal:
        oid = run(['git', 'rev-parse', final_commit + ':' + PREFIX + '/' + name], WORK).decode().strip()
        data = base64.b64decode(api('git/blobs/' + oid)['content'])
        assert data == (DEST / name).read_bytes()
        terminal_raw.append({'path': name, 'sha256': sha(data), 'git_blob': oid, 'remote_raw_bytes_equal': True})
    assert protected() == guard
    pause_receipt()
    receipt.update({'commit': final_commit, 'mathematics_archive_commit': commit,
                    'url': 'https://github.com/' + REPO + '/tree/' + final_commit + '/' + PREFIX,
                    'new_paths': len(local) + len(terminal), 'terminal_new_paths_raw_readback': terminal_raw,
                    'readback_evidence_archived_in_terminal_commit': True})
    dump(CONTROL / 'FINAL_UPLOAD_VERIFIED.json', receipt)
    dump(OPS / 'FINAL_UPLOAD_VERIFIED.json', receipt)
    dump(PROJECT / 'control/FINAL_UPLOAD_VERIFIED.json', receipt)
    dump(PROJECT / 'control/TERMINAL_COMPLETE.json', {'at_utc': now(), 'status': 'STOPPED_AND_PRIVATE_ARCHIVE_RAW_READBACK_VERIFIED', **receipt})
    operator = ROOT / 'OPERATOR.md'
    prior = operator.read_bytes()
    (OPS / 'OPERATOR_BEFORE_TERMINAL_RECEIPT.md').write_bytes(prior)
    note = '# W7 stage stopped and privately archived — ALL PHAROS PAUSED\n\n' + \
        'W7 reported stage classification: ' + request['reason'] + '. Private immutable archive and full new-path raw readback: ' + receipt['url'] + \
        '\n\nAll Pharos main Goals are PAUSED and owned research/services are STOPPED. No automatic W6, protected Goal resume or new research without a NEW explicit human instruction. Preserve all local results. Original CB remains UNRESOLVED; archival is not mathematical promotion.\n\n---\n\n'
    operator.write_bytes(note.encode('utf-8') + prior)
    print(json.dumps(receipt, ensure_ascii=False), flush=True)

if __name__ == '__main__':
    try:
        finalize()
    except Exception as exc:
        record = {'at_utc': now(), 'status': 'ARCHIVE_ERROR_RESEARCH_REMAINS_STOPPED',
                  'error_type': type(exc).__name__, 'reason': str(exc)[-2500:], 'no_model_calls': True,
                  'next_stage_started': False, 'sources_deleted': False}
        dump(CONTROL / 'ARCHIVE_ERROR.json', record)
        dump(PROJECT / 'control/ARCHIVE_ERROR.json', record)
        traceback.print_exc()
        raise
