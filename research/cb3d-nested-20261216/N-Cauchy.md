# N133. All polynomial periods of the weighted profile on the inward surface

Use the disk and the first inward surface of N129 and N131. Take an exterior point \(T\) and a smooth closed Jordan disk \(K'\) slightly larger than \(K\), disjoint from \(T\). The entire discussion is in finite coordinates. Put \(M=\pi^{-1}(\operatorname{int}K')\), \(F(s)=Y(s,T)\), \(Y(s,t)=\sqrt{s-t}\,W(s,t)\), with the cosine determination and sign local system as in N131. For each compact one-cycle \(\gamma\) on \(M\) with coefficients compensating that sign, and every polynomial \(P\),
\[
                       \int_\gamma P(s)F(s)\,ds=0 .                    \tag{1}
\]
Here and below \(s\) denotes the projection in the integrand. The same conclusion holds with \(T\) replaced by any other point exterior to \(K'\) and \(F(s)\) replaced by its corresponding trace. No injectivity, finite topological type or Green function is needed for \(X\).

## Proof

Use a finite piecewise smooth representative. Write \(a\) for a second point outside \(K'\) different from \(T\), and move \(c\) in a small punctured disk about \(T\). By §1 of N131 the period of **each** of the two Riemann kernels against \(dF\) vanishes. For the companion kernel in (2) of N129 we have
\[
 R_c=-\pi^{-1}\log(-\zeta)+C+
       \sum_{n\ge1}\frac{[k^2(a-T)(s-T)/4]^n}{n!}I^n h(-1)+o(1),
 \qquad
 \zeta=\frac{(a-s)(T-c)}{(a-c)(s-T)} .                               \tag{2}
\]
Use the logarithm of a fixed sector of approach and analytic logs of \(a-s,s-T\) on the disk. A different common branch adds a multiple of the regular kernel which also has zero period. To justify (2), the zero term follows from the hypergeometric logarithm at \(-1\), with an \(O(|\zeta|(1+|\log\zeta|))\) remainder on bounded angular sectors. For \(n\ge1\) integrate the logarithmic germ from the original zero to its endpoint, with weight \((-1-\zeta-v)^{n-1}/(n-1)!\). The integrable logarithm and the shrinking arcs give convergence to the indicated value, with bound \(C_1 C_2^n/(n-1)!\) uniformly on the projected cycle. This also gives normal convergence of the series for bounded \(a\) and proves that the displayed sum is entire in \(a\).

The constant terms against \(dF\) have zero period by the sign convention. The two nonconstant logarithms are \(\log(a-s)-\log(s-T)\). Integrating by parts on the sign cycle gives
\[
       \int_\gamma \big((a-s)^{-1}+(s-T)^{-1}\big)F(s)\,ds
        =\pi\int_\gamma\sum_{n\ge1}
             \frac{[k^2(a-T)(s-T)/4]^n}{n!}I^n h(-1)\,dF(s).
\]
Consequently \(\int_\gamma (a-s)^{-1}F(s)\,ds\) on the exterior of \(K'\) agrees with an entire function. It tends to zero at infinity. Liouville's theorem and its Laurent expansion give (1). The primitive proof of N131 §1 works with any exterior \(T\), independent of the calibration at the physical pole used for the zero curves.

## An interior use of the zero periods

On every face of the plane cut by the projected cycle define
\[
 P_\gamma(a,t)=\frac1{2\pi i}\int_\gamma\frac{Y(s,t)}{s-a}\,ds,
                    \qquad t\ \text{exterior to } K'.
\]
Continue to such \(t\) from \(T\) along paths outside \(K'\). The sign system in \(s\) is unchanged. This is a holomorphic solution of the same weighted equation at every \(a\ne t\) in a face, and it is zero on the outer face. In fact
\[
 \partial_a\partial_t P_\gamma
     =\frac1{2\pi i}\int_\gamma \frac{V(s,t)Y(s,t)}{s-a}\,ds,\qquad
                     V(s,t)=(k^2+(s-t)^{-2})/4 .
\]
This follows by integrating by parts. Replacing \(V(s,t)\) by \(V(a,t)\) costs zero by partial fractions in \(s\) and the exterior Cauchy vanishing and its derivative at \(t\). The formula is valid also for coefficients involving several determinations. Across a simple regular edge the analytic jump, left value minus right value for the given orientation, equals the signed profile on that edge. This follows by a small contour deformation, including on a product neighborhood with the opposite variable.

In particular a sign-closed lift of a simple Jordan circuit compactly in \(K^\circ\), with single unit coefficient, bounds a whole disk of analytic profiles on its inside. The inside Cauchy germ agrees with the lift along the whole circuit by the jump formula. Every point of the inside disk belongs to the first inward surface along this section, by continuation from the lift within \(K^\circ\). For a general projected cycle with self-crossings it is a **sum** that is continued. One cannot automatically assign the continuation to any one lift. In particular this computation does not show that all interior classes can be discarded as soon as one or both characteristic marks move inside.
