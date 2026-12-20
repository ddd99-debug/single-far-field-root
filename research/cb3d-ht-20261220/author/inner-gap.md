# A shrinking-band test at one tangent ball of the physical core

The original problem asks whether the one coefficient-one plane $p=e^{ikd\cdot x}$ and its full complex FF4 column distinguish all original smooth connected sound-soft materials in three dimensions. We work at $k=1,d=e_3$ and with the half-turn $R$ about that axis. We need $A\ne B=RA$ and seek $F_A=F_B$. The following test uses **one** genuine exterior Dirichlet solution and a single tangent ball. The solution need not admit an outgoing series on a sphere in the common interior. The test concerns a search for a counterexample only.

## Result

Take either of the radial or toroidal graph pairs of [the geometric construction](core.md), with connected faces as there. Write $C=A\cap B$ for the smaller envelope, $H=\partial A\cap B$ for the inner face on the wall of $A$, $S=\partial A\cap G_B$ for its exterior face. The two compounds $C,A\cup B$ are auxiliary Lipschitz bodies, the candidates are the two smooth materials. We assume that $S$ is connected real analytic as an embedded open surface and that $\partial A$ is analytic in a neighborhood of one point $P$ of its transverse intersection with $\partial B$. At $P$ assume a right angle. There is no analyticity requirement on the rest of $H$. Let $U_C$ denote the true exterior total for $C$ with the prescribed plane and the outgoing scattered wave.

Choose $0<a<1$ small and put $y=P+a\nu_A(P)$. The closed ball about $y$ of radius $a$ meets $\bar A$ only at $P$ by smooth embeddedness and compactness. It is a ball in $G_C$ up to this contact. On $|x-y|=a$ write
\[
 b_l^2=\sum_{m=-l}^l\left|\int_{\mathbb S^2} U_C(y+a\omega)
                              \overline{Y_{lm}(\omega)}\,d\omega\right|^2
\]
in orthonormal harmonics, with the ordinary Sobolev trace. These real numbers are for the actual Helmholtz field in this ball. In particular the modes are regular spherical Bessel waves about $y$. The weights are not far-field coefficients about the incidence axis.

**Claim.** For every fixed $0<\delta<1$, failure of the half-turn equality implies the existence of $K<\infty$ and $N_0$ such that
\[
           \left(\sum_{\delta N\le l\le N} b_l^2\right)^{1/2}
                             \ge \exp(-K\sqrt N)
                        \qquad(N\ge N_0).                            \tag{90}
\]
Equality of the far fields instead implies $b_l\le C_0 e^{-c_0 l}$ with $c_0>0$. The constants are allowed to depend on the geometry, point, ball and $\delta$. Thus to obtain an exact counterexample in this class it would suffice on a single geometry to beat every constant in the square-root exponent along one sequence of proportional bands. We have not found such a geometry. Nothing in the claim permits changing the body with $N$.

The proof has four parts: sharp growth on real balls with a finite spectral gap in the data, passage to each side of a tangent plane, propagation of smallness through a corner on a shrinking analytic surface disk, and use of the real incident experiment. We detail the last propagation since smallness on one shrinking patch by itself would not imply vanishing on an open face.

## 1. Reduction to a gap and the interior expansion

The inner boundary of $C$ consists of $H,RH$ and their finite smooth intersection curves. The common union $G_A\cup G_B=G_C$ in these graph geometries follows directly by taking the smaller radius. If the patterns match, Rellich and connectedness give a single solution there by gluing on the open overlap. This is the true $U_C$ by exterior uniqueness. Indeed near the seam both own solutions are smooth up to their walls and have bounded gradients, and the zero traces hold on both faces, so the glued function is locally in the required $H^1$ space up to the Lipschitz boundary and has zero trace. The analytic boundary at $P$ and zero Dirichlet condition on $A$ give an analytic continuation of $U_A$ through $P$ (the local estimate below suffices). It follows that the regular ball solution extends to a slightly larger real ball about $y$. At the remaining points of its sphere it was already interior. This gives the stated exponential bound by the radial factors below.

Conversely assume (90) fails, taking $N\to\infty$ through a subsequence. We may arrange
\[
     \Big(\sum_{\delta N\le l\le N} b_l^2\Big)^{1/2}\le e^{-L_N},
 \qquad L_N/\sqrt N\longrightarrow\infty,\qquad h=L_N/N\longrightarrow0.
                                                                        \tag{91}
\]
Indeed one may reduce $L_N$ to at most $N^{3/4}$. In particular $N h^2\to\infty$. In the ball of radius $a$ expand $U_C$ and retain just the terms $l<\delta N$ as an entire solution $V_N$. The regular radial multiplier from the sphere of radius $a$ to radius $r$ is
\[
 (r/a)^l\,\frac{J_l(r^2)}{J_l(a^2)},\qquad
 J_l(q)=\sum_{j=0}^\infty
       \frac{(-q)^j}{2^j j!(2l+3)(2l+5)\cdots(2l+2j+1)} .
\]
This follows by separating the equation and using regularity at the centre, then taking the radial trace. The factors $J_l$ are uniformly bounded on any fixed complex compact set and uniformly bounded away from zero on $0\le q\le1$ by the series. The coefficient norms are square summable. The same formulas apply at a new centre on a smaller ball.

## 2. Uniform analytic continuation at a shrinking distance from the edge

Take a real analytic surface chart $X(s,t)$ on $\partial A$ with origin $P$, $\partial_t X(0,0)=\nu_B(P)$ and $\partial_s X(0,0)$ a unit tangent to the seam. For example use the graph over the tangent plane. The seam need not be analytic. For $|s|\le |t|$, $0<|t|\ll1$, the signed distance to $\partial B$ at $X(s,t)$ is $t+O(t^2+s^2)$, positive outward. Therefore $t<0$ gives $H$ and $t>0$ gives $S$. Write $p_0=X(s,t)$, $T=|t|$. We have
\[
              \big||p_0-y|-a\big|\le C T^2 .                      \tag{92}
\]
The total $U_C$ has a solution representative $W$ on a ball $B_{cT}(p_0)$ with fixed $c>0$ and $|W|\le C T^{-m}$ for some fixed $m$. On the positive side this is an interior ball of $G_C$. On the negative side it is a continuation through the analytic Dirichlet wall of $A$. On either side it agrees with the true field on the portion of the small ball in $G_C$. The constants do not depend on $s,t$.

Here are details for the estimate. A ball of radius comparable to $T$ on the negative side sees only the wall $A$ and its zero trace. After translation, scaling by $r_0\asymp T$, rotation and flattening the analytic graph by a shear in the last variable, the local field $u$ solves on the unit half-ball
\[
       \partial_i(a^{ij}\partial_j u)+r_0^2 u=0,\qquad u|_{\xi_3=0}=0 .
\]
The matrix is uniformly elliptic and independent of $\xi_3$, with order-$j$ tangential derivatives bounded by $C L^j j!$ for fixed constants. This follows on a fixed analytic chart by convergent series on smaller complex polydisks; scaling only improves the derivative factors. The same holds for coefficients after solving for $\partial_3^2 u$, using the analytic inverse of the positive last diagonal entry. The $H^1$ norm $E$ on this scaled half-ball is bounded by $C T^{-3/2}$ from the local finite energy of the one fixed field. The interior case uses the full ball and identity coefficients.

Write $D'$ for tangential derivatives and $M_p(s_0)$ for the maximum of the $L^2$ norms of $\nabla (D')^\alpha u$ over $|\alpha|=p$ on the half-ball of radius $s_0$. Differentiating tangentially and testing with a cutoff squared times the conjugate differentiated unknown gives for $p\ge1$, $1/2\le s_0<s_1<1$,
\[
 M_p(s_0)\le C\left(\frac{M_{p-1}(s_1)}{s_1-s_0}+
      \sum_{j=1}^p \binom pj L^j j!\, M_{p-j}(s_1)\right).
\]
Indeed differentiated coefficient terms are divergences of products with lower gradients. Estimate their pairings with the cutoff-gradient terms by Cauchy–Schwarz, absorbing half the leading elliptic energy. The bound $\|(D')^\alpha u\|_2\le M_{p-1}$ handles the lower-order and cutoff terms. The multi-index binomial coefficients with $j$ derivatives on the matrix sum to $\binom pj$. The smooth differentiations are justified by local smooth Dirichlet regularity, or first by the same energy test on tangential difference quotients with zero flat trace. In the latter argument each difference of the coefficients multiplies an already controlled gradient and successive normal derivatives are recovered from the equation.

Taking $s_1-s_0=(1-s_0)/(2p)$ gives
\[
                  M_p(s_0)\le E B^p p!(1-s_0)^{-p}.
\]
Indeed in the induction $(1-1/(2p))^{-p}\le2$ and one can arrange $C'(B^{-1}+\sum_{j\ge1}(L/B)^j)<1$. On the half-ball of radius $1/2$ all derivatives then satisfy
\[
              \|\partial^\beta u\|_2\le C E K^{|\beta|} D^{\beta_3}|\beta|! .
\]
The cases $\beta_3=0,1$ follow already. After solving for $\partial_3^2$ all right side terms have order at most two and at most one normal derivative. Apply the remaining derivatives and induct on $\beta_3$. At total order $n$ a term with $j$ derivatives on a coefficient has the combinatorial bound $\binom{n-2}j C L_1^j j!(n-j)!\le C L_1^j n!$. There is a gain of $K^{-j}$ and at least $D^{-1}$. Choose $K>2L_1$ sufficiently large for the initial cases, then $D$ large. The full-ball estimate follows with interior cutoffs.

The $H^2$ supremum estimate gives pointwise derivative bounds $C E B_1^n n!$, absorbing polynomial factors in $B_1$. The Taylor series at the centre converges on a fixed smaller ball with bound $C E$ and agrees on the original side by Taylor's formula. Undo the analytic shear. The extension satisfies the original constant-coefficient equation by analyticity. This also supplies the fixed-scale continuation used in §1. No estimate here applies **at** a reentrant edge of $C$.

## 3. Crossing the tangent sphere

Fix $0<\gamma<1$, and take $\gamma h\le T=|t|\le h,\ |s|\le T$. Constants below are independent of $\gamma$ though how late to go in the sequence may depend on it. Take $D=bT$, $e=\sigma D$ with $(2+\sigma)b<\min(a,c)$ and $0<\sigma<1/4$, and centre the following three spheres at $x_0=p_0+D(y-p_0)/|y-p_0|$. We have
\[
\begin{array}{ll}
 |W-V_N|\le \exp\{-(1-o(1))eN/a\}
                          &\text{on } |x-x_0|=D-e,\\
 |W-V_N|\le \exp\{(\delta+o(1))eN/a\}
                          &\text{on } |x-x_0|=D+e.                  \tag{93}
\end{array}
\]
Indeed the inner sphere lies at radii at most $a-e+O(T^2)$ about $y$, by (92). There $W$ equals the true ball solution. The omitted modes through $N$ have sum $O(N e^{-L_N})$ by the addition theorem and (91). The higher tail is bounded by a polynomial in $N,T^{-1}$ times $(1-e/a+O(T^2))^N$ by geometric summation. On the outer sphere use individual growth of retained modes up to radius $a+e+O(T^2)$ and the polynomial bound for $W$. The cost of $NT^2$ and logarithms of all polynomial factors is $o(e N)$ by (91).

For Helmholtz solutions on this concentric ball the spherical $L^2(d\omega)$ norm is comparable with absolute factors to $(\sum_l d_l^2 r^{2l})^{1/2}$ with coefficients $d_l$ fixed for the solution, by §1. Its comparison logarithm is convex in $\log r$ by Hölder's inequality. The weight on the inner bound at radius $(1+\kappa\sigma)D$ is
\[
       \theta=\frac{\log((1+\sigma)/(1+\kappa\sigma))}
                              {\log((1+\sigma)/(1-\sigma))}.
\]
Choose $\sigma,\kappa>0$ so small that $\theta-(1-\theta)\delta>0$, possible since $\theta$ can approach $1/2$. Evaluate at $p_0$ by summing the regular expansion from this intermediate radius to $D$, a fixed ratio less than one. The loss is bounded independently of $N$ by the addition theorem. All radii lie in the continuation ball. For some fixed $c_1>0$,
\[
        |V_N(p_0)-W(p_0)|\le \exp(-c_1 N |t|)
         \quad(\gamma h\le |t|\le h,\ |s|\le |t|).                    \tag{94}
\]
Thus $V_N$ itself satisfies that bound on the negative part of the strip. An unspecified interpolation exponent would not suffice for $\delta$ close to one.

## 4. Propagation on the surface

The smallness in (94) has a linear exponent in $|t|$, while real growth has only a quadratic exponent. For real $|s|\le\gamma h$ put
\[
       v_N(\zeta)=L_N^{-1}\log|V_N(X(s,h\zeta))| .
\]
Uniformly in those $s$,
\[
\begin{split}
   v_N(\zeta)&\le C_1 && (|\zeta|\le1),\\
   v_N(x)&\le o(1) && (-1\le x\le1,\ x\ \text{real}),\\
   v_N(x)&\le-c_1 |x| && (-1\le x\le-\gamma).
\end{split}                                                        \tag{95}
\]
The real-axis bound follows by $|X(s,hx)-y|\le a+O(h^2)$ and the radial expansion with polynomial factors. The last bound is (94). For complex arguments the holomorphic radius from $y$ is $a+O(h)$, taking the branch near the positive value. The complex angular displacement from the direction at $P$ is $O(h)$. Use a local chart by two rotations about perpendicular tangent axes with angles of that size by the inverse function theorem. Degree-$l$ evaluation has norm at most $\sqrt{(2l+1)/(4\pi)}\exp(C l h)$ there. Each rotation axis diagonalizes with frequencies from $-l$ to $l$, real rotations are unitary and initial real evaluation has the addition-theorem norm. Section 1 gives the first bound since $\log N=o(L_N)$.

We can fix $\lambda,c_2>0$ and $\gamma=\lambda/16$ so that
\[
                    v_N(\zeta)\le-c_2\quad (|\zeta|\le\lambda/2).       \tag{96}
\]
For $|\zeta|=\lambda$ in the upper half-disk the positive contribution of the curved boundary to a harmonic majorant is at most $C_2\Im\zeta$. Indeed the harmonic measure of the arc is $O(\Im\zeta)$ near the origin by odd reflection and an interior gradient bound. For the negative contribution use the upper half-plane Poisson integral of a continuous nonpositive function supported in $[-1/4,-2\lambda]$, of magnitude at most $c_1|x|$ and equal to $-c_1|x|$ on $[-1/8,-3\lambda]$. This integral is $O(\Im\zeta)$ on the curved boundary, so an extra fixed multiple of $\Im\zeta$ suffices there. On the small circle its negative magnitude is at least
\[
                  c_3\Im\zeta\int_{3\lambda}^{1/8}\frac{du}{u}
\]
by $|u+\zeta|\le4u/3$. Subharmonic comparison in both half-disks gives
\[
      v_N(\lambda e^{i\theta})\le o(1)+
                     (C_3-c_3\log(1/\lambda))\lambda|\sin\theta|.
\]
The constants are independent of small $\lambda$. Choose it first to make the coefficient strictly negative. The Poisson kernel on the half-radius subdisk is bounded below relative to normalized angle, proving (96), including at zeros. Equivalently truncate the logarithms from below at a sufficiently negative level.

As $W=U_C$ on the positive side, (94),(96) now give
\[
   |U_C(X(s,t))|\le e^{-c_4 L_N},\quad
     |s|\le\gamma h,\quad \lambda h/4\le t\le\lambda h/2              \tag{97}
\]
for some fixed $c_4>0$. The surface disk is shrinking, so this is not yet a vanishing result.

## 5. One small interval suffices

For fixed $j\ge0$ let $f_j(t)=\partial_s^j U_C(X(s,t))|_{s=0}$, differentiating the composition. On the positive interval of (97) the same estimate holds for $|f_j|$ with some $c_{4,j}>0$ in place of $c_4$. Indeed all fixed-order tangential derivatives there are bounded by powers of $h^{-1}$ by §2. Use order-$j$ forward differences at zero with step $\exp[-c_4 L_N/(2j+2)]$, which fits the strip, with error bounded by the step times a polynomial in $h^{-1}$.

Each $f_j$ has a holomorphic continuation to the disk $\Re t>M|t|^2$ with at most polynomial growth in $1/|t|$ for large fixed $M$. Here is the geometric argument, related to [the transverse ray calculation](pressure-ray.md). The total $U_C$ is the plane minus the outgoing layer of the compact finite pressure measure of $C$. Indeed zero extension and applying $\Delta+1$ gives a measure on the boundary: apply convex positive-part smoothing to the two real components and their negatives, test the weak equation with the derivative of this smoothing times a nonnegative test, and pass to the limit. The resulting distributions for the four positive parts are nonnegative, hence locally finite measures. Their differences give the assertion, with boundary support by the interior equations. Whole-space outgoing uniqueness gives the representation.

For $Z=X(0,t)=u+iv$ the real kernel singular set is
\[
       \{u+w:\ w\cdot v=0,\ |w|=|v|\}.
\]
Its distance to $\bar B$ is at least $c_5|t|^2$. In fact $Z=P+t\nu_B(P)+O(|t|^2)$, so the minimum height above the tangent plane is at least $\Re t-C |t|^2$, since $|v\times\nu_B(P)|=O(|t|^2)$. The points all lie within $O(|t|)$ of $P$. Use the smooth local graph of $\partial B$ and take $M$ large. For every $x$ on $\partial C\subset\bar B$ we have
\[
             |(Z-x)\cdot(Z-x)|\ \ge\ c_5^2 |t|^4 .
\]
Indeed the modulus is the product of distances to the nearest and farthest points on the singular circle, by separating the component along $v$ and the perpendicular radius, also valid when $v=0$. The square roots can thus be followed in the simply connected disk from positive real $t$. Differentiating the kernel any fixed number of times in $s$ at zero uses only bounded chart derivatives and powers of inverse distances, since the exponential is bounded on bounded complex distances. Integration gives the claimed polynomial bounds. The roots depend continuously on the source locally by continuation of the positive initial values. No continuation through the ridge was assumed.

Set $w=1/t-M$. Multiply $f_j(1/(w+M))$ by a sufficiently high negative power of $w+M$ and a nonzero constant to obtain a holomorphic function $g$ of modulus at most one on the right half-plane. By (97) and the derivative estimates,
\[
       \log|g|\le-c_{6,j}L_N\qquad
          (u_0/h\le w\le u_1/h,\ w\ \text{real})
\]
for any fixed $2/\lambda<u_0<u_1<4/\lambda$ at late stages. To propagate this use the harmonic function off the indicated slit
\[
       B_h(w)=h\int_{u_0/h}^{u_1/h}
                  \log\left|\frac{w+x}{w-x}\right|\,dx .
\]
It vanishes on the imaginary axis, tends to zero at infinity for each $h$, and is bounded above on the slit by an absolute constant depending on the two endpoints by scaling and integrability of the logarithm. At each fixed $w$ with $\Re w>0$ it is at least $c(w)h$ for all sufficiently small $h$, by expanding the logarithm. The maximum principle applied to $\log|g|$ plus a sufficiently small positive multiple of $L_N B_h$ gives
\[
                  \log|g(w)|\le-c_j(w) L_N h .
\]
One may first work on bounded half-disks and pass to the limit. The boundedness by one gives the outer and imaginary-axis bounds in the limit, and the slit inequality holds also at its endpoints. Since $L_N h=L_N^2/N\to\infty$, this proves $g=0$, hence $f_j=0$ for every $j$. This is where the scale in (90) enters.

All the angular derivatives in $s$ of the trace now vanish along a positive real interval of $t$. The composition is real analytic locally on that part of $S$, so it vanishes on an open surface patch. Connected analyticity gives zero on all $S$. Together with zero trace on $H$ this supplies the full Dirichlet condition on $\partial A$, since the smooth edge has surface measure zero. The restriction of $U_C$ to $G_A$ is therefore the actual $U_A$ by exterior uniqueness. Rotational invariance of $C$ and of the one incident plane yields the same field on $G_B$ by restriction. This proves the required implication and (90).

## Remaining issue

For a fixed failure, any specified relative band in (90) must eventually carry a signal above the indicated scale. For a true match the entire tail is exponentially small. This gives a real physical test for the nonlinear search, not a construction of a successful member. The auxiliary core is neither of the original two materials at a transverse point. In particular, the trace in (90) cannot be replaced by that of the smooth obstacle $A$ alone, for which the continuation at $P$ would have been automatic.
