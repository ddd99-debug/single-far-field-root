# Uniform radial escape on the full quadric and the algebraic alternative

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix an arbitrary real centre \(o\) and suppose the scattered wave of a measured column has single-valued Helmholtz continuation on \(\mathbb R^3\setminus\{o\}\). Use coordinates about \(o\) and the incident phase normalization there. On
\[
              (t,\omega)\in\mathbb C^*\times\mathcal Q,\qquad
                  \mathcal Q=\{\omega\in\mathbb C^3:\omega^2=1\},
\]
take the total germ and its real-space conjugate, continued from positive real radius \(t\) at spatial point \(t\omega\), with the conjugation performed before continuation. Squares are bilinear; norms are Hermitian. Let \(D\) be any irreducible complex hypersurface component of their common zero set. Such a component exists for a physical column, and any original realization has a nonempty open part of its lifted wall on one such component.

Uniformly over these hypersurfaces one has
\[
                    |t|=o(|\omega|)\qquad (|\omega|\to\infty),         \tag{1}
\]
with the radii also bounded over compact angular sets. This holds even at angular ends asymptotic to null directions perpendicular to \(d\). It only applies to the hypersurface part of the common set.

For each such \(D\), exactly one of the following is true.
* The number of its distinct radii per direction is bounded by a finite integer \(N\) on the whole quadric, and \(D\) is algebraic. More precisely in \(t\ne0\) its equation can be taken to be
\[
                  t^N+\sum_{j=1}^N a_j(\omega)t^{N-j}=0,\qquad
                         \deg a_j\le j-1,                             \tag{2}
\]
where \(N\) is the maximal count.
* For all directions outside a countable union of pluripolar sets on the complex quadric there are infinitely many distinct nonzero complex radii in that component, accumulating at zero. In particular the count is infinite at area-almost every real direction on the unit sphere.

Thus if even on a set of positive spherical area the pair of continued fields has only finitely many common complex radii per direction, every original realizer has an open patch on the regular real locus of a real irreducible complex polynomial surface. The conclusion requires neither a finite singularity order nor a specified upper bound for the finite counts. A finite count of real radii alone is not assumed to give it.

## Proof

### Domain and elementary estimates

Translate and normalize so the plane is \(e^{ikd\cdot x}\). For every \(\epsilon>0\) the scattered germ admits a smooth source \(f_\epsilon\) supported in \(|x|<\epsilon\), by cutting the continued field off near zero and applying \(-\Delta-k^2\); the convolution with the outgoing fundamental solution agrees outside by uniqueness. On the lift in the statement the distance root for \(y\) in the support has the determination
\[
       r_y=t\left(1-2\omega\cdot y/t+y^2/t^2\right)^{1/2}
\]
by the expansion near 1 whenever \(|t|\ge C_0\epsilon|\omega|\) with sufficiently large absolute \(C_0\), using \(|\omega|\ge1\). Then \(|t/r_y|\le2\), \(|r_y-t|\le C_1\epsilon|\omega|\). The continued pair is
\[
           e^{\pm ikt\,d\cdot\omega}+ t^{-1} e^{\pm ikt} A_\pm,
                 \qquad |A_\pm|\le C_\epsilon e^{C_1 k\epsilon|\omega|},   \tag{3}
\]
by the Green formula for \(f_\epsilon,\bar f_\epsilon\) with opposite kernel signs. All the expressions agree on overlaps, by equality on the real end and holomorphic identity on the connected domains with strict radius inequality. Indeed the quadric is connected and paths in its base lift at sufficiently large radius; the radial fibres are exteriors of disks. Taking \(\epsilon\) arbitrarily small gives the full holomorphic continuation on the stated product.

Multiplication of the two zero equations gives \(|t|^2=|A_+ A_-|\) where (3) applies. This bounds all common radii over each compact set of directions. For any such direction the fibre in \(\mathbb C^*\) is discrete by holomorphy. The continued field agrees with each physical solution throughout its connected own exterior off the centre by continuation with one point removed. There are boundary points away from the centre with nonzero exterior normal derivative by Dirichlet data and Cauchy uniqueness (zero extension across a patch with vanishing derivative would solve the equation and vanish on an open set). Near such a point the complex field has smooth real and imaginary parts extended as real analytic functions to both sides; take a real linear combination with nonzero normal derivative. Its real analytic zero set contains the actual wall locally as an open patch by the implicit function theorem. Both total and conjugate therefore vanish on the complexification, by maximal total reality on that sheet. Lifting at positive real radius gives the asserted hypersurface and a patch in one irreducible component. Here we use the usual locally finite irreducible decomposition of complex analytic sets; a local full smooth sheet must belong to a component of the same dimension.

### A bounded angular annulus through every direction

For each \(\omega_*\) put \(W=|\omega_*|\). We claim that for \(W\) sufficiently large there is a complex rotation \(\omega(\xi)\) on a fixed closed annulus \(L^{-1}\le|\xi|\le L\), with \(\omega(1)=\omega_*\), satisfying
\[
       \sup|\omega(\xi)|\le C W,\qquad
       \min_{\text{two circles}} |d\cdot\omega(\xi)-1|\ge c W           \tag{4}
\]
with absolute constants. We give the construction allowing a complex rotation frame. Normalize \(\omega_*/W\). Its possible limit vectors as \(W\to\infty\) are Hermitian-unit null vectors \(v\). For each such \(v\), choose a real rotation axis \(e\) not parallel to \(d\) and with \(v\cdot e\ne0\). Rotate the components in the perpendicular plane through a complex angle with \(\xi=e^{i\phi}\). The angular scalar of the rotated \(v\) has form \(a\xi+b/\xi+c'\), where \(a,b\) are both nonzero. In fact the squared bilinear length of the transverse projection of \(v\) is \(-(v\cdot e)^2\ne0\), so both circular components are nonzero, as are those of the real transverse projection of \(d\). By compactness, finitely many axes suffice, with both moduli bounded below for the selected choice in a neighborhood of the entire compact set of limiting vectors. The normalized vectors for large W lie in this neighborhood. Taking one sufficiently large \(L\), the term \(a\xi\) dominates the bounded and inverse terms on the outer circle, and \(b/\xi\) dominates on the inner one, also after subtracting \(1/W\). This proves (4); the norm bound follows directly from the bounded rotation matrices on this annulus.

Now fix any point \((t_*,\omega_*)\) on a common hypersurface. Pull that hypersurface back to \((t,\xi)\) using the annulus above. Near each preimage point this is a zero set of a single holomorphic equation, not identically zero since the radial fibres are discrete. In particular no isolated point can result. Work on the closed annulus and write \(B(\xi)=d\cdot\omega(\xi)-1\). All radii at the preimage points are bounded for this fixed \(W\). By (3), applied at the two signs separately, there are constants independent of \(\epsilon,W\) in the first term of
\[
                 |\Im(k t B(\xi))|\le C_2\epsilon W^2+C_\epsilon' W
                                      =:M_W .                         \tag{5}
\]
Indeed for \(|t|\ge\max(1,C_0\epsilon |\omega|)\) use the two upper bounds in (3) after removing \(e^{\pm ikt}\). Otherwise use \(|B|\le C W\) and the trivial modulus bound. Increase the constants to make \(M_W\ge1\).

On the preimage curve use the holomorphic function
\[
            \frac1{B(\xi)}
                     \tanh\left(\frac{\pi k t B(\xi)}{8M_W}\right),
\]
removing the singularity at \(B=0\). By (5) it has no poles there and the hyperbolic tangent has modulus at most one. Its maximum is at most \(1/(cW)\) by (4). Indeed use the maximum principle on local curve branches: on approach to \(t=0\) the function tends uniformly to zero for this fixed annulus, and there are no other escape points away from the two boundary circles. An excess interior maximum can also be excluded by a small strictly subharmonic perturbation of the squared modulus by \(|t|^2+|\xi|^2\), on a compact truncated preimage. The equation is defined in a neighborhood of every point with \(t\ne0\), including over both circles.

For points where \(|B|\le cW/2\), inversion of \(\tanh\) on the strip \(|\Im z|\le\pi/8\) now gives \(|t|\le C M_W/W\), increasing constants for the fixed \(k\): use \(|\operatorname{artanh} z|\le2|z|\) for \(|z|\le1/2\), or the value at the removable point. To ensure this at the starting point we may and do take \(L\) still larger in (4) so that the lower bound \(c\) exceeds 4; the leading terms there grow linearly in \(L\), and \(|B(1)|\le W+1\). This \(L\) stays fixed independently of \(\epsilon,W\). Thus \(|t_*|\le C\epsilon W+C_\epsilon''\). Sending first W and then the inverse source radius to infinity proves (1).

### Analytic finite-fibre alternative

Fix an irreducible hypersurface component \(D\) and set
\[
       K(\omega)=\{0\}\cup\{t\in\mathbb C^*:(t,\omega)\in D\}.
\]
It is compact, locally uniformly bounded and has closed graph by the preceding bounds and closedness of \(D\) in the punctured product. Near each nonzero fibre point a Weierstrass polynomial in \(t\) describes the local cluster, by discreteness of the fibre. Thus every such point persists as nearby points, allowing collisions; zero belongs permanently. This proves Hausdorff continuity by compactness. For \(n\ge1\) take the logarithm \(u_n\) of the maximum of the Vandermonde product \(\prod_{i<j}|t_i-t_j|\) over \(n+1\) members of \(K\), with \(\log0=-\infty\). It is upper semicontinuous and plurisubharmonic, allowing the identically \(-\infty\) case. Indeed restrict to a local coordinate disk through a point of finite value, select a maximizing tuple of distinct members and take convergent one-parameter Puiseux branches through the nonzero entries by the local polynomials. Use a common finite power cover and take the constant branch for zero if it occurs. The logarithm of the absolute product is harmonic near zero on the cover; the mean inequality on each sufficiently small circle descends since the covering takes normalized angular measure to itself. At \(-\infty\) the inequality is automatic.

If every \(u_n\) is nontrivial, their \(-\infty\) sets give the asserted exception for infinite count. Each meets the real sphere in an area null set. For clarity, in local holomorphic coordinates straightening the real sphere to a real rectangle by analytic complexification, a plurisubharmonic function which is \(-\infty\) on a set of positive real area must be identically \(-\infty\). Indeed apply Fubini and the elementary fact that a polar set in a complex disk has length zero on a real interval (positive length supports a restriction of Lebesgue measure with finite logarithmic energy, or use the local logarithmic potential representation). First a positive length of slices must be identically \(-\infty\), and then every transverse slice is identically \(-\infty\). The identity conclusion extends on the connected quadric. The infinite discrete fibres can accumulate only at zero by compactness.

If any \(u_n\) is identically \(-\infty\) the count is bounded. Let \(N\) be its finite positive maximum counting distinct nonzero roots. On the open set where that maximum is attained, these roots give a monic polynomial of degree \(N\) with holomorphic coefficients: each separated cluster there has only one distinct value, obtained by the normalized trace of its local Weierstrass polynomial. At drops in the root count two roots can coalesce away from zero. To account for this, observe that the product of all the nonzero roots times the squared Vandermonde of these \(N\) roots tends to zero at any drop in distinct count, by compactness. Extend this latter function by zero. It is continuous, holomorphic off its zero set and therefore holomorphic by Radó's theorem (apply on coordinate lines, then separate analyticity). Its zero set is proper. The elementary symmetric coefficients extend across that analytic set by local boundedness. On each fibre the nonzero roots of the extended polynomial are exactly the points of \(D\), by continuity of the roots of monic polynomials and persistence of each nonzero fibre point, including at a collision.

By (1) the coefficient \(a_j\) is \(o(|\omega|^j)\), first on the full-count locus and then throughout. On the affine quadric a holomorphic function with this bound is a polynomial of degree at most \(j-1\). Indeed split under the flip of the third coordinate into an even part and the third coordinate times an even part, descending to entire functions of the first two coordinates. This follows at the branch points by the local Taylor series in the third coordinate. For the even part the bound is \(o(|\omega'|^j)\) at infinity on \(\mathbb C^2\), by the quadratic relation, so its degree is at most \(j-1\). For the quotient odd part on each line \(\omega'=s w\) with \(w^2\ne0\), the third coordinate has size comparable to \(|s|\) at infinity, so the quotient has degree at most \(j-2\) on that line (zero if \(j=1\)). Its homogeneous Taylor coefficients above that degree vanish on an open set of \(w\)'s and hence identically. This proves (2). In particular the finite alternative gives an algebraic hypersurface in the punctured product.

Finally a finite count of all the common zeros on positive real area forces the finite alternative for each selected \(D\). Its image under \((t,\omega)\mapsto t\omega\) lies on an irreducible complex polynomial surface, taking Zariski closure. Indeed the projection has finite fibres and is a local isomorphism off \(t=0\), so the algebraic closure has dimension two, and analytic irreducibility of \(D\) gives irreducibility of the closure. For the selected physical open wall patch, reduce to a regular point of that surface: the complex singular locus has dimension at most one and cannot contain the real analytic patch by complexification. Conjugation preserves the irreducible surface by identity from that real patch, so its defining equation can be scaled to be real. This proves the final assertion.

