# U1：固定非零 ε 双壁机制的全部有限阶范围

2026-10-22，sub7；同一已释放 U1 份额。
执行任务：`tasks/helper_finite_order_wall_extension_20261022.md`。
全文为 **ADVICE / UNVERIFIED**，不是 fact、native verdict 或已获准的工人派发。

**结论：一般阶计算没有发现四阶以上的共振。** 若消去已知实相位后的剩余场有精确阶数 $n=2m\ge4$，其完整水平反射缺陷的第一系数是

\[
 \gamma_nL=\frac{k^2(n-2)}{6(n+1)}L
          =\frac{k^2(m-1)}{3(2m+1)}L\ne0.
\tag{0.1}
\]

竖向系数是 $(-1)^{m-1}\gamma_nL$。自由的下一谐波系数完全抵消，全部 Vekua 尾项低于这个缺陷的主量级。匹配到 $J_{n+2}$ 已足以使固定 ε 的未知商误差更小，无需无限 Taylor 收敛或 ε→0。

唯一首阶共振是 $n=2$，对应已经存在的 $u_\epsilon$ 倍数。不能仅凭有限阶缺陷把“与它有相同全部 jets 的非零平坦差”删去。不过，指定历史 R001 的**一侧光滑 Dirichlet 有限阶定理**恰好覆盖这个差，提供了独立而准确的 flat-null 输入。因此在明确采用该历史证明后，可以提出一个完整的局部一维性候选：当前精确族、两完整壁及实际重叠上的实解空间只有 $\mathbb R u_\epsilon$。这仍是待工人整体证明与合法核验的建议；不是原题一般唯一性。

## 1. 精确复用账本与本次阅读边界

固定 PROBLEM、当前 GUIDANCE、OPERATOR 当前覆盖和指定任务已读。本任务不改变 3C+3U、门禁、模型、账号或 Goal。旧历史中的物理构造禁令按当前覆盖处理。

| 来源 | 本次实际读取／绑定 | 本次作用和证据边界 |
|---|---|---|
| `workers/max3/drafts/U1_fixed_epsilon/fixed_epsilon_obstruction.md` | 全部 915 行；SHA256 `5b8d11d318ecd446b3b509ce1feb13d5b2bd247e906fab28fe9901057fb6b2d0` | AUTHOR GM01a2d0e283e483a4。复用其 §§3–8 已完整写出的 collar、双向 Volterra 逆、双特征产品域、尖锐指数和真实整壁商机制；不把它列为 accepted 前驱。 |
| 同目录 `self_audit.md` | 全部 210 行；SHA256 `422a71fcbab6da11e38b6751620caa674220e6f2609c13fecd93e29d3ed7c99f` | 保留正实轴小量不能直接旋转的反检验，以及完整复商对它的处理；不重做四阶审查。 |
| native `483bc1bc498ca747` | 本 helper 上轮精确读回的完整 statement／proof，本轮全文读；两提取文件 SHA256 分别为 `bd6bd0b8a4c51c89e7a52dc840c6fc4c6bcddb362b9554fad46b1f29b206aeb6`、`946a5c27aacee5621212aaaefc314b7980980caf5237d59db89a5c51a77beb30` | 只按接受范围保留精确族、两壁几何、四阶参考缺陷与一阶变分。一般 $n$ 的系数在本文另推，未归给 native483。 |
| `literature/notes/fixed_epsilon_whole_audit.md` | 全部 258 行；SHA256 `e3be883ca02dd08baa817de327ae9357ac5be5f321a0f87de37ccbbc7b1c782e` | 上轮整稿审查是 ADVICE。本轮沿用其中已读的 752 行 collar 及文献账本，没有宣称再次全文读原 752 行文件或 CDN 原文；其当前内部采用版 §§3–5 已全文读。 |
| `planar_positive_history_coverage.md`、`history_r017_interfaces.md` | 定向读 R001、R010、R013 条目、原件索引及有关局部／全局范围 | 保留高可信历史；这些地图不是新事实，也不代替下面实际使用的原证明。 |
| R001 `C/BOUNDARY_ORDER_AND_TRANSFER.md` | 完整 91 行，读 R017 供应副本 `input/references/R001_BOUNDARY_ORDER.md`；与固定提交 `ce7d35d53c1c7ead4963a728ad03423a3107dbb8` 的原件哈希相同：`d64cb362dcdfa74ddf74120229916edd58dd3ffbe8c8a6746b6e1f5ee218926e`。另读两份 `results/reviews/{pde_review,physics_review}/FIRST_REPORT.md` 的 S1 重建和范围 | 直接解决本地 flat-null 的历史输入。它适用于任意非零实 Helmholtz 解的光滑零壁一侧，不需要原单位平面波，也不需要壁解析。历史两份限定审查继续有效；本次使用尚非本项目 native 前驱。 |
| R010 A001 §9 | 固定供应树 `a3331d9111f12cbdccee1ec8171929016b26866d` 中 `R010/results/frozen/A_001/PERSONAL_DERIVATION_001.md` §9；全文对象 SHA256 `d3620966c590d2e79200d120eec66fb444724232fe1cfe4003a6e96dddaeb1e1`。读 R1_002 首报相关重建及 MAIN_003 `SCOPED_ADJUDICATION_003.md` | 复用有限 Helmholtz 齐次提升、保留自由共振系数及比较不同阶的思想。其五阶几何条件不是本缺陷公式的前驱。本族壁的所有偏离 jets 为零，自动通过该必要条件；本文不声称推翻它。注意其 $K=k^2$，本文 $K=k^2/4$。 |
| R013 MAIN002 §§2、5 | R017 副本 `R013_MAIN002.md`，SHA256 `7e2308e8c48fc89308a53329821fe3b211259f79150c6ae2acc876d7a9e01f56`；另读固定 R013 提交 `1a841a0ca7cee92917f34a6644e4f88534e65fd4` 两份 `R1_001/R2_001/FULL_RECONSTRUCTION_001.md` 的共同芽部分 | 保留真实开 collar 相等才可传播共同壁的范围，不能从 jets 相等得到场芽相等，也不能识别全部隐藏流体。本文 flat-null 用的是 R001，不偷借 R013 全局结论。 |
| C093–C095 | 本轮只保留任务／当前 GUIDANCE 已指定的正面基线，未重读原件、未作证明依赖 | 一般局部解析输入逆、同一原 plane 的实际远材料照射和联合闭合机制均不被本特殊非解析顶点族的局部排除否定。无三维 fact 转移。 |

历史 Git 原件全部来自本项目供应的 `materials/rethlas-history-20261021/repository.git`，未访问其他项目或旧运行目录。下面凡调用既有 AUTHOR 单元，均明确说明需在未来完整工人证明中内部采用；本报告本身没有把它提升为事实。

## 2. 保持不变的族、域和完整算子

固定 $k>0$，记 $z=x+iy$、$B_R=\{x^2+y^2<R^2\}$，设

\[
 a=k/\sqrt2,\quad K=k^2/4,\quad
 \lambda=e^{i\pi/8},\quad c=\cos(\pi/8),\quad b=\sin(\pi/8).
\]

在原连续辐角 $-9\pi/16<\arg z<17\pi/16$ 上，保留

\[
 h(z)=e^{-\lambda/\sqrt z},\quad H_0=h,\qquad
 H_\ell(z)=\frac1{(\ell-1)!}\int_0^z(z-t)^{\ell-1}h(t)\,dt,\quad \ell\ge1,
\]
\[
 W(Z,\Xi)=\sum_{\ell\ge0}\frac{(-K)^\ell}{\ell!}\Xi^\ell H_\ell(Z),
 \quad q(x,y)=\Re W(z,\bar z),\quad
 u_\epsilon=\sin(ax)\sin(ay)+\epsilon q.
\tag{2.1}
\]

所有积分沿径向，全部级数保留。实壁为 $y=g_h(x)$、$x=g_v(y)$，两种参数的正负半轴都在范围内；流体半域仍为

\[
 H_h=B_R\cap\{y>g_h(x)\},\qquad
 H_v=B_R\cap\{x>g_v(y)\},\qquad \Omega=H_h\cup H_v.
\tag{2.2}
\]

实场 $v_h,v_v$ 分别光滑到整个壁和顶点，解原正 $k$ 方程，分别在自己的整壁为零，并在整个实际开重叠相等。人工外圆不加边界条件。缩小 $R$ 后，两半域及其实际开重叠具有所需连通性；重叠含正象限内具有固定角余量的子扇区。

完整径向算子为

\[
 T_\eta f(r)=f(r)+\sum_{\ell\ge1}
 \frac{(-\eta)^\ell r^{2\ell}}{\ell!(\ell-1)!}
 \int_0^1(1-t)^{\ell-1}f(tr)\,dt,
\]
\[
 S_\eta f(r)=f(r)+\sum_{\ell\ge1}
 \frac{\eta^\ell r^{2\ell}}{\ell!(\ell-1)!}
 \int_0^1t^{\ell-1}(1-t)^{\ell-1}f(tr)\,dt.
\tag{2.3}
\]

记 $M_Rf=Rf$。用既有完整核证明的 $S_\eta T_\eta=T_\eta S_\eta=I$，包括连续平坦射线函数和复参数。写

\[
 C_\eta[R]=S_\eta M_R T_\eta,\quad R_i(r)=R(ir),\quad
 \nu=e^{-3i\pi/8}=b-ic,
\]
\[
 F_d(r)=e^{-d/\sqrt r},\quad
 G(r)=\Re F_\lambda(r)+\Re F_\nu(r),\quad
 E_-(r)=e^{-b/\sqrt r}.
\tag{2.4}
\]

这些定义与 native483／固定 ε 整稿一致；$-K$ 只来自复旋转，不改变物理方程。

## 3. 任意有限阶的共同 jets 与精确参考场

完整壁的平坦偏移与实际重叠给共同 jets，并给所有纯轴导数为零。实际 PDE 在真流体内求导再取顶点极限给

\[
 v_{i,j+2}=-v_{i+2,j}-k^2v_{i,j}.
\tag{3.1}
\]

从任一纯轴递推，任一指标为偶数的系数均为零。这里仅说 jets 双奇，不把实际场跨非解析壁反射成双奇函数。若共同 jets 不全为零，其首阶必为 $n=2m\ge2$，首齐次项为双奇调和多项式。写

\[
 P_n=\frac{a^2L}{n}\Im z^n,\qquad L\in\mathbb R\setminus\{0\},
 \quad \sigma=(-1)^{m-1}.
\tag{3.2}
\]

因此两个坐标法向首项分别为 $a^2L t^{n-1}$、$a^2\sigma L t^{n-1}$。特别地，归一化

\[
 L=\frac{\partial_x^{n-1}\partial_yv(0)}{a^2(n-1)!}
\tag{3.3}
\]

与旧四阶 $L$ 完全相同。

取任何偶数 $N\ge n+2$。对调和齐次 $B_j$ 使用精确提升

\[
 \mathcal L_kB_j=B_j\sum_{\ell\ge0}
 \frac{(-K)^\ell j!\,(x^2+y^2)^\ell}{\ell!(j+\ell)!}.
\tag{3.4}
\]

从 $j=0$ 到 $N$ 逐次消去已匹配齐次项；(3.1) 保证每次残余调和。所得有限和 $A=\sum_{j\le N}\mathcal L_kB_j$ 是精确实解析 Helmholtz 解、双奇、在两完整轴为零，并满足 $J_NA=J_Nv$。没有把 Taylor 截断当成解，也没有假设 $v$ 的无限 Taylor 级数收敛。

## 4. 一般阶的两个实际法向参考商

令 $\rho^2=x^2+y^2$。到次数 $n+2$，完整 PDE 强制

\[
 A=P_n-\frac{k^2}{4(n+1)}\rho^2P_n+P_{n+2}^{\mathrm{free}}
       +O(|(x,y)|^{n+4}),
\quad
 P_{n+2}^{\mathrm{free}}=\frac{a^2B}{n+2}\Im z^{n+2},
\tag{4.1}
\]

其中 $B\in\mathbb R$ 完全自由。因 
\(\Delta(\rho^2P_n)=4(n+1)P_n\)，该正频率修正不可删除。下一谐波的竖向符号为 $-\sigma$，不是 $\sigma$。

设

\[
 D(t)=a\sin(at)=a^2t\left(1-\frac{k^2t^2}{12}+O(t^4)\right),
 \quad R_h=\frac{A_y(t,0)}{D(t)},\quad R_v=\frac{A_x(0,t)}{D(t)},
\]
\[
 \delta_n=\frac{k^2}{12}-\frac{k^2}{4(n+1)}
          =\frac{k^2(n-2)}{12(n+1)}.
\tag{4.2}
\]

两个可去解析偶商的实际展开为

\[
 R_h(t)=Lt^{n-2}+(B+\delta_nL)t^n+O(t^{n+2}),
\]
\[
 R_v(t)=\sigma Lt^{n-2}+\sigma(\delta_nL-B)t^n+O(t^{n+2}).
\tag{4.3}
\]

利用 $i^{n-2}=\sigma$、$i^n=-\sigma$，得到

\[
 R_h(r)-R_v(ir)=2\delta_nLr^n+O(r^{n+2}),
\quad
 R_v(r)-R_h(ir)=2\sigma\delta_nLr^n+O(r^{n+2}).
\tag{4.4}
\]

首项 $r^{n-2}$ 对每个 $m$ 都抵消；自由 $B$ 也对每个 $m$ 都抵消。更高自由 jets 只能进入 $O(r^{n+2})$。这是通用计算，不是若干小阶抽样归纳。

## 5. 完整反射算子、分支和第一非零缺陷

不只使用 (4.4)。保留原完整复化

\[
 Q(Z,\Xi)=\frac12\sum_{\ell\ge0}\frac{(-K)^\ell}{\ell!}
 \bigl[\Xi^\ell H_\ell(Z)+Z^\ell H_\ell^*(\Xi)\bigr].
\tag{5.1}
\]

这里 $H_\ell^*(\Xi)=\overline{H_\ell(\bar\Xi)}$ 定义在原扇区的共轭扇区上。正参数继续迹和负物理迹分别满足

\[
 Q_h^+(\tau)=Q_v^+(\tau)
     =T_K[(F_\lambda+F_{\bar\lambda})/2](\tau),
 \quad Q_h^-(r)=Q_v^-(r)=T_K\Re F_\nu(r).
\tag{5.2}
\]

正横向特征对为 $(\tau,\tau)$，正竖向为 $(i\tau,-i\tau)$。在 $\tau=ir$ 后竖向对是 $(-r,r)$，而负水平**物理**对是 $(-r,-r)$，其辐角为 $(\pi,-\pi)$。两者从未识别；(5.2) 的负支有自己的物理平方根。

完整径向公式给

\[
 (T_Kf)(ir)=T_{-K}[f(i\,\cdot)](r),\qquad
 (S_Kf)(ir)=S_{-K}[f(i\,\cdot)](r),
\]
\[
 F_\lambda(ir)=F_{\bar\lambda}(r),\qquad
 F_{\bar\lambda}(ir)=F_\nu(r).
\tag{5.3}
\]

由于 $R_h,R_v$ 实偶，$R_j(ir)$ 在实 $r$ 上为实，完整取实部后仍恰是同一个 $G$。定义与原稿相同的全缺陷

\[
 \mathcal D_h^A=\{C_K[R_h]-C_{-K}[(R_v)_i]\}G,
 \quad
 \mathcal D_v^A=\{C_K[R_v]-C_{-K}[(R_h)_i]\}G.
\tag{5.4}
\]

原稿 §7 的权估计对每个固定实数 $p$、$q_0=1,2$ 均成立：若输入的模不超过 $Cr^p\mathcal E^{q_0}$，则完整 $S_\eta-I,T_\eta-I$ 的模不超过

\[
 C' r^{p+5/2}\mathcal E^{q_0},\qquad \eta=\pm K.
\tag{5.5}
\]

它保留端点精确指数，允许负 $p$，并在已付的复参数域成立。对每个 $d=\lambda,\bar\lambda,\nu,\bar\nu$，先把 $T_\eta F_d-F_d$ 乘以 $R=O(r^{n-2})$，再对整个 $R T_\eta F_d$ 使用外层 $S_\eta-I$，得到

\[
 C_\eta[R]F_d=R F_d+
 O\!\left(r^{n+1/2}e^{-\Re d/\sqrt r}\right).
\tag{5.6}
\]

这是对全部级数的绝对包络估计，不除以振荡实部。结合 (4.4)，

\[
 \mathcal D_h^A(r)=\gamma_nLr^nG(r)+O(r^{n+1/2}E_-(r)),
\]
\[
 \mathcal D_v^A(r)=\sigma\gamma_nLr^nG(r)
                         +O(r^{n+1/2}E_-(r)),
 \quad \gamma_n=\frac{k^2(n-2)}{6(n+1)}.
\tag{5.7}
\]

沿同一个 $r_j=(c/(2\pi j))^2$，$G(r_j)/E_-(r_j)\to1$。因而 (5.7) 除以 $r_j^nE_-(r_j)$ 的两极限为 $\gamma_nL,\sigma\gamma_nL$。对每个 $n\ge4$ 均非零。$n=4$ 恢复 native 的 $\pm k^2L/15$，只是归一化交叉核对，通用证明不依赖此特例。

## 6. 有限匹配阶如何支付固定 ε 的完整误差

现在保持这一个非零 ε 固定。取 $N=n+2$，并将既有整稿 §§3–5 的余项指数 $11$ 换成 $N+1$。这是该证明的有限指数参数变化，不需要重建另一种 collar。

具体对应关系如下：真实半域上的有限 Taylor 余项是 $O(r^{N+1-|\alpha|})$；缩放半盒的 $H^1$ 输入是 $O(r^{N+1})$。非零迹 lift 及 forcing 仍是解析指数小量，能吸收任何这个固定的有限幂。CDN 解析模数、完整缩放算子、重叠粘合和角余量不因 $N$ 改变。随后完整 $S_K$ 保持该有限幂，势的圆弧归一化误差为 $O(r^{N+1})$，产品域 Cauchy 估计给

\[
 |\partial_Z^p\partial_\Xi^q(V-\mathcal A)|
      \le C r^{N+1-p-q},\qquad p+q\le2.
\tag{6.1}
\]

这里仍是 $S_\delta=\{0<|z|<R':-\pi/2-\delta<\arg z<\pi+\delta\}$，$0<\delta<\pi/16$，及真实产品域 $S_\delta\times S_\delta^*$。估计使用其中 $|Z|,|\Xi|\asymp r$ 且保留固定角余量的集合；不填补缺失象限。原稿 (36) 的完整复短段、(37) 的负物理短段均保留。负物理指数仍为 $b$，不换成 collar 的较弱 $b_0$。常数及缩小后的半径可依赖 $n,N,A,v,\epsilon$，不要求对所有阶一致。

对任一已付短段，记 $B_j=N_j[u_\epsilon]$、$C_j=N_j[v]$，$C_j^0=D R_j$；$N_j$ 是原稿 (40) 的整段坐标法向平均。整壁零值给精确身份

\[
 f_j=\epsilon Q_j\frac{C_j}{B_j},\qquad
 \frac{C_j}{B_j}-R_j
   =\frac{C_j-C_j^0-R_j(B_j-D)}{B_j}.
\tag{6.2}
\]

该身份在两负物理段成立，也先作为完整全纯身份继续到正参数复域。无除以 $q,g_j$ 或振荡余弦。正参数复域上 $E(\tau)=|F_\lambda(\tau)|+|F_{\bar\lambda}(\tau)|$，$|\arg\tau|\le\pi/2$，平方根从正实轴继续。令 $E_*=E(\tau)$ 或 $E_-(r)$，原完整已知 $Q$ 和壁给

\[
 |g_j|\le C|\epsilon|r^{-1}E_*,\quad
 |B_j-D|\le C|\epsilon|r^{-3/2}E_*,\quad |B_j|\ge c_k r/2.
\tag{6.3}
\]

一般阶 $A$ 与 (6.1) 给

\[
 |C_j-C_j^0|\le C r^N+C r^{n-2}|g_j|,
 \quad |C_j^0|\le C r^{n-1},\quad |R_j|\le C r^{n-2}.
\]

将这些量代入**精确**减法式 (6.2)，得到

\[
 \left|\frac{C_j}{B_j}-R_j\right|
 \le C\left(r^{N-1}+|\epsilon|r^{n-4}E_*
                    +|\epsilon|r^{n-9/2}E_*\right)
 \le C\left(r^{N-1}+|\epsilon|r^{n-9/2}E_*\right).
\tag{6.4}
\]

再乘已经提取的 $\epsilon Q_j$，四个实际迹的误差统一为

\[
 |e_j|\le C\left(|\epsilon|r^{N-1}E_*
                   +\epsilon^2 r^{n-9/2}E_*^2\right).
\tag{6.5}
\]

在 $n=4,N=10$ 时恰为原稿的 $r^9E_*,r^{-1/2}E_*^2$。本次选 $N=n+2$ 已足够；无需保留十阶这一特定数字。

一个实际势 $F$ 及完整逆给原稿 (55)–(56) 的两条身份，所有解析和非解析平坦部分都还在 $F$ 内。用 (5.2)–(5.4) 和四个误差分解，仍得到

\[
 0=\epsilon\mathcal D_h^A+\mathfrak e_h,
 \qquad 0=\epsilon\mathcal D_v^A+\mathfrak e_v.
\tag{6.6}
\]

例如
\(\mathfrak e_h=S_Ke_h^++S_Ke_h^--2\Re S_{-K}[e_v^+(i\,\cdot)]\)，竖式交换 $h,v$。完整权估计 (5.5) 保持 (6.5)，且复域已先给 $E(ir)\le2E_-(r)$，因此

\[
 |\mathfrak e_j(r)|\le C\left(|\epsilon|r^{N-1}E_-(r)
                   +\epsilon^2 r^{n-9/2}E_-(r)^2\right).
\tag{6.7}
\]

沿 $r_j\to0$，

\[
 \frac{|\mathfrak e_j(r_j)|}{|\epsilon|r_j^nE_-(r_j)}
 \le C\left(r_j^{N-1-n}+|\epsilon|r_j^{-9/2}E_-(r_j)\right)
 \longrightarrow0.
\tag{6.8}
\]

$N=n+2$ 使第一项为 $r_j$；第二项对每个固定非零 ε 都趋零。结合 (5.7)，(6.6) 对每个 $n=2m\ge4$ 矛盾。没有先让 ε→0，没有仅旋转正实轴估计，也没有可独立选择的四个平坦误差。

## 7. 二阶共振、合法相减与平坦余项

在 $n=2$ 时 $\gamma_2=0$。这是结构性共振，不是漏算某个高阶例外：令 $u_0=\sin(ax)\sin(ay)$，则其两个参考商严格为 1，完整逆给

\[
 C_K[1]=C_{-K}[1]=I,
 \qquad \mathcal D_h^{u_0}=\mathcal D_v^{u_0}=0.
\tag{7.1}
\]

实际 $u_\epsilon$ 自己确实满足全部两壁／重叠条件。因此原缺陷不能排除这一倍数方向，也不应排除。

若实际 $v$ 的首阶为二，(3.2) 给唯一实数 $L=\partial_{xy}v(0)/a^2$。由于 $q$ 全阶平坦，$J_2u_\epsilon=a^2xy$，故

\[
 w=v-Lu_\epsilon
\tag{7.2}
\]

消掉共同二阶项。这个相减在两个原半域分别进行，使用同一个实数 $L$：两场解同一线性 PDE、在同一整壁为零、光滑到同一闭半域，并在整个重叠一致；全部条件都保留。于是严格区分三种情形：$w=0$；$w$ 有更高有限阶 $2m\ge4$；$w\ne0$ 但所有顶点 jets 为零。§6 只直接排除第二种。

对精确解析参考场还有一个有用的完整准则：先相减 $A-Lu_0$。若它不恒零，解析性使它有某个首阶 $n\ge4$，线性性及 (7.1) 再用 (5.7) 排除零缺陷。因此两全缺陷在解析轴零参考类中的共同核恰为 $\mathbb R u_0$。这不能自动转成实际 $C^\infty$ 场的核准则；下一段提供需要的独立输入。

**平坦情形的准确历史处理。** R001 原 BO 陈述是：非零实 Helmholtz 解，定义域在壁点附近为一条 $C^\infty$ 图的一侧，解光滑到图且在图上为零，则该点有有限非零导数。它的证明使用移心的加权调和频率和三维辅助 lift $e^{kt}w(x,y)$，或已审的二维保角半图／有界势 Carleman 版本；没有假设壁解析，没有物理跨壁继续。

若 (7.2) 在并域非零，则它在每个连通半域都非零：若其中一半恒零，真实开重叠和另一半内的 UCP 会使另一半也恒零。故 BO 可直接应用于 $H_h$ 的顶点，那里是一条完整光滑边界的普通壁点，**不是** $H_h\cup H_v$ 的再入角。非零平坦 $w$ 与 BO 矛盾。也可先得到某个壁邻域内零，再以内域 UCP 传播。

因此本地 flat-null 不是必须新造的准解析性猜想；指定的高可信 R001 已有准确适用定理。未来工人须把这一个历史证明明确采用到完整单元中或按实际依赖合法导入。本 helper 没有将其未经 gate 写成 native 前驱。若只引用原 fixed-ε 四阶稿而不采用 BO，能够声称的确实仅是“相减后无更高有限阶”，平坦情形不能省略。

组合整个论证时，先由 BO 保证任一非零 $v$ 本身有有限首阶；双奇 jets 将它限制为 $2m\ge2$。首阶至少四由 §6 排除，首阶二则作 (7.2)，再分别处理零差、有限阶差与平坦差。零场本身对应倍数零。这也覆盖了起初就全阶平坦的候选，不留下一个未分类的解。

旧审查的平坦诊断场不与 BO 冲突：它们没有在本题完整光滑移动壁上满足零 Dirichlet 条件。R013 的共同芽定理也不是“相同 jets⇒相同场”的替代品。

## 8. 一个建议的完整下一工人命题

以下只有一个候选，不表示本轮派发或申请门禁。符号沿用 §2。

> **命题（当前精确族的完整双壁实解一维性；待证候选）。**
> 固定 $k>0$。对 (2.1) 定义的精确场族，存在 $R_0>0$、$\epsilon_*>0$，使得对每个固定实数 $0<|\epsilon|<\epsilon_*$、每个 $0<R<R_0$，取其两完整光滑零壁和 (2.2) 的流体半域。设实场 $v_h,v_v$ 在各自半域解 $(\Delta+k^2)v_j=0$，在每个较小截断上光滑到整个物理壁和顶点，分别在整条自己的壁上为零，并在整个实际开重叠相等。则存在一个实常数 $\alpha$，使 $v_h=\alpha u_\epsilon$、$v_v=\alpha u_\epsilon$ 在各自半域成立。

该候选不再额外假设第二场的有限阶或解析性。其工人证明应为一个完整单元：内部采用已付的整 collar／完整逆／产品域和固定 ε 商机制；给 §§3–6 的任意阶系数与 $N=n+2$ 误差；最后明确采用 R001 BO，按 §7 处理二阶相减及平坦差。人工圆无边界条件；局部相等后只在原连通半域内用 UCP。原四阶单元无论此推广是否最终通过，都保留原价值和证据范围。

这项候选由一般系数及精确历史接口支持，不是“再算几个阶”的任务，也不是先假设平坦零解不存在。唯一二阶共振为已知第一相位的倍数，不给出一个实际第二独立相位。

## 9. 分开的未付接口与原题范围

| 接口 | 本次结论／仍需承担的工作 |
|---|---|
| 任意更高有限阶 | 已给 ADVICE 级通用机制和完整误差依赖，$m\ge2$ 无共振；需由工人形成整体证明并经正确性门禁。不能把本文公式自动登记成 native483 的新增部分。 |
| flat-null | 仅靠有限 jets 或缺失象限的解析继续未付；R001 的准确一侧 Dirichlet 定理可支付。其数学适用性在 §7 已逐项核对，剩余是将这个历史承重输入明确纳入未来完整证明／合法依赖，不应再当未知的通用准解析性问题。 |
| 一般局部族 | **仍是数学缺口。** 任意实际局部实相位没有理由等于指定 sine-product 加这个指定指数的完整 Vekua 扰动。不同切角、非平坦壁 jets、不同指数支和一般全源局部输入的反射缺陷未由本文计算覆盖。局部场的每个有限阶可处理不等于所有局部几何可处理。 |
| 全局散射 | **仍是数学缺口。** 未从同一预固定 $k,d$、单位 plane、全复远场和合法连通材料推出本候选全部局部前件。一般严格嵌套对甚至没有此两壁交点；非嵌套对的隐藏共同流体仍不能由 Rellich 自动识别。也未构造满足原全局辐射和原实际源的障碍对。 |
| 历史正面机制 | R001 有限阶、R010 五阶条件、R013 共同芽／有限纤维及 C093–C095 的完整正面构造输入保持各自范围。当前特殊族在顶点非解析，其无第二相位不否定一般解析输入逆，更不否定历史已审物理机制。 |

第一未支付的一般目标箭头仍是：**原实际散射对的全局条件，如何强迫其局部两相／零壁进入可被排除的类别，或给出覆盖其他类别的另一条一般机制。** 本次移除了当前族的“仅四阶”限制，并找到了本地平坦差的已付历史入口；没有移除这个一般性缺口。

本轮仅写本 ADVICE 报告。未修改作者稿、main 控制记录、fact graph 或共享 GM；无 worker 私有记忆或其他项目读取，无数学脚本／计算、actor 派发、fact_submit、gate 操作、Goal／模型／账号变更或对外消息／发布。完整建议交付后自然结束。
