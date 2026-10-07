# Good radii for a fixed entire function of growth below order one

Status: AUTHOR_CANDIDATE, with a complete proof and exact adverse examples.
No fresh verifier, native research run or Lean check was performed.
RH_MODE=RETHLAS_ONLY; private bounded mathematical lane. The original
fixed-plane physical inverse-obstacle problem remains UNRESOLVED.

Let G be an entire function on C, not identically zero. For t>=0 put
M_G(t)=max_{|z|=t}|G(z)|. Suppose there are fixed C>0 and 0<p<1 such that

    log max(1,M_G(t)) <= C(1+t^p).                         (H)

It suffices that (H) hold for all sufficiently large t: increasing C
extends it to the compact remaining interval. Fix 0<q<1-p and A>0.
Every constant below may depend on G,C,p,q,A. It is independent of the
large scale R, the selected radius, the angle and the complex shift.

T1. There are K>0 and R0>=e such that, for every real R>=R0, a measurable
set J_R contained in [R,2R] of Lebesgue measure at least R/4 has the
following properties for every r in J_R. On the entire closed annulus

    U(R,r)={w in C: abs(|w|-r)<=A R^q},

the function G has no zero and

    sup_U abs(G'(w)/G(w)) <= K R^(p-1) log R,             (1)
    inf_U |G(w)| >= exp(-K R^p log R).                    (2)

T2. The same radii satisfy, uniformly for ALL |z|=r and ALL complex
h with |h|<=A R^q,

    G(z+h) != 0,
    abs(G(z+h)/G(z)-1) <= K R^(p+q-1) log R.              (3)

The right side tends to zero. In particular A=1 proves the proposed
whole-circle/whole-shift claim. No global logarithm on U(R,r) is assumed.
Formula (2) also proves the requested lower bound on the same circle.

T3. For a fixed finite collection of non-identically-zero entire
functions G_1,...,G_J satisfying (H) with the same p (their constants
may differ), one common set J_R of measure at least R/4 works for all
functions, with a common K after increasing R0. Arbitrary multiplicities,
zeros at zero, finite zero sets, polynomials and nonzero constants are
included. This is not a uniform assertion over an infinite or varying
family of functions.

T4. Fix also nonzero complex scales c_1,...,c_J. There are common radii
as above on which, for all j, |z|=r and |h|<=R^q,

    |G_j(c_j z)| >= exp(-K R^p log R),
    abs(G_j(c_j z+h)/G_j(c_j z)-1)
           <=K R^(p+q-1)log R,                           (4)

and every numerator and denominator is nonzero. The same conclusion
holds with c_j(z+h) in the numerator. The constants depend on the fixed
scales; no assertion is uniform as c_j approaches zero or infinity.
An identically zero scaled function is excluded. If c_j=0 and G_j(0)
is nonzero, that entry is merely a nonzero constant and can be handled
separately; if both are zero the displayed ratios are undefined.

The proof supplies an explicit good-radius construction from the zero
moduli: exclude intervals of radius 2A R^q, then bound the positive sum
of reciprocal radial distances by averaging. The construction is an
existence theorem. A certified numerical algorithm would additionally
need certified complete zero data and certified growth/normalization
constants; none are supplied for any actual physical source here.

The complete PROOF includes the needed genus-zero factorization argument,
so the main theorem does not depend on an unexplained invocation of
Hadamard. SOURCES_AND_SCOPE records an independently read standard source.
ADVERSE_EXAMPLES gives exact failures of stronger or improperly uniform
claims, including the endpoint q=1-p. No novelty claim is made.

First open application arrow: identify a fixed, nonzero entire function
or a fixed finite family actually representing the full signed source,
prove (H) for it, and justify transfer of these local relative estimates
through the entire signed expression and its unbounded tails. This
package proves none of those source-identification/noncancellation steps.
