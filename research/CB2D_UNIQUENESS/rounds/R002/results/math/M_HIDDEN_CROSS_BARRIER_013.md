# M / R002 / hidden-fluid barrier for the ordinary cross-domain route

RH_MODE=RETHLAS_ONLY. Complete elementary potential-theoretic calculation on the actual full comparison geometry. This is a method boundary, not COMPLETE X2, and does not identify any hidden fields.

## Statement and hypotheses

Use the original hypothetical distinct equal-data pair and the exact R001 full-class reduction. Write G_j for each original connected exterior, E for their unbounded common fluid, and Omega_fill for the bounded Jordan filled envelope. Its exposed switch set V is finite. No finiteness, transversality, or analyticity of hidden intersections is assumed.

For j=1,2 define the upper regularized relative subharmonic envelope

    h_j = (sup {v subharmonic on G_j: v<=1 on G_j, v<=0 on E})*.

Then 0<=h_j<=1, h_j=0 on E, and h_j is harmonic on the interior of G_j\closure(E). At every a in Gamma_j lying strictly inside Omega_fill,

    lim_(z->a,z in G_j) h_j(z)=1.                        (1)

For every hidden common-fluid component C of (G_1 intersect G_2)\E,

    h_1(x)+h_2(x)>1 for all x in C.                     (2)

Thus no hidden physical diagonal (x,conjugate(x)) belongs to

    Y={ (z,w) in G_1 x G_2*: h_1(z)+h_2(conjugate(w))<1 }. (3)

The same assertion holds with indices interchanged. This is an exact statement about the displayed potential envelope and sublevel set. It is not a statement that a special actual Helmholtz source cannot continue farther.

## Dependencies

The only geometric inputs are: each original material is a smooth Jordan interior with connected exterior; E has the filled-envelope description; closure(C) meets the exposed boundary only at the finite exposed switches V. The last assertion follows directly from the local structure of an exposed open arc: on its material side one original material is present, so common fluid cannot approach that arc. Arbitrary hidden contacts and infinitely many hidden intersections remain allowed.

R001 bearing proofs read in full: B/BOUNDARY_JET_PROOF_001.md, ROOT_TWO_PHASE_CONTACT_001.md, C/EXPOSED_GEOMETRY_DRAFT.md, C/ACTIVE_FILLED_CELLS.md and ROOT_ERRATA_001.md. These are reused geometric inputs, not new R002 results. No outgoing uniqueness, new illumination, eigenvalue exclusion, or source substitution enters the potential calculation.

## Proof of the elementary envelope properties

The admissible family contains 0, is bounded above by 1, and is closed under finite maxima. Its upper regularization is subharmonic. One elementary proof of this last envelope fact is to select finite maxima approximating the supremum at a countable dense set in each disk, apply the submean inequality, and take the upper regularized increasing limit; local upper boundedness permits the submean limit. On any open disk contained in E every competitor is <=0, so the envelope is identically 0 there.

On a disk compactly contained in G_j\closure(E), harmonic replacement from the disk boundary increases any admissible competitor and remains admissible: the replacement is <=1 and the altered disk misses E. Apply replacement to an increasing sequence of finite maxima. Bounded harmonic replacements have a locally uniformly convergent subsequence (the disk Poisson formula gives uniform derivative bounds on smaller disks). At the chosen dense points the limit dominates the original supremum. Its upper regularization therefore dominates h_j, while admissibility of the replacements gives the opposite inequality. The limit equals h_j on the disk. This proves harmonicity. This is the local Perron lifting argument, with the needed closure and bounds specified; no cross extension theorem is used.

For (1), fix a strictly hidden wall point a. It has positive distance from closure(E). Smooth one-sidedness provides an interior tangent disk B(c,r) contained in D_j with a on its circle; shrink r so that a slightly larger disk B(c,R), R>r, misses E. On G_j set

    v(z)=max(0, log(R/|z-c|)/log(R/r)).

Because |z-c|>=r on G_j, this is between 0 and 1. It is the maximum of two subharmonic functions on G_j (the logarithm has no pole there), hence subharmonic. Its support misses E. It is an admissible competitor and tends to 1 at a from G_j. Squeezing by h_j<=1 proves (1). No analytic boundary or harmonic measure theorem is required for this barrier.

## Proof on arbitrary hidden components

A hidden component C is bounded and lies in Omega_fill. Each h_j is harmonic on C. At a boundary point a not in V, a belongs to at least one original wall and lies strictly inside Omega_fill. Formula (1) therefore gives

    liminf_(x->a,x in C) (h_1+h_2)>=1.

If a lies on both walls the lower bound is 2. This reasoning does not require a finite decomposition of the hidden boundary.

The finitely many possible exceptional points in V are removed from the minimum-principle argument by explicit logarithmic barriers. Choose R larger than the diameter of closure(C) union V. For epsilon>0 the function

    h_1+h_2-1 + epsilon sum_(v in V) log(R/|x-v|)

is harmonic on C, bounded below, has nonnegative lower boundary limit at every nonexceptional point, and tends to +infinity at an exceptional point that belongs to closure(C). Terms with v outside closure(C) are harmless nonnegative harmonic functions. A negative infimum would be attained in a compact interior subset, contradicting the harmonic minimum principle. Let epsilon decrease to 0. This proves h_1+h_2>=1.

To obtain strictness, suppose h_1+h_2=1 at one interior point. The strong minimum principle gives equality throughout C.

The boundary of C must meet each Gamma_j outside V. Otherwise, for example if it did not meet Gamma_2 outside V, C would have no relative boundary in G_1\V. It would be both open and closed there. Removing finitely many points from a connected planar open set leaves it path connected: a polygonal path can be detoured in small disks around those points. Hence C would be all of the unbounded set G_1\V, impossible.

Consequently h_2 is positive somewhere in C by (1) at a Gamma_2 boundary point outside V, and the strong minimum principle makes it positive on C. If a Gamma_1 boundary point outside V also belongs to Gamma_2, (1) makes the sum tend to 2, contradicting the assumed equality. Otherwise that point lies inside G_2\closure(E). There h_2 extends harmonically and remains positive in a neighborhood meeting C, whereas h_1 tends to 1. Again the sum has limit greater than 1. This proves (2), and (3) follows by definition.

## Why this was a genuinely different global attack

Choose a common material center a in D_1 intersect D_2 when working with the nonnested overlapping configuration. The common entire J0 source H is the same for both obstacles. After removing the same integer-Hankel logarithm L with exp(L)=(z-a)(w-conjugate(a)), the actual single-valued source functions V_j agree on E x E*. This equality follows from physical equality on E and analytic uniqueness in the two independent variables; it is not an assertion about hidden products.

There is therefore a legal holomorphic cross function on

    X=(G_1 x E*) union (E x G_2*),

equal to V_1 on the first arm and V_2 on the second. Its two pieces agree on E x E*. The analogous cross with reversed indices also exists. The attempted global step was that extension in independent variables would force the two original fields to agree on every hidden component.

The standard relative-extremal sublevel associated with this cross is exactly (3). The calculation above shows that this proposed automatic extension domain excludes every hidden physical diagonal, by a strict inequality. Thus the ordinary cross sublevel does not supply the desired hidden-field identification. Source-specific extension beyond that sublevel would be a new unpaid theorem; it is not provided by separate holomorphy alone.

For strictly nested materials E=G_outer. The corresponding cross only propagates the already known inner-source function to G_inner x G_outer*. There is no hidden component to contradict and no source-boundary entry is paid. This route does not close N2 either.

## External source screen: stated formula is not imported as a proved theorem

Downloaded primary source: Marek Jarnicki and Peter Pflug, Cross theorem, arXiv:math/0102136v1, https://arxiv.org/pdf/math/0102136. The complete eight-page text was read, including definitions, Theorem 4, and all six proof steps of its singular-set extension theorem.

Its Theorem 4 states: if D,G are domains of holomorphy, A subset D and B subset G are locally pluriregular, and A is Borel, every separately holomorphic function on (D x B) union (A x G) has a unique holomorphic extension to {omega_A,D(z)+omega_B,G(w)<1}. Here omega is defined by exhaustion and regularized relative plurisubharmonic envelopes. In one complex dimension plurisubharmonic means subharmonic. The open sets E,E* satisfy local regularity and Borel hypotheses.

Crucially, this paper cites the classical Theorem 4 to Nguyen Thanh Van and A. Zeriahi (1991) rather than proving it. The full 1991 proof was not obtained in the bounded primary search. Accordingly this draft does NOT import the classical extension or maximal-envelope theorem as an independently checked dependency. It proves (1)--(3) directly, and tests the explicitly displayed classical candidate sublevel only. Neither the identity of an unbounded-domain exhaustion envelope nor a maximal-envelope conclusion is needed for (1)--(3). Do not relabel this screen as a fully audited application of the cross theorem.

The actual native theorem search and web returns are runtime/M_cross_native_search_013.json, M_cross_web_013.json and M_cross_primary_search_013.json. The native returns supplied no applicable theorem. No search snippet is a proof dependency.

## First unpaid implication, scope and reproduction

To obtain the original target from this attack, the actual fixed coefficient-one sources must force continuation or a compatibility contradiction beyond the barrier just computed, while retaining the moving-endpoint source terms and the separate hidden branches. The present argument supplies no such forcing.

Reproduce by constructing the explicit tangent-disk competitors, applying the local disk harmonic replacement, and checking the hidden-component boundary limits with the finite exposed-vertex logarithmic corrections. Then inspect the actual cross arms before any continuation claim. This is a full-geometry method stress test, not an obstacle counterexample, not a new scattering illumination, and not a standard circular calibration.

Original target UNRESOLVED. COMPLETE N2/X2 NOT_COVERED. Whole-problem native verifier NOT_COVERED. Author derivation, no inherited nonauthor approval.

