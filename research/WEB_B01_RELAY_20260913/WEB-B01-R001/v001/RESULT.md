# WEB-B01-R001 / v001 — 精确保留壳层三重本征值仍不能由三源调节维持双零壁

研究类型：`WEB_CHAT_RESEARCH`  
日期：2026-09-13  
数学状态：完整解析证明草稿，已作者自审，未独立审查  
项目状态：`SOURCE_HEAD_NOT_FROZEN / NOT_PUBLISHED / NOT_TERMINAL`  
与当前仓库成果的净增量：`UNASSESSED`，不得计为已验证的新项目成果。

## 0. 输入、权限与诚实边界

本轮完整读取的任务输入是附件 `01_WEB_B01_START.md`。其原始文件共 11719 字节，SHA-256：

`88fe921abd357a91ba12313c45966e2757395f125401ddb78650c182d4d85906`

GitHub 插件查询返回：`GitHub / status=ENABLED / installed=false`；尝试发现 `GitHub` 命名空间返回没有工具，实际可发现命名空间只有 Gmail、Google_Calendar、Google_Contacts、Plugin_Management、files。随后已显示 GitHub 连接建议，但没有成功读取 GitHub 的返回。因此：

- `SOURCE_HEAD = UNKNOWN_NOT_READ`
- PR #91 当前 HEAD、`control/PROJECT_CHARTER.md`、C039 以及后续更新均未读取。
- 附件中的 `4bb6c4d5158b7ab438e3005011f223e639820ead` 仅是用户给出的历史指针，**没有被冒充为 SOURCE_HEAD**。
- 当前 GitHub 身份、仓库规则、写权限、main HEAD 和独立输出分支归属均未建立；没有发布、评论 Issue89 或更改仓库。
- 没有使用项目聊天记忆、包外项目证明、私有 transcript 或本地控制面。
- 没有调用或恢复本地 RH、Rethlas、Horizon、Codex/Work、Goal；没有安装运行时、购买额度或更改权限。
- 没有真实独立代理或 fresh 审查工具调用；本文的复核只能叫作者自审。

因此，本稿不是“已从冻结仓库继续完成”的成果，而是在输入访问障碍下，从附件公开问题出发独立完成的、可供接力核验的路线局部反模型。它不使用 C035、C038、C023、C029、C039 中任何未读取的结论。

## 1. 终端目标不变，本稿不替换它

原终端问题仍是：先固定任意 `k>0` 和 `d∈S²`，在附件的 admissible 类中，对**同一个系数一平面波**

\[
p_d(x)=e^{ikx\cdot d}
\]

证明完整复远场确定障碍物，或者给出该原平面波下不同障碍物的精确同远场反例。

本稿下面使用的 \(\widetilde a,\widetilde b\) 是**显式定义的测试入射**，不是仓库 `a_inc,b_inc` 的替代品，也没有宣称与它们相同。辅助入射下的同数据基点不是原终端 B。被否证的仅是一个无附加假设的路线蕴涵：

> 一个真实辅助双零壁基点附近，只要沿形状精确保留足够的 Dirichlet 本征值重数，就总能通过形如 \(a+(u+iv)b+zp_d\) 的源调节补偿该形变。

本文不声称仓库作者曾主张上述蕴涵。附件本来已经要求区分谱条件与物理迹；本文给出的是这一差别的一个精确、定量、实际 PDE 实例，而不是一般唯一性证明或整条继续路线的失败证明。

## 2. 精确命题

固定任意 \(k>0\)、\(d\in S^2\)，取正交单位向量 \(e_1,e_2\)，使 \((e_1,e_2,d)\) 成为正交基。只选择坐标，不改变物理入射方向或系数。

定义

\[
j_0(s)=\frac{\sin s}{s},\qquad
j_1(s)=\frac{\sin s}{s^2}-\frac{\cos s}{s},
\]

并在零点按解析延拓理解。令 \(\rho_1,\rho_2\) 是 \(j_1\) 的前两个正零点，设

\[
a=\rho_1/k,\qquad b=\rho_2/k,\qquad D_a=B_a(0).
\]

记

\[
P_2(\mu)=\tfrac12(3\mu^2-1),\qquad
P_3(\mu)=\tfrac12(5\mu^3-3\mu).
\]

**定理 R001。** 存在 \(\varepsilon>0\)、\(C>0\) 及实解析函数 \(\alpha,\beta:(-\varepsilon,\varepsilon)\to\mathbb R\)，满足

\[
\alpha(0)=\beta(0)=\alpha'(0)=\beta'(0)=0,
\quad |\alpha(t)|+|\beta(t)|\le C t^2,
\tag{2.1}
\]

使得外边界及外障碍物

\[
r_t(\mu)=b+tP_3(\mu)+\alpha(t)+\beta(t)P_2(\mu),
\]
\[
\Gamma_t=\{r_t(\omega\cdot d)\omega:\omega\in S^2\},
\quad
D_b(t)=\{r\omega:0\le r<r_t(\omega\cdot d),\ \omega\in S^2\}
\tag{2.2}
\]

具有以下性质。

**(i) 几何和精确谱。** \(D_a,D_b(t)\) 都属于原问题的 admissible 类，且 \(\overline{D_a}\subset D_b(t)\)。它们均为有界、单侧 \(C^\infty\) 边界、外域连通的障碍物。对于连通壳层

\[
\Omega_t=D_b(t)\setminus\overline{D_a},
\]

\(k^2\) 始终是 Dirichlet Laplacian 的**恰好三重**本征值。对 \(t\ne0\)，\(\Gamma_t\) 不是球面 \(\Gamma_0\)。

**(ii) 真实辅助同数据基点。** 定义整空间 Helmholtz 入射

\[
\widetilde a(x)=j_1(k|x|)\frac{x\cdot e_1}{|x|},\qquad
\widetilde b(x)=j_1(k|x|)\frac{x\cdot e_2}{|x|},
\tag{2.3}
\]

在 \(x=0\) 取解析延拓。固定 \(v=1/10\)，对每个 \(u\in\mathbb R,z\in\mathbb C\) 令

\[
g_{u,z}=\widetilde a+(u+iv)\widetilde b+z p_d.
\tag{2.4}
\]

在 \(t=0,z=0\) 时，对每个实数 \(u\)，不同障碍物 \(D_a,D_b(0)\) 对同一个 \(g_{u,0}\) 的散射场均精确为零，完整复远场均为零。

**(iii) 形变后不可能作三源补偿。** 对每个 \(0<|t|<\varepsilon\)，对所有 \(u\in\mathbb R,z\in\mathbb C\)，\(D_a,D_b(t)\) 对同一个 \(g_{u,z}\) 的完整复远场均不相同。此结论不要求 \(u,z\) 有界，也不要求它们依赖 \(t\) 时连续或可微。

**(iv) 真实边界失配的统一下界。** 设 \(U_{D_a}^{g}\) 表示入射 \(g\) 的实际总场，定义在固定球面上的拉回失配

\[
\mathcal R_t(u,z)(\omega)
=U_{D_a}^{g_{u,z}}\big(r_t(\omega\cdot d)\omega\big).
\tag{2.5}
\]

缩小 \(\varepsilon\) 后，对上述所有 \(t,u,z\)，有

\[
\|\mathcal R_t(u,z)\|_{L^2(S^2,d\omega)}
\ge c_k|t|,
\quad
c_k=\frac{k|j_1'(\rho_2)|}{2}
\sqrt{\frac{44\pi(1+v^2)}{315}}>0.
\tag{2.6}
\]

这里 \(j_1'(\rho_2)=\cos\rho_2\)。该范数是**实际迹的拉回范数**，不是远场范数，也不是有限模态近似。实际表面范数还满足

\[
\|U_{D_a}^{g_{u,z}}\|_{L^2(\Gamma_t,dS)}
\ge \frac b2 c_k|t|.
\tag{2.7}
\]

常数 \(\varepsilon,C\) 取决于 \(k\)、固定径向延拓和基准壳层的谱间隙；可选择与 \(d,u,z\) 无关。给出的 \(c_k\) 是解析显式常数；本文没有声称已数值认证一个具体可用的 \(\varepsilon\)。

## 3. 基准壳层的三重谱：含所有角动量与径向模态

### 3.1 零点隔离

\(j_1(s)=0\) 在 \(s>0\) 等价于 \(\sin s-s\cos s=0\)。令 \(f(s)=\sin s-s\cos s\)，则 \(f'(s)=s\sin s\)。用其在各半周期的符号和端点值，得到

\[
\pi<\rho_1<3\pi/2,\qquad
2\pi<\rho_2<5\pi/2.
\tag{3.1}
\]

在这两个区间分别恰有一根；\((0,\pi)\) 及 \((3\pi/2,2\pi)\) 中没有正根。因此它们确为前两个正零点，且均为简单零点。在根处利用 \(\sin\rho=\rho\cos\rho\) 可直接微分得

\[
j_1'(\rho)=\cos\rho\ne0.
\tag{3.2}
\]

特别地，\(L=b-a<3\pi/(2k)<2\pi/k\)。

### 3.2 排除所有隐藏重数

球壳 Dirichlet 问题按球谐次数 \(\ell\ge0\) 分解。径向函数 \(R\) 换元 \(w=rR\) 后，对应区间 \((a,b)\) 上的 Dirichlet 算子

\[
A_\ell=-\frac{d^2}{dr^2}+\frac{\ell(\ell+1)}{r^2}.
\tag{3.3}
\]

\(w(r)=rj_1(kr)\) 是 \(A_1\) 在本征值 \(k^2\) 的解，在 \((a,b)\) 无零点，故由一维 Sturm 振荡定理它是该扇区的第一本征函数；该径向本征值简单。

对于 \(\ell=0\)，本征值为 \((n\pi/L)^2\)。势比较给出

\[
(\pi/L)^2+2/b^2\le k^2,
\]

而 \(L<2\pi/k\) 给出 \((2\pi/L)^2>k^2\)。因此 \(\ell=0\) 没有本征值等于 \(k^2\)。

对于 \(\ell\ge2\)，由变分原理和势的逐点下界，

\[
\lambda_1(A_\ell)
\ge k^2+\frac{\ell(\ell+1)-2}{b^2}>k^2.
\tag{3.4}
\]

\(\ell=1\) 的更高径向本征值也严格大于其第一本征值。球谐的完备分解因此排除了所有其他角向或径向模态；不是有限截断判断。

故

\[
E=\ker(-\Delta_{\Omega_0}^{D}-k^2)
=\operatorname{span}_{\mathbb R}\{\phi_1,\phi_2,\phi_3\},
\quad
\phi_i=N j_1(kr)\omega_i,
\tag{3.5}
\]

其中 \(\omega_3=\omega\cdot d\)，\(N>0\) 使三函数在 \(L^2(\Omega_0)\) 正交归一。在外球面上

\[
\partial_\nu\phi_i=\gamma\omega_i,
\qquad \gamma=N k j_1'(kb)\ne0.
\tag{3.6}
\]

例如，可用以下正数作为与剩余谱距离的下界：

\[
\delta_0=
\min\left\{\frac{2}{b^2},\ \left(\frac{2\pi}{L}\right)^2-k^2\right\}>0.
\tag{3.7}
\]

理由是唯一较低本征值与 \(k^2\) 至少相距 \(2/b^2\)，\(\ell\ge2\) 的第一本征值至少高出 \(4/b^2\)，而其他径向高模态由 \(\ell=0\) 第二本征值控制。

## 4. 精确的非线性等谱形变，而非只消掉一阶导数

### 4.1 固定空间和无限维补空间求解

取固定光滑径向函数 \(\chi\)，在内球面附近为零，在外球面附近为一。对足够小的

\[
h(\omega)=tP_3(\omega_3)+\alpha+\beta P_2(\omega_3)
\]

令

\[
T_h(r\omega)=(r+\chi(r)h(\omega))\omega.
\tag{4.1}
\]

该映射固定内边界，将外边界送至半径 \(b+h\)，在参数充分小时是光滑微分同胚。径向导数可保持大于 \(1/2\)，并可保证内外边界间隔至少为 \((b-a)/2\)。

在实 Hilbert 空间 \(X=H_0^1(\Omega_0)\) 上定义拉回双线性型

\[
B_h(v,w)=\int_{\Omega_0}
\left[(DT_h^{-T}\nabla v)\cdot(DT_h^{-T}\nabla w)-k^2vw\right]
J_h\,dx,\qquad J_h=\det DT_h.
\tag{4.2}
\]

令

\[
W=\{w\in X:(w,\phi_i)_{L^2}=0,\ i=1,2,3\}.
\]

\(X=E\oplus W\)。\(B_0\) 在 \(W\) 上定义的算子 \(W\to W^*\) 可逆：它是一个强制型算子减去紧算子，所以 Fredholm 指数为零；如果它在 \(W\) 上的核含 \(w\)，又因 \(B_0(w,\phi_i)=0\)，便有 \(B_0(w,v)=0\) 对所有 \(v\in X\)，从而 \(w\in E\cap W=\{0\}\)。

使用 \(\int(|\nabla w|^2+|w|^2)\) 范数时，逆算子范数可以通过

\[
\sup_{\lambda\in\sigma(-\Delta^D_{\Omega_0}),\lambda\ne k^2}
\frac{1+\lambda}{|\lambda-k^2|}
\le 1+\frac{1+k^2}{\delta_0}
\tag{4.3}
\]

控制。\(B_h|_W\) 是 \(B_0|_W\) 的小算子范数扰动。将扰动乘基点逆的范数限制在 \(1/2\) 以下，Neumann 级数给出**形变后**真实逆；本稿没有把基点逆直接冒充为形变后逆。

故对每个 \(i\)，存在唯一 \(w_i(h)\in W\) 使

\[
B_h(\phi_i+w_i(h),w)=0\quad(\forall w\in W),
\qquad w_i(0)=0.
\tag{4.4}
\]

它们实解析依赖有限参数 \((t,\alpha,\beta)\)。定义实对称矩阵

\[
F_{ij}(h)=B_h(\phi_i+w_i(h),\phi_j+w_j(h)).
\tag{4.5}
\]

任意完整弱本征函数拉回后都唯一写成 \(e+w\)。其 \(W\) 方程强制 \(w=\sum c_iw_i(h)\)，余下方程恰为 \(F(h)c=0\)。因此有**精确恒等**

\[
\dim\ker(-\Delta^D_{\Omega_h}-k^2)=\dim\ker F(h).
\tag{4.6}
\]

这是对无限维问题的完整消元，不是将 PDE 截断为三个模态。

### 4.2 轴对称将完整矩阵方程化为两个方程

\(h\) 和 \(T_h\) 都对绕 \(d\) 的旋转不变。\(E\) 的前两基向量组成二维标准旋转表示，第三基向量是轴向不变表示；\(W\) 也不变。由 (4.4) 的唯一性，构造得到的 \(F\) 与这些旋转对易。实对称性给出

\[
F(h)=\operatorname{diag}(F_\perp(h),F_\perp(h),F_\parallel(h)).
\tag{4.7}
\]

因此 \(F_\perp=F_\parallel=0\) 等价于完整矩阵为零，也就等价于恰好三重的 \(k^2\) 本征值。

### 4.3 所用形状公式的推导

设 \(V\) 是基点形变速度，\(h=V\cdot\nu\) 是外边界法向速度，内边界速度为零。因为 \(B_0(\phi_i,\cdot)=0\)，微分 (4.5) 时 \(w_i\) 的导数项消失，得到

\[
DF_{ij}(0)[h]=B'_0(\phi_i,\phi_j)
=-\int_{\partial\Omega_0} (V\cdot\nu)
\partial_\nu\phi_i\,\partial_\nu\phi_j\,dS.
\tag{4.8}
\]

为避免将其作为未核对的黑箱，直接验证如下。微分 (4.2) 得到体积分被积式

\[
(\operatorname{div}V)(\nabla\phi_i\cdot\nabla\phi_j-k^2\phi_i\phi_j)
-\nabla\phi_i\cdot(DV+DV^T)\nabla\phi_j.
\]

利用 \(\Delta\phi_i=-k^2\phi_i\)，它是向量场

\[
Z=V(\nabla\phi_i\cdot\nabla\phi_j-k^2\phi_i\phi_j)
-(V\cdot\nabla\phi_i)\nabla\phi_j
-(V\cdot\nabla\phi_j)\nabla\phi_i
\]

的散度。边界上 \(\phi_i=0\)、\(\nabla\phi_i=(\partial_\nu\phi_i)\nu\)，所以
\(Z\cdot\nu=-(V\cdot\nu)\partial_\nu\phi_i\partial_\nu\phi_j\)。散度定理即给出 (4.8)。

只有外球面贡献，代入 (3.6)：

\[
DF_{ij}(0)[h]=-\gamma^2 b^2\int_{S^2}h(\omega)\omega_i\omega_j\,d\omega.
\tag{4.9}
\]

### 4.4 隐函数定理真的消去全部非线性失配

所需积分为

\[
\int\omega_1^2d\omega=\int\omega_3^2d\omega=4\pi/3,
\]
\[
\int P_2(\omega_3)\omega_1^2d\omega=-4\pi/15,
\quad
\int P_2(\omega_3)\omega_3^2d\omega=8\pi/15.
\]

由于 \(P_3\) 为奇函数，\(\int P_3(\omega_3)\omega_i^2d\omega=0\)。故

\[
D_{(\alpha,\beta)}(F_\perp,F_\parallel)(0)
=-\gamma^2b^2
\begin{pmatrix}
4\pi/3&-4\pi/15\\
4\pi/3&8\pi/15
\end{pmatrix},
\tag{4.10}
\]

其行列式为

\[
\gamma^4b^4\frac{16\pi^2}{15}\ne0,
\tag{4.11}
\]

而 \(D_t(F_\perp,F_\parallel)(0)=0\)。

实解析隐函数定理产生唯一的小函数 \(\alpha(t),\beta(t)\)，使两个**完整非线性**方程精确为零。对该恒等式在零点微分，由 (4.10) 可逆和零的 \(t\) 导数，得到 \(\alpha'(0)=\beta'(0)=0\)；在较小区间 Taylor 估计给出 (2.1)。

(4.6) 和 (4.7) 于是证明每个小 \(t\) 的本征值恰好三重。小形变保持 \(r_t>a\)、\(r_t>0\) 及球形拓扑，所以所有几何仍 admissible。\(P_3,1,P_2\) 线性无关；当 \(t\ne0\) 时，\(r_t\) 不可能恒等于 \(b\)，甚至不可能为任意常数。定理 (i) 得证。

## 5. 实际散射场、全角向恒等与不可补偿性

### 5.1 测试入射合法，但不是终端平面波

\(j_0(k|x|)\) 是整空间光滑 Helmholtz 解。直接微分给出

\[
\widetilde a=-k^{-1}\partial_{e_1}j_0(k|x|),\qquad
\widetilde b=-k^{-1}\partial_{e_2}j_0(k|x|).
\tag{5.1}
\]

这证明 (2.3) 在原点无奇性，并在整个 \(\mathbb R^3\) 满足 Helmholtz。两者在半径 \(a,b\) 的球面上均为零。因而对 \(g_{u,0}\)，取总场等于入射、散射场为零，就满足两个障碍物的完整外域问题。外部 Dirichlet 出射唯一性保证这正是实际散射解，证明 (ii)。

### 5.2 内球的平面波总场严格轴对称

令

\[
H(r,\mu)=U_{D_a}^{p_d}(r\omega),\qquad \mu=\omega\cdot d.
\tag{5.2}
\]

其不依赖方位角 \(\varphi\)：任何固定 \(d\) 的空间旋转都保持内球、入射 \(e^{ikr\mu}\)、边界条件和出射条件。旋转后的解由外域问题唯一性等于原解。

散射问题关于入射复线性，并且测试源在内球的散射场为零，因此

\[
U_{D_a}^{g_{u,z}}(r,\mu,\varphi)
=j_1(kr)\sqrt{1-\mu^2}
\big[\cos\varphi+(u+iv)\sin\varphi\big]
+zH(r,\mu).
\tag{5.3}
\]

此式是实际 PDE 解的精确表达，不是球谐截断；\(H\) 包含平面波响应的全部径向与角向内容。

### 5.3 不存在任何 \(u,z\) 的精确同数据补偿

假设某个 \(0<|t|<\varepsilon\) 和某对 \(u,z\) 使两个障碍物同远场。它们相同入射下的散射场之差出射且远场为零。Rellich 引理给出其在外障碍物外域相等。由于 \(\overline{D_a}\subset D_b(t)\)，内球总场光滑地定义到 \(\Gamma_t\)，而外障碍物总场在那里为零；所以

\[
U_{D_a}^{g_{u,z}}|_{\Gamma_t}=0.
\tag{5.4}
\]

把 (5.3) 中 \(r\) 取为轴对称的 \(r_t(\mu)\)，再对方位角乘 \(\cos\varphi\) 积分。\(H\) 项和 \(\sin\varphi\) 项积分均为零，得到

\[
\pi j_1(k r_t(\mu))\sqrt{1-\mu^2}=0
\qquad(-1<\mu<1).
\tag{5.5}
\]

选择足够小的参数区间，使全部 \(r_t(\mu)\) 落在 \(b\) 的一个只含这一零点的邻域。由 (5.5)，\(r_t(\mu)=b\) 在 \((-1,1)\) 上成立。连续性给出端点也成立；由 \(P_3,1,P_2\) 的线性无关性，必有 \(t=0\)，矛盾。由此证明 (iii)。

这不是“缺少能走的某个图”或“证书失败”。它是对本定理限定的实际几何族和实际源族，利用真实总场作出的精确不可能性证明。

## 6. 统一的非零失配下界

在拉回球面测度 \(d\omega=d\varphi\,d\mu\) 下，\(\cos\varphi\)、\(\sin\varphi\)、常数彼此正交。由 (5.3) 直接得到

\[
\begin{aligned}
\|\mathcal R_t(u,z)\|_{L^2(S^2)}^2
={}&\pi(1+u^2+v^2)
\int_{-1}^{1}(1-\mu^2)j_1(k r_t(\mu))^2\,d\mu\\
&+2\pi|z|^2\int_{-1}^{1}|H(r_t(\mu),\mu)|^2\,d\mu.
\end{aligned}
\tag{6.1}
\]

该恒等式对所有实 \(u\)、复 \(z\) 都成立，不存在可以由二者作破坏性相消的交叉项。

由 (2.1)、\(j_1(kb)=0\) 和解析 Taylor 展开，在 \([-1,1]\) 上一致地有

\[
j_1(k r_t(\mu))
=k j_1'(kb)tP_3(\mu)+O(t^2).
\tag{6.2}
\]

而精确积分为

\[
\int_{-1}^{1}(1-\mu^2)P_3(\mu)^2\,d\mu=\frac{44}{315}.
\tag{6.3}
\]

故加权 \(L^2\) 范数的三角不等式给出

\[
\left(\int_{-1}^{1}(1-\mu^2)j_1(k r_t(\mu))^2d\mu\right)^{1/2}
\ge k|j_1'(kb)|\sqrt{44/315}\,|t|-C_2t^2.
\tag{6.4}
\]

选择 \(\varepsilon\) 小到二次余项不超过一次项的一半，再在 (6.1) 中舍弃非负的 \(u^2\) 增量及 \(z\) 项，得到 (2.6)。\(C_2\) 来源于固定解析隐函数与 Bessel 函数的局部 Taylor 界，独立于 \(u,z\)。

最后，径向图的表面积元为

\[
dS=r_t^2\sqrt{1+|\nabla_{S^2}r_t|^2/r_t^2}\,d\omega.
\]

把参数进一步缩小到 \(r_t\ge b/2\)，其 Jacobian 至少为 \((b/2)^2\)，证明 (2.7)。定理全部得证。

## 7. 与终端链的关系和严格作用域

本稿保留的结论是：在一个完全展开的真实辅助双零壁基点附近，甚至让壳层 \(k^2\) 保持**三重、精确、非线性**本征值，也不足以让一个具有固定平面波方向的三源族补偿指定形变。这里还有统一的真实迹下界，不是因为数值求解失败才判断不存在。

本稿没有证明下列任何命题：

- 原平面波的同远场障碍物存在或不存在。
- 所有固定 pair 的共同入射空间、所有形状或原问题纤维具有新的全局维数限制。
- 当前仓库的实际 `a_inc,b_inc` 或局部形变族服从本反模型的轴对称分解。
- 允许两道壁同时变化、允许不同源族或离开轴对称形变后仍不存在物理继续。
- 局部非补偿性能推出任意全局分支没有端点或没有其他出口。

尤其不能把本结论用来否证“继续研究全局物理解集”这条大路线。它只能排除或诊断明确满足本稿几何和源作用域的补偿机制。

## 8. 先例核查、依赖和撤回的晋升

### 8.1 普通基础依赖

采用的标准基础包括：光滑有界 sound-soft 障碍物外域 Dirichlet 散射的存在唯一性与复线性、Rellich 引理、球谐完备分解、一维 Sturm 振荡定理与变分原理、紧嵌入下的 Fredholm alternative、Banach 空间逆算子扰动和有限维实解析隐函数定理。

本稿承重的“恰好三重谱”“形变后补空间可逆”“完整矩阵消元”“形状导数”“参数 Jacobian 可逆”“源无法补偿”“定量下界”均已在文中展开。没有将任何项目 PASS、摘要或数值残差当作数学前提。

### 8.2 已核对的公开来源范围

[S1] Masaru Ikehata, *On uniqueness in the inverse obstacle problem via the positive supersolutions of the Helmholtz equation*, 原文标记 Final February 10, 2012；arXiv:1912.05139v1。实际取得七页解析文本。重点核对 §1.1（Gintides 的改进）和 §2。该文明确回顾用复共轭/实虚部独立得到第二 Dirichlet 本征值障碍。因此本轮最初想到的“实虚部独立，所以必须有至少二重谱”**不能作为新发现晋升**。其在本稿中只构成先例与背景，不是新命题。

[S2] Vladimir Kozlov and Johan Thim, *Hadamard Asymptotics for Eigenvalues of the Dirichlet Laplacian*, arXiv:1809.08580v1，2018；期刊版 Journal de Mathématiques Pures et Appliquées 140 (2020), 67–88。实际读取解析输出中的引言和 Theorem 1.1/1.2，未读取全部二十一页。只用来核对多重本征值形状矩阵的先例，不调用该文非光滑域定理。本文所需的光滑版本已由 (4.2)–(4.11) 独立推导。

两篇 PDF 的 web 截图调用均返回内部/缓存错误；一次容器下载也失败。没有伪称视觉核验成功。本文不依赖解析文本中不能确认的图表或其非平凡定理的省略证明。

Gintides 原文 *Local uniqueness for the inverse scattering problem in acoustics via the Faber–Krahn inequality*, Inverse Problems 21 (2005), 1195–1205，只由 [S1] 定位，**未取得全文**，不作为额外已核验承重来源。

### 8.3 保留的失败和作用域收缩

1. 起初考虑把二重谱必要性作为本轮增量；先例核查发现它已有文献归属，撤回其“新增”候选身份。数学命题本身没有被反驳。
2. 不能从一阶矩阵为零宣称存在精确等谱形变；修复是第 4 节对完整非线性双线性型进行补空间消元，再用两个真实参数解完整方程。
3. 不能把一般边界失配分解成互不干扰的角模态；本文只在严格轴对称几何、球形内障碍物和明确测试源下使用该分解。
4. 不能把辅助同数据基点称为终端反例；该错误表述在本稿中从未晋升。

## 9. 实际计算和作者自审

随附 `checks.py` 已实际运行，`checks.txt` 是其真实输出。SymPy 精确核对了：

- (4.10) 的四个角积分及行列式 \(16\pi^2/15\)；
- \(P_3\) 的两个一阶矩为零；
- (6.3) 的 \(44/315\)；
- 所用 \(j_1\) 的径向微分方程、\(j_0'=-j_1\)、根处 \(j_1'=\cos\rho\)。

另有 mpmath 浮点根值和常数诊断，不是区间认证：

\[
\rho_1\approx4.4934094579090641753,\quad
\rho_2\approx7.7252518369377071642,\quad
c_k/k\approx0.0427322376592471.
\]

精确证明仅使用解析隔离区间与符号恒等式，不使用这些浮点值判断无限谱、误差覆盖或存在区间。

作者自审已特别检查：原点可去性；两个根的次序及简单性；全部角动量和径向模态；原始入射方向与系数不变；壳层和两个障碍物的区别；非线性而非一阶等谱；实参数对实对称谱矩阵的控制；边界零条件来自 Rellich 的位置；方位角投影不遗漏交叉项；拉回测度和真实表面测度的差别；对无界 \(u,z\) 的量词；本稿不证明终端 A/B。

验证状态：

```text
EXACT_ALGEBRA_CHECKS = PASS
PDE_DISCRETIZATION = NOT_RUN
NUMERICAL_CONTINUATION = NOT_RUN
EXPLICIT_EPSILON_CERTIFICATION = NOT_RUN
RETHLAS = NOT_RUN
HORIZON = NOT_RUN
LEAN = NOT_RUN
INDEPENDENT_AUDIT = NOT_RUN
AUTHOR_SELF_REVIEW = COMPLETED_NOT_INDEPENDENT
TERMINAL_A = NOT_PROVED
TERMINAL_B = NOT_CONSTRUCTED
CANONICAL_PROMOTION = NOT_REQUESTED_NOT_PERFORMED
PUBLISH_STATUS = NOT_PUBLISHED
```

## 10. 下一项可执行工作

首先恢复本会话的合法 GitHub 读取能力，实际读取 PR #91 HEAD 并冻结 `SOURCE_HEAD`，按附件读取当前结果入口和研究图。随后只对当前正在使用的真实源与真实形状族，核对是否存在类似的不可补偿角向分量或更一般的实际迹余核；不能直接把本稿测试源改名为仓库源。先完成这个精确对应和重复性检查，再决定本稿是新增引理、已有结果的显式实例，还是仅供诊断的旁路材料。
