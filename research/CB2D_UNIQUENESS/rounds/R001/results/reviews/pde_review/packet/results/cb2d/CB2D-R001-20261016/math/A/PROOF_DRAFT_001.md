# A 路线完整研究稿：保形局部约束与完整原源之间的缺口

RH_MODE = RETHLAS_ONLY。允许历史：原题、起点、迁移索引；未读取 B/C 稿。本文不是原题完整证明，也不调用整题验证器。任务为 UNIQUENESS_ONLY；下述构造只反检验拟议中间引理，未进行指定平面波的物理反例优化。

## 0. 本稿准确结果与第一未证箭头

本文给出两项精确方法反检验：

- **A1：非恒定保形系数反检验。** 在真正来自完整外域单叶图的非恒定 \(n=|f'|^2\) 下，可以有双壁 Dirichlet 场、独立两相、无常相正常导数开弧、守恒电流以及正确的原入射相位 \(h=d\cdot f\)。这些局部条件共同成立仍不推出场能接到指定 \(p=e^{ikd\cdot x}\) 的实际外源。
- **A2：全通道非零反检验。** 精确双壁 Bessel 场可在同一物理外圆上具有每个 Fourier 源通道均非零的完整出射源条件；但其入射系数不是指定平面波的系数。故不仅零模非零不够，连所有模态非零都不能代替完整相关源。

第一未证箭头只有一项：

> 对任意一般光滑实际比较几何，利用指定平面波源系数的完整相关性，排除同一实际场的第二条合法零壁。

A1/A2 不声称原题非唯一，不改变原题的输入、几何或量词。普通换元、谱重数及圆盘识别不作为新增唯一性成果。

# lemma A0: 同一物理对象的保形与原源接口

## statement

设 \(f:\Omega_w\to\Omega_x\) 是保向单叶共形图，\(f'\ne0\)，\(U\) 在 \(\Omega_x\) 满足 \((\Delta+k^2)U=0\)，\(d\in S^1\) 固定。令
\[
v=U\circ f,\qquad h=d\cdot f,\qquad t=d^\perp\cdot f,\qquad n=|f'|^2.
\]
取 \(d^\perp=(-d_2,d_1)\)，且 \(J(a,b)=(-b,a)\)。则
\[
\Delta v+k^2nv=0,\quad
\Delta h=\Delta t=0,\quad
\nabla t=J\nabla h,\quad |\nabla h|^2=n,\quad \Delta\log n=0.
\tag{A0.1}
\]
原入射为 \(p_f=e^{ikh}\)。对 \(V=e^{-ikh}v\)，
\[
\operatorname{div}(e^{2ikh}\nabla V)=0.
\tag{A0.2}
\]
若 \(\gamma=f^{-1}(\Gamma)\)，并匹配两侧法向，则
\[
\partial_{\nu_w}v=|f'|(\partial_{\nu_x}U)\circ f,\qquad
(\partial_{\nu_x}U)\,ds_x=(\partial_{\nu_w}v)\,ds_w.
\tag{A0.3}
\]
最后一式指积分配对后的换元等式，而非把两条不同曲线上的密度直接等同。

对同一物理测量圆 \(C_R(o)\)，令 \(\gamma_R=f^{-1}(C_R(o))\)，\(T_fa=a\circ f\)、\(\lambda=|f'|\)，
\[
\Lambda_f=M_\lambda T_f\Lambda_{\rm out}T_f^{-1}.
\]
则完整实际源条件准确变为
\[
(\partial_{\nu_w}-\Lambda_f)v
 =\lambda\{(\partial_r-\Lambda_{\rm out})p\}\circ f
 \quad\text{on }\gamma_R.
\tag{A0.4}
\]
一般 \(\gamma_R\) 不是参数圆。

## hypotheses and dependencies

仅使用链式法则、Cauchy–Riemann 方程和原题给定物理外圆源条件。光滑曲线公式可按 \(H^{1/2}\)–\(H^{-1/2}\) 对偶解释。本文不把粗糙相交比较域自动当成光滑环域。

## proof

写 \(Df=\lambda Q\)，其中 \(Q\) 为旋转矩阵。二维链式法则给
\(\Delta_w(U\circ f)=\lambda^2(\Delta_xU)\circ f\)。实虚坐标的 Cauchy–Riemann 关系给出 \(h,t\) 的各式。因为 \(f'\) 无零，其局部全纯对数实部为 \(\log|f'|\)，故 \(\log n\) 调和；不需要先假设全局单值 \(\log f'\)。

代入 \(v=e^{ikh}V\)，利用 \(\Delta h=0\)、\(|\nabla h|^2=n\)，得到
\[
\Delta V+2ik\nabla h\cdot\nabla V=0,
\]
等价于 (A0.2)。法向与弧长分别按 \(Q\) 与 \(\lambda\) 变换，得到 (A0.3) 和 (A0.4)。

## scope limitations

(A0.2) 的系数 \(e^{2ikh}\) 是复数；任意尺度下没有统一正实部。它不能直接导出最大值原理或正能量排除。全部公式均为等价换元，不是唯一性增量。

# lemma A1: 非圆双壁与非恒定几何系数仍容纳独立两相

## statement

任给预先固定的 \(k>0\)、\(d\in S^1\)，任取整数 \(M\ge3\)、\(\rho>1\) 及实数
\[
0<\varepsilon<\frac1{M-1},
\]
存在 \(L>0\)，使
\[
f(w)=L\bigl(w+\varepsilon w^{-(M-1)}\bigr),\qquad |w|>1,
\tag{A1.1}
\]
是一个完整外域的单叶共形图。其两条参数圆 \(|w|=1,\rho\) 的像是严格嵌套的非圆解析 Jordan 曲线。存在非零复场 \(U\) 于其间的物理环域 \(\Omega\)，满足：

1. \((\Delta+k^2)U=0\)，且 \(U=0\) 于两条完整边界；
2. \(\Re U,\Im U\) 在 \(\Omega\) 上实线性独立；
3. 任一边界非空开弧上，\(q=\partial_\nu U\) 不可能取值于一条固定的实直线 \(e^{i\alpha}\mathbb R\)；
4. 保形系数 \(n=|f'|^2\) 非恒定、正、满足 \(\Delta\log n=0\)，原相位 \(h=d\cdot f\) 与 \(V=e^{-ikh}(U\circ f)\) 满足 A0 的全部局部关系；
5. \(j=\Im(\bar U\nabla U)\) 满足 \(\operatorname{div}j=0\)，且在两壁 \(j=0\)。

然而该 \(U\) 不可能延伸成内壁外域上的指定实际场 \(p+s\)，其中 \(p=e^{ikd\cdot x}\)、\(s=O(|x|^{-1/2})\) 出射。

## hypotheses and dependencies

使用有界光滑域上 \(H^1_0\hookrightarrow L^2\) 紧嵌入、Poincaré 不等式和 Dirichlet 弱解的光滑边界正则性；仅用它们在一个显式解析环域上的标准形式。下面直接给出变分构造，不引用某篇论文的谱重数结论。边界 Cauchy 唯一性以零延拓及常系数 Helmholtz 唯一延拓证明。

## proof

### 1. 完整外域的单叶性

记 \(N=M-1\)、\(f_0(w)=w+\varepsilon w^{-N}\)。若 \(|w|,|z|\ge1\)，则
\[
|w^{-N}-z^{-N}|
\le N|w-z|.
\]
这由差幂分解直接得到，故
\[
|f_0(w)-f_0(z)|\ge(1-N\varepsilon)|w-z|>0
\quad(w\ne z).
\tag{A1.2}
\]
同时
\[
f_0'(w)=1-N\varepsilon w^{-M}\ne0.
\]
\(f_0\) 在闭外域单射且在无穷远正规，故其像为 \(f_0(S^1)\) 的完整无界外部。两条圆的像均是解析 Jordan 曲线，且由单叶性严格嵌套。

设 \(\omega=e^{2\pi i/M}\)。有 \(f_0(\omega w)=\omega f_0(w)\)。两条曲线有 \(M\) 重旋转对称。其半径平方
\[
|f_0(re^{i\theta})|^2
 =r^2+\varepsilon^2r^{-2N}
  +2\varepsilon r^{1-N}\cos(M\theta)
\]
非恒定。若这条曲线是圆，\(M\ge3\) 的旋转对称迫使圆心为零，从而半径恒定，矛盾。

### 2. 不删去重谱的精确本征场

在固定参数环域 \(A=\{1<|w|<\rho\}\) 上，令 \(n_0=|f_0'|^2\)。其上下界为正，且 \(n_0(\omega w)=n_0(w)\)。考虑闭复线性子空间
\[
X=\{v\in H^1_0(A;\mathbb C):v(\omega w)=\omega v(w)\}.
\]
它非零，例如 \(v(re^{i\theta})=\eta(r)e^{i\theta}\)，其中 \(\eta\in C^\infty_c((1,\rho))\) 非零。最小化
\[
\lambda=\inf_{v\in X\setminus\{0\}}
 \frac{\int_A|\nabla v|^2}{\int_A n_0|v|^2}.
\tag{A1.3}
\]
Poincaré 不等式给 \(\lambda>0\)。归一化极小序列、弱紧性与紧嵌入给出非零极小元 \(v\in X\)。其 Euler 方程先对 \(X\) 内测试成立。算子和权重均与旋转交换；把任意测试函数投影到上述 character 子空间，其余 character 与 \(v\) 的梯度型及质量型均正交。因此
\[
-\Delta v=\lambda n_0v
\tag{A1.4}
\]
对全部 \(H^1_0(A)\) 测试成立。标准椭圆正则性给 \(v\) 光滑至两壁。

取 \(L=\sqrt\lambda/k\)，并以 (A1.1) 定义 \(f\)。于是 \(n=L^2n_0\) 且
\[
\Delta v+k^2nv=0.
\]
令 \(U=v\circ f^{-1}\)，即得到物理 Helmholtz 双壁场。

### 3. 两相独立与正常导数没有常相开弧

\(U(\omega x)=\omega U(x)\)。若两相实线性相关，则存在 \(\alpha\) 使 \(e^{-i\alpha}U\) 为实函数。取 \(U(x)\ne0\) 的一点，因为 \(\omega\notin\mathbb R\)，旋转后的值不可能仍在该实直线上，矛盾。

若某开壁弧上 \(q\in e^{i\alpha}\mathbb R\)，则
\(a=\Im(e^{-i\alpha}U)\) 在此弧有零 Dirichlet 与零 Neumann 迹。在一个小球内沿该光滑弧把 \(a\) 延零到另一侧，分布 \((\Delta+k^2)a=0\)，因为值和法向跳项均为零。常系数椭圆解在球内解析，且在延零的一侧为零，所以局部恒零；唯一延拓给 \(a=0\) 于整个连通环域，违反两相独立。因此第 3 项成立。

电流散度计算为
\[
\operatorname{div}\Im(\bar U\nabla U)
 =\Im(|\nabla U|^2+\bar U\Delta U)=0.
\]
在零壁 \(U=0\) 时 \(j=0\)。A0 已给第 4 项。

### 4. 指定源的精确不相容

反设存在上述实际外域延伸 \(\widetilde U=p+s\)。内壁及其完整外域均旋转不变。函数
\[
\widetilde U(\omega x)-\omega\widetilde U(x)
\]
在外域满足 Helmholtz 方程，并在环域 \(\Omega\) 恒零，故由唯一延拓在完整外域恒零。因此
\[
e^{ikd\cdot(\omega x)}-\omega e^{ikd\cdot x}
 =\omega s(x)-s(\omega x)=O(|x|^{-1/2}).
\tag{A1.5}
\]
令 \(R\) 表示旋转 \(\omega\)。取单位向量 \(\theta\) 使
\((R^Td-d)\cdot\theta=0\)。沿 \(x=r\theta\)，(A1.5) 左侧模长恒为 \(|1-\omega|>0\)，右侧趋零，矛盾。

## scope limitations

这是一个**局部条件不足**的精确反配置。构造的 \(q\) 是该壳场自身的正常导数，不能冒充指定平面波实际障碍解的 \(q_D\)。没有给出不同障碍对同一指定 \(p\) 的相同远场。旋转性只用于构造反检验，不被加入原题。

# lemma A2: 每个物理源通道非零仍不能取代指定平面波源

## statement

任给 \(k>0\)，存在严格嵌套的圆形双壁及其间一个独立两相的精确 Helmholtz 场 \(U\)，该场延伸到内壁的完整外域，并可写作
\[
U=h+s,\qquad s\text{ 出射},
\]
其中 \(h\) 是一个显式整个 Helmholtz 解。相对某个固定物理外圆 \(C_R(0)\)，完整源
\[
g_h=(\partial_r-\Lambda_{\rm out})h
\]
的每个 Fourier 系数均非零。但 \(h\) 不是任意系数严格为一的平面波，且其完整系数与原题源的系数不同。

所以如下拟议替代是错误的：

> 双壁、独立两相、正确出射，加上完整外圆源所有 Fourier 通道均非零，就足以排除双壁。

## hypotheses and dependencies

只用实正参数的整数阶 \(J_m,Y_m,H_m^{(1)}\)，无复径向延拓或支路。标准公式的完整内容如下：

- Bessel 方程：\(z^2y''+zy'+(z^2-m^2)y=0\)。
- \(H_m^{(1)}=J_m+iY_m\)。
- \(J_mY_m'-J_m'Y_m=2/(\pi z)\)，因此 \(H_m^{(1)}(z)\ne0\) 对 \(z>0\) 成立。
- \(J_m(z)=\sum_{\ell\ge0}(-1)^\ell(z/2)^{m+2\ell}/[\ell!(m+\ell)!]\) 对整数 \(m\ge0\)；\(J_{-m}=(-1)^mJ_m\)。
- 对固定整数阶，\(J_m,Y_m\) 在实正无穷远分别为
  \(\sqrt{2/(\pi z)}(\cos\chi+O(z^{-1}))\) 与
  \(\sqrt{2/(\pi z)}(\sin\chi+O(z^{-1}))\)，
  \(\chi=z-m\pi/2-\pi/4\)；\(H_m^{(1)}\) 为相应出射组合。
- Jacobi–Anger：
  \(e^{ikr\cos(\theta-\alpha)}
  =\sum_{n\in\mathbb Z}i^nJ_n(kr)e^{in(\theta-\alpha)}\)。

来源：NIST DLMF，paper_id = NIST-DLMF-Ch10，theorem_id = 10.2.1, 10.2.2, 10.4.1, 10.4.3, 10.5.2, 10.12.1–10.12.3, 10.17.3–10.17.5；arXiv id 不适用。链接：
https://dlmf.nist.gov/10.2
https://dlmf.nist.gov/10.4
https://dlmf.nist.gov/10.5
https://dlmf.nist.gov/10.12
https://dlmf.nist.gov/10.17

以下推导给出所需加法关系，不把 Graf 加法定理当黑箱。所有使用均限于真实物理平面、固定整数阶、正半径。

## proof

### 1. 精确双壁场

固定整数 \(m\ge1\)，取 \(a=1/(2k)\)。令
\[
B(r)=Y_m(ka)J_m(kr)-J_m(ka)Y_m(kr).
\tag{A2.1}
\]
则 \(B(a)=0\)，且 Wronskian 给
\[
B'(a)=-\frac2{\pi a}\ne0.
\]
大参数渐近表明 \(B(r)\) 持续振荡，故有某个 \(b>a\) 满足 \(B(b)=0\)。可定义 \(b\) 为 \(a\) 之后的第一个零点；它由精确函数定义，无需数值根搜索。Bessel ODE 唯一性表明每个正零点均为简单零点。

取中心 \(c=\sigma(\cos\beta,\sin\beta)\)，满足 \(0<k\sigma<1\)。对
\(x=c+r(\cos\vartheta,\sin\vartheta)\)，定义
\[
h(x)=J_m(kr)e^{im\vartheta},
\]
\[
U(x)=\left[J_m(kr)
-\frac{J_m(ka)}{H_m^{(1)}(ka)}H_m^{(1)}(kr)\right]e^{im\vartheta}
=\frac{iB(r)}{H_m^{(1)}(ka)}e^{im\vartheta}.
\tag{A2.2}
\]
\(h\) 是整个 Helmholtz 解；右侧的散射差是显式出射柱面波。\(U=0\) 于 \(r=a,b\)，并在 \(r>a\) 满足 Helmholtz 方程。两相在环域中独立；两壁正常导数是非零常数乘 \(e^{im\vartheta}\)，因此处处非零且没有常相开弧。没有任何内部共振被删除。

其电流为
\[
j=\frac{m|B(r)|^2}{|H_m^{(1)}(ka)|^2r}\,e_\vartheta,
\tag{A2.3}
\]
在两壁为零，且散度为零。这里 \(|B|^2=B^2\)，因为 \(B\) 在真实半径上为实。

### 2. 相对同一个物理圆的全部系数

以 \(x=r_0(\cos\theta,\sin\theta)\) 表示关于测量圆圆心零的坐标。由 Jacobi–Anger，先有
\[
h(x)=\frac{i^{-m}}{2\pi}
 \int_0^{2\pi}e^{ik\theta(\alpha)\cdot x}
 e^{im\alpha}e^{-ik\theta(\alpha)\cdot c}\,d\alpha.
\tag{A2.4}
\]
展开关于 \(r_0,\theta\) 的平面波并逐项积分，得到
\[
h(r_0,\theta)
=\sum_{n\in\mathbb Z}a_nJ_n(kr_0)e^{in\theta},
\qquad
a_n=J_{n-m}(k\sigma)e^{-i(n-m)\beta}.
\tag{A2.5}
\]
在每个紧 \(r_0\) 区间，上述级数可由 Bessel 幂级数的阶乘界验证绝对局部一致收敛；因此逐项积分、求导合法。

对 \(t=k\sigma\in(0,1)\) 和任意整数 \(\ell\ge0\)，交错级数项绝对值严格递减，所以
\[
J_\ell(t)\ge
\frac{(t/2)^\ell}{\ell!}
\left(1-\frac{t^2}{4(\ell+1)}\right)>0.
\tag{A2.6}
\]
负整数阶由 \(J_{-\ell}=(-1)^\ell J_\ell\) 处理。因此每个 \(a_n\ne0\)。

取任意 \(R>|c|+b\)，原题物理 DtN 的第 \(n\) 个符号为
\[
\lambda_n(R)=k\frac{H_n^{(1)\prime}(kR)}{H_n^{(1)}(kR)}.
\]
由 Wronskian，
\[
[g_h]_n
=a_n\{kJ_n'(kR)-\lambda_n(R)J_n(kR)\}
=-\frac{2i\,a_n}{\pi R H_n^{(1)}(kR)}\ne0.
\tag{A2.7}
\]
这是同一物理外圆上的精确完整源，且 \(U-h\) 出射，故
\((\partial_r-\Lambda_{\rm out})U=g_h\) 也成立。

### 3. 与指定平面波的完整相关性严格区别

若 \(d=(\cos\alpha_d,\sin\alpha_d)\)，原题系数严格为一的平面波关于同一圆心有
\[
p(r_0,\theta)
=\sum_{n\in\mathbb Z} i^ne^{-in\alpha_d}J_n(kr_0)e^{in\theta},
\]
所以
\[
[g_p]_n=-\frac{2i\,i^ne^{-in\alpha_d}}
 {\pi R H_n^{(1)}(kR)}.
\tag{A2.8}
\]
其除去固定 DtN 因子后的系数模长恒为 1。相反，(A2.5) 的 \(|a_n|\to0\) 当 \(|n|\to\infty\)，且有阶乘衰减。故 \(h\) 不可能是指定 \(p\)，甚至不可能是任意非零常数倍的单平面波。

因此 A2.7 的“每个通道非零”远弱于 A2.8 的完整相关性。非零通道数量、零模、一般源的存在或“已经保留出射”均不能完成原题所需排除。

## scope limitations

该构造只反检验把实际源简化为非零条件的过强引理。它明确不满足原题的固定单位平面波输入；因此不是原题反例。没有对原题障碍进行参数匹配或远场优化。

# proposition A3: 圆环高角模态的准确边界

## statement

若一个场在关于同一中心的圆环 \(a<r<b\) 中满足 \((\Delta+k^2)U=0\) 和两圆零迹，则其每个 Fourier 模态满足
\[
U_n=0\quad\text{当 } |n|\ge kb.
\tag{A3.1}
\]
因此一个在整个内圆外域满足指定平面波加出射的实际场不可能同时在一个同心外圆为零。

## proof

每个径向系数满足
\[
-(rU_n')'+\frac{n^2}{r}U_n=k^2rU_n,\qquad U_n(a)=U_n(b)=0.
\]
乘 \(\overline{U_n}\) 积分，得到
\[
\int_a^b r|U_n'|^2\,dr+
\int_a^b\left(\frac{n^2}{r}-k^2r\right)|U_n|^2\,dr=0.
\]
若 \(|n|\ge kb\)，两项非负，第一项使 \(U_n\) 为常数，边界值迫使零。该模态由径向 ODE 唯一性在整个内圆外域为零。故外圆完整源的对应模态为零，而固定平面波的 (A2.8) 对每个 \(n\) 非零，矛盾。

## scope limitations

这是精确源机制在完全可分离圆环上的校准，不是一般环域定理，也不计新的圆盘识别结论。一般 \(n(r,\theta)\) 的角模态相互耦合，以上逐模非负能量恒等式不再闭合。A1 已说明“几何系数是 log-harmonic”本身不恢复此闭合。

## 研究路径和失败位置

| 路径 | 直接可证部分 | 第一失败/未证行 |
|---|---|---|
| 保形系数 + 两相 + 电流排除 | A0 的准确换元与源配对 | 从这些局部关系推出不能有双壁；A1 精确反驳此局部版本 |
| 只保留非零原源通道 | A2.7 可以每个通道都非零 | 将全通道非零提升为固定平面波系数相关性；A2 精确反驳 |
| 圆环高模态源冲突 | A3 全链成立 | 对一般非恒定角向 \(n\) 继续逐模闭合；未证且不能删去模态耦合 |
| 原始一般 CB2D | 原题量词完整保留 | 尚无把完整指定源相关性接入任意比较几何的普遍排除 |

## 几何覆盖

本文反检验取严格嵌套、无交点的合法光滑 Jordan 双壁，所以已经足以阻止仅用局部约束的全几何证明。本文不声称把相交、切触、共享开弧、无限交点或隐藏共同流体化成光滑环域。一般同数据仅在共同无界流体 \(E\) 给同场的限制完整保留。

## 复现

A0、A1、A2、A3 均为符号或变分证明，无数值证书。A1 可固定 \(M=3,\rho=2,\varepsilon=1/4\)，在 character 空间精确定义 \(\lambda\)，再取 \(L=\sqrt\lambda/k\)。A2 可固定 \(m=1,a=1/(2k),k|c|=1/3\)，\(b\) 定义为 (A2.1) 的下一精确零点。无需有限 Fourier 截断或求根优化。

原始工具结果保存在本目录的 search_arxiv_*.json、search_web_*.json。主源索引只作定位，未以历史接受标签作为数学前提。

