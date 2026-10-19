# R009 B002 — 原 S 上合法反射的双点核、完整跳跃与共端点抵消

作者研究，RH_MODE=RETHLAS_ONLY，等级 D。终端 verdict 为 CHECKPOINT。这是同一 R009 的第二实质子回合；不是新轮、独立审查或整题证明。

problem_id=`cb2d/CB2D-R001-20261016`；activation=`CB2D-R009-20261019T044601Z-54288054`；唯一 T0=`2026-10-19T04:46:01.745453+00:00`，HARD_END=`2026-10-19T10:46:01.745453+00:00`。数学基线 `a1d964c5e2ee721773036874f0d5c653997bcc5d`；任务固定提交 `73ead2a2bb2603e27903e5c0a59ccc0a4a8166c0`。原 native main 定位值 `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf` 不变；未操作或另称实时核验。requested gpt-6-astra/ultra，实际后端权重 UNKNOWN。

## 1. 范围、实际对象与本次承重

条件假设原严格嵌套等数据对存在，令
\[
 A=D_+\setminus\overline {D_-},\qquad L=\Delta+k^2,
 \qquad U=U_-|_A,\qquad (u_1,u_2)=(U,\bar U).
 \tag{1.1}
\]
原固定系数一平面为 \(p=e^{ikd\cdot x}\)，内场是这个平面加原出射散射场。\(LU=0\)，在两张完整真实壁 \(\Gamma_-,\Gamma_+\) 上均 \(U=0\)。材料法向 \(\nu_j\) 指向流体；环域外法向在内壁是 \(-\nu_-\)，在外壁是 \(+\nu_+\)。原密度
\[
 f_{1,j}=q_j=\partial_{\nu_j}U,\qquad f_{2,j}=\bar q_j
 \tag{1.2}
\]
从未变为自由数据。外壁的这项等同使用共同外域及内场在真实外壁邻域的光滑继续。外源材料内的零支没有替代这里的 U。全体 Dirichlet 共振核仍保留；非嵌套 X2 的隐藏流体不在这个环域计算内。

\(S,R,\sigma\) 是原外壁物理零芽选择的连通正规化、规范对数及反全纯反射。\(\rho(z,w)=(\bar w,\bar z)\)，\(X_s=(z_s,w_s)\)，且
\[
 X_{\sigma s}=\rho X_s,\qquad R(\sigma s)=\overline{R(s)}.
 \tag{1.3}
\]
选择同一实际有限层 collar 的内点 s,t；先避开有限个本次源端点碰撞，再分别计算反射对角和 collar 壁极限。这里“内点”指原 S 的实际点，不是任意复坐标。若其另一特征点进入 A，则 §6 的内部端点项必须留下；若在外部则没有该项；到物理壁时因 U=0 单独取极限。没有假设一种源域覆盖全部实际领圈。

本次已全文读冻结 A001 的 PERSONAL_DERIVATION_001、MAIN001 的 PERSONAL_DERIVATION_001_v2。它们是 D 级作者稿；下文重算使用的恒等式，不把其 RESULT 当证明。A 已做过单个完整 Phi 代入预算；本稿计算的是两个核的乘积，其体强迫、交叉跳跃和共端点都不同。MAIN 的齐次迹距离障碍和强迫 Gram 均不被预设为零。

001 的完整读取账本中 35 项重新哈希全部相同；原有限基底链、准确 R1 首报/范围/重建、MAIN005 裁决和 R005 C 原范围按同上下文读取复用。R005 C 不升级，不重审十九前件。finite-base R 不用作 proper 或有限根；whole-OPEN P_hist=0 不在本稿承重中。原 disk 和原 mu 保持；若实际非退化 collar 存在，旧条件正下界保持，本文没有使它消失。

## 2. 出入射符号、真实反射与实际整数

设 \(\kappa=k^2/4\)。对物理源变量 a（实平面以复坐标表示），写
\[
 T_s(a)=(z_s-a)(w_s-\bar a),\quad
 J(T)=\sum_{m\ge0}\frac{(-\kappa T)^m}{(m!)^2},
\]
\[
 E_+(T)=\left[\frac i4-\frac{\log(k/2)+\gamma}{2\pi}\right]J(T)
 +\frac1{2\pi}\sum_{m\ge1}\frac{H_m(-\kappa T)^m}{(m!)^2},
 \qquad E_-=E_+-\frac i2J,
\]
\[
 K_s^\epsilon(a)=\Phi_\epsilon(T_s(a),\ell_s(a))
 =E_\epsilon(T_s(a))-\frac{J(T_s(a))}{4\pi}\ell_s(a),
 \qquad \epsilon\in\{+,-\}.
 \tag{2.1}
\]
全部整余项和 log 均保留。\((T\partial_T^2+\partial_T+\kappa)J=0\)，而作用在 E 上为 \(J'/(2\pi)\)，作用在 \(J\log T\) 上为 \(2J'\)。逐级数系数即得这三个式，故完整 K 在实源变量的无切口、无端点处满足 LK=0。E 单独不满足该方程。

内壁实际参考由
\[
 \ell_s(a)=R(s)+l_a(z_s)+l_a^*(w_s),\qquad
 l_a(z)=\log\frac{z-a}{z-a_0}
 \tag{2.2}
\]
及原归一化 log 给定。它不是本次任选的层。真实反射逐项给
\[
 T_{\sigma t}(a)=\overline{T_t(a)},\quad
 \ell_{\sigma t}(a)=\overline{\ell_t(a)},\quad
 K^-_{\sigma t}(a)=\overline{K^+_t(a)},\quad
 p^{-1}(X_{\sigma t})=\overline{p(X_t)}.
 \tag{2.3}
\]
其中 \(p(z,w)=\exp\{ik[(d_1-id_2)z+(d_1+id_2)w]/2\}\)。所以反射不仅改变量，还把出射核改为入射核。若反射后仍用出射核，则准确多出
\[
 K^+_{\sigma t}=\overline{K^+_t}+\frac i2\overline{J(T_t)}.
 \tag{2.4}
\]
不能把 (2.4) 的最后一项在单壁或源子弧上删掉。对另一相则 \(K^+_{\sigma t}=\overline{K^-_t}\)。这给本稿所有相位交换，未将混合点的 # 写成同点共轭。

### 2.1 同一 S 的实际路径，而非假设闭合

复用 001 已构造的路径：原外壁实际物理闭圈 \(\gamma\) 基于 \(s_0\)，\(\alpha:s_0\to t\) 在同一 S 中。按书写顺序行走，
\[
 c=\alpha^{-1}*\gamma*\alpha:t\to t,
 \qquad \beta=\alpha^{-1}*\gamma*(\sigma\alpha):t\to\sigma t.
 \tag{2.5}
\]
\(c\) 的绕数是 \((1,-1)\)；\(\beta*(\sigma\beta)\) 与 \(\alpha^{-1}*\gamma^2*\alpha\) 同伦，绕数 \((2,-2)\)。它们没有围成紧 S 区域的已付结论。\(\gamma\) 逐点被 sigma 固定，不能把其参数擅自反向。

沿紧路径作有限 log 图覆盖，\(n_j=(R-L_j)/(2\pi i)\)。若 \(L_{j+1}-L_j=2\pi i h_j\)，则 \(n_{j+1}=n_j-h_j\)。在共轭匹配的反射图，\(n_{\sigma t}=-n_t\)；若反射参考另外加了 \(2\pi i h\)，则 \(n_{\sigma t}=-n_t-h\)。这项 h 由参考转换确定，不能为了零式重选。

对内壁每个源 a，(2.2) 沿 beta 的增量准确为 \(\overline{\ell_t(a)}-\ell_t(a)\)；插入完整 gamma 的两个单坐标增量抵消。外壁源恰位于 gamma 上，不能把这个没有源碰撞的内壁运输公式直接搬过去。外壁须指定源变量切口、壁参考及端点绕行，产生 §4 的实际整数函数；本稿完整留下它们，不声称 beta 已使外壁核全局单值。

对 collar 的固定 END 历史，原第一行
\[
 F_{1,t}=\mathcal X_1-\frac i2 A_{q,t}+\frac{i\nu}{2}B_q
\]
经合法反射成为
\[
 F_{2,t}(\rho X)=\overline{\mathcal X_1(X)}
 +\frac i2\overline{A_{q,t}(X)}
 -\frac{i\nu}{2}\overline{B_q(X)}=0.
 \tag{2.6}
\]
源弧仍是原 \([t,T]\)，密度变为原 \(\bar q\)，z 特征端点变为 w 特征端点，跳跃符号反转。没有把该弧换为补弧；若更换 END，必须另加准确完整 B 和相应整数。第二行反射同理。这些是实际路径选择留下的限制，但尚不是新的不相容。

## 3. 第一次双点攻击：完整源矩的反射配对是秩一恒等式

对内壁完整源，原 S 上两行零式准确是
\[
 I_{-,+}(s)=\int_{\Gamma_-}K_s^+(a)q_-(a)ds_a=p(X_s),\qquad
 I_{-,-}(s)=\int_{\Gamma_-}K_s^-(a)\bar q_-(a)ds_a=p(X_s)^{-1}.
 \tag{3.1}
\]
故两个实际点及其合法反射给
\[
 \iint_{\Gamma_-^2}K_s^+(a)K^-_{\sigma t}(b)
             q_-(a)\bar q_-(b)ds_a ds_b
 =p(X_s)\overline{p(X_t)}.
 \tag{3.2}
\]
在有限个实际点上，右边矩阵是向量 \((p(X_s))\) 的秩一 Gram。它严格保留了原单位平面，然而 (3.2) 是 (3.1) 的乘积；并未给另一行独立方程。另一相得到 \(p(X_s)^{-1}\overline{p(X_t)^{-1}}\)，也是如此。两行不在原 mixed 点直接配成模平方。

两张壁同时写入时，置各自原参考 \(I_{j,+}^{ref}\) 及 \(D_s=I_{-,+}^{ref}(s)-I_{+,+}^{ref}(s)\)。包含两个自项和两个跨壁项的双源配对准确为
\[
 \sum_{j,l\in\{-,+\}}\eta_j\eta_l
 \iint_{\Gamma_j\times\Gamma_l}q_j(a)\bar q_l(b)
 K_{j,s}^{+,ref}(a)\overline{K_{l,t}^{+,ref}(b)}ds_a ds_b
 =D_s\overline{D_t},\quad (\eta_-,\eta_+)=(1,-1).
 \tag{3.3}
\]
若两坐标都在外材料的 product 内且选择外源 ii 参考，则完整外源式给 \(I_{+,+}^{ii}=p\)，所以此参考下 \(D_s=0\)。这是外源物理内零支的源身份，不是环域 U=0。若另一坐标在外域，\(I_+^{ref}\) 和完整 D 必须留下。将源参考改成环域切口参考会再出现 §4 的 M 项，故不能同时把 D 和转换项都置零。

第一处未付推断是把双重积分 (3.2) 变成
\(\int q(a)K_s(a)\overline{K_t(a)}ds_a\)。Fubini 给的是两个独立源变量，不是源对角上的积分。仅为检验这条代数推断：在三点集合、固定权重 (1,1,1) 上，函数 (1,0,0) 与 (1/3,1/3,1/3) 的积分均为 1，平方模积分分别为 1 与 1/3。这个例子**不是原物理实例**，不满足原源、两壁或散射条件，不搜索或声称原题反例；只检验上述错误的积分合并。它也不证明完整原物理条件不能另行约束源对角。

于是实际执行第二种双点测试：不再乘两个零式，而是在同一真实源变量 a 上把两个完整核相乘，直接算它的非齐次 Green 式。

## 4. 第二次双点攻击：源变量切口、乘积跳跃及所有参考项

先取 s,t，使各自两个特征点
\[
 Z_s=\{z_s,\bar w_s\},\qquad Z_t=\{z_t,\bar w_t\}
 \tag{4.1}
\]
彼此不同且不在物理壁。只为书写简洁；§6 分别支付反射对角和有原场权重的壁极限。先围每个不同特征点取互不相交小圆盘，别的核的切口不进入该盘；因此该盘中另一核是同一个正则芽。把落在 A 的特征点用有限简单切口接到外壁，并按需要再用一条内外壁连线切开环域。可以在先切开的拓扑盘中逐点连到其边界；交叉处细分成有限切口图。选取端点互异、横截物理壁的曲线。无特征奇性的新交叉点贡献趋零的小圆项。这里实际选择一般位置的 s,t；只处理随后明确写出的反射对角碰撞，不把未计算的其他部分碰撞称作已覆盖。

在每片区域选择完整源 log。记录每条有向割线 e 的实际跳跃整数
\[
 [\ell_s]_e=2\pi i\varepsilon_{s,e},\quad
 [\ell_t]_e=2\pi i\varepsilon_{t,e}.
 \tag{4.2}
\]
法向 \(n_e\) 从 minus 片指向 plus 片；这些整数由选定 log 延拓决定。某条边不承载一个核的切口时，该核的整数为零。对应
\[
 K=K_s^+,quad H=K^-_{\sigma t}=\overline{K_t^+},\quad
 W_{st}=KH,
\]
\[
 [K]_e=-\frac{i\varepsilon_{s,e}}2J_s,qquad
 [H]_e=+\frac{i\varepsilon_{t,e}}2\overline{J_t}.
 \tag{4.3}
\]
反射交换两类特征端点并使 log 跳跃反号，原物理源弧作为 a 的集合并没有随之消失。对另一出入射选择，同一 J/log 跳跃仍成立，E 差留在核的平均值中。

用 \(\{K\}=(K^++K^-)/2\) 表示切口两侧平均（这里上标为侧，不是出入射标签），精确乘积法则是
\[
 [W]_e=\{K\}[H]_e+\{H\}[K]_e
 =\frac i2\varepsilon_{t,e}\{K\}\overline{J_t}
  -\frac i2\varepsilon_{s,e}J_s\{H\}.
 \tag{4.4}
\]
法向导数为 (4.4) 的完整法向微分，包括核平均值和两个 J 的导数。把平均值误当常数会恰好漏掉 §6 的发散切口项。

### 4.1 两张完整壁的参考转换

令 \(\ell_{j,s}^{cut}-\ell_{j,s}^{ref}=2\pi i m_{j,s}(a)\)。各 m 是原参考与本次切口确定的整数函数，在实际源端点之间的弧上常值。它包含原实际层及 END 转换，不能当作自由整个壁整数。以共轭匹配的 t 参考有
\[
 K_{j,s}^{cut}=K_{j,s}^{ref}-\frac i2m_{j,s}J_s,
 \quad H_{j,t}^{cut}=\overline{K_{j,t}^{ref}}+\frac i2m_{j,t}\overline{J_t}.
\]
因此完整转换不是一个 J 周期，而是
\[
 W_{j,st}^{cut}=W_{j,st}^{ref}+C_{j,st},
\]
\[
 C_{j,st}=-\frac i2m_{j,s}J_s\overline{K_{j,t}^{ref}}
 +\frac i2m_{j,t}K_{j,s}^{ref}\overline{J_t}
 +\frac14m_{j,s}m_{j,t}J_s\overline{J_t}.
 \tag{4.5}
\]
两线性交叉项和最后的二次整数项均须完整积分在各自真实壁。共同完整 B 不能确定这些源弧加权项。改参考时三项一起改变，不能删去最后一项后再声称 reference invariant。

## 5. 完整双点 Green 计算

### 5.1 两核 Wronskian：同频率没有产生 L2 Gram

在删去小端点圆的切口环域 \(A_\epsilon\)，两核同频齐次，故
\[
 0=\int_{A_\epsilon}(K LH-H LK)
 =\mathcal W_{\partial A}(K,H)-\mathcal J^{Wr}_\epsilon(K,H)
   +\mathcal E^{Wr}_\epsilon(K,H),
 \tag{5.1}
\]
其中第一项按环域外法向在两张完整壁积分 \(K\partial_nH-H\partial_nK\)，割线项为该 Wronskian 的 plus-minus 跳跃，端点项为删除小圆的外法向积分。精确的割线跳跃是
\[
 [K\partial_nH-H\partial_nK]
 =\{K\}\partial_n[H]+[K]\partial_n\{H\}
  -\{H\}\partial_n[K]-[H]\partial_n\{K\}.
 \tag{5.2}
\]
所有系数由 (4.3) 给定。对分离的内部单特征端点，K 奇异给端点值 \(-H(e)/2\)，H 奇异给 \(+K(e)/2\)。因为 K 的局部径向奇性是 \(-\log r/(4\pi)\)，删除圆法向导数为 \(+1/(4\pi r)\)，全圆长度给 1/2。这些项是对每个落在 A 的实际特征点求和；外部点没有端点贡献。

本式虽为真正双点关系，却只含核的 Cauchy 迹，尚不含原 q，且同频左边恰为零，不能写成 \(\int K\bar K\)。反射对角时 Wronskian 是纯虚反对称量，不是正范数。若两端点重合，必须回到圆周积分，不能在 \(H(e)\) 中代入无穷；§6 给局部形式。本小节没有 U 权重，不把后文由 U=0 支付的壁端点消失套用于这个纯核 Wronskian；(5.1) 的此处使用范围始终是特征点离开两壁的实际 s,t。

### 5.2 插入两个原真实相位：非齐次项实际出现

令 \(r=1,2\)，在每个切口片内直接乘积微分：
\[
 LW_{st}=2\nabla K\cdot\nabla H-k^2KH=:T_{st}.
 \tag{5.3}
\]
这里源变量的两维实梯度及双线性点积由实际 a 给定。每个核都齐次，不使其乘积齐次。对 \(u_r\) 和 W 应用 Green，并记
\[
 \Lambda_r(W)=\int_{\Gamma_-}f_{r,-}W-
                         \int_{\Gamma_+}f_{r,+}W,
\]
\[
 \mathcal J_{r,\epsilon}(W)=\sum_e\int_{e\cap A_\epsilon}
 \{u_r\partial_{n_e}[W]-[W]\partial_{n_e}u_r\}\,ds,
\]
\[
 \mathcal E_{r,\epsilon}(W)=\sum_{\text{端点圆}}
 \int(u_r\partial_{n_{hole}}W-W\partial_{n_{hole}}u_r)ds,
\]
得到本次实际双壁、双相主式
\[
 \boxed{\quad
 \Lambda_r(W^{cut}_{st})
 =\lim_{\epsilon\downarrow0}
 \left[\int_{A_\epsilon}u_rT_{st}
       +\mathcal J_{r,\epsilon}(W_{st})
       -\mathcal E_{r,\epsilon}(W_{st})\right].\quad}
 \tag{5.4}
\]
证明符号：真实壁项是 \(+\int_-f_rW-\int_+f_rW\)；一条割线两侧为 \(-\mathcal J_r\)，删除圆为 \(+\mathcal E_r\)。其和等于 \(\int u_r LW\)，移项即 (5.4)。这是分片恒等式，不先假设 W 属于 H2。

分离的特征端点极限明确为
\[
 \mathcal E_r(W_{st})=\frac12\sum_{e\in Z_s\cap A}u_r(e)H(e)
 +\frac12\sum_{e\in Z_t\cap A}u_r(e)K(e).
 \tag{5.5}
\]
邻域内 T 的最坏奇性是 \(O(1/r)+O(|\log r|)\)，可积；核平均及法向跳跃同样给有限割线极限。物理壁上的源端点有 \(u_r=O(r)\)，其半圆项趋零，完整壁的 log 或 log平方仍可积。切口外端点只要不是特征点，全部小圆项趋零。原非解析内壁的平滑性已足以给这些界，不增添全内壁解析性假设。

参考版本的准确式为
\[
 \boxed{\quad\Lambda_r(W_{st}^{ref})=
 \lim_{\epsilon\downarrow0}[\int u_rT_{st}+\mathcal J_{r,\epsilon}-\mathcal E_{r,\epsilon}]
 -\sum_{j=-,+}\eta_j\int_{\Gamma_j}f_{r,j}C_{j,st}.\quad}
 \tag{5.6}
\]
这保留两张完整壁、两相、每个实际源弧、实际整数以及端点。没有用源在 S 上为零去删除积分中的物理 \(u_r(a)\)。

## 6. 真正反射对角：Hermitian 成立，但三个发散项共同抵消

只有按 §2 的原 sigma 及共轭匹配参考，令 t=s，才有
\[
 H=\bar K,\quad W_{ss}=|K|^2,\quad
 T_{ss}=2|\nabla K|^2-k^2|K|^2.
 \tag{6.1}
\]
这里模平方在真实物理源变量 a 上成立，不在原混合点把 U# 当作同点共轭。两相源泛函给
\(\Lambda_2(W_{ss})=\overline{\Lambda_1(W_{ss})}\)，不是两个正数或各自为零。对一般 s,t，对应关系是 \(\Lambda_2(W_{ts})=\overline{\Lambda_1(W_{st})}\)。

### 6.1 分离的内部特征端点：逐项算到对数系数

固定混合点 s 的一个内部特征端点 e，且 \(z_s\ne\bar w_s\)。选局部割线为正实径向线，把角度起点吸收进常数。记 \(c=1/(4\pi)\)、\(\theta\in(0,2\pi)\)、\(\eta=1\) 或 \(-1\) 对应两个特征因子，则
\[
 K=-c(\log r+i\eta\theta)+h_e+O(r|\log r|),
 \tag{6.2}
\]
导数余项为 \(O(1+|\log r|)\)。h 包括完整 E 的常数、另一非零特征因子的 log、实际层；不将它设为零。写 \(u=u_r(e)+O(r)\)。

\(\nabla K\) 的两个实分量给 \(|\nabla K|^2=2c^2/r^2+O((1+|\log r|)/r)\)。因此局部体项
\[
 \mathcal V_{e,\epsilon}:=\int_{\epsilon<r<r_0}u_rT_{ss}
 =-8\pi c^2u_r(e)\log\epsilon+O(1).
 \tag{6.3}
\]
删除圆法向为负径向，
\[
 \partial_{n_{hole}}|K|^2
 =-2c^2\log r/r+2c\operatorname{Re}h_e/r+O(\log^2r),
\]
所以
\[
 \mathcal E_{e,\epsilon}
 =-4\pi c^2u_r(e)\log\epsilon
    +4\pi c,u_r(e)\operatorname{Re}h_e+o(1).
 \tag{6.4}
\]
\(-W\partial_nu_r\) 的圆周贡献为 \(O(\epsilon\log^2\epsilon)\)，不能产生抵消所需的另一个对数。

剩下的对数来自割线，不能省略。取 minus 为 \(\theta=0+\) 一侧、plus 为 \(\theta=2\pi-\) 一侧，\(n_e=-e_y\)。由 (6.2) 得
\[
 [|K|^2]=4\pi^2c^2-4\pi c\eta\operatorname{Im}h_e+o(1),
 \qquad
 \partial_{n_e}[|K|^2]=-4\pi c^2/r+O(1+\log^2r).
\]
尽管首个跳跃值有界，它的横向导数并不有界。故
\[
 \mathcal J_{e,\epsilon}
 =+4\pi c^2u_r(e)\log\epsilon+O(1).
 \tag{6.5}
\]
最终准确系数是
\[
 \mathcal V_{e,\epsilon}+\mathcal J_{e,\epsilon}
       -\mathcal E_{e,\epsilon}:
 \quad (-8+4+4)\pi c^2u_r(e)\log\epsilon=0.
 \tag{6.6}
\]
因此 (5.4) 在反射对角要读成三项共同截断的有限极限；不能分别指定其发散项为零，也不能保留一个正的 \(|\nabla K|^2\) 积分而删掉另外两项。若两个特征点都在 A，对每个点分别相加。若一个特征点在物理壁，\(u_r=O(r)\)，这些加权局部积分变成可积，端点半圆趋零；若在外部则无本地项。

对 (5.1) 的 Wronskian，对角端点反而有限：直接用 (6.2) 算得
\[
 \mathcal E^{Wr}_e(K,\bar K)
 =\lim_{r\downarrow0}\int c(K-\bar K)d\theta
 =i\operatorname{Im}h_e-i\eta/4.
 \tag{6.7}
\]
它依赖保留的 h 和实际角支，没有范数含义。未把 (5.5) 的两个奇异取值相加冒充 (6.7)。

若 s 本身在物理固定卵形，两个特征因子同点，局部核是 \(-2c\log r+h+O(r^2\log r)\)，不使用 (6.2) 的单特征系数。其体项与端点项共同为 \(-16\pi c^2u_r(e)\log\epsilon+O(1)\)，总 source-log 没有单特征割线；在原真实卵形上 \(u_r(e)=0\)。这个单独极限也不能提供严格正矛盾。

### 6.2 原固定平面实际排除了一项错误正性

即使 W=|K|平方非负，(5.4) 的壁权重仍是原复杂 q，体权重仍是 U 或 bar U，不是正测度。原 p 还给更强的检查：任何开壁弧上，都不存在常相 \(e^{i\phi}\) 使 q 的值全部在 \(e^{i\phi}\mathbb R\)。否则 \(\bar q=e^{-2i\phi}q\)；两场 \(\bar U\) 与 \(e^{-2i\phi}U\) 在该弧 Dirichlet/Neumann 都相同，零延拓和局部 Helmholtz 唯一继续，再沿实际连通外域，给全域相同。在 \(x=sd+td_\perp, |t|\to\infty\) 上，原出射余项趋零，得到
\[
 e^{-iks}=e^{-2i\phi}e^{iks}\quad\hbox{对所有实 }s,
\]
矛盾。这是在原实际 q 上的反检查，不是自由密度例子。它禁止把 (5.4) 的复杂壁密度旋成一个全开弧非负权重，但并没有证明实际源配对不可能偶然为零。

## 7. 已执行合流：乘积核进入 A 的预算仍完整抵消

原外散射通量给 \(\operatorname{Im}F(d)=\|F\|_{L^2(S^1)}^2/(8\pi)>0\)，且
\(\int_{\Gamma_+}p\bar q_+=-\overline{F(d)}\)。这用原系数一 p 及原共同 F，非辅助入射。A 的完整分离预算对分片 V 为
\[
 \overline{F(d)}=\int_A(LV)\bar U
 +\int_{\Gamma_+}(V-p)\bar q_+
 -\int_{\Gamma_-}V\bar q_-
 +\mathcal J_2(V)-\mathcal E_2(V).
 \tag{7.1}
\]
为避免把旧单 Phi 代入重复计作新攻击，本次实际代入 V=W_st，逐项得到
\[
 \int(LV)\bar U=\mathcal V_{2,st},\quad
 \text{两壁误差}=-\Lambda_2(W_{st})+\overline{F(d)},
\]
\[
 \text{割线}=\mathcal J_{2,st}\ \text{由 (4.4) 全微分给出},
 \qquad \text{端点}=\mathcal E_{2,st}\ \text{由 (5.5) 或 (6.4) 给出}.
\]
于是新增乘积的所有项准确组合为
\[
 \mathcal V_{2,st}-\Lambda_2(W_{st})
           +\mathcal J_{2,st}-\mathcal E_{2,st}=0,
 \tag{7.2}
\]
原因正是已经逐项证明的 (5.4)。若用 ref 版本，(4.5) 的三项壁修正同时进入 \(\Lambda\) 和预算的壁误差，逐项再抵消；不能只保留线性 M。反射对角的 (7.2) 使用共同截断，(6.6) 先消去每个内部端点的对数。故 (7.1) 仍为 \(\overline{F(d)}=\overline{F(d)}\)，没有强迫非零光学量为零。

与 A 已完成的单核测试不同，这次失败不只是同一零体项重写：新体项 \(2\nabla K\cdot\nabla H-k^2KH\)、整数二次项及共端点三重抵消都实际算出。它们说明 Hermitian 配对增加的项恰未给一个无缺陷的分离 lifting。这个诊断仍是 D，不能因算式更多自报 I。

## 8. MAIN 强迫 Gram 的具体接口：还缺的是哪一个实际源量

令 \(V_1=1_AU,V_2=1_A\bar U\)，以及完整两壁分布
\(\sigma_b=f_{b,-}ds_- -f_{b,+}ds_+\)。从两壁零迹直接有 \(LV_b=\sigma_b\)。取完整出射基本解卷积 \(R_k=(-\Delta-k^2)^{-1}\)，只是对固定原源的数学测试；设
\[
 w_b=-R_k V_b,\qquad Lw_b=V_b.
\]
分布分部积分给（第一变量反线性的物理内积）
\[
 \int_{\Gamma_-}\overline{f_{a,-}}w_b-
 \int_{\Gamma_+}\overline{f_{a,+}}w_b
 =\int_A\overline{V_a}V_b=:G_{ab}.
 \tag{8.1}
\]
无切口的 w 不需 §6 的端点正则化。\(G>0\) 的严格性来自原两个平面相位的独立性，按 §6.2 同一横向无穷论证即可；未删掉任何其他环域共振分量。

本次双点乘积实际得到的是
\[
 \mathfrak C_{a;st}:=\int_{\Gamma_-}\overline{f_{a,-}}W_{st}^{ref}
       -\int_{\Gamma_+}\overline{f_{a,+}}W_{st}^{ref}
\]
\[
 =\lim_{\epsilon\downarrow0}
 [\int_{A_\epsilon}\overline{V_a}T_{st}
    +\mathcal J_{\bar a,\epsilon}-\mathcal E_{\bar a,\epsilon}]
 -\sum_j\eta_j\int_{\Gamma_j}\overline{f_{a,j}}C_{j,st}.
 \tag{8.2}
\]
这里 \(\bar a\) 表示以物理 \(\overline{V_a}\) 作 Green 配对，不是新增相位。对 a=1、2 均明确保留原两相。这是一个**同一源变量的加权二阶核矩**；(3.1) 只给两个一阶矩，(3.2) 给它们的双独立源乘积，不能移成 (8.2)。完整源信息目前没有把 (8.2) 的右边设为零。

因此不存在本次已付的推导把 (8.1) 变成 G=0。具体缺项不是笼统“要新定理”，而是原源的 \(\mathfrak C_{a;st}\) 及其完整 cut/endpoint/reference 补偿：若要由这些核组成 w_b，须给出实际表示、收敛与源迹控制，并计算其 T 的叠加确为 V_b；每项 (8.2) 的非零残余仍须逐项相加，不能只叠加 (3.2) 的零差。

这也解释为何对数学核参数求导不会自动补齐。固定实际 s,t 的原零式只在原 k 成立；对测试核频率求导会产生强迫与边界矩，恰是 MAIN 已算的 (8.1)，而非其为零。未对原物理入射、q 或 S 作可变频假设。

本稿不声称“所有原条件逻辑上绝不可能推出 (8.2) 的限制”；只记录本次两种具体配对均没有给出该限制。没有用抽象三点反检查替代对原源的判断。

## 9. 断点、下一可执行计算与结果等级

| 本次对象 | 最强完整式 | 实际断点 | 下一可执行计算 |
|---|---|---|---|
| 同 S 的双点/反射源矩 | (2.3)–(2.6)、(3.2)–(3.3) | 双独立源积分不能合成同源变量积分 | 对某个实际候选核组合逐项求 (8.2)，不用零式乘积代替 |
| 同源变量乘积 Green | (4.5)、(5.4)–(5.6) | 乘积有完整 T，且 q/U 权重非正 | 计算指定 s,t 的整个 \(\mathfrak C\)，连同两个壁整数函数；本稿已给可直接执行的公式 |
| 真正反射对角 | (6.3)–(6.7) | 体、cut、端点须共同截断，正梯度单项无有限正性结论 | 若构造对角积分权，先统一计算每个端点的三个系数及剩余有限项，不许删 h 或二次整数项 |
| A 分离预算合流 | (7.2) | 所有新增乘积项完整抵消，未得到分离 lifting | 只有提供一个不同、明确的物理变量函数，才计算其四项预算；单核和本乘积都已测试 |
| MAIN Gram 合流 | (8.1)–(8.2) | 尚未由实际 collar 控制同源二阶矩与强迫投影 | 给出到 w_b 的具体核表示后，核对 T叠加与全壁源残余，不能先宣称残余为零 |

唯一第一开放箭头仍是：**原固定单位平面、两张完整真实壁和同一实际 S 的 collar 历史，是否对 (8.2) 的完整实际源二阶矩提供不由已付 Green 式自动满足的限制，从而排除有限层实际非退化 collar。** 本次没有支付这个箭头，也没有减少原物理义务。

T：未得到 M、一般 N2、X2 或原题证明。S：未排除任何实际到达类。I：未获得实质减少物理义务的新关系。D：完成合法反射符号与源史、非局部双点 Green、乘积体强迫、交叉整数项、内部共端点三项抵消，以及与 A/MAIN 的实际合流失败式。X2 本稿 NOT_COVERED；原题 UNPROVED。原 R005 C 范围、有限基底 R 界、条件原 mu 正下界均原样保留；不由它们推出其他类别为零。

## 10. 依赖、复现与执行状态

READ_LEDGER_002 区分本次全文新读、同上下文且 hash 相同的全文复用、旧部分读取和冻结清单机器核验。本次 A、MAIN 的指定正文有各自精确冻结哈希；外层 SOURCE_SCREEN 仅为旧失败式索引，不作本稿定理。未读取本 cwd 外任何文件。

复现顺序：先核验冻结字节；用 (2.1) 的完整系数复算 E/J/log 的方程；沿 (2.5) 核对端点和实际层变换；对 (4.4) 与 (4.5) 直接展开；按两壁法向重算 (5.4) 的三个符号；在不同端点算 1/2；在反射对角逐个算 (6.3)–(6.5) 而后取极限；最后把全部项同时代入 (7.1) 与 (8.2)。随附精确代数检查仅检查乘积/跳跃及有理系数，不是原题数值证书或独立审查。

没有引入外部未读论文定理。局部积分与 Green 式均在本文给出完整计算，原 p 的相位论证也明确重证。没有重试此前被自动审批拒绝的 native memory_init/search，没有补写旧 memory，也没有绕道或声称普通数学文件等同 native memory。没有启动模型、子 agent、验证服务或操作 Goal/Git/服务/权限/共享配置。001 全部字节保持；新内容只写 results/R009_B 下另编号文件。没有全原题 blueprint，故不触发整题服务或全链非作者审查；本次返回只结束 B 的第二子回合。
