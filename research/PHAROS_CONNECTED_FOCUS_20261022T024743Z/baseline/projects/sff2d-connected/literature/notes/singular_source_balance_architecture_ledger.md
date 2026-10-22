**singular_source_balance_architecture：精确阅读与来源账本**

2026-10-21，sub1。本轮为 [主报告](singular_source_balance_architecture.md) 的有界来源调查。所有相对路径以项目根为基准；没有新证明／fact_submit、数学计算或新增 actor。下载、DVI 转 PDF、PDF 文本提取和文件哈希仅为文献处理。

**指令、既有接口与读取范围。**

- `PROBLEM.md`、`expert_guidance/GUIDANCE.md` 全文；确认 12:02UTC 扩容明确取代旧两角色限制，但本任务明确不启动角色。
- `OPERATOR.md` 已读取；现行简体中文报告偏好及当前启动／扩容段已核对，旧阶段流程不用于本任务。
- `materials/launch-20261021/START_HERE.md`、`materials/rethlas-history-20261021/START_HERE.md`、`materials/parallel-expansion-20261021/START_HERE.md` 全文。
- `$PHAROS_ROOT/agents/skills/main/math/prior-work/SKILL.md` 全文；使用其定向原始文献和适用性检查流程，不因此扩展本轮角色／证明任务。
- `literature/notes/connected_log_joint_escape_sources.md` 及 `_ledger.md` 全文；旧 value-domain／Hardy survey 没有重做。
- `literature/notes/m_boundary_control_audit.md` 本轮覆盖 §§1–7（分次读取补齐前次长输出）；沿用其中同一对象、C-R 审查范围和已付有限端点接口，没有重审其全部祖先。
- `literature/notes/c093_c095_positive_interfaces.md` 全文；本轮没有重新读取 C093–C095 原始大稿、修订及审查，以已完成正面报告和原审查作为高可信基线。
- `literature/notes/history_r017_interfaces.md` 本轮读取开头至 §3 部分（文本行 1–85），核对证据等级及 L9/L10；未声称本轮遍读 R006–R017 原件。

**固定历史原稿。**

镜像 `materials/rethlas-history-20261021/repository.git`；固定 commit `54f7103bc5fbc3c21ac86265a8fd97f708f2b705`。下表从 `research/CB2D_UNIQUENESS/rounds/` 继续。除最后两行检索记录外，均 `git show` 全文读；长输出被截断的 R002/I 和 R003/M006 段已另外补读。

| 精确路径 | 本轮用途／身份 |
|---|---|
| `R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md` | 全源展开、共同基点对数、固定 sheet／固定另一坐标的范围及反 Stokes 余地；作者原稿。 |
| `R005/results/math/M_ATOMIC_COORDINATE_BALANCE_001.md` | 全文原子证明、同点原子而非反射推前、真实 R 和全 Stolz 相位摆幅；AUTHOR。Git blob `ed74142718d7a623472a1d61b6f518c41d2a8230`。 |
| `R005/results/lanes/B/M002_ATOMIC_BALANCE_CROSSCHECK.md` | 作者交叉核对，不是非作者验收；保留不允许切向升级的说明。 |
| `R005/results/lanes/C/AUTHOR_CHALLENGE_004.md` | 原子推导交叉核对与后续 diffuse 设想；AUTHOR，不借邻接审查身份。 |
| `R005/results/lanes/C/DIFFUSE_PHASE_LOCKING_SCREEN_005.md` | 关键历史先行尝试：log(1+A) 的 H² 上界、条件性全锥锁相、精确 OPEN；AUTHOR。Git blob `03a67c86947af64343be081769e0a6a1ca8af4c5`。 |
| `R005/results/lanes/C/CORNER_DIFFUSE_LOSS_002.md` | corner-only 下不相等的连续奇异分布与物理周期；AUTHOR。Git blob `0d5beed53b17fce26f08e64bb5bbceedc94abfa8`。 |
| `R005/results/lanes/C/RESULT.md` | C005 被降优先级的真实原因与其未支付接口；作者总结，不替代正文。 |
| `R005/results/lanes/B/M005_RETAINED_FAILURES_AND_PLANS.md` | 旧 Hilbert-tail 文献取得／阅读限度，及另一路 resolvent 接续。 |
| `R005/results/math/M_SOURCE_GROWTH_TRACT_SCREEN_008.md` | 失败的 ambient finite-order → intrinsic tract 路径；含末尾 x 归一化勘误。 |
| `R005/results/math/M_UNITARY_ATOM_STRESS_006.md` | 与 coordinate Herglotz atom 不同的 incoming-atom 抽象检验；全文筛选后未用于本次数学桥梁。 |
| `R005/results/math/M_WEIGHTED_ACTUAL_SHEET_MOMENTS_002.md` | 原角测度、corner-only 有界 x 和正 defect 的限制；没有重新推导。 |
| `R005/results/math/M_WEIGHTED_MIXED_EXTENSION_003.md` | 原 R 的加权恒等式及 Mixed 时剩余债务；没有把它当正次矩。 |
| `R003/results/reviews/defect_scope/frozen/M_HARMONIC_DEFECT_006.md` | D 与原 N 尾、Green 边界均值、corner-only 范围；阅读冻结证明，不以文件名新增审查身份。 |
| `R005/input/native/M_SEARCH_002.json` | 原主作者查询确实涉及相对奇异损失，但查询本身不是所得定理。 |
| `R005/results/lanes/C/input/SEARCH_003.json` | 原查询逐字针对有限非切向 Im A 与 Herglotz 奇异质量；证实本次问题已被准确提出。 |

C-R 的 R1/R2 原审查及 C009/C013–C015 旧条件矩／转移原件本轮没有再次全文读，采用先前 M 审计与 `connected_log_joint_escape_sources_ledger.md` 已登记的准确范围；没有将它们改称本轮重证。

历史定位先作固定提交下的关键词搜索。对全部 rounds 的首次 `git grep` 触发 partial-clone 逐件取 blob，未完成，已停止；不能据此声称全历史没有先例。随后限定 R005 Markdown 的搜索完成，明确命中 C002/C005/C004，才逐件全文读。它同时命中作者交叉核对及 C-R 对 source nonatomicity 的引用；搜索命中不算全文阅读。C lane 的 `runtime/READING_LEDGER.jsonl` 只作相关关键词筛选，无命中，不声称全文审读或由此证明没有其他来源。

**实际取得并读取的公共原始论文。**

每个新 PDF 只提取一次，`.txt` 保存在同一 `literature/papers/` 目录。下列行号是本地 `pdftotext -layout` 文本行号。没有把搜索摘要当已读定理，也没有借书籍／学位论文的二手版本支付主桥梁。

| 来源、版本与下载地址 | 本地文件与精确读段 |
|---|---|
| A. G. Poltoratskii, *The Boundary Behavior of Pseudocontinuable Functions*. 作者英文 DVI 标注 **24/APR/1992**；正式俄文 Algebra i Analiz **5:2 (1993), 189–210**，英译 St. Petersburg Math. J. **5:2 (1994), 389–406**。从[作者出版目录](https://people.math.wisc.edu/~poltoratski/publications.htm)取得 [CLARK.dvi](https://people.math.wisc.edu/~poltoratski/CLARK.dvi)。 | `poltoratski-1993-boundary-author.dvi/.pdf/.txt`；PDF 为本地 `dvipdfmx` 转换的 **20 页作者稿**，不是下载的终刊版。txt **1–605、845–1045**：定义，Lemmas 1.2–1.3 的证明、Theorem 1.4 与最大函数 Theorem 1.6 的证明，Lemma 2.6、Theorem 2.7 的完整 A/B/C 证明及 Corollary 1。§2 中间关于 Fourier／算子的部分及 §3 未通读。数学使用为正测度／有界密度子情形。 |
| P. W. Jones, A. G. Poltoratski, *Asymptotic growth of Cauchy transforms*, Ann. Acad. Sci. Fenn. Math. **29 (2004), 99–120**。下载[刊物正式 PDF](https://www.acadsci.fi/mathematica/Vol29/jones.pdf)；[期刊现行托管副本](https://afm.journal.fi/article/download/135092/83663/294296)用于检索核对。 | `jones-poltoratski-2004-asymptotic.pdf/.txt`，txt **1–665**：§1 定义与 Theorems 1.1–1.6，§2 Theorem 1.1 的完整证明，§3 Theorem 1.2 的全部证明，至 §4.1 开头。真正使用 **Theorem 1.2 的 n=2 情形**，并用 Theorem 1.1 区分径向与全锥。§4 的平面曲线及 inner-function 应用证明未读完，未用来作额外结论。 |
| Alexei Poltoratski, *Images of non-tangential sectors under Cauchy transforms*, J. Anal. Math. **89 (2003), 385–395**。从[作者目录](https://people.math.wisc.edu/~poltoratski/publications.htm)取得 [argB1.dvi](https://people.math.wisc.edu/~poltoratski/argB1.dvi)。 | `poltoratski-2003-sectors-author.dvi/.pdf/.txt`；**12 页无版本日期的作者稿**，txt **1–535 全文**。读 Theorem 2.1、Lemma 2.3、Theorems 2.5、2.7、2.8 与证明，以及 §3 旧 open questions。DVI 中外链 bitmap 图未随文件提供；转换器报图 special 被忽略，图像未读取，不影响本轮所用文字定理。开头 Q 与常数显示有原稿排版问题，本报告不用它们确定归一化，而以 1993 定义和 2004 正刊为准。 |
| Constanze Liaw, Robert T. W. Martin, Sergei Treil, *Matrix-valued Aleksandrov–Clark measures and Carathéodory angular derivatives*, [arXiv:2005.02897v2](https://arxiv.org/abs/2005.02897v2)，**2020-05-08 v2**；JFA **280 (2021), 108830**。下载 [v2 PDF](https://arxiv.org/pdf/2005.02897v2)。 | `2005.02897v2.pdf/.txt`，txt **1–370**：§§1–2，尤其 Stolz 定义、式 (2.4)、Prop. 2.2、Cor. 2.3、Theorem 2.4；另读到 §3 atom 定理证明开头，但未把它当全文已读的新工具。用途为标准核与奇异载集发散、L² 比值版的原始研究论文交叉核对，不用它代替 Poltoratski 原证明。版本页仅列 v1/v2。 |
| Volberg–Yuditskii, [arXiv:1406.7737v2](https://arxiv.org/abs/1406.7737v2)，2014-07-04，既有保存。 | 本轮仅再读 `1406.7737v2.txt` **580–680**，§3 自相似例的纯连续奇异提升结论及相应证明末段；前轮完整承重读段保留在既有 ledger。不把其 Denjoy 域例子说成本题实际源反例。 |

**原始文件 SHA256。**

```text
5ed6af5de753c0422a68ad2fdf6c92ea3e2aa0fc36715f3ff30a72dcd7fdcb10  poltoratski-1993-boundary-author.dvi
c3379a0163e55f844e43e59c28b425af5752c3f97beb10a7864278016697ccdc  poltoratski-1993-boundary-author.pdf
482b43350f623f935d88a1eb53ce09e8b32df319a030d7bcff241b75f8868808  poltoratski-2003-sectors-author.dvi
2e2de72e1229bff5ce663814789d736f64c756801f077d0a39f5d6243f50bebb  poltoratski-2003-sectors-author.pdf
53f44d71c738bd9232e8bb8b7a92c548a15b0bbd75a6b58c39469a14328d5d0c  jones-poltoratski-2004-asymptotic.pdf
3243dd2bf107bffc8597861564dc206697158cbe241a64a2bd073b3722ceea74  2005.02897v2.pdf
```

**检索及访问限度。**

- `gm_search(project="sff2d-connected", query="Poltoratski singular Herglotz atomic coordinate balance")` 返回工具错误；未将它当空历史。随后直接查供应 Git 镜像和已有公开研究记录。
- `search_arxiv_theorems` 用有限正测度、L¹ 密度、归一化 Cauchy 非切向奇异极限的完整公共数学查询，命中 `2005.02897` Theorem 2.4；其他 free-convolution 等命中未采用。
- 公共 web 查询覆盖 Poltoratski 原 theorem、原作者目录、non-tangential-sector 图像、Jones–Poltoratski 相对增长、各题名的 erratum/correction。没有上传 q、原题私有材料或历史证明。
- MathNet 原论文页一次 timeout；原英文作者 DVI 成功取得，未假称读过俄文终刊或英译终刊。网页工具不支持 DVI，改用文件下载和排版转换。Jones PDF 初猜 `vol29pp099-120.pdf` 为 404，改用实际刊物链接 `jones.pdf` 成功。
- 作者目录的 `MaxExp.dvi` 链接 404，未使用其 maximal normalized-transform 定理；Jakšić–Last 新证明、Cima–Matheson–Ross 书／综述和学位论文仅为检索命中，未作本轮主依赖。
- 定向勘误查询没有找到上述所用结论的更正公告；不等于保证没有勘误。2003 文中的相关 open question 是当时状态，报告优先核对 2004 Theorem 1.2，而不把旧未决状态沿用到现在。
- 最终只提出一个待 main 判断的 C005 拼接 probe；没有替 worker 推导／提交实际源全奇异平衡，没有接管 max2 的原 μ 半阶矩，也没有修改 ROUTES、事实图或共享记忆。
