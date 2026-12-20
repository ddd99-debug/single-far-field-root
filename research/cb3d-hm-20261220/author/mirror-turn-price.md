# All-budget price for the unmodified oscillating body (W5)

HM author quantitative form of mirror-turn-union.md. The statements here concern the original finite body (W5), its one prescribed plane and the genuine first derivatives, without changing the body by the analytic insertions of the other manuscripts. The proof does not impose a bound on the bandwidth, the pointwise size or the number of derivatives of a smooth velocity. Constants and exponents below need not be uniform under geometric variation.

## 1. Statement

Fix a bounded nonempty open patch $P_0$ compactly inside the visible mirror plane in the unbounded common exterior, a unit phase in (8), and any integer $s_0\ge0$. For any smooth real normal velocity $H$ on the **whole** wall take
$$
          g=-H q_A,\qquad W=U_A+V_H,\qquad
                 M_0=2+\|g\|_{H^{-s_0}(\partial A)} .
$$
Here $V_H$ is the true outgoing field of boundary data $g$. Write $M$ for the mirror and $D=W-W\circ M$ in the unbounded common fluid $E$. Then for some $c>0,C<\infty$ depending on this fixed experiment,
$$
 \begin{aligned}
      \|\mathcal L(A)+\mathcal L'(A)H\|_{L^2(P_0)}
                         &\ge c\exp(-C M_0^C),\\
      \|F_D\|_{L^2(S^2)} &\ge c\exp(-C M_0^C).                       \tag{K1}
 \end{aligned}
$$
$F_D$ denotes the full outgoing FF4 of this affine mirror difference. The same lower bounds hold with the velocity norm in place of the load norm after adjusting constants by smooth multiplication. The power in the exponential is not claimed optimal. The point is a positive power of $\log(1/\text{error})$ required in **every fixed negative Sobolev scale** of the true loads.

We use the geometric and characteristic derivations of turn.md, turn-transfer.md and mirror-turn-union.md, in particular (J3)–(J9) for the original positive-side sine. Unlike the exact argument, the fields cannot be glued in (J2) without an error. We remove a small source on a real annular neighborhood before using the complex contour. Every bound for the actual pressure remains that of the true physical field.

## 2. Two consequences of the exact limiting rows

With $y=-x$, $t=r-a$ and $\phi$ as in the winding argument, use $Y=\sqrt{a+t}\,W$ in the actual own fluid. On the free cylinder $t=0$, $y>0$, its two real components and their $t$ derivatives are denoted by $Y_0,Y_t$. The pressure data $A(y,\phi)$ and $H_L$ are those of (T3), independent of the velocity. Introduce three scalar complex rows on real pairs $Z_0,Z_1$:
$$
 \begin{aligned}
      E_0&=[Z_0,A],\\
      E_1&=[Z_1,A]+[Z_0,-iA'+H_1(y,y)],\\
      E_2&=[Z_0,H_{\log(v/y)}(y,y)] .
 \end{aligned}                                                       \tag{K2}
$$
The variable $v$ is the integration variable in (T3). There is a fixed compact rectangle $J_0$ with nonempty interior, $y$ in a sufficiently small positive interval and $\phi$ in an angular interval, on which
$$
                         |Z_0|\le C\big(|E_0|+|E_1|+|E_2|\big)       \tag{K3}
$$
for **all** real $Z_0,Z_1$.

Indeed if $[A,\bar A]\ne0$ at any point, $E_0$ alone gives this on a smaller rectangle by real linear independence. If $[A,H_{\log(v/y)}]\ne0$ anywhere, the two rows $E_0,E_2$ suffice by the invertible complex matrix there. Otherwise both determinant identities (T6) hold throughout. The angular and finite-order argument of §3 of turn.md, detailed also in §6 of mirror-turn-union.md, gives a fixed real basis with scalar leading orders $j<n$ and an interval with $A_1\ne0$, $r_*=A_2/A_1$ real, $r_*/y^{n-j}$ tending to a nonzero function there. Since $(H_{1,2}-r_*H_{1,1})/A_1=O(y^{n-j+1})$,
$$
                   -r_*'+\Im\big((H_{1,2}-r_*H_{1,1})/A_1\big)
$$
cannot vanish throughout by integration down to zero. Restrict about a point where it is bounded away from zero. The first row bounds $Z_{02}-r_* Z_{01}$. The imaginary part of $E_1/A_1$ annihilates the entire $Z_1$ term and gives the last nonzero multiplier on $Z_{01}$ after inserting $Z_{02}=r_* Z_{01}$, up to an error controlled by $E_0$. This proves (K3).

On this rectangle the actual comparison has the lower bound
$$
                            \sup_{J_0}|Y_0|\ge c M_0^{-C}.            \tag{K4}
$$
Here is a proof that uses only values on the cylinder. Fix an angle in the rectangle. The entire real ray $y>0$ at that angle on $r=a$ is in the own fluid by (W5). Its incident value $c_*$ is independent of $y$ and has modulus one. On all fixed compact parts away from zero the total is bounded in fixed complex neighborhoods by $C M_0$ from the Dirichlet Green representation and interior estimates, as in §2 of mirror-dense-projection-price.md. At large positive $y$ the same free-sphere representation as in turn.md gives
$$
             W(y,0,\phi)=c_*+e^{iK y} y^{-1} F(1/y)
$$
with $F$ holomorphic and bounded by $C M_0$ on a fixed disk about zero. To see the bound, the real Cauchy data of the outgoing part on a fixed enclosing sphere cost $C M_0$ by the interior estimates. In its kernels expand the analytic square root after factoring $y$ from the distance. After removing $e^{iK y}/y$, the phase difference and the remaining factors including the source normal derivatives are bounded holomorphic in $1/y$ on a common small disk.

On a fixed compact annulus inside that disk the function
$$
                         c_* e^{-iK/z}+z F(z)
$$
has Laurent residue $-iK c_*$ at zero and therefore has supremum bounded below on every fixed concentric circle there. It is bounded above by $C M_0$ on a slightly larger annulus. From a real segment of $J_0$ propagate the bound on $W$ along the generator to a fixed large real $y$ interval and then, after the change $z=1/y$ and multiplication by the phase, around this fixed annulus. A finite chain of smaller analytic disks gives a bound $C M_0^{1-\theta}(\sup_{J_0}|Y_0|)^\theta$ on the circle for some $\theta>0$ by harmonic measure of the initial real interval and the three-circles inequality. The residue forces (K4). This quantitative step uses the actual nondecaying single plane and cannot be replaced by unique continuation from one real trace of an arbitrary comparison wave.


## 3. Propagation and gluing at scale $\epsilon_N$

Let $\epsilon_{\rm sh}=\|D\|_{L^2(\mathcal S)}$ on a fixed large shell in $E$, and put
$$
         e=\min(1,\epsilon_{\rm sh}/M_0),\qquad
     \epsilon_N=|\alpha v_*^{-3}|\asymp N^{-3}
$$
as in (J5). The case $e=0$ is already excluded by the exact theorem, since $D=0$ on $E$ would give (J1) by the real velocity trace. We can assume $0<e<1$. In the estimates below $C,c$ can change by fixed factors or fixed positive powers, independently of $M_0,N$. For quantities at a given $N$ we keep track of estimates of the form
$$
      C M_0 N^C,\qquad
                   C M_0 N^C\, e^{\,c N^{-C}} .                     \tag{K5}
$$
Here $e$ is the **error ratio**, not the base of natural logarithms. The latter estimate is preserved with changed constants under any fixed polynomial losses and a fixed positive power of analytic propagation relative to the former bound. Even $O(\log N)$ successive propagations with uniform exponents preserve this form. In fact after normalizing by a common $C M_0 N^C$ upper bound, $O(\log N)$ factors bounded below by a fixed $\theta>0$ multiply to at least $c N^{-C}$. We call these the first and second estimates of (K5) respectively.

For every fixed number of derivatives the own fields have the first estimate at real points of a fixed bounded region with clearance at least $c\epsilon_N$ from their own walls. Interior holomorphy on a complex ball of radius $c'$ times the clearance has the same bound after reducing $c'$. Indeed in the Dirichlet Green formula, any fixed derivative of the free kernel and of its smooth boundary correction has an estimate by a fixed inverse power of the clearance in the wall $H^{s_0}$ norm, as in (C4) of mirror-phase-cost.md. For the correction use smooth Dirichlet estimates on the fixed domain and differentiate the free boundary data in the interior parameter. The interior Green formula on a smaller ball then yields the complex bounds. The volume pairing (Q13) of mirror-dense-projection-price.md also applies to $W$ up to its own wall, using the fixed smooth total plus the derivative with load $g$. These estimates need no boundary derivative bounds on $g$.

In the real overlap $t>0$ put $\rho=(t^2+y^2)^{1/2}$. On any closed subcone of the gap with $|y|\le (1-\delta_1)t$, for fixed $\delta_1>0$ and sufficiently small outer radius, both real clearances are comparable to $\rho$. There $D$ and every fixed number of its derivatives have the **second** estimate of (K5) for $\rho\ge c_1\epsilon_N$ with any fixed $c_1>0$. Indeed reach the positive $t$ segment on the mirror plane at fixed small outer radius by a finite chain in $E$ from the large shell. Travel towards the rim by balls of radius a fixed small multiple of $t$ on the plane with $t$ decreasing geometrically by a ratio close to one. From there use a fixed number of comparable balls to reach the prescribed subcone at that radius. The total number is $O(1+\log N)$, uniformly in real angle by compactness. Interior estimates give the starting real bound from $\epsilon_{\rm sh}$ on a smaller shell. At each step propagate between overlapping real balls using the three-ball inequality for the harmonic lift of each real component $\exp(K x_4)D$ in one extra variable, with radii of fixed ratios, or use the elementary analytic ball argument of §4 of mirror-dense-tests.md. For the latter, normalizing the coordinates by the local radius gives a fixed complex neighborhood by the clearance estimate above. A smaller real interval controls a smaller complex disk by harmonic measure of the diameter, and one applies this successively in the three real coordinates. Use a common normalized bound and fixed overlapping ratios. Final interior derivatives cost polynomial factors only. The conclusion also holds on any fixed family of such compact fluid neighborhoods at distances between $c_1\epsilon_N$ and the fixed outer scale.

We now obtain the approximate comparison law on the **real** wall for $t$ in any fixed positive relative interval about $\epsilon_N$:
$$
             \sup_{\rm wall}|[W(-y,t,\phi),q_A]|
                    \le C M_0 N^C\, e^{\,c N^{-C}} .                 \tag{K6}
$$
Here and below the signed coordinates are used for $W$. The proof is the analytic test of §3 of mirror-dense-projection-price.md, with the following scaled estimates. At each point of this wall strip use a chart of radius $c_2\epsilon_N$ in tangential coordinates and depth $c_2\epsilon_N$ into the fluid. The reflected point has clearance of order $\epsilon_N$ throughout. In units scaled by $\epsilon_N$, uniformly analytic charts and the corresponding pressure bounds by powers of $N$ follow from §1 of turn-transfer.md and §1 of mirror-turn-check.md. In particular the first estimate of (K5) holds in uniform complex charts for the real determinant $L=[W\circ M,q_A]$, with the two real components continued separately. On the wall $D\cdot b=-L$ where $b=(q_{A,2},-q_{A,1})$, since $W|=-H q_A$.

Write $v$ for scaled real tangential coordinates centered at the point. Use the analytic local solution of the homogeneous equation with zero trace and physical normal derivative $b L\exp(-j|v|^2)$, for integer $j\ge1$. The scaled coefficients have fixed analytic bounds and a normal leading coefficient bounded away from zero. The local Cauchy estimate as in (Q15) gives a fixed scaled depth and bounds through any required fixed derivative of size $C M_0 N^C\exp(C j)$, and $C M_0 N^C\exp(-c j)$ in the lateral annulus of the tangential cutoff. The latter follows by choosing complex neighborhoods there with $\Re(v_1^2+v_2^2)$ bounded below. The normal cutoff changes only a positive scaled distance inside the fluid, hence in a subcone of the overlap as just considered. Integration by parts against the two real components of $D$ with these cutoffs gives, on a smaller scaled tangential disk,
$$
        \int |L|^2\,dv\le
             C M_0^2 N^C\big(\exp(-c j)+\exp(C j)e^{\,c N^{-C}}\big).
$$
Indeed the lateral terms use (Q13) for the own derivative and ordinary reflected bounds through this chart. Every fixed number of physical derivatives of the scaled cutoffs costs only powers of $N$. The remaining cutoff terms use the second estimate of (K5) in the overlap. The surface measure scaling is polynomial and the smaller disk is taken so that the lower bound of the Gaussian loses less than half the lateral exponent. Taking $j$ of size a sufficiently small multiple of $c N^{-C}\log(1/e)$ up to integer rounding gives the second estimate of (K5) in $L^2$ on that smaller disk. The scaled Lipschitz bound $C M_0 N^C$ gives its pointwise version after taking a fixed power, by the real disk argument in §4 of mirror-dense-tests.md. This proves (K6) with constants independent of the center angle and of the real velocity.


### Removing the error in the union

In the real tube of (J2) away from $\rho=0$, choose a smooth blending function $\chi$ depending homogeneously on $(y,t)$ of degree zero. For $t>0$ use a smooth function of $y/t$, equal to one at $y/t\ge1/3$ and zero at $y/t\le-1/3$. For $t\le0$ use one on the positive $y$ side and zero on the negative $y$ side. This is smooth on the indicated real union and takes the corresponding single available value wherever only one field is defined. Set
$$
              W^b=\chi W+(1-\chi)W\circ M,\qquad
              F=2\nabla\chi\cdot\nabla D+(\Delta\chi)D .
$$
The second formula is used only in the transition region and is extended by zero elsewhere. It equals $(\Delta+K^2)W^b$ locally and is supported in $|y|\le t/3$, $t>0$.

Fix a small outer radial cutoff and a lower cutoff at $c_2\epsilon_N$ with $c_2>0$ sufficiently small. Take $\xi_N(\rho)$ smooth, equal to one for $2c_2\epsilon_N<\rho<\rho_0$, zero for $\rho<c_2\epsilon_N$ and $\rho>2\rho_0$. Use $\rho_0$ within the real tube and a sufficiently small contour length relative to $\rho_0$. All fixed derivatives of $\xi_N F$, extended by zero, have the second estimate of (K5) by the overlap bound. With $\Phi$ the outgoing kernel of wavenumber $K$, put
$$
                S_N=\Phi*(\xi_N F),\qquad W^\#=W^b+S_N .
$$
Since $(\Delta+K^2)\Phi=-\delta_0$, $W^\#$ is an exact Helmholtz solution in the real union annulus where $\xi_N=1$. Every fixed derivative of $S_N$ has the second estimate of (K5) on bounded sets by transferring derivatives to the compact source and using local integrability of $\Phi$. In a fixed neighborhood of the real rectangle $J_0$ on the free generator cylinder the source is absent. There $S_N$ has the same small bound on a fixed smaller complex neighborhood by the interior estimate. Choose $J_0$ and all final contour endpoints inside the outer cutoff by taking the small $y$ interval in §2 sufficiently short. Thus the correction can be discarded at the last endpoint at a cost of the second type of (K5). At the initial real wall strip $W^b=W\circ M$, so (K6) remains true with $W^\#$ as the comparison.

## 4. Controlled complex continuation along the winding path

Take the contour of §§3–6 of mirror-turn-union.md **starting on the real wall strip near $t=\epsilon_N$**, instead of continuing the comparison from the tip. The characteristic pressure (T7) still starts at zero as before. The comparison starts independently on this real strip. We justify a chain of $O(\log N)$ complex disks with uniform radius ratios on each parametrized piece, giving the second estimate of (K5) for the continued determinant at the terminal point.

First a quantitative version of the union Green argument is useful. At a point of the contour let $r_*$ denote $\epsilon_N$ on the circular arc and $\epsilon_N+|h|$ along the lift, or the comparable scale $\epsilon_N+|b|$ on the final real $b$ interval and terminal segments. At the initial point use $r_*=\epsilon_N$. The full closed singular disk
$$
               \{X_R+v:v\perp X_I,\ |v|\le |X_I|\}
$$
is at distance at least $c r_*$ from the complement of the actual union annulus, using (J3), (J7) and (J8). Indeed its transverse coordinates are $O(r_*)$, at least one open-half-plane margin is bounded below by $c r_*$, and the graph error is $O(r_*^2)$. In particular its distance to the rim is at least $c' r_*$. Choose $c_2$ above smaller than this margin and the outer contour length sufficiently small. The curvature and both graph Lipschitz constants are fixed. This argument covers the direct part of the path tending to the fixed positive $y$ endpoints as well.

For each such point take a real smooth cutoff supported in a $c r_*/2$ neighborhood of the closed disk inside the union annulus, equal to one on the $c r_*/4$ neighborhood, with derivatives of order $j$ bounded by $C_j r_*^{-j}$. For example use a mollified neighborhood indicator with a fixed relative smoothing length. On this support the active fields in $W^b$ have real clearance at least $c' r_*$ from their respective walls. In the overlap where the wrong wall might be close this follows from the plateau of $\chi$: when the direct field is active and $t>0$, either $y>-t/3$ or the direct coefficient is zero, and the reflected statement follows with the opposite sign. For $t\le0$ the union boundary there is the active wall. Thus the first estimate of (K5) holds on the support, with fixed derivatives. The Green formula for the compactly cut-off $W^\#$ now uses only its cutoff commutator, supported away from the disk. Its kernels extend holomorphically on a complex disk of radius $c'' r_*$ in the evaluation point with costs at most powers of $N$. In fact after scaling all distances by $r_*$, the squared-distance kernel argument avoids the whole nonpositive real axis by a fixed positive amount on this support of the commutator. Otherwise a convergent sequence of scaled configurations would have a point of the closed singular disk in that support, contradicting its separation. If $X_I$ tends to zero in scaled variables the limiting disk is just the center, giving the same conclusion. This also proves stability on smaller complex neighborhoods.

These local determinations agree. For two admissible cutoffs the real singular disks at all shrunk imaginary parts are in both plateau sets in a common neighborhood of a shared evaluation point. The holomorphic formulas agree after shrinking to the real part, where they both equal $W^\#$, and hence throughout that shrink by analytic identity. Equivalently, the difference of cutoffs times $W^\#$ has compact support avoiding the singular disk, so its commutator integral is zero by integration by parts with the analytically continued kernel. The two arguments also justify overlapping charts along the path. The density factor $\sqrt{a+t}$ does not affect any estimate. This yields a holomorphic comparison bounded by the first estimate of (K5) on complex balls of the stated relative sizes, without assuming the original fields are exactly equal on any overlap.


### Number and sizes of the continuation steps

Use the notation $v_*,\theta,\mu,\ell_0,c_N,d_N$ of (J4)–(J6). We write $\epsilon=\epsilon_N$ temporarily and distinguish the reference parameter $t$ of the arc from the actual $\widehat t$ after inverting $b$. Work at each fixed real angle with constants uniform in it.

* **Real start.** At $t_{\rm a}=|t(\epsilon^4)|\asymp\epsilon$ the actual pressure germ and the comparison have bounds of the first type of (K5) on disks of radius $c\epsilon$ in the real wall parameter continued to complex values, by §1 of turn-transfer.md and the Green argument above. On a relative real interval there (K6) supplies the second estimate for the determinant with the actual incoming derivative, since its scalar factor from the pressure is bounded. By harmonic measure of the diameter this gives the second estimate on a smaller complex disk. Passing to the reference parameter $b=f_0(t)+it$ is legitimate here. The actual inverse differs exponentially little on a smaller relative disk and is regular there, and the actual incoming derivative is the one of (T7) by the genuine initial identity.
* **Arc to the exponential branch.** Write $t=t_{\rm a}\exp(i\psi)$, $0\le\psi\le\psi_{\rm a}=\arg t(\epsilon^4)$. Then
$$
                         \theta-\psi_{\rm a}\asymp(\log N)/N .
$$
Indeed $|L(t(\epsilon^4))|=\epsilon^4\asymp N^{-12}$, while $|\ell_0 v^{-6}|\asymp N^{-6}$. Thus $\Re(\mu v)=-6\log N+O(1)$ there. On this arc $v=(\alpha/t)^{1/3}(1+O(t))$, so the leading real part is $-|\mu|(\alpha/t_{\rm a})^{1/3}\sin((\theta-\psi)/3)$ with error $O(N^{-2})$. Use disks of radius $c\epsilon(\theta-\psi)$ in $t$ for small fixed $c$. The argument stays below $\theta$ with at least a fixed fraction of the remaining gap. Hence $|L|\le C N^{-6}$ and $|L_t|\le C N^{-2}$ on them. The other exponential terms stay exponentially small on a fixed angular strip, allowing a slightly negative starting argument. The two characteristic derivatives remain bounded away from zero and bounded above. The actual inverse on these disks follows by the exponentially small perturbation of $f_0$ and the analytic inverse bound. The $z$ variable stays in its sector with a fixed angular margin by the choice of the small disk factor, and the comparison points remain within the relative Green neighborhoods. The endpoint and path variation bounds of (T7) are unchanged by a segment of this size. Thus both functions entering the determinant have the first bound of (K5) on these disks. A fixed fraction of the remaining angular gap per step reaches the final arc point with $O(\log N)$ overlapping disks. Consecutive radii have ratios bounded above and below.
* **The lift and detour.** Use disks $|\Delta h|<c|h|$ about the lift (J5)–(J6) for $\epsilon^4\le |h|\le O(1)$. Choose $c$ small compared with the fixed margins of the detour in the right half-plane. The contraction for $v$ works on these disks. Here $t'(h)=O(|d_N|/|h|)$ and $b,z$ vary at most $C c (|h|+|d_N|)$, which is at most $C c r_*$. The derivative lower bounds $c'(1+|d_N|/|h|)$ on the path persist for a small fixed relative disk, by the same expansions with $h$ changing by that small fraction. The inverse for the actual wall differs from the reference by exponentially little, on a fixed angular strip. One may see this directly at the level of the logarithmic parameter: on an increment $\rho$ with $|\rho|$ small the map $b(h\exp\rho)$ has derivative $h+(-1+i)d_N+o(|h|+|d_N|)$ at zero and second derivative $O(|h|+|d_N|)$ on the disk. The derivative at zero is bounded below in modulus by a fixed multiple of $|h|+|d_N|$. Thus a perturbation by $L_e=O(\exp(-c'N))$ changes the inverse by exponentially little after reducing the disk. The leading angular and size margins of (J7)–(J8) persist. The extra end segments have variation $O(|h|+|d_N|)$ on the strip. In particular (T7) and its free endpoint evaluation remain uniformly bounded by the two-factorial argument. Take the contour length sufficiently small from the start for these extensions. There are $O(\log N)$ relative disks up both real parts of the lift and a fixed number on (J6). At the transition from the arc the first relative $h$ disk maps under $t(h)$ into a known terminal arc disk since the variation $O(|d_N|)$ is smaller than $c\epsilon(\log N)/N$ for large $N$.
* **Late real segment.** At $\eta_*=\epsilon^{4/5}$ the reference derivative $db/dh=1+o(1)$ on a fixed relative disk. The short joining segment to real $b=\eta_*$ and the real interval to fixed $y$ use disks of radius $c|b|$ with the same bounds since $|d_N|/|b|=o(1)$. Geometrically increasing radii require $O(\log N)$ steps. The last segment to $b_N=y+i t_N$ has length $O(\epsilon)$ at fixed $y$ on the rectangle $J_0$ and fits inside the final disk.

Throughout, a holomorphic pressure bound at a complex disk about a contour point is obtained by continuing (T7) on a short added segment in that parameter from the known point. The total variation and strip bounds stated above ensure the geometric bound for the series, and the germs agree on each successive overlap by the same integral equation with its already continued data. Global injectivity of the winding parametrization in $b$ is unnecessary. The pressure continuation is on its own sheet. The Green argument is for the comparison alone.

Choosing a fixed small fractional step inside each of the indicated disk families, the three-circles inequality propagates the second estimate of (K5) to the endpoint determinant since the number of steps is $O(\log N)$. At the join from the arc one uses the disk inclusion just proved. At other changes of parametrization the disks have comparable image radii by the listed inverse estimates. Piecewise corners of (J6) cause no loss beyond a fixed number of additional disks. Finally replace $W^\#$ by the direct field at the terminal point using the correction bound of §3. We have thus obtained for the **true** characteristic derivative $H^{(N)}$ of (T7) on that path
$$
            |[Y(y,t_N,\phi),H^{(N)}(y-i t_N,b_N,\phi)]|
                          \le C M_0 N^C e^{\,c N^{-C}}               \tag{K7}
$$
uniformly on $J_0$. The terminal coordinates are those of (J9).


## 5. Finite extraction and the physical projected price

In (J9) and (T4) the remainder $o(N^{-4})$ for the terminal pressure and displacement may be taken as $O(N^{-4-1/3})$, uniformly on $J_0$. To check this, (J5) has error $O(N^{-5}\log^2 N)$. Changing the late logarithm costs $O(|d_N|\epsilon/\eta_*)=O(N^{-4-3/5})$. The early integral error is $O(\eta_*^2)=O(N^{-24/5})$, and the omitted linear forcing costs $O(\epsilon\eta_*)$. Endpoint and quadratic errors are $O(\epsilon^2)$. The uniform integral inverses of the winding proof preserve these bounds. At fixed $y$ in the rectangle the direct $Y$ and any fixed number of derivatives are bounded by $C M_0$ on a common complex neighborhood. Therefore Taylor expansion of (K7) yields, with $Z_0=Y_0,\ Z_1=Y_t$ in (K2),
$$
 \left|E_0+c_N E_1+d_N\big((\log y)E_1+E_2\big)\right|
       \le C M_0\left(N^{-4-1/3}+N^C e^{\,c N^{-C}}\right).          \tag{K8}
$$
Products of two first variations are $O(M_0 N^{-6})$ and fit the error bound. Realness of the two limiting pairs is essential for (K3).

Use (K8) at $N,2N,3N$ for the same real point and the same field. Multiplying the second and third columns of the matrix of $1,c_N,d_N$ by $N^3,N^4$ respectively gives a limit with rows
$$
                   (1,C_1 j^{-3},C_2 j^{-4}),\qquad j=1,2,3,
$$
where the two constants are nonzero by (J5). Its determinant is nonzero, for example multiplying the last two rows by $2^4,3^4$ leaves the pattern of columns $j^4,j,1$ up to fixed factors, with strictly positive second difference of $j^4$. Thus inverting costs at most $C N^4$ in the original variables. By (K3)–(K4),
$$
                       c M_0^{-C}\le C M_0
                                 \big(N^{-1/3}+N^C e^{\,c N^{-C}}\big).
$$
Choose $N$ a sufficiently large fixed power of $M_0$ times a sufficiently large fixed constant, rounded up, to absorb the first term. Taking logarithms of the remaining inequality gives $\log(1/e)\le C M_0^C$ after increasing the power. In particular
$$
                         \epsilon_{\rm sh}\ge c\exp(-C M_0^C) .      \tag{K9}
$$

To pass to either observation in (K1), §4 of mirror-dense-projection-price.md gives for every integer $L\ge2$ and either measured norm $\epsilon_{\rm obs}$,
$$
     \epsilon_{\rm sh}\le (CL)^{CL} M_0^{1-\theta}\epsilon_{\rm obs}^\theta
                                        + C M_0\exp(-cL)             \tag{K10}
$$
for some $\theta>0$. That particular step uses only interior compact estimates, the visible projected Cauchy data and the outgoing condition, all available here. In detail for the projected observation one first continues the real part of $D$ in the fixed phase from its zero value and observed normal derivative on the visible plane to the fixed large shell, with a positive power by analytic propagation in $E$. Real spherical harmonics give the two-by-two matrix of real and imaginary outgoing radial coefficients at each order using value and radial derivative. The Wronskian determinant is $-1/(K r^2)$, and the inverse entries and the outgoing radial factor cost at most $(CL)^{CL}$ through order $L$ at fixed radii. For full FF4 the individual outgoing coefficients are known directly and one can take $\theta=1$. The complete high-order tail is bounded by $C M_0\exp(-cL)$ by uniform angular analyticity on this fixed shell. This derivation does not assume any angular bound on the velocities. Taking $L$ a sufficiently large fixed power of $M_0$ in (K10) and using (K9) proves (K1), after increasing the final power to absorb $\log M_0$.

No estimate here requires equality on a hidden fluid component. The annular correction is only an analytic comparison device and is removed before (K7), with its norm estimated from the actual common-exterior error. The positive residual bounds address an affine control problem at one fixed center, not arbitrary nonlinear displacements.

