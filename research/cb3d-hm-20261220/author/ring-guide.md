# Reading order for the HM angular source tests

Native Rethlas author work. These are proposed exclusion and cost proofs for the mirror constructions, pending any independent evaluation selected by the HM parent. There is no claim of a full CB solution or of a verifier verdict in this folder.

Read the setup and the exact kernel estimate (S4) in the HM parent's rings.md. The physical exclusions that use factorial tails also require the last implication of that file's §4 and the original compact-cut proof R191. The reference to window.md below means the fixed HM one-window experiment. All layers use the one incident plane with coefficient one and outgoing normalization of those documents.

## A. Six or fewer support circles, arbitrary angular distributions

1. ring-projection.md gives (E1), the two-rim dimension bound for a *single real projection*, with no factorial assumption on the other density. At a right-angle rim the resonant equation (E3) implies that a $J$-even match must have at least eight supports unless $1-2\beta+\gamma$ vanishes identically there. The exceptional case still needs two independent real pressure rows when there are fewer than eight supports.
2. ring-five.md treats five supports in the exceptional case assuming meromorphic angular bending. The integral remainder in (B2)–(B5), wave-cone obstruction (B11)–(B12) and growth contradiction (B14) are reused in the next two files.
3. ring-five-regularity.md removes that extra bending assumption by the joint two-row analysis. In particular a mere bounded-sector estimate would not imply analytic continuation. The finite branch generated in (F2)–(F4) is ruled out by the wave cone. Simultaneous zeros are resolved through (F7)–(F17), including a separate two-zero-limit scaling and a multiple-root case. This is the longest step to review.
4. ring-six.md transfers the local proof to two three-row blocks at shifted angular arguments. The common abscissa is for the positive series only, so the original physical strips need not overlap after shifting. This gives the six-support result. For more supports §3 gives the necessary fourfold tie at a positive maximal rate, at either independent right-angle rim under (B1).

These proofs use both crossing circles, a finite nonzero graph slope at both and the stated symmetry. A proposed physical pair must be legal, distinct, have every carrier strictly inside the common material, and have both complete zero walls. The argument imposes no angular cutoff on the distributions. It is not an exclusion of all finite supports.

## B. Arbitrary finite support count under finite wall-jet assumptions

ring-jet.md uses just one rim with the finite trigonometric test (W2) and needs no $J$ symmetry. The weights use different radial scales when one bending coefficient contains high harmonics. The leading matrix is inverted as a Laurent polynomial before transferring boundedness between neighboring factorial powers. The final exterior conclusion uses the same physical compact-cut argument as in A.

ring-continuous.md extends this to continuous annular sources whose high angular coefficients have uniformly bounded radial sign changes in both quadratures. It uses the normalized moment estimates proved in radial-signs.md §4.

## C. Actual radial costs in the continuous-source experiment

radial-signs.md applies the missing angular character and the exact $s$-jets of window.md. For all sufficiently high orders in this character, at least one radial quadrature of the density needs at least $2s+1-m_s$ sign changes, where $m_s$ counts $2,6,10,\ldots$ up to $s$. This bound is uniform over density norms. The accurate outer row count uses the physical parabolic collar, normal Taylor recursion and a noncancellation check for the pure incident column. A version just using both initial zero rows at each arbitrary rim gives three sign changes.

radial-cost.md works instead at **each fixed missing order**. With bounded FF4 norm and ball error $\epsilon$ it forces at least a constant times $\log(1/\epsilon)/\log\log(1/\epsilon)$ radial sign changes of the specified in-phase measure, regardless of the out-of-phase density and without any exact higher jets. It uses the singular equatorial incidence, regularity of the sine layer, and separation of outgoing cosine and entire radial coefficients on an exterior shell. These costs constrain the one-window approximation. They do not preclude the construction allowing growing radial complexity.

## D. Remaining failure mechanisms

After the two initial zero rows on both rims, a seventh support may leave more than one independent free radial row in a block. At an isolated first angular boundary, four equally dominant carriers at one rim cannot be reduced by the three-row scalar inversion (B3). Both rims can have a fourfold tie with one common index. The exponentially small cross terms of the six-support split can then have size one. In that situation the scalar equation (F1) for each pressure is unproved. Adding one more row with an arbitrarily assigned real curvature would change the physical problem.

An analytic angular bending function need not have the finite bandwidth of (W2). In the absence of that condition, multiplying an angular sequence by the graph coefficients may couple far-separated orders with an uncontrollable factorial ratio. A finite number of radial sign changes also has no automatic physical justification for continuous sources. In particular the sign costs in C leave room for densities with unbounded variation. The shell separation in radial-cost.md requires the actual plane and a bounded genuine far-field norm. It cannot be replaced by an unrestricted mixture of incoming waves.
