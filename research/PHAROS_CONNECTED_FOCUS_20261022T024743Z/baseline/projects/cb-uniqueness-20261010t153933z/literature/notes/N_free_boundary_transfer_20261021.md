# N：非散射自由边界机制的转移审计

2026-10-21 · ADVICE_ONLY · UNIQUENESS_ONLY。本文是来源／架构判断，不是新增事实。

**结论：本次没有得到对原 N 或 C135 order-zero 兼容空间的新限制，也没有成熟的新 worker 命题。** 障碍是源类型及实际非退化性，不能仅归因于复入射。期刊的 [2022-03-04 更新说明](https://link.springer.com/article/10.1007/s40687-021-00294-z#change-history)仅补加开放获取资助说明；所读正则性定理及证明接口未见数学更正。

保持先固定的 $k>0,d$、单位 $p=e^{ikd\cdot x}$ 及任意原严格嵌套 CB 对，令
\[
 L_k=\Delta+k^2,\quad \Omega=D_+\setminus\overline D_-,\quad
 E=\ker(-\Delta^D_\Omega-k^2)\subset H^1_0(\Omega;\mathbb C),
 \qquad(q_e,r_e)=(\partial_{\nu_-}e,\partial_{\nu_+}e).
\]
两法向从材料指向流体；保留全 $E$ 及同一 $e$ 的两源。原 N 排除的是 $\exists e\in E:S_+r_e=p$ 于整个 $D_+$，并非某一障碍对真空零散射。

以 $A\Subset B$ 表示文献介质及包围域，完整假设、结论和证明位置见 source notes。

| 已有机制 | 承重输入 | 原两壁的接口 |
|---|---|---|
| SS Thms.1.4–1.5：正则／薄化二择 | solid $A$；实有界 Dini $h$；$u_h,u_0\in H^1(B)$ 满足 $L_ku_h=-h\chi_Au_h,L_ku_0=0$，$w=u_h-u_0\in H^2_0(B)$；考察点 $hu_0\ne0$ | 原零延拓有法向跳跃；壳的补集还有内、外两支。局部化可绕过后一差别，不能消除面源 |
| SS Thm.1.6(2)：一阶退化补救 | $h\in C^{1,1}$，整片边界上 $u_0=0,\lvert\nabla u_0\rvert>0,\lvert h\rvert>0$；微分后仍无面项 | X 交线的实际梯度为零 |
| CV Thm.2.3 | Lipschitz 介质、正实 $n\in L^\infty$，局部 $C^{m,\mu}\cap C^{1,1}$ 或解析；固定 $k$、$(n-1)v(x_0)\ne0$、零 Cauchy 缺陷 | 体势 Hessian 跳差控制、局部定号及边界提升仍依赖介质方程，没有 sound-soft 双壁接口 |

二择中的“厚度”是补集在球内最小平行夹层宽度除以半径，不是一个源能量。Dini 情形下，厚度极限上确界为正才给 $C^1$，另一支是厚度趋零；Lipschitz／更光滑／解析的 contrast 分别提高正则支的结论。原光滑墙本来就有外侧厚度；即使支付方程转移，这个几何二择仍不排除它们，也未限制两场之间的独立性。

SS 的链条是：零 Cauchy 数据允许 $H^2$ 零延拓，连通外部的唯一延续使缺陷消失于 $A^c$，继而
\[
 L_kw=-hu_h\chi_A,\qquad
 \Delta w=f\chi_A,\quad f=-hu_h-k^2w.
\]
**边界匹配 $u_h=u_0$** 才保证实际 $f(x_0)\ne0$，并识别局部 $A=\operatorname{int}\operatorname{supp}w$。随后调用 no-sign obstacle 正则性、二次 blow-up 和高阶理论。不预设 $w\ge0$，而是把非零实右端局部换成正号。实系数下可对既定复场局部取非零实／虚分量，无须另选物理入射；复 contrast 没有同一约化。

这个局部取分量也不提供整张墙上为正的同一个实场。原两障碍的共同远场一般并不为零；若比较时把内障碍实际场当作背景，它在外墙仍为零。把背景悄悄换回永不为零的 $p$，会丢失需要比较的完整散射修正，不能用来支付实际右端条件。

原壳沿用的完整源账本是
\[
 V=\mathbf1_\Omega e,\qquad
 L_kV=q_e\delta_{\Gamma_-}-r_e\delta_{\Gamma_+}.
\]
这与原生事实 4cd51a75ed22d09d 第6项相符。面测度不能写成有界体密度。**首缺箭头是从同一相关两源得到适用上述定理、无遗漏源项的自由边界方程。** 保留同一 $V$ 却删尽面源，会在分离双壁上强迫两密度消失、$e=0$：对物理匹配列，这已足以关闭 N；对所有兼容列还强于 C135 秩一目标。另加提升修正则须另外控制其全部体源和边界负担，不能冒充较弱且已支付的桥。

提升还可能改变支撑及被识别的自由边界；故仅证明某个修正后函数满足正则性定理，仍欠它到原两壁、完整相关源及目标角分布的返回箭头。本文没有把“所有可能转移都等价 N”当作结论；准确结论只是：自然零延拓不满足前件，直接消面源的版本已强到排除原匹配，而其它修复尚无独立输入。

平方化也没有自动出口。$\mathbf1_\Omega|e|^2$ 对应的 Laplace 体右端为 $2(|\nabla e|^2-k^2|e|^2)\chi_\Omega$，墙上退化取决于真实 $q_e,r_e$。非退化处的局部正则性不排除已为 $C^\infty$ 的原墙；解析提升还需解析输入，解析墙也不被排除。C135 只对内部 germ 确有 tempered entire 延拓者讨论 $\alpha=a\delta_d+b\delta_{-d}+h$、$h$ 平滑。上述局部结论没有给同一兼容空间两列的原子秩／临界 Gram 上界；外侧出射分支也不能替内部延拓支付尾部。

平方式在这里仅核对源类型，不作为新提交命题。单个正量抹去的相位关系若用交叉双线性量恢复，右端的定号也不能继承。论文没有给这些相关双线性源统一的估计，因而尚无区别于 C135 或旧相位行的可检验消费者。

X 的退化已有事实支撑：2c98210dc59fde04 第4项在暴露横截曲线上给共同单侧 $U_j=0,\nabla U_j=0,q_j=0$。因此 $p\ne0$ 不能替换总场或梯度非零，按实际场形成的平方源也在此退化。SS 的微分补救要求整片简单零边界，不覆盖这种曲线退化；两原光滑墙拼出的角也不是现成的非退化体介质。

存在性章节选择边界为正的实 $u_0$，再延拓总场并选择 contrast；其全空间正入射构造还用非共振和 Runge。正则性定理自身没有这项非共振要求，也不提供全空间尾估计。两者均不能更换固定平面、删除壳核或引用未经证明的无穷 contrast 极限。旧 N07 的 Green／相位行不补这些前件。带完整面源、退化右端的理论仍只是未筛选线索，**本次不生成通用化引理或新路线**。

**对应 source notes**

- [Salo–Shahgholian：版本、完整假设及证明输入](2106.15154.md)。
- [Cakoni–Vogelius：仅 §2.3 的体源机制与边界](2602.06250.md)。

**完整实际阅读清单**

以下本地路径相对于本项目根目录；旧来源／GM advice 不升级为事实。

1. 约束：`PROBLEM.md`、当前 `expert_guidance/GUIDANCE.md`、本次 `tasks/launch-20261021/helper_n_free_boundary.md` 全文；`OPERATOR.md` 当前启动段、偏好及可见历史段（长输出截断，不计全文）；`materials/launch-20261021/START_HERE.md` 与 `materials/rethlas-history-20261021/START_HERE.md` 全文。技能 `/home/ddd/src/Pharos/agents/skills/main/math/prior-work/SKILL.md` 全文，仅采用来源核验／笔记规范。
2. 去重及原接口：`literature/SURVEY.md` 可见全部综述正文和 2026-10-21 增补；`literature/notes/N_critical_angular_growth_20261021.md` 全文；`control/launch-20261021/N_HISTORY_AUDIT.md` 开头原域／源接口、C135 候选及所示阅读清单，另明确重读第1–48、96–132行；`control/launch-20261021/X_HISTORY_AUDIT.md` 第1–100行。`materials/task_packet/RESEARCH_REVIEW.md` 本轮长输出中可见的原壁／N/X源接口，`SOURCE_MAP.json` 只读索引可见片段；均不称全文。没有重读 C136–C158、历史构造正文或 worker-local memory。
3. GM：显式 project 参数调用报错；改用本会话默认项目绑定后成功。检索 Salo／Shahgholian／Cakoni／Vogelius／free boundary、精确 arXiv id，以及 C135／order-zero／N07／Wronskian／squared source。完整 `gm_get` 读 `e4c48603757e7d0a`、`7caf6ab3327c08cd`；N07 只读搜索返回 `57d91089a982b89e` 的完整 claim／短 evidence。未把 BM25 噪声结果当文献依据。
4. 原生事实：`fact_get(with_proof:false)` 读取 `4cd51a75ed22d09d`（承重为定义和第6项完整面源），`2c98210dc59fde04`（承重为第4项共同单侧 jets、梯度／法向源消失）；未读其 proof、未重新验证。
5. SS arXiv v1：`literature/papers/2106.15154v1.pdf/.txt`，pp.1–6 定义、Thms.1.1–1.6、§1.3；pp.7–8 的散射到实分量约化；pp.11–12 Prop.3.3、3.4 及 Prop.3.3 证明起始；pp.14–15 §4 完整（其中尖点实例仅为识别章节范围）；参考文献相关条目。没有读完整 Runge 证明或展开构造研究。
6. SS 作者 Sep15 修订稿：通过原公开 URL 的 web PDF 提取核读 pp.3–6 的正则性陈述与 §1.3、pp.14–15 的 §4 及相关引用；其余被工具附带展示的 Runge 尾段不作为独立已读证明。shell 下载多次 TLS 失败，**未伪造或保存空 PDF**。已保存有明确标记的选段回读 `literature/papers/2106.15154_author_Sep15_revision_web_readback.txt`，不是全文 txt。
7. SS 2022 corrected 发表 PDF：`literature/papers/2106.15154_published_corrected_2022.pdf/.txt`，pp.5–9 的 Thms.1.4–1.6、§§1.3–1.4；pp.9–11 的 Thm.2.1、Lemma2.3 与两者完整证明、Thm.2.2 陈述及证明起始；pp.16–17 的 §4 完整、Funding、相应引用。另实际查看本地渲染第5、6、17页，确认文本提取丢失的“不等于”及闭包符号；图片同存 papers。网页截图工具失败不算已读截图。
8. CV 作者稿：`literature/papers/Cakoni_Vogelius_Transmission_Eigenvalues_Nonscattering_author.pdf/.txt`，pp.1–3 模型定义／非散射含义，p.5 (14)–(18)，pp.11–15 §2.3、Thm.2.3、Lemma2.1、Prop.2.4、Remarks2.1–2.2、Cor.2.1、§2.3.1 开头；References [17]–[18]。其余谱论、解析几何及各向异性证明未读，未追加第三篇沿引文阅读。
9. 公开版本核验：两篇 arXiv abs 的版本历史；SS DOI 页面 Change history 及最新 PDF 首页／Funding；CV Rutgers 作者目录与机构发表记录。公开搜索使用两篇题名、correction／erratum 和 `non-scattering sound-soft free boundary surface source`；没有找到可直接接到原双壁的新来源，非“领域不存在”的断言。搜索中的聚合网站／ResearchGate 命中未作为数学依据。SS 所引 ALS13、CS04、AS19、KN77 以及 CV 所引 2023 原论文仅按本次读到的引文接口记录，未取得／审读其原证明。

本次只新增指定笔记及 papers 来源文件；没有数学计算、actor、fact_submit、全局记忆写入或 ROUTES／SURVEY／检查点修改。任务自然结束，由 main 决定后续角色。
