# Proposition 396. The ruling test on all real continuations, including different paths into a common fluid cavity

## statement

Start with the single measured total at the real end. Take any real analytic germ obtained by continuation along a path in real space from that end, centered at \(c\). Denote its maximal concentric real open ball of single-valued solution by \(B(c,R)\). Then \(0<R<\infty\), and some point \(y\) of that sphere fails to admit extension from the ball. At **each** such point, with \(n=(c-y)/R\) now pointing inwards, there is a real unit \(v\perp n\) such that along
\[
                   Z=y+\tfrac b2(n+i v),\qquad |R-b|<R,              \tag{396.1}
\]
no holomorphic transverse graph carries an extendible analytic trace on the adjoining ball side. The converse holds: if at a sphere point every \(v\) admits such a trace somewhere in (396.1), the germ extends through that real point.

At almost every real center these tests can be made simultaneously on all sheets reached there, with a unique real failure for each sheet. Two different germs at the same center are not identified. The conclusions hold, in particular, for either physical continuation to any common fluid component of two bodies giving the measured column.

## proof

Concentric solutions agree on overlaps and glue. An infinite radius would give an entire solution, hence by reverse continuation the entire solution equals the prescribed total at the real end. Subtracting the plane would give an entire outgoing field, impossible by whole-space uniqueness and the nonzero plane trace. If every point of the limiting sphere admitted continuation from the ball, the collar argument of Proposition 388, here using the interior portions of small balls, would enlarge the concentric ball.

The relevant complex radius is now the **maximum** distance from \(c\) on the characteristic circle. With \(X=Z-c\) it equals
\[
           M_c(Z)=\big(|X|^2+\sqrt{|X|^4-|X^2|^2}\big)^{1/2}.
\]
For \(M_c(Z)<R\), the ordinary interior Green formula on any intermediate sphere defines a holomorphic element by continuing all the kernel roots from \(c\). Indeed this open complex set for any radius is star shaped under real contraction about \(c\) and contains no zero of a distance to a point on or beyond that radius. The formula agrees with the old solution at real interior points and the choices of intermediate radii agree by identity. In the coordinates \(a,b,z\) of Proposition 387 the maximum on \(z=0\) equals \(\max(|R-a|,|R-b|)\). On each compact part of (396.1), \(M_c(Z)\le |R-a|+C|z|^2\) locally by the strict separation at \(a=0\). Thus the wedges (386.1) are available. Proposition 386 and the propagation argument of Proposition 387 apply along the disk \(|R-b|<R\), with just this one ball determination. If one such trace is available for every \(v\), use (387.2) about \(y\) with the first coordinate in direction \(n\). For fixed \(0<\lambda<R/3\), all points \(y+\lambda n+i\lambda w\), \(w\perp n,\ |w|\le1\), have maximum distance \(R-\lambda+\lambda|w|\). As before the rim is covered by the continuation assumption. Small shifts into the ball permit the whole auxiliary wave cone, since the maximum distance decreases at a positive real shift in direction \(n\). This proves extension. Conversely, extension at \(y\) supplies such traces for small positive \(b\).

For the simultaneous assertion use a countable cover of the continued real germs by regular elements on open balls, as in Proposition 391 with real chains. Work in a smaller concentric subball of one such element. For any two centers in the subball the two maximal balls overlap on a nonempty open part of this element, and their intersection is convex. The solutions therefore agree on the full overlap. To ensure this, take the subball with radius less than one quarter the chart radius, so that the old chart supplies the requisite concentric neighborhoods at both centers. Each maximal radius is 1-Lipschitz on the smaller ball by inclusion and agreement. If \(y\) is a failure for \(c\), then \(R(c')\le |c'-y|\) for all these nearby centers on that chart, for otherwise the solution at \(c'\) would extend through \(y\). At differentiability points equality at \(c\) gives \(\nabla R(c)=(c-y)/R(c)\), hence uniqueness. Countably many smaller charts suffice, since the continuation chains can end in arbitrarily small basis balls containing a given center well inside. For the last assertion, connectedness of each own exterior supplies its path from the real end even where the joint exterior path is unavailable.

# Proposition 397. Persistent tangencies on arbitrary continued balls, without a reach bound

## statement

In Proposition 396 take almost every center, simultaneously for all the continued germs. For every singular direction on the interior portion (396.1) the conclusions of Propositions 389–391 hold on the ball determination: a reached zero of a not identically characteristic analytic surface germ requires proper intersection, a characteristic family, a location on a countable union of real analytic arcs and points, and finite nontrivial branching with some other trace missing. In this statement the test on countably many specified charts of Proposition 389 also holds for every \(v\), before restricting to singular directions.

Off a countable set of real failure **locations**, the real arc and fractional transport conclusions of Propositions 393–395 hold with the curvature condition and the line region changed to
\[
                n\cdot Y''(0)\le 1/R,\qquad |R-b|<R .
\]
In particular if all singular directions are covered, the field on this sheet has the same nonintegral real-edge expansion (395.1). No lower bound on reach of a failure set or on the angular size of its normal directions is needed.

## proof

We give the different incidence and measure argument needed for interior balls. Work in a center subball of Proposition 396 for one continued element. For every center \(c\) and every selected failure \(y\) of its maximal ball we have
\[
              |c-y|\le |c-y'|,\qquad
              n\cdot(y'-y)\le |y'-y|^2/(2R)
\]
for every failure \(y'\) selected in that chart. The reason is agreement of the solutions on their open ball intersection. Interchanging the centers gives
\[
                    (c'-c)\cdot(y'-y)\ge0 .                           \tag{397.1}
\]
Use the midpoint \(p=(c+y)/2\) as parameter for the set of all these pairs. Both \(c=C(p)\) and \(y=J(p)\) are well defined and 2-Lipschitz on that set by (397.1), even before selecting a unique failure. To justify density arguments one can take the closure of the parameter set, extending both maps there by continuity. The inequalities persist, with radii bounded below by the original chart clearance. Extend the maps Lipschitzly to local Euclidean neighborhoods with \(C+J=2p\). Almost every parameter in the closed set is a density and differentiability point. Exceptional parameters have null images in center space since \(C\) is Lipschitz. Write \(D=dJ\), so \(dC=2I-D\). At those parameters
\[
              n\cdot D u=0,\qquad
                   2u\cdot D u\ge |D u|^2                            \tag{397.2}
\]
for every real variation \(u\). The normal equality follows from the two opposite quadratic bounds, since \(n\) varies Lipschitzly. The other assertion follows from (397.1), approaching along every direction.

Use the line incidence systems of Proposition 389 with \(Z=y+\lambda m,\ 2\lambda=b\). The only rank assertion needing replacement is (389.5) when \(B\ne0\). Choose \(u=e+\xi v\) in the midpoint parameter with \(v\cdot D u=0\). This is possible by (397.2), since \(v\cdot Dv=0\) implies \(Dv=0\) and then \(v\cdot De=0\). Write \(D u=Q e\), so \(0\le Q\le2\). The \(e\)-component of the variation of \(n=(c-y)/R\) is \((2-2Q)/R\). The free circle variation gives \(i\lambda B\) and the chosen midpoint variation, after adjusting the circle variation, gives
\[
                    B\big(Q+\lambda(2-2Q)/R\big).
\]
These are real independent. Indeed \(|R-2\lambda|<R\) gives \(\Re(1/\lambda)>1/R\), so
\[
              Q\Re(1/\lambda)+(2-2Q)/R>0
\]
by checking the endpoints \(Q=0,2\). Thus elimination of the circle parameter and the density argument in Proposition 389 give a null set in midpoint space, and therefore also in center space. For the countably many fixed lines previously discarded, each complex null line contains at most one real point \(y\). All associated centers are in the real two-plane through this point in the real and imaginary directions of the line, a null set. This also treats the locally discrete exceptional parameters even when a single normal supports a flat piece.

The remaining incidence analysis and the graph equation of Proposition 390 use the same complex linear coordinates. In that argument replace the differential of the exterior minimum by the differential of the **negative** interior maximum. On the indicated line it is again \(\Re(m\cdot dZ)\). All wedges for the scaled calculation are thus available. The countability argument in Proposition 391 applies since each regular ball element itself is reached from the one real end. Its holomorphic interior Green extension is reached by contraction, so there is no additional choice of sheets there. This proves the first part.

For the real arc argument discard the isolated points of intersection of each real curve chart with the set of all failure locations in the given center subball, and the other countable exceptions as in Proposition 393. At remaining locations use the interior quadratic inequality above along an approaching sequence of failures. It gives \(n\cdot Y''(0)\le1/R\). In (393.2), \(\Re\alpha_+(0)\ge-1/R\), so the possible root \(b=-2/\alpha_+(0)\) is outside the open disk \(|R-b|<R\). The coefficient \(h\) is therefore nonzero along the path of Proposition 394, which may here be taken inside that disk down to zero. The fractional Goursat integral and analytic remainder argument are unchanged. The final wave inversion in Proposition 395 takes place on the small inward disk of Proposition 396 and uses the same estimate (395.2). This proves the asserted real expansion if there is coverage. All parameter sets and chart systems used here require at most countably many choices, giving the simultaneous conclusion.

# Proposition 398. Smooth physical faces and transverse crossings forbid even a single reached ramified trace

## statement

In Proposition 397, if the real solution is smooth up to a failure \(y\) from the maximal ball, **no** singular direction there can have the specified analytic zero contact on (396.1), even from just one branch. The almost-every-center qualifier is retained.

In particular the following hold for a fixed original solution, or the two true solutions in a distinct equal-column pair.

1. At surface-almost every point \(y\) of an own wall where the field fails to extend analytically, there is a direction \(v\) tangent to the wall for which the analytic trace contacts in Proposition 397 are impossible on the whole small inward-ball ruling, with \(n\) pointing into the fluid. One can take any fixed strict collar radius below the tubular radius of that wall.
2. At arclength-almost every failure \(y\) on a transverse intersection exposed to the unbounded joint fluid, take angular-almost every unit \(n\) strictly between the two outward material normals in their plane. There is a \(v\perp n\) with the same exclusion on a portion (396.1) of positive radius. At this crossing, failure means that the common field on the local union of the two fluid sides fails to extend through \(y\). Both quadratures may have arbitrarily high finite orders of vanishing.

One may test analytic surfaces reached from any other part of the true common measured germ, subject to the same open-side trace identity. Analytic extension of a wall to the requisite point is not asserted.

## proof

First fix a maximal ball from Proposition 396 with center \(y+Rn\), and a failure smooth from that ball. For a prescribed parameter \(|R-b|<R\) take a smaller internally tangent ball with center \(c'=y+r n,\ 0<r<R\) and \(|r-b|<r\), possible by strictness. The solution is smooth up to its entire closed ball since only \(y\) is on the first sphere. Extend it smoothly to a compactly supported function in real space, using its boundary jets, and apply \(L=-\Delta-k^2\) to that function. The resulting compact smooth density is supported outside the open smaller ball and vanishes to every order on the sphere. For the extension one may use a normal Taylor series outside the sphere with a cutoff on each term of degree \(j\), equal to one near zero and supported so close to zero that the \(C^{j-1}\) norm of that term is below \(2^{-j}\) for \(j\ge1\). This realizes all the jets and can be cut off at a fixed distance.

The outgoing potential of this density equals the compact function by whole-space outgoing uniqueness. It represents the complex ball determination on \(M_{c'}(Z)<r\). At bounded targets in this region each fixed derivative of the kernel is bounded by a fixed inverse power of the distance from the source point to the characteristic circle, up to a constant on the compact source support. Indeed with \(p\) the axial and \(q\) the cylindrical distance relative to \(Z\) as center and \(\Im Z\) as axis, the squared modulus of \((Z-x)^2\) is
\[
            ((q-|\Im Z|)^2+p^2)((q+|\Im Z|)^2+p^2).
\]
The first factor is squared distance to the circle and the second is no smaller, also in the real limit. For a source point outside the ball the distance is at least \(|x-c'|-r\). Flatness therefore gives uniform bounds for all complex derivatives up to this line point. The smaller ball determination agrees with the original one by identity: its complex region is included in that for the larger ball by the circle condition and ordinary ball inclusion.

A ramified continuation in Proposition 390 with a genuinely fractional term is incompatible with these bounds. In the adapted local chart take the first nonintegral power with nonzero analytic coefficient, multiplying by the regular nonvanishing factor there if necessary. If the coefficient vanishes at the selected point, take fixed derivatives in \(s,b\) so that this first coefficient becomes nonzero there. An integer derivative in \(a\) of order just above the first fractional exponent is then unbounded on the positive \(a\)-axis, which lies inside the smaller ball's complex region for this chart. Indeed the inward differential there is unchanged by replacing \(R\) by \(r\). This contradicts the derivative bounds. Propositions 396–397 now give the exclusion, without any need to cover the other singular directions.

For part 1 take real balls tangent from the fluid within a strict tubular collar. At a failure point the ball solution is the physical one and its radius is maximal, since a larger concentric solution would continue it through that point. The map \((y,R)\mapsto y+R n(y)\) in that collar is a local diffeomorphism. Therefore for almost every such \(y\) the result applies at almost every collar radius. Singularity or regularity of a direction is independent of that radius: the balls are nested and have agreeing determinations and overlapping portions of the same line. Propagation of Proposition 387, in the interior version, gives the assertion on their union. The same overlap transfers any proposed contact, since its strict line inequality holds in some slightly smaller radius as well.

For part 2, transversality gives local coordinates with the two smooth surfaces the coordinate faces and their local common fluid the open quadrant. Exposure makes this quadrant part of the unbounded common fluid after shrinking. The fields agree there by the true outgoing identity. Thus they define one field on the union of these two **local** open fluid sides. Their jets at each point of the seam agree by taking limits from the open quadrant. Each is smooth on its own closed side. For \(n\) a strict positive normalized combination of the two normals, all nearby points \(x\) in both closed materials satisfy
\[
                        n\cdot(x-y)\le C|x-y|^2
\]
by the smooth defining functions, with locally bounded \(C\) on compact angular subintervals. Sufficiently small balls of center \(y+Rn\) and radius \(R\) are therefore inside the local fluid union, with only \(y\) touching the two closed materials simultaneously. The field is smooth up to the ball, and a larger concentric solution would extend the common field by identity in the connected local union. These are real continuations from the end.

Parametrize the seam by arclength locally and take polar coordinates in its normal plane. The map sending arclength, angle and positive small \(R\) to \(y+Rn\) is locally a diffeomorphism, since its Jacobian in an orthonormal normal frame has absolute value \(R(1+O(R))\). Exhaust by countably many local charts and compact angular subintervals. Pulling back the exceptional null set of centers and applying Fubini gives part 2. No condition is needed on the other components of the joint fluid.
