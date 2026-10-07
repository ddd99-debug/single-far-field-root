# M31: finite complex point jets have no zero surface

Fix \(k>0\), \(d\in S^2\), and finitely many distinct centers
\(a_j\in\mathbb C^3\). Let \(\Omega\subset\mathbb R^3\) be connected
and open and contain the exterior of a ball. For each center,
assume a nonzero complex-valued real analytic root
\[
 r_j^2=(x-a_j)\cdot(x-a_j),\qquad
 r_j(R\theta)=R-\theta\cdot a_j+O(R^{-1})
\]
on \(\Omega\), uniformly at infinity. The dot product is complex
bilinear, and the roots are single-valued on this domain.

For arbitrary finite multiindex sets and complex coefficients,
the exact field
\[
 U(x)=e^{ikd\cdot x}
       +\sum_{j,\alpha}c_{j,\alpha}
                   \partial_x^\alpha(e^{ikr_j(x)}/r_j(x))
\]
has no nonempty embedded \(C^1\) two-dimensional zero patch
in \(\Omega\).

The full statement, proof, and exact branch/PDE/radiation audit
are in FINITE_COMPLEX_POINT_JETS_NO_SURFACE.md. The proof also
treats explicit amplitudes in
\(\mathbb C[x-a_j,r_j,r_j^{-1}]\) with uniform \(O(|x|^{-1})\)
decay. It uses the proved one-variable Ax (SF) theorem with
its original source specified.

This excludes exact finite point-jet realizations with branch
cuts hidden inside an obstacle whenever the exterior and
boundary lie in the stipulated analytic branch domain.
It does not address continuous densities, infinite expansions,
or arbitrary physical scattered fields.

Author candidate complete; native verification NOT_RUN by
this author. The original inverse-obstacle goal remains OPEN.
There was no single-source M31 request; the earlier single
axial complex-source packet is a separate NOT_RUN diagnostic.
