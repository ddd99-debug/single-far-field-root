# 按定向分开的面积公式

未独立审核。以下是 NHM-5 至 7 的延伸。对原题的实际场令
\[
 Y=u_\rho,\quad v=u_z-iku,\quad w=u/p,\quad L=\Im(\bar Y v)=\operatorname{Jac}(w),\qquad
 T=\bar\Gamma/k=w+\delta,\quad \delta=\frac{L}{k p\bar Y}.
\]
此处 $T$ 表示值平面映射，不是原来表示实流函数的字母。定义在 $Y\ne0$ 处。由 NHM-5，
\[
 J(T)=|\nabla\psi|^2 L/k^2,\quad \psi=\arg Y,\quad
 T-w=\frac{1}{k}\Im\!\left(\frac{w_z}{w_\rho}\right)w_\rho.
\]
所以在 $L=0$ 且 $Y\ne0$ 处两映射相等，在其余处具有相同定向。对任意光滑面积密度 $f$，在非奇异开片上引入一形式
\[
 \eta_f=\int_0^1 f(w+t\delta)\,\Im\big(\bar\delta\,d(w+t\delta)\big)\,dt .
\]
直接微分同伦的拉回得
\[
 d\eta_f=(f(T)J(T)-f(w)L)\,d\rho\wedge dz.
\]
且 $\eta_f$ 沿 $L=0$ 逐点为零。这一步可以取 $\operatorname{sgn}L$ 乘在两边，因对 $L$ 的符号作光滑逼近时，$\eta_f=O(|L|)$ 在 $Y$ 无零的每个紧片上控制符号的微分项。具体取有界奇函数在 $|L|\ge\epsilon$ 处恒为符号，内部导数界 $C/\epsilon$。附加项点态趋零且受常数乘 $|\nabla L|$ 控制。也可只取单个符号区域。对常数 $f=1$，还有
\[
 \eta_1=\frac{L^2}{2k^2|Y|^2}(d\psi+k\,dz).
\]
在硬壁上 $L=0$，除去 $Y=0$ 的端点后无边界积分。任意实际自由轴截口需先留在积分中。

## 非退化节点的结算

为说明其意义，本节假定子午面壳闭包不碰轴，$Y$ 在闭包的每个零点都是非退化的实二维零点。此时零点有限。$q=0$ 的壁面零点将使 $Y$ 的两个实方向导数实线性相关，因为 $\partial_\tau Y=\nu_\rho\partial_\tau q$、$\partial_\nu Y=\nu_z\partial_\tau q$；因此不在本节的非退化情形内。所有壁上 $Y$ 零点都是 $q\ne0,\nu_\rho=0$ 的高度转折点。对任一零点 $x_i$，写
\[
 n_i=\operatorname{sgn}JY(x_i),\quad
 C_i=w_i-i v_i/(2k p_i),\qquad D_i=\{x\in\mathbb C: |x-C_i|<|v_i|/(2k)\}.
\]
若 $v_i=0$ 取空圆盘。对内部点 $i$，在两种定向 $\epsilon=\pm1$ 的区域中，小孔各贡献一次圆盘，系数为 $-\epsilon n_i$。对壁面点 $i$，仅在壳侧的定向 $\epsilon=\epsilon_i$ 中贡献一次，系数为 $-\epsilon_i n_i$。准确地写，
\[
 \int_{\epsilon L>0}|L|
 \Big(\frac{|\nabla\psi|^2}{k^2} f(T)-f(w)\Big)\,d\rho\,dz
 =-\epsilon\sum_{\text{内部 }i} n_i\int_{D_i}f\,dA
  -\epsilon\sum_{\text{壁上 }\epsilon_i=\epsilon}n_i\int_{D_i} f\,dA.
\]
在壁上取材料向外单位法向 $\nu$，$\tau=(\nu_z,-\nu_\rho)$，$\partial_\tau\nu=\kappa\tau$，并令 $\sigma_i=1$ 在内壁，$\sigma_i=-1$ 在外壁。则
\[
 \epsilon_i=-\sigma_i\operatorname{sgn}\Im(\bar q\partial_\tau q),\qquad
 -\epsilon_i n_i=\sigma_i\operatorname{sgn}\kappa.
\]
两式相加完全消掉壳内普通零点，两壁仍留下有符号的圆盘。对 $f=1$，每个盘面积为 $\pi |q_i|^2/(4 k^2)$。符号看带方向曲率 $\kappa$。虽然 $\kappa\nu_z$ 在高度极大值为正、极小值为负，圆盘系数并不只由高度极值类型决定。

证明。由
\[
 T=w+\frac{v-\bar v\, e^{2i\psi}}{2ikp}
\]
可读出圆心 $w_i+v_i/(2ikp_i)$。取小正向圆，$Y$ 的首阶可逆线性项使 $\psi$ 单调变化 $2\pi n_i$，小半圆则变化 $\pi n_i+o(1)$。当 $v_i\ne0$，$L$ 首项为 $|Y|\Im(e^{-i\psi} v_i)$，两个符号交替，各自对应长度 $\pi$ 的相位区间；在每个区间 $T$ 的极限正向绕数为 $n_i$，两端均回到 $w_i$。在壁面半圆上正好只有其中一段，因为在两个端点 $Y$ 的首项与 $v_i$ 实共线。此极限在非退化线性化下有一致的一阶角导数界，故能带符号取极限。$w+t\delta$ 的极限就是从圆上一点 $w_i$ 到该圆的线段同伦，$\eta_f$ 的圆周积分是相应的带绕数圆盘积分。小孔为负向，乘 $\epsilon$ 后得到上式。$v_i=0$ 时同伦收缩，贡献为零。内部绝对可积性来自 $L=O(|x-x_i|)$、$|\nabla\psi|=O(|x-x_i|^{-1})$。

在壁上有 $Y_\tau=\kappa\nu_z q,\ Y_\nu=\nu_z\partial_\tau q$，$(\tau,\nu)$ 为正定向基，所以 $n_i=\operatorname{sgn}(\kappa\Im(\bar q\partial_\tau q))$。壳侧有 $L=-t\Im(\bar q\partial_\tau q)+O(t^2)$，$t$ 为有符号法距，给出公式。这里 $\partial_\tau\nu_\rho=\kappa\nu_z$，所以 $n_i$ 中两个 $\nu_z$ 相乘。

## 仍然缺少的推断

对一般区域，第一节的平滑同伦和带符号外微分式可在去掉零集的紧穷竭上使用。不能把第二节的有限求和直接套到轴、退化零点或实零弧情形。即使在该节的普通配置，两边的壳内积分尚未有确定大小关系。$f$ 非负时被积项仍为两个非负数之差。把 Y 的所有零点直接作为无贡献的临界值会给出错误结论。角分离的真实远端给出 $T-w=O(r^{-2})$，而光滑混合两支重叠时可达 $1/r$，见 NHM-6；上式只使用局部方程，因此本身并不排除混合或纯匹配。