# N125. Reverse occupation on coincident zero branches

Use the actual first inward Green case of NMX-1,2,4,6. Denote its axial surface by \(Y\), its Green function with logarithmic pole at physical infinity by \(g\), and the normalized marked common zero surface by \(S\). The two odd labels \(x(z),y(z)\) of a physical cycle continue throughout \(S\), with projections \(a,c\) respectively. They do not have to realize the height of the cycle. Use all components reached from the real physical arcs, identifying an identical marked germ on the same normalized branch only once. There can be different homology labels with identical fields, as in NMX-8.

The following is a bound for **all such repetitions combined**. It requires no kernel injectivity for the period representation. It applies to either one of the two odd labels. It does not charge a general moving even mark.

## A projected bound for the potential

Take a finite disjoint choice of compact subarcs carrying a restriction \(\nu\) of the real charge in NMX-4 of mass still \(>4\pi\). This is possible by regularity and the strict inequality. Use regular accessible pieces away from critical points, with disjoint projected real subarcs in the signed section and only the designated physical determination on each. They lie on the actual outer wall or in true analytic entrances of the inner wall. In particular both projected points of a charged pair have **one and only one lift each** on \(Y\). For the outer wall this uses the unique physical exterior. At the inner wall only the true entrance is attached on the first inward surface; sheets returning to that same plane point without gluing are not added as further points over the wall.

Let \(v\) be the minimal potential of \(\nu\) on \(S\), with convention \(-\Delta v=\nu\), defined by increasing Dirichlet Green potentials on an exhaustion. The function
\[
                    m=\min(g(x),g(y))
\]
is positive superharmonic on \(S\), and \(-\Delta m\ge\nu\). Indeed the two functions are harmonic and on the chosen arcs their equal values and opposite normal derivatives give exactly the real charge \(2|\partial_n g|\,ds\) by NMX-4. This does not require that \(m\) agree with the price away from the arcs. Thus \(0\le v\le m\).

At a regular point of projection to \(a\), write \(c=C_z(a)\) for the projected analytic germ on the zero curve, without retaining the cycle. For each fixed lift \(x_0\in Y\) over \(a_0\) and each such germ \(C\),
\[
       \sum_{\{z:\ x(z)=x_0,\ C_z=C\}}v(z)\ \le\ g(x_0).                \tag{1}
\]
Ignore the countable set of critical values of the projections, which is immaterial in the area calculation. Equality of the **projected zero germ** suffices. In particular \(y(z)\) need not be the same in this sum. The analogous estimate holds with \(a,c\) interchanged.

### Proof

It suffices to take a finite subset of the summands. Starting at them, lift a single planar Brownian motion from \(a_0\) in the \(a\)-projection, killing each lift at its own lifetime. This is the usual conformal clock; one can first restrict every lift to relatively compact regular regions and exhaust. A planar path avoids the countable exceptional critical values almost surely. Until the shorter of any two lifetimes the projected \(c\) germs are identical by uniqueness of analytic continuation along a path. The \(x\) lifts also agree by uniqueness on \(Y\). Two different initial points of \(S\) cannot have the same surviving lift in \(S\) at any positive time, by reversing the path.

In this clock each \(2v(z)\) is the expected local-time integral of the charged measure until killing for Brownian generator \(\Delta/2\). In detail, on any smooth compact piece of projected supporting arc it is the ordinary symmetric curve local time, in the signed-distance coordinate, times \(2|\partial_n g|\), counted only on the designated lift. This follows by smoothing the line measure in a signed normal coordinate and the Dirichlet Green occupation formula, or by the two-sided Itô formula. The difference of normal derivatives of \(m\) is \(-2|\partial_n g|\), so its drift there is minus **half** this integral. The same formula on exhaustions gives the potential by monotone convergence of stopped local times. Endpoints contribute nothing by point polarity. These statements use the \(a\)-plane measure, since the surface Laplacian times area and the occupation rule are conformally invariant with the stated change of clock.

Let \(\tau\) be the first hit of any charged support by any surviving lift. Before that time there is no contribution. One may use finite compact stopped regions containing the supports, then let the regions exhaust. If there is no hit the sum is zero on this path. At a hit, every surviving path has the same projected pair, hence has **both** odd lifts equal by uniqueness above these two physical points. From \(\tau\) on, as long as any path survives, all the surviving paths have these same two transported lifts. The common motion of the pair continues until the last lifetime. This can be seen by gluing the lifts on their common stochastic intervals, switching at the death of the chosen representative to any remaining one. No decision based on the future is needed. For a finite family this requires at most finitely many switches.

The sum of the future charged local-time integrals is dominated by the full tie local time of \(m\), weighted by the jump of its normal derivative along this common motion. At each physical charge hit there is just one designated point over the given \(a\) in the support. By reverse uniqueness at most one surviving path can be there. Regardless of whether the other paths are on a differently marked germ, the joint increments of \(g(x),g(y)\) are the same and the tie has exactly the required weight. This domination also follows directly from the local time of the continuous scalar martingale \(g(x)-g(y)\) on regular charts, since its normal derivative on a charged arc has modulus \(2|\partial_n g|\). Other ties only increase the available local time. Tanaka's formula and nonnegativity of the minimum bound the conditional expected sum by \(2m(\tau)\). One first localizes before the last lifetime, with continuation on any surviving chart at a switch, then uses nonnegative convergence for local time. Killing creates no extra positive charge.

Up to \(\tau\) the common \(g(x)\) is a nonnegative local martingale from \(g(x_0)\), stopped if all lifts have died. Optional stopping by localization and Fatou gives \(\mathbb E[{\bf1}_{\rm hit}m(\tau)]\le g(x_0)\). Combining the two bounds proves (1) for each finite subset, and the countable sum follows. The proof uses the nonanticipating coupling for evaluating the potentials; the forward paths used next are a separate coupling.

## Consequence for true terminal singularities

Suppose an event of terminal paths with \(g(x)\to0\) has the following property. For almost every fixed \(x_0\) and a common future Brownian path on \(Y\) started there, all successful lifts on \(S\) with this odd label have a single projected opposite germ almost surely, on the event that any succeed. Then
\[
                    \int_S \Pr_z(\text{event})\,d\nu(z)\le 2\pi .     \tag{2}
\]
The event is assumed unchanged by dropping a proper initial segment. One sufficient example is the simple nonextendible Abel terminal of NMX-7 at the odd label, with the common terminal chart and holomorphic remainders specified there. At such a terminal the equality of opposite germs follows on the tail and thus at the starting point by reverse continuation. Different homology labels of the identical opposite germ need not be distinguishable. A single common chart for two successes is necessary in this application of the two-root proof.

To check (2), the occupation density starting from \(\nu\) on \(S\) is \(2v\) times area. In NRS-1, keep this density instead of replacing it separately on every lift. For fixed \(x_0\) conditional expectation and (1) give
\[
 \sum_{z:x(z)=x_0} v(z)\Pr_z(\text{event})
   =\mathbb E_{x_0}\sum_{z:x(z)=x_0} v(z){\bf1}_{\rm success}(z)
   \le g(x_0).
\]
Indeed on each synchronized future all terms that occur are covered by a single choice in (1). The change of variables of the logarithmic occupation integral then bounds (2) by the limit inferior of
\[
     \frac1T\int_{e^{-T}<g<1}\frac{|\nabla g|^2}{g}\,dA .
\]
It is at most \(2\pi\): for finite Green exhaustions the integral is \(2\pi T\) by flux across ordinary levels, and interior convergence followed by Fatou gives the claimed upper bound for \(g\). The clock lower bound is exactly the stopped \(-\log g\) calculation in NRS-1.

The opposite odd label gives another \(2\pi\). Hence in the Green case of NMX the full mass \(>4\pi\) forces a positive measure of paths outside these two classes. **Repeated cycles yielding the same projected germ on one active odd label cannot by themselves supply the deficit.** Price zero does not automatically give either event. Even handles, multiple terminal lifts or failure of the common terminal representation remain uncharged. Nothing here covers a parabolic continuation or replaces the two-hole data for an inner torus.
