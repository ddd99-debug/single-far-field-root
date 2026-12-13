# Proposition 326. All accuracy scales determine whether a fixed chamber field comes from an entire incident wave of finite order

## statement

For the two fixed original bodies write \(E\) for their common unbounded fluid and \(W_j=G_j\setminus\bar E\). Use all nonempty sides, assuming at least one. The same assertions hold with just one nonempty bounded open sample in a fixed own fluid. Put
\[
 Lg=(U_j^g|_{W_j})_j,\qquad U_j^g=H_g+s_j^g,\qquad
 H_g(x)=\int_{S^2}e^{ikx\cdot\omega}g(\omega)\,d\sigma(\omega),
\]
using the true exterior Dirichlet solutions. For a fixed vector \(z\) in the direct sum of the volume \(L^2\) spaces put
\[
 C_z(t)=\inf\{\|g\|_2:\|Lg-z\|\le e^{-t}\},\qquad
 p_z=\limsup_{t\to\infty}t^{-1}\log(1+C_z(t)).
\]
An empty infimum is infinite. In particular one may take any single element of the complete direct sum of Dirichlet room eigenspaces, with its values specified in all hidden fluid.

Use \(T_l=\log(l!)\) and let \(a_l\) denote a vector of \(2l+1\) spherical harmonic coefficients. If \(p_z<\infty\), there is a unique incident regular spherical wave expansion with
\[
 \sigma_a=\limsup_{l\to\infty}\frac{\log(1+\|a_l\|)}{T_l}<1
\]
producing exactly \(z\) by the own exterior solves. Conversely if there is such an expansion, then
\[
                      p_z=\frac{\sigma_a}{1-\sigma_a}.
\]
Here the incident field is the sum of \(4\pi i^l j_l(k|x|)\sum_m a_{lm}Y_{lm}(\hat x)\) in a real orthonormal harmonic basis. It extends to an entire Helmholtz function of finite order. There is no premise of finite angular energy. For \(b\ge0\) the sharper condition
\[
       C_z(t)=O\big((t/\log t)^b\big)
       \quad\Longleftrightarrow\quad
       z=La,\quad \Big(\sum_{l\le N}\|a_l\|^2\Big)^{1/2}=O((N+1)^b)
\]
holds, with \(a\) then an angular distribution.

## proof

We give the estimates needed to reverse the usual angular approximation bound of native 71-JWS2 and 72-JP1. Write \(\Pi_N\) for harmonic projection through degree \(N\). On any fixed ball the incident volume weights are \(16\pi^2\int_0^r j_l(ks)^2s^2\,ds\), whose square roots are \(\exp(-T_l+O(l+1))\). This follows from \(j_l(u)=u^l(1+O_r(1/l))/(2l+1)!!\) uniformly for bounded real \(u\ge0\), including the radial integral over the outer half of the ball. The ratio of the square roots for two fixed radii is bounded by \(e^{C(l+1)}\). The incident norm on a sufficiently large ball bounds the solution norm in all samples by interior estimates and continuity of the fixed exterior Dirichlet problems. In particular
\[
 \|L(I-\Pi_J)g\|\le e^{-T_J+C(J+1)}\|g\|_2.
\]
For any \(h\) supported through degree \(J\), and \(N\le J\),
\[
                 \|\Pi_N h\|\le e^{T_N+C(J+1)}\|Lh\|.                 \tag{326.1}
\]
Indeed take a small ball inside one nonempty sample. A fixed chain of balls in its own connected exterior leads to a full thick annulus about a housing sphere. A harmonic lift \(e^{ks}U(x)\) in four dimensions and the concentric ball three-norm inequality from orthogonal homogeneous expansion give the annulus estimate \(C\|Lh\|^\theta\|H_h\|_{B_{R'}}^{1-\theta}\) with some fixed \(0<\theta<1\) and a larger ball \(B_{R'}\). More explicitly, use overlapping balls with their quadruples inside the fluid, covering the compact paths and the annulus by finitely many steps. The norm of the lift in a four-ball is bounded above by a constant times the spatial norm on the same radius and below by a positive constant times the spatial norm on half that radius. The three-norm inequality at suitably separated radii therefore propagates smallness at each step. The norm on the annulus controls the incident norm on a fixed smaller ball \(B_r\) by the interior sphere Green formula with outgoing fundamental solution. The scattered term in that formula vanishes by the exterior outgoing Green identity, and the sphere Cauchy data are bounded by interior estimates. Now \(\|H_h\|_{B_{R'}}\le e^{C(J+1)}\|H_h\|_{B_r}\) by the radial ratios. Absorb the power \(1-\theta\) and use the lower radial weight through \(N\). This proves (326.1), without continuation from one bank to the other.

Take any \(p>p_z\) finite and integers \(t\) large. Choose \(g_t\) of norm at most \(e^{pt}\) and error at most \(e^{-t}\). For \(h=g_{t+1}-g_t\), truncate at \(J\) the first index with \(T_J\ge(p+2)t\), so \(J=O_p(t/\log t)\). The tail estimate and (326.1) give
\[
       \|\Pi_N(g_{t+1}-g_t)\|
            \le e^{T_N-t+C_p t/\log t},\qquad N\le J .
\]
For each fixed degree this is summable. Call the limits \(a_l\). For large \(N\) start summation at \(t_N=\lceil T_N/(1+p)\rceil\). The estimate holds for every \(t\ge t_N\); the sum is bounded by \(C\exp(T_N-t_N+C'_p t_N/\log t_N)\) by comparison with a geometric series. Adding the bound on \(g_{t_N}\) gives
\[
                  \|\Pi_N a\|\le \exp\{pT_N/(1+p)+O_p(N+1)\}.
\]
To verify the actual field identity, take the largest \(N\) with \(T_N\le(p+1)t\). Above \(N\) the physical tail of \(g_t\) tends to zero by the first estimate. The tail of \(a\) also tends to zero by the bound just proved. In degrees \(l\le N\) sum the coefficient difference bounds from time \(t\) onward, multiplying each by its physical factor \(e^{-T_l+C(l+1)}\). Their sum tends to zero. Thus \(La=z\).

The incident series converges on complex compacta. For example, the homogeneous harmonic of degree \(l\) on a complex ball of radius \(R\) is bounded by \(C(l+1)(C R)^l\|a_l\|\) by the addition bound on real unit vectors and the real polarization formula for the associated symmetric tensor, extended complex linearly (the factor \(l^l/l!\) is at most exponential). In the regular Bessel series after removal of \(|x|^l\), the absolute correction series is bounded by \(\exp(C_k R^2)\) on this ball, using the powers of \(x\cdot x\). The resulting sum is dominated by \(\exp(C_kR^2)\sum_l(C(1+R))^l/(l!)^\tau\) times a fixed constant for any \(0<\tau<1-\sigma_a\). Splitting at a sufficiently large constant times \((1+R)^{1/\tau}\) and using the ratio bound on the tail proves finite order. Uniqueness follows by continuation from one sample to the whole own exterior. A zero total there makes its entire incident outgoing, hence zero, and radial orthogonality gives zero coefficients. Consequently all the choices of \(p\) above give the same \(a\), so \(\sigma_a\le p_z/(1+p_z)\).

Conversely, truncate an expansion with \(\sigma_a<1\) at the first \(N\) with \(T_N\ge t/(1-\sigma_a-2\eta)\), for \(0<2\eta<1-\sigma_a\). Its norm is at most \(C_\eta e^{(\sigma_a+\eta)T_N}\), absorbing polynomial factors by initially using a smaller \(\eta\); the physical tail is at most \(e^{-t}\) for large \(t\). Here \(T_N=t/(1-\sigma_a-2\eta)+o(t)\). Let \(\eta\) decrease to zero to prove the formula.

For the sharper polynomial assertion start the same summation with \(t_N=\lceil2T_N\rceil\), using \(p=1\) for the difference estimate and the actual polynomial bound for \(\|g_{t_N}\|\), enlarged by a fixed constant if necessary. The summation error is \(o(1)\) and \(t_N/\log t_N=O(N)\). The converse follows by truncation at \(\lceil2t/\log t\rceil\). This argument tracks one fixed target through all scales. Choosing unrelated unit eigenvectors at each accuracy would invalidate the estimate on \(L(g_{t+1}-g_t)\).

# Proposition 327. Sharp separation of the true atom from every analytic correction by one fixed angular cap

## statement

Keep \(L\) of Proposition 326. Use \(u=1-\omega\cdot d\) and, for \(0<\alpha\le2\), the cap \(C_\alpha=\{u\le\alpha\}\). In the definition of \(C_z(t)\) restrict \(g\) to be supported there and write \(C_{z,\alpha}(t)\). Set \(n=t/\log t\). The true total \(z=L\delta_d\) satisfies
\[
                     C_{z,\alpha}(t)\sim\frac{N}{\sqrt{2\pi\alpha}},
             \qquad N\log(N/\alpha)=t,
\]
using the large positive root. This holds even along moving apertures with \(\log(2/\alpha)=o(t)\). For fixed \(\alpha\), \(N\sim n\).

For any fixed proper cap, for the target \(z=L(c\delta_d+f\,d\sigma)\) with \(c\) arbitrary and \(f\) any nonzero complex real-analytic density on \(S^2\),
\[
           \lim_{t\to\infty}\frac{\log C_{z,\alpha}(t)}n
                            =\operatorname{arcosh}(4/\alpha-1).            \tag{327.1}
\]
Thus even an arbitrarily small nonzero analytic incident correction has the maximal exponential rate on this scale. These are auxiliary costs on the actual fixed geometries. No nearby incident directions are measured.

## proof

For a finite angular measure \(\mu\) and approximants with \(\|Lg-L\mu\|\le e^{-t}\) and \(\log(1+\|g\|)=o(t)\), the estimates of Proposition 326 imply, for any spherical polynomial \(P\) of degree at most \(j\le 2n\),
\[
 \left|\int P(g\,d\sigma-d\mu)\right|
             \le \|P\|_{L^2(S^2)}\exp\{-t+T_j+O(n)\}.                      \tag{327.2}
\]
Indeed first truncate the difference at \(\lceil 3n\rceil\), where the physical tail is \(e^{-3t+o(t)}\) by the same factorial estimate and the addition bound on the measure coefficients. Apply (326.1) to the remaining part. This also works with a bounded collection of finite measures.

In the variable \(u\), surface integration of a zonal function is \(2\pi\int_0^2\). The reproducing polynomial for evaluation at zero through ordinary degree \(j\) in the cap is
\[
                  R_j(u)=\sum_{l=0}^j\frac{2l+1}{2\pi\alpha}P_l(1-2u/\alpha),
\]
where \(P_l\) is the Legendre polynomial. Its squared cap norm and its value at the pole are both \((j+1)^2/(2\pi\alpha)\). Use \(g=1_{C_\alpha}R_j\) as trial density. The azimuthal mean of the incident at coordinate \(u\) is
\[
  e^{ik(1-u)x\cdot d}
       \sum_{b=0}^\infty
       \frac{(-k^2 |x_\perp|^2(2u-u^2)/4)^b}{(b!)^2}.
\]
This follows by integrating the exponential series in the transverse circle. On any fixed spatial housing its norm for complex \(u\) is bounded by \(C\exp(C|u|)\), by comparison with the square of an exponential series. The bounded own exterior solution maps applied on a larger housing preserve this vector-valued estimate by linearity and the incident interior estimate. The averaged series solves Helmholtz also for complex \(u\) by analyticity. Cauchy's formula bounds the coefficients by \((C/l)^l\) at positive degrees. Reproduction through \(j\) and the bound \(\|g\|_1\le j+1\) give physical error at most \(\exp(-j\log(j/\alpha)+O(j+1))\) for large \(j\). Since \(N\to\infty\), choosing \(j=\lceil(1+\eta)N\rceil\) gives the upper estimate for every fixed \(0<\eta<1/4\).

For the lower estimate, it suffices to consider approximants of at most twice this trial norm. Its logarithm is \(o(t)\). Take \(j=\lfloor(1-\eta)N\rfloor\). The full-sphere norm of \(R_j\) is at most \(C(j+1)^2\alpha^{-1}(C/\alpha)^j\), for example by the three-term recurrence. As \(N\le(1+o(1))n\), (327.2) then gives an absolute moment error \(o(1)\), by \(j\log(j/\alpha)\le(1-\eta)t\). Cap Cauchy–Schwarz gives the lower bound \((j+1)/\sqrt{2\pi\alpha}\) up to a relative \(o(1)\). Let \(\eta\) decrease to zero.

For the fixed-cap upper estimate of (327.1) put \(\chi=\operatorname{arcosh}(4/\alpha-1)>0\). On all spherical polynomials \(P\) through degree \(j\),
\[
                   \|P\|_\infty\le C_\alpha(j+1)^2 e^{\chi j}
                                                  \|P\|_{L^2(C_\alpha)} .
\]
In fact \(D(u)=\int_0^{2\pi}|P|^2\,d\phi\) is an ordinary nonnegative polynomial of degree at most \(2j\). Each azimuthal frequency \(m\) has the factor \((2u-u^2)^{|m|/2}\) times a polynomial of degree at most \(j-|m|\). On \([0,\alpha]\) the Legendre reproducing formula for degree \(2j\), with \(|P_l|\le1\) in the Legendre interval, gives \(\sup D\le (2j+1)^2\alpha^{-1}\int_0^\alpha D\). Outside the cap the same formula costs at most \(e^{2j\chi}\) additionally, since \(|P_l(\cosh v)|\le e^{lv}\) by the integral of \((\cosh v+\sinh v\cos\phi)^l\) with normalized angle. Cauchy–Schwarz on at most \(2j+1\) azimuthal frequencies gives the stated bound.

Represent \(P\mapsto\int P\,d\mu\) on this finite cap space by integration against a density of norm at most \(C_\alpha(j+1)^2e^{\chi j}\|\mu\|_{\rm TV}\), using the usual conjugation of its Riesz vector. It matches all moments through \(j\). Its physical error is at most \(\exp(-T_j+O_\alpha(j+1))\) times a fixed constant by the factorial tail bound. Choose \(j=\lceil(1+\eta)n\rceil\) and then let \(\eta\) decrease to zero. This proves the upper exponential rate for every fixed finite measure.

For the lower estimate use local coordinates \(y=\omega_\perp\) at \(-d\). Let \(B(y)\) be the first nonzero homogeneous Taylor term of \(f\) there, of degree \(b\), which exists by analyticity. Set \(P=\overline{B(y)}\,T_j^{\rm Ch}(2u/\alpha-1)\) on the sphere, using the Chebyshev polynomial of the first kind, and \(j=\lfloor(1-\eta)n\rfloor\). This polynomial has bounded cap norm and full norm \(O(e^{\chi j})\), so (327.2) has vanishing error even at degree \(j+b\). On a sufficiently short fixed interval ending at \(u=2\), the real part of the azimuthal integral of \(\bar B f\) is at least \(c_0(2-u)^b\) by the leading square and \(|y|^2=u(2-u)\). The Chebyshev factor is positive there and at least \(c_1e^{\chi j}\) on \(2-1/j\le u\le2\), by its hyperbolic cosine formula. Outside that fixed interval its growth is at most \(C e^{(\chi-\delta)j}\) for some \(\delta>0\). The atom contributes only \(O(1)\). Thus the moment of \(\mu\) has modulus at least \(c_2 j^{-b-1}e^{\chi j}\). The upper estimate allows us to take \(\log(1+\|g\|)=o(t)\), so cap Cauchy–Schwarz proves the claimed limit.

In particular, on a nonempty side of an original match the chamber fields \(U_j\) and \(\overline{U_j}\) have the two different costs when each is tested about its own atomic direction. Indeed conjugation of a true exterior total changes the incident distribution to \(\delta_{-d}\) plus a nonzero real-analytic density from the scattered wave. Explicitly this density is \(-ik\overline{F_j(-\omega;d)}/(8\pi^2)\), by subtracting the outgoing from the incoming fundamental solution for the conjugated compact source. Vanishing of \(F_j\) would contradict the wall trace of the plane. This is exactly the regular part which the unrestricted leading cost in native 72-JP1 cannot distinguish.

# Proposition 328. A uniform lower cost for every real field, even with a moving chamber mode

## statement

Use the true samples and the angular map of Proposition 326. Fix \(0<b<1\) and allow densities \(g\) supported on \(\omega\cdot d\ge b\). If
\[
                   \|Lg\|=1,\qquad \|\Im Lg\|\le e^{-t},
\]
then, as \(t\to\infty\), uniformly over all such densities,
\[
                \log\|g\|_2 \ \ge\ (\operatorname{atanh} b-o(1))\,t/\log t .
\]
The same estimate holds for approximation to error \(e^{-t}\) of any real unit vector of fields, including variable choices from arbitrary full room eigenspaces. A phase rotation of the target is allowed. For one fixed nonzero real target \(z\) the stronger estimate
\[
       \limsup_{t\to\infty}\frac{\log C_{z,1-b}(t)}{t/\log t}
                              \ \ge\ \operatorname{arcosh}\frac{1+b}{1-b}
\]
holds.

## proof

Choose a side on which the total has norm bounded below, passing to a fixed side on any sequence under consideration. Write \(x=\omega\cdot d\), \(Rg(\omega)=\overline{g(-\omega)}\), and let \(f\) be the regular correction in the incoming wave for the conjugate total on that side. Thus \(f=-ik\,\overline{F^g(-\omega)}/(8\pi^2)\) as in Proposition 327. It has the bound
\[
       \|(1-\Pi_J)f\|_2\le e^{-T_J+C(J+1)} M,\qquad M=1+\|g\|_2,
\]
by the outgoing representation on a fixed sphere, where the Cauchy norms are bounded by \(C M\). Taylor approximation of its plane kernel with one spatial derivative gives the displayed bound. Also \(\|f\|\le CM\). The field of \(g-Rg-f\) has sample norm at most \(2e^{-t}\). Put \(n=t/\log t\), \(\kappa=\operatorname{atanh} b\). It suffices to treat \(M\le e^{(\kappa+1)n}\). For \(N=\lfloor(1-\eta)n\rfloor\) with small fixed \(\eta>0\), (327.2) on the selected side gives
\[
       \left|\int P(g-Rg-f)\right|\le e^{-\eta t/2}\|P\|_2
                      \qquad(\deg P\le N).                                \tag{328.1}
\]
All integrals use full angular area measure. Take \(J=\lceil n/\sqrt{\log n}\rceil=o(n)\). The tail of \(f\) and the physical tail of \(g\) above \(J\) are bounded by \(M e^{-A_n n}\) for some \(A_n\to\infty\).

First the scattered correction itself is small. Set \(h=\Pi_J f\), \(l=\lfloor(N-J)/2\rfloor\), \(y=(1+b^2-2x^2)/(1-b^2)\). In (328.1) test with \(\bar h T_l^{\rm Ch}(y)\). On \(|x|\ge b\) the Chebyshev factor is bounded by one. On the belt \(|x|<b\) it is positive, bounded by \(e^{2\kappa l}\), and at least \(e^{(2\kappa-\rho)l}/2\) for \(|x|<\delta\) with any small fixed \(\rho>0\) and sufficiently small fixed \(\delta>0\). As in Proposition 327, the polynomial \(\int|h|^2\,d\phi\) on \([-\delta,\delta]\) gives
\(\|h\|^2_{|x|<\delta}\ge e^{-C_\delta(J+1)}\|h\|_2^2\) by Legendre expansion from this interval. Thus
\[
 \big(\tfrac12 e^{(2\kappa-\rho)l-C_\delta(J+1)}-1\big)\|h\|^2
                 \le C M \|h\|.
\]
Indeed the two incident caps cost at most \(2M\|h\|\), and the tail and moment errors remain negligible after multiplication by \(e^{2\kappa l}\). This proves \(\|f\|\le M\exp(-(\kappa-\rho)N+o(n))\), with room in \(\rho\).

To separate the caps put \(q=(1-b)/(1+b)=e^{-2\kappa}\), \(l'=\lfloor(N-J-1)/2\rfloor\) and
\[
            B(x)=\frac12\left(1+\frac{2x}{1+b}
                              \sum_{a=0}^{l'}q^a P_a(y)\right).
\]
The Legendre generating series on \(|x|\ge b\) sums to \((1-2qy+q^2)^{-1/2}=(1+b)/(2|x|)\), with tail at most \(q^{l'+1}/(1-q)\). Thus \(B\) approximates one on the positive cap and zero on the negative cap to error \(C_b q^{l'+1}\). It is bounded by \(C_b(N+1)\) on the entire sphere since \(P_a(y)\) on the intervening belt is bounded by \(e^{2\kappa a}\). In (328.1) use \(B(x)\bar v\) for every unit spherical polynomial \(v\) through \(J\). It follows that
\[
         \|\Pi_Jg\|\le M\exp(-(\kappa-\rho)N+o(n)).
\]
The true field has norm bounded below on the selected side. Its high tail was already bounded, and \(L\) is bounded on the low block. This gives the first assertion on sending \(\eta,\rho\) to zero. An error \(e^{-t}\) in approximating any real unit field allows normalization at cost \(1+O(e^{-t})\) and a bounded change in \(t\).

For the fixed-target statement suppose the upper exponential rate were strictly smaller than \(\chi_0=\operatorname{arcosh}((1+b)/(1-b))\). On one nonzero side Proposition 326 yields a unique entire incident expansion \(a\) with \(\log(1+\|a_l\|)=o(T_l)\). Its true total is real by analytic continuation from the sample. By conjugation and uniqueness of the incident expansion, \(a-Ra=f\), now with a fixed smooth real-analytic correction from its scattered wave. The coefficient equality means equality against every polynomial, even though \(a\) need not be a distribution.

Choose \(0<c<\chi_0\) above the assumed upper rate. For every fixed polynomial \(v(\omega)\) the functional
\[
         A_v(P)=\langle a,v(\omega)P(x)\rangle
\]
on one-variable polynomials obeys
\[
                   |A_v(P)|\le C_v e^{c j}\sup_{[b,1]}|P|,
                       \qquad \deg P\le j .                                \tag{328.2}
\]
To see this, approximate at \(t=(1+\eta)j\log j\) with \(\eta>0\) small enough to keep the density norm \(\le C e^{cj}\) with strict exponential room. Truncation through \(3n\) for both \(g\) and \(a\) in (327.2) has physical tail \(e^{-3t+o(t)}\), by the subfactorial bound. The moment error for \(vP\) is \(\le e^{-\eta j\log j+O_v(j)}\sup_{[b,1]}|P|\), using the exponential continuation bound on \([-1,1]\) for a polynomial on the fixed interval. This proves (328.2). For \(Ra\) the reflected interval \([-1,-b]\) has the same estimate.

Here is the resulting separation argument. For a parameter \(c<c'<\chi_0\), let \(K_+\) be the closed ellipse with foci \(b,1\), center \((1+b)/2\), and semiaxes \((1-b)\cosh(c')/2,(1-b)\sinh(c')/2\). Let \(K_-=-K_+\); they lie strictly in the respective right and left half-planes. The Cauchy transforms \(A_v((z-x)^{-1})\) are well defined and holomorphic off \(K_+\). In fact expand the kernel in Chebyshev polynomials on \([b,1]\) by substituting \(x=(1+b)/2+(1-b)(w+w^{-1})/4\). On compact sets of \(z\) off \(K_+\), the Laurent coefficients on the annulus \(e^{-c'}\le|w|\le e^{c'}\) decay as \(O(e^{-c'|j|})\) and equal coefficients of opposite indices. Estimate (328.2) gives normal convergence. Near infinity the transform has Laurent coefficients \(A_v(x^j)\), by the same estimate applied to the convergent kernel expansion there. The reflected transform is defined off \(K_-\).

Their difference therefore agrees near infinity with the ordinary Cauchy transform of the pushforward of \(v f\,d\sigma\) by \(x\). The equality continues from above and below to the open real interval between the ellipses, by paths along the imaginary axis followed by a short horizontal displacement. The difference is holomorphic across this interval. The jump of the ordinary transform there is a nonzero constant times the azimuthal integral of \(vf\), by the elementary Poisson approximate identity. It follows that those integrals vanish there for every polynomial \(v\). At each such latitude the restrictions include all trigonometric polynomials, so \(f=0\) on an open belt, hence everywhere by analyticity. Now the two transforms agree on the connected complement of the disjoint ellipses. They glue to an entire function decaying at infinity, necessarily zero. This gives \(A_v(1)=0\) for all \(v\), so \(a=0\), a contradiction. The argument for the stronger bound requires a fixed real field; two moving approximants to unrelated fields need not have the same limiting moments.
