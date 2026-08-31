# R000 Takeover Hostile Audit Report

```text
TASK_ID = R000_TAKEOVER_HOSTILE_AUDIT
AUDIT_MODE = FRESH_NONAUTHOR_BYTE_SCOPE_DEPENDENCY_AUDIT
EXTERNAL_WEB = NOT_USED
OUT_OF_PACKET_PROJECT_EVIDENCE = NOT_USED
NEW_MATHEMATICS = NOT_ADVANCED
```

本报告只以 `control/PROJECT_CHARTER.md`、包内实际证据字节及其清单为依据。候选 `inbox/R000_takeover_candidate/*`、嵌入式作者总结、自审标签、模型共识和文件名均未被当作证明。`E/` 以下表示 `evidence/R000/library_materialized/R000_EVIDENCE_IMPORT_PACKET/evidence/`；`ROUND009`、`ROUND010`、`ROUND012`、`ROUND013`、`ROUND015`、`ROUND017`、`ROUND018`、`ROUND019`、`ROUND024`、`ROUND025`、`ROUND026`、`ROUND027`、`PAIR015`、`PAIR016` 均指 `E/` 下相应唯一主文件。未特别说明时，行号均指解压后的实际文件。

## PACKET_INTEGRITY

### 容器与结构

| 检查 | 结果 |
|---|---|
| ZIP 文件 | `R000_SINGLE_FAR_FIELD_TAKEOVER_AUDIT_PACKET.zip` |
| ZIP SHA-256 | `80a67adb66afafc3978c8583dfdfa3684a804d5116a4b500250287a595015ee1` |
| ZIP 条目数 | 38 |
| ZIP 压缩后字节数 | 771,808 |
| ZIP 解压后字节数 | 1,730,516 |
| 解压后普通文件数 | 38 |
| 路径穿越、绝对路径、重复条目 | 0 / 0 / 0 |
| 符号链接 | 0 |
| ZIP CRC (`unzip -t`) | 38/38 通过 |
| `CHECKSUMS.sha256` 覆盖 | 除清单自身外的全部 37 个文件，既无遗漏也无多列项 |
| `sha256sum -c CHECKSUMS.sha256` | 37/37 `OK` |
| `CANDIDATE_AUDIT_HASHES.sha256` | 7/7 候选文件匹配 |
| `PACKET_METADATA.json` 文件表 | 36 个 payload，恰好等于全部文件减去 `CHECKSUMS.sha256` 与 metadata 自身 |
| JSON 语法 | `PACKET_METADATA.json`、当前 `workflow.json`、`ROUND026_STATE.json`、`ROUND027_STATE.json` 通过；`workflow.json.pre_escape_fix` 不通过 |
| PDF 基本检查 | 13 页、未加密、无表单、无 JavaScript；逐页渲染并提取文本核验 |

`CHECKSUMS.sha256` 自身不自列；其直接计算值为 `3b67d8665201528fab96472ff08ae4c6cfcb44db68c6fea9284ff6bd9198771a`。全部文件的计算结果如下；`MATCH` 表示实际字节与包内清单一致。

| # | 文件 | SHA-256 | 结果 |
|---:|---|---|---|
| 1 | `CHECKSUMS.sha256` | `3b67d8665201528fab96472ff08ae4c6cfcb44db68c6fea9284ff6bd9198771a` | DIRECT |
| 2 | `control/PROJECT_CHARTER.md` | `8620a7199ec5c8395bc38dc66311d8e4ff237ea02d2daf73dfe5b91bca9d2f16` | MATCH |
| 3 | `rounds/R000/input/R000_TAKEOVER_HOSTILE_AUDIT_TASK.md` | `6b05e2aa488cbbfd068b2d199db6c1a1ffc51b69176e02ad9a93c48c3a3ea3b0` | MATCH |
| 4 | `rounds/R000/input/CANDIDATE_AUDIT_HASHES.sha256` | `ff77289d3c3d75db36e6f60419966cb2e160f3b5cbd1bc4af336622064f2edf8` | MATCH |
| 5 | `inbox/R000_TAKEOVER_RAW.md.sha256` | `643f246b48895f79a83a4d1fc76ef131015e649efd6164de5847a950d713b7ab` | MATCH |
| 6 | `inbox/R000_takeover_candidate/PROJECT_CHARTER.md` | `3baf2c1fa25b28e9cf69f4fd2abb1f7887a6dd99312e513039f0dbe1a12d95e3` | MATCH |
| 7 | `inbox/R000_takeover_candidate/CANONICAL_STATE.md` | `cf6d82d8a67258bf4a99c2998e345079bed3f5b619d506f3b3d72392d035bb4d` | MATCH |
| 8 | `inbox/R000_takeover_candidate/CLAIM_LEDGER.csv` | `1a3973f72e14428174181005c21ff681639f387ce6d2524ac25b72b12c5193d9` | MATCH |
| 9 | `inbox/R000_takeover_candidate/workflow.json` | `25e9d156dd8a3d868ef5418f1251a5be5ed486ec05aaa9fa59a1921503d04dcd` | MATCH |
| 10 | `inbox/R000_takeover_candidate/workflow.json.pre_escape_fix` | `6ee4fe8128ad4076aae4ea4f18b6de559ab089be002bc37ef95b4baca21d2b72` | MATCH |
| 11 | `inbox/R000_takeover_candidate/DEPENDENCY_GRAPH.mmd` | `3922f4171e316aa25753a76c4d7e7a0bd2696829bf3e38fd35b112da71830c9b` | MATCH |
| 12 | `inbox/R000_takeover_candidate/EXTRACTION_REPORT.md` | `4dbaa91a23670405dfa93eb631deda697caa593b9ad0b07a3cec76bfdf5767fe` | MATCH |
| 13 | `E/PAIR015_GLOBAL_AXIS_GERM_MASTER.md` | `55a95c5bf572bb09ef1f152e27e04c84450886603808eae83b88006b2b53e09e` | MATCH |
| 14 | `E/PAIR016_PAIRED_AXIS_MASTER.md` | `f9be19cae3d2ab121c408f30c679c67c98fb29c4c10ac23f658c6a2d2cb3b56d` | MATCH |
| 15 | `E/PROJECT_CHARTER_single_far_field_R000.md` | `791869ac83be29d32f8c2170bf6c8961be16edfc3bf7c78e3c00237760294419` | MATCH |
| 16 | `E/ROUND005_EXACT_STANDING_WAVE_SHEET_AND_ENDPOINT_MASTER_CN.md` | `18d0de502628daf5e02c97e0a2fdfeb4d9a502f7f08459b5d70eef362060f690` | MATCH |
| 17 | `E/ROUND009_MULTIAGENT_CAMPAIGN_MASTER_CN.md` | `b1881d62099e64ef49bd9a2db7eb17ef48e2117a2d5142f40b389539da679e93` | MATCH |
| 18 | `E/ROUND010_DEPTH_EPOCH_2_MASTER_CN.md` | `9c2a5b6ba2ded32a4c37ec9ee4b728019339c32306d28f980019164909e72c52` | MATCH |
| 19 | `E/ROUND012_ASSIMILATED_TERMINAL_MASTER_CN.md` | `00ccbe04d40ca0ce3f772fd4e3f01e5f9cf98b0e3498cbf249f3aff9c52a355a` | MATCH |
| 20 | `E/ROUND013_MINIMAL_MULTIPLICITY_MASTER_CN.md` | `17b3c1af34c7241fb18dc9499ef45dd3c4eaa2d8e0c23bf548ced991cb9639a8` | MATCH |
| 21 | `E/ROUND015_ASSIMILATED_OS2_MASTER_CN.md` | `9493fcdc6e974bd5d6ae0bf851479129d337b5c390b47481c39413e07f8eca7c` | MATCH |
| 22 | `E/ROUND017_ASSIMILATED_A1_MASTER_CN.md` | `e16674d2b7991b2750ed86b9545006fc7b0cb0d2cb99dc1ab22eaf7279d91451` | MATCH |
| 23 | `E/ROUND018_ASSIMILATED_PAIR_CORE_AUDITED_CN.md` | `ae0529ef2eae2e44b145dbc13e391e82b6582b212a43fc5643f5931bc599f978` | MATCH |
| 24 | `E/ROUND019_ASSIMILATED_PAIR019_FINAL_CN.md` | `0a0c586a2b4c27e81a4a1bb5ab243da252f5e34035636215f2a8ead9205af29c` | MATCH |
| 25 | `E/ROUND019_FINITE_RADIUS_PA0_MASTER_CN.md` | `980e58264a2cdb31e5eec2db3871c2c31fe8afe1ea97f7bbb5e4ca881e5fe61b` | MATCH |
| 26 | `E/ROUND024_PHYSICAL_PHASE_CROSSING_W3_TRANSFER_MASTER.md` | `826c3853d585af9c5bd19b898fbfab21f589004a07787b4f820c073c9db57769` | MATCH |
| 27 | `E/ROUND025_CANONICAL_CROSS_RESIDUE_HERGLOTZ_N2_MASTER.md` | `b758e0b7cc38da5b65f048f0be3640aa81c1063411356bf69245e9ff48c91776` | MATCH |
| 28 | `E/ROUND026_REAL_SINGLE_LAYER_RADIATION_GRAMIAN_MASTER.md` | `b1726c2a40a9abc99c5a880274c9333ef0cea8df049c81b46b6cb300a4c6aee3` | MATCH |
| 29 | `E/ROUND026_STATE.json` | `77bf16135c682674aad779374338bc800f5f3cc184b815a999cffd726bc0ec55` | MATCH |
| 30 | `E/ROUND027_CROSS_WALL_POISSON_SCHUR_ATOMIC_SEPARATOR_MASTER.md` | `932fcd6109b94957535831fb9e1b33ae325ad03b0b9a139a3fc114a92b835f97` | MATCH |
| 31 | `E/ROUND027_STATE.json` | `d4ddfc5bcf12576989ede560c1f9fa82937b8025fe36557a353e01cb77c222aa` | MATCH |
| 32 | `E/one-plane-wave-half-wavelength-slab(1).pdf` | `2a6d63da6f328b68227a3507a2f17cfcaaca5ae090ffd98fbfd7e358295bc7e8` | MATCH |
| 33 | `evidence/R000/library_materialized/R000_EVIDENCE_IMPORT_PACKET/EVIDENCE_ALIAS_MAP.csv` | `c02e8a5044ffee084311ca928ef2d049d6acf78494cce48f23251d7320b240ff` | MATCH |
| 34 | `evidence/R000/library_materialized/R000_EVIDENCE_IMPORT_PACKET/SOURCE_PROVENANCE.csv` | `64377981327d6b9d727ef077238443987e5de8573cb5323ffd682d4143855519` | MATCH |
| 35 | `evidence/R000/library_materialized/R000_EVIDENCE_IMPORT_PACKET/MISSING_EVIDENCE.md` | `03f68b39ed65ca52865941159f11b99c291b3ba0e768c81a56ae4ddd998f7703` | MATCH |
| 36 | `evidence/R000/library_materialized/R000_EVIDENCE_IMPORT_PACKET/IMPORT_INSTRUCTIONS.md` | `ddd1b225802e263b16ddc15d86d4cc571cf64d277c1ad832040d6a9cd533b730` | MATCH |
| 37 | `evidence/R000/library_materialized/R000_EVIDENCE_IMPORT_PACKET/EVIDENCE_IMPORT_REPORT.md` | `6fa9aa0a68abd97f1c19ca36b474e4bf7f7b68f329f9ab1990ea72a8ff3b566f` | MATCH |
| 38 | `PACKET_METADATA.json` | `f74610357b0c0eac1319c1b30cb149c78f505cb8763386597338dbfdade42628` | MATCH |

包本身完整，故不是 `INPUT_INVALID`。但 `inbox/R000_TAKEOVER_RAW.md.sha256` 只声明目标 hash `7818c3b3ef301ecc52401d8a0f801c5ead1468ef7fe8e1b5332ce88d22887bc7`；目标 `inbox/R000_TAKEOVER_RAW.md` 不在包内，无法核验原始接管文本。清单正确地证明“指针文件存在”，不能证明“指针所指字节存在”。

## AUTHORITATIVE_TERMINAL_TARGET

唯一终端权威是 `control/PROJECT_CHARTER.md`。先固定一个 $k>0$ 与一个 $d\in\mathbb S^2$。令

\[
\mathfrak A=\left\{D\subset\mathbb R^3:
D\text{ 为有界开集},\ \partial D\in C^\infty,\
G_D:=\mathbb R^3\setminus\overline D\text{ 连通}\right\}.
\]

对每个 $D\in\mathfrak A$，入射严格为同一系数一平面波

\[
u^i(x)=e^{ikx\cdot d},
\]

令 $u_D=u^i+u_D^s$。它是唯一 radiating direct solution，其中

\[
(\Delta+k^2)u_D^s=0\quad\text{in }G_D,
\qquad
u_D=0\quad\text{on }\partial D,
\]

$u_D^s$ 在整个 $G_D$ 上满足 Sommerfeld radiation condition。数据是在同一固定 $k,d$ 下对每个 $\widehat x\in\mathbb S^2$ 给出的完整复远场 $u_D^\infty(\widehat x;d,k)$。必须精确解决二者之一：

\[
\forall D_1,D_2\in\mathfrak A,\quad
\bigl[u_{D_1}^{\infty}(\widehat x;d,k)=u_{D_2}^{\infty}(\widehat x;d,k)
\ \forall\widehat x\bigr]\Longrightarrow D_1=D_2,
\]

或对已经固定的同一 $k,d$ 构造 $D_1\ne D_2\in\mathfrak A$，使用同一系数一入射并具有完全相同的复远场列。

没有障碍物自身连通、边界连通、解析、凸、星形、嵌套、对称、小尺度或有限参数假设。候选 charter 把“先固定 $k,d$”改写成外层 `forall k,d`，又把反例分支改为 `exists k,d`，并加入路线性记号和自设 authority order；这些都不能覆盖 control 字节。

## CANONICAL_ROUND_DECISION

```text
LATEST_SUPPLIED_EVIDENCE_ROUND = ROUND027
CANONICAL_ROUND = NOT_ESTABLISHED_BY_SUPPLIED_BYTES
```

`ROUND027_CROSS_WALL_POISSON_SCHUR_ATOMIC_SEPARATOR_MASTER.md` 与 `ROUND027_STATE.json` 是包内编号最高、且字节实际存在的轮次工件。它们可作为最新供应证据接受审计；但任务把候选状态明定为不可信，包内没有权威 `control/CANONICAL_STATE.md`、`control/CLAIM_LEDGER.csv` 或 `control/workflow.json`。`IMPORT_INSTRUCTIONS.md:19` 还明确禁止把这些 evidence inputs 复制进 `control/`。因此候选所写 `CANONICAL_ROUND = ROUND027` 没有权威提升链。

## CLAIM_LEDGER_AUDIT

CSV 实际含 72 个八列语义行，加末尾一个单字段 Markdown 围栏伪行，合计任务要求审计的 73 行。以下每行只给一个允许状态。`PROMOTABLE_*` 评价该行的 `exact_statement` 与精确假设能否作为独立/条件性命题登记，不表示终端链已闭合；依赖栏的多余边、漏边或类别错误仍必须按 `DEPENDENCY_EDGE_AUDIT` 修复后，整个 ledger 文件才可提升。证据门统一如下：供应字节内逐式给出的 Green/Fubini/球面积分/有限维代数可直接复算；只调用但未供应 primary-source 原文字节或完整证明的 Rellich、UCP、边界 Cauchy uniqueness、外 Dirichlet well-posedness/regularity、Runge、pseudodifferential/Fredholm calculus、optical theorem 等非平凡定理，均 fail-closed。

| # | claim_id | 唯一状态 | 核验结论；非促进项的第一失败点 |
|---:|---|---|---|
| 1 | T-001 | `PROMOTABLE_AFTER_SCOPE_NARROWING` | 目标定义可保留，但须恢复 control 的“先固定 $k,d$，再对障碍物 pair 全称”；它不是证明依赖。候选的外层全称不是权威字面作用域。 |
| 2 | T-002 | `PROMOTABLE_AFTER_SCOPE_NARROWING` | 须改为对已经固定的同一 $k,d$ 构造 pair；不能重新选择 `exists k,d`，也不能作为已证明 claim。 |
| 3 | G-001 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一证据缺口。`ROUND009:632–637` 仅一句调用 Rellich 与 UCP。`ROUND025:1671–1687` 虽给 Rellich 的书目、摘要式 exact statement/hypotheses/use，但 primary-source 原文字节未供应，UCP 的闭合证据也未供应；嵌入文献摘要不能替代主源。 |
| 4 | G-002 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 G-001。零延拓/非零性内部推导在 `ROUND009:655–686`，但不能越过 G-001。 |
| 5 | G-003 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 G-002；条件内实线性独立计算见 `ROUND009:688–697`。 |
| 6 | G-004 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 G-003；条件内重数计算见 `ROUND009:697–705`。 |
| 7 | G-005 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 G-001；另 `ROUND012:522–527` 只宣称 active-product/conormal `iff`，`:568–589` 只有嵌入自审及未供应审计 hash，没有 capacity/face/reverse-gluing 的完整字节。 |
| 8 | G-006 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 物理应用先继承 G-001；局部无限阶分支在 `ROUND010:197–199` 又调用未供应的 Lipschitz-SUCP。即使补证，也只能限于 `:55–77` 的严格 one-sided visible scope。 |
| 9 | G-007 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 G-004；工作 PDF 第 4 页把“另一墙且邻接 $G_\infty$”升级成“every boundary stratum 上为零”，而 `ROUND009:595–647` 与 `ROUND010:451–460` 只给无界共同分支，证明存在承重拓扑跳跃。 |
| 10 | N-001 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 G-001；`ROUND012:134–142` 把 criterion 当已知接口，`ROUND009:876–903` 只有 gluing 提纲并调用未供应的直接问题唯一性。 |
| 11 | N-002 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 N-001；条件内计数推导见 `ROUND012:146–319`。 |
| 12 | N-003 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 N-001；且该边本身不足，还需 N-002 或 G-003/独立性引理才能得到 $m\ge2$。 |
| 13 | N-004 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 N-002；四态条件论证见 `ROUND012:321–352`。 |
| 14 | N-005 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 N-003；严格体积门还调用未供应的 Hong–Krahn–Szegő 定理及等号分类，见 `ROUND012:354–385`。 |
| 15 | N2-001 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 N-001；连通性证明又调用未供应 UCP，见 `ROUND013:193–222`。 |
| 16 | N2-002 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 N2-001；条件内实基底论证见 `ROUND013:224–230`。 |
| 17 | N2-003 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 N2-001；条件内复化论证见 `ROUND013:233–249`。 |
| 18 | N2-004 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 N2-003；条件内 $Z=\{d\}$ 见 `ROUND013:251–290`。 |
| 19 | N2-005 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 N2-001；双迹单射在 `ROUND013:773–791` 仍调用未供应的边界 Cauchy-UCP。 |
| 20 | N2-006 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 N2-003/N2-005。条件正规形本身见 `ROUND013:1320–1361` 与 `ROUND025:750–767`，但前置链未闭。 |
| 21 | N2-007 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 N2-006，且依赖写错：实际特定对称排除使用 N2-004 的 $Z=\{d\}$。`ROUND013:502–550` 只覆盖明确群作用/特定 doublet，候选总括过宽。 |
| 22 | OPEN-18.2 | `CHECKPOINT_ONLY` | `ROUND013:1129–1144` 与 `ROUND027_STATE.json` 明定未决。`N2-001 -> OPEN` 先假设 collision-N2 再检测 collision，循环；它至多是 strict-nested symmetry-neutral PRE-N2 路线门。 |
| 23 | F25-001 | `PROMOTABLE_AS_STATED` | Green 恒等式完整给出两墙 Herglotz feature 相等，见 `ROUND025:232–252`；删除多余 N-001 依赖。 |
| 24 | F25-002 | `PROMOTABLE_AS_STATED` | 球面积分、Fubini 与精确 $4\pi$ 常数见 `ROUND025:272–300`。 |
| 25 | F25-003 | `PROMOTABLE_AFTER_SCOPE_NARROWING` | 第一作用域失败：自包含零延拓论证只覆盖 $X=M_-\sqcup M_+$ 这一单一输出 base 上、无跨墙映射/共同辅助 base/foliation/relation 的 germ-local finite-jet 双线性或半线性密度，见 `ROUND025:345–400`；不能排除 $M_-\times M_+$ 上的非零双点核，也不借未物化的 Peetre–Slovák 推广越出 finite-order scope。 |
| 26 | F25-004 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一证据失败在 rank 等式：`ROUND025:586` 直接调用 boundary Cauchy uniqueness；其 primary-source 原文字节/完整证明未供应。Laurent relation 还调用未物化的谱/DtN 理论。 |
| 27 | F25-005 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 F25-004；cross smoothing/零主符号还调用未物化的 elliptic/ΨDO regularity，见 `ROUND025:593–607`。 |
| 28 | F25-006 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一证据失败是 `ROUND025:693–701` 的 Rellich、boundary Cauchy uniqueness 与 UCP；主源/完整证明未供应。即使补证，仍须加“壳层连通或每个分量接触 $\Gamma_+$”。 |
| 29 | F25-007 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 N2-001；物理 feature 非零又需未供应的 Rellich 型唯一性。二维 rank 的条件代数不足以闭合证据链。 |
| 30 | F25-008 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 F25-007/N2-003；两列 rank-one 代数是条件推导，但 collision-N2 basis/非零 feature 前置链未闭。 |
| 31 | F25-009 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 F25-007；Gram determinant 代数本身可复算，但不能越过未闭的 rank/basis 前件。 |
| 32 | R26-001 | `PROMOTABLE_AS_STATED` | 外 Green 表示与冻结 FF1 常数直接给 $\mathcal A_\Gamma q=-4\pi A$，见 `ROUND026:138–157`；T-001 不是证明依赖。 |
| 33 | R26-002 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 边界式 $Vq=p_d$ 与外部表示可直接读出，但候选完整命题的内部 identity 在 `ROUND026:168–171` 调用未供应的 boundary Cauchy uniqueness；故整行不能按原文提升。 |
| 34 | R26-003 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一证据失败是 `ROUND026:247–262` 的 Rellich/外域唯一性；第二证明又用 Cauchy uniqueness/Fredholm。另须补物理外域连通、coefficient-one、FF1、$C$ 与 real $\beta$ 作用域。 |
| 35 | R26-004 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ROUND026:490–547` 直接调用 ΨDO 主符号、强椭圆性与 Fredholm 结论；只供应文献摘要/链接，没有 primary-source 原文字节或完整推导。 |
| 36 | R26-005 | `PROMOTABLE_AS_STATED` | 实密度 radiation identity、两列 Gramian 及 $\det=k^2\Delta_A/4$ 见 `ROUND026:350–433`。 |
| 37 | R26-006 | `PROMOTABLE_AS_STATED` | 原 `hypotheses` 已用“ROUND026 collision-N2 rank-one notation”语义导入严格条件；由定义重算 $\partial_{\nu_j}\Phi_R=2b_j$，见 `ROUND026:630–665`。只能登记为 conditional；下文展开 hypotheses 只是解除引用歧义，不是增加作用域。 |
| 38 | R27-001 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一证据失败是外 Dirichlet well-posedness 与局部 elliptic regularity；`ROUND027:245–274` 只调用这些非平凡结果，primary-source 原文字节/完整证明未供应。 |
| 39 | R27-002 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 R27-001；两个 proof 仍用外 Dirichlet uniqueness。quotient-on-range 修复正确，但不能补证 Poisson theorem。 |
| 40 | R27-003 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ROUND027:276–289` 由 exterior uniqueness 推零；该非平凡 theorem 的 admissible evidence 未供应。 |
| 41 | R27-004 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ROUND027:389–436` 调用单层 ΨDO 主符号、椭圆 Fredholm calculus、Laplace index 与 homotopy invariance；只供应作者摘要/链接。 |
| 42 | R27-005 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 R27-004/R27-002；反向/注入还调用 exterior/boundary Cauchy uniqueness。即使补证，须加“每个 $\Omega$ 分量接触 $\Gamma_+$”。 |
| 43 | R27-006 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 R27-002 与 R26-002；物理 residual 代数不能越过 Poisson 与物理单层 identity 的证据缺口。 |
| 44 | R27-007 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 R27-006；far-field 分解计算是下游条件式。 |
| 45 | R27-008 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 R27-005；若无 trace-kernel isomorphism，PRE-N2 的 $\dim E=2$ 不能证明 $\ker\mathcal S_\Omega$ 为二维并支撑所称 Gram 公式。 |
| 46 | R27-009 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 R27-005/R27-006/R27-008；反向 collision 还调用未供应的 Rellich/外域唯一性。形式次序非循环，但证据链未闭。 |
| 47 | R27-010 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 R27-005；typing 修正式正确，但 inverse trace 的存在尚无 admissible evidence。 |
| 48 | R27-011 | `CHECKPOINT_ONLY` | 第一证据失败：`ROUND027:846–853` 只说明二维域上的 rank 上界/未排除性；包内没有 rank-zero PRE-N2 pair 的构造或存在证明。 |
| 49 | R27-012 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 R27-005；严格正值在 `ROUND027:991–1000` 又调用未供应的 optical theorem 与 Rellich。sector annihilation 只是一段下游代数，不能提升整行。 |
| 50 | R27-013 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一证据失败：`ROUND027:1035–1043` 未完整推导球壳全谱的简单性/排除所有 $\ell\ge1$ 模态，`:1061–1082` 未推导物理 Neumann trace 的 Legendre/Hankel 散射级数；内嵌 `PASS` 不是独立证据。另须把 PRE-N2/$\delta_{CO1}$ 收窄成 $m=1$、$\delta_0$ benchmark 并删 R27-008 依赖，但 scope 修复不能补证。 |
| 51 | R27-014 | `UNSUPPORTED_BY_SUPPLIED_BYTES` | 第一失败依赖 R27-013；独立地，`ROUND027:1107–1133` 只给投影估计，承重的 norm-resolvent、谱簇 Neumann trace 与外 Dirichlet shape continuity 在 `:1134` 仅一句无来源断言，不能推出 `:1137–1149`。 |
| 52 | R27-015 | `PROMOTABLE_AS_STATED` | (V_{++}q_{physical}=p_+) 与 coset 代数见 `ROUND027:219–223,857–876`；R27-005 依赖多余，应换成物理单层恒等式。 |
| 53 | OS-017 | `INPUT_MISSING` | 第一证据要求缺失：`ROUND017:38–50,172–223` 只报告两实现/raw；实际源码、raw 与叶盒均不在穷举 metadata。 |
| 54 | OS-018 | `INPUT_MISSING` | `ROUND018:37–38,151–230,304–309` 明示承重 certificate-core、leaf raw/source；这些字节未供应。 |
| 55 | OS-019 | `INPUT_MISSING` | `ROUND019_FINITE:81–112` 只列 256-fibre Arb 证书结果及 source/raw hash；实际执行字节未供应。 |
| 56 | OS-PAIR019 | `CHECKPOINT_ONLY` | `ROUND019_ASSIMILATED:3–26` 明定不提升；`:96–106` 记录 `PAIR019_FINAL_MASTER.md` 与 41/46 replay payload 缺失；`MISSING_EVIDENCE.md` 禁止替代。 |
| 57 | X-001 | `REVOKED_OR_FALSE` | 第一失败假设：入射是 Herglotz $g_s$，不是 coefficient-one atom $\delta_d$；见 `ROUND005:352–376`。 |
| 58 | X-002 | `REVOKED_OR_FALSE` | `PAIR016:4782–4848` 的 jump 计算给内部迹 $-\varphi\ne0$，不是目标穿孔 continuation 的零迹；正则/奇性也不符。 |
| 59 | X-003 | `REVOKED_OR_FALSE` | `ROUND015:282–328` 给任意有限 real jet 与 $J=0$ 的局部反模型；`PAIR015:1346–1363` 显示真实 cap 需实解析线性因子。 |
| 60 | X-004 | `REVOKED_OR_FALSE` | `ROUND025:1172–1205` 给精确二维 scattering-algebra 反模型，同时 $c=0$、$\Delta_A>0$。 |
| 61 | X-005 | `REVOKED_OR_FALSE` | `ROUND024:106–201,386–408` 显示 W3 坏方向缺 actual tangent/acceleration 条件且不在真实切核；不能推一般非存在。 |
| 62 | X-006 | `REVOKED_OR_FALSE` | `ROUND026:642–665` 直接算得正确式 $\partial_{\nu_j}\Phi_R=2b_j$；旧式少因子 2。 |
| 63 | X-007 | `REVOKED_OR_FALSE` | 第一失败依赖：R26-003 仅给对角 real-range；`ROUND026:693–730` 明示不推出 off-diagonal cross-wall trace。 |
| 64 | X-008 | `REVOKED_OR_FALSE` | `ROUND027:278–308`：共振时 (V_{--}) 有核；quotient 只在 `Ran V_(--)` 上，无条件 inverse 不存在。 |
| 65 | X-009 | `REVOKED_OR_FALSE` | `ROUND027:627–673`：原 Sobolev 对偶两槽反置，字面未定型；须用修正式 (6.7)。 |
| 66 | X-010 | `REVOKED_OR_FALSE` | `ROUND027:438–446`：稳定的是 Fredholm 结构/index，不是固定 (k) 的 kernel dimension。 |
| 67 | X-011 | `REVOKED_OR_FALSE` | `ROUND027:679–695`：collision-N2 已给 membership/零距离；再用零距离检测碰撞是循环。 |
| 68 | X-012 | `REVOKED_OR_FALSE` | `ROUND027:804–820`：$J\circ T_+$ 域/值域不匹配；正确为 $J\circ(T_+\rvert_E)^{-1}$。 |
| 69 | X-013 | `REVOKED_OR_FALSE` | 第一缺失假设是 collision membership；PRE-N2 单独只给 rank 上界，不能断言必为 1 或 2，见 `ROUND027:846–853`。 |
| 70 | X-014 | `REVOKED_OR_FALSE` | `ROUND027:914–944`：radiation Gramian 控制 kernel 内分量，atomic distance 测正交分量；正 Gramian 不推出正距离，且反用会循环。 |
| 71 | X-015 | `REVOKED_OR_FALSE` | `ROUND027:857–876` 只得 $q_{physical}\in K+\ker V_{++}$；共振时不能把任意 density 等同物理迹。 |
| 72 | X-016 | `REVOKED_OR_FALSE` | `ROUND027:1187–1238` 明示 $t_*$ 模型 datum $f\propto Y_{10}\ne p_d$；不是 coefficient-one 反例。 |
| 73 | `U+0060 × 4` | `DUPLICATE_OR_SCHEMA_ONLY` | `CLAIM_LEDGER.csv:147` 是由四个反引号组成的残留 Markdown closing fence，被解析为只有 `claim_id` 的伪行；其余七列缺失，修复时只可删除，不得发明替代 claim。 |

状态计数：`PROMOTABLE_AS_STATED` 6；`PROMOTABLE_AFTER_SCOPE_NARROWING` 3；`CHECKPOINT_ONLY` 3；`UNSUPPORTED_BY_SUPPLIED_BYTES` 41；`INPUT_MISSING` 3；`REVOKED_OR_FALSE` 16；`DUPLICATE_OR_SCHEMA_ONLY` 1；`HISTORICAL_ONLY` 0。合计 73。

## DEPENDENCY_EDGE_AUDIT

### 承重链重构

候选混合了“终端全几何链”“strict-nested $m=2$ 选择分支”和“该分支内部的非循环 detector”。实际最小结构应分层书写：

1. exact equal full far fields → common unbounded-exterior field；这是 G-001，当前首先因 Rellich/UCP 证据未供应而断。
2. 若暂以 G-001 为条件，则零延拓、非零性和实/虚独立性给 discrepancy eigendomain 与 multiplicity at least two；这是 G-002–G-004 的下游条件推导，不修复 G-001 就不能形成 promoted chain。
3. general discrepancy geometry 并不推出 strict nesting，也不推出恰好 $m=2$。`ROUND012:635–637,1037–1038,1148–1149` 明说 strict-nested 排除后仍有 nonnested fork；`ROUND013:1155–1157` 明说终端反例不要求 $m=2$。
4. 对另行固定的 strict-nested PRE-N2 pair，ROUND027 给出了 Poisson descent、Schur kernel、物理 residual 与 atomic distance 的候选推导；其形式次序 `PRE-N2 -> membership -> collision` 非循环，但 R27-001–R27-010 的 nontrivial PDE/ΨDO authority 未物化，故本轮仍是 unsupported conditional reconstruction，而不是 promoted compiler。
5. 只有在 membership/碰撞及其证据链已经成立后，才能调用 ROUND013 的 collision-N2 basis、ROUND025 的 rank-one/rank-two feature fork 与 ROUND026 的 rank-one real-range/factor-two 公式。反向使用就是 X-011/X-013/X-014 所揭示的循环。

### CSV 依赖边

下表中的“逻辑有效”只表示在相应 theorem 已有 admissible evidence 时蕴含方向正确；它不覆盖本报告表中对 primary-source/完整证明缺失作出的 `UNSUPPORTED_BY_SUPPLIED_BYTES` 裁决。

| 候选边 | 裁决与精确修复 |
|---|---|
| `PROJECT_CHARTER -> T-001/T-002` | 只作目标定义；恢复固定 $k,d$，禁止作为 theorem proof node。 |
| `T-001 -> G-001` | 类别错误；G-001 改为 `dependencies=NONE`，把 fixed same-$k,d$ coefficient-one exact far-field equality 完整保留在其 `hypotheses`。即使修边，Rellich/UCP 字节仍缺。 |
| `G-001 -> G-002 -> G-003 -> G-004` | 条件逻辑次序可读，但 promoted 链在第一边 fail-closed。 |
| `G-001;G-002 -> G-005` | 不足；ROUND012 没有供应完整 active-face/capacity/reverse-gluing 证明与独立审计字节。 |
| `G-001 -> G-006` | 上游失败；还须 exact one-sided hypotheses 与 Lipschitz-SUCP authority。 |
| `G-004 -> G-007` | 不足；工作手稿存在 boundary-stratum 跳跃，且 G-004 未闭。 |
| `G-001 -> N-001 -> N-002` | 上游未闭；N-001 自身只以接口/提纲出现。 |
| `N-001 -> N-003` | 边不足；补 N-002 或 G-003/独立性引理。 |
| `N-002 -> N-004` | 仅作为已补齐前置后的 strict-nested 条件边有效。 |
| `N-003 -> N-005` | 还缺 HKS primary theorem/equality classification。 |
| `N-001;N-003 -> N2-001` | 上游失败；另需供应 UCP。 |
| `N2-001 -> N2-002`；`N2-001;N2-002 -> N2-003`；`N2-003 -> N2-004` | 条件内次序有效，但不构成无条件碰撞或终端链。 |
| `N2-001 -> N2-005` | 还缺边界 Cauchy-UCP 证据。 |
| `N2-003;N2-005 -> N2-006` | 条件正规形边有效，但两前件当前 unsupported。 |
| `N2-006 -> N2-007` | 错边；具体对称排除依赖 N2-004，并必须逐个列出群作用 scope。 |
| `N2-001 -> OPEN-18.2` | 循环/量词错误；保留原 PDE existence 问题时应 `dependencies=NONE`、直接以 ROUND013 作 checkpoint evidence root。只有另立的 PRE-N2 membership detector 才依赖 R27-009；不能先假 collision-N2。 |
| `N-001 -> F25-001` | 完全多余；F25-001 直接根于 Green identity。 |
| `F25-001 -> F25-002` | 有效。 |
| `N-001 -> F25-004` | 多余，应删；F25-004 直接根于 DtN Laurent/residue 候选推导，但其 Cauchy/谱论证据仍缺。 |
| `F25-004 -> F25-005` | 逻辑条件边有效；两行的 admissible evidence 均未闭。 |
| `F25-001 -> F25-006` | 加“壳层连通或每分量接触 $\Gamma_+$”后有效。 |
| `N2-001;F25-006 -> F25-007` | 依赖不精确；补 F25-001 或 R26-001 的非零物理 feature，且只在 collision-N2。 |
| `F25-007 -> F25-008` | 单独不足；补 N2-003 与 F25-001，以取得 $E=span\{U,\bar U\}$ 和两 feature 列。 |
| `F25-007 -> F25-009` | 单独不足；补 F25-008，或直接补 N2-003 与 F25-001。 |
| `T-001 -> R26-001` | 删除；目标定义不是 Green representation 的证明。 |
| `R26-001 -> R26-002` | 摘要蕴含不足；R26-002 以其独立 jump/Cauchy proof 作直接证据根。 |
| `R26-001;R26-002 -> R26-003` | 补 connected exterior、coefficient-one、FF1、$C$ 与 real $\beta$ 后有效。 |
| `R26-001;R26-004 -> R26-005` | 不能只靠两个摘要；直接绑定 `ROUND026:350–433` 的常数重算。 |
| `F25-008 -> R26-006` | 只在 collision-N2 rank-one 条件下有效。 |
| `R27-001 -> R27-002/R27-003` | 若补齐外 Dirichlet uniqueness 则逻辑有效；当前三行均 unsupported。R27-002 的 quotient 只在 `Ran V_(--)`。 |
| `R27-001;R27-002 -> R27-004` | R27-001 支持 smoothing；R27-002 对 Fredholm 结论非必要，宜删为直接 proof root。 |
| `R27-004 -> R27-005` | 单独不足；补 R27-002 与“每个壳层分量接触外墙”。 |
| `R27-002;R27-004 -> R27-006` | 单独不足；补 R26-002 的物理内部单层恒等式。 |
| `R27-006 -> R27-007` | 逻辑条件边有效，但 R27-006 未获证。 |
| `R27-005 -> R27-008` | PRE-N2 与拓扑收窄后逻辑有效；R27-005 未获证。 |
| `R27-005;R27-006;R27-008 -> R27-009` | 形式非循环，但三前件和反向唯一性证据未闭。 |
| `R27-005;F25-001 -> R27-010` | typing 逻辑有效；R27-005 未获证，且远场算子须写为 $\mathcal A_+$。 |
| `R27-010 -> R27-011` | 只支持 rank at most two/未排除 rank zero，不支持 rank-zero 实例存在；降 checkpoint。 |
| `R27-005 -> R27-012` | 不足；补 R26-001 的物理 normalization 与 ROUND025 的 optical-theorem 段，且只限 nontrivial (SO(2)_d) sectors。 |
| `R27-008 -> R27-013` | 作用域错误；球壳是一维 $m=1$ benchmark。删该边并改记 $\delta_0$；同时须供应球壳谱简单性与物理迹 modal expansion 的完整证据，故修边后仍 unsupported。 |
| `R27-013 -> R27-014` | 第一前件未获证；即使补齐，还缺 ROUND027:1134 所断言的三类 shape-continuity theorem/derivation。 |
| `R27-005 -> R27-015` | 多余；改根于物理单层恒等式和直接 coset algebra。 |
| `OS-017 -> OS-018 -> OS-019` | 源码、raw、leaf/certificate 字节缺失，三边均不能提升。 |
| `OS-018;OS-019 -> OS-PAIR019` | 只能形成 historical checkpoint；最终 master 与 41/46 replay payload 缺失。 |

### 图中额外错误边与非法升级

| 图边/升级 | 裁决 |
|---|---|
| `M2 -> strict-nested PRE-N2` | 不是一般蕴含，只能标“另行选择的 branch assumptions”；既不由 discrepancy multiplicity at least two 推出 strict nesting，也不推出恰好 $m=2$。 |
| `HIGH -> UNI` | 非法；deferred branch 不能推出 uniqueness。必须经过显式 `ALL_ADMISSIBLE_BRANCHES_EXCLUDED` AND 节点。 |
| `POS -> UNI` | 只排除一个已指定 pair/class；除非全量覆盖所有 admissible branches，否则不能到终局。 |
| `PRE -> SO2 -> POS` | 只覆盖 (SO(2)_d)-invariant geometry 且 eigenspace 全在 nontrivial sectors，不能覆盖 symmetry-neutral PRE-N2。 |
| `PRE -> SPH -> POS` | 错边；参考球壳 $m=1$，不是 PRE-N2；邻域结论本身又 unsupported。 |
| `M2 -> W -> POS` | 工作手稿只可能是 real-analytic connected-boundary 的 narrow-width scoped route，且本审计发现证明缺口；不能标一般 proved。 |
| `ZERO -> N2 -> rank1/rank2 -> CE` | rank fork 不是 counterexample 的必要依赖；若 ZERO 已是 exact physical collision，并且全部 admissibility 已核验，则可直接到 CE。rank 只是事后分类。 |
| `OSG -> CE` | 缺 exact coefficient-one datum、outgoing、全边界光滑/连通外域与完整 far-field equality gate。 |

禁止的升级已逐一定位：Herglotz → coefficient-one atom；外部 CFIE → 内部 continuation；finite jet/$J=0$ → real analytic cap；球形 off-shell W3 → 一般物理无根；对角 real-range → cross-wall trace；collision-N2 前置 detector；PRE-N2 → rank 1/2；kernel 内 Gramian positivity → 正交 atomic distance；density coset → physical trace；arbitrary datum → $p_d$。

## MISSING_EVIDENCE_CONSEQUENCES

| 缺失对象 | 可确认事实 | 必须保持的后果 |
|---|---|---|
| `inbox/R000_TAKEOVER_RAW.md` | 只有其 hash 指针；目标字节不在 38 文件内 | 无法核验 extraction source lines、候选内容是否忠实抽取，或当前 `workflow.json` 修复是否来自 raw；不得由 hash 值反造内容。 |
| `PAIR019_FINAL_MASTER.md` | `MISSING_EVIDENCE.md` 与 assimilation 均明确 `CONFIRMED_MISSING` | OS-PAIR019 只能 checkpoint；不得把 assimilation 当 final master，不得重命名替代。 |
| `PAIR019_REPLAY_MANIFEST.json` 及其 46 个列名 payload | 当前包既未供应 replay manifest，也未供应其 46 个 payload。assimilation `:83–106` 只历史性叙述当时有 manifest、5 个列名 payload 可得、其余 41 个缺失 | 本轮不能直接核验 manifest 内容、那 5 个历史 hash 或任何 payload；“41/46 missing”只能保留为 assimilation prose，不能提升为本轮 replay 结果，也不能复验 46/46、postfreeze lineage、目录计数或四个状态文件存在性。 |
| Rellich/UCP primary authority/complete derivation | ROUND009 证明位置只有一句调用；ROUND025:1671–1687 给 Rellich 的书目、摘要式 theorem/hypotheses/use，但 primary-source 原文字节和 UCP 闭合证据均未供应 | G-001 是当前首个 evidence-admissible 断点；G-002–G-007、N/N2 全局链 fail-closed。 |
| F25/R26/R27 的 nontrivial supporting theorems | 包内多处只有 primary citation/作者摘要或一句调用，未供应 boundary Cauchy/UCP、exterior Dirichlet well-posedness/regularity、Runge、ΨDO/Fredholm calculus、optical theorem 的原文或完整证明 | F25-004–F25-009、R26-002–R26-004、R27-001–R27-012 中本表判 unsupported 的行均不得因“标准工具”而静默补证；需逐项物化并重审。 |
| G-005 complete active-product proof/audit bytes | ROUND012 只有结果和嵌入审计/未供应 hash | 即使 G-001 后补，general active-domain `iff`/reverse-gluing 仍不能提升。 |
| Half-wavelength manuscript proof closure | PDF 是 working manuscript，且 boundary-stratum 步存在内部冲突；无独立 review | G-007 不得以 scoped theorem 提升；不是仅补审稿元数据即可修复，须先补该证明线。 |
| R27-014 continuity theorem/derivation | ROUND027:1134 一句断言 | 球壳正 margin 的 $C^{2,\alpha}$ neighborhood 不能提升；参考点还须明标 $m=1$。 |
| R27-013 spherical modal benchmark | ROUND027 给出谱不等式与 Legendre/Hankel 公式，但未供应完整球谐/径向谱简单性证明，也未推导 coefficient-one 物理 Neumann trace 的散射级数 | 即使把 PRE-N2 收窄为 $m=1$、把距离改记 $\delta_0$，该行仍 `UNSUPPORTED_BY_SUPPLIED_BYTES`；不得把 embedded `PASS` 当独立 authority。 |
| OS-017/018/019 source、raw、leaf/certificate | masters 只列结果/hash | 三行均 `INPUT_MISSING`；数值摘要、hash 名称与模型审计不能替代可执行/区间证书。 |
| ROUND027 standalone agent/audit files | 只有 master 内嵌审计叙述 | 不能把嵌入标签当独立证据；本报告只能对实际包含的推导重新审计，不能证明未供应文件存在。 |
| `ROUND025_STATE.json` | workflow inventory 声称 present，但 metadata/清单无此文件 | 从 inventory 删除并记 missing/never supplied；不得由 ROUND026 的引用反向证明存在。 |
| `HUMAN_CONTROL_PANEL.md`、`TAKEOVER_AUDIT.md` | extraction report 列出，包内候选目录和 metadata 均无 | 标 `NOT_SUPPLIED`；不能视为审计工件。 |

## STRONGEST_LEGAL_CANONICAL_STATE

当前最强合法顶层状态为：

```text
TERMINAL_STATUS = THEORY_CHECKPOINT_NOT_GOAL_COMPLETE
TERMINAL_UNIQUENESS = NOT_PROVED
TERMINAL_COUNTEREXAMPLE = NOT_CONSTRUCTED
LATEST_SUPPLIED_EVIDENCE_ROUND = ROUND027
CANONICAL_ROUND = NOT_ESTABLISHED_BY_SUPPLIED_BYTES
FIRST_EVIDENCE_BREAK = G-001 / RELLICH_COMMON_EXTERIOR_IMPLICATION
OPEN-18.2 = CONDITIONAL_ROUTE_LOCAL_OPEN_GATE
```

可独立登记、但绝不能补上终端链的 scoped/conditional 结果只有：

- `PROMOTABLE_AS_STATED`：F25-001、F25-002、R26-001、R26-005、R26-006、R27-015。
- 经精确收窄后才可登记：T-001、T-002、F25-003。
- 只作 checkpoint：OPEN-18.2、R27-011、OS-PAIR019。

R26-006 仍只是“若 collision-N2 rank-one 已成立”的条件代数，不提供 collision。ROUND027 的 PRE-N2 detector 次序形式上非循环，但 R27-001–R27-010 的 PDE/ΨDO 证据链未闭；因此它只能保留在 unsupported reconstruction 区，不能进入 strongest legal results，也不处理 higher multiplicity、non-strict 或 nonnested geometry。

## REVOKED_FAILED_SUPERSEDED_HEURISTIC

本区与 strongest legal state 严格隔离：

| ID | 保留方式 | 原因 |
|---|---|---|
| X-001 | FALSE route record | Herglotz incidence 不是 coefficient-one atom。 |
| X-002 | FALSE route record | exterior CFIE potential 的 interior trace jump 不等于 punctured-domain continuation。 |
| X-003 | FALSE route record | finite real jet 或 $J=0$ 不推出 real analytic cap。 |
| X-004 | FALSE algebra claim | unitarity/reciprocity/time reversal 不强迫 Gram equality。 |
| X-005 | FALSE transfer | spherical W3 obstruction 不推出一般物理 nonexistence。 |
| X-006 | SUPERSEDED formula | 正确条件式含因子 2。 |
| X-007 | REVOKED implication | inner diagonal range 不推出 outer cross-wall self-consistency。 |
| X-008 | REVOKED typing | resonance 时不得写无条件 (V_{--}^{-1})。 |
| X-009 | SUPERSEDED typing | 原 Sobolev quadratic form 槽位错误。 |
| X-010 | REVOKED stability | 固定 (k) kernel dimension 不随任意 wall perturbation 稳定。 |
| X-011 | REVOKED circular detector | collision-N2 不能在 membership detector 之前假设。 |
| X-012 | SUPERSEDED typing | $J\circ T_+$ ill-typed；须用 inverse trace。 |
| X-013 | REVOKED scope | PRE-N2 不保证 feature rank 为 1/2。 |
| X-014 | FALSE implication | kernel 内 Gramian positivity 不控制正交 atomic distance。 |
| X-015 | REVOKED identification | resonance 时只得 density coset，不得认作 physical trace。 |
| X-016 | FALSE physical claim | arbitrary (Y_{10}) datum 不是 coefficient-one (p_d)。 |

OS-017/018/019 不是被证明为假，而是所需验证字节缺失；OS-PAIR019 不是 superseded theorem，而是证据不完整的冻结 checkpoint。

## FIRST_EXACT_UNPROVED_ARROW

按本任务的 supplied-byte 证据门，第一条当前未支持的精确 implication 是：

\[
\boxed{
u_{D_1}^{\infty}(\widehat x;d,k)
=u_{D_2}^{\infty}(\widehat x;d,k)
\quad\forall\widehat x\in\mathbb S^2
\ \Longrightarrow\
u_{D_1}^{s}=u_{D_2}^{s}
\quad\text{in }G_\infty
}
\]

其中 $G_\infty=\operatorname{unb.comp}(G_{D_1}\cap G_{D_2})$。两边入射相同，故等价于总场在 $G_\infty$ 相等。该式不是被本审计判假；`ROUND009:632–637` 只调用 Rellich/UCP，`ROUND025:1671–1687` 只补了 Rellich 的书目和摘要式 statement/hypotheses/use，仍没有 primary-source 原文字节或 UCP 闭合证明，故它是当前最早 unsupported edge。

为避免混淆，`ROUND009:2451–2458` 的 `UA-GLOBAL-001` 是“若补齐此前证据链后的 downstream declared global research arrow”。`OPEN-18.2` 又更窄，只是 strict-nested symmetry-neutral PRE-N2 分支门，不能取代上述第一断点，也不能取代未处理的其他几何/重数分支。本节只展示上述一条 exact implication。

## ACTIVE_ROUTE

```text
ACTIVE_ROUTE = EVIDENCE_REPAIR_AND_REAUDIT
CONDITIONAL_MATHEMATICAL_ROUTE_AFTER_REPAIR =
  STRICT_NESTED_SYMMETRY_NEUTRAL_PRE_N2_ATOMIC_MEMBERSHIP
```

当前任务禁止推进新数学。候选的 PRE-N2 atomic-membership 路线只能保留为 evidence-repair 后的条件路线：固定 strict-nested pair、$\dim_\mathbb C E_k(\Omega)=2$、不预设 collision；先补齐并重审 R27-001–R27-010 所需的外问题、Cauchy/UCP 与 ΨDO/Fredholm 证据，再按 R27-005/006/008/009 的形式次序检验 membership。只有零 membership 及其证据成立以后才能启用 collision-N2 与 feature-rank compiler。该路线不覆盖 higher multiplicity、non-strict、nonnested 或 general active-product branches。

## FROZEN_FAILED_ROUTES

- Herglotz/standing-wave endpoint → true coefficient-one plane wave。
- exterior CFIE representation → punctured-ball interior continuation。
- finite axis jet 或 (J_{axis}=0) → real analytic cap/closed obstacle。
- spherical W3 off-shell obstruction → general physical nonexistence。
- inner diagonal real-range → outer cross-wall trace。
- collision-N2/rank fork → pre-collision membership detector。
- positive radiation Gramian → positive atomic distance。
- single-layer density coset → physical Neumann trace。
- arbitrary (t_*) boundary datum → coefficient-one datum。
- PA0/Stokes/PAIR019 路线仅保留为证据不完整的 auxiliary checkpoint，不得重启为主线。

## NEXT_ALLOWED_ACTION

```text
1. Supply and hash-bind the exact Rellich/UCP theorem statements, hypotheses,
   primary authority or complete admissible derivations used by G-001.
2. Supply and hash-bind the complete G-005 capacity/active-face/reverse-gluing
   proof and its independent audit bytes.
3. Supply and hash-bind the nontrivial boundary-Cauchy, exterior-Dirichlet,
   Runge, pseudodifferential/Fredholm and optical-theorem authorities or
   complete derivations used by the F25/R26/R27 rows marked unsupported,
   including R27-013 spherical spectral simplicity and the physical-trace
   Legendre/Hankel scattering expansion.
4. Supply the missing raw extraction bytes and any claimed numerical source,
   raw, leaf, replay and certificate artifacts without reconstruction.
5. Rerun the hostile audit before any new mathematics or canonical promotion.
```

缺失证据继续缺失时，唯一允许动作是保持 fail-closed；不得用摘要、文件名、后续状态或常识性“标准结论”反向补证。

## EXACT_EDITS_REQUIRED_IN_EACH_CANDIDATE_STATE_FILE

### `PROJECT_CHARTER.md`

执行唯一编辑：删除候选全部 925 行，以 `control/PROJECT_CHARTER.md` 的 399 行实际字节逐字替换；不保留候选增补段。替换后目标 hash 必须等于权威 hash `8620a7199ec5c8395bc38dc66311d8e4ff237ea02d2daf73dfe5b91bca9d2f16`。

### `CANONICAL_STATE.md`

删除候选全文件并以以下字面内容替换；这同时消除原文件的自授权、过时 promoted 标签和 route/global 混合：

````markdown
# Canonical State

```text
CANDIDATE_VERSION = TAKEOVER-001-R000-AUDITED
TERMINAL_STATUS = THEORY_CHECKPOINT_NOT_GOAL_COMPLETE
TERMINAL_UNIQUENESS = NOT_PROVED
TERMINAL_COUNTEREXAMPLE = NOT_CONSTRUCTED
LATEST_SUPPLIED_EVIDENCE_ROUND = ROUND027
CANONICAL_ROUND = NOT_ESTABLISHED_BY_SUPPLIED_BYTES
FIRST_EXACT_UNPROVED_ARROW_ID = G-001
OPEN-18.2 = CONDITIONAL_ROUTE_LOCAL_OPEN_GATE
ACTIVE_ROUTE = EVIDENCE_REPAIR_AND_REAUDIT
```

## Authority

The terminal target is exactly `control/PROJECT_CHARTER.md`. The claim audit is
`R000_TAKEOVER_HOSTILE_AUDIT_REPORT.md`. This file remains candidate-only.

## Strongest legally registrable scoped statements

- PROMOTABLE_AS_STATED: F25-001, F25-002, R26-001, R26-005, R26-006, R27-015.
- PROMOTABLE_AFTER_SCOPE_NARROWING: T-001, T-002, F25-003.
- CHECKPOINT_ONLY: OPEN-18.2, R27-011, OS-PAIR019.

## Unsupported by supplied bytes

- G-001--G-007; N-001--N-005; N2-001--N2-007.
- F25-004--F25-009; R26-002--R26-004.
- R27-001--R27-010; R27-012--R27-014.

## Input missing

- OS-017, OS-018, OS-019.
- `inbox/R000_TAKEOVER_RAW.md`, `PAIR019_FINAL_MASTER.md`,
  `PAIR019_REPLAY_MANIFEST.json` and all of its payload bytes.

## First exact unsupported implication

For the fixed authority values `k,d` and admissible `D1,D2`:

`equal complete complex far fields for every observation direction`

`=> equal scattered fields in the common unbounded exterior component`.

The missing admissible evidence is the Rellich/UCP authority or a complete
derivation. ROUND009's `UA-GLOBAL-001` is downstream. OPEN-18.2 is only a
strict-nested symmetry-neutral PRE-N2 route-local gate.

## Conditional route after evidence repair

PRE-N2 may precede membership testing; collision-N2 and the rank fork may be
used only after exact coefficient-one membership is proved. This route does
not cover higher multiplicity, non-strict or nonnested branches.

## Revoked, false and superseded

X-001--X-016 remain separate from the strongest legal state.

## Next allowed action

Supply and hash-bind the missing Rellich/UCP, boundary-Cauchy,
exterior-Dirichlet, Runge, pseudodifferential/Fredholm and optical-theorem
authorities or complete derivations; supply the missing raw/certificate/replay
bytes; then rerun the hostile audit before new mathematics or promotion.
````

### `CLAIM_LEDGER.csv`

包内没有权威 ledger schema；候选 extraction report 所称十列 schema 不得自封为 authority。对当前候选执行以下唯一的 candidate-only 修复：

1. 把 header 字面替换为：

   ```csv
   "claim_id","kind","exact_statement","hypotheses","dependencies","candidate_status","evidence_path","audit_status"
   ```

   原 `status` 字段只改名 `candidate_status` 并保留旧值；原 `audit_status` 全部用本报告 fresh enum 覆写。该八列修复不宣称 canonical schema。不要为 schema 结论新增伪 claim 行；把 `schema_authority_supplied: false` 只写入下述 replacement `workflow.json`。
2. 删除全部空白记录和物理行 147 的四反引号伪行；输出恰为一个 header 加 72 个语义记录，不补造 claim。
3. 按以下 ID 集合精确写入 `audit_status`：

   - `PROMOTABLE_AS_STATED`: F25-001, F25-002, R26-001, R26-005, R26-006, R27-015.
   - `PROMOTABLE_AFTER_SCOPE_NARROWING`: T-001, T-002, F25-003.
   - `CHECKPOINT_ONLY`: OPEN-18.2, R27-011, OS-PAIR019.
   - `UNSUPPORTED_BY_SUPPLIED_BYTES`: G-001--G-007, N-001--N-005, N2-001--N2-007, F25-004--F25-009, R26-002--R26-004, R27-001--R27-010, R27-012--R27-014.
   - `INPUT_MISSING`: OS-017, OS-018, OS-019.
   - `REVOKED_OR_FALSE`: X-001--X-016.
4. 执行以下逐字段字面替换：

   - T-001 `exact_statement` = `For the fixed k>0 and d in S^2, every admissible pair with equal complete complex far fields for the same coefficient-one plane wave must be equal.`
   - T-002 `exact_statement` = `For the same already fixed k>0 and d in S^2, a terminal refutation is one distinct admissible pair with identical complete complex far fields for the same coefficient-one plane wave.`
   - T-001 与 T-002 `evidence_path` = `control/PROJECT_CHARTER.md`。
   - F25-003 `exact_statement` = `Let X=M_- disjoint-union M_+. Every bidegree-(1,1), germ-local, finite-order bilinear or sesquilinear one-base density built from q_- and q_+ and natural under Diff(M_-) x Diff(M_+) vanishes identically when no map M_- to M_+, common base, foliation, or relation is supplied.`
   - F25-003 `hypotheses` = `Independent embedded manifolds M_- and M_+; independent reparametrizations; bidegree (1,1); germ-local finite jets; no supplied cross-boundary map, common base, foliation, or relation.`
   - R26-006 `hypotheses` = `Strict-nested collision-N2 rank-one; CA=exp(i beta)A; Phi_R and b_j exactly as defined in ROUND026.`（这是把原来已导入的 ROUND026 notation 展开成自含字段，不增加新假设。）
   - R27-013 `exact_statement` = `For D_-^0=B_(pi/k), D_+^0=B_(2pi/k), Omega_0=D_+^0 minus closure(D_-^0), k^2=lambda_1(Omega_0) is simple, K_0=T_+E_k(Omega_0) is the constants, and delta_0^2:=dist_L2(q_(+,d),K_0)^2 >= 48 pi^3/(4 pi^2+1)>0.`
   - R27-013 `hypotheses` = `k>0; the stated concentric spherical shell; the coefficient-one outer physical Neumann trace q_(+,d); L2(Gamma_+); dim_C E_k(Omega_0)=1; NOT_PRE_N2.`
   - OPEN-18.2 `kind` = `CONDITIONAL_ROUTE_LOCAL_OPEN_GATE`；保留其 PDE existence `exact_statement`；`evidence_path` = `ROUND013_MINIMAL_MULTIPLICITY_MASTER_CN.md`。
5. 精确替换这些 `dependencies`：G-001=`NONE`; N-003=`N-001;N-002`; N2-007=`N2-004`; OPEN-18.2=`NONE`; F25-001=`NONE`; F25-004=`NONE`; F25-007=`N2-001;F25-001`; F25-008=`N2-003;F25-001;F25-007`; F25-009=`F25-008`; R26-001=`NONE`; R26-002=`NONE`; R26-005=`R26-001`; R26-006=`NONE`; R27-004=`R27-001`; R27-005=`R27-002;R27-004`; R27-006=`R26-002;R27-002;R27-004`; R27-012=`R26-001;R27-005`; R27-013=`NONE`; R27-015=`NONE`。其余 dependencies 保留，但仍受本报告的 evidence-status 限制。
6. 精确替换 `evidence_path`：OS-PAIR019=`ROUND019_ASSIMILATED_PAIR019_FINAL_CN.md`；X-001=`ROUND005_EXACT_STANDING_WAVE_SHEET_AND_ENDPOINT_MASTER_CN.md;ROUND026_REAL_SINGLE_LAYER_RADIATION_GRAMIAN_MASTER.md`；X-006 与 X-007=`ROUND026_REAL_SINGLE_LAYER_RADIATION_GRAMIAN_MASTER.md`；X-008、X-009、X-010、X-011、X-012、X-013、X-014、X-015、X-016=`ROUND027_CROSS_WALL_POISSON_SCHUR_ATOMIC_SEPARATOR_MASTER.md`。不得只指 state JSON。

### `workflow.json`

删除原 JSON 并以以下有效 JSON 全量替换：

```json
{
  "schema": "single-far-field-audited-candidate-workflow-v1",
  "candidate_version": "TAKEOVER-001-R000-AUDITED",
  "terminal_target_source": "control/PROJECT_CHARTER.md",
  "terminal_status": {
    "label": "THEORY_CHECKPOINT_NOT_GOAL_COMPLETE",
    "uniqueness_proved": false,
    "counterexample_constructed": false
  },
  "latest_supplied_evidence_round": "ROUND027",
  "canonical_round": null,
  "canonical_round_status": "NOT_ESTABLISHED_BY_SUPPLIED_BYTES",
  "active_route": "EVIDENCE_REPAIR_AND_REAUDIT",
  "first_exact_unproved_arrow": {
    "id": "G-001",
    "statement": "Equal complete complex far fields for the fixed same k,d and coefficient-one plane wave imply equal scattered fields in the common unbounded exterior component.",
    "status": "UNSUPPORTED_BY_SUPPLIED_BYTES",
    "first_missing_evidence": "Rellich primary-source bytes or a complete derivation, plus UCP closure evidence."
  },
  "downstream_declared_global_research_arrow": "UA-GLOBAL-001",
  "conditional_route_open": {
    "id": "OPEN-18.2",
    "status": "CHECKPOINT_ONLY",
    "role": "CONDITIONAL_ROUTE_LOCAL_OPEN_GATE",
    "scope": "strict-nested symmetry-neutral PRE-N2 only"
  },
  "conditional_mathematical_route_after_repair": "STRICT_NESTED_SYMMETRY_NEUTRAL_PRE_N2_ATOMIC_MEMBERSHIP",
  "audited_source_claim_counts": {
    "PROMOTABLE_AS_STATED": 6,
    "PROMOTABLE_AFTER_SCOPE_NARROWING": 3,
    "CHECKPOINT_ONLY": 3,
    "UNSUPPORTED_BY_SUPPLIED_BYTES": 41,
    "INPUT_MISSING": 3,
    "REVOKED_OR_FALSE": 16,
    "DUPLICATE_OR_SCHEMA_ONLY": 1,
    "HISTORICAL_ONLY": 0
  },
  "repaired_claim_ledger": {
    "semantic_claim_count": 72,
    "deleted_source_rows": ["U+0060 × 4"],
    "duplicate_or_schema_only_count": 0
  },
  "promotable_as_stated": ["F25-001", "F25-002", "R26-001", "R26-005", "R26-006", "R27-015"],
  "promotable_after_scope_narrowing": ["T-001", "T-002", "F25-003"],
  "checkpoint_only": ["OPEN-18.2", "R27-011", "OS-PAIR019"],
  "unsupported_by_supplied_bytes": [
    "G-001", "G-002", "G-003", "G-004", "G-005", "G-006", "G-007",
    "N-001", "N-002", "N-003", "N-004", "N-005",
    "N2-001", "N2-002", "N2-003", "N2-004", "N2-005", "N2-006", "N2-007",
    "F25-004", "F25-005", "F25-006", "F25-007", "F25-008", "F25-009",
    "R26-002", "R26-003", "R26-004",
    "R27-001", "R27-002", "R27-003", "R27-004", "R27-005",
    "R27-006", "R27-007", "R27-008", "R27-009", "R27-010", "R27-012", "R27-013", "R27-014"
  ],
  "input_missing": ["OS-017", "OS-018", "OS-019"],
  "revoked_or_false": [
    "X-001", "X-002", "X-003", "X-004", "X-005", "X-006", "X-007", "X-008",
    "X-009", "X-010", "X-011", "X-012", "X-013", "X-014", "X-015", "X-016"
  ],
  "schema_authority_supplied": false,
  "source_inventory_corrections": {
    "remove_claimed_present": ["ROUND025_STATE.json"],
    "replace_alias": {
      "ROUND019_ASSIMILATED_PAIR019_FINAL_CN(1)(1).md": "ROUND019_ASSIMILATED_PAIR019_FINAL_CN.md"
    },
    "not_supplied": [
      "inbox/R000_TAKEOVER_RAW.md", "PAIR019_FINAL_MASTER.md", "PAIR019_REPLAY_MANIFEST.json",
      "HUMAN_CONTROL_PANEL.md", "TAKEOVER_AUDIT.md"
    ],
    "pair019_41_of_46": "HISTORICAL_ASSIMILATION_PROSE_NOT_CURRENT_PACKET_REPLAY"
  },
  "next_allowed_actions": [
    "Supply and hash-bind every missing nontrivial theorem authority or complete derivation, including the R27-013 spherical spectrum and physical-trace modal expansion.",
    "Supply the missing raw, numerical, certificate and replay bytes without reconstruction.",
    "Rerun the hostile audit before new mathematics or canonical promotion."
  ]
}
```

### `workflow.json.pre_escape_fix`

执行唯一编辑：删除此文件。其非法转义字节已由包 hash 与本报告记录；不得把它保留在 candidate-active inventory。

### `DEPENDENCY_GRAPH.mmd`

删除原图并以以下 Mermaid 全量替换：

```mermaid
flowchart TD
    FF["Exact same full complex far field; fixed k,d; coefficient one"]
    REL["G-001: common exterior field — UNSUPPORTED"]
    DISC["G-002--G-004: discrepancy multiplicity — DOWNSTREAM UNSUPPORTED"]
    UA["UA-GLOBAL-001 — DOWNSTREAM GLOBAL RESEARCH GAP"]
    PRE["Strict-nested PRE-N2 — SEPARATE BRANCH ASSUMPTIONS"]
    DET["R27-001--R27-010 detector compiler — UNSUPPORTED BY BYTES"]
    ZERO["Exact coefficient-one membership/collision"]
    N2["Collision-N2 and rank fork — CONDITIONAL ONLY"]
    OTHER["Higher multiplicity / non-strict / nonnested — UNRESOLVED"]
    ADM["All original admissibility and physical-data gates"]
    ALL{"All admissible branches excluded?"}
    CE["Terminal counterexample"]
    UNI["Terminal uniqueness"]
    T["Terminal target"]

    FF --> REL
    REL -.-> DISC
    DISC -.-> UA
    DISC -. "branch selection, not implication" .-> PRE
    PRE -. "evidence repair required" .-> DET
    DET -. "zero membership" .-> ZERO
    ZERO --> ADM
    ADM --> CE
    ZERO --> N2
    DISC --> OTHER
    DET -. "scoped exclusions only" .-> ALL
    OTHER -. "must also close" .-> ALL
    ALL --> UNI
    CE --> T
    UNI --> T
```

### `EXTRACTION_REPORT.md`

删除原文件并以以下字面内容替换；该表故意不自列自身 hash：

````markdown
# R000 Takeover Extraction Report

## Safety

- Raw source bytes: `NOT_SUPPLIED`.
- Supplied raw hash pointer target: `7818c3b3ef301ecc52401d8a0f801c5ead1468ef7fe8e1b5332ce88d22887bc7`.
- Extraction-vs-raw consistency: `NOT_VERIFIABLE`.
- Promotion status: `CANDIDATE_ONLY`.

## Audited pre-repair candidate bytes other than this report

| Artifact | Pre-repair SHA-256 | Validation |
|---|---|---|
| `PROJECT_CHARTER.md` | `3baf2c1fa25b28e9cf69f4fd2abb1f7887a6dd99312e513039f0dbe1a12d95e3` | candidate only |
| `CANONICAL_STATE.md` | `cf6d82d8a67258bf4a99c2998e345079bed3f5b619d506f3b3d72392d035bb4d` | candidate only |
| `CLAIM_LEDGER.csv` | `1a3973f72e14428174181005c21ff681639f387ce6d2524ac25b72b12c5193d9` | 72 semantic rows plus one stray fence row |
| `workflow.json` | `25e9d156dd8a3d868ef5418f1251a5be5ed486ec05aaa9fa59a1921503d04dcd` | valid JSON |
| `workflow.json.pre_escape_fix` | `6ee4fe8128ad4076aae4ea4f18b6de559ab089be002bc37ef95b4baca21d2b72` | invalid JSON; historical only |
| `DEPENDENCY_GRAPH.mmd` | `3922f4171e316aa25753a76c4d7e7a0bd2696829bf3e38fd35b112da71830c9b` | candidate route graph |

The pre-repair seven-file external hash binding, including this report, is
`rounds/R000/input/CANDIDATE_AUDIT_HASHES.sha256`. After the prescribed repairs,
compute a new external manifest for the six remaining candidate files; do not
predict or copy old hashes into that post-repair manifest.

## Structural findings

- `CLAIM_LEDGER.csv`: valid eight-field candidate CSV for 72 semantic records;
  the 73rd parsed row is a four-backtick fence and must be deleted.
- Canonical ledger schema authority: `NOT_SUPPLIED`. The ten-field schema named
  by the prior candidate report is not authority.
- `workflow.json`: current bytes are valid JSON.
- `workflow.json.pre_escape_fix`: invalid JSON; the prior `6ee4...` failure
  belongs only to this historical file.
- `HUMAN_CONTROL_PANEL.md`: `NOT_SUPPLIED`.
- `TAKEOVER_AUDIT.md`: `NOT_SUPPLIED`.
````

## FINAL_VERDICT

```text
REPAIRABLE_WITH_EXACT_GAP
```

包完整且全部包内 SHA-256 通过，因此不是 `INPUT_INVALID`。候选状态不能通过 scoped promotion：它把最高编号 evidence 轮次误称 canonical，把 route-local OPEN-18.2 误称项目 first arrow，并在最早的 G-001 证据边、G-005 active-product 证明、F25/R26/R27 多项未物化的 nontrivial theorem、数值证书、PAIR019、R27-013 modal benchmark、R27-014 continuity 与多条依赖/作用域上 fail-open。本审计 73 行中有 41 行为 `UNSUPPORTED_BY_SUPPLIED_BYTES`，但缺口、保留边界与逐文件修复均可精确陈述；因此裁决为 `REPAIRABLE_WITH_EXACT_GAP`，而不是 `PASS_FOR_SCOPED_PROMOTION`。
