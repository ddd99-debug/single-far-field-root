# 003. Necessary growth of every zonal smooth-source annihilator

Author derivation. This expands the exact range test beyond rational phase ratios, while preserving a specific unproved growth step.

## Exact meromorphic reformulation

Keep the same actual ball, original p, and complete q of 001. Suppose a=N_D g is zonal and g is smooth. (Equivalently g is zonal, since every harmonic multiplier is nonzero.) Both q and a are entire functions of t. The whole-wall identity is

    q a+q^* a^*=0.

Since q is not identically zero, define the meromorphic function

    beta=a/(i q^*).

The undivided identity implies beta^*=beta as an identity of meromorphic functions. Every pole of beta lies at a COMMON zero of q and q^*, with order at most the smaller zero multiplicity. Indeed q^* beta is entire; reflection gives that q beta is entire as well. No point of the actual wall is discarded.

Conversely, such a real meromorphic beta gives the wall identity if a=i q^* beta is entire, but still must satisfy the exact smooth source coefficient condition in 001. Entirety alone is insufficient.

## A necessary condition on both imaginary rays

For every integer N>=0, an actual zonal smooth-source annihilator satisfies

    beta(i tau)=O(tau^(-N)),
    beta(-i tau)=O(tau^(-N))                  (tau -> +infinity).       (1)

In particular beta has no poles on these rays sufficiently far out. The following proof uses the complete sphere series, not a finite-mode approximation.

Write

    b_l=k z^(l-1)/(2l-1)!!,
    R_l(tau)=i^(-l) P_l(i tau)>0,
    w_l(tau)=(2l+1)b_l R_l(tau),
    W(tau)=sum_l w_l(tau).

Positivity follows either from the explicit coefficients of P_l or its recurrence, which becomes

    (l+1)R_{l+1}=(2l+1)tau R_l+l R_{l-1}.

The leading coefficient of R_l is (2l-1)!! tau^l/l!, and all its coefficients are nonnegative. Hence with lambda=z tau,

    W(tau)>=(k/z)(2lambda+1)e^lambda.                         (2)

Also |P_l(i tau)| <= (tau+sqrt(1+tau^2))^l <= (2tau+1)^l for tau>=1. For example the first inequality follows from the elementary integral identity

    P_l(t)=(1/pi) integral_0^pi (t+sqrt(t^2-1)cos u)^l du,

which is a polynomial identity obtained by binomial expansion and the even cosine moments. The central-binomial factorial estimate gives

    w_l(tau)<=C_z (l+1)^2 (lambda+z/2)^l/l!.

Consequently the sum with l<=lambda/4 is exponentially smaller than W: insert 4^l into the factorial sum to bound it by a polynomial times

    exp{lambda(log 4+1)/4+z/8},

whose exponential rate is strictly smaller than the rate in (2). This pays all degrees below the growing cutoff, not just a fixed initial block.

From 002, Q_l/b_l=1+O(1/l). Thus

    q^*(i tau)=sum_l w_l(tau) conjugate(Q_l)/b_l,

and its real part is at least W(tau)/2 for all sufficiently large tau: choose a fixed large lower degree where the real ratios are close to one, and absorb the finitely many lower-degree terms using (2).

The moment-normalized coefficients G_l of a smooth source decrease faster than every power. Its actual normal satisfies

    |a(i tau)| <= C_z sum_l w_l(tau)|G_l|.

Split at l=lambda/4. The low-degree contribution divided by W is exponentially small, while the high-degree contribution is O(tau^(-N)) for every N. Division by the established nonzero q^*(i tau) proves the first assertion of (1). Reflection beta^*=beta proves the second. This is only division on a proved nonzero complex ray; it is not division at an unexamined physical normal zero.

## Scoped zero-kernel consequence beyond rational ratios

Suppose, in addition, beta has finitely many poles and a polynomial S cancels all of them. If the entire function B=S beta has zero exponential type,

    log^+ max_{|t|=r}|B(t)|=o(r),

then g=0.

Here is a self-contained proof. Equation (1) implies B is bounded on the imaginary axis and B(i tau) tends to zero. Let M be its bound there; if M=0, the identity theorem finishes. Otherwise set u=log|B|-log M. In the right half-disc |t|<r, Re t>0, the positive harmonic function

    H_r(t)=Re[2r t/(r^2+t^2)]

vanishes on the open imaginary diameter and equals 1/cos(theta)>=1 on the semicircle t=r exp(i theta), |theta|<pi/2. Put L_r=max(0,log max_{|t|=r}|B(t)|-log M)=o(r). The maximum principle gives u(t)<=L_r H_r(t). The corner limits are harmless because B is continuous there and H_r is nonnegative. For fixed t the right side tends to zero since H_r(t)=O(1/r). Repeat in the left half-disc. Thus B is bounded everywhere, so its Cauchy derivative estimate makes it constant. Its decay on the imaginary axis makes that constant zero. Therefore beta=a=g=0.

This consequence covers rational ratios and also transcendental ratios for which the stated pole-cleared zero-type bound is actually proved. It does not assume that bound for all sources.

## What can be proved about the missing type bound

The complete normal series implies q and a have exponential type at most z as functions of t. Indeed |P_l(t)| <= (|t|+sqrt(1+|t|^2))^l, the coefficient multiplier has factorial decay, and summation gives a polynomial factor times

    exp{(z/2)(|t|+sqrt(1+|t|^2))}.

An L2 source has bounded G_l, sufficient for this estimate. A polynomial factor preserves the type.

If beta has finitely many poles, its pole-cleared entire quotient B=S a/(i q^*) has SOME finite exponential type. This last claim follows without a division theorem: remove any zero at t=0 from numerator and denominator, obtaining A/C with C(0)!=0. On a circle,

    mean log^+|A/C|
       <= mean log^+|A|+mean log^+|C|-mean log|C|
       <= O(r)-log|C(0)|,

where the last bound follows from the mean-value inequality for log|C|. The Poisson bound for the subharmonic function log|B| on the disc of radius 2r then gives log max_{|t|=r}|B(t)|=O(r).

O(r) is not o(r). That is the explicit remaining type gap, even after finitely many common poles are cleared. Faster-than-polynomial decay on the imaginary axis alone does not close it: an entire Laplace transform integral phi(s)exp(st)ds of a nonzero real smooth compactly supported phi has exactly that decay on the imaginary axis while generally having positive exponential type. This is a countertest of a complex-analysis implication only, not an actual obstacle-source counterexample.

## Limitations and reproducibility

This derivation concerns zonal sources. Rotational averaging of a general kernel source can vanish, so it is not a reduction of the whole kernel to this sector. Infinitely many common poles are also not excluded. No assertion about common-zero existence, their density, or all-direction lower growth of q has been proved.

Reproduce using the positive R_l recurrence, the exact all-degree normal series, the factorial estimates in 002, and the displayed elementary harmonic barrier. No source retrieval, model request, or numerical computation was used.
