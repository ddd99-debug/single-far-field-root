Run_id: 20261024T055420Z_7e41057a6357. Statement: # W1 candidate statement and exact original target

Status: AUTHOR_DRAFT_FOR_INDEPENDENT_REVIEW. Terminal verdict: CHECKPOINT.

The proposed local resolution is A/B/C on the sole new joint state, relative to the exact historical inputs in PROOF section0. It includes actual positive-scale occupancy <=1/2, positive residual, Y+ correction <=e/128 and its normalized bound, and a same-state effective linear consumer <=3e/128 with one real physically balanced smooth pair and all fixed-order prices. No independent acceptance, numerical certificate, physical next update or CB conclusion is asserted.

The text below is the original complete input markdown byte content, without shortening or paraphrase. Its internal proposal/status language remains historical task text; AUTHOR_RESULT.md states this author's result.

## statement

# W1 候选主命题：新联合首输出的实际光学占据与线性消费者

STATUS = AUTHOR_PROPOSAL_NOT_NATIVE_VERIFIED

以下是本次根协调准备的具体证明路线，不是已通过原生审查的新定理。必须检查全部规范化、依赖及新状态量词。本轮应尝试 A/B/C；每个拟送审部分须提交其完整证明与实际依赖，A/B 可以独立接受。若 C 未闭合，标 OCCUPANCY_ACCEPTED_CONSUMER_OPEN，不称完整线性消费者完成。不能仅审第 6 节的代数，而遗漏实际参数存在性。

## 1. 目标与身份

固定原任意给定 k>0、d∈S²，唯一单位平面波 exp(ikd·x)。沿用 ac6 的完整 CB 几何、原始 X/Y+、完整 FF4、材料法向和物理面积。

两个身份分列：

- AC6_FROZEN_FIRST_OUTPUT：旧 n,h,δ,f、完整源、实际根和首步全部冻结。旧 P 既未证成立，也未证失败。
- AC6_NEW_JOINT_W1_FIRST_OUTPUT：本轮明确采用的一次新的联合初选。其新 n,h、完整源、根和首步必须共同选择，不能拼用 4137/R7/R39，也不能搬旧 a29 的价格常数。

原观察空间：
\[
X=H^2(\{50/k<|x|<52/k\})\oplus H^2(S^2),\quad
Y_+=H^2(\{46/k<|x|<54/k\})\oplus H^2(S^2).
\]
球面分量完整 FF4，范数和实内积沿用 ac6。所有材料保持在 |x|<44/k。

主交付分三项：
A. 一个完整实际新首输出占据 P，且留出两倍余量；
B. 同一实际目标的光学校正和前 n,h 固定的 Y+ 归一化上界；
C. 在新实例重建 a29 所需价格常数，给同一组全阶有限线性 profiles。

A/B/C 的接受范围分列。若 C 真有缺口，不得撤销已完成 A/B，也不能把旧价格偷接进 C。整体原题继续 CHECKPOINT。

## 2. ac6 中可以消费的已接受输入

完整阅读 ac6 statement 和 proof，特别是 §§5、7、8，并核对实际 native 20261023T091656Z_438f95713f5a：

1. 固定真实参考环面 B0，完整 q0=∂ν U_B0 非零。先于 n,h 选择一次有限实 Fourier 轮廓 f、宏观 δ、L、ell=||L||X、η>0、v0=||V0||X>0、t0=1/4、e_* 和完整外壁图册半径 rB。
2. 该外壁图册中的完整前向逆、实际 conormal 和真实面积因子，具有 n,h 前固定的控制；真实响应 V_b 在 Y+ 有统一界 C_V^+，在 X 下界 v_-=v0/2。
3. 原有限设计与正尺度传递给
\[
R_0=s^2L+\varepsilon,\quad
\|\varepsilon\|_{Y_+}\le s^2\ell\eta/16,\quad s=2\pi/n.
\]
4. 首步是真实外壁路径 B_u=B_{uf}、0≤u≤a，其中
\[
a=t_0(R_0,V_0)_{\mathbb R}/v_0^2,\qquad
0<a\le t_0 e_0/v_0.
\]
内 D* 完全不动，但其完整逆和所有原物理源保留。
5. 首输出仍满足同一五项资格，且
\[
(1-\eta/16)s^2\ell\le e_0\le(1+\eta/16)s^2\ell,\quad
\kappa e_0\le e_1\le e_0,\quad \kappa=47/64.
\]
6. ac6 §8 的宏观常数先定、再取充分大有限偶数 n、最后对该有限设计一次取严格正 h 的顺序，以及所有原 predicates，必须原样保留。

依赖不是“所有 h 都合格”。原 ac6 定理证明了每个符合其有限设计限制的 n，可以随后联合选定一个正 h；新增不等式必须在此顺序内消费。

## 3. 新的外壁光学常数，必须在 n,h 前固定

本节新增统一界默认沿原固定轮廓 b=uf 的小参数区间成立。

记
\[
m_0=\int_{\partial B_0}|q_0|^2\,dS>0,\qquad
\gamma=k/(16\pi^2).
\]

使用 ac6 §5.1 的真实面积拉回和 §5.4 的完整 conormal 变化，推导一个实际前向常数 C_m，使
\[
|m(B_b)-m_0|\le C_m\|b\|_{C^6}.
\]
其中
\[
m(B_b)=\int_{\partial B_0}
|q_b\circ\Psi_b|^2\,\det D\Psi_b\,|D\Psi_b^{-T}\nu_0|\,dS_0.
\]
不能省略面积或把模型 q 替代实际 q。

选固定正 r_opt≤rB/4，使 ||b||C6≤r_opt 时 m(B_b)≥m0/2。

再从同一完整外壁逆、固定 trace lift、实际 q_b 的 H^{1/2} 界和完整观察算子证明
\[
\|W_b\|_{Y_+}\le C_W<\infty,\qquad
W_b=\operatorname{Obs}E_{B_b}^+(i q_b). \tag{1}
\]
可采用完整弱算子/trace lift 的乘积常数表达式；每项定义、作用空间、统一范围及真实边界 pullback 必须给出。不能只写“连续所以有界”，也不能假设任意无限维有界图册自动紧致。

新增 C_m、C_W、C_V^+ 的统一估计只需在事先固定的一参数闭区间
\[
b=uf,\qquad 0\le u\le r_{\rm opt}/F_6^+
\]
上建立；下文新增统一估计只在此范围内消费。为先取得 C_m 再缩小 r_opt，可先在 0≤u≤rB/(4F6+) 的固定小区间取得界，再取子区间。无需使用无限维 C6 球的紧致性。完整外壁逆与强正则性保留 ac6 已接受的邻域估计。

r_opt、m0、C_W、C_V^+ 均只用已经固定的宏观外壁对象，在 n,h 之前确定。此步骤不得偷引新的内壁完整逆来获得“统一外壁常数”。

## 4. 增加明确限制，实际占据同一正参数窗口

令 F6+=max(1,||f||C6)，取
\[
E_{\rm opt}=
\min\left\{
\frac{r_{\rm opt}v_0}{2t_0F_6^+},
\frac{m_0}{1024\gamma C_W}
\right\}>0. \tag{2}
\]

在 ac6 §8.1 的全部原条件外增加
\[
(1+\eta/16)s^2\ell\le E_{\rm opt}. \tag{3}
\]

右侧已经固定且为正；证明与原源条件的交集仍包含充分大有限偶数 n。然后固定该 n 的有限源设计、三列、原负载、全 Gram、路线、源行、参数盒、几何余量和六根方程；按 ac6 §8.2 的全部原条件一次选取正 h，同时取得该 h 下同一分支的实际六根、完整物理场与补场。不得用 h=0、对固定 n 不成立的统一误差或未付的 C1 源传递。

完整实例产生后，
\[
e_0\le E_{\rm opt},\quad aF_6^+\le r_{\rm opt}/2,\quad
m_1\ge m_0/2,\quad \|W_1\|_{Y_+}\le C_W,\quad 0<e_1\le e_0.
\]
因此候选实占据结论为
\[
\boxed{\frac{256\gamma e_1\|W_1\|_X}{m_1}\le\frac12.} \tag{4}
\]

(4) 比旧 P=e≤m_B/(256γ||W_B||X) 多出两倍余量。完整首输出资格、全路径界和有限实际费用仍由同一新参数下的 ac6 证明给出，不是另一个被拼接的见证。

(4) 必须接受为实际新实例上的命题，而非“假设 e 足够小”的条件性代数。W1 的非零性由下节 ell_B(W1)=m1>0 给出，避免除零。

## 5. Y+ 归一化输入也要属于这个实例

令 C_V^+ 控制完整外壁邻域中 ||V_u||Y+。沿同一真实首步
\[
R_1=R_0-\int_0^a V_u\,du.
\]
结合原正下界 e1≥κe0，候选前 n,h 固定上界为
\[
\frac{\|R_1\|_{Y_+}}{e_1}\le\overline L_R
:=
\frac{\|L\|_{Y_+}/\ell+\eta/16+
t_0(1+\eta/16)C_V^+/v_0}
{\kappa(1-\eta/16)}. \tag{5}
\]

实际比值在新实例生成后确定；事先固定的是其上界 \(\overline L_R\)，不能说实际比值不依赖 n,h。原有限 h 完整源误差和原路径积分都保留。

## 6. 同一实际状态的光学投影

以下省略首输出下标。定义
\[
R=\operatorname{Obs}(U_B-U_D),\ e=\|R\|_X>0,\ 
V=\operatorname{Obs}E_B^+(q_B f_B),\ v=\|V\|_X>0,
\quad T=\frac e{2v}V,\quad Z=R-T.
\]
这里 f_B 专指 ac6 (S8) 对原固定 f 的真实输运：
\[
f_B(\Psi_{af}y)=f(y)\,\nu_0(y)\cdot\nu_B(\Psi_{af}y),
\]
不是重新选取的有利轮廓，也不是 a29 中另一个自由外壁控制槽。

定义完整 FF4 光学泛函
\[
\ell_E(w)=\operatorname{Im}F_w(d)
-2\gamma\operatorname{Re}\int_{S^2}F_w\overline{F_E}.
\]

在新实例上核对 a29 proof §2 的实际 Wronskian 与法向符号：
\[
\ell_B(W)=m_B,\quad \ell_B(V)=0,\quad
\ell_D(R)=\gamma\|F_R\|_2^2,\quad
(\ell_D-\ell_B)(w)=2\gamma\operatorname{Re}\int F_w\overline{F_R}.
\]
于是 |\ell_D(Z)|≤2γe²。用 (2)–(4) 证明
\[
\ell_D(W)\ge m_B/2,\qquad
\lambda=\frac{\ell_D(Z)}{\ell_D(W)},\quad Z_c=Z-\lambda W,
\]
\[
\ell_D(Z_c)=0,\qquad
\boxed{\|Z-Z_c\|_X\le e/128}, \tag{6}
\]
并且
\[
\boxed{
\frac{\|Z_c\|_{Y_+}}e\le
\overline L_Z:=\overline L_R+\frac{C_V^+}{2v_-}+\frac1{128}.
} \tag{7}
\]

\(\overline L_Z\) 也在 n,h 前固定。Z_c 是同一实际出射场的线性组合，在 |x|>46/k 齐次出射，具有 a29 所需 Y+ 输入。无须向物体内部免费延拓。

W 是分析辅助场，不是新物理入射、复形状位移或直接施加的 iq_B 边界执行器。新结论也不声称原 R 精确属于 b=0 时的控制闭包。

## 7. 在新实例重建 a29 价格：不能搬旧常数

a29 statement 字面固定旧 ac6 首输出。若要把 (7) 消费到 profile，就在新 D* 上完整重实例化其 proof §§4–8 和有关定义附录：

- 新实际 q 图册、非零环带和 Q0⊂⊂Q1⊂⊂Q2；
- 正确物理面积密度和真实支持；
- 新完整逆 K_D,56、q 及局部倒数界、传播路径与步数 J；
- 前向定义的 C_Q、C_sm、C_mol,j、β=2^(-J-1)、σ0。

这些常数允许依赖新 n,h，但须在目标逼近 profiles 之前固定，不能反过来定义成成功控制的价格。所有使用的前驱输入要匹配新实例。

令有效线性内壁映射
\[
\mathcal K_D(\varphi,r)
=\operatorname{Obs}\left[
E_D^+(q_D\varphi)+\frac i4E_D^+(r/\overline{q_D})
\right],
\]
其中 φ,r 是支撑在新实例实际 x(Q2)⊂⊂A1 内的实光滑函数，r 对真实物理面积严格零均值；只在这个非零 q_D 支撑上形成 r/overline(q_D)，再按零延拓理解边界数据。||(φ,r)||H4 使用 a29 的两分量平方和范数。

目标取 -Z_c，误差 d0=e/64。由 M=||Z_c||Y+≤e\overline L_Z，候选规范化界为
\[
\widehat B=(C_Q\overline L_Z)^{1/\beta}128^{1/\beta-1},\qquad
\sigma=\min\left\{\sigma_0,\frac1{128C_{\rm sm}\widehat B}\right\}. \tag{8}
\]
完整消费 a29 后，应得到同一组 profiles：
\[
\|\mathcal K_D(\varphi,r)+Z_c\|_X\le e/64,\quad
\|(\varphi,r)\|_{H^4}/e\le C_{\rm mol,4}\widehat B,
\]
\[
(\|\varphi\|_{C^2}+\|r\|_{C^2})/e
\le C_{\rm emb}C_{\rm mol,4}\widehat B,
\]
\[
(\|\varphi\|_{C^j}+\|r\|_{C^j})/e
\le C_{\rm mol,j}\widehat B\,\sigma^{-j-1}
\quad\text{每个固定 }j. \tag{9}
\]
由 (6)，完整有效线性消费者为
\[
\boxed{\|R+\mathcal K_D(\varphi,r)-T\|_X\le3e/128.} \tag{10}
\]

核对 K 的符号与残差定义；不能把期望减量 Z 和实际 δR 的号混淆。若 M=0，按原定理用零控制；若用非零性简化，须先证明。此处所有 j 必须属于同一组 profiles，不为每阶另选控制。

## 8. 必须保留的未证边界

(8)–(9) 中 C_Q、β、K_D,56 和 q 图册常数可能随新 n,h 严重恶化。\(\overline L_Z\) 统一有界不推出 \(\widehat B\) 统一有界，更不推出 e\widehat B 可放进实际几何余量。

(10) 是有效线性目标，不是新的真实双壁路径。N37 的正幅度序列是否达到有用幅度、混合项/完整补偿、全部真实费用和终点 V 漂移仍属 W2。不能为了继续降低 e 而在价格已经算出后再换 n,h 冒充同一实例。

本轮不解决一般 CB、T_QN、精确反例、不变更新或无穷费用可求和。若 C 未闭合，准确接受 A/B 后，第一缺口可能是新状态的价格接口；不能自动跳过它直接写 W2。

## 9. 核验与阅读接口

必读 ac6、a29 完整正文及真实 native 返回。本轮实际依赖如下，按消费范围读取准确原文；不把全部历史当入场条件：

| 输入 | 用途 | 边界 |
|---|---|---|
| 9c6765dbbdd8695f | 完整逆、trace lift、强 conormal 与分离观察 | 若新增 W 界超出已接受接口，补读并证明对应缺项 |
| edce6d1507222d53 | 原平面波、物理面积和 Green/FF4 Wronskian | 不凭旧总结改法向或归一化 |
| affc6ad13adab66d | 有限 n 源展开、完整正 h 传递 | 保留 ac6 §8 消费的全部 predicates |
| 3079f11ab880c409 | 新实例的弱 incoming source 与对偶接口 | 不把弱拓扑范围直接当强 X 定理 |
| be009316fe50f7a8 | 初始实际环面 collar 与源几何 | 只按 ac6 的准确接受范围使用 |
| 91c17995419db195 / N37 | 有效 phase slot 的来源及局限 | (10) 不继承有用幅度物理可支付性 |

513 极限、R7/R39、动管 R8 后续和无关二维结果不作为本轮 W1 前置依赖；它们仍在全部数学历史的补读队列中。

A/B 送审必须覆盖真实 C_m/C_W、n/h 选择顺序、完整初始源与首输出、P/Y 实占据及范围；C 送审另须覆盖同新状态价格实例化。A/B 可独立接受，C 未闭合时明确未完成式(8)–(10)。若只审光学代数，不算实际占据完成。所有接受均保留物理实现未证边界。
. Proof:
# Finite W1 proof candidate on one new joint initial state

Status: AUTHOR_DRAFT_FOR_INDEPENDENT_REVIEW. RH_MODE=RETHLAS_ONLY; history visibility=V2_FULL_HISTORY, restricted to staged inputs. No model-backed search, subagent, verifier, formalizer or publication was invoked. All assertions below are an author derivation relative to the explicitly named historical interfaces. Historical run bindings are separated in DEPENDENCIES.json; six remain pending coordinator binding. No historical verdict is used as a mathematical argument.

## 0. Exact dependency boundary and notation

Write ac6 for fact ac6edaca56e3ddfa (SHA20e70b...a18c), a29 for a29d2dae13ff679c (SHA60dc6b...3206), and use the full identifiers and hashes in DEPENDENCIES.json for every other abbreviation. All sources are at the immutable source commit in input/SOURCE_LOCK.json. Paper identifiers/arXiv/theorem numbers of new external results: NONE; no external-paper result is directly imported. Internal historical inputs are:

- **ac6 statement S1–S13, proof §§0–8:** for each prescribed k>0 and d, the coefficient-one plane on the stated torus gives a nonzero real finite Fourier profile f, one admissible small positive gap delta, full source L, ell=||L||X>0, v0>0, eta=(L,V0)_R/(ell v0) in (0,1], mu=eta/8 and t0=1/4. Its complete outer chart has fixed weak inverse/strong collar/shape-response bounds before n,h. For every sufficiently large finite even n satisfying its finite design predicates one can choose a single positive h on the prescribed same-six-root branch satisfying all §8.2 tests. The actual complete source obeys ||R0-s²L||Yplus<=s²ell eta/16. Its actual first outer path fixes D*, gives 47e0/64<=e1<=e0, and retains the same five eligibility predicates, positive geometric reserves and all fixed-order finite costs. The full source and the choice predicates are restated in PARAMETER_WINDOW.md and §3 below. No invariant iteration is imported.
- **9c6765dbbdd8695f, incorporated Part I §§0–2 and Part II:** a fixed smooth bounded legal body with connected exterior has an invertible complete weak outgoing problem on the entire truncated exterior with the exact sphere DtN. A supported trace lift solves H1/2 Dirichlet data. The full Poisson/FF4 kernels and their derivatives are smooth on separated compact sets. Small fixed-support C6 coefficient perturbations have uniform H4 collar bounds and Lipschitz H4 differences; the scalar conormal pullback is |DΨ^-T nu| times the reference normal derivative. No genericity or uniqueness conclusion is imported.
- **edce6d1507222d53 part1 and the optical identity in part2, proof§2:** for the same original plane and material-outward normal, any smooth outgoing w on a complete own exterior satisfies integral g conjugate(q)=F_w(d)-2i gamma integral F_w conjugate(F_E), with gamma=k/(16pi²). The optical law is Im F_E(d)=gamma||F_E||2². The full skew Green coefficient is 2i gamma; no wall or angular mode is removed.
- **affc6ad13adab66d, statement and proof §§1–9:** the precise shifted finite quadrature, passive linked load, full three-column Gram and fixed feedback give R_src=s²L+O_Yplus(s³) at tau=0. After freezing a finite route/strength/real-symmetric-target box, uniform fixed-design C0 positive-h transfer and actual spatial conormal-chart transfer hold on the same six-root branch, with the exact complete error functions in §3. The full inverse is finite and may grow like t_h^-2. Its finite-endpoint distance d_n>0 is only an initial reserve here.
- **be009316fe50f7a8, statement and proof§1:** the actual torus field has a positive complete analytic inward collar; the housing C_delta and source use that continuation only on its paid collar. Its full finite channel construction is the named historical interface consumed by affc/ac6. Its old complex-collar observation norm is not identified with X. Its same-body chart theorem is not used to replace affc's actual exposed charts.
- **3079f11ab880c409, proof§§1–2:** an H^-1/2 density on a separated interior surface produces the complete incoming H1 source solution with zero entire inner trace and jump -density. The real transpose is the physical-area Green pairing. Its weaker trace closure theorem is not invoked as a strong-X theorem.
- **91c17995419db195 (N37), statement and proof§§8–9:** on any fixed legal actual body with a transverse actual q zero and fixed nonzero q annuli, each fixed real smooth physically mean-zero r has separate positive-sequence U_D responses ±(i/4)E_D(r/conjugate q), with its full real compensator and stated costs. This is used only to identify the effective slot and its limitation, not to assert a useful physical amplitude. The linear theorem below can equivalently take the displayed effective map as its definition.

The proof of a29 §§4–8, read in full, is the template reconstructed in §§6–10 below. Its literal old-state theorem and old constants are not imported onto this state.

Let A=(50/k,52/k) and A+=(46/k,54/k) denote the corresponding spherical annuli. X=H²(A;C)⊕H²(S²;C), Y+=H²(A+;C)⊕H²(S²;C), with exactly ac6's Cartesian multiindex norms, covariant sphere norms, physical area and full FF4. For each field observed in Y+, restriction to X has norm at most one. The FF4 projection to L²(S²) also has norm at most one. These are the only norm inclusions used. There is no map X→Y+ claimed here.

## 1. Complete macro exterior estimates and physical mass

Fix the ac6 macroscopic choices (B0,f,delta,L,eta,outer chart) once, before n,h. Put Σ0=∂B0 and Ω0=B_(45/k)\closure(B0). Let V0weak={u∈H¹(Ω0):u|Σ0=0}; this notation is distinct from the response V0. The chart Ψ_b=I+H_b is precisely ac6(S7), with χ=1 near the entire wall, support inside radius41/k, and ||DH_b||∞<1/4. Define

F_b=DΨ_b, j_b=det F_b, M_b=j_b F_b^-1 F_b^-T,
a_b=|F_b^-T nu0|, J_b=j_b a_b.

The complete form, extended also to H¹(Ω0)×V0weak, is

𝓐_b(u,v)=∫Ω0(M_b∇u·∇conjugate(v)-k² j_b u conjugate(v))-〈Λ45 Tr u,Tr v〉.

Λ45 includes every degree l≥0 multiplier k(h_l^(1))'(45)/h_l^(1)(45). Its imaginary part is 1/(k(45/k)²|h_l^(1)(45)|²)>0. No interior nonresonance is assumed. The fixed original-plane load is ℓ_p(v)=〈∂r p-Λ45 p,Tr v〉. Write A_b:V0weak→V0weak* for the form restriction and u_b=A_b^-1ℓ_p=U_Bb∘Ψ_b.

Use the small preliminary ac6 neighborhood to fix K_B=2||A_0^-1||, c_A with ||A_b-A_c||<=c_A||b-c||C1, and C_L with
|| (L_b-L_c)u ||H2(W2)<=C_L||b-c||C6||u||H4(W2), L_b=div(M_b∇)+k²j_b.
Here W1⊂W2⊂W3 are fixed complete fluid-side collars, with positive separation, as in ac6§5.4. Let C4 bound the local Dirichlet H4 estimates at all required collar pairs, including the larger homogeneous estimate; enlarge it finitely if needed. Then, with P=||ℓ_p||V0weak*,

U4=C4 K_B P,
D4=C4(C_L U4+K_B² c_A P)

are valid bounds ||u_b||H4(W2)<=U4 and ||u_b-u_0||H4(W1)<=D4||b||C6. Indeed the weak inverse identity gives the H1 difference K_B²c_A P||b||C1, and the exact difference equation has forcing -(L_b-L_0)u_0. These are full weak inverse plus strong collar estimates, not conormal convergence inferred from H1 alone.

On 0<=u<=rB/(4F6+), b=uf, F6+=max(1,||f||C6), choose the following forward geometric bounds from the fixed matrix/atlas derivatives:

a_+=sup||a_b||∞, L_a with ||a_b-1||∞<=L_a||b||C6,
J_+=sup||J_b||∞, L_J with ||J_b-1||∞<=L_J||b||C6,
M_a=sup|| multiplication by a_b ||H1/2(Σ0)→H1/2(Σ0).

They are finite from the explicit determinant/inverse formulas, ||F_b^-1||<=4/3 and the fixed C6 extension bounds. Equivalently the suprema are over this specified compact one-parameter interval; no infinite-dimensional bounded set is declared compact. Let T2 and Thalf be the fixed normal trace bounds H4(W1)→L2(Σ0) and H4(W1)→H1/2(Σ0). Increasing U4 to cover W1 if necessary, define

Q2=a_+ T2 U4, Qhalf=M_a Thalf U4,
Dq=a_+ T2 D4+L_a T2 U4.

The exact identities, including orientation and actual physical area, are

nu_b∘Ψ_b=F_b^-T nu0/a_b,
q_b∘Ψ_b=a_b∂nu0 u_b,
dS_b∘Ψ_b=J_b dS0.

Thus ||q_b∘Ψ_b||2<=Q2, ||q_b∘Ψ_b||H1/2<=Qhalf, and ||q_b∘Ψ_b-q0||2<=Dq||b||C6. The nonzero q0 follows either from ac6§1 or directly: zero complete Cauchy data would imply U_B0=0 by zero extension and connected-fluid continuation, contradicting the unit plane at infinity. Hence m0=||q0||2²>0.

For the ACTUAL mass,

m(B_b)=∫Σ0 |q_b∘Ψ_b|²J_b dS0,
|m(B_b)-m0|<=C_m||b||C6,
C_m=J_+(Q2+sqrt(m0))Dq+L_J m0.

This follows by adding/subtracting |q0|²J_b and Cauchy–Schwarz; it includes both scalar conormal variation and physical area variation. Set

r_opt=min{rB/4,m0/[2 max(1,C_m)]}>0.

Then m(B_b)>=m0/2 on the specified subinterval 0<=u<=r_opt/F6+.

## 2. An actual macro-only W bound and response bound

Choose a fixed bounded right inverse ℒ:H1/2(Σ0)→H1(Ω0) of the inner trace, supported in the fixed wall collar and zero near S45. A finite flattened half-space trace lift, patched and multiplied by a collar cutoff, supplies such an ℒ; its norm C_lift is fixed. Let C_Aext uniformly bound the displayed complete form as H1(Ω0)→V0weak*, obtained by the coefficient L∞ bounds and the full Λ45 trace bound. Let C_obs be the norm of full sphere45 outgoing extension to Y+ composed with the fixed H1 sphere trace. This map is defined on H1 traces, not just zero-inner-trace functions. Its finiteness follows from the separated Green kernels on A+ (distance≥1/k), and all FF4 angular derivatives through two, paired with H±1/2 sphere data.

For physical datum i q_b, its reference scalar trace is g_b=i(q_b∘Ψ_b). The exact pulled outgoing solution is

w_b=ℒg_b-A_b^-1[𝓐_b(ℒg_b,·)].

It has trace g_b, homogeneous equation, and full outgoing sphere condition. Complete uniqueness identifies it with E_Bb^+(iq_b)∘Ψ_b. Therefore

||Obs E_Bb^+(iq_b)||Y+<=C_obs(1+K_B C_Aext) C_lift Qhalf.

Fix C_W=max{1,C_obs(1+K_B C_Aext)C_lift Qhalf}. No inner operator enters this number. The physical trace is not a density; if the Poisson integral is used instead, it reads ∫Σ0 P_Bb,Ψ_b(y)(x) iq_b(Ψ_b(y)) J_b(y)dS0.

For the transported real profile f_b(Ψ_b y)=f(y)nu0·nu_b(Ψ_b y), ac6's shape identity is DF(b)[f]=-V_b, V_b=Obs E_Bb^+(q_b f_b). Outside the support of Ψ_b, the material and Eulerian derivatives coincide. The inverse derivative u'_b=-A_b^-1 A'_b[f]u_b consequently gives the macro bound

C_V^+=max{1,C_obs K_B² c_A1 ||f||C1 P},
||V_b||Y+<=C_V^+.

Here c_A1 is ac6's explicit form derivative bound. This also respects (q_b f_b)∘Ψ_b=f∂nu0u_b, since F_b nu0=nu0 and a_b(nu0·nu_b)=1. Keep ac6's v_-=v0/2, v_+=2v0, M,Lresp,rB,e_* unchanged. C_m,C_W,C_V^+,m0,r_opt depend only on the already fixed macro objects and precede n,h.

## 3. One finite n, then one positive h, then the actual first output

Define

E_opt=min{r_opt v0/(2t0F6+),m0/(1024 gamma C_W)}>0.

Choose once a finite even n≥max(8,N_affc) satisfying **all** ac6§8.1 source predicates and

s=2pi/n<=1,
max(1,C_R)s<=ell eta/32,
max(1,C_R)s<=ell/64,
s²ell<=e_*/8,
(1+eta/16)s²ell<=E_opt.

The first four are original; the last is the only new n restriction. Every right side is fixed positive, and the source predicates hold eventually for even n by the exact affc theorem. Hence their intersection contains all sufficiently large even integers. Fix the first admissible even n after the finite macro choices. This is a finite existential selector, not a numerical certificate or an evaluation of n for a supplied numerical k.

At this n use exactly the shifted n×n quadrature, total real row perturbation <=s^8, nonzero once-fixed horizontal feedback, all three columns and all positive strength/balancing conditions. Freeze its routes, endpoints, all source rows, strength box K_beta, real-symmetric box K_A, complete Gram g_K>0, source-zero margins and d_n>0. Detailed predicates are in PARAMETER_WINDOW.md. The leading source remains

L=Obs[D_delta c0+r_delta E_Cdelta g_delta], c0=(1,i,0)^T,
D_delta=J_delta(theta_*+pi)P_Cdelta,y_delta f_delta(theta_*+pi,pi)^T,
r_delta={-Im(c0* b(D_delta))-2k Re〈F_delta^0 c0,D_delta^infinity c0〉}/(k||F_delta^0c0||²).

Here f_delta=(Re g_delta,Im g_delta,cos phi), b(H)=4pi H^infinity(-d), infinity means ordinary far field, and J_delta is the physical torus density. The passive term is retained even though it vanished in an earlier odd pairing.

At fixed finite design let t_h=h³ exp(-mu_ch/h). Keep the literal radii ell_p h(1+h beta_p), physical radii divided by k, rounding h²/100, and the original six-control map. The same branch solves Re Z_h=t_h² A, |u_h|<=C_A h³. It retains

Z_h=Re Z_h-ikG_h, G_h=F_h*F_h, b_h=4pi F_h(-d),
Z_h alpha_h=b_h, U_D=w_h^phys alpha_h+v_h^phys.

In the fixed box define

Delta_b=sup||t_h^-1 b_h-b_load||, Delta_G=sup||t_h^-2G_h-G||,
e_c=2(Delta_b+k Delta_G C_c)/(k g_K),
e_H^+=sqrt(3)(K0^+ e_mass+K1^+ d_ap M_TV),
Eplus=C_bg K0^+ h³+e_H^+ C_c+(H_K+e_H^+)e_c.

Every quantity is the complete one from affc/ac6. Eplus(h)→0 for this fixed n; there is no n-uniform claim. Choose once the first sufficiently small positive dyadic h satisfying ALL original ac6(8.5) inequalities and the original complement/root/geometric thresholds, including

Eplus<=min{s²ell eta/32,s²ell/64,d_n/4},
C_Psi E_q,1<=lambda_min r_s/64, E_q,2<=1,
C_X E_q,1/[min_tau|B_tau|min(1,s³/k)]<min(j_*r0/32,j_*/32).

The radii positivity, full Gram threshold Delta_G<=g_K/2, mouths/caps and same-root conditions are also imposed. These are finitely many eventual conditions with positive right sides at this fixed design. Thus some positive interval, and hence some positive dyadic, meets them. No h=0 object is used. Define D*=D_(h,tau=0), its actual six roots and complete field once, and freeze them. Its actual chart constants and complete K_D*,45 are now fixed before the outer update.

The combined source errors give

R0=s²L+epsilon0, ||epsilon0||Y+<=s²ell eta/16,
(1-eta/16)s²ell<=e0<= (1+eta/16)s²ell<=E_opt.

Apply exactly ac6's first rule a=t0(R0,V0)_R/v0². The initial pairing is positive, and 0<a<=t0 e0/v0. Put B=B_af, D=D*. The whole physical path is B_uf, 0<=u<=a, with D unchanged. Then aF6+<=r_opt/2. All ac6 tests survive, as can also be checked in §4. Its exact residual identity and lower bound are

R=R0-∫_0^a V_u du,
e=||R||X>=kappa e0>0, kappa=47/64,
e<=e0.

On this actual first output m_B>=m0/2 and ||W||Y+<=C_W, W=Obs E_B^+(iq_B). In particular

e C_W/m_B<=1/(512 gamma),
256 gamma e||W||X/m_B<=1/2.                         (A)

W is nonzero by §5. The occupancy is therefore an actual positive-scale existence conclusion, not a conditional small-residual projection. This paragraph is the sole freeze of AC6_NEW_JOINT_W1_FIRST_OUTPUT; no subsequent step changes n,h,D,B or their sources.

## 4. The same five ac6 predicates and Y+ normalization

The initial e0<=17e_*/128<e_*/4. The initial angle is at least 15eta/17. On the executed path ac6's complete inverse and exact shape derivative give R_u=R0-u V0+N_u, ||N_u||Y+<=M u², and ||V_u-V0||Y+<=Lresp u. The exact damped norm calculation gives maximum path residual e0 and endpoint decrease factor sqrt(1-t0 mu²)<1. Also e>=e0-av0-Ma²>=47e0/64.

For clarity each same-class test is retained:

1. ||af||C6<rB/256<rB/4. The complete outer inverse <=K_B and the original H4/scalar-C1 collar bounds are those of §1; all higher fixed derivatives are finite by ac6's coefficient/elliptic recursion.
2. D is literally D*: its full inverse, all hidden fluid, channel radii, reach and actual marked q charts are unchanged. Its pulled q differs from the reference by zero; the <=2K_D* and every fixed stability threshold hold.
3. Initial gap>=delta and path displacement <=aF0<delta/256 give gap>15delta/16>3delta/4. Ambient support is inside44/k. Both complete exteriors and materials retain connectedness and strict nesting. The shell is also connected: extend the small outer boundary displacement in a collar of thickness below the initial delta gap, identity near D, to get a shell homeomorphism. This auxiliary topological map does not replace the actual paid outer chart or its inverse.
4. 0<e<=e0<e_*, v_-<||V_a||X<v_+. Writing A0=(R0,V0)_R, DeltaV=V_a-V0 gives (R,V_a)_R=(1-t0)A0+(R0-aV0,DeltaV)_R+(N_a,V_a)_R. The two errors are <A0/16 each by the original response reserves, whence (R,V_a)_R>=5A0/8 and the output angle >=(10/17)(15eta/17)>eta/2>mu.
5. ||af||C6+2eF6+/v_-<rB/2 and gap-2eF0+/v_->delta/2 follow from (t0+2)e0Fj+/v_- and ac6(S10). The two response reserves M t0 e/v_-² and Lresp t0 e/v_-² are <1/16, since e<=e0<e_*. The same constants were used at input and output.

The pair inverse is A_D*⊕A_b, with perturbation 0⊕(A_b-A_0); its bound is max(K_D*,K_B), not K_B alone. The zero inner perturbation, rather than a bound uniform in h, is why K_D* does not enter the macro optical constants. ac6§5.4 pays ambient/inverse/normal/area/regraph and pulled field/conormal costs C_j a,C'_j a for every fixed j using the same profile; no infinitely many extra restrictions on n are required.

Taking the path identity in Y+ and dividing by the positive lower bound yields

||R||Y+/e<=Lbar_R,
Lbar_R=[||L||Y+/ell+eta/16+t0(1+eta/16)C_V^+/v0]/[kappa(1-eta/16)].      (B1)

This number is fixed before n,h. The actual ratio can depend on n,h.

## 5. Exact optical signs, actual projection and complete Y+ bound

For any E define ell_E(w)=Im F_w(d)-2gamma Re∫S² F_w conjugate(F_E). By the complete one-body Green identity in §0,

ell_E(E_E^+g)=Im∫∂E g conjugate(q_E)dS.

The sign can be checked directly: the fluid normal on the inner boundary is -nu_E; the original-plane term is F_w(d), while the outgoing/incoming scattered cross term is -2i gamma∫F_w conjugate(F_E). On any enclosing fluid sphere ell_E is the imaginary part of ∫(w∂n conjugate(U_E)-conjugate(U_E)∂n w). Taking g=iq_B and g=q_B f_B, with actual real transported f_B, gives

ell_B(W)=m_B>0, ell_B(V)=0.

The two optical laws for U_B,U_D and F_R=F_B-F_D give

ell_D(R)=gamma||F_R||2²,
(ell_D-ell_B)(w)=2gamma Re∫F_w conjugate(F_R).

Set v=||V||X>v_-, T=eV/(2v), Z=R-T. Then ||T||X=e/2 and

|ell_D(Z)|<=gamma e²+2gamma||F_T||2||F_R||2<=2gamma e².

Using (A) in its stronger C_W form,

|ell_D(W)-m_B|<=2gamma e||W||X<=m_B/256,
ell_D(W)>=255m_B/256>m_B/2.

Define the real scalar lambda=ell_D(Z)/ell_D(W) and the actual outgoing field combination Zc=Z-lambda W. It has ell_D(Zc)=0. Crucially, its correction is bounded directly in Y+:

||Z-Zc||Y+=|lambda| ||W||Y+<=4gamma e² C_W/m_B<=e/128.       (B2)

Restriction gives the requested X error <=e/128; the converse inclusion is not used. Therefore

||Zc||Y+/e<=Lbar_Z:=Lbar_R+C_V^+/(2v_-)+1/128.             (B3)

Lbar_Z precedes n,h. Further ||Zc||X>=||R||X-||T||X-e/128=63e/128>0. All fields are homogeneous outgoing for |x|>44/k, hence throughout |x|>46/k, with precisely their own FF4. No inward continuation of U_B through B is required. W is an analytical auxiliary field, not an extra illumination or physical complex displacement.

## 6. New actual q atlas and new complete forward prices

Only the frozen state of §3 is used from now on. On D=D*, take the positive-index actual exposed zero supplied by affc§7/ac6§6, not a zero of q_src. Let z be its real source coordinates centered at the actual zero, A=D_z q(0), lambda_q=sigma_min(A)>0. Choose r_q>0 such that the closed disk |z|<=2r_q lies inside the protected actual patch and ||Dq(z)-A||<=lambda_q/4. The fixed chart's C2 bound and the positive distance to its edge permit this choice. The contraction z↦A^-1 w-[A^-1q(z)-z] shows that |w|<R_*:=lambda_q r_q/4 has a unique preimage in |z|<r_q. Thus x(w)=the actual physical wall point at q=w is a smooth inverse chart. Its derivative and all higher derivatives are obtained by differentiating q∘x=w; they are finite, depend on this n,h and are fixed now.

In this chart set (a_q,a0,a1,b1,b0,b_q)=(1,2,3,4,5,6)R_*/8. Define A,A0,A1 by these radii exactly as N37/a29. Choose w_c=(7R_*/16,0) and squares Q_i=w_c+(-d_i,d_i)^2 with d0=R_*/128, d1=R_*/96, d2=R_*/64. Their closed Q2 lies in 3R_*/8<|w|<R_*/2: its radial variation is at most sqrt(2)R_*/64<R_*/16. Thus Q0⊂⊂Q1⊂⊂Q2⊂⊂interior(A1), |q|>=3R_*/8 there, and physical support is truly x(Q2). Choose a fixed smooth real 0<=chi<=1, equal to one on Q0, supported in Q1. Put μ_area(w)=|∂1x×∂2x|>0 and dS=μ_area dw. All coordinate/physical Sobolev comparisons, μ_area, its reciprocal and every derivative required below are fixed actual-chart numbers.

Let 𝓥 be the real Hilbert space H4_0(x(Q1))², interpreted as closure of compactly supported smooth functions under zero extension in the physical H4 norm, with second component mean zero. Its norm is the square-sum of the two physical H4 norms (all covariant derivatives through four). Define

K(phi,r)=Obs[E_D^+(q phi)+(i/4)E_D^+(r/conjugate(q))].

The quotient is formed only on the support and extended by zero. K extends boundedly on 𝓥. No global reciprocal of q is taken. Fix these data before selecting any approximating profiles or tolerance.

Put S1=S_(48/k), S0=S_(47/k), Ω56=B_(56/k)\closure(D). Define K_D,56 to be the norm of the complete weak incoming inverse on {v∈H1(Ω56):v|∂D=0}, with all conjugated outgoing Hankel multipliers at radius56/k. It is finite by the same complete Fredholm construction: replace the sphere multiplier by -(l+1)/R and omit negative mass for a coercive form; the volume mass and O((l+1)^-1) multiplier difference are compact perturbations. The imaginary energy and strict positivity of every outgoing multiplier kill the kernel; outgoing extension and connected-fluid continuation finish uniqueness. Conjugation gives the incoming inverse. The truncated exterior is connected because paths to infinity can be stopped in the free annulus outside44/k and joined there. All hidden fluid and resonances belong to this one operator. K_D,56 is not K_D,45 and has no asserted h-uniform bound.

Let O1:H1/2(S1)→X be full outgoing sphere48 extension. Its norm C_obs,48 is finite by separated kernels (distance from A≥2/k). Let C_tr,1 be the trace H1(Ω56)→H1/2(S1) norm. For any real ξ∈X*, Λ=||ξ||, pull ξ back by O1, obtaining ψ∈H^-1/2(S1) with ||ψ||<=C_obs,48Λ under the real area pairing. Solve

(Δ+k²)v_ξ=-ψδ_S1, v_ξ|∂D=0, v_ξ incoming.

Then ||v_ξ||H1(Ω56)<=C_v Λ, C_v=K_D,56 C_tr,1 C_obs,48. Same-normal jumps are [v]=0,[∂r v]=-ψ. A complete source-free boundary collar H6 estimate and normal trace give ||a_ξ||H4(∂D)<=C_a C_v Λ, a_ξ=∂nu v_ξ. C_a is the product of the actual collar elliptic/trace constants; the forcing vanishes near the entire wall. This is a forward estimate, not a control inverse price.

## 7. Physical-area tests and a quantitative local Cauchy defect

The outgoing bilinear Green identity, using that conjugate(v_ξ) is outgoing, gives

ξ(K(phi,r))=∫ phi A_ξ dS+(1/4)∫r B_ξ dS,
A_ξ=Re(q conjugate(a_ξ)), B_ξ=Im(a_ξ/q) on x(Q2).

The sign of the second term follows from Re(i conjugate(z))=Im z. This identity includes the arbitrary real full-X dual through O1*; no inward trace recovery from X has been assumed.

Let I_chi=∫chi dS>0, c_ξ=I_chi^-1∫chi B_ξ dS. It is real. Fix C_c so |c_ξ|<=C_cΛ using C_a C_v, local q^-1 and physical area. The two separate tests phi=chi A_ξ, r=chi(B_ξ-c_ξ) lie in 𝓥 and the second has EXACT physical mean zero. Define C_test to bound the sum of their H4 norms by C_testΛ, by the finite Leibniz sums through four using chi,q,q^-1,μ_area and the physical chart-comparison constants. These numbers are independent of ξ and of the target; none is defined by a successful control.

With t=||K*ξ||𝓥*, the two tests give

∫chi A_ξ²<=C_testΛt,
∫chi(B_ξ-c_ξ)²<=4C_testΛt.

On Q0, use the exact identity a_ξ/q=A_ξ/|q|²+iB_ξ. Let q_min=min_x(Q0)|q|, q_max=max_x(Q0)|q|. A valid choice is

C0=sqrt(C_test)(q_min^-1+2q_max),
d_ξ:=||a_ξ-ic_ξ q||L2(x(Q0))<=C0Λ^(1/2)t^(1/2).

An independent a priori bound is d_ξ<=D0Λ with D0=C_a C_v+C_c||q||L2(x(Q0)), enlarged only for the restriction norm. Thus the local defect is controlled by independently specified H4 tests.

## 8. New-state propagation paths and a forward-defined C_Q

In G_D∩B48 put y=v_ξ-ic_ξ U_D. It is homogeneous, has zero whole-wall trace, and
||y||H1<=A0Λ, A0=C_v+C_c||U_D||H1(G_D∩B48).
The latter field norm is paid by this D's complete outgoing radius56 inverse and the fixed original load, plus restriction.

Choose a Euclidean ball Q_b centered on x(Q0), with wall intersection compactly inside that patch, missing other wall sheets and S1; require k radius(Q_b)<1/4. Smooth one-sided embedding provides material and fluid subballs with positive radii and clearances. Zero-extend y into the material portion. The extension is H1 and

(Δ+k²)ỹ=(a_ξ-ic_ξ q)δ_∂D in Q_b.

This sign follows from the fluid normal -nu and the vanishing value trace. The source H^-1 norm is <=C_cap d_ξ by the actual cap trace. The auxiliary ball Dirichlet problem is coercive: the containing cube's Poincare constant and k radius<1/4 make the mass term less than half the gradient energy. Solve for z∈H1_0(Q_b) with the same source; ||z||H1<=C_z d_ξ, C_z=C_sol C_cap. Then h=ỹ-z is homogeneous throughout Q_b. It is small on the material subball (h=-z) and has whole-ball bound <=(A0+C_zD0)Λ. This is an auxiliary mathematical Cauchy argument, not a physical extension of U_B.

Here is a finite construction and price for propagation. For any homogeneous Helmholtz u, H(x,t)=e^(kt)u(x) is harmonic in four real variables. Expanding a smooth harmonic function in homogeneous harmonic polynomials gives ||H||L2(B_r^4)²=Σ_{l≥0}A_l r^(2l+4), A_l≥0 (sum the real and imaginary parts). Cauchy–Schwarz of this positive series yields

||H||L2(B_2r^4)<=||H||L2(B_r^4)^(1/2)||H||L2(B_4r^4)^(1/2).       (P)

The same inequality follows by a limit from compact subballs if necessary. A chain with center steps <=r therefore propagates a radius-r bound by square roots. Norm comparisons are paid explicitly: on a 4-ball projected inside B_r^3, the upper bound is sqrt(2r)e^(kr)||u||L2(B_r^3); the cylinder B_(r/2)^3×(-r/2,r/2) inside B_r^4 gives ||u||L2(B_(r/2)^3)<=e^(kr/2)r^-1/2||H||L2(B_r^4). Fixed enlargements/shrinks are included in the chosen balls, not in a claimed free exponent.

First choose a finite chain in Q_b for h from a material subball to a fluid subball, with all radius4r projections contained in Q_b. Shrink radii first so the compared balls/cylinders have positive margins. Convert at the fluid endpoint to a smaller three-ball and add z. Thereafter choose finitely many actual-fluid paths from this ball to a finite cover of V'={46.8/k<|x|<47.2/k}. Such paths exist in G_D∩B48: every point has a path to infinity in the connected own exterior; stop it at its first hit of a sphere between44/k and48/k and join in the obstacle-free annulus. Compactness of each chosen path and of closure(V') yields a finite cover and positive minimum clearance. Choose a common radius smaller than one sixteenth of all margins (including distance to S1 and wall) and subdivide each path into finitely many steps. Further dyadic radius reductions may be used at transitions; record their norm-comparison factors. All these paths and radii depend only on the frozen D and chosen patch. They can be specified by choosing the first finite rational polygon/ball cover that lies inside these open sets; no dual or target is involved.

For an explicit forward constant recipe, let a propagated bound be D_j Λ^(1-alpha_j)d_ξ^alpha_j, starting with alpha_0=1 and D_0local=C_z times the initial lift comparison. At a square-root step with known large-ball bound A_jΛ, set alpha_(j+1)=alpha_j/2 and D_(j+1)=C_j sqrt(A_jD_j). C_j is the recorded comparison factor; A_j is bounded from A0+C_zD0 for the local h stage, or A0 for the fluid y stage, with the lift factors. At addition of z use D_j←D_j+C_z C_j' D0^(1-alpha_j). For a path with fewer steps, weaken its exponent to alpha=2^-J using d_ξ<=D0Λ and multiply by D0 to the corresponding nonnegative power. Choose J≥1 after all paths and local crossing steps have been fixed, at least their maximum number of square-root steps. Sum the finitely many endpoint square bounds and apply the fixed cutoff energy estimate from V' to V={46.9/k<|x|<47.1/k}. The latter follows by testing Helmholtz with a cutoff squared times conjugate(y); its constant depends only on k and the collar separation.

This finite recursion defines C_prop with

||y||H1(V)<=C_prop Λ^(1-alpha)d_ξ^alpha,
alpha=2^-J, beta=alpha/2=2^(-J-1),
||y||H1(V)<=C_prop C0^alpha Λ^(1-beta)t^beta.             (C1)

The construction charges thin-channel clearances and every radius/exponential comparison. It asserts no uniform J across n,h and invokes no unexamined analytic-boundary continuation.

For an arbitrary outgoing field Y homogeneous for |x|>46/k, its observation satisfies Obs Y=O1(Y|S1). Split the bilinear Green formula at S1 between S0 and infinity. The jump of conjugate(v_ξ) is -conjugate(ψ), and the outgoing/outgoing Wronskian at infinity vanishes. Hence

ξ(Obs Y)=Re∫S0[Y∂n conjugate(v_ξ)-∂nY conjugate(v_ξ)]
=Re∫S0[Y∂n conjugate(y)-∂nY conjugate(y)]+c_ξ ell_D(Y).

The plus sign uses conjugate(v_ξ)=conjugate(y)-ic_ξ conjugate(U_D) and Re(-iz)=Im z. The target trace is bounded by C_Z||Y||Y+ (sphere47 lies strictly inside A+); the adjoint value and weak normal traces are bounded by C_y||y||H1(V). The normal trace estimate uses a fixed collar lift and the homogeneous weak equation. For ell_D(Y)=0, define

C_Q=max{1,C_Z C_y C_prop C0^alpha}.

Then, for every real ξ∈X*,

|ξ(Obs Y)|<=C_Q||Y||Y+||ξ||^(1-beta)||K*ξ||^beta.        (C2)

If Λ=0 this is trivial; if t=0 the local tests force zero Cauchy defect, zero extension and actual-fluid continuation give y=0 near S0, proving the same conclusion without division. All new prices have now been defined before profile selection.

## 9. One smooth real balanced pair, with all fixed-order prices

Fix such a compatible Y, M=||Y||Y+>0 and d0>0. Write nu_price=1/beta-1 and

B_price=(C_Q M)^(1/beta)(d0/2)^(-nu_price).

For x>=0, C_Q M x^beta<=d0/2+B_price x: below x0=((d0/2)/(C_Q M))^(1/beta) use the constant term, above it use beta-1<0. Applying this to x=t/Λ and (C2) gives

|ξ(Y)|<= (d0/2)||ξ||+B_price||K*ξ||.

The closed radius-B_price ball in 𝓥 is weakly compact; K is compact into X because separated full kernels bound one extra volume and angular derivative, followed by compact Sobolev embedding on the fixed observation sets. Its image is thus compact and convex, and its sum with the closed radius-d0/2 ball in X is closed and convex. The displayed support inequality and real Hilbert separation imply an H4 pair (phi,r) in that ball with ||K(phi,r)-Y||X<=d0/2. The support and exact physical mean constraints are closed under this limit. This is not a control inverse defined by success.

Fix a nonnegative real smooth unit-mass kernel ρ supported in the unit disk and choose sigma0<=min(1,dist(closure Q1,complement Q2)/2). In q coordinates, zero-extend the pair and set

phi_sigma=ρ_sigma*phi,
r_sigma=μ_area^-1[ρ_sigma*(μ_area r)].

For sigma<=sigma0 both are real smooth and compactly supported in Q2, and ∫r_sigma dS=∫μ_area r dw=0 exactly. All fixed-order costs concern this SAME pair. Physical/coordinate H4 equivalence and product rules give

||(phi_sigma,r_sigma)||H4<=C_mol,4 B_price,
||phi_sigma||C2+||r_sigma||C2<=C_emb C_mol,4 B_price,
||phi_sigma||Cj+||r_sigma||Cj<=C_mol,j B_price sigma^(-j-1), j>=0.

C_mol,4 is the finite product sum of chart equivalences and μ_area±1 derivatives through four; commuting weak derivatives through convolution has L1 kernel norm one. The Cj constant is obtained from ||∂^aρ_sigma||2=sigma^(-|a|-1)||∂^aρ||2 in two dimensions, product derivatives of μ_area^-1 and chart conversion through j, enlarged to cover both components. C_emb is the physical two-dimensional H4→C2 embedding constant including the two-component norm comparison. C_mol,4 and C_mol,j refer respectively to H4 and Cj bounds, not an assertion that their j=4 values coincide.

For an explicit smoothing error constant define the X-valued coordinate kernels

K1(w)=μ_area(w)q(x(w))Obs P_D,x(w),
K2(w)=(i/4)Obs P_D,x(w)/conjugate(q(x(w))).

They have bounded first source derivatives on Q2 by the complete forward kernel. If C_L1 bounds ||phi||L1(dw)+||μ_area r||L1(dw) by the physical pair H4 norm (use Cauchy–Schwarz, finite area and density bounds), one may take

C_sm=max{1,C_L1 (||DK1||∞+||DK2||∞)∫|z|ρ(z)dz}.

Interchanging convolution and the physical source integral and using the mean-value bound proves ||K(phi_sigma,r_sigma)-K(phi,r)||X<=C_sm sigma B_price. Choose sigma=min(sigma0,d0/(2C_sm B_price)). This pays the other half of the error. If M=0 use zero profiles. These constructions and constants reproduce a29's quantitative argument at this new state, with actual area and real controls throughout.

## 10. Consume the target on this same frozen state

Set Y=-Zc and d0=e/64. By §5 it is a nonzero homogeneous outgoing target on the required exterior and ell_D(Y)=0, with M<=e Lbar_Z. The constants of §§6–9 are fixed for this D; their definitions do not change with the target's size. One may enlarge B_price to

e Bhat, Bhat=(C_Q Lbar_Z)^(1/beta)128^(1/beta-1),
sigma=min{sigma0,1/(128 C_sm Bhat)}.

The factor e is exact because 1/beta-(1/beta-1)=1. Applying the separation and smoothing construction with this larger ball gives one real smooth pair supported in x(Q2), physically balanced r, such that

||K(phi,r)+Zc||X<=e/64,
||(phi,r)||H4/e<=C_mol,4 Bhat,
(||phi||C2+||r||C2)/e<=C_emb C_mol,4 Bhat,
(||phi||Cj+||r||Cj)/e<=C_mol,j Bhat sigma^(-j-1) for every fixed j.

For R=U_B-U_D, an ordinary inner variation is +E_D(q phi); N37's negative U_D phase response supplies the effective +i/4 slot. Accordingly the target must be -Zc. The final signed calculation is

R+K(phi,r)-T=Z+K(phi,r)=(Z-Zc)+(K(phi,r)+Zc),
||R+K(phi,r)-T||X<=e/128+e/64=3e/128.                 (C3)

No further existential physical state is introduced. The profiles are mathematical effective controls on the already frozen D, not new roots or new physical bodies.

## 11. Local main theorem and boundaries

### statement

Relative to the exact historical interfaces in §0, for every preassigned k>0,d∈S² there is one new jointly selected finite even n and strictly positive h, with the full original source, same six roots, legal material D*, and ac6 first outer output B_af, for which all five original eligibility predicates and their finite actual costs hold, e>0, and (A), (B1)–(B3), and (C3) with the same-profile price bounds of §10 hold. The state is AC6_NEW_JOINT_W1_FIRST_OUTPUT. All macro optical/normalized-target constants are fixed before n,h. All consumer constants are rebuilt after this single selection on the same D and may depend on n,h. The full original input statement is preserved verbatim in STATEMENT.md under its final `## statement`; this local main theorem delimits the author's claimed finite resolution of its A/B/C program.

### proof

Sections1–5 establish actual positive-scale A/B; §§6–10 establish C on the identical state with new forward prices. The arithmetic check in validation checks exact rational constants only; it is not an independent proof verification.

### Scope limitations and first open arrow

No mathematical gap has been identified by the author within this local conditional theorem. Its independent native verification is NOT_RUN and the six separate historical acceptance bindings are PENDING_COORDINATOR_BINDING. Those are evidence/acceptance gates, not counterexamples to a mathematical step. The first open mathematical arrow beyond this local theorem is: the priced effective profiles on this fixed state imply a useful finite actual physical update satisfying the full nonlinear/mixed-response and remaining geometric budgets. That arrow is not proved, attempted as W2, or assumed. In particular no uniform bound for Bhat, no smallness of e Bhat against the new microscopic reserves, no old-state P inference, no invariant reuse, infinite iteration or general CB result is claimed.

### Reproduction

Use immutable source hashes and exact intervals in READ_SCOPE.md/DEPENDENCIES.json, follow PARAMETER_WINDOW.md in its stated order, and check the identities above in the original X/Y+ and physical area conventions. No numerical solve, hidden formal axiom or unaudited model result substitutes for these arguments. The coordinator alone may submit the frozen candidate for independent native verification and publication.

# Final target theorem: original complete input

## statement

# W1 候选主命题：新联合首输出的实际光学占据与线性消费者

STATUS = AUTHOR_PROPOSAL_NOT_NATIVE_VERIFIED

以下是本次根协调准备的具体证明路线，不是已通过原生审查的新定理。必须检查全部规范化、依赖及新状态量词。本轮应尝试 A/B/C；每个拟送审部分须提交其完整证明与实际依赖，A/B 可以独立接受。若 C 未闭合，标 OCCUPANCY_ACCEPTED_CONSUMER_OPEN，不称完整线性消费者完成。不能仅审第 6 节的代数，而遗漏实际参数存在性。

## 1. 目标与身份

固定原任意给定 k>0、d∈S²，唯一单位平面波 exp(ikd·x)。沿用 ac6 的完整 CB 几何、原始 X/Y+、完整 FF4、材料法向和物理面积。

两个身份分列：

- AC6_FROZEN_FIRST_OUTPUT：旧 n,h,δ,f、完整源、实际根和首步全部冻结。旧 P 既未证成立，也未证失败。
- AC6_NEW_JOINT_W1_FIRST_OUTPUT：本轮明确采用的一次新的联合初选。其新 n,h、完整源、根和首步必须共同选择，不能拼用 4137/R7/R39，也不能搬旧 a29 的价格常数。

原观察空间：
\[
X=H^2(\{50/k<|x|<52/k\})\oplus H^2(S^2),\quad
Y_+=H^2(\{46/k<|x|<54/k\})\oplus H^2(S^2).
\]
球面分量完整 FF4，范数和实内积沿用 ac6。所有材料保持在 |x|<44/k。

主交付分三项：
A. 一个完整实际新首输出占据 P，且留出两倍余量；
B. 同一实际目标的光学校正和前 n,h 固定的 Y+ 归一化上界；
C. 在新实例重建 a29 所需价格常数，给同一组全阶有限线性 profiles。

A/B/C 的接受范围分列。若 C 真有缺口，不得撤销已完成 A/B，也不能把旧价格偷接进 C。整体原题继续 CHECKPOINT。

## 2. ac6 中可以消费的已接受输入

完整阅读 ac6 statement 和 proof，特别是 §§5、7、8，并核对实际 native 20261023T091656Z_438f95713f5a：

1. 固定真实参考环面 B0，完整 q0=∂ν U_B0 非零。先于 n,h 选择一次有限实 Fourier 轮廓 f、宏观 δ、L、ell=||L||X、η>0、v0=||V0||X>0、t0=1/4、e_* 和完整外壁图册半径 rB。
2. 该外壁图册中的完整前向逆、实际 conormal 和真实面积因子，具有 n,h 前固定的控制；真实响应 V_b 在 Y+ 有统一界 C_V^+，在 X 下界 v_-=v0/2。
3. 原有限设计与正尺度传递给
\[
R_0=s^2L+\varepsilon,\quad
\|\varepsilon\|_{Y_+}\le s^2\ell\eta/16,\quad s=2\pi/n.
\]
4. 首步是真实外壁路径 B_u=B_{uf}、0≤u≤a，其中
\[
a=t_0(R_0,V_0)_{\mathbb R}/v_0^2,\qquad
0<a\le t_0 e_0/v_0.
\]
内 D* 完全不动，但其完整逆和所有原物理源保留。
5. 首输出仍满足同一五项资格，且
\[
(1-\eta/16)s^2\ell\le e_0\le(1+\eta/16)s^2\ell,\quad
\kappa e_0\le e_1\le e_0,\quad \kappa=47/64.
\]
6. ac6 §8 的宏观常数先定、再取充分大有限偶数 n、最后对该有限设计一次取严格正 h 的顺序，以及所有原 predicates，必须原样保留。

依赖不是“所有 h 都合格”。原 ac6 定理证明了每个符合其有限设计限制的 n，可以随后联合选定一个正 h；新增不等式必须在此顺序内消费。

## 3. 新的外壁光学常数，必须在 n,h 前固定

本节新增统一界默认沿原固定轮廓 b=uf 的小参数区间成立。

记
\[
m_0=\int_{\partial B_0}|q_0|^2\,dS>0,\qquad
\gamma=k/(16\pi^2).
\]

使用 ac6 §5.1 的真实面积拉回和 §5.4 的完整 conormal 变化，推导一个实际前向常数 C_m，使
\[
|m(B_b)-m_0|\le C_m\|b\|_{C^6}.
\]
其中
\[
m(B_b)=\int_{\partial B_0}
|q_b\circ\Psi_b|^2\,\det D\Psi_b\,|D\Psi_b^{-T}\nu_0|\,dS_0.
\]
不能省略面积或把模型 q 替代实际 q。

选固定正 r_opt≤rB/4，使 ||b||C6≤r_opt 时 m(B_b)≥m0/2。

再从同一完整外壁逆、固定 trace lift、实际 q_b 的 H^{1/2} 界和完整观察算子证明
\[
\|W_b\|_{Y_+}\le C_W<\infty,\qquad
W_b=\operatorname{Obs}E_{B_b}^+(i q_b). \tag{1}
\]
可采用完整弱算子/trace lift 的乘积常数表达式；每项定义、作用空间、统一范围及真实边界 pullback 必须给出。不能只写“连续所以有界”，也不能假设任意无限维有界图册自动紧致。

新增 C_m、C_W、C_V^+ 的统一估计只需在事先固定的一参数闭区间
\[
b=uf,\qquad 0\le u\le r_{\rm opt}/F_6^+
\]
上建立；下文新增统一估计只在此范围内消费。为先取得 C_m 再缩小 r_opt，可先在 0≤u≤rB/(4F6+) 的固定小区间取得界，再取子区间。无需使用无限维 C6 球的紧致性。完整外壁逆与强正则性保留 ac6 已接受的邻域估计。

r_opt、m0、C_W、C_V^+ 均只用已经固定的宏观外壁对象，在 n,h 之前确定。此步骤不得偷引新的内壁完整逆来获得“统一外壁常数”。

## 4. 增加明确限制，实际占据同一正参数窗口

令 F6+=max(1,||f||C6)，取
\[
E_{\rm opt}=
\min\left\{
\frac{r_{\rm opt}v_0}{2t_0F_6^+},
\frac{m_0}{1024\gamma C_W}
\right\}>0. \tag{2}
\]

在 ac6 §8.1 的全部原条件外增加
\[
(1+\eta/16)s^2\ell\le E_{\rm opt}. \tag{3}
\]

右侧已经固定且为正；证明与原源条件的交集仍包含充分大有限偶数 n。然后固定该 n 的有限源设计、三列、原负载、全 Gram、路线、源行、参数盒、几何余量和六根方程；按 ac6 §8.2 的全部原条件一次选取正 h，同时取得该 h 下同一分支的实际六根、完整物理场与补场。不得用 h=0、对固定 n 不成立的统一误差或未付的 C1 源传递。

完整实例产生后，
\[
e_0\le E_{\rm opt},\quad aF_6^+\le r_{\rm opt}/2,\quad
m_1\ge m_0/2,\quad \|W_1\|_{Y_+}\le C_W,\quad 0<e_1\le e_0.
\]
因此候选实占据结论为
\[
\boxed{\frac{256\gamma e_1\|W_1\|_X}{m_1}\le\frac12.} \tag{4}
\]

(4) 比旧 P=e≤m_B/(256γ||W_B||X) 多出两倍余量。完整首输出资格、全路径界和有限实际费用仍由同一新参数下的 ac6 证明给出，不是另一个被拼接的见证。

(4) 必须接受为实际新实例上的命题，而非“假设 e 足够小”的条件性代数。W1 的非零性由下节 ell_B(W1)=m1>0 给出，避免除零。

## 5. Y+ 归一化输入也要属于这个实例

令 C_V^+ 控制完整外壁邻域中 ||V_u||Y+。沿同一真实首步
\[
R_1=R_0-\int_0^a V_u\,du.
\]
结合原正下界 e1≥κe0，候选前 n,h 固定上界为
\[
\frac{\|R_1\|_{Y_+}}{e_1}\le\overline L_R
:=
\frac{\|L\|_{Y_+}/\ell+\eta/16+
t_0(1+\eta/16)C_V^+/v_0}
{\kappa(1-\eta/16)}. \tag{5}
\]

实际比值在新实例生成后确定；事先固定的是其上界 \(\overline L_R\)，不能说实际比值不依赖 n,h。原有限 h 完整源误差和原路径积分都保留。

## 6. 同一实际状态的光学投影

以下省略首输出下标。定义
\[
R=\operatorname{Obs}(U_B-U_D),\ e=\|R\|_X>0,\ 
V=\operatorname{Obs}E_B^+(q_B f_B),\ v=\|V\|_X>0,
\quad T=\frac e{2v}V,\quad Z=R-T.
\]
这里 f_B 专指 ac6 (S8) 对原固定 f 的真实输运：
\[
f_B(\Psi_{af}y)=f(y)\,\nu_0(y)\cdot\nu_B(\Psi_{af}y),
\]
不是重新选取的有利轮廓，也不是 a29 中另一个自由外壁控制槽。

定义完整 FF4 光学泛函
\[
\ell_E(w)=\operatorname{Im}F_w(d)
-2\gamma\operatorname{Re}\int_{S^2}F_w\overline{F_E}.
\]

在新实例上核对 a29 proof §2 的实际 Wronskian 与法向符号：
\[
\ell_B(W)=m_B,\quad \ell_B(V)=0,\quad
\ell_D(R)=\gamma\|F_R\|_2^2,\quad
(\ell_D-\ell_B)(w)=2\gamma\operatorname{Re}\int F_w\overline{F_R}.
\]
于是 |\ell_D(Z)|≤2γe²。用 (2)–(4) 证明
\[
\ell_D(W)\ge m_B/2,\qquad
\lambda=\frac{\ell_D(Z)}{\ell_D(W)},\quad Z_c=Z-\lambda W,
\]
\[
\ell_D(Z_c)=0,\qquad
\boxed{\|Z-Z_c\|_X\le e/128}, \tag{6}
\]
并且
\[
\boxed{
\frac{\|Z_c\|_{Y_+}}e\le
\overline L_Z:=\overline L_R+\frac{C_V^+}{2v_-}+\frac1{128}.
} \tag{7}
\]

\(\overline L_Z\) 也在 n,h 前固定。Z_c 是同一实际出射场的线性组合，在 |x|>46/k 齐次出射，具有 a29 所需 Y+ 输入。无须向物体内部免费延拓。

W 是分析辅助场，不是新物理入射、复形状位移或直接施加的 iq_B 边界执行器。新结论也不声称原 R 精确属于 b=0 时的控制闭包。

## 7. 在新实例重建 a29 价格：不能搬旧常数

a29 statement 字面固定旧 ac6 首输出。若要把 (7) 消费到 profile，就在新 D* 上完整重实例化其 proof §§4–8 和有关定义附录：

- 新实际 q 图册、非零环带和 Q0⊂⊂Q1⊂⊂Q2；
- 正确物理面积密度和真实支持；
- 新完整逆 K_D,56、q 及局部倒数界、传播路径与步数 J；
- 前向定义的 C_Q、C_sm、C_mol,j、β=2^(-J-1)、σ0。

这些常数允许依赖新 n,h，但须在目标逼近 profiles 之前固定，不能反过来定义成成功控制的价格。所有使用的前驱输入要匹配新实例。

令有效线性内壁映射
\[
\mathcal K_D(\varphi,r)
=\operatorname{Obs}\left[
E_D^+(q_D\varphi)+\frac i4E_D^+(r/\overline{q_D})
\right],
\]
其中 φ,r 是支撑在新实例实际 x(Q2)⊂⊂A1 内的实光滑函数，r 对真实物理面积严格零均值；只在这个非零 q_D 支撑上形成 r/overline(q_D)，再按零延拓理解边界数据。||(φ,r)||H4 使用 a29 的两分量平方和范数。

目标取 -Z_c，误差 d0=e/64。由 M=||Z_c||Y+≤e\overline L_Z，候选规范化界为
\[
\widehat B=(C_Q\overline L_Z)^{1/\beta}128^{1/\beta-1},\qquad
\sigma=\min\left\{\sigma_0,\frac1{128C_{\rm sm}\widehat B}\right\}. \tag{8}
\]
完整消费 a29 后，应得到同一组 profiles：
\[
\|\mathcal K_D(\varphi,r)+Z_c\|_X\le e/64,\quad
\|(\varphi,r)\|_{H^4}/e\le C_{\rm mol,4}\widehat B,
\]
\[
(\|\varphi\|_{C^2}+\|r\|_{C^2})/e
\le C_{\rm emb}C_{\rm mol,4}\widehat B,
\]
\[
(\|\varphi\|_{C^j}+\|r\|_{C^j})/e
\le C_{\rm mol,j}\widehat B\,\sigma^{-j-1}
\quad\text{每个固定 }j. \tag{9}
\]
由 (6)，完整有效线性消费者为
\[
\boxed{\|R+\mathcal K_D(\varphi,r)-T\|_X\le3e/128.} \tag{10}
\]

核对 K 的符号与残差定义；不能把期望减量 Z 和实际 δR 的号混淆。若 M=0，按原定理用零控制；若用非零性简化，须先证明。此处所有 j 必须属于同一组 profiles，不为每阶另选控制。

## 8. 必须保留的未证边界

(8)–(9) 中 C_Q、β、K_D,56 和 q 图册常数可能随新 n,h 严重恶化。\(\overline L_Z\) 统一有界不推出 \(\widehat B\) 统一有界，更不推出 e\widehat B 可放进实际几何余量。

(10) 是有效线性目标，不是新的真实双壁路径。N37 的正幅度序列是否达到有用幅度、混合项/完整补偿、全部真实费用和终点 V 漂移仍属 W2。不能为了继续降低 e 而在价格已经算出后再换 n,h 冒充同一实例。

本轮不解决一般 CB、T_QN、精确反例、不变更新或无穷费用可求和。若 C 未闭合，准确接受 A/B 后，第一缺口可能是新状态的价格接口；不能自动跳过它直接写 W2。

## 9. 核验与阅读接口

必读 ac6、a29 完整正文及真实 native 返回。本轮实际依赖如下，按消费范围读取准确原文；不把全部历史当入场条件：

| 输入 | 用途 | 边界 |
|---|---|---|
| 9c6765dbbdd8695f | 完整逆、trace lift、强 conormal 与分离观察 | 若新增 W 界超出已接受接口，补读并证明对应缺项 |
| edce6d1507222d53 | 原平面波、物理面积和 Green/FF4 Wronskian | 不凭旧总结改法向或归一化 |
| affc6ad13adab66d | 有限 n 源展开、完整正 h 传递 | 保留 ac6 §8 消费的全部 predicates |
| 3079f11ab880c409 | 新实例的弱 incoming source 与对偶接口 | 不把弱拓扑范围直接当强 X 定理 |
| be009316fe50f7a8 | 初始实际环面 collar 与源几何 | 只按 ac6 的准确接受范围使用 |
| 91c17995419db195 / N37 | 有效 phase slot 的来源及局限 | (10) 不继承有用幅度物理可支付性 |

513 极限、R7/R39、动管 R8 后续和无关二维结果不作为本轮 W1 前置依赖；它们仍在全部数学历史的补读队列中。

A/B 送审必须覆盖真实 C_m/C_W、n/h 选择顺序、完整初始源与首输出、P/Y 实占据及范围；C 送审另须覆盖同新状态价格实例化。A/B 可独立接受，C 未闭合时明确未完成式(8)–(10)。若只审光学代数，不算实际占据完成。所有接受均保留物理实现未证边界。


## proof

The author derivation of the finite A/B/C program is sections 1-10 above, under the exact named historical interfaces in section 0. Sections 3-4 supply actual positive-scale occupancy, not only projection algebra; sections 6-10 rebuild the same-state consumer. The local theorem and its first open mathematical boundary are delimited in section 11. This original target is preserved verbatim; no independent native correctness or acceptance is claimed.


# Coordinator review scope and resolved evidence binding

This is the FIRST independent native review of the exact A/B/C candidate, not a review of optical algebra alone. No new result has an accepted verdict. Independently check the full macro-to-finite-n-to-positive-h existence chain, all original ac6 eligibility/source/root predicates, actual optical occupancy and Y+ estimate, and C's all-dual new-state prices with physical support/area and same-profile quantifiers. The author's old pending-binding sentences are frozen historical drafting state: the coordinator subsequently bound all eight named predecessors to exact originally submitted statement/proof bytes and actual historical returns. That resolves source identity only, not the new proof's correctness.

All frozen artifacts are under data/w1_frozen_packet_001/. Start with DEPENDENCY_FILE_INDEX.json and HISTORICAL_REVIEW_BINDING.json; author/DEPENDENCIES.json and PREDECESSOR_READ_SCOPES.md give consumption scopes. Personally read ac6 and a29 complete original statement/proof, and the exact statements, hypotheses and relevant proof sections of the other actually carrying predecessors. All complete originals are supplied under dependencies/ so no absent proof needs inference from a hash or verdict. Historical return files are under historical_review/. Read original physical problem and normalization, not summaries only. Use named accepted inputs only within exact scope; the literal a29 old-state conclusion cannot be applied unchanged to the new state.

The precise object is AC6_NEW_JOINT_W1_FIRST_OUTPUT. Old AC6_FROZEN_FIRST_OUTPUT P stays unproved and unrefuted. C must rebuild constants after this single new selection, not borrow old constants. No second state, W2 physical useful amplitude, invariant iteration, exact matching or general CB uniqueness is claimed. A/B can be mathematically correct while C fails; explicitly identify scopes in your actual response if a gap arises. Do not treat a source status label or author confidence as evidence. Do not modify frozen inputs. No subagents, recursive model calls, extra verifier, Goal, Pharos or Horizon. Use the existing native memory and write_verification_output tool. No private transcript is to be exported. A formalization claim is not requested.


Use AGENTS.md to verify the above proof for the statement.