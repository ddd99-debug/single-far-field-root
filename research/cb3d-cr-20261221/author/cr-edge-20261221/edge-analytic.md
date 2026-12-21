# Through the circular edge when the exposed graph is analytic

## Theorem A

Use the circular geometry of Theorem E, including reflection in $x=0$ and the right-angle opening in $E$. Assume $h=h(u,\theta)$ on the positive arm is jointly real analytic **at** the whole edge, meaning restriction from a real analytic germ on a neighborhood of $\{0\}\times S^1$. Only the positive arm enters this hypothesis. Its value and first $u$ derivative vanish at $u=0$. Angular dependence is allowed. In particular the graph can have (E7) as its first five coefficients and arbitrary higher analytic terms.

For the actual exterior field $W=\sqrt{\rho/b}\, Z$ of Theorem E, the following are equivalent.

1. Every resonance in (E3)–(E5) is compatible for the physical amplitudes. Equivalently the expansion is free of logarithms to all orders.
2. The restriction from $E$ admits a real analytic Helmholtz continuation for $Z$ across the entire circular edge, in a fixed open tube.

This equivalence also applies to an even, finite-energy, homogeneous solution of (E1) with the indicated Dirichlet traces for $W$. The extension for such $W$ is understood for equation (E1). Convergence is asserted here under **actual** all-order compatibility. Arbitrary formal free data for which the wall recurrence can be solved are insufficient.

For a legal mirror match in the geometry of Theorem L, the positive analytic germ consequently forces the matching buried face to coincide with its real analytic continuation for an entire collar on the negative arm. Thus even a nonanalytic flat change on the buried side, nonzero arbitrarily close to the edge, is excluded. This gives no assertion of continuation throughout the chamber or existence once the collar is fixed.

### Plan

Work with two independent complex characteristic coordinates. The real analytic side of the wedge becomes a relation between these coordinates with linear part a quarter-turn. A double integral propagates one-variable holomorphic data through the turn. We control two angular derivatives at each iteration, including the term from angular dependence of the side. This gives bounded continuation for a number of turns growing at least quadratically in the logarithm of inverse radius. If the physical expansion has no logarithms, its one-turn difference is both flat and subject to a half-plane uniqueness principle. This yields single-valuedness and convergence.

## 1. Analytic strip estimates uniform at the edge

Put
$$
 z_1=t+ix,\qquad z_2=t-ix .
$$
Here $z_1,z_2$ are independent complex variables with the real transverse plane given by $z_2=\bar z_1$. Write
$$
 S(\gamma,L,r_*)=\{0<|z|<r_*,\ |\arg z-\gamma|<L\}
$$
on a chosen argument sheet with $L<\pi/2$, so the plane image is convex. Angular strips in the complex variable $\theta$ are periodic and denoted by $\Theta_d=\{|\Im\theta|<d\}$. Each narrowing of a strip or angular sector below uses a strictly positive margin.

On a slightly enlarged *real* sector $|\varphi|<\pi/4+\epsilon$ at small positive radii, $W$ continues as a solution and has a bounded holomorphic extension in $\theta\in\Theta_d$, with
$$
                    |W|+r|\nabla_{t,x}W|\le C .               \tag{A1}
$$
The enlargement and $d>0$ are uniform in radius. We prove these bounds since ordinary analytic regularity on compact subsets away from the corner does not by itself give (A1).

Flatten as in Theorem E by $u=U+h(A,\theta)$, $a=A+h(U,\theta)$. Write $V=\widetilde W$ for the pullback. Work first in the straight tube in $(U,A,\theta)$, $U,A>0$. The weak equation is in divergence form with uniformly elliptic analytic principal matrix and analytic potential. Their derivatives of order $l$ are bounded by $K^{l+1}l!$ on a smaller fixed tube. For a fixed integer $n\ge1$ take $n+1$ nested tubes of radii decreasing in equal steps from a small radius to half that radius. Put $B_j=\|\partial_\theta^j V\|_{H^1}$ on tube $j$, $0\le j\le n$.

The differentiated cutoff energy estimate gives, for $j\ge1$,
$$
 B_j\le C n B_{j-1}
       + C\sum_{l=1}^j {j\choose l} K^{l+1} l! B_{j-l}.       \tag{A2}
$$
Indeed the $L^2$ norm at level $j$ on tube $j-1$ is bounded by $B_{j-1}$. The cutoff derivative costs $Cn$. When a differentiated matrix term pairs with the gradient of the test function, the norm of that gradient is controlled by the localized new gradient norm plus $Cn B_{j-1}$. Absorb the former by Cauchy's inequality and ellipticity. Differentiated potential terms obey the same bound. The zero traces permit tests up to the faces. All finite differentiations are justified by the difference quotient proof of (E10). Since $\binom jl l!\le n^l$, induction with a large fixed $C_1$ gives $B_j\le B_0(C_1 n)^j$. On the fixed innermost tube this gives analytic size $C^{j+1}j!$ by taking $n=j$.

Next use the strip variables $(w,\psi,\theta)$ of Theorem E about any sufficiently large $w=w_0$. Write $r_*=e^{-w_0}$ in this paragraph. On $|w-w_0|<2$ the weak form has uniformly elliptic principal part in the weighted gradient
$$
                \nabla_*=(\partial_w,\partial_\psi,r_*\partial_\theta).
$$
The coefficients and potential in this form have uniform analytic-size bounds in the **unweighted** variables. Indeed the volume factor in the real transverse change is $e^{-2w}$, the transverse gradient contributes $e^w$ times an orthogonal matrix, and $e^{-w}/r_*$ is bounded above and below with uniform analytic bounds on the strips. The original analytic matrix is evaluated on the scaled transverse sector. For $\partial_\theta^j V$ the weighted gradient bound follows from the Cartesian energy bound. The $L^2$ estimate follows by Poincaré in $\psi$.

Repeat the cutoff argument on nested strips decreasing in half-width from 2 to 1 for $\partial_w^i\partial_\theta^j V$ with $i+j\le n$, in the norm of the value and weighted gradient. For $i>0$ the $L^2$ norm used at the preceding step is controlled by the $w$ component of the preceding weighted gradient. The commutators satisfy the same sum as (A2) with $i+j$ in place of $j$ by the binomial formula. For $i=0$ the uniform estimates have already been obtained. Thus the norms are at most $C(C_2 n)^{i+j}$. They include one unweighted $\psi$ derivative. Smoothness on each fixed strip has been established in Theorem E.

To recover all remaining derivatives write the equation as
$$
 \partial_\psi^2 V=\sum_{|\alpha|\le2,\ \alpha_\psi\le1}
                      a_\alpha\,\partial^\alpha V .
$$
The uniform analytic bounds on $a_\alpha$ follow from those of the coefficients, the lower bound on the pure $\psi$ coefficient and $r_*\le1$. The $L^2$ estimates on the inner strip for total order $k\le n$ and $\psi$ order $p$ are at most $C(C_3 n)^k D^p$. Indeed use induction in $p$ starting with $p\le1$. If $l$ derivatives hit a coefficient on the right, the field has order at most $k-l$ and $\psi$ order at most $p-1$. The binomial sum times the analytic derivative bound is at most $K_1(K_1 n)^l$. First choose $C_3$ large enough to sum the geometric series and then $D$ to absorb the resulting constant. Taking $n=k$ and allowing two additional orders for Sobolev embedding gives pointwise analytic-size bounds up to both sides, uniform in $w_0$.

The Taylor series in strip coordinates therefore give uniform neighborhoods across the straight faces. To return to physical variables, the inverse flattening divided by the physical radius differs from the identity in the transverse unit variables by $O(r)$ with uniform analytic bounds. This follows from the analytic implicit function theorem at $r=0$ after dividing by $r$, since $h=O(u^2)$. The changes in the logarithmic radius and angle are also analytic and $O(r)$. The extensions therefore agree on overlaps and give (A1). The equation persists by analyticity.

## 2. The characteristic function of the true field

There is a bounded holomorphic function $\mathcal W(z_1,z_2,\theta)$ on
$$
 S_0\times S_0\times\Theta_{d_0},\qquad
 S_0=S(0,L_0,r_0),\qquad \pi/4<L_0<\pi/2 ,                    \tag{A3}
$$
for sufficiently small $L_0-\pi/4,d_0,r_0>0$. It coincides on the real slice with the continuation in (A1), is symmetric in $z_1,z_2$ and has characteristic values
$$
 \mathcal W(z,0,\theta)=\mathcal W(0,z,\theta)=f(z,\theta),
                     \qquad f(0,\theta)=0 .
$$
At this stage the values at zero mean limits on smaller sectors and strips. We give the construction.

Expand (A1) in angular Fourier modes $\ell\in\mathbb Z$. In the enlarged real sector the coefficient $W_\ell$ obeys
$$
 \partial_{z_1}\partial_{z_2}W_\ell+q_\ell(z_1,z_2) W_\ell=0,
 \quad q_\ell(z_1,z_2)=\tfrac14
  \left(1+\frac{1/4-\ell^2}{(b+(z_1+z_2)/2)^2}\right).        \tag{A4}
$$
Here on the real slice the two derivatives are Wirtinger derivatives. The bound for $|W_\ell|+r|\nabla W_\ell|$ is $C e^{-c|\ell|}$ by the uniform strip. On the central real ray $z_1=z_2=r$ it is also $O(r^2)$ by Theorem E uniformly in $\ell$, so there it is at most $Cr e^{-c|\ell|/2}$.

For $\alpha,\beta\in S_0$ let $R(z_1,z_2;\alpha,\beta)$ solve (A4) with characteristic data $R(\alpha,z_2)=R(z_1,\beta)=1$. It is obtained by successive substitution in
$$
 R=1-\int_\alpha^{z_1}\int_\beta^{z_2} q_\ell R .
$$
The $j$th iterated term at radii at most $s$ is bounded by $(C(1+|\ell|)^2s^2)^j/(j!)^2$ by integration along segments. Hence $|R|\le e^{C(1+|\ell|)s}$, and $|\partial_{z_i} R|\le Cs(1+|\ell|)^2 e^{C(1+|\ell|)s}$ by the integral equation. The series is holomorphic in all four variables in a small polydisk.

Put $P=(\bar\beta,\beta)$, $Q=(\alpha,\bar\alpha)$. On the real slice define
$$
 \mathcal W_\ell(\alpha,\beta)=
 \tfrac12\{W_\ell(P)+W_\ell(Q)\}
 +\tfrac12\int_P^Q
 \{(R\,\partial_{z_1}W_\ell-W_\ell\,\partial_{z_1}R)\,dz_1
  -(R\,\partial_{z_2}W_\ell-W_\ell\,\partial_{z_2}R)\,dz_2\}.  \tag{A5}
$$
The integration path lies on the real slice in the sector. The one-form is closed by (A4), so the integral is path independent. Differentiation in $\bar\alpha$ gives zero since the endpoint contribution cancels the derivative of $W_\ell(Q)$ using $R=1$ and $\partial_{z_2}R=0$ at $Q$. The $\bar\beta$ cancellation uses the other characteristic at $P$. This proves holomorphy. Equality with $W_\ell$ when $\beta=\bar\alpha$ implies the complex PDE by uniqueness on the totally real slice, or directly by equating Taylor coefficients there. The same argument gives symmetry from $M$ evenness.

For estimates take angular arcs at the endpoint radii joining each to the positive axis and the central ray in between. The arcs have lengths $O(r)$ at their respective radii and the preceding improved estimate controls the radial integral. Equations (A4)–(A5) thus give $|\mathcal W_\ell|\le C e^{-c_1|\ell|}$ on taking $r_0$ smaller, with $c_1>0$. Along the central ray the endpoint value of (A5) at $\beta=0$ exists by the improved estimate and smooth dependence of $R$ on the endpoints. The corresponding data on both axes agree. Their common value tends to zero as $\alpha\downarrow0$ there. Summing the Fourier series gives the claimed holomorphic function and the limits along the positive real axis.

For nonradial limits, the functions $W_\ell$ and $r\nabla W_\ell$ at each fixed mode tend to zero on every closed angular subsector of the enlarged real sector. This follows by scaling $r$ on annuli and using the uniform analytic estimates of §1. Every subsequential limit in scaled variables is analytic, and zero on the interior real wedge by Theorem E. Therefore any arc joining a small endpoint to the central ray contributes $o(1)$ in (A5) at that mode. The exponential majorant permits summation on smaller angular strips. This proves the stated limits at zero.

Write
$$
 \mathcal L(z_1,z_2)
   =\tfrac14\left(1+\frac{\partial_\theta^2+1/4}
                               {(b+(z_1+z_2)/2)^2}\right).
$$
In particular $\mathcal W$ is the solution of the Goursat equation
$$
 \mathcal W(z_1,z_2)
   = f(z_1)+f(z_2)-
       \int_0^{z_1}\int_0^{z_2}\mathcal L(s,t)\mathcal W(s,t)
                            \,dt\,ds .                         \tag{A6}
$$
Here the angular argument is suppressed. Integrate (A4) with the just established limits to obtain this formula. Conversely, for bounded holomorphic $f$ on a sector times a strip, tending to zero at the vertex on smaller sets, (A6) defines the symmetric solution on the sector product after a small strip loss if the radius is sufficiently small. The Fourier construction for each mode has the same denominator $(j!)^2$ as for $R$. If the strip is narrowed by $\delta$, a radius $r_0\le c\delta$ suffices for summation on the narrower strip by the exponential bound. Uniqueness follows for each mode by iteration of the homogeneous integral equation. This construction also works in a full disk for holomorphic data at zero. Only the characteristic data, and not the norms of these reconstructed two-variable solutions, will be iterated.

## 3. The exact quarter-turn

Complexify the positive wall by
$$
 z=e^{i\pi/4}(u-ih(u,\theta)),\qquad
 g(z,\theta)=e^{-i\pi/4}(u+ih(u,\theta)).
$$
It is analytic with $g(z,\theta)=-iz+O(z^2)$. The inverse in $z$ is also analytic uniformly on a fixed disk and fixed angular strip. On smaller disks and strips
$$
 g_z\ne0,\qquad
 g_\theta/g_z=O(z^2),\qquad
 g^{-1}(\zeta,\theta)=i\zeta+O(\zeta^2).                     \tag{A7}
$$
The inverse corresponds to the reflected face by symmetry. The Dirichlet equality gives
$$
                \mathcal W(z,g(z,\theta),\theta)=0            \tag{A8}
$$
near the ray $\arg z=\pi/4$. Indeed both arguments are inside $S_0$ in a fixed angular band about that ray at small radius. For real $\theta$ the holomorphic function in $z$ is zero on the real parameter curve of the face. Continue first in $z$, then in $\theta$. This uses no presupposition about a buried wall.

We describe one rotation to the sector centered a quarter-turn clockwise. Let $S=S(\gamma,L,r_*)$ have $L$ in a fixed closed subinterval of $(\pi/4,\pi/2)$ containing all widths to be used. Suppose the bounded data $f$ are known on $S\times\Theta_d$, and their (A6) solution satisfies (A8) on the overlap about $\arg z=\gamma+\pi/4$. Take
$$
 Y(z,w,\theta)=\mathcal W(z,g(w,\theta),\theta)
$$
where both arguments are initially defined. At fixed second physical argument the angular derivative becomes
$$
       D_\theta=\partial_\theta-\frac{g_\theta(w,\theta)}
                                       {g_w(w,\theta)}\partial_w .
$$
Consequently
$$
 Y_{zw}=-\mathcal P(z,w) Y,\qquad
 \mathcal P(z,w)=\frac{g_w(w,\theta)}4
 \left(1+\frac{D_\theta^2+1/4}{(b+(z+g(w,\theta))/2)^2}\right).
$$
The fraction denotes multiplication by the reciprocal after applying the numerator. We have $Y(z,0)=f(z)$ and $Y(w,w)=0$ for $w$ in the overlap band. Integrating over the two independent segments gives
$$
 Y(z,w)=f(z)-f(w)+\mathcal K Y(z,w),\qquad
 \mathcal K Y(z,w)=-\int_0^w\int_w^z
                     \mathcal P(s,t)Y(s,t)\,ds\,dt .           \tag{A9}
$$
For $w$ in a slightly narrower overlap band, $g(t,\theta)$ stays in $S$ for the entire radial segment to $w$ by (A7). The lower bound on the $s$ integral is the **outer parameter $w$**, independent of $t$.

### Estimate for the integral operator

A narrowing by $\delta$ means decreasing the sector half-width and strip half-width by $\delta$ and multiplying the radial bound by $1-\delta$, where $0<\delta<\delta_0$ is small. Constants in what follows are uniform for all the rotated sectors. If $F$ is bounded holomorphic on $S\times S\times\Theta_d$, write $D(z,w)=|w|+|z-w|$. On a narrowing by $\delta$,
$$
 |\mathcal K^j F(z,w,\theta)|
 \le \|F\|_\infty
       \frac{(C j^2/\delta^2)^j}{(j!)^2}
                   |w|^j D(z,w)^j,\qquad j\ge1 .              \tag{A10}
$$
To see this, take $j$ successive intermediate domains with losses $\delta/j$ in the angular widths and $\delta r_*/j$ in the radius at each step. On the smaller domain Cauchy circles in $t$ of radius $c\delta |t|/j$ and in $\theta$ of radius $c\delta/j$ fit inside the preceding one. If $|t' - t|\le c\delta |t|/j$, then
$$
 |t'|\le(1+c\delta/j)|t|,\qquad
 D(s,t')\le(1+2c\delta/j) D(s,t).
$$
Thus the previous weight $|t|^l D(s,t)^l$ for $0\le l<j$ grows by at most a uniform factor on these circles. By (A7), in the expansion of $D_\theta^2$ the coefficients multiplying $\partial_t,\partial_t\partial_\theta$ are $O(|t|^2)$ and that multiplying $\partial_t^2$ is $O(|t|^4)$. All other coefficients are bounded. The resulting derivative cost of $\mathcal P$ is at most $C j^2/\delta^2$ times the previous weighted bound. The segments lie in the convex sector, and on them
$$
 D(s,t)=|t|+|s-t|
       \le |w|+|s-w|.
$$
The $t$ integration of $|t|^l$ gives $|w|^{l+1}/(l+1)$ and the $s$ integration of $(|w|+|s-w|)^l$ is at most $D(z,w)^{l+1}/(l+1)$. This proves (A10). Integrals touching zero are understood by a limit. Local uniform convergence there follows from the same bounds, and holomorphy follows by parameterizing the segments on fixed real intervals. The estimate uses both factorials. A one-variable Volterra estimate with a single factorial would not pay for the angular derivative.

Since $D\le3r_*$, the bound in (A10) is at most $\|F\|_\infty(C_4 r_*^2/\delta^2)^j$. For $r_*\le c_4\delta$ with sufficiently small $c_4$, the series
$$
 Y=\sum_{j\ge0}\mathcal K^j(f(z)-f(w))                         \tag{A11}
$$
defines a solution on the narrowed sector product, by local uniform convergence also of derivatives on smaller sets. Cauchy bounds on $t$ with radius proportional to $|t|$ and (A7) justify taking the operator through the sum even at the integrable endpoint. The limit $Y(0,w)$ exists. For each term its integrals admit that limit by the same bounds, and the zeroth term has it since $f(0)=0$. This gives the crucial estimate
$$
 |Y(0,w)+f(w)|\le C_5(r_*/\delta)^2\|f\|_\infty .              \tag{A12}
$$
The same proof with the radius restricted to a fixed multiple of $|w|$ shows the error is $O(|w|^2)$ on smaller sets for a fixed loss. In particular $Y(0,w)$ tends to zero at the vertex. For a bounded solution of (A9) on a product with the second variable restricted to a subband, the same estimate (A10) applies to the remainder after iteration on a narrower subband. Indeed the $t$ variable stays in that band and the $s$ variable stays in the full first sector. Hence (A11) agrees with the original solution wherever (A9) was obtained, initially on a narrower overlap band.

### Gluing and iteration

Choose the next sector $S'$ centered at $\gamma-\pi/2$, with slightly smaller radius and half-width. Define
$$
 f_{\rm new}(\zeta,\theta)
       =Y(0,g^{-1}(\zeta,\theta),\theta),\qquad \zeta\in S'.    \tag{A13}
$$
Here the inverse uses the argument sheet shifted by $+\pi/2$. The inclusion of $g^{-1}(S')$ in the narrowed old sector is assured by (A7) with an extra narrowing by $\delta$ if $r_*/\delta$ is small. The agreement on the overlap just proved gives $f_{\rm new}=f$ near the middle of $S\cap S'$, hence on the full common sector by the identity theorem. The next (A6) solution $\mathcal W_{\rm new}$ again satisfies (A8) near the upper overlap ray of $S'$.

We spell out that last step to avoid assuming a boundary identity on a new sheet. For $z,\zeta$ both in the common sector, the two (A6) solutions agree by identical characteristic values and the radial integral equation. On a smaller open portion there, $Y(z,g^{-1}(\zeta))$ also agrees with them by (A9)–(A11). For $z$ in the common sector the identity
$$
             \mathcal W_{\rm new}(z,\zeta)=Y(z,g^{-1}(\zeta))
$$
therefore continues in $\zeta$ over $S'$. In this assertion one uses $z$ in the narrowed old sector as well, so it lies in the domain of (A11). In particular for $z$ near the ray $\gamma-\pi/4$ and $\zeta=g(z)$, it gives zero by the diagonal condition in (A9). Equality on a uniform band about this ray follows by holomorphy since both arguments are interior by the fixed half-width margin over $\pi/4$. The argument holds first at each real $\theta$ and then on the smaller strip by the identity theorem. This proves the required input for the next turn. Counterclockwise turns follow by the same proof with $g^{-1}$ using the symmetry of the original $\mathcal W$.

For clarity on the domain losses, keep $L-\pi/4$ and $d$ bounded below by positive constants. One may use a fixed overlap band of half-width less than one fourth of the lower bound on $L-\pi/4$ and take $\delta$ less than one tenth of that band width. Reconstruction (A6) uses one strip loss $\delta$. Formula (A11) and comparison in the overlap use another narrowing by $\delta$ on that strip and sector or subband. The inverse substitution in (A13) and the next (A6) solution can use two further losses. Taking the next bounds $L-8\delta,d-8\delta,(1-8\delta)r_*$ leaves room for all these restrictions, provided $r_*/\delta$ is sufficiently small. In the comparison for $z$ one uses the interior part of the old sector containing the ray $\gamma-\pi/4$. It need not contain all points in the new sector. The next band is recovered anew as above. Only (A12) enters the bound propagated from one sector to the next. Thus it grows by at most the factor
$$
                       1+C_5(r_*/\delta)^2 .                 \tag{A14}
$$

For any positive integer $P$ use $\delta=\delta_1/P$ with $\delta_1$ sufficiently small and initial radius $r_*=r_1 P^{-2}$ with fixed small $r_1$. The losses through $P$ turns preserve a fixed positive strip, a half-width strictly larger than $\pi/4$ and a radius at least $r_*/2$. The product of the factors in (A14) is bounded independently of $P$. The two directions of continuation with increasing $P$ agree by uniqueness on shared sectors on the argument covering, since they start with the same $f$ and each successive overlap has interior. Consequently the lift
$$
      F(\lambda,\theta)=f(e^{-\lambda},\theta),
                 \quad \arg z=-\Im\lambda
$$
continues boundedly, on a fixed strip in $\theta$, to a domain including
$$
           \Re\lambda>D(1+\sqrt{|\Im\lambda|})                  \tag{A15}
$$
for some $D$. Indeed one can take $P$ of size $2+2|\Im\lambda|/\pi$, for which the required lower bound on $\Re\lambda$ from $r_*/2$ is only a constant plus $2\log P$. No single-valuedness in $z$ is used in this construction.

## 4. What absence of logarithms gives

Assume now that all the physical obstructions vanish. Write the resulting formal series from Theorem E as $\mathscr W(z_1,z_2,\theta)$, in homogeneous polynomials after the complex linear change of variables. Its formal characteristic series is $\mathscr f(z,\theta)=\mathscr W(z,0,\theta)$. We have the formal identities
$$
 \partial_{z_1}\partial_{z_2}\mathscr W=-\mathcal L\mathscr W,
 \qquad \mathscr W(z,g(z,\theta),\theta)=0 .                  \tag{A16}
$$
The second follows by analytic inversion of the wall parameter in its vanishing trace series. The corresponding equation with $g^{-1}$ follows from symmetry.

Each finite list of coefficients is holomorphic on some angular strip, possibly depending on the list. Indeed replace the graph and the flattened solution by their angular translates by a real parameter. The graph translates are analytic in every finite mixed norm. The Cartesian bound (A2) makes the translates of the pulled back solution analytic in $H^1$ on a smaller tube, by the Taylor remainder estimate for translations. Theorem E applied to this family shows that all coefficients through any prescribed finite order have analytic translates with values in $C^0(S^1)$. Evaluating at fixed real angles gives the claimed angular analyticity.

On any closed subsector strictly inside $|\arg z|<\pi/4$, $f$ has the pure-power asymptotic expansion $\mathscr f$ to arbitrary finite order, uniformly on a sufficiently small angular strip for that order. Here are details of the passage from the real slice. For an integer $n\ge2$ solve (A6) in a full disk with data the polynomial $\mathscr f_{\le n}$. The coefficient analyticity and the last assertion of §2 give an actual holomorphic solution there. By (A16) its Taylor polynomial through order $n$ agrees with $\mathscr W_{\le n}$, since the mixed coefficients are fixed recursively by integration and the two axis values. Subtract its real slice from $W$. For the difference of each Fourier mode, the value and radius times its first derivative are bounded both by $C_n r^{n+1/2}$ on the closed interior subsector by (E2), and by $C_n e^{-c_n|\ell|}$ there by (A1) and analyticity of the subtracted solution. Thus they are bounded by
$$
                 C_n r^{n/2+1/4} e^{-c_n|\ell|/2}.
$$
Apply (A5) to this difference with $\beta=0$ using just the ray to $\alpha=z$. The differentiated field costs one inverse radius inside an integrable radial power. The exponential kernel bound is absorbed by the Fourier exponential at sufficiently small radius, also allowing a small angular strip. We obtain
$$
         f(z,\theta)-\mathscr f_{\le n}(z,\theta)
                        =O_n(|z|^{n/2+1/4}).
$$
Taking $n$ large compared with a requested order and truncating gives that order, with the usual next-power remainder.

The same formal series propagates from a central subsector to a central subsector of each successive sector. For this assertion only a fixed finite number of turns is needed. To justify it, fix an order $m$ and apply (A11) with a fixed narrower sector about its central ray and a fixed smaller angular strip, chosen within the sets of the preceding asymptotic estimate. Each application of $\mathcal K$ raises total order by at least two. Indeed on input $O((|z|+|w|)^a)$, Cauchy circles as in (A10) with fixed margins give that same order after $\mathcal P$, because every $w$ derivative comes with at least one compensating factor of $w$. Both integrations then supply the two powers. For the infinite tail of (A11) use (A10) with the sector radius restricted to a fixed multiple of $\max(|z|,|w|)$. Starting at index $j_0$ this tail is $O((|z|+|w|)^{2j_0})$ for fixed $j_0$ as the radius tends to zero. In the finitely many earlier terms one may therefore substitute the expansion of $f$, Taylor expand the analytic coefficients of $\mathcal P$ and integrate the polynomials. The finitely many sector and strip losses for a fixed order can be chosen inside any positive available margin. This proves the asserted expansion for $Y$ up to any prescribed order, also at $z=0$ by the uniform estimates and limits.

Formally (A9) is uniquely solvable degree by degree since $\mathcal K$ raises the order. But $\mathscr W(z,g(w,\theta),\theta)$ satisfies that very equation by (A16). Therefore the series at $Y(0,w)$ is $\mathscr f(g(w,\theta),\theta)$. On applying (A13) we recover $\mathscr f$ on the new central subsector. All compositions are valid there by (A7) after shrinking the radius. This argument uses no convergence assumption on $\mathscr W$.

In particular after four clockwise turns the expansion is the same to every finite order. Both extensions are taken from the initial data by uniqueness, so on the positive ray, for real $\theta$,
$$
    F(x+2\pi i,\theta)-F(x,\theta)=O_m(e^{-m x})
           \qquad(x\longrightarrow+\infty)                   \tag{A17}
$$
for every integer $m$. It is enough that the constants and the radius threshold may depend on $m$. A merely formal choice of $f$ would not imply (A17) for the function constructed in §2.

## 5. Single-valuedness

Fix a real $\theta$. The left side of (A17), with $x$ replaced by $\lambda$, is bounded and holomorphic on (A15) with a larger $D$. Compose it with
$$
           \lambda=\mu+A\sqrt{1+\mu}+B,\qquad \Re\mu>0,
$$
using the principal square root and sufficiently large positive constants $A,B$. This maps the right half-plane inside that domain. In fact with $\sqrt{1+\mu}=s+it$ one has $|t|\le s$, $|\Im\mu|=2s|t|\le2s^2$, so $\sqrt{|\Im\lambda|}\le \sqrt2\,s+\sqrt{A s}$. Take $A$ large, then $B$ large, to obtain the inclusion. After division by a constant the composed function $H$ is bounded by one. On the positive real axis $H(x)=O_m(e^{-mx})$ for every $m$.

We include the elementary uniqueness argument, in the form of the half-plane slit estimate used in MT, normal-continuation. For $R>0$ put
$$
 b_R(\mu)=\int_1^2\log\left|\frac{\mu+Rt}{\mu-Rt}\right|dt .
$$
It is positive harmonic off the slit $[R,2R]$ in the half-plane, continuous up to the slit with a uniformly bounded value there, zero on the imaginary axis and tending to zero at infinity. These assertions follow by scaling and integrability of the one-dimensional logarithm at the slit. For any fixed $m$ and all sufficiently large $R$, the function $-\log|H|$ is at least $mR$ on $[R,2R]$ by the estimate with $m+1$. It is nonnegative superharmonic elsewhere, with value $+\infty$ permitted at zeros. Comparison on the slit half-plane gives
$$
              -\log|H(\mu)|\ge c\,m R\, b_R(\mu)
$$
with an absolute $c>0$. For example apply the minimum principle on bounded truncations and use the vanishing of the comparison function at infinity and the imaginary axis. At any fixed point of the half-plane $R b_R(\mu)\to2(\log 2)\Re\mu$. Let $R$ and then $m$ tend to infinity. This forces $H=0$ identically.

The identity theorem therefore gives zero one-turn difference on (A15) with the increased constant, first for every real $\theta$ and then on the fixed smaller complex strip. In particular the sectors over one complete turn and their overlap glue to a bounded single-valued holomorphic function of $z,\theta$ on a punctured disk times a strip. The singularity at $z=0$ is removable, also jointly by the contour formula, and its value is zero. The full-disk version of (A6) now gives a holomorphic solution in both characteristic variables and an angular strip. It agrees with the original one by the uniqueness of the characteristic construction. Restricting to the real slice and multiplying by $\sqrt{b/\rho}$ proves the analytic continuation of $Z$. The converse follows at once from the Taylor series of a real analytic continuation and uniqueness of finite expansions in powers and powers times logarithms.

## 6. The side forced on a matched material

In a physical mirror match, $U_A$ agrees with $Z$ on $E$ by Rellich and exterior uniqueness. It is smooth up to its own full wall. Its one-sided Taylor estimates on the interior sectors exclude a first nonzero logarithm of any finite degree, for example on the central ray where the cosine in (E5) equals one. Thus Theorem A applies. The extended field agrees with $U_A$ in the fluid side of a smaller tube by interior uniqueness, since that local side is connected to the common wedge. One may use a small rectangular graph collar in $u,a$ with a uniform top above both graphs. Hence the extended field has zero trace on the actual graph, including the buried side.

For clarity let $H(u,\theta)$ denote the actual smooth full wall and $h$ the analytic continuation of the positive graph on a connected strip $|u|<\epsilon$ about the edge. The analytic extension of $W$ has zero trace on $a=h$ by the real analytic identity theorem. It factors locally, and on a uniform smaller graph neighborhood, as
$$
          W(u,a,\theta)=(a-h(u,\theta))G(u,a,\theta)
$$
with $G$ real analytic, by integrating $\partial_a W$ along the segment from the graph. On the open set $D$ where $H\ne h$ we have $G(u,H,\theta)=0$. If $D$ is nonempty, the interior of the agreement set is a nonempty proper open subset of the connected strip since the positive arm is known. Take a relative boundary point of this interior. It is approached both by open agreement and by $D$. Thus all derivatives of $H-h$ are zero there, and all derivatives of $G(u,H,\theta)$ are zero there. The chain rule gives vanishing of every jet of the analytic function $G(u,h,\theta)$ at that point. By analyticity it is identically zero in a neighborhood. This gives zero Cauchy data for the field on an analytic open patch, forcing it to vanish identically, impossible for the physical unit incidence and an outgoing scattered field. Therefore $D$ is empty. No division by a leading pressure coefficient was used, including at angles where one or both phases vanish.

The proof relies on analytic coefficients of the actual exposed graph, not on having fixed finitely many graph coefficients or on the formal PC12 recursion alone. The normal-disk necessity for a smooth matched graph in MT does not by itself give the analytic input of Theorem A.
