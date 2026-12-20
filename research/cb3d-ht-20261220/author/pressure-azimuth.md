# A local azimuthal test for the actual plane-wave phase and intensity

**Question and scope.** In three-dimensional sound-soft scattering at a prescribed \(k>0\) and a single unit plane \(p=e^{ikd\cdot x}\), is equality of complete complex far fields possible for distinct legal obstacles? This author result excludes half-turn counterexamples with a local azimuthal restriction on the actual field. No angular restriction is part of the original question. The test concerns any single legal realization, without a second wall, connectedness of a common exterior, analyticity of a wall, a common source ball, or a housing restriction.

## 1. Statement

Let \(D\) be any bounded nonempty path-connected smooth material with compact connected embedded one-sided full boundary and connected own exterior \(G\). Let \(U=p+v\) solve the Helmholtz equation throughout \(G\), vanish on the full wall, and have outgoing \(v\) in the three-dimensional Sommerfeld convention
\[
                 v(x)=\frac{e^{ik|x|}}{4\pi|x|}F(\hat x)+O(|x|^{-2}).
\]
Use spherical coordinates \(x=o+r\omega\) about any centre \(o\) on the chosen affine line parallel to \(d\). Use polar angle \(\theta\) from \(d\), azimuth \(\phi\), angular variable \(w=e^{i\phi}\), and generator \(T=\partial_\phi\). Away from the axis consider any one observable in
\[
        H=\frac{\bar p U}{p\bar U},\qquad
        H=|U|^2,\qquad
        H=\frac{TU}{U}-\frac{T\bar U}{\bar U}.                    \tag{A1}
\]
Use a patch where the indicated quotient is defined. The first is the doubled phase relative to the plane and the last is twice \(i\) times the angular phase derivative, with no choice of global phase. The conclusions for the first are unchanged with \(U/\bar U\), since the omitted factor is independent of \(\phi\). One may replace \(H\) throughout by \(L H\), where \(L=P(T)\) is **any fixed nonzero constant-coefficient linear differential operator in azimuth**, including the identity.

**Theorem.** Each of the following local properties, for just one observable and operator, implies invariance of \(D\) under every rotation around \(o+\mathbb R d\).

1. On an open fluid box \(I_r\times I_\theta\times I_\phi\) the function \(LH\), on each azimuthal arc with \(r,\theta\) fixed, is algebraic over \(\mathbb C(w)\). The polynomials and both their degrees may vary with the arc. It suffices that the set of such base pairs in the box has positive two-dimensional measure.
2. On such a box, for each \(\theta\) the kernel \((r,\phi)\mapsto LH(r,\theta,\phi)\) has finite separation rank. That is, it is a finite sum of products of one radial and one angular function. Even equality as a distribution with arbitrary distributional factors suffices. Rank and factors may depend on \(\theta\), and a positive-measure set of \(\theta\)'s suffices.

Conversely, a rotationally invariant material has these properties wherever defined. Thus neither local restriction can hold for the true fluid of a nonsymmetric half-turn example. The same conclusion applies to a mode in an exposed fluid room **once** exact physical equality there to the own total is established, and to a trial outgoing field vanishing on a complete legitimate wall whenever it is source-free throughout that own exterior. Exterior uniqueness supplies the actual field in the latter case.

For example, a local real relation \(P_1(w)\Re U+P_2(w)\Im U=0\) with nontrivial Laurent coefficients varying arbitrarily with \(r,\theta\) gives case 1. Indeed clearing it gives a linear relation for \(U/\bar U\), and the coefficient of that quotient cannot vanish identically unless the other one also does. More general algebraic phase relations are covered. Case 2 has no prescribed angular functions, and in particular requires no Laurent basis. Finite rank of a numerical sampling matrix will not supply the hypothesis.

A convolution version for angular distributions on complete circles is given in §6. The proof below includes the needed finite-azimuthal exclusion so that no continuation of a solution through an arbitrary smooth material is presumed.

## 2. Transferring a local relation

The complex total is real analytic in the fluid componentwise, by the constant-coefficient equation. A local chart of the axis complement uses \((r,\theta,\phi)\) with \(r>0\) and \(0<\theta<\pi\). The functions \(w,T,\partial_r\) are intrinsic real analytic there. Removing the axis leaves the connected open exterior path connected because a compact polygonal path in it can be perturbed off the line within its fluid clearance. Put \(K=LH\). Every finite derivative appearing below is a quotient of real analytic functions away from the axis. Products of sufficiently high powers of \(U\bar U\) clear all possible singular denominators, since \(p\) is never zero.

For the first property take integers \(N\ge0,D_0\ge1\). Form the square Wronskian, in the variable \(\phi\), of the functions
\[
                   w^m K^i,\qquad 0\le m\le N,\quad 0\le i\le D_0.       \tag{A2}
\]
A polynomial relation of these degrees makes the determinant vanish on the arc. As the integer pairs are countable, some fixed determinant vanishes for a positive-measure set of base pairs and all angles of the box. The vanishing sets used here are measurable since one can test on a countable dense set of angles. A real analytic function whose zero set has positive volume is identically zero on the connected domain. This fact follows in boxes by induction using one-variable uniqueness and Fubini, then by continuation. The cleared determinant therefore vanishes in the full exterior off the axis.

At large \(r\), \(|U|\ge1/2\) uniformly. The Wronskian vanishes on each entire angular circle and the indicated functions are analytic. Hence there is a polynomial relation with the same upper degrees on that circle. For justification, independent analytic functions on an interval admit by constant elimination a basis of germs with distinct increasing finite vanishing orders at some point. Their Wronskian has nonzero leading coefficient, the product of the leading coefficients times the Vandermonde of the orders. This would contradict the identity.

For the second property fix a rank bound \(M\). Vanishing of all minors of size \(M+1\) of
\[
                   \big(\partial_r^i T^j K\big)_{i,j\ge0}               \tag{A3}
\]
is necessary on the box at each \(\theta\) of rank at most \(M\). Distributional factors cause no difficulty. Local convolution in \(r,\phi\) with a product of two smooth approximate identities preserves the rank bound for the smoothed functions, and all the derivatives of the given analytic kernel converge on smaller boxes. Thus the determinant condition passes to the limit. As before some fixed bound \(M\) gives the minors' vanishing for a positive-measure set of \(\theta\)'s, using countably many minors and a dense set of base points. After clearing denominators the identities extend to the same entire domain.

Consequently at any fixed \(0<\theta<\pi\) the functions \(K(r,\theta,\cdot)\) for all large \(r\) lie in a single space \(V_\theta\) of continuous functions on the circle of dimension at most \(M\). To see it, at a fixed large \(r_0\) the angular analytic functions \(\partial_r^i K(r_0,\theta,\cdot)\) have span of dimension at most \(M\) by (A3) and the Wronskian argument. All their linear relations as germs extend around the circle. The Taylor series in \(r\) converges uniformly on that circle near \(r_0\) by compactness, so the closed span contains the nearby values. Any continuous functional annihilating the span then annihilates the whole radial family by analytic continuation in \(r\), proving the claim.

## 3. The prescribed plane isolates the angular response

With \(p_c=e^{ikd\cdot o}\) and \(t=1/r\), set
\[
       Z=e^{ik(1-\cos\theta)r},\qquad
       U/p=1+tZ B(t,\theta,\phi),\qquad
       B(0,\theta,\phi)=\frac{e^{ik\omega\cdot o}F(\omega)}{4\pi p_c}.
                                                                    \tag{A4}
\]
The amplitude \(B\) is holomorphic at \(t=0\), uniformly in real angles with each fixed number of angular derivatives. Indeed the true compact pressure representation is \(v=-S_k\partial_\nu U\) with \(\nu\) out of the material and kernel \(e^{ik|x-y|}/(4\pi|x-y|)\). It follows by the distributional equation of the zero extension and outgoing uniqueness after subtracting the plane. In the layer integral
\[
  |o+r\omega-y|=r\sqrt{1-2t\omega\cdot(y-o)+t^2|y-o|^2}
\]
with the branch one at zero after division by \(r\). The difference of the distance and \(r\) is analytic at zero, uniformly on the compact wall, which proves (A4). For each \(\theta\), the leading coefficient \(B_0=B(0,\theta,\cdot)\) is holomorphic on \(\mathbb C^*\) in \(w\), by the compact Fourier integral and the Laurent expressions for \(\cos\phi,\sin\phi\). Write \(B_0^\sharp(w)=\overline{B_0(1/\bar w)}\).

At fixed real \(\theta\) write the three respective observables as
\[
 \frac{1+tZ B}{1+t Z^{-1}\bar B},\qquad
 (1+tZ B)(1+tZ^{-1}\bar B),\qquad
 T\log(1+tZ B)-T\log(1+tZ^{-1}\bar B).
\]
Only convergent logarithms near one are used in this display. Put \(D_1=I\) in the first two cases and \(D_1=T\) in the last, let \(\sigma=+1\) for the intensity and \(\sigma=-1\) otherwise, and put \(K_0=L1\) for the first two cases and zero for the last. Then
\[
           t^{-1}(K-K_0)
                  = Z L D_1 B_0+\sigma Z^{-1} L D_1 B_0^\sharp+O(t).       \tag{A5}
\]
Here \(0<\theta<\pi\), so \(k(1-\cos\theta)>0\).

In the algebraic case take sequences \(r\to\infty\) with \(Z=1,i\) separately. The affine change to the left side of (A5) preserves the upper degrees in (A2). Normalize the polynomial coefficient vector to Euclidean norm one on each circle and extract a convergent subsequence. It follows that each limiting function satisfies a nonzero polynomial identity of the same degree bounds on \(\mathbb C^*\), first on the circle and then by holomorphic uniqueness.

A single-valued holomorphic function on \(\mathbb C^*\) obeying such a relation has no exponents beyond \([-N,N]\) in its Laurent series. In fact write the equation as \(\sum_{i=0}^j p_i(w)f^i=0\) with the highest nonzero coefficient \(p_j\). Necessarily \(j\ge1\). At either end \(0,\infty\) there are no other nearby roots of \(p_j\), and the monic polynomial root bound gives
\[
               |f|\le1+\max_{i<j}|p_i/p_j|
                     \le C\max(|w|,|w|^{-1})^N .
\]
Thus both limits in (A5) are Laurent polynomials in that band. Solving the two scalar equations gives the same conclusion for \(LD_1 B_0\) and \(LD_1 B_0^\sharp\). The symbol \(P(im)\) of \(L\) has only finitely many integer zeros. Accounting also for the possible factor \(im\), the actual measured function \(e^{ik\omega\cdot o} F(\omega)\) has a finite azimuthal band, independent of \(\theta\).

## 4. Separation rank with arbitrary angular factors

Write \(B(t,\omega)=\sum_{j\ge0} t^j B_j(\omega)\) in (A4). For fixed \(\theta\), the expansion of \(K\) through any finite order in \(t\), on \(|Z|=1\), has Laurent-polynomial coefficients in \(Z\) valued in the continuous functions of \(\phi\), with uniform remainders there. This follows directly from the three displayed expressions before (A5). At each order \(j+1\), the coefficient of the carrier \(Z^1\) is exactly
\[
                             L D_1 B_j.                             \tag{A6}
\]
For the phase quotient the numerator has only powers zero and one of \(Z\) and the inverse denominator only nonpositive powers. For intensity the product term has power zero. For the logarithms the power one comes from the linear term only.

All these coefficients belong to \(V_\theta\). Indeed apply any continuous functional annihilating \(V_\theta\) to \(K\). Its value is identically zero at large radius. At order zero take \(r\to\infty\) with \(Z\) equal to any prescribed number on the unit circle. This kills the constant-order polynomial for all \(Z\). Subtract, divide by \(t\), and repeat to any fixed order. All coefficients vanish under every such functional, which proves the assertion. No radius-dependent choice of a different span is made.

We show why even this latitude-dependent span forces a finite azimuthal band. Inserting \(v=p_c e^{ikr}B/r\) into the Helmholtz equation gives
\[
        2ik(j+1) B_{j+1}
                         =\big(\Delta_{S^2}+j(j+1)\big)B_j .           \tag{A7}
\]
These are triangular polynomials of every degree in \(\Delta_{S^2}\) applied to \(B_0\), with nonzero leading coefficients. Thus \(L D_1\Delta_{S^2}^j B_0\) restricted to the chosen latitude lies in \(V_\theta\) for every \(j\).

Let \(b_\ell\) be the spherical harmonic component of degree \(\ell\) of \(B_0\), and let \(\Lambda\) be any continuous functional on the angular circle annihilating \(V_\theta\). Set \(a_\ell=\Lambda((LD_1 b_\ell)(\theta,\cdot))\). For constants \(C,A,s\) one has
\[
                 |a_\ell|\le C(1+\ell)^s A^\ell/\ell! .
\]
Indeed in the compact Fourier integral for \(B_0\), Taylor powers of the exponential of order less than \(\ell\) are polynomials on the sphere of lower degree, orthogonal to degree \(\ell\). The tail has this factorial bound in \(L^2\). Point evaluation on degree \(\ell\) costs \(\sqrt{(2\ell+1)/(4\pi)}\) by rotational invariance and trace of the orthogonal projector, and the azimuthal differential multipliers cost only polynomial growth. This justifies all angular moment sums. From (A7),
\[
                 \sum_{\ell\ge0}[\ell(\ell+1)]^j a_\ell=0
                                         \quad(j\ge0).
\]
The entire function \(\sum_\ell a_\ell\cos((\ell+1/2)s)\) has all derivatives zero at \(s=0\), since the squared frequency is \(\ell(\ell+1)+1/4\). Orthogonality on \(0\le s\le2\pi\) now gives each \(a_\ell=0\). Consequently
\[
                  (L D_1 b_\ell)(\theta,\cdot)\in V_\theta
                                    \quad\text{for every }\ell.         \tag{A8}
\]

Choose one \(0<\theta<\pi\) where every nontrivial azimuthal coefficient of every \(b_\ell\) is nonzero. This excludes a countable union of discrete sets, since each nonzero order coefficient has its nontrivial analytic associated Legendre factor. If the azimuths of \(B_0\) were unbounded in absolute value then so would those surviving \(L D_1\), whose symbol has only finitely many exceptional orders. The finite Laurent polynomials on the left of (A8) would have unbounded maximal absolute exponents. A subsequence with strictly increasing maxima is linearly independent, contradicting \(\dim V_\theta\le M\). This proves the finite-band assertion also under the second hypothesis.

## 5. Excluding a transverse physical wall with a finite band

Here are details independent of any assertion equating finite azimuthal band with symmetry. No finite bound on total spherical degree is available or needed. Suppose \(B_0\) has a finite azimuthal band. Take integers \(m_-\le0\le m_+\) to be the minimum and maximum of the orders actually present together with zero. By (A7) each missing order stays absent at every power of \(t\), and convergence at infinity gives
\[
              U=\sum_{m=m_-}^{m_+} C_m(r,\theta)w^m
                                       \quad\text{for large }r.           \tag{A9}
\]
If both indices are zero this immediately makes \(TU=0\) everywhere by analyticity. Otherwise put \(n=m_+-m_->0\). The scalar equation \(\prod_{m=m_-}^{m_+}(T-im)U=0\) holds first at large radius and then throughout the connected fluid. The coefficients in (A9) extend unambiguously as functions of the fluid **point** off the axis by
\[
             C_m(x)=w(x)^{-m}
                 \prod_{\substack{m_-\le j\le m_+\\j\ne m}}
                               \frac{T-ij}{im-ij}\,U(x).
\]
They are analytic and locally constant along angular arcs in the fluid, with reconstruction (A9). This neither requires complete circles inside the fluid nor identifies coefficients on disconnected arcs of the same circle.

If the angular generator is transverse to the wall anywhere, its point has positive distance from the axis. There is a small chart in which the wall is \(\phi=g(r,\theta)\), with the fluid on one side. Restrict to a small interval on the fluid side and take the zero trace in (A9). The two polynomials
\[
        P_x(w)=\sum_{m=m_-}^{m_+} C_m(x) w^{m-m_-},
    \qquad
        Q_x(w)=\sum_{m=m_-}^{m_+}\overline{C_m(x)} w^{m_+-m}              \tag{A10}
\]
have a common zero \(w=e^{ig(r,\theta)}\) for every point of a fluid open patch. This uses local constancy on the angular interval and continuity of \(U\) at the real wall, without extending the solution through the wall. The resultant with degrees \(n,n\) is a real analytic function of \(x\), so it vanishes throughout the connected fluid off the axis. The elementary resultant facts needed here follow by the determinant of \((a,b)\mapsto aP_x+bQ_x\) from two copies of the polynomial space of degree \(<n\) to the space of degree \(<2n\). A common root kills surjectivity. At exact degrees \(n,n\), coprimality would give injectivity by polynomial division.

Fix \(0<\theta<\pi\) for which both nonzero extreme orders, if present, have nonzero coefficients in \(B_0\). Such a latitude exists by analyticity and their definition. At large real \(r\), divide the two polynomials by the nonvanishing plane constants \(p,\bar p\) respectively. At this latitude the resulting pair is
\[
         w^{-m_-}(1+tZ B(t,w)),\qquad
         w^{m_+}(1+t Z^{-1} B^\sharp(t,w)),                              \tag{A11}
\]
where \(B^\sharp\) conjugates the Laurent coefficients for real \(t\) and reverses the exponents, with analytic extension in \(t\) by conjugating Taylor coefficients. Their resultant is a finite Laurent polynomial in \(Z\) with coefficients analytic at \(t=0\). It vanishes for \(t=1/r\) and \(Z=e^{ik(1-\cos\theta)r}\) at every sufficiently large radius. The coefficient separation argument of §4 proves that it vanishes identically for small \(t\) and all \(Z\ne0\).

Fix a sufficiently small positive \(t\). For every \(|Z|=1\) both leading and constant coefficients in (A11) are nonzero by the choice of latitude and continuity at \(t=0\) for an extreme order different from zero, and by the unit constant term plus \(O(t)\) at order zero. Thus the two polynomials have some finite nonzero common root for every such \(Z\). Each root must satisfy
\[
                       t^2 B(t,w)B^\sharp(t,w)=1 .                     \tag{A12}
\]
The left side is a finite Laurent polynomial and is uniformly \(O(t^2)\) on \(|w|=1\). For small \(t\) this equation has only finitely many solutions in \(\mathbb C^*\). Each determines at most one \(Z\) from the first equation of (A11), contradicting availability of every choice on the unit circle.

In the case \(m_-=m_+=0\), the transverse chart would instead make \(U\) vanish on a fluid open patch by \(TU=0\) and the real wall trace, contradicting the unit plane at infinity. In all cases the angular generator is tangent everywhere on the entire smooth compact wall. Its complete flow therefore preserves the wall. Every material point follows an orbit avoiding the wall, so remains inside the material, and the inverse rotation gives equality of the sets. Conversely rotation invariance of \(D\) preserves the incident plane, and exterior uniqueness gives invariance of \(U\) and the claimed local properties.

## 6. Angular distributions and limits of the test

For the algebraic property one may use a convolution operator \(L\) on the full circle with any fixed distribution as kernel, provided its Fourier multipliers \(\lambda_m\) satisfy
\[
           (\lambda_m,\lambda_{-m})\ne(0,0)
                         \quad\text{for every sufficiently large }|m|.    \tag{A13}
\]
For the separation-rank property it suffices to assume \(\lambda_m\ne0\) for every sufficiently large \(|m|\). Condition (A13) alone also suffices for intensity and the logarithmic derivative in (A1). These statements require that the box of the hypothesis lie in a connected open parameter region \((r,\theta)\) of complete fluid circles extending to the large-radius region. For quotients use a region where \(U\) is nonzero on those circles. This extra condition is unnecessary for the local differential theorem. It avoids evaluating a distribution against a field across missing angular arcs or through a pole of a quotient.

Indeed distributional convolution preserves real analyticity on the complete-circle region by local uniform analytic extension in the base and the compact angular variable. Equivalently, on compact subregions the angular coefficients decay exponentially while the distributional multipliers grow at most polynomially, the latter by the defining finite-order bound on the compact circle. In particular the two functions on the right of (A5) remain holomorphic on \(\mathbb C^*\) because the unfiltered coefficients decay faster than every geometric rate in both directions. The same Wronskian transfer on the connected tube and (A5) prove the filtered Laurent bound. Both \(B_0\) and \(B_0^\sharp\) are tested, so (A13) recovers all sufficiently high orders of the original \(B_0\) as zero. For the rank property the entire argument (A6)–(A8) works for the polynomially bounded multipliers. In the intensity and logarithmic cases the coefficient at \(Z^{-1}\) is also exactly \(\sigma LD_1 \overline{B_j}\) for real angular variables. Applying the same moment argument to this coefficient detects the reversed orders as well, giving the assertion under (A13).

A nonzero angular distribution without any visibility assumption does not suffice. For instance the averaging projection has only \(\lambda_0\ne0\) and returns a constant angular function on every circle, even for the exterior of a displaced ball not centred on the chosen line. A projection onto just odd orders would also vanish in a half-turn symmetric experiment by design. These examples concern the inference from a filtered observable and do not provide distinct equal-field materials.

The test does not derive algebraicity or finite separation rank from the presence of two real zero walls. The vanishing of all odd azimuthal orders is compatible with arbitrarily many independent even orders and does not imply either hypothesis. What identifies the stipulated pure wave in the proof is its exact demodulation in (A4), the freely sampled fast phase at each latitude, and the outgoing branch regular in \(1/r\). Replacing the incident plane by a superposition changes these steps.

## 7. A test directly on the measured complex far field

The following property, evaluated on any single angular rectangle of positive side lengths away from the poles, is **equivalent** to full axial symmetry of a legal realization about the chosen line
\[
        e^{ik\omega\cdot o} F(\omega)
                   =\sum_{j=1}^{M} a_j(\theta)b_j(\phi)
                       \quad \text{for some finite } M .                \tag{A14}
\]
Arbitrary distributional factors are allowed. No second incident direction enters. Only the equality of the complete functions on the indicated rectangle is meant. A finite rank bound for one discretization gives no such conclusion. This criterion is invariant under moving \(o\) along the same line since the additional factor then depends only on \(\theta\).

Here is the proof. For a real analytic function on the full sphere, finite \((\theta,\phi)\)-rank on a rectangle propagates to all \(0<\theta<\pi\) and all azimuths by the mixed-minor argument (A3), replacing \(\partial_r\) by \(\partial_\theta\). Thus all its latitude restrictions belong to one finite-dimensional space of continuous functions of \(\phi\). The map of latitude into that Banach space extends analytically through \(\theta=0\) by the parametrization of the sphere and compactness of the angular circle. Its Taylor coefficients still belong to the finite-dimensional subspace by closedness. Each coefficient is a Laurent polynomial, by substitution of the local analytic coordinates \(\sin\theta\cos\phi,\sin\theta\sin\phi\) into the convergent Taylor series about the pole. The span of the coefficients has a finite basis drawn from them, and the union of the azimuthal orders of this basis is finite. The same band therefore contains the function near the pole and hence everywhere by analyticity. For (A14) use the compact Fourier formula (A4) and §5. Conversely rotation covariance gives only order zero for a fully symmetric material.

This polar argument gives another local alternative in §1. For a positive-measure set of radii in a fluid box, assume finite rank of \(LH\) in \((\theta,\phi)\) at each such radius, using a local differential operator as in §1. The mixed determinants with \(\partial_\theta,T\) extend after clearing denominators to the full fluid off the axis, again choosing a fixed minor size by countability. At every sufficiently large radius the observable is real analytic on the whole sphere, including the poles since \(T\) is the smooth rotation generator. At each such radius the preceding argument gives a finite azimuthal band. Some integer bound holds on a positive-measure set of radii by countability, as the missing Fourier coefficients can be tested at countably many dense latitudes. Analyticity of each coefficient in \(r\) gives that same bound throughout the large-radius interval. The two limits (A5) now imply a finite band for \(B_0\), completing the proof.

The complex data and prescribed axis matter for (A14). For a sphere translated transversely by a nonzero vector \(a\) from a centre on the line, the full far field acquires the factor \(e^{ik(d-\omega)\cdot a}\) by translating the physical solution and restoring the unit incident coefficient. Its intensity is unchanged and depends only on latitude, yet that displaced sphere lacks symmetry about the original line. Thus the analogous far-field intensity criterion is false. The true total intensity in §1 retains interference with the plane and behaves differently.
