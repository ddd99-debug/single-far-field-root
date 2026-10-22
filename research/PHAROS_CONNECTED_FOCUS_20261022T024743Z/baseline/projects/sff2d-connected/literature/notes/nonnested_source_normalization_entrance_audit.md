# 非嵌套对进入同源正规化方法：原件范围与第一缺口

2026-10-21；sub1 的限定历史／架构审读。固定 PROBLEM、当前 GUIDANCE；建议性质，**不是 native fact、独立数学验收或新的正 Mixed 质量证明**。未提交、计算、启动角色、分配工人、修改事实图／ROUTES／共享记忆或向外发布。

**结论：完整 R001 比较几何已提供一个容易漏掉的选芽接口。** 用其完整填充包络的实际源公式，可在至少一种颜色的暴露开弧上选到共同整个函数 \(H\ne0\) 的点；以另一件原障碍为源，即得到位于该源真实外域内的物理共同零芽。随后构造同一不可约分支、正规化、规范对数、原盘及有限到达的承重论证，只需要这个局部物理芽和完整原源，不需要第二张壁是一条严格包围源障碍的完整物理闭零壁。

须区分两种结论。**R005 C 的冻结定理及两份审查，字面上只接受严格嵌套对的正 Mixed 质量；没有已审的全非嵌套 C 定理可以直接引用。** 本次把其证明中真正使用的前件，与 R001 已审全几何逐项接合。未发现选定合格暴露芽之后还欠一个新的解析存在机制；欠的是把这个非嵌套适用范围明确写成并按实际依赖采用的入口包。不能把范围接续算作新的源不相容估计，更不能报成一般唯一性。

当前共同损失候选 GM d6277d4be8b00da4 仍 **UNVERIFIED**。即使以后获得接受，这个入口的直接消费者也只是该候选的原 \(S,\pi\) 上奇异测度结论；它不自动支付原端点半次矩、零 Mixed 质量或 C010 的完整源矛盾。

## 1. 准确对象：先固定颜色，再固定唯一的源与测度

设 \(D_1\ne D_2\) 是固定问题中的假想非嵌套等数据对，

\[
G_j=\mathbb R^2\setminus\overline{D_j},\quad
E=\text{共同流体 }G_1\cap G_2\text{ 的无界分支},\quad
\Omega_E=\operatorname{int}(\mathbb R^2\setminus E),\quad
\Sigma=\partial\Omega_E,\quad
X=\Gamma_1\cap\Gamma_2\cap\partial E.
\]

这里用 \(\Omega_E\) 表示物理填充包络，以免与复产品域混淆。R001 完整链给出：\(\Sigma\) 是有限分段光滑 Jordan 壁，\(X\) 是非空有限横截顶点集，每种颜色有非空暴露开弧；完整比较域为

\[
Q_j=G_j\cap\Omega_E.
\]

任意隐藏共同流体分支都保留在两个 \(Q_j\) 中。只有 \(U_1=U_2\) 于 \(E\)，**没有** \(U_1=U_2\) 于隐藏共同流体的前提。隐藏的另一壁弧若位于 \(G_j\) 内，不自动是 \(U_j\) 的零弧。以上均是 R001 已审 S3 的范围，既不要求 X0，也不要求所有隐藏交点有限。[G1–G2]

选定下节给出的颜色 \(j\) 和另一颜色 \(\ell=3-j\) 后，始终取

\[
D=D_j,\quad \Gamma=\Gamma_j,\quad G=G_j,\quad
q=\partial_{\nu_j}U_j,\quad \mathscr P=G\times G^*.
\]

所有 \(H,V,H^\#,V^\#\)、规范对数和全源积分，均用**完整光滑原壁 \(\Gamma_j\)** 与其原实际密度 \(q_j\)。不把有角的 \(\Sigma\) 当成此光滑源壁，不把 \(q_\Sigma\) 当成 \(q_j\)，不截断为一段暴露源弧。

选芽时可以在两种颜色中选择一次；选出 \(C,S,s_0\) 后，不能因某个端点或估计不便而换组件、换源、重新选整数或改用另一覆盖的概率。

## 2. 非嵌套选芽：完整包络源付掉了哪一笔账

R001 ACTIVE_FILLED_CELLS §8 已给出实际包络源接口：共同场 \(U_*=U_1=U_2\) 在 \(E\)，在完整 \(\Sigma\) 上为零，且

\[
q_\Sigma=q_i\quad\text{于颜色 }i\text{ 的暴露开弧},\qquad
q_\Sigma\in L^2(\Sigma),\qquad
F_{\rm old}(\theta)=-\int_\Sigma e^{-ik\theta\cdot a}q_\Sigma(a)\,ds_a.
\tag{1}
\]

在暴露顶点，两原梯度为零；弱源表示没有另加角点点源。这是该源公式的结论，**不是**关于原盘角测度的“所有角点都零质量”。两份 R001 首报明确检查了这个完整包络源接口。[G2–G3]

旧远场规范与本项目规范的关系为

\[
F_{\rm new}=c_kF_{\rm old},\qquad c_k=e^{i\pi/4}/\sqrt{8\pi k}.
\]

用 R001 S6 的整个源场及配对，把 (1) 代入同一有界积分配对，得到

\[
H(x)=\frac1{2\pi}\int_{S^1}F_{\rm old}(\theta)e^{ik\theta\cdot x}\,d\theta,
\qquad
\int_\Sigma q_\Sigma\overline H\,ds
=-\frac{\|F_{\rm old}\|_2^2}{2\pi}<0.
\tag{2}
\]

此使用只需已审 (1)、同一原 \(F\) 非零以及 \(q_\Sigma\in L^2\)，不需要 \(\Sigma\) 光滑。R001 S6 原文的配对写在完整原壁上；**(2) 的包络版是本次明确列出的接口组合，不冒称原文另有一条已编号、已验收的非嵌套正规化定理。**

有限顶点不能承载 (2) 的弧长积分。因此至少有一种颜色 \(\ell\)、一点 \(x_0\) 及一个足够小的开弧

\[
A\subset(\Gamma_\ell\cap\partial E)\setminus X,\qquad
A\subset G_j,\quad j=3-\ell,
\]

使 \(H(x_0)q_\ell(x_0)\ne0\)。可缩小到二者都不为零的弧。这里没有证明“任意预先指定暴露弧都满足 \(H\not\equiv0\)”；如果事先锁定的弧恰有 \(H\equiv0\)，M004 的 \(V/H\) 入口不能直接用于它。存在性选芽与对任意选芽的断言必须分开。

在 \(A\) 邻域，\(U_j\) 是自身真实流体内的解析 Helmholtz 场。从 \(E\) 一侧取等场极限，有 \(U_j|_A=0\)，其真实 Cauchy 迹与 \(U_\ell\) 的对应迹一致。非零 \(q_\ell\) 允许选择一个梯度非零的实投影，故该弧是解析零弧；R002 INTERFACE_CHECK 的更强 signed-radius 引理也覆盖临界零点，但本次选择可避开它们。

于是 \(A\) 在 \(\mathscr P\) 内复化成两相 \(U_j,U_j^\#\) 的共同零芽，两个特征坐标导数均非零。等远场还使两原源的整个 \(H_i\) 都等于上式同一个 \(H\)；这只识别整个源场，**不识别原密度，也不识别隐藏流体中的总场**。[G3, L, R7A §2]

这就是严格嵌套原稿中“在完整外壁上做非零配对，选 \(H\ne0\) 芽”在非嵌套分支的实际替代。整个包络只用于支付这次选芽；后续源仍是原 \(q_j,\Gamma_j\)。

## 3. 精确蕴涵图

下表的“已付”指可由所列**完整历史已审条款**作此接口组合，不表示本报告替它创建了新 native fact。“字面范围”与“证明实际消耗”分开，避免削掉已有正面内容或扩大旧审查。

| 箭头 | 原本所需的完整前件 | 非嵌套对中怎样支付／真实边界 | 来源与状态 |
|---|---|---|---|
| 原等数据对 → 实际暴露弧 | 同一固定单位平面、两完整光滑 Jordan 壁、只在 \(E\) 等场；完整 \(\Sigma,Q_j,X\) | R001 全几何给有限暴露图与两色开弧，隐藏流体仍在完整 \(Q_j\) 内。 | G1–G2；原审查已覆盖非嵌套。 |
| 暴露弧 → **可用**物理共同零芽 | 弧在另一障碍真实外域；从 \(E\) 得零迹；还须 \(H\not\equiv0\) 于所选芽 | 任意合格暴露弧的零迹已成立；不能仅凭“\(H\) 整且不恒零”推出其在该弧非零。完整包络 (1)–(2) 允许在选芽阶段选择 \(Hq_\ell\ne0\) 的弧。 | G2 §8＋G3 配对＋L 局部入口；明确组合，非新估计。**若坚持一个未经检查的指定弧，这是第一处可能缺前件的箭头。** |
| 共同零芽 → 原不可约行列式组件 \(C\) | 完整实际单源的 \(\mathcal D=VH^\#-V^\#H\not\equiv0\)，芽上 \(H\ne0\)；不以任意行列式根代替共同零芽 | M004 §2 的非零行列式结论本身适用于任一实际非空单障碍；四频率论证不用第二闭壁。选择携带该芽的全局约化不可约组件，\(H\vert_C\not\equiv0\)。 | L §§2–3；C-R1 §3.3，C-R2 §§1–2。 |
| \(C\) → 同一连通正规化 \(\mathfrak n:S\to C\) | \(C\) 是 \(\mathscr P\) 中完整的约化不可约解析曲线；有限局部分支构造 | 正规化只在**复产品内部紧集**上 proper；奇点处分支分开。不得把局部 collar、开子曲面或新延拓曲面替成原 \(S\)。 | L §3；C 附录；C-R1 §3.4、C-R2 §2。无完整物理闭零壁前件。 |
| \(S\) → 规范 \(R\)、双相全源恒等式 | \(H\vert_S\not\equiv0\)，所选开放芽上 \(R=4\pi V/H=\ell\)，\(e^\ell=P\)，物理实基点校准 | 恒等定理与商去极点给 \(e^R=P=(z-a_0)(w-\bar a_0)\)，\(V=HR/(4\pi)\)、\(V^\#=H^\#R/(4\pi)\)。只需开放共同零芽，不需闭合或绕源。 | L §4；e4 的明确条件 1–2及结论也覆盖此分析步骤。 |
| \(R,S,s_0\) → 原普适盘 \(\pi\) | 两坐标非恒定、\(a_0\in D_j\)、\(0<\rho<\operatorname{dist}(a_0,\Gamma_j)\)；同一物理芽上的 \(s_0\) | 原解析物理弧保证坐标非恒定；\(\rho/(z-a_0)\) 给有界非恒定全纯函数，支付盘型普适覆盖。固定 \(\pi(0)=s_0\)，不以局部盘重置均值。 | A3 §1；C 附录及两审查的 uniformization 条款。 |
| 原盘 → 有限端点、原 \(\mu\)、源面支撑 | 原 \(R\) 与有界非零坐标函数；Fatou／角唯一性；**完整正规化**的内部紧集 properness；全源单侧迹 | \(Z_b,W_b,R_b\) 在同一个 \(m\)-满集有限；至少一坐标在原 \(\Gamma_j\)。\(\mu=\beta_*m\)，不换 exhaustion law。尾段 \(R-L_0=2\pi in\) 固定真实有限整数。 | A3 §§2–5；C-R1 §§4.1–4.2、C-R2 §3。字面正文用嵌套记号，承重步骤只用表中入口。 |
| 原到达 → Mixed collar／角点处理 | 固定全局检测器 \(F=\partial_z^{m-1}\mathcal D\) 及两导数不恒零；单侧源正则性；原源边缘支配 | 局部物理芽即支付固定 \(m\) 及导数非平凡性；角唯一性支付原 \(\mu\)-零例外集。Mixed 上得到同分支、同整数、整片单侧 collar。角点另用固定 \(C^2\) 方向定理。 | MC §§1–4；C-R1 §§4.3–4.4、C-R2 §4；R7B-R §1。 |
| 该接口 → \(\mu(\mathrm{Mixed})>0\) | 原 \(\mu\)、完整双相源式、源环面紧性、good-corner 方向、整个反射 Helmholtz 对、规范 \(R\)、物理基点 \(z_0\in G_j\) | C 的高层角点／有限临界集／加权矩链，入口后未再用完整第二闭零壁；corner-only 缺陷 \(2g(z_0)>0\) 只需物理基点。**冻结陈述和审查仍仅是严格嵌套版。** 非嵌套应用须显式采用范围组合。 | C、C-R1、C-R2、C-AD；本次定位证明实际消耗，不另证正质量，不称“R005 已审一般 X2”。 |

从“已按 (2) 选到合格实际暴露芽”到 \(S,R,\pi\) 的路径，没有查到仍需完整严格包围壁才能成立的分析步骤。端点支撑也不是 e4 对任意非恒定曲面映射的自动结论：它仍需本表中完整 \(C\) 的正规化 properness。只给局部曲面或任意 \(j:\Delta\to S\)，不足以获得源面支撑。

这里第一项**数学上未支付的终端箭头**是原完整源式在这些原到达上产生不相容性，例如推出 \(\mu(\mathrm{Mixed})=0\) 以消费 C；不是“有没有局部物理芽”或“能否把有限端点代入源公式”。范围组合尚未成为本项目事实，与这个真正的源排除缺口是两本账。

## 4. 哪些地方确实用了完整包围壁

| 历史用途 | 是否需要完整严格包围的第二物理壁 | 此处如何处理 |
|---|---|---|
| 完整层表示、\(U^{ii}=0\)、整个 \(H,H^\#\)、\(V,V^\#\) 的单侧正则性 | 需要的是**第一张源壁完整、光滑、Jordan**，不是闭合的第二零壁 | 保留 \(\Gamma_j,q_j\) 全部，不能改用开弧源或有角包络源。 |
| M004 外壁非零配对／起始芽 | 原稿用完整 \(\Gamma_+\) 和等 \(F\) 选到 \(H\ne0\)；只给一个任意零芽尚不足以支付非退化 | 用已审完整包络源 (1) 作 (2)，然后选择颜色与弧；后续仍用原完整 \(\Gamma_j\)。 |
| 第二壁全部解析、整个环域、夹在两壁之间的辅助完整 Green 轮廓 | **需要**完整壁／严格分离几何；R007 A001 §§1、3 这部分不能照搬 | 只承认暴露开弧局部解析；不能用一段弧替代完整夹层轮廓，更不能经过隐藏流体认同两场。 |
| 行列式非零、正规化、去极点、盘型、固定检测器、有限到达与 good-corner 机制 | 第二壁只通过局部真实共同零芽、非零 \(H\) 与物理基点进入 | 沿用上表，不要求完整 oval 返回、全局坐标有限度或无穷远紧化。 |
| R007 A002 的单源混合参考函数在内侧坐标整个延拓 | 用完整原源的 \(ii\) 恒零式及准确 cut／路径，不用第二闭壁 | 保留此正面工具。它延拓参考函数，不能把 \(U^{ie}\) 置零，也不把原 \(S\) 换成延拓曲面。 |
| R007 A001 接触等价与 B002 的 \(\Delta\ne0\) 局部继续 | 用**已经存在**的实际 regular mixed collar、同 sheet、两相与真实历史；不是闭 oval 自动提供 collar | 条件继续可作为局部工具；原审查未声称非嵌套全局覆盖或 \(\mu(E_{\Delta\ne0})=0\)。 |

R007 A002 的两原源比较还需其真实共同域与相容 lifts。可以保留同 \(F\) 给出的 \(H_1=H_2\)，但不把其嵌套的 \(G_+\times G_+^*\) 全域比较，逐字改成 \((G_1\cap G_2)\times(G_1\cap G_2)^*\) 每个分支上的物理等场。与本次入口无关的完整双壁运输不作为前提。

## 5. 边界对象及两种测度不能混同

| 对象 | 所在位置及已付处理 | 不允许的推论 |
|---|---|---|
| 普通物理源边界点 \(b\in\Gamma_j\) | \(\Gamma_j\) 自身始终光滑；\(q_j\) 和完整单对数源式有规定的一侧迹。 | 不能删除混合参考项；不能从 \(C^\infty\) 推跨壁全纯或内侧物理场认同。 |
| 暴露交点 \(x\in X\)／\(\Sigma\) 几何角点 | 两光滑原壁横截，\(q_1(x)=q_2(x)=0\)。R010 五阶条件、R011 完整胞腔计数约束此物理图。 | 它不是全部复源 corner arrivals。有限 \(X\) 不推出所有 corner／endpoint 质量零。 |
| 复源 Mixed 到达 | \(b\in\Gamma_j,c\in G_j^*\)，或反射情形；一般不是 \(c=\bar b\) 的物理点。已有原测度几乎处处 regular collar。 | 不换成物理对角；完整混合参考项、弧项、真实整数不能删。继续图穿源壁不会抹去原 \(S,\mu\) 的到达。 |
| 复源 Corner 到达与 graph-critical 点 | Corner 为 \((b,c)\in\Gamma_j\times\Gamma_j^*\)，含连续非对角点。检测器临界例外靠非恒零全纯函数的角唯一性；C 的高层临界集另为 \(\{H=H^\#=0,H_zH_w=0\}\)。 | 有限暴露交点不控制整个乘积；全共同零集 \(H=H^\#=0\) 不因此离散。C 的有限性只用于所写附加临界条件及高层集中。 |
| joint infinity／无界真实 sheet | 有限到达只给 \(m=d\theta/(2\pi)\)-几乎处处有限；联合逃逸仍可能在 \(m\)-零集或非一致可积尾部发生。 | \(m\)-零不等于 Herglotz 奇异测度零；R008 有限双坐标基底的 \(R\) 界不是全局 properness、统一 sheet 界或端点矩。 |

原源边缘支配的准确形式为

\[
\nu_z(B):=\mu\{Z_b\in B\subset\Gamma_j\}
\le\omega_{G_j}^{z_0}(B),
\]

另面同理。因此有限 \(X\subset\Gamma_j\)、有限实际 \(q_j=0\) 源点、任意可数源点集的对应源面逆像是原 \(\mu\)-零。这里还用了**已经建立的**原 \(\mu\) 和边缘支配，不能仅用“交点有限”。非对角 corner 点对可以没有任何坐标在 \(X\)，不被这个结论删除。[GA；C-R1 §4.3；R7B §7.2]

物理源对角零质量在 GA 另依赖 M008 的物理对角 barrier；C 的两审查明确没有把该额外 barrier 纳入它们的新接受范围。本报告不借 C 双审给旁支升级，也不需要它来支付入口。

R010 已审正交五阶约束、R011 一般非嵌套的每色恰 \(m=|X|/2\) 个完整胞腔，以及 **X0 额外前提下**的严格谱／面积界全部保留。它们不提供 \(\mu\) 的角点零质量；不能以双色不交装填删去一般隐藏流体。[T10–T11]

## 6. 当前原生结果与候选的真实消费者

| 对象 | 实际可调用范围 | 由本次入口得到什么／仍欠什么 |
|---|---|---|
| e4c1af8963ee1d40 | 明列固定完整源、非恒定 \(S\to G\times G^*\)、行列式恒零且 \(H\vert_S\not\equiv0\)、开放物理共同零芽和**给定原普适盘**。不要求完整第二 oval、有限端点或 corner-only。结论为同盘 \(\sigma_z^s=\sigma_w^s\)。 | 本表入口支付这些存在前件。e4 自己没有证明非嵌套对产生 \(S\)；入口实际采用后，无需为嵌套记号重证 e4。 |
| f783607d295976c1 | (1)–(2) 是实际单源的指定角紧集／半平面闭子扇区诊断；(3) 对合格 \(R\) 给完整源因子与 \(P_n,M_n\) 的准确匹配，\(n=(R-2\operatorname{Log}r)/(2\pi i)\)。其原 \(S\) 说明保留 0e9 的严格嵌套接口。 | 在已构造的非嵌套 \(S\) 上、落入指定区域的点，可用一般单源恒等式代入**实际** \(R,n\)。它不建立组件，不保证 \(n=0\)，不把乘积根放进 \(S\)，也不提供端点矩。 |
| GM d6277d4be8b00da4 | 作者完整候选，UNVERIFIED。承重条件为同源非恒定正规化组件、\(H\) 非退化、开放物理共同零芽与原盘；目标为 \(\sigma_z^s=\sigma_w^s=0\)，包括弥散奇异质量。未把完整第二 oval 拓扑作额外前件。 | 若将来按同一范围接受，入口包可将其用于此选定组件，关闭**该组件的 common-loss 障碍**。这是具体消费者；不先用未验候选支付箭头。“second complete zero-wall germ”应明确为来自第二张完整原壁的局部芽，不能读成整壁包含于 \(G_j\)。 |
| 0e9e4b0317bb0e20 及原端点矩工作 | 0e9 明列严格嵌套与供给接口；原测度转移保留完整 \(E_B\) 余项、绝对连续性／熵和等附加条件。 | 不能以本次入口自动删掉陈述中的几何前件，也不能把零 \(\sigma\) 当半次坐标矩。若用于新范围，须明确采用相同接口下的准确分析条款。原矩问题由现有 max3 工作处理，本报告未解决。 |

共同奇异损失为零与角概率 Mixed 质量是不同问题。已有谐和缺陷恒等式区分“坐标对数的奇异损失”与“有限 Mixed 端点上的 Green 值贡献”；前者消失不强迫后者消失。普通端点仍可贡献相应均值，对数级控制不提供所需半次坐标矩。

若要由此终结所选非嵌套分支，须有真实源排除消费者，例如在本表同源／同组件范围内推出 \(\mu(\mathrm{Mixed})=0\)，与准确采用的 C 正质量链冲突；或另给保留全部源项、端点、实际 sheet 与联合逃逸的直接矛盾。R007 的 \(\Delta\ne0\) 局部继续没有给零质量，\(\Delta=0\) 区也未自动消失；C010 即使在其额外完整环路条件下仍保留源补偿。缺这些后续论证，就只是把条件估计接入更多实际几何。

## 7. 唯一值得写入后续采用包的入口命题

**非嵌套实际源入口（待明确采用／必要时原生 gate；本报告不提交、不分配）。** 对固定 PROBLEM 的任一假想不同非嵌套等数据对，存在有序颜色对 \((j,\ell)\)、一点 \(x_0\in(\Gamma_\ell\cap\partial E)\setminus X\) 和包含它的小暴露弧 \(A\subset G_j\)，满足 \(H(x_0)q_\ell(x_0)\ne0\)。任取 \(a_0\in D_j\)、\(0<\rho<\operatorname{dist}(a_0,\Gamma_j)\)，使用 e4 接受陈述中完整的 \(J,E,E^c,l_a,l_a^*\) 定义，以完整原 \(\Gamma_j,q_j\) 构造 \(H,H^\#,V,V^\#\)，则：

1. \(A\) 给出实际物理 sheet 上的双相共同零芽；其行列式组件 \(C\subset G_j\times G_j^*\) 约化不可约，且 \(H|_C\not\equiv0\)。
2. 取该**完整**组件的连通正规化 \(\mathfrak n:S\to C\)，其在产品内部紧集上 proper。同一曲面有规范全纯 \(R\)，满足 \(e^R=(z-a_0)(w-\bar a_0)\)、\(V=HR/(4\pi)\)、\(V^\#=H^\#R/(4\pi)\)，亦即 \(p=Q^+\)、\(p^{-1}=Q^-\)，其中 \(Q^\pm\) 是 f783 (3) 的完整原源积分。在原物理芽上 \(R=\log|z-a_0|^2\)，且 \(z(s_0)=x_0,w(s_0)=\bar x_0\)；两坐标非恒定。
3. 以该物理基点固定原普适盘 \(\pi:\Delta\to S\)。原三元端点 \((Z_b,W_b,R_b)\) 在共同 \(m\)-满集有限；\(\mu=\beta_*m\) 支撑于原 source faces 的并，保留 Mixed 与全部 Corner。原源边缘受 \(G_j\) 调和测度支配；有限源点逆像零质量，真实 sheet 和完整源单侧关系保留。

不在该入口命题里夹带正 Mixed、零奇异测度、端点半次矩、零 Mixed、有限全局度或一般唯一性。其具体作用是让 e4，以及将来若接受的共同损失定理，有**从完整非嵌套几何明确绑定的实际消费者**；不是再次证明这些条件定理。所需材料在 G1–G3、L、A3 与 C 审查接口中逐项列明，关键组合是 (2)。本次未发现还需新物理输入的更强入口。

不建议另起“重证 positiveMixed”任务。若 main 后续确需非嵌套范围承重，可把入口作为完整应用包的一部分处理；若暂只研究供给接口下的 common-loss／矩问题，无需为形式范围另造一轮工作。

## 8. 固定来源、审查绑定与阅读账本

历史镜像始终是本项目 materials/rethlas-history-20261021/repository.git，固定树 **a3331d9111f12cbdccee1ec8171929016b26866d**。下表路径省略统一前缀 research/CB2D_UNIQUENESS/rounds/。同行仅写文件名者沿用该行已写目录；R7 行仅写目录名者相对 R007/results/frozen/，T10／T11 同理相对各自轮次的 results/frozen/，C-R 行相对 R005/results/reviews/corner_scope/。树＋该展开规则固定确切对象；SHA256 按实际裁决／首报绑定记录，不把 hash／冻结标签当证明。未巡查其他项目或分支。

| 键 | 原件与对应审查 | 本次实际阅读范围 |
|---|---|---|
| 入口笔记 | literature/notes/m_boundary_control_audit.md；planar_positive_history_coverage.md | M 边界审读全文 123 行；覆盖笔记主体及来源／阅读表，组合输出少量截断处不作独立证据。本次承重 G/C/R7 另读原件。前一笔记用旧 commit，本次重新定位到指定树。 |
| 固定任务 | 项目 PROBLEM.md、expert_guidance/GUIDANCE.md、OPERATOR.md | PROBLEM、GUIDANCE 全文；OPERATOR 当前授权及语言部分。长历史输出截断，不作当前指令／数学依据。helper home 无这些文件，读取两级上方同一项目。 |
| G1 | R001/results/math/C/BOUNDARY_ORDER_AND_TRANSFER.md；EXPOSED_GEOMETRY_DRAFT.md | 两份全文。旧稿“BO 缺失”已被开头及完整 BO 正文取代。不重新执行其证明。 |
| G2 | R001/results/math/C/ACTIVE_FILLED_CELLS.md | 全文，特别 §§3–8；使用完整包络与真实源，不只读摘要。 |
| G1–G2 审查 | R001/results/reviews/pde_review/FIRST_REPORT.md §5；R001/results/reviews/physics_review/FIRST_REPORT.md S3 | 两个 S3 范围、全 \(Q_j\)、隐藏流体及包络源段；报告其余部分不登记为本次全文重审。 |
| G3 | R001/results/math/B/MONODROMY_SOURCE_PAIRING_001.md；同轮两份 FIRST_REPORT 的 S6 | 原稿全文；PDE S6 全段；physics S6 的配对、范围及闭环警示。只用整个 \(H\)、全远场配对及非零性，不再做径向闭环课题。 |
| L | R002/results/math/M_GLOBAL_LOG_LIFT_004.md | 全文；单障碍 determinant lemma、外壁选芽、商去极点分开审读。I/INTERFACE_CHECK.md 未另逐页重读，局部入口沿 C 两报告准确重建使用。 |
| SRC（依赖绑定） | R002/results/lanes/I/INTERFACE_CHECK.md；R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md；R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md；R002/results/math/M_DIAGONAL_CORNER_BARRIER_008.md | 本次未重读这些完整原稿；由 C 的 DEPENDENCIES、两实际报告及起始 M 边界审读核对其准确承重条款。不是借这些文件的其他作者段落扩大接受。 |
| A3 | R003/results/math/M_ANGULAR_ARRIVALS_001.md | 全文；消费 bounded-coordinate、盘型、角极限、内部 properness、真实 sheet；反射拓扑不另展开。 |
| GA / MC | R003/results/math/M_GENERIC_SOURCE_ARRIVALS_003.md；M_MIXED_COLLAR_004.md | 两份全文；核对原测度支配、旁支对角 barrier 范围，固定检测器、真实 collar 识别、corners 不在 Mixed 图定理内。 |
| 角点／缺陷（依赖绑定） | R003/results/reviews/final_source_scope/frozen/M_CORNER_ORIENTATION_005_v2.md；同目录 M_HARMONIC_DEFECT_006.md | 原件本次未另逐页重读；C 的冻结依赖与两审查明确覆盖所需固定 \(C^2\) 方向和原角测度缺陷条款。不恢复旧 \(C^\infty\) corner wording。 |
| C | R005/results/reviews/corner_scope/frozen/C_CORNER_EXCLUSION_CANDIDATE_004_v2.md；同目录 DEPENDENCIES.md | 全文。候选 SHA256 b856878f894902e69864163a3562f9f5e6eb9c2ba9b390b88d0d23e14624fafb；不重证 C。 |
| C-R1 / C-R2 / C-AD | R005/results/reviews/corner_scope/R1/FIRST_REPORT.md、R2/FIRST_REPORT.md、ROOT_ADJUDICATION.md | 两首报的陈述、主要承重重建与结论及裁决。首轮长输出截断，补读 R1 128–140、137–171，R2 150–245；不冒称本次另作全链验收。R1 hash f9616ac5a541c753f654132c3fd707dbdebace50ae203e0984276a89a640ca1a；R2 6812876bc941d51e80a9ccce358327019ade58021e496efd6e7c41e173ca1246。原两份各审完整 C，非分半链。 |
| R7A / R7A-R | R007/results/frozen/A_001/A001_FULL_SOURCES_AND_CONTINUATION.md；R1_CONTACT_001/FIRST_REPORT.md | A001 23–98、298–305、359–369 及标题／入口定位；首报 1–80。A001 hash 7f5a70a42934ebe39cff599975e24a024f950e4e1196cf2b807d1f86709736c5。未重读全部 Goursat 推导／非物理测试。 |
| R7REF | R007/results/frozen/A_002/A002_FULL_SOURCE_REFERENCE_TRANSPORT.md；C_REFERENCE_003/SOURCE_THEOREM_FIRST_REPORT_003.md | A002 1–145；C 最终版报告 1–100。最终原件 hash 113a00defc0448d26a53adb886920ccb07e11fb729041dff775f4d5c92066a21；不同于早期 R1 版本。保留 \(\lvert A\rvert+\lvert B\rvert>0\) 的商定义勘误及未作跨壁继续的限制。 |
| R7B / R7B-R | R007/results/frozen/B_002/B002_SOURCE_REGULARITY_ATTACK.md；R1_B_CONTINUATION_003/FIRST_REPORT_003.md | 已有本地固定副本 1–60、188–200、392–450；原树首报 1–65、365–末。副本与指定 Git 树内容实际 SHA256 均为 8aced93273301cb983a9c1fe43b99ee5e7529a8e4740601ff63ef74068e229cb。核对实际 collar、有限 \(q\)-零边缘事实、\(\Delta\) 退化与原 \(\mu\) 不变。 |
| R7SC | R007/results/frozen/C_SOURCE_CLASS_005/FIRST_REPORT_005.md | 1–60、390–430。绑定 B003 与最终 MAIN004：B003 hash e1b800c05e1d31de7f75836e4a1180452966b66c48de6b7e520c7259fa7f96e0；MAIN004 707a755834287d7b28b44f31a20f40581faa19319d5b7a2315df7847343fe75c。不把迹级消去变成邻域逆或零测度。 |
| T10 | R010/results/frozen/A_001/PERSONAL_DERIVATION_001.md §9；R1_002/FIRST_REPORT_002.md、RECONSTRUCTION_002.md；MAIN_003/SCOPED_ADJUDICATION_003.md | 沿用先前覆盖笔记的确切读证范围，本次 MAIN003 全文。原稿 hash d3620966c590d2e79200d120eec66fb444724232fe1cfe4003a6e96dddaeb1e1；首报 fd2eb334c20c0b8210ff364e3a886181f97e73db23b3fa63077efe933f917e75。不把原件列名计为本次全文重读。 |
| T11 | R011/results/frozen/A_001/PERSONAL_DERIVATION_001.md §§5–7；R1_002/FIRST_REPORT_002.md、RECONSTRUCTION_002.md；MAIN_003/ROOT_ADJUDICATION_003.md | 沿用先前确切已读范围，本次 MAIN003 全文。原稿 hash f995fb4e282e81262a6b88f55e41558d67a7f1c70dba50eee1adf3000960f131；首报 de51cf82a7b7b3e317ebd51a2bd4f85a6b4c54b6cf390ac70b9159285f60191d。 |
| 原生事实 | fact_get(e4c1af8963ee1d40)、fact_get(f783607d295976c1)；搜索返回的 0e9e4b0317bb0e20 | e4、f783 接受陈述全文，无证明重审；0e9 接口／结论陈述在搜索中核对。未提交。Pinned MCP 未传 project 参数。 |
| 新候选 | gm_get(d6277d4be8b00da4) | 完整 claim、statement、source-interface conditions、scope；长证明输出截断，**未作完整证明审查**，不因作者完成标识提升验收。 |
| 相邻工作 | operator_time_reversal_single_column_audit.md 1–115、245–277；two_color_joint_source_pairing_audit.md 定向几何定位；ROUTES／tasks 定向当前范围检索 | 只防止重复 O／R012／现有工人工作，不新增反演、极化、完整 oval 拓扑或端点矩方案。未读工人私有记忆，未改工人任务。 |

本次没有新增外部文献依赖；所需问题是固定历史证明的实际假设，而非另一条 Schottky-double／对合／度数文献路线。C093–C095 的正面局部输入／联合反馈保留为跨维数机制基准；没有引入其三维公式、构造或反例作为二维前提。

## 2026-10-21 15:32 UTC 状态补记（保留以上原 198 行）

共同损失结果现已原生接受为 **45afb76ace565c1e**，前驱 e4c1af8963ee1d40／f783607d295976c1；main 提供的接受时间为 15:21:42 UTC。本轮 fresh fact_get 已完整核对其接受陈述：在明确的完整实际源、所选组件、开放物理共同零芽及同一原普适盘前件下，\(\sigma_z^s=\sigma_w^s=0\)。因此上文关于 GM d6277d4be8b00da4 “仍 UNVERIFIED／若以后接受”的**当前状态**已过时；原文字节作为历史保留，实际调用以 45 的接受陈述为准，不把旧候选自动逐字等同于接受版本。

R001 完整包络配对选 \(Hq\ne0\) 芽、局部芽进入原正规化的正面组合及所有源／properness／原测度区别继续保留。按本次 main 明确指令，不因冻结 C 的嵌套记号自动安排重证或注册；新准确应用包只在实际承载下游定理时按其调用 gate。

45 不建立入口、原半次矩、零 Mixed 或唯一性。其原 Green／调和消费者和仍保留的完整源补偿见[零损失后的原源消费者审计](zero_loss_original_source_consumer_audit.md)；本次没有修改上述历史数学范围。
