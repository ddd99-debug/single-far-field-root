# Candidate common-curve rigidity, including center ends

Status: AUTHOR_RESEARCH, NOT VERIFIED. This is a proposed completion mechanism for the unrestricted wall target. It is separate from frozen packet 001. No verifier call or helper reactivation has been made. The critical analytic-curve maximum-principle details below require independent checking before any target claim.

## Abstract candidate lemma

Let C be a nonempty closed irreducible one-dimensional complex analytic subset of C_mu x C*_t. Assume:

1. For every R<infinity, |t| is bounded on C intersect {|mu|<=R}.
2. For one finite L>0, |Im((mu-1)t)|<=L(1+|mu|) at every point of C.

Then t is constant on C.

The intended proof does not assume that projection to mu is proper, has finitely many sheets, or avoids ends with t tending to zero. The functions used for maximum comparison tend to zero at those ends.

## Step A: a bounded-domain maximum principle with t=0 ends

Fix a base disk |mu-mu0|<R. Its C part has compact closure after t=0 is added, by assumption 1. Suppose F is holomorphic near this part of C, continuous on its added t=0 boundary, and tends to zero there. If |F|<=b on the part over the base circle, then |F|<=b throughout the disk part.

Proposed justification: otherwise |F| has a strictly larger positive maximum at a point with t!=0 in the base interior. The local maximum-modulus principle on a pure analytic curve makes F constant on the connected analytic component of that disk part. Its closure must meet the base circle or t=0: if it did not, it would be a compact positive-dimensional analytic subset of C^2, impossible by the maximum principle for its coordinates. Either allowed boundary gives a contradiction. Local singular points can be handled by the finite holomorphic parametrizations of their curve branches; no regularity of the added t=0 set is asserted. The same reasoning works with any finite local bound on t and requires no analytic extension across t=0.

This is the first delicate line to audit. In particular, the relative closedness of the selected analytic component and the passage to a connected component of a disk preimage must not be silently replaced by proper finite projection.

## Step B: strip comparison gives a global bound on t

Use disks |mu-1|<R and put L_R=L(R+2), g=(mu-1)t. On the C part of the disk, |Im g|<=L_R. Define

    h_R=tanh(pi g/(8 L_R)),
    F_R=h_R/(mu-1),

with its holomorphic removable value F_R(1,t)=pi t/(8 L_R). Since |Im(pi g/(8L_R))|<=pi/8, tanh is holomorphic there and |h_R|<1. On the base circle |F_R|<=1/R. At any added t=0 end, F_R tends to zero, including when mu tends to 1: the quotient is t times an analytic function of (mu-1)t. Step A therefore yields

    |tanh(pi(mu-1)t/(8L(R+2)))|<=|mu-1|/R.                     (1)

For a fixed point of C, let R tend to infinity. The first-order Taylor expansion of tanh at zero gives

    |t|<=8L/pi.                                               (2)

At mu=1 use the removable value of F_R directly; no division by mu-1 is needed there. Thus every center end is harmless for this estimate, and no global radius graph was assumed.

## Step C: the fiber-radius envelope is subharmonic

For each mu set

    r(mu)=sup({|t|:(mu,t) in C} union {0}),
    u(mu)=log r(mu), with log 0=-infinity.

Every positive supremum is attained: the fiber is closed away from t=0 and bounded by (2). The function u is upper semicontinuous. Indeed, any sequence of almost-maximizing points with a positive limiting radius has a convergent subsequence to a nonzero point of C; if the limiting radius is zero, upper semicontinuity is automatic in the extended sense.

For harmonic comparison on a base disk, let H be holomorphic with Re H equal to a harmonic boundary majorant of u. Apply Step A to

    F(mu,t)=t exp(-H(mu)).

It tends to zero at t=0, and its boundary modulus is at most 1. Hence u is at most the harmonic majorant inside. The harmonic-comparison characterization gives that u is subharmonic (possibly identically -infinity). Since C is nonempty it is not identically -infinity. By (2), u is bounded above on the whole plane, so the subharmonic Liouville theorem makes u constant.

Choose a point in a fiber where this positive constant radius is attained. The holomorphic coordinate t now attains its global maximum modulus on the irreducible analytic curve C. The maximum principle and analytic continuation make t constant on C. This proves the candidate lemma if Steps A and C are valid as stated.

## Exact application to the actual sphere field

Use W_A(t,mu)=V_A(t,t mu) and its holomorphic conjugate Wsharp. Their common-zero set in C* x C is a closed analytic set of dimension at most one, since W_A is not identically zero. A regular real common-zero wall arc supplies a complex common-zero germ; choose a closed irreducible curve component C containing it.

The actual two-phase equations in COORDINATOR_COMMON_CURVE_TEST_004 give, with T=|t| and M=2|mu|+1,

    T exp(|Im((mu-1)t)|)
      <= A exp(A^2/6)[exp(2sqrt(2)A sqrt(M))+exp(2e A^2 M/T)].    (3)

For |mu|<=R and T>=1 this implies the explicit local bound

    T<=A exp(A^2/6)
       [exp(2sqrt(2)A sqrt(2R+1))+exp(2e A^2(2R+1))].           (4)

For T<1 there is the trivial bound 1. Thus assumption 1 holds without excluding t=0 accumulation.

For T>=1, taking logarithms in (3), discarding -log T, and using M<=2(1+|mu|), sqrt(M)<=sqrt(2)(1+|mu|), gives assumption 2 with the explicit choice

    L=1+|log(2A)|+A^2/6+4A+4e A^2.                             (5)

For T<1, |Im((mu-1)t)|<=1+|mu|, already included in (5). These inequalities use every actual coefficient through the full-series bound; no unknown sign constant is substituted for the original stream/current inequality.

If the abstract lemma holds, C has constant t. Its initial real wall point makes that constant positive, and the whole-angular identity plus C059's full-degree concentric test force t=A. An inner wall lies strictly at t<A, a contradiction. At a regular wall point the analytic common-zero germ follows by taking a real linear combination of Re W and Im W with nonzero gradient; its regular analytic zero set contains the smooth wall arc, and both W and Wsharp vanish on its complexification by the one-variable identity theorem. The previously supplied entire-wall axisymmetry argument provides such off-axis meridian arcs and handles q zeros by density.

## Required countertests and scope

The algebraic curve t^2=mu fails assumption 2, since (mu-1)t has superlinear imaginary growth on suitable rays. The graph t=1/(mu-1) fails assumption 1 at mu=1. The graph t=exp(mu) has both local boundedness and a center end at Re mu tending to -infinity, but fails assumption 2. Thus the lemma is not asserting that arbitrary analytic curves are algebraic or constant merely from local boundedness.

The essential proposed increment over the coordinator's finite-projection route is the maximum principle with comparison functions vanishing at the excluded t=0 boundary. It must be checked for an infinitely sheeted irreducible curve with center accumulation. No unconditional target proof is claimed in this research note pending that check and actual independent verification.
