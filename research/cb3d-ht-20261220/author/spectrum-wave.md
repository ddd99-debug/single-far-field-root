# A two-wall quasi-analyticity test at a smooth exposed crossing

**Author calculation, not a verdict on half-turn matching.** Keep the [original three-dimensional sound-soft data](../problem.md), a prescribed $k>0$, the coefficient-one plane $p=e^{ikd\cdot X}$ and the complete complex FF4 column. Write $U_A,U_B$ for the true totals and $E$ for the unbounded component of the common fluid. We never equate those totals across any hidden common fluid.

## 1. Result

Let $\Gamma$ be a smooth open transverse seam arc whose common-fluid sector is in $E$. Suppose the arc lies on a reference plane or sphere. Use coordinates $(x,Y)$ as follows.

* For a plane use signed normal distance $x$ and the base point $Y\in\mathbb R^2$.
* For a sphere of radius $R_0$ about $P$ put $X=P+R_0e^{\sigma x}Y$, $Y\in S^2$, $\sigma\in\{1,-1\}$.

In each case $x>0$ is toward $G_A$ at the arc. Let $Y=\gamma(s)$ be the base curve. Use smooth coordinates $(s,y)$ in the base with $y$ signed geodesic distance to that curve. A compact subarc always suffices. Neither this curve nor the actual walls are assumed analytic.

1. On **both** sides of $\Gamma$ let the actual $A$ wall be $x=h(Y)$, $G_A$ locally $x>h(Y)$, with
   \[
       |h(Y)|\le C\exp\{-c\Phi(1/|y|)\},\qquad
       \Phi(v)=v/\log(e+v),\quad c>0 .                                      \tag{W1}
   \]
   At $y=0$ the right hand side is zero. It suffices to have such bounds locally along the arc.
2. On the exposed side the actual $B$ wall is $y=b(x,s)$, $x>0$, with **just** infinite order contact with $y=0$ along $\Gamma$. Thus $b=O_s(x^N)$ for every $N$. There is no rate restriction as $N$ varies.

If the physical far fields agree, the exposed $B$ wall is exactly $y=0$ on a relative neighborhood of every point of the arc. This is an open piece of the generalized cylinder or the radial cone over $\gamma$. Either has zero Gaussian curvature by the constant direction of its normal along each straight ruling. By [one-patch.md](one-patch.md), §1 (the zero-curvature argument), a match under these assumptions is therefore impossible on either [half-turn template](core.md). The direct obstruction on arbitrary legal pairs is that any actual change of $B$ off this ruled sheet arbitrarily near the arc precludes a match.

Section 6 allows curved comparison sheets for $B$ in the plane case. The assumptions do not require any true reflection, any rotational patch, constant pressure phase, finite mode data, or analyticity at the edge. This differs from the [one-wall complex-ray test](pressure-ray.md), which needs no information like (W1) on the other wall but at right angles requires $t\log(1/|\mathrm{error}|)\to+\infty$ on the chosen exposed side. Here even two changes of sizes $\exp[-c/(t\log(1/t))]$ and $\exp[-1/\sqrt t]$ are enough. The mechanism is cancellation of the *unknown* Cauchy velocity at two opposite imaginary times. Bounded holomorphy on a right half-disk and flatness on its positive radius alone would allow nonzero functions such as $\exp(-1/\sqrt z)$.

## 2. A one-sided inverse transform

We prove the analytic fact needed below. Let $b_0(\eta)>0$ be even, smooth, bounded, and satisfy
\[
       b_0(\eta)+|b_0'(\eta)|\le C\exp[-a\Phi(|\eta|)],\qquad a>0
\]
for large $|\eta|$. Let $F(w)$ be holomorphic to the right of and locally through the graph $w=b_0(\eta)+i\eta$. Suppose throughout this closed region
\[
     |F(w)|\le C_N(1+|w|)^{-N}\quad(N\ge1),\qquad
     F(b_0(\eta)+i\eta)+F(b_0(\eta)-i\eta)=O(\exp[-a\Phi(|\eta|)]) .          \tag{W2}
\]
Decreasing $a$ is harmless. Then $F=0$.

In fact put
\[
   H(\xi)=\frac1{2\pi i}\int_{b_0(\eta)+i\eta} e^{w\xi}F(w)\,dw
\]
along the upward oriented graph. This function is smooth on the real line. Straightening to any vertical line $\Re w>\sup b_0$ and then sending that line to the right gives $H=0$ for $\xi<0$ by (W2). In particular $H$ has zero jet at zero. With $b=b_0(\eta)$ and $F_\pm=F(b\pm i\eta)$, the even sum $J(\xi)=H(\xi)+H(-\xi)$ has the formula
\[
    2\pi J(\xi)=\int_{\mathbb R}e^{i\eta\xi}
      \left[(1-i b')e^{b\xi}F_++(1+i b')e^{-b\xi}F_-\right]\,d\eta .
\]
On any compact real interval $|\xi|\le L$, the $j$-th derivative of this integrand is bounded by
\[
       C_L^{j+1}(1+|\eta|)^j e^{-a\Phi(|\eta|)} .
\]
Indeed the main term uses $(i\eta)^j(F_++F_-)$, and the errors have a factor $|b'|$ or $b$ by the mean value theorem on $(i\eta\pm b)^j e^{\pm b\xi}$.

For clarity this yields a quasi-analytic derivative bound even at the displayed logarithmic loss. Substitute $u=\Phi(|\eta|)$. One has $|\eta|\le C(1+u)\log(e+u)$ and $d|\eta|/du\le C\log(e+u)$, directly from the definition and $\log(e+u)\gtrsim\log(e+|\eta|)$. The integral is bounded by a constant to the power $j+1$ times $j!(\log(e+j))^{j+1}$. Indeed $\log(e+u)\le\log(e+j)+u/(e+j)$, so the extra factor after raising to $j+1$ costs at most $e^{au/2}$ for large $j$, and the remaining polynomial times $e^{-au/2}$ integrates with the stated bound. Concavity gives $\log(e+m)\ge (m/j)\log(e+j)$ for $1\le m\le j$. Since $j!\ge (j/e)^j$, we may scale $J$ by a fixed constant and bound its derivatives on this interval by
\[
           M_j=D^j j!\prod_{m=1}^j\log(e+m),\qquad M_0=1.
\]

Here is the quasi-analyticity argument without any analyticity assumption. The ratios $\mu_j=M_j/M_{j-1}=Dj\log(e+j)$ increase and $\sum\mu_j^{-1}$ diverges. For the scaled function define
$\mathcal B(x)=\sup_j |J^{(j)}(x)|/(e^j M_j)$, a continuous function by the uniform tail bound. Taylor's formula through order $q-j-1$ with remainder for $j<q$, and the trivial bound for $j\ge q$, give
\[
    \mathcal B(x+h)\le
          \max\{\mathcal B(x),e^{-q}\}\exp(e\mu_q |h|) .
\]
Here one uses $M_{j+\ell}/M_j\le\mu_q^\ell$ for $j+\ell\le q$ and the a priori bound $M_q$ for the remainder. Starting at the zero jet, reaching the level $e^{-q+1}$ from $e^{-q}$ for the first time costs distance at least $1/(e\mu_q)$. The sum diverges, so $J$ vanishes throughout. Since $H=0$ for negative arguments and $H+H(-\cdot)=0$, $H=0$. Fourier uniqueness on a straightened vertical line proves the claim.

## 3. Holomorphic trace from the physical field

Rellich and unique continuation give $U_A=U_B$ on $E$. In particular $U_A=0$ on the exposed side of the $B$ wall in our chart. Let $u=U_A$ in plane coordinates and $u=e^{\sigma x/2}U_A$ in sphere coordinates. Direct substitution gives
\[
       u_{xx}+D u+q(x)u=0,\qquad
       (D,q)=
       \begin{cases}
         (\Delta_{\mathbb R^2},k^2),\\
         (\Delta_{S^2},k^2R_0^2e^{2\sigma x}-1/4).
       \end{cases}                                                         \tag{W3}
\]
This is a scalar analytic potential in the normal variable and the **full** tangential Laplacian. No tangential modes have been removed.

Fix one $s$ and $Y_0=\gamma(s)$. By smooth physical boundary regularity all derivatives of $u$ are bounded on a smaller chart up to its wall. The exposed trace and infinite contact of the second wall show that $f(x)=u(x,Y_0)$ has zero jet at $0$ from $x>0$. To see this, join to the true zero at $y=b(x,s)$ by the short constant-$x$ segment. It stays inside $G_A$ by (W1), and the first derivative is bounded there.

We use the following continuation, with constants chosen locally. Write $z=\epsilon+i\tau$ and $w=1/z=\beta+i\eta$. There is an even positive smooth $b_0$ as in §2, equal to $e^{-a\Phi(|\eta|)}$ in the tails for small enough $a>0$, such that on
\[
       \beta\ge b_0(\eta)
\]
the number $|z|$ is small, $\epsilon>0$, and the real disk at $x=\epsilon$ centered at $Y_0$ of geodesic radius $4|z|$ is in the chart with
\[
           |h|\le \epsilon/4 .
\]
Indeed $|y|\le4|z|$ there, and (W1) bounds $|h|$ by $C\exp[-c_1\Phi(|w|)]$. Also $\epsilon=\beta/|w|^2\ge e^{-a\Phi(|w|)}/|w|^2$ when $b_0\ge e^{-a\Phi(|\eta|)}$. Choose $a<c_1/4$, then take $|w|$ large by making $b_0$ a large constant on a central compact interval and interpolating from above to the specified tails. We may and do use the same disk estimate at $\lambda z$, $0<\lambda\le1$, and if the real part of $\lambda z$ is increased to $\epsilon$ keeping its imaginary part. For the scaling this follows because $v^2 e^{-c_1\Phi(v)}$ decreases for large $v$, and for the horizontal segment the original $4|z|$ disk shrinks to the required radius as the point shrinks. More explicitly, every point $z'$ on the horizontal segment has $|\Im z'|=\lambda|\tau|$ and $\Re z'\ge\lambda\epsilon$, hence $\Re z'/|z'|\ge\epsilon/|z|$ and $|z'|\le|z|$. This also gives the same estimates on the segments going to $\epsilon$ vertically.

For the complex continuation solve the ordinary real-time wave Cauchy problem on the base, allowing complex values and a scalar time potential,
\[
 \partial_\tau^2 W=D W+q(\epsilon+i\tau)W,\qquad
 W(\epsilon,0,Y)=u(\epsilon,Y),\quad
 W_\tau(\epsilon,0,Y)=i u_x(\epsilon,Y).                                    \tag{W4}
\]
Only data in the backward geodesic disk of radius $|\tau|$ at time zero are used. One can smoothly extend $u$ across its graph and cut it off in the real chart for this step. The result is independent of that extension whenever the disk is in the true fluid. All fixed-order derivatives in $\epsilon,\tau,Y$ are bounded uniformly on the small chart by smooth wave estimates, since the extensions can be made jointly smooth. Equivalently use local cone energy for each fixed derivative. For specificity, the energy integral of $|W_\tau|^2+|\nabla W|^2+|W|^2$ over a shrinking unit-speed disk has nonpositive flux contribution by $2|W_\tau \partial_n\overline W|\le |W_\tau|^2+|\nabla W|^2$; its remaining derivative is bounded by a constant times the energy, plus the squared norm of any source. This proves finite propagation in both signs of time and the needed estimates by commuting base translations or sphere rotations, differentiating the smooth potential for the $\epsilon$ derivatives and using (W4) for higher time derivatives. Full-base smooth existence follows for example by Fourier or spherical harmonic expansion with these same energy bounds and compactly supported extended data.

The difference $W_\tau-iW_\epsilon$ solves the same equation, since $(\partial_\tau-i\partial_\epsilon)q(\epsilon+i\tau)=0$. Its two data vanish on the disk by (W3). Thus $f(\epsilon+i\tau)=W(\epsilon,\tau,Y_0)$ is holomorphic on the indicated region, including neighborhoods of its finite boundary points. There is strict room in the disk estimates. Taylor expansion in $\tau$ along vertical segments gives, for all $N$,
\[
                  |f(z)|\le C_N |z|^N .                                    \tag{W5}
\]
Indeed at $\tau=0$ all the time derivatives are the corresponding real derivatives of the flat trace times powers of $i$, and the remainders are uniformly bounded to each order. This proves (W5) also on the smaller rays and segments just described.

On the contour $\beta=b_0(\eta)$ for large $|\eta|$ one has $|\tau|\asymp 1/|\eta|$ and $\epsilon=O(e^{-a\Phi(|\eta|)})$. Throughout the disk of radius $3|\tau|$,
\[
   |u(\epsilon,Y)|\le C |\epsilon-h(Y)|\le C'\epsilon .
\]
The first inequality uses the **full** Dirichlet condition and bounded first derivatives. Every fixed number of tangential derivatives of this displacement on the disk of radius $2|\tau|$ is exponentially small in the same scale, with possibly smaller exponent. A direct difference estimate suffices. For a derivative of order $m$, a centered or forward stencil with step $\epsilon^{1/(m+1)}$ has bound $C_m\epsilon/\epsilon^{m/(m+1)}$ and error $O_m(\epsilon^{1/(m+1)})$ by uniform higher regularity. The step fits the margin for all large $|\eta|$. It follows that the wave with initial displacement $u(\epsilon,\cdot)$ and **zero** velocity has value $O(\exp[-a'\Phi(|\eta|)])$ at $(\tau,Y_0)$, for example for the free base wave. Multiply the data by a cutoff at radius $2|\tau|$ equal to one up to $|\tau|$ and use a fixed Sobolev energy bound and finite propagation. The cutoff costs only powers of $|\tau|^{-1}$. Crucially, the true initial velocity in (W4) has no such smallness requirement.

## 4. Cancelling Cauchy velocity despite the radial potential

In the plane case one may take the sum $f(\epsilon+i\tau)+f(\epsilon-i\tau)$ immediately. The constant potential is even, so this sum is twice the solution with zero velocity just estimated. In the sphere case the potential $q(\epsilon+i\tau)$ need not be even. We give the exact correction, valid in both cases.

For variables $v,r$ near zero take the analytic kernel $K_\epsilon(v,r)$ solving
\[
 \begin{split}
 (K_\epsilon)_{vv}-(K_\epsilon)_{rr}&=q(\epsilon+r)K_\epsilon,\\
 K_\epsilon(v,v)&=\tfrac12\int_0^v q(\epsilon+s)\,ds,\qquad
 K_\epsilon(v,-v)=0 .
 \end{split}                                                               \tag{W6}
\]
In variables $a_1=(v+r)/2$, $a_2=(v-r)/2$ the operator on the left is $\partial_{a_1}\partial_{a_2}$. Integrate twice from the two axes, starting with the prescribed value on $a_2=0$. Iteration converges uniformly on a small complex bidisk, with the $j$-th iterate of the integral operator bounded by $C^j|a_1a_2|^j/(j!)^2$ times the initial bound. Dependence on $\epsilon$ is analytic by the same estimate. For
\[
             T_\epsilon g(v)=g(v)+\int_{-v}^{v} K_\epsilon(v,r)g(r)\,dr
\]
one has $(T_\epsilon g)''=T_\epsilon(g''+q(\epsilon+\cdot)g)$ and the value and first derivative at zero are unchanged. These identities follow by integration by parts. The coefficients of $g(v),g(-v)$ in $(T_\epsilon g)''-T_\epsilon g''$ are respectively $2(d/dv)K_\epsilon(v,v)$ and $2(d/dv)K_\epsilon(v,-v)$, and the remaining integral uses (W6).

Apply this on the imaginary $v$ interval to $g(i\tau,Y)=W(\epsilon,\tau,Y)$, with derivatives along the interval. Since $g''+q(\epsilon+\cdot)g=-Dg$, the new function on that interval solves the **free** wave equation with unchanged data. The sum at $v=\pm i\tau$ cancels the unknown velocity exactly. At $Y_0$ that sum is
\[
 \sum_{\pm}\left\{ f(\epsilon\pm i\tau)+
    \int_0^{\pm i\tau}
        [K_\epsilon(\pm i\tau,r)-K_\epsilon(\mp i\tau,r)]
                f(\epsilon+r)\,dr\right\} .
\]
It is $O(\exp[-a'\Phi(|\eta|)])$ on the contour by §3. Define the *single* holomorphic function
\[
             G(z)=f(z)+\int_0^z [K_0(z,r)-K_0(-z,r)] f(r)\,dr .              \tag{W7}
\]
The integrals to zero use straight segments. Holomorphy follows by parametrizing $r=t z$ and using the uniform bounds above, including bounded derivatives on these segments. The sum $G(\epsilon+i\tau)+G(\epsilon-i\tau)$ differs from the preceding sum by $O(\epsilon)$. Indeed the kernel and the integration factor change by $O(\epsilon)$ after parametrization on $0\le t\le1$. To replace $f(\epsilon\pm it\tau)$ by $f(t\epsilon\pm it\tau)$, integrate the bounded first derivative on the horizontal segments of §3. This comparison does not require evaluating $U_A$ at any real point behind its wall, or continuing its trace into a reflected half-disk.

By (W5), $F(w)=G(1/w)$ now satisfies both estimates in (W2). Thus $G$ vanishes. On the small positive real interval (W7) is a Volterra equation with bounded kernel. Taking the supremum on $[0,x]$ for sufficiently small $x$ proves $f=0$. This argument is for each fixed $s$. Real analyticity in $x>0$ along the straight normal ray then gives the entire short real interval on a shrunken chart, independent of the constants of decay used for that $s$.

## 5. The actual graph cannot split away

We include the step because no simplicity of the pressure zero at the seam is assumed. Write $u(x,s,y)$ for $u$ in the real coordinates of §1. We have both $u(x,s,0)=0$ and $u(x,s,b(x,s))=0$ on the exposed side. Where $b\ne0$,
\[
    u_y(x,s,0)=-b(x,s)\int_0^1 (1-\lambda)
                u_{yy}(x,s,\lambda b(x,s))\,d\lambda .
\]
All mixed jets of $b$ vanish at $x=0$ by differentiating the identically vanishing edge coefficients in $s$. All the segments in the integral are in the true fluid up to the edge limit. If points with $b\ne0$ approach a particular edge point, differentiate this identity in $x,s$ on that open set and take limits to obtain zero jets of $u_y(x,s,0)$ at that point. The trace has zero jets already. The elliptic equation has strictly positive coefficient of $\partial_y^2$, so its differentiated identities force the entire one-sided jet to vanish. This is impossible by the boundary finite-order argument of [edge.md](edge.md), §1, also detailed in [pressure-ray.md](pressure-ray.md), §4. Namely lift a real component by the factor $e^{kt}$ in one extra variable, flatten using wall normal coordinates and reflect oddly across the zero Dirichlet wall. The reflected divergence coefficients are uniformly elliptic and Lipschitz by the block diagonal normal metric. Strong unique continuation at a point of infinite order, or the local frequency argument there, forces the component to vanish. Applying this to both components and continuing in connected $G_A$ contradicts $U_A=p+O(|X|^{-1})$.

Thus $b=0$ in a neighborhood on the exposed side of each point. For the half-turn conclusion, the analytic zero-graph argument of [one-patch.md](one-patch.md), §1, propagates zero Gaussian curvature throughout the connected exposed face, and the half-turn gives it on both. Their normal images would have area zero by Sard. Every support direction must be attained on an exposed open face since at a transverse seam a supporting plane of the union would have to support both smooth solids with the same normal. This is the claimed contradiction.

## 6. Curved second reference sheets for a first planar comparison

In the plane case replace $Y=\gamma(s)$ by $Y=\gamma_s(x)$, where $\gamma_s(0)=\gamma(s)$ and $\gamma_s$ is **even real analytic in $x$**, with a smooth regular real chart throughout $0\le x<x_0$. We require no analyticity in $s$. Suppose the actual $B$ exposed graph differs to infinite order from this sheet along the arc, measured in a smooth transverse direction in the base plane. Again a match forces equality of this graph with its reference on the exposed side. For general $\gamma_s(x)$ this gives a rigidity conclusion, without asserting zero Gaussian curvature.

Here are the additional complex estimates. Fix $s$. The holomorphic extension has real values at $i\tau$ by evenness, real coefficients and
\[
        |\gamma_s(z)-Y_0|\le C|z|^2,\qquad
        |\Im\gamma_s(z)|\le C\epsilon |z|.
\]
For real $x=\epsilon$ and $Y$ in the base disk of radius $2|z|$ the full three-dimensional ball of radius $c\epsilon$ lies in $G_A$ by §3. At each such point $u$ and each fixed real derivative solve the constant-coefficient Helmholtz equation. They have holomorphic extensions in the tangential variables on a complex ball of radius $c'\epsilon$, with bounds independent of small $\epsilon$ for each fixed derivative. To see this, lift that derivative by $e^{kt}$ as in §5 and use the harmonic Poisson formula on a concentric four-dimensional ball of radius $c\epsilon/2$. Its denominator after complexifying the evaluation point remains bounded away from zero in *scaled* variables for a fixed small complex radius. The Poisson integral then has a uniform bound by the real derivative bound. Overlaps agree by uniqueness of holomorphic continuation.

Equivalently extend the data in (W4) by an imaginary tangential translation $iZ$, $|Z|<c'\epsilon/2$, on the disk. The translated wave is defined locally by finite propagation, with evaluations at real centers within $O(|z|^2)$ of $Y_0$. It is holomorphic in the tangential argument because the differences $\partial_{Z_j}W-i\partial_{Y_j}W$ have zero Cauchy data, and in $z$ because the same proof applies to $\partial_\tau W-i\partial_\epsilon W$. Here base translations commute with $D$. Uniform bounds for every fixed derivative up to these translations follow either from the explicit two-dimensional wave formula or from the following local estimate. With $t\ge0$ the time and $a,g$ the displacement and velocity, the free solution is
\[
 \partial_t\left[\frac{t}{2\pi}\int_{|\zeta|<1}
         \frac{a(Y+t\zeta)}{\sqrt{1-|\zeta|^2}}\,d\zeta\right]
  +\frac{t}{2\pi}\int_{|\zeta|<1}
         \frac{g(Y+t\zeta)}{\sqrt{1-|\zeta|^2}}\,d\zeta .
\]
The added $k^2 W$ source contributes the time integral of the velocity propagator applied to that source. Taking suprema on the shrinking disk and using the integrable kernel gives uniform bounds by iteration, also after any fixed number of spatial or $\epsilon$ derivatives. Time derivatives follow from the equation or the same formula with the differentiated initial data. The negative times use the opposite initial velocity. This argument uses no uniform analytic extension of the walls.

Consequently $f(z)=W(\epsilon,\tau,\gamma_s(z))$ is holomorphic in the required region with (W5), by the flat initial real trace and these derivative bounds. At the two contour points $\epsilon\pm i\tau$, replacing both centers $\gamma_s(\epsilon\pm i\tau)$ by the *same real center* $\gamma_s(i\tau)$ costs $O(\epsilon)$ in the values. The sum at that center is the displacement wave alone, since the planar potential is constant. Its initial disk lies in the larger disk of §3 where the displacement estimates hold. Thus (W2) applies directly to $F(w)=f(1/w)$. Section 5 in the curved chart gives the asserted identification. The evenness here concerns only the comparison trajectories, not an assumed reflection of either physical obstacle.

## 7. A radial family testing the new range

For example, take the half-turn $R(X_1,X_2,X_3)=(-X_1,-X_2,X_3)$, $d=e_3$. Prescribe the $A$ wall near a short arc of the circle $X_1=c$, $\rho=(X_2^2+X_3^2)^{1/2}=b_*>0$, $c>0$, near azimuth $\theta=\arg(X_2+iX_3)=0$ by
\[
 X_1-c=\epsilon_0 a(\theta)\exp[-\Phi(1/|\rho-b_*|)] .
\]
Independently there prescribe the $B$ wall by
\[
      \rho-b_*=\epsilon_0 d_0(\theta)\exp[-1/\sqrt{|X_1-c|}] .
\]
The right sides are defined as zero at their singular arguments. Take smooth positive bounded nonconstant factors, and small $\epsilon_0>0$. Both walls are smooth and transverse. Take the interior on the lesser-coordinate side of each. The two changes can be genuinely nonrotational and smaller than every power without either exponent meeting the one-wall right-angle threshold. The second graph changes on the exposed side, so the present local test already precludes matching, before using the curvature obstruction.

These patches occur in legal one-circle radial templates. On $S^2$ write $u_*=\omega_1$ and use the same $\theta$, so $R$ acts by $(-u_*,\pi-\theta)$. The corresponding directions at the seam satisfy $u_*=a_*=c/\sqrt{c^2+b_*^2}\in(0,1)$. Both local walls are radial graphs by the implicit function theorem. The difference of radii $r_B-r_A$ has the sign of $u_*-a_*$ in this small patch, since at the seam it has the derivative of $b_*/\sqrt{1-u_*^2}-c/u_*$, which is positive. Choose a smooth periodic $f_*(\theta)$ equal to $a_*$ near zero, satisfying $f_*(\pi-\theta)=-f_*(\theta)$ and $|f_*|\le a_*$. With an even smooth $0\le\chi\le1$ equal to one for $|u_*|\le a_*+\delta$ and zero near the poles $u_*=\pm1$, put $h_*=u_*-\chi(u_*)f_*(\theta)$. It is odd under $R$, has one regular zero circle $u_*=f_*(\theta)$, and realizes the prescribed seam and the correct sign. Start with radii $M\mp h_*$ for $M>3$, and blend them into the two local radii in a sufficiently small patch by a common smooth cutoff equal to one on a smaller patch. In its disjoint $R$ image perform the swapped update. The sign of the difference and the positive transverse derivative on the seam are preserved there by convex combination. The resulting positive radial graphs are interchanged by $R$, and satisfy all geometry requirements of the radial template. Other changes away from these arcs need not preserve the particular construction of the radii, provided they retain the exposed crossing.

This example is an excluded family, not a proposed counterexample. Nothing in the argument rules out a pair with arbitrary nonflat jets, or gives a test from infinite contact alone on both walls.
