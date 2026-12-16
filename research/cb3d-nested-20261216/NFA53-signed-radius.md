# NFA53-6. Uniform cancellation of the second signed radius term at the real outgoing end

Use any one true body $D$ with the exact coefficient-one incident wave. This includes the whole exterior of $A$ or of $B$ under a match. Put $s=w-1$, $\alpha=1+t e^{i\theta}$, $n=e^{i\theta}$. At regular values off the axis define the whole signed inverse sum
\[
 Z_D(t,\theta)=k\!\!\sum_{w(\rho_i,z_i)=\alpha}
          \operatorname{sgn}\det D_{(\rho,z)}w(\rho_i,z_i)\,\rho_i^2.
\]
Then, **uniformly over all such directions and values as $t\downarrow0$**,
\[
 \boxed{\quad Z_D(t,\theta)
         =\frac{\mathscr P}{4\pi^2 t^3}+o(t^{-2}),\qquad
 \mathscr P=\frac{2k^2}3\int_{\mathbb S^2}(1-\mu)|f|^3d\omega.\quad}      \tag{1}
\]
Here $f$ is the outgoing spherical coefficient of $U-p$ as in NFA53-2. No angular lower bound or monotonicity of its modulus is required, and one need not stay a prescribed distance from any fold.

In particular the density of the exterior stress $\mathcal S_W$ of NFA53-1 at such values obeys
\[
                 4\pi^2 n^t\mathcal S_W n+\mathscr P/t^3
                                  \ \ge\ -o(t^{-2}) .                 \tag{2}
\]
After multiplication by $t^2$ the left side tends to zero in $L^1(d\theta)$ through almost every radius, with estimates below. A finite shell contribution to $Z$ does not affect either order of (1).

## 1. Compact truncation and the signed boundary count

In the outer region write $R$ for distance to a fixed axial origin, $x=1-z/R\in[0,2]$, $\tau=x(2-x)$, $v=1/R$. The convergent compact-source expansion gives
\[
           s=e^{ikRx}Q(v,x)/R,\quad
           Q(v,x)=f(x)+v f_1(x)+O(v^2),\qquad
           2ik f_1=(\tau f')'.
\]
The function $Q$ is real analytic in $(v,x)$ near the closed segment $v=0$. This follows by expanding the compact-source kernel with its outgoing phase removed for small $v$, with rotational invariance giving analytic dependence at the two poles via even transverse radius. The equation for $f_1$ follows by inserting the outgoing expansion in Helmholtz. The forward coefficient $f(0)$ is nonzero by the optical identity. Fix $R_0$ sufficiently large for all these expansions and with $s(R_0,0)\ne0$.

The signed weighted sum in $R<R_0$ stays bounded uniformly as $t\to0$ away from critical values and the artificial cut image. Use the degree proof of NFA53-4 on the region $R<R_0$ to the right of a fixed vertical radius. Close the vertical line by the circular arc at $R_0$, and set $w=0$ inside the body. The winding cost of that arc stays bounded uniformly: the analytic arc has $w-1$ not identically zero, hence near each of its finitely many zeros some finite derivative of a real component is nonzero. Rolle's theorem and the half-plane variation argument of NFA53-4 bound the winding on these portions, with a direct distance bound elsewhere. Likewise $w$ cannot be identically 1 on a vertical fluid interval. A finite endpoint would have zero trace, and on a complete vertical line the positive end has nonzero forward coefficient. Thus finitely many derivative boxes bound the winding of the vertical part uniformly for targets near 1. Integration of the degree against $2k\rho\,d\rho$ proves the compact bound. No assertion is made about the separate absolute multiplicities.

In the rectangle $R>R_0$, $0<x<2$, let
\[
                H_t=\{(R,x):|s|>t\},\qquad \psi=\arg s
\]
and orient its boundary using $dR\wedge dx$. Work first with regular levels $t$ including transversality to the edges, regular target values, no inverse on a rectangle edge and transversal crossings of the angular cut on the edge $R=R_0$ if present. These restrictions exclude a null set of choices by smoothness, Sard's theorem and the regular-value conditions for the restrictions to edges. Since the change from $(\rho,z)$ to $(R,x)$ reverses orientation and the outward direction of a level arc points toward decreasing $|s|$, the signed angular crossing count on the positively oriented level arcs is exactly the sign of $J=\det D_{(\rho,z)}w$. Each crossing carries weight $k\tau R^2$. The edges $x=0,2$ have zero weight. On $R=R_0$ all crossing contributions are uniformly bounded. Indeed the derivative of the phase there has numerator $\Im(\bar s\,s_x)$, analytic with finitely many zeros unless identically zero. At zeros of $s$, factor the finite real powers of $x-x_j$ to see finite phase variation on each side. Thus the arc has finitely many monotone pieces of finite phase variation, or constant angles off its zeros, which are avoided for generic cut choices.

On the phase circle let $B_\theta(u)=\pi-((u-\theta)\bmod 2\pi)$, a bounded mean-zero sawtooth with jump $2\pi$ at the cut. Integration by parts on the closed contours yields
\[
   2\pi Z_D(t,\theta)
    = k\int_{\partial H_t}\tau R^2\,d\psi
      -k\int_{\partial H_t} B_\theta(\psi)\,d(\tau R^2)+O(1).          \tag{3}
\]
Only the circle-valued phase on the superlevel is needed. In particular the operation does not choose a global single-valued phase. Along a full closed contour the sawtooth has precisely the jumps at its angular crossings. The stated orientation makes the signed sum in (3) positive when $|s|$ decreases radially and $\psi$ increases along the outer arc.

## 2. Uniform smallness of the sawtooth term at order $t^{-2}$

On a closed angular interval where $|f|>0$ the part of the level at large $R$ is a single graph
\[
             R_t(x)=|f(x)|/t+O(1)
\]
with uniform estimates after any fixed number of angular derivatives. This follows from $tR=|Q(1/R,x)|$ by the implicit function theorem. All level portions with $R$ bounded independently of $t$ contribute $O(1)$ to the sawtooth integral on the intervals considered here. To justify this last bound and the estimate near zeros, use the following root bounds.

* Along fixed $x$, the number of roots of $v^2|Q(v,x)|^2=t^2$ in $0<v\le1/R_0$ is bounded uniformly. At a given $x_0$ if $Q(v,x_0)$ is not identically zero in $v$, some derivative in $v$ of positive order of $v^2|Q|^2$ at $(0,x_0)$ is nonzero. Otherwise factor out the smallest power $(x-x_0)^m$ of its vanishing in $Q$, so that the remaining analytic factor is not identically zero in $v$ on the line. Apply the same derivative argument to this remaining factor with the level divided by $|x-x_0|^{2m}$ in the squared equation. There are no positive-level roots at $x_0$ in this latter case. Rolle's theorem, a finite cover and a sufficiently large initial $R_0$ give the asserted uniform bound.
* Near any zero of $f$, for each fixed $R\ge R_0$ the number of angular roots of $|Q|^2=t^2R^2$ is bounded uniformly by the finite order of the zero of $|f|^2$ and the same derivative argument. On intervals away from those zeros, $|Q|$ is bounded below at large enough fixed $R$ so the compact part for $t$ small can only occur closer to the original zeros. More precisely fix small neighborhoods of all zeros where the angular derivative argument holds and take $R_0$ large enough that $|Q|$ is uniformly bounded below on the complement. The compact part on those neighborhoods has bounded variation cost by the two root bounds, and on the complement it is empty for $t$ small.

Indeed on the level $|d(\tau R^2)|\le C(R\,|dR|+R^2|dx|)$, and integration of each of these positive measures counts the respective projected roots with multiplicity. If $|f|\le\delta$ in smaller neighborhoods of its finitely many zeros, the level there has $tR\le\delta+C/R$, hence $R\le C(\delta/t+t^{-1/2})$. The two root bounds show the entire contribution there to $t^2$ times the variation is at most $C(\delta^2+t)$, with $C$ independent of the smaller neighborhoods.

Away from these small neighborhoods, on the large graph the normalized weight $t^2(\tau R_t^2)'$ is bounded with a bounded first derivative. The phase equals $kx|f|/t+O(1)$ with two derivatives. The function $x|f|$ has only finitely many stationary points on the remaining compact intervals. Otherwise $x^2|f|^2$ would be constant by analyticity, impossible from its zero at 0 and nonzero values nearby. On closed intervals away from those points integrate by parts with the bounded periodic primitive of $B_\theta$, using that the phase derivative is bounded below in magnitude by $c/t$ and its second derivative is $O(1/t)$. The result is $O(t)$ uniformly over $\theta$. The small neighborhoods of the stationary points have arbitrarily small cost by the bounded weight. First letting $t$ tend to zero and then shrinking the stationary and zero neighborhoods gives
\[
             t^2\int_{\partial H_t} B_\theta(\psi)\,d(\tau R^2)=o(1)
\]
uniformly. The estimates on compact parts apply also after subdividing the angular intervals.

## 3. Cancellation in the smooth flux

The first integral in (3) by Stokes is
\[
 \int_{H_t}\left[
       2kx R^2+2R\tau\Im(Q_x/Q)-R^2\tau'\Im(Q_R/Q)
                 \right]\,dR\,dx .                                  \tag{4}
\]
Here $2\tau-x\tau'=2x$. There is no phase singularity in the superlevel. The last term is $O(t^{-1}\log(1/t))$ in absolute integral since $|Q_R|\le C/R^2$, $|Q|>tR$, and $R\le C/t$. For the middle term set $u=tR$. After multiplication by $t^2$ its integrand is bounded by $C$ and supported in a fixed bounded $u$ interval. Dominated convergence gives the limit
\[
                     \int_0^2\tau\Im(\bar f f')\,dx .
\]

For the first term put $a=|f|$, $g=\Re(\bar f f_1)$. For each $x$ with $a>0$,
\[
 \int_{tR_0}^{\infty} u^2\mathbf 1_{\{|Q(t/u,x)|>u\}}\,du
                    =a^3/3+t g+o(t).
\]
Indeed only the moving upper endpoint at $u=a+t g/a^2+O(t^2)$ contributes to first order, since possible changes near $u=0$ are confined for fixed $a>0$ to $u=O(t/a)$. A uniform bound for the difference quotient follows because changes from the interval $(0,a)$ require $u|u-a|\le Ct$ or $u<tR_0$. When $a\le C_0\sqrt t$ the changed integral is $O(t^{3/2})$. When $a>C_0\sqrt t$, split at $a/2$ and bound it by $O((t/a)^3+ta)$, choosing $C_0$ sufficiently large. Thus dominated convergence applies in $x$. The coefficient of $t^{-2}$ in (4) is exactly
\[
 \int_0^2 [2kx\Re(\bar f f_1)+\tau\Im(\bar f f')]\,dx
  =\int_0^2 [x\,\tau\Im(\bar f f')]'dx=0.
\]
This uses the full single outgoing transport $2ikf_1=(\tau f')'$ at the remote end. The coefficient of $t^{-3}$ after multiplication by $k/(2\pi)$ from (3) is $k^2\int_0^2 x|f|^3dx/(3\pi)=\mathscr P/(4\pi^2)$. This proves (1) for the generic choices. At any fixed nonzero sufficiently small $t$ and regular value off the axis all the physical inverses lie in a compact subset, with ordinary smooth local inverse charts. Hence the signed sum is continuous there. The uniform estimate extends from generic approximants including across accidental intersections of the artificial cut.

## 4. Directional stress

Write $n^t\mathcal S_W n=E_{nn}-Z_D$ with
\[
 E_{nn}=\sum_i \rho_i\,|\nabla |s||_i^2/|J_i|\ge0 .
\]
This proves (2). For almost every small $t$, change of variables and coarea give
\[
       t\int_0^{2\pi} E_{nn}(t,\theta)\,d\theta
                 \ \le\ \int_{\{|s|=t\}}\rho|\nabla |s||\,d\ell .
\]
The inequality allows critical points omitted in the inverse charts. In the compact part the right side is bounded by integrating $\operatorname{div}(\rho\nabla |s|)\ge-C\rho$ on $\{|s|>t\}$, which follows by differentiating the modulus there and using smooth bounded derivatives and regularity on the axis. The level gives the negative outward flux, and all other boundaries have bounded flux. In the distant part $|\nabla |s||\le C/R^2$ from the single outgoing expansion, and
\[
       \rho|\nabla |s||\,d\ell\le C(|dR|/R+|dx|)
\]
since the angular metric is $R\,|dx|/\sqrt\tau$ and $\rho=R\sqrt\tau$. The two root bounds near the zeros and the single large graph away from them give total $O(1+|\log t|)$. On the latter graph, $|R_t'|/R_t$ is bounded on each fixed compact interval avoiding the zeros. Thus $t^2 E_{nn}\to0$ in $L^1(d\theta)$ along the asserted radii.

The expansion does not hold by this reasoning with an additional incoming spherical wave. Then $Q$ contains a second, rapidly rotating radial term, the amplitude derivative bound fails, and the distinct cubic coefficient of NFA53-3 is already visible at the level of the energy potential. The estimate includes possible angular zeros in the real pure experiment. It imposes no sign on the smaller oscillatory corrections or on finite-radius shell contributions.