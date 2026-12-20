# A critical oscillation admitting one real phase and excluding the second

HM author theorem. This is a test of the first pressure equation in the presence of a **working** local real branch. It uses all complex angular coefficients, not an assumed angular truncation of the field. In contrast to (W1) of rim-wave.md, the leading oscillation cannot be dropped in favor of a slower nonoscillating moment. The entire leading rotated contribution cancels. The sign needed below appears two radial orders later.

## 1. Collar theorem

Use the physical visible circle, $c=\sqrt a$, coordinates $(\xi,\upsilon)$, wall $\xi=-d(s,\phi)$ for $s=-\upsilon>0$, and lower mixed sector of rim-moments.md. Its opening is $\omega=3\pi/4$. Use $r$ only for the physical distance to the $x$ axis. In the flat coordinates put
$$
 {\cal P}=2k^2 c^2+2c^{-2}(\partial_\phi^2+1/4),\qquad
 \chi=e^{i p\omega},\quad 0<p<1/3 .
$$
Assume the smooth wall has the paraboloidal infinite jet and $d$ is holomorphic and uniformly flat for $0<|s|<R$, $|\arg s|<\omega+\delta$, $|\Im\phi|<\delta$, for some $\delta>0$. Here uniformly flat means bounded by $C_j|s|^j$ for each $j$. Assume, on the **real** radius,
$$
 d(s,\phi)=s^{-1}\Re\big(e^{-\chi s^{-p}}B(s,\phi)\big)+O(e^{-\sigma s^{-p}}),\qquad\sigma>1.
 \tag{C1}
$$
Assume $B$ holomorphic uniformly for real angles on a sector containing $0\le\arg s\le\omega$, with
$$
 B(s,\phi)=D(\phi)(1+s^2 L(\phi))+o(|s|^2)
 \tag{C2}
$$
uniformly there, where $D$ is continuous real, nonzero on a dense set and $L$ is continuous real.

Consider the real vector space of smooth one-sided solutions up to the visible edge, with zero Dirichlet data on that negative wall, zero normal derivative on the exterior mirror, solving the true Helmholtz equation in the sector between them. We compare germs on a whole circular collar. The smoothness at the rim is ordinary smoothness including Cartesian one-sided Taylor estimates. No angular parity is imposed.

**Theorem.** Each nonzero solution has leading meridian degree $m=2\bmod 4$, $m\ge2$. Writing $A(\phi)$ for the leading coefficient of $\partial_\xi(\sqrt r\,U)(0,-s,\phi)$ of degree $m-1$ (evaluated on jets), one has
$$
          {\cal P} A=4(m+1)L A.                                  \tag{C3}
$$
In particular if some positive periodic $Q$ has $\mathcal P Q>0$ and $L=\mathcal P Q/(12Q)$, the space has dimension at most one. There is a class with these hypotheses, nonconstant $D$, no open rotational patch and an actual nonzero solution on the union of both local own fluids, constructed below. In that case the dimension equals one.

For the physical mirror experiment the rank bound excludes $Ta=\beta$ with **arbitrary** port input and any completion satisfying the geometry of the test. Namely the negative solution would glue to the real envelope total and the result would be smooth at the rim by smooth own Dirichlet regularity. The two quadratures are independent in this sector since any vanishing real linear combination propagates into $E$, where the corresponding fixed incident sinusoid cannot be $O(1/|X|)$. This applies to any tangible scale, with general topology away from the required interface and visible collar. The conclusion uses no continuation through the aperture and no identification on $H$. The same local contradiction applies to the fractional range statement in rim-price.md whenever its measurement hypotheses hold.

## 2. Angular and radial regularity needed here

Set $w=\sqrt r\,U$ with $U$ real. It solves
$$
 (\partial_\xi^2+\partial_s^2+{\cal V})w=0,

 \qquad{\cal V}=k^2((c+\xi)^2+(c-s)^2)
          +((c+\xi)^{-2}+(c-s)^{-2})(\partial_\phi^2+1/4)
$$
with the Neumann condition preserved on the mirror. Write $z=s+i\xi,\ b=s-i\xi$. The model sector in $z$ has arguments $0<\arg z<\omega$. Even reflection at the mirror gives two Dirichlet faces forming angle $3\pi/2$. If all transverse coefficients vanish along the circle, then the field is flat there and the reflection is also flat. The harmonic lift and Kelvin frequency proof of radius.md §5 applies, since it uses only three derivatives of defining functions and smooth flat estimates. Thus a nonzero germ has finite first degree. The harmonic homogeneous polynomial with Dirichlet condition at $0$ and Neumann at $\omega$ has degree $m=2\bmod 4$. There is no term at $m+1$. The term at $m+2$ equals $-|z|^2\mathcal P w_m/(4(m+1))$, where $w_m$ here denotes the degree-$m$ polynomial: it solves the forced equation and the two side conditions, and there is no homogeneous ambiguity at $m+2$. Consequently
$$
        \partial_\xi w(0,-s)=s^{m-1}
           \left(A-\frac{s^2}{4(m+1)}\mathcal P A+O(s^3)\right)
 \tag{C4}
$$
in the original $(\xi,\upsilon)$ notation, with $A\not\equiv0$.

We justify the use of a model trace on the whole ray, even when parts of it are in the solid. The actual smooth solution extends across a small fixed angle at each ray, with joint analyticity in logarithmic radius and $\phi$ on fixed strips, smooth at the tip on the enlarged sector. This latter phrase means smooth estimates with Taylor remainders, not analytic at the tip. Here are details.

Straighten the angle by linear interpolation of the two ray angles on each transverse circle of radius $\rho$ as in radius.md §1.
The shift of the Dirichlet angle is uniformly flat with its derivatives and analytic on fixed small complex strips in $\log\rho,\phi$. This follows by solving $\rho^2=s^2+d(s,\phi)^2$ on a fixed relative disk about $\rho$, by analytic flatness. Translation of $\log\rho$ and $\phi$ cut off near the outer truncation gives exactly the estimates of radius.md §2 for the straightened field, with the following observations. Only strip analyticity and bounded coefficients are used in the pullback, since only bounded translations in logarithmic radius enter the metric. Angular Poincaré needs just the one Dirichlet side. The other is natural Neumann and is preserved as a boundary piece. Thus one has uniform joint strip bounds in $H^1$ of the angular interval with all fixed tangential derivatives on smaller strips. Solving the equation for the second transverse angle derivative gives the corresponding $H^2$ bounds and traces. The coefficients are analytic with bounded norms in the transverse angle on a fixed neighborhood, since the interpolation is linear, with nonvanishing slope. Analytic Cauchy evolution from the actual Dirichlet angle zero now gives uniform continuation in angle by the first-order iteration of turn-transfer.md §1, with $(\log\rho,\phi)$ tangential. It agrees with the field by Cauchy uniqueness. Use the same argument on interior angle lines, and Neumann reflection at the mirror.

The Taylor remainder assertion follows by subtracting arbitrarily long Taylor polynomials in the original coordinates, composed with the same holomorphic chart. Their sup bounds on fixed complex boxes are uniform in the base radius for each length. On real inner subboxes the remainders are $O(\rho^M)$ for arbitrarily large $M$ by smoothness and the flat graph. The two constants argument of turn-transfer.md §1 propagates such estimates to smaller complex boxes, with a fixed positive factor on the exponent. Differentiation and conversion to Cartesian derivatives cost at most fixed powers of the radius. This proves the assertion after shrinking. We may therefore use (C4) as an actual expansion of the analytically supplied trace. This construction did not extend any physical boundary condition through a hidden component.

## 3. Continuing one pressure factor through the entire rotation

For real $s>0$ put $F(s)=2i\,w_z(s,s)$ in the independent variables. Thus $F=\partial_\xi w+i\partial_s w$ on the model side. The trace $w(0,-s)$ in the original variables is
$$
 \Re\{s^{-1}e^{-\chi s^{-p}} B(s,\phi)F(s,\phi)\}
                         +O(e^{-\sigma' s^{-p}}),\qquad \sigma'>1 .
 \tag{C5}
$$
Indeed Taylor from the zero graph gives $d\partial_\xi w+O(d^2)$. For any $c_0<\cos(\omega p)$ one has $|d|\le C e^{-c_0s^{-p}}$ on the real radius. Differencing on length $\exp(-c_0s^{-p}/2)$ and using bounded second derivatives gives $|\partial_s d|\le C e^{-c_0s^{-p}/2}$. The imaginary part of $F$ has this latter bound up to a constant by the differentiated Dirichlet condition. Take $c_0$ with $3c_0/2>1$. This proves (C5) and shows that $F$ has the Taylor expansion (C4) on the real ray.

For use under large singular powers it is essential that **this particular $F$** continues holomorphically for $0\le\arg s\le\omega$ with the same expansion on the rotated ray. Use §1 of turn-transfer.md with $D$ replaced by the enlarged convex sector $-\delta_0<\arg z<\omega+\delta_0$ of §2 here, and with $\mathcal V$ as above in place of $P$. The Riemann integral argument there only uses the analytic scalar coefficients of each angular projection and the angular strip estimates. It gives $G(z)=w_z(z,0)$ on $D$ with Taylor estimates, plus the product germ used at the first real boundary.
Here $b=s+i d(s,\phi)$ on the actual zero wall, so $m(b,\phi)=b-2i d(s(b,\phi),\phi)$. The inverse exists on a slightly smaller sector up to and past the rotated ray by flatness on complex sectors. Its $m$ is identity plus a uniformly flat term with uniformly bounded first derivatives on a smaller strip. Apply (T7) with these endpoints on straight paths, using $\mathcal V((z-v)/(2i),(z+v)/2)$ evaluated in $(\xi,s)$ in the integrals. All endpoints belong to $D$ and vary by at most a constant times the radius. Thus $F(s)=2iH(s,s)$ continues as asserted. For the Taylor estimate one may replace $m(v)$ by $v$ with error $O(|s|^M)$ on sectors of size $C|s|$ for every $M$ by the endpoint estimate. Each additional double integral then gains two powers. Expanding the finite remaining integrals with the Taylor estimates for $G$ gives the same polynomial coefficients on all rays by restriction to the positive real ray. No unknown analytic Cauchy radius across the edge has been assumed.

## 4. The first surviving rotated moment

Use a fixed real angular basis function $e_j(\phi)$, and the finite singular test of rim-moments.md §§3–4 for its order. Write $\lambda=4n+2/3$. Divide the Green bound by $-\lambda\sin(\lambda\omega)$. On the model side it gives
$$
 \left|\int_0^{s_0} s^{-\lambda}
       (1+R_{\lambda,j}(s))\int e_j w(0,-s,\phi)\,d\phi\,
                           \frac{ds}{s}\right|\le C^{1+\lambda}.
 \tag{C6}
$$
The proof there applies because our extension through the thin discrepancy solves the equation on the model sector and has flat side trace. The finite log-polynomial expression for $R$ is real on the real ray, holomorphic for $0\le\arg s\le\omega$ with the bounds
$$
  |R_{\lambda,j}(s)|\le C\lambda^{-1}(|s|^2+|s|^{3-\varepsilon}).
$$
Indeed the index two in (M5) is not resonant and has no logarithm. At all higher indices the norm bound works with $|\log s|$ enlarged by $\omega$, changing its evaluation by a fixed factor only. This retains the resonances and their logarithms.

Insert (C5) into (C6). Its absolute error is bounded by $C(\sigma')^{-\lambda/p}\Gamma(\lambda/p)$ after integration. Rotate the complex integral before taking real part to $s=e^{i\omega}t$. On the small arc the exponential decays since $\Re(\chi e^{-ip\arg s})\ge\cos(\omega p)>0$. The fixed outer arc costs $C^{1+\lambda}$. The leading term on the rotated ray has factor
$$
       e^{i\omega(m-2-\lambda)}=\pm i
$$
and real amplitude $D A$, hence contributes **zero** to the real integral at every $n$. Two orders later the phase acquires the factor $e^{2i\omega}=-i$, giving real sign of magnitude one. Divide by this sign and by $\Gamma((\lambda-m)/p)/p$. The integrated error, the fixed exponential bounds and the omitted upper gamma tail go to zero by the elementary gamma asymptotic. The $R$ term is $O(1/\lambda)$ on that scale because it begins at order two. The uniform little-oh in (C2) gives $o(1)$ by splitting at a fixed small radius before taking the limit. Thus for every order and sine or cosine
$$
              \int e_j D\left(L A-\frac{\mathcal P A}{4(m+1)}\right)\,d\phi=0 .
$$
Continuity proves (C3). If $L=\mathcal P Q/(12 Q)$ as in the theorem set $A=Q v$, multiply the resulting scalar equation by $Qv$ and integrate:
$$
     -2c^{-2}\int Q^2|v'|^2
       =\frac{m-2}{3}\int Q(\mathcal P Q)v^2 .
$$
Thus $m=2$ and $A$ is proportional to $Q$. From two independent solutions one could cancel this leading coefficient to get a higher order. This proves the rank bound.

## 5. An actual sharp collar

Choose $Q=1$ and $D=1+\tfrac14\cos\phi$, with $\phi$ as in wave-body.md. Let
$$
 f''+(k^2(c+t)^2+1/(4(c+t)^2)) f=0,\quad f(0)=0,\quad f'(0)=1 .
$$
Then $w_0=-f(\xi)f(\upsilon)$ solves the conjugated equation, is reflection even and has $\partial_\xi w_0(0,-s)=s(1-s^2 L+O(s^3))$ with $L=\mathcal P1/12$. Use the logarithmic determination of $z$ centered at $\omega$. Set $G_*(z)=\exp(-\chi z^{-p})$. Solve
$$
 H_*(z,b)=D G_*(z)-\tfrac14\int_0^z\int_0^b
        \mathcal V((v-w)/(2i),(v+w)/2)\, H_*(v,w)\,dw\,dv
 \tag{C7}
$$
in the $(\xi,s)$ notation. Only the constant and first cosine are involved in constructing this one scalar solution. For $-\omega-\delta_2<\arg z<3\omega+\delta_2$ on the logarithmic cover take $\delta_2>0$ small enough that $p(2\omega+\delta_2)<\pi/2$. There is uniform exponential decay on every ray as $z\to0$. With $b$ in a small disk, ordered integration gives normal convergence using two factorials, since $|G_*|$ increases on rays. More precisely
$$
 H_*(z,b)=G_*(z)\left(D+O(|b|\,|z|^{p+1})\right).
$$
Indeed insert the bound $C|G_*(z)|$ in the integral and use $\int_0^1 |G_*(tz)/G_*(z)|\,dt\le C |z|^p$ by $t^{-p}-1\ge p(1-t)$.

On the real slice, take $w=w_0+\Re H_*$. The reflection $M$ sends $z$ to $-i\bar z$ with angle $2\omega-\arg z$. It conjugates $G_*$ and preserves the real potential after interchanging $\xi,\upsilon$. The two integration factors transform with product one, so (C7) gives the same conjugation law for $H_*$ and $w$ is even. This field is smooth through the tip on the entire real sector from just before angle zero to just beyond $2\omega$. Near each of the four rays its simple transverse zero away from the tip is perturbed by a flat amount. Specifically on the negative side insert $\xi=-d$, $\upsilon=-s$. On the real solution extend the real part by the two conjugate holomorphic expressions, one obtained by conjugating the coefficients and interchanging $z,b$. For $|\arg s|<\omega+\delta$ and $|\xi|\le |s|^3$, both terms are uniformly exponentially small on a fixed angular strip on shrinking $\delta$. Cauchy differentiation in $\xi$ on a slightly smaller disk costs only powers. As the unperturbed normal derivative is $s(1+O(s^2))$, the small zero is simple and holomorphic by linear dominance or contraction. It is uniformly flat there. At real $s$ one substitution gives (C1) with
$$
      B=\frac{s H_*(s,s)}{G_*(s)\,\partial_\xi w_0(0,-s)} .
$$
All nonlinear errors have exponential rate $2\cos(p\omega)$ up to polynomial factors, greater than one. The quotient obeys (C2) by (C7). On the positive wall direction use the ray $\arg z=\pi$ and the same implicit construction in a small sector. Both pieces are flat at zero and join into one smooth wall. Its reflection supplies the other two rays. The common material occupies the missing quadrant up to flat perturbations. Thus $w/\sqrt r$ is a genuine local real Helmholtz field zero on both walls in the union of both own collars. This is a local scalar calibration, with no incidence prescribed at infinity.

Neither germ admits an open rotational patch. The solutions for the small wall displacement are real analytic off the seam on each half. An infinitesimal rigid rotation tangent on any patch would be tangent to the whole corresponding germ and to its infinite jet at the circle. Analytic propagation on the paraboloid, or the polynomial check of wave-body.md, leaves only rotation about the $x$ axis. The first cosine coefficient of the displacement is nonzero along a sequence tending to the circle on each side by (C7). On the positive wall use the argument $\pi$ of $z$, giving the exponent with phase $-p\pi/4$ and a nonzero leading cosine along suitable radii. This excludes that rotation too.

The construction can be inserted in any smooth parabolic circular reference collar that has the same jets, using a cutoff and a smaller analytically prescribed core. On the core the theorem is unchanged. Critical-body.md (file critical-body.md) gives a finite realization with the full real chamber resonance.
