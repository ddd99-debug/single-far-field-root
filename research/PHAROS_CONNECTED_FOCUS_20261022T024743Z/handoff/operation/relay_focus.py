"""Relay the human's authorized resource decision after baseline publication."""
from pathlib import Path
import datetime, hashlib, json, subprocess

ROOT = Path('/home/ddd/src/Pharos')
CONTROL = Path('/mnt/g/AI4Math/Pharos-local/research-steering/20261022-focus3d')

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def dump(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')

assert (CONTROL / 'BASELINE_SNAPSHOT.json').exists(), 'Freeze the complete public baseline before transition.'
assert not (CONTROL / 'DELIVERY.json').exists(), 'Already delivered; inspect acknowledgment instead of duplicating.'
request = (CONTROL / 'USER_REQUEST.txt').read_text().strip()
if (CONTROL / 'BASELINE_PUBLISHED.json').exists():
    baseline = json.loads((CONTROL / 'BASELINE_PUBLISHED.json').read_text())
else:
    cfg = json.loads((CONTROL / 'ARCHIVE_CONFIG.json').read_text())
    baseline = {'publication_status': 'UPLOADING',
                'snapshot': json.loads((CONTROL / 'BASELINE_SNAPSHOT.json').read_text()),
                'url': 'https://github.com/ddd99-debug/single-far-field-root/tree/' + cfg['branch'] + '/' + cfg['prefix'] + '/baseline',
                'complete_remote_readback_not_yet_claimed': True}
policy = json.loads((CONTROL / 'POLICY.json').read_text())
policy['status'] = 'HUMAN_AUTHORIZED_RELAYED'
policy['activated_at_utc'] = now()
policy['baseline_archive'] = baseline
dump(CONTROL / 'POLICY.json', policy)

header = '''# Current human command — THREE_DIMENSIONAL_COUNTEREXAMPLE_FOCUS_20261022

用户原文：''' + request + '''

This is the current explicit operator authorization. It supersedes the earlier
3C3U/six-research-actors-per-project allocation and continuous 2D campaign.
The complete public research baseline of both projects has been frozen locally
and is being uploaded to the existing PRIVATE ddd99-debug/single-far-field-root
repository in a new additive infra branch. Ops will verify the full remote
publication and also archive the final handoff and 2D
pause state. No credentials/private actor homes/local memory are uploaded; no
local research is deleted and no canonical mathematical claim is promoted.

3D cb-uniqueness-20261010t153933z: main + TWO combined research shares total
(workers AND helpers count together), active native verifier <=1 only as needed.
Focus on strict ORIGINAL-TARGET counterexample construction. Main owns exact
assignments and autonomous route choices, reuses reviewed Rethlas mechanisms at
their exact scope, avoids duplicate research, and must state the next review and
route stop-loss criteria. Finish useful in-flight whole gates/handoffs naturally;
do not refill surplus old shares. Do not hide additional model actors as helpers.

2D sff2d-connected: DRAIN already in-flight audits/checks to their natural return,
no fresh research/revisions or endlessly extended new verification queue. Preserve
all accepted, rejected, unverified and interrupted work with exact status, write a
resumable checkpoint, PAUSE the native Goal (never complete the unsolved target),
and signal DRAIN_READY for ops to stop confirmed project actors and services.

Both exact mathematical targets, model configurations and current desktop account
remain unchanged. No paid API, account switch, forced push, history deletion or
new research deadline. Existing 30-minute controls/four-hour macro reviews apply
to the active 3D project. A route stop-loss is not a claim that the original goal
is solved. Main may explore new mechanisms within the two research shares.

Material: materials/resource-focus-20261022/START_HERE.md in each project.
Baseline archive: ''' + baseline['url'] + '\n\n---\n\n'
op = ROOT / 'OPERATOR.md'
(CONTROL / 'OPERATOR_BEFORE.md').write_bytes(op.read_bytes())
op.write_text(header + op.read_text())

shared = '''这是用户已经明确批准并要求执行的资源决策，不再是前一轮的咨询。
原题标准仍是完整证明或严格原题反例；几何、预定k/d、系数恰为1的单平面波、全部观测方向完整复远场均不改变。
保持现有模型、reasoning配置、当前桌面账号；只允许按需一个原生验证器，不增加账号或付费API。
初始两项目公开研究全量快照已完整冻结，正在上传；最终远端路径/blob/清单核对由ops完成，状态及链接见ARCHIVE_BASELINE.json。为节省额度，上传传输与本次已授权的收缩/自然收尾并行，不等待网络期间继续旧预算研究。
请自行将人类原文追加进expert_guidance/INSTRUCTIONS.md并更新GUIDANCE/ROUTES及检查点；ops不编辑你们的数学真值库。
仅在准确范围复用历史结论。已绑定的历史正面机制、失败和原审信用均保留；没有native登记不等于结果不成立。
不要为本次调整增加证明审核或重跑已审历史。待审作者稿、独立无缺口意见与native接受继续分开记录。
'''

specific = {
    'cb-uniqueness-20261010t153933z': '''
立即停止补充旧六份研究容量。自然收束已有整包审核及非保留角色的当前交接，不强杀有用工作；收缩到main＋两份研究容量，worker/helper合计最多2。正在采样的等待作者也计容量，原生验证器另按需最多1。
按你自己的RESOURCE_DECISION_20261022_1028.md，可先保留：两端同时共振的真实连接传输，以及针对真实目标场的源控制。具体人选、任务及后续替换由你决定，ops不向worker分配数学任务。
主攻同一原单位平面波下两个不同合法连通三维障碍、精确完整复远场相同的反例。不要把源零点、一次下降、有限秩代数或小残差报告成原题闭合。
充分利用C093—C095的双壁逆/原平面波远照射/联合自洽与度数闭合等正面机制，保留它们的真实拓扑缺口；C043、C137及已证唯一性类也应作为实际约束和反检验。每个新任务写清准确旧结果、现成消费者、真正新增的一箭；直接阅读相关原文，不重跑整套历史、不声称C001—C151全已读懂。
保持你自己的全局判断和探索新机制的主动性：不要被C3/C2名字锁住；当证据推翻一条路线时，可在两份容量内转向新的、经可行性反检验的机制。不要以自主探索为由恢复证明/证否平均分配或暗增助手。
在human_report/RESOURCE_FOCUS_ACK_20261022.md记下接收、真实保留角色/进程与自然收束清单。在control/focus-20261022/STATE.json保存machine-readable cap、active_roles、review_due_at及当前精确任务。在human_report/NEXT_REVIEW_20261022.md写出下一次复盘：具体香港时间、两结构任务自然交付/失败时提前触发、输入历史与可检验里程碑。
复盘止损至少包括：只有固定秩代数或绝对小误差；不能同时支付原载荷、完整辐射约束与所需相对误差；或两模块结束后仍给不出第二整张零壁的独立闭合输入。遇到这些情况，应停放该具体设计并综合失败，不能自动追加更多腔体/端口/模态。复盘须回答是否得到可供合法完整零壁使用的真实控制、第一条未付的独立箭头、继续/改线理由；事实数量、轮数和进程活跃不算通关。
不要以止损为由把原题Goal标成complete/blocked或自行暂停；保持原题持续研究，在授权容量内调整机制。
''',
    'sff2d-connected': '''
现在进入DRAIN，不再补位作者、助手、修订轮或新研究。仅让收到本指令前已经在途的原生审核/独立整包核查自然返回；不要把此前所有候选重新开gate排队以延长收尾。已经开始的验证请保持原冻结版本，失败记录与修订候选均原样保存。
当前研究作者若尚在运行，至最近安全的自然报告边界保存成果后不再追加新轮；在途助手返回后记录内容并停放。已成熟但没有启动审核的整包保持UNVERIFIED/待审，不为暂停临时新增审查。
用native工具将现有Goal设为paused，原因是用户明确要求暂停，不标complete/blocked，不改Goal数据库。写可恢复检查点、每件结果/候选/失败的路径、哈希及准确审核状态，保存全部公开数学成果与原文，不删除任何本地研究。
请先写human_report/RESOURCE_FOCUS_ACK_20261022.md说明已接收和在途清单。收尾完成后写control/focus-20261022/DRAIN_READY.json，至少包含：ready_for_ops_stop、native_goal_status、in_flight_audit_remaining、active_research_roles、checkpoint_path、accepted_fact_ids、unverified_candidates、pause_tool_receipt_path。ready=true必须对应已无在途审核/研究角色且native Goal paused。
ops会读取DRAIN_READY与实际进程，再停止仅属于本项目的main/tmux、研究循环、验证及其他服务，并补传最终归档。不要自行重启Goal或自动恢复；恢复等待人类后续明确指令。
'''
}

deliveries = []
for project, session in [('cb-uniqueness-20261010t153933z', 'pharos-v3-cb1010'),
                         ('sff2d-connected', 'pharos-v3-sff2d')]:
    p = ROOT / 'runtime/projects' / project
    packet = p / 'materials/resource-focus-20261022'
    packet.mkdir(parents=True, exist_ok=True)
    (packet / 'USER_REQUEST.txt').write_text(request + '\n')
    dump(packet / 'POLICY.json', policy)
    dump(packet / 'ARCHIVE_BASELINE.json', baseline)
    text = '# Human-authorized resource decision\n\n' + request + '\n\n' + shared + specific[project]
    (packet / 'START_HERE.md').write_text(text)
    short = ('【人类已批准执行：RESOURCE_FOCUS_20261022】\n' + request +
             '\n\n初始全量研究归档已经完整冻结并在上传。请立即完整读取 materials/resource-focus-20261022/START_HERE.md，'
             '执行其中只针对本项目的资源收缩/暂停要求，更新你的指导、路线和实际回执。'
             '这是明确人类授权，取代先前3C3U配置，不是咨询。保留模型账号与原题，ops不会向worker分配数学任务。\n' +
             ('三维：main＋2研究份额（workers/helpers合计），主攻严格原题反例，自主选线，写明下次复盘与止损。' if project.startswith('cb-') else
              '二维：只让已在途审核自然收尾，不新开作者/修订/gate；保存全部成果，native Goal paused后给DRAIN_READY。'))
    panes = subprocess.check_output(['tmux', 'list-panes', '-t', '=' + session, '-F', '#{pane_id}\t#{pane_current_path}']).decode().splitlines()
    assert len(panes) == 1
    pane, cwd = panes[0].split('\t', 1)
    assert Path(cwd).resolve() == p.resolve(), 'Unexpected pane ownership.'
    buffer = 'focus3d-' + project[:8]
    subprocess.run(['tmux', 'load-buffer', '-b', buffer, '-'], input=short.encode(), check=True)
    subprocess.run(['tmux', 'paste-buffer', '-p', '-d', '-b', buffer, '-t', pane], check=True)
    subprocess.run(['tmux', 'send-keys', '-t', pane, 'Enter'], check=True)
    deliveries.append({'project': project, 'session': session, 'pane': pane,
                       'at_utc': now(), 'message_sha256': hashlib.sha256(short.encode()).hexdigest(),
                       'packet_sha256': hashlib.sha256(text.encode()).hexdigest(),
                       'bracketed_paste': True, 'interrupted': False})
dump(CONTROL / 'DELIVERY.json', deliveries)
print(json.dumps(deliveries, ensure_ascii=False, indent=2))
