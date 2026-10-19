# C003 — 反射端点的原物理芽匹配，以及仍未消去的平面反射源值

RH_MODE=RETHLAS_ONLY；第三次聚焦子回合，不是新轮。activation=`CB2D-R009-20261019T044601Z-54288054`，T0=`2026-10-19T04:46:01.745453+00:00`，HARD_END=`2026-10-19T10:46:01.745453+00:00`。原 problem_id=`cb2d/CB2D-R001-20261016`；原 main/Goal 不变且未操作。requested gpt-6-astra/ultra；backend weights UNKNOWN。

这是独立研究/反攻击，不是对 A002/B002/MAIN002 的正式验收。以下新证明也未由另一位新非作者审查。C002 对 A001 的冻结范围、首报及其措辞澄清均保持原字节；C002 新增 C9 不因此升级。

**结果：D，CHECKPOINT。** 本次确实支付了候选中一段原先未支付的连接：匹配反射端点的 Riemann 积分，在每一条有限合法路径上给出原物理总场的同一芽，并可取所给正规有限层 collar 的物理内壁极限。不是仅给端点或提出继续计划。但所得总场值仍是旧 U=0；原平面反射校正留下下面明确的非局部源值、相对路径差和可能的周期。没有实际类排除，没有 I/S/T 宣称。

## 1. 原对象、全文依赖与本次准确问题

条件假设原严格嵌套等数据对 cl(D_-)⊂D_+；保持原 k>0、d、单位 p，两完整壁及实际 q_±。G=C\cl(D_-)，Ω=G×G*。U=p+s 为内障碍真实外场，真实环域 A=D_+\cl(D_-) 中 U 在两完整壁上为零。U_1=U，U_2=U#；这里 ε=1,2 是同一内场的两相，不是一般 X2 中两障碍的实际场 U_{D_1},U_{D_2}。只在物理对角 U_2=bar U_1。λ_1=λ=ik(d_1-id_2)/2，η_1=η=ik(d_1+id_2)/2；λ_2=−λ，η_2=−η，λ_εη_ε=−κ，κ=k²/4。P_ε(z,w)=exp(λ_εz+η_εw)。没有辅助入射散射。

原 S 是外壁零芽选择的正规化，z,w,R 在其上满足

\[
e^R=(z-a_0)(w-\bar a_0),\qquad U_1|_S=U_2|_S=0.
\]

真实反射 σ:S→S 满足 X_{σs}=(bar w_s,bar z_s)，R(σs)=bar R(s)，固定外壁物理卵形逐点。这里 σ 是原 S 上的反全纯 involution，不是物理域上的全局单值 Schwarz 映射。

本次全文新读：候选 INTERFACE_CANDIDATE_003；A002、B002 及 B001 全文；R004 四份 historical 原文；MAIN 的 ACTUAL_OVAL_COVARIANCE_002 全文；R002 M_GLOBAL_LOG_LIFT_004、INTERFACE_CHECK 与 R003 M_ANGULAR_ARRIVALS_001 全文。前两回合已全文读的完整产品源、N2b、固定 END 勘误、B 的局部延拓及准确 R1，按同上下文和一致 hash 复用。具体字节见 READ_LEDGER_003。

只用 M004 的既有 S/完整源/规范 log 接口及 R003 的真实反射接口，不重新声称验收其全部外部祖先或测度链。R004 的作用量常数、自动端点抵消、曲率链式法则和特征源面障碍都不是本次新发现。MAIN 单源矩极限也不是已审的源排除。

取外壁正规物理点 s0，固定有限分段光滑 α:s0→s，避开 dz、dw 的离散临界点。其紧像留在原 Ω；这由先在 S 选路径再绕开离散点支付，不是假设任意投影路径可提升。写 α_z、α_w 为其坐标路径。按行走顺序

\[
\delta_\alpha=(\sigma\alpha)^{-1}*\alpha:\sigma(s)\longrightarrow s.
\tag{1}
\]

没有插入 γ，没有令两端点属于同一个全局图，没有使用 proper 或全局有限支数。候选新增信息是 σ(s) 这个真实起端点，不是任选的局部逆根。

## 2. 关键区分：原总场的 Riemann 一形式在完整源覆盖上闭合

固定评价点 X=(Z,W)，对源无关的运输变量 (z,w) 记

\[
J_X(z,w)=J((Z-z)(W-w)),\quad J(t)=\sum_{m\ge0}\frac{(-\kappa t)^m}{(m!)^2}.
\]

以下 U_ε 是**完整**源场在总对数覆盖上的全纯函数：

\[
U_\epsilon=P_\epsilon-\int_{\Gamma_-}
\left[E_\epsilon(t_a)-\frac{J(t_a)}{4\pi}\ell_a\right]f_{\epsilon,-}(a)ds_a,
\quad t_a=(z-a)(w-\bar a),
\]
\[
\ell_a=R+l_a(z)+l_a^*(w),\quad f_{1,-}=q_-,\ f_{2,-}=\bar q_-,\quad E_2=E_1-iJ/2.
\tag{2}
\]

全部正则 E、Ec 和源比值 log 均保留。特别 E 单独有强迫，故下式的齐次 PDE 不能只用 log 部分证明。完整核使 U_{ε,zw}=−κU_ε，J_{X,zw}=−κJ_X。

定义运输一形式

\[
\omega_{\epsilon,X}=J_X U_{\epsilon,z}\,dz
+U_\epsilon\,\partial_wJ_X\,dw
=J_X U_{\epsilon,z}\,dz-U_\epsilon(Z-z)J'((Z-z)(W-w))\,dw.
\tag{3}
\]

直接外微分，所有交叉一阶项相消：

\[
d\omega_{\epsilon,X}
=(U_\epsilon J_{X,zw}-J_XU_{\epsilon,zw})dz\wedge dw=0.
\tag{4}
\]

这是在完整源总 log 覆盖上成立的闭形式。未宣称它在那里全局恰当。在 S 上 U_ε=0，故它的拉回恰为 J_X a_ε dz，a_ε=U_{ε,z} 为原 ambient 导数，不是 F_{ε,z}。

## 3. 参数依赖的端点与齐次性：没有把固定路径微分套到移动路径

在 s 附近用 z 作坐标，取终点截面 s_f(Z)，z(s_f)=Z。在 σs 附近用 w 作坐标，取起点截面 s_i(W)，w(s_i)=W。两截面分别落在其真实局部分支上，不要求它们是同一 φ 的逆。

把 δ_α 两端接上这两个小图内的短路径，得到 δ_{Z,W}:s_i(W)→s_f(Z)。对相邻选择只用 S 小盘内的同伦，固定中段保留。定义

\[
H_{\alpha,\epsilon}(Z,W)=\int_{\delta_{Z,W}}J_X a_\epsilon\,dz.
\tag{5}
\]

固定中段积分在评价变量中整；端点小盘内用 holomorphic primitive 与解析端点，给局部联合全纯。对固定参数 X，拉回 S 的 holomorphic 1-form 局部闭，故求端点导数只出现实际两端项。准确公式为

\[
H_Z=a_f+\int_\delta a_\epsilon(W-w)J'_X\,dz,
\]
\[
H_W=-a_i\frac{dz_i}{dW}+\int_\delta a_\epsilon(Z-z)J'_X\,dz.
\tag{6}
\]

这里 J'_X=J'((Z-z)(W-w))。再对第一式求 W 导数时，下端点项含 W−w_i=0，上端点 a_f 不依赖 W；J_{X,ZW}=−κJ_X。所以

\[
H_{ZW}=-\kappa H.
\tag{7}
\]

这支付局部齐次性，但单凭 (7) 尚不能识别原物理芽。识别由下一节的环境路径和**实际 log**完成。

## 4. 矩形化实际路径，支付原物理芽而不擦除周期

### 4.1 环境同伦是实际可构造的

对固定 Z,W，把 δ 的产品投影写为 (z(u),w(u))，u∈[0,1]，起点 (z_i,W)，终点 (Z,w_f)。在 Ω 中比较：

- δ 的同步路径 u↦(z(u),w(u))；
- β 的分段路径：先沿同一个 z(u) 在 w=W 上行走，再沿同一个 w(u) 在 z=Z 上行走。

映射 (u,v)↦(z(u),w(v)) 将整个参数方形送入 Ω，因为每个坐标始终在其真实源外域。方形中对角线与底边加右边之间的同伦给 δ 与 β 的固定端点同伦。方形单连通，其非零乘积有与实际起点 R 相符的 log lift。因此同伦提升到完整源覆盖，起终点的实际层不变。无坐标 proper、无全局图、无无周期前提。

(4) 给积分相等。沿 β 的水平段 w=W，有 J_X=1，积分是 U_ε(Z,W)−U_ε(z_i,W)；沿竖直段 z=Z，有 ∂_wJ_X=0，积分为零。起点在原 S 上，U_ε(z_i,W)=0，故

\[
H_{\alpha,\epsilon}(Z,W)=U_\epsilon(Z,W)
\quad\text{在 β 所确定的实际目标 log 芽上。}
\tag{8}
\]

### 4.2 β 的中间目标 log 恰为物理分支

现在取中心 X=(z(s),bar z(s))。记 z0=z(s0)、R0=log|z0−a0|²，

\[
A_z=\int_\alpha\frac{dz}{z-a_0},\qquad
A_w=\int_\alpha\frac{dw}{w-\bar a_0}.
\]

这些积分保留所有实际单坐标绕行，不先约化成模 2πi 的值。R(s)=R0+A_z+A_w，R(σs)=R0+bar A_z+bar A_w。

δ 的 z 投影是 (bar α_w)^{-1}*α_z，所以 β 水平段的 log 增量为 A_z−bar A_w。中间点的实际总 log 为

\[
R_X=R(\sigma s)+A_z-\overline{A_w}
=R0+A_z+\overline{A_z}
=\log|z(s)-a_0|^2.
\tag{9}
\]

这里最后等号由 Re A_z 的实际端点模长变化，虚部整圈恰与共轭项抵消，绝非把整数选为零。再走 β 的竖直段，其增量 A_w−bar A_z，恢复 R(s)，同样核对实际终点。

每个源的 ell_a 还包含单值规范 l_a,l_a*；在该物理点它们之和是原真实 log 比值。因此 (9) 识别所有完整源 log，不只识别 exp R。两相使用同一个实际 R，原 U_2 的物理共轭也准确恢复。

由 (8)–(9)，在 X 附近的一个小产品域内，目标 log 与原物理分支在中心同值，二者的差为局部常整数倍 2πi，故整个小域相同。结论是**芽相同**：

\[
\boxed{H_{\alpha,\epsilon}(Z,W)=U_{\epsilon,phys}(Z,W)
\text{ near }(z(s),\bar z(s)).}
\tag{10}
\]

沿 α 的每个缩短前缀重复构造，端点截面和短路径在重合盘连续/解析相接。因每个中心都已识别物理芽，沿 z(α) 的继续确为原物理继续，不靠“投影仍在流体”一句代替芽匹配。不同 α 到同一 s 所给 H 也相同；甚至不同 s 只要其 z 相同，各自 (10) 都给同一原物理芽。这不使一般 S 周期为零。

### 4.3 一般周期的保留

已有 A002 的实际外壁闭圈检验仍原样成立：

\[
\oint_\gamma J_Xa_\epsilon dz
=\frac i2\int_{\Gamma_+}J_X(a,\bar a)f_{\epsilon,+}(a)ds_a
=\frac i2B_{+,\epsilon}(X).
\tag{11}
\]

它一般不是零。这里第二张**完整真实壁**进入，a dz=if_{ε,+}ds/2 来自原 Cauchy 数据。原反射匹配差 δ_{α'}−δ_α 的周期消失，是 (8)–(10) 对这一特殊差的结论，不能提升成任意闭圈可填充或任意 period 为零。γ 没有被插入本次 δ。

## 5. 真实源面极限：总场部分只重得旧 U=0，端点密度不消失

取给定有限层正规 Δ≠0 collar 的紧子弧，s_b 的边界坐标为 (b(t),c(t))，b∈Γ_-，c∈G_-*。在已支付的解析延拓图中进一步缩至 φ'≠0 的子弧；φ 非常数，其临界点离散，本段不顺便处理这些点。用一条固定内部路径接到 collar，再以短横向路径趋边；σ 路径同时趋反射源面。原完整一侧迹及该 collar 已支付的局部解析继续给 a_ε 有界连续迹；若展开源导数，横向源积分最多 O(1+|log dist|)，沿固定有限端段可积。J 及其固定阶导数在这段紧评价/运输集上一致有界。

于是 (5) 可按此有限实际路径取极限；不要求所有到达路径或层具有共同界。物理点 z(s) 由 G 趋 b，(10) 和原真实 Dirichlet 迹给

\[
\boxed{\int_{\delta_b}J_{(b,\bar b)}a_\epsilon dz
=U_{\epsilon,phys}(b,\bar b)=0.}
\tag{12}
\]

该结论不限 bar c∈A；另一坐标只需原 c∈G_-*。这支付的是 A002 所缺的**这一分支上的物理内壁评价**，不是内壁全局单值 H² 延拓。

现在保留原 END 历史：

\[
F_{\epsilon,t}=\mathcal X_{0,\epsilon}-\frac i2\int_t^T J_s f_{\epsilon,-}(s)ds
+\frac{i\nu}{2}B_\epsilon,
\quad
a_\epsilon(s_b)=F_{\epsilon,z}+\frac{i f_{\epsilon,-}}{2\tau}.
\tag{13}
\]

T、ν、两相及全部远弧不变。σ(s_b) 的 ambient 导数为 a_1(σs_b)=overline(U_{2,w}(s_b))。沿边界图 c=φ(b)，

\[
\frac{dz_i}{dW}=\overline{\phi'(b)},\qquad
-a_1(\sigma s_b)\frac{dz_i}{dW}=\overline{a_2(s_b)}.
\]

把物理 Cauchy 值 U_{1,z}=iq_-/(2τ)、U_{1,w}=−iq_-/(2bar τ) 代入 (6)，逐项得到

\[
\int_{\delta_b}a_1(\bar b-w)J'_X dz=-F_{1,z},\qquad
\int_{\delta_b}a_1(b-z)J'_X dz=-\overline{F_{2,z}}.
\tag{14}
\]

两相互换给另一行。这里恰是 (13) 的 +if/(2τ) 与反射端点 −if/(2bar τ) 支付物理导数，不能用 F_z 取代 a。

例如沿 t 对 (12) 求导，两端的 a dz 项之差为

\[
a_1(s_b)\tau-a_1(\sigma s_b)\overline{c'}
=\tau F_{1,z}+\bar\tau\overline{F_{2,z}},
\]

因为两端各自的 +iq_-/2 恰抵消。其余参数导数是

\[
\int_{\delta_b}a_1[\tau(\bar b-w)+\bar\tau(b-z)]J'_Xdz,
\]

由 (14) 正好补回。这是本 Riemann 核的完整端点运算，不是 q=0，也不算新排除。它与 R004 已算的另一个作用量一形式不同，但同样不能把自动导数抵消登记为 I。

## 6. 原平面的准确非局部反射：候选公式成立，但差形式不环境闭合

设 θ_ε=P_ε(η_εdw−λ_εdz)，r_{ε,X}=J_Xθ_ε。普通原平面的 Riemann 形式是

\[
\omega_{P_\epsilon,X}=\lambda_\epsilon P_\epsilon J_Xdz
-P_\epsilon(Z-z)J'_Xdw.
\tag{15}
\]

它由 (4) 同一计算闭合，且在整个 C² 上整，因此可由方形同伦/直线路径构造全局 primitive。只对这个形式使用环境路径无关。

A002 的数学平面反射 Cauchy 数据为沿图 g=P_ε，a dz=η_εP_εdw。以起端点 w_i=W 的 Cauchy 公式逐项相减，(15) 的积分给 P_ε(Z,W)−P_ε(s_i)，得到候选原式：

\[
\boxed{\mathcal R_{\alpha,\epsilon}P_\epsilon(X)
=P_\epsilon(X)+D_{\alpha,\epsilon}(X),\qquad
D_{\alpha,\epsilon}(X)=\int_{\delta_{Z,W}}J_XP_\epsilon(\eta_\epsilon dw-\lambda_\epsilon dz).}
\tag{16}
\]

这不是预设某个反射解存在，而是参数积分给出的局部解。把 θ_ε 在每个 S 图写为 v_ε dz，其 v_ε=P_ε(η_εφ'−λ_ε)。同 (6)–(7)，D_{ZW}=−κD，故 (16) 齐次，并在初始外壁小管等于 A002 的 Cauchy 校正芽。沿 z(α) 的有限图链，端点截面/路径的小盘重合使这些局部解继续同一个起始校正芽。但没有证明它对任意物理路径都可继续或路径无关。

与 (15) 不同，直接算得

\[
\boxed{dr_{\epsilon,X}
=P_\epsilon\{-2\kappa J_X-[\eta_\epsilon(W-w)+\lambda_\epsilon(Z-z)]J'_X\}\,dz\wedge dw.}
\tag{17}
\]

它一般非零，尤其 z=Z,w=W 时系数为 −2κP_ε(X)≠0。故不得把 (15) 的 exactness 迁移到反射差形式。r 在 S 上仍是 holomorphic 1-form，局部闭；这是完全不同的维数结论。

还可在 §4 的同一个参数三角形 0≤v≤u≤1 上直接记录未消项。β 为底边加右边，δ 为对角线，Stokes 给 ∫βr−∫δr=∫triangle dr。由于 β 两段都 J=1，

\[
\boxed{\mathcal R_\alpha P(X)
=P(s_i)+P(s_f)-P(X)-\int_{0\le v\le u\le1}(z(u),w(v))^*dr_X.}
\tag{18}
\]

(17) 给这项的完整具体 integrand；路径不是任意替换成直线，产品三角形始终留在真实源外域。这是一个非零体二形式债项，不因 S 的两个零值而消失；U|S=0 也不是 P|S=0。

## 7. 周期与不同投影分支：保留实际差，不假定其非零或为零

若 α'=α*ℓ，其中 ℓ 为 s 上的实际闭圈，则两端点截面一致，差为固定圈积分

\[
\mathcal R_{\alpha',\epsilon}P-\mathcal R_{\alpha,\epsilon}P
=\Pi_{\ell,\epsilon}(X)-\Pi_{\sigma\ell,\epsilon}(X),
\quad\Pi_{\ell,\epsilon}(X)=\oint_\ell J_X\theta_\epsilon.
\tag{19}
\]

这些是评价变量的整个齐次函数。原总场在同一种比较中差为零，不能据此令 (19) 为零，因为 (17) 不为零。

若 s' 与 s 的 z 坐标相同但属于不同实际投影分支，取实际 λ_s:s→s'，则 α'=α*λ_s。附近须保留**移动的相对路径** λ_Z:s_f(Z)→s'_f(Z)，以及 σλ_W:s_i(W)→s'_i(W)。准确分支差是

\[
\Delta\mathcal R_\epsilon(X)=\int_{\lambda_Z}J_X\theta_\epsilon
-\int_{\sigma\lambda_W}J_X\theta_\epsilon.
\tag{20}
\]

这一般不是固定闭圈周期，不声称全 C² 整。求 Z 导数时另有 v'_f−v_f 的端点项；求 W 导数时另有 −(θ'_i/dw−θ_i/dw) 的端点项。其余是 J 的相应评价导数积分。把 (20) 当固定路径微分会重犯漏端点错误。

在物理评价 X=(Z,bar Z)，精确反射关系给

\[
\sigma^*r_{1,X}=-\overline{r_{2,X}},\qquad
D_{\alpha,1}=\int_\alpha r_{1,X}+\overline{\int_\alpha r_{2,X}},
\quad D_{\alpha,2}=\overline{D_{\alpha,1}}.
\tag{21}
\]

所以两相校正的物理共轭关系正确，但并未将其中某个积分变成正范数。对于逐点固定的物理 γ，σγ=γ，(19) 的该项差恰为零。**不能拿某个单圈的非零 period 冒充这个反射差非零。** 对其余实际圈或分支，本文既未证明差恒零，也未构造其非零物理实例。

作为原对象上的精确 period 检验，单独有

\[
\Pi_{\gamma,1}(X)=k\int_{\Gamma_+}P_1(a,\bar a)J_X(a,\bar a)(d\cdot\nu_+)ds.
\tag{22}
\]

因为 ηdbar a−λda=k(d·ν)ds。它并非恒零函数：在物理 X=x，J 的完整角积分表示和散度定理给其 Herglotz 密度

\[
\frac{ik^2}{2\pi}(1-d\cdot\vartheta)
\int_{D_+}e^{ik(d-\vartheta)\cdot a}da.
\tag{23}
\]

括号内体积分在 θ=d 等于正面积，故附近 θ≠d 的密度非零。若其整个 Helmholtz 场恒零，完整角 Fourier/Bessel 展开逐个 n∈Z 给每个密度 Fourier 系数乘 J_n(kr) 恒零；J_n 不恒零，故全部系数零，矛盾。此证明只是原固定 k 的数学角表示，没有新增物理照明。另一相相应为 θ≈−d，且 Π_{γ,2}=−bar Π_{γ,1} 于物理 X。再强调：γ 的反射差仍为零；(22) 只阻止“所有 period 都为零”的错误加强。

## 8. 立即计算原物理内壁值、导数及完整源表示

定义沿所选 α 运输的齐次校正芽

\[
h_{\alpha,\epsilon}=U_{\epsilon,phys}+\mathcal R_{\alpha,\epsilon}P_\epsilon.
\tag{24}
\]

给定 Δ≠0 collar 的局部图已解析跨越源弧；其 σ 图也解析。因此两端点截面可在 b,bar b 附近继续，P、J 整且中段紧，(16) 给物理内壁旁的实际分支值，甚至局部解析芽。U 的物理延拓用的是既有局部结果和 (10) 的匹配，不是外壁内部零支。

内壁迹的完整答案是

\[
\boxed{g_{\alpha,\epsilon}(b):=h_{\alpha,\epsilon}(b,\bar b)
=P_\epsilon(b,\bar b)+D_{\alpha,\epsilon}(b,\bar b).}
\tag{25}
\]

它没有等于零的已证结论。对 R=mathcal R P，其两个导数准确为

\[
R_Z=\lambda_\epsilon P(X)+P(s_f)(\eta_\epsilon\phi'_f-\lambda_\epsilon)
+\int_\delta\theta_\epsilon(W-w)J'_X,
\]
\[
R_W=\eta_\epsilon P(X)-P(s_i)(\eta_\epsilon-\lambda_\epsilon dz_i/dW)
+\int_\delta\theta_\epsilon(Z-z)J'_X.
\tag{26}
\]

故材料法向 ν_-=-iτ 下

\[
\partial_{\nu_-}h_{\alpha,\epsilon}
=f_{\epsilon,-}-i\tau R_Z+i\bar\tau R_W.
\tag{27}
\]

外壁原起始小管则确有 h=P，∂ν_+h=f_{ε,+}−∂ν_+P，符合 A002 的散射反射 Cauchy 数据。内壁 (25)–(27) 的额外项不能从这些外壁值中省掉。

现在不把“平面项依赖原源”留作口号。每个运输点在原 S，完整零式 (2) 给 P_ε(t)=∫Γ_-Phi_ε(t;a)f_{ε,-}(a)ds_a。实际代入 (16)：

\[
D_{\alpha,\epsilon}(X)=\int_{\Gamma_-}f_{\epsilon,-}(a)\mathcal K_{\alpha,\epsilon}(X;a)ds_a,
\]
\[
\boxed{\mathcal K_{\alpha,\epsilon}(X;a)=
\int_{\delta_X}\Phi_\epsilon(t_a(t),\ell_a(t))J_X(t)
(\eta_\epsilon dw_t-\lambda_\epsilon dz_t).}
\tag{28}
\]

Phi 包含完整 E/Ec/J/log。有限路径内 Fubini 由源分离成立；到所选源面端点，单层 log 的绝对源积分一致有界，导数展开至多出现前述可积 log 距离因子，因此截断后可取该有限路径的极限。没有对原 μ 或所有层作统一换序。

若用源参考写 ell_a=ell_a^ref+2πim_a(t)，则 (28) 必须另加

\[
-\frac i2\int_{\delta_X}m_a(t)J(t_a(t))J_X(t)
(\eta_\epsilon dw_t-\lambda_\epsilon dz_t).
\tag{29}
\]

m_a 是实际图/源弧决定的整数，不是可选整个壁常数；实际 END/ν 藏在这个明确转换中，而没有消失。规范表达 (28) 已包含它们。

对一个所给内壁子弧 I 和实光滑 χ，第一相与原 bar q_- 的实际配对为

\[
\begin{aligned}
\int_I\chi\,g_{\alpha,1}\bar q_-ds
={}&\int_I\chi p\bar q_-ds\\
&+\int_{\Gamma_-}q_-(a)\int_I\chi(b)\bar q_-(b)
\mathcal K_{\alpha_b,1}((b,\bar b);a)ds_bds_a.
\end{aligned}
\tag{30}
\]

第二行是两独立源变量，且实际路径可能随 b 移动；不是正范数，不可合成源对角单积分。两相完整保留，但 (21) 只给正确物理共轭。

总场部分的源展开也明确：由 (12)、完整 a=∂z(P−S q) 得

\[
0=\int_{\delta_b}\lambda_\epsilon P_\epsilon J_Xdz
-\int_{\Gamma_-}f_{\epsilon,-}(a)
\int_{\delta_b}J_X\partial_z\Phi_\epsilon(t_a,\ell_a)dz\,ds_a.
\tag{31}
\]

这里 ∂zPhi 的 1/(z−a) 项、所有 E'、J'log 项均保留。这只是同一物理 U=0 的完全原源重表示，不能转成 (25) 为零。

## 9. 对实际不相容的检验，以及与 MAIN/B/R004 的精确关系

候选的第一脆弱点——两个投影分支的端点是否给同一物理芽——对**原总场积分**已由 (3)–(10) 支付；不能再笼统说只给了端点。对平面校正也已给同一外壁校正芽沿 z(α) 的分支继续和内壁 (25)，不止提出计划。

但是原物理源不相容仍停在具体式子

\[
\boxed{g_{\alpha,\epsilon}=P_\epsilon+\int_{\Gamma_-}f_{\epsilon,-}\mathcal K_{\alpha,\epsilon},}
\]

以及分支差 (19)–(20)。没有任何已付等式迫右边为零，也没有全环域 H²、统一分支覆盖或跳跃为零的证明。源校正不是可任意匹配的加载。

若另有全环域单值 H² 继续，完整两壁 Green 仍强迫

\[
\int_{\Gamma_-}g_{\alpha,1}\bar q_-ds
=\int_{\Gamma_+}p\bar q_+ds=-\overline{F(d)}\ne0.
\tag{32}
\]

这里实际第二壁和原系数一 p 的光学常数 Im F(d)=||F||²/(8π)>0 实质进入。故不能在支付继续之后再无依据令整个 g_- 为零。若分片继续，必须保留其分支跳和导数跳的 Green 配对；(19)–(20)、(26) 已给待代入的确切差。本文没有把欠这些项的预算当成新的零等式。

还可把这一失败式写到实际跳跃的级别。**条件性地**给定一个有限分片覆盖真实 A，使每片有上述某个 α 分支的 H² 解，物理外壁片与原起始芽一致。这里不宣称这样的整个覆盖已经构造。每条内割线 C 选法向 n 从左片指向右片，记 j_C=h_L−h_R、j_{n,C}=∂_n h_L−∂_n h_R。逐片对 h、bar U 做 Green，所有真实壁的 U 项为零，得到

\[
\boxed{\int_{\Gamma_-}g_1\bar q_-ds
=-\overline{F(d)}+
\sum_C\int_C\{j_C\partial_n\bar U-\bar Uj_{n,C}\}ds.}
\tag{33}
\]

这个符号用外壁 n=ν_+、内壁 n=−ν_- 核对。若只覆盖局部管，还须加该管其他边界的同一 Green 项；不能把 (33) 用到尚未覆盖的整壁。

对同端点圈的分支差，j_C 正是 (19) 的差（按 L、R 次序取号），因此

\[
(j_C)_Z=\int_{\ell-\sigma\ell}\theta_1(W-w)J'_X,
\qquad (j_C)_W=\int_{\ell-\sigma\ell}\theta_1(Z-z)J'_X,
\quad j_{n,C}=n(j_C)_Z+\bar n(j_C)_W.
\tag{34}
\]

对不同投影分支，用 (20) 的两条移动相对路径：上式分别必须再加 v'_f−v_f 和 −(θ'_i/dw−θ_i/dw)，不能直接使用 (34) 的闭圈版。这已给完整法向跳，未留一个未定义的“反射缺陷”。将 θ 中的 P 按 (28) 换回实际原源，则

\[
j_C(X)=\int_{\Gamma_-}q_-(a)
\{\mathcal K_{L,1}(X;a)-\mathcal K_{R,1}(X;a)\}ds_a.
\tag{35}
\]

法向项由其带端点的导数给出，全部实际 m_a、END 和正则核随 (28)–(29) 保留。因此即使试图让内壁值为零，也必须同时证明 (33) 的具体割线源配对不能等于 bar F(d)；当前没有这个限制。若所有跳为零，则 (33) 只回到非零的 (32)。这是将新算出的分支值/差插回完整预算后的结果，不登记为新的 Green 定理或源排除。

MAIN 的 ACTUAL_OVAL_COVARIANCE_002 已全文阅读并核算其证明结构：完整 log 奇核给高切向测试的 (2N)^{-1} 主项，正则余项两阶弱导数可积而为 O(N^{-2})，两壁正距离给内壁任意阶衰减，因而原固定 k 的单源矩极限为 −(1/4)∫f_{ε,+}|χ|²。其作者 D 级范围保持；没有以其 RESULT 或该极限宣称本候选源排除。

(30)–(31) 或其两相乘积没有给 MAIN 那个单源矩为零。它们仍含两个独立源变量或完整一次源核。外壁原零式 tensor 乘积为零与 MAIN 已算的非零单源矩不矛盾。B002 的乘积体项、二次整数、共端点三重抵消不再重复计算；本次不删除它们，也不把本文闭形式推到它的非齐次乘积上。

R004 的 action 全源展开及自动移动端点取消已全读；本文不是其常值作用量的改名。R004 曲率障碍不排斥非局部 Cauchy 反射，A002 已完成校正。本次新增的是用真实 σ 端点和完整环境 log 支付该非局部式的一个分支物理评价，随后实际算出 (25)–(31) 仍未给不相容。没有用 R004 的抽象平坦特征面例子否定原实际源；本文也不构造原物理匹配反例。

## 10. 唯一开放箭头、下一可执行计算及等级

**唯一目标第一开放箭头：原固定源和同 S 的全历史，是否迫使已明确计算的内壁校正值及其分支跳满足一个与完整两壁预算不相容的新约束。** 当前的实际债项就是 (25)/(28) 的源积分和 (19)/(20) 的实际差，不能改成“局部反射还没尝试”。

下一可执行计算只针对一个具体给定的分支重合/返回候选：固定两条实际 α、α' 或具体 λ_Z，按 (19) 或带端点的 (20)/(26) 计算原源差，再将其壁迹、法向跳跃与 (30) 的实际源配对代入完整 Green 预算。若差为零而只重得 (32)，该返回也没有给新源排除；不能自动铺开高阶导数或尾权。

| 对象 | 已支付 | 未支付/等级 |
|---|---|---|
| 原总场的反射端点 Riemann 积分 | 同一物理芽，实际 log，沿 z(α) 重合 | 有限合法路径的限定证明，D |
| 所给正规 Δ≠0 collar | 原物理内壁极限、两端密度项、(14) | 仍是旧 U=0，未排除实际类 |
| 原平面校正 | 准确 (16)、内壁 (25)–(30)、实际相对差 | 右端不被迫零；不保证全局 H²/单值 |
| I / S / T | 无新增宣称 | 原物理义务未实质消去；排除类数 0 |
| M / 一般 N2 / 原 CB2D | 无完整证明 | UNPROVED |
| X2 | 不推广严格嵌套环域 | 隐藏流体的 U_{D_1}、U_{D_2} 不识别；NOT_COVERED |
| 原 S / 原 μ | 全程不变 | 达到/继续不消原 μ；条件正下界保持 |

R005 C 的同源/S/原 μ 原范围不提升；finite-base R 不变为 proper/有限全局支；whole OPEN P_hist 不换成正测零集；未触发整题服务或新非作者全链审查。

## 11. 可复现与操作状态

依次核对 (4) 的外微分、参数积分两端导数、产品方形的实际 log lift、(9) 的单坐标积分，再检查源面 +if/(2τ) 与反射端点。随后单独计算普通平面形式 (15) 和反射差的 (17)，保留 (20) 的移动相对端点，最后展开完整原源 (28)–(31)。这些是解析等式，不是数值证书。

只新写 results/R009_C 下的 003 文件；001/002、冻结首报均不改。没有启动模型/子 agent/验证器，没有 Goal/Git/服务/权限/共享配置操作，没有 workspace 外读取。本子回合不做 native memory 初始化、搜索或旧 R008 补写，也未请求新的 native 持久化；本地文件不声称 native memory 成功。没有全原题 blueprint，没有 Rethlas/Lean 认证。

Terminal verdict: **CHECKPOINT**.
