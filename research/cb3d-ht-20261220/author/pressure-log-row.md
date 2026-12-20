# A fixed azimuthal coefficient on every high row of a physical tangent sphere

Author manuscript. Use precisely the fixed geometry, one prescribed plane wave, outgoing total $U_C$ of the core, full FF4 comparison (T), and tangent sphere of §1 of [the proportional-band note](pressure-log-band.md). The proof needs §§1–3 of that note, including the finite edge expansion and [the logarithmic-wave theorem](log-wedge.md). It does not use the proportional-band proof in §4. No lower bound here is claimed uniform over variable designs.

## 1. Statement

Put the north pole of the sphere at its contact point $P$. Take polar angles $(\rho,\phi)$ on the unit sphere about that axis, with $\phi=0$ along the edge tangent and $\phi=\pi/2$ along the first wall into $S$. These are coordinates on the sphere centered at $y=P+a\nu_A(P)$ of fixed radius $a$, with trace $f(\omega)=U_C(y+a\omega)$. They are unrelated to the incident axis. For signed integer $m$ write $d_m=|m|$ and use the orthonormal harmonics
\[
 Y_{l,m}=\sqrt{\frac{(2l+1)(l-d_m)!}{4\pi(l+d_m)!}}\,
                      P_l^{d_m}(\cos\rho)e^{im\phi},\qquad
 c_{l,m}=\int_{S^2} f\,\overline{Y_{l,m}}\,d\omega ,
\]
where $P_l^d(x)=(-1)^d(1-x^2)^{d/2}(d/dx)^d P_l(x)$. This fixes the otherwise arbitrary phase for negative $m$.

**Claim.** If (T) fails, take $\beta>0$ and the integer $M\ge0$ from (LB4). There are arbitrarily large absolute orders $|m|$, each fixed independently of $l$, for which
\[
                   c_{l,m}=(C_m+o(1))\,l^{-\beta-3/2}(\log l)^M,
                 \qquad C_m\ne0.                                  \tag{LR1}
\]
More precisely, if $\beta$ is nonintegral, (LR1) holds for **every** sufficiently large fixed $|m|$. If $\beta$ is integral, it holds for every sufficiently large fixed $|m|$ of parity opposite to $\beta$. The asymptotic is as $l\to\infty$ separately for each such $m$.

Consequently every sufficiently high degree has
\[
       b_l\ge c\,l^{-\beta-3/2}(\log l)^M,\quad
       B_N(\delta)\ge c_\delta N^{-\beta-1}(\log N)^M
\]
for each fixed $0<\delta<1$, by taking one such $m$ and then summing the squares. Conversely (T) implies exponential decay of every row by §1 of the proportional-band note. This concerns the actual physical interior-ball trace, not the far-field expansion itself.

Section 7 gives a stronger preassigned test using just one unit harmonic per degree, namely $(Y_{l,n_l}+Y_{l,n_l+1})/\sqrt 2$ with $n_l=\lfloor\log\log l\rfloor$. Its complete asymptotic is (LR8).

The critical issue is that the tangent sphere touches the seam quadratically. Simply substituting the continued wall data for $f$ would ignore the normal displacement of the sphere inside the fluid. We control that displacement by a local Dirichlet decomposition on the **smooth** original wall.

## 2. The leading trace on the sphere

Use the signed analytic wall chart $\Psi(s,t)$ of §3 of the proportional-band note and its trace $g$. Let $e_s,e_t$ be the associated orthonormal tangent vectors at zero. Set $z=(\rho\cos\phi,\rho\sin\phi)$, $n=-\nu_A(P)$ and
\[
 X(z)=y+a\big(n\cos\rho+
                (e_s\cos\phi+e_t\sin\phi)\sin\rho\big).
\]
In the smooth normal tube of the wall, write $q(z)$ for the nearest wall point and $d(z)$ for the outward signed distance. Thus
\[
 X(z)=q(z)+d(z)\nu_A(q(z)),\qquad
 \Psi^{-1}(q(z))=a z+O(\rho^2),\qquad
              c\rho^2\le d(z)\le C\rho^2 .                          \tag{LR2}
\]
The strict quadratic bound is ensured by the choice of $a$. All these maps are smooth about $z=0$.

We will show that for a polynomial $Q$ of degree at most $b=\lfloor\beta\rfloor$ and some $\eta_1>0$,
\[
 f(\rho,\phi)=Q(z)+\rho^\beta\sum_{p=0}^M(\log\rho)^p
           G_p(a\cos\phi,a\sin\phi)+O(\rho^{\beta+\eta_1}) .         \tag{LR3}
\]
Here $G_p$ are exactly those of (LB4), with the error uniform in $\phi$. In particular the top profile vanishes on a semicircle and is nonzero somewhere else.

### 2.1. Local solutions with boundary data on dyadic annuli

Let $\mathcal O=G_A\cap B_{R_0}(P)$ for $R_0$ small. Take a smooth radial cutoff $\chi$ on $[0,\infty)$ equal to one through radius one and zero beyond two, and write
\[
 h_j=2^{-j}h_0,\qquad
 \chi_j(X)=\chi(|X-P|/h_j)-\chi(|X-P|/h_{j+1}),\qquad j\ge0
\]
with $h_0\ll R_0$. On $\mathcal O$ let $v_j$ solve $(\Delta+1)v_j=0$ with trace $\chi_j U_C$ on its boundary, in particular zero on the spherical cap. This is a bounded-domain decomposition of the restriction of $U_C$ and involves no new incident fields. For small $R_0$ the Dirichlet form is coercive on $H^1_0(\mathcal O)$ by zero extension to the enclosing ball and Poincaré. Use the lift $\chi_jU_C$. The bound (121) and angular embedding give boundedness of $U_C$ near the seam. The energy test with a cutoff in $B_{4h_j}(P)$ equal to one on $B_{2h_j}(P)$ in the **core exterior**, using zero core data, gives
\[
   \int_{B_{2h_j}(P)\cap G_C}|\nabla U_C|^2\le C h_j .
\]
Thus the lift and the variational solution both have $H^1(\mathcal O)$ norm at most $C h_j^{1/2}$. The series converges in $H^1$, and the residual
\[
             v_* = U_C|_{\mathcal O}-\sum_{j\ge0}v_j
\]
solves the same equation and has zero data on a neighborhood of $P$ on the wall by telescoping the traces almost everywhere. It is smooth up to the wall near $P$ by local Dirichlet regularity, also following from the analytic half-ball proof of §2 of inner-gap.md.

Set $L(h)=1+|\log h|$. By (LB4) on each support,
\[
                     \|v_j\|_\infty\le C h_j^\beta L(h_j)^M .        \tag{LR4}
\]
For the maximum estimate compare the two signs of each real component to a constant times the positive solution $\cos((X-P)\cdot e_s)$, bounded below by $1/2$ on the small ball. Testing a positive part of a subsolution with nonpositive boundary data is justified by the coercivity just used. Hence the series is also uniformly convergent in the interior, where its sum equals the original restriction minus $v_*$ pointwise.

On a ball of radius $c h_j$ at $P$, $v_j$ has zero wall data because the support starts at $h_j/2$. For every fixed derivative order $k$ there,
\[
              |\nabla^k v_j|\le C_k h_j^{\beta-k} L(h_j)^M .
\]
Indeed rescale a half-ball by $h_j$, use the zero-wall energy test on a slightly smaller half-ball with (LR4), and apply the local derivative estimates from §2 of inner-gap.md. The analytic wall chart stays fixed. On $|z|\le c' h_j$ with $c'$ small the fundamental theorem of calculus along the wall normal gives
\[
 v_j(X(z))=d(z)H_j(z),\qquad
 |\partial_z^\ell H_j(z)|\le C_\ell h_j^{\beta-1-|\ell|} L(h_j)^M ,
\]
by integrating the normal derivative from $q(z)$ to $X(z)$ with normalized path parameter in $[0,1]$. Since $d$ vanishes to second order at zero, derivatives through any fixed order $k$ of the product are bounded there by $C_k h_j^{\beta+1-k}L(h_j)^M$. The same holds for its homogeneous Taylor coefficients of order $k$ at zero.

### 2.2. Annuli larger than the observation radius

Fix a large constant $A_0$ so $h_j\ge A_0\rho$ implies $|z|\le c'h_j$. Through degree $b$ the Taylor coefficients at zero of $v_j(X(z))$ are summable over **all** $j$, since $\beta+1-b>0$. Let $Q$ be the sum of these Taylor polynomials and that of $v_*(X(z))$. The remainders of order $b+1$ from $h_j\ge A_0\rho$ sum to at most
\[
       C\rho^{b+1}\sum_{h_j\ge A_0\rho}h_j^{\beta-b}L(h_j)^M
                \le C'\rho^{b+1}L(\rho)^{M+1}.
\]
The Taylor polynomials for $h_j<A_0\rho$ contribute $O(\rho^{\beta+1}L(\rho)^M)$ since their terms of degree $k$ are bounded by $C\rho^k h_j^{\beta+1-k}L(h_j)^M$. Therefore
\[
 f(\rho,\phi)=Q(z)+V_\rho(X(z))+O(\rho^{\beta+\eta_2}),\qquad
 V_\rho=\sum_{h_j<A_0\rho} v_j
\]
for some $\eta_2>0$. This step includes integer $\beta$, when the logarithm in the preceding sum may be needed. The positive gain comes from quadratic contact, not from a bound on a conormal derivative of $U_C$ at the edge.

### 2.3. Smaller annuli reproduce the local wall data

By (LR4) we have $|V_\rho|\le C\rho^\beta L(\rho)^M$. In the ball of radius $R=\rho^{3/2}$ about $q=q(z)$ the wall data of $V_\rho$ agree almost everywhere with $g$ for small $\rho$ and large fixed $A_0$. Indeed the remaining annuli have supports outside $A_0\rho/2$ and the full cutoff is one. Let
\[
 g_0=\rho^\beta\sum_{p=0}^M(\log\rho)^pG_p(a\cos\phi,a\sin\phi).
\]
On this wall piece $|g-g_0|\le C\rho^{\beta+\eta_3}$ for some $\eta_3>0$. To see this divide the wall coordinates by $\rho$ in (LB4). By (LR2) they stay within $O(\rho^{1/2})$ of $(a\cos\phi,a\sin\phi)$. The uniform Hölder estimates of (LB4) absorb the logarithms with a smaller positive exponent. This also treats points whose projection crosses the seam.

Subtract $g_0\cos((X-q)\cdot\nu_A(q))$ from $V_\rho$. The difference solves the homogeneous equation, its wall data are still $O(\rho^{\beta+\eta_3})$ after decreasing $\eta_3$ if necessary, and the spherical-cap bound at radius $R$ is $C\rho^\beta L(\rho)^M$. For a local barrier put $q'=q-R\nu_A(q)$ and
\[
      B(X)=1-\frac R{|X-q'|}+2R^2-|X-q|^2 .
\]
The ball of center $q'$ and radius $R$ lies in the material up to tangency by smoothness. Thus $B\ge0$ on the local fluid, and $(\Delta+1)B=B-6\le0$. On the fluid cap $|X-q|=R$ the inequality $(X-q)\cdot\nu_A(q)\ge-C R^2$ gives $|X-q'|^2\ge2R^2-C'R^3$, so $B\ge c>0$ there. At $X(z)$ one has $B\le d(z)/R+2R^2=O(\rho^{1/2})$. Compare the real component signs using a multiple of $\rho^{\beta+\eta_3}\cos((X-q)\cdot\nu_A(q))$ and a multiple of $\rho^\beta L(\rho)^M B$. The maximum estimate gives $V_\rho(X(z))=g_0+O(\rho^{\beta+\eta_4})$ for some $\eta_4>0$. This proves (LR3).

## 3. Derivative control for extracting a single row

We need more than a value bound on the remainder in (LR3). For each integer $k\ge0$ we claim
\[
       \sup_{0<\rho<\rho_0,\phi}
                       |(\rho\partial_\rho)^k f(\rho,\phi)|<\infty .   \tag{LR5}
\]
No angular derivative with respect to the sphere variable $\phi$ is claimed uniformly bounded near the pole.

First, in the edge chart, (121) bounds every fixed $(\partial_s,E)$ derivative in angular $H^1$ throughout a smaller real collar. Equation (120) supplies all higher $D$ derivatives in angular $L^2$ there by induction, because each right-hand term contains at most one $D$. Differentiate the equation also in $s,\lambda$ as needed. All its coefficients and their fixed derivatives in these variables and $\theta$ are bounded. The induction starts with two angular derivatives and proceeds in the distributional equation on the interval. One-dimensional embedding gives uniform pointwise bounds for all mixed derivatives in $(s,\lambda,\theta)$ in the real collar.

For $X(z)$ project first onto the **edge**, using its analytic tube coordinates $(s,\xi_1,\xi_2)$ with transverse vector $\xi$. Since the edge lies on the wall, its distance $r=|\xi|$ is at least $d(z)\ge c\rho^2$. Put $T=\rho\partial_\rho$ with $\phi$ fixed. Smoothness gives $\xi=\rho \xi_1^*(\phi)+O(\rho^2)$ and $T^k\xi=\rho\xi_1^*(\phi)+O_k(\rho^2)$ for every fixed $k\ge1$. In particular $|T^k\xi|\le C_k|\xi|$ even in the narrow directions almost parallel to the edge. Thus the positive-order $T$ derivatives of $\log r$ and of the transverse direction $\xi/r$ stay bounded. The same holds for the derivatives of $s$. Inverting the angular chart, whose derivative is bounded below on the closed interval, shows that all positive-order $T$ derivatives of $\theta$ are bounded. This may be checked on finitely many ordinary angular coordinate arcs, since the angular derivatives use only local lifts. The chain rule proves (LR5). Away from the pole the sphere is a compact interior surface on each closed subset, so $f$ is smooth there.

## 4. The model coefficient and the remainder

Write
\[
 H_m(\rho)=\frac1{2\pi}\int_0^{2\pi} f(\rho,\phi)e^{-im\phi}\,d\phi,\qquad
 A_{p,m}=\frac1{2\pi}\int_0^{2\pi}G_p(a\cos\phi,a\sin\phi)e^{-im\phi}\,d\phi .
\]
The top profile $G_M$ restricted to this circle is continuous and zero on one open semicircle but nonzero somewhere on the other. A trigonometric polynomial cannot have this property. Hence there are nonzero $A_{M,m}$ with arbitrarily large $|m|$. For the sharper quantifier, on the angular circle the top profile is a nonzero finite sum
\[
       \sum_{j=0}^J a_j g_j(\phi),\qquad
       g_j=(\cos\phi)^j(\sin\phi)_+^{\beta-j},\qquad
                 a_J\ne0,\quad J<\beta .
\]
This follows from (LB4) by taking the highest logarithmic power. For $0\le j<J$ one has
\[
             g_j'=(\beta-j)g_{j+1}-j g_{j-1}
\]
with the last term zero for $j=0$. The identity holds distributionally because the profiles vanish at the endpoints of their support. Thus $A_{M,m}=\mathcal P(im)B_m$ for a nonzero polynomial of degree $J$, where
\[
                 B_m=\frac{1}{2\pi}\int_0^\pi
                                      \sin^\beta\phi\,e^{-im\phi}\,d\phi .
\]
The leading coefficient is nonzero since each recurrence raises derivative degree by one and $\beta-j>0$. The values $B_0,B_1$ are nonzero, and for $m\ge0$ integration of the derivative of $\sin^{\beta+1}\phi\,e^{-i(m+1)\phi}$ gives
\[
         B_{m+2}=\frac{m-\beta}{m+\beta+2}B_m .
\]
Negative indices follow by conjugation for the $B_m$. Hence the asserted parity choices give nonzero $A_{M,m}$ for all sufficiently large fixed $|m|$. In the integral case the other parity has zero **top** coefficient beyond $\beta$, with no inference about lower logarithmic powers or higher radial terms.

Fix such an $m$ with $d=d_m>\beta+2$. It annihilates the polynomial $Q(z)$ in (LR3). For real $\sigma$ near $\beta$ use the model
\[
             \psi_\sigma(\rho)=(\sin\rho)^d
                            [2(1-\cos\rho)]^{(\sigma-d)/2}.
\]
Then $\psi_\sigma=\rho^\sigma(1+O(\rho^2))$ with the same analytic factor estimate when differentiated in $\sigma$ after removing $\rho^\sigma$. We have
\[
 H_m(\rho)=\sum_{p=0}^M A_{p,m}
                      \left.\partial_\sigma^p\psi_\sigma(\rho)\right|_{\sigma=\beta}
                      + R_m(\rho),\qquad
        R_m(\rho)=O(\rho^{\beta+\eta})                               \tag{LR6}
\]
near zero for some $\eta>0$. The logarithmic radial derivatives of $R_m$ of each fixed order are bounded by (LR5) and the explicit models. The function $R_m(\rho)e^{im\phi}$ is smooth away from the north pole, including at the south pole. Indeed projection onto an azimuthal frequency is integration of rotations about the polar axis, preserving smoothness there, and $(\sin\rho)^d e^{im\phi}$ is polynomial in the two horizontal spherical coordinates.

We calculate the degree-$l$ integral of the model. With $D_x=d/dx$ and $l\ge d$,
\[
 (1-x^2)^d D_x^dP_l(x)
 =\frac{(-1)^{l-d}(l+d)!}{2^l l!(l-d)!}\,
                            D_x^{l-d}(1-x^2)^l .
\]
For example divide by $(1-x^2)^d$ and check that both polynomials of degree $l-d$ are orthogonal to lower degrees with that weight by integration by parts, with equal leading coefficients from the Legendre Rodrigues formula. Put $\alpha=(\sigma-d)/2$. Substituting and integrating by parts $l-d$ times yields
\[
 \begin{split}
 I_{l,d}(\sigma)
   &:=\int_0^\pi\psi_\sigma(\rho)P_l^d(\cos\rho)\sin\rho\,d\rho\\
   &=(-1)^d\frac{2^{\alpha-l}(l+d)!}{l!(l-d)!}
      \frac{\Gamma(l-d-\alpha)}{\Gamma(-\alpha)}
        \int_{-1}^1(1-x)^{\alpha+d}(1+x)^l\,dx\\
   &=(-1)^d 2^{\sigma+1}
        \frac{\Gamma((\sigma+d)/2+1)}{\Gamma((d-\sigma)/2)}
        \frac{(l+d)!}{(l-d)!}
        \frac{\Gamma(l-(\sigma+d)/2)}
             {\Gamma(l+(\sigma+d)/2+2)} .
 \end{split}                                                       \tag{LR7}
\]
At $x=1$ the boundary terms vanish since $\Re(\alpha+d+1)>0$, and at $x=-1$ the original polynomial has sufficient order. This computation works locally uniformly for complex $\sigma$ near $\beta$. The gamma quotient in the last line equals $l^{-\sigma-d-2}(1+o(1))$ there. Indeed for $a'=(\sigma+d)/2$ multiply that quotient by $l^{2a'+2}$ and use the beta integral to obtain
\[
 \frac1{\Gamma(2a'+2)}
       \int_0^l (1-t/l)^{l-a'-1}t^{2a'+1}\,dt\ \longrightarrow\ 1 .
\]
The convergence is locally uniform by exponential domination for large $l$, hence also for derivatives of the normalized expression on smaller disks by Cauchy's formula. Multiplying (LR7) by $2\pi$ times the normalization of $Y_{l,m}$ gives
\[
     l^{-\sigma-3/2}\big(K_d(\sigma)+o(1)\big),\qquad
 K_d(\sigma)=\sqrt{2\pi}(-1)^d 2^{\sigma+1}
               \frac{\Gamma((\sigma+d)/2+1)}{\Gamma((d-\sigma)/2)} .
\]
Thus the contribution of the sum of models in (LR6) has exactly the form (LR1) with
\[
               C_m=(-1)^M A_{M,m} K_d(\beta)\ne0 .
\]
The choice $d>\beta+2$ avoids any vanishing model factor when the radial order happens to be an integer.

For the remainder choose $0<\tau<\eta/(\beta+\eta+2)$ and $\rho_l=l^{-1+\tau}$. Use a smooth radial cutoff equal to one for $\rho\le\rho_l$ and zero beyond $2\rho_l$. On its support the integral against the normalized harmonic is bounded by
\[
          C l^{1/2}\rho_l^{\beta+\eta+2}=o(l^{-\beta-3/2})
\]
using the addition theorem. For the complementary cutoff apply $(-\Delta_{S^2})^j$ to the cut-off remainder times $e^{im\phi}$. Its $L^2$ norm is bounded by $C_j\rho_l^{-2j}$. Indeed the polar Laplacian on the fixed mode is $\partial_\rho^2+\cot\rho\,\partial_\rho-m^2/\sin^2\rho$, and each application costs at most $\rho^{-2}$ times bounded logarithmic derivatives near zero. The scaled cutoff has bounded derivatives in $\rho\partial_\rho$, and the remainder is smooth on the rest of the sphere. By integration by parts its coefficient is $O(l^{-2j\tau})$, which is $o(l^{-\beta-3/2})$ for a sufficiently large fixed $j$. This proves (LR1) with no averaging over $l$.

## 5. Extent of the test

A frequency-by-frequency consequence for a single fixed admissible design is that a superpolynomially small subsequence of the **whole degree norms** forces (T) under the stated analytic and connectedness assumptions. Equivalently as a sufficient search test, suppose there is an unbounded set of positive even orders and an unbounded set of positive odd orders such that for every fixed $m$ in those sets a sequence $l\to\infty$ has $|c_{l,m}|$ smaller than every inverse power of $l$. The sequences may depend on $m$. Then (T) holds, since the nonmatching asymptotic would apply to all sufficiently large fixed $m$ of at least one parity. Conversely (T) gives exponential decay for all fixed orders. A moving diagonal requires an additional uniform estimate, supplied for a particular choice in §7.

The same inference is not justified for an arbitrarily preselected single azimuthal order. A reflection may annul some of those orders and the nonzero $m$ in (LR1) is selected from the leading one-sided trace of the actual solution. The lower bound uses strict quadratic separation of the sphere, a smooth original wall for the local Dirichlet decomposition, and an analytic collar at the chosen transverse contact for the logarithmic and expansion arguments. The incoming plane and complete outgoing comparison enter through the actual core solution and the implication from vanishing trace to (T). This result does not prove that any design realizes (T), nor that fixed finite asymptotic data determine a pure incident wave.

## 6. A direct local check of the power, sign and spherical normalization

Take orthonormal coordinates $(s,t,n')$ with first face $n'=0,t<0$ and transverse angle $\theta=\arg(-t+i n')$ increasing from that ray. Let $1/2<\nu<1$ and the second face be at $\theta=\pi/\nu$. On this wedge
\[
             e^{is}\Im((-t+i n')^\nu)
\]
is an exact local Dirichlet Helmholtz solution, by transverse harmonicity and the longitudinal derivative. This local test imposes no incident or radiation data and is no candidate for (T). On the tangent sphere centered at $n'=a$ it has top profile $a^\nu\sin(\pi\nu)(\sin\phi)_+^\nu$. Its factor $e^{is}$ can be omitted for the leading fixed-order asymptotic because the change is $O(\rho^{\nu+1})$ with bounded fixed logarithmic radial derivatives, so the cutoff estimate after (LR7) applies. Those derivatives also follow directly since $|-t+i n'|\gtrsim \rho^2$ and its positive-order logarithmic derivatives before taking the power are $O(|-t+i n'|)$ as in §3.

For the transverse power alone use
\[
        -t+i n'=i a\big(1+Z\big),\qquad
                   Z=-\cos\rho+i\sin\rho\sin\phi .
\]
Since $|Z|\le1$ the binomial series for exponent $\nu>0$ converges absolutely and uniformly. Each $Z^l$ is the restriction of a homogeneous harmonic polynomial of degree $l$, as the complex coefficient vector of the linear form is null for the bilinear Euclidean form. Hence the degree-$l$ projection is exact. For $m\ge0$ the coefficient of $e^{im\phi}$ in $Z^l$ starts at $\rho^m$ with scalar $(-1)^{l-m}2^{-m}\binom lm$. Comparison with the leading coefficient of $P_l^m(\cos\rho)$, equal to $(-1)^m(l+m)!/(2^m m!(l-m)!)$, gives the normalized coefficient
\[
  (-1)^l\frac{l!}{(l+m)!\,N_{l,m}},\qquad
        N_{l,m}=\sqrt{\frac{(2l+1)(l-m)!}{4\pi(l+m)!}} .
\]
For $\bar Z^l$ one gains $(-1)^m$. Taking the imaginary part of the field by its difference with the conjugate therefore gives the coefficient
\[
 a^\nu\frac{e^{i\pi\nu/2}-(-1)^m e^{-i\pi\nu/2}}{2i}
          (-1)^l\binom\nu l\frac{l!}{(l+m)!\,N_{l,m}} .
\]
The last two factors together, including the sign, are asymptotic to $\sqrt{2\pi}\,l^{-\nu-3/2}/\Gamma(-\nu)$ by the gamma ratio. This agrees with $a^\nu\sin(\pi\nu)B_m K_m(\nu)$ as the leading constant after removing $l^{-\nu-3/2}$. Indeed $B_{m+2}/B_m=(m-\nu)/(m+\nu+2)$ and $K_{m+2}/K_m$ is its reciprocal. At the two base orders use
\[
 B_0=\frac{\Gamma((\nu+1)/2)}{2\sqrt\pi\,\Gamma((\nu+2)/2)},\qquad
 B_1=\frac{-i\,\Gamma((\nu+2)/2)}{2\sqrt\pi\,\Gamma((\nu+3)/2)}
\]
and gamma duplication and reflection. Here $K_0,K_1$ are the explicit gamma expressions evaluated algebraically. This separate calculation tests the potentially competing signs from the two tangent directions and confirms that no alternating factor in $l$ remains when the contact is chosen as north pole.

## 7. One predetermined harmonic test per degree

The fixed-$m$ assertion by itself would not imply a moving-order result. The following slow diagonal admits a separate uniform estimate. For all sufficiently large $l$, independently of every field coefficient, put
\[
      n_l=\lfloor\log\log l\rfloor,\qquad
      Z_l=\frac{Y_{l,n_l}+Y_{l,n_l+1}}{\sqrt2} .
\]
This is one unit spherical harmonic of degree $l$ in the coordinates of §1. In particular the azimuth reference direction and signs are prescribed by the wall chart there. If (T) fails then
\[
       \int_{S^2} f\,\overline{Z_l}\,d\omega
         =(C_*+o(1))\,l^{-\beta-3/2}(\log l)^M(\log\log l)^J,
                 \qquad C_*\ne0 ,                                    \tag{LR8}
\]
where $J$ is the top-profile polynomial degree in §4. Thus a superpolynomially small subsequence of these single prescribed projections already forces (T) for the fixed admissible design. Conversely (T) gives exponential decay of these projections. The test uses a degree-$l$ linear combination of two adjacent azimuthal orders.

**Uniform estimates for the two orders.** Take $m=n_l$ or $n_l+1$ and $d=m$. In (LR6) the model can be written
\[
                 \psi_\sigma(\rho)
            = [2\sin(\rho/2)]^\sigma \cos(\rho/2)^d.
\]
On a small fixed interval at zero, $|1-\cos(\rho/2)^d|\le C d \rho^2$. The coefficients $A_{p,m}$ are bounded independently of $m$ by the integrals of the absolute profiles. Thus the remainder estimate there holds with factor $C(1+d)$ and a possibly reduced fixed $\eta>0$. Its fixed logarithmic radial derivatives near zero grow at most polynomially in $d$ by the product rule and (LR5). Away from the pole the projected field is an average of rotations against a factor of modulus one and hence has uniform smooth bounds on closed subregions there. The model times $e^{im\phi}$ has derivatives of each fixed order $k$ bounded by $C_k^{d+1}(1+d)^k$ away from the north pole, by writing $(\sin\rho)^d e^{im\phi}$ as a power of the horizontal complex coordinate and using $2(1-\cos\rho)\ge c>0$. The same holds for the finite number of $\sigma$ derivatives needed. The polar Laplacian terms involving $m$ cost at most fixed additional powers of $1+d$. All these losses are $l^{o(1)}$ on the chosen diagonal. Hence, choosing $\tau$ strictly inside its range in §4 and $j$ large there, the remainder coefficient is still $O(l^{-\beta-3/2-\eta'})$ for some $\eta'>0$.

The normalized expression from (LR7) at these orders is exactly
\[
 l^{-\sigma-3/2} K_d(\sigma) E_{l,d}(\sigma), \quad
 E_{l,d}(\sigma)=
   \sqrt{\frac{2l+1}{2l}}\,
   \frac{\sqrt{(l+d)!/(l-d)!}}{l^d}\,
   l^{\sigma+d+2}\frac{\Gamma(l-(\sigma+d)/2)}{\Gamma(l+(\sigma+d)/2+2)} .
\]
On a fixed small complex disk about $\beta$, $E_{l,d}=1+o(1)$ uniformly, also with each fixed positive derivative tending to zero on a smaller disk. Indeed the factorial product after normalization is $1+O(d^2/l)$. For $d=2h+e$ with $e=0$ or $1$ first apply the fixed-parameter beta-integral estimate to $a'=(\sigma+e)/2$. The remaining normalized quotient is
\[
      \prod_{j=1}^h\frac{l^2}{(l-a'-j)(l+a'+1+j)}=1+O((1+d)^2/l).
\]
This proves the holomorphic assertion and its derivative version by Cauchy's formula. Also $K_d(\sigma)$ and its finitely many needed derivatives grow only polynomially in $d$ on smaller disks, by the recurrence
\[
               K_{d+2}(\sigma)=\frac{d+\sigma+2}{d-\sigma}K_d(\sigma)
\]
started above $\beta+2$. Consequently (LR6)–(LR7) give, for each of the two orders,
\[
 l^{\beta+3/2}(\log l)^{-M}c_{l,m}
     =(-1)^M\mathcal P(im)B_m K_m(\beta)(1+o(1))+o(1).
\]
Indeed terms with fewer than $M$ differentiations of $l^{-\sigma}$ cost at most $C(1+d)^C/\log l=o(1)$ after normalization, and the remainder has a power improvement. The estimate includes the case where the displayed top term is zero.

**No cancellation in the prescribed combination.** By the recurrences in §4 and above, $B_m K_m(\beta)$ is constant on each parity of positive $m$ beyond $\beta+2$. Denote the constants by $D_0,D_1$ for even and odd $m$. The reflection $\phi\mapsto\pi-\phi$ in the integral for $B_m$ shows $D_0$ is real and $D_1$ purely imaginary. At least one is nonzero by the recurrence for $B_m$ and the positive gamma arguments at large $m$. Thus $D_0+D_1\ne0$. If $\mathcal P$ has leading coefficient $p_J$, then for both orders
\[
              \mathcal P(im)=(p_J i^J+o(1))(\log\log l)^J .
\]
Their sum divided by $\sqrt2$ has the claimed nonzero constant $C_*=(-1)^M p_J i^J(D_0+D_1)/\sqrt2$. This proves (LR8). The fixed azimuth convention matters for the relative phase. No assertion for arbitrary moving orders or arbitrary relative phases follows.
