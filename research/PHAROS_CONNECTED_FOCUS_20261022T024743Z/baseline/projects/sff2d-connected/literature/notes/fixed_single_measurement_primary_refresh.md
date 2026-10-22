# 固定单入射文献刷新：曲率源估计、人工测试域与 Green 函数提升

sub1；同一 native home 的有界咨询任务。检索／回读日期：2026-10-21 UTC；完成时依据为当前 [PROBLEM](../../PROBLEM.md)、[GUIDANCE](../../expert_guidance/GUIDANCE.md) 与 [本任务](../../tasks/helper_fixed_single_measurement_primary_refresh_20261021.md)。本文是文献与接口审读，不是新增事实、验证结论或派工。

**本轮推荐的新工人探针为 0。** 实读三类机制，其中两类提供有用的定量局部工具；第三类直接声称固定单入射的一般唯一性，但所读证明没有建立其关键提升步骤。没有把多边形唯一性、可设计入射或完整 Green 数据重新列作原题新路线。这个结论只覆盖下述检索和已读证明，不宣称不存在其他方法。

20:30 UTC 发布的新方向已回读：原题反例构造与唯一性证明各半，原物理反例构造的 human-closed 禁令已被取代。任务文件中的旧禁令按历史理解；原数学类别和数据不变。本次仍完成原有界文献交付，不接管 main 的分工，也没有做反例构造。

## 原题接口和本轮增量

本次先完整回读 [SURVEY](../SURVEY.md)、[完整源架构审计](global_source_architecture_1845.md) 和 [实际源之后的审计](post_source_original_goal_audit.md)，包括后者的 f5 验收补记；再查现有笔记避免重复。R001–R017、C093–C095 的比较使用 [平面覆盖表](planar_positive_history_coverage.md)、[R017 接口表](history_r017_interfaces.md)、[C093–C095 接口表](c093_c095_positive_interfaces.md) 的相关机制条目，没有冒称重读全部历史原件。

原生 `62d3bf00a06845a8` 的完整陈述本次经 `fact_get` 回读：一般假想等数据原对已经接到完整实际源、原选定分量／普适盘和有限端点；其两张 Mixed 面仍有正质量，两个 Green 均值仍严格为正。45 的无奇异坐标对数损失经该陈述和前轮审计接续，不重新计作本轮进展。2c/209/f5 的实际源构造保留其解析、严格凸、正曲率参考族及高频范围；本文没有把它们扩大到任意原对，也没有重新审计 W 的实时状态。

沿用上述源审计的记号：法向由材料指向流体，\(q_i=\partial_{\nu_i}U_i\)，\(V_i=S_{\Gamma_i}q_i\)。完整层势在材料内为 \(p\)，在流体内为 \(-s_i\)。因此

\[
W=V_2-V_1=\widetilde U_1-\widetilde U_2,\qquad
(\Delta+k^2)W=q_1\,ds_{\Gamma_1}-q_2\,ds_{\Gamma_2}.
\]

这里 \(\widetilde U_i\) 是将实际总场在自己的材料内置零。等远场只使 \(W\) 在共同无界外域为零；隐藏共同流体及两张完整壁不能丢掉。若 \(\overline D_1\subset D_2\) 严格嵌套，\(W\) 在环域上就是内障碍的实际总场 \(U_1\)。这是已有接口的复述，不是本报告的新证明。

同一完整远场合法给出该原入射在共同无界外域的场及外包圆上的完整 Cauchy 对。下列筛查均保留这一点。新增局部约束须作用于上述实际 \(q_i\)，而非自由选择的密度、其他入射或假定已知的所有点源响应。

## 1. 高曲率处的非辐射源估计

**原文与数据。** Blåsten–Liu，*Scattering by curvatures, radiationless sources, transmission eigenfunctions and inverse scattering problems*，[arXiv:1808.01425v3](https://arxiv.org/abs/1808.01425v3)，2021-03-21。承重部分是 Definition 3.1、Theorem 3.6／Corollary 3.7，以及 Lemmas 3.10–3.12、Propositions 3.16／3.18。基本未知量是体源 \(\chi_\Omega\varphi\)，\(\varphi\in C^\alpha(\overline\Omega)\)，不是声软壁；频率可以是任意给定 \(k>0\)，数据是该源的全远场。

**非平凡步骤。** 对从无穷可达的 admissible \(K\)-curvature 点，以抛物面夹逼局部支撑，使用调和指数测试函数的复 Gaussian 积分，保留人工帽边界、\(k^2w\) 和 Hölder 余项，再平衡指数参数与曲率。其非辐射约束可概括为

\[
\frac{|\varphi(p)|}{\max\{1,\|\varphi\|_{C^\alpha}\}}
\lesssim (\log K)^{(n+3)/2}K^{-\min(\alpha,\mu)/2}.
\]

常数依赖固定频率、支撑直径及局部几何参数。admissibility 还包括受控的三阶局部图、上下抛物面曲率及其差，不是仅在一点知道曲率数值。证明中的 CGO／指数函数是测试函数，没有增加实测入射。局部源估计本身不要求小频率；不能据此把后文带强度／尺度条件的逆形状结论也读成无条件定理。

**可转移的子步骤。** Lemma 3.11 的完整帽域 Green 恒等式、Lemma 3.12 的 Gaussian 主项和 Proposition 3.18 的误差平衡，是实际可学习的工具。它们把局部几何转成源强与源范数之比的约束，不只是重写远场。

**到原题的第一缺口。** 原差 \(W\) 是带法向跳跃的表面源场，并非该文的 Hölder 体源所生、在暴露壁上具有零 Dirichlet 和零 Neumann 迹的 \(H^2\) 场。完整源不能在不计代价时抹成 \(\chi_\Omega\varphi\)。若用消失因子 \(\rho\) 乘比较场，强迫会含 \(2\nabla\rho\cdot\nabla U+(\Delta\rho)U\)；必须保留其完整范数和主项，没有自动出现源强下界。原题也不保证存在相对于波长足够大的 admissible 曲率，或 \(|q(p)|/\|q\|\) 的定量下界。native62 的非零原导数不供应这种比值；f5 的限定族渐近也不能供应任意原对的比值。

**同一机制的边界测量版本。** Liu–Tsou–Yang，[arXiv:2006.10586v2](https://arxiv.org/abs/2006.10586v2)，*On Calderón’s inverse inclusion problem with smooth shapes by a single partial boundary measurement*，2020-06-23。这里未知的是导电夹杂，方程为 \(\operatorname{div}(\gamma\nabla u)=0\)，一个 Neumann 输入 \(g\) 配部分 Dirichlet 输出。Theorem 2.5／3.7 给高曲率处的梯度上界；Theorem 3.9 用梯度正下界得到几何排除。后一下界来自 Proposition 3.1／Remark 3.2 明确要求的适当选择输入，二维可用只有一个局部极大／极小的输入类。另有 \(C^{2,1}\) 边界、Lemma 3.5 的几何可达条件、比较外域连通、分离距离，以及 (3.16) 的范数增长指数限制。其正面启示是“曲率衰减估计＋实际解的下界”；第二因子对本题固定复平面波尚无来源，不能由“也是一个 Cauchy 对”代替。

**本轮判断。** 保留完整帽域估计作为方法库存；未提出新的工人探针。这里没有要求先完成全部跨壁排除，而是没有从已读论文取得适用于原实际表面源的第一个有效参数／下界。只把体源改名为表面源，或只要求重证已有 Green 恒等式，还不足以形成有新作用的首次测试。

## 2. 人工测试域的局部系数抽取

**原文与范围。** Diao–Liu–Tao，*Stably Determining a Generalised Impedance Obstacle from a Single Far-Field Pattern*，[arXiv:2604.12835v1](https://arxiv.org/abs/2604.12835v1)，2026-04-14。Theorem 2.1 明确固定同一个 \(k,d\) 和单位平面波，全观察方向；未知为障碍及广义阻抗，包含声软情形。障碍限于有统一边长／面片、角度、Lipschitz 和外锥参数的多边形／多面体，可非凸、可有有限分离实心分量，完整外域连通。没有额外小频率要求。其 (1.5) 在二维的远场定义正是本题 \(F^{(2)}\)，无需改归一化。

**值得保留的新步骤。** 在外界可见的平直壁片旁放置 Artificial Test Domain，利用另一实际场在该局部域内解析，将 Fourier–Bessel 展开投入完整积分恒等式，抽取最低阶不消失系数。Theorem 2.1 给带该系数 \(C_A\) 的几何—远场误差关系；其贡献是把定量估计与 \(C_A\neq0\) 的定性前提分开。测试函数不是新实测入射。

**首个未付接口可以在原式中看到。** 二维声软 Appendix B 的 (B.4) 保留

\[
\int_{I_1}(u'-u)\partial_\nu u_0
-\int_{I_1}u_0\partial_\nu u'
\]

以及人工射线、帽边界、展开余项和射线尾项。等远场可以使第一项在合法外侧迹上为零，不能删除第二项的实际法向源。首阶条件 (B.5) 是 \(a_N+b_N=0\)，不等于所有系数为零。Proposition 7.2 经递归消失得到外部平直零片；后续唯一性仍需要已有的外部 Dirichlet 超平面排除。一般阻抗类的相应排除在文中仍留作问题。

**可移植与不能移植的界线。** 完整人工帽域恒等式及解析系数抽取可用作局部工具；直接把平直片换成原 \(C^\infty\) 曲壁，会改变坐标变换后的方程及递归。即使得到曲壁上的零迹，也必须另有排除该曲零壁的机制。本文没有发现这一新输入，故不把已诊断的多边形反射／平片排除包装成新候选，也不另派“从局部零片推出一般唯一性”的等价任务。历史局部双壁机制进一步提醒：局部解析性和固定输入这两个标签本身不足以强迫全部法向源消失。

## 3. 固定单入射提升到完整 Green 响应的主张

**新命中。** Ramm，*Inverse Obstacle Scattering With Non-overdetermined Data*，Annals of Communications in Mathematics 7(3) (2024), 264–266，[正式原文](https://www.technoskypub.com/journals/acm-2024-070305/)，DOI 10.62072/acm.2024.070305。三页全文已读。Theorem 1 声称三维有界障碍、连通 \(C^{1,a}\) 边界，在固定频率和固定平面入射下由全远场（甚至开放观察锥）确定边界及所列边界条件。没有声称二维定理。

**应当检查而非只据摘要采用的步骤。** §2 的 (2.2) 是点源 \(y\) 沿 \(-\alpha\) 方向远去时

\[
G_j(x,y)=\frac{e^{ik|y|}}{4\pi|y|}u_j(x,\alpha,k)+O(|y|^{-2}),
\]

对有界 \(x\) 成立。等远场合法推出 \(u_1=u_2\) 于共同无界外域。文章随即由此声称 (2.4)：有限 \(y_0=-\alpha\tau+\nu\) 下 \(G_1(x,y_0)=G_2(x,y_0)\)。所给论证只消去了一个 \(y\)-无穷方向的主系数；它既未给出固定有限 \(y_0\) 的全角远场消失，也没有使余项为零。因而所读证明没有建立 (2.2)–(2.4) 的提升箭头。后面的靠近边界点源奇性论证以此为前提，不能反过来支付它。

**追查相关旧证明，避免把旧漏洞误当已修补。**

- 2016 年 Applied Mathematics Letters 58, 81–86 的作者公开正式稿，Lemma 4 从全入射提升转到固定入射时，称后者为前者的特例；其 (10) 还将移动 \(y\) 参数的渐近用于 Rellich。固定一个入射不满足全入射前提，故该段没有补上 2024 年缺口。
- [1604.01601v3](https://arxiv.org/abs/1604.01601v3)（2017-05-27）的 Lemma 4 增写单入射论证，使用 (20) 的层势相等及跨壁法向跳跃。等式在共同无界外域或共同材料中的成立，不允许作为同一无源方程穿过源壁后仍成立。完整源公式恰在严格嵌套环域保留 \(V_2-V_1=U_1\)；不能先令其为零再用跳跃得到矛盾。
- [1611.09952v2](https://arxiv.org/abs/1611.09952v2)（2017-06-14）的 Remark 2 给嵌套补论：其 (31) 的 Green 公式保留环域场，却再以 (20) 令层势差消失。被调用的等式仍缺少合法跨源壁的延续域，未补上这个接口。本判断不依赖文中局部排印错误。

**结论的准确等级。** 这是对所读证明的具体缺口判断，不是对原命题的反例，也不是新的 verifier 裁决。2024 年援引的 2017／2019 两本书本次未全文取得、未读，不能声称已经排除了其中任何独立论证。仅将“同一外场确定全部 Green 函数”列为待证引理，实质上已承担原几何确定问题，没有形成困难更小的新探针。合法的同一原场外部 Cauchy 对始终保留。

## 覆盖、未读部分与交接

先用本项目 theorem-search 工具做两轮固定平面波／单 Cauchy 数据检索，命中不足以回答当前接口；继而用公共网页检索和主来源下载。查询族包括 prescribed single incident wave、fixed-angle/fixed-frequency Schiffer、single complex Cauchy pair、source-dependent uniqueness、smooth/high-curvature non-radiating source、artificial test domain，以及上述作者／题名与 correction。只使用公开通用查询，没有提交私有稿件。

另外看过公开摘要／元数据的命中包括 2406.01503v1（Laplace 单 Cauchy 对的多边形夹杂）、2610.11535（单远场的多边形弹性障碍）、2111.13886（多面体阻抗）、2026 年 Signorini 单测量工作；没有把这些摘要当证明或另列机制。Liimatainen–Lin–Ola 的可设计 CGO、Honda–Nakamura–Sini 的处处非解析、算子单列、Schwarz／Vekua／conformal 筛查及时间域方法按任务指定的既有诊断排重，没有伪称本轮重读。

实际读过的兄弟任务边界为 Max2 原 Mixed 半矩、sub5 缩窄反 Stokes、sub4 Cauchy 空间／Maslov、sub2 非局部两壁反射；本轮未接管这些题目，也未审计 Max3 的全权重工作。

**尚有的信息缺口：** 下表部分论文只读了承重章节；ATD 的平片递归所援引 Cao–Diao–Liu–Zou 2020／2021 原证明未在本轮逐段重读；Ramm 两本书未读；曲率两文采用指定 arXiv 版本，未逐字比对最终期刊排版版。本次定向检索未定位到能够补上上述具体接口的勘误，这不等于证明没有勘误或其他后续研究。

因此建议 main 把本报告作为三项有明确停止处的文献记录：曲率工具等待实际源强／范数接口，ATD 等待有别于已知平片排除的曲壁约束，Green 提升等待真正建立有限点源响应的独立论证。现阶段不新增工人探针。已读资料没有改变原题真假状态，也没有降低既有正面历史的可信度。

## 原文及阅读账本

所有下列 PDF 及同名 `.txt` 均保存在本项目 `literature/papers/`；版本日期来自原件／arXiv 记录。列出的章节是实际阅读范围，不将下载等同于通读。

| 原文／本地副本 | 实际阅读 | 尚未审读／使用限制 |
|---|---|---|
| Blåsten–Liu [1808.01425v3.pdf](../papers/1808.01425v3.pdf)，[主来源](https://arxiv.org/pdf/1808.01425v3)；2021-03-21；期刊 DOI 10.1137/20M1384002 | Definition 3.1／3.4；Theorem 3.6、Corollary 3.7、Lemmas 3.10–3.12；Proposition 3.16 的陈述与四项分解；Lemma 3.17、Proposition 3.18 及 Theorem 3.6 收尾证明；Theorem 5.6 和邻接源／介质转写 | 未逐行复核 Proposition 3.16 全部估计及全篇。Theorem 5.6 的 v3 文本有距离条件／曲率大小的疑似排印不一致，本报告不采用其精确逆形状陈述；依赖局部 §3 工具辨识。 |
| Liu–Tsou–Yang [2006.10586v2.pdf](../papers/2006.10586v2.pdf)，[主来源](https://arxiv.org/pdf/2006.10586v2)；2020-06-23；期刊 DOI 10.1088/1361-6420/abefeb | §1 数据模型；Propositions 2.2／2.3、Theorem 2.5 证明；Proposition 3.1／Remark 3.2；Lemma 3.5、Theorem 3.7；Theorem 3.9 及 Remarks 3.10–3.11 | 未重做附录数值／泛型论证；输入下界作为明确假设读取，没有代入原固定复平面波。 |
| Diao–Liu–Tao [2604.12835v1.pdf](../papers/2604.12835v1.pdf)，[主来源](https://arxiv.org/pdf/2604.12835v1)；2026-04-14 | §§1–2 中的数据／边界模型、Theorems 2.1–2.3 及解释；§3.1–3.2；§5.1 Proposition 5.1、Proposition 5.2 开头及 Proposition 5.3 全证明；§7.1 Propositions 7.1–7.2；Appendix B 全部 | 未通读 §6 三维证明、§4 全部传播常数及 Appendix A；不声称已独立验证全文。平片前置文献仅核对引用与其在证明中的用途。 |
| Ramm [ramm-2024-nonoverdetermined.pdf](../papers/ramm-2024-nonoverdetermined.pdf)，[出版方 PDF](https://www.technoskypub.com/wp-content/uploads/2024/09/5-P5-DOI-V7N3-Inverse-obstacle-scattering-1.pdf)；2024-09-30 | pp.264–266 全文，包括 Theorem 1、§2 的 (2.1)–(2.4) 和所列参考书 | 两本书未读；该论文不是二维结果，缺口判断限于所读提升论证。 |
| Ramm [ramm-2016-aml-58.pdf](../papers/ramm-2016-aml-58.pdf)，[作者保存的正式稿](https://www.math.ksu.edu/~ramm/papers/661j.pdf)；AML 58 (2016), 81–86；DOI 10.1016/j.aml.2016.02.006 | §2 Lemmas 1–4、Lemma 4 完整证明及邻接 Remarks 1–3 | 未重新审完整六页；用来追查相关 lifting 机制，不冒称是 2024 论文明确援引的书本全文。 |
| Ramm [1604.01601v3.pdf](../papers/1604.01601v3.pdf)，[主来源](https://arxiv.org/pdf/1604.01601v3)；2017-05-27 | Lemma 4 全部及 Theorems 2–3 相关证明 | 不是只读 2016 初版后推断修订；仍未全文审所有其他引理。 |
| Ramm [1611.09952v2.pdf](../papers/1611.09952v2.pdf)，[主来源](https://arxiv.org/pdf/1611.09952v2)；2017-06-14 | Lemma 4 单入射修订段与 Remark 2 的 (31)–(33) | 核查新增嵌套修补；不以版本重叠提示代替数学判断。 |

下载副本 SHA256：

```text
2604.12835v1.pdf                  a881bcf9218ace4bd24a802480f54fe84ba36e1557ad0eb30406a8df181751e6
1808.01425v3.pdf                  88d3e99e374028f225802846e9061af57bec8d787fe6639d661369853b1b04c2
2006.10586v2.pdf                  21c1b8a7290affc74928cbe181468ac368af3c8af533ec87babc595a64e8fc5d
ramm-2024-nonoverdetermined.pdf   3ad2570a410c477a68ea84450310f125244a37bbb2e275adb80b6b580d0237c2
ramm-2016-aml-58.pdf              6e62808a6029a7ed7fe7614ea8c4e4118a9741e4c334b7bf35ca988cfa9a7fdb
1604.01601v3.pdf                  50d616c2fad52034ab9cfb640250591c619a84c2d6c983bbcc76a74f17b83887
1611.09952v2.pdf                  13d608069f598507c3b8c3d1f3f25b106a5784ec4b0d3ba24f956979085b94b3
```

本轮没有数学计算、额外 actor、worker assignment、fact／GM 写入、Goal 或模型／账户变更，也没有外部发布；既往报告完整保留。
