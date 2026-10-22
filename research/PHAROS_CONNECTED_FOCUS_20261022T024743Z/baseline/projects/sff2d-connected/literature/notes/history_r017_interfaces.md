# R017 历史接口审计：二维承重命题与首个未证箭头

2026-10-21。性质：阅读与证明架构建议，**不是本项目原生事实，也不是新的独立验收**。没有证明新命题、运行数学计算、启动其他角色、提交事实或修改共享记忆。固定目标仍为项目 PROBLEM.md；本报告不替换它。

结论先行：R017 留下的是二维接口、一般有限性部分结果和若干限定子类排除。一般严格嵌套 N2、完整二重核子问题 N2[2]、非嵌套完整比较域 X2、原源排除 X0、同源对数覆盖路线 M 均未闭合。R001 的完整比较域保留了隐藏有界流体；R017 的四实相位论证没有把一般 N2 化归到二重核。最值得保留的一般成果是完整 Jordan 比较域分解及 R013 的有限同数据原纤维，二者均未排除第二件孤立材料。

## 1. 精确版本、读取边界与证据等级

已读当前 PROBLEM.md、expert_guidance/GUIDANCE.md、materials/launch-20261021/START_HERE.md、materials/rethlas-history-20261021/START_HERE.md。R017 四个入口 REPORT.md、RESUME.md、PROOF_INVENTORY.md、REVIEW_SCOPE.md 均已全文读，再读相应冻结证明和下列实际审查报告，未把入口摘要当证明。

路径缩写仅为便于复查，所有来源均在本项目供应材料内：

- H = materials/rethlas-history-20261021/。
- R17 = H/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/，固定根提交 a3331d9111f12cbdccee1ec8171929016b26866d。
- G(commit):path 表示 H/repository.git 内的固定 Git 对象，不是另一项目路径。复查方式：git --git-dir materials/rethlas-history-20261021/repository.git show COMMIT:PATH。
- 下表 R001@… 等的相对路径从 research/CB2D_UNIQUENESS/rounds/R001/ 等相应轮目录继续。没有读取 worker-local memory。

| 来源键 | 精确证明、实际审查与本次读取边界 |
|---|---|
| **GEO** | R001@ce7d35d53c1c7ead4963a728ad03423a3107dbb8：results/math/C/BOUNDARY_ORDER_AND_TRANSFER.md、EXPOSED_GEOMETRY_DRAFT.md、ACTIVE_FILLED_CELLS.md 三份完整证明；实际 results/reviews/pde_review/FIRST_REPORT.md、physics_review/FIRST_REPORT.md 的 S1–S3 重建。旧稿头部“尚缺 BO”的暂时状态已由完整 BO 稿和审查补齐，不是 R017 仍欠的前提。 |
| **IFACE** | R17/input/references/R002_INTERFACE_CHECK.md 全文；R17/results/frozen/R_001/R001/PERSONAL_DERIVATION.md 全文，SHA256 41c3a4ecd6c7fea1d287fa9f62128f2a0d9f11444f1470c84df839be1c8d0991；R016@43412bc6f74a28d98507c17b6289978d88bbb53f：results/frozen/R_002/R002/TARGETED_REVIEW_002.md §3 实际重建完整源像/拼接；R17/results/frozen/R_003/R003/REVIEW_MATRIX.md 的 D01 只检查旧接口，不验收一般排除。 |
| **ANTI** | R17/results/COORDINATOR_ANTIPODAL_SCREEN_001.md，SHA256 e2154d805f8a88eee7b431729291177a4fc08f65afc1c9c35e1fb706c7fd4754；实际 R17/results/frozen/R_002/R002/TARGETED_REVIEW.md 全文，SHA256 4cdac084487e6e1453fbc8faf74dfc86a6a5edf61b8a5da99929303504ed8e1b。只有一份非作者限定分析重建。 |
| **WIND** | R17/input/references/R016_C001.md 全文；上述 R016 R_002/R002/TARGETED_REVIEW_002.md 全文，尤其 §§3–8、11–12。圆源连续包络有历史独立执行和解析尾估计，本次没有重跑；非线性样本及逃逸事件不在接受范围。 |
| **CHAR** | R17/input/references/R016_MAIN003.md、R016_REVIEW_SCOPE.md 全文；R016@43412bc6f74a28d98507c17b6289978d88bbb53f：results/frozen/R_004/R004/TARGETED_REVIEW_004.md 全文，指定 MAIN003 §§3–5。精确对象哈希见报告 §1。R001–R005 是同一审查角色的连续阶段，不是五位独立审查者。 |
| **FINITE** | R17/input/references/R013_MAIN002.md 全文，对应 R013@1a841a0ca7cee92917f34a6644e4f88534e65fd4：results/frozen/MAIN_002/PERSONAL_CONFLUENCE_002.md，SHA256 7e2308e8c48fc89308a53329821fe3b211259f79150c6ae2acc876d7a9e01f56。实际 results/frozen/R1_001/FULL_RECONSTRUCTION_001.md 与 R2_001/FULL_RECONSTRUCTION_001.md 均全文读；核对两份 FIRST_REPORT_001.md 的对象/裁决及轮级 REVIEW_SCOPE.md。两份重建覆盖 §§2–7 有限性和独立 §9 条件源计算，不接受唯一性或优先权。 |
| **C/M** | R005@54f7103bc5fbc3c21ac86265a8fd97f708f2b705：results/reviews/corner_scope/frozen/C_CORNER_EXCLUSION_CANDIDATE_004_v2.md 全文，SHA256 b856878f894902e69864163a3562f9f5e6eb9c2ba9b390b88d0d23e14624fafb；实际 results/reviews/corner_scope/R1/FIRST_REPORT.md、R2/FIRST_REPORT.md 两份完整全链重建。其 R002/R003 入口在两份报告中重建；本次未另行展开全部祖先原稿，不能声称完成新的全祖先独立验收。 |
| **MONO** | R001@ce7d35d53c1c7ead4963a728ad03423a3107dbb8：results/math/B/RADIAL_MONODROMY_BOUNDARY_001.md、MONODROMY_SOURCE_PAIRING_001.md、results/math/FAILED_RADIAL_CLOSURE_BRIDGE_001.md 全文；上述 R001 两份首报 S5–S6。 |
| **SOURCE** | R17/input/references/R001_FULL_SOURCE.md 全文；R001@ce7d35d53c1c7ead4963a728ad03423a3107dbb8：results/reviews/pde_review/SECOND_REPORT.md 的 S8–S9；FINITE 两份重建分别 §9/§8 重算完整源、两壁符号和二维辐射常数。R017 MAIN001 §1 对旧 ERRATA 的过宽归属已有更正，不能用该归属支付前提。 |
| **MOVE/WEIGHT** | R17/results/frozen/MAIN_002/MAIN002/PERSONAL_DERIVATION.md（SHA256 d8fcdf24784aba07bb807bbe6d85d52ddcd8edb541807f97d4f0455ff7edb666）、results/frozen/P_002/P002/PERSONAL_DERIVATION.md（3ea27cdb59c6107c66af1f783d04c115a148f521a9918a823c9d89416e5e2e9c）全文；实际 results/frozen/R_003/R003/CHALLENGE.md（ed6b7f9d6ae0e39ed42ef11f236d0391a95a8f2a6465dd27d2fa0be102de9a15）及 REVIEW_MATRIX.md 全文。另读 results/frozen/MAIN_003/MAIN003/PERSONAL_ADJUDICATION.md；其新离根余项及审查者 AUTHOR_ADDENDUM.md 不继承此前 PASS。 |

等级只表达**历史证据**：H2＝两份实际独立非作者在精确范围重建；H1＝一份限定非作者重建；A＝作者推导/诊断；D＝发现性近似或仅二手摘要。它们都不是 Pharos fact_id，本审计没有签发事实。H2 也不意味着整个文件、邻接命题或一般目标已验证。

## 2. 紧凑定理账本

共同记号：\(p=e^{ikd\cdot x}\)，\(U_j=p+s_j\)，\(\nu_j\) 指材料指向流体的法向，\(q_j=\partial_{\nu_j}U_j\) 是**该材料在原单位平面波下的实际完整源**。除明确加条件的行外，保留原题全部假设。“首箭头”是通向一般目标的首个未付推论，不是声称历史审查发现了定理内部错误。

| 精确陈述及必需假设 | 维数/范围 | 来源、历史等级 | 首个未证箭头；下游用途 |
|---|---|---|---|
| **L1 Jordan 与可达比较。** 原材料是其完整光滑 Jordan 壁的有界内部。\(E\) 为 \(G_1\cap G_2\) 无界分支；同完整远场只先给 \(U_1=U_2\) 于 \(E\)。不同同数据对的暴露交集 \(X=\Gamma_1\cap\Gamma_2\cap\partial E\) 有限且横截；无暴露共同弧或切触。共同流体角 \(\alpha\in(0,\pi)\)、\(\alpha/\pi\in\mathbb Q\)，交点两实际源均为零。 | 二维。有限阶证明中的 \(e^{kt}h(x)\) 三维调和提升是二维证明工具，不是导入三维障碍结论。 | GEO，H2，S1–S3 的实际范围。 | 几何有限性不排除双相本征场；不能推广为所有隐藏交点有限或隐藏场相等。为 N2/X2 完整分流提供入口。 |
| **L2 完整比较域二分。** \(\Omega=\mathbb R^2\setminus\overline E\)，\(Q_j=G_j\setminus\overline E\)。\(\partial\Omega\) 是有限分段光滑 Jordan 壁。\(X=\varnothing\) 时两材料严格嵌套；否则每个 \(Q_j\) 是有限个单连通 Lipschitz Jordan 单元，角为 \(\pi-\alpha\in(0,\pi)\)。每个单元 \(V\) 上 \(U_j\in H^1_0(V;\mathbb C)\) 的两实相位独立，故完整实 \(k^2\) 核至少二维。 | 二维；所有隐藏有界共同流体保留在 \(Q_1\cap Q_2\)。\(\Omega\) 可有角，通常不是原题允许的新光滑材料。 | GEO，H2。 | **X2/X0：** 原固定源须迫使至少一完整单元的暴露源迹不属于其完整核法向像。拓扑、重数至少二及两色相消都未支付它。 |
| **L3 完整源像等价。** 严格嵌套 \(\overline D\subset\Omega\)，\(A=\Omega\setminus\overline D\)，\(\Gamma=\partial D,\Sigma=\partial\Omega\)。令 \(K_A\) 为 \(H^1_0(A;\mathbb R)\) 中全部弱 Dirichlet \(k^2\) 本征函数。外壁弱法向 \(B_\Sigma:K_A\to H^{-1/2}(\Sigma;\mathbb R)\) 单射。同数据等价于 \(q_\Omega\in B_\Sigma(K_A\otimes\mathbb C)\)。内壁接口为 \(\operatorname{Tr}_\Sigma U_D=0\iff q_D\in T_-(K_A\otimes\mathbb C)\)，其中 \(T_-=\partial_{\nu_D}=-\partial_{n_A}\)。 | 已审用法为二维；任意完整重数、无内部非共振假设。 | IFACE；R016 R002 §3 的外源像/拼接为 H1，R002 内迹接口及 R017 整理按对应检查/作者范围保留。 | **N2：** 排除实际源落入完整法向像。等价本身未增原问题信息；任意源、截取双重态或倒置共振算子都不能替代。 |
| **L4 完整 rank-two 端点。** 再设 \(m=\dim_{\mathbb R}K_A=2\)，实基正常对 \(\Psi=(\partial_{\nu_\Omega}\phi_1,\partial_{\nu_\Omega}\phi_2)^T\)。同数据等价于整壁 \(q_{\rm vec}=C\Psi\)，**常数** \(C\in GL(2,\mathbb R)\)。保留全部零点及有限消失阶；只在双方全壁非零时有 \(\operatorname{wind}q=\operatorname{sign}(\det C)\operatorname{wind}\Psi\)。 | 二维，仅完整 \(m=2\)。\(m>2\) 用 \(2\times m\) 秩二矩阵，无可逆性或逐点零点同一结论。 | IFACE；拼接有 H1 前件，R017 R001 §§1–2 的具体整理仍 A，不把整稿标 PASS。 | **N2[2]：** 尚缺实际原源对任意几何的整壁常矩阵不相容性。法向像单射只禁开弧 Cauchy 零，不给逐点正常对非零。 |
| **L5 反向共同等距秩屏障。** 嵌套同数据对共同保持 \(g(x)=Rx+t\)，若 \(R^Td=-d\)，则完整 \(\dim_{\mathbb R}K_A\ge4\)。若 \(R^Td\notin\{d,-d\}\)，旧不同平面波原子论证也给至少四。 | 二维嵌套；无谱指标或源非零条件。排除共同移动 \(d\) 的 N2[2] 子类。 | ANTI，H1；反向加强为 R017 新增，非反向部分是旧机制复用。 | 无该对称的 rank-two 对、保持 \(d\) 的反射、更高重数、X2 均保留。没有一般唯一性推论。 |
| **L6 绕数排除。** 完整 \(m=2\)，\(\Psi\) 全壁非零且绕数非零，实际 \(q_\Omega\) 全壁非零且绕数零，则 \(\inf_{c\in\mathbb C^2}\lVert q_\Omega-c_1\Psi_1-c_2\Psi_2\rVert_\infty\ge\min\lvert q_\Omega\rvert>0\)。精确圆环 \(a=j_{1,1},b=j_{1,2}\) 有此失配，沿完整孤立 rank-two 锁定且双方不消失的连续路径持续。 | 二维条件定理及特定连通分支；路径不必一直对称，不是任意静态几何分类。 | WIND，H1；圆源非零有历史连续证书，本次不复算。 | 推广缺全壁零点和完整谱簇控制。源零、共同正常零或簇变化只是适用性边界，发生事件不意味着近根。 |
| **L7 C4 族 character 排除。** 规范坐标 \(k=1,d=e_1\)，\(b=j_{1,2}\)，\(\Omega_t=\{r<b-t\cos4\theta\}\)，\(D_t=B_{A(t)}\)，\(0\le t\le1.61\)，\(A(t)\) 由完整 ND 四分域基态为一确定。四分之一旋转 \(O\) 的 \(\Pi=(I-O^*+(O^*)^2-(O^*)^3)/4\) 满足 \(\Pi K_t=0\)，但 \(\Pi p=(\cos x-\cos y)/2\ne0\)，故无同数据对。 | 二维有限参数族；保留额外 NN 共振，因其 character 零而不能补 character 二。还有未定量 \(C^4\) 图范数邻域排除。 | CHAR，H1，MAIN003 §§3–5；邻接 CW 修正/源点零事件不随之接受。 | 无任意几何推广。源范数下界不是远场下界；邻域存在不认证指定非对称幅度。有限参数族排除不是一般谱障碍。 |
| **L8 有限实际原纤维。** 原固定 \(k,d,p\) 下，每个完整复值远场 \(F\) 的原可容许材料集合 \(\mathcal F(F)\) 有限。非空时存在实际包含极小成员 \(D_{\min}\)，且 \(\#\mathcal F(F)\le1+2e_{D_{\min}}\)，\(e_D\) 为实际场实部在共同包围球内的有限外部正规零边数。下降环域各耗面积至少 \(\pi/k^2\)。 | 二维一般部分定理；无统一可计算边数界，不用域极限紧性，不删隐藏流体。 | FINITE，H2，精确 §§2–7。 | **有限个实际成员 ⇒ 至多一个** 未证。两个孤立成员仍可能。独立 §9 指出合法包围零环若存在，其限制已实现全部原源条件。 |
| **L9 同源 C 终端。** 假设嵌套同数据对，取指定两相行列式不可约分支（其原源整函数 \(H\) 不恒零）、携带物理外壁芽的同一连通正规化曲面 \(S\)、同一规范对数提升和原 disk-cover 角向概率 \(\mu\)，则 \(\mu(\mathrm{Mixed})>0\)。Mixed 为恰一个坐标落在源壁、另一个在真外域的到达。 | 二维复化；同源、同 \(S\)、同原 \(\mu\) 不可删，允许一般谱重数。 | C/M，H2，冻结 v2 范围；不是完整 M/N2。 | **M：** 必须由同一实际源推出同一个 \(\mu(\mathrm{Mixed})=0\)。换覆盖/概率、将源壁端点当内点或只界投影半径均无效。 |
| **L10 monodromy。** 任意非空二维原材料的实际总场不能在大复径向环域乘角环域上单值全纯延拓。令 \(H_F=(2\pi)^{-1}\int F_{old}(\theta)e^{ik\theta\cdot x}d\theta\)，正向径向一周跳跃 \(M=-iH_F\)，且 \(\int_\Gamma q\overline{H_F}=-\lVert F_{old}\rVert_2^2/(2\pi)<0\)。 | 二维普遍**延拓方法障碍**，不是唯一性定理。对数覆盖、向无穷割线未被排除。 | MONO，H2，S5–S6。 | 原壁零芽沿指定径向 deck 变换完整返回零未证。真实 Jordan 环的两坐标绕数是 \((+1,-1)\)，不是径向环的 \((+1,+1)\)。 |
| **L11 完整平移/尺度响应。** 同数据嵌套时 \(M_\Sigma(h)=M_\Gamma(h)-M_\Gamma(-h)^T\)，\(\lvert h\rvert<\operatorname{dist}(\Gamma,\Sigma)\)，包含相交/相切。尺度响应 \(R_\lambda=F^\lambda_{old,D}-F^\lambda_{old,\Omega}\) 为 \((\lambda^2-k^2)\widehat w(\lambda\theta)-\Delta Q_D(\lambda,\lambda\theta)+\Delta Q_\Omega(\lambda,\lambda\theta)\)，其中 \(w=U_D^k\mathbf1_A\)，\(\widehat w(\xi)=\int w e^{-i\xi\cdot x}dx\)，\(Q_j^\lambda(\xi)=\int q_j^\lambda e^{-i\xi\cdot y}ds\)，\(\Delta Q_j=Q_j^\lambda-Q_j^k\)。 | 二维；数学分析几何/频率响应，不是额外物理测量。矩阵的完整两壁定义见 MAIN002 §3。 | MOVE/WEIGHT，H1，R003 指定公式。 | 平移零延拓不在旧 Dirichlet 核；实际源更新不能冻结。端点 \(B_k(R'_k)=2k\int_A\lvert w\rvert^2>0\) 仅给单零，不排除零。 |
| **L12 有限指数权重。** 匹配时，任意单位 \(a\)、\(\tau>0\) 和非零实际实相位 \(h\)，外减内压力为 \(4\tau\int_A\lvert\partial_a(e^{\tau a\cdot x}h)\rvert^2>0\)，完整相位矩阵正定。任何实际严格嵌套对，在每个固定 \(a\) 的充分大 \(\tau\) 下也自动正定，不需匹配。 | 二维，匹配必要条件与一般大参数结论不同。保留实际源和任意重数。 | MOVE/WEIGHT，H1，P002 对应 P01–P12；MAIN003 新离根展开仅 A。 | 未证明全部**有限权重**自动正定，也未证明总有违反正定的权重。大参数渐近不能排除匹配；不能说有限权重已穷尽。 |

L11 中 \(B_k(H)=H(d)-i(4\pi)^{-1}\int H\overline{F_{old}}\)。L12 的完整矩阵为
\[
 \mathcal P_j(\tau,a)=\int_{\Gamma_j}e^{2\tau a\cdot x}(a\cdot\nu_j)
    q_{j,\mathbb R}q_{j,\mathbb R}^{T}\,ds,\qquad
 q_{j,\mathbb R}=(\Re q_j,\Im q_j)^T ,
\]
比较的是 \(\mathcal P_\Omega-\mathcal P_D\)，两件材料的相位基准均为原系数一的同一个平面波。

## 3. 四处容易偷换的接口

**完整比较域与隐藏流体。** 任一有界共同流体分支 \(H\subset G_1\cap G_2\) 整体处于 \(Q_1\cap Q_2\)，分别属于各 \(Q_j\) 的某个完整单元。\(\Gamma_2\cap Q_1\) 的隐藏弧只是 \(U_1\) 真流体内的内部曲线，不能施加 \(U_1=0\)，更不能设 \(U_1=U_2\) 于 \(H\)。R013 强化共同芽命题允许起始芽对该对材料是隐藏的，但前提是已有真实相等的局部流体芽；它在局部连通重叠区继续，未补出所有隐藏分支的场等值。完整单元弱谱问题有效，删隐藏区所得人工小胞腔不是它。

**严格嵌套与实际源。** 弱包含的不同同数据成员在切触禁入及共同芽传播后必严格包含，才可用光滑环域。嵌套时外壁在内材料真外域，实际总场在那里解析，完整光滑外零曲线的实解析性可在处理临界零后推出；**内壁**仍只是原给 \(C^\infty\)。法向像单射来自一个**开弧**上的零 Cauchy 数据，不是点值 Hopf 引理。R017 R001 的局部共同正常零例子只检验局部 PDE，没有构造完整核恰二的全局光滑环域，因此全局共同零问题仍开放。

完整源接口是

\[
 (\Delta+k^2)W_D=q_D\delta_{\Gamma_D},\qquad
 W_D=p-S_{\Gamma_D}q_D,\qquad
 \Phi_k=\frac i4H_0^{(1)},\quad(\Delta+k^2)\Phi_k=-\delta .
\]

\(W_D\) 是实际总场在材料内的零延拓。\(S\) 保留 \(-Y_0/4+iJ_0/4\) 的全部奇异与正则项。自由密度、任意环域本征源、有限角模式不是原 \(q_D\)。若合法完整外零环已经存在，FINITE §9 的

\[
 S_\Sigma q_\Sigma-S_\Gamma q_D=U_D\mathbf1_A,\qquad
 \int_\Gamma q_D\varphi-\int_\Sigma q_\Sigma\varphi
     =\int_AU_D(\Delta+k^2)\varphi
\]

恰好实现所有原源条件。取 \(\varphi=\bar p\) 时两壁矩同为 \(-F_{old}(d)\ne0\)，不是异号或零；取 \(\varphi=\bar p h\) 须留体项 \(\bar p(\Delta h-2ikd\cdot\nabla h)\)。重写这些恒等式不排除零环。

**反向对称的四个实维数。** 真几何 pullback \(U_-(x)=e^{-ikd\cdot t}U_D(Rx+t)\) 的入射恰为反向单位平面波，散射仍出射。四实相位相关时，远处入射平均首先只给 \(c_-=-\overline{c_+}\)，并未将系数全杀掉。剩余总场及入射均纯虚，故其**出射**余项纯虚、完整辐射通量为零；Rellich 后，整个有界连通原壁须位于一个正弦的零线上，才得到矛盾。这是 R017 额外支付的步骤，不用共轭出射场冒充出射场。

共同等距若固定 \(d\)，二维只可能是恒等或轴平行 \(d\) 的真实仿射反射，有界性排掉平移/滑移；该情形只要求不变实扇区至少二维。旋转阶数 \(N\) 的旧界为奇 \(N\) 时 \(2N\)、偶 \(N\) 时 \(N\)；R017 合成偶数界仅为 \(\max\{N,4\}\)，不是一般 \(2N\)。多方向驻波可能有闭零壁，单个正弦直线论证没有覆盖它。

一般时间反演另有

\[
 \bar U=(\bar p+H_g)+(\bar s-H_g),\quad
 H_g(x)=\int_{S^1}e^{ik\xi\cdot x}g(\xi)d\xi,\quad
 g=-\frac i{4\pi}\overline{F_{old}(-\,\cdot)} .
\]

第二括号才出射。不能丢 Herglotz 修正获取新纯反向入射。R017 R001 精确反演和抽象 unitary/reciprocal 反模型仍为 A 级；后者没有两件实际材料，只反检验抽象算子性质增秩，不否定所有实际源机制。

**平移、离根及权重。** \(W_D(\cdot+h)\) 带移动源片，一般在旧两壁不零，故不能将连续平移族塞入固定二重核制造秩矛盾。离根 \(T=U_D|_\Sigma\ne0\)、\(J=\partial_{\nu_\Omega}U_D-q_\Omega\) 的 DtN 响应、切向导数、体强迫不可删。源投影残差与远场残差零集相同，不意味范数下降方向相同；WIND 已有精确锁定局部方向使前者下降、后者上升。R017 C001 约 \(32.309\to32.042\) 的旧规范近似下降，未支付实际密度连续误差、全谱或逆界，不是认证近根。

横向导数 \(z=\partial_eU_D=\partial_es_D\)、\(e\perp d\) 虽消掉平面波，其指数加权外圆项仍增长。相等两场的外圆项相减只留下壳层体积分，未得新的零总量。R003 的 NO-GO 只针对这些跳步；它的单障碍平移新附录和 MAIN003 新离根展开都保持 A 级，不继承审查者自身旧 PASS。

## 4. 旧、新二维远场规范账本

当前 \(F_{new}=\lim_{r\to\infty}\sqrt r\,e^{-ikr}s(r\theta)\)。历史使用

\[
 s(r\theta)=c_k r^{-1/2}e^{ikr}F_{old}(\theta)+O(r^{-3/2}),\quad
 c_k=\frac{e^{i\pi/4}}{\sqrt{8\pi k}},\quad F_{new}=c_kF_{old}.
\]

以下只是已有公式的规范换算，不是新散射定理。SOURCE/FINITE 的实际重建支付旧公式，当前指导指定换算关系。

| 项目 | 旧规范 | 当前规范 |
|---|---|---|
| 完整源远场 | \(F_{old}=-\int_\Gamma e^{-ik\theta\cdot y}q\,ds\) | \(F_{new}=-c_k\int_\Gamma e^{-ik\theta\cdot y}q\,ds\) |
| 范数关系 | \(\lVert F_{old}\rVert_2^2\) | 等于 \(8\pi k\lVert F_{new}\rVert_2^2\) |
| 出射虚通量 | \(\lVert F_{old}\rVert_2^2/(8\pi)\) | \(k\lVert F_{new}\rVert_2^2\) |
| Green 式：出射测试场壁值 \(f\)、远场 \(H\) | \(\int f\bar q=H_{old}(d)-\frac i{4\pi}\int H_{old}\bar F_{old}\) | \(\int f\bar q=H_{new}(d)/c_k-2ik\int H_{new}\bar F_{new}\) |
| 光学式 | \(\Im F_{old}(d)=\lVert F_{old}\rVert_2^2/(8\pi)\) | \(\Im(F_{new}(d)/c_k)=k\lVert F_{new}\rVert_2^2\) |
| 完整力式 | \(\int_\Gamma\nu\lvert q\rvert^2=-\frac{k}{4\pi}\int(d-\theta)\lvert F_{old}\rvert^2\) | \(\int_\Gamma\nu\lvert q\rvert^2=-2k^2\int(d-\theta)\lvert F_{new}\rvert^2\) |
| 几何缩放 \(\lambda=\rho k\) | \(F^k_{old,\rho D}=F^\lambda_{old,D}\) | **\(F^k_{new,\rho D}=\sqrt\rho\,F^\lambda_{new,D}\)** |

固定 \(k\) 的相等性、零集、相位独立性、排除结论不变；光学式复相位和跨频率系数不能省略。原固定 \(k\) 下的物理缩放响应应以 \(c_k\) 乘 L11 整个旧响应；参考几何频率 \(\lambda\) 的新响应则乘 \(c_\lambda\)，两者相差 \(\sqrt\rho\)。R016 “归一化坐标下远场范数不变”只属于旧规范。源法向的 \(k\)、壁长的 \(1/k\)、源 \(L^2(ds)\) 范数的 \(\sqrt k\) 单位变化不因远场改名而改变。

二维对数项、正则项和常数来自完整 \(H_0^{(1)}\)。三维 FF4、球谐、单值径向延拓和三维可积横向尾不能自动搬用。SOURCE 的二维固定横向条带负预算可呈对数增长，不能继承三维有限绝对预算。

## 5. human-closed 指令的精确来源与范围

原话保存在本项目所供对象：

G(3cef8efa54115b3bfcade59d865b98e7bcd4f0f9):prompts/PHAROS_CB_UNIQUENESS_20261010/TASK.md §0；本地重刊见 H/preparation/sources/EXISTING_3D_PROBLEM.md。

该文件明确标为用户原话的是：

> 现在在攻克猜想的连通边界版本，并且我希望直接尝试证明它的正确性而不是找反例。

随后执行文件的约束条文（**不伪称用户逐字原话**）是：

> 原固定族、二阶匹配、新半径、新模态、新供体、环面/材料管改造、近根搜寻和以目标反例为交付物的路线均由操作者关闭。在 ROUTES.md 中记为 human-closed 并引用本节；不得因空闲、任务结束、Goal 恢复、默认技能建议或某条证明路线失败而重开。

同时明确：“对候选引理作最小逻辑反检验属于证明审查；不得扩展为新的物理反例构造项目。选择证明方向不等于预先认定命题成立。”

数学决定固定来源是 G(5afeef3da02a27edf671e3b35f90083fd504ec03):research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/DECISION.json 及同目录 UNIQUENESS_HANDOFF.md，二者已读。决定为 SWITCH_TO_UNIQUENESS、auto_dispatch=false；不可行性只覆盖原固定族及修订 packet002，不是一般 CB/SC 定理。

任务原型为三维，不能据此导入二维数学。**当前** expert_guidance/GUIDANCE.md 第 8 项在本次二维启动保留 human-closed 物理构造，并明确旧 TERMINAL_DUAL_TRACK 不自动成为当前目标。R016/R017 的旧“GO 构造/逃逸”建议只作历史，不是现授权。本报告没有重开构造。

## 6. 对固定一般目标仍可信的机制与难度判断

| 机制 | 仍可信的内容 | 当前判断 |
|---|---|---|
| 完整 Jordan 单元＋实际原源 | L1–L3 给合法 N2/X2 分解，保留隐藏域、实际 Cauchy 接口和任意重数。X0 要在某完整单元的完整核法向像上排除真实外源。 | 可靠一般架构，未找到支付最后排除的新不变量。R012 两色消源摘要明确记录完整共振投影/跨壁项补偿；本次未全面重审该轮，只把它作失败方向来源线索，不升级其摘要等级。 |
| 同源复化/对数覆盖 M | L9 在指定 \(S,\mu\) 上迫使正 mixed 质量；L10 支付真实源 monodromy，并解释三维单值域为何失效。 | 与谱/实拓扑不同的可信一般 N2 架构。首缺口仍是 mixed 原源边界控制，未降为常规端点估计，也未处理一般 X2。 |
| 有限原纤维/共同芽 | L8 排除无限可能、无限下降及同一有向芽多种完成，完整处理隐藏芽。 | 是实质一般部分结果；有限性不能推出单例，仍需迫使第二成员产生已禁结构的新桥梁。 |
| 对称性与绕数 | L4–L7 排掉 rank-two 若干对称/非零分支及特定 C4 族；普通单射不控制点零。 | 反向四实维加强是有限但真实进展，未实质降低一般 N2 或无对称 N2[2] 难度，对高重数/X2 无覆盖。 |
| 平移/尺度/指数权重 | L11–L12 恢复原壁源、体项、移动源响应和无穷远项，给精确方法边界。 | 主要澄清错误推论，未增一般排除。有限权重实际源限制未穷尽；大参数正性和非物理模型均不能替代该检验。 |

按 assessing-genuine-mathematical-progress 的标准，本次历史审计的独立判断是：**R001/R013 的一般几何与有限性确实减少了部分困难；R017 相对既有断点只有有限但真实的子类进展和方法澄清，不能称一般唯一性已实质降难。** 关键原物理源与完整共振/全局零壁之间的不相容性没有被简化。更精确地记录“等价端点”“有限个”“对称族排除”是必要工作，不是支付该桥梁；也不能据此宣布全部同源或有限权重方法不可能。

## 7. 至多两个可由 main 决定的辨别性 worker probe

1. **完整二重核的全局共同正常零。** 精确候选引理：任意两光滑 Jordan 壁间的合法环域、任意谱指标和固定 \(k>0\)，若完整实 Dirichlet 核恰二维，其外壁正常对 \(\Psi\) 是否处处非零？要求证明，或可逐步检查的**全局谱引理反例**，明确无第三模式；不构造同数据材料对，不把实际源换成自由载荷。与失败尝试的区别：局部 Helmholtz 例子没有完整全局核，开放弧 UCP 不控制孤立共同零。用途仅为判断 WIND 一项未付前件能否消除；即使肯定，实际源绕数、任意高重数和 X2 仍未解决，不宜据此投入一般 N2 主力。

2. **有限权重是否另含实际源信息。** 使用两件独立实际严格嵌套材料、同一原单位平面波及 P002 的完整两相位源压力矩阵，检验候选“每个方向 \(a\)、每个有限 \(\tau>0\) 的压力差均正定”是否已由单障碍正问题和严格包含强制。给全源证明或严格候选引理反检验；若失败，给确切有限权重/相位符号见证并列全源成本，不做同数据/近根搜寻。与既有失败的区别：大 \(\tau\) 自动正性已支付，任意壳层本征源例子未回答实际源问题；本次只判定有限参数必要条件是否还有信息。肯定会封闭该压力筛查的排除能力；否定只说明筛查非空，仍非一般唯一性。两项均未在本审计中执行；以后如确需计算，须由 main 授权的 evidentiary worker 仅经 pharos compute 默认层运行，脚本/输出只在 computation/。
