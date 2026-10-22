**C066：完整实际总场的有限角向消去、穿球延拓与源消去接口**

2026-10-21｜原生既有 sub56｜execution_backend: PHAROS。历史恢复与机制比较；本卡比较判断为 ADVICE_ONLY，不是新证明或新提交。固定 PROBLEM、当前 GUIDANCE、UNIQUENESS_ONLY、几何之前给定的全部 \(k,d\)、系数严格为一的原 \(p\)、FF4、全部原壁与完整特征空间。

**恢复结论。** C066/phase060 是一个有完整原稿及实际独立返回的正面排除定理：同轴旋转不变的严格嵌套 \(A,B\)，加上一个与 \(B\) 分离且整球离轴的共同球 \(C\)，不能对原单位平面波产生第二张完整零壁；轴向入射和任意特征值重数都覆盖。它确实补掉 phase059 留下的“轴向且不变子空间维数至少二”出口。所付新内容是实际流体上的有限角向 ODE 能够恢复**整个球内的 Helmholtz 解，并匹配完整 Cauchy 数据**，然后才能消去球的实际带符号源、识别 \(U_A\)、得到轴对称和开环面零集。不能把它缩写成有限维性、缺少当前 fact_id，或仅说“特殊族”。

本轮未得到一般 X 的新消费者。C066 给出了需要何种真实输运输入的完整实例；当前 X 的有限维源像和 C136 的实际迹空间卡都还没有提供一般几何所需的那一步。以下把已付机制和未付箭头分开。

**准确历史定理与物理范围。** 先固定任意 \(k>0,d\in\mathbb S^2\)，\(p(x)=e^{ikd\cdot x}\)。取直线 
\(\ell=o+\mathbb R a\)，\(|a|=1\)，以及绕它的全部旋转 \(R_t\)。原 S 要求：

- \(A,B\subset\mathbb R^3\) 有界、开、完整光滑一侧边界，均对每个 \(R_t\) 不变；\(\overline A\Subset B\)，\(\Omega=B\setminus\overline A\) 非空、有界、连通、光滑。
- \(C=B_r(c)\) 为**一个**球，\(r>0\)，\(\overline C\cap\overline B=\varnothing\)，\(h=\operatorname{dist}(c,\ell)>r\)。\(A,B,A\cup C,B\cup C\) 的自身完整外域均连通，并满足该原稿的 admissibility。
- 历史 admissibility 不隐含材料或边界连通。非空 \(A\) 与这个分离 \(C\) 的并不是当前 CB 材料；这是精确适用范围，不能把定理误报为 CB 子类定理。原 S 另有“若允许空障碍作 \(A\)”的条件约定，当前 PROBLEM 的非空要求不因此改变。

令 \(u=U_{A\cup C}=p+s_{A\cup C}\) 为实际 sound-soft 总场。结论是
\[
 u|_{\partial B}\not\equiv0,\qquad
 \|u\|_{L^2(\partial B)}>0,\qquad
 F_{A\cup C}(\cdot;d,k)\ne F_{B\cup C}(\cdot;d,k).
\]
最后一式是完整复远场函数不相等，不是每个观察方向分别不等。没有几何一致正下界、谱重数限制或尺寸限制。原稿的所有层势核都是 \(\Phi_k=e^{ik|x|}/(4\pi|x|)\)，与本项目 FF4 一致；只散射场出射。

**完整承重链。** 以下用 \(\mathcal L=\Delta+k^2\)、\(Z=[a\times(x-o)]\cdot\nabla\)，避免原 C066 的角向 \(L\) 与当前 X/C136 的 Helmholtz \(L\) 混淆。

1. **整个壳层给出真正有限消去式。** 反设 \(u=0\) 于整个 \(\partial B\)。由于内壁也全为零，\(u|_\Omega\) 属于完整
   \[
   E=\{v\in H^1_0(\Omega;\mathbb C):\mathcal Lv=0\}.
   \]
   phase059 附录用紧嵌入证明 \(E\) 有限维，再由壳层的精确旋转不变性证明 \(T_tv=v\circ R_t\) 在**整个** \(E\) 上为周期酉群。故 \(E=\bigoplus E_m\)，\(Zv=imv\)，\(m\in\mathbb Z\)。能量式给
   \[
   m^2\|v\|_2^2=\|Zv\|_2^2\le R_\perp^2\|\nabla v\|_2^2
        =k^2R_\perp^2\|v\|_2^2,
   \quad R_\perp=\sup_\Omega|a\times(x-o)|.
   \]
   于是 \(M=\lfloor kR_\perp\rfloor\) 和
   \(P_M(z)=z\prod_{m=1}^M(z^2+m^2)\)
   消去全部 \(E\)。这包含每个角向角色的全部重数，不是预选模态或优化 cutoff。\(Z\) 在轴上是光滑且为零的 Cartesian 向量场，能量式没有轴上例外。

2. **从壳层传到实际完整外域，不穿任何材料。** \([\mathcal L,Z]=0\)，所以 \(P_M(Z)u\) 在连通 \(G_{A\cup C}\) 上仍解 Helmholtz；它在开壳层为零，唯一延拓给
   \[
   P_M(Z)u=0\quad\text{于整个实际 }G_{A\cup C}. \tag{1}
   \]
   这是局部微分算子，不要求 \(R_tx\) 仍在这个非旋转不变的实际外域。对完整出射场，固定阶角向导数 \(Z^js=O(|x|^{-1})\)。若 \(d\not\parallel a\)，\(p^{-1}P_M(Z)p\) 的最高次项为
   \([ik(a\times(x-o))\cdot d]^{2M+1}\)，与式 (1) 在无穷远矛盾。因此只能轴向。此时 \(Zp=0\)，**式 (1) 并不能推出 \(Zu=0\)**；轴向的 \(P_M(Z)p=0\) 本身也不是分离见证。

3. **在每条实际流体圆弧上恢复同一个有限角向函数。** 用原空间的正交柱坐标令 \(c=o+he_1+z_ca\)，定义
   \[
   H=\{(\rho,z):\rho>0,\ x(\rho,\pi,z)\in G_A\}.
   \]
   \(A\) 的旋转不变性保证 \(H\) 中每个参数的**整条圆轨道**都在 \(G_A\)；不要求 \(H\) 连通。安全截面满足
   \(|x(\rho,\pi,z)-c|^2=(\rho+h)^2+(z-z_c)^2>r^2\)，故实际 \(u\) 的 \(0,\ldots,2M\) 阶 \(Z\)-jets 都可在那里读取。常数 Vandermonde 矩阵
   \(V_{jm}=(im)^je^{im\pi}\)，\(-M\le m\le M\)，可逆；所得 \(a_m(\rho,z)\) 在开集 \(H\) 光滑，定义
   \[
   F(x(\rho,\phi,z))=\sum_{m=-M}^M a_m(\rho,z)e^{im\phi}. \tag{2}
   \]
   这里没有新物理数据；jets 来自同一假设实际总场。令
   \[
   q(\rho,z)=\frac{\rho^2+h^2+(z-z_c)^2-r^2}{2h\rho}>0.
   \]
   球在圆上占据 \(\cos\phi\ge q\)：\(q>1\) 时整个圆是流体；\(q=1\) 时只缺一个相切点；\(0<q<1\) 时流体是含 
   \(\pi\) 的连通开弧 \((\arccos q,2\pi-\arccos q)\)。在每种情形，常系数 ODE \(P_M(\partial_\phi)u=0\) 与初始 jets 唯一确定**所有实际流体角度**，所以 \(F=u\) 在整个实际 \(G_{A\cup C}\) 的非轴部分。没有把不同流体分支擅自识别；相切点也未被当作流体读取。

4. **完整横向 PDE 与轴上正则性均另有支付。** 在 \(\rho>0\)，
   \[
   \mathcal LF=\sum_{m=-M}^M B_m(\rho,z)e^{im\phi},\quad
   B_m=\partial_\rho^2a_m+\rho^{-1}\partial_\rho a_m+
       \partial_z^2a_m+(k^2-m^2/\rho^2)a_m.
   \]
   每个安全截面点有真正的“开子午邻域 × 开角区间”落在实际流体中。在此 \(F=u\) 且满足完整 PDE，所以有限三角多项式的每个 \(B_m\) 都为零。这才使式 (2) 在**新填的球内**也满足 Helmholtz；仅沿轨道的 ODE 不够。又因 \(C\) 完全位于 \(\rho\ge h-r>0\)，在球缺席的整柱邻域 \(\rho<h-r\) 已有 \(F=u\)。用实际光滑 \(u\) 定义轴上值，得到 Cartesian 光滑性与 PDE，不需猜测模态的轴渐近。

5. **值、法向导数、旧壁和原照射全部匹配。** \(\overline C\) 的整个旋转扫集是 \(G_A\) 的紧子集：每点的轨道因 \(A\) 不变而避开 \(\overline A\)。故 \(F\) 在整闭球附近真光滑。它与 \(u\) 在球外侧开集相同，所有外侧极限导数都相同，包括球面切圆点处的值和法向导数。\(A,C\) 的正距保证每张旧 \(A\) 壁外侧都有未改变的 collar；\(F\) 保留全部零 Dirichlet 迹。在无穷远 \(F=u\)，因此 \(F-p\) 仍为同一出射场。连通 \(G_A\) 上的外域唯一性于是给
   \[
   F=U_A\quad\text{于 }G_A. \tag{3}
   \]
   此前没有经 Rellich 把 \(u\) 穿过 \(C\)，也没有延拓到 \(A\) 内。

6. **实际球源是由匹配的新内场抵消，而非原来为零。** 取各材料外法向，\(\alpha_A=\partial_\nu u\)、\(\alpha_C=\partial_\nu u\)。令 \(u_0\) 为通过 \(A\cup C\) 的零延拓，\(v=1_CF\)。原证明逐个测试函数作 Green 积分，得到
   \[
   \mathcal Lu_0=\alpha_A\delta_{\partial A}+\alpha_C\delta_{\partial C},
   \qquad
   \mathcal Lv=-\alpha_C\delta_{\partial C},
   \qquad
   \mathcal L(u_0+v)=\alpha_A\delta_{\partial A}. \tag{4}
   \]
   一般 exterior 测试式为 \(\int(\partial_\nu u\,\psi-u\partial_\nu\psi)\)，interior 式符号相反。球面值零消去双层项，法向匹配消去剩下的单层项，两者缺一不可；每张 \(A\) 壁的源仍在。

7. **最后才取得轴向不变性与开零集。** 当 \(d=\pm a\)，原 \(p(R_tx)=p(x)\) 精确成立，包括平移坐标产生的原相位 \(e^{ikd\cdot o}\)。对仅有 \(A\) 的实际问题旋转后再用前向唯一性，由式 (3) 得 \(U_A\circ R_t=U_A\)。对于开盘
   \(K=\{(\rho,z):(\rho-h)^2+(z-z_c)^2<r^2\}\)，其每条圆轨道与球面相交，球面的完整零迹及旋转不变性使 \(U_A\) 在整条轨道为零。于是
   \[
   T=\{x:(\rho(x)-h)^2+(z(x)-z_c)^2<r^2\}\subset G_A
   \]
   是非空、真正三维开环面零集。连通 \(G_A\) 上唯一延拓给 \(U_A=0\)，与 
   \(U_A=p+s_A\)、\(|p|=1\)、\(s_A=O(|x|^{-1})\) 矛盾。完整远场若相等，Rellich 与实际连通 \(G_{B\cup C}\subset G_{A\cup C}\) 上唯一延拓先迫使整个 \(\partial B\) 为零，因而同样排除。没有在不可达区域先假定两场相等。

**哪些条件真正承重。**

| 条件 | 原证明用到的准确位置 |
|---|---|
| \(A,B\) 的完整连续旋转不变性与完整零壳 | 给整个 \(E\) 的真实酉作用与有限角向谱；不是有限维性独自提供。\(A\) 还保证每条安全轨道都不进入旧材料，并在填球后给 \(U_A\) 的对称性。 |
| 一个球及 \(h>r\) | 球给明确圆弧结构、同一个安全截面、每个盘内轨道的球面零点。严格 \(h>r\) 给 \(q>0\)、安全截面和完整无球轴邻域。\(h=r\) 缺此轴邻域；\(h<r\) 可有整轨道在球内。原文只说证明不能据此外推，不声称更宽情形为假。 |
| \(\overline C\cap\overline B=\varnothing\)、\(\overline A\Subset B\) | 使全壳真在实际流体中，外 \(B\) 壁附近无原材料，并保留整 \(A\) 壁的 collar；填球后不删除其源。 |
| 完整外域连通 | 分别承担壳层恒等式的实际域唯一延拓、\(F=U_A\) 的识别、开零集传播和 Rellich 后完整外壁匹配。没有用 meridian 连通性代替。 |
| 原 \(p\)、同一 \(k,d\)、相同 outgoing 响应 | 斜入射给非零最高次增长；轴向给原平面精确旋转不变；最后非衰减 \(\lvert p\rvert=1\) 与 outgoing 渐近矛盾。没有删去平移相位、把 \(k\) 缩成一或重标振幅。 |
| 球面值与法向导数同时匹配 | 支付式 (4) 的带符号源抵消。仅有 Dirichlet 零球面、有限矩、或某个局部 entire germ 都不代付。 |

**与当前 X 全模态源像、C136 的准确比较。**

当前 X 的公开完整候选以
\(\mathcal E_1\oplus\mathcal E_2\) 的全部模式定义暴露源 \(r_e\)、\(v_e=S_\Sigma r_e\)、\(\mathcal Ge=v_e|_{B_*}\)。其实际向量满足
\[
\mathcal Gu=p|_{B_*},\quad W_E=1_EU=p-v_u,\quad
\mathcal Lv_e=-r_e\delta_\Sigma,
\quad \mathcal L\widetilde e_j=-r_{3-j,e}\delta_\Sigma+\sigma_j,
\quad\operatorname{supp}\sigma_j\subset\Gamma_j. \tag{5}
\]
此处 \(B_*\Subset D_1\cap D_2\)，不与 C066 的外材料 \(B\) 混用。暴露源单射、单侧无非零 entire member 及两侧混合常范数表示均按候选准确范围保留；本轮不重复它的证明审计或 PSD 调查。

| 接口 | C066 已付 | 当前 X / C136 对照 |
|---|---|---|
| 有限维到物理微分算子 | 实际全壳的精确旋转作用使 \(Z(E)\subset E\)，产生 \(P_M(Z)\)。 | X 的 \(\dim(\mathcal E_1\oplus\mathcal E_2)<\infty\) 和 \(\dim V<\infty\) 不产生任何保持完整域/边界的 \(Z\) 或 \(Q\)。抽象矩阵的特征多项式不能直接作用于空间变量。 |
| 全局输运 | 算子与 Helmholtz 交换，开壳上的恒等式在**实际连通外域**成为式 (1)，即使 \(A\cup C\) 本身无旋转对称。 | 式 (5) 是完整数学源表示；内球中的 \(p\) 已 entire，并不把 \(W_E\) 变成跨壁的无源实际场，也不消去 \(\sigma_j\) 或暴露源。 |
| 跨被遮区域 | 安全截面、所有实际圆弧的 ODE 唯一性、横向 PDE、轴 patch，给同一 \(F\) 的全局单值光滑延拓。 | 内球 entire 表示、单射或同一分支的局部解析延拓都未给这个“所有实际流体分支与跨材料 Cauchy 匹配”的结论；混合源之和是 entire germ 不使各层势分别 entire。 |
| 完整源合法消去 | 式 (4) 用真内解的值和法向匹配消去一个实际球源，其余原源全留。 | X 若尝试填某区，也须交付该区所有边界上的实际 Cauchy 匹配，保留各 \(\sigma_j\) 与 hidden 贡献；式 (5) 自己不支付这一条件。 |
| 排除原平面 | 斜入射由 \(P_M(Z)p\) 的增长排除；轴向该算子**也杀掉 \(p\)**，故依靠填球后重获 \(U_A\) 对称及开零集。 | 有限源像含 \(p\) 的混合秩一表示未被排除。不能以已有有限性或常范数扩张替换 C066 的最后三步。 |

C136 的原接受 packet001 支付的是另一种完整接口。本段用 C136 自身的中心坐标 \(y=x-c\) 与共焦参数 \(a_i,s_\pm\)，不沿用 C066 的球心含义；\(D_s=\{\sum_i y_i^2/(s+a_i)<1\}\)，\(s_-<s_+\)、\(s_-+a_i>0\)，\(E\) 是其完整壳层空间。置 \(q_e=\partial_{\nu_-}e\)、\(r_e=\partial_{\nu_+}e\)，法向均从相应材料向外，\(g_e=(S_+r_e)|_{D_+}\)。对
\(K=\sum_{i<j}(y_i\partial_j-y_j\partial_i)^2+\sum_i a_i\partial_i^2\)，其整个 \(E\) 满足 \(K(E)\subset E\)，并有同一 \(e\) 的双壁密度
\[
q_{Ke}=\mathscr D_-q_e,\qquad r_{Ke}=\mathscr D_+r_e,\qquad
K g_e=g_{Ke}\quad\text{于整个 }D_+,
\]
\[
K(t\delta_{\Gamma_s})=(\mathscr D_st)\delta_{\Gamma_s}
 +\mathcal L(\lambda_st\delta_{\Gamma_s}),\quad
\lambda_s=|y|^2-s,
\]
其中 \(B_s=sI+\operatorname{diag}(a_i)-y\otimes y\)、\(y_T=y-(y\cdot\nu_s)\nu_s\)，\(\mathscr D_st=\operatorname{div}_\Gamma(B_s\nabla_\Gamma t)-\operatorname{div}_\Gamma(y_Tt)-k^2\lambda_st\)。分布接触项与零延拓跳跃的抵消、classical layer identity、两壁同一个 \(e\) 的相关性全部写在原 P §§4–4.2 中。令 \(m=\dim_{\mathbb C}E\)，由全 \(E\) 特征多项式 \(P(z)=\det(zI-K|_E)\)（\(m=0\) 时 \(P=1\)）得到 \(P(K)g_e=0\)，而 \(p^{-1}P(K)p\) 的最高次项
\((-k^2)^m[|y|^2-(d\cdot y)^2]^m\) 非零；再取 \(\partial_v^{2m}\)、\(v\perp d\)，得到精确 \(Qp=(2m)!(-k^2)^m p\)。这是真正已付的原 \(p\) 分离，不需 C066 的球内填充；原 §7A 又可直接在实际场上运用消去式，并容许任意分离共同外材料。

因此“无连续旋转对称”并非一概挡住这种思路：C136 的三轴共焦壳已经以二阶微分对称支付了更宽的输运实例。当前 C136 实际迹卡进一步区分：任意壁密度消缺陷、对每个 \(e\in E\) 的实际双壁迹消缺陷、仅对一个未知匹配 \(e\) 消缺陷。只有前两类中确实取得的 \(K(E)\subset E\) 才能迭代；单个向量或压缩 \(\Pi_EK\) 不支付全部幂的源交织。卡中的更宽算子筛选/迹秩分析是该助手建议，未继承 C136 原 packet001 的审查。

**对更一般实际域可用到哪里，确切还缺什么。** C066 第2步的“交换的局部微分算子恒等式从开腔传到完整实际外域”本身不要求整个物理障碍对称；这是可直接保留的机制理解。C136 还说明，可以用确实保持整壳的高阶几何算子代替一阶旋转。但对当前一般 X，尚未支付
\[
\text{同一实际几何的完整 }\mathcal E_1\oplus\mathcal E_2
\ \Longrightarrow\ 
\text{可实现的空间微分作用及全部相关源的交织、域保持}
\ \Longrightarrow\ 
\text{对原 }p\text{ 有效的分离，或完整 Cauchy 匹配后的全局矛盾}.
\]
第一箭头不能由有限维性推出；若走 C066 的轴向式出口，第二箭头还需要其安全轨道覆盖、完整穿域 PDE 与值/法向匹配，以及填充后留下的实际问题为何有能扫出开零集的不变性。一般 X 的当前资料均未给这些输入。选一个“消去整个像而不消去 \(p\)”的有限 jet 行而不证明存在，只是把 \(p\notin V\) 放回所求结论。这里没有把缺箭头升级为不可能，也没有由球的成功推出可任意删除共同材料。

本次的实质恢复是：历史已有完整的**实际域 → 有限消去 → 合法穿球 → 实际源抵消 → 原平面矛盾**闭环，且其轴向部分不是重数论证；它能约束新方案应提交的接口。没有发现从这份闭环直接接到当前一般 X/N 的新消费者，故不建议为本卡另开证明任务或 gate；是否在未来某个具体调用中需要原生 gate 由 main 决定。历史定理的原接受范围不因本项目尚无对应 fact_id 而降低。

**实际原审、勘误与字节绑定。** 全部 C066 原件来自本项目只读镜像 `materials/rethlas-history-20261021/repository.git`，固定提交 `5afeef3da02a27edf671e3b35f90083fd504ec03`。下文 `R` 表示 `research/SPRINT-10D-20260905/A01/independent_relay_001/`，`C66=R/continuation_066/`。

- `C66/phase060/req1.json` 的实际请求只有 `statement`、`proof` 两个语义字符串。原生调用记录为 `mcp__reasoning_agent__verify_proof_service`，2026-09-19 21:37:33–21:48:42 UTC；一个请求，无数学 rejection、resubmission 或 pending。
- `resp1.json` 的 exposed text JSON 与 `structuredContent` 本轮实际解析比较相等；实际 `verdict=correct`、`critical_errors=[]`、`gaps=[]`、`repair_hints=""`。返回报告明确叙述对 phase060、完整 phase059 附录和 F 的顺序检查，逐项覆盖安全截面、横向 PDE、相切点导数、轴 regularity、原平面及全部 A 壁、\(U_A\) 识别、开环面和 Rellich。它接受的是完整 scoped theorem，含原约定的空 A，且无重数条件。
- 这是原独立 fresh 服务的**全部实际公开 proof-review report**，不是只凭作者 `ACCEPT.md` 或 C131 后继提及。`ERRATA.md` 明说公开报告就是该 summary、空错误/缺口及 verdict/repair_hints；没有另一个已公开长审查证明可冒称读过。返回含 statement，不含 proof echo；输入 proof 的确切供应与报告范围可绑定，但不能伪称有返回 proof 字节比较。隐含后端身份和私有 reviewer transcript 均未核验、未读取。
- `ERRATA.md` 明确：无 statement/proof 数学修订或重交。其失败只涉及一次无匹配文件名发现和 finalization patch 的重复 RESUME 操作预检，修好后保留原提交字节；不是数学否决。`ROOT_CANDIDATE_CHECKS.md` 是明确标注的 root 预审建议，不冒称独立接受。`ROOT_ARCHIVE_BINDING.json` 与 `ACCEPT.md` 支持同一输入/返回绑定。

| 本轮实际散列核对对象 | SHA256 |
|---|---|
| `SUBMITTED_STATEMENT.md` = `req1.statement` = `resp1_structured.statement`，3122 bytes | `8ad7d8e23d44a689f4297295645b861b13283936a6a02cc04061cf8b540c4b95` |
| `SUBMITTED_PROOF.md` = `req1.proof`，48101 bytes、334 行 | `8606d66fbbb09d287c09faa6f762a3c05425f1dda40545d90a452a792eb811f7` |
| `req1.json` 整文件 | `fc47f33085e95213285aeb4a6af9da4278d119b1205e53255c0ca453011a5816` |
| `resp1.json` 整个公开工具对象 | `aa67eabbf64047797c4035207169503db3f2434e7795e01dc4aafeb6d0dfbc75` |
| P 中 phase059 S：offset 19378，4012 bytes | `768598a23876c10c7b6b00b261acc8ae4a42b3f4f4361cb22697b80ae9eddb59` |
| P 中 phase059 P：offset 23461，24640 bytes，含完整 F | `75342ceeee5e6d196f5b34b30d151c6c7945b331d31c47d7e27e1fafd572daaf` |

后两项按 `EXACT_INPUT_BINDING.json` 的字节段独立散列，均匹配其固定 phase059 来源 `300c05cab76134b847b0c228190a816cc3d50f32` 的记录；没有另外复制或重读同一 phase059 字节。UTF8 exposed 工具对象不冒称 raw HTTP transport bytes。原程序均未运行。

**精确阅读分工与归属。**

| 人/对象 | 本任务结束时可确认的实际范围 |
|---|---|
| main 对 C066 原件 | 按本任务明确输入：只完整读过固定提交的 `C66/RESULT.md`；尚未读原 S/P/原 review。本卡的交付不会自动把 main 账本升级为原稿已读。main 后续读本卡也只能记本卡已读，直到自行读取原件。 |
| sub56：C066 S/P | `phase060/SUBMITTED_STATEMENT.md` 全文；`SUBMITTED_PROOF.md` 全部 334 行，含新 core §§0–5、完整内嵌 phase059 S/P 和 F。首次输出被工具截断的附录区域已按 145–225 行补读，另以 220–334 行完整核对后半。未另读重复的 `S.md/P.md/P_CORE.md`，未运行 build/retrieve/finalize。 |
| sub56：实际原审/勘误 | `req1.json` 两字符串通过解析与 S/P 精确散列绑定；`resp1_structured.json` 的全文语义内容、`RETURNED_REPORT.json` 全文，`resp1.json` 外层字段与 text/structured 等价；`ACTUAL_CALL.json`、`EXACT_INPUT_BINDING.json`、`RESPONSE_BINDING.json`、`ERRATA.md`、`ACCEPT.md`、`ROOT_ARCHIVE_BINDING.json`、`ROOT_CANDIDATE_CHECKS.md`、`SOURCE_MANIFEST.json` 全文；根 `RESULT.md` 全文。未读 private service 文件。历史树名只作 review 路径定位，不计证明阅读。 |
| sub56：C136 原对照 | 固定提交 `57502bb80d840f137bd51ef540066b5e5cbd50a4`，`R/continuation_136/activations/20261014T200122Z/publication/archives/candidate_001/files/math/STATEMENT_PACKET_001.md` 全文；同目录 `PROOF_PACKET_001.md` 仅第30–222行（§§3–7A），另见225–265行的内嵌陈述段。未重读其 F/前置 §§1–2，也未把后加 §§8A–D 当作原接受范围。C136 原 `correct` 返回身份沿用下项 sub57 卡的绑定，本轮未再全文读取 C136 response。 |
| sub56：当前对照 | `control/launch-20261021/C136_ACTUAL_TRACE_SYMMETRY_INTERFACE.md` 与 `X_SPECTRAL_IMAGE_HISTORY_AUDIT.md` 全文；`workers/stage11a/results/launch-20261021/X_COMPLETE_SPECTRAL_IMAGE/STATEMENT.md` 全文，SHA256 `06466866c69a43ad2670b796886e6f96eaeabbd1d77dc881e7a98f597b3be303`。没有重复 a11 PROOF 审计或 PSD 消费者调查。 |
| 上下文与未读边界 | PROBLEM、当前 GUIDANCE、历史镜像 START_HERE 全文；OPERATOR 当前偏好/授权已读，其工具截断的历史长段不计全文。未重读 C029、C093–95 或 C131 原审，未读本轮 sibling sub57/58 的未交付稿；不把其工作算作本人的阅读。Borges–Lai 与 Marrocos–Pereira 仅是已读原稿中明确不导入的上下文引文，本轮没有新文献调用或论文全文阅读。 |

仅新增本卡。未改 main-owned coverage/ROUTES/全局记忆/事实图，未创建 actor/Goal、未 fact_submit、未做数学计算或运行旧证书、未读 worker 私有记忆、未开展物理构造或外部发布。历史 stop/go/Goal 文字均只作归档文字。
