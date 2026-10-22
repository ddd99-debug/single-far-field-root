**共同奇异损失处的角零点：Cartan 接口、精确反检验与完整源缺口**

2026-10-21，sub3 原生接续。全文为 **advisory**，没有事实提交或 native 验收。固定 PROBLEM 与现行 GUIDANCE 已读。本件只检验角零点的函数论接口；不重做已完成的源乘积审计，不接管 max2 的完整配对源证明或原 exit 问题。

**结论。** 本轮取得并核对了准确的 Cartan 例外圆盘定理，以及一个可用的正 Poisson 比值接口。但没有读到能在本题现有假设下同时支付“角例外集在原覆盖中的拉回”和“完整径向振幅相对首项的下界”的原始定理。不能把这个检索结论说成文献上的不可能性定理。

下面给出可直接检查的解析弱化模型：所有四个反射相关角振幅可在同一正奇异质量集合的**整锥**内以任意预先指定的幂次 \(|E|^{-N}\) 同时趋零；固定的简单角零点也可在原盘拉回为任意指定的 Blaschke 零点列及重数。这分别否定无条件的余项相对化、例外集零质量转移和全锥逐点下界。它们**没有**构造实际 \(q\)，没有满足两条完整源零方程，也没有证明 \(e^{-c|E|}\) 量级的持续全锥消失可能。后一个尺度必须与前面的反例分开。

还有一个确定的去重结论：真实 \(\Im(R/2)\) 在截锥上有界的集合，其共同奇异质量已经由 Jones–Poltoratski 排除。此前 good-sheet 点排除在这个边界情形上没有另付一份共同奇异测度消失结论。

**固定输入与两个尺度。** 沿用 [前报告](full_source_joint_infinity_feasibility.md) (21)–(24)，所有盘函数都在同一个原覆盖上。接受事实 `e4c1af8963ee1d40` 的原结论是
\[
\sigma_z^s=\sigma_w^s=\sigma.
\]
它的 statement 没有断言共同部分为零、\(\Psi\) 有界或奇异端有限角迹。本件采用 (24) 时，始终保留其已声明的条件性全锥范围：在一个共同的 \(\sigma\)-满测集、每个固定有限孔径的非切向锥内，
\[
\begin{split}
t&=|E|\longrightarrow\infty,\qquad
\log t=\log\rho+P\sigma+\tfrac12P(h_z+h_w),\\
\log|\Psi|&=\tfrac12P(h_z-h_w)=o(P\sigma),\qquad
B(\Psi)=|\Psi|+|\Psi|^{-1}=t^{o(1)}.
\end{split}\tag{A1}
\]
原 \(\log\Psi=(L_z-L_w)/2\) 的实部只有绝对连续表示项；因此 \(\Psi\) 与 \(1/\Psi\) 属于 \(N^+\)，并可取为外函数乘固定相位。这里不把 \(N^+\) 误写成 \(H^\infty\)。

四个实际完整远场延拓满足
\[
\mathcal A_q^-(v)=\mathcal A_q^+(-v),\quad
\mathcal A_{\bar q}^-(v)=\overline{\mathcal A_q^+(1/\bar v)},\quad
\mathcal A_{\bar q}^+(v)=\overline{\mathcal A_q^-(1/\bar v)},
\tag{A2}
\]
且各自不恒零、在 \(\mathbb C^*\) 全纯、满足 \(|\mathcal A(v)|\le C e^{CB(v)}\)。由此只有上界
\[
\log^+|\mathcal A(\Psi)|\le C+CB(\Psi)=t^{o(1)}=o(t).
\tag{A3}
\]
没有得到对应的负对数界。

要把相位压到反 Stokes 带并调用全锥锁相，关键尺度是 \(-\log|\text{振幅}|=o(t)\)。\(|E|^{-N}\) 的小量仍满足这个尺度；它可以改变 \(|\Im E|\asymp\log|E|\) 的平衡，却本身不能抵消 \(|\Im E|\ge\delta |E|\) 处的宏观指数。反之，“首项大于一个固定幂次”是另一项更强要求，往往是把 \(O(t^{-1})\) 加性余项改成相对误差所必需的。以下不混用这两项要求。

**先做的解析反检验：零点拉回和奇异内因子。** 给定任意有限非零正奇异测度 \(\sigma\)，记
\[
H_\sigma(\zeta)=\int_{\mathbb T}{\xi+\zeta\over\xi-\zeta}\,d\sigma(\xi),
\quad S_N=e^{-N H_\sigma},\quad 0<\varepsilon<1/4,
\]
其中 \(N\ge2\) 为任意预先指定的整数。令
\[
d=1+\varepsilon S_N(0),\quad a=d^{-1}\in(0,1),\quad
\Psi={1+\varepsilon S_N\over d},\quad b=\log\Psi,\quad b(0)=0.
\tag{A4}
\]
\(\Psi\) 非常数、无零，且 \(\Psi,1/\Psi,b\) 有界。取实常数 \(c>\|\Re b\|_\infty\)，设置
\[
L_z=c+H_\sigma+b,\qquad L_w=c+H_\sigma-b,
\qquad E=\rho e^{c+H_\sigma}.
\tag{A5}
\]
则 \(\Re L_z,\Re L_w>0\)，二者的奇异表示测度恰为同一个 \(\sigma\)，且基点两个对数都是同一个实数。置 \(Z=a_0+\rho e^{L_z}\)、\(W=\bar a_0+\rho e^{L_w}\)，便有共轭基点、正确的乘积对数及 \((Z-a_0)/E=\Psi\)。这是解析坐标模型；它没有原物理共同零 germ、实际 determinant 分量或全源恒等式。

从一个函数生成全部反射振幅，而不自由指定四个系数：
\[
g(v)=(v^2-a^2)(v^2-a^{-2}),\quad
\widetilde{\mathcal A}_q^+=g(v),\quad
\widetilde{\mathcal A}_q^-=g(-v)=g(v),\quad
\widetilde{\mathcal A}_{\bar q}^-=
\widetilde{\mathcal A}_{\bar q}^+=g(1/v).
\tag{A6}
\]
它们全部满足 (A2)、给定的 \(\mathbb C^*\) 增长界和不恒零条件，在 \(v=a\) 都有简单零点。由于
\[
\Psi-a={\varepsilon\over d}e^{-N H_\sigma},
\]
正 Poisson 发散给出：对 \(\sigma\)-几乎处处的每个固定整锥，四个函数同时满足
\[
\log|\widetilde{\mathcal A}_f^\pm(\Psi)|
=-N P\sigma+O(1)=-N\log|E|+O(1).
\tag{A7}
\]
局部 Taylor 因子在该锥尾部有上下正界，故这里是双向估计，不是只沿半径的例子。可以用连续奇异 \(\sigma\)，不限于原子。

这个模型准确证明了四件事：\(\Psi\) 无零不排除 \(\Psi-a\) 的奇异内因子；反射关系不排除四振幅共同零点；任意小的固定角圆盘，其拉回可以包含 \(\sigma\)-几乎处处的整条锥尾；任意预先规定的有限阶径向误差都可能比角首项大。它不证明 (A7) 可加强成 \(\log|\mathcal A|\le-c|E|\)。事实上此例的负对数除以 \(|E|\) 趋零。

另一个精确弱化用于检查“全锥逐点最小模”。取 \(\sigma=\delta_1\)，把 (A4) 中 \(S_N\) 换成具有零点 \(r_n\uparrow1\) 的 Blaschke 乘积 \(B_0\)，各重数为 \(m_n\)，满足
\[
\sum_n m_n(1-r_n)<\infty.
\tag{A8}
\]
用正实归一化使 \(B_0(0)>0\)，其余定义不变。则每个 \(r_n\) 都有 \(\Psi(r_n)=a\)，所有四振幅同时为零；一个简单角零点的拉回重数为 \(m_n\)。每条指向 1 的非退化锥都含有这些点，且 \(\sigma\{1\}=1\)。因此，即使允许常数依赖于这些固定函数，任何“\(\sigma\)-几乎处处整锥内最终每一点都有正的最小模下界”也不成立。**这是一列零点，不是整锥上持续的超指数小量。** 它只说明不能删除拉回例外集或用角零点数代替其盘内拉回重数。

**取得的准确 Cartan 接口。** Goldstein–Schlag，*On resonances and the formation of gaps in the spectrum of quasi-periodic Schrödinger equations*，Annals of Mathematics **173 (2011), 337–475**，Definition 2.1、Lemma 2.4，印刷 pp.347–349。本轮使用[期刊正式 PDF](https://annals.math.princeton.edu/wp-content/uploads/annals-v173-n1-p09-p.pdf)，[本地副本](../papers/goldstein-schlag-2011-resonances-annals.pdf)；版本页显示 arXiv:math/0511392 最新 v3（2008-04-09），未以旧 v1 代替终刊。

其一变量缩放形式如下。\(f\) 在 \(D(v_*,r)\) 全纯，\(f(v_*)\ne0\)；应用于本题角函数时取 \(r<|v_*|\)，避开 0。取
\[
M\ge\sup_{D(v_*,r)}\log|f|,\qquad
m\le\log|f(v_*)|,\qquad D=M-m\ge1.
\]
对足够大的 \(H\)，存在至多 \(CHD\) 个圆盘组成的例外集 \(\mathscr D\)，使
\[
\sum_\ell r_\ell<r e^{-H},\qquad
\log|f(v)|>M-CHD
\quad\left(v\in D(v_*,r/6)\setminus\mathscr D\right).
\tag{A9}
\]
原证明还说明一变量圆盘个数可改进为 \(CD\)，并按**重数**计零点。其一变量基础引用 Levin 的 Cartan 定理；本轮读了论文的说明与归纳证明，未谎称读过未取得的 Levin 原页或 Cartan 的最初论文。

可以对 \(f=\mathcal A_q^\tau\mathcal A_{\bar q}^\tau\) 使用 (A9)。共同零点的重数相加；反射相关不使这些零点消失。原增长界给角域上的上界，不能在使用 (A9) 时漏掉归一化值 \(m\)、所覆盖的角域、零点重数或移动圆盘。即使另付了良好的环域版本和次幂级的全部增长常数，(A9) 仍只估计 **v 平面** 的圆盘；它没有给 \(\Psi^{-1}(\mathscr D)\) 的奇异边界质量、锥内厚度或原 harmonic measure。

这不是仅靠放大 \(H\) 就能消除的技术项。紧角环带上的已知误差是 \(O(t^{-1})\)。若要从 (A9) 保证首项大于该误差，通常只能取 \(CHD\) 小于约 \(\log t\)；圆盘半径因而只是 \(t\) 的负幂。模型 (A4)–(A7) 可以把整个锥尾送进这个尺度的零点邻域。若取更大的 \(H\)，使例外圆盘极小，则所得 \(e^{-o(t)}\) 首项下界仍可能远小于 \(t^{-1}\)，无法控制完整振幅。这是一个可检查的 **Cartan 加一阶加性余项接口失败**，不是 Cartan 定理失败。

**Smirnov、Nevanlinna 和正 Poisson 比值究竟能付什么。** \(\Psi\in N^+\) 不保证 \(\mathcal A(\Psi)\in N\)。一个满足同一粗角增长与反射规则的解析反检验为
\[
h(\zeta)={1+\zeta\over1-\zeta},\quad \Psi=h^2,\quad
\widetilde{\mathcal A}_q^+(v)=e^v,
\quad\widetilde{\mathcal A}_q^-(v)=e^{-v},
\quad\widetilde{\mathcal A}_{\bar q}^-(v)=e^{1/v},
\quad\widetilde{\mathcal A}_{\bar q}^+(v)=e^{-1/v}.
\tag{A10}
\]
\(\Psi,1/\Psi\) 是无零的 Smirnov 外函数，但 \(e^{h^2}\notin N\)：令 \(r=1-t\)，在 \(|\theta|<t/4\) 上 \(\Re h(re^{i\theta})^2\ge c_0t^{-2}\)，所以 \(\int\log^+|e^{h^2}|\,dm\ge c_1/t\to\infty\)。这只是手写解析估计，没有进行数学计算任务。

该例也能保留共同奇异对数结构：令 \(u_b=2\log|h_b|\in L^1(m)\)，取 \(G\) 为实部 \(P|u_b|\) 的 Herglotz 函数，设置
\[
L_0=h+G+c,\qquad L_z=L_0+2\log h,\quad
L_w=L_0-2\log h,\qquad E=\rho e^{L_0},\quad c>0.
\tag{A11}
\]
因为 \(2\log|h|=Pu_b\)，两个实部都为正；共同奇异测度为 \(\delta_1\)。正比值给 \(P|u_b|=o(P\delta_1)\)，故 (A1) 在该原子整锥上成立。这否定“现有类自动提供组成函数的 Nevanlinna 调和主控”，不否定某个实际源额外满足该主控的可能性。

另一方面，有一个**确实可用、但前件额外**的接口。设 \(F\) 是原盘上的无零 \(N\) 函数。则 \(u=\log|F|\) 调和，且 \(\sup_r\int|u(r\xi)|dm<\infty\)：这由 \(N\) 的正部界与调和均值等式立即得到。故存在有限实符号测度 \(\nu\)，使 \(u=P\nu\)。Poltoratskii 原作者稿 Lemmas 1.2–1.3 的正测度比值结论应用于 Jordan 分解，给出
\[
{\log|F|\over P\sigma}\longrightarrow {d\nu\over d\sigma}
\quad\text{在 }\sigma\text{-几乎处处的每个固定整锥内},
\tag{A12}
\]
右侧表示 \(\nu\) 相对 \(\sigma\) 的绝对连续部分密度，几乎处处有限。结合 (A1)，便有
\[
\log^-|F|=O_\xi(\log|E|)=o(|E|).
\tag{A13}
\]
这是本轮从已读主文献推得的 advisory 条件引理；它允许 \(F\) 带奇异内因子，并不假设奇异端有非零有限迹。因此 (A7) 不是 (A13) 的反例。

引用依据为 Poltoratskii，*The Boundary Behavior of Pseudocontinuable Functions*，1992-04-24 作者英文稿，正式俄文 1993／英译 1994，Lemmas 1.2–1.3，[作者原件](https://people.math.wisc.edu/~poltoratski/CLARK.dvi)、[本地 PDF](../papers/poltoratski-1993-boundary-author.pdf)。所用正情形的机制是测度微分及 Harnack 的全锥比较；没有使用复杂 Cauchy 比值来控制指数。

若 \(F\in N\) 有零点，规范分解还留下带重数的 Blaschke Green 势
\[
G_F(\zeta)=\sum_{F(a)=0}\log\left|{1-\bar a\zeta\over\zeta-a}\right|,
\qquad \log|F|=P\nu-G_F.
\tag{A14}
\]
正 Poisson 比值本身不估计这个盘内势。把 (A12) 原封不动用于 (A14) 会在零点上立即失败，见 (A8)。这里没有援引一个未读的 relative-Fatou 定理来删除此项。

常见的 \(m\)-几乎处处边界定理也不能补这一步：\(\sigma\perp m\)，两个满测集可以完全错开。调和测度的两常数原理若在删圆盘或锥并域上使用，还需要该域中正调和主控、内部孔洞边界的数据和与原 \(\sigma\) 的转移关系。\(\sum r_\ell\) 很小、在 v 平面的容量很小，均不是这些输入。前面的全锥模型已反驳不加条件的拉回零质量断言。

**完整径向振幅仍是独立障碍。** 前报告用准确积分定义的 \(\mathcal B_f^\pm\) 必须保留。前次审计保留的 advisory 估计为
\[
\left|\mathcal B_f^\pm(u,v)-\mathcal A_f^\pm(v)\right|
\le C e^{CB(v)}{B(v)^2\over |u|},\qquad
|\mathcal B_f^\pm(u,v)|\le C e^{CB(v)}.
\tag{A15}
\]
首项误差的适用条件 \(B^2/|u|\le1\) 和完整上界所需的 \(B/|u|\) 小，均在 (A1) 的锥尾满足。(A1) 足够使 \(B^2/|u|\to0\)，但不保证 (A15) 右边趋零：例如次幂条件允许 \(B\) 大于 \(\log |u|\)。即使 \(v\) 留在紧环带，\(O(|u|^{-1})\) 误差也不相对于 (A7) 的首项小。

还有一个仅针对**误差类蕴含**的精确检查。(A4)–(A5) 可写成 \(\Psi=a+b_0E^{-N}\)，\(b_0>0\)。在参考图 \(u=E,v=\Psi\) 上，给任意 (A6) 中的角函数定义形式修正
\[
\widetilde{\mathcal B}_\ell(u,v)=
\widetilde{\mathcal A}_\ell(v)
-\widetilde{\mathcal A}_\ell(a+b_0u^{-N}).
\tag{A16}
\]
它满足紧环带上的加性 \(O(|u|^{-N})\) 估计，却沿该曲线恒为零。这些形式修正**不是实际 Hankel 积分**，没有声称保留完整径向核的全部附加关系，更不满足两条源零方程及 \(pp^{-1}=1\)。它精确说明：仅知道首项和这样的加性误差，不能推出完整振幅的下界。需要实际源的附加信息，而非又一次首项展开。

**真正消费者所需的量词。** 以下给出一项充分接口，不冒称现有定理。沿用前报告一般 sheet 的 \(u=(-1)^jE,v=(-1)^j\Psi\) 及准确整数 \(j\)。设
\[
\mathcal P_-(u,v)=\mathcal B_q^-(u,v)\mathcal B_{\bar q}^-(u,v),\qquad
\mathcal P_+(u,v)=\mathcal B_q^+(u,v)\mathcal B_{\bar q}^+(u,v).
\]
由前报告准确式 (16) 保留 \(j(j+1)\) 后，在 \(\Im u\ge\delta|u|\)、\(j\notin\{0,-1\}\) 处，有必要估计
\[
|\mathcal P_-(u,v)|
\le C\bigl(|u|+e^{CB(v)}\bigr)e^{-2k\Im u}
+Ce^{CB(v)}e^{-4k\Im u}
=\exp[-2k\Im u+o(|u|)].
\tag{A17}
\]
此处整数系数的商在这些整数上统一有界，不需要假设 \(j\) 有界。下半平面使用 \(\mathcal P_+\)、\(j\notin\{0,1\}\) 及 \(|\Im u|\)。这里只从已完成的准确乘积抽取消费者阈值，没有重做源乘积或删改其中项。

所需定理必须在同一原覆盖、同一 \(\sigma\) 下给出一个共同满测集，满足：对每个固定锥孔径和每个 \(\delta>0\)，若该锥存在趋向端点的上述“宏观主导、非退化整数”点列，则也存在趋向同一端点、仍在固定非切向锥内的同类点列 \(\widetilde\zeta_n\)，使
\[
\log^-|\mathcal P_\tau(u(\widetilde\zeta_n),v(\widetilde\zeta_n))|
=o(|u(\widetilde\zeta_n)|).
\tag{A18}
\]
这样 (A17) 与 (A18) 才矛盾。**任取的一条好半径序列不够**：它必须仍落在需要排除的主导区域和真实整数类中。

若拟通过 Cartan 来证明 (A18)，至少须明确每个尺度的角域、圆盘 \(D(v_{n\ell},r_{n\ell})\)、零点重数与归一化损失，证明主导点列不能全被
\[
v^{-1}\!\left(\bigcup_\ell D(v_{n\ell},r_{n\ell})\right)
\tag{A19}
\]
遮住，并在所选点证明两份实际误差均小于对应角首项的一半，或直接估计完整 \(\mathcal P_\tau\)。只证明某些任意点逃出 (A19)、在 v 平面圆盘总半径可求和，或只有一个角振幅不恒零，都不是 (A18)。前述模型给出了这些遗漏的实际解析后果。

严格说，模型没有反驳带有实际主导区域和完整源前件的 (A18)。例如 (A8) 的径向零点上 \(H_{\delta_1}\) 为实数、\(E>0\)，属于 \(j=0\)，不能把该零点列包装成 (A18) 的反例；(A7) 也只有幂次小。被否定的是删掉拉回、尺度或径向误差条件的替代断言，真正的完整源桥梁仍未决。

一旦 (A18) 真被支付，连通截锥上的真实相位才可锁定：对小的固定 \(\delta\)，非退化整数处的相位须靠近 \(\pi\mathbb Z\)，而特殊整数只占一个固定有界的相位区间；连续的 \(\Im(R/2)\) 不可能在这些分离区间间无限跳支。此处只是说明接口的下游用途，不是完成这一完整源桥梁，更不是原 \(\mu\) 半阶矩证明。

**已经付过的 JP 结论与 good sheet 去重。** 令
\[
L={L_z+L_w\over2}={R\over2}-\log\rho,
\qquad \Re L=P\!\left(\tfrac12(h_z+h_w)m+\sigma\right)>0.
\]
设 Borel 集 \(F\) 上对 \(\sigma\)-几乎处处 \(\xi\)，存在一个固定正孔径截锥及依赖于 \(\xi\) 的有限常数，使真实 \(\Im(R/2)\) 在该锥尾有界。奇异 Poisson 发散给
\[
{\Im L\over\Re L}\longrightarrow0
\quad\text{在这些整锥上}.
\tag{A20}
\]
Jones–Poltoratski，*Asymptotic growth of Cauchy transforms*，Ann. Acad. Sci. Fenn. Math. **29 (2004), 99–120**，Theorem 1.2 的 \(n=2\) 情形，恰排除这个集合承载正奇异质量。[正式论文](https://www.acadsci.fi/mathematica/Vol29/jones.pdf)、[本地 PDF](../papers/jones-poltoratski-2004-asymptotic.pdf)。先把 \(F\) 与 \(\sigma\) 的一个 \(m\)-零载集相交，使总表示测度的“几乎处处”前件与这里的 \(\sigma\)-几乎处处一致。圆到直线按已付接口在较大闭弧截取正测度，Cayley 极点放在弧外；在较小弧中余项有界，变换测度紧支撑，满足 \(\int(1+|x|)^{-1}d\nu<\infty\)。孔径和截断高度可用可数子集处理。故 \(\sigma(F)=0\)。不需要 \(\Im L\) 收敛，有界已经足够；也可直接用 \(\Im L=o(\Re L)\)。

因此前报告 (12) 的 \(|\Im(R/2)|\le\pi-\delta\) 若在整锥尾持续成立，该边界集合本来就已被 JP 排除，甚至不用 \(\Psi\) 紧致。其源点排除可以保留为条件性内部信息，不能再计作独立的共同奇异质量去除。孤立好 sheet 点、来回穿越或径向子列不受这个判断覆盖。特别是原子 Herglotz 核沿自己的半径虚部为零，整锥却没有这种性质；论文 Theorem 1.1 的径向版允许原子，不能替代 Theorem 1.2。

**原假设、弱化与停止线。**

| 对象 | 保留的条件 | 没有取得或主动去掉的条件 | 准确作用 |
|---|---|---|---|
| 原问题的实际角振幅 | 完整 \(q/\bar q\)、(A2)、\(\mathbb C^*\) 指数型、非恒零、原 \(R,S,\pi\) | 角下界、拉回例外控制、完整径向相对下界尚未证明 | 本件的真实消费者 |
| (A4)–(A7) | 共同任意奇异测度、正坐标对数、共轭基点、非常数无零外 \(\Psi\)、全部角反射及增长 | 实际源实现、物理 germ、完整源零式 | 否定全锥任意固定阶首项支配与无条件拉回零质量 |
| (A8) | 同类解析结构；固定简单角零点 | 实际源实现；全锥持续小量未声称 | 否定不留例外的逐点下界及错误重数转移 |
| (A10)–(A11) | \(N^+\) 外角坐标、原粗增长、反射、共同奇异结构和 (A1) | 实际源实现 | 否定自动 \(\mathcal A\circ\Psi\in N\) |
| (A12)–(A13) | 原盘、原 \(\sigma\)、正 Poisson 比值 | **额外**无零 \(N\) 组成函数；有零时仍欠 (A14) | 正确的条件性宏观指数下界 |
| (A16) | 角反射族和给定加性误差级别 | 实际径向核与配对源方程 | 只反检验“加性误差足够”这一步 |

R002/R004/R008 的已审正结果继续作为原范围的高可信基线。没有用 no-affine-line 推出 angular-no-zero，也没有为本件重读历史源产品。C093–C095 的完整补偿教训在这里体现为不能删除径向余项、反射伙伴或真实 sheet；它们不是二维反例。max2 仍负责实际完整源能否额外支付 (A18)，sub1/sub2 与 W 分工不变。本件不给新 worker 分配、不给额外角色或提交建议，不改 ROUTES、事实图或共享记忆。

**精确阅读账本与检索边界。**

| 来源 | 本轮实际范围与用途 |
|---|---|
| `PROBLEM.md`；`expert_guidance/GUIDANCE.md` | 两份全文。目标不变，现行本任务的无新角色／无提交／无计算／无发布边界适用。 |
| `OPERATOR.md` | 读取现行授权与报告偏好；首次长合并输出的旧阶段部分有截断，未以其旧时钟或旧任务承重。 |
| GM `9d34cafe777cd931` | `gm_get` 全文；仍是 open plan，不作事实。显式 project 参数的首次调用失败，随后用原项目 reader 配置取回。 |
| `e4c1af8963ee1d40` | `fact_get(with_proof=true)` 完整 statement 及返回的全部 proof 字段。该字段是 P/JP 外部输入与阅读范围说明，不冒称重读了工具未显示的另一份完整验收证明。 |
| `full_source_joint_infinity_feasibility.md` | 本轮重点重读文本 90–309：完整径向定义、加性余项、真实整数、(21)–(24)；同时看到末尾既有 ledger。初次混合返回的开头历史表有截断，未作为重读原历史。没有重新推导乘积或访问历史镜像。 |
| `singular_source_balance_architecture.md` 及其 ledger | 本轮读所需的 P/JP／全锥锁相段，及 ledger 的版本／原始文件范围。旧稿的“待 gate”时间状态由新鲜 e4 statement 更新，不反向降级当前接受。 |
| Poltoratskii 作者稿 | 本地 `poltoratski-1993-boundary-author.txt` 288–387：Lemmas 1.2–1.3 及正情形证明、Harnack 锥推广。复用既有原件，未重复下载；不使用其他章节的新结论。 |
| Jones–Poltoratski 正刊 | 本地 `jones-poltoratski-2004-asymptotic.txt` 1–170：核定义、Theorems 1.1–1.2；430–665 包含 §3 的全部承重证明，另读 200–370 的径向／锥比较背景。未声称通读全篇 §4。定向勘误检索未发现本接口的更正，非“保证无勘误”。 |
| Goldstein–Schlag 正刊 | 新下载上述 139 页正式 PDF，一次提取为同名 `.txt`；实际读 545–662，对应 pp.347–349，Definition 2.1、Lemma 2.4 全文与证明。未阅读或调用 Schrödinger 主结论。arXiv 版本页核对 v3；定向更正查询未见该引理更正。 |
| MCP 与 web 检索 | theorem-search 用完整公共表述检索 Cartan 小值集／正调和比值；返回近邻不匹配结果，未据此声称无文献。web 只定向查询 Cartan 例外复杂度、Nevanlinna/relative-Fatou 与上述题名版本，随后读正式论文。未采纳搜索摘要、书籍转载站或无关概率版定理。 |

新保存文件：`literature/papers/goldstein-schlag-2011-resonances-annals.pdf` 与 `.txt`。PDF SHA256：`22b3593ec6523431460fc168381a02060636ba2e980bb7c2e2e0a6c5d646fb6e`。

本轮没有额外 actor、数学计算、事实提交、物理构造、向外消息或发布。PDF 下载、文本提取和文档写入仅为本地阅读记录。所有新推导和解析弱化模型均保持 advisory，不是实际 \(q\) 的实现，也不是固定二维目标的反例或完成证明。
