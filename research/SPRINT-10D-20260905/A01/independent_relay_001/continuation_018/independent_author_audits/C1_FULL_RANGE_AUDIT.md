# C018 complex-dipole full-tail reduction 独立作者级审查

状态：AUDIT_FINDING_ONLY。独立逐项推导，未调用 Rethlas、其他模型或代理；没有运行 PROBE 或把其数值当证明。原始单平面波完整唯一性目标仍 UNRESOLVED。审查对象是 sources/ 中逐字节保存的 REDUCTION.md、原 COUPLED_PHYSICAL_SYSTEM.md（重点 Section 5）和 PROBE.py。

结论：**没有发现 K 展开、因子 2、共轭、F_j、三对角符号或输出 m=0/m=2 重建的代数错误。** 原文并未证明无限尾系统有解。其“tails decay sufficiently”可以明确为下面的 Schwartz 序列空间；在这个空间中，余项趋零和真实出射重建可以严格补全。此补全仍不证明该系统存在这样的解。首次开放箭头是指定完整 F 是否在该 smooth range 中，而不是从数值稳定性跳到无限解。

## 1. 原 NEXT 确实是这个辅助物理基点的一阶条件

采用无量纲 k=1。令 s=(1−μ²)^(1/2)，μ=cosθ；q0=j1(r)s e^(iφ)。a,b 是 j1 的前两个正根。两个完整球面均满足 q0=0，散射部分零。正根简单：若 j1 与 j1′ 在正点同时为零，其常微分方程唯一性使 j1 恒零，矛盾。因此 c_a=j1′(a)、c_b=j1′(b) 均为非零实数，外法向导数分别为 c_r s e^(iφ)。关键极点 s=0 全部保留。

真实一阶入射为 dot p=p−q0，其中 p=exp(irμ)，不是把 q0 称为原始入射。设总场导数的 m=0、m=2 部分是 w0(r,μ)+e^(2iφ)w2(r,μ)。边界形导数为 W=−v_r c_r s e^(iφ)，v_r 实，故在每一墙上必须有

    w2(r,μ)=conjugate(w0(r,μ)).

这来自 v_r 的 ±1 Fourier 系数互为共轭；同一墙的 c_r 是实数，在这一关系内抵消。两墙各有自己的实速度，没有条件要求两速度相同，故此处确实不应出现 c_b/c_a。

一个完整光滑 m=2 球面函数的角幅度恰为 (1−μ²)g(μ)，g∈C∞([-1,1])。因此内墙 w0(a)=f、w2(a)=bar f 的必要极点条件为 f=(1−μ²)g。一般速度的其余 Fourier 模式不会改变这对方程；反过来，若这对方程有解，可以仅保留对应速度的 ±1 模式构造一阶解。−q0 的 m=1 入射项在两墙迹为零，可以直接保留，不需额外出射项。

记 t_l=h_l^(1)(b)/h_l^(1)(a)，T_m 在 P_l^m 上乘 t_l。h_l^(1)(a) 在正实 a 不零，因为 j_l,y_l 不能由 Wronskian 同时为零。内墙值 f 给出外墙

    w0(b)=p_b+T0(f−p_a),
    w2(b)=T2 bar f.

外墙实速度条件等价于

    (T2−bar T0)bar f=bar p_b−bar T0 bar p_a.

bar T0 只共轭乘子，不共轭输入。这里没有变更 NEXT 的共轭约定。

## 2. K 与 smooth class 的精确含义

以下 C∞([-1,1]) 指在闭区间全阶光滑，等价于可光滑延拓到稍大区间；对应球面上 smooth axisymmetric 函数。设 K=(1−μ²)∂μ²。Condon–Shortley 约定给 P_l²=(1−μ²)P_l″，所以 KP_l=P_l²；T2K=KT0 在 smooth series 上成立。

f=(1−μ²)g 当且仅当 f=Kh 对某 h∈C∞([-1,1])：取 h″=g，积分两次即可。h 的自由度正好是 span{1,μ}。令 G=bar h，则 bar f=KG，而 NEXT 正好变为

    (KT0−bar T0 K)G=rhs.

Legendre 方程给 KP_l=2μP_l′−l(l+1)P_l。用

    μP_l′=lP_l+Σ_(j<l,同奇偶)(2j+1)P_j

得

    KP_l=−l(l−1)P_l+2Σ_(j<l,同奇偶)(2j+1)P_j.

该 μP_l′ 恒等式可由 P_l′=Σ_(m<l,奇偶相反)(2m+1)P_m 与三项乘 μ 公式直接合并：每个内部 j<l 恰有两邻项，贡献 2j+1；顶项只贡献 l。l=0、1 的 K 均为零。l=2 给 2P0−2P2，l=3 给 6P1−6P3，因子 2 正确。

对未归一化展开 G=ΣG_lP_l，G smooth 等价于系数快速衰减：每个整数 N≥0 有 sup_l(1+l)^N|G_l|<∞。从 smooth 到 rapid 可反复用球面 Laplace 的自伴性；反向可用每个固定阶导数的 Legendre 多项式界。故以上求和、交换乘子和 K 均合法，不需截断。

## 3. 共轭平面右端和 F_j

写 t_j=R_j+iI_j，h_j(a)=j_j(a)+iy_j(a)。由 h_j(b)=t_jh_j(a) 的实部得

    j_j(b)−bar t_j j_j(a)=−I_j y_j(a)+iI_j j_j(a)=iI_jh_j(a).

bar p_r 的完整 Legendre 系数是 (2j+1)(−i)^j j_j(r)。因此 rhs 的第 j 系数为 i(2j+1)(−i)^j I_jh_j(a)。左端对角项是

    −j(j−1)(t_j−bar t_j)G_j=−2ij(j−1)I_jG_j,

非对角项为 2(2j+1)Σ_(l≥j+2,同奇偶)(t_l−bar t_j)G_l。除以 2(2j+1) 后恰为

    E_j := Σ_(l≥j+2,同奇偶)(t_l−bar t_j)G_l − i c_j I_j G_j = F_j,
    c_j=j(j−1)/(2j+1),
    F_j=(i/2)(−i)^j I_jh_j(a).

没有缺失 (2j+1)、复共轭或半因子。j1(a)=j1(b)=0 使 I_1=F_1=0，与低模式自由度兼容；无需除以 I_1。

## 4. 尾差分和反向等价性的完整空间条件

取 H_j=Σ_(l≥j,同奇偶)G_l。G_j=H_j−H_(j+2)。直接计算 E_j−E_(j+2) 得

    −i c_j I_j H_j
    +[t_(j+2)−bar t_j+i c_jI_j+i c_(j+2)I_(j+2)]H_(j+2)
    −i[2+c_(j+2)]I_(j+2)H_(j+4)
      =F_j−F_(j+2).

特别检查最后一项：两个剩余尾的差产生 bar t_(j+2)−t_(j+2)=−2iI_(j+2)，再加 −ic_(j+2)I_(j+2)，所以是负号与 2+c，而不是 2−c。

精确的尾空间可取

    S_tail={H=(H_j)_(j≥2): 每个 N≥0，sup_(j≥2)(1+j)^N|H_j|<∞}.

smooth G 的奇偶尾必在 S_tail。反之，取 H∈S_tail，定义 G_j=H_j−H_(j+2)（j≥2），并任取 G0,G1。望远镜求和、H_j→0 保证 H_j 正是 G 的尾（j≥2），G 仍 rapid。H0,H1 可按所选 G0,G1 补齐；c0=c1=0 使它们不影响系统。

设 R_j=E_j−F_j。三对角系统仅说 R_j=R_(j+2)，**形式解单凭这一点不能推出 NEXT**。但对上述 S_tail，R_j→0 自动成立。理由如下：t_j 有界（下一节甚至给 |t_j|≤a/b）；F_j→0，因为 F_j=(1/2)(−i)^j[j_j(b)−bar t_jj_j(a)]，而平面波的 Legendre 系数 rapid。其余项由

    |Σ_(l≥j+2)(t_l−bar t_j)G_l|
       ≤ (sup_l|t_l|+|t_j|)Σ_(l≥j+2)|G_l|,
    |c_jI_jG_j|≤C(1+j)|G_j|

趋零。于是两奇偶残差常数都为零，得全部原行。REDUCTION 的反向条件本身没有错，但可用 S_tail 明确定义，避免误把某种仅有界或指数增长的递推解当作 smooth physical solution。

## 5. 输出重建、整个外域及 Sommerfeld

由 G 恢复 f=bar(KG)，其普通 Legendre 系数确为

    f_l=conjugate(−l(l−1)(H_l−H_(l+2))+2(2l+1)H_(l+2)).

这里 l=0、1 时第一项为零。为避免把“angular K”误当作用于带错误径向系数的场，完整公式必须写作

    w0(r,μ)=p_r(μ)+Σ_(l≥0)[f_l−(2l+1)i^l j_l(a)]
                            h_l(r)/h_l(a) P_l(μ),
    w2(r,μ)=Σ_(l≥2)G_l h_l(r)/h_l(a) P_l²(μ),
    W=w0+e^(2iφ)w2−q0.

第二行是对内墙系数为 G_l 的**辅助** m=0 出射展开施加角向 K；它不是对第一行实际 m=0 总场或其实际出射系数施加 K。按此读法，原 REDUCTION 说法正确但宜明确。m=2 场不能漏 e^(2iφ) 或 h_l(a) 分母。

rapid G 使 f_l rapid；平面波内墙系数也 rapid。以下标准的整数阶 Hankel 有限多项式恒等式直接给出所需径向界：

    |h_l(r)|² = r^(−2) Σ_(m=0)^l A_lm r^(−2m),
    A_lm=(l+m)!(2m)! / [(l−m)!(m!)² 4^m] >0.

它可将 h_l(r)=(-i)^(l+1)e^(ir)/r Σ_(s=0)^l i^s(l+s)!/[s!(l−s)!(2r)^s] 与其共轭相乘得到。于是 r≥a 时

    |h_l(r)/h_l(a)|≤a/r.

各 A_lm 随 l 增长，故 |h_(l−1)(a)|≤|h_l(a)|；结合 h_l′=h_(l−1)−(l+1)h_l/r，固定阶径向导数满足 C_(a,s)(1+l)^(2s)/r 的宽松统一界（有限低 l 可单独纳入常数）。角向 m=2 函数可写成 (ωx+iωy)²P_l″(ωz)，其固定阶 smooth 范数也是 l 的多项式。rapid 系数因此使全部所需导数在 r≥a 上一致收敛；球面极点亦包含在内。场在 r=a 外侧 C∞，在 r>a 解 Helmholtz。

每个径向项均出射。乘 r 的 (∂r−i) 项由上述导数界及 rapid 系数可求和支配；每一固定 l 项在无穷远趋零，用支配收敛即得 W−(p−q0) 的三维 Sommerfeld 条件，且对角变量一致。不需要假设有限多极子，也不要求 G 解析。

## 6. 两完整墙、实速度和整内部源条件

内墙 w0(a)=f、w2(a)=bar f。外墙由 NEXT 得 w2(b)=bar w0(b)。令 f_r=w0(r,·)，r=a,b。因为 w2(r) 是 smooth m=2 幅度，f_r=(1−μ²)g_r，g_r smooth。在每一墙

    W=f_r+e^(2iφ)bar f_r
     =2e^(iφ)Re(f_r e^(−iφ)),
    v_r=−2 Re(f_r e^(−iφ))/(c_r sinθ)
       =−(2/c_r)Re[(ωx−iωy)g_r(ωz)].

最终式是完整球面上的光滑实函数；它没有极点除零问题，并在两极为零。它满足整个墙面的 W+v_r∂νq0=0。c_a、c_b 可异号，原公式已经逐墙保留其符号。

若需要对接原 COUPLED_PHYSICAL_SYSTEM 的整个内部一阶再现，而非仅边界迹，可定义 ρ_r=∂νW 的外侧值。Green 表示对一个“dot p 整空间解加出射场”的解给出

    W=dot p−S_rρ_r−D_r(v_r q_r)  （外部），
    dot p=S_rρ_r+D_r(v_r q_r)     （整个球内），
    q_r=∂νq0，dot p=p−q0.

这里直接用完整场的 Green 表示，不能从内部 Dirichlet 迹唯一性推断（基点恰在共振）。它与物理密度乘 Jacobian 的一阶式一致：q0 在墙上恒零，故 ∂ν²q0+H_geom∂νq0=0；一般形导数的 v∂ν²q0+H_geom vq_r 两项抵消，余下为 ∂νW。两外域上的同一重建 W 又使两个出射远场相同。因此，若 smooth tail 解存在，得到的是有真实实速度和全部一阶源条件的形式第一变化；并非仅矩或某些墙片拟合。

此处使用标准 exterior Green representation、球谐展开和 Hankel 有限多项式恒等式。它们在本笔记用于说明重建的可完成性；没有声称完成原 nonlinear family 的存在证明或进行形式化编译。

## 7. 仍缺的严格输入与数值检查边界

PROBE 的三对角下/中/上系数与上述推导一致；它把 H 的有限截止尾设为零，且代码明确标记 tail_is_artificially_zero。高精度小原行残差并不是无限尾证书；有限 G 下未测试的高行仍有原完整 F_j。没有执行或重新评判其数值。

要证明真实解，至少须提供一套无限空间上的存在与估计论证，例如：准确高阶乘子界和行缩放；大 j 上对 S_tail 或明确更强空间的可逆尾估计；有限低模式与尾的精确 Schur 耦合及非零性；完整非截断右端的范围/范数控制。若通过截断极限，需足够强的一致估计，确保极限 rapid 并满足每个原行。也可用完全不同的存在方法；这些具体技术不是预设必经路线。

原文中央系数的主项 ρ^(j+1)(ρ²−1)，ρ=a/b<1，与固定实参 Hankel 大阶渐近一致。它没有提供全部定量余项常数和低阶可逆性，也没有声称已有这些证明。尤其 unscaled 系数趋零，所以“每个有限中间主元非零”没有给无限逆的连续性。

## 8. 准确通过范围

本次通过的是：在上述明确 smooth/rapid 类中，原辅助复偶极子 NEXT、K 交换子方程和奇偶三对角尾系统之间的代数等价；条件于这样的尾解，所列重建能给真实出射的一阶场、两个完整墙上的光滑实速度及整个内部一阶源关系。

没有证明指定 F 的 smooth tail 解存在；没有第二阶条件、实际非线性同远场路径、到达系数一平面波端点、一般非嵌套/多分支 C∞ 障碍排除或原始唯一性结论。上述判断是独立作者审查，不是 RETHLAS_VERIFIED。
