**U-X：原实际相位流的闭圈指标／穿链机制审查**

2026-10-22 香港；sub58；execution_backend: PHAROS；**ADVICE_ONLY**。执行[本次任务](../../tasks/launch-20261021/helper_u_x_global_phase_current.md)，沿用同一 U-X 份额，有界自然完成。以下新推导和适用性判断没有经过 native gate；既有事实和历史原审只按各自范围引用。

**结论：最具体的候选是相对相位周期与闭圈穿链恒等式；此次没有得到独立的原源排除条件。** 原单位平面确实支付远区的非零性和一个指定相位 lift，但三维远区没有一维环路同调，因此这个末端条件本身不检测内部闭涡线的整数周期。更早的障碍是：暴露交圈 K 不是已经具有合法子午圈的孤立涡线。真实三象限域缺共同材料象限，域内还保留两张零墙。不能给 K 先赋一个非零涡荷，再把它送到远处。

此次取得的具体审查结果有三项：明确写出保留所有零集的相对周期式；核到 Berry–Dennis 的闭涡旋穿链原证明及其额外前件；从 C050 的已审完整实际场极限提取一个可审的“同原平面不禁止局部涡旋”推导。后者只是本卡 ADVICE 推论，不添记为 C050 原已审结论。没有重做 Green 权重、局部 monodromy、形式共振行或球 conormal 扫描。

**实际定义域先固定。** 沿用 e069ec44db95bf21 的原障碍、E、暴露有限闭圈 K，以及 4cd51a75ed22d09d 的
\[
O_j=G_j\setminus\overline E,\qquad
Z_j=\{x\in G_j:U_j(x)=0\},\qquad M_j=G_j\setminus Z_j.
\tag{1}
\]
Z_j 保留全部真实流体零集，包括高阶零点、零面、零线和它们的交汇，不假定其为有限光滑 link。每个 M_j 的所有分量都保留。在 E 上两实际场一致，相位只在其共同非零部分比较；在每个 hidden 共同流体分量上仍分别使用 U_1、U_2，未作粘合。

在整圈小邻域 N_K 中，e069 已支付
\[
\Omega_K=N_K\cap(G_1\cup G_2),\quad
G_1=\{a>0\},\quad G_2=\{b>0\},
\tag{2}
\]
及两场在其中的实际粘合；共同流体 a,b>0 属 E。没有给 a,b<0 赋场。对侧实际场在域内的暴露原墙片上为零，故 \(\Omega_K\setminus Z\) 比三象限域还小。一般 hidden 不由 (2) 覆盖。[完整延拓卡](U_X_GLOBAL_CONTINUATION_SOURCE_SCREEN.md)的这些边界原样保留。

**物理流守恒准确成立，但没有产生 K 的荷。** 对每侧分别置
\[
U_j=u_j^{\rm R}+iu_j^{\rm I},\qquad
J_j=\operatorname{Im}(\overline U_j\nabla U_j)
 =u_j^{\rm R}\nabla u_j^{\rm I}-u_j^{\rm I}\nabla u_j^{\rm R}.
\]
在完整 G_j 中，
\[
\operatorname{div}J_j=0,\qquad
\operatorname{curl}J_j
 =2\nabla u_j^{\rm R}\times\nabla u_j^{\rm I},\qquad
J_j|_{\Gamma_j}=0.
\tag{3}
\]
最后一式是整个向量的墙迹为零，不只是法向通量。它来自 U_j=0，不等于 q_j=0。于是 \(\widehat J_j=1_{G_j}J_j\) 的分布散度为零；原 Helmholtz 零延拓的全部面源仍是
\[
(\Delta+k^2)(1_{G_j}U_j)=q_j\delta_{\Gamma_j}.
\tag{4}
\]
式 (3) 没有删除 (4)。差流 \(\widehat J_1-\widehat J_2\) 紧支撑、散度为零：在 E 消失，在每个 hidden 分量保留 J_1-J_2，在两个 exclusive 流体部分分别保留实际一侧流。没有正性迫使这个紧支撑无散流为零。

同原 p 的完整远场给
\[
J_j=kd+
\operatorname{Im}\{\overline p\nabla s_j+
\overline{s_j}\nabla p+\overline{s_j}\nabla s_j\}
=kd+O(r^{-1}).
\tag{5}
\]
这里所有入射／散射干涉项都在。对包围全部材料的 S_R，(3) 给 \(\int_{S_R}J_j\cdot n=0\)；常向量 kd 的净通量本来也为零。不能单取出射项的正通量后删去干涉项来取得矛盾。这些恒等式不使用完整边界连通性，因此尚不是 CB 专属限制。

**唯一推进的候选：实际非零域上的相对相位周期。** 在 M_j 定义
\[
\alpha_j=\operatorname{Im}\frac{dU_j}{U_j}
 =\frac{J_j\cdot dx}{|U_j|^2},\qquad
\beta_j=\alpha_j-kd\cdot dx
 =\operatorname{Im}\frac{d(U_j/p)}{U_j/p}.
\tag{6}
\]
它们是闭实一形式。对真正位于 M_j 的闭轮廓 c，
\[
n_j(c)=\frac1{2\pi}\int_c\alpha_j
       =\frac1{2\pi}\int_c\beta_j
       =\deg\left(\frac{U_j}{|U_j|}\Big|_c\right)\in\mathbb Z.
\tag{7}
\]
这不假设全局相位函数；整数周期正是可能阻止 lift 的对象。

足够远时 \(|s_j/p|<1/2\)。在共同远区 \(E_R=\{|x|>R\}\)，
\[
\frac{U_j}{p}=1+\frac{s_j}{p},\qquad
\beta_j=d\,\operatorname{Im}\operatorname{Log}(1+s_j/p).
\tag{8}
\]
因此那里每条闭轮廓的周期为零，且两侧采用同一个 lift。原 p 的系数一用于 \(|p|=1\) 和这个确定的远区归一化；没有更换 k,d 或增加物理入射。

但 \(E_R\simeq S^2\)，所以 \(H^1(E_R;\mathbb Z)=0\)。若 M 是某个 M_j 中含 E_R 的连通分量，相对上同调长正合列给
\[
H^1(M,E_R;\mathbb Z)\ \simeq\ H^1(M;\mathbb Z).
\tag{9}
\]
原因是 \(H^0(M)\to H^0(E_R)\) 为同构，后项 \(H^1(E_R)\) 为零。指定远端 lift 没有把内部的相位上同调类消掉；它只给该类一个相对表述。式 (9) 是本卡的拓扑分析，不是“完整远场没有信息”的断言。

一个准确对照是任意光滑嵌入闭圈 L 的完整补域：Alexander 对偶给 \(H_1(\mathbb R^3\setminus L;\mathbb Z)=\mathbb Z\)，而其远端仍有 H_1=0。对偶用于 \(S^3\) 中的 \(L\cup\{\infty\}\)，前件是紧、局部可缩。这里的 L 仅为拓扑对照，**没有把原 K 的真实域换成其完整补域，也没有声称任意相位类可被原散射场实现**。它说明零远端周期与内部非零 linking 周期在拓扑上相容。[Hatcher，Corollary 3.45 及证明](https://pi.math.cornell.edu/~hatcher/AT/ATch3.pdf)

对 O_j 中的非零流体分量，障碍更直接。其通往 E 的内部边界在实际 U_j 的零集上；4cd51 的完整零迹也以 \(U_j|_{O_j}\in H^1_0(O_j)\) 保留了这一点。因而这些非零分量不能在 M_j 内连到远端。完整自身外域连通不等于删去全部 Z_j 后仍连通。已接受 e1a550f65eb9c368 在严格 N 的每个非零壳分量上证明必要非零周期；本卡不重证、不移标为 X 新结论。它正说明“有必要周期”与“有远端零周期”不是自动矛盾。

**闭圈穿链恒等式究竟需要什么。** 假设给出一张明确的、紧的有向光滑曲面 \(\Sigma\subset G_j\)，边界为 c 与反向 c_R，二者确在 M_j，且 c_R 位于 E_R。只在额外条件“\(\Sigma\cap Z_j\) 是有限个孤立横截零点”下，挖掉这些点的小盘后 Stokes 给
\[
n_j(c)-n_j(c_R)
 =\sum_{z\in\Sigma\cap Z_j}
   \deg_z\bigl((\operatorname{Re}U_j,\operatorname{Im}U_j)|_\Sigma\bigr).
\tag{10}
\]
右边是**有符号**计数，不是零点数量。每个正常横截点的符号由该曲面方向和实际两实分量的 Jacobian 决定；没有统一正号。

不满足这个有限横截前件时，正确对象是：指定包住整个坏交集的邻域，要求其所有新边界轮廓仍位于实际非零域，然后保留每条轮廓的周期。零面、退化零点、累积集合没有自动的一点 ±1 记账法。若 \(\Sigma\) 碰到原材料、原墙或某个未识别的另一侧场，必须先给出合法 excision／侧别和全部附加边界；不能直接套 (10)，更不能对缺失材料面积积分。在 hidden 交换 U_1/U_2 还缺它们的相等性。无穷多坏组件的极限也须另证，不能靠有限 K 推得有限 Z_j。

所以最强的现有式子只是：近端周期等于其他全部穿链贡献加所有合法边界贡献。就算某一候选近端周期非零，它也可能正由这些项支付。把这些项设零、或说不同圈不能有符号抵消，都是新的未付实际源条件。

**原始闭涡旋定理的准确正面内容。** Berry–Dennis 2001，*Knotted and linked phase singularities in monochromatic waves*，Appendix B、式 (B1)–(B2)，从一条孤立的、强度一的无结涡旋环出发，用有定义的内侧推离轮廓把 phase-star 的整数扭转写成相位周期，继而识别为穿链的总有符号强度；随后讨论高强度环。证明的承重点是轮廓及其间的非零场，未断言每个环必须扭转非零。其 Bessel 构造还有其他涡线；既不是单一单位平面加出射响应，也没有原 Dirichlet 障碍。[作者公开发表版，pp.2253、2260](https://michaelberryphysics.wordpress.com/wp-content/uploads/2013/07/berry332.pdf)

这项原文给了具体的闭圈机制，而不是一句“闭圈有拓扑”。应用到 K 却缺三个前件：K 周围的孤立涡线域、非零推离轮廓的指定 framing，以及将其周期与原平面端比较时全部穿链／墙项的控制。一般 K 还可能打结；原文“just inside”的无结设置不能原样当作一般 K 的规范选择。即使支付一个合法 framing，扭转数为零仍被允许。

Berry–Dennis 2000，*Phase singularities in isotropic random waves*，式 (2.1)–(2.4)，区分实际流、其 curl 及横截相位荷；正常涡线方向由 \(\nabla\operatorname{Re}U\times\nabla\operatorname{Im}U\) 确定。其统计前件是随机高斯波场，不能用于本原对。[原文及随附 corrigenda](https://michaelberryphysics.wordpress.com/wp-content/uploads/2013/07/berry321.pdf)

也不能把这里的相位 degree 偷换成平面流的 Poincaré index。两种旋转方向的正常涡点都可有流向 index +1，而相位荷取相反符号；后者的计数也不同于相位鞍点的计数。若改用 J 的向量指标，须保留 U 非零处的 \(\nabla\arg U=0\) 点及全部非孤立零墙。原墙上 J 全零，K 上 \(\nabla U=0\)，现有资料没有提供能隔离 K、且 J 或所需投影在边界非零的指标邻域。远端 \(J/|J|\) 接近常向量不代付这些前件。

**为什么原 K 没有现成的涡荷。** 正常复涡线要求两个实分量横截相交。e069 在 K 上给的恰是全梯度为零，并且每张原零墙在合法流体部分都保留。横截三象限的角度可取于长度小于 \(2\pi\) 的一个区间，故其中没有绕横截原点一周的子午圈；删掉域内零墙不会补出该圈。全管的纵向闭轮廓与这种子午圈不是同一个对象，壁 framing 也不能随意改作 Seifert framing。

若另外在共同流体中构造了一条沿 K 的非零推离轮廓，(7) 对它成立，但没有已知结论要求其整数非零。常有理壁角、场为复数、两实相独立都不意味着非零 winding。这不是重新计算纵向 monodromy，而是说明尚未取得“被原 X 强制的非零指标”。

对规则内零墙，确可在适当邻域写 \(U=\rho V\)，\(\rho\) 为实定义函数、V 非零，于是 \(\alpha=\operatorname{Im}(dV/V)\) 有穿墙延拓。这个正面局部事实不能省略。但它要求指定实际域及非退化除因子；在所有临界交点、其余零集和共同材料中统一延拓，并非原题前件。更不能将这种一形式的延拓等同于 U 的全邻域 Helmholtz 延拓。

**2c982 的强制反压。** 本轮重读该事实 §6 及完整 proof §10。其真实局部场为
\[
U=e^{iks}v(x,y),\qquad v=xy+h\ \text{实值},
\]
两零墙、全部源、共同 jets、非解析性和真实三象限域都在。直接由这个已给函数，在其非零流体处
\[
J=kv^2\,e_s,\qquad \alpha=k\,ds.
\tag{11}
\]
故局部独立实相和非平坦真实流并不强迫横向相位荷；该局部域内的闭轮廓周期为零。这里甚至可延拓一形式 \(k\,ds\)，同时 U 仍没有跨边缘的完整解析 Helmholtz 延拓。它准确排除相应纯局部推断。

这个模型没有闭合欧氏曲圈、完整有界 CB 或原 p 的出射实现。不能把 s 强行周期化或把直管弯圆后仍声称方程成立。因此 (11) 不是闭圈路线不可能的证明；一个成功补桥必须真正使用原全局几何／源，才可能超出这个反压。

**C050：保留实际同平面两相控制，并给无涡断言一个更具体的检查。** 本轮新读固定 phase040 最终 S2(A–E)、作者限定接受、实际 req2 报告及原根 verifier RESULT。其六个真实几何控制、完整 Schur 矩阵／辐射 Gram／原 plane load 共同给实际场归一化后趋近复 dipole，实虚模态向量一致独立；通过旋转实际几何保留先定的原 d。全目标残差比趋零，但原完整目标并未成为零墙；D/E 的准确仿射目标排除继续有效。

以下是**本卡推论草案，不是原 S 中新增已审项目**。在 C050 的完整实际序列中取子列，使实旋转及归一化模态向量收敛。中央某固定小球完全处于真实流体。原 H1 收敛与这里的固定系数内部椭圆估计给 C1 收敛到
\[
V(x)=c\,\frac{j_1(k|x|)}{|x|}\,(a+ib)\cdot x,
\qquad a,b\in\mathbb R^3\ \text{线性无关},
\tag{12}
\]
旋转已吸入 a,b，c 为非零实归一化常数。因 \(j_1(kr)/r\to k/3\)，V 在原点的两个实梯度独立。选一个横截于 \(a\times b\) 的小盘，其边界上的 V 非零、相位 degree 为 ±1。实际归一化 U 在这条固定非零边界上继承同一 degree，且 C1 接近保持零点的秩二性；因而出现真实流体中的局部涡线。这是完整场极限的稳定性推导，不是把有限模态当实际解。

若要把这段作为以后证明的前件，需要独立 worker／verifier；本轮不送审。即使只按这条明确推导的反检验作用，任何仅从“单位 p、出射、完整光滑 Dirichlet 墙”推出无涡的方案已面临实际物理反压。这里没有声称闭涡环、第二精确零墙或 X 反例；也不替 C050 S(A) 新增未经审查的 CB 拓扑标记。若另加 CB 条件来救一个断言，须真正用它。

**C086 与 R019 的边界分别保留。** C086 接受 D 的半径 \(3/k\) 单球本身就是合法 CB；其实际 q/p 的三点凸包严格包住一个盘，每个常相位都有正负实值，且实际 \(p^{-1}U\) 在外部可有负实部。这直接排除普适半平面／实部正性修补。它没有宣称外部涡线或匹配对；本卡不从实部变号推断复零点。C086 A–C 的完整实际对称性秩结果亦保留，但此处没有新增方向轨道假设。

R019 的最终 \(A\cup C,B\cup C\) 继续按完整原审／最小修订范围认可：局部一般解析输入的增广双壁逆、有限共同远环面的同原单位平面照射、联合紧尾／非零度数闭合完整自洽根，三步都已支付。实际端点为
\[
g=p+S_C[p+w],\qquad U=p+w+S_C[p+w].
\tag{13}
\]
全部共同材料源和反馈都保留；g 不能改写成中央的 p。式 (3)、(6)、(8)、合法时的 (10) 都适用于这个模型，并不禁止它。其材料和完整边界不连通、没有暴露 X 圈；它不是 X 的反例，却是任何不真正使用 CB/X 几何的普适同平面源禁令的检查基准。嵌入旧模块的 conditional 句不能推翻整合稿已支付的 SECTION。

**完整边界连通与材料相交在本候选中究竟做了什么。** e069 已用前者把共同暴露墙片传播为整个原边界，从而在不同 CB 对中排除它；也已证明原材料相交并给出有限 X 圈入口。材料相交让共同材料缺口成为真实几何，而不是可补场的空位。材料／边界连通仍允许柄，不给 \(M_j\) 单连通、不排除 Z_j，也不提供一张将某个近圈相位轮廓送到远端的无零曲面。本卡没有找到另一个已付的 CB 专属步骤；不能把“墙连通”写在假设里便把上述指标缺口视作解决。

**是否值得交一个 worker probe。** 目前不建议派“证明闭圈总荷非零”或“把相位从圈推到无穷远”这样的泛称任务：前者尚无合法承载轮廓和强制 degree，后者尚无实际连接域及全部穿链控制。它们分别重述了未付接口，没有把中央困难变小。

一个真正可交的有界 probe 必须有新的独立输入，例如某条路线明确给出：在原 U_j 下可检查非零性的轮廓 c、一个确定的非零 degree 来源，以及一张保留全部其他零集／墙项的实际曲面或 chain，其附加周期被独立估计为不能支付这个 degree。届时 worker 的任务是验证这个具体完整接口，不能把三项本身全列为待证“phase lemma”。目前没有这样的输入；本次不创建任务或分配。

本报告的否定证据有准确层次：缺子午圈阻止直接把 K 当涡线；(9) 与完整补域对照否定“远区零周期自动排除内部闭荷”的拓扑推断；(11) 否定相应纯局部非零荷推断；C086 反驳普适相位正性，C050 给实际无涡断言的具体反压。**这些不证明所有全局 phase-current 方法不可能，也不排除未来利用原双侧源与 CB 几何的新约束。** 一般 X、N、CB/SC 没有由本轮闭合。

**个人读取账本。** main 读本卡不继承下表原件亲读信用；旧卡的阅读归属保持，不把历史承重结论降级，也不补写未读 P。

| 对象 | 本轮实际读取与限制 |
|---|---|
| 本 task、PROBLEM、OPERATOR | 三份全文；当前半 C／半 U 方向及本 helper 有界权限保留。未执行 main 的 Goal／控制拍。GUIDANCE 读顶部当前分工及相关 X／历史条款，长合并输出中段截断，不记全部历史长尾全文。task_packet 的 RESEARCH_REVIEW／SOURCE_MAP 仅有截断上下文，不计全文或新原证明信用。 |
| 三份前轮 U-X 卡 | Green 主卡177行、C085/C086 reader82行、global-continuation153行全文；后两份的初次截断处另补读。保留原抵消和域结论，不重登记数学。 |
| e069、9c6765 | 直接读取公开事实文件的完整 statement／前件；e069 1–100还显示 proof 开头，9c 1–150还显示 proof 开头，不计完整 proof。9c 冻结正文保留的旧 AUTHOR_UNVERIFIED 页眉不改变其已接受身份。 |
| 2c982 | statement §6及末尾scope：190–216行；完整 proof §10：728–850行。其它 proof 仅标题检索，不计阅读。 |
| 4cd51、e1a550 | 前者1–92行，使用完整 part1 的原域／H01入口；后者288–321行，完整原场 component-period 条款及固定-loop线性化限制。没有重读两份全 proof，也不把 N 周期结论标成 X 已接受结论。 |
| C050 原件 | 固定历史 commit 5afeef3da02a27edf671e3b35f90083fd504ec03，continuation_050/phase040/native_phase_040：最终 S2全32行、ACCEPT全9行；verification_002/RESULT全30行；实际 resp2_text 的 verdict/report/errors/gaps完整解码读取。返回 statement 与 S2经 cmp逐字节相同。**没有读原 P2，也没有重放原算术。** 原审 run为20260917T210113Z_2ea35fab932a，原返回correct、errors/gaps空。 |
| C086 原件 | 本 helper 已存接受 S全19行、SPECTRAL_GEOMETRY final assembly review全62行；本轮重新全文读。原长 P／证书仍未读或执行；更早实际返回／另一lane信用按前轮reader归属，不冒称本轮重读。 |
| C045–C050历史卡、C093–C095正面卡 | 分别全文读；只取得卡的范围，不继承其它 helper 的原P／原审读取。 |
| R019 | 明确补读1–24、1984–2027：完整proof-map／原归一化、联合根与原平面端点。首次长输出截断段不算额外阅读；本轮没有重读全2044行、双壁逆或完整环面原估计／原审。 |
| 先前 N zero-free 卡、SURVEY | N_zero_free_incident_screen全文；SURVEY仅相关phase／历史段，含100–112行。用于去重：远区Log、N周期和局部Berry定义不是本轮新发现。不继承其中GM条目本人读取。 |
| Berry–Dennis 2000 | 复用作者发表版PDF／文本；文本1–155与末65行（1140–1204），即定义／局部current-charge及随附corrigenda。勘误更改统计式4.48–4.49、6.8，不影响本卡引用的2.1–2.4；不使用随机统计结果。 |
| Berry–Dennis 2001 | 新存作者公开发表版及一次提取文本。文本1–143、230–312、428–501；完整Appendix B及邻接A已读，核到Bessel背景；另看末54行参考文献。未全读正文／Appendix C、D，未执行数值例。网页原文也核主范围。 |
| Hatcher，Algebraic Topology | 作者官网当前Chapter3 PDF，文本3452–3546：Theorem3.44与Corollary3.45的陈述／证明正文，印刷pp.254–256。提取未呈现cap-product图，不冒称该图独立重建；未复核全部Poincaré基础或全书。官网版本说明与later-printing勘误页已读，本次只用Cor3.45的光滑圈范围。 |

本轮 fact_get(e069、2c982)及一次 gm_search 返回工具错误；随后按公开 fact 文件只读回退，未称原生调用成功，未修改服务或事实状态。定向 Matlas 检索返回五条不相关结果；转用公共 primary 查询取得上述原文。Soton 的一处页面 open返回403，但作者公开PDF取得成功。未把工具错误、窄检索未命中或未取到网页当作“文献不存在”。公共查询没有上传项目稿件。

新来源副本／C050返回绑定在 [helper phase-current目录](../../subagents/sub58/review_binding/phase_current/)，散列清单为其中 SHA256SUMS。Berry2001 PDF SHA256为796ad85975913ede2d1b4fbf981fa743744577f9e3fe64b76654e9dcd6a9e74f；复用Berry2000为07831dd4f01fece07ab16202d78f53061b4b17f0b80a965eba863ee9cafc1943；Hatcher单章为3fe35aae9c2bddc3720a86460e0d6bb6fd7dae3489f145f5475c3b4e71f6b793。新公开论文及一次提取文本在 literature/papers；没有修改SURVEY或主覆盖账。

本轮写入仅本报告、公开来源文件及本helper绑定记录。没有 gate／fact_submit、新actor、数学计算、worker私有记忆、GM／事实图／ROUTES／主控制／Goal／模型账户修改、其它项目／C158访问、外发消息或发布。全部新的接口分析与C050推论保持 **ADVICE_ONLY**。
