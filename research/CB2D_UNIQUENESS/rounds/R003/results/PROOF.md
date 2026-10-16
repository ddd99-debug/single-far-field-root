# CB2D-R003 完整证明与失败稿逐字节汇编

CHECKPOINT。这是成熟必要限制及其依赖/失败尝试的完整汇编，不是原完整 CB2D 的证明或已验证 blueprint。准确作用域、审查和第一未证箭头见 RESULT、NEW_RELATION、DEPENDENCIES、ROOT_ADJUDICATION。原始目标原字节置于最后；其证明仍未完成。各历史/作者部件自带时间性状态，最终当前状态由上述准确哈希裁定，不改写原件。

每部件的原始全部字节直接拼接；标题和边界标记由汇编器额外插入。PROOF_MANIFEST.json 记录偏移、长度和哈希，可以独立逐字节验证。早期原文中的“pending”保留为历史状态。B 的停止辅助物理旁算不进入证明汇编。



---

# 部件 1: data/cb2d/CB2D-R001-20261016.refs/R001/results/math/B/BOUNDARY_JET_PROOF_001.md

作用域：D0 exact original-wall foundation

<!-- BEGIN EXACT ORIGINAL BYTES -->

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


<!-- END EXACT ORIGINAL BYTES -->


---

# 部件 2: data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/I/INTERFACE_CHECK.md

作用域：D0 exact analytic outer wall and full source sequence

<!-- BEGIN EXACT ORIGINAL BYTES -->

# Lane I: independent reconstruction of the three R002 interfaces

RH_MODE=RETHLAS_ONLY. Role I is an author/interface checker, not the final independent nonauthor auditor. This file reconstructs claims from the R002 packet and does not inherit their status. It does not prove CB2D, N2, or X2.

## Scope and dependencies

Use the original k>0, d in S1, exactly p(x)=exp(ik d·x), original smooth Jordan materials, actual U=p+s, and only s outgoing. Strict nesting means cl(D_-) is contained in D_+; A=D_+\cl(D_-) is a connected bounded smooth annulus. The inner normal nu_- points into A, whereas the annular outward normal is -nu_- there. On Gamma_+ the annular outward normal is nu_+.

Elementary analytic ingredients: smooth-boundary elliptic regularity, the trace characterization of H1_0 on a smooth bounded domain, distributional integration by parts, interior analyticity/unique continuation of constant-coefficient Helmholtz solutions, the analytic implicit-function theorem, and Bessel identities explicitly derived below. Interior analyticity can be obtained by applying harmonic analyticity to exp(kt)u(x), since (Delta_x+partial_t^2)(exp(kt)u)=0.

No claim of inner-wall analyticity is made.

## I. A smooth zero curve in the true interior is analytic

### Statement

Let U be a nonzero complex solution of (Delta+k²)U=0 on a connected open set G. Let Gamma be a smooth embedded regular curve contained in G and satisfying U|Gamma=0. Then Gamma is locally an analytic embedded curve, including points where grad U=0.

### Proof

Fix x0 on Gamma. At least one real projection h=Re(exp(-i beta)U) has a nonzero analytic germ at x0; otherwise the whole U germ is zero and interior continuation contradicts U nonzero. Since h(x0)=0, write its convergent Taylor series as sum from j=m to infinity of P_j, with P_m nonzero and m>=1. Comparing the lowest degree in Delta h+k²h=0 gives Delta P_m=0. Thus in two dimensions

    P_m(r cos theta,r sin theta)=r^m(A cos(m theta)+B sin(m theta)),

where A,B are real and not both zero. Every angular zero of P_m on the unit circle is simple.

The signed-radius step requires both halves of the smooth curve. Choose a smooth regular parametrization gamma(s), gamma(0)=x0. The function v(s)=(gamma(s)-x0)/s extends smoothly by v(0)=gamma'(0). Put a(s)=|v(s)|>0 and t=s a(s). This is a smooth local change of parameter with t'(0)=|gamma'(0)|>0. Then

    gamma(s(t))=x0+t omega(t),   |omega(t)|=1,

and omega(t) is smooth on both signs of t, with the SAME limit omega(0)=gamma'(0)/|gamma'(0)|. Choose a smooth local angle theta(t) of omega(t). This is why the unsigned distance |gamma(s)-x0| must not be used.

The function

    Q(t,theta)=sum_{j=m}^\infty t^(j-m)P_j(cos theta,sin theta)

is real analytic near (0,theta0). It agrees with t^(-m)h(x0+t(cos theta,sin theta)) for t!=0. The vanishing of h along gamma gives Q(0,theta0)=0, and the simple angular zero gives partial_theta Q(0,theta0)!=0. The analytic implicit-function theorem gives a unique analytic Theta(t) close to theta0 with Q(t,Theta(t))=0. Smooth theta(t) lies in that uniqueness neighborhood, so theta(t)=Theta(t). Hence t -> x0+t(cos Theta(t),sin Theta(t)) is an analytic parametrization of Gamma with nonzero derivative at t=0.

For an actual scattering field, U is nonzero because p has modulus one and s decays at infinity. Apply the argument to a hypothetical complete Gamma_+ contained in G_-. It does not apply to Gamma_-: no full analytic neighborhood across that original wall has been proved.

### First unsupported downstream implication

“Gamma_+ analytic” does not imply “Gamma_- analytic,” a globally univalent Schwarz function, or a radial deck loop accessible from the zero curve.

## II. The full annular-kernel source equivalence

### Weak regularity and traces

Let E_k(A) consist of every complex phi in H1_0(A) satisfying

    integral_A grad phi·grad conjugate(eta) = k² integral_A phi conjugate(eta)

for all eta in H1_0(A). No spectral eigenspace is removed.

For completeness, the regularity mechanism is as follows. Flatten a smooth boundary patch by a smooth diffeomorphism. The equation becomes a uniformly elliptic divergence-form equation with smooth coefficients and zero flat-boundary trace. Testing its tangential difference quotients against the corresponding cut-off difference quotients bounds tangential second derivatives in L2; the PDE, whose pure normal coefficient is bounded away from zero, supplies the remaining second normal derivative. The resulting local estimate has the form

    ||phi||_{H2(V)} <= C(||k²phi||_{L2(W)}+||phi||_{H1(W)}),

for nested boundary patches V compactly contained in W. Differentiating tangentially, repeating the same estimate, and solving the PDE for each highest pure normal derivative gives the induction H^r -> H^(r+1), with smooth coefficients contributing only lower-order terms. Interior estimates supply the complementary patches. A finite smooth cover and Sobolev embedding give phi in C∞(cl A). This argument is regularity of a given weak solution and never inverts Delta+k² at a resonant k.

Before regularity, the weak annular conormal derivative is defined in H^(-1/2) by

    <partial_nA phi, f> =
      integral_A (grad phi·grad conjugate(v)-k²phi conjugate(v)),

where v has boundary trace f; independence of the extension follows from the weak equation. After regularity this is the classical normal derivative. Therefore T_-phi=partial_nu- phi is well defined and smooth, with T_-=-partial_nA on Gamma_-.

### Smooth-wall Cauchy uniqueness without analytic-wall assumptions

If w solves Helmholtz on the A side of a smooth patch, with both zero Dirichlet and zero conormal trace there, extend w by zero across that patch. The zero Dirichlet trace makes the extension H1 locally. Integration by parts against compactly supported tests has no wall term because the conormal trace is zero, so the extension solves Helmholtz distributionally across the patch. Interior regularity and harmonic-lift analyticity make it analytic. It vanishes on the open other side, hence near the patch; connected interior continuation then gives w=0 on all of A.

This proof requires no analytic Gamma_- and applies to the weak formulation as well.

### Equivalence and injectivity

With q_-=partial_nu- U_- the actual source,

    U_-|Gamma_+=0   iff   q_- belongs to T_-(E_k(A)).

Forward: the actual smooth U_- restricted to A has zero trace on both components, hence belongs to H1_0(A), solves Helmholtz, and its T_- trace is q_-.

Reverse: choose any phi in the FULL E_k(A) with T_-phi=q_-. The difference w=U_-|A-phi has zero Dirichlet and nu_- derivative on Gamma_-. The preceding Cauchy argument gives w=0 in connected A, and therefore U_-|Gamma_+=0. Restricting U_- to G_+ preserves the original p and outgoing s, so exterior uniqueness identifies it with U_+ and gives the original far field equality.

If T_-phi=0, the same proof gives phi=0; thus T_- is injective on the entire kernel. This injectivity does not imply q_- is outside its image.

### First unsupported downstream implication

The source equivalence provides no exclusion of the actual q_- from the full resonant trace image.

## III. Every-index physical-circle source sequence

### Conventions and identities

Take x=o+r(cos theta,sin theta), d=(cos alpha,sin alpha), and Fourier coefficients f_m=(2pi)^(-1)integral_0^(2pi)f(theta)exp(-im theta)dtheta for every m in Z. Put A_o=exp(ik d·o). The generating series for J gives

    p_m(r)=A_o i^m exp(-im alpha)J_m(kr).

For all n>=0, J_-n=(-1)^n J_n, Y_-n=(-1)^nY_n, and H_-n^(1)=(-1)^nH_n^(1). These follow from the Bessel series/order limits; they ensure the expansion and outgoing multiplier also apply to negative modes. For x>0, J_m,Y_m are real and

    J_m Y_m'-J_m'Y_m=2/(pi x).

One can derive the x^(-1) dependence from the Bessel ODE by Abel's identity. For m>=1 its constant follows from J_m~x^m/(2^m m!) and Y_m~-2^m(m-1)!/(pi x^m); for m=0 use J_0~1 and Y_0~(2/pi)log x. The negative-order identities preserve the Wronskian because (-1)^(2n)=1. Therefore

    J_m H_m'-J_m'H_m=2i/(pi x),             all m in Z.

The same nonzero Wronskian excludes a common zero of J_m and Y_m; hence H_m^(1)(x) is nonzero on x>0. The full outgoing DtN multiplier is k H_m'(kR)/H_m(kR), including m=0 and all negative m.

### Calculation

Writing a_m=A_o i^m exp(-im alpha), directly obtain

    b_m=[(partial_r-Lambda_out)p]_m
       =a_m k(J_m'(kR)-H_m'(kR)J_m(kR)/H_m(kR))
       =-2i A_o i^m exp(-im alpha)/(pi R H_m^(1)(kR)).

No average mode is dropped. Multiplying through by H_m gives

    H_(m+1)b_(m+1)=i exp(-i alpha) H_m b_m,  all m in Z.

In particular the step m=-1 to m=0 is included.

### What the recurrence fixes

For fixed alpha,k,R, let c_m=H_m b_m and lambda=i exp(-i alpha). The two-sided recurrence c_(m+1)=lambda c_m has precisely the solutions c_m=C lambda^m for arbitrary C in C, including C=0. Thus the recurrence fixes the entire relative mode sequence, but neither its absolute amplitude nor its global complex phase. The original unit plane wave requires the additional scalar condition

    c_0=H_0 b_0=-2i exp(ik d·o)/(pi R).

The scalar modulus 2/(pi R) alone leaves a global phase undetermined; declaring a real positive unit amplitude at the physical origin fixes that phase, with the known center translation A_o. Deleting b_0 removes the clean scalar normalization anchor. On fields in the exterior of the circle, b only fixes the incident equivalence class modulo an arbitrary outgoing homogeneous field; with the stated p and outgoing decomposition this ambiguity is already accounted for.

### Primary source check, not a theorem import

DLMF 10.4.E1-E2 supplies the negative-integer identities; 10.5.E2-E3 supplies the Wronskians; 10.12.E1 supplies the generating series. Their relevant formulae and derivations have been checked above. Sources: https://dlmf.nist.gov/10.4 ; https://dlmf.nist.gov/10.5 ; https://dlmf.nist.gov/10.12 . Search returns are preserved in logs/web_0001.json and web_0002.json. Native theorem search did not return an applicable stronger source theorem.

## Reproducibility and limitations

Repeat the signed-radius construction, weak zero extension, and Wronskian computation above. No numerical computation, new incident direction, direction derivative, hidden-fluid identification, finite mode truncation, or spectral simplification is involved. These three interfaces pass this author-side reconstruction; final nonauthor acceptance remains separate. The original uniqueness target remains open.



<!-- END EXACT ORIGINAL BYTES -->


---

# 部件 3: data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md

作用域：D0 complete actual source

<!-- BEGIN EXACT ORIGINAL BYTES -->

# Global characteristic product domain and exact source-growth boundary

RH_MODE=RETHLAS_ONLY. Lane I author derivation. This pays the analytic domain and source correction for arbitrary original smooth Jordan geometry; it is not merely a formal log determinant. It still does not provide the zero-curve endpoint exclusion needed for N2.

## 1. Physical geometry and globally available characteristic domain

Identify the physical plane with the complex z-plane. Let D be any original material, Gamma its smooth Jordan boundary, G=C\cl(D), and choose a0 in D. Write G*= {conjugate(z): z in G}. The two complex characteristic variables are independent:

    z=x+iy, w=x-iy,
    Omega=G x G*.

No Schwarz function of Gamma is used. The own exterior G has fundamental group Z; its generator winds once around every a in cl(D). The source point a lies on Gamma and is never in G.

For each a in Gamma, the nonvanishing holomorphic function (z-a)/(z-a0) on G has winding zero around every loop. It therefore has a single-valued holomorphic logarithm l_a(z), uniquely normalized by l_a(infinity)=0. Explicitly its derivative is

    l_a'(z)=1/(z-a)-1/(z-a0).

The normalization and path-integral construction show that l_a depends smoothly on the source parameter a, uniformly on compact subsets of G. Define l_a*(w) analogously with conjugate(a),conjugate(a0).

On the universal cover of Omega, put

    L(z,w)=log(z-a0)+log(w-conjugate(a0)).

The branch is chosen to satisfy L(z,conjugate(z))=log|z-a0|² on a physical starting neighborhood. The deck group is Z². A deck (n_z,n_w) changes L by 2pi i(n_z+n_w).

## 2. Entire kernel decomposition and actual-source continuation

Put t_a=(z-a)(w-conjugate(a)) and

    R(t)=sum_{j>=0}(-k²t/4)^j/(j!)².

The exact integer Hankel expansion gives

    Phi_k(t)=E_k(t)-(1/(4pi))R(t) log t,                 (G.1)

where

    E_k(t)=[i/4-(log(k/2)+gamma)/(2pi)]R(t)
             -(1/(2pi))sum_{j>=1}(-1)^(j+1)H_j(k²t/4)^j/(j!)²,

H_j=1+1/2+...+1/j. Both R and E_k are entire in t. This follows directly from the Y_0 power series, and the sign corresponds to Phi=(i/4)H_0^(1), L_k Phi=-delta.

For t_a, choose

    log t_a=L+l_a(z)+l_a*(w).

For real physical points this equals log|x-y|² because l_a(z)+l_a*(conjugate(z)) is the real logarithm of |(z-a)/(z-a0)|². Thus the resulting germ agrees with the actual physical kernel, rather than an arbitrarily chosen incoming kernel.

For the actual q=partial_nu U, define the entire function

    H(z,w)=-integral_Gamma R(t_a)q(a)ds_a.

On the physical slice this is exactly H_F, the full far-field plane-wave average. Define the single-valued holomorphic function on Omega

    V(z,w)=p(z,w)-integral_Gamma E_k(t_a)q(a)ds_a
            +(1/(4pi))integral_Gamma R(t_a)
                                      [l_a(z)+l_a*(w)]q(a)ds_a,

with the EXACT original incident exponential

    p(z,w)=exp[(ik/2)(exp(-i alpha)z+exp(i alpha)w)].

All integrals and their compact-subset derivatives converge uniformly because Gamma is compact and is separated from each compact subset of G or G*. Consequently the actual total-field germ has the global continuation

    U(z,w)=V(z,w)-(H(z,w)/(4pi))L(z,w).                 (G.2)

This includes the full source correction, its fixed p term, and the complete logarithmic covering. Its deck action is

    U -> U-(i/2)(n_z+n_w)H.                            (G.3)

The old large radial loop has (n_z,n_w)=(1,1), giving -iH. A physical loop has (n,-n), giving zero. This is valid globally on the stated source-separated product, including arbitrary smooth nonanalytic Gamma.

The companion physical phase U#=conjugate(U) on real points has the same logarithmic coefficient convention and its own H#; it is obtained by conjugating the actual q and exchanging characteristic variables. Formula (G.2) is applied to both phases, not only one. No outgoing property of U# is assumed.

## 3. What strict nesting adds

For a hypothetical nested original pair, take D=D_-. The entire physical annulus A=D_+\cl(D_-) lies in G. Its complex characteristic product A x A* is a subdomain of Omega. The actual outer wall Gamma_+ lies strictly inside this domain on the physical slice and is analytic by the independently reconstructed interface.

Therefore its common two-phase zero-curve germ is a legitimate complex analytic germ INSIDE Omega. It is not defined only by an arbitrary wall model. The full inner source gives (G.2) throughout the universal cover of Omega, so the zero germ can be tracked until it meets an actual zero-set singularity, the characteristic source boundary, or an end at infinity.

However, Omega has source boundaries

    (Gamma_- x G_-*) union (G_- x Gamma_-*).

An endpoint may reach one such boundary while the other characteristic coordinate remains a different, external complex point. This is not a physical point on Gamma_-; no given wall condition identifies it. Two-wall real topology therefore does not remove these off-physical endpoints.

## 4. A genuinely source-specific growth bound

Fix a compact K contained in G*. On any fixed logarithmic sheet at sufficiently large |z|, the actual outgoing source term s=U-p obeys, uniformly for w in K,

    |s(z,w)| <= C_K (1+|z|)^N (1+|log(z-a0)|)
                          exp(C_K sqrt(1+|z|)).        (G.4)

The same bound holds for s#=U#-p#. Here N can be chosen as a fixed small integer; its value does not matter for the order statement. The sheet index must remain fixed, or its contribution must be added explicitly to the logarithm factor. This is not a bound uniform over arbitrarily many deck turns.

Proof: t_a is O_K(1+|z|) uniformly in a. The Bessel power series is bounded by exp(k sqrt(|t_a|)); the harmonic-number correction is bounded by a polynomial in |t_a| times the same exponential, since H_j<=j+1 and the differentiated majorant series has that bound. The normalized l_a(z)=O(1/|z|), while l_a*(w) is uniformly bounded on K. Inserting these estimates into the ACTUAL layer integral proves (G.4). The conjugated kernel has the same majorants. The analogous bound holds with z,w exchanged.

Thus the prescribed plane wave is of linear exponential order in either characteristic variable, while its compact-source correction has at most square-root exponential order when the other variable remains in a fixed source-separated compact set. This is extra input absent from an arbitrary angular operator model.

At a common two-phase zero on the same legal sheet,

    s=-p, s#=-p#,  p#=p^(-1).

Let lambda=(ik/2)exp(-i alpha), mu=(ik/2)exp(i alpha). If |z| tends to infinity while w stays in K, (G.4) for both phases implies

    |Re(lambda z+mu w)|
           <= C_K sqrt(|z|)+O(log|z|).                 (G.5)

Both exponential inequalities are needed. A single phase would give only one side. The source amplitude one is retained in p p#=1.

## 5. Attempted global exclusion and the exact endpoint obstruction

The intended strategy was to continue the outer common zero curve to characteristic infinity, then use (G.5) and its w version to contradict the geometry of a full Jordan oval.

The first unsupported implication is:

    the actual outer common zero-curve component has a controlled
    characteristic end at infinity rather than terminating on the
    off-physical inner-source boundary.

There is no topological proof of that implication. Even the geometric circle model shows why a source-separated product can trap a complexified outer oval at finite characteristic coordinates. If D_- is the disk |z|<a and the outer model curve is |z|=R>a, its complexification zw=R² lies in Omega only for

    a<|z|<R²/a.

Its two ends meet |z|=a or |w|=a; neither reaches infinity in Omega. This is a geometric domain model, not an actual same-data obstacle construction. It isolates precisely the continuation debt, rather than suggesting that the source growth estimate itself fails.

Moreover, (G.5) is an allowed asymptotic restriction rather than a contradiction by itself. A further analytic-curve theorem would be needed even after an end is found. The argument does NOT replace the full source relation by its necessary determinant V H#-V#H=0 and does NOT claim that determinant makes U=U#=0.

## 6. Reproducibility, source records and dependencies

The only special-function import is the exact Y_0 expansion DLMF 10.8.E2 and H_0^(1)=J_0+iY_0. The relevant primary page lines 32-69 and continuation identities 10.11.E6-E7 were read; raw returns are in logs/web_0003.json. Formula (G.1) and its sign are rederived above. The logarithm existence uses zero winding, proved by the Jordan exterior topology and the ratio derivative; no conformal mapping theorem is required. Native theorem search returned no applicable stronger theorem and is preserved in logs/search_0005.json.

Reproduce (G.1), substitute log t_a=L+l_a+l_a*, verify physical branch equality, integrate with the actual q, and derive the elementary series majorants. No numerical computation or changed illumination is used.



<!-- END EXACT ORIGINAL BYTES -->


---

# 部件 4: data/cb2d/CB2D-R001-20261016.refs/R002/results/math/M_GLOBAL_LOG_LIFT_004.md

作用域：D0 actual component and logarithm

<!-- BEGIN EXACT ORIGINAL BYTES -->

# M / R002 / actual-source logarithmic lift of the full wall component

RH_MODE=RETHLAS_ONLY. Author theorem with an exact scope: legal continuation on the normalization of an entire irreducible component inside the actual source-separated product domain. This is not N2 or X2 exclusion. It strengthens a necessary determinant calculation by retaining and proving the original exponential compatibility.

## 1. Physical hypotheses and definitions

Fix the original k>0, d=(cos alpha,sin alpha), and p=exp(ik d·x) with coefficient one. Suppose, conditionally, that a strict nested original pair D_- compactly contained in D_+ has the same complete complex far field. Put G=C\cl(D_-), G*={conjugate(z):z in G}, Omega=G x G*, and choose a0 in D_-. The actual inner field U=p+s is zero on the complete outer wall Gamma_+. Its actual inner density is q_-=partial_nu- U, and its common far field is F.

Use independent characteristic variables z=x+iy,w=x-iy. Define

    P(z,w)=(z-a0)(w-conjugate(a0)).

P is nowhere zero on Omega. The complete source construction in I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md gives single-valued holomorphic V on Omega, entire H on C², and

    U=V-H L/(4pi),       exp L=P,                       (1)
    H=-integral_Gamma- J0(k sqrt((z-a)(w-conjugate(a))))q_-(a)ds.

Here the J0 expression means its entire power series, and L is the logarithm continued from L(z,conjugate(z))=log|z-a0|². In particular (1) uses the actual source and actual physical branch. It is not an arbitrary solution with a logarithmic term. The same source proof retains the full unit plane exponential inside V, all integer Hankel logarithms and both characteristic windings.

For any holomorphic f define

    f#(z,w)=conjugate(f(conjugate(w),conjugate(z))).

Then f# equals conjugate(f) on the physical slice, P#=P, and the actual conjugate phase has representation U#=V#-H#L/(4pi). It is not asserted outgoing. Set

    D=V H#-V# H.                                        (2)

The outer wall is analytic, including its critical zeros, by the full signed-radius argument in I/INTERFACE_CHECK.md. Its complexified arc is therefore an actual common zero germ of U and U# inside Omega.

## 2. The determinant is a proper holomorphic equation

### Lemma 1

D is not identically zero on connected Omega for the actual original source of any nonempty legal material.

### Proof

First F is nonzero. If F=0, Rellich and outgoing uniqueness give s=0 in G, while the original trace would require p=0 on the wall, contrary to |p|=1.

Suppose D=0 identically. On the physical slice L is real. Substituting (1) in (2) gives

    U conjugate(H)-conjugate(U)H=0                     (3)

at every physical exterior point.

We compute the physical large-radius behavior of H directly from its actual source. The exact fixed-order Bessel asymptotic needed here is

    J0(t)=sqrt(2/(pi t))cos(t-pi/4)+O(t^(-3/2)), t->+infinity.

This is DLMF 10.17.3 with nu=0, a0=1 and omega=t-pi/4; the real positive argument conditions and remainder bounds are recorded in DLMF 10.17(iii). Because the wall is compact, |r theta-y|=r-theta·y+O(1/r) uniformly in y. Inserting this formula into the source integral and using F(theta)=-integral exp(-ik theta·y)q_-(y)ds gives

    H(r theta)=[A(theta)exp(ikr)+B(theta)exp(-ikr)]/sqrt(2pi kr)
                   +O(r^(-3/2)),
    A(theta)=exp(-i pi/4)F(theta),
    B(theta)=exp(+i pi/4)F(-theta).                      (4)

The constants and phases in (4) are not three-dimensional radiation constants. Also U(r theta)=exp(ikrc)+O(r^(-1/2)), where c=d·theta.

Fix theta for which c is not -1,0,1. Multiply (3) by sqrt(2pi kr), and put t=kr. Equations (3)-(4) imply

    conjugate(A)exp(i(c-1)t)+conjugate(B)exp(i(c+1)t)
       -A exp(i(1-c)t)-B exp(-i(1+c)t)=O(t^(-1/2)).     (5)

The four real frequencies are distinct. To isolate any coefficient, multiply (5) by the negative of its frequency exponential and average over [T,2T]. The matching term remains that coefficient; each other exponential has average O(1/T), and the right side averages O(T^(-1/2)). Letting T tend to infinity proves A=B=0. Hence F(theta)=0 away from the four exceptional directions. Continuity of the actual source far field gives F=0 everywhere, contradicting the first paragraph. Thus D is proper. QED.

The same proof shows why the single original incoming atom matters: its frequency c is not replaced by an arbitrary superposition for which the four-frequency separation would fail.

## 3. A physical wall component on which H is not identically zero

The actual outer density q_+=partial_nu+ U has the same F. The identity

    H(x)=(1/(2pi))integral_S1 exp(ik omega·x)F(omega)domega

follows from the J0 angular formula and the original source representation. Therefore Fubini on the smooth compact wall gives the exact pairing

    integral_Gamma+ q_+ conjugate(H)ds
        =-(1/(2pi))integral_S1 |F|² domega <0.           (6)

In particular H cannot vanish on all Gamma_+. Choose an outer-wall arc on which H is nonzero. The actual complex zero germ along this arc lies in D=0 by (1)-(2). Since D is a proper holomorphic equation in a complex surface, choose the global irreducible analytic curve component C of D=0 carrying this germ. H is not identically zero on C.

We use its connected normalization nu:S->C. The precise local facts needed are finite Puiseux branch disks at every point, obtained by a transverse root-count polynomial, removal of repeated factors, a finite power substitution and removable bounded roots. Gluing the regular branches with these disks gives the normalization. Over a compact subset of the ambient Omega, only finitely many such local branches occur; the normalization map is finite and proper there. Irreducible continuation gives connected S. These are the dimension-independent local curve constructions fully read in C138 section 4 and C139 section 2.2, not their spherical field formulas. Equivalently this paragraph specifies the usual normalization construction for a reduced analytic curve. No global finite covering degree for either coordinate projection is assumed.

At a singular point the normalization distinguishes different branches. The theorem below concerns the component carrying the actual germ, not every determinant component and not arbitrary branch switches at a crossing.

## 4. Exact logarithmic lifting theorem

### Statement

On the connected normalization S of the above component C, the meromorphic function

    R=4pi (V o nu)/(H o nu)

extends to a holomorphic function everywhere and satisfies

    exp R=P o nu,
    V o nu=(H o nu)R/(4pi),
    V# o nu=(H# o nu)R/(4pi).                            (7)

Consequently s->(nu(s),R(s)) is a holomorphic lift into the logarithm cover {((z,w),ell):exp ell=P(z,w)} on which BOTH actual phase fields vanish. It agrees with the original physical branch on the starting wall arc. There is no loss of phase or amplitude and no substitution of D=0 for U=U#=0.

### Proof

The quotient defining R is meromorphic on the nonsingular Riemann surface S, because H o nu is holomorphic and not identically zero. Its zeros form a discrete set Z. On a starting open part of the lifted actual wall germ, H is nonzero and (1) gives R=L exactly. Thus exp R=P o nu there.

The complement S\Z is connected: a path in connected S can be locally detoured around the finitely many points of Z it meets on a compact subpath. On S\Z the two sides exp R and P o nu are holomorphic. The identity theorem therefore proves their equality throughout S\Z.

Fix any t0 in Z. In a local coordinate t at t0, R is meromorphic. On the punctured disk differentiate exp R=P o nu and divide by the nonzero right side:

    R'(t)=(P o nu)'(t)/(P o nu)(t).                     (8)

The right side is holomorphic through t0 because P has no zero anywhere in Omega. If R had a pole of order m>=1, its derivative would have a pole of order m+1 with nonzero leading coefficient, contradicting (8). Thus R has no pole and extends holomorphically. This argument works at every point of Z. The exponential identity extends by continuity.

The second identity in (7) holds where H is nonzero and extends holomorphically. The determinant equation D o nu=0 gives the third identity there, and it too extends across Z. Substituting these identities into (1) and its # companion with ell=R proves both zero equations on the lifted entire S. At the original arc R=L, so this is the actual lift, not a different deck chosen afterward. QED.

This is the additional step missing from a determinant-only argument. It uses an actual common-zero germ, properness of D, nonvanishing of H on that germ, the identity exp R=P, and pole removal on the normalization. Without those hypotheses a component of D=0 need not represent an actual zero field.

## 5. Consequences and exact end control

Every closed loop in S has zero winding of P o nu, since R is its global logarithm. Thus

    wind(z-a0)+wind(w-conjugate(a0))=0.                 (9)

This recovers the earlier homology restriction for a canonically constructed full curve component, rather than assuming an unspecified legal zero-continuation surface. The physical wall loop has winding (1,-1), which is allowed.

In addition, singularities of the determinant curve and zeros of H in the INTERIOR of Omega do not terminate the actual lift. The normalization is proper over compact ambient subsets, and R is holomorphic there, so no sequence can escape through infinitely many logarithmic decks while its base stays in a compact subset of Omega. This does not say that a coordinate projection is proper or has finitely many global sheets.

The meromorphic-end exclusion in M_ZERO_CURVE_HOMOLOGY_003.md now applies to S: a punctured-disk end wholly in Omega with meromorphic z,w and at least one pole would have negative winding sum. A removable coordinate cannot limit into the inner material or its boundary, by continuity and the open mapping theorem. Hence such an end contradicts (9).

No conclusion here permits passage across (Gamma_- x G*) union (G x Gamma_-*). P may remain nonzero there, but V is only proved holomorphic on Omega; the preceding pole argument is not a continuation theorem for V through its source boundary. Ends at characteristic infinity also need not be meromorphic punctures.

## 6. First unpaid implication toward complete N2

**The actual single-source two-wall geometry forces the now legally lifted full zero component to have a controlled end or a boundary constraint incompatible with (7)-(9).**

The circle domain model zw=R0² restricted to |z|>a,|w|>a has two finite characteristic boundary ends and satisfies (9). It demonstrates why the lifting theorem alone does not furnish this implication. It is a domain model, not a same-data construction. No claim about a full nonnested system is made.

## 7. Dependencies, source reading and reproduction

Bearing current proofs: I/INTERFACE_CHECK.md and I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md, both fully read; the original source/far-field normalization; the exact outer pairing (6), rederived here; the curve constructions from fully read C138/C139. DLMF primary source: https://dlmf.nist.gov/10.17.E3 and §10.17(iii), fixed nu=0, positive real argument. The real return is runtime/M_log_lift_DLMF_004.json. Native theorem search was performed for the curve/logarithm step; its normal-family results are not imported.

Reproduce (4) from the actual compact source and the displayed J0 asymptotic, isolate all four frequencies in (5), normalize only the component containing the original wall germ, and use the differentiated exponential identity (8) at each zero of H. No numerical certificate, arbitrary incidence, inner-wall analyticity, uniform spectral inverse, or omitted resonant mode is used.

Status: author derivation, independently unreviewed. Original CB2D and complete N2/X2 remain UNRESOLVED; whole-problem verification remains NOT_COVERED.


<!-- END EXACT ORIGINAL BYTES -->


---

# 部件 5: data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md

作用域：D0 full source jumps

<!-- BEGIN EXACT ORIGINAL BYTES -->

# N2b: full characteristic boundary jumps from the original interior identity

RH_MODE=RETHLAS_ONLY. R002 author lane N2b, rotated N2 responsibility.
This is an exact scoped derivation for the original actual source. It does not
exclude all nested pairs. No whole-problem verifier is invoked.

## 1. Hypotheses and notation

Fix the original preselected k>0 and d=(cos alpha,sin alpha), with exactly
p(x)=exp(ik d.x). Let D=D_- be a legal smooth Jordan material, Gamma its
counterclockwise oriented boundary, G=C\cl(D), and q=partial_nu U the actual
source of its exterior Dirichlet field U=p+s. Only s is outgoing. The actual
identity W=p-Sq, with W zero inside D, gives

    p(x)=integral_Gamma Phi_k(x,a)q(a)ds_a, x in D.       (1)

All identities below use this SAME q. In the conditional N2 configuration the
hypothetical outer zero wall is the one used in M004, but no new wall or source
is introduced here. No real-analyticity of Gamma is assumed.

Let gamma:[0,T]->Gamma be a positive unit-speed parametrization, with
gamma(0)=gamma(T)=a_*, and write q(s)=q(gamma(s)). The cut a_* is an arbitrary
source-parameter cut, not a physical singularity. Set

    J(t)=sum_{j>=0}(-k^2 t/4)^j/(j!)^2,
    t_s(z,w)=(z-gamma(s))(w-conjugate(gamma(s))).

The entire E(t) is exactly the function in I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md:

    E(t)=[i/4-(log(k/2)+EulerGamma)/(2pi)]J(t)
       -(1/(2pi))sum_{j>=1}(-1)^(j+1)H_j(k^2t/4)^j/(j!)^2.

Thus Phi(t)=E(t)-J(t)log(t)/(4pi). Write E^c(t)=conjugate(E(conjugate(t)));
this changes the i/4 term to -i/4. J has real coefficients. For the reflected
phase use p^#=p^(-1), q^#=conjugate(q), and E^c. This is conjugation of the
original field, not a new outgoing experiment.

## 2. Four source-integral branches and the exact interior zero

For z in either D or G, choose a local branch of log(z-a_*) and set

    ell_z(s;z)=log(z-a_*)+integral_0^s gamma'(v)/(gamma(v)-z)dv.    (2)

For w in D* or G*, set

    ell_w(s;w)=log(w-conjugate(a_*))
       +integral_0^s conjugate(gamma'(v))/(conjugate(gamma(v))-w)dv. (3)

These are holomorphic in their displayed field variables. Their source
derivatives are the derivatives of log(z-gamma(s)) and
log(w-conjugate(gamma(s))). Continuation in s fixes the logarithms without
postulating a holomorphic gamma.

In the interior D, log(z-a_*) is single-valued because z-a_* is nowhere zero
on the simply connected D. Choose the w branch by conjugation. In G use the
logarithmic cover as in M004. The source increments in (2) are 2pi i for z in D
and zero for z in G; those in (3) are -2pi i for w in D* and zero for w in G*.
The total source logarithm is periodic in the ii and ee cases. A mixed case
has a source-cut endpoint jump, which must remain present.

For sigma,rho in {i,e}, define

    U^{sigma rho}(z,w)=p(z,w)-integral_0^T E(t_s)q(s)ds
       +(1/(4pi))integral_0^T J(t_s)
                      [ell_z^sigma(s;z)+ell_w^rho(s;w)]q(s)ds.   (4)

The corresponding U^{#;sigma rho} uses E^c,p^#,conjugate(q) with the SAME
logarithms. Formula (4) is holomorphic in every local branch of its product
domain. The mixed functions are specified source-cut integrals; they are not
asserted to be physical fields or exterior analytic continuations.

In the ii case, the branch choices make the logarithm equal to log|x-a|^2
on w=conjugate(z), z in D. Equation (1) says U^{ii}=0 there. It follows that

    U^{ii}=U^{#;ii}=0 on D x D*.                       (5)

For clarity, the uniqueness principle needed here is elementary. Near an
interior physical point put z=x+iy,w=x-iy. A holomorphic function of (z,w) is
a holomorphic function of complexified (x,y). If it vanishes for real x,y in
an open disk, its real Taylor coefficients, and hence its complex Taylor
coefficients, vanish. It vanishes on a complex neighborhood and then on the
connected product D x D*. Equation (5) preserves the complete fixed p; it
does not identify an exterior continuation with the original interior integral.

On ee, choosing the physical starting branch gives precisely the actual U
of I's product-source formula and M004. Other branch labels change it by
the already paid multiples of -(i/2)H.

## 3. Logarithm jumps and complete mixed-domain trace relations

Let b=gamma(t), 0<t<T. Match the interior and exterior initial logarithms
locally across b; this is possible because b is not the cut a_*. The traces
of (2) satisfy, for s not equal to t,

    ell_z^e(s;b)-ell_z^i(s;b)=-2pi i 1_{s>t}.           (6)

Let c=gamma(u), 0<u<T. With compatible w branches,

    ell_w^e(s;conjugate(c))-ell_w^i(s;conjugate(c))
                                      =+2pi i 1_{s>u}. (7)

To verify the signs, the source arc in (2) is positively oriented. Its
Cauchy integral has interior-minus-exterior jump 2pi i at a point on that
arc. The conjugated arc in (3) is negatively oriented, giving the opposite
sign. Equivalently, follow the source argument around a small semicircle at
the crossing. The initial logs at s=0 have no jump in the chosen local chart.

The values at s=t or s=u do not affect the integral. Local logarithmic
singularities are integrable; in a smooth source coordinate their absolute
integrals over a source interval of length epsilon are
O(epsilon(1+|log epsilon|)), uniformly as the field point tends to that
interval. Away from that interval the convergence is uniform. Thus (6)-(7)
can be integrated in (4), including simultaneous limits at a corner.

Define the entire arc potential

    A_t[q](z,w)=integral_t^T J(t_s(z,w))q(s)ds.          (8)

For either rho and compatible local sheet labels, (4),(6) give

    U^{e rho}(b,w)-U^{i rho}(b,w)=-(i/2)A_t[q](b,w).   (9)

For either sigma, (4),(7) give

    U^{sigma e}(z,conjugate(c))
       -U^{sigma i}(z,conjugate(c))
                         =+(i/2)A_u[q](z,conjugate(c)). (10)

The SAME equations hold for U^# after replacing q by conjugate(q).

In particular, for w in D*,

    U^{ei}(b,w)=-(i/2)A_t[q](b,w),                    (11)

and for z in D,

    U^{ie}(z,conjugate(c))=+(i/2)A_u[q](z,conjugate(c)). (12)

These right sides are entire in the other characteristic variable. Their
entire continuation is not automatically the ee source-integral branch.
Equation (10) or (9) is exactly the nonzero correction between them.

At a generic finite boundary endpoint (b,w0) with w0 in G*, the exact equation is

    U^{ee}(b,w0)=U^{ie}(b,w0)-(i/2)A_t[q](b,w0),       (13)
    U^{#;ee}(b,w0)=U^{#;ie}(b,w0)
                              -(i/2)A_t[conjugate(q)](b,w0). (14)

The mixed integrals on the right must not be deleted. For an actual common-zero
end, (13)-(14) require two full nonlocal equalities; they do not say q(b)=0.

## 4. The complete characteristic-corner formula

Combining (5),(9),(10), at b=gamma(t), c=gamma(u) obtain

    U^{ee}(b,conjugate(c))
       =(i/2) integral_u^t J((b-gamma(s))
                         (conjugate(c)-conjugate(gamma(s))))q(s)ds,       (15)

    U^{#;ee}(b,conjugate(c))
       =(i/2) integral_u^t J((b-gamma(s))
                         (conjugate(c)-conjugate(gamma(s))))
                         conjugate(q(s))ds.                            (16)

The integral is oriented in the fixed unwrapped parameter interval; it is
negative when t<u. This formula applies to a smooth original inner wall,
without a Schwarz function or a holomorphic density.

It is a branch-qualified formula. If the actual M004 lift arrives at this
base corner on a different logarithmic sheet, its values are (15)-(16) plus
a common integer multiple of the full-wall period

    Pi_q(P)=(i/2)integral_0^T J(t_s(P))q(s)ds=-(i/2)H(P). (17)

Equivalently use an oriented source path with the same endpoints and the
corresponding integer number of extra full turns. The integer is determined
by the arriving actual lift, not chosen to make a zero equation hold.

A corner zero on a controlled arriving sheet therefore requires

    integral_{c}^{b, sheet} J(t_a(P))q(a)ds_a=0,
    integral_{c}^{b, sheet} J(t_a(P))conjugate(q(a))ds_a=0. (18)

The off-physical point P=(b,conjugate(c)) has not been replaced by
(b,conjugate(b)). These are two different weighted arc correlations.

At t=u, the empty-arc branch gives the original zero trace. Varying t with
u fixed at t=u gives

    d/dt U^{ee}(gamma(t),conjugate(gamma(u)))|_{t=u}
                                                        =(i/2)q(u).    (19)

Because gamma is unit speed and nu=-i gamma', this agrees with the actual
wall value U_z gamma'=(i/2)q. Thus the signs and the factor of two match the
original source convention.

The real involution exchanges the two endpoints and conjugates the kernel.
Indeed, on matching sheets,

    U^{#;ee}(b,conjugate(c))
                     =conjugate(U^{ee}(c,conjugate(b))).                (20)

The reversal of the oriented arc supplies the minus sign which cancels
conjugation of i. The involution preserves the pair of equations (18);
it does not change them into a positive norm.

## 5. Derivatives: the local Cauchy term does not replace the arc term

Differentiate the smooth boundary relation (9) along b=gamma(t). For
non-tangential holomorphic derivative traces (or their smooth trace
extensions), write A_t with z=b after differentiating its field argument.
The chain rule and the moving lower endpoint give

    [U_z^{e rho}-U_z^{i rho}](b,w)
       = i q(t)/(2 gamma'(t))
          -(i/2)integral_t^T partial_z J(t_s(b,w))q(s)ds,                (21)

    [U_w^{e rho}-U_w^{i rho}](b,w)
          =-(i/2)integral_t^T partial_w J(t_s(b,w))q(s)ds.                (22)

Here J(t_t(b,w))=J(0)=1. Equation (21) contains the familiar local Cauchy
jump and an explicitly retained nonlocal integral. At the w-wall crossing,

    [U_w^{sigma e}-U_w^{sigma i}](z,conjugate(c))
       =-i q(u)/(2 conjugate(gamma'(u)))
          +(i/2)integral_u^T partial_w J(t_s(z,conjugate(c)))q(s)ds,     (23)

    [U_z^{sigma e}-U_z^{sigma i}](z,conjugate(c))
          =+(i/2)integral_u^T partial_z J(t_s(z,conjugate(c)))q(s)ds.     (24)

The reflected phase obeys these four equations with conjugate(q). At the
physical corner t=u, the integral terms in the sum of the two crossings
cancel, giving U_z=i q/(2 gamma') and
U_w=-i q/(2 conjugate(gamma')), precisely the actual Cauchy data.

Smooth density and smooth curve give the asserted derivative traces. One
direct verification splits the derivative integral into its Cauchy singular
part J(0)q/(z-a), a logarithmic part with smooth coefficients, and a smooth
remainder. Subtracting the source value of q/gamma' makes the Cauchy
numerator O(|a-b|); the residual local integral is continuous, and the
constant term supplies the half jumps. No analytic continuation through
the smooth source wall follows from these one-sided traces.

## 6. Exact determinant boundary correction

Set B_q(P)=integral_0^T J(t_s(P))q(s)ds=-H(P) and
B_c(P)=integral_0^T J(t_s(P))conjugate(q(s))ds=-H#(P).
For any of the compatible branches put

    K^{sigma rho}=U^{sigma rho}H#-U^{#;sigma rho}H.

On ee, K is exactly the single-valued determinant D=VH#-V#H from M004:
the logarithms cancel without losing the separate zero equations.
Across the z source boundary, equations (9) and their reflected companions give

    K^{e rho}-K^{i rho}
       =(i/2)[ A_t[q] B_c - A_t[conjugate(q)] B_q ].     (25)

Writing B=A_t+C_t, where C_t integrates from 0 to t, gives the more
informative cross-arc version

    K^{e rho}-K^{i rho}
       =(i/2)[ A_t[q] C_t[conjugate(q)]
                           -A_t[conjugate(q)] C_t[q] ]. (26)

Thus cancellation of the total log has not canceled source-boundary data.
It leaves a weighted alternating correlation between the two source arcs.
Equation (26) is not an absolute square at a mixed point. Replacing either
mixed kernel by its value at the physical diagonal would change the equation.

## 7. Attempted exclusion and exact remaining barrier

The complete actual source has the nonzero physical pairing

    integral_Gamma q conjugate(H)ds=-||F||_L2(S1)^2/(2pi)<0.             (27)

For a hypothetical second wall the same pairing holds with q_+ on Gamma_+.
Equation (27) is global and physical; (18),(25),(26) have off-physical
arguments and restricted arcs. The derivation gives no sign or nonvanishing
for these individual correlations.

The proposed closure was: use (27), the real involution, and the full
outer-wall loop to show every finite end violates (13)-(18), then use the
already paid punctured-end exclusion to finish. The first unsupported line
is the source-specific assertion that the actual M004 component cannot
satisfy (13)-(14) at all of its mixed boundary ends. Its mirrored end carries
the conjugate equality, rather than an extra independent positive term.
A corner end is more constrained by (18), but no theorem forces every
finite end to be a corner end.

This is a sharper boundary obligation than replacing U by its determinant:
the mixed original integral, the full arc correction, both phases, the
arriving sheet integer, and the exact original interior identity are now
all explicit. No source normalization, resonant kernel or signed Fourier
mode was removed. The original circle condition remains, for every m in Z,

    H_m^(1)(kR)b_m=-2i exp(ik d.o)i^m exp(-im alpha)/(pi R).

Nothing here proves complete N2 or the general CB2D theorem.

## 8. Sources, read scope and reproducibility

Bearing local source proofs read in full are I/INTERFACE_CHECK.md,
I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md, I/ENDPOINT_ATTEMPT_003.md,
I/ZERO_WALL_RIEMANN_PERIODS_001.md, M004, M006 and L's two scoped files.
The ellipse theorem M005 was read only as a scoped endpoint example.

Native retrieval returned James Young, "On the Cauchy Integral and Jump
Decomposition", paper_id=arXiv:2301.12287, arXiv_id=2301.12287. The initially
returned Theorem A.0.1 requires a density analytic in a neighborhood of the
contour, so it cannot be used to continue the present smooth density.
The relevant smooth result is Theorem 1.4.3: on a smooth oriented contour,
a Holder continuous Cauchy density has one-sided limits
C^+f=PV(Cf)+f/2 and C^-f=PV(Cf)-f/2 at nonendpoint contour points.
The extracted local text lines 1155-1421 (the Basic Lemma, full statement and
proof) and 1985-2048 (the analytic comparison theorem and its proof) were
read. This is a one-sided jump theorem, not a two-sided continuation theorem.
The signs above are independently derived from source winding.

Raw native/web returns are in logs/. PDF and extracted text are under
downloads/N2b/. Reproduce (2)-(3), check their source windings, insert
(6)-(7) in the complete kernel (4), and only then differentiate. Replacing
an integral by a local density before this calculation loses (21)'s second
term. No numerical evidence is used.

Terminal verdict: CHECKPOINT



<!-- END EXACT ORIGINAL BYTES -->


---

# 部件 6: data/cb2d/CB2D-R001-20261016.refs/R002/results/math/M_DIAGONAL_CORNER_BARRIER_008.md

作用域：D0 one-sided source regularity and scoped diagonal barrier

<!-- BEGIN EXACT ORIGINAL BYTES -->

# M / R002 / physical diagonal corner barrier for the actual lifted component

RH_MODE=RETHLAS_ONLY. Author scoped theorem, not independently reviewed. This is a further boundary restriction on M004, not COMPLETE N2 and not the original target.

## Statement and hypotheses

Assume the original strict nested equal-data configuration, with actual inner exterior G, smooth Jordan wall Gamma, original unit plane wave p, actual field U=p+s and q=partial_nu U. Use M004's source functions V,H, the source point a0 in the material, the proper analytic component C carrying an actual outer-wall arc, and its global logarithmic lift R on the normalization S. Thus exp R=P=(z-a0)(w-conjugate(a0)) and V=HR/(4pi), with both actual phases zero on this lift.

If a is a point of Gamma for which q(a) and H(a,conjugate(a)) are both nonzero, then (a,conjugate(a)) is not in the closure of C from G x G*. More strongly, a product neighborhood of this corner contains no points of C.

This assertion makes no analyticity assumption on Gamma. It does not exclude mixed endpoints (a,w) with w different from conjugate(a), off-diagonal corners, points with q=0 or H=0, or nonisolated ends at infinity.

## Dependencies

1. The exact actual-source representation and M004 logarithmic lift. No arbitrary zero component is substituted for C.
2. Smooth boundary regularity of the actual Dirichlet scattering field, so q is C-infinity. This is an unchanged original smooth-wall elliptic consequence.
3. The elementary one-sided regularity argument below for the characteristic source integral. The proof is given rather than relying on an unexamined tangential-limit theorem.
4. No Schwarz function for the smooth inner wall, no analytic continuation through that wall, and no finiteness of the zeros of H on the wall.

The R001 boundary-jet proof gives finitely many zeros of q if desired, but that stronger fact is not needed for this theorem.

## One-sided source regularity at a characteristic corner

Choose a local branch L0 of log P near (a,conjugate(a)), real on the physical diagonal. Let U0=V-H L0/(4pi) on the local exterior product. It agrees with U on the physical exterior diagonal. The actual source construction expresses U0 as the entire kernel contribution plus a sum of single logarithmic integrals

    integral J((z-gamma(s))(w-conjugate(gamma(s)))) q(s) log(z-gamma(s)) ds,
    integral J((z-gamma(s))(w-conjugate(gamma(s)))) q(s) log(w-conjugate(gamma(s))) ds,

with the continued branches and smooth terms fixed by the actual physical sheet. There is no product of the two logarithms. A smooth partition localizes the singular integrals to a wall arc; the rest is holomorphic across the corner.

These integrals are C2 up to the one-sided product closure, in fact C-infinity. Here are the needed estimates. For a C-infinity contour gamma and smooth density f, the Cauchy integral with kernel 1/(gamma(s)-z) has continuous one-sided limits. Choose the nearest contour point gamma(s0) to z and subtract f(s0) from the density written against dgamma. In a fixed tubular neighborhood,

    |gamma(s)-z| >= c sqrt((s-s0)^2+t^2),
    |f(s)-f(s0)| <= C |s-s0|,

where t is signed normal distance. Thus the subtracted integrand is uniformly bounded locally, its integral over an arc of length delta is O(delta), and on the complementary arc ordinary dominated convergence applies. The constant density part is the Cauchy index plus a locally smooth cutoff remainder. This proves the full one-sided limit, including tangential approach, uniformly for smooth parameters.

Higher derivatives are handled before taking limits. In the localized integral the identity

    partial_z [1/(z-gamma(s))]
       = -(1/gamma'(s)) partial_s [1/(z-gamma(s))]

and integration by parts transfer each additional Cauchy-kernel derivative to a smooth density; cutoff derivatives are nonsingular. Derivatives falling on J are smooth, uniformly in the other characteristic variable up to its boundary. The same argument applies separately in w. The original logarithmic kernel itself is locally integrable with a uniform O(delta |log delta|) bound. These facts yield the claimed joint C2 one-sided extension of U0. Differentiation along the physical diagonal agrees with the original physical C2 derivatives.

For literature orientation only, Young arXiv:2301.12287, Theorem 1.4.3, states the Holder-density jump formula on a smooth contour away from its endpoints. Its proof and Basic Lemma were read in extracted lines 1155-1422. The text refers the tangential geometric step to another source; the nearest-point estimate above pays that step directly for the stronger smooth data used here. No uninspected theorem from that referenced source is imported.

## Corner calculation

Orient Gamma counterclockwise by arclength gamma(s), write tau=gamma'(s), and nu=-i tau, the material-to-fluid normal. In Wirtinger coordinates the wall identities are

    U0_z tau + U0_w conjugate(tau)=0,
    -i U0_z tau + i U0_w conjugate(tau)=q.

Consequently, on the physical diagonal,

    U0_z tau= i q/2,       U0_w conjugate(tau)= -i q/2,
    U0_z nu=q/2,          U0_w conjugate(nu)=q/2.          (1)

Use product tubular coordinates

    z=gamma(s+delta)+t_z nu(s+delta),
    w=conjugate(gamma(s-delta))+t_w conjugate(nu(s-delta)),

where t_z,t_w are nonnegative and strictly positive in G x G*. Taylor expansion of the one-sided C2 extension about (gamma(s),conjugate(gamma(s))) and (1) give

    U0(z,w)=q(s)/2 [t_z+t_w+2i delta]
                 + O((t_z+t_w+|delta|)^2).                (2)

The constant is uniform on a sufficiently short closed wall arc. If |q(s)|>=c0>0 there, the modulus of the linear term is bounded below by

    c0/(2 sqrt(2)) [t_z+t_w+2|delta|].

After shrinking the neighborhood, the quadratic remainder is strictly smaller whenever t_z+t_w+|delta|>0. Thus U0 has no zero in this local exterior product. Its only zeros in the corresponding small product closure lie on the physical diagonal wall. This is a one-sided barrier, not an assertion of analytic continuation across Gamma.

## Why the arriving component is on this sheet

Since H(a,conjugate(a)) is nonzero, it remains nonzero in a product neighborhood. On C in that neighborhood M004 gives

    R=4pi V/H,       exp R=P.

The one-sided trace U0(a,conjugate(a))=0 implies
4pi V/H tends to L0(a,conjugate(a)) at the corner. Hence on C sufficiently near the corner, R-L0 lies in 2pi i Z and has modulus less than pi. It must equal zero. Therefore U0=0 at every such point of C, contradicting the local barrier (2). The neighborhood contains no points of C. QED.

## Consequence and exact unpaid step

The same physical source pairing used on the outer wall gives on the inner wall

    integral_Gamma q conjugate(H) ds
        = -(1/(2pi)) integral_S1 |F|^2 dtheta <0.

Therefore qH is not identically zero on Gamma, and there is a nonempty open wall arc on which the theorem excludes physical diagonal corner accumulation. This pairing is reuse of the actual-source identity, not a new positivity law for off-diagonal endpoints.

The first unpaid implication for this route is: the actual component must encounter a prohibited regular diagonal corner, or another endpoint with an incompatible exact source constraint. Nothing here forces that implication. Nonlocal mixed traces in N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md remain present. In particular an arriving logarithmic sheet at H=0 cannot be replaced by the physical sheet by this argument.

## Reproduction and scope

Read M004 and its actual-source definitions, apply the displayed tubular-coordinate derivatives, and retain the H-nonzero sheet identification. The theorem remains valid with a general smooth Dirichlet field admitting the same source lift; it alone does not exploit enough of the single incoming atom to close N2. Status: author proof / AUDIT_FINDING_ONLY pending independent checking; original target UNRESOLVED, whole-problem verifier NOT_COVERED.



<!-- END EXACT ORIGINAL BYTES -->


---

# 部件 7: results/cb2d/CB2D-R001-20261016/lanes/A/BOUNDARY_MEASURE_001.md

作用域：Scoped exhaustion measure; distinct from angular mu

<!-- BEGIN EXACT ORIGINAL BYTES -->

# R003/A — finite-source, finite-sheet boundary measure for the actual component

RH_MODE=RETHLAS_ONLY. Allowed history: the root task packet and the explicitly named R002 source/component proofs. Model role: gpt-6-astra / ultra. This is an author proof of a scoped necessary condition; it is not a full N2 or CB2D proof and has not received independent review.

## Fixed actual object and notation

Assume the original strict nested equal-data configuration at its preselected k,d and coefficient-one plane wave. Let D be the inner material, Gamma its smooth Jordan wall, G=C minus cl(D), and G* its conjugate. Use exactly M004's irreducible component C carrying the actual outer-wall germ, its connected normalization nu:S->C, its actual source functions V,H,V#,H#, and its canonical holomorphic lift R. Thus nu is proper into Omega=G x G* and, on S,

    exp R = (z-a0)(w-conj(a0)),
    4pi V = H R,       4pi V# = H# R.                 (A.1)

Here z,w mean the coordinate functions pulled back to S; a0 is any fixed point of D. Both original phases, the actual density q, and all of the original source correction remain in (A.1). Choose rho>0 with the closed disk cl B(a0,rho) contained in D, put c=2 log rho, and define

    f=rho/(z-a0),       g=rho/(w-conj(a0)),
    h=1/(R-c+1),       eta=(f,g,h).                    (A.2)

Since Re R=log|(z-a0)(w-conj(a0))|>c, all three coordinates are holomorphic, nonzero, and have modulus strictly less than one. In particular, h is not a new choice of logarithmic sheet. It is a bounded transform of the same R.

For a point xi=(F,G0,H0) with F G0 H0 nonzero, the inverse formulas are

    z=a0+rho/F,  w=conj(a0)+rho/G0,  ell=c-1+1/H0.     (A.3)

The letter G0 in this inverse formula is a scalar coordinate and is distinct from the exterior domain G.

# lemma A.1: harmonic measures on smooth compact exhaustions

## statement

Let S be a connected noncompact Riemann surface. There is an increasing exhaustion by connected relatively compact domains S_n with smooth boundary. If S has an antiholomorphic involution tau and tau(s0)=s0, the exhaustion can be chosen tau-invariant and to contain s0. For each n there is a probability measure omega_n on partial S_n such that

    u(s0)=integral_partial S_n u d omega_n             (A.4)

for every real harmonic u defined on a neighborhood of cl(S_n). Complex harmonic functions satisfy the same identity componentwise. If the exhaustion is tau-invariant, omega_n is tau-invariant.

## proof

A smooth proper exhaustion function exists by a locally finite coordinate cover and a partition of unity. In the present application it can also be obtained by pulling back a smooth proper exhaustion of Omega through the proper map nu. Average this function with its tau-pullback when tau is present. Regular increasing values, and the connected component of each sublevel containing s0, give the claimed exhaustion. Every compact path from s0 is eventually contained in one sublevel, so these components exhaust S. They remain tau-invariant because tau fixes s0.

For completeness, the compact smooth bordered Dirichlet problem used here has the following elementary Perron proof. In a coordinate disk the Poisson kernel solves continuous boundary data. A continuous function is subharmonic if it lies below the Poisson replacement in every relatively compact coordinate disk. For continuous boundary data b on a relatively compact smooth domain Y, take the supremum U of continuous subharmonic functions with boundary limsup at most b. Constants bound this family above and below.

Fix a coordinate disk D0 compactly in Y and an interior point x. Choose a sequence from the Perron family approaching U(x), successively replace it by finite maxima and by its harmonic Poisson replacement on D0. The replacements form an increasing bounded sequence of harmonic functions on D0. The Poisson kernel and its derivatives on smaller disks, or the elementary Harnack inequalities obtained by comparing Poisson kernels, give a harmonic limit v. It satisfies v(x)=U(x). If any other Perron function is inserted into these finite maxima, the new harmonic limit is at least v and agrees at x; the minimum principle forces equality. Therefore v dominates every Perron function on D0 and U=v there. Thus U is harmonic on Y.

Smooth boundary points have exterior tangent disks in a conformal chart. If the tangent disk is B(a,r), touches at b0, and b1=(a+b0)/2, then
    beta(z)=log(r/2)-log|z-b1|
is a local negative subharmonic peaking function at b0. Its negative is a positive barrier. Truncating this positive superharmonic barrier by a small constant and extending it by that constant gives a global barrier. Comparing the Perron envelope with b(b0) +/- epsilon plus or minus a sufficiently large multiple of the barrier shows U tends to b(b0). The maximum principle gives uniqueness, positivity of the solution operator, and norm at most one.

Consequently b -> U_b(s0) is a positive linear functional on C(partial Y) with value one at the constant one. The compact-metric Riesz representation theorem supplies a unique Borel probability measure omega_Y. Its complete statement and bearing proof source are recorded below. Taking b=u|partial Y proves (A.4). Composing a Dirichlet solution with an antiholomorphic involution preserves harmonicity and its pole value at s0; uniqueness of the representing measure proves tau invariance.

This argument uses smooth *exhaustion boundaries inside S*. It assigns no smoothness, collar, finite topology, or puncture structure to the ends of S. QED.

# lemma A.2: no mass at coordinate or logarithmic infinity

## statement

For s0 in S, let omega_n be any exhaustion measures from Lemma A.1, and let mu_n=eta_*omega_n on the compact closed unit polydisk K. Every weakly convergent subsequence has a probability limit mu satisfying

    mu{F G0 H0=0}=0,                                  (A.5)

and, for j=f,g,h and 0<epsilon<1,

    mu{|j_coordinate|<epsilon}
        <= -log|j(s0)| / log(1/epsilon).              (A.6)

For every complex polynomial Q in three variables,

    integral_K Q dmu = Q(eta(s0)).                    (A.7)

For every continuous plurisubharmonic psi on a neighborhood of K,

    psi(eta(s0)) <= integral_K psi dmu.               (A.8)

## proof

Each u_j=-log|j| is nonnegative harmonic on S, because j is holomorphic and nowhere zero. Formula (A.4) gives integral u_j d omega_n=u_j(s0). Markov's elementary inequality then gives

    mu_n{|j_coordinate|<epsilon}
        <= u_j(s0)/log(1/epsilon).

Weak subsequential limits exist on the compact metric space K: choose a countable uniformly dense family in C(K), diagonally extract convergent integrals, extend the resulting bounded positive functional, and apply the same compact-metric Riesz theorem. For the open set {|j_coordinate|<epsilon}, the weak-limit lower bound for open sets gives (A.6). One can obtain that lower bound directly by increasing continuous functions bounded by its indicator. Let epsilon decrease to zero to obtain (A.5).

Since Q composed with eta is holomorphic on S, its real and imaginary parts are harmonic; (A.4) and weak convergence give (A.7). The composition psi composed with eta is subharmonic. Its harmonic extension from partial S_n dominates it by the maximum principle. Passing the resulting inequality to the weak limit yields (A.8).

The coordinate H0=0 means R escapes to infinity in the compactification (A.2), including unbounded deck number. Thus (A.5) controls sheet infinity as well as z- or w-infinity. It does not assert that such escaping sequences do not exist. QED.

# lemma A.3: the surviving support lies on the actual finite source boundary

## statement

Let mu be a limit as in Lemma A.2. Outside a mu-null set, formulas (A.3) produce a finite triple (z,w,ell) with

    (z,w) in [Gamma x cl(G*)] union [cl(G) x Gamma*],
    exp ell=(z-a0)(w-conj(a0)),
    4pi V_e(z,w)=H(z,w) ell,
    4pi V#_e(z,w)=H#(z,w) ell.                       (A.9)

Here V_e and V#_e are the one-sided exterior-product traces of the same source functions, including their full regular parts. No source density, mixed-domain term, arc correction, or phase is removed.

## proof

All base coordinates lie in the exterior-product closure. Consider an escaping sequence s_n in partial S_n for which f(s_n),g(s_n),h(s_n) converge to nonzero limits. The inverse formulas give finite limits z,w,ell. If (z,w) belonged to Omega, the sequence would eventually lie over a fixed compact neighborhood K0 contained in Omega. Properness of nu would put s_n in the compact set nu^{-1}(K0), contradicting exhaustion escape. Therefore at least one limiting coordinate belongs to its source wall.

The same argument excludes any open neighborhood in K of a finite triple with interior base from the weak-limit support: such a neighborhood has preimage contained in a fixed compact subset of S, and hence is disjoint from partial S_n for all sufficiently large n. Countably many such neighborhoods cover the interior-base set. Combined with (A.5), this proves the claimed finite source-boundary concentration without a path or endpoint classification.

The actual single-log source integrals have continuous one-sided traces at every finite point of the product closure. The local proof is already paid in M008 and N2b: split off the two separate integrable log kernels; the smooth-source local contribution is uniformly O(delta(1+|log delta|)), and the complement converges uniformly. There is no product of singular logs. For derivatives, subtraction of the local Cauchy density and integration by parts give the stronger smooth one-sided trace. Only continuity is needed here. A local branch of log P exists near every finite closure point, because a0 stays strictly inside D; normalized V remains the same single-valued source function.

Apply this continuity and the entire continuity of H,H# to the exact equations (A.1) along the sequence. The nonzero H0 limit makes R converge to ell by (A.3), including at H=0. Thus all identities in (A.9) pass to the limit. This does not continue the source through its wall. QED.

## Meaning of the lifted boundary equations

At a mixed source-face point z=gamma(t), w in G*, equation (A.9) is precisely the actual arriving-sheet version of N2b (13)-(14),

    U^{ee}(gamma(t),w)
       = U^{ie}(gamma(t),w) -(i/2) A_t[q](gamma(t),w),
    U^{#;ee}(gamma(t),w)
       = U^{#;ie}(gamma(t),w) -(i/2) A_t[conj(q)](gamma(t),w),

with both left sides zero on the arriving lift. At a corner
(z,w)=(gamma(t),conj(gamma(u))), the two equations retain

    integral_{u}^{t, actual sheet}
       J((gamma(t)-gamma(s))
          (conj(gamma(u))-conj(gamma(s)))) q(s) ds = 0,
    integral_{u}^{t, actual sheet}
       J((gamma(t)-gamma(s))
          (conj(gamma(u))-conj(gamma(s)))) conj(q(s)) ds = 0.           (A.10)

Here J(xi)=sum_{j>=0}(-k^2 xi/4)^j/(j!)^2. The integer count of full turns is determined by ell and the compatible source chart. No integer is selected afterward. This is a restatement of the previously paid source formula on the newly forced measure support, not a new local jump theorem.

# lemma A.4: reflection and harmonic-measure domination

## statement

Choose s0 on the lifted physical outer-wall oval. The measures in Lemmas A.2-A.3 may be chosen invariant under

    iota(F,G0,H0)=(conj(G0),conj(F),conj(H0)).         (A.11)

Use (A.3) to regard mu as a measure on finite lifted source-boundary triples. Define the face sets
    B_z={z in Gamma}, B_w={w in Gamma*}, B_c=B_z intersect B_w,
and the source-wall marginal
    nu_z(E)=mu{z in E}, E a Borel subset of Gamma.
Let omega_G^{z0} be the harmonic measure of Gamma for bounded harmonic functions in G, where z0=z(s0). Then

    nu_z <= omega_G^{z0},
    nu_z(Gamma)=mu(B_z)=mu(B_w)
                  =(1+mu(B_c))/2 >= 1/2.             (A.12)

The analogous reflected statement holds on Gamma*. In particular any Borel source-wall set carrying all z-face arrival mass has omega_G^{z0}-measure at least 1/2. Every omega_G^{z0}-null subset of the source wall carries zero z-face arrival mass.

## proof

The antiholomorphic ambient map j(z,w)=(conj(w),conj(z)) preserves the actual determinant zero set, because D#=-D. It fixes the real outer-wall germ pointwise. Therefore it sends the irreducible component C carrying that germ to itself. It induces an antiholomorphic involution tau of its normalization: on regular points use the unique inverse of nu, and at a singular point map each primitive branch disk to its reflected branch disk. This extends the regular-point map and its square is the identity. The outer-wall germ and its continuation are fixed by tau.

The holomorphic function overline(R composed with tau) equals R on the initial germ, because R there is the physical real logarithm. The identity theorem gives R(tau s)=overline(R(s)) throughout S. Thus eta composed with tau equals iota composed with eta. Choose a tau-invariant exhaustion. Lemma A.1 makes each mu_n invariant under iota, and weak limits preserve this identity. Reflection exchanges B_z and B_w. Lemma A.3 gives mu(B_z union B_w)=1, so inclusion-exclusion yields the mass identity in (A.12).

For domination, let b be a nonnegative continuous function on Gamma and let u_b be its bounded harmonic extension to G. Such an extension is obtained by inversion z -> rho/(z-a0), which maps G plus infinity to a bounded smooth Jordan domain; solve the ordinary continuous Dirichlet problem on that domain. It is continuous at infinity and on the whole compactified exterior, is unique by the maximum principle, and is nonnegative. Its value at z0 is, by definition, integral_Gamma b d omega_G^{z0}.

The function u_b composed with z is bounded harmonic on S. Moreover it is a continuous function of the compact reciprocal coordinate F on the closure of the inverted exterior, including F=0. Hence (A.4) and weak convergence give

    integral u_b(z) dmu = u_b(z0).

The contribution from B_z is integral b dnu_z; the contribution from its complement is nonnegative. Thus integral b dnu_z <= integral b d omega_G^{z0} for every nonnegative continuous b. Approximation by continuous functions, or the uniqueness/order part of Riesz representation, gives the Borel-measure domination in (A.12). No boundary regularity of S is involved.

Only domination by harmonic measure is claimed here. Smooth-wall absolute continuity with arclength is standard but is not needed for this theorem; no uninspected Poisson-kernel regularity result is used to upgrade the conclusion. QED.

# theorem A.5: a global coupled arrival relation for the same actual component

## statement

For the original strict nested equal-data configuration, every point s0 on M004's actual lifted outer-wall oval admits a probability measure on finite actual source-boundary arrivals with finite canonical logarithmic sheet. It satisfies the two full source equations (A.9), equivalently the branch-qualified mixed/corner identities where applicable; the reflection and marginal constraints (A.11)-(A.12); and the coupled moments

    integral [rho/(z-a0)]^m [rho/(w-conj(a0))]^n
             [1/(ell-2log rho+1)]^r dmu
      = [rho/(z0-a0)]^m [rho/(conj(z0)-conj(a0))]^n
             [1/(log|z0-a0|^2-2log rho+1)]^r           (A.13)

for every m,n,r in {0,1,2,...}. The plurisubharmonic Jensen inequality (A.8) also holds. At least half of the mass lies on each characteristic source face, and each source-wall marginal is dominated by the original exterior harmonic measure at z0.

This conclusion assumes no proper coordinate projection, global finite degree, finite topology, regular boundary end, punctured-end classification, or analyticity of the inner wall.

## proof

Apply Lemmas A.1-A.4 to the unchanged actual object defined by (A.1). The physical branch gives R(s0)=log|z0-a0|^2 and w(s0)=conj(z0). Formula (A.13) is (A.7) for monomials. All other assertions are exactly the preceding lemmas. QED.

## Scope, first unpaid implication, and what is new

The new information is a global source-boundary measure with coupled moments and two nontrivial face marginals for the *same* actual component. It rules out coordinate infinity and unbounded logarithmic sheet as carriers of any limiting harmonic-exhaustion mass, even if these remain exceptional topological escape sets. It links different finite arrivals by every moment (A.13), not merely by a local zero equation at an unspecified endpoint.

The measure need not be unique. No claim says every end is controlled, every source point is reached, corners have positive mass, a physical diagonal corner is forced, or a reflected arc pairing is a squared norm. Nor does the proof show the zero set H=0 has zero arrival mass. The finite-sheet conclusion did not require dividing by H.

The first unpaid implication is:

    the complete actual source-compatible boundary set cannot support
    a reflected probability measure satisfying (A.9), (A.12), (A.13).

This is a concrete measure-separation obligation; it has not been proved. The finite annulus stress test in ANNULUS_STRESS_002.md shows that the component/logarithm geometry alone cannot supply it.

## Dependencies and complete external-result statement

R002 bearing files, fully read with hashes/ranges in runtime/A/READ_LEDGER.jsonl:
M_GLOBAL_LOG_LIFT_004.md; I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md;
L/FIRST_REPORT.md; L/ISOLATED_END_ADDENDUM.md;
M_DIAGONAL_CORNER_BARRIER_008.md; N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md.

The only external measure-representation result imported is:

**Compact-metric Riesz theorem.** If X is a compact metric space and T:C(X,C)->C is complex linear and takes nonnegative real values on nonnegative real continuous functions, then there exists a unique finite positive Borel measure m on X such that T(f)=integral_X f dm for all f in C(X,C). In particular m(X)=T(1). Source: V. S. Sunder, *The Riesz representation theorem*, dated September 12, 2007, paper_id=Sunder-Riesz-2007, theorem_id=2.1, arXiv_id=not applicable, https://www.imsc.res.in/~sunder/rrt.pdf. The full compact-metric section, all preparation lemmas and the complete proof including uniqueness were downloaded, extracted, and read at lines 1-260. Here X is either a compact smooth exhaustion boundary or the compact polydisk K; positivity and normalization are proved explicitly.

Armin Rainer's *Riemann Surfaces*, Section 22, was read at extracted lines 4684-4785. Its Theorem 22.7 omits the full Perron proof, so it is not used as an unexamined black box. The specialized Perron proof and smooth-barrier applicability are supplied in Lemma A.1. Only the elementary Poisson kernel, maximum principle, and monotone harmonic convergence enter that proof.

Native theorem queries search_001, search_002, search_003 were run for key claims. No retrieved research theorem is imported. The first query's exact returned object was saved in the next tool call after a serialization-helper failure; this persistence timing gap is recorded in runtime/A/tool_returns.jsonl. It was not replayed or relabeled.

## Reproducibility

Follow (A.2), verify all three functions are bounded and nonzero, integrate their negative logarithms on compact exhaustion boundaries, and pass to a weak limit. Apply normalization properness only to a compact subset of Omega. Pass the two exact source equations through one-sided finite traces. Derive reflection from the actual germ, then test arbitrary nonnegative exterior harmonic extensions to obtain (A.12). No numerical computation, fitted density, added illumination, or deleted resonant mode is used.

Terminal verdict: CHECKPOINT



<!-- END EXACT ORIGINAL BYTES -->


---

# 部件 8: results/cb2d/CB2D-R001-20261016/math/M_ANGULAR_ARRIVALS_001.md

作用域：Scoped angular measure; exact original frozen text, period convention in ROOT_ADJUDICATION

<!-- BEGIN EXACT ORIGINAL BYTES -->

# M / R003 / angular realization of the actual source-boundary arrival measure

RH_MODE=RETHLAS_ONLY. Author draft 001. This is a theorem about the SAME actual normalized M004 component. It is not a complete N2 exclusion. The exhaustion approach and bounded logarithm coordinate were independently supplied by A; the angular genericity argument below is M's complementary derivation.

## Statement and hypotheses

Assume the original hypothetical strict nested equal-data pair and retain the exact actual source, original preselected k,d and coefficient-one p. Let G=C\cl(D_-), a0 in D_-, Omega=G x G*, and let nu:S->C subset Omega be M004's connected proper normalization of the actual component. Its global logarithm R satisfies exp R=(z-a0)(w-conjugate(a0)), and both actual phases vanish on that lift. Choose an actual physical outer-wall point s0 on this component. Choose rho>0 with the closed disk of radius rho about a0 contained in D_-.

There is a holomorphic universal cover pi:Delta->S with pi(0)=s0. For normalized Lebesgue almost every xi in the unit circle, as zeta tends NON-TANGENTIALLY to xi, the triple
  (z(pi(zeta)),w(pi(zeta)),R(pi(zeta)))
has a finite limit (b,c,r), with b in cl(G), c in cl(G*), and at least one coordinate on its source wall. The limiting logarithmic sheet is finite and determined by the actual lift:
  exp r=(b-a0)(c-conjugate(a0)).
The actual two-phase zero equations pass to this same finite sheet.

For every fixed entire function Q on C^2 such that Q o nu is not identically zero, the set of these arrivals with Q(b,c)=0 has Lebesgue measure zero. A countable collection of such Q can be excluded simultaneously. In particular H and H# are both nonzero at almost every arrival.

The arrival probability measure is invariant under (b,c,r)->(conjugate(c),conjugate(b),conjugate(r)) when the cover is normalized compatibly with the real involution at s0. Consequently each characteristic source face has mass (1+mass(corners))/2, at least one half. This does not say corners or physical diagonal points have positive mass.

## Dependencies and source status

M004, I/GLOBAL_PRODUCT_SOURCE_GROWTH_002, L/FIRST_REPORT, L/ISOLATED_END_ADDENDUM, N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001 and M008 were fully read in this workspace. M008 remains author-side; it is not used to prove the measure construction itself. The entire H,H# and the continuous one-sided V,V# traces are the actual source objects, not arbitrary replacement fields.

The disk-cover existence uses hyperbolic uniformization. Xiaojun Huang, Lectures Notes on Complex Variables II, sections 3.2 and 3.3, especially Theorem 3.3.4, was retrieved from the author's Rutgers-hosted notes and read in full with its Green-function/Perron proof. The local file and exact reading ranges are recorded in the source ledger. The notes contain several typographical sign/name errors; this draft uses the corrected argument below, not those literal formulas. The claim in 3.2.7(1) about bounded harmonic functions on an arbitrary hyperbolic-type surface is not imported. Here a bounded nonconstant holomorphic function is already explicitly present.

Krantz arXiv:1608.08685, Proposition 5.3 and Remark 5.4, gives the no-growth angular uniqueness theorem; its full proof and surrounding Theorem 5.1 were read. Its abbreviated Lipschitz-domain transfer is not used as an unexplained step: a direct Poisson-barrier proof is given below. No several-variable uniqueness theorem from that paper is imported.

## 1. Bounded coordinates and the cover

Set on S
  f=rho/(z-a0),  g=rho/(w-conjugate(a0)),
  h=1/(1+R-2 log rho).
These functions are holomorphic and nowhere zero. Since |z-a0|,|w-conjugate(a0)|>rho,
  |f|<1, |g|<1,
  Re(1+R-2 log rho)=1+log(|z-a0||w-conjugate(a0)|/rho^2)>1,
so |h|<1. The actual outer-wall germ makes f and g nonconstant.

The topological universal cover of S inherits a complex structure by lifted charts. Its pulled-back f is bounded and nonconstant. It is therefore of hyperbolic type, and hyperbolic uniformization identifies it with Delta. This uses neither finite topology of S nor properness/finite degree of a coordinate projection.

For precision, the Green-function route to the used uniformization statement is this. A bounded nonconstant holomorphic function gives a nonconstant bounded-above subharmonic function. On a simply connected surface, the Perron construction of positive Green functions with a unit logarithmic pole is bounded by comparison with an exterior harmonic barrier obtained from that subharmonic function. Local harmonic replacement and the Harnack principle give the Green function. Its least-positive-majorant property is proved by the maximum principle on an exhaustion. For a Green function G_p, exp(-G_p-i G_p^*) is a globally single-valued disk-valued holomorphic function Psi_p with its sole simple zero at p, because its conjugate increment around p is 2pi. For q different from p, let B_q be the disk automorphism sending Psi_p(q) to zero, and let n be the order of B_q(Psi_p) at q. Minimality gives
  G_q <= -(1/n) log|B_q(Psi_p)|,
hence |Psi_q| >= |B_q(Psi_p)|^(1/n) >= |B_q(Psi_p)|.
At x=p and with p,q interchanged this implies |Psi_q(p)|=|Psi_p(q)|. The holomorphic quotient B_q(Psi_p)/Psi_q is bounded by one, attains modulus one at p, and is constant. Therefore Psi_p takes the value Psi_p(q) only at q. It is injective. Its image is a simply connected proper plane domain; the planar Riemann mapping theorem yields Delta. This records the exact part of the classical proof used, rather than classifying ends of S.

## 2. Fatou limits for the three bounded functions

We record a direct bounded-function form. If F is holomorphic on Delta and |F|<=1, its Taylor coefficients satisfy sum |a_n|^2<=1 by Parseval on circles and monotone convergence. Let F_b in L^2(partial Delta) have the Fourier coefficients a_n for n>=0 and zero for n<0. The Poisson integral of F_b is F.

At a Lebesgue point xi of F_b, this Poisson integral converges to F_b(xi) in every fixed Stolz cone. One may verify the angular assertion directly: for z in such a cone with delta=1-|z|, the Poisson kernel is bounded by C_A delta/(delta^2+t^2) in angular distance t from xi. Split the integral of |F_b-F_b(xi)| into |t|<delta and the dyadic arcs 2^j delta<=|t|<2^(j+1)delta. On arcs shorter than a fixed epsilon, the Lebesgue-point property bounds the integral by o(arc length), while the kernel weights sum geometrically; the remaining arcs contribute O(delta) times a fixed integrable function. Let delta tend to zero and then epsilon tend to zero. Thus non-tangential limits exist almost everywhere.

Apply this separately to f o pi, g o pi, h o pi. Their limits are nonzero almost everywhere: this follows already from the angular uniqueness lemma in section 3, applied to each nowhere-zero nonconstant or nonzero constant function. Therefore the inverse coordinate formulas give finite angular limits b,c,r almost everywhere. The source exterior constraints give b in cl(G), c in cl(G*).

## 3. Angular uniqueness without a growth assumption

Lemma. If a holomorphic F on Delta has non-tangential limit zero on a subset E of the unit circle of positive length, then F is identically zero.

Proof. Fix cones of a small positive aperture. For theta in E let M_j(theta) be the supremum of |F| on the cone at theta with |z|>1-1/j. These measurable functions decrease to zero. Egorov and inner regularity give a compact E0 subset E of positive length on which convergence is uniform. Consequently F tends uniformly to zero on the union of these cones as |z| tends to one. For sufficiently large r0, |F|<=1 on that union with |z|>r0.

Take r1>r0, r1>1/2, and let U be the union of |z|<r1 and the truncated cones based at E0, chosen so their lower pieces meet the disk. Then U is connected, F is bounded by some M>=1 on U, and F tends to zero at every point of E0 along U. No smoothness or conformal boundary theorem for U is needed.

Let v be the disk Poisson integral of the indicator of E0. At any boundary point z of U which is inside Delta, the angular interval centered at arg z of length proportional to 1-|z| does not meet E0: otherwise z would be in one of the cones. The disk Poisson measure of that interval has a uniform positive lower bound c>0, depending only on the cone aperture and r1. Therefore v(z)<=1-c on this part of the boundary. At the remaining boundary points, which belong to E0, F tends uniformly to zero.

For each positive integer N, the subharmonic function
  log(|F|/M)+N(v-(1-c))
has boundary limsup at most zero everywhere on U, and is bounded above by N. The bounded-domain maximum principle therefore makes it nonpositive throughout U. At a radial point p sufficiently close to a Lebesgue density point of E0, v(p)>1-c. Letting N tend to infinity forces F(p)=0. The same reasoning holds in an open neighborhood of p; the identity theorem proves F=0. This proves the lemma. The essential distinction is angular convergence; radial convergence alone is insufficient.

## 4. Properness forces a true source-boundary arrival

Fix an angle where all three finite limits exist. Suppose the limiting base P=(b,c) were in Omega. Since C is closed analytic there, P is in C. The proper finite normalization nu has a finite fiber over P, and sufficiently small neighborhoods of P have preimages contained in disjoint branch neighborhoods of that fiber. This follows from properness: otherwise a sequence outside those branch neighborhoods with images approaching P would have a convergent subsequence over P, contradiction.

The connected radial tail pi(r xi) must eventually lie in one of those neighborhoods, and shrinking the base neighborhoods shows it tends to one point s in S. A coordinate disk around s is evenly covered by pi. The lifted radial tail lies in one component of its preimage, where the inverse branch is holomorphic and continuous. It would consequently tend to an interior point of Delta rather than xi on its boundary. Contradiction. At least one of b,c is therefore on the corresponding source wall.

Notice what is NOT assumed: pi is not proper; neither coordinate projection is proper; no end is classified as a puncture; there is no global sheet bound. Only normalization properness over compact subsets of Omega and the local path lifting property of a covering are used.

## 5. Actual sheet and full source equations

The finite r limit is the limit of the canonical R, not a deck integer chosen at the endpoint. Continuity gives exp r=(b-a0)(c-conjugate(a0)). Choose any local logarithm L0 of that nonzero product near (b,c). Along a connected sufficiently late radial tail,
  R-L0=2pi i n
for one fixed integer n. The finite limit ensures this is a finite actual arrival sheet. The one-sided source regularity proved in M008 and the explicit integrable logarithms in N2b give V,V# continuous on every finite product boundary chart. Hence
  V(b,c)=H(b,c)r/(4pi),
  V#(b,c)=H#(b,c)r/(4pi).
Equivalently, the two full mixed-source equalities or the two branch-qualified corner arc integrals in N2b vanish on precisely this sheet. No mixed integral or moving endpoint is dropped.

For any fixed entire Q with Q o nu not identically zero, Q o nu o pi is holomorphic on Delta. At a finite angular arrival its angular limit is Q(b,c). If Q(b,c)=0 on a positive-length set, section 3 would make the pullback identically zero, contradiction. This proves generic avoidance. H and H# meet the hypothesis because both are nonzero on the chosen physical starting arc.

## 6. Real involution, probability and scope

The actual component is preserved by rho(z,w)=(conjugate(w),conjugate(z)): it carries the same physical wall germ, and irreducible continuation fixes the component. The normalization lifts this to an antiholomorphic involution tau fixing the real wall lift. The identity theorem gives R(tau s)=conjugate(R(s)). Lift tau to the universal cover fixing 0; the lift is an antiholomorphic disk automorphism fixing 0 and is an involution. After a rotation it is complex conjugation. Its boundary action preserves normalized Lebesgue measure.

Push normalized Lebesgue measure through the almost-everywhere limiting triple. This defines a probability mu on finite actual lifted arrivals, invariant under the displayed swap/conjugation. Let E_z be the face b in Gamma and E_w the face c in Gamma*. Their union has full measure, and their masses are equal. Hence
  mu(E_z)=mu(E_w)=(1+mu(E_z intersection E_w))/2 >= 1/2.

All bounded holomorphic polynomials in the compact coordinates f,g,h obey
  integral P(f_b,g_b,h_b) dmu = P(f(s0),g(s0),h(s0)).
This follows by the mean-value identity on circles and dominated convergence. A's separately derived exhaustion method yields the same type of relation without uniformization and additionally proves domination of each source-face marginal by original exterior harmonic measure.

The theorem is a global restriction on boundary arrivals of the actual S. It does NOT show these source correlations are incompatible, does not give positive arc pairings, does not assert every end is typical, and does not justify an integral of an unbounded source kernel by these bounded polynomial moments.

## First unpaid step and reproduction

The next unpaid implication is whether these coupled finite, sheet-controlled, generically nonvanishing actual arrival relations force incompatibility with the original unit-plane-wave density. No such incompatibility has been proved here.

Reproduce by checking f,g,h, the exact disk-cover hypothesis, the bounded Poisson proof, the direct angular-uniqueness barrier, normalization properness only over an interior compact set, and the actual one-sided source traces. All full classical theorem assumptions and the exact provenance limits are recorded above. Status: author derivation pending independent checking.



<!-- END EXACT ORIGINAL BYTES -->


---

# 部件 9: results/cb2d/CB2D-R001-20261016/lanes/B/SOURCE_ACTION_002.md

作用域：Scoped common action

<!-- BEGIN EXACT ORIGINAL BYTES -->

# R003/B: one real source-action value for all finite arrivals of the same S

RH_MODE=RETHLAS_ONLY. Author derivation, not independently reviewed. The
original fixed unit plane, actual q, both phases, full source integrals,
all resonant modes and the exact M004 component S are unchanged.

## Statement

Use G, Omega=G x G*, P=(z-a0)(w-conjugate(a0)), and the actual logarithm
cover X={(z,w,ell): (z,w) in Omega, exp ell=P}. Let U,U# be the two actual
phase fields on X. There is a holomorphic function Psi on X such that

    dPsi=alpha(U,U#),
    alpha(f,g)=g(f_z dz-f_w dw)-f(g_z dz-g_w dw).       (C1)

Normalize Psi=0 on the physical outer-wall germ used to construct S. Then

    Psi|S=0,              Psi#=Psi.                   (C2)

Here the lift of S to X is its canonical M004 lift. On the physical inner
wall Psi has a constant real value c_-. Every finite arrival with finite
actual ell has a unique one-sided trace of Psi, and that trace is zero.

In particular, for every such source-corner arrival there is an exact
quadratic source-action equality (C8) below. Its value is the SAME real
constant -c_- for every arrival of this S, with each actual integer turn
retained. For a mixed arrival the full characteristic action is (C6).

This is a necessary component-selection condition. It is not a sign law,
does not assert c_- is nonzero, and does not exclude the actual S.

## 1. Covering topology and exactness

Each planar Jordan exterior G has fundamental group Z, measured by winding
about a0; the conjugate exterior has its own positively oriented generator.
Thus pi_1(Omega)=Z². The induced map P_* is (m,n)->m+n, since each factor
has its corresponding winding. The exponential covering is the universal
cover of C*, so its pullback X is connected: P_* is onto. The fundamental
group of X identifies with ker P_*={(m,-m):m in Z}. Equivalently, lift an
Omega loop by continuing ell; it closes exactly when m+n=0, and an Omega
homotopy lifts uniquely. This explicitly identifies every X loop with an
integer multiple of the physical generator. No coordinate projection of
S, finite degree, or boundary regularity of S is involved.

The physical map x -> (z,conjugate(z),log|z-a0|²) sends an exterior loop
around the inner material to (1,-1), hence represents that generator.

Direct differentiation gives d alpha(f,g)=
-2(g f_zw-f g_zw)dz wedge dw. The Helmholtz equation
f_zw=-(k²/4)f therefore proves alpha(U,U#) is closed on X. On the
physical inner-wall trace U=U#=0, so alpha=0. Approximate that wall by
smooth exterior parallel loops. The actual fields are C1 to the wall and
the integrals of alpha tend to zero. All these loops represent the same
generator, and closedness makes their period equal. Thus the generator
period is exactly zero, and every closed-path integral in X is zero.

Path integration from one point now defines a global holomorphic primitive.
This is a direct exactness proof, not an invocation of a simply connected
cover that X does not possess. It uses the complete actual inner zero wall.

## 2. Exact value on S, physical reality and reflection

At every point of the canonical lift S, both U and U# vanish. Therefore
alpha(U,U#) vanishes as an ambient covector there, and the pullback dPsi
is zero. Since S is connected, Psi is constant on S. Set that constant to
zero using its physical starting germ.

On physical x,y, write j=Im(conjugate(U) grad U). The characteristic
identity d_minus f=i(f_x dy-f_y dx) gives

    alpha(U,U#)=-2(j_x dy-j_y dx).                    (C3)

It is real. Consequently Psi is real along every physical exterior path
from the starting wall. Its source-wall trace is therefore a real constant
c_-, because alpha=0 tangentially there. There is no proof that c_-=0.

The involution on X is

    j_X(z,w,ell)=(conjugate(w),conjugate(z),conjugate(ell)).

It is well-defined because P#=P. Under this involution the two fields are
exchanged and the operation d_minus changes sign. These two signs cancel:

    conjugate(j_X^* alpha(U,U#))=alpha(U,U#).

Thus Psi#-Psi is constant. It vanishes on the real starting germ by the
chosen normalization, so Psi#=Psi everywhere. Reflected arrival actions
are conjugate; (C2) makes both equal zero. This does not produce a norm.

## 3. The regularity actually needed at finite arrivals

Fix any finite lifted closure point (z_b,w_b,ell_b), including a source
corner. Since a0 is strictly inside the material, P is nonzero there. A
local logarithm L0 of P is smooth across that point; ell_b selects one
integer sheet. In that chart U=V-H(L0+2pi i n)/(4pi), and similarly for
U#. The full source construction supplies C1 one-sided extensions of U,U#
in the product of exterior closures. M008 proves even C2; only C1 is needed
here. Thus all coefficients of alpha(U,U#) extend continuously and are
bounded in a sufficiently small chart.

A smooth boundary has local bi-Lipschitz flattening to a half-plane. The
product of two such charts, or a boundary chart and an interior disk, is
locally uniformly path-connected: two points of the open product can be
joined inside a slightly larger chart by a path of length at most a fixed
constant times their Euclidean distance. One can construct the path by
straight segments in flattened coordinates and move boundary segments an
arbitrarily small distance inward. A primitive difference is the integral
of alpha on that path. The bounded-coefficient estimate makes Psi locally
Lipschitz on the open product and hence gives a unique continuous extension
to its closure.

This proves the trace for arbitrary approaches, including tangential
sequences and corners; no rectifiable arrival path in S is required.
If ell tends to finite ell_b, its local integer sheet is eventually fixed.
Therefore any finite, finite-sheet arrival sequence from S satisfies

    Psi_e(z_b,w_b,ell_b)=0.                            (C4)

Applied to A's finite-sheet arrival support, this is a pointwise trace
conclusion at almost every arrival. It does NOT integrate dPsi against
an arrival probability measure, orient that measure, or transport a period
through a weak limit. No uniform integrability of source terms is inferred.
The zero trace itself is integrable because it is identically zero; separate
unbounded pieces of a source-action expression need their own estimates.

## 4. Full mixed characteristic action

Consider a finite arrival (b,w0,ell0), b=gamma(t), w0 in G*. Begin at the
physical source corner (b,conjugate(b)) and choose a path chi in the
w-exterior closure to w0 whose winding yields the ACTUAL ell0. One may
take its interior except at the initial point, with a short smooth departure
from the source wall. Along the path define the complete traces

    f_b(w)=U^{ee}_e(b,w),     g_b(w)=U^{#;ee}_e(b,w),

continued on that same path. Explicitly the N2b traces retain

    f_b=U^{ie}(b,w)-(i/2)A_t[q](b,w),
    g_b=U^{#;ie}(b,w)-(i/2)A_t[conjugate(q)](b,w),     (C5)

with the actual common deck contribution where applicable. Both mixed
source integrals, including their regular E terms and the original plane,
remain in (C5). Because dz=0, the primitive difference is exactly

    -c_- = Psi_e(b,w0,ell0)-Psi_e(b,conjugate(b),physical)
         = integral_chi [f_b dg_b-g_b df_b].          (C6)

At an actual arrival both endpoint values are zero, so (C6) also equals
2 integral_chi f_b dg_b. This is a signed bilinear action. It is not an
integral of |f_b|²: away from the physical diagonal g_b is not conjugate(f_b).
Changing the path by a physical-generator loop does not change (C6), since
the primitive is global. Changing its total deck changes the specified
arrival and is not permitted.

The reflected w-source-face formula follows by conjugating (C6) with
j_X and exchanging the characteristic coordinates. It gives the same real
number -c_- for the reflected actual arrival.

## 5. Source-corner action with all actual integer turns

Let an arrival have base (gamma(t),conjugate(gamma(u))). Extend gamma and
q periodically to the real line. Choose the unwrapped final t=t_lift so
that the oriented source path from u to t_lift represents its actual
logarithmic sheet. This integer is fixed by ell0, not by a subsequent
choice designed to solve the equations.

Along that path, for every intermediate v, define

    A(v)=integral_u^v J((gamma(v)-gamma(s))
                    (conjugate(gamma(u))-conjugate(gamma(s))))q(s)ds,
    B(v)=integral_u^v J((gamma(v)-gamma(s))
                    (conjugate(gamma(u))-conjugate(gamma(s))))
                    conjugate(q(s))ds.               (C7)

The exact corner trace is U=(i/2)A(v), U#=(i/2)B(v) on this path.
This identity starts at zero at v=u and remains correct through every
full source turn by the original Hankel deck rule. A full positive turn
adds -H to A and -H# to B at its endpoint. Intermediate terms also change;
one may not insert only a final integer correction into the action.

Since dw=0, substitution in alpha gives the concrete global relation

    A(t_lift)=B(t_lift)=0,
    -1/4 integral_u^{t_lift} [B(v) A'(v)-A(v) B'(v)]dv
                = -c_- in R.                        (C8)

The left side is the SAME number for every finite, finite-sheet corner
arrival of the same S. This last assertion uses connectedness of S and
global exactness, not independent arbitrary corner choices.

The moving endpoints are not hidden in notation: with tau(v)=gamma'(v),

    A'(v)=q(v)+tau(v) integral_u^v partial_z J_{gamma(s)}
                         (gamma(v),conjugate(gamma(u)))q(s)ds,
    B'(v)=conjugate(q(v))+tau(v) integral_u^v partial_z J_{gamma(s)}
                         (gamma(v),conjugate(gamma(u)))conjugate(q(s))ds.

These include both local densities and the complete nonlocal derivative
terms. The endpoint kernel equals J(0)=1. Thus (C8) is exactly the full
source-cut quadratic formula, not a fixed-endpoint approximation.

## 6. What is new and what remains unpaid

The local corner equations A(t_lift)=B(t_lift)=0 do not by themselves
encode a signed area of the preceding cumulative source potentials. The
same connected actual component imposes the common real action (C8), and
analogously (C6) at mixed arrivals. These formulas can be added pointwise
to the A/M finite-sheet arrival support without an arrival-length estimate.
They do not require a finite set of arrivals or a smooth limiting boundary.

The distinction between common zeros and a common primitive value is real.
For the positive-frequency toy field

    u(x,y)=sin(a x) exp(i b y),  a,b>0,  a²+b²=k²,
    u#(x,y)=sin(a x) exp(-i b y),

direct differentiation gives the entire primitive

    Psi_toy(x,y)=b x-(b/(2a))sin(2a x),
    dPsi_toy=alpha(u,u#).

All lines x=m pi/a consist of common zeros, but their primitive values
are b m pi/a and differ. This tests the implication that endpoint common
zeros automatically have one action value. It is not an actual scattering
field, has no compact Jordan source, and is NOT a counterexample to the
original target. It only establishes that the new action equality is
additional component information rather than a consequence of two scalar
endpoint values alone.

No sign is established for (C6) or (C8), and the original nonzero pairing
N=||F||²/(2pi)>0 does not supply one: its mixed symmetric Green form beta
has the already balanced period law in SOURCE_FLUX_DRAFT_001.md, whereas
alpha(U,U#) has zero physical period. Conjugation exchanges these signed
actions and leaves their reality condition; it does not produce positivity.

The first unpaid implication is that the original plane-wave source cannot
support the full actual finite-arrival set with one common real action
(C6)-(C8), together with its two phase-value equations and A's coupled
moment/marginal conditions. No proof or sign estimate establishes that
incompatibility yet. In particular a current primitive cannot be promoted
to a uniqueness theorem merely by naming it.

## 7. Dependencies and reproduction

Bearing proofs: assigned R002 N2b full source-cut construction, I complete
product source, M004 actual lift, M008 C1 trace regularity, and L's scoped
audit. A/BOUNDARY_MEASURE_001.md was read in full to state its conditional
pointwise consumer; this author argument does not independently certify
A's measure theorem or import its external sources.

Native query 002 returned no applicable result and no returned theorem is
imported. All proof steps above are direct topology, differentiation,
path integration and the full local source identities. Reproduce the
cover's kernel subgroup, evaluate its generator period, fix the outer-wall
normalization, and insert (C7) before differentiating. No whole-problem
verification or numerical calculation is performed.


<!-- END EXACT ORIGINAL BYTES -->


---

# 部件 10: results/cb2d/CB2D-R001-20261016/math/M_ACTION_DECK_COCYCLE_002.md

作用域：Scoped deck relation

<!-- BEGIN EXACT ORIGINAL BYTES -->

# M / R003 / exact quadratic deck law for the source action

Author derivation, RH_MODE=RETHLAS_ONLY. This is a scoped calculation on B's actual logarithm cover, not an exclusion theorem. Both phases and the original q are fixed. No source coefficient is changed.

## Statement

Let X={(z,w,ell) in G x G* x C: exp ell=(z-a0)(w-conj(a0))}, with deck map T_n adding 2pi i n to ell. Write
  alpha(f,g)=g(f_z dz-f_w dw)-f(g_z dz-g_w dw),
  omega=alpha(U,U#),
  gamma=alpha(U,H#)-alpha(U#,H),
  theta=alpha(H,H#).

The actual source laws are U o T_n=U-i n H/2 and U# o T_n=U#-i n H#/2. There exist primitives Psi, Sigma on X and an entire primitive T on C^2, with
  dPsi=omega, dSigma=gamma, dT=theta.
Choose a physical inner source point P0 as a one-sided basepoint, T(P0)=Sigma(P0)=0, and normalize Psi on the actual outer component as in B/SOURCE_ACTION_002. Then Psi(P0)=c_- is real. There are real constants A,B, fixed by the actual source and this normalization, such that for all integers n,
  Sigma o T_n = Sigma - i n T + i n A,
  Psi o T_n = Psi - i n Sigma/2 + n^2(A-T)/4 + i n B.       (M.1)

Thus the deck cocycle is quadratic, not cubic. The constants cannot be chosen away while keeping the displayed normalizations.

Equivalently, K=T-A and J=Sigma-2B give
  J o T_n=J-i n K,
  Psi o T_n=Psi-i n J/2-n^2 K/4.                          (M.2)

The quantities K and J are real under the actual swap/conjugation involution. These are exact transformation identities, not positivity statements.

## Dependencies and hypotheses

B/SOURCE_ACTION_002 was fully read. Its exactness proof is reconstructed here where needed: pi_1(X)=ker[(m,n)->m+n]=Z, generated by a physical exterior loop. U and U# solve f_zw=-k^2 f/4 on X, vanish on the full physical inner wall, and have C1 one-sided traces. H,H# are entire Helmholtz solutions. The original physical source pairing is
  integral_Gamma q H# ds = integral_Gamma conjugate(q) H ds = -N,
  N=||F||^2/(2pi)>0.
The equality of these two integrals, rather than their nonzero magnitude, is the input used below. It must not be replaced by a pointwise sign.

These source facts are from the fully read R002 I product source, M004, M008 and N2b proofs; their precise historical review scopes remain unchanged. The statement is conditional on this fixed actual-source construction. No new external theorem beyond path integration and elementary covering topology is imported.

## Proof

For Helmholtz solutions f,g, direct differentiation gives
  d alpha(f,g)=-2(g f_zw-f g_zw) dz wedge dw=0.
Consequently all three forms are closed. Theta is entire on C^2, which is contractible, and has an entire primitive T obtained by integration along paths (or radial segments); path independence follows by the homotopy/Stokes argument.

For omega, the physical-generator period vanishes by approximation to the inner wall, where U=U#=0. For gamma, the physical tangential formula on that wall is
  gamma = i(H# q-H conjugate(q)) ds.
Its period is i(-N+N)=0. The C1 traces justify the parallel-loop limit. Every X period is an integer multiple of these generator periods. Therefore omega and gamma have globally single-valued holomorphic primitives on X. Their finite source traces follow from the bounded-coefficient local path argument in B/SOURCE_ACTION_002.

The exact deck transformation of the forms is
  T_n^*gamma = gamma-i n theta,
  T_n^*omega = omega-i n gamma/2-n^2 theta/4.             (M.3)
The first identity uses alpha(H#,H)=-alpha(H,H#), and the second follows by bilinearity. There is no cubic differential term.

For n=1, integration of (M.3) yields constants a,b with
  Sigma o T_1-Sigma=-i T+a,
  Psi o T_1-Psi=-i Sigma/2-T/4+b.                       (M.4)
Since T is single-valued on the base, iteration gives, initially for positive n,
  Sigma o T_n=Sigma-i n T+n a,
  Psi o T_n=Psi-i n Sigma/2-n^2 T/4
                         -i a n(n-1)/4+n b.            (M.5)
Substitution into the one-step recursion proves the same formula for all integers, including negative ones.

The actual involution rho sends ell to conjugate(ell) and exchanges z,w with conjugation. It conjugates T_n to T_-n. The sign from d_minus and the sign from swapping the two fields cancel, so omega#,gamma#,theta# equal themselves. With the chosen real base normalizations, Psi#,Sigma#,T# equal Psi,Sigma,T.

At P0, (M.5) gives Sigma(T_n P0)=n a. Reflection gives Sigma(T_-n P0)=conjugate(Sigma(T_n P0)), hence -a=conjugate(a). Write a=i A, with A real. The corresponding Psi values are
  Psi(T_n P0)=c_-+A n(n-1)/4+n b.
Conjugating and replacing n by -n gives Re b=A/4. Write b=A/4+i B with B real. Substitution into (M.5) proves (M.1) and then (M.2).

The constants have actual source-loop definitions:
  i A=integral_lambda gamma,
  A/4+i B=integral_lambda omega,
where lambda is a lifted positive deck loop based at P0, interpreted by one-sided boundary limits. Two such paths differ by a closed X loop and therefore give the same integrals. They are not adjustable density parameters. At P0 the formulas also show the parity
  Re Psi(T_n P0)=c_-+A n^2/4,
  Im Psi(T_n P0)=n B.

## Exact diagnostic boundary of this calculation

The nonzero optical/source number N proves neither A!=0 nor B!=0 by the preceding argument. It cancels in the physical gamma period. Evaluating the two actual source-loop integrals is a further task. In particular one cannot replace A or B by N just because N already appears in the symmetric Green form beta: gamma has a different antisymmetric pairing.

On the actual lifted S, Psi=0. This does not set J or K to zero and does not eliminate n from the original phase equations. The single-valued algebraic combinations one can form from (M.2), such as 4K Psi-J^2, merely encode this cocycle; they are not a new source exclusion and are not promoted as a main result.

## First unpaid implication and reproduction

The first unpaid implication for the full chain is that the complete original-source boundary arrivals, with both zero values and one common real action, are incompatible with the coupled arrival measure. This draft pays only the exact deck bookkeeping inside that chain.

Reproduce by expanding (M.3), computing the two physical periods, summing (M.4) over n, and imposing reflection at the physical basepoint. No numerical result, fitted parameter, finite-sheet assumption or unbounded-boundary integral is used. Status: author-side scoped proof, pending independent check.



<!-- END EXACT ORIGINAL BYTES -->


---

# 部件 11: results/cb2d/CB2D-R001-20261016/math/M_GENERIC_SOURCE_ARRIVALS_003.md

作用域：Scoped same-angular genericity

<!-- BEGIN EXACT ORIGINAL BYTES -->

# M / R003 / generic source phase and zero physical-diagonal arrival mass

This is an author addendum to the angular arrival measure. It is not an independent new boundary-jet theorem and does not claim N2 exclusion.

## Statement

Use the original actual nested configuration and the PARTICULAR angular measure mu constructed in M_ANGULAR_ARRIVALS_001. Then A's harmonic-measure domination holds for this same mu. In addition:
1. On its z-source face, q(z) is nonzero mu-almost everywhere.
2. For every fixed real phase alpha, the subset of that face where Re(exp(-i alpha) q(z))=0 has mu-measure zero. A countable list of phases may be excluded simultaneously; this is not an uncountable simultaneous claim.
3. H and H# are nonzero at mu-almost every arrival, and the physical source diagonal {(b,conj(b),ell): b in Gamma} has mu-measure zero.

These statements allow mixed arrivals and arbitrary off-diagonal source corners. They do not make the two source phases proportional or make an arc action positive.

## Dependencies

The complete R001 math/B/BOUNDARY_JET_PROOF_001.md, ROOT_TWO_PHASE_CONTACT_001.md and ROOT_ERRATA_001.md were reread in this workspace. Only B sections 1-5 and its explicit every-fixed-phase nontriviality are used here. Its self-contained conformal flattening, reflected bounded-potential Carleman estimate, finite boundary jet and normal-quotient proof show that each real projected actual normal has finitely many zeros. This is historical reuse, not a new finding. No C033 accepted label is used.

The complete R002 M_DIAGONAL_CORNER_BARRIER_008 was reread. Its source C2 regularity, expansion q/2(t_z+t_w+2i delta)+O((t_z+t_w+|delta|)^2), and H-nonzero sheet identification are used exactly as stated. It remains a historical author proof with no inherited independent promotion. The original A/M drafts and their exact frozen audit scopes must be distinguished.

## Proof

Let b be any nonnegative continuous function on Gamma, and u_b its bounded harmonic extension to G, continuous at infinity. The composition u_b(z(pi(zeta))) is bounded harmonic on the disk. At almost every angle, the actual finite z-limit exists. Its boundary value is u_b(z_b), including b(z_b) on the source face. Bounded convergence and the disk mean-value identity give
  integral u_b(z_b) dmu = u_b(z0).
The non-source-face contribution is nonnegative. Thus the z-face marginal nu_z is dominated by omega_G^{z0}, precisely as in A. The reflected formula holds on the other face. This proves the domination for the SAME angular measure; it does not identify it with every exhaustion weak limit.

The ordinary harmonic measure has no point atoms. Here is a direct argument avoiding an imported smooth-density theorem. Invert G plus infinity to a bounded smooth Jordan domain Y. For a selected boundary point a choose R greater than the diameter of cl(Y) and let
  v_epsilon(y)=log(R/|y-a|)/log(R/epsilon).
On Y outside the epsilon disk, v_epsilon is positive harmonic and equals one on that circle. If 0<=b_epsilon<=1 is continuous boundary data supported in the epsilon neighborhood of a, its harmonic extension is at most v_epsilon outside that neighborhood, by the maximum principle. At a fixed interior pole y0, the bound tends to zero as epsilon tends to zero. Taking b_epsilon equal to one on a smaller neighborhood and using regularity of the representing Borel measure gives omega_Y^{y0}({a})=0. Inversion preserves the asserted harmonic-measure identity. Hence every finite subset of Gamma is omega_G^{z0}-null.

For each FIXED alpha, the original real field Re(exp(-i alpha)U) is nontrivial, because its nondecaying incident cosine cannot be canceled on the entire far exterior by the O(r^-1/2) scattered field. R001 B's full finite-order proof makes the zeros of its real normal trace finite on the compact original wall. Domination and the preceding nonatomicity make that finite set nu_z-null. The complex zero set of q is a subset of the alpha=0 zero set. This proves assertions 1 and 2.

By the angular Privalov argument, H and H# are nonzero almost everywhere for this particular mu, since neither vanishes identically on the actual S. At a physical-diagonal source arrival, assertion 1 and this genericity would give q(b) H(b,conj(b))!=0 except on a mu-null set. But M008 excludes every such physical-diagonal point from the closure of the actual component in G x G*. Actual arrival points lie in that closure, a contradiction. Thus the physical source diagonal is mu-null.

## Scope and first open implication

The improvement is an almost-everywhere genericity statement for the global arrival measure, using already proved finite-phase zeros and the actual diagonal barrier. It does NOT claim that all exceptional ends are absent, that every A weak limit has H-zero avoidance, or that a corner has zero mass when its two source points differ.

The first unpaid implication remains: the complete original-source boundary relations, including the common action and these coupled generic arrivals, exclude the actual N2 component. No such exclusion is established.

Reproduce by bounded harmonic pullback, the logarithmic point-capacity barrier, the exact R001 real-phase normal-zero theorem, and M008 at its actual physical diagonal only. Status: author addendum pending independent checking.



<!-- END EXACT ORIGINAL BYTES -->


---

# 部件 12: results/cb2d/CB2D-R001-20261016/math/M_MIXED_COLLAR_004.md

作用域：Scoped mixed collar

<!-- BEGIN EXACT ORIGINAL BYTES -->

# M / R003 / almost-everywhere regular mixed-source branch collar

RH_MODE=RETHLAS_ONLY. New author theorem on the SAME actual M004 component. This is a legal one-sided boundary-collar result; it does not continue the physical field through a smooth material wall and is not N2 exclusion.

## Exact statement

Keep the original hypothetical strict nested pair, actual source functions, proper determinant
  D=V H#-V# H,
normalization nu:S->C, canonical R, and the particular angular measure mu of M_ANGULAR_ARRIVALS_001. There is a fixed integer m>=1 and the globally defined holomorphic function
  F=partial_z^(m-1) D on Omega=G x G*
such that
  F|S=0,
  (partial_z F)|S and (partial_w F)|S are not identically zero.

At mu-almost every finite arrival, both F_z and F_w have NONZERO one-sided values. In particular at almost every mixed arrival (b,c,ell_b), b in Gamma and c in G*, the actual component has the following local collar.

There are a small source-wall arc Gamma_0 about b, a connected one-sided exterior neighborhood Z_e of that arc, and a function phi holomorphic on Z_e and C-infinity up to Gamma_0, with phi(b)=c, phi'(b)!=0 and phi(Z_e union Gamma_0) contained in G*. The graph w=phi(z) lies in the SAME actual component C and has its unique regular normalization lift. For one fixed actual local integer n,
  R(z)=L0(z,phi(z))+2pi i n,
  U_n(z,phi(z))=U#_n(z,phi(z))=0
throughout this collar. The integer is the one carried by the arriving branch; it is not selected afterward. All finite boundary points of this collar satisfy the full two source equations and the same action Psi=0.

The reflected assertion holds at a w-source mixed arrival. At corners the nonvanishing F_z,F_w conclusion still holds almost everywhere, but this theorem does NOT assert that the intersection of the two exterior inequalities is a regular one-sided collar. Arbitrary tangencies and disconnected local intersections there are retained. The theorem also does not assert positive mixed-face mass: both faces can have mass concentrated on off-diagonal corners.

## Dependencies

1. M004's actual component and I's proper determinant, with nonzero actual H on an initial physical outer-wall germ. These full proofs were read; no coordinate projection properness is added.
2. N2b and M008's actual source kernels have C-infinity one-sided extensions at all finite product-boundary points. The localized single-log proof transfers repeated Cauchy derivatives onto smooth densities and is uniform in the other characteristic variable. This regularity was fully read and reconstructed in R1's exact earlier scope; the new use of arbitrarily high but FIXED finite derivatives is explicitly paid by that same integration-by-parts argument, not by an analytic source-wall assumption.
3. M's direct no-growth angular uniqueness proof on the disk cover. The following extension of its use is proved below.
4. For the last common-action sentence only, B/SOURCE_ACTION_002 and its continuous finite-sheet trace. The collar theorem itself does not need the action primitive.

No new external theorem is imported: the smooth implicit-function theorem and elementary holomorphic identity theorem are used in their local forms. A finite-order reflection extension for the smooth implicit step is given explicitly.

## 1. A fixed global differential function detects the actual component

Choose a regular point of the initial physical outer-wall complexification away from other local determinant components. Its curve has the form w=s(z), with s'(z)!=0: on a physical arclength parametrization the derivative is conjugate(tau)/tau. Let t=w-s(z). In the holomorphic coordinates (z,t), the nonzero holomorphic D vanishes on t=0. Its Taylor expansion in t has a finite least nonzero coefficient. Choose the point on this germ where that coefficient is nonzero. Then in a neighborhood
  D=a(z,w) t^m,  a!=0,  m>=1.
This requires only a nonzero holomorphic determinant and the smooth analytic actual starting germ, not an analytic inner wall or a finite global degree.

Apply partial_z at fixed w exactly m-1 times. The result F has leading transverse term
  F=m! a (-s')^(m-1) t + O(t^2).
Consequently F vanishes on this germ and both F_z,F_w are nonzero there. The global pullback F o nu is holomorphic on connected S and vanishes on an open set, so it vanishes everywhere. The two derivative pullbacks are holomorphic and not identically zero. They have actual C-infinity one-sided finite boundary traces since F is a finite derivative of D.

The case m=1 is included. No claim is made that D itself is reduced everywhere or that its first gradient is nonzero on C.

## 2. Angular genericity for holomorphic source functions with finite traces

The argument for an entire test Q extends as follows. Let Q be holomorphic on Omega and have a continuous one-sided extension at every finite product-boundary point. If Q o nu is not identically zero, then the angular limit of Q o nu o pi at each finite good arrival is Q_e(b,c). The composition is a holomorphic disk function, with no assumed growth bound. If its boundary value vanished on a positive-measure set, the direct Privalov lemma would make it identically zero. Hence its zero arrival set is null.

Apply this to Q=F_z and Q=F_w. Their two null sets may be discarded simultaneously. This proves the asserted noncharacteristic finite boundary values. It is important that Q is an actual globally defined holomorphic derivative on Omega; a merely smooth boundary expression would not qualify.

## 3. One-sided implicit graph at a mixed arrival

Fix a good mixed arrival with z=b on Gamma and w=c strictly in G*. Choose a small disk W about c whose closure is in G*, and a tubular chart (s,t) near b with G on t>0. F(z,w) is holomorphic for t>0, w in W, and smooth up to t=0, holomorphic in w there. Its complex derivative F_w(b,c)!=0 makes the real derivative with respect to the two real coordinates of w invertible.

For precision the implicit-function step does not require analytic continuation through Gamma. For any prescribed finite r, extend F across t=0 by
  F_ext(s,t,w)=sum_{j=1}^{r+1} c_j F(s,-j t,w), t<0,
where the constants solve
  sum c_j (-j)^ell=1,  0<=ell<=r.
The Vandermonde system is invertible. This gives a C^r extension after shrinking the tubular chart; it preserves holomorphy in w because all coefficients and source-chart arguments are independent of w. A C1 extension suffices for the real implicit-function theorem, yielding a unique local graph w=phi(z) in a full real z-neighborhood. Restrict it to the actual exterior side.

On that side F is holomorphic in z,w. Differentiating the implicit relation in conjugate z gives phi_conjugate(z)=0, so phi is holomorphic. Differentiating repeatedly and using the nonvanishing F_w and smooth one-sided derivatives of F proves every derivative of phi extends continuously to the wall; equivalently apply the C^r construction and uniqueness for each r. Thus phi is C-infinity up to a smaller common source arc. Moreover
  phi'(b)=-F_z(b,c)/F_w(b,c)!=0.
Shrink to a connected one-sided disk Z_e and keep phi(Z_e union Gamma_0) inside W.

This construction proves a graph through the arriving point; it has not yet asserted that every graph point belongs to the actual component. That is proved next.

## 4. The graph really is the same actual lifted branch

The angular radial tail gives interior points of the actual C tending to (b,c). At all sufficiently late points F_w remains nonzero. Since F=0 on C, the one-dimensional analytic component agrees locally there with the unique smooth complex graph F=0; a proper analytic subset of a complex one-dimensional graph is discrete, whereas C is one-dimensional. Its normalization is locally the graph itself. In particular the actual source zero equations hold on an open subset of the z-parametrized graph.

Take a local logarithm L0 of P over the small product chart. The actual finite R arrival makes R-L0 a fixed 2pi i n along a connected sufficiently late tail. The functions
  U_n(z,phi(z))=V(z,phi(z))-H(z,phi(z))[L0(z,phi(z))+2pi i n]/(4pi)
and its full second-phase companion are holomorphic on the connected Z_e. They vanish on the preceding nonempty open subset, so they vanish identically throughout Z_e. Likewise D vanishes on the entire graph. It belongs to the same irreducible C because it is connected and shares that open branch; no other determinant component is substituted.

The graph is nonsingular and furnishes its actual normalized lift. Identity continuation identifies the canonical R with L0+2pi i n throughout it. The full one-sided source traces give the equations on Gamma_0 as well. In particular, writing z=gamma(t) on that arc, N2b retains
  U^ie(gamma(t),phi(gamma(t)))-(i/2)A_t[q]=0,
  U#^ie(gamma(t),phi(gamma(t)))-(i/2)A_t[conj(q)]=0,
with their actual common deck term if the chosen reference chart needs it. Differentiation along t retains both endpoint densities and all derivatives of the mixed and arc potentials; nothing is replaced by a local q-only equation.

B's globally defined Psi is zero on C's canonical lift and has a continuous finite-sheet trace. Therefore its same zero value holds on this entire source boundary arc. This is a pointwise conclusion, not an integral of dPsi against a probability measure.

## 5. What this pays and what it does not

Previously an almost-everywhere finite arrival could a priori be merely a nonisolated boundary accumulation. At a mixed source face, the actual source determinant and Privalov argument now give a legitimate smooth one-sided graph collar on the same zero component, with the full original jump and sheet data. This is additional regularity derived from the actual object, not a hypothesis about all ends.

This does not analytically extend phi through a nonanalytic Gamma, impose a Schwarz function on Gamma, identify the image curve with a physical zero wall, or erase the nonlocal Helmholtz reflection terms. In particular the reflected arrival remains on the other source face rather than on a physical diagonal.

Two unpaid cases remain within the single global source-exclusion obligation: whether the full mixed-arc relations on such collars are impossible for the original source, and whether arrival mass can instead sit entirely on off-diagonal corners. They are cases of one first open arrow, not two asserted solutions.

## Reproduction and first open arrow

Check local factorization at the ACTUAL physical germ; choose one fixed derivative F; apply no-growth angular uniqueness to its two global derivatives with actual finite traces; use the explicit finite-order smooth extension and local implicit graph; continue the two exact zero equations on the connected one-sided graph without crossing the source wall.

First open arrow: the complete actual unit-plane-wave source relations on these coupled, generically regular arrivals imply that the hypothetical N2 component cannot exist. Status: new author theorem pending independent review.



<!-- END EXACT ORIGINAL BYTES -->


---

# 部件 13: results/cb2d/CB2D-R001-20261016/math/M_CORNER_ORIENTATION_005_v2.md

作用域：Final reviewed C2 version

<!-- BEGIN EXACT ORIGINAL BYTES -->

# M / R003 / almost-everywhere orientation of actual off-diagonal corner arrivals / v2

Author revision v2, RH_MODE=RETHLAS_ONLY. The original v1 remains frozen. This version retains one fixed C2 real extension and C2 graph/h, which suffice for the orientation, countability, Lipschitz epigraph and actual-sheet conclusions. It does not use the reviewer-authored C-infinity extension supplement. This extends M_MIXED_COLLAR_004 at corner arrivals. It preserves arbitrary tangencies, infinite source intersections and the actual finite arriving sheet. It is not a general N2 exclusion.

## Statement

Use the particular angular arrival measure mu and the fixed holomorphic derivative F from M_MIXED_COLLAR_004. Parameterize the original source Gamma counterclockwise by arclength gamma, tangent tau=gamma', and outward-to-fluid normal nu=-i tau.

At mu-almost every source-corner arrival
  (z,w)=(gamma(t),conjugate(gamma(u))),
one has F_z F_w!=0 and the precise orientation condition
  - F_z tau(t) / [F_w conjugate(tau(u))] is a negative real number.    (O.1)
Equivalently F_z tau(t)/(F_w conjugate(tau(u))) is positive real.

Thus the local source-parameter correspondence is orientation reversing: if its derivative is denoted lambda=du/dt, then lambda<0. The two exterior sides are compatible. Transverse source-face intersections and the incompatible tangent orientation carry zero angular-arrival mass.

At such a good corner, a local C2 real implicit graph w=phi(z,conjugate(z)) describes the component in the actual product. Its actual parameter domain can be taken as
  t_normal > max(0,h(s)),
for a C2 real h with h(s0)=h'(s0)=0, after tubular coordinates z=gamma(s)+t_normal nu(s). This is a connected Lipschitz epigraph, even when h has infinitely many zeros or infinite-order tangencies. On the actual domain phi is holomorphic, and both original source phases and the common action retain their fixed arriving sheet throughout its connected local branch.

This asserts neither a smooth collar across BOTH source walls nor analytic continuation through either wall. It does not exclude positive mass on off-diagonal corners.

## Dependencies and exact measure input

M_MIXED_COLLAR_004 supplies the fixed global F, its finite smooth source traces, F|S=0 and F_z,F_w nonzero at almost every angular arrival. Its derivative-genericity argument applies to corners as well as mixed points. The angular measure is realized by connected radial paths on the universal cover.

A's harmonic-measure domination for this same angular measure, explicitly proved in M_GENERIC_SOURCE_ARRIVALS_003, implies that each individual z-source point has zero arrival mass. The latter file gives a direct logarithmic point-capacity proof, so no smooth Poisson-density theorem is imported. Countable source sets are therefore null. This nonatomicity, and not arclength absolute continuity, suffices below.

Only local C-infinity implicit functions, connectedness of an interval and countability in a second-countable space are additionally used. All source data remain the actual fixed-source data.

## 1. Local real graph without crossing the source for the PDE

Fix a good finite corner, so F_z,F_w are nonzero there. The actual F is smooth on the one-sided product closure and holomorphic in its interior. In tubular coordinates for both boundaries, finite-order normal reflection extensions as displayed in M_MIXED_COLLAR_004, applied successively in the two normal coordinates, give a C^r real extension for any fixed finite r. Its boundary jets are exactly those of the actual function.

Choose r=2 once and use that fixed real extension throughout the chart. At the corner, its real w-Jacobian is multiplication by F_w, because F_conjugate(w)=0 is a one-sided limit of the interior Cauchy-Riemann identity. It is invertible. The real C2 implicit-function theorem gives one fixed C2 graph w=phi(z,conjugate(z)). No higher regularity of this chosen extension outside the actual product is inferred. Its differential at the corner is complex linear:
  Dphi(delta z)=-(F_z/F_w) delta z.                    (O.2)
The antiholomorphic differential is zero at that point because F_conjugate(z)=F_conjugate(w)=0 there.

The extension is only a device for a real graph. Wherever z is in G and phi(z) is in G*, F is the original holomorphic function; on that open set phi is holomorphic. Actual points of C near the corner lie on this unique graph. No extended value outside G x G* is treated as a physical or holomorphic field.

## 2. Transverse corner pairs form a null set

Consider the smooth map of the two real source parameters
  K(t,u)=F(gamma(t),conjugate(gamma(u))).
At a zero, its two real differential columns are
  F_z tau(t),  F_w conjugate(tau(u)).
If their real Jacobian is invertible, that zero pair is isolated by the real inverse-function theorem. All such isolated zero pairs form a countable subset of the compact parameter torus: each has a basis neighborhood containing no other zero, and a countable basis distinguishes them. Their z-projections are countable, so their angular-arrival mass is zero.

At every remaining good corner, the two nonzero columns are real-linearly dependent. Thus the number
  lambda=-F_z tau(t)/(F_w conjugate(tau(u)))
is real and nonzero. This is exactly the derivative du/dt that would match the two source tangents in (O.2). The next step determines its sign for almost every actual arrival.

## 3. The incompatible sign permits only countably many path-accessible contacts

Suppose lambda>0 at a good corner. Let s be source arclength near its z-point and t_normal the outward tubular coordinate. Let delta_*(w) be signed distance to the conjugate source, positive in G*. Define
  a(s,t_normal)=delta_*(phi(gamma(s)+t_normal nu(s))).

At the corner, (O.2) gives
  Dphi(nu(t))=-i lambda conjugate(tau(u))
             =-lambda conjugate(nu(u)).
Therefore a_t=-lambda<0. After shrinking, a_t remains strictly negative. The real implicit-function theorem writes a=0 as t_normal=h(s), and a>0 as t_normal<h(s). Consequently the actual product-side parameter domain is exactly
  0<t_normal<h(s)                                     (O.3)
inside a sufficiently small rectangular chart, with h(s0)=0. This description is valid also when h has infinitely many zeros.

The open subset {s:h(s)>0} of an interval is a countable disjoint union of open intervals. The connected components of (O.3) are the corresponding open strips. An actual angular radial tail converging to this corner eventually stays in the chart. Its continuous z-projection is contained in one connected component of (O.3). If its limiting z-point has t_normal=0 and h(s)=0, the limiting s is an endpoint of that component's positive interval. There are only countably many such endpoints.

This argument excludes a possible false step: an accumulation point of many different strips need not itself be path-accessible. A single late connected radial tail cannot change strips while staying in the chart. Finite graph extension gives a unique z-projection there, so hidden switching between distinct sheets cannot avoid this fact.

Every lambda>0 corner has a neighborhood with this description. Choose a countable subcover of these neighborhoods. The union of their path-accessible contact z-points is countable. By the nonatomic source-face marginal, it is mu-null. Thus lambda>0 carries no angular-arrival mass. Together with section 2 and derivative genericity, almost every corner has lambda<0, proving (O.1).

## 4. The compatible side and the retained local branch

For lambda<0, the same calculation gives a_t=-lambda>0. Thus a>0 is t_normal>h(s), while z in G is t_normal>0. Their intersection is
  t_normal>max(0,h(s)).                               (O.4)
At a tangent contact, a_s=0, so h'(s0)=0. The maximum of the two C2 functions 0,h is locally Lipschitz. After shrinking to a rectangle with a common small upper bound, the epigraph (O.4) is connected. No finiteness assumption is imposed on the zeros of h.

On this actual epigraph the graph is holomorphic and F=0. The arriving tail gives a nonempty open branch of the actual C there. The two actual phase functions on the fixed local sheet vanish on that branch; their compositions with the graph are holomorphic on the connected epigraph and hence vanish everywhere by the identity theorem. The graph is therefore the same C branch with its unique local normalization lift. The finite arriving R fixes L0+2pi i n, which remains unchanged throughout the chart. The same argument as in M_MIXED_COLLAR_004 retains Psi=0 and all full N2b boundary terms where their traces are taken.

At a good tangent corner of the contact set h=0, the source parameters have the negative tangent correspondence lambda. Transverse contacts can remain in a local chart; they were removed only in angular measure. If that set is a smooth arc, this is its ordinary derivative. If it is an arbitrary closed contact set, it is the differential of the local projected C2 parameter map at each contact; no arc is invented through a Cantor set.

## 5. What remains open

This proposition derives an orientation constraint and a local Lipschitz branch domain at typical corner arrivals. It does not prove that the contact set is a complete closed source loop, that the source parameter map covers the entire wall, or that an orientation-reversing pairing has a physical diagonal fixed point. Those conclusions would need additional global continuation and endpoint control.

In particular the usual fixed-point statement for a global orientation-reversing circle homeomorphism does not apply to a collection of partial source arcs or arbitrary contact sets. The logarithmic lift cannot be used to close such arcs into a loop without proof. No off-diagonal pairing is turned into a squared norm.

First open arrow: the complete actual unit-plane source relations on the coupled, generically regular mixed/corner arrivals exclude the actual N2 component. Status: new author proposition pending independent review.

Reproduce the fixed-F genericity, real two-parameter Jacobian, tubular normal sign -lambda, countability of positive intervals and connected radial-tail trapping. Then check the compatible epigraph and the exact sheet continuation. No numerical or physical counterexample claim is made.



<!-- END EXACT ORIGINAL BYTES -->


---

# 部件 14: results/cb2d/CB2D-R001-20261016/math/M_HARMONIC_DEFECT_006.md

作用域：Final reviewed same-angular defect; geometric reference binds preceding v2

<!-- BEGIN EXACT ORIGINAL BYTES -->

# M / R003 / logarithmic mean defect and actual-sheet tails

RH_MODE=RETHLAS_ONLY. New author theorem on the SAME actual normalized N2 component. The original full uniqueness problem remains UNRESOLVED. This is a conditional necessary restriction, not an exclusion of N2.

## Statement and hypotheses

Assume the original strictly nested equal-data configuration with its preselected k,d, coefficient-one plane, actual q and both phases. Use M004's actual connected S and canonical R, and specifically M_ANGULAR_ARRIVALS_001's disk-cover angular probability mu based at a physical outer-wall point s0. Set
  Z=z-a0, W=w-conj(a0), c=2 log rho, A=R-c,
  a=A(s0)>0, x=Re A_b, y=Im A_b,
where 0<rho<dist(a0,Gamma). Thus x>=delta>0, a is real, and the subscript b denotes the finite actual angular arrival. Define the actual integer
  N=(R_b-Log(Z_b W_b))/(2 pi i),
with Arg in (-pi,pi]. Let
  D=a-integral x dmu.
Then x is integrable, D>=0, and
  D=lim_{t->infinity} integral t y^2/(t^2+y^2) dmu
   =2 pi lim_{L->infinity} integral L N^2/(L^2+N^2) dmu.       (D1)
In particular
  limsup_{s->infinity} s mu{|N|>s} >= D/pi^2.                (D2)
No first absolute moment of N is assumed.

Let h be the bounded exterior harmonic extension of log|z-a0| from Gamma, including its finite value at infinity, and put
  g(z)=log|z-a0|-h(z).
Then g is positive in G, zero on Gamma, and
  D=2g(z0)-integral [g(z_b)+g(conj(w_b))] dmu.               (D3)
Thus if mu is carried entirely by source corners,
  D=2g(z0)>0.                                             (D4)

Under that additional corner-only condition, let
  B=max_{Gamma x Gamma*} max(|V_e|,|V#_e|), C_H=1+4B.
The ACTUAL source equations imply
  limsup_{epsilon down to 0}
    mu{max(|H|,|H#|)<epsilon}/epsilon
       >= 2g(z0)/(pi^2 C_H)>0.                            (D5)
Moreover, using M_CORNER_ORIENTATION_005's exact scoped proposition, the compact set
  Sigma={(b,c) in Gamma x Gamma*:
          H=H#=0 and F_z F_w=0}
is nonempty. For every neighborhood O of Sigma in the source torus, the base of mu-almost every corner arrival with sufficiently large |N| belongs to O. Here F is the one fixed multiplicity-reducing derivative from M_MIXED_COLLAR_004. This is a concentration statement about the actual sheet tails, not a claim of positive mu-mass on Sigma.

Consequently the same actual angular measure obeys the following exhaustive alternative:
(i) it has positive mass on mixed faces, whose almost-everywhere actual collars carry the complete mixed source equations; or
(ii) all its mass is on corners, and the actual sheet/source degeneracy restrictions (D2), (D4), (D5) and Sigma concentration hold.
Neither alternative is currently excluded.

## Dependencies and measure boundary

The angular theorem supplies the disk cover, finite almost-everywhere limits and the actual source equations. Bounded harmonic means are taken directly on that cover. A's exhaustion measure is NOT identified with this measure. The only planar potential input is the bounded continuous Dirichlet extension in the inverted smooth Jordan exterior, proved by the Perron/barrier argument in A/BOUNDARY_MEASURE_001. M_MIXED_COLLAR_004 and M_CORNER_ORIENTATION_005 are used only for the final geometric concentration statement. The rest of (D1)--(D5) does not depend on corner regularity.

The one-sided source traces V_e,V#_e are the complete R002 source integrals, including the original plane and both regular remainders. H,H# are the entire actual source transforms. No source term is removed, q is never varied, and no independent illumination is introduced.

## 1. Bounded resolvents pay the exact limit

Pull A back to the disk. It has Re A>=delta. For t>0 the function A/(t+A) is bounded by one, since |t+A|^2-|A|^2=t^2+2t Re A>0. Its real and imaginary parts have the disk mean at zero. Dominated convergence at the established finite angular limits gives
  integral t A_b/(t+A_b) dmu = t a/(t+a).                (1.1)
This uses a bounded function for each fixed t, not an unproved source uniform-integrability limit.

The positive harmonic function Re A has circle means a. Fatou gives integral x dmu<=a. In particular x is integrable. Taking real parts in (1.1),
  t a/(t+a)
   = integral t x(t+x)/((t+x)^2+y^2) dmu
     +integral t y^2/((t+x)^2+y^2) dmu.                 (1.2)
The first integrand is between zero and x and tends to x. Dominated convergence therefore proves that the second integral tends to D.

To replace t+x by t in the second denominator, observe pointwise that
  0 <= t y^2/(t^2+y^2)-t y^2/((t+x)^2+y^2)
     <= t x/(2t+x) <= x/2.                             (1.3)
Indeed max_{v>=0} v/[(t^2+v)((t+x)^2+v)]=1/(2t+x)^2; insert v=y^2. The difference tends to zero for every finite x,y. The integrable majorant x/2 pays dominated convergence. This proves the first equality in (D1).

For f_t(v)=t v^2/(t^2+v^2), its derivative
  f_t'(v)=2t^3 v/(t^2+v^2)^2
has an absolute bound independent of t,v (the bound 1 suffices). Since y=2pi N+Arg P and |Arg P|<=pi, the difference f_t(y)-f_t(2pi N) is bounded by pi and tends pointwise to zero as t grows. Dominated convergence and t=2pi L prove the second equality of (D1).

## 2. The quantitative tail implication

Write X=|N|. For every L>0, the bounded nonnegative function f_L(X)=L X^2/(L^2+X^2) satisfies the layer-cake identity
  integral f_L(X) dmu
   = integral_0^infinity [2L^3 s/(L^2+s^2)^2] mu{X>s} ds. (2.1)
This follows by integrating f_L'(s) from 0 to X and Tonelli.

Let b=limsup_{s->infinity} s mu{X>s}. If b is infinite, (D2) is immediate. If finite, for every epsilon>0 there is s1 with mu{X>s}<=(b+epsilon)/s for s>s1. The contribution from [0,s1] in (2.1) is at most s1^2/L and tends to zero. The remaining contribution is bounded by
  (b+epsilon) integral_0^infinity 2L^3/(L^2+s^2)^2 ds
   =(b+epsilon) pi/2.
Together with (D1), D/(2pi)<=pi b/2, proving (D2). Thus D>0 is incompatible with an o(1/s) sheet tail, and in particular with an integrable |N|. No converse or exact pointwise tail asymptotic is claimed.

## 3. Positive geometric defect when all arrivals are corners

Invert at a0. The boundary function log|z-a0| is continuous and bounded on Gamma. Its continuous Dirichlet extension on the bounded inverted Jordan domain supplies a bounded harmonic h on the compactified exterior, with the prescribed boundary values. This construction uses no conformal boundary analyticity. The difference g=log|Z|-h is harmonic on G, continuous with value zero on Gamma, and tends to infinity at infinity. On a sufficiently large truncated exterior its outer-circle values are positive. The minimum principle gives g>=0; the strong principle and its unbounded behavior give g>0 throughout G.

The bounded harmonic functions h(z) and h(conj(w)) pulled back to the disk have exact angular means h(z0) each. Also
  x=log|Z_b|+log|W_b|-c.
Therefore their subtraction gives (D3), using the integrability of x and boundedness of h. The integrand in (D3) is nonnegative. If both coordinates are on their source walls, it is zero. Under corner-only mass, (D4) follows. This does not assume that corner-only mass actually occurs; it analyzes that surviving case.

## 4. Full two-phase source equations force small transforms in the tail

On the compact source torus, V_e and V#_e are continuous, so B is finite. At every actual finite-sheet arrival,
  H R_b=4pi V_e, H# R_b=4pi V#_e.                       (4.1)
For |N|>=1,
  |R_b|>=|Im R_b|>=2pi|N|-pi>=pi|N|.
Thus
  max(|H|,|H#|)<=4B/|N|<C_H/|N|.                      (4.2)
For s>=1, {|N|>s} is contained in {max(|H|,|H#|)<C_H/s}. Put epsilon=C_H/s and combine (D2) with (D4) to obtain (D5). This is a restriction on two transforms of the SAME actual density, not a freedom to choose their common zero. It also shows why a uniform nonzero bound for either transform on the source torus would exclude the corner-only case. Such a bound has not been proved.

## 5. Where unbounded actual corner sheets can accumulate

Discard the angular null set from M_MIXED_COLLAR_004 and M_CORNER_ORIENTATION_005. At every remaining corner the F derivatives are nonzero and
  lambda=-F_z tau(t)/(F_w conjugate(tau(u)))<0.
Suppose a sequence of these good corners has |N_j| tending to infinity. Its base points have a convergent subsequence in the compact source torus. Equation (4.2) gives H=H#=0 at the limit.

If F_z F_w were nonzero at that limit, continuity of their source traces and of the source tangents would give a finite nonzero limiting lambda. As each lambda_j is negative real, the limit is negative real. The real implicit graph and compatible-side calculation in M005 apply at this limiting base, without requiring an already known finite R there: the two exterior inequalities define a connected local epigraph. For a sufficiently late j, the actual tail arriving at the j-th corner enters this graph. Its open analytic patch identifies the full connected epigraph with the actual C branch. That regular branch has a unique normalization lift.

Choose a local logarithm L0 of P on the full base chart. On this connected actual graph, exp(R-L0)=1; hence R-L0 is one fixed 2pi i integer. The local L0 is bounded and differs from the principal logarithm by at most finitely many integers on the small chart. It follows that every actual arrival in a still smaller graph chart has bounded N. The j-th tails lie there eventually, a contradiction. Thus F_z F_w=0 at the limit.

This proves that every accumulation point of unbounded good-corner sheets belongs to Sigma. Compactness then proves the asserted neighborhood concentration: otherwise one could take |N_j| tending to infinity outside a fixed neighborhood and obtain an accumulation point outside it. By (D2),(D4), the essential sheet range is unbounded, so Sigma cannot be empty. This does not give positive mass to any degenerate point, nor a finite list of such points, and does not extend the PDE through either source wall.

## 6. Failed closure and exact remaining scope

The tempting contradiction would set D=0 because all angular limits are finite. Equation (D1) identifies the missing term exactly: finite values almost everywhere can carry a nonzero renormalized sheet-tail limit. Fractional moments below one do not remove this term. The disk half-plane function delta+(1+zeta)/(1-zeta) gives finite boundary values almost everywhere but a positive real-part mean defect; this is a function-theoretic diagnostic only, not an obstacle or scattering example.

The second tempting closure would infer from H,H#!=0 almost everywhere that (D5) is impossible. That also fails: a null common-zero set can have neighborhoods whose probability decays only linearly, or more slowly. No quantitative source sublevel estimate has yet been proved for the actual off-diagonal torus. Smooth walls cannot be replaced by analytic walls to obtain one.

The new information is the exact relation between a global harmonic defect, the ACTUAL integer tail, and joint source-transform degeneracy, together with an exhaustive mixed/corner alternative. It is not merely the previous balanced flux rewritten. It uses bounded resolvents to determine a boundary loss that had previously remained qualitative. It still does not prove that the actual q violates either alternative.

Exactly one first open arrow remains:
  the complete original-source equations and common action, together with this coupled actual-arrival alternative, imply that the general N2 component cannot exist.

Reproduction: check the bounded resolvent mean, (1.2), the elementary maximum in (1.3), the bounded derivative of f_t, the tail integral pi/2, the exterior Dirichlet construction, (4.1) on both phases, and the connected epigraph argument with the actual local logarithm. No numerical or service-verifier claim is made. New author proof pending independent review.



<!-- END EXACT ORIGINAL BYTES -->


---

# 部件 15: results/cb2d/CB2D-R001-20261016/math/M_ISOLATED_SOURCE_BARRIER_007.md

作用域：Final reviewed global isolated-source barrier

<!-- BEGIN EXACT ORIGINAL BYTES -->

# M / R003 / isolated joint-source zeros cannot carry unbounded actual sheets

RH_MODE=RETHLAS_ONLY. New author proof on the same original N2 surface. No changed incidence or free density is used. Original CB2D and complete N2/X2 remain UNRESOLVED.

## Exact statement

Let S, nu:S->C, R, V,V#,H,H# be the actual objects of R002/M004, so
  exp R=P=(z-a0)(w-conj(a0)),
  4pi V=HR, 4pi V#=H#R
on connected S. V,V# have their full one-sided C1 source traces; H,H# are entire. Fix the original physical outer point s0.

Let b be a finite point of the exterior-product closure, and suppose b is an ISOLATED simultaneous zero of H and H# in a full complex neighborhood in C^2. Then some relative neighborhood of b has a uniform bound on |R| for every point of the SAME S over it. The same bound passes to every finite angular arrival there. No coordinate properness, finite degree, boundary regularity of S, or isolated-puncture hypothesis is used.

Consequently any base accumulation point, in a compact subset of the exterior-product closure, of actual points or finite arrivals with |R| tending to infinity is a NONISOLATED simultaneous zero of H,H#. On compact source corners, |R| is unbounded if and only if the absolute actual principal-band integer is unbounded.

Combine this with M_HARMONIC_DEFECT_006, sections 1--4, which do not use the corner graph: if the particular angular measure has only corner mass, the source torus Gamma x Gamma* contains a nonisolated simultaneous zero of the two ENTIRE ACTUAL source transforms. More precisely every base cluster of its unbounded sheet tail lies in that nonisolated joint-zero set. The exact positive tail lower bound of M006 remains in force.

Thus an additional exact conditional exclusion is:
  if all simultaneous H,H# zeros near the source torus are isolated,
  then the actual angular measure has positive mixed-face mass.
Its mixed arrivals then carry the legal original-source collars from M_MIXED_COLLAR_004. No claim establishes the extra isolated-zero condition for arbitrary actual q.

## Dependencies

Only connectedness of the actual S, its one canonical logarithm and both full source equations, continuity of V,V#, and elementary compactness/path arguments are needed for the isolation barrier. The quantitative corollary uses the bounded-resolvent theorem M006 for the ANGULAR measure, not A's different exhaustion measure.

All quantities are from the original coefficient-one p and fixed k,d. The two sources are q and conjugate(q), with their actual different phase kernels. The regular E terms and all logarithmic corrections remain in V,V#.

## 1. Local isolation barrier: complete proof

Choose a closed Euclidean ball K=cl B(b,r) in C^2 so small that:
(a) P is nonzero on K and has a holomorphic logarithm L0 on a neighborhood of K;
(b) the only simultaneous zero of H,H# in K is b;
(c) nu(s0) lies outside K;
(d) V,V# are bounded on K intersect the closure of the true exterior product.

Condition (a) holds because neither coordinate of b equals its strictly interior reference point. Condition (b) is exactly the isolated-zero hypothesis after shrinking. Condition (c) follows since nu(s0) is interior to the exterior product and differs from a source-boundary b; if b is interior and equals nu(s0), choose another fixed point of the nonconstant actual component outside a sufficiently small ball. The path argument only needs one such fixed anchor. Condition (d) follows from the full one-sided source continuity on finite charts. No value of V inside material is used.

Compactness of the FULL sphere partial K and (b) give
  m=min_partial K sqrt(|H|^2+|H#|^2)>0.
Let
  M=max_{K intersect closure(Omega)} sqrt(|V|^2+|V#|^2),
  B0=max_K |L0|,
which are finite. If s is an actual point of S with nu(s) in B(b,r), connect s to the fixed outside anchor by a continuous path in S. Connected Riemann surfaces are path connected. Its continuous base projection first exits B(b,r) at a point of partial K inside Omega.

Along the connected initial path segment inside K,
  R-L0 o nu belongs to 2pi i Z.
It is therefore one constant 2pi i n. At the first exit the two FULL source equations yield
  |R| sqrt(|H|^2+|H#|^2)
    =4pi sqrt(|V|^2+|V#|^2)
    <=4pi M.
Hence
  |R(exit)|<=4pi M/m,
  2pi|n|<=4pi M/m+B0.
Back at s,
  |R(s)|<=B0+2pi|n|<=4pi M/m+2B0.                   (1.1)

This bound is independent of s, of the chosen path, and of how many connected pieces of C meet the ball. The crucial point is that every actual piece belongs to the SAME connected S and must reach the anchor through the true exterior product. It cannot exit through a source wall, because such a point is not in S. The first sphere exit supplies the actual endpoint for the bound. The logarithm is fixed on the ball before choosing the path and no integer is optimized afterward.

For an angular arrival with base in a smaller concentric ball, its sufficiently late actual radial tail remains in the larger ball, so (1.1) passes to its finite R limit. This proves the local uniform bound.

## 2. Accumulation and compact-corner consequence

Suppose nu(s_j) tends to a finite b in the exterior-product closure and |R(s_j)| tends to infinity. The same full equations and bounded V,V# imply H(b)=H#(b)=0. If that joint zero were isolated, section 1 would bound R on a neighborhood containing all late s_j, a contradiction. The argument for finite arrivals is identical, using the bound transferred from their actual radial tails. Thus every such b is a nonisolated joint zero.

On the compact source torus, Re R=log|P| and Arg P are bounded. Since Im R=Arg P+2pi N, unbounded |R| is equivalent to unbounded |N|. M006 proves, under the corner-only condition,
  limsup_{s->infinity} s mu{|N|>s}>=2g_G(z0)/pi^2>0.
In particular the essential range of N is unbounded. Choose actual good arrivals of increasing |N| and take a subsequence of their compact base points. Its limit must be a nonisolated joint source zero by the previous paragraph.

If every joint zero near the source torus were isolated, no such subsequence could exist. Equivalently, cover its joint zeros by the bounded-sheet balls from section 1 and use compactness; away from them the norm of (H,H#) has a positive lower bound and the source equations directly bound R. Therefore corner-only mass is excluded under that explicitly additional source hypothesis. The alternative is positive mixed-face mass, because the actual angular measure is supported on the union of the two source faces.

No analytic-set decomposition theorem is needed for this statement. It says NONISOLATED simultaneous zero. It does not silently promote that point into a particular globally closed common curve or prove any physical wall analytic.

## 3. A direct differential source bound

There is a further local quantitative observation, independent of corner regularity. On any fixed compact exterior-product closure chart where P stays away from zero, the actual equations differentiated along a unit tangent v to a regular point of C give
  R dH(v)=4pi dV(v)-H d(log P)(v),
  R dH#(v)=4pi dV#(v)-H# d(log P)(v).                 (3.1)
Here dR=dP/P on S, exactly, regardless of sheet. The right sides are uniformly bounded by the full one-sided C1 source bounds. Let J_H be the two-by-two complex Jacobian with rows grad H and grad H#. Equation (3.1) gives
  |R| ||J_H v||<=C.
Choose a unit orthogonal complement v_perp in C^2. The entire Jacobian is bounded on the compact chart, so
  |R| |det J_H|
   =|R| |det(J_H v,J_H v_perp)|<=C'.                  (3.2)
Regular points are dense on the actual analytic component. Continuity on S and at each finite angular arrival passes this bound to the other relevant points. In particular unbounded sheets approaching a finite base force
  H=H#=det J_H=0
there. The isolation argument is stronger: an isolated multiple joint zero is also excluded.

This calculation retains the derivatives of the ACTUAL V,V# and uses no ambient assertion that R itself is a single-valued logarithm on all Omega. Only its differential along S is used.

## 4. Exact remaining failure

The next attempted step would exclude nonisolated common zeros of H,H# from the fact that they are entire Helmholtz source transforms. That implication is not proved for the actual fixed source.

Entire Helmholtz solutions alone do not supply it. As a purely local/algebraic diagnostic, let a,b>0 with a!=b and a^2+b^2=k^2, and define
  h(x,y)=sin(a x)sin(b y)+i sin(b x)sin(a y).
Its reflected phase is obtained by changing i to -i. Both are entire in the characteristic variables, both solve the same Helmholtz equation, and both vanish on x=0 and y=0. Thus their simultaneous zero set is nonisolated and their gradients vanish at the origin. They are not constant multiples. This is not an actual scattering source, not a compact-obstacle construction, and not an auxiliary physical illumination. It only shows why the ENTIRE-PDE part of the proposed inference is insufficient. The original-source and outgoing restrictions remain indispensable and have not been paid by this diagnostic.

A second attempted step would conclude that a nonisolated joint zero supplies a closed corner circuit. No such implication follows: the source torus may meet the analytic zero set tangentially or in arbitrary nonclosed contact pieces, and the actual sheet need not follow an arbitrarily selected zero branch. The source equations, canonical R and actual component must all continue together.

First open arrow:
  the full actual coefficient-one source relations exclude the surviving mixed-collar / nonisolated-joint-source-zero arrival alternative for the general N2 component.

Reproduction: choose the fixed full ball, verify P!=0 and the full-sphere joint-zero lower bound, follow an actual path to the anchor, preserve its integer until the first sphere exit, and use BOTH source equations there. For (3.2), differentiate on regular C, use dR=dP/P and the two-column determinant bound. No numerical claim, partial verifier call, or new physical counterexample is made. Author proof pending fresh independent review.



<!-- END EXACT ORIGINAL BYTES -->


---

# 部件 16: results/cb2d/CB2D-R001-20261016/lanes/A/SOURCE_GROWTH_FOLLOWUP_003.md

作用域：Supplementary scoped reviewed source growth

<!-- BEGIN EXACT ORIGINAL BYTES -->

# R003/A: actual-source growth, fractional sheet means, and the principal-band escape exclusion

RH_MODE=RETHLAS_ONLY. Author derivation, pending fresh independent review. This is a bounded follow-up to the frozen `BOUNDARY_MEASURE_001.md`; that file is unchanged. The original full uniqueness problem remains unresolved. All statements below concern the SAME normalized actual common zero component from R002/M004, not a freely chosen analytic curve or freely chosen layer density.

## 1. Hypotheses, notation, and exact dependency boundary

Assume the hypothetical strictly nested pair in the original problem. Write D for the inner material, Gamma for its smooth Jordan boundary, G=C minus cl(D), and G* for its conjugate. Fix a0 in D and 0<rho<dist(a0,Gamma). The actual density is q=partial_nu U on Gamma. It is smooth, and its conjugate is the actual density of the reflected phase U#; no independent incoming scattering experiment is assumed.

R002/M_GLOBAL_LOG_LIFT_004 supplies the connected proper normalization S of the irreducible common zero component carrying the actual outer-wall germ. On S the coordinate maps lie in G x G*, and there is one actual holomorphic function R such that

    Z=z-a0, W=w-conj(a0), P=ZW,
    exp(R)=P,
    U=U#=0.

The branch is R=log|Z|^2 on the physical starting outer oval. Let c=2 log(rho) and A=R-c. Then

    Re A=log(|ZW|/rho^2)>0.

In fact Re A >= delta:=2 log(dist(a0,Gamma)/rho)>0. No properness of either coordinate map, finite degree, punctured-end classification, analytic inner wall, or prescribed end shape is assumed.

The first package constructs harmonic measures omega_n at a fixed real starting point s0 on a compact smooth exhaustion S_n, and a subsequential probability measure mu after the compactifying map

    eta=(rho/Z, rho/W, 1/(1+A)).

That package proves that mu is supported on finite characteristic source-boundary arrivals with finite actual R and both original zero equations. We use precisely that same exhaustion subsequence and measure. The source-growth calculations in Sections 3--7 are pointwise on S and do not depend on the measure theorem.

Dependencies read in full: R002 M004; I/GLOBAL_PRODUCT_SOURCE_GROWTH_002; L/ISOLATED_END_ADDENDUM and FIRST_REPORT; M_DIAGONAL_CORNER_BARRIER_008; N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001. This note does not use or simplify a characteristic jump formula. Its only new external special-function import is stated with its proof boundary in Section 5.

## 2. Fractional actual-sheet moments and exact complex means

### Statement

For every 0<p<1,

    sup_n integral |A|^p d omega_n
      <= sec(pi p/2) Re(A(s0)^p).                         (2.1)

The same inequality holds for the limiting arrival measure mu. For every 0<sigma<1,

    integral A_b^sigma d mu = A(s0)^sigma,                (2.2)
    integral log(1+A_b) d mu = log(1+A(s0)).              (2.3)

Powers and logarithms use the branch on the right half-plane. The subscript b denotes the finite arriving value. In particular all actual integer sheet variables defined below have p-moments for p<1. This assertion does NOT give their first or second absolute moments.

### Proof

Since arg A lies between -pi/2 and pi/2, A^p is holomorphic and

    Re(A^p)=|A|^p cos(p arg A)
       >= cos(pi p/2)|A|^p>0.

The positive harmonic function Re(A^p) has harmonic-measure mean Re(A(s0)^p) on every S_n. This proves (2.1). In the compactifying coordinate h=1/(1+A), the function |A|^p=|1/h-1|^p is continuous away from h=0 and tends to infinity there. Its extension by infinity at h=0 is lower semicontinuous. The limiting inequality follows by the nonnegative lower-semicontinuous integral inequality for weak probability limits, or equivalently by bounded continuous truncations and monotone convergence. The first package already proves mu(h=0)=0.

Fix sigma<p<1. The bound

    integral_{|A|>M} |A|^sigma d omega_n
       <= M^(sigma-p) integral |A|^p d omega_n

is uniform and tends to zero. On the remaining compact part of the eta-image, A^sigma is bounded continuous. Both its real and imaginary parts have exact harmonic means A(s0)^sigma on S_n. Truncation, weak convergence, and the displayed uniform-integrability estimate prove (2.2). This also proves it for every sigma<1 by choosing a larger p<1.

For (2.3), log(1+A) is holomorphic with imaginary part bounded by pi/2, and

    |log(1+A)| <= C + log(1+|A|).

The p-moment makes this family uniformly integrable: for large M, the ratio [C+log(1+t)]/t^p tends to zero uniformly for t>M. The same truncation argument passes its exact complex harmonic mean. The strictly positive lower bound on Re A also allows the analogous mean for log A; only (2.3) is needed here.

For any fixed convention Arg P in (-pi,pi], define

    N=(R-Log P)/(2 pi i) in Z,
    Log P=log|P|+i Arg P.                                (2.4)

This is the integer of the ACTUAL logarithmic sheet, defined pointwise; it need not be continuous across the principal cut. Its magnitude satisfies

    |N| <= (|Im R|+pi)/(2 pi) <= C(1+|A|),

so (2.1) gives uniformly bounded p-moments of N on all exhaustion boundaries and on mu. No choice of N has been made to simplify a zero equation.

### Sharp limitation of this half-plane argument

On the unit disk, A(t)=(1+t)/(1-t) has positive real part. For almost every boundary point t=e^(i theta), its modulus is |cot(theta/2)|. The boundary p-moment is finite exactly when p<1. Thus a half-plane constraint alone cannot supply a first absolute moment. This is an exact stress test of the moment implication, not an example of an actual scattering surface. It is especially insufficient for a quadratic polynomial in N.

## 3. Full source kernels and a uniform all-sheet growth bound

For b=a-a0, set t_a=(Z-b)(W-conj(b)), and retain the source-normalized logarithms

    ell_a(z)=log((z-a)/(z-a0)),
    ell_a*(w)=log((w-conj(a))/(w-conj(a0))),

each normalized to zero at its own infinity. The entire functions from R002/I are

    J(t)=sum_{j>=0} (-k^2 t/4)^j/(j!)^2,
    E(t)=[i/4-(log(k/2)+gamma)/(2 pi)] J(t)
      -(1/(2 pi)) sum_{j>=1} (-1)^(j+1) H_j (k^2 t/4)^j/(j!)^2.

The reflected regular part is E#(t)=E(t)-(i/2)J(t). On the ACTUAL sheet the kernels are exactly

    Phi_a=E(t_a)-J(t_a)[R+ell_a+ell_a*]/(4 pi),
    Phi#_a=E#(t_a)-J(t_a)[R+ell_a+ell_a*]/(4 pi).        (3.1)

The common zero equations are

    p=integral_Gamma Phi_a q(a) ds_a,
    p^(-1)=integral_Gamma Phi#_a conj(q(a)) ds_a,
    p=exp(xi), xi=(ik/2)[exp(-i alpha)z+exp(i alpha)w]. (3.2)

Thus the full regular source terms and actual sheet R remain present.

Let B=max_Gamma |b| and Q=(|Z|+B)(|W|+B). The elementary series majorants give

    |J(t)| <= exp(k sqrt(|t|)),
    |E(t)|+|E#(t)| <= C(1+sqrt(|t|)) exp(k sqrt(|t|)).

Indeed the unsigned J series is I_0(k sqrt(|t|)) <= exp(k sqrt(|t|)); H_j<=j+1, and the j-weighted majorant is bounded by a constant times sqrt(|t|) exp(k sqrt(|t|)). These estimates retain the entire harmonic-number correction.

The normalized source logarithms have the uniform integrated bounds

    sup_{z in G} integral_Gamma |ell_a(z)| |q(a)| ds_a < infinity,
    sup_{w in G*} integral_Gamma |ell_a*(w)| |q(a)| ds_a < infinity. (3.3)

Here is the relevant local justification, rather than a pointwise bound falsely imposed at the wall. On a bounded exterior collar, cover the smooth compact Gamma by finitely many graph charts. Near the source diagonal the real part of ell_a is log|z-a|-log|Z|, and |Z| is bounded away from zero. Tubular coordinates give uniform integrability of |log sqrt(delta_z^2+s^2)| in the local arclength parameter s. The imaginary part of the normalized logarithm is bounded in these local charts: a chosen local log(z-a) differs from the global zero-at-infinity branch by a locally constant multiple of 2 pi i; away from the diagonal the source-and-field parameter set is compact and the normalized logarithm is smooth. A finite chart cover bounds these constants. At infinity ell_a(z)=O(1/|Z|), uniformly in a. The argument for the starred logarithm is identical. Smooth q is bounded. This proves (3.3), including approach to an arbitrary smooth nonanalytic wall.

Since |t_a|<=Q, (3.1)--(3.3) yield, for a constant depending only on the fixed actual source data,

    |p|, |p|^(-1)
       <= C(1+sqrt Q)(1+|R|) exp(k sqrt Q).             (3.4)

Using BOTH equations, and increasing C to at least one,

    |Re xi| <= log C + log(1+sqrt Q)
                        +log(1+|R|)+k sqrt Q.           (3.5)

There is no missing sheet factor in (3.4) or (3.5).

## 4. One characteristic coordinate large, the other bounded

If |W| is bounded and w stays in the exterior or its finite source boundary, then Q<=C_K(1+|Z|). Consequently

    |Re[(ik/2) exp(-i alpha) z]|
       <= C_K sqrt(1+|Z|)+C_K log(2+|Z|)
                         +log(1+|R|).                 (4.1)

The bounded w contribution has been absorbed into C_K. The reflected statement holds with z and w interchanged. This improves the fixed-sheet statement in R002/I by keeping the actual unrestricted R explicitly and by permitting finite approach of the bounded coordinate to its source wall, using (3.3).

The logarithmic terms in (4.1) have integrable bounds on the exhaustion: |W|>=dist(a0,Gamma), and Re R=log|Z|+log|W|, so a uniform first moment of Re A controls log(2+|Z|) when W is bounded; Section 2 controls log(1+|R|). The first unpaid inequality for turning (4.1) into an original plane-wave or source moment is

    sup_n integral_{|W|<=K} sqrt(|Z|) d omega_n < infinity. (4.2)

Neither the sheet fractional moments nor the two one-sided exponential inequalities prove (4.2). Formula (4.1) confines a large z to an expanding parabolic-width neighborhood of the zero-growth line of the prescribed phase. It is not a bound on |z|. Even for a single complex number, z along that zero-growth line makes the left side zero while |z| is arbitrarily large. This observation only tests the attempted inequality; it does not assert existence of such actual common zeros.

## 5. External Hankel estimate: exact statement, proof read, and applicability

Source: Gergo Nemes, *Error bounds for the large-argument asymptotic expansions of the Hankel and Bessel functions*, arXiv:1606.07961v2 (2017), Acta Applicandae Mathematicae 150, 141--177, DOI 10.1007/s10440-017-0099-0. paper_id=arXiv:1606.07961; theorem_id=Theorem 1.5, estimate (1.26), together with Appendix A equations (A.1)--(A.2) and the contour estimate in Appendix B preceding Proposition B.2.

The exact part of Theorem 1.5 used is: for an integer m>=0, real nu with |nu|<m+1/2, and a complex argument zeta with |arg zeta|<3 pi/2, the remainder in

    K_nu(zeta)=sqrt(pi/(2 zeta)) exp(-zeta)
       [sum_{j=0}^{m-1} a_j(nu)/zeta^j + R_m^K(zeta,nu)]

satisfies

    |R_m^K(zeta,nu)| <= |a_m(nu)|/|zeta|^m
       sup_{r>=1}|Lambda_{m+max(0,1/2-|nu|)}(2 zeta r)|,
    Lambda_p(v)=v^p exp(v) Gamma(1-p,v),

with analytic continuation in the indicated argument sector. We use m=1, nu=0, a_1(0)=-1/8, so the terminant order is 3/2. The source's symbols m, nu, and zeta are special-function parameters and are unrelated to the obstacle normal, actual sheet integer, or characteristic coordinates.

Full bearing proof read: extracted PDF lines 205--313 (definitions and remainder representation), 398--447 (theorem), 650--747 (remainder integral proof), 929--961 (positivity lemma proof), 1032--1115 (coefficient identity and complete proof of (1.26)), 1762--1826 (Hankel connection formulas), and 1934--2070 (terminant integral and contour estimates). Earlier expansion/context lines 60--205 and supporting lines 930--1040 were also read. Reading ranges and SHA256 are in runtime/A/READ_LEDGER.jsonl. The proof obtains (1.26) by positivity of the hypergeometric kernel in the integral remainder and the exact integral for a_m; this is applicable to real nu=0. No unproved optimized-contour lemma is imported.

For clarity, the needed uniform-sector consequence follows directly from the read contour proof. For p=3/2, initially

    Lambda_p(v)=1/Gamma(p) integral_0^infinity
                      t^(p-1) exp(-t)/(1+t/v) dt.

For |arg v|<=pi/2 this is bounded by one. For pi/2<|arg v|<=pi the elementary bound in Proposition B.1 is uniformly finite. For pi<=arg v<=5 pi/4, rotate the t-contour through the fixed angle 3 pi/8. The denominator then has a uniform positive lower angular bound because

    5 pi/8 <= arg v-3 pi/8 <= 7 pi/8,

and cos(3 pi/8)>0 makes the rotated gamma integral finite. Its bound is independent of |v|. The conjugate rotation handles negative arguments. The analytic continuation is the one used by the theorem. Hence Lambda_{3/2} is uniformly bounded on |arg v|<=5 pi/4. The remainder theorem gives R_1^K(zeta,0)=O(1/|zeta|) uniformly there.

Appendix A gives the exact connections between H_0^(1)(x), K_0(-ix) and between H_0^(2)(x), K_0(ix). Applying the preceding bound to zeta=plus or minus i x gives, uniformly for |arg x|<=3 pi/4 and large |x|,

    |H_0^(1)(x)| <= C |x|^(-1/2) exp(-Im x),
    |H_0^(2)(x)| <= C |x|^(-1/2) exp( Im x).             (5.1)

The common sector is strictly inside the domains of both expansions. This is an actual absolute estimate with a remainder bound, not a formal asymptotic cancellation. The native theorem search and web request/actual responses are saved as runtime/A/search_005_* and web_004_*; the PDF and extracted text are in runtime/A/downloads. The native results themselves were not imported.

## 6. Comparable double escape with the actual logarithmic sheet

Fix M>=1 and restrict to

    M^(-1)<=|Z/W|<=M,
    |P| large.

Use the convention in (2.4) and put

    T=exp((Log P)/2), tau=Z/T, W=T/tau.

Thus Re T>=0 and M^(-1/2)<=|tau|<=M^(1/2). For every actual source point, set

    eta_a=T exp((ell_a(z)+ell_a*(w))/2).

Uniformly in a and in the comparable-coordinate region,

    eta_a=T-(tau conj(b)+tau^(-1)b)/2+O_M(1/|T|),
    |eta_a-T|<=C_M, |eta_a| comparable to |T|.             (6.1)

This follows by expanding ell_a=log(1-b/Z) and ell_a*=log(1-conj(b)/W), both with the specified zero-at-infinity branches. For large |T|, eta_a lies in |arg eta_a|<=3 pi/4. Its principal logarithm equals (Log P+ell_a+ell_a*)/2, even if eta_a^2 crosses the negative real axis. Therefore the ACTUAL source logarithm in (3.1) is

    R+ell_a+ell_a*=2 Log eta_a+2 pi i N.

Using the full regular parts E and E#, and J_0=(H_0^(1)+H_0^(2))/2, gives the EXACT identities

    Phi_a=(i/4)[(1-N)H_0^(1)(k eta_a)-N H_0^(2)(k eta_a)],
    Phi#_a=(-i/4)[N H_0^(1)(k eta_a)+(1+N)H_0^(2)(k eta_a)]. (6.2)

These are a recombination of the full kernels; no regular source term has been dropped.

For r=q or conj(q), define the actual source integrals

    I_+[r]=integral_Gamma H_0^(1)(k eta_a) r(a) ds_a,
    I_-[r]=integral_Gamma H_0^(2)(k eta_a) r(a) ds_a.

By (5.1), (6.1), and the finite L1 norm of the fixed actual q,

    |I_+[r]| <= C_M |T|^(-1/2) exp(-k Im T),
    |I_-[r]| <= C_M |T|^(-1/2) exp( k Im T).              (6.3)

The constants are independent of N. Equations (3.2) and (6.2) become

    p=(i/4)[(1-N)I_+[q]-N I_-[q]],
    p^(-1)=(-i/4)[N I_+[conj(q)]+(1+N)I_-[conj(q)]].     (6.4)

Multiplying both equations, with the incident coefficient exactly one, yields

    16 = N(1-N) I_+[q] I_+[conj(q)]
       +(1-N^2) I_+[q] I_-[conj(q)]
       -N^2 I_-[q] I_+[conj(q)]
       -N(1+N) I_-[q] I_-[conj(q)].                     (6.5)

In particular, a necessary inequality at every such common zero is

    |T| <= C_M [ |N(1-N)| exp(-2k Im T)
                 +|1-N^2|+N^2
                 +|N(1+N)| exp(2k Im T) ].              (6.6)

This is the requested exact two-phase source restriction in comparable double escape.

### Principal-band exclusion theorem

For each fixed M, there is a finite C_M' such that no point of the same actual S has all three properties

    M^(-1)<=|Z/W|<=M, |P|^(1/2)>C_M', N=0.

Proof: on N=0, (6.5) reduces exactly to

    16=I_+[q] I_-[conj(q)].

The opposite exponential weights cancel in (6.3), so the absolute value of the right-hand side is <=C_M/|T|. This is impossible for sufficiently large |T|. End regularity and the existence of any end at infinity are irrelevant to this pointwise exclusion. Both original phases and the coefficient-one normalization are essential to this proof.

The actual starting oval lies in N=0, but R can cross Im R=plus or minus pi on the same connected S. There is NO inference that the entire surface stays in that band.

For N=1, (6.6) gives |T|<=C_M(1+exp(2k Im T)); a sequence of such points with |T| tending to infinity must satisfy

    Im T >= (log|T|)/(2k)-C_M''.

For N=-1 the reflected restriction is -Im T >= (log|T|)/(2k)-C_M''. For general fixed nonzero N, escape requires an appropriate same-sign exponential contribution. The coefficients in (6.5), rather than absolute-value symmetry alone, retain which side occurs for N=plus or minus one.

## 7. What can and cannot be integrated

There is a further valid, restricted moment. On the comparable region where |Im T|<=B0, (6.6) implies

    |T| <= C_(M,B0)(1+N^2).

Consequently, for every 0<r<1/2,

    sup_n integral_{comparable, |Im T|<=B0} |T|^r d omega_n < infinity, (7.1)

by choosing 2r<p<1 in (2.1). The estimate includes the bounded-|T| part after increasing the constant. The same restricted moment follows for mu with suitable measurable-set conventions by the pointwise inequality and the limiting N-moment. No moving-coordinate boundary regularity is needed.

This is not a global coordinate moment. Outside every such horizontal T-strip the unrestricted bound (6.6) contains exponentially growing same-sign products. A sufficient but currently unpaid inequality for averaging its right-hand side would be

    sup_n integral_{comparable} (1+N^2)
                        exp(2k |Im T|) d omega_n < infinity. (7.2)

The fractional N-moments do not imply the quadratic N moment in (7.2), and they do not control exp(2k |Im T|). Nor does the finite limiting mass at infinity control this uniform-integrability question. Even a uniform bound on Re R only controls log|T| because Re R=2 log|T|. The exact identity (6.5) allows cancellations between its four actual terms; it does not make the sum of their absolute values integrable.

For original source tests, (6.3) gives H=-[I_+[q]+I_-[q]]/2 in this region. Thus a sufficient growth bound for |H| is C |T|^(-1/2) exp(k |Im T|), whose integral is likewise not paid by the present estimates. The coordinate restriction (7.1) makes this bound harmless inside each fixed horizontal strip, but leaves the unbounded imaginary directions. In the one-coordinate regime, (4.2) remains the first missing estimate before even the weaker right-hand side of (4.1) can be integrated. These are precise failures of deductions from the available bounds, not claims that those integrals actually diverge on the physical S.

No bounded-type statement for the original incident exponential, full J-source transform, or separate Green-action cocycle pieces has been established. The holomorphic functions A^sigma and log(1+A) DO have exact limiting means; replacing them with an exponential of a characteristic coordinate is the unpaid step.

## 8. Failed attempts preserved and exact scope

1. Dropping the integer sheet term would make every double escape look like N=0 and yield a false global exclusion. Formula (6.2) identifies the omitted terms exactly.
2. Treating conjugated q as an independent outgoing experiment would replace the second kernel incorrectly. Its correct principal kernel is -i H_0^(2)/4; equation (6.2) records the same monodromy subtraction for both phases.
3. Estimating the product by an opposite-phase cancellation on N!=0 drops the first and fourth terms of (6.5). They are precisely the potentially growing terms.
4. Integrating (3.5) using only logarithmic or fractional sheet tightness would require (4.2) or a stronger global substitute; neither follows.
5. Integrating the separate source-action deck pieces would need at least the relevant quadratic N factor to be controlled. The sharp half-plane stress test explains why (2.1) alone stops below one.
6. The starting real oval does not keep N constant on all of S: a branch-cut crossing changes the pointwise principal-band index without changing the actual holomorphic R. No forbidden proper projection is used to suppress such crossings.

The new unconditional author claims, relative to the established actual-surface construction, are the fractional sheet means (2.1)--(2.3), the full all-sheet growth bound (3.5), the exact double-escape identity (6.5), the principal-band exclusion, and the restricted moment (7.1). They are not conditional on unproved arrival regularity. They remain AUTHOR_PROOF_PENDING_FRESH_REVIEW.

The first open arrow for this bounded follow-up is: **the actual two-phase source relations imply a global uniform-integrability bound for at least one undamped original-source test on the arrival measure**. Equations (4.2) and (7.2) display the missing estimates for the two attempted routes; (7.2) is sufficient, not asserted necessary. This note proves neither the original nested uniqueness statement nor the arbitrary-intersection case.

## 9. Reproducibility

Read the exact local dependencies listed in Section 1. Reproduce the series majorants from the displayed entire J and E; retain R in (3.1). Check the right-half-plane inequality before passing any unbounded mean. For comparable escape, expand both normalized source logarithms, derive (6.2) from the full kernels, and multiply (6.4) before applying any absolute-value bound. The exact coefficient polynomial in (6.5) can be checked by ordinary symbolic multiplication. The source PDF, extracted text, actual search requests/returns, reading hashes/ranges, and append-only native memory entry provide the source audit. There is no numerical claim and no physical counterexample construction.

Terminal verdict for the original task: CHECKPOINT.


<!-- END EXACT ORIGINAL BYTES -->


---

# 部件 17: results/cb2d/CB2D-R001-20261016/lanes/A/MIXED_COLLAR_BRIDGE_004.md

作用域：Author failed bridge; not a main theorem premise

<!-- BEGIN EXACT ORIGINAL BYTES -->

# R003/A: check of the proposed mixed collar and the exact retained source system

RH_MODE=RETHLAS_ONLY. Author-side bounded follow-up. The original uniqueness target remains unresolved. The result below uses the SAME actual component and actual source; no analytic inner wall or proper coordinate projection is introduced. Terminal verdict: CHECKPOINT.

## 1. Input and author-side check of M's new collar

Read in full: `math/M_MIXED_COLLAR_004.md`, `math/M_ANGULAR_ARRIVALS_001.md`, and again R002 `lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md`. Their precise hashes and actual ranges are in `runtime/A/READ_LEDGER.jsonl`. The prior M004 and source regularity dependencies were already read. This is an author check, not the required independent final audit of M's theorem.

M's claim concerns the actual determinant D=VH#-V#H and its normalized actual component S. A regular point on the initial physical outer-wall germ has D=a(z,w)(w-s(z))^m, with a nonzero and s' nonzero. For F=partial_z^(m-1)D, the leading term is

    F=m! a(-s')^(m-1)(w-s(z))+O((w-s(z))^2).

Thus F vanishes on a nonempty open part of S and hence on all of connected S, while both F_z and F_w are not identically zero there. This fixed global derivative construction is valid; it does not assume that D is globally reduced.

Given the stated C-infinity one-sided source traces, F_z and F_w are actual holomorphic source functions with finite continuous traces at finite product-boundary points. Composition with M's disk cover has the corresponding angular limit, because the characteristic coordinates have finite angular limits. M's no-growth angular-uniqueness lemma therefore excludes their zero traces on a set of positive angular measure. This is a legal extension from entire tests to globally holomorphic source functions with continuous one-sided traces; an arbitrary smooth boundary function would not suffice.

At a good mixed arrival (b,c), b in Gamma and c strictly in G*, F_w(b,c)!=0. The explicit finite-order reflected extension of F in a smooth tubular coordinate permits the real implicit-function theorem. On the actual exterior side the resulting graph w=phi(z) is holomorphic. On a fixed smaller one-sided chart F_w stays bounded away from zero; repeated implicit differentiation then gives all boundary derivatives of phi on that same arc. This avoids any need to take an uncontrolled intersection of neighborhoods as the differentiability order grows.

The graph really belongs to the same actual C: near a late arriving interior point, C is a one-dimensional analytic subset of the regular graph F=0 and so agrees with that graph locally. On the connected graph, the preimage of the closed analytic component C is an analytic subset containing an open set; it is the whole graph. Equivalently one can continue its defining analytic equations. The actual R-L0 is a fixed integer multiple of 2pi i on a connected late tail, and the two original zero equations continue identically on the graph with that same integer. Since F_w stays nonzero, the graph is nonsingular and its local normalization lift is unique.

I find no new gap in this MIXED-collar implication, conditional on M's stated angular theorem and already reconstructed one-sided source regularity. I do not infer a collar at an arbitrary corner, positive mass of mixed arrivals, continuation across Gamma, or an inner-wall Schwarz function.

## 2. Fixed source cut, actual sheet, and the complete two mixed identities

Let gamma:[0,T]->Gamma be the fixed positive unit-speed source parametrization from N2b, with a fixed cut a_*=gamma(0)=gamma(T). Choose the small source interval I away from that cut. The collar supplies

    z(t)=gamma(t), w(t)=phi(gamma(t)), t in I,
    w(t) in G*, phi'(gamma(t))!=0.

Let

    tau_s(t)=(gamma(t)-gamma(s))(w(t)-conj(gamma(s))),
    J(u)=sum_{j>=0}(-k^2 u/4)^j/(j!)^2,
    B_r(t)=integral_0^T J(tau_s(t)) r(s) ds,
    A_{t,r}(t)=integral_t^T J(tau_s(t)) r(s) ds.

Here r is either the original q or conj(q), never an independently selected density. Define the compatible mixed source values

    M(t)=U^{ie}(gamma(t),w(t)),
    M#(t)=U^{#;ie}(gamma(t),w(t)).

These are the complete specified source integrals. Explicitly,

    M(t)=p(gamma(t),w(t))-integral_0^T E(tau_s(t))q(s)ds
       +(1/(4pi)) integral_0^T J(tau_s(t))
          [ell_z^i(s;gamma(t))+ell_w^e(s;w(t))]q(s)ds,   (2.1)

with the original coefficient-one p. The companion replaces p by p^(-1), E by E#=E-(i/2)J, and q by conj(q), retaining the same logarithms. One-sided limits from D are understood in the z variable.

Let n be the ACTUAL constant integer by which the arriving branch differs from the compatible N2b reference ee branch on this collar. Since H=-B_q, increasing R by 2pi i n adds +(i n/2)B_q to U, and analogously for U#. N2b's mixed jump therefore reads

    0=U_actual^{ee}=M-(i/2)A_{t,q}+(i n/2)B_q,
    0=U_actual^{#;ee}=M#-(i/2)A_{t,conj(q)}+(i n/2)B_conj(q).

Set

    chi_t(s)=1_[t,T](s)-n,
    K_q(t)=integral_0^T chi_t(s) J(tau_s(t))q(s)ds,
    K_bar(t)=integral_0^T chi_t(s) J(tau_s(t))conj(q(s))ds.

The exact retained identities are

    M=(i/2)K_q, M#=(i/2)K_bar.                          (2.2)

The choice of n is fixed by the actual arriving lift. No cut or integer is adjusted to make these equations vanish.

## 3. Differentiation with both moving characteristic coordinates

Both gamma(t) and w(t) move. Write

    v(t)=w'(t)=phi'(gamma(t)) gamma'(t),
    T_s'(t)=gamma'(t)(w(t)-conj(gamma(s)))
                   +(gamma(t)-gamma(s))v(t),
    L_q(t)=integral_0^T chi_t(s) J'(tau_s(t)) T_s'(t) q(s)ds,
    L_bar(t)=integral_0^T chi_t(s) J'(tau_s(t)) T_s'(t) conj(q(s))ds.

The prime on J means derivative in its scalar argument; T_s' is the displayed derivative of tau_s. The moving lower source endpoint contributes exactly -q(t), because tau_t(t)=0 and J(0)=1. Thus

    K_q'=-q(t)+L_q(t), K_bar'=-conj(q(t))+L_bar(t).

Differentiating (2.2), with the full mixed terms retained, gives

    q(t)=L_q(t)+2i M'(t),
    conj(q(t))=L_bar(t)+2i (M#)'(t),                    (3.1)

where

    M'=gamma' U_z^{ie}+v U_w^{ie},
    (M#)'=gamma' U_z^{#;ie}+v U_w^{#;ie}.               (3.2)

The sign agrees independently with N2b equations (21)--(22): adding the actual full-wall sheet term produces chi_t in the source integral, while the local Cauchy jump remains i q/(2 gamma'). The collar tangent relation U_z^{ee}+phi' U_w^{ee}=0 then yields exactly (3.1).

This is a pair of nonlocal integral identities with forcing by the complete mixed-source derivatives. It is not a homogeneous local equation for q. In particular the incident contribution to M' is

    (ik/2)[exp(-i alpha)gamma'+exp(i alpha)v] p(gamma(t),w(t)),

and the derivative of every regular E source term and logarithmic mixed term in (2.1) remains. No separate vanishing of that forcing has been proved.

The source cut is fixed before differentiation. Replacing it by the moving point gamma(t) would also change the mixed branch and its logarithms. It cannot eliminate the moving-endpoint term while leaving M' unchanged.

## 4. No sign follows from the two-phase alternating correlation

Eliminating the endpoint density from a cross-multiplied version of (3.1) yields the exact identity

    K_bar q-K_q conj(q)
      =K_bar L_q-K_q L_bar
         +4[M# M'-M (M#)'].                            (4.1)

Indeed substitute q=L_q+2iM' and conj(q)=L_bar+2i(M#)', then use K_q=-2iM and K_bar=-2iM#. This is an alternating correlation, not a norm.

At the off-physical point (gamma(t),w(t)), the kernel J(tau_s(t)) is generally complex, and

    K_bar(t) is not asserted to equal conj(K_q(t)),
    M#(t) is not asserted to equal conj(M(t)).

Physical conjugation instead evaluates the other phase at the REFLECTED point (conj(w(t)),conj(gamma(t))), which lies on the other source face. It supplies the reflected equation, not a same-point positive square. Thus neither (3.1) nor (4.1) can currently be combined with the full physical identity integral_Gamma q conj(H)ds<0 by substituting the off-physical kernels.

The collar also carries B's constant action Psi=0, but differentiating a constant action along a graph where U=U#=0 is automatic. Its nonlocal primitive value is additional data; the derivative identity does not erase the forcing in (3.1) or turn (4.1) into a positive pairing.

## 5. Exact local Helmholtz stress test of a proposed local-only closure

This tests only the possible inference that two conjugate Helmholtz phases, a regular mixed collar, and zero traces force the inner normal derivative to vanish. It is not an obstacle-scattering construction, does not use a closed compact source, and does not satisfy the original plane-wave-plus-outgoing condition.

Fix 0<a<k and beta=sqrt(k^2-a^2)>0. In physical coordinates let

    V(x,y)=sin(a x) exp(i beta y),
    V#(x,y)=sin(a x) exp(-i beta y).

Both solve (Delta+k^2)V=0, are conjugate on the real plane, and are not constant multiples of one another. Both vanish on x=0 and x=ell:=pi/a. With characteristic coordinates z=x+iy,w=x-iy,

    V(z,w)=sin(a(z+w)/2) exp(beta(z-w)/2),
    V#(z,w)=sin(a(z+w)/2) exp(-beta(z-w)/2).

The second zero curve is w=phi(z)=2ell-z. Near the inner source line z=i y, take the exterior side Re z>0; then phi(z) lies strictly in Re w>0 on a sufficiently small collar, phi'=-1, and both phases vanish on this entire graph. The physical inner normal derivative is nevertheless

    partial_x V(0,y)=a exp(i beta y),

which is nowhere zero. The ordinary straight-wall Helmholtz odd-reflection relations also hold exactly for both phases. Thus a purely local Helmholtz/zero-graph/reflection argument cannot establish the desired source vanishing. Any successful bridge must use the original global compact-source and outgoing data, precisely the information retained in M and M# in (2.1).

The stress test does not assert that the actual q can satisfy the complete compact-source system (2.2)--(3.1). It prevents promotion of a local-only inference to such a claim.

## 6. Scope, first unpaid implication, and reproduction

The regular mixed collar makes an entire source ARC available, so differentiation and moving-endpoint calculations are now justified pointwise. This is stronger input than a single uncontrolled end. The result is the fully retained system (2.2), (3.1), and (4.1), not a new contradiction.

The first unpaid implication is: **the two complete mixed-source identities on a regular actual collar, with their fixed arriving sheet, are incompatible with the original unit-plane-wave density**. More concretely, the attempted local closure fails at the step that sets M' and (M#)' to zero or replaces them by a positive same-point conjugate pairing. Those substitutions are unsupported; the exact right-hand sides are (2.1) and (3.2).

Off-diagonal corner-only arrival mass remains outside this collar calculation. No conclusion about full N2 or the arbitrary-intersection branch follows.

Reproduce by reading M's fixed-derivative argument and the angular-limit hypothesis, checking the local implicit graph against the closed actual component, fixing the source cut and actual deck integer, applying N2b (13)--(14), and differentiating both characteristic coordinates before separating the endpoint term. Direct multiplication checks (4.1); direct differentiation checks the local Helmholtz stress test. Native search request/actual response `runtime/A/search_007_*` were preserved. The returned harmonic transmission and unrelated operator theorems did not give the required Helmholtz source bridge; no external theorem from that search was imported. No numerical claim or partial whole-problem verifier call was made.

Status: author derivation and author-side input check, pending fresh review. CHECKPOINT.


<!-- END EXACT ORIGINAL BYTES -->


---

# 部件 18: results/cb2d/CB2D-R001-20261016/lanes/A/CORNER_NEGATIVE_CORRESPONDENCE_005.md

作用域：Author conditional result, not independently promoted

<!-- BEGIN EXACT ORIGINAL BYTES -->

# R003/A: negative corner correspondence, full action variation, and the circuit obstruction

RH_MODE=RETHLAS_ONLY. This bounded author follow-up assumes the precise scoped proposition in `math/M_CORNER_ORIENTATION_005.md` for the attack. That proposition is an AUTHOR input under independent review, not a promoted premise. The same actual q, both original phases, fixed illumination and canonical component S are retained. No reviewer finding was read. Prior artifacts are unchanged.

## 1. New input and exact scope

M's proposed input gives, at almost every corner arrival for its angular measure, a noncharacteristic local graph and a negative source tangent correspondence lambda=du/dt<0. The actual local product domain is the connected Lipschitz epigraph

    x_normal > max(0,h(t)),

with smooth h. The actual two phases and B's action vanish on its fixed arriving sheet. The source-corner contact set E={t:h(t)=0} may be an arbitrary closed set. No interval of contacts, positive corner mass, global circle map, finite graph, proper projection, or closure of a boundary component is supplied.

The full new input was read, as were B/SOURCE_ACTION_002 and again the full N2b source identities. Exact paths, hashes and reading ranges are in runtime/A/READ_LEDGER.jsonl. The existing M004, complete source kernels and phase lift are reused only from the recorded prior full reads.

The conclusions below are:

1. An exact two-endpoint source relation at almost every good corner, valid even when E has no interval.
2. A complete calculation showing that negative lambda does NOT create a sign through differentiation of the full source action: all terms reduce to endpoint Wronskians and vanish at a common zero.
3. A conditional global circuit obstruction from the actual logarithmic sheet and the source equations. The implication that the actual arrival set contains such a circuit remains unpaid.

## 2. Fixed unwrapped source convention

Let gamma be the counterclockwise unit-speed parametrization of Gamma with perimeter L, extended periodically to R; extend q periodically too. Write tau(v)=gamma'(v). Choose local real source representatives t,u and one ACTUAL integer n. The unwrapped upper endpoint is

    v=t+n L.

It is fixed by the arriving logarithmic lift. It is not changed while differentiating in a local chart. All integrals below are oriented real integrals, including when v<u or the path makes many full turns.

Define, for arbitrary real v,u near the chosen lifts and for s along that unwrapped source path,

    r_s(v,u)=(gamma(v)-gamma(s))(conj(gamma(u))-conj(gamma(s))),
    J(r)=sum_{j>=0}(-k^2 r/4)^j/(j!)^2,
    A(v,u)=integral_u^v J(r_s(v,u))q(s)ds,
    B(v,u)=integral_u^v J(r_s(v,u))conj(q(s))ds.          (2.1)

These are smooth functions of the two real parameters, with all actual full turns retained. N2b gives on the corresponding actual corner sheet

    U=(i/2)A, U#=(i/2)B.

At an actual contact, therefore,

    A(v,u)=B(v,u)=0.                                   (2.2)

The original coefficient-one illumination has already been used in deriving these exact source formulas from the interior identity p=S q. No new illumination or density is selected here.

## 3. All first and mixed kernel derivatives

The scalar derivatives are

    partial_v r_s=tau(v)(conj(gamma(u))-conj(gamma(s))),
    partial_u r_s=conj(tau(u))(gamma(v)-gamma(s)),
    partial_v partial_u r_s=tau(v)conj(tau(u)).

Thus

    partial_v J(r_s)=tau(v)(conj(gamma(u))-conj(gamma(s)))J'(r_s),
    partial_u J(r_s)=conj(tau(u))(gamma(v)-gamma(s))J'(r_s),
    partial_v partial_u J(r_s)
       =tau(v)conj(tau(u))[J'(r_s)+r_s J''(r_s)].        (3.1)

The entire series for J proves, coefficient by coefficient,

    r J''(r)+J'(r)+(k^2/4)J(r)=0                       (3.2)

at every complex r, including r=0. In particular J(0)=1 and J'(0)=-k^2/4.

Both moving source endpoints must be differentiated. Equations (2.1) give

    A_v=q(v)+tau(v) integral_u^v
          (conj(gamma(u))-conj(gamma(s)))J'(r_s)q(s)ds,
    A_u=-q(u)+conj(tau(u)) integral_u^v
          (gamma(v)-gamma(s))J'(r_s)q(s)ds.             (3.3)

The analogous two formulas hold for B with q replaced by conj(q). The upper and lower endpoint kernels are both exactly one. None is set to zero merely because the final total fields vanish.

Differentiating A_v in u, the derivative of its lower endpoint has the factor conj(gamma(u))-conj(gamma(u))=0. The full remaining kernel derivative is (3.1). By (3.2),

    A_vu=-(k^2/4)tau(v)conj(tau(u)) A,
    B_vu=-(k^2/4)tau(v)conj(tau(u)) B.                  (3.4)

This calculation is valid for the entire unwrapped path, not just its final partial source arc. It is the precise Helmholtz cancellation needed below.

## 4. Differentiation on an arbitrary contact set

The real implicit graph of M's proposition gives a smooth projected source parameter u=u(t) near the contact, defined using the nearest source point of its image. At a contact this is the actual opposite source parameter and u'(t)=lambda<0. Away from E it is only a smooth projection; it is NOT declared an actual source correspondence.

Consider the smooth functions

    a(t)=A(t+n L,u(t)), b(t)=B(t+n L,u(t)).

They vanish for t in E. At every nonisolated point t0 of E, their derivatives vanish: take a sequence t_j in E distinct from t0, use the zero difference quotients, and then the existence of the ordinary derivative. This argument requires neither an interval nor positive arclength measure of E.

The isolated points of a closed subset of a real interval are countable. The source marginal has no atoms under M's input, so they carry zero arrival mass. A countable chart cover preserves this conclusion. Consequently the following relation holds at almost every good corner covered by the proposition:

    A_v+lambda A_u=0, B_v+lambda B_u=0.                 (4.1)

Substitute ALL terms in (3.3), and set

    D_s=J'(r_s)[tau(t)(conj(gamma(u))-conj(gamma(s)))
                    +lambda conj(tau(u))(gamma(t)-gamma(s))].

The complete two-phase relation is

    q(t)-lambda q(u)+integral_u^(t+n L) D_s q(s)ds=0,
    conj(q(t))-lambda conj(q(u))
                   +integral_u^(t+n L) D_s conj(q(s))ds=0.            (4.2)

Because lambda<0, its endpoint part is q(t)+|lambda|q(u). It is a sum of two complex densities, not a nonnegative scalar.

One small additional consequence of the REAL value of lambda is exact. Let Q=q(t)-lambda q(u), L_q=integral D_s q(s)ds, and L_bar=integral D_s conj(q(s))ds. Then Q=-L_q and conj(Q)=-L_bar imply

    L_bar=conj(L_q),
    integral_u^(t+n L) (D_s-conj(D_s))q(s)ds=0,         (4.3)

and the conjugate-density version. This is a source correlation along the actual unwrapped path; it is not the claim that D_s is real pointwise. The relation |Q|^2=|L_q|^2 obtained from (4.2) is an equality, not a coercive estimate.

The precise elementary positivity inference fails already algebraically: lambda=-1, q(t)=1 and q(u)=-1 give |q(t)-lambda q(u)|^2=0 while |q(t)|^2+lambda^2|q(u)|^2=2. This is only a diagnostic of the inference from a negative parameter derivative to a positive endpoint form. It does not assign these values to an actual scattering source or construct a physical counterexample.

## 5. Full source-action variation: no hidden endpoint or kernel term

B's source action, on the SAME unwrapped path, is

    C(v,u)=-(1/4) integral_u^v
       [ B(x,u) A_x(x,u)-A(x,u) B_x(x,u) ] dx.           (5.1)

At every actual corner arrival, C=-c_- for the same real constant c_- attached to S. The functions A(x,u),B(x,u) inside this integral are the cumulative potentials (2.1), not merely endpoint values plus a final sheet correction.

Write W(x,u)=B A_x-A B_x. The upper endpoint derivative is

    C_v=-(1/4)[B A_v-A B_v](v,u).                      (5.2)

For the lower endpoint derivative, Leibniz gives an endpoint term +(1/4)W(u,u) plus the integral of W_u. The endpoint term is zero because A(u,u)=B(u,u)=0. But the interior variation must still be computed:

    W_u=B_u A_x+B A_xu-A_u B_x-A B_xu.

By the FULL mixed derivative identities (3.4), the second and fourth terms cancel, leaving

    W_u=B_u A_x-A_u B_x.

A second application of (3.4) shows this is an exact x-derivative:

    partial_x(B_u A-A_u B)
       =B_xu A+B_u A_x-A_xu B-A_u B_x
       =B_u A_x-A_u B_x.

Therefore the complete lower-endpoint formula is

    C_u=-(1/4)[B_u A-A_u B](v,u).                      (5.3)

The lower value of the bracket vanishes because A=B=0 there, even though A_u(u,u)=-q(u) and B_u(u,u)=-conj(q(u)) need not vanish.

Along any smooth projected parameter u(t), with v=t+n L,

    dC/dt=-(1/4){ B A_v-A B_v
                         +lambda[B_u A-A_u B] }.       (5.4)

At a simultaneous endpoint zero A=B=0, this derivative is identically zero for EVERY real lambda. In fact both partial derivatives C_v,C_u vanish there separately. The negative orientation supplies no new signed term in this first variation. The local balance is exact because the nonlocal kernel terms satisfy (3.4); dropping them before differentiation would destroy the cancellation.

Thus the common action VALUE -c_- remains meaningful global component data, but differentiating it along the new corner correspondence does not produce a monotonicity or positivity law. This is a specific exhausted derivation from the new input, not a repetition of the mixed-collar forcing equation.

## 6. Reflection of the actual ordered pair and actual sheet

For P(t,u)=(gamma(t),conj(gamma(u))), physical reflection is

    j(P(t,u),R)=(P(u,t),conj(R)).

It exchanges the two endpoints. Under matching unwrapped choices, reversal of the source path changes n to -n after a common periodic shift. Since J has real coefficients,

    J(r_s(u,t))=conj(J(r_s(t,u))).

Reversing the oriented path gives the exact pair relations

    A_ref(u-n L,t)=-conj(B(t+n L,u)),
    B_ref(u-n L,t)=-conj(A(t+n L,u)).                  (6.1)

The displayed notation means the reflected cumulative integral has lower endpoint t and upper endpoint u-n L. Its kernel is evaluated at the REFLECTED ordered pair. It does not say B(t+n L,u)=conj(A(t+n L,u)).

On a smooth actual contact arc, or at a point where its projected local inverse is used for differentiating the zero jets, the reflected derivative is 1/lambda<0. Differentiating (6.1) with respect to that reflected source parameter conjugates the other zero equation and multiplies by -1/lambda. It gives no independent same-point norm. The relations (4.3) are consistent with this reflection, not a replacement for it.

For the action, B's global primitive gives C_ref=conj(C) after comparing the corresponding characteristic paths from the physical inner wall. At an arrival C=-c_- is already real, so reflection supplies the same real value. A naive same-path conjugation of the integrand in (5.1) would ignore the exchanged endpoint and characteristic direction; it is not the correct reflection law.

## 7. A conditional global circuit exclusion from the new orientation

### Precise statement

Suppose one can concatenate actual corner correspondences into a piecewise C1 BASE circuit

    s in [0,1] -> P(s)=(gamma(t(s)),conj(gamma(u(s)))),
    P(1)=P(0),

with continuous real source lifts t(s),u(s), t'(s)>0 and u'(s)<0 on its regular pieces. Suppose also that it carries a continuous FINITE actual R(s), with exp R(s)=(gamma(t(s))-a0)(conj(gamma(u(s)))-conj(a0)), and both complete actual source equations hold at every point of the circuit. Assume H or H# is nonzero at its returned base point.

Then such a circuit is impossible.

This is a CONDITIONAL circuit theorem. Existence of the circuit and continuation of the actual sheet through every exceptional endpoint are not consequences claimed from M's local proposition.

### Proof

Because both source projections return, there are integers m,n with

    t(1)-t(0)=m L, u(1)-u(0)=-n L.

The strict signs give m,n>=1. Gamma winds once counterclockwise around a0, so gamma(t)-a0 has winding m. Conjugating the opposite source coordinate reverses the winding -n of gamma(u)-a0; the second factor therefore has winding +n. The product has winding m+n>0. Every continuous logarithm along it consequently satisfies

    R(1)-R(0)=2pi i(m+n).                             (7.1)

At the returned base point, the actual single-valued source traces V,H,V#,H# are unchanged. Their full zero equations give

    4pi V=H R(0)=H R(1),
    4pi V#=H# R(0)=H# R(1).

If either H or H# is nonzero there, these force R(1)=R(0), contradicting (7.1).

If the putative circuit is already a closed path in the finite lifted arrival space, the simpler contradiction is that its continuous single-valued R has equal endpoint values while (7.1) is nonzero; the H condition is then unnecessary. For a merely closed base path the H condition explicitly prevents replacing its return by a different legal sheet. It is available at typical arrivals, but not automatically at every exceptional endpoint.

No coordinate projection was declared proper and no global finite degree was used in this proof. The finite winding integers come only from the assumed individual circuit. The new sign lambda<0 is exactly what makes the product winding a positive sum instead of a potentially cancelling difference.

## 8. Why the arrival measure and local epigraph do not yet produce that circuit

The attempted global closure stops at a specific new debt: continue and concatenate the local negative corner correspondences into a circuit while keeping the actual sheet finite and continuous through EVERY endpoint. The following possibilities are retained by the precise input.

- A contact set E={h=0} can end, accumulate, or have no interval. On neighboring pieces where h is positive or negative, the boundary of x_normal>max(0,h) is a MIXED face. The actual surface still exists there, but the two-source-parameter corner correspondence has stopped. The smooth projected u(t) away from E is not an actual corner zero map.
- Nonvanishing F_z,F_w and finite-sheet limits hold almost everywhere for the angular measure. Their exceptional null set may contain endpoints or junctions needed to close every candidate correspondence. Null arrival mass is not a removability or continuation theorem.
- Neither the corner source data nor the finite-sheet arriving set is assumed compact in the lifted sheet variable. An infinite sequence of local charts or source turns need not have a finite-sheet endpoint. This note does not duplicate M's separate harmonic-defect/tail calculation or claim that a moment estimate closes such an end.
- A countable cover by regular local epigraphs gives no finite graph, complete boundary loop, or globally defined circle map. The measure may have no corner mass at all; positive mass, if present, can be supported on contact subsets that are not arcs.
- The arrival probability measure is a measure of harmonic arrivals, not an oriented arclength current invariant under the local correspondence. Reflection invariance and upper domination of its marginals do not supply a transport identity involving lambda q(t)dt, or a rule for joining endpoints of local source arcs.

Consequently it is not legal to invoke a fixed-point theorem for an orientation-reversing circle map, or to sum local derivatives to obtain a winding count for the whole arrival set. The conditional exclusion in Section 7 is substantive, but the passage from the actual local measured correspondence to its hypotheses is the first unpaid global implication.

## 9. Failed derivations and exact terminal scope

The following attempted lines have been resolved or isolated precisely:

1. Differentiate a corner equation as if the lower source endpoint were fixed. This omits -lambda q(u) and the lambda part of D_s. Equation (4.2) is the corrected full formula.
2. Treat the contact set as a smooth arc. The derivative relation is instead justified at its nonisolated points by difference quotients; isolated points are countable and null. No interval follows.
3. Infer a positive endpoint quadratic form from lambda<0. The explicit two-complex-number diagnostic in Section 4 refutes that inference without constructing a physical example.
4. Differentiate the common action and retain only endpoint densities. The complete kernel identity (3.4) makes every interior action derivative an exact endpoint term, and (5.4) vanishes at a common zero. No monotone action law was obtained.
5. Use reflection as same-point conjugation. Equation (6.1) shows that reflection reverses the actual source path, exchanges the ordered pair, and changes the matching unwrapped turn.
6. Close every typical negative correspondence because the exceptional set is null. The specific endpoint mechanisms in Section 8 are unpaid. The valid conditional circuit obstruction does not remove them.

First open arrow for this attack: **the actual coupled arrival set yields a closed negative corner correspondence with a finite continuous actual sheet through every exceptional endpoint**. If that arrow were proved with a nonzero H or H# at the return, Section 7 would exclude it. The alternative proposed sign route has instead been reduced to the exact noncoercive relations (4.2)--(5.4); no original-source incompatibility is proved.

General N2, X2, and the original full target remain UNRESOLVED/NOT_COVERED. There is no physical counterexample construction, auxiliary illumination, parameter matching, or whole-target verifier call. All new identities and the circuit theorem remain author claims pending fresh review, and their use of M's corner proposition remains explicitly scoped.

## 10. Reproduction and source policy

Check N2b's full unwrapped arc formulas before any derivative. Differentiate both endpoint arguments and both moving limits to obtain (3.3); use the entire J series to prove (3.2). Reproduce the action cancellation through (3.4), including the lower value of each boundary bracket. Test reflection on the ordered pair and reversed actual path. Finally calculate the two integer windings of an explicitly ASSUMED circuit and compare its actual source values at the return.

Native precise requests and actual responses are preserved in runtime/A/search_008_* and search_009_*. They returned no applicable sign or closure theorem; no external result from them was imported. The public calculation is direct from the already read source identities and elementary winding. Full reasoning and failed lines are appended to native memory as R003/A.

Terminal verdict: CHECKPOINT.


<!-- END EXACT ORIGINAL BYTES -->


---

# 部件 19: results/cb2d/CB2D-R001-20261016/lanes/A/CORNER_ARC_EXTENT_ADDENDUM_006.md

作用域：Author conditional arc result, not a main theorem premise

<!-- BEGIN EXACT ORIGINAL BYTES -->

# R003/A: deterministic extent and cluster restriction for actual negative corner arcs

RH_MODE=RETHLAS_ONLY. This addendum preserves the bytes of `CORNER_NEGATIVE_CORRESPONDENCE_005.md`. It is a deterministic source-arc calculation, not M's separate harmonic-defect or sheet-tail analysis. No probability average or first absolute sheet moment is used.

## Statement and scope

Consider any GENUINE continuous piecewise C1 arc of actual source-corner arrivals of the same S. It must already be given as an arc; a closed contact set is not promoted to one. Assume its source parameters have continuous unwrapped lifts t(s),u(s), with t increasing and u decreasing on its regular pieces, and that it carries the continuous actual R and both complete phase equations. Such arcs are the possible continuations of M's proposed negative tangent correspondence.

Then:

1. Its total source-parameter variation is bounded in terms of the oscillation of Im R and a fixed geometric constant of the source wall.
2. If max(|H|,|H#|) stays uniformly positive on the arc, its total source-parameter variation and its Euclidean base-pair length are bounded. At an open end both source parameters and the actual finite R have limits.
3. If the arc continues with unbounded total source-parameter variation, then Im R tends to positive infinity in the chosen orientation, and H,H# both tend to zero. Every finite base cluster pair belongs to the simultaneous entire-source zero set {H=H#=0}.

This is a genuine restriction on every such actual continued arc. It does not prove that any given contact set contains an arc, or that exceptional joint-zero cluster points can be removed.

## Exact argument and variation bound

Let gamma have perimeter L and be positively oriented. Choose a continuous argument lift theta on R of gamma(t)-a0. Since Gamma is a Jordan curve enclosing a0,

    theta(t+L)=theta(t)+2pi.

Thus

    theta(t)=2pi t/L+b(t),

where b is a bounded smooth L-periodic real function. No pointwise monotonicity of theta is assumed; the wall need not be star-shaped or convex. Put osc b=sup b-inf b.

Along the actual arc, exp R=(gamma(t)-a0)(conj(gamma(u))-conj(a0)). Continuity makes

    Im R=theta(t)-theta(u)+2pi j                         (A.1)

for one constant integer j relative to the chosen unwrapped parameter lifts. This j is fixed by the actual sheet.

For two ordered points s0<s1, define

    V_src=[t(s1)-t(s0)]+[u(s0)-u(s1)]>=0.

Subtracting (A.1) at the endpoints gives the exact formula

    (2pi/L)V_src=Im R(s1)-Im R(s0)
       -[b(t(s1))-b(t(s0))]+[b(u(s1))-b(u(s0))].        (A.2)

In particular,

    V_src <= (L/(2pi)) [osc_arc(Im R)+2 osc b].          (A.3)

Because gamma is unit speed, the Euclidean length of the ordered base-pair arc is

    integral sqrt((t')^2+(u')^2) ds
       <= integral (t'-u') ds=V_src.                   (A.4)

This is a base-pair length estimate. No intrinsic metric bound on a global normalization or proper coordinate projection is asserted.

## The bound supplied by the actual source equations

The full source functions V,V# have continuous one-sided traces on the compact source torus Gamma x Gamma*. Set

    C_V=4pi max( sup_{Gamma x Gamma*}|V|,
                  sup_{Gamma x Gamma*}|V#| ) < infinity.

The SAME actual equations give at every point of the arc

    H R=4pi V, H# R=4pi V#.

If max(|H|,|H#|)>=delta>0 along it, then

    |R|<=C_V/delta.                                    (A.5)

Consequently (A.3) bounds its entire source-parameter variation by

    V_src <= (L/(2pi)) [2 C_V/delta+2 osc b].           (A.6)

At an open end, increasing t and decreasing u with finite total variation have finite real limits. Their source points therefore converge. Formula (A.1) gives a finite limit of Im R, while Re R is the continuous logarithm of the product of their distances to a0, which stay bounded away from zero. Thus the full actual R has a finite limit, and continuity passes both source equations to that limit.

This endpoint statement does not imply continuation of the CORNER correspondence beyond the limit. Even if the implicit graph remains regular, the contact set can end into a mixed boundary face. If its defining derivative degenerates, further graph continuation is also unpaid.

## Unbounded walks force a joint-source-zero cluster set

If V_src tends to infinity along a continued negatively oriented corner arc, formula (A.2) and the bounded periodic terms show

    Im R -> +infinity.

Since the base pair stays on the compact source torus, V,V# remain bounded. The full two equations then imply

    |H| <= C_V/|R| ->0,
    |H#| <= C_V/|R| ->0.                               (A.7)

Every sequence of such base pairs has a convergent subsequence on the compact source torus. By continuity, every cluster pair lies in {H=H#=0}. This conclusion uses BOTH actual source equations, not merely exp R=P or a formal determinant.

M's angular genericity says that actual arrival mass on either nontrivial entire zero set is zero. That does not remove a zero-mass cluster set of an infinitely continued source correspondence. An arc can approach exceptional endpoints without assigning them positive arrival mass. No recurrence, compact boundary completion, or removability theorem has been proved here.

## Consequence for the attempted global closure

The new orientation therefore gives a more precise list of possible obstructions to closing a genuine corner arc:

- It can leave the corner contact set into a mixed source face.
- It can end at a finite source point where the implicit-graph data needed for continuation degenerate.
- If its unwrapped source variation is infinite, its base cluster set must lie in the simultaneous entire-source zero set, with unbounded actual Im R.

Where the source functions stay uniformly away from simultaneous zero and the graph remains regular, uncontrolled infinite source travel has been excluded by (A.6). This does not supply the missing contact-set continuation or glue the remaining endpoints into a circuit.

The conditional circuit exclusion of the preceding note remains valid. Its first unpaid global arrow is now sharper: **close the actual negative corner correspondence across mixed exits, finite degeneracies, and the simultaneous-source-zero cluster alternatives**. Those exceptional alternatives are not eliminated by their zero angular mass.

## Dependencies and reproduction

Only the already read M004 actual logarithm, full actual source identities and continuous one-sided traces, plus the explicitly assumed negative orientation, are used. The winding basis is the same precisely targeted native query saved in runtime/A/search_009_*. No external result is imported. Reproduce the argument lift theta, retain its bounded periodic error for an arbitrary Jordan wall, derive (A.2), and use both source equations before asserting the joint-zero cluster restriction.

Author claim pending fresh review. Original N2, X2 and full target remain UNRESOLVED/NOT_COVERED. Terminal verdict: CHECKPOINT.


<!-- END EXACT ORIGINAL BYTES -->


---

# 部件 20: results/cb2d/CB2D-R001-20261016/lanes/B/DECK_COCYCLE_005.md

作用域：Author additional source formula

<!-- BEGIN EXACT ORIGINAL BYTES -->

# R003/B: actual-source quadratic deck cocycle of the common action

RH_MODE=RETHLAS_ONLY. Author calculation pending independent checking.
Only the coefficient-one original unit plane, its actual density q, both
actual phases, and the nondegenerate M004 component S are used. The stopped
cylindrical-incidence calculation is not a dependency.

## Statement and notation

Use the logarithm-sum cover X, deck T:L -> L+2pi i, and primitive Psi from
SOURCE_ACTION_002.md. Its normalization remains Psi=0 on the actual outer
wall germ, so Psi=0 on the canonical lift of S. Put

    xi=-i/2,
    alpha=alpha(U,U#),
    gamma=alpha(U,H#)-alpha(U#,H),
    eta=alpha(H,H#),
    alpha(f,g)=g d_minus f-f d_minus g.

For a point Q of X define the ACTUAL deck differences

    a(Q)=Psi(TQ)-Psi(Q),
    b(Q)=Delta(TQ)-Delta(Q),                           (D1)

where dDelta=gamma. Delta exists by the period calculation below. Neither
a nor b depends on the arbitrary additive constant of either primitive.

The full cocycle, for every integer n including negative n, is

    Psi(T^n Q)-Psi(Q)
       =n a(Q)+xi b(Q)n(n-1)/2.                       (D2)

It is quadratic, not cubic. Its two coefficients are fixed by the complete
actual source-loop integrals (D8)-(D9), not selected by normalization.
The nonzero physical pairing N does not appear as an unbalanced constant
in these coefficients. The actual single-plane behavior proves that a,b
cannot both vanish identically on X; this is an ambient statement and
does not exclude their simultaneous vanishing at an arrival.

## 1. Exactness, periods and the absence of a cubic term

All three forms are closed by their common Helmholtz equation. The cover
has fundamental group generated by the physical loop with windings (1,-1),
as proved explicitly in SOURCE_ACTION_002. On the physical inner wall,

    U=U#=0,
    d_minus U=i q ds,     d_minus U#=i conjugate(q) ds.

Consequently

    integral_physical_generator gamma
      =i integral_Gamma (q H#-conjugate(q)H)ds
      =i[-N-(-N)]=0,                                 (D3)

where the COMPLETE actual source pairing is
integral q H# ds=-N with N=||F||²/(2pi)>0. The second integral is its
conjugate, equal to the same real number. Approximation by exterior
parallel loops justifies the trace evaluation, with C1 regularity.
Thus gamma has a single-valued primitive Delta on X. Eta is entire and
closed on C² and therefore has an entire primitive E; for example path
integration along straight radial segments supplies one. Every closed
base loop has eta-period zero, not just the physical generator.

Expansion of the actual deck law U_n=U+xi nH and U#_n=U#+xi nH# gives

    T^{n*}alpha=alpha+xi n gamma+xi² n² eta,
    T^{n*}gamma=gamma+2xi n eta,
    T^{n*}eta=eta.                                    (D4)

Let lambda be any based loop in Omega with total logarithm winding +1.
Its lift from Q joins Q to TQ. Equations (D1) equal the integrals of alpha
and gamma on that ACTUAL lifted path. Any two such paths differ by a
closed X loop, whose alpha and gamma periods vanish. Integrating eta
around the projected closed path gives zero. Hence

    b(TQ)=b(Q),             a(TQ)=a(Q)+xi b(Q).

Summing successive deck increments gives (D2) for n>=0, and reversing
the recurrence proves the same polynomial for every negative n.
The formal cubic sum of n² is multiplied by integral_lambda eta=0.
This is why it vanishes; no additive constant was chosen to remove it.

Differentiating the actual differences gives the further identities

    da=xi gamma+xi² eta,       db=2xi eta=-i eta.       (D5)

Thus b descends to Omega and has an entire extension to C², since it is
2xi E plus one constant. In contrast, a generally has the nontrivial deck
increment xi b. If a physical base Q0 is used only to set E(Q0)=Delta(Q0)=0,
then the literal formulas are

    b(Q)=2xi E(Q)+b0,
    a(Q)=xi Delta(Q)+xi² E(Q)+a0,
    Psi(T^nQ)-Psi(Q)
       =xi n Delta(Q)+xi² n² E(Q)
          +n a0+xi b0 n(n-1)/2,                       (D6)

where a0 and b0 are actual loop integrals at Q0. They remain in (D6).

## 2. Exact source-loop constants, including all moving endpoints

Let the original source be the positively oriented unit-speed curve
gamma_src(s), of period ell, and let c=gamma_src(u). All source symbols
and q are extended periodically. Work at the physical source corner

    Q_c=(c,conjugate(c),log|c-a0|²).

The following path is its exterior one-sided trace: hold w=conjugate(c)
fixed and let z=gamma_src(v), u<=v<=u+ell. Its lift is the full positive
z-source loop, from Q_c to TQ_c. Define

    A(v)=integral_u^v
       J((gamma_src(v)-gamma_src(s))
          (conjugate(c)-conjugate(gamma_src(s))))q(s)ds,
    B(v)=integral_u^v
       J((gamma_src(v)-gamma_src(s))
          (conjugate(c)-conjugate(gamma_src(s))))
          conjugate(q(s))ds.                          (D7)

These are the exact full corner trace functions, U=iA/2 and U#=iB/2,
on this actual unwrapped path. In particular

    A(u)=B(u)=0,
    A(u+ell)=-H(c,conjugate(c)),
    B(u+ell)=-H#(c,conjugate(c)).

The complete original p and regular source terms have canceled here only
through the proved full interior identity Uii=U#ii=0. They have not been
dropped from a mixed point. Away from this corner loop the mixed formulas
of SOURCE_ACTION_002 must still be used.

The actual constants at this physical source lift are

    a_c=-1/4 integral_u^{u+ell} (B A'-A B')dv,          (D8)

    b_c=(i/2) integral_u^{u+ell}
          (H# A'-A(H#)'-H B'+B H')dv
       =i integral_u^{u+ell} (B H'-A(H#)')dv.          (D9)

Here H and H# are evaluated at (gamma_src(v),conjugate(c)), and every prime
is the TOTAL v derivative on that path. Integration by parts in (D9)
has endpoint term [H# A-H B]; it vanishes exactly because the final pair
is (-H,-H#) and the initial pair is (0,0). No source term is discarded.
The moving endpoint derivatives in (D8)-(D9) are explicitly

    A'=q(v)+gamma_src'(v) integral_u^v partial_z J_source(s) q(s)ds,
    B'=conjugate(q(v))
         +gamma_src'(v) integral_u^v partial_z J_source(s)
                                      conjugate(q(s))ds.              (D10)

The primed H terms retain their full integrals over the ENTIRE source.

These formulas are exterior limits of actual lifted loops. The C1
one-sided field extensions, finite source length, and bounded coefficients
justify their limits and all displayed finite integrations. There is no
probability-measure interchange here.

For an arbitrary point Q and an actual lifted path rho from Q_c to Q,

    b(Q)=b_c+2xi integral_rho eta,
    a(Q)=a_c+integral_rho (xi gamma+xi² eta).            (D11)

Thus all constants can be recovered from the original source loops.
They are independent of the path within X by exactness. A different
source starting point yields the same functions after (D11), not freely
selectable constants. Formulas (D8)-(D11) answer the additive-constant
question without setting an actual loop contribution to zero.

## 3. Reflection keeps n and -n distinct

The lifted real involution j_X satisfies j_X T=T^{-1}j_X. It exchanges
U,U# and H,H#, and changes the sign of d_minus. Antisymmetry consequently
gives alpha#=alpha, gamma#=gamma, and eta#=eta. Psi#=Psi after its actual
outer-wall normalization; Delta can likewise be normalized real at one
physical point. Applying the involution to the actual loop differences,

    b#=-b,                  a#=-a+xi b.               (D12)

In particular b is purely imaginary at a physical point and

    2 Re a=xi b there.

Writing a_center=a-xi b/2 yields

    a_center#=-a_center,
    Psi(T^nQ)-Psi(Q)=n a_center(Q)+(xi/2)n² b(Q).       (D13)

At a physical Q the linear part is purely imaginary and the quadratic
part is real. Reflection sends the expression at n to the conjugate
expression at -n. It does not identify those two deck points or produce
a modulus square. The physical constants in (D8)-(D9) obey this same
constraint, b_c=4i Re(a_c), as a check on every sign.

## 4. The exact scope of the nonzero-plane information

There is one limited nontriviality statement available from the actual
single plane: a and b cannot both be identically zero on X.

Indeed, if a=b=0 then (D5) gives eta=gamma=0. Since H is not identically
zero (the nonzero full pairing proves this), eta=0 implies H#=kappa H for
one constant kappa on C². To see this, on any open ball where H is nonzero,
both characteristic derivatives of H#/H vanish; the resulting identity
extends to C². Kappa is nonzero because H# is not identically zero.
Now gamma=alpha(kappa U-U#,H)=0 likewise gives

    kappa U-U#=lambda H

on X for a constant lambda, first on one nonempty open set and then by
analytic continuation. On the physical far-field ray r theta,

    U=exp(ikr d.theta)+O(r^(-1/2)),
    U#=exp(-ikr d.theta)+O(r^(-1/2)),
    H=O(r^(-1/2)).

Choose d.theta!=0. The alleged identity implies
kappa exp(ikr d.theta)-exp(-ikr d.theta)=O(r^(-1/2)).
Averaging after multiplication by exp(ikr d.theta) over [R,2R]
gives -1=0 as R tends to infinity. This is impossible. The H estimate
is the actual compact-source J0 estimate already fully recorded in M004;
no new radiation hypothesis or altered incidence is introduced.

This proves only ambient nontriviality. Neither N>0 nor this argument
makes a coefficient nonzero at EVERY point, at a source arrival, or on the
whole selected component. The real pairing cancels in (D3); it supplies
no nonzero period for gamma, and its sign does not determine (D8)-(D9).
A proposed inference from ambient nontriviality to nonvanishing at the
actual simultaneous-zero boundary locus has not been proved.

## 5. Exactly what the cocycle adds to an arrival

At a fixed finite base point use one reference lift Q. The two phase
equations on deck n are

    U(Q)+xi n H(Q)=0,
    U#(Q)+xi n H#(Q)=0.                               (D14)

If H and H# are not both zero, these equations already select at most one
integer n. The action condition further requires, for the ACTUAL selected
arrival of S,

    Psi(Q)+n a(Q)+xi b(Q)n(n-1)/2=0.                  (D15)

The source constants in (D15) are (D8)-(D11); Psi carries the single
outer-wall normalization and therefore the common source-wall constant
c_- from SOURCE_ACTION_002.

If H=H#=0 and U=U#=0 at the reference finite boundary point, (D14) allows
every integer. Then (D15) is a polynomial condition of degree at most two.
Unless that polynomial vanishes identically, it allows at most two integer
decks. If Psi=a=b=0 at that base lift, it imposes no restriction at all.
If the phase equations have no solution, no arrival occurs in the first
place. These alternatives retain the actual integer; none licenses a
new choice of n after taking the boundary limit.

All pointwise expressions extend continuously to finite-sheet mixed and
corner arrivals by the C1-to-Lipschitz argument of SOURCE_ACTION_002.
This extension is separate from integrating derivatives against A's
arrival probability measure. No finite-boundary exhaustion, differential
trace measure, positivity, or missing uniform integrability is assumed.

## 6. First unpaid implication and reproduction

The first unpaid implication is that the original plane-source arrival
set of the same nondegenerate S cannot satisfy the complete phase equations
and the common action equations (including (D15)) together with the
already established finite-arrival/moment restrictions. Ambient
nontriviality of the cocycle does not prove this.

Reproduce by checking (D3), expanding both deck fields before collecting
terms in (D4), integrating eta around the CLOSED projected source loop,
and inserting the full unwrapped functions (D7) into both loop integrals.
Retain the actual constants (D8)-(D11), then apply j_X T=T^{-1}j_X.
Native query 003 returned only unrelated Riemann-surface results; none is
imported. This is a direct author calculation using the fully read source
construction and M004 asymptotics, with no whole-problem verifier call.



<!-- END EXACT ORIGINAL BYTES -->


---

# 部件 21: results/cb2d/CB2D-R001-20261016/lanes/C/X2_STRESS_AIRY_SCREEN_001.md

作用域：Author sole X2 failed mechanism

<!-- BEGIN EXACT ORIGINAL BYTES -->

# R003/C: one competing X2 route — actual stress and its Airy periods

RH_MODE=RETHLAS_ONLY. This is the only X2 competitor screened in lane C. Its input is the globally conserved quadratic stress of the original actual field, rather than a characteristic-domain continuation, finite jet, Hardy source class, or a positivity assertion for U/p. Its global period obstruction is proved below. It produces no complete X2 exclusion.

## Hypotheses and dependencies

Use the original k,d,p, material, q, Sommerfeld condition for s only, and full complex F. Let U=u+iv, and let J(x1,x2)=(-x2,x1). Define on the actual exterior

    T=Re(grad U tensor grad conjugate(U))
           -( |grad U|^2-k^2|U|^2 )I/2.              (X.1)

The source normalization and exact force identity below are rederived from the R001 full-source formula; the complete R001 source file and geometry/contact/cell/errata chains were read. Elementary differential identities supply all new arguments. No retrieved paper theorem is used.

## 1. Local Airy potential and its actual monodromy

Differentiating X.1 and using Delta U=-k^2U gives div T=0. It is symmetric and

    tr T=k^2|U|^2.                                   (X.2)

Write B=J^T T J, so B11=T22, B12=-T12, B22=T11. The divergence equations say each row of B is a closed differential one-form. Locally integrate these rows to a vector g; symmetry of B says g is a gradient. Thus locally there is a real Airy potential A with

    Hess A=B,   Delta A=k^2|U|^2.                    (X.3)

The potential exists globally on the universal cover, up to an initial affine function. Single-valuedness on the physical exterior has not been established by this construction.

Let C be a positively oriented simple loop enclosing the material, tau its tangent, nu=-J tau its outward normal, and

    F_T=integral_C T nu ds,
    M_T=integral_C x cross (T nu) ds.

These are independent of the enclosing loop by div T=0 and symmetry. Along the loop,

    d(grad A)/ds=B tau=J T nu,
    d(A-x dot grad A)/ds=-x dot J T nu=x cross T nu.

Therefore one positive deck turn changes the Airy germ by

    Delta_deck grad A=J F_T,
    Delta_deck A=(J F_T) dot x+M_T.                  (X.4)

For the Jordan exterior, this is its sole topological generator. Consequently a single-valued Airy A exists precisely when both force and torque periods vanish. No elasticity constitutive law or biharmonic equation is assumed; the statement is the elementary period calculation for the Helmholtz stress.

On the original wall, grad U=q nu and U=0, hence

    T nu=|q|^2 nu/2,
    F_T=(1/2)integral_Gamma |q|^2 nu ds.              (X.5)

## 2. The original unit plane wave forces a nonzero period

For an outgoing v with wall value f and far field F_v, the complete original-source Green identity, in the problem's two-dimensional normalization, is

    integral_Gamma f conjugate(q)ds
       =F_v(d)-i/(4pi) integral_S1 F_v conjugate(F).   (X.6)

Its sign is obtained by applying Green's identity to v and conjugate(U): the original-wall term on the fluid-side domain is +f conjugate(q), the incident contribution at the large circle is -F_v(d), and the outgoing/outgoing contribution is i integral F_v conjugate(F)/(4pi). For v=s, f=-p, the far-field source formula gives integral p conjugate(q)=-conjugate(F(d)); X.6 then yields

    Im F(d)=||F||_2^2/(8pi).                         (X.7)

Take v=e dot grad s for any real constant vector e. Its trace and far field are

    f=(e dot nu)q-ik(e dot d)p,
    F_v(theta)=ik(e dot theta)F(theta).

Substituting these exact expressions into X.6 and using X.7 gives

    integral_Gamma nu |q|^2 ds
       =-k/(4pi) integral_S1 (d-theta)|F(theta)|^2 dtheta,
    F_T=-k/(8pi) integral_S1 (d-theta)|F(theta)|^2 dtheta. (X.8)

The far field is not zero: otherwise outgoing uniqueness gives s=0, contradicting p=0 on the nonempty original wall. Its smooth nonzero density cannot be supported at theta=d alone. Therefore

    d dot F_T=-k/(8pi) integral_S1 (1-d dot theta)|F|^2 <0. (X.9)

Combining X.4 and X.9 proves the actual-source obstruction

    (Jd) dot Delta_deck grad A=d dot F_T<0.            (X.10)

Thus every original nonempty material has nontrivial affine Airy monodromy. A globally single-valued Airy potential cannot be used for the original scattering field. This is a negative conclusion about the proposed stress route, not about uniqueness. The force identity itself is R001 reuse; the explicit obstruction to this proposed global potential is the present route screen.

## 3. Same data and complete cells do not remove the cost

Two equal-data materials have equal exterior fields in E, hence equal stresses there, and X.8 gives equal nonzero force periods. Subtracting their periods gives zero, which is compatible with equal data. A difference potential on a common-fluid component does not identify the two hidden fields or make a stress tensor available across either material.

For a complete active cell V from the full R001 chain, use only its own actual U_j, which has zero trace on the whole cell boundary. Its stress is divergence free inside V. Because V is simply connected in X2, an Airy potential exists there. Direct integration gives

    integral_boundary V |partial_n U_j|^2 n ds=0.     (X.11)

Corners contribute no extra point term: the field and its first derivatives remain bounded on the closure, and small circular excisions have vanishing flux. Every hidden common-fluid region stays inside the appropriate complete cells with its own U_j.

X.11 is the cell force balance already implicit in the complete eigenfunction system. It supplies no contradiction to X.9: the original-wall and exposed-envelope pieces enter with their actual differing cell orientations. Their sum cancels in the complete cell.

Moreover, on any regular zero-wall point with q nonzero, B has eigenvalues |q|^2/2 in the tangent direction and -|q|^2/2 in the normal direction. In particular

    det Hess A=-|q|^4/4<0.                            (X.12)

The Airy potential is subharmonic but not convex there. Treating X.3 as a convexity estimate would already fail on the original wall of an actual scatterer.

## 4. Exact full-cell diagnostic for the remaining subharmonicity argument

To test the claim that two independent phases, a complete Dirichlet cell, a single-valued A, and Delta A>=0 force the field to vanish, take

    Q=(0,pi)^2, k^2=5,
    U=sin x sin(2y)+i sin(2x) sin y.                  (X.13)

Both phases are real-linearly independent, solve the same Helmholtz equation throughout the plane, and vanish on every side of Q. For one real term h=sin(mx)sin(ny), k^2=m^2+n^2, set

    A_mn=n^2 x^2/8+m^2 y^2/8
         +k^2 cos(2mx)/(16m^2)+k^2 cos(2ny)/(16n^2)
         -cos(2mx)cos(2ny)/16.                        (X.14)

Differentiation gives A_yy=T_xx, A_xx=T_yy and A_xy=-T_xy for h. Hence A=A_12+A_21 is an exact single-valued stress potential for X.13, with

    Delta A=5[sin^2 x sin^2(2y)+sin^2(2x) sin^2 y]>=0,

and all full-cell force/torque periods vanish. It is nonzero. Thus the proposed residual maximum-principle/convexity shortcut is false even for a complete convex cell with two independent phases. Scaling x,y by k/sqrt(5) gives the same diagnostic for any prescribed positive k.

This is not an actual same-data pair: it has no original coefficient-one plane-wave-plus-outgoing decomposition. It refutes only the weakened intermediate stress claim after that decisive source data has been discarded. No physical counterexample search is performed.

## First unsupported implication and route decision

The one remaining stress-route implication would be: the equal nonzero affine monodromy and the complete, separately retained actual cell stresses force an incompatible global inequality or period relation. The derivation supplies no such relation. The naive zero-period potential is false by X.10, and replacing it by cell subharmonicity fails by X.13-X.14. Correctly retaining the periods returns the known force balances; their re-expression is not new uniqueness progress.

This competing route is therefore frozen after this exact screen. No second X2 mechanism is opened in lane C.

## Reproduction and source boundary

Differentiate X.1 to verify conservation, integrate the two closed-row forms to derive X.4, and check the Green identity constants against the stated far-field normalization. For X.14 take its three second derivatives; no numerical approximation or spectral truncation is involved. Native theorem search and the narrow web fallback are saved in logs. Returned external papers are not used as proof dependencies. The entire calculation is public above.

Terminal verdict: CHECKPOINT


<!-- END EXACT ORIGINAL BYTES -->


---

# 部件 22: results/cb2d/CB2D-R001-20261016/math/FAILED_COMMON_SOURCE_FACTOR_008.md

作用域：Author intermediate function diagnostic only

<!-- BEGIN EXACT ORIGINAL BYTES -->

# M / R003 / failed closure at nonisolated common source zeros

RH_MODE=RETHLAS_ONLY. Complete failed-method draft. This is NOT an obstacle construction, changed physical illumination, or physical counterexample search. It tests the specific implication needed after M_ISOLATED_SOURCE_BARRIER_007: whether entire Helmholtz/Herglotz structure alone excludes a nonisolated simultaneous zero of the two reflected source transforms.

## 1. The intended original-source inference

For the original actual source,
  H(z,w)=-integral_Gamma J((z-a)(w-conj(a)))q(a)ds,
and H# is its reflected physical conjugate. M007 excludes isolated joint zeros as accumulation points of unbounded actual sheets. To close the remaining corner-only case by that route one would need to rule out the surviving NONISOLATED joint-zero set for these particular transforms of the fixed-plane density q.

The attempted weaker inference is:
  an entire Helmholtz wave with a smooth Herglotz density
  and its reflected phase have only isolated common complex zeros.
This implication is false, as the exact function-theoretic calculation below shows. It does not settle the actual-q implication.

## 2. Exact Herglotz diagnostic

Use characteristic variables z=x+iy, w=x-iy and the entire one-variable function
  h(t)=sum_{j>=0} (-1)^j k^(2j+1)t^j/[2^(2j+1) j! (j+1)!].
Define
  H0(z,w)=z h(zw), H0#(z,w)=w h(zw).                  (2.1)
The coefficients are real. On the physical slice w=conj(z),
  H0=J1(kr) exp(i theta), H0#=J1(kr) exp(-i theta),
with their entire values at r=0. Hence they are reflected phases of one field, not independent choices.

Direct differentiation of the series gives
  4 partial_z partial_w H0+k^2 H0=0
and the same for H0#. Equivalently h satisfies
  t h''+2h'+(k^2/4)h=0.
The coefficient recurrence verifies this also at t=0.

They are smooth-density Herglotz waves:
  H0(x,y)=(1/(2pi i)) integral_0^(2pi)
       exp(ik(x cos phi+y sin phi)) exp(i phi) dphi,
  H0#(x,y)=(1/(2pi i)) integral_0^(2pi)
       exp(ik(x cos phi+y sin phi)) exp(-i phi) dphi.   (2.2)
For a direct proof, write the plane exponential as
  exp[(ik/2)(z exp(-i phi)+w exp(i phi))]
and multiply its two absolutely convergent power series. The first integral selects powers with the z exponent one larger than the w exponent, giving precisely z h(zw); the second selects the reversed exponents. The factors 1/(2pi i), all powers of k/2 and all factorials in (2.1) follow directly. No Jacobi-Anger identity is imported without proof.

There exists t0>0 with h(t0)=0. Here is the exact paid source route for this fact. Nemes arXiv:1606.07961, theorem 1.5 and appendix A, read in the same primary-source ranges as A_SOURCE_GROWTH_FOLLOWUP_003, applies with order nu=1 and truncation m=1, since 1<1+1/2. Its coefficient is a1(1)=3/8 and terminant order is 1. On the imaginary axes of the K argument, appendix B (B.1) bounds that terminant by one. The two Hankel connections and J1=(H1_1+H2_1)/2 give, for real r>0,
  J1(r)=sqrt(2/(pi r))[cos(r-3pi/4)+e(r)],
  |e(r)|<=3/(8r).                                    (2.3)
The original full K remainder theorem has |arg zeta|<3pi/2, real nu with |nu|<m+1/2, and the displayed coefficient/terminant bound. Thus both zeta=plus or minus i r satisfy every condition; no large-order assertion is used. The source's printed reversed remainder-difference equation (3.7) is not used.

At r_j=3pi/4+j pi with r_j>3/8, the bracket in (2.3) has sign (-1)^j. Continuity gives a positive zero r_* between two successive such values. Set t0=(r_*/k)^2. Then h(t0)=0, and the entire complex curve
  z w=t0
is contained in the common zero set of H0,H0#. It is nonisolated. The fields are not constant multiples: on the physical plane away from their zeros their ratio is exp(2i theta).

On that curve the two complex gradients are respectively
  z h'(t0)(w,z), w h'(t0)(w,z),
so their Jacobian determinant vanishes. The same conclusion holds if h'(t0)=0. Thus the derivative-degeneracy restriction alone does not eliminate this diagnostic either.

## 3. What the diagnostic does and does not establish

The calculation defeats the stated weaker entire-Helmholtz plus smooth-Herglotz implication. It retains fixed k, two reflected phases and a smooth angular density. It does NOT make this density the far field or normal trace of an original sound-soft obstacle illuminated by the fixed coefficient-one p. No obstacle, second wall, actual q, equality of scattering data, or outgoing total-field experiment is constructed or optimized.

The missing original information is precisely the coupled pair
  U=p-Sq, U|Gamma=0, s outgoing,
  H=-integral J q,
with q from that same physical solution. A freely specified Herglotz density cannot replace it. This failed implication therefore cannot refute the target and cannot authorize an auxiliary-illumination project.

## 4. Why division by a common factor has not closed the actual route

Suppose locally the actual H,H# share a holomorphic factor K:
  H=K h1, H#=K h2.
The actual determinant factors as
  V H#-V# H=K(V h2-V# h1).
The selected actual component is not declared to be K=0: its starting physical germ has H!=0. Away from K=0 it belongs to the residual equation
  V h2-V# h1=0,
and its actual logarithm remains
  R=4pi V/(K h1)
where the denominator is nonzero.

Dividing the determinant does not remove K from the full source equations or from R. It also does not make V,V# holomorphic through an arbitrary smooth source wall. Their full characteristic source jumps survive in the residual expression. No estimate bounds the residual quotient or proves legal continuation across the nonisolated joint-zero source set. Treating that set as a removable interior divisor would confuse a source-boundary limit with an interior point of Omega; M004's interior pole removal does not pay this boundary step.

The path-to-anchor argument in M007 genuinely fails here at a specified line: every small full sphere around a nonisolated joint zero can meet the joint-zero set, so the positive minimum m used there is no longer supplied. Choosing a different sphere or deleting the common factor does not prove that the actual path crosses a positive-joint-source barrier.

## 5. Decision and reproduction

The new source-specific attack has reached a precise boundary. M007 removes isolated joint-source zeros by global connectedness. Entire/Herglotz structure alone cannot remove the remaining nonisolated set, and factor division does not preserve a positive barrier. No displayed argument uses the original fixed-plane source to repair either failure.

First open arrow:
  the COMPLETE original-source equations and common action exclude the surviving mixed-collar / nonisolated-joint-source-zero arrival alternative for the actual N2 component.

Reproduce the absolutely convergent Fourier power-series selection in (2.2), the scalar h recurrence, the order-one remainder conditions and sign change in (2.3), then inspect the exact residual source equations after dividing K. This is a preserved failed closure, not a new calibration theorem claimed as the main deliverable. Terminal status for the original problem: CHECKPOINT.



<!-- END EXACT ORIGINAL BYTES -->


---

# 部件 23: results/cb2d/CB2D-R001-20261016/math/FAILED_ENDPOINT_JET_BRIDGE_009.md

作用域：Author failed actual endpoint-jet bridge

<!-- BEGIN EXACT ORIGINAL BYTES -->

# M / R003 / full endpoint-jet probe and its unpaid source term

RH_MODE=RETHLAS_ONLY. This is a failed global closure calculation, not a theorem excluding N2. It answers the concrete SUP011 probe using only the original actual q, both phases, the complete N2b jumps and the same actual S. No auxiliary physical illumination or obstacle is selected. All previously frozen artifacts remain unchanged.

## Exact input and intended implication

R001 B/BOUNDARY_JET_PROOF_001 proves that every fixed real phase Re(exp(-i alpha)q) of the original wall normal has a finite-order first nonzero tangential jet at each of its zeros. The proof uses local conformal flattening, odd reflection and its displayed weighted estimate, then the planar harmonic leading polynomial. This is a statement on the ORIGINAL real wall, for a FIXED alpha. It is not a finite-order statement for H, H#, the determinant, or their restrictions to an off-diagonal source torus.

The attempted bridge is: unbounded actual sheet arrivals accumulating at a nonisolated joint source zero, with degeneration of the component derivatives, force all jets of one such fixed real-phase q to vanish at one original endpoint. The calculation below does not establish that bridge. It identifies the term preventing the proposed deduction already at first order and retains its higher-order version.

## 1. Separate the bounded arc from the actual integer

In a local parameter chart fix real endpoint representatives t,u, period L, and let n be the ACTUAL unwrapped integer at that arriving sheet. Set
  P(t,u)=(gamma(t),conjugate(gamma(u))),
  K(t,u;s)=J((gamma(t)-gamma(s))(conjugate(gamma(u))-conjugate(gamma(s)))),
  I_q(t,u)=integral_u^t K(t,u;s)q(s)ds,
  H_q(P)=-integral_0^L K(t,u;s)q(s)ds.
Here H_q=H, H_conjugate(q)=H#. The periodicity of gamma and q gives the EXACT identity
  A_n(t,u)=integral_u^(t+nL) K(t,u;s)q(s)ds
           =I_q(t,u)-n H_q(P(t,u)).                       (1.1)
It holds for positive and negative n and arbitrary ordering of t,u. At a common corner zero of the actual two phases,
  I_q=n H_q,  I_conjugate(q)=n H_conjugate(q).            (1.2)
No endpoint or regular source term has been discarded: (1.1) is N2b's complete corner trace. On a mixed face one must instead retain its U^ie remainder as well.

Let lambda be a real differentiable source correspondence derivative, and write T=partial_t+lambda partial_u at the contact. A005 proves the first derivative of A_n vanishes at nonisolated contacts of its fixed local chart. This is valid at almost every good corner by nonatomicity; it neither creates an arc through a closed set nor compares integers on different local components. Substituting all endpoint terms gives
  q(t)-lambda q(u)
  + integral_u^t (T K)(t,u;s)q(s)ds
  - n (T H_q)(P(t,u))=0,                                (1.3)
and the second equation with conjugate(q). Explicitly,
  T K=J'(r_s)[tau(t)(conjugate(gamma(u))-conjugate(gamma(s)))
          +lambda conjugate(tau(u))(gamma(t)-gamma(s))].
The last term in (1.3) is the full-turn contribution, not an error term.

## 2. The first surviving term at an unbounded-sheet cluster

At a sequence of finite good arrivals with |n_j| tending to infinity and compact base, (1.2) gives H_q(P_j)=I_q(P_j)/n_j, hence H_q(P_*)=0. It gives NO implication I_q(P_*)=0. The bounded short-arc term can converge to a nonzero value while the whole-period transform is of order 1/n_j. The same is true for the reflected phase.

Even under the additional favorable boundedness of lambda_j, equation (1.3) only gives
  n_j T_j H_q(P_j)
    =q(t_j)-lambda_j q(u_j)+integral_(u_j)^(t_j) T_jK q.
The right side is bounded and may converge to a nonzero value. Thus T_j H_q tending to zero does not permit setting n_j T_j H_q to zero. This is exactly the first unpaid limit. If lambda_j is unbounded, even this boundedness simplification is unavailable; reparameterizing by a unit tangent still leaves the scaled source derivative from M007,
  R dH_q(v)=4pi dV_q(v)-H_q dlog P(v),
with the complete, potentially nonzero dV_q. Neither formulation deletes the forcing.

Suppose more strongly, without claiming it follows, that one has a smooth limiting joint-zero curve and T H=T H#=0 on it. That does not establish that the ACTUAL arriving zeros lie on that curve or that their scaled transverse derivatives tend to zero. Even if one also assumes I_q=I_conjugate(q)=0 on a limiting contact arc, differentiation yields the full endpoint/nonlocal balance in (1.3) without the n term; it does not separately set either endpoint density to zero.

Reflection swaps the ordered endpoints and conjugates the other phase. It does not replace the off-diagonal kernel by a real kernel at the same point. The endpoint sum for lambda<0 remains a sum of complex values, not a nonnegative scalar.

## 3. Higher endpoint derivatives retain the same debt

For clarity assume a genuine C^m contact arc u=u(t) and one fixed n on its chart. This is an EXTRA regularity hypothesis for this diagnostic calculation, not a conclusion about arbitrary angular arrival sets. Repeated Leibniz differentiation, with D=d/dt along that arc, gives for every available m>=1
  D^m I_q
    =q^(m-1)(t)-(u')^m q^(m-1)(u)
       +E_m[q,gamma,u]
       +integral_u^t D^m K(t,u;s)q(s)ds,               (3.1)
where E_m is exactly the finite sum of all lower endpoint terms generated by Leibniz differentiation. Its density derivatives have order at most m-2. Formula (3.1) follows by induction: differentiate the two displayed highest endpoint terms; the new top orders are q^m(t) and -(u')^(m+1)q^m(u); differentiating the previous lower terms and the moving limits of the last integral supplies the next E_(m+1), while the interior derivative supplies integral D^(m+1)K q. At m=1, E_1=0. This recurrence specifies every term rather than calling it negligible.

For example, writing K_t^D=D K at fixed s,
  E_2=-u''q(u)+K_t^D(t,u;t)q(t)
                    -u'K_t^D(t,u;u)q(u).
The evaluations are retained; their kernels need not vanish off the diagonal. The full identities are
  D^m I_q=n D^m(H_q o P),                              (3.2)
and their conjugate-density companions. Thus the highest endpoint jets are coupled to the other endpoint, lower geometric jets, the full interior kernel jet and the scaled whole-period jet. The mixed kernel equation
  partial_v partial_u A_n=-(k^2/4)tau(v)conjugate(tau(u))A_n
does not set pure derivatives to zero and supplies no closure of these nonlocal jets.

On a merely C2 projected graph only the justified finite derivatives may be used. Even if a smooth function vanishes to all orders on the accumulation set of a smooth contact parameterization, the object flat in this statement is A_n along that parameterization, not a fixed real phase of q at either endpoint. Equations (3.1)--(3.2) show the difference.

## 4. Result and reproducibility

The physical finite-order theorem therefore remains consistent with all currently established actual-source arrival restrictions. This probe establishes neither a finite-type estimate for H/H# on the source torus nor an upper bound on their joint sublevel mass. No all-order vanishing of Re(exp(-i alpha)q) with one fixed alpha has been derived.

The failed line is precisely deletion of n D H (already at first order), or subsequent deletion of the nonlocal kernel and second endpoint terms. A new estimate controlling these quantities by the original fixed-source condition would be substantive input; re-differentiating the same balanced identity is not such an estimate.

Reproduce (1.1) by periodicity before differentiating. Keep n fixed within each local arriving chart. Use N2b's full mixed formula when one endpoint leaves its source. Differentiate both limits, both coordinate arguments and the regular terms. Compare the resulting quantity with the actual statement and proof of R001 B3--B5; do not substitute a transform zero for an original physical phase-normal jet.

First open arrow of the current main chain: the complete original-source relations exclude the general N2 mixed-arrival / nonisolated joint-source-zero tail alternative.
Terminal verdict: CHECKPOINT.



<!-- END EXACT ORIGINAL BYTES -->


---

# 部件 24: data/cb2d/CB2D-R001-20261016.md

作用域：ORIGINAL COMPLETE TARGET — UNRESOLVED, exact original bytes

<!-- BEGIN EXACT ORIGINAL BYTES -->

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


<!-- END EXACT ORIGINAL BYTES -->
