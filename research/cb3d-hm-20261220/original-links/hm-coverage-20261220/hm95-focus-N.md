# Arbitrary finite rim order. A radial Herglotz reference and all low shape rows

Native HM author proof for the finite-order input to the focusing construction. It uses the mixed inverse of [oblique-edge.md](oblique-edge.md) §1, and the straight-strip estimates and away-from-vertex analyticity in [hm95-radial.md](hm95-radial.md), abbreviated R. The incoming field in this proof is an auxiliary entire three-dimensional field. The proof gives neither its realization by remote scatterers nor the infinite-dimensional shape iteration.

## 1. Result and coefficient convention

Use the unit disk in $u=(y,z)$, $\rho=|u|$, $\ell=\arg(z+iy)$. The real smooth radial graph satisfies $f(\rho)=(\rho^2-1)/2$ for $1-\eta<\rho<1$. In the lower subgraph use zero Dirichlet data on the disk graph and zero Neumann data on the exterior plane. The scattered field is outgoing after even extension at the free end. Put
$$
       \alpha=3\pi/4,\qquad \lambda_j=(2j+1)2/3,\qquad
       \phi_j=(2/\alpha)^{1/2}\cos(\lambda_j\theta).
$$
Take any integer $N>2$ with $p=\lambda_N\notin\mathbb Z$. Write $\delta=p-2$. For the real shape ranks assume $k>0$ and $k^2+1/4\notin\mathbb Q$. This is a choice of dimensionless radius for a prescribed physical frequency.

Use the straight coordinates in the normalization of [guide-primal.md](../hm-20261220/guide-primal.md). In terms of the positive parabolic coordinates
$$
 P=\sqrt{\sqrt{\rho^2+x^2}-x},\quad
 Q=\sqrt{\sqrt{\rho^2+x^2}+x},\quad
 S=P+Q-2=r\cos\theta,\qquad T=P-Q=r\sin\theta ,
                                                               \tag{N1}
$$
the open meridian sector is $0<\theta<\alpha$. This $r$ is $\sqrt2$ times the radius of R and equals $\sqrt2(1-\rho)$ on the parabolic wall. For the conjugated field $\widehat U=\sqrt\rho\,U$ the free coefficient $C_j$ multiplies $r^{\lambda_j}\phi_j$, after subtraction of the prescribed corrections of lower powers. Section 2 fixes the normalization at every resonance. All assertions also hold under an invertible real lower triangular change of these coefficient coordinates, assigning the coordinates of the same reference field accordingly.

Let $F$ be the real analytic local solution at $s=1$ of
$$
              F''(s)+s^{-1}F'(s)+k^2s^2 F(s)=0,\qquad
                          F(1)=0,\quad F'(1)=1,
$$
and take the local physical model
$$
               U_{\rm mod}=4\sqrt{2/\alpha}\,F(P)F(Q).           \tag{N2}
$$
Write $c_j$ for the free coefficients of $\sqrt{\rho}\,U_{\rm mod}$ in (N1).

**Theorem.**

1. For any nonempty open interval $I$ compactly inside $(0,1)$ one can choose a smooth complex density $a$ even in its scalar argument and compactly supported in $I\cup(-I)$, so that the mixed total for
$$
               P_a(X)=\int_{S^2}a(\omega_x)e^{ik\omega\cdot X}\,d\omega
                                                               \tag{N3}
$$
has
$$
                C_j=c_j\quad(0\le j<N),\qquad C_N=i .           \tag{N4}
$$
In fact arbitrary complex values of all these $N+1$ coefficients are possible at every positive $k$. The incidence is axial about the $x$ axis and invariant under $x\mapsto-x$ and $y\mapsto-y$. Its density vanishes in neighborhoods of both poles and of the mirror.
2. The model satisfies $c_0=0,\ c_1=1$ and $c_j=0$ for every nonintegral $\lambda_j$, in particular $c_N=0$. In (N4) the whole expansion below $p$ agrees with that of the real model, including the particular corrections at integer orders. On the actual sector one has
$$
     \sqrt{\rho}\,(U-U_{\rm mod})
          =i r^p\phi_N+E_{p+1/6},                              \tag{N5}
$$
where $E_b$ denotes a remainder in $r^b H^2(d\log r\,d\theta)$ after cutoff at the left strip end. The local model vanishes on both exact parabolic sheets and is even on the mirror. No vanishing on the second sheet is asserted for the full mixed solution.
3. Fix the illumination in (N3) achieving (N4). At this radial graph, in **every** real azimuthal harmonic $b_m=1$ for $m=0$, or $\cos(m\ell),\sin(m\ell)$ for $m>0$, the real derivative in vertical velocities $h(\rho)b_m(\ell)$ of the $N$ complex coefficients with $j<N$ in the corresponding harmonic is onto $\mathbb C^N$. The smooth real functions $h$ can be supported compactly in any nonempty open subinterval of the parabolic collar. This gives real rank $2N$ per real harmonic. Holding the lower coefficients exactly fixed requires all these rows, including the integer ones.

## 2. Finite power-logarithm expansions

In azimuth $m$ multiply the meridian field by $\sqrt\rho$, put $t=\log r$, and use the operator
$$
 \begin{split}
    \mathcal L + r^2 V_m,\qquad
    \mathcal L&=\partial_t^2+\partial_\theta^2,\\
    V_m&=\frac{P^2+Q^2}{2}
           \left(k^2+\frac{1/4-m^2}{P^2 Q^2}\right),
     \qquad v_m=V_m(0,0)=k^2+1/4-m^2 .
 \end{split}                                                     \tag{N6}
$$
Here $V_m(0,0)$ uses $(S,T)$. Formula (N6) follows from the meridian metric $(P^2+Q^2)(dP^2+dQ^2)$ and removal of $\rho^{-1}\partial_\rho$ by the conjugation, as in (R3). The angular endpoints are Neumann at zero and Dirichlet at $\alpha$. On the graph put $d=((P^2+Q^2)/2)^{1/2}$ and $J_f=(1+f_\rho^2)^{1/2}$. The vertical derivative of a zero-trace field is $r^{-1}\partial_\theta\widehat U/(d\sqrt\rho\,J_f)$ there. The corresponding tube Wronskian has no remaining geometric factor, since its two conjugation factors cancel the cylindrical Jacobian and the normal metric cancels the transverse surface scale.

Expand $V_m=\sum_{d'\ge0} r^{d'} V_{m,d'}(\theta)$ locally, with $V_{m,0}=v_m$. For either exponent $q=\pm\lambda_j$ write
$$
        S_{q,M}=r^q\sum_{n=0}^M r^n P_{q,n}(t,\theta),\qquad
                          P_{q,0}=\phi_j .
$$
The index $m$ is understood. Each $P_{q,n}$ is polynomial in $t$ with smooth angular coefficients. Use the same endpoints for each polynomial and choose
$$
  \left(\partial_\theta^2+(q+n+\partial_t)^2\right)P_{q,n}
      =-\sum_{d'+l=n-2}V_{m,d'}P_{q,l}              \quad(n\ge1) . \tag{N7}
$$
An empty sum is zero. On the orthogonal complement of the kernel of $\partial_\theta^2+(q+n)^2$, determine the polynomial coefficients from highest degree downward by angular inversion. The inverse exists there by the one-dimensional mixed spectrum. On a resonant mode $\phi_s$ the equation is $(2(q+n)\partial_t+\partial_t^2)P=R(t)$ for its scalar coefficient. Here $q+n\ne0$ because the angular problem has no zero frequency. Solve on polynomials by determining $P'$ from the highest degree downward, then integrating with **zero constant term**. This fixes the free coefficient convention for both positive and negative profiles. In particular all corrections are real and do not depend on the truncation length after their own order. Substitution gives
$$
          (\mathcal L+r^2 V_m)S_{q,M}
              =O\big(r^{q+M+1}(1+|t|)^D\big)                    \tag{N8}
$$
for a finite $D$ depending on the profile. The bound holds through any fixed strip derivative by the analytic potential and the finite recurrence.

For future use, there is no degree-one correction, and
$$
                 P_{q,2}=a_m(q)\phi_j,\qquad
                 a_m(q)=-\frac{v_m}{4(q+1)} .                   \tag{N9}
$$
Indeed the degree-two load is $-v_m\phi_j$, and $(q+2)^2-q^2=4(q+1)\ne0$. No other angular mode is forced. The allowed signed exponents are all odd multiples of $2/3$, so their differences are multiples of $4/3$. The first possible nonzero integral difference is four. In particular no lower logarithm can enter (N9).

Put $B=p+1/6$ and $M_l^+=\lfloor B-\lambda_l\rfloor$ for $0\le l\le N$. A local finite-energy solution in any fixed mode has the expansion
$$
                  \widehat U_m=\sum_{l=0}^N C_{l,m}
                      S_{\lambda_l,M_l^+}+E_B .                  \tag{N10}
$$
The notation $C_l$ refers to the radial case. The coefficients are bounded linear maps on the homogeneous local solutions in energy norm for a fixed corner patch. To check these assertions, cutoff in $t$ and use the strip estimate of R §3. Explicitly the initial energy gives $E_0$ by the angular Poincaré bound and inversion of the strip Laplacian. If a remainder is in $E_a$ and its flat strip load is $e^{bt}L^2$ with $0\le a<b$ off the angular spectrum, inversion at $b$ uses the multipliers $((b+i\xi)^2-\lambda_l^2)^{-1}$. They are bounded by $C_b/(1+\xi^2+\lambda_l^2)$. The difference of that solution from the cutoff field consists of the homogeneous powers with $a<\lambda_l<b$ by the weights at the two strip ends. Their coefficients are bounded by comparison on a fixed finite strip. This is the weight shift used below.

Begin at $a=0$ and shift successively to the midpoints between $\lambda_j,\lambda_{j+1}$ for $j<N$, then to $B$. Each step gains strictly less than two powers, and extracts one coefficient. At each extraction subtract the **entire** corresponding profile in (N10) with a cutoff, since the next correction has degree at least two and so the shifted weight is preserved. The new flat strip load is the potential term of the new remainder plus previously subtracted profile residuals and harmless cutoff terms. By (N8) all those residuals are in $e^{Bt}L^2$ because $\lambda_l+M_l^++1>B$. This proves (N10) inductively, including its norm bounds. Distinct leading powers at each step also prove uniqueness. The same proof with higher $B$ gives expansions to any prescribed finite order for a fixed mode.

## 3. A real model for the complete low expansion

Set $G(s)=\sqrt{s}\,F(s)$. Direct differentiation gives
$$
           G''+\left(k^2s^2+\frac{1}{4s^2}\right)G=0 .
$$
The conjugate of (N2) is $4\sqrt{2/\alpha}\,G(P)G(Q)$. The preceding equation in each variable proves (N6) for $m=0$, since $2(\partial_S^2+\partial_T^2)=\partial_P^2+\partial_Q^2$. The product vanishes at $P=1$ and $Q=1$ and is symmetric under interchange of $P,Q$. The physical model is therefore even across the mirror and has the two claimed zero sheets. It is analytic in a neighborhood of the rim. Since $G(1)=0$, $G'(1)=1$ and
$$
                 (P-1)(Q-1)=(S^2-T^2)/4 ,
$$
the conjugated model starts with $r^2\phi_1$. Its expansion (N10) therefore has $c_0=0$ and $c_1=1$. All nonintegral free coefficients vanish. To see this, compare (N10) to the finite Taylor expansion of the model past the requested weight. In order of increasing exponents the coefficient polynomials in $t$ in the difference must vanish, by the $L^2$ bounds on the unit strips $T<t<T+1$ as $T\to-\infty$. A first nonzero nonintegral free exponent could have no contribution from earlier integral exponents, by (N7), and so is impossible. The same comparison takes account of possible logarithms at integer resonances. In particular it is unnecessary to assume every higher integral free coefficient is zero.

Consequently (N4) implies (N5) by (N10) with $M_N^+=0$. For this radial total the $E_B$ in (N5) obeys pointwise $O(r^B)$ bounds through any fixed number of strip derivatives. On a translated unit strip use the equation with a slightly larger strip, the uniform smooth bounds on $r^2V_0$ and the explicit load from $i r^p\phi_N$, which has exponent $p+2>B$. Tangential $t$ differences preserve both angular conditions. Taking them successively with cutoff energy estimates, then recovering $\partial_\theta^2$ by the equation and applying Sobolev embedding gives the bounds as in [hm95-focus.md](hm95-focus.md) §2. Thus physical derivatives of the error to order $l$ cost at most $r^{-l}$. The nonzero $r^p$ term along $\theta=0$ excludes smoothness of order $\lfloor p\rfloor+1$ at the rim, while all derivatives of order at most $\lfloor p\rfloor$ extend continuously. The choice deliberately retains a higher noninteger term.

## 4. Outgoing singular tests of arbitrary finite order

For $j\le N$ and any fixed real azimuthal harmonic $b_m$, construct $Z_{j,m}(x,\rho)b_m(\ell)$ by taking the meridian factor
$$
              \rho^{-1/2}\chi(r)S_{-\lambda_j,M_j^-},
                       \qquad M_j^-=\max(2,\lfloor\lambda_j\rfloor)
                                                               \tag{N11}
$$
and adding an outgoing energy correction. The real cutoff $\chi$ is one near zero, zero outside the straight patch. To justify the correction, the strip residual in (N8) has exponent
$\tau=-\lambda_j+M_j^-+1>0$ up to a polynomial in $t$. The physical Helmholtz residual $H$ **away** from the edge has two fewer powers of $r$ and smooth nonsingular metric factors. Thus $r H\in L^2$ in the physical measure comparable to $r\,dr\,d\theta\,d\ell$. For graph-zero energy tests $v$ one has the local bound $\|v/r\|_2\le C\|\nabla v\|_2$ by angular Poincaré, with norms on the same small sector tube. This makes the volume residual a bounded energy functional. Solve for the negative residual by the outgoing mixed inverse, as in R §4. The correction has precisely the same azimuthal dependence by uniqueness and separation. The field satisfies the homogeneous equation off the rim and both zero conditions there. No Helmholtz distribution through the negative singular power has been used.

The conjugated correction is in $E_0$, as the extra strip load belongs to $L^2$. For $j=1$, $\tau=1$, so the shift to any weight $0<\beta<1/3$ gives $E_\beta$. For $j=0$, $\tau=7/3$, so the shift to $3/2$ gives a multiple of $r^{\lambda_0}\phi_0$ and $E_{3/2}$. The imaginary part of every meridian test is a homogeneous local energy solution since the cutoff profiles are real.

For any local mixed energy solution $Y b_m$ the scalar Wronskian obeys
$$
 \begin{split}
  \int_0^\alpha\big(\widehat Z_{j,m}\partial_t\widehat Y
                  -\widehat Y\partial_t\widehat Z_{j,m}\big)d\theta
       &=\sum_{l=0}^j T^{(m)}_{jl} C_{l,m}(Y),\\
                T^{(m)}_{jj}&=2\lambda_j .
 \end{split}                                                     \tag{N12}
$$
The matrix is real lower triangular. Indeed this integral is constant in $t$ by the shared equation (N6) and endpoint conditions. Substitute (N10) and (N11), then average over $T<t<T+1$ as $T\to-\infty$. Terms involving remainders vanish since $B>\lambda_j$ and the correction and its strip derivative pair with strictly positive powers in $\widehat Y$. The finite products have exponents
$$
                       \lambda_l-\lambda_j+n+n'
$$
with nonnegative integers $n,n'$, and polynomial factors in $t$. After angular integration, all strictly negative exponential orders and all divergent logarithms at order zero must cancel by constancy. In detail, the averaging map on each polynomial factor at fixed exponent $s$ is $P(T)\mapsto\int_0^1 e^{sv}P(T+v)\,dv$. It preserves degree, with nonzero leading multiplier. Successive comparison from the lowest exponent proves the cancellation before averaging too. Thus it suffices to take the constant coefficient at exponent zero. Only $l\le j$ with integral $\lambda_j-\lambda_l$ can contribute. At $l=j$ only the principal pair enters, giving $2\lambda_j\|\phi_j\|_2^2=2\lambda_j$. Every coefficient found this way is real since the finite profiles are real. This proves (N12) including at resonances. In particular each initial square block is invertible.

## 5. Exact assignment by smooth Herglotz illumination

Take $m=0$ in (N11)–(N12) and denote the FF4 far field of the free even end of $Z_{j,0}$ by $F_j$, so its outgoing term is $e^{ik|X|}F_j(X/|X|)/(4\pi |X|)$. It is real analytic on the sphere by the Fourier representation for the compact Helmholtz residual of a cutoff of that end. It is axial and mirror even. The restrictions of $F_j$ to any open latitude pair in (N3) are complex linearly independent. A dependence would hold globally by analyticity, and then the outgoing combination would vanish at the free end by Rellich uniqueness and throughout the connected lower fluid by continuation. This contradicts the most negative principal exponent with nonzero coefficient, which cannot be canceled by any correction or by a less singular test.

Apply the bilinear Green identity with boundary integrand $U\partial_\nu Z_{j,0}-Z_{j,0}\partial_\nu U$, removing a small rim tube. The graph and plane contribute zero. On a large hemisphere the two outgoing parts have zero pairing. The incident pairing is $-\tfrac12\int_{S^2} a(\omega_x) F_j(-\omega)\,d\omega$, by evenness and the free Green representation of the far field, equivalently (E6) of [oblique-edge.md](oblique-edge.md) integrated over directions. On the inner tube the normal is negative radial and the geometric factors cancel as in §2. Hence (N12) yields
$$
       \int_{S^2} a(\omega_x) F_j(-\omega)\,d\omega
                     =4\pi\sum_{l=0}^j T^{(0)}_{jl} C_l .      \tag{N13}
$$
Choose a smooth nonnegative even $\psi(\omega_x)$ supported compactly inside $I\cup(-I)$, positive on a nonempty open band pair. For $f_j(\omega)=F_j(-\omega)$ the matrix $\int_{S^2}\psi f_j\overline{f_l}\,d\omega$ is positive definite by independence there. Solve its finite system with the prescribed right side of (N13), obtaining coefficients $d_l$. Then $a=\psi\sum_l d_l\overline{f_l}$ is a smooth even function of $\omega_x$ alone with the stated support, and (N12)–(N13) give the desired coefficients. This proves parts 1 and 2.

## 6. All low real shape rows in every azimuth

Let $B_m=\int_0^{2\pi} b_m(\ell)^2\,d\ell$. In a finite smooth family of height displacements with compact support inside the parabolic collar, use a vertical pullback supported away from the rim and the spherical end. The mixed form on a truncation is analytic in the small real parameters by the matrix inverse and Jacobian formulas. The forcing at the spherical end is fixed. The inverse at zero therefore gives analytic dependence into local energy by the convergent operator series. A smaller corner neighborhood is unchanged so projected coefficients there are analytic by (N10). Subtracting the transport term from the material derivative gives the Eulerian derivative $Y b_m$ in a direction $h(\rho)b_m(\ell)$. It is outgoing, with graph value $-h b_m U_x|_f$ and zero plane Neumann data. It has this exact real azimuthal harmonic by uniqueness at the radial base geometry. These are the pullback and projection of R §5 with the fixed incidence (N3).

The Green identity as in (R9), using (N12), gives
$$
    B_m\sum_{l=0}^j T^{(m)}_{jl} D C_{l,m}[h b_m]
       =\int_D h b_m^2 J_f^2\,U_x|_f (Z_{j,m})_x|_f\,du .
                                                               \tag{N14}
$$
The right side uses the meridian derivative of the test, since its harmonic has already been included in $b_m^2$. Indeed the two outgoing fields pair to zero at infinity and the graph term in the Green identity is the negative of the displayed integral, from its normal factor $J_f$ and its surface factor $J_f$. The inner term is (N12) multiplied by $B_m$.

If the stated real rank failed on a prescribed open subinterval, the real invertible block of (N14) for $0\le j<N$ would give complex $\gamma_j$, not all zero, with
$$
                 \Im(U_x|_f\, Z_x|_f)=0,\qquad
                    Z=\sum_{j=0}^{N-1}\gamma_j Z_{j,m}.         \tag{N15}
$$
Indeed every real linear functional on $\mathbb C^N$ is the imaginary part of a complex linear one. Test arbitrary real $h$, then use the real analyticity on the connected open parabolic collar to continue the identity toward the vertex. That analyticity follows from the tangential analytic pullback proof in R §6 applied away from the vertex to (N6). Removing the real geometric factors, (N15) holds for the flat normal derivatives $r^{-1}\partial_\theta$ of the conjugated fields as well.

For clarity, each nonzero real or imaginary part $W$ of $U$ or $Z$, with azimuthal order $m'=0$ or $m$, has a first signed exponent $s$ and the flat derivative expansion
$$
 r^{-1}\partial_\theta\widehat W(r,\alpha)
       =A r^{s-1}\left(1+D r^{4/3}+a_{m'}(s)r^2+
                              r^{2+\beta}L(t)\right).
                                                               \tag{N16}
$$
Here $A\ne0$, $A,D$ are real, $L\in L^2(dt)$ near $-\infty$ and $\beta>0$ may be decreased. For a homogeneous local energy solution this follows by (N9)–(N10) taken past $s+2$, the trace bound on $E_b$, and $\phi_l'(\alpha)\ne0$. The possibility that every free coefficient vanishes is excluded by R §3. Briefly, (N10) at arbitrarily high weights in that case permits the strip estimate for a left cutoff $\chi$ at midpoints $b=(\lambda_j+\lambda_{j+1})/2\to\infty$. The symbol gives
$$
     c b\|e^{-bt}\chi\widehat W\|_2
        \le C\|e^{-bt}\chi\widehat W\|_2+C_W e^{-b t_0}
$$
if $\chi=1$ below $t_0$ and vanishes above $t_0+1$, by the bounded potential and the compact transition. Absorption forces zero below $t_0-1$ and then everywhere locally.

In a real projection of the singular combination retain its most negative term with nonzero projected coefficient. Every more singular profile absent from that projection contributes only through a homogeneous energy solution because its cutoff is real. At $s=-\lambda_j$ with $j\ge2$ the $E_0$ correction is already above $s+2+\beta$. At $j=1$ use $E_\beta$, and at $j=0$ use the $r^{2/3}$ term and $E_{3/2}$ in §4, taking $\beta<1/6$. All less singular terms entering through relative degree two are accounted for by the free gap $4/3$ and (N9). No other signed gap below or equal to two is possible, and no degree-one correction occurs. If no negative power remains the homogeneous energy argument applies directly. This proves (N16) in all cases.

By (N5), $\Re U$ and $\Im U$ start at $2$ and $p=2+\delta$. Let $q=-\lambda_j$ be the leading exponent of $Z$, with $j$ the largest index with $\gamma_j\ne0$. Then (N15) forces this coefficient to be real, since the leading real pressure of $U$ is nonzero. The meridian $\Im Z$ cannot vanish identically near the corner. Otherwise the outgoing solution $Z b_m$ would be real throughout the connected fluid by continuation, and zero by its outgoing even end and Rellich uniqueness. This contradicts its leading singularity. The leading-order balance of the two products in (N15) therefore forces $\Im Z$ to start at $q+\delta$. Their nonzero leading coefficients are opposite.

Compare the next relative orders of these two products using (N16), first $4/3$ and then two. After factoring the common leading power, each comparison is valid in $L^1$ on unit strip intervals tending to $-\infty$, dividing by the power in question. No product of lower positive orders contributes to order two. Thus
$$
       a_0(2+\delta)-a_0(2)=a_m(q+\delta)-a_m(q),
       \qquad
       \frac{v_m}{v_0}=\frac{(1+q)(1+q+\delta)}{3(3+\delta)}.
                                                               \tag{N17}
$$
All denominators are nonzero as $-1$ is not an allowed exponent. For $m>0$ the left ratio is $1-m^2/(k^2+1/4)$, irrational by hypothesis, whereas the right ratio is rational. For $m=0$ the second equality requires $q=2$ or $q=-4-\delta=-2-p$, both impossible since $-p<q<0$. This proves the real rank for every harmonic.

To choose explicit finite shape spaces, separate real and imaginary parts of the $N$ functionals and use (N14). Their vectors of point values span $\mathbb R^{2N}$ on the prescribed interval, or there would be an annihilator as in (N15). Choose $2N$ points with independent columns and approximate each point mass by a smooth real bump supported in that interval. The determinant remains nonzero for sufficiently narrow bumps. The cosine and sine harmonics decouple by orthogonality. Any finite collection is handled simultaneously by this construction.

The result provides a finite-order reference and real ranks. It does not estimate the infinite collection of inverses uniformly in $m$. The auxiliary incidence depends generally on $x$ and its vertical derivative cannot be discarded to infer an outgoing pole of the isolated graph. Physical use for one prescribed tangent plane requires separate arguments for the far illumination and the whole mixed geometry.


## 7. Optional extension to all positive frequencies

The companion [hm95-helical.md](hm95-helical.md) §5 derives the cubic trace expansion (H11)–(H12) for every signed exponent in the present normalization, including $s=-2$. It removes the irrationality hypothesis here as well. Continue (N17) for $m>0$. Set $D_U=3(3+\delta)$ and $D_Z=(1+q)(1+q+\delta)$. Since $j<N$, $q+\delta\ge-2/3$. When $q\ne-2$, comparison at relative order three gives $w_0/D_U=w_m/D_Z$, where $w_m=k^2-1/4+m^2$. Adding $v_0/D_U=v_m/D_Z$ forces $D_U=D_Z$ since $k>0$. The radial contradiction of (N17) applies again.

When $q=-2$, equation (N17) with $m>0$ implies $k^2+1/4$ is rational. Thus all $w_n$ are rational and $w_m>0$. After removal of $1/(4\sqrt2)$ the necessary cubic comparison is
$$
     w_0\left(\frac1{3+\delta}-\frac13\right)
        =w_m\left(\frac1{1+q+\delta}-(\alpha-1)\right),
$$
which is impossible by irrationality of $\alpha=3\pi/4$. Consequently the finite real ranks in this note hold for every $k>0$.
