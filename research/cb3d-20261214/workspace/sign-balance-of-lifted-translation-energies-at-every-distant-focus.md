# Sign balance of lifted translation energies at every distant focus

## Statement

Fix \(k>0\), \(d\) a real unit vector, \(p(x)=e^{ikd\cdot x}\) with coefficient one. Use real orthonormal coordinates with third axis \(d\). A solid \(D\) is bounded, nonempty, open and path connected, with connected compact smooth embedded complete one-sided boundary and connected own exterior. In that exterior the sound-soft total \(U_D=p+s_D\) solves Helmholtz with zero Dirichlet data and outgoing scattered part
\[
       s_D(r\theta)=e^{ikr} F_D(\theta)/(4\pi r)+O(r^{-2}).
\]
Write \(U_D^0\) for the zero extension through the material. Suppose \(A\ne B\) give exactly the same full complex \(F\). No topological restriction or equality in hidden joint fluid is imposed.

For \(X=(a,b)\in\mathbb C^2=\mathbb R^4\) write
\[
 H(X)=(\Re(a\bar b),\Im(a\bar b),(|a|^2-|b|^2)/2),\qquad
 r=|H(X)|=|X|^2/2,\qquad \Theta(X)=H(X)/r\quad(X\ne0).
\]
Take a real center \(c\) of large length \(R=|c|\), and one real unit direction \(v\) in the \(a\)-plane. Form the single square-integrable derivative and its translation spectrum
\[
 g_{D,c}=\partial_v\left(e^{-ikr}U_D^0(c+H(X))\right),\qquad
        G_{D,c}(\xi)=|\widehat g_{D,c}(\xi)|^2,\qquad
 \widehat g(\xi)=\int e^{-iX\cdot\xi} g(X)\,dX
\]
with the Fourier transform taken in the \(L^2\) sense. This derivative annihilates the exact lifted incident part, \(e^{ikd\cdot c-ik|b|^2}\). The spectrum is the density, up to Fourier normalization, of the Gram form of translates of the derivative. Only the same physical experiment is used.

For **every** bounded measurable \(K\subset\mathbb R^4\) of positive volume, every sequence \(R\to\infty\) with any orientations of \(c\), and every positive \(s=s(c)\) with \(s/\sqrt R\to0\), for both choices of sign,
\[
 \frac{|\{u\in K:\ \pm(G_{A,c}(su)-G_{B,c}(su))>0\}|}{|K|}
                      \longrightarrow \frac12 .                       \tag{1}
\]
In particular this holds inside every fixed open angular sector of an annulus, even at scales tending to zero arbitrarily fast. There is no nonvanishing condition on the Fourier transform of \(U_A^0-U_B^0\) on the physical frequency sphere. Even zeros of arbitrarily high finite order there are allowed.

When \(\overline A\subset B\), at every sufficiently distant center
\[
                  \|g_{A,c}\|_2^2-\|g_{B,c}\|_2^2>0.                 \tag{2}
\]
Nevertheless, with any nonempty open bounded \(K\) and the scales in (1), for all sufficiently late indices the quadratic form
\[
    \left\|\int h(y)g_{A,c}(\cdot-y)\,dy\right\|_2^2
      -\left\|\int h(y)g_{B,c}(\cdot-y)\,dy\right\|_2^2               \tag{3}
\]
has positive and negative subspaces of arbitrarily large finite dimension even with \(\widehat h\in C_c^\infty(sK)\). It admits strict signs also for two finite complex linear combinations of translates, one giving each sign, without a frequency restriction in this last assertion.

Thus a genuine second wall would have to reverse the energy ordering on many translation filters. An explicit formula (6) below computes the spectra using the actual complete pressure measures. The result rules out inferring positive order on all filters just from inclusion and the additive single norm in (2). Its use as an exclusion would require an independent ordering or spectral constraint. Neither the spectra in (1) nor the pressure measures are being inferred from the far field alone. General CB uniqueness remains open.

## Proof

### The two ends of the transform

Use \(q_D=\partial_\nu U_D\), with \(\nu\) pointing from material into fluid. In distributions
\((\Delta+k^2)U_D^0=q_D\,dS\). The zero trace and smooth boundary give this identity by integration by parts. Hence
\[
 U_D^0-p=-\int_{\partial D}\frac{e^{ik|x-y|}}{4\pi|x-y|}q_D(y)\,dS_y ,
 \qquad F_D(\theta)=-\int_{\partial D}e^{-ik\theta\cdot y}q_D(y)\,dS_y .
\]
Indeed the two sides of the first formula have the same source and the difference is an entire outgoing solution. \(F\) is analytic and nonzero as a function, since by radiation uniqueness identically zero would leave the nonzero plane on the wall. Put
\[
        f_{D,c}(X)=e^{-ikr}(U_D^0-p)(c+H(X)).
\]
This function is locally Lipschitz and even in \(X\). For fixed \(c\) its exterior expansion is
\[
 f_{D,c}(X)=f_{\infty,c}(X)+O_c(|X|^{-4}),\qquad
 f_{\infty,c}(X)=\frac{e^{ik\Theta(X)\cdot c}F(\Theta(X))}
                            {2\pi |X|^2}.                             \tag{4}
\]
The error gains one power per differentiation by the convergent large-radius expansion of the kernel after removing the radial oscillation. Thus \(\partial_v f_{D,c}=g_{D,c}\in L^2\).

For a function of \(x=c+H(X)\), the Laplacian in \(X\) is \(|X|^2\Delta_x\), since the three components of \(H\) are harmonic with orthogonal gradients of squared lengths \(|X|^2\). Volume integration in \(X\) is integration in \(y=c+H(X)\) against \(\pi\,dy/|y-c|\), with probability average over the phase circle \(X\mapsto e^{it}X\). Indeed these circles are the fibers off zero, of length \(2\pi |X|\), and the three-dimensional Jacobian is \(|X|^3\). Consequently
\[
 [\Delta_X+2ik(X\cdot\nabla_X+2)]f_{D,c}=\Sigma_{D,c},
\quad
 \langle\Sigma_{D,c},\varphi\rangle
   =2\pi\int_{\partial D}e^{-ik|y-c|}q_D(y)
                 \operatorname{av}_{H(X)=y-c}\varphi(X)\,dS_y .
\]
This follows by conjugating \(\Delta_X+k^2|X|^2\) with \(e^{ikr}\). For the layer source the chain rule follows by smooth approximation in the submersion charts, with no source near \(X=0\) for the centers under consideration. Thus \(\|\Sigma_{D,c}\|_{\rm TV}\) is bounded independently of the center.

We justify the homogeneous transform used to fix the constant in the frequency equation. In four dimensions the transform of \(|X|^{-2}Y_m(X/|X|)\) for a spherical harmonic of degree \(m\) is \(4\pi^2(-i)^m|\xi|^{-2}Y_m(\xi/|\xi|)\). In fact write the input as \(P_m(X)|X|^{-m-2}\) with \(P_m\) harmonic homogeneous. Integrate \(P_m(X)e^{-t|X|^2}\) with weight \(t^{m/2}dt/\Gamma(1+m/2)\). Its transform is
\((\pi/t)^2(-i/(2t))^m P_m(\xi)e^{-|\xi|^2/(4t)}\), by harmonicity in differentiating the Gaussian. Integration gives the stated formula, also as distributions by absolute integration against Schwartz tests before and after transforming. A spherical harmonic of degree \(j\) on the two-sphere pulls back under \(\Theta\) to degree \(2j\) on the three-sphere by the Laplacian formula. Thus the factors \((-1)^j\) effect the antipodal map on the two-sphere. The computation extends by polynomial approximation of smooth angular data, since uniform convergence suffices for distributional limits. It gives
\[
       \widehat f_{\infty,c}(\rho\omega)
          =2\pi\rho^{-2}e^{-ik\Theta(\omega)\cdot c}F(-\Theta(\omega)),
                     \qquad \omega\in S^3,\quad \rho>0.               \tag{5}
\]

The Fourier equation is
\((-|\xi|^2-2ik(\xi\cdot\nabla_\xi+2))\widehat f_{D,c}
=\widehat\Sigma_{D,c}\). Integration on \(\xi=\rho\omega\) gives
\[
 \rho^2 e^{-i\rho^2/(4k)}\widehat f_{D,c}(\rho\omega)
 = 2\pi e^{-ik\Theta(\omega)\cdot c}F(-\Theta(\omega))
 +\frac{i}{2k}\int_0^\rho t e^{-it^2/(4k)}
                                \widehat\Sigma_{D,c}(t\omega)\,dt .    \tag{6}
\]
To see that the integration constant is precisely (5), first solve the radial equation on the punctured space with a distribution on angles for the constant. The integral term before division by \(\rho^2\) is \(O(\rho^2)\) at zero. In distributions \(\epsilon^2\widehat f_{D,c}(\epsilon\,\cdot)\to\widehat f_{\infty,c}\) as \(\epsilon\downarrow0\), by transforming \(\epsilon^{-2}f_{D,c}(\cdot/\epsilon)\), dominated by \(C_c|X|^{-2}\) using (4). This fixes the constant on every annulus. The spectrum uses \(i(v\cdot\xi)\widehat f_{D,c}\) and is now explicit away from zero.

### A uniform estimate with a moving center

Pass to a subsequence with \(c/R\to e\in S^2\). Off the set \(\Theta(\omega)=e\) the last term of (6) tends to zero locally uniformly for \(0<\rho\le C s\), for any fixed \(C>0\). Indeed the circle average of the Fourier kernel on \(H(X)=y-c\) is
\[
    J_0(tL),\qquad L^2=|y-c|+\Theta(\omega)\cdot(y-c),
 \qquad J_0(z)=\frac1{2\pi}\int_0^{2\pi}e^{-iz\cos\alpha}\,d\alpha .
\]
This follows by rotating \(X\) by a scalar unit complex number and using
\(|\omega_1\bar a+\omega_2\bar b|^2=|X|^2/2+2H(\omega)\cdot H(X)\)
for the two complex coordinates of \(\omega\). On the stated compact angular sets \(L\ge c_0\sqrt R\) uniformly on both complete walls for late indices. The integral
\[
 2\pi\int_0^\rho t e^{-it^2/(4k)}J_0(tL)\,dt
    =\int_{|\eta|<\rho,\ \eta\in\mathbb R^2}
                          e^{i(L\eta_1-|\eta|^2/(4k))}\,d\eta
\]
is \(O_k(\rho/L+\rho^2/L^2)\) by one integration by parts in \(\eta_1\), since the phase derivative is at least \(L/2\) for late indices. This proves the uniform assertion without requiring bounds on the translated coefficients of (4).

### The compact difference cannot acquire the rapid angular phase

Set \(W=U_A^0-U_B^0\). This is compactly supported by radiation uniqueness and is nonzero. Indeed distinct smooth one-sided materials differ on an open set belonging to one material and the other's fluid. Vanishing of the latter total there is impossible by continuation on its connected own exterior. Define
\[
      w_c(X)=e^{-ikr} W(c+H(X)),\qquad Q(u)=\widehat w_c(su).
\]
In particular \(w_c=f_{A,c}-f_{B,c}\). For all large \(R\),
\[
    \operatorname{supp} w_c\subset\{|X|\le C\sqrt R\},
       \qquad \|w_c\|_1\le C/R .
\]
There are fixed \(m\ge1,\ b_0>0\) such that
\[
       \max_{|\alpha|\le 2m}\left|\int X^\alpha w_c(X)\,dX\right|
                                       \ge b_0 R^{-m-1}.              \tag{7}
\]
To prove this, some finite list of monomials \(y^\beta\), \(|\beta|\le m\), gives a strictly positive uniform lower bound on the maximum modulus of
\(\int y^\beta W(y)e^{ik e'\cdot y}\,dy\) over \(e'\in S^2\). All such moments cannot vanish at one \(e'\), by the entire Fourier transform of a nonzero compact field, and compactness supplies a finite list. Now
\[
  \frac{R e^{ikR}}{\pi}\int(c+H(X))^\beta w_c(X)\,dX
   =\int y^\beta W(y)e^{ik(c/R)\cdot y}\,dy+O(R^{-1})
\]
by the volume formula. Expansion of the polynomial on the left gives (7).

Work on a fixed closed rectangular box \(I\) of positive side lengths in the \(u\) coordinates away from zero. For each fixed \(\epsilon>0\) there are polynomials \(P=P_{c,s}\) of degree \(N=o(R)\) such that
\[
       Q/P=1+o(1)
       \quad\text{uniformly outside a subset of }I
                      \text{ of measure at most }\epsilon .           \tag{8}
\]
Here and below the polynomials may depend on the box and \(\epsilon\).

For clarity, if a complex polynomial of degree \(\le N\), \(N\ge1\), has modulus at most \(b\) on a subset of \(I\) of measure at least \(\epsilon\), each monomial coefficient is at most \(C_{I,\epsilon}^{\,N} b\). In one variable pick \(N+1\) points of the set with spacing at least \(\epsilon/(4N)\) by successive exclusion of intervals. In increasing order the interpolation denominator at point \(j\), starting at \(0\), is bounded below by \((\epsilon/(4N))^N j!(N-j)!\); the numerator has coefficients bounded by \(C_I^N\). Summing the Lagrange formula and using \(N!\ge(N/e)^N\) proves the claim. In a product box a set of measure at least \(\epsilon\) has last-coordinate fibers of length at least \(\epsilon/(2|I'|)\) over a set of base measure at least \(\epsilon/(2|I_{\rm last}|)\), with \(I'\) the base box. Apply the one-dimensional bound there, then induct on the coefficient polynomials in the other variables.

Take the Taylor polynomial of \(Q\) at zero of degree
\[
 N=\lceil A(1+\log R+s\sqrt R)\rceil
\]
for a sufficiently large fixed \(A\). Its largest coefficient is at least
\(b_1 R^{-m-1}\min(1,s^{2m})=:b_*\) for late indices by (7).
On \(I\) its error is bounded by
\[
  (C/R)\left(\frac{C_I s\sqrt R}{N+1}\right)^{N+1}
\]
by the real-argument exponential Taylor remainder in the Fourier integral and the factorial bound. This error is \(o(b_* C_{I,\epsilon}^{-N})\) on increasing \(A\) suitably. Indeed reserve \(2m\) factors of the ratio to bound by \(C R^m\min(1,s^{2m})\) in product, using a constant bound per factor when \(s\ge1\). Each of the remaining factors is at most \(C_I/A\), with \(N\ge A\log R\). The coefficient estimate makes \(|P|\ge b_* C_{I,\epsilon}^{-N}/2\) except on a set of measure below \(\epsilon\). This proves (8), including arbitrarily small \(s>0\).

### Cancellation on angles and the two signs

It suffices first to work on small boxes \(I\) as above where \(F(-\Theta(u))\ne0\), \(v\cdot u\ne0\), \(\Theta(u)\ne\pm e\), and some coordinate derivative of \(\Theta(u)\cdot e\) is bounded away from zero. Such boxes cover a full-measure open subset: \(\Theta\) is a submersion, and the nonzero analytic angular function has zero set of area zero. In particular the same coordinate derivative for \(\Theta(u)\cdot(c/R)\) stays bounded away from zero on the box.

Put
\[
 L(u)=2\pi e^{i s^2 |u|^2/(4k)-ik\Theta(u)\cdot c} F(-\Theta(u)).
\]
We claim the unit phases of \(\overline Q L\) on \(I\) become uniformly distributed on the circle, also with any fixed bounded measurable spatial weight in integrals. Zeros of \(Q\) can be discarded by analyticity and (7). First use \(P\) in place of \(Q\). In the distinguished coordinate the phase
\[
       \varphi=s^2|u|^2/(4k)-k\Theta(u)\cdot c
\]
has first derivative of modulus at least \(c_1R\) and second derivative \(O(R)\) since \(s^2=o(R)\). On almost every corresponding interval of the box the polynomial is not identically zero. The variation of \(P/|P|\) there is \(O(N+1)\), ignoring its values at zeros. In fact each linear factor with a nonreal root has argument variation at most \(\pi\) on the real line, and each real root costs at most a jump of size two. Thus for any fixed nonzero integer \(j\) and smooth weight, integration of the \(j\)-th power of the normalized phase of \(\overline P L\) is \(O_j((1+N)/R)=o(1)\). This follows by integrating \(e^{ij\varphi}\) by parts with the remaining bounded-variation factor, then integrating over the other coordinates. The factor from \(F/|F|\) has bounded derivatives here. By (8) the limsup error for replacing the normalized polynomial by the normalized \(Q\) is bounded by \(2\epsilon\) times the supremum norm of the weight. Let \(\epsilon\downarrow0\). Approximation in \(L^1\) allows bounded measurable weights. Trigonometric approximation now proves the uniform distribution assertion, including arcs by upper and lower continuous approximation.

Off zero in frequency, the spectral difference equals
\[
 G_{A,c}(su)-G_{B,c}(su)
  =(s v\cdot u)^2
        \Re\left(\overline Q
            [\widehat f_{A,c}(su)+\widehat f_{B,c}(su)]\right).
\]
On \(I\) the square bracket equals
\((2L(u)+o(1))/(s|u|)^2\) uniformly by (6) and the moving-center estimate. Since \(|L|\) is bounded below, the sign agrees with the sign of the real part of the normalized phase of \(\overline Q L\), except possibly on arbitrarily small fixed neighborhoods of the two imaginary directions for late indices. Uniform distribution gives (1) on every measurable portion of \(I\). A countable box cover and disjoint measurable subdivision give (1) for the full bounded \(K\) by truncation. Each subsequence of centers has a further subsequence with converging orientation, proving the asserted unrestricted limit.

### The physical norm and translation forms

For strict nesting the two total fields agree throughout the larger body's own exterior by its connectedness and the far field equality. The squared norm difference in (2) is exactly the integral of \(|g_{A,c}|^2\) on the preimage of the shell. The derivative is analytic on the preimage of the connected own fluid of \(A\). This preimage is connected: removing \(c\) from the fluid does not disconnect it, and away from \(c\) there are local sections and connected circle fibers, as follows directly from the formula for \(H\). The origin if present is then a limit point. If the derivative vanished on the shell preimage it would vanish in the whole lifted fluid. On the exterior of a sufficiently large four-ball the function \(f_{A,c}\) would then be constant on each escaping ray parallel to \(v\) or \(-v\), hence zero by (4). This contradicts nonzero \(F\).

By Plancherel, (3) integrates the spectral difference against \(|\widehat h|^2/(2\pi)^4\). For open \(K\), (1) and continuity off zero give nonempty open frequency sets of both signs in \(sK\) at all sufficiently late indices. Taking smooth functions supported in either open set proves the dimension assertion. Finally, for a fixed such \(\widehat h\), \(h\) is integrable. Approximate the two convolutions jointly by truncation in the shift variable and finite sums using continuity of translations in \(L^2\). The strict inequalities persist.
