# Proposition 333. Boundedness throughout a complex tube of a supporting plane

## statement

Let \(y\) be the unique support point of a true physical reference \(A\) in direction \(n\), with strictly positive normal curvatures there in the convention of Proposition 260, and \(d\cdot n\ne0\). Translate \(y\) to zero, normalizing the known plane phase. Write \(z=X+iV\), and \(V_T=V-(V\cdot n)n\). In the entire convex tube
\[
                     \mathcal T=\{n\cdot X>|V_T|\}
\]
the actual physical pair from the real end is single valued and holomorphic, with its ordinary conjugation symmetry. The union of its common complex hypersurfaces in this tube is bounded. The same bound holds uniformly for frames approaching this support frame with the same hypotheses. The limiting hypersurface points in the finite tube closure are simultaneous zeros of the true one-sided fields. The limits of the fields and all fixed derivatives are continuous there.

## proof

The minimum of \(n\cdot x\) on the real characteristic circle of \(z\) is \(n\cdot X-|V_T|\), including the real singleton. No circle in the tube meets the closed material. The tube is convex and includes the real open half-space. Thus for every source the continued root is specified by its real positive values, with the two fundamental solution signs using that same root. This gives the stated pair, interchanged under conjugation of argument and value.

For the finite closure one may use the smooth extension flat at a genuine wall in the following precise sense, as in Proposition 269. Continue the scattered solution as a smooth function through the wall, cutting off deep inside. Applying the Helmholtz operator gives a smooth compact material density vanishing to all orders at the wall. Its signed outgoing or incoming volume potential represents the scattered wave by uniqueness on real space and then on the tube. On bounded target sets each fixed derivative of a kernel is bounded by a fixed inverse power of distance to the characteristic circle. In coordinates parallel and perpendicular to \(V\), the absolute squared-distance polynomial factors in modulus as the distance to the circle times \(\sqrt{(r+|V|)^2+s^2}\), with \(s\) axial and \(r\) cylindrical distance from the center axis. This is at least the squared distance to the circle. For material source points the latter distance is at least the depth below the support plane. The flat density is bounded by every power of this depth since it is bounded by every power of distance to the wall. Dominated convergence gives continuous limits, also for all fixed derivatives. At each strictly interior material source the root extends locally to the tube closure without ambiguity since the circle misses the point and the nearby tube is convex. These estimates also apply along straight segments to the real vertex.

Suppose a sequence of common hypersurface points in the tube escapes to infinity. By Proposition 256, after taking a subsequence \(R_j=|z_j|\to\infty\), \(z_j/R_j\to w\), \(z_j^2/(2R_j)\to t\), with \(w^2=0,\ |w|=1\) and \(t\) in the convex hull of \(w\cdot\partial A\). In particular the real line \(\ell=\{x:w\cdot x=t\}\) meets the closed convex hull of the material. Every point of \(\ell\) belongs to the closed supporting half-space \(n\cdot x\ge0\). Indeed
\[
            (z_j-x)^2/(2R_j)\longrightarrow t-w\cdot x
\]
in \(C^1\) on compact real sets, with real rank two of the limiting differential. The real implicit function theorem gives nearby points of the actual characteristic circles, hence the half-space assertion. The whole line must therefore be parallel to the support plane and contain the unique supporting point zero. It is not parallel to \(d\). The positive curvature and the outward parallel shifts of this line satisfy exactly the isolated exterior-tangency and accessibility hypotheses of Proposition 260, a contradiction. For varying frames take a limit frame and run the same argument in the original fixed coordinates, using the convergence of the supporting half-spaces. This proves the assertion. No such boundedness of the simultaneous zeros of codimension two is used.

# Proposition 334. A conjugate-path obstruction at each support ray of odd real order

## statement

Use Proposition 333 and \(q_A(0)\ne0\). Let \(\mathcal D\) be any conjugation-invariant effective divisor of common hypersurfaces of the actual pair in \(\mathcal T\), for example the reduced common hypersurfaces, or a conjugation-stable selection of their irreducible components. Restrict to the positive real support ray \(s n,\ s>0\). Suppose the sum of its intersection orders with this divisor is odd. Orders here are the zero orders of local defining functions of the divisor restricted to the complexified ray. Define the closed set of limiting ruling points
\[
 \mathcal R=\{(v,\lambda):\ v\perp n,\ |v|=1,\quad
     \Re\lambda\ge0,\ \lambda\ne0,\quad
                   \lambda(n+i v)\in\overline{\mathcal D}\}.
\]
Here the closure is of the support of the divisor. The set is compact and bounded away from \(\lambda=0\). Every such point is an ordinary one-foot contact in the sense of unique tangency and strictly positive second variation, with both actual values zero. No simplicity of the root is claimed.

For **every** continuous real function \(\beta(v)\in[-\pi/2,\pi/2]\) with \(\beta(-v)=-\beta(v)\), some point of \(\mathcal R\) has \(\arg\lambda=\beta(v)\). In particular there is a strictly positive real ruling root. If an unoriented tangent line is missing entirely from \(\mathcal R\), there must also be a purely imaginary ruling root on a different line. If there are no purely imaginary ruling roots, every tangent direction occurs with \(\Re\lambda>0\).

## proof

At \(s n+\lambda(n+i v)\), \(s\ge0,\ \Re\lambda\ge0\), the minimum support height of the circle is \(s\). Uniformly at the vertex the first field has the expansion
\[
               q_A(0)(s+\lambda)+O((s+|\lambda|)^2)
\]
by Proposition 333 and the Dirichlet trace. Since \(|s+\lambda|\ge(s+|\lambda|)/\sqrt2\), all nonzero small arguments of this kind are excluded. Boundedness and compactness now follow from Proposition 333. The support-ray intersection order is well defined and finite by the same exclusion and local analyticity; no interval of the ray can be in the divisor, by continuation to large \(s\). At \(s=0,\lambda\ne0\) the circle passes through zero and lies in the closed outward half-space, with no other possible contact. Strictly positive wall curvature gives positive second variation of clearance even when the whole circle is in the support plane, by adding the wall curvature in the tangent direction to the nonnegative second derivative of the height. Both field values vanish by continuity.

We justify the real sign used for the divisor. One may choose a smooth function \(f\) on the tube, locally equal to a smooth nowhere zero factor times each local holomorphic defining equation with its multiplicities, and satisfying \(f(\bar z)=\overline{f(z)}\). Indeed the local equations with nonvanishing ratio functions define a complex line bundle and a section. Conjugation acts antilinearly, interchanging charts with their conjugates, by invariance of the divisor. Explicitly one can include for each local equation \(g\) the chart with equation \(\overline{g(\bar z)}\) and conjugate the local fiber coordinate between those charts. The ratio transition functions make this action consistent and involutive. Choose any smooth connection by patching local trivial connections with a partition of unity, and average with its conjugate to preserve this real structure. Parallel transport a nonzero real vector from a real basepoint on the straight segments to every point in the convex tube. This smooth nowhere vanishing frame respects conjugation by uniqueness of the ordinary differential equation. Expressing the section in the frame gives \(f\). Along a real ray a zero of intersection order \(j\) changes sign by \((-1)^j\), since the smooth factor is nonzero and the resulting function is real. This argument needs no global holomorphic logarithm or square root of a divisor.

Fix \(s>0\) sufficiently small. At \(s n\) and \(L n\) for large \(L\), \(f\) is real nonzero with opposite signs. For unit tangents \(v\) use the path
\[
             z=s n+r e^{i\beta(v)}(n+i v),\qquad 0\le r\le L.
\]
At its far endpoint move the real base from \(s n\) to \(L n\), then reduce \(r\) back to zero. The entire path is in the tube. The final two pieces lie outside the divisor for \(L\) large, since at the first of these pieces the norm of the complex tangential component is \(L\), and on the last the real normal coordinate is at least \(L\).

If the first pieces all avoided the divisor, this would be a continuous family of nonzero complex paths \(f(z)/f(s n)\) starting at one and ending at the same negative number. The argument lifted continuously from zero along the paths has endpoint an odd multiple of \(\pi\), locally constant and hence constant on the connected unit tangent circle. But the path for \(-v\) is the conjugate path, forcing the endpoint argument to be its own negative. This contradiction supplies a divisor point on a first piece. Pass to \(s\downarrow0\) using compactness and the uniform vertex exclusion. This proves the claim for every such \(\beta\), including \(\beta=0\).

For a missing line spanned by \(v_0\), take a perpendicular unit tangent \(u\). The odd continuous functions
\[
          \beta_j(v)=\frac{\pi}{2}\max(-1,\min(1,j v\cdot u))
\]
force a purely imaginary root off the missing line, since the compact projection of \(\mathcal R\) misses both \(v_0\) and \(-v_0\). Conjugation accounts for both orientations of any present line. This proves the final assertions.

For a strictly nested competitor its own separating real wall has odd transverse count on a generic escaping ray from an inner point. The order in this proposition is for a **complex divisor** in the tube. Other real sheets of the same divisor can contribute, and a choice of just one desired real wall has not been justified. Also the purely imaginary alternative belongs to the true one-sided contact set and cannot be dropped.
