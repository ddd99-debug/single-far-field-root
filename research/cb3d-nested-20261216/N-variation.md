# 横向导数沿全部径向流体区间的变差

研究推导，未独立审核。与 N31 的定向单弧法不同，本节把所有分支一起积分，不选择连续的节点域。记 $\mathcal O$ 为真实壳 $\Omega$ 的正半径子午面，$\nu$ 指向材料外，$\tau=(\nu_z,-\nu_\rho)$，$\sigma_B=+1,\sigma_A=-1$。$\partial_\tau\nu=\kappa\tau$。在本节积分区域上，墙的外法向为 $\sigma_D\nu$。令 $f$ 是 $U$ 或任意非零实相位投影，也可以先对两个实分量作任意常实线性变换。以下绝对值为欧氏范数。$Q=\partial_\nu f$，$Y=f_\rho$，$m=|Y|$。
\[
 M(z)=\int_{\{\rho:(\rho,z)\in\mathcal O\}} m(\rho,z)\,d\rho .
\]
这是所有径向弦上 $f$ 的总变差之和，积分没有遗漏柱权。其由来是阶一算子恰为散度形式
\[
 L_1=\partial_\rho(\partial_\rho+\rho^{-1})+\partial_z^2.
\]
令 $\mu=(L_1+k^2)m$ 表示开子午面内部的分布。它是非负有限测度。对任意实测试函数 $\chi\in C_c^\infty(\mathbb R)$，有
\[
\begin{split}
 \langle M''+k^2 M,\chi\rangle
 ={}&\int_{\mathcal O}\chi(z)\,d\mu
  +\int_{\text{壳内自由轴}}\chi(z)|(f_{zz}+k^2 f)(0,z)|\,dz\\
 &-\sum_{D=A,B}\sigma_D
 \int_{\{Y\ne0\}\cap\Gamma_D}\operatorname{sgn}(\nu_\rho)
          \partial_\tau\big[\nu_z |Q|\chi(z)\big]\,ds\\
 &+\sum_{D=A,B}\int_{\{Y=0\}\cap\Gamma_D} \chi(z)|\partial_\nu Y|\,ds .
\end{split}                                                     \tag{1}
\]
$\Gamma_D$ 在式中指 $\rho>0$ 的完整母线。最后一项并不按内外壁作有向相减，它是从壳内取单侧范数的导数所得。未假定高度转折有限。当 $Y$ 是原复振幅，在 $Y\ne0$ 处 $d\mu=|Y||\nabla\arg Y|^2\,d\rho\,dz$。若 $f$ 是实投影，正则实零弧的贡献为 $2|\nabla Y|\,ds$。不必假设这些是全部贡献。

**证明。** $Y$ 满足 $(L_1+k^2)Y=0$。在内紧集以 $m_\epsilon=(|Y|^2+\epsilon^2)^{1/2}$ 正则化。链式法则给出凸 Hessian 与两个导数的非负收缩，附加项 $(k^2-\rho^{-2})\epsilon^2/m_\epsilon$ 在该紧集上趋零。即得到正分布和内部公式，实正则弧上直接取梯度跳量。写 $J=(m_\rho+m/\rho,m_z)$。真实轴附近由三维光滑偶性 $Y=O(\rho)$，包含壁端的邻域也成立，可由局部光滑延拓后对旋转平均得到。故 $m,J$ 有界。对离开边缘的平行内区作散度积分或用线性距离截断，可知 $\mu$ 在有界区域靠近边缘的总量也有限。具体地取一层厚 $\epsilon$ 的边界带，从零到一光滑过渡的截断之一阶导数为 $O(1/\epsilon)$，带面积为 $O(\epsilon)$，故内部正测度的截断积分一致有界。

对 $\chi$ 分部积分，右端边界项为
\[
  m n_z\chi' - (J\cdot n)\chi.
\]
这个公式可先对散度用内距离截断，再对 $m_z\chi'$ 作一次普通分部积分。边界带法向平均趋向单侧迹。确切地说，在每个光滑壁点 $Y\ne0$ 时取普通导数；若 $Y=0$，沿 $x-tn$ 入内，$Y(x-tn)=-t\partial_nY(x)+O(t^2)$，故 $\partial_n m$ 的单侧极限为 $-|\partial_n Y|$。若一阶项也为零，法向导数绝对值至多 $|\partial_nY(x-tn)|\to0$，采用几乎处处导数即可。端角处用有界性删去长度趋零的壁弧。自由轴的 $m_\rho+m/\rho$ 极限为 $2|f_{\rho\rho}(0,z)|=|(f_{zz}+k^2 f)(0,z)|$，符号由 $n=-e_\rho$ 给出。

在壁上 $Y=\nu_\rho Q$，且 $\partial_\nu Y=-(\kappa+\nu_\rho/\rho)\nu_\rho Q+\nu_z\partial_\tau Q$，这是带两个主曲率的法向 Hessian 公式。代入得 $J\cdot\nu=\operatorname{sgn}(\nu_\rho)\partial_\tau(\nu_z|Q|)$ 于 $Y\ne0$，用 $\partial_\tau z=-\nu_\rho$ 得 (1)。

**压力高度项。** 若壁上只有有限个简单的高度转折点 $x_i$，且 $Q$ 非零几乎处处，离轴转折对 (1) 的贡献为
\[
 2\sigma_D\operatorname{sgn}\kappa_i\, |Q_i|\,\delta_{z_i}.
\]
若碰轴且端点为普通非零曲率，另有 $\sigma_D\operatorname{sgn}\kappa_i\, |Q_i|\,\delta_{z_i}$ 于各轴端。事实上壁上可按 $\nu_\rho$ 符号分段积分，内部跳量再乘以 $\nu_z$，用 $\partial_\tau\nu_\rho=\kappa\nu_z$ 即得。轴端按 $\tau$ 定向从上极出发向下极，到端点时 $\nu_z=\pm1$。若某处 $Q_i=0$，该项为零。无需这些额外假设即可用 (1) 本身。

**正性及限制。** 对不碰轴、仅有普通转折的配置，记转折权重的外减内分布为 $P$，包括因子 $2$ 及曲率符号。则
\[
 M''+k^2 M-P\ge0,\qquad
 \int e^{ikz}d\mu=-\widehat P(-k).
\]
后式用测试函数在壳的紧投影上等于 $e^{ikz}$ 得到。故高度项直接由真实压力与全部正变差相连。这个推导对混合真双壁同样成立，并无仅凭正性就能排除壳的结论。

## 真纯入射提供的无穷远标定

对原复 $Y$，考察未截去外端的实际外域。写 $a(c)=F(\theta)/(4\pi)$，$c=\cos\theta$。磨去全柱发散的主项后，在 $|z|$ 充分大时有
\[
 \lim_{R\to\infty}\left[\int_0^R |Y|\,d\rho-k|a(0)|\log R\right]
 =-k|a(0)|\log |z|+k\int_0^1\frac{|a(\pm t)|-|a(0)|}{t}\,dt+O(|z|^{-1})
\]
其中正负取自 $z$ 的符号。证明只需
$Y=ik e^{ikr} a(z/r)\rho/r^2+O(r^{-2})$，$r^2=z^2+\rho^2$，再以 $d r/r=\rho d\rho/r^2$ 换元。误差绝对积分为 $O(1/|z|)$，$a$ 光滑使积分端点可积。附加光滑入射时，在水平无穷远，$\log R$ 的系数改为
\[
 k\,\frac1{2\pi}\int_0^{2\pi}|a_+(0)e^{it}-a_-(0)e^{-it}|\,dt .
\]
这由同一估计及零均值连续周期函数有有界原函数得到。若附加入射避开赤道，单个这个系数不能检测它。这个外端标定与 (1) 之间还没有严格不相容式。