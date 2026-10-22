**R002 焦点限制如何迁移到原源 Schwarz 继续：精确机制与第一未付箭头**

2026-10-21 · sub2 同 home 有界审读。新增分析均为 **ADVISORY / UNVERIFIED**，不是新事实、一般化定理或工人分配。完整且有原审查的历史结论按高可信基线保留；缺少本项目 native 登记不构成数学反证。

**判断。** R002 的椭圆焦点限制是成功的、真正使用原源的全局继续阻碍：原源给单值的乘积对数，椭圆的显式有限覆盖把一个外露焦点变成合法的无穷访问，最后得到绕数矛盾。它没有用 Mathieu 分离波，也没有先假定实际场在焦点必有不可去奇点。能移出的核心是“同一原分量上的非零总坐标周期不可能”，不能移出的现成步骤是“一般 Schwarz 分支点必把所选分量接到这种周期”。

目前没有从一般完整实解析零壁、实际单位平面波及现有源接口出发，得到全局坐标界或排除任意额外外壁纤维的新机制。精确欠账是**保留两个真实源外域和原分支的继续／端访问**，或者另一条证明实际奇性系数不能相消的源关系。下文给出可验的条件性陈述及其消费者，但不把它们当作已有一般定理，也不自动建议启动纤维条件的工人。

先补正上份报告遗漏的正面消费者：全局 min-coordinate 界不仅结合 e4c1af8963ee1d40 消掉共同奇异损失；在 0e9e4b0317bb0e20 的**确切完整源、原覆盖和有限三元组端点假设**下，还给原覆盖及原端点概率的指数平方根矩。两条消费者的前件分列于后文。旧报告与旧读取副本均保留不改。

**对象、记号与证据边界。**

固定 PROBLEM 的一般量词不变。这里只条件讨论历史 M 入口的原严格嵌套同数据对
\(\overline{D_-}\subset D_+\)，原固定 \(k,d\)，系数严格等于一的 \(p=e^{ikd\cdot x}\)，完整内源 \(q=\partial_{\nu_-}U_-\) 及完整外源 \(q_+\)。这是路线入口，不是把总目标改成嵌套或解析障碍问题。

写 \(G=\mathbb C\setminus\overline{D_-}\)、\(G^*=\{\bar z:z\in G\}\)、\(\Omega=G\times G^*\)，选 \(a_0\in D_-\)。\(C\) 是物理外壁芽所选的同一约化不可约 determinant component，\(n=(z,w):S\to C\) 是其原正规化，\(O_+\) 是完整物理外 oval。所有源继续均保留实际 \(q\)、全部壁积分和 canonical \(R\)；不从另一个 determinant component 挑根。

为避免两个旧 “(G)” 混淆，本件把上份 oval 报告的纤维候选记为
\[
(\mathrm{FIB})\qquad z^{-1}(\Gamma_+)=O_+ \quad\hbox{在同一原 }S,
\]
把 native 0e9 的增长条件记为
\[
(\mathrm{MIN})\qquad
\min(1+|z(s)|,1+|w(s)|)\le B_0<\infty\quad(s\in S).
\]
两者均未由本件证明。R007 已付的解析壁／实际 collar 与 R008 已付的有限**双坐标**基底 \(R\) 界继续沿用；没有由它们推出全局亚纯 Schwarz 函数、代数 \(S\)、有限 sheets 或 proper 坐标投影。

**已审焦点定理的准确陈述。**

外壁为任意位置、任意方向的非圆椭圆，内障碍为原合法的任意光滑 Jordan 障碍，且严格嵌套、同一个单位平面波的完整复远场相同，则两个焦点都属于 \(\overline{D_-}\)。焦点在内壁上允许；不要求内壁解析，不推出焦点线段包含，不排除所有嵌套椭圆。

承重原件是 R002 M005 的 88 行完整证明；L 的 131 行 ELLIPSE_REPORT 逐步重建；ROOT_ADJUDICATION 明确支持上述限定范围。M005 原稿的早期“尚未独立审查”末行不能覆盖后来已有的这份实际审查。审查不是完整 N2／全目标验收。

**原证明的三段机制。**

1. **原源先生成对数，不能从几何凭空指定。** 完整 Hankel 源表示在 \(\Omega\) 的对数覆盖上为
   \[
   U=V-\frac{H L}{4\pi},\qquad
   U^\sharp=V^\sharp-\frac{H^\sharp L}{4\pi},\qquad
   e^L=(z-a_0)(w-\bar a_0).
   \]
   \(V,V^\sharp\) 在 \(\Omega\) 单值全纯；\(H\) 是完整内源的 \(J_0\) 积分。sharp 是先交换共轭再限制，不是 mixed 点上随意取数值共轭。只有原散射场 outgoing；sharp 场不另获出射条件。

   同数据和严格嵌套使内场在完整外椭圆的真实邻域为零。原非零单位平面与出射唯一性给 \(F_{\rm old}\not\equiv0\)，实际外源配对给
   \[
   \int_{\Gamma_+}q_+\overline H\,ds
       =-\frac1{2\pi}\|F_{\rm old}\|_{L^2(\mathbb S^1)}^2<0.
   \]
   因此 \(H\) 在外壁某弧不为零。这里是历史远场规范；本项目
   \(F^{(2)}=e^{i\pi/4}F_{\rm old}/\sqrt{8\pi k}\)，故该右端也可写为
   \(-4k\|F^{(2)}\|_2^2\)。本论证只消费严格非零，不偷换规范。

   在任何与这个物理弧真实匹配的连通参数域上，令 \(v=V(z,w)\)、\(h=H(z,w)\)。实际零式先在物理弧附近给 \(4\pi v/h=L\)。商是亚纯的；恒等定理把 \(e^{4\pi v/h}=P\) 继续到 \(h\ne0\) 部分，其中 \(P=(z-a_0)(w-\bar a_0)\ne0\)。微分式
   \[
   (4\pi v/h)'=P'/P
   \]
   排除商的每一个极点，得到单值全纯 \(R\)，\(e^R=P\)。另一相完整零式由原 determinant 身份继续，未被删去。于是每条合法闭路满足
   \[
   \frac1{2\pi i}\oint\!\left(\frac{dz}{z-a_0}
                       +\frac{dw}{w-\bar a_0}\right)=0.       \tag{PER}
   \]
   这个步骤保留实际入射和 \(q\)；“determinant 为零”本身没有替代指数相容性。

2. **椭圆把一个焦点接到被禁止的端。** 刚性坐标变换后，保留平移产生的单位复相位，写
   \[
   A=(a+b)/2,\quad B=(a-b)/2>0,\quad c=2\sqrt{AB},\qquad
   z(\zeta)=A\zeta+B/\zeta,\quad
   w(\zeta)=B\zeta+A/\zeta.
   \]
   \(|\zeta|=1\) 正是完整物理壁。令
   \[
   O=\{\zeta\in\mathbb C^*:z(\zeta)\in G,\ w(\zeta)\in G^*\},
   \]
   \(O_0\) 为含整条单位圆的分量；第一步给的是这个 \(O_0\) 上的实际 \(R\)。

   取 \(f=w\)、\(H_{\rm base}=G^*\cup\{\infty\}\)。\(f:\mathbb P^1\to\mathbb P^1\) 是 proper 二次有理映射，两极点为 \(0,\infty\)，临界值为 \(\pm c\)。若任一个焦点在 \(G^*\)，绕这个简单临界值的根
   \[
   \zeta=\frac{w\pm\sqrt{w^2-4AB}}{2B}
   \]
   发生交换。二点纤维被这一次交换连通，加上紧球面上的 proper 路径提升，给 \(f^{-1}(H_{\rm base})\) 连通。

   这还不够：该逆像只检查了 \(w\)。原证明另取从单位圆到大模点的路径，在它**最后一次穿越单位圆之后**，用 \(|\zeta|>1\Rightarrow z(\zeta)\in G_+\subset G\) 检查另一坐标。L 审查以
   \(a_r=Ar+B/r>a,\ b_r=Ar-B/r>b\) 的显式椭圆不等式重建此步。故最后一段确在 \(O_0\)，并把整个充分大的外圆环接到 \(O_0\)。

3. **终端矛盾已付清。** 大圆上 \(z-a_0\sim A\zeta\)、\(w-\bar a_0\sim B\zeta\)，两个绕数各为 \(+1\)，和为 \(2\)，违反 (PER)。因而两个焦点均不能在内障碍的开外域。两焦点都在闭材料内时，所需临界值不在 \(H_{\rm base}\)，证明没有产生那条连接；并未制造矛盾。

**究竟哪些结构特殊，哪些来自源。**

| 输入 | 原证明真正怎样用；迁移边界 |
|---|---|
| 原单位平面＋outgoing＋完整两源 | 支付真实零壁、\(F\ne0\)、非零配对、原 \(V,H\) 与物理对数初值。M004 为选择一般 determinant component 另用原平面频率证明 determinant 非恒零；显式椭圆证明不需要这个更强的全局正规化步骤。 |
| 原单 Jordan 支持 | 支付共同参考点 \(a_0\) 的源比值对数及全源表示。它没有额外支付 Schwarz 投影单叶或所有逆像唯一。 |
| 有限代数参数曲线 | 椭圆的复曲线由球面参数化；**不是实际 \(O_0\) 或 \(S\) 紧**。紧球面上的有理映射给完整路径提升、有限纤维和极点计数。一般解析壁没有这个模型。 |
| 二张片 | 一个简单焦点的 monodromy 就能交换整个二点纤维；高次或无限纤维中，一次交换只连接参与的两点，不能保证接上指定极点。 |
| 两种 involution | 原实反射是 \(\zeta\mapsto1/\bar\zeta\)。\(w\)-投影的全纯二次 deck 交换是 \(\zeta\mapsto A/(B\zeta)\)。二者不同；上份实际 \(\tau\) 的存在不供应后者。 |
| 特殊焦点奇性 | 用的是投影的简单分歧及其全局连接作用。有限 ramification 在正规化上是普通点；原证明没有把它本身当作 Helmholtz 场的不可去奇点。 |
| 显式分离波／反射公式 | 焦点证明不调用 Mathieu 模态、椭圆分离变量、无余项曲壁奇反射或逐焦点场奇性系数。 |

圆的 \(B=0\) 情况既无上述二次交换，又无两坐标同向的无穷绕数；不能靠取极限把焦点证明改成圆证明。

**历史里已有的有理推广：保留成果，不冒充本次发明或已审。**

定向阅读同时恢复了 R002 M007 全文及最终 M010 全文。M007 是有限 Laurent 外映射版本；M010 允许任意有理外部 conformal map
\[
f(\zeta)=a\zeta+b+O(\zeta^{-1}),\quad a>0,
\]
在单位圆外单叶并跨圆正则。其条件结论是原 \(f^{-1}\) 从 \(G_+\) 延为整个 \(G\) 上单叶、有限处无零的全纯函数，保持无穷远简单极点。内壁不要求有理。

M010 以 \(w(\zeta)=\overline{f(1/\bar\zeta)}\) 的物理逆像分量 \(T_0\) 为对象。除 \(0\) 外的每个可达极点，以及可达的 \(\infty\)，经最后穿圆路径产生非零乘积绕数；所以均被原对数排除。**再使用有理映射的 properness**，\(w:T_0\to G^*\cup\{\infty\}\) 的度数由唯一的简单极点 \(0\) 读为一，才得到全局逆分支。

这说明“恰好二张片”不是此思路唯一可能的几何载体；有理、有限、proper 的全局继续才是这两份推广的承重支架。M010 原作者也明确留下非孤立奇性／自然边界以及幸存源相容性问题。ROOT_ADJUDICATION 明确将 M010 列作尚未获新非作者范围审查的作者扩展，不能继承 M005 或 Hardy 的通过身份。本件没有为它补 gate。

不能据此给一般外壁添加有理性，也不能用有理逼近保留假想同数据对。M010 的正面内容值得作为现成条件接口保留，但它本身不付一般 (FIB)、(MIN)、C008 或 C010。

**一般 Schwarz 继续可准确保留的形式。**

以 \(\mathcal S_+(z)\) 表示物理外壁的 Schwarz 图芽，避免与正规化 \(S\) 混名。沿源允许的继续，\(\mathcal S_+\) 只是一族由原 \(S\) 标记的局部图 \(w=w(z)\)；在 \(dz=0\) 处必须回到正规化，不能把一个全局单值平面函数作为输入。

可移植的、实际上已被原 log 接口支付的陈述是：

> 一个连通的 Schwarz 继续参数域，若其两坐标全程位于 \(G\times G^*\)，在真实开重合上接到原物理芽，并沿同一原正规化保持原 \(q,R\)，则它不能包含总坐标绕数非零的闭路。特别地，不能有这种已附着的完整穿孔邻域，使坐标亚纯且至少一个坐标有极点、乘积具有非零阶数。

这是 M004／M005 的源条件周期阻碍，不是本件新证明的一般源定理。这里的“附着”与“完整穿孔邻域”是实质条件；只给一条趋向无穷的路径、一个扇区或一个抽象代数 completion 均不够。此前端几何审计已经解释过，有限阶外在增长不能代付这些条件。

特别要区分三件事：

| Schwarz 现象 | (PER) 实际限制什么 |
|---|---|
| 有限 \(z,w\) 的普通分歧点，二者都在真实外域 | 正规化局部两坐标全纯且乘积非零，局部可有对数；分歧本身没有非零周期。故不能宣布所有 Schwarz 分支值都落在内障碍。 |
| 已附着的有限阶极点端或联合亚纯无穷端 | 若完整小闭路仍在原域，非零乘积阶数被排除。这是确切正面限制；尚须说明指定分支真的能到达这个端。 |
| 源面、非孤立继续障碍、无限分歧／非 proper 逃逸 | 不自动给完整小闭路，或继续已离开 \(\Omega\)。R007 的指定 collar 不是越过所有障碍的全局许可；R008 的有限双坐标 \(R\) 界也未支付这一箭头。 |

一个额外点 \(s_*\in z^{-1}(\Gamma_+)\setminus O_+\) 可能是非物理 \(w\)，也可能在同一基底处代表不同 primitive branch。现有 (PER) 并未因这个点存在就产生矛盾；它更没有证明每条从 \(O_+\) 到 \(s_*\) 的继续都绕入某个有极点的端。完整 oval 的既有周期 \((1,-1)\) 本来满足 (PER)。

**真正候选的一般化与第一未付箭头。**

一个比“所有 Schwarz 奇点都被材料包住”更准确的候选，是把 M010 的结论保留、去掉它的有理性前件：
\[
(\mathrm{INV})\quad
\begin{gathered}
\text{对任意完整实解析外零壁的原严格嵌套同数据对，}\\
\text{规范外部 conformal coordinate }\Phi_+=f_+^{-1}:G_+\to\{|\zeta|>1\}\\
\text{沿原外部芽延为 }G\text{ 上单叶、有限处无零的全纯函数，}\\
\text{保持无穷远的简单极点。}
\end{gathered}
\]
这是 **ADVISORY 候选，不是已知一般结论**。它约束的是这个指定逆分支：若它有不可去继续障碍，原内材料必须阻断该障碍的访问；不声称所有其他 Schwarz sheets 的临界值都在材料内。照 M010 的机制证明它，第一欠项是：把实际源附着的最大逆分支继续到足够的域，并排除它在真实外域内部的非 proper 终止，使原物理简单极点可以合法决定整个映射的度数。一般解析 collar、单值乘积对数与有限双坐标界都没给这个 properness。即使将来 (INV) 成立，还须把该平面逆坐标与**整个原 \(S\)** 的纤维匹配，才能进一步主张 (FIB) 或 (MIN)；不能只选一个单叶图后丢掉同一 \(S\) 的其余根。

若以全局坐标为消费者，足够而尚未证明的几何目标仍是 (FIB)，或较弱的 (MIN)。R002 式方法必须为一个**指定的原额外纤维／联合大坐标事件**提供如下证书：
\[
\boxed{\ 
\begin{gathered}
\text{原完整两相源＋原完整零壁＋指定原分支}\\
\Longrightarrow\ 
\text{不跨源面的合法继续链，接到一条非零总周期闭路}
\end{gathered}
\ }                                                        \tag{ACCESS}
\]
之后的矛盾已经由 (PER) 支付。在椭圆，二次 monodromy、最后穿圆和两极点精确支付了 (ACCESS)；一般壁缺的正是这三项的合法替代。单个局部 ramification、交换共轭或“继续是唯一的”没有支付它。解析继续沿给定路径唯一，也不等于投影纤维唯一。

另一种确实不同的候选出口是**实际场奇性支持限制**：若能对指定、从原外场可达的 Schwarz 奇点 \(b\)，证明原单位平面波的实际场在 \(b\) 有不可去奇性，则假想同数据内场在整个 \(G\) 的真实解析继续立即要求 \(b\in\overline{D_-}\)。此时首欠箭头是“Schwarz 奇性 \(\Rightarrow\) 原实际场不可去奇性”，须识别并证明完整实际源奇性系数不为零，保留所有反射积分／源补偿。不能把“可能奇性”、generic 非零或自由 Cauchy 数据换成这个全称断言。下列定向 primary 审读正好定位了这项缺口。

这两种候选不要混同：(ACCESS) 用周期和继续几何，后一种用实际场的不可去性。M005 已完成的是前者在椭圆上的证明；它不依赖后一种一般奇性传播断言。

**窄范围公开原文核查。**

| 原文、版本、实际读取 | 本件能保留的内容与第一缺项 |
|---|---|
| P. A. Martin, *Two-dimensional acoustic scattering, conformal mapping, and the Rayleigh hypothesis*, JASA 132(4) (2012), 2184–2188，DOI 10.1121/1.4747004；作者保存的正式排版版，读 §§I–III，尤其 §II.C、式 (11)–(20) | §II.C 把 Schwarz 候选奇点接到场奇性的叙述明确带 **generically**；式 (16)/(19) 是几何临界条件，没有实际固定 \(q\) 的不相消证明。文章亦区分散射问题的物理场与 Schwarz 函数的域；几何 Schwarz 分支值可以在外壁之外，不等于实际外场在那里奇异。不能升级为每个原单位平面波、每个所选分支的定理。[原文](https://inside.mines.edu/~pamartin/ref-paps/R120_JASAw.pdf) |
| Wangxin Lin–Guanghui Hu, *Singularities of the analytical continuation of time-harmonic scattering by sound-soft ellipses*，南开作者站 16 页无日期稿，未找到可核定的正式版本／arXiv 号；读入口、Lemma 3.1、Remark 3.1、Lemma 4.1 与 Theorem 4.2 的完整相关证明 | 入射为**外部点源**。Thm 4.2 的焦点结论是“至多平方根奇性”；其真正非零的对数奇性在满足相应反射域条件的点源像点。式 (3.16) 保留非局部积分；证明在像点比较直接对数项与有界积分，不能对任意 Schwarz 分支点复用这个非零系数。它既未消掉焦点可能的取消，也未处理原平面波的一般壁。[作者稿](https://my.nankai.edu.cn/_upload/article/files/b7/86/e529188948769fd00179fc2a96be/5662b29d-9cee-4215-8db2-9460a16dcb16.pdf) |
| R. F. Millar, *Singularities and the Rayleigh Hypothesis for Solutions to the Helmholtz Equation*, IMA J. Appl. Math. 37 (1986), 155–171，DOI 10.1093/imamat/37.2.155 | 取得期刊书目／摘要，全文访问未取得；摘要本身区分 possible 与 actual singularities。**未核定定理号、非零假设或证明，不作为本报告的承重定理**，不借 Martin 的引用补成已读。[期刊入口](https://doi.org/10.1093/imamat/37.2.155) |
| M. Karamehmedović, *On analytic continuability of the missing Cauchy datum for Helmholtz boundary problems*, Proc. AMS 143(4) (2015), 1515–1530，DOI 10.1090/S0002-9939-2014-12103-4，DTU 保存的正式版 | 只筛读原刊 pp.1515–1516 的引言和范围，未读后续主定理／证明。其工作是平直边界片上的局部 Cauchy 数据延拓域控制，不给一般曲壁的全局 Schwarz 投影或原奇性系数不相消，故不继续引入该技术。[机构库原文](https://backend.orbit.dtu.dk/ws/files/106858745/On_analytic_continuability_of_the_missing_Cauchy_datum_for_Helmholtz_boundary_problems.pdf) |

Savina 的非局部反射余项是既有已读输入，没有重开调查，也没有将其积分删去。Lin–Hu 这里仅用于检验新出现的“实际奇性”候选；其未核定版本和可能奇性结论不作为新源前提。Martin 中“不新增由入射本身带来的奇点”也不等于所有几何候选奇点都在指定原场上非零。

Lin–Hu 的点源条件还可精确定位：在其式 (2.8)–(2.9) 中，\(c=\sqrt{a^2-b^2}\)，外侧共焦椭圆 \(D^*\) 的半轴是 \(a_*=(a^2+b^2)/c,\ b_*=2ab/c\)。Thm 4.2 在 \(y\in D^*\setminus D\) 时指定反射像点的对数奇性；在 \(y\notin D^*\) 时不给这个内部像点结论。两种情形都没有证明原固定平面入射的焦点奇性系数必非零；把点源送向无穷也需要新的归一化与非零极限论证，本件没有使用这种替换。

**与已审 Hardy 源类的准确比较。**

R002 X2 的完整分裂及 M011 的中心不变性分别经 source_scope 的同一位新非作者逐份完整重建，根裁决明确采用。定义 \(\mathcal H\) 为由周期整角密度表示的整 Helmholtz 波，且密度 Fourier 系数满足
\[
|\widehat h_m|\le C B^{|m|}/|m|! .
\]
这里不能把“周期整”单独当作这项定量衰减假设。原单层内部身份 \(S_\Gamma q=p\)、相容两特征对数、两半轴平方根增长和整个 cross 的双半径估计，给
\[
A_q^{\rm in}=P_+^o+H_q^o,\qquad
B_q^{\rm in}=P_-^o-H_q^o,\qquad H_q^o\in\mathcal H.
\]
\(P_\pm^o\) 保留半个零模和全部相应符号的模态；incoming 半轴系数模长非零常数，故不是 \(L^2\) 角密度类。实际余项具有上述阶乘衰减。

M011 及原审查给
\[
[P_\pm^o]\ne0,\quad [P_\pm^o]\hbox{ 与实中心及合法相容源分支选择无关},
\qquad
\sum_{j=1}^{N}t_jP_\pm^{o_j}\in\mathcal H
\Longleftrightarrow \sum_{j=1}^{N}t_j=0.                    \tag{H}
\]
中心平移的实际相位 \(M_o(\beta)=e^{ik[d-\omega(\beta)]\cdot o}\) 满足 \(M_o(\alpha)=1\)，因而不能靠改变中心重新获得一个没取消的单位入射类。相容、可积的源对数支变化只加完整紧源 \(J_0\) 项，仍落在 \(\mathcal H\)。

实际同数据的外侧 \(A\)-差在其**另行证明的真实外域**继续为 \(\mathcal H\)；审查只用闭材料并集连通的公共绕数，不依赖更强的全包络 Jordan 断言。内侧差的 \([P_+]\) 则因同一单位入射自动相消，甚至这项 class cancellation 本身不需要远场相等。内外两个整延拓不能因都“整”而认作同一分支。

| 机制 | 成功的输入／终端；不能误接之处 |
|---|---|
| 焦点限制 | 单个原零壁分量的 \(R\) 与合法非零周期矛盾；椭圆几何已经支付路径。因此是已完成的限定几何排除，不是 Hardy 最终闭合失败的另一个名字。 |
| Hardy 非零类 | 个别内侧分支的单位 incoming 类和有限中心精确取消规则已付。已知内差、外差都 regular 是**已付的失败信息**；它们没有剩余 atom。 |
| 从 Schwarz 绕路接 Hardy | 普通源对数 monodromy 只增加 \(\mathcal H\) 项，(H) 对此本来不变。要得到 \(\sum t_j\ne0\) 的全几何关系，须新增一条合法的个别内／外分支连接，并保留完整源跳跃及隐藏域；本次焦点恢复没有提供它。 |

反射半波的代数共轭不把共轭散射场变成另一个 outgoing 实验；正、负半轴也不能在固定 \(d\) 下擅自认成同一个类。本件没有重新提出已知的“比较两内差即可留下入射”的失败闭合。

**(MIN) 的两个真实下游消费者。**

上份 oval 报告的条件几何分析是：若 (FIB) 成立，完整 Jordan 壁及原 \(\tau\) 的侧交换给
\[
\min\{|z-a_0|,|w-\bar a_0|\}\le B_+,
\qquad B_+=\max_{x\in\overline{D_+}}|x-a_0|.
\]
因此 native (MIN) 可取 \(B_0=1+|a_0|+B_+\)。本件只恢复它的消费者，不重证该条件拓扑分析，更不声称 (FIB) 已成立。

* **原奇异测度消费者。** e4c1af8963ee1d40 在它的源正规化条件及同一个原 \(\pi:\Delta\to S\) 下，给
  \(\sigma_z^s=\sigma_w^s=\sigma\)，包括连续奇异部分；该定理不要求有限三元组端点。另有 (MIN) 时，不能在共同奇异部分上同时发生两坐标的 Poisson 发散，故上份条件分析得到 \(\sigma=0\)。仅有平衡本身仍不能这样推。

* **原指数平方根矩消费者。** 调用 0e9e4b0317bb0e20 **结论 (4)** 必须同时保留：原严格嵌套同数据对及其固定实际 \(q\)；完整两相源接口 (S) 和 canonical \(R\)；物理芽所选的同一 \(C,S\)；以物理点为基点的原盘 \(\pi\)；\((Z,W,\mathcal R)\) 在同一个角零集之外均有有限角极限，\(\mu=(Z_b,W_b,R_b)_*m\)。该事实把这些源接口／有限端点列为前件，没有另证明它们的存在。

  在这些前件及 (MIN) 下，存在 \(c,C>0\)，使
  \[
  \sup_{0<r<1}\int_{\mathbb T}
     \exp\!\left(c\sqrt{1+|Z(r\xi)|+|W(r\xi)|}\right)\,dm(\xi)
       \le C,                                           \tag{EXP}
  \]
  且对同一个原三元组端点律 \(\mu\) 有同样界。因此两个原 Mixed 半阶矩有限。这里是**指数平方根矩**，没有升级为 \(\exp(c|Z|)\) 矩。

  已读该事实证明 §5：全局 (MIN) 将两个坐标的大小控制为原线性相 \(F=\lambda z+\eta w\) 的大小，完整源估计给覆盖整个 \(S\) 的谐和 majorant，然后才在原盘取均值、对原有限端点用 Fatou。它不把局部有界片的覆盖测度替换成 \(\mu\)，也不把端点上的有界 min 代替内部的全域 (MIN)。

所以，旧报告“零共同奇异部分本身不同于半阶矩”仍然正确，但若使用它更强的前件 (MIN)，**已有 native 消费者确实同时给原矩**；这正是上份需要补录的区别。

(EXP) 不等于零 Mixed，不补 C008 的原曲面紧 bordered completion、源 cycle、全端和 degree 条件，也不补 C010 的完整三项源相关性。既有 C010 全跳跃代入仍保留原正实部周期，不能由可积性或 \(\sigma=0\) 消去。C008 与 C010 两项债务继续分开。

**是否存在现在即可派出的可信有界工人探针。**

对一般完整解析零壁，**本件未发现一个已有具体执行机制的新 probe**。再证明 (PER)、普通 pole exclusion 或已付 collar 只会重做历史；泛问“证明所有额外根不存在”则把 (ACCESS) 原封不动交给工人，没有增加可攻的输入。故不建议为 (FIB) 自动接班。

有两个明确的再访触发器，届时可以形成有界且不重复的探针：

1. 已识别一个指定原 Schwarz 分支／额外纤维，另有独立的继续几何，能精确列出到某个极点端或闭路的路径、monodromy 和两坐标留域条件。验收对象应是该**具体 (ACCESS) 证书**；已审椭圆就是范本。仅给另一个代数模型或任意多根不够。
2. 已有关于一个指定 Schwarz 奇点的完整实际源奇性展开，并指出一个尚待证明非零的具体系数／配对。验收对象应是同一原 \(q,p\) 上的不相消及由此产生的源支持限制。Martin 的 generic 句、Lin–Hu 的点源像点系数和既有 Savina 积分都还没交付这个原平面波输入。

M010 是现成、完整的**有理外映射子类作者稿**，可在主控确有该子类用途时定向 gate；这不是给一般目标添加 rationality 的建议，也不是本轮发出的新任务。没有此类明确消费者时，重派一个 rational-cover proof 不会支付当前一般瓶颈。

C093–C095 的已审正面机制继续约束这项判断：一般局部解析输入的双壁逆、同一原单位平面下有限共同远材料实现、联合反馈／度数闭合都给存在性机制，不能因“解析继续唯一”而忽略多根和非局部补偿。三维分离反例只作普适断言的反检验基准，不是二维事实。本件没有重做它们、W11、Fock 全剖面、共同损失候选、条件原退出估计或非嵌套 entrance。

**精确来源与实际阅读账本。**

历史均来自本项目指定镜像 materials/rethlas-history-20261021/repository.git、固定树
**a3331d9111f12cbdccee1ec8171929016b26866d**。下表历史路径统一省略 research/CB2D_UNIQUENESS/rounds/。本轮副本放在原 helper 的 reading_inputs/r002_focal_transfer/；不是新的事实存储。

| 原件／读取副本 | Git blob；本轮实际范围及用途 |
|---|---|
| [M005](../../subagents/sub2/reading_inputs/r002_focal_transfer/focal_proof.md)：R002/results/math/M_ELLIPSE_FOCAL_RESTRICTION_005.md | c125c08f0aee5474cb389fd14ff0f755a8b98930；1–88 全文。 |
| [L 椭圆审查](../../subagents/sub2/reading_inputs/r002_focal_transfer/focal_review.md)：R002/results/lanes/L/ELLIPSE_REPORT.md | c3b7bdbd8711df6a7e7342cac9832829056077e8；1–131 全文，全部承重重建与范围。 |
| [根裁定](../../subagents/sub2/reading_inputs/r002_focal_transfer/root_adjudication.md)：R002/results/reviews/ROOT_ADJUDICATION.md | f3e15d158f6af36d061be997482af4d74644ff7f；1–24 全文，M005／Hardy 已审与 M010 作者级的分界。 |
| [X2 完整分裂](../../subagents/sub2/reading_inputs/r002_focal_transfer/hardy_split.md)：R002/results/lanes/X2/ACTUAL_SOURCE_HARDY_SPLIT_001.md | 9c6b5099f7be5ce4558d3da8eb8bfbb6f7da2362；1–240 全文。 |
| [M011](../../subagents/sub2/reading_inputs/r002_focal_transfer/hardy_intrinsic.md)：R002/results/math/M_INTRINSIC_HARDY_SOURCE_CLASS_011.md | b19472da7ae1c3b2f560bbf4829851e3ceca27e2；1–89 全文。 |
| [Hardy 独立审查](../../subagents/sub2/reading_inputs/r002_focal_transfer/hardy_review.md)：R002/results/reviews/source_scope/FIRST_REPORT.md | 337a160800f9b78451bb74cd67dba462efc0ef16；1–399 全文，初次输出中段截断由 165–201、182–285 补读；包括去掉强包络依赖、平移类闭合、共轭与第一未付箭头。 |
| [M007](../../subagents/sub2/reading_inputs/r002_focal_transfer/rational_laurent_m007.md)：R002/results/math/M_RATIONAL_CONFORMAL_EXTENSION_007.md | 3863a99b9d33ef1495167f66b83379ce6f3f9044；1–67 全文，仅作者级。 |
| [M010](../../subagents/sub2/reading_inputs/r002_focal_transfer/rational_m010.md)：R002/results/math/M_RATIONAL_MAP_EXTENSION_010.md | 31f61e12fd539f23855ea5a17b637c2ad38d476e；1–42 全文，仅作者级；第一次镜像读取等待后正常完成。 |
| [既存 M004 副本](../../subagents/sub2/reading_inputs/physical_oval/r2_m004.md)：R002/results/math/M_GLOBAL_LOG_LIFT_004.md | 0355b07c29d7201d04760a243a0c7b0b7ea97df1；1–143 全文，原源选择、非零配对、canonical log 和端限制。未把其引用的 C138/C139 或 I 长稿算作本轮重读。 |
| 当前项目输入 | 固定 PROBLEM、当前 GUIDANCE 全文；OPERATOR 当前授权／语言部分；planar_positive_history_coverage.md 的 R002 条目、精确绑定和原阅读 ledger。未用别的项目或别的固定树。 |
| 既有三份审计 | [原 helper oval 报告](../../subagents/sub2/literature/notes/physical_oval_normalization_topology_audit.md) 1–231；[端几何审计](source_curve_end_geometry_audit.md) 1–125；[局部继续消费者](local_continuation_global_consumer_audit.md) 1–216，均全文接续，初次长输出尾段另补读。只接续 R007／R008／C008／C010 已标范围，不声称重新核验整链。 |
| pinned native 事实 | fact_get 均**不带 project 参数**。0e9e4b0317bb0e20 完整陈述及证明 §5 实读，[陈述快照](../../subagents/sub2/reading_inputs/r002_focal_transfer/native_0e9e4b0317bb0e20.json)；e4c1af8963ee1d40 完整陈述及工具返回的文献范围，未重证。 |

关键 SHA256 与原审查绑定一致：M005 ef2c9d004dbfc2c79cf6b03dcce7fe2b817eb8a96a1cf9ec9dfbd0dcfd2bb96f；X2 2c1ae9bf56d93253f48d44aa23352c8823aeac695448fbdae15043008412d6f5；M011 a3da0a1871925ba18258d82f0f021c180235483ab5e531e75ccf94bbe90b5be4；source_scope 审查 d671562851002de66d40b8e8e200e0585cc43da28d25458d8302f1ea4e6dfe9a。字节核对不是本轮数学验收。

公开检索先用 pinned gm_search 去重；一个定向 theorem search 查询 Helmholtz 零 Dirichlet 壁、Schwarz 分支奇性和继续，返回不相干项目，没有当作不存在定理。随后只检索上述实际奇性／Rayleigh 来源。Millar 全文未取得，Keller 原证明未读，不将其二手引用当作承重证明。未重开 broad survey。

| 新保存的原文 | 保存及实际读取边界 |
|---|---|
| [Martin 2012 PDF](../papers/martin-2012-conformal-rayleigh.pdf)／同名 txt | 正式作者副本；txt 1–230 及 web 原文 §§II.C–III，相关完整段已读；未读全篇 §IV 证明。原 ~pamartin 地址 shell 下载超时，官方 fs_home/pamartin 同件成功。SHA256 ed0afbde5895609d66924ef671d56a9ef9720627518158b1f6bff2b8572c4d83。 |
| [Lin–Hu 作者稿](../papers/lin-hu-sound-soft-ellipses-author.pdf)／同名 txt | 2026-10-21 下载的无日期作者版本；txt 1–220 的入口／Schwarz 定义及精确 \(D^*\)、385–455 的反射式、614–790 的椭圆定理／相关证明、参考文献定位。圆盘 Thm 4.1 的完整证明未读。SHA256 b58e9921b69fbbdf2606f3d83bfd214a4987b5bb5c80f72ae29502c81b5a1a53。 |
| [Karamehmedović 正式版](../papers/karamehmedovic-2015-missing-cauchy.pdf) | DTU 带封面的 17 页版本；原刊 pp.1515–1516 已渲染实读，图在本轮 reading_inputs；PDF 主文文本提取不完整，未把残缺 txt 当作全文阅读。SHA256 4e968ad877f5611b21a01aeadc2a59a67f73974c93c7b102365fed3ee391321b。 |

版本／勘误检索未取得上述 Lin–Hu 稿的正式出版绑定，也未定位到会改变本件所用范围的修订公告；这不是无勘误保证。新公共来源只承担“该文究竟说了什么／是否适用”的审读，不给项目新增未经 gate 的数学前提。没有依赖网页检索显示的抓取日期冒充出版日期。

本轮只做本项目原件读取、公共文献下载／文本提取／页面查看、字节核对与指定报告写入；无新 actor、事实提交、数学计算、物理反例构造、工人分配、Goal 变更或向外发布。
