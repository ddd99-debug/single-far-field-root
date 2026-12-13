# Axial incidence on the pattern of a uniform circular source

## Statement

The single uniform real ring source at axial incidence satisfies the phase, radial stationary-level and large-radius no-wall conclusions below for the specified gains and all complex scales.

## Proof

Let \(k>0\), \(p(x)=e^{ikz}\), and \(c=k/(8\pi^2)\). Let \(\mu\) be arclength on the radius-\(R\) circle in \(z=0\), let \(s_*=\Phi^+*\mu\) with \(\Phi^+(x)=e^{ik|x|}/(4\pi|x|)\), and put \(f(\omega)=\int e^{-ik\omega\cdot y}\,d\mu(y)\). Thus \(f(\vartheta)=2\pi R J_0(kR\sin\vartheta)\), \(Hf\) is real on real space, and \(\Im s_*=(c/2)Hf\). At finite real gain \(\lambda\), the candidate total for a nonzero scalar \(A\) and pattern \(Af\) is
\[
                     U=p+A(s_*+\lambda Hf).
\]
This is the actual sound-soft total if it vanishes on a complete wall enclosing the ring. Conversely, any actual realizer has the ring strictly inside its material and its actual exterior field agrees with this formula. Removing the source circle from its connected own exterior preserves connectivity. Rellich then gives the equality there, the distributional equation excludes any source in the open exterior, and the local nonzero logarithmic single-layer coefficient excludes a source point on the smooth wall. The same reasoning appears in [the planar filament proof](./projective-single-plane-realizers-of-planar-filament-sources.md).

For every \(R>0\) and every \(A\) with \(\Re(1/A)\ne0\), no such wall exists, for any \(\lambda\in\mathbb R\). For all sufficiently large \(kR\), the conclusion holds for every nonzero \(A\). In particular no large uniform ring, with any fixed complex load or finite real feedback gain, can give the two complete soft tori in the original problem. The estimates below impose no symmetry on a candidate wall. The incident plane is axial throughout.

## The unbounded radial direction

The real-valued quadrature of \(U/A\) given by its imaginary part extends to the entire function
\[
 V(\rho,z)=\Re(1/A)\sin(kz)+\Im(1/A)\cos(kz)+(c/2)Hf(\rho,z).
\]
Hold a real radius \(\rho>R\) and complexify \(z=s+it\). In the outgoing ring integral the squared distances are
\[
       \rho^2+R^2-2\rho R\cos\psi+z^2 .
\]
The positive real square root extends by its principal branch off the closed cuts \(s=0,\ |t|\ge\rho-R\). This provides a joint holomorphic germ in \((\rho,z)\) at every good point, since the compact source ring stays a positive distance in the squared-distance plane from the cut. On the real \(z\)-axis the extension agrees with the actual outgoing wave. Since \(f\) is real and even in its polar coordinate, \(Hf(\rho,it)\) is real. Thus for \(\Re(1/A)\ne0\), \(\Im V(\rho,it)=\Re(1/A)\sinh(kt)\ne0\) everywhere on the excluded cuts.

All zeros of \(V\) have uniformly bounded \(|t|\) for real \(\rho,s\). The two opposite plane atoms making up its sine-cosine part both have nonzero coefficients. On division by \(e^{k|t|}\) the diffuse integral tends uniformly to zero, using the dominating weight \(e^{-k|t|(1\pm\omega_z)}\) in its angular integral. On \(|t|\le T\), the diffuse integral tends to zero uniformly when \(\rho^2+s^2\to\infty\), by real-space decay of the spherical Fourier transform uniformly over the compact family of weights \(e^{-kt\omega_z}f(\omega)\). The ring Green integral also tends uniformly to zero there on its physical branch: the squared distance has real part at least \((\rho-R)^2+s^2-T^2\), and the imaginary part of the principal square root is bounded by \(|t|\) (square the explicit real and imaginary parts, or use the triangle inequality on the real distance vector). Meanwhile \(|p|=e^{-kt}\) stays bounded below. Thus at all simultaneous complex roots of \(U,V\) on the indicated branch both \(|t|\) and \((\rho^2+s^2)^{1/2}\) are bounded.

The projection onto \(\rho\) of these common roots is a closed locally real-analytic subset of \((R,\infty)\). Indeed over a compact radius subinterval all roots lie in a compact longitudinal box. A root sequence cannot approach a cut at finite \(\rho>R\), since the entire continuous \(V\) is nonzero there. Every fiber is finite, since \(V\) is nonidentically zero and the roots are contained in this compact holomorphic region. At a fixed radius isolate its common roots in disks, prepare \(V\) in \(z\), and take the resultants with the local holomorphic \(U\). In a smaller real radius interval the union of the zero sets of these finitely many resultants is exactly the projection. Compactness and the nonvanishing on the cuts exclude any additional roots.

The projection contains no interval. Otherwise the identity theorem on the connected one-dimensional real base gives every \(\rho>R\), contrary to boundedness. A complete wall enclosing the ring would supply an interval of real roots. Its open material contains a ball about a source point, and every vertical line through the ball exits the bounded material at a boundary point. The exterior equality gives the prescribed zero there, yielding the contradiction.

This argument in fact works for any compact real signed source measure in the horizontal plane when the proposed wall encloses its support strictly and \(\Re(1/A)\ne0\). Choose a horizontal line passing through an outermost support point in a chosen support direction, and vary its base \(b\) outward beyond the supporting line in the plane. All squared distances along a longitudinal fiber still have the form \(|b-y|^2+z^2\) and the imaginary-cut test for \(V\) still holds since \(\Im \Phi^+*\mu(\rho,it)\), interpreted by its entire real-analytic continuation \((c/2)Hf\), is real by evenness in \(z\). The real open material again gives an interval. The finite signed measure yields smooth analytic \(f\) and the same fixed-strip bounds. An actual source carried strictly inside an inner obstacle is one setting for the strict-enclosure assumption.

## The optical phase and a radial stationary level

For any hypothetical complete wall in the statement the scattered pattern is the physical \(F=Af\) with incident angular measure \(\alpha=\delta_d+\lambda F\,dS\). Derive its optical identity before selecting a phase. For a smooth angular incidence \(g\), denote the wall's outgoing operator in our \(1/(4\pi r)\) normalization by \(T\). The lossless scattering matrix is \(S=I+icT\), \(c=k/(8\pi^2)\), from the incoming and outgoing coefficients of a Herglotz wave on large spheres; its unitarity is Green's conservation of flux with zero trace on the wall. Expanding \(\|Sg\|^2=\|g\|^2\) gives \(2\Im\int\bar g\,Tg=c\|Tg\|^2\). These normalizations and the flux derivation are also given in [the checked physical feedback proof](scalar-feedback-root-count-fixed-pairs-and-fixed-pattern-full-packet.md) and [its independent receipt](real-feedback-count-and-fixed-far-pattern-convex-hull-gap-review-01/binding.json). Replace the atom of \(\alpha\) by real nonnegative smooth approximate identities of mass one, keeping \(\lambda F\) fixed. The physical boundary solve and its smooth far-field kernel give uniform convergence with every angular derivative \(Tg\to F\). Bounded total variation permits passage in the duality pairing. Hence \(2\Im(F(d)+\lambda\int |F|^2)=c\|F\|^2\). The second term is real for real \(\lambda\), so for \(A=iM\) and real \(f(d)\) this gives precisely \(M f(d)=(c/2)M^2\|f\|^2\).


It remains to consider \(A=iM\) with \(M\ne0\) real. Any full-wall realizer satisfies
\[
 M f(d)=(c/2)M^2\|f\|_2^2 .
\]
Here \(f(d)=2\pi R>0\). Thus \(M=2 f(d)/(c\|f\|_2^2)>0\) is determined. Set \(a=kR\) and let \(\rho>R\) be the last material point along the outward radial ray in the ring plane from a point of the ring. This point exists at positive distance from the ring. The \(z\) derivative of the total there is \(ik\) because all ring terms are even in \(z\). The total gradient at a smooth zero wall is a complex multiple of a real normal. Its \(z\) component is nonzero purely imaginary, hence its entire real part is zero. The zero and radial derivative of \(\Re U\), followed by the optical condition, give
\[
 I(a,b)=I(a,a),\qquad \partial_b I(a,b)=0,\qquad b=k\rho>a,
 \qquad I(a,b)=\int_0^\pi J_0(a\sin\theta)J_0(b\sin\theta)\sin\theta\,d\theta .
                                                                  \tag{1}
\]
Indeed \(Hf(\rho,0)=(2\pi)(2\pi R)I(a,b)\), and \(\|f\|_2^2/f(d)=(2\pi)(2\pi R)I(a,a)\). Neither equation in (1) depends on \(\lambda\).

Uniformly for \(b\ge a\to\infty\), one has
\[
              a I(a,b)=\sqrt{a/b}\,J_0(b-a)+O(a^{-1/2}).           \tag{2}
\]
On the two endpoint caps \(\sin\theta<a^{-1/2}\) the absolute value of the integrand after multiplication by \(a\) is bounded by \(C\sqrt{a/b}\), using \(|J_0(x)|\le C(1+x)^{-1/2}\). Their contribution is \(O(a^{-1/2})\). On the rest of the interval insert \(J_0(x)=(2/(\pi x))^{1/2}[\cos(x-\pi/4)+O(x^{-1})]\). The total remainder is \(O(a^{-1/2})\). The product contributes \(\sqrt{a/b}/\pi\) times the integrals of \(\cos((b-a)\sin\theta)\) and \(\sin((b+a)\sin\theta)\). Restore the caps at the same cost. The first integral is \(\pi J_0(b-a)\); the second is \(O((a+b)^{-1/2})\) by integration by parts away from \(\pi/2\) and a quadratic stationary-phase bound near it. The same proof after up to two differentiations in \(b\) gives, in particular,
\[
       a\,\partial_b^2 I(a,b)=\sqrt{a/b}\,J_0''(b-a)+O(a^{-1/2})
\]
for \(b-a\) in a fixed bounded interval. The derivative of the Bessel factor supplies \(\sin^2\theta\) and the twice-differentiated cosine leading term; derivatives of the amplitude have lower order. The caps remain bounded as above, using the differentiated Bessel estimates. The Bessel asymptotics and their differentiated versions are given in [NIST DLMF §10.17](https://dlmf.nist.gov/10.17).

Choose \(\delta>0\) with \(J_0''(u)<-1/4\) on \([0,\delta]\). Then \(I(a,\cdot)\) is strictly concave on \([a,a+\delta]\) for large \(a\). A stationary point strictly to the right of \(a\) in that interval has a value strictly greater than \(I(a,a)\). On \(b\ge a+\delta\), (2) and \(\sup_{u\ge\delta}|J_0(u)|<1\) give \(I(a,b)<I(a,a)\) for large \(a\). The latter strict bound follows from the angular mean of the unit exponential, strict for every \(u>0\), and decay at infinity. This excludes (1) throughout.

There is also an exact criterion independent of asymptotic errors. If \(I(a,a)\ge I(b,b)\) for every \(b>a\), Cauchy–Schwarz gives \(I(a,b)<I(a,a)\) for every \(b>a\). Equality would make \(J_0(a\sin\theta)\) proportional to \(J_0(b\sin\theta)\), and their constant and quadratic coefficients at \(\sin\theta=0\) would force \(a=b\). The argument above does not settle every intermediate \(a\) in the pure imaginary scaling. 
