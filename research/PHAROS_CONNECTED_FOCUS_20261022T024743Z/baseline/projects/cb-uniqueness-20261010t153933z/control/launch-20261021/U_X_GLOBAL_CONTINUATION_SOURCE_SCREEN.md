**U-X：完整暴露闭圈的全局延拓／monodromy 源与定义域核查**

2026-10-21 UTC／2026-10-22 香港；reader：sub58；execution_backend：PHAROS；**ADVICE_ONLY**。
执行 [指定任务](../../tasks/launch-20261021/helper_u_x_global_continuation_source_screen.md)，同一 U-X 份额，自然有界完成。

**架构结论为 (b)：存在明确的适用障碍，目前没有 ready worker task。** 所查原始反射理论确有正面延拓内容，尤其 Savina 的非局部延拓及 Colton 的三维 Helmholtz 延拓，不能笼统说成“曲壁不能反射”。但它们没有从原 CB 假设支付跨共同材料的延拓域，更没有把延拓所得分支重新识别为原来的出射分支。沿暴露闭圈的纵向单值性已经由真实共同流体场支付；若先假设完整局部延拓存在，绕整圈的粘合也不再提供独立的原平面限制。

这次比既有重叠图卡进一步定位了两个不同缺口：**跨第四象限的延拓存在**，以及**延拓／反射链到无穷远时的原物理分支识别**。下文给出完整局部到闭圈的条件粘合模型，并以精确 Helmholtz 源模型检查后一项；不重复共振行或球 conormal 扫描。没有证明这条总体思路不可能，也没有找到适用于全部例外 X 的现成定理。

**保留的正面历史。** [C078–C080 机制卡](U_X_C078_C080_POSITIVE_INPUT_SCREEN.md)及[原审／reader 附录](U_X_C078_C080_READER_APPENDIX.md)保持原样。C078 REQ1 A–D、REQ2 E1–E2 的原单位平面强迫、完整响应、准确减去入射后的紧性和真实核出射紧化均保留；C079 REQ3 的完整物理收缩／控制下界、C080 REQ2 与 REQ4 的有限波长改善／完整误差／指定路径下界也保留。此次没有重审、撤销、扩大这些结果，或将它们改称失败。

**实际对象与假设地图。** 固定原 \(k,d,p=e^{ikd\cdot x}\)，系数一；令 \(L=\Delta+k^2\)。native [e069ec44db95bf21](../../fact_graph/facts/e069ec44db95bf21.md) 给不同原对的暴露圈 \(K\subset T\)，以及足够小的整圈邻域 \(N_K\)。在每个横截盒中可用带实际材料侧的坐标
\[
 \Gamma_1=\{a=0\},\quad\Gamma_2=\{b=0\},\quad
 G_1=\{a>0\},\quad G_2=\{b>0\}.
\]
局部共同流体 \(a,b>0\) 全属于 \(E\)。因此 \(U_1,U_2\) 已在
\[
 \Omega_K=N_K\cap(G_1\cup G_2)
\]
粘成同一个真实解。缺少的是 \(a,b<0\) 的共同材料象限，不是一个可自由挑选场值的流体分支。e069 确实证明**每条暴露圈各自**的常有理角；不同圈不必同角，hidden 交集没有这项结论。全阶实际单侧 jets 相等不等于收敛或全邻域解。

| 所需前件 | 原题目前实际支付的范围 |
|---|---|
| 齐次 Helmholtz 与实解析性 | 在各自真实 \(G_j\)、共同 \(E\) 及上述 \(\Omega_K\) 内成立；不含共同材料。 |
| 交线处的解析原壁或完整解析 Cauchy 数据 | 未知；原类仅 \(C^\infty\)。零 Dirichlet 是解析函数，并不使其所在的光滑墙成为解析墙。 |
| 跨 \(K\) 的完整球邻域解 | 未支付；2c982 的精确局部诊断说明仅靠两光滑零壁、共同 jets 和真实局部方程不能推出它。 |
| 沿 \(K\) 的纵向一周 | 可推入共同流体 \(a,b>0\)，实际场本来单值。此处的固定点关系没有新源信息。 |
| 穿过共同材料的横向一周／所有路径提升 | 未支付；现有三象限域不包含这种小 meridian。普通 monodromy 定理不创造缺失的继续路径。 |
| 所有 hidden 共同流体上的粘合 | 未知；仍须逐分量支付 \(U_1=U_2\)，局部闭圈延拓不自动遍历这些分量。 |
| 新分支在无穷远仍为同一 \(p+\)出射 | 未知；\(p\) 的 entire 单值性不保存散射部分的辐射分支，见下方精确模型。 |
| C140/C142 所需完整复域及增长 | 未知；C078 的方向边界邻域和有限实源均不自动给整个复乘积域。 |
| 实／虚部具有相同的完整 nodal set／divisor | 未知；共同含有两张零墙远弱于该前件。 |

9c6765dbbdd8695f 的已接受泛型原壁定理仍按其完整范围保留；它不支付上述例外壁的任一缺项。getter 中保全的旧 AUTHOR_UNVERIFIED 页眉不改变其已接受身份。

**所查原始反射理论真正给了什么。**

Savina，*On non-local reflection for elliptic equations of the second order in R² (the Dirichlet condition)*，arXiv:1009.1262v1，Theorem 3.1、§4.5、Remark 5.6。正式主陈述的设置写的是非奇异代数曲线，系数实解析；后文讨论实解析曲线。对 Helmholtz，反射公式保留
\[
 u(P)=-u(Q)+\frac1{2i}\int_\Gamma^Q
 \bigl[(uV_x-Vu_x)\,dy-(uV_y-Vu_y)\,dx\bigr]. \tag{1}
\]
\(V=V_1-V_2\) 由两个完整 Cauchy–Goursat 问题确定。§4.5 将原局部级数经 Volterra 方程继续，并明确出现与 Schwarz 函数及其逆相联系的多值性／奇点。**原文确有 “in the large” 的正面内容**，旧卡若只称“局部”不足以概括这一段；但它不是任意域中的无奇点单值继续。这里使用完整公式，不从“积分核非零”推断每个特殊解的积分必不消失。[原文](https://arxiv.org/pdf/1009.1262v1)

对当前三维 X 的差距有两层。首先，一般三维场限制到横截平面不满足齐次二维 Helmholtz：直坐标已留下 \(-\partial_t^2U\) 的 forcing，曲管坐标还带几何项。其次，即使额外取得可用的二维解析模型，两个曲壁反射的组合仍含完整积分项；切平面的有理角不能把它变成有限阶 Euclidean 反射群。不能删这些项后再称得到一个全局必要条件。这些是本轮适用性判断，不是否定 (1)。

Colton，*A reflection principle for solutions to the Helmholtz equation and an application to the inverse scattering problem*，Glasgow Math. J. 18 (1977), 125–130，全文。Theorem 1 在一个包含球的星形域中，针对**球面上零 Dirichlet** 的 Helmholtz 解，先用 Volterra 变换对应到调和函数，再作 Kelvin 反射，得到指定反演区域上的延拓；它不是把 Helmholtz 解直接作普通 Kelvin 反演。Theorem 2 针对实际散射场：由包围球迹构造衰减调和外解 \(h\)，**若 \(h\) 已能延拓至某星形内域的整个外部**，则原散射场也能延拓至该外部。证明保留全部球谐系数及辅助球面零迹差场。[原文](https://doi.org/10.1017/S0017089500003165)

这是真正三维、保完整散射响应的正面桥；其首次未付前件恰是 \(h\) 的新延拓域／奇点控制。包围球是表示面，不是原障碍，也不是零总场墙；它不能把任意原壁变成 Theorem 1 的球面。Theorem 2 没有从“已知完整远场”直接得到跨任意材料的延拓或唯一零墙。因而这里没有可绕过原源域问题的现成消费者，也没有理由续作球特殊函数扫描。

另核到任意维解析边界的标准充分条件：Ma–Qian–Wu–Zhang，arXiv:2211.06836v2，§4.1.2 Theorem 4.6，明确重述 Morrey 的解析强椭圆系统边界定理：足够正则的解、实解析边界片及实解析 Dirichlet 数据才给跨片解析延拓。将复 Helmholtz 分成两实分量并不改变这些前件。**这篇论文中的该项是 Morrey 结果的重述**；本轮未取得 Morrey 1958 原证明，JSTOR 返回 challenge 页面。因此只据它定位准确充分假设，不冒称已读或重新验证 Morrey 原证，更不把它当本项目新 fact。[所读重述](https://arxiv.org/pdf/2211.06836v2)

**第一缺口已有严格局部反压，但尚无原题全局反例。** accepted [2c98210dc59fde04](../../fact_graph/facts/2c98210dc59fde04.md) §6／proof §10（原历史 C055 §§7–10）已经完整构造
\[
 U=e^{iks}(xy+h(x,y)),
\]
其中 \(h\) 在原点 flat，在包含整个两真实局部流体并域的三象限加余量扇区中调和；角 cutoff 的过渡严格藏在共同材料中。两张完整局部零墙是平坦扰动的 \(y=f(x)\)、\(x=g(y)\)，横截且可达，源的混合 jet 实秩二，全部公共 jets 与 \(e^{iks}xy\) 一致，仍不允许交线处的全邻域解析继续。其两个零延拓源 \(q_j\delta_{\Sigma_j}\) 都完整保留，没有靠删源造假象。

因此“原方程常系数＋两张光滑零墙＋共同 jets ⇒ 可跨交线反射”作为**纯局部命题已被该事实反检验**。诊断只有直线局部交线，没有闭合欧氏曲圈、完整有界 CB、原单位平面出射实现；不能升级成“每个原 X 都不延拓”或“全局闭圈条件无用”。要排除此诊断，必须实质使用闭圈嵌入及全局原 \(p\)／实际源，而不能再次只派一个局部解析性引理。

**完整局部到闭圈模型：假设支付延拓后，monodromy 还剩什么。** 以下为本轮 ADVICE_ONLY 的条件粘合分析，不是新 fact。

假设对每个 \(x\in K\)，确有一个完整球邻域 \(B_x\) 上的解析 Helmholtz 解 \(\widetilde U_x\)，在 \(B_x\cap\Omega_K\) 上等于给定实际场。两条横截原壁的全局法向为 \(K\) 的法丛提供框架。沿 \(K\) 取有限小弧覆盖并缩小到管状盒，使相邻重叠连通且含有共同流体开片。在该片两延拓均等于 \(U|_E\)，解析唯一延拓令它们在整个重叠相等。因此所有 \(\widetilde U_x\) 粘成**某个完整实管邻域**上的单值 \(\widetilde U\)。紧性只用于对这个已经存在的有限延拓覆盖取共同小宽度，不从 \(C^\infty\) jets 生成宽度。

结论同时覆盖两种绕行：纵向绕 \(K\) 的 germ 返回原值；横向小圈可在此完整管中穿过 \(K\) 收缩，也无分支。若只在去掉 \(K\) 的管中给多值继续，则后一结论不成立，但那已是更弱的另一组前件。这说明**完整局部可延拓性一旦支付，闭圈粘合本身没有额外“必须消掉某个原入射字符”的自由条件**。它不证明实际场不存在，也不迫使 \(\Re U,\Im U\) 同相。

各真实源仍没有消失。数学延拓 \(\widetilde U\) 在材料内一般非零；物理零延拓 \(W_j=\mathbf1_{G_j}U_j\) 仍满足
\[
 LW_j=q_j\delta_{\Gamma_j}.
\]
不能用 \(L\widetilde U=0\) 把这个带源恒等式改成无源。这个管状模型也没有给 \(N_K\) 之外的继续；更不能由两张原域图表推出至多两支。

对于全局 hidden，既有 [重叠图卡](X_OVERLAP_MONODROMY_INTERFACE.md) 的接口仍准确：在 \(G_1\cup G_2\) 上存在一个等于原 \(U|_E\) 的单值解，当且仅当每个 hidden 共同流体分量 \(H\) 上 \((U_1-U_2)|_H=0\)。完整局部管不代付这个条件；即使它被支付，共同材料仍未包含在并域内。

**精确源／分支检验：原平面不变，出射支却可改变。** 这是对“复解析继续自动保持辐射类型”的逻辑检验，**没有零壁，不是原障碍或 X 反例**。全部公式精确，无模态截断、数值或符号计算。

取固定原 \(k,d\) 和常数 \(c\ne0\)，在真实 \(\mathbb R^3\setminus\{0\}\) 上取
\[
 U_+(x)=p(x)+c\frac{e^{ik|x|}}{4\pi|x|}.
\]
源完整已知：分布意义 \(LU_+=-c\delta_0\)，原实分支的 FF4 为常数 \(c\)。复化时写成二重覆盖
\[
 Q(z)=z_1^2+z_2^2+z_3^2,\quad \zeta^2=Q(z),\quad
 \mathcal U(z,\zeta)=e^{ikd\cdot z}
                  +\frac{c e^{ik\zeta}}{4\pi\zeta},\qquad Q\ne0.
\]
它在每张局部支上满足同一个复化 Helmholtz 方程。取 \(0<\varepsilon<1/2\)，从真实基点 \((1,0,0)\) 沿 \((1,iu,0)\)、\(0\le u\le\sqrt{1-\varepsilon}\) 到达闭路的起点，再走
\[
 z(t)=\bigl(1,i\sqrt{1-\varepsilon e^{it}},0\bigr),
       \quad0\le t\le2\pi,
\]
其中这一平方根取 1 附近的单值支。该 \(z(t)\) 确是闭路，而 \(Q(z(t))=\varepsilon e^{it}\) 绕零一周，所以携带的 \(\zeta\) 变号；逆走首段后回到同一真实基点的另一 germ。此后的真实分支为
\[
 U_-(x)=p(x)-c\frac{e^{-ik|x|}}{4\pi|x|}.
\]
原 \(p\) 完全未改；散射部分变成 incoming，\(LU_-=+c\delta_0\)。特别 \((\partial_r-ik)(U_--p)\) 有非零 \(r^{-1}e^{-ikr}\) 首项，不能调用出射 Rellich。这个例子的**真实**穿孔域上没有这种非平凡绕行；变支发生在明确给出的**复**路径上，不能拿它证明实际实曲圈的 monodromy 非零。

模型把遗漏条件说清楚：原出射 germ 的实远处性质，并不是其复延拓覆盖上每一支的性质。若用复壁、Schwarz 函数或 C140/C142 类型复曲线把一个反射链带回无穷远，必须另外证明回到原物理支，且未改变有效源与原壁条件。即使新支仍出射，同一入射 \(p\) 本身也不识别响应；还须同一完整直接问题，或已知同一完整远场。C078 的精确 outgoing 紧化只适用于已识别的实际出射支；不能先给任意回返支套上该结论再用它证明支相同。

**nodal-divisor 路线也没有绕过定义域。** Logunov–Malinnikova，arXiv:1506.08041v3，Theorem 1.2 和 §6，给在整个球内调和、具有**相同完整零集**的两个实函数之比的解析非消失延拓与导数估计。其 Helmholtz 迁移可以明确写为
\[
 (\Delta_x+\partial_t^2)(e^{kt}w(x))
       =e^{kt}(\Delta_x+k^2)w(x)=0.
\]
这只在 \(w\) 原已满足 Helmholtz 的域乘区间上成立。若取两个常相位实分量，仍须先有完整邻域解、相同完整零集；两共同零墙不够。定理也不使解析比值成为常数，不提供原平面源上界。[原文](https://arxiv.org/pdf/1506.08041v3)

Fernández-Bertolin–Gröchenig–Jaming 的 Theorem B 同样从交点处已有**完整域内解**出发，排除无理角；不是从一侧解制造延拓。e069 当前留下的正是有理角，不能用其正文中直观的“continuation”措辞增强定理的前件。[原文](https://arxiv.org/pdf/1711.05520v2)

**真正还缺的独立箭头。** 若能从原 X 的完整几何推出一条合法的同分支复零集／反射传播链，产生真实点 \(x_n\in E\)、
\[
 |x_n|\longrightarrow\infty,\qquad U(x_n)=0,
\]
则原系数一平面与出射估计 \(U=p+O(|x|^{-1})\) 立即矛盾。这是一个明确的“零集逃逸”消费者；**局部延拓、闭圈单值性、或隐藏场粘合都不单独推出该箭头**。旧 polyhedral 论文的平面反射传播正有这种结构；其纠正版路径选择不能替代一般曲壁的传播步骤。

目前没有找到能从完整原源支付这种逃逸、或另一条与 \(p\) 不相容条件的曲壁定理。把“跨材料全路径延拓＋原支辐射＋必有逃逸”直接写成 worker 的待证前件，会把中央困难原封不动搬进任务。故此次**不建议新派一个泛称 global monodromy 的证明轮**。重新打开的实际条件是：取得一个能独立检查的三维几何延拓／传播机制，明确其奇集、所有路径、原支识别，以及怎样迫使原复零集到达出射远区；只证明一个解析 collar 或重复周期固定点不满足此条件。

**与指定历史接口逐项对齐。**

| 已完成输入 | 此次保留的正面作用与未付转换 |
|---|---|
| C078–C080 | 完整物理强迫、出射解析表示及有限响应控制全部保留；没有给任意反射返回支的出射性，也没有全 CB 的新解析域。 |
| X 完整谱源像卡 | 全空间、全部源与两侧混合秩一保留；单场延拓并不令交叉源消失，原 \(p=f_1+f_2\) 没有被另一个独立条件否定。 |
| C084 完整 filled-block 重组 | 对已匹配对的合法整块选择已经支付实际粘合；CB 的单个 filled block 内不能逐 hidden 边或逐延拓支换场。 |
| C131／T036 | 完整供体移植迫使匹配；另有不匹配才成排除。反射所得辅助支未被识别为它要求的完整实际供体，原 X 又已假设同数据。 |
| C087 REQ3／REQ4 | 完整源式、共振修正及指定两复源排除均保留；延拓可能多值不把任意实际壁源变成该指定源族。上方单点模型只是 radiation-branch 检验，不取代 C087 原结论。 |
| C093–C095 | 完整原平面＋共同远材料＋所有返回的自洽双壁成功保留；单凭单位入射、出射和分别零壁的普适禁止不成立。历史无暴露 X 圈，不能反驳 X 专属逃逸命题。 |
| C140/C142 与最新 finite-source 卡 | 条件全复域／增长刚性按原范围保留；偏心源的移动复特征锥说明不能从有限实奇点或局部紧化偷换到整个乘积域。 |

**primary-source／本轮 reader 账本。** 本报告不继承他人原件全文阅读，不修改主覆盖账或 SURVEY。

| 对象 | 本轮实际读取；用途／边界 |
|---|---|
| 指定 task、PROBLEM、OPERATOR 当前部分 | task 与固定 PROBLEM 全文；OPERATOR 当前授权／偏好及显示历史上下文。旧阶段时钟不执行。 |
| GUIDANCE／ROUTES／最新 2225 checkpoint | GUIDANCE 1–100；ROUTES 定向 U-X／源／反射段；checkpoint 当前开头、结尾策略与缺桥。长合并输出截断，不记整个 checkpoint／历史长尾全文。 |
| U_X_C078_C080_POSITIVE_INPUT_SCREEN；READER_APPENDIX | 两卡 107／80 行全读；初次合并显示不足处补读主卡 1–34。原 REQ2 P 本轮仅重读 1–39、183–209；旧附录中前轮 full-P 记录保留，未追加本轮全268行信用。C079/C080 原 P 不新增读取。 |
| X_SPECTRAL_IMAGE_HISTORY_AUDIT | 全120行卡；不是本人新读该候选 P。 |
| C131_T036_INTERFERENCE_INTERFACE | 定向1–72行主机制；末尾来源账本未完整补读，不继承 sub57 原 P／review 读取。 |
| RESTORED_C084_RECOMBINATION_INTERFACE；X_OVERLAP_MONODROMY_INTERFACE；C093_C095_POSITIVE_REUSE | 分别全90／81／90行卡。R019 原2044行与相应原审本轮未重读。 |
| C087_REQ3_REQ4_SCOPE_INTERFACE；C_FINITE_OUTGOING_DOUBLE_WALL_SEED_SCREEN | 前者210–249行；后者全199行（分段显示）。只据卡保准确范围，不追加其背后原 S/P/review 阅读信用。 |
| native e069、9c6765 | fact_get 完整 statement；未全 proof。native 2c982：完整 statement、proof §10 全文，其他 proof 只提取标题，不计阅读。 |
| Savina 1009.1262v1 | 复用原 PDF/text；文本275–540、820–1145，含主设置／完整公式、proof §4.1、§4.4末与§4.5、§5.1。未逐行核完整 reflected-kernel 级数。arXiv 当前只列 v1；窄查未发现需替换的勘误，不声称穷尽。 |
| Colton 1977 | 官方 Cambridge PDF 新保存并一次提取；6页／文本288行全文，Theorems 1–2 的证明均读；另看原PDF p.128–129核公式与前件。不是球谱数值调查。 |
| Ma–Qian–Wu–Zhang 2211.06836v2 | 官方 arXiv PDF 新保存；文本494–630与参考文献1190–1235，重点§4.1.2。页面核当前 v2（2023-12-23）。Morrey 原证明未取得，不冒称原证阅读。 |
| Logunov–Malinnikova 1506.08041v3 | 复用原 PDF/text；30–175与680–808，完整主范围及§6证明／讨论。未重读§§4–5全部引理；页面核当前v3。 |
| Fernández-Bertolin–Gröchenig–Jaming 1711.05520v2 | 复用原件，文本104–160、166–216：Theorem B前件及平面反射证明；不重复其全阶展开。页面核当前v2。 |
| 旧 polyhedral／corrigendum notes | math_0307004v2、math_0601406v1 两卡全读，只用于去重与逃逸机制比较；不追加两篇原证明全文阅读或调用未修正 Proposition 3.2。 |

新 PDF／一次提取文本分别位于 [Colton](../../literature/papers/Colton_1977_Helmholtz_reflection.pdf)、[Ma 等](../../literature/papers/Ma_Qian_Wu_Zhang_2211.06836v2.pdf)。PDF SHA256：Colton `cc4edbb69774e1da521bbe38b7ccd12be05edccfbc895ce9260a243e2ac4338d`；Ma 等 `8c536e2d0e3d04172e066c9c2458a3cb393c85514e2894fce164cb5d514e0aea`。复用 Savina PDF 为 `0e63b73f682052255740eab9faff69618bf3b924561dcf996edff86988e828d5`；Logunov–Malinnikova 为 `3c8efd1fce8dbd1cda5bfbf9bb10d30765005de0b55c5870042604cdf6dad50a`。哈希仅绑定来源。

检索先复用 SURVEY 与 GM，随后一次定向 theorem search 命中解析边界充分条件，web 只追反射／延拓原文和版本。Morrey/JSTOR 得到 HTML challenge，保存为 helper 来源记录而非 PDF；John 1957 的 AMS PDF 403、另一入口不可读，均未用作数学依据。没有将检索不相关、取件失败或本轮未找到消费者记成文献不存在。

本轮写入仅此报告、两份公开论文及其文本、helper 来源／页面记录。没有 worker assignment、fact_submit/gate、新 actor、数学计算、worker 私有记忆、GM／事实图／根策略／Goal 编辑、模型账户变化、其它项目／C158 或外部发布。上述新增条件综合与源模型均为 **ADVICE_ONLY**，若成为下游前件须经 worker／verifier。一般 N、例外 X、CB／SC 未由本轮闭合。
