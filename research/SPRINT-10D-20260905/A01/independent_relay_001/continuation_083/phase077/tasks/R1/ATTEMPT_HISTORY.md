# R1 preserved rejected and superseded attempts

These are author reasoning attempts, not accepted dependencies. The final classification and the final local model are in PROOF.md and HOSTILE_TEST.md. This log preserves the unsuccessful intermediate directions rather than rewriting them as successes.

## 1. Free graph-coloring attempt

Initial proposal: make one vertex for every component of O_j=G_A intersect G_j and attach a binary variable saying whether F matches that branch throughout the component. On an overlap where the original fields disagree, coverage appears to give an exclusive-or constraint. On an agreement overlap, selection of either endpoint analytically forces the other endpoint as well. A component containing true one-branch fluid or reaching infinity is forced.

The tempting next step was to treat each connected disagreement-edge cluster as having an independent binary orientation, subject to forced vertices. This did not yield a genuine construction and overparametrized geometrically realizable covers. An unforced vertex has no private point. One-sidedness implies that its whole open component is contained in the other true domain; connectedness then puts it inside one opposite component. Hence it has degree one, and that opposite component is forced. A putative multi-edge unforced node is not realizable under the two-domain cover. Two overlapping unforced nodes would coincide and disconnect G_A from infinity. Therefore the expected independent label choices disappear, yielding the forced-cover theorem.

The graph constraints were not promoted as an existence theorem. Their missing implication was realization of arbitrary graph colorings by an actual connected two-open-set cover and actual fields. Lemmas 1-3 replace this attempt with a complete geometric proof.

## 2. Angular argument model

First exact auxiliary idea: on an annular cylinder take two angle lifts with cuts along opposite rays, and use U_j=theta_j exp(ikz). Since theta is harmonic in the transverse plane, these solve Helmholtz and agree on one overlap component but differ by 2pi exp(ikz) on the other. A positive angular cut can make a third single-valued branch on a connected domain.

Failure: the cut faces need not be zero faces, and the original cut rays are not sound-soft walls. This tests analytic monodromy and connectivity only, not material-wall compatibility. No physical inference was made. The model was replaced.

## 3. Fractional sine attempt with opposite cuts

Next take r^(5/2) sin(5theta_j/2) exp(ikz) with theta_1 in (-pi,pi) and theta_2 in (0,2pi). The branches agree on the upper overlap and are negatives on the lower overlap. In the lower half-plane there are distinct nodal rays at theta=-4pi/5 and theta=-2pi/5, so a positive wedge between them has zero faces for the selected local branch.

Failure: the original cut at theta=+/-pi is not a zero face, since sin(+/-5pi/2)=+/-1. It does not supply even two relative original sound-soft materials. In addition all annular/axial caps remain missing. Thus it could not serve as the intended full relative-source hostile test.

## 4. Fractional cosine repair at order 5/2

Using cos instead of sin makes the cut endpoints at +/-pi zero. More generally choose each original positive material wedge between two consecutive odd multiples of pi/5. One can take the first original exterior lift (-3pi/5,pi) and the second (pi/5,9pi/5). Both original materials now have two relative zero faces and the common hidden interval is (-3pi/5,-pi/5).

Failure for the planned new separator: that hidden interval has no two additional interior nodal rays on which to place a third positive-width wedge. Using its endpoints would consume the whole hidden interval or coincide with existing faces. This was a failure of this specific finite angular arrangement, not an impossibility theorem.

## 5. Successful local repair, unchanged physical gap

Increasing to nu=9/2 gives original exterior lifts (-7pi/9,pi) and (pi/9,17pi/9). Their hidden overlap contains the two interior nodal rays -5pi/9 and -3pi/9. The third positive wedge between them yields the exact model in HOSTILE_TEST.md; all six relative material faces have zero values and nonzero calculated normal sources.

The correction repairs the relative-wall test only. The complete physical gap remains: radial/axial closure adds nonzero traces and nonsmooth edges; neither original coefficient-one incidence nor outgoing behavior is present. No local repair was asserted to solve that gap.

## 6. An overstrong graph corollary and its precise repair

Tempting inference: if E is the only whole agreement component, all forced components must be unbounded, because every edge of their connected graph passes through E.

Missing hypothesis: candidate A may cut E into retained pieces. A bounded O_j component can then meet a bounded piece of the original E, so meeting E alone need not mean that it reaches infinity. The corollary is therefore used only after adding the explicit condition E subset G_A. Under that condition E stays connected inside both true-domain intersections and is contained in each unbounded component. FOLLOWTHROUGH_ACCESS_GRAPH.md states and proves only this repaired version.
