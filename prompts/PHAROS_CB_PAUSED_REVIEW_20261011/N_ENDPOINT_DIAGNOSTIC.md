# N 端点强度诊断：CPP 下，两个正则性端点都迫使通量恒零

**状态：这是对固定归档的审读中完成的数学推导。未提交 Pharos，未取得 Pharos 验收，不是一般 CB、SC 或 N 唯一性证明。本文不授权、也不要求启动下一轮任务。**

本文件诊断上一轮 `K_CPP,b` 候选的真实强度，不主张实现该候选。结论是：在下文完整的条件正性类内，原 `N4b` 归一球谐块衰减、原 `N4a` 的 $H^{-1}(S^2)$ 延拓和通量泛函恒零三者等价。因而这两个端点所要求的，实际上是一个完整通量消失定理。

前一轮的跨壁公式没有提供证明这一消失定理的新两壁抵消机制。该轮结论 `NO_MATURE_BRIDGE` 应保持。下文也给出一个较弱且足以与实际匹配矛盾的标量条件，但没有证明其所需几何符号，不能据此宣布新的 bridge 或自动续跑。

## 1. 固定来源及此处证明的地位

本轮数学固定在提交 `55379cd5eb470ddb617ee7ea6990067026218251`：

- [N 关卡 SOURCE_BRIDGE_GATE_N.md](https://github.com/ddd99-debug/single-far-field-root/blob/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/SOURCE_BRIDGE_GATE_N.md)，第 1 节定义候选，第 4、7 节记录未证箭头与关卡否决。
- [完整方法笔记 N_FINITE_FLUX_AND_CROSS_WALL.md](https://github.com/ddd99-debug/single-far-field-root/blob/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/results/max/N_FINITE_FLUX_AND_CROSS_WALL.md)，第 1–3 节给泛函、CPP 前件与实际 FF4，第 4–6 节给两壁通量和跨壁公式，第 8–10 节给估计失败的位置。

旧的抽象 CPP 表示定理固定在提交 `c8e79d4e46d93c814fbce8b37550f164173d2707`：

- [4438cebb4584682f / STATEMENT.md](https://github.com/ddd99-debug/single-far-field-root/blob/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/mathematics/4438cebb4584682f/STATEMENT.md)。
- [4438cebb4584682f / PROOF.md](https://github.com/ddd99-debug/single-far-field-root/blob/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/mathematics/4438cebb4584682f/PROOF.md)，尤其第 3–5 节的表示与 detector。

下述主证明只用有限多项式运算、条件正形式的 Cauchy–Schwarz 和标准球谐恒等式，**不依赖 4438 的表示定理，也不假设 $L$ 连续**。旧定理仅在第 6 节作交叉核对。标准归一约定可对照 DLMF 的 [Rodrigues 公式 18.5.E5](https://dlmf.nist.gov/18.5.E5)、[表 18.5.1](https://dlmf.nist.gov/18.5.T1) 与 [球谐加法公式 14.30.E9](https://dlmf.nist.gov/14.30.E9)；本文件给出实际所需的系数与常数计算。

## 2. 完整前提与主命题

固定 $d\in S^2$。令

$$
\mathcal A=\mathbb C[\omega_1,\omega_2,\omega_3]/(|\omega|^2-1)
$$

为复多项式在单位球面的限制代数。星运算是对实球面逐点复共轭：$f^*(\omega)=\overline{f(\omega)}$。令

$$
I_d=\{R\in\mathcal A:R(d)=0\}.
$$

设 $L:\mathcal A\to\mathbb C$ 满足全部以下条件：

1. $L$ 复线性。
2. $L$ 为 Hermitian，即 $L(\overline f)=\overline{L(f)}$。
3. **$L(1)=0$。**
4. $L$ 在 $I_d$ 上条件正，简称 CPP：

$$
L(\overline R R)\ge0\qquad\text{对每个 }R\in I_d.
$$

选普通面积测度 $d\sigma$ 下的任意复正交归一球谐基

$$
\{Y_{\ell m}:\ell=0,1,\ldots,\ -\ell\le m\le\ell\},
\qquad \int_{S^2}|Y_{\ell m}|^2\,d\sigma=1,
$$

并设

$$
A_\ell(L)=\sum_{m=-\ell}^{\ell}|L(Y_{\ell m})|^2.
$$

每阶 block 和不受该阶内球谐基的酉变换影响。

**命题。** 在上述完整前提下，以下三项等价：

$$
\begin{aligned}
\text{(a)}&\quad L\text{ 延拓为 }H^1(S^2)\text{ 上的连续复线性泛函}
\quad\bigl(L\in H^{-1}(S^2)\bigr);\\
\text{(b)}&\quad \frac{A_\ell(L)}{2\ell+1}\longrightarrow0;\\
\text{(c)}&\quad L\equiv0\text{ 于 }\mathcal A.
\end{aligned}
$$

这里 (a) 是原 `N4a`，(b) 是原 `N4b`。**该等价仅在以上 CPP 类内成立；本文不对一般分布或一般球面泛函断言 $H^{-1}$ 与 block 端点等价。**

## 3. 从归一球谐块衰减到 $L\equiv0$

### 3.1 球谐加法公式控制 zonal 多项式

令 $P_\ell$ 为 $P_\ell(1)=1$ 的 Legendre 多项式，置

$$
Z_\ell(\omega)=P_\ell(d\cdot\omega).
$$

复球谐加法公式给出

$$
Z_\ell(\omega)=\frac{4\pi}{2\ell+1}
\sum_{m=-\ell}^{\ell}\overline{Y_{\ell m}(d)}Y_{\ell m}(\omega),
\qquad
\sum_m|Y_{\ell m}(d)|^2=\frac{2\ell+1}{4\pi}.
$$

因此由 $L$ 的复线性与有限维 Cauchy–Schwarz，

$$
|L(Z_\ell)|\le
\sqrt{\frac{4\pi A_\ell(L)}{2\ell+1}}
=:\epsilon_\ell.
\tag{3.1}
$$

若 (b) 成立，则 $\epsilon_\ell\to0$。

### 3.2 前向 detector 的有限正权展开

置

$$
s(\omega)=\frac{1+d\cdot\omega}{2}.
$$

对每个非负整数 $N$，有有限 Legendre 展开

$$
s^N=\sum_{\ell=0}^Nw_{N\ell}Z_\ell,
\qquad
w_{N\ell}=\frac{(2\ell+1)(N!)^2}{(N-\ell)!(N+\ell+1)!}\ge0.
\tag{3.2}
$$

为完整核验系数，Rodrigues 公式是

$$
P_\ell(t)=\frac1{2^\ell\ell!}
\frac{d^\ell}{dt^\ell}(t^2-1)^\ell.
$$

当 $0\le\ell\le N$ 时，分部积分 $\ell$ 次；端点项因 $(t^2-1)^\ell$ 的消失阶数为 $\ell$ 而全部为零。于是

$$
\begin{aligned}
\int_{-1}^1\left(\frac{1+t}{2}\right)^NP_\ell(t)\,dt
&=\frac{N!}{2^{N+\ell}\ell!(N-\ell)!}
  \int_{-1}^1(1-t)^\ell(1+t)^N\,dt\\
&=\frac{2(N!)^2}{(N-\ell)!(N+\ell+1)!}.
\end{aligned}
$$

第二行用 $u=(1+t)/2$，再用整数 beta 积分

$$
\int_0^1u^N(1-u)^\ell\,du=\frac{N!\ell!}{(N+\ell+1)!},
$$

该式也可用普通分部积分有限次直接得到。乘 Legendre 系数因子 $(2\ell+1)/2$ 即为 (3.2)。当 $\ell>N$ 时相应积分为零。

这些权还满足

$$
\sum_{\ell=0}^Nw_{N\ell}=1,
\qquad
\lim_{N\to\infty}w_{N\ell}=0\quad\text{对每个固定 }\ell.
\tag{3.3}
$$

第一式由 (3.2) 在 $d\cdot\omega=1$ 代入得到。第二式来自固定 $\ell$ 时阶乘比为 $N^{-1}(1+o(1))$，即 $w_{N\ell}\sim(2\ell+1)/N$。

由 (3.1)–(3.3)，

$$
|L(s^N)|\le\sum_{\ell=0}^Nw_{N\ell}\epsilon_\ell\longrightarrow0.
\tag{3.4}
$$

这一极限只用有限头部和小尾部的分解：给定 $\varepsilon>0$，取 $J$ 使 $\ell\ge J$ 时 $\epsilon_\ell<\varepsilon$；有限头部每个权趋零，而尾部总权至多一。没有对 $L$ 使用连续性，也没有将 $L$ 交换进任何无限级数。

### 3.3 有限平方和把 detector 极限转成理想消失

令 $h_j(\omega)=\omega_j-d_j$。因为 $|\omega|=|d|=1$，

$$
1-s=\frac14\sum_{j=1}^3h_j^2,
\qquad
s=\frac14\sum_{j=1}^3(\omega_j+d_j)^2.
\tag{3.5}
$$

对每个非负整数 $r$，因此有有限平方和恒等式

$$
(1-s)s^r=4^{-r-1}
\sum_{j_0,\ldots,j_r\in\{1,2,3\}}
\left[h_{j_0}\prod_{a=1}^r(\omega_{j_a}+d_{j_a})\right]^2.
\tag{3.6}
$$

括号内每一项都是在 $d$ 消失的实多项式，故 CPP 使每项的 $L$ 值非负。因此

$$
-L(s^N)=L(1-s^N)
=\sum_{r=0}^{N-1}L((1-s)s^r)
\ge L(1-s)\ge0\qquad(N\ge1).
\tag{3.7}
$$

这里第一个等号明确使用了 $L(1)=0$。结合 (3.4) 得 $L(1-s)=0$。再由 (3.5) 及每项 $L(h_j^2)\ge0$，得到

$$
L(h_j^2)=0\qquad(j=1,2,3).
\tag{3.8}
$$

在 $I_d$ 上定义半正定 Hermitian 形式

$$
H(R,S)=L(\overline R S).
$$

其 Cauchy–Schwarz 不等式来自对任意 $z\in\mathbb C$ 展开 $H(R+zS,R+zS)\ge0$；即使形式有零空间亦适用。由于 $h_j$ 为实且满足 (3.8)，

$$
|L(h_jR)|^2\le L(h_j^2)L(\overline R R)=0
\qquad(R\in I_d).
\tag{3.9}
$$

理想 $I_d$ 由 $h_1,h_2,h_3$ 生成：任意代表 $F$ 满足 $F(d)=0$ 时，逐项多项式差分或 Taylor 展开给

$$
F(\omega)=\sum_j(\omega_j-d_j)F_j(\omega).
$$

故 $I_d^2$ 由 $h_jh_k$ 乘任意球面多项式生成，(3.9) 逐项推出

$$
L(I_d^2)=0.
\tag{3.10}
$$

### 3.4 球面一阶商只剩一个真实切向漂移

设 $b_j=L(h_j)$。Hermitian 性使 $b_j$ 为实数。球面关系

$$
2d\cdot h+\sum_jh_j^2=0
$$

与 (3.8) 给 $d\cdot b=0$，即 $b\in T_dS^2$。

对任意复 ambient 多项式 $F$，其精确一阶 Taylor 分解为

$$
F(\omega)=F(d)+\nabla F(d)\cdot h+\sum_{j,k}h_jh_kF_{jk}(\omega).
$$

利用 $L(1)=0$ 和 (3.10)，得到

$$
L(f)=b\cdot\nabla F(d)=b\cdot\nabla_Sf(d).
\tag{3.11}
$$

最后一个等号因为 $b$ 切向，所以 ambient 代表的径向微分不会影响结果。这也表明 (3.11) 对球面限制 $f$ 本身良定义。

### 3.5 漂移的精确球谐块迫使 $b=0$

对实切向 $b$，加法公式的双点微分给

$$
\sum_m|b\cdot\nabla_SY_{\ell m}(d)|^2
=\frac{|b|^2\ell(\ell+1)(2\ell+1)}{8\pi}.
\tag{3.12}
$$

可直接检查常数：若 $e=b/|b|$，沿两条测地线 $x(t)=d\cos t+e\sin t$、$y(u)=d\cos u+e\sin u$ 对

$$
\sum_mY_{\ell m}(x)\overline{Y_{\ell m}(y)}
=\frac{2\ell+1}{4\pi}P_\ell(x\cdot y)
$$

在 $t=u=0$ 做混合微分。由于 $x(t)\cdot y(u)=\cos(t-u)$，所得系数为 $(2\ell+1)P_\ell'(1)/(4\pi)$。Legendre 微分方程在 $t=1$ 处给 $P_\ell'(1)=\ell(\ell+1)/2$，再乘 $|b|^2$，即得 (3.12)。$b=0$ 时公式显然。

由 (3.11)–(3.12)，

$$
\frac{A_\ell(L)}{2\ell+1}
=\frac{|b|^2\ell(\ell+1)}{8\pi}.
$$

条件 (b) 因而迫使 $b=0$，即 $L\equiv0$。反向 $(c)\Rightarrow(b)$ 显然。至此完整证明 $(b)\Longleftrightarrow(c)$。

## 4. $H^{-1}$ 端点在同一 CPP 类内也只容许零泛函

此节证明 $(a)\Rightarrow(c)$；零泛函属于 $H^{-1}$ 显然，所以得到三项等价。

仍用 $s(\omega)=(1+d\cdot\omega)/2$。绕 $d$ 的球坐标满足 $s=(1+\cos\theta)/2$；对只依赖 $s$ 的被积函数，积分掉方位角后有 $\int_{S^2}g(s)\,d\sigma=4\pi\int_0^1g(t)\,dt$。另有 $|\nabla_Ss|^2=s(1-s)$。故对 $N\ge1$，准确有

$$
\|s^N\|_{L^2(S^2)}^2=4\pi\int_0^1t^{2N}\,dt
=\frac{4\pi}{2N+1},
\tag{4.1}
$$

$$
\begin{aligned}
\|\nabla_Ss^N\|_{L^2(S^2)}^2
&=4\pi N^2\int_0^1t^{2N-1}(1-t)\,dt\\
&=\frac{2\pi N}{2N+1}.
\end{aligned}
\tag{4.2}
$$

因此 $s^N$ 在 $H^1$ 中有界，在 $L^2$ 中强收敛到零，并且在 $H^1$ 中**弱收敛**到零。最后一项可不借额外紧性定理直接证明：对任何光滑 $g$，闭球面分部积分给

$$
\langle s^N,g\rangle_{H^1}
=\int_{S^2}s^N\bigl(\overline g-\Delta_S\overline g\bigr)\,d\sigma
\longrightarrow0;
$$

再用光滑函数在 $H^1$ 中的稠密性和 (4.1)–(4.2) 的一致有界性推广到任意 $g\in H^1$。

若 (a) 成立，连续线性泛函保持弱收敛，因此

$$
L(s^N)\longrightarrow0.
$$

第 3.3–3.4 节只需这一 detector 极限与 CPP，不依赖 block 前件，故同样推出

$$
L(f)=b\cdot\nabla_Sf(d),\qquad b\in T_dS^2\text{ 为实向量}.
$$

采用球面谱定义，$H^{-1}$ 条件等价于

$$
\sum_{\ell=0}^\infty
\frac{A_\ell(L)}{1+\ell(\ell+1)}<\infty.
\tag{4.3}
$$

复线性分布配对与常见反线性对偶约定仅会在球谐系数中加入共轭，不改变此模平方条件。将 (3.12) 代入 (4.3)，第 $\ell$ 项变成

$$
\frac{|b|^2}{8\pi}
\frac{\ell(\ell+1)(2\ell+1)}{1+\ell(\ell+1)}.
$$

若 $b\ne0$，该项与正常数乘 $\ell$ 同阶，其级数发散。因此 $b=0$，得 $L\equiv0$。

这里并未证明一般分布的 block 端点与 $H^{-1}$ 等价；三者等价成立是因为 CPP、$L(1)=0$ 和实切向漂移的代数约束共同起作用。

## 5. 这对原 N 候选意味着什么

固定本轮笔记的原严格嵌套 CB 壳、全部复 Dirichlet 本征空间和完整闭面通量：

$$
\Omega=D_+\setminus\overline{D_-},\qquad
E_{\mathbb C}=\{v\in H_0^1(\Omega;\mathbb C):(\Delta+k^2)v=0\},
$$

$$
\mathcal D=-\frac{i}{k}\nabla,\qquad
L_v(f)=\frac1{2i}\int_\Sigma
\left(\overline v\,\partial_n[f(\mathcal D)v]
-f(\mathcal D)v\,\partial_n\overline v\right)\,dS.
$$

[固定方法笔记第 1–2 节](https://github.com/ddd99-debug/single-far-field-root/blob/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/results/max/N_FINITE_FLUX_AND_CROSS_WALL.md) 在每个固定多项式阶数建立复线性、Hermitian、球面商良定义和 $L_v(1)=0$。**任意壳场的 CPP 并非自动成立；它是候选的额外前件。**

因此该前件下两个端点都等价于

$$
L_v(f)=0\qquad\text{对每个球面多项式 }f.
$$

而完整 `K_CPP,b` 的量词遍历所有原严格嵌套 CB 壳和其中全部 $v\in E_{\mathbb C}$，未预设物理源匹配。因此它要求：**所有满足 CPP 的壳通量都恒零。**

本文没有证明这个壳几何命题，也没有构造反例。它可能成立，也可能比实际唯一性所需更强；目前不能依据跨壁核的固定阶光滑性、间距或旧 CPP 表示赋予它可信度增量。

在实际固定单位平面匹配条件下，[方法笔记第 3 节](https://github.com/ddd99-debug/single-far-field-root/blob/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/results/max/N_FINITE_FLUX_AND_CROSS_WALL.md) 给

$$
L_v(f)=c_k\int_{S^2}f(\omega)|F(\omega)|^2\,d\sigma-Mf(d),
\qquad
c_k=\frac{k}{16\pi^2},\quad M=c_k\|F\|_2^2>0,
$$

其中 $s(r\omega)=e^{ikr}F(\omega)/(4\pi r)+O(r^{-2})$。该泛函有 CPP，却在 (b) 的归一 block 中留下 $M^2/(4\pi)>0$。若能从两壁几何证明任一端点，自然会发生矛盾；**缺失的正是这个几何证明**，不是此处的代数收尾。

## 6. 与旧 4438 的交叉核对，以及较弱但仍未证的标量条件

### 6.1 旧表示给相同 detector 结论

[旧 4438 完整证明第 3–5 节](https://github.com/ddd99-debug/single-far-field-root/blob/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/mathematics/4438cebb4584682f/PROOF.md) 给出每个此类 $L$ 的唯一表示

$$
\begin{aligned}
L(f)={}&b\cdot\nabla_Sf(d)+\tfrac12Q:\operatorname{Hess}_Sf(d)\\
&+\int_{S^2\setminus\{d\}}
\bigl[f(\omega)-f(d)-\nabla_Sf(d)\cdot(\omega-d)\bigr]\,d\nu(\omega),
\end{aligned}
$$

其中 $b$ 是实切向量，$Q$ 是切向正半定实对称矩阵，$\nu$ 是 $d$ 之外的正测度，且 $\int|\omega-d|^2\,d\nu<\infty$。对应 detector 恰为

$$
L(s^N)=-\frac N4\operatorname{tr}Q-\int(1-s^N)\,d\nu.
$$

所以 detector 极限为零也直接迫使 $Q=0$、$\nu=0$，留下同一切向漂移，再由第 3.5 或第 4 节排除。此处只是旧表示对新自足证明的交叉核对，主证明没有使用该表示。

### 6.2 杀掉一个标量已足够产生实际匹配矛盾

对 CPP 泛函设

$$
\mathfrak D(L)=L(1-d\cdot\omega)=2L(1-s).
$$

由第 3.3 节的有限平方和，$\mathfrak D(L)\ge0$；由同节理想论证，$\mathfrak D(L)=0$ 当且仅当 $L$ 只剩一个实切向漂移。旧 4438 表示也精确给出

$$
\mathfrak D(L)=\tfrac12\operatorname{tr}Q+
\int(1-d\cdot\omega)\,d\nu\ge0,
$$

$$
\mathfrak D(L)=0\quad\Longleftrightarrow\quad Q=0,\ \nu=0.
$$

这一步不要求漂移 $b$ 为零，因此比完整 $L=0$ 弱。

在实际单位平面匹配下，固定 FF4 公式给

$$
\mathfrak D(L_v)=c_k\int_{S^2}(1-d\cdot\omega)|F(\omega)|^2\,d\sigma>0.
\tag{6.1}
$$

严格性只需 $F$ 连续且不恒零；非零连续密度不能只支在前向单点 $d$。因此，一个真正由完整两壁几何推出的 $\mathfrak D(L_v)\le0$ 已足以产生匹配矛盾，无需先证明整个 $L_v=0$。

但是 [固定方法笔记第 4 节式 (4.3)](https://github.com/ddd99-debug/single-far-field-root/blob/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/results/max/N_FINITE_FLUX_AND_CROSS_WALL.md) 现有的两壁关系仅给

$$
\mathfrak D(L_v)
=-\frac1{2k}\int_{\Gamma_+}(d\cdot\nu_+)|q_+|^2\,dS
=-\frac1{2k}\int_{\Gamma_-}(d\cdot\nu_-)|q_-|^2\,dS.
\tag{6.2}
$$

这里 $\nu_\pm$ 都是材料指向流体的法向，$q_\pm=\partial_{\nu_\pm}v$ 均取壳侧迹。等式证明的是两整壁的有向积分相等，**没有证明所需的单壁符号**。CPP 目前只给相反方向的起始信息 $\mathfrak D\ge0$；法向权 $d\cdot\nu_\pm$ 会变号。

故 (6.1)–(6.2) 只把更弱的缺口说清楚，未得到新几何机制。不能把“需要证明 $\mathfrak D\le0$”更名为已经成熟的 source bridge。

## 7. 对研究状态的具体影响

上一轮任务是一次有限的立题与 go/no-go 试验。它重建了有限阶源与跨壁账目，精确否决了“固定阶光滑核加正间距便有角尾”的捷径，但未给出由兼容两零壁引起的新高阶抵消。因此保持其原结论 `NO_MATURE_BRIDGE`。

本文增加的内容是对候选强度的诊断：在完整 CPP 类内，原两个正则性端点等价于整个通量消失；一个较弱标量虽已足够与物理匹配矛盾，其几何符号仍然没有来源。这些推导有助于防止把同一未证步骤不断改名后重复启动。

**N 继续保持暂停。** 只有出现可独立核验、确实使用同一两壁兼容性的新积分抵消或有向符号关系时，才有理由另行审核一份具体研究提议。本文本身既不是该关系，也不触发下一轮执行。
