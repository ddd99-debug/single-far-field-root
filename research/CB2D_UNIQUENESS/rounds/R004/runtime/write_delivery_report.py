"""Render the final human report from actual R004 publication/pause receipts."""
import json
from datetime import datetime, timezone, timedelta
from pathlib import Path

R = Path(__file__).resolve().parent
ROUND = R.parent

def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))

pub = read(R/'RESEARCH_PUBLICATION.json')
back = read(ROUND/'delivery/REMOTE_READBACK.json')
pause = read(R/'GOAL_PAUSE_RESPONSE.json')
after = read(R/'GOAL_AFTER_PAUSE.json')
clock = read(R/'RUN_CLOCK.json')
active = R/read(R/'CURRENT_EXECUTION_ATTEMPT.json')['relative_path']
stop = read(active/'NATIVE_PROCESS_STOP.json')
assert back['all_byte_equal'] and back['commit'] == pub['research_commit']
assert after['actual_response']['goal']['status'] == 'paused'
assert after['actual_response']['goal']['threadId'] == '01a142a2-c65a-7932-8fcb-cc05c5f7674b'
assert read(R/'STOP_EVIDENCE.json')['owned_local_stop_checks_pass']
assert read(R/'FINAL_PACKET_AUDIT.json')['all_assembly_checks_pass']
paused = datetime.fromisoformat(pause['observed_at_utc'])
elapsed = (paused.timestamp()-clock['T0_unix'])/60
local_pause = paused.astimezone(timezone(timedelta(hours=8))).isoformat(timespec='seconds')
sha = pub['research_commit']
url = f'https://github.com/ddd99-debug/single-far-field-root/tree/{sha}/research/CB2D_UNIQUENESS/rounds/R004'
report = f'''# CB2D-R004 交付与准确断点

本轮以 **CHECKPOINT** 提前结束。一般 N2、X2 及原始二维唯一性均未解决。
完成了实际推导、主控合流和两份新非作者完整模型重建，随后实际暂停原 Goal；
没有自动启动 R005。

## 已证范围及最强新增关系

两份准确冻结稿各获 R1/R2 的完整非作者重建，均未发现缺口或要求修补。
证据等级为 **AUDIT_FINDING_ONLY**，不等同于整题 Rethlas 或 Lean 认证。

1. 原实际源决定的作用常数为
   **K(z,w)=T0(z,w)−Σ_(m≠0) sign(m)|F_m|²**。
   T0 是 dT0=α(H,H#)、T0(0,0)=0 的整原函数，文内给出可去对角奇性的
   完整双角积分。保留原 q、全部有符号远场模态、二维 Hankel 常数和实际
   正 z-deck 的半径向圈。无限级数先在固定远外部路径上取极限；没有在
   材料内部评价原物理出射级数。这个常数有符号，不能替换成正光学范数。
2. 原单位平面波对应的实际 H,H# **没有共同仿射复直线零分量**。
   证明覆盖特征线、非单位模斜率、虚平移和物理直线；最后一类使用原 p
   处处非零及原散射场的合法反射粘合。它没有分类或排除弯曲共同分量。

准确稿为 [M001_v2]({url}/results/math/M_ACTUAL_MODAL_OFFSET_001_v2.md) 和
[M002_v2]({url}/results/math/M_NO_AFFINE_COMMON_COMPONENT_002_v2.md)。
完整原题与两稿汇编于 [PROOF]({url}/results/PROOF.md)；该汇编不是整题 blueprint。
[冻结清单]({url}/results/reviews/source_affine/FROZEN_MANIFEST.json)、
[R1 首报]({url}/results/reviews/source_affine/R1/FIRST_REPORT.md)、
[R2 首报]({url}/results/reviews/source_affine/R2/FIRST_REPORT.md) 与
[主控判定]({url}/results/reviews/ROOT_ADJUDICATION.md) 保留准确版本边界。
作者互查及其余新推导没有借用这两项审查的等级。

## 分别报告的未完成义务

| 对象 | 结论与第一缺口 |
|---|---|
| 角点高片数尾 | UNRESOLVED。须以同一 S 的完整原源及实际可达性排除弯曲共同零分量上的实际 K=0；局部有利情形中 nJ0 仍可能平衡作用常数。 |
| 正质量混合端 | UNRESOLVED。已合法局部化实际角测度并平均完整源作用，但仍未证明实际混合角测度为零。 |
| 一般 N2 | UNRESOLVED。上述两项义务均未闭合；不能由仿射排除替代一般分支。 |
| X2、隐藏流体与完整切换图 | UNRESOLVED。本轮没有新的不同实质输入，未另开重复长线。 |
| 无穷、非孤立及非 proper 端 | 新排除未覆盖；没有增添正规端、投影 proper 或全局有限层数假设。 |
| 原始完整 CB2D | UNRESOLVED；完整 blueprint 不存在，整题验证 NOT_COVERED。 |

混合端最强作者关系保留全源两项线性项、完整双源核、实际作用常数和路径圈数。
其源指标对角为 Z(a,a)=−i Δlog(w−bar a)/(8π)，反射平均后是有符号角增量，
不是完整核的正性。主控另外证明弯曲点反射会出现 PDE 强迫项，并以明确的
抽象 Goursat 级数否定特征乘积面上的过强有限阶推论。全局相位比例仍留下
原材料的非零 Dirichlet 共振场；这些失败点均完整归档。

NEW_PROBE 只经本轮作者重构其条件性局部前提，未记为 R003 已接受成果，
也不构成本轮一般源排除。没有辅助物理照射、反例优化、自由密度匹配或
删除正则余项。原固定 k,d、单位平面波、全部原壁、实际源、两相、共振核及
隐藏流体均保留。下一决定是冻结上述精确断点，等待新的实际源相关性输入；
不靠再定义不变量或参数变体继续消耗时长。

## 真实身份、时间及停止

- 原 Goal/chat：`01a142a2-c65a-7932-8fcb-cc05c5f7674b`。
- 原 native main / RUN_ID：`01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`。
- 原 problem：`cb2d/CB2D-R001-20261016`，历史名字保留，没有替代项目。
- R004 ACTIVATION_ID：`01a1470b-b542-7c11-9467-994a47469d0c`。
- 唯一 T0：`2026-10-16T23:24:12Z`；四小时上限：`2026-10-17T03:24:12Z`。
- 当前成功 native turn：`01a14713-bfd1-71c2-ba6a-8380458d3750`。
- native main 正常退出：`{stop['at_utc']}`；自有核查通过，8193 已关闭。
- 同一 Goal 的实际 paused 回执：`{pause['observed_at_utc']}`（北京时间 {local_pause}）。
- T0 至暂停观测约 **{elapsed:.1f} 分钟**，提前结束，未冒称用满四小时。

native 研究采用 main 加三作者，作者完成后轮换两名新非作者；五个子角色总计，
native 同时研究角色最多四个。本机实际 turn_context 记载 gpt-6-astra/ultra，
不冒称后端权重证明。五个角色均有 completed 和 release 的真实记录。
没有独立 provider 取消回执，保留 UNKNOWN；不把本机退出当成该回执。

最初只读权限和随后 MCP 拒绝均原样保留，受支持配置修正后在同一 main
和同一时窗继续；没有绕过权限、重置 T0 或新建 Goal。Horizon 的直接只读
权限查询返回不允许启动，未启动任务；没有整题 Rethlas 请求或形式化证明。

## 发布、回读与记录边界

固定任务提交 `d3c06eb9eb2349042485f9e02015217bec8db181`；
数学基线 `bc186502cd5b1e35e47640b0dc34d61cc6199ba6`。
独立分支 `root/cb2d-r004-20261016`；研究提交 **`{sha}`**。
该固定提交的 **{len(back['files'])} 个选定文件** 已逐项远端回读，原字节全部相等；
真实回执在 [REMOTE_READBACK.json](REMOTE_READBACK.json)。暂停及报告另作闭合提交，
其未来回读不能自包含于同一提交，最终回执另存本地。

R001/R002/R003 共 3579 个归档文件以及 R004 预检的 33 个文件均保持原字节。
只新增 R004；没有改动三维、Pharos、C064、分叉、canonical/control、PR91
或他项服务。该陈述依据文件核对与本次实际操作范围，不冒称持续监控他项服务。

实质派发的可见文本、hash、实际工具返回及时间关联均保存。受保护传输载荷
无法独立做明文字节比较，记录保留这一区别。B 的六条进度 commentary 为晚记，
A 的首次网页原始返回对象缺失；没有补造。R001 缺失早期明文保持缺失。
外部全文、受保护载荷和完整本机日志未整包发布；本地保存与 hash 索引见
[LOCAL_EVIDENCE_INDEX.json](LOCAL_EVIDENCE_INDEX.json)，不影响两稿冻结正文及
两份完整首报的发布。没有把本机完整性核对称为数学验证。
'''
dest = ROUND/'delivery/REPORT.md'
assert not dest.exists(), 'Do not silently overwrite a final report.'
dest.write_text(report, encoding='utf-8')
print(json.dumps({'path': str(dest), 'research_commit': sha, 'elapsed_minutes_to_pause': elapsed}))
