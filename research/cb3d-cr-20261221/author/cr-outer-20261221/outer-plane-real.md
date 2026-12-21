# The true mirror-plane derivative from one signed wall

## PI1. A single real experiment

This test bypasses the chamber spectrum. It uses the *actual* exterior Dirichlet solution of one smooth material $A$. It can be used in the circular one-room model, but no conormal or eigenfunction in a difference chamber has to be prepared. We give the local hypotheses explicitly.

Take the plane $x=0$, the reflection $M$ and the coefficient-one incident wave $e^{i z_{\rm phys}}$. Put
$$
 \rho e^{i\theta}=z_{\rm phys}+i y_{\rm phys},\qquad
 u=(\rho-b+x)/\sqrt2,\qquad a=(\rho-b-x)/\sqrt2,
              \qquad y=b(\theta-\theta_0),\qquad b>0 .
$$
The choice of the axial sign puts the positive arm of $A$ at $a=H(u,y)$, $u>0$. Near $P=(0,b e^{i\theta_0})$ assume $a=H(u,y)$ is a real smooth wall through zero, tangent to $a=0$ there, with $G_A$ on the side $a>H$. The point on the diagonal $u=a=t$ is in the unbounded common exterior for small real $t>0$ at $y=0$. The positive arm has the holomorphy and quadratic bound
$$
 \Re z>D|z|^2,\qquad |z|+|\Re y|<d,\qquad
  |\Im y|<c\Re z,\qquad |H(z,y)|\le C|z|^2 .                      \tag{PI.1}
$$
Only local data are needed in these hypotheses. In particular $H$ for **negative** arguments requires no complex extension. One can instead use the indicated coordinates on a whole circular collar, as in U. We need only a small real arc about the marked angle.

Use a single real field and its physical derivative
$$
       V=\Re(\eta U_A),\qquad |\eta|=1,\qquad
       d(t,y)=\partial_x V\big|_{u=a=t},\qquad
                 \partial_x=(\partial_u-\partial_a)/\sqrt2 .       \tag{PI.2}
$$
The constant $\eta$ is fixed. This is an observation of the one physical field, with no change of incoming wave. The same letter $d$ as for a chart size is distinguished by its arguments. We use the real rows
$$
                     \partial_t^i\partial_y^j d(0,0)=0
                              \qquad (i,j\ge0).                   \tag{PI.3}
$$
They are computed from the fluid-side jets of $V$. These are exactly the all-order conditions (BG2) of MT, written in local analytic coordinates on the mirror plane. Indeed $y$ and $\sqrt2\, t=\rho-b$ give a nonsingular analytic chart on that plane. All the geometric assumptions on the complete material and the incident and outgoing conditions are retained.

For $h=\partial_u^i\partial_y^j H$ with $i+j\le2$ take the real Taylor polynomial $T_{m-1}h$ at $(0,0)$ and put
$$
 A_N=\max\left\{2,\quad
    \max_{h,\ 1\le m\le N}
    \left(\sup_{\mathcal X}
       \frac{|h(z,y)-T_{m-1}h(z,y)|}{m!(|z|+|y|)^m}
                                            \right)^{1/m}\right\}. \tag{PI.4}
$$
Here $\mathcal X$ consists of a small real signed chart and the positive complex arguments of (PI.1) with **real** $y$, with fixed margins, omitting the origin. Reduce the chart if necessary. An infinite value gives reciprocal zero.

**Theorem PI.** The true derivative $d(t,y)$ and its derivatives of each fixed order in the real angular variable continue holomorphically in $t$ to
$$
              \Re t>D_1|t|^{3/2},\qquad |t|<d_1                      \tag{PI.5}
$$
with at most polynomial growth in $1/|t|$ locally uniformly about the chosen real angle. In particular equality of the two complete complex far fields follows if, at real angles accumulating inside the arc, the respective positive zeros of $d$ approaching zero have divergent sum of radii, counted with multiplicities. The sequences can depend on angle.

Independently of such a zero set, suppose (PI.3) holds. If
$$
                    \sum_{j\ge1} A_{2^j}^{-1}=\infty,              \tag{PI.6}
$$
then $F_A=F_{MA}$ on the whole observation sphere. In particular one may impose the wide positive-wall hypothesis (RP.1) near the marked angle with the stated quadratic bound there. In that case (PI.1) holds on a smaller region and (PI.6) can be replaced by the **real height only** condition (RP.3),
$$
 L_N=\max\left\{2,\max_{1\le m\le N}
   \left(\sup_{\rm real}
       \frac{|H-T_{m-1}H|}{m!\log^m(e+m)(|u|+|y|)^m}\right)^{1/m}
              \right\},\qquad
                     \sum_{j\ge1}\frac1{jL_{2^j}}=\infty .          \tag{PI.7}
$$
For example real height remainders bounded by $C^{m+1}m!\log^m(e+m)$ times the $m$th power of distance suffice in that case. One need not impose a second real phase of the rows, infinitely many exact measurements on a full circle, or a Dirichlet eigenspace test. To use the conclusion as a counterexample one must still meet these hypotheses on a legal material with $A\ne MA$, as happens for the indicated transverse local geometry. This theorem is a criterion and imposes a genuine extra assumption on the positive arm compared with (BG3).

We use OP2–OP3 on the real side, PD2–PD4 for the exposed *physical wall* pressure of $A$, and a deformation of only one integration interval. Continuing the diagonal observation to (PI.5) requires controlling a singular kernel even when the angle of $t$ approaches $\pi/2$. Merely continuing the wall pressure to a disk does not establish that step.

## PI2. Even entire comparison fields

Assume (PI.3). Let $N\ge4$, $A_*=A_N<\infty$, and fix a large numerical enlargement $C_*$ of the spatial boxes below. For
$$
                         R=c_*/(N A_*)                            \tag{PI.8}
$$
with $c_*$ sufficiently small depending also on $C_*$, there exists a real Helmholtz solution $S_N$, even under $M$, such that the following statements hold.

* It is bounded on a complex neighborhood of $P$ of radius $C_* R$. Each fixed derivative there, after reducing this radius by a fixed factor, has polynomial bounds in $1/R$.
* On the real half-box of size $R$ in
$$
                  u=X,\qquad a=Y+H(X,y),\qquad Y\ge0,             \tag{PI.9}
$$
the field $V-S_N$ and its first two derivatives are bounded by $C R^{-C} e^{-cN}$. We may require the analogous bounds on any fixed enlargement by decreasing $c_*$.
* For the complex arguments in (PI.4) of size at most $R$, the wall trace
$$
                        S_N(z,H(z,y),y)                            \tag{PI.10}
$$
has the same exponentially small bound through two derivatives. Ordinary coordinates $(u,a,y)$ at $P$ are understood in (PI.10).

Here and below fixed constants can depend on the material and field. We give the construction. In the real chart (PI.9), zero trace and the first row of (PI.3) give zero value and gradient of $V$ at zero. Indeed $V_u=V_y=0$ there by tangency and $V_a=V_u$ by that row. Apply the real estimates of OP2–OP3 with scaling $A_*$ to this one half-space. In (OP.4) use odd reflection in just $Y=0$, which gives exactly the same full-sphere multiplier and estimate. The coefficient bounds (OP.6) are unchanged: the principal matrix at zero is the identity in the present arclength coordinates and the coefficients are analytic expressions of the chart and its first two derivatives, with denominators bounded away from zero. They have the scaled factorial bounds by (PI.4). The nonlinear cylindrical changes involve only fixed analytic functions of the physical coordinates, so the product and reciprocal estimates of OP3 apply, or one may use the rational cylindrical operator in $(u,a,y)$. The cutoff proof (OP.7)–(OP.10) now uses the hemisphere instead of the spherical quadrant, with zero traces of every term on the one boundary plane. In particular the monomial norm of its degree $i$ Taylor polynomial term in the scaled variables is at most $C^{i+1}i!$ for $i<N$. Subtract the degree $N-1$ Taylor polynomial on the real chart of size a fixed multiple of $R$. By (OP.10) its real $L^2$ error is at most $C R^{-C}e^{-cN}$, after decreasing $c_*$. Fixed higher derivatives of the field are bounded, and those of the polynomial have polynomial costs in $1/R$ by the monomial bound and $N!\le N^N$. Interpolation on a slightly larger scaled half-box gives the real comparison through two derivatives with a smaller exponential constant.

For details on returning to physical coordinates, let $P_N$ be the Cartesian Taylor polynomial of $V$ at $P$ through degree $N-1$. Its terms in coordinates scaled by $A_*$ have monomial bounds $C^{i+1}i!$. To see this, the inverse of (PI.9) uses $X=u,\ Y=a-H(u,y)$ and the fixed analytic functions $\rho,\theta$ in a chart away from the cylindrical axis. The scaled height in this substitution is $A_* H(X'/A_*,y'/A_*)$. For degree $i\ge2$ its coefficients are bounded by $C^{i+1}i!$ using the first derivative estimates of (PI.4) through $i-1$ and polarization. The first jet is zero. In composing two such formal bounds with inner argument zero at the origin, the product of factorials for degrees $k_1+\cdots+k_j=i$, $k_l\ge1$, satisfies
$$
                        j!\prod_l k_l!\le i! .
$$
Indeed the product is maximal for $j-1$ ones, giving the claim. The positive compositions and dimension factors cost only exponential constants. This gives the asserted Cartesian bound.

The substitution of the **actual** chart (PI.9) into $P_N$ differs from the flattened Taylor polynomial by at most $C R^{-C}e^{-cN}$ through order two on the real half-box, and the same cancellation gives (PI.10) for $P_N$ on the complex wall. Here is a direct remainder verification. Replace $H$ in (PI.9) by its degree $N-1$ Taylor polynomial. Through derivatives of order $j\le2$ the errors on either stated set are bounded by
$$
                 (C A_* R)^{N-j}(N-j)!
$$
using (PI.4) at order $N-j$. Polynomial scaling factors in $1/R$ are harmless. The substituted polynomial chart, including the fixed analytic map to Cartesian coordinates, has image in a ball where $P_N$ is bounded, on a full complex polydisk of radius a sufficiently large fixed multiple of $R$. This follows from the factorial bounds, taking $c_*$ small. The composition's Taylor polynomial through degree $N-1$ is exactly the flattened polynomial by the real jet identities. Its omitted tail and two derivatives cost $C R^{-C}e^{-cN}$ by Cauchy estimates on this larger polydisk. The flattened polynomial is zero at $Y=0$. Bounds for derivatives of $P_N$ by powers of $1/R$ on the same enlarged balls justify replacing the polynomial chart back by the original one in these estimates.

Finally let $\zeta$ denote Cartesian coordinates in the mirror plane centered at $P$ and set
$$
      S_N(x,\zeta)=\sum_{j\ge0}
        \frac{(-1)^j x^{2j}}{(2j)!}
                  (\Delta_\zeta+1)^j P_N(0,\zeta).                 \tag{PI.11}
$$
The series is entire since the data are polynomial (only finitely many pure Laplacian powers survive, with binomial factors). It solves Helmholtz and is even. Its Taylor series through degree $N-1$ is exactly $P_N$ by (PI.3), the Helmholtz recurrence in $x$ and the change of coordinates on the plane. In using this recurrence the equation holds at the boundary in jets by smoothness from the fluid. On a complex ball of any prescribed fixed multiple of $R$ the series is bounded after reducing $c_*$. Indeed Cauchy on a much larger transverse disk gives a convergent geometric majorant in $j$, since $\Delta_\zeta^l$ costs at most $2^l(2l)!$ times the inverse margin to power $2l$. Thus $S_N-P_N$ and its first two derivatives again have the exponential bound on the required smaller boxes by Taylor truncation. This proves all assertions. Using an exact local solution in this comparison avoids any continuation of a volume remainder kernel.

## PI3. Continuing the genuine physical pressure

Use either $V$ itself or $W=V-S_N$ in (PI.9). The latter use is restricted to the small region of PI2. On the wall $Y=0$, the value and all physical first derivatives continue to
$$
       \Re s>D_0 |s|^{3/2},\qquad 0<|s|<d_0,\qquad y\ {\rm real}   \tag{PI.12}
$$
near the marked angle with bounds $C|s|^{-C}$. In the case of $W$ the bound is
$$
                 C |s|^{-C} e^{-cN}
       \qquad (|s|+|y|\le c_1 R) .                                \tag{PI.13}
$$
A polynomial cost in $1/R$ is absorbed as well. We justify the continuation separately since $V$ is a physical solution on one smooth material only, and $W$ lacks homogeneous zero values on the displaced boundary.

For a target $s$, put $t_0=\Re s$, $\delta=2|s|$. Use a real box in (PI.9) around the point, $|X|<R_0$, $0<Y<R_0$, $|y|<R_0$, with small fixed $R_0$. To obtain the estimate at $y=y_0$ take
$$
     f=\delta\chi(X/t_0)\beta(Y/(L\delta))
                        \psi((y-y_0)/(L\delta)),
        \qquad Z=X+\lambda f,\qquad
        |\Re\lambda|<c_0 t_0/\delta,\quad|\Im\lambda|<1.
$$
Here $\chi$ is one near $1$ with support in $(1/2,2)$, and the other two cutoffs equal one near zero and are supported within distance one. Use values in $[0,1]$. The support is strictly inside the positive-$X$ part except at $Y=0$ within the chart. For real $\lambda$ we have a change of variables preserving that wall and fixed on the other box faces. In particular the negative arm is untouched. The target is reached at the center of the cutoffs with $\lambda=i\,\Im s/\delta$.

Apply the calculation of PD2–4 with the transverse cutoff in both variables as in OP4. Here the constant matrix is identity in arclength coordinates. On the support $\Re Z\asymp t_0$, $|Z|\le C\delta$ and (PI.1) holds with disks of size $c t_0$ for both arguments. This uses $\delta^3/t_0^2\le 8/D_0^2$. The matrix and density errors of the chart (PI.9) from the constant ones before the last deformation are bounded by
$$
                  C(\delta^2/t_0+L\delta)
$$
by the Cauchy estimates and cylindrical variation. There is no independent $y$ dependence in the unperturbed cylindrical metric. After the deformation the error in the weighted matrix comparison is at most
$C(1+\delta/t_0)(\delta^2/t_0+L\delta)$.
Take $L$ large, $c_0$ small and then $D_0$ large, $d_0$ small. For clarity the constant matrix after the last deformation has blocks
$$
    (1+h^th)/d_*,\quad -h^t,\quad -h,\quad d_* \mathrm{Id},
             \qquad d_*=1+\lambda f_X,\quad h=\lambda\nabla_{Y,y} f .
$$
Multiplying the first row and column by $|d_*|$ gives uniformly positive real part, by $|\nabla_{Y,y} f|\le C/L$ and $|\Re\lambda|\, |d_*|\le C c_0$. The weighted error is small by the preceding estimate. The real part of the mass stays bounded and is absorbed by the $Y$ gradient on zero-boundary tests in a small box. Thus the zero-boundary inverse is holomorphic with norm polynomial in $1/|s|$ as in PD3. The same weak problem with lift $V$ gives its holomorphic continuation in the changed chart by uniqueness for real parameters. All its fixed-order local derivative bounds are polynomial on half-balls of radius $c t_0$ about the evaluation point, by the difference quotient argument of PD4. This proves the asserted estimate without (PI.13).

For (PI.13) let $S_{N,\lambda}$ be the analytic composition of $S_N$ with the deformed chart. It solves the changed equation by the exact PDE and analyticity, and equals the original composition off the support. On the support all arguments lie in the region of PI2 once $c_1$ is small. Subtract $S_{N,\lambda}$ from the continued $V$. To estimate the result, take the lift $W$ in the undeformed chart, adding a correction with boundary value on $Y=0$ equal to
$$
             S_N(X,H(X,y),y)-S_N(Z,H(Z,y),y).
$$
Extend this correction constantly in $Y$ with a smooth cutoff at distance $\delta$. It is zero on the other box faces and has $H^1$ norm bounded by (PI.13) by (PI.10) and the derivative bounds on the change. The residual of the lift $W$ is exponentially small up to the same polynomial cost in dual energy since the change of coefficients is supported where PI2 gives that bound for $W$ through first derivatives. Here one uses the unchanged equation on the whole box before subtracting the two forms. It is immaterial that $S_N$ might be large away from the deformation region. The weak inverse therefore proves the same smallness of the continued difference locally in $H^1$. On the center half-balls, the individual fields have polynomial bounds through every fixed order, by PD4 for $V$ and by the holomorphic bounds of PI2 and the polynomial chart estimates for $S_N$. Interpolating in rescaled coordinates as in OP4 gives (PI.13) at the center through first derivatives with a smaller positive exponent. The physical gradient is recovered by the inverse chart transpose there. These formulas continue the real values and gradients by the identity theorem. Overlapping parameter rectangles in $s$ intersect on real arguments, so their continuations glue. This proves (PI.12)–(PI.13).

The wall density times each normal component is analytic in $s$ on this region, with polynomial cost, by the ordinary cross product of parameter derivatives. In particular we can continue both terms of a physical Green representation using only the just proved bounds and the explicit wall parameterization.

## PI4. A contour for the observation on the mirror plane

Use the real box (PI.9) of size $R_b$, with $R_b$ a small fixed number for $V$ alone, and $R_b=c_2 R$ for $W$ with $c_2$ small. Apply Green's representation inside this box with the three-dimensional fundamental solution $e^{i r}/(4\pi r)$. We use $r$ here as the distance in Cartesian space. Differentiate in the **observation** variables with $\partial_x$ and any fixed number $l$ of angular derivatives. The integration surfaces are unchanged. Evaluate at $u=a=t$ with angular parameter $y_0$ near zero. For $W$ use only $y_0=0$ after differentiation. For $V$ use $|y_0|<c R_b$. All faces other than $Y=0$ are separated from the observation by distances at least $c R_b$ for real $|t|<c R_b$, taking $c$ small. Their kernels continue to this whole small complex disk with polynomial bounds in $1/R_b$, simply by Taylor expansion of the squared distance and the square root at zero. The real values and gradients of $W$ on them are exponentially small by PI2.

On $Y=0$ put $s=X$ and integrate in $s$ for each fixed real $y$. The squared distance is
$$
 \begin{split}
   D_{\rm full}&=(t-s)^2+(t-H(s,y))^2\\
      &\quad+2(b+\sqrt2\,t)
           (b+(s+H(s,y))/\sqrt2)(1-\cos((y-y_0)/b)).
 \end{split}                                                     \tag{PI.14}
$$
The model expression is
$$
     D_{\rm m}=2t^2-2st+s^2+d_y^2,\qquad
                      d_y^2=2b^2(1-\cos((y-y_0)/b))\ge0 .
$$
For $t=T e^{i\tau}$, $0\le\tau<\pi/2$, in (PI.5) we have
$\cos\tau>D_1\sqrt T$. Take $T<c R_b$ so small that $16T<R_b$. Keep the entire negative segment real. Deform a portion of the positive interval to the following contour, with $c_3>0$ a sufficiently small numerical constant:

1. Keep the real segment up to $c_3 T\cos\tau$.
2. Turn at that radius from argument zero to $\tau$.
3. Follow the radial segment of argument $\tau$ to radius $16T$.
4. Return to argument zero on that circle and then follow the real segment.

Use the conjugate contour for the lower half. The nonreal part lies inside (PI.12) for $D_1>4D_0$ since every intermediate argument has cosine at least $\cos\tau$ and every radius is at most $16T$. Its radii are bounded below by $c_3 D_1 T^{3/2}$. Thus all losses from (PI.12) or (PI.13) are polynomial in $1/T$.

On the parts with $|s|\le 16T$ one has
$$
       \operatorname{dist}(D_{\rm m},(-\infty,0])
                        \ge c_4\cos\tau\,(T^2+|s|^2+d_y^2).       \tag{PI.15}
$$
For $s\le0$ project onto direction $e^{i\tau}$: the real projection of each term is at least its modulus times $\cos\tau$. This projection is nonpositive on the cut. For $s$ aligned with $t$ the first three terms combine to $e^{2i\tau}(T^2+(T-|s|)^2)$ and the same argument works. For $|s|\le c_3 T\cos\tau$, the two terms involving $s$ are small compared with the positive projection for $2t^2+d_y^2$. On the large arc put $s=16T e^{i\beta}$, $0\le\beta\le\tau$. The first three terms are
$$
       T^2 e^{2i\beta}
          (256-32 e^{i(\tau-\beta)}+2e^{2i(\tau-\beta)}).
$$
The parenthesis has real part at least $222$ and imaginary part between $-34$ and zero. Thus the argument of this expression is between $-\pi/8$ and $2\tau$. If the argument is nonnegative the same projection applies, and if negative use the positive real projection. This proves (PI.15). For the remaining real parts $|s|\ge16T$, the real part alone gives the estimate without $\cos\tau$.

The error in (PI.14) is at most
$$
                 C(T+|s|)(T^2+|s|^2+d_y^2)
$$
by (PI.1) and the real quadratic bound. On $|s|\le16T$ absorb it by $T/\cos\tau\le\sqrt T/D_1$, and farther out by the small fixed chart size. In particular the distance stays off the cut, with an inverse lower bound which is polynomial in $1/T$. Use the square root positive on the positive axis. The differentiated kernels, including their indicated angular derivatives, now have at most polynomial bounds in $1/T$, since their formulas involve only powers of the inverse radius, the continued exponential and bounded Cartesian factors with their derivatives.

Here the contour directly constructs the continued germ. At real $t$ it is the original interval. At each nearby complex parameter one can first keep the old contour fixed, and then deform the part with $s>0$ to the new one, since it stays in the same holomorphic region with a positive margin off the cut on every compact segment of the parameter path. This is Cauchy's theorem away from $s=0$, as the two contours agree on a small positive interval. Thus the integral is holomorphic on (PI.5), with the stated local size restriction. There is no need for the real $s$ segment all the way out to remain admissible at nonreal $t$. Only the kernel is differentiated for the observation, so the angle of the integration wall is always real.

This proves the continuation and polynomial bounds for (PI.2). For $W$ the bounds on all integration faces from PI2–PI3 give
$$
             |\partial_y^l d(t,0)|\le C_l |t|^{-M_l}e^{-c_l N},
                \qquad t\text{ in (PI.5)},\quad |t|< c_5 R .     \tag{PI.16}
$$
Indeed the mirror derivative of $S_N$ is zero on the real plane by exact evenness. Its angular derivatives are zero there as well. Continue the resulting equality of the two real observations to obtain (PI.16). The constants in (PI.5) need not change with $N$.

## PI5. Recovering both complete far fields

Use $t(w)=w-w^{5/4}$ on a short right half-disk as in PD5. Its values lie in (PI.5) and $|t(w)|\asymp |w|$. It is real and increasing on the short positive ray. Multiplication by a sufficiently large power of $w$ gives bounded holomorphic functions there from the continued derivatives in PI1. The zero-sum assertion follows immediately from (PD.6) on an internal tangent disk for each of the stipulated meridians, using the zeroth derivative. Their identities give an open real patch by angular analyticity of the interior field and the accumulation assumption.

For (PI.6) fix a derivative $l$ at $y=0$. If it is not identically zero, on a sufficiently small disk $|w-h|<h$ we have a bounded holomorphic function nonzero at the center after composition and multiplication by $w^B$ as above. Choose $B\ge M_l$ also. Normalize its modulus to at most one. Then the negative logarithm of the modulus has finite integral on the boundary, by submean on concentric circles and Fatou's lemma, using continuation at every boundary point except possibly zero. For $N=2^j$ take upper boundary arcs on which
$$
              \frac{c_6}{2 N A_N}<|w|<\frac{c_6}{N A_N}.
$$
Fix $c_6$ small so (PI.16) applies. The arcs for large $j$ are disjoint by monotonicity, and their lengths are bounded below by $c_7/(N A_N)$. On each the negative logarithm is at least $c_l' N$ for large $j$. This contradicts (PI.6). Thus each derivative vanishes on the common positive interval of continuation. Analyticity of the interior solution in the real angle again gives an open patch. To use (PI.7), the proof of (RP.5)–(RP.8) is a height estimate on precisely these signed real and positive complex arguments. It uses no chamber. In (RP.4) its $A_N^\circ$ is (PI.4), after a fixed reduction of chart sizes. The wide sector and the width $c\sqrt{|z|}$ contain (PI.1) with its quadratic bound by restriction. Thus (PI.7) implies (PI.6).

Finally $V-V\circ M$ has zero value and normal derivative on the open patch of the mirror plane. By interior analyticity and the Helmholtz recurrence it vanishes there in an open spatial set, hence in the unbounded common exterior. For the full field the incident terms cancel under reflection, and
$$
                    \eta(U_A-U_A\circ M)
$$
is outgoing with zero real part in this exterior. The far-field expansion on each ray gives zero leading amplitude: use radii $2\pi n$ and $2\pi n+\pi/2$ in the real part after multiplication by the radius. The reflected field $U_A\circ M$ is exactly $U_{MA}$ since the prescribed plane is reflection invariant with the same coefficient. This gives equality of the two full complex far fields. Returning to any prescribed positive wave number and incident direction uses the rotation and dilation of PD6 with far-field scaling $k^{-1}$ and no incident amplitude change.
