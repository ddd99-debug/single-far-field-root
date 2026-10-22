# C3 完整固定时间窗能量配对定理：独立整体审读

2026-10-22，sub6；执行 tasks/helper_short_edge_whole_audit_20261022.md。
本次使用 max29 自然结束后释放的同一 C3 份额。
**ADVICE / UNVERIFIED；不是 native verdict，没有提交权。**

**整体结论：不能给当前完整文字一个 NO_IDENTIFIED_CARRYING_GAP。**
发现一项明确的承重域缺口：允许门区跨直边 seam 时，单条自由像源的
奇延拓一般不光滑；原始交换子源未必属于 \(D_1=H_0^1\)，更不能仅凭
“支撑远离锥点”得到 (23) 的全部 \(D_j\) 界及原始外腿尾误差到任意
\(D_s\) 的声明。下文给出与稿件允许的偶截断相容的直接反检验。
同一处还须明确实际 Dirichlet 源的镜像配对，才能把一般跨 seam 的
自由腿接合确认为实际物理分解中的项。

其余核心计算有实质价值。对 (7)–(8) **逐字定义的**、带指定门区
microlocalizer 的受迫波配对，\(O(R^{-1/2})\) 点核及所列物理导数界
只用原源的 \(L^2\) 界，不用有问题的 (23)；该部分未发现承重错误。
固定窗谱域界、局部 off-band 任意衰减、二维缩放、有限传播比较和
增长窗反检验也成立于下述准确范围。一般接口的高阶域推理有一个
需改写之处，但本文给出保持 (13) 全部指数和接口阶数的完整修复。
不能把这一局部正面结论升级成整个实际 M 返回已付。

## 1. 全文读取与精确绑定

本次完整阅读以下四件原件；没有止于报告前言或谱乘子一节：

| 对象（项目根相对路径） | 完整读取范围 | SHA256 |
|---|---|---|
| worker_report/max/20261022T005917Z.md | 1–933；50,785 字符 | 025178d07b21717664c7b5329f270e3a779a445e39d1cb9014d942522058392c |
| workers/max/drafts/C3_short_edge/author_theorem.md | 1–606；32,906 字符 | fa1e855e156f9dd15d2d87d744796f5544874b2662e44978f4ac9c636f0a4dd4 |
| workers/max/drafts/C3_short_edge/author_audit.md | 1–132；全部 20 项 | 85e7a03835a75e090a80da5922f421754f78f421f431ba8b5de1af6bfad57d1e |
| workers/max/drafts/C3_short_edge/external_refs.json | 全部 33 行、3 条引用 | 755f06235af0442e03c9af186ed634a4d80fee0c427238e56b5953d82a6ac67e |

报告的完整 proof 从第 148 行开始，完整 self-audit 从第 760 行开始，
reference metadata 从第 896 行开始。独立源文件全文还另行读取。
最初一次批量显示有中段截断；随后直接通读带行号的 606 行源文件，
并补读报告 600–645、自审 68–132，覆盖了该显示截断；不把截断输出当完整阅读。

通过绑定本项目的 gm_get 取得 d21b6389b625eef7，时间戳
2026-10-22T00:58:51.491164+00:00，作者 max，kind=proof_attempt。
初次显式传项目名调用报工具错误，使用既有默认项目绑定后取得完整记录；
没有因这次读调用启动或改变任何服务。
解析整个 evidence 后实际比较得到：

~~~
GM author_proof == author_theorem.md                  true
GM author_audit == author_audit.md                    true
GM external_refs == parsed external_refs.json         true
933-line report contains complete proof bytes          true
933-line report contains complete audit bytes          true
933-line report contains complete reference text       true
native_predecessors                                   []
verification_status                                   AUTHOR_UNVERIFIED_NO_NATIVE_GATE
~~~

比较包括末尾换行；不是只比较作者给出的哈希或 GM claim。
GM 的 status=solved 是作者对 bounded subgoal 的标记，不能当作接受状态。
本文后续行号 T: 均指上述固定 606 行作者稿。

还读了固定 PROBLEM、当前 GUIDANCE、OPERATOR、本任务；当前 ROUTES 中
C3 的实际 frontier/history；前次 [完整 M 返回探针](many_panel_actual_return_probe.md)
的 1–220、256–445、524–564，尤其实际两扇区、BW 失败、两尺度 Hessian、
共同材料平移和下一消费者；[C093–C095 接口账本](c093_c095_positive_interfaces.md)
中完整实际源/反馈部分。没有在本轮重审整个历史证明。
前探针 SHA256 为 5bee89a0857258f4261784349a347e0bdcf5086ccb0a58d42c431664144742b2。
本任务 SHA256 为 736524bc0ce2eb86ef00e742c91a9e6b0ad6b3e4fb617131a1832895824216d0。

原生 fact_get 另读了 7408e92180c4a7e1 的**完整 statement**，本轮未重新
读取其 proof。其对象是固定 q 的另一有限两臂屏，包含该几何的全逆及
完整 outgoing-circle 返回；本文不调用那些结论到当前 M 图。
当前候选的计算确实没有以 7408 作隐蔽前驱。

## 2. 所审对象、量词与数据范围

原题保持二维、预先固定 \(k>0,d\)、同一个系数严格为 1 的平面波、
完整复远场与两个完整光滑连通边界/连通外域。当前候选只是该研究
路线中的零厚度屏局部中间单元，不是原题障碍对。

固定有限个模型、方向、\(0<b_-\le b\le b_+\)、实紧控制盒、门区、
全部 cutoff、有限反射词及所需导数阶数，然后才令 \(R\to\infty\)。
在频率 1 的物理坐标中 \(\kappa=\sqrt R\)，局部屏为 \(Y_{R,\lambda}+\kappa\Gamma\)：
固定短边 \([A,B]\) 和附着的两射线，首尾面板删除相应一条射线。
两流体 sector 不合并；无限射线造成的不同分量取直和；自由 tip 的
倍化角仍为 \(4\pi\)。同一面板两个端点共同作有界物理平移。

P 是该完整 slit 域的 Dirichlet Friedrichs Laplacian，

\[
D_s=\operatorname{Dom}(1+P)^{s/2},\quad
\|u\|_{D_s}=\|(1+P)^{s/2}u\|_2
\]

（负阶取对偶）。S(t)=sin(t sqrt(P))/sqrt(P) 是精确 causal sine
算子，零谱处取 t。没有在锥点以普通 \(H^s\) 取代该尺度。

各实际展开腿的像点必须满足 T:89–91 的**全部**假设：距离可比
\(\kappa\)，中心物理变量以 \(\kappa^{-1}O_jw\) 进入，\(O_j\) 固定正交，
像点的一阶控制速度为 \(O(\kappa^{-1})\)。只接受实际无遮挡的有限
cone-free 反射词及其 Dirichlet 符号；稿件不负责证明某词在整个盒内
可见。跨外部别的节点、反射词出现/消失的全图分解仍不在这项假设里。

精确对象是 T:150–168 的三重 retarded convolution，以两端
\(C_\pm S_0\) 夹住 \(A_+S(t)A_-\)。\(C_+=D_+^t\) 取实面积双线性
transpose，所有反射符号与 sheet 分配固定。频率变换后

\[
K_R(x,z)=\int H_+(q,x)\,T_\kappa H_-(q,z)\,dq,\qquad
T_\kappa=A_+\left[\int\rho(t)e^{i\kappa t}S(t)\,dt\right]A_-.
\]

这不是一个新指定的谱模型；中间是同一 Friedrichs 波方程的精确
受迫响应。至于两端输入是否已证明是实际边界问题分解所要求的
全部源，须通过第 5 节的 seam 检查。

| 时间/阶数 | 严格范围 |
|---|---|
| 外腿 | \(\psi(s/\kappa)\)；物理时间 \(\psi(t_{\rm phys}/R)\)，保留二维自由 sine 的窗内完整尾部 |
| 局部中间块 | \(\rho\in C_c^\infty((d_0/4,T_2))\)，在 \([d_0/2,T_1]\) 等于 1；物理时长 \(O(\sqrt R)\) |
| 明确窗长 | 标准小 annular gates 用 \(T_1=4(1+b_+)\)、\(T_2=T_1+1\)，在 R 之前固定 |
| 总时间 cutoff | \(\Theta(v/\kappa)\) 在卷积支撑上恒为 1；物理尺度 R |
| 导数 | 任意预选有限 target/source 阶数、固定源曲线法向延拓的有限阶；至多一次物理实控制导数，允许与前述导数混合 |
| 组合 | N 和各接口阶数在 R 之前固定；不对 N、窗长、角度集合大小或全部导数阶数同时一致 |

门区分离给 \(A_+S(t)A_-=0\) 于 \(t<d_0\)，因此低端时间 cutoff
不删到达。中间精确 S 保留指定门区之间窗内全部 geometric、strictly
diffractive、mixed 和短边重复访问；没有删除半轴边界 \(s_i=0\)。
四前沿的含义是这些 microlocalized blocks 内的完整过渡，而不是
声明任意 A 都是全方向恒等分解；选用的 A 必须确实覆盖所需方向。

## 3. 核心谱域计算和有限组合：通过的部分

T:263–302 的内部证明成立。写 \(h(\eta)=\int\rho(t)e^{i\eta t}dt\)，则

\[
m_\kappa(\sigma)=\frac{h(\kappa+\sigma)-h(\kappa-\sigma)}{2i\sigma}.
\]

\(\rho\) 光滑且支撑严格离开时间零，h 及其固定阶导数快速衰减。
\(\sigma\le\kappa/2\) 用均值公式处理，零谱处不产生 \(1/\sigma\) 伪奇性；
中带为 \(O(\kappa^{-1})\)；\(\sigma\ge2\kappa\) 为任意高阶衰减。
因此确有

\[
\|M_\kappa\|_{D_s\to D_{s+r}}\le C_{s,r}\kappa^{r-1}\quad(r\ge0).
\]

保留 \(\Pi_\kappa=\zeta(\sqrt P/\kappa)\) 整带后，off-band 乘子在任意
两个固定域指数之间均为 \(O(\kappa^{-A})\)，特别是
\(D_{-J}\to D_{J+2}\)。两侧 microlocalizers 不需与 P 或 \(\Pi\) 交换。
T=Tband+E 是精确代数分解；没有将 band 替换成 FHH 首符号。
M 的积分在 \(L^2\) 算子意义存在，因为 \(\|S(t)\|\le t\) 且窗长固定。
这里没有调用 limiting absorption 或全 resolvent 正则性。

T:304–320 的 A 界，在其**光滑倍化图、保持 odd 子空间**的解释下有效。
核的 Schur 界为 \(C_L\kappa^2(1+\kappa|q-q'|)^{-L}\)，交换坐标导数
只对光滑振幅/截断求导，给各 \(H^s\) 的统一界。锥外的局部椭圆图范数、
对偶及插值再给 \(D_s\to D_s\)。这些论证不许可将物理半图上非零迹的
函数直接称为倍化图上的光滑 odd 函数；该区别正是第 5 节的问题。

**一般接口的说明。** T:321–322 声称任意光滑门区 d 阶算子都映
\(D_s\to D_{s-d}\)，在跨 Dirichlet seam 且不保持 odd 的情形下过强。
例如 \(\partial_n\) 将一个光滑 odd、近 seam 等于 n 的函数变成非零迹函数，
并不映 \(D_2\to D_1\)。实际偶截断的交换子保持 odd，可以用原来的链。

这不必成为 (13) 的新承重缺口：其**原结论**可直接独立补全。
同一个谱分带证明事实上给所有固定 \(s,t\in\mathbb R\)

\[
\|T_i\|_{D_s\to D_t}\le C_{s,t}\kappa^{t-s-1},                 \tag{A}
\]

包括负增益；低谱通过增加快速衰减 reserve 处理。光滑门区 d 阶
接口只需真正成立的 \(C_i:D_{d_i}\to L^2\)，该界由锥外局部正则性得到。
依次用第一块 \(D_s\to D_{d_1}\)，中间块 \(L^2\to D_{d_i}\)，最后块
\(L^2\to D_{s+r}\)，总指数为

\[
(d_1-s-1)+\sum_{i=2}^{N-1}(d_i-1)+(s+r-1)
=r+\sum_i d_i-N.
\]

N=1 直接用 (A)。因此一阶接口的 \(r-1\) 指数成立，而不必偷用错误的
通用高阶边界域映射。任意一块 E 可选择任意输入/输出域和任意衰减，
吸收上述有限损失；相应 remainder 结论也保留。此补全没有证明
完整 M 图能写成这种**固定有限**组合，更没有给 N 增长的常数。

## 4. 实际腿的估计、物理导数和缩放

T:340–381 完整保留距离。令 \(r=|y-Q|\)、\(v=r/\kappa\)，则自由腿变换为

\[
g_\kappa=e^{i\kappa r}(2\pi)^{-1}\int_0^\infty
e^{i\kappa^2 w}w^{-1/2}(2v+w)^{-1/2}\psi(v+w)\,dw.
\]

v 留在固定正紧区间。分于 \(w=\kappa^{-2}\)，小段直接积分，大段一次
分部积分，给振幅及所有预选 v 导数 \(O(\kappa^{-1})\)。移动下端已被
变数替换处理，未冻结波前。没有将 r 改成平面相位，Fresnel 曲率完整保留。

固定 q 导数每次至多耗 \(\kappa\)；物理中心坐标以及一次控制变化对
\(\kappa r\) 的导数有界，因为像点速度是 \(O(\kappa^{-1})\)。固定高阶
中心导数与它的一阶控制混合也不增加幂损失。一个一阶 C 使
\(g_\kappa=O(\kappa^{-1})\) 成为固定门区上的 \(L^2\) 有界源。
此 \(L^2\) 结论 (22) 不要求原始 H 属于 \(D_1\)。双线性而非 Hermitian
配对用 \(\overline{H_+}\) 作 Hilbert 测试向量，故

\[
|K_R|\le\|H_+\|_2\|T_\kappa\|_{2\to2}\|H_-\|_2
\le C\kappa^{-1}.
\]

中心变量导数作用到相应腿；控制导数是两腿导数之和。共同材料平移
使本局部 P、rho、A 真正不依赖 lambda，并非从参数一致有界推出可微。
法向导数依固定光滑延拓展开，切向导数还须对法向系数求导；稿件保留了这些项。

T:471–485 的两个二维缩放检查一致：标量 Green 核的 dilation factor
为 1，两交换子各给 \(\kappa^{-2}\)，两面积各给 \(\kappa^2\)，相消。
物理 \(L^2\) 中两源各 \(O(\kappa^{-1})\)，长度 \(O(\kappa)\) 的固定物理
频率时间变换为 \(O(\kappa)\)，配对仍是 \(\kappa^{-1}\)。没有漏面积因子。
恢复任意**预先固定** k,d 的旋转缩放只带固定常数，不改变入射系数或量词。

T:401–420 的自由尾计算在原物理半图的 \(C^h\) 核范数中正确。
完整 Abel 变换为 \((i/4)H_0^{(1)}(\kappa r)\)；去掉 psi 后的余振幅在
波前邻域为零，无穷远为 \(u^{-1}\)，反复分部积分给任意衰减并保留
全部预选源/门区导数。这确实支付二维自由尾，而不是使用奇维 Huygens。
它给源球 \(H^{-J}\to L^2\) 以及物理半图普通局部 \(H^s\) 的任意衰减；
转成原始 Dirichlet \(D_s\) 的最后一步须补第 5 节的条件。

## 5. 承重发现：跨 seam 的原始源域与实际接合

**G1：T:55–58 允许跨 seam，T:117–124 允许单条像腿，而
T:392–399 的 (23) 及 T:247–250、422–428 的原始尾域声明没有相应的
Dirichlet compatibility 假设。按这些文字，它们不能同时成立。**

在远离任意锥点的直边片取坐标 \((a,n)\)，物理流体是 \(n>0\)，倍化
involution 为 \(n\mapsto-n\)。取一个实际直接自由腿，像点 Q 在距门区
可比 \(\kappa\) 处。其变换 \(g_\kappa(a,n,Q)\) 一般在 \(n=0\) 非零。
这可直接由 (19) 的端点首项确认：在固定正紧 v 区间内，
\(a_\kappa(v)=e^{i\pi/4}(8\pi v)^{-1/2}\kappa^{-1}+O(\kappa^{-3})\)；
系数来自 \(\int_0^\infty e^{i\kappa^2w}w^{-1/2}dw
=e^{i\pi/4}\sqrt\pi/\kappa\) 的 Abel 值。因此大 \(\kappa\) 时可取非零迹点。

在足够窄的门区一点附近选 \(\chi=n^2\)，外乘光滑偶 bump，保持 \(0\le\chi\le1\)，
令 chi 在所有锥邻域恒为 0；取 eta、eta0 为该点附近等于 1 的光滑偶
截断。这满足稿件的“光滑、锥附近常数”和 equivariance 要求。
在该 seam 点，

\[
[P,\chi]g_\kappa=-2g_\kappa-4n\partial_n g_\kappa,\qquad
(C g_\kappa)|_{n=0}=-2g_\kappa|_{n=0}\ne0.
\]

因此 \(H_-=Cg_\kappa\notin D_1=H_0^1(\Omega)\)。这已反驳 (23) 的
j=1 通用声明，而不是常数是否统一的问题。其 \((H_-,-H_-)/\sqrt2\)
奇延拓是合法 odd \(L^2\) 元素，但在 seam 有跳跃，不是光滑倍化函数。
此例甚至使 \(\chi g_\kappa\) 本身零迹，因此不能靠“χv 必须零迹”
这一个补充来恢复 H 的全部高阶域断言。

对自由尾 \(e_\kappa=\Phi_\kappa-g_\kappa\)，同样有
\((Ce_\kappa)|_{n=0}=-2e_\kappa|_{n=0}\)。尾虽任意小，却一般不精确为零；
在 plateau 外扰动允许的 psi 也不强制此迹为零。任意衰减的非零迹
仍不属于 \(D_1\)。故不能从“核所有半图导数任意小”直接推出原始
source-ball tail map 到任意 \(D_s\)。

这项发现**不反驳 (9)**：其证明只使用 (22)、(10) 的 L2 情形。
固定 \(\kappa\) 下的时间分布配对也可在 L2 和已存在的 A 平滑化后定义，
不必使用原始 H 的全部高阶 D 域。它反驳的是整件所广告的原始源域
包，不能因该包对某一标量估计暂时多余便把全文记成无缺口。

两种准确修复方向可以供作者选择，本文未修改或替换作者结论：

1. 若要保留**原始**外腿到任意 \(D_s\) 的声明，应在跨 seam 门区明确
   组织完整、匹配的 Dirichlet 镜像和、偶 cutoffs 及其真实反射词。
   例如在单个平直边片，局部入射/反射对是
   \(S_0(s,y,Q)-S_0(s,y,\mathcal RQ)\)。其频率变换是光滑 odd 函数，
   偶交换子保留该性质。必须说明实际分解确实给出这些配对、相同时间
   profiles 与符号，不能仅把每条非零迹腿标成“odd lift”。
2. 若只需目前已经带 A 的点核，可将高阶源/尾域结论写给
   \(A_-H_-\) 与 \(A_+^tH_+\)。固定紧频符号给
   \(A_\kappa:L^2\to D_j\) 的 \(O(\kappa^j)\) 界，故当前的 L2 源界
   与任意衰减尾界立即足够。这保持 (7)–(9) 的核、全部时间窗和前沿，
   但必须明确说明域结论的对象已经是**门区滤波后的源**，不能冒称
   原始 H 满足现有 (23)。

**实际接合必须随 G1 核对。** T:127–132 的 Duhamel 恒等式在真正
source-free 且满足相应空间边界条件的图上正确。单条像源的正确符号
不自动使它满足整张局部 Dirichlet 边界。若跨 seam 的 chi 不为零，
自由波 v 非零迹，则在倍化坐标中

\[
v_o(a,n)=\operatorname{sgn}(n)v(a,|n|)/\sqrt2
\]

带跳跃；在波算子作用下出现与 \(v|_{n=0}\delta'(n)\) 成比例的 seam
源。仅写 \(S*[P,\chi]v\) 没有包含该项。只在单侧内部图上验证自由波
方程，不能消去它。需要完整镜像抵消、合适零边界截断或明确边界 lift。

所以目前已证明的是**以 (5) 指定体源强迫的精确 retarded term**，
不是一个凭空选的谱乘子；但把允许的全部 seam-crossing 单腿都称作
实际传播分解的精确源项，证据还不充分。没有据此另行要求作者完成
整个 Green 核或全图 partition；所缺的是这个局部源项自己的边界识别。
如果作者的“actual legs”本来就隐含完整光滑 odd 镜像和，应把它写成
明确假设并从实际源分解导出；当前 (5) 的单腿定义没有给出该证明。

## 6. 完整 Cauchy 演化、有限传播与局部/全图区分

该稿没有使用错误的 sine 半群乘法。每次 S 卷积是零初值、给定
体力的 retarded Duhamel 解；其速度为相应 cosine 卷积。初始点源的
完整脉冲响应及时间内部的演化保留在精确 S 中，未只抽取一个位移首项。
(13) 是时间变换块的组合估计，不是声称 \(S(t_1+t_2)=S(t_1)S(t_2)\)。
尚未提供的整图 Cauchy partition 也不因此被暗中支付。

T:433–451 的分布卷积可按固定 R 的多项式频率增长及时间 mollifier
定义，避免直接相乘 wavefront distributions；如上所述，使用 L2 和
固定 A 已足够。Theta 在完整卷积支撑上等于 1，频率变换确给 (25)。
将 psi 插在定义中的体源上不等于声称 \(\chi\psi v\) 的波算子只有空间
交换子：后者另有时间导数项；稿件定义的是时间加权 Duhamel 项，
其与完整外腿之差由自由尾计算处理。没有发现这里漏掉所定义对象的项。

T:496–521 的 form-energy 证明给 Friedrichs 方程有限传播及局部唯一性。
它在闭 Dirichlet form 内进行，没有删除 conic flux 或另选非能量枝。
若实际图与模型在两门区整个 \(T_2\) 因果邻域一致，精确 sine 核的该块
相等。给定 M 几何的其他 macro-nodes 距离 \(c\kappa\)，固定 T2 下可用
此比较；无限模型的不同分量不与绕远端可连通的实际域混为一谈。
比较的是**完整 T**，非两个几何各自的非局部 \(\Pi_\kappa\)、band 或 E。
也不是两个完整 resolvent 相等。

同一面板共同平移确实固定了该局部算子。全图材料过渡区仍变化，
不能由局部 \(P'=0\) 推出宏观 \(E'_R=0\)，更不能省掉完整逆的两侧因子。
本文的 seam 问题不改变上述有限传播比较，但局部相等不会替外腿补出
漏写的 Dirichlet 配对。

## 7. 三篇主文献的实际读取和适用性

公开 arXiv 版本页重新核对：FHH v1、BW v2、FW v3 为页面列出的最新版本。
数学核查使用本项目已保存的**精确版本正文**，不是摘要或搜索命中。

| 保存原件：均在 workers/max/downloads/ | PDF SHA256 | text SHA256 |
|---|---|---|
| 1505.01043v1 | 3b9cbba57586751ed2f8da7628d275d508f3766c026573e207115e00b76b5423 | bb84e3e6982ded04480166eed3092255c402bbeba340dfe2fedb508d6310afa7 |
| 1209.4883v2 | 8ea27c1a94569de34f6f08c24e28cea8360307bfc89367114b1ddae72a16ca3b | b5daa13dd4dcfb4acd583bdcf5f6d834e8ee06b21d29ee3d1850aef5427f965a |
| 1411.6913v3 | b2b64ca9c8832599bf665a917bbb651bc9e7ad7a4279697f6e70baef0a9503d7 | 99e15778733f836ecbb5fc8a39e6563717c5fc2c3bd1c2a057c8e5a4e063ef7a |

读取范围以这些 .txt 的行号计，不声称整篇通读：

* **[FHH 1505.01043v1](https://arxiv.org/abs/1505.01043v1)：**
  1–390，包括完整定义、Theorems 0.3/0.4/0.7；1740–2055，完整 §4、
  Proposition 4.1 及末尾 (4.14)–(4.16)。核对了中点半波分解、两个
  \(s_i\ge0\)、三个内部驻相变量的消去、Hessian 行列式及 signature、
  三段联合长度相位和全部四 Lagrangian。它是固定几何、固定参考路径
  附近的 microlocal 陈述，带 smooth errors；不给当前长外腿族这些
  smooth errors 的统一域范数。sine 与 half-wave 的阶数相差一，波迹
  阶数也不能作点核界。当前谱证明没有调用这些未付常数。
* **[BW 1209.4883v2](https://arxiv.org/abs/1209.4883v2)：**
  118–135、235–350、620–907；Definition 1、完整 Remark 1、
  Assumptions 1–3、Lemmas 3–5 和 Lemma 5 全部证明另逐段核对。
  它控制的是完整 Cauchy 能量尺度 \(E_s=D_s\oplus D_{s-1}\)，在
  固定几何逃逸与 cone-flowout 假设下给晚时局部增益。geometric 指
  link 上长度 pi 的 continuation，可只是局部极限。三锥禁令在
  Lemma 4 和 Lemma 5 删除中间 G 的具体步骤进入。当前右角连接器的
  左侧 link 长 pi、重复端点链仍使该调用失败；本稿没有引用它证明
  (9)–(13)。BW 不是这里尚缺的全图晚时定理。
* **[FW 1411.6913v3](https://arxiv.org/abs/1411.6913v3)：**
  361–405、1330–1485、2190–2510；完整 Theorem 3.5、§4.1 的
  路径与 microlocalization 定义、Lemma 6.1 全文及证明/相邻组合步骤。
  Theorem 3.5 要求 strict diffraction；Lemma 6.1 继承该路径条件及
  nonconjugacy，使用 link scattering kernel 与 cone Jacobi 输运。
  正文的 point-kernel 陈述、half-density 和模 smooth-error 范围
  均不同于一个几何前沿交会处的统一全核估计。当前稿没有将其 trace
  公式、strict 系数或不定 smooth error 当作当前点核界。

三条 external_refs 均实际属于“方法/范围比较”，不是当前 (9)–(13)
的 black-box 前提；其 metadata 的这种角色标注正确。已读文献不成为
原生事实，作者 read ledger 或本审读也不替代 gate。

## 8. 增长窗反检验及第一未付消费者

T:544–562 的反检验正确且范围适当。对非零非负
\(\rho_0\in C_c^\infty((1,2))\)、\(\rho_T(t)=\rho_0(t/T)\)，在
\(\sigma=\kappa\) 有

\[
m_{\kappa,T}(\kappa)
=\frac{T h_0(2\kappa T)-T h_0(0)}{2i\kappa},\qquad
|m_{\kappa,T}(\kappa)|\sim\frac{T}{2\kappa}\int\rho_0.
\]

取 \(T=\kappa\) 得非消失常数量级。Euclidean 空间上频率支撑趋于
\(|\xi|=\kappa\) 薄环的归一化 L2 波包可逼近此乘子值。
它们没有固定空间门区支撑。因而该检验否定的是仅凭非负自伴性
就把**无空间限制**的增长窗算子继续估成 \(O(\kappa^{-1})\)，
并未否定带 A 的增长窗、实际点源配对、完整 M 返回趋零或原题唯一性。

当前完整文本首先须修复第 5 节的源域和边界接合。修复之后，C3 的
第一个**全图**未付消费者仍是宏观物理时间 \(O(R)\) 及以后所有访问的
统一有限增益/晚时构造，包含实际 right-angle geometric chains、
任意短边重复、两个 Euclidean ends 的完整自由尾和一次材料导数。
在宏观频率 \(K=R\) 下需真正得到例如

\[
E_R:D_{-J,c}\to D_{J+2,c},\quad\|E_R\|\le C_{A,J}K^{-A},
\]
\[
E'_{R,j}:D_{-J,c}\to D_{J+2,c},\quad
\|E'_{R,j}\|\le C_{A,J}R^{-1}K^{-A}.
\]

局部 off-band \(E_\kappa\) 不是这些误差。接下来仍须证明误差足够小
才取 Neumann inverse，建立所需同阶多项式完整 resolvent 界，并按
合法域链插入 \(P'_j:D_{s+2}\to D_s\)。不能将裸 resolvent 声称任意平滑，
也不能把固定 N 的 (13) 沿 \(N\sim\kappa\) 无常数控制地迭代。

只有完整 central **scattered** kernel 的全盒界付清，才进入完整
源圆 Green pairings、相容 \(H^{1/2}\times H^{-1/2}\) outgoing 数据、
\(W_a\to C^1_\lambda Y\) 及解析输出消费者。regular entire controls
和原 plane 不因局部解 Helmholtz 就属于 \(W_a\)。实际 M rank、原
plane 照射、正厚度、中央连通端口与两个完整光滑障碍的联合闭合分别保留。
不同两臂几何的 7408 或 C2 新接受结果不替当前图支付这些箭头。

## 9. 进展判断与非承重修订

按 assessing-genuine-mathematical-progress 的新机制、关键引理降低和
历史障碍比较，本轮 C3 路线评为 **modest but real progress**，证据等级
仍是作者/审读建议。能量配对将旧的两个驻相宽度
\(R^{1/4},\sqrt R\) 及弱方向覆盖全簇的问题，从本固定窗**L2 点核上界**
中消去了；没有把外腿无曲率化，也没有遗漏两半轴的边界。
这比重复首符号 Hessian 归一化是实质进展。

它没有解决旧的 no-three-cone 失败，也没有把宏观重复访问与全逆问题
降低成已付的固定有限组合。源域兼容的修补应先完成；“文件很长”、
“内部步骤很多”和“作者标 solved”均不是额外进展。作者的
“substantial local result”可以描述核心候选的局部意义，却不能作为
整个 C3 实际反馈已大幅闭合的独立判断。

除 G1/局部实际接合外，未发现新的承重计算错误。建议的非承重修订：

* 将“所有光滑门区算子映 \(D_s\to D_{s-d}\)”限定为适当保持 odd 的
  算子，或直接采用第 3 节的完整 L2 接口证明；(13) 不需缩小量词。
* “全部四前沿”写明是指定完整 microlocal 过渡块的全部前沿；
  任意 A 本身并不自动组成全方向 partition。
* 每处 E 明标 local off-band 或 macro late error，避免同字母造成
  域界/时标替换；原报告大部分地方已经区分正确。
* 引用账本可附上本节记录的精确 PDF/text 路径与哈希；原报告只给
  downloads 目录及所读段落，不宜说已有逐篇完整哈希表。

保留 C093–C095 的正面纪律：同一实际完整源、有限实物理控制、全部
反复散射的真实 inverse、最后在同一有限尺度联合闭合。这里没有用
自选密度替代该机制，也没有用一个局部估计抹去 R001–R017 的准确
特殊类成果。二维 Hankel 常数、\(r^{-1/2}\) 辐射、非零自由时间尾、
源圆与连通拓扑均未以三维结论替代。

本任务到此自然结束。没有 actor/worker 派发、fact_submit、作者稿或
主控/共享存储修改、数学计算、模型/账号/Goal 变更或外部发布/消息。
唯一交付为本审读；公开网页访问仅用于核对三篇主文献的版本。
