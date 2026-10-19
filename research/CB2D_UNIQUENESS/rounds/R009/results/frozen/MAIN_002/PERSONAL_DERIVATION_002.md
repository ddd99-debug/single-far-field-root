# R009 MAIN002 — 同一零支的两点源配对与固定单列的全局反检验

2026-10-19。原 main 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf；problem cb2d/CB2D-R001-20261016；activation CB2D-R009-20261019T044601Z-54288054。RH_MODE=RETHLAS_ONLY；requested gpt-6-astra/ultra，实际后端权重 UNKNOWN。唯一 HARD_END=2026-10-19T10:46:01.745453Z。

**AUTHOR_RESEARCH，等级 D；本子回合 CHECKPOINT，不结束 R009。** 第一机制实际计算同一 S 的反射两点乘积及完整源残余；第二机制用显式抽象算子反检验一种不同的直接 N2 推断。第二构造不是障碍、源密度或物理同数据对。001 文件及历史审查范围不改。本文没有排除实际到达类。

## 0. 固定物理对象、入口与依赖

条件性假设原严格嵌套同数据对 \(D_-\Subset D_+\) 存在。固定原 \(k>0,d=(\cos\alpha,\sin\alpha)\)、系数一
\[
 p(z,w)=\exp\{\tfrac{ik}{2}(e^{-i\alpha}z+e^{i\alpha}w)\},
 \qquad p^\#=p^{-1}.                                      \tag{0.1}
\]
原内场在真实环域 \(A=D_+\setminus\overline{D_-}\) 为 \(U=U_-\)，两完整壁为零。\(q_-,q_+\) 是各自材料向流体的实际法向密度，不识别二者。置
\[
 u_1=U,\quad u_2=\bar U,\quad f_{1,j}=q_j,\quad f_{2,j}=\bar q_j,
 \quad V=1_AU,\quad \sigma=q_-\delta_{\Gamma_-}-q_+\delta_{\Gamma_+}.
\]
\(V\in H_c^1\)、\((\Delta+k^2)V=\sigma\)。这个旧接口保留整个环域共振核；本稿不作谱逆。X2 的隐藏流体不能套用这个环域等式。

\(S\) 是原外壁真实零芽在 \(\Omega=G_-\times G_-^*\) 中选定的连通正规化；原 R、disk 覆盖及 mu 固定。选一个已实现的有限层 Delta非零 collar，另一坐标紧离源壁，保留 fixed-END 方程
\[
 \mathbf F_t(\xi)=\boldsymbol{\mathcal X}_0(\xi)
 -\frac i2\int_t^T J((\xi_1-b(r))(\xi_2-\bar b(r)))
       \binom{q_-(r)}{\bar q_-(r)}\,dr
 +\frac{i\nu}{2}\mathbf B(\xi),\quad
 \mathbf F_t(b(t),\phi(b(t)))=0.                           \tag{0.2}
\]
Xcal0 含两个原平面、完整 E/Ec/log、远弧及正则余项；nu 不可调。旧限定结论对某紧子弧事件给
\[
 \mu(E_I)\ge\frac{1-|\xi_*|}{1+|\xi_*|}\omega_V^{u_*}(I_0)>0. \tag{0.3}
\]
本稿不证明 collar 存在。R005 C 仍仅为旧审查的同 q/S/原 mu 正 Mixed，不保证此非退化类承载质量，不排除 corner 共存。

本次全文读 A/B/C 冻结001及本人001_v2；完整源 log 定义从 R002 GLOBAL_PRODUCT_SOURCE_GROWTH_002 和 M_GLOBAL_LOG_LIFT_004 全文重核。R001 ROOT_FULL_SOURCE_RADIATION_001 只采用其中本地完整重算的二维源常数。旧继续/原mu结论按001账本的准确hash、范围复用，不新审十九前件。精确记录见 READ_LEDGER_002.json。

## 1. 先支付同一实际 S 上的反射和返回

令 \(a_0\in D_-\)。对每个内源点 a，完整源定义给
\[
 \ell_a(s)=R(s)+l_a(z(s))+l_a^*(w(s)),\qquad
 e^{\ell_a(s)}=(z(s)-a)(w(s)-\bar a).                       \tag{1.1}
\]
\(l_a\) 是 \((z-a)/(z-a_0)\) 的无穷归一化 log，\(l_a^*(w)=\overline{l_a(\bar w)}\)。这里不用内壁 Schwarz 函数。

交换共轭保持物理外壁零芽，因而保持其不可约分量；正规化给反全纯 involution \(\rho:S\to S\)。原物理芽上 R 实，由身份继续
\[
 z(\rho s)=\overline{w(s)},\quad w(\rho s)=\overline{z(s)},\quad
 R(\rho s)=\overline{R(s)},\quad \ell_a(\rho s)=\overline{\ell_a(s)}.
                                                               \tag{1.2}
\]
这只用原分量和规范 lift。# 在 mixed 点 s 处仍不是同点共轭。

取物理外壁点 s0、实际 collar 内部点 s 和路径 alpha:s0→s；外壁圈为 gamma。B 的合法闭圈
\[
 \alpha^{-1}*\gamma*\alpha,\qquad
 (\operatorname{wind}_z,\operatorname{wind}_w)=(1,-1)       \tag{1.3}
\]
确回到原正规化点及 germ；并非沿内壁完成一周。alpha逆*gamma*(rho alpha) 只到 rho s，再拼反射路径的绕数为(2,-2)。后文只沿实际路径选支，不填充这个圈，不假定任意投影路径有返回根。

若参考图 \(n=(R-L)/(2\pi i)\)，反射图 \(L^\rho=\bar L+2\pi im\)，则
\[
 n^\rho=-n-m.                                             \tag{1.4}
\]
参考改变、整数改变必须同步，不能另择有利层数。

## 2. 第一机制：两点乘积是否越过001的线性迹障碍？

### 2.1 完整核与真正共同开集

令 \(\kappa=k^2/4\)，
\[
 J(t)=\sum_{m\ge0}\frac{(-\kappa t)^m}{(m!)^2},
\]
\[
 E_1(t)=\left[\frac i4-\frac{\log(k/2)+\gamma}{2\pi}\right]J(t)
       +\frac1{2\pi}\sum_{m\ge1}\frac{H_m(-\kappa t)^m}{(m!)^2},
 \quad E_2=E_1-\frac i2J,\quad
 \Phi_e(t,\ell)=E_e(t)-\frac{J(t)\ell}{4\pi}.                \tag{2.1}
\]
全部项保留。系数递推给
\((t\partial_t^2+\partial_t+\kappa)E_e=J'/(2\pi)\) 和
\((t\partial_t^2+\partial_t+\kappa)(J\log t)=2J'\)。
所以完整 Phi 才在源变量的非奇异割域解 Helmholtz。

两个真实场先在共同物理外域相等。取该外域一个物理点的复邻域，由实解析唯一性得到**共同复开集、同一实际 log 支**上的相等。再沿真实内场域到外壁邻域继续，外源总场的继续等于内场，而不是外材料内零延拓。物理外壁 oval 自身不必含有位于 \(G_+\times G_+^*\) 的复开片；不能拿它代替这个起始共同开集。

外源继续可由内场表示承接；但其积分跨原外源特征面时，原参考积分不等于继续值。若写
\[
 I_{+,e}^{\rm cont}=I_{+,e}^{\rm ref}
                         +\mathcal H_{+,e}^{\rm path},     \tag{2.2}
\]
Hpath 保留完整源跳跃、端点及整连接。身份继续仅控制这个完整和，不支付逐源点积分无代价穿壁。本稿不要求或声称每条 S 路径上各个外源核都可不加修正地继续。

### 2.2 合法的反射两点核

取 s,t∈S 的实际内部点，P=(z(s),w(s))、Q=(z(t),w(t))。第一计算范围明确限定：四个物理特征点
\[
 \mathscr A_P=\{z(s),\overline{w(s)}\},\qquad
 \mathscr A_Q=\{z(t),\overline{w(t)}\}                       \tag{2.3}
\]
互不相同且不在 Gamma+。P,Q 在原 Omega，故这些点不在内材料或内壁。点若在 G+，不产生环域内小圆项。这只是合法局部计算范围，不称其穷尽到达。

在源变量 a 的物理环域中对四点切开有限弧，记录一侧 log 和实际绕数。置
\[
 T_P(a)=\Phi_1((z(s)-a)(w(s)-\bar a),\ell_P^{\rm cut}(a)),
 \qquad Z_{P,Q}(a)=T_P(a)\overline{T_Q(a)}.                 \tag{2.4}
\]
反射切口/整数按(1.2)–(1.4)配对后，准确有
\[
 \overline{T_Q(a)}=
 \Phi_2((\overline{w(t)}-a)(\overline{z(t)}-\bar a),
                         \ell_{\rho t}^{\rm cut}(a)).      \tag{2.5}
\]
这是不同实际点 t、rho t 的关系。若参考不匹配，先补 \(-imJ/2\)；不能径用(2.5)。Ec 的完整常数正是这里所需。

### 2.3 两点的完整两壁残余

在每个割域片令 \(L=\Delta_a+k^2\)。乘积法则给
\[
 \boxed{L Z_{P,Q}=
 W_{P,Q}:=2\nabla T_P\cdot\nabla\overline{T_Q}
                         -k^2T_P\overline{T_Q}.}          \tag{2.6}
\]
W 一般非零；两个因子齐次不使乘积齐次。

对原相位 \(\epsilon=1,2\)，定义
\[
 \ell_\epsilon(Z)=\int_{\Gamma_-}f_{\epsilon,-}Z
                      -\int_{\Gamma_+}f_{\epsilon,+}Z.
\]
割线法向由负侧指向正侧，定义
\[
 \mathcal J_\epsilon(Z)=\sum_e\int_e
   \{u_\epsilon[\partial_{n_e}Z]-[Z]\partial_{n_e}u_\epsilon\}\,ds.
                                                               \tag{2.7}
\]
切口交点细分成有限片；非奇异交点的小圆项为零，重合边的乘积跳跃不能删去。用准确代数
\[
 [T\bar Q]=[T]\{\bar Q\}+\{T\}[\bar Q],\qquad
 \{T\}=(T_++T_-)/2                                        \tag{2.8}
\]
及其法向导数。只有 P 核跳跃时
\([Z]=-i\varepsilon_PJ_P\bar T_Q/2\)；只有 Q 核跳跃时
\([Z]=+i\varepsilon_QT_P\bar J_Q/2\)。反射的相反符号保留。

四点分离时，完整洞圆贡献是
\[
 \mathcal E_\epsilon(P,Q)=
 \frac12\sum_{v\in\mathscr A_P\cap A}u_\epsilon(v)\overline{T_Q(v)}
 +\frac12\sum_{v\in\mathscr A_Q\cap A}u_\epsilon(v)T_P(v).    \tag{2.9}
\]
值按相邻割域支。某端点合法单侧趋于原零壁时，u=O(r)，该单端点项为零；不由此取得并点极限的统一界。P=Q 或特征点合并须另做 log乘积分析；这里**没有**直接取模平方极限。

在截去小圆的各片，壁项为 ell，切口之和为−J，洞圆之和为+E。因此
\[
 \boxed{\ell_\epsilon(Z_{P,Q})
 =\int_Au_\epsilon W_{P,Q}\,dx+
        \mathcal J_\epsilon(Z_{P,Q})-\mathcal E_\epsilon(P,Q),
       \quad \epsilon=1,2.}                              \tag{2.10}
\]
端点系数的证明：单特征奇项是 \(-\log(a-v)/(4\pi)\) 或反向特征版本，洞法向导数主项 \(1/(4\pi r)\)，另一核在 v 正则，积分给一半。剩余洞圆项 O(r|log r|)；体项至多 O(1/r)+O(|log r|)，二维可积。一般路径只能逐图应用此式，保留(2.8)和整数变换。未把全局继续假设写进局部证明。

### 2.4 原平面、原nu和全部源弧实际给出的关系

第一相写明如下；另一相由真实 companion 和(2.5)全部保留。各壁合法参考积分为 \(I_j^{\rm ref}(P)\)。原 fixed-END/实际层给
\[
 p(P)=I_-^{\rm ref}(P)-\frac{i\nu_P}{2}B(P),\qquad
 B(P)=\int_{\Gamma_-}J_Pq_-=\int_{\Gamma_+}J_Pq_+ .
\]
若 \(\ell_j^{\rm cut}-\ell_j^{\rm ref}=2\pi i m_{j,P}(a)\)，令
\(M_{j,P}=\int_{\Gamma_j}m_{j,P}(a)J_P(a)q_j(a)ds\)，则
\[
 I_-^{\rm cut}(P)=p(P)+\frac i2(\nu_P B-M_{-,P}),\qquad
 I_+^{\rm cut}(P)=p(P)-U_+^{\rm ref}(P)-\frac i2M_{+,P},
\]
\[
 d_P:=I_-^{\rm cut}-I_+^{\rm cut}
 =U_+^{\rm ref}(P)+\frac i2(\nu_PB-M_{-,P}+M_{+,P}).         \tag{2.11}
\]
m 是各完整源弧的真实分段整数，不能换一个整圈整数抹掉它。原p系数一在这里完整使用。U+ref仅在自己的ii产品参考域为零；其他域保留它及路径连接，改名为Ktr也不使它为零。在 collar 内部的局部图，nu包含相应 fixed-END 参考变换；原(0.2)的移动下限没有删除。

完整反射 tensor 配对确给
\[
\begin{aligned}
 I_-^{\rm cut}(P)\overline{I_-^{\rm cut}(Q)}
 -I_+^{\rm cut}(P)\overline{I_+^{\rm cut}(Q)}
 &=d_P\overline{I_+^{\rm cut}(Q)}
   +I_+^{\rm cut}(P)\bar d_Q+d_P\bar d_Q. 
\end{aligned}                                             \tag{2.12}
\]
左边每项是**两独立源变量**的双积分。例如内项为
\(\int\!\int q_-(a)\bar q_-(b)T_P(a)\bar T_Q(b)\,ds_a ds_b\)。
它不是(2.10)的单源矩 \(\int q_-(a)T_P(a)\bar T_Q(a)ds_a\)。
强行 a=b 同时改变积分维数和源权，没有依据。

把外源的完整继续与内源实际值匹配后，两者都等于p，tensor差确为零；拆回(2.2)的全部历史，正好还原(2.12)，并不令某个d、M或端值为零。身份继续在该接口所支付的只是这个完整和，不是缺项的乘积矩估计。

### 2.5 对001障碍的准确影响

001齐次迹空间要求Lt=0；Z因(2.6)在其外，故旧距离障碍不直接禁止Z。但也不能沿用齐次源配对为零。新增自由正由(2.10)的体项、切口和端点支付。

001的 \(w_b=-R_{k^2}V_b\)、\(Lw_b=V_b\)，满足
\(\langle\sigma_a,w_b\rangle=G_{ab}>0\)作为正定矩阵。若欲由上述P,Q的组合迫使G为零，必须证明其W/J/E和壁补集在指定极限中抵消；线性零史和(2.12)没有这种估计。未经控制的端点极限、积分、无穷路径和谱和均不能交换。

**第一失败行：合法反射tensor身份 ⇒ 单源乘积配对(2.10)为零。**
前件只控制双源乘积；后件仍有完整W/J/E。这不是A原单核预算再代入：本次实际算了乘积新强迫、四端点、乘积跳跃及源变量数的差别。但结果仍是D，不证明原物理对象不存在。

## 3. 第二机制：原单平面与全局算子次序能否直接排除N2？

这是一个不同的直接N2接口筛查，不依赖mixed局部提升，不解新入射散射：原单列相等，即使附加强全局代数条件，是否足以得整个对象相等？下列计算给非零残余，严格区分抽象失败和物理未证。

### 3.1 原真实数据到底指定什么

原fixed d的完整真实源给
\[
 F_j(\theta;d)=-\int_{\Gamma_j}e^{-ik\theta\cdot a}q_j(a)ds,
 \qquad F_-(\theta;d)=F_+(\theta;d)\not\equiv0.             \tag{3.1}
\]
两壁及不同q仍在。若记一个全角算子为mathsf F，测量只指定它作用于单位点质量delta_alpha的列，因为
\[
 \int e^{ik\theta(\varphi)\cdot x}\,d\delta_\alpha(\varphi)=p(x).
\]
没有以L²密度代换原平面，也没有对d求导或另解入射。其他列未从原测量得到。

这里不导入未读证明的物理算子定理。仅为检验拟议闭合，**额外赠予**抽象算子：解析核、幺正
\(\mathsf S=I+i\mathsf F/(4\pi)\)、交换/反向互易，甚至正的相位生成元增量。若这些仍不能由原非零列相等推出算子相同，就仍欠原源几何可观测性。以下不声称额外条件已由任意原双壁付清。

### 3.2 显式构造、完整算子和残余

在 \(\mathcal H=L^2(S^1,d\varphi)\) 令
\[
 g(\varphi)=(2\pi)^{-1/2},\qquad
 h(\varphi)=\frac{\cos 2(\varphi-\alpha)-\cos 4(\varphi-\alpha)}
                  {\sqrt{2\pi}}.                         \tag{3.2}
\]
积分给norm g=norm h=1、g垂直h，h(alpha)=0。g,h实解析，且f(varphi+pi)=f(varphi)。设 \(P_fv=f\langle f,v\rangle\)，固定 \(0<a,b<\pi\)，
\[
 \mathsf S_0=I+(e^{ia}-1)P_g,\qquad
 \mathsf S_1=I+(e^{ia}-1)P_g+(e^{ib}-1)P_h.                \tag{3.3}
\]
在g,h及其无限维正交补上均为单位模标量，所以在**整个**H上幺正。未截掉正交补。相位生成元
\(A_0=aP_g,\ A_1=aP_g+bP_h\)，其差 \(bP_h\ge0\)；更具体地，路径
\(A(t)=aP_g+t bP_h,\ 0\le t\le1\) 也有非负相位速度。
令 \(\mathsf F_j=-4\pi i(\mathsf S_j-I)\)。实函数乘积和反极对称给
\[
 F_j(\theta,\varphi)=F_j(\varphi,\theta)
                  =F_j(\varphi+\pi,\theta+\pi).           \tag{3.4}
\]
光滑有限秩核合法作用于分布delta_alpha。于是
\[
 \mathsf F_0\delta_\alpha=\mathsf F_1\delta_\alpha
   =-2i(e^{ia}-1)\mathbf1\ne0,
\]
\[
 \boxed{\mathsf F_1-\mathsf F_0
       =-4\pi i(e^{ib}-1)P_h\ne0,\qquad
       (\mathsf F_1-\mathsf F_0)\delta_\alpha=0.}           \tag{3.5}
\]
非零残余的Hilbert--Schmidt范数是 \(4\pi|e^{ib}-1|\)。
严格沿h的正相位变化仍不被原平面列看到。

常数与二维光学归一化一致：从幺正性纯代数得
\[
 \frac{\mathsf F-\mathsf F^*}{2i}
                 =\frac1{8\pi}\mathsf F^*\mathsf F.       \tag{3.6}
\]
对角核值给Im F(alpha,alpha)=||F(.,alpha)||²/(8pi)。
共同列c=−2i(e^{ia}−1)满足
Im c=2(1−cos a)=|c|²/4。没有删光学正量；本段也不把两个共同正量相减作矛盾。

### 3.3 精确反检验范围

(3.3)不声称由任何障碍、原q、环域本征空间或完整E/J/log历史实现。没有把q±替换成g/h；没有物理匹配、参数搜索或辅助入射。a,b只是抽象算子固定相位，不是原k或几何。有限秩用于反检查命题，不是原场有限模态近似。

被否定的只是“同一非零单位平面列 + 上述代数性质 ⇒ 两算子相同”。它不否定原N2；更不说明真实源实现缺乏额外信息。实际完整两壁源、所有共振核和隐藏流体仍在(3.1)后未被该抽象论证使用，未被假设为零。修复路线必须从**原双壁源实现**证明非零差模态不可能对alpha不可见；资料尚未给出这种严格可观测性。该物理前提不因定义一个算子空间自动出现。

第二机制确实不同于第一机制：它直接检查单平面全局角算子的推断，并给出非零差算子；第一机制在实际S上算了乘积源矩与体/端项。第二机制只是D级抽象反检验，没有声称付清全源不相容，不把它当作新物理失败实例。

## 4. 新信息、作用域和当前四层状态

最强新增实际计算是(2.10)，连同(2.5)、(2.11)、(2.12)。它说明反射两点怎样保留完整源以及新增乘积强迫和四端点，未实质减少排除所需假设，故D而非I。第二机制最强失败式是(3.5)，只反驳其抽象推断。

原p实际用于(0.1)、(2.11)全部源零式及(3.1)的单位点质量；第二真实壁用于共同开集、全壁配对及完整外源参考。实际同分支用于(1.1)–(1.4)及选取P,Q，不构造新S或新mu。原ph体强迫未删除；(2.6)显示同类ambient强迫。源正则余项、端点、整数、共振核都未丢弃。

- 已实现Delta非零collar：未排除，条件正原mu下界仍在。
- 有限层奇异/非正规mixed：无新增一般继续或排除；whole OPEN前提不改。
- finite-base/high-layer、corner和infinity：仅保留旧范围，不以尾权重消普通mu。
- M、一般N2、原CB2D：UNPROVED；X2：本稿NOT_COVERED。
- 新稿及本次核对：AUTHOR_RESEARCH；无新独立审查、RETHLAS_VERIFIED或HORIZON_LEAN_VERIFIED。

**唯一第一开放箭头：原固定系数一平面、完整双壁实际源和同一S整体关联，排除已实现的有限层非退化mixed collar。** 一般奇异类仍另欠；此较小目标不冒充M。

**单一下一决定：** 外层递送A/B第二稿冻结全文后，做一次具体源残余合流，将其实际局部Cauchy/两点传递对象写成(2.10)的W/J/E和(2.11)参考项，检查是否支付单源乘积矩或原源特定可观测性。若仍是tensor乘积、共同单列、合法周回或完整恒等式，拒绝升级，不重复该接口。不预判未到稿，不要求网页补式，不启动下一轮。

## 5. 复现与执行界限

先核对冻结清单52文件，再读指定全文。检查(1.2)的真实反射log，(2.1)逐系数PDE，(2.6)乘积法则，(2.8)完整跳跃及(2.9)半端点系数；按实际环域法向重算(2.10)。最后代入fixed-END、nu、M±和外源参考，检查(2.12)两个独立源变量。抽象反检查仅用(3.2)三角正交积分与完整投影算子。

没有数值散射、几何优化、辅助物理入射、模型调用或新导入的外部定理。使用本地direct-proving、construct-counterexamples（仅抽象引理）、identify-key-failures；skill不放宽用户限制。

本阶段未重试被拒绝的native memory_init/search，也未换通道、模型或直接写库。001实际拒绝仍保存；002正常文件不冒充native memory。没有执行Goal/Git/服务/权限操作；不声称外层控制和发布已完成。

## 6. 本子回合后续实算的承接

本稿完成上述两项计算后，继续完成 ACTUAL_OVAL_COVARIANCE_002.md 的实际源攻击，作为本阶段完整推导的一部分。该补充在原频率、原S物理外壁零卵形上证明单源矩的准确非零残余

    N² B_epsilon,N -> -(1/4) integral_Gamma+ f_epsilon,+ |chi|²。

它使用原两壁正距离、完整Hankel核的log主项和可控正则余项；原单位p支付q+不恒零。没有新物理入射或改变q。原线性源矩的tensor差仍为零，因而明确反检验了由tensor身份直接推单源矩零的候选箭头。补充全文给出傅里叶系数1/(2|xi|)、O(N^-2)误差及两相，未依靠本稿四端点公式的未付对角极限。

本阶段最强**实际源**关系以该补充(C.3)为准；抽象算子例子仍仅为非物理D级反检查。新关系没有排除实际collar，等级不提升。下一单一合流检验相应具体化：核对A/B第二稿的两点/传递对象究竟控制两个独立源变量的tensor，还是能够合法控制这个已有非零残余的单源矩；完整保留其W/J/E、整数和参考项。不能通过记号相同把两者混为一量。
