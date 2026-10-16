"""Archive the actual pause and fixed research readback; no research execution."""
import hashlib
import json
import subprocess
from datetime import datetime, timezone, timedelta
from pathlib import Path

R = Path(__file__).resolve().parent
ROUND = R.parent
REPO = R.parents[4]
PREFIX = 'research/CB2D_UNIQUENESS/rounds/R002/'
BRANCH = 'root/cb2d-r002-20261016'
GOAL_ID = '01a142a2-c65a-7932-8fcb-cc05c5f7674b'


def now():
    return datetime.now(timezone.utc).isoformat()


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def git(*args):
    return subprocess.check_output(['git', *args], cwd=REPO)


def actual_command(args):
    result = subprocess.run(args, cwd=REPO, capture_output=True)
    return {'argv': args, 'observed_at_utc': now(), 'returncode': result.returncode,
            'stdout': result.stdout.decode('utf-8', errors='replace'),
            'stderr': result.stderr.decode('utf-8', errors='replace')}


assert not (R / 'CLOSURE_PUBLICATION.json').exists(), 'Inspect existing closure before retry.'
publication = read(R / 'RESEARCH_PUBLICATION.json')
sha = publication['research_commit']
assert git('branch', '--show-current').decode().strip() == BRANCH
assert git('rev-parse', 'HEAD').decode().strip() == sha
assert not git('diff', '--cached', '--name-only').strip()
back = read(ROUND / 'delivery/REMOTE_READBACK.json')
assert back['commit'] == sha and back['all_byte_equal'] and len(back['files']) == publication['selected_files']
before = read(R / 'GOAL_BEFORE_PAUSE.json')
pause = read(R / 'GOAL_PAUSE_RESPONSE.json')
after = read(R / 'GOAL_AFTER_PAUSE.json')
assert before['actual_response']['goal']['threadId'] == GOAL_ID
assert before['actual_response']['goal']['status'] == 'active'
for observation in [pause, after]:
    assert observation['actual_response']['goal']['threadId'] == GOAL_ID
    assert observation['actual_response']['goal']['status'] == 'paused'
clock = read(R / 'RUN_CLOCK.json')
stop = read(R / 'NATIVE_PROCESS_STOP.json')
binding = read(R / 'ACTIVATION_BINDING.json')
assert read(R / 'STOP_EVIDENCE.json')['owned_local_stop_checks_pass']
baseline = read(R / 'R001_IMMUTABILITY_BASELINE.json')
unchanged = all((REPO / item['path']).is_file() and hashlib.sha256((REPO / item['path']).read_bytes()).hexdigest() == item['sha256'] for item in baseline['files'])
assert unchanged
research_changes = git('diff', '--name-status', publication['parent'], sha).decode().splitlines()
assert all(item.startswith('A\t' + PREFIX) for item in research_changes)
outside = [p for p in git('diff', '--name-only', 'HEAD').decode().splitlines() if not p.startswith(PREFIX)]
assert not outside
isolation = {'observed_at_utc': now(), 'R001_files_checked': len(baseline['files']),
             'R001_all_unchanged': unchanged, 'tracked_changes_outside_R002': outside,
             'research_commit_only_adds_R002': True, 'research_added_files': len(research_changes),
             'baseline_manifest': 'R001_IMMUTABILITY_BASELINE.json',
             'limit': 'Byte checks and scoped command history; not a claim to continuously monitor unrelated processes.'}
write(R / 'FINAL_ISOLATION_OBSERVATION.json', isolation)
pause_dt = datetime.fromisoformat(pause['observed_at_utc'])
elapsed = pause_dt.timestamp() - clock['T0_unix']
beijing = timezone(timedelta(hours=8))
pause_cn = pause_dt.astimezone(beijing).isoformat()
main_cn = datetime.fromisoformat(stop['at_utc']).astimezone(beijing).isoformat()
summary = {
    'round': 'CB2D-R002-20261016', 'status': 'CHECKPOINT', 'original_target': 'UNRESOLVED',
    'COMPLETE_N2': 'NOT_COVERED', 'COMPLETE_X2': 'NOT_COVERED',
    'RUN_ID': binding['RUN_ID'], 'native_problem_id': binding['native_problem_id'],
    'ACTIVATION_ID': binding['ACTIVATION_ID'], 'goal_thread_id': GOAL_ID,
    'T0_utc': clock['T0_utc'], 'HARD_END_utc': clock['HARD_END_utc'],
    'native_stopped_at_utc': stop['at_utc'], 'goal_pause_observed_at_utc': pause['observed_at_utc'],
    'actual_goal_status': after['actual_response']['goal']['status'],
    'elapsed_seconds_T0_to_pause_observation': elapsed,
    'pause_before_HARD_END': pause_dt.timestamp() < clock['HARD_END_unix'],
    'research_commit': sha, 'research_remote_readback_all_byte_equal': True,
    'research_remote_readback_files': len(back['files']), 'research_readback_finished_at_utc': back['finished_at_utc'],
    'research_readback_sha256': hashlib.sha256((ROUND / 'delivery/REMOTE_READBACK.json').read_bytes()).hexdigest(),
    'R001_files_byte_unchanged': len(baseline['files']),
    'verification': {'scoped_independent_reviews': 'AUDIT_FINDING_ONLY', 'whole_problem_Rethlas': 'NOT_COVERED',
                     'Horizon_Lean': 'NOT_COVERED', 'provider_cancellation_receipt': 'UNKNOWN_WHERE_NO_PROVIDER_RECEIPT'},
    'R003_started': False, 'post_pause_actions': 'Only record and publish the actual pause/closure and read back those exact committed bytes.',
    'closure_commit_readback': 'Separate final local receipt; this document cannot contain a receipt for its own not-yet-created commit.'}
write(ROUND / 'delivery/CLOSURE.json', summary)
report = f'''# CB2D-R002-20261016 交付报告

**CHECKPOINT：原始一般二维唯一性仍为 UNRESOLVED；完整严格嵌套 N2 与完整非嵌套 X2 均为 NOT_COVERED。**

本轮已实际研究、合流并保存证明及失败稿。没有以子类、必要条件或范围审计替代完整分支排除。原预选 k,d、系数一平面波、完整复远场、全部原壁、完整源序列及幅值锚点、全部共振核、隐藏流体的两套真实场均保留。

## 本轮交付的数学内容

- M004 建立实际两相零分支上的全局对数提升；L 独立重建该精确范围并排除完整穿孔端。一般非孤立源边界端仍未排除。
- 对非圆椭圆外壁，严格嵌套同数据假设迫使两个焦点都属于内材料闭包；L 对此准确子类独立审查。两个焦点均被包住、焦点位于内壁及任意一般外壁仍未排除。有理共形图的逆坐标延拓只是作者侧进一步限制。
- 实际 Hardy 源分解及中心改变下的源类不变性，经新非作者 L2 对冻结全文独立重建，等级 AUDIT_FINDING_ONLY。已证源关系仍全部平衡，未取得排除完整比较对所需的不平衡关系。
- 主控合成了规范零分支、真实源边界障碍、完整类分支入口及独立交叉域攻击。显示的普通交叉次水平域不能到达隐藏物理对角线；不认同隐藏场，也不主张不存在特殊源继续。
- X1 保留真实度量可积性，得到实际非线性切换系统与全阶形式递推；无限自由数据、平坦余项和全球实现仍无控制。X2 以原单位平面波的实际圆障碍 R=2/k 严格否定中间正性猜想 Re(U/p)>=0：下游壁点 -0.045054 < Re(q/(kp)) < -0.043829。全部 Hankel 尾界和 BigInt 有向区间证书经独立非模型复运行逐字节一致；这不是原题反例。

完整原目标与 15 份承重推导逐字节汇入 [PROOF.md](../results/PROOF.md)。查阅 [结果](../results/RESULT.md)、[依赖](../results/DEPENDENCIES.md)、[案例覆盖](../results/CASE_COVERAGE.md)、[迁移表](../results/TRANSFER_LEDGER.md) 与 [恢复说明](../results/RESUME.md)。新网页解析外壁归约和完整源接口先复算再纳入依赖，未凭作者标签接受。

第一未证箭头仍是：**同一固定单位平面波的完整实际源/胞腔兼容条件，推出任意余下严格嵌套双壁及整个可实现非嵌套切换系统不可能存在。**

## 停止理由与审查边界

所有当前路线都已给出具体阻断：混合/离对角及非孤立源端未排除；真实切换系统缺少全局估计；已有源关系相互平衡；普通交叉域不到隐藏对角线；不同的 gauge 正性路线被实际源精确否定。主控在亲自合成和新增不同攻击后未找到可执行的新输入，依 TASK 提前检查点停止，未为跑满六小时扩写局部条件。

L、L2 的审查仅覆盖各自冻结声明；后续作者推广不继承审查。没有完整 N2/X2 候选，故未开启两位新非作者完整分支重建门。没有整题 blueprint，自有验证服务 POST /verify 为 0；无 RETHLAS_VERIFIED。Horizon 只完成原生依赖任务准备与 dry-run，未启动模型形式化、Lean build 或公理审计；无 HORIZON_LEAN_VERIFIED。

## 真实身份、时钟与停止

| 项目 | 实际记录 |
| --- | --- |
| 同一原生 main / RUN_ID | {binding['RUN_ID']} |
| 同一 Goal 所属 thread | {GOAL_ID} |
| 同一原生 problem | {binding['native_problem_id']} |
| R002 ACTIVATION_ID | {binding['ACTIVATION_ID']} |
| 新 T0 | 2026-10-16 13:45:52 +08:00 |
| 六小时硬上限 | 2026-10-16 19:45:52 +08:00 |
| 原生 main 正常退出 | {main_cn}，exit 0 |
| 实际 Goal 暂停回读 | {pause_cn}，paused |
| T0 到暂停观察 | {elapsed / 3600:.4f} 小时，未重置 |

Goal 由用户在 UI 恢复，本机支持接口确认 active；工具没有修改存量 objective 的入口，旧 R001 objective 文本原样保留。R002 的用户授权、固定输入绑定及独立时钟控制本轮，未编辑数据库或创建替身 Goal。累计 usage/updatedAt 不是本轮计费或后来重置 T0 的依据。

八个职责池按四个实际数学槽位轮换，共九个原生子会话均完成。实际配置回执显示数学角色 gpt-6-astra / ultra；不将配置称为服务端权重证明。main、自有验证进程树均停止，8193 关闭；共享 8092 只读观察仍开放。没有其他项目的进程或服务操作。没有提供者取消回执，故提供者层状态保留 UNKNOWN。真实 Goal 暂停前后回执在 runtime；暂停后只有必要收尾归档和回读，无新研究、审查或 R003。

## 原生版本与证据限制

Rethlas 实际 887cc46427636bbdd235160a112f9a30ae81d040（dirty），远端 HEAD e7e48a6d30e7f0ddf0ed1909a594a1f0cfe2c2b7；Horizon v0.1.5 / c8885e05f1d0dff40f727ec45d5238b3c80b6336，远端 HEAD 50989563c6577356cd6fd5c916270d8a031fc2fb。存在版本漂移，未声称最新、未升级或覆盖安装。原生 doctor 通过；验证端点为本轮自有 http://127.0.0.1:8193（已停止）。Lean 4.34.0-rc2 / 6a10ac8c22beadecabdbb0919c2b50214762f91d；实际 mathlib HEAD 85e3a25e006c35636f0e53b0e9296caca2685bc0。Node v24.21.0 用于确切证书复运行。无购买、升级或付费回退操作。

证据缺口不抹平：R001 缺失的早期明文仍缺失；R002 dispatch 013 保存稿与实际传输的公式不一致，014 独立纠正；L 两条通知没有对应的调用前明文存档，虽然报告本身先已冻结。N1、I、M004、M013 的真实原检索返回是后来导出，与同期保存、重放和手工转录区分。受保护载荷不解码，提示文本哈希不冒充独立传输明文证明。详见 [派发审计](../runtime/DISPATCH_AUDIT.json)。

## 固定提交与回读

研究提交为 [{sha}](https://github.com/ddd99-debug/single-far-field-root/commit/{sha})，独立分支 `{BRANCH}`。只新增 {publication['new_files']} 个 R002 文件；四份原输入原字节不变。全部 {len(back['files'])} 个交付路径已按固定 commit + path 从远端取回并逐字节比较成功，结束于 {back['finished_at_utc']}；[完整回读证据](REMOTE_READBACK.json)。全部 {len(baseline['files'])} 个 R001 归档文件再次核验未变。

本报告、真实暂停回执及首次回读证据另作收尾提交；收尾提交的最终回读回执保存在本地，避免声称一个提交内包含自身尚未发生的回读。研究快照的 MANIFEST 保持冻结，收尾文件另列 CLOSURE_MANIFEST。完整外部论文、原始检索页、带签名 URL 的 stderr 和受保护内容不上传；本地证据及其哈希在 LOCAL_EVIDENCE_INDEX 中定位。未创建 PR、评论或启动 R003。
'''
(ROUND / 'delivery/REPORT.md').write_text(report, encoding='utf-8')
relative_files = [
    'delivery/REPORT.md', 'delivery/CLOSURE.json', 'delivery/REMOTE_READBACK.json',
    'runtime/GOAL_BEFORE_PAUSE.json', 'runtime/GOAL_PAUSE_REQUEST.json',
    'runtime/GOAL_PAUSE_RESPONSE.json', 'runtime/GOAL_AFTER_PAUSE.json',
    'runtime/FINAL_ISOLATION_OBSERVATION.json', 'runtime/RESEARCH_PUBLICATION_REQUEST.json',
    'runtime/RESEARCH_STAGE_RETURN.json', 'runtime/RESEARCH_COMMIT_RETURN.json',
    'runtime/RESEARCH_PUBLICATION.json', 'runtime/RESEARCH_PUSH_REQUEST.json',
    'runtime/RESEARCH_PUSH_RESPONSE.json', 'runtime/PUBLICATION_PATHS.txt',
    'runtime/close_round.py', 'runtime/CLOSURE_PATHS.txt', 'runtime/CLOSURE_PUBLICATION_REQUEST.json',
    'delivery/CLOSURE_MANIFEST.json']
paths = sorted(PREFIX + p for p in relative_files)
(R / 'CLOSURE_PATHS.txt').write_text('\n'.join(paths) + '\n', encoding='utf-8')
add = ['git', 'add', '--pathspec-from-file=' + str(R / 'CLOSURE_PATHS.txt')]
commit = ['git', '-c', 'user.name=ddd99-debug', '-c', 'user.email=291098338+ddd99-debug@users.noreply.github.com',
          'commit', '--quiet', '-m', 'CB2D R002: record actual Goal pause and complete fixed-commit readback']
write(R / 'CLOSURE_PUBLICATION_REQUEST.json', {'saved_before_mutation_at_utc': now(), 'parent': sha,
      'branch': BRANCH, 'commands': [add, commit], 'scope': 'R002 closure records only; mathematical research has stopped.'})
files = {}
for path in paths:
    if path == PREFIX + 'delivery/CLOSURE_MANIFEST.json':
        continue
    data = (REPO / path).read_bytes()
    files[path] = {'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
write(ROUND / 'delivery/CLOSURE_MANIFEST.json', {'prepared_at_utc': now(), 'research_commit': sha, 'files': files,
      'self_exclusion': 'The manifest does not hash itself; its own bytes are checked during final fixed-commit remote readback.'})
stage_return = actual_command(add)
assert stage_return['returncode'] == 0
changes = git('diff', '--cached', '--name-status').decode().splitlines()
assert len(changes) == len(paths) and all(line.startswith('A\t' + PREFIX) for line in changes)
for path in paths:
    assert git('show', ':' + path) == (REPO / path).read_bytes(), path
commit_return = actual_command(commit)
write(R / 'CLOSURE_COMMIT_RETURN.json', {'stage_return': stage_return, 'commit_return': commit_return})
assert commit_return['returncode'] == 0
closure_sha = git('rev-parse', 'HEAD').decode().strip()
receipt = {'committed_at_utc': now(), 'closure_commit': closure_sha, 'research_parent': sha,
           'branch': BRANCH, 'control_files': len(paths), 'actual_goal_status': 'paused',
           'push_and_final_readback': 'PENDING_SEPARATE_LOCAL_RECEIPTS'}
write(R / 'CLOSURE_PUBLICATION.json', receipt)
print(json.dumps(receipt))
