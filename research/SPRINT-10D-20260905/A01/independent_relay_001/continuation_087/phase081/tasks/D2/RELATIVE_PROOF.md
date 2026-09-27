# D2 follow-through: complete relative wall identity and resonant volume correction

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE_NEW_CONTEXT. AUTHOR_RESEARCH, not independently verified. Original target UNRESOLVED. This is the bounded follow-through assigned after the initial D2 packet. Read the complete SEMANTIC `RESULT.md` and STRATEGY `CONCENTRATION_COMPARISON.md`; the former's scattering normalization and unitary adjustment were independently rechecked below.

## 1. Statement and scope

Fix the original k>0. For each of two complete admissible smooth sound-soft obstacles D_j, let G_j=R³\closure(D_j), U_j^g=Hg+s_j^g, and q_j^g=∂_(ν_j)U_j^g on its whole wall, with ν_j pointing out of material. Only s_j is outgoing. Use

    Hg(x)=∫_(S²)e^(ikx·ω)g(ω)dω,
    s_j^g(rθ)=e^(ikr)(F_jg)(θ)/(4πr)+O(r^-2),
    S_j=I+icF_j, c=k/(8π²),
    K=S_1*(F_2-F_1), C=Re K.

Angular g is initially smooth and is a linear testing device for an operator identity, not additional measured data. The identities extend to the original g=δ_d, which retains coefficient-one p_d, by continuity of the smooth incident/physical-response kernels on compact sets.

For arbitrary actual D_1,D_2, including nonnested shapes with rough intersections and hidden common fluid, section2 proves the exact complete-wall identity

    <Kg,g> = ∫_(∂D1) W_2^g conjugate(q_1^g)
              -∫_(∂D2) q_2^g conjugate(W_1^g),            (R1)

where W_j is U_j only on its true G_j and is extended by zero into **its own** closed material. No physical field is evaluated inside the other solid; the explicitly named zero extension is used as a Sobolev test function. Both integrals are over complete original walls, not a chosen visible part.

Under the additional, explicitly restricted calibration hypothesis closure(D_1)⊂D_2, put Ω=D_2\closure(D_1) and A_vol g=U_1^g|Ω. Define Λ_(2,k)^ext as the full exterior Dirichlet-to-Neumann map on ∂D_2 with derivative in ν_2, outgoing at real k. Then section3 proves, at **every** real k including shell Dirichlet resonances,

    <Kg,g>=-∫_Ω(|∇v|²-k²|v|²)+<Λ_(2,k)^ext h,h>,
    v=A_volg, h=γ_2v,                                      (R2)

and therefore

    -<Cg,g>=Q_k(v),
    Q_k(v)=∫_Ω(|∇v|²-k²|v|²)-Re<Λ_(2,k)^ext h,h>.          (R3)

The natural coercive orientation is **-C**, not C. The restriction to nesting is not inherited by arbitrary original pairs.

On the actual Helmholtz solution space X_H defined below, the full Dirichlet eigenspace E at k² is a radical of Q_k. The resulting factorization and inequality retain an explicit resonant finite-rank correction. At a hypothetical original same-data nested pair, that correction cancels the entire positive volume norm of the actual defect field; the remaining comparison reduces to zero. This is proved in sections4–5, not inferred from a generic finite-dimensional argument.

## 2. Arbitrary-pair complete wall identity

Choose R containing both complete material closures. Extend U_j by zero into its own obstacle. The boundary condition and smooth wall regularity make W_j locally H¹ (indeed locally Lipschitz for smooth incident fields). Its distributional Helmholtz equation retains the real wall source

    (Δ+k²)W_j=q_j δ_(∂D_j).

In particular it is not a homogeneous whole-space or compact cavity solution.

On the smooth truncated true exterior B_R\closure(D_2), use W_1 as a weak test function in Green's identity. This gives

    a_R(W_2,W_1)=∫_(∂B_R) ∂_rU_2 conjugate(U_1)
                  -∫_(∂D_2) q_2 conjugate(W_1),

where a_R(v,w)=∫_(B_R)(∇v·∇conjugate(w)-k²v conjugate(w)). The analogous identity with labels reversed, followed by conjugation, gives

    a_R(W_2,W_1)=∫_(∂B_R) U_2 ∂_rconjugate(U_1)
                  -∫_(∂D_1) W_2 conjugate(q_1).

Subtracting proves

    ∫_(∂B_R)[∂_rU_2 conjugate(U_1)-U_2∂_rconjugate(U_1)]
      =∫_(∂D_2)q_2 conjugate(W_1)-∫_(∂D_1)W_2 conjugate(q_1). (R4)

This proof integrates the entire common-fluid part of B_R on both sides. In particular every bounded hidden common-fluid component is retained, with its two possibly different true fields. It is cancelled only by the equality of the two expressions for the **same polarized volume integral**; the fields are never declared equal there. Intersecting walls need no artificial smooth partition: each Green integration is on one original smooth exterior, with the globally H¹ zero extension as test function.

For smooth g, stationary phase (or endpoint integration in polar angle) gives

    U_j^g(rθ)=(-2πi/k) e^(ikr)S_jg(θ)/r
               +(2πi/k)e^(-ikr)g(-θ)/r+O(r^-2).

Its radial derivative has the differentiated expansion. The limit of the left side of (R4) is

    (8π²i/k)[<S_2g,S_1g>-<g,g>]
      =(8π²i/k)<(S_1*S_2-I)g,g>
      =-<S_1*(F_2-F_1)g,g>.

Here physical unitarity S_1*S_1=I follows from the imaginary flux on the whole true exterior wall; the same normalization is independently derived in SEMANTIC Lemma3. Substituting in (R4) proves (R1), including its sign and every 4π factor.

The boundary response maps have smooth angular kernels and are continuous into local high Sobolev norms. Therefore (R1) extends to δ_d by smooth probability-cap approximation without assigning an L² angular norm to δ_d. This extension uses the original single plane only; the operator identity does not turn unmeasured illuminations into matched data.

## 3. Resonance-safe physical factorization for strict nesting

Assume closure(D_1)⊂D_2. The shell Ω is a bounded smooth domain, possibly disconnected. It contains no material of D_1. Every complete inner wall ∂D_1 is retained with zero trace, and every complete outer wall ∂D_2 is retained. The full exterior G_2 is connected by admissibility; Λ_(2,k)^ext couples all its boundary components and is not replaced by componentwise isolated maps.

Let v=U_1^g|Ω and h=v|∂D_2. In G_2 define w=U_2^g-U_1^g. This is an actual outgoing field with w|∂D_2=-h. Hence

    ∂_(ν_2)w=-Λ_(2,k)^ext h,
    q_2=∂_(ν_2)v-Λ_(2,k)^ext h.

On ∂D_1, W_2=0 because the whole smaller obstacle lies inside D_2. The first term of (R1) vanishes for this stated geometrical reason, not by dropping a source in a nonnested pair. Thus

    <Kg,g>=-∫_(∂D_2) ∂_(ν_2)v conjugate(h)
               +<Λ_(2,k)^ext h,h>.

Green's identity for the actual Helmholtz field v on Ω, with its complete zero inner trace, converts the first integral to ∫_Ω(|∇v|²-k²|v|²). This proves (R2) and (R3). No inverse interior boundary problem was used, so these formulas remain valid when k² is a shell Dirichlet eigenvalue.

As a normalization check, the imaginary part is

    Im<Kg,g>=Im<Λ_(2,k)^ext h,h>
              =k/(16π²)||(F_2-F_1)g||².

The second equality is the exterior outgoing flux for w; it equals the unitary identity Im K=(c/2)(F_2-F_1)*(F_2-F_1). This checks the full complex formula, not only the real sign.

Away from a shell Dirichlet eigenvalue one may define the shell DtN map Λ_Ω for zero inner trace and prescribed outer trace. Then (R3) becomes the familiar trace form

    C=H_1* [Re Λ_(2,k)^ext-Λ_Ω] H_1,
    H_1g=U_1^g|∂D_2.

At a shell resonance Λ_Ω is not an everywhere-defined single-valued Dirichlet solution map. Substituting it without retaining its eigenfunctions would erase the exact case relevant to a hypothetical matched pair. Formula (R2) is the valid repair.

## 4. Coercive-plus-compact form and the actual resonant correction

Define

    X={v∈H¹(Ω):v|∂D_1=0},
    X_H={v∈X:(Δ+k²)v=0 weakly in Ω},
    E={v∈H¹_0(Ω):(Δ+k²)v=0}.

X_H is closed in H¹, and E is finite-dimensional by compactness of H¹_0(Ω)→L²(Ω). All actual v=A_volg lie in X_H. No arbitrary H¹ test direction is claimed to be an actual incident response.

Let Λ_(2,i)^ext be the decaying Yukawa exterior DtN map for Δ-1. With the same normal ν_2,

    -<Λ_(2,i)^ext h,h>
       =∫_(G_2)(|∇w_i|²+|w_i|²) >=0.

Equip X with the equivalent H¹ inner product whose quadratic is

    b_i(v,v)=∫_Ω(|∇v|²+|v|²)-<Λ_(2,i)^ext γ_2v,γ_2v>.

It is bounded above by a constant times ||v||²_H¹ by the trace theorem and exterior Yukawa well-posedness, and bounded below by ||v||²_H¹.

The real form Q_k equals b_i plus a compact self-adjoint form:

    Q_k(v)=b_i(v,v)-(k²+1)||v||²_L²(Ω)
       -Re< [Λ_(2,k)^ext-Λ_(2,i)^ext]γ_2v,γ_2v>.          (R5)

Compactness of the volume term is Rellich compact embedding on the bounded smooth shell. The boundary difference is compact H^(1/2)→H^(-1/2). One can see its gain without importing a pseudodifferential formula: for the two exterior solutions with the same boundary h, z=w_k-w_i has zero Dirichlet trace and satisfies

    (Δ+k²)z=-(k²+1)w_i.

On a fixed smooth collar of ∂D_2, continuous exterior solution bounds give w_i,z in H¹ with norms controlled by ||h||_H^(1/2). Boundary elliptic regularity for the zero-Dirichlet equation improves z to H³ on a smaller collar. Therefore its normal derivative, which is the DtN difference, lies in H^(3/2); compact embedding into H^(-1/2) proves the required compactness.

Thus, on the closed Hilbert space X_H with inner product b_i, Q_k is represented by a self-adjoint operator B_H=I+compact. This is a genuine physical solution-space statement.

### The radical at exact resonance

For φ∈E and ψ∈X_H, polarization gives

    Q_k(φ,ψ)=∫_Ω(∇φ·∇conjugate(ψ)-k²φ conjugate(ψ)),

since γ_2φ=0. Green's second identity for the two Helmholtz solutions, whose complete inner traces are zero and whose φ outer trace is zero, gives

    ∫_(∂D_2)∂_(ν_2)φ conjugate(γ_2ψ)=0.

The polarized volume integral equals that boundary integral, so

    Q_k(φ,ψ)=0 for every φ∈E, ψ∈X_H.                     (R6)

Hence E is a radical of the restricted form. It need not be a radical on arbitrary X. In particular a chosen H¹ trace lift of ∂νφ can produce off-solution negative graph directions; Green compatibility shows those lifts cannot be treated as actual Helmholtz responses. No negative-channel count from such a graph is used here.

Let P_E denote the b_i-orthogonal projection onto E. Since both v and P_Ev solve Helmholtz,

    Q_k(v)=Q_k((I-P_E)v), v∈X_H.                          (R7)

The actual relative operator is therefore blind to this full resonant component:

    -C=A_0* B_H A_0, A_0=(I-P_E)A_vol.                  (R8)

The displayed adjoints use the angular L² space and the b_i Hilbert structure. Equality follows from the polarized physical quadratic; it is not an assumption about available measured data.

### Explicit finite-rank energy correction

Set α=1/2. On X_H∩E^⊥ the restriction of B_H remains identity plus compact, so there are finitely many eigenvalues λ_ν<α, with b_i-orthonormal eigenvectors e_ν. The spectral theorem gives, for every actual density g,

    -<Cg,g> >= α||A_volg||²_(b_i)
       -α||P_E A_volg||²_(b_i)
       -Σ_(λ_ν<α)(α-λ_ν)|b_i(A_volg,e_ν)|².             (R9)

All omitted directions have eigenvalues at least α, which proves the inequality. The physical energy map is T=√α A_vol. The first correction is the **explicit resonant projection**, and the remaining correction is finite-rank with displayed boundary/volume form defining its eigenvalues. Each angular functional is smooth because g↦U_1^g on the closed bounded shell has a smooth angular kernel. The inequality therefore extends to δ_d by the same physical continuity as (R1).

This is an actual relative-scattering factorization and correction, not a transfer of the single-obstacle source theorem through S_1*. Its precise limitation is nesting, and its resonant nullspace is retained.

### Independent elementary Gårding check, including the full spherical tail

There is also an elementary lower bound that does not use a DtN symbol or the compact DtN-difference argument. For a containing sphere Σ_R, separation of variables gives the exterior DtN eigenvalue k h_l'(kR)/h_l(kR). The full outgoing spherical Hankel modulus satisfies

    z²|h_l(z)|²=Σ_(m=0)^l c_(l,m)z^(-2m),
    c_(l,m)=(l+m)!(2m)!/[(l-m)!(m!)²2^(2m)]>0.

To verify it, start from h_0=-ie^(iz)/z and the recurrence h_(l+1)=(2l+1)h_l/z-h_(l-1), which gives the finite outgoing polynomial. For v=zh_l, v''+(1-l(l+1)/z²)v=0. Therefore w=|v|² satisfies w'''+4(1-l(l+1)/z²)w'+4l(l+1)w/z³=0. Its constant coefficient is 1 and its successive even inverse-power coefficients obey

    c_(l,m+1)=(2m+1)(l-m)(l+m+1)c_(l,m)/[2(m+1)].

This proves the displayed coefficient formula and positivity, terminating at m=l. Consequently, for every mode, with no angular truncation,

    Re[k h_l'(kR)/h_l(kR)]
      =-(1/R) [Σ_(m=0)^l(m+1)c_(l,m)(kR)^(-2m)]
                 /[Σ_(m=0)^l c_(l,m)(kR)^(-2m)]
      <=-1/R.

For the actual outgoing exterior extension w of h=γ_2v, integrate Green's identity on the complete annulus A_R=B_R\closure(D_2). The inward annulus normal on its material walls is -ν_2. Thus

    -Re<Λ_(2,k)^ext h,h>
      =∫_(A_R)(|∇w|²-k²|w|²)-Re<Λ_(Σ_R,k)^ext w,w>
      >=-k²||w||²_L²(A_R).

The map v∈X→h→w|A_R is bounded into H¹(A_R) by the actual exterior Dirichlet solution bounds, and is compact into L²(A_R). Therefore

    Q_k(v)>=||v||²_H¹(Ω)
       -(1+k²)||v||²_L²(Ω)-k²||w||²_L²(A_R).

The last two terms are compact quadratic forms on X. This is a direct Gårding lower bound, valid even if Ω has components without an inner wall: **no invalid componentwise Poincaré inequality is needed**. It independently proves finite-dimensional exceptions for any fixed coercivity constant below 1 in the H¹ norm. The Yukawa normalization above supplies the convenient exact I+compact form and the stated b_i-orthogonal correction.

## 5. Original same-data return and exact failure of the coercive route

Suppose this nested pair were a distinct pair satisfying the original equality at δ_d. Rellich gives w=U_2-U_1=0 on the connected exterior G_2. Hence h=U_1|∂D_2=0 and v=U_1|Ω belongs to E. It cannot vanish identically on a nonempty shell: unique continuation in the connected true exterior G_1 would make U_1 zero everywhere there, forcing the entire incident plane to equal an outgoing field, which is impossible.

Thus, at the original hypothetical matching input,

    A_volδ_d=v≠0, P_EA_volδ_d=v, A_0δ_d=0.

In (R9), the last sum is zero because its e_ν lie in E^⊥. The first two terms cancel **exactly**. The comparison returns only 0>=0. The finite resonant correction is not an arbitrarily small error or a nuisance that an angular projection removes while retaining the original input.

For completeness this also gives an actual angular spectral weight statement. Put T=√α A_vol and M=-C-T*T on angular L². Inequality (R9) bounds M below by a negative finite-rank operator, so M has only finitely many negative eigenvalues μ_j. Indeed a larger negative spectral space would contain a nonzero vector annihilating the finitely many correction functionals, contradicting the lower bound. The kernel of M is smooth; each nonzero-eigenvalue eigenfunction z_j is smooth. Let

    M_-=Σ_(μ_j<0)(-μ_j)z_j tensor conjugate(z_j).

Then M+M_- is nonnegative with a smooth kernel. Evaluate it on unit-mass smooth caps tending to δ_d and pass to the limit. At original matching, <Mδ_d,δ_d>=-α||v||²_(b_i), so

    Σ_(μ_j<0)(-μ_j)|z_j(d)|² >= α||v||²_(b_i)
      =α(1+k²)||v||²_L²(Ω)>0.                           (R11)

Thus the required angular exceptional correction carries at least the entire chosen positive original defect energy. No infinite spectral series or angular norm of δ_d is used. This is now tied to the actual physical map supplied by (R2), not an assumed abstract comparison.

The first failed terminal arrow is therefore concrete:

    the relative factorization (R2) supplies a positive norm
    of the original nonzero resonant defect without subtracting that defect.

It does not: (R6)–(R9) show precisely how that norm is removed. Proving that the actual unit plane cannot land in E requires the still-unproved global zero-wall compatibility; it does not follow from coercive-plus-compact structure.

## 6. Exact nested-ball calibration and physical resonance test

Let the two actual smooth obstacles be concentric balls of radii a>0 and b=a+t. This section uses the normalized constant angular density g_0=1/√(4π) as an **auxiliary physical illumination**, not the original unit plane and not an original counterpair. It tests the universal factorization and its sign on fully solved actual geometries. The incident field is H g_0=√(4π)j_0(kr), and the complete physical total field outside the ball of radius a is

    U_a(r)=√(4π)e^(-ika) sin(k(r-a))/(kr).

This follows by subtracting the outgoing radial solution needed to cancel the incident j_0 trace. It satisfies every physical wall and the correct outgoing condition for its scattered part.

The scattering eigenvalue is S_(a,0)=e^(-2ika). Consequently

    <Kg_0,g_0>=-(16π²/k)e^(-ikt)sin(kt),
    <Cg_0,g_0>=-(8π²/k)sin(2kt)=-sin(2kt)/c.            (R10)

Direct substitution into (R1) gives the same result: on ∂B_b,

    q_b=√(4π)e^(-ikb)/b,
    U_a(b)=√(4π)e^(-ika)sin(kt)/(kb),

and -∫q_b conjugate(U_a) equals the first line of (R10). Thus the full relative boundary identity has the correct normalization and orientation. The signs reverse between t=π/(4k) and t=3π/(4k), refuting an unqualified universal sign even under strict nesting.

At t=π/k the complete constant-channel far fields match exactly: the relative scattering eigenvalue is one. The outer trace h=0, yet the shell field is nonzero and belongs to E. Its exact norm is

    ||U_a||²_L²(Ω)
      =(16π²/k²)∫_a^(a+π/k)sin²(k(r-a))dr
      =8π³/k³.

Since it is a full zero-boundary eigenfunction,

    ||U_a||²_(b_i)=(1+k²)8π³/k³,

and the first correction in (R9) is exactly α times this positive quantity. This is a realized physical resonance correction for an actual pair, not an arbitrary H¹ graph and not an abstract angular matrix. Its different incident field is an essential scope limitation: it does not construct alternative B of the original problem.

For the original plane, all partial waves are present. Equality of this one constant channel is not claimed to imply equality of the actual unit-plane far field. No finite-mode truncation or approximate matching enters the calibration.

## 7. Arbitrary geometries and first remaining physical implication

The arbitrary original pair has the valid complete identity (R1), with two original-wall terms of opposite orientation. Neither term may be discarded without a geometric reason. Nonnesting can produce bounded common-fluid components; their distinct fields have been retained in the derivation. The nested volume form (R2) does not apply to such a pair merely by replacing it with a convenient union or hull.

The first remaining original arrow is unchanged but now physically explicit: derive a joint constraint for the coefficient-one original plane that excludes a nonzero defect response in the exact resonant component of the relative form, while retaining both original-wall terms for arbitrary geometry. The derived energy factorization alone cannot do this, since it annihilates precisely that component. The auxiliary radial pair confirms this is a true PDE nullspace, not a faulty normalization.

## 8. Sources, computation, and reproduction

The native theorem search for nested relative factorization returned mostly unrelated results and one penetrable-medium DtN formula (arXiv:1401.6213, Theorem2.3). None was imported: that formula concerns different transmission coefficients and cannot replace the sound-soft pair geometry. All new carrying formulas (R1)–(R10) are derived here from the actual exterior solutions, Green identities, local elliptic regularity and the compact spectral theorem. No public source claims the required one-input return.

To reproduce the mathematical result, check the two original-domain Green integrations in section2, the outgoing normalization in its flux limit, the nested shell substitution in section3, and the explicit radial field in section6. No numerical solve is required. The exact scalar calibration script supplied with this follow-through uses standard-library rational arithmetic only to verify the algebraic signed values and the full resonant norm coefficient; it does not certify an original plane-wave counterpair.

No verifier, new model, descendant, install, Git/Goal, service, or Device B operation was performed. This is a complete scoped AUTHOR_RESEARCH result and a researched failure of the proposed terminal coercive return.
