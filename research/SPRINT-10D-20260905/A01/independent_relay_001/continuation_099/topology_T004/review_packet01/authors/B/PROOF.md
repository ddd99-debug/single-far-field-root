# B complete author derivations for two mechanism tests

Status: AUTHOR_DERIVATION. No fresh reviewer or verifier has been requested. These are scoped results, not a proof of CB or SC. The exact complete target and its quantifiers remain in the task packet. This file proves the statements in STATEMENT.md; it does not substitute a narrower statement for the original target.

## 1. Physical setup and fixed exterior foundation

Fix k>0 and d in S² and p(x)=exp(ik d·x) with coefficient one. D_- and D_+ are bounded C∞ materials with connected exteriors, closure(D_-) compactly contained in D_+. Write Σ=∂D_-, Γ=∂D_+, Ω=D_+\closure(D_-). The normal ν on each material points into its own exterior; the shell normal is -ν_- on Σ. All statements below retain the complete surfaces.

U=p+s denotes the actual Dirichlet response of D_- in G_-=R³\closure(D_-); s alone is outgoing. Set a=∂ν_-U, F=U|Γ, q=∂ν_+U|Γ. P is the complete outgoing inner Dirichlet solution operator, Cg=Tr_Γ Pg and Dg=∂ν_+Pg. K h=-C(a h). Real controls h on Σ and t on Γ have L(h,t)=Kh+qt. Smooth controls are actual normal velocities; L² spaces below are their Hilbert completions, not a claim that every L² velocity is an admissible geometry.

The fixed exterior foundation used here is exactly the one rederived in C069 phase063/SUBMITTED_PROOF_REQ2.md, Sections 1–5 and its complete appendices. For clarity the necessary statements and proof mechanisms are specified here, independently of that file's verdict:

1. For a fixed smooth compact obstacle with connected exterior, outgoing Dirichlet data determine a unique solution. A combined single/double-layer boundary operator has index zero, and its nullspace vanishes by the exterior imaginary Green identity, Rellich, the interior impedance identity and the jump relations. This construction works on L² and the smooth Sobolev scales. Conjugation gives the incoming problem.
2. The complete Dirichlet Green function G^+(y,x), with (Δ+k²)G^+=-δ, has zero inner trace and is outgoing. Its reciprocity follows by the bilinear second Green identity for two outgoing Green functions, whose large-sphere boundary contribution cancels. Thus Pg(x)=∫Σ g(y)∂ν_yG^+(y,x)dS_y. All interaction with the old obstacle is included. Separation makes this kernel and all its fixed surface derivatives smooth on Σ×Γ.
3. A fixed small C^(2,α) normal-graph neighborhood has uniformly bounded exterior solution operators. Pull back to a fixed truncated exterior with the full outgoing DtN on the artificial enclosing sphere. The transformed elliptic form is C² in the graph and stays invertible by a norm-small Neumann argument. Interior estimates away from the obstacle give C² parameter dependence in every fixed local smooth norm. Differentiating the complete zero trace gives w_h=P[-a h]. Differentiating outer evaluation gives q t. The remainder is locally quadratic. No global moving-family inverse is asserted.
4. On a sphere enclosing the fixed obstacle, the solution and Green kernels have complete outgoing expansions or, equivalently, the full Green representation from their Cauchy data there. Differentiating exp(ik|x-y|)/(4π|x-y|) for y in a fixed compact set shows uniform bounds |s(x)|≤M0/|x|, |∇s(x)|≤M1/|x| and |Kh(x)|≤A0||h||_(L²Σ)/|x| for all |x|≥r0. The kernel bound in the last assertion follows first in L²Σ from the separated full Poisson kernel on the enclosing sphere and then by the representation outside it. M0,M1,A0,r0 are finite for the actual fixed obstacle. They are not universal constants or numerically certified values.

These four facts suffice below. None imports a spectral multiplicity assumption, an extension through material, a free complex physical loading, or a truncated angular expansion.

## 2. Complete real adjoint and exact range distinction

Use the real pairing (f,g)_R=Re∫conj(f)g and the complex adjoint C* defined by ∫conj(ψ)Cg=∫conj(C*ψ)g. Then

    L*ψ = (-Re(conj(a)C*ψ), Re(conj(q)ψ)).                 (2.1)

Indeed, inserting -C(a h)+q t into the pairing and using that h,t are real yields exactly the two coefficients in (2.1). Thus the real annihilator of the closure of the range consists of ALL ψ satisfying

    Re(conj(a)C*ψ)=0 on Σ,   Re(conj(q)ψ)=0 on Γ.          (2.2)

On {q≠0} the second condition is equivalent to ψ=i q v for a real v. If q approaches zero, only qv∈L² follows, not v∈L². On Z={q=0}, ψ is unrestricted by the second condition but still must satisfy the first. Treating v as an unweighted global L² variable is justified only after a nonvanishing bound or a precise weighted-domain choice.

If |q|≥κ>0 everywhere, define Bh=Im(conj(q)Kh). Its real adjoint is

    B*v=-Re(conj(a)C*(i q v)).                            (2.3)

Then L(h,t)=-F is equivalent to Bh=-Im(conj(q)F), together with t=-Re(conj(q)(F+Kh))/|q|². Without nonvanishing, the exact condition is instead

    -(F+Kh) belongs to q C∞(Γ;R),                         (2.4)

where (2.4) includes the full complex equation on Z and smooth real divisibility across Z. Merely imposing Im(conj(q)(F+Kh))=0 and F+Kh=0 on Z need not imply (2.4): locally q=x²+y² and e=x are smooth, satisfy the scalar condition and e(0)=0, but e/q has no continuous extension. This is an algebraic divisibility countertest, not a claim that this exact local q jet has been realized by a physical pair. Section 7 supplies a separate actual q-zero construction.

Orthogonality to (2.2) characterizes closure of the Hilbert range, not exact range. The exact Hilbert test is the existence of M<∞ such that

    |(ψ,e)_R|≤M ||L*ψ|| for every ψ.                      (2.5)

Necessity follows from Cauchy–Schwarz. Conversely (2.5) defines a bounded functional L*ψ↦(ψ,e)_R on ran L*, independent of the representative. Extend it to the control Hilbert space and use its Riesz representer u; then (ψ,Lu)_R=(ψ,e)_R for all ψ, so Lu=e. This argument supplies no value of M for e=-F, nor smoothness, analyticity or admissibility of u. It is a test whose actual value must be estimated, not an assumed inverse.

## 3. Incoming realization and the complete nonradiating part

Let G^-=conj(G^+). For ψ∈L²(Γ) put

    z_ψ(y)=∫Γ G^-(y,x) ψ(x)dS_x, y∈G_-\Γ.

Then z_ψ is incoming, has zero inner trace, is continuous across Γ and satisfies

    (Δ+k²)z_ψ=-ψ δ_Γ,
    ∂ν_+z_ψ|exterior - ∂ν_+z_ψ|shell = -ψ,
    ∂ν_-z_ψ|Σ=C*ψ.                                      (3.1)

The last formula follows directly by differentiating the full kernel at Σ. The jump sign follows by integrating the distributional equation across Γ. Thus (2.2), together with (3.1), is a complete incoming PDE characterization of the real adjoint kernel; it retains radiating as well as nonradiating dual states.

Define the complete shell Dirichlet eigenspace

    E={φ∈H¹_0(Ω):(Δ+k²)φ=0}.

The NONRADIATING elements of ker L* are exactly the outer normal traces b_φ=∂ν_+φ of those φ∈E satisfying

    Re(conj(a)∂ν_-φ)=0 on Σ,
    Re(conj(q)b_φ)=0 on Γ.                               (3.2)

Proof: zero incoming far field implies z_ψ=0 in G_+ by incoming Rellich and continuation. Its shell restriction is in E, and (3.1) gives ψ=b_φ. Equations (2.2) become (3.2). Conversely extend such a φ by zero into G_+. It has distributional source -b_φδ_Γ and zero inner trace; uniqueness for the incoming sourced problem identifies it with z_(b_φ). Hence b_φ lies in the real adjoint kernel and is nonradiating. This uses the entire E with no simplicity or multiplicity bound.

This is not a proof that every annihilator is nonradiating. Any claim of a finite-dimensional cokernel based on E alone must still exclude the radiating solutions of (2.2)–(3.1). That implication is open here.

For completeness, C and C* are injective as complex L² transfer maps. If Cg=0, exterior Dirichlet uniqueness makes Pg zero outside Γ and unique continuation makes it zero throughout G_-, so g=0. If C*ψ=0, z_ψ has zero Cauchy data on Σ, hence is zero in the connected shell. Its zero trace on Γ then forces its incoming exterior solution to be zero; the jump gives ψ=0. The shell of nested ball-like solids is connected, as in all concrete geometries here. For a more general geometry this last argument is restricted to shells whose relevant components connect to Σ. Complex injectivity does NOT imply real injectivity or a bounded real inverse for L.

## 4. Actual residual defect and geometric null directions

Green's second identity between conj(U) and Pg on Ω gives

    ∫Γ conj(F)Dg - (Cg)conj(q) + ∫Σ g conj(a)=0.

Therefore

    C*q=a+D*F,
    L*(i q)=(Im(conj(a)D*F),0).                           (4.1)

At a hypothetical exact pair F=0, φ=iU|Ω lies in E, and (3.2) shows iq is a nonzero nonradiating annihilator. It is nonzero because zero U and zero q on an outer open patch would force U≡0, contradicting the unit plane at infinity. Off root the D*F defect remains. This agrees with the lead's independently derived current identity and is not counted as a new terminal result.

There are also genuine joint kernel directions at a hypothetical root. For every translation vector v, h=v·ν_-, t=v·ν_+ gives L(h,t)=0 at F=0. Indeed U_(D_-+εv)(x)=exp(ikεd·v)U(x-εv); its derivative is outgoing because its incident derivative cancels. Pulling back a simultaneously translated zero outer wall leaves zero. Rotation about the d-axis similarly gives a kernel direction unless its normal velocity vanishes by symmetry. At a nonzero residual the same translations only reparametrize the trace and multiply it by a unit complex phase; they do not decrease its pullback modulus. A successful inverse must account for these symmetries, not treat all joint controls as unique.

## 5. A source-dependent near-annihilator on remote nonspherical walls

Take e3=d and the triaxial ellipsoid E={x1²+(5x2/6)²+(5x3/7)²<1}. Fix D_-=(1/k)E and D_+(R)=(R/k)E for R>2. Both are complete analytic strictly convex SC materials, with connected boundaries and exteriors and positive separation. They are not spheres. No matched or near-matched field is presumed.

Let r=|x| on Γ_R. On the cap P_R where ν_+·d≥β, for any fixed β∈(0,1), write b=ν_+·d and s_n=∂ν_+s. The exact formula is

    F=p+s,  q=ik b p+s_n,
    Im(conj(q)F)=-k b+E_R,
    |E_R|≤k M0/r+M1/r+M0M1/r².                           (5.1)

If r≥r0 and M0/r≤β/8 and M1/(kr)≤β/8, then |E_R|≤k(β/4+β²/64)<kβ/2. Hence Im(conj(q)F)≤-kβ/2 throughout the cap; also |q|≤k(1+β/8)≤9k/8 and |q|≥k(β-β/8)>0 there.

Choose any nonnegative smooth cap weight v_R supported strictly inside P_R with ∫Γ_R v_R=1, and define ψ_R=i q v_R. This is a fully source-dependent actual dual test, not a fabricated high-frequency residual. Its outer adjoint component is zero exactly. Equations (5.1) and the full kernel estimate give

    (ψ_R,F)_R≤-kβ/2,
    |(ψ_R,Kh)_R|≤(9k/8)(A0/r_min)||h||_(L²Σ),
    Re(conj(q)ψ_R)=0,                                   (5.2)

where r_min=min_(supp v_R)|x|≥R/k. Thus a local actual-residual moment stays bounded away from zero while the inner adjoint norm is O(R^-1). The global current integral being zero merely requires compensation elsewhere on Γ_R; it does not cancel this localized test.

For an approximate linear correction e=F+Kh+qt with arbitrary REAL outer t, (5.2) yields

    ||h||_(L²Σ) ≥ (r_min/A0)(4β/9 - ||e||_L∞(supp v_R)). (5.3)

In particular an exact correction costs at least 4β r_min/(9A0). For any error bound at most β/9 it costs at least β r_min/(3A0). If X is an analytic or weighted control space with ||h||_(L²Σ)≤C_X||h||_X, divide these lower bounds by C_X. Reweighting the codomain cannot remove this physical cost. R-dependent control norms with degenerating C_X do not supply a uniform physical bound.

Every fixed R satisfying the finite displayed inequalities is an actual finite nonspherical pair. M0,M1,A0 are source-dependent finite constants defined by the exact full response; no numerical threshold is claimed. This excludes the named mechanism B-R: uniformly bounded inner-control correction of the actual residual on ever more remote analytic trial walls, even with unrestricted real outer velocity and arbitrarily regular targets. It does not exclude finite nonremote pairs or inner obstacles whose true scattering response grows with R.

## 6. Test of the proposed one-phase-first and nonlinear repairs

At the positive axial pole x_R=(7R/(5k))d one has ν_+=d. Set μ_R=conj(q(x_R))/|q(x_R)|, fixed throughout the following short normal segment. By (5.1), μ_RF(x_R)=-i+O(r^-1), so its REAL part is O(r^-1), whereas its imaginary part is -1+O(r^-1). For |t|≤1/(8k), the complete field gives

    Re(μ_R ∂t U(x_R+t d))=k cos(kt)+O(r^-1)≥k/2

for sufficiently large r. The O(r^-1) bounds and their fixed derivative versions follow from the complete Green representation in Section 1. Endpoint signs and monotonicity therefore give a unique scalar first-phase root H_R with |H_R|≤C/(kr). At that root,

    Re(μ_R U(x_R+H_Rd))=0,
    |Im(μ_R U(x_R+H_Rd))|=|U(x_R+H_Rd)|≥1/2.            (6.1)

This is an actual scalar solve at the pole, uniformly extendable to a sufficiently small fixed-angle cap. It is NOT an assertion that the full closed-wall one-phase problem is globally solvable. It shows that even if such a global solve exists, a tiny first-phase displacement is not an actual near-root: its remaining second phase on this cap is order one.

The nonlinear countertest is stronger than the linear estimate within a declared safe neighborhood. Let inner materials vary over a sufficiently small fixed C^(2,α) graph neighborhood of D_-. Section 1 gives uniform |s_ρ(x)|≤M/|x| for |x|≥r1. Consequently every such actual total field satisfies

    |U_ρ(x)|≥1/2 for |x|≥R_*=max(r1,2M).                (6.2)

Any complete outer zero wall for any inner geometry in this neighborhood must lie inside the closed ball of radius R_*. In particular a remote initial outer pole of radius r must travel Euclidean distance at least r-R_* before it can be a point on any such endpoint. For a parametrized material outer deformation its accumulated point speed has at least this cost; the same statement holds as a Hausdorff distance bound without a parametrization.

Therefore the repairs 'iterate uniformly small bounded-background moves while retaining a remote outer wall' and 'the first-phase graph is tiny, so the remaining residual is tiny' both fail. A method may escape by bringing the entire outer wall back a macroscopic distance, leaving the safe inner family or producing much larger true scattering amplitude. Those possibilities are not excluded. No cumulative finite-endpoint theorem in that remaining regime has been proved.

## 7. Actual smooth SC geometry with an open q-zero patch

Keep the same actual triaxial inner obstacle. Its reflection σ(x1,x2,x3)=(-x1,x2,x3) fixes both D_- and the original p. Exterior uniqueness gives U∘σ=U in its actual exterior. Thus ∂x1U=0 throughout the plane x1=0 outside the inner solid.

Choose L sufficiently large that B_L contains D_- with positive margin and |s(x)|<1/2 on a small ball about x0=Ld. Start with D_+^0=B_L. In that small ball its boundary is the graph x3=f(x1,x2)=sqrt(L²-x1²-x2²). The following compactly supported ambient operations give an exact C∞ ball-like outer material with a flat patch through x0:

1. In a still smaller cylinder set f to L by the ambient map (x1,x2,x3)↦(x1,x2,x3+χ(x1,x2,x3)(L-f(x1,x2))). Choose χ=1 near the graph over a small disk and supported in the chosen fluid ball. Extend f smoothly only where the cutoff needs it. By taking the disk/cylinder small relative to L, |L-f| times ||∂3χ||<1/2. The derivative in x3 is then positive, so each vertical line map is strictly increasing, identity outside a compact set, and the ambient map is a diffeomorphism. The boundary now contains a horizontal flat disk.
2. Centered at x0, apply x0+R_(θ(|x-x0|))(x-x0), where R is rotation about e2, θ=π/2 on a neighborhood of that disk and θ=0 outside the chosen fluid ball. Radius is preserved, and rotating by -θ(radius) is the explicit inverse; θ is constant near zero, so the map is smooth there. The flat disk rotates into x1=0 and its normal is ±e1.

Both ambient diffeomorphisms are the identity near D_-. Their image D_+ is bounded, one-sided smooth, diffeomorphic to a ball, still contains closure(D_-) with positive separation, and has connected exterior and connected whole boundary. The outer material is nonspherical. On the resulting open flat patch P,

    q=∂ν_+U=0,    |F|=|U|≥1/2.                         (7.1)

For every nonzero t∈C_c∞(P;R), L(0,t)=0. Therefore this actual smooth-class joint differential has an infinite-dimensional kernel in its outer control factor. The scalar projected equation is identically zero on P even though both real components of the actual residual have not been cancelled. This refutes universal assertions of nonzero q, finite-dimensional transport kernel or adequacy of a scalar projection on all smooth ball-like pairs.

A specific attempted repair also fails to first order: take only inner velocities odd under σ and arbitrary outer velocities. Since a is even and the complete outgoing solver respects σ, w_h=P[-a h] is odd and vanishes on x1=0. Hence Kh=0 on P and q t=0 there, so no such controls can cancel F on P. The nonzero constant residual persists to first order despite the inner symmetry-breaking motion. Even inner modes or genuinely nonlinear motions are not excluded.

The outer wall constructed here is C∞, not real analytic. A connected analytic compact surface cannot contain an open planar patch without analytic continuation making it planar. Accordingly the infinite-dimensional compact-support kernel above is NOT transferred to a globally analytic outer-control category. The physical field and its restriction to the planar patch are analytic. This distinction is essential.

## 8. Scope and first unproved arrow

The two tested mechanisms are source-specific: a remote analytic whole-wall correction pays the actual plane residual cost (5.3), and a smooth wall can have an exact q-zero blind patch for a named odd-control repair. Neither argument is a generic smoothing counterexample or a rerun of a sphere/reflected radial seed. Both use a genuine nonspherical actual inner response. They leave viable nonremote analytic control schemes, changing high-response inner geometries, even symmetry components and nonlinear corrections open.

The first unproved arrow remains: an actual nonremote nonspherical inner/outer pair has an attainable full second-phase residual with enough controlled REAL geometric correction to reach a distinct positive-gap legal zero. No complete global obstruction, exact pair, uniform analytic inverse or finite-dimensional full cokernel reduction has been established.

## Reproducibility

Reconstruct Sections 2–4 with the displayed real pairing, complete Poisson kernel and shell orientation; verify the incoming jump by distributional integration. For Sections 5–6 insert p+s and bound the three error terms separately, retaining all modes through the full Green representation. For Section 7 use the explicit flattening and radius-dependent rotation diffeomorphisms and actual reflection uniqueness. No numerical solver, finite modal fit, hidden axiom or external review is used. Source files and downloaded primary sources are listed and byte-bound in READ_MANIFEST.jsonl and CHECKSUMS.sha256.
