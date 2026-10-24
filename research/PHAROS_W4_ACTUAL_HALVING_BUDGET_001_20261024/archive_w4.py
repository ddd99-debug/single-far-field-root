"""Operator-authorized, archive-only W4 publication. Never starts research."""
from pathlib import Path
import argparse, base64, datetime, hashlib, json, os, re, shutil, sqlite3, subprocess

CONTROL = Path('/mnt/g/AI4Math/Pharos-local/research-steering/w4-upload-20261024T123252Z')
CFG = json.loads((CONTROL / 'CONFIG.json').read_text())
OPS = Path(CFG['ops'])
WORK = Path(CFG['worktree'])
SOURCE = Path(CFG['source_project'])
DEST = WORK / CFG['prefix']
REPO = CFG['repository']
PROJECTS = ['cb-uniqueness-20261010t153933z', 'cb-w4-halving-20261024', 'sff2d-connected']
SKIP_DIRS = {'.git', 'repository.git', '.codex-home', 'codex-home', '.codex',
             '__pycache__', 'node_modules', '.venv', 'venv', 'local_memory',
             'source-tools', '.cache'}
SKIP_FILES = {'auth.json', '.env', 'credentials.json', '.pid', '.pid.lock'}
PATTERNS = [re.compile(x) for x in [
    rb'\bsk-[A-Za-z0-9_-]{24,}',
    rb'\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})',
    rb'\beyJ[A-Za-z0-9_-]{12,}\.[A-Za-z0-9_-]{12,}\.[A-Za-z0-9_-]{12,}\b',
    rb'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----']]

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def sha(data):
    return hashlib.sha256(data).hexdigest()

def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

def run(args, cwd=WORK, timeout=120):
    p = subprocess.run(args, cwd=cwd, capture_output=True, timeout=timeout)
    if p.returncode:
        raise RuntimeError(str(args[:4]) + ': ' + p.stderr.decode(errors='replace')[-1800:])
    return p.stdout

def api(path):
    return json.loads(run(['gh', 'api', 'repos/' + REPO + '/' + path]))

def protected():
    return {'main': api('git/ref/heads/main')['object']['sha'],
            'PR91': api('pulls/91')['head']['sha']}

def pause_audit(label):
    base = SOURCE.parent
    roots = [base / n for n in PROJECTS]
    goals = {}
    for name, root in zip(PROJECTS, roots):
        db = root / '.codex-home/goals_1.sqlite'
        cx = sqlite3.connect('file:' + str(db) + '?mode=ro', uri=True)
        rows = [dict(zip(['status', 'time_used_seconds', 'created_at_ms', 'updated_at_ms'], row))
                for row in cx.execute('SELECT status,time_used_seconds,created_at_ms,updated_at_ms FROM thread_goals')]
        cx.close()
        assert rows and all(x['status'] == 'paused' for x in rows), (name, rows)
        goals[name] = rows
    owned, viewers = [], []
    for p in Path('/proc').iterdir():
        if not p.name.isdigit() or int(p.name) == os.getpid():
            continue
        try:
            cwd = (p / 'cwd').resolve()
            env = (p / 'environ').read_bytes().split(b'\0')
            argv = [x.decode(errors='replace') for x in (p / 'cmdline').read_bytes().split(b'\0') if x]
            is_owned = any(cwd == r or cwd.is_relative_to(r) or
                           any(e.startswith(b'CODEX_HOME=') and str(r).encode() in e for e in env)
                           for r in roots)
            if is_owned:
                owned.append({'pid': int(p.name), 'cwd': str(cwd),
                              'executable': Path(argv[0]).name if argv else ''})
            if '/mnt/g/AI4Math/Pharos-local/status_watch.py' in argv and '--once' not in argv:
                viewers.append(int(p.name))
        except OSError:
            pass
    assert not owned, owned
    rec = {'at_utc': now(), 'projects': goals, 'owned_project_processes': owned,
           'all_pharos_main_goals_paused': True, 'all_project_processes_stopped': True,
           'watch_viewers': viewers, 'goal_access': 'SQLite mode=ro; status/time metadata only',
           'research_or_model_requests': 0, 'state_mutations': 0}
    dump(CONTROL / (label + '.json'), rec)
    return rec

def source_git():
    idx = SOURCE / '.git/index'
    return {'branch': run(['git', 'branch', '--show-current'], SOURCE).decode().strip(),
            'head': run(['git', 'rev-parse', 'HEAD'], SOURCE).decode().strip(),
            'index_sha256': sha(idx.read_bytes()) if idx.exists() else None}

def prepare():
    assert not (CONTROL / 'PREPARED.json').exists(), 'Prepared archive is immutable.'
    assert not (CONTROL / 'COMMITTED.json').exists(), 'Committed archive is immutable.'
    before = pause_audit('PAUSE_BEFORE')
    prot = protected()
    assert prot['main'] == CFG['base_commit']
    git_before = source_git()
    assert not run(['git', 'ls-tree', 'HEAD', '--', CFG['prefix']]).strip()
    DEST.mkdir(parents=True, exist_ok=True)
    entries, exclusions, links, blocked = [], [], [], []
    allowed_external = [Path('/home/ddd/src/Pharos/AGENTS.md'), Path('/home/ddd/src/Pharos/OPERATOR.md')]

    def copy_file(p, rel):
        if p.is_symlink():
            target = p.resolve()
            allowed = ((target == SOURCE or target.is_relative_to(SOURCE)) or
                       target in allowed_external or target.is_relative_to(Path('/home/ddd/src/Pharos/.agents')) or
                       target.is_relative_to(Path('/home/ddd/src/Pharos/agents/contracts')))
            allowed = allowed and not any(x in SKIP_DIRS or x in SKIP_FILES for x in target.parts)
            links.append({'logical_path': rel, 'target': os.readlink(p), 'materialized': allowed and target.is_file()})
            if not allowed or not target.is_file():
                exclusions.append({'path': rel, 'reason': 'symlink outside public research scope'})
                return
        s1 = p.stat()
        data = p.read_bytes()
        s2 = p.stat()
        assert s1.st_size == s2.st_size == len(data) and s1.st_mtime_ns == s2.st_mtime_ns, str(p)
        matches = [{'pattern': i, 'count': len(rx.findall(data))} for i, rx in enumerate(PATTERNS) if rx.search(data)]
        if matches:
            blocked.append({'path': rel, 'matches': matches})
            return
        assert len(data) < 95_000_000, rel
        target = DEST / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        assert target.read_bytes() == data
        mode = '100755' if s2.st_mode & 0o111 and p.suffix.lower() in {'.py', '.sh'} else '100644'
        os.chmod(target, 0o755 if mode == '100755' else 0o644)
        entries.append({'logical_path': rel, 'source': str(p), 'bytes': len(data),
                        'sha256': sha(data), 'source_mtime_ns': s2.st_mtime_ns,
                        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest(),
                        'mode': mode, 'encoding': 'identity', 'byte_identical_to_source': True})

    for base, dirs, files in os.walk(SOURCE, followlinks=False):
        dirs.sort()
        for name in list(dirs):
            p = Path(base) / name
            if name in SKIP_DIRS or p.is_symlink():
                dirs.remove(name)
                exclusions.append({'path': 'project/' + p.relative_to(SOURCE).as_posix(),
                                   'reason': 'private actor home/local memory, Git/tool cache, or duplicate directory symlink'})
        for name in sorted(files):
            p = Path(base) / name
            rel = 'project/' + p.relative_to(SOURCE).as_posix()
            if name in SKIP_FILES or name.endswith(('.pyc', '.pyo', '-wal', '-shm')) or name.startswith('.env.'):
                exclusions.append({'path': rel, 'reason': 'credential, lock, or compiled cache'})
                continue
            copy_file(p, rel)

    launch = Path('/mnt/g/AI4Math/Pharos-local/research-steering/w4-launch-20261024T102121Z')
    for p in sorted(launch.iterdir()):
        if p.is_file():
            copy_file(p, 'operations/launch/' + p.name)
    prior = Path('/mnt/g/AI4Math/Pharos-local/research-steering/w4-progress-20261024T122100Z')
    for name in ['STATUS.zh-CN.md', 'WATCH_STOP_RECEIPT.json', 'EXPORT_RECEIPT.json']:
        copy_file(prior / name, 'operations/progress/' + name)
    copy_file(CONTROL / 'CONFIG.json', 'operations/UPLOAD_REQUEST.json')
    copy_file(CONTROL / 'PAUSE_BEFORE.json', 'operations/PAUSE_BEFORE.json')
    copy_file(Path(__file__), 'archive_w4.py')
    if blocked:
        dump(CONTROL / 'SECRET_SCAN_FINDINGS.json', blocked)
        raise RuntimeError('Credential-shaped content found; upload not attempted. See path-only local findings.')

    manifest = {'created_at_utc': now(), 'repository': REPO, 'prefix': CFG['prefix'],
                'verdict': 'CHECKPOINT', 'recorded_pharos_stage': 'W4_FINITE_HALF_BLOCK_PROVED',
                'fact_id': 'bd62f7fad5a34b2f', 'original_CB_target': 'UNRESOLVED',
                'source_project': str(SOURCE), 'source_git_before': git_before,
                'source_consistency': 'all Pharos projects stopped; each file read stably',
                'public_source_files': len(entries), 'public_source_bytes': sum(x['bytes'] for x in entries),
                'entries': entries, 'excluded': exclusions, 'symlinks': links,
                'credential_scan': 'passed on every copied file; no source bytes redacted',
                'local_private_runtime_preserved': True, 'native_math_state_edited': False,
                'protected_remote_before': prot, 'all_research_remains_paused': True}
    dump(DEST / 'MANIFEST.json', manifest)
    dump(DEST / 'STATE_DELTA.json', {
        'verdict': 'CHECKPOINT', 'operation': 'archive-only; no canonical claim promotion',
        'RH_MODE': CFG['RH_MODE'], 'new_research_or_verification': False,
        'recorded_pharos_fact': {'id': 'bd62f7fad5a34b2f', 'verdict': 'correct',
            'scope': 'one finite half-block under explicitly inherited W1/W2/source/six-root interfaces'},
        'other_route_status': 'AUTHOR/UNVERIFIED', 'original_CB': 'UNRESOLVED',
        'first_open_arrow': 'second affordable finite half-block from the actual W4 endpoint',
        'historical_source_native_registration': 'BLOCKED unchanged',
        'canonical_control_writes': 0, 'research_status': 'PAUSED/STOPPED',
        'old_goals_and_other_projects_modified': False})
    (DEST / 'DEPENDENCY_GRAPH.mmd').write_text('''flowchart TD
  H[Inherited source / six-root / complete-solver interfaces] --> W1[Fixed W1 finite source family]
  W1 --> W2[Realized W2 endpoint and path]
  W1 --> W4[W4 finite half-block and positive restart]
  W2 --> W4
  V[Existing Pharos independent review: correct] --> W4
  W4 -. OPEN: next affordable half-block .-> N[Further residual reduction]
  N -. OPEN .-> CB[Exact original CB counterexample]
''')
    (DEST / 'RESULT.md').write_text('''# W4 归档结论

终场结论：**CHECKPOINT**。本次仅上传已完成的 W4 研究，未进行新证明、审核或原题结案。

Pharos 记录的阶段结果为 W4_FINITE_HALF_BLOCK_PROVED：在明示继承的历史前提下，从指定实际 D0 构造一个有限合法块，使 0<e_M<(1152/2315)e0<e0/2，并给出完整路径费用和终点有限正步再入证书。已有独立原生审核返回 correct，事实 bd62f7fad5a34b2f。全部原文、证据边界及源字节保持不变。

初始源/六根存在等历史接口未在 W4 中全部重新独立核验，历史源 native 登记仍为 BLOCKED。该 Pharos 审核不是本仓库最终根审核，也不是 Lean 形式化。其他三条路线仍为 AUTHOR/UNVERIFIED。下一条开放箭头是：从 W4 实际终点完成第二个可负担有限减半块。原题精确 CB 反例与无限重复仍未解决。

所有 Pharos main Goal、助手、工人和相关服务保持暂停/停止。本次只增加专用归档目录，不更改原题、规范 claim ledger、main、旧分支或 PR91。

详细入口见 [README](README.md)，文件清单和逐文件哈希见 [MANIFEST](MANIFEST.json)。
''')
    (DEST / 'README.md').write_text('''# Pharos W4 全部研究成果归档

**仓库结论：CHECKPOINT。原题精确 CB 反例仍未完成。所有研究保持暂停。**

本归档保存 W4 原始完整声明/证明、独立审核、接受事实、其他三条路线的完整候选、八角色报告、阅读/依赖/失败账本、公共运行日志、历史输入和文献。文件均直接保存，保持原始字节；凭据、私有会话目录、本地私人记忆和可再生工具缓存保留在本机。

## 已有阶段结果及核验

- [main 完整结果摘要与适用范围](project/archives/mathematics_001/RESULT.md)
- [完整提交声明](project/archives/mathematics_001/submission/SUBMITTED_STATEMENT.md)
- [完整提交证明](project/archives/mathematics_001/submission/SUBMITTED_PROOF.md)
- [独立审核原始结果](project/archives/mathematics_001/review/verification.json)
- [独立审核完整原始日志](project/results/max_gate/VERIFIER_LOG_COPY.md)
- [原生提交返回](project/archives/mathematics_001/review/RAW_TOOL_RETURN.json)
- [接受事实 bd62f7fad5a34b2f 原文](project/archives/mathematics_001/accepted/bd62f7fad5a34b2f.md)
- [完整数学包索引](project/archives/mathematics_001/INDEX.md)

已有 Pharos 审核接受的是：继承明确历史前件的一次实际有限减半、特定合法路径的完整费用、终点有限正步再入。没有证明旧 quarter-target 控制便宜、第二个可负担减半块、无限减半或精确反例；未完成全部历史基础的重新独立核验，历史源登记 BLOCKED 保持原样。归档本身不增加正确性证据或升级仓库规范声明。

## 其他路线：均保留 AUTHOR/UNVERIFIED

- [max2：方向曲率与光学完成](project/results/max2/DIRECTIONAL_CURVATURE.md)
- [max3：相关物理密度运输](project/results/max3/TRANSPORT_DEFECT_CANDIDATE.md)
- [max3：运输价格账本](project/results/max3/PRICE_LEDGER.md)
- [max4：完整 H4 安全证书](project/results/max4/SAFETY_CERTIFICATE.md)
- [max4：安全余量补充](project/results/max4/MARGIN_ADDENDUM.md)
- [max4：费用及有限频率窗口](project/results/max4/PRICE_AND_WINDOW.md)

## 八角色工作、历史复用和暂停

- [全部工人轮次报告](project/worker_report/)
- [四名助手报告、原始日志和阅读账本](project/subagents/)
- [四名工人原始日志及任务](project/workers/)
- [八角色真实执行记录](project/control/INITIAL_DISPATCH.md)
- [main 阅读账本](project/control/MAIN_READING_LEDGER.md)
- [历史输入索引](project/INPUT_INDEX.md)
- [固定问题全文](project/PROBLEM.md)
- [历史原文材料](project/materials/)
- [最新路线总表](project/ROUTES.md)
- [所有检查点](project/checkpoints/)
- [公共全局研究记忆](project/global_memory/)
- [完整文献及笔记](project/literature/)
- [独立终场回执](project/archives/terminal_receipt_001/INDEX.md)
- [上传前全项目暂停核查](operations/PAUSE_BEFORE.json)

## 归档可复核性

- [本次归档结论](RESULT.md) / [状态增量](STATE_DELTA.json) / [依赖图](DEPENDENCY_GRAPH.mmd)
- [全部文件及 SHA256 清单](MANIFEST.json) / [文件校验和](CHECKSUMS.sha256)
- [用户上传指令及操作范围](operations/UPLOAD_REQUEST.json)
- [原 W4 启动和输入绑定回执](operations/launch/)

本目录通过独立 infra 归档分支上传，不修改仓库 main、规范 control 状态、旧冻结研究或 PR91。未重新启动任何研究，也未运行新的模型审核。原始项目及所有私有运行数据在本机保留。
''')
    assert source_git() == git_before
    for e in entries:
        assert sha((DEST / e['logical_path']).read_bytes()) == e['sha256']
    files = sorted(p for p in DEST.rglob('*') if p.is_file() and p != DEST / 'CHECKSUMS.sha256')
    (DEST / 'CHECKSUMS.sha256').write_text(''.join(sha(p.read_bytes()) + '  ' + p.relative_to(DEST).as_posix() + '\n' for p in files))
    generated_links = []
    for name in ['README.md', 'RESULT.md']:
        for raw in re.findall(r'\]\(([^\n)]+)\)', (DEST / name).read_text()):
            assert (DEST / raw).exists(), (name, raw)
            generated_links.append(raw)
    native = SOURCE / 'verifier/runs/20261024T112729Z_7214f5a84889/verification.json'
    assert native.read_bytes() == (DEST / 'project/archives/mathematics_001/review/verification.json').read_bytes()
    final = {'at_utc': now(), 'source_files': len(entries), 'source_bytes': manifest['public_source_bytes'],
             'project_source_files': sum(e['logical_path'].startswith('project/') for e in entries),
             'stored_files': len(files) + 1, 'all_source_bytes_equal': True,
             'native_review_bytes_equal': True, 'source_git_unchanged': True,
             'generated_links_resolve': len(generated_links), 'protected_before': prot,
             'prefix': CFG['prefix'], 'branch': CFG['branch']}
    dump(CONTROL / 'PREPARED.json', final)
    print(json.dumps(final, ensure_ascii=False), flush=True)

def publish():
    prepared = json.loads((CONTROL / 'PREPARED.json').read_text())
    pause_audit('PAUSE_BEFORE_PUSH')
    assert protected() == prepared['protected_before']
    assert run(['git', 'branch', '--show-current']).decode().strip() == CFG['branch']
    assert not run(['git', 'diff', '--cached', '--name-only']).strip()
    assert not run(['git', 'ls-remote', '--heads', 'origin', 'refs/heads/' + CFG['branch']]).strip()
    run(['git', 'add', '--force', '--', CFG['prefix']])
    changes = [p.decode() for p in run(['git', 'diff', '--cached', '--name-only', '-z']).split(b'\0') if p]
    assert changes and all(p.startswith(CFG['prefix'] + '/') for p in changes)
    run(['git', 'commit', '-m', 'Archive complete Pharos W4 results and independent review; research paused [skip ci]'])
    commit = run(['git', 'rev-parse', 'HEAD']).decode().strip()
    dump(CONTROL / 'COMMITTED.json', {'at_utc': now(), 'commit': commit, 'branch': CFG['branch'],
                                     'changed_files': len(changes), 'all_changes_confined_to_archive': True})
    print('PUSHING ' + commit, flush=True)
    # Push only this fresh archive ref. No force, no protected ref, no model calls.
    out = run(['git', '-c', 'pack.threads=2', '-c', 'http.version=HTTP/1.1',
               '-c', 'http.postBuffer=524288000', 'push', 'origin',
               'HEAD:refs/heads/' + CFG['branch']], timeout=240)
    print(out.decode(errors='replace')[-1500:], flush=True)
    dump(CONTROL / 'PUSH_RETURNED.json', {'at_utc': now(), 'commit': commit})

def verify():
    committed = json.loads((CONTROL / 'COMMITTED.json').read_text())
    commit = committed['commit']
    assert api('git/ref/heads/' + CFG['branch'])['object']['sha'] == commit
    tree = run(['git', 'rev-parse', commit + ':' + CFG['prefix']]).decode().strip()
    remote = api('git/trees/' + tree + '?recursive=1')
    assert remote['sha'] == tree and not remote.get('truncated')
    remote_blobs = {x['path']: (x['sha'], x['size']) for x in remote['tree'] if x['type'] == 'blob'}
    local_blobs = {}
    for row in run(['git', 'ls-tree', '-rlz', commit, '--', CFG['prefix']]).split(b'\0'):
        if not row:
            continue
        meta, path = row.split(b'\t', 1)
        mode, typ, obj, size = meta.decode().split()
        assert typ == 'blob'
        local_blobs[path.decode()[len(CFG['prefix']) + 1:]] = (obj, int(size))
    assert local_blobs == remote_blobs
    manifest = json.loads((DEST / 'MANIFEST.json').read_text())
    for e in manifest['entries']:
        raw = (DEST / e['logical_path']).read_bytes()
        assert len(raw) == e['bytes'] and sha(raw) == e['sha256']
        assert remote_blobs[e['logical_path']] == (e['git_blob'], e['bytes'])
    # Read raw immutable key blobs back, in addition to comparing every blob ID/size.
    key_paths = ['MANIFEST.json', 'README.md', 'RESULT.md',
                 'project/archives/mathematics_001/submission/SUBMITTED_PROOF.md',
                 'project/archives/mathematics_001/review/verification.json',
                 'project/results/max2/DIRECTIONAL_CURVATURE.md',
                 'project/results/max3/TRANSPORT_DEFECT_CANDIDATE.md',
                 'project/results/max4/SAFETY_CERTIFICATE.md']
    for name in key_paths:
        data = base64.b64decode(api('git/blobs/' + remote_blobs[name][0])['content'])
        assert data == (DEST / name).read_bytes(), name
    prot = protected()
    assert prot == manifest['protected_remote_before']
    after = pause_audit('PAUSE_AFTER')
    assert source_git() == manifest['source_git_before']
    receipt = {'at_utc': now(), 'repository': REPO, 'private_repository': True,
               'commit': commit, 'branch': CFG['branch'], 'prefix': CFG['prefix'],
               'url': 'https://github.com/' + REPO + '/tree/' + commit + '/' + CFG['prefix'],
               'uploaded_files': len(remote_blobs), 'source_files': len(manifest['entries']),
               'source_bytes': manifest['public_source_bytes'],
               'all_remote_blob_ids_and_sizes_equal': True,
               'all_source_sha256_verified': True, 'key_blobs_raw_readback_equal': key_paths,
               'protected_main_PR91_unchanged': True, 'source_git_unchanged': True,
               'all_pharos_goals_paused': after['all_pharos_main_goals_paused'],
               'all_project_processes_stopped': after['all_project_processes_stopped'],
               'watch_running': bool(after['watch_viewers']), 'new_model_calls': 0}
    dump(CONTROL / 'FINAL_UPLOAD_VERIFIED.json', receipt)
    dump(OPS / 'FINAL_UPLOAD_VERIFIED.json', receipt)
    print(json.dumps(receipt, ensure_ascii=False, indent=2), flush=True)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=['prepare', 'publish', 'verify'])
    args = parser.parse_args()
    {'prepare': prepare, 'publish': publish, 'verify': verify}[args.action]()
