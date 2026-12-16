# NDI48-4. A no-loss oval has no nonconstant angular invariant

This gives a shorter proof of $m<\infty$ than NDI48-3. The price comparison, the summability of relative weights, and the adapted selection sequence are **not needed** for this proof. We use the one-sheet, axis-meeting two-oval setting with $L$ strictly inside the material, as in N361. Use the common disk coordinate $\phi$, real under conjugation in $x=z+i\rho,\ y=z-i\rho$. The wall images are closed conjugation-symmetric Jordan curves in the disk. The real branch belongs to one normalized component along the entire oval by the real continuation in NDI48-2 §1.

## 1. Angular invariants

Let $C$ be any one of the retained connected normalized physical components with no ordinary loss. Suppose $f$ is a bounded real measurable function on the unit circle such that for almost every actual terminal lift on $C$, the two terminal angles have equal $f$ values. Then $f$ is almost everywhere constant. It suffices that this equality hold from a positive compact source on the component. Failure is invariant under shortening, so its probability is a nonnegative harmonic function of an ordinary start and vanishes everywhere.

Write $X,Y$ for the two disk coordinates on $C$. Put $u=P f$. From each interior start the two projections run to their own disk exit since there is no ordinary loss. Brownian time change and the terminal equality therefore give
\[
                               u(X)=u(Y)
\]
on all of $C$. The disk is simply connected, so choose a holomorphic $H$ on it with real part $u$. The holomorphic function $H(X)-H(Y)$ on $C$ has zero real part and hence is a constant $i b$, $b$ real. At every point $z$ of the real oval in disk coordinates this gives
\[
                         H(z)-H(\bar z)=i b .
\]
Both sides are harmonic on the enclosed disk region and continuous through its boundary. The same identity holds in that region by the maximum principle applied to both components. Differentiation by $z$ gives $H'(z)=0$ there. Hence $H$ is constant and so is $f$. The same proof works for a relation $f(\xi)=a f(\eta)+b_0$ with fixed real constants on all terminal edges of this component.

In particular, any measurable property of projected terminal paths that is invariant by shortening and by the $C$ edges or their exchanges has measure zero or full measure. By the disk tail principle of N361, its indicator can be represented by an angular function, and the preceding argument applies. There is no assumption about individual prices at either end.

## 2. No finite selection even in the presence of invisible attachments

Let $E'$ be an invariant projected terminal set of positive length for the $C$ steps. Allow any larger measurable graph of genuine terminal edges preserving $E'$ and containing the $C$ steps there. There is no measurable invariant selection of a finite nonempty set of vertices per connected component of this graph on $E'$, with the same set upon rerooting. Indeed $E'$ has full measure by §1. Take the smallest terminal angle of the selected set in a fixed cut of the circle. This is a bounded real test of the projected path, unchanged by shortening and by $C$ moves. Thus it equals a fixed angular value almost everywhere by §1. But that one angle is a null set at every projected disk exit, and so is its saturation by **all finite walks**, by N361 §1. This last assertion uses actual terminal lift comparison, including unpriced incidences. Equivalently complete the projections at every ordinary restart, transfer null assertions by positive occupation on the actual components and count the restart charts. One must not first disintegrate only the list of positive-price neighbors. A selected vertex must be at finite distance, which is impossible.

## 3. Existence of a marked return

Suppose $m=\infty$. By N291 and the ordinary list theorem the set of mark inputs $M$ has positive length. Let $E$ be its finite saturation in the folded graph. There is one marked vertex in almost every component on $E$. A simple cycle must occur: otherwise each folded component in $E$ would be a tree with just one mark, whose two-color lift comprises two trees, each with one mark. Both alternatives forced by N361 would fail. This use of N361 needs only the original two-oval budget and finite mark reach, without NRY47-5.

By NDI48-1 §1 (the simultaneous-death assertion), any retained component $C$ of that cycle has no ordinary loss. This requires just the true ordinary uniqueness and absence of any path between distinct marks, not the subsequent price consequence. The set $E$ is invariant and has positive measure. Its unique marked vertex is a finite selection forbidden by §2. This contradiction gives $m<\infty$.

One may also avoid selection by angles in this special case. On $E$ let $f$ be the imaginary part of the unique mark-input angle viewed as a point of the unit circle, and put $f=0$ elsewhere. This is a measurable invariant angular test by the finite path comparison. It equals $\Im\xi$ on $M$ and cannot be constant there on a set of positive length. This directly contradicts §1 without selecting any further neighbors.

Thus $m<\infty$ under the stated physical hypotheses, with no exclusion here of such a finite marked return. The dependence on the pure experiment includes N291's forcing of a nonempty ordinary list and the genuine continuation and ordinary uniqueness. The analytic invariant argument by itself does not distinguish a chosen plane from an arbitrary incident wave for which its hypotheses happened to hold.
