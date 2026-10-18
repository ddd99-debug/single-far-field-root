# C147 辅助候选：只用旧 G 的源迹搬运初始 Cauchy 球类

**状态：PREPARED 网页总控数学候选，2026-10-18。不是 C146 native 接受内容，不是 C147 已启动结果。**

本文由对 C146 frozen coordinator review_004 的只读复算产生。下面的代数、根间隙、球面类、初始同伦及局部 holomorphic gluing 经网页设计复算和分工反检，具体修订范围见 DESIGN_REVIEW.md；本地仍须重建并提交原生独立核验。本文不宣布一个新的全局单值 Lie-ball 延拓定理，不宣布越过完整旧零 atlas，不宣布全中部通过，也不评估到达修正 R 的大小。

## 1. 实际输入与目的

使用 C145 已付的完整球

$$
G=B_{\mathbb C^3}(Y_*,R),\qquad R>0,
$$

及其上两相原始完整 holomorphic Helmholtz 场 $e_\sigma=U_\sigma$，以及与 T、原 A1/物理源域的既有 full-germ 重叠标签。这里用 Cartesian Hermitian 范数；不要把 null 坐标的未加权欧氏范数当作它。

取完整两项 Green 形式

$$
\eta_\sigma(Y,v,w)=\Phi_\sigma(w)\,\iota_{\nabla e_\sigma}\mathrm{vol}
-e_\sigma\,\iota_{\nabla_v\Phi_\sigma(w)}\mathrm{vol},
\qquad \Phi_\sigma(w)=\frac{e^{\sigma i\kappa w}}{4\pi w},
\quad w^2=(v-Y)^2.
$$

两项、两相、完整源场与其导数均保留。所有源点必须已在 G 内；不在新目标处放置一个尚无已知迹的小球。

欲构造的是闭合 lifted Cauchy cycle $Z_Y$，从旧 G 内真实 Cauchy 球类出发，允许其全部源面移动。积分 $\int_{Z_Y}\eta_\sigma$ 定义目标处的候选完整场，而非先假设目标场存在。

本文积分中的 cycle 均指有限整数定向、分段 $C^1$ 的闭合 2-chain，同伦亦取分段光滑代表。若从奇异同调类出发，先在其紧支撑与严格源/核间隙内作有限链的平滑逼近；不能对未给有限质量的任意“紧集合”直接使用 Green 积分估计。

这严格不属于 review_004 的固定左面 $\Gamma^-$ 加纯 T 相对 cap 类。源面一般会离开 T；所有这些新增面仍在旧 G。

## 2. 全空间根 cover 的标准化与精确类

写 $x=v-Y$。在 $w\ne0$ 上

$$
z=x/w,\qquad z^2=1,
$$

给出全空间 cover 的同构

$$
\{(x,w):w^2=x^2,\ w\ne0\}
\simeq \mathcal Q_2\times\mathbb C^*,
\qquad \mathcal Q_2=\{z\in\mathbb C^3:z^2=1\}.
$$

若 $z=u+iv$，则 $u\cdot v=0$、$|u|^2-|v|^2=1$。因此 $\mathcal Q_2\simeq TS^2$，经 $v\mapsto tv$、$u\mapsto\sqrt{1+t^2|v|^2}\,u/|u|$ 收缩到实单位球面，故全空间 cover 的 $H_2=\mathbb Z$。正根小 Cauchy 球 $x=r\omega,w=r>0$ 是 +1 generator。

这仅是类的校准。对一般源 union，+1 全空间像**不足以**替代原完整同调类：映入全空间后为 0 的类仍可能对实际源场有非零周期。必须保留后文的实际初始同伦及整个源内搬运。

## 3. 实位移的显式闭合根球面

先平移中心为 0，令目标 $Y=a e_1$，其中 $a>0$。取有限 $L\ge1$。在复 $\zeta$ 平面取分段光滑弧

$$
\pi_L:\quad -1\longrightarrow-L\longrightarrow
L\ \text{（沿半径 L 的上半圆）}\longrightarrow1.
$$

在其内部连续选择 $\sqrt{1-\zeta^2}$。定义

$$
z_1=\zeta,\quad
z_2=\sqrt{1-\zeta^2}\cos\theta,\quad
z_3=\sqrt{1-\zeta^2}\sin\theta,
\qquad \theta\in S^1.
$$

两端圆缩为点，给出 $z^2=1$ 上的一个完整 2-sphere（允许分段光滑，亦可在严格间隙内平滑角点）。路径 $\pi_L$ 可先缩到单位上半圆，再经上半椭圆压到实区间 [-1,1]；内部始终避开临界值 ±1。在这个路径同伦的参数矩形内部，$1-\zeta^2\ne0$，可同时连续选择平方根；端圈仍分别连续塌缩，故确实给出整个参数球面的紧同伦。将最终实单位球的正定向沿同伦拉回，所得 sphere 的类为 +1。

记

$$
D_z=|z|^2=|\zeta|^2+|1-\zeta^2|,
\quad w_0=-\frac{a\overline\zeta}{D_z},
\quad v_0=a e_1+w_0z.
$$

这是实际 source point 与 root 的同时定义，故

$$
(v_0-Y)^2=w_0^2z^2=w_0^2.
$$

整个弧有 $|\zeta|\ge1$，所以 $w_0\ne0$。两端是同一投影源点 $v_0=0$ 的两个不同根点 $w_0=+a,-a$；它们是 sphere 的两个不同极点，不能把它们在 cover 上误粘为同一点。参数 cylinder 的两个端圈分别塌为这两个极点，所得 lifted chain 无边界。

直接正交投影计算给

$$
|v_0|^2=a^2\left(1-\frac{|\zeta|^2}{D_z}\right)
=a^2\frac{|1-\zeta^2|}{|\zeta|^2+|1-\zeta^2|}.
$$

实径向段上该比值小于 1/2；半圆上 $|\zeta|=L$、$|1-\zeta^2|\le1+L^2$。所以

$$
|v_0|^2\le a^2 F_L,
\qquad F_L=\frac{1+L^2}{1+2L^2},
\qquad |w_0|\ge\frac{a}{2L^2+1}.
\tag{C1}
$$

因此只要 $a^2F_L<R^2$，全部源点严格在原 G，且 q 有明确正间隙。有限 L 可达到任何 $a<\sqrt2R$，但不能由此宣称抵达等号边界。

## 4. 非 null 复位移：boost 与可检验门槛

令 $d=Y-Y_*$ 且 $d^2\ne0$。经一个相位与实定向正交变换，可写

$$
d=e^{i\phi}O(\alpha e_1+i\beta e_2),
\qquad \alpha>\beta\ge0,
\quad c=\sqrt{\alpha^2-\beta^2}>0.
$$

定义复正交矩阵

$$
M=\begin{pmatrix}
\alpha/c&-i\beta/c&0\\
i\beta/c&\alpha/c&0\\
0&0&1
\end{pmatrix}.
$$

直接有 $M^TM=I$、$\det M=1$、$\|M\|=(\alpha+\beta)/c$。对第 3 节取 a=c 后的 $(v_0,w_0)$，置

$$
v=Y_*+e^{i\phi}OMv_0,
\qquad w=e^{i\phi}w_0.
$$

则 $w^2=(v-Y)^2$，且

$$
|v-Y_*|\le \ell(d)\sqrt{F_L},
\qquad |w|\ge\frac{\sqrt{|d^2|}}{2L^2+1},
\tag{C2}
$$

其中

$$
\ell(d)^2=(\alpha+\beta)^2
=|d|^2+\sqrt{|d|^4-|d^2|^2}.
\tag{C3}
$$

有限 L 的充分门槛是 $\ell(d)^2F_L<R^2$。若 $\ell(d)^2<2R^2$，可取

$$
L\ge1,\qquad
L^2>\frac{\ell(d)^2-R^2}{2R^2-\ell(d)^2}
\tag{C4}
$$

（右端负时仅取 L≥1 即可）。这给严格源余量 $R-\ell(d)\sqrt{F_L}$ 和严格 q 余量 $|d^2|/(2L^2+1)^2$。

以上都是直接代数与范数上界。非 null 条件是此具体 boost 坐标的条件；不能把它自动扩大到 null 位移。null 位移如仍在旧 G，可使用已知 G 场与其小球作局部桥接，而不能在外部靠这个退化矩阵求值。

## 5. 初始 full-germ 匹配，不只是一个点的周期

本节先取初始目标 $Y\in G$，且所选候选 cycle 已满足第 3–4 节的严格源包含条件。此时 $G-Y$ 凸且含 0。根 cover 中把 $(x,w)$ 同比例乘正实数，可把任一 G 内 compact cycle 收到以 Y 为中心的小球内，保持 $w\ne0$ 和所有源点在 G。

包含映射的同伦等价可写明确：令 $d_Y=\operatorname{dist}(Y,G^c)>0$，在全空间 cover 上取

$$
c(x)=\min\{1,d_Y/(2|x|)\}>0,
\qquad (x,w)\longmapsto(c(x)x,c(x)w).
$$

这里 $w\ne0$ 蕴含 $x\ne0$。该映射把全空间 cover 送入以 Y 为中心的半径 $d_Y/2$ 闭球上的 cover，该闭球严格包含于 G；用正比例 $(1-t)+tc(x)$ 给出它与恒等映射的同伦。在原 G 内作此同伦时，凸性保证全部源点仍在 G。因此 G 内 cover 到全空间 cover 的包含确为同伦等价，其 $H_2$ 也是 $\mathbb Z$。这一论证只在 $Y\in G$ 使用；不能对外部目标仅凭全空间 degree 推断原场匹配。

上面的 cycle 投到 $\mathcal Q_2$ 是 +1 sphere。对本题的 M，写 $\alpha/c=\cosh\theta,\ \beta/c=\sinh\theta$，将 $\theta$ 连续缩到 0 就给出 M 到恒等矩阵的路径；实定向 O 也可沿实旋转连到恒等。因此变换后的 sphere 仍为 +1，与真实正根 Cauchy 球同类。

更具体的初始同伦方案如下：先把候选 cycle 与真实小球关于 Y 缩小；在标准化坐标 z 中沿第 3 节路径同伦把球面变成实球。候选 sphere 上 w 从不为 0，S2 单连通，故 w 有连续对数，可用

$$
w_t=\exp\big((1-t)\log w+t\log r_0\big),\qquad r_0>0,
$$

同时把 w 变到一个正实常数；这里不是将正负根作可能经过 0 的线性插值。此全空间同伦的像紧；再用一个共同充分小的正比例因子把整段同伦压入 B(Y,ε)⊂G。两端与原 cycle 之间用 G 的凸性作径向同伦。整个同伦紧、根非零、源场全部实际已知，因此可以用完整 Green 形式作 Stokes。该固定目标同伦的紧核间隙也允许在附近完整目标球内使用第 6 节的近 1 根修正，所以匹配不限于中心点的一次积分。

于是初始目标附近（仍在 G 的一个完整 ambient 小球）

$$
\int_{Z_Y}\eta_\sigma=U_\sigma(Y).
\tag{C5}
$$

这给完整 germ；没有用 Q 上 Dirichlet 值代替其法向迹，也没有把 CK 的自由 Cauchy 数据重新设为 0。

此初始同伦论证应接受一次独立检视，尤其是 sphere 定向、w 的连续对数和 compact homotopy 的源余量。它不是 C146 审查者已经接受的内容。

## 6. 沿给定路径的局部解析拼接

令 γ 是从 G 中一个初始点出发的有限目标路径。在一个闭子段上要求

$$
\inf|d(s)^2|>0,
\qquad \sup\ell(d(s))^2F_L<R^2
$$

并连续选择相位/实 frame/boost。有限参数区间可分成有限坐标片；变换选择必须通过同伦匹配，不能在每个新点任意重选根标签。

以上闭子段不能直接从 $d=0$ 的球心起算；先在原 G 内用已知完整场连接到一个满足所列非 null 条件的初始点。若搬运 Q 零标签，这个初始连接也必须留在实际同一 Q 零分量。相位/frame 的切换必须给出实际连续、分段光滑的 source/root family，或给出留在 G 且保持核间隙的匹配同伦；不能仅把各点的范数估计并列后假定连续选择已经完成。

公式 (C2) 随后给出一个紧的完整 source/root cycle family。尽管显式参数化使用共轭与 Hermitian 范数，局部 holomorphic gluing 可以通过**固定同一目标的源同伦**证明。记其参数化为 $(v_s(\omega),w_s(\omega))$，满足

$$
w_s(\omega)^2=q(\gamma(s),v_s(\omega)).
$$

固定 $s_0$。由紧性、连续性及严格核间隙，缩小参数区间 I 和一个包含所有 $\gamma(s)$、$s\in I$ 的完整目标小球 B，使对 $Y\in B$、$s\in I$、所有 $\omega$ 均有

$$
\left|\frac{q(Y,v_s(\omega))}{w_s(\omega)^2}-1\right|<\frac12.
$$

在此共同目标球内定义

$$
\widehat w_s^Y(\omega)
=w_s(\omega)
\sqrt{\frac{q(Y,v_s(\omega))}{w_s(\omega)^2}},
\tag{C5a}
$$

其中平方根始终取近 1 的唯一分支。于是对**每个固定的 $Y\in B$**，$(v_s,\widehat w_s^Y)$ 是同一个 fiber $X_{G,Y}$ 内的紧闭源链同伦；其两端是各冻结源代表在目标 Y 处的实际根延拓。对固定 Y 的完整闭 Green 形式作 Stokes，得到两端积分相等。这在整个 B 内成立，不是在移动目标总空间上直接套 Stokes，也不是仅以路径上的取值相等代替多复变量身份定理。

每个冻结源代表及其 (C5a) 根给出 B 上 holomorphic 的积分，因而这些积分作为完整 ambient germs 相等。在 $Y=\gamma(s)$ 时 (C5a) 正好等于原 $w_s$，所以它们也等于显式移动 cycle 的积分。有限参数片由这个完整重叠身份逐段拼接。

因此该 **具体路径上** 获得原始完整 field 的匹配解析延拓。Helmholtz 方程可在固定源积分中逐项微分验证，两相从共同初始完整匹配继续。

若 γ 是同一平滑 Q 分支中的路径，且每个新 Q chart 的对应连通分量与已付零片有非空相对开交集，并在该交集上有同一完整场身份，才可用 identity theorem 搬运零标签。只有一条曲线或一列点上的相等不足以支付复二维 Q 上的身份。对某个新 Q 点作离开 Q 的径向延拓，只能先得到 ambient field；不能仅凭“终点又在 Q”给它零标签。本文尤其不宣布整个候选 Lie 型域上的全局单值性或所有 Q 分量的零标签。

## 7. 对 C145017 的第一项实际计算

在其固定实切向路径上令 $\tau=B-B_*\ge0$、$\Delta x=x(B)-x_*$，则

$$
d=(\Delta x,i\tau t_2,i\tau t_3),\qquad
d^2=(\Delta x)^2-\tau^2,
$$

以及精确恒等式

$$
\ell(d)^2=(|\Re\Delta x|+\tau)^2+(\Im\Delta x)^2.
\tag{C6}
$$

普通 G 的门槛是 $|\Delta x|^2+\tau^2<R^2$。若同一 Q 分支首次离开此 G 时 $d^2\ne0$，则

$$
\ell(d)^2=R^2+2\tau|\Re\Delta x|<2R^2.
$$

故该处有一小段严格超出这个 G 的候选付费延拓余量。若出口为 null，等号可能出现，不能从本构造推过该点。是否实际在 017 上发生非 null 出口，需要固定实际 branch 与 G 见证检验。

即使超出了 G，仍须把这些点逐一与完整旧 A0、原 A1 的精确距离条件、015 pieces、各实际 compact-leaf 邻域及其 SAME-Q 零标签比较。不能只与 T∪G 的一个小角比较后称为“新中部到达”。

此处最小可执行任务：提取实际 R 与固定分支；算 (C6)、d² 及完整旧 atlas membership；在确有严格余量的有限子段选择一个 L；给出所有 face/root 同伦与显式 q 余量。没有越过完整旧零 atlas 就只能记为辅助 carrying lemma。

## 8. 与一般 W=T∪G∪A1 的 Cauchy 类 gate

本构造只用了 G，因而是 W 中的一条具体源历史。将来可以使所有源面在 W 内动，但需保留最初实际 Cauchy 类，而不只是固定 Γ^- 后比较纯 T cap。

一个必要的拓扑校准是把 $H_2(X_{W,Y})$ 映入全空间 cover 的 Z。初始正根 Cauchy 球像为 +1。在 review_004 实际处理的固定目标楔形 $\Re\mathfrak a>0,\Re\mathfrak b<0$ 内，T cover 删去 $w=0$ 后同伦于 $S^1$，所以它的 $H_2=0$；此限定类中仅用 T 的 closed 2-cycle 不能承载单位类。

这里不能从“补全 cover 可缩”直接推出删去分支集后的结论。具体使用 review_004 的保持 q 不变的源纤维收缩；它始终保留 $w\ne0$。取全局根 $\sqrt{b-\mathfrak b}$ 并记

$$
Z=\frac{w}{\sqrt{b-\mathfrak b}},\qquad
A_{\rm eff}=\Re\mathfrak a-\frac{(\Im\mathfrak s)^2}{\Re\mathfrak b}>0.
$$

收缩后的删点空间为

$$
\{\Re b>0\}\times
\{Z\in\mathbb C:\Re Z^2>-A_{\rm eff},\ Z\ne0\}.
$$

第二因子的每条射线是从 0 起的区间，且包含任意固定 $0<r<\sqrt{A_{\rm eff}}$ 的圆；正径向同伦将其收缩到该圆而不经过 0。第一因子可缩，故得到所称 $S^1$ 型。端点情形用 review_004 的端点收缩及 $A_{\rm eff}=a_0$ 单独处理，不将含 $\Re\mathfrak b$ 分母的楔形公式代入端点。

这条删点空间的同伦计算是当前设计复算的补充解释，仍待本地核验；不要写成原 native 审查曾证明/接受的内容。原 native 接受的是明确写出的 β+H 与 Stokes 证明。

更重要的是，+1 全空间像只提供必要 gate，不足以唯一决定实际源周期。W 的零像类、源 chart 重叠、未配对根边、D cap、额外 Cauchy face 都可能承载实际完整修正。需要跟踪原类在 W 内的具体紧同伦；不能把“plane charge 没丢”替换成“实际 field 没变”。

若某个后续 Y 的 W-cover 已证明所有 2-cycle 像为 0，则保持单位 Cauchy 类的此类 source family 必在此前失去紧性、触到 q=0 或离开已付 W。这样的“类消失墙”是明确失败 gate；它本身不是 field 奇性或所有其他延拓方法的不可能定理。

### 8A. 球 G 的候选精确“单位类消失墙”（新增，待独立审查）

这里有一个独立于实际 U 数值的反向检验。它不用于宣称新的入射数据，而只计算该源 cover 的同调像。

若 $Z\subset X_{G,Y}$ 为任意紧完整 lifted 2-cycle，其全空间类为 $\nu\in\mathbb Z$，则对每个 entire Helmholtz 辅助测试函数 e，完整闭 Green 形式在全空间的同调不变性及正根小球校准给出

$$
\int_Z\eta[e]=\nu e(Y).
\tag{C7}
$$

不在此处声称实际物理 pair 对新照明具有任何散射性质；(C7) 只是任意 closed cycle 与已知 entire test 的数学配对。

存在 Hermitian 单位 null covector $\lambda$ 满足

$$
\lambda^2=0,\quad |\lambda|=1,\quad
\Re(\lambda\cdot d)=\ell(d)/\sqrt2.
$$

对 $d^2\ne0$，在第 4 节 frame 中取

$$
\lambda=e^{-i\phi}O(e_1-i e_2)/\sqrt2.
$$

这给 $\lambda\cdot d=(\alpha+\beta)/\sqrt2$。对 $d\ne0$、$d^2=0$，另写 $d=p+iq$，其中 $p,q$ 实、$p\cdot q=0$、$|p|=|q|>0$，并取

$$
\lambda=\frac{p/|p|-i q/|q|}{\sqrt2}.
$$

于是 $\lambda^2=0$、$|\lambda|=1$，且 $\lambda\cdot d=\sqrt2|p|=|d|=\ell(d)/\sqrt2$。当 $d=0$ 时任选单位 null covector 即可；该点本已在 G 内。这样 null 的外部/等号情形也已覆盖，没有将第 4 节退化的 boost 当作可用坐标。

现可统一取 $\mu=\overline\lambda$，于是 $\mu^2=0$、$\lambda\cdot\mu=1$，并置

$$
\zeta_t=t\lambda-\frac{\kappa^2}{2t}\overline\lambda,
\qquad e_t(v)=e^{\zeta_t\cdot v},\qquad t\to+\infty.
$$

则 $\zeta_t^2=-\kappa^2$，所以 e_t 是同一固定 κ 的 entire Helmholtz test。源投影紧性给一个 $r_Z<R$ 使 $|v-Y_*|\le r_Z$；Z 的 q 间隙使 Green 核及其源导数有界。将 (C7) 除以 $e_t(Y_*)$，其左侧至多

$$
C_Z(1+t)\exp(t r_Z+O(t^{-1})),
$$

右侧若 $\nu\ne0$，其模为

$$
|\nu|\exp(t\ell(d)/\sqrt2+O(t^{-1})).
$$

所以 $\ell(d)\ge\sqrt2R$ 时必有 $\nu=0$。等号也包括在内，因为每个实际 cycle 是紧支撑在开球 G 内。

与前面的显式内部 sphere 合看：对 $d^2\ne0$ 且 $\ell(d)<\sqrt2R$，存在 +1 cycle；对 null d，该严格不等式等价于 $|d|<R$，可用 G 内真小球。由此给出待独审的精确同调像结论

$$
\operatorname{im}\big(H_2(X_{G,Y})\to H_2(X_{\mathbb C^3,Y})\simeq\mathbb Z\big)
=\begin{cases}
\mathbb Z,&\ell(Y-Y_*)<\sqrt2R,\\
0,&\ell(Y-Y_*)\ge\sqrt2R.
\end{cases}
\tag{C8}
$$

这只计算**球内 compact source cycles 的全空间单位类**；不计算 W 的所有同调，不判定真实场在墙处必有奇性，也不把全空间类相同升级为实际完整周期相同。单值场与 SAME-Q 标签仍遵守第 5–7 节的实际路径与匹配要求。为了避免以漂亮公式替代审核，(C8) 应与 sphere 构造一起交独立审查，不能作为现成 native accepted 前提。

## 9. 对本路线与 Zerner/Persson 前沿路线的共同反检验

以下完整 sharp 对是此前已使用的机制反例，**不是合法物理 CB pair**：

$$
V_\sigma(z)=\frac{2z_1e^{\sigma i\kappa z_3}}{z_1^2+z_2^2},
\qquad Q_0=\{z_1=0\}.
$$

它在极点外满足 Helmholtz，具有全 sharp 对称，且在 Q0 的 $z_2\ne0$ 部分为 0，但

$$
\partial_{z_1}V_\sigma|_{Q_0}
=2e^{\sigma i\kappa z_3}/z_2^2.
$$

沿 Q0 上实路径 $(0,t,0)\to0$，每一点都有完整 holomorphic germ，且 Q0 本身非特征、路径切向非 null；实际正常 Cauchy 迹仍会发散。两个极超平面的法向 $(1,\pm i,0)$ 是 characteristic。

在中心 $(0,t,0)$ 附近，原场到这两个极超平面的复欧氏距离为 $|t|/\sqrt2$。本球面搬运的实位移极限为 $\sqrt2R$；取允许的 R 后，恰不能保证越过 t=0。可支付局部半径或固定比例增益并不提供全中部的统一正步长；连续改换小球可能形成无穷级数步长且在真 characteristic wall 前停住。

对 Zerner/Persson 型主机制，同样必须区别：

1. $Q$ 非特征、路径速度非 null，不等于实际已知单侧域的 frontier conormal 非特征。
2. 输入必须是一侧实际 full holomorphic field 及匹配域；只有零 Dirichlet 数据并不足够。
3. 用局部延拓定理得到一个新完整 germ 后，新目标处的小 Cauchy 球才成为合法后续源面；不能在定理输入中预先使用它。
4. “每一步有某个半径”不等于已覆盖某个预定紧中部区间。还须给实际一侧域、前沿几何、特征主符号的非零见证及可用半径的有限接力控制。
5. 若首次遇到主符号退化、实际域不能覆盖所需半侧、或源类/根间隙无法保持，应记录这个精确 gate。不得用 017 原源 incidence cloud 的有界性代替有限接力证明。

没有必要把这些量预先都变成全局额外假设；可先对一个具体已付前沿求值并尝试证明下一段。但不能从局部许可直接宣称全中部。

## 10. 成功与退出范围

本辅助构造的最小成功是：一个明确的 017 Q 子段，完整 old-zero-atlas 外有实际新点，所有源面在原 G、根与初始 Cauchy 类完整匹配，并得到相同两相的完整 Helmholtz 延拓与 SAME-Q 零标签。

这仍不等于 017 physical match、018 eventually-fixed compact representation 或一个有限 balanced target 的修正预算。源类可能携带非零修正；需要后续独立消费者和完整 R 分析。固定 G 的有界搬运域也不会直接覆盖无穷远尾。

若实际分支只给 null 出口、Lie 门槛已用尽、所有候选点仍在完整旧零 atlas、初始同伦不成立、或需要某个未付源面，则如实退出为 carrying lemma/几何反检验，不升格为中部突破。

