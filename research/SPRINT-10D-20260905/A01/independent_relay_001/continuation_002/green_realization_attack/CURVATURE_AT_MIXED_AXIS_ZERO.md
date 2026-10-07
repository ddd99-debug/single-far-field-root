# 两个混合符号半球源的精确轴线零点：Arb 严格曲率测试

日期：2026-09-08。RH_MODE = AUDIT_RH。限定对象为已冻结 GREEN_REALIZATION_OBSTRUCTION.md 第 6 节的两个半球源候选。本文件、程序、原始输出和单独校验表均为新文件；此前报告及其校验表未修改。没有安装、付费 API、Device B、原生验证器或发布。

**结论：该精确轴线零点不能位于任何局部光滑二维零曲面上；事实上它是一个局部孤立的复零点。** 本文件不据此排除这个场在其他位置的全部闭合零曲面。

## 1. 被检场及精确零点

固定 $k>0,d\in\mathbb S^2$，令 $a=1/k$，入射波为 $p(x)=e^{ikd\cdot x}$。两个北向闭半球源半径均为 $a$，中心分别为 $0$ 与 $-ad$；法向取各球面的向外法向。对每个半球 $\Sigma_j$ 定义

\[
v_j(x)=\int_{\Sigma_j}
\left[p(y)\partial_{\nu_y}\Phi_k(x,y)
-\Phi_k(x,y)\partial_{\nu_y}p(y)\right]dS_y,
\qquad
\Phi_k(x,y)=\frac{e^{ik|x-y|}}{4\pi|x-y|}.
\]

候选总场是 $U=p+\lambda_1v_1+\lambda_2v_2$。在两源北极以外的轴线上，引入无量纲参数 $t=kz$，定义

\[
R(t)=\sqrt{t^2+1},\quad
\delta(t)=R(t)-t,\quad
c(t)=\frac{1+t/R(t)}2,\quad
r(t)=1-c(t)e^{i\delta(t)}.
\tag{1.1}
\]

则对 $t>1$，

\[
H(t)=1+\lambda_1r(t)+\lambda_2r(t+1),
\qquad
G(t)=e^{it}H(t)=U((t/k)d).
\tag{1.2}
\]

平移产生的入射相位在 $v_j/p$ 中抵消，所以第二项是 $r(t+1)$。令

\[
r(2)=x_1-i y_1,\qquad r(3)=x_2-i y_2,\qquad
\Delta=x_1/y_1-x_2/y_2,
\]

\[
\boxed{
\lambda_1=-\frac1{y_1\Delta},\qquad
\lambda_2=\frac1{y_2\Delta}.
}
\tag{1.3}
\]

这里 $y_1,y_2,\Delta$ 严格为正。解析验证如下：相位分别是 $s_1=\sqrt5-2$、$s_2=\sqrt{10}-3$，满足 $0<s_2<s_1<\sqrt2-1$；并且

\[
x_j/y_j=f(s_j),\qquad
f(s)=\frac{1+s^2-\cos s}{\sin s}.
\]

在 $0<s<\pi/2$，有

\[
f'(s)=
\frac{1+2s\sin s-(1+s^2)\cos s}{\sin^2s}>0,
\]

因为 $\sin s>s\cos s$。因此 $\Delta>0$；程序也以区间不等式重新检查三者为正。代入 (1.3)，

\[
\lambda_1y_1+\lambda_2y_2=0,\qquad
\lambda_1x_1+\lambda_2x_2=-1.
\]

故

\[
\boxed{H(2)=G(2)=U(2ad)=0}
\tag{1.4}
\]

是精确代数恒等式，不是由计算残差小推断的近似零点。

## 2. 导数公式与物理尺度

以下撇号先表示对无量纲变量 $t$ 求导：

\[
\delta'=t/R-1,\qquad \delta''=R^{-3},
\qquad
c'=\frac1{2R^3},\qquad c''=-\frac{3t}{2R^5}.
\]

直接求导，

\[
r'=-e^{i\delta}(c'+ic\delta'),
\tag{2.1}
\]

\[
r''=-e^{i\delta}
\left(c''-c(\delta')^2+i(2c'\delta'+c\delta'')\right).
\tag{2.2}
\]

所以 $H'(2)=\lambda_1r'(2)+\lambda_2r'(3)$、$H''(2)=\lambda_1r''(2)+\lambda_2r''(3)$。

必须保留入射相位 $e^{it}$ 的导数。利用精确的 $H(2)=0$，

\[
G'(2)=e^{2i}H'(2),\qquad
G''(2)=e^{2i}\big(H''(2)+2iH'(2)\big).
\]

定义实数

\[
N=|G'(2)|^2=|H'(2)|^2,
\]

\[
\boxed{
C=\operatorname{Im}\!\left(G''(2)\overline{G'(2)}\right)
=\operatorname{Im}\!\left(H''(2)\overline{H'(2)}\right)+2N.
}
\tag{2.3}
\]

单独计算归一化场 $H$ 的交叉项会遗漏正项 $2N$；本次严格测试使用的是实际总场 $G$。

现在令 $g(z)=U(zd)=G(kz)$，撇号改为物理 $z$ 导数，$z_0=2/k$。链式法则给出

\[
|g'(z_0)|^2=k^2N,\qquad
\operatorname{Im}\!\left(g''(z_0)\overline{g'(z_0)}\right)=k^3C,
\tag{2.4}
\]

\[
\operatorname{Im}\frac{g''(z_0)}{4g'(z_0)}
=k\,\frac{C}{4N}.
\tag{2.5}
\]

因为原始 $k>0$ 固定，所有符号由无量纲 $N,C$ 决定。

## 3. 实际执行及严格区间

程序为本目录的 curvature_arb.py，实际运行输出完整保存在 curvature_arb.stdout.txt。执行环境：

- Python 3.12.14，Windows 11。
- 已有 Python 路径：C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe。
- python-flint 0.7.1，FLINT 3.2.0。
- Arb/acb 精度为 256 bits，单线程。
- 实际执行时间：2026-09-08 13:39:23 UTC。

程序直接断言、并成功证明以下严格有理数包围：

\[
\boxed{
\frac{25137}{10000}<N<\frac{25138}{10000},
\qquad
\frac{44993}{10000}<C<\frac{44994}{10000}.
}
\tag{3.1}
\]

因此 $g'(z_0)\ne0$，并且

\[
\boxed{
4.4993\,k^3
<
\operatorname{Im}\!\left(g''(z_0)\overline{g'(z_0)}\right)
<
4.4994\,k^3.
}
\tag{3.2}
\]

程序还直接包围曲率比值：

\[
\boxed{
\frac{44747}{100000}<\frac{C}{4N}<\frac{44748}{100000}.
}
\tag{3.3}
\]

亦即该物理曲率的虚部严格位于 $(0.44747k,0.44748k)$，不会为零。

原始输出中的更细包围为：

\[
N\in
[\,2.5137428658927608645798319306795447406926034351651
\ \pm 7.01\cdot10^{-51}\,],
\]

\[
C\in
[\,4.4993425497759670062358791669633191935330988954727
\ \pm 4.98\cdot10^{-51}\,],
\]

\[
\frac{C}{4N}\in
[\,0.44747442258558299246494475761211445933098492217701
\ \pm4.29\cdot10^{-51}\,].
\]

程序以完整 Arb 球完成 (3.1)、(3.3) 的比较，不依赖这些十进制摘要被再次解析后的值。

## 4. 为什么这严格排除二维零曲面

源均轴对称，候选场也轴对称；它在 $x_*=2ad$ 附近解析，因为该点与源曲面有正距离。取圆柱坐标 $(\rho,z)$，局部展开

\[
U(\rho,z)=g(z)+u_1(z)\rho^2+O(\rho^4).
\]

代入 Helmholtz 方程给出 $4u_1+g''+k^2g=0$。在 $g(z_0)=0$ 处，$u_1(z_0)=-g''(z_0)/4$。

若存在通过 $x_*$ 的局部光滑二维零曲面，由 $g'(z_0)\ne0$ 以及轴上横向一阶导数为零，该曲面必须局部写成

\[
z=z_0+b\rho^2+O(\rho^4).
\]

也可先把 $U$ 除以非零常数 $g'(z_0)$，对其实部使用实解析隐函数定理；唯一的实部零图形必轴对称。将图形代入 $U=0$，$\rho^2$ 系数迫使

\[
b=\frac{g''(z_0)}{4g'(z_0)}\in\mathbb R.
\tag{4.1}
\]

式 (3.3)、(2.5) 严格否定 (4.1)。因此不存在通过这个零点的光滑二维零曲面；即使候选障碍物边界本身未预先假定轴对称，也受同一隐函数论证限制。

还可得到更强的局部结论。令 $\beta=g''(z_0)/(4g'(z_0))$。在 $U/g'(z_0)$ 的实部零图形上，

\[
z-z_0=(\operatorname{Re}\beta)\rho^2+O(\rho^4),
\]

\[
\operatorname{Im}\frac{U}{g'(z_0)}
=-(\operatorname{Im}\beta)\rho^2+O(\rho^4).
\]

由于 $\operatorname{Im}\beta>0$，充分小的 $\rho>0$ 上该虚部严格为负；轴线上则由非零一阶导数和隐函数定理仅保留 $z_0$ 这一零点。故 $x_*$ 实际上是候选场的一个局部孤立复零点。

## 5. 舍入、截断、可信边界及复现

数值链的输入只有整数 $2,3$ 及精确有理数运算。没有用 binary64 小数作为候选系数，没有先拟合 $\lambda_j$，没有有限差分或数值积分。平方根、正弦、余弦、复乘法和除法全部使用现有 Arb/acb 球算术；每一步保留向外包围的误差半径。程序没有手动截断三角级数，其内部函数求值与舍入包围属于 Arb 实现的可信边界。

256 bits 是算术工作精度。原始输出调用带误差半径的 50 位十进制格式；十进制显示舍入被纳入打印半径。严格有理数比较在打印之前的 Arb 对象上完成，而且余量约为 $10^{-5}$，远大于输出半径。

输出中 H2_ball_enclosure_diagnostic 的球包含零仅是实现一致性检查；它不能单独证明精确零点。精确零点的证明是第 1 节的代数抵消。程序中计算 $G''$ 时删除的 $-H(2)$ 项正由该代数恒等式支持。

PowerShell 复现命令：

~~~powershell
& 'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe' 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_002\green_realization_attack\curvature_arb.py'
~~~

脚本任一严格区间或非零断言不能成立时会以非零状态退出。已保存的本次运行退出码为 0，且输出明确给出全部 CERTIFIED 行。单独的 CURVATURE_CHECKSUMS.sha256 包含本说明、脚本和原始输出的 SHA256，未改写旧报告的校验表。

## 6. 范围结论

这一步完成了此前曲率接口的实际严格测试：第 6 节精确混合符号候选在 $2ad$ 的已知轴线零点被排除为二维零曲面的通过点，而不是仅仅留下待计算公式。

它不排除该场的其他轴线零点、非轴线零集或其他位置的闭合零曲面，也不排除其他混合符号或复系数参数选择，更不涉及原始任意声软障碍物的全局唯一性。若继续此候选族，必须寻找其他通过严格实曲率条件的零点或改变参数。

**终态：CERTIFIED_NUMERIC，范围仅为本固定候选、固定零点的导数区间及据此导出的局部零曲面障碍。** 没有宣称新的原生证明验证或 Lean 形式化。
