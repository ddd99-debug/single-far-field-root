# HM95. Radial control of three complex corner coefficients and real rank in every azimuth

Native author argument for the auxiliary primitive test (O4). Here the incident field is the radial planar Bessel solution. It is an intermediate datum for a continuation problem. No step identifies this incident field with a prescribed plane.

## 1. Statement

Use the subgraph geometry of [oblique-edge.md](oblique-edge.md), with unit disk $D$, radial smooth $f$ on $\bar D$ and, for a fixed $\eta>0$,
$$
       f(\rho)=(\rho^2-1)/2\qquad(1-\eta<\rho<1),\qquad
                  \rho=|u|,\quad X=(x,u).
                                                               \tag{R1}
$$
As there, take the mixed total $U=J_0(k\rho)+W$, zero Dirichlet on the graph, zero Neumann on the rest of the plane, with $W$ outgoing at the even spherical end. Take real $k>0$. The solution is unique and radial by the mixed inverse in §1 there. Near the rim write
$$
    \alpha=3\pi/4,\qquad
    \lambda_j=(2j+1)2/3,\qquad
    \phi_j(\theta)=(2/\alpha)^{1/2}\cos(\lambda_j\theta).
$$
Here $\theta$ denotes the angle in a transverse **meridian**. The azimuth in $u$ is $\varphi$. The coefficients $C_j$ for $j=0,1,2$ of $U$ are defined by (R5) below in exact straight coordinates with leading powers $2/3,2,10/3$.

**Theorem.**

1. On real radial smooth height velocities compactly supported in the inner collar of (R1), the derivative of $(C_0,C_1,C_2)$ has real rank six. This holds for any $k>0$ and does not require $C_0=0$.
2. Suppose $C_0=0$ and $5.5<k<5.6$. For every integer azimuthal order $m\ge0$ the derivative of the first corner coefficient in that order at this radial graph has real rank two on real velocities of the form $h(\rho)b_m(\varphi)$, where $b_0=1$ or $b_m=\cos(m\varphi),\sin(m\varphi)$ for $m>0$. This is the rank of the corresponding (E12) row with incidence $J_0(k\rho)$, equivalently with the uniform average of tangent planes. The two real azimuthal harmonics do not mix. The assertion holds for any thinner collar and even with the radial variable of the velocities restricted to any open subinterval of (R1).
3. There exist smooth radial real-pole graphs of this type near $k=j_{02}$ with
$$
              C_0=0,\qquad C_1\ne0,\qquad
                          \Im(\overline{C_1}C_2)\ne0 .           \tag{R2}
$$
In particular their outgoing primitive trace is exactly $J_0(k\rho)$ after normalization. They have all the real ranks in part 2. The existence input for the first real radial pole is the radial special case of [guide-pole](../hm-20261220/guide-pole.md) and [step](../hm-rooms-20261220/rooms-oblique-step.md), with the [disk coupling](hm95-disk.md). The rank and adjustment arguments below are local to the collar apart from the outgoing condition.

There is no claim of a uniform inverse bound as $m$ increases. A nonzero $10/3$ term is permitted and explicitly retained. These are statements about the mixed graph problem.

## 2. Exact meridian coordinates

Set
$$
 P=\sqrt{\sqrt{\rho^2+x^2}-x},\qquad
 Q=\sqrt{\sqrt{\rho^2+x^2}+x},\qquad
 S=(P+Q-2)/\sqrt2,\qquad T=(P-Q)/\sqrt2 .
$$
Then $\rho=PQ$, $x=(Q^2-P^2)/2$ and
$$
 d\rho^2+dx^2=(P^2+Q^2)(dS^2+dT^2).
$$
Use $S=r\cos\theta,\ T=r\sin\theta$. The exterior plane is $P=Q>1$ at $\theta=0$. The graph in (R1) is $P=1,Q<1$ at $\theta=\alpha$. The fluid lies in $0<\theta<\alpha$ locally. For a field $Y(x,\rho)b_m(\varphi)$ put $\widehat Y=\sqrt\rho\,Y$. In the strip of the collar the meridian equation and faces are
$$
 \begin{split}
     (\partial_S^2+\partial_T^2+V_m)\widehat Y&=0,\\
     V_m&=(P^2+Q^2)\left(k^2+\frac{1/4-m^2}{P^2Q^2}\right),\\
   \partial_\theta\widehat Y(r,0)&=0,\qquad
                    \widehat Y(r,\alpha)=0 .
 \end{split}                                                     \tag{R3}
$$
Indeed conjugation removes the $\rho^{-1}\partial_\rho$ term and leaves $(1/4-m^2)/\rho^2$. Conformality in two transverse dimensions supplies the factor $P^2+Q^2$. On the plane $\rho_T=0$, so conjugation preserves Neumann data. In particular the potential is real analytic near this vertex, and
$$
                     v_m=V_m(0,0)=2(k^2+1/4-m^2).
$$
On the graph, with $J_f=(1+f_\rho^2)^{1/2}$, the vertical pressure of a zero-trace field satisfies
$$
       Y_x|_f=\frac{1}{J_f\sqrt\rho\sqrt{P^2+Q^2}}\,
                      r^{-1}\partial_\theta\widehat Y(r,\alpha).
                                                               \tag{R4}
$$
This follows by using the outward normal on both sides of the coordinate change. All prefactors outside the flat normal derivative are real and nonvanishing.

## 3. Controlled expansions and nonflatness

Write $t=\log r$. On the left end of the strip $(t,\theta)$ write $E_a$ for a function which, after a smooth cutoff equal to one for sufficiently negative $t$ and zero for sufficiently positive $t$, is $e^{at}$ times an $H^2$ function of the strip. Different occurrences can denote different remainders. In particular the angular derivative at $\alpha$ is $e^{at}$ times an $L^2(dt)$ remainder by the trace inequality. Use
$$
              \sigma_0=4/3,\qquad a_m(p)=-\frac{v_m}{4(p+1)} .
$$
Every finite-energy solution of (R3) has the expansion
$$
 \begin{split}
   \widehat Y={}&C_0 r^{\lambda_0}\phi_0
                    (1+a_m(\lambda_0)r^2)
                +C_1r^{\lambda_1}\phi_1
                +C_2r^{\lambda_2}\phi_2+E_{7/2}.
 \end{split}                                                      \tag{R5}
$$
The coefficients are bounded linear maps of the homogeneous local solution in its energy norm on a fixed corner patch. For a nonzero real solution there is always a first exponent $p=\lambda_n$ with a nonzero real coefficient. The expansion starting at that exponent is, for some $\beta>0$,
$$
 \widehat Y=A r^p\phi_n(1+a_m(p)r^2)
               +B r^{p+\sigma_0}\phi_{n+1}+E_{p+2+\beta},
              \qquad A\ne0 .                                     \tag{R6}
$$
Here and below nonzero means nonzero in the corner neighborhood. One can decrease $\beta$ to be less than $1/3$.

Here is a strip proof. Put $\mathcal L=\partial_t^2+\partial_\theta^2$. The equation is
$$
             \mathcal L\widehat Y=-e^{2t}V_m\widehat Y.
$$
With a radial cutoff, finite transverse energy gives unweighted $H^1$ on the strip by the angular Dirichlet endpoint and conformal invariance of the gradient integral in two dimensions. The cutoff load is in $L^2$, including the terms on its compact transition. The inverse of $e^{-bt}\mathcal L e^{bt}$ on the whole strip, with the angular conditions of (R3), is given in Fourier and angular variables by
$$
                  ((b+i\xi)^2-\lambda_l^2)^{-1}.
$$
For fixed $b$ outside $\{\pm\lambda_l\}$ it maps $L^2$ to $H^2$ by comparison of the denominator modulus with $1+\xi^2+\lambda_l^2$. This includes $b=0$ and proves the initial $E_0$ bound. The unweighted inverse agrees with the cutoff field by the absence of a whole-strip $H^1$ kernel.

More generally let a cutoff field have $E_a$ regularity at the left end, and let its $\mathcal L$ load there belong to $e^{bt}L^2$, with $0\le a<b$ both off the angular spectrum. Solve with weight $b$ on the entire strip. The difference in each angular mode is a combination of $e^{\pm\lambda_l t}$. The negative powers and powers below $a$ are excluded by the condition at $-\infty$, and powers above $b$ by the weight at $+\infty$ since the cutoff field vanishes there. This leaves just the finite set of positive homogeneous terms with $a<\lambda_l<b$ and a remainder $E_b$. Their coefficients are bounded by comparison on a fixed finite strip and the inverse bound. This proof applies after subtracting already extracted terms with their own cutoffs.

Starting with $E_0$, one can first raise the weight to $3/2$ and extract the $\lambda_0$ term. A pure leading term $A r^p\phi$ with angular frequency $|p|$ has potential load $-A v_m r^{p+2}\phi$ in the strip equation. Its degree-two relative correction is exactly $A a_m(p) r^{p+2}\phi$, since $(p+2)^2-p^2=4(p+1)$. Subtract this as well for the $\lambda_0$ term. The load of the remainder now belongs to $e^{(7/2)t}L^2$ since $3/2+2=7/2$ and $\lambda_0+3>7/2$. Raising the weight to $7/2$ yields (R5).

In general, as long as no nonzero coefficient occurs, increase the weight in steps strictly below two avoiding the spectrum, for example using the midpoints between successive positive exponents after a first weight below $\lambda_0$. At the first nonzero exponent $p$ this gives the leading term and $E_{p+\beta_0}$ with $0<\beta_0<\sigma_0$. Subtract the degree-two correction as above and raise the weight to $p+2+\beta$ with $0<\beta<\min(\beta_0,1/3)$. This gives (R6), since $p+2\sigma_0>p+2+\beta$.

If all coefficients vanished, the solution would belong to $E_b$ for arbitrarily large $b$. At the midpoints $b=(\lambda_l+\lambda_{l+1})/2$, the inverse denominators in modulus before reciprocation are at least $c b$ uniformly in $l$ and every Fourier frequency. Indeed the minimum in $\xi$ of $|(b+i\xi)^2-\lambda_j^2|$ is $|b^2-\lambda_j^2|$. Use a cutoff $\chi=1$ below $t_0$, zero above $t_0+1$. The inverse estimate gives
$$
    c b\|e^{-bt}\chi\widehat Y\|_2
       \le C\|e^{-bt}\chi\widehat Y\|_2+C_{\widehat Y} e^{-b t_0}.
$$
The first term uses the bounded strip potential on this patch. Absorb it and send $b$ to infinity to get zero on $t<t_0-1$. Interior continuation would give the zero solution. This proves the asserted nonflatness for finite-energy modes without a smoothness hypothesis through the corner.

## 4. Outgoing tests of three negative orders

For each $m$ use the singular solution $Z_{0,m} b_m(\varphi)$ with negative meridian exponent $-\lambda_0$. For $m=0$ use also $Z_{1,0},Z_{2,0}$ with exponents $-\lambda_1,-\lambda_2$. These tests are homogeneous off the edge, with the same mixed boundary conditions and the outgoing even end. The tests of higher singularity will be used only against deformations supported strictly away from the edge.

For each pair $(j,m)$ needed, set $p=-\lambda_j$ and write $V_m=v_m+r V_{m,1}(\theta)+O(r^2)$. In the conjugated coordinates take a radial cutoff near zero of
$$
       r^p\phi_j(1+a_m(p)r^2)+r^{p+3}P_{j,m}(\theta),
       \qquad P_{j,m}''+(p+3)^2P_{j,m}=-V_{m,1}\phi_j .          \tag{R7}
$$
Use the homogeneous angular endpoints. The three values of $p+3$ are $7/3,1,-1/3$, none an indicial root. All terms are real. Transform back, including $\rho^{-1/2}$ and the real azimuthal harmonic. The physical residual away from the edge is $O(r^{p+2})$. Even at $p=-10/3$ its product with $r$ belongs to physical $L^2$, since the transverse measure is comparable to $r\,dr\,d\theta$. This gives a bounded volume functional on graph-zero energy tests by angular Poincaré applied to the test divided by $r$. Solve for the negative of this residual by the outgoing mixed energy inverse, and add the resulting correction to the cutoff field. This construction does not apply a distributional Helmholtz operator through a nonintegrable negative power. The equation is used away from the rim. Different radial cutoffs give the same test by mixed uniqueness of the energy difference, with edge cutoffs as in (E1).

The finite-energy correction has $E_0$ regularity in the conjugated strip. Indeed the added strip source is $O(r^{p+4})$ with positive exponent and the proof of §3 applies. For $j=1$ the correction has $E_\beta$ regularity for $0<\beta<1/3$, and for $j=0$ it is a term $c r^{\lambda_0}\phi_0$ plus $E_{3/2}$, by the same first weight increase. The imaginary part of each meridian test has finite energy and solves the homogeneous equation there, since the singular cutoff is real. This treatment avoids any need to discard a possible resonant logarithm in the higher-order test.

Consequently every nonzero real part or imaginary part of a complex combination of the radial tests has a first exponent either $p=-\lambda_j$ or $p=\lambda_l$. For a negative leading exponent use the most singular term in (R7) with nonzero real coefficient in the chosen projection. The omitted tests with more negative orders contribute to this projection only through their imaginary parts, which are homogeneous finite-energy solutions. For a positive leading exponent all negative powers are absent and (R6) applies. With the single test at $m>0$ the same description holds. In all cases the flat graph derivative has the form
$$
  r^{-1}\partial_\theta\widehat Y(r,\alpha)
       =A r^{p-1}\left(1+B r^{\sigma_0}+a_m(p)r^2
                                 +r^{2+\beta}L(t)\right),       \tag{R8}
$$
where $A\ne0$, $A,B$ real, $L\in L^2(dt)$ near $-\infty$, with $\beta>0$ sufficiently small. This follows from the trace bound in §3 and $\phi_l'(\alpha)=(-1)^{l+1}\sqrt{2/\alpha}\,\lambda_l\ne0$. For $p=-\lambda_2$, the other two negative powers have gaps $\sigma_0,2\sigma_0$ and the energy remainder has gap at least $10/3$. For $p=-\lambda_1$ the next negative power has gap $\sigma_0$, and the residual energy estimate above gives a gap strictly larger than two. For $p=-\lambda_0$ the first positive power has gap $\sigma_0$ and $3/2+\lambda_0>2$. Thus in every case the relative power two in (R8) has just the displayed coefficient. Products of these expansions can be compared through relative power two in $L^1$ on intervals $T<t<T+1$ as $T\to-\infty$, by Cauchy–Schwarz. In particular the cross term of two relative powers $\sigma_0$ has order $2\sigma_0>2$.

## 5. Shape derivatives of the coefficients

Let $h(\rho)b_m(\varphi)$ be a smooth real vertical velocity supported strictly inside the collar, away from its ends. The changed graph agrees with (R1) on a smaller collar. For each nearby member one can therefore define the coefficients of its solution in the chosen azimuthal projection there by (R5). The normalization of the projection is by
$$
                         B_m=\int_0^{2\pi}b_m^2\,d\varphi .
$$
For any finite-dimensional family of such smooth displacements, the mixed total pulled back to the original domain is real analytic in the parameters into local energy. Indeed take vertical changes of variables supported near the active annulus, fixing the end and a smaller corner neighborhood. The volume form coefficients in the weak problem on a truncation vary analytically by the inverse matrix and Jacobian formulas. The boundary data are homogeneous on the changed graph, and the outgoing inverse at the original member gives local analytic inversion by the operator series. Since (R5) gives bounded coefficient maps on homogeneous local solutions, the coefficients are analytic too. The Eulerian derivative $\dot U$ is outgoing, with zero Neumann trace on the exterior plane and graph trace $-h b_m U_x$. This follows by subtracting the transport derivative from the derivative of the pullback. The transport term has support away from the rim where the base field is smooth. The derivative is of the given azimuthal order by rotation symmetry.

Write $q_{j,m}=(Z_{j,m})_x|_f$, omitting the azimuthal factor. For the pairs in §4 the derivative of the corresponding projected coefficient is
$$
     2\lambda_j B_m\,D C_{j,m}[h b_m]
        = \int_D h b_m^2\,J_f^2\, U_x|_f\,q_{j,m}\,du .          \tag{R9}
$$
At $m=0$ this is the derivative of $C_j$ itself. Use the bilinear Green identity for
$\dot U\,\partial_\nu(Z_{j,m} b_m)-Z_{j,m} b_m\,\partial_\nu\dot U$
outside a small tube. On the hemisphere the two outgoing terms have zero pairing, and on the graph the term is the negative of the integral in (R9). On the inner tube, the surface density $r\sqrt{P^2+Q^2}\rho$ cancels the normal scale and the two factors $\rho^{-1/2}$, with differentiation of this common multiplier canceling in the skew product. The orientation there is the negative radial derivative. Removing the azimuthal factor $B_m$, the term is
$$
   \int_0^\alpha\big(\widehat Z_{j,m}\partial_t\widehat{\dot U}_m
            -\widehat{\dot U}_m\partial_t\widehat Z_{j,m}\big)d\theta .
$$
The principal pairing of exponents $\lambda_j,-\lambda_j$ is $2\lambda_j D C_{j,m}$. Other principal powers and their degree-two corrections pair to zero at distinct angular orders by orthogonality. At equal orders all extra powers tend to zero. Even the most singular last term in (R7) behaves as $r^{-1/3}$ and meets only powers at least $r^{2/3}$ in (R5). The $E_{7/2}$ remainder beats the worst negative index $-10/3$. The energy correction and its strip derivative pair with positive powers in (R5). All these limits follow after averaging over $T<t<T+1$, using the strip bounds as $T\to-\infty$. This proves (R9) without a formal expansion at infinite order.

For $j=0$, the test normalized here differs from (E5) for $b_m$ only by a nonzero real constant. Indeed the orthonormal edge coordinates there have transverse radius $\sqrt2 r+O(r^2)$ and angle $\theta+O(r)$, with smooth angular coefficients. The difference after matching leading coefficients has a singular cutoff difference $O(r^{1-\lambda_0})$ with gradient $O(r^{-\lambda_0})$, hence is of finite energy. The homogeneous outgoing energy difference vanishes by uniqueness. Thus the rank in (R9) is the one of (E12) for the stated Bessel incidence. One can also obtain this by averaging (E12) itself over incident tangent directions, by linearity and $J_0(k\rho)=(2\pi)^{-1}\int_0^{2\pi}\exp(ik\rho\cos\varphi')\,d\varphi'$.

## 6. A product cannot have constant phase

Suppose first the three radial rows fail to have real rank six. A nonzero real annihilator on $\mathbb C^3$ is an imaginary part of a complex linear functional. By (R9) and arbitrary real radial velocities, we would have
$$
           \Im(U_x|_f\,Q_x|_f)=0,\qquad
                      Q=\sum_{j=0}^2 \gamma_j Z_{j,0},          \tag{R10}
$$
on a whole collar, with some $\gamma_j\ne0$. In this section $Q$ denotes the test combination, distinct from the coordinate in §2. For failure of the real two-row rank of a single real harmonic of order $m>0$, the same statement holds with $Q=\gamma Z_{0,m}$ its meridian factor, $\gamma\ne0$. The real positive factors from integration in $\varphi$ are irrelevant. By (R4) (R10) holds for the product of the two flat graph derivatives too.

No constant phase rotation makes $U$ real on a corner neighborhood. Such a rotation would give a real field in the entire connected fluid by interior continuation. At fixed $\rho$ on letting $x\to-\infty$, its incident limit is the same phase times $J_0(k\rho)$. Thus the phase is real, so $W$ would be real. A real outgoing field at a positive real frequency is zero by the outgoing expansion and Rellich uniqueness. This would leave a nonzero radial Bessel incidence vanishing on the entire graph, impossible. Similarly no constant phase rotation makes the meridian $Q$ real on a neighborhood. Multiplying back by the real harmonic, such a field would be real and outgoing and would vanish by the same argument off the edge, whereas its most negative coefficient is nonzero. This argument only uses exterior uniqueness away from the edge.

Take the first nonzero positive exponent of the complex $U$, say $\lambda_n$, and rotate $U$ by a constant unit phase so that this coefficient is real. Rotate $Q$ by the inverse phase. Let $-\lambda_j$ be its most negative exponent. The leading product in (R10) implies that the corresponding coefficient in $Q$ is now real and nonzero. The imaginary parts of both fields are nonzero by the preceding paragraph. In (R8) their four first exponents, written before loss of one derivative, must therefore be of the form
$$
 \begin{array}{c|cc}
    &\Re&\Im\\ \hline
  U &\lambda_n&\lambda_n+\delta_1\\
  Q &-\lambda_j&-\lambda_j+\delta_2
 \end{array}
$$
with $\delta_1,\delta_2$ positive integer multiples of $\sigma_0=4/3$. For the last index this uses (R7) and reality of the singular cutoff. If it is positive its difference from $-\lambda_j$ is a sum of two positive angular frequencies, again an integer multiple of $\sigma_0$.

In the imaginary part of the product the two leading terms cannot cancel unless $\delta_1=\delta_2=\delta$, and their nonzero leading coefficients must be opposite. Compare their expansions (R8) after factoring out the common leading power and dividing by one leading coefficient. The two relative powers $\sigma_0$ must agree first. The relative power two then forces
$$
 a_0(\lambda_n+\delta)-a_0(\lambda_n)
       = a_m(-\lambda_j+\delta)-a_m(-\lambda_j).
$$
There is no term of relative order one in either flat derivative. This is the reason to use the conformal wedge and the radial weight. Substitution gives
$$
 \frac{v_0}{(1+\lambda_n)(1+\lambda_n+\delta)}
    =\frac{v_m}{(1-\lambda_j)(1-\lambda_j+\delta)} .            \tag{R11}
$$
All denominators are nonzero since neither $1$ nor $-1$ is an allowed exponent. The comparison is justified in $L^1$ on the unit strip intervals of §4, dividing by the appropriate exponential at each successive comparison.

For the combined radial rows $m=0$ and $v_0>0$. Since $1+\lambda_n\ne1-\lambda_j$, equation (R11) requires
$$
                         \lambda_j-\lambda_n=2+\delta .
$$
This is impossible because $\lambda_j-\lambda_n$ and $\delta$ are integer multiples of $4/3$ and $2$ is not. This proves part 1 of the theorem, and in particular the rank for $j=m=0$.

For the single test with $m>0$ we have $j=0$ and $n\ge1$ since $C_0=0$. Thus
$$
  0<\frac{v_m}{v_0}
     =\frac{(1-\lambda_0)(1-\lambda_0+\delta)}
              {(1+\lambda_n)(1+\lambda_n+\delta)}
      <\frac19 .
$$
It would follow that
$$
           \tfrac89(k^2+1/4)<m^2<k^2+1/4 .
$$
For $5.5<k<5.6$ this interval is contained in $(25,36)$ and contains no integer square. This proves the asserted real rank for every $m$. There is no need for a lower bound on an imaginary radiation coefficient uniform in $m$. Orthogonality in the azimuth decouples the cosine and sine tests, and the cosine part is available alone for reflection symmetry.

### Restricting the velocities to a subinterval

The flat normal traces are real analytic along the open portion of the straight Dirichlet ray corresponding to (R1), away from the vertex. Thus a relation (R10) on any open subinterval extends along the whole connected analytic collar. Here is a direct justification if only smooth boundary regularity has been assumed. In the $P,Q$ coordinates the boundary there is a line and the coefficient in (R3) is analytic. Around any such point rotate to flat tangential and inward coordinates $(s,t)$ and dilate to a fixed half rectangle $B=(-2,2)\times(0,2)$, obtaining $\Delta Y+\epsilon^2 V(\epsilon s,\epsilon t)Y=0$ with zero bottom trace and analytic $V$ near $(0,0)$. Take the dilation so the entire rectangle lies in the smooth patch. Let $\mathcal X$ be the supported $H^3(B)$ increments in $[-1,1]\times[0,1]$ with zero bottom trace. Then
$$
                 \|z\|_{H^3(B)}\le C\|\Delta z\|_{H^1(B)}
                  \qquad(z\in\mathcal X).
$$
Indeed extend by zero at the lateral and top edges and use the Fourier Dirichlet estimate (A7) of [hm95-traces.md](hm95-traces.md) with order one, followed by tangential Poincaré. Equivalently the estimate follows from $\|p''-\tau^2p\|_2^2=\|p''\|_2^2+2\tau^2\|p'\|_2^2+\tau^4\|p\|_2^2$ at each tangential frequency for $p(0)=0$, and $p'''=(p''-\tau^2p)'+\tau^2 p'$. The Laplacian therefore has a bounded left inverse $K$ by orthogonal projection onto its closed range in $H^1$.

Use tangential changes $\Phi_\sigma(s,t)=(s+\sigma\chi(s,t),t)$ with a smooth cutoff supported in the smaller rectangle up to the bottom and equal to one near the point. The pulled-back PDE on $Y+z$ is holomorphic in $(\sigma,z)$ near zero with values in $H^1$. The derivative operators are $(1+\sigma\chi_s)^{-1}\partial_s$ and $\partial_t-\sigma\chi_t(1+\sigma\chi_s)^{-1}\partial_s$ and the potential is composed with $\Phi_\sigma$ in its analytic patch. At $\sigma=0$ the derivative in $z$, after applying $K$, differs from identity by $O(\epsilon^2)$ in operator norm. For fixed sufficiently small $\epsilon$ the projected equation has a unique small solution analytic in $\sigma$ by the inverse series and analytic implicit function theorem, or by the contraction in §4 of the same note. For real $\sigma$ this solution equals $Y\circ\Phi_\sigma-Y$ by uniqueness. First derivative evaluation is continuous on $H^3(B)$ at the bottom. This proves real analyticity of the normal derivative on the open ray and justifies the subinterval version of both rank statements.

## 7. Obtaining the adjusted radial graph

Use the unit radial opening of guide-pole with $h$ a smooth radial bump near the center having nonzero radial coupling, and an arbitrarily late real crossing near $j_{02}$. The rotationally invariant sector suffices for the argument. For the transfer choose smooth **radial** sleeves. Concretely the lower face of [guide-smooth](../hm-20261220/guide-smooth.md) can be taken with every $Q$ in the geometric formulas replaced by zero, including the factors of the flat rim perturbations, and with this radial bump in the cap. Keep its radial interpolation intervals and cutoff. The first formula is then $L+t h$, and the outer rim formula is exactly (R1) on a nonempty open collar. The estimates (39) of the step proof are unchanged, with a fixed cap length for each transfer. That proof applies to the radial summand and transfers the real crossing by the real-parameter determinant winding. One may thus start with a smooth radial member at a real $k$ in the interval of the theorem. This radial specialization does not assert absence of rotational patches.

One may also retain a one-dimensional kernel in the whole space. The proof of [guide-plane](../hm-20261220/guide-plane.md) permits the radial cap bump and gives the isolated single branch in the whole space. Using the entire determinant in the transfer and §6a of the step proof then gives a one-dimensional kernel on the smooth radial members. The rotation action on that line is trivial since reflection conjugates each rotation to its inverse and the group of rotations is connected. The pole is thus radial. At fixed $k$ this upper bound on the dimension persists under sufficiently small fixed-domain smooth perturbations by elimination of the invertible complement of the Fredholm problem in (O3).

The nonzero radial pole derivative has an outgoing primitive whose negative roof value is a nonzero smooth radial solution of the planar Helmholtz equation on the full disk by (57) of the step proof. Regularity at the center gives a nonzero multiple of $J_0(k\rho)$, so scale the pole to make that coefficient one. The primitive is then the scattered part of the mixed solution in §1. Its vertical derivative belongs to the energy space, forcing $C_0=0$. Conversely $C_0=0$ suffices for this energy derivative in the radial mixed problem. Indeed the first power $r^{2/3}\phi_0$, if present, has a nonzero $x$ derivative of order $r^{-1/3}$ outside $H^1$ by its nonzero leading meridian derivative and scaling. The other terms of (R5) have meridional $H^2$ regularity, as seen directly by the powers and the strip weight on the remainder, and all changes of coordinates are smooth and nonsingular. The graph drift identity, extension of weak tests through the edge by logarithmic cutoffs and primitive normalization are exactly the argument of (E1), since this incident Bessel field is independent of $x$ and solves the planar Helmholtz equation.

At this fixed $k$ take six compactly supported real radial velocities whose coefficient derivatives are a real basis by part 1. On that six-parameter family the ordinary real inverse function theorem applies to $(C_0,C_1,C_2)$. Set $C_0=0$ exactly and choose the remaining pair arbitrarily close to the original pair with $\Im(\overline{C_1}C_2)\ne0$. Such pairs are dense in $\mathbb C^2$. The compact supports can leave an entire thinner parabolic collar unchanged and the displacement can be taken arbitrarily small in every prescribed finite collection of smooth norms. The two rim signs and the strict wall clearances on the support persist. Part 2 now applies to the adjusted pole there on the remaining parabolic collar. A change between the present straight coordinates and the smooth edge coordinates of (E2) rescales these two first surviving coefficients by real nonzero factors. Their exponent difference is nonintegral, so no smooth-coordinate correction of the lower one contributes to the other.

In the coordinates of [guide-primal](../hm-20261220/guide-primal.md), its transverse radius is exactly $\sqrt2 r$ and its angle is the present $\theta$. Thus its coefficients $(A,C,D)$ are exactly $(2^{-\lambda_0/2}C_0,2^{-\lambda_1/2}C_1,2^{-\lambda_2/2}C_2)$.

The result gives exactly the phase separation and finite real ranks at a Bessel primitive. It does not give a right inverse on an infinite azimuthal sequence, solve a nonlinear continuation, remove the nonintegral corner terms of a physical smooth wall, or produce the single-plane datum.
