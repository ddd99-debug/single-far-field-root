# N48 可移动焦点的 Laguerre 展开与真实壁压

阶段工作，尚未独立核验。这里只用真实三维轴对称方程。下列投影同时保留接触旋转轴和不接触轴的情形。有关变换的历史输入见 75-PSL1、75-FH4、76-CO1。这里使用复参数的一个端点和全部离散系数。

## 变换与源

取轴为 $z$ 轴，沿轴平移实焦点 $\zeta$，令
\[
 R^2=(z-\zeta)^2+\rho^2,\qquad x=R-(z-\zeta),\quad y=R+(z-\zeta).
\]
于是 $\rho^2=xy,\ z=\zeta+(y-x)/2$。记 $U_D^0$ 为总场在材料中补零，$w_D=\bar p U_D^0$。置
\[
 G_D(x,t)=\alpha\int_0^\infty e^{-\alpha y}w_D(x,y)\,dy,\qquad
 t=1+ik/\alpha,\quad \Re\alpha>0 .
\]
先仅用真实纯实验。在 $t=0$ 有解析展开 $G_D=\sum_{n\ge0} c_{D,n}(x)t^n$，对 $x$ 的每一实紧区间（含 0）一致。定义
\[
 P_n(x)=L_n(ikx),\qquad
 g_n(x)=e^{ikx}\int_0^\infty e^{ikxs}\frac{s^n}{(1+s)^{n+1}}\,ds,\quad x>0 ,
\]
其中 $L_n$ 是普通 Laguerre 多项式，积分按上半平面旋转或等价振荡极限理解。设 $\nu_D$ 是材料外法向，$q_D=\partial_{\nu_D}U_D$。对投影 $x$ 推前，令
\[
 f_{D,n}=-\frac{ik}{2\pi}\ x_*\big[e^{iky} L_n(-iky)\bar p q_D\,dS\big].
\]
这些是复测度，不能预设其有光滑密度。则
\[
 \begin{split}
 (xc_n')'-ikx c_n'+ikn c_n&= f_n,\\
 h_n(x):=c_n(x)-\delta_{n0}
  &=-\int P_n(\min(x,s))g_n(\max(x,s))e^{-iks}\,df_n(s),\\
 \Im\int\bar h_n\,df_n&=k(n+1/2)\int_0^\infty |h_n|^2\,dx . \tag{1}
 \end{split}
\]
在此省略 $D$。特别地，实部和虚部在进入这些式子时仍来自同一个物理场。若两壁匹配，取 $f_A-f_B$ 和 $h_A-h_B$ 仍有 (1)，差的解在外投影以远严格为零。

## 证明

体积元为 $(x+y)dx\,dy\,d\varphi/4$。补零后 $(\Delta+k^2)U_D^0=q_D\,dS$。轴对称方程在该象限的弱形式为
\[
 (L_x^-+L_y^+)w_D=(x,y)_*(\bar p q_D\,dS)/(2\pi),\qquad
 L_x^\pm=\partial_x(x\partial_x)\pm ikx\partial_x.
\]
在正半轴内部可先用光滑紧支测试。无因子遗漏，因为 $\partial_z=2(y\partial_y-x\partial_x)/(x+y)$。取到 $y=0$ 时 $y w_y$ 的单侧极限为零，局部 Lipschitz 正则及复合坐标导数 $O(1+y^{-1/2})$ 足够。自由轴也可用三维光滑偶性。投影原点不承载壁面积。于是
\[
 (L_x^-+ik t\partial_t)G_D=\frac{\alpha}{2\pi}x_*(e^{-\alpha y}\bar p q_D\,dS).
\]
这里用到 $L_y^+$ 的 Laplace 变换为 $-(\alpha+ik)\partial_\alpha G_D$，以及 $\alpha(\alpha+ik)\partial_\alpha t=-ik t$。

解析延拓可直接对外端使用真实出射层。对有界 $x$，足够大正 $y$ 时，散射项为 $e^{ikx}$ 乘一个关于 $1/y$ 的解析函数，且是 $O(1/|y|)$。确切地，离焦点足够远，
\[
 \bar p\,s_D=e^{ikx-ik\zeta}\,R^{-1} A_D(R^{-1},(y-x)/(y+x)).
\]
对于每个有界方向坐标集，$A_D$ 在首变量充分小处全纯且一致有界。这可由紧支实源的出射基本解对 $1/R$ 的收敛展开得到。方向中出现的横向平方根在绕轴平均后只剩偶次项，故在两极也成立。先在 $\Re\alpha>0,\ \Im\alpha<0$ 内把充分远的 $y$ 积分尾转至向上竖直射线，弧积分由指数衰减消失。所得公式在 $\alpha=-ik$ 的邻域全纯，一致到紧 $x$ 区间，有限段只需连续。由
\[
 \alpha e^{-\alpha y}=-ik\sum_{n\ge0}t^n e^{iky}L_n(-iky)
\]
读出系数方程。

当 $x$ 充分大时，$y$ 积分从零起即可转至正虚轴。因 $|x+y|\gtrsim x+|y|$ 且 $|(y-x)/(y+x)|\le1$ 于第一象限，散射项一致为 $O(1/(x+|y|))$。故 $c_n-\delta_{n0}=O_n(x^{-1})$。在零端 $c_n$ 有界。这是原纯波在此变换下对无穷远支的实际选择。

验证两个基解只需代入 Laguerre 方程，或把 $g_n$ 的积分转成 $s=i v$ 后分部积分。无穷远 $g_n=e^{ikx}n!(-ikx)^{-n-1}(1+O_n(x^{-1}))$，可逐项求导。零端 $g_n=-\log x+O(1)$，$x g_n'\to-1$，由转向积分在 $v>1$ 减去 $e^{-kxv}/v$ 得到，余项核为 $O_n(v^{-2})$。于是
$x(P_ng_n'-g_nP_n')=-e^{ikx}$。零端及无穷远选支给 (1) 的 Green 公式。若壁靠近 $x=0$，推前测度在 $[0,\delta]$ 的总变差为 $O_n(\delta)$，因为 $\rho^2=xy\le C\delta$，紧轴对称光滑壁只在有限极点以光滑图接轴。因而对数核可积，$xh_n'$ 在零端趋零。对系数方程乘 $\bar h_n$ 积分再取虚部，零端和无穷远的 $x|h_n|^2,\ x\bar h_n h_n'$ 均消失，漂移给 $k\|h_n\|^2/2$。在任何内部原子处 $h_n$ 连续，$xh_n'$ 的跳度正是原子。一般测度情形对有界变差导数分部积分即可。两壁差的紧支由实际公共场直接得到。

## 纯端标定与真混合反检验

额外加入任意光滑轴对称 Herglotz 密度 $H(c),\, c=\omega_z$。其额外的真实散射项仍按上面方式衰减，直接入射项给出
\[
 2\pi\int_{-1}^1 H(c)e^{ik(c-1)\zeta}
   \frac{\exp(ikx e t/(d+et))}{d+et}\,dc,\qquad
 e=(1-c)/2,\quad d=(1+c)/2 .
\]
此处 $d$ 仅为积分缩写。该式由环平均 $J_0(k\sqrt{1-c^2}\sqrt{xy})$ 的 Laplace 积分得到，也可由级数逐项计算。若支撑避开 $c=-1$，附加的每阶多项式分量为
\[
 P_n(x)\,2\pi\int_{-1}^1 H(c)e^{ik(c-1)\zeta}
                         \frac{(-e)^n}{d^{n+1}}\,dc .
\]
在固定焦点，只要此类密度不为零，便有一阶系数不为零。理由是 $e/d$ 在该紧支上一一对应，实多项式稠密。R998 的真实双壁因此会通过紧差式，但至少有一阶单壁的无穷远选支与 (1) 不同。

对任意光滑轴对称密度，取 $t=i\epsilon\to0$。若 $H(-1)\ne0$，上式有非零对数发散项。在 $d<\epsilon$ 积分有界，在 $\epsilon\le d\le1$ 用 $1/d$ 替换核，误差绝对积分 $O_x(1)$，得系数 $4\pi H(-1)e^{-2ik\zeta}$ 乘 $\log(1/\epsilon)$。若 $H(-1)=0$，支配收敛给零阶系数 $2\pi\int H(c)e^{ik(c-1)\zeta}/d\,dc$。它与 $x$ 无关，遍历实焦点即可由 Fourier 唯一性检出每个非零 $H$。若已确认无附加入射，则零阶的常数系数恰为一。

## 约束的范围

这给出一簇保留完整压力及原纯入射的单壁公式。两壁若仅相减，同一个额外的多项式支一起消失。正号的平方和不等式也不能套用到任意截面。尚未证明两张壁的全部真实零迹与这些单壁选支不相容。
