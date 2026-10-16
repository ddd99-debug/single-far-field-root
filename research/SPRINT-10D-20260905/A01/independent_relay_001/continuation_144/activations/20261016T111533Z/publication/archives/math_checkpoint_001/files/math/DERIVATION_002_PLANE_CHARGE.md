# Exact plane charge of a closed lifted full-Green cycle

AUTHOR_RESEARCH; not submitted for review. This is an auxiliary signed constraint on an actual proposed transport, not a successor construction or a new exclusion. All variables and Green signs are those of DERIVATION_001.

## Statement

Fix y in C^3 and let

    X_y={(v,r): r^2=(v-y).(v-y), r != 0}.

Let C be a compact oriented piecewise smooth real two-cycle in X_y with integer multiplicities. Let p_sigma(v)=exp(sigma i kappa delta.v), with the SAME original delta and coefficient one. Then there is an integer n(C), independent of kappa and delta, such that

    integral_C alpha_+[p_sigma] = integral_C alpha_-[p_sigma]
                              = -n(C) p_sigma(y),              (P1)
    integral_C alpha_J[p_sigma]=0,
    integral_C alpha_C[p_sigma]=-2 n(C) p_sigma(y).             (P2)

The subscript on alpha chooses the kernel phase, independently of which p_sigma is inserted. A negative kernel root reverses n for a deck-paired cycle. For any supplied continuous full target/source/root transport of closed cycles, n is locally constant. This does not presume such a transport exists for the actual field.

## Complete proof

The biholomorphic change

    (v,r) -> (r,z=(v-y)/r)

identifies X_y with C^* times Q_2, where Q_2={z in C^3:z.z=1}. Write z=a+ib with real a,b. Then a.b=0 and |a|^2=1+|b|^2. Hence

    z=sqrt(1+|b|^2) n+ib, n in S^2, b perpendicular to n.

This identifies Q_2 diffeomorphically with the tangent bundle of S^2. Replacing b by t b and a by sqrt(1+t^2|b|^2)n retracts Q_2 onto S^2. Together with the radial retraction of C^* onto S^1 it gives a deformation retraction of X_y onto S^1 x S^2. The product cell decomposition has one cell in dimensions 0,1,2,3 and zero cellular boundary maps, so H_2(X_y;Z)=Z. The generator can be chosen as

    C_rho: v=y+rho omega, r=rho, omega in S^2, rho>0,

with the usual outward orientation. An explicit definition of n(C) is the degree of the induced two-cycle under

    (v,r) -> Re((v-y)/r) / |Re((v-y)/r)| in S^2.         (P3)

The denominator cannot vanish by the quadric equation. This degree includes every signed multiplicity; the S^1 factor supplies no additional H_2 class. The Green two-form is closed on X_y because both its source functions solve Helmholtz, and it is holomorphic there. Its integral therefore depends only on n(C).

On the generator C_rho, apply the bounded-domain Green identity to the entire plane on the complex-translated real ball v=y+t, |t|<=rho. Both kernel phases have L Phi=-delta and the chosen root rho is the positive real distance in the t variables. Thus the integral is -p_sigma(y), proving (P1). Subtraction and addition give (P2). This translated-ball use is valid for complex y because the source plane is an entire Helmholtz solution of the real t equation. Finally, deck change r->-r changes z to -z, the antipodal map on S^2 has degree -1, and a genuine continuous family cannot change an integer degree. This proves every assertion.

## Actual consequence for the C144 source system

On a physical original wall or an outward offset representing the exterior scattered germ, the original plane compensation is zero. Its lifted cycle therefore has n=0 by (P1), since p_sigma is nowhere zero. Whenever that closed cycle is REALLY transported with all boundary/lift matching paid, it must retain n=0. For a relative decomposition into pieces or local target caps, the SIGNED TOTAL charge must remain zero; individual cap charges may not simply be discarded.

For the two correlated original walls and real y outside K, n(Gamma_D)=n(Gamma_K)=0. For real y in A, their positive-root real evaluations have n(Gamma_D)=0 and n(Gamma_K)=1. This recovers the plane difference -p_sigma in (S4). It is a concrete distinction between a transported exterior germ and a new interior evaluation.

In particular the small sphere around a paid005 target germ U has integral alpha_+[U]=-U and charge +1. Its scattered integral is -(U-p_sigma). Replacing an original zero-charge representation by this sphere alone would silently change the plane compensation from 0 to -p_sigma. On the quartic wall its scattered integral equals +p_sigma, NOT the required scattered value -p_sigma; using the negative-root sphere changes the sign but gives charge -1. The replacement remains incomplete until all compensating faces and their actual source germs have been included. This is a signed check of the exact actual germ, not a density counterexample.

## What this does not prove

Charge zero does not imply J membership, smallness, an entire field, or vanishing of C periods. For example, with the SAME physical scattered field s_D, a real enclosing source sphere and a real exterior target have charge zero. Its outgoing full-Green integral is the nonzero s_D(y); the singularities of the actual source field inside D obstruct extending the source domain to all of X_y. The topology above applies to the entire plane, not to an uncontinued physical source field. It cannot be reused to set that field's periods to zero.

For two cap lifts carrying genuinely different continuations U_a and U_b, equal and opposite plane charges can coexist with the remaining actual-field difference U_a-U_b. Their equality is an additional source-germ identification, precisely as (O1) records. No such nonzero actual return has been constructed here; this is the exact unproved identification that the charge check does not supply.

## Dependencies, reproduction and first open arrow

The topological retraction, product cell calculation and translated-ball Green calculation are displayed above. The physical consequences use C048 Appendix F and packet002's complete plane compensation, already actually read. Journal034 is only a calibration and is not imported as an accepted theorem. No external paper theorem or model-only verification is used.

Reproduce by checking z.z=1, the explicit tangent-bundle retraction, the four product cells, and the Green sign on C_rho. The coefficient is an integer topological invariant, not a fitted parameter.

First open arrow is unchanged: construct the actual post005 successor relative system with its zero TOTAL plane charge and separately tracked actual source germs, and compute or bound its remaining zero-charge C contribution. The result above is a normalization constraint, not a budget.
