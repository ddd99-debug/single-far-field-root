# 非零漂移周期的谱引理：供核验的局部补充

状态：**候选推导；未提交 Pharos，未形式化，未专家终审。** 本文不是一般 X、N、CB 或 SC 的证明，也不是下一阶段的默认主任务。它给出一个可以逐式核验的补充，避免仅写“继续尝试去掉 I=0”。执行优先级和时限以 TASK.md 为准。

输入固定为 c8e79d4e46d93c814fbce8b37550f164173d2707 中的事实 f240adcc527d81d1，尤其其陈述 (S1)–(S3)、完整证明中的有限首阶及实际平面波两实相位论证。没有修改该事实。

## 1. 想补充的范围，及代价

仍是原来的对齐、平面、正曲率闭圈，夹角仍为 $\alpha\in\{\pi/3,2\pi/3\}$。保留原壁、单位平面波、完整出射场以及所有阶数。

沿用该事实的 $K,\delta,P,\Lambda,\zeta=\sqrt3/2,Q_*$，假定 $P>0$。定义

$$
u=\frac{\delta'}P,\qquad
V=-\frac{\Lambda}{3\zeta P},\qquad
Q_0=Q_*+\frac{u^2}{4}
=\frac14\left[K^2-(\log P)''-\frac{\delta''}P\right]
-\frac{k^2\delta}P .
$$

拟使用的充分条件为

$$
P>0,\qquad \Lambda\leq0,\qquad
Q_0<(2\pi/L)^2\ \text{处处},\qquad
\int_0^L Q_0\,ds>0. \tag{C1}
$$

这里不要求 $I=\int_0^L u\,ds=0$。但是，$\Lambda\leq0$ 比旧条件 $\Lambda_*=\Lambda-3\zeta(\delta')^2/P\leq0$ 更强，$Q_0$ 的上界也比 $Q_*$ 的上界更强。因此即使本文成立，也不能说“只去掉 I=0，原定理全部其他条件不变”。正确的覆盖方式是旧定理与新充分条件的并集。

平均值条件只用于 $u\equiv V\equiv0$ 的退化情形；为使候选陈述易于核验，先统一保留它。

## 2. 保持真正的周期定义域

对可能的首阶 $m\in3\mathbb N$，令

$$
\nu=m+\frac32,\qquad z=\sqrt P\,a .
$$

$z$ 与 $a$ 都是 $L$ 周期函数。将 f240… 的残差 (S2) 除以 $P$，代入这一变换，直接得到

$$
\mathcal L_\nu z=0,\qquad
\mathcal L_\nu
=-\partial_s^2-2\nu u\,\partial_s-\nu u'
-Q_0+(\nu^2-\tfrac14)V . \tag{C2}
$$

定义域为 $H^2_{\rm per}(0,L)$，系数实且光滑。特别地，

$$
\mathcal L_\nu^*=\mathcal L_{-\nu}. \tag{C3}
$$

推导检查点：$K'=P'+\delta'$，所以原方程的一阶系数是 $(\log P)'+2\nu u$；代入 $a=P^{-1/2}z$ 后的零阶系数是 $Q_0+\nu u'+(\nu^2-\tfrac14)\Lambda/(3\zeta P)$。

当 $I\ne0$ 时，不把 $e^{\nu\int u}z$ 当作周期函数。那一变换产生 Floquet 端点乘子，不能直接套用旧的周期自伴 Sturm 比较。

## 3. 一个零模必须同号，实零空间至多一维

暂只用 $\nu\geq1/2$、$V\geq0$ 和 $Q_0<(2\pi/L)^2$。对实周期 $f$，反对称漂移部分积分为零：

$$
\int f\mathcal L_\nu f\,ds
=\mathcal E_\nu(f)
:=\int\left[|f'|^2-Q_0 f^2+
(\nu^2-\tfrac14)Vf^2\right]ds . \tag{C4}
$$

设非零实周期 $z$ 满足 $\mathcal L_\nu z=0$。若 $z$ 变号，把方程分别乘以正部和负部；这些分部函数属于周期 $H^1$，漂移项仍是零边界项。于是正、负部各自的 $\mathcal E_\nu$ 都为零。

取二者的非零线性组合 $f$，使 $\int f=0$。支集不交使交叉能量项为零，因此 $\mathcal E_\nu(f)=0$。但周期 Poincaré 不等式给出

$$
\mathcal E_\nu(f)
\geq\int\left[(2\pi/L)^2-Q_0\right]f^2\,ds>0,
$$

矛盾。若 $z$ 仅接触零而不变号，则在该点 $z=z'=0$，常微分方程初值唯一性使其恒为零，也矛盾。

故每个非零实零模严格同号。两个不成比例的正零模作适当线性组合会在某点为零，所以实零空间至多一维；复零空间是它的复化。

## 4. 主特征值导数与正左右特征函数

实光滑周期二阶椭圆算子有实的、代数单的主特征值和严格正的左右特征函数。这里使用周期定义域上的标准主特征值结果，而非自伴算子的变分公式。一个可核对的原始教学来源是 Lenya Ryzhik 的 [Math 272 讲义](https://math.stanford.edu/~ryzhik/STANFORD/STANF272-21/lecture-notes-stanf272-21.pdf)，§1.7.2–1.7.3，Theorems 1.7.4、1.7.8；具体应用仍需按本算子的系数与周期条件核对。

记主特征值为 $\lambda(\nu)$。由 (C3)，$\lambda(\nu)=\lambda(-\nu)$。取正周期函数 $\psi_\nu,\psi_{-\nu}$，分别满足

$$
\mathcal L_\nu\psi_\nu=\lambda(\nu)\psi_\nu,\qquad
\mathcal L_{-\nu}\psi_{-\nu}=\lambda(\nu)\psi_{-\nu}.
$$

代数单性可直接补足：几何单性已知；若有一级广义特征向量 $(\mathcal L_\nu-\lambda)w=\psi_\nu$，与正左特征函数配对便得到 $0=\int\psi_{-\nu}\psi_\nu\,ds>0$，矛盾。因此没有 Jordan 链。固定周期定义域上的紧预解式使该特征值孤立，可以应用下述参数可微论证。

设

$$
\rho=\sqrt{\psi_\nu\psi_{-\nu}}>0,\qquad
t=\frac12\log\frac{\psi_\nu}{\psi_{-\nu}},\qquad
H=\int_0^L\rho^{-2}\,ds,\qquad I=\int_0^L u\,ds .
$$

两条特征方程相减，得到精确的一阶守恒式

$$
\left[\rho^2(t'+\nu u)\right]'=0,\qquad
\rho^2(t'+\nu u)=C=\frac{\nu I}{H}. \tag{C5}
$$

主特征值对参数的可微性可由固定定义域上的简单孤立特征值扰动，或由带一个归一化条件的特征方程隐函数定理落实。用左右特征函数求导，而非假设自伴性：

$$
\lambda'(\nu)
=\frac{\int\psi_{-\nu}(\partial_\nu\mathcal L_\nu)\psi_\nu\,ds}
{\int\psi_{-\nu}\psi_\nu\,ds}
=\frac{2\nu}{\int\rho^2\,ds}
\left[
\int(u^2+V)\rho^2\,ds-\frac{I^2}{\int\rho^{-2}\,ds}
\right]. \tag{C6}
$$

中间计算为

$$
\int\psi_{-\nu}(\partial_\nu\mathcal L_\nu)\psi_\nu
=-2\int u\rho^2t'+2\nu\int V\rho^2
=2\nu\int(u^2+V)\rho^2-2CI .
$$

Cauchy–Schwarz 给出 $I^2\leq(\int u^2\rho^2)(\int\rho^{-2})$，故 $\lambda'(\nu)\geq0$。

**严格性的实际几何条件不可漏掉。** 对任意抽象系数，“$u\ne0$ 即严格”是错的；常数非零漂移就是应检查的退化情况。本题有

$$
\int_0^L P u\,ds=\int_0^L\delta'\,ds=0,\qquad P>0. \tag{C7}
$$

因此非零 $u$ 必须变号。Cauchy–Schwarz 等号要求 $u\rho^2$ 为常数，与变号冲突。若 $V$ 非零且非负，$\int V\rho^2>0$ 也给出严格性。故实际几何中，除 $u\equiv V\equiv0$ 外，对所有 $\nu>0$ 都有 $\lambda'(\nu)>0$。

## 5. 所有首阶一起比较，而非固定一个 m

第 3 节说明任一零模同号，因此若某 $\mathcal L_\nu$ 有零模，零必为其主特征值。第 4 节于是保证：非退化情况下，至多一个 $m\in3\mathbb N$ 可以有非零周期核，且该核实维数至多一。

若 $u\equiv V\equiv0$，算子不依赖 $\nu$，是 $-\partial_s^2-Q_0$。用常函数作 Rayleigh 测试和 $\int Q_0>0$ 得主特征值严格负；第 3 节又说明零模若存在只能是主模，故没有零模。

若这些步骤及输入范围均核验无误，就可以复用 f240… 的实际场相位过滤：

- 固定单位平面波加出射尾的总场，其实部、虚部不能在连通真实外域上成实比例；这一点必须用无穷远的实际入射和出射条件证明。
- 每个非零实相位投影都有有限首阶。若两个首阶不同，就要求两个不同 $m$ 有核，矛盾。
- 若两个首阶相同，核一维使首项成比例；消去首项后得到非零实相位投影，其有限首阶更高，又矛盾。

这将得到 (C1) 下的局部几何排除。它仍然没有处理一般角度、非平面圈、失去对齐、$P$ 变号、一般壁面符号，或任意原 CB 对。

## 6. 必须验证“新增覆盖”而非只改写公式

若要把应用作为新增局部结果提交，另给合法原几何的非空 $I\ne0$ 子类，保留原壁、暴露和自身外域连通。仅写一个任意系数 ODE 不够。

一个可检查的候选种子是靠近圆的非圆严格凸平面闭曲线。若其曲率 $K$ 非常数，试取 $\delta_\varepsilon=\varepsilon K'$，则

$$
I(\varepsilon)
=\int\frac{\varepsilon K''}{K-\varepsilon K'}\,ds,\qquad
I'(0)=\int\frac{(K')^2}{K^2}\,ds>0 .
$$

这只证明系数层面的非零周期方向；还必须将二、三、四阶壁数据实现为两张完整原壁并验证全部条件。可从 f240… 的原几何 patch 实现方法作局部扰动，但不能把几何微分同胚当成 Helmholtz 场的传输。若尚未完成，结果只能写为算子引理或条件应用，不能宣称已扩大实际障碍类。

## 7. 验收重点与研究价值上限

依次核验：(C2) 的每个系数；周期定义域；实零模同号证明；主特征值简单性和可微性；(C5)–(C6) 的符号；(C7) 的严格性；退化情况；所有首阶的相位过滤；实际几何新增覆盖。

失败时保留准确错误与受影响陈述。成功时使用真实 Pharos fact_submit，并把结果标为 **SCOPED_X_EXTENSION**。它不能使一般 X 或 CB 状态变为 PROVED，也不能成为没有新一般源约束时无限增加角度、阶数和参数的理由。
