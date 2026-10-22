# R010：共同交叉零弧的解析解芽刚性核查

2026-10-21，sub1 有界咨询接续；13:31 UTC 完成核心阅读。固定 PROBLEM 与当前 GUIDANCE 均已读。没有派生角色、提交事实、数学计算、物理障碍构造／寻根或对外发布。本文的局部模型与延伸判断均为 **ADVICE**，不进入事实图。

**结论：本次得到的是一个精确的局部刚性障碍，没有找到可直接排除 T 存活对的分类定理。** 对任意先固定的 \(k>0\)，存在同一对真正弯曲、正交相交的实解析弧，使同频平面 Helmholtz 解析解芽的公共零弧空间为无限维；其中任意指定的两个不同分离参数给实线性独立解，缩小邻域后两者的**完整实零集恰好相同**，就是这两条弧。这已在比 R010 实际角点更强的完整邻域解析设定下阻止“一维解芽／必有直边／普遍有限维上界”的升级。它不阻止有内容的曲线分类，也不否定完整原源可能给出的全局排除。

承重的椭圆坐标机制不是本次新发现：它就在 R010 协调者的 `CURVED_LOCAL_WEB_CHALLENGE_002.md` 中，MAIN003 §4 明确读过并保持作者诊断级。本次恢复其原件，补上原论文连接，以及“完整零集”和“无限维解芽”两个准确量词边界；不把它计作新增物理排除类。

## 1. 实际角点的假设表

以下历史路径统一相对于固定树 **`a3331d9111f12cbdccee1ec8171929016b26866d`** 的 `research/CB2D_UNIQUENESS/rounds/`，由所供 `materials/rethlas-history-20261021/repository.git` 读取。采用完整原审查的高可信基线，不作整库重证。

| 要素 | R010/R001 实际支付的内容 | 不能据此取得的更强前提 |
|---|---|---|
| 方程、参数、场 | 同一个先固定 \(k>0,d\)，\(U_j=p+s_j\)，\(p=e^{ikd\cdot x}\) 系数为一；各自在真实 \(G_j\) 解 \((\Delta+k^2)U_j=0\)。 | 不能选另一个入射、波数、自由密度或辅助物理解代替。 |
| 开域中的正则性 | \(U_j\) 在 \(G_j\) 内实解析，在自身完整 \(C^\infty\) 壁处从流体侧 \(C^\infty\) 到边界。 | 原壁不假设解析；角点在两原壁上，故不是任一 \(G_j\) 的内点。 |
| 暴露横截点附近的实际共同域 | 两流体侧的局部交是一个曲边扇区；因暴露而属于 \(E\)，故其上 \(U_1=U_2\)。两场还可在这一局部重叠上粘合到 \(G_1\cup G_2\) 的局部部分，即除去共同材料扇区的三个扇区。 | 粘合域仍不含角点的完整圆盘。没有在隐藏共同流体中认同两场。 |
| 零弧 | 每个 \(U_j\) 在自己的完整原壁 germ 上为零；公共 \(E\) 场在两条暴露半弧上有零迹。 | 尚未得到同一个完整邻域解析函数在两条完整、穿过角点的实解析弧上为零。 |
| 交点处共同信息 | 对所有多指标，\(D^\beta U_1(x_0)=D^\beta U_2(x_0)\)，由 \(E\) 内相等及真实单侧极限取得；共同形式 jet 满足 Helmholtz 递推，并在两条完整光滑壁的形式 germ 上为零。 | 形式 Taylor 级数不自动收敛；任选光滑延拓不自动继续满足原 PDE。 |
| 两实相 | 对每个非零常数 \(\eta\in\mathbb C\)，\(\Re(\eta U_j)\) 在任何实际流体开集上非平凡。固定平面波沿垂直于 \(d\) 的远线与散射衰减支付此点。 | \(U,iU\) 的实线性独立不是所需条件：即使 \(U\) 是实值函数，这种独立也成立。这里真正使用的是 \(\Re U,\Im U\) 的实线性独立。 |
| 有限消失阶 | R001 的单侧有限阶输入适用于每个非零实际实投影；常数相位对齐后首阶为 \(m<n<\infty\)。R1 重建的保角半图与奇延拓只产生**有界变量势**方程。 | 这个辅助奇延拓不是常系数物理 Helmholtz 穿壁延拓，也不证明原场解析到另一侧。 |
| 交角 | 若 \(\alpha=a\pi/b\) 既约，则两首阶都被 \(b\) 整除；正交时 \(m,n\) 均为偶数。 | 两相不强迫交角正交；不能把任意有理角改为直角。 |
| 局部／全局 | 上述局部接口无需 X0；完整单元、隐藏流体和实际涡旋的 R001 基线均保留。 | 不获得完整单元核恰为二维，也不获得任何全局欧氏对称性。 |

直接来源：R010 A001 §§0–3、9.1、9.3；R1 `RECONSTRUCTION_002.md` §§2–4；`FIRST_REPORT_002.md` §§2–3、6；MAIN003 §§1、3。特别是 A001 §2 和 R1 §4 明确把共同对象限定为形式 jet。因此，任何“两个满邻域解析解芽”的新定理用于这里时，**第一笔适用性账单是原场在角点的同一常系数解析延拓**；本次没有支付它，也不声称这种延拓必不可能。

原已审条件原样保留。在两条暴露射线为正轴的**欧氏正交 Cartesian 图坐标**中，

\[
\gamma_1(t)=(t,at^2+bt^3+et^4+ft^5+O(t^6)),\qquad
\gamma_2(t)=(ct^2+d_3t^3+gt^4+ht^5+O(t^6)),
\]
\[
\boxed{d_3=b=2ac,\qquad f+h=2(ec+ag)+4ac(a^2+c^2).}
\]

此处 \(t\) 不是弧长。A001 §9 的两相消去使用同一 \(k^2>0\) 及不同阶数 \(m<n\)，自由共振系数没有删去；本报告不重算或修改这条已审链。

## 2. 主文献实际给出的结果及缺口

| 原始来源、准确读到的结果 | 机制与完整适用范围 | 对本问题的作用 |
|---|---|---|
| **Fernández-Bertolin–Gröchenig–Jaming**, *From Heisenberg uniqueness pairs to properties of the Helmholtz and Laplace equations*, [1711.05520v2](https://arxiv.org/abs/1711.05520v2), 2019；Lemma 2.2、Remark 2.3、Corollary 2.5 的常系数特例。 | 在平面开域的**内点**相交的两条 \(C^1\) 零曲线，若切向夹角不在 \(\pi\mathbb Q\)，则解 \(\Delta u+k^2u=0\) 必为零。半弧版本见 Remark 2.3，但解仍须在顶点满邻域存在。证明按最低 Fourier–Bessel 阶递推；两迹矩阵行列式为 \(-2i\sin(n\alpha)\)。 | 完整、强于有限截断的唯一性只落在无理角。R010 已有有理角必要性；它没有处理存活的有理角，更不分类具有两独立解的曲弧。本文只用常 \(k\) 特例，不依赖 Corollary 2.5 对一般连续径向势的更广表述。 |
| **Cao–Diao–Liu–Zou**, *On nodal and generalized singular structures of Laplacian eigenfunctions and applications to inverse scattering problems*, [1902.05798v4](https://arxiv.org/abs/1902.05798v4), 2019；Definition 1.1、Theorem 2.1、Theorem 3.2、Lemma 6.3、§6.2。 | 文中的 “nodal line” 明确定义为**直线段**。无理角用欧氏镜像／角展开；有理角的 Dirichlet 计算给各阶系数关系 \(a_ne^{in\alpha}+b_ne^{-in\alpha}=a_n+b_n=0\)。 | 不得把直线段换成弯曲零弧。安全的直接内容是哪些阶被矩阵消掉；它不证明正交角的全部解芽有限维，也不能由摘要的有限消失阶措辞推成统一阶数上界。 |
| **Ebenfelt–Render**, *The Goursat problem for a generalized Helmholtz operator in the plane*, [math/0703111v1](https://arxiv.org/abs/math/0703111v1), 2007；Theorem 3、Corollary 5、§5。 | 两条**直线**过原点，锐角 \(\theta=2\pi\alpha\)。若存在 \(C>0\) 使 \(\lvert\alpha-n/m\rvert\ge C/m^2\) 对每个 \(n\in\mathbb Z\) 及 \(m\in\mathbb Z\setminus\{0\}\) 成立，则对任意在 \(B_R\) 有收敛齐次展开的解析 \(c,f,g\)，在某个 \(B_r\) 有唯一解析解，域内满足 \(\Delta u+cu=f\)，两线上满足 \(u=g\)。证明反演齐次 Fischer 算子 \(q\mapsto\Delta(Pq)\)，保留 \(cu\) 的全卷积，再以小分母界证明收敛。 | 有理角不满足前提，正交时 \(\alpha=1/4\)。此定理恰不能跨越 R010 的共振；它也不证明光滑单侧 jets 收敛。一般曲线展平会改变主部，不能直接套两直线版本。 |
| **Boyer–Kalnins–Miller**, *Symmetry and separation of variables for the Helmholtz and Laplace equations*, [Nagoya Math. J. 60 (1976), 35–80](https://doi.org/10.1017/S0027763000017165)，§2 pp.44–45，(2.1)、(2.8)–(2.9)。 | (2.1) 明确约化到**二维**常系数 Helmholtz；(2.8) 给椭圆坐标下的 Mathieu 分离方程，(2.9) 对应二阶对称算子。局部分离常数任意；全空间单值／角周期才另需离散条件。 | 这是下一节局部机制的原始文献支点，不需要借三维 nodal 几何。它分类／列举可分离坐标，**不是**“任意两个共同零弧解强迫可分离”的逆定理。二阶对称算子不等于沿曲壁的欧氏镜像。 |
| **Savina**, [1009.1262v1](https://arxiv.org/abs/1009.1262v1)，Theorem 3.1、(3.2)，并核对 §5。 | 对所述解析系数及可作 Schwarz 复化的曲壁设定，反射点值包含由 \(V_1-V_2\) 给出的路径积分；Helmholtz 特例的点值项为负原值，积分仍在。 | 已有调查的边界不变。另一条零弧不使完整积分自动为零；单侧 \(C^\infty\) 原壁也不自动给 Schwarz 函数。没有用该文的反射公式支付实际角点延拓。 |
| **Gutshabash**, *Two approaches for Helmholtz equation: generalized Darboux Transformation and the method of d-bar problem*, [nlin/0401046v1](https://arxiv.org/abs/nlin/0401046v1)，2004；§2(a)–\(b\)，尤其 (12)。 | 文中原式为 \(\Delta\Psi=V\Psi\)，变换同时给 \(\widetilde V=V-8(\log\Psi_1)_{z\bar z}-4q_1\)。 | 它构造的是一般会改变势的解；若要保留 \(V=-k^2\)，必须另付势不变及过种子零集的正则性。本文不采用这种变换，也不把“方程形式协变”当作固定算子对称。 |

这里未找到“两个任意独立实解＋两条有理角交叉曲弧 ⇒ 欧氏对称／Liouville 可分离／某个有限维上界”的原始定理。此判断限于下列检索与实际读段，不是不存在这类文献的证明。特别是 BKM 的正向分离机制不能反向填补这种分类。

## 3. 精确局部障碍 O：弯曲交弧容许无限维同频解芽

**接口 O（咨询层面的可核查陈述）。** 对每个固定 \(k>0\)，存在点 \(z_0\)、满邻域 \(N\subset\mathbb R^2\) 和两条在 \(z_0\) 正交相交且曲率非零的实解析弧 \(\Gamma_1,\Gamma_2\)，使
\[
\mathcal G_k(\Gamma_1,\Gamma_2)
=\{u\text{：}z_0\text{ 处实解析实值 germ},\ (\Delta+k^2)u=0,
\ u|_{\Gamma_1\cup\Gamma_2}=0\}
\]
具有无限实维数。可以选取两个实线性独立成员 \(u,v\)，在共同缩小的满邻域内满足
\[
Z(u)=Z(v)=\Gamma_1\cup\Gamma_2.
\]
因 \(u,v\) 实值，实线性独立也蕴含其复线性独立；这不是把同一个实解乘 \(i\) 的伪两相例子。

**原历史构造与原论文的连接。** 取固定 \(c>0\)，使用
\[
z=c\cosh w,\quad w=\xi+i\eta,\quad
h^2=\left|\frac{dz}{dw}\right|^2
=\frac{c^2}{2}(\cosh2\xi-\cos2\eta).
\]
选 \(\xi_0>0, 0<\eta_0<\pi/2\)，则 \(h\(z_0\)>0\)，存在满邻域解析逆坐标。\(\xi=\xi_0\) 是椭圆弧，\(\eta=\eta_0\) 是共焦双曲线弧；二者正交且在此处都弯曲。记 \(A=k^2c^2/2\)。对每个实分离参数 \(\lambda\)，解解析 ODE 初值问题
\[
X_\lambda''+(A\cosh2\xi-\lambda)X_\lambda=0,
\quad X_\lambda(\xi_0)=0,\quad X_\lambda'(\xi_0)=1,
\]
\[
Y_\lambda''+(\lambda-A\cos2\eta)Y_\lambda=0,
\quad Y_\lambda(\eta_0)=0,\quad Y_\lambda'(\eta_0)=1.
\]
这些正是 BKM (2.8) 的局部方程，经过分离常数平移写成二倍角形式；其文中波数／分离常数符号与这里不同，不能混认。令
\[
W_\lambda=X_\lambda Y_\lambda,\qquad
u_\lambda(z)=W_\lambda(w(z)).
\]
因为
\[
(\partial_\xi^2+\partial_\eta^2+k^2h^2)W_\lambda=0,
\qquad
(\Delta_z+k^2)u_\lambda
=h^{-2}(\partial_\xi^2+\partial_\eta^2+k^2h^2)W_\lambda=0,
\]
所得解确实属于**同一个欧氏平面的同一个固定 \(k\)**。这里保留了全部变换后系数 \(k^2h^2\)，不是把共形换坐标误当成保算子反射。

**完整零弧，不只是 jets。** 解析 ODE 解有简单零点，故可写
\[
X_\lambda=(\xi-\xi_0)a_\lambda(\xi),\qquad
Y_\lambda=(\eta-\eta_0)b_\lambda(\eta),\qquad
a_\lambda(\xi_0)=b_\lambda(\eta_0)=1.
\]
对任何指定的有限组参数同时缩小邻域，所有 \(a_\lambda,b_\lambda\) 均不为零。因此每个 \(u_\lambda\) 的完整实零集就是同一对弧，而不是只共享切线／有限阶迹。两者的商也可解析且非消失而不为常数；完整实零集相等本身没有给比例刚性。

**独立与无限维。** 在共同坐标中令 \(L_\xi=\partial_\xi^2+A\cosh2\xi\)，则 \(L_\xi W_\lambda=\lambda W_\lambda\)。对任意有限个互异 \(\lambda_j\)，若有线性关系，施加 \(\prod_{j\ne i}(L_\xi-\lambda_j)\) 即只剩第 \(i\) 项；因 \(W_{\lambda_i}\ne0\)，其系数为零。由此得到任意有限多独立成员，故 germ 空间无限维。这里是原坐标中函数空间的代数论证，不声称 \(L_\xi\) 本身就是一个一阶欧氏几何反射。

**同 R010 两个不同首阶相容。** 记 \(s=\xi-\xi_0,t=\eta-\eta_0\)。原协调者已写出的局部展开为
\[
W_\lambda=st+\frac{(\lambda-A\cosh2\xi_0)s^3t
 +(A\cos2\eta_0-\lambda)st^3}{6}+O((|s|+|t|)^5).
\]
故 \(W_{\lambda_2}-W_{\lambda_1}\) 的首项为
\((\lambda_2-\lambda_1)(s^3t-st^3)/6\)。对于 \(U=u_{\lambda_1}+iu_{\lambda_2}\)，常数相位对齐后的两实相位首阶正是 2 与 4；共形逆的非零线性首项保留这些阶。任一非零实投影均为非零解析 germ，故有限阶。相位对齐后单个实相位可以新增其他零弧，不影响原 \(u_{\lambda_1},u_{\lambda_2}\) 的上述完整零集等式或 \(U\) 的共同复零集。

**几何机制及适用上限。** 这里的平坦度量在特殊坐标中有 Liouville 加法形式 \(h^2=F(\xi)+G(\eta)\)，从而分离。并未证明一般共同零曲线具有这种坐标。关于任一壁的直坐标反射，例如 \(\xi\mapsto2\xi_0-\xi\)，一般改变 \(h^2\)；这不是物理平面的欧氏镜像。BKM 的二阶对称性也不给 R017 所需的原全壁欧氏对称。原协调者算出的 \(\kappa_1'=-3\kappa_1\kappa_2, \kappa_2'=3\kappa_1\kappa_2\) 与 R010 三阶条件相容；五阶条件由原已审局部命题适用于这些解析解而须满足，不另报一份数值核验。

O 排除的是**普遍的局部不可能、必有直边、比例性或有限维上界**。它没有证明任意曲线对都可行，没有分类所有非正交有理角曲弧，更没有证明任何完整原障碍对存在。一般有理角 \(\alpha=a\pi/b\) 的两条直线已允许互异阶 \(J_{b\ell}(kr)\sin(b\ell\theta)\)；这说明有理共振本身不能推出零解，但该直线例不宣称其完整零集只有指定两线。真正满足“两条都弯曲＋完整零集相同”的 O 只需正交情形，已足以阻止普遍局部排除。

## 4. 原源消费者与第一未付箭头

**消费者是 T 的实际暴露交点／完整比较单元，不是一个自由局部 PDE 模型。** 原完整同数据假设已经支付单侧两相、共同全 jets、R010 两式，以及 R001 的完整单元与实际非零指数涡旋。若未来找到新的满邻域分类，接入顺序必须是
\[
\text{实际角点场}
\ \Longrightarrow\ \text{同一常系数满邻域解析延拓及完整零弧}
\ \Longrightarrow\ \text{该分类的全部前提}
\ \Longrightarrow\ \text{原完整两源／全壁条件不容许的结论}.
\]
本次第一箭头未付；即使把它暂时加作条件，O 仍表明不能把末两箭头替换成“两个曲壁局部解析解必成比例”。若继续这条局部分类路线，则须提出确实容许上述分离例的更细分类，再证明其剩余类与原实际源不相容；本次没有发现这样的现成原始定理。

局部模型没有完整 Jordan 材料、同一单位平面波加全外域出射分解、两张完整壁的实际 \(q_j\)、完整胞腔或其全核。原源排除需要同时控制这些对象，不能从任意局部 Cauchy 数据另造物理实验。本报告不请求也不进行这种构造。

以下正面历史不受影响：

- **R001：** O 只在一个角点邻域给局部共同零弧；它没有完整单元，因而不反驳完整单元内部必须有实际孤立非零指数涡旋。
- **R011：** \(2m\) 暴露交点给每色恰 \(m\) 个完整胞腔不需 X0；严格谱／面积装填仍需 X0。局部 germ 无限维与有界完整胞腔的有限维 Dirichlet 核是不同对象，没有削弱已有严格界，也没有增加一般高谱上界。
- **R012：** 成功的单色全核点极测试保留；O 不给两色兼容测试，也不重新打开已闭外包络的支持。
- **R017：** 这里既没有原完整几何的相应欧氏对称，又没有核恰为二重的证明。局部挑出两个独立解不能满足其全部条件。
- **C093–C095：** 可信的 LOCAL SECTION 处理三维中央正分离的嵌套球形壁，那里**没有横截交点**；完整物理材料还含共同远分离分支。二维 T 则是两条一维壁在孤立点形成四扇区。且三维轴对称约化有 \(\rho^{-1}\partial_\rho\) 项，经过 gauge 后是变量势，不是本报告平面常系数算子。其一般解析输入双壁可解机制是防止过强普适断言的基准，不能当成二维 crossing 分类或物理实例。

**给 main 的准确交付：** 保留 R010 的已审局部排除类；把 O 作为全阶局部推断的反压力。此次没有产生可直接送工人证明的“一般曲交点不可能”候选，也没有新增原题已排几何类。是否另探严格限域的分类，由 main 决定；本文未派工、未改路线或任务。

## 5. 精确阅读账本

| 对象 | 实际本次读段与用途 |
|---|---|
| 当前项目 | PROBLEM 全文；GUIDANCE 全文；OPERATOR 当前授权及语言偏好（长旧历史输出截断，不以其未显示部分作依据）；prior-work 技能全文。 |
| E10 原证明 | `R010/results/frozen/A_001/PERSONAL_DERIVATION_001.md` 本次完整输出阅读，重点 §§0–3、9、11；沿用原 hash `d3620966c590d2e79200d120eec66fb444724232fe1cfe4003a6e96dddaeb1e1`。没有执行其中脚本。 |
| E10 原审查 | `R010/results/frozen/R1_002/FIRST_REPORT_002.md` 全文；`RECONSTRUCTION_002.md` **1–155 行**，覆盖 §§1–4 的真实两相、单侧有限阶、共同 jet 与域，及 §5 开头。没有重读其后全阶代数部分。首报 hash `fd2eb334c20c0b8210ff364e3a886181f97e73db23b3fa63077efe933f917e75`，重建 hash `671ca98fb5f6a8f4e7ce2d71358eb2747601b703fc9c746893ad6c51e9554809` 由 MAIN 原绑定复用。 |
| E10 主控裁决 | `R010/results/frozen/MAIN_003/SCOPED_ADJUDICATION_003.md` 全文。据其真实 §4 追到下一项，不把协调者模型纳入 R1 已审 S。 |
| 恢复的局部模型 | `R010/results/coordinator/CURVED_LOCAL_WEB_CHALLENGE_002.md` 全文；包含坐标、ODE 初值、两阶独立、曲率计算及非物理边界。原级别 AUTHOR_DIAGNOSTIC_ONLY 保持。完整零集与无限维论证是本报告的咨询延伸，没有原审查绑定。 |
| R001 与其他历史 | R001 原长链不重审，实际前提通过上述 R1 §§2–4 定向核查；正面覆盖报告 E10 表／阅读账本已读。phase-current 报告只定向检索已有结论；isofield 报告 1–85 行；SURVEY 的指定条目及更新段定向读。C093/C095 positive-interfaces 1–110 行的输出有截断，实际使用的是其可见 LOCAL SECTION／维数范围表及用户可信基线；未冒称重读 R019 全稿。 |
| FGJ 1711.05520v2 | PDF 下载及一次文本提取；§2.2 pp.5–6 的 Lemma 2.2、Remarks 2.3/2.4、Corollary 2.5 **及其证明全文**；另读引言相关定位、Theorem 3.1 与 Remark 3.2、参考文献。没有把未全文读的 §3 Robin 证明作为新输入。 |
| CDLZ 1902.05798v4 | Definition 1.1–1.3；Theorem 2.1 与 Lemma 2.2；§3 开头、Theorem 3.1–3.3、Example 3.4；Lemma 6.3 的完整证明、Lemma 6.5、§6.2 的完整 Dirichlet 证明。只使用精确两迹系数关系，不扩大成任意曲线或精确有限阶上界。 |
| BKM 1976 | pp.35–39 的引言／对称算子设置，Table 1 定位，**§2 pp.44–45** 二维约化与分离方程全文；p.45 另渲染成图实际核对 (2.8) 的 cosh²/cos² 及参数，避免 OCR 混成二倍角。未审其全部十一／十七坐标分类证明。 |
| Ebenfelt–Render math/0703111v1 | §§1–2 的范围、Theorem 3、Corollary 5；部分矩阵长输出曾截断，不计为完整逐项读矩阵；**§5 Theorem 3 证明全文** 及收敛估计。Theorem 6 只定位／查看陈述，未重建其整段 Fischer 估计，故本文不宣称重新验证全论文。 |
| Savina 1009.1262v1 | 复用现存文件，不重下载；定向复读 §3 的假设、Theorem 3.1/(3.2)、§5 Theorem 5.1–5.2、Corollary 5.5/Remark 5.6；继承已有报告的机制范围，不声称本次重审 §4 全证明。 |
| Gutshabash nlin/0401046v1 | §2(a)–\(b\) 的原方程、协变代入与势变换 (12)，并读 §2(c) 开头例子。原 PDF 右边排版有裁切，已显示的势公式完整；不以其例子或未读内容作本报告定理前提。 |

版本检查：公开 arXiv 记录当前分别为 FGJ v2（2019-05-02）、CDLZ v4（2019-06-29）、Ebenfelt–Render v1（2007-03-04）、Gutshabash v1（2004-01-30）；BKM 为 1976 正式扫描版。对 FGJ、CDLZ、Ebenfelt–Render、BKM 作了定向 correction/corrigendum 检索，未找到相应勘误，**不等于证明没有勘误**。未使用 GUIDANCE 禁止的版本或恢复 Alessandrini–Rondi 未配勘误的命题。

## 6. 检索及本地来源

先以 pinned `gm_search` 检索已有 R010／解析 germ／Savina 记录；其结果只作重复工作检查。`search_arxiv_theorems` 的两次完整陈述式查询为“两独立实 Helmholtz 解共享横截 nodal curves”和“在无理角相交两零曲线上消失必为零”；第一次弱相关，第二次带出 FGJ 1711.05520，没有把弱命中视为文献不存在。

公开检索实际变体包括：`Helmholtz two solutions common nodal curves crossing linearly independent`、`common zero curves`、`nodal curves dimension`、`intersecting curves uniqueness`、`Goursat problem intersecting curves rational angle`、`Schwarz function reflection Savina`、`separation elliptic coordinates Mathieu Miller Kalnins`、`nodal Darboux transformation`、`Darboux transformation potential`。Goursat 查询引出 Ebenfelt–Render；分离查询引出 BKM；Darboux 查询引出同时改变势的原文。检索命中的高维 ruled nodal surfaces、跨谱无穷族公共零集、torus 上全局本征函数等没有作为本次固定 \(k\) 局部两 germ 的定理使用，也未声称读过它们的证明。

新原文 PDF 与一次提取的同名 `.txt` 全部保存于 `literature/papers/`，未覆盖别的助手来源；Savina 复用已有一份。文件 hash 仅用于来源绑定，**不是数学验收**：

| 本地 PDF | SHA256 |
|---|---|
| [1711.05520v2.pdf](../papers/1711.05520v2.pdf) | `23dc21306c0e62b27f3bb522a0fc56b9b550a8f1cfc194772d8626ad2231d5e8` |
| [1902.05798v4.pdf](../papers/1902.05798v4.pdf) | `a566f3cf972be8f39bdca696ee099c9db25563e0d08867774ea95fc8e8ca28c3` |
| [boyer-kalnins-miller-1976-separation.pdf](../papers/boyer-kalnins-miller-1976-separation.pdf) | `037e0c3d82f5edad0ae28b7a088e2784d2e1020644bf079eb927ed4759d16918` |
| [math-0703111v1.pdf](../papers/math-0703111v1.pdf) | `541cb0f8462d224c4a689d7fafe45508691e7f947346cbec3ae3714ccda4209e` |
| [nlin-0401046v1.pdf](../papers/nlin-0401046v1.pdf) | `aaf3b0ed8ca8a157a5bade3d5d4eb638ea9de4f1dffb0cf25826ea53b81dc1f4` |
| [1009.1262.pdf](../papers/1009.1262.pdf)，既有 | `0e63b73f682052255740eab9faff69618bf3b924561dcf996edff86988e828d5` |

另存 [BKM p.45 核对图](../papers/crossing-bkm-p45.png)。所有 shell 操作仅用于指定文件读取、公开来源下载、文献文本提取／页面查看和文件写入；没有运行任何数学计算脚本。
