# 真实内外压力的二次恒等式

研究推导，未独立审核。令 $u=U_A$，$\rho$ 为离轴半径，$\tau=(\nu_z,-\nu_\rho)$。记
\[
 D=\Im(\bar u_\rho u_z),\qquad j=\Im(\bar u u_\rho),\qquad
 W=p(D+ikj),\qquad g=\sqrt\rho\, u_\rho ,
\quad L_m=\partial_\rho^2+\rho^{-1}\partial_\rho+\partial_z^2-m^2/\rho^2 .
\]
此处 $j$ 仅指径向流。$D,j,W$ 在自由轴上为一阶角模态的正则振幅，光滑且关于带符号半径为奇。所有角阶一公式可乘 $e^{i\varphi}$ 作三维验证，体积元为 $2\pi\rho\,d\rho\,dz$。

## 非线性源项和物理边值

在真实外域有
\[
 L_1j=-2D_z,\qquad
 (L_1+k^2)W=pG,\qquad
 G=L_1 D-2k^2\partial_z j
  ={4\over\rho}\Im(\bar g_\rho g_z).
\]
在任何真实零壁（包括假设匹配下的两壁）上，
\[
 j=\partial_\nu j=D=W=0,\quad
 \partial_\nu W=-p \Im(\bar q\partial_\tau q).
\]
这两个条件不涉及全局相位选择，允许 $q=0$。由于 $p_\rho=0$，$g$ 在纯问题中完全由出射场产生。

证明如下。写 $u=v+iw$，并用 $[f,h]=f_\rho h_z-f_z h_\rho$。由 $L_0 u=-k^2u$ 与 $L_1 u_\rho=-k^2u_\rho$ 得
\[
 L_1 j=2\Im(\bar u_\rho u_{\rho\rho}+\bar u_z u_{\rho z})=-2D_z,\qquad
 L_1D=-2k^2D+2[v_\rho,w_\rho]+2[v_z,w_z].
\]
第一式减去 $-2D_z$ 后使用 $u_{\rho\rho}+u_{zz}=-k^2u-u_\rho/\rho$。第二式与 $D+\partial_z j=\Im(\bar u u_{\rho z})$ 联用，得到
\[
 G=2\Im((2\bar u_{\rho\rho}+\bar u_\rho/\rho)u_{\rho z}).
\]
这正是上面的带权 Jacobian。乘 $p$ 的交换项为 $2ik\partial_z$，所以虚部恰好抵消。法向导数公式用 $(\nu,\tau)$ 基行列式为 $-1$，在壁上 $\partial_\tau u=0$，且 $\nabla^2u(\nu,\tau)=\partial_\tau q$。全部计算均可在外侧光滑极限中进行。

## 外域的符号和壳内的消去

对 $s=u-p$，有精确分解
\[
 W=k s_\rho+p\{\Im(\bar s_\rho s_z)+ik\Im(\bar s s_\rho)\}.
\]
括号及其一阶导数在远处为 $O(r^{-2})$。若 $s$ 具有球面两端渐近 $r^{-1}(e^{ikr}a_++e^{-ikr}a_-)+O(r^{-2})$（光滑角幅并可微分至所需阶），则 $W$ 的两端振幅为 $\pm ik^2\sin\theta\,a_\pm$，$\theta$ 是由正轴量起的角。在原问题 $a_+=F/(4\pi),\ a_-=0$。平滑混合修正 $Hh$ 在入射支贡献 $a_-=-2\pi h(-\hat x)/(ik)$，所以即使其支撑避开两极，只要 $h\ne0$ 仍能在 $W$ 中检出入射支。这一点不依靠高角阶区分。
    
$G=O(r^{-3})$，因为上式中的两个二阶最高径向项互为实比，$u$ 可换成 $s$，轴附近 $s_\rho=O(\rho/r^2)$。对 $W$ 用三维 Green 公式取虚部。在任一真实外域 $G_D$，外端和墙端给出
\[
 -\int_{G_D} jG\,dx=k^4\int_{S^2}\sin^2\theta\,(|a_+|^2-|a_-|^2)\,d\hat x .
\]
对实际纯入射右端严格为正，由 Rellich、平面波不为零及远场连续性可证。对匹配壳 $\Omega$ 有
\[
 \int_\Omega jG\,dx=0.
\]
后一个等式自身不强迫 $g$ 或其 Jacobian 为零。只要两壁为零，$j=\partial_\nu j=D=0$，对 $L_1$ 分部积分立即得到
\[
 \int_\Omega jG=\int_\Omega(-2D D_z-2k^2 j j_z)=0 .
\]
因此它同样适用于任意真实混合匹配。特别不能把单个外域的严格符号用于有两端的有限壳。

## 壁面交换项

若 $T_\rho=\Im(\bar g g_z)$、$T_z=-\Im(\bar g g_\rho)$，则 $T$ 局部存在，$\Delta_2 T=\rho G/2$。这是由 $g$ 满足平面实势方程 $\Delta_2g+(k^2-3/(4\rho^2))g=0$ 得到。$g=\sqrt\rho\,\nu_\rho q$ 在壁上成立，但法向导数还含 $\sqrt\rho\,\nu_z \partial_\tau q$。准确的导数为
\[
 \partial_\nu T=-\rho\nu_\rho^2 \Im(\bar q\partial_\tau q),\qquad
 \partial_\tau T=\rho\nu_\rho\nu_z \Im(\bar q\partial_\tau q).
\]
故 $T_\rho=\rho\nu_\rho(\nu_z^2-\nu_\rho^2)\Im(\bar q\partial_\tau q)$。局部没有使这个量恒为零的条件。该流在环体上也不应擅自取全局单值。
