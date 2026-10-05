# A005: remove the unpaid outer-coordinate suprema and sharpen the finite tail

This is an append-only refinement of A004, not deletion of its first draft. It makes the same proposed rotation test more concrete; it does not claim its inequalities have passed for the frozen old anchor.

## 1. Exact outer chart bounds from the same meridian norm

Put eps=eps(r)<1/4 and g_z(w)=(Phi_z(w)-bw)/(bw). On the outer ellipse E_H_e write mu=J(w), exp(-H_e)<=|w|<=exp(H_e), and A(w)=1+g_z(w). The actual complex meridian has

    X_3=(b/2)[w A(w)+w^-1 A(w^-1)],
    X_perp=(b/(2i))[w A(w)-w^-1 A(w^-1)].

Therefore, exactly,

    X.X=b^2 A(w)A(w^-1),
    R_B=b sqrt(A(w)A(w^-1)),
    mu_B=J(xi), xi=w sqrt(A(w)/A(w^-1)).           (5.1)

Branches are near one; the same symmetry handles w=+1,-1. It follows without an independent outer radial inverse or an assumed analytic output that

    |R_B|>=b(1-eps), |R_B|<=b(1+eps),
    max(|xi|,|xi|^-1)<=exp(H_e+ell_eps),
    ell_eps=-log(1-eps).                           (5.2)

The log estimate follows from |log A|<=ell_eps. The resulting sharper version of A004(4.10) is

    nu=eta+log(b/A)-H_e+2log(1-eps)>0.             (5.3)

The complex source arguments on B have Euclidean norm at most 2b(1+eps)exp(H_e), directly from the two meridian combinations. Consequently choose

    Rsrc=2 max{A exp(eta), b(1+eps)exp(H_e)}.        (5.4)

This pays the whole outer/source compact from the same actual jet. Any old SOURCE-NORM compact used later by the correction still has to contain this ball or use its own paid norm conversion; this is only a forward entire-source estimate.

## 2. A fully algebraic feasibility test for the source radius

For the rotated radial graph the solid-mode coefficient estimate requires A>a+B_rho(r), with B_rho as in A004(4.4), using eps(r) instead of its ceiling. The extra A slack also controls derivatives of the entire radial series. Condition (5.3) requires A<b(1-eps)^2 exp(eta-H_e). Hence the actual source-rotation mechanism has the explicit sufficient feasibility condition

    A_low(r)=a+B_rho(r)
          < A_high(r)=b(1-eps(r))^2 exp(eta-H_e).  (5.5)

If it holds, fix A=(A_low+A_high)/2; both required inequalities then hold strictly. There is no separately guessed generating radius, artificial source point or solid-field evaluation. Together with (4.1),(4.2),(4.7), this makes every scalar in (4.8)-(4.12) depend on specified geometry, the actual tangent and explicit fixed kernel constants.

These guards are sufficient and can be conservative. Failing (5.5) would refute this particular upper-bound route at that chosen width, not the actual field's analyticity or continuation. No failed numerical evaluation is asserted: none was performed.

## 3. A stronger remainder bound than the derivative-supremum version

Whenever the guarded complex disk |z|<=r has been proved, let B_Y be the full physical bound A004(4.12). Since Rpred(0)=Rpred'(0)=0, expand its actual Banach-valued holomorphic map as sum_(n>=2) r_n z^n, where r_2=Q2. Cauchy's coefficient formula on a circle of radius r (or the limit from strictly smaller circles) gives ||r_n||<=B_Y/r^n. Thus the EXACT Q3 in A003(3.13) obeys

    ||Q3(s)||_YH <= B_Y/[r^3(1-|s|/r)], |s|<r.    (5.6)

This improves the sufficient bound B_Y/(r-S)^3 when S is not small relative to r. It concerns the complete current fields; neither the walls nor the analytic tail has been truncated. The derivative recursion A003 determines the same coefficients. This is not an analytic-iterates argument.

For a fixed old K, the unsigned finite cubic contribution has the corresponding upper bound

    ||G^-1 K[s^3 Q3(s)]/t0||
       <= (|s|/r)^3/(1-|s|/r) * ||G^-1 K|| B_Y/t0. (5.7)

The paired quadratic contribution and all signed mixed cubic terms remain. This bound cannot be advertised as favorable merely because it is finite. In particular B_Y is an actual-source absolute bound and no factor t0 is inferred from the source-only cancellation at the anchor.

## 4. Real geometry and the exact first test still missing

In addition to the complex guards, the entire real predictor segment must lie in the existing complete material chart: radial embedding, regular poles, outward nested levels, no boundary contact, positive reach and source clearance, nonzero volume for centering. One can use the fixed C105 REAL geometry neighborhood at the retained width, with its original normal/area branches, and check

    ||Phi_*-bw||_(12,h)+r||psi||_(12,h)
       +|Q_*-qbar|+r|q| < epsilon_geom.            (5.8)

epsilon_geom is the actual old sufficient radius with those simultaneous properties, not a freely reset radius. This gives an explicit sufficient guard, with no inference that a C2 limit alone is analytic. For real s the geometries are analytic by the E_h membership itself. The once-only center phase preserves the finite residual norm, while its true source and moments remain as in A003 section 7.

The substantive test attempted was to substitute the EXISTING actual tangent into these guards at a radius r>3t0. All the geometry quantities are fixed by the old graph; the read sources prove their finiteness but do not provide an evaluated or symbolically favorable comparison

    r>3t0,
    L_a C_cfie Crot B_rho(r)<=1/2,
    A_low(r)<A_high(r),
    (4.1),(4.2),(5.8) and retained width/source guards.     (5.9)

The first nonautomatic size in the inner guard includes r eps_v and r|q|; the exact old factorization (4.16) retains the term s t0 W'(t0). Neither C111's section-generated correction nor the two-zero identity gives the needed bound for that predictor geometry on complex rotations. Reusing the old an:source conclusion without (5.9) would be the invalid transfer. The proposed bound is now explicit enough to test, but it has not been proved beyond the old sufficient domain. We do not conclude (5.9) is false for the actual data.

If a lead supplies paid actual margins or a validated bound of the left sides of (5.9) from the same frozen geometry, the next step is direct substitution into the complete sum (4.11) and (5.6), then comparison of the JOINT signed return with source/geometry allowances. No additional per-lemma prompt, service request, model, or change of anchor is needed. Without that input, converting this into a claimed new legal interval would require inventing its decisive inequality.
