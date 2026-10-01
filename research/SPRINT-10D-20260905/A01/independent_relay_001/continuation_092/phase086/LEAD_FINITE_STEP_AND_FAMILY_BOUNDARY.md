# Actual finite translation step and its endpoint boundary

AUTHOR_RESEARCH, separate from the frozen V1 candidate. All objects use the same actual seed D and coefficient-one original plane. This is terminal follow-through, not a new numerical candidate or a full-wall stationary realization.

## 1. Exact bounded-cost finite response after axial criticality

Use the exact physical E(a)=integral w(theta)[1-cos(k(d-theta).a)] from the full candidate, w=|f|², W0=2pi|f(d)|²>0. Fix any finite displacement budget s0>0 and transverse unit e. Along a=td+se the third derivative is the real or imaginary part, with an immaterial unit complex factor, of

 k³ integral_0² exp(iktu) G_(e,s)(u) du,
 G_(e,s)(u)=integral_0^(2pi) (theta(u,phi).e)³ w(theta(u,phi)) exp(-iks theta(u,phi).e) dphi.

The actual background at every s is refreshed exactly by translation covariance, not held frozen. The angular average is smooth through both poles. Its constant transverse Taylor term has odd angular degree3 and integrates to zero; the first possibly nonzero term has degree4. Thus G(0)=G(2)=G'(0)=G'(2)=0. Taylor with smooth remainders proves this in actual surface charts. The derivatives through order3 are bounded uniformly over unit e and |s|<=s0: e belongs to a compact circle and s to a compact interval, while the fixed smooth w has all needed finite derivatives.

Three integrations by parts therefore give a finite, explicitly defined constant

 C3=sup_(e,s) [|G''(0)|+|G''(2)|+integral_0²|G'''(u)|du]

such that |d_s³ E(td+se)|<=C3/t³ for all |s|<=s0. No angular modes, wall interaction or radiation term is removed. If the axial derivative E_d(td)=0 and t is beyond the V1 threshold, E_ee(td)<=-W0/(2t²). Taylor's formula along the EXACT rigid path then gives

 E(td+se)<=E(td)+s E_e(td)-W0 s²/(4t²)+C3|s|³/(6t³).

Choose t additionally >=4C3 s0/(3W0). For every fixed 0<s<=s0 at least one of the two physical signs satisfies

 min{E(td+se),E(td-se)}<=E(td)-W0 s²/(8t²).

The sign is chosen to make the true current linear derivative nonpositive. If the complete pair is stationary, both signs decrease by that bound. The cost is the actual finite rigid displacement s; intrinsic smoothness, reach, topology, wall count and own outgoing inverse do not change under rigid translation. With t larger than the seed d-width plus1, transverse shifts preserve that axial separation, all complete walls and connected own exteriors. Each selected t,s gives a finite bounded non-diagonal legal pair. This is a full nonlinear re-solve by an exact physical covariance, not collocation or a Taylor-only updated solution.

The statement is conditional on an axial critical point; it does not assert a full-wall critical point exists. If W2=2pi|f(-d)|²>0, the exact formula E_d=-2W2 cos(2kt)/t+O(t^-2) has opposite signs at alternating sufficiently large cosine extrema, so continuity supplies an unbounded sequence of actual axial critical t. There is no need to solve or claim full-wall criticality. If W2=0, no such existence claim is made.

## 2. Why these finite gains do not reach a protected exact endpoint

For any a=r v, |v|=1, write
 H(a)=integral w(theta) exp(ik(d-theta).a)dtheta
     =exp(ikr d.v) integral_-1^1 W_v(mu) exp(-ikr mu)dmu,
 W_v(mu)=integral_(latitude theta.v=mu) w(theta)dphi.

The endpoint-smoothness argument and compactness of rotations give a finite uniform C1 bound on W_v. A single integration by parts proves

 |H(a)|<=Cfar/r,
 Cfar=(1/k) sup_v[|W_v(1)|+|W_v(-1)|+integral_-1^1 |W_v'(mu)|dmu].

Thus E(a)=N-Re H(a)>=N-Cfar/|a|, N=||f||²>0. In particular all sufficiently far translations have E>=N/2. This is a bound for ALL angular content and all relative directions, not just the incident axis.

For any protected translation distance delta>0, there is in fact a positive family floor inf_(|a|>=delta) E(a)>0. Outside a sufficiently large ball use N/2. On the compact annulus delta<=|a|<=R, continuity and the exact nonzero-residual proof in V1 give a strictly positive attained minimum. This compactness concerns a finite-dimensional exact physical translation family, not arbitrary shape compactness. It does not produce a numerical value of the annular minimum.

For a nonempty compact seed closure(D), its Hausdorff distance from its translate is exactly |a|: <= follows by translation, while a support point in direction a/|a| has distance at least |a| from the other set after translating the appropriate support point. Therefore the floor directly applies to a protected Hausdorff distinctness condition within this family. It follows that ANY translation-only sequence with E(a_n)->0 must have a_n->0. Its endpoint is the SAME obstacle. There is no channel/reach degeneration; instead distinctness collapses. Keeping a uniform positive differentness margin prevents residual elimination in this entire exact family.

This is consistent with the classical translation phase formula. It is not advertised as new original uniqueness or a special-family counterexample search. The new main bearing step remains the transverse full-Hessian S exclusion; the family floor is its terminal audit.

## 3. Concrete boundary and one decision

The candidate excludes full semistability at sufficiently large longitudinal translates and admits exact finite physical downhill steps at axial critical translations. It does not settle P or general S; no true nonzero full-wall stationary pair was constructed. Neither finite descent nor repeating such steps can yield a distinct zero endpoint while staying in this translation family. Additional nonrigid geometric control would require new actual response and cost estimates, not an inference from translation covariance.

Recommended decision: retain the scoped S exclusion and stop translation-only exactification; the next original-bearing question is whether the full coupled Hessian at a genuinely noncongruent self-consistent stationary pair forces a negative real direction. No such pair or negative direction is supplied by this file.
