# B next actual computation after the source moment

AUTHOR_DERIVATION. This is a diagnostic of the actual triaxial parallel-wall family, not a proposed thin-shell construction, terminal pair or continuation proof. It sharpens the first still-unsolved equation after SOURCE_ANNIHILATOR_AND_OUTER_ESCAPE.md.

## Fixed actual objects

Fix the nonspherical inner ellipsoid from PROOF.md and its actual U=p+s, zero on Σ. Write a=∂νU on Σ, H=div_Σν, and let Λ_0 be the full outgoing exterior DtN of this inner obstacle. Let Γ_δ={x+δν(x)} be the outward parallel wall. Normal coordinates are valid on a fixed collar; the outer normal on Γ_δ is ν(x). All expansions below are pulled back to Σ and retain the whole actual field.

The normal-coordinate Laplacian on the parallel foliation is ∂_t²+H(t)∂_t+Δ_(Σ_t). Since U(0)=0, differentiation of the Helmholtz equation at t=0 gives

    U_t(0)=a,
    U_tt(0)=−H a,
    U_ttt(0)=(H²−H'−k²)a−Δ_Σ a=:b.

Here H'=∂_tH(t)|0 is real (equal to minus the squared second-fundamental-form norm with the stated convention). Thus

    F_δ=δa−δ²H a/2+δ³b/6+O(δ⁴),
    q_δ=a−δH a+δ²b/2+O(δ³),
    Im(conj(q_δ)F_δ)=δ³ Im(conj(a)Δ_Σa)/3+O(δ⁴).       (1)

The cancellation of orders δ and δ² is exact. The sign at order δ³ follows because Im(conj(a)b)=−Im(conj(a)Δa), and the 1/6 and 1/2 terms occur with opposite conjugation. Fixed smooth norms and Taylor remainder bounds follow from actual collar regularity.

For each fixed smooth real h, w_h=P_0[−a h] has boundary derivative −Λ_0(a h), so

    K_δ h=−a h−δΛ_0(a h)+O(δ²),
    Im(conj(q_δ)K_δ h)=−δ A h+O(δ²),
    A h:=Im(conj(a)Λ_0(a h)).                            (2)

The remainder is controlled in each fixed output norm by a sufficiently strong fixed control norm. It is NOT uniform for arbitrary δ-dependent controls whose derivatives blow up.

## Exact radiative injectivity of the limiting second-phase operator

For every smooth real h,

    ∫Σ h A h
      =Im∫Σ conj(a h)Λ_0(a h)
      =γ||(P_0[a h])^infinity||²≥0.                     (3)

If A h=0, outgoing uniqueness gives a h=0. The zero set of a has no open subset: otherwise U would have zero full Cauchy data on an open actual inner patch and would vanish throughout the connected exterior, contradicting p. Since h is continuous, a h=0 implies h=0. Thus A is injective on smooth real controls. This is genuine full source-dependent radiation positivity, not a lower bound for ||h|| or an inverse theorem. It gives no surjectivity or analytic-weighted estimate.

## Any bounded regular leading joint step closes the gap

Suppose an exact linear Newton family satisfies

    F_δ+K_δ h_δ+q_δ t_δ=0,
    h_δ=δ h1+o(δ),  t_δ=δ t1+o(δ)

in fixed sufficiently strong smooth norms. The leading complex equation yields a(1−h1+t1)=0, hence t1=h1−1. The projected equation and (1)–(2), divided by δ², give A h1=0. Equation (3) forces

    h1=0,   t1=−1.                                     (4)

So an exact regular O(δ) joint step cannot use an O(δ) inner response to evade the phase condition: its leading motion is entirely outer collapse. This does not prove all Newton controls admit such an expansion; rapidly varying/high-cost controls are an explicit uncovered possibility. It does not turn the first-order graph update into a valid finite zero-wall endpoint.

## First nonautomatic equation at the next order

Assume a regular next-order expansion

    h_δ=δ² h2+O(δ³),
    t_δ=−δ+δ²t2+O(δ³).

The real leading equation at order δ² gives t2=h2−H/2. At order δ³ the perpendicular component gives the exact necessary source-dependent equation

    A h2 = (1/3) Im(conj(a)Δ_Σa)
         = (1/3) div_Σ Im(conj(a)∇_Σa).                 (5)

All coefficients in (5) belong to the actual fixed-plane triaxial response. They are not free data. This is the first substantive unsolved computation in this regular small-gap Newton route. Positivity (3) proves uniqueness if a smooth h2 exists, but does not prove existence or bounded cost.

One concrete proposed shortcut fails: replacing h2 by a nonzero constant (uniform inner normal retuning). The right side of (5) has zero integral on the closed surface, so pairing (5) with a constant h2 makes the left side zero. Equation (3) then forces h2=0. Therefore constant inner retuning can satisfy (5) only in the exceptional case div_Σ Im(conj(a)∇_Σa)=0, and then its only solution among constants is zero. We have not asserted that this exceptional condition is absent for the chosen dimensionless triaxial obstacle without computing its actual density.

For any actual solution of (5), the stronger necessary energy relation is

    −(1/3)∫Σ Im(conj(a)∇a)·∇h2
      =γ||(P_0[a h2])^infinity||².                       (6)

It tests source-phase feedback, but does not by itself exclude all nonconstant h2. If a particular candidate proves a nonvanishing a and uses a global phase a=|a|exp(iθ), a feedback h2=f(θ) with f'≥0 has a nonpositive left side, so can solve only with h2=0. This last statement is conditional on the explicitly stated nonvanishing/phase hypothesis; that hypothesis is not silently imposed on the chosen obstacle.

## Boundary of this attempt

The actual outer moment can be compensated (previous file), but the next full second-phase equation (5) has not been solved. No uniform inverse for A, analytic loss budget, nonlinear contraction, or positive-gap endpoint follows from injectivity (3). The route is therefore a genuine researched boundary, not a near-root or existence proof. No retired sphere seed, finite-mode approximation or freely loaded Helmholtz field appears in the derivation.
