# The incident axis and symmetrized angular intensity from two real shell modes

## Statement

Let \(\bar C\subset D\) be two distinct strictly nested original sound-soft bodies, and \(W=D\setminus\bar C\). Fix \(k>0\). Choose a smooth closed separating surface \(\Sigma\) in \(W\) enclosing \(\bar C\), with the normal pointing away from \(C\), for example a sufficiently small exterior offset of \(C\). Take real Dirichlet shell eigenfunctions \(f,g\) of eigenvalue \(k^2\). Using only their local interior values, define, for sufficiently small \(t\in\mathbb R^3\),
\[
 B_{fg}(t)=\int_\Sigma
       [g(x)\partial_{\nu(x)} f(x+t)-f(x+t)\partial_{\nu(x)}g(x)]\,dS(x),
 \qquad H_{fg}(t)=B_{fg}(t)-B_{gf}(t).
\]
The normal derivative of the translated function uses the normal at \(x\). The alternating germ \(H_{fg}\) is analytic, even, solves Helmholtz in the variable \(t\), and depends only on the exterior product \(f\wedge g\); it is independent of the chosen homologous separating surface (as a germ).

Suppose the two bodies match for the unit plane \(e^{ikd\cdot x}\) and full complex FF4 column \(F\) at that one experiment. For the real plane of the physical shell modes, choose any real basis \(f,g\). Then there exists a nonzero real \(c\) for which
\[
 H_{fg}(t)
 =c\left[\int_{S^2}\cos(k\theta\cdot t)\,
            {|F(\theta)|^2\over\int|F|^2}\,d\theta-\cos(kd\cdot t)\right]. \tag{1}
\]
The identity extends this particular germ to an entire function on \(\mathbb C^3\). The even finite signed spectral measure representing it on the unit sphere is unique. Its only atoms are a nonzero pair of equal mass at \(d,-d\); its remaining density is a nonzero constant times the normalized antipodally symmetrized intensity. With the overall sign chosen so that the atoms are negative, the density is nonnegative and does not vanish identically on any open patch. The absolute normalization of the intensity in (1) is its spherical integral, not the value at one observation angle.

If \(k^2\) has multiplicity exactly two, this gives a canonical fixed-pair test. Pick *any* real basis of the shell eigenspace (no incident data, exterior solution or matching direction is used in its construction). Set
\[
 a_m(v)=(-1)^m k^{-2m}\partial_v^{2m}H_{fg}(0),\qquad v\in S^2.
\]
At a match these real functions converge pointwise to zero except at \(v=\pm d\), where the limit is the same nonzero constant. Uniformly on the sphere,
\[
 a_m(v)=-c(d\cdot v)^{2m}+O(m^{-1}).
\]
In particular the direction line is recovered by the matrix limit
\[
 \frac{\int_{S^2} vv^\mathsf{T}\,|a_m(v)|^2\,dv}
      {\int_{S^2}|a_m(v)|^2\,dv}\ \longrightarrow\ d d^\mathsf{T}. \tag{2}
\]
The denominator is positive for all sufficiently large \(m\). An absence of this limit or a limit different from a rank-one orthogonal projection excludes every plane; a different line from the prescribed \(d\) excludes that experiment. The signed measure of (1) yields the complete normalized even part of the physical scattered intensity using only the interior shell eigenspace. For larger multiplicity these tests apply to the exterior product of the unknown physical modes, not necessarily to every pair.

There is also a finite-shift test before antisymmetrization. For the actual complex mode \(U\) and any \(N\ge2\) different sufficiently small real translations \(t_j\), the Hermitian flux matrix
\[
 K_{ij}={1\over 2ik}\int_{\Sigma}
 \left[\partial_\nu U(x+t_i)\overline{U(x+t_j)}
       -U(x+t_i)\partial_\nu\overline{U(x+t_j)}\right]\,dS
\]
has exactly \(N-1\) positive eigenvalues and one negative eigenvalue. The test uses the complex phase plane of the unit physical experiment; it imposes no further illumination on the bodies.

## Proof

Real analyticity and the Helmholtz equation hold for translations in an interior tube about the compact surface. The second Green identity makes the integrals invariant under deformations of the integrating surface through regions on which both factors are defined. For any two separating surfaces a common sufficiently thin exterior offset of \(C\) can be used: the compact regions between this offset and each surface stay a positive distance from the material boundaries on their fluid side. This comparison proves independence as germs. In \(B_{gf}(-t)\) translate the surface by \(-t\) and exchange the two factors; invariance under the small isotopy gives \(B_{gf}(-t)=-B_{fg}(t)\). This also proves evenness and the alternating dependence.

Under a match, Rellich and exterior uniqueness give the actual field \(U=p+s_C\) as a shell Dirichlet mode, zero on both walls. Its real and imaginary parts are linearly independent there since a rephasing real on a nonempty open shell set would be real in the whole exterior of \(C\), impossible for a plane plus an \(O(1/r)\) field. For small \(t_i\), both \(U_i(x)=U(x+t_i)\) and \(U_j(x)=U(x+t_j)\) solve Helmholtz outside \(\Sigma\) all the way to infinity: the shifted copies of \(\bar C\) stay strictly inside \(\Sigma\). The incident terms are \(a_i p\) with \(a_i=e^{ikd\cdot t_i}\); the outgoing fields have FF4 columns \(F_i(\theta)=e^{ik\theta\cdot t_i}F(\theta)\).

Green's identity transports the flux to a large sphere. The flux for two planes vanishes by the interior Green identity. The outgoing–outgoing conjugate flux tends to \(2ik(4\pi)^{-2}\int F_i\bar F_j\). The mixed flux from the outgoing field in the first slot against the conjugate plane in the second is \(-\bar a_j F_i(d)\); the other mixed term is \(a_i\overline{F_j(d)}\), using the outgoing layer far-field representation on the enclosing sphere (the sign corresponds to \(\partial_\nu U_i\,\bar U_j-U_i\partial_\nu\bar U_j\)). Since \(F_i(d)=a_i F(d)\), these two terms together equal \(a_i\bar a_j\) times their common value at \(t_i=t_j=0\). The unshifted flux is zero since the exterior surface flux equals the flux at the sound-soft inner boundary. Consequently the mixed contribution is \(-a_i\bar a_j[2ik(4\pi)^{-2}\int|F|^2]\). Altogether
\[
 K_{ij}={1\over16\pi^2}\int_{S^2}
 [e^{ik\theta\cdot(t_i-t_j)}-e^{ikd\cdot(t_i-t_j)}]\,|F(\theta)|^2\,d\theta . \tag{3}
\]
The column \(F\) is real analytic in observation direction by its compact boundary representation and is not identically zero, as the incident plane never vanishes on the wall.

Take \(t_i=t,t_j=0\), retaining the flux *before* division by \(2ik\). Write \(U=\alpha f+\beta g\) with \(\Im(\alpha\bar\beta)\ne0\) by real independence. The imaginary part of this flux is \(\Im(\alpha\bar\beta)H_{fg}(t)\) for real \(t\). By (3) it is \(k/(8\pi^2)\) times the angular cosine difference integrated against \(|F|^2\). This proves (1) with nonzero real coefficient. The Fourier transform of an even finite measure on the compact sphere is entire and agrees with its cosine transform. A measure whose transform vanishes on an open real ball has all homogeneous moment integrals zero and is identically zero by density of restrictions of real polynomials. Thus the atomic and absolutely continuous parts are determined by the local germ, with only its scaling changing under a basis change. The relative normalization of the density follows by dividing by minus the sum of the atomic masses.

Differentiating (1) gives the stated uniform estimate since the physical density is bounded and \(\int_{S^2}|\theta\cdot v|^{2m}d\theta=4\pi/(2m+1)\), independent of \(v\). For (2), the squared \(L^2\) norm of the leading term is \(c^2\,4\pi/(4m+1)\); the remainder has \(L^2\) norm \(O(1/m)\). The relative difference of the square integrals, and of those integrals after multiplication by any component of \(vv^\mathsf{T}\), tends to zero by Cauchy–Schwarz. The normalized weights \((d\cdot v)^{4m}\) concentrate in any two fixed caps about \(\pm d\), proving the limit.

Finally the first term of (3) is positive definite for distinct locations. Indeed an exponential sum \(\sum_j c_j e^{ik\theta\cdot t_j}\) vanishing on the open support of \(|F|^2\) vanishes on the whole sphere. Up to a harmless change of sign of the locations it is the outgoing far field of the corresponding finite free point sources. Rellich, continuation in the connected punctured space, and the distinct singularities force all coefficients to vanish. Thus (3) is positive definite on the codimension-one nullspace of its subtracted rank-one term. Its diagonal is zero, so its trace is zero and the final eigenvalue is strictly negative for \(N\ge2\).
