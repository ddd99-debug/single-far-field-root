# R014 MAIN001：原双壁的实变分、完整核相容与未消入射缺陷

2026-10-20。原 main `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`，
problem `cb2d/CB2D-R001-20261016`。RH_MODE=RETHLAS_ONLY；
本轮 **TERMINAL_DUAL_TRACK** 同时允许完整唯一性及精确原平面反例。
请求 gpt-6-astra/ultra，实际后端权重 UNKNOWN。
activation `CB2D-R014-20261020T150352Z-e3558c10`；
原 T0 15:03:52Z、HARD_END 21:03:52Z 不变。

**阶段 verdict：CHECKPOINT。** 这是第一份主控作者推导，不是整轮终止，
没有完整 U/B 候选或认证近根。本稿针对同一实际原场同时检查证明与构造接口：
一些显见共振／相位阻碍是精确相容；真正的实控制及出射 Cauchy 匹配未付。
全部新计算为 AUTHOR_RESEARCH，按 **D** 登记，不冒称新的 P 排除。

## 1. 固定对象、空间和依赖

原 \(k>0,d\in S^1\) 在材料前固定，\(p=e^{ikd\cdot x}\) 系数为一。
取一件原合法 \(C^\infty\) Jordan 材料 \(D_-\)，
\(\Gamma=\partial D_-\)，实际 \(U=p+s\)，
\[
 LU=0,\quad L=\Delta+k^2,\quad U|_\Gamma=0,\quad
 q=\partial_{\nu_-}U,\qquad \nu_-\text{ 指向自身流体}.
 \tag{1.1}
\]
另取正分离的完整光滑 Jordan 试验壁 \(\Sigma=\partial D_+\)，
\(\overline{D_-}\subset D_+\)，置
\[
 A=D_+\setminus\overline{D_-},\quad
 T=U|_\Sigma,\quad b=\partial_{\nu_+}U|_\Sigma,\quad
 n_A|_\Gamma=-\nu_-,\ n_A|_\Sigma=\nu_+ .
 \tag{1.2}
\]
目前 \(T\) 不必为零，\(b\) 也不假设非零。所有 \(q,T,b\) 来自这个实际
原问题；没有自由密度或另一入射。精确构造若达到 \(T=0\)，R013 MAIN002
§9 的已核对证书给 \(D_-\ne D_+\) 的同一完整原远场。这是充分证书，不预设
这样的 \(\Sigma\) 存在。一般 X2 不由本环域识别隐藏场。

同时记第二件**原合法材料** \(D_+\) 对同一 \(p\) 的真实正问题为
\(U_+=p+s_+\)，真实外壁密度为 \(q_+=\partial_{\nu_+}U_+\)。
非根时 \(b=\partial_{\nu_+}U_-\) 是内障碍场在试验壁的导数，
**不能把 \(b\) 直接称为 \(q_+\)**。§5.2 将从完整外域唯一性逐项支付它们的
差。根处两实际外场才相同，届时 \(b=q_+\)。

内、外材料壁取实法向图速度 \(h,g\in C^\infty(\mathbb S^1;\mathbb R)\)。
固定一套正常坐标，所有迹拉回原壁。每次微分在足够小的光滑图邻域内进行，
以保持正 reach、正间距及嵌入性；未给任何有限步迭代的统一安全界。
弱表述使用 \(H^{1/2}\) 值迹与 \(H^{-1/2}\) 法向迹；下面当前光滑环域的
所有被用测试实际上光滑到完整壁。完整共振空间记
\[
 \mathcal K_A=\{\phi\in H^1_0(A;\mathbb C):L\phi=0\}.
 \tag{1.3}
\]
它可以为零或有任意允许的有限维数，不选简单谱，不对 \(k^2\) 作非共振限制。

实际使用的旧结果仅为：原正问题及完整二维源规范；R013 §9 的条件性实现。
R013 有限纤维作为已接受部分工具保留，本稿不重新证明它，也不从固定纤维
限制共同远场随两材料一起变化。R013 MAIN003 的原列及能量残余保持；
本稿不靠旧相消预算给一个不存在的新符号。

R013 MAIN002/003/004 与既有全读身份相同；本次另重读 MAIN002 完整 §9、
MAIN004 开头范围，全文读取新的 R013 REPORT/REVIEW_SCOPE 以及 R001
完整源、勘误。C023 仅读三维陈述作历史筛查。C093 仅读结果范围；
C095 仅完整读 excerpt 的 Module II。该模块依赖的完整旧 N/R/J/K 逆未在
本次读到，**不使用它的逆或度数定理**，更不将分离三维环面移到平面 Jordan。

## 2. 真实导数的支付，不以自由复迹替代实速度

### 2.1 前向响应为何可微

沿给定的光滑正常图路径，原正问题可由完整 combined-field
\(\mathcal D_k-i\eta\mathcal S_k\)，实 \(\eta\ne0\)，构造。约定双层值跳
\(v^+-v^-=\mu\)，单层导数跳
\(\partial_\nu S\mu|_+-\partial_\nu S\mu|_-=-\mu\)。
若该组合的外侧值迹零，出射唯一性给外场零；内侧有
\(v^-=-\mu,\ \partial_\nu v^-=i\eta v^-\)。
内能量的虚部迫内边界值零，继而 Cauchy 唯一性给内场及 \(\mu\) 零。
原光滑曲线上的第二类边界算子为 Fredholm 指数零，故全 \(k>0\) 可逆。
这里没有逆内部 Dirichlet 共振空间。

在固定壁参数中，差向量写成
\(\gamma_t(s)-\gamma_t(s')=(s-s')a_t(s,s')\)，\(|a_t|\ge c>0\)。
完整 Hankel 弱奇性分解为固定 \(\log|s-s'|\) 乘光滑系数及光滑余项；
双层法向分子在对角二阶消失。对一个给定光滑路径，在固定有限
\(C^{m,\alpha}\) 尺度上所需参数导数仍有同一可积对数核及光滑系数。
保留足够多的空间导数后，参数 Taylor 余项在算子范数可控。
局部 resolvent 恒等式遂给两次参数微分，场在固定流体紧集与拉回壁迹上
可微。此处只需每个给定路径的局部微分，不宣称任意控制的全局一致逆、
解析宽度估计或 Newton 收缩。

### 2.2 一阶迹

内材料变化产生的 Euler 导数 \(W_h\) 是唯一实际出射解
\[
 LW_h=0\text{ in }G_-,\qquad W_h|_\Gamma=-h q .
 \tag{2.1}
\]
由 \(U_t(\gamma_t)=0\) 和原壁切向导数零直接得到此迹。
固定 \(p\) 使 \(W_h=\dot s\) 出射；不对总场施加出射条件。
外试验壁移动则
\[
 \boxed{D\mathcal T[h,g]=W_h|_\Sigma+g b.}
 \tag{2.2}
\]
所有空间位置和全部层势均移动到同一实际问题，不新增物理加载。
一次线性全迹校正要求
\[
 T+W_h|_\Sigma+g b=0.                         \tag{2.3}
\]
只在 \(b\ne0\) 的区域，它等价于
\[
 \operatorname{Im}[(T+W_h)\bar b]=0,\qquad
 g=-\operatorname{Re}[(T+W_h)\bar b]/|b|^2.     \tag{2.4}
\]
在 \(b=0\) 上必须保留 \(T+W_h=0\)；从 (2.4) 得到的 \(g\) 还须有完整
实光滑延拓。不能删掉这些点，也没有在全壁除以 \(b\)。

## 3. 精确通量支付了什么：根与非根必须分开

由 \(\operatorname{div}\operatorname{Im}(\bar U\nabla U)=0\)，完整环域两壁积分：
\[
 \boxed{\operatorname{Im}\int_\Sigma\bar T b\,ds=0.}
 \tag{3.1}
\]
内壁项为零因为整个 \(U|_\Gamma=0\)。这是试验壁上**实际残差**的恒等式，
不需要 \(T=0\)，也不把残差逐点置零。

对 \(U,W_h\) 的完整双线性 Green 计算（第二场共轭）给
\[
 \boxed{\int_\Sigma(W_h\bar b-\bar T\,\partial_{\nu_+}W_h)\,ds
       =-\int_\Gamma h|q|^2\,ds.}
 \tag{3.2}
\]
原法向与环域内壁法向反向，决定右边负号。因此
\[
 \boxed{\int_\Sigma\operatorname{Im}(W_h\bar b)\,ds
       =\operatorname{Im}\int_\Sigma\bar T\,\partial_{\nu_+}W_h\,ds.}
 \tag{3.3}
\]
**精确根 \(T=0\)** 时，实算子
\(\mathcal L_\perp h=\operatorname{Im}(W_h\bar b)\) 的常数配对为零；
非根时右侧未消。将根处的余核身份外推到每次迭代会漏掉此项。
虽然 \(-\operatorname{Im}(T\bar b)\) 的全壁积分由 (3.1) 为零，
它是否在当前 \(\mathcal L_\perp\) 的完整实像中并未因此解决。

再核对移动法向与弧长，取 \(\kappa=\operatorname{div}\nu_+\)
（圆形向外法向时 \(\kappa=1/R\)）：
\[
 \dot b=\partial_\nu W_h+g\,U_{\nu\nu}-g_s T_s,\quad
 \dot{ds}=\kappa g\,ds,\quad
 U_{\nu\nu}=-\kappa b-T_{ss}-k^2T.             \tag{3.4}
\]
对 (3.1) 求导时，除了
\(\operatorname{Im}\int(\bar W_h b+\bar T\,\partial_\nu W_h)\)，
其余项的积分为
\[
 \int_\Sigma
 \{g|b|^2-g\bar T T_{ss}-g_s\bar T T_s-k^2g|T|^2\}\,ds
 =\int_\Sigma g\{|b|^2+|T_s|^2-k^2|T|^2\}\,ds\in\mathbb R.
 \tag{3.5}
\]
这里使用**完整闭壁**无端点的分部积分，所有曲率项已经配对；
故导数正好回到 (3.3)。没有额外相位矛盾，也没有丢移动评价项。

## 4. 所有共振核的实际残差矩与实相位湮灭测试

对任意 \(\phi\in\mathcal K_A\)，记
\[
 r_-(\phi)=\partial_{\nu_-}\phi|_\Gamma,\qquad
 r_+(\phi)=\partial_{\nu_+}\phi|_\Sigma .
 \tag{4.1}
\]
Green 与两条完整零迹 \(\phi|_{\partial A}=0\) 给
\[
 \boxed{\int_\Sigma T\,\overline{r_+(\phi)}\,ds=0.}
 \tag{4.2}
\]
这是真实原残差的全核正交，未替换它为可自由指定的误差。

若 (2.3) 可解，则 \(W_h\) 的两个边值为 \(-hq,-T-gb\)，因此
\[
 \boxed{\mathcal B_\phi(h,g):=
 \int_\Gamma hq\,\overline{r_-(\phi)}
 -\int_\Sigma gb\,\overline{r_+(\phi)}=0
 \quad(\forall\phi\in\mathcal K_A).}             \tag{4.3}
\]
右侧中本会出现的 \(T\) 矩已由 (4.2) 精确消掉；不是被任意投影。
这些条件仅为环域 Dirichlet 问题的兼容。完整出射实现还需 §5。

**可显式识别的一类实余核。** 若 \(\lambda\) 是完整外壁上的实光滑函数，
\(\phi\in\mathcal K_A\) 满足
\[
 r_+(\phi)=\lambda b,\qquad
 \operatorname{Im}\big(q\,\overline{r_-(\phi)}\big)=0
       \text{ on all }\Gamma,                       \tag{4.4}
\]
则直接从 (4.2) 及对 \(W_h,\phi\) 的 Green 式得
\[
 \int_\Sigma\lambda\,\operatorname{Im}(T\bar b)=0,\qquad
 \int_\Sigma\lambda\,\mathcal L_\perp h=0
       \quad\text{对每个实 }h.                      \tag{4.5}
\]
该推导不除 \(q,b\)，因而覆盖其零点。它表明这类真正同源共振湮灭子
同时消去目标实际右端，不能凭其存在排除校正。没有声称 (4.4)
列尽余核、像闭合、任意右端可解或估计一致。
在精确根上 \(\phi=U|_A,\lambda=1\) 是这一类的一个实际成员。

在根处写 \(U=u+iv,\ Q_-=(\Re q,\Im q)^T,\ Q_+=(\Re b,\Im b)^T\)。
对 \(\phi=U,\bar U\)，(4.3) 准确变成
\[
 \int_\Gamma h|q|^2=\int_\Sigma g|b|^2,\qquad
 \int_\Gamma hq^2=\int_\Sigma gb^2,
 \tag{4.6}
\]
等价于三个实条目
\[
 \boxed{\int_\Gamma hQ_-Q_-^T=\int_\Sigma gQ_+Q_+^T.}
 \tag{4.7}
\]
两相及交叉项未删。若 \(\dim_{\mathbb C}\mathcal K_A=m\)，全 (4.3)
是至多 \(2m\) 个实矩；在根处其中 \(\operatorname{Im}\mathcal B_U\)
作为实速度泛函恒零，故独立秩至多 \(2m-1\)。这是确切秩上界，
不是维数计数推出存在。其余全部核条款继续保留。

## 5. 核正交以外的完整出射 Cauchy 条件

### 5.1 不把环域解自动接成原流体解

固定实 \(h,g\)，设 \(c=-T-gb\)。
在光滑有界环域，(4.2)–(4.3) 恰是存在解
\[
 Lv=0,\qquad v|_\Gamma=-hq,\quad v|_\Sigma=c           \tag{5.1}
\]
的全 Dirichlet Fredholm 条件：先取光滑边值延拓，零迹修正以
Dirichlet Laplacian 的完整核正交为条件；所有解为 \(v_0+\phi\)，
\(\phi\in\mathcal K_A\)。不将此解唯一化为一个被逆掉的共振模。

令 \(\Lambda^+_\Sigma\) 为真实完整外域 \(G_+\) 的出射 DtN，法向从
\(D_+\) 指向外流体。它是数学前向算子，不是原测量额外提供的全 DtN 数据。
将 (5.1) 与外部出射 Dirichlet 解 \(E^+_\Sigma c\) 拼接，值迹相同，
但分布源是
\[
 \boxed{\mathcal J(v,c)=\Lambda^+_\Sigma c-\partial_{\nu_+}v
       \quad\text{乘 }\delta_\Sigma.}                \tag{5.2}
\]
这个界面在原 \(G_-\) 的实际流体中，不是可隐藏的共同核心，必须严格为零。
不存在“只要全核相容就已是实际 \(W_h\)”的结论。

反之，若存在 (5.1) 的解并且 \(\mathcal J=0\)，弱粘合在 \(\Sigma\)
无源，内壁迹为 \(-hq\)，整体出射。原外域唯一性使它恰为实际 \(W_h\)。
故 **(4.3) 加 (5.2) 的完整消失**，而非只投影若干法向矩，
与 (2.3) 的实际校正等价。有限核的全部系数要用于
\[
 \partial_{\nu_+}v_0+
       \sum_{\ell=1}^m a_\ell r_+(\phi_\ell)
       =\Lambda^+_\Sigma c
 \quad\text{于完整 }H^{-1/2}(\Sigma),                 \tag{5.3}
\]
不是只在有限测试上成立。

### 5.2 将原单位入射显式放进未消项

写 \(v=-U+V\)。则 \(V\) 的环域问题为
\[
 LV=0,\quad V|_\Gamma=-hq,\quad V|_\Sigma=-gb .
 \tag{5.4}
\]
完整原外场在 \(G_+\) 满足
\[
 b-\Lambda^+_\Sigma T
   =(\partial_{\nu_+}-\Lambda^+_\Sigma)p=:r_p .
 \tag{5.5}
\]
全部 \(s\) 的 outgoing Cauchy 项在此精确消掉，而 \(p\) 不能删。
这里还有一个必须支付的**两套真实原源**识别。因为
\(s_+|_\Sigma=-p\)，
\[
 q_+=\partial_{\nu_+}p+\Lambda^+_\Sigma(-p)=r_p.
 \tag{5.5a}
\]
等价地，两个真实总场的入射恰相消，故在它们真正共同的完整外域 \(G_+\)
\[
 U_--U_+=E^+_\Sigma T,\qquad
 b-q_+=\Lambda^+_\Sigma T,\qquad
 F_--F_+=\mathcal F^+_\Sigma T .                \tag{5.5b}
\]
\(\mathcal F^+_\Sigma\) 是完整出射 Dirichlet 解的远场，不是有限角采样。
这些等式由值迹及出射唯一性得到，没有把 \(U_+\) 继续进环域。
因此本稿右端 \(r_p\) 恰为第二完整合法材料的实际原单位波密度 \(q_+\)，
而非自由入射控制。其对原 \(p\) 的依赖在 (5.5a) 中不可删除。
将 (5.4) 代入 (5.2) 得决定性关系
\[
 \boxed{\mathcal J
 =r_p-\partial_{\nu_+}V-\Lambda^+_\Sigma(gb).}
 \tag{5.6}
\]
因此实际实校正还要求
\[
 \boxed{\partial_{\nu_+}V+\Lambda^+_\Sigma(gb)=r_p=q_+,}
 \tag{5.7}
\]
其中 \(V\) 同时满足完整 (5.4) 及全部共振相容。此处右端准确保留
原输入的 incoming 内容，左端又依赖完整实际 \(q_-\) 以及
\(b=q_++\Lambda^+_\Sigma T\)，不能自由指定。
这条式子是本次在同一对象上进一步支付的 Cauchy 接口，尚不是分离不等式
或右逆。它没有由零矩、有限纤维或同一 Green 恒等式自动求解。

最简单的失败校正是只在环域取 \(v=-U\)：它确实取消整个 \(T\)，
内壁也零，而且满足全部 (4.2)，但它的实际流体界面源恰为
\(\mathcal J=r_p\)。不能将该补片叫作出射 shape correction。

对一条半径 \(R\) 的圆形试验壁（包含原内材料，不把其变为圆盘）可明确
核对每个整数模。取角原点沿 \(d\)，
\[
 p_n(R)=i^nJ_n(kR),\quad
 \Lambda_n^+=k\frac{H_n^{(1)\prime}(kR)}{H_n^{(1)}(kR)},\quad
 \boxed{(r_p)_n=\frac{-2i\,i^n}{\pi R H_n^{(1)}(kR)}
                  \quad(n\in\mathbb Z).}             \tag{5.8}
\]
这是 \(J_nH_n'-J_n'H_n=2i/(\pi kR)\) 的原符号；
每个模均非零，所有正则 Hankel 部分保留。
大阶 \(1/H_n\) 的 factorial 衰减使它是完整光滑边界函数，非有限模数据。
在圆心 \(o\ne0\) 时整式多原相位 \(e^{ikd\cdot o}\) 并按相同角度标记；
不改变原单位输入。一般 \(\Sigma\) 上 \(r_p\ne0\)：若为零，\(p\) 在
外域的 Cauchy 数据与某出射解相同，唯一延拓迫原平面本身出射，矛盾。

**不能过度解释 (5.8)。** 右端非零不等于它不在左边实际可达集中。
若精确双壁根存在，\(T=0,\ h=g=0,\ V=U|_A\) 就给
\(\partial_\nu V=b=r_p\)。该完整核向量准确支付它。
因此用“原输入每模非零”直接排除根仍是循环推断。
另一方面，只支付 annular Fredholm 条件尚未产生这个实际 \(V\)，故构造
还欠完整 (5.7)，不是已得到一个可认证近根。

## 6. 二阶真实形变：辐射正量为何不能从两壁差中单独取出

本节**条件于精确根** \(T=0\)，且给定实一阶 \(h,g\) 使
\(W:=W_h\) 满足 \(W|_\Sigma=-gb\)。不假设这种根已经找到。
在固定正常坐标，以
\[
 x_t=x+t h\nu_-+\tfrac12t^2a\,\nu_-+O(t^3),\quad
 y_t=y+t g\nu_++\tfrac12t^2c\,\nu_++O(t^3)
 \tag{6.1}
\]
表示两壁，\(a,c\) 也必须实。若二阶可继续，Euler 二阶导数 \(Z\) 出射，
满足 \(LZ=0\)。完整零迹的二次微分与
\(U_{\nu\nu}=-\kappa q\)（零壁上的切向项为零）给
\[
 Z|_\Gamma=-a q-2h\,\partial_{\nu_-}W+\kappa_-h^2q,\quad
 Z|_\Sigma=-c b-2g\,\partial_{\nu_+}W+\kappa_+g^2b.
 \tag{6.2}
\]
无 \(q,b\) 除法。全部 \(\phi\in\mathcal K_A\) 于是要求
\[
 \begin{split}
 \mathcal B_\phi(a,c)
 &=\int_\Gamma\kappa_-h^2q\,\overline{r_-(\phi)}
   -\int_\Sigma\kappa_+g^2b\,\overline{r_+(\phi)}\\
 &\quad-2\left[
   \int_\Gamma h\,\partial_{\nu_-}W\,\overline{r_-(\phi)}
   -\int_\Sigma g\,\partial_{\nu_+}W\,\overline{r_+(\phi)}
          \right].
 \end{split}                                           \tag{6.3}
\]
这是真实二阶右端；剩余核条款未被一次通量计算消掉。

取 \(\phi=U\)。由于 \(h\bar q=-\bar W|_\Gamma\)，
\(g\bar b=-\bar W|_\Sigma\)，方括号**完整地**等于
\[
 \int_{\partial A}\bar W\partial_{n_A}W
   =\int_A(|\nabla W|^2-k^2|W|^2)=:\mathcal E_A(W)\in\mathbb R.
 \tag{6.4}
\]
故
\[
 \boxed{\int_\Gamma a|q|^2-\int_\Sigma c|b|^2
 =\int_\Gamma\kappa_-h^2|q|^2-\int_\Sigma\kappa_+g^2|b|^2
       -2\mathcal E_A(W).}                            \tag{6.5}
\]
它保留曲率和不定 Helmholtz 能量，没有固定符号。
虚部这个显见二阶障碍自动为零，而非一个正辐射矛盾。

确切检查各壁的原出射量：若 \(A_W\) 是 \(W\) 的完整远场，则
\[
 \operatorname{Im}\int_\Gamma\bar W\partial_{\nu_-}W
 =\operatorname{Im}\int_\Sigma\bar W\partial_{\nu_+}W
 =\frac{\|A_W\|_{L^2(S^1)}^2}{8\pi}.
 \tag{6.6}
\]
两者分别对真实完整外域应用出射能量恒等式；\(\Sigma\) 外没有源。
代回 \(W=-hq,-gb\)，(6.3) 的两个相应虚部都是
\(-\|A_W\|^2/(8\pi)\)，在差中恰好相消。
删除其中一壁才会制造伪矛盾。对 \(\phi=\bar U\) 方括号则是
\(\int_A(\nabla W\cdot\nabla W-k^2W^2)\)，一般复数；
这及其它全部核右端依然要由实 \(a,c\) 支付，未证明可解。
二阶也还须 (5.2) 型的完整法向匹配及后续非线性控制。

## 7. 精确原输入一致性反检验：同时平移不是固定纤维路径

应用本地 construct-counterexamples 技能检验的是
“有限纤维应使联合双壁导数无核／共同 \(F\) 不能移动”的危险推断，
不是先假定一个真实反例已存在。

**条件于任一假设合法双壁根**，对常向量 \(v\in\mathbb R^2\)，
\[
 U_t(x)=e^{ikt\,d\cdot v}U(x-tv),\quad
 D_{\pm,t}=D_\pm+tv,\quad
 F_t(\theta)=e^{ikt(d-\theta)\cdot v}F(\theta)
 \tag{7.1}
\]
保留同一个原 \(p(x)\)、全部两壁零迹、源严格位置和原 outgoing 条件。
真实 \(q_t=e^{ikt d\cdot v}q(\cdot-tv)\)，不是换自由密度。
\[
 h=v\cdot\nu_-,\quad g=v\cdot\nu_+,\quad
 W=(ikd\cdot v-v\cdot\nabla)U
   =(ikd\cdot v-v\cdot\nabla)s.                        \tag{7.2}
\]
因此 \(W|_\Gamma=-hq,\ W|_\Sigma=-gb\)，给联合导数的精确核方向，
全部 (4.3)、(6.3) 在相应真实二阶路径上相容。
非零 \(v\) 时
\(\dot F=ik(d-\theta)\cdot v\,F\not\equiv0\)：原非空材料 \(F\ne0\)，
在其非零开角弧上线性函数不能恒等于零，除非 \(v=0\)。
这准确说明有限**固定**纤维不禁止共同 \(F_t\) 变化的联合路径。
没有从 (7.1) 得到种子；没有声称已构造一个实际原不同对。
该条件对称性测试不反驳唯一性命题本身。

## 8. 已付信息、第一断点与下一实际步骤

本次较旧 R013 的实际新增工作，是对新授权的联合实校正作了以下完整计算：

1. 根处和非根处的相位余核不同，(3.3) 保留确切残差–导数项；
   (3.4)–(3.5) 支付移动法向、曲率及完整闭壁积分。
2. 全核实际残差矩 (4.2)、实湮灭子 (4.4) 的右端兼容 (4.5)，及
   两相完整矩阵 (4.7)，没有删除一个 resonant mode。
3. annular Fredholm 与真实 exterior correction 的差为 (5.2)，
   改写后是第二完整材料的实际原密度 \(q_+=r_p\)，见 (5.5a)–(5.7)，
   圆形外壁的全部模由 (5.8) 支付。非根时 \(b-q_+=\Lambda^+_\Sigma T\)
   保留，没有混用两个原场。
4. 二阶实形变条件 (6.3) 的显见虚部由同一完整辐射量相消，
   实部仍保留 (6.5)；并未从“相消”推出全实可达性。

这些是标准接口的作者级精确推导和方法边界；不登记为完整分支、新全类
排除、B 或 N。尤其没有一个带完整残差界、实修正估计、全部尾项及正安全量
的候选根。原有限性保持已有证据范围，C023 不能变成二维逆。

**唯一第一未证箭头（本路线）：**
\[
 \boxed{\text{一个具体原 }(D_-,\Sigma,T)\text{ 的自动核/通量兼容}
 \ \Longrightarrow\
 \text{真实实控制 }(h,g)\text{ 支付完整 (5.7) 及可控非线性修正，}
 \text{或有原源证据排除它。}}
 \tag{8.1}
\]
所欠不是单独写出 \(\mathcal L_\perp\) 的名字，而是同一个实际右端
\(r_p=q_+\)、两完整源 \(q_-,q_+\)、非根项 \(\Lambda^+_\Sigma T\)、
全 \(\mathcal K_A\) 和外部 DtN 的方程。
以 (4.3) 单独替代它会在原流体中留下非零 \(\mathcal J\)；用任意复杂密度
付它则会失去原实形变。零点处还须支付光滑实 \(g\)，不能局部相除结束。

**单一下一决定：** 保留此完整第一稿供独立首稿交换，继续 R014；
收到 P/C 的真实冻结候选后，在其具体原几何上计算 (5.6) 的完整缺陷，
并核对所用实控制是否支付 (4.3)/(6.3) 和全 Cauchy 匹配，而不是仅测试
被 (4.2)/(4.5) 自动消去的矩。若没有该类候选的可执行输入，下一主控
子回合须按实际新稿选择实质不同机制；本次不宣布早停条件已经满足，
不制造一个无新输入的小例子充作第二轮攻击。

| 范围 | 当前准确状态 |
|---|---|
| U 完整一般唯一性 | UNPROVED |
| B 原平面精确不同材料对 | NOT_CONSTRUCTED |
| N 可认证、可继续非对角近根 | NOT_ESTABLISHED |
| P 完整一般分支／实际减少目标义务 | 本阶段无新增 |
| D | 本稿全部联合实导数、全核／相位、完整出射缺陷及二阶诊断 |
| N2、X2、X0、M | 各自 UNPROVED；只研究一个明确严格嵌套接口 |
| 原纤维有限 | 复用 R013 准确部分结论，不重证或升为 singleton |
| 旧 R005 C 及 R007/R008/R010/R011 | 原 S、μ、类别及审查范围不变 |
| 原 R009/R012 失败链 | 保持准确失败；没有按新名称宣称其余项消失 |

## 9. 复现与证据边界

依次检查 (3.2) 两壁法向、(4.2) 全核测试、(5.2) 的法向跳源、
(5.5) 保留原 \(p\)、(5.8) 的 Wronskian、(6.2) 的零壁二次 Taylor
以及 (6.6) 的 \(1/(8\pi)\) 原辐射常数，即可复算本稿，无有限模数值。
Hankel 势从始至终是完整 \((i/4)H_0^{(1)}\)，所有正则／对数部分保留；
没有把 \(ph\) 当齐次场，若测试使用它，须保留
\(L(ph)=p(\Delta h+2ikd\cdot\nabla h)\)。
所有模型为本原 main，没有子模型、物理辅助入射或控制操作。
按本轮覆盖条款不重试 memory/search，不直接写存储；
固定文件保存不声称 native persistence 成功。
