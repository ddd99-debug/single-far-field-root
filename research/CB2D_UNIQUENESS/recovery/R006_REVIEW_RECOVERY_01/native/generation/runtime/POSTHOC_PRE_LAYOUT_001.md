# CB2D-R006-REVIEW-RECOVERY-01：七稿事后数学整合

日期：2026-10-18。状态：AUTHOR_POSTHOC_AUDIT。仓库终端判定：CHECKPOINT。

本稿是今天对固定 R006 七稿的完整事后重建，不是补写成 R006 原窗口内已经发生的合流、审查或首报。作者为原 main，RUN_ID `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`；同一 problem `cb2d/CB2D-R001-20261016`。没有启动子角色、Goal、下一轮、整题验证或形式化。原 Goal 按本次授权保持 PAUSED；本稿不声称独立核验过外部 Goal 状态或执行过暂停。

当前执行配置的公开证据是 `runtime/NATIVE_MODEL_ACTUAL_RETURN.json` 中真实 turn_context：turn `01a14f34-cb21-7e13-ade6-252abdecab79`，model `gpt-6-astra`，effort `ultra`。它不同于 `RECOVERY_BINDING.json` 的外层 activation；后者的 `native_execution_turn_id=NOT_STARTED` 是预置旧字段，不能覆盖后到的实际回执。没有服务端权重证明。本次所有判断尚待协调者安排的新非主导检查者挑战。

## 1. 输入、依赖和保留的结论边界

原题全文仍是 `data/cb2d/CB2D-R001-20261016.md`，SHA256 `6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876`。不以本稿的符号摘要替换原题；不存在声称完成整题的 blueprint。

七个直接对象简称如下；路径均相对于 `data/cb2d/CB2D-R001-20261016.refs/`。七稿已在本次恢复中全文读取。

|简称|固定原稿|
|---|---|
|M001|R006/results/math/M_SAME_MEASURE_ENTRANCE_001.md|
|A001|R006/results/lanes/A/RATIO_TRANSFER_AND_FORCED_JET_001.md|
|A002|R006/results/lanes/A/GLOBAL_SOURCE_GREEN_CORRELATION_002.md|
|B001|R006/results/lanes/B/B001_ACTUAL_CONTINUATION_AND_OVAL_SCREEN.md|
|B002|R006/results/lanes/B/B002_SOURCE_PERIOD_PRIMITIVES_AND_COLLISIONS.md|
|C001|R006/results/lanes/C/C001_PLANE_RADIATION_MATRIX.md|
|C002|R006/results/lanes/C/C002_PHASE_ENERGY_AND_ZERO_SET.md|

读取范围和各文件实际 hash 见 `READ_LEDGER.json`。额外全文重读了 R005 A002 `PHASE_AND_CURRENT_PROBE_002.md` 与 A004 `FULL_SOURCE_PRODUCT_AND_CYCLE_004.md`，而不是只比摘要。R002 产品源/全局对数提升、N2b 源跳跃、R003 混合领圈与角测度、R004 源图及定位、R005 局部有限根和混合层界的具体用途也逐项列入 ledger。

**保留而不重新全链接受的 C：** 按 R005 `reviews/corner_scope/ROOT_ADJUDICATION.md` 的原准确范围，在假设原严格嵌套同数据材料对存在时，同一个实际源 (q)、指定归一化曲线 (S)、规范对数提升 (R) 及原 disk angular measure $\mu$ 满足

\[
\mu(\mathrm{Mixed})>0. \tag{1.1}
\]

这是原两份限定非形式全链重建的 **AUDIT_FINDING_ONLY**。本次没有重新审核 R005 C 的全部十九个前件，也没有把它升级为 RETHLAS_VERIFIED。它不说角点质量为零，不证明 M、N2、X2，也不无条件构造物理混合端。

M001 将 (1.1) 与已有 a.e. 到达/正则混合图入口组合：通过可数领圈、紧集和整数层分解，可取原角参数集合 (E)，满足原测度 (\mu(E)>0)，其到达尾位于同一合法图领圈、同一有限实际整数层。图本身在单侧领圈全域成立；(E) 只是可测的正质量到达集，不能升级为整条源弧。条件概率 (\mu|_E/\mu(E)) 也不能替换原覆盖均值。

这是同对象入口的复用组合。它没有新增原源排除估计。其使用仍以保留的 C 及各入口前件为条件。

## 2. 固定约定与完整源

取独立复坐标 (z=x+iy,w=x-iy)，物理切片才满足 $w=\bar z$。记

\[
\partial_z=\tfrac12(\partial_x-i\partial_y),\quad
\partial_w=\tfrac12(\partial_x+i\partial_y),\quad
\Delta=4\partial_z\partial_w,
\]
\[
c=k^2/4,\quad \lambda=\tfrac{ik}{2}e^{-i\alpha},\quad
\eta=\tfrac{ik}{2}e^{i\alpha},\quad \lambda\eta=-c,
\quad p=e^{\lambda z+\eta w}.
\tag{2.1}
\]

这里 (d=$\cos\alpha,\sin\alpha$)，(p) 的系数恒为一。用 $\eta$ 避免把复系数与原角测度 $\mu$ 混写。材料指向流体的法向为 $\nu$，正向切向为 $\tau=J\nu=i\nu$。所有 $q=\partial_\nu U$ 均来自原障碍和原 (p)，不是自由密度。

在实际对数覆盖的合法局部支上，完整产品源为

\[
U=p-\int_\Gamma K_aq(a)\,ds_a,\qquad
U^\#=p^{-1}-\int_\Gamma K_a^c\bar q(a)\,ds_a,
\tag{2.2}
\]
\[
K_a=E(t_a)-\frac{J(t_a)}{4\pi}L_a,\quad
t_a=(z-a)(w-\bar a),\quad K_a^c=K_a-\frac i2J(t_a),
\quad H^\#=-\int_\Gamma J(t_a)\bar q(a)\,ds_a.
\tag{2.3}
\]

(J(t)=J_0$k\sqrt t$) 是整函数，(E) 是原准确正则余项；(L_a) 是实际源对数，不是任意重选的主值。由 (2.2)-(2.3)，

\[
U^\#=p^{-1}-\frac i2H^\#-\int_\Gamma K_a\bar q(a)\,ds_a.
\tag{2.4}
\]

两相满足 (U_{zw}+cU=U^\#_{zw}+cU^\#=0)。物理支上 $U^\#=\bar U$，但任意混合支不能据此共轭化或正定化。对 (z,w) 求导时必须沿实际覆盖图求导，不能把源对数人为当常数。

在本次使用的同一实际混合图上，

\[
w=\phi(z),\quad r=\phi'(z),\quad U=U^\#=0,\quad
A=U_w|_S,\quad B=U^\#_w|_S.
\tag{2.5}
\]

以下凡除以 (A,r,q)，均限制在相应非零的正规图片；除去的点不能未经证明忽略其全部全局影响。实际整数 (n=(R-L_0)/$2\pi i$) 只在已证连通局部图片为常数，非全局有限层假设。

## 3. A001：比值转移、非齐次强迫和法向二阶喷流

### 3.1 精确命题和计算

在 (2.5) 的合法单侧图片，设 $A r\ne0$，(h=B/A)。将 (h=h(z)) 视为此图片的全纯函数，定义

\[
V_h(z,w)=U^\#(z,w)-h(z)U(z,w).
\]

乘积求导直接给出

\[
(\partial_z\partial_w+c)V_h=-h'(z)U_w.
\tag{3.1}
\]

因此 (V_h) 通常不是齐次 Helmholtz 解。该式已见 R005 A002 的强迫式，**不是 R006 新发现**。用完整源展开则是

\[
V_h=p^{-1}-hp-\frac i2H^\#
-\int_\Gamma K_a[\bar q(a)-h(z)q(a)]\,ds_a.
\tag{3.2}
\]

括号中的 (h(z)) 随观察坐标变化；删除 (H^\#)、(E) 或对数项，或者将 (h) 当常数求导，都会改变问题。

图上 (V_h=0)，且 (V_{h,w}=B-hA=0)。沿图求导先得 (V_{h,z}=0)，再由

\[
0=\frac d{dz}V_{h,w}(z,\phi(z))=V_{h,zw}+rV_{h,ww}
\]

和 (3.1) 得

\[
V_{h,ww}|_S=\frac{h'A}{r},\qquad
V_h(z,w)=\frac{h'A}{2r}(w-\phi(z))^2+O((w-\phi(z))^3).
\tag{3.3}
\]

这是准确的有强迫二阶接触式；只有 $h'A\ne0$ 才能断言该系数非零。R005 A002 通过原法向比值、非恒相位及其明确的边界唯一性条件排除相关恒比值退化；本次不把“除有限/零测坏集后的好图”偷换成所有图点，也不把这条已有来源论证计作新 R006 定理。

为使“非零强迫”不是只引用标签，重建所用非恒比值论证。令

\[
W_S=(U_wU^\#_{ww}-U^\#_wU_{ww})|_S.
\tag{3.3a}
\]

这些是沿真实覆盖向量场求导后拉回 S 的全纯函数；h 是实际 meromorphic 比值。在实际外壁的非临界解析图上，A 和 r 非零；前者由原场非平凡及壁 Cauchy 唯一性保证。方程直接给

\[
h'=rW_S/A^2.
\tag{3.3b}
\]

若 W_S 恒零，此图上的 h 等于常数 κ。齐次场 U#−κU 在此非特征图上的值和一阶 Cauchy 喷流全零。在 t=w−φ(z) 坐标中，算子的二阶横向系数为 −r，不为零；反复求导递推所有横向 Taylor 系数为零。故场在邻域为零，再由实际连通 X 的全纯唯一性为零。物理无穷远便要求

\[
e^{-ikd\cdot x}-\kappa e^{ikd\cdot x}=O(|x|^{-1/2}).
\tag{3.3c}
\]

沿 x=td，分别乘两个相反频率并在 [R,2R] 平均，迫使系数 1 和 −κ 都为零，矛盾。所以 W_S 非恒零；A、B 非恒零同样由实际物理外壁的非零法向点见证。

已有实际到达定理在此提供的准确前件是：有限实际角到达有有限规范 R，完整源导数有相应有限单侧 angular limits。将 A、B、W_S 复合到原 disk 覆盖，使用已完整读取的 R003 angular uniqueness 条款，非恒零全纯函数的零 angular-trace 集为原 μ 零集。结合正规领圈 r≠0，(3.3b) 得几乎每个所论正规混合到达的 h'≠0。这只在已付入口及角极限条件下使用；不控制无限层的一致常数，也不证明 h=q̄/q。因此 (3.3) 的好到达强迫系数确实非零，而物理 (3.6) 仍额外要求 (3.5)。此证明复用 R005 A002 §3，不列作 R006 或恢复期的新发现。

### 3.2 物理源壁的声明需要另行区分

在 (h(z)) 确实有单侧光滑迹的物理壁片，令

\[
v(x)=\bar U(x)-h(z)U(x).
\]

这里取真实物理源支，不是把混合整数支识别为物理支。由于 (U=0) 在原壁，

\[
(\Delta+k^2)v=-4h'U_w,\qquad
v|_\Gamma=0,\qquad v_\nu=\bar q-hq.
\tag{3.4}
\]

壁上 $U_w=\nu q/2\$。若某好点又满足真实失配

\[
\mathfrak D=qB-\bar q A=0,
\tag{3.5}
\]

则 $v_\nu=v_\tau=0$。二阶切向链式法则中曲率项乘以 $\nabla v=0$，故该点 $D^2v[\tau,\tau]=0$。将 (3.4) 限到该点，得到

\[
v_{\nu\nu}=-2h'\nu q,\qquad
v(b+t\nu)=-h'\nu q\,t^2+o(t^2).
\tag{3.6}
\]

结论正好说明有非零强迫时零 Cauchy 一阶数据可以留下二阶项，不能调用齐次 Cauchy 唯一性。条件 (3.5) 尚非全局或正质量集上的事实；(mathfrak D) 含原光滑壁上的 (q)，不是已知全纯 disk 函数，不能直接以 Privalov 将其零集升级为恒等零。

### 3.3 测度、正则性与第一缺口

已有原投影的调和测度比较可用于上界：非负连续壁数据的有界调和延拓与实际 disk 投影复合仍为调和函数，取径向极限/Fatou，得到源面到达边际不大于相应调和测度。此式不将 (E) 变为弧，不赋予条件测度原均值恒等式，也不产生 (3.5)。

本路线的第一未证步骤是从原全源/同 (S) 关联证明对正原 $\mu$ 质量见证足够强的失配限制或排除。式 (3.1)-(3.6) 是兼容性和条件喷流，不是排除。

## 4. A002 与 B002 的交接：(T=ph) 必须支付强迫和体积分

### 4.1 两复坐标中的核算

令 (T=ph(z))，其中 (h) 只在其真正定义域上使用。由 (2.1)，

\[
T_{zw}=\lambda\eta ph+\eta ph'=-cT+\eta ph',
\qquad (\Delta+k^2)T=4\eta ph'.
\tag{4.1}
\]

定义双线性一形式（非 Hermitian 配对）

\[
\alpha(f,T)=T(f_z\,dz-f_w\,dw)-f(T_z\,dz-T_w\,dw).
\tag{4.2}
\]

直接展开外微分，所有一阶交叉乘积抵消：

\[
d\alpha(U,T)=2(UT_{zw}-TU_{zw})\,dz\wedge dw
=2\eta ph'U\,dz\wedge dw.
\tag{4.3}
\]

在物理切片 $dz\wedge dw=-2i\,dx\wedge dy$。正向物理边界上

\[
\alpha(U,T)=i(T\partial_\nu U-U\partial_\nu T)\,ds,
\quad d\alpha=-4i\eta ph'U\,dA.
\tag{4.4}
\]

因此 B002 为**齐次测试解**建立的闭形式/周期/全局原函数论证，不能直接应用于这个 (T)。从 $\alpha$ 减去 (a\,dz/(z-a_0)) 不会消除 (4.3) 的外微分。

精确的替代是：若存在处在共同单值合法域中的紧定向二链 $\Sigma$，且其完整边界已知，则

\[
\int_{\partial\Sigma}\alpha(U,T)
=2\eta\int_\Sigma ph'U\,dz\wedge dw.
\tag{4.5}
\]

若 $\partial\Sigma=\gamma_1-\gamma_0+\sum\delta_j$，切口/端面 $\delta_j$ 的积分全部保留。实际 (h) 通常只在混合图投影的单侧域定义，不自动延到整个源壁；此时全壁 $I_T=\int_\Gamma qT$ 本身就没有该定义域授权，更不能先宣称它决定任意循环。

拉回一维复曲线 (S) 后，任意全纯一形式都是闭的，(4.3) 的二形式也拉回为零；这只是维数事实，**不恢复环境空间中的同调周期公式**，不构造通向物理源循环的二链，也不消除源跳跃。

### 4.2 合法 cutoff 的完整物理 Green 平衡

为避免非法全局延拓，取真实物理流体 (G) 上的 $H=\chi h$，其中 $\chi$ 在 (h) 已定义的单侧源片内光滑截断，并使 (H) 光滑、紧支撑于 $\overline G$。写

\[
L_H=\Delta H+2ikd\cdot\nabla H.
\]

因为 (p) 本身解齐次 Helmholtz，

\[
(\Delta+k^2)(pH)=pL_H.
\]

对 (U,pH) 在截断外流体作第二 Green 恒等式，外圈项因 (H) 紧支撑消失；内壁的流体域外法向是 $-\nu$，且 (U=0)。故

\[
\int_GpU L_H\,dx=\int_\Gamma pHq\,ds.
\tag{4.6}
\]

采用原远场归一化

\[
F(\theta)=-\int_\Gamma e^{-ik\theta\cdot a}q(a)\,ds_a,
\quad \int_\Gamma p\bar q\,ds=-\overline{F(d)},
\]

便得

\[
-\overline{F(d)}
=\int_\Gamma p(\bar q-Hq)\,ds+\int_GpU L_H\,dx.
\tag{4.7}
\]

乘积求导必须保留全部 cutoff 项：

\[
L_H=4\eta\chi h'+B_\chi,
\]
\[
B_\chi=h\Delta\chi+2h'(\chi_x+i\chi_y)
+2ik h\,d\cdot\nabla\chi.
\tag{4.8}
\]

于是准确残余式是

\[
\boxed{-\overline{F(d)}=
\int_\Gamma p(\bar q-\chi hq)\,ds
+4\eta\int_G\chi h'pU\,dx
+\int_G B_\chi pU\,dx.}
\tag{4.9}
\]

正质量可测 (E) 不是可直接取光滑指示截断的源弧；若用不光滑指示函数，会新增分布导数，不会删除 (4.8)。非定位壁段的 $\bar q$ 项仍在。

完整源代回体积分给出

\[
\int_GpU L_H
=\int_Gp^2 L_H
-\int_\Gamma q(a)\int_G p(x)L_H(x)\Phi_k(x,a)\,dx\,ds_a.
\tag{4.10}
\]

紧支撑及二维对数核的局部可积性允许此处 Fubini；
(\Phi_k=\tfrac i4H_0^{(1)}(k|x-a|)) 是整个原核，含正则余项。没有把完整源变成仅对数奇部或自由密度。

### 4.3 光学正量并不使 (4.9) 的各项有符号

原两相壁迹与 (K-K^c=iJ/2) 给出

\[
F(d)-\overline{F(d)}=\frac{i}{4\pi}\|F\|_{L^2(S^1)}^2,
\qquad \Im F(d)=\frac1{8\pi}\|F\|_2^2>0.
\tag{4.11}
\]

常数核算：
(\int p\bar q=-\bar F(d),\ \int p^{-1}q=-F(d))；
(J_0(k|a-b|)=$2\pi$^{-1}\int_{S^1}e^{ik\theta\cdot(a-b)}d\theta)。这使双重 $q,\bar q$ 配对等于 (\|F\|_2^2/$2\pi$)，再乘 (i/2) 即 (4.11)。

式 (4.9) 右侧三个复杂项均无已证符号；以一个总体光学正量替代这三个项是未支付的步骤。

即使额外给予最有利但未证的条件：同一个 (h) 在实际物理环域 $\mathcal A=D_+\setminus\overline{D_-}$ 单值全纯、光滑至两壁，且分别 $hq_\pm=\bar q_\pm$，则 (4.6) 的双壁版本是

\[
\int_{\Gamma_-}phq_-\,ds-\int_{\Gamma_+}phq_+\,ds
=4\eta\int_{\mathcal A}h'pU\,dx.
\tag{4.12}
\]

同数据两壁有**相同的** (F)，故左边两项都是 (-\bar F(d))，其差为零。只得到复积分 $\int_\mathcal A h'pU=0$，没有正定矛盾。实际尚未取得这种全域下降/匹配时，还须保留切口、单值性障碍和失配项。

本节为本次事后交接核算，不把 (4.1) 的标准乘积求导或 (4.9) 的已有 Green 恒等式列为新的实际源估计。

## 5. B001：实际继续与闭合物理 oval 的准确拓扑限制

R005 的混合有限纤维/有限高层论证只在指定紧混合图中给出有限根、有限实际整数层；源增长利用原固定 (p) 排除相应纤维恒零。这些局部结论不意味着坐标投影 proper、全局有限度或全局有限层。根碰撞时仍要追踪归一化 (S) 上实际分支，不能换取另一个有利根。

沿真实解析外壁得到的物理闭 oval，必须使用此前外壁入口及奇点处的实际支提升；不能用一般光滑内壁的不存在的 Schwarz 函数。对此**已经合法提升且闭合的** $\gamma_+\subset S$，若 (a_0) 在内材料中，物理几何给出

\[
\frac1{2\pi i}\oint_{\gamma_+}\frac{dz}{z-a_0}=1,
\qquad
\frac1{2\pi i}\oint_{\gamma_+}\frac{dw}{w-\bar a_0}=-1.
\tag{5.1}
\]

若它是某个相对紧、有边界曲面 $V\subset S$ 的**全部**边界，因 $z-a_0\ne0$ 且 (dz/(z-a_0)) 全纯闭，Stokes 得左侧积分零，与 (5.1) 矛盾。准确排除的是“由该单一 oval 封住的紧填充”。若另有边界分量、切口、其他端，其周期可以参与抵消，不能删掉。

实反对合的存在也不自动使该 oval 分离曲面。B001 的非分离实 oval 环面例仅反检验这一抽象拓扑推理，并非实际 (S) 或物理反例。此稿没有排除紧循环、转入角点或无穷端，更没有将 C 的 corner-only 整体矛盾应用到单个角点端。

**第一未证步：** 同一实际正质量混合见证的继续必达到能够使用原源不相容性的全局边界/循环。局部有限根与 (5.1) 不支付此步。

## 6. B002：齐次周期、连续迹，以及相对旧 A004 的实际增量

### 6.1 齐次测试的准确范围、常数和原函数

这里的 (T) 必须是整个产品空间的单值**齐次** Helmholtz 解，或至少在以下全部域和链上有同样性质。设 (X) 为原产品 $G\times G^*$ 的对数覆盖，
(e^\ell=(z-a_0)$w-\bar a_0$)。底空间的两个绕数为 ((m,n))，覆盖的基本群对应核 (m+n=0)，即由物理 ((1,-1)) 生成的 $\mathbb Z$。这是环境覆盖的事实，不是 (S) 简单连通或 proper 的声明。

对齐次 (U,T)，(4.3) 右侧为零。在物理源生成循环的外侧取极限，壁上 $U=0,U_\nu=q$，故

\[
\oint\alpha(U,T)=i I_T,\qquad I_T=\int_\Gamma q(a)T(a,\bar a)\,ds_a.
\tag{6.1}
\]

在 (S) 上定义

\[
\omega=-i(U_z\,dz-U_w\,dw)=-2iU_z\,dz.
\]

由于 $\alpha|_S=iT\omega$，实际闭循环 $\gamma\subset S$ 的环境绕数为 (m) 时，

\[
\oint_\gamma T\omega=mI_T. \tag{6.2}
\]

两个准确例子是

\[
T_\theta=e^{-ik\theta\cdot x}:\quad I_{T_\theta}=-F(\theta),
\]
\[
T=H^\#:\quad I_T=-\frac1{2\pi}\|F\|_2^2.
\tag{6.3}
\]

第二式来自完整 (J_0) 源的角积分。它是带方向的循环总量，不能解释为混合图上逐点非负密度。

因 (\oint dz/(z-a_0)=2\pi i m)，

\[
\beta_T=\alpha(U,T)-\frac{I_T}{2\pi}\frac{dz}{z-a_0}
\]

既闭又有全部周期零，可在 (X) 定义单值全纯原函数 $dK_T=\beta_T$。令 (W_T=-iK_T)，则

\[
T\omega=dW_T-\frac{iI_T}{2\pi}\frac{dz}{z-a_0}.
\tag{6.4}
\]

检查绕一圈：第二项积分 (mI_T)，与 (6.2) 相符。这一步不需要谎称 (X) 简单连通；用的是闭形式所有周期已经消除。

### 6.2 单侧迹所支付的内容

在有限个合法固定层产品源图内，完整源的一阶导数有连续有界单侧迹。其局部估计保留 (E,J,L_a)：源对数分别是两个坐标的和，而非相乘；单次微分的 Cauchy 项用光滑密度减去最近点值和分部积分处理。其他坐标作为光滑参数。在光滑边界的 tubular 半图中，两点可在略大单侧产品图内以长度 $\le C|x-y|$ 的路径连接。

于是 (dK_T) 系数有界意味着 (K_T) 在较小图中 Lipschitz，并有唯一连续单侧迹。固定内部参考点支付其绝对常数。该常数依赖源、图和**实际参考层**；没有跨无限层统一界。

若实际闭合提升的边界路径可由有限这样的图覆盖，即使标签仅连续，也可用 (W_T) 的端值差和局部 (\log(z-a_0)) 的增量定义 (6.4) 的广义积分。有限分割后端值望远镜相消，仍为 (6.2)。若路径不具有限变差，这不是未经定义的普通线积分。开放路径必须保留两端 (W_T) 值，尚未证闭合的到达轨道也不能套闭周期。

此结论是**有限图上的原函数迹/广义周期表示**。它没有构造新的实际循环，没有证明所有端可由这样的有限覆盖或路径表示，没有解决无限层尾、紧循环分类或原角质量排除。

在实际混合边界参数 (t,T(t)) 上，法向源量仍为完整式

\[
q_{\rm mix}=q-\tau\int_t^{T(t)}J_zq\,ds
-2i\tau U_z^{ie}(b,\phi(b)).
\tag{6.5}
\]

积分按实际到达弧和整圈数解释。$q_{\rm mix}\$ 不是物理 (q)；两项反射配对不能变成模平方。移动端点、另一相和 (U^{ie}) 的正则部分全部保留。

### 6.3 对旧 A004 的全文比较：C0 是否已经足够？

旧 R005 A004 §4 的写法给了分段 (C^1) 标签。但其 (4.1)-(4.3) 的实际运算是：先将各 (w_j(t)) 代入两相完整零式，求有限和，再用**原源弧长** (dt) 配对。那里没有 (w_j'(t))，也没有对标签曲线作 (dw_j) 线积分。

对这三个恒等式，以下条件足够而无需标签导数：有限标签；标签连续（或可测且满足下述统一控制）；另一坐标落在固定紧集 $K\Subset G^*$；所有实际源对数提升在有限合法图中连续并有受控实际整数；原两相零式在所论参数点成立。若标签在碰撞处分开失败，可使用有限连续多重集及适当可测编号，有限和不依赖编号。

证明积分合法性如下。光滑紧 Jordan 曲线局部弧长距离与欧氏距离可比；在互不邻近的参数紧集上两点距离有正下界。由于另一坐标离源有正距离，正则整核 (E,J) 在此紧集有界，实际对数的整数部分受有限图控制。因此

\[
|K_j(t,s)|+|K_j^c(t,s)|
\le C\{1+|\log\operatorname{dist}_{S^1}(t,s)|\}.
\tag{6.6}
\]

右端在参数环面可积，(q) 光滑有界。故 Fubini、有限求和及旧点态等式的积分对连续标签已经合法。**仅有 C0 底空间标签，若实际层不受控或未指定，则不够**；(6.6) 也没有对任意无穷到达族建立统一常数。

所以 B002 的连续原函数迹有其准确表示意义，但“旧 A004 必须先支付标签可微性，所以 B002 新解决了旧源循环覆盖”并不成立。旧 A004 的相关点态核配对已不需要这笔正则性债。上述核算是本次对创新范围的修正，非新的原源估计，也不反驳 B002 在准确条件下的 (6.4)。

旧 A004 的非互易残余核仍是

\[
D_\Sigma(t,s)=K_\Sigma(t,s)-K_\Sigma^c(s,t)-\frac{id}{2}J_0(k|a(t)-a(s)|),
\tag{6.7}
\]

其中 (d) 在本式是旧稿的有限分支数，**不是入射方向**。可重命名为 $d_{\rm br}$ 避免混淆。此残余及有符号双积分没有消失，未取得任何 Hermitian 正性。

**第一未证步：** 将同 (S) 的实际正质量到达族接成一个有合法域、保留端值/跳跃且能排除完整原源的全局关系。表示换写和 C0 核积分都未支付它。

## 7. C001：辐射矩阵、常数及混合图的符号边界

### 7.1 原平面波消去与完整边界矩阵

在真实物理流体中令 (s=U-p)，

\[
a_j=(\partial_j-ikd_j)U=(\partial_j-ikd_j)s.
\tag{7.1}
\]

这只是原场的导数恒等式，不引入辅助入射或另一物理散射实验。因为原 (p) 是指定单平面波，(7.1) 的右边纯出射。令 $\nu_s=\kappa\tau,\ \tau_s=-\kappa\nu$，(Q=|q|^2,J_q=\Im$\bar q q_s$)。在原零壁，

\[
a_j=\nu_jq,\qquad
\partial_\nu a_j=-\kappa\nu_jq+\tau_jq_s-ikd_jq.
\tag{7.2}
\]

这里 $U_{\nu\nu}=-\kappa q$ 来自 Helmholtz 方程和切向二阶链式法则，保留了实际所有内部共振可能。

Hermitian 出射流量为

\[
\mathcal H_{ij}=\frac1{2i}\int_\Gamma
(\bar a_i\partial_\nu a_j-a_j\partial_\nu\bar a_i)\,ds.
\tag{7.3}
\]

原远场归一化为
(s$r\theta$=e^{i\pi/4}e^{ikr}F$\theta$/\sqrt{8\pi kr}+O(r^{-3/2}))，
故导数场远场 (F_j=ik$\theta_j-d_j$F)，外圆守恒给出

\[
\mathcal H_{ij}=\frac1{8\pi}\int_{S^1}\bar F_iF_j\,d\theta.
\tag{7.4}
\]

代入 (7.2)，局部被积式为

\[
-\frac i2(\nu_i\tau_j-\nu_j\tau_i)\Re(\bar q q_s)
+\frac12(\nu_i\tau_j+\nu_j\tau_i)J_q
-\frac k2(d_j\nu_i+d_i\nu_j)Q.
\tag{7.5}
\]

因为二维 $\nu_1\tau_2-\nu_2\tau_1=1$，反对称虚部的积分为常数乘 $\int Q_s=0$。曲率项已相消。得到准确实对称矩阵

\[
\boxed{B_\Gamma=
\int_\Gamma\left[
\frac{\nu\otimes\tau+\tau\otimes\nu}{2}J_q
-\frac k2(\nu\otimes d+d\otimes\nu)Q\right]ds
=\frac{k^2}{8\pi}\int_{S^1}(\theta-d)\otimes(\theta-d)|F|^2d\theta.}
\tag{7.6}
\]

原 $F\not\equiv0\$：否则出射唯一性给 (s=0)，而非零 (p) 不可能在原非空材料壁上为零。连续非零 (F) 在某开弧非零；任意非零向量 (v) 的 (v\cdot$\theta-d$) 不能在开弧恒零。因此 (7.6) 正定（复向量时取 Hermitian 二次型亦然）。这不使每一个边界被积项逐点正。

转坐标令 (d=(1,0),\nu=$c_\nu,b_\nu$)，则

\[
(B_\Gamma)_{22}=\int_\Gamma c_\nu b_\nu J_q\,ds
=\frac{k^2}{8\pi}\int\theta_2^2|F|^2d\theta>0,
\tag{7.7}
\]
\[
-\int_\Gamma(d\cdot\nu)|q|^2ds
=\frac{k}{4\pi}\int(1-d\cdot\theta)|F|^2d\theta.
\tag{7.8}
\]

(7.8) 是已有压力/动量恒等式的迹，不计新排除。

**同源双壁：** 原 N2 等数据假设给相同实际 (F)，正确的材料外法向下，两壁各自都满足同一个 (7.6)，因此

\[
B_{\Gamma_-}=B_{\Gamma_+}>0.
\tag{7.9}
\]

在环域边界积分时内壁法向反向，故两项相减为零；“两个正量”不是“一正一负的矛盾”。单位系数限制了实际 (q,F)，但 (7.6) 本身为二次齐次关系，单靠它不能区分任意缩放后的代数迹和真正满足原 (Sq=p) 的密度。

### 7.2 同 (S) 上的拉回没有混合正性

取 (d=(1,0)) 并令 (v=\partial_yU=i(U_z-U_w))，
(v^\#=i(U^\#_z-U^\#_w))。在共同零图上

\[
U_z=-rA,\ U_{zz}=-(rA)',\ U_{zw}=0,\ U_{ww}=A'/r,
\]

另一相同理。代入 (4.2) 得

\[
\alpha(v,v^\#)|_S
=(r^2-1)(AB'-BA')\,dz
=(r^2-1)A^2h'\,dz.
\tag{7.10}
\]

此处是复双线性形式，不是 (|A|^2) 或 (|h'|^2)。物理正向壁上 $v^\#=\bar v$，故

\[
\oint\alpha(v,v^\#)
=-2\int\Im(\bar v v_\nu)ds
=-\frac{k^2}{4\pi}\int\theta_2^2|F|^2d\theta<0.
\tag{7.11}
\]

物理共轭关系并不在混合点成立；不能把 (7.11) 的符号逐点或按原 $\mu$ 推到 (7.10)。也未证明相关混合路径具有同一个合法闭同调类。

C001 的圆周代数诊断 $Q=1-\varepsilon\cos\theta$、
(q=\sqrt Q\,e^{-ia\cos$2\theta$/2})，$a=kR\varepsilon>0$，给总相位绕数零而 (B=$a\pi/2$I)。直接代 $J_q=Q a\sin2\theta/R$ 入 (7.6) 左边即得。它只反检验“正矩阵强迫非零相位绕数”的边界代数推理，**不满足已证明的原源范围条件**，不是物理反例，也不准据此自由优化 (q)。

**第一未证步：** 在保留同一实际源的前提下，把有符号混合拉回/端值与实际角质量联系成可排除的量。正物理辐射矩阵不支付这一步。

## 8. C002：相位能量的严格正性与全部零集/绕数贡献

### 8.1 真实物理域的守恒和流函数

在假设 N2 的物理环域 $\mathcal A$，令

\[
Z=\{U=0\},\qquad j=\Im(\bar U\nabla U).
\]

实系数 Helmholtz 给 $\operatorname{div}j=0$，原零壁上 (j=0)。一形式
(j_y dx-j_xdy) 闭；外流体的生成循环通量可由散度定理移至原零壁而为零。因此在真实外流体存在单值流函数 $\psi$，满足

\[
d\psi=j_y dx-j_xdy,\qquad j=J\nabla\psi.
\tag{8.1}
\]

两壁上 $\psi=\psi_-,\psi_+$ 各为常数；没有证明两个常数相等。

在充分大物理圆上 (U/p=1+s/p) 一致接近一，故该圆上无零且 (U) 的相位绕数为零。但若圆与环域中的循环之间有 (Z)，不能把零绕数搬过去。

### 8.2 能量严格正且有限

定义

\[
E_{\rm ph}=\int_{\mathcal A\setminus Z}\frac{|j|^2}{|U|^2}\,dx.
\tag{8.2}
\]

点态 $|j|\le|U||\nabla U|$ 给 $E_{\rm ph}\le\int_\mathcal A|\nabla U|^2<\infty$。若能量为零，则在某个 $U\ne0\$ 的小圆盘上 (j=0)，故 $U=e^{i\beta}r\$ 且 (r) 实值。(\Im$e^{-i\beta}U$) 是实解析 Helmholtz 解，在该盘为零，因实际流体连通而全域为零。沿 (x=td) 的远场则要求

\[
\sin(kt-\beta)=O(t^{-1/2}),
\]

不可能。因此

\[
0<E_{\rm ph}<\infty. \tag{8.3}
\]

严格性使用原非零固定平面波及原出射散射场，没有替换成任意 Herglotz 源；它仍不赋予混合图正性。

### 8.3 不删零集的精确边界恒等式

在 $\mathcal A\setminus Z$ 取

\[
a=\Im(dU/U)=j\cdot dx/|U|^2.
\]

这是局部相位微分，闭但可能有非零周期。由 (8.1)，

\[
d(\psi a)=d\psi\wedge a
=\frac{|j|^2}{|U|^2}\,dx\wedge dy.
\tag{8.4}
\]

对正则正值 $\epsilon^2$ 令
(\Omega_\epsilon=\{x\in\mathcal A:|U(x)|>\epsilon\})。它离原零壁有正距离，其光滑紧边界有有限个分量。Stokes 给

\[
E_\epsilon=\int_{\Omega_\epsilon}\frac{|j|^2}{|U|^2}
=\oint_{\partial\Omega_\epsilon}\psi a.
\tag{8.5}
\]

边界采用域的全部定向分量，包括围绕内部零集/零曲线的部分。沿正则值序列 $\epsilon\downarrow0$，非负被积函数的单调收敛给 $E_\epsilon\to E_{\rm ph}$。这并不授权逐一丢弃零集轮廓、壁上 (q) 的零点邻域或绕数项；这些正是可以承担 (8.3) 的贡献。

### 8.4 条件简式不覆盖一般 N2

若**额外**假设环域内 $Z=\varnothing\$，两壁 (q) 均处处非零，则小等模线只有两壁领圈中的分量。边界展开 (U=tq+O(t^2)) 保证切向相位迹受控，$\psi\to\psi_\pm$。闭相位形式在两条同向生成循环的绕数相同为整数 (m)，因而

\[
E_{\rm ph}=2\pi m(\psi_+-\psi_-)>0.
\tag{8.6}
\]

只有再加 (m=0) 才矛盾。原题没有给这些三个附加条件；光滑 Jordan 材料不保证无内部零集，也不保证各相位周期零。

原稿的环域共振模式 (U=f(r)e^{im\theta})、$m\ne0$，在 (f) 两个连续零之间满足 Helmholtz 和双零壁；此时

\[
j=mf(r)^2 e_\theta/r,\quad
\psi'=mf^2/r,\quad
E_{\rm ph}=2\pi m^2\int f^2/r\,dr
=2\pi m(\psi_+-\psi_-)>0.
\tag{8.7}
\]

零点存在可由径向方程令 $g=\sqrt r f$，得到 (g''+Vg=0)，充分大 (r) 时 $V\ge\omega^2>0$。向量 ($g',\omega g$) 的连续相角导数为
(\omega(g'^2+Vg^2)/$g'^2+\omega^2g^2$\ge\omega)，所以有连续零。此例不具有原入射/出射数据，只反检验“环域、双零壁及正能量就强迫矛盾”的抽象推理。局部 $\cos kx+i\sin ky$ 也允许不同符号涡旋；它同样不是原物理散射反例。

**第一未证步：** 原全源是否排除 (8.5) 中可以支持正能量的零集/绕数/壁常数差，同时与正质量混合到达联系。C002 没有支付这一全局步骤，也没有给每个混合端符号。

## 9. 合流判定：哪些信息可以合并，哪些仍不能

可合法合并的对象是：保留 C 强制的同一原 $\mu$ 正质量混合入口；同一实际图上的两相、有限局部整数和 (h=B/A)；原物理源 (Sq=p)；以及同一远场 (F) 的完整恒等式。没有把任意谱模式、示例密度或另一壁的隐藏流体场代替它们。

合并后的准确残余不是一个消失了的行列式，而是同时保留：

1. (3.1) 的 (-h'U_w) 强迫和未证失配控制；
2. (4.9) 的全壁失配、体积分及 cutoff 端项；全局非齐次循环还需 (4.5) 的合法二链；
3. (6.4)-(6.7) 的实际端值、绕数、混合完整源和非互易核；
4. (7.9) 同一正辐射矩阵的双壁相等，以及 (7.10) 无符号复拉回；
5. (8.5) 的全部零集轮廓、周期与两个可能不同的流函数壁常数。

它们之间目前没有一个已证机制把右侧整体变成与 (1.1) 冲突的量。尤其不能以“所有项都来自同一源”代替它们间尚未建立的定量/符号关系。

|对象|本次准确状态|
|---|---|
|旧 C|保留原限定 AUDIT_FINDING_ONLY：假设 N2 下同源同 (S) 同原 $\mu$ 正混合质量；本次未重新全链接受|
|M001 入口组合|复用，条件依赖 C 与既有领圈/角测度入口|
|A001、A002、B001、B002、C001、C002 的上述计算|AUTHOR_POSTHOC_AUDIT；准确恒等式/条件限制，尚待本次新检查者|
|M：原源排除该正混合质量|UNPROVED|
|一般 N2|UNPROVED；不能由 C 单独关闭|
|一般 X2|NOT_COVERED，本次无完整非嵌套论证|
|原 CB2D|UNPROVED；整题服务及 Lean 均 NOT_COVERED|

**唯一第一开放箭头：** 完整原固定单位平面波源，在同一实际 $q,S,\mu\$ 上排除 C 强制的正原 $\mu$ 质量混合见证，并保留上述全部强迫、端值、源余项和零集/绕数贡献。七稿目前没有提供此箭头的完整证明。

本次应提交这份准确范围的事后审计供已授权的新非主导检查者挑战；不以此自动开始下一轮研究。任何检查者新增证明仍须标为该检查者的作者工作，不能自审晋升。

## 10. 复核说明与证据限制

重现无需数值实验：按 (2.1) 逐项微分得到 (3.1)、(4.1)-(4.4)；按流体内壁法向 $-\nu$ 重做 (4.6) 和双壁 (4.12)；用远场系数 $1/\sqrt{8\pi k}$ 复核 (7.4)；展开 (7.5) 并积分 (Q_s)；以 $d\psi=j_y dx-j_xdy$ 检查 (8.4)。旧 A004 的比较必须查其点态核配对中是否出现标签导数，再用 (6.6) 核对 Fubini，不能只读 B002 的新颖性描述。

本次没有外部定理检索或新外部黑箱导入；源中引用的旧定理不因这次读了引用段就算本次读完外部原证明。Rellich、源迹和原角入口在此均按所列既有基础的范围使用，不宣称重验原 C 的十九项链。新增 C0 范围核算和跨稿非齐次平衡是本次公开可逐行检查的推导，仍属 AUTHOR_POSTHOC_AUDIT。

原 memory_search 的真实返回已保存在 `runtime/RECOVERY_PROBLEM_READ_RETURN.json`。本次只向同问题的复制 memory 追加标明 recovery/2026-10-18 的记录，不初始化替代问题。控制事件的晚暂停/缺失请求事实仅按已读 `input/CONTROL_EVENT_REVIEW.md` 的证据范围报告，不声称已检查工作区外原始私有日志；provider 取消仍 UNKNOWN。
