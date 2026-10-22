# C1：有限实控制的抛物线面板—直角连接折线探针

2026-10-22（香港时间）；sub5，同一已释放 C1 份额。执行
`tasks/helper_physical_multi_control_geometry_20261022.md`。

**证据等级：下述新构造和论证全部是 ADVICE / UNVERIFIED。**
没有提交事实、启动角色、申请 gate、运行数学计算或改动主控记录。

**本次返回一个具体的有限连通远树主导模型，不返回实际物理实现定理。**
短面板的中心放在同一焦点抛物线上；相邻面板以斜率 `dx/dy=+1,-1`
的两段折线相连。所有面板均直接看到原单位平面波，也看到中央球。
连接段的原入射几何光线至多反射两次，均避开中央球和其余面板。
在明确写出的面板 Fresnel 主导映射上，给出全部 SECTION 控制的
全模态近似、真实位置参数、定量实秩和基点邻域余量。

**第一未证箭头**是这条完整多节点折线的实际原入射输出接近该主导映射。
它有两个尺度：面板长 `sqrt(R)`，连接段长 `R`；面板两端节点在
`R` 缩放后合并，不能直接套用现有两臂的紧致锥面族证明。
原平面照射、全出射返回、正厚度转移、最终中央两壁端口仍逐项未付。
本次建议 **零个新独立证明工人探针**；不把这个更大的延伸包装成
已经比在途 C2 小的任务。

## 1. 实际复用及来源

完整读取了 native `1a8e9272aeee0a0b` 的陈述。使用其中固定的
`q0,Q_psi,X_L,C0,rho_*,L_c` 和 `M=2N+4`，特别是

\[
 C_0Q_\psi=e_\psi,\qquad
 g_\lambda=q_0-\sum_\psi\lambda_\psi Q_\psi,
 \quad |c(g_\lambda+v)-\lambda|\le L_c\|v\|_L.
 \tag{1}
\]

完整读取 native `64f1f0a8e3cfe9d0` 的陈述。其 `p+h` 全源组件和
非零 incoming 补偿已经接受；它不实现原 `p`，本件不重证它。

历史主来源是最小修订完整稿
[R019](../../materials/history-preservation-20261021/by-id/R019.md)：
定向阅读 Module III §§1–8、IV §§2–4；特别是 III §6 的真实半径控制，
III §8 的完整局部场逼近，IV 的联合方程。另读
[C093 PHYSICS 审查 §§6–7](../../materials/history-preservation-20261021/counterexample-evidence/C093_reviews__PHYSICS__candidate_001__REVIEW.md)，
沿用 [C093–C095 接口账本](c093_c095_positive_interfaces.md) 对原审查、
绑定和 C095 最小勘误的准确范围，不把本次定向阅读说成全稿重审。

旧三维机制是：固定非零实际盘响应 `C_(beta,a)`，用有限 `4J` 个环面
的**实半径偏移**实现

\[
 z=Jm\{e^{i\alpha}+e^{-i\alpha}
       +e^{i(\pi/2+\gamma)}+e^{i(\pi/2-\gamma)}\},\quad
 \alpha=\arccos\frac{\Re z}{2Jm},\quad
 \gamma=\arccos\frac{\Im z}{2Jm}.
 \tag{2}
\]

密度由同一原平面下的完整方程求出；不是自由复振幅。原实际块逆支付
环面交互，按顺序固定方向、管径、数量、分离常数，最后取一个有限大 R。
本件复用 (2) 和这个顺序；不移植三维面积、衰减或轴对称逆估计。

[原二维照射建议](original_connected_illumination_construction.md) 已提出
`sqrt(R)` 面板和相邻方向分裂；本次新增的是具体连接布局、光线路由、
一个无需全圆方向的显式全模态逼近，以及对实际 SECTION 的秩/基点余量。
[平面历史覆盖](planar_positive_history_coverage.md) 的 R001 完整比较域、
R013 共同壁芽、R014 固定种子余核、R016 全核前提等范围保持不变。

读取了 max3 的 [225515Z 完整报告](../../worker_report/max3/20261021T225515Z.md)，
其 [精确 tip/有限树稿](../../workers/max3/drafts/C2_connected_primitive/exact_tip_transition_and_finite_tree_remainder.md)
的完整陈述，以及 [实际返回稿](../../workers/max3/drafts/C2_connected_primitive/actual_screen_inverse_and_return.md)
的几何、范数和均匀族部分。没有把作者稿或正在进行的整体验证当作接受。
C2 的完整 node 残差、C3 的整件 outgoing-only 返回不在这里重证。

仅为规范核查另读了 NIST DLMF
[10.12.1–3](https://dlmf.nist.gov/10.12)（复参数生成式）和
[10.17.5](https://dlmf.nist.gov/10.17#E5)（固定阶、指定扇区 Hankel 渐近）。
以下有限方向估计和几何论证直接展开，不调用一个未读的实现定理。

## 2. 先固定需要达到的误差，而非只检查形式参数数目

先在 `k=1,d=e1` 的归一化坐标工作；第 9 节恢复原 k,d。
记 `C_Q` 为 `lambda -> sum lambda Q_psi` 到 `X_L` 的范数，
`K_0=||C0||_(X_L->R^M)`。取有限正数 r 和 epsilon，使

\[
 C_Qr<\rho_*/4,\qquad
 0<\varepsilon<\min\left\{
 \rho_*/16,\ \frac r{32(1+L_c)},\
 \frac1{8(1+K_0)},\ \frac r{16(1+K_0)}\right\}.
 \tag{3}
\]

以下整个构造在 `|lambda|<=r` 上进行，且方向、复制数和最小角间隔
全在 R 增长之前固定。目标是一个实物位置参数化的主导映射 `G`，满足

\[
 \sup_{|\lambda|\le r}\|G(\lambda)-g_\lambda\|_{2L}
 +\sup_{|\lambda|\le r}
   \|D_\lambda G+D_\lambda(\textstyle\sum\lambda Q)\|
 <\varepsilon.
 \tag{4}
\]

第二范数是 `R^M -> X_(2L)` 算子范数。(4) 不是有限模态匹配。
它给实际已接受的 `C0` 一个定量方阵；也同时支付基点残差。

## 3. 在一个固定小角区间内的有限全模态合成

这一段只构造明确的有限系数，不把系数当作物理旋钮。
令 `A=2L`，`v(alpha,x)=exp(i(cos alpha,sin alpha).x)`。
按 SECTION 的全部整数模态规范，

\[
 v(\alpha)=\sum_{n\in\mathbb Z}
 \frac{i^{|n|}e^{-in\alpha}}{2^{|n|}|n|!}\psi_n,
 \quad
 \|v(\alpha)\|_A\le B_s:=2\exp((A/2)e^s)-1
 \quad (|\Im\alpha|\le s).
 \tag{5}
\]

因此 alpha 到 `X_A` 的映射整解析。固定
`alpha_c=5pi/4`，`D=2pi`，`S=4pi`。在整个实区间 `[0,2pi]`，
Cauchy 估计给 Taylor T 阶余项上界 `B_S 2^(-T)`。
对 s 阶导数采用**有限差分恒等式**

\[
 D_{s,h}v=h^{-s}\sum_{j=0}^s(-1)^{s-j}{s\choose j}
 v(\alpha_c+jh)
 =\int_{[0,1]^s}v^{(s)}(\alpha_c+h\sum t_j)\,dt.
 \tag{6}
\]

这里是在纸上指定有限系数，未运行数值差分或脚本。
由半径 1 的 Cauchy 界，

\[
 \|D_{s,h}v-v^{(s)}(\alpha_c)\|_A
 \le sh B_1(s+1)!.
\]

故用 (6) 替代 Taylor 各阶后，对全部实 alpha 同时有

\[
 \|v(\alpha)-P_{T,h}(\alpha)\|_A
 \le B_S2^{-T}+hB_1\sum_{s=1}^T s(s+1)D^s.
 \tag{7}
\]

选择整数 `T>=1` 使第一项小于给定 `eta_app/2`，再选

\[
 0<h<\min\left\{\frac{\pi}{96(T+1)},
 \frac{\eta_{\rm app}}{2B_1\sum_{s=1}^T s(s+1)D^s}\right\}.
 \tag{8}
\]

所有方向 `alpha_c+jh` 都在同一个固定小角区间内；最小间隔 h 已固定。
这给显式有限构造，虽可能极不经济，不依赖有限低模态 Vandermonde
逆后未受控的尾部。

令 `F0=q0-p`，`F_psi=-Q_psi`。每个有限 Bessel 场
`J_|n|(r)exp(in theta)` 是

\[
 i^{-|n|}(2\pi)^{-1}\int_0^{2\pi}
 v(\alpha)e^{in\alpha}\,d\alpha.
\]

于是 `F_b=int v(alpha) dmu_b(alpha)`，其中 mu_b 是明确的有限复测度：
有限三角多项式密度，F0 另含 `-delta_0`。
记 `W_b=||mu_b||_TV`；这些数可直接用有限模态系数绝对值和加 1 控制。
定义

\[
 a_{b,s}=\frac1{s!}\int(\alpha-\alpha_c)^s\,d\mu_b(\alpha),
 \qquad
 b_{b,j}=\sum_{s=j}^T a_{b,s}h^{-s}(-1)^{s-j}{s\choose j}.
 \tag{9}
\]

(9) 是有限初等积分的精确公式。于是
`A_b=sum_(j=0)^T b_(b,j)v(alpha_c+jh)` 满足
`||A_b-F_b||_A<=W_b eta_app`。
取 `W=1+W0+(r+1)sum W_psi`，令 `eta_app<epsilon/(4W)`，则

\[
 p+\sum_j z_j(\lambda)v(\alpha_c+jh),\qquad
 z_j(\lambda)=b_{0,j}+\sum_\psi\lambda_\psi b_{\psi,j}
 \tag{10}
\]

在值及一阶实参数导数上距 `g_lambda` 小于 `epsilon/4`。
特别是直接 p 一直保留，只合成 `q0-p-sum lambda Q`。
巨大但有限的系数以后用有限面板数支付，不声称被动面板能任意放大。

## 4. 同幅 Fresnel 面板与无同向重叠的真实相位控制

对一个输出方向 `omega=-u`，写

\[
 u=(\cos\theta,\sin\theta),\quad
 n=(\cos(\theta/2),\sin(\theta/2)),\quad
 t=(-\sin(\theta/2),\cos(\theta/2)),\quad
 \eta=\cos(\theta/2).
\]

所有 theta 在 `(pi/6,pi/3)` 内。真实面板中心为 `P+tau n`，
`P=r_pan u`；半长固定为

\[
 \ell=\frac {a_F}\eta\sqrt {r_{\rm pan}},\qquad a_F=1/4.
 \tag{11}
\]

取完整直线的平面电流 `-2i eta p` 作为**比较电流**，不是实际有限树电流。
`Phi=iH0^(1)/4` 和 `s=-S current` 给其中央主导项

\[
 -m\,e^{i[(1+\cos\theta)r_{\rm pan}+2\eta\tau]}v(\pi+\theta,x),
 \quad
 m=\frac{e^{-i\pi/4}}{\sqrt{2\pi}}
       \int_{-a_F}^{a_F}e^{iv^2/2}\,dv.
 \tag{12}
\]

具体相位展开是，面板坐标 `s=sqrt(r_pan)u_0` 时，
`y1+|x-y|=(1+cos theta)r_pan+2eta tau-u.x+eta^2 u_0^2/2+O(r_pan^(-1/2))`。
所有局部复紧集和有限阶目标导数、每个有界 tau 一阶导数均可在此
**比较电流积分**中展开。有限附着屏的真实场仍未识别为 (12)。

因 (11) 把 `eta u_0` 的端点固定为 `+-a_F`，m 与 theta 完全无关。
例如 `Re m>=a_F/sqrt(pi)>0`，故 `m0=|m|>0` 有明确余量。
这避免假设可自由调面板振幅。

对 (10) 的每个 j，选整数 `J_j>=1` 使

\[
 \sup_{|\lambda|\le r}\max(|\Re z_j|,|\Im z_j|)<J_jm_0.
 \tag{13}
\]

用 (2)，取 `m=m0`，每相复制 J_j 次。于是
`alpha_j,gamma_j` 位于 `(pi/3,2pi/3)`，相位及其一阶 lambda 导数
连续有界，穿过 `z_j=0` 也没有换 argument 的问题。

同一 j 的 `P_j=4J_j` 个方向**不取相同**。给它们不同角偏移

\[
 \delta_{j,l}=\delta\frac{2l-P_j-1}{2P_j},\quad 1\le l\le P_j,
 \qquad \theta_{j,l}=\pi/4+jh+\delta_{j,l}.
 \tag{14}
\]

先令 `delta<h/4`，再缩小 delta 支付下面的误差；整个过程在 R 之前。
组内间距为 `delta/P_j`，组间距至少 `h-delta`。
每个复制面板的半长都按自己的 eta 取 (11)，故幅度仍为 m0。

由 (5) 的角导数级数，可取
`D_A=2 sum_(n>=1) n(A/2)^n/n!` 作为实角 Lipschitz 常数。
若每个复制相位为 `vartheta_l(lambda)`，定义有限数

\[
 K_{\rm ph}=m_0\sum_l\left(1+
         \sup_{|\lambda|\le r}\|D\vartheta_l\|\right).
\]

再取 `delta D_A K_ph<epsilon/4`，则拆分方向在值及实参数导数上的
总误差小于 `epsilon/4`。这控制所有模态，且不将同向阴影藏进计数。

取离散无穷序列

\[
 R=2\pi q-\arg(-m)>0,\qquad q\in\mathbb N,
 \qquad
 r_l=\frac R{1+\cos\theta_l},\quad
 \tau_l(\lambda)=\frac{\vartheta_l(\lambda)}{2\eta_l}.
 \tag{15}
\]

arg 只对固定非零数 `-m` 选择一次。于是 (12) 的系数恰为
`m0 exp(i vartheta_l)`。这由**面板法向实位移**产生；连接节点随端点
一起实移动。有限 J 的幅度不是一块面板的任意幅度。
全部 tau、D tau 对 R 一致有界。

主导图现在完全指定：

\[
 G(\lambda,x)=p(x)+m_0\sum_l e^{i\vartheta_l(\lambda)}
                      v(\pi+\theta_l,x).
 \tag{16}
\]

(10)、(14) 给 (4)，实际可保留小于 `epsilon/2` 的余量。
有限面板比较电流与 (16) 的大 R 误差另外为 `O(R^(-1/2))`；
它可取小，却不等于完整实际 PDE 误差可取小。

## 5. 完全指定的连通平面树

将所有 theta_l 按严格递增排序，重新编号 `1,...,P`。
令 `t_l=tan(theta_l/2)`，未移动面板中心为

\[
 P_l=\left(\frac R2(1-t_l^2),\ Rt_l\right),\qquad
 |P_l|+(P_l)_1=R.
 \tag{17}
\]

令 `A_l=P_l+tau_l n_l-ell_l t_l^vec` 为下端点，
`B_l=P_l+tau_l n_l+ell_l t_l^vec` 为上端点；这里 `t_l^vec`
是第 4 节的单位切向量，与标量 `t_l=tan(theta_l/2)` 区分。
面板就是闭线段 `[A_l,B_l]`。

对每个相邻对，写 `B_l=(X,Y)`、`A_(l+1)=(X',Y')`，设置

\[
 V_l=\left(\frac{X+X'+Y'-Y}{2},
            \frac{X'-X+Y+Y'}{2}\right).
 \tag{18}
\]

加入 `[B_l,V_l]`、`[V_l,A_(l+1)]`。它们分别满足 `dx/dy=+1,-1`。
完整 T 是这些面板和连接段的并。**没有另藏一条远端 trunk 或公共臂。**

因为固定角间隔为正，面板中心的 y 间隔是 `c_l R`，而面板长为
`O(sqrt(R))`、位移为 `O(1)`。故所有充分大 (15) 中的 R，同时满足

\[
 Y'>Y,\quad X'<X,\quad -3/4<(X'-X)/(Y'-Y)<-1/8.
 \tag{19}
\]

这里的常数可由所选小角区间再留裕度；所需 R 的下界由明确的有限
中心差、端点长和 tau 界决定。不是一边让角间隔趋零一边取 R。
例如先要求每个相邻 y 中心差大于四个相邻端点误差的和，再对
`Delta X+(3/4)Delta Y`、`Delta X+(1/8)Delta Y` 作同样有限检查即可。

(19) 保证 `Y<V_y<Y'`、`V_x>X>X'`。T 是一个 y 单调的简单折线弧，
也是有限树，所有边都是唯一图 `x=f_R(y)` 的一部分，`|f_R'|<=1`。
整个树留在 `x>cR,y>cR`，远离固定中央球。
任一固定有限 R 下，可对这个嵌入弧取足够薄、拐角圆滑的管状邻域，
得到有一个完整 C-infinity Jordan 边界的连通远材料。
这仅是几何合法性；其散射收敛和控制导数尚未证明。

## 6. 遮挡、交叉几何光线和连接段的完整检查

**原入射。** 每条水平线与 T 至多相交一点。原 `p=exp(ix)` 从左向右，
所以每个面板的整个开段都在直接照射面上，没有另一个面板或连接段
先挡住原波。正厚度会要求保留端点裕度，但不改变面板内部的宏观可见性。

**面板到中央。** 抛物线为 `x=R/2-y^2/(2R)`。每个未移动面板在其
切线上，位于抛物线右侧；(18) 的两腿也在这段抛物线右侧。
从较高角面板 P_j 指向原点的线，在任何较低 y 上均严格位于
该抛物线左侧；例如其在 `0<=y<y_j` 的 x 值是 `y cot theta_j`。
移动后，固定不相邻面板/连接段的间隔仍为正的 `cR`；在自身下端点
处，光线与端点的 x 差为 `ell/(2 sin(theta/2))+O(1)`。
所以对固定中央球、全部有界 tau，整个输出光束的相关驻相通道
在充分大 R 时都无遮挡。相近但固定的不同方向在此真正有作用。

**连接段直接相位。** 对中央目标 x 固定，源相位为
`y1+|x-y|`。在 +45 度腿上沿向上单位切向的导数趋于
`(1+y1/|y|+y2/|y|)/sqrt(2)>0`；在 -45 度腿上趋于
`(-1-y1/|y|+y2/|y|)/sqrt(2)<0`。由于树在固定第一象限紧锥内，
两者有一致正距离离开零。每个直段的中央驻相点均在该段之外。
它们的平面比较电流中央积分可分部积分为 `O(R^(-1/2))`。
这个直接相位检查**并不足以删除二次反射**，所以下面继续逐条追踪。

**所有原入射几何反射。** 第 l 个连接单元的下腿 `dx/dy=+1`
把 e1 反射为 e2。其 x 坐标在 `[X,V_x]`，同一个连接单元的上腿
覆盖 `[X',V_x]`，所以这条竖直光线必先撞该上腿，再变为 `-e1`。
它在同一个 y 间隙水平向左离开。

原 e1 直接撞上腿时变为 `-e2`。若反射点 `x>=X`，它先撞同单元
下腿，再变为 `-e1`。若 `X'<=x<X`，它向下漏出；整个更低的树
都位于 `x>=X`，故不再碰任何面板或连接段。
漏出的竖直线仍有 `x>=cR`。两次反射的水平线有 `y>=cR`。
所以这些光线都不照射中央球；也不向别的面板增加一个 O(1)
几何入射。面板本身的反射方向为 `-u_l`，已由上一段证明无碰撞。
这枚举的是**原 e1 几何光线**，不是声称完整场只有这些光线。

**一般普通反射的一个附加正面检查。** 在图的左侧，流体法向
`n=(-1,f')/sqrt(1+f'^2)` 给每次反射
`Delta v_x<=0`、`|Delta v_y|<=-Delta v_x`；右侧相反。
连续两次非顶点反射之间的直线，其 y 落在两个反射点之间，不能绕过
全图端点再回来，因此同一普通光线的所有反射保持在同一侧。
在包围矩形宽 W、高 H 内，`v_x>=1/2` 和 `v_x<=-1/2` 的阶段各至多
停留 `2W`。中间 `|v_x|<=1/2` 时 `|v_y|>=sqrt(3)/2`；若 v_y 换号，
则 `|Delta v_y|>=sqrt(3)`，与这阶段 v_x 总变化至多 1 矛盾。
故中间阶段至多 `2H/sqrt(3)`。普通光线总停留至多
`4W+2H/sqrt(3)=O(R)`，排除了普通周期陷阱。

这项纸上 ray 检查不是全 Friedrichs resolvent 定理：顶点传播、
几何锥链、任意次数衍射、阴影过渡、两个面板端点的相互作用以及
晚时 remainder 都未因此消失。尤其不能从“几何次级波不撞面板”
推出完整交叉算子范数趋零。

## 7. 定量实秩和真正覆盖基点的主导可达范围

设 `E(lambda)=G(lambda)-g_lambda`。把 `C0` 作用于**整个局部场**，得

\[
 B(\lambda):=C_0(G(\lambda)-q_0)
       =-\lambda+C_0E(\lambda),\qquad
 \|DB+I_M\|<K_0\varepsilon<1/8.
 \tag{20}
\]

因此这个实际 M 参数位置族的主导图有

\[
 \sigma_{\min}(DB)\ge7/8,\qquad |\det DB|\ge(7/8)^M.
 \tag{21}
\]

这是明确的 **M x M 实方阵** 的非零行列式余量，不是
“每复模态有两个控制”的计数。lambda 经 (2)、(15)、(18) 改变真实
边界位置；(21) 也说明这些位置变化在主导响应上至少有 M 个独立方向。

值误差还给 `|B(0)|<r/16`。对任意 `|b|<=r/2`，在 `|lambda|=r`
上，`-lambda-b+t C0E(lambda)` 不为零，故 B 的像含 `B_(r/2)(0)`。
亦可用 `||DB+I||<1/8` 证明整个球上的双 Lipschitz 下界。
这覆盖原点周围的实控制邻域，不只是未知基点附近的局部秩。

更直接地，由已接受 (1)、(3)，整个 G 族在 SECTION 输入球内，且

\[
 |c(G(\lambda))-\lambda|\le L_c\varepsilon<r/32,
 \quad
 \lambda\cdot c(G(\lambda))>31r^2/32\quad(|\lambda|=r).
 \tag{22}
\]

所以主导族具有非零兼容度及明确的全边界余量。若实际照射及最终
联合返回误差控制在另留的若干 epsilon 内，这个余量可继续使用。
目前没有证明这些 PDE 误差小，因此 (22) 只是主导模型的结论。
有限维位置族也没有被说成覆盖 X_L 的一个无限维开球。

## 8. 必须支付的精确分析接口；为什么现有两臂结果不能自动接上

对 (17)–(18) 的**整条**折线，令 `s_T[f]` 是全 Dirichlet/Friedrichs
实际出射解。首先需要

\[
 \delta_R=\|p+s_{T_{R,\lambda}}[p]-G(\lambda)\|
       _{C^1(\overline B_r;X_{2L})}\longrightarrow0.
 \tag{23}
\]

这是一个指定几何、指定原负载和指定输出的问题。它必须包含两个面板
端点、每个直角折点、所有连接段上的完整电流、二次几何反射和无限次
衍射/重复散射。可将真实解减去 (12) 的面板比较源和完整连接段比较场，
把**整个**残差送入实际 inverse-output pairing；不能只估自由 tip。
这里没有证明残差 norm 小，也没有用“连接段非驻相”代替配对估计。

现有 C2 的精确半线/Fresnel 电流及积分性缺陷可作为待重建的局部工具，
但不是 (23)。现有两臂稿的 `m_tilde=(1+m)/2` 包含延长的整臂；本件
两端都截短的面板主导系数是 (12) 的 m，不能逐片照抄 m_tilde。
每个面板的节点距离 `2ell=O(sqrt(R))`；R 缩放后它们的距离趋零。
而两臂返回稿的统一 conic-family 论证使用缩放后顶点的正分离。
即使本件普通 ray 逃逸成立，也尚未得到该稿所需的完整锥链、统一
传播和晚时误差条件。需要明确处理 `sqrt(R)` 端点簇与 `R` 传播，
不能声称“有限多个节点，所以同一个定理立即适用”。

其次，对同一个 T、同一个参数族，真正的中央出射空间 W_a 还需

\[
 \epsilon_R=\|s_{T_{R,\lambda}}\|
   _{W_a\to C^1(\overline B_r;X_{2L})}\longrightarrow0,
 \tag{24}
\]

其中 W_a 的范数是固定中央包围圆上的完整兼容 Cauchy 范数。
实际源坐标、源法向导数和物理参数导数按消费者需要保留。
C3 现有整件两臂输出的范围是各一阶参数导数；本件也只要求 C1，
不增加不需要的 mutual second-control derivative。
**(24) 只用于 outgoing w，不能用于正则 Q。**

在一个已经满足 (23)、(24) 严格余量的有限 R 后，才选择正厚度 h。
需要对这一完整多节点族证明 `h -> 0` 的照射和 W_a 返回映射在相同
C1/全模态规范中的收敛，保持所有面板位置参数；不得先令 h=0 后
宣称已得到原题的光滑实体。

这些是下一步的具体实际输出义务，不是新造一个任意条件逆证书。
本件没有为 (23) 或 (24) 开 gate，也没有把它们拆成礼仪性小事实。

## 9. cutoff 比较、最终拓扑和本次出口

历史 R019 IV 的完整 off-root 图明确含
`S_C[w+cQ]`，并以固定正则球模态的真实远场衰减支付 cQ；它没有
把任意局部 v 当作远负载。新
[cutoff 建议](../../control/ARCHITECTURE_CONTROL_CUTOFF_20261021T2314.md)
改为在中央环内保留 `chi sum cQ`，将
`sum c(Delta+1)(chi Q)` 全部留作 off-root 强迫，而远端只接 outgoing w。
这是与旧未截断图不同的账目组织；与旧联合度数机制兼容，但本件不
宣称它已经证明了完整强迫族。根处 `c=0` 必须精确消掉全部强迫。

本件远 T 是连通的，薄化后远材料也可连通；它仍与中央内、外壁分离。
原题最后需要两个完整连通 Jordan 障碍及它们整壁上的同一物理零场。
把此远树连到中央会穿越/改变局部 SECTION 的完整零壁及 cutoff 环；
现有构造没有支付那些端口、背面、封端和新的源。不能加细桥后默认
原共同零壁保留，也不能把两障碍共享的远材料开壁芽带入最终原题而
不处理 R013 的刚性。最终拓扑箭头与 (23) 的远树照射箭头严格分开。

恢复物理坐标用 `y=k O^T x, Oe1=d`：位置和厚度均乘 `1/k`，
场按 y 合成，真实入射仍为系数恰好一的 `exp(ik d.x)`。
远场若最终存在，应使用同一个二维规范
`F_phys(theta)=k^(-1/2)F_norm(O^T theta)`。
本件没有构造最终散射场，所以不声称任何完整远场相等。

**交接建议：零个新独立证明探针。** 已得到可供下一自然交接判断的
具体远树与主导控制图；最小未付物理问题是 (23) 中端点簇、直角连接
和实际完整逆的组合，尚不能诚实称为比当前 C2 节点任务更小。
先保存这个布局，待在途 C2/C3 完整结果自然返回后判断哪些局部工具
真正可复用。正面进展是消除了本主导模型中的同向遮挡、形式秩及
无基点余量这三项架构缺口；没有消除原题的实际 PDE 或最终端口缺口。
