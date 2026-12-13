# A single transverse family at the complex cone rules out arbitrarily small sources

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Use the measured full complex scattered far field at the prescribed positive \(k\) and unit direction \(d\). At a fixed trial centre \(c\) take coordinates relative to \(c\), with \(Q(z)=z\cdot z\) bilinear. Suppose some open part of the real wall lies on the regular real locus of an irreducible complex surface \(P(z)=0\) defined by a real polynomial. Suppose that for **one** nonzero complex vector \(v\) with \(Q(v)=0\), the polynomial
\[
                              P(\alpha v)
\]
is not identically zero and has a nonzero root. Multiple roots are allowed. Then there is a ball about \(c\) of positive radius determined by this geometry alone which cannot support any compact distribution giving the same scattered far field, simultaneously for every choice of \(k,d\). Here a source produces its outgoing field by convolution with \(e^{ik|x|}/(4\pi|x|)\) and only its measured pattern is compared.

Consequently a necessary condition for equivalent sources in arbitrarily small such balls is that the restriction of \(P\) to the null cone be homogeneous of just **one** degree, possibly zero. In this statement the zero polynomial on the whole cone cannot occur, since irreducibility would give \(P\) proportional to \(Q\), impossible on a smooth real patch. Equivalently, if two distinct homogeneous parts are nonzero on the cone then the exclusion holds. These are restrictions involving a specific patch and trial centre. The hypotheses are not known for all possible realizers of a common column.

There is also a local assertion without algebraicity. Write \(\mathcal M=\{(z,r):r^2=Q(z)\}\). Suppose there is a connected complex manifold of dimension two with a holomorphic map into \(\mathcal M\cap\{r\ne0\}\) carrying an open lift of a real analytic physical wall patch (take its positive root and the local complexification). Suppose its image also contains the portion with \(r\ne0\) of a local complex analytic hypersurface in \(\mathcal M\) at \((z_0,0)\), \(z_0\ne0\), \(Q(z_0)=0\). The hypersurface passes through this point and does not contain the germ of the radial line \((\alpha z_0,0)\). Then a source in arbitrarily small balls is likewise excluded; for this local assertion it suffices to assume a single outgoing continuation to all real points other than \(c\) to get a contradiction. More precisely, no such continuation exists. The algebraic assertion above additionally gives the stated uniform radius without assuming that continuation.

## Proof

**Expansion.** Use \(c=0\) in the coordinates and keep the incident factor \(p_c=e^{ikd\cdot c}\). The outgoing wave of a source supported in a ball of radius \(\epsilon\) is smooth outside its closure. With the same FF4, Rellich gives agreement there near infinity with the physical scattered wave. In the continuation version use the continued scattered wave, setting \(\epsilon=0\). The separated expansion on spheres \(R>\epsilon\) is
\(\sum_{\ell,m} a_{\ell m} h_\ell^{(1)}(kR)Y_{\ell m}(\omega)\)
with area-orthonormal spherical harmonics. Set
\[
 H_\ell(z)=\frac{-i(2\ell-1)!!}{k^{\ell+1}}\sum_m a_{\ell m}\mathcal Y_{\ell m}(z),
 \quad
 Z_\ell(b)=\frac{i b^{\ell+1}h_\ell^{(1)}(b)}{(2\ell-1)!!},
\]
using their solid harmonic extensions and \((-1)!!=1\). The finite Hankel formula gives
\[
 Z_\ell(b)=e^{ib}\sum_{j=0}^{\ell}
            \frac{2^j(\ell)_j}{(2\ell)_j}\frac{(-ib)^j}{j!},
\]
with falling factorials and the empty product one. Thus \(Z_\ell(0)=1\) and \(Z_\ell\to1\) locally uniformly on \(\mathbb C\), by domination by the exponential series. Parseval at every \(R>\epsilon\) gives
\[
                  \limsup_\ell\|H_\ell\|_{L^2(S^2)}^{1/\ell}\le\epsilon.       \tag{1}
\]
On the lift \(r^2=Q(z)\), the product of \(r\) and the total field has expansion
\[
 D(z,r)= r p_c e^{ikd\cdot z}
          +\sum_{\ell=0}^\infty Z_\ell(kr)\,r^{-2\ell}H_\ell(z).             \tag{2}
\]
On any fixed compact in \(r\ne0\), this is normally convergent on a neighborhood for all sufficiently small \(\epsilon\) depending only on the compact. In fact, on \(|z|\le M\), harmonic polynomial evaluation costs at most \(C_M^{\ell+1}\) in sphere \(L^2\) norm. The real unit ball bound follows by homogeneity and the addition formula. Polarizing the real homogeneous polynomial costs at most \(\ell^\ell/\ell!\) for mixed unit vectors by the signed polarization formula, and complexification then costs at most \((2M)^\ell\) on the indicated ball. This suffices with (1). The series agrees with the real expansion at positive real radii in its domain, by homogeneity. In particular for a punctured continuation it is holomorphic everywhere on \(\mathcal M\cap\{r\ne0\}\).

**Controlling a harmonic polynomial from a disk of null directions.** Fix the nonzero target \(z_0\) on the null line (for the polynomial case take any indicated nonzero root point). Identify the complex cone using
\[
              V(a,b)= (a^2-b^2,\ i(a^2+b^2),\ 2ab).
\]
One has \(V(p)\cdot V(q)=-2\det(p,q)^2\). This parametrizes the whole cone, as follows by taking square roots of the first two suitable linear combinations and using the third coordinate to choose the signs. Choose a fixed basis \(p_0,p_1\) of \(\mathbb C^2\) with \(V(p_0)=z_0\).

For a small fixed \(R>0\) and \(|s|<R\), put
\[
 h(s)=1-|s|^2/R^2,\quad p_s=h(s)(p_0+s p_1),\quad v_s=V(p_s),\quad
 N_\ell=\max_{|s|\le R}|H_\ell(v_s)|.
\]
The norm is definite: vanishing on an open null disk means vanishing on the cone by homogeneity, hence divisibility by \(Q\). A homogeneous harmonic polynomial divisible by \(Q\) is zero, by applying the Laplacian to \(Q^a B\) with \(a\ge1\) maximal (the coefficient of \(Q^{a-1}B\) is \(2a(2\deg B+2a+1)\)). By the evaluation estimate
\[
                       \limsup_\ell N_\ell^{1/\ell}\le C_0\epsilon            \tag{3}
\]
with a geometry-only constant. Moreover **all** these maxima may be taken on \(|s|\le bR\), with \(b<1\) independent of degree and polynomial. Indeed \(f(s)=H_\ell(V(p_0+s p_1))\) has degree at most \(2\ell\). Its maximum up to \(R\) is at most \(2^{2\ell}\) times its maximum up to \(R/2\), by the exterior maximum principle applied after dividing by \(s^{2\ell}\). On the smaller disk \(h\ge3/4\). Take \(2(1-b^2)<3/4\) and \(b>1/2\), since the weight in \(N_\ell\) is \(h^{2\ell}\).

For each \(|s|\le bR\) choose an independent spinor \(q_s\) so that, writing
\[
 p_s+tq_s=a(t)(p_0+\sigma(t)p_1),\qquad
 \log\frac{|a(t)|}{h(\sigma(t))}=O(|t|^2),                                 \tag{4}
\]
the estimate holds uniformly near zero. Explicitly let \(B=2\partial_s\log h(s)\) with the Wirtinger derivative, and take
\[
                       q_s=h(s)\{B(p_0+s p_1)+p_1\}.
\]
Then \(a(t)=h(s)(1+Bt)\), \(\sigma(t)=s+t/(1+Bt)\), and the linear terms cancel. There is a common positive disk for (4) with \(|\sigma(t)|<R\). Define \(u_s=\lambda_s V(q_s)\), where \(\lambda_s\) makes \(2v_s\cdot u_s=1\). It and all the frames are bounded on the smaller closed disk, since the determinants stay away from zero.

Write
\[
          H_\ell(v_s+y u_s)=\sum_{j=0}^\ell C_{\ell j}(s)y^j.
\]
We claim the uniform estimate
\[
                    |C_{\ell j}(s)|\le C_1^j N_\ell .                        \tag{5}
\]
For this, harmonicity gives the identity
\[
 C_{\ell j}(s)=\lambda_s^j
    \frac{\binom{\ell}{j}}{\binom{2\ell}{2j}}
                  [t^{2j}]H_\ell(V(p_s+t q_s)).
\]
Indeed it holds for powers \((V(a,b)\cdot z)^\ell\) by the determinant formula. These span the harmonic space: restriction to the cone is injective as proved above, and the resulting powers of binary linear forms of degree \(2\ell\) span all binary forms of that degree by Vandermonde. By (4) the modulus inside the coefficient extraction is at most \(N_\ell\exp(C\ell |t|^2)\). For \(j\ge1\) use a Cauchy circle of radius \(\delta\sqrt{j/\ell}\) with fixed small \(\delta>0\). Its estimate costs at most \((C'\ell/j)^j\), cancelled to within a fixed exponential in \(j\) by \(\binom{2\ell}{2j}\ge\binom{\ell}{j}^2\) and \(\binom{\ell}{j}\ge(\ell/j)^j\). At \(j=0\) the claim is just the definition. This proves (5). The choice of the second null vector in (4) is what permits the use of one small disk instead of control at every projective null direction.

**Access and root clusters.** In the polynomial case use the irreducible component \(Y\) of the lift \(\{P(z)=0,r^2=Q(z)\}\) containing the positive lift of the wall patch away from the centre. Its projection is finite with image the whole irreducible surface, since the image is closed and contains the germ at a smooth wall point. In particular it passes through \((z_0,0)\), where \(\mathcal M\) is smooth. The intersection with the radial line there is isolated. Use a local defining holomorphic equation for the reduced hypersurface \(Y\) in this smooth threefold. In the nonalgebraic case use the assumed germ instead. Denote either equation by \(B_0(z,r)=0\).

For \(|s|\le bR\) use the parameterization
\[
 z=\alpha v_s+\tau^2 u_s,\qquad r=\tau\sqrt{\alpha},\qquad
                  Q(z)=\alpha\tau^2 .
\]
Precisely, take \(\alpha=\beta/h(s)^2\) and take a small closed disk in \(\beta\) about 1 avoiding zero, choosing the root positive at 1 before division by \(h(s)\). At \(\tau=0\) the targets are \((\beta V(p_0+s p_1),0)\). First fix that disk so at \(s=0\) the equation has no roots on its circle and a positive number inside counted with multiplicity. Then choose \(R\) sufficiently small so this holds also at all \(|s|\le bR\) and the closed targets remain in the chart. After fixing \(R\), choose \(a>0\) sufficiently small so for \(|\tau|\le 2a\) the whole construction remains in the chart with the same number of roots and none on the circle. This follows by compactness and Rouché's theorem. The bounds on \(\alpha\) and \(1/\alpha\) are uniform. Shrink \(a\) further to ensure \(C_1|\tau^2/\alpha|\le1/2\). All choices so far are geometric. For fixed \(s\), averages over all the inside roots, with multiplicity, of any holomorphic function of \(\beta,\tau\) on this chart are holomorphic in \(\tau\). Integrate that function against the logarithmic derivative in \(\beta\) of the defining equation on the circle and divide by the root count and \(2\pi i\). This includes multiple roots and imposes no continuation choice for a single branch.

We need \(D=0\) at all such roots with \(|\tau|=a\). In the analytic version, under the putative punctured continuation, (2) is holomorphic everywhere on the punctured lift. The real exterior minus the centre is connected (a path can avoid a point in this open three-dimensional set). The formula hence has zero trace on the physical patch off the centre and vanishes on its complexification by maximal total reality. Holomorphic identity on the specified connected manifold proves the claim. If there were equivalent sources in arbitrarily small balls, their outgoing waves agree on the common exterior of each two concentric closed balls by Rellich, hence supply just such a continuation.

For the uniform polynomial version, these targets form a compact subset of \(Y^\times=Y\cap\{r\ne0\}\). Indeed include all the roots in the closed \(\beta\)-disk, with the compact set of \(s\) and the circle of \(\tau\). Take the finite normalization of \(Y^\times\). It is connected and locally irreducible, and the inverse image of the targets is compact. These uses of normalization are the standard facts that normalization of an irreducible complex algebraic variety is finite and irreducible, its complex points are connected, and normal complex spaces are locally irreducible. Choose a connected relatively compact open neighborhood in the normalization containing this compact set and a small lifted starting chart at a regular patch point, by using finitely many open neighborhoods connected by paths with relatively compact neighborhoods. The image of the closure is compact in \(r\ne0\). Choose \(\epsilon>0\) sufficiently small in (1) for normal convergence on a neighborhood of this image. Also shrink it so a small real wall chart away from the centre and a fixed connector from its fluid side to the real end avoid the closed ball. Such a connector exists by connectedness of the own exterior after removal of a point. The outgoing field of the putative source and the true scatter then agree up to this chart from the fluid, by exterior continuation. Formula (2) is zero on the real patch, hence on the complex chart. Holomorphic identity in the connected normal neighborhood proves the claim at the compact targets. The radius bounds are independent of \(k,d\) because only root growth in (1) is used for convergence.

**Laurent comparison.** Average at \(\tau\) and at \(-\tau\) with weight one half each, using also the root averages just described. Denote the result by brackets. It is even and holomorphic, hence holomorphic in \(w=\tau^2\). At fixed \(s\) set
\[
 E_\ell(s,w)=
   \left\langle Z_\ell(kr)H_\ell(v_s+(w/\alpha)u_s)\right\rangle,
 \qquad B(s,w)=\left\langle -r p_c e^{ikd\cdot z}\right\rangle .
\]
Then \(B(s,0)=0\) and \(E_\ell(s,0)=H_\ell(v_s)\). For fixed \(k\) and all sufficiently large \(\ell\), (5) and uniform boundedness of the \(r\)'s give \(|E_\ell|\le4N_\ell\) on \(|w|\le a^2\), using \(|Z_\ell|\le2\). On the circle \(|w|=a^2\), homogeneity in (2) and the proved vanishing give
\[
                       \sum_{\ell\ge0} w^{-\ell} E_\ell(s,w)= B(s,w).
\]
The series converges normally there after decreasing \(\epsilon\) if necessary by (3). For \(j>0\), the coefficient of \(w^{-j}\) on the right is zero. The corresponding contribution from \(\ell=j\) is \(H_j(v_s)\), and only \(\ell>j\) can contribute further. Cauchy's coefficient bound and attainment on the smaller disk give for all sufficiently large \(j\)
\[
                        N_j\le4\sum_{\ell>j}a^{-2(\ell-j)}N_\ell .
\]
Choose \(\rho>0\) with \(4\sum_{n\ge1}(\rho/a^2)^n<1\), and shrink \(\epsilon\) to have \(C_0\epsilon<\rho\). The supremum of \(N_j/\rho^j\) over that tail is finite by (3) and bounded by a strict fraction of itself. The tail vanishes. Descending through the negative coefficients gives all the other \(H_j=0\) for \(j>0\). Evaluation at zero gives \(H_0=B(s,0)=0\). Thus the scattered wave at infinity is zero, contradicting the nonvanishing plane on the actual sound-soft wall by Rellich and continuation. This proves the exclusions.

Finally, if two homogeneous parts of the translated polynomial are nonzero on the cone, a single direction makes both nonzero by irreducibility of that cone. Factoring out the lowest power leaves a nonconstant polynomial with nonzero constant term, hence a nonzero root. If only one part survives, each line restriction is zero or a monomial. This proves the last polynomial criterion.

