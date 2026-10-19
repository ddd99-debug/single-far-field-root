# R009 A002：实际零分量的 Cauchy 运输与原散射场反射的强迫

终端 verdict：**CHECKPOINT**。结果等级：**D / AUTHOR_RESEARCH**。没有排除任何实际到达类，没有 I/S/T 晋级。这是同一 R009 的第二次实质子回合，不结束整轮，不触发下一轮。

RH_MODE=RETHLAS_ONLY；problem_id=cb2d/CB2D-R001-20261016；原 main=01a142a8-a0ec-7a13-bc4a-d08725f2f8cf；activation=CB2D-R009-20261019T044601Z-54288054。T0=2026-10-19T04:46:01.745453+00:00，HARD_END=2026-10-19T10:46:01.745453+00:00。requested gpt-6-astra/ultra；实际后端权重身份 UNKNOWN。数学基线 a1d964c5e2ee721773036874f0d5c653997bcc5d；任务固定提交 73ead2a2bb2603e27903e5c0a59ccc0a4a8166c0。

## 0. 命题、范围与准确增量

本稿条件性假设原严格嵌套同数据对及原 S 上一个已实现有限层、Delta 非零 mixed collar。保持固定 k,d、系数一 p、两张完整原壁、全部实际 q/bar(q)、原 S/规范 R/原 disk 角测度 mu。内壁整体解析、全部端正规、坐标 proper、全局有限支数均未假定。隐藏流体没有被识别；X2 不在新增论断中。

本次实际证明并检查的作者层诊断命题如下。

1. 从原外壁物理零卵形沿同一 S 的有限合法路径，以完整源的 Cauchy 导数构造的 Riemann 积分，是整个 C² 上的 Helmholtz 解。其两壁迹及实际返回可完整计算；它仍是已有齐次迹 annihilator 所消去的测试，不隔离内壁弧。
2. 不预设分离函数存在：实际构造一个真实环域上的 H² 函数 V，内壁迹为 0、外壁迹为原 p。它由原散射场经原外壁 Schwarz 反射、再截断得到。其全部体强迫可显式写出；其中曲率强迫在曲率非零处首项为 4k² c r p，而完整强迫对原环域 U 的投影为非零的 conjugate(F(d))。
3. 用准确非局部 Cauchy 公式修正上述反射，可以得到沿同一 S 运输的局部齐次芽。该芽在 mixed 零图上的迹是 p，并不成为物理内壁的零迹；所需的物理对角点不在已支付的 mixed 图邻域。其全环域延拓及内壁迹没有被构造。

这三个断点均已实算，不把“存在一个更好的函数”当作结果。001 中把完整 Phi 代入分离预算后的恒等式不再计算。MAIN 的一般迹距离、强迫投影及 B 的绕数相容性只作已读比较基线。

### 0.1 阅读与依赖边界

本次全文新读冻结的 R009 MAIN_001/PERSONAL_DERIVATION_001_v2.md 与 B_001/PERSONAL_DERIVATION_001.md；哈希分别为 9a69db98583dc87bf2c677fd6115ad1868b2f4785f07ec88f905224a5055ed3b、f0f946691c356baeae926cb3a559457c2e04a8aeeffb60f5257df5e0c7564fe8，均匹配本次 FROZEN_MANIFEST。没有以 RESULT 代替证明。

为支付完整外壁解析与实际 S 的入口，又全文读 R002 M_GLOBAL_LOG_LIFT_004.md 和 I/INTERFACE_CHECK.md。只采用本稿明确指出并重新展开的部分；没有把它们引用的外部曲线文献重新认证。既有原 S 是任务给定对象。R007 B002 的实际局部源继续及准确 R1、R008 MAIN001_v2 的原 mu 下界及准确 R1/R2 范围、MAIN003 环域正文、MAIN005 已读范围按本上下文 001 账本和相同哈希复用，不冒充再次全文阅读。

R005 C 仍仅保留原同源/S/mu 的条件正 Mixed 质量范围；不重审十九前件。finite-base R 界不用于 proper 或全局分支数；whole OPEN P_hist=0 不作正测集替换。C 的增长路线本稿未采用，故未读其圆盘反检验正文。完整读取与部分/索引读取分别列于 READ_LEDGER_002.json。

## 1. 原源与实际路径：所有导数在同一已选分支上

设 A=D_+\overline(D_-)，U=p+s 为原内障碍场。L=Delta+k²，LU=0 于真实 A，U 在两张完整物理壁均为零。原材料法向 nu_- 指向 A，nu_+ 指向外域；环域法向在内壁是 -nu_-。q_j=partial_nu_j U；外壁 q_+ 的识别由共同外域场及真实外壁邻域解析性支付。

用独立变量 z=x+iy,w=x-iy，置

\[
 \kappa=k^2/4,\quad \lambda=\tfrac{ik}{2}(d_1-id_2),\quad
 \eta=\tfrac{ik}{2}(d_1+id_2),\quad\lambda\eta=-\kappa,
 \quad P_1=e^{\lambda z+\eta w},\quad P_2=P_1^{-1}.
\tag{1.1}
\]

两相为 U_1=U、U_2=U#，只在物理对角线上 U_2=bar(U_1)。令 f_{1,j}=q_j,f_{2,j}=bar(q_j)，lambda_1=lambda,lambda_2=-lambda，eta_1=eta,eta_2=-eta。

保留完整原核

\[
 J(t)=\sum_{m\ge0}\frac{(-\kappa t)^m}{(m!)^2},\quad
 \Phi_\epsilon(t,\ell)=E_\epsilon(t)-\frac{J(t)}{4\pi}\ell,
 \quad E_2=E_1-\frac i2J.
\tag{1.2}
\]

E_1 是原 Hankel 整余项，E_2 是物理共轭相的完整余项。没有截断 E、Ec 或 J 的级数。对原内壁完整源，在实际 log-cover 邻域

\[
 U_\epsilon(z,w)=P_\epsilon(z,w)
 -\int_{\Gamma_-}\Phi_\epsilon(t_a,\ell_a)f_{\epsilon,-}(a)ds_a,
 \quad t_a=(z-a)(w-\bar a).
\tag{1.3}
\]

ell_a 是与原 R 和实际源比值 log 匹配的完整源对数。变图时 R-L_j 的整数与源比值 log 同时运输，不能独立重选；所有远弧始终在积分内。

记实际 Cauchy 导数 a_epsilon(s)=U_{epsilon,z}(z(s),w(s))。其完整公式为

\[
 a_\epsilon=\lambda_\epsilon P_\epsilon
 -\int_{\Gamma_-}\left[
 (w-\bar a)E_\epsilon'(t_a)
 -\frac{(w-\bar a)J'(t_a)\ell_a+J(t_a)/(z-a)}{4\pi}
 \right]f_{\epsilon,-}(a)ds_a.
\tag{1.4}
\]

这不是自由 Cauchy 初值。它把原单位 p、第二相 p^{-1}、完整正则项及对数导数全部带入后面的积分。

### 1.1 完整物理外壁与合法 alpha

原 Gamma_+ 是内场真流体内的光滑零曲线。I/INTERFACE_CHECK 的证明可直接用于此处：选非零实相 h，最低齐次项是二维齐次调和多项式；其圆周角零点简单。以带符号半径参数化原光滑曲线，解析隐函数定理在两个半轴给同一解析分支，包括 grad U=0 的点。因此完整 Gamma_+ 实解析；没有对 Gamma_- 作此断言。

其物理复化芽是 w=sigma_+(z)，sigma_+' 不为零，在一条足够薄的完整物理管状邻域上可以胶合。相邻局部 Schwarz 函数在真实重合弧相等，身份定理使它们一致；紧致性允许取统一小宽度。sigma_+ 的反全纯反射 r_+(z)=overline(sigma_+(z)) 满足 r_+²=id，固定整壁并交换其内外两侧。此处只得到外壁附近的反射，不声称整个 A 上反射存在。

选外壁正规点 s0 和实际 collar 内部点 s1。z,w 在连通 S 上非常数，因为它们在外壁卵形上非常数；dz,dw 的零点离散。可先在 S 内选路径，再在其有限坐标盘内绕开这些离散点，得到紧的分段光滑 alpha:s0→s1。若 collar 到达点位于 dz/dw 的零点，仅在已支付非退化开弧中缩小选取非临界点；非恒定坐标的离散零点不覆盖这条开弧。没有预设全部端正规。

沿 alpha 用有限图 w=phi(z)、phi'≠0。每图中的源分支由 R 确定；重合处继续原芽。全程不穿源面；到 collar 的单侧极限用既有实际源继续，不用投影 proper。完整外壁圈 gamma 在 S 中实际闭合；c=alpha^{-1}*gamma*alpha 是合法返回，单坐标绕数为 (1,-1)。这些路径事实与已全文读的 B001 §2 相同，不另记新发现。

### 1.2 真正的 moving endpoint 不删除

沿实际内壁子弧 b(t)、tau=b'(t)，完整历史仍是

\[
 \mathbf F_t=\boldsymbol{\mathcal X}_0-\frac i2\mathbf A_t
                  +\frac{i\nu}{2}\mathbf B,
 \quad\mathbf A_t=\int_t^T J((z-b(r))(w-\bar b(r)))
               \binom{q_-(r)}{\bar q_-(r)}dr.
\tag{1.5}
\]

实际 nu、T、切口均保留。Xcal_0 含 (1.3) 全部项。两行 F_t(b(t),phi(b(t)))=0。由固定 END 历史的端点微分，实际 ambient 导数为

\[
 a_\epsilon=F_{\epsilon,z}+\frac{i f_{\epsilon,-}(t)}{2\tau(t)},
 \qquad U_{\epsilon,w}=F_{\epsilon,w},
 \qquad a_\epsilon\tau+F_{\epsilon,w}\frac d{dt}\phi(b(t))=0.
\tag{1.6}
\]

所以运输一形式 a_epsilon dz 到实际 collar 时含 i f_epsilon dt/2；它不能由“拉回零图”而删除。这是复用 R007 B002 已支付公式，不再证解析性。

## 2. 第一实算：Cauchy 数据的非局部运输与整个物理测试

### 2.1 准确 Cauchy 公式及证明

在一个上述图中，r(w)=phi^{-1}(w)，g(z) 是指定的沿图值，a(z) 是指定的 ambient z 导数。对足够小的单连通图定义

\[
\begin{split}
 {\cal C}_\phi[g,a](z,w)=g(r(w))
 +\int_{r(w)}^z\big[&a(\zeta)J(T_\zeta)\\
 &-g(\zeta)\phi'(\zeta)(z-\zeta)J'(T_\zeta)\big]d\zeta,
\qquad T_\zeta=(z-\zeta)(w-\phi(\zeta)).
\end{split}
\tag{2.1}
\]

积分路径在该小图内，按解析原函数取值；这不假定跨全部 S 的路径无关。直接计算给

\[
 (\partial_z\partial_w+\kappa){\cal C}_\phi[g,a]=0,
 \quad {\cal C}|_{w=\phi(z)}=g(z),\quad
 {\cal C}_z|_{w=\phi(z)}=a(z).
\tag{2.2}
\]

证明细节：J 满足 T J''+J'+kappa J=0，J(0)=1。a 项在 z 微分后上端为 a(z)，随后 w 微分的下端含 w-phi(r)=0，故混合导数是 -kappa 乘该积分。设 g 积分项为 K=-int g phi'(z-zeta)J'，则

\[
 K_z=\kappa\int_r^z g(\zeta)\phi'(\zeta)J(T_\zeta)d\zeta,
 \quad K_{zw}=-\kappa g(r)-\kappa K.
\]

这恰补 g(r) 的 kappa 项。边界值与 z 导数由零长度积分直接得到。唯一性也不需外引 Cauchy 定理：令 v=w-phi(z)，齐次差写为 sum h_n(z)v^n；零 Cauchy 数据给 h0=h1=0，而

\[
 (n+1)h_{n+1}'-\phi'(n+2)(n+1)h_{n+2}+\kappa h_n=0
\tag{2.3}
\]

逐项给所有 h_n=0。这里所有候选本来就是局部全纯函数，未用形式级数冒充收敛。

对原 U_epsilon，g=0、a 为 (1.4)，故

\[
 U_\epsilon(z,w)=\int_{\phi^{-1}(w)}^z
          a_\epsilon(\zeta)J((z-\zeta)(w-\phi(\zeta)))d\zeta.
\tag{2.4}
\]

这是从实际外壁 Cauchy 数据继续得到的具体公式。外壁物理正向弧长上 nu=-i tau，因而

\[
 a_\epsilon\,dz=\frac i2 f_{\epsilon,+}\,ds.
\tag{2.5}
\]

式 (2.4) 中的 a 不是另给密度，它由 (2.5) 的原完整 q_+ 起步，沿同一 alpha 运输为 (1.4)，到 collar 保留 (1.6)。在相邻图，(2.2) 的 Cauchy 唯一性识别同一原芽。这里只使用有限路径覆盖，无 S 一侧为紧曲面的假设。

### 2.2 把 actual alpha 直接用于真正的 Helmholtz 对象

固定 alpha 的两个端点，定义

\[
 H_{\alpha,\epsilon}(Z,W)=\int_\alpha
      J((Z-z(s))(W-w(s)))\,a_\epsilon(s)\,dz(s).
\tag{2.6}
\]

这是一个**实际构造**，不是假设已有测试。紧路径上的 a 连续且由 (1.4) 确定，J 的整级数在每个 (Z,W) 紧集上一致收敛，故 H_alpha 整且

\[
 (\partial_Z\partial_W+\kappa)H_{\alpha,\epsilon}=0.
\tag{2.7}
\]

在物理对角线上它是真正的整个 Helmholtz 解，没有体强迫、路径端点 delta 或暗中删去的 E 项。后两项之所以不出现，是 alpha 和端点在 (2.6) 中固定；若改用 (2.4) 的移动端点，必须保留那里的全部端点微分。

完整代入为

\[
 H_{\alpha,\epsilon}
 =\int_\alpha J_X\lambda_\epsilon P_\epsilon dz
 -\int_{\Gamma_-}f_{\epsilon,-}(a)
          \int_\alpha J_X\partial_z\Phi_\epsilon(t_a,\ell_a)dz\,ds_a.
\tag{2.8}
\]

固定紧路径与源壁分离，Fubini 合法；(1.4) 给内层全部导数。两相分别计算，H_{alpha,2} 不因名称便等于物理 H_{alpha,1} 的共轭，除非另外支付路径的反射关系。

物理两壁的真实迹就是

\[
 h_{j,\epsilon}(x)=\int_\alpha
 J((x-z(s))(\bar x-w(s)))a_\epsilon(s)dz(s),\quad x\in\Gamma_j.
\tag{2.9}
\]

它没有内壁局部零/外壁指定值的性质。对于另一原相 b=1,2，原环域 Green 公式或直接把 J 的整个测试代入给

\[
 \int_{\Gamma_-}f_{b,-}h_{-,\epsilon}ds
 -\int_{\Gamma_+}f_{b,+}h_{+,\epsilon}ds=0.
\tag{2.10}
\]

这正是 MAIN001_v2 §1 的齐次 annihilator，不是新壁间条件。MAIN 的定量迹距离适用于整个测试空间，当然适用于 (2.6) 这个由实际 S 特选的更小族。知道 alpha 来自原 S，尚未改变其迹所属空间。

### 2.3 实际闭圈的完整值，而非只算绕数

对 B 已构造的 c=alpha^{-1}*gamma*alpha，a dz 是同一 S 上单值的实际一形式；alpha 与逆段在 (2.6) 中恰抵消。由 (2.5)

\[
 H_{c,\epsilon}(Z,W)=\frac i2\int_{\Gamma_+}
 J((Z-a)(W-\bar a))f_{\epsilon,+}(a)ds
 =\frac i2 B_{+,\epsilon}(Z,W).
\tag{2.11}
\]

第二张**完整真实壁**在这里实质进入。这个值一般不能设零。原整个 J 测试的两壁关系仅给 B_+=B_-。故改用 c 作“无留数的可填充闭圈”会删去 (2.11) 的完整源项。c 的 z 绕数为 1，本来就不能是 S 中某紧侧的唯一边界。

**第一攻击的准确停止点：**(2.8)–(2.11) 已实际计算，但仍只给齐次源平衡及原完整 B。不能继续给它新名字或声称产生额外一行。下一节改变机制，构造非齐次的真实环域分离函数。

## 3. 第二实算：原外壁反射给出真的分离函数，但也给出非零强迫

### 3.1 构造、完整源、定义域和双壁迹

取 §1.1 的外壁物理反射 r_+。取小 delta>0，使内管

\[
 N_\delta^- =\{x=\gamma_+(s)+r\nu_+(s):-\delta<r\le0\}
\]

与内壁正距离，且 r_+(N_delta^-) 在共同真实外域。为避免与环域 A 或源变量混淆，本节 r 无下标时只指有符号法向距离，r_+ 指反射映射。

定义原两相散射部分 s_epsilon=U_epsilon-P_epsilon。在该物理管内令

\[
 V_{0,\epsilon}(x)=-s_\epsilon(r_+(x)).
\tag{3.1}
\]

这是同一原散射场的数学反射，没有求解新入射或匹配新材料。反射点在两障碍共同外部，所以两个**完整真实源**均合法给出

\[
\begin{split}
 V_{0,\epsilon}(x)
 &=\int_{\Gamma_+}\Phi_\epsilon(|r_+(x)-a|^2,
                         \log|r_+(x)-a|^2)f_{\epsilon,+}(a)ds\\
 &=\int_{\Gamma_-}\Phi_\epsilon(|r_+(x)-a|^2,
                         \log|r_+(x)-a|^2)f_{\epsilon,-}(a)ds.
\end{split}
\tag{3.2}
\]

在物理点 ell 是真实正距离对数，E/Ec/J 全部保留；没有跨切口或遗失半场端点。靠外壁的迹按原层势连续性取极限。这里从未把外源材料内的零支当作环域 U：所有源评价点都在真实外域。

因 U_epsilon=0 于外壁、s_epsilon=-P_epsilon，且反射固定壁并反转法向，

\[
 V_{0,\epsilon}|_{\Gamma_+}=P_\epsilon,
 \qquad \partial_{\nu_+}V_{0,\epsilon}
          =f_{\epsilon,+}-\partial_{\nu_+}P_\epsilon.
\tag{3.3}
\]

取实 C∞ 截断 chi=1 于较薄外壁邻域、在 N_delta^- 的内缘附近为 0。向 A 其余部分零延拓

\[
 V_\epsilon=\chi V_{0,\epsilon}\in H^2(A),\qquad
 V_\epsilon|_{\Gamma_-}=0,\quad V_\epsilon|_{\Gamma_+}=P_\epsilon.
\tag{3.4}
\]

这已给出用户所要求的具体物理环域对象和精确迹；没有把 V 的存在留作假设。V_2=bar(V_1) 在真实物理 A 上成立，因为这里的反射映射和 chi 都真实。

### 3.2 从链式法则计算全部体强迫

sigma=sigma_+ 是外壁 Schwarz 函数，r_+(z)=overline(sigma(z)) 为反共形映射。对任一物理 Helmholtz 解 s，实 Laplacian 的链式法则给

\[
 \Delta(s\circ r_+)=|\sigma'(z)|^2(\Delta s)\circ r_+.
\]

因此在内管

\[
 LV_{0,\epsilon}=k^2(1-j)V_{0,\epsilon},\quad
 j=|\sigma'(z)|^2,
\]

\[
 \boxed{\quad
 f_\epsilon:=LV_\epsilon
 =\chi k^2(1-j)V_{0,\epsilon}
       +2\nabla\chi\cdot\nabla V_{0,\epsilon}
       +(\Delta\chi)V_{0,\epsilon}.
 \quad}
\tag{3.5}
\]

没有边界分布源：chi 在管内缘附近恒零，V 平滑接零；H² 足以支付后面的 Green 公式。外壁是域边界，不作跨壁零延拓。

原单位平面在强迫中不能略去，因为 V0=P_epsilon(r_+)-U_epsilon(r_+)。即使 U 在原零卵形及其同 S 继续上为零，它的反射平面部分仍在 (3.5) 中。

### 3.3 实际曲率首项：不是“可能有强迫”的空泛警告

规定正向弧长 tau'=-c nu、nu'=c tau。壁上 sigma'=bar(tau)/tau；沿弧长

\[
 \partial_s\log\sigma'=-2ic,\quad
 \partial_\nu\log|\sigma'|^2=-4c.
\]

后一式用 nu=-i tau 及 log sigma' 的局部全纯性。故在法向距离 r 上

\[
 j(s,r)=1-4c(s)r+O(r^2),\quad
 V_{0,\epsilon}(s,r)=P_\epsilon(\gamma_+(s))+O(r),
\]

\[
 \boxed{\quad LV_{0,\epsilon}(s,r)
       =4k^2c(s)rP_\epsilon(\gamma_+(s))+O(r^2).\quad}
\tag{3.6}
\]

这实质使用原 p 不为零及其系数一。闭合正则 Jordan 曲线的曲率不可能恒零，否则切向常量使曲线成为直线段；故至少一个开弧 c≠0。由于 chi 在外壁附近为 1，V 的体强迫在该弧旁也不恒零。无需假定内壁解析或 q_+ 在每点非零。

这只反驳“原物理反射天然为齐次 Helmholtz 分离函数”这一候选步骤，**不反驳原 N2**。它不是任意密度或辅助物理实例的反例。

### 3.4 完整强迫投影：原共振核没有被删掉

以第一相 U 为实际环域解，L U=0 且两壁零迹。利用 (3.4)，

\[
\begin{split}
 \int_A f_1\bar U
 &=\int_{\partial A}(\bar U\partial_nV_1-V_1\partial_n\bar U)\,ds\\
 &=-\int_{\Gamma_+}p\bar q_+\,ds
 =\overline{F(d)}\ne0.
\end{split}
\tag{3.7}
\]

原 F(theta)=-int_Gamma exp(-ik theta·a)q(a)ds；最后不等号由原光学恒等式 Im F(d)=(8pi)^{-1}||F||²>0 支付，完整归一化和证明在同上下文已读 R001 ROOT_FULL_SOURCE_RADIATION_001.md。此处不再次把它登记为新公式。

对任意完整 Dirichlet 共振核 e∈E_k(A)，也有

\[
 \int_A f_1\bar e=-\int_{\Gamma_+}p\partial_{\nu_+}\bar e.
\tag{3.8}
\]

尤其投影 P_E f_1≠0，并且 ||f_1||_2≥|F(d)|/||U||_2。任何保持双壁零迹的校正 Z∈H²∩H¹_0 若欲解 LZ=-f_1，会与 (3.7) 的必要正交条件冲突。没有求逆共振算子、选单模或把两实际相穷尽为整个 E。

001 已证明一般迹 (0,p) 的此投影预算；本次新增的是满足这些迹的**实际反射构造及其完整 f**，不是预算本身。原 collar 没有迫使 (3.5) 的三项投影之和为零。

### 3.5 实际算出薄管截断的补偿，不靠“小支撑”推零

作为对修补建议的检查，固定一个实光滑 profile psi，psi=0 于 -1 附近、psi=1 于 0 附近，取 chi_delta(s,r)=psi(r/delta)。不改变任何物理材料、源、频率或入射。管内度量 Jacobian 为 1+c(s)r，且

\[
 \Delta\chi_\delta=\delta^{-2}\psi''(r/\delta)
       +\frac{c(s)}{1+c(s)r}\delta^{-1}\psi'(r/\delta).
\tag{3.9}
\]

U(s,r)=r q_+(s)+O(r²)，V0(s,r)=p(s)+O(r)。对固定原光滑壁和场，余项在整壁一致。因此 (3.5) 的首项与第一次截断导数的配对分别是 O(delta³)、O(delta)，而二阶截断导数给

\[
\begin{split}
 \int_A(\Delta\chi_\delta)V_{0,1}\bar U
 &=\int_{\Gamma_+}p\bar q_+\,ds
        \int_{-1}^0 t\psi''(t)dt+O(\delta)\\
 &=-\int_{\Gamma_+}p\bar q_+\,ds+O(\delta).
\end{split}
\tag{3.10}
\]

因为 int t psi''=[t psi']-int psi'=-1。完整投影对每个 delta 都精确是 (3.7)，不是仅极限成立。还可从同一局部展开得到

\[
 \delta^3\|f_{1,\delta}\|_{L^2(A)}^2
 \longrightarrow |\Gamma_+|\int_{-1}^0|\psi''(t)|^2dt>0.
\tag{3.11}
\]

这里 |p|=1 给出了准确系数。一般源振幅不能未经说明替代这一系数。该极限只诊断这一个物理分离构造：它的强迫不因薄管支撑而变小。不是高层/原 mu 尾估计，也不计 I/S 进度。

## 4. 沿同一 S 修正反射：完整 Cauchy 传递仍欠哪一项？

只局部取 alpha 上的图 w=phi(z)。定义实际复反射

\[
 \rho_\phi(z,w)=(\phi^{-1}(w),\phi(z)),\quad
 j_\phi(z,w)=\frac{\phi'(z)}{\phi'(\phi^{-1}(w))}.
\tag{4.1}
\]

缩小对称小管后 rho_phi 是全纯 involution，固定零图。源分支按原 R 的实际图取值；rho_phi 的局部 lift 固定图上原点，不能另外添加 deck。重合图沿 alpha 继续同一 phi、同一源芽。有限图链只给 germ 运输，不能把整个实际环域包进这些小管。

对真实 U_epsilon，W_epsilon=-U_epsilon∘rho_phi 有零迹和与 U_epsilon 相同的一阶 Cauchy 数据，但

\[
 (\partial_z\partial_w+\kappa)W_\epsilon
       =\kappa(1-j_\phi)W_\epsilon.
\tag{4.2}
\]

这条链式法则说明零壁的 Schwarz 反射也不自动保持 Helmholtz。若加零 Cauchy 修正恢复齐次，(2.2) 的唯一性直接使修正后等于原 U_epsilon；并未得到新的独立场。

对于真正使用于 §3 的散射反射

\[
 B_\epsilon=-s_\epsilon\circ\rho_\phi
           =P_\epsilon\circ\rho_\phi-U_\epsilon\circ\rho_\phi,
\]

其图上数据是

\[
 B_\epsilon|_{\mathrm{graph}\phi}=g_\epsilon:=P_\epsilon(z,\phi(z)),
 \quad (B_\epsilon)_z|_{\mathrm{graph}\phi}
        =a_\epsilon+\phi'\eta_\epsilon g_\epsilon.
\tag{4.3}
\]

这里 -phi' U_w=U_z 来自原零图切向微分。将这些**实际数据**完整代入 (2.1)，构造局部齐次校正结果

\[
 h_\epsilon={\cal C}_\phi[g_\epsilon,
                             a_\epsilon+\phi'\eta_\epsilon g_\epsilon]
       =U_\epsilon+{\cal C}_\phi[g_\epsilon,
                                      \phi'\eta_\epsilon g_\epsilon].
\tag{4.4}
\]

最后一项是原固定平面的数学 Cauchy 反射，不是新物理入射散射问题。其 g 完全为 exp(±(lambda z+eta phi(z)))，a_epsilon 完全由 (1.4) 或外壁 (2.5) 确定。故 (4.4) 没有自由 h、参考初值或拟合参数。

修正 C_epsilon=h_epsilon-B_epsilon 的定义域是同一局部图，零 Cauchy 数据，准确体强迫为

\[
 (\partial_z\partial_w+\kappa)C_\epsilon
             =-\kappa(1-j_\phi)B_\epsilon.
\tag{4.5}
\]

在 v=w-phi(z) 上，1-j_phi=(phi''/phi'²)v+O(v²)，B_epsilon=g_epsilon+O(v)。用 (2.3) 的非齐次版本可明确得到

\[
 C_\epsilon(z,w)=\frac{\kappa\phi''(z)g_\epsilon(z)}
                         {6\phi'(z)^3}v^3+O(v^4).
\tag{4.6}
\]

在物理外壁法向坐标，这等价于首项 -(2/3)k² c p_epsilon r³。对反射总场 W 而非散射反射 B，相应修正从 v⁴ 起；不能混用这两个阶数。

### 4.1 mixed 到达给的实际值与未支付的物理内壁值

通过原 alpha 的有限图链，(4.4) 的 Cauchy 数据可以继续到已支付的实际 mixed 图；每次在交叠图由解析 Cauchy 唯一性识别，不越过 dz/dw 临界点。到达 (b(t),phi(b(t))) 时

\[
 h_\epsilon(b(t),\phi(b(t)))
 =\exp\{\pm[\lambda b(t)+\eta\phi(b(t))]\}\ne0.
\tag{4.7}
\]

这与两行 U=0 相容；它没有给出 h_epsilon(b(t),bar(b(t)))=0。后一点在**物理内壁对角线**，而已支付 mixed 图的第二坐标紧离内源壁。即使第一坐标相同，也不能识别这两个点。要在 (4.4) 评价物理内壁，还需把 phi^{-1} 继续到 bar(b(t))，并支付完整源边界、实际根和积分路径。这不是已存在的 alpha 所保证的事情。

因此本构造的具体欠项为：h 在整个物理 A 上的单值 H² 继续，以及其内壁迹 g_-=h|Gamma_-。二者在本稿均未支付。finite-base R 界不支付它们；只在同一 S 内继续零图也不支付它们。

即使另付全环域继续，原外壁迹仍为 p，且 Green 公式必须给

\[
 \int_{\Gamma_-}g_-\bar q_-\,ds=-\overline{F(d)}\ne0.
\tag{4.8}
\]

故不能再追加“该继续自动在整内壁为零”。(4.8) 是精确的残余壁值义务，并非猜想存在一个齐次分离函数。相较 §3，消掉体强迫会把非零预算转移到内壁迹或继续障碍；原零分量关联没有在本次计算中把二者同时消掉。

## 5. 两相闭流形式的短筛查

本次最初也检查了

\[
 \omega=(U_2U_{1,z}-U_1U_{2,z})dz
        -(U_2U_{1,w}-U_1U_{2,w})dw.
\tag{5.1}
\]

两相满足同一 Helmholtz 方程，直接微分得 d omega=0；但 omega 在任何共同零图的拉回均为 0。由实际 alpha 确能运输一个局部 primitive 的值，却不能跳过其路径/period 证明宣称全局单值。物理对角线上 omega=2j_y dx-2j_x dy，其中 j=Im(bar(U)grad U)；其平面部分为 2k(d_2 dx-d_1 dy)，不是正范数。mixed 点的 U# 不可同点共轭。没有从 (5.1) 推出新的非零量等于零，所以该探索停止，不算独立第三项进度。

## 6. 断点、范围和下一项可执行计算

| 已执行接口 | 当前最强式 | 具体失败位置 | 后续若继续，必须计算的项 |
|---|---|---|---|
| 同一 S 的实际 Cauchy 路径测试 | (2.6)–(2.11) | 所得函数整个且齐次，其全壁迹仍属于 MAIN 的 annihilator；返回值是完整 B，不是零 | 先检验拟议修改是否离开该迹空间；仍齐次且 entire 的修改无需再做 |
| 原外壁反射实际散射场并截断 | (3.2)–(3.7)、(3.10) | 已有真实迹 (0,p)，但曲率强迫和截断强迫使原共振投影精确非零 | 对任何新的实际修正，显式算其 LZ 与双壁迹；保持零双壁迹不可能消去 (3.7) |
| 非局部齐次 Cauchy 修正沿 S 运输 | (4.4)–(4.8) | 只取得 mixed 图邻域，未到达物理内壁对角线；全局继续若存在还须保留非零 g_- 配对 | 用实际 phi^{-1} 路径和完整 q_-/q_+ 计算 g_-；若只重获 (4.8)，停止该路线 |

这里没有把“还需要一个新定理”登记为成果。可复算的未付量具体是 (4.4) 的原平面 Cauchy 反射在物理内壁的值与其继续缺陷；其积分下限 phi^{-1}(bar b) 尚未构造，不能默认存在。所有测试始终使用原固定 q；没有任意密度反例或物理反例搜索。

**唯一第一开放箭头：原固定单位平面、两张完整实际壁源及原外壁零芽到 collar 的同一 S 关联，产生超出上述自动 Cauchy/迹/强迫预算的不相容，从而排除实际有限层 Delta 非零 mixed collar。**

本文没有支付此箭头。条件原 mu 正下界保持不变；没有质量归零，未排除 Delta=0、奇异 mixed、corner 或无穷类。M：未证明；一般 N2：未证明；X2：本稿未覆盖；原 CB2D 唯一性：未证明。无整题 blueprint，无 Rethlas/Lean 认证，无成熟完整分支送新非作者全链审查。

### 6.1 原对象实际使用的位置

原 p：进入 (1.4)、(2.8) 的全源导数；(3.3) 的外壁迹；(3.6) 的非零曲率强迫；(3.11) 的准确单位系数；(4.4) 的固定 Cauchy 数据。第二真实壁：进入 (2.5)、(2.11) 的完整 q_+；(3.2) 的共同外域两种完整源实现；(3.7)–(3.8) 的物理环域与全部核。全局同分支关联：支付 alpha、实际 a 的源 log 和端点运输、(2.6) 的特定路径、(4.4) 到实际 mixed 图的有限图链。最后一项没有支付物理内壁对角点，范围明确止于 (4.7)。

## 7. 复现与操作限制

按 READ_LEDGER_002 核 hash 和覆盖范围，再独立微分 (2.1)，检查完整移动端点；对 (2.6) 保持路径固定；在物理管内计算反共形 Laplacian，按 nu=-i tau 检查 (3.6) 的曲率符号；用环域内壁法向 -nu_- 检查 (3.7)/(4.8)；最后按 (3.9) 的 r/delta 缩放核 (3.10)–(3.11)。附带 round2_math_checks_002.ps1 和 MATH_CHECKS_RAW_002.json 只核精确有理多项式/局部反射系数，不是物理数值证书，也不代替证明。

未导入任何本次未读外部论文定理。direct-proving 与 construct-counterexamples 的工作流程只在本上下文执行；失败式保存在这些正常数学文件。按本轮明确限制，不重试被自动审批拒绝的 memory_init/search，不换通道/模型、不直接写库，也不补 R008 memory。未调用任何模型、子 agent 或验证服务，未操作 Goal/Git/权限/共享配置。所有 001 字节保持不动；新成果只写 results/R009_A 的独立 002 文件。
