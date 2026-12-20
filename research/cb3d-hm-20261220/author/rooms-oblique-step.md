# Transfer of an oblique pole from a vertical cylinder with a shaped cap

Author proof for HM95. The input estimates on ordinary smooth graphs are proved in [rooms-oblique-rough.md](rooms-oblique-rough.md), §§1–4, and [rooms-oblique-closed.md](rooms-oblique-closed.md), §§1–3. The rough paper is used for its estimates, **not** for a pole exclusion with a nonflat limiting cap. The main new point here is to identify a common analytic determinant across a change of geometry that creates a vertical side and a reentrant rim. The pole is auxiliary. None of the conclusions enforces the plane datum in (O4) of oblique.md.

## 1. Transfer statement

Use $X=(x,u)$, $r=|u|$, $D=\{r<R\}$ with $0<R<\infty$. Write $N=\{x=0,r>R\}$. All graphs are real. Let $t$ range over a compact metric parameter space. Take a continuous family in $C^\infty(\bar D)$ of strictly positive caps $c_t$ with
$$
 c_t(u)=H_t>0\qquad(R-\delta<r\le R)
 \tag{38}
$$
for a common $\delta>0$. In particular one may take $R=1$, $c_t=H+\ell+\tau p(u)$, $p$ smooth with compact support in the disk, $H$ large but finite and the parameters in compact sets preserving positivity. More interior terms can be present. At the limit, denoted by index $0$, use
$$
 L_{0,t}=\{x<0\}\cup\{u\in D,\ x<c_t(u)\},\qquad
 S_t=\{r=R,\ 0<x<H_t\}.
$$
For indices $j\ge1$ let $f_{j,t}$ be smooth on $\bar D$, continuous in $C^\infty$ in $t$ for each $j$, zero with outward radial derivative one on the rim. Set $L_{j,t}=\{x<h_{j,t}(u)\}$ with $h_{j,t}=f_{j,t}$ in the disk and zero off the disk. Suppose $\epsilon_j\downarrow0$ and
$$
 \begin{array}{ll}
 |f_{j,t}-c_t|\le\epsilon_j & (r\le R-\epsilon_j),\\[2pt]
 -\epsilon_j\le f_{j,t}\le H_t+\epsilon_j & (R-\epsilon_j<r<R).
 \end{array}                                                    \tag{39}
$$
In particular the sleeve may first have a negative annulus, then turn up to the cap. There is no uniform slope bound, no common smoothness norm and no angular restriction in (39).

Write $g$ for the roof $c_t$ or $f_{j,t}$ as appropriate and $\Gamma$ for its open graph. At index zero use $S=S_t$, otherwise $S=\varnothing$. The pole problem is
$$
 \begin{split}
  (\Delta+k^2)V&=0,\qquad V|_{N\cup S}=0,\\
    J_g\partial_\nu V&=\operatorname{div}_u(b V_g)\quad\hbox{on }\Gamma,
       \qquad b=\nabla g,\quad J_g=\sqrt{1+|b|^2},\quad V_g=V|_\Gamma .
 \end{split}                                                     \tag{40}
$$
Here $\nu$ points out of the lower domain. Use $H^1$ on bounded truncations, the weak graph pairing of (1) of the rough paper, and the outgoing odd spherical end. At index zero $b$ is compactly supported, so the graph pairing involves no edge convention. The vertical side is **Dirichlet for $V$**. When the end is continued a little below the real axis, outgoing refers to the analytically continued outgoing spherical coefficients.

**Theorem.** Around any compact interval of positive real frequencies there is a connected bounded complex neighborhood, also containing $i$, and a single finite-dimensional determinant construction giving $d_{j,t}(k)$ for $j=0$ and all sufficiently large $j$. On this neighborhood the functions are holomorphic in $k$, continuous in $t$ and equal one at $i$. They detect exactly the full pole set of (40). Moreover
$$
      d_{j,t_j}(k_j)\longrightarrow d_{0,t}(k)
       \qquad(t_j\to t,\ k_j\to k)
 \tag{41}
$$
as $j\to\infty$, locally uniformly on compact frequency sets and uniformly in the parameters in the corresponding uniform comparison. The same conclusions hold within any fixed preserved symmetry summand below. In particular:

* For radial graphs use the axisymmetric summand, or a single angular character, or the whole space. For $J$-invariant graphs, $J$ reflection in one horizontal coordinate, use either parity or the whole space. Symmetry is needed for the summand and never for the full determinant. No angular orders are omitted in the full problem.
* The construction can be chosen to give the same determinant on a fixed preserved summand also as a factor of the full one. On each individual geometry the order of a zero equals the local analytic Fredholm multiplicity of (40) on that space, as shown in §7. The proof of crossing in §8 only needs the zero-set conclusion.
* Suppose in the limiting problem on the chosen summand a single isolated branch $k=\kappa(t)$, for a real scalar $t$ near $t_0$, crosses the positive real axis, with $\Im\kappa$ changing sign and $\kappa(t_0)=k_0$ real. Assume locally this is the whole zero set and the crossing is isolated. Then for all sufficiently large $j$ the actual smooth graphs have a real positive pole at some real $t$ near $t_0$. One can choose such pairs tending to $(t_0,k_0)$. Poles on the two sides persist on their respective sides for nearby fixed parameters on either side of the crossing. No assertion about reality of a pole at a *fixed* parameter follows from complex continuity alone.

A crossing obtained only on a radial summand transfers first to radial sleeves. To break radial symmetry while keeping $J$, apply crossing stability to the **whole $J$-even determinant** when its local degree is nonzero. For example, if the other even summands are invertible there, the radial degree suffices. An overlapping crossing on another summand must be counted, not simply dropped.

## 2. Common mixed estimates including a vertical side

Suppress indices when unambiguous. Use the weight $S_*=e^{\alpha_0\chi}$ of (25) in the closed paper, with $\chi=0$ near a large fixed ball containing all changes, $\chi$ radial, $|\nabla\chi|\le1$, equal to radius minus a constant far out. Take $0<\alpha_0<1/4$ small enough that
$$
                  (-\Delta+1)S_*\ge S_*/2 .
$$
The data space $\mathcal C_L$ on each closure consists of continuous $F$ with $F/S_*\to0$ at infinity, norm $\|F\|_*=\sup |F|/S_*$. Use $X_D=C(\bar D;\mathbb C)$ with its uniform norm. Define
$$
 \begin{split}
 A_L(k)a=W,\qquad
   (\Delta+k^2)W&=0,\quad W_x|_N=0,\\
   W|_\Gamma&=-a(u),\qquad W|_S=-a(R,\theta).
 \end{split}                                                    \tag{42}
$$
Use the even outgoing end, with continuous data obtained by uniform approximation. At $k=i$ we will also use a fixed smooth compactly supported volume load.

Choose a compact connected path set in the closed upper half-plane containing the interval and $i$, away from zero. In a sufficiently small complex neighborhood $\mathcal O$ of this set, with $\Im k>-\alpha_0/2$ on its closure, the mixed inverses exist and
$$
                     \|A_L(k)a\|_*\le C\|a\|_\infty .
 \tag{43}
$$
The assertion is uniform for all limiting parameters and all sufficiently large $j$. For an added fixed smooth load at $i$ there is an additive constant. For convergent frequencies and uniformly convergent planar data, the fields converge along the moving domains in the following sense. If $L_n\to L$ denotes parameters tending to a limit at index zero with $j\to\infty$, or convergence at a fixed index, then
$$
   \|W_n-\widetilde W|_{\overline{L_n}}\|_*\longrightarrow0            \tag{44}
$$
for any continuous ambient extension $\widetilde W$ of the limiting field whose weighted tail vanishes. Such extensions exist, for example by extension of the weighted function on the one-point compactification. This formulation matters at a vertical side, where clipping an ambient vertical ray off the disk to height zero would give the wrong values.

Here are details establishing (43)–(44). Use an enclosing truncating sphere with a fixed free annulus to spare. The exact outgoing spherical Dirichlet-to-Neumann maps on even or odd functions are analytic near the compact path set. Their coefficients are $-(l+1)/B+O(1)$ at truncation radius $B$, with a compact difference from the static principal map by the terminating spherical Hankel expansion in §2 of the rough paper. The mixed problem on each fixed Lipschitz geometry is Fredholm of index zero. At positive real frequencies imaginary flux and exterior uniqueness prove injectivity. At $i$ or on the path in the open upper half-plane use the decaying energy identity. One can take the path in this union. Thus around each limiting parameter and frequency the usual fixed-domain pullback, translating the cap away from the lower rim and rescaling the vertical side, gives invertibility in a neighborhood. Equivalently the compactness argument below gives the uniform neighborhood directly by contradiction at a limit frequency.

Use the fixed comparison domain
$$
                \{x<0\}\cup\{u\in D,\ x<H_*\}
$$
inside the sphere, where $H_*$ strictly exceeds every height. Zero graph-trace functions with zero side trace if there is a side extend by zero in this domain with unchanged $H^1$ norm. Their traces on its vertical side are zero. For a weak limit along (39), vanishing above the limiting cap holds by local exhaustion in the open cylinder, and zero trace on the vertical side passes by the fixed trace. Thus the limiting Dirichlet partition is the one of (42). Interior compact sets of the limiting fluid and compact free-plane pieces away from the rim are eventually in the corresponding fluid or plane neighborhoods. On these sets use interior estimates with even reflection as appropriate. For a sequence approaching a fixed positive index the usual smooth graph pullback suffices.

For clarity, if the mixed kernel failed to be zero arbitrarily close to the path set with $j\to\infty$, normalize its truncated volume $L^2$ norm to one. On a fixed annulus inside the free collar the exterior cutoff representation bounds all end traces and gives convergence on a subsequence with the continued outgoing end. This uses the convolution of the compact cutoff residual with the outgoing fundamental solution after reflection, justified also for continued frequencies by the regular/outgoing Wronskian. Outside the truncation the resulting bound is $C e^{\alpha_0|X|/2}/|X|$. The energy estimate gives bounded $H^1$ on the truncation. The zero-extension argument gives a limiting solution of volume norm one by compactness, contradicting mixed uniqueness. In passing the weak equation one can first avoid the Dirichlet boundary and the two rims, then use logarithmic rim cutoffs and ordinary zero-trace approximation as in the rough paper. This gives uniform invertibility in the sense of absence of kernels in a common neighborhood, and Fredholm gives solvability there. For uniform $L^2$ bounds by the size of the data, use the same argument with the truncations
$$
    T_M(W)=(1-M/|W|)_+W,\qquad M=\|a\|_\infty\longrightarrow0
$$
after normalization. The derivative of the truncation in real value coordinates is symmetric between zero and one. Testing with the truncation and a cutoff supported through a free annulus thus bounds its gradient while $|W-T_M(W)|\le M$. These are precisely the estimates in §2 of the rough paper. A bounded fixed load divided by a diverging volume norm tends to zero in the same tests. The level-set bound there, testing above the data level and the uniform outer sphere bound with the phase times $(|W|-l)_+$ and using zero-extension Sobolev on the fixed comparison domain, gives a uniform supremum bound on the truncation. The free end estimate proves (43).

For smooth data use a smooth planar lift independent of $x$ near the walls. The mixed solutions minus this lift have bounded $H^1$ after zero extension and converge in local mass to the lifted limiting solution. This follows by testing after lifting, the preceding bounds and uniqueness. To justify uniform convergence, first observe that the lifted difference on the limit is continuous with value zero on the Dirichlet faces. At the lower rim put $s=r-R,\ \rho=(s^2+x^2)^{1/2}$, with angle $\vartheta$ measured from the positive $s$ ray into $x<0$ and then around to the vertical side. The function
$$
                      \rho^\gamma\cos(\vartheta/4)
$$
satisfies $-\Delta B\ge c B/\rho^2$ for a small fixed $\gamma>0$, uniformly over $0\le\vartheta\le3\pi/2$ and small $\rho$. It has zero $x$ derivative on $N$. This is the first barrier of (12) of the rough paper. Comparison for each signed real component against a fixed large multiple bounds the lifted difference by $C\rho^\gamma$ for limiting and approximating geometries. The loads are bounded by (43) and smoothness of the lift. This comparison works weakly using the positive part with a logarithmic cutoff at the rim, and the whole vertical side is Dirichlet. At the upper right-angle edge of the limit one can use the same power about the upper edge, with angle measured from one face in the $\pi/2$ wedge, now with both faces Dirichlet. On open smooth patches ordinary local regularity suffices.

For compact neighborhoods of the limiting Dirichlet faces away from the lower rim (including the upper edge and the vertical side), extend the lifted differences $v_n$ by zero also into ambient space locally. They satisfy
$$
                          \Delta |v_n|^2\ge-C
$$
in distributions by zero Dirichlet trace and the bounded loads and values. This follows by testing with the field times a nonnegative scalar test. The mean-value bound on a ball by the mean on a slightly larger ball plus $C$ times radius squared, applied to this inequality, now gives uniform smallness near those faces. Indeed use the continuous zero extension of the limiting lifted difference, a finite cover by small balls and then strong local $L^2$ convergence. The lower rim has already been controlled uniformly. The only possible finite cluster points of points of $\overline{L_n}$ belong to $\bar L$ by (38)–(39). These facts prove (44) on compact sets by interior and free-plane convergence. The end estimate controls the weighted tail. Approximation by smooth planar data proves (44) and continuity on each closure for general continuous data. For the added load at $i$ the same proof applies.

For fixed $L$, $A_L(k)$ is holomorphic into bounded operators from $X_D$ to $\mathcal C_L$. For smooth data use the analytic variational inverse, interior point evaluations and the end formula. Uniform bounds give Cauchy's integral identity also in the weighted norm by evaluation in the open fluid and continuity, and then as an operator identity by density.

## 3. Positive mass and the vertical side

For smooth compact ambient $F$ use the following problem on the **same** domain:
$$
 \begin{split}
   (-\Delta+1)Y&=F_x,\qquad Y|_{N\cup S}=0,\\
   J_g\partial_\nu Y&=\operatorname{div}_u(bY_g)
                           \qquad\text{on }\Gamma .
 \end{split}                                                     \tag{45}
$$
Solve in full $H^1$ at the decaying end. The real part of the drift term in the form is $-\tfrac12\int_D\operatorname{div}b\,|Y_g|^2$, a compact trace form on each fixed geometry. At a vertical side this computation uses the compact support of $b$ in (38). Coercivity up to this compact form gives index zero. The estimates below show uniqueness, so no smallness of the interior cap slope is necessary.

Given any solution, write
$$
 U(x,u)=\int_{-\infty}^x Y(t',u)\,dt',\qquad q=-U|_\Gamma .
$$
The integral converges since the odd end decays exponentially outside the support of the load, by a cutoff and the free massive kernel. The identities are
$$
 \begin{array}{rlrl}
 (-\Delta+1)U&=F,&\qquad(-\Delta_u+1)q&=-F|_\Gamma,\\
 U_x|_N&=0,& U|_S&=-q(R,\theta).
 \end{array}                                                     \tag{46}
$$
For the first use differentiation in $x$ and decay. The graph identity follows from
$$
 (-\Delta_u+1)(U|_\Gamma)
       =F|_\Gamma-\operatorname{div}_u(bY_g)+J_g\partial_\nu Y
$$
on the open graph, or first on inward translates and then by weak Green testing. The side identity needs the regularity discussed next. The primitive belongs locally to $H^1$ up to the boundary, by integration of weak horizontal derivatives on bounded vertical fibers from a common low plane. Its roof trace belongs to $H^1(D)$ by the same calculation and the graph trace term $bY_g$.

On ordinary graphs use the individual regularity and each-ray condition (4) of the rough paper, as extended to (45) in §2 of the closed paper. In particular $q$ is smooth up to the rim. For a smooth extension $\widetilde q$ through it,
$$
  \int_0^{\delta_L}|U(0,R+s,\theta)+\widetilde q(R+s,\theta)|^2
                          \frac{ds}{s^3}<\infty
                             \quad\text{for every }\theta .        \tag{47}
$$
This is an individual statement, with no common bound and no exceptional angular set.

Here is the replacement at index zero. In the radial collar of (38) the physical domain and boundary conditions for $Y$ are invariant under rotations, including both edges, with homogeneous Neumann on the flat roof and homogeneous Dirichlet on the side and plane. All angular derivatives of $Y$ are locally $H^1$ there, up to the entire side, by angular difference quotients with nested radial and vertical cutoffs. In detail, take the difference quotient on a rotationally invariant neighborhood, where the equation and homogeneous conditions commute with it. The quotient is bounded in $L^2$ by the angular derivative of the previous order in a slightly larger neighborhood. Test by the quotient times a squared cutoff equal to one on a smaller one. Cauchy–Schwarz on the cutoff derivative and the smooth load gives a uniform local $H^1$ estimate. The tests preserve the Dirichlet traces, so the argument also works at the reentrant edge. Iteration gives every fixed order, without angular symmetry of the solution.

Integrating from a common lower interior slice gives the corresponding statements for $U$ and the angular derivatives of its top trace in $H^1$ on the collar of the disk. Thus its circle trace is smooth and (46) gives $q\in C^\infty(\bar D)$ by ordinary planar Dirichlet regularity. In the meridian coordinates the derivatives $U_{xx},U_{xr}$ are locally in $L^2$ by the estimates on $Y$. The equation
$$
           U_{rr}=U-F-U_{xx}-r^{-1}U_r-r^{-2}U_{\theta\theta}
$$
gives the same for the remaining second derivative, also through each fixed angular order. Angular Sobolev embedding with values in the meridian $L^2$ spaces gives $H^2$ on **every** meridian, uniformly in angle for this fixed choice of geometry and smooth load. In particular the function is continuous through both corners with any fixed Hölder exponent less than one on the meridians. One may use the ordinary Sobolev extension on a Lipschitz planar sector. The side trace is constant in $x$ since its tangential derivative is the zero trace of $Y$, and continuity up to the cap proves the side identity of (46). Along the full side and near both edges we thus have, for any fixed $0<\nu<1$,
$$
               |U(x,R-h,\theta)+q(R,\theta)|\le C_\nu h^\nu
                       \qquad (-h\le x\le H_t)
 \tag{48}
$$
where $h>0$ is a small distance. No assertion of (47) at a vertical side is made.

For either geometry,
$$
                     \|q\|_\infty,\ \|U\|_*\ \le 2\|F\|_* .        \tag{49}
$$
The smooth graph proof is (31) of the closed paper. At index zero suppose $M=\max_{r=R}|q|>2\|F\|_*$ and rotate by $\sigma$ of modulus one so that the maximum is attained as a real projection. By the planar maximum principle $\Re(\sigma q)\le M$ on $\bar D$. Then
$$
                         Z=M S_*+\Re(\sigma U)
$$
has nonnegative Dirichlet data on cap and side, Neumann zero on $N$, a strictly positive mass load, and is positive at infinity. The maximum principle gives strict positivity in the fluid and on the open free plane. In a fixed small rim sector $0\le\vartheta\le\omega'$ with
$$
                3\pi/4<\omega'<\pi,\qquad
                \lambda=\pi/(2\omega')<1
$$
compare $Z$ from below with a small positive multiple of
$$
                   \Xi=r^{-1/2}\rho^\lambda\cos(\lambda\vartheta).
$$
This lies on the Neumann condition at zero angle, vanishes on the other ray and satisfies $(-\Delta+1)\Xi=(1-1/(4r^2))\Xi$. Its bounded load is paid by the positive load and its value on the fixed outer arc by strict positivity on a compact set, uniformly in angle. At a maximizing ray $Z=0$ at the vertex and $Z=O(\rho^\nu)$ by the meridian estimate with $\nu>\lambda$, impossible on the plane ray. This bounds $M$. The planar and volume maximum principles in each signed projection now give (49). For $F=0$ this proves injectivity of (45) as required.

Write $Q_L F=q$ and $\mathcal R_L F=U$, extending to $\mathcal C_L$ by (49) and density of smooth compact restrictions. Equations (46), the Neumann condition on the open plane and all continuous trace values pass by uniform approximation and interior testing with plane reflection. We will need the weak derivative of this primitive. Fix $\alpha_0<\beta<1$ and $\omega=e^{-\beta\chi}$. The construction gives a continuous map $F\mapsto \omega Y$ into $H^1(L)$ for each fixed $L$, where $Y=\partial_x \mathcal R_L F$. To see this, conjugate (45) by writing $Y=\omega^{-1}y$ and testing with $\omega v$. In the real part at $v=y$ the volume form becomes
$$
                  \int_L\big(|\nabla y|^2+
                    (1-\beta^2|\nabla\chi|^2)|y|^2\big).
$$
The drift is unchanged. Thus the conjugated problem is Fredholm of index zero. A homogeneous element decays in the original variables because the odd spherical expansion at mass one excludes all growing modified spherical waves by $\beta<1$. More explicitly the decaying exterior solution with the given spherical trace exists by ordinary energy minimization, and after subtracting it the remaining weighted solution has zero spherical trace and only the decaying branch in each order, hence zero. We obtain ordinary injectivity and then invertibility. The right side after integration by parts in the vertical coordinate is
$$
      -\int_L F\,\partial_x(\omega\bar v)
                       +\int_D F(g(u),u)\,(\omega\bar v)_g\,du .   \tag{50}
$$
The free trace vanishes, the vertical side has zero vertical normal component, and on the roof $\nu_x\,dS=du$. This is bounded by $C_L\|F\|_*\|v\|_{H^1}$ by $\beta>\alpha_0$ and the trace theorem. Hence the derivative assertion follows by approximation. It uses no uniform weighted energy bound in $j$.

## 4. Identification of the primitive across the sleeve

On every ordinary smooth graph considered here the image under $Q_L$ of the weighted unit ball has a common bound in $C^\alpha(\bar D)$ for some $\alpha>0$, independent of all graph derivatives. This is the two-point estimate §§3–4 of the rough paper with (46)–(49) as in §2 of the closed paper. To specify the hypotheses, for smooth inputs the planar Laplacian of $q$ is uniformly bounded, $U,\Delta U$ are uniformly bounded near the rim, the graph trace is $-q$, the free-plane derivative is zero and (47) holds at every angle. In that estimate take two extremizers for the angular Hölder quotient and opposite signed projections. At the same physical point of the exterior plane the two projected differences add to the trace increment, giving a lower bound for one. Harnack in the free side and the comparison (15) of the rough paper then contradict (47) if the Hölder quotients are unbounded for the fixed sufficiently small exponent. The interior disk estimate follows by planar harmonic extension and the bounded Poisson load. Approximation and (49) extend this conclusion to the weighted continuous data. We will obtain the same bound on the stepped domains by passing to the limit, without a ray estimate of type (47) there.

We prove for fixed smooth compact ambient $F$ that whenever $t_j\to t$,
$$
                     Q_{L_{j,t_j}}F\longrightarrow Q_{L_{0,t}}F
                              \quad\text{in }X_D .                 \tag{51}
$$
Use the subscripts $j$ and $0$ for these geometries, and $q_j,U_j$ and $q_0,U_0$ for the corresponding solutions. Along a subsequence $q_j\to q_*$ uniformly by the uniform Hölder bound. Since $f_{j,t_j}\to c_t$ on compact subsets of $D$, we have
$$
                    (-\Delta_u+1)(q_*-q_0)=0\quad\text{in }D.
$$
By (46), $U_j$ are the mixed solutions at mass one with graph data $-q_j$ and the common load $F$. This uses continuity, decay and uniqueness by comparison. Thus (44) gives convergence to the corresponding limiting mixed field $U_*$ with roof and side data from $-q_*$. It is continuous up to these faces and decays at infinity.

Suppose $M=\max_{r=R}|q_*-q_0|>0$. Choose a real projection $\Re\sigma(\cdot)$ attaining it, $|\sigma|=1$. By the planar comparison, $Z=M+\Re(\sigma(U_*-U_0))$ has nonnegative Dirichlet boundary values on both cap and side, Neumann zero on $N$, positive limit at infinity and $(-\Delta+1)Z=M$. Again $Z>0$ in the fluid and on $N$. The sector of §3 gives $Z\ge c\Xi$ uniformly about the rim. In particular on both artificial cuts
$$
 \begin{split}
       s=h,\quad -h\le x\le0,\qquad
       x=-h,\quad -h\le s\le h ,
 \end{split}
$$
we have $Z\ge c_0 h^\lambda$ for all small $h>0$, since the angles on these cuts are at most $3\pi/4$. Fix $\lambda<\nu<1$, and put
$$
 \chi_0(\theta)=\Re(\sigma q_0(R,\theta)),\qquad
 M_j=\max_\theta\big(\Re(\sigma q_j(R,\theta))-\chi_0(\theta)\big).
$$
Then $M_j\to M$ and $\chi_0$ is smooth. In the *actual* fluid strip
$$
             |s|<h,\qquad -h<x<h_{j,t_j}(u)
$$
consider $w_j=M_j+\Re(\sigma U_j)+\chi_0$. For each sufficiently small fixed $h$ and then all sufficiently large $j$,
$$
  w_j\ge c_1 h^\lambda\quad\text{on the bottom and right cuts},
           \qquad w_j\ge-C h^\nu\quad\text{on }s=-h .              \tag{52}
$$
In fact the bottom and right belong to the original fluid closure by (38)–(39). There the meridian Hölder estimate at the lower edge of $U_0$ costs $O(h^\nu)$ in comparing to $Z$, and (44) gives convergence. On the left the cut can extend all the way up to the cap. Use (48), $Z\ge0$ and (44) along that cut. If the moving height exceeds $H_t$ by $o(1)$ use continuity at its limiting endpoint. In (52) the positive constants and the cost constant can be taken independent of small $h$. The order of choices does not assert a common bound on gradients of $U_j$.

On the true graph inside the strip we have $w_j\ge-C|s|$. Indeed the planar projection of $q_j$ on the boundary circle is bounded above by $M_j+\chi_0$. Harmonic extension of this smooth upper function plus a fixed multiple of $R^2-r^2$ controls $\Re(\sigma q_j)$ in the disk, since the planar Laplacian is uniformly bounded. At any maximizing angle $\theta_j$ this also gives
$$
                         \partial_r\Re(\sigma q_j)(R,\theta_j)\ge-C.
 \tag{53}
$$
Use $l(r)=R\log(r/R)$ and the comparison
$$
                     w_j-c_2h^{\lambda-1}l(r)-C_2 l(r)^2 .
$$
For fixed sufficiently large $C_2$ this is superharmonic, since $\Delta l=0$, $\Delta l^2=2R^2/r^2$ and the remaining Laplacian is bounded. Choose $c_2>0$ small by the positive cuts in (52). For $s<0$ the added linear term dominates the cost on the graph and on the left, since $h^\lambda\gg h^\nu$ and $h^{\lambda-1}\to\infty$. The comparison is nonnegative throughout for small $h$ and large $j$, using the zero Neumann condition by reflection across $N$. At the selected angle (53) implies
$$
 \liminf_{s\downarrow0}
     \frac{\Re(\sigma[U_j(0,R+s,\theta_j)+\widetilde q_j(R+s,\theta_j)])}{s}
                 \ge c_2 h^{\lambda-1}-C>0
$$
on choosing $h$ small enough. This contradicts (47) on that actual graph. Hence $M=0$. Planar uniqueness gives $q_*=q_0$ throughout and proves (51).

The $C^\alpha$ bound for all $Q_{L_{0,t}}$ now follows on smooth compact inputs by (51), uniformly in $t$, and on general inputs by density. In transferring a uniform norm bound to a single limiting domain one may extend a weighted continuous function with the same weighted norm to ambient space and approximate there. For example apply the scalar norm-preserving extension theorem on the one-point compactification to the two real coordinates and compose with nearest-point projection to the complex norm disk. Then multiply by $S_*$.

For fixed ambient smooth compact $F$ the limiting map $t\mapsto Q_{L_{0,t}}F$ is continuous. For a sequence of parameters tending to $t$, approximate the value at the $n$th parameter by its own ordinary smooth graph of index $j(n)\ge n$ with error below $1/n$, using the pointwise case of (51). Apply (51) along this new sequence. For a fixed positive index use instead ordinary smooth pullback in (45) or the same diagonal comparison with a smooth limiting graph as in §3 of the closed paper. In the latter case one uses bottom $x=-2h$ and $\pi-\arctan 2<\omega'<3\pi/4$ to fit the actual smooth limiting corner. Finally if $F_n$ converge to $F$ in the sense of (44), then
$$
                        Q_{L_n}F_n\longrightarrow Q_L F             \tag{54}
$$
by smooth ambient approximation and (49). These assertions include joint changes of cap parameters and arbitrary deviations in the sleeve within (39).

## 5. Common trace pencil, with all kernels captured

Use
$$
                  T_L(k)=Q_L\big[(1+k^2)A_L(k)\big]\quad
                                      \text{on } X_D .             \tag{55}
$$
This is holomorphic in $k$ and compact. On the closed neighborhood, reducing it slightly if needed, its unit-ball images have a uniform $C^\alpha$ bound by §§2–4, so the family is collectively compact. For $a_n\to a$ uniformly, $k_n\to k$ and the geometries in (44),
$$
                         T_{L_n}(k_n)a_n\longrightarrow T_L(k)a    \tag{56}
$$
by (44) and (54). This assertion needs no operator-norm convergence of the graph drift.

We verify the equivalence
$$
       \text{nonzero kernel in (40)}\quad\Longleftrightarrow\quad
                         \ker(I-T_L(k))\ne0.                       \tag{57}
$$
Given $V$, use its outgoing primitive $W$. For completeness, cut off the oddly extended end, obtaining a global smooth function zero near a large ball, equal to $V$ on the far lower end. Its $(\Delta+k^2)$ residual $s$ is compact and odd. Thus $s_1(x,u)=\int_{-\infty}^x s(x',u)\,dx'$ is compact and even. Convolve $-s_1$ with $e^{ik|X|}/(4\pi |X|)$. The result has vertical derivative equal to the cut-off field by entire outgoing uniqueness, including for the continued end by the regular/outgoing Wronskian. Integrate $V$ from a common low plane using these initial values and retain the convolution below. The residual of $W$ has zero vertical derivative and vanishes on the initial side. At the connected lower end it agrees by continuation with the free outgoing expression. Thus $W$ has the even outgoing end and $W_x=V$ throughout the subgraph.

Put $a=-W|_\Gamma$. As in §3 the vertical integral gives the local $H^1$ regularity and $H^1$ roof trace. On compact roof patches the identity (O1) of oblique.md gives $(\Delta_u+k^2)a=0$. The individual angular estimates in §3 apply with homogeneous Helmholtz in place of the mass equation. They give smooth $a$ up to the circle and continuous $W$ up to both edges when present, with side value $-a(R,\theta)$ from $V|_S=0$. On ordinary graphs the same assertions follow from §1 of the rough paper. Logarithmic rim cutoffs as used for (42) justify the weak mixed equation, so $W=A_L(k)a$. In particular $a=0$ would give $V=0$.

For $F=(1+k^2)W$ the derivative $V$ is a solution of the weighted version of (45) by (50), vertical integration and its end growth. By weighted uniqueness $\partial_x\mathcal R_L F=V$. The difference $W-\mathcal R_L F$ is constant on each vertical fiber and satisfies the homogeneous mass equation. Evaluating on a common low plane gives an entire planar solution of $(-\Delta_u+1)v=0$ growing at most like $e^{\alpha_0|u|}$ up to a constant. It is zero by comparison in each real projection with arbitrarily small positive multiples of $\int_{S^1}e^{u\cdot\theta'}d\theta'$, since $\alpha_0<1$. Thus $Q_L F=a$.

Conversely let $a=T_L(k)a$ and $W=A_L(k)a$. Put $F=(1+k^2)W$. The fields $\mathcal R_L F$ and $W$ have equal Dirichlet traces, including the vertical side from their common continuous disk datum $a$. They have equal free-plane Neumann data, equal volume equation and are $o(S_*)$ at infinity. Comparison with arbitrarily small multiples of $S_*$ in each real projection gives $\mathcal R_L F=W$. Hence $V=W_x$ has local $H^1$ regularity up to the boundary and satisfies the Dirichlet conditions of (40). On compact tests the right side of (50) is precisely the vertical derivative pairing with $(1+k^2)V$, by vertical integration using the continuous trace. This gives the required weak oblique equation. Differentiation of the even outgoing end gives the odd outgoing end. If $V=0$, $W$ is an entire planar solution extended constantly in $x$, agreeing with its even outgoing end outside a sphere. Entire outgoing uniqueness gives $W=0$, hence $a=0$. This proves (57) in both directions with inverse linear maps on the kernels.

## 6. Scalar determinant and angular spaces

Choose a common finite-rank operator $P:X_D\to X_D$ preserving all disk rotations and reflections, with
$$
                          \|(I-P)T_L(k)\|\le1/2
$$
uniformly. For this, first convolve in angle with a sufficiently high Fejér kernel and then interpolate linearly on a sufficiently fine radial mesh including zero. Angular convolution approximates the identity uniformly on the common Hölder ball, since at fixed radius the arc distance in the disk is bounded by $R$ times angular distance. At radius zero only the constant mode is present. Radial interpolation preserves continuity there and approximates uniformly on the convolved ball. This gives the stated finite-rank map, commuting with $O(2)$.

For $T=T_L(k)$ set
$$
        Z_P=P X_D,\qquad B_T=I-(I-P)T,\qquad
        d_L(k)=\det\nolimits_{Z_P}\big[(I-P T B_T^{-1})|_{Z_P}\big].
 \tag{58}
$$
The inverse is a norm-convergent series with uniform geometric bound. Since
$$
                  I-T=(I-P T B_T^{-1})B_T ,
$$
and $PT B_T^{-1}$ has range in $Z_P$, the scalar detects exactly all kernels. It is holomorphic and $d_L(i)=1$. By (56) the successive powers in the series converge on each fixed input by induction, and the uniform tail gives convergence of the inverse on each fixed input. Another application of (56) proves convergence of all determinant entries. This proves (41) and continuity in the parameters. The uniform version follows by the subsequence criterion on compact sets.

All constructions commute with each horizontal isometry fixing the center and preserving the actual graph. For any common preserved averaging projection onto the invariant space, a parity, or on radial geometries a fixed angular character, the same proof works with its range in each function space and its projected $Z_P$. The determinant factors according to the resulting direct sums in $Z_P$. In particular with all radial geometries the finite Fourier range of $P$ causes no loss of possible zeros. The complement of that angular range is treated by the invertible factor, since $T$ preserves every mode and $P$ annihilates the complement. For general nonsymmetric graphs the inverse $B_T^{-1}$ acts on the full infinite-dimensional space. There is no truncation of the pressure or the unknown field in (57)–(58).

### 6a. Stability of the entire primitive image

Suppose $k_j\to k$ are poles in the common neighborhood, $t_j\to t$ and $L_j=L_{j,t_j}$, $L=L_{0,t}$. Use the full problem or a common preserved summand. By (57) the set of all outgoing primitive traces with the sign of (O4) equals
$$
        \mathcal P_j=\ker(I-T_{L_j}(k_j)),\qquad
        \mathcal P=\ker(I-T_L(k)).
$$
Each sequence of unit sup norm elements of $\mathcal P_j$ has a subsequence converging in $X_D$ to a unit sup norm element of $\mathcal P$, by collective compactness and (56). In particular the limiting pole is genuine and
$$
          \limsup_j\dim\mathcal P_j\le\dim\mathcal P .
$$
Indeed take a bounded projection from $X_D$ onto the finite-dimensional space $\mathcal P$ by coefficient extension. If the dimension were exceeded one could select unit vectors in its kernel along a subsequence, impossible by the preceding convergence. This argument only uses pole vectors, not an assumption about multiplicities.

If $\dim\mathcal P=1$, the spaces $\mathcal P_j$ are thus eventually lines and converge to that line in $X_D$. In $L^2(D)$ their orthogonal projections converge in operator norm. For example any subsequence of unit sup norm generators has a further subsequence converging to a nonzero limiting generator in the uniform norm, hence also in $L^2$, and normalization there proves the projection claim. For real poles it follows that
$$
 \sup_{d'\in S^1}\left|
  \operatorname{dist}_{L^2(D)}(e^{ik_j d'\cdot u},\mathcal P_j)-
  \operatorname{dist}_{L^2(D)}(e^{ik d'\cdot u},\mathcal P)\right|
                                 \longrightarrow0 .                 \tag{59}
$$
The plane family converges uniformly on $\bar D$ and has bounded norms. For a positive-dimensional limiting kernel of arbitrary dimension the same compactness gives the one-sided conclusion: unit $L^2$ vectors in $\mathcal P_j$ approach the space $\mathcal P$ uniformly. First normalize in sup norm and observe that the resulting vectors have $L^2$ norms bounded below by compactness and the unit sup norm of each limit. Thus the distance for the approximants cannot drop below the limiting distance by a fixed positive amount. In particular one cannot gain a missing prescribed plane along these convergences.

For an additional limit in which a cap height tends to infinity, first fix **one finite height** and transfer there, including (59). Then take a diagonal sequence with the transfer error smaller than any prescribed tolerance at each height. This requires no uniform lower bound on the allowed sleeve thickness or on the complex neighborhood as the height increases.

## 7. Local order at a fixed geometry

We give the order statement separately. It can be omitted if one uses only the zero-set version of (57)–(58).

Let $B(k)$ denote the analytic Fredholm operator of the variational problem (40) on a truncation, with the exact odd outgoing map on the hemisphere. It has index zero by the energy argument with compact trace terms and the static end principal part, as for (45). For each integer $m\ge1$ work modulo $\epsilon^m$ at $k=k_*+\epsilon$. An $m$-jet in the kernel of a pencil is a polynomial of degree $<m$ with values in its domain space for which all the first $m$ coefficients of the equation vanish. We claim that the two kernels of jets for $B(k)$ and $I-T_L(k)$ have equal dimensions, in fact the constructions of §5 still give inverse maps.

For a jet of the variational problem extend at the end by the jet of the exact odd exterior solution of the prescribed Dirichlet trace. This map is analytic from the sphere trace space to local $H^1$ on exterior annuli. One direct justification is to solve on a larger fixed annulus with an exact outgoing map on the outer sphere. The homogeneous problem is zero by the spherical coefficients and the nonvanishing of the outgoing radial solution at the inner sphere, and the variational inverse is analytic. Increase the outer sphere slightly if needed, shrinking the local frequency disk for this argument. Farther out use the cutoff convolution. Alternatively the odd reflection gives the ordinary full-sphere harmonic expansion. The Neumann coefficients of this extension match the interior jet by the variational equation. The extended jet satisfies $(\Delta+k^2)V=0$ and the boundary conditions modulo $\epsilon^m$, with the coefficients of the end bounded by a polynomial in radius times $e^{\alpha_0|X|/2}/|X|$ at large radii, together with fixed derivatives. All end manipulations below use the actual derivatives of outgoing analytic families, so a higher coefficient need not satisfy an unforced Sommerfeld condition on its own.

The primitives in §5 work in this quotient algebra. The odd compact residual jet has a compact even primitive coefficientwise. Convolution uses the Taylor jet of the kernel at $k_*$. When proving the derivative identity by entire uniqueness, subtract the two outgoing jets. At the first nonzero coefficient the lower ones are zero, so it solves the homogeneous equation with the original outgoing map at $k_*$. Indeed on a sufficiently large free sphere the map is analytic locally when the outgoing radial factors there are nonzero. At a continued frequency one may choose the radius off their discrete zero sets and use the terminating series for all sufficiently high orders on a compact set. The same argument serves for all entire outgoing uniqueness steps with jets. Thus integrating in the lower fluid gives a jet $W$ with $\partial_xW=V$ and the correct end.

The trace and regularity statements are also coefficientwise. In particular the angular difference quotient estimates for the $n$th coefficient acquire only volume terms involving lower coefficients of the same field and their known angular derivatives. For the roof equation the load of the $n$th trace in $(\Delta_u+k_*^2)a_n$ is a linear combination of lower traces by the equation modulo $\epsilon^m$. Induction gives smooth disk traces up to the circle. The same vertical integration and meridian $H^2$ proof gives continuity up to the edges, and the vertical side condition is unchanged order by order. The mixed inverse identifies the jet $W=A_L(k)a$ by successive uniqueness at $k_*$. The weighted mass equation is independent of $k$ and applies to all the coefficients of $F=(1+k^2)W$ by the end bound. Its derivative identity and the entire planar argument in §5 show $a=T_L(k)a$ modulo $\epsilon^m$.

In reverse, take a trace jet satisfying this identity and form $W=A_L(k)a$ modulo $\epsilon^m$. The mass comparison in §5 gives $W=\mathcal R_L[(1+k^2)W]$ modulo $\epsilon^m$, since coefficientwise the difference has homogeneous mass equation and data. Thus $V=W_x$ has energy coefficients and is an original jet by (50) and the end differentiation. The two conversions are inverse by the same derivative identities and entire outgoing uniqueness for an $x$-independent difference. All steps respect invariant summands.

For clarity, the common dimensions determine the order without any normalization of determinants. Split a Fredholm pencil at $k_*$ into its finite kernel and a complement, and into a finite complement of its range and the range. Eliminate the invertible large block analytically. This preserves the dimension of each kernel of jets and leaves a finite square matrix. Its determinant is not identically zero locally since (57) and (58) give isolated zeros. A finite analytic square matrix invertible off the center is equivalent by invertible analytic row and column operations near the center to a diagonal of powers $\epsilon^{s_i}$. To see this select an entry of least order, move it to the first diagonal position, divide out its unit factor and eliminate its column and row using divisibility by this power. Iterate. Its jet kernel has dimension $\sum_i\min(m,s_i)$, which for large $m$ equals the determinant order. In (58) the complementary diagonal block is the identity after inversion of $B_T$, so the order detected there is precisely this eventual dimension for $I-T_L(k)$. Equality of jet dimensions proves equality of the local orders with the original operator. In particular a simple analytic pole root in the original reduction gives a simple zero of (58).

## 8. Real-parameter transfer

Fix the desired preserved summand and a small complex disk around $k_0$ on whose closure the limiting determinant has just the single branch for real $t$ close to $t_0$, with no boundary zeros. The order $m\ge1$ of that root is constant on a smaller interval by the argument principle and continuity of the determinant. Consequently there is a factorization
$$
                  d_{0,t}(k)=(k-\kappa(t))^m g(k,t)
$$
with $g$ jointly continuous, holomorphic in $k$ and nowhere zero in a smaller neighborhood. For continuity across the root use the Cauchy integral of the quotient on the fixed boundary circle. Continuity of the unique root branch itself also follows from the boundary count and compactness.

Choose a small closed rectangle in **real** $(k,t)$ coordinates containing $(k_0,t_0)$ in its interior. Take its $t$ endpoints on opposite sides of the crossing with $\Im\kappa$ nonzero and of opposite signs, and keep $\Re\kappa(t)$ strictly inside the real $k$ interval. The map $k-\kappa(t)$ has boundary winding of magnitude one around zero. Indeed deform the real part of $\kappa$ to the constant $k_0$ and the imaginary part to the affine interpolation of the two nonzero opposite endpoint values. There are no boundary zeros during this homotopy. Since $g$ is nonvanishing on the whole rectangle, the limiting determinant has boundary winding of magnitude $m$. The uniform version of (41) gives that same winding for all sufficiently large $j$. A continuous nonzero function on the entire rectangle would give zero boundary winding, so there is an actual positive real zero inside. Shrinking rectangles and taking successively larger index thresholds gives choices converging to the specified crossing. This proof does not require derivatives in the real parameter or a tracking rule for individual roots of the approximants.

A fixed-index version is useful after a radial sleeve has been chosen. On a boundary rectangle where the full even determinant has nonzero winding and no zeros, any sufficiently small continuous family of $J$-even perturbations, uniformly small over the rectangle, preserves that winding. Smooth convergence for a fixed sleeve gives this immediately. Even uniform height convergence suffices on a fixed ordinary graph family with the same rim data, by the sequential arguments of §§1–4 of the closed paper, using one common finite-rank map as in §6. One can also choose the same interpolation for the enlarged family from the outset. Thus a real pole somewhere inside is stable in this parameterized sense. An unrelated sector crossing of opposite degree cannot be ignored when passing from a restricted determinant to a larger space.

The resulting pole alone supplies a planar Helmholtz trace through §5. No step identifies it with the specified incident atom, enforces all physical rim jets, or constructs the remaining zero wall.
