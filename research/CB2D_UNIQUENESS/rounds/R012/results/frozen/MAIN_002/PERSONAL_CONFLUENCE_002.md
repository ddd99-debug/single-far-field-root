# R012 MAIN002：点极、全色控制及完整 Fredholm 修正的同源合流

2026-10-19；同一 main `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`，problem `cb2d/CB2D-R001-20261016`。activation `CB2D-R012-20261019T132542Z-e359a6e3`；原 T0=13:25:42Z、HARD_END=19:25:42Z 不变。RH_MODE=RETHLAS_ONLY；requested gpt-6-astra/ultra，backend weights UNKNOWN。

本稿新推导为 AUTHOR_RESEARCH。阶段终端 **CHECKPOINT**；没有完整分支或新增实际配置排除。本阶段不是 R012 整轮停止。MAIN001 及所有冻结原件不改；没有将作者一致视为独立审查。

## 1. 固定原件、阅读及其证据边界

| 本次全文读取的主要原件 | SHA256 | 本次使用 |
|---|---|---|
| A001 PERSONAL_DERIVATION_001 | `565be27de18383e5fc31ddb83a738c071fe0d5f5f63c40c2a4e3f45aac03e15b` | 完整 Fredholm 修正、原源 −d 配对、全源增长反检查 |
| B002 PERSONAL_DERIVATION_002 | `729e6a765871f77936389b7114ab51b210073915317575ce60ba69f1de43ef84` | 两色埋藏壁控制、全体源项、全核及正确 Runge 边界 |
| C002 PERSONAL_DERIVATION_002 | `9b63cdb58cbd5fcc411becd009fb60781648f2e327ca0a5b336873bfda972820` | 完整实际壁的应力与原波导数场 |
| C GLUING_CALIBRATION_001 | `42db287a8dd1f2f4806094c78bc09962fc460a26c21010ef9c00f43f1a27f58f` | 标准逐色拼接的明示几何假设 |
| C GLUING_CALIBRATION_ADDENDUM_002 | `6076fd349638f767291ab70877d8097c7e1385d8c48f530e931993a6b65b9929` | 先识别共同 E 场，再由完整零包络迹识别 U_* 的遗漏说明 |
| C NONLEADING_CHALLENGE_002 | `4671dca3396896ae38d3edaa86283d0bca5961b8dfbe202330e63a834ba34387` | 只检查协调者非物理局部两相诊断；不是审查 MAIN/A |
| 本 main 冻结 MAIN001 | `146788e1286ffc57fe726da54a1550c43962f84b11f56dd99d00ec6c3097e97d` | 同上下文先前全文读/写并重建；本次核 hash、准确复用 §3、§4 |

四份包的 manifest 共 32 个列举文件全部匹配 bytes/SHA256；读取范围与仅 hash 核对的文件分开记录。首次 A/B 大输出被截断，已用 A 行241至末、B 行1–70 的较小输出补齐漏段；没有把最初截断称为全文读。协调者三个短稿全文已读，均为作者输入，不是新的接受前件。其 snapshot manifest 为 `49e007e688d120cb3cebf7eb7c751830335f575d37e70c1a860ebcc37db399a1`。

R001 完整几何/源基础及 R011 MAIN003 的本 main 前次全文阅读按 READ_LEDGER_001 的相同 hash 复用。本阶段不依赖未随 C 包提供的 BO 祖先标签；所需有限几何由本 main 已全文读的自含 R001 桥接承担。没有新外部定理。

B001/C001 被中断的公开方向不发展、不改名重启，不补造其完整证明或正常终端返回；provider cancellation acknowledgement 仍 UNKNOWN。C003 对 MAIN001/A001 的新挑战，在本稿主计算时尚未收到/读取；不预期结果，也不把 C002 的另一对象挑战代作它。

## 2. 同一对象及逐稿准确连接

保留原 k,d、单位 p=e^{ikd·x}、L=Δ+k²、完整 Φ=(i/4)H₀⁽¹⁾、LΦ=−δ。假设原合法 X0 同数据对，仅在真实 O=G₁∪G₂ 上粘合 V。材料交集 K=cl D₁∩cl D₂ 不被称为光滑域；只选一个已付的闭开球 \(\overline B\subset D_1\cap D_2\)。令 Ω、Σ、全部两色胞腔 C、暴露 A_C、埋藏 B_C、n_C 如 MAIN001。
\[
v_C=V|_C\in E_k(C),\qquad
b_C=N_Cv_C=\begin{cases}q_*&A_C,\\-q_j&B_C\ (C\in\mathcal C_j).\end{cases}
\tag{2.1}
\]
所有 B_C 保留原索引，包括反向重合弧；两色 A_C 分割 Σ，仅遗漏有限零测顶点。X0 两色胞腔内部不交；没有把这一事实搬到一般 X2。

原源为 μ_j=q_jds_Γj、μ_*=q_*ds_Σ。完整关系是
\[
W_j=p-S\mu_j=W_*+\sum_{C\in\mathcal C_j}\widetilde v_C,
\quad W_*=p-S\mu_*,\quad
L\widetilde v_C=-b_Cds_{\partial C}.
\tag{2.2}
\]
自身 q_j 只有在全部暴露匹配已支付后才由正问题唯一性恢复，不是自由控制。C 的 addendum 正确补充必要方向：等远场先给 U₁=U₂ 于 E；共同场在所有包络开弧零，完整弱迹零且原 p+出射，才能识别为 U_*。标准充分拼接不新增排除。

### 2.1 A、B、MAIN 的接口逐项核对

对任一合法包络值迹 f，令 z_f 为 E 上数学出射边值解。双线性外圈出射/出射 Wronskian 为零，原 p 留下
\[
\langle q_*,f\rangle_\Sigma=F_{z_f}(-d).
\tag{2.3}
\]
其边界表示是 \(\int_\Sigma(f\partial_\nu p-p\partial_\nu z_f)\)；即使 f 在某弧零，后一项仍在整张 Σ 上。这与协调者伴随短稿和 A(3.3) 一致。不是共轭配对，不能以 \(\|F_{z_f}\|_2>0\) 代替指定值非零。

在每个 C，合法完整值迹 f_C 的齐次可解性恰要求
\[
\langle N_C\xi,f_C\rangle=0\quad\text{对全部 }\xi\in E_k(C).
\tag{2.4}
\]
A 的修正是让所有这些矩恰为零；MAIN001 的第二攻击选择体强迫支付它们。B(6.4) 是包含体强迫的同一个完整相容条件。这三者的符号统一为
\[
\int_C\xi F_C=-\langle N_C\xi,f_C\rangle
\quad\text{若 }Lh_C=F_C,\ h_C|_{\partial C}=f_C.
\tag{2.5}
\]
MAIN001 的单色点极 h₀ 则在整个包络满足 \(\langle q_*,h_0\rangle=1\)，但湮灭迹是截断的 h₀1_A，而非 h₀ 全迹。下文不再混同两者。

## 3. 新联合攻击：点极加共同材料控制及胞腔控制

### 3.1 陈述、域、支持和全部外条件

从 MAIN001 作者命题 P1 取固定一颜色的点极组合；更一般下述恒等式只需
\[
\Pi=\sum_{l=1}^Nc_l\delta_{y_l},\quad y_l\in B,\quad
\langle\Pi,p\rangle=1,\qquad h_0=S\Pi.
\tag{3.1}
\]
使用 P1 时还具有 h₀ 在全部暴露顶点为零，以及一色所有完整核矩零。这些额外性质仍为未独立审查的 MAIN001 作者结果，不为下述基本源恒等式所必需。

允许数学控制 f₀∈C_c∞(B)，并对每个 C 取 f_C∈L²(C)，零延拓到平面。先取 f_C∈C_c∞(C) 计算，再由 L² 逼近、局部 H² 层势正则性和弱迹延伸；不假设核投影仍紧支于胞腔内部。定义一个**单一**数学测试
\[
\boxed{H=h_0-S_{\rm vol}f_0-\sum_CS_{\rm vol}(1_Cf_C),\qquad
LH=-\Pi+f_0+\sum_C1_Cf_C.}
\tag{3.2}
\]
它在 E 无源且纯出射。在原同一外圆 C_R 上
\[
(\partial_r-\Lambda_{\rm out})H=0,\qquad
(\partial_r-\Lambda_{\rm out})U_*=(\partial_r-\Lambda_{\rm out})p=:g_p.
\tag{3.3}
\]
原总场不被当成出射。H 在 B 的点极不进入 O 或任何胞腔积分；无需对 K 的边界积分。H 在全部原壁邻域 H²_loc，因而完整值迹和弱法向可用。其埋藏值迹记 t_C=H|B_C，暴露迹为 H|A_C。不以单侧 Dirichlet 近似替代完整源控制。

f₀、f_C 和 Π 全为数学测试数据，原 q_j、q_*、p 与物理实验完全不变。点极/控制组合的任一极限必须另付范数，本文先计算确切有限对象。

### 3.2 三份真实源的配对：先算全源，再算胞腔

原材料内 Sμ_*=p 给
\[
P(H):=\langle\mu_*,H\rangle
=1-\int_Bpf_0-\sum_C\int_Cpf_C.
\tag{3.4}
\]
这里 full Φ 的对称性与 Fubini 对平面二维 logarithmic 核及 L² 紧支体源成立；没有留下一个被丢掉的 regular remainder。X0 下 C∈𝒞_j 位于 G_j，另一颜色胞腔位于 D_j。故原两份完整源满足
\[
\boxed{\langle\mu_j,H\rangle
=P(H)+\sum_{C\in\mathcal C_j}\int_Cv_Cf_C.}
\tag{3.5}
\]
证明是逐域代入 \(S\mu_j=p-W_j\)：在本色胞腔 W_j=v_C，在另一色胞腔和 B 内 W_j=0。不是将两源 tensor 作对角收缩。

另一方面，真实零壁场 v_C 与同一个 H 的 Green 式为
\[
\int_Cv_Cf_C
=-\int_{A_C}q_*H-\int_{B_C}b_Ct_C.
\tag{3.6}
\]
符号来自 v_C=0 的整个边界，而非从外观猜测。所有角点用弱迹，不产生额外点源。两色求和得到
\[
\boxed{P(H)+\sum_C\int_Cv_Cf_C
+\sum_C\int_{B_C}b_Ct_C=0.}
\tag{3.7}
\]
把 (3.4) 代入，得到本次联合攻击的决定式
\[
\boxed{1=\int_Bpf_0
+\sum_C\int_C(p-v_C)f_C
-\sum_C\int_{B_C}b_Ct_C.}
\tag{3.8}
\]
且 \(p-v_C=S_jq_j\) 于该色 C，所以 (3.8) 的每一个体项都仍由**整张原 Γ_j 的真实源**实现；两个相位、全部 Hankel 正则/对数项同在。

这不是只重抄 B(6.3)：它把 MAIN 的独立归一化点极、实际三份源配对及任意全部胞腔控制具体接起来，明确显示那个原来的 1 会被哪一份完整原源项搬走。其结论仍为方法诊断，不是新增实际类排除。

### 3.3 共同材料修正与胞腔修正分别付什么

若 f_C=0 且全部 t_C=0，则 (3.8) 强迫
\[
\int_Bpf_0=1,\qquad P(H)=0.
\tag{3.9}
\]
这与 B 从负单位矩开始的 (5.6) 符号一致：本稿起点 +1、LH 的点源为 −Π，因此补偿控制需要 +1 原平面矩。补偿不必存在；若存在，其原配对必被完全抵消。B 的能量证明进一步给 H=0 于 O：逐 E_R 和完整 C 相加，A 上法向抵消，B 上 H=0，虚部只余全部出射模的正通量。没有将 K 当合法材料。

若允许 f_C≠0 而要求 t_C=0，则由 (3.7)
\[
P(H)=-\sum_C\int_Cv_Cf_C.
\tag{3.10}
\]
留下非零 P(H) 恰意味着还有真实胞腔体源配对，不是一个全核湮灭测试。令 \(\mathsf P_C\) 为整个实 Dirichlet 核在 L²(C;C) 上的正交投影，则
\[
\int_Cv_Cf_C=\int_Cv_C\mathsf P_Cf_C.
\tag{3.11}
\]
这利用实核基，不将双线性积分误作正平方。如果全部投影为零并且 t_C=0，P(H)=0，即使 f_C 非零或很大也一样。对应原矩恒等式为 \(\int_Bpf_0+\sum_C\int_Cpf_C=1\)。它不要求 f₀ 或 f_C 为零。

两相的准确伴随式是 (3.4)–(3.8) 的全体共轭，使用 \(\overline\Phi\) 与 \(\bar H\)。若保留出射 Φ 去配 \(\bar q\)，须加 \(\frac i2J_0\) 的完整差项，正如 MAIN001(3.10)；这里不换核来制造正性，也不引入任何第二物理入射。

### 3.4 近似控制的明确范数与固定场成本

设
\[
V_0^2=\sum_C\|v_C\|_{L^2(C)}^2,\quad
M_B^2=\sum_C\|b_C\|_{L^2(B_C)}^2,
\]
\[
\delta_f^2=\sum_C\|\mathsf P_Cf_C\|_{L^2(C)}^2,\qquad
\delta_B^2=\sum_C\|t_C\|_{L^2(B_C)}^2.
\]
这些系数是该假想**固定实际对**的有限数；实际原壁正则性给 M_B 有限，正常零点仍被通常计入。由 (3.7)、(3.11) 的 Cauchy–Schwarz，
\[
\boxed{|P(H)|\le V_0\delta_f+M_B\delta_B.}
\tag{3.12}
\]
因而若试图保持 |P(H)|≥a>0，同时让全核体矩及两色完整埋藏迹趋零，则不可能。仅在紧子弧上趋零、但端点/剩余弧有集中，不满足 δ_B→0。仅有 Dirichlet 小残差，也不给正常导数残差小。

在 f_C=0 的情形，还精确有
\[
|1-\int_Bpf_0|\le M_B\delta_B,
\qquad \|f_0\|_{L^2(B)}\ge
\frac{(1-M_B\delta_B)_+}{|B|^{1/2}}.
\tag{3.13}
\]
这里 |p|=1 使用了原幅值。没有跨几何统一常数、源范数上界、Runge 密度或可控性存在断言。点极靠壁、插值系数发散或控制范数发散均不被隐含允许为“有界小误差”。这些下界只封住所述控制近似捷径，不排除原物理对。

## 4. 把 A 的全核修正真正施到 MAIN 点极迹上

### 4.1 同一个 h₀，而非截断与原迹混用

先不加控制：H=h₀。MAIN001 的 h₀ 在全部暴露顶点零，所以其每个 \(h_0 1_{A_C}\) 是合法完整 H^{1/2} 迹；一颜色的全部核矩已为零。对另一颜色及一般 H，下面都须保持相同端点合法性。对于带控制的 H，H(v)=0 **不是自动的**；需额外施加
\[
\int_B\Phi(v,y)f_0(y)dy+
\sum_C\int_C\Phi(v,y)f_C(y)dy=h_0(v)=0
\tag{4.1}
\]
对所有 v∈X，或采用明确的端点修正并保留其源配对。本文只在 (4.1) 已支付时使用无附项的以下切色式；基本全迹恒等式 (3.4)–(3.13) 不需要它。

取每 C 的完整实核基 φ_{C,r}，选 A 的真实紧支测试 ψ_{C,a}，令
\[
M_{C,ra}=\langle N_C\phi_{C,r},\psi_{C,a}\rangle
\quad\text{可逆},\quad
r_{C,r}=\langle N_C\phi_{C,r},H1_{A_C}\rangle.
\tag{4.2}
\]
可逆性由开弧零 Cauchy 唯一性及完整有限矩映射满射证明，未缩成两个实际相位。设
\[
d_C=\sum_a(M_C^{-1}r_C)_a\psi_{C,a},\qquad
\chi=H|_\Sigma-\sum_Cd_C.
\tag{4.3}
\]
每个 χ|A_C 延零于 B_C 都湮灭整个核，局部齐次 adjoint z_C 存在且保留全部核自由度。E 上数学出射 z_E 取全值迹 χ。没有要求 H−z_E 在内部自动延拓。

在实际匹配下，写 v_C=Σa_{C,r}φ_{C,r}，则
\[
\langle q_*,d_C\rangle
=a_C^TM_CM_C^{-1}r_C=a_C^Tr_C
=\int_{A_C}q_*H.
\tag{4.4}
\]
因此联合修正的原配对恰为
\[
\boxed{\langle q_*,\chi\rangle
=P(H)-\sum_Ca_C^Tr_C=0,\qquad F_{z_E}(-d)=0.}
\tag{4.5}
\]
从完整 Green 可再次定位该减项：
\[
r_{C,r}=-\int_C\phi_{C,r}f_C
-\langle N_C\phi_{C,r},t_C1_{B_C}\rangle,
\tag{4.6}
\]
所以 (4.4) 的总和正是 (3.7) 中体项和埋藏迹的负和。

**对原 h₀ 的决定性特殊式：**本色 r_C=0，另一颜色的修正独自承担
\[
\boxed{\sum_{C\in\mathcal C_{3-j}}\langle q_*,d_C\rangle=1.}
\tag{4.7}
\]
这就是该联合构造未保持所需非零量的实际计算；不是仅称它为“投影问题”。不能先假设该修正配对小于1，再据此宣称排除。

若量化修正，有限维算子有 \(\|d_C\|_{H^{1/2}}\le K_C\|r_C\|\)，K_C 由已选 ψ 和 M_C^{-1} 决定；不存在已证的跨几何上界。在固定实际匹配下 \(|P(H)|\le(\sum\|a_C\|^2)^{1/2}(\sum\|r_C\|^2)^{1/2}\)。保留非零矩与全核矩同时小仍不相容；这种条件诊断不反驳物理匹配本身。

### 4.2 A 的局部修正没有自动支付 B 所需的法向拼接

z_E、z_C 的值迹在 A_C 相同，B_C 上 z_C=0，但法向跳跃
\[
\gamma_C=\partial_{\nu_*}z_E-N_Cz_C\quad\text{于 }A_C
\tag{4.8}
\]
未被 (4.2)–(4.3) 消去。不能把这个分片测试当成 B(5.2) 的全域无源出射控制。每一分片的齐次弱能量相加，保留全部人工接口，得到
\[
\boxed{\frac{\|F_{z_E}\|_2^2}{8\pi}
=\Im\sum_C\langle\gamma_C,\bar\chi\rangle_{A_C}.}
\tag{4.9}
\]
符号核查：E 的内边界贡献为 −\barχ∂νz_E，C 的外边界为 +\barχN_Cz_C，故实的内部能量等于外圈通量减去 Σ\barχγ_C。B 上值零，所有有限顶点由合法完整弱迹包含。此推导只在 E_R 和已付 Lipschitz 胞腔分别积分，不需要给 K 一个边界正则性。

新增齐次核 z_C→z_C+ξ_C 会改变 γ_C，却不改变 (4.9) 的配对：χ 湮灭全部实核法向，故其共轭亦湮灭，而 ξ_C 可为复杂组合。指定方向 F_{z_E}(−d)=0 与完整辐射范数非零可以并存，后者恰由接口法向跳跃支付。未证明 γ_C 能同时取零；若能且外部纯出射、B 全值零，则 B 的全图唯一性迫测试零，但这不迫原 V 零，因为原 V 有 g_p。

## 5. 完整外条件与源项：不能借控制名称删除任何一项

上面的 global H 只用共同球和胞腔源。为核查更宽的测试，取 E_R 内 Lh_E=F_E，胞腔内 Lh_C=F_C，在 A_C 具有同一个合法值迹 f，B_C 值为 t_C，令 g_h=(∂r−Λ_out)h_E。用 Λ_out 对圆的双线性配对对称性（整数模 η_n=η_{−n}），直接 Green 得
\[
\boxed{\int_{C_R}(h_Eg_p-U_*g_h)
+\int_{E_R}U_*F_E
+\sum_C\int_Cv_CF_C
+\sum_C\int_{B_C}b_Ct_C=0.}
\tag{5.1}
\]
它与 B(6.3) 逐项同号。没有要求法向连续，因为原 U_*、v_C 在 A_C 均为零，原场乘法向跳跃的双线性项为零；这绝不代表 γ_C 消失，(4.9) 已显示其 Hermitian 能量作用。

原来的 1 来自 (3.1)/(3.4) 的固定平面矩，绝非全体新入射数据。任何新增外部 F_E、外圈 g_h、胞腔 F_C 或 B 值迹，都必须在 (5.1) 中付原场配对。L(ph)=p(Lh+2ikd·∇h−k²h) 的全部体项仍在；没有将乘原平面的测试当作齐次。一个对 Dirichlet 值迹的密度结论不能替代全部值/法向相容，更不能忽略包围共同材料的孔。

B 的全圆盘近似反检查直接给：在包住 Ω 的环带 A 上，正规全圆盘 Helmholtz 解族到实际 U_* 的 L² 距离平方为
\[
\frac\pi8\sum_{n\in\mathbb Z}|F_n|^2
\left(\|Y_n\|^2-\frac{\langle J_n,Y_n\rangle^2}{\|J_n\|^2}\right)>0,
\tag{5.2}
\]
径向内积用 r dr；b_n=i^{n+1}F_n/4 给 π/8，Wronskian 给每个括号严格正，有限 J_n 和给 infimum 上界。它仅反驳填洞后的 Runge 捷径，不否定在真实 O 上的原场，也不证明 X0。

## 6. C 的不同原输入：亲自核对应力及导数，再接入修正接口

### 6.1 全壁严格符号是相容传递，不是相反符号

对真实 V，\(T_{ab}=\Re(\partial_aV\overline{\partial_bV})-\frac12(|\nabla V|^2-k^2|V|^2)\delta_{ab}\)。直接微分 div T=0。在零壁 \(Tn=\frac12|b|^2n\)。若 a_X=divX/2、S_X=symDX−a_XI，则
\[
\frac12\int_{\partial C}(X\cdot n)|b|^2
=\int_C[S_X:\Re(\nabla V\otimes\overline{\nabla V})+k^2a_X|V|^2].
\tag{6.1}
\]
平移给胞腔向量力零；膨胀给 \(M_*-M_j=2k^2\int_{Q_j}|U_j|^2>0\)。相同外圆项相减后正好留下真实储能，不是 M_*=M_j。几何截止引入迹零应变 S_X，不能因右端有正储能而丢掉它。

取原输入的数学导数 \(D_e=e\cdot\nabla-ik(e\cdot d)\)，则 D_ep=0，z_e=D_eU_j=D_es_j 出射、远场 ik e·(θ−d)F。这里没有新增入射。以 τ=Jn、κ=divn，零壁 Hessian 给
\[
z_e=(e\cdot n)b,\quad
\partial_nz_e=-\kappa(e\cdot n)b+(e\cdot\tau)\partial_\tau b-ik(e\cdot d)b.
\tag{6.2}
\]
因此完整虚通量是
\[
\Im(\overline{z_e}\partial_nz_e)
=(e\cdot n)(e\cdot\tau)\Im(\bar b\partial_\tau b)
-k(e\cdot d)(e\cdot n)|b|^2.
\tag{6.3}
\]
将全原壁力 \(\int_{\Gamma_j}\nu_j|q_j|^2=-\frac{k}{4\pi}\int(d-\theta)|F|^2\) 与导数辐射量代入，逐项简化 (a−b)²−2b(b−a)=a²−b²，得到 C 的准确关系
\[
H_j(e)=\frac{k^2}{8\pi}\int[(e\cdot\theta)^2-(e\cdot d)^2]|F|^2,
\quad H_j(d)<0.
\tag{6.4}
\]
在 B_C 上 n=−ν_j、τ=−τ_j、b=−q_j、∂τb=∂τ_jq_j，故 H 的胞腔积分正是暴露值减自身埋藏值。完整胞腔通量零与平移力零给 H_*=H_j，两个严格负值相等。没有除以 q、丢失正常零点或把反射配对变成模平方。

### 6.2 将这个新原导数实际接到 A 修正测试：留下埋藏法向项

不能只说“严格符号或许控制 γ”。对 §4 的分片齐次 z_E、z_C，与同一实际 z_e=D_eV 作双线性 Green。外圈两者均出射，Wronskian 为零。A_C 上 z_e=(e·ν_*)q_*，实际 z_e 的正常迹两侧相同；分片测试的正常差为 γ_C。B_C 上 z_C=0，却没有 ∂nz_C=0。于是
\[
\boxed{\sum_C\langle\gamma_C,(e\cdot\nu_*)q_*\rangle_{A_C}
=\sum_C\int_{B_C}(e\cdot n_C)b_C\partial_{n_C}z_C.}
\tag{6.5}
\]
初先在光滑片成立，完整弱配对给全弧版本；实际 z_e 光滑到原壁，有限顶点以缩小轮廓或弱 Green 包含。这个式子是本 main 另作的跨稿计算。A 上原 V=0 不能使导数 z_e 为零，B 上测试值零也不能删除测试正常迹。

对单一 global H 带胞腔控制，法向连续则相应式保留
\[
\sum_C\int_C(D_ev_C)f_C
=\sum_C\int_{B_C}\big[(e\cdot n)b_C\partial_nH
-t_C\partial_n(D_ev_C)\big],
\tag{6.6}
\]
其中 ∂n(D_ev_C) 必用 (6.2) 的全部曲率、切向源和原平面项。纯核心控制的外圈仍为两个出射场，零 Wronskian；若加 F_E，也有 \(\int_{E_R}D_eU_*F_E\)。要求 \(\mathsf P_Cf_C=0\) 不会使 (6.6) 左侧零，因为 D_ev_C 一般不在零 Dirichlet 核。

故 C 的严格 Hermitian 辐射符号没有变成 (6.5) 的双线性符号或小量估计。埋藏正常测试项和应变/储能项仍是完整未知量。本稿没有证明所有使用它们的未来方法都失败；只是这次实际接合仍未给原同步匹配的不相容。

## 7. 其他诊断的准确边界与本次最强信息

A 的完整圆盘计算在同一原 p 下保留所有整数 Hankel 模，给复观察方向的增长相对于几何 support 尺度为次指数。其 Wronskian 源系数 −2i/(πaH_n) 与 F_n=4iJ_n/H_n 的符号一致；固定 z 的 Y_n 主部和 factorial 余项估计支持所述增长上界。这只否定“非零实际法向+唯一支撑点就给正支撑增长率”的引理，未否定依赖两张完整原壁的更强估计。

协调者的局部两相诊断及 C 的挑战，证明范围仅是：非解析平坦零壁一侧可有两个独立实 Helmholtz 相位和横截共同零弧，而不穿该交点解析延拓。竖直 Poincaré、奇顶边迹、UCP 与解析因子反证均在该局部数学域中成立；没有原 p、实际 q_*、完整共振零胞腔或出射两壁实现。它不闭合也不否定原 X0。此处不把 C 的参与作者挑战称为整分支非作者验收。

**本次最强已支付关系**是 (3.4)–(3.8) 与其实际控制范数式 (3.12)：将独立归一化点极同时接到两个完整原源后，非零原矩只能经共同球平面矩、完整胞腔原源体项或两色全部埋藏迹转移；再用 A 的全核修正则由 (4.7) 精确扣掉那一个 1，且 (4.9)/(6.5) 保留未付正常跳跃。它是新的跨稿作者推导，**D**，没有新实际配置排除或全局新颖性主张。

**唯一第一未证箭头：**同一原固定 p、q_* 和完整两壁能否禁止全部暴露 conormal 的同步核实现。对于本次构造，尚无独立依据使 (3.7) 的保留项小、使 (4.7) 的修正不能恰取1，或使 (6.5) 的埋藏正常项具有所需符号。假设其中任一项应为零并不是证明。

**单一下一决定：保留本阶段 CHECKPOINT，停止把这组点极—全核修正—埋藏控制的相容预算继续当成未计算的非零机制；后续由原 main 按 C003 对 MAIN001/A001 的准确挑战范围作去留合流。** C003 不因此覆盖本 002 新证明。当前没有从已读三稿产生一个已带新原源输入的额外全局攻击，故不制造另一个弱引理；也不据作者已返回结束全轮。若后到挑战提出实质新输入或错误，则在原窗口、另编号稿中检验，旧稿不覆盖。C003 未读即保持 PENDING。

完整 X0、一般 X2、N2、M、原 CB2D 均 UNPROVED；新增排除类数0。R011 限定 S 与一份审查范围不变，R005 C 仍只在同源/同 S/同原 μ 的原范围；边界源 ds 不是 angular μ 的替代。R007/R008/R010 原范围不提升，R009 不重开。无完整候选，不触发全链审查或整题 verifier。

## 8. 复现与持久化说明

按本次 READ_LEDGER 区分原件全文、同上下文 hash 复用和仅 manifest 核字节。复算顺序：先 (2.5) 的负号，再 (3.2) 的 LΦ=−δ、(3.5) 中两色 W_j 的真实域，随后 (3.6) 求和得 (3.8)；以全部核正交投影证明 (3.12)；用 A 的 M_C 修正得到 (4.7)，勿将 χ 与 h₀ 混同；分别在 E_R/C 做能量与 D_eV Green 得 (4.9)、(6.5)。所有常数由完整二维归一化承担，无浮点或截模证据。

只写本 cwd 的新 002 文件；未调用/重试 memory 或 search、未直写库、未启动模型、物理辅助输入、服务或 verifier。固定文件保存不等于 native persistence 成功。原 main/Goal 的控制、发布、暂停和远端回读不由本稿执行或声称完成。
