# N：临界角正则性与全空间增长的有界文献审计

2026-10-21 · ADVICE_ONLY · UNIQUENESS_ONLY。以下正文为可转移性判断；详细来源笔记和实际阅读清单附后。

**结论：精确理论覆盖临界 \(s=1\)，却没有提供独立的“双原墙 \(\Rightarrow\det G_L=o(\log^2L)\)”输入。** 新增的是可靠范数接口；原来未付的角正则性仍对应未付的全空间尾估计，一般 N 的障碍没有因此缩小。

保持预固定 \(k,d\)、固定原对、完整复壳核 \(E\)，每个 \(e\) 的 \(q_e/r_e\) 始终相关。只有 \(g_e=(S_+r_e)|_{D_+}\) 确有 entire tempered 延拓时才进入 \(E_{\rm ent}\)。C135 §3 的时间反演完整保留
\[
 T\alpha=C\alpha-\frac{ik}{8\pi^2}CF_\alpha,\qquad
 C\alpha(\omega)=\overline{\alpha(-\omega)}.
\]
平滑散射修正须完整保留；Gram 问题始终针对同一原对的两个固定兼容角分布。

[A：2004.01508v1](https://arxiv.org/abs/2004.01508v1)（2020-04-03）Corollary 1.11，p.7、证明 p.17，只刻画“存在某个增长指数”。其前件为全空间 Helmholtz 解；条件是某个 \(a\ge0\) 下
\(\sup_R R^{-1}\int_{B_R}|u|^2(1+|x|^2)^{-a}<\infty\)。
Proposition 1.10 的逆向只得 \(H^{-\beta}\)，\(\beta>a+\tfrac12\)，不能拿来支付临界正则性。已读证明用球谐/Bessel 逐层估计，最后对负 Sobolev 指数取并集；这与 C135 §2 的表示类型重合。

真正精确的是 A 的 Theorem 1.2（p.4、证明 p.9）：球面算子 \(\mathcal L^t=(I+\sqrt{-\Delta_S})^t\) 与 extension 交换，再还原到基准 Herglotz 范数。直接取 \(t=-1\)，得到
\[
 \alpha\in H^{-1}(S^2)
 \iff \int_{\mathbb R^3}|H\alpha(x)|^2\langle x\rangle^{-3}dx<\infty
\]
（先作固定 \(k\) 与指数符号换算）。Theorem 1.8（p.6、证明 pp.14–15）以 Poisson 积分产生 beta 乘子，亦直接覆盖 \(s=1\)，但必须保留其球面平滑算子 \(K_s\)。

[B：1605.06681 发表版](https://link.springer.com/article/10.1007/s00020-016-2331-0)，IEOT 86 (2016)，Theorem 6.5，p.424（v1 pp.14–15），用 (6.1) 的物理加权空间：
\[
 \|\!u\!\|_{\mathcal H_t}^{\,2}=\int(1+|x|)^{2t}|u|^2,\qquad
 H^{-s}(S^2)\longleftrightarrow\mathcal H_{-s-1/2},\quad s>0.
\]
故 \(s=1\) 确在范围内。此文仅引用 Agmon Thm.6.2；原篇访问 403，未读其证明。已读 Lemma 6.6 的平滑密度—加权收敛—紧域收敛机制，并用 A 的已读证明核对端点。两文对固定参数的范数等价常数独立于输入；固定物理权下可依赖 \(k\)。没有原墙范数到该全空间范数的统一界。原子在每个 \(s>1\) 属 \(H^{-s}\)，却不属 \(H^{-1}\)，不能取极限补上。

与 C135 对照：CHECKPOINT_003 已保留投影后的 germ 修正，既未保证 entire continuation，也未保原子类；005 的双墙配对只是同一光学式，不能变成正 Gram 上界；006/008 的有界增长和远区非零不消灭内部相位周期；007 的频移仍带未测外壁缺陷。特别是 \(S_+r_e\) 的外侧出射衰减属于另一分支，不能替内部 germ 的 entire extension 支付无限远尾部。完整本征函数的紧域光滑性、有限维性均不改变这一点。002 已警示不能普遍索要无原子性；004 的一阶 delta 诊断也不否定 order-zero 候选。

精确刻画还不能把两个不同的要求合并。若要求每个兼容场的临界全空间范数有限，就要求每个角密度都没有该类原子，强于原来的秩一候选；CHECKPOINT_002 的历史诊断已经说明不能普遍这样要求。现存目标允许非零原子列，只试图限制同一原对上两列的独立性。标量范数的双向估计没有生成这种列间限制，有限阶截断后范数可比也不自行给出行列式小量。

常数的两种“统一”也须分开：对固定参数，文献中的 extension 范数等价可用于所有合法输入；但这不意味着实际原墙数据已经统一控制了那些输入的临界范数。C135 §4 只为两个固定平滑修正给出余项常数。CHECKPOINT_003 的修正随序列改变，不能先用紧域误差趋零，再把另一个角截断极限的余项当成同一个常数。这里没有从文献获得交换这两个极限的依据。

完整本征空间的有限维性也只能在值域归属已经证明后比较范数，不能先确定所有 entire 延拓落在临界加权空间。文献处理的是给定全空间解及其增长；原问题给的是有界壳上的同源双墙关系。把两者连接起来需要额外的实际源估计，不能用椭圆局部正则性补写。本文保留这项前件，不把一般整个解的性质误套到只在材料内定义的势函数，也不把两个完整墙面的共同来源拆成自由密度。

**没有成熟的新增 worker 命题。** 若只把“固定兼容两列的临界 Gram 小 \(o\)”换成等价增长要求，仍是 C135 §§4/6 的原未证箭头。两文没有给出从相关双墙源推出该要求的独立估计；不重算 Gram 首项，不据此建议新增长路线的持续份额。


**各 source note**

- [2004.01508：版本、精确空间、证明机制与常数](2004.01508.md)。
- [1605.06681：v1/发表版对照及 Agmon 引用边界](1605.06681.md)。

**完整实际阅读清单与来源路径**

以下项目路径均相对 /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z。清单区分全文、选段、书目和未取得原件，不把历史 advice 当 fact。

1. **当前约束：** PROBLEM.md、OPERATOR.md、expert_guidance/GUIDANCE.md 全文；materials/launch-20261021/START_HERE.md、materials/rethlas-history-20261021/START_HERE.md 全文；tasks/launch-20261021/helper_n_critical_literature.md 全文。方法文件 /home/ddd/src/Pharos/agents/skills/main/math/prior-work/SKILL.md 全文；只采用来源核验与 source-note 形式，没有执行其分配或状态写入流程。
2. **既有本地综合：** control/launch-20261021/N_HISTORY_AUDIT.md 的物理入口、承重事实范围表、C135 条目、order-zero 候选及阅读清单相关段；本轮明确重读第 96–233 行，其中候选在 105–128 行。首轮长输出被截断，未把 C136–C158 全部正文算作本轮新读。literature/notes/N_literature_report.md 第 1–52 行；literature/SURVEY.md 的 exact-id 检索及第 54–72 行相关段（其中新线索登记由 main 写入，本助手未改）。checkpoints/cb-uniqueness-20261010t153933z_2610211034.md 第 90–123 行及全文检索命中的相关路线/结尾段。materials/task_packet/RESEARCH_REVIEW.md 的可见 §§1–5；SOURCE_MAP.json 仅来源索引可见片段，合并长输出截断，未称全文阅读。
3. **global memory：** 先以两个 arXiv id、题名机制和 C135/Gram 关键词搜索；显式 project 参数调用报错后，使用本会话默认项目绑定成功。gm_get 完整读 82896a66ac8dbab5（旧 N 文献来源）及 7caf6ab3327c08cd（本轮前次历史审计的 main 摘要）。前者没有精确新来源；1605.06681 的精确搜索为空。未改 global memory，本轮无 fact_get 或 fact_submit。
4. **A 正文：** literature/papers/2004.01508v1.pdf 与同名 .txt；pp.1–4 定义和 Theorem 1.2；p.6 负阶段落至 p.9；pp.13–20 的负阶证明、Propositions 1.9–1.10、Corollary 1.11、Appendix；pp.20–21 References。文本只提取一次。正阶 square-function 证明未读。网页截图请求失败，不计作图像已读。
5. **B 正文：** literature/papers/1605.06681v1.pdf/.txt，pp.14–15 的相关 §6、完整 Lemma 6.6 证明，p.25 References [1]–[8]；literature/papers/1605.06681_published_2016.pdf/.txt，首页及 pp.423–425 对应部分。未读其余完整 Toeplitz 证明。
6. **版本/引用核验：** 两个 arXiv abs 的 submission history；Cambridge DOI/文章页；Springer DOI/文章页；Chalmers 245988 发表记录与作者公开发表目录的对应条目；UCM 发表记录。Agmon 的 HUJI 作者/出版记录、Crossref DOI 数据，只有书目信息。Cambridge PDF URL 返回 HTML，保存在 literature/papers/2004.01508_published_download_response.html；A 发表全文未取得。Agmon 1999 原文未取得，不能算已读。公开搜索还用两 id + erratum/corrigendum/Correction；未找到匹配的勘误，不作不存在声明。其他搜索命中只作检索噪声，未作数学来源。

C135 的全部下列原件均从本项目镜像 materials/rethlas-history-20261021/repository.git，以固定提交 **3de7b9a1c6c6122a311a12768fd0a25bb47a7029** 的 git show 读取。共同原路径前缀为：

research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_135/publication/archives/final_002/files/math/

“该提交 : 上述前缀 + 以下文件名”即完整不可混同的源定位：

| 文件 | 实际读取 | 本轮对照用途 |
|---|---|---|
| STATEMENT.md | 全文 | 原 pair、全 E、E_ent/K/K_d、order-zero 候选及历史接受范围 |
| PROOF.md | 全文，承重为 §§1–4、6；§5 为已有构造/失败目录 | 相关 q/r、内部/外部层势分支、时反演修正、临界 Gram 仅校准 |
| CHECKPOINT_001.md | 全文 | 全两墙桥及有限维/光滑性不付角正则性的原缺口 |
| CHECKPOINT_002.md | 全文 | 已存 balanced-atom 诊断及非辐射/局部公式的适用界限；未另作构造 |
| CHECKPOINT_003.md | 全文 | 固定几何上的紧域近核、全 E 投影和完整 germ 修正；不保 E_ent/原子 |
| CHECKPOINT_004.md | 全文 | 已存 order-one 两墙诊断的准确阶数；不扩为 order-zero 否定 |
| CHECKPOINT_005.md | 全文 | 完整两场光学式和两墙重复性，未出现正原子行列式控制 |
| CHECKPOINT_006.md | 全文 | 相位周期必要条件与其不提供所需 regular arc/coset 的界限 |
| CHECKPOINT_007.md | 全文 | 保持固定原频率、完整 E 与非零频移缺陷 |
| CHECKPOINT_008.md | 全文 | 有界 order-zero 场的逻辑边界、返回原两墙源条件 |
| CONTRIBUTION_CORRECTION_001.md | 全文 | phase/current 的旧来源及 packet001 真实接受范围；不重计结果 |

未读 PROOF_PACKET_001.md 或其 verifier 原件；这里只读其在上述 statement/checkpoints 中的准确范围，未重新认证历史构造。没有启动/停止 actor、做数学计算、修改 ROUTES/SURVEY/项目检查点、访问 worker-local memory 或其他项目。新增写入只在本项目 literature/papers/ 与本次三份 literature/notes/；本次任务至此结束。
