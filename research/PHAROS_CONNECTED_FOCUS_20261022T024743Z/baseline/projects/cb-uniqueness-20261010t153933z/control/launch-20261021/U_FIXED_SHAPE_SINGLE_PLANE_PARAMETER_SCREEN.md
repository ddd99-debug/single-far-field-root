**固定障碍、实际单平面方向参数：联合秩与量词核查**

2026-10-21 UTC／2026-10-22 香港；sub58；execution_backend: PHAROS；ADVICE_ONLY。执行 `tasks/launch-20261021/helper_u_fixed_shape_single_plane_parameters.md`。这是指定 U-X 份额的有限来源／机制调查；所有新增推导仍须 worker 与 verifier 才能成为事实。

**结论。** 本次所读一手来源没有提供“每个固定光滑 CB、每个固定正频率，几乎每个单平面方向的实际 conormal 都横截零”的可直接引用定理。完整 Poisson／远场恒等式确实给出实际角参数的正则性及每个固定壁点的角函数不恒为零，但没有给出联合一阶实秩二。这里既未证明该泛型方向命题，也未构造物理反例；不能把缺秩说成命题已被否定。

本轮具体推进是：写出保留完整出射响应的两个角导数；把问题精确降到联合奇异零集的方向投影；识别一个真正物理的对称性检验——**该命题若对所有固定球成立，就必须有球面 conormal 在所有实位置、所有正尺度参数上处处不为零。** 文献中找到的球体公式支持检验，数值非零图不支付这个结论。文末只给这一项有独立全模态输入的可选 probe，不把缺失的一般秩重新命名为新路线。

C073-D 的完整可延拓空间／实际 collar 定理及其 no-ready-transfer finding 原样保留。C076 不重开；C093–C095 的同一原平面反馈成功也不受本札记影响。

**先核一手文献。** 以下是实际读取的范围，不是按题名或检索摘要推定的结论。

| 一手来源、版本与原文位置 | 确切量词／机制及本题边界 |
|---|---|
| Griesmaier–Hyvönen–Seiskari，*A note on analyticity properties of far field patterns*，[arXiv:1210.3194v1](https://arxiv.org/abs/1210.3194v1)，Theorem 2.2、Lemma 3.1、Corollary 3.2、Lemma 3.3 及主证明，pp.1–7；[2013 出版记录](https://www.aimsciences.org/article/doi/10.3934/ipi.2013.7.491) | 固定频率下，观察角与入射角的远场联合实解析性。正文定理以紧支撑介质为模型，p.1 说明方法也适用于障碍。证明把指数函数族经固定有界算子配对，再作复解析延拓；没有零值的微分满秩结论。p.4 所述单点重建需要该点的**全部导数**，不是一个入射列。这里仅借鉴固定算子作用于解析平面族的正则性机制。 |
| P. Serranho，*A hybrid method for inverse scattering for sound-soft obstacles in R3*，[作者仓库稿](https://repositorioaberto.uab.pt/bitstream/10400.2/1935/4/paper3D.pdf)，§4.1、(4.6)–(4.12)、Remark 5、Theorem 4.2 及 p.13 后评；[2007 出版记录](https://www.aimsciences.org/article/doi/10.3934/ipi.2007.1.691) | 单入射数值重建的局部收敛使用非零径向导数等额外条件；Remark 5 给出完整球体 conormal 级数，但其非零证据是若干尺度的数值图。p.13 明确写：“Assumption (4.6) still requires a rigorous theoretical proof”。这不是“固定障碍、泛型方向”的定理，也不是已证全频球体无零。原稿页码 1–21，未冒称读取出版排版正文。 |
| Payne–Zhao，*Generic boundary behavior of Dirichlet eigenfunctions*，[arXiv:2610.18619v1](https://arxiv.org/abs/2610.18619v1)，Theorem 3.1(c)、Theorem 3.8、Claim 3.9 及 (3.57)–(3.70) | 参数为真实欧氏域的嵌入，正则性指数大于空间维数；对象为实 Dirichlet 本征函数，目标是实数。Claim 3.9 利用任意支撑于墙片的实速度与约化 Poisson 核，经完整乘积消去和 Cauchy 唯一性完成秩步骤。两维入射方向既没有这套局部速度自由度，也不是该实标量本征解流形。 |
| Cao–Diao–Liu–Zou，*On nodal and generalized singular structures of Laplacian eigenfunctions and applications to inverse scattering problems*，[arXiv:1902.05798v4](https://arxiv.org/abs/1902.05798v4)，§8 设置、Theorem 8.3 全证明、Corollary 8.4、Remark 8.5，pp.29–33 | 二维指定多边形／广义阻抗类；Theorem 8.3 假定两个不同方向的两组完整远场相等。(8.16)–(8.20) 用两个实际场的线性组合造角点零值，再用角度定理。其“generic”不提供任意固定光滑三维 CB 的单方向 conormal 横截性。不能借该组合替换本题的单平面族。 |

另用 distorted plane waves／nodal domains 词汇查到 Ingremeau 的两波与度量扰动结果；仅筛读出版页面的 Theorem 1 范围，未展开其证明或把它用作前件。它涉及曲率／动力学及高频假设，未支付本题边界复值横截性。点源重建与 Herglotz 稠密性来源同样不能把方向参数扩大成自由入射控制。没有作“全球不存在该定理”或新颖性声明。

**本题应分开的量词。** 记
\[
\mathcal G_{D,k}=\{d\in\mathbb S^2:q_D(\cdot;d,k)\pitchfork0\}.
\]

| 命题 | 准确状态与逻辑关系 |
|---|---|
| 对每个固定 \(k,d\)，每个 CB 环境同位类内，横截的形状开且稠密 | **已接受 9c6765dbbdd8695f。** 参数是形状；旧 AUTHOR_UNVERIFIED 载荷页眉不改变其已接受身份。 |
| 对每个固定 \(D,k\)，\(\mathcal G_{D,k}\) 残余／开稠密／全测 | 本任务的未决候选。形状泛型性不允许交换成“每个形状的方向纤维泛型”。 |
| 对所有 \(D,k,d\)，\(q_D\pitchfork0\) | 比上述候选更强的普遍断言；本轮没有证明它，方向泛型也不需要它。 |
| 每对固定 \(D\ne B\)，匹配方向集合为零测 | 即使另有证明，也不足以控制 \(\bigcup_{B\ne D}\{d:F_B(\cdot;d,k)=F_D(\cdot;d,k)\}\)：竞争体不可数。 |
| 对固定 \(D,k\) 的每个好方向 \(d\)，排除**全部**同方向匹配的 X 竞争体 | 这是候选若成立后的正确消费者；好方向集合不依赖竞争体 \(B\)。两种严格 N 仍在。 |

最后一行按已接受 9c 证明 Part IV 与 e069ec44db95bf21 的入口：X 匹配强制原 \(q_D\) 在实际暴露嵌入圈上为零；横截零在紧二维完整墙上只产生有限点。这只比较同一个 \(d\) 的单位平面数据。原目标是先给定任意 \(k,d\) 再允许全部障碍；即使证明第二行，也不能把预给 \(d\) 宣称落在 \(\mathcal G_{D,k}\)，更不能同时旋转障碍和方向来改变这个事实。

残余与全测一般不是同义词。此处 \(\mathcal G_{D,k}\) 因紧墙上的 \(C^1\) 稳定性总是开集；若证明其残余，便得到开稠密，但仍不自动全测。下面的联合秩条件会同时给出三种结论。

**完整实际算子与两个角导数。** 以下公式是助手推导，不是新 fact。固定一个完整合法 \(D\) 及 \(k>0\)，省略 \(k\)。令 \(\nu\) 从材料指向外域；\(\mathcal P_D\) 是完整出射 Dirichlet 解算子，\(\Lambda_D=\partial_\nu\mathcal P_D\)，不通过可在内共振失效的单层逆定义。对每个方向，
\[
p_d(x)=e^{ikd\cdot x},\qquad
U_d=p_d-\mathcal P_D(p_d|_\Gamma),\qquad
q_d=\partial_\nu p_d-\Lambda_D(p_d|_\Gamma).
\tag{1}
\]
固定完整外逆作用于平面的解析参数族，给出 \(d\mapsto q_d\) 在每个有限 \(C^m(\Gamma)\) 范数中实解析；墙变量仅需光滑，不假定墙为解析。此正则性可直接由 (1) 和固定域边界正则性核对，不必把介质论文的定理直接充作 conormal 定理。

对 \(b\in T_d\mathbb S^2=d^\perp\)，令 \(M_b f(x)=(b\cdot x)f(x)\)。角切向量给出的真实导数为
\[
r_b:=D_d q_d[b]
 =\partial_\nu(ikM_b p_d)-\Lambda_D(ikM_b p_d)
 =ik\{(b\cdot\nu)p_d+M_bq_d-[\Lambda_D,M_b]p_d\}.
\tag{2}
\]
这里 \([\Lambda,M_b]=\Lambda M_b-M_b\Lambda\)。在实际零点 \(q_d(y)=0\)，
\[
r_b(y)=ik\{(b\cdot\nu(y))p_d(y)-[\Lambda_D,M_b]p_d(y)\}.
\tag{3}
\]
不能丢掉 commutator；保留它才是整个原墙对 \(ik(b\cdot x)p_d\) 的响应。该多项式平面只是固定障碍解族的数学导数，不是额外给定的数据。没有在任何位置对假设的 \(F_D=F_B\) 求角导数。

令任务的联合映射为
\[
Q(d,y)=q_d(y),\qquad
D Q_{(d,y)}(b,v)=r_b(y)+D_\Gamma q_d(y)[v].
\tag{4}
\]
选两个实角切向基 \(b_1,b_2\) 和两个实壁切向基 \(v_1,v_2\)。所需联合秩是四个复数
\[
r_{b_1},\ r_{b_2},\ D_\Gamma q_d[v_1],\ D_\Gamma q_d[v_2]
\tag{5}
\]
的实张成等于 \(\mathbb C\)。等价地，其中至少一个二元行列式 \(\operatorname{Im}(\bar z_i z_j)\) 不为零。仅两个角列满秩是充分条件，**不是联合满秩的必要条件**：原壁切向导数也须计入。

**Poisson 的准确正面输入及未付箭头。** 使用 9c 已接受 proof Part I §§2–3 中完整构造，令
\[
P_y(x)=\partial_{\nu_y}G_D(x,y),\qquad
P_y(R\omega)=\frac{e^{ikR}}{4\pi R}\mathsf A_y(\omega)+O(R^{-2}).
\]
transpose reciprocity（不取共轭）与完整外逆给
\[
\boxed{\mathsf A_y(\omega)=q_D(y;-\omega,k).}
\tag{6}
\]
因此任务的角导数正是这个**实际点 Poisson 远场**的角导数；其点源奇性不是自由设计的辐射函数。9c 同一部分还给出，若 \(K\) 为 \(\Lambda_D\) 关于物理面积的核，
\[
\operatorname{Im}_{\rm entry}K(y,z)
 =\frac{k}{16\pi^2}\int_{\mathbb S^2}
       \overline{\mathsf A_y(\omega)}\mathsf A_z(\omega)\,d\omega,
\qquad
\operatorname{Im}_{\rm entry}K(y,y)>0.
\tag{7}
\]
严格正对角来自 C054 的点 Poisson 非零证明及 Rellich；不是仅由半正定性推出。由此对每个固定 \(y\)，\(d\mapsto q_d(y)\) 不恒为零。解析性便给
\[
\forall y\in\Gamma,\quad
\operatorname{area}_{\mathbb S^2}\{d:q_d(y)=0\}=0.
\tag{8}
\]
它甚至排除固定壁点在全部方向上静默，但不能排除零点随 \(d\) 移动。取所有壁点的不可数并，或应用 Fubini 到联合零集，都不给其方向投影零测。2c98210dc59fde04 的有限壁 jet 实张成／非平坦结论同样没有把最高阶降到一阶。

为明确保留完整原负载，用 edce6d1507222d53 part 1 的 outgoing Green pairing，令光滑壁迹趋于 \(\delta_y\)，得到原点 FF4 下
\[
\overline{q_d(y)}
 =\mathsf A_y(d)-i\frac{k}{8\pi^2}
       \int_{\mathbb S^2}\mathsf A_y(\omega)
                         \overline{F_D(\omega;d,k)}\,d\omega.
\tag{9}
\]
极限只在光滑远场核／光滑 \(q\) 上取，不向奇异点 Poisson 场直接套用有限能量公式。在 \(q_d(y)=0\) 时，(9) 仍有完整散射积分；不能把它删掉来声称反向值或角导数为零。对固定 \(D\) 的数学解族微分 (9) 也会保留 \(D_dF_D[b]\) 的整个积分；它没有提供 \(D_dF_B[b]\) 与之相等。

所缺的正是：在 (6) 的实际零点，至少一个 (5) 的实二元行列式非零，或者对其共同退化集合的投影取得控制。全角 \(L^2\) 质量、有限角 jet 非平坦、任意 Herglotz 密度的求解／分离性，都不蕴含这一点。也没有从一阶秩不足推断物理命题不成立；一般解析函数的临界零只用于检查这种推理跳跃，未作为物理例子。

**与 9c 的精确接口：角变化只覆盖刚体旋转的两个方向。** 取
\[
A_b=b d^T-d b^T,\quad X_b(x)=A_bx,\quad h_b=X_b\cdot\nu.
\]
因 \(A_bd=b\)、\(X_bp_d=-ik(b\cdot x)p_d\)，完整解的恒等式为
\[
D_dU_d[b]=-X_bU_d+\mathcal P_D(h_bq_d).
\tag{10}
\]
右边有正确入射、零整壁迹及出射散射修正，故由自身完整外域唯一性识别。令 \(H=\operatorname{div}_\Gamma\nu\)，取实际法向迹得到
\[
r_b=-X_{b,T}\cdot\nabla_\Gamma q_d+Hh_bq_d+\Lambda_D(h_bq_d).
\tag{11}
\]
特别在 \(q_d(y)=0\) 时，联合像恰为
\[
\operatorname{span}_{\mathbb R}
\bigl\{\nabla_\Gamma q_d(y),\ [\Lambda_D(h_{b_1}q_d)](y),
                           [\Lambda_D(h_{b_2}q_d)](y)\bigr\}.
\tag{12}
\]
式中 \(\nabla_\Gamma q\) 表示两个实切向列。9c 的秩证明允许求值点任意小邻域内、避开该点支撑的任意实 \(h\)；通过这种局部化使用 DtN 的奇实部与平滑虚部。这里 \(h_b\) 来自两个特定刚体旋转，不能独立局部化。一个在线性大空间满射的映射，不必在这两个速度上满射。

平面相位／幅度也不能补秩：\(q\mapsto e^{i\alpha}q\) 在零点的 \(\alpha\) 导数为零。整体平移障碍并作 material pullback 只乘 \(e^{ikd\cdot a}\)，在零点同样不给新列。把这些参数计入，不能伪造两个有效独立控制。

**Sard 步骤真正需要什么。** 若能对这个固定 \(D,k\) 证明
\[
\operatorname{rank}_{\mathbb R}DQ(d,y)=2
\quad\hbox{whenever }Q(d,y)=0,
\tag{J}
\]
那么 \(Z=Q^{-1}(0)\) 是紧二维光滑流形。投影 \(\pi:Z\to\mathbb S^2\) 的正则值恰是 \(q_d\pitchfork0\) 的方向。有限维 Sard 给坏方向零测；紧性与 \(C^1\) 稳定性给坏集闭，从而好集开稠密、残余且全测。这一步不需要任何对手 \(B\)，所以后接消费者可保持 \(\forall B\)。

(J) 是方便但偏强的充分条件，不是泛型方向命题本身。更准确地分解
\[
Z_{\rm reg}=\{Q=0,\ \operatorname{rank}DQ=2\},\qquad
Z_{\rm sing}=\{Q=0,\ \operatorname{rank}DQ<2\}.
\tag{13}
\]
对 \(\pi|_{Z_{\rm reg}}\)，Sard 已控制其临界值。每个 \(Z_{\rm sing}\) 点的壁微分也必不满秩，因此
\[
\mathbb S^2\setminus\mathcal G_{D,k}
 =\operatorname{CritVal}(\pi|_{Z_{\rm reg}})
     \ \cup\ \pi(Z_{\rm sing}).
\tag{14}
\]
于是**全测候选的剩余问题恰是 \(\pi(Z_{\rm sing})\) 是否零测**。正则部分的临界值也为第一纲：将其临界集作可数紧集耗尽，每个像由 Sard 为零测紧集，因而无内点。\(Z_{\rm sing}\) 为紧集，故其投影闭；残余候选的剩余问题相应是该投影是否无内点（此时等价于第一纲）。一般 \(C^\infty\) 墙并未使整个 \((d,y)\) 映射实解析；不能无前提套用解析分层。即使另限解析墙，奇异层可能投影出开集，仍须物理维数／秩输入。现有 Poisson 论证没有支付这一步。

**球体给出的真实对称性检验。** 这是物理公式的条件归约，不是本轮已经找出的零点。取合法固定球 \(D=B_a(0)\)，\(z=ka>0\)、\(t=d\cdot y/a\)。定义完整级数
\[
\mathcal B_z(t)=-\frac{i}{z^2}
  \sum_{\ell=0}^{\infty}(2\ell+1)i^\ell
          \frac{P_\ell(t)}{h_\ell^{(1)}(z)},\qquad -1\le t\le1,
\tag{15}
\]
则
\[
q_D(y;d,k)=k\mathcal B_z(d\cdot y/a).
\tag{16}
\]
这是 Serranho Remark 5 的公式改写为 \(t=d\cdot y/a\)；其文取 \(d=-e_3\)，故写 \((-i)^\ell P_\ell(\cos\theta)\)。这里明确 \(h_\ell^{(1)}=j_\ell+i y_\ell\) 为出射球 Hankel 函数。由完整球解径向微分及
\(j_\ell(h_\ell^{(1)})'-j_\ell'h_\ell^{(1)}=i/z^2\)
也直接核得 (15) 的符号。没有截断模态、删掉共振频率或改变入射系数。

球体的 \(Q\) 通过单个实变量 \(t\) 因子化。因此在任何零点，\(\operatorname{rank}DQ\le1\)，在 \(t=\pm1\) 处甚至 \(dt=0\)，联合秩为零。等价地，球上 (12) 中所有 \(h_b\) 恒为零，角方向不增加壁微分的像。

若某 \(z_0>0\) 有 \(\mathcal B_{z_0}(t_0)=0\)：

- \(-1<t_0<1\) 时，对**每个**方向 \(d\)，球面纬圈 \(d\cdot y/a=t_0\) 都是 conormal 零圈，切向微分至多实秩一。
- \(t_0=\pm1\) 时，对每个方向有一个相应极点零，壁微分为零。

两种情形都使这个固定球的 \(\mathcal G_{D,k}=\varnothing\)，从而反证“每个固定障碍均有泛型好方向”的候选，而不只是反证 (J)。对预先固定的任意 \(k\)，取 \(a=z_0/k\) 即可实现该尺度；没有增加频率测量。**本轮没有证明存在这样的 \((z_0,t_0)\)。** 也不能反过来把数值图或 \(h_\ell^{(1)}(z)\ne0\) 当成整个和式不为零。

这不冲突于已有全频参考球唯一性：唯一性不要求 conormal 横截。极点退化零甚至仍是有限零集，可以供较弱的 X 消费者使用。检索中还读到已接受 c9b870abbc056ca4 的完整 statement：它复用 C139 的完整球解／共同 germ 法则来证明强解析邻域的完整纤维结论，并没有在所读 statement 中断言 (15) 处处不为零。这里不重审该整包，也不重派参考球唯一性。

**频率仅作另一个数学参数时。** 对 \(\widehat Q(k,d,y)=q_D(y;d,k)\)，不能把 \(\partial_k\Lambda_{D,k}\) 删去。在零点，准确的新增列是
\[
\partial_kq_D(y;d,k)
 =i(d\cdot\nu)p_d-i[\Lambda_{D,k},M_d]p_d
                         -(\partial_k\Lambda_{D,k})p_d,
\tag{17}
\]
均在 \(y\) 取值。全式还含 \(iM_dq_D\)，于零点才消失。对应总场导数满足
\((\Delta+k^2)\partial_kU=-2kU\)，其散射部分遵循微分后的辐射条件；它不是普通同频齐次出射场。因此两个角列退化时，新增频率列是否补秩仍是问题。

即使以后证明 \(\widehat Q\pitchfork0\)，结论也只是 \((k,d)\) 参数空间中几乎处处的好实验。Fubini 给“几乎每个 \(k\) 的几乎每个 \(d\)”，不覆盖每个预给 \(k\)。球体上，\(\partial_t\mathcal B\) 与 \(\partial_z\mathcal B\) 可能共同有实秩二，而固定 \(z\) 的方向截面仍全部退化；这说明增加频率不能静默替换固定频率问题。

作为正面范围检查，固定 \(D\) 的零频 Dirichlet 外解 \(U_0\to1\) 有 \(\partial_\nu U_0>0\)（最大原理与 Hopf）。若用标准零频连续性在完整墙上控制 \(q_D(\cdot;d,k)\to\partial_\nu U_0\)，紧性给足够小 \(k\) 时对所有方向均无零。这个固定几何的低频机制并不支付任意给定正频率，也不是本轮新验证的全频引理；已知小尺寸／低频成果不另报为进展。

**唯一可选 worker-ready probe。** 独立输入是原物理球体的完整分离解 (15)，不是自由入射或一般解析函数。问题为：判断其真实零集
\[
\{(z,t):z>0,\ -1\le t\le1,\ \mathcal B_z(t)=0\}
\tag{18}
\]
是否存在可严格证实的点，或是否有保留全模态的无零机制。首轮应核全级数／尾项的解析控制，再检验一个有理论动机的尺度范围；不能以有限部分和、图形或“通常非零”作结论。若只能付低频而高频／中频仍无独立输入，应按准确范围返回，不再把一般方向秩作为待证尾句。优先用解析推理；本次任务不授权计算或新 actor。

此 probe 的用途有限但直接：一个严格原平面球体零点会否定本次辅助泛型命题；一个无零定理只移除该对称性障碍，仍不能证明任意固定 CB 的 (14)。它不寻找原题相等远场反例，不改 C/U 分配，也不是新的 standing allocation。除此之外，没有发现可直接交给 worker 的一般固定障碍方向秩输入；不建议仅派“证明 (J)”或“证明奇异投影零测”。

**实际阅读、检索和写入账本。**

- 任务、固定 PROBLEM、GUIDANCE 的当前／限制段及 C073-D 完整恢复卡已读；OPERATOR 读取当前指令与语言偏好，未把其长历史截断输出称为全文。task_packet 的 RESEARCH_REVIEW／SOURCE_MAP 仅读相关入口，未据此新调用历史命题。
- `fact_get` 直接读完整 9c6765dbbdd8695f、2c98210dc59fde04、edce6d1507222d53 statements。9c proof 仅实读 Part I §§2–3、Part IV、附录中 C054 §§1–2；未称读完 146436 字符的整份 proof。前三个事实仅在上文准确范围使用；c9b statement 是后来去重搜索的额外实读，不是此次新成果。
- GM54010f97c9a75868 全文实读，保留“普遍角导数源包含会编码新增入射列相等”的限制；新公式只对单体数学解族微分。GMf8021d4e541e1e67 全文用于识别已有 Kirsch／IKS 源审计；未称本次重读 IKS。其它 GM 摘要仅作去重，不作证明前件。
- 复读 C054_FIXED_INCIDENT_SHAPE_RANK_SCOPE 的实际输入段，以及已有 X_actual_conormal_transversality_sources、N_fixed_plane_shape_transversality_sources 来源卡；PZ 上列指定原文后来直接补读。保留 C054 全角质量／加球真实控制的正面范围，没有迁移为固定原墙方向秩。
- 新下载 [1210.3194v1.pdf](../../literature/papers/1210.3194v1.pdf) 及一次提取文本，实读 §§1–3；当前 arXiv 只有 v1。PDF 内部印有 July 3, 2018，按实际字节记录，不把这个编译日期当作新的 arXiv 版本。SHA256 `91ce4d0cb4793a03bab25d689b4e6864ce9c1bfad91f118ba327158a8c3571ea`。
- 新下载 [Serranho 作者稿](../../literature/papers/Serranho_2007_hybrid_3D.pdf) 及一次提取文本，实读 §4 开头与 §4.1 的 (4.1)–(4.12)、Theorem 4.2／证明／后评，以及来源 [1] 书目；直接查看 p.8 图确认公式和假设。未读全篇算法／数值实验，也未读取其所引 1969 专著。SHA256 `d16d1aade34d4eb9561e2c697123ef6ce1774d2c2458e5a906e5d356cdacd3b7`。
- PZ 原文直接读 Theorem 3.1(c)、3.8 与 Claim 3.9 之后完整秩收尾；未重读其全篇。Cao 等原 v4 直接读上述 §8 段落，未读其 §§2–7 的全证明；当前 arXiv 仍为 v4。它们均只用于辨别已有定理的量词，不作本题新前件。
- 定理检索三类完整陈述分别针对固定障碍泛型方向 conormal 横截性、几乎所有方向单远场唯一性、固定障碍法向迹非退化零。服务有响应但主要返回不相干迹／介质／多测量结果。网页轮换检索 generic incidence、incident direction／regular value、normal derivative／zeros／non-vanishing、point-Poisson／far-field reciprocity、distorted plane wave／nodal 等词组；没有把弱检索命中记成文献不存在。出版页面核对两篇新下载论文书目；窄查未见所用结论的勘误，不声称穷尽。
- 输出限本札记、两篇来源短札记及公开论文资料。没有 fact_submit、GM／根记录修改、数学计算、新 actor／Goal、账户／模型改动、私有记忆、其它项目／C158 访问或对外发布。
