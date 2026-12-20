# Real auxiliary poles on finite smooth mirror pairs

HM author theorem. It uses the full-space reduction in guide-pole.md and guide-plane.md, the threshold coupling proved in hm95-disk.md or mirror-hm95.md and the transfer in rooms-oblique-step.md. See also oblique.md for the independent physical implication. A real pole means a nonzero **outgoing complex** solution at a real positive frequency. It concerns the derivative problem (O2). It is not a pole of the sound-soft exterior scattering operator.

**Theorem.** With the mirror and half-turn conventions of ports.md there are finite legal $J$-even bodies with one hidden chamber, an orthogonal exposed crossing, compatible outer jets of all orders and no open wall patch invariant under a nonzero infinitesimal rigid motion, for which the full (O2) kernel at the prescribed frequency has complex dimension one. Both the height and frequency are finite for each choice. In unscaled disk coordinates $k_j\to\rho_2$, the primitive spaces of these bodies satisfy
$$
  \sup_{d'\in S^1}\left|\frac{\operatorname{dist}_{L^2(D)}
      (e^{ik_jd'\cdot u},\mathcal B\ker)}{\sqrt{\pi}}-
                    \sqrt{1-J_1(\rho_2)^2}\right|\to0 .               \tag{L11}
$$
Hence none of the sufficiently late choices can match, even if the remaining housing is redesigned subject only to the restriction of oblique.md §1. This latter exclusion does not require $J$. There are also smooth examples with auxiliary poles on the strict upper side of the real axis. For those examples the pole frequency is complex and is not used as a physical frequency.

## 1. Actual graphs

Take $D=\{r<1\}$, $b=2$, $P(u)=y^2+2z^2$. Use a smooth real $J$-even nonradial $h$ supported in $r\le r_0<1/2$ with $h_{12}\ne0$, for example $(1+P+z/4)\exp[-1/(r_0^2-r^2)]$ inside, zero outside, with $r_0$ small enough that $\phi_1\phi_2$ has one strict sign there. Choose the large but finite $L=H+\ell$ and a real crossing rectangle from (L9), in the actual coordinates $(k,t)$. Put $c_t=L+t h$. Fix this entire rectangle **before** thinning the sleeve. The letter $H$ in $L$ is a length. Write $\mathcal H$ for the hidden fluid here.

Use $0<\delta<1/10$, $a=1-\delta/2$ and $Q=P/32$. Set $C=L+10$ and use the upper face
$$
   g=C+Q+\sqrt{4-r^2}\qquad(0\le r<2).
$$
Let $g_-=C+Q-\sqrt{4-r^2}$. The lower face $f$ is as follows. Near the two rims use
$$
  F_o=\tfrac12(r^2-1)(1+Q E(r-1)),\qquad
  F_i=\tfrac1{2a}(a^2-r^2)(1+Q E(r-a)),
\quad E(s)=
  \begin{cases}\exp(-|s|^{-1/3}),&s\ne0,\\0,&s=0.\end{cases}
$$
Use the ordered list of formulas
$$
               c_t+\delta Q,\quad F_i,\quad F_o,\quad g_- .
$$
Use the first at zero and replace each formula by its successor once, by smooth convex interpolation on the following disjoint closed intervals in $r$, in order:
$$
  [1-\delta,1-3\delta/4],\qquad
  [1-3\delta/8,1-\delta/8],\qquad
  [5/4,3/2].
$$
Use the increasing cutoff $e^{-1/s}/(e^{-1/s}+e^{-1/(1-s)})$ in the affine coordinate $0<s<1$, extended by constants. In particular $f$ has exactly the two zeros $a,1$ with radial derivatives $-1,1$. It is negative only in between, strictly above $-\delta$ in that annulus, and $g>|f|$ everywhere in the open footprint. These inequalities follow term by term on each interpolation interval, using $|t|\|h\|_\infty<1$ and $L>5$. On $\bar D$ the estimates (39) hold with $\epsilon_j=\delta$ and $H_t=L$.

## 2. Legality and physical checks

Take the open interval $f<x<g$ at each $r<2$. This is the image of the open ball of radius 2 by
$$
   (\xi,u)\mapsto\left((f+g)/2+
                    \frac{g-f}{2\sqrt{4-r^2}}\,\xi,\ u\right).
$$
Near $r=2$ the coefficients are $C+Q,1$, so they extend globally by those very functions and define a diffeomorphism. This proves the assertions about material, boundary and own infinity including the fold. The two smooth rim jets are paraboloids, so the parabolic-coordinate solutions of geometry.md give compatible outer jets (replace the frequency term by $k^2 t_1/4$ in that ODE). The flat changes are nonzero. Since the real root has $t\ne0$ by (L9) and the small choice of rectangle, the cap breaks reflection in $z$ and the planar half-turn, while retaining $J$. On the annular disk formula $c_t+\delta Q$ outside the support of $h$, the unequal quadratic coefficients already restrict any disk symmetry to the separate coordinate reflections and their products. The one surviving reflection fixes the specified direction $e_z$. This does not assert a convergent physical field with those jets.

Here are details ruling out local symmetries. Tangency of a rigid field $A+\omega\times X$ is an analytic identity in each open formula region, hence propagates throughout its connected region. On the upper and final lower formulas it propagates to the whole sheared sphere. A rigid flow tangent there preserves the bounded solid, its centroid and its covariance matrix. In the coordinates centered at the centroid the covariance is diagonal with $y,z$ variances equal, and $x$ variance larger by the positive variance of $Q$ in the ball (all mixed terms vanish by parity). Only rotation about the centroidal $x$ line could remain and $Q$ forbids it. On an open patch of $x=L+\delta Q$ tangency forces the field to vanish. Indeed on $x=c+A_1y^2+A_2 z^2$ with $A_i>0$ the cubic terms first kill $\omega_y,\omega_z$ and the quadratic mixed term kills $\omega_x$ if $A_1\ne A_2$. The remaining coefficients kill all translations. On each of the two rim models the limiting jets at its own circle are those of a circular paraboloid. Tangency to every order there implies tangency to that polynomial paraboloid by analyticity. The same comparison with equal nonzero coefficients leaves only rotation about $x$, excluded by the angular variation of $Q E$. This argument uses each side of the rim separately. On the inner support of $h$ the limiting jets at $r_0$ force tangency to the anisotropic paraboloid. On each open interpolation region use analyticity up to, but excluding, its endpoints. At an endpoint all jets equal those of the adjacent analytic formula there. They force tangency on an open part of that adjacent formula. Thus no open patch carries a nonzero rigid field.

As in geometry.md, at $r<a$ there is common fluid $-f<x<f$ enclosed by the overlap ring $a<r<1$. At $r>1$ the corresponding middle interval connects to infinity through $r=2$. The two outside intervals at each radius connect directly to infinity. Thus exactly $\mathcal H=\{r<a,-f<x<f\}$ is hidden and $I=\{x=0,r<a\}$ has area $\pi a^2$. The overlap is $a<r<1,\ f<x<-f$. In particular
$$
 |\mathcal H|=2\int_{r<a}f\,du\ge 2\pi(1-\delta)^2(L-1),
 \qquad |A\triangle MA|=2\int_{r<2}(g-|f|)\,du .
$$
The last integral has a positive lower bound on $r<1/2$ alone. The separating annulus has positive width $\delta/2$ at each member. Graph formulas for the room faces are exactly as in geometry.md, with the disk now bounded by $r=a$ and the negative outer rim by $r=1$. In particular $L_f$ of oblique.md is present, the exterior plane off the closed unit disk belongs to $E$, and the graph extends smoothly through the outer rim.

There are actual Dirichlet levels near $k^2$ in both $\mathcal H$ and the full difference room $Q_{\rm room}=O\cap G_A$ (the polynomial $Q$ above is unrelated). One has to check this after rounding the sleeve. Both contain the cylinder $0<x<L-1,\ r<1-\delta$. For an elementary two-sided spectral check use instead a variational **residual** on this cylinder. Fix a smooth nonzero cutoff supported in $1/4<x/L<3/4$, normalized in $L^2(dx)$ by scaling. Multiply it by the second radial Dirichlet function of $r<1-\delta$, also normalized, extended by zero. This function lies in each form domain. Inside the cylinder its volume residual is $O(L^{-2}+\delta+|k^2-\rho_2^2|)$ in $L^2$. The side derivative load has bounded $L^2$ norm. At those heights both rooms have no points with $r\ge a$ since their positive part lies below the positive cap over $I$. Zero-extend any unit energy test and integrate its radial derivative from $1-\delta$ to $a$ at these heights. The trace at $1-\delta$ has $L^2$ norm at most $C\sqrt\delta$. This bounds the entire residual in the dual of the energy norm $\int(|\nabla v|^2+|v|^2)$ to power $1/2$. By the Dirichlet expansion the infimum of $|\lambda-k^2|/\sqrt{1+\lambda}$ is bounded by this residual for a unit volume vector. Hence a level lies within $O(L^{-2}+\sqrt\delta+|k^2-\rho_2^2|)$ for large $L$ and small $\delta$. The same proof with any fixed number of disjoint scaled cutoffs gives that many levels with multiplicity, by taking a vector in their span orthogonal to any smaller spectral subspace. The trials are $J$-even, so those levels may be taken in the even subspaces. There is no claim of equality to $k^2$ for either room spectrum.

## 3. Crossing and the omitted datum

By guide-plane.md the limiting problem has a full one-dimensional kernel and locally just one analytic branch crossing the real axis. Its imaginary part changes sign. Apply (41) and §8 of rooms-oblique-step.md in the **whole space** on each fixed crossing rectangle. For sufficiently small $\delta$ the determinant has nonzero winding on the real rectangle boundary, hence an actual zero for real $k,t$ inside. By using arbitrarily small rectangles around the crossing and successively smaller $\delta$ obtain real choices converging to the given step crossing. By §6a there, the whole kernel is eventually one-dimensional, with primitive line converging to that of the step pole. It is $J$-even since the limiting mode has nonzero radial component and the construction preserves $J$. The same determinant convergence on a small circle in the strict upper half-plane, at a nearby fixed real $t$ giving an upper pole, preserves a pole there by the argument principle.

Now choose one real crossing for each of the large lengths of (L9), in each case with $\delta<L^{-4}$, frequency error below $L^{-3}$ and error in (59) below $1/L$. This is possible by the fixed-length assertions. Equations (59) and (L10) prove (L11). Rescale from dimensionless frequency $k_j$ to the given $k_{\rm phys}>0$ by multiplying coordinates by $k_j/k_{\rm phys}$ and rotating $e_z$ to $d$. With the same incident coefficient the FF4 far field is multiplied by this length factor and composed with the inverse rotation. This follows directly from the outgoing expansion. The relative disk distance is unchanged, since the surface measure is multiplied by the length factor squared and the primitive is a total-field amplitude. Thus the exclusion applies at the exact physical input, including the frequency and direction specified before the construction.

The outgoing pole calculation now passes a test at which all the earlier flat-cap steps had failed. The next condition fails quantitatively on this same family. No conclusion about arbitrary cap reshaping follows just from these particular poles.
