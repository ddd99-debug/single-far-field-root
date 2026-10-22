# I 全局架构：精确阅读账本

日期：2026-10-21。工作身份为本项目 sub2 的有界探索助手；交付位置为用户指定 PROJECT ROOT。没有读取其他项目、worker-local memory；没有数学计算、物理反例构造、启动角色或 fact_submit。下载、文本提取、行数和文件哈希仅用于文献阅读与来源定位，不是数学验证。

## A. 当前边界与入口

- PROBLEM.md：全文。固定 \(k,d\)、系数一平面波、完整复远场、非空有界连通光滑单 Jordan 材料与连通外域；未更改或收窄。
- expert_guidance/GUIDANCE.md：全文，另定向重读开头 12:02UTC 扩容与 11:18UTC 历史信任条款。六研究角色分工不授权本助手再派生角色；本次直接任务禁止派生、验证及计算。
- OPERATOR.md：读取称呼、中文沟通、时区及当前任务相关段；长历史段输出曾截断，**不声称全文阅读**，也不复活旧任务期限。
- materials/launch-20261021/START_HERE.md、materials/rethlas-history-20261021/START_HERE.md：全文。
- prior-work 技能：/home/ddd/src/Pharos/agents/skills/main/math/prior-work/SKILL.md 全文。仅采用本次需要的窄文献搜索、公开原论文下载、假设与机制阅读；未启动全项目调查或助手。
- literature/notes/history_r017_interfaces.md：读取来源表、定理账本，重点逐项核对 L1–L3、L8；重读第 32–90 行的完整比较域、隐藏流体、源像、有限纤维、完整源常数及混用警示。其余已读入口/结尾用于背景，不把该账本当新的独立验收。
- literature/notes/phase_current_architecture_audit.md：全文 70 行。保留恢复后的 R001 full-cell vortex 定理、完整单元、零壁贡献与形导数限制。
- literature/notes/c093_c095_positive_interfaces.md：全文 115 行，输出截断的末尾另补读。使用其已经完成的正面机制提炼：连续 section、真实响应、双 margin、单件有限配置、全紧尾及完整支撑边界。**本轮没有重读其引用的 C093/C095 全部原件，不声称新的原件审查。**
- gm_search 只作当前上下文发现，查询 finite isofield fiber nodal graph global exclusion；未据返回摘要签发数学事实，未写全局记忆。路线判断以本账本所列来源为准。

## B. 私有历史：精确对象及实际读取

全部来自本项目供应 Git 镜像，未上传公开网络：

- 镜像：materials/rethlas-history-20261021/repository.git。
- 固定提交：1a841a0ca7cee92917f34a6644e4f88534e65fd4。
- 下表路径前缀：research/CB2D_UNIQUENESS/rounds/R013/。
- 读取方式为 git show 固定提交:完整路径；不是查找旧运行目录。

| 对象 | 读取范围与实际用途 |
|---|---|
| results/frozen/MAIN_002/PERSONAL_CONFLUENCE_002.md | 全文 530 行、28659 字节；§2 从第 67 行、§3 从 106、§4 从 130、§5 从 219、§6 从 272、§7 从 312、独立 §9 从 399 行起。逐项恢复统一球、除法后零扇、隐藏共同芽闭合、实际有向边注入、有限下降和源恒等式。 |
| results/frozen/R1_001/FULL_RECONSTRUCTION_001.md | 全文 993 行，分段读取并补足工具截断处。是第一份实际非作者全链重建，不以 FIRST_REPORT 摘要代替。 |
| results/frozen/R2_001/FULL_RECONSTRUCTION_001.md | 全文 648 行，分段读取。是第二份实际非作者全链重建；特别读完其边界有限阶、共同芽、面积和独立 §9 两壁源计算。 |
| results/frozen/R1_001/FIRST_REPORT_001.md | 全文 246 行；截断的 110–150 行另补读。核对对象绑定、correct within stated scope 及排除项。 |
| results/frozen/R2_001/FIRST_REPORT_001.md | 全文 123 行，末次完整重读。核对其明确接受 §§2–7 与独立 §9、无修补，以及未接受原唯一性。 |
| results/frozen/R1_001/REVIEW_SCOPE_001.md | 全文；实际审查边界。 |
| results/frozen/R2_001/REVIEW_SCOPE_001.md | 全文；实际审查边界。 |
| REVIEW_SCOPE.md | 全文；轮级范围和两个非作者结果的合流。 |

固定对象 SHA256：

| 对象简称 | SHA256 |
|---|---|
| MAIN002 | 7e2308e8c48fc89308a53329821fe3b211259f79150c6ae2acc876d7a9e01f56 |
| R1 FULL_RECONSTRUCTION | b305188bdd376c4b2a9b507b8a17ca04145b019f17f1e70f42f9a4ee0159bf6c |
| R2 FULL_RECONSTRUCTION | 85f87bdbcd03dc575e052ea54c3281aed2f1a0ed45a928f60c2ace92e1c54f0d |
| R1 FIRST_REPORT | 4ff3f50113d42a8edb1e2cdf435e427f4b1f06341272d7e3bfc4b04cd39d5681 |
| R2 FIRST_REPORT | 15d01c6fa4883f9848f45ddf00f022ab22974d6c971bfdea3707bad997a21578 |

R017/input/references/R013_MAIN002.md 的供应副本位于 materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/input/references/；本轮只作同一对象哈希对照，所得 SHA256 与 MAIN002 完全一致，不把副本算成第二份独立证明。

历史使用等级：按用户指令保留已有精确 H2 高可信基线。读取两份实际重建是恢复其机制与范围，**不是本助手给历史再发一次 PASS**。本轮没有展开、冒充全文阅读 R001 全部祖先或其他轮未指定原稿。

## C. 真正使用的公开原论文

均保存在本项目 literature/papers/；同名 .txt 为一次 PDF 文本提取。本轮新增两份 PDF：1610.07039v2.pdf 与 chang-2002-global-homeomorphism.pdf；其余复用项目已有原论文，未重复下载。以下行号均指对应本地 .txt。

### C1. Stefanov–Uhlmann：局部唯一性与完整比较域

- P. Stefanov、G. Uhlmann，Local Uniqueness for the Fixed Energy Fixed Angle Inverse Problem in Obstacle Scattering，Proc. AMS 132 (2004), 1351–1354。
- [作者公开原稿](https://www.math.purdue.edu/~stefanov/publications/obst.pdf)；本地 stefanov-uhlmann-2004.pdf/.txt。
- 本轮全文读取作者原稿文本 1–152 行（3 页）；使用 Theorem 1、Proposition 1、Lemma 1 及三者证明。没有把原稿页数说成正式刊版页数。
- 精确假设：\(n\ge2\)，障碍为紧 \(C^2\) 且外域连通；固定 \(k_0,\theta_0\)，全部观察方向；共同同类内外夹层 \(O_-\subset O_j\subset O_+\)，体积差小于 \(\omega_nk_0^{-n}\)。
- 机制：等远场在无界共同外域给等场；完整填充比较域的非空分支产生 Dirichlet 本征域，体积下界与夹层冲突。证明主动纳入有界共同流体，不能把它误换为裸对称差。
- 限制：局部/夹层唯一性，不是全数据空间上 properness、可逆导数或全纤维单根基准。
- PDF SHA256：8d027c83aada9bc51b6819af120183555514df6285ddc206be6aaf6fa1c55f89。

### C2. Alessandrini–Rondi：确实存在的零片后继机制及勘误

- G. Alessandrini、L. Rondi，Determining a sound-soft polyhedral scatterer by a single far-field measurement，[math/0307004v2](https://arxiv.org/abs/math/0307004v2)，及 [math/0601406v1 勘误](https://arxiv.org/abs/math/0601406v1)。
- 本地 math-0307004v2.pdf/.txt 与 math-0601406v1.pdf/.txt；本轮原文全文 392 行、勘误全文 136 行。
- 使用原 Definitions 2.1/2.3、Theorems 2.2/2.4、Propositions 3.2/3.6、Lemma 3.7 与后续证明。原 Proposition 3.2 不按旧证明使用；采用勘误中的连通穷竭和修复排序。
- 几何是紧 polyhedral scatterer、连通外域、完整边界有限超平面 cells，允许原文的广义 polyhedral 情形；不是仅凸多边形，也不是光滑曲壁定理。
- 机制：避开实临界集的逃逸路径；平面反射给有界对称区域及下一个 flat 零片；反复推进与正规零点局部结构冲突。
- 迁移障碍：单靠有限零图没有反射所生成的后继；曲线的解析性不保持常系数 Helmholtz 算子的几何反射不变性。
- 原文 PDF SHA256：a27b641b73a9d6e27fab97b6150e248263f056027f25237b65705ffad8fd412e。
- 勘误 PDF SHA256：45130f38fc9606ca42a79b36690fa291368990f8ac139fbf06ac5c6f367ea004。

### C3. Kirsch：实际形导数与范围匹配探针

- A. Kirsch，The domain derivative and two applications in inverse scattering theory，Inverse Problems 9 (1993), 81–96。
- [公开论文扫描](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf)；本地 kirsch-1993-domain-derivative.pdf/.txt。
- 本轮读取文本 70–425、610–652；涵盖 §2 的设定、Theorem 2.1 完整证明、随后 remarks 与 Lemma 2.2，以及 Theorem 4.1 的相关部分。另查看项目已有 phase-current-readback/kirsch-p83.png 确认主定理公式。**未声称全文阅读 §§3–4 的全部论证。**
- 假设 \(N=2,3\)、\(C^2\) 壁与实 \(C^2\) 位移，固定入射及波数；Theorem 2.1 的证明文字明确只写 \(N=3\)，不是本助手发现新的二维定理缺口。
- 证明机制：在固定外截断边界使用精确出射 DtN，拉回变域弱问题，差商极限扣去材料导数；外域场导数边值为 \(-(a\cdot\nu)q\)，远场导数随之得到。
- 使用范围：为新探针定义真正的 \(v_h\)，不把形导数注入误作有界逆。采用法向图变量避免切向重参数化零方向；不照抄扫描中易误读的全向量“单射”表述。
- PDF SHA256：626e3d69b0ce94f6a7f8d0584d29c048a16994e642444cfb721ea7303cd48e34。

### C4. Chang–Liu：不预设等数据路径的全局覆盖条件

- K.-C. Chang、J.-Q. Liu，Global homeomorphism theorem for manifolds and polyhedra，Rend. Sem. Mat. Univ. Padova 108 (2002), 97–106。
- [NUMDAM 正式全文](https://www.numdam.org/item/RSMUP_2002__108__97_0.pdf)；新下载 chang-2002-global-homeomorphism.pdf/.txt。
- 本轮全文读取文本 1–439；主要使用 pp.98–101 的 sur 定义、Theorem 1.1、H1/H2/H3、两个引理和完整证明。
- 假设与结论在架构报告 §3 精确列出；H2 是所有 \(x\in F^{-1}(U)\) 的统一正 sur 下界，不是逐点导数单射。拓扑补充是 \(\pi_1(Y)\subset F_*\pi_1(X)\)。
- 机制：目标局部弱斜率给可收缩邻域；sur 下界传递弱斜率并控制到纤维的短路；排除半开提升逃逸，得到覆盖。
- 限制：shape/data 空间的完备性、局部同胚、目标像结构及 sur 全未由有限纤维支付。正文 Corollary 1 的扫描/OCR 导数逆范数不等号未用于本报告。
- web PDF screenshot 取页失败（Cache miss），**没有声称查看成功**；使用已下载全文文本。无数学结论依赖该失败截图。
- PDF SHA256：ab1644ed6492ecf93f8776c7387e8a9e15ca162ef11c485c4fb6a1afaa831282。
- TXT SHA256：9afb85059c82c8a69a01b49b1b3073244348f926631eb2ecf172d1f833f2a42b。

### C5. Abbondandolo–Rot：proper Fredholm 度究竟计数什么

- A. Abbondandolo、T. O. Rot，On the homotopy classification of proper Fredholm maps into a Hilbert space；所读为 [arXiv:1610.07039v2](https://arxiv.org/abs/1610.07039v2)，2017-09-14；后刊 J. Reine Angew. Math. 759 (2020), 161–200。
- 新下载 1610.07039v2.pdf/.txt；全文文本 2031 行。本轮读取 1–275（163–208 另补读）、318–430、696–778、1120–1222、1295–1375、1440–1537、1919–1942。**不是全文阅读 41 页。**
- 读到 Setup 的 Hilbert 流形/Fredholm 假设、proper 正则值性质、proper 同伦定义，Lemma 4.8/Proposition 4.9 的纤维 framed cobordism，Definitions 8.2/8.4、Theorem 8.3、Corollary 8.5，以及 Theorem 8.3 的可定向情形证明。Lemma 8.8 仅读到所列范围的部分证明，不声称读完。
- Appendix C 用于核对微分正则性：正文以 smooth 为约定，Theorem 4 的分类可降到 \(C^2\)；报告取 smooth，不擅自改成 \(C^1\) 版本。
- 可定向性由 \(df_*:\pi_1(M)\to\mathbb Z_2\) 消失定义；正则纤维的绝对度为两符号类基数之差的绝对值，不是纤维基数。异号根在同伦分类中可消去；每个切片 proper 不等于联合同伦 proper。
- 本报告未直接引用 FPR1992 未读原文的定理；以上结论据所读 Abbondandolo–Rot 原论文。它不证明本题前向映射具有 Fredholm 或 proper 性。
- PDF SHA256：64621f7b2daf3fb6469c9af095e4f0b12d5ddb424d3f70ce9b3910b5454035c7。
- TXT SHA256：d005b16a1264c329ed5c547f3bc4f5f62518127aa8eabd012f16e8107816f4df。

## D. 搜索边界与未使用项

- 公开查询围绕 fixed-angle single-wave obstacle、finite nodal graph/hidden path、proper local homeomorphism/path lifting、Fredholm degree/orientation、shape derivative/range matching；arXiv theorem 搜索分别询问 proper 局部微分同胚、平面散射零图、复零点下两实形变。没有将私有证明、密度或项目材料发送到公共检索。
- Plastock 1974，Homeomorphisms between Banach spaces，DOI 10.1090/S0002-9947-1974-0356122-6：只读检索元数据/摘要；AMS 下载 403、其他入口 405/404/429，未获可读原 PDF。故未把其定理当本轮直接读过的依据，改用完整读到的 Chang–Liu 原论文。
- FPR1992：仅检索元数据；不声称直接阅读。Gutu arXiv:1508.07028v5：只见摘要/版本信息，未下载使用。一般 nodal/shape-transversality 检索没有找到可以直接支付本题缺口的原定理；这不是“文献不存在”的结论。
- 没有运行数值、符号或有限配置计算；没有试造第二件实际材料。唯一新数学对象是报告中明确标为未证探针的全壁一阶传递算子，留给工人决定能否证明。
- 本报告不改 PROBLEM.md、ROUTES.md、原历史材料、共享事实图或全局记忆；最终取舍及探针分配留给主代理。
