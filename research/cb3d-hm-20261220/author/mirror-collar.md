# The negative annulus can be continued across the entire mirror plane

Author proof for HM. Real-analytic continuation here is a *conclusion with a collar estimate*. No continuation in a general buried chamber is assumed. The mirror and incidence are $M(x,y,z)=(-x,y,z)$ and $p=e^{iz}$ with $k=1$. Write $u=(y,z)$ and $r=|u|$. All physical hypotheses on the true obstacle $A$ and its own total wave $U$ are those in the HM statement. None is imposed on an artificial domain assembled from the two bodies.

## 1. A sufficient obstruction

If the physical $U$ on $G_A\cap\{x<0\}$ extends as a single Helmholtz solution to an open neighborhood of the whole closed half-space $x\le0$, preserving its exterior values, then
\[
                            F_A\ne F_{MA}.                         \tag{E1}
\]
Indeed otherwise the two true solutions agree in the joint unbounded component by reflection covariance, Rellich and unique continuation. Consequently $\partial_x U(0,u)=0$ for large $|u|$. The extended normal derivative is real analytic on the entire plane, hence zero everywhere on it. Even reflection of the extended negative half across this plane gives a global solution. The scattered part remains outgoing everywhere at infinity by radial covariance and $p\circ M=p$. Thus the extension equals $p$ by uniqueness of the entire outgoing wave. The original solution equals $p$ on an open fluid set and therefore on all of the connected $G_A$, impossible on its sound-soft boundary. This last step uses the actual prescribed plane. An arbitrary illumination could itself have a complete zero wall. The half-space argument is related to the empty-side case in R549. Here the negative half-space contains actual open material, and the main point is to justify continuation *through* it.

We prove (E1) uniformly for a family with a right-angle exposed crossing, a positive-area hidden disk and arbitrary completions outside a stated collar. Both the radius and the width of the annulus may be arbitrarily large. The central mirror disk is never replaced by a reflecting boundary of the original problem.

## 2. A family of annular collars

Let $c=1/\sqrt2$, $a>0$, $\mu=a/R>0$ small. Use $\varphi=\arg(z+iy)$ and $w=\varphi/\mu$, of period $2\pi/\mu$. Put $l(\eta_0)=1.50-|\eta_0|$ for $|\eta_0|\le\pi/4$. Define the physical chart by
\[
 \begin{split}
 x/a &= c-e^\tau\cos\eta+B(\sin\eta,\varphi),\\
 r   &= R+a e^\tau\sin\eta,\qquad
 u=r(\sin\varphi,\cos\varphi).                                    \tag{E2}
 \end{split}
\]
Here $B$ is real and periodic. It is analytic on a fixed complex neighborhood, with small sup norm there. To be specific one may take $B(s,\varphi)$ holomorphic on $|s|<10,\ |\Im\varphi|<2$, and divisible near $s=\pm c$ by $(s^2-c^2)^2$. The smallness is absolute and independent of $a$. The symbol $B$ denotes a scalar perturbation only in this manuscript.

Assume the following on $A$.
* The sheet $\tau=0,\ |\eta|<1.51$ is on its smooth boundary, and $0<\tau<1.51,\ |\eta|<1.51$ is in the genuine fluid, for all $w$.
* All negative material and all contacts with $x=0$ are exactly those prescribed by this lower wall. More precisely for $|r-R|\le ac$ the closed material in $x\le0$ on the line at $u$ is the interval $[f(u),0]$, where
\[
 f/a=c-\sqrt{1-s^2}+B(s,\varphi),\quad s=(r-R)/a.
\]
For $|r-R|>ac$ there is no closed material in $x\le0$.

The chart is injective in the used range. At fixed $s,\varphi$ the coordinate $x/a$ equals
$c-\sqrt{e^{2\tau}-s^2}+B(se^{-\tau},\varphi)$.
Its $\tau$ derivative is negative uniformly for $\tau\ge-.45$ and $|\eta|<1.51$ by smallness, since the magnitude of the derivative of the square root is at least $e^\tau$. The allowed $\tau$ at fixed $s$ before any local cutoffs forms an interval. The plane in the buried part is reached at
\[
 -\tau=d(\eta,\varphi)=\log\frac{\cos\eta}{c+B(\sin\eta,\varphi)},
                    \qquad |\eta|\le\pi/4 .                     \tag{E3}
\]
At fixed $\varphi$, $s=(c+B(\sin\eta,\varphi))\tan\eta$ increases strictly from $-c$ to $c$. For every $|\eta|\le\pi/4$ we have
\[
             0\le d(\eta,\varphi)<.26\, l(\eta).
\]
Indeed $\log\cos\eta\le-\eta^2/2$ and
$\log\sqrt2-.39+.26^2/2<-.009$ give a strict upper margin. The lower bound follows from the preserved roots and the small perturbation, or from $|B|\le C\|B\|_\infty(\cos\eta-c)^2$ there.

**Collar assertion.** For all sufficiently small $\mu$ and $\|B\|_\infty$ as above, depending only on these explicit chart bounds, every Helmholtz solution in that genuine fluid collar smooth up to the sheet and zero on it extends through $\tau=0$ to
\[
     -.26\,l(\eta)<\tau\le0,\qquad |\eta|\le\pi/4,               \tag{E4}
\]
and locally past the angular endpoints at each strict depth. This is a linear statement for arbitrary amplitude, valid in particular for the physical solution with every legal completion satisfying the two hypotheses. The continuing values and derivatives may be large. Only the guaranteed domain is uniform.


## 3. Tangential Cauchy data on a quantitative polydisc

For any $|\eta_0|\le\pi/4$, real $w_0$, let $l=l(\eta_0)$. The normal-coordinate derivative $\partial_\tau U(0,\eta,w)$ extends holomorphically to the polydisc
\[
           |\eta-\eta_0|<.42 l,\qquad |w-w_0|<.514 l.             \tag{E5}
\]
The claimed functions are expressed in (E2). We prove this in detail, since the mere existence of some real analytic collar is inadequate.

Lift the field to $e^{a v}U$ in an extra coordinate $v$ whose physical length unit is $a$, so that the lift is harmonic in four variables. Work on the bounded cylinder in $(\tau,\eta,w,v)$ with $0<\tau<1.505$, $|\eta|<1.505$, periodic $w$ and $|v|<10^4$. Prescribe on it the Dirichlet data of this very lift, zero on the whole bottom. No norm uniform in $a$ is needed. After dropping its positive constant factor, the matrix of the divergence form at $B=0$ is
\[
 D=\operatorname{diag}(J,J,e^{2\tau}/J,Je^{2\tau}),
       \qquad J=1+\mu e^\tau\sin\eta .
\]
This follows by the orthogonal metric $a^2\operatorname{diag}(e^{2\tau},e^{2\tau},J^2,1)$. For small $B$ the metric and divergence coefficients are small analytic perturbations, on the complex shifts below as well. More explicitly use the differentials of the displayed $x/a,(r-R)/a$, angular length $J\,dw$ and $dv$. Their unperturbed determinant in absolute value is $e^{2\tau}J$ with the chosen real orientation. The determinant and the inverse metric extend using transposes without conjugating the complex parameters. The determinant stays away from zero. These coefficients are uniformly close, as $\mu,\|B\|_\infty\to0$, to
\[
               D_0=\operatorname{diag}(1,1,e^{2\tau},e^{2\tau}).
\]
In fact $\tau$ is real on the shifted cylinder, $|\Im\eta|\le.63$ and $|\Im\varphi|\le.771\mu$. The holomorphic derivative estimates for $B$ on these smaller sets are uniform. All these closeness statements hold independently of the large period in $w$.

Let $\chi=\chi(\tau,\eta,v)$ equal one near $(0,\eta_0,0)$, supported up to the bottom but away from the other faces, $0\le\chi\le1$. We can arrange
\[
        \sqrt{p^T D_0p}\le 1.04/l,\qquad p=\nabla\chi.
\]
Use a smooth radial cut-off about $(0,\eta_0)$ in the $(\tau,\eta)$ plane supported in radius $l$, identically one near zero and of slope at most $1.03/l$. Such a cut-off is obtained by smoothing a linear decrease between two short plateaux. Multiply by a smooth cut-off in $v$ of derivative at most $10^{-3}$, compactly inside $|v|<10^4$, equal to one near zero. The bound follows since $e^\tau\le e^{1.51}$.

Shift the variables by $\chi z$, where $z=\alpha+i\beta$ has only $\eta,w$ components with complex moduli bounded by $.42l,.514l$ respectively. For real parameters this is a diffeomorphism of the cylinder onto itself. The map on the unwrapped coordinates has derivative equal to the identity plus a perturbation of norm less than one, is periodic-equivariant, and fixes $\tau,v$ and all nonbottom faces as sets. At the bottom only zero data are reparametrized. For complex parameters use the analytic coefficient formulas. We check uniform strong positivity of the real part of the transformed divergence matrix. For $D_0$ the exact matrix is
\[
 (1+p\cdot z)(I+z p^T)^{-1}D_0(I+z p^T)^{-T}.
\]
First factor the real shear $J_\alpha=I+\alpha p^T$, leaving the shear $I+i\widetilde\beta p^T$ with $\widetilde\beta=J_\alpha^{-1}\beta$. The real pulled back matrix is $D_\alpha=(1+p\cdot\alpha)J_\alpha^{-1}D_0J_\alpha^{-T}$. For a purely imaginary shear of a real matrix $D_\alpha$ the real part is exactly
\[
 D_\alpha-\frac{(p^T D_\alpha p)\widetilde\beta\widetilde\beta^T}
                   {1+(p\cdot\widetilde\beta)^2}.
\]
This follows by the rank-one inverse formula. It is positive with a uniform margin because
\[
 (p^T D_\alpha p)(\widetilde\beta^T D_\alpha^{-1}\widetilde\beta)
    =\frac{(p^T D_0 p)(\beta^T D_0^{-1}\beta)}{(1+p\cdot\alpha)^2}<1.
\]
Indeed
\[
 \sqrt{p^TD_0p}\,(|\alpha|+|\beta|)
 \le1.04\sqrt{2}\sqrt{.42^2+.514^2}<.98,\qquad D_0^{-1}\le I .
\]
The denominators are uniformly bounded away from zero and the strict margin persists in the actual matrices by the preceding closeness. The matrices are complex symmetric, so ordinary real-part positivity gives the required coercivity of the sesquilinear weak form.

For each shift solve the pulled back Dirichlet problem with the **fixed** boundary data of the lift. By coercivity on the zero-trace space its inverse exists and is holomorphic in the parameters, by the locally convergent inverse series. Subtract a fixed $H^1$ lifting of the data. Near the chosen bottom point the solution is smooth up to the flat homogeneous Dirichlet boundary with uniform estimates on each smaller parameter polydisc. For example tangential difference quotients with cut-offs and coercivity first give all tangential derivatives in $H^1$ inductively. The equation with nonzero normal coefficient recovers higher normal derivatives successively. The coefficient derivatives are bounded to each fixed order. Holomorphy of the evaluated normal derivative follows also by approximating this derivative by interior difference averages of the $H^1$ solution, uniformly on compact parameter sets by these estimates. For real shifts uniqueness identifies the solution with the original lift composed with the shift. At the center the shift is constant, so evaluating the $\tau$ derivative at $v=0$ proves (E5). This argument resolves the possible cost of an unknown high-frequency response elsewhere on the real boundary. It needs no prescribed upper bound on that response.

## 4. From the Cauchy data to the plane

In the chart (E2) put $d=.26l,\ b_1=.42l,\ b_2=.514l$. The unlifted Helmholtz equation can be solved for $\partial_\tau^2 U$. At $\mu=B=0$ in the dimensionless coefficient limit it reads
\[
          \partial_\tau^2 U=-\partial_\eta^2 U-e^{2\tau}\partial_w^2 U
                                   -a^2e^{2\tau}U .
\]
The principal coefficients of the solved equation converge to these on a slightly larger complex polydisc than $(d,b_1,b_2)$ centered at $(0,\eta_0,w_0)$. Indeed the metric uses only the same differentials as in §3, now with complex $\tau$ satisfying $|\tau|\le.4$ and $|\Im\eta|\le.65$ on a sufficiently slightly enlarged polydisc, while $|\Im\varphi|=O(\mu)$. The two meridional differentials remain invertible since their unperturbed determinant is $\pm e^{2\tau}$. The coefficient of $\partial_\tau^2$ before division is likewise bounded away from zero. All bounds are uniform in the real phase $\varphi_0=\mu w_0$. By the Cauchy coefficient bounds this convergence holds also in the norm given by the sum of absolute Taylor coefficients times $(d,b_1,b_2)$ to their respective powers. The lower coefficients have finite norms, possibly large in $a$.

Here is the explicit Cauchy majorization. For each principal derivative on the right, count its Taylor coefficient norm times the inverse radii of its two derivative variables, counting multiplicities. At the limiting principal part the sum multiplied by $d^2$ is
\[
       d^2\left(b_1^{-2}+e^{2d} b_2^{-2}\right)
         \le .26^2(.42^{-2}+e^{.78}.514^{-2})<.95.              \tag{E6}
\]
Hence the sum for all principal terms including the mixed $\tau$ derivatives is strictly less than $d^{-2}$ for sufficiently small $\mu,\|B\|_\infty$. Reduce all three radii by a common factor arbitrarily close to one if needed for the data estimates below. The strict inequality persists, since the coefficient norms only decrease. Use the reduced radii in
\[
     V=C(1-z)^{-m},\qquad
     z=\tau/d+(\eta-\eta_0)/b_1+(w-w_0)/b_2 .
\]
All comparisons here are between absolute power series coefficients. Multiplying $V''(z)$ by a coefficient series costs at most its above norm. In fact multiplying by any one monomial in the normalized variables has coefficientwise cost at most one, by monotonicity of the positive rising factorial and multinomial coefficients. Also $V'\preceq V''/(m+1)$ and $V\preceq V''/[m(m+1)]$. Choose the integer $m$ large enough that the lower-order costs are absorbed by the strict margin in (E6). The initial zero data and the initial $\tau$ derivative from (E5) are majorized by $V(0,\cdot)$ and $\partial_\tau V(0,\cdot)$ for sufficiently large $C$, by the smaller radii. Thus the recursion in the $\tau$ degree majorizes all coefficients, since the right side has at most one $\tau$ derivative. This proves convergence throughout the open weighted diamond, in particular at every strict depth in (E4), using factors approaching one.

The resulting local solutions agree with the true solution for small positive $\tau$ by equality of Cauchy data and extension by zero of the difference across the smooth Dirichlet sheet. They agree on overlaps by continuation. One can also see the gluing on each fixed real angular pair, since the overlapping real normal intervals meet $\tau=0$ and have the same germ. This provides the single analytic continuation in (E4), including neighborhoods of the endpoints.

At fixed $s,\varphi$ between the crossing circles, moving from the sheet to $x=0$ makes $|\eta|=|\arcsin(se^{-\tau})|$ nondecreasing. Its final value is at most $\pi/4$, and $l(\eta)$ is smallest there. The final depth is strictly less than $.26l$ by (E3), so the whole segment remains in the guaranteed region. This covers the negative material and an open neighborhood of its planar endpoints. On its fluid side the local extension is the given $U$. The projected interval description in §2 makes the extension unambiguous with the true negative fluid everywhere else. More explicitly, on the inner projection where material has positive clearance from the plane, only the original fluid is needed. At the two meeting circles use small neighborhoods in the chart where the real $\tau\ge0$ side is the original fluid and the other side is material. Elsewhere in the negative material the projected segment just constructed contains no other fluid. Together these neighborhoods give a single solution on a neighborhood of $x\le0$. This proves the collar assertion and (E1).

In particular, independence of the shapes away from this collar is genuine. No use has been made of an elliptic continuation radius asserted solely from a $C^\infty$ norm, of matching in the hidden disk, or of simplicity or multiplicity of an interior mode.

## 5. Finite examples and geometric margins

Take any fixed even $L\ge6$ and
\[
 B(s,\varphi)=\gamma(s-c)^5\left(\frac{s+c}{2c}\right)^2
                      +\varepsilon(s-c)^L(s+c)^2\cos\varphi       \tag{E7}
\]
with $\gamma$ sufficiently small and then $0<|\varepsilon|$ sufficiently small. Define the two graphs on $-\sin(1.51)\le s<1$ by
\[
  f/a=c-\sqrt{1-s^2}+B,\qquad g/a=c+\sqrt{1-s^2}+B .
\]
At $s=1$ the two branches are one smooth fold. In fact with signed $\lambda$, $s=\sqrt{1-\lambda^2}$, the $x/a$ coordinate is $c+\lambda+B(\sqrt{1-\lambda^2},\varphi)$ with derivative one at zero. For $s\le-\sin(1.52)$ continue towards $r=0$ by the two elliptic paraboloids
\[
  f_*/a=c+\tfrac12+.01(y^2+2z^2)/R^2,\qquad
  g_*/a=c+2+.01(2y^2+3z^2)/R^2 .
\]
Between $s=-\sin(1.52)$ and $s=-\sin(1.51)$ interpolate the graph pair by a common convex cut-off, strictly between zero and one and analytic on that open interval, flat relative to its endpoint values. For instance normalize the two positive functions $\exp(-1/t)$ and $\exp(-1/(1-t))$ after affinely rescaling the interval to $(0,1)$. Take $A$ between the two graphs over $r<R+a$.

The fluid collar of §2 is genuine. For $|s|\le \sin(1.51)$ this follows from monotonicity at fixed $s$ through $\tau=0$. Even for $\sin(1.51)<|s|<1$ the same formula can be used up to $|\eta|<\pi/2$ to compare with the uncut lower graph. Its extra inner interpolation only raises the lower graph. On the central continuation the chart with $0<\tau<1.51$ has $x/a<c+.1$ for small perturbations, below $f_*/a$. For $s>1$ the points are outside the projection, and at $s=1$ the chart at positive $\tau$ is strictly to the left of the fold. This verifies the collar without requiring a full torus surface on either side.

In the toroidal band $g-f=2a\sqrt{1-s^2}$, $g>0$, $g+f\ge ac$ for small perturbations. The lower graph has exactly the two prescribed zeros, with slopes $-1,+1$ at $s=-c,+c$ respectively. This follows from compactness away from the simple roots, divisibility at the roots and the unchanged fold margin. The interpolation and central graphs are positive and strictly ordered. Thus the two true crossing circles have radii $R-ac$ and $R+ac$ and the outer crossing is orthogonal. Interior overlap is a solid annular region. As in the fiber description of HM, $H$ is the central gap $|x|<f$ on $r<R-ac$ and $E$ contains the outer gap. The latter reaches infinity on the mirror plane. In particular
\[
 |I|=\pi(R-ac)^2,\qquad
 |H|\ge 2a(c+1/2)\pi(R-a)^2,\qquad
 |A\triangle MA|\ge 3a\pi(R-a)^2 .
\]
The last two bounds use just the central disk $r<R-a$. The graphs joined by their smooth fold form one compact smooth embedded sphere with material on one side. Vertical open segments connect to the midpoint graph over the connected projection disk. The two exterior wings connect through the complement of the projection at large $|x|$, so the own exterior is connected. There is no self-intersection and both bodies are legal, with $JA=A$.

There is no open rotational subpatch. On the connected analytic uncut outer band, which includes the fold, an infinitesimal rigid field $l+\Omega\times X$ tangent on an open patch is tangent throughout by analyticity. At the fold the surface normal is $(0,\sin\varphi,\cos\varphi)$ and $x$ has a nonconstant first harmonic. The identity
\[
 l_y\sin\varphi+l_z\cos\varphi+
      x(\Omega_z\sin\varphi-\Omega_y\cos\varphi)=0
\]
forces $\Omega_y=\Omega_z=0$ by the two second harmonics and then $l_y=l_z=0$. On the graph, averaging the remaining identity in $\varphi$ gives $l_x=0$, and the nonconstant angular coefficient gives $\Omega_x=0$. On the central elliptic paraboloids there is no nonzero tangent rigid field either. In the graph identity the mixed rotation components vanish by the cubic terms, the axial rotation by the unequal quadratic coefficients and then translations by the lower terms. In the transition, an open tangency would extend through the analytic transition to an endpoint where it has the same jets as on an analytic uncut graph, forcing a forbidden tangency there. This proves the assertion for the whole wall.

The exclusion (E1) now applies independently of any edge recurrence. The next section checks that it can still apply after any specified *finite* list of local formal compatibility conditions has been paid by two independent mirror-even, $J$-even Helmholtz jets.

## 6. A two-phase formal rim test independent of the continuation proof

We tune the radial part of (E7) first. No pressure or full-wave field is inferred from the following formal series. They concern only the local differential and boundary equations. This direct derivation provides a check against HT/author/edge.md without using any prior audit of it.

Let $r_o=R+ac$, $h=r_o/a=1/\mu+c$, $T=(r-r_o)/a$, $Y=x/a$. For one angular mode $\cos(n\varphi)$ remove $r^{-1/2}$ from the physical solution. The equation for the remaining factor is
\[
 (\partial_T^2+\partial_Y^2)V+
        \left(a^2+\frac{1/4-n^2}{(h+T)^2}\right)V=0 .
\]
Seek $V$ even in $Y$. At $\varepsilon=0$ the positive ray's graph is
\[
        Y=c-\sqrt{1-(c+T)^2}+\gamma T^5+O(T^6),
\]
the other its negative. In the complex meridian plane use
\[
        z=T+iY,\qquad \zeta=u+iv=z/(1+cz).
\]
The unperturbed circular arcs pass through $0,-2c$ and hence map to the straight rays $v=\pm u$ by this Möbius map, whose derivative at zero is one. The changed graphs become $v=\pm(u+\gamma u^5+O(u^6))$. The transformed equation has the planar Laplacian plus the potential
\[
  \mathcal V=|1-c\zeta|^{-4}
     \left(a^2+\frac{1/4-n^2}{(h+\Re(\zeta/(1-c\zeta)))^2}\right).
\]
Write its quadratic part as the sum of a multiple of $u^2+v^2$ and $Q_n(u^2-v^2)$. Direct expansion using $\Re z=u+c(u^2-v^2)+O(|\zeta|^3)$ and $|1-c\zeta|^{-4}=1+4cu+c^2(10u^2-2v^2)+O(|\zeta|^3)$ gives
\[
                  Q_n=3\left[a^2+(1/4-n^2)\frac{(h-c)^2}{h^4}\right].
\]

At homogeneous degree $j$ in this transformed equation, solving for the degree-$j$ term from all earlier ones leaves one free even harmonic $H_j=\Re\zeta^j$. Indeed $\Delta$ maps even degree-$j$ polynomials onto the even degree-$(j-2)$ ones, as follows from $\Delta(|\zeta|^{2s}H_l)=4s(l+s)|\zeta|^{2s-2}H_l$. The trace on the first ray determines this free coefficient unless $j\equiv2\bmod4$. The second trace is then identical by evenness. Consider a unit free choice at order $m\equiv2\bmod4$, $m\ge2$, with all earlier terms zero. It contributes no obstruction until degree $m+4$. At degree $m+1$ the correction is zero. At $m+2$ it is a multiple of $|\zeta|^2H_m$ and vanishes on the rays. The terms at $m+3$ do not enter the equation or perturbed ray conditions at $m+4$, because the first boundary displacement has degree five and there are no first derivatives in the transformed equation.

Put $B_m=\Im(1+i)^m\ne0$. At $m+4$ the radial terms produce only multiples of $|\zeta|^4 H_m$ vanishing on the rays. The anisotropic forcing $-Q_n(u^2-v^2)H_m$ has the particular solution
\[
 -Q_n\left[\frac{|\zeta|^2 H_{m+2}}{8(m+3)}
              +\frac{|\zeta|^6 H_{m-2}}{24(m+1)}\right].
\]
Indeed $(u^2-v^2)H_m=(H_{m+2}+|\zeta|^4 H_{m-2})/2$. On $v=u$ the coefficients of $H_{m+2},H_{m-2}$ are $-2B_m,B_m/2$ respectively. The wall displacement adds $-\gamma m B_m/2$ from $\partial_v H_m$. Thus the trace obstruction caused by this free choice is the scalar
\[
       m B_m\left\{\frac{Q_n}{3(m+1)(m+3)}-\frac{\gamma}{2}\right\}.    \tag{E8}
\]

Fix an integer $N\ge3$, or allow it to grow with $\mu^{-1}$. Put
\[
 D=\frac{2N+1}{48},\qquad
 R=\frac{\sqrt{N^2-15D-1/4}}{(1+c\mu)^2},\qquad
 a=\mu R,\qquad \gamma=-\frac{2\mu^2 D}{(1+c\mu)^4}.             \tag{E9}
\]
For $\mu\downarrow0$ take $\mu^2N\to0$, for instance $N=\lceil\mu^{-3/2}\rceil$. Thus the perturbation is as small as needed while both $R$ and $a$ can grow without bound. Formula (E8) vanishes for $(m,n)=(2,N)$ and $(6,N+1)$. To check it, divide the equality by $\mu^2/(1+c\mu)^4$ and use $(m+1)(m+3)=15,63$ in the two cases. At any subsequent resonance of that same $n$, the scalar (E8) for a new free choice is nonzero, since $\gamma\ne0$ and $(m+1)(m+3)$ has changed strictly.

For the first series start with $H_2$ and for the second with $H_6$, setting lower orders to zero. The first compatibility for each holds by (E9). At every later resonant order use the free parameter from four orders previously to pay the current equation. Concretely first solve the three intervening nonresonant equations as affine functions of that free parameter. Its coefficient at the new resonant equation is exactly (E8) by linearity, with the corresponding later $m$. The parameter chosen at the new resonant order does not enter this equation. This defines both formal series consistently. They need not converge. The real modes $\cos(N\varphi)$ and $\cos((N+1)\varphi)$ are both $J$-even and the two series are independent. Their leading angular coefficients have no common zero.

For any prescribed finite order choose $L$ in (E7) even and larger than that order by at least six. The nonzero angular perturbation retains all these formal traces through the requested order. The PDE itself in the ambient coordinates did not change. These statements do not prescribe actual scattering Cauchy data or even assert that the leading amplitudes of an actual solution would equal the constructed ones. They show that paying arbitrarily many algebraic edge tests with two formal phases does not address the real continuation obstruction in §§1–4. Each individual perturbed body above is ruled out with its **whole** physical solution.

## 7. Limits of this result

The proof uses an actual Dirichlet solution on a genuine fluid collar crossing both lips. With only $Ta=\beta$ the glued negative-side solution can have a mixed-boundary edge at one end and arbitrary aperture data at the other. In particular it need not have the smooth homogeneous Dirichlet collar in (E2) extending past the two circles. These estimates do not disprove (5) alone on this geometry. They prove that (4) cannot be jointly satisfied here and that the true nonlinear projection (8) cannot vanish. The material geometry outside the collar did not enter the exclusion. Losing the prescribed collar and its analytic estimates removes the continuation guarantee. No conclusion on unrestricted reflection, the general crossing problem or general CB follows.

