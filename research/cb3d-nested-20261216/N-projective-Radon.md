# N62 半空间压力上的仿射与射影微分，保留掠射边项

这是 NLA-03、04 的延伸，仍为探索中的必要条件。换用负极作 NLA 中的基方向，以便原指定 $p=\exp(ikd\cdot x)$ 与基本微分本身相消。记
\[
 H=\{n:n\cdot d<0\},\quad a=-n\cdot d,\qquad
 t_D(n,s)=\int_{\partial D,\ n\cdot y<s}
           e^{2ika(s-n\cdot y)}\bar p(y)q_D(y)\,dS.
\]
定义 $T f=\partial_s\mathcal R f$，$\mathcal R$ 为三维平面 Radon 积分。使用 $dn\,ds$ 即单位半球面积乘实长度。真实严格匹配给
\[
 W=\bar p U_A\mathbf 1_\Omega,\quad t_A-t_B=TW,\qquad
 \int\overline{t_B}\,Tf=4\pi^2\int\overline{v_B}\,f,
 \qquad v_B=\bar p(U_B^0-p).                                      \tag{1}
\]
后一式对紧支光滑 $f$ 以及共同有界支撑内的 $L^2$ 极限成立。可用 NLA-04 将方向参数换为 $-d$、紧测试换为 $pf$，只有物理散射项用出射公式，实际入射仍为 $p$。也可直接在 Fourier 侧写 $\widehat{t_B}=\widehat Q_B(\lambda n+kd)/(i(\lambda-2ka-i0))$，其中 $Q_B=q_B dS$。与 $i\lambda\widehat f(\lambda n)$ 配对，由 $k^2-|\lambda n+kd|^2=-\lambda(\lambda-2ka)$ 得 (1)。在 $\lambda=0$ 的小邻域先保留三维吸收正则项，沿 $a$ 积分的界为 $C|\lambda|(1+|\log|\lambda||)$，正是 NLA-04 中的端点估计。$T$ 在该半球上是 $2\pi$ 倍等距，直接由 Fourier 极坐标给出。

设 $X$ 是以下两类实算子的线性组合，$b,M,c$ 为常实向量或矩阵。右边为对应的射线表示，$\nabla_n$ 指球面梯度。
\[
 \begin{array}{ll}
 X=(b+Mx)\cdot\nabla ,
 &\mathcal D_X=(n\cdot b+s n\cdot M n)\partial_s
 -(M^tn)\cdot\nabla_n+(2 n\cdot M n-\operatorname{tr}M),\\
 X=(c\cdot x)(x\cdot\nabla+2),
 &\mathcal D_X=(c\cdot n)(s^2\partial_s+2s)-s c\cdot\nabla_n .
 \end{array}
\]
记 $r_X=X1$ 是实标量，$c_X$ 为第二类的向量系数。对任意两这样的算子有
\[
 \int_{H\times\mathbb R}\overline{\mathcal D_X t_B}\,\mathcal D_Y TW
  =-4\pi^2\int_\Omega r_X\, YW
       -\pi(c_X\cdot d)\overline{F(d)}
                     \int_\Omega YW.                           \tag{2}
\]
这里 $F$ 取 FF4 归一化。特别地在全部 12 个仿射生成元之间保持零交叉功，允许转动、剪切、独立伸缩。射影生成元与散度非零的仿射生成元配对时要考虑最后一项。所有 W 微分取全空间补零的弱导数。

**证明。** 对紧支光滑函数有 $T X=\mathcal D_X T$。从 $T\partial_i=n_i\partial_sT$ 及
\[
 T(x_j f)=n_j(sTf+\mathcal R f)-(\nabla_n)_j\mathcal R f
\]
即可得到第一类。再用 $\mathcal R((x\cdot\nabla+2)f)=sTf$ 得第二类。直接分部积分可核对 $\mathcal D_X$ 的形式伴随正是 $\mathcal D_{X^*}$，其中第二类反自伴，第一类的伴随为 $-X-\operatorname{tr} M$，附加常数乘子原样保持。

在有限 $s$ 范围内 $t_B$ 属 $H^1$，包括半球边界。$s$ 导数由 $t_B$ 本身和带光滑权的面测度投影组成，球面方向导数也如此，切点项来自对 $s=n\cdot y$ 的微分。权中相位可拆为实球参数的整幂级数与有界 $y$ 单项式，导数的系数绝对可和。也可直接把绝对值控制在常数倍的光滑壁面积推前密度加一。后者全向 $L^2$ 由 NLA-04 的 Newton 能量估计或两层积分给出。$s$ 方向只有 $TW$ 的紧支范围参与。掠射边迹有
\[
 t_B(n,s)+t_B(-n,-s)=\int_{\partial B}\bar p q_B=-F(d)
 \quad(n\perp d)
\]
对边缘几乎处处成立，由逐点积分去掉有正面积的例外切面后支配收敛即可识别 Sobolev 迹。

先令 $W$ 换为支撑在 $\Omega$ 的光滑紧支函数。对左侧的 $\mathcal D_X$ 分部积分，内部项由 (1) 和 $v_B=-1$ 于 $B$ 给出 $-4\pi^2\int r_X\,YW$。球面边的向外法向是 $d$，故边项为
\[
 \int_{n\perp d}\int_\mathbb R
   [-(M^tn)\cdot d-s\,c_X\cdot d]\,\overline{t_B(n,s)}\,T(YW)(n,s)\,ds\,dn .
\]
方括号和末项都在 $(n,s)\mapsto(-n,-s)$ 下变号，因而可用 $-\overline{F(d)}/2$ 替换中间项。使用 $\int T(YW)ds=0$ 与 $\int sT(YW)ds=-\int YW$，以及赤道长度 $2\pi$，得 (2)。最后 $W\in H^1_0(\Omega)$，以紧支光滑序列逼近，(2) 的左侧按 $T$ 的等距性及局部 $H^1$ 连续，右侧只剩有限区域上的一阶积分。这不要求对 $TW$ 在赤道的导数取额外迹。

**与真实入射的关系。** 混合实验用实际压力定义 $t_D$ 时 (1) 的 $v_B$ 应是去载波的实际出射项。它在 $B$ 中为 $-1-\bar p Hh$，从而 (2) 的体积分中另有 $-4\pi^2\int_\Omega\overline{X(\bar p Hh)}\,YW$。赤道项仍用实际 $F$。这些有限矩本身不保证能检出每个混合项。

**阻断。** 仿射部分在仅有外层压力的下侧投影区给出的 Gram 必须从其余方向补足。扩大生成元并未消除该补区。还有一个内在限制，任取 $B$ 中的紧支光滑 $W$，把左边写作 $TW$ 而不将其指定为两张真实压力的差，整个等式仍然成立。
