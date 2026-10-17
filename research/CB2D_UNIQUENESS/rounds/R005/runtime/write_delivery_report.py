"""Render the already adjudicated R005 scope with actual stop/pause/readback receipts."""
import json
from datetime import datetime
from pathlib import Path

R = Path(__file__).resolve().parent
ROUND = R.parent

def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))

pub = read(R / 'RESEARCH_PUBLICATION.json')
back = read(ROUND / 'delivery/REMOTE_READBACK.json')
binding = read(R / 'ACTIVATION_BINDING.json')
clock = read(R / 'RUN_CLOCK.json')
pause = read(R / 'GOAL_PAUSE_RESPONSE.json')
after = read(R / 'GOAL_AFTER_PAUSE.json')
stop = read(R / 'STOP_EVIDENCE.json')
isolation = read(R / 'ISOLATION_AUDIT.json')
assert after['actual_response']['goal']['status'] == 'paused'
assert after['actual_response']['goal']['threadId'] == binding['goal_thread_id']
assert back['all_byte_equal'] and back['commit'] == pub['research_commit']
assert stop['owned_local_stop_checks_pass'] and isolation['old_rounds_all_unchanged']
elapsed = (datetime.fromisoformat(pause['observed_at_utc']).timestamp() - clock['T0_unix']) / 60
base = 'https://github.com/ddd99-debug/single-far-field-root/blob/' + pub['research_commit'] + '/research/CB2D_UNIQUENESS/rounds/R005/'
target = ROUND / 'delivery/REPORT.md'
assert not target.exists(), 'Version any later correction explicitly.'
text = f'''# CB2D-R005 交付记录

本轮以 CHECKPOINT 交付：完成一般角点义务 C 的准确条件范围；M、一般 N2、X2 和原完整唯一性问题仍未闭合。完整证明及两份新非作者全链重建均已保存。非形式证明与模型审查不等于整题 Rethlas 验证或 Lean 证明。

| 对象 | 本轮状态 |
| --- | --- |
| C：corner-only 与完整实际源不相容 | PROVED，限冻结正文；AUDIT_FINDING_ONLY |
| M：原实际角向测度的混合到达质量为零 | UNPROVED |
| 一般严格嵌套 N2 | UNPROVED；仍缺 M 或另一完整排除 |
| 非嵌套 X2 | UNPROVED；不由 C 覆盖 |
| 原 CB2D 唯一性问题 | UNPROVED |

对假设严格嵌套等完整复远场对的同一实际分支，C 的结论为 mu(Mixed)>0。它保留原预定 k,d、单位平面波、实际 q、全部源项及共振核，并允许弯曲共同源分量。新证明把角点高层聚集限制到有限的临界共同源零点，再与同一实际测度上的加权矩相矛盾：

    integral f_t dmu -> 2g(z0)>0,
    integral f_t exp(-m A_b) dmu -> 0  (m=1,2,...).

这里 f_t(y)=t y^2/(t^2+y^2)、A=R-2log rho；未假定层数可积。冻结候选 SHA256 为 b856878f894902e69864163a3562f9f5e6eb9c2ba9b390b88d0d23e14624fafb。两份首报先独立冻结，后合流；其覆盖范围不向后继作者稿扩张。

[完整 C 正文]({base}results/reviews/corner_scope/frozen/C_CORNER_EXCLUSION_CANDIDATE_004_v2.md)、[审查裁定]({base}results/reviews/corner_scope/ROOT_ADJUDICATION.md)、[本轮结果]({base}results/RESULT.md)、[恢复断点]({base}results/RESUME.md)。

M 已开展两轮实质推导与跨作者挑战。完整源乘积、全部模态、混合闭圈周期、出射微分场、曲线反射和实际源 Hardy 估计均作了具体计算。尚缺的第一箭头仍是：完整原固定源不能支持正原角向质量的混合到达。局部估计不自动转移到原测度；非对角余项、壁间常数和人工出口贡献没有被删除。后续作者结果及失败以 RESULT/RESUME 的最终准确范围为准，并不继承 C 的独立审查。

实际复用身份：RUN_ID `{binding['RUN_ID']}`，problem `{binding['native_problem_id']}`，Goal `{binding['goal_thread_id']}`。本轮唯一 ACTIVATION_ID `{binding['ACTIVATION_ID']}`。T0 为 `{clock['T0_utc']}`，六小时硬截止 `{clock['HARD_END_utc']}`；实际暂停回执时间 `{pause['observed_at_utc']}`，自 T0 约 {elapsed:.1f} 分钟。旧 Goal 的历史目标文字与累计计数没有被伪装成本轮时窗或额度目标。

本机自有进程/端口停止检查通过；独立的服务提供方取消回执在未返回处仍记为 UNKNOWN。没有调用整题验证，没有 Horizon/Lean 完整覆盖声明，没有新物理辅助入射或匹配搜索。早期缺失明文没有补造；可见提示词与真实接口返回分开保存，受保护传输不作明文逐字认证。

独立发布分支 `{pub['branch']}`，固定研究提交 `{pub['research_commit']}`。该提交的 {len(back['files'])} 个选定文件已完成认证远端原字节回读，全部相等。旧 R001–R004 共 {isolation['old_files_count']} 个基线文件及路径集合校验未变；本轮未操作其他项目的 Goal、工作区或服务。只新增 R005。原本地完整回执、外部原文与未公开载荷留在本轮本地证据区，公开索引保留其 hash。

本报告与真实暂停、研究提交回读凭据随后由独立封存提交固定；该封存提交自身的后续回读保存在 `runtime/FINAL_CLOSURE_READBACK.json`，避免声称当前文件包含尚未发生的自身回读。没有启动 R006。
'''
target.write_text(text, encoding='utf-8')
print(json.dumps({'report': str(target), 'elapsed_minutes_to_actual_pause': elapsed}, ensure_ascii=False))
