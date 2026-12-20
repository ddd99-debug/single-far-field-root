# Can perturbations next to a reentrant seam pay the remote tail?

Author calculations for C-inner-one. The main estimate below is nonlinear and concerns the actual three-dimensional Dirichlet problem with the one prescribed plane and full complex FF4. The later Mellin calculation is an exact auxiliary straight-edge problem. The two estimates answer different parts of a proposed control strategy.

**Findings.** Fix a smooth transverse radial template, its inner envelope $C$, its outer envelope $O$ and the prescribed unit plane. If only the **inner** radial graph is changed in an angular band of width $\delta$ about the seam and kept below the unchanged outer graph, the change of the actual complete far field is $O(\delta^{4/3})$ at a right angle. The constant is independent of derivatives of the replacement, even for arbitrarily deep inward changes inside the band. The general power is $2\pi/\alpha_{\max}$, where $\alpha_{\max}<2\pi$ is the maximum exterior opening of the fixed inner body. Thus a nonzero physical defect of the fixed remote design cannot be corrected by moving the controls ever closer to the seam. In the flat wedge, an independent calculation shows that every nonzero side control separated from the vertex has an exponentially increasing subsequence of unwanted inverse radial moments at a rate fixed by its innermost support. This remains true for signed complex controls, the two walls together and every fixed axial Fourier frequency.

These are obstructions to specific mechanisms. They do not prove uniqueness for the general half-turn or prevent a simultaneous redesign of the entire remote geometry.

## 1. Fixed radial graphs and the nonlinear result

Normalize $k=1$ and rotate $d=e_3$. Write $A,B=RA$ for the two reference graphs, $a=m-h,\ b=m+h$ with $m,h$ smooth on the sphere, $m>|h|$, $m\circ R=m$ and $h\circ R=-h$. Assume the seam $\{h=0\}$ is regular, with finitely many closed components. Use
\[
        c=m-|h|,\qquad o=m+|h|,\qquad C=A\cap B,\quad O=A\cup B .
\]
The physical seam $\Sigma$ is the image of the angular seam at radius $m$. At a seam point the complement of the two tangent half-spaces' intersection is a wedge of opening $\alpha(s)\in(\pi,2\pi)$, where $s$ is arclength on $\Sigma$. Set
\[
     \lambda(s)=\pi/\alpha(s),\qquad \lambda_*=\min_s\lambda(s)>1/2.
\]
For a sufficiently small positive $\delta$ let $C'$ be **any** positive Lipschitz radial graph $c'$ with
\[
       c'\le o,\qquad c'=c\ \text{where } |h|>\delta .             \tag{I}
\]
There is no common derivative bound or common positive lower radius needed for the replacements. The original application needs $R$-even inner envelopes of legal pairs. The estimate holds without imposing that restriction. Regularity of $h$ makes the angular band formulation equivalent up to fixed constants to distance from the angular seam.

Write $U_X=e^{id\cdot x}+v_X$ for the true total in $G_X$ and extend it by zero inside the material. Use $F_X$ in the convention $v_X(r\omega)=e^{ir}F_X(\omega)/(4\pi r)+O(r^{-2})$. For each fixed ball $B_T$ containing the template there are constants independent of $c',\delta$ such that
\[
 \begin{split}
   \|U_{C'}-U_C\|_{H^1(B_T)}&\le K_T\delta^{\lambda_*},\\
   \|F_{C'}-F_C\|_{L^\infty(S^2)}&\le K\delta^{2\lambda_*}.
 \end{split}                                                       \tag{II}
\]
The estimate on the far field holds for the same fixed incident plane throughout. Incident directions used in a dual Green identity below require no data from any other illumination.

Here is a direct consequence for a proposed single-point analytic control. Suppose a replacement is an admissible inner envelope paired with the fixed $O$, its $A'$ face exterior to $B'=RA'$ is a connected real analytic open surface, and the wall of $A'$ is analytic near the chosen exposed crossing. If $U_{C'}$ has a Helmholtz germ across that point, the germ vanishes along the open inner face of $A'$ and thus along the neighboring exterior face by the analytic identity on the wall. Since the whole connected open exterior face lies in $G_{C'}$, this gives zero on it. Half-turn invariance of $C'$ and of the prescribed plane supplies the other exterior face. Hence by exterior uniqueness $F_{C'}=F_O$. When there are several connected faces this inference requires coverage of every one of them. Therefore every successful replacement under this implication must satisfy
\[
          \|F_O-F_C\|_\infty\le K\delta^{2\lambda_*}.               \tag{III}
\]
If the fixed residual is positive, (III) excludes every sufficiently narrow band, regardless of the number of parameters or their fine-scale slopes. More generally even the optimal far-field error over (I) is bounded below by $\|F_O-F_C\|_\infty-K\delta^{2\lambda_*}$. The statement does not assume that a fixed residual is always positive.

## 2. A smooth comparison body and uniform star-shaped estimates

Choose a fixed smooth even function $\zeta$ equal to $2$ on $|t|\le1$, equal to $-|t|$ on $|t|\ge2$ and at least $-|t|$ everywhere, by a smooth interpolation. Define the smooth auxiliary radial body $D$ with radius
\[
                          d_\delta=m+\delta\zeta(h/\delta).
\]
It contains $C,C'$, coincides with both outside $|h|\le2\delta$, is strictly outside the seam, and has a uniform positive radial lower bound and uniform Lipschitz constant. In particular $x\cdot\nu_D\ge c_0>0$ there with $\nu_D$ the outward material normal. The changed band of $\partial D$ lies in a tube of radius $C_0\delta$ about the fixed $\Sigma$. The construction has no derivative dependence on $c'$.

We use the following uniform estimate on arbitrary bounded star-shaped positive Lipschitz radial bodies $E$ inside a common fixed ball. With zero wall data, a compactly supported $L^2$ source $f$ in a fixed enclosing ball and the outgoing or incoming condition,
\[
          (\Delta+1)z=f\quad\Longrightarrow\quad
          \|z\|_{H^1(G_E\cap B_T)}\le K_T\|f\|_2 .                 \tag{IV}
\]
For clarity, the multiplier from [waist.md](waist.md), §1, yields (IV) on smooth radial graphs with constants independent of slopes. For outgoing $z$ use
\[
 Mz=x\cdot\nabla z+(1-i\max(|x|,T_1))z,\qquad
 J=2\Re(\overline{Mz}\nabla z)+x(|z|^2-|\nabla z|^2)
\]
with $T_1$ enclosing the test ball and source. Its divergence is $2\Re(\overline{Mz} f)$ plus $|\nabla z|^2+|z|^2$ inside $T_1$ and $|\nabla z-i\hat x z|^2$ outside. The flux at infinity vanishes by the outgoing expansion, and that from the exterior at the wall is $-(x\cdot\nu_E)|\partial_{\nu_E}z|^2\le0$. This proves the bound by Cauchy–Schwarz. Conjugation gives the incoming version. For a Lipschitz radial graph take uniform smooth radial approximations, restrict the zero-extended source to their exteriors and extend the solutions by zero. Weak local $H^1$ compactness and strong local mass convergence give zero inside $E$, the equation on compact exterior tests and zero trace by the Lipschitz property of this fixed limit. The radiation condition passes through a fixed larger sphere by interior elliptic regularity and the exterior representation. Exterior uniqueness identifies the limit and preserves (IV) with the same bound. This argument does not compare the Lipschitz constants of different replacements.

In particular $\|U_D\|_{H^1(B_T)}$ is uniformly bounded for unit planes in all directions. Add to the scattered wave a fixed radial cutoff times the plane, with cutoff one on the full ball of interest. This has compactly supported bounded source in an exterior annulus and zero trace. The same local bound on a larger ball implies a uniform pointwise bound on a smaller one. Indeed the zero extension of $|U_D|$ satisfies $(\Delta+1)|U_D|\ge0$ in distributions. For a direct proof approximate the norm by $(|U_D|^2+\epsilon^2)^{1/2}-\epsilon$ on the exterior and extend by zero. Both trace and first normal derivative vanish at the wall for each approximation, convexity gives a lower error tending to zero, and the limit gives the inequality. The lift $e^t|U_D(x)|$ is subharmonic in four variables, so the mean-value bound gives the stated uniform estimate.

## 3. Actual curvature, the exact corner power and a pressure estimate

Use tubular coordinates $x=\gamma(s)+r(\cos\theta\,E_1(s)+\sin\theta\,E_2(s))$ about each fixed seam, where $E_1$ bisects the **exterior** opening and $\theta=0$ is its middle. For small $r$, $G_C$ in the tube is contained in
\[
                |\theta|\le\alpha(s)/2+C_1 r .
\]
This follows by expanding each fixed smooth face in its normal-plane graph. A continuous angle chart exists because the excluded material sector has a uniform positive angle. The bisector is smooth, as is the perpendicular unit vector after orienting the curve. The actual metric has
\[
 \Delta=\partial_r^2+r^{-1}\partial_r+r^{-2}\partial_\theta^2
          +\nabla_\perp\log h_0\cdot\nabla_\perp
          +h_0^{-1}T_s(h_0^{-1}T_s),
\]
where $h_0=1-\gamma''\cdot(x-\gamma(s))$, $T_s=\partial_s-\omega(s)\partial_\theta$ and $\omega=E_1'\cdot E_2$. This follows from the transverse Euclidean metric and the arclength vector $h_0\gamma'+r\omega e_\theta$. In particular no longitudinal frequency or curvature term has been discarded.

For a sufficiently large fixed $K_0$ use the barrier
\[
          W=r^{\lambda(s)}\cos(\lambda(s)\theta)
                             +r(-1-K_0\cos\theta).
\]
Near the endpoints $\pm\alpha(s)/2$, the second angular factor is uniformly positive for large $K_0$, because $\alpha(s)/2>\pi/2$ uniformly. If the interval extends past an endpoint by $O(r)$, the negative portion of the first term there has size $O(r^{1+\lambda_*})$. Away from those neighborhoods the leading term is uniformly positive and dominates the order-$r$ correction, since $\max_s\lambda(s)<1$. Thus on $G_C$ in a fixed sufficiently small tube,
\[
       0<W\le K r^{\lambda_*},\qquad
       (\Delta+1)W=-r^{-1}+O(r^{\lambda_*-1})<0.                  \tag{V}
\]
For the second calculation the normal-plane Laplacian annihilates the first term and sends the second to $-1/r$. The metric first-order normal correction costs $O(r^{\lambda_*-1})$. The longitudinal operator on the first term costs $O(r^{\lambda_*}(1+|\log r|^2))$, and its other contributions are bounded. This proves (V) also for a curved, twisted, variable-angle seam.

Because $G_D\subset G_C$, the same barrier bounds $|U_D|$ in the tube. On its fixed outer radius use the uniform pointwise estimate and the strictly positive minimum of $W$ there. On $\partial D$ the field is zero. The positive part of $|U_D|-K W$ has zero boundary data in the tube and can be tested in the subsolution inequality. The Dirichlet Poincaré constant of the tube tends to zero with its radius by the transverse disk inequality and uniform bounds for the tubular Jacobian. Thus the positive part vanishes. For each $\delta$ the smooth comparison body contains the seam strictly inside, so there is no trace issue at $r=0$. If needed choose the outer bounding radius in a fixed small interval of regular levels and use one common multiplier $K$ for this interval.

Write $\mathcal B_\delta=\partial D\cap\{|h|\le2\delta\}$ and $q_D=\partial_{\nu_D}U_D$. We have, uniformly in the incident direction,
\[
                   \|q_D\|_{L^2(\mathcal B_\delta)}
                             \le K\delta^{\lambda_*-1/2}.          \tag{VI}
\]
Indeed the tube of radius $O(\delta)$ has volume $O(\delta^2)$, and the barrier bounds the squared modulus there by $O(\delta^{2\lambda_*})$. Testing by a squared tubular cutoff times the solution gives the local Caccioppoli estimate $\int (|\nabla U_D|^2+|U_D|^2)\le K\delta^{2\lambda_*}$ on a slightly smaller tube still containing the band. Use a second cutoff equal to one on the band, supported in that tube and with derivative $O(\delta^{-1})$, multiplying the flux
\[
              2\Re(\overline{x\cdot\nabla U_D}\nabla U_D)
                                   +x(|U_D|^2-|\nabla U_D|^2).
\]
Its uncut divergence is bounded by a constant times the local energy density, by direct differentiation and the equation. At the wall its exterior-domain flux is $-(x\cdot\nu_D)|q_D|^2$. The cutoff error is bounded by $K\delta^{2\lambda_*-1}$. The uniform positive normal weight proves (VI). In particular this estimate involves no uniform bound on second derivatives of the smoothed graph.

## 4. How the true outgoing condition transfers the power to the full far field

For $E=C$ or $C'$, any local $H^1$ function $z$ in $G_E$ with zero wall trace is extended by zero inside $E$. The trace of this extension on $\partial D$ obeys
\[
       \|z\|_{L^2(\partial D)}
                     \le K\delta^{1/2}\|z\|_{H^1(B_{T_1})}.         \tag{VII}
\]
Here $T_1$ is a fixed enlarged radius. In fact the trace vanishes outside $\mathcal B_\delta$ by coincidence of the graphs there. Pulled to the unit sphere it has $H^{1/2}$ norm bounded by the stated ambient energy norm, by flattening $r-d_\delta(u)$ in a finite number of uniform Lipschitz charts. Near the fixed regular level $h=0$ use one angular coordinate $y=h$ and one along the level. In these charts a trace localized by a fixed partition of unity and extended by zero has support $|y|\le2\delta$. Its translate by $5\delta$ has disjoint support. The inequality
\[
      \|g(\cdot+5\delta e_y)-g\|_2^2
                  \le K\delta\|g\|_{H^{1/2}}^2
\]
follows from Plancherel and $|e^{it}-1|^2\le K|t|$. Summing the finitely many charts proves (VII). The trace estimates use only $\partial D$ as the uniform measurement surface.

Set $w=U_E-U_D$ with the stated zero extensions. It is outgoing, has zero trace on $\partial E$ and on $G_E$ solves
\[
                   (\Delta+1)w=-q_D\,dS_{\partial D}
\]
in the weak sense. Indeed zero extension of a smooth zero-Dirichlet solution adds its outward material conormal as a surface distribution. Terms on the coincident wall give zero on exterior Dirichlet tests. For such a test $z$, (VI) and (VII) give the source bound
\[
   \left|\int_{\partial D} q_D\bar z\,dS\right|
                     \le K\delta^{\lambda_*}\|z\|_{H^1(B_{T_1})}.   \tag{VIII}
\]
The test may be localized to a larger ball without altering the pairing. For $f\in L^2(G_E)$ supported in an arbitrary fixed enclosing ball, use its **incoming** zero-trace solution $z$ from (IV). Green's identity gives $\int_{G_E} w\bar f=-\int_{\partial D}q_D\bar z\,dS$. The infinity contribution vanishes because $w$ and $\bar z$ are both outgoing there. One may first integrate with a radial cutoff and use the smooth far-field expansions outside a fixed ball. Hence $w$ has local mass norm $O(\delta^{\lambda_*})$. Testing its equation with $\eta^2w$ for a fixed compactly supported cutoff $\eta$ equal to one on the desired ball and using (VIII) gives
\[
 \|\eta\nabla w\|_2^2
   \le K\|w\|_{L^2(\operatorname{supp}\eta)}^2+
       K\delta^{\lambda_*}
           \big(\|\eta\nabla w\|_2+\|w\|_{L^2(\operatorname{supp}\eta)}\big)
\]
after absorption, taking $0\le\eta\le1$. This proves the local energy bound for $w$ and then the first line of (II) by the triangle inequality.

In $G_D$ the function $w$ is a homogeneous outgoing solution with far field $F_E-F_D$. Use the dual total on the **smooth comparison body** with incident $e^{-i\hat x\cdot X}$ and the second Green identity, without complex conjugation. The outgoing-outgoing term at infinity vanishes, and the plane-wave term gives the FF4 coefficient. With the material normal convention this gives
\[
     (F_E-F_D)(\hat x)=
       \int_{\partial D} w(X)\partial_{\nu_D} U_D[-\hat x](X)\,dS_X .
\]
The sign follows for example by taking the outgoing free-space kernel with pole inside $D$ in the outer flux identity, whose plane-wave flux is $e^{-i\hat x\cdot X_{\rm pole}}$. By (VII) and the energy estimate just proved the first trace has norm $O(\delta^{\lambda_*+1/2})$ and is supported in the band. By (VI) the dual pressure has band norm $O(\delta^{\lambda_*-1/2})$. Their product gives $O(\delta^{2\lambda_*})$ uniformly in $\hat x$. Subtraction for $E=C,C'$ completes (II).

The proof uses no physical plane-wave data other than the prescribed column. The dual total is a test for the radiation output of a homogeneous outgoing solution. No claim that its field also matches on $A,B$ is made. In particular a fixed far-field defect cannot be canceled simply by observing that inverse powers of the distance occur in an edge coefficient formula.

## 5. Two injectivity checks when the remote design is fixed

The first check concerns the linearized exterior problem. Suppose the original inner graph has the analytic continuation geometry used for (III) and all exterior faces are covered by the selected analytic face and its rotation. Allow an $R$-even smooth normal velocity $V$ supported in the smooth interior of the inner faces away from the seam. The Dirichlet Eulerian response $v$ is outgoing with boundary data $-Vq_C$ on the moving part and zero elsewhere. This follows by differentiating the zero trace in a smooth local deformation, or may be taken directly as the linearized boundary problem. To justify differentiability if used, take a smooth ambient deformation equal to the identity outside a compact subset away from the seam. Pull the problem to a fixed truncated exterior with the outgoing spherical Dirichlet-to-Neumann condition on the enclosing sphere. The coefficients are differentiable in operator norm under this deformation, and invertibility at the base follows from exterior well-posedness. Inverse differentiation gives the material derivative, and subtraction of the transport term gives the homogeneous exterior equation with the stated trace. The argument below only needs that linearized problem.

If this $v$ has an analytic Helmholtz germ across the selected point, it is zero on the neighboring inner face and then on the full exterior face by continuation. It is even by uniqueness and the prescribed symmetry of the velocity and original plane, hence zero on the whole wall of $O$. Its outgoing condition now gives $v=0$ outside $O$ and by continuation on $G_C$. Thus $Vq_C=0$. The pressure cannot vanish identically on a nonempty open patch of a smooth face, by zero Dirichlet trace, boundary Cauchy continuation and the incident plane at infinity. Therefore $V=0$. In particular two disjoint nonzero velocity controls, one near and one remote, cannot have exactly opposite full singular responses modulo analytic germs. This injectivity is for the actual two-phase complex response. It does not assert surjectivity of any singularity map or rule out one isolated inhomogeneous cancellation.

The second check is nonlinear. For a fixed $O$ and a fixed common seam collar, at most one smooth-interior inner radial graph can succeed under the implication used for (III). More precisely two such graphs agreeing on a neighborhood of every seam, smooth off the seams and each having far field $F_O$, must be equal. Indeed their two totals agree by exterior uniqueness and continuation on the connected common exterior of the radial graphs. If the graphs differ somewhere, take a boundary point of the interior of their coincidence set adjacent to the noncoincidence set, off the seams. Their difference is flat there. Relabel so an open set with $c_2>c_1$ accumulates at the point. For a smooth local extension $\widetilde U_1$ of the first total up to and across its own smooth face, the function
\[
    B(u)=\int_0^1\partial_r\widetilde U_1
                   \big((c_1(u)+t(c_2(u)-c_1(u)))u\big)\,dt
\]
vanishes on that open set. Indeed both endpoint values of the first total vanish by its own boundary condition and common exterior agreement at the larger radius. All derivatives of $B$ vanish at the accumulation point. Because $c_2-c_1$ is flat there, the same is true of the radial pressure of $U_1$ on its wall. The radial direction is transverse, hence the outward pressure is flat as well. Zero trace and the elliptic equation recursively give vanishing of every boundary derivative of the field. The boundary finite-order argument in [edge.md](edge.md), §1, applied on this smooth patch rules it out for the nontrivial physical field. Thus two successes cannot branch apart. This check leaves existence of the first success open.

## 6. The straight Helmholtz wedge and the exact inverse moments

This section changes to a **local auxiliary problem** with two flat walls. Let $0<r<b$, $0<\theta<\alpha=3\pi/2$ and $z_e$ denote distance along a straight edge. Suppress an axial Fourier factor $e^{i\mu z_e}$ for a fixed real $\mu$. The field satisfies the real transverse Helmholtz equation with coefficient $1-\mu^2$. This is a three-dimensional Helmholtz solution in the wedge, not a bounded three-dimensional scattering construction. Put $t=\log(b/r)$, $q(t)=(1-\mu^2)b^2 e^{-2t}$ and use values $g_0(t),g_\alpha(t)$ on the two sides. Let $h_n$ be the $2/\alpha$-normalized sine coefficients of the trace on the outer arc $t=0$. For $\nu=2n/3,\ n\ge1$, the corresponding coefficient $u_n(t)$ obeys
\[
 u_n''-\nu^2u_n+q u_n=-(2\nu/\alpha)G_n(t),\qquad
           G_n=g_0-(-1)^n g_\alpha,\quad u_n(0)=h_n.
\]
The sign follows from integration by parts twice in $\theta$. The regular radial solution normalized at infinity in $t$ is
\[
 \Phi_\nu(t)=e^{-\nu t}
  \sum_{m=0}^\infty
   \frac{[-q(t)/4]^m}{m!\prod_{j=1}^m(\nu+j)},\qquad
 |\Phi_\nu(0)-1|\le\exp\!\left(\frac{|q(0)|}{4(\nu+1)}\right)-1.
\]
Take $S_\nu$ solving the homogeneous equation with $S_\nu(0)=0,S_\nu'(0)=1$. For side data vanishing for $t>T$, the finite-energy field satisfies $u_n=a_n\Phi_\nu$ there. Indeed the other radial solution grows exponentially. A Wronskian calculation gives
\[
     \Phi_\nu(0)a_n=h_n+\alpha^{-1}M_n,\qquad
     M_n=\int_0^\infty 2\nu S_\nu(t)G_n(t)\,dt .                 \tag{IX}
\]
The derivative of $u_n S_\nu'-u_n'S_\nu$ is $(2\nu/\alpha)G_n S_\nu$. In particular the growing inverse weight is a property of the actual equation, not a replacement of it by the Laplacian.

For side data flat in $r$ at zero, the corresponding formula holds for each **fixed noninteger** $\nu$, with $a_n$ now the coefficient modulo a function flat in $r$. To see this, $\Phi_{-\nu}$ is defined by the same series and is independent of $\Phi_\nu$, with Wronskian of magnitude $2\nu$. Variation of constants on $t$ extending to infinity gives a particular solution consisting of these two functions times integrals from $t$ to infinity involving $G_n$ and the opposite function, divided by the Wronskian. Each integral is superexponentially small in $t$ because $G_n$ is flat. Multiplication by either fixed exponential preserves that property, including the first derivative. Finite energy kills the growing homogeneous solution and the Wronskian limit proves (IX). This is a row-by-row formal expansion assertion. Its constants are not uniform as $n$ tends to infinity.

If the solution is analytic through the vertex and the side data vanish on a collar, then $a_n=0$ for every $3\nmid n$. For example each angular projection of an analytic germ has an integer-power Taylor expansion in $r$, which cannot have leading noninteger exponent. The same necessity holds with flat traces, and analyticity further forces the flat traces themselves to be identically zero on a collar. Eliminating the noninteger moments alone need not produce an analytic germ.

## 7. Exact high-row growth on a separated support, including signed data

For either sign let $g=g_0\pm g_\alpha$ be nonzero complex data supported in $[0,T]$ as a function of $t$, with $g\in L^1$. Let $T_g>0$ be its essential upper support endpoint and $d_g=b e^{-T_g}$. Use $n=6j+1$ for the plus sign, $n=6j+2$ for the minus sign. For every $L^2$ outer trace the exact growth is
\[
              \limsup_{j\to\infty}|a_n|^{1/\nu}=e^{T_g}=b/d_g .
                                                                   \tag{X}
\]
Consequently any separated nonzero pair of side traces forces a subsequence of noninteger powers with this exponential growth. A compensating outer trace would need exponentially large coefficients on a subsequence and cannot lie in $L^2$. More precisely if the first $N$ rows are canceled by a trace that may depend on $N$, then for infinitely many $N=n$ in this subsequence its $L^2$ norm is at least a fixed positive constant times $(b/d_g-\epsilon)^\nu$, for every fixed small $\epsilon>0$. The side traces are kept fixed in this statement.

Here is a proof allowing arbitrary cancellations in the data and the exact nonzero Helmholtz term. On the triangle $0\le s\le t\le T$ write
\[
 S_\nu(t)=\frac{\sinh(\nu t)}{\nu}
               +\int_0^t K(t,s)\frac{\sinh(\nu s)}{\nu}\,ds .
\]
Substitution verifies this if
\[
 K_{tt}-K_{ss}+q(t)K=0,\quad K(t,0)=0,\qquad
               K(t,t)=-\tfrac12\int_0^t q .
\]
In $u=(t+s)/2,\ v=(t-s)/2$, with $Q(t)=\int_0^t q$, solve
\[
 K=\tfrac12(Q(v)-Q(u))
                -\int_0^u\int_0^v q(\xi+\eta)K(\xi,\eta)\,d\eta\,d\xi
\]
in the new variables, first on $u,v\ge0$, $u+v\le T$. Picard iteration gives a smooth solution antisymmetric in $u,v$. If $M=\sup_{[0,T]}|q|$, its magnitude is bounded by
\[
     \frac{MT}{2}\sum_{j\ge0}\frac{(MT^2/4)^j}{(j!)^2}.
\]
Indeed each double integration gives a factor bounded by $(uv)^j/(j!)^2$ at iteration $j$. This is a bounded-kernel correction independent of $\nu$.

The transposed integral replaces $g(s)$ by
\[
       \widetilde g(s)=g(s)+\int_s^T K(t,s)g(t)\,dt .
\]
It leaves the essential upper endpoint unchanged. The implication in one direction follows by support, the other by backward Volterra uniqueness on any terminal interval, using the bounded kernel and iteration. Thus
\[
 M_n=\int_0^T(e^{\nu s}-e^{-\nu s})\widetilde g(s)\,ds .
\]
The negative exponential integral stays bounded. Writing $\nu=4j+\nu_0$ and $x=e^{4s}$ makes the positive integral the $j$th ordinary moment of a complex finite measure on $[1,e^{4T_g}]$ having upper support endpoint $X_g=e^{4T_g}$.

For completeness the limsup of the $j$th roots of the moduli of these moments is $X_g$. The upper bound is immediate. A smaller limsup would give a Laurent expansion at infinity of the Cauchy transform $\int (z-x)^{-1}\,d\mu(x)$ converging on $|z|>X'$ for some $X'<X_g$. It agrees with the original transform off the interval on that region by continuation above and below the interval. Since this transform is locally integrable and the interval has planar measure zero, distributional $\partial_{\bar z}$ of the continued expression would imply $\pi\mu=0$ on $|z|>X'$. This contradicts the endpoint. The bound on $\Phi_\nu(0)-1$ and bounded outer data finish (X). The argument never estimates a signed integral from below by integrating its modulus.

An independent geometric check is available for the same straight wedge. Any analytic solution at the vertex zero on the two wall rays in a collar vanishes first on the interior opposite rays $\theta=\pi/2,\pi$, and there on their entire open lengths by real analyticity. Reflect the central right-angle sector oddly across each such ray. Uniqueness across the ray gives the actual solutions on both adjacent sectors. Thus both physical side traces vanish all the way to the outer arc. This check also applies to traces that were only assumed flat at the vertex once analytic continuation is required.

## 8. Why the absence of a collar changes the inverse-moment question

Here is a direct warning about allowing infinitely many controls accumulating at the vertex. Use $\mu=1$ so that the transverse equation is exactly harmonic while the three-dimensional equation still has unit frequency. For $\beta>0$ let
\[
  u(t,\theta)=\Im\exp\{-\beta(t+i(\theta-\alpha))^2\}.
\]
The full solution is $e^{iz_e}u$. Its data vanish on the outer arc and on $\theta=\alpha$, while
\[
          g_0(t)=e^{\beta\alpha^2-\beta t^2}\sin(2\beta\alpha t).
\]
The solution and its derivatives of every order are flat at $r=0$, since differentiation in Cartesian transverse coordinates incurs at most finitely many powers of $e^t$ and $t$. Nevertheless it is nonzero arbitrarily close to the vertex and cannot be analytic there. Every inverse moment in (IX) is zero. In fact $2\nu S_\nu=2\sinh(\nu t)$ and the Gaussian integral is proportional to $\sin(\alpha\nu)=0$ by even reflection of the product and completing the square. This gives exact cancellation, not merely small moments.

One may reflect and add the solution under $\theta\mapsto\alpha-\theta$ to give symmetric nonzero traces. The transverse real function
\[
    r^2\sin(2\theta)+u(t,\theta)+u(t,\alpha-\theta)
\]
has two zero sheets near the two sides, whose angular departures from $0,\alpha$ are flat in $r$. Indeed the expression continues in $\theta$ across the rays, and after division by $r^2$ the perturbation and its derivatives are still flat while the two simple angular derivatives of $\sin(2\theta)$ are nonzero. The implicit solutions extend smoothly to the vertex with unchanged jets. This is a local smooth-root demonstration only. No outgoing exterior or prescribed incident plane follows. In particular it cannot serve as an analytic one-point germ in the physical problem.

## 9. Two real phases coupled to real wall velocities

Now take $b=1$, $0<\mu\le1$ and write $\kappa^2=1-\mu^2$. In this section the radial functions are also denoted by their $r$ argument:
\[
     \Phi_j(r)=r^j E_j(r),\qquad
     E_j(r)=\sum_{m\ge0}
       \frac{(-\kappa^2r^2/4)^m}{m!\prod_{a=1}^m(j+a)} .
\]
For positive integers $j=2,4$ these are analytic regular Helmholtz radial factors. Consider the exact local analytic solution
\[
 U=\cos(\mu z_e)\Phi_2(r)\sin(2\theta)
                   +i\sin(\mu z_e)\Phi_4(r)\sin(4\theta).
\]
Its real phases are independent and have full zero trace on both sides. The local half-turn about the transverse bisector acts by $(r,\theta,z_e)\mapsto(r,\alpha-\theta,-z_e)$, under which both phases are even. For a real normal speed $V_0,V_\alpha$ of the two sides, independent of $z_e$, take normals out of the wedge and trace variations $-V_j\partial_{\nu_j}U$. Reversing both normal conventions just reverses the speeds. The traces are
\[
 \begin{split}
 g_0&=2r E_2 V_0\cos(\mu z_e)+4i r^3 E_4 V_0\sin(\mu z_e),\\
 g_\alpha&=2r E_2 V_\alpha\cos(\mu z_e)-4i r^3 E_4 V_\alpha\sin(\mu z_e).
 \end{split}
\]
Write $V_\pm=V_0\pm V_\alpha$. After removing the respective real or imaginary axial factors and constants $2,4$, the moments for the two quadratures have kernels $2\nu S_\nu r E_2$ and $2\nu S_\nu r^3 E_4$. On odd $n$ the first acts on $V_+$ and the second on $V_-$. On even $n$ the roles are reversed. Under the local half-turn constraint $V_\alpha=V_0$, the nontrivial rows are exactly the first family at odd $n$ and the second family at even $n$. This coupling uses real velocities on both sides. Independent complex Dirichlet controls would yield different moment problems.

For $3\nmid n$ divide each row by $\Phi_\nu(1)$, where $\Phi_\nu(1)$ is evaluated at **radius one**, i.e. $t=0$. This number is nonzero by the error bound of §6. Define
\[
 K_\nu(r)=\frac{2\nu S_\nu(t)}{\Phi_\nu(1)}
    =\Phi_{-\nu}(r)-\frac{\Phi_{-\nu}(1)}{\Phi_\nu(1)}\Phi_\nu(r)
\]
by the Wronskian. Within each fixed sign family pair row $n$ of the first quadrature with row $n+3$ of the second, whose index is $\nu+2$. The paired normalized kernels are
\[
           A_n=r E_2 K_\nu,\qquad B_{n+3}=r^3 E_4 K_{\nu+2}.
\]
All integrals use $dt=-dr/r$ in the orientation $r:1\to0$. Only a finite initial row can be unpaired in either sign family.

### 9.1. A genuine collapse at the grazing axial frequency

For $\mu=1$ the transverse potential is zero. Thus
\[
 A_n=r^{1-\nu}-r^{1+\nu},\qquad
 B_{n+3}=r^{1-\nu}-r^{5+\nu},\qquad
 A_n-B_{n+3}=-r^{1+\nu}(1-r^4).
\]
The large inverse weight has disappeared from the last expression. If all sufficiently high noninteger rows of both quadratures vanish for the same real velocity and zero outer trace, then for each active sign
\[
                \int_0^1 r^{\nu}(1-r^4)V_\pm(r)\,dr=0
\]
on a full arithmetic progression $\nu=\nu_0+4j$. For bounded velocities flat at zero the original individual integrals converge. The new positive-power moments force $V_\pm=0$ almost everywhere by polynomial density under $x=r^4$. More quantitatively, for any nonzero bounded velocity the limsup of the absolute values of these last moments raised to $1/\nu$ is its outermost essential support radius, by the Cauchy-transform argument of §7. Consequently a nonzero remote velocity cannot be compensated by velocities on a strictly smaller inner support, even with infinitely many flat controls accumulating at the vertex. This is a two-quadrature obstruction to the moment problem itself. It does not follow from the single complex trace example in §8.

### 9.2. A nonzero transverse Helmholtz term restores formal high-row control

For $0<\mu<1$ and each fixed noninteger $\nu>1$, the same pair has
\[
 \begin{split}
 A_n&=r^{1-\nu}(1+o(1)),\\
 A_n-B_{n+3}
   &=\kappa^2\,\frac{16-\nu^2}{30(\nu^2-1)}
                            r^{3-\nu}(1+o(1))\qquad (r\downarrow0).
 \end{split}                                                       \tag{XI}
\]
Indeed the coefficient before simplification is
\[
 \kappa^2\left(\frac1{4(\nu-1)}-\frac1{12}
                 -\frac1{4(\nu+1)}+\frac1{20}\right).
\]
The correction in $K_\nu$ enforcing zero at the outer arc contributes order $r^{1+\nu}$ to $A_n$, which is higher than $r^{3-\nu}$ since $\nu>1$. The coefficient in (XI) is nonzero for every noninteger row. For precision, the absolute remainder after division of the difference by $r^{3-\nu}$ is $O_\nu(r^{\min(2,2\nu-2)})$ by the convergent series. No estimate uniform in $\nu$ is asserted.

There is an exact consequence for this local linearized model. Fix an integer $m\ge0$, a radius $d\in(0,1)$ and any $\epsilon>0$. For all sufficiently large choices of cutoff index $N=N(m)$, assign **any** real numbers to the active noninteger moment rows of each quadrature at $n\ge N$. Then there exist real velocities, smooth and flat at $r=0$, supported in $[0,d)$ with $C^m$ norm below $\epsilon$, attaining all these assigned normalized real rows and giving zero on the noninteger rows below $N$. In the symmetric subspace only the active $V_+$ family is assigned and $V_0=V_\alpha$ can be imposed exactly. This is an infinite equality on formal inverse moments. No analytic continuation is inferred.

Here is the construction. Treat the two signs separately, and in each pair replace the second row by the first minus the second. The kernels in (XI) are convergent Laurent series in $r^{1/3}$ near zero, including the finitely many excluded low cases by using the original formula instead of (XI). The high rows have leading growth exponents $\beta=\nu-1,\nu-3$, meaning a nonzero multiple of $r^{-\beta}$. At a fixed sign the initial indices $n$ of the pairs all have the same parity. These exponents are distinct, since a collision between the two types would require an index difference of three. They increase without finite accumulation after ordering. All rows with exponents at most $m$ and the finitely many exceptional initial kernels may be assigned zero before starting. Indeed take $N$ so large that every pair touched by a nonzero target has both growth exponents greater than $m$ and exceeds the growth exponents of the finitely many initial exceptions. Rows of a pair are prescribed by taking the same linear combinations of the target numbers, including zeros on the original low rows. Any additional high rows with zero targets are included in the induction.

Suppose a row of growth exponent $\beta>m$ is next in increasing order. The preceding finite span has a basis of kernels with pairwise distinct leading exponents strictly less than $\beta$. This follows by elementary elimination in their convergent Laurent series, removing dependencies. Including the target kernel gives a list $k_i$ with different exponents $\beta_i$, the largest being $\beta$. For a small radius $a>0$ the functions $a^{\beta_i}k_i(ax)$ converge uniformly on $1\le x\le2$ to nonzero multiples of $x^{-\beta_i}$. These powers are linearly independent. Fixed compactly supported smooth test functions on $(1,2)$ can therefore be chosen to give an invertible limit matrix under $dx/x$ pairing. For example multiply the limiting powers by a common nonnegative bump positive on an open interval and use their Gram matrix. The same matrix for the scaled kernels has bounded inverse for all sufficiently small $a$, with constants depending on the finite step only.

A real linear combination of the rescaled bumps, multiplied by $a^\beta$, can thus be chosen orthogonal to every previous kernel and to have any required residual $D$ on the new row. Its $C^j$ cost is at most $C_j|D|a^{\beta-j}$, with constants independent of this small $a$ at the given step. Choose its support $[a,2a]$ inside $(0,d)$ below the preceding support and $a$ tending to zero. At step $k$ ensure norm below $\epsilon 2^{-k-2}$ simultaneously through some integer $j_k\ge m$ with $j_k<\beta$ and $j_k\to\infty$, possible because $\beta\to\infty$. The sum is smooth and flat at zero by convergence of every fixed derivative, and has the desired $C^m$ bound after recombining the two signs. Each fixed row integral passes to the sum, since the tails converge in a norm $C^j$ with $j$ greater than its growth exponent and have zero jets at zero. Higher steps preserve the row exactly. This proves the assertion even for target sequences with arbitrarily rapid growth.

In particular an arbitrary remote velocity in this local model with control-supported trace and no outer-arc change can have its entire sufficiently high noninteger sequence canceled without altering any preassigned low rows. The construction may require arbitrarily small radii at each step. It gives no uniform analyticity radius, and the order of the limits in §6 cannot be reversed. If the combined side trace is nonzero and flat at zero, a genuine analytic solution through the vertex would force that trace to vanish in a collar. A nonzero remaining separated trace would then contradict §7. Also, the finite-radius Dirichlet problem in this auxiliary wedge with zero outer-arc trace does have an ordinary finite-energy solution for the constructed velocities. A lift of the smooth side data supported away from the outer arc is obtained by interpolating linearly in angle, which has finite energy because of flatness. For zero trace at $r=1$ the estimate
\[
      \int_0^1 |f(r)|^2r\,dr\le\frac14\int_0^1 |f'(r)|^2r\,dr
\]
follows by Cauchy–Schwarz from $|f(r)|^2\le|\log r|\int_r^1|f'|^2s\,ds$. Integration in angle gives coercivity for $\kappa^2\le1$. Thus the row identities concern actual weak solutions of the local model and cannot establish analytic extension of those solutions.

## 10. What the comparison allows

The fixed-frequency comparison separates three facts. The exact straight-edge inverse weights are large at every fixed nonzero transverse or axial parameter. Allowing infinitely many flat real controls can restore all sufficiently high formal moment equations when the two transverse phase orders are two and four and the transverse Helmholtz term is nonzero. At the grazing frequency those coupled rows instead contain a determinate family of ordinary moments. Neither model replaces the true outgoing correction, the measured plane coefficient or the full closed-wall pairing. The analytic edge condition in the actual radial family has the separate nonlinear lower bound (III), with no small-deformation assumption inside the permitted band. A search using successively thinner bands must already have removed the remote physical error at the corresponding scale, or must change the fixed outer or remote design as well. No solution of the general physical problem is claimed.
