**C137 剩余正文与未知内竞争体的独立预算范围**

sub57；2026-10-21 UTC；SOURCE_READING / ADVICE_ONLY / UNIQUENESS_ONLY。此次任务仅补读固定 packet002 的 P458–647，复用三张指定范围卡，并对照 `5b96de983e82c56b` 的原生接受陈述；没有重证或新定理。

**结论。** P458–647 没有新增未知内竞争体预算。P463–633 与 `STATEMENT_PACKET_002.md` 的 S1–171 **逐字相同**；P637–647 只是七条既有引理的汇总、首个一般缺口及复现提示。C137 的正面成果仍是事先构造的全核源测试、同数据假设之外取得的原单位平面波完整响应预算，以及同一非共焦多重共振族上已支付的严格乘积。它已经作为 `5b96` 的独立参考输入使用。

需要精确区分：**单体外域逆并不需要另一个体也接近参考；完整壳源转移和排除证书仍有双体前件。** 仅知外障碍容量近参考，能够控制那个外障碍的正问题；不能据这里的结论把该控制转记为未知较小障碍的壳内实际响应上界。这是所读结论的适用边界，不是这种单侧推广不可能的断言。

**原机制及每个预算所控制的对象。** 以下 P 行号均指本文末固定 blob；基础证明沿用 [基础卡](C137_SOURCE_BUDGET_FOUNDATIONS.md)，不重放。先固定原 \(k>0,d,p=e^{ikd\cdot x}\)（系数一），再固定共焦参考两实体 \(D_-^0\Subset D_+^0\)、完整参考壳 \(\Omega_0\)、内测试球 \(B\Subset D_-^0\)、点 \(x_0\in B\) 与外球 \(B_R(c)\supset\overline{D_+^0}\)。原 C4 范数是 0–4 阶导数的全空间 sup 最大值，导数使用欧氏多线性算子范数。

| 原断言 | 实际对象、范数及全核 | 固定量与移动量／前件 |
|---|---|---|
| P477–484：参考源探测 | \(E_0=\ker(-\Delta^D_{\Omega_0}-k^2)\) 是整个复核；\(P_0(z)=\det(zI-K_0\vert_{E_0})\)，\(Q_0=\partial_v^{2m}P_0(K_0)\)，\(\ell_0(h)=(Q_0h)(x_0)/(\gamma p(x_0))\)，\(\gamma=(2m)!(-k^2)^m\)。\(\ell_0(p)=1,\ell_0(G_0E_0)=0\)。 | \(K_0=\sum_{i<j}(y_i\partial_j-y_j\partial_i)^2+\sum_i\alpha_i\partial_i^2\)，\(v\perp d\)，参考及测试先固定。测试作用于点附近光滑场／分离层势，不是任意 L2 上的有界点泛函；\(m=0\) 时按原文取 \(P_0=Q_0=\gamma=1\)。 |
| P488–510：约化逆与源核常数 | 普通 \(L^2(\Omega_0,dy)\) 投影 \(\Pi_0\)；\(R_0=(A_0-k^2)^{-1}(I-\Pi_0):L^2\to H^2\cap H^1_0\)，范数不超过 \(C_R=C_\ell[1+(1+k^2)/g_0]\)。H2 使用函数、梯度、完整 Frobenius Hessian 的 L2 平方和。 | \(g_0=\operatorname{dist}(k^2,\operatorname{spec}A_0\setminus\{k^2\})>0\) 属于固定双壁参考壳；去掉的是整个参考核。没有假定移动壳谱隙或核维数固定。\(\Psi(z)=\ell_0[\Phi_k(\cdot-z)]\) 及其梯度在分离管区取固定上界。 |
| P512–535：完整参考外逆 | \(O_0=B_R(c)\setminus\overline{D_-^0}\)，\(V=\{w\in H^1(O_0):\operatorname{Tr}_{\Gamma_-^0}w=0\}\)，全 H1 范数、反对偶 \(V'\)。\(M_{\rm ext}=\lVert\mathcal B_0^{-1}\rVert_{V'\to V}<\infty\)。完整 \(\Lambda^{out}Y_{lm}=k h_l^{(1)\prime}(kR)/h_l^{(1)}(kR)Y_{lm}\)，不截断模。 | 这是**固定内参考障碍**的外域逆，不是外参考实体的内部逆。外球 Sobolev 平方权为 \([1+l(l+1)/R^2]^s\)。全频定性可逆性不等于未知变化域族的统一逆上界。 |
| P539–562：移动全壳源误差 | 每个 \(e\in E_F=\{e\in H^1_0(\Omega_F;\mathbb C):(\Delta+k^2)e=0\}\)，\(u=e\circ F\)。\(q_e,r_e\) 是同一完整壳场的两壁法向，\(g_e^F=S_+^Fr_e\)，核 \(\Phi_k=e^{ik\lvert x\rvert}/(4\pi\lvert x\rvert)\)。界为 \(\lvert\ell_0(g_e^F)\rvert\le\varepsilon_{src}(F)\lVert u\rVert_{L^2(\Omega_0)}\)。 | **两体** \(D_\pm^F=F(D_\pm^0)\) 及 \(\Omega_F=F(\Omega_0)\) 均由同一全局保定向光滑 \(F\) 送出；在 \(\overline B,S_R\) 的邻域恒等，\(\delta=\lVert F-id\rVert_{C^4(\mathbb R^3)}\le\delta_*\)。完整实际核允许重数变化和额外模。 |
| P564–573：原 p 的独立响应与排除 | \(\lVert U_-^F[p]\circ F\rVert_{L^2(\Omega_0)}\le A_*(F)=M_{ext}L_p/(1-M_{ext}C_{ext}\delta)\)，\(C_{ext}=26+5k^2\)。完整载荷是 \((\partial_R-\Lambda^{out})p\)。 | 控制的是**移动内障碍**的实际、未归一总场。外逆先给整个拉回外域的 H1 控制，再限制到壳 L2；取得上界时不用同数据。只有假想源再现时，完整物理接口才把 \(e\) 识别为这个响应。 |

源预算保留两项，而非只比较外壁位置：
\[
\ell_0(g_e^F)=\ell_0((G_F-G_0)u)
 +\ell_0\bigl(G_0R_0(A_0-A_F)u\bigr),
\]
\[
\varepsilon_{src}=C_{reg}C_{tr}
\left[\|\Psi(F\cdot)a_F-\Psi\|_{L^2(\Gamma_+^0)}
 +\|\Psi\|_{L^2(\Gamma_+^0)}C_Rd_A(F)\right].
\]
这里记 \(D=DF,J=\det D\)；\(a_F=\nu_+^0\cdot JD^{-1}D^{-T}\nu_+^0\) 同时包含法向与面积；\(d_A=\|D^{-1}D^{-T}-I\|_{L^\infty,\mathrm{Frob}}+\|b\|_{L^\infty,\mathrm{Eucl}}\)，\(b_j=J^{-1}\sum_i\partial_i(J(D^{-1}D^{-T})_{ij})\)。第一项是固定外壁 dS 的 L2 核／法向／面积误差，第二项支付整个壳的 L2 方程残差经 \(R_0:L^2\to H^2\) 后的迹。原文没有把外障碍的容量距离放进这些系数范数。[P545–560]

量词顺序继续是：参考、测试、范数及常数固定以后，才量化当前 F。阈值为
\[
\delta_* =\min\!\left\{\delta_{geom},\frac1{256C_\ell},
\frac1{2M_{ext}C_{ext}},\frac1{4\widehat C M_{ext}\widehat L}\right\},
\quad\widehat C=\max(1,C_{src}),\quad\widehat L=\max(1,L_p).
\]
它同时支付核分离、参考椭圆吸收、外逆余量及 \(\varepsilon_{src}A_*\le1/2\)。源估计对每个 e 是齐次的；它没有给任意振幅核向量一个绝对 \(1/2\) 上界。完整再现 \(g_e^F=p\) 才给 \(1=|\ell_0(g_e^F)|\le\varepsilon_{src}A_*\le1/2\)。固定原 p 在测试归一与完整响应载荷中都不可删除。[P532–573]

**保留确切非共焦共振族。** P575–629 重述的就是 [共振族卡](C137_RESONANT_FAMILY_SCOPE.md) 已读 Lemma 7，不是另一族或另一个预算。先取单位环壳 \(1<r<2\) 上“x1 奇、x2/x3 偶”空间的最低 Rayleigh 值 \(\mu\)，再定 \(\rho=\sqrt\mu/k\)。参考规范化为 \(c=0,\alpha_i=0,D_-^0=B_\rho,D_+^0=B_{2\rho},B=B_{\rho/4},x_0=0,R=4\rho\)。整个参考核**恰三维**，\(K_0|_{E_0}=-2I,P_0=(z+2)^3,Q_0=\partial_v^6(K_0+2)^3,\gamma=-720k^6\)，\(g_0\ge1/(2\rho^2)\)。

原文的固定光滑阶跃为 \(H(s)=b(s)/(b(s)+b(1-s))\)，\(b(s)=e^{-1/s}\)（s>0），否则为零。确切 cutoff 与方向为
\[
\begin{gathered}
\tau(r)=H\!\left(\frac{r-3\rho/4}{\rho/8}\right)H\!\left(\frac{5\rho/4-r}{\rho/8}\right),\qquad
\psi(r)=H\!\left(\frac{r-\rho/2}{\rho/4}\right)H\!\left(\frac{3\rho-r}{3\rho/4}\right),\\
f(\omega)=\omega_1^4+\omega_2^4+\omega_3^4-3/5,\quad
V_0(x)=\tau(|x|)f(x/|x|)x/|x|,\quad W=\psi x,\quad Z=\psi V_0=V_0.
\end{gathered}
\]
令 \(H_t=id+tV_0\)，\(\lambda_1(t)\) 为 \(H_t\Omega_0\) 上同一奇偶空间的最低特征值，\(a(t)=\sqrt{\lambda_1(t)}/k\)，
\[
F_t=id+(a(t)-1)W+a(t)tZ,\quad
L_1=\max(1,\|DV_0\|_\infty),\quad
C_F=\max(1,20L_1\|W\|_{C^4}+4\|Z\|_{C^4}),
\]
\[
t_* =\min\{\rho/4,1/(4L_1),\delta_*/(2C_F)\}>0.
\]
对**每个** \(0<|t|\le t_*\)，实际两壁是 \(r=a(t)[\rho+tf(\omega)]\) 与 \(r=2a(t)\rho\)，均按同一谱标定移动。它们严格嵌套、非共焦，完整壁及自身外域连通；实际完整壳核在原固定 \(k^2\) 处维数**至少三**，全部额外模仍受估计。谱缩放使 \(\lambda_1(t)/a(t)^2=k^2\)，不改变入射频率，也不要求 t 可微或特征值简单。相同固定参考测试在同一区间给 \(\|F_t-id\|_{C^4}\le\delta_*/2\) 及 \(\varepsilon_{src}(F_t)A_*(F_t)\le1/4\)。这不是“固定已知外体、任意未知内体”的量词，也不是任意两个不同参数障碍之间的远场分离定理。

**已经怎样进入 5b96。** 本次完整回读接受事实 `5b96de983e82c56b` 的 statement，`predecessors=[]`；没有请求 proof。其精确承重输入是固定参考对的独立条件
\[
(R)\qquad Q_0p=\gamma p,\qquad Q_0G_0e_0=0\text{ 于 }B,
\quad\gamma\ne0,\quad\forall e_0\in E_0.
\]
事实明确把 C137 Lemma 3 的共焦全区域恒等式列为可用实例，定理本身仍以 (R) 为前提。它没有从 P458–647 再取得新的输入，也没有断言任意非共焦参考都自动有 (R)。

5b96 固定 \(\chi\in C_c^\infty(B;\mathbb R),\chi\ge0,\int\chi=1\)（其原文记作 rho），用**双线性**形式转置构造 \(f_0=Q_0^t(\chi/(\gamma p))\)，\(\ell_{f_0}(h)=\int f_0h\)。因此 \(\ell_{f_0}(p)=1,\ell_{f_0}(G_0E_0)=0\)。这是 C137 全区域探测机制的平滑体积代表；不是把单个点评价直接宣称为 H1 对偶测试。

令 \(K_\pm=\overline{D_\pm\triangle A_\pm^0}\)，\(t=\operatorname{cap}K_-+\operatorname{cap}K_+\)，容量为 \(\inf\int|\nabla\eta|^2\)。新传递在固定环境空间中支付
\[
\|e^0-\Pi_0e^0\|_{H^1(\mathbb R^3)}\le C_E\sqrt t\,\|e\|_{L^2(\Omega)},\qquad
\|\mu_\pm(e)-\mu_\pm^0(\Pi_0e^0)\|_{H^{-1}(\mathbb R^3)}\le C_\mu\sqrt t\,\|e\|_2.
\]
这里对**每个当前复 e、整个参考核及分别两壁完整有符号源**成立；同一个 \(\Pi_0e^0\) 用于两壁。当前不需要共同小 F、统一壁距或共同测试核心。正模长测度／有界 Newton 势支付参考分隔 cutoff 分错的壁片；这些属于已接受的新传递，不能回说成旧 C137 已有容量估计。

5b96 的正问题空间是 \(V_D=\{w\in H^1(B_{L_{ext}}):w=0\text{ a.e. 于 }D\}\)，带诱导全 H1 范数及反对偶。完整球 DtN 与原载荷 \(b_p(z)=\langle(\partial_r-T_k)p,\operatorname{Tr}_{ext}z\rangle\) 给每个近相应参考的**单体**统一全逆，以及实际零延拓场的 H1、完整单壁源的 H−1、FF4 的 L2／固定 Cq 误差。消费壳源证书时用的仍是
\[
\|u_{D_-}\|_{H^1(B_{L_{ext}})}\le A_*=\max(1,M_{inv}\|b_p\|_{H'}),
\]
即近**内参考**的内障碍响应；不是近外参考的外障碍响应。

没有共同核心的实际修正也被保留。\(H_{f_0}=\int f_0(x)\Phi_k(x-\cdot)dx\)，固定 cutoff \(\zeta=1\) 于包围球附近，源测试常数为 \(C_{src}=C_\mu\|\zeta H_{f_0}\|_{H^1}\)。在假想完整再现 \(g_e=p\) 于 \(D_+\) 时，准确式是
\[
1=\ell_{f_0}(g_e)+\int_{B\setminus D_+}f_0(p-g_e),
\qquad
1\le C_{src}A_*\sqrt t+C_{def}(1+M_{k,R}A_*)t^3.
\]
固定参考、(R)、测试、包围球与常数在先，随后选择 \(\tau\le\delta_{inv}\) 使右侧在 \(t\le\tau\) 时不超过 \(1/2\)，最后量化当前双体。此处的容量转移、missing-material 项和全响应消费者均已归 5b96；本文无新贡献于其证明。容量邻域也不能统称为包含所有旧 C4 邻域的较弱条件。

**为何仍不能替代未知内体输入。** 设当前已知体是外体 \(D_+\)，只知 \(\operatorname{cap}\overline{D_+\triangle A_+^0}\) 小。5b96 的单体部分可以用于 \(D_+\)，但没有因此获得 \(\operatorname{cap}\overline{D_-\triangle A_-^0}\) 小、完整壳的参考投影误差小，或内体 \(U_{D_-}[p]\) 的统一 \(A_*\)。同远场只先识别 \(D_+\) 外的场；那一区域的外体响应不等于已知了 \(D_+\setminus\overline{D_-}\) 内的响应范数。调换正负标签会改变实际壳、源再现及被估计的正问题，不能直接对调公式。

也不能把“所有界都需双近参考”当结论：单体逆只需该体近参考。另有 5b96 (6)–(8) 的 \(\|g_e\|_\infty\le M_{k,R}\|e\|_2\)、模长势界及缺陷子源限制；这些结构估计仍齐次于未知振幅，不能因为某个公式没有小 t 因子就把它当作绝对响应预算。未付的是把这些完整对象组合成当前**未知内体**的严格、预先控制的归一预算。若仍沿此源误差×响应架构，需独立补出适用于所有相关内竞争体的响应／源比较控制或把它们纳入已有受控类；另一种直接排除内竞争体的独立输入也可替代这条链。C137 尾段没有给这一步，也没有给任意参考的 (R)。随未知内体重新选参考并不自动使 (R)、常数及正阈值在竞争体族上统一。

这一范围判断不撤销其它已完成或在审的单参考消费者，不判其参考谱输入、全竞争体证明或弱节点桥的成败。按分工，a15、b7、C049/C068 和 X 消费者均未展开。R019 的正面兼容性沿用 [原源架构卡](../../literature/notes/N_affine_remainder_architecture_20261021.md)：辅助 entire 输入的测试值可为 t，而纯 p 为 1；除以 t 后完整载荷仍带辅助余项，不能直接套纯 p 的 \(A_*\)。这里没有新的物理构造或不可行性主张。

**固定源身份与精确新增 ORIGINAL 阅读账本。** 本次只读本项目镜像 `materials/rethlas-history-20261021/repository.git`，提交 `99e34bc1c748dda09f0130ed9220dc87be4813da`。原路径为

`research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_137/activations/20261015T031630Z/publication/archives/final_001/files/math/PROOF_PACKET_002.md`。

| 核对对象 | 本次直接核对 |
|---|---|
| 完整 P 身份 | Git blob `580174217be29cd24504f410b73a135ed08d3cca`；647 行、57762 bytes；SHA256 `143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38`。全字节散列不是全证明个人阅读。 |
| 新读原文 | **P458–647，190 行完整阅读**：P458–462 主定理及嵌入标记；P463–633 完整嵌入陈述；P635–639 闭合标记／七引理汇总；P641–647 范围与复现。 |
| 重复内容核对 | 只读 `diff -q` 返回 0，确认 **P463–633 = S1–171 的完整原字节**。S SHA256 `62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4`；S 未另作为新全文阅读计数。 |
| 新读范围的字节标识 | 未加行号、保留原换行的 `sed -n '458,647p'` 输出 SHA256 `8dbec0fc533e7a46a25d46f9d06cedac7a70f61af171e95b9c4049e43a7f52bb`。 |
| 复用卡 | `C137_SOURCE_BUDGET_FOUNDATIONS.md` L1–177、`C137_RESONANT_FAMILY_SCOPE.md` L1–198、`N_affine_remainder_architecture_20261021.md` L1–53，本次均全文读。其中其他助手的原证明／原审阅读仍归原助手，不冒称本人读取。 |
| 当前输入 | PROBLEM 全文；当前 GUIDANCE L1–80 全文；OPERATOR 当前授权与偏好段（历史合并输出截断，不计全文）。`5b96de983e82c56b` native statement 全文，未读其 proof。另全文读旧 `N_CAPACITY_REFERENCE_TRANSFER/STATEMENT.md` 与 `SOURCE_SCOPE.md` 作定位，最终数学范围以 native statement 为准，不沿用旧 AUTHOR_UNVERIFIED 标头否定后出接受。ROUTES/control 搜索只作定位，不记全文阅读。 |

**仍未读的准确范围：** 本人此轮未重读 P1–457、D 或任何原 review／REQUEST／运行日志；其已有集体阅读与 bound correct 依指定卡继承，不是此次个人原审复核。结合任务给定的既有 P1–457 覆盖，**这个固定 P 的集体待补范围现为空**；不能据此把 C137 全分支、旧 packet001、其它快照或全历史库都记作读完。原文冻结的 pending 标头不推翻范围卡已核对的后出 correct，本次也没有重审原结论。

唯一写入是本文。未改事实、GM、根阅读账本、ROUTES、指导文件或私有记忆；未启动 actor／Goal、运行数学计算或证书、作新构造、变更模型账户或外部发布。Git/diff/散列仅用于上述原文范围与字节身份核对。本有界 source question 到此自然完成。
