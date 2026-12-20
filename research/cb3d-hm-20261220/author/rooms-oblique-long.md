# A forced grazing plane at a long circular opening with no bound on the closing height

HM author proof. We test the full incident datum (O4) of oblique.md on the smooth, finite graphs themselves. The result is uniform in the height and shape of the positive graph above a fixed straight core. It applies in particular to tall roofs with a real oblique pole. It is independent of the existence or multiplicity of such a pole. The shifted estimate in §2 uses the multiplier of aperture-cone.md (A1), here applied at a regular cut of the **actual forced mixed field**. The rim comparison is local, and passes to the true edge without requiring a common slope bound.

## 1. A uniform exclusion

Let $X=(x,u)$, $u\in\mathbb R^2$, $r=|u|$, $D=\{r<R\}$, $R>0$. Let $k$ range in a fixed interval $[k_-,k_+]\subset(0,\infty)$ and $d'$ in the entire unit circle. On a smooth real $f$ on $\bar D$ with $f=0,\ \partial_r f=1$ at $r=R$ use
$$
 h=f\quad\text{on }D,\qquad h=0\quad\text{off }D,\qquad
 L_f=\{x<h(u)\},\quad N=\{x=0,\ r>R\}.
$$
Use the actual unique mixed total
$$
 \begin{split}
 (\Delta+k^2)U&=0\quad\text{in }L_f,\qquad
 U|_{x=f(u),\,u\in D}=0,\qquad U_x|_N=0,\\
 U&=p+W,\qquad p=e^{ikd'\cdot u},
 \end{split}                                                     \tag{60}
$$
where $W$ has the three-dimensional outgoing end on even reflection of the lower half-space outside a large sphere. The solution is locally $H^1$ through the boundary. For each individual finite graph this problem is well posed by the usual lower truncation with the even outgoing spherical operator, homogeneous uniqueness by imaginary flux and Rellich, then Fredholm. In the lower truncation one retains the entire positive chamber. There is no boundary condition placed on the opening through $x=0$ inside the disk.

**Theorem.** There exist finite constants $L_*>0$, $0<\delta<R$, $c>0$, $s_*>0$ and $\theta_*>0$ depending only on $R,k_-,k_+$, with the following property. Suppose
$$
             f\ge L_*\quad (r\le R-\delta),\qquad
             f\ge-\delta\quad (R-\delta<r<R).                   \tag{61}
$$
Then there is a real angular interval of length at least $\theta_*$ and a complex $\sigma$ of modulus one, both allowed to depend on the experiment, such that
$$
             \Re\{\sigma U(0,R+s,\theta)\}\ge c s
            \qquad(0<s<s_*,\ \theta\text{ in that interval}).     \tag{62}
$$
Thus (O4) is impossible, and so is an actual mirror match having this subgraph and visible plane as in oblique.md. The conclusion does not require the graph or any of the remaining material to be rotationally symmetric. There is **no** upper bound on $f$ anywhere, no common slope or curvature control, no monotonicity in the sleeve and no restriction on detuning from a threshold. One pair $(L_*,\delta)$ works for all these roofs. The theorem gives existence of constants, without a numerical lower threshold for the height.

For the implication to (O4), a kernel vector $V$ with that planar primitive trace has outgoing primitive $W$ with $W_x=V$. Its total $W+p$ has exactly the data of (60). The vertical derivative of this total is $V$ by the precise grazing incidence. It has $H^1$ energy through the edge. The ray estimate (4) of [rooms-oblique-rough.md](rooms-oblique-rough.md), with $\widetilde g=p$, would imply
$$
                   \int_0^{s_0}|U(0,R+s,\theta)|^2
                                         \frac{ds}{s^3}<\infty    \tag{63}
$$
on every angle for some $s_0>0$. This contradicts (62). In fact for this arc result only the almost-everywhere ray statement is needed. A true mirror match also gives (60) by reflection on the **unbounded** common fluid and the own zero wall in $D$. The physical smoothness at the rim alone then yields (63), since $U_x=0$ from the visible plane and the graph identity gives $U_r=0$ there. Neither use identifies fields in any hidden fluid. A general pole need only supply a planar Helmholtz trace, which can differ from the specified plane.

We prove the theorem by contradiction. Otherwise take $L_*=j$, $\delta=\delta_j\downarrow0$ and $c=s_*=\theta_*=1/j$, with $\delta_j<\min(R,1)$, and choose counterexamples. Pass to a subsequence $k_j\to k\in[k_-,k_+]$, $d'_j\to d'$. Write $L_j=L_{f_j}$, $U_j$ for the actual totals. The comparison domain is
$$
               L_\infty=\{x<0\}\cup\{r<R\}.
$$
Each $L_j\subset L_\infty$, and every compact subset of $L_\infty$ eventually lies in $L_j$. This limiting opening has a vertical side $S=\{r=R,x>0\}$ and a lower rim with interior angle $3\pi/2$. No condition at the positive infinite end will be assumed.

## 2. Uniform bounds independent of positive heights

Choose $B>8(R+2)$. On the part $x<0$ of $B/2<|X|$ the only boundary is the free plane, when that plane is present. We use the even continuation of the **negative end** there, regardless of how far up the actual roof rises. Put
$$
 \mathcal B_j=\big(L_j\cap\{x<0,\ |X|<B\}\big)
                       \cup\big(L_j\cap\{0<x<2\}\big),\quad
 n_j=\max(1,\|U_j\|_{L^2(\mathcal B_j)}),\quad u_j=U_j/n_j .
$$
In these formulas $u_j$ denotes a scalar field and $u$ still denotes the horizontal coordinate. The normalized incident coefficient is $n_j^{-1}$.

At the lower spherical end the fields have uniform bounds on a free annulus through the sphere of radius $B$, with all fixed derivatives. Indeed use interior estimates in a smaller annulus strictly inside the sphere, reflecting evenly through the exterior plane. Cut off the outgoing part $u_j-p_j/n_j$ on the reflected end by a radial cutoff switching from zero to one in this smaller annulus. The resulting global function is the convolution of the negative of its compact $(\Delta+k_j^2)$ residual with $e^{ik_j|X|}/(4\pi|X|)$. The annular estimates bound that residual together with fixed derivatives, and subsequences converge there by interior compactness. This proves the stated end bounds and convergence of the outgoing representations along subsequences. In particular the bounds use no estimate on an upper spherical end.

Caccioppoli with the zero graph trace and homogeneous free-plane Neumann data gives uniform $H^1$ bounds on the lower half-ball and first unit of the positive tube. Indeed apply a cutoff equal to one there, cutting off in the free lower annulus and at $1<x<2$ above, and test by the squared cutoff times the solution. The cost is controlled by the volume normalization and the free annular estimate. Zero extension into $L_\infty$ preserves the local energy norm since the only intervening interior face is Dirichlet.

We next prove the estimate
$$
               \|u_j(x,\cdot)\|_{L^2(D)}
                             \le C(1+x)^2\qquad (x\ge1),         \tag{64}
$$
using the zero extension and the continuous $L^2$ representative of the slices. Choose a regular value $a_j\in(1/4,3/4)$ of $f_j$ with
$$
       \int_{\{f_j>a_j\}}\big(|u_j|^2+|(u_j)_x|^2+
                            |\nabla_u u_j|^2\big)(a_j,u)\,du\le C .
$$
This is possible by the preceding local energy bound, Fubini and Sard. On $Q_j=\{a_j<x<f_j(u)\}$ use $v=u_j$, $a=a_j$, $w=1+x-a$ and put
$$
 \mathcal D=\int_{x=a}(|v_x|^2+k_j^2|v|^2-|\nabla_u v|^2),\quad
 \mathcal R=\Re\int_{x=a} v_x\bar v,\qquad
 \mathcal M=\int_{x=a}|v|^2 ,
$$
where the cut integrals are on $f_j>a$. Then exactly
$$
 \mathcal D-2\mathcal R+\mathcal M
 =\int_{\mathrm{roof}(Q_j)} w^{-2}\nu_x|\partial_\nu v|^2\,dS
    +4\int_{Q_j}w^{-3}|v_x-v/w|^2\,dX .                         \tag{65}
$$
For verification use the divergence-free current
$$
        \mathcal J=2\Re(\bar v_x\nabla v)
                              -e_x(|\nabla v|^2-k_j^2|v|^2).
$$
Integrate the divergence of $w^{-2}\mathcal J$. Its lower flux is $-\mathcal D$, and its upper flux is the displayed pressure term by the zero trace. For the volume term use Green's formula
$$
 \int w^{-3}(|\nabla v|^2-k_j^2|v|^2)
       =-\mathcal R-\tfrac32\mathcal M+6\int w^{-5}|v|^2
$$
and expand the square in (65), integrating the cross term vertically. This is (A1) with the origin shifted to the cut and parameter one. The cap may have several components above this cut. The fields are smooth through the original open wall there, and transversality at the regular cut permits the integrations on the piecewise smooth pieces. Every original roof has $\nu_x>0$.

The left side of (65) is bounded. Thus
$$
                  \int_{a}^{\infty}\int_D
                             w^{-1}|\partial_x(v/w)|^2\,du\,dx\le C
$$
after zero extension above the roof. That extension makes no jump by the zero trace. Integrating from the cut to height $x$ and using $\int_a^x w\,dx'\le w(x)^2/2$ gives (64). Another Caccioppoli estimate on bounded strips now gives uniform local $H^1$ bounds for the extended fields on every bounded part of $L_\infty$, including the first two units and both wall faces. These estimates do not integrate any unbounded energy of a limiting homogeneous wave at the positive end.

### Recovering the prescribed coefficient

Suppose some $n_j\to\infty$. The zero-extended fields have a local weak $H^1$ limit on $L_\infty$ along a subsequence, with strong $L^2$ convergence on the fixed bounded Lipschitz truncations by compactness. In particular the limit has mass one in the union of the lower half-ball and the first two units. It solves the Helmholtz equation inside $L_\infty$ by exhaustion and has zero trace on the open vertical side by the trace theorem. Each original extension has zero trace on that side since $f_j=0$ at $r=R$. On $N$ the solution has homogeneous Neumann data by even local reflection. At the lower end it is purely outgoing since the incident coefficient tends to zero.

For **each finite $j$**, imaginary flux across the lower hemisphere is exactly zero,
$$
        \Im\int_{\{x<0,\,|X|=B\}}\partial_r^{\rm sph}u_j\,
                                                \bar u_j\,dS=0 ,   \tag{66}
$$
where $\partial_r^{\rm sph}$ means the outward spherical derivative in three dimensions. This identity tests on the entire truncated domain with its actual finite positive cap. All other boundaries are Dirichlet or homogeneous Neumann. There is no replacement of that cap by a radiation condition. The end convergence above passes (66) to the limit, so its even outgoing lower reflection has zero radiated power. Rellich and continuation in the connected $L_\infty$ force the limit to vanish, contradicting the mass. Thus the $n_j$ are bounded. From now on take limits with the **actual** coefficient one, retaining (64) with a changed constant.

## 3. The infinite-tube limit and its actual edge term

Passing to a further subsequence, the zero-extended $U_j$ converge weakly in $H^1$ and strongly in $L^2$ on every bounded truncation of $L_\infty$ to $U$. Its properties are
$$
 \begin{array}{c}
 (\Delta+k^2)U=0,\qquad U|_S=0,\qquad U_x|_N=0,\\
 U=e^{ikd'\cdot u}+\text{outgoing lower wave},\qquad
       \|U(x,\cdot)\|_{L^2(D)}\le C(1+x)^2\quad(x\ge1).
 \end{array}                                                     \tag{67}
$$
The slice bound passes, for instance, by weak traces on each fixed cut. The end and boundary assertions follow as in the normalization argument. The mixed weak equation holds at the rim too. For this, first test away from the rim with tests vanishing on $S$. Extend to bounded energy tests by using logarithmic cutoffs around the rim with squared gradient cost $O(1/|\log\epsilon|)$ between distances $\epsilon^2$ and $\epsilon$, and then to general tests by truncating their real and imaginary parts.

Use $s=r-R,\ \rho=(s^2+x^2)^{1/2}$, with angular variable $\vartheta$ defined by $s=\rho\cos\vartheta,\ x=-\rho\sin\vartheta$, $0<\vartheta<3\pi/2$. Let $\theta$ denote the azimuth of $u$. Near the entire lower rim,
$$
     U(x,R+s,\theta)=A(\theta)\rho^{1/3}\cos(\vartheta/3)+O(\rho),
                         \qquad A\in C^\infty(S^1;\mathbb C).    \tag{68}
$$
If $A=0$ identically, then $U_x$ has $H^1$ energy through the rim.

Here are details for the full angular expansion assertion. In a fixed narrow collar of the lower rim the physical domain and boundary conditions commute with rotations in $\theta$. Nested angular difference quotients in the weak equation imply $\partial_\theta^q U\in H^1$ near the whole edge for each fixed $q$. Indeed the first quotient has bounded $L^2$ from the previous $H^1$ norm. Testing its equation with the quotient times a squared collar cutoff bounds its gradient on a smaller collar, and the homogeneous trace conditions are preserved. Iterate. For $W=\sqrt r\,U$ the meridian equation is
$$
        (\partial_s^2+\partial_x^2)W
              =-\big[k^2+r^{-2}(\partial_\theta^2+1/4)\big]W.
$$
Use a radial cutoff in $\rho$ equal to one near zero, put $t=\log\rho$ and extend the cut-off field by zero for large $t$. In the strip $(t,\vartheta)\in\mathbb R\times(0,3\pi/2)$ it is in unweighted $H^1$ with all fixed $\theta$ derivatives, uniformly in $\theta$. The gradient assertion follows by polar change of variables and angular Sobolev embedding in $\theta$, and the mass by Poincaré in $\vartheta$ from the Dirichlet side. The strip Laplacian has right side the above load times $e^{2t}$ and compact annular cutoff terms. Thus the load times $e^{-b t}$ is in strip $L^2$ for $b=5/4$, also with all fixed $\theta$ derivatives. The annulus meets only smooth faces.

Use Neumann at $\vartheta=0$, Dirichlet at $3\pi/2$, giving transverse exponents $\mu_l=(2l+1)/3$, $l\ge0$. Solve for a particular term equal to $e^{bt}$ times a strip $H^2$ function by the Fourier transform in $t$ and separated angular modes. The inverse denominators $[(b+i\xi)^2-\mu_l^2]^{-1}$ are bounded by $C/(1+\xi^2+\mu_l^2)$. The homogeneous difference can have no negative exponent by unweighted integrability at $-\infty$, and no growing exponent greater than $b$ by weighted integrability at $+\infty$. This leaves just
$$
            C_1(\theta)\rho^{1/3}\cos(\vartheta/3)
                              +C_2(\theta)\rho\cos\vartheta .
$$
The coefficients are smooth in $\theta$ by the same estimates and projection on a fixed strip rectangle. The remainder is uniformly $O(\rho^b)$ by strip Sobolev embedding and is meridian $H^2$ at the tip, since two physical derivatives cost at most $\rho^{-2}$ and the area factor is $\rho^2\,dt\,d\vartheta$, with $b>1$. The same holds after fixed azimuthal differentiation. The degree-one term is exactly linear in $s$. Multiplying back by $r^{-1/2}$ proves (68), continuity to the rim and the claimed energy implication if $C_1$ vanishes.

### Why the leading coefficient cannot vanish

Suppose $A\equiv0$. Choose any integer $m>k_+ R$ and project $U$ in the **limiting geometry** to the angular order $m$, calling that projection $U_m$. Since (67) holds on the complete infinite tube and its lower domain, this projection commutes with the equations and boundary conditions. Put $V_m=\partial_x U_m$. By the energy implication it belongs locally to $H^1$ through the rim. On $N$ it is zero and on $S$ it is zero as a tangential derivative of the vertical Dirichlet trace. The end at negative infinity is odd outgoing since the entire incident term in (67) has zero vertical derivative. On the truncations it is a weak Helmholtz solution with homogeneous Dirichlet data on both faces. One may use ordinary zero-trace density or the same logarithmic cutoff.

Take the full Dirichlet disk basis in this angular order, with eigenvalues $\lambda_n$. Each $\lambda_n\ge m^2/R^2>k^2$ by angular energy. Each upper coefficient of $U_m$ satisfies
$$
             v_n''=(\lambda_n-k^2)v_n,\qquad x>0 .
$$
Its growing branch vanishes by (67). Thus at a fixed positive cut, for example $x=2$, the corresponding coefficient of $V_m$ has derivative equal to $-\sqrt{\lambda_n-k^2}$ times itself. The sums converge with derivatives there by propagation from $x=1$ and the exponential factors in $\sqrt{\lambda_n-k^2}$. It follows that the imaginary flux at the upper cut is zero. In particular no arbitrary choice of radiation law in a propagating upper channel is needed.

On the domain between this cut and the lower hemisphere, Green's identity now gives zero outgoing power at the lower end for $V_m$. By odd reflection, Rellich and continuation $V_m=0$ on $L_\infty$. Thus $U_m$ is independent of $x$ in the straight open cylinder. The decaying upper coefficients show $U_m=0$ there, hence everywhere. On a fixed negative vertical ray projected in angle and sent to $x=-\infty$ this would force
$$
               i^m J_m(kr)e^{im(\theta-\theta_{d'})}=0
                        \quad\text{for every }r>0 ,
$$
since the scattered term decays, whereas the plane has exactly this coefficient. The leading power of $J_m(kr)$ at zero is $(kr/2)^m/m!$, a contradiction. This proves
$$
                                  A\not\equiv0 .                  \tag{69}
$$

The argument uses **every** available angular order in forming the actual solution and permits all low propagating and threshold channels. It only selects one closed angular order *after* reaching an infinite straight core. An incident with a finite horizontal angular expansion can lack that order. An incident with vertical dependence would leave an incoming part in $V_m$. Neither can be substituted in this proof.

## 4. Passing actual values all the way to both faces

We need local uniform convergence to $U$ of the zero extensions of $U_j$ on the closure of the limiting opening, including the lower rim. No derivative estimate on the changing boundary is required.

First the nonnegative zero extension $Z_j=|U_j|$ satisfies
$$
       \int_{L_\infty}\nabla Z_j\cdot\nabla\varphi
                    \le k_+^2\int_{L_\infty} Z_j\varphi
                       \qquad(\varphi\ge0) .                     \tag{70}
$$
This holds for compactly supported tests up to the fixed faces without a zero condition. Indeed test (60) by $\varphi U_j/(|U_j|^2+\varepsilon^2)^{1/2}$, which has zero graph trace, take real parts and discard the nonnegative gradient quadratic of the regularized modulus. Then let $\varepsilon\downarrow0$ and use the zero extension. The Neumann face gives no boundary term. Approximation or bounded truncation permits nonnegative compact energy tests in (70).

For clarity, on any fixed neighborhood of a compact portion of $\bar L_\infty$ the estimate
$$
       \operatorname*{ess\,sup}_{B_d(P)\cap L_\infty} Z_j
          \le C d^{-3/2}\|Z_j\|_{L^2(B_{2d}(P)\cap L_\infty)}
                 \qquad(P\in\bar L_\infty,\ 0<d\le d_0)           \tag{71}
$$
has constants independent of $j$. Use the ordinary $H^1\to L^6$ inequality on a larger fixed bounded Lipschitz truncation of $L_\infty$. For $p_0\ge2$ test (70) by $\chi^2 Z_j Z_{j,M}^{p_0-2}$ with $Z_{j,M}=\min(Z_j,M)$ and a cutoff in a ball of radius $b$ equal to one at radius $a<b$, gradient bounded by $C/(b-a)$. The derivative of $z\min(z,M)^{p_0-2}$ dominates $\min(z,M)^{p_0-2}$, while the square of the derivative of $z\min(z,M)^{p_0/2-1}$ is at most $p_0^2\min(z,M)^{p_0-2}$. Thus Cauchy–Schwarz on the cutoff term and Sobolev on $\chi Z_j Z_{j,M}^{p_0/2-1}$ give, on sending $M\to\infty$,
$$
      \|Z_j\|_{3p_0,B_a}
        \le\big[C p_0^2(1+k_+^2+(b-a)^{-2})\big]^{1/p_0}
                                                 \|Z_j\|_{p_0,B_b}.
$$
Here the balls are intersected with the fixed domain. The tests can first be boundedly truncated in $Z_j$ and then passed in energy at fixed $M$. Iterate $p_0=2\cdot3^n$ on radii decreasing from $2d$ to $d$ with gaps $2^{-n-1}d$. Since $\sum_n 2/p_0=3/2$, this is (71) for $d_0\le1$.

Away from the limiting side and rim, local convergence is smooth by interior estimates, including across the open free plane by reflection. On the side and rim the limit is continuous with value zero by (68) and ordinary open-side regularity. On any compact part of that zero set, take small balls with the limiting supremum on twice the balls arbitrarily small. A finite cover, strong volume convergence and (71) give uniform smallness there for the approximants. This proves local uniform convergence through the lower edge and up the side. For each individual graph the actual values are continuous up to its own corner. Indeed after the above local bound, use the power $\rho^\gamma\cos(\vartheta/4)$ for $0<\gamma$ small. In the whole sector $0\le\vartheta\le3\pi/2$ its negative Laplacian is bounded below by $c\rho^{\gamma-2}$ near zero, because the cosine is strictly positive and the radial curvature term is only of order $\rho^{\gamma-1}$. It has zero $x$ derivative on $N$. Comparison with a multiple of this power for each signed projection, using the bounded Laplacian, zero graph values and a fixed small outer arc, gives continuity and vanishing at the corner. One can perform the comparison weakly by testing the positive part and using the logarithmic cutoffs at the rim. Ordinary smooth boundary regularity applies off the corner. Thus the uniform estimates also hold for the continuous traces used next.

## 5. A local comparison in the moving sleeve

A nonzero coefficient of a *limiting* singular term does not by itself rule out zero leading singular coefficients on every approximant. We now compare on the true fluid. Choose $|\sigma|=1$ and an angular arc on which $\Re(\sigma A)\ge2a_0>0$ by (69). Use angles $\theta_0$ in a smaller arc of positive length. Choose a fixed $a>0$ so that each angular box $|\xi|\le a$, $\xi=R(\theta-\theta_0)$, lies in the first arc. For small fixed $h>0$ use
$$
              |s|<h,\quad |x|<h,\quad |\xi|<a
$$
intersected with the actual fluid $L_j$. Write $w_j=\Re(\sigma U_j)$. By (68) and §4, for all sufficiently large $j$ depending on $h$,
$$
 \begin{array}{ll}
 w_j\ge -C h &\text{throughout the box in }\bar L_j,\\
 w_j\ge c_0 h^{-2/3}s-C h &\text{where }s\ge0,\\
 w_j\ge c_0 h^{1/3}-C h &\text{on }s=h\text{ and on }x=-h.
 \end{array}                                                      \tag{72}
$$
Indeed the cosine in (68) is nonnegative throughout, bounded below for $s\ge0$ in the fluid and bounded below on the bottom since there $\vartheta\le3\pi/4$. For $0\le s\le h$ use $\rho^{1/3}\ge h^{-2/3}s$. The limit error is $O(h)$ and the uniform convergence error can be made at most $h$ after fixing $h$. All constants in (72) work simultaneously for the chosen $\theta_0$ and small $h$.

Compare from below with the parabola
$$
       B_h=c_1 h^{-2/3}s+
          P h\left(4s^2/h^2-x^2/h^2-\xi^2/a^2\right),
                  \qquad 0<c_1<c_0/2,\quad P>C+1 .               \tag{73}
$$
The physical Laplacian here is
$$
        \partial_x^2+\partial_s^2+r^{-1}\partial_s+
                                           (R/r)^2\partial_\xi^2 .
$$
Thus $\Delta B_h\ge 4P/h$ for all sufficiently small $h$, by the positive radial linear derivative and the leading quadratic contribution $6P/h$. In particular $w_j-B_h$ is strictly superharmonic by the uniform local bound. It has zero $x$ derivative on the visible plane. The other boundary inequalities are as follows.

* On the real graph inside the box one has $s\le0$ and $w_j=0$. The negative linear term in (73) dominates $4P s^2/h$ since $c_1 h^{-2/3}>4P$ for small $h$.
* On the left cut $s=-h$ the same linear term dominates the additional cost $Ch$ of (72). On $x=h$ only $s\le0$ is relevant. There the term $-P h$ pays $Ch$. It does the same on the angular cuts at $s\le0$.
* On the angular cuts at $s>0$, the second inequality of (72) pays the positive terms of (73), since $4P s^2/h\le4P s$ and $(c_0-c_1)h^{-2/3}>4P$. The remaining $-P h$ pays $Ch$. On the right and bottom use the last inequality of (72), since $B_h\le c_1 h^{1/3}+4P h$.

The comparison follows on each component by the minimum principle, reflecting through the open Neumann face. It needs no regularity at intersections of the cuts because the fields are continuous on the actual closure. In particular on $x=0$, $\xi=0$,
$$
               \Re(\sigma U_j(0,R+s,\theta_0))
                         \ge c_1 h^{-2/3}s\qquad (0<s<h).
$$
The order of choices is the limiting arc, then $a,c_1,P$, then one fixed small $h$, and finally $j$ large. This works on the same smaller arc of centers. It contradicts the chosen failures of (62).

Thus the fixed constants in (61) exist. The result tests the prescribed complete plane on all sufficiently long near-circular smooth openings in the stated sense, allowing the full cap to change without any uniform upper bound. It supplies no conclusion about a short opening, a general lower graph without this straight core or a positive overhanging side with negative vertical normal.
