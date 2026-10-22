**U2：C126–C130 原始结论恢复与一般 N 的原源消费者**

2026-10-22 UTC／香港；existing native sub55，同一 U2/N 份额；execution_backend: PHAROS。
任务：[helper_u_n_c126_c130_source_reuse.md](../../tasks/launch-20261021/helper_u_n_c126_c130_source_reuse.md)。
本卡为 SOURCE_READING / ADVICE_ONLY，没有新增事实或独立接受。

**五轮的具体最终结论已从原件恢复。** C127 的实际非线性响应、C128 的实际球面源／有限下降及完整横向阵列、C130 的严格有限增长证书，均保留其原审支持；C126 与 C129 的本轮新增内容按原最终记录保持 AUTHOR_RESEARCH。这些结果不能统一写成“失败”或“未验证所以无效”。本次只选一份原始承重审查全文深读：C128 最终 S/F 对象的 R1 INITIAL_REPORT，全 304 行。没有再读其他原证明或原审查正文。

恢复后有一个确实适用于当前单体的正面输入：C127 的同一原单位平面波、全出射非线性实壁响应定理适用于每个实际 CB 内体；它不要求球形、解析壁或简单谱。但它没有给原内体响应的绝对预算或匹配所需的带符号控制。C128 的原源约束则明确区分“完整远场残差的伴随密度”和“两个完整壁源之差”。当前精确匹配对的前者为零，后者可以是非零的完整非辐射壳源。因此本轮没有找到可以直接支付 C137 严格乘积、或消去 a29 完整反作用的新现成输入。

**版本身份先于结论。**

唯一仓库为本项目 materials/rethlas-history-20261021/repository.git。下面 P 表示原前缀：

    research/SPRINT-10D-20260905/A01/independent_relay_001/

| 编号 | 原独立 archive 的固定提交 | 原件根目录（接 P） |
|---|---|---|
| C126 | ec49becfbe138541919e085ee870964d8641fa9c | continuation_126/CB_NEXT_04/ |
| C127 | 821773b2f62ab669a6ceef19759acc3b1618e1f9 | continuation_127/CB_NEXT_05/ |
| C128 | b745d6a2764287594f39b27269f88a81f9a5359c | continuation_128/CB_7H_01/ |
| C129 | 718402648a8f694b6d74fa066d781e70dd68c4e0 | continuation_129/CB_POST_7H_01/ |
| C130 | 6d93e0f5a22051432b1ac384f28a59fb5c9376a3 | continuation_130/CB_PHASE_CERT_01/ |

由 INDEXED_SOURCE_PATHS 定位的 19 个 RESULT／SCOPE／最终资格文件，在四个实际索引提交 585f9a5833e54d46ec0b26d99788e9ea6968b0bf、5afeef3da02a27edf671e3b35f90083fd504ec03、7de56cf2d0482149f1139a88f9949354986068aa、af05cc64474ebc4e0a525ae85db6e1d1f601ebb9 上逐一解析 Git blob，76 个对象定位均已核对；每条路径的四个 blob 相同。随后又逐一与上表各轮原 archive 比较，19 条全部相同。此结论仅覆盖这些指定文件，不推定整个后继分支内容相同。

原摘要字节保存自 5afeef3；补读的 C127 candidate002 S、C128 S／补充／R1 审查及绑定、C130 reviewed S 均绑定到各自上表 archive。C130 最终 STATEMENT 与 review_packet002/STATEMENT 逐字节相同。C127 candidate002 S 的 SHA256 与最终 RESULT 指定值相符，不能用早期 candidate001 或相邻 C131 的阅读代替。

**C126／T031：修正了实际源工作项，尚未获得物理临界点。**

[根 RESULT][126R]、STATEMENT_SCOPE、T031 RESULT 与 FINAL_SCOPE_AND_CLOSURE 都已全文读。其准确研究子类是光滑、严格分离的嵌套 CB 两体，完整壳连通；固定原 \(k,d,p=e^{ikd\cdot x}\)，系数一，保留完整出射 DtN。它没有把一般接触、非嵌套或隐藏流体化归于此。

最初自由边界作用量遗漏内源工作，被明确否定；修正版加入同一 \(p\) 驱动的实际内障碍响应。完整场驻定及两侧**复形状驻定**若成立，可借一个实际内法导非零片和整个壳 PDE 识别物理匹配对。只有标量值、一个实部、任意壳系数或自由密度均不够。

最终诊断保留：
\[
J_{\rm field\ critical}=\tfrac12\bigl(F_1(-d)-F_2(-d)\bigr).
\]
完整共振壳纤维的双线性能量为零；该标量不能选出实际源系数。假设已有匹配场时，缩放保持零作用值，却一般改变两整壁源方程，除非缩放为 \(+1\) 或 \(-1\)。完整场变化使任一固定实投影的二阶符号不定；直接最小化失效，并未排除不定鞍点。谱乘子修补仍欠同一个复场的完整壁乘积与两侧实际源平方一致。

这批新内容只有作者推导及 lead 重建，无独立审查、无服务提交。原 T030 接受保持原范围，不向 T031 转授。第一未付前提是存在非零完整壳场与正分离、非对角合法几何，满足全部实际原 \(p\) 的两壁 Cauchy／平方源方程。薄对角小值仅是旧校准，不是近根。对当前 N，它给的是条件系统及反检验，没有独立上预算；不存在一个已证正性可以直接调用。

**C127／T032：完整实际非线性响应成功；匹配效率未付。**

[最终 candidate002 陈述][127S]对每个 CB 单体 \(D\) 的实际
\(q=\partial_{\nu_D}U_D[p]\)、完整出射 \(\Lambda_D,E_D\) 成立。材料、整个边界、自身整个外域三者均连通；没有额外解析性、凸性、尺寸或谱简单假设。存在支撑紧含于 \(q\ne0\) 片的实 \(a,\phi\)，\(|\nabla_\Gamma\phi|>0\)，使
\[
J=\operatorname{Im}(\bar q\nabla_\Gamma q),\quad
e=\nabla_\Gamma\phi/|\nabla_\Gamma\phi|,\quad
r=\operatorname{div}_\Gamma
 [a^2|\nabla_\Gamma\phi|^{-1}(I-e\otimes e)J]\not\equiv0.
\]
取
\[
h_N=a\cos(N\phi),\quad
g_N=Hh_N^2+2h_N\operatorname{Re}\frac{\Lambda_D(qh_N)}q,\quad
W_N=-E_D[qh_N],
\]
\[
m_N=\|W_N^\infty\|_{Y_\sigma}>0,\quad
t_N=\sqrt{Nm_N},\quad\varepsilon_N=m_N,\quad
\rho_N=t_Nh_N+\tfrac12t_N^2g_N.
\]
\(m_N\) 超代数衰减，但不声称单调。单个真实法向图产生合法 \(D_N\)，所有固定 \(C^m\) 几何半范数趋零、拓扑保持，并且完整实际远场满足
\[
\frac{F_{D_N}-F_D}{\varepsilon_N}
 \longrightarrow \frac i4\,T_D[r/\bar q]\ne0
 \quad\text{于完整复观察范数 }Y_\sigma .
\]
这里 \(T_D\) 是 \(E_D\) 的 FF4 远场映射，非 a29 的壁源分布。归一的是响应增量，物理入射系数始终为一。极限在精确的光滑实一阶形变像之外；没有关于该像闭包、实逆或匹配能力的结论。

严格分离、连通壳的固定外观察体 \(B\) 版本使用更强的 \(X\) 范数，包含整面 \(B\) 的流体 collar 复邻域，并**重新以此 \(X\) 定义 \(m_N\)**。它确实控制整壁值和同法向导数。实际基线关系
\(\partial_{\nu_B}U_A=q_B+\Lambda_B f,\ f=U_A|_{\partial B}\)
保留；若 \(B\) 也按同尺度移动，额外的一阶项
\(h_B(q_B+\Lambda_Bf)\) 不在固定观察定理内。

原最终记录支持 candidate002 的两份独立非作者全文重建与各自补充；本轮读最终裁决和原 S，未另读这两份报告。candidate002 明确三项全局连通性、撤去单调衰减读法并纠正 Helmholtz 记号；后续源符号／共轭返回应用仍是 AUTHOR_RESEARCH。完整非线性余项与真实几何不是形式二阶喷流。另一方面，归一强几何代价发散；未得目标对齐、负实际残差方向或可累计预算。

**实际消费者：** 当前每个 CB 内体 \(B_j\) 满足单体定理前件，所以这一成功工具可以原样保留。固定外壁版本还须保留其完整连通壳及强观察前件。在同数据基点，该定理描述离开基点的真实非零响应；不与基点的同数据假设矛盾，也不约束原始 \(\|U_{B_j}[p]\|\)。不能把“有一种真实非线性方向”升级成“原匹配源必须满足严格预算”。

**C128／T033：实际源限制、球面有限下降、完整阵列及其真实成本。**

[最终 S][128S]及[原源补充][128Sup]都已全文读；最终原记录的证据是四份全对象独立非作者审查。此次仅 R1 原审正文全文深读并核对其输入、报告和实际完成关闭返回；另外三份正文未读。没有服务或形式化接受。S4、后续 source-angle、S5 相位割流不在这四份审查对象内。

三个球面结论的精确范围为：
\[
\int_{\partial B_R}\left(\tfrac12-t^2\right)
   \operatorname{Im}[q(t)q(-t)]\,dS<0,\qquad t=d\cdot\nu,\ R>0 .
\]
这里 \(q\) 是球对原单位平面的完整实际法导，允许全部法导零点，没有例外半径。若
\(g=\overline{F_{D_1}-F_{D_2}}\) 来自任意两个固定光滑紧壁物理问题，接收球上 \(a\) 是测试入射
\(H_g(x)=\int g(\theta)e^{-ik\theta\cdot x}\,d\theta\)
的完整零壁响应法导，则
\[
 \operatorname{Re}(qa)=0\text{ 于整个接收球}\ \Longrightarrow\ g=0 .
\]
Herglotz 场是伴随测试，不是新增物理入射控制；结论不扩大到任意自由 \(L^2\) 密度。于是一个成员为整球、实际残差非零的不同 CB 对，有任意小的合法实整壁变形使完整远场差平方严格下降，并保持不同性。这是**真实有限物理下降**，不是只有公式；没有统一效率、连续可迭代范围或对零残差的排除。

另一组 F 结论保留原单位平面下全部旧／新增壁和全模反馈。对固定两背景，在
\(x=-R_{\rm rem}d+z,\ |z|<A\sqrt{R_{\rm rem}},\ z\perp d\)
布置网格距 \(h\)、正球半径 \(b=\sigma h^2\) 的共同阵列。先固定 \(R_{\rm rem}\)，再选同一个足够小的 \(h(R_{\rm rem})\) 处理两背景，有
\[
F_{1,R}-F_{2,R}\to\alpha(F_1-F_2),\quad
\alpha=\frac{1+i\gamma e^{i\varphi}}{1+i\gamma},\quad
\gamma=\frac{2\pi\sigma}{k},\quad\varphi=\frac{kA^2}{2}.
\]
\(\sigma=k/(2\pi), A^2=\pi/k\) 给 \(\alpha=0\)。每个有限成员是真实正半径全散射实现；材料通常不连通，支撑逃逸、半径与 reach 退化，且没有任何有限成员被证明精确同数据。

同一实现的完整个体辐射在该选择下满足
\(\|F_{j,R}\|_2^2\sim16\pi^4R_{\rm rem}/k\)。
令 \({\rm area}_R=\pi A^2R_{\rm rem}\)，实际新增壁法导 \(q_{j,R}\) 满足
\[
 \frac{e^{ikR_{\rm rem}}}{{\rm area}_R}
       \sum_{\rm new}\int q_{j,R}\,dS
 \to \frac{4\pi\sigma}{1+i\gamma},\qquad
 \liminf\frac{\sum_{\rm new}\int|q_{j,R}|\,dS}{{\rm area}_R}
 \ge\frac{4\pi\sigma}{\sqrt{1+\gamma^2}}>0 .
\]
这是实际**个体**原壁源质量预算；不是成对有符号源差的下界，也不是最小残差表示成本。旧屏蔽／零下确界覆盖仍归原 phase037；此次不重计或复演它。

**本次唯一深读模块：C128 原 R1 审查的原源机制。**

[INITIAL_REPORT][128R1] L1–304 分两段全部读完；其 SHA256 为
817937a5a75ca64421989c3cb9490f45f61e3e0cd91c27ec8cb55c95bc8dab08，
与 INITIAL_BINDING 及 FINAL_REVIEW_BINDING 一致。所选的理由是它同时重建了两个真实原源输入，而不只给结果标签。此次没有打开它背后的六份 PROOF 或三份 DEP 正文，不能把 R1 的原阅读转记为 sub55 的原证明阅读。

其第 4 节从全部实际壁源取得，而非任意密度预设：
\[
M=\sum_{j=1}^2\int_{\Gamma_j}|q_j|\,dS,\quad K=kL,\qquad
\|g_\ell\|_{\ell^2_m}
 \le4\pi M e^{K^2/6}\sqrt{\frac{2\ell+1}{4\pi}}\,
                  \frac{K^\ell}{(2\ell+1)!!}.
\]
完整接收球乘子再给伴随法导的双阶乘衰减；逐个真实方位阶的整函数增长阶至多 \(1/2\)。实际球源 \(q\) 的增长阶为 \(1\)，反射差 \(q^*-q(-t)\) 的阶至多 \(1/3\)。未除去共同零点的消元迫使 \(qq_-=q^*q_-^*\)，与完整有符号球矩矛盾。这是具体的物理紧源限制和整函数机制，不是“任意模式无解”。

**其 N 接口的第一断点明确在对象上：** 精确匹配时 \(g=0\)，上述结论完全相容；一般 N 的完整壳源
\(T_{B_j}-T_{D_j}=L_kw_j\)
仍可非零。S2 没有把有零辐射的源判为零。另 \(M\) 是这副实际两体的原法导总变差，有限性不等于关于未知 \(B_j\) 的统一控制；\(L\) 的共同限域也不会自动控制 \(M\)。因此这个衰减式既不是 C137 的完整源分离泛函，也没有支付 \(\varepsilon_{\rm src}A_*<1\)。

其第 8 节则把 F 的数学密度真正还原成物理原源：完整层表达在每个小球内部是齐次零迹解，已付 \(kb<\pi\) 使该辅助内解为零；完整跳跃于是给 \(q_{\rm new}=\tau_i/b\)。用全密度空间对**常数矩**的有界对偶配对，通过同一个正半径实现取得上面的带相位源矩，再用三角不等式得个体 \(L^1\) 下界。没有错误地从 \(H^{-1/2}\) 范数直接推 \(L^1\) 范数。

这一正面物理预算保留所有共同远材料源。它示范“小成对残差可伴随大个体响应”，但其几何没有固定支撑、CB 连通或精确同数据，不能拿来否定仅对当前精确匹配 CB 子类成立的估计，更不能充当 a29 的有效屏障实现。

**C129／T034：实际非球源结构已作作者推导，决定性符号当时未付。**

[两层最终 RESULT][129R]固定同一 J034/v1：取 \(y=kO^Tx,\ Oe_3=d\)，焦半距 \(2\)，prolate 层 \(\xi_1=5/4,\xi_2=3\)，半轴分别为
\((3/2,3/2,5/2)/k\) 与 \((4\sqrt2,4\sqrt2,6)/k\)。
两个材料、整边界、自身外域均连通且 ball-like；各用完整实际 \(e^{iy_3}\) 响应。原 T025 已排除此固定共焦族同数据，作为已有输入保留，非本轮新排除。

其新源结构链按原最终证据属于 AUTHOR_RESEARCH：实际伴随分子的阶 \(1\)、型 \(2\)，使球面 S2 所需的阶 \(\le1/2\) 不能直接转移；还重建焦段逆密度、检验物理加权法导的焦段分布支持，并将假设整壁驻定约到各自散射能量临界性。所剩分支未被排除。没有独立审查，不把相邻 C128 的四审转授。

完整有限法向图余项与强 \(C^{6,1/2}\) 几何、两体出射载荷、所有模态、reach／gap／不同性均被保留，方法继承 C090；这不等于有利收益已付。横向平移的全角式和四阶界
\(K_4=\int_{S^2}\theta_1^4|F_1F_2|\le3\|F_1\|_2\|F_2\|_2/8\)
仍留下完整交叉相位 \(\Theta\) 未定。高阶对角尾正性不决定低模／交叉头部的符号。**这个历史“未定”随后只在 C130 同一锚及同一路径上被严格正增长证书解决**，不应继续把那一个具体数值写成未知；一般有利形变、收益与强成本比较仍未解决。

**C130／T035：严格原响应增长证书成功，指定下降提案被否定。**

[最终 S][130S]与 review_packet002/S 字节相同，对上述同一固定物理锚、完整原单位平面及全部角模定义
\[
\Theta=\int_{S^2}\theta_1^2\operatorname{Re}(F_1\overline{F_2})\,d\theta,
\qquad K_4=\int_{S^2}\theta_1^4|F_1F_2|\,d\theta .
\]
完整包给严格有理包围
\[
352.45227393028919\le\Theta\le352.87763860232515,\quad
K_4<4938.75838113944177,
\]
特别 \(352<\Theta<353,\ K_4<4940\)。在归一坐标的真实刚性横移
\(D_1(\tau)=D_1+\tau e_1\)、固定 \(D_2\) 上，令
\(E_y=\|F_{1,\tau}-F_2\|_2^2/2,\ E_x=E_y/k^2\)，则
\[
 E_x(\tau)-E_x(0)\ge88\tau^2/k^2>0,\qquad0<\tau^2\le2/5 .
\]
物理位移为 \(\tau/k\)，并未改变原频率或入射系数。

\(|\tau|\le1\) 的完整路径合法；gap 至少
\((4\sqrt2-7/2)/k\)，两个完整壁的 normal-collar reach 为
\(9/(10k),16/(3k)\)，有固定不同性见证。原六图强范数中的累积法向速度成本至多
\(57078377648739|\tau|/k\)；真实图加速度是
\(-{\rm II}(e_{1,T},e_{1,T})\)，不是直法向图的零加速度。

原证据等级是 CERTIFIED_NUMERIC：两份独立非作者原生全链审查及精确计算重放，服务 NOT_SUBMITTED、形式化 NOT_FORMALIZED。本轮仅恢复最终 S／RESULT／资格说明，**未读这两份审查、未重放证书**。原全模尾、分母及两个普通输出接口已由原证书范围保留，不能称作有限模浮点结论。资格说明纠正的是物理积 \(g_nu\) 的实缩放不变性，非 \(g_n\) 单独不变；不改原证书。它严格排除这个锚上的指定小横移作为下降方向，不排除其他实形变或原题反例，亦不提供未知内体预算。

**与现有 C043、C137、a29 的准确对接。**

| 可靠已有消费者 | 已支付的实际内容 | 五轮原件是否支付当前新前提 |
|---|---|---|
| C043 phase031 | 同一共同球中的原零延拓场到系数一 \(p\) 的正距离下界；小绝对容量参考的独立完整正问题上预算与任意竞争体消费者 | C127 的增量小、C128 的局部缩放或成对残差小，均不是该原场的绝对 \(H^1\) 距离上界。C128 逃逸支撑更不能维持同一个正门槛。 |
| C043 phase032 | 递减内体趋零体积、正容量且补集连通的 \(K\)；原载荷全逆／强恢复；原壳质量上下控制、二值 mask、强梯度、两个不同非零完整源及离 \(K\) 的固定检测；无有界非零分量时才排除 | 这是已解的条件两源极限，不是缺少一个名称。五轮没有把当前任意未知内体送入该递减／强恢复类，也没有把已知外体控制转为内体控制；不能对调内外角色。 |
| C137 | 预定参考上 \(\ell_0(p)=1,\ \ell_0(G_0E_0)=0\) 对整个核成立；完整源变化和完整方程残差两项；同一受控几何中独立的**内障碍**原载荷响应界；最终 \(\varepsilon_{\rm src}A_*<1\) | C128 的球面伴随对象是 \(g=\overline{F_1-F_2}\)，其个体源质量常数依赖未知响应；C127 的响应方向和 C130 的单路径强成本均不支付这组严格输入。没有删除全壳核或背景后得到新结论。 |
| a29 已完成候选 | 同一正容量测度、两实内模态、混合梯度缺陷、完整环境反作用、原仿射载荷、节点屏障诊断及放大恢复残差；独立全读未见 gap 仍是 ADVICE | 其诊断不是原 CB 匹配序列。上述五轮既未实现也未排除它。C128 控制个体新壁源质量，不控制有符号壳源的 off-core 部分；C127 不给检测测试的恢复率。 |

具体保留 a29 的原有限 \(j\) 身份（这里只引用完成卡，未重做证明）：
\[
A_j a_j(v_j,\psi_j)=\langle T_{D_j},\psi_j\rangle
 \longrightarrow\langle T_A,\psi\rangle,\qquad
A_j=\|w_j\|_2,\ v_j=w_j/A_j .
\]
共同测度或正性不自动给 \(o(1/A_j)\) 恢复率；完整 \(T_A\ne0\) 不表示其在有限能量测试域上的限制非零。即使内响应先有界，也仍须处理有界支完整反作用和 off-core 源识别。五轮的原成功没有被降格，尚缺的这些具体前提也没有因此被补齐。

C131／T036 只作已完成相邻范围卡：其“合法目标非原则迫使两供体同数据”不是无条件移植不可能，更不证明 C126–C130 的旧模块。此次未打开 C131 原 S/P/review。C125、N_HISTORY_AUDIT 的指针未代替本次五个原件。

R019 的已审正面机制继续作为反压：辅助 entire 的 \(\delta+\)smooth 情形与纯 \(p\) 的完整分离材料构造分开；后者保留全部共同远材料源。它们不能当作当前 CB 精确内外对，也不能被任意源不可能性、删远源或只截中央壳的论证否定。本次不重读／重证／重放 R019，不通过缺少本项目 fact_id 否定其原可信度。

**已解部分、首未提供前提与去重决定。**

已解且应复用的是 C127 的真实全响应及固定整壁 Cauchy 工具、C128 的实际紧源球面限制／定性有限下降／完整有限阵列及原源成本、C130 的同锚严格正增长与完整几何范围。C126 的不充分选择条件、C129 向非球类转移的具体障碍也应保存。它们是不同层次的结果，不按终端是否解决归零。

当前所缺仍是：从**精确匹配 CB 子类的完整原单位载荷**取得独立的几何源控制，使检测完整非辐射源的测试合法且有足够预算；沿 C137 架构表现为其完整误差乘原内响应严格小于一，沿 a29 表现为实际放大恢复／完整反作用受到额外约束。五轮均未给这个前提。这里不把任意向量正性、被动性、源像距离或未知全逆重新命名成新输入。

**本次没有现成的非重复下一项 worker 输入，建议新增任务数为零。** 不再派“补矩阵正性／有限维／全核源范围”或重做 a29 紧性；不判断正在进行的 U1 有限 \(j\) 原源耦合结果。上述来源卡可直接供 main 继续筛选其真正的原源输入，无需为阅读恢复启动 gate。C127 的单体适用性已经明确，并不意味着应自动把它扩成另一轮未付成本的皱褶修正。

**实际 reader／行号／hash 账。**

下表相对路径均接前表对应原件根目录。FULL 指本人实际读取完整正文；19 个最终结论文件均在独立无截断输出中读齐。较早的巨大索引及合并上下文输出有截断，不计作任何原模块阅读。

| C | 本次完整原摘要／陈述／资格读取 |
|---|---|
| C126 | RESULT L1–17；STATEMENT_SCOPE L1–5；topology_T031/RESULT L1–39；FINAL_SCOPE_AND_CLOSURE L1–9。 |
| C127 | RESULT L1–33；STATEMENT_SCOPE L1–29；topology_T032/RESULT L1–46；FINAL_SCOPE_ADJUDICATION_003 L1–15；candidate002/STATEMENT L1–45。 |
| C128 | RESULT L1–43；topology_T033/RESULT L1–46；FINAL_SCOPE_UPDATE_001 L1–11；FINAL_METADATA_QUALIFICATION_001 L1–9；final_candidate002/STATEMENT L1–46、STATEMENT_SUPPLEMENT_001 L1–11、READ_ORDER_AND_SCOPE L1–9。 |
| C129 | RESULT L1–24；topology_T034/RESULT L1–42。没有承重最终新定理被采用，不补造 STATEMENT。 |
| C130 | RESULT L1–25；topology_T035/RESULT L1–20、STATEMENT L1–20；FINAL_SCOPE_QUALIFICATIONS_001 L1–9、002 L1–6。review_packet002 S 另作字节同一性核对，不重计阅读。 |
| 唯一深读 | C128 topology_T033/final_reviews/R1/INITIAL_REPORT L1–155、156–304；原 INITIAL_BINDING 全 168 逻辑行；REVIEW_COVERAGE 全 22 行；FINAL_REVIEW_BINDING 全 225 行；R1 normal-close 原返回全 5 行。R1 正文、绑定、S、源补充、read-order、close 的六项 SHA256 对原绑定均 OK。 |

原结论主入口的身份如下；其他每个指定路径的完整 commit／blob／SHA256／字节／行数／reader 均在[READ_LEDGER.json][ledger]，非仅这五个缩略入口。

| C／原文件 | Git blob | SHA256 |
|---|---|---|
| C126 根 RESULT | b625106c6d5edf63d5cc7c54d5f8b0610083b534 | 262cf0d36075d26ed85157bd727ca87820cd8d1edb871d2880623a898277283e |
| C127 根 RESULT | 025d45800d681276eab28da27ea3bdac0d9481cc | dcdf82b32502ad0c23cd078fd5767bb4ca2834588645fed44011377c306f0ee5 |
| C128 根 RESULT | 4db243582d8d85b8cf7ad05890c19d849ab431c9 | 451f1fdf75ec1292b2f3bcc5ebe9747b4d9f85469e8059de4875dae0461e0259 |
| C129 根 RESULT | 52a1870e50100441fae67449fca133a62a6cb2fd | f24e4a69193c574a1257f6ebe7dd3e1581dfca41ab8a4b417eb844a7def3180b |
| C130 根 RESULT | 8c52fb37c62a1d81b180613713bfbe1076ba2dec | 443c69fefb33134eebc0f756b4fc7383a9d67bc03014b0475332ac71bcb35bd3 |

[SUMMARY_OBJECTS_ALL_VERSIONS.tsv][versions]保存 76 个索引定位；[ORIGINAL_ARCHIVE_COMPARISON.tsv][archives]保存 19 个原 archive 比对。C127 S 被索引同时命中为 C128 的依赖副本，blob／SHA 相同；只作重复字节定位，不增加另一项阅读或理解。

当前比较实际读了 C043_POSITIVE_CAPACITY_LIMIT_INTERFACE L1–246、N_RELAXED_SOURCE_WHOLE_INDEPENDENT_REVIEW L1–186、C137_REMAINDER_AND_INNER_BUDGET_SCOPE L1–112；C043 phase031 卡 L1–115；旧／新 leakage 卡使用 L1–38、146–250；C131 卡只作其数学范围及尾部记录参考，不申领原件阅读。上述卡背后的旧 P／原审／a29 冻结证明均未在本轮重新打开。

供 main 采用的[阅读差量][delta]为：**五个编号可从未确认改记为指定最终摘要／陈述已读；新增原证明全文数 0；新增原审正文模块 C128/R1 一份。** 五轮其它分支、证明及审查仍按原 ledger 范围保留未知；不是五轮全懂。reader 是 sub55，本次不为 main 新增原件个人阅读信用，也不预先证明 main 已读此卡。根覆盖账由 main 自行更新。

唯一研究交付为本卡，另写本人 review_binding 的源字节与阅读差量。没有 actor、gate、数学计算或证书重放，没有访问 worker 私有记忆、其他项目或 C158，没有修改 root 路线／GM／truth／Goal／模型／账户，没有外发或发布。保持原 3C3U 与 U 内 N2X1；本次有界任务自然完成。

[126R]: ../../subagents/sub55/review_binding/c126_c130_20261022/sources/126/CB_NEXT_04/RESULT.md
[127S]: ../../subagents/sub55/review_binding/c126_c130_20261022/sources/127/CB_NEXT_05/topology_T032/candidate002/STATEMENT.md
[128S]: ../../subagents/sub55/review_binding/c126_c130_20261022/sources/128/CB_7H_01/topology_T033/final_candidate002/STATEMENT.md
[128Sup]: ../../subagents/sub55/review_binding/c126_c130_20261022/sources/128/CB_7H_01/topology_T033/final_candidate002/STATEMENT_SUPPLEMENT_001.md
[128R1]: ../../subagents/sub55/review_binding/c126_c130_20261022/sources/128/CB_7H_01/topology_T033/final_reviews/R1/INITIAL_REPORT.md
[129R]: ../../subagents/sub55/review_binding/c126_c130_20261022/sources/129/CB_POST_7H_01/RESULT.md
[130S]: ../../subagents/sub55/review_binding/c126_c130_20261022/sources/130/CB_PHASE_CERT_01/topology_T035/STATEMENT.md
[ledger]: ../../subagents/sub55/review_binding/c126_c130_20261022/READ_LEDGER.json
[versions]: ../../subagents/sub55/review_binding/c126_c130_20261022/SUMMARY_OBJECTS_ALL_VERSIONS.tsv
[archives]: ../../subagents/sub55/review_binding/c126_c130_20261022/ORIGINAL_ARCHIVE_COMPARISON.tsv
[delta]: ../../subagents/sub55/review_binding/c126_c130_20261022/READING_DELTA.json
