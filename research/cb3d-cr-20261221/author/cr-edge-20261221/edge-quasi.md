# A negative arm close to rotation at a quasianalytic rate

## J1. A physical obstruction with no angular analyticity assumption

Use the one-room circular mirror geometry with unit plane $e^{iz_{\rm phys}}$, $M$ reversing $x$, the entire circular seam of radius $b$ in $x=0$ and the usual smooth arms with $H(0,\theta)=H_u(0,\theta)=0$. In particular the entire plane $x=0,\rho>b$ is in the unbounded common exterior. Use no hidden-common-fluid gluing. Assume the angular oscillation on the negative arm satisfies, for some $c,C>0$,
$$
 \sup_{\theta,\theta'}|H(-s,\theta)-H(-s,\theta')|
       \le C\exp\!\left[-\frac{c}{s^{2/3}\log(1/s)}\right]
                         \qquad (0<s<s_0).                     \tag{J1}
$$

**Theorem J.** Under (J1) and the five-jet (E7), a physical mirror match is impossible. There is no complex sector or angular Fourier decay assumption. The common reference profile in (J1) can be arbitrary smooth. No power-series convergence is imposed on either arm.

More generally, without (E7), a match under (J1) gives the same two distinct leading transverse orders in each cosine channel as in CP2 of the single-rotational-arm argument. Consequently the formal conclusion of CP3–CP4 applies. In particular the complete Taylor series of the graph must be that of the confocal paraboloid $\rho^2=b^2+2 b x$. In this last inference one uses the formal all-order calculation of CP. The exclusion under (E7) below is direct and requires only (T3) from the local recurrence.

The proof uses the full $3\pi/2$ opening of the glued fluid at the negative arm. The change of transverse variables to a half-plane has exponent $2/3$. A flat solution with the two nearly zero real boundary values at the stated rate is forced to vanish. No analogue based solely on flatness at the tip is used.

## J2. A scalar corner lemma

Let $z=t+ix=r e^{i\phi}$. Suppose
$$
     D=\{0<r<r_1,\ |\phi|<\gamma(r)\},\qquad
                  \gamma(0)=3\pi/4
$$
with $\gamma$ smooth up to zero. Let $u$ be real, solving
$$
             \Delta u+V(t)u=0
$$
in $D$ with $V$ smooth near zero. Assume smoothness up to the open sides and that $u,\nabla u$ vanish to every order at the tip, uniformly in the closed sector. Suppose the traces on the two sides satisfy
$$
            |u|\le C\exp[-c/(r^{2/3}\log(1/r))].               \tag{J2}
$$
Then $u=0$ in a neighborhood of the tip in $D$.

First take a positive solution $p(t)$ of $p''+Vp=0$ near zero, for instance with data $1,0$ at zero. Write $v=u/p$. Then $\operatorname{div}(p^2\nabla v)=0$, so there is a real conjugate $v^*$ with
$$
               v^*_t=-p^2 v_x,\qquad v^*_x=p^2 v_t .
$$
The sector is simply connected. The conjugate has a common limit at zero by integration along the central ray and small angular arcs. Choose the limit zero, giving the same all-order flatness. The function $f=u+i v^*/p$ satisfies
$$
            \partial_{\bar z} f
                 =(\partial_{\bar z}p/p)\bar f .               \tag{J3}
$$
Indeed the two derivatives of $v^*$ cancel those of $v$ in $\partial_{\bar z}f$. Thus $\partial_{\bar z}f=A f$ with $A$ bounded measurable, using $A=0$ at the zeros of $f$.

### A conformal coordinate at the corner

We justify the only geometric regularity needed for straightening. The map $Z=i z^{2/3}$ on the indicated branch sends the sector near zero to the side above a graph $\Im Z=h(\Re Z)$ with $h(0)=h'(0)=0$ and $h$ of class $C^{2,\alpha}$ for any fixed $0<\alpha<1/2$. Indeed if $a=r^{2/3}$, the two boundary curves have horizontal components $\pm a(1+O(a^3))$ and vertical components $a^{5/2}$ times smooth functions of $a^{3/2}$. This follows from $\gamma(r)=3\pi/4+O(r)$ with smooth coefficients. The horizontal change has nonzero derivative, and the two vertical jets agree through order two. The $C^{2,\alpha}$ assertion follows by differentiating these formulas.

Here are details of a local conformal parametrization to fix the boundary scale. Dilate by a small factor in the argument and its inverse in the value, using $h_\delta(x)=\delta^{-1}h(\delta x)$ near zero and a smooth cutoff on $|x|\le2$. Its $C^{2,\alpha}$ norm tends to zero since the value and first derivative vanish at zero. Use the holomorphic Cauchy integral
$$
       \mathcal C g(\zeta)=\frac{1}{\pi i}\int_\mathbb R
                         \frac{g(t)}{t-\zeta}\,dt
                    \qquad (\Im\zeta>0)
$$
on real compactly supported data, with boundary value $g+i\mathcal H g$. For a fixed compact support the boundary transform is bounded in $C^{j,\alpha}$ for $j=0,1$ and the Cauchy integral and its first derivative for $j=1$ extend continuously to the closed upper half-plane with the corresponding uniform bounds. To recall a proof, the real part is the Poisson integral. For the boundary imaginary part subtract $g(x)$ in the symmetric principal value on $|t-x|\le1$, giving an integrable majorant $C |t-x|^{\alpha-1}$. The far part is bounded by the support and the supremum. For a difference at two centers distance $d<1/4$ apart, split at $|t-x|=2d$. On the inner interval subtract the value at each singularity separately. Each integral is $O(d^\alpha)$, including the constant difference times the bounded principal value over the displaced interval. On the complement use the difference of the kernels times $g(t)-g(x)$, bounded in integral by $C d\int_{2d}^\infty r^{\alpha-2}dr$. The subtraction of the same constant in the full principal-value difference has zero contribution. This gives the Hölder bound. Convergence to the boundary follows by the same local subtraction, and integration by parts commutes with one derivative. The uniform interior bounds also follow by the maximum principle and decay away from the support.

Solve for a real $g\in C^{1,\alpha}$ supported in $[-3,3]$ by
$$
                   g(x)=h_\delta(x-\mathcal H g(x)).
$$
This is a contraction on a fixed small ball. The support stays within the indicated interval since $\|\mathcal H g\|_\infty<1$. For the Lipschitz bound use the integral of $h_\delta'$ along the segment between the two arguments. Its $C^{1,\alpha}$ norm after composition is $O(\|h_\delta\|_{C^{2,\alpha}})$ on this ball by the chain rule and the preceding bounds. The fixed point gives a holomorphic map $\zeta\mapsto\zeta+i\mathcal C g(\zeta)$ whose boundary is precisely the graph. Its first derivative is uniformly close to one in the closed upper half-plane. Thus it is bi-Lipschitz there by integration along line segments and maps an upper neighborhood of the preimage of zero onto the desired side locally. For the latter assertion one can extend the map as a $C^1$ function across the real line by first-order reflection $F(x-iy)=2F(x)-F(x+iy)$, $y>0$, and use the real inverse function theorem. Boundary orientation chooses the upper side.

Undo the dilation and translate the real parameter to put the vertex at zero. Composing with the inverse of the power map gives a conformal parametrization $z=\Phi(\zeta)$ from a small upper half-disk with
$$
          |\Phi(\zeta)|\asymp|\zeta|^{3/2},\qquad
          |\Phi'(\zeta)|\le C|\zeta|^{1/2}.                     \tag{J4}
$$

### A real-boundary integrating factor

Pull (J3) to this half-disk. The coefficient becomes $(A\circ\Phi)\overline{\Phi'}$, bounded by (J4). On a smaller disk extend it to the lower half by conjugate reflection and cut it off by a real radial cutoff equal to one near the center, obtaining $B$ on the plane. Put
$$
              S(\zeta)=\frac1\pi\int_\mathbb C
                        \frac{B(w)}{\zeta-w}\,dA(w) .
$$
Then $S$ is bounded, Hölder continuous of every exponent below one, and real on the real axis. Indeed conjugate symmetry gives reality, and splitting the kernel difference at twice the distance $d$ between the points gives the local bound $C d(1+|\log d|)$. We have $\partial_{\bar\zeta}S=B$ in distributions by the Cauchy kernel identity. Thus
$$
                  F=e^{-S}(f\circ\Phi)
$$
is holomorphic on a small upper half-disk. To check the product with the merely bounded coefficient, mollify $S$ locally and use uniform convergence of the factors and local $L^1$ convergence of their $\bar\partial$ derivatives. This gives zero distributional $\bar\partial$ and hence holomorphy, also by mollifying the continuous product. The function $F$ is Hölder continuous up to the diameter, flat at zero uniformly in the closed half-disk, and its real part there satisfies
$$
             |\Re F(x)|\le C\exp[-c/(|x|\log(1/|x|))]           \tag{J5}
$$
for small real $x\ne0$. This is precisely where the real boundary value of $S$ and the exponent in (J4) enter.

## J3. Holomorphic uniqueness at the threshold

Choose a real smooth cutoff supported inside the diameter interval and equal to one near zero, and let $g(x)$ be the cutoff times $\Re F(x)$. It is compactly supported and Hölder continuous. The function $F-\mathcal C g$ has zero real part on an interval about zero and therefore extends holomorphically across it by Schwarz reflection. Along $\zeta=i y$, $y\downarrow0$, the Cauchy integral has the full asymptotic series with coefficients
$$
             d_n=\frac1{\pi i}\int_\mathbb R g(x)x^{-n-1}\,dx .
$$
Indeed expand the kernel by finite geometric division, using $|x-iy|\ge |x|$ and the integrability at every fixed negative power granted by (J5). Flatness of $F$ implies that these coefficients are the negatives of the Taylor coefficients of the holomorphic difference. Hence $|d_n|\le C R^n$ with fixed finite $R$, enlarged to be positive.

Set $h(t)=g(1/t)$ for real $t\ne0$ and $h(0)=0$. This function is zero near zero, continuous, and
$$
       |h(t)|\le C e^{-c |t|/\log(e+|t|)},\qquad
       \left|\int_\mathbb R h(t)t^n\,dt\right|
                              \le C R^{n+1}\quad(n\ge0),        \tag{J6}
$$
by the substitution $x=1/t$ in $d_{n+1}$. We prove that $h$ must be compactly supported.

Write $\widehat h(\xi)=\int h(t)e^{-it\xi}dt$ on the real line. Its derivatives at zero are bounded by the second estimate of (J6), so the formal Taylor series defines an entire function $P$ with $|P(\xi)|\le C'e^{R|\xi|}$. On the real line the first estimate gives
$$
       |\widehat h^{(n)}(\xi)|
           \le C_1 C_2^n n!\prod_{j=1}^n\log(e+j).
                                                                    \tag{J7}
$$
To see the bound, retain half the exponential for integration and bound the supremum of $t^n\exp[-c t/(2\log(e+t))]$ for $t\ge0$ by $(C n\log(e+n))^n$ for $n\ge1$. Indeed for $t=s n\log(e+n)$ with $s\ge1$, $\log(e+t)\le C\log(e+n)(1+\log s)$, and $s e^{-c' s/(1+\log s)}$ is bounded. For comparison with the displayed product use $\log(e+j)/\log(e+n)\ge j/n$ for $j\le n$, by concavity, and $n^n/n!\le e^n$. This proves (J7). The derivatives of $P$ satisfy the same type of bounds on every finite real interval by its Taylor series and the bounds on its coefficients.

For clarity here is the needed quasianalytic argument. On any finite interval containing zero apply it to $L=\widehat h-P$, with derivative bounds $M_n$ equal to the right side of (J7) with suitably increased constants. Then $\mu_n=M_n/M_{n-1}=C_2 n\log(e+n)$ is increasing and $\sum_{n\ge1}1/\mu_n=\infty$. The continuous function
$$
            b(x)=\sup_{j\ge0}|L^{(j)}(x)|/(e^j M_j)
$$
vanishes at zero. Continuity follows from the uniform tail estimate $e^{-j}$. If $b(x)\ge e^{-q}$ for a positive integer $q$, Taylor's estimate through derivative $q$ gives
$$
                 b(y)\le b(x)\exp(e\mu_q |y-x|).
$$
For $j<q$, bound the Taylor coefficients at $x$ by $b(x)e^{j+i} M_{j+i}$ and the order-$q$ remainder derivative by $M_q\le b(x)e^q M_q$. Divide by $e^j M_j$ and use $M_{j+i}/M_j\le\mu_q^i$. For $j\ge q$ the uniform tail suffices. A path from zero to a positive value of $b$ would therefore cross successive levels $e^{-q}, e^{-(q-1)}$ at distances at least $1/(e\mu_q)$. Taking first crossings gives disjoint intervals of infinite total length, impossible. Hence $\widehat h=P$ on the real line.

One can conclude compact support directly by Gaussian inversion. For $\delta>0$ integrate
$$
       \frac1{2\pi}\int_\mathbb R e^{it\xi-\delta\xi^2}P(\xi)\,d\xi .
$$
This equals convolution of $h$ with the unit-mass Gaussian of variance $2\delta$ by Fubini. For $t>2R$ shift the contour upward by $i S_0/\delta$, $S_0=(t-R)/2$. The entire growth bound justifies the shift by rectangular contours and bounds the result by
$$
    C\delta^{-1/2}
       \exp\!\left(\frac{-t S_0+S_0^2+R S_0+R^2/4}{\delta}\right).
$$
The exponent numerator is strictly negative. Letting $\delta\downarrow0$ proves $h(t)=0$. The downward shift handles $t<-2R$. Thus $g$ vanishes near zero. Now $F$ itself extends by Schwarz reflection near zero and must vanish by flatness. Equation (J3) and the nonzero integrating factor give $u=0$ near the tip. This proves the scalar lemma.

## J4. Applying the scalar lemma to the fixed plane wave

Assume a physical match. Then the real fluid union near the circle is covered by the two own exteriors and the fields agree on their overlap by equality of far fields, exterior uniqueness and the one-room assumption. The glued field is even in $x$ and has common smooth jets at the seam by the original smooth boundary regularity and agreement in the open exterior wedge. Its weighted version is $W=\sqrt{\rho/b}$ times that field, with $z=t+ix$ as above and $t=\rho-b$.

Write the two real angular bounds of this fluid as $\pm\alpha(r,\theta)$ about the central positive ray. Then $\alpha(0,\theta)=3\pi/4$. By (J1),
$$
      |\alpha(r,\theta)-\alpha(r,\theta_0)|
                  \le C'\exp[-c'/(r^{2/3}\log(1/r))]
$$
uniformly for any fixed $\theta_0$. Indeed $r=(s^2+H(-s,\theta)^2)^{1/2}$ with derivative in $s$ bounded away from zero, and $s/r\to1$ uniformly. Use the mean value theorem to compare the two inverse parameters and the angle formulas at that radius. Any fixed power loss from dividing by $r$ can be absorbed by a decrease of the positive exponential constant. Thus one can take
$$
      \gamma(r)=\alpha(r,\theta_0)
                  -2C'\exp[-c'/(r^{2/3}\log(1/r))]
$$
as a smooth rotational inner sector through the edge. All its circles, including the two sides at positive radii, lie in the true fluid. The field on those sides satisfies (J2) uniformly in $\theta$ because its trace at each actual wall is zero, the angular path length to that wall is bounded by $C r$ times the indicated exponential, and the physical gradients are uniformly bounded up to the wall. No estimate is assumed at an artificial completion inside the material.

For $n\ge0$ let
$$
        W_n(t,x)=\frac1{2\pi}\int_0^{2\pi}
                              W(t,x,\theta)\cos(n\theta)\,d\theta .
$$
The equation of any real linear combination of the components is the scalar equation of J2 with
$$
             V(t)=1+(1/4-n^2)/(b+t)^2 .
$$
There is no constant required uniformly in $n$ in the scalar lemma.

The two components in each channel are independent in the sector. Here is the physical argument, including the change necessitated by the approximate side traces. The plane $x=0,\rho>b$ is in the unbounded common fluid. By compactness of each full circle, complete fluid circles with $\rho>0$ connect the sector to the region outside a sufficiently large ball. Analytic interior continuation of the meridian equation therefore propagates a vanishing real component to that outer region. Removing the positive weight, the incident cosine coefficient is $i^n P_n(\rho)$ with $P_n$ real analytic and nonzero as a function. This follows by expanding $e^{i\rho\cos\theta}$ and using orthogonality of cosines. The first nonzero power occurs at order $n$, and only powers of the same parity occur. Taking $|x|\to\infty$ at fixed $\rho$ with $P_n(\rho)\ne0$ shows that the real projection annihilates $i^n$ because the scattered coefficient decays.

Thus the scattered cosine coefficient times $i^{-n}$ is real in the outer region. Multiplication by $\cos(n\theta)$, with the conventional factor two for $n>0$, reconstructs a regular outgoing Helmholtz solution there. Indeed this is just a bounded real projection by rotations and reflection of the scattered field in the exterior of the ball, preserving the equation, regularity also at the axis, and radiation. A real outgoing solution is zero there by the imaginary flux identity and Rellich. The total coefficient consequently equals the incident coefficient on the sector as well by continuation. But on its sides $\rho=b+r\cos\gamma(r)$ has derivative $\cos(3\pi/4)\ne0$ at zero. A nonzero analytic $P_n$ cannot have a flat restriction to this curve at the endpoint. This contradicts (J2) for the complex cosine coefficient, proving independence.

Each nonzero real combination now has finite order at the vertex. Otherwise its smooth common jets would be zero, giving the uniform flatness of the function and its gradient as required in J2, and hence an identically vanishing combination. Its leading homogeneous polynomial is harmonic in $(t,x)$, even in $x$, and has zero traces on the two limiting arms by (J2). The allowed orders are $j=2\bmod 4$, with the one-dimensional leading harmonic $r^j\cos(j\phi)$. By cancelling proportional leading coefficients if necessary, one obtains **two distinct** finite orders in every cosine channel.

Finally the Taylor coefficients of the wall are independent of angle at every order by (J1) and smoothness across the edge. Formal restriction to the two negative faces is zero to every order by the smooth physical traces, and this uses precisely those common coefficients. Equivalently one can substitute the rotational inner arms in the formal restriction since their difference has zero jet. Each projected meridian field obeys the same formal relations, including the zero formal trace on the reflected arm, with $1/4-n^2$ in place of $\partial_\theta^2+1/4$ on that channel. In particular the traces on the corresponding **positive** formal arms vanish too, by smooth Taylor substitution through zero. Only the formal identities are used in this last assertion.

Under (E7), the existence of a first nonzero order $j\ge6$ is already impossible. The earlier amplitudes are zero, the new one is nonzero, and the compatibility multiplier at order $j+4$ is
$$
      \sin(j\pi/4)\,\frac{j(j-2)(j+6)}
                     {120 b^2 (j+1)(j+3)}
$$
by (T3), hence cannot give zero. We have just proved the existence of such an order even in the single channel $n=0$. This contradiction proves the main assertion.

Without (E7), all the formal inputs for CP3–CP4 are now available for every $n$, namely the common rotational jets, the exact meridian equation and two distinct finite orders per channel. Those calculations use no further equality of the real graph with its Taylor series. They give the stated confocal-jet conclusion with precisely their original scope. This argument does not identify a merely smooth angularly varying arm with an exact rotational germ, nor does it settle the general three-dimensional uniqueness problem.
