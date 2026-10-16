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
