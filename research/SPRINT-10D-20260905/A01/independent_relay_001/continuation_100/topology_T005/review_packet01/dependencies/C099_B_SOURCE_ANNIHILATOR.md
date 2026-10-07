# B actual-residual annihilator and tested outer compensation

AUTHOR_DERIVATION; not reviewed, not verified, not a terminal CB/SC bridge. This is a new appended object after CHECKPOINT_01 and PROOF.md. It independently checks the lead's fixedouter range observation and tests its attempted extension to joint controls.

## Definitions and hypotheses

Use the exact strictly nested actual fields and whole-wall operators of PROOF.md. The shell is connected. U=U_-, a=∂ν_-U, F=U|Γ, q=∂ν_+U, K=-C M_a. Both physical fields use the same fixed coefficient-one p. Let Λ=Λ_out be the outgoing exterior DtN for D_+, and Λ_in its incoming counterpart; T is the outgoing boundary-to-far-field map with the task's exp(ikr)/(4πr) normalization. Thus q=q_plus+ΛF, Δf=T F=f_--f_+, and γ=k/(16π²).

The identity Λ*=Λ_in follows by Green pairing an outgoing solution with the conjugate of an incoming solution: both functions in the bilinear identity are outgoing, so their large-sphere contribution cancels. Equivalently the outgoing DtN is bilinearly symmetric by reciprocity and its Hilbert adjoint is its complex conjugate. This is a dual operator, not a second physical incident wave.

Set

    M=Im ∫Γ conj(F)ΛF=γ||Δf||²,
    ψ_F=i(q−Λ_in F),
    b_F=Im(conj(Λ_in F) q).                              (1)

M>0 whenever F≠0 by outgoing uniqueness. The identity Im∫conj(q)F=0 is the physical shell current identity, not a positivity claim for U.

## Exact source-dependent annihilator of inner real controls

PROOF.md derived C*q=a+D*F. Since Pg is outgoing outside Γ, D=Λ C, so D*=C*Λ*. Hence

    C*(q−Λ_in F)=a,  C*ψ_F=i a,
    K*_R ψ_F=-Re(conj(a) i a)=0.                         (2)

Moreover, using the current identity and Λ_in*=Λ,

    (ψ_F,F)_R
      =Im∫conj(q)F − Im∫conj(Λ_in F)F
      =−Im∫conj(F)ΛF=−M.                               (3)

Consequently, at EVERY unmatched true nested pair, cF does not belong to the real range of K for any nonzero REAL c. This is stronger than failure of a bounded inverse: it is exact nonmembership of this specific actual residual, independent of analytic weights, provided the controls remain real physical normal velocities. It also gives

    ||Kh−cF||_(L²Γ) ≥ |c| M / ||ψ_F||_(L²Γ)             (4)

for every real h. No q division or nonvanishing hypothesis is used. Equation (3) ensures ψ_F is nonzero off root. This particular annihilator generally RADIATES: if it were nonradiating, its potential in the shell would be iU, whose outer trace would have to be zero. Therefore for F≠0 it is an explicit radiating inner-control annihilator, and shell eigenspaces alone miss it.

The same conclusion follows from the lead's differentiation argument. Fix D_+, take a real inner shape path with derivative w_h and suppose Kh=cF. Exterior uniqueness gives w_h=c(U_--U_+) in G_+, so its far field is cΔf. Differentiating the exact physical identity Im∫conj(q_plus)F=M gives cM=2cM. For c≠0 this contradicts M>0. The path exists locally for every smooth real velocity; the C² exterior dependence from the frozen C069 proof suffices. No full finite corrected path is assumed.

## Joint correction: exact outer moment, without a DtN shape derivative

For L(h,t)=Kh+qt and REAL outer t, equations (1)–(2) give

    (ψ_F,L(h,t))_R = −∫Γ t b_F.

Hence a complete radial linear correction L(h,t)=cF necessarily satisfies

    ∫Γ t b_F = c M.                                     (5)

For Newton c=−1 this is exactly the lead's M+Im∫conj(F)Λ(qt)=0, since the second term equals ∫t b_F by Λ*=Λ_in. It retains q of the actual INNER response. Replacing q by q_plus would change the equation.

If b_F≡0 and F≠0, the same ψ_F is a full joint annihilator and no nonzero radial step exists. If b_F≠0, this particular obstruction alone can always be compensated by the smooth real choice

    t=c M b_F / ||b_F||²_(L²Γ),
    ||t||_(L²Γ)=|c|M/||b_F||_(L²Γ).                     (6)

This is the minimum L² cost for satisfying only (5), by Cauchy–Schwarz. It does NOT make cF−qt belong to ran K; other adjoints and exact-range estimates remain. Analytic geometry/data make b_F analytic, so (6) can be analytic as well, but no uniform weighted norm bound follows from its L² cost. Zeros of q simply give b_F=0 there, without any division.

Thus neither a 'zero outer moment' assumption nor a frozen collision-time cokernel can be imposed on all iterates. The next concrete question is whether b_F is actually nonzero, and at what physical cost.

## Actual nonspherical test: outer compensation is nonzero and points toward collision

Fix the triaxial inner ellipsoid D_-=(1/k)E from PROOF.md. For every sufficiently small δ>0, let D_+(δ) be its outward parallel body, with boundary x↦x+δν_-(x). Strict convexity gives a complete embedded smooth, indeed analytic, outer wall with positive separation δ; both materials are ball-like and nonspherical. This test uses its actual U throughout the shell. It is not a proposed terminal seed.

All quantities below are pulled back to Σ; the area Jacobian is 1+O(δ). Let Λ_0 be the outgoing DtN of the INNER material and P_0 its outgoing Dirichlet operator. Smooth dependence of the fixed exterior problems under this parallel deformation, including the incoming conjugate problem, yields

    F_δ=δa+O(δ²),   q_δ=a+O(δ),
    (Λ_in,δ F_δ) pulled back = δ Λ_0* a +O(δ²).          (7)

The remainders hold in any fixed smooth norm, using enough input regularity; they are fixed-geometry Taylor bounds, not uniform estimates over arbitrary pairs. They follow alternatively by Taylor expanding U in the collar and differentiating the pulled-back combined boundary equation for the outer Dirichlet solver.

Define the exact positive radiative number

    J=Im∫Σ conj(a)Λ_0 a
      =γ ||(P_0 a)^infinity||² >0.                      (8)

The strict inequality is justified: a cannot vanish identically, since U has zero Dirichlet trace and nonzero fixed incident plane; otherwise Cauchy uniqueness would make U zero. If P_0 a had zero far field, outgoing uniqueness would imply a=0. Thus no numerical evaluation of J is needed for positivity. It includes all angular modes of the actual nonspherical solution.

Equations (7)–(8) imply

    ∫Γδ b_(Fδ) = δ J+O(δ²)>0,
    M(Fδ)=δ² J+O(δ³)>0.                                (9)

For the first identity note explicitly

    Im∫Σ conj(Λ_0* a)a = Im∫Σ conj(a)Λ_0 a = J,

so there is no sign ambiguity from the incoming adjoint. The exact constant real outer speed

    t_δ = c M(Fδ) / ∫Γδ b_(Fδ)
         = cδ+O(δ²)                                    (10)

satisfies the source moment (5). In particular b_F is NOT identically zero at these unmatched actual finite nonspherical pairs. For Newton c=−1, t_δ=−δ+O(δ²). Therefore this attempted universal extension of the inner-only obstruction is false: the outer wall does have an available moment direction. Its leading motion closes the existing separation, rather than producing evidence of a distinct positive-gap root.

Equation (9) is an integrated sign statement, not a claim b_F is pointwise positive. Nor is (10) a full Newton solution. A potentially valid construction must still solve all remaining real phase equations and retain a positive gap. Nothing here shows those requirements can be met.

## History comparison and actual research boundary

C069 phase063 req2 explicitly leaves data-specific and analytic methods open. Its proved obstruction is a nonlinear cost for arbitrary compatible high-frequency complex targets, including all real walls. The present inner-only result concerns the EXACT actual residual and has an explicit source annihilator; it does not contradict C069's finite trace-norm decrease. Decreasing a norm or approximating local fields is not the exact full vector equation Kh=−F. C069 req1 changes the geometry by nucleating common balls and also changes the comparison outer problem through the common obstacle; it is outside the fixed-D_+ normal-velocity argument.

The staged C069 req2 proof was read completely; req1's core through its scope discussion was read for this comparison. A targeted search of the staged complete req2 and dependent proofs did not locate this precise source-annihilator/outer-moment assertion. That observation is a scoped record check, not a worldwide or full-history novelty claim. Classical optical unitarity may contain the underlying mechanism. No historical verdict is used.

First open arrow: solve the complete real second-phase range problem AFTER the explicit source moment is compensated, with a positive-gap nonlinear endpoint. We have an exact fixedouter obstruction and a tested scalar joint escape; we do not have joint uniqueness, a full inverse or a counterpair.

## Reproducibility

Check Λ*=Λ_in by outgoing/incoming Green pairing, then substitute C*q=a+C*Λ*F. Pair ψ_F with F, Kh and qt to obtain (2)–(5). For the concrete test, Taylor-expand the actual inner U at Σ and the pulled-back outer DtN at δ=0, and apply the strictly positive full radiation form to boundary datum a. No spherical seed, finite modal computation or arbitrary complex physical load is used; P_0 a is only a dual/derivative test solution, never substituted for the physical incident plane.
