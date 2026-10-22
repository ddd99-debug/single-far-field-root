# 原单位复平面波种子的一阶化：原始文献与完整源接口审计

2026-10-21；sub2 本轮有界文献／架构意见。不是事实提交或新的证明路线。

**结论。** 非消失的复种子并非不能使用：双复数 Vekua 理论明确容许它，而且对本题的 \(p=e^{ikd\cdot x}\)，伴随标量方程仍是原来的常系数 Helmholtz 方程。一阶系统的主符号也仍然椭圆。**本轮没有找到由此得到的新全局源估计、原场指数限制或最终排除机制。** 障碍不只是一句“缺正性”：普通复数的实生成对不适用；双复数伴随场有真实的源周期且其零集不是原场零集；全局 Dirac／积分变换虽可保留方程与出射条件，却把零墙变成含完整 \(q\) 的非零或非局部边界条件。

下文从文献公式向原场的代入是可检查的适用性分析，仍为未验收建议。没有把它们作为新 predecessor，也没有重证 R001／R017。没有新增角色、计算、物理构造、分配、共享事实／记忆存储写入或对外发布。

**1．既有范围与本轮边界。** 先读固定 PROBLEM、当前 GUIDANCE、OPERATOR 的当前授权／语言段，以及 SURVEY 的 A/S/Q、P 与完整源失败段；检索既有 notes 中 Vekua／Bers／Dirac／pseudoanalytic／transmutation，未发现本种子的专题原文核查。已有相位审计中的 Alessandrini–Magnanini 一阶方法仍是实椭圆输入，不能算本轮新发现。

- [history_r017_interfaces.md](history_r017_interfaces.md) 的 L1–L7、完整源／隐藏流体接口，以及 [planar_positive_history_coverage.md](planar_positive_history_coverage.md) 的相关覆盖表作为高可信历史基线：完整比较单元、独立两实相、全核法向像及完整补偿均已付。
- [phase_current_architecture_audit.md](phase_current_architecture_audit.md) 全文保留：全局流函数不使相位无周期；完整零墙可承载指数质量；实相位商有内部奇异边界；剪切／辐射项完整相消。
- [C093_C095_MECHANISM_REUSE.md](C093_C095_MECHANISM_REUSE.md) 的三段机制与二维边界保留。局部解析输入逆、同一平面波的有限远源照射和全反馈闭合提示：仅有固定全局 \(p\) 不能成为局部双相零墙禁令。未把三维构造当二维事实。
- native45 的明确源入口与 general M 的 de9b90e91fe73c7c gate 按本次指令保留；本轮没有调用它们证明下文，也未重做原矩、zeroMixed、properness 或普通端点迹。未进入 sub1 的原子类分类或 sub3 的 sharp-action 问题。

**2．决定性原文、版本和读账本。** 新增保存五篇 PDF 及各自一次提取的文本，均在 literature/papers/。表内定理号按实际读取版本。不是只读摘要，也不声称递归核验所有参考文献。

| 键与精确来源 | 本次实际读到的定理／证明／条件 | 对本题的入口判断 |
|---|---|---|
| K05：V. V. Kravchenko，*On a relation of pseudoanalytic function theory to the two-dimensional stationary Schrödinger equation and Taylor series in formal powers for its solutions*，[math-ph/0501050v1](https://arxiv.org/abs/math-ph/0501050v1)，2005-01-19；J. Phys. A 38 (2005), 3947–3964，DOI 10.1088/0305-4470/38/18/006。 | §2 开头与 Def.1；Prop.12；Thm.13／Rem.14 的因式分解证明；§3.2、Props.17–20 及其证明；§5 复系数扩展。正文全局假设域单连通；§3 的种子和标量场为实值。其 Wirtinger 算子不含 \(1/2\)，本文统一改用含 \(1/2\) 的定义。 | 普通生成对要求 \(\operatorname{Im}(\bar F G)>0\)。实非消失种子给 \((f,i/f)\)；§5 的复扩展引入第二虚单位，不能沿用普通复数的实部解释。 |
| CK12：H. M. Campos、V. V. Kravchenko，*Fundamentals of bicomplex pseudoanalytic function theory: Cauchy integral formulas, negative formal powers and Schrödinger equations with complex coefficients*，[1205.4654v1](https://arxiv.org/abs/1205.4654v1)，2012-05-21。 | §2；Def.5、Rems.8–9、Thm.14 及证明；§3.3 中 Prop.27／Thm.28 的前提；§3.4 Thms.29、32／Rems.30–31；§4 的域假设、Prop.36 与证明、Thm.42／Rem.43／Thm.45 及判别证明；§6 的 (C1)–(C3)、Prop.52 及证明、§6.3 开头。 | 允许复非消失种子；生成对条件是 \(\operatorname{Vec}(C_jF\,G)\ne0\)。Thm.14 另需 \(W^{-1}C_jW\) 有界可测。Thm.32 的原函数重建要求单连通。Cauchy 公式保留完整边界场。 |
| CKM11：H. M. Campos、V. V. Kravchenko、L. M. Mendez，*Complete families of solutions for the Dirac equation: an application of bicomplex pseudoanalytic function theory and transmutation operators*，[1111.4198v1](https://arxiv.org/abs/1111.4198v1)，2011-11-17。 | §2 的二维约化；Thms.10–11；§4 的可分离种子、式 (28)、(33)–(38)、Props.13–15 的证明与有界性段；Thms.16–17 的 Taylor／Runge 证明。 | Volterra 算子用有限区间；域须包含每点的相应轴对称矩形。完备性来自有界变换及其逆，不是保零墙或出射散射排除。 |
| MHP11：A. Moiola、R. Hiptmair、I. Perugia，*Vekua theory for the Helmholtz operator*，ZAMP 62 (2011), 779–807，DOI 10.1007/s00033-011-0142-3；读 [作者 accepted version](https://centaur.reading.ac.uk/28022/2/Vekua-Zamp-Final.pdf)。 | Assumption 2.1、Defs.2.3–2.4、Thm.2.5；完整读其 (ii)–(iii) 的积分分部证明，(i) 仅定位，不称全证已读；Rems.2.6–2.8；Thm.3.1、Lemma 3.3 的零／一阶核估计证明。没有审全套高阶 Sobolev 证明。 | 公式在同一域的径向线段上积分。Thm.2.5 由 Rem.2.7 可用于无界开星形域；不能简写成只限有界。但完整障碍外域不满足该星形条件。 |
| HR21：J. Helsing、A. Rosén，*Dirac Integral Equations for Dielectric and Plasmonic Scattering*，IEOT 93 (2021), article 48；[正式版本](https://doi.org/10.1007/s00020-021-02657-1)，2021-08-10。 | 正式 PDF pp.12–15，§§3–5 的式 (41)–(49)、二维框架 (52)–(53)、辐射式 (58) 与迹空间 (60)；Thm.2.2 的完整假设和证明定位段仅用于范围筛查，未读全传输问题证明。 | 直接二维 Helmholtz–Dirac 嵌入、出射条件与 Cauchy 迹投影可核对；其传输问题可逆性不是本题逆障碍唯一性定理，不引入该物理模型。 |

三篇 arXiv 原文的 abs 提交历史本次均只列 v1；MHP11 明确为作者 accepted version，不冒称出版排版逐字核对。按标题加 erratum/corrigendum 作有界检查，未发现匹配勘误；不证明不存在。K05 早期 §5 的宽泛扩展叙述不能绕过 CK12 后来明确的相似性条件。

补查较新结果的**有限在线筛查**没有增加下载文献：Blair [2505.04593v1](https://arxiv.org/html/2505.04593v1) 读 Defs.2.14、2.19，Prop.4.3、Thms.4.4–4.5 及相应证明；其乘法型相似性 Thm.4.5 **专限 \(B=0\)**，本题下文 \(B=ik/2\ne0\)。Thm.4.4 是带已给可积性前提的加法表示／Hardy 成员对应，不是新指数排除。Blair [2507.15653v1](https://arxiv.org/html/2507.15653v1) 只读 §4 的 Thms.4.1–4.2 及证明：它们是单位盘上 \(\partial\bar\partial f=0\) 的**调和** Dirichlet 问题，不是正 \(k\) Helmholtz。未扩展到高阶部分或开展普通端点迹任务。

**3．原物理场、源与规范。** 以 \(i\) 表示物理复数。记
\[
 U=u+iv=p+s,\quad p=e^{ikd\cdot x},\quad
 q=\partial_\nu U,\quad \tau=J\nu,\quad J(a,b)=(-b,a).
\]
\(\nu\) 从材料指向流体，\(\Gamma=\partial D\) 按 \(\tau\) 正向，完整外域为 \(G\)。不改变固定 \(k,d\)、系数一或材料。以下可作保向刚体坐标变换令 \(d=e_x\)，没有改变物理入射。写 \(A(\theta)=F_D^{(2)}(\theta;d,k)\)，避免与生成对中的 \(F\) 混淆。

完整源采用历史已付规范
\[
 \Phi_k=\frac i4H_0^{(1)}(k|x-y|),\qquad
 s(x)=-\int_\Gamma\Phi_k(x,y)q(y)\,ds_y,
\]
\[
 A(\theta)=-c_k\int_\Gamma e^{-ik\theta\cdot y}q(y)\,ds_y,
 \qquad c_k=\frac{e^{i\pi/4}}{\sqrt{8\pi k}}.                 \tag{1}
\]
保留整个原 Jordan 源及核的全部正则／奇异部分。材料内零延拓 \(\widetilde U\) 满足 \((\Delta+k^2)\widetilde U=q\delta_\Gamma\)，所以把外域填成平面来使用变换时，不能同时把此界面源删掉。

**4．普通复数方案在哪里失败。** K05 的实非消失 \(f\) 在连通域可改变符号成为正种子；原来的 \(p\) 没有这项实性。若在普通复数代数硬取
\[
 F=p,\quad G=i/p,\qquad
 \operatorname{Im}(\bar F G)=\cos(2kx),                    \tag{2}
\]
生成对在完整外域的无穷多直线上退化。仅有 \(|p|=1\) 不支付 Def.1。

更直接地，照搬普通 main Vekua 方程会得到
\[
 \bar\partial_i w=(ik/2)\bar w,\qquad
 \bar\partial_i=\tfrac12(\partial_x+i\partial_y).
\]
再作用 \(\partial_i\) 给 \(\Delta w=k^2w\)，符号已经不是原方程；\(p\) 自身通常也不满足这条方程。这是物理共轭与新虚单位共轭混同的后果，不是可以当原场使用的模型。

另一组普通生成对 \((p,ip)\) 的行列式确实恒为一，但它对应 \(\bar\partial_i(w/p)=0\)。若还要求 \(w\) 满足原 Helmholtz 方程，则全纯商 \(h=w/p\) 必须满足 \(2ik\partial_xh=0\)，只留下常数倍平面波，丢掉一般散射场。

合法标量规范 \(V=U/p\) 则给
\[
 (\Delta+2ikd\cdot\nabla)V=0,\quad
 \operatorname{div}(p^2\nabla V)=0,\quad
 V|_\Gamma=0,\quad \partial_\nu V=q/p.                  \tag{3}
\]
其主部仍是 Laplace 算子；不能说一切椭圆性丧失。丧失的是实正导电权的能量／最大值原理：\(p^2\) 旋转，\(\operatorname{Re}p^2\) 不定号。在有界完整比较域上，乘 \(p\) 是酉变换，原 Dirichlet 共振原样保留。精确能量是
\[
 \int\bigl(|(\nabla+ikd)V|^2-k^2|V|^2\bigr)=0,
\]
不是强迫 \(V=0\) 的正能量。

物理出射条件的正确运输对象是 \(w=V-1=s/p\)：
\[
 w=O(r^{-1/2}),\qquad
 \sqrt r\,[\partial_rw-ik(1-d\cdot\theta)w]\longrightarrow0.       \tag{4}
\]
不能给 \(w\) 加上普通 Sommerfeld 条件。复零集及其重数由非零因子完整保留；原两实零集须用
\[
 u=\cos(kd\cdot x)\operatorname{Re}V-\sin(kd\cdot x)\operatorname{Im}V,\quad
 v=\sin(kd\cdot x)\operatorname{Re}V+\cos(kd\cdot x)\operatorname{Im}V
\]
恢复，不能分别当作 \(\operatorname{Re}V,\operatorname{Im}V\) 的零集。并且
\[
 j_U=\operatorname{Im}(\bar V\nabla V)+kd|V|^2,\qquad
 \operatorname{Im}\frac{dU}{U}=\operatorname{Im}\frac{dV}{V}+k\,d\cdot dx. \tag{5}
\]
最后一项全局正合，故所有避开复零集的闭圈相位周期不变。这个规范不消涡旋，也不消完整零墙集中项；(3)–(5) 不计为进展。

**5．双复数种子合法，伴随势在本题不变。** 引入 \(j^2=-1,ij=ji\)，但明确
\[
 C_j(U+j\chi)=U-j\chi,\quad U,\chi\in\mathbb C_i,\qquad
 \bar\partial_j=\tfrac12(\partial_x+j\partial_y).
\]
\(\chi\) 是新增的复伴随分量，**不是**原场的 \(\operatorname{Im}_iU\)。CK12 Thm.29／Rem.30 允许 \(f=p\)，给
\[
 \bar\partial_j W=\frac{ik}{2}C_jW,\quad W=U+j\chi,\qquad
 (F,G)=(p,j/p),\quad \operatorname{Vec}(C_jF\,G)=1.          \tag{6}
\]
因此生成对没有退化。其真实坐标系统为
\[
 U_x-\chi_y=ikU,\qquad \chi_x+U_y=-ik\chi.                  \tag{7}
\]
按原定理的**不取物理共轭的平方**，
\[
 Q=-k^2,\qquad Q_1=2\frac{p_x^2+p_y^2}{p^2}-Q=-k^2,
\]
所以 \(U\) 和 \(\chi\) 都满足 \((\Delta+k^2)=0\)。没有引入变量势。CK12 Rem.9 的实系数解耦条件却不满足：\(b=ik/2\) 含物理 \(i\)，不能把它视为两个独立的经典实 Vekua 系统。主符号 \(\xi_x+j\xi_y\) 对实非零 \(\xi\) 可逆，因此四实分量系统仍是椭圆系统。

**5a．全局欠账首先是完整源周期。** 先在单连通片上令
\[
 B=p\nabla U-U\nabla p=p^2\nabla(U/p),\qquad H=p\chi.
\]
(7) 等价于
\[
 \nabla H=JB,\qquad
 dH=\beta:=-pU_y\,dx+p(U_x-ikU)\,dy.                       \tag{8}
\]
\(\operatorname{div}B=0\) 使右侧闭合；CK12 Thm.32 在单连通域通过这条原函数重建 \(W\)。完整外域 \(G\) 却有绕障碍的一个周期。由单个完整 Jordan 边界，其唯一生成周期为
\[
 \Pi=\oint_\Gamma\beta=\int_\Gamma p q\,ds
      =-c_k^{-1}A(-d).                                    \tag{9}
\]
这是应用前必须付的准确条件：普通单值 \(H\)／\(\chi\) 存在当且仅当该周期为零。原题没有给 \(A(-d)=0\)。本轮既不声称每个障碍的反向幅值都非零，也不把“可能为零”当作已经支付。

在切开外域或其覆盖上可保留 (8)，但绕一周后
\[
 H\mapsto H+\Pi,\qquad \chi\mapsto\chi+\Pi/p.                \tag{10}
\]
使用 Cauchy／指数公式必须保留这条跳跃。取另一个积分常数只改变 \(\chi\) 的 \(c/p\) 项，不能消掉 \(\Pi\)。这是单值化接口，不是重启 M 的原矩任务。

连接性在此把障碍周期数降为一个，**没有把周期值降为零**。完整外部出射条件在 (1)、(9) 把它识别成实际反向散射值。同远场的两个源具有同一 \(\Pi\)，正好相容，不发生矛盾。完整比较单元上的 \(\int_{\partial C}p\partial_nU=0\) 只是原 Green 恒等式；环域两壁通量相抵时不能把每壁通量各置零。非嵌套隐藏流体仍分别属于各自实际场，不能在那里先认同两场。

**5b．完整运输的壁迹与辐射。** 在完整原壁 \(\Gamma\) 上，(8) 给出
\[
 U=0,\qquad \partial_\tau H=pq,\qquad \partial_\nu H=0,
\]
\[
 \partial_\tau\chi+ik(d\cdot\tau)\chi=q,\qquad
 \partial_\nu\chi+ik(d\cdot\nu)\chi=0.                       \tag{11}
\]
其他零墙须使用该场自身的法向迹，同样得到 (11)。这些式子通过 \(q=0\) 的点仍有意义，没有除以 \(U\) 或 \(q\)。它们不是 \(\chi=0\)。若 \(W\) 在整段原零墙上也为零，则 (11) 强制该段 \(q=0\)，是额外的零 Cauchy 数据，而不是原 Dirichlet 条件。

原入射在 (6) 中可选 \(W_p=p+j0\)。原散射条件只保证 \(U-p=s\) 出射；它不自动使由原函数得到的 \(\chi\) 出射。具体地，若额外假设 \(\chi\) 单值出射，设其远场为 \(C(\theta)\)，在 \(d=e_x\) 坐标对 (7) 取首阶辐射项得到
\[
 (\theta_x+1)C=-\theta_y A,\qquad
 \theta_y C=(\theta_x-1)A.                                 \tag{12}
\]
故在 \(\theta\ne-d\) 时
\[
 C(\theta)=-\frac{\theta_y}{1+\theta_x}A(\theta),
\]
且反方向必需 \(A(-d)=0\)。这是额外出射伴随场的**必要条件**，未声称充分。删掉角向分母或给每个分量统一施加普通 Sommerfeld 条件，会暗中增添原题没有的假设。合法表述可保留 (4) 或原标量分量的辐射条件，并记录 (10)；本轮没有取得进一步估计。

**5c．相似性原理为何不给原场指数。** 写
\[
 P_\pm=(1\pm ij)/2,\qquad W_+=U-i\chi,\quad W_-=U+i\chi.
\]
则 \(WC_jW=U^2+\chi^2=W_+W_-\)。CK12 Thm.14 证明中的除法要求
\[
 W^{-1}C_jW=P_+\frac{W_-}{W_+}+P_-\frac{W_+}{W_-}           \tag{13}
\]
有界可测，方能构造乘法型 \(W=\Psi\exp S\)。\(|p|=1\) 对实际解的这两个比值没有控制。需要保留非零零因子点 \(U=\pm i\chi\ne0\)，不能把它们误作原 \(U\) 的零点。

反过来，在原零墙上若 \(\chi\ne0\)，\(W=j\chi\) 是**可逆**的，原零墙根本不是 \(W\) 的零集。即使另行支付 (13)，得到的也是双复数解析场 \(\Psi\) 的两个幂等分量（一个全纯、一个反全纯），并非 \(U\) 的标量全纯表示。对 \(W\) 数零不能排除 \(\operatorname{Sc}W=U\) 的墙或涡旋。

CK12 Prop.27／Thm.28 的全球形式幂还要求生成对为 \(\mathbb C_j\)-值、在无穷远有非退化极限并满足相应 Hölder 条件。平面种子 \((p,j/p)\) 既非该实子代数情形，也没有该无穷远极限。不能把这些全球结论从“种子不消失”直接带进来。局部 Cauchy 公式合法时，其边界输入仍是完整 \(W\)，由 (11) 保留原 \(q\)；它不把 \(U=0\) 变为整个输入为零。CK12 §6.3 也明确保留原函数变换可能产生的多值性。

**6．直接 Dirac 嵌入可全球保留辐射，但没有保零墙的指数结论。** HR21 的二维 Clifford 代数采用实向量平方 \(e^2=|e|^2\)，令
\[
 \mathcal F[U]=\nabla U+ikU,\qquad \mathcal D^2=\Delta.
\]
则
\[
 \mathcal D\mathcal F=ik\mathcal F,\quad
 U=\operatorname{Sc}\mathcal F/(ik),\quad
 \mathcal F[p]=ikp(1+d).                                  \tag{14}
\]
这里只取“标量＋梯度”的 Helmholtz 子空间，不把一般 Dirac 解都认作原场。该提升全球单值，无需 (9) 的原函数。

完整 Dirichlet 壁变为 \(\mathcal F[U]|_\Gamma=\nu q\)。在 HR21 的边界框架 \((1,\nu\tau,\nu,\tau)\) 中，完整散射迹是
\[
 f_s=(-ikp,\ 0,\ q-ik(d\cdot\nu)p,\ -ik(d\cdot\tau)p)^T.    \tag{15}
\]
零墙对应标量分量为零；正规点的整个 Dirac 场不为零。原两实相仍原样包含在标量分量中，所有零点／零墙均须在那里读回。

正确二维出射条件是
\[
 (\theta-1)\mathcal F[s]=o(r^{-1/2}),
\]
与原 Sommerfeld 条件相容；原远场满足
\[
 \mathcal F[s](r\theta)
 =ik\,r^{-1/2}e^{ikr}(1+\theta)A(\theta)+O(r^{-3/2}).        \tag{16}
\]
HR21 的二维基本解用 \(iH_0^{(1)}/2=2\Phi_k\)，其 Dirac 核中的 \(-1/2\) 正好抵消该倍数；不能把它的源常数直接当 (1) 的常数。

已有完整边界映射确实具体：式 (49)、(60) 的出射投影条件是 \(E_k^-f_s=f_s\)，其中 \(f_s\) 必须是 (15)。其核由原 Hankel 单／双层算子组成。这是原外部 Cauchy 数据的表示与相容性，不是对两条不同完整边界的源分离估计。HR21 Thm.2.2 消除特定传输模型的伪共振，不能删除原比较域的真实 Dirichlet 核。

还须区分“标量种子可逆”和“Dirac 种子可逆”：\((1-d)(1+d)=0\)。虽然 \(p\ne0\)，提升后的平面场 \(ikp(1+d)\) 却是 Clifford 零因子；不能用它作可逆商来套标量辐角原理。若只除以标量 \(p\)，又回到 (3) 的无新估计规范。

**7．transmutation 的真实正面结果及边界代价。** CKM11 在可分离种子上有有界 Volterra 算子及有界逆，沿坐标积分的 \(T_f,T_g\) 组成
\[
 T_0(a+jb)=T_fT_g a+jT_{1/f}T_{1/g}b.
\]
平面种子确实属于可分离类：CKM11 原坐标可取 \(f=1,\ g=e^{iky}\)，再作刚体旋转。Thms.16–17 的形式幂展开／Runge 完备性有实内容。但有限矩形域的逆及紧集逼近不提供完整外域的辐射映射。对实际 \(W=T_0w\)，原边界条件仍是
\[
 \operatorname{Sc}T_0w=0,\quad
 \partial_\nu\operatorname{Sc}T_0w=q,\quad
 \operatorname{Sc}T_0w-p\ \text{出射},                     \tag{17}
\]
不是 \(w|_\Gamma=0\)。积分核保留沿线段的场值；更换局部图也要保留全部过渡与周期。

MHP11 的径向变换同样明确：
\[
 V_jh(x)=h(x)+\int_0^1 M_j(x,t)h(tx)\,dt,\qquad j=1,2.
\]
\(V_1\) 将调和函数送到 Helmholtz 解，\(V_2\) 是逆。在 Assumption 2.1 的域上，其 Thm.3.1(19) 给
\[
 \|V_2U\|_\infty\le
 \left[1+\frac{((1-\rho)kh)^2}{4}
 e^{(1-\rho)kh/2}\right]\|U\|_\infty,                      \tag{18}
\]
这里 \(h=\operatorname{diam}\Omega\)，\(\Omega\) 关于原点星形且含 \(B_{\rho h}\)。这是读到的具体定量控制，但不是原实际源的新上界；常数并不在外域穷尽下统一，也不将零 Dirichlet 条件送到零 Dirichlet 条件。

若相关线段及边界微分都合法，令 \(h_0=V_2U\)，则在原零墙上
\[
 h_0(x)=\int_0^1M_2(x,t)U(tx)\,dt,                         \tag{19}
\]
\[
 \partial_\nu h_0=q+\int_0^1
 \left[(\nu\cdot\nabla_xM_2)U(tx)+tM_2\,\nu\cdot\nabla U(tx)\right]dt.
                                                                    \tag{20}
\]
这些非局部项没有因 \(U(x)=0\) 消失。完整障碍外域不关于任何内部基点星形；中心选在材料内则线段数据不属于原外域。使用零延拓会带入 \(q\delta_\Gamma\)，不能再套齐次 intertwining。把域共形化也不能把变换后的 Helmholtz 势当作原常数 \(k^2\)。本轮没有采用变量势替身。

既不能以调和最大值原理消掉 (19)，也不能用一般完整基底将真实源换成有限模式。这些展开结果与 C093–C095 的局部可解性基准相容；尚未在单个完整 Jordan 源处产生新限制。

**8．第一新估计与终端消费者：本轮未取得。** (9)、(11)、(15) 是准确的源对应，不是新的源不相容性；(18) 是已知变换的体范数控制，没有控制实际非局部边值、全部零集或比较域全核。全部检查后仍无一条未被补偿的符号／量级限制，可以输入 R001 的真实涡旋结论或 R017 的完整法向像接口。

| 想调用的结论 | 实际还需什么；为什么本种子没有支付 |
|---|---|
| 经典正权／标量指数工具 | 需覆盖完整比较域的实非消失 host 或相应实椭圆结构。令 \(p\mapsto|p|=1\) 丢掉 Helmholtz 种子方程；另取正 host 就回到 S 的谱条件。 |
| 双复数全局单值相似性 | 需处理 (9) 的源周期及 (13) 的真实比值；在外域还需增长控制。即便成立，仍须另证针对 \(\operatorname{Sc}W\) 的指数公式，保留全部墙／切口贡献。只数 \(W\) 的零不够。 |
| Dirac 迹投影排除 | 需边界算子中一个真正使用原单位入射与完整单源的新增估计，超出源表示和全核像。直接要求“实际迹不属于匹配像”仍是原问题接口，不是本轮的 worker 定理。 |
| transmutation 后的零墙排除 | 需全球外域出射映射及对 (17)、(19)–(20) 实际非局部边界条件的独立控制。保零墙性、有界逆或正性均不能由局部完备性推出。 |

这些是方法适用性缺口，不是建议给固定目标增加假设。本轮不提出“唯一性换名”的工人命题，不把探针升级为已成立路线，也不据此调整 W/M 分配。可保留的认识是：**复种子的一阶化入口合法；当前读到的全局理论没有在保留原零墙的同时提供新源限制。** 这不证明一切未来一阶方法不可能。

**9．检索与可复查记录。** gm_search 一次返回 “Error executing tool gm_search”；没有将其当作无既有结果的证据，改用本项目 SURVEY／notes。Matlas 完整陈述查询三组：非消失复种子到双复数 Vekua；生成对正行列式／实种子；有界商相似性／指数。第一组定位 CK12、CKM11 和 1109.5933；后两组多数弱相关，仅作定位。1109.5933 只核 abs 版本及主题，未下载，未把检索转录公式作为已读定理。

网页查询使用多组公开术语：Vekua/pseudoanalytic/generalized analytic Helmholtz；complex particular solution generating pair；Dirac factorization Sommerfeld radiation exterior；transmutation star-shaped boundary；bicomplex argument principle similarity zero divisors，并补查 2024–2026 相关标题。没有上传私有稿件。math-ph/0008042 仅看官方摘要／元数据，不采用其未读辐射定理；其后改读有明确二维对象的 HR21。2025 两文仅作指定段落筛查，不列为完整审读。

| 已存 PDF（同名 .txt 为一次文本提取；路径相对 literature/） | SHA256 |
|---|---|
| papers/math-ph-0501050v1.pdf | fc421acace460940009dc19d4d946a600ba138a0522a3fe5343819087497a29d |
| papers/1205.4654v1.pdf | c9e60eda906293a8670316657a484ff07d88bf1d9947404fff86ff27aceeaf1e |
| papers/1111.4198v1.pdf | a98b5849c95c0ea7a81989ca1a261b942dd534ce881ac67c7a65388f017f4d5d |
| papers/moiola-hiptmair-perugia-2011-vekua.pdf | 4d39f229159aaa950d19b8771f509971efa9aada0d72bc6c0f192c9cd7ddfca0 |
| papers/helsing-rosen-2021-dirac.pdf | 46c957bdbeff42c9dc76b64503bb5e1428624653fd162d8e9f57c9f8ded1848e |

本地历史长输出中有截断；本轮只认上文列出的已显示／补读段，不声称全文重读历史大稿、此前 144 行全局报告或全部 ROUTES。固定问题与 GUIDANCE、70 行相位审计及上列承重文献段已实际读到。所有结论限这次有界检索和实际读段；没有新的 native fact、全球唯一性证明或二维反例。
