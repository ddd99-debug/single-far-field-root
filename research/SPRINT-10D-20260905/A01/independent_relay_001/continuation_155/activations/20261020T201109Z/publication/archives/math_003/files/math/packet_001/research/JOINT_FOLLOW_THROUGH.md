# Interaction with the actual two-wall relation after ROT

AUTHOR_RESEARCH. The new analytic input is ROTATION_DRAFT.md. This note
checks what it adds to the original joint dual problem, and what it does not.

## 1. A genuine dual certificate in the newly covered interval

Use exactly T,Q,h_(L,lm), finite inner coefficients a_(lm,nnu), beta_out,
and the complete tail estimate in DUAL_CONSTRUCTION.md. These are explicit
polynomials in the original full joint observation operator

    T gamma=(p|B,p|Sigma), B=B_(rho r_*/2),
    Q=I-T*T/C, C=1+C0.

They retain the same actual gamma, the whole outer trace, both phases,
all multiplicities, and every degree up to each cutoff. No inverse is
introduced and ||Q||=1 is still acknowledged.

Fix 0<rho<=rho_new and choose any r1 with rho b0<r1<r_c. For each l let
L_l be the least positive integer for which the complete row obeys

    (sum_m ||Q^(L_l) tau_lm||_2^2)^(1/2)<=r1^l/2.

It exists by the proved strong convergence, for this finite row of target
tests. This is an exact definition by a specified integral operator norm,
not a numerical fit or a claim of a cheap search. After L_l is fixed,
let N_l be the least nonnegative integer for which the explicit full
inner-kernel tail bound in DUAL_CONSTRUCTION.md is <=r1^l/2. It exists
by that geometric bound. Thus the representation has

    ||e_l||_(L2 row)<=r1^l.

Under collision, pairing this SAME representation with the SAME gamma
gives M_l=A_l+<gamma,e_l>. The new independently obtained ROT then gives

    ||A_l||+||e_l||_(L2 row)
      <= C_ROT sqrt(2l+1)(rho b0)^l+(||gamma||_2+1)r1^l
      <= C'(1+l)^(1/2)r1^l,                  r1<r_c.    (DC-ROT)

This pays the combined known contribution, without requiring the inner
and outer terms separately small. Constants are finite at every fixed
original k,rho,d; the coefficients use the actual fixed geometry and k.
No unproved rate for L_l is asserted. DC-ROT is mathematically supported
by the new actual-response bound; it is not a new exclusion beyond ROT.
Its logical order is ROT -> dual pairing -> DC-ROT -> physical bridge,
so it does not assume the physical noncollision it is intended to prove.

## 2. Why the new strip does not yet solve the remaining joint problem

Simultaneous real rotations of the inner and outer walls make the full
cross-wall kernel composition-conjugate too. Let

    H_(rho,z)(theta)=rho R(L_z theta)L_z theta,
    H_(1,z)(phi)=R(L_z phi)L_z phi.

Under collision the exact analytic identity on any common kernel domain is

    int_S2 Phi(H_(1,z)(phi)-H_(rho,z)(theta)) g_z(theta)dtheta
                                      =exp(ik d.H_(1,z)(phi)).   (J1)

It holds for real z by the original outer trace and extends only while
the full cross-wall operator is defined. A simple safe cross-wall domain
shrinks with 1-rho: the real separation is >=(1-rho)r_*, whereas the
complex source/target displacement is O(|Im z|) uniformly. Thus the
previous self-chord certificate cannot silently be reused for these cross
chords. Equation J1 is a real additional constraint, but estimating it in
ordinary or the currently established analytic norms does not invert its
smoothing singular values and yields no smaller moment radius.

The exact scaling/collision identity, with every row retained, is

    M_l(K;k,d)=rho^(l+1) M_l(K;rho k,d).                (J2)

The new bound supplies alpha_K(omega,d)<=b0 at BOTH original frequencies,
and the own-wall argument gives alpha_K(omega,d)>=r_c. A collision gives
alpha_K(k,d)=rho alpha_K(rho k,d); combining these facts yields precisely
rho b0>=r_c as a necessary condition. It gives no further factor of rho.
J2 at k is NOT J2 at rho k, so iterating it is unsupported.

Nor can the rotation strip be stacked around imaginary centers. At a
complex center its kernel chords and tangent metric must be checked anew.
Real composition-conjugacy fixes the determinant only on the connected
domain where a valid operator family has first been established. No
uniform strip certificate at complex centers was proved here.

The characteristic identity at the minimizer of a-b is also insufficient.
If a holomorphic total field locally divides as U=P h, then on P=0 the
Helmholtz equation gives

    2 grad P.grad h+(Delta P)h=0.

At grad P.grad P=0 this is a tangential compatibility constraint, but it
does not fix h, establish its continuation to that point, or force a
nonzero singular amplitude for the actual plane. No upper radius theorem
or frequency-independent exact radius follows from this local equation.

## 3. One precise first open inequality

For the still unresolved portion of the retained original curved region,
the first unpaid claim for full C155 is still the ACTUAL correlated estimate

    ||M_l(rho K;k,d)||_2 <= C(1+l)^N r0^l,
    some r0<r_c, all l>=0,                            (OPEN-C155)

under the full two-wall relation. Equivalently one may pay the combined
A and residual pairing for the displayed joint dual operator. The new
unconditional bound has radius rho b0; when this is >=r_c it does not
pay OPEN-C155. The failure to improve J1/J2 is missing evidence, not a
counterexample to W, DC, or the homothetic target.

The closed algebraic cutoff rho_new is conservative, not asserted maximal:
the displayed b0 itself pays every ratio with rho b0<r_c. No claim that
all ratios immediately above rho_new lack an estimate is intended.

A mathematically concrete alternative remains: prove an actual source
continuation domain beyond the certified rotation tube, checking every
complex chord and its surface form, or establish a singularity/amplitude
theorem making alpha_K(k,d) frequency independent and positive. Either
would need genuinely new global input; neither is supplied by the
characteristic identity, bounded inverse, or the current determinant.

## 4. Further exact corollary using the old curved energy bound

The fully read C154 proof shows that a collision forces

    k^2 Rmax^2 > pi^2/(1-rho)^2+6.

This is a claim about a symmetry component forced by collision, not about
every shell function. Combining it with the new closed ratio interval
gives the all-ratio cutoff

    k_new=Rmax^-1 sqrt(pi^2/(1-rho_new)^2+6).

For 0<k<=k_new no 0<rho<1 can collide: rho<=rho_new is covered by ROT;
rho>rho_new makes the strict curved lower bound exceed k_new^2. The
frequency endpoint is included. This is a corollary of new ROT plus old
energy, not a new angular-energy result or numerical optimization.
The remaining set is kept curved:

    rho_new<rho<1, k>k_new,
    k^2 Rmax^2>pi^2/(1-rho)^2+6.

The earlier original R is preserved as the comparison domain; no claim
is made on a larger rectangular surrogate.
