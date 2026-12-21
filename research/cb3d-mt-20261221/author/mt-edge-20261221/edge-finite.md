# Quantitative finite-order test for a single real jet

Author extension of edge-critical.md, same symbols, same physical experiment. Only a test for a finite block of (9) is proved here. It gives no existence or exclusion of a terminal material by itself.

## Bound

Consider a fixed material or a compact family of pairs as in edge-critical.md §1, with a common crossing, tangent wedge and common constants in (A1), all in a bounded set. Compactness here means smooth convergence of embedded walls in local parametrizations with the side fixed, and all limits remain admissible with the given wedge exposed to the unbounded common component. Assume uniform smooth bounds up to each true wall for the two physical solutions on bounded subsets. These follow for the compact families just described by the fixed-frequency exterior solution estimates explained in edge-moments.md. The constants below may depend on the family, on $K,\delta$, and on the normalization $L\ge1$ fixed in advance.

Let $V=\Re[\eta(U_A-U_B)]$, $V_n$ its degree-$n$ Taylor homogeneous polynomial at zero in the common wedge, $a_n=[n\log(e_0+n)]^{1/\alpha}$ for $n\ge1$, and use
$$
 \epsilon_N=\max_{1\le n\le N}
 \frac{\sup_{|\theta|=1,\ \theta\in\mathbb R^3}|V_n(\theta)|}{(L a_n)^n}.
$$
The constant term is zero. Put $H=N$ if $\epsilon_N=0$, and
$H=\min(N,\max(1,\log(1/\epsilon_N)))$ otherwise. Then
$$
 \|F_A-F_B\|_{L^2(S^2)}
       \le C [\log(e_0+H)]^{-c},\qquad C,c>0 .                    \tag{B1}
$$
For the mirror pair one may instead take
$$
 \epsilon_N=\max_{1\le n\le N,\ a+b=n-1}
   |J_{ab}|/[n!(La_n)^n] .                                        \tag{B2}
$$
In fact even $x$ derivatives cancel, and an odd $x$ derivative of order $2q+1$ reduces by $(-\partial_t^2-\partial_s^2-K^2)^q$ to twice the prescribed data. The sum of absolute multipliers is bounded by $2(2+K^2)^q$, all indices have total order at most $n$, and $\sum_{|\beta|=n} n!/\beta!=3^n$. Thus (B2) controls the preceding polynomial norm upon enlarging $L$ by a fixed factor. These weights are equivalent up to an exponential factor in $n$ to the weight (10) for Taylor coefficients, since $n^n/n!\le e_0^n$.

## Finite scales in the cap argument

It suffices to treat $H$ large. Keep the scales and estimates of edge-critical.md §§2–3 through (A6). In the Taylor comparison of the caps $d_j$, only degrees $l\le\epsilon_1 n_j$ are used. If $\epsilon_1 n_j\le N$ then the sum of the corresponding true terms on the real ball $|X|\le a_1r_j/4$ has absolute value at most $C\epsilon_N$. Indeed choose $\epsilon_1\le1$ and decrease the fixed shrink if necessary to ensure $La_l|X|\le1/2$ for such $l$. The coefficient tails in the telescoping estimate and the higher terms of the analytic caps are unchanged. Hence, with $\Psi(r)=r^{-\alpha}/\log(1/r)$ on a sufficiently small interval, for fixed $c_0,c_1>0$,
$$
 \sup_{E\cap B_r}|V|\le C(\epsilon_N+\exp[-c_1\Psi(r)]),
                \qquad \Psi(r)\le c_0 N.                        \tag{B3}
$$
Here take the largest index $j$ with $r$ in the chosen shrink of $r_j$. Then $n_j\asymp\Psi(r)$ and $c_0$ can be chosen to ensure precisely the order restriction above. All constants from the cap proof are uniform. The order bound need not extend beyond $N$.

## Transfer to a fixed real ball

Use (A8)–(A9) and the tube in edge-critical.md §4, with $D$ fixed and large. A small complex shift
$$
           X=z e+z^3\xi,\qquad |\xi|\le b_0
$$
preserves the Green construction uniformly. In fact at the tube boundary and on the unshifted segment the distance of $Q$ from the cut $(-\infty,0]$ is at least $4|z|^4$. For $\Re Q\ge0$ this follows from the factorization there. For $\Re Q<0$ one has $|v|\le\sigma|y_0|$ and $|d|\le\sigma|y_0|$, hence $|d|\ge2|z|^2$ by distance to the disk, and $|\Im Q|=2|d|\sigma|y_0|\ge 8|z|^4$. The shift changes $Q$ by at most $C|z|^4 b_0$ since both source and target are at distance $O(|z|)$ from zero. For each $w$ the same tube works for all such shifts and for nearby $w$ after decreasing $b_0$ once. The analytic continuation is single-valued on the specified parameter domain by the common real starting germs on overlapping tubes.

Write $\mathcal V$ for this local continuation. With a sufficiently large fixed integer $p$, uniformly in $\xi$,
$$
 f_\xi(w)=(1+w)^{-p}\mathcal V(z e+z^3\xi)
$$
is bounded in $\Re w>0$. Indeed the tube estimate with only bounded $V$ costs a fixed power of $|z|^{-1}$, and $|z|^{-1}\le D+|w|^{1/\alpha}$. For $W_0\le|w|\le H$, with $W_0$ large and fixed, the bound improves to
$$
      |f_\xi(w)|\le C\exp[-c|w|/\log|w|].
$$
This follows from (B3) at $r=2|z|$ including interior gradient estimates. Here $\Psi(2|z|)\asymp |w|/\log|w|$, so the scale condition in (B3) holds after increasing $W_0$, and $\epsilon_N\le e^{-H}$.

Map the disk to $\Re w>1$ by $w=1+(1+\zeta)/(1-\zeta)$. The same circular mean bound as in edge-critical.md §4 controls the mean of $\log(C_0/|f_\xi|)$ on the boundary by its value at $w=2$, with $C_0$ larger than the uniform bound. If $f_\xi(2)=0$ the desired estimate is immediate. Otherwise the contribution on $w=1+iy$, $2 W_0<y<H/2$, is bounded below by
$$
       c\int_{2W_0}^{H/2}\frac{y}{\log y}\frac{dy}{1+y^2}
                  \ge c'\log\log H-C'.
$$
Taking all real $\xi$ in the small ball at $w=2$ proves $|V|\le C(\log H)^{-c}$ on a fixed real interior ball. This argument is only along the bisector, without assuming any oblique line has the critical bisector angle.

## Outgoing flux and uniformity

Propagate the real bound to a fixed sphere of radius $R$ enclosing the family with a collar. For each pair take a finite chain of balls in $E$ from the fixed ball to the sphere and cover its collar by such chains, with positive clearance. The same chains serve nearby pairs by compact inclusion and connection to infinity outside the large sphere. A finite subcover supplies uniform constants. To see the propagation estimate explicitly, $e^{Kq}V(X)$ is harmonic in four real variables. Its normalized squared $L^2$ ball averages at a center with $q=0$ are sums of nonnegative multiples of even powers of the radius by orthogonality of homogeneous harmonic terms. They are log-convex in the log radius by Hölder. On balls with radii $r,2r,4r$ the middle average is bounded by the geometric mean of the inner and outer averages. The harmonic mean formula bounds the supremum and first derivative on a slightly smaller ball by a fixed multiple of the square root of the middle average, using its radius as a fixed constant. Subdivide the paths to use such overlapping balls, retaining a positive power of the initial smallness in finitely many steps. This gives
$$
      \|V\|_{C^1(S_R)}\le C(\log H)^{-c'}
$$
for some $c'>0$. Let $Z=\eta(U_A-U_B)$. Its imaginary part and first derivatives have a fixed uniform bound on the sphere. Green's identity in a spherical shell and the outgoing FF4 convention give
$$
 \frac{K}{(4\pi)^2}\|F_A-F_B\|_2^2=
 \Im\int_{S_R}\overline Z\,\partial_r Z
 =\int_{S_R}( V\,\partial_r\Im Z-\Im Z\,\partial_r V).
$$
Indeed the incident parts cancel, and the outgoing radial derivative has leading term $iK$ times that of the field by differentiating the outgoing spherical Green representation outside a fixed sphere. This proves (B1). A uniform positive lower bound for the far-field discrepancy would therefore bound $H$ above for this family. The estimate does not supply such a lower bound.

All constants are finite but family-dependent. The assumption of a *common* (A1) is needed for the quantitative conclusion proved here. No lower bound on the separation of the two materials has been converted into a lower bound on their far-field difference.
