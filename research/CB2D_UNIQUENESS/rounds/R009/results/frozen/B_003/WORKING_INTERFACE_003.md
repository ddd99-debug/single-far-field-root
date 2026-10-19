# B003 已执行计算记录

同一 R009；作者推导，未独立审查。没有原生 memory 操作。

1. 对任一原 log-cover 上的 Helmholtz 场 v，固定评价点 Q=(Z,W)，定义

   Omega_v = v_z J((Z-z)(W-w)) dz - v (Z-z) J'((Z-z)(W-w)) dw。

   直接微分给 dOmega_v=0。对原单位平面，整个 C² 上闭合，因此有整个原函数；反射差形式 chi_P=P J(eta dw-lambda dz) 的外微分却为

   P[-2 kappa J-(eta(W-w)+lambda(Z-z))J'] dz wedge dw，

   一般不零。二者必须分开。

2. 实际 alpha:s0->s 给 delta=(sigma alpha)^(-1)*alpha。将 delta 的两个坐标按产品方形同伦分离成先 z 后 w；所有坐标仍在原内障碍的真实外域。设 Az=int_alpha dz/(z-a0)，Aw=int_alpha dw/(w-bara0)。折线中间点 Q=(z_s,bar z_s) 的提升满足

   R_Q=bar R_s+Az-bar Aw=R0+Az+bar Az=log|z_s-a0|²。

   因此它确是原物理支，而非只靠坐标相同。沿先 z 后 w 折线，Omega_U 的第一段积分为 U_phys(Q)-U(sigma s)，第二段为零。后者端点 U(sigma s)=0，于是

   integral_delta a_epsilon J dz = U_epsilon,phys(Q)。

   这里需要的是产品 log-cover 上的闭形式及显式方形同伦，不是假定 delta 在 S 中围出紧区域。

3. 非局部平面 Cauchy反射的准确公式为

   R P(Q)=P(Q)+integral_delta P J(eta dw-lambda dz)。

   初端 w=W、末端 z=Z 的两个 holomorphic section 已由 sigma(s)、s 给出。普通平面 Omega 的整个 exactness 支付这个减法；不意味着反射差形式无周期。

4. 沿实际解析非退化 collar 到物理内壁开弧 I，得到具体分支迹

   g_epsilon(b)=P_epsilon(b,bar b)+integral_delta_b P_epsilon J_b(eta_epsilon dw-lambda_epsilon dz)。

   原 U 在这里的物理迹为零，但 g 不因此为零。若 alpha 改为 alpha*ell，迹改变 by integral_ell chi_epsilon-integral_sigma(ell) chi_epsilon；物理对角上它等于 Pi_epsilon+conj(Pi_opposite)。插入原完整外壁圈 gamma 则在 delta 中前后抵消。

5. 对内壁源展开，置 S=P-U=int_Gamma- Phi f。零图上

   chi_P = J(S_w dw-S_z dz)-2 a J dz。

   故实际内壁 g=P+int_Gamma- f int_delta J(Phi_w dw-Phi_z dz)。完整 E/Ec/log 及原层均保留。端点源积分采用横截逼近，绝对 Cauchy 核积分 O(1+|log epsilon|)，不能直接把路径一段放在源面上再声称绝对 Fubini。

6. 对零数据式的沿弧微分，末端 tau*a_epsilon 与初端 bar(tau)*conj(a_opposite) 都保留。代入 a=F_z+i f/(2tau)，两端的 +i f/2 与 -i f/2 精确抵消；余下是原物理 U 的零切向导数，没有新独立源行。下一步完整稿将给出 g 的法向/切向端点式及实际开弧 q 配对，不扩为整内壁。
