**C127 candidate002：完整非线性成本与固定整观察壁来源卡**

2026-10-22；reader：sub61；execution_backend：PHAROS；SOURCE_READING / ADVICE_ONLY。
执行 [本次有界任务](../../tasks/focus-review-1200-20261022/HELPER_C127_COST_SOURCE_CARD.md)，服务于 [n37 新探针](../../tasks/focus-review-1200-20261022/N37_PHASE_VORTEX_BALANCED_NONLINEAR_RESPONSE.md)。

**可直接复用的是一个成功的、固定基体／固定振幅与相位的实际完整响应定理，包括强观察范数中的非线性余项。** 原两名非作者审查及 candidate002 各自补充均支持这个准确范围。本次补齐原 P 和原审正文阅读，不重审 C2，不重证整个历史，也不因未登记成本项目原生事实而降低旧定理信用。原文没有多相位实现定理、任意带符号目标或统一可累计控制成本。

**固定版本与承重位置。** 唯一原仓库为本项目 `materials/rethlas-history-20261021/repository.git`；archive commit：
`821773b2f62ab669a6ceef19759acc3b1618e1f9`。下文 P／S 是该提交下

    research/SPRINT-10D-20260905/A01/independent_relay_001/
    continuation_127/CB_NEXT_05/topology_T032/candidate002/

的 PROOF.md／STATEMENT.md。精确源字节保存在 [sources](../../subagents/sub61/review_binding/c127_cost_20261022/sources/)，每文件原路径、Git blob、SHA256、字节数和逻辑行数见 [SOURCE_MANIFEST.tsv](../../subagents/sub61/review_binding/c127_cost_20261022/SOURCE_MANIFEST.tsv)。全部 17 个恢复文件逐一通过原 Git blob 与本地字节比较；S/P/依赖/修订说明/冻结清单及四份原审正文的九项 SHA256 对原绑定／REVIEW_COVERAGE 均相符。

| 原承重文件／本次实际阅读 | 精确用途 |
|---|---|
| [P 全 1–167 行][P]；[S 全 1–45 行][S] | 本次完整补读，非旧卡的摘要信用。P：1–50 固定前向逆与 X；52–122 全二阶喷流、伪微分极限及完整观察；130–152 频率成本与归一化；154–167 准确限制。 |
| [R1 initial 全 1–338 行][R1] | 165–201 完整余项／无下界；203–230 完整观察及实际成本下界；130–149 相位与系数。 |
| [R2 initial 全 1–337 行][R2] | 176–214 伪微分与整输出；226–248 非线性／尺度；258–288 成本与固定 B；325 固定几何／间隙依赖。 |
| [R1 addendum 全 1–113 行][A1]；[R2 addendum 全 1–136 行][A2] | 两份 initial 原本审 candidate001；两份 addendum 分别全读 candidate002，绑定此次确切 S/P，并确认承重估计不变。不可把 initial 自动移给新字节。 |

P 的 Git blob 为 `18f326cfaa658d1f9a440cbe4699fc4ec1fae317`，SHA256 为 `d83c48b59073584e6be2c9e33d98b8c094cc1ee35d691bf37261389420e24074`；S 的 SHA256 为 `a9e8fb919c65911d21be19534339df63f7eae01ab5add7f18d77f8d10be2cbc7`。candidate002 仅明确三项连通性／两体前件、撤去单调读法，并将 P68 的歧义 `L Phi` 改为 Helmholtz 算子；不是新增响应估计。原历史状态为两份独立非作者审查支持，service NOT_SUBMITTED、NOT_FORMALIZED；本卡不启动新 gate。

**准确物理对象与归一化。** 固定合法 CB 单体 D、预先给定 k,d、系数一的 p；令 q 为其完整实际法导，E_D／Λ_D 为完整出射 Dirichlet 解算子／DtN。在固定紧支撑避零片上取实 a、φ，且 |∇Γφ|>0。S 是存在性陈述；P 对选定的 a、φ 推导以下公式，另在 P124–128 选出 r≠0：

\[
 J=\Im(\bar q\nabla_\Gamma q),\quad
 e=\nabla_\Gamma\phi/|\nabla_\Gamma\phi|,\quad
 r=\operatorname{div}_\Gamma
       [a^2|\nabla_\Gamma\phi|^{-1}(I-e\otimes e)J],
\]
\[
 h_N=a\cos(N\phi),\qquad
 g_N=Hh_N^2+2h_N\Re\frac{\Lambda_D(qh_N)}q,\qquad
 W_N=-E_D[qh_N].
\]

沿单个真实法向图 ρ(t)=th_N+t²g_N/2 的第二 Eulerian 导数满足
\[
 Z_N|_\Gamma=2i\,h_N\,
 \frac{\Im(\bar q\Lambda_D(qh_N))}{\bar q}.
\]
补偿含完整 Λ_D，特别保留其辐射虚部；只在已付避零支撑上除 q。入射始终为原 p。

对纯远场取 Yσ 为复特征球 Kσ 上的 sup 范数，m_N=‖W_N^∞‖Yσ。**固定整观察壁版本必须另取**
\[
 \|v\|_X=\|v^\infty\|_{Y_\sigma}
       +\sup_{K_\eta^{\mathbb C}}|v|,
 \qquad m_N=\|W_N\|_X,
\]
其中 A=D 严格内含于固定 B，两体及整个壳满足 S39 前件；K 是整个 Γ_B 的固定实 collar，位于 A 的流体内。P44 选固定偏移壁 Γ_A′，图延拓支撑在其内，令 δ=dist(K,Γ_A′)>2η；复核的平方距离实部为正，完整出射表示直接给 X 界。稍缩实 collar 后，Cauchy 估计给整个 Γ_B 的每个固定 C^m 值和同向法导界，**不要求 B 解析，也未用远场到近场的逆延拓估计**。[P28–50、110–122；R1 46–67；R2 122–138]

两种版本分别在自己的范数中定义
\[
 0<m_N=O_L(N^{-L})\quad(\text{每个固定 }L),\quad
 t_N=\sqrt{Nm_N},\quad
 \varepsilon_N=t_N^2/N=m_N,\quad
 \rho_N=t_Nh_N+\tfrac12t_N^2g_N.
\]
**除逐 N 严格正性外，没有 m_N 的定量下界或下衰减率，没有指数型／双边率、单调性或有限算法求值保证。** 严格正性来自非零 qh_N 与完整出射映射的单射；超代数上界来自完整光滑核上的反复分部积分。原审明确说不需要下界即可完成该存在性构造。远场 m_N 不可直接替代 X 的 m_N。[P118–122、143–146；R1 201、226；R2 234–248]

**原文真正给出的常数依赖。** 以下列的是原估计依赖的固定数据，非本卡补出的定量统一定理；原文没有给每项依赖的显式幂或数值。

| 常数／合法半径 | 依赖与已付范围 |
|---|---|
| 固定前向逆 M=‖A(0)⁻¹‖、C_A、解析球 | 固定 D、k、截断外球、完整出射 DtN、固定 collar 延拓与图范数。P26 给 ‖A(ρ)−A(0)‖≤C_A‖ρ‖C¹；在另满足图合法性且半径 <1/(2MC_A) 的球内逆 ≤2M。无内 Dirichlet 非共振假设，无任意基体族的一致 M。 |
| 形状 Taylor 常数 B₁,B₂,B₃ | 上述固定前向逆／系数／迹常数、原载荷 ℓ_p（故含固定 d）、所选完整观察范数。它们在选 a、φ 之前确定；不依赖 N,t。X 版本还依赖固定 Γ_A′、B、K、η、δ；未给 gap→0 时的统一界。 |
| ‖h_N‖C^m、‖g_N‖C^m 的 C_m | 固定 a、φ 的相应有限导数，q、H、1/q 的支撑内导数，固定 Λ_D 的 Sobolev 界、图册／嵌入常数。若记 c_q=inf|q|>0 于支撑的固定稍大避零片，除法成本依赖 c_q；不控制靠近 q 零点的退化。 |
| 伪微分 O(N⁻¹) 的测试常数 | 有限个固定符号／a／φ 半范数、非临界相位条件、测试 b 的有限半范数。反复分部积分所需的 c_φ=inf|∇φ|>0 及导数成本属于这些固定相位数据；原文未给 c_φ→0 的率。 |
| C_L（任意阶线性衰减） | 除上项外含完整观察核的所需源变量导数、分部积分阶数 L；每个 L 各有常数，不是对所有 L 的单一界。 |
| X→整壁 C^m 常数／几何安全性 | 固定复宽 η、缩 collar 余量、B 的固定图册／法向及 m；图的 C¹/C² 合法半径依赖固定 reach/collar。正 gap 保持是充分大 N 后位移小于原 gap 的一半，不是跨接触的估计。 |

**完整余项与实际响应尺度。** P35–40 的完整输出映射 \(\mathcal F\) 满足
\[
 \|\mathcal F(\rho)-\mathcal F(0)-D\mathcal F(0)\rho
       -\tfrac12D^2\mathcal F(0)[\rho,\rho]\|
       \le B_3\|\rho\|_{C^1}^3.
\]
P132–141、R1 165–182、R2 226–232 给每个固定 m：
\[
 \|h_N\|_{C^m}\le C_mN^m,\qquad
 \|g_N\|_{C^m}\le C_mN^{m+3},
\]
\[
 \|\operatorname{Rem}(N,t)\|
 \le C\{|t|^3N^5+|t|^4N^8+(|t|N+|t|^2N^4)^3\}
 \le C'|t|^3N^5\quad (|t|N^3\le1),
\]
还须位于上述固定 Taylor 球。余项包括 Hessian 的 t³h_N,g_N 和 t⁴g_N,g_N 项，非只写一个依赖 N 未量化的 o(t²)。

伪微分机制保留完整出射算子。P68–100 以层算子 parametrix 而非假设单层可逆，得 Λ_D=L+iK，其中 L 实对称、主符号 −|ξ|，K 为实对称 smoothing。写 q=u+iv，有
\[
 \Im(\bar q\Lambda_D(qh))=(\mathcal C+\mathcal R)h,\quad
 \mathcal C=M_uLM_v-M_vLM_u,\quad
 \mathcal R=M_uKM_u+M_vKM_v,
\]
\[
 \sigma_0(\mathcal C)=i\widehat\xi\cdot J,\qquad
 \int b h\mathcal Ch=\tfrac12\int h[M_b,\mathcal C]h,\qquad
 \sigma_{-1}([M_b,\mathcal C])
 =-|\xi|^{-1}\nabla b\cdot(I-\widehat\xi\otimes\widehat\xi)J.
\]
低阶符号在此交换子中降至 −2 阶；\(\mathcal R\) 的完整辐射贡献在光滑核测试下超代数小。交换子的一半与实余弦平均的一半共同给壁上系数 1/4；最后另有 Taylor 的一半。P94–122 由此证
\[
 N\!\int b\,h_N\Im(\bar q\Lambda_D(qh_N))
 =\tfrac14\!\int b r+O_b(N^{-1}),
\]
再以完整、统一光滑的观察核除 \(\bar q\) 作测试，得
\[
 \|NZ_N-\tfrac i2E_D[r/\bar q]\|_X\le C/N
\]
（远场版本相应替换 E_D／X）。因此固定 B 的实际同 p 差满足
\[
 \frac{U_{D_N}-U_D}{\varepsilon_N}
    \longrightarrow \tfrac i4E_D[r/\bar q]\ne0\quad\text{于 }X.
\]
原三项估计合写为归一误差至多 \(C/N+t_N+C t_NN^6\)：线性项除 ε_N 为 t_N，余项除 ε_N 为 C t_NN⁶，二阶核误差为 O(N⁻¹)。这给 N 中的收敛控制，**不提供 ε_N 中可反解的尺度律**。

几何成本的原界及其直接换写是
\[
 \|\rho_N\|_{C^m}
 \le C_m(t_NN^m+t_N^2N^{m+3})
 =C_m(\sqrt{\varepsilon_N}\,N^{m+1/2}
                  +\varepsilon_NN^{m+4})\longrightarrow0.
\]
同一序列对每个固定 m 成立；常数不对 m 一致。[P150–152；R1 194–199；R2 244–248]

**已经证明的成本障碍就在原审中。** [R1 第230行][R1]、[R2 第266行][R2] 都明确给出：固定非零 a 和非临界 φ 使 ‖h_N‖C⁰ 最终有正下界，且 t_N‖g_N‖C⁰→0，故
\[
 \|\rho_N\|_{C^0}\ge c t_N,\qquad
 \frac{\|\rho_N\|_{C^0}}{\varepsilon_N}
       \ge c\frac{N}{t_N}=c\sqrt{N/\varepsilon_N}\longrightarrow\infty.
\]
这排除把**这条已构造序列**说成几何成本 ≤常数×响应尺度的修正器；不是根据一个发散的上界猜下界。它不排除另一构造、较弱尺度控制或在额外预算下可求和的迭代。原文没有一般“非线性迭代不可能”定理；后续 target／phase-lock／source-return 试验仍属 AUTHOR_RESEARCH，不能借两份 response 原审升级。[原 RESULT 及 FINAL_SCOPE_ADJUDICATION_003]

**交叉项和一致性的准确边界。**

1. P102 的 cross terms 仅指**一个**实余弦的 ±Nφ 所形成的 ±2Nφ 项；|dφ|>0 支付其非驻相衰减。P138 的 mixed terms 则是前述完整 Taylor 的 h,g 混合项。这两类都不是不同 φ_j 的多相位叠加定理。
2. P54–64 的精确二阶迹公式对给定实光滑 h 的补偿有用，但 candidate002 没有证明有限叠加的整 X 极限、相位碰撞／驻相交叉贡献或随相位数的成本。用总 h 补偿须保留 Hh² 与 hΛ_D(qh) 中全部交叉项；把各 g_j 直接相加不能引用这份原证明完成。
3. **已证一致性**：固定小 C¹ 图球的前向 Taylor；固定 a、φ 下 N,t 无关的常数；伪微分估计对有限半范数有界的测试 b 家族；整个固定复观察集合；同一序列的每个固定 m。**未陈述／未证明**：a、φ、目标 r、基体 D 或变化 gap 的任意有界家族共同控制。只有上半范数有界，未保持避零、非临界性、前向逆及观察间隙，不能从本文得到统一常数。
4. r 是具体平方振幅生成的紧支撑散度，故有零积分兼容；这不是“所有零积分目标”的像定理。h→−h 或 φ→−φ 不反转该二阶方向。原文无任意 ±r 实现、目标有界集上的选择／右逆／连续依赖；也无一阶像**闭包**排除。[S33–45；P154–167；R1 228；R2 329]

**n37 新旧接口。**

| 可继承的原输入 | n37 仍须在自己的实际对象上新付的箭头 |
|---|---|
| 固定避零支撑、原 p、完整 Λ_D 的精确补偿与完整 Taylor 余项 | 实际横截 q 零点周围所选环带的正循环／平衡协方差及准确兼容目标域。C127 非常相位只保证某个非零方向，不给这一循环构造。 |
| 单相位的伪微分／整 X 转移 | 一个真实整壁中的有限多相位实现，全部交叉项及相位条件；须把新的 profile 成本代入完整余项，不只处理张量代数。 |
| 每个固定配置的正 m_N、源范数幅度选择 | 两个符号各自的实际几何及强 X 归一极限；不能相减两份物理场充当一个负方向，也不能预设多相位 W_N 的严格正性／共同尺度。 |
| 本卡列出的逐配置成本及成本下界 | 若要服务进一步整壁修正，还需目标选择与响应大小、误差、几何安全余量的联合预算。仅有双侧归一方向，仍不自动得到可累计效率。 |
| 固定 B 的完整值／法导观察 | 若最终同时移动 B，原首阶项 h_B(q_B+Λ_Bf)、f=U_A|Γ_B 仍须保留；固定 B 定理不代付它。 |

本卡只恢复上述来源与架构边界，不证明 n37 的循环／张量／多相位命题，也未否定该新机制。新的两侧可达性若成立会超出 C127 的原单方向结论；能否馈入完整零壁闭合，仍取决于它实际得到的成本与目标范围。

**阅读账与结束。** 完整逐文件／逐段记录见 [READ_SCOPE.md](../../subagents/sub61/review_binding/c127_cost_20261022/READ_SCOPE.md)。新增个人阅读信用仅为 sub61 的 C127 candidate002 P 全文、两份原 initial 与两份相关 addendum 全文及指定元数据；不向 main 转授，不宣称 C127 所有作者后续、C067 原件或 C099 原件本次已读。只写本公开卡及其精确来源附件；无数学计算、新 actor、gate、策略／事实／GM／Goal／模型／账户修改、上传或外发。本次有界后继自然结束。

[P]: ../../subagents/sub61/review_binding/c127_cost_20261022/sources/candidate002/PROOF.md
[S]: ../../subagents/sub61/review_binding/c127_cost_20261022/sources/candidate002/STATEMENT.md
[R1]: ../../subagents/sub61/review_binding/c127_cost_20261022/sources/reviews/R1/INITIAL_REPORT.md
[R2]: ../../subagents/sub61/review_binding/c127_cost_20261022/sources/reviews/R2/INITIAL_REPORT.md
[A1]: ../../subagents/sub61/review_binding/c127_cost_20261022/sources/reviews/R1/ADDENDUM_001.md
[A2]: ../../subagents/sub61/review_binding/c127_cost_20261022/sources/reviews/R2/ADDENDUM_001.md
