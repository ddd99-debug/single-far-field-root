# CB2D-R001-20261016 工作蓝图：CHECKPOINT

原题未证明。这是完整范围稿的按依赖顺序汇编，不是可提交整题验证的完整候选，不得重命名blueprint_verified.md。S1-S9独立审查状态见reviews/ROOT_ADJUDICATION.md；全部仅AUDIT_FINDING_ONLY。各冻结稿的时序用语保留，ROOT_ERRATA_001明确澄清，原始一般目标在全文最后逐字保留。完整物理假设以末尾原题为准，不加入解析壁、非共振或其他便利假设。标准源接口的二维归一化与完整依赖见DEPENDENCIES.md。

<!-- BEGIN COMPLETE SCOPED DOCUMENT: math/B/BOUNDARY_JET_PROOF_001.md -->
# B: planar actual-wall finite order, finite normal zeros, and tangential exclusion

RH_MODE = RETHLAS_ONLY. Author B candidate, 2026-10-16. This is a scoped support result for CB2D-R001-20261016, not a proof of the full fixed inverse-scattering target and not an independent audit. No whole-target verifier is requested.

## 0. Exact hypotheses and foundational boundary

Let k>0. Locally let Γ be an embedded one-sided C∞ planar arc, let Ω be its fluid side, and let u be a real solution of (Δ+k²)u=0 on Ω, smooth up to Γ, with u=0 on Γ. Assume u is not zero on any nonempty open subset of the connected physical domain under consideration. All boundary derivatives below are actual one-sided jets. A smooth extension is allowed only to name Taylor jets; it is never assumed to solve the physical equation through material.

For the global corollary, D and U=p+s have exactly the hypotheses of the original CB2D input. Put q=∂νU, ν pointing from material to fluid. No extra incident field is used. Taking a real phase component u=Re(e^{-iα}U) is a mathematical operation on this same physical field.

Foundational tools used: solvability of the scalar Laplace Dirichlet problem on a bounded smooth Jordan domain, smooth local boundary regularity, the maximum principle and Hopf boundary lemma, existence of a harmonic conjugate on a simply connected planar patch, Fourier/Plancherel theory, and elementary smooth Taylor/implicit-function theorems. The only unique-continuation estimate needed at a nonanalytic wall is proved below. Interior continuation of the original constant-coefficient Helmholtz equation follows from the harmonic lift e^{kt}u(x).

Literature cross-check, not a black-box dependency: Helffer–Hoffmann-Ostenhof–Terracini, *Nodal domains and spectral minimal partitions*, paper_id=HHT2006, arXiv_id=math/0610975, Theorems 2.1 and 2.3 and their full proofs in §2. Theorem 2.3 as printed assumes u∈W^{1,2}_0(Ω), V∈L∞ and C^{1,ε} boundary and describes equal-angle boundary nodal arcs. Its proof is local conformal flattening followed by odd reflection and the interior theorem. That global W^{1,2}_0 assumption is not silently imposed on an exterior scattering field here. The local construction below supplies the exact version used. The printed §2 contains index/wording slips (2n versus the expansion's 2(n+1), and a sentence about a geometric sequence); no such formula is imported.

## 1. Local conformal flattening without an analytic wall

Choose a bounded smooth simply connected subdomain Ω₀ of the fluid side which agrees with Ω on a small neighborhood of the selected point x₀∈Γ. Such a subdomain is obtained by closing a small smooth wall segment with a curve lying strictly in the fluid, smoothing the joins away from x₀. Prescribe smooth boundary data b≥0 which are zero on a wall neighborhood of x₀ and positive on a nonempty portion of the remaining boundary. Solve Δh=0 in Ω₀ with h=b on its boundary. The maximum principle gives h>0 inside, and the Hopf lemma gives inward derivative ∂νh(x₀)>0. Smooth boundary regularity gives h∈C∞ up to the local wall.

Shrink to a simply connected one-sided neighborhood where ∇h≠0. Choose a harmonic conjugate g so that g_x=h_y and g_y=-h_x. Then F=g+ih is holomorphic in the physical interior, smooth up to the wall, and has Jacobian |∇h|²>0. After translating g, F(x₀)=0. A smooth extension of the map and the inverse function theorem give a smooth local diffeomorphism of half-neighborhoods; on the fluid side it is conformal. The wall maps to t=0, fluid to t>0. Its inverse ψ(s,t) is conformal for t>0 and smooth with nonzero derivative up to t=0. This is only a local coordinate construction. It does not claim a holomorphic continuation of ψ through a C∞ wall.

Set v(s,t)=u(ψ(s,t)). On the upper half-neighborhood,

    Δv + a(s,t)v = 0,     a=k²|ψ'(s+it)|².

The coefficient a is smooth up to t=0 and bounded on a smaller closed half-disk. Since v(s,0)=0, its odd reflection

    v̂(s,t)=v(s,t) for t≥0,   v̂(s,t)=-v(s,-t) for t<0

is H¹_loc and has matching normal derivatives at t=0. With â(s,t)=a(s,|t|), integration by parts on the two halves yields

    Δv̂ + â v̂ = 0

distributionally on a full small disk. The even coefficient â is bounded; no smoothness across the line is asserted or needed. Elliptic regularity gives v̂∈H²_loc. The artificial reflection is a mathematical solution of a reflected variable-coefficient equation, not a continuation of the physical constant-coefficient field through the material.

## 2. Elementary weighted estimate on the punctured plane

For every positive half-integer τ=N+1/2 and every f∈C_c∞(R²\{0}),

    (τ/2) ||r^{-τ-1}f||₂ ≤ ||r^{-τ+1}Δf||₂.       (B2.1)

Proof. Write r=e^t and w(t,θ)=e^{-τt}f(e^t,θ). The two squared norms in (B2.1) become respectively ||w||² on R×S¹ and

    ||[(∂t+τ)²+∂θ²]w||².

After Fourier transform in t and Fourier series in θ, the squared multiplier at frequency (ξ,m), m∈Z, is

    |(iξ+τ)²-m²|²
      = (τ²-m²-ξ²)²+4τ²ξ²
      = (τ²-m²)²+2(τ²+m²)ξ²+ξ⁴
      ≥ (τ²-m²)² ≥ τ²/4.

The last inequality uses dist(τ,Z)=1/2 and τ+|m|≥τ. Plancherel proves (B2.1). Density extends it to compactly supported H² functions away from the origin.

## 3. Infinite-order flatness is impossible at the original wall

Suppose all one-sided derivatives of u at x₀ vanish. Smoothness up to the wall implies, for every integer L, bounds |u(x)|+|∇u(x)|≤C_L|x-x₀|^L on a sufficiently small fluid half-neighborhood. Smoothness and nondegeneracy of ψ transfer these bounds to v̂ and its weak gradient on a full disk. Thus v̂ is flat to every order there.

Choose χ∈C_c∞(B_R), χ=1 on B_{R/2}; let χ_ε vanish on B_ε and equal one outside B_{2ε}, with first and second derivative bounds O(ε^{-1}) and O(ε^{-2}). Apply (B2.1) to χχ_εv̂. For any fixed τ, flatness makes the weighted terms containing derivatives of χ_ε tend to zero as ε→0. The bounded-potential term is at most

    ||r^{-τ+1}χ â v̂||₂ ≤ M R² ||r^{-τ-1}χv̂||₂,

where M=||â||∞. For all sufficiently large positive half-integers τ, absorb this term to obtain

    (τ/4)||r^{-τ-1}χv̂||₂
      ≤ ||r^{-τ+1}(2∇χ·∇v̂+(Δχ)v̂)||₂.              (B3.1)

The right side is supported in R/2≤r≤R and is bounded by C_R(R/2)^{-τ+1}, with C_R independent of τ (take τ>1). On B_{R/4}, the left weighted norm is at least (R/4)^{-τ-1}||v̂||_{L²(B_{R/4})}. Hence

    ||v̂||_{L²(B_{R/4})} ≤ (C'_R/τ) 2^{-τ} → 0.

Thus v̂, and consequently u, vanish on a nonempty fluid open set, contrary to the local nontriviality hypothesis. We have proved:

**Boundary finite-order lemma B3.** At every point of a smooth planar Dirichlet wall, a nontrivial actual real Helmholtz field has some nonzero one-sided derivative of finite order. Neither analytic boundary nor nonvanishing first normal derivative is assumed.

The estimate is qualitative. No uniform upper bound on the vanishing order over varying obstacles is claimed.

## 4. The exact first boundary jet in two dimensions

Translate and rotate x₀ to 0 and the tangent to the x-axis. Write Γ as y=f(x), with f(0)=f'(0)=0 and fluid y>f(x). Let m≥1 be the smallest degree with nonzero Taylor term P_m of u. All lower jets vanish, and smooth Taylor expansion is valid one-sided or through an arbitrary smooth extension with the same jets.

Differentiating the equation in the fluid and taking boundary limits gives ΔP_m=0. (For m=1 the assertion is automatic.) Substituting y=f(x)=O(x²) in the zero boundary trace gives P_m(x,0)=0. Every real homogeneous harmonic polynomial of degree m in the plane has the form A Re(x+iy)^m+B Im(x+iy)^m. Consequently

    P_m(x,y)=c Im(x+iy)^m,       c∈R\{0}.             (B4.1)

This is a dimensional improvement over a general hypersurface jet: its normal polynomial is the nonzero monomial

    ∂yP_m(x,0)=cm x^{m-1}.                             (B4.2)

Use the graph-normal coordinate t=y-f(s) and set w(s,t)=u(s,f(s)+t). Its first nonzero homogeneous Taylor term is still P_m(s,t), because f=O(s²). Since w(s,0)=0, smooth division gives

    w(s,t)=t A(s,t),
    A(s,t)=∫₀¹ ∂t w(s,λt)dλ.

The leading Taylor term of A has degree m-1 and is

    Q_{m-1}(s,t)=c Im(s+it)^m/t,
    Q_{m-1}(s,0)=cm s^{m-1}.                            (B4.3)

The polynomial quotient is defined at t=0 by continuity. Smooth Taylor gives A=Q_{m-1}+o((s²+t²)^{(m-1)/2}); for m=1 it gives A=c+o(1).

## 5. Finite actual normal zeros and a zero-free tangential cone

On the physical wall, the outward-to-fluid normal is ν=(-f',1)/sqrt(1+(f')²). Tangential differentiation of u(s,f(s))=0 gives u_x+f'u_y=0. Therefore

    q_u(s)=∂νu(s,f(s))=sqrt(1+(f')²) A(s,0)
          =cm s^{m-1}+o(|s|^{m-1}).                     (B5.1)

If m=1 then q_u(0)≠0. If m>1, q_u(0)=0 but q_u(s)≠0 for all sufficiently small s≠0. Thus every zero of the real normal trace is isolated. On a compact smooth Jordan boundary, its closed zero set is finite.

For the tangential cone, Q_{m-1}(s,t)/s^{m-1} is a continuous nonzero polynomial expression near t/s=0, with value cm there, separately on the two signs of s. Choose η>0 so small that Q_{m-1} has no zero and satisfies |Q_{m-1}(s,t)|≥c₀|s|^{m-1} whenever 0≤t≤η|s|. Shrink the radius so that the Taylor remainder is less than half this bound. Then

    u(s,f(s)+t) ≠ 0 whenever
    0<|s|<δ,  0<t≤η|s|.                               (B5.2)

This excludes any sequence of genuine fluid zeros approaching x₀ tangentially to Γ. In particular no distinct smooth zero arc can leave Γ tangentially from its fluid side. It also excludes an open sign set of a tangent second graph on which u vanishes, even if that sign set has infinitely many components accumulating at x₀.

For an actual scattering field U=p+s and any fixed phase α, u_α=Re(e^{-iα}U) is nontrivial on its connected exterior: along points with kd·x−α=2πn tending to infinity, u_α=1+O(|x|^{-1/2}). Interior analyticity therefore makes it nonzero on every nonempty exterior open set. Apply (B5.1) to u_0=Re U. The complex normal zero set {q=0} is a closed subset of the finite set {Re q=0}, hence finite. The same argument works for every fixed real phase, without changing the physical input.

## 6. Rational angles for an actual second zero arc

Let a regular C¹ arc γ(t) lie in the closure of the same true fluid side, have γ(0)=x₀, and satisfy u(γ(t))=0 for t>0. Suppose its tangent makes an angle θ∈(0,π) with the oriented tangent line of Γ, measured into the fluid. Substitution into the first nonzero Taylor term gives P_m(cosθ,sinθ)=0. By (B4.1),

    θ=ℓπ/m for an integer 1≤ℓ≤m−1.                    (B6.1)

Therefore m≥2 and q_u(x₀)=0. If the entire complex field U vanishes on the arc, its derivative along Γ and along the distinct tangent of γ is zero, so ∇U(x₀)=0 and q(x₀)=0. Formula (B6.1) holds for every fixed real phase component with its own finite vanishing order. No uniform denominator is asserted.

## 7. Exactly where equal far fields supply the second zero arc

Let E be the common unbounded fluid component for two original obstacles with equal complete complex far fields. Rellich and interior continuation give U₁=U₂ on E only. Suppose a smooth arc P⊂Γ₂\Γ₁ lies in G₁ and its Γ₂ exterior collar is in E. Taking actual traces gives U₁=0 on P. Thus §§5–6 apply to P at a limiting point x₀∈Γ₁ only when its points stay in the actual G₁ side and this E-collar condition is established. This applies equally to countably many small exposed arcs provided their zero values have been justified pointwise by such collars.

At a common tangent point with the same material side, choose common graph coordinates Γ_j={y=f_j(x)}, fluids above, and f₁(0)=f₂(0)=f'₁(0)=f'₂(0)=0. If the region above max(f₁,f₂) in a sufficiently small chart is known to lie in E, then on the open set f₂>f₁, U₁(x,f₂(x))=0. Since f₂−f₁=O(x²)=o(|x|), (B5.2) forbids that open set from accumulating at 0. Interchanging the fields forbids f₁>f₂ from accumulating. Hence the graphs coincide locally. The connected common-top collar can be assigned to E if it meets an already known E collar; it cannot be assigned merely because it is a common-fluid region.

At a transverse common point which has a genuine common E sector, one boundary half-arc sits in the other field's actual fluid and is a zero arc by trace limits. The two tangents force q₁(x₀)=q₂(x₀)=0 and impose (B6.1). Since each actual q_j has only finitely many zeros on its full original wall, there are only finitely many such accessible transverse switch points. This statement does not say that every geometric intersection of Γ₁ and Γ₂ is accessible, nor that all hidden intersections are finite.

## 8. Analyticity of an exposed arc even at critical zeros

For completeness, suppose U is actually defined and analytic on a full neighborhood of an interior fluid point, and a regular C∞ arc there lies in {U=0}. Choose a nontrivial real phase component u. Its first nonzero Taylor polynomial at the point is harmonic. Align the arc tangent with x-axis. Writing its smooth graph y=g(x)=xh(x), define

    G(x,h)=x^{-m}u(x,xh).

The convergent Taylor series shows G extends analytically to x=0, with G(0,h)=P_m(1,h). Because planar harmonic angular zeros are simple, ∂hG(0,0)≠0. The analytic implicit function theorem forces h, hence g, to be analytic on a smaller interval. This argument includes critical points where m>1. The two independent-variable complexification (z,w) of U and its full reflection then vanish on the holomorphic complexification of this actual analytic arc by the one-variable identity theorem.

The assumption that U exists on a full neighborhood is essential. This paragraph supplies no continuation through an arbitrary original wall, and it supplies none of the global growth, endpoint or closed-component hypotheses of the C138/C139 complex-curve theorem.

## 9. Transfer, limitations, first open arrow, reproduction

Reuse: the tangent-graph/no-tangent-sheet mechanism is already explicit in T030/PROOF.md §3, ref f24a8c3ba546d59fd463e491d702b34c654845f9, full original path research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/PROOF.md, SHA-256 61ccb38fbad8984ea548c3054be6674954f89b387d3bdb30a861a2d8e0796738. That full proof was read. Its C033 finite-order source is not in the B packet and is not relied upon. §§1–3 above replace that dependency by a self-contained planar estimate. The finite normal-zero set and explicit tangential cone in §5 use the one-dimensional boundary and planar harmonic leading term. They are scoped support conclusions, not a novelty claim.

The complete original CB2D uniqueness target is not proved here. The first open arrow for this B result is: these finite accessible switch/angle restrictions and the original outgoing plane-wave source exclude every remaining distinct equal-data pair. In particular nested double zero walls, transverse rational-angle switch networks and hidden-fluid regions are not eliminated by the present lemmas.

Reproduction: check the Fourier multiplier in §2, the cutoff absorption in §3, the exact homogeneous-jet reduction and normal quotient in §§4–5, and the collar hypothesis in §7. The HHT PDF/text are downloaded inside downloads/B; the complete raw theorem searches and source responses are in this B directory. No numerical computation, spectral truncation, independent verification, formalization or new physical illumination is claimed.

<!-- END COMPLETE SCOPED DOCUMENT: math/B/BOUNDARY_JET_PROOF_001.md -->

<!-- BEGIN COMPLETE SCOPED DOCUMENT: math/C/BOUNDARY_ORDER_AND_TRANSFER.md -->
# 原壁有限阶：完整二维桥接与阅读迁移表

## 1. 精确来源与阅读范围

| 来源 | 固定身份 | 本次实际阅读 | 迁移分类与真实使用 |
|---|---|---|---|
| C081粗糙比较域/相位 | ref `e35ad2fd99903c48b7f130e77b4e97f9ae209e5e`; `research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_081/phase075/SUBMITTED_PROOF_REQ1.md` | 完整Part C，行4435–4650；statement的Part C | D1：距离截断、phase lift与谱核逐步不依维数；把3D球渐近换为2D Hankel，cube计数换N²。明确REUSE。未读/未用前部物理优化计算。 |
| C084填充分块 | 同ref；`.../continuation_084/phase078/SUBMITTED_PROOF_REQ1.md` | 完整module II，行178–315 | D0：filled K与真实开覆盖粘合；D1：Jordan单材料使分离块操作基本退化，不能直接认领新的Jordan重组。 |
| T030 | ref `f24a8c3ba546d59fd463e491d702b34c654845f9`; `research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/PROOF.md` | 全文 | §§3–4 D1使用切向禁入/共同开壁传播；其support连通和scalar localization只读背景，当前主链不使用。 |
| T030完整C033依赖 | 同T030 ref/path目录下 `dependencies/C033_COMPLETE.md` | 全文，159行/20691字节；SHA256 `afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c` | 通用n维harmonic频率lemma D0；Helmholtz lift从n=4改n=3，exposed curve从1维改0维，标D1。实际承重BO和可达相交分类。 |
| C088 hidden defect | ref `e35ad2fd99903c48b7f130e77b4e97f9ae209e5e`; `.../continuation_088/phase082/tasks/R2/HIDDEN_DEFECT.md` | 开头§§1–3及§4大部，输出曾截断；**不记全文读** | D3方法警戒：完整障碍非共振不消除隐藏流体谱核。三维构型未迁移、未用于本稿证明。 |

这里`...`仅为表格中的共享前缀缩写：`research/SPRINT-10D-20260905/A01/independent_relay_001`；原始完整路径可由上行明确恢复。所有源在`data/cb2d/CB2D-R001-20261016.refs/sources`对应编号目录内。SOURCE_REQUESTS_C.md所列C033请求已由主控取得并供本作者全文读取；不再是缺失依赖。

## 2. 原题平面壁有限阶的完整陈述

设h为连通平面开域中的非零实Helmholtz解，近一点其定义域为某C∞图的一侧，h光滑到该图且在图上为零。则该点存在某有限阶非零导数。其最低非零齐次Taylor项P_m是非零调和多项式，且在原壁切线上为零。无解析壁、正法向、统一消失阶或简单谱假设。

下面重述并核对C033通用维数证明，再取二维Helmholtz对应的三维调和lift。历史正确标签不用于证明。

## 3. 通用n维调和有限阶证明

把壁点置0，图写为`x_n=f(x')`，流体侧`O={x_n>f(x')}`，`f(0)=Df(0)=0`，`||D²f||≤M`。设v在该侧调和、光滑到图、图上零，且不在任何内开集恒零。所有小球均留在原图chart中。对中心y、半径s和`w=s²−|x−y|²`定义

`H_y(s)=∫_{O∩B_s(y)}v²w`,

`I_y(s)=∫_{O∩B_s(y)}|∇v|²w²`,

`J_y(s)=∫_{O∩B_s(y)}((x−y)·∇v)²w`。

H>0。图上零值和球上零权重使分部积分合法。由`div(v∇v w²)`得

`I_y=4∫v((x−y)·∇v)w`。

再由`div((x−y)v²w)`及对s求导得

`H_y'=(n+2)H_y/s+I_y/(2s)`。

Rellich向量`|∇v|²(x−y)−2((x−y)·∇v)∇v`的散度为`(n−2)|∇v|²`。乘w²积分并整理得

`sI_y'=(n+2)I_y+8J_y+B_y`,

`B_y=∫_{∂O∩B_s(y)}((x−y)·ν)|∇v|²w²`，

其中ν为O的外法向。图上∇v=(∂νv)ν，故未加权Rellich边界通量是`−((x−y)·ν)|∇v|²`，移项后B号为正。球边权重零。可先取横截正则半径，公式几乎处处成立并以绝对连续性积分。

若`(x−y)·ν≥0`，Cauchy–Schwarz给`I²≤16HJ`，于是N=I/H满足

`N'=B/(sH)+8J/(sH)−N²/(2s)≥0`。

因此logH对logs凸，对0<s_1<s_2<s_3有

`log(H(s_2)/H(s_1)) ≤ [log(s_2/s_1)/log(s_3/s_2)] log(H(s_3)/H(s_2))`。

选A>M+1，a=Ar²，y=ae_n。对原图上|x|≤r，

`(x−y)·ν=[x'·Df(x')−f(x')+a]/sqrt(1+|Df|²)≥0`，

因为`|x'·Df−f|≤M|x'|²/2`。小r下y∈O，且B_{r−a}(y)⊂B_r(0)，故符号对s≤r−a成立。

置`G(r)=∫_{O∩B_r(0)}v²(r²−|x|²)`。两个相距a的中心有逐点正部权比较

`(s²−|x−y|²)_+ ≤ ((s+a)²−|x|²)_+`，

及交换中心的式子；其证明是`|x|²−|x−y|²≤2as+a²`。取

`s_1=r/4−a`, `s_2=r/2+a`, `s_3=r−a`，

则`H_y(s_1)≤G(r/4)`, `H_y(s_2)≥G(r/2)`, `H_y(s_3)≤G(r)`。代入上式得

`log(G(r/2)/G(r/4))≤L(Ar) log(G(r)/G(r/2))`，

`L(ε)=log[(1/2+ε)/(1/4−ε)]/log[(1−ε)/(1/2+ε)]`。

L在0附近光滑且L(0)=1，故小ε≥0时`0<L(ε)≤1+Cε`。令r_j=2^{-j}r_0、F_j=log(G(r_j)/G(r_{j+1}))≥0，则

`F_j≤F_0∏_{h<j}(1+CAr_h)≤F_0 exp(2CAr_0)=C_*`。

故`G(r_j)≥G(r_0)exp(−jC_*)`，再以单调性插值得`G(r)≥c r^β`，c>0、β有限。若v在0无限阶消失，光滑Taylor余项给任意N的`|v(x)|≤C_N|x|^N`，从而`G(r)≤C'_N r^{2N+n+2}`，矛盾。

## 4. 二维Helmholtz桥接

对平面h(x_1,x_2)，取`v(x_1,x_2,t)=e^{kt}h(x_1,x_2)`。由于(Δ_x+k²)h=0，v在三维调和。原一维壁图乘t区间成为三维图，其Hessian界仍成立，且原Dirichlet零迹保留。若h在壁点无限阶消失，则v在对应t=0点无限阶消失，违反§3的n=3结论。因此BO成立。

最后取任一光滑跨壁延拓仅命名jets。真实侧PDE及其导数在壁上取极限，最低非零齐次项满足ΔP_m=0；代入壁图的零值及二阶图偏离给P_m在切线上为零。延拓不被当成固体内物理场或跨壁Helmholtz解。

## 5. 使用限制、缺口与复现

有限阶并不保证原壁本身实解析，也不保证q处处非零。切向禁入和有限可达图分别在EXPOSED_GEOMETRY_DRAFT.md中逐步证明。严格嵌套与有理横截角仍可存在于必要条件层面。

本模块的证明链已自含闭合；它不闭合原题。后续第一研究缺口仍是原固定源排除完整双壁场。复现只需对上述两条加权散度恒等式和中心权比较逐项微分/积分；无数值程序。

<!-- END COMPLETE SCOPED DOCUMENT: math/C/BOUNDARY_ORDER_AND_TRANSFER.md -->

<!-- BEGIN COMPLETE SCOPED DOCUMENT: math/C/EXPOSED_GEOMETRY_DRAFT.md -->
# 可达比较边界的有限弧图：条件定理

> 历史初稿保留。下文“BO尚待供应/缺失”的措辞记录03:12Z时的依赖状态，**不是当前缺口**。当前已全文读取完整C033源，并在`BOUNDARY_ORDER_AND_TRANSFER.md`给出完整二维BO证明；当前使用链为该文件→本稿§§3–8→`ACTIVE_FILLED_CELLS.md`。本稿的数学局部推导保留原文以便审计。

RH_MODE=RETHLAS_ONLY；作者 C；2026-10-16。此稿不是完整原题证明，也未独立验收。

## 1. 精确陈述与假设

保持输入原题全部假设，假设两件不同 Jordan 材料 `D_1,D_2` 具有同一固定系数一平面波的相同全复远场。记 `G_j=R²\cl(D_j)`，`E` 为 `G_1∩G_2` 的无界连通分支，`Γ_j=∂D_j`，并定义

`X=Γ_1∩Γ_2∩∂E`。

另列出本稿唯一尚待独立供应的局部依赖 **BO**：对每个原壁点及至少一个非恒零实相位 `h=Re(e^{-iα}U_j)`，其从自身流体侧的光滑 Taylor jet 存在有限阶非零首项。该项是相应切半平面上的非零齐次调和多项式。可以用完整边界 SUCP 证明 BO；本稿不从 T030 的摘要导入它。

在 BO 下：

1. `X` 的每一点均为两原壁的横截交点。
2. `X` 有限。无需假设或另证原壁所有 `q_j` 零点有限。
3. `∂E` 是有限条完整原壁弧的并；在每个 `X` 点恰有来自不同原壁的两条暴露半弧相接。它是有限个互不相交的分段 `C∞` Jordan 曲线之并。
4. 两原闭材料不能互不相交；因而 `K=R²\E` 连通，`∂E` 实际只有一个 Jordan 分支。
5. 每个 `x∈X` 满足 `q_1(x)=q_2(x)=0`；共同 E 扇区的夹角为 `ℓπ/m`，其中 `m≥2` 是某非零首调和项的阶数，`1≤ℓ<m`。

本定理不声称隐藏共同流体中的交点、零点、接触分支或孔有限。它不将隐藏流体中的两场认定相等。

## 2. 依赖

- 原壁光滑 Dirichlet 正则性及光滑 jet。
- 二维 Rellich 与真实连通域上的 UCP，只给 `U_1=U_2` 于 E。
- BO（明确条件，当前作者稿未证明）。
- 平面 Jordan 定理与有限图的基本拓扑；下文给出所需图论论证。
- 同一完整原壁上的实际场非恒零：原平面波加衰减出射项不能在连通外域上恒零。

历史对应：T030/PROOF.md §§3–4 给出切向零片和共同开壁传播论证，其有限阶依赖指向 `dependencies/C033_COMPLETE.md`，后者本地尚缺。这里完整重写二维使用链；迁移标记 D1，BO 未取得为 UNKNOWN。

## 3. 切向零弧禁入引理

设原壁局部为 `y=f(s)`，自身流体为 `y>f(s)`，`f(0)=f'(0)=0`。设 h 为真实流体中的实 Helmholtz 解，光滑到壁且原壁零，满足 BO。另有光滑图 `y=g(s)`，`g(0)=g'(0)=0`。不存在开集 A 聚集到0，使 `g>f` 于 A 且 `h(s,g(s))=0` 于 A。

证明：取任一通过原壁的光滑延拓 `h̃` 仅用于 jet（不称其 PDE 延拓），定义

`F(s)=∫_0^1 ∂_y h̃(s,f(s)+t(g(s)-f(s)))dt`。

对 s∈A，整段处于真实流体闭包，故 `0=h(s,g(s))-h(s,f(s))=(g-f)F(s)`，所以 F 在 A 恒零。A 是开集，故 F 的每阶导数在 A 恒零，再由连续性在0全零。

令 P_m 是 h̃ 第一非零齐次 Taylor 项。BO、真实侧 PDE 及 f=O(s²) 给 `ΔP_m=0` 和 `P_m(s,0)=0`。F 的次数 m−1 项为 `∂_yP_m(s,0)`，故也为零。齐次调和多项式的平直 Cauchy 数据均零蕴涵 P_m=0：写 `P=Σ y^a p_a(s)`，由 p_0=p_1=0 及 `(a+2)(a+1)p_{a+2}=−p_a''` 递推。矛盾。

## 4. 同侧暴露共同弧迫使全壁一致

令 C 为 Γ_1 中那些具有同侧局部共同原壁、且共同流体 collar 在 E 内的点。C 相对开。若 C 非空，取 x_n∈C 趋于 x∈Γ_1；紧致性得 x∈Γ_2，连续法向给相同法向。把局部原壁写为 y=f_j(s)，流体均向上，并选高于两图的水平顶边。`y>max(f_1,f_2)` 的局部上方区域连通，且由 x_n 的 collar 可知它属于 E。

若 f_2>f_1 在趋于 x 的开集上，U_1 在该第二壁上为零，因为从 E 一侧取 U_1=U_2 的极限；切向引理矛盾。交换1、2同理。故两图在 x 附近相同，且上方 collar 在 E，即 x∈C。C 闭。

Γ_1 连通，所以 C=Γ_1。局部一致与紧致性再使 Γ_1 为 Γ_2 的非空开闭子集，故 Γ_1=Γ_2。它们都取该 Jordan 曲线的有界内部，因此 D_1=D_2。

## 5. 所有可达切点的排除

取 x∈X，假设两切线相同，置 x=0 并写光滑图。

**同侧法向。** 两流体都向上或都向下，调整坐标后取向上。充分小矩形中共同流体是上方 `y>max(f_1,f_2)`，它连通。由于 x∈∂E，有 E 点任意接近 x，故该区域属于 E。切向引理说明两图必须局部一致。上一节遂得 D_1=D_2，矛盾。

**反侧法向。** 调整坐标取 `G_1:y>f_1(s)`、`G_2:y<f_2(s)`。局部共同流体为 `f_1(s)<y<f_2(s)`。令 A 是那些 s 所在的 `f_1<f_2` 开区间中，整个局部条带属于 E 的区间的并。每条条带连通，若其任一点属于 E，整条均属于 E。由 x∈∂E 可取 E 点趋于0，因此 A 是聚集到0的非空开集。对 s∈A，从条带极限得 `U_1(s,f_2(s))=0`；切向引理矛盾。

所以 X 只有横截点。此论证不要求隐藏条带属于 E，也不把 A 换成全部正间隙区间。

## 6. 紧致性、完整弧与 Jordan 图

X 是两紧原壁与闭集 ∂E 的交，故紧。每个横截交点由隐函数定理有邻域，内仅有该一个 Γ_1∩Γ_2 交点。故 X 离散紧，从有限邻域覆盖得 X 有限。

删除 X 后，每个 Γ_j 是有限个开弧之并（X为空时为一个圆）。对任一这样的连通弧 A，集合 `A∩∂E` 在 A 中相对闭。它也相对开：若 x∈A∩∂E，则 x不在另一原壁，否则 x∈X；在一小球中只有 Γ_j，公共流体的一侧 collar 连通并因可达性属于 E。整段局部弧均在 ∂E。故 A 全部暴露或全部不暴露。

横截点附近，两个流体半邻域的交为一个连通曲边扇区；x∈∂E 使该扇区属于 E。其边界恰有来自两原壁的两条半弧，其余两条半弧不在 ∂E。故有限弧图每个顶点度数2，局部嵌入且无交叉。无顶点的完整暴露圆也保留。每个有限度2连通分支为一个圆，嵌入平面后是 Jordan 曲线。

由 Jordan 分离，每个这种曲线的有界侧包含 K 的一个完整分支：E在无界侧，因为E本身无界连通。不同曲线不能嵌套，否则内曲线任一点附近都无法接触E；不同非嵌套闭内部彼此分离。K恰为这些闭内部之并（补集为共同的无界E），所以 ∂E 的分支数等于 K 的分支数。

## 7. 闭材料分离的不可能性与单一外边界

若 `cl(D_1)∩cl(D_2)=∅`，两个不相交 Jordan 闭内部的共同外域连通。一个自含路径证明是：任一两点先用平面路径连接，对穿过任一闭材料的有限近似路径段用该材料外侧小 collar 的弧绕行；因两材料距离正，collar可互不相交。于是 `G_1∩G_2=E`。

此时 `G_1∪G_2=R²`；U_1,U_2 在开交集上相等，可以粘合成全平面 Helmholtz 解 U。U−p 在远处出射，且全平面无源。全平面出射唯一性（二维全 Fourier–Hankel Wronskian，或虚部能量加Rellich）给 U=p。但在任一原壁取相应 U_j 的迹得 p=0，不可能。因此闭材料必相交。

`F=cl(D_1)∪cl(D_2)`于是连通。K是F与所有有界共同流体分支H的并；每个cl(H)连通并在非空边界处接触F，故K连通。上一节即给 ∂E只有一个Jordan分支。

## 8. 横截角与法向零

在 x∈X，Γ_2有暴露半弧位于G_1，U_1在那里为零。沿该弧取到x的单侧导数，得 `∇U_1(x)·t_2=0`。又 `∇U_1=q_1ν_1`，横截使 `ν_1·t_2≠0`，故q_1(x)=0。交换得q_2(x)=0。

取具有非零首项的实相位h。其首项 P_m 在Γ_1切线及Γ_2暴露切射线上均零，所以在整条第二切线上零。二维齐次调和多项式可写 `r^m(A cos(mθ)+B sin(mθ))`。因此两零射线间E扇区角α满足 mα∈πZ，且0<α<π。m≥2，因为横截两条零线排除了非零线性项。

## 9. 作用域与第一未证箭头

**本稿条件链第一未证箭头：** 原题光滑原壁及非零实际场 ⇒ BO（完整边界有限阶证明）。

即使BO补齐，本稿只把可达外比较边界降为有限弧Jordan图。它没有排除该图中有有限个有理角横截顶点，也没有排除严格嵌套的两条光滑壁；隐藏共同流体仍全部保留。一般唯一性第一研究箭头仍是排除实际固定平面波下的此类非平凡双壁场。

## 10. 复现

从原题输入逐条固定定义；核对BO的准确独立证明；按 §§3–8 检查局部图、真实流体、开闭弧与有限图论证。无数值、无有限模截断、无源删减。不能把此条件稿直接标成一般唯一性已证。

<!-- END COMPLETE SCOPED DOCUMENT: math/C/EXPOSED_GEOMETRY_DRAFT.md -->

<!-- BEGIN COMPLETE SCOPED DOCUMENT: math/ROOT_ERRATA_001.md -->
# 首报后的精确澄清

本文件不改动已冻结候选及审查包。两位非作者首报均独立指出以下小范围修正；没有新增数学假设或新的证明跳步。

1. `ROOT_TWO_PHASE_CONTACT_001.md` 中“取a的常数倍”严格解释为“取a的非零实常数倍”。任意复旋转会改变被消去的最低阶相位，不能宣称同一m,n不变。实际证明始终取q的真实首项系数a，故其构造不依赖错误的复倍数解释。
2. S2的局部横截gcd引理只依赖S1；对所有暴露交点X的推论还依赖 `C/EXPOSED_GEOMETRY_DRAFT.md` §§4–5的暴露相切排除及实际E扇区归属。S3中的单相有理角不依赖S2，因此增加该依赖边不循环。
3. 已取得C033完整文件实际150行，非C稿表格中的159行。固定SHA256不变，完整证明已读。
4. B及C早期草稿中“C033尚未取得/BO待证”是保留的时序记录。后到完整C033及B自含证明已经供应该依赖；旧稿不覆盖新范围表。

复现：对照两份FIRST_REPORT.md、候选原行和本文件，保留冻结哈希。状态AUDIT_FINDING_ONLY；原题仍UNRESOLVED。

<!-- END COMPLETE SCOPED DOCUMENT: math/ROOT_ERRATA_001.md -->

<!-- BEGIN COMPLETE SCOPED DOCUMENT: math/ROOT_TWO_PHASE_CONTACT_001.md -->
# 两个实际相位的边界阶数限制

RH_MODE = RETHLAS_ONLY。作者：本轮 native main。此稿是精确局部必要条件，不是原题唯一性证明；当前为待独立审查候选。

## 依赖先行

使用 B/BOUNDARY_JET_PROOF_001.md 的 §§1–5：任意非平凡实 Helmholtz 解在光滑 Dirichlet 原壁每一点有有限消失阶；若壁切线为 x 轴，则最低阶项为 c Im(x+iy)^m，c≠0，法向迹最低阶为 cm x^(m−1)。该文件给出平面保角展平、奇反射有界势和完整 Fourier–Carleman 证明，不假设实解析壁。C033_COMPLETE 的维数无关有限阶证明提供另一条复用来源，但本命题不依赖其历史接受标签。

## 定义

固定原题的一件 D、原 k,d 和实际 U=p+s，q=∂νU。取 x₀∈Γ_D，以有向弧长 s、s=0 对应 x₀。令 r≥0 是 q(s) 的首个非零 Taylor 系数阶数，写 q(s)=a s^r+O(s^(r+1))，a∈C\{0}。r 有限：否则 Re q 与 Im q 均平坦，零 Dirichlet 迹与 PDE 递推将使实际场边界 jet 全零，违反有限阶引理。

令 u=Re(conj(a)U)，v=Im(conj(a)U)。令 t 是 q_v=Im(conj(a)q) 的首个非零 Taylor 阶数，并定义

    m=r+1,   n=t+1,   g=gcd(m,n).

t 存在且 t>r。因为任何非零实线性相位投影都非平凡：其无穷远主项是非零振幅的 cos(kd·x−β)，散射修正 O(|x|^(−1/2)) 不能在整个外域抵消它；有限阶引理及法向 jet 公式因而适用。首项 conj(a)a 为正实数，使 q_v 的 r 阶项消失。更换壁参数方向或乘非零实数不改变 m,n；取 a 的常数倍只改变所选相位的非零尺度。

## 局部命题

若一条正规 C¹ 弧 γ:(0,ε)→G_D 满足 U(γ(τ))=0、γ(τ)→x₀，且它在 x₀ 的切向与 Γ_D 不平行，令 θ∈(0,π) 为该切向进入真实流体的角，则

    θ=ℓπ/g，1≤ℓ≤g−1。

因此 g=1 时，不存在这样的横截实际共同零弧。g=1 也不允许切向零序列，因为 B 的零点不存在的切向锥结论已经排除了后者。

## 证明

平移旋转使 x₀=0、原壁切线 y=0、流体位于 y>f(x)，其中 f(0)=f'(0)=0。弧长参数与图参数的一阶导数为 ±1，故不改变消失阶。上述两实相位首项分别是

    P_m(x,y)=c Im(x+iy)^m,
    Q_n(x,y)=c' Im(x+iy)^n,

其中 c,c' 为非零实数。由 U(γ)=0 得 u(γ)=v(γ)=0。用 γ 的非零一阶切向代入最低阶 Taylor 项，得到 sin(mθ)=sin(nθ)=0，即 mθ,nθ∈πZ。Bézout 等式 Am+Bn=g 给出 gθ∈πZ；又 0<θ<π，恰为所述有限角集合。全程仅使用真实流体的函数值和原壁单侧 jet，不使用穿过材料的 PDE 延拓。证毕。

## 同数据对中的准确用法

对原题的 D₁,D₂，只在 x₀∈Γ₁∩Γ₂∩∂E 且局部共同流体扇区已归属 E 后，由 U₁=U₂ 和原壁零迹得到另一壁半弧是 U_j 的实际共同零弧。于是两件材料的 g_j 都至少为 2，夹角分母必须同时整除各自 m_j,n_j。不能对仅邻接隐藏流体的交点作此推断。

可达交点的两场全部边界 jets 事实上相同：任意阶导数在 E 内相同，沿 E 序列趋近 x₀后取单侧连续极限。这里不需要这个更强事实来证明上面的限制。

## 精确局部压力测试及局限

在原点附近取 u=J₂(kρ)sin(2φ)、v=J₄(kρ)sin(4φ)。它们是全平面解析的实 Helmholtz 解，其不同最低阶分别为 2、4，公共零轴存在，g=2 的直角限制可达到。这是局部拟议引理的压力测试，既没有紧致原障碍，也没有指定单位平面波加出射分解，不是原题的物理反例。

本命题不保证某点 g=1，不排除 g≥2 的接触，不处理严格嵌套双壁，不删除任何共振核。首次性 UNKNOWN；单相有理角机制已在 C033 中，本文只明确用同一物理场的独立两相提取额外公约数限制。

## 复现

逐项核查 B 的有限阶引理与法向阶数对应；对 q 的首项作上述实/虚相位分解；代入两个齐次调和多项式并用整数 Bézout 等式。没有浮点、有限配点或计算证书。

## 首个未证连接

固定原入射的完整外源条件，是否排除仍满足这些局部相位阶数限制的全部有限填充比较胞腔及严格嵌套环域。

<!-- END COMPLETE SCOPED DOCUMENT: math/ROOT_TWO_PHASE_CONTACT_001.md -->

<!-- BEGIN COMPLETE SCOPED DOCUMENT: math/C/ACTIVE_FILLED_CELLS.md -->
# 二维完整活动比较域：有限 Jordan 单元与完整实际场

RH_MODE=RETHLAS_ONLY。作者 C；原题 UNIQUENESS_ONLY；作者推导，尚未非作者验收。

## 1. 陈述边界与定义

保持 `data/cb2d/CB2D-R001-20261016.md` 的精确材料、固定 k,d、系数一入射和全部真实边界条件。设 `D_1≠D_2` 是假设的同数据对。只在共同无界流体 E 使用 `U_1=U_2`。定义

`K=R²\E`, `Ω=int K=R²\cl E`, `X=Γ_1∩Γ_2∩∂E`,

`Q_j=Ω\cl(D_j)=G_j\cl E`。

Ω 是填充联合体的内部，不把它当成原题的另一件光滑材料。Q_j 是真实场 U_j 的完整活动比较域，不是删掉隐藏共同流体后的集合。

本稿使用 `EXPOSED_GEOMETRY_DRAFT.md` §§3–8 的完整平面局部/图证明。该稿暂列的 BO 已由当前完整读取的 C033 通用维数调和频率证明补齐，准确桥接见 `BOUNDARY_ORDER_AND_TRANSFER.md`；此处不以旧审查标签为前提。

## 2. 已核对的可达边界输入

1. 两闭材料不分离；K 连通。
2. 对不同同数据对，X 只有横截交点，且紧而离散，故有限。
3. ∂Ω=∂E 是一条有限分段 C∞ Jordan 曲线，其每条开弧是某一完整原壁的暴露弧；顶点恰为 X。
4. 共同 E 在每个 x∈X 的局部角 α(x) 严格介于0和π，且 α(x)/π 为有理数。实际 q_1(x)=q_2(x)=0。
5. 不存在暴露公共开弧或暴露切触，否则原壁局部共同关系沿完整连通原壁传播，得D_1=D_2。

这些是 C033/T030 的逐步二维迁移，标记 REUSE/D1；不包装成新的唯一性机制。所用三维远场与球谐步骤已由平面Hankel模式替换。

## 3. 几何二分

若 X 为空，∂Ω没有切换顶点，故它完整等于某一Γ_j。Jordan有界内部唯一性给 Ω=D_j，另一材料包含于其中。若另一原壁接触Γ_j，则接触位于∂E且由包含关系切向同侧，这与输入2、5矛盾。因此二者**严格嵌套**，内材料闭包紧含于外材料。外材料的 Q 为空，内材料的 Q 为两条光滑Jordan曲线之间的连通环域。

反之若 X 非空，两个原材料均有非空暴露开弧：任一横截顶点的外边界两条半弧分别来自两原壁。此时不存在材料包含关系（包含不容许横截边界）。因此为非嵌套相交情形。每个Q_j非空，例如另一材料的非空严格差集包含一个小球。

这涵盖严格分离、相切包含、非嵌套接触、公共开弧及任意隐藏交集：前两类分别被粘合/相切禁入排除；后二类只有E可达部分受限，隐藏部分原样保留。

## 4. 非嵌套时 Q_j 的全边界与角

固定j。在∂Ω上属于Γ_j的暴露开弧，Ω的内部侧正是D_j侧，所以Q_j在该弧附近为空；该开弧不是∂Q_j的一部分。

在∂Ω上属于另一壁而不在Γ_j的暴露开弧，该弧与D_j闭包局部分离，Ω内部侧属于Q_j，所以该弧是∂Q_j的光滑边界。

Γ_j\∂Ω中的每个点位于Ω内部。Q_j在其原流体侧，故该原壁弧为∂Q_j的光滑边界。另一壁的任何隐藏交点在这里不会改动Q_j的定义，也不会产生新边界条件。

在 x∈X 取切射线角坐标，使 E 的两条暴露射线为θ=0及θ=α，E为0<θ<α，其中0<α<π。可将自身流体G_1取为0<θ<π，将G_2取为α−π<θ<α（这些是局部拓扑扇区，光滑曲边由可逆光滑坐标拉直）。则

`Q_1: α<θ<π`, `Q_2: α+π<θ<2π`。

两角均为β=π−α∈(0,π)。因此每个X在各∂Q_j上只接两条边界半弧，形成严格正开角的角点，没有裂缝或pinch。此局部角亦为π的有理倍数。

于是∂Q_j是有限条C∞开弧和有限顶点的嵌入度2图，各图分支都是分段光滑Jordan曲线。所有边界点均有光滑半域或严格正非全角扇区邻域，所以Q_j每个分支为Lipschitz域。这里不要求Γ_1∩Γ_2在隐藏区有限。

## 5. 单连通性与有限分支

非嵌套时每个D_j闭包都沿非空暴露弧接触∂Ω。因此

`R²\Q_j=(R²\Ω)∪cl(D_j)`

是两个相交连通集之并，因而连通，且包含无穷远邻域。第一集合连通由Ω为Jordan内部，第二集合连通由原材料连通。

设V为Q_j任一连通分支。对任一简单闭多边形C⊂V，连通集合R²\Q_j避开C并含远点，故由Jordan分离全在C的无界侧。C的整个有界内部因而属于Q_j。该内部连通，并在C的一个内侧小邻域与V相接（C紧含于V），所以整个内部属于V。

现在任何V内闭路都可在其紧像到补集的正距离之内，用有限多边形近似并同伦到该多边形；允许在V内轻微扰动这条**检验闭路**，使其只有有限横截自交。这不是扰动材料或同数据假设。把自交多边形按顶点切分为有限简单闭多边形，上一段保证每个闭多边形均在V内填充，因而全部可缩。故V单连通。

由上一节有限弧图，∂V为有限个互不相交的Jordan曲线。若至少两条，则一条围成V的外边界，另一条围成V补集的有界孔，违反刚证的简单闭曲线填充性质。因此∂V只有一条Jordan曲线。

最后，各V至少贡献一个非空边界Jordan图分支，而整个∂Q_j只有有限图分支，所以V的总数有限。不用Faber–Krahn估计或谱截断来证明这一几何有限性。

## 6. 隐藏共同流体没有丢失

若H是G_1∩G_2的任一有界连通分支，则H与E不相交且H是共同流体中的开闭分支。每个x∈H有一个小球完全留在H，所以x不在clE。于是

`H⊂Q_1∩Q_2`。

因H连通，它整体包含于每个Q_j的某一个分支中；不把H切成碎块、不删其Cauchy数据，也不假设U_1=U_2于H。Γ_2在Q_1内的隐藏弧是U_1的普通真实流体内部曲线，不施加U_1=0；交换指标同理。无限隐藏交点不影响Q_j有限分支和Lipschitz边界结论，因为其不进入上述边界图。

## 7. 每个完整单元上的实际弱谱问题

任取Q_j非空分支V。U_j真实定义在V，且在V内满足(Δ+k²)U_j=0。其边界零值分为：自身Γ_j部分由原Dirichlet条件；外包络的另一壁暴露部分由从E取共同场等值极限；顶点由连续性。只用这些真实极限，不向隐藏壁外借值。

原壁正则性给U_j及梯度在有限包络内有界，其他V边界弧在自身流体内部。故U_j∈H¹(V)，在整个Lipschitz边界上迹零，因而U_j∈H¹_0(V)。等价地可以采用C081距离截断证明，避免任何人工边界正则性先验。对任意φ∈H¹_0(V)，

`∫_V ∇U_j·∇conj(φ)=k²∫_V U_j conj(φ)`。

真实场在非空开V上不恒零。ReU_j、ImU_j实线性无关：若某实线性组合在V零，由自身连通G_j内UCP在全部G_j零；取x=c d+R e，e⊥d，R→∞，二维出射衰减给sin(kc−a)=0对所有c，矛盾。因此完整实Dirichlet本征空间

`E_V(k²)={h∈H¹_0(V;R): ∫∇h·∇φ=k²∫hφ 对所有φ∈H¹_0(V;R)}`

维数至少2。严格嵌套环域同理。这里保留全部本征核；没有非共振、简单谱、有限维输出截断或删除某些本征函数。

## 8. 填充外包络的准确源接口

令U_*=共同U于E，D_*=Ω。U_*在E为实际共同Helmholtz场，在整个∂Ω连续为零，且U_*−p是原出射散射场。Ω为有界LipschitzJordan材料，故这些条件直接实现其声软散射问题；唯一性仅用该外域虚部Green恒等式、二维Rellich和UCP，不需内部非共振。

在每条暴露开弧上，ν_*等于对应原材料法向ν_j，故`q_*=∂ν_*U_*=q_j`。在x∈X，两个原梯度均零，所以弧侧q_*趋于0。q_*为全边界的L²函数，从而给合法H^{-1/2}源。令W_*=U_*于E，0于Ω，则W_*∈H¹_loc且

`(Δ+k²)W_*=q_* δ_{∂Ω}`,

`W_*=p−S_{∂Ω}q_*`,

`F(θ)=−∫_{∂Ω}exp(−ikθ·y)q_*(y)ds_y`。

零值迹保证没有导数delta，Lipschitz分部积分只有完整边界conormal迹，角点零测度不产生额外点源。在任一同时围住原材料和Ω的物理圆上仍满足完整

`(∂r−Λ_out)U_*=(∂r−Λ_out)p`。

D_*通常有重入材料角，故不是原题C∞材料。此接口不能把原题改写成“唯一识别D_*”并声称原D_j相等；它只是从假设同数据对导出的准确中间对象。

## 9. 主范围结论与第一未证箭头

任意原题不同同数据对，经过全几何覆盖后，必为以下两类之一：

- 严格嵌套，两条光滑Jordan壁之间是完整连通环域，实际内障碍场在其上提供两个独立实Dirichlet本征函数。
- 非嵌套相交，单一外包络为有限分段光滑Jordan曲线；对每个j，完整Q_j是有限个单连通LipschitzJordan单元，角均为严格正小于π的有理π角；每个单元承载U_j的两独立实相位及全部共振核。所有隐藏共同流体完整保留。

**第一未证箭头：** 以原先固定的完整平面波源，排除上述严格嵌套环域或非嵌套完整单元上的实际双壁本征场。

单连通材料/单元不蕴涵场非零集单连通；不能删除相位涡点，也不能由二维谱重数≥2得到矛盾。本稿没有完成原题唯一性。

## 10. 复现与证据

读原题完整输入，依次核对 `BOUNDARY_ORDER_AND_TRANSFER.md` 的通用维数边界有限阶证明、`EXPOSED_GEOMETRY_DRAFT.md` 的可达相交局部证明和本稿 §§3–8。全部是精确推导，无浮点证书或测试残差。native theorem search 的真实返回位于 `raw/search_002.json`；返回未命中本定理，未导入任何其检索结论。仅把标准Jordan分离作为基础拓扑输入，并已给出实际使用的单连通性推导。

<!-- END COMPLETE SCOPED DOCUMENT: math/C/ACTIVE_FILLED_CELLS.md -->

<!-- BEGIN COMPLETE SCOPED DOCUMENT: math/C/STREAM_VORTEX_PROPOSITION.md -->
# 平面流函数极值的涡点分类及实际完整单元中的强制涡点

RH_MODE=RETHLAS_ONLY；作者 C；精确局部命题与原题必要条件，非一般唯一性证明，未独立验收。

## 1. 局部命题：陈述与假设

设O⊂R²为连通开域，U=u+iv为O上的复Helmholtz解 `(Δ+k²)U=0`，k>0。假设u,v在任何非空开子域上实线性无关。令

`j=u∇v−v∇u`，`∇Ψ=(−j_2,j_1)`

为任一局部流函数。若Ψ在a∈O有局部极大或极小值，则：

1. U(a)=0，且a为U的孤立零点。
2. 存在m≥1，u与v的最低非零齐次Taylor项均为m阶，且在二维m阶调和齐次空间中线性无关。写x−a=r(cosθ,sinθ)，有

   `u=r^m(A cos mθ+B sin mθ)+O(r^{m+1})`,
   `v=r^m(C cos mθ+D sin mθ)+O(r^{m+1})`,

   其中δ=AD−BC≠0。
3. `Ψ(x)−Ψ(a)=−(δ/2)r^{2m}+O(r^{2m+1})`。若δ>0则为严格局部极大；若δ<0则为严格局部极小。
4. 小正向圆周上的相位指数为 `ind_a(U)=m sign(δ)`。特别是局部极值不可能出现在指数零的退化孤立零点或一条共同零弧上。

“两相首项同阶独立”结论对原u,v成立；证明中使用的行列式1实线性变换只用于消去可能共线首项，并保持j与Ψ。

## 2. 依赖

只用内部Helmholtz解析性、最低非零Taylor项调和、二维齐次调和多项式的显式形式，以及复平面曲线绕数的同伦不变性。§3用解析首项直接证明所需局部极值排除，不另导入强极大值原理。没有假设ΔΨ有固定符号；实际上

`ΔΨ=−2 det(∇u,∇v)`

通常变号。无外部专门定理作为黑箱。native theorem search真实返回保存在raw/search_003.json，未命中此命题且未导入检索结果。

## 3. 非零场处不能出现极值

在U≠0的小圆盘上选局部相位φ，则`j=|U|²∇φ`。因`∇Ψ=Jj`，J为逆时针π/2旋转，故

`div(|U|^{-2}∇Ψ)=div(J∇φ)=0`。

在足够小的圆盘上系数|U|^{-2}为正实解析，且Ψ实解析（其梯度为实解析电流旋转，逐项积分可得解析势）。若Ψ在该点的非常数Taylor项全部为零，则解析性使Ψ局部恒常，于是j=0、∇φ=0，U有常复相位，违反两相独立性。因此存在最低非零非常数齐次项H_l。把它代入上述散度方程，最低阶给`|U(a)|^{-2}ΔH_l=0`；若l=1此式亦自动成立。非零非常数二维齐次调和多项式在单位圆上平均为零并同时取正负值，故Ψ在任意小邻域都取高于和低于Ψ(a)的值，不能极值。于是任何局部极值点必须满足U=0。

此处只在U远离零的小圆盘使用均匀椭圆性；不在含零点的完整单元上假定|U|^{-2}有界。

## 4. 不同首阶必使流函数首项变号

令a=0。取最低出现的非零实相位阶m。必要时作(u,v)↦(v,−u)，它行列式1且保持j。如果两相m阶首项共线，作剪切 `(u,v)↦(u,v−c u)`，仍保持j，消去v的m阶首项。因两相独立，v不恒零，其新的首阶n有限且n>m。

因此如欲排除同阶独立的结论，必落到

`u=r^m P(θ)+O(r^{m+1})`, `v=r^n Q(θ)+O(r^{n+1})`, `n>m≥1`，

其中P是m频非零正弦余弦组合，Q是n频非零组合。首电流为

`j_r=(n−m)r^{m+n−1}P Q`,

`j_θ=r^{m+n−1}(P Q'−Q P')`。

由极坐标关系 `j_r=r^{-1}∂θΨ`, `j_θ=−∂rΨ`，得

`Ψ−Ψ(0)=r^{m+n}H(θ)+O(r^{m+n+1})`,

`H=−(P Q'−Q P')/(m+n)`。

H不是零函数：若是，则首电流也为零，特别是径向首项`(n−m)PQ`恒零，这与P、Q非零的实解析正弦函数相矛盾。

另一方面m≠n的三角正交性给`∫_0^{2π}P Q'=∫_0^{2π}Q P'=0`，所以H的圆平均为0。非零连续H因此同时取正负值。沿对应固定射线令r→0，余项不能改变首项符号，Ψ在0的任意邻域都取高于和低于Ψ(0)的值。因此0不是局部极值。

## 5. 同阶独立给严格涡点

剩余情况是两相首阶均m且P=Acos(mθ)+Bsin(mθ)、Q=Ccos(mθ)+Dsin(mθ)线性无关。故δ=AD−BC≠0，并且

`P Q'−Q P'=mδ`, `j_θ=mδ r^{2m−1}+O(r^{2m})`, `j_r=O(r^{2m})`。

径向积分得

`Ψ−Ψ(0)=−(δ/2)r^{2m}+O(r^{2m+1})`，

首项严格定号，证明极值严格及其类型。

矩阵 `[[A,B],[C,D]]`可逆，故`|P+iQ|`在单位圆上有正下界。U首项因而支配余项，0是孤立零点。小圆上U同伦到r^m(P+iQ)且不穿过0；θ↦(cos(mθ),sin(mθ))绕m圈，实线性可逆矩阵的方向符号为signδ，所以绕数为m signδ。证明完毕。

## 6. 全平面实际流函数及同一边界常数

对原题实际U_j，把j_j在材料内置零。原壁U_j=0使j_j连续到壁且为零；分部积分的法向通量零，所以该零延拓在全平面分布上divj_j=0。闭1形式`−j_{j,2}dx_1+j_{j,1}dx_2`在R²可积为全局C¹流函数Ψ_j（例如先卷积闭形式，在单连通R²积分，再局部极限）。它在连通材料及其闭包上恒常。

在E中两电流相同，归一常数使Ψ_1=Ψ_2于E；连续性也使二者在∂E相等。在ACTIVE_FILLED_CELLS.md非嵌套情形，∂Ω是一条有限分段光滑Jordan曲线，并且在全部边界U_j的连续零延拓均为零，所以∇Ψ_j在该边界零。沿每条弧积分并在有限顶点接合，两个Ψ_j都在整个∂Ω取同一常数c。

每个原材料都有暴露开弧接触∂Ω，故其材料内流函数常数亦为c。因此对Q_j每一个完整单元V，来自原壁或外包络的整个边界均满足Ψ_j=c。

流函数在V不能恒常：否则j_j=0在非空开V；局部选U_j≠0小球可推出常相位，或以电流实解析延拓到自身连通G_j，与远处`j_j·d=k+O(r^{-1/2})`矛盾。

## 7. 每个非嵌套活动单元强制一个孤立涡点

V有界，Ψ_j连续到紧闭包，边界值为c而内部不恒常。因此Ψ_j−c若在一点正，则有内点正最大；否则若在一点负，则有内点负最小。原场在V内部解析且两相独立。将§§1–5局部命题应用于此内点，得到：

**每个非嵌套完整活动单元内，实际U_j至少有一个孤立零点，其两相首调和项同阶独立，且相位指数非零。**

若Ψ_j−c在V兼取正负，还分别得到指数为正的最大涡点及指数为负的最小涡点。不能无额外证明断言每个V必兼有两种符号。

严格嵌套环域的两边流函数常数可以不同。本证明只给一个精确二分：若两常数相同，也强制内点孤立涡点；若不同，边界极值即可承担差异，本证明不强制环域内涡点。材料单连通与流函数单值均不删除绕内壁的相位周期。

## 8. 精确非物理压力测试：矩形双相本征场

此例只检验拟议引理，不是原题反例，不构造同数据障碍对。任取原先固定k>0，令a=k/√5，Q=(0,π/a)²，并置X=ax、Y=ay，

`u=sin X sin(2Y)`, `v=sin(2X) sin Y`, `U=u+iv`。

直接二次微分得`(Δ+k²)u=(Δ+k²)v=0`，且两者在完整∂Q零。Q是单连通Lipschitz Jordan域，角均π/2，u,v为同一Dirichlet本征值的独立实本征函数。内部

`U=2 sin X sin Y (cos Y+i cos X)`，

故只有一个共同零点`(π/(2a),π/(2a))`，其线性首项为`−2aη−2aiξ`，δ=−4a²，指数−1。

电流与流函数可逐项精算：

`j_x=−4a sin³X sin²Y cosY`,

`j_y= 4a sin²X cosX sin³Y`,

`Ψ=−(4/3) sin³X sin³Y`。

于是Ψ全边界零，内部有严格负最小值−4/3，正好位于上述孤立涡点。非零集是去掉该点的开正方形，具有非零相位周期。准确地，

`ΔΨ=−8a²(sin X sin³Y+sin³X sinY)+24a²sin³X sin³Y`。

中心值为8a²>0，取X=Y=t充分小正数则为`−16a²sin⁴t+24a²sin⁶t<0`。故ΔΨ会变号，不能对Ψ使用普通Laplace极大值原理。

该例同时满足有限合理角单连通单元、完整零迹、双相谱核、电流散度零、单值流函数、常数流函数边界与强制涡点。因此仅凭这些必要条件推导唯一性的路线被精确阻断。该U不是系数一平面波加出射散射场的全外域解，未满足原全圆源条件；没有否定原唯一性命题。

## 9. 第一未证箭头与复现

局部命题与上述必要条件均有完整作者证明。一般唯一性仍缺：**证明原先固定平面波与完整出射源不容许这些实际活动单元涡点/双壁场。**

复现：手算§§4–5的极坐标首项，检查§8全部三角导数和唯一零点；再核对§6的真实零迹与E归一。无数值近似、模型共识或物理反例搜索，无全题verifier调用。

<!-- END COMPLETE SCOPED DOCUMENT: math/C/STREAM_VORTEX_PROPOSITION.md -->

<!-- BEGIN COMPLETE SCOPED DOCUMENT: math/A/PROOF_DRAFT_001.md -->
# A 路线完整研究稿：保形局部约束与完整原源之间的缺口

RH_MODE = RETHLAS_ONLY。允许历史：原题、起点、迁移索引；未读取 B/C 稿。本文不是原题完整证明，也不调用整题验证器。任务为 UNIQUENESS_ONLY；下述构造只反检验拟议中间引理，未进行指定平面波的物理反例优化。

## 0. 本稿准确结果与第一未证箭头

本文给出两项精确方法反检验：

- **A1：非恒定保形系数反检验。** 在真正来自完整外域单叶图的非恒定 \(n=|f'|^2\) 下，可以有双壁 Dirichlet 场、独立两相、无常相正常导数开弧、守恒电流以及正确的原入射相位 \(h=d\cdot f\)。这些局部条件共同成立仍不推出场能接到指定 \(p=e^{ikd\cdot x}\) 的实际外源。
- **A2：全通道非零反检验。** 精确双壁 Bessel 场可在同一物理外圆上具有每个 Fourier 源通道均非零的完整出射源条件；但其入射系数不是指定平面波的系数。故不仅零模非零不够，连所有模态非零都不能代替完整相关源。

第一未证箭头只有一项：

> 对任意一般光滑实际比较几何，利用指定平面波源系数的完整相关性，排除同一实际场的第二条合法零壁。

A1/A2 不声称原题非唯一，不改变原题的输入、几何或量词。普通换元、谱重数及圆盘识别不作为新增唯一性成果。

# lemma A0: 同一物理对象的保形与原源接口

## statement

设 \(f:\Omega_w\to\Omega_x\) 是保向单叶共形图，\(f'\ne0\)，\(U\) 在 \(\Omega_x\) 满足 \((\Delta+k^2)U=0\)，\(d\in S^1\) 固定。令
\[
v=U\circ f,\qquad h=d\cdot f,\qquad t=d^\perp\cdot f,\qquad n=|f'|^2.
\]
取 \(d^\perp=(-d_2,d_1)\)，且 \(J(a,b)=(-b,a)\)。则
\[
\Delta v+k^2nv=0,\quad
\Delta h=\Delta t=0,\quad
\nabla t=J\nabla h,\quad |\nabla h|^2=n,\quad \Delta\log n=0.
\tag{A0.1}
\]
原入射为 \(p_f=e^{ikh}\)。对 \(V=e^{-ikh}v\)，
\[
\operatorname{div}(e^{2ikh}\nabla V)=0.
\tag{A0.2}
\]
若 \(\gamma=f^{-1}(\Gamma)\)，并匹配两侧法向，则
\[
\partial_{\nu_w}v=|f'|(\partial_{\nu_x}U)\circ f,\qquad
(\partial_{\nu_x}U)\,ds_x=(\partial_{\nu_w}v)\,ds_w.
\tag{A0.3}
\]
最后一式指积分配对后的换元等式，而非把两条不同曲线上的密度直接等同。

对同一物理测量圆 \(C_R(o)\)，令 \(\gamma_R=f^{-1}(C_R(o))\)，\(T_fa=a\circ f\)、\(\lambda=|f'|\)，
\[
\Lambda_f=M_\lambda T_f\Lambda_{\rm out}T_f^{-1}.
\]
则完整实际源条件准确变为
\[
(\partial_{\nu_w}-\Lambda_f)v
 =\lambda\{(\partial_r-\Lambda_{\rm out})p\}\circ f
 \quad\text{on }\gamma_R.
\tag{A0.4}
\]
一般 \(\gamma_R\) 不是参数圆。

## hypotheses and dependencies

仅使用链式法则、Cauchy–Riemann 方程和原题给定物理外圆源条件。光滑曲线公式可按 \(H^{1/2}\)–\(H^{-1/2}\) 对偶解释。本文不把粗糙相交比较域自动当成光滑环域。

## proof

写 \(Df=\lambda Q\)，其中 \(Q\) 为旋转矩阵。二维链式法则给
\(\Delta_w(U\circ f)=\lambda^2(\Delta_xU)\circ f\)。实虚坐标的 Cauchy–Riemann 关系给出 \(h,t\) 的各式。因为 \(f'\) 无零，其局部全纯对数实部为 \(\log|f'|\)，故 \(\log n\) 调和；不需要先假设全局单值 \(\log f'\)。

代入 \(v=e^{ikh}V\)，利用 \(\Delta h=0\)、\(|\nabla h|^2=n\)，得到
\[
\Delta V+2ik\nabla h\cdot\nabla V=0,
\]
等价于 (A0.2)。法向与弧长分别按 \(Q\) 与 \(\lambda\) 变换，得到 (A0.3) 和 (A0.4)。

## scope limitations

(A0.2) 的系数 \(e^{2ikh}\) 是复数；任意尺度下没有统一正实部。它不能直接导出最大值原理或正能量排除。全部公式均为等价换元，不是唯一性增量。

# lemma A1: 非圆双壁与非恒定几何系数仍容纳独立两相

## statement

任给预先固定的 \(k>0\)、\(d\in S^1\)，任取整数 \(M\ge3\)、\(\rho>1\) 及实数
\[
0<\varepsilon<\frac1{M-1},
\]
存在 \(L>0\)，使
\[
f(w)=L\bigl(w+\varepsilon w^{-(M-1)}\bigr),\qquad |w|>1,
\tag{A1.1}
\]
是一个完整外域的单叶共形图。其两条参数圆 \(|w|=1,\rho\) 的像是严格嵌套的非圆解析 Jordan 曲线。存在非零复场 \(U\) 于其间的物理环域 \(\Omega\)，满足：

1. \((\Delta+k^2)U=0\)，且 \(U=0\) 于两条完整边界；
2. \(\Re U,\Im U\) 在 \(\Omega\) 上实线性独立；
3. 任一边界非空开弧上，\(q=\partial_\nu U\) 不可能取值于一条固定的实直线 \(e^{i\alpha}\mathbb R\)；
4. 保形系数 \(n=|f'|^2\) 非恒定、正、满足 \(\Delta\log n=0\)，原相位 \(h=d\cdot f\) 与 \(V=e^{-ikh}(U\circ f)\) 满足 A0 的全部局部关系；
5. \(j=\Im(\bar U\nabla U)\) 满足 \(\operatorname{div}j=0\)，且在两壁 \(j=0\)。

然而该 \(U\) 不可能延伸成内壁外域上的指定实际场 \(p+s\)，其中 \(p=e^{ikd\cdot x}\)、\(s=O(|x|^{-1/2})\) 出射。

## hypotheses and dependencies

使用有界光滑域上 \(H^1_0\hookrightarrow L^2\) 紧嵌入、Poincaré 不等式和 Dirichlet 弱解的光滑边界正则性；仅用它们在一个显式解析环域上的标准形式。下面直接给出变分构造，不引用某篇论文的谱重数结论。边界 Cauchy 唯一性以零延拓及常系数 Helmholtz 唯一延拓证明。

## proof

### 1. 完整外域的单叶性

记 \(N=M-1\)、\(f_0(w)=w+\varepsilon w^{-N}\)。若 \(|w|,|z|\ge1\)，则
\[
|w^{-N}-z^{-N}|
\le N|w-z|.
\]
这由差幂分解直接得到，故
\[
|f_0(w)-f_0(z)|\ge(1-N\varepsilon)|w-z|>0
\quad(w\ne z).
\tag{A1.2}
\]
同时
\[
f_0'(w)=1-N\varepsilon w^{-M}\ne0.
\]
\(f_0\) 在闭外域单射且在无穷远正规，故其像为 \(f_0(S^1)\) 的完整无界外部。两条圆的像均是解析 Jordan 曲线，且由单叶性严格嵌套。

设 \(\omega=e^{2\pi i/M}\)。有 \(f_0(\omega w)=\omega f_0(w)\)。两条曲线有 \(M\) 重旋转对称。其半径平方
\[
|f_0(re^{i\theta})|^2
 =r^2+\varepsilon^2r^{-2N}
  +2\varepsilon r^{1-N}\cos(M\theta)
\]
非恒定。若这条曲线是圆，\(M\ge3\) 的旋转对称迫使圆心为零，从而半径恒定，矛盾。

### 2. 不删去重谱的精确本征场

在固定参数环域 \(A=\{1<|w|<\rho\}\) 上，令 \(n_0=|f_0'|^2\)。其上下界为正，且 \(n_0(\omega w)=n_0(w)\)。考虑闭复线性子空间
\[
X=\{v\in H^1_0(A;\mathbb C):v(\omega w)=\omega v(w)\}.
\]
它非零，例如 \(v(re^{i\theta})=\eta(r)e^{i\theta}\)，其中 \(\eta\in C^\infty_c((1,\rho))\) 非零。最小化
\[
\lambda=\inf_{v\in X\setminus\{0\}}
 \frac{\int_A|\nabla v|^2}{\int_A n_0|v|^2}.
\tag{A1.3}
\]
Poincaré 不等式给 \(\lambda>0\)。归一化极小序列、弱紧性与紧嵌入给出非零极小元 \(v\in X\)。其 Euler 方程先对 \(X\) 内测试成立。算子和权重均与旋转交换；把任意测试函数投影到上述 character 子空间，其余 character 与 \(v\) 的梯度型及质量型均正交。因此
\[
-\Delta v=\lambda n_0v
\tag{A1.4}
\]
对全部 \(H^1_0(A)\) 测试成立。标准椭圆正则性给 \(v\) 光滑至两壁。

取 \(L=\sqrt\lambda/k\)，并以 (A1.1) 定义 \(f\)。于是 \(n=L^2n_0\) 且
\[
\Delta v+k^2nv=0.
\]
令 \(U=v\circ f^{-1}\)，即得到物理 Helmholtz 双壁场。

### 3. 两相独立与正常导数没有常相开弧

\(U(\omega x)=\omega U(x)\)。若两相实线性相关，则存在 \(\alpha\) 使 \(e^{-i\alpha}U\) 为实函数。取 \(U(x)\ne0\) 的一点，因为 \(\omega\notin\mathbb R\)，旋转后的值不可能仍在该实直线上，矛盾。

若某开壁弧上 \(q\in e^{i\alpha}\mathbb R\)，则
\(a=\Im(e^{-i\alpha}U)\) 在此弧有零 Dirichlet 与零 Neumann 迹。在一个小球内沿该光滑弧把 \(a\) 延零到另一侧，分布 \((\Delta+k^2)a=0\)，因为值和法向跳项均为零。常系数椭圆解在球内解析，且在延零的一侧为零，所以局部恒零；唯一延拓给 \(a=0\) 于整个连通环域，违反两相独立。因此第 3 项成立。

电流散度计算为
\[
\operatorname{div}\Im(\bar U\nabla U)
 =\Im(|\nabla U|^2+\bar U\Delta U)=0.
\]
在零壁 \(U=0\) 时 \(j=0\)。A0 已给第 4 项。

### 4. 指定源的精确不相容

反设存在上述实际外域延伸 \(\widetilde U=p+s\)。内壁及其完整外域均旋转不变。函数
\[
\widetilde U(\omega x)-\omega\widetilde U(x)
\]
在外域满足 Helmholtz 方程，并在环域 \(\Omega\) 恒零，故由唯一延拓在完整外域恒零。因此
\[
e^{ikd\cdot(\omega x)}-\omega e^{ikd\cdot x}
 =\omega s(x)-s(\omega x)=O(|x|^{-1/2}).
\tag{A1.5}
\]
令 \(R\) 表示旋转 \(\omega\)。取单位向量 \(\theta\) 使
\((R^Td-d)\cdot\theta=0\)。沿 \(x=r\theta\)，(A1.5) 左侧模长恒为 \(|1-\omega|>0\)，右侧趋零，矛盾。

## scope limitations

这是一个**局部条件不足**的精确反配置。构造的 \(q\) 是该壳场自身的正常导数，不能冒充指定平面波实际障碍解的 \(q_D\)。没有给出不同障碍对同一指定 \(p\) 的相同远场。旋转性只用于构造反检验，不被加入原题。

# lemma A2: 每个物理源通道非零仍不能取代指定平面波源

## statement

任给 \(k>0\)，存在严格嵌套的圆形双壁及其间一个独立两相的精确 Helmholtz 场 \(U\)，该场延伸到内壁的完整外域，并可写作
\[
U=h+s,\qquad s\text{ 出射},
\]
其中 \(h\) 是一个显式整个 Helmholtz 解。相对某个固定物理外圆 \(C_R(0)\)，完整源
\[
g_h=(\partial_r-\Lambda_{\rm out})h
\]
的每个 Fourier 系数均非零。但 \(h\) 不是任意系数严格为一的平面波，且其完整系数与原题源的系数不同。

所以如下拟议替代是错误的：

> 双壁、独立两相、正确出射，加上完整外圆源所有 Fourier 通道均非零，就足以排除双壁。

## hypotheses and dependencies

只用实正参数的整数阶 \(J_m,Y_m,H_m^{(1)}\)，无复径向延拓或支路。标准公式的完整内容如下：

- Bessel 方程：\(z^2y''+zy'+(z^2-m^2)y=0\)。
- \(H_m^{(1)}=J_m+iY_m\)。
- \(J_mY_m'-J_m'Y_m=2/(\pi z)\)，因此 \(H_m^{(1)}(z)\ne0\) 对 \(z>0\) 成立。
- \(J_m(z)=\sum_{\ell\ge0}(-1)^\ell(z/2)^{m+2\ell}/[\ell!(m+\ell)!]\) 对整数 \(m\ge0\)；\(J_{-m}=(-1)^mJ_m\)。
- 对固定整数阶，\(J_m,Y_m\) 在实正无穷远分别为
  \(\sqrt{2/(\pi z)}(\cos\chi+O(z^{-1}))\) 与
  \(\sqrt{2/(\pi z)}(\sin\chi+O(z^{-1}))\)，
  \(\chi=z-m\pi/2-\pi/4\)；\(H_m^{(1)}\) 为相应出射组合。
- Jacobi–Anger：
  \(e^{ikr\cos(\theta-\alpha)}
  =\sum_{n\in\mathbb Z}i^nJ_n(kr)e^{in(\theta-\alpha)}\)。

来源：NIST DLMF，paper_id = NIST-DLMF-Ch10，theorem_id = 10.2.1, 10.2.2, 10.4.1, 10.4.3, 10.5.2, 10.12.1–10.12.3, 10.17.3–10.17.5；arXiv id 不适用。链接：
https://dlmf.nist.gov/10.2
https://dlmf.nist.gov/10.4
https://dlmf.nist.gov/10.5
https://dlmf.nist.gov/10.12
https://dlmf.nist.gov/10.17

以下推导给出所需加法关系，不把 Graf 加法定理当黑箱。所有使用均限于真实物理平面、固定整数阶、正半径。

## proof

### 1. 精确双壁场

固定整数 \(m\ge1\)，取 \(a=1/(2k)\)。令
\[
B(r)=Y_m(ka)J_m(kr)-J_m(ka)Y_m(kr).
\tag{A2.1}
\]
则 \(B(a)=0\)，且 Wronskian 给
\[
B'(a)=-\frac2{\pi a}\ne0.
\]
大参数渐近表明 \(B(r)\) 持续振荡，故有某个 \(b>a\) 满足 \(B(b)=0\)。可定义 \(b\) 为 \(a\) 之后的第一个零点；它由精确函数定义，无需数值根搜索。Bessel ODE 唯一性表明每个正零点均为简单零点。

取中心 \(c=\sigma(\cos\beta,\sin\beta)\)，满足 \(0<k\sigma<1\)。对
\(x=c+r(\cos\vartheta,\sin\vartheta)\)，定义
\[
h(x)=J_m(kr)e^{im\vartheta},
\]
\[
U(x)=\left[J_m(kr)
-\frac{J_m(ka)}{H_m^{(1)}(ka)}H_m^{(1)}(kr)\right]e^{im\vartheta}
=\frac{iB(r)}{H_m^{(1)}(ka)}e^{im\vartheta}.
\tag{A2.2}
\]
\(h\) 是整个 Helmholtz 解；右侧的散射差是显式出射柱面波。\(U=0\) 于 \(r=a,b\)，并在 \(r>a\) 满足 Helmholtz 方程。两相在环域中独立；两壁正常导数是非零常数乘 \(e^{im\vartheta}\)，因此处处非零且没有常相开弧。没有任何内部共振被删除。

其电流为
\[
j=\frac{m|B(r)|^2}{|H_m^{(1)}(ka)|^2r}\,e_\vartheta,
\tag{A2.3}
\]
在两壁为零，且散度为零。这里 \(|B|^2=B^2\)，因为 \(B\) 在真实半径上为实。

### 2. 相对同一个物理圆的全部系数

以 \(x=r_0(\cos\theta,\sin\theta)\) 表示关于测量圆圆心零的坐标。由 Jacobi–Anger，先有
\[
h(x)=\frac{i^{-m}}{2\pi}
 \int_0^{2\pi}e^{ik\theta(\alpha)\cdot x}
 e^{im\alpha}e^{-ik\theta(\alpha)\cdot c}\,d\alpha.
\tag{A2.4}
\]
展开关于 \(r_0,\theta\) 的平面波并逐项积分，得到
\[
h(r_0,\theta)
=\sum_{n\in\mathbb Z}a_nJ_n(kr_0)e^{in\theta},
\qquad
a_n=J_{n-m}(k\sigma)e^{-i(n-m)\beta}.
\tag{A2.5}
\]
在每个紧 \(r_0\) 区间，上述级数可由 Bessel 幂级数的阶乘界验证绝对局部一致收敛；因此逐项积分、求导合法。

对 \(t=k\sigma\in(0,1)\) 和任意整数 \(\ell\ge0\)，交错级数项绝对值严格递减，所以
\[
J_\ell(t)\ge
\frac{(t/2)^\ell}{\ell!}
\left(1-\frac{t^2}{4(\ell+1)}\right)>0.
\tag{A2.6}
\]
负整数阶由 \(J_{-\ell}=(-1)^\ell J_\ell\) 处理。因此每个 \(a_n\ne0\)。

取任意 \(R>|c|+b\)，原题物理 DtN 的第 \(n\) 个符号为
\[
\lambda_n(R)=k\frac{H_n^{(1)\prime}(kR)}{H_n^{(1)}(kR)}.
\]
由 Wronskian，
\[
[g_h]_n
=a_n\{kJ_n'(kR)-\lambda_n(R)J_n(kR)\}
=-\frac{2i\,a_n}{\pi R H_n^{(1)}(kR)}\ne0.
\tag{A2.7}
\]
这是同一物理外圆上的精确完整源，且 \(U-h\) 出射，故
\((\partial_r-\Lambda_{\rm out})U=g_h\) 也成立。

### 3. 与指定平面波的完整相关性严格区别

若 \(d=(\cos\alpha_d,\sin\alpha_d)\)，原题系数严格为一的平面波关于同一圆心有
\[
p(r_0,\theta)
=\sum_{n\in\mathbb Z} i^ne^{-in\alpha_d}J_n(kr_0)e^{in\theta},
\]
所以
\[
[g_p]_n=-\frac{2i\,i^ne^{-in\alpha_d}}
 {\pi R H_n^{(1)}(kR)}.
\tag{A2.8}
\]
其除去固定 DtN 因子后的系数模长恒为 1。相反，(A2.5) 的 \(|a_n|\to0\) 当 \(|n|\to\infty\)，且有阶乘衰减。故 \(h\) 不可能是指定 \(p\)，甚至不可能是任意非零常数倍的单平面波。

因此 A2.7 的“每个通道非零”远弱于 A2.8 的完整相关性。非零通道数量、零模、一般源的存在或“已经保留出射”均不能完成原题所需排除。

## scope limitations

该构造只反检验把实际源简化为非零条件的过强引理。它明确不满足原题的固定单位平面波输入；因此不是原题反例。没有对原题障碍进行参数匹配或远场优化。

# proposition A3: 圆环高角模态的准确边界

## statement

若一个场在关于同一中心的圆环 \(a<r<b\) 中满足 \((\Delta+k^2)U=0\) 和两圆零迹，则其每个 Fourier 模态满足
\[
U_n=0\quad\text{当 } |n|\ge kb.
\tag{A3.1}
\]
因此一个在整个内圆外域满足指定平面波加出射的实际场不可能同时在一个同心外圆为零。

## proof

每个径向系数满足
\[
-(rU_n')'+\frac{n^2}{r}U_n=k^2rU_n,\qquad U_n(a)=U_n(b)=0.
\]
乘 \(\overline{U_n}\) 积分，得到
\[
\int_a^b r|U_n'|^2\,dr+
\int_a^b\left(\frac{n^2}{r}-k^2r\right)|U_n|^2\,dr=0.
\]
若 \(|n|\ge kb\)，两项非负，第一项使 \(U_n\) 为常数，边界值迫使零。该模态由径向 ODE 唯一性在整个内圆外域为零。故外圆完整源的对应模态为零，而固定平面波的 (A2.8) 对每个 \(n\) 非零，矛盾。

## scope limitations

这是精确源机制在完全可分离圆环上的校准，不是一般环域定理，也不计新的圆盘识别结论。一般 \(n(r,\theta)\) 的角模态相互耦合，以上逐模非负能量恒等式不再闭合。A1 已说明“几何系数是 log-harmonic”本身不恢复此闭合。

## 研究路径和失败位置

| 路径 | 直接可证部分 | 第一失败/未证行 |
|---|---|---|
| 保形系数 + 两相 + 电流排除 | A0 的准确换元与源配对 | 从这些局部关系推出不能有双壁；A1 精确反驳此局部版本 |
| 只保留非零原源通道 | A2.7 可以每个通道都非零 | 将全通道非零提升为固定平面波系数相关性；A2 精确反驳 |
| 圆环高模态源冲突 | A3 全链成立 | 对一般非恒定角向 \(n\) 继续逐模闭合；未证且不能删去模态耦合 |
| 原始一般 CB2D | 原题量词完整保留 | 尚无把完整指定源相关性接入任意比较几何的普遍排除 |

## 几何覆盖

本文反检验取严格嵌套、无交点的合法光滑 Jordan 双壁，所以已经足以阻止仅用局部约束的全几何证明。本文不声称把相交、切触、共享开弧、无限交点或隐藏共同流体化成光滑环域。一般同数据仅在共同无界流体 \(E\) 给同场的限制完整保留。

## 复现

A0、A1、A2、A3 均为符号或变分证明，无数值证书。A1 可固定 \(M=3,\rho=2,\varepsilon=1/4\)，在 character 空间精确定义 \(\lambda\)，再取 \(L=\sqrt\lambda/k\)。A2 可固定 \(m=1,a=1/(2k),k|c|=1/3\)，\(b\) 定义为 (A2.1) 的下一精确零点。无需有限 Fourier 截断或求根优化。

原始工具结果保存在本目录的 search_arxiv_*.json、search_web_*.json。主源索引只作定位，未以历史接受标签作为数学前提。


<!-- END COMPLETE SCOPED DOCUMENT: math/A/PROOF_DRAFT_001.md -->

<!-- BEGIN COMPLETE SCOPED DOCUMENT: math/A/ANGULAR_COMMUTATOR.md -->
# A4：角向生成本征函数策略的精确边界

RH_MODE=RETHLAS_ONLY。本文为 A 路线局部方法审计，依赖 PROOF_DRAFT_001.md 的记号；不是 CB2D 完整证明。

## statement

设 \(f:\{|w|>1\}\to G\) 为保向单叶共形图，光滑至 \(|w|=1\)，
\[
f(w)=aw+b+O(w^{-1}),\qquad a>0,
\]
且 \(n=|f'|^2\)。在 \(A_\rho=\{1<|w|<\rho\}\) 上，设非零 \(v\in C^\infty(\overline{A_\rho})\) 满足
\[
(\Delta+k^2n)v=0,\qquad v|_{\partial A_\rho}=0.
\]
令 \(D=\partial_\theta\)。则：

1. \(Dv\) 仍有零 Dirichlet 迹，但
   \[
   (-\Delta-k^2n)Dv=k^2 n_\theta v.
   \tag{A4.1}
   \]
2. 若 \(z\) 为同一 Dirichlet 核内的任意函数，则
   \[
   \int_{A_\rho} n_\theta\,v\bar z\,dw=0.
   \tag{A4.2}
   \]
3. 若对这一个非零 \(v\)，\(Dv\) 也满足无强迫的同一本征方程，则 \(f(w)=aw+b\)；反之仿射 \(f\) 时角向求导确实保持核。

## hypotheses and dependencies

只用求导、Green 恒等式、\(\log|f'|^2\) 调和、调和唯一延拓及全纯函数开映射定理。所有边界为参数圆，因此 \(Dv\) 的零迹合法；一般相交比较域不满足这一前提。

## proof

\(D\) 与平面 \(\Delta\) 交换。对 \((-\Delta-k^2n)v=0\) 求 \(D\)，即得 (A4.1)。因参数圆上 \(v=0\)，其切向导数 \(Dv=0\)。对同核 \(z\) 使用两次分部积分：
\[
k^2\int n_\theta v\bar z
=\langle(-\Delta-k^2n)Dv,z\rangle
=\langle Dv,(-\Delta-k^2n)z\rangle=0.
\]
这证明 (A4.2)，但不提供符号。

若 \(Dv\) 在核内，则 \(n_\theta v=0\)。\(v\) 在内域为实解析，因为此处 \(n\) 实解析且来自解析坐标；等价地 \(U=v\circ f^{-1}\) 满足常系数 Helmholtz 方程。非零解的零集没有内点。因此 \(n_\theta=0\) 于稠密开集，并由连续性在整个 \(A_\rho\) 为零。

故 \(h=\log n\) 在环域上径向且调和：
\[
h=A\log|w|+B.
\]
函数 \(h-A\log|w|-B\) 在完整外域调和，且在开环域为零，唯一延拓给其在完整外域为零。由 \(n(w)\to a^2\) 当 \(w\to\infty\)，必须 \(A=0,B=\log a^2\)。于是 \(|f'|\equiv a\)；全纯开映射定理迫使 \(f'\) 常数。无穷远正规化给 \(f'=a\)，所以 \(f=aw+b\)。反向直接成立。

## scope limitations

(A4.2) 对任何平滑正权重都成立，不是特殊保形几何的新唯一性条件。对每个固定半径，\(n_\theta\) 的角平均为零；若不恒零，便变号。因此不能由 (A4.2) 和 \(n>0\) 得出 \(v=0\)。

此结果精确阻止如下推广：把圆环双壁场反复角向求导，制造无限维本征空间，再与指定平面波的无限角模态冲突。除仿射图外，第一阶求导已经离开同一本征核，强迫项不得删除。

第一未证箭头仍为：用固定原源的完整相关性，在保留这些强迫/耦合项时排除任意第二条实际零壁。

## reproduction

对任意非仿射显式外图 \(f(w)=L(w+\varepsilon w^{-(M-1)})\) 直接求 \(n_\theta\)，即可看到非零强迫项。A1 的 character 本征场自动满足 (A4.2)，故这一正交性与双壁非零场相容。无需数值计算。


<!-- END COMPLETE SCOPED DOCUMENT: math/A/ANGULAR_COMMUTATOR.md -->

<!-- BEGIN COMPLETE SCOPED DOCUMENT: math/B/RADIAL_MONODROMY_BOUNDARY_001.md -->
# B: a universal planar obstruction to the 3D radial product domain

RH_MODE=RETHLAS_ONLY. Scoped author candidate. This is a continuation-method boundary, not a counterexample to inverse uniqueness.

## Statement and hypotheses

Let D be any nonempty bounded smooth sound-soft obstacle in the original planar class, with connected physical exterior, and let U=p+s be its actual field for the original fixed unit-amplitude p(x)=exp(ikd·x), k>0. Fix any center c∈R². For any R₀>0 and any angular annulus A_ρ={ρ^{-1}<|ζ|<ρ}, ρ>1, there is no single-valued holomorphic function H on

    {|r|>R₀} × A_ρ

which agrees, for every sufficiently large positive real r and every ζ=e^{iθ}, with

    U(c+r(cosθ,sinθ)).

Consequently no continuation on (C\K)×A_ρ with K compact can have this agreement. This includes a punctured radial plane and a compact radial segment cut. The statement concerns the actual *total* field and does not use a second incident field.

## Dependencies and exact special-function identity

The actual outgoing radial Fourier coefficients outside an enclosing physical circle satisfy

    s_n(r)=a_n H_{|n|}^{(1)}(kr),       n∈Z, r>R,

with all n retained. This follows by integrating the polar Helmholtz equation against e^{-inθ}, solving the resulting Bessel ODE, and excluding the incoming H^{(2)} solution by the stipulated radiation condition. No assertion about complex convergence of the entire angular series is required: the argument below treats each Fourier coefficient separately.

For each integer n≥0, continuation once counterclockwise around zero gives

    J_n(ze^{2πi})=J_n(z),
    Y_n(ze^{2πi})=Y_n(z)+4iJ_n(z),
    H_n^{(1)}(ze^{2πi})=H_n^{(1)}(z)-4J_n(z).       (M1)

Exact source: NIST DLMF §10.11, equations 10.11.1 and 10.11.6, together with H^{(1)}=J+iY. URL https://dlmf.nist.gov/10.11.E6 ; paper_id=NIST-DLMF-Ch10; theorem_id=10.11.1,10.11.6; arXiv_id=not applicable. The formula refers to analytic continuation, not to evaluating a principal branch at two numerically equal complex arguments.

Proof of the needed identity from the standard defining formulas: for nonintegral ν,

    Y_ν(z)=[cos(πν)J_ν(z)-J_{-ν}(z)]/sin(πν),
    J_ν(ze^{2πi})=e^{2πiν}J_ν(z).

Substitution gives

    Y_ν(ze^{2πi})=e^{-2πiν}Y_ν(z)
                    +2i sin(2πν)cot(πν)J_ν(z).

Taking ν→n yields (M1), since sin(2πν)cot(πν)→2. The first identity also follows from the entire integer-order power series. DLMF §10.8.1 independently displays the logarithmic term (2/π)log(z/2)J_n(z), with all remaining terms single-valued; a 2π increment of argument gives the same 4iJ_n jump. Definitions and their exact assumptions have been checked in the primary source, and raw retrieval is saved beside this file.

## Proof of the obstruction

Assume H exists. Its Laurent coefficient in the independent angular variable,

    h_n(r)=(1/(2πi))∮_{|ζ|=1} H(r,ζ) ζ^{-n-1}dζ,

is a single-valued holomorphic function of r on |r|>R₀. Holomorphy follows from local uniformity on the fixed compact ζ contour. Define the entire radial incident coefficient

    P_n(r)=(1/(2π))∫₀^{2π} exp(ikd·[c+r(cosθ,sinθ)]) e^{-inθ}dθ.

For real r>R, with R sufficiently large to contain the original obstacle and exceed R₀,

    h_n(r)-P_n(r)=a_n H_{|n|}^{(1)}(kr).                 (M2)

The left-hand side is single-valued on the entire annulus |r|>R₀. Identity on a positive real interval identifies its holomorphic germ with the outgoing Hankel germ in (M2). Continuing that germ around a sufficiently large counterclockwise circle remains within |r|>R₀. By (M1), its change on returning is

    -4a_n J_{|n|}(kr).

Single-valuedness forces this holomorphic germ to be zero. The integer-order J function is not identically zero, so a_n=0. This holds for every n. Fourier completeness gives s=0 on every sufficiently large real circle and throughout the far exterior; interior continuation on connected G_D gives s=0 in all of G_D. The whole sound-soft trace would then require p=0 on Γ_D, impossible because |p|=1 at every real point. Contradiction.

This uses no actual field inside D, no analytic-boundary assumption, no modal truncation and no smallness or nonresonance condition. It applies even to a disk and even when the radial center is chosen inside the obstacle.

## Two independent variables and reflection

In complexified Cartesian coordinates Z=x₁+ix₂ and W=x₁−ix₂, the pullback is

    Z=c₁+ic₂+rζ,    W=c₁−ic₂+rζ^{-1}.

The variables r and ζ here are independent complex variables. On the physical slice r>0 and |ζ|=1 one has W=overline(Z). The argument never treats the physical U(Z,overline(Z)) as a holomorphic function of Z alone.

For the full reflected physical phase, H^{(2)} has the opposite monodromy, H_n^{(2)}(ze^{2πi})=H_n^{(2)}(z)+4J_n(z). Thus reflection does not remove the monodromy of each actual continuation. Forming a product of selected amplitudes cannot supply a single-valued field that has already been shown not to exist.

## Scope and first unsupported implication

C138/C139's abstract compact complex-curve lemma is dimension-independent as an assertion about a closed analytic curve with the printed bounds. Its application to the 3D sphere uses a single-valued holomorphic field on a punctured radial product. That field-domain hypothesis fails for the planar physical field already on a complex outer radial annulus. C142's 3D compact-segment product likewise cannot be transferred unchanged.

A logarithmic radial cover or a cut extending to infinity may support legal continuations. The present theorem does not exclude them. On the logarithmic cover, a sequence can escape through infinitely many deck sheets while its projected |r| remains bounded; the compactness in the old disk-comparison proof is therefore not supplied by a bound on |r| alone. On an unbounded cut domain, additional cut ends remain and require new boundary estimates. These are missing hypotheses, not assertions that every possible replacement method fails.

The first unsupported arrow is: a legal planar continuation domain with all sheet/cut endpoints controlled supplies the global closed common-zero curve and growth estimates needed for a rigidity argument. No such arrow is proved here, and inverse uniqueness is not decided.

## Reproduction

Check each real Fourier coefficient by the radial ODE and radiation, compute the integer Hankel monodromy from the two defining formulas above, and apply the fixed-contour identity theorem. A finite number of Fourier modes does not prove the result; the argument quantifies over every n. No numerical script is needed.

<!-- END COMPLETE SCOPED DOCUMENT: math/B/RADIAL_MONODROMY_BOUNDARY_001.md -->

<!-- BEGIN COMPLETE SCOPED DOCUMENT: math/B/MONODROMY_SOURCE_PAIRING_001.md -->
# B supplement: exact monodromy defect paid by the original source

RH_MODE=RETHLAS_ONLY. Scoped author calculation. This supplements RADIAL_MONODROMY_BOUNDARY_001.md; it does not assume an additional physical illumination.

## Statement, hypotheses and dependencies

Use exactly the original planar normalization

    Φ_k(x,y)=(i/4)H₀^(1)(k|x-y|),
    U=p-Sq,  F(θ)=-∫Γ e^{-ikθ·y}q(y)ds_y,

where q=∂νU is the actual normal trace of a nonempty original sound-soft obstacle, not a freely chosen source. Define the mathematical entire Helmholtz test field

    H_F(x)=(1/(2π))∫_{S¹}F(θ)e^{ikθ·x}dθ.

Then the actual total-field germ, continued once counterclockwise around a sufficiently large complex radial circle about any real center, has additive monodromy

    M(x)=-iH_F(x).                                           (S1)

Moreover,

    ∫Γ q(y) overline(H_F(y))ds_y
        =-||F||²_{L²(S¹)}/(2π) < 0.                         (S2)

In particular M cannot vanish on the whole original wall Γ. This asserts no pointwise sign of a field or current. It uses a bilinear source identity followed by the displayed complex-conjugate pairing only.

Dependencies: the original source interface, whose trace pairing is legitimate in H^{-1/2}(Γ)–H^{1/2}(Γ) and smooth here; the integer-Hankel monodromy proved in RADIAL_MONODROMY_BOUNDARY_001.md; the elementary plane-wave average J₀(k|x-y|)=(1/(2π))∫_{S¹}e^{ikθ·(x-y)}dθ. For complex x, the Bessel expression means its even entire power series in (x-y)·(x-y), without a choice of square root.

## Proof of the actual monodromy formula

Fix a real center c and complex polar direction ω(ζ)=((ζ+ζ^{-1})/2,(ζ-ζ^{-1})/(2i)) with ζ in any fixed compact angular annulus. For every physical source point y∈Γ put v=y-c. At sufficiently large |r|, uniformly in ζ and y,

    ρ_y(r)=r h_y(r),
    h_y(r)=sqrt(1-2ω·v/r+|v|²/r²),     h_y(∞)=1.

The square root is fixed by its convergent power series near 1. Shrink the inverse-radius disk so that |h_y-1|<1/2. Then h_y is single-valued, nonzero and has zero winding along any sufficiently large r circle; ρ_y has winding one. For physical r>0 and real unit ω, ρ_y is the positive physical distance. This gives a legal continuation of the *far exterior* layer germ along the radial loop, on the logarithmic cover. All source points use the same loop; uniform separation and smoothness justify the source pairing throughout.

Hankel monodromy changes Φ=(i/4)H₀^(1)(kρ_y) by -iJ₀(kρ_y). Since U=p-Sq and p is entire, its change is

    M(x)=i∫Γ J₀(k|x-y|)q(y)ds_y.

The circular plane-wave average and the original far-field source identity give

    H_F(x)=-∫Γ J₀(k|x-y|)q(y)ds_y.

This proves (S1). It also shows that the monodromy defect, expressed as an entire function of the physical Cartesian argument, is independent of the chosen radial center. No continuation through the original material wall was used: the loop starts in the far exterior germ and stays in a region of uniformly nonsingular complex source distances.

## Proof of the nonzero pairing

On real y,

    overline(H_F(y))=(1/(2π))∫_{S¹}overline(F(θ))e^{-ikθ·y}dθ.

Fubini, or bounded trace duality, then gives

    ∫Γ q overline(H_F)
      =(1/(2π))∫_{S¹}overline(F(θ))
                     [∫Γ q(y)e^{-ikθ·y}ds_y]dθ
      =-(1/(2π))∫_{S¹}|F(θ)|²dθ.

The far field is nonzero: otherwise Rellich gives s=0 in the far region, connected-exterior continuation gives s=0 on G_D, and the original whole wall condition requires p=0 on Γ despite |p|=1. This proves strict negativity in (S2). Multiplying by the constant in (S1) gives ∫Γ q overline(M)=-i||F||²/(2π), also nonzero.

## Exact conditional consumer and first missing arrow

If a future argument establishes that the *entire original real wall's* zero germ analytically continues around the specified radial deck transformation and returns to zero at every original wall point, then U and its continued branch both vanish there, forcing M|Γ=0 and contradicting (S2). This conditional implication is exact.

The missing premise is that global wall/zero-germ continuation and return. The existence of local analytic exposed arcs, equality in the common unbounded exterior, and finite actual normal zeros do not supply it. A closed physical Jordan wall is not automatically a loop of the radial complexification, and a local common complex zero curve is not automatically invariant under the radial deck transformation. This is the first open arrow; the calculation is not a completed uniqueness proof.

## Reproduction and scope

Replay the uniform square-root branch, one Hankel winding, and the two source integrals. Every angular mode is retained through the full L²(S¹) norm. There is no computation, numerical approximation, changed input, independent proof verification or formalization in this supplement.

<!-- END COMPLETE SCOPED DOCUMENT: math/B/MONODROMY_SOURCE_PAIRING_001.md -->

<!-- BEGIN COMPLETE SCOPED DOCUMENT: math/ROOT_FULL_SOURCE_RADIATION_001.md -->
# 二维完整原源的平移—旋转辐射矩阵严格性

RH_MODE=RETHLAS_ONLY。本轮 main 的完整二维推导；作者候选，尚未独立审查。它不是原题唯一性，也不是新的物理照射。此证明明确复用 Pharos07 round29 的真实流/常模刚性方法，重算二维归一化并说明三维轴向例外为何消失；不主张方法首次性。

## 依赖、来源和读取范围

使用原题完整光滑 Jordan 材料、k>0、d∈S¹、单位 p、全壁零迹和散射 s 出射。仅需光滑边界正则性、常系数 Helmholtz 内部解析性、二维 Rellich、实光滑流的局部流盒及 Green 恒等式。内部解析性可由 e^{kt}u 的调和 lift 得到。

来源：paper_id=local-Pharos07-round29，theorem_id=CANDIDATE_STATEMENT parts1–3 / CANDIDATE_PROOF §§2,3,6，arXiv_id=不适用。固定 ref `5f0e89538c7a122313d9833c7f8205aebd800af6`，完整路径 `research/PHAROS_CB_STAGE07/20261012T174825Z_progress_20261012T190546Z/stage/results/max/round29/CANDIDATE_PROOF.md`，SHA256 `83501890d4401a76a7e02fd3e7b319c1eb2832ec3742c2437e725c301a59c387`。原陈述全文及上述完整证明节已读。原三维结论的准确相关范围是：任意实际声软场的平移—轴旋转辐射 Gram 矩阵退化，当且仅当入射平行旋转轴且完整材料轴旋转不变；其它情形正定。此处不引用其三维常数或局部圆领圈结论。以下从头证明二维结论，因此不以其历史 accepted 标签为前提。

## 引理：出射场不能在开集上具有非零常模

设非零出射 Helmholtz 场 s 在连通外域 G 上满足 |s|=C>0 于某开集。取其中小球，写 s=C e^{iφ}，φ 实光滑。由 PDE 得 Δφ=0、|∇φ|²=k²。逐项微分给 Δ|∇φ|²=2|Hess φ|²，所以 Hess φ=0，s 在小球为单位波矢长度 k 的平面波乘常数。解析延拓将它传播到整个 G，矛盾于二维 s=O(r^(-1/2))。故不存在该开集。此引理不要求穿壁延拓。

## 主 scoped 陈述

令 J(x₁,x₂)=(-x₂,x₁)，任取实中心 o，定义 K_o=J(x-o)·∇，D_d=ik-d·∇。令 F_o(θ)=e^{ikθ·o}F(θ)，θ=(cos t,sin t)，并置

    w(t)=1-d·θ(t),  A=ik w F_o,  H=∂t F_o,
    γ=1/(8π),  β=1/(4π),
    E_D=γ∫|A|²,  E_K=γ∫|H|²,  Z=γ∫H overline(A).

则对每一原题非空材料及每一中心 o，

    E_D>0, E_K>0,  E_D E_K−|Z|²>0。

等价地，由同一个实际散射场得到的两个出射场 D_d s 和 K_o s 在完整辐射内积下线性无关。全部 Fourier 通道均保留；这不假设任何未知原壁旋转对称。

## 严格性的证明

F≠0，否则二维 Rellich 与连通自身外域给 s=0，原壁 p=0 与 |p|=1 矛盾。F 光滑；w>0 除单个方向，故 E_D>0 且 ∫w|F_o|²>0。

若 Gram 行列式零，Cauchy–Schwarz 等号给 H=ζ A，ζ∈C。对完整圆积分 H overline(F_o)，因周期积分分部，其实部为0。因此

    0=Re[ik ζ ∫w|F_o|²]=−k Im(ζ)∫w|F_o|²,

所以 ζ 实。D_d p=0，D_d 与 Helmholtz 交换；K_o 亦与 Helmholtz 交换。对固定边界层表示微分得到二者出射远场分别为 A,H，二维 Rellich 给

    K_o s=ζ D_d s

于整个自身连通 G。故实仿射 Killing 场 Y=J(x-o)+ζd 满足 Y·∇s=ikζs。

若 Y·ν 在某原壁点非零，流盒定理使一小片原壁沿一个符号的短流进入自身流体并扫出非空开集。沿这些实际流线，s=e^{ikζτ}s|Γ，且 |s|Γ=|−p|=1。ζ 实，故该流体开集上 |s|=1，与前一引理矛盾。因此 Y·ν=0 在整张原壁（不论 q 是否为零）。

原壁上 U=0 使 ∇U=qν。把 K_o s=ζ D_d U 取真实壁迹：

    (K_o·ν)q−K_o p=−ζ(d·ν)q,
    (Y·ν)q=K_o p。

故 K_o p=0 于整 Γ。由于 p≠0，这意味着 d·J(x-o)=0 于整 Γ，亦即完整边界落在一条直线中。这不可能包围非空有界开材料：非零线性函数 d·J(x-o) 在紧闭包的最大最小值均在边界，若边界全零则材料全零，违反开性。矛盾。严格正定已证。

三维可以有入射平行旋转轴而 Kp≡0 的例外；平面非零 d 与平面旋转不容许这一例外。这里的额外严格性来自原单位平面波，而非仅来自抽象 Gram 非负性。

## 二维完整源常数、光学定理与前向费用

为检验归一化，任取在同一 G 上的出射场 v，完整壁迹 f、法向 g，原点远场 F_v。在 Γ 与大物理圆之间用 Green 恒等式，外圈 p 部分由

    F_v(θ)=∫Γ[-ik(θ·ν)f−g]e^(-ikθ·y)ds

等于 −F_v(d)，外圈散射部分由原归一化的系数 e^{iπ/4}/sqrt(8πk) 得

    lim ∫C_R[overline(s)∂r v−v∂r overline(s)]ds
       =i/(4π)∫F_v overline(F)。

因此完整源恒等式为

    ∫Γ f overline(q)ds=F_v(d)−iβ∫F_v overline(F)。

取 v=s，f=−p，使用 F(d)=−∫Γ overline(p)q，得到

    Im F(d)=γ||F||²。

再取 v=e·∇s（e 任意实常向量），f=(e·ν)q−ik(e·d)p，F_v=ik(e·θ)F，逐项代回得到

    Q:=∫Γ ν|q|²ds=−β k∫(d−θ)|F(θ)|²dθ。

定义 Fwd=β k∫w|F_o|²，则 Q·d=−Fwd<0，且

    0<E_D/k<Fwd,
    Fwd−E_D/k=γ k∫[1−(d·θ)²]|F|²>0。

严格性因为实际非零光滑 F 不能只支撑在有限方向。常数 γ、β 是本题二维值，不是三维 k/(16π²)、k/(8π²)。这组光学/力恒等式是标准源复用，不计新发现。

## 为什么尚不排除两件材料

同数据对的 A,H 及上述正定矩阵完全相同。若在两件原壁分别选择两个系数列 c₁,c₂，其导出场差的辐射范数恰为

    γ||(c_D,1−c_D,2)A+(c_K,1−c_K,2)H||²。

由于矩阵正定，此联合形式的核恰为 c₁=c₂ 的完整对角子空间。实际相同数据及同源导数正位于该核内。单件严格性没有删除真实匹配，不可把它变成唯一性矛盾。

类似地，完整前向损失严格为正，但在填充单元上的压力和相位流配对还须独立估计；同一 Green 恒等式的重排不是所需反向界。首个主目标开放箭头仍为：固定单位平面波的完整源条件 ⇒ 完整填充比较单元及严格嵌套环域不承载第二条实际零壁。

## 复现与状态

手算二维远场通量常数、周期积分的 ζ 实性、真实流盒与常模引理、整壁线性坐标矛盾，再核对联合 Gram 核。无数值、无自由密度、无新增入射、无本征核删除。此完整 scoped 作者稿可供独立审查；未调用整题 verify_proof_service，未声称 RETHLAS_VERIFIED 或 HORIZON_LEAN_VERIFIED。

<!-- END COMPLETE SCOPED DOCUMENT: math/ROOT_FULL_SOURCE_RADIATION_001.md -->

<!-- BEGIN COMPLETE SCOPED DOCUMENT: math/ROOT_TRANSVERSE_STRIP_COST_001.md -->
# 二维固定横向条带乘子的对数负费用

RH_MODE=RETHLAS_ONLY。本轮 main 的完整 scoped 候选；实际原源方法压力测试，不是物理反例，不是一般方法不可能定理；尚待非作者审查。

## 来源、准确假设与依赖

保持原题任一非空光滑 Jordan 材料 D、预选 k>0,d∈S¹、单位 p=e^{ikd·x}、实际 U=p+s 与 q=∂νU。用正交坐标 x=td+yn，其中 n=Jd。所有 t、y 均为物理坐标。取任意非零实 h∈C_c∞(R)，定义固定横向乘子 V(x)=h(y)n，a(x)=h'(y)。该乘子不紧支撑于整个平面，只在横向紧支撑；不宣称它是任意比较单元的合法局部变形。

历史启发为 Pharos07 `MAIN_01_COMPACT_RELATIVE_SOURCE.md` §§18–20a（完整读取），固定 ref `31a31358b7a28b6f85ba2fbf76e17de4a54e0411`，path `research/PHAROS_CB_STAGE07/20261012T174825Z_progress_20261012T213230Z/stage/math-main/MAIN_01_COMPACT_RELATIVE_SOURCE.md`，SHA256 `63a825b19e5172aeeb5a1c76ae04dcbbf8e7acedadc082692339402aa6ed1ad6`。原三维作者稿在二维横截平面上使用紧支撑无散度 V，或一般压缩 V，并由 |s|=O(|t|⁻¹) 得固定柱内绝对有限费用；没有原题唯一性结论。本稿只借鉴其完整应力/原源展开，不依赖旧接受标签。二维横截线维数为1，衰减和可用无散度场均须重算。

承重依赖：原二维层源及其固定阶可微远场展开；`ROOT_FULL_SOURCE_RADIATION_001.md` 中由完整 Green 证明的 ImF(d)=||F||²/(8π)>0；基本微积分。所有下列恒等式在本稿直接推导。

## 命题

令

    B_h(s)=2h'(y)|∂y s|²−(1/2)h'''(y)|s|²,
    C_h=[|F(d)|²+|F(−d)|²]/(16πk) · ∫R (h'''(y))_+ dy。

则 C_h>0，且对 T→∞，

    ∫_{G∩{|t|<T}} (−B_h(s))_+ dx = C_h log T+O(1)。

更常用的分别取负部预算

    ∫_{G∩{|t|<T}} [2(h')_-|∂y s|²+(1/2)(h''')_+|s|²]dx

也等于 C_h log T+O(1)。全部有限原壁项只改变 O(1)。另一方面先对完整横截线积分后取对称 t 极限的**带符号** ∫B_h 存在，并满足下述完整原壁恒等式。不能把这一带符号抵消称为有限正/负费用。

## 证明一：实际源的条带渐近

记 c=e^{iπ/4}/sqrt(8πk)。由原题完整远场及固定紧壁层表示的可微展开，在任一固定紧 y 区间内，一致有

    s(td+yn)=c |t|^(-1/2)e^{ik|t|}F(±d)+O(|t|^(-3/2)),
    |s(td+yn)|²=|F(±d)|²/(8πk|t|)+O(|t|⁻²),
    ∂y s(td+yn)=O(|t|^(-3/2))，  t→±∞。

原因是 r=|t|+O(|t|⁻¹)、θ=±d+O(|t|⁻¹)、∂y r=O(|t|⁻¹)，角导额外带 r⁻¹；F及固定阶角导有界，层核余项也可逐项微分。远区整个固定条带都在 G 中。

因此 ∫G |h'(y)||∂y s|² dx 有限（近场来自实际光滑到壁场，远端为 O(|t|⁻³)）。另一项的积分为

    (1/2)∫_{G∩{|t|<T}}(h''')_+|s|² dx
      = C_h log T+O(1)，

由上述一致 O(|t|⁻²) 余项直接积分得到。正部函数满足 |A_+−B_+|≤|A−B|，所以将被积函数换成 (−B_h)_+ 只差有界量，证明两个对数公式。

F(d)≠0，因为完整源光学恒等式给 ImF(d)=||F||²/(8π)>0，且非空原壁保证 F≠0。h非零而紧支撑，故 h'''不恒零（否则 h 为二次多项式而紧支撑迫零）；又 ∫h'''=0，因此 ∫(h''')_+>0。C_h 严格为正。

## 证明二：完整带符号应力与原壁费用

采用未减半应力

    T(s)=2Re(∇s⊗∇overline(s))−(|∇s|²−k²|s|²)I,
    J_s=T(s)V+a Re(overline(s)∇s)−(1/2)|s|²∇a。

由 Helmholtz 直接求导得 divT=0，且

    div J_s=∇overline(s)·[2symDV+(a−divV)I]∇s
              +[k²(divV−a)−(1/2)Δa]|s|²。

此处 a=divV=h'，DV=h' n⊗n，Δa=h'''，故 divJ_s=B_h。

在原壁，s=−p、∇s=qν−ikdp。完整展开给

    T(s)V·ν=(V·ν)|q|²−2k(V·d)Im(overline(p)q)+2k²(d·ν)(V·d)。

V·d=0，只消去这两项；其余原源费用为

    J_s·ν=h(y)(n·ν)|q|²−h'(y)Re(overline(p)q)
                                −(1/2)h''(y)(n·ν)。

取包含 h 及各导数支撑的固定 y 区间，按 t=±T 截断实际外域。侧边 J_s=0；端面 T(s)V·d=O(T⁻²)，a Re(overline(s)∂t s)=O(T⁻²)，∇a·d=0，故端面通量趋零。流体内壁法向是 −ν。因此

    lim_{T→∞}∫_{G∩{|t|<T}} B_h(s)dx
      +∫Γ[h(n·ν)|q|²−h'Re(overline(p)q)−(1/2)h''(n·ν)]ds=0。

该带符号极限亦可直接从远端核查：其潜在 |t|⁻¹ 项系数为 ∫h'''=0，剩余横截积分为 O(|t|⁻²)。所有原壁/源项保留，未将一般非齐次试探 h' overline(p) 当成 Helmholtz 解。

## 无散度修补为什么在平面退化

若要求横向 V=h(y)n、沿 d 不变、紧横向支撑且 divV=0，则 h'=0，紧支撑迫使 h=0。三维横截平面的非零紧支撑无散度流不能直接移到一维横截线。这是准确维数差异，不否定含纵向分量、变化剖面或其它非柱形策略。

## 与原题完整单元的连接及范围

C 的填充活动单元/严格环域均有界，实际场能量有限；上述固定条带正负预算却对每个实际非空障碍都对数发散。因而此指定乘子族不能用一个有限负费用直接吸收任一有限单元的正项。即使带符号源式成立，也没有额外有利符号；先做两壁相减还可能消掉共同 E 的正贡献。

这只排除“照搬三维固定紧横向压缩乘子的绝对有限预算”这一具体桥。适当的精确重整化、不同的非紧剖面或别的全源方法仍未排除。唯一主目标开放箭头保持：固定单位平面波的完整源条件 ⇒ 完整填充比较单元及严格嵌套环域不承载第二条实际零壁。

## 复现与验证状态

核对源归一化 |c|²=1/(8πk)，按固定 y 的 t→±∞ 展开；积分 |t|⁻¹，检查正部 Lipschitz 误差；最后逐项展开应力原壁项。无浮点、无改入射、无自由源、无数值优化、无 hidden-fluid 相等假设。此作者候选尚未独立审查，未调用整题验证器。

<!-- END COMPLETE SCOPED DOCUMENT: math/ROOT_TRANSVERSE_STRIP_COST_001.md -->

# theorem target:cb2d-full-original

## statement

<!-- ORIGINAL STATEMENT BYTES BEGIN -->
# 固定二维问题 — CB2D / UNIQUENESS_ONLY

## 1. 几何与量词

对每个在选择障碍之前已经固定的 k>0、d∈S¹，仅使用系数严格为一的入射

    p(x)=exp(i k d·x), x∈R²。

允许的材料 D⊂R² 是非空有界连通开集，其完整边界 Γ_D 为紧致、嵌入、单侧的 C∞ 一维流形，并且 Γ_D 连通；其自身外域 G_D=R²\cl(D) 连通。不新增凸性、星形、实解析性、对称性、嵌套、距离、小尺寸、非共振、简单谱或有限维参数假设。

在此约定中，Γ_D 是一条光滑 Jordan 曲线，D 是其有界内部，因而材料单连通。CB2D 与同类 SC2D 的相同性须以准确的平面拓扑论证落实。G_D 在 R² 中通常不是单连通；加入无穷远点后的 Riemann 球面外域与普通平面外域须区分。两件材料各自单连通，不自动消除共同流体的有界隐藏分支或比较域的孔。

主要目标：对全部这样的 D_1,D_2，

    F_D1(θ;d,k)=F_D2(θ;d,k) 对所有 θ∈S¹
        => D_1=D_2。

这是任意预先固定的一个 k,d 的单列完整复数据，不是针对每一障碍对重新选择输入，也不是所有频率、所有入射的多测量定理。刚体旋转或全局尺度归一化可用，但须精确恢复入射、位置与 k，不能从 k=1 归一化得到任意物体都“小”的结论。

## 2. 方程、出射与本项目二维归一化

每件材料的实际总场 U_D=p+s_D 满足

    (Δ+k²)U_D=0 in G_D,
    U_D=0 on ALL Γ_D,
    sqrt(r)(∂_r-ik)s_D(rθ) -> 0 as r->∞。

只要求散射部分出射。采用如下独立二维归一化：

    s_D(rθ)=exp(iπ/4) exp(ikr) F_D(θ;d,k)/sqrt(8πkr)
                +O(r^(-3/2))。

其他正确归一化允许通过明确常数转换使用；不能复制三维 FF4 的 r^-1、4π 或 S² 因子。完整数据空间为 L²(S¹,dθ)，没有配点或有限 Fourier 输出替代。

基本解

    Φ_k(x,y)=(i/4) H_0^(1)(k|x-y|),
    (Δ+k²)Φ_k=-δ_y。

材料法向 ν_D 从材料指向流体，q_D=∂_ν U_D 是同一 D,p 的实际法向，而非自由加载。数学零延拓 W_D=U_D on G_D, W_D=0 on D 属 H¹_loc，分布上

    (Δ+k²)W_D=q_D δ_Γ,
    W_D=p-S_D q_D,
    F_D(θ)=-∫_Γ exp(-ik θ·y)q_D(y)ds_y。

这些是待在二维基础中核对的标准源接口，不是新唯一性定理；不把 W_D 当作材料内的物理无源场，不自动称其 H²。完整迹使用 H^(1/2)，法向用 H^(-1/2)；粗糙比较域须使用实际可成立的弱空间。

在围住两件材料的同一物理圆 C_R(o) 上保留完整源条件

    (∂_r-Λ_out)U_j=(∂_r-Λ_out)p。

零远场差只先给共同无界流体 E 上 U_1=U_2。其他真实流体单元上的场相等、零延拓、反射或解析延拓必须另有证明；内部共振核不能删去。

## 3. 允许与禁止的研究方向

本项目 UNIQUENESS_ONLY。可以寻找拟议引理的精确反配置、检查不定性及提出替代证明；不开展原题反例优化、几何匹配根搜索、增加物理入射或介质参数的研究项目。若发现明确否定原命题的证据必须如实记录，不因预期证明方向而隐瞒，但不得据此擅自开启另一目标。

允许共形映射、复化、Schwarz/Riemann 函数、Carleman/CGO 数学测试、源与流函数方法、谱与平面拓扑，以及有确切适用性的三维方法迁移。每一工具必须使用同一份原数据；不能从一次输入推出完整 DtN 图像、全 Green 核或输入方向导数。

完整定理必须覆盖任意两件原障碍。圆盘/椭圆/解析壁/有限交点等子类结果有准确独立价值，但不改写主要目标。一般光滑壁不能用保持同数据的“无失一般性解析近似/横截微扰”替代；这一步若需要，须证明它确实保存所需性质。
<!-- ORIGINAL STATEMENT BYTES END -->

## proof

未完成。以上完整范围证明给必要几何、谱、流与完整源限制，并非一般唯一性的证明。唯一首个开放箭头：固定单位平面波的完整源条件 ⇒ 完整填充比较单元及严格嵌套环域不承载第二条实际零壁。原题状态UNRESOLVED；整题verify_proof_service未调用，RETHLAS_VERIFIED与HORIZON_LEAN_VERIFIED均未取得。
