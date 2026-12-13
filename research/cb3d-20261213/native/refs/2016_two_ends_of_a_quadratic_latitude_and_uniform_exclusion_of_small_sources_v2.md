# The two complex ends of a quadratic latitude

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Use coordinates centred at an arbitrary fixed point \(o\), with unit polar axis \(e\). Suppose a real open patch of the physical wall off this centre is on the surface
\[
             e\cdot(x-o)/t=w(t)=(t^2-ct+b)/B,\qquad t=|x-o|,
                 \qquad b,c\in\mathbb R,\quad B>0.                    \tag{1}
\]
For **every** actual body with this patch, a single ball about \(o\) of positive radius, chosen independently of the prescribed \(k,d\), cannot support any compact distribution whose outgoing field has the same complete complex scattered far field. There is no rotational assumption on the rest of the body, on the recovered column or on the illumination. In particular this excludes a single isolated centre of continuation at \(o\), even with an essential singularity. The conclusion concerns these source representations. It does not classify all possible comparison walls.

## Proof

Translate the centre to zero and divide the fields by the fixed incident phase there. Write \(a=d\cdot e\), \(D=\sqrt{1-a^2}\). At a fixed complex radius \(t\) the average of the plane on latitude \(w\) is
\[
          e^{ika t w} J_0(k D t\sqrt{1-w^2}).
\]
The square root is harmless by evenness. Use the abbreviation
\[
             p(t)=t e^{ika t w(t)} I_0(kD t\sqrt{w(t)^2-1}),           \tag{2}
\]
where \(I_0(\zeta)=J_0(i\zeta)\). This is entire in \(t\).

### From the actual wall to an entire generating function

Suppose a scattered field produced by an equivalent source in the ball of radius \(\epsilon\) exists. It agrees with the true scattered wave at the end by Rellich. Fix a real patch chart off the axis, where \(-1<w<1\). Such a chart exists since the axis cannot contain a surface patch. Here (1) has coordinates \(t\) and azimuth, since latitude on each sphere is a regular coordinate off the axis. A compact connector to the end in the true fluid avoiding the centre, starting just outside this chart, exists by connectedness with a point removed. Take \(\epsilon\) sufficiently small to miss the chart and connector. The total continued by the source is zero on the chart by continuation and the true Dirichlet trace. Real analyticity on each full latitude outside the ball gives zero average on an interval of \(t\).

The outgoing azimuthal mean has a series in \(h_\ell^{(1)}(kt)P_\ell(w)\), by spherical separation, with \(P_\ell(1)=1\). On multiplying by \(t\) and absorbing the nonzero constants, the identity reads
\[
        \sum_{\ell\ge0} d_\ell\,t^{-\ell} Z_\ell(kt) P_\ell(w(t))=-p(t),
        \qquad
        Z_\ell(u)=\frac{i u^{\ell+1}h_\ell^{(1)}(u)}{(2\ell-1)!!}.        \tag{3}
\]
The terminating spherical Hankel formula gives
\[
 Z_\ell(u)=e^{iu}\sum_{j=0}^{\ell}
          \frac{2^j(\ell)_j}{(2\ell)_j}\frac{(-iu)^j}{j!},
\]
with falling factorials and empty product one. Hence \(|Z_\ell(u)|\le e^{2|u|}\), and \(Z_\ell\to1\) locally uniformly by the exponential series. Parseval on each real sphere of radius \(t>\epsilon\), with the norm of \(P_\ell\) equal to \(\sqrt{4\pi/(2\ell+1)}\), gives \(\limsup |d_\ell|^{1/\ell}\le\epsilon\). In particular (3) continues analytically across any preassigned bounded closed annulus of positive radii containing the initial interval, for sufficiently small geometric \(\epsilon\). Indeed the Legendre generating function gives at most an exponential in \(\ell\) on compact \(w\)-sets. This choice is independent of \(k,d\).

Put
\[
 b_j=4^{-j}\binom{2j}{j},\quad A(x)=\sum_{\ell\ge0} A_\ell x^\ell,
 \qquad A_\ell=b_\ell d_\ell .
\]
Near \(t=\infty\) take the large root \(\lambda\) of \(\lambda+\lambda^{-1}=2w(t)\), and set \(x=\lambda/t\). This has an ordinary inverse \(T(x)\) near infinity, with \(T=Bx/2+c+O(1/x)\). More precisely \(T\) is the large root of
\[
                T^3-(c+Bx/2)T^2+bT-B/(2x)=0 .                       \tag{4}
\]
Indeed \(w(T)=(xT+1/(xT))/2\). Take a fixed sufficiently large \(R_0\) such that throughout \(|x|>R_0\), all these branches are analytic, \(T\ne0\), \(|xT|>2\). Choose the annulus for (3) to include the image of \(2R_0\le |x|\le 3R_0\), and choose \(\epsilon\) also with \(1/\epsilon>4R_0\). Then on that open annulus in \(x\),
\[
  \sum_{\ell\ge0} A_\ell x^\ell M_\ell(x)=-p(T(x)),\qquad
  M_\ell(x)= Z_\ell(kT)\sum_{j=0}^\ell
             b_j\frac{b_{\ell-j}}{b_\ell}(xT)^{-2j}.                  \tag{5}
\]
This is the factorization of the Legendre generating function into two square roots. Locally uniformly on the whole exterior disk,
\[
                       M_\ell(x)\longrightarrow
                    M(x)=(1-(xT)^{-2})^{-1/2}.
\]
For instance \(b_{\ell-j}/b_\ell\le C\sqrt{j+1}\) by the central binomial estimates. The limit is invertible there.

We prove that \(A\) is entire. If its radius \(R_*\) were finite, let \(E_\ell=M_\ell/M-1\). Divide (5) by \(M\) and take Laurent coefficients indexed by \(n\ge L\) to get
\[
                A_n+\sum_{\ell\ge L} [x^{n-\ell}]E_\ell\, A_\ell=f_n ,
\]
where \(f_n\) comes from a function holomorphic on the full exterior disk, including the finitely many terms moved to the right. Termwise extraction on the starting annulus is valid. Take radii \(R_0<r_1<r_2<R_*<r_3<r_4\). On the sequence space with norm \(\sup_{n\ge L}|A_n|r^n\) for \(r=r_2,r_3\), the sum operator has norm \(o(1)\) as \(L\to\infty\). Cauchy estimates on \(r_1,r_4\) bound its weighted entries by a uniformly vanishing factor times \((r_1/r)^{\ell-n}\) for \(\ell>n\), or \((r/r_4)^{n-\ell}\) otherwise. The right side belongs to both spaces. For large \(L\) the solutions coincide by uniqueness on the weaker space. This contradicts \(R_*<r_3\). As \(b_\ell^{1/\ell}\to1\), (3) now holds throughout \(t\ne0\) by normal convergence and identity. No small-source assumption is used below.

### Large radii and control on a ray

We give quantitative estimates, including the angular accuracy needed when two leading phases agree. Put
\[
                       K=k B^2/8 .
\]
For a large real scale \(R\), set \(N=\lfloor R^{29/10}\rfloor\), \(A^{[N]}(x)=\sum_{\ell\ge N}A_\ell x^\ell\), and
\[
              U_N(x)=\sup_{0<s\le1} s^{-N}|A^{[N]}(s x)|.
\]
For a sequence multiplier \(m_\ell\) on this tail, its norm on a ray refers to the same supremum applied after multiplying the coefficients. The multiplier \(1/(\ell-h)\) has norm at most \(1/(N-h)\) for real \(h<N\), by integrating \(A^{[N]}(u x)u^{-h-1}\) from zero to one, also at every subpoint. Products are bounded by the products of these norms. Parameters in multipliers are frozen at the evaluation point, not varied in the integrations.

Here are two approximations used below. All their constants may depend on the fixed experiment. For \(|u|\le C R\), \(\ell\ge N\), replace \(Z_\ell(u)\) by
\[
             Z^0_\ell(u)=\sum_{j=0}^{\lfloor N/4\rfloor}
             \frac{u^{2j}}{2^j j!\prod_{h=1}^j(2\ell-2h+1)} .           \tag{6}
\]
This has ray norm \(1+O(R^2/N)\) as an upper bound and differs from the identity by \(O(R^2/N)\) in norm. The pointwise error in each multiplier is at most \(\exp(-c_0 N\log R)\) for some \(c_0>0\). In fact the Taylor coefficients to this order are those in (6): the spherical equation gives \(Z''-2\ell Z'/u+Z=0\), \(Z(0)=1\), with the first possible free odd coefficient at \(2\ell+1\). The bound \(e^{2|u|}\) on the circle of radius \(N\) proves the error by Taylor estimation. Secondly, for \(R/2\le |y|\le R\) truncate the sum in (5), evaluated at \(y\), at the same \(j=\lfloor N/4\rfloor\). It differs from the identity by \(O(R^{-4})\) in ray norm since
\[
              \frac{b_{\ell-j}}{b_\ell}
             =\prod_{h=0}^{j-1}\left(1+\frac{1/2}{\ell-h-1/2}\right)
\]
has uniformly bounded norm there and \(|yT(y)|\gtrsim R^2\). The omitted terms are again \(O(\exp(-c_0 N\log R))\) uniformly by the binomial estimate after decreasing \(c_0\). The product approximates \(M_\ell\) to this accuracy and has distance \(O(R^2/N)\) from the identity in ray norm. The factor \(e^{O(R)}\) is harmless.

For the pointwise errors to be summed over infinitely many \(\ell\), one needs summability or room in the radius. We provide this first at the full circle using a bound that decreases with \(\ell\). In these two truncations replace the cutoff by \(\lfloor\ell/4\rfloor\) for estimating the remainder at a single index. The preceding Taylor argument on the circle of radius \(\ell\) and the geometric bound give error \(O(e^{-c_0\ell\log R})\). Between the two cutoffs the omitted terms in (6) and the angular factor are bounded respectively by
\[
        \sum_{j>N/4}\frac{(C R^2/\ell)^j}{j!},
        \qquad
        C\sum_{j>N/4} (C/R^4)^j .
\]
The second bound does not decay in \(\ell\). Instead, in the large-radius angular factor separate its limiting scalar \(M(y)\). For \(j\le\ell/4\),
\[
                 \left|\frac{b_{\ell-j}}{b_\ell}-1\right|
                           \le C j/\ell .
\]
Keep, in addition to the angular truncation, the scalar tail \(\sum_{j>N/4} b_j(yT(y))^{-2j}\) as a multiple of the identity. This costs \(O(e^{-c_0N\log R})\) in ray norm. The remaining angular error is bounded by \(C e^{-c_0 N\log R}/\ell\) after decreasing \(c_0\), using the geometric estimate also beyond \(\ell/4\). The same bound holds for (6) by the first sum, extracting a factor \(1/\ell\). All exact and approximate multipliers here are uniformly bounded on \(\ell\ge N\). Thus, by Parseval and Cauchy–Schwarz with \(1/\ell\), the resulting total pointwise error at \(y\) is at most
\[
          C e^{-c_0 N\log R}
              \max_{|z|=|y|}|A^{[N]}(z)|.                             \tag{7}
\]

At all the radii under consideration the terms with \(\ell<N\) cost at most \(e^{C N\log R}\) by entireness of \(A\), the finite formula in (5) and the bound for \(Z_\ell\). On \(|x|=R\), the maximum of \(U_N(x)\) is precisely \(\max_{|z|=R}|A^{[N]}(z)|\), by the maximum principle after division by \(x^N\). Equation (5) therefore bounds this maximum by the maximum of \(|p(T)|\) plus the low terms and a vanishing fraction of itself. Since \(T w(T)=B^2 x^3/8+O(R^2)\), and \(T\sqrt{w(T)^2-1}\) with the large determination has the same leading term, (2) and the integral representation of \(I_0\) give
\[
                    \max_{|x|=R}|A(x)|\le e^{K R^3+C R^2}.           \tag{8}
\]
Indeed the two coefficients \(ia\pm D\) have modulus one.

For \(|x|=R\) put
\[
        P_*(x)=\sup_{1/2\le s\le1} s^{-N}|p(T(sx))|,\qquad
        L(R)=\exp(K R^3-c_1 R^{29/10}\log R)
\]
with sufficiently small fixed \(c_1>0\). Uniformly on this circle,
\[
 \begin{split}
 U_N(x)&\le 2P_*(x)+L(R),\\
 |A(x)+p(T(x))|&\le C(R^2/N)P_*(x)+L(R).                              \tag{9}
 \end{split}
\]
Indeed (8) at \(R/2\) controls \(s\le1/2\) by the maximum principle on the smaller disk with division by the power and factor \(2^N\). On \(1/2\le s\le1\), multiply (5) by \(s^{-N}\). The multiplier errors in ray norm cost \(O(R^2/N)U_N(x)\). The other errors in (7) are absorbed using (8), even with \(2^N\), and the finite part costs \(2^N e^{C N\log R}\). This proves (9) by absorption, decreasing \(c_1\) to allow fixed constants. The same argument works with \(N\) fixed at any integer between \(R^{29/10}/2\) and \(2R^{29/10}\), with uniform constants.

Let
\[
 S(x)=B^2 x^3/8+cB x^2/2+(c^2-2b)x/2,\qquad
             \mathcal A=\{ia+D,ia-D\}
\]
with repetitions removed. Dividing (4) by \(T^2\) gives \(T=Bx/2+c-b/T+B/(2xT^2)\). The last term is \(O(x^{-3})\). Substitution yields, with \(h=B/2\),
\[
 T=h x+c-b/(h x)+bc/(h^2 x^2)+O(x^{-3}),\qquad
 T w(T)=xT^2/2+1/(2x)=S(x)+O(1/x).
\]
Also \(T\sqrt{w(T)^2-1}=xT^2/2-1/(2x)=S(x)+O(1/x)\) with the indicated determination. We record two consequences of (9).
* If \(\max_{\gamma\in\mathcal A}\Re(\gamma e^{3i\arg x})\le1-\delta\) for fixed \(\delta>0\), then \(P_*(x)\le \exp((1-\delta')K R^3)\) for some \(\delta'>0\). This follows from the integral for \(I_0\), the cubic term at \(sx\), and \(2^N=\exp(o(R^3))\).
* Suppose \(\arg x\) is within \(O(R^{-1/10})\) of a maximizing direction \(\gamma e^{3i\phi}=1\) for some \(\gamma\in\mathcal A\). Then \(\gamma\) is unique at this direction. Write \(\gamma=ia+\sigma D\) with \(\sigma=\pm1\) when \(D>0\). Uniformly in these sectors
\[
 p(T(x))=(1+o(1))\,h x\, e^{k\gamma S(x)}
 \begin{cases}
  1,&D=0,\\
  (2\pi k\sigma D S(x))^{-1/2},& D>0 .
 \end{cases}                                                        \tag{10}
\]
The square root has positive real part. For \(D>0\) the argument of \(\sigma D S\) stays in a closed sector of the open right half-plane, since \(\sigma\cos(3\phi)=D>0\). The asymptotic \(I_0(z)\sim e^z/\sqrt{2\pi z}\) there follows from \(\pi^{-1}\int_0^\pi e^{z\cos u}du\) by scaling \(u\) by \(|z|^{-1/2}\) and the Gaussian integral, with domination by a fixed Gaussian after removing \(e^z\). Use evenness for the negative sign. The same estimates hold down to \(s=1/2\). The increasing real phase along this interval has derivative in \(s\) bounded below by a positive multiple of \(R^3\), dominating the \(s^{-N}\) factor. Thus \(P_*(x)\le C |p(T(x))|\), and
\[
       |p(T(x))|\ge\exp(K R^3-C R^{28/10}),\qquad
                      A(x)=-(1+o(1))p(T(x)).                         \tag{11}
\]
These estimates keep the lower terms in the phase rather than replacing the incident wave by its cubic rate.

### The two evaluations at the small end

Take now \(t\to0\) in (3). Put \(\lambda_\pm=w(t)\pm\sqrt{w(t)^2-1}\), \(x_\pm=\lambda_\pm/t\), \(R_j=|x_j|\) for \(j=+,-\), and \(R=\max R_j\). Both roots have nonzero finite limits along the branches considered below. First take \(|b|<B\), so \(b/B=\cos\theta\), \(0<\theta<\pi\), and label by \(\lambda_\pm(0)=e^{\pm i\theta}\). Also allow \(|b|=B\), taking paths for which
\[
 |1-\lambda_j^{-2}|\asymp |t|^\beta,\qquad
 |1-u\lambda_j^2|\ge C^{-1}|t|^\beta \quad(0\le u\le1),               \tag{12}
\]
where \(\beta=1/2\) if \(c\ne0\) and \(\beta=1\) if \(c=0\). For the interior case take \(\beta=0\) and (12) holds automatically. In the endpoint case we will also allow a loss of \(R^{1/10}\) in the lower bound in (12). These paths have \(\lambda_+/\lambda_-\notin[0,\infty)\). In all these cases \(R_j/R\to1\).

Use the following exact identity for Legendre polynomials.

\[
       P_\ell(w)=\sum_{j=+,-}\lambda_j^\ell
        \frac{1}{\pi}\int_0^1
               \frac{u^\ell C_j(u)}{\sqrt{1-u}}\,du,\qquad
        C_j(u)=\frac{\sqrt{1-\lambda_j^{-2}}^{-1}
                            \sqrt{1-\lambda_j^2}}{\sqrt{1-\lambda_j^2 u}}.
                                                                         \tag{13}
\]
The notation \(\sqrt{1-\lambda_j^{-2}}^{-1}\) means the reciprocal of the square root. All roots in (13) are principal. For a direct proof, integrate the binomial generating function, equivalently use
\[
        P_\ell(w)=\frac1\pi\int_{\lambda_-}^{\lambda_+}
               \frac{v^\ell\,dv}{\sqrt{(\lambda_+-v)(v-\lambda_-)}} .
\]
On the straight segment this is the arcsine average, with the branch giving total mass one. The formula follows by summing the geometric series in its generating function. Deform the segment to the two segments via zero, using the branch in the triangle, with integrable endpoint singularities. The coefficient of \(du/\sqrt{1-u}\) in the contribution at \(\lambda_j\), setting \(v=\lambda_j u\), has square \((1-\lambda_j^{-2})^{-1}(1-\lambda_j^2)/(1-\lambda_j^2u)\). At \(w=0\), \(\lambda_\pm=\pm i\), both contributions have the positive determination \(1/\sqrt{1+u}\). The formula continues from there for \(\lambda_+\) in either open half-plane with inverse \(\lambda_-\), by holomorphy (or continuity through opposite collinear rays). This proves (13).

Write \(C_j=C_j(1)=(1-\lambda_j^{-2})^{-1/2}\). For the \(\ell\)-th coefficient, the integral for the comparison amplitude \(C_j u^{-1/2}\), divided by \(b_\ell\), equals \(C_j\) by the beta integral. We show that replacing the normalized integral by \(C_j\) incurs ray norm error at most \(O(R^{(3/2)(\beta+1/10)}/N)\) for \(\ell\ge N=\lfloor R^{29/10}\rfloor\). For the difference integral set
\[
               G(u)=(1-u)^{-1/2}(C_j(u)-u^{-1/2}C_j).
\]
The prefactor of \(1/\sqrt{1-\lambda_j^2u}\) in (13) has bounded modulus. By (12) and the allowed loss,
\[
 |G(u)|+|uG'(u)|\le C R^{(3/2)(\beta+1/10)}u^{-1/2}(1-u)^{-1/2},\quad G(1)=0.
\]
Use \(1/b_\ell=(\ell+1/2)\int_0^1 v^\ell (1-v)^{-1/2}dv\), and integrate by parts in \(u\) to replace \((\ell+1/2)u^\ell G(u)\) under the integral by \(u^\ell[-uG'(u)-G(u)/2]\). Boundary terms vanish. The two integrals are now a multiplier with norm bounded by the absolute integrals weighted by \((uv)^N\). Each beta factor costs \(O(N^{-1/2})\), proving the assertion. This is \(o(1)\) even in the coalescing case.

The factor \(Z_\ell(kt)\) is treated by (6) and (7), now with \(|kt|=O(R^{-1})\). The norm cost of its difference from the identity after truncation is \(O(R^{-2}/N)\), harmless multiplied by \(O(R^{\beta/2})\). Its summable Taylor error is still bounded by \(C e^{-c_0N\log R}/\ell\), and the normalized integrals in (13) cost at most \(C R^{(\beta+1/10)/2}\) pointwise. Thus at each of the two evaluations the tail in (3) equals
\[
                C_j A(x_j)+o(1) U_N(x_j)+O(L(R_j))                   \tag{14}
\]
where the error notation denotes a bound in modulus, and \(c_1\) in \(L\) can be decreased. This uses (8), including subtraction of the finite part, and \(N\asymp R_j^{29/10}\) with ratio tending to one. All low terms, including those added back to form \(A\), cost at most \(e^{C N\log R}\) and are included in the indicated \(O(L)\) errors. In particular the right side \(-p(t)\) in (3) stays bounded.

### Incompatibility at zero

First dispose of \(|b|>B\). Take the analytic root \(\lambda\) of modulus greater than one near zero. The variable \(y=t/\lambda(t)\) is a local coordinate and
\[
 \sum_{\ell\ge0} A_\ell y^{-\ell}
       Z_\ell(kt)\sum_{j=0}^\ell b_j (b_{\ell-j}/b_\ell)\lambda^{-2j}=-p(t).
\]
On a small closed \(y\)-disk the multipliers here are uniformly bounded, by the binomial estimate. Their values at zero are at least 1, since \(\lambda(0)\) is real and the term at \(j=0\) is 1. At a circle of small fixed radius \(r_0\) the negative Laurent coefficients therefore imply
\[
            |A_n|\le C\sum_{\ell>n} r_0^{n-\ell}|A_\ell|,\qquad n\ge1.
\]
For sufficiently small \(\rho>0\) the finite supremum of \(|A_n|/\rho^n\) over \(n\ge1\) is bounded by a strict fraction of itself. Thus only the constant remains, which is zero by \(p(0)=0\). This contradicts \(p'(0)=1\).

For \(|b|\le B\), choose \(\arg t=\psi+|t|^{1/10}\) as \(t\to0\), where \(\psi\) makes \(x_+\) approach a maximizing direction in (10). There is such a \(\psi\) since \(\lambda_+(0)\) is a fixed unit number. If \(|b|=B\) the roots split by a nonzero multiple of \(t^\beta\) with higher Puiseux terms, using a local sector. The imaginary part of that leading term has magnitude at least a constant times \(|t|^{\beta+1/10}\), even when it would be real on the unperturbed ray. Thus (12) with the allowed loss holds: for \(u\) close to one use the imaginary part of \(u\lambda_j^2\), and away from one use the real limit. More generally on this chosen path the real part of any nonzero leading polar Puiseux term \(C t^{-q}\), \(q\ge1/2\) and denominator at most two, diverges in magnitude. If its unperturbed real part is zero the perturbation costs only the factor \(|t|^{1/10}\), dominating terms lower by at least half a power.

If the limiting direction for \(x_-\) is not maximizing, the two limits of \(\lambda_j\) are different, so \(|b|<B\), \(R_-=R_++O(1)\). The first consequence of (9), then (9) itself and (14), show that the minus contribution is negligible compared with the plus one. In fact the loss in its principal bound is of cubic order, while \(L(R_-)\) loses order \(R_-^{29/10}\log R_-\) from the radial maximum and (11) loses only \(O(R_+^{28/10})\). The plus contribution is asymptotic to \(-C_+ p(T(x_+))\) in the sense of ratio one, by (9)–(11) and (14). This contradicts boundedness of the sum.

There remain two maximizing directions, with coefficients \(\gamma_+,\gamma_-\) selected as in (10). Each contribution separately is asymptotic to \(-C_j p(T(x_j))\), also for the endpoints since \(|C_j|\asymp R^{\beta/2}\). Neither is bounded. A necessary condition for cancellation is that
\[
                       \gamma_+ S(x_+)-\gamma_- S(x_-)                 \tag{15}
\]
have no polar part at zero. Otherwise the path just chosen and (10) make one exponentially larger in modulus than the other, even after any polynomial factors. The expansions here are ordinary Laurent series, or Puiseux series with denominator two.

For the endpoints the coefficients are the same and
\[
           S(x_+)-S(x_-)=(\lambda_+-\lambda_-)
                    \left(\frac{b^2-B^2/4}{2t^3}+\frac t2\right).     \tag{16}
\]
This follows by using \(\lambda_++\lambda_-=2w(t)\) and \(\lambda_+\lambda_-=1\). The polar term is nonzero. For the interior case the same formula when \(\gamma_+=\gamma_-\) leaves only \(\cos\theta=\pm1/2\), and then \(S(x_+)-S(x_-)\to0\).

Suppose instead that \(|b|<B\) and the two coefficients differ. This requires \(D>0\). For no pole in (15), the leading cubic terms must agree, so the nonzero leading coefficients of \(S(x_\pm)\) are in a fixed ratio, and the ratios of the second to the leading coefficients must coincide. With \(\lambda=\lambda_\pm(0)\), this latter ratio is
\[
           3\frac{\lambda_\pm'(0)}{\lambda}+\frac{4c}{B\lambda}
           =-\frac{6c}{B(\lambda-\lambda^{-1})}+\frac{4c}{B\lambda}.
\]
If \(c\ne0\), equality requires \((\lambda-\lambda^{-1})^2=-3\), hence \(\cos\theta=\pm1/2\). But then the leading cubes are identical and the two \(\gamma\)'s must agree. If \(c=0\), use instead the ratios of the coefficients of \(t^{-1}\) to the leading coefficients, which are
\[
                 \frac{6}{B(\lambda-\lambda^{-1})}
                         -\frac{8b}{B^2\lambda^2}.
\]
Equality now requires
\[
      12/B+ (8b/B^2)(\lambda-\lambda^{-1})^2(\lambda+\lambda^{-1})=0,
                   \qquad 16\cos^2\theta\sin^2\theta=3 .
\]
To see the first equality, subtract the inverse-root ratio and multiply by \(\lambda-\lambda^{-1}\). Thus \(\cos^2\theta=1/4\) or \(3/4\). The former again requires equal \(\gamma\)'s. In the latter case the leading cubes are opposite, so \(\gamma_-=-\gamma_+\), \(a=0\), and \(D=1\). Directly, for \(c=0\),
\[
           S(x_+)+S(x_-)=(b^2-3B^2/4)\,w(t)/t^3+t w(t),
\]
which tends to zero in this last case.

Finally in all remaining cases (15) tends to zero. The square-root factors in (10) have ratio tending to 1 when present: the arguments are asymptotically equal in the same right half-plane sector, using the reversed sign of \(\sigma\) when the cubic terms are opposite. Thus the ratio of the plus and minus contributions tends to
\[
       \frac{e^{i\theta}}{e^{-i\theta}}\,
       \frac{(1-e^{-2i\theta})^{-1/2}}{(1-e^{2i\theta})^{-1/2}}
                            =e^{i(3\theta-\pi/2)} .
\]
For \(\theta=\pi/3,2\pi/3\) this is \(i\) or \(-i\). For \(\theta=\pi/6,5\pi/6\) it is 1. In no case is it \(-1\), contradicting the bounded sum. This finishes the proof of the geometric forbidden ball.

An isolated punctured continuation would give equivalent sources in every such ball by multiplying the scattered wave by a smooth cutoff equal to zero near the centre and one outside the ball, then applying \(-\Delta-k^2\). Outgoing uniqueness gives the same column. This establishes the last assertion as well.

