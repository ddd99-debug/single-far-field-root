# N42 普通零壁的特征输运

以下是一般严格嵌套问题中的必要条件。仍未获得判定。

在 $\rho>0$，设 $Y=u_\rho=m e^{i\psi}\ne0$。局部相位只定义到常数，所有相位梯度均与此无关。以 $\tau=(\nu_z,-\nu_\rho)$ 定向，记 $\gamma_s=\Im(\bar q\partial_\tau q)/|q|^2$。当 $\nu_\rho q\gamma_s\ne0$ 时，
\[
 (\psi_\rho,\psi_z)=\gamma_s\big(2\nu_z,(\nu_z^2-\nu_\rho^2)/\nu_\rho\big),\qquad
 C=|\nabla\psi|=|\gamma_s/\nu_\rho|.
\]
事实上 $Y=\nu_\rho q,\ \partial_\nu Y=-(\kappa+\nu_\rho/\rho)\nu_\rho q+\nu_z\partial_\tau q$。实系数项对相位导数没有贡献。两壁各自成立，内壁使用单侧迹。

任一这样的零壁在子午面中都是下列两个正交方向之一的积分曲线
\[
 \psi_\rho (d\rho^2-dz^2)+2\psi_z\,d\rho\,dz=0.
\]
这是齐次二次式，$d\rho^2$ 表示 $(d\rho)^2$。在普通弧上可以以 $z$ 为参数，$d\psi/dz=\lambda=-\gamma_s/\nu_\rho=\pm C$。令 $\delta n$ 为附近积分曲线的有符号法向一阶间距，确切地说是在曲线上取一族随初值光滑移动的同族特征线，对初值求导并点乘 $\nu$。则
\[
               |q|\sqrt C\,|\delta n|=\text{常数}.                 \tag{1}
\]
内壁可从物理侧作变分，亦可对非零线场作局部光滑延伸。只用到真实侧的迹。

**推导。** 在 $\psi_\rho\ne0$ 处使用 NRM-2 坐标 $(\psi,z)$，取 $a=\Im(e^{-i\psi}u)$。在固定 $\psi$ 处的径向变动对投影值的一阶导数为零。故 $a_\psi=-\Re(e^{-i\psi}u)$，$a_z=\Im(e^{-i\psi}u_z)$。由 $\rho_z=-\psi_z/\psi_\rho$ 及三维轴对称方程，
\[
 a_{\psi\psi}+a=-m/\psi_\rho,\qquad
 a_{zz}+k^2a=C^2(a_{\psi\psi}+a).
\]
其中径向漂移项是 $Y/\rho$，在取该虚部时恰为零。沿壁 $a=a_\psi=a_z=0$。记 $D=\partial_z+\lambda\partial_\psi,\ b=a_{\psi\psi}$。则 $a_{z\psi}=-\lambda b$。对双曲方程先取 $\partial_\psi$，再用 $D(a_{z\psi}+\lambda b)=0$ 得
\[
 2\lambda Db+(D\lambda+2\lambda\partial_\psi\lambda)b=0.
\]
相邻积分曲线的角向变分 $J$ 满足 $DJ=\partial_\psi\lambda\,J$。故 $\sqrt C\,bJ$ 常数。因 $J=\psi_\rho\delta\rho$，$b=-m/\psi_\rho$ 且在同高处 $\delta n=\nu_\rho\delta\rho$，结论成立。$\nu_z=0$ 时 $\psi_\rho$ 可消失，不过原线场在该点仍光滑。此时不能用上述支撑坐标。若实际有竖直壁段，则须另验。沿竖直段 $\psi_\rho=0,\ \psi_z=\lambda$，局部取斜率 $l=d\rho/dz$，有 $l_\rho=\psi_{\rho\rho}/(2\psi_z)$。由实势方程 $\operatorname{div}(\rho m^2\nabla\psi)=0$ 得
\[
      l_\rho=-\partial_z\log(m\sqrt{|\psi_z|}).
\]
这也给出 (1)。其余点由 (1) 的切向导数连续及上述两类开集的并稠密得到。

**适用范围。** 普通弧若走近简单高度转折，$q,\gamma_s$ 仍非零，公式要求间距按 $|\nu_\rho|^{1/2}$ 消失。若走近单纯相位驻点，$\nu_\rho q\ne0$，则非零间距随 $|\gamma_s|^{-1/2}$ 增大。这两种情况相应的线场均可奇异，不能把该常数自动传过奇点。每个紧致离轴母线都有高度转折，碰轴端也不在该坐标内。即使没有奇点，周期变分和局部公式也没有直接冲突。以上推导对两支混合入射仍完全成立。
