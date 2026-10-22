# U1：去奇异三次流的拟正则分支与原 Helmholtz 延拓

2026-10-22，Asia/Hong_Kong。执行任务：`tasks/helper_cubic_stream_quasiregular_corner_20261022.md`；同一已自然释放的 sub2/U1 份额。

**全文 ADVICE / UNVERIFIED。没有新 fact、提交或 gate。**

结论：提议的坐标确实给出一致椭圆的实线性 Beltrami 方程，且可直接构造一个同时展平两条完整壁的、相容的 \(C^{2,1}\) 平方根坐标。不过，即使原双相场及两壁完全解析，这个 Stoilow 坐标一般也不能达到 \(C^3\)。正频率还强制商坐标的系数含有非零 \(|\zeta|\) 项；它逐分支 Lipschitz，却不可能 \(C^1\) 地下降到分支值。完整变换后的 Helmholtz 零阶系数另外含 \(1/|\zeta|\)。这些正则性本身**没有超出**所核查的二维内部正则性／强唯一延拓理论；未付的是同一物理逆分支、同一系数和同一度量的相容延拓，而不是再证明一个粗系数内部 UCP。

本轮没有得到原常系数 Helmholtz 的角点延拓消费者。**可直接派发的新 worker 探针：0。** 下文给出比“坐标恒等式”更完整的分支、正则性及度量账本，供 main 判断后续是否出现真正更小的接口。

## 1. 精确前件与输入边界

固定 \(k>0\)。沿用 max2 报告 `worker_report/max2/20261021T223020Z.md` 的 QCE 前件：两条完整、横截的嵌入 \(C^\infty\) 弧 \(\Gamma_1,\Gamma_2\) 经过 0；所选流体半域 \(H_1,H_2\) 的并 \(\Omega\) 在 0 有三个扇区，缺第四区。两个复 Helmholtz 场分别在整个闭半域至壁光滑，在各自**整条**壁为零，并在实际开重叠 \(H_1\cap H_2\) 相等。作一次常数相位旋转后，实分量 \(u,v\) 的阶数是 \((2,4)\)，且相互独立；所有非零实线性投影均有限阶。

这里使用报告的 AUTHOR 除法结果，不将其升为 native fact：

\[
f=v/u,\quad T=u^3w,\quad w(0)=w_*>0,
\]
\[
\nabla f=-J(u\nabla w+3w\nabla u),\qquad
u(\Delta w-3k^2w)+4\nabla u\cdot\nabla w=0.                 \tag{1.1}
\]

\(f,w\) 都在两个**完整闭半域**光滑，在实际重叠相容。\(J(a,b)=(-b,a)\) 的方向固定，选择相应流方向使 \(w_*>0\)。这不是逐扇区的弱正解，也不是只在去掉零壁后定义的商。报告已经用完整壁除法支付附近 \(Z(u)=\Gamma_1\cup\Gamma_2\)；本轮不重新派任务证明它。

完整读了 `moutard_regular_branch_matching_audit.md`（331 行）。其中逐正规壁的共形/Bessel 接口、普通物理商允许奇法向 jets、以及双壁匹配右逆未付的边界全部保留。本轮不采用物理 Fermi 全阶偶性，也不把 Moutard 求积常数当成整壁匹配机制。

历史 R001 的完整比较单元／隐藏流体、R010 的实际角点 jets、R013 的实际共同芽与有限纤维，按 `planar_positive_history_coverage.md`、`history_r017_interfaces.md` 的已有范围保留；没有重证这些基线。这里的实际开重叠不能替换成任意隐藏流体分支。C093–C095、native `1a8e9272aeee0a0b` 的一般输入正项不受本审计影响；本轮不调用它们证明原源结论，也不越过 native64f1 的改动输入范围限制。

本任务假设第二相位已经存在。与 max2 对指定正频率平坦族的首次真实变分存在计算、sub7 的原源跳跃／周期消费者均不同。

## 2. 规范化后的一致椭圆部分，及没有消失的耦合方程

定义

\[
h=(w/w_*)^{1/3},\quad a=\log h,\quad
G=uh,\quad F=f/(3w_*),\quad \Phi=F+iG.                    \tag{2.1}
\]

因此任务所写的未规范化 \(g\) 等于 \(w_*^{1/3}G\)，且 \(h(0)=1\)。代入 (1.1) 给出精确关系

\[
\boxed{\nabla F=-h^2J\nabla G},\qquad
F_x=h^2G_y,\quad F_y=-h^2G_x.                             \tag{2.2}
\]
\[
\operatorname{div}(h^2\nabla G)=0,\qquad
\operatorname{div}(h^{-2}\nabla F)=0.                     \tag{2.3}
\]

在物理复坐标 \(z=x+iy\) 中，

\[
\boxed{\Phi_{\bar z}=\nu\overline{\Phi_z},\qquad
\nu=\frac{h^2-1}{h^2+1}=\tanh a.}                        \tag{2.4}
\]

这是 reduced / 实线性 Beltrami 方程。\(h\) 正且在两个闭半域普通光滑，故缩小后 \(|\nu|\le q<1\)；\(q\) 是畸变参数，不是波数 \(k\)。

**(2.4) 没有包含全部正频率条件。** 保留 \(u=Ge^{-a}\) 的 Helmholtz 方程，再用 (2.3)，得到

\[
\boxed{G(\Delta a-|\nabla a|^2-k^2)
       +4\nabla G\cdot\nabla a=0.}                       \tag{2.5}
\]

等价的 \(h\) 写法是

\[
G(h\Delta h-2|\nabla h|^2-k^2h^2)
       +4h\nabla G\cdot\nabla h=0.                       \tag{2.6}
\]

于是完整原变量重建为

\[
u=Ge^{-a},\qquad v=3w_*FGe^{-a}.                          \tag{2.7}
\]

(2.2)、(2.5) 共同保证两式满足原 Helmholtz：对第二式使用 \(\nabla F\perp\nabla G\)、\(\Delta F=2\nabla a\cdot\nabla F\)，其额外乘积项恰相消。

一致椭圆性属于 (2.4)。完整系统 (2.5) 中 \(a\) 的二阶系数仍是 \(G\)，在两壁为零。只给 (2.4) 一个缺区系数延拓，会漏掉 (2.5)。这正是新图没有自动将整个问题变成普通一致椭圆系统的原因。

## 3. 强制二阶 jet：目标系数 Lipschitz，却没有 \(C^1\) 下降

取欧氏正交切轴并作相应坐标选择，使

\[
u_2=cxy,\quad c>0,\qquad \lambda=c/2.
\]

以下只是共同物理 jets 的有限手推；没有数值或符号计算调用。由 (1.1) 的一次齐次项，\(\nabla w(0)=0\)。若 \(w_2=Ax^2+Bxy+Cy^2\)，其二次项是

\[
cxy\,[10(A+C)-3k^2w_*]+4cB(x^2+y^2)=0.
\]

故 \(B=0\)、\(A+C=3k^2w_*/10\)，从而

\[
h=1+\alpha|z|^2+\beta\Re z^2+O(|z|^3),\qquad
\alpha=\frac{k^2}{20},                                  \tag{3.1}
\]
\[
\nabla h(0)=0,\qquad \Delta h(0)=\frac{k^2}{5},\qquad
\Delta\nu(0)=\frac{k^2}{5}.                              \tag{3.2}
\]

\(\beta\) 是尚未固定的实际二阶各向异性，不能置零。另一方面，(2.2) 给

\[
F_2=\frac c2(x^2-y^2),\quad G_2=cxy,\quad
\Phi(z)=\lambda z^2+O(|z|^3),                            \tag{3.3}
\]
\[
\det D\Phi=h^2|\nabla G|^2\asymp |z|^2.
\]

若存在一个目标邻域的 \(C^1\) 函数 \(H_0\)，使 \(h=H_0\circ\Phi\) 在实际域成立，则 \(h\) 的二阶项必是 \(F_2,G_2\) 的线性组合，因而是调和二次式。这与 (3.2) 矛盾。比较是在实际开锥上完成，足以识别二次多项式，不需要缺区中已有 PDE。

同样的论证适用于 \(\nu\)，及稍后的矩阵 \(\operatorname{diag}(h^2,h^{-2})\)。**即使另行证明了单值下降，正 \(k\) 仍不允许这些系数在分支值 \(C^1\)。** 不可把物理 \(C^\infty\) 与目标 \(C^1\) 混同。

但不能因此宣布粗系数理论不可用。对任一实际逆分支 \(X_j\)，令 \(\zeta=\xi+i\eta=\Phi(x)\)、\(\rho=|\zeta|\)。由于

\[
|DX_j|=O(\rho^{-1/2}),\quad |\nabla h|=O(|x|),
\]

得到逐分支 \(D(h\circ X_j)=O(1)\)，并且

\[
h\circ X_j
=1+\frac{k^2}{20\lambda}\rho+
     \frac\beta\lambda\xi+O(\rho^{3/2}).                 \tag{3.4}
\]

余项的一阶导数是 \(O(\rho^{1/2})\)。在固定、拟凸的逆分支扇区上，系数到 0 是 Lipschitz；\(a\circ X_j\)、\(\nu\circ X_j\) 具有相同的首项。式 (3.4) 是**逐张分支**的结论，不断言两张同值逆分支的系数相同。

## 4. 一个实际相容的平方根图，以及其精确正则性限制

### 4.1 不用假设分支对称性即可定义源侧平方根

在实际三扇区域 \(z\ne0\) 上，\(\Phi/(\lambda z^2)=1+O(|z|)\)。取 1 附近唯一的平方根，定义

\[
\chi(z)=z\sqrt{\Phi(z)/(\lambda z^2)},\quad \chi(0)=0.
\qquad \Phi=\lambda\chi^2.                              \tag{4.1}
\]

这是在**源域**选择接近恒等的单个图，不是在目标穿孔圆盘选择单值平方根。它使用相同的 \(F,G\)，所以两个完整闭半域及实际重叠上的值和单侧 jets 自动相容。

由 \(\nu=O(|z|^2)\) 及 (2.4)，\(\Phi\) 的三次齐次项必须全纯。写成

\[
\Phi=\lambda z^2+d_3z^3+d_4z^4
 +\frac{2\lambda\alpha}{3}z\bar z^3
 +\frac{\lambda\beta}{2}z^2\bar z^2
 +\frac{\lambda\beta}{4}\bar z^4+O(|z|^5).               \tag{4.2}
\]

这里 (4.2) 的非全纯四次项来自

\[
\partial_{\bar z}\Phi_4
=2\lambda\bar z\,[\alpha z\bar z+
                         \tfrac\beta2(z^2+\bar z^2)].
\]

将 (4.2) 代入 (4.1)：

\[
\begin{split}
\chi={}&z+\frac{d_3}{2\lambda}z^2
 +\left(\frac{d_4}{2\lambda}-\frac{d_3^2}{8\lambda^2}\right)z^3\\
 &+\frac\alpha3\bar z^3+\frac\beta4 z\bar z^2
 +\boxed{\frac\beta8\frac{\bar z^4}{z}}+O(|z|^4).
\end{split}                                             \tag{4.3}
\]

Taylor 余项在各闭半域有相应有限阶导数控制。因此 \(D\chi=I+O(|z|)\)，\(D^2\chi\) 在顶点有同一极限，三阶导数在穿孔半域有界；\(\chi\) 是相容的 \(C^{2,1}\) 图。三扇区小域具有统一的局部路径长度控制，将 \(D\chi-I\) 沿路径积分，缩小后给出双 Lipschitz 及单射性。不需要先给缺区一个 PDE 延拓。

在该图中，**两条完整壁**都满足

\[
G=\lambda\Im(\chi^2)=0,
\]

即对应两条完整坐标轴；\(H_1,H_2\) 对应两个坐标半域。图仍只覆盖三个象限，缺失象限没有被填入。物理壁被一个有限正则性的图展平，不表示它们在物理坐标中解析。

### 4.2 为什么“光滑 Stoilow 图”一般已经过强

当 \(\beta\ne0\)，(4.3) 中 \(\bar z^4/z=r^3e^{-5i\theta}\) 不是三次实多项式；它是 \(C^{2,1}\)，却不是 \(C^3\)。这个角向项不能被另外的三次多项式抵消，即使仅在实际开扇区比较也如此。

这也说明普通复线性 Beltrami 系数

\[
\mu=\nu\frac{\overline{\Phi_z}}{\Phi_z},\qquad
\Phi_{\bar z}=\mu\Phi_z,\qquad \chi_{\bar z}=\mu\chi_z,  \tag{4.4}
\]

与物理光滑的实线性系数 \(\nu\) 不同：

\[
\mu=\alpha\bar z^2+\frac\beta2
 \left(z\bar z+\frac{\bar z^3}{z}\right)+O(|z|^3).        \tag{4.5}
\]

它在顶点有 \(C^{1,1}\) 控制，但一般不是 \(C^2\)。不能直接将“光滑系数产生光滑拟共形解”用于 (4.4)。

这不是只靠自由 jet 的诊断。对任意 \(a>b>0\)、\(a^2+b^2=k^2\)，取完整邻域解析解

\[
u=\sin(ax)\sin(by),\qquad
v=\sin(bx)\sin(ay)-\sin(ax)\sin(by).                      \tag{4.6}
\]

两完整零壁都是坐标轴，取上／右流体半域，所有 QCE 前件成立，阶数为 \((2,4)\)。令 \(D=(a^2-b^2)/6\)，则 \(f_2=D(x^2-y^2)\)、\(c=ab\)、\(w_*=(a^2-b^2)/(9ab)>0\)。沿 \(y=0\)，

\[
f(x,0)=\frac{a\sin(bx)}{b\sin(ax)}-1
       =Dx^2+D\frac{7a^2-3b^2}{60}x^4+O(x^6).
\]

用壁上的 \(f_x=3wu_y\)，以及另一壁的对应式，得到

\[
\frac{w}{w_*}
 =1+\frac{4a^2-b^2}{10}x^2
    +\frac{4b^2-a^2}{10}y^2+O(|z|^3),
\]
\[
\alpha=k^2/20,\qquad \beta=(a^2-b^2)/12\ne0.             \tag{4.7}
\]

所以 (4.3) 的非 \(C^3\) 项确实存在于完全解析的正频率双相例子。这没有否定其已存在的解析 Helmholtz 延拓。

若希望换成另一 \(C^3\) Stoilow 图，且其全纯因子在顶点有二重零，则该全纯因子可写成一个全纯局部坐标的平方；这会使 (4.1) 也成为 \(C^3\)，与 (4.3)、(4.7) 矛盾。因而普通完整邻域的二重零 Stoilow 正规形一般只能要求有限正则性。这里没有排除不同的非 Stoilow 坐标或带特殊奇性的解析方法。

### 4.3 两张逆分支与实际重叠不是一回事

用 (4.1) 识别源象限最清楚。若缺第三象限，则第一象限的平方落到目标上半平面，第二、第四象限各落到目标下半平面。靠近 0，目标一侧有一个已知物理逆分支，另一侧有两个。完整壁的四条半弧映到同一条目标实轴的两条半轴。

实际重叠只是在同一个物理第一象限上 \(U_1=U_2\)。它**没有**比较第二象限与第四象限中满足 \(\Phi(x)=\Phi(x')\) 的不同物理点。

因此不能先定义一个目标圆盘上的 \(h(\Phi^{-1}(\zeta))\)，再省掉分支下标。在允许的路径上绕目标值一周可交换平方根的符号；没有已付的零 monodromy 或 deck 不变性。源顶点原本是边界点，故也不能直接引用“内部局部指标为二”的结论，假装已经有一个完整源圆盘。所谓二次分支在此由 (4.1) 及其三个实际象限精确表达。

## 5. 每张逆分支上的完整正频率系统

在任何实际正规逆图上记

\[
X_j(\xi,\eta)=(x,y),\quad Z_j=x+iy,\quad
A_j=a\circ X_j,\quad L_j=(|\nabla G|^2\circ X_j)^{-1}>0.
\]

以下公式逐图成立；相同物理逆图的实际交叠才允许直接拼接。暂省下标 \(j\)。由 (2.2)，

\[
X_\xi=-\frac{J\nabla G}{h^2|\nabla G|^2},\qquad
X_\eta=\frac{\nabla G}{|\nabla G|^2},
\]
\[
\boxed{Z_\eta=i e^{2A}Z_\xi},\qquad
\boxed{Z_{\bar\zeta}=-\tanh A\,Z_\zeta}.                 \tag{5.1}
\]

其诱导的**物理欧氏度量和面积密度**是

\[
ds_x^2=L(e^{-4A}d\xi^2+d\eta^2),\qquad
m=\det DX=e^{-2A}L.                                     \tag{5.2}
\]

推前原拉普拉斯算子，而不是用目标拉普拉斯代替它，得

\[
\mathsf B=\frac{D\Phi D\Phi^T}{\det D\Phi}
          =\operatorname{diag}(e^{2A},e^{-2A}),
\]
\[
\boxed{\operatorname{div}_{\zeta}(\mathsf B\nabla U)
                   +k^2mU=0},\qquad
U=\eta e^{-A},\quad V=3w_*\xi\eta e^{-A}.                \tag{5.3}
\]

\(V\) 满足同一个式 (5.3)。减去 \(\xi\) 倍 \(U\) 方程的余项为

\[
2\mathsf B_{11}U_\xi+(\partial_\xi\mathsf B_{11})U=0,
\]

所以第二方程在这个坐标表达里已经被编码，不能再当作一个独立的免费边界条件。

(2.5) 的精确目标形式是

\[
\boxed{
\eta\{e^{4A}(A_{\xi\xi}+A_\xi^2)
       +A_{\eta\eta}-3A_\eta^2-k^2L\}
       +4A_\eta=0.}                                     \tag{5.4}
\]

在每条正规壁的对应逆图上，\(A_\eta=0\) 于 \(\eta=0\)。这给零法向一阶迹，不给关于 \(\eta\) 的全阶偶性，也不识别另一张同值分支。

正 \(k\) 的一个实际作用是，离开 \(\eta=0\) 后由 (5.4) 定出

\[
k^2L=Q(A):=e^{4A}(A_{\xi\xi}+A_\xi^2)
 +A_{\eta\eta}-3A_\eta^2+4A_\eta/\eta.                   \tag{5.5}
\]

在正规壁同一光滑逆图中，\(A_\eta/\eta\) 按其光滑商解释。顶点不能据此宣布正规。

还有不可丢掉的欧氏兼容性：度量 (5.2) 的高斯曲率为零。设 \(\ell=\log L\)，其精确式为

\[
\boxed{\partial_\xi(e^{2A}\ell_\xi)
 +\partial_\eta[e^{-2A}(\ell_\eta-4A_\eta)]=0.}           \tag{5.6}
\]

这是由实际逆图自动满足的恒等式。将 \(L=Q(A)/k^2>0\) 代入会得到四阶非线性方程，但其分支值有奇性，且只剩 \(A_\eta=0\) 这一壁迹并不自动补出四阶问题所需的相容延拓。本文没有把这个等价消元算作更小的 worker 问题。直接保留 (5.1)、(5.4) 的同一逆图条件更不容易丢信息。

由 (3.3)，各分支满足

\[
L=\frac1{4\lambda\rho}(1+O(\rho^{1/2})),\qquad
m=\frac1{4\lambda\rho}(1+O(\rho^{1/2})).                 \tag{5.7}
\]

所以 \(\mathsf B\) 逐分支一致椭圆、Lipschitz，零阶项 \(k^2m\) 属于局部 \(L^p(d\xi d\eta)\)，\(1\le p<2\)，一般不有界。\(\eta m\) 虽有界，也不能把方程中的 \(m\) 擅自删掉。

注意 \(Z\sim\sqrt{\zeta/\lambda}\) 是分支函数：即使某张系数可以延拓到整个目标圆盘，也没有一个已经单值定义在该圆盘的逆函数 \(Z\)。将它当作整圆盘 \(W^{1,2}\) 解并在 0 使用内部 Schauder，会误删其分支。

## 6. 原始理论实际给到哪里

本轮按 prior-work 做了定向检索。下列是所读原文的范围检查；没有以文献名字代替角点估计。

**Stoilow 与局部可逆性。** Alessandrini–Nesi，[1810.03003v1](https://arxiv.org/abs/1810.03003v1)，§2 (2.1)–(2.7) 给出平面散度方程的流函数／实线性 Beltrami 表示及 Stoilow 分解。其 Theorem 1.1 要求映射已有局部同胚性，系数为 Hölder，结论才是 Jacobian 非零；Lemma 2.4 用逆映射的内部 Schauder 得到该结论。本题可在正规逆图使用这种思想，不能对二重分支的 \(\Phi\) 声称同胚，也不能把边界点变成内部点。标准 Stoilow 表示只使全纯因子定义在现有变形域上。

**粗系数并不妨碍内部一阶正则性。** Astala–Clop–Faraco–Jääskeläinen–Koski，[1511.08370v3](https://arxiv.org/abs/1511.08370v3)，Theorems 1.1–1.3 对 Hölder 空间系数、严格小于一的梯度 Lipschitz 常数给内部 Schauder；梯度依赖为 \(C^1\) 时有 \(C^{1,\gamma}\)（\(\gamma\) 为所选空间 Hölder 指数），已有同胚解的 Jacobian 为正。冻结系数、圆盘上的比较解和 Campanato 迭代都使用完整内部圆盘；逆映射部分也先要求同胚。因此 (3.4) 的 Lipschitz 系数满足其粗正则性门槛，但理论不产生缺失逆分支，不给 \(C^\infty\)，也没有消去 (5.4)。

**\(1/\rho\) 仍在二维强 UCP 可容许范围。** Alessandrini，[1004.4527v1](https://arxiv.org/abs/1004.4527v1)，Theorem 1.1 允许实的有界一致椭圆主矩阵，以及 \(B,C\in L^q\)、\(d\in L^{q/2}\)、\(q>2\) 的下阶项，针对连通开域中的 \(W^{1,2}\) 弱解。其两正乘子归约及 §3 的广义解析表示证明内部无限阶零必恒零。若将 (5.3) 的**同一组**系数和弱解实际放到一个完整目标邻域，取 \(1<p<2,q=2p\)，则 \(d=-k^2m\in L^p\) 符合门槛。这里没有一个新的 UCP 难点；欠的是这个前件。

特别地，两张不同物理逆分支的差满足的方程一般有

\[
\operatorname{div}[(\mathsf B_1-\mathsf B_2)\nabla U_2]
 +k^2(m_1-m_2)U_2
\]

这样的源项。未证明它们消失时，不能对差使用同一齐次算子的 UCP。任意延拓 \(\nu\) 或 \(\mathsf B\) 也没有保证它的解符合 (5.1)、(5.2)、(5.4) 的同一个物理 \(Z\)。

**解析反射没有覆盖本接口。** 复用已缓存的 Savina，[1009.1262v1](https://arxiv.org/abs/1009.1262v1)。该文的构造借助解析系数、正规解析反射曲线的 Schwarz 函数和复化基本解；Theorem 3.1 的引入段甚至写的是 algebraic curve，本文不扩大其字面前件。其 Green 轮廓变形是有条件的非局部反射公式，不是对任意光滑物理壁的延拓定理。这里目标壁虽直，目标算子的 \(|\zeta|\) 和 \(1/|\zeta|\) 系数并不解析，源壁在角点的解析性也未付。该文不能直接消费这组条件。

一般把墙面展平后作奇／偶反射，可同时反射系数而得到某个散度方程的解。这样延拓的是**所反射的算子**。从它回到原物理 Helmholtz，必须核对完整变换

\[
\operatorname{div}_y\!\left(
 \frac{D\Psi D\Psi^T}{|\det D\Psi|}\nabla_y\widetilde u\right)
 +\frac{k^2}{|\det D\Psi|}\widetilde u=0.                 \tag{6.1}
\]

式 (6.1) 的系数均在 \(x=\Psi^{-1}(y)\) 取值。一般光滑或拟共形图不会使 (6.1) 变回 \(\Delta_y+k^2\)。即使图共形，非恒定尺度也改变正频率势。这个算子差别不能用“唯一延拓”四字越过。

## 7. 三个既有诊断及新增正则性诊断都必须保留

**已有正 \(k\) 解析双相例。** max2 的

\[
u=\cos(kx)-\cos(ky),\qquad
v=\sin(\lambda_1x)\sin(\lambda_2y)
 -\sin(\lambda_2x)\sin(\lambda_1y),
\quad \lambda_1^2+\lambda_2^2=k^2,\ \lambda_1\ne\lambda_2
\]

有完整直壁 \(y=\pm x\)，已在全邻域解析。这一例照样产生正 \(w\)、(2.4) 和 (3.2) 的强制径向项。故目标系数不 \(C^1\) 不是物理不能延拓的证据；它只否定该正则性捷径。新增 (4.6) 则进一步显示，甚至在解析数据中，Stoilow 源图也一般只有有限正则性。

**\(k=0\) 的双相平坦例。** 沿用报告的完整三扇区域全纯函数 \(P(z)=z^2+H(z)\)，其中 \(H\) 非零且在顶点全阶平坦。取 \(u=\Im P,v=\Im P^2=2u\Re P\)。此时可以取

\[
w_*=w=2/3,\quad h=1,\quad F=\Re P,\quad G=\Im P,
\quad \Phi=P,
\]

故 \(\nu=0\)，(4.1) 是一个在实际域全纯、至两个闭半域 \(C^\infty\) 的相容图。两壁被同时展平，因子 \(\lambda\chi^2\) 也可在新坐标中继续；原 \(u\) 仍没有物理解析延拓。这里失败的 QCE 前件仅是 \(k>0\)。它严格表明，拟正则性、两完整壁与源侧相容图本身不支付缺区延拓。正频率若有决定作用，必须通过 (2.5)／(5.4) 的度量耦合进入。

**正 \(k\) 的单相平坦例。** max2 的完整级数扰动 \(u=\sin(kx/\sqrt2)\sin(ky/\sqrt2)+\Re W\) 具有两完整实际零壁和真实重叠，但没有已构造的独立第二相位。因此也没有已经给定的相容正 \(w\)。本轮不能在该例上擅自写出 (2.1) 并把它当作新坐标的反例；那正是兄弟任务未付的存在问题。

## 8. 第一未付箭头及 0 ready probes

本轮实际得到的 ADVICE 层内容是：完整规范化 Beltrami 系统；正频率强制的目标 Lipschitz／非 \(C^1\) 项；一个同时处理两完整壁及实际重叠的 \(C^{2,1}\) 平方根图；其在解析正频率例子上也不能一般升为 \(C^3\) 的精确诊断；以及保留全部质量项、物理逆图和零曲率条件的目标方程。

这里不把有限正则性的平方根图本身算作旧普通 stream 图不可能获得的新延拓能力：对二次首项且 Beltrami 系数为 \(O(|z|^2)\) 的图，同一平方根论证也适用；旧 host 取 \(\psi=\cos(kx)\)、\(\nabla\psi(0)=0\) 时已有这个阶数。新坐标的特征是把实际第二相位直接编码为 \(v=3w_*FGe^{-a}\)，从而暴露 (5.4) 的精确正频率／逆度量耦合。它尚未把这个耦合变成已闭合的角点消费者。

第一未付箭头是：从实际三个象限上这**同一组** \((A_j,Z_j,L_j)\)，在保持原壁、已知逆分支及真实交叠识别的前提下，构造／强制第四物理象限的兼容延拓，并在其中同时满足 (5.1)、(5.4) 和物理度量条件。它也可在源侧写成 (2.2)、(2.5) 对同一 \(u,v\) 的延拓。这个箭头没有被内部 Schauder、Stoilow、SUCP、任意系数延拓或目标图像覆盖一个圆盘所支付。

已查来源真正容许本题产生的低正则性，因此再派“证明 Lipschitz Beltrami 正则性”或“证明 \(1/\rho\) 势下 UCP”不会缩小接口。反过来，直接派“解决 (5.1)、(5.4) 的完整三扇区延拓”只是重新命名 QCE。本文没有发现可准确陈述且严格更小的新增消费者，故建议 **0** 个新 worker 问题，不追加 actor 或 gate。

这不证明 QCE 为假，也不宣布所有分支奇性／拟正则方法不可能。若未来有同时保持逆度量并处理缺失一张半平面分支的实际定理，(3.4)、(4.3)、(5.4)、(5.7) 给出可直接检查的测试条件。

即使 QCE 将来成立，它也只支付这个 \((2,4)\) 局部接口；未处理全部高阶角点、隐藏流体识别、全局原源周期或固定单位平面波的最终唯一性。

## 9. 版本、阅读与文件账本

| 来源 | 绑定版本与本轮实际读到的范围 |
|---|---|
| Alessandrini–Nesi, *Locally invertible σ-harmonic mappings* | 1810.03003v1，2018-10-06，arXiv 当前仅 v1；§§1–2（包括两个 Lemma 和主定理证明），§3 陈述及短证明。Stoilow 原始 Bers–Nirenberg／Bojarski 来源由该文明确引用，本轮未冒称另读其原书。 |
| Astala–Clop–Faraco–Jääskeläinen–Koski, *Nonlinear Beltrami operators, Schauder estimates and bounds for the Jacobian* | 1511.08370v3，2016-12-21；§1、§2.1 开头、§2.3 全部及 Theorem 1.2 证明，Lemma 3.1 全证明、Theorem 1.1 的局部 Jacobian 证明。Theorem 1.3 读了陈述与归约开头，未声称读完 §2.4；未重审末尾全局定量紧性。 |
| Alessandrini, *Strong unique continuation for general elliptic equations in 2D* | 1004.4527v1，2010-04-26，当前仅 v1；§1 全部、两乘子定义与 Proposition 2.7 及证明、§3 全部。没有把其定理当成边界存在定理。 |
| Savina, *On non-local reflection for elliptic equations of the second order in R² (the Dirichlet condition)* | 1009.1262v1，2010-09-07，复用既有 PDF/TXT，首部版本标签已核对；§1、§3 陈述、§4.1 证明架构、§4.5 前部轮廓公式、§5.1。未重审整套复化基本解收敛证明，也不依赖其 Theorem 5.1 的过宽字面解读。 |

上述新读的三份 PDF 各下载一次、各提取一次，已保存于 `literature/papers/`。SHA256：

```text
1810.03003v1.pdf b74841f47576bc3ffd9793bd303974b1e29eba8341aa422e3e2ba805ebd971a3
1004.4527v1.pdf 4538dfb159f05e3967e10d8b71e139462b3b0d6aa47b5857283c12a798958127
1511.08370v3.pdf 1c8db55e6134a423e842ff18c5095052a5e172c4ca8bae09d8a79a32d871d526
```

检索先作 `gm_search`，实际返回工具错误；未据此声称共享记忆没有相关结果。随后一次 Matlas 机制查询返回了不相关结果，改用公开检索，涵盖 conductivity / reduced Beltrami / Stoilow / branch regularity / Schwarz reflection / planar strong unique continuation with singular potential。公开查询没有上传项目稿件。核查了三份新文的当前 arXiv 版本；定向 erratum/corrigendum 检索未找到这些精确论文的单列更正。搜索中出现的 *Invertible harmonic mappings, beyond Kneser* 更正属于另一论文，未混入本次定理。

项目输入读到：固定 PROBLEM／OPERATOR 当前覆盖与 GUIDANCE；本任务；max2 `223020Z` 报告内嵌的完整 QCE 前件、三次除法、普通 host 缺陷、正频率解析例与两个平坦诊断；新 Moutard 审计完整 331 行；两份历史接口笔记中 R001／R010／R013 的相应范围。没有读 worker 私有记忆、改作者文件或重审整库。

本轮仅新增本文和上述公开文献缓存。没有改 PROBLEM、GUIDANCE、ROUTES、TASK、SURVEY 或共享 stores；没有数学计算、额外 actor、fact_submit、gate、账号／模型／Goal 变更、外部消息或发布。到此完成有界探查并自然交接。
