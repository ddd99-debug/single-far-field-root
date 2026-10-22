**Bruno 原始联合解析性来源：书目、实际读取与 FC 适用范围卡**

2026-10-21 UTC；existing sub58；execution_backend: PHAROS；**ADVICE_ONLY / SOURCE_SCOPE / ACCESS_LIMITED**。执行 `tasks/launch-20261021/helper_bruno_joint_analytic_originals.md`，接续已完成的 `N_fixed_analytic_inner_extension_sources_20261021.md`。

**本轮没有取得三篇被引原论文的可读全文，因而没有新增“原定理／原证明已核”的信用。** 新增可用结果是准确书目绑定、1996 年正式题名校正、两个机构预印本入口，以及对已有作者章节的逐页范围复核。FC 的预定深度、统一解析宽度、全形状范数界仍为 **MISSING／未核实**；访问失败不是数学反证，也不能说明原证明中没有相应估计。

**三篇原文的身份与证据层次。** 下表把原文未读项留空，不用后来的章节代填原定理编号。

| 原文及一手入口 | 已能核实的维数／问题 | 本轮原文读取与待核范围 |
|---|---|---|
| O. P. Bruno, F. Reitich, *Solution of a boundary value problem for the Helmholtz equation via variation of the boundary into the complex domain*, Proc. Roy. Soc. Edinburgh Sect. A **122**(3–4) (1992), 317–340，DOI [10.1017/S0308210500021132](https://doi.org/10.1017/S0308210500021132)；[Caltech 记录](https://authors.library.caltech.edu/records/9j29f-k9s09) | 出版社作者 synopsis：二维准周期 Helmholtz 透射问题，周期材料界面；采用表面势，在空间变量和界面高度参数的全纯函数空间中处理积分算子可逆性。 | **原文未读。** Cambridge 的 PDF 入口仍只给摘要／访问页，Caltech 无文件；新找到的 [Minnesota 机构入口](https://purl.umn.edu/4946) 被 WAF 拦截。原解析范数、允许的频率条件、空间域、宽度选择顺序、形状族统一常数、定理编号及证明页均未核实。不能由摘要将透射定理直接当作本项目的三维声软 FC。 |
| O. P. Bruno, P. Laurence, *Existence of three-dimensional toroidal MHD equilibria with nonconstant pressure*, Comm. Pure Appl. Math. **49**(7) (1996), 717–764，DOI [10.1002/(SICI)1097-0312(199607)49:7&lt;717::AID-CPA3&gt;3.0.CO;2-C](https://doi.org/10.1002/%28SICI%291097-0312%28199607%2949%3A7%3C717%3A%3AAID-CPA3%3E3.0.CO%3B2-C)；[Caltech 记录](https://authors.library.caltech.edu/records/hv51p-nyg34) | 出版社摘要：三维无对称环形域中、接近轴对称的 MHD 平衡，非恒定压力及有限多个压力跳跃。它的物理问题不是同一单位平面波声软散射。 | **原文未读。** Wiley PDF 返回 403；Caltech 无文件；索引指向的 [Minnesota 入口](https://purl.umn.edu/2919) 也返回 WAF 页面。其被 2001 章节调用的三维联合解析性中间结果、方程／边界条件、解析空间、majorant 或空间尺度方法、定理编号和证明页均未核实。不能因主标题为 MHD 而排除其方法价值。 |
| O. P. Bruno, F. Reitich, *Boundary-variation solutions for bounded-obstacle scattering problems in three dimensions*, J. Acoust. Soc. Am. **104**(5) (1998), 2579–2583，DOI [10.1121/1.423840](https://doi.org/10.1121/1.423840)；[出版社入口](https://pubs.aip.org/jasa/article/104/5/2579/560136/Boundary-variation-solutions-for-bounded-obstacle) | 出版社存入 Crossref 的作者摘要确认：三维有界障碍声学散射的边界扰动数值方法。 | **原文未读。** 复用上轮 AIP PDF／DOI 的 403 记录，本轮出版社网页不可取得；Caltech 精确 DOI 检索无记录，版本索引未给额外全文入口。没有核准其具体边界条件、入射归一化、全模估计、内延拓域、解析范数或定理编号。摘要和篇幅不能证明它有或没有 FC 所需定量论证。 |

1996 身份特别说明：已保存的 2001 章节参考文献 [6]（p.105）写作 *On the MHD equations in a three-dimensional toroidal geometry*；作者自己的[公开书目](https://www.its.caltech.edu/~obruno/bruno_publications.pdf)也沿用该写法。相同作者、期刊、卷与 717–764 页对应上表的 Wiley 正式题名。报告应同时保存这两个题名，不能因此误找成另一篇论文。Minnesota 两条入口来自公开版本索引，只作追索线索；因入口正文未取得，不声称已核对预印本与出版版的逐字一致性。

**已读作者章节到底支付到哪里。** Bruno–Reitich, *High-Order Boundary Perturbation Methods* (2001), pp.71–109，[作者库 PDF](https://authors.library.caltech.edu/records/196pb-vvv90/files/1.9780898717594.ch3.pdf?download=1)，本地 `literature/papers/Bruno_Reitich_2001_High_Order_Boundary_Perturbation.{pdf,txt}`。本轮复核的是已有提取，未重复下载或提取。

- p.73、pp.78–79，§3.3.1、式 (3.12)–(3.13)：对联合解析的界面参数化 \(H(s,\delta)\)，作者说明原空间点的场 \(v(x,\delta)\) 在离界面处联合解析，解析移动壁点的场值对参数解析；相关延拓结果允许在移动壁上合法求导。这里确实讨论**原坐标物理场**，不能改称“仅拉回场的参数解析性”。证明归到 [7]、[6]，本章没有展开那两篇的承重证明。
- pp.76–77，§3.2.2：足够小解析扰动下的边界 Rayleigh 收敛已是作者明确报告的结果。pp.80–82 的全阶 FE 递推采用原坐标中满足齐次 Helmholtz 方程和辐射条件的系数。
- p.81，式 (3.19) 的来源是二维完导体周期壁上的实际数据 \(u(x_1,\delta f(x_1),\delta)=-e^{i\alpha x_1-i\gamma\delta f(x_1)}\)。这说明扰动壁上的同一入射必须随壁求值，不能冻结成平壁数据。它不是三维 \(Q_\sigma\) 解算子的估计。
- pp.84–86，§3.4：Padé／保角续算针对复形状参数 \(\delta\)；该参数圆盘不能被当作空间向内延拓半径。

**与固定 FC 量词的比较是本卡的应用判断。** 局部联合解析性及跨壁延拓结果，在它们实际成立的设置中可提供局部延拓 germ／collar。仅凭本轮可读章节，不能选择任意预定的深内半径 \(\rho<a/2\)，也不能取得覆盖全部角方向、在全部小 \(f\) 之前固定的单值复管。尤其要分别核准：

| FC 要求 | 本轮可以确认的支付状态 |
|---|---|
| 先固定有限 \(Q_\sigma\) 和它的 sup 范数，再对整个小球内全部形状统一 | 章节按固定解析参数族陈述；未读到 \(Q_\sigma\) Banach 球上的统一半径／常数。把每条 \(\delta f\) 直线的解析性升级到这个球需要另核。 |
| 先固定完整 \(\rho\leq \lvert x-c\rvert\leq L\) 及 \(T_\tau\)，再允许形变 | 没有核到规定深度的定理。跨壁 collar 与边界 Rayleigh 收敛均不能直接替代这个量词。此处不声称原论文最多只能证明 collar。 |
| 实际同一 \(p\) 的齐次延拓，保持原幅度，并在整个管上趋于球延拓 | 原坐标 FE 的性质和二维实际载荷已明确；三维完整解的该域／该范数结论未核。物理零延拓或拉回外壳不能支付。 |
| 全部高角模向内放大后的可和界 | 没有取得相应输出估计。上一张卡中实际外球系数面对 \((b/\rho)^{\ell+1}\) 及复角增长的记账接口仍适用；逐模连续或有限阶范数并不填补它。 |

因此，**本轮没有可交给 a21 直接套用的“第某定理、某页证明”FC 来源**；也没有证据宣称三篇原文不存在 majorant／解析空间尺度方法。1992 的全纯表面势框架和 1996 被引用的三维扩展仍是精确的待核技术入口，不是被排除的路线。此次没有展开 FC 新证明。

**已支付部分与任务分界。** a21 可复用上一卡核准的原载荷依赖、原坐标 FE 与 TFE 的区别，以及本卡明确保留的联合解析性正面内容，不必再次调查“是否只有参数解析”。按当前任务提供的历史范围，C137 支付原 \(p\) 的完整外逆／外载荷，C139 支付精确球延拓；本轮没有重读或修改这些历史证明，也没有把它们升级成近球内延拓稳定性。未读 a21 或 stage11r2b23 活跃稿，未研究后者的条件第二壁消费者。

**实际阅读／访问账本。**

| 对象 | 本轮实际读取，或明确失败状态 |
|---|---|
| 任务与约束 | 指定 helper 任务、固定 `PROBLEM.md`、`GUIDANCE.md`、`N_FIXED_ANALYTIC_INNER_EXTENSION_PROBE.md` 及本人已完成来源卡全文；`OPERATOR.md` 用于当前语言／启动约束，不据旧阶段安排做任何运行操作；`prior-work/SKILL.md` 全文，按本任务缩为来源核查。 |
| 2001 章节 | 保存 TXT 的 100–170、300–455、455–740、780–880、1914–1985 行已实际读取；包含 p.73 联合解析性说明、pp.76–82 相关机制／递推、pp.84–86 参数续算、p.105 的 [6]/[7]/[13]。不称整章通读；此轮没有新增页图阅读。 |
| 1992 | Cambridge 作者 synopsis、Caltech 元数据及此前访问记录；**论文正文 0 页**。新索引文件 `Bruno_Reitich_1992_openalex_locations_20261021.json`、`Bruno_Reitich_1992_s2_metadata_20261021.json` 仅作版本入口记录。Minnesota purl 正常跳转及标准 HTTPS 入口均返回 403；保存文件是 HTML，不是 PDF。 |
| 1996 | Wiley 题名／作者／卷页／摘要、Caltech 精确题名查询、作者书目的对应条目；**论文正文 0 页**。`Bruno_Laurence_1996_caltech_search.json`、`Bruno_Laurence_1996_openalex_locations_20261021.json` 为元数据；`Bruno_Laurence_1996_publisher_access.html`、`Bruno_Laurence_1996_umn_record_20261021.html` 为访问失败记录。 |
| 1998 | 复用 `Bruno_Reitich_1998_crossref.json`，实际读 title／abstract／DOI／卷页及 PDF 链接；**论文正文 0 页**。新增精确 DOI 查询及版本入口 JSON；ADS 文献网关返回 404，并非原文。 |
| 其他入口筛查 | Bruno 官方主页／旧公开书目可读，但没有取得三篇正文链接；Reitich 主页 403；SciSpace 两个题名页 429 后未重试，也未把其摘要或搜索片段作为数学依据。CORE、机构预印本及原题名／别名检索没有取得额外可读原文。IMA #840 只在另一文献的检索片段中出现，故不算原件身份或内容已核；尝试的旧 IMA 地址不可取得。 |

复用章节的读取版本绑定：

```text
478d33bf0386e85cf084d96ccd8d2508f4e8cf0095038ef7a5c26ac4e8c31f61  Bruno_Reitich_2001_High_Order_Boundary_Perturbation.pdf
e89a88c234c652111c45596054d60e86136863720e7a6265705ac8c570014ed1  Bruno_Reitich_2001_High_Order_Boundary_Perturbation.txt
```

本轮无新原论文 PDF 下载成功；没有把 HTML 改名为 PDF。所有外部查询仅含公开作者、题名、DOI、卷页及一般数学术语，没有上传 FC 私有任务／证明。新增文件只在指定 note 与 `literature/papers/` 中；未绕过访问控制、联系作者、提交 fact／gate、改 Goal／演员／模型／账户、读工人私有记忆、写根策略记录或运行数学计算。这是一次已自然收束的有限来源调查，不是文献穷尽声明或 FC 完成声明。
