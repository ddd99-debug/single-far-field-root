# Real pressure comparison across one analytic reference surface

HM author proof, kernel calculation. The application in mirror-seam-law.md uses one isolated nonanalytic seam between analytic patches. Here the reference surface may be any real analytic surface in three dimensions, without a rotational coordinate or product metric. There is no analytic assumption on the true angular pressure. All angular couplings are retained.

## 1. Geometry and analytic test

Use a closed embedded analytic curve in an oriented real analytic reference surface $\Sigma$. On the surface let $\phi$ be arclength modulo the length of the curve, carried along its surface-normal geodesics, and let $s$ be signed geodesic distance from the curve along those geodesics. Use $n$ for actual signed Euclidean normal distance to $\Sigma$, with positive side the side used for the field. The analytic geodesic equation and tubular map give real analytic coordinates on a uniform small collar. The metric is
$$
         dn^2+g_{ab}(n,s,\phi)\,dx^a dx^b,\qquad
         x^a\in\{s,\phi\},\qquad
         g_{ab}(0,s,\phi)\,dx^a dx^b=ds^2+\mu(s,\phi)^2d\phi^2,
$$
with $\mu(0,\phi)=1$. The last claim follows from arclength on the original curve and the orthogonality of its unit-speed transverse geodesics to the distance levels. Put $\mathcal D=\Delta+k^2$ for the physical Helmholtz operator in these coordinates.

Let $\zeta$ solve the complex eikonal equation
$$
       \nabla\zeta\cdot\nabla\zeta=0,\qquad
                \zeta|_{n=0}=s,\quad \zeta_n|_{n=0}=i .             \tag{S1}
$$
The product is bilinear. Solve for $\zeta_n$ with the branch $i$ at the surface and use the analytic Cauchy theorem. The local solutions agree by analytic uniqueness, so the compact curve has one such germ. In particular $\zeta=s+i n+O(n^2)$ and $\Im\zeta>0$ for small $n>0$ uniformly. Define
$$
           T=2\nabla\zeta\cdot\nabla+\Delta\zeta .
$$

For any real analytic boundary amplitude $a(s,\phi)$, scalar or real pair, we construct a complex test
$$
   \mathcal Y(x)=A(x) f(\zeta(x))
               +\int_R^{\zeta(x)} K(x,\tau)f(\tau)\,d\tau ,
                \qquad TA=0,\qquad A|_{n=0}=a .                    \tag{S2}
$$
Here $R>0$ is a small real endpoint and $f$ is holomorphic on a neighborhood of the small closed upper half-disk in use. In applications its pole will first lie strictly below the real axis. The kernel is analytic with
$$
    \mathcal D_x K=0,\qquad
       K|_{n=0}=0\ \text{for all }\tau,\qquad
          (T_x K)(x,\zeta(x))=-\mathcal D A(x).                    \tag{S3}
$$
The subscript $x$ fixes $\tau$ when differentiating. The analytic coefficient $A$ exists by the nonzero normal coefficient $2i$ of $T$. Differentiating (S2) gives $\mathcal D\mathcal Y=0$. Indeed the first term contributes $f(\zeta)\mathcal D A$ and the integral contributes $f(\zeta)(T_x K)(x,\zeta)$ plus the integral of $\mathcal D_x K$. The terms involving $f'$ and $K_\tau$ from differentiating the moving endpoint carry $\nabla\zeta\cdot\nabla\zeta=0$. In particular no approximation to the Helmholtz equation is involved.


Here is the local construction and convergence of the kernel. Set $A_{-1}=A$ and solve
$$
       T A_j=-\mathcal D A_{j-1},\qquad A_j|_{n=0}=0\quad(j\ge0),
       \qquad
       K(x,\tau)=\sum_{j\ge0}\frac{(\zeta(x)-\tau)^j}{j!}\, A_j(x).
                                                                    \tag{S4}
$$
The recurrence gives (S3) by the product rule, since differentiation of a power of $\zeta-\tau$ produces the transport term and its second eikonal term is zero. In the last equation of (S3), $T$ on the powers has no derivative contribution.

For convergence work locally in complexified coordinates and straighten the analytic transport vector field $2\nabla\zeta$, using the initial surface $n=0$ and its analytic flow parameter $r$. This is an analytic local coordinate map by transversality. A nonvanishing analytic factor, one at $r=0$, removes the zeroth term in $T$. In these coordinates and gauge the sequence $B_j$ satisfies
$$
                \partial_r B_j=L B_{j-1},\qquad B_j|_{r=0}=0
                    \quad(j\ge0),
$$
where $L$ is a fixed analytic operator of order at most two and the initial $B_{-1}$ is analytic. At a center on that initial surface all derivatives of order $l$ satisfy bounds of the form
$$
       |\partial^\alpha B_j|\le C H^{j+1} M^{l}(l+j+1)!,
                  \qquad l=|\alpha|,\quad j\ge-1.                 \tag{S5}
$$
To see this, start with $M$ sufficiently large for the analytic initial data and coefficient bounds $C_0 C_1^b b!$ of order $b$. Purely tangential derivatives of $B_j$, $j\ge0$, vanish there. For a derivative involving $\partial_r$ use the recurrence and the remaining $l-1$ differentiations. If $b$ of those hit a coefficient, the derivative of $B_{j-1}$ has order $\le l+1-b$. For each second-order or lower term the quotient of the resulting upper bound by the proposed one is bounded by
$$
   \frac{C_0 M}{H}\sum_{b=0}^{l-1}
       (C_1/M)^b
       \binom{l-1}{b}b!\frac{(l+1-b+j)!}{(l+1+j)!}.
$$
The factor following the geometric power is at most one. Choose $M>2C_1$ and then $H$ sufficiently large for the finite sum of operator terms. This proves (S5) by induction. Taylor summation on a smaller fixed polydisk gives
$|B_j|\le C H_1^{j+1}(j+1)!$, using the sum of $\binom{l+j+1}{l}$ times a geometric factor. Thus (S4) converges on a fixed small neighborhood with $|\zeta-\tau|$ sufficiently small, locally uniformly with differentiated series. A finite cover and uniqueness give common radii along the curve. When $a$ ranges over a fixed finite-dimensional list or is multiplied by arbitrary trigonometric polynomials, the size of the initial analytic norm may vary but the available complex neighborhoods of the data can be chosen the same. The bounds above put this size only into $C$, so shrinking the collar need not depend on the degree of such a polynomial.


## 2. Surface transport and the angular term

At $n=0$ write
$$
 \gamma=\mu_s/\mu,\qquad H=\partial_n\log\sqrt{\det(g_{ab})},\qquad
 D^{ab}=\partial_n g^{ab},\qquad \beta=D^{ss}/2,\qquad
 \sigma=H+\beta ,
$$
where $g^{ab}$ is the inverse of $g_{ab}$. From (S1),
$\zeta_{nn}=i\beta$ and $\Delta\zeta=\gamma+i\sigma$ there. Thus
$$
      A_n=i(a_s+\gamma a/2)-\sigma a/2,\qquad
      K_n(0,s,\phi;s)=\tfrac i2 (\mathcal D A)(0,s,\phi).
                                                                    \tag{S6}
$$
For the second equality use $K=0$ on the initial surface for each $\tau$ and the transport equation at $\tau=s$.

For a real amplitude $a$ there is a real analytic scalar $c_0$ independent of $a$ with
$$
          \Re(\mathcal D A)|_{n=0}
              =\mu^{-1}\partial_\phi(\mu^{-1}\partial_\phi a)+c_0 a .
                                                                    \tag{S7}
$$
To check the cancellation, differentiate $TA=0$ in $n$:
$$
 2i A_{nn}+(2i\beta+\gamma+i\sigma)A_n+
        2\partial_s A_n+2D^{ss}a_s+2D^{s\phi}a_\phi
                     +(\partial_n\Delta\zeta)a=0 .
$$
Here $\partial_s\zeta_n=\partial_\phi\zeta_n=0$ on the surface. Multiply the terms after $2iA_{nn}$ by $i/2$ to get $A_{nn}$. By (S6) its real part has derivative terms $-a_{ss}-\gamma a_s$, the rest a scalar multiple of $a$. Adding $H A_n$ and the surface Laplacian plus $k^2$ yields (S7). In particular at $s=0$ the only real derivative contribution is $\partial_\phi^2 a$ because $\mu(0,\phi)=1$ throughout. The full kernel away from this diagonal can be complex. No independent angular mode is discarded.

We shall need a vanishing order estimate. If $a(s,\phi)=s^l a_*(s,\phi)$ with analytic $a_*$ and integer $l\ge1$, then
$$
       K_n(0,t,\phi;s)=O(s^{l-1})\qquad(0\le t\le s\ \text{small}).
                                                                    \tag{S8}
$$
In fact the transport equation gives $A$ of transverse order at least $l$ in $(n,s)$, with leading homogeneous term $(s+i n)^l a_*(0,\phi)$ by $T$ at the curve. That term is harmonic in the two transverse variables. The analytic coefficients give $\mathcal D A$ of order at least $l-1$, since the principal transverse metric at $n=s=0$ is Euclidean. Therefore the first $A_0$ of (S4) has order at least $l$. Each subsequent step loses at most one order, by solving a noncharacteristic first-order transport equation with zero initial value and a second-order right side. These statements can also be read by taking successive normal Taylor coefficients at the initial surface. In $K_n(0,t,\phi;s)$ a derivative of a power multiplies the zero trace of $A_j$, and $(t-s)^j\partial_n A_j|_{n=0}$ has order at least $l-1$ for $j<l$. The convergent tail has the same bound, proving (S8).


## 3. A side density analytic on one complex side

Let $w$ be a real pair of Helmholtz solutions in the model collar
$0<n<R,\ -R<s<R,\ \phi$ on the full curve, smooth up to the bottom. Denote its ordinary Cauchy data by
$$
                    v=w|_{n=0},\qquad Q=w_n|_{n=0}.
$$
Here $w$ is the physical field with no radial conjugation. Write $[a,b]=a_1 b_2-a_2 b_1$, extended complex bilinearly when testing real pairs. Define
$$
 \begin{aligned}
 \mathcal C_a(s)={}&
  \int \mu(s,\phi)
       \left([a,Q]+\tfrac{\sigma}{2}[a,v]
                 +i\big([a,v_s]+\tfrac{\gamma}{2}[a,v]\big)\right)d\phi\\
 &+\int_{-R}^s\int \mu(t,\phi)
         [K_n(0,t,\phi;s),v(t,\phi)]\,d\phi\,dt .
 \end{aligned}                                                     \tag{S9}
$$
For sufficiently small $R$, this real-axis function is the continuous boundary value of a holomorphic function in a full upper half-disk about zero, bounded in a smaller half-disk.

Indeed integrate the skew Green identity for $\mathcal Y$ and $w$. At the bottom $n=0$ with outward normal $-\partial_n$ choose the sign giving the flux $[\mathcal Y,Q]-[\mathcal Y_n,v]$. There
$$
       \mathcal Y_n=i f'a+f A_n+\int_R^s K_n(0,s,\phi;\tau) f(\tau)d\tau.
$$
Integrating the $f'$ term by parts in $s$ cancels the $a_s$ term of (S6) and gives precisely the first line of (S9). Changing order in the base-point integral gives its second line, with positive sign. Thus $\int_{-R}^R \mathcal C_a(s) f(s)\,ds$ equals the negatives of the other face fluxes plus endpoint terms. There are no angular faces.

For $f(\tau)=1/(\tau-z)$, first with $z$ below the real axis, this represents the Cauchy integral of the density by terms holomorphic in $z$ through a disk about zero. To verify this last assertion, on the top and the two end faces the values of $\zeta$ stay at distance $\gtrsim R$ from zero in the closed upper half-plane by (S1). One may integrate from $R$ to each such $\zeta$ in that half-plane along paths avoiding a fixed disk of radius $cR$. For example take a circular arc followed by a radial segment. The same applies after taking a physical derivative, using the differentiated endpoint formula. The paths have uniformly bounded lengths, stay within $|\zeta-\tau|\le C R$, and the endpoint terms have real arguments $\pm R$. For small $R$ the kernel is analytic on all the needed sets. This gives the holomorphic expression $B(z)$ on the disk, equal to the lower Cauchy integral there.

It follows that
$$
      \frac{1}{2\pi i}\left(\int_{-R}^R\frac{\mathcal C_a(s)}{s-z}\,ds
                                  -B(z)\right),\qquad \Im z>0 ,
$$
has the asserted boundary values. Indeed the upper minus lower jump is $2\pi i$ times the density. This follows directly by subtracting the numerator at $\Re z$ and integrating the constant part explicitly. Smoothness of the density gives boundedness and continuity up to the middle of the real segment.

Two consequences will be used. If $\mathcal C_a$ vanishes on an open subinterval of the bottom of that half-disk, it vanishes throughout a real interval about zero, by reflection across the zero interval and analytic uniqueness. The same follows from
$$
            |\mathcal C_a(s)|\le C s^{-N}e^{-c s^{-p}}\quad
                   (0<s\ll1),\qquad c>0,\quad p\ge1 .             \tag{S10}
$$
Indeed a nonzero bounded holomorphic function on a half-disk has locally integrable negative boundary logarithm on the open diameter. Map a smaller half-disk to the disk by $((r+z)/(r-z))^2$ followed by a Möbius map taking a nonzero-value point to the center. The boundary change of variables has finite positive derivative in absolute value near zero. Rescale the modulus to be at most one, use the mean inequality for the logarithm on circles and apply Fatou's lemma to its negative. This proves the integrability and the contradiction to (S10).
