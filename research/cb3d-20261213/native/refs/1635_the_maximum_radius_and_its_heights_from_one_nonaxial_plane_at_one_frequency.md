# The outermost circles of a sound-soft surface of revolution from one fixed plane

## Statement

Let an original bounded nonempty smooth material with connected material, compact connected embedded one-sided complete wall \(\Gamma\), and connected own exterior be invariant under all rotations about a line. The physical total solves the exterior Helmholtz equation, has zero Dirichlet trace on the whole wall, and has outgoing scattered part with amplitude \(F\) in the convention \(e^{ikr}F/(4\pi r)\). Center the coordinates on the axis and normalize the incident coefficient there to one. In cylindrical coordinates \((\rho,\phi,z)\) let \(R=\max_\Gamma\rho>0\). Write \(d_{\gamma,t}=(\sin\gamma\cos t,\sin\gamma\sin t,\cos\gamma)\). The *one* incident plane at the fixed \(k>0\) has direction \(d_{\alpha,0}\), \(0<\alpha<\pi\). From that column define ordinary receiver Fourier coefficients
\[
      a_m(\beta)=\frac1{2\pi}\int_0^{2\pi}F(d_{\beta,t};d_{\alpha,0})
                         e^{-imt}\,dt,\qquad 0<\beta<\pi .
\]
For \(m\to+\infty\) let \(\nu_m\) be the probability on heights obtained by pushing \(\rho^{2m}dS/\int_\Gamma\rho^{2m}dS\) forward by \(z\). Then
\[
\begin{split}
 -\Re a_m(\alpha)&\sim {2m\over R}
          { (k\sin\alpha/2)^{2m}\over(m!)^2}\int_\Gamma\rho^{2m}\,dS,\\
 \left({\sin\alpha\over\sin\beta}\right)^m {a_m(\beta)\over a_m(\alpha)}
    &=\int e^{ik(\cos\alpha-\cos\beta)z}\,d\nu_m(z)+o(1),                 \tag{1}\\
 0<{\Im a_m(\alpha)\over-\Re a_m(\alpha)}
    &\le C m\,{(kR/2)^{2m}\over(m!)^2}.
\end{split}
\]
Each fixed \(\beta\) suffices in the middle formula. In particular the \(2m\)-th root of \((m!)^2(-\Re a_m(\alpha))\) tends to \(k R\sin\alpha/2\): the same single receiver latitude as the incidence determines the maximum cylindrical radius. On no open arc of that latitude can the complex values lie on an affine real line in \(\mathbb C\). The subsequential weak limits of \(\nu_m\), all supported on heights where \(\rho=R\), are determined by the one column.

Suppose the largest-radius circles are finitely many, and on their meridians
\(\rho(s)=R-b_j|s-s_j|^{p_j}+o(|s-s_j|^{p_j})\) in arclength, with \(b_j>0\) and even integers \(p_j\ge2\). Set \(p=\max_j p_j\). The column determines \(p\) and the **individual heights and coefficients** \((z_j,b_j)\) of every circle of that maximal contact order. No asymptotic in the actual wavenumber and no incidence sweep is used.

## Proof

Let \(Hh=\int_{S^2}e^{ik\omega\cdot x}h(\omega)d\sigma\) on the wall, allowing a distribution as angular density. For bookkeeping use the ring distribution given by integration of \(e^{imt}dt/(2\pi)\) on \(d_{\gamma,t}\). Its trace is
\[
       g_{\gamma,m}=i^m e^{im\phi}e^{ikz\cos\gamma}
                              J_m(k\rho\sin\gamma).
\]
This identity follows by the elementary Fourier series for a plane in polar coordinates. By rotation covariance the far field for this ring input at \(d_{\beta,t}\), for the incident ring \(\alpha\), is exactly \(e^{imt}a_m(\beta)\). It is obtained from the displayed Fourier projection of the actual single plane, by changing the rotation angle in the integral. If \(q_{\alpha,m}\) is a single-layer density of *positive* boundary trace \(g_{\alpha,m}\), exterior uniqueness and pairing against the receiving ring give
\[
                       a_m(\beta)=-\int_\Gamma q_{\alpha,m}\,
                                                   \bar g_{\beta,m}\,dS.    \tag{2}
\]

We recall the boundary operator needed for large \(m\). The Helmholtz single-layer trace on a compact smooth wall is an elliptic classical pseudodifferential operator of order \(-1\) and principal symbol \(1/(2|\xi|_g)\), \(g\) the induced metric. This symbol follows in orthonormal tangential coordinates from the Fourier transform of \(1/(4\pi|x'|)\) in two dimensions; the factor \(e^{ik|x-y|}\) leaves the principal term unchanged. It is Fredholm between the usual Sobolev trace spaces, of index zero, with finite-dimensional smooth kernel and cokernel. They are rotation-invariant and so occupy only finitely many azimuths. A generalized inverse is a pseudodifferential operator of order one with principal symbol \(2|\xi|_g\); a parametrix gives this statement since finite-rank smooth corrections and the smoothing remainders do not affect the symbol. One may choose rotation-invariant complements. It is an actual inverse on every sufficiently large positive azimuth, even at interior eigenfrequencies. On these modes it has the form \(2\sqrt{1-\Delta_\Gamma}+B\), with \(B\) bounded on \(L^2(\Gamma)\), by the elliptic square-root calculus and boundedness of order-zero operators. [Layer symbols and elliptic boundary operators](https://doi.org/10.1007/s00205-025-02106-y)

Put \(c_{\gamma,m}=(i k\sin\gamma/2)^m/m!\) and \(M_m=\int_\Gamma\rho^{2m}dS\). Uniformly for \(\rho\) in its fixed range, the Bessel series gives
\[
        g_{\gamma,m}=c_{\gamma,m}(x_1+i x_2)^m
                        e^{ikz\cos\gamma}\big[1+O_{C^2}(1/m)\big].
\]
The bracket is a smooth function of \(\rho^2\); after extracting the first Taylor monomial its \(j\)-th term is \((-k^2\rho^2\sin^2\gamma/4)^j m!/[j!(m+j)!]\), proving the two derivative bounds. In particular \(\|g_{\gamma,m}\|_2\sim |c_{\gamma,m}|\sqrt{M_m}\). The estimates needed only as upper bounds can be taken uniform over \(\gamma\), and the zero high modes at the poles are understood directly. The root \(M_m^{1/(2m)}\) tends to \(R\): a neighborhood of a maximum of \(\rho\) has positive surface area and gives each lower bound \(R-\epsilon\), while the total area gives the upper bound. The weights \(\rho^{2m}dS/M_m\) concentrate on the maximum set.

For each nonpolar \(\gamma\),
\[
   \|(1-\Delta_\Gamma-(m/R)^2)g_{\gamma,m}\|_2=o(m^2)\|g_{\gamma,m}\|_2.  \tag{3}
\]
Indeed near the maximum circles \(\rho>0\) and meridian arclength \(s\) gives metric \(ds^2+\rho^2d\phi^2\). In \(-\partial_s^2-(\partial_s\rho/\rho)\partial_s-\rho^{-2}\partial_\phi^2\), the order \(m^2\) part acting on \(\rho^m e^{im\phi}\) after subtracting \(m^2/R^2\), divided by \(m^2\rho^m e^{im\phi}\), is \(\rho^{-2}-R^{-2}-(\partial_s\rho/\rho)^2+O(1/m)\). The continuous leading term vanishes at each maximum. Derivatives of the bounded smooth factors above give only the \(O(1/m)\) terms after this normalization. Finitely many meridian charts cover the compact maximum set. Off a neighborhood of it the contribution, including the axis, is exponentially smaller in relative \(L^2\): on \(\rho\le R-\delta\) two tangential derivatives of the Cartesian power are bounded by \(C(1+m)^2(R-\delta)^{m-2}\) times a fixed geometric constant. Concentration proves (3). The spectral theorem, using \(|\sqrt\lambda-m/R|\le |\lambda-(m/R)^2|/(m/R)\) for \(\lambda\ge1\), and the bounded remainder \(B\), give
\[
        q_{\alpha,m}=(2m/R) g_{\alpha,m}
                                  +o(m)\|g_{\alpha,m}\|_2 \quad\text{in }L^2.
\]
Here the last term denotes an \(L^2\)-error bounded in norm as indicated. Substitution in (2) gives the first two formulas in (1), including an additive \(o(1)\) after normalization even when the limiting Fourier value vanishes. For the ratio of normalized patterns the powers \(i^m\) in the two traces cancel.

For the third formula the exact optical identity for the ring input gives \(\Im a_m(\alpha)=k\|F_{\rm ring}\|_2^2/(16\pi^2)\). The identity for smooth Herglotz densities extends to the ring by smooth approximation on the sphere, since all scattering kernels are smooth. The ring input trace is nonzero for large \(m\) at an off-axis point by the Bessel series, hence its scattered far field is nonzero by Rellich. Uniformly for receiver \(\beta\), (2), Cauchy–Schwarz and the trace bounds give \(|a_m(\beta)|\le C m |c_{\alpha,m}| (k/2)^m M_m/m!\). With \(\|F_{\rm ring}\|_\infty=\sup_\beta |a_m(\beta)|\), divide the squared bound by the diagonal asymptotic and use \(M_m\le |\Gamma| R^{2m}\). This gives the third formula. Reflection in the meridional plane of the incidence is a symmetry, so the ring profile is even in azimuth. If its values lay on an affine line on an arc, real analyticity would extend that condition to the full ring. Every positive Fourier coefficient is then a real cosine integral, hence lies on the associated linear line. The three properties \(\Re a_m(\alpha)<0,\ \Im a_m(\alpha)>0,\ \Im a_m(\alpha)/(-\Re a_m(\alpha))\to0\) contradict any one such line.

All height measures have support in a common compact interval. Each weak subsequential limit has its Fourier transform on the interval \(k(\cos\alpha-\cos\beta)\), \(0<\beta<\pi\), specified by (1) along the same subsequence. Such a transform is entire and determines its compactly supported probability uniquely. Conversely, for any subsequence on which the observed normalized ratios converge at a countable dense set of these frequencies, compactness gives a weak limit and uniqueness of that limit gives convergence for the full subsequence. Thus the cluster set of measures is fixed by the data.

Under the finite-contact assumption, surface area in each small full ring neighborhood is \(2\pi \rho(s)\,ds\). Substituting \(t=m^{1/p_j}(s-s_j)\), with domination by \(C\exp(-c|t|^{p_j})\) from the local expansion and exponentially small contribution away from these neighborhoods, gives
\[
 M_m\sim R^{2m}4\pi R\,\Gamma(1+1/p)\,m^{-1/p}
                     \sum_{j:p_j=p}(R/(2b_j))^{1/p}.
\]
The resulting power \(m^{1-1/p}\) in the diagonal coefficient after removing the observed exponential and factorial factors determines \(p\); its leading constant gives the displayed reciprocal-power sum. The limiting height measure has masses proportional to these same positive terms, at the distinct \(z_j\) of the maximizing circles of order \(p\). Two distinct circles on the same cylinder cannot have the same height. Fourier uniqueness separates the masses and their heights, and the known sum therefore gives each \(b_j\). ∎

The archived uniform high-azimuth estimates give an upper decay bound for all rotational obstacles in a housing and a one-mode uniqueness result under equatorial illumination. Formula (1) gives the diagonal principal term, its physical sign and geometric coefficients, and extracts the distribution of heights from a single nonaxial input.
