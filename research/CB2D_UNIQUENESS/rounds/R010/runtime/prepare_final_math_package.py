"""Single-writer R010 delivery; run only after completed/frozen/read MAIN003."""
from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];RT=ROOT/'runtime';F=ROOT/'results/frozen'
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def write(name,text):
 p=ROOT/name;p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8',newline='\n') as f:f.write(text.strip()+'\n')
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
comp=read(RT/'dispatches/MAIN_003/COMPLETION.json')
assert comp['exit_code']==0 and comp['final_exists']
assert (F/'MAIN_003/FROZEN_MANIFEST.json').exists()
assert (ROOT/'results/coordinator/READ_LEDGER_005.json').exists()
assert '接受 A001' in (F/'MAIN_003/SCOPED_ADJUDICATION_003.md').read_text(encoding='utf-8')
assert 'CHECKPOINT' in (F/'MAIN_003/DECISION_003.md').read_text(encoding='utf-8')
clock=read(RT/'RUN_CLOCK.json');stamp=datetime.datetime.now(datetime.timezone.utc).isoformat()

write('REPORT.md',r'''
# CB2D-R010 结果：限定配置排除；一般分支仍开放

终端等级 **CHECKPOINT**。新接受一个完整原配置的限定违反类，证据为 **AUDIT_FINDING_ONLY**。没有完成一般 X2、N2、M 或原 CB2D，也没有 Rethlas 整题或 Lean 验证。完整原题、原预固定 k,d、单位平面 p、全部原壁、两套实际 q、两相、共振核和隐藏流体不变。

## 1. 最强新增结果与明确界限

对于原题中的完整同数据对，若共同无界流体 E 有一个暴露正交原壁交点，在两条暴露射线为正轴的欧氏正交 Cartesian 图坐标中写

\[
\Gamma_1(t)=(t,at^2+bt^3+et^4+ft^5+O(t^6)),\quad
\Gamma_2(t)=(ct^2+d_3t^3+gt^4+ht^5+O(t^6),t),
\]

则必有

\[
\boxed{d_3=b=2ac,\qquad f+h=2(ec+ag)+4ac(a^2+c^2).}
\]

**具有至少一个上述点并违反任一条件的完整原非嵌套配置，不能同数据。** 这是一个限定配置类，不是构造出物理散射反例的个数。无需其它顶点直角、隐藏交点有限、原壁解析或非共振。t 是图参数，不是弧长。这一物理比较图交点与旧复源 S 的 corner arrival 不同。

证明使用原单位平面支付的两个实际非平凡相位、原 C∞ 壁上的有限消失阶，以及同一 E 中的全部共同单侧 jets。对两个不同偶数阶 m<n，同一图系数满足

\[
C=f+h-2(ec+ag)-3b(a^2+c^2)+2ac(a^2+c^2)
=\frac{k^2(b-2ac)}{(r+1)(r+3)}\quad(r=m,n).
\]

所有自由共振系数保留后合法消去；k>0 给上述条件。完整作者证明在 [A001 §9](results/frozen/A_001/PERSONAL_DERIVATION_001.md)，新非作者的[完整重建](results/frozen/R1_002/RECONSTRUCTION_002.md)、[首报](results/frozen/R1_002/FIRST_REPORT_002.md)及原 main 的[限定裁决](results/frozen/MAIN_003/SCOPED_ADJUDICATION_003.md)分别冻结。

满足这些条件的直角配置、非正交交点和整个剩余比较图仍未排除；未证明每个 X2 都有违例点。没有全球新颖性结论，定向内部检索也不等于遍读全部历史。

## 2. 全图与直接 N2 的实际攻击

main 加 A/B/C 进行了两阶段实算，随后原 main 作跨稿合流；结果不只是一份计划。

| 攻击 | 已算出的关系/阻断 | 本轮等级 |
|---|---|---|
| 全图完整源反应矩阵、局部复指数测试 | 公共辐射秩一块；隐藏 Hermitian 交叉量不定；两边实际角模式与原 p 的体项相容 | D，未排除一般 X2 |
| 高阶共同源 jet | 导出上面的准确违反类；不决定远弧源或隐藏反应量 | S 一个限定类 |
| 实际凹扇域继续 | 共同 C∞ jets 未给统一阶乘界；flat 差、隐藏芽差及截断环带体源保留 | B002，D |
| 原环域完整共振核与双壁源矩阵 | N=ker H=ker B，原 p 右端自动在 ran H；全部材料共振保留 | C002，D |
| 外圆完整 Hankel 通道 | 原 incoming 系数保留，对出射源表示自动成立，不支付环域 Cauchy 匹配 | C002，D |
| main 的振幅正测度及两次跨稿代入 | 齐次配对自动；模平方留下体项；局部补片保留另一原壁的内部迹 | MAIN002/003，D，未独立审查 |

主控实际将振幅测度 η=L(|φ_c|1_A) 与 N2 完整源残余 w_c=p−S₊β_c 配对。r±=w_c|Γ± 满足

\[
\int_{\Gamma_-}|\alpha_c|\bar r_-+
\int_{\Gamma_+}|\beta_c|\bar r_++\int_A\bar w_c\,d\nu_c=0.
\]

此式自动成立；η≥0 不给 r± 消失或不同时消失。尝试模平方后，右端是不可删的

\[
\int_A |\phi_c|\,(2|\nabla w_c|^2-k^2|w_c|^2),
\]

其值没有被证明为零，也没有已付的反向符号。在假想完整源实现 w_c=0 时，这些式仅为 0=0，仍允许实际相位给 ν_c(A)>0。

对于 X2 真胞腔 V⊂Q_j，即使赠予 B 尚未证明的全部局部继续并向材料交集填入 ψ，仍有

\[
\int\overline{Z+\psi}\,d[L(|U_j|1_V)]
=\int_{\Gamma_\ell\cap V}\bar q_\ell|U_j|\,ds\quad(\ell\ne j).
\]

隐藏积分不因局部修补消失。完整总源 Σ+Lψ 还具有原非零辐射量，不能把它删成零源。全部 Hankel 核 Φ=(i/4)H₀⁽¹⁾、LΦ=−δ、正则余项与产品强迫保留。[MAIN003 完整合流](results/frozen/MAIN_003/PERSONAL_CONFLUENCE_003.md)是新作者计算，未继承 R1 的审查。

## 3. 分别报告目标与断点

| 目标 | 当前状态 |
|---|---|
| 新限定实际配置排除 | 1 类：上述外露正交点违反类；限定 AUDIT_FINDING_ONLY |
| 新一般定性源约束 I | 0；旧严格源相位/辐射张量已去重，未重算新成果 |
| M | UNPROVED；没有新增原 μ 零混合质量结论 |
| 一般严格 N2 | UNPROVED；仍未排除完整双壁点态残余 r₋=r₊=0 |
| 一般非嵌套 X2 | UNPROVED；保留所有不落在上述违反类的完整图 |
| 原 CB2D | UNPROVED；无完整原题 blueprint |

X2 第一未证箭头：完整原单位平面和两壁同时点态源/Cauchy 实现，排除仍满足所列局部条件的非零完整胞腔系统。具体残余是另一原壁的实际内部迹；即使无隐藏流体，完整边 Cauchy 实现仍未排除。N2 的竞争残余是两壁 r± 同时零，或其等价的完整内 Hankel 系数余项；不能以有限维数或光学正性代替证明。

R005 C 仍是在假想 N2 对的同一原源、同一 S、同一原 μ 上给 μ(Mixed)>0；不是角点质量全为零或 N2 已证。R007/R008 的局部继续、有限基底 R 界和整个开区间 P_hist=0 结果均保留原审查范围。未将其升级为 proper、全局有限分支或零混合质量。R009 反射校正方案未作为默认主线重新启动。

单一决定见 [DECISION](DECISION.md)：完成实际两阶段攻击、主控合流及一位新非作者的限定挑战后，按准确残余有界冻结 CHECKPOINT；不为用满时长扩写同一预算，不自动 R011。这不是所有未来方法不可能的结论。

## 4. 审查、身份和运行证据

本 S 只有一位新非作者 R1 的限定全链重建，原 main 作限定采用；两者不算同一完整分支的两份独立报告。没有完整 X2/N2 候选，未触发两份全分支重建；没有原题 blueprint，整题验证提交为零。R1 自写高阶弧长转换和压力测试没有额外独立验收。[REVIEW_SCOPE](REVIEW_SCOPE.md)、[PROOF_INVENTORY](PROOF_INVENTORY.md)、[DEPENDENCIES](DEPENDENCIES.md)给出准确版本与阅读边界。

沿用 main `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`、problem `cb2d/CB2D-R001-20261016`、Goal `01a142a2-c65a-7932-8fcb-cc05c5f7674b`。激活 `CB2D-R010-20261019T074408Z-a723e674`，T0 为 2026-10-19 07:44:08Z（香港15:44:08），六小时硬截止13:44:08Z（香港21:44:08），准备计时，不继承旧窗口。Goal 原目标文本和 createdAt 保留，新窗口单独绑定。实际接口记录见 INPUT_BINDING 与 runtime；每次可见指令已在派发前保存并与实际传输比对。

实际原生模型上下文是 gpt-6-astra / ultra；后端权重 UNKNOWN。Rethlas 本机 `887cc464…`（有原有修改），上游 `e7e48a6d…`；Horizon 本机 `c8885e05…`、v0.1.5，上游 `50989563…`，未称最新版、未更新或改服务。Lean 4.34.0-rc2 (`6a10ac8…`)，mathlib `85e3a25e…`。本轮只读健康检查中 8092 verifier 拒绝连接、native doctor 退出1；没有完整候选，未将健康失败包装成数学审查。完整版本及真实输出见 runtime/ENVIRONMENT_READONLY.json、HEALTH_COMPLETION_001.json 与其元数据说明。

旧 memory/search 拒绝及缺失原样保留；未通过改数据库、共享服务、入口或模型补造成功。原生历史投影/落盘警告保存在原 stderr，文件证据与真实可见接口记录分别核对，不据此宣称所有 native 持久化健康。

数学报告不代替控制回执。固定提交及逐字节远端回读见 [REMOTE_READBACK](REMOTE_READBACK.md)，真实暂停、派发关闭和自有进程收尾见 [STOP_EVIDENCE](STOP_EVIDENCE.md)。旧轮原件、保护项及其它服务没有被本轮操作修改；R001–R009/recovery 的字节核对另有每次发布的 isolation 证据。
''')

write('DEPENDENCIES.md',r'''
# R010 依赖与迁移边界

固定任务 `2dadde7567c946ce3b5871f07f2351ea62312097`；数学基线 `921098754f8c262631d4b9f9b69273fa2c3ca8cd`。任务原字节及清单检查 PASS，详情 runtime/TASK_VERIFICATION.json。R001 本轮承重源固定于 `ce7d35d53c1c7ead4963a728ad03423a3107dbb8`，精确 bytes/hash/blob 在 runtime/INPUT_VERIFICATION.json。

| 依赖/输入 | 本轮用途与读取 | 可继承的准确边界 |
|---|---|---|
| 原 PROBLEM；R001 full source/radiation、PLANAR_STARTING_IDENTITIES | 原 main/角色按需全文；外层全文核读承重源 | 原固定 unit p、Φ、源法向、完整原壁/两相；非三维定理迁移 |
| R001 ACTIVE_FILLED_CELLS、EXPOSED_GEOMETRY、ROOT_ERRATA/ADJUDICATION | 全图/胞腔及 E 暴露点；实际全文读取 | 隐藏交点不要求有限；H 中不识别 U₁/U₂；包络不当 C∞ 原材料 |
| R001 BOUNDARY_JET_PROOF、ROOT_TWO_PHASE_CONTACT | A、原 main、R1 读取承重全文；R1 重建自含半图/Carleman链 | 每一实际非平凡实投影有限阶；不添原壁解析性，不凭旧 correct 标签 |
| A001 §9、MAIN002 任意阶复算、R1 精确首报及重建 | 唯一新增接受 S | 仅外露正交真实交点违反类；没有全图必然违例定理 |
| MAIN001 全源矩阵/实际 CGO + SCOPE_ADDENDUM | D，后续完整源/符号基础 | log supremum 只固定紧集，CGO 衰减只充分大参数；不删隐藏项 |
| R009 B001 源相位预算及 R001 radiation 力式 | 原 main 按完整相关原稿去重，外层读取范围另记 | 严格投影张量不是新 I；不复审全部旧 M/S 链 |
| B001/C001 完整共轭源、B002 凹扇域 | D，真实继续与全图残余 | 整 J₀ 修正保留；不增加辅助物理入射；局部 factorial/flat/隐藏/补片债务未付 |
| C002 完整环域核、H=K+iB 与 r± | D，直接 N2 | 全部材料共振保留；投影解不是实际源；外圆全通道不支付内侧匹配 |
| MAIN002 振幅正测度 | D，MAIN003 两次跨稿计算前件 | 内部零集测度保留；严格 ν>0 仅实际两相独立场；非物理平方模型仅反检验 |
| MAIN003 §§5–6 | 新作者级 D | 齐次湮灭、完整平方体项、隐藏壁配对和条件补片体源；未独立审查 |
| R005 C | 保留旧同源/S/原 μ 及原审查范围 | 本轮未重新全读十九前件；不承重为新 S，不解 M/N2 |
| R007/R008 限定继续与有限基底、whole OPEN P_hist | 保留准确作用域，本轮未重建全历史 | 不等于原 μ 零质量、proper 或全局有限分支 |
| R009 报告、更正、完整 MAIN/单源矩/C 稿与限定审查 | 固定失败边界及策略去重 | I 的零配对不当作完整 g 的零配对；反射校正不恢复为默认主线 |

读取证据分开保存：原 native 角色各 READ_LEDGER、原 main 001/002/003账本、外层 results/coordinator/READ_LEDGER_001–005。hash-only、定向索引和全文读取不是同一状态。先前缺失的旧第二首报、R001早期明文及 memory/search 证据没有补造。

S 的基础分析边界为光滑 Dirichlet 正则性、局部 Laplace Dirichlet/Hopf/调和共轭、Fourier/Plancherel/H²、内部解析/UCP和二维出射 Rellich；关键非解析壁有限阶有原自含证明，未引入未读 C033/HHT 黑箱。没有全公理形式化或全世界新颖性审查。
''')

write('REVIEW_SCOPE.md',r'''
# R010 实际审查范围

唯一新独立检查是新 R1（`01a15340-2774-7962-a3b3-011fc907e7f5`）对冻结 A001 §9 完整限定链的重建。它不是一般 X2/N2 的全链审查，也不是 Rethlas 服务或 Lean 验证。

- 作者正文 SHA256 `d3620966c590d2e79200d120eec66fb444724232fe1cfe4003a6e96dddaeb1e1`，25747 bytes；作者冻结 manifest `2899effb526b188d5d879d1ae96410f1b3645588ad8976cac479acf53726fc9b`。
- 首报 SHA256 `fd2eb334c20c0b8210ff364e3a886181f97e73db23b3fa63077efe933f917e75`，11936 bytes；详细重建 SHA256 `671ca98fb5f6a8f4e7ce2d71358eb2747601b703fc9c746893ad6c51e9554809`，24802 bytes。
- 外层先行不可覆盖副本于 **08:40:37.6506098Z** 冻结，见 reviews/R1_FIRST_002/FIRST_REPORT_BINDING.json。当时 native 角色尚未结束；其最终正文 hash 与先行副本相同。R1自己的创建/记录时间另列，不混同为此副本时钟。

R1 重建原平面支付的实际两相非平凡性、C∞ 原壁有限阶、自含半图/反射/Carleman、全部共同 jets、两不同偶数阶、任意偶数 r 的完整模式/trace、自由 λ 与交换号、k>0 比较，以及完整违反类的反证接口。它未发现此限定链的阻断缺口。原 main 在 MAIN003作**限定接受 / AUDIT_FINDING_ONLY**，外层核读同意该准确范围。

不覆盖：一般 X2/N2/M/CB2D；所有满足局部条件的图；A §§4–8 的全部旁支；MAIN002/003、B002、C002的新计算；旧复源角点/混合/无穷到达；任何形式级数收敛或实际全图继续。R1 读过旧 R001 报告，非历史盲审；不冒称两个独立当前审查者。

R1补充的高阶弧长转换、k=0/自由λ压力测试及展开细节不因此获得额外独立验收。外层的曲线局部模型同样是未审非物理诊断，不参与接受 S 的证明。不把审查者新增证明倒记成作者早期已写内容。

完整范围以 results/frozen/R1_002/REVIEW_SCOPE_002.json 及 MAIN003/SCOPED_ADJUDICATION_003.md 为准。原 main/外层的再核算是主控裁决，不是第二位新非作者。完整分支候选数0、完整分支双重重建数0、整题服务提交0。
''')

write('CASE_COVERAGE.md',(F/'MAIN_003/CASE_COVERAGE_003.md').read_text(encoding='utf-8')+'\n外层采用说明：这是原 main 的准确覆盖表；来源冻结文件及 hash 见 PROOF_INVENTORY，不额外扩大审查范围。\n')
write('MAIN_CONFLUENCE.md',r'''
# R010 原 main 亲自合流索引与外层采用

原 main 的三个完整新稿均在证明清单中，按实际完成后冻结；没有用作者摘要代替承重全文。

1. [MAIN001](results/frozen/MAIN_001/PERSONAL_DERIVATION_001.md)：完整 X2 实际场/法向、源反应矩阵、隐藏块及不同 CGO 攻击；连同 SCOPE_ADDENDUM 使用。
2. [MAIN002](results/frozen/MAIN_002/PERSONAL_CONFLUENCE_002.md)：全文读 A/B/C 后复算任意阶直角条件、完整源 jet 与隐藏支撑；实际开展不同的非线性振幅正测度攻击，保留内部全部零集。
3. [MAIN003](results/frozen/MAIN_003/PERSONAL_CONFLUENCE_003.md)：全文读 B002/C002/R1，限定裁决 A；§5把振幅测度与 N2 点态源残余配对并保留模平方体项，§6与真实 X2 补片源配对并保留内部原壁积分。

外层已全文读上述稿及新 R1 首报/重建，接受 MAIN003对唯一 S 类的准确采用和有界 CHECKPOINT 建议。新合流公式仍是 AUTHOR_RESEARCH/D，未升级成独立验收或新一般源约束 I。

两处编辑阅读边界：MAIN003(3.1) 的 V=−Sfχ−S(χλcap)按 B002原式仅在 χ=1 的局部流体邻域识别 V；全域恒等式对象是 χZ₀。RESULT_003中“用户指定的首报hash”实际指本轮外层预存 MAIN003派发所给hash，不是用户原启动语含有该hash。这里明确说明，不回写原冻结作者文件，也不增加数学范围。

原 main 的单一数学去留全文在 [DECISION_003](results/frozen/MAIN_003/DECISION_003.md)。外层控制/发布动作独立留据，不由 main 的 CHECKPOINT文字冒充完成。
''')

write('DECISION.md',r'''
# R010 单一下一决定

**CHECKPOINT：有界冻结本轮已实际检验的路线，发布准确正文和审查范围，关闭本轮派发并暂停同一二维 Goal。** 此为外层核读原 main 完整新合流与裁决后的采用决定；动作是否完成以 STOP_EVIDENCE 为准。

已执行真实两阶段攻击：全图源矩阵/局部复指数；高阶实际源连接与不同的振幅正测度；B的凹扇域继续和隐藏/补片残余；C的全共振核、完整两壁/全部通道。随后 main 实际跨稿代入，得到自动齐次湮灭、不能删的模平方体项和不变的内部原壁配对。新非作者对成熟 S 做完整限定重建。停止依据是这些明确的已算残余，不是首轮受阻、作者返回、文件数或额度。

接受一个外露正交原壁交点违反类。一般 X2、N2、M、原题仍未证明，新 I 为0。当前已检验输入没有给剩余完整点态源/Cauchy残余独立的零值、反向符号或非零见证；继续同族齐次测试、投影行或局部补片会重复上述预算。

X2第一未证箭头为完整原源实现排除剩余完整胞腔图；直接N2残余为 r₋、r₊不能同时零。保留完整残余，不把“需要新定理”本身登记为研究成果。本决定不声称其它未来机制不可能。

若用户以后明确授权新轮，只从固定正文与裁决恢复，不自动续用本轮时窗；任何新机制先说明其具体原源输入为何不是已有齐次湮灭、公共辐射或紧支修补恒等式。R009反射校正不恢复为默认路线。不自动R011。
''')

write('RESUME.md',r'''
# R010 固定恢复断点（不是自动续研授权）

数学入口：REPORT → PROOF_INVENTORY → MAIN003完整合流/限定裁决 → 所用A/R1或B/C正文。以这些固定文件恢复，不相信可能落后的native memory。R008末次memory和R009被拒memory/search缺项不补造、不换入口重试。

沿用既有main `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`、problem `cb2d/CB2D-R001-20261016`、Goal `01a142a2-c65a-7932-8fcb-cc05c5f7674b`。本轮activation `CB2D-R010-20261019T074408Z-a723e674`，T0=2026-10-19T07:44:08Z，硬截止13:44:08Z。这个窗口结束后不得恢复/补时；Goal收尾见STOP_EVIDENCE。没有R011授权。

唯一新增接受范围：原完整X2配置含一个E暴露正交交点，指定Cartesian图系数违反 d₃=b=2ac 或 f+h=2(ec+ag)+4ac(a²+c²)，则不可能同数据。一位新R1的准确重建支持，AUDIT_FINDING_ONLY；不覆盖其它图，不是旧复源corner到达排除。

X2保留的完整残余：另一原壁在真胞腔内部的 ∫bar q_ℓ |U_j|，隐藏芽差δ_H、完整边Cauchy实现、局部补片体源。N2保留全部环域/材料共振；Hc=b和外圆全部incoming通道自动，完整 r₋=r₊=0 或等价内Hankel余项的排除未证。振幅正性对这些残余的线性测试自动，平方有体项。

M/N2/X2/原题均UNPROVED。R005 C原同源/S/μ正混合质量保留；R007/R008等原限定结论和首报范围不升级。没有完整原题blueprint，不提交局部题替代整题服务。

旧R001–R009、recovery、三维/Pharos、C064、分叉、canonical/control、PR91及他项服务不动。只在R010目录和独立分支归档；无merge、force-push、Issue/PR消息。
''')

inventory=[
 ('A_001/PERSONAL_DERIVATION_001.md','A 初始完整图、双相与§9唯一限定S；只有§9及其前件获此次R1覆盖'),
 ('B_001/PERSONAL_DERIVATION_001.md','B 独立完整源/共轭对合，D'),
 ('C_001/PERSONAL_DERIVATION_001.md','C 原环域与固定源竞争/反攻击，D'),
 ('MAIN_001/PERSONAL_DERIVATION_001.md','原main全图矩阵及CGO实际攻击，D'),
 ('MAIN_001/SCOPE_ADDENDUM_001.md','必须并读的紧集/大参数范围'),
 ('MAIN_002/PERSONAL_CONFLUENCE_002.md','原main高阶源连接、振幅正测度，D'),
 ('B_002/PERSONAL_DERIVATION_002.md','真实凹扇域、全部源、阶乘/flat/隐藏/补片残余，D'),
 ('C_002/PERSONAL_DERIVATION_002.md','完整共振核、双壁点态源残余、全部Hankel通道，D'),
 ('R1_002/FIRST_REPORT_002.md','新非作者对A限定链的真实首报，AUDIT_FINDING_ONLY'),
 ('R1_002/RECONSTRUCTION_002.md','上述限定链的详细独立重建，新增补充不自动再审'),
 ('MAIN_003/PERSONAL_CONFLUENCE_003.md','原main两次跨稿实际合流，新增式作者级D'),
 ('MAIN_003/SCOPED_ADJUDICATION_003.md','首报到达后的实际限定采用，不回填旧pending'),
 ('MAIN_003/CASE_COVERAGE_003.md','原main实际全案例覆盖与未证状态'),
 ('MAIN_003/DECISION_003.md','原main单一数学去留及精确断点'),
]
lines=['# R010 完整证明与裁决清单','', '下列均为真实角色完成后冻结的原件。主控和外层按各READ_LEDGER记录全文/范围读取；表内hash不替代证明。原始提示词、实际可见派发、完成回执、完整公开工具输出与对应stage在runtime/dispatches和input/prompts；不导出模型私有推理。','', '| 冻结原件 | bytes | SHA256 | 用途/审查范围 |','|---|---:|---|---|']
bindings=[]
for rel,scope in inventory:
 p=F/rel;b=p.read_bytes();digest=h(p)
 lines.append(f'| [{rel}](results/frozen/{rel}) | {len(b)} | `{digest}` | {scope} |')
 bindings.append({'path':'results/frozen/'+rel,'bytes':len(b),'sha256':digest,'scope':scope})
lines+=['','辅助阅读边界：R1精确REVIEW_SCOPE_002.json及各FROZEN_MANIFEST；MAIN001范围附记；外层MAIN_CONFLUENCE中的χ=1局部识别说明。R1首报先行不可覆盖副本在reviews/R1_FIRST_002，最终hash相同。','', '这是一项限定S及D诊断集合；不是完整一般X2/N2或原题蓝图。旧证明只按真实承重来源引用，没有重新全面建库。']
write('PROOF_INVENTORY.md','\n'.join(lines))
write('delivery/PROOF_BINDINGS.json',json.dumps({'at_utc':stamp,'files':bindings,'claims_not_promoted_by_hash':True},ensure_ascii=False,indent=2))
write('delivery/FINAL_MATH_DECISION_BINDING.json',json.dumps({'at_utc':stamp,'activation_id':clock['activation_id'],'native_main_stage':'MAIN_003','native_completion':comp,'decision':'CHECKPOINT','limited_configuration_classes_accepted':1,'new_general_source_constraints':0,'M':'UNPROVED','N2':'UNPROVED','X2':'UNPROVED','original_problem':'UNPROVED','independent_scope':'A001 section 9, one fresh R1; no full branch candidate','original_main_adjudication_sha256':h(F/'MAIN_003/SCOPED_ADJUDICATION_003.md'),'outer_whole_main003_read_ledger':'results/coordinator/READ_LEDGER_005.json','pause_or_publication_claimed_by_this_binding':False},ensure_ascii=False,indent=2))
print(json.dumps({'proof_bindings':len(bindings),'decision':'CHECKPOINT','acceptance':'one scoped S / AUDIT_FINDING_ONLY'}))
