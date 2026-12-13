# Two spherical phase walls with distinct centers exclude every algebraic patch of the physical source

## Statement

Fix \(k>0,d\in S^2\), the unit plane \(p=e^{ikd\cdot x}\), and a genuine original smooth connected sound-soft CB obstacle \(C\) with connected complete wall and own exterior. Let \(U=p+s\) be its physical total. Suppose two real phases \(\Re(\zeta_1U),\Re(\zeta_2U)\), \(\zeta_1/\zeta_2\notin\mathbb R\), continue from infinity to the exteriors of two balls with distinct centers and have zero trace on their respective complete spheres. Enclosure suffices but is not required.

Then **no open piece of the physical wall lies on the zero set of a nonzero real polynomial in three spatial coordinates**. In axial meridian coordinates \(\xi=z+i\rho,\ \eta=z-i\rho\), with the distinct centers at real \(a,b\), every regular meridian arc extends as part of an irreducible complex analytic curve closed in \(\mathbb C^2\). Along the normalization of this curve the finite values \(a,b\) of the two coordinate functions are shared with the same orders of vanishing. In particular a putative example requires a transcendental meridian. The conclusion about an analytic curve uses the continuation of a local wall arc. It does not assert that the two coordinate functions are globally single-valued over each other's plane or proper.

## Proof

The verified two-phase coaxial test, receipt 20261203T133350Z_98a3223d561b, forces \(d\) parallel to the center line and \(C\) invariant about that exact line. Otherwise the two distinct spherical walls cannot occur. Choose the axial \(z\)-direction to be \(d\) and a centered axial coordinate system, absorbing any common constant incident phase. Write \(x=(\rho,0,z)\) on a meridional plane, with \(\rho\) signed in the complex extension. Write \(F\) for \(C\)'s centered FF4, \(JH(\theta)=\overline{H(-\theta)}\), and \(\delta=k/(16\pi^2)\). Then \(F\) is axial. For \(q\in\{a,b\}\) let \(A>0\) denote its sphere radius and \(\zeta\) its tested phase. The corresponding real field is the physical ball total for incidence
\[
  H_{\alpha_q},\qquad
  \alpha_q=\tfrac12(\zeta\delta_d+\bar\zeta\delta_{-d})
                      -i\delta\bar\zeta JF\,d\omega.
\]
Here \(\alpha_q\) is in the common axial coordinates. This is the incoming/outgoing identity of receipt 20261203T130834Z_60a485149aa5. In its own centered coordinates each ball sees nonzero weights \(m_+,m_-\) at its north and south poles and an axial \(L^2\) density. Center translation only multiplies these components by smooth phases.

Put \(u=\xi-q,\ v=\eta-q,\ R^2=uv,\ Z=(u+v)/(2R)\), and take \(R>0\) on the physical arc. The continued scattered function \(S_q\) of that sphere has the expansion
\[
 S_q=-\sum_{n\ge0}(2n+1)i^n\tau_n M_n h_n^{(1)}(kR)P_n(Z),
 \quad \tau_n=\frac{j_n(kA)}{h_n^{(1)}(kA)},\quad
 M_n=m_++(-1)^n m_-+o(1).
                                                                    \tag{1}
\]
The last assertion follows by orthogonality of the normalized zonal functions applied to the \(L^2\) remainder. Axial symmetry and the spherical addition formula give the single product \(M_nP_n(Z)\). Formula (1) converges normally away from \(uv=0\) on the surface \(R^2=uv\). For example the fixed-wall estimates
\[
 \tau_n=i\frac{(kA)^{2n+1}}{(2n+1)!!(2n-1)!!}(1+O(n^{-1}))
\]
and the exponential angular growth of \(P_n\) on compacts combine with the terminating Hankel formula. For \(|R|\ge R_0>0\) that same formula gives
\[
  |R e^{-ikR}S_q|\le C_{R_0}\exp(C_{R_0}(1+|Z|)).                      \tag{2}
\]
Indeed the absolute Hankel polynomial on this set is bounded by
\(C_{R_0}(2n-1)!!/(kR_0)^n\): bound its coefficient sum by the highest term (evaluated at \(R_0\)) times \(\sum_{h\ge0}(2kR_0)^h/h!\). Also \(|P_n(Z)|\le [C(1+|Z|)]^n\) by its generating formula. The remaining factorial from \((2n+1)!!\) gives (2). Both choices of the complex root satisfy these estimates. The plane expansion, the finite spherical Hankel formula and fixed-argument large-order estimates are given in [NIST DLMF §10.49](https://dlmf.nist.gov/10.49) and [§10.19](https://dlmf.nist.gov/10.19).

We first show that zeros of \(V_q=H_{\alpha_q}+S_q\) cannot follow a complex arc to \(u=0\) with bounded \(v\) and \(u/v\to0\), if the arc takes the values \(u=i\epsilon\to0\). This includes every nonvertical Puiseux branch with strictly larger order of \(u\) than \(v\). Put \(b_n=\binom{2n}{n}/4^n\). The generating formula gives exactly
\[
 R^{-n}P_n(Z)=[t^n]\{(1-t/u)(1-t/v)\}^{-1/2}
      =b_n u^{-n}\big(1+O(|u/v|)\big)\quad (|u/v|\le1/2).
\]
The error is uniform in \(n\) since \(b_{n-h}/b_n\le C\sqrt{h+1}\) and \(b_h\le C/\sqrt{h+1}\). Similarly, uniformly in \(n\ge0\) as \(R\to0\),
\[
 h_n^{(1)}(kR)=-i\,\frac{(2n-1)!!}{(kR)^{n+1}}(1+O_k(|R|)).
\]
To see the uniformity, divide the terminating Hankel polynomial by its highest inverse power. The ratio of the term \(h\) places below the top to that top term in modulus is at most \((2k|R|)^h/h!\). The remaining factor \(e^{ikR}\) is \(1+O(|R|)\). The convention is \((-1)!!=1\).

Since \(b_n/(2n-1)!!=1/(2^n n!)\), the \(n\)-th summand of \(R S_q\), beyond a fixed initial index, is
\[
 -A\,M_n\,\frac{(i kA^2/(2u))^n}{n!}
      \big(1+O(n^{-1}+|R|+|u/v|)\big).                               \tag{3}
\]
At \(u=i\epsilon\) set \(L=kA^2/(2\epsilon)\). After division by \(e^L\), the finite initial terms tend to zero and the summands have Poisson weights \(e^{-L}L^n/n!\). The \(o(1)\) in \(M_n\) and \(O(n^{-1})\) are negligible by concentration on \(n\to\infty\). The alternating term sums to \(e^{-2L}\), while \(R\to0\) and \(u/v\to0\). The entire incident term is bounded on the compact set of spatial arguments under consideration. We obtain
\[
                    e^{-L} R V_q\longrightarrow -A m_+\ne0.          \tag{4}
\]
This limit works separately on both root sheets and when \(v\to0\) at a smaller order. The same result holds with \(u,v\) interchanged since every term, including the entire axial incident, is symmetric in \(\xi,\eta\). Formula (4) supplies the obstruction on a singly characteristic line without any algebraicity hypothesis on the original wall.

The physical meridional arc with \(\rho>0\) is in the common zero locus of \(V_a,V_b\). Indeed they agree with the specified real phases in the own exterior of \(C\) minus the two centers by real unique continuation there and up to all such wall points; deletion of two points does not disconnect that exterior. Near such a regular point the true complex conormal is nonzero, so some real part of a constant multiple of the total vanishes regularly. The field there is real analytic across the wall by the finite-center continuations. The implicit function theorem gives a real analytic meridian arc, whose holomorphic continuation annihilates both \(V_q\). Such regular points are dense in every open wall patch by boundary Cauchy uniqueness. A nonempty smooth wall patch cannot lie in the rotation axis.

For each \(q\), the product \(N_q\) of \(V_q\) at the two determinations of \(R\) is single-valued holomorphic on \(\{\xi\ne q,\eta\ne q\}\). It is not identically zero by (4), or by nonzero incidence and continuation. In the complement of the four coordinate lines for \(a,b\), choose an irreducible curve component of \(N_a=N_b=0\) containing the complexified local arc. It is closed analytic relative to that open set. We detail its finite extensions, since a globally proper Schwarz correspondence cannot be assumed. At a point with \(\xi=a\) and \(\eta\notin\{a,b\}\), the other function \(N_b\) is analytic and nontrivial in a whole neighborhood. If the curve accumulated there, it would contain a punctured germ from one of the finitely many local analytic branches of \(N_b=0\). The branch cannot lie in \(\xi=a\); off the coordinate lines the identity principle and relative closedness identify the germ there. Its Puiseux parameter takes \(\xi-a=i\epsilon\) for all sufficiently small \(\epsilon\), and \(\eta-a\) tends to a finite nonzero number. On both possible \(R\) sheets (4) precludes \(N_a=0\). The same reasoning treats all placements with exactly one coordinate on one of the four lines and the other outside both marked values. Away from the four grid points \((a,a),(a,b),(b,a),(b,b)\) the curve is consequently closed analytic in \(\mathbb C^2\). The Remmert–Stein extension theorem across a discrete analytic set (dimension zero strictly below one) makes its closure analytic across those points. In a local parametrization at \((a,b)\) or \((b,a)\) formula (4) again excludes the branch, since the second coordinate differs from the first marked value. At \((q,q)\) neither coordinate is identically \(q\) on a branch. Unequal orders would give \(u/v\to0\) or \(v/u\to0\), and the higher-order coordinate takes \(i\epsilon\) along a Puiseux determination. Formula (4) again contradicts a zero. This proves the assertion about the closed analytic curve and shared finite values with multiplicity. Local continuations at branch points can be taken on the normalization.

It remains to exclude an algebraic arc. Suppose an irreducible polynomial curve contains one such real regular meridional piece. Use the compact normalization of its projective closure and, if necessary, the connected finite algebraic cover obtained by adjoining both square roots \(R_a,R_b\) on the branches of the physical arc. The functions \(\xi,\eta\) are nonconstant meromorphic functions on a compact Riemann surface. Away from finitely many zero and pole points, (1) and the entire incident expressions are holomorphic. Their vanishing on the original arc gives \(V_a=V_b=0\) on this connected punctured surface. The preceding finite-value argument applies directly on the cover.

A meromorphic pole of \(\eta\) with \(\xi\) bounded is impossible. Select \(q\) different from that finite \(\xi\)-limit, possible since \(a\ne b\). Then \(|R_q|\asymp\sqrt{|\eta|}\) and \(|Z_q|\le C\sqrt{|\eta|}\). Formula (2) bounds the scattered part, on either sheet, by \(\exp(C\sqrt{1+|\eta|})\). The diffuse part of \(H_{\alpha_q}\) obeys the same estimate. For this step one uses its actual physical density \(JF\): the original compact sound-soft conormal layer gives \(F(\theta)=\int e^{-ik\theta\cdot y}\,d\mu(y)\) for a finite compactly supported complex measure \(\mu\). Consequently \(H_{JF}\) is a constant multiple of the integral of \(j_0(k\sqrt{(x-y)\cdot(x-y)})\) against \(\bar\mu\). The identity follows first on real space by angular integration, then on complex space by entireness. For \(\xi\) bounded, \(x\cdot x=\xi\eta\) and each component of \(x\) is \(O(1+|\eta|)\). Uniformly in \(y\) in the compact support, \(|(x-y)\cdot(x-y)|\le C(1+|\eta|)\); hence the stated bound by the power series or elementary formula for \(j_0\). Now follow a branch on which the pole takes \(\eta=iT,\ T\to+\infty\). Of the two nonzero antipodal plane terms, the one proportional to \(e^{-ik(\xi+\eta)/2}\) has magnitude at least \(c e^{kT/2}\); the other decays exponentially. This contradicts \(V_q=0\). By symmetry the same is true for a pole of \(\xi\) with bounded \(\eta\).

The meromorphic cross ratio
\[
             B=\frac{(\xi-a)(\eta-b)}{(\xi-b)(\eta-a)}
\]
therefore has no poles or zeros. At finite points this follows from the shared values and equal multiplicities. At any pole of either coordinate both coordinates tend to infinity, so \(B\to1\), irrespective of their relative pole orders. Compactness forces \(B\) to be constant, necessarily one since a nonconstant meromorphic coordinate has a pole. Because \(a\ne b\), \(B=1\) forces \(\xi=\eta\), whereas the physical arc contains \(\rho>0\). This excludes every algebraic meridian germ.

If any open piece of the three-dimensional physical wall obeyed a nonzero polynomial in the three spatial coordinates, rotate the meridional plane about its axis through a small interval of azimuths meeting that open piece. For some such plane the restricted polynomial is not the zero polynomial, since vanishing identically on an open interval of planes would annihilate the polynomial on a spatial open set. A regular arc on that plane would then give the algebraic meridional germ just excluded. This proves the stated wall conclusion.
