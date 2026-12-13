# Proposition 335. A missing direction forces a connected family spanning the entire interval of arguments

## statement

In Proposition 334 suppose a line spanned by \(v_0\) is missing. Put \(v(\theta)=\cos\theta\,v_0+\sin\theta\,u\), \(0\le\theta\le\pi\), for either perpendicular unit tangent \(u\). In this open semicircle there is a compact connected subset of \(\mathcal R\) meeting **both** imaginary ends \(\arg\lambda=\pm\pi/2\). Its angular projection is a nondegenerate closed subinterval of \((0,\pi)\). Under the additional condition that the first field has only simple ruling roots on this subset, at some point with \(\Re\lambda>0\) one has
\[
  \left|\Re\frac{v'(\theta)\cdot N}{(n+i v(\theta))\cdot N}\right|>1,
   \qquad N=\nabla U_A^+(\lambda(n+i v(\theta))).
\]
Here the gradient is the true limiting gradient. Neither odd real order nor simplicity is automatic.

## proof

Let \(f\) be the smooth real-equivariant defining function from Proposition 334. For each small \(s>0\) use the continuous complex function
\[
 f\big(s n+r e^{i\beta}(n+i v(\theta))\big),\qquad
 (\theta,r)\in[0,\pi]\times[0,L],\qquad |\beta|\le\pi/2.
\]
Choose \(L\) larger than the bound in Proposition 333. The edge \(r=0\) is real and nonzero, while \(r=L\) is outside the divisor. On the other two edges any zeros for arbitrarily small \(s>0\) would limit, after extraction, to a point on the missing line by the uniform vertex exclusion of Proposition 334. Thus the entire lateral boundary is free of zeros for every sufficiently small \(s\).

For \(\beta=0\) the winding of the image of the rectangle boundary about zero is odd. In fact, append to all paths in \(r\) the two return segments of Proposition 334 from the far edge to \(L n\). This homotopy of the far edge adds no zeros, and the two side paths, with the same orientation in the extended radial parameter, are conjugate. Both go between the same two real values of opposite signs. In the oriented boundary the two paths are run in opposite senses, so their argument changes add to twice an odd multiple of \(\pi\), up to overall sign. The other two edges are constant. For every other \(\beta\) the same boundary winding follows by continuous deformation.

Here is the needed elementary continuation argument. The compact zero set in the parameter box has a connected compact subset meeting both \(\beta\)-ends. Otherwise, for some \(\delta>0\) there is no chain of zero points with successive distances less than \(\delta\) joining these ends. Indeed, from chains with mesh tending to zero, one could extract a Hausdorff limit by taking a diagonal subsequence on finite covers of successively smaller mesh. It would meet both ends and be connected, since a disconnection into two compact sets at positive distance precludes such fine chains near the limit. The equivalence classes under \(\delta\)-chains are separated by at least \(\delta\), hence are finite in number and compact. Mark all classes meeting the bottom end, leaving all classes at the top unmarked.

In any fixed horizontal slice enclose the marked zeros in a finite union of small closed grid rectangles inside the base rectangle, with all marked zeros in its interior and all unmarked zeros outside. This is possible by separation, taking also neighboring grid cells if needed. Use the sum of the windings on its oriented boundary edges, with interior edges removed, taking zero for an empty enclosure. This integer is independent of the enclosure since the regions of difference have no zeros, and boundary windings there vanish by subdividing into small cells with images in disks missing zero and cancelling shared edges. By compactness the same enclosure works in neighboring slices, so the integer is locally constant by continuity. At the bottom it equals the odd boundary winding by the same cancellation, and at the top it is zero. This contradiction proves the connected-subset assertion for each small \(s>0\).

Pass to a Hausdorff limit of these compact connected subsets as \(s\downarrow0\). The uniform exclusions persist and the image under \((\theta,r,\beta)\mapsto(v(\theta),r e^{i\beta})\) is the asserted connected family of limiting divisor points.

For fixed \(\theta\) the first field on the ruling is holomorphic in \(\lambda\) on the open right half-plane and extends as a function of that variable through each nonzero imaginary value. For clarity, each circle on the ruling passes through zero with tangent perpendicular to \(n,v\). At a nonzero imaginary value the circle lies in the support plane, so nearby circles on the same ruling still have strict positive second variation of clearance there and positive clearance elsewhere. These properties persist locally in \(\theta\), and under a small translation \(s n,\ s\ge0\), with clearance near the contact increased by the translation in the local wall graph. Thus for nearby \(\lambda\) on either side, the flat volume construction of Proposition 333 works with a coherent local choice of each interior source root matching from the positive side. The small parameter boxes are contractible and the circles never encounter an interior source. Distance from an interior point to any such circle is at least its distance to the wall. This proves holomorphy by differentiation, and smooth dependence on \(\theta\) with all limiting target gradients. The same argument applies at positive real part. The vertex expansion rules out an identically vanishing restriction. Hence each fixed \(\theta\) has only finitely many zeros on the compact annulus in question. Connectedness and the two different end arguments force a nondegenerate angular interval.

In the simple case the first-field zero locus locally is a smooth graph over \(\theta\). In a neighborhood of the compact family, restrict this locus to its simple points. Each connected component there is a single graph over an interval: the tangent vector with \(\theta\)-component one is smooth, its maximal integral curves are open in the locus by the graph charts, and \(\theta\) increases at unit speed on each curve. The connected family belongs to one such graph. Its argument changes by \(\pi\) between two points at angular distance strictly less than \(\pi\). At an interior intermediate point the absolute derivative of the argument exceeds one, and that point must have strictly positive real part since the end arguments are extrema. Differentiating the field equation on the graph gives
\[
 \lambda'/\lambda=-i\,v'\cdot N/((n+i v)\cdot N).
\]
Taking imaginary parts proves the formula.

# Proposition 336. A sharp geometric test for angular coverage and the imaginary alternatives

## statement

Odd order in the support tube, even for a smooth strictly convex enclosing real wall with a compact complex divisor in the sense of boundedness in every such tube of a fixed inner ball, permits an open gap of orientations and simple contact arcs with the strict derivative excess of Proposition 335. This is a countertest to a geometric implication, with no claim of a physical field.

## proof

Use Proposition 281 with the unit inner ball, support \(y=e_1=n\), and any sufficiently large \(M\). On the positive support ray there is one simple crossing. The entire divisor \(F_M=0\) restricted to each open support tube is bounded, since \(D=(1/2,-1/2,0)\) is strictly inside the unit ball, and every escaping circle must approach \(D\) by that proposition.

Write \(c=v\cdot e_2\), \(C=1+i c\), \(Z=y+\lambda(n+i v)\). On this ruling \(Q_y=0,\ Q_D=1/2+C\lambda\), and the equation is exactly
\[
               C^2\lambda^2-\bar C\lambda-1/4=0,\qquad
      \lambda_\pm=\frac{\bar C\pm\sqrt{2(1-c^2)}}{2 C^2}.
\]
The signs of the real parts are those of
\[
             1-3t\pm\sqrt2(1-t)^{3/2},\qquad t=c^2.
\]
Both are strictly decreasing on \([0,1]\). The minus expression starts negative and the plus expression vanishes at \(1/2\). Thus only the plus branch on \(|c|\le1/\sqrt2\) is possible. Every one of its roots belongs to the limiting set: for strict positive real part use the simple-root continuation after translating the ruling by \(s n,\ s>0\), which gives actual points in the tube, and take limits for the end values. The projection misses open arcs around both \(e_2\) and \(-e_2\). The roots on the remaining arcs are simple, with conjugate purely imaginary values at the two ends of either arc. At \(c=0\) one has
\[
              \partial_c\arg\lambda_+=-2-1/(1+\sqrt2)=-(1+\sqrt2).
\]
There \(|dc/d\theta|=1\). Thus a bound of one on the absolute angular derivative would require extra input, even for such complete almost round real walls. In particular it cannot follow from the support-tube geometry plus conjugation, boundedness and odd real order.
