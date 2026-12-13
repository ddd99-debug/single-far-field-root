# Bounded radial branches at infinity and an algebraic normal form at an isolated source

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Use the one prescribed experiment at \(k>0,d\in S^2\). In coordinates centred at \(o\), suppose an open real wall patch lies on the regular real locus of an irreducible polynomial \(P(z)\) over \(\mathbb C\) with real coefficients. Put \(Q=z\cdot z\) bilinear and lift by \(r^2=Q\), with the positive real root on the patch off the centre. In the coordinate ring of this lift write polynomials uniquely as
\[
        F(z,r)=\sum_{p,h\ge0} r^p H_{ph}(z)
\]
with homogeneous harmonic \(H_{ph}\) of degree \(h\); only nonzero coefficients are counted. This is the Fischer decomposition after separating even and odd powers of \(r\).

Except in the following cases, a ball about \(o\) of positive radius, uniform over **all** the experiments \(k,d\), contains no compact distribution representing the outgoing scattered FF4 of the body:
* the body is a ball centred at \(o\);
* the degree is \(2n\), and there is a real equation \(F(z,r)=0\) of the lifted patch, away from the vertex, with \(F\) having leading term \(r^n\), and every other term satisfying \(p+2h<n\). Up to a nonzero scalar \(P=F(z,r)F(z,-r)\) reduced by \(r^2=Q\). In addition with \(m=\max h\), one has
\[
     m\ge1,\qquad H_{0m}\ne0,\qquad
     H_{pm}=0\ (p>0),\qquad p+h\ge m\ \hbox{on every term}.              \tag{A}
\]
In particular \(2m<n\). The equation is taken on a nonempty open subpatch if necessary.

This places restrictions on walls compatible with an isolated continuation centre and even with sources in arbitrarily small balls when frequency and direction vary. The second alternative is a necessary form, not a realization statement. In degree six it reduces to
\[
               r^3-c r^2+b r-B e\cdot z=0,\qquad B>0,\quad |e|=1.
\]
No claim of original general uniqueness follows here.

## Proof

We use two previous results as lemmas. Their hypotheses and the precise conclusions used here are as follows.

1. The weighted-degree and parity restrictions of “A single-point convex scattering support for a wall with an algebraic patch of degree at most five” (point-core-algebraic-wall-degree-five.md, independent review 20261129T065427Z_02fdc08368b5) apply in **arbitrary** degree. Under exactly the actual wall-patch and original data hypotheses above, failure of any of the following gives a forbidden ball about the trial centre independent of \(k,d\). The leading form must be, after scaling, \(Q^n\) in degree \(2n\). In the lower Fischer terms \(Q^j H_h(z)\) one must have \(j+h<n\). Finally \(Q\) must be a square in the rational function field of \(P=0\).
2. The centred angular criterion (centred quadratic factorial type, Proposition 224, independent review 20261210T194748Z_486c0c48fb06): if the centred degree-\(\ell\) harmonic of the one physical FF4, divided by the incident phase at the centre, has sup norm at most \(C^{\ell+1}/(\ell!)^2\) for some finite \(C\), the body is a round ball centred there. This uses only the original smooth class.

We prove the remaining steps, in particular (A).

### The equation on the positive lift

Assume the three necessary tests of lemma 1. On the cone \(r^2=Q(z)\) use the matrix
\[
 X=\begin{pmatrix}r+z_3&z_1-i z_2\\z_1+i z_2&r-z_3\end{pmatrix}=u v^t
\]
with \(u,v\in\mathbb C^2\). Off zero this is a locally trivial \(\mathbb C^*\)-bundle from pairs with both vectors nonzero to rank-one matrices: choose any nonzero entry to fix a factorization. The fibres scale by \((u,v)\mapsto(su,s^{-1}v)\). Real \(z,r\) correspond to Hermitian \(X\), with involution \((u,v)\mapsto(\bar v,\bar u)\).

On the nonempty open subset \(Q\ne0\) of \(P=0\) the cover with \(r^2=Q\) splits generically into two irreducible components by the square condition. Both have multiplicity one, since at a smooth point off \(Q=0\) the cover is étale. Neither \(P=0\) nor either component is supported in the branch set. There are no further divisorial components: the finite map to \(z\) has dimension at most one over \(P=Q=0\). Here \(P\) is not proportional to \(Q\), since there is a real wall patch. Lifting further to the pairs of vectors preserves irreducibility on each component by local triviality and irreducibility of the fibre. The omitted vector axes have complex codimension two. Consequently the polynomial \(P(z(uv^t))\) in four variables has exactly two distinct irreducible factors to power one, up to constants. The positive lifted wall patch determines one factor, say \(f\), after restricting off any exceptional locus. Its divisor is preserved by the Hermitian involution, by maximal total reality of the smooth real patch downstairs and the entire fibres above. The two factors are exchanged by the linear lift of \(X\mapsto-\operatorname{adj}X\), that is \(r\mapsto-r\) with \(z\) fixed. Indeed the latter sends \(uv^t\) to \(-(Jv)(Ju)^t\) for the standard two-dimensional skew matrix \(J\).

Scaling the fibre preserves the divisor of \(f\), hence multiplies \(f\) by a scalar depending on \(s\), so every monomial has the same degree difference in \(u,v\). The Hermitian involution reverses this difference and preserves the factor up to a scalar, so the difference is zero. It follows by pairing individual variables in each monomial that \(f\) is a polynomial in entries of \(X\), and thus gives \(F(z,r)\) on the cone. This representation is injective at the level of the cone's coordinate ring by surjectivity onto the rank-one cone. The two factors have the same ordinary top degree in \(u,v\), namely \(2n\), since the product has top degree \(4n\). Their leading forms multiply to a constant times \(r^{2n}\). Here \(r=(u_1v_1+u_2v_2)/2\) is irreducible by bilinear rank two. Thus scale the selected factor to have leading form \(r^n\). The Hermitian involution fixes the normalized factor, so it is real in \(r,z\) by uniqueness of the Fischer presentation. These arguments give the claimed factorization of \(P\), and \(F\) is not divisible by \(r\) since its factor in the four variables cannot equal \(r\).

Give \(r\) weight 1 and \(z\) weight 2. In the coordinate ring of the cone, reducing the trace \(Q(z)\) to \(r^2\) lowers weight. The highest-weight multiplication of harmonic representatives is therefore taken modulo \(Q(z)\), in the domain \(\mathbb C[z,r]/(Q(z))\). In detail, restrictions to \(Q(z)=0\) of the highest-weight terms do not vanish as polynomials in the independent \(r\), since each nonzero harmonic restricts nontrivially and each fixed \(p\) at that weight determines \(h\). Their product is nonzero there, so the weights add. On \(P\), lemma 1 leaves only \(r^{2n}\) at the highest weight. Thus \(F\) has weight \(n\) and its top-weight part \(F_*\) restricts to a polynomial with \(F_*(z,r)F_*(z,-r)=(-1)^n r^{2n}\) on \(Q(z)=0\). Over the fraction field of the null cone's ring this monic polynomial in \(r\) must equal \(r^n\). This proves the strict lower weight bounds. If \(m=0\), irreducibility in the four variables and the existence of a real patch force \(F=r-R\), \(R>0\). A sufficiently small equivalent-source ball then avoids the entire real sphere and a connector from an outside-fluid chart to infinity, as in the expansion argument below. Vanishing on the patch implies vanishing on the whole sphere by real analyticity. Exterior uniqueness gives the measured pattern of the sound-soft ball. Its centred coefficients obey the criterion in lemma 2 (equivalently use the ball direction of that lemma, or separation with \(j_\ell(kR)/h_\ell^{(1)}(kR)\)). Thus the body is that ball.

Suppose \(m>0\), and set
\[
           p_*=\max\{p:H_{pm}\ne0\},\qquad \nu=\min(p+h).
\]
One has \(\nu\le m+p_*\). Equality implies that every term has \(p\ge p_*\), so \(p_*=0\) by nondivisibility by \(r\), which gives (A). We will rule out \(\nu<m+p_*\) for all sufficiently small source balls.

**Expansion.** Use \(o=0\) in the coordinates and keep the incident factor \(p_c=e^{ikd\cdot o}\). The outgoing wave of a source supported in a ball of radius \(\epsilon\) is smooth outside its closure. With the same FF4, Rellich gives agreement there near infinity with the physical scattered wave. The separated expansion on spheres \(R>\epsilon\) is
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
On any fixed compact in \(r\ne0\), this is normally convergent on a neighborhood for all sufficiently small \(\epsilon\) depending only on the compact. In fact, on \(|z|\le M\), harmonic polynomial evaluation costs at most \(C_M^{\ell+1}\) in sphere \(L^2\) norm. The real unit ball bound follows by homogeneity and the addition formula. Polarizing the real homogeneous polynomial costs at most \(\ell^\ell/\ell!\) for mixed unit vectors by the signed polarization formula, and complexification then costs at most \((2M)^\ell\) on the indicated ball. This suffices with (1). The series agrees with the real expansion at positive real radii in its domain, by homogeneity. 

**Controlling a harmonic polynomial from a disk of null directions.** Choose a nonzero null vector \(z_0\) where every nonzero \(H_{ph}\) is nonzero, possible by irreducibility of the null cone and nondivisibility of harmonics. Identify the complex cone using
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

We will also need the reverse estimate
\[
                   \|H_\ell\|_{L^\infty(S^2)}\le C^{\ell+1}N_\ell .        \tag{6}
\]
Indeed the binary form \(H_\ell(V(p))\) is bounded on the chart \(p=p_0+s p_1\), \(|s|\le R/2\), by \((4/3)^{2\ell}N_\ell\), so Cauchy bounds and homogeneity give the required exponential bound for every bounded spinor \(p\). Every bounded vector in \(\mathbb C^3\) is a sum \(V(p)+V(q)\) of two null vectors with uniformly bounded spinors. For real unit vectors, which suffice, just take half the unit vector plus or minus \(i/2\) times a perpendicular real unit vector, and use the explicit quadratic parametrization. The coefficient identity used for (5), now for arbitrary \(p,q\) and with \(\lambda=1\), on the unit \(t\)-circle gives the same exponential bound for the sum evaluation after summing the \(\ell+1\) terms. This proves (6).

### A cluster of lifted intersections

Shrink \(R\) before fixing the disk estimate so that all the required \(H_{ph}(v_s)\) stay nonzero for \(|s|\le bR\). This is possible since \(v_s=h(s)^2 V(p_0+s p_1)\) and \(h\) is bounded below there. From now on all constants in (3)–(6) are fixed. Use
\[
         z=\frac{r^2}{w}v_s+w u_s,\qquad
                 Q(z)=r^2,\quad w\ne0.                                \tag{7}
\]
We claim there are roots of \(F=0\) with \(r\) **bounded** and \(|r/w|\) uniformly large as \(w\to0\), for every frame of this disk. More precisely there are constants \(D_0,D_1>0\) with \(D_0\) arbitrarily large after the other frame estimates have been fixed, such that on the punctured disk \(0<|w|\le2a\) for small enough \(a>0\) the number of roots counted with multiplicity in
\[
                             D_0 |w|<|r|<D_1                            \tag{8}
\]
is constant positive and none are on the circles. At fixed \(r\), multiply the equation by \(w^m\) and let \(w\to0\). The limiting polynomial
\[
                         \sum_p r^{2m+p}H_{pm}(v_s)
\]
has degree \(2m+p_*\) with leading coefficient bounded away from zero on the smaller closed disk. Thus a sufficiently large common circle of radius \(D_1\) contains that many roots for all small \(w\), by uniform convergence and Rouché. For \(r=w y\), divide by \(w^\nu\). The limit is
\[
                 \sum_{p+h=\nu} y^p H_{ph}(y^2 v_s+u_s).
\]
Its degree is \(\nu+h_0\) where \(h_0\) is the largest such \(h\). The top coefficient is nonzero uniformly, since the term with that \(h\) is unique. The same argument gives exactly \(\nu+h_0\le\nu+m<2m+p_*\) roots inside the smaller circle by taking \(D_0\) sufficiently large and then \(a\) small. In (8) we also have \(w/r\to0\) uniformly: the inner limiting polynomial has all roots strictly inside \(|y|<D_0\), so uniform convergence on bounded \(y\)-sets excludes even a bounded subsequence outside this circle, by compactness in the frame parameter.

Use averages over the roots in (8) with multiplicity. For fixed \(s\) they are holomorphic functions on the punctured disk for holomorphic integrands in \(w,r\) near this cluster. Indeed locally take fixed contours encircling the selected roots, integrate with the logarithmic derivative of the \(r\)-polynomial and divide by the count. This works at collisions too. We apply (2) at all selected roots on the circle \(|w|=a\). The targets form a compact subset on the irreducible positive lift \(F=0,\ r\ne0\) by (7) and (8). Irreducibility follows from the irreducible factor on the pairs of vectors and surjectivity onto the cone. Take the finite normalization of this punctured lifted surface. It is connected and locally irreducible, and the inverse image of the compact set is compact. These are the standard finiteness and connectedness facts for the normalization of an irreducible complex algebraic variety. Take a connected relatively compact open neighborhood there covering that inverse image and a small smooth starting patch on the positive lift, using finitely many relatively compact neighborhoods joined along paths. Its closed image from the compact closure stays in \(r\ne0\). Choose the ball radius \(\epsilon\) sufficiently small that (2) converges normally on a neighborhood of this image by (1). Also take it small enough to avoid the starting real chart and a fixed compact connector from its fluid side to the end in the actual exterior. Such a connector avoiding one point exists by open connectedness in three real dimensions. By real continuation and the actual trace, (2) then vanishes on the patch, hence on the complexification by maximal total reality, and throughout the indicated connected neighborhood in the normalization by holomorphic identity. In particular it vanishes at all the targets. These choices of \(\epsilon\) are independent of \(k,d\).

### The incident pole forces factorial decay

With brackets denoting the cluster average, homogeneity gives the identity on \(|w|=a\)
\[
        \sum_{\ell\ge0} w^{-\ell} E_\ell(s,w)=B(s,w),\qquad
        E_\ell=\left\langle Z_\ell(kr)
                    H_\ell(v_s+(w/r)^2 u_s)\right\rangle,
 \quad B=\left\langle-r p_c e^{ikd\cdot z}\right\rangle.                 \tag{9}
\]
Take \(C_1 D_0^{-2}\le1/2\). By (5) and boundedness of \(r\), the \(E_\ell\) extend holomorphically at zero, and for all sufficiently large \(\ell\) are bounded on the disk by \(4N_\ell\). More importantly,
\[
           |E_\ell(s,0)-H_\ell(v_s)|\le o_{\ell\to\infty}(1)N_\ell
\]
uniformly. Indeed \((w/r)^2\to0\) for the cluster and \(Z_\ell\) converges to 1 uniformly on the full bounded \(k r\)-disk. The incident term may have an essential singularity at zero. But (7) with bounded \(r\) gives \(|B(s,w)|\le C e^{C/|w|}\), uniformly in \(s\) for each experiment. Its coefficient of \(w^{-j}\), computed on radius \(1/j\) for large \(j\), is at most \(C^{j+1}/j!\) after enlargement of \(C\).

Take negative Laurent coefficients of (9), valid by the established convergence, and take the supremum on \(|s|\le bR\). The small error in \(E_j(s,0)\) is absorbed by the left side. For sufficiently large \(j\) we obtain
\[
              N_j\le C^{j+1}/j!+8\sum_{\ell>j} a^{j-\ell}N_\ell.       \tag{10}
\]
Choose \(\rho>0\) with \(8\sum_{u\ge1}(\rho/a)^u<1/2\), and shrink the geometric \(\epsilon\) to have \(C_0\epsilon<\rho\). For large \(j\), take the supremum of (10) with indices \(i\ge j\) after division by \(\rho^i\). It is finite by (3), and the supremum of the forcing is attained at \(i=j\) once \(j>C/\rho\). Thus \(N_j\le2 C^{j+1}/j!\). By (6) the physical centred harmonic of the outgoing FF4 has sup norm at most \(C'^{\,\ell+1}/(\ell!)^2\), since its coefficients are \(4\pi(-i)^{\ell+1}a_{\ell m}/k\), and \((2\ell-1)!!\ge\ell!\). Lemma 2 gives exactly the centred ball. This contradicts \(m>0\), because a polynomial vanishing on a sphere patch is divisible by the irreducible sphere equation by complexification, and then the lifted prime is \(r-R\). This proves the normal form. Finally in degree six \(n=3\), so \(m=1\), the constant term is absent and the weight bounds leave just the displayed linear, radial and leading terms.

