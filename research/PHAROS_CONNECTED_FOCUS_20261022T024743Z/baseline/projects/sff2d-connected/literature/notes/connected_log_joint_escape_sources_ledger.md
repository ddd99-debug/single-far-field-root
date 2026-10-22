**connected_log_joint_escape_sources：本次精确阅读账本**

2026-10-21。helper sub1 的一次有界文献／架构跟进。所有相对路径以本项目根目录为基准。正文为 [connected_log_joint_escape_sources.md](connected_log_joint_escape_sources.md)。本件只登记本轮实际读取及明确未读取的范围，不把旧报告、搜索摘要或作者推导升级为已验事实。

**任务与既有接口。**

- `PROBLEM.md`、`expert_guidance/GUIDANCE.md`、`OPERATOR.md` 已读；未改动目标或指引。
- `literature/notes/m_boundary_control_audit.md` 已读，重点 §§2–7；采用其固定 S、π、μ、q 和已付有限端点／完整单侧迹接口。其所引 C-R、C010 等审查与原稿本次没有整体重验。
- `literature/notes/c093_c095_positive_interfaces.md` 读取接口、拓扑及源反馈相关段；本轮未重新读取 C093–C095 原始大稿，前次完整正面报告仍保留。
- `$PHAROS_ROOT/agents/skills/main/math/prior-work/SKILL.md` 已读，仅用于此处定向原始文献检索与假设核对；遵守本轮不启动 helper／worker 的明确限制。

**指定历史原稿。** 镜像 `materials/rethlas-history-20261021/repository.git`；固定提交 `54f7103bc5fbc3c21ac86265a8fd97f708f2b705`；下列路径前缀均为 `research/CB2D_UNIQUENESS/rounds/`。通过 `git show` 逐件读正文，均全文覆盖；未遍读 R001–R017，更未读取私有 worker memory。

| 精确路径 | 本次用途 |
|---|---|
| `R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md` | 固定切片／固定 sheet 源指数阶、反 Stokes 留口。 |
| `R005/results/math/M_ATOMIC_COORDINATE_BALANCE_001.md` | 完整 R 保留的全源增长、同盘点原子平衡、连续奇异／共同逃逸的明确余债。 |
| `R005/results/lanes/A/ACTUAL_SOURCE_COLLAR_HARDY_007.md` | 全盘有界一个坐标这一 H² 假设及 Parseval 机制。 |
| `R005/results/lanes/C/ACTION_MULTIPLIER_CRITERION_009.md` | 完整 action 绝对权、半阶矩、原盘外函数判据、未付符号与下降问题。 |
| `R005/results/lanes/C/HARDY_REFLECTION_TRANSFER_013.md` | 原 μ 下 log R 矩、局部 L⁴ 与可求和 L^{4/3} 比较、反射强迫余项。 |
| `R005/results/lanes/C/EXPLICIT_HARDY_MEASURE_TRANSFER_TEST_014.md` | 抽象 strip 的局部与原覆盖测度差别；保留其不满足实际全源／物理 oval 的范围。 |
| `R005/results/lanes/C/FINITE_DISK_COMPARISON_AND_ROUTE_DECISION_015.md` | 原覆盖有限盘比较、人工边界逃逸项、换基点常数。 |

以上 R005 原稿身份为 AUTHOR_RESEARCH；本轮没有独立正确性 gate。`FULL_JUMP_CYCLE_PERIOD_010.md` 的结论仅按 M 审计及 C009/C013 的已说明范围引用，**本轮未再读该原稿**。

**实际下载并用于报告的原始文献。** 每份 PDF 保存在 `literature/papers/`，同 basename 的 `.txt` 为 `pdftotext -layout` 提取，保留原排版错误；以下 txt 行范围仅用于精确定位本轮读取，不冒称全篇通读。

| 作者、版本、下载源 | 本地文件、实际读段及用途 |
|---|---|
| Yong Chan Kim、Toshiyuki Sugawa，*Hardy spaces and unbounded quasidisks*，Ann. Acad. Sci. Fenn. Math. **36 (2011), 291–300**，DOI `10.5186/aasfm.2011.3618`。[刊物原 PDF](https://www.acadsci.fi/mathematica/Vol36/vol36pp291-300.pdf)；虽有 arXiv:1003.1567，实际使用终刊。 | `kim-sugawa-2011-hardy-quasidisks.pdf/.txt`。txt 1–450；§§2–4，Lemmas 2.1、2.3、3.1、3.2，Thm 4.4 与其通过 Prop. 4.6 的证明均覆盖，含准共形环模估计。末尾参考文献未作为已读来源。 |
| Matts Essén，*On analytic functions which are in H^p for some positive p*，Ark. Mat. **19 (1981), 43–51**，DOI `10.1007/BF02384468`。[清华学术镜像的原刊扫描](https://archive.ymsc.tsinghua.edu.cn/pacm_download/116/7342-11512_2006_Article_BF02384468.pdf)。 | `essen-1981-positive-hardy.pdf/.txt`。txt 1–237；§§1–3、§4 Lemma 2 与证明及 §5 开头。重点为 Lemma 1 的双向证明：圆周出口与正 Hardy 指数；没有通读 §5 后半的容量定理证明，因此正文不把其细节当已核对工具。 |
| Alexander Volberg、Peter Yuditskii，*Mean type of functions of bounded characteristic and Martin functions in Denjoy domains*，[arXiv:1406.7737v2](https://arxiv.org/abs/1406.7737v2)，**2014-07-04 v2**；发表于 Adv. Math. **290 (2016), 860–887**，DOI `10.1016/j.aim.2015.12.012`。 | `1406.7737v2.pdf/.txt`；[下载](https://arxiv.org/pdf/1406.7737v2)。txt 1–680，含 §§1–3 承重定义、Lemma 1 证明、Thm 5 证明及 §3 连续奇异例；曾遗漏的 541–549 已补读。作者在 Thm 5 证明中明确指出一个朴素单调性论证错误，随后另证关键不等式；未把被作者否定的中间论证当结论。正文只使用 Lemma 1 与 §3 范围。PDF 内生成日期不当作新的 arXiv 版本。 |
| Alexander Borichev、Mikhail Sodin，*Krein’s entire functions and Bernstein approximation problem*，[arXiv:math/0007008v1](https://arxiv.org/abs/math/0007008v1)，**2000-07-02 v1**；发表于 Illinois J. Math. **45 (2001)**，DOI `10.1215/ijm/1258138261`。 | `math-0007008v1.pdf/.txt`；[下载](https://arxiv.org/pdf/math/0007008v1)。§1（txt 1–250，另向后浏览至 370），包括 Cartwright／Krein 定义、Martin/Akhiezer–Levin 假设、Lemma 1.1 陈述、Thms 1.2–1.3 及证明。**Lemma 1.1 在 §3 的证明未读**，报告将 Thm 1.2 作为带准确条件的文献定理引用，非独立重建。Euclid 正式页面未获得可读全文，不声称读过终刊。 |
| Tobias Heinrich，*A new necessary condition for analytic varieties satisfying the local Phragmén–Lindelöf condition*，Ann. Polon. Math. **85.3 (2005), 283–290**。[刊物原 PDF](https://www.impan.pl/shop/en/publication/transaction/download/product/84743)。 | `heinrich-2005-local-pl.pdf/.txt`。txt 1–315，含 Defs 1–6、Lemma 9、Thm 10 及证明、Example 13 的前段；该例后段与参考文献未完整读取。用途为区分局部实 PL 假设、极限代数簇及本题源面。 |
| Christina Karafyllia，*On a property of harmonic measure on simply connected domains*，[arXiv:1909.00026v2](https://arxiv.org/abs/1909.00026v2)，**2019-11-18 v2**；发表于 Canad. J. Math. **73 (2021), 297–317**，DOI `10.4153/S0008414X19000592`。 | `1909.00026v2.pdf/.txt`；[下载](https://arxiv.org/pdf/1909.00026v2)。txt 1–245 与 590–835，即引言及 Conditions (1)–(3)、Thms 1.1–1.2 陈述，§§5–6 两个主定理的证明与最优常数证明。§§3–4 反例详细证明未读，正文只按作者陈述说明一般比较失败，不独立认证其构造。 |

PDF SHA256：

```text
8875a4fad30fd5c5132a702adc4a2e185d9b705b6711ed42aa856e31b174ac7a  kim-sugawa-2011-hardy-quasidisks.pdf
60e614cb812a0ec76275d2ac8e35a04351a21f4a2f9d7b3f0b1f204a2fcab863  essen-1981-positive-hardy.pdf
84fe17a7670f84caf69daa23dc642be678d03cab1409492403a7cc97ec014046  1406.7737v2.pdf
f7ecae3d98478e153b9eaf54d02e9c865c2f8989ca29438cd1c67d1b3723e357  math-0007008v1.pdf
c0005db411fab768c8720d490260f5dabfe9bf0524320578f3b8dbe1a4ac7228  heinrich-2005-local-pl.pdf
299b7af06a1c286b3bec57354af84c9121d834641d44843fa59119642e0a9f32  1909.00026v2.pdf
```

**检索方法与未采用线索。**

- 公共查询依次覆盖：holomorphic curve／analytic variety 的 harmonic measure 与 boundary growth；Hardy number／universal covering／harmonic majorant／circular exit；Denjoy／Martin lift／singular measure；Cartwright／Krein／bounded characteristic；local Phragmén–Lindelöf；harmonic-measure comparison、reverse Hölder 与人工出口。没有向公共检索提交本项目历史正文或私人题目材料。
- arXiv theorem 检索返回的大量 Hodge／无关曲率结果未采用。一次 `gm_search` 返回工具错误，未将其误报为“没有历史记录”。
- Hansen 的 slowly-growing area 论文、Braun–Meise–Taylor 的 local PL 论文及 Jerison–Kenig 的 harmonic-measure 论文尝试 AMS PDF 均未取得正文（403）；Dahlberg 原论文全文亦未获得。不把搜索摘要／二手 reverse Hölder 说法当本次已读定理；正文分别使用已下载的 Kim–Sugawa／Essén、Heinrich、Karafyllia。
- 后续命中 Denjoy domains and BMOA、Koenigs／comb domains 等，仅作检索筛选，没有下载通读，未用于报告定理。一般整曲线 Nevanlinna／代数簇命中未发现可直接适用的本题原盘命题，未据此作穷尽性断言。
- 定向版本／勘误查询未找到本次使用结果的更正公告；这不是不存在勘误的保证。arXiv 版本按实际版本页与下载标识，未用 PDF 自动生成日期代替版本日期。

本轮只作资料下载、文本提取与文件哈希；**没有数学计算、辅助研究 actor、fact_submit、共享事实／global-memory 手工修改或物理构造**。最终无新的可启动源机制，故没有把旧局部转移失败改名为 worker 任务。
