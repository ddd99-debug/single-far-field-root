# Main10 — a full-source dimension bound from at most five matched directions

AUTHOR_UNVERIFIED main derivation at 2026-10-13T18:44:56.932261+00:00. This extends MAIN09's exact kernel comparison and gives a concrete source consumer for A beyond the two-root case. It is not a native fact, not an extra measurement and not a statement about arbitrary symmetry of CB walls. All operations are exact prose mathematics.

## 1. A bounded-wall zero cannot have translation-invariant zero set

Let D be any nonempty bounded open material with its complete boundary Gamma, and let a be a nonzero finite sum of plane waves whose frequencies lie in an affine plane of dimension at most2 in R3. There is a nonzero real vector v and a real constant c with omega dot v=c for every frequency in the sum. Consequently

    a(x+t v)=exp(ik c t)a(x).                            (1)

If a vanished on all Gamma, choose x in D with a(x)!=0; such x exists since a is analytic and nonzero. The connected interval containing0 in {t:x+t v in D} has a finite endpoint t0 because D is bounded. Its endpoint x+t0 v belongs to Gamma. Equation(1) says its value is nonzero, a contradiction. Thus no such a can vanish on the whole wall. The proof uses the entire original boundary, not one patch, and neither convexity nor star-shapedness nor absence of resonance. It is a test of a candidate kernel, not a physical construction.

## 2. The full conjugate-response map is injective for up to five directions

Let Sigma be a set of s DISTINCT real unit directions, 1<=s<=5, for which an original obstacle pair has matching entire complete far-field columns at fixed k. Set W=span_C{exp(ik e dot x):e in Sigma}. Finite-plane independence gives dim W=s. It suffices that these matched columns are mathematically implied by the original one column and a common exact symmetry; they are not assumed observed.

The map of MAIN09 is

    L:W direct-sum conjugate(W) -> common complex field pairs,
    L(a,b)=U[a]+conjugate(U[conjugate b]).                (2)

Its exact kernel consists of (a,-a) where a belongs to W intersect conjugate(W) and vanishes on the whole original wall. MAIN09's proof uses mean-square separation of the finite incident sum followed by outgoing/incoming uniqueness; it retains the full scattered responses and all their smooth angular corrections.

The intersection W intersect conjugate(W) is spanned by the directions in Sigma intersect(-Sigma): equality of two finite sums forces equality of each distinct frequency coefficient. This set is antipodally symmetric. Since |Sigma|<=5 and there are no fixed points of e->-e on S2, the intersection has at most four points, i.e. at most two antipodal pairs. Their frequencies lie in the linear span of at most two vectors. Section1 therefore shows that the complete kernel in(2) is ZERO. Thus

    dim_C span{U[e], conjugate(U[e]):e in Sigma}=2s.       (3)

This is a statement about ACTUAL complete fields, not only independent incident profiles. In particular it does not silently assume that arbitrary finite combinations never fail to scatter; only the precise antipodal intersection entering ker L has been eliminated. For more than five directions the intersection may span R3, and the retained non-scattering kernel must be reexamined. No unrestricted doubling claim is made.

## 3. Consequence for the original nested source and for A's finite origins

For a strictly nested original matching pair, every field in(3) restricts to the full shell eigenspace, and this restriction is injective by continuation in the connected actual inner exterior. If m is the COMPLETE complex shell eigenspace dimension, then

    m>=2s,  1<=s<=5.                                   (4)

For A's original exposed orthogonal nowhere-zero-twist D0 geometry with nonzero P, the necessary finite filtration gives dim_R C_R<=r_P, where r_P is the COMPLETE number of positive even roots of P and r_P<=8. This necessary bound can be reproved from accepted49bf/5c finite rows and accepted2c's general local finite-order lemma; it does not need A's unaccepted formal sufficiency isomorphism. Complexification gives dim_C C_C<=r_P. Apply(3) to actual common field pairs to obtain

    r_P>=2s,  1<=s<=5.                                 (5)

An exact common Euclidean symmetry group generates matched directions by transforming the original fields and correcting the constant incident phase. If its orbit of d has at least floor(r_P/2)+1 distinct directions, choose just that many. They number at most5, so(5) is impossible. Thus a candidate SCOPED pair exclusion holds whenever

    2 min{|orbit(d)|,5}>r_P.                            (6)

For infinite orbits the minimum means5. In particular an orbit with at least5 directions excludes the ENTIRE P-nonzero branch, regardless of its matrix rank or the spacing of its roots. An orbit containing at least2 directions excludes r_P<=3, improving the two-root-only symmetry consumer. P identically zero has no finite-root bound and is not covered. A symmetry moving d is not automatic for a general pair.

This consumer uses the complete original plane/scattered source and true field continuation. The orbit is an algebraic consequence of the given pair's geometry, not an additional measured incidence or a constructed deformation. Both walls and all hidden-fluid exclusions are retained by the existing actual entry; equality is propagated only in each connected own exterior.

## 4. Status and decisive remaining gap

Every new assertion is AUTHOR_UNVERIFIED until a worker reconstructs and a whole candidate passes the native gate. This source count is an executable input for the current A/N synthesis, not a separate helper or immediate fact submission. It improves conditional coverage if correct but gives no general nonsymmetric exclusion: orbit(d) may have one point, in which case(5) gives only the known r_P>=2. It also leaves P=0, other X geometry and arbitrary shell multiplicity. Do not count either MAIN09 or MAIN10 as a general bridge or as two distinct theorem discoveries.
