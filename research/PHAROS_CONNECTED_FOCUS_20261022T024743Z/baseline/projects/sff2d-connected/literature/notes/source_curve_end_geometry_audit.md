**实际源曲面的无穷端：有限阶到有限几何的定向文献核查**

2026-10-21。sub2 的有界来源／技术报告；不是事实提交或全局策略重评。已全文读取原生事实 `0e9e4b0317bb0e20` 的陈述。该事实以完整源接口为前件，验收了整个单坐标有界片上的指数平方根 majorant、原覆盖联合出口余项及两个条件性转移；没有验收半阶矩、全局有界 min-coordinate 或源排除。

**结论：本次没有找到可以凭现有实际源假设直接调用的端几何定理。** 找到的原始文献把障碍定位得更具体：指数型的两变量整函数，其光滑、连通零曲面仍可有无限分歧和无限亏格；有限阶逆函数定理约束的是已经给定的平面函数的逆奇点，不是任意两变量零集的坐标投影。有限层曲面上的推广另需投影与分歧计数，不能用行列式的外在增长代付。本报告没有证明实际源曲面具有这些坏几何，也不声称没有别的方法。

这与[前一来源报告](connected_log_joint_escape_sources.md)的区别是：此前查的是给定值域／参数域后的 Hardy、Martin 和测度转移；本次核查的是**能否先从源行列式得到那些域所需的全局几何**。没有重做局部 Hardy 估计，也没有把 Nevanlinna 类改称正次矩。

**实际对象与准确的端问题。**

固定原题的同一个 $k,d,p$，在严格嵌套假设下使用内材料的完整 Jordan 壁 $\Gamma$、外域 $G$、反射外域 $G^*$，以及实际 $q=\partial_{\nu_D}U_D$。以下所有积分均为完整壁的 $ds_a$ 积分，$q$ 不是可选密度。令
\[
\lambda=\frac{ik}{2}e^{-i\alpha},\quad \eta=\frac{ik}{2}e^{i\alpha},\quad
p=e^{\lambda z+\eta w},\quad t_a=(z-a)(w-\bar a),
\]
\[
J(t)=\sum_{j\ge0}\frac{(-k^2t/4)^j}{(j!)^2},\qquad
E(t)=\left[\frac i4-\frac{\log(k/2)+\gamma_E}{2\pi}\right]J(t)
-\frac1{2\pi}\sum_{j\ge1}\frac{(-1)^{j+1}h_j(k^2t/4)^j}{(j!)^2},\quad
E^c=E-\frac i2J.
\]
这里 $h_j=\sum_{l=1}^j1/l$，$l_a(z)=\log((z-a)/(z-a_0))$ 是在无穷远归零的实际单值对数，$l_a^*(w)=\overline{l_a(\bar w)}$。写 $L_a=l_a+l_a^*$，则
\[
\begin{aligned}
H&=-\int_\Gamma J(t_a)q\,ds,&
H^c&=-\int_\Gamma J(t_a)\bar q\,ds,\\
V&=p-\int_\Gamma E(t_a)q\,ds+\frac1{4\pi}\int_\Gamma J(t_a)L_aq\,ds,&
V^c&=p^{-1}-\int_\Gamma E^c(t_a)\bar q\,ds+\frac1{4\pi}\int_\Gamma J(t_a)L_a\bar q\,ds.
\end{aligned}
\]
所查对象是 $\mathscr D=VH^c-V^cH$ 在 $G\times G^*$ 中由实际外壁芽选定的**同一约化不可约分支** $C$ 的正规化 $n:S\to C$。规范函数 $R=4\pi V/H$ 在 $S$ 全纯延伸，并保留
\[
e^R=(z-a_0)(w-\bar a_0),
\]
\[
\begin{aligned}
p&=\int_\Gamma\left[E(t_a)-\frac{J(t_a)}{4\pi}(R+L_a)\right]q\,ds,\\
p^{-1}&=\int_\Gamma\left[E^c(t_a)-\frac{J(t_a)}{4\pi}(R+L_a)\right]\bar q\,ds.
\end{aligned}\tag{S}
\]
不重新选择主值对数或分支，不删除任一入射方程。历史 R005 的规范正规化与正原测度 Mixed 是高可信已审基线，准确来源沿用 [M 审计 §§1–3](m_boundary_control_audit.md)及[接口账本 L9–L10](history_r017_interfaces.md)，本轮未重验其原稿。

$H,H^c$ 是整函数；$V,V^c$ 在这里已知的定义域为 $G\times G^*$。本件不声称完整 $\mathscr D$ 已延拓为 $\mathbb C^2$ 上有限阶整函数。下面的公开整曲面实例说明：即使只为论证而额外给出这种更强的外在增长条件，也不能据此完成所需几何推论。

本次的几何对象可记作
\[
\mathcal J_L=\{s\in S:|z(s)|>L,\ |w(s)|>L\}.
\]
需要了解的是这些实际连通片的分歧、继续与回返，以及它们如何参与原盘 \(\pi:\Delta\to S\) 的出口事件。它们不是自动已经存在的有限个 puncture，也不等于某个一变量函数的 direct tract。原定理的
\[
E_B(T)=\liminf_n\int_{A_{B,r_n}}u_{r_n,T}\,d\omega_{B,r_n}
\]
保留了从人工边界 \(|Z|=B\) 出去后，最终在完整 \(r_n\)-圆上满足 \(|W|>T\) 的信息。**这类路径可以回返，并以有限 Mixed 三元组结束；不要求两坐标沿一条曲线都趋于无穷。** 因而即使数清永久逃向无穷的 tracts，也还没有估计 $E_B(T)$。

**原始端定理及其证明的实际输入。**

1. **有限阶逆函数：控制的是逆奇点，不是零曲面的拓扑。** Bergweiler–Eremenko，*On the singularities of the inverse to a meromorphic function of finite order*，Rev. Mat. Iberoam. 11 (1995), 355–373，[作者全文](https://www.math.purdue.edu/~eremenko/dvi/bergo.pdf)，[正式记录](https://doi.org/10.4171/RMI/176)。作者稿 Theorem 1、1′：若 $f$ 是整个复平面上的超越亚纯函数，Nevanlinna 阶有限，则 $f^{-1}$ 的每个间接超越奇点均被临界点逼近；加强式可取临界值不同于该渐近值。Corollary 1：一个渐近值若不是其他临界值的聚点，其上所有超越奇点均为 logarithmic。文中另引用 DCA 的 direct-singularity 上界 $\max\{1,2\rho(f)\}$；不把它误写成所有奇点或临界点都有限。

   **已读证明机制：** 在假定无临界点的间接奇点邻域内构造互不相交的单叶域。平面角宽满足 \(\sum_j\theta_j(r)\le2\pi\)，Ahlfors distortion 给 \(\int dr/(r\theta_j(r))\) 的控制。有限阶的 length–area 引理进一步控制小导数分量的像径；最后制造过多互不相交的正次调和片，与 DCA 的增长下界矛盾。它没有输出 Hardy 矩或联合出口衰减。

   **对实际源的断点：** $w:S\to G^*$ 不是上述 $f:\mathbb C\to\widehat{\mathbb C}$。把 $z$ 当全局参数需要先支付全局单叶性或有限层模型；换到原覆盖后，参数是 \(\Delta\)，也没有由外在行列式阶得到的相应内在增长控制。同一 $z$-圆上不同 sheets 的角宽不能无条件只计一次。固定 $w=c$ 的整核切片即使有限阶，也没有描述这些 sheets 如何继续。规范 $R$ 与两条 (S) 并未在该定理中出现。

2. **已发表的光滑指数型零曲面：proper 的有限层投影仍允许无限亏格。** Atarihuana–García–Hidalgo–Quispe–Ramírez Maluendas，*Dessins d’enfants and some holomorphic structures on the Loch Ness Monster*，[期刊排版全文](https://repositorio.ufro.cl/files/original/41acd9d2f5d82378e7d0503fc8a6138c8e726b98.pdf)，DOI [10.1093/qmath/haab034](https://doi.org/10.1093/qmath/haab034)，§6.3，Remark 6.11、Theorem 6.12、Example 6.14。假设 $f$ 整，全部零点构成趋于无穷的无限简单零点列，整数 $n\ge2$，则 \(S(f)=\{w^n=f(z)\}\) 为连通光滑 Riemann 曲面，恰有一个拓扑端、亏格无限；$z$-投影 proper，每个非分歧值的纤维恰 $n$ 点。

   **已读证明机制：** 分歧点的连接脊线及路径提升给连通性；proper 的有限层投影与尾部脊线给唯一端；把包含越来越多分歧点的有限覆盖片嵌入，用 Riemann–Hurwitz 得到无界亏格。文中明确实例是 \(w^2=\sin(\pi z)\)。原稿 p.364 的辅助有限片被称作 “one boundary”，该边界数叙述不能照用：对包围 $dn$ 个简单零点的 Jordan 圆，外层总单值化为恒等，覆盖边界有 $n$ 分量。针对这里用的二层实例，包围 $2d$ 个零点的盘之提升有 $\chi=2-2d$、两个边界，故亏格 $d-1$；这是阅读时对该辅助句的核对，不采用错误边界数，也不将此文升级为项目已验事实。

   **这对有限阶捷径的意义（本报告的适用性判断）：** 实例的定义函数 \(w^2-\sin(\pi z)\) 在 \(\mathbb C^2\) 是指数型；曲面本身光滑，因而正规化不会消掉这些无限 handles。其有限度、proper 投影已经比当前源投影所知的更强，仍不足以推出有限亏格或有限分歧。该文 Example 6.10 还给 \(ze^w=1\)：对 $z\ne0$，沿 $w\mapsto w+2\pi i m$ 有无限同纤维点。这显示另一个指数型光滑零曲面的指定坐标投影可无限价、非 proper。两者都是**公开文献中的一般解析曲面**，没有实际 $q$、原物理芽或 (S)，绝不是本题的反例。

3. **在曲面上重获投影刚性，输入是已有分歧几何。** Ozawa，*Rigidity of projection map and the growth of analytic functions*，Kodai Math. Sem. Rep. 16 (1964), 40–43，[原刊全文](https://www.jstage.jst.go.jp/article/kodaimath1949/16/1/16_1_40/_pdf)，DOI [10.2996/kmj/1138844858](https://doi.org/10.2996/kmj/1138844858)。§4 先给定整个平面上的二层分歧覆盖 $P:W\to\mathbb C$。假设 $W$ 上全纯函数 $f$ 的 $f\circ P^{-1}$ 在该投影的 algebroid 意义下有限阶；若积分 Euler／分歧计数 $N(r,W)$ 的下阶为无穷，则 $f\circ P^{-1}$ 必须降为单值。

   **已读证明机制：** 若仍真正二值，Selberg 分歧不等式 \(N(r,W)\le2T(r,f\circ P^{-1})+O(1)\) 与有限阶矛盾，故下降到平面，再调用经典 DCA。§3 的具体四层曲面则用分支差的零点计数压倒其特征增长而迫使 sheets 合并。**这是在已给定有限层投影和分歧计数后，比较函数增长与分歧密度；并非由某个外在定义函数有限阶推出投影层数有限。** §2 的 Heins 复合机制还先假设 $O_G$ 曲面、单一理想边界分量和有限最小局部度；没有用它填补实际 $S$ 的几何。

**假设匹配表。**

| 文献／可能的解释 | 已有实际对象 | 第一项未支付的假设或错误换位 |
|---|---|---|
| 一变量 DCA / Bergweiler–Eremenko | $H,H^c$ 的固定坐标切片有整函数增长控制；$z,w,R$ 在同一 $S$ 全纯。 | 需要对**所研究映射本身**给出平面参数与有限 Nevanlinna 阶。$\mathscr D$ 的阶不是 $w$ 在正规化参数上的阶；$\mathscr D\vert_S=0$ 也没有给参数增长上界。 |
| logarithmic tract 分类 | 已有原盘有限 a.e. 到达、规范 $R$，局部 regular mixed collar。 | 需要控制坐标映射的临界值聚集和逆奇点。临界点离散不等于有限；在约化光滑局部方程 $f_C=0$ 上考察投影，还要控制 $f_{C,w}=0$，不能用未约化行列式的导数冒代。 |
| Ozawa / Selberg 有限层值分布 | 正规化对 $C\subset G\times G^*$ 的紧集具有 properness。 | 这不是坐标投影 $z:S\to G$ 的 properness 或有限度。需要整个投影模型、其分歧计数及相应特征；R013 的有限**物理同数据障碍族**不提供其中任何一项。 |
| 由有限拓扑端直接得到可积尾 | 没有实际有限端结论；公开例子已说明一端仍可无限亏格。 | 拓扑端数不说明 end 的保形厚度、投影扭曲、人工边界后的回返或截断模量。更不把原 \(\mu\) 变为局部片的覆盖概率。 |
| 有限阶零集在无穷远用 Weierstrass / Puiseux | 真正的方程在 $G\times G^*$ 全纯，带完整源对数；并非已知整个 \(\mathbb C^2\) 上的多项式。 | 需要所选分支在无穷远紧化图中的解析或亚纯延拓。指数增长允许本性奇点，不能启动“在紧化点的有限阶零点”定理；两种“有限阶”含义不同。 |
| 从几何读出 Martin 函数或 $E_B$ | 已有正调和坐标对数与真实 $R$，以及精确 $E_B(T)$ 定义。 | 未识别极小 Martin 函数、相应 Martin 边界或可量化的 crossing／return 概率。以上三个原始来源均没有给此识别或 $T^{-\beta}$ 出口率。 |

**为什么连“只研究同时无穷远”也不能自动绕过缺口。**

取紧化局部坐标 $u=(z-a_0)^{-1},v=(w-\bar a_0)^{-1}$。在 $u=v=0$ 附近，实际 $l_a=\log(1+(a_0-a)u)$ 与反射项确实有收敛展开；所以不能把这里的困难含糊地归咎为“对数在每个无穷方向都失控”。剩下的 $p,p^{-1},J(t_a),E(t_a)$ 仍允许沿紧化除子的本性奇点。要断言**所选完整行列式分支**有有限 Puiseux 模型，必须证明真实源的消去带来额外延拓，不能只估其模长，或删掉源积分后读入射指数的零集。

一个有限亚纯 puncture 模型若真能成立，会是承重信息：在其上若 $z-a_0,w-\bar a_0$ 都为极点，乘积的负阶数与单值 $R$ 的 \(e^R\) 必须相容。这解释了为什么正规化端结构可能有用；**本次未找到把实际 (S) 接到该模型的文献定理，也未把这个条件性观察作为新结论送审。** “有限拓扑端”“有限 direct singularities”与此模型不能互换。

完整单 Jordan 支持的已知作用仍精确位于 $l_a$ 的共同零绕数、全源界与规范 $R$。上述端定理均没有使用实际完整 $q$ 和两条 (S) 作为输入；因此没有文献中的某个隐含步骤替我们用上这项拓扑。C093–C095 的局部解析输入、完整实际照射和联合度数正面机制继续保留：它们要求任何新的普适几何断言说明**完整单材料源**在哪里排除非局部补偿，而不是从场的局部解析性推断。

**给 main 的有限结果。**

本轮交付的是一项具体的推理障碍，而不是新增 worker 题目：
\[
\text{外在源／行列式有限阶}
\quad\not\Rightarrow\quad
\text{正规化有限分歧／有限亏格／指定投影有限价或 proper}.
\]
前两类失败有上述公开原始实例；对实际源的更强结构，结果是**尚未找到适用接口**，不是已证反例。要重新启动这些文献，新增信息必须直接约束实际 $S$ 的投影／端继续及定量回返，或给可合法识别的无穷远紧化，而不能只是再给一次有限阶上界。

max2 已验定理仍是正确的下游消费者：例如一个固定允许 $B$ 的 $E_B(T)=O(T^{-\beta})$、$\beta>1/2$，或原定理精确的可求和熵条件；两者本轮都未获得。C005 的全奇异平衡是否随后验收，不改变这里尚未控制共同逃逸的事实；本轮没有使用其未验候选。即使矩接口以后闭合，C010 的完整源相关性／补偿仍另欠。W、非嵌套 X2/X0、I 以及其他保留路线未被本件替代；1W＋2M 仍只是当前 probe 配置，本件不选择 M 为主路线。

**精确阅读账本。**

| 来源与版本 | 本次实际读取、保存及限制 |
|---|---|
| 当前项目输入 | 全文读固定 `PROBLEM.md`、当前 `GUIDANCE.md`，读 `OPERATOR.md` 当前语言／授权入口；全文读 `connected_log_joint_escape_sources.md` 及其 ledger、`m_boundary_control_audit.md` §§1–3 与相关接口段。`history_r017_interfaces.md`、`ROUTES.md`、前次 global assessment 定向核对源正规化／R013／X2-X0 范围，未重做架构审计。 |
| 原生接受 | 用无 project 参数的 pinned `fact_get` 读取 `0e9e4b0317bb0e20` **完整陈述**；未读其 proof，不声称本轮独立重建。定向 `gm_search` 用于避免重复。 |
| Bergweiler–Eremenko 1995 | 保存 `literature/papers/bergweiler-eremenko-1995-inverse-singularities-author.pdf` 与同名 `.txt`。作者稿 pp.1–5 的定义／主定理／推论，pp.7–13 的 Lemmas 1–2 与 Theorem 1 全证明，txt 20–170、242–514。未读后续应用证明；页码不是终刊页码。正式 DOI 元数据另核。 |
| Atarihuana 等 2022 | 保存 `literature/papers/atarihuana-et-al-2022-infinite-hyperelliptic.pdf` 与 `.txt`，为机构库保存的原刊排版版；读 §6.3，txt 683–880（pp.362–365），含上述完整证明与两个实例。p.364 另渲染看图，记录了其有限片边界数问题。DOI 页面元数据页范围与本地 PDF 页眉略异，以 DOI 和实际段号定位。arXiv 2005.09804 的最新列示 v3（2021-04-29）只核版本页，未重复下载。 |
| Ozawa 1964 | 保存 `literature/papers/ozawa-1964-projection-rigidity.pdf` 与 `.txt`；四页全文读取，原刊 p.42 另渲染看图补齐 OCR 漏失的 Selberg 不等式。§1 的沿用类别定义没有追读其前文，故不调用 §1 定理；Selberg 原文和 Heins 原文没有另行重建。 |
| 搜索而未采用为承重定理 | `search_arxiv_theorems` 多次查询有限阶零集、无限超椭圆曲面、逆函数奇点、解析集体积。前两类精确查询多返回无关 normal-family 文献；未视为“没有文献”。web 另查 finite-order zero set / genus、direct tract / harmonic measure、Riemann-surface / Martin boundary、algebroid / DCA、exponential-polynomial zero varieties 与 algebraic volume growth。Langley 1801.00925v2 的引言结果是进一步线索，未读证明、不作为新增适用定理。 |
| 体积／代数性支线的读取边界 | Stoll/Bishop 命中只确认到明确的体积假设线索；未获得可核对的原始完整证明，不把二手陈述升级为本次可用接口。Bishop Euclid 下载实际返回 HTML，已改名 `bishop-1964-analyticity-access.html`，不是 PDF；Shiffman 作者站下载返回 403；eudml 请求超时。正文的否定结论依靠已经取得的原始实例，不依靠这些未读线索。 |
| 勘误与范围 | 定向版本／勘误查询未定位到对本文所用主定理的更正公告，不是不存在勘误的保证。只使用 Bergweiler–Eremenko 的上述有限阶定理，不采用其引言关于一般 direct singularities 数量的旁述。所有新来源均为文献证据，后续实际使用仍须 worker 明确假设匹配并 gate。 |

原 PDF SHA256：

```text
f13745682d43f609424076f096ea9c2d16e3574d7f67b3346c46f50f8e11df44  bergweiler-eremenko-1995-inverse-singularities-author.pdf
3354803c8a0a2cde874890dbc60917399387429482ee1d1e5607c75a12cc0313  atarihuana-et-al-2022-infinite-hyperelliptic.pdf
d2169996bb4a5290c177d23513c896949b68bbcd1ba6fef685b53c2fc360847f  ozawa-1964-projection-rigidity.pdf
```

所有公共检索仅用公共数学术语；未上传项目材料。只做资料下载、文本提取、页面渲染与文件哈希；没有数学计算、新 actor、事实提交、物理反例构造、外部发布或手改共享记忆／事实图。
