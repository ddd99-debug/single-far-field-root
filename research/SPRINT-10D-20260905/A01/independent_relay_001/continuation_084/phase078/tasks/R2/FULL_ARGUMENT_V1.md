# R2: complete sources for a bounded two-cut continuation test

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Author calculation, not an independent verifier acceptance. Original problem remains UNRESOLVED.

## Statement and scope

For every fixed k>0 and fixed unit direction d, the construction below gives two explicit distinct bounded analytic one-sided solids D1,D2 with connected exteriors, and exact fields Uj=p_d+sj on their entire exteriors. Each sj is outgoing, their full complex far fields agree, and their common exterior has an explicitly bounded component H on which U1 and U2 differ everywhere. Every wall trace and same-oriented normal trace is explicit. The fields have NONZERO prescribed wall values. They are **not** sound-soft fields and are **not** a counterpair for the original problem.

The construction is a hostile test of the implication

    complete smooth domains + fixed plane incidence + outgoing exterior fields
    + equal full far fields + complete hidden Cauchy relations
        => hidden agreement, or a sound-soft realization.

That implication is false without the whole-wall zero condition. The source description below retains both value and normal layers on the complete old walls; the auxiliary branch-disk description additionally retains the singular rim contribution. No interior Dirichlet-to-Neumann map is used.

## Coordinate normalization

Choose an orthonormal coordinate frame with third axis d. This is a notation choice, not a replacement incidence: z=x dot d and p_d(x)=exp(ikz) remains coefficient one at the original fixed k,d. Write rho^2=x_1^2+x_2^2. Choose a>0 and epsilon>0. All formulas rotate back by that frame without amplitude change; equality of full far fields rotates the observation argument in both fields identically.

Set

    s(x)^2=rho^2+(z-ia)^2,
    f(s)=exp(iks)/s.

Let K0={z=0, rho<=a} and C={z=0, rho=a}. On R3 minus K0 choose the square-root branch with Re s>0. It is real analytic there, including the axis. It satisfies s=r-ia(hat x dot d)+O(r^-1) uniformly at infinity. Consequently

    f(s(x))=exp(ikr)/r [exp(ka hat x dot d)+O(r^-1)],

with its differentiated Sommerfeld expansion. Direct differentiation gives grad s=(x-ia d)/s, grad s dot grad s=1 and Delta s=2/s, hence (Delta+k^2)f(s)=0 off K0.

## Two cuts and two actual smooth exterior domains

Define

    h(rho)=4 epsilon(1-rho^2/a^2),
    T(x_1,x_2,z)=(x_1,x_2,z+h(rho)),
    D1={rho^2/(2a^2)+z^2/epsilon^2<1},
    D2=T(D1),
    Kh=T(K0),
    V={rho<a, 0<z<h(rho)}.

T is a global analytic diffeomorphism, with inverse obtained by subtracting h. Thus both Dj are bounded analytic one-sided open solids, diffeomorphic to a ball, and each exterior Gj=R3 minus closure(Dj) is connected. K0 is compactly contained in D1 because rho^2/(2a^2)<=1/2 on K0. Kh is compactly contained in D2. In particular the branch circle C lies strictly inside both solids, not on either material wall.

Let s1=s on R3 minus K0. Define s2=-s1 in V and s2=s1 elsewhere, away from the cuts. This pastes smoothly and analytically through the interior of K0: at a point rho<a, the upper and lower limits of s1 are respectively -ib and +ib, where b=sqrt(a^2-rho^2)>0, so sign reversal above K0 exactly removes its discontinuity. The only remaining cut is Kh, with its same boundary C. Locally this is simply the other determination of a nonvanishing analytic square root. Therefore s2 is a single-valued analytic determination on R3 minus Kh. It equals s1 near infinity.

For any c in C minus {0}, put

    U1=p_d+c f(s1) on G1,
    U2=p_d+c f(s2) on G2.

These fields are smooth in neighborhoods of the entire closures of their true exteriors because their cuts are compactly contained in their corresponding solids. Each solves homogeneous Helmholtz in its actual exterior. Both scattered parts are outgoing and have precisely

    s1_infinity(hat x)=s2_infinity(hat x)=c exp(ka hat x dot d)

under the convention s=exp(ikr) s_infinity/r+O(r^-2). Any other fixed common far-field normalization multiplies both by the same constant.

If Lambda_out is the outgoing exterior Dirichlet-to-Neumann operator on any sufficiently large sphere, both total fields obey the exact nonhomogeneous relation

    (partial_r-Lambda_out)Uj=(partial_r-Lambda_out)p_d.

This equality follows because it is only sj that is outgoing. The total field has not been treated as outgoing.

## Exact hidden common-fluid component

Set

    t(rho)=epsilon sqrt(1-rho^2/(2a^2)),
    tau0=(15-sqrt(33))/16,
    r0=a sqrt(tau0),
    H={rho<r0, t(rho)<z<h(rho)-t(rho)}.

For 0<=tau=rho^2/a^2<=1 the gap is

    h-2t=epsilon[4(1-tau)-2sqrt(1-tau/2)].

It is strictly decreasing in tau, positive at 0 and negative at 1. Its unique zero in [0,1] is tau0: squaring 2(1-tau)=sqrt(1-tau/2) yields 8tau^2-15tau+6=0, and only the smaller root has nonnegative left side. Hence H is nonempty, open, bounded and connected. Its whole boundary consists of the upper D1 face and lower D2 face for rho<=r0, joined on their circle rho=r0. Every boundary point lies in closure(D1 union D2). Thus no common-fluid path can leave H; it is an entire bounded connected component of G1 intersect G2.

H lies strictly inside V because t>0 and h-t<h. On H, therefore, s2=-s1. Since z>0, write s1=u-iv with u>0 and v>0. We have

    U1-U2=c[f(s1)-f(-s1)]=2c cos(ks1)/s1.              (1)

This is nonzero everywhere on H. Indeed cos(k(u-iv)) can vanish only when sin(ku)=0 from its imaginary part, but its real part would then be +/-cosh(kv), nonzero. In particular equality of the full complex far fields has not been silently propagated into H.

The identity f(s)+f(-s)=2i sin(ks)/s is entire as a function of s^2. By contrast f(s)-f(-s)=2cos(ks)/s is the branch-changing, ring-singular part. Confusing this sum and difference gives an incorrect monodromy argument.

## Both hidden Cauchy systems

For any specified common real unit normal n on a smooth face in H or its boundary, define X=x-ia d. The same-oriented data are

    r1=p_d+c f(s),
    r2=p_d+c f(-s),
    q1=ik(n dot d)p_d+c f'(s)(X dot n)/s,
    q2=ik(n dot d)p_d-c f'(-s)(X dot n)/s,

where f'(s)=exp(iks)(iks-1)/s^2. Their differences are

    r1-r2=2c cos(ks)/s,
    q1-q2=-2c [ks sin(ks)+cos(ks)](X dot n)/s^3.      (2)

The plane-wave terms cancel in (2) because it is a difference of two total fields with exactly the same incidence. They do not disappear from either individual Cauchy system.

On the entire bounded Lipschitz domain H, both fields are analytic through the closure, including its joining circle. Green's second identity therefore gives the full Cauchy relation

    integral_boundary(H) (U1 partial_n U2-U2 partial_n U1)=0.

Both complete faces occur. The joining circle contributes no extra term for this first-divergence Green identity; the fields and gradients are bounded there, and a shrinking tube has vanishing area. Any further artificial subdivision must include the resulting cap terms. Nothing in this relation replaces the two actual data pairs by a single-valued interior DtN at an eigenfrequency.

## Full smooth-wall source systems before WALL

Let Gamma_j=boundary(Dj), nu_j point from solid into exterior, r_j=Uj|Gamma_j and q_j=partial_nu_j Uj|Gamma_j. Define W_j to equal Uj on Gj and zero inside closure(Dj), as a locally integrable distribution. For every compactly supported smooth test function phi,

    <(Delta+k^2)W_j,phi>
       = integral_Gamma_j (q_j phi-r_j partial_nu_j phi).       (3)

Proof: integrate W_j(Delta+k^2)phi on its true exterior, whose inward-facing wall normal is -nu_j, and apply Green twice. The compact support of phi removes the outer sphere. Smoothness up to the complete closed wall justifies the formula without any decomposition into finitely many intersections. Formula (3) has BOTH its normal/single-layer and its value/double-layer term. It is not q_j delta_Gamma_j because r_j is not zero.

Since U1=U2 outside a sufficiently large ball, W1-W2 is compactly supported. Its source is the difference of the two complete right sides of (3). This is an exact nonradiating distribution with nonzero smooth value and normal densities on whole smooth walls. Its moments against entire Helmholtz tests vanish, but that is a consequence of compact support; it cannot force either wall residual to vanish. This last observation is a scope warning, not the principal new calculation.

## Original zero-wall condition fails exactly

At the two axial poles of D1, x=+epsilon d and x=-epsilon d, the relevant principal roots are epsilon-ia and epsilon+ia. If U1 vanished at both poles, then its north-pole equation would imply

    c=-(epsilon-ia) exp(-ka),

while its south-pole equation would imply

    c=-(epsilon+ia) exp(ka-2ik epsilon).

The moduli would be sqrt(epsilon^2+a^2)exp(-ka) and sqrt(epsilon^2+a^2)exp(ka), respectively. They cannot agree because k,a>0. Thus no c produces even those two required wall zeros for this explicit D1, let alone a complete sound-soft wall. The construction does not hide a failed WALL assumption.

## Branch-disk source: both face jumps and the rim

This second source description concerns the auxiliary field f(s1) before enclosing its cut in D1. It is not the physical material source in (3).

On K0 away from C, choose the same orientation +d on both faces and put b=sqrt(a^2-rho^2). Upper/lower values and derivatives give

    [f]=2i cosh(kb)/b,
    [partial_z f]=2a[cosh(kb)-kb sinh(kb)]/b^3.        (4)

The value jump is integrable over the disk; the normal jump is NOT. Its leading behavior is 2a/b^3 while rho d rho=-b d b. Treating the normal term as an ordinary disk integral loses the rim source.

There are two equivalent complete expressions. The first uses complete closed oblate spheroids, so no cap or end is absent. Put s=u-iv, with u>0 and -a<=v<=a. The coordinates satisfy

    rho^2=(u^2+a^2)(a^2-v^2)/a^2,   z=uv/a.

Let Sigma_eta={u=eta}, and set f_eta=1_(u>eta) f(s). As eta decreases to zero, f_eta tends to f(s) in L1_loc: near the ring |f|=O(distance_to_C^-1/2), which is locally integrable. Distributional continuity therefore yields

    <(Delta+k^2)f,phi>
      =lim_eta->0 (eta^2+a^2)/a integral_-a^a integral_0^(2pi)
        [f'(eta-iv) phi(x_eta(v,theta))
              -f(eta-iv) partial_u phi(x_eta(v,theta))] dtheta dv.  (5)

To check the coefficient, the outward normal derivative and area element obey

    partial_nu f dS=(eta^2+a^2)f'(eta-iv) dtheta dv/a,
    f partial_nu phi dS=(eta^2+a^2)f(eta-iv)partial_u phi dtheta dv/a.

Each Sigma_eta is a closed smooth spheroid. Formula (5) retains its entire near-rim belt, both faces and both polar ends.

For the second expression write the circular average

    bar_phi(rho,z)=(2pi)^-1 integral_0^(2pi) phi(rho cos theta,rho sin theta,z)dtheta.

Then

    <(Delta+k^2)f,phi>
      =-4pi cosh(ka) phi(0)
       -4pi integral_0^a cosh(kb)/b
             [a partial_rho bar_phi(rho,0)
                         +i rho partial_z bar_phi(rho,0)] d rho. (6)

This integral converges. Near rho=a, 1/b is integrable. At rho=0, the radial derivative of a smooth circular average is O(rho). Formula (6) is a regularized expression; its displayed origin term results from integration by parts and is not a new physical point source added to the model.

Direct derivation of (6) from (5): use f'=i partial_v f and integrate in v on [-a,a]. The endpoint term is

    i(eta^2+a^2)/a [f(eta-ia)phi(0,eta)
                               -f(eta+ia)phi(0,-eta)],

which tends to -4pi cosh(ka)phi(0) after the theta integral. The remaining integrand is -f(partial_u phi+i partial_v phi). On u=0,

    partial_u=(v/a)partial_z,
    partial_v=-(v/rho)partial_rho.

Combining v and -v gives the cosh(kv) average and changing v to rho gives (6). For a smooth test, the bracket partial_u phi+i partial_v phi is O(|v|+eta) near v=0; its product with f=O((eta^2+v^2)^-1/2) is uniformly locally bounded. This justifies passage to the limit in the remainder. The axis endpoints can be treated by smooth Cartesian limits of the circular average.

Equivalently, (6) is the finite-part interpretation of (4):

    lim_b0->0 { integral_{b>=b0} [partial_z f] phi dS
                  -(2a/b0) integral_0^(2pi)phi(a cos theta,a sin theta,0)dtheta }
          - integral_K0 [f] partial_z phi dS.          (7)

Indeed d_rho[cosh(kb)/b]=rho[cosh(kb)-kb sinh(kb)]/b^3. Integration by parts produces exactly (6); the rim subtraction cancels the sole divergent term. The finite part is therefore defined explicitly, not hidden in notation.

## Exact hostile checks on the complete source

Take a compactly supported test agreeing with exp(-ikz) near K0. Formula (6) gives

    <(Delta+k^2)f,exp(-ikz)>=-4pi[cosh(ka)+sinh(ka)]
                          =-4pi exp(ka).

For exp(+ikz), the result is -4pi exp(-ka). These are exactly the two axial far-field source amplitudes. Dropping the value/double layer makes both amplitudes equal to -4pi cosh(ka), erasing the directional asymmetry. Dropping the finite-part rim correction leaves the normal integral divergent. Thus the simultaneous normal/value bookkeeping has an explicit nontrivial observable consequence.

The derivation also explains why changing the cut can preserve the entire outgoing far field without making a source vanish: the two cuts encode different distributions with the same exterior field. The explicit smooth-wall construction above absorbs both singular cuts strictly inside their solids, leaving regular full source layers (3) on their whole boundaries.

## Dependencies and public source grounding

All displayed claims were derived directly above. Primary contextual reference: Gerald Kaiser, *Physical wavelets and their sources: Real physics in complex spacetime*, arXiv:math-ph/0303027v2, https://arxiv.org/abs/math-ph/0303027 . Downloaded PDF and extracted text are in this task's sources directory. Read sections 3 and 6 and Appendix 10, including the proofs of Theorems 1 and 2 and Corollary 1. The paper uses a spacetime wave operator and W=g(t-rtilde)/(4pi rtilde); for the time-harmonic specialization g=exp(-ikt) and after removing its common temporal factor, its source S is -(Delta+k^2)f/(4pi). Its spheroidal shielding and double-layer plus radial-flow formula therefore agree with (5)--(6) after this exact sign and normalization conversion. No spacetime theorem or electromagnetic interpretation is imported into the original obstacle problem.

The relevant contextual statement, with paper_id=Kaiser2003, theorem_id=Theorem2_and_Corollary1, arXiv_id=math-ph/0303027, is: for the principal complex-distance branch and the time-harmonic signal, the source distribution is obtained as the weak limit of closed spheroidal shielding; acting on a smooth spatial test it has the circular-average formula (6) after the preceding normalization conversion. Its applicability is limited to this explicit complex-source field. We have included an independent derivation so the paper is not a black box.

## First failed implication and original-terminal effect

The exact failure in this construction is the arrow from outgoing two-cut fields to complete sound-soft walls. It already fails at the north and south poles of D1. Smoothness, compactness of the singular set, complete hidden Cauchy relations, connected individual exteriors, and the correct original incidence do not repair it.

The result gives no actual sound-soft pair, no general uniqueness proof and no existence of a third static candidate A. It is a fully realized hostile test for the pre-WALL PDE/source system, followed by an exact whole-wall failure. The lead's independent amplitude/phase calculation may exclude zero walls for the entire one-complex-source family, but that stronger statement is not needed for this packet and is not assumed here.

The first remaining original physical arrow is: obtain, or exclude for arbitrary physical same-data fields, complete smooth zero walls compatible with the bounded continuation mechanism. Finite coefficients or a cut choice are not evidence that this arrow can be solved.

## Reproduction

Read formulas (1)--(7) and the explicit definitions of D1,D2,H. Run the adjacent standard-library test script for arithmetic and source-moment smoke checks; its decimal residuals are only diagnostics, not exact certificates. No numerical output is used to establish the mathematical claims. No verifier was called by R2.
