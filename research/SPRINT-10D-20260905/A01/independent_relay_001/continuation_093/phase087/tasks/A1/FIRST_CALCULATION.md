# First C093 A1 calculation: outgoing derivative Gram and its local sign

Role: author A1, gpt-6-astra/ultra requested, actual backend UNKNOWN. RH_MODE=RETHLAS_ONLY. Original problem UNRESOLVED. This document is a live author derivation, not verified.

Fix the exact original k,d,p=exp(ik d.x), coefficient one, and normalization s=exp(ikr)f(theta)/(4 pi r)+O(r^-2). All original walls and common background remain physical. Let nu point from material into fluid, q=partial_nu U, H=div_Gamma nu, and B=Im(conj(q) grad_Gamma q). For real e set V_e=(partial_e-ik e.d)U. It is a homogeneous outgoing solution because this constant-coefficient derivative annihilates precisely the original plane. Its far field is ik[e.(theta-d)]f. On a complete smooth physical wall,

    V_e=(e.nu)q,
    partial_nu V_e=e_T.grad_Gamma q-H(e.nu)q-ik(e.d)q.

The outgoing Green flux gives the exact whole-wall quadratic identity

    Q_Gamma(e):= integral_Gamma [(e.nu)e_T.B-k(e.d)(e.nu)|q|^2]
       = k^3/(16 pi^2) integral_S2 [e.(theta-d)]^2 |f(theta)|^2.

For nonempty obstacle and e nonzero, the right side is strictly positive: f is nonzero (otherwise U=p violates the whole Dirichlet wall), and its nonzero open subset cannot be contained in the zero circle of e.(theta-d). No finite angular truncation or simple resonance is used. The trace over an orthonormal basis is exactly the standard plane-wave momentum identity and is NOT claimed new.

For a C084 smooth enclosure B_alpha, apply Green inside B_alpha minus ALL selected material. The same physical integrand on its complete material walls equals the flux of V_e across the WHOLE artificial boundary. Thus equal data give equal local Q for the two material configurations, but the artificial-boundary flux is not an outgoing-at-infinity norm. No sign follows. All hidden common fluid is inside this integration domain; no artificial cap or either Cauchy trace is dropped.

## Precise candidate L and first new step

Candidate L: Q on each isolated filled component of an actual original-plane obstacle is positive definite even in arbitrary unchanged physical background. Were this true, an empty-versus-nonempty active configuration would be excluded: the empty side has a Helmholtz V_e throughout the enclosure and hence zero flux; the material side would have positive flux. This would only exclude removable separated components, not solve the whole original pair problem. L is substantially stronger than global outgoing flux and is NOT established.

## Direct physical counterattack in progress

Let C be a fixed actual background obstacle, U_0 its original-plane field, z in its exterior, and add a sound-soft ball of radius a at z. Let v_a be the regular exciting field near that ball, including ALL feedback from C. For fixed z, the expected complete-field estimate is v_a=U_0+O(a) in C^m on a smaller fixed neighborhood, proved by a small-ball/background multiple-scattering Neumann argument. No arbitrary incident wave replaces p.

Write A=v_a(z), g=grad v_a(z), and Hessian T. The exact Dirichlet spherical response predicts

    q_a(omega)=A/a-ik A+3 g.omega
      +a[(5/2)T[omega,omega]+a scalar multiple of k^2 A]
      + radial corrections to the degree-one term + O(a^2).

Only the degree-zero/degree-two cross term contributes to the leading imaginary phase Gram; degree-one self terms are real, odd terms integrate to zero, and trace(T)=-k^2 A is real after multiplication by conj(A). Direct spherical moment algebra gives

    Q_ball(e)=4 pi a Im{conj(U_0(z)) (partial_e-ik e.d)^2 U_0(z)}+O(a^2).

For z=R theta with theta not d, let s_0(z)=exp(ikR)f_0(theta)/(4 pi R)+O(R^-2). Then

    Im{conj(U_0)(partial_e-ik e.d)^2 U_0}
      = -k^2[e.(theta-d)]^2 Im{conj(p)s_0}+O(R^-2).

Choose theta where f_0(theta) is nonzero, e.(theta-d) is nonzero, and a sequence of large radii making Im{exp(ikR(1-d.theta)) f_0(theta)} strictly positive. Fix such a sufficiently large finite R, then take a sufficiently small positive finite a. The claimed leading term is negative. This would be an ACTUAL original-plane unmatched geometry refuting componentwise L, not an original same-data counterpair. The full small-ball feedback/remainder and exact coefficient checks are the present carrying obligations. No numerical scattering is run.

## Exposure and carrying checks

Read full C084 Part II Lemmas1-7 and B4 foundations plus corrections and actual returned scope; open-cover gluing retains both traces, and first-exit paths prove the recombined exterior is connected. Read full C081 Part C proof and corrections; no smooth chamber is silently assumed. Read full supplied Stefanov-Uhlmann 2004 statement/proof: its volume-smallness exclusion cannot be reversed and does not justify L. Assigned C080 final REQ4 contains E1-E3/F and no G001-G004 labels; root notified. No peer current drafts have been read.
