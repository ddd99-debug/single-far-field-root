# N363. A pair of ordinary marks traps a genuine joint lift on very deep angular caps

Work in the actual one-sheet finite active collar of NNT42-1 with $L\Subset K^\circ$, $a=\psi(x)$, $c=\psi(y)$, and in the original two entries. Take a genuine joint terminal path with an ordinary mark $A$ at $a$ and another $B$ at $c$. Use the common regular nonextension, path, and pivot assumptions of N347 and NBS46-5. Write $\xi,\eta$ for the respective terminal disk angles. In this result suppose the **target** $\eta$ has singleton impression, i.e. $\psi(y)\to c_*$ on unrestricted approach to $\eta$ in the disk. No such condition is imposed at $\xi$. The relation can be either forward or reverse at the input.

For almost every such path, the joint lift, including both marks, extends as a single ordinary graph over extremely deep truncated caps in the **input** disk. Here are precise consequences. Use angular distance in radians. For all small $r$ put
\[
 D_r=\{(1-t)e^{i\theta}:0<t<4r,\ |\theta-\arg\xi|<4r\},
 \qquad E(r)=\int_{D_r}|\psi'(x)|^2\,d{\rm area}(x).
\]
For some $\delta>0$ the simultaneous graph is defined over
\[
 |\theta-\arg\xi|<r,\qquad r\exp(-\delta/E(r))<t< r.
\]
It is reached by continuation from the actual terminal path and the states there tend uniformly to the terminal states if one replaces $\delta$ by a sufficiently small constant for each desired accuracy. In particular the exponent may use any positive $o(1)$ in place of $\delta$ with ratio to $E(r)$ tending to infinity. There is also an exceptional angular set of length at most
\[
                         C r\exp(-\delta/E(r))
\]
outside which the radial lines down to $t=0$ admit the same continued triple staying in the prescribed state neighborhood. Consequently almost every such nonexceptional angle has a genuine ordinary mark. In fact $E(r)=o(r)$ at almost every input angle. This assertion concerns actual lifts over the disk, and does not give a physical holomorphic extension through the missing set.

## 1. Regular continuation on short physical input paths

On the terminal path the prepared true state $\mathcal Z$, including both anchor inputs $F,G$, both marks and the bounded memories, has a limit $\mathcal Z_*$. By N347 it satisfies
\[
               d\mathcal Z=V_a(\mathcal Z)\,da+V_c(\mathcal Z)\,dc       \tag{1}
\]
in a buffered state neighborhood. The distinct-end hypothesis follows from difference polarity and the nonidentity of the two projections on the retained component. All the through-chart functions here are **state** coefficients. We do not assume a through relation between $a,c$.

The marked target gives the inverse equations of NBS46-5 with colors exchanged, regular with driver $(a,F(a))$ on that neighborhood. The extra mark $A$ at the input follows by the implicit function theorem from a nonzero component of its ordinary derivative, or by differentiating the corresponding scalar equation. Use the overlapping regular evaluation charts of N347. Thus on an ordinary input path in $D$ the triple has unique analytic continuation up to state-buffer exit. Indeed the inverse ODE has a regular holomorphic driver there. Continue the remaining true equations by identity while the solution is ordinary. If the target hits $L$ at an interior driver position, use NBS46-5 §3 with the two separated ordinary opposite positions $a,B$ at $c$. A small analytic driver disk gives a nonpolar contact preimage, contradicting NRS-2–4. To apply this at a putative first failure, a compact input subpath has bounded driver derivatives and the buffered ODE gives a uniform ordinary existence radius before enforcing avoidance of $L$. This also excludes a failure by infinite switching. In particular the projections on such a chart do not require a freely chosen inverse through a branch value.

We claim that from sufficiently late actual starts, every input path in $D$ of sufficiently small physical length stays in this system, close to the limiting state, with $y$ near $\eta$. Paths can be taken piecewise smooth. The permitted length for a specified neighborhood is a single positive constant for all these starts.

Straighten (1) in the $c$ direction by its analytic local flow $\Phi_s$ with $dc/ds=1$. While $c$ stays in a fixed small disk about $c_*$ and all states in the buffers,
\[
       \mathcal W=\Phi_{c_*-c}\mathcal Z,\qquad
       d\mathcal W=(D\Phi_{c_*-c})V_a\,da .
\]
Thus $\|\mathcal W-\mathcal Z_*\|$ is bounded by the initial error plus a constant times the physical $a$ length, independently of the total $c$ variation. For the $G$ coordinate this gives
\[
       |G(c)-G_0(c)|\le C(\text{initial error}+\text{length}),\qquad
       G_0(c)=[\Phi_{c-c_*}\mathcal Z_*]_G .                         \tag{2}
\]
Here $G_0$ is truly holomorphic on a fixed physical disk through $c_*$. No assertion is made that the flow alone solves the physical identities.

## 2. A barrier in the target disk

By the singleton hypothesis choose an arbitrarily small disk cap about $\eta$ mapping entirely into the specified physical disk. Use the actual fixed determination of $G$ there. The holomorphic difference
\[
                     J(y)=G(\psi(y))-G_0(\psi(y))
\]
does not vanish identically, since that would continue the true anchor through $c_*$ contrary to first-inward maximality as in N347. At least one scalar component is nonzero as a germ. This component has a finite **nonzero** radial limit almost everywhere on the boundary interval. For finiteness use N285, the positive ordinary length and the angular limit argument of NUC44-5 §1. For nonvanishing, along projected Brownian motion the same limit is attained almost surely. A nonzero holomorphic scalar cannot converge to zero on a set of positive probability by the time-changed Brownian polar point test. Countable disk restarts allow use entirely on the cap. Although $G_0$ was defined using the chosen path, this latter test is an independent statement about the single deterministic holomorphic function after fixing that path, not a pivot test on that random path.

Choose radial sides arbitrarily close to either side of $\eta$ with these nonzero limits, avoiding also the arguments of interior zeros. Join their inner ends by a circular arc sufficiently close to the unit circle and missing all zeros. The scalar is bounded away from zero on this three-sided barrier, including the open terminal sides. Before meeting the barrier $c$ stays as near $c_*$ as requested. By shrinking the original target cap the pure $c$ flow stays well inside all state buffers. With the initial error and length sufficiently small, (2) now precludes meeting the barrier, and the bound on $\mathcal W$ prevents any other state exit. This proves the claim for arbitrary desired accuracy. It is immaterial whether the circle component at the start has a smooth physical boundary.

## 3. Short paths and missing length

The area integral $E(r)$ tends to zero by univalence and boundedness of $\psi$ near the circle. For almost every $\xi$ one even has $E(r)=o(r)$. Indeed for every fixed $b>0$ dominate it for $4r<b$ by the integral over the same angular interval of the integrable radial area density integrated over $0<t<b$. Lebesgue differentiation followed by $b\downarrow0$ proves the assertion. A.e. disk restrictions transfer to the actual terminal lifts.

Use an actual sequence of starts with disk positions approaching $\xi$ in a fixed Stolz cone. Such starts exist almost surely. For example condition disk Brownian motion on the exit point and map the disk to the upper half-plane with that point at infinity. In the transformed clock the horizontal coordinate is Brownian and the vertical is a three-dimensional Bessel process, independently, by the $h=\Im z$ transform (the radial part of three independent Brownian motions has this transition kernel by spherical integration of the Gaussian). The ratio of horizontal absolute position to height has tight laws at integer times tending to infinity. Thus its liminf is finite almost surely. This property suffices after transfer to final disk segments.

Connect these starts to the radial line of $\xi$ at the same depth. By area submean, on arcs of fixed aperture in a Stolz cone at depth $u$ one has $|\psi'|\le C u^{-1}\sqrt{E(C'u)}$, so the physical lengths tend to zero. The radial line itself has finite tail length tending to zero almost everywhere by Fubini and Cauchy–Schwarz. Thus for any small $r$ one can reach the input center at depth $r$ on this line from sufficiently late starts with uniformly vanishing length as $r\to0$. Continue horizontally at that depth across the cap, with physical length $O(\sqrt{E(r)})$.

Along any radius in the central angular interval the length from depth $r$ down to $u<r$ is bounded by
\[
             C\sqrt{E(r)}\sqrt{1+\log(r/u)} .                        \tag{3}
\]
Indeed on a dyadic piece $v/2\le t\le v$ use area submean on disks of radius $t/4$ to bound the length by a constant times the square root of the area energy with $v/4<t<2v$ inside $D_r$. Sum by Cauchy–Schwarz and bounded overlap. This proves the graph assertion by §1 and §2 for small enough $\delta$. The paths with fixed starting leg and varying horizontal and radial legs give a single holomorphic graph. This follows from continuous dependence and the local uniqueness of analytic continuation along nearby paths, with uniform buffers on each compact subpath. No continuation through a terminal point has been presumed.

For a measurable set of radii of angular length $l\le r$, the mean length over those radii from depth $r$ to zero has the same bound (3) with $u=l$ up to an absolute constant. For the part below $l$ use the area integral on that rectangle and Cauchy–Schwarz to get mean at most $C\sqrt{E(r)}$. If the set with excessive length has measure larger than $r$, apply this argument first to a subset of length $r$. Otherwise apply it to the entire excessive set. The stated exponential exception follows for any fixed positive length allowance, decreasing $\delta$ if necessary. On the remaining radii there is a true root in a fixed compact ordinary neighborhood at every depth, given by the continuation of $A$. It is active at small depths by compactness. The active multiset has the angular limits of N285 almost everywhere, and zero as an output point is excluded almost everywhere. Hence an ordinary mark is present at almost every such angle.

If both endpoints have singleton impressions the conclusion is available in both directions. If in addition a small angular cap has uniformly vanishing lengths of the physical radial tails as the cap shrinks, §3 gives the full open-side graph there. At almost every input angle in that interval the joint coordinate must end at the circle: an interior limit would supply an ordinary position distinct from the retained mark. To justify the limit and this last comparison even for a reverse link, the graph is bounded on the full open-side cap, and Brownian paths terminating on a smaller interval have these same limits by disk localization. NRS-2–4 apply, since the ordinary and joint physical neighborhoods remain separated. The positive harmonic function $-\log|y(x)|$ is bounded and has zero boundary data almost everywhere there. It extends by harmonic reflection (solve the Dirichlet problem on a half-disk and reflect the data oddly). Thus $y(x)$ extends **in angular coordinates** there, locally unramified by the boundary point lemma. No identification of this conclusion with through-analyticity in the physical coordinates is valid, as NBR43-5 illustrates.

Without the additional uniform length condition, ignoring the exceptional radii would be invalid. Nor does the theorem supply two neighboring marks or singleton impressions automatically. This is a local consequence of the true two-entry equations and their singularities. The global analytical prerequisites have not been justified for arbitrary incident superpositions.
