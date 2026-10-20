"""Write the coordinator's reports only after completed, read final adjudication."""
from pathlib import Path
import datetime
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "runtime"
assert sys.argv[1:] == ["--accept-reviewed-partial"], "Requires explicit coordinator adjudication"
assert (R / "COORDINATOR_FINAL_MATH_READ_RECEIPT.json").is_file()
for stage in ["R1_001", "R2_001", "MAIN_003", "C_003", "MAIN_004"]:
    completion = json.loads((R / "dispatches" / stage / "COMPLETION.json").read_text())
    assert completion["exit_code"] == 0 and completion["final_exists"]
    assert (ROOT / "results/frozen" / stage / "FROZEN_MANIFEST.json").is_file()

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name, text):
    with (ROOT / name).open("x", encoding="utf-8") as stream:
        stream.write(text.strip() + "\n")

main2 = ROOT / "results/frozen/MAIN_002/PERSONAL_CONFLUENCE_002.md"
assert digest(main2) == "7e2308e8c48fc89308a53329821fe3b211259f79150c6ae2acc876d7a9e01f56"
binding = {
    "at_utc": now(),
    "activation_id": "CB2D-R013-20261020T074014Z-06ec3192",
    "main_id": "01a142a8-a0ec-7a13-bc4a-d08725f2f8cf",
    "goal_thread_id": "01a142a2-c65a-7932-8fcb-cc05c5f7674b",
    "problem_id": "cb2d/CB2D-R001-20261016",
    "fixed_task_commit": "0189b8a05b4befee0815f15774adde3c7fa23826",
    "math_baseline": "6712d3bcddee230a72b7e1b225fa08d716cb8745",
    "reviewed_object": main2.relative_to(ROOT).as_posix(),
    "reviewed_object_sha256": digest(main2),
    "partial_result": "Each complete complex far-field fiber of original "
                      "smooth Jordan materials for fixed unit plane wave is finite.",
    "project_status": "ACCEPTED_PARTIAL_AFTER_TWO_FRESH_SCOPED_RECONSTRUCTIONS",
    "evidence_level": "AUDIT_FINDING_ONLY",
    "fresh_reviews": {},
    "main_final_adjudication": {},
    "new_individual_pair_exclusions_registered": 0,
    "new_global_constraint": "Finite ambiguity, excluding infinite actual fibers",
    "M": "UNPROVED", "X0": "UNPROVED", "N2": "UNPROVED",
    "X2": "UNPROVED", "CB2D": "UNPROVED",
    "whole_original_problem_proved": False,
    "rethlas_whole_problem_verified": False,
    "horizon_lean_verified": False,
    "literature_priority": "UNKNOWN",
    "next_decision": "BOUNDED_CHECKPOINT",
    "goal_status_at_math_report": "See actual control readbacks; pause not presumed",
}
for role in ["R1", "R2"]:
    folder = ROOT / "results/frozen" / (role + "_001")
    binding["fresh_reviews"][role] = {
        "first_report_sha256": digest(folder / "FIRST_REPORT_001.md"),
        "full_reconstruction_sha256": digest(folder / "FULL_RECONSTRUCTION_001.md"),
        "scope_sha256": digest(folder / "REVIEW_SCOPE_001.md"),
        "verdict": "correct within stated scope",
        "new_reviewer_repair": False,
    }
for name in ["ADJUDICATION_004.md", "RESULT_004.md", "REVIEW_SCOPE_004.md"]:
    path = ROOT / "results/frozen/MAIN_004" / name
    binding["main_final_adjudication"][name] = digest(path)
with (R / "FINAL_MATH_BINDING.json").open("x", encoding="utf-8") as stream:
    json.dump(binding, stream, ensure_ascii=False, indent=2)
    stream.write("\n")

write("REPORT.md", r"""
# CB2D-R013 — 有限歧义与仍未闭合的唯一性

2026-10-20。本轮的数学决定是 **BOUNDED_CHECKPOINT**。取得一个适用于原材料全类的
限定全局结论：对原预固定 \(k>0,d\in S^1\) 和系数恰一的
\(p=e^{ikd\cdot x}\)，指定完整复远场的合法材料集合有限：
\[
 \mathcal F_{k,d}(F)=\{D:F_D(\cdot;d,k)=F\},\qquad
 \#\mathcal F_{k,d}(F)<\infty .
\]
它可以为空，也没有被证明至多一个。两位全新非作者分别完成同一冻结正文的全链重建；
原 main 逐份读取后作了限定裁决。证据等级 **AUDIT_FINDING_ONLY**；
文献首次性 **UNKNOWN**，不是整题 Rethlas 或 Lean 认证。

正文：[MAIN002 完整证明](results/frozen/MAIN_002/PERSONAL_CONFLUENCE_002.md)；
[R1 重建](results/frozen/R1_001/FULL_RECONSTRUCTION_001.md)；
[R2 重建](results/frozen/R2_001/FULL_RECONSTRUCTION_001.md)；
[原 main 裁决](results/frozen/MAIN_004/ADJUDICATION_004.md)。
准确版本和排除范围见 [REVIEW_SCOPE.md](REVIEW_SCOPE.md)。

## 新约束的承重链

原 \(|p|=1\) 与出射衰减把同一远场的全部实际材料限制在一个共同球内。
对固定实际成员，完整边界有限阶证明、先法向除法后取角向余项、内点解析性与紧性，
给出其真实外流体中有限的实相位零图，包括正常零点、角向端区和无顶点闭环。
同侧共同实际场芽可以沿整张光滑壁传播；每个有向完整零边至多对应一个合法材料，
即使两个竞争者的该共同芽相对它们自身藏在有界共同流体内。

不同的弱内含成员不能相切。严格内含时，实际内材料场在完整环域
\(A=D_{\rm out}\setminus\overline D_{\rm in}\) 给出
\(0\ne U_{\rm in}|_A\in H^1_0(A)\)、\((\Delta+k^2)U_{\rm in}=0\)。
不投影或删除共振核，直接 Fourier 估计给 \(|A|\ge\pi/k^2\)。
下降链各环域互不交，且总面积至多原 \(|D_0|\)，所以有限步取得一个实际内含极小成员。
因此
\[
 \#\mathcal F_{k,d}(F)\le 1+2e_{D_{\min}}<\infty ,
\]
其中 \(e_{D_{\min}}\) 依赖该实际成员的有限外部零图，不是仅由 \(k,R\) 给出的统一数值界。
没有使用材料类的 Hausdorff 紧性，没有把包络角点圆滑化，也没有假设隐藏场普遍相等。
这是新登记的全局约束；标准面积估计本身不登记为新源估计。

## 实际第二攻击及留下的源项

两位新上下文作者先各自冻结首稿，之后才交换路线。角谱方法完整保留原
\(\delta_d\)；任意输入的正则性捷径被数学反检验否定，未将非原输入当成原题数据。
原 main 的伸缩路线经查重属于 R012 已有储能关系，没有换名登记新突破。
后续实际展开原列形状路径、平面波规范能量、完整外零回路及最大材料填充，
并由 C 作非主导去留挑战。主控亲自合成后留下以下准确关系：
\[
 \dot f_t(d)-\frac{i}{4\pi}(\dot f_t,f_t)
       =-\int_{\Gamma_t}h_t|q_t|^2 .
\]
端点同数据时右侧累计等于完整有向面积 \(i(4\pi)^{-1}\int(\dot f_t,f_t)\)，不是零。
原固定入射的精确圆盘闭路径进一步给
\[
 \frac{i}{4\pi}\oint(df,f)=B[C(a_0)-C(a_1)]\ne0,\qquad
 C(a)=\frac{k}{4\pi}\int(1-d\cdot\theta)|f_a|^2 .
\]
该路径返回同一材料，含收缩和平移；不构造不同同数据材料，也不反驳单调嵌套命题。
它只检查端点面积捷径，检查状态单列，不继承有限性审查。

对每个完整实际比较胞腔的全部共振核，
\[
 \int_Cp^2\nabla(\xi/p)\cdot\overline{\nabla(\eta/p)}=0,\qquad
 \int_C\nabla(\xi/p)\cdot\overline{\nabla(\eta/p)}
       =2k^2\int_C\xi\bar\eta .
\]
复权没有正性；正形式保留全部质量。严格嵌套的相对能量差是
\(2k^2\|U_{\rm in}\|^2_{L^2(A)}>0\)，与旧壁伸缩矩之差一致，没有相反的零上界。
两色比较分别保留各完整胞腔及隐藏流体，不能逐点跨色抵消。
最大面积填充在非嵌套时产生不合法角点，在嵌套时只返回已有外成员。
这些是已经算出的断点，不是新的唯一性排除。

## 状态与第一未证步骤

| 对象 | 本轮最终数学状态 |
|---|---|
| 原完整远场纤维有限 | 限定接受；同一冻结证明有两份新非作者全链重建 |
| 无限实际歧义族 | 被上述有限性结论排除 |
| 新登记的实际不同对排除／完整分支排除 | 0 |
| 完整 M、完整 X0、一般 N2、一般 X2、原 CB2D | 全部 UNPROVED |
| R005 C、R007/R008、R010/R011 的旧限定成果 | 维持原结论与原审查范围，不升级 |
| R009 反射校正、R012 点极—全核修正—两色补偿默认路线 | 保持冻结 |

第一未证步骤是：完整原固定源还须排除有限纤维中的第二个合法成员。
在已实际计算的严格嵌套情形，最精确的剩余对象为
\[
 L(1_AU_{\rm in})=
 q_{\rm in}\delta_{\Gamma_{\rm in}}-q_{\rm out}\delta_{\Gamma_{\rm out}},
 \qquad
 S_{\Gamma_{\rm out}}q_{\rm out}-S_{\Gamma_{\rm in}}q_{\rm in}
       =1_AU_{\rm in}\ne0 \text{ 于 }A .
\]
这里 \(S_\Gamma\) 是完整 \(iH_0^{(1)}/4\) 层势；不是重新定义旧复零分量 \(S\)。
两张原壁的同一源矩与该非零环域场相容；\(ph\) 保留
\(p(\Delta h+2ikd\cdot\nabla h)\) 体强迫。不能把相容性写成矛盾。
原 \(S,\mu\)、所有层数和此前混合到达义务均未被本轮有限图替代。

**单一下一决定：冻结本轮为有界 CHECKPOINT。**
依据是不同机制已经实际计算、原 main 已亲自合流、C 已挑战去留，
且没有支持一个新可执行排除步骤的额外原源输入；不是作者返回、文件数或额度。
不自动 R014，也不提交没有完整原题 blueprint 的整题验证。

## 身份与交付边界

固定任务提交 `0189b8a05b4befee0815f15774adde3c7fa23826`；数学基线
`6712d3bcddee230a72b7e1b225fa08d716cb8745`。原 main
`01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`、problem `cb2d/CB2D-R001-20261016`、
Goal `01a142a2-c65a-7932-8fcb-cc05c5f7674b` 均真实核验并沿用。
activation `CB2D-R013-20261020T074014Z-06ec3192`，T0 07:40:14Z，
最大截止 13:40:14Z（香港时间 15:40:14–21:40:14），含准备、研究、审查和交付。
没有恢复旧窗口、创建替代 main/Goal 或设置额度消耗目标。

本报告在数学固定交付时写成，**不预称控制收尾已成功**。
实际暂停、派发关闭、自有进程回读及最终控制提交以随后生成的
[CONTROL_STOP.md](CONTROL_STOP.md) 和真实接口回执为准。
发布分支仅为 `root/cb2d-r013-20261020`，增量仅在 R013。
旧轮、recovery 与其他保护项按本轮实际入口字节核对；旧 memory/search 拒绝和缺项保留。
完整证明、失败、提示、派发、依赖、首报及回读位置见其余交付文件。
""")

write("PROOF_INVENTORY.md", r"""
# R013 证明与失败清单

正文不是由状态标签替代。全部原作者稿及不可覆盖首报保存在 frozen 目录，
实际提示和传输绑定在 input/prompts 与 evidence。未变旧稿在后续整目录冻结中重复出现的条目，
由 delivery/SECOND_WAVE_UNCHANGED_REFERENCES.json 和 FINAL_UNCHANGED_REFERENCES.json
指回第一次发布的相同原字节，不另复制大包。

| 冻结稿 | 实际内容 | 最终证据范围 |
|---|---|---|
| [A001](results/frozen/A_001/PERSONAL_DERIVATION_001.md) | 原闭材料 Hausdorff 局部隔离；实际场芽与法向纤维 | 作者稿加参与 C 的限定重建；不冒充两位新非作者对本稿的审查 |
| [B001](results/frozen/B_001/PERSONAL_DERIVATION_001.md) | 全分布角谱、原正问题、时间反演余项、非原输入数学反检验 | 诊断；原 δ_d 未变为 L²，未得到原不同对排除 |
| [MAIN001](results/frozen/MAIN_001/PERSONAL_DERIVATION_001.md) | 强迫伸缩场及全核配对 | 已查明回到 R012 储能；不是新排除 |
| [C001](results/frozen/C_001/THEOREM_INSTANTIATION_AND_CHALLENGE_001.md) | 定向实例化介质外部定理；实际同算子与完整壁源差别 | 不能将介质折射率差或可选照明套给原题 |
| [A002](results/frozen/A_002/PERSONAL_DERIVATION_002.md) | 有限原纤维作者证明；最大面积填充的源与合法性测试 | 同结论作者支持；准确新审查对象另为 MAIN002 |
| [MAIN002](results/frozen/MAIN_002/PERSONAL_CONFLUENCE_002.md) | 完整有限性证明 §§2–7；§9 完整原源外零回路测试 | 本轮两份新非作者重建和原 main 裁决的唯一固定对象 |
| [B002](results/frozen/B_002/PERSONAL_DERIVATION_002.md) | 原列形状微分、完整回路面积、复规范和完整核质量形式 | 参与 C003 与原 main 核对；不借用有限性独立审查 |
| [C002](results/frozen/C_002/CROSS_CHALLENGE_002.md) | A001 挑战、完整基础重建、C 自己新增有限性证明及勘误 | 新证明是作者工作，不是独立验收自身新证明 |
| [MAIN003](results/frozen/MAIN_003/PERSONAL_CONFLUENCE_003.md) | 原主控第二波逐式合流；有限纤维上的相对能量排序 | 真实第二攻击，保留正环域质量；不推出单例 |
| [C003](results/frozen/C_003/CROSS_CHALLENGE_003.md) | B 新公式重建、非主导去留挑战；规范差与旧伸缩矩连接 | 参与角色；新连接明确单列，未取得两份新非作者审查 |
| [R1](results/frozen/R1_001/FULL_RECONSTRUCTION_001.md) | MAIN002 指定全链及源计算的独立重建 | 限定 correct；原始首报、完整范围与读取账本均保存 |
| [R2](results/frozen/R2_001/FULL_RECONSTRUCTION_001.md) | 同一精确对象的另一独立全链重建 | 限定 correct；没有看到 R1 或 A/C 新证明 |
| [MAIN004](results/frozen/MAIN_004/ADJUDICATION_004.md) | 原 main 全文读两审查与 C003 后的最终数学裁决 | 有限性限定接受，唯一性未证；裁决不等于新增独立审查 |

协调者本人推导也全部保留：

- [001](results/COORDINATOR_RECIPROCAL_ANGULAR_MODEL_001.md)：抽象角算子诊断，无原障碍实现。
- [002](results/COORDINATOR_SHAPE_PATH_PROBE_002.md)：路径探针，保留回路面积与非自治项。
- [003](results/COORDINATOR_CROSS_CONNECTION_003.md)：首轮跨稿测试；原排版缺加号不覆盖。
- [004](results/COORDINATOR_FINITE_FIBER_PROBE_004.md)：有限性最初探针；当时未付步骤按当时状态保存。
- [005](results/COORDINATOR_FIBER_TO_SINGLETON_TEST_005.md)：完整原源仍保留实际环域场。
- [006](results/COORDINATOR_ERRATUM_006.md)：有新日期的准确加号勘误，旧 003 原件保持。
- [007](results/COORDINATOR_ORIGINAL_COLUMN_LOOP_TEST_007.md)：原固定平面波的精确圆盘闭路径面积诊断；原 main 新检查，未继承有限性审查。
- [008](results/COORDINATOR_METADATA_ERRATUM_008.md)：最终读取账本的冻结时间显示勘误；非数学稿，不改原始冻结时间。

两次合流快照保留其当时 PENDING 状态，不倒写为历史接受：
[首轮](results/FIRST_WAVE_CONFLUENCE_001.md)、
[第二轮](results/SECOND_WAVE_CONFLUENCE_002.md)。
无数值匹配、截断模态证书、全题 verifier 或 Lean 证明。
""")

write("REVIEW_SCOPE.md", r"""
# R013 精确审查范围

唯一两份新非作者共同审查对象：
`results/frozen/MAIN_002/PERSONAL_CONFLUENCE_002.md`，
28659 字节，SHA256
`7e2308e8c48fc89308a53329821fe3b211259f79150c6ae2acc876d7a9e01f56`。
完整读取正文；限定裁决覆盖 §§2–7 的有限原纤维证明及独立的 §9 条件源计算。

| 项 | R1 | R2 |
|---|---|---|
| 新非作者原生上下文 | `01a1588a-6a13-7001-891b-850ffb2fc7c2` | `01a1588a-74ed-7520-abc6-e51aab3f7035` |
| 不可覆盖首报 SHA256 | `4ff3f50113d42a8edb1e2cdf435e427f4b1f06341272d7e3bfc4b04cd39d5681` | `15d01c6fa4883f9848f45ddf00f022ab22974d6c971bfdea3707bad997a21578` |
| 完整重建 SHA256 | `b305188bdd376c4b2a9b507b8a17ca04145b019f17f1e70f42f9a4ee0159bf6c` | `85f87bdbcd03dc575e052ea54c3281aed2f1a0ed45a928f60c2ace92e1c54f0d` |
| 实际报告 | correct within stated scope | correct within stated scope |
| 新增假设／审查者补救证明 | 无 | 无 |

两者取得相同原问题、精确冻结稿、四份固定 R001 基础和任务/时钟/绑定；
没有取得 A/C 的新有限性证明或对方报告。完成并冻结后才交回原 main。
实际派发原文、传输字节一致性、模型/effort 与生命周期在
`evidence/final_math/R1_001/`、`R2_001/`；请求和观察均为 gpt-6-astra/ultra，
backend 权重 UNKNOWN。

两人分别重建：完整边界频率证明及二维桥接、角向端点一致控制、全部径向支、
圆截断相切和无顶点闭环、可能隐藏的同侧共同场芽、触碰内含排除、整边占据和注入、
全部实际环域核、Fourier 面积界与独立有限总面积、有限步取得真实极小成员。
§9 同时重算完整层势、两壁法向符号、二维辐射常数及 \(ph,\bar ph\) 体强迫。
较长的常规展开没有修补冻结稿的缺陷，不将新增审查者定理默认为已被复审。

限定接受**不包括**：单例、任何一般唯一性分支、可计算统一边数界、外部文献优先权、
MAIN002 §1 的未提供历史稿、A001 的独立 Hausdorff 证明、源基础的无关 Gram 定理、
MAIN003/C003/协调者007 的新诊断。C001–C003 是同一参与角色，不计为第三个独立验收。
原 main 的 MAIN004 和协调者对新诊断的核对不冒充两份新非作者全链重建。

项目结论：**ACCEPTED_PARTIAL**（有限原纤维及指定条件源计算），
证据等级 **AUDIT_FINDING_ONLY**。
原 M、X0、N2、X2、CB2D 全部 UNPROVED。
`RETHLAS_VERIFIED=false`、`HORIZON_LEAN_VERIFIED=false`；从未拿部分结果提交整题验证。
旧结论维持各自原审查边界。
MAIN004 读取账本对三项冻结时间的本地化显示见
[元数据勘误](results/COORDINATOR_METADATA_ERRATUM_008.md)；原 JSON/时钟均保持。
""")

write("DEPENDENCIES.md", r"""
# R013 承重依赖与读取边界

固定原题 SHA256 `6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876`。
任务三文件按 `0189b8a05b4befee0815f15774adde3c7fa23826` 原 Git blob 验证；
主数学基线 `6712d3bcddee230a72b7e1b225fa08d716cb8745`。
输入原字节、失败及恢复核验记录保留在 input/INPUT_BINDING.json 和 runtime/FIXED_TASK_VERIFICATION*.json。
较早简写及碎片请求单列保存，不替代最新完整任务。

有限性证明的历史承重基础固定在
`ce7d35d53c1c7ead4963a728ad03423a3107dbb8` 下的
`research/CB2D_UNIQUENESS/rounds/R001/results/math/`：

| 相对文件 | SHA256 | 实际作用与审查范围 |
|---|---|---|
| C/BOUNDARY_ORDER_AND_TRANSFER.md | `d64cb362dcdfa74ddf74120229916edd58dd3ffbe8c8a6746b6e1f5ee218926e` | 两新审查者全文重建加权调和频率、移心比较、二维 Helmholtz 桥接；不继承三维 correct |
| C/EXPOSED_GEOMETRY_DRAFT.md | `408e35a9fcea89f2db7d6999c027a0713424c014e6eedd6d007720970b0c77d3` | 全文读取，重建切向禁入；新的可能隐藏共同芽传播另证，不偷换旧可达性假设 |
| ROOT_FULL_SOURCE_RADIATION_001.md | `42581d79de390d9c30aa0583abb25eb2d320397f8790754397389ec161d8295a` | 全文读取；仅指定层势、原源、二维常数与光学式被两份审查重算，无关 Gram 不升级 |
| ROOT_ERRATA_001.md | `f6c99f92f12b675e4265ce6eaf3b80b22389a675ad343fcec34bc5ca1440bfb5` | 固定勘误和准确旧范围，非标签继承 |
| C/ACTIVE_FILLED_CELLS.md | `a4fa7516f7641f013c7a6740c4af76efa4bd06ca3d348d31e3c5e717c5aed990` | 原 main/C 实际承重全文读取；用于第二攻击的完整胞腔和隐藏流体，不是有限性审查漏读依赖 |

基本正问题、Rellich/内部唯一继续、光滑边界正则性和 Jordan 分离均按原声软外域使用。
有限性完整正文及两重建在需要处展开本轮新引理；面积界直接从 Plancherel 推出，
没有未读外部定理承担它。用一维额外变量把二维 Helmholtz 相位提升为调和函数，
不是把三维障碍定理直接迁移成二维障碍定理。

定向外部来源：

- [Stefanov–Uhlmann 作者原文](https://www.math.purdue.edu/~stefanov/publications/obst.pdf)：
  已由实际承重作者/协调者全文读取其三页版本，用于核对小体积夹层的范围；
  不把闭材料 Hausdorff 接近直接当该夹层假设，也不据此声称文献已有或没有有限纤维定理。
- [Hovsepyan–Vogelius v1](https://arxiv.org/abs/2507.13986v1)：
  C 按候选关键命题读取并实例化所需证明；介质对比的强迫项不能套到原同算子两壁。
  没有把期刊版本与所读 v1 自动认同。准确节次和读取量在 C001 账本。

原文文件只本地留存；获取链接、hash、准确引用与公开工具回读的导出范围均记录。
全文第三方输出不重复上传为论文副本；未删作者证明、提示或真实失败。
文献首次性 UNKNOWN，搜索命中或未命中均不承担数学证明。

旧 R005 C 与 R007/R008、R010/R011 只保留其原准确状态；本轮有限性不借它们完成 M。
原 S、原 μ、全部源余项、实际层数、两相、共振核与隐藏流体的量词没有被改写。
R012 的整核补偿链和 R009 默认反射校正链维持冻结。

分工读取不是全员遍历：A/B 先取得原题和必要基础，独立冻结首稿后才交换；
C 依实际候选定向去重和查外部定理。主控实际全文承重读取见各 READ_LEDGER；
协调者全文读取凭据见 runtime/COORDINATOR_*READ_RECEIPT*.json。
索引筛查、hash 校验、交付到 inbox 与实际全文阅读分别记录，互不冒充。
旧 memory/search 拒绝、R001 早期明文缺失及旧 native memory 缺项均不补造。
""")

write("RESUME.md", r"""
# R013 准确断点

本轮决定：BOUNDED_CHECKPOINT，不自动续轮。真实停止状态先读 CONTROL_STOP.md、
runtime/DEADLINE_GOAL_PAUSE_READBACK.json 和 GOAL_TOOL_PAUSED_READBACK.json；
不得把本数学报告的生成或作者返回当成 Goal 已暂停。

固定原任务 `0189b8a05b4befee0815f15774adde3c7fa23826`，
数学基线 `6712d3bcddee230a72b7e1b225fa08d716cb8745`。
原 main `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`，
problem `cb2d/CB2D-R001-20261016`，Goal `01a142a2-c65a-7932-8fcb-cc05c5f7674b`。
原六小时时窗 2026-10-20 07:40:14Z–13:40:14Z 结束或本轮冻结后不可复用、补时。
不创建替代 main/Goal，不恢复三维或 Pharos。

最小恢复阅读：

1. REPORT.md、REVIEW_SCOPE.md、PROOF_INVENTORY.md。
2. 精确 MAIN002 及两份 R1/R2 重建；若同一上下文已全文读且 hash 未变，可核对身份后复用。
3. MAIN004 最终裁决；按将采用的实际机制读取 MAIN003、B002、C003 与协调者007完整正文。
4. 旧前件只按 DEPENDENCIES.md 的实际承重范围取得，不能凭 correct 标签升级。

唯一已接受的新全局结论：原完整复远场纤维有限，允许零个、一个或有限多个。
没有统一可计算数值界或单例结论。R1/R2 只审同一 MAIN002 指定范围，
不自动覆盖其后任何诊断或新证明。

第一未证步骤：原完整固定源如何排除第二个合法材料。
严格嵌套的实际非零环域场及两壁源跳跃依旧相容；
一般 X2 的两色完整胞腔和隐藏流体仍保留。
有限图不能直接给单例；回路面积不等于端点范数差；
复规范全核形式为零，正形式留下质量；包络有角点或没有严格增长。
不要继续按原样派发这些已算清的捷径，也不要把“再证源不相容”当新输入。

M、X0、一般 N2、一般 X2、原 CB2D 全部 UNPROVED。R005 C 与旧限定成果不改判。
没有完整原题 blueprint，不提交整题验证。新研究仅在后续明确用户授权下开始，
需要新 activation/时钟并核验同一真实绑定；本文件不是启动指令。
""")

write("CONTROL_AND_DELIVERY.md", r"""
# R013 身份、真实派发与固定交付

本文件在数学交付阶段生成；实际停止在后续 CONTROL_STOP.md 中以接口回执确认。
不以生成文件、审查者返回、hash 或 CI 声称数学/控制成功。

原 main、problem、Goal 均以本机支持的原生接口核验；见
runtime/ENTRY_BINDING_CHECK.json、ACTIVATION_BINDING.json、
GOAL_ACTIVATION_READBACK.json 及真实 native `thread.started` 回执。
沿用原 Goal 的 createdAt 和 objective，R013 新窗口单独绑定：
`CB2D-R013-20261020T074014Z-06ec3192`，07:40:14Z–13:40:14Z。
初始准备和一次受阻读取包含在该窗口，未另起或重置计时。
Goal 原始文字中的旧 R001 窗口不作为 R013 时间额度。

作者以原 main 加 A/B/C 运作，A/B 为新上下文，先各自冻结首稿才交换；
成熟有限性对象由两个全新非作者 R1/R2 在空出的席位独立重建。
四个并发身份上限由登记包装在派发锁内检查；没有新替代总主控。
所有实质提示在 input/prompts 中先保存，运行前 hash 在 PROMPT_MANIFEST 和 DISPATCH 中，
真实可见传输在 ACTUAL_VISIBLE_PROMPT.md，VISIBLE_DISPATCH_AUDIT 逐字节比较。
请求/原生 turn context 均为 gpt-6-astra/ultra；backend 权重 UNKNOWN。
保持本机原审批流程和隔离包装，不购买、不升级、不修改共享模型/服务配置。

已固定并回读：

| 阶段 | 固定提交 |
|---|---|
| 原字节输入与真实绑定 | `d992a00e7a2eb23cca1081efa1634809507caf60` |
| 首轮作者实际数学 | `f6749272e7afcb207278a5114dba91e9baa00b37` |
| 第二轮数学与后续真实派发快照 | `9cb5490dc30d1c1116d1f5532a89cb013e840430` |

本次完整审查、最终裁决与总报告的固定提交由
delivery/MATH_FINAL_003_PUBLICATION.json 记录，并以同一 commit 的 GitHub raw API
逐文件对比原字节。回读由 REMOTE_READBACK.json 保存，失败初报和重试回执不覆盖。
最终控制记录随后单独增量提交和回读，不需要重新启动数学或模型。

独立收尾沿用已验证的允许接口路径，代码为 runtime/production_watchdog.py：
到最大截止或数学交付后的有界 CHECKPOINT 请求，先锁门关闭派发，
按 PID+创建时间仅处理本次自有登记任务，再对同一 Goal status-only paused 并 get 回读。
每项都有独立凭据。离线则 PAUSE_PENDING，重连只补暂停/回读，不补时。
它不依赖数学 main 最后回复。没有改数据库、共享服务或旧项目控制。

保护检查以实际入口字节为准，包括入口已有的 R012 三文件修改和 recovery helper 缺失；
这些不是本轮改变，不恢复、不暂存。每次发布核对全部旧 R001–R012 与 recovery 文件集和 hash。
基线后的提交路径仅允许 R013，分支 `root/cb2d-r013-20261020`。
三维/Pharos、C064、分叉、canonical/control、PR91 和他项服务均非目标。

本轮失败也保留：历史索引输出截断不算全文阅读，实际补读另记；
首稿 native TLS/ordinal 警告、来源超时/环境不可用、原 memory/search 拒绝和缺项均未改写成功。
R013 固定文件归档不是 native memory 追加成功。真实公开工具证据不导出隐藏推理，
第三方全文 payload 只本地保留并记录省略 hash；原作者数学和派发完整保留。
本轮未调用整题验证，未制造 RETHLAS_VERIFIED 或 HORIZON_LEAN_VERIFIED。
""")
print(json.dumps({
    "written_reports": [
        "REPORT.md", "PROOF_INVENTORY.md", "REVIEW_SCOPE.md",
        "DEPENDENCIES.md", "RESUME.md", "CONTROL_AND_DELIVERY.md",
    ],
    "binding": str(R / "FINAL_MATH_BINDING.json"),
    "scope": binding["project_status"],
    "whole_original_problem_proved": False,
}))
