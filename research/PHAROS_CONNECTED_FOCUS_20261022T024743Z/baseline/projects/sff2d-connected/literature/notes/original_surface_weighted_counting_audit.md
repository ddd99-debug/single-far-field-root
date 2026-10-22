# U2：原曲面 Green 加权投影计数与面积接口审计

2026-10-22（香港时间）；sub5，同一 helper home。
执行 [指定任务](../../tasks/helper_original_surface_weighted_counting_20261022.md)。
**以下新增恒等式、适用性分析和建议全部为 ADVICE，未经 verifier 接受，不是 fact 或 predecessor。**
只审本接口，不重做 whole-portfolio 审计，不修改原对象或主记录。

**裁决：建议新工人首探针 0 个。** 原曲面确实可定义最小正 Green 函数；候选加权计数与原盘计数可以精确对接，无须有限价、有限端或永久 tract。这解决的是工具的合法性。它没有从完整实际源得到所需半阶尾上界。

本次比旧报告多出的具体理解是：投影计数的分布 Laplacian 含有**原 Mixed 端点分布**。把 Green 加权曲线 current 当成闭 current，或在非 proper 投影下无边界地交换微分与推前，恰好会删掉这个尚待控制的项。Poincaré–Lelong、Siu、Jensen 与 covering-surface 工具各自的真实第一缺口列在下文；没有把这些缺口改名为探针。

## 1. 原对象和证据边界

使用 native **62d3bf00a06845a8** 一次选定的实际
\(D,\Gamma,G,G^*,q,a_0,\rho,C,S,\mathfrak n=(z,w),R,s_0,\pi\)。
\(\pi:\Delta\to S,\pi(0)=s_0\)，\(Z=z\circ\pi,W=w\circ\pi\)，
\(\mu=\beta_*m,m=d\theta/(2\pi)\) 始终不变。
为避免把场的相位常数与计数目标值混用，下面以 \(\xi\) 表示目标平面变量。
设 \(a_*:=\bar a_0,w_0:=w(s_0)\)。

\(q=\partial_{\nu_D}U_D\) 是完整原单位平面波的实际密度，不可自由选取。
\(J,E_k,E_k^c,l_a,l_a^*\) 取 native62(1) 的完整定义，
\(E_k^c=E_k-iJ/2\)。两行保留为
\[
\begin{split}
p=e^{\lambda z+\eta w}
 &=\int_\Gamma\left[E_k(t_a)-\frac{J(t_a)}{4\pi}
       \{R+l_a(z)+l_a^*(w)\}\right]q(a)\,ds_a,\\
p^{-1}
 &=\int_\Gamma\left[E_k^c(t_a)-\frac{J(t_a)}{4\pi}
       \{R+l_a(z)+l_a^*(w)\}\right]\bar q(a)\,ds_a,\\
t_a&=(z-a)(w-\bar a),\qquad
e^R=(z-a_0)(w-a_*).
\end{split}                                                     \tag{1}
\]
其中 \(\lambda=(ik/2)e^{-i\alpha},\eta=(ik/2)e^{i\alpha}\)。全部壁、全部源项、物理共轭行和原到达整数仍在 (1) 中。

本轮直接回读 native62、**45afb76ace565c1e**、**0e9e4b0317bb0e20** 的完整接受陈述。62/45 给有限 a.e. 原到达及
\[
\log\frac{|W-a_*|}{\rho}
 =P\!\left[\log\frac{|c-a_*|}{\rho}\right],
\qquad \log\frac{|c-a_*|}{\rho}\in L^1_+(\mu),             \tag{2}
\]
并有反射版本；没有半阶矩。0e9 的接受陈述仍有严格嵌套入口，其完整双行分析消费者在一般 62 对象上的重新执行沿用 [返回能量审计](original_return_energy_two_row_audit.md) 的 ADVICE 范围，不扩写该 fact。

目标记为
\[
T_{1/2}=\int_{\mathrm{Mixed}_z}\sqrt{1+|c|}\,d\mu
       +\int_{\mathrm{Mixed}_w}\sqrt{1+|b|}\,d\mu<\infty. \tag{3}
\]
反射和非 Mixed 部分的紧性使它等价于
\(\int|c-a_*|^{1/2}d\mu<\infty\)。这里的 \(H^{1/2}\) 是 Hardy 指数。

## 2. Green 函数存在，不由“通用覆盖是盘”单独推出

在任意曲面上，盘作为通用覆盖并不单独保证最小正 Green 函数存在。本题另有实际输入：
\[
b_S(s)=\frac{\rho}{w(s)-a_*}
\]
是非恒定的有界全纯函数，\(0<|b_S|<1\)。这是原坐标和内锚圆盘给出的，不需要新的源估计。

具体地，取 \(b_0=b_S(s_0)\)，
\(\vartheta_b(s)=(b_S(s)-b_0)/(1-\bar b_0b_S(s))\)，
并令 \(m_0\) 是它在 \(s_0\) 的零阶。正超调和函数
\[
-m_0^{-1}\log|\vartheta_b(s)|
\]
在 \(s_0\) 有系数一的对数极点，其他原像处只添正极点。在光滑相对紧耗尽
\(K_j\Subset S\) 上用极小性比较 \(G_{K_j}\)，再单调取极限，给有限的
\(G_S(s_0,s)\)。其他极点处不构成额外 Green 极点：局部边界上已有有限上界，Harnack/最大值原理控制其邻域。故全局 Green 存在。

归一化采用
\(-\Delta G=2\pi\delta\)，盘上 \(G_\Delta(0,\zeta)=\log(1/|\zeta|)\)。
这也符合 [Minda 1987](https://www.acadsci.fi/mathematica/Vol12/vol12pp025-032.pdf) §4 Thm 3 后的结论：无 Green 的曲面到 Green 曲面的解析映射必为常数；本轮同时给出上述实际比较，避免只引用分类名称。

[Marshall 作者稿](https://sites.math.washington.edu/~marshall/math_536/uniformizationII.pdf) Lemma 3 的覆盖公式及其 Perron 证明给
\[
G_S(s_0,s)=\sum_{\zeta\in\pi^{-1}(s)}G_\Delta(0,\zeta).
                                                               \tag{4}
\]
无穷和是有限子和的上确界；不要求 deck 群有限。原文先固定极点的 lifts，利用 deck 不变性和盘 Green 的对称性即得 (4) 的写法。这里必须使用**最小正** Green，而不是任意加了正调和函数的基本解。

不额外断言 \(\{G_S>\epsilon\}\) 相对紧、理想边界处处正则，或存在原曲面的有限型紧化。后面涉及边界时仍用 \(K_j\) 或原盘 \(r\Delta\) 耗尽。

## 3. 全重数计数、coarea 与半阶能量

令 \(m_s(w)=\operatorname{ord}_s(w-w(s))\)。对 \(\xi\ne w_0\) 定义
\[
N_w(\xi)=\sum_{w(s)=\xi}m_s(w)G_S(s_0,s),\qquad
N_{W,r}(\xi)=\sum_{\substack{W(\zeta)=\xi\\|\zeta|<r}}
             m_\zeta(W)\log\frac r{|\zeta|}.
\]
所有 fibers 均计入；可能无限，但离散且可数。因 \(\pi\) 无分歧，(4) 和非负 Tonelli 给
\[
\boxed{N_w(\xi)=N_W(\xi):=\lim_{r\uparrow1}N_{W,r}(\xi).} \tag{5}
\]
这里没有将 \(w\) 当作全局参数。反复绕行的覆盖 lifts 已在 (4) 中相加；在曲面表示中，相应占据权重由 \(G_S\) 承担。不能只数所选图中的一个根。

记 \(dA_w=(i/2)\,dw\wedge d\bar w\)。局部单叶换元、分歧点的零面积和非负 Tonelli 给：对任意非负 Borel \(h\)，
\[
\int_S G_S(s_0,s)h(w(s))\,dA_w(s)
   =\int_{G^*}h(\xi)N_w(\xi)\,dA(\xi).                 \tag{6}
\]
这是真实投影面积，按重数计算；分歧不另添一个“面积原子”，重数已由换元计入。非 proper 性不妨碍**非负积分**的耗尽定义。

[Stanton 1986](https://msp.org/pjm/1986/125-2/pjm-v125-n2-p13-s.pdf) Thm 2、式 (10) 的 Hardy–Stein 公式在有限原盘上给
\[
\int_{\mathbb T}|W(r\theta)-a_*|^{1/2}dm
 =|w_0-a_*|^{1/2}
  +\frac1{8\pi}\int_{G^*}|\xi-a_*|^{-3/2}N_{W,r}(\xi)dA. \tag{7}
\]
系数来自 \(p^2/(2\pi)\) 取 \(p=1/2\)。也可由
\(\Delta|W-a_*|^{1/2}=\tfrac14|W-a_*|^{-3/2}|W'|^2\) 直接核对。
\(W-a_*\) 无零，锚点不在 \(G^*\)，没有遗漏的零点项。

从 (2) 用 Jensen–Fatou 得边界矩等于径向矩上确界；这正是前序返回能量报告已核对的零损失消费者。再用单调收敛，作为扩展非负实数有
\[
\int |c-a_*|^{1/2}d\mu
 =|w_0-a_*|^{1/2}
  +\frac1{8\pi}\int_{G^*}|\xi-a_*|^{-3/2}N_w(\xi)dA
 =|w_0-a_*|^{1/2}
  +\frac1{8\pi}\int_SG_S|w-a_*|^{-3/2}dA_w.            \tag{8}
\]
**因此，所提 Green 加权计数是原目标的准确表示，不是已经得到的上界。**

耗尽版本同样明确：
\[
N_{w,K_j}(\xi)=\sum_{s\in K_j:w(s)=\xi}m_s(w)G_{K_j}(s_0,s)
                 \uparrow N_w(\xi).
\]
有限 \(K_j\) 上的边界项是 \(\int_{\partial K_j}\phi(w)d\omega_{K_j}^{s_0}\)，必须保留。不能仅凭 Green 单调性，把任意无界测试的这些积分换成原端点积分。(8) 的这种换位有 (2) 的专门理由；其他整函数测试、源乘积或绝对 Fubini 没有自动继承它。

## 4. 计数的 Laplacian 准确记录原 Mixed 边界项

令 \(\nu_w=(c)_*\mu\)，\(\nu_{w,r}=(W(r\cdot))_*m\)。有限盘的 Green 公式对每个 \(\phi\in C_c^\infty(G^*)\) 给
\[
\int\phi\,d\nu_{w,r}-\phi(w_0)
 =\frac1{2\pi}\int_{G^*}N_{W,r}(\xi)\Delta\phi(\xi)\,dA. \tag{9}
\]
这里不要求 \(\phi\) 次调和，有限盘上的两边都可积。

准确 Lindelöf 比较为
\[
0\le N_{W,r}\le N_w\le g_{G^*}(w_0,\xi),              \tag{10}
\]
其中 \(g_{G^*}\) 是原外域的**有限极点 Green**。它不是 native62 的无穷远 Green \(g_G\)。可先拉回 \(g_{G^*}(\cdot,\xi)\) 比较有限盘的全部零点极点，再取极限；Minda §3 的 Heins–Lindelöf 分解也给相同不等式，另有非负调和亏项，不能擅设为零。

(10) 给局部 \(L^1\) 控制，\(N_{W,r}\uparrow N_w\)；有限 a.e. 原到达给 \(\nu_{w,r}\to\nu_w\) 对有界连续测试的收敛。故 (9) 的合法极限是
\[
\boxed{\frac1{2\pi}\Delta_\xi N_w
   =\nu_w|_{G^*}-\delta_{w_0}
   =(c)_*(\mu|_{\mathrm{Mixed}_z})-\delta_{w_0}
        \quad\hbox{于 }G^*.}                         \tag{11}
\]
此式按 \(L^1_{\rm loc}\) 代表的分布意义理解，不对每个异常目标值声称无奇异内因子的逐点 Jensen 等号。面积消费者不受这些代表差异影响。推导未用 (3) 有限，也未用有限价。

特别地，除原极点外的正 Riesz 质量**就是**原 Mixed 坐标分布。它不是人工曲线的调和测度，也不是可从 Stokes 中丢掉的“无穷远误差”。原 \(\mu\) 的另一面落在 \(\Gamma^*\)，不出现在 (11) 的开外域测试中。需要 \(z,R\) 的联合信息时须保留曲面上的对应权；单独的 \(N_w\) 只编码这个坐标边缘，不能恢复全部到达整数。

同样，对 \(K_j\) 推前其完整调和测度，也得到 (9) 的对应式；(6)、(10) 保证其在 \(G^*\) 内的极限边界质量仍是 (11)。这精确指出了非 proper 投影下的逸失去了哪里。对半阶无界测试的积分极限，则必须回到 (8)，不能靠局部测度收敛宣称一致可积。

### 与原返回项的对应

沿前序报告固定同一个许可 \(B\) 和原半径 \(r\)。其完整返回核为
\[
\mathcal G_{B,r}=G_{r\Delta}(0,\cdot)
 -\mathbf1_{\Omega_{B,r}}G_{\Omega_{B,r}}(0,\cdot)\ge0.
\]
定义有限盘上的全重数返回计数
\[
\mathcal N_{B,r}(\xi)
 =\sum_{\substack{W(\zeta)=\xi\\|\zeta|<r}}
       m_\zeta(W)\mathcal G_{B,r}(\zeta).
\]
coarea 精确给
\[
\mathsf E_w^z(B,r)
 =\int_{G^*}|\xi-a_*|^{-3/2}\mathcal N_{B,r}(\xi)dA,
\qquad 0\le\mathcal N_{B,r}\le N_{W,r}.                 \tag{12}
\]
这是对原返回能量的换元；既未只数第一次 crossing，也未把离开 \(|Z|<B\) 的路径视为永久离开。与前序报告的
\(J_{B,r}=I_{B,r}+\mathsf E_w^z(B,r)/(8\pi)\) 配合，源主控支付的有限部分仍有统一预算，未付部分仍是 (12) 的上确界。不需要给 \(\mathcal G_{B,r}\) 额外宣称单调性。

## 5. 已知界与真正需要的面积阈值

取 \(T_j=2^jT_0\)，\(T_0\) 足够大，令
\[
\mathcal A_w(T)=\int_{T<|\xi-a_*|<2T}N_w(\xi)dA
 =\int_{\{T<|w-a_*|<2T\}}G_S\,dA_w.                  \tag{13}
\]
整个 fiber 中的所有 \(z\) 都在第二个积分内，不可先截到某个固定有界 \(z\) 区域。
由 (8)，精确尾条件为
\[
\sum_jT_j^{-3/2}\mathcal A_w(T_j)<\infty.               \tag{14}
\]
例如 \(\mathcal A_w(T)=O(T^{3/2-\epsilon})\)、某 \(\epsilon>0\)，是一个更强的可核查充分估计；临界 \(O(T^{3/2})\) 本身不够。

| 已有输入 | 实际支付 | 尚需什么；不允许的替换 |
|---|---|---|
| (10) 的一般全纯映射比较 | 所有重数的 \(N_w\) 有限；紧目标集上加权面积有限。大目标处 \(\mathcal A_w(T)=O(T^2)\)。 | (14) 需要额外半阶以上的壳面积改进或临界可和改进。 |
| native45/62 零对数损失 | (2)、(8) 的边界/径向识别；原对数矩有限。 | 不提供 (14)；Markov 仍只给对数尾尺度。 |
| 完整两行在 \(|z|\le B\) 上的 entire-cosh 主控 | 从头到尾留在该原区域内的盘有指数平方根预算；停止公式中已知部分有界。 | 返回后事件仍在 (12) 或原 \(E_B(T)\)；不是该区域终值的指示函数。 |
| source-face 边缘支配 | \(\mu\{b\in A\}\le\omega_G^{x_0}(A)\)，原 \(G\) 不变。 | 要用它控制大 \(c\)，仍须给源点包络及原尾壳可和界；\(N_w\) 不自动给这个包络。 |
| ambient 完整源增长 | 有限合法区域的全纯性、源核/整源变换上界。 | 未给 \(\mathcal A_w(T)\)，更未给沿原全局参数的有限阶。 |

为什么 (10) 不够：原外域 Green 在 \(|\xi|\to\infty\) 有正有限极限
\(g_G(x_0)\)，由外域共形映射可核对。故将 (10) 代入 (8)，大半径积分只得到常数乘
\(\int^\infty r^{-1/2}dr\)，发散。这个界忠实地包含所有 sheets，仍然只是旧外域 Green 上界。**本轮在此停止该弱版本。**

旧返回报告 §7 的标量模型仍是准确反压力：
\(B(\zeta)=(1-\zeta)/2\)、\(Y=\rho B^{-4}\) 有零对数奇异损失及有限有界逆坐标 Green 能量，倒数的 \(H^2\) 矩却发散。它不是本题实际源，不反驳 (3)；它阻止从一般 bounded-map/容量比较免费删掉逆坐标权重。

## 6. Poincaré–Lelong / Siu 能合法做什么

在原 \(\mathscr P=G\times G^*\) 内，
\(\mathcal D=VH^\#-V^\#H\not\equiv0\)，而 \(C\) 是选定约化分量。
取 \(dd^c=(i/\pi)\partial\bar\partial\)。
[Demailly 作者书，2012-06-21 版](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf)
III(2.15) 给
\[
dd^c\log|\mathcal D|=[\operatorname{div}\mathcal D]\ge[C]. \tag{15}
\]
因此对**紧支撑、非负**投影面积测试，可以用整个源除子的质量控制所选分量质量，不要求先给有限价。正规化在环境紧集上的 proper 性确保这个局部说法合法。这是 current 技术的真实正面输入，不能与以前有限 ends 的失败混为一谈。

但从 (15) 到 (14) 还缺以下三项。

1. **所需全局区域并不紧。** 固定 \(w\) 环带的原像允许 \(z\to\infty\) 或 \(z\to\Gamma\)。双变量紧球中的除子质量不是该原像的完整投影面积。\(V,V^\#\) 已知全纯域是 \(G\times G^*\)，没有整个 \(\mathbb C^2\) 的有限阶延拓；一般光滑源壁处也没有统一解析 collar。
2. **已知势函数与所需权重不同。** Chern–Levine–Nirenberg 的 III(3.3) 使用局部有界 psh 势、两个嵌套紧集和已有 current 质量；III(3.4a) 对 \(dd^cV\) 使用 \(\|V\|_{L^1}\)。不能把有 \(-\infty\) 除子奇性的 \(\log|\mathcal D|\) 当作有界势，也不能把 \(\log^+|\mathcal D|\) 上界未经归一化/边界处理就当完整 \(L^1\) 控制。即使得到紧集质量，也没有因此估计原 \(G_S\) 加权的无界区域。
3. **仅有外在体积增长不供应足够衰减。** 即使额外假设一个非零整定义函数有指数型增长，多变量 Jensen 给的典型球内曲线面积上界只是 \(O(R^3)\)；这是假设更强的示意比较，非本题已付界。它既未覆盖固定 \(w\) 壳的全部 \(z\)，也不达到 (14) 的带 Green 权阈值。没有理由把这种 ambient 质量当成原参数面积已被控制。

### Green 加权后不再是闭 current

原 \(\mathscr P\) 内定义局部有限的正 current
\[
\mathcal T_G=\mathfrak n_*\bigl(G_S(s_0,\cdot)[S]\bigr).
\]
Green 极点的对数奇性可积；\(\mathfrak n\) 在环境紧集上 proper。
但通常 \(d\mathcal T_G\ne0\)，且在 \(\mathscr P\) 内
\[
dd^c\mathcal T_G=-\delta_{\mathfrak n(s_0)}.             \tag{16}
\]
因而 Siu 的**闭正** current 分解/半连续性不直接适用于它。未加权的 \([C]\) 可以用 Siu，却只识别解析分量及其重数；没有给 Green 的占据量或原半阶尾。

设 \(P_w:\mathscr P\to G^*\) 为坐标投影。(6)、(10) 使
\((P_w)_*\mathcal T_G=N_w\) 作为作用在紧支撑面积形式上的 current 有定义。
然而不能据此交换 \(dd^c\) 和推前。Demailly I(2.14)、III(9.1) 的该交换明确需要 proper 支撑，或另证足够的边界消失；本题没有它。
正确式正是
\[
dd^c\bigl((P_w)_*\mathcal T_G\bigr)
 =-\delta_{w_0}+(c)_*(\mu|_{\mathrm{Mixed}_z}),            \tag{17}
\]
而不是只剩 \(-\delta_{w_0}\)。若错误地省掉此项，便会直接推出与 native62 的正 Mixed 质量相矛盾的结论。这里的边界支出已经被 (9) 的有限盘推导定位，不是一个抽象“可能有边界项”的警告。

### 两行 common-zero current 也不自动变成切向能量

在相容对数图上令 \(F_\pm\) 为 (1) 的两条零方程。对每个 \(\epsilon>0\)，
\(\log(\epsilon+|F_+|^2+|F_-|^2)\circ\mathfrak n=\log\epsilon\)，其切向 \(dd^c\) 为零。
奇异极限的自交/限制必须另行定义；已有共同曲线使它不是一个可免费按余维二处理的 proper intersection。Demailly III(8.18) 的 King 公式也保留相应余维假设。
这与旧返回报告的 Gram/Jacobian 核在共同切向上的诊断一致，但本轮检查的是全局 current/面积用途，不再提两行平方相加的椭圆性探针。

### Jensen 权不绕过耗尽和边界

[Demailly 1982 原文](https://www.numdam.org/article/BSMF_1982__110__75_0.pdf) §1 Thm 1、Cor 1–2 用相对紧耗尽和 Stokes，闭正 current 才给相应单调性。2012 书 III(5.3)、(6.5) 的半耗尽版本仍明确要求所用子水平集相对紧。
把 \(-G_S\) 当权：它在曲面上是合适的带极点次调和势，但所需全局子水平集紧性未给；也没有给它在 ambient 全支撑上的相容 psh 权。回到 \(K_j\) 上的 \(-G_{K_j}\) 可以合法使用 Green–Jensen，所得就是 (7)–(8) 连同边界积分。没有一个额外正项自动提供 (14)。

## 7. 面积／容量工具的正面消费者及未付输入

### 一个真正较强的充分条件：原规范积的完整像有有限面积

有一个不需要有限 valence 的可用面积消费者。令
\[
f(s)=e^{R(s)/4}\quad\hbox{于同一 }S.
\]
它全局单值；没有另取曲面或坐标主值根。Stanton 的 Theorem A（Alexander spectral-area inequality）对原盘的每个有限半径给
\[
\int_{\mathbb T}|f(\pi(r\theta))|^2dm
 \le |f(s_0)|^2+\frac1\pi\operatorname{area}\bigl(f(\pi(r\overline\Delta))\bigr)
 \le |f(s_0)|^2+\frac1\pi\operatorname{area}(f(S)).       \tag{18}
\]
这里取完整的盘代数，有限半径函数的 spectrum 恰是其闭盘像，并未把它替换为可能填洞的多项式凸包。有限盘边界像是解析曲线，面积零。故
\[
\operatorname{area}\{e^{R(s)/4}:s\in S\}<\infty          \tag{19}
\]
足以给 \(e^{R/4}\circ\pi\in H^2\)，从而给 (3)：端点上
\(|f|^2=\sqrt{|b-a_0||c-a_*|}\)，一坐标在紧壁、两锚距有正下界。
这是一项**无重数的完整像面积**条件；Stanton 的计数/Green 比较已经处理所有重复覆盖。它与 (14) 的重数加权面积不是同一假设。

(19) 在一般全纯函数类中严格强于 \(H^2\) 有限性。例如
\((1-\zeta)^{-a},0<a<1/2\)，有有限 \(H^2\) 范数而像含无界角区、面积无限；这只说明条件强弱，不是原源反例。
但本轮没有由 (1) 得到 (19)，甚至没有覆盖完整 \(f(S)\) 的有限面积集合。旧固定 \(|z|\) 图的角带不控制全部中间访问；ambient 除子质量也不直接控制这个指数像。因此保留 (18) 作为准确消费者，**不把“证明 (19)”改列为工人首探针**。

### 覆盖曲面面积—边长定理

[de Thélin, arXiv:math/0503136v1](https://arxiv.org/abs/math/0503136v1) 的主定理对紧连通有边界曲面的非恒定全纯映射，使用平均覆盖层数 \(S_f\)、相对边界长度 \(L_f\)，给
\[
\min\{\chi(\Sigma),0\}\le S_f\chi(\Sigma_0)+hL_f.
\]
面积和边长都保留重数；这确实处理非 proper 映射。其证明以分层像、等周估计和 Euler 计数把非完整覆盖片的成本放进 \(L_f\)。不靠永久 tract 或有限端分类。

对原问题使用它，必须先选定有限截断、目标度量和相对边界，再控制全部 \(L_f\)；在曲面耗尽中还要控制拓扑项。若使用原盘截断，可去掉曲面亏格项，却仍有原圆投影的完整边长成本。对 Green 水平层作 layer-cake，也仍需其长度积分及截断误差。
若目标直接选一个 \(w\) 环带，则 \(\chi(\Sigma_0)=0\)，上述 Euler 不等式中的面积项本身消失；要取得负 Euler 目标，须另作穿孔或分解，并支付新增边界。已付源模长上界没有给这些边界长度的可和预算；\(w\) 环带的截断边界还包含其他坐标和源壁方向的退出。改用球面面积只会削弱无穷远权重，不能直接替换 (8) 的 \(|\xi-a_*|^{-3/2}dA\)。本轮没有从该定理得到可消费的原面积估计。

Minda 的容量度量收缩也是真定理，但它比较的是已有曲面的内在度量与投影导数。没有一个已付的原 Green 加权度量面积预算可与之相乘；它不会把旧有界逆坐标能量中的逆四次权重消去。故不另开“容量已经控制返回”的弱版本。

## 8. 与旧工具、历史反压力及原题消费者的关系

本轮与既往工作的真实差别有三项：

- 不从外在阶推 finite ends/finite valence，而是用 (4)–(6) 保留无限 sheets 和分歧；它解决合法计数，不解决大小。
- 不把目标平面窄带当必经路径，而是由 (11)/(17) 显式记录原 Mixed 退出质量；无换测度步骤。
- 把原能量写成全重数曲线面积，核查了正闭 current、proper 推前、Green 权和真实边长各自的假设；(18) 是确切较强消费者，但其输入未从实际源导出。

必须保留的反压力：

1. **固定切片不是曲面参数。** [common-component 筛查](actual_paired_source_common_component_screen.md) 中 \(A_n|_S=e^{\eta w}\) 的限制后增长障碍仍在。对固定 \(z\) 的平方根阶没有给 \(w\) 或限制后系数在全局参数上的小增长；本轮不借小函数/gcd/Ax 定理代付。
2. **人工解析曲线不换 \(S\)。** [新人工曲线审计](actual_analytic_contour_original_cover_audit.md) 的完整单/双层、局部半跳、弧项和整周期全部保留。当前 \([C]\)、\(G_S\) 和 \(\mu\) 均来自原表示；人工源表面的质量/调和测度不自动等于它们。固定人工外侧域仍不能含原壁 Mixed 尾部。
3. **R002/R005/R008 基线不重证。** 实际非零角类、全周期补偿、有限基底 \(R\) 界仍有其正范围；都不供应 (14) 的无界原尾。有限基底已解决部分不重新计算或登记。
4. **C093–C095 的完整物理补偿须保留。** 一般局部输入 section、同一单位平面波下的真实远材料照射和联合反馈闭合是高可信历史机制。二维须重建真实传播/面积尺度；材料和完整边界连通的代价未由局部解析性、被动性或正 current 性解决。单 Jordan 源支持确实支付统一锚点的零绕数，但尚未支付 Green 加权占据量。
5. **C3 的 \(p+h\) 条件性反检验要用在正确层级。** 上一 whole-portfolio 报告 §4 的条件性构造保留了系数一的平面原子，却另含非零有限 Fourier–Bessel 正则场 \(h\)，故余场有 incoming 部分。它不反驳本轮的纯计数恒等式，也不单独反驳半矩可能成立；它反检验任何只凭一般增长、局部双壁或角商类便推出唯一性的消费者。未来仍须保留右端恰为 \(p,p^{-1}\) 及完整 incoming 余项为零。

即使将来 (14) 或 (19) 获得证明，现有下游首先得到的是规范积的 Hardy 控制和有限点极拉回的有界特征接口。它不自动给源乘积的绝对 Fubini、两色湮灭或 R005 C010 的完整源不相容。不能把“矩接口成立”报告成原题解决。

## 9. 第一未付箭头和交接

\[
\begin{gathered}
\text{原 native62/45 对象与完整两行}\\
\Downarrow\quad\text{本轮 ADVICE 的合法 Green/覆盖/coarea 接口}\\
N_w=N_W,\quad
T_{1/2}<\infty\ \Longleftrightarrow\ \sum_jT_j^{-3/2}\mathcal A_w(T_j)<\infty\\
\not\Downarrow\quad
\boxed{\text{从完整实际源得到该壳面积的可和上界，或得到 (19)}}.
\end{gathered}
\]

第一个未付箭头是**实际源到全原曲面 Green 加权质量的定量估计**，包括全部 \(z\) 方向、源壁接近和非 proper 退出。已读 current 理论只给局部除子质量/分解；已读覆盖面积理论把支出留在完整边长；普通 Green 比较只给不够的 \(O(T^2)\) 壳面积。没有找到一条具有独立实际源输入、且明显降低该难度的有限首步。

所以本轮提交 **0 个建议 worker probe**。这是这组具体文献接口的有界筛查结果，不是原半矩为假、M 不可能或所有面积方法无效的定理。新增理解在于合法计数及边界项的位置；没有新的已验证目标推进。若以后出现原源给出的全壳面积增益、原 Green 权的独立支配、或规范积完整像的有限面积包络，才有实质再访依据。

## 10. 实际读取、版本和保存账本

项目路径均以 `/home/ddd/src/Pharos/runtime/projects/sff2d-connected` 为根。
本 helper home 没有独立 PROBLEM/OPERATOR，按明确任务读取所属项目根文件。

| 项目来源 | 本轮实际范围 |
|---|---|
| 指定任务、PROBLEM、GUIDANCE | 全文；OPERATOR 的当前指令与报告语言/工作偏好，长历史条目不宣称全文重读。 |
| `source_curve_end_geometry_audit.md` | 全文 125 行；保留所列一般解析曲面反压力，不重读它已下载的 Bergweiler–Eremenko/Ozawa 等原文。 |
| `original_return_energy_two_row_audit.md` | 全文 501 行；重点 §§2–3、§7–8 的原能量、零损失、返回核和消费者。未重新读取 731 行作者稿或工人私有 memory。 |
| `mixed_end_antistokes_harmonic_measure_screen.md` | 全文 250 行；保留原回返事件和目标角宽/原测度的区别。 |
| `actual_analytic_contour_original_cover_audit.md` | 全文 311 行；保留合法外侧表示和全部跨割/周期成本。 |
| `actual_paired_source_common_component_screen.md` | 全文 209 行；固定参数、限制后增长、小函数及其系数域问题都保留。初次批量输出截断的账本尾部已补读。 |
| `c093_c095_positive_interfaces.md` | 全文 115 行；复用其原审查范围和已知勘误，不重审三维原证明。 |
| `uniqueness_portfolio_after_cancellation_audit.md` | 定向 §4 的完整 C3 条件性 \(p+h\) 推论及相关 §6 连通成本。没有重做 whole-portfolio 判断或重复审 C3 完整证明。 |
| native62、native45、native0e9 | pinned `fact_get` 的完整接受陈述，with_proof=false；0e9 截断的尾部由缓存补齐。未声称重读这些 facts 的完整证明。 |
| GM | pinned 查询已存在 Green/counting 相关摘要，用于去重；不以 GM 为事实。显式 project 参数报错，省略后成功，非数学缺失。 |
| 技能 | `prior-work` 的窄范围一手检索/假设匹配；`human-interaction` 只读，未按主代理流程写专家或路线记录。任务的“无主记录改动/无新 actor”优先。 |

| 一手来源和版本 | 实际阅读、机制与限制 |
|---|---|
| Donald E. Marshall, *The Uniformization Theorem*，[作者站 15 页稿](https://sites.math.washington.edu/~marshall/math_536/uniformizationII.pdf)，无明确版本日期 | PDF pp.1–8：Perron 定义、Lemmas 1–3 完整陈述/证明、Thm 4 的相关对称性与存在段。核心为 Lemma 3 覆盖 Green 求和。未读后半 dipole 全证明；不把站点抓取日期当版本日期。保存 `marshall-uniformizationII-author.pdf/.txt`。 |
| C. David Minda, *The capacity metric on Riemann surfaces*, Ann. Acad. Sci. Fenn. 12 (1987), 25–32，DOI 10.5186/aasfm.1987.1226 | 经[原刊 PDF](https://www.acadsci.fi/mathematica/Vol12/vol12pp025-032.pdf) 网页读取 pp.25–29，§§2–4，含 Green 归一化、Heins–Lindelöf 分解、Thms 1–3 的证明及无 Green 映射结论。§5–6 不作为本轮容量估计输入。命令行在原刊两域名返回 503，新站遇访问校验，未成功保存本地 PDF；不伪称已保存或已读 Heins 1955 原证明。 |
| Charles S. Stanton, *Counting functions and majorization for Jensen measures*, Pacific J. Math. 125(2) (1986), 459–468 | [出版社原刊](https://msp.org/pjm/1986/125-2/pjm-v125-n2-p13-s.pdf) pp.459–463，§§1–4，Prop 1、Thms 1–2、式 (10)、Prop 3 和 Theorem A 的完整证明。有限 Jensen 测度→Riesz 积分→Green majorization→等周面积界。p.459、462 另渲染核对 \(1/\pi\)、\(p^2/(2\pi)\)、\(1/2\) 常数。后半球上应用未读。保存 `stanton-1986-counting-jensen.pdf/.txt` 及两图。 |
| Jean-Pierre Demailly, *Complex Analytic and Differential Geometry*，作者 PDF 标明 **2012-06-21** | [作者当前书目入口](https://www-fourier.univ-grenoble-alpes.fr/~demailly/documents.html) 的 `agbook.pdf`。读取 I§2 直接像/微分规则；III(2.14–2.15)、(3.1–3.5)、(5.1–5.4)、§6 到 (6.10) 的 Jensen 证明、(8.4–8.5) 陈述、(8.16) 分解证明、(8.18) King 公式及证明、§9(9.1–9.3) 的 proper 推前。未读 Siu 半连续性全部证明，也不冒称重读其原论文。保存 `demailly-complex-analytic-geometry-author.pdf/.txt`。 |
| Demailly, *Formules de Jensen en plusieurs variables et applications arithmétiques*, BSMF 110 (1982), 75–102，DOI [10.24033/bsmf.1954](https://www.numdam.org/item/BSMF_1982__110__75_0/) | 原刊 pp.75–80，§1 耗尽假设、Thm 1 的 Stokes 证明、Cor 1 及 Lemma 1 正则化、Cor 2 单调性；后续算术应用未读。原刊 OCR 部分公式不清处以已读作者书的完整公式为依据，不据猜测常数应用原 OCR。保存 `demailly-1982-jensen.pdf/.txt`。 |
| Henry de Thélin, *Une démonstration du théorème de recouvrement de surfaces d’Ahlfors*, [math/0503136v1](https://arxiv.org/abs/math/0503136v1)，2005-03-08 | 五页全文，含分层、边长成本与 Euler 证明。正文主陈述允许有边界目标，所给证明为简化选择闭的负 Euler 目标；不把被略去的一般度量推广说成本轮逐项重证。原版本页仅列 v1。保存 `de-thelin-0503136v1.pdf/.txt`。Ahlfors 1935 原稿未另读。 |

检索账本：先定向 GM，随后 `search_arxiv_theorems` 查 Green/covering/Nevanlinna/Stanton，返回的抛物曲面耗尽条目与原对象不直接匹配，未把它们算作已读定理；再以公开数学术语查覆盖 Green 求和、Lindelöf、Stanton、Poincaré–Lelong/Siu/CLN、Ahlfors 非 proper 面积—边长。
Heins 1955 JSTOR 未取得正文；Demailly 1982 AIF 直接像文章只查书目/摘要，本文的实际公式取自已读作者书，不虚称该篇全文阅读。Zhang 0903.3460v2 只核版本/摘要，未读 83 页证明，不据其最佳常数作结论。一次 “Some remarks on mean-values” 搜索命中实际是 Armitage–Goldstein，已核作者并排除，未误记成 Stanton。
定向版本/勘误检索未定位所用条目的相关更正；这不是保证没有勘误。公开搜索未上传项目内容。

新增 PDF SHA-256：

```text
efbb9f299c855b64ab5aecf9d9a177f1e36a8ad8937ca1f8a633b6c37a800c7f  stanton-1986-counting-jensen.pdf
d7c7654a7417e8322e5dcf8fe8ec818b4c1a18cf280b41f2df5a871b776d89a1  demailly-complex-analytic-geometry-author.pdf
e9bd453da4209331e3ad616c9bb35a6b1d0e0163df626258b3c610d70de3bf52  demailly-1982-jensen.pdf
4d3e83d4220fe8c2ae68b49e5ccd91ee1f5e2fd2b46983e2a73697950378007a  de-thelin-0503136v1.pdf
d6f78ff79f5fdf7e42ddea6ce44f71c3dc2b1c70471f38523ef6761c73ec49eb  marshall-uniformizationII-author.pdf
```

只新增本报告及公开文献文件/文本/核对图；没有数学计算、事实提交、额外 actor/gate、派工、GM/事实图/Goal/路线/专家记录修改或外发，也没有读取其他项目或工人私有 memory。依指定任务自然交接。
