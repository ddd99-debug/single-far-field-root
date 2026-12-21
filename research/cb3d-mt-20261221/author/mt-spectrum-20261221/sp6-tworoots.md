# At least two meridian degrees for every integer mode on a visible rotational ring

This strengthens **sp6-return.md** under one additional geometric hypothesis and for the actual **complex** total. Use the same two rotated analytic zero sheets in the tube, the same finite meridian normalization, and suppose \(\kappa\ne0\). Let the prescribed plane propagate parallel to the mirror (\(d_x=0\)). Write
\[
      \mathcal G=\{(x,\rho):\rho>0,\ (x,\rho,y)\in G
                                           \text{ for every }y\}.
\]
This is open by compactness of each circle. Assume an open portion of the tube on which the actual solution agrees at every angle belongs to the **unbounded component** \(\mathcal G_\infty\). This holds, for example, when the complete seam of radius \(b\) is reached by the free outer annulus \(x=0,\ \rho>b\), and the true tube is its continuation at the seam. A bounded obstacle whose intersection of the complete wall with the mirror plane is exactly that one circle has the free outer annulus, since there are no further crossings on the connected outer annulus and far points are exterior. This includes radial bodies with such a single circle, allowing arbitrary other angular dependence of the wall away from the circular germ. The hypothesis is not automatic just from connectedness of \(G\); **sp6-angular.md** did not need it.

## 1. A two-root test, including the zero mode

For **each** \(j\in\mathbb Z\) at least two distinct positive integers \(n\) in admissible congruence classes (B1) must satisfy
\[
                        B((n+q/2)^2,1/4-j^2)=0.                  \tag{T1}
\]
Use only the even class when the complex germ is mirror even. In particular all nonzero-\(\kappa\) cases with \(q=3\) or \(q=4\) are excluded on this geometry, including any rational-line exception of (B14). No bound on the size or sign of the first angular deviation is required.

To prove it, define the actual meridian Fourier coefficient
\[
       U_j(x,\rho)=\frac1{2\pi}\int_0^{2\pi} e^{-ijy}
                                          U(x,\rho,y)\,dy
                           \qquad ((x,\rho)\in\mathcal G_\infty).
\]
It is analytic and satisfies (A5). The true incident coefficient there is \(c_j J_{|j|}(K\rho)\) for a fixed phase \(|c_j|=1\); this follows by the elementary exponential expansion at the end of **sp6-angular.md**, with the appropriate rotation and translation phase. The scalar function
\[
            J_l(t)=(t/2)^l\sum_{a\ge0}
                     \frac{(-t^2/4)^a}{a!(l+a)!}\quad(l\ge0)
\]
is real for real \(t\), analytic and not identically zero. In particular \(U_j\) cannot vanish on an open meridian subset: it would vanish on the whole component, whereas at fixed \(\rho>0\) along \(x\to+\infty\) it tends to \(c_j J_{|j|}(K\rho)\). The component contains the exterior meridian of any sufficiently large ball.

We claim \(\Re U_j,\Im U_j\) are linearly independent over the reals even locally on the tube agreement patch. Otherwise \(a U_j\) is real there for some nonzero complex \(a\). By analytic continuation it is real throughout \(\mathcal G_\infty\); the same limit at infinity gives \(a c_j\) real. Thus
\[
                  a\big(U_j-c_j J_{|j|}(K\rho)\big)
\]
is real on that component. Outside a large ball, multiply this expression by \(\cos(jy)\). The resulting real three-dimensional solution is outgoing and regular across the axis: it is the half-sum of the \(j\)-th rotated Fourier projection of the scattered field and its reflection in \(y=0\), times \(a\). The projected field in Cartesian coordinates is the average over rotations of the smooth scattered field with the character weight; the whole large-sphere exterior is invariant under those rotations. The reality then forces this field to vanish. For example its real radial flux has imaginary part zero, while the outgoing flux limit gives a positive constant times the squared norm of its far field, and Rellich uniqueness applies. Hence the scattered coefficient vanishes throughout \(\mathcal G_\infty\) by analyticity. Continuing the tube equality would make the incident coefficient alone vanish on a meridian arc. But \(\rho\) varies there since \(0<\alpha<\pi/2\), and \(J_{|j|}\) cannot vanish on a nontrivial interval. This contradiction proves the independence for every \(j\), including \(j=0\).

Both real functions continue to germs satisfying the meridian equation with the same \(D=1/4-j^2\) and zero on both arcs. In the germ space, for fixed \(j\), the leading homogeneous term at any specified degree \(n\) spans at most one real line, since the two tangent directions force the harmonic leading polynomial and the even and odd congruences are disjoint. If the two real functions have the same first degree, subtract a real multiple to kill that polynomial in one of them. The result is still nonzero by independence and analyticity, and has a strictly higher first degree. Thus two different degrees are present, and (B4)–(B8) prove (T1). The same argument bounds the dimension of the full local complex solution space by the number of distinct admissible roots in (T1), by successive elimination of leading terms. A repeated root gives no additional dimension at that same degree.

The two-root conclusion uses the complex actual total, not just a real phase projection satisfying an auxiliary local condition. If the real projection has first been proved to give the full complex mirror identity by outgoing uniqueness in the unbounded common exterior, and the resulting complex solution agrees on the indicated tube patch, the conclusion applies to that solution.

## 2. Twofold arithmetic coverage and the first remaining cases

The line factors in **sp6-return.md** §6 must in this situation supply two different positive admissible \(n\)'s per positive \(j\), for every sufficiently large \(j\). Indeed, away from finitely many intersections of distinct lines and finite exceptional points, the set of \(j\)'s supplied by any line is a union of residue classes on the positive half-line, or is empty there. For an oblique line this follows by solving \(n=(j-b_0)/a-q/2\) and imposing integrality, the allowed congruence and positivity. A vertical line either supplies all \(j\) or none. If any class modulo a common period has fewer than two such roots, a positive proportion of integer \(j\)'s would require nonlinear-factor lattice points, contradicting the \(O(T^{2/3})\) bound in §5 of that note. Even finitely many remaining indices must pass (T1), in particular zero.

When the highest homogeneous part of \(B(X,D)\) has no repeated linear factor and the complex field is mirror even, a noncentered oblique line is excluded by (B13). Each centered line \(j=a(n+q/2)\) with positive slope then supplies positive indices that, beyond a threshold, are multiples of the numerator of \(a q\) in lowest terms, since \(n+q/2\in q\mathbb Z\). Taking indices congruent to one modulo the product of all numerators exceeding one shows that at least two suppliers must be either admissible vertical lines or centered lines with \(a q=1/h\) for some positive integer \(h\).

For \(q=5,6\), \(M=2\). At these two denominators the two-root test implies the sharp necessary identity
\[
                 B(X,D)=\kappa(X-X_1)(X-X_2),\qquad
      X_i=(n_i+q/2)^2,\quad n_1\ne n_2
          \text{ positive and admissible}.                        \tag{T2}
\]
Indeed each vertical or centered oblique supplier costs one degree in \(B\). An offset pair costs two, by (B13). Two suppliers for large positive \(j\) therefore use up both degrees. The offset factor at \(j=0\) has just one distinct \(X\)-root, and a centered oblique factor at \(j=0\) has only \(X=0\), which is inadmissible. Thus only two distinct vertical factors can pass the **zero** mode. In particular any nontrivial dependence of \(B\) on \(D\) excludes the physical configuration also at these two denominators.

## 3. A further consequence when precisely two degrees survive

Suppose for a given \(j>0\) the space in §1 has complex dimension at most two, for example because there are only two possible orders in (T1). Let \(y_0\) denote the angle of the incident direction in the transverse plane. Then
\[
                        U_{-j}=e^{2ijy_0}U_j                       \tag{T3}
\]
in the full-circle meridian exterior component. Indeed the incident coefficients satisfy this relation by expansion of the plane wave. The difference \(W=U_{-j}-e^{2ijy_0}U_j\) is a meridian solution with outgoing lift \(W\cos(jy)\) outside a large ball. If \(W\ne0\), then \(W,\overline W\) are independent, since otherwise a nonzero phase multiple would be real and outgoing, impossible as in §1. They satisfy the local zero-sheet conditions and their germs are independent by continuation. Thus they span the local solution space. Both decay at infinity, so a representation of \(U_j\) in their span, continued along \(\mathcal G_\infty\), contradicts its nonzero incident limit. This proves (T3).

In particular, if (T2) holds then the entire total is symmetric in the outer ball exterior under reflection in the plane spanned by the axis and the incident direction. This follows by Fourier reconstruction from (T3) for all \(j>0\). It gives a constraint on the field, without inferring a corresponding global symmetry of the obstacle.

The two-root argument is limited to the actual complex pure plane and the specified full-circle exterior connection. It does not claim that a local real projection alone has two independent scalar phases. An incoming wave with vanishing angular coefficients in some orders would not give the argument of §1 in those orders.
