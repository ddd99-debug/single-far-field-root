# R_002 first independent report on frozen C_001

Verdict: CHECKPOINT. Targeted review only; this stage does not end R015.

Review order: this report is written after reading the complete frozen C proof, final certificate source, exact input, complete final output, execution notes and freeze metadata, and before opening any COORDINATOR_001 document. No author feedback or repair has been received or used. R_001 results are not carrying dependencies and have not been self-certified. RH_MODE=AUDIT_RH, restricted current-packet visibility; no whole-problem verifier or nested role is used. Effective backend weights remain UNKNOWN.

## Claim under review

For the two explicitly specified radial obstacles D_0,D_1 and their reflections S D_0,S D_1, with the same coefficient-one plane wave, the actual discrepancy E(D)=F_D-F_{SD} in the complete complex L2(S1,dtheta) norm strictly decreases from D_0 to D_1. This asserts neither equality of far fields nor a near-root nor an iterative contraction.

The supplied final output would give 9.5289 < ||E(D_0)|| < 9.6659 and 0.3768 < ||E(D_1)|| < 3.4120, hence a ratio below 0.359. Independent execution and a few implementation-specific arithmetic checks remain pending at this first freeze. These are reported-output bounds here, not yet independently replayed bounds.

## Independent analytic reconstruction

Write y=k O^T x, with O e1=d. Then the incident field becomes exp(i y1), the outgoing far-field normalization is unchanged apart from rotation of observation, and physical lengths are normalized lengths divided by k. Reflection S(y1,y2)=(y1,-y2) fixes this incident field. Exterior uniqueness gives U_SD(y)=U_D(Sy), not a second physical incidence.

For the supplied exact finite field

    V=exp(i r cos t)+sum_{n=-M}^M a_n H_|n|^(1)(r) exp(i n t),
    a_n=c_n/H_|n|^(1)(3.5),

Hankel asymptotics in the stated two-dimensional normalization give

    F_V(t)=-4i sum a_n exp(-i|n| pi/2) exp(i n t),
    ||F_V-F_V o S||^2 = 32 pi sum |a_n-a_-n|^2.

Both negative and positive indices are retained. The finite coefficients are representation coefficients, not the actual normal source q. Set w=V-U_D in the actual exterior. It is homogeneous and outgoing, with complete boundary datum f=V|Gamma. All actual omitted modes are contained in w; no Rayleigh continuation to a noncircular wall and no finite-mode approximation of q is required.

The multiplier identity has been independently differentiated. For alpha=1/2, r=|y| and (Delta+1)w=0,

    J=2 Re[(y.grad(conj w)+alpha conj w) grad w]
      -y(|grad w|^2-|w|^2)-2r Im(conj w grad w),
    div J=|grad w-i e_r w|^2 >= 0.

On a large circle,

    J.e_r=r|partial_r w-iw|^2-r|grad_T w|^2+Re(conj w partial_r w).

The integrated flux tends to zero by the differentiated complete outgoing expansion. The inner boundary normal of the exterior is minus the material normal, so integral_Gamma J.nu <=0. Put a=y.nu>0, b=y.tau, q_w=partial_nu w. The exact wall integrand is

    a|q_w|^2-a|partial_tau f|^2+a|f|^2
    +2 Re[(b partial_tau(conj f)+(1/2+i r)conj f)q_w].

Consequently, if a>=a_min and r<=R, and f_j are the L2 norms of f and its tangential derivative,

    B=sqrt(R) f_1,
    C=(R f_1+(1/2+R)f_0)/sqrt(a_min),
    Q=(C+sqrt(C^2+B^2))/sqrt(a_min),
    ||q_w|| <= Q.

The material-to-fluid normal has positive outgoing flux:

    Im integral_Gamma conj(f) q_w = ||F_w||^2/(8 pi).

Thus ||F_w||<=sqrt(8 pi f_0 Q), and

    | ||E(D)||-||F_V-F_V o S|| | <= 2 sqrt(8 pi f_0 Q).

This controls the entire complex far field. It neither divides by an actual normal source nor removes normal zeros. The proof uses exterior solvability, not invertibility of an interior Dirichlet operator; interior resonances are not excluded. The supplied combined-field argument is consistent with this: an exterior zero forces the interior impedance relation partial_nu v=i eta v, whose imaginary energy identity eliminates the nullspace for real eta nonzero.

## Geometry reconstruction

The exact endpoint has sum |x_j|=0.7, fixed sin(3t) coefficient 0.35 and base 3.5. Hence 2.45<=r<=4.55, with protected closed disk of radius 2.4. The endpoint derivative bounds are L=2.86186594 and K=8.98249954. Radial positivity gives a smooth embedded Jordan boundary and connected exterior. Reflection retains all bounds. The union of these radial materials is radial, so their common fluid has no bounded hidden component; this is a fact of this family, not a general simplification of the original problem.

The global reach argument checks both local curvature and distant chord collisions. With m<=r<=R and shortest angular difference delta<=pi,

    |X(s)-X(t)| >= 2m delta/pi,
    |(X(s)-X(t)).nu(t)| <= (R+2L+K)delta^2/2.

Comparison of squared distances from X(t)+z nu(t) proves

    reach(Gamma) >= 4m^2/[pi^2(R+2L+K)].

For the two closed materials, the fixed sine coefficient gives max_t[r(t)-r(-t)]>=sqrt(2)*0.35. If their Hausdorff distance Delta<m/2, a nearest-point angular comparison gives this maximum <=Delta(1+pi L/m). Thus

    d_H(cl D,cl SD) >= min(m/2,sqrt(2)*0.35/(1+pi L/m)).

This excludes diagonal collapse. The final numerical geometric lower bounds still await replay, but the analytic inequalities do not require a sampled curve plot.

## Code audit before coordinator access

The complete final JavaScript has been read. Outward basic interval operations, safe rational decimal conversion, Machin pi, the logarithm series, the elementary harmonic-sum enclosure of gamma, and complex division have been checked at formula level. Trigonometric reduction uses an arbitrary integer followed by a certified range check; it does not trust Math.PI as a rigorous constant. Logarithm scaling similarly uses an integer followed by a range check.

The Bessel J recurrence and the finite and infinite terms of integer-order Y match the full series. For the used orders n<=27 and x<4.56, the omitted J-series ratio is below 0.003. Twice the first omitted term dominates its complete tail. For k=49+l, the absolute harmonic coefficient in the Y tail is at most 127+2l, since H_j<=j and |gamma|<1. The geometric weighted sum is below 128 times the first omitted J term, well below the supplied 400 times the J-tail allowance. This supplies an explicit check of that generous constant without omitting the Y series.

Every boundary cell uses exact-angle enclosure, a radial interval covering its whole cell, and the differential-equation bound for H''. With M2 bounding |f''|, the cell bounds are |f|<=|f(center)|+h|f'(center)|+h^2 M2/2 and |f'|<=|f'(center)|+h M2. The integrations use ds=speed dt and ||partial_tau f||^2 integral=integral |f'|^2/speed dt. Both the node defect and every between-node term are present.

No decisive mathematical failure has been found in the scoped endpoint bridge. Minor series-count wording does not affect the code: an initial term followed by 32 or 48 updates contains 33 or 49 terms. Remaining implementation checks are actual replay, exact-decimal/enclosure checks, and confirmation that the runtime square operations used by sq agree with ordinary binary64 multiplication for this execution. An exit code alone will not establish these checks.

## First open arrow and continuation

First open arrow at this freeze: independently audited formulas plus frozen rational input -> independently reproduced, arithmetically checked final interval output. There is no alleged failed mathematical line requiring repair at this point. Do not confuse this pending implementation step with evidence against the claim.

If that arrow passes, the object merits limited continuation as a concrete nonlinear decrease with protected geometry. The next substantive attack is another fully recomputed actual endpoint with a defect bound sharp enough to distinguish it from the present endpoint; neither another least-squares fit nor a presumed universal inverse suffices. The general U, B, N2, X2, X0 and M questions remain open in this review.

Reproducibility: use only a separate new copy under results/R015_R/replay_C001; retain the frozen C package unchanged. Record path-only changes separately from optional arithmetic instrumentation. Coordinator notes will be read only after this report is frozen and will remain author-only cross-checks.
