**C3：原单位平面波的反射 CB 对——历史奇偶障碍、真实分岔核与有限幅度入口**

2026-10-22 Asia/Hong_Kong；sub57；execution_backend: PHAROS；ADVICE_ONLY。
任务：`tasks/launch-20261021/helper_c_x_reflection_pair.md`。同一 C3 份额的有界接续；新的推导尚未经过 worker/verifier。

**判断。** 反射把两个散射问题约为一个真实障碍的**完整奇远场**为零，物理出口正确。但“在光滑对称障碍处调到共振，再分岔出非对称同数据对”没有所需的核：去掉对称形变与切向重参数后，完整奇远场导数对所有光滑实奇法向速度都是单射，连异常法向零圈也不能提供光滑核。闭腔模态重数、C050 的两相激发或标量目标函数的一阶退化均不能代替这个核。

下面还给出一个完整、无 hidden 流体的非平面径向族，并实际筛掉其三部分：薄差体区域、与偶性冲突的交角、C097 已审的整条有限幅度端面。因此不只是重写残差。**本次拒绝常规局部分岔入口，以及历史已经排除的反射墙族；没有排除所有有限幅度反射根。** 剩余区域尚无实际零点、定量近根或全函数修正机制，不宜派“完成反射构造”的空泛 worker 任务。

**先核历史，不重开旧失败。**

| 历史对象 | 已有准确结果 | 本次取舍 |
|---|---|---|
| C087 REQ4-B，两个中心为 ±4e/k、半径 2/k 的球，e⊥d | 原平面下相对实标量严格为零，但完整数据差非零；相对自伴算子有无限正、负谱。实际完整返回已由指定卡绑定。 | 原 P4:49–79 本人重新读。分离球不是种子；该反例专门禁止把实标量零当反射匹配。 |
| C097 最终 shifted-curvature 族 | 所有有限尺度、全部允许的离圈壁控制都不匹配；正交交圈及“最低阶偶谐波存在”仍不够，完整曲壁相容给正周期能量矛盾。 | 本人补读最终完整 S、P 的 R2–R4/五阶壁 jet 推论及原实际返回。精确排除范围在下文保留，不派重复构造。 |
| C125/B001 的 C005 | 作者完整证明：暴露公共流体开角 2π/3，反射固定其外向平分线；原源强制非零偶场，但偶谐波不可能同时为两切平面零。hidden 场从未被等同。 | 全文亲读；文件明示 AUTHOR_RESEARCH，不能转称已审。其机制用于下文新的 ADVICE 奇偶筛查；不是一般 X 排除。 |
| C097 未提交的 unshifted 候选 | 原陈述仅在规定有理 τ 区间推出匹配时 (ka)² 必须代数，从而排除超越尺度；没有排除所有代数尺度。 | 只读准确 S，不继承最终 shifted 版本的 verdict，不拿它排除下文剩余区域。 |
| C049/C050 完整已有卡 | C050 真正支付同一原 p 的完整响应及两个独立实相位；C049 的固定非圆目标邻域排除、C050 的实际目标及小仿射目标排除均保留。 | 不再检验旧固定内区交圆，不改一个半径或换模态。新问题是这些控制能否在反射约束下杀掉**所有**奇输出。 |

历史索引搜索先命中 R023/C097、R030/C125，再定向读取固定镜像原文。没有从 C158 或其它项目取材。当前 GM 检索没有提供一个已成立的原题反射种子；这不是声称历史中从未研究过反射。

**准确的物理约化与标量陷阱。**

取单位 e⊥d，令 Jx=x−2(e·x)e，反射面过选定原点。定义角变量拉回 \(\mathcal Jf(\theta)=f(J\theta)\)，\(P_-=(I-\mathcal J)/2\)。始终固定先给的 k,d 和系数一 \(p=e^{ikd\cdot x}\)。完整外域唯一性直接给

\[
 U_{JD}(x)=U_D(Jx)\quad(x\in G_{JD}),\qquad
 F_{JD}=\mathcal JF_D.
\]

故真正方程是

\[
 \mathcal R(D):=P_-F_D=0\quad\text{于全部 }S^2,\qquad D\ne JD.       \tag{1}
\]

这是完整复函数等式。反射保体积；严格嵌套使体积严格变小，所以 (1) 的不同合法 CB 根只能进入已接受 e069ec44db95bf21 的 X，不能进入任一 N。该事实还禁止共同暴露开壁，并给出暴露交圈上的实际 q=0。

一般 D 的 \(G_D\cap JG_D\) 可能有 hidden 分量。协变关系始终在各自完整外域合法；由 (1) 得到 \(U_D=U_D\circ J\) 的唯一延续只在共同无界分支 E。没有把它扩张到 hidden 流体。下文所选径向族的“无 hidden”另由几何证明。

C087 的代数部分其实对任意这种反射对都适用：令 \(S_j=I+icF_j^{\rm op}\)、\(c=k/(8\pi^2)\)、\(K=S_D^*(F_{JD}^{\rm op}-F_D^{\rm op})\)、\(C=\operatorname{Re}K\)。这里角响应算子仅是数学对象，不增加测量。由 \(S_{JD}=\mathcal JS_D\mathcal J\) 和完整酉性，\(\mathcal JC\mathcal J=-C\)，从而

\[
 \langle C\delta_d,\delta_d\rangle=0\quad\text{对每个 D 自动成立},
 \qquad
 \operatorname{Im}\langle K\delta_d,\delta_d\rangle
       =2c\|\mathcal R(D)\|_2^2.                         \tag{2}
\]

delta 的配对用光滑核/单位质量帽极限解释。第二式没有把 (1) 降成一个可用的有符号标量控制：右侧正好是完整失配范数。\(\|\mathcal R\|^2\) 在对称根的一阶导数恒零，是平方范数的性质，不是物理形状核；它也不给绕数或异号边界。

完整源形式同样没有自由密度：以材料指向流体的实际 \(q_D=\partial_\nu U_D\) 计，FF4 为

\[
 \mathcal R(D)(\theta)=-\frac12\int_{\Gamma_D}
  \bigl(e^{-ik\theta\cdot y}-e^{-ikJ\theta\cdot y}\bigr)q_D(y)\,dS_y. \tag{3}
\]

\(q_D\) 是同一完整原 p 问题的解，不得换成任意偶出射密度。

**对称根的完整导数：真实核为空。**

固定任意光滑 J 对称合法障碍 \(D_0\)，不加非共振或 q 横截假设。以其完整墙的实法向图 \(f=a+b\) 参数化，\(a\circ J=a\)、\(b\circ J=-b\)。所有 a 都属于平凡对称根族；切向速度只改变参数化。对称基点的实际 \(q_0\) 为 J 偶。

实法向速度 h 的形状导数是**唯一完整出射解** \(v_h\) 的 FF4：

\[
 (\Delta+k^2)v_h=0\text{ 于 }G_0,\qquad
 v_h|_{\Gamma_0}=-h q_0,\qquad
 D F_{D_0}[h]=F_{v_h}.                                  \tag{4}
\]

此标准公式按 [Kirsch 1993, Theorem 2.1, p.83](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf) 的完整三维外域陈述使用；本次直接核了公式图像，不以 OCR 漏掉的公式代证。FF4 只乘同一固定归一化因子。

h 为奇时，完整边值问题唯一性给 \(v_h\circ J=-v_h\)。所以

\[
 L_0h:=D_b\mathcal R(D_0)[h]=F_{v_h}.
 \quad L_0h=0\Longrightarrow v_h=0\Longrightarrow hq_0=0
 \Longrightarrow h=0.                                  \tag{5}
\]

第一箭头为完整 Rellich 和自身外域连通性。最后一步只用 q 不可能在任何墙开片上恒零：否则零 Cauchy 延续与原 p 的无穷远行为矛盾，也直接由已接受 2c98210dc59fde04(1) 的有限 jet 性质得出。若光滑 h 在一点非零，则在一片上非零，不能支持在 q 的零圈上。分布速度不属于真实光滑墙形变。

因此即使 q 有异常整圈零点，或某个内域在 k² 有高重闭谱，(5) 仍成立。实频出射外域的齐次 Dirichlet 问题没有核。闭腔/封口极限的共振不等于任何有限合法光滑端点的 \(\ker L_0\)。这不是泛型证明；没有调用密度或改动数据来排除异常障碍。

**除去平凡分支后，准确剩余方程及限制。**

令 \(\mathcal R(a,b)=P_-F_{D_{a+b}}\)。协变给

\[
 \mathcal R(a,-b)=-\mathcal R(a,b),\qquad \mathcal R(a,0)=0,
 \qquad
 0=L_a b+\mathcal N_a(b),\quad
 \mathcal N_a(b)=\int_0^1
 [D_b\mathcal R(a,tb)-D_b\mathcal R(a,0)]b\,dt.           \tag{6}
\]

这是全部角输出上的精确积分余项。若另用一个 C³ 的固定 Banach 形状图，则奇性使二次项消失，余项从三次开始；这里只需 C¹ 的 \(o(\|b\|)\)。没有丢掉对称参数 a 对 \(L_a\) 的变化。

常规对称破缺分岔需要某个非零实奇 h 满足 \(L_a h=0\)，继而处理真实余核和高阶相容。(5) 已经排除第一步。对任意固定有限维奇形状空间 V，单射给 \(\|L_ah\|_2\ge c_V\|h\|\)；在一个固定对称基点附近用连续性及 (6)，得到小 b 根只能为 b=0。偶控制不会抵消第一奇阶。一个具有首个非零有限阶奇速度的光滑根路径同样不可能；非平凡解析根路径也因此不能从该对称点出发。

无限维光滑形状到完整远场的传播在通常 Sobolev/远场范数下是平滑紧映射；单射不提供有界逆、闭值域或满射。(5) 本身不能排除无限维失紧序列、对参数无限平坦的路径，或远离对称根的孤立根。不能据此套一般 Banach 反函数定理、制造有限余核，或宣布全球不可能。下面对具体径向域另外给非线性隔离，避免只停在这个限制上。

**一个具体全局几何域，以及实际剔除的区域。**

令 \(e_1=e\)、\(e_3=d\)，补成正交标架；\(w=\omega_1,v=\omega_2,z=\omega_3\)。取

\[
 R>0,\quad 0\le t\le1,\quad -2/5\le\mu\le0,
 \quad 1/40\le\tau\le1/20,
\]
\[
 m(\omega)=1+\tfrac12w^2+\mu w^2(1-w^2)+\tau w^2vz,
 \qquad r_\pm(\omega)=R[m(\omega)\pm tw],
 \qquad D_\pm=\{r\omega:0\le r<r_\pm(\omega)\}.          \tag{7}
\]

选择此域是为了接上已有 C097 的精确有限幅度端面并保留一个对称起点，不是把旧 C050 内区交圆换半径。没有在域内作扫描、近根声称或参数优化。

由 \(1-|w|+w^2/2\ge1/2\)、\(w^2(1-w^2)\le1/4\)、\(|w^2vz|\le1/8\)，全域有 \(63R/160\le r_\pm\le401R/160\)。因此每个实体均是光滑一侧嵌入的非平面球状体，材料/边界/自身外域连通，满足原 CB（也满足 SC）。t>0 时两体不同、互不包含、无共同开壁；反射互换它们，交集含一个正球。全部共同流体恰为

\[
 E=\{r\omega:r>\max(r_+,r_-)\},                         \tag{8}
\]

径向逃逸使其连通，所以本族确无 hidden 分量。唯一交圈是 \(w=0,r=R\)，全部暴露。其法向方向为 \(\omega\mp te_1\)，故法向角及共同流体开角为

\[
 \theta=2\arctan t,\qquad \alpha=\pi-2\arctan t.        \tag{9}
\]

这是完整实几何，尚不是零墙构造。其三个有内容的筛查如下。

1. **真实薄差体不可能。** 若全远场相等，取 \(\Omega=D_+\setminus\overline{D_-}\) 的 w>0 叶瓣。\(U_-\) 在此真实流体内非零，并在两张边壁均为零：内端是自身墙，外端由 (8) 从 E 取得另一墙的零迹。横截边缘使该叶瓣是有界 Lipschitz 域，\(U_-|_\Omega\in H^1_0(\Omega)\)。故
   \[
   \int_\Omega|\nabla U_-|^2=k^2\int_\Omega|U_-|^2.
   \]
   对每条 w>0 的径向区间，其长度为 \(\ell(\omega)=2Rtw\le2Rt\)。置 \(g=rU_-\)，两端 g=0，分部积分给
   \[
   \int|\partial_rU_-|^2r^2dr=\int|g'|^2dr
   \ge\frac{\pi^2}{(2Rt)^2}\int|U_-|^2r^2dr.
   \]
   积分并保留非负角向能量，得到匹配的必要条件
   \[
   2kRt\ge\pi.                                        \tag{10}
   \]
   所以 \(2kRt<\pi\) 的**整个非线性区域**无根，与 \(\mu,\tau\)、谱重数及模态数无关。对 R 有上界的该族，连无限平坦的小幅根路径也不能穿过这个开隔离带。没有把该论证外推到任意带 hidden 的 CB 对，也没有用未经证明的未知体容量预算。

2. **反射偶性比“有理角”更强。** 假设匹配。在交圈点用 X 为外向径向、Y 为 e₁、Z 为圈切向，J 反转 Y。由 (8) 的真实共同流体及完整自身边界光滑性，两个墙的有限 jets 一致且对 Y 偶；非零实相位的有限起源由 native 2c982(1) 保证。其首项 P 是非零齐次调和多项式，并在两切平面 \(X=\pm tY\) 上为零。取 P 的最高 Z 次幂系数，得到二维齐次调和偶多项式 \(A\rho^n\cos(n\phi)\)。两零线位于 \(\phi=\pm\alpha/2\)，故
   \[
   n\alpha/\pi\ \text{是奇整数}.                       \tag{11}
   \]
   因而 \(\alpha/\pi=p/q\) 约分后的分子 p 必须为奇数。这保留全部切向项，不是轴向截断。\(t=1/\sqrt3\) 给 \(\alpha=2\pi/3\)，在本域所有 R,μ,τ 上立即失败；这与 C125/B001 的具体作者障碍一致。t=1 给 α=π/2，允许首起源 n=2 mod4，**不**被这个低阶条件排除。
   更一般，若在本域有一条连续匹配路径，则 (11) 使其连续函数 α 只能取有理值，故沿连通路径 α、t 恒定。它不能以 t 的连续变化从 t=0 长出来。固定非零 t 上的远端分支仍未排除。

3. **C097 已经排除正交端面。** 在 \(t=1,\mu=-2/5\) 上，(7) 正是已审最终族的 η=0 子族。原定理甚至允许每体增加反射配对的任意实光滑 η，\(\operatorname{supp}\eta\subset\{|w|\ge1/4\}\)、\(\|\eta\|_\infty\le1/10\)，不要求其导数小；所有 R>0 均不匹配。其承重作用不是参数少：全圈偶 jet 先给 N=2 mod4，再给 \(b=-2/5+\tau\cos\psi\sin\psi\) 的完整周期方程
   \[
   a_0A''-(N+1)a_0'A'+[\lambda c+V_N]A=0,
   \quad a_0=b(1+2b)<0,
   \]
   其中 \(\lambda=(kR)^2>0\)、\(c=1-b+2b^2>1\)，原完整计算给所有 N≥2 的 \(V_N>12/5\)。乘正权 \((-a_0)^{-(N+2)}\) 后，两项周期能量同号，排除非零 A。原五阶壁 jet 推论还说明：只改离圈墙、或保留这五阶圈旁壁 jet 的高阶修改，不会修复该端面。

本次没有重算 C097 的任意 N 证书，也不把 \(a_0<0,V_N>0\) 外推到 μ=0 或所有曲率。剩余可疑参数必须同时避开这三项。列出这个非空的未判定区域不等于发现原题近根。

**C050 两相控制为什么没有补上这个入口。**

保留其已审完整式 \(Z\alpha=b\)、\(b_i=4\pi f_i(-d_{\rm body})\) 以及真实辐射 Gram；实际场还含全部补解 v。若一个几何及完整分解恰有 J 对称、原 p 为偶，则可以按 J 的偶/奇空间分块。奇载荷为零，交叉块为零，完整唯一性使实际场为偶。这只是对称障碍的平凡根；两个独立实相位完全可以同在偶空间，不能由“多相”推出“非对称”。C050 的特定选向/调谐本身没有额外证明与这里指定 J 的约束兼容。

破坏几何对称后必须保留

\[
 \delta\alpha=Z^{-1}(\delta b-\delta Z\,\alpha),\qquad
 \delta\mathcal R=P_-\left[
 \sum_i\delta\alpha_i\mathscr F_i+
 \sum_i\alpha_i\delta\mathscr F_i+\delta F_v\right].      \tag{12}
\]

\(\mathscr F_i=4\pi f_i\) 是 lift 的 FF4，F_v 是补解的出射部分。只杀一个奇模态系数没有杀后两项或无限角输出。C050 的六实维 \(D\operatorname{Re}Z\) 同构并非 (12) 的全函数右逆，也不是 (5) 的核。有限正开口可使响应很大或某些方向很小，但不能产生一个被完整 Rellich 禁止的精确奇形状核。封口 ε=0 则已不是所需合法原题端点。

同样，泛型事实 9c6765dbbdd8695f 只告诉我们任何反射根必须处在异常 q 类。它没有否定有意挑选的异常有限幅度形状；也不供应保持 (1) 的形变。本卡只读取该已接受完整 S 作范围核对，没有重做 U 份额的泛型证明。

**首个未付独立输入与派工判断。**

这个入口已从“等待一个共振核”改成**远离平凡分支的有限幅度全源构造**。若继续，首先要有一个未被 (10)、(11)、C097 打掉的实际几何基础族及其定量完整响应，使原 p 的奇源残差进入一个可控制的真实范围；随后须证明实墙修正保留圈旁全部相容、给出该范围上的完整修正估计，并使非线性误差与无限尾小于其余量。真实有限余核若存在也要证明，不能直接继承 C093 的两个实控制。

目前没有这样的实际近根、范围估计或余量。单独提供一个周期 ODE 核、对称辅助偶场、闭腔重根或小奇远场数值，均没有付这个输入。C049/C050 已付的物理多相加载不能被降级成“任意加载尚未解决”，但它也没有在这些约束下给出需要的全源控制。C093–C095 的度数仍须在完整 section/逆/紧尾/边界余量之后使用；本卡不重复 R019 同伦或 toroidal N。

因此本次没有诚实可交的 whole-construction worker probe。建议不再追“光滑对称根处常规分岔”及已排除的 C097/C125 端点；一般反射有限幅度架构保留未决。新增内容是机制筛除和真实非线性隔离，**没有原题反例，也没有一般 X 不可能性或新接受事实**。

**来源读取附录。**

固定镜像均为本项目 `materials/rethlas-history-20261021/repository.git`，commit `5afeef3da02a27edf671e3b35f90083fd504ec03`。以下 R 表示 `research/SPRINT-10D-20260905/A01/independent_relay_001/`。

| 来源 | 本次本人准确读取 |
|---|---|
| 当前任务、PROBLEM | 全文。助手家目录没有这两个文件后，定向定位同一主项目的 ../../；没有另立目标。 |
| OPERATOR、GUIDANCE | 当前授权/偏好/方向段；OPERATOR 长历史输出截断，不称全文。GUIDANCE 当前 3C+3U 与历史适用政策已读，尾部当前补记另补。 |
| C_X_ACTUAL_MULTIMODE_SEED_REUSE、C_X_SINGLE_BLOCK_CONSTRUCTION_SCREEN | 全文；前一卡末段 240–结束另补。C049/C050 原 P 的旧个人阅读和绑定保留，不冒称本次重新读。 |
| C087_REQ3_REQ4_SCOPE_INTERFACE | 数学正文、原审绑定及读取账本全文，分段补足。原始 P4 仅 49–79 反射谱/真实单列段重新读；REQ3 原 P、REQ4-A 原 P 及原审本次未重读，沿卡的准确范围。 |
| 当前 native facts | fact_get 完整 S/前件：e069ec44db95bf21、9c6765dbbdd8695f、2c98210dc59fde04。未重读其完整 P。9c 保存 S 中旧 AUTHOR_UNVERIFIED 状态文字不改变本次 fact_get 的已接受身份。 |
| GM/历史索引 | 使用绑定项目的 gm_search，查询 reflection/parity/odd/C087 及 C097/C125/B001，另搜 dead_end/counterexample/obstacle；只读返回摘要，不称 gm_get 全证据。首个显式 project selector 调用失败后按已有绑定成功，未改配置。定向搜索 SOURCE_MAP、SOURCE_BYTES_MANIFEST、SCOPE_LEDGER、by-id；命中 R023/R030 后全文读。原树文件名检索只作定位，不给内容阅读信用。 |
| C097 最终 S | `R/continuation_097/topology_T002/STATEMENT.md` 全文；SHA256 `b6a97e59d9e6d53704cd45de9cdf9f55299353b286f6f0e50a9d1b5a464caa8d`。 |
| C097 最终 P | 同目录 `PROOF.md` 103–131 几何前段，156–276 的 R2/R3/R4/五阶推论；其余仅标题定位。完整字节 hash `e30f41ec12c7621acfd5b2eef00265ca3548fac5fb3ad6db2105ac36ca92f841` 与原绑定一致。没有称本人读完 D0、后部 JET_COMPATIBILITY 或证书，也未运行代码。 |
| C097 实际原审 | `evidence/verifier01/ACTUAL_RETURN.json`、`ACCEPTANCE_BINDING.json` 全文；实际返回 2026-10-02T10:35:53Z，correct，errors/gaps 空。返回明确覆盖 D0、R1–R4、五阶推论及完整 Cauchy relation。独立 R1/R2 报告本次未重读；不冒称新独立审查。S/P 全文件哈希实际重算并与此绑定核对。 |
| C097 其它版本 | `lead/REFLECTED_FINITE_RESPONSE.md` 全文，明确是早期研究状态；`authors/C/round2/evidence/unshifted_candidate/STATEMENT.md` 全文，只归未提交版本，不继承最终 verdict。 |
| C125/B001 | `R/continuation_125/CB_NEXT_03/topology_T030/authors/C/005_B001_ACTUAL_SOURCE_REFLECTION_OBSTRUCTION.md` 全文，SHA256 `049143a0b7b5176e9bf89915b1d08c5040ebe8408e0908974520394265ac401a`。其几何依赖 B001 本次未原件重读；这里只复述准确作者范围并独立用于 (7) 的 elementary geometry，不宣称 C125 原审。 |
| 外部 primary | Kirsch, *The domain derivative and two applications in inverse scattering theory*, Inverse Problems 9 (1993), 81–96；§2 设定及 Theorem 2.1 的 p.83 图像。只用完整外域形状导数，不借数值章节或据检索结果声称一般唯一性。PDF 存助手 `review_binding/X_REFLECTION_PAIR_20261021/KIR93.pdf`，SHA256 `626e3d69b0ce94f6a7f8d0584d29c048a16994e642444cfb721ea7303cd48e34`；同目录 p.83 图像已实际查看。 |

所有新推导均为 ADVICE，若下游作承重调用，须由实际 worker 提交并经 verifier。没有 fact_submit、GM/事实图/ROUTES/根阅读账本/Goal 修改，没有数学计算、历史证书重放、新 actor、worker 派单、私有 worker memory 访问或对外发布。唯一主项目交付为本卡；助手目录另存所读 primary PDF/页图。
