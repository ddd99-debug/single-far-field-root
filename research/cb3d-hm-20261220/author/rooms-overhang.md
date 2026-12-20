# Backward-facing hidden chambers and a uniform whole-spectrum pressure separation

This author addendum removes the requirement that the inner wall be a graph in a fixed direction in the pressure obstruction of [rooms-bay.md](rooms-bay.md). The scalar test uses the true outer pressure. Reverse-facing wall pieces may have arbitrary slopes, area and number of sheets. We give alternatives using a small covering cost or unrestricted folds in a terminal layer. The result includes a smooth chamber with a bulb and a bent-back wall in the exact double-level experiment of [rooms-bay-double.md](rooms-bay-double.md). No direction gives a parallel-interval description of the resulting material.

## 1. Geometry and pressure hypothesis

Let $Q$ be a bounded Lipschitz comparison room in $-A_0<x<H_0$, with piecewise smooth boundary consisting of $\Sigma$ and the true wall $\Gamma$ up to finitely many smooth edges. Write $n$ for its outer normal and $e_x$ for the direction of measurement of the signs. We allow multiple component intervals on parallel lines. Use $k>0$, and let $\beta$ be the actual pressure on $\Sigma$ from the exterior of the filled obstacle, in the same normal direction. For a match the actual restriction to $Q$ is a Dirichlet mode with this conormal, as in §1 of the bay proof. In the hidden examples the portion in $x>0$ may be varied without changing $\Sigma$ or $\beta$.

Fix a smooth compactly supported function $0\le\pi_0\le1$ meeting $\partial Q$ only on a compact subset of the **open** $\Sigma$, and equal to one on all of $\Sigma$ with $n_x<0$. Suppose that for some $H\ge H_0$, with $b(x)=H-x$,
\[
          B_\beta=\int_\Sigma \pi_0 b\,n_x|\beta|^2>0.             \tag{P1}
\]
In the bay examples take $\pi_0=\sigma\zeta+\theta$ from (B2), choosing $0\le\zeta\le1$. The cutoffs have disjoint $x$ supports in their two summands. All back points with $n_x<0$ have $x<-4$, and the other cutoff sees a patch facing the interior of the visible bay, away from the true room wall. These properties hold for each sufficiently accurate finite fitting. Formula (B2) gives $\int_\Sigma\pi_0 n_x|\beta|^2>0$, so one can fix a sufficiently large finite $H$ for (P1). For example take $H>H_0+\big|\int_\Sigma\pi_0 x n_x|\beta|^2\big|/\int_\Sigma\pi_0 n_x|\beta|^2$. Only compact interior pieces of the face are measured. Their actual conormals are smooth.

Set $D=H+A_0$, $\alpha=\pi/D$. Suppose the regular points of $\Gamma$ where $n_x<0$ lie in a finite union of balls $B_{r_j}(P_j)$. Choose $R_j>r_j$ so that $B_{R_j}(P_j)$ avoid $\operatorname{supp}(\pi_0)\cap\partial Q$ and
\[
             \sum_j \left(R_j+\frac{D}{\log(R_j/r_j)}\right)
                            \le \frac{\alpha^2}{72 k^3}.          \tag{P2}
\]
There is no bound on how much of a wall lies in one ball, on oscillations there or on the number of its reverse-facing portions.

**Conclusion.** Put
\[
          \epsilon_*=\min\left(k^2,\frac{\alpha^2}
                                          {2(1+2\sqrt2 D k)}\right).
\]
Every $w\in H^1_0(Q)$ with $r=(-\Delta-k^2)w\in L^2(Q)$ and $\|r\|_2\le\epsilon_*\|w\|_2$ satisfies
\[
                  \int_\Sigma\pi_0 b\, n_x|\partial_n w|^2
                                  \le-\alpha^2\|w\|_2^2 .         \tag{P3}
\]
In particular (P3) holds throughout the complete complex spectral subspace of the Dirichlet Laplacian for $[k^2-\epsilon_*,k^2+\epsilon_*]$, by orthogonality and the spectral theorem. This also gives a single lower bound for the distance from the actual pressure on the observed patch $S=\Sigma\cap\operatorname{supp}\pi_0$. For $m_\pm=(\pm\pi_0 b n_x)_+$ and $q=\partial_n w$ there,
\[
 \|\beta-q\|_{L^2(S)}
  \ \ge\
  \frac{\|\sqrt{m_+}\,\beta\|_2-\|\sqrt{m_-}\,\beta\|_2}{\sqrt{2D}}
  \ >0 .                                                         \tag{P4}
\]
Indeed (P3) gives $\|\sqrt{m_+}\,q\|\le\|\sqrt{m_-}\,q\|$, and the triangle inequality with the disjoint weights proves (P4). Equations (P1) and (P3) are incompatible with matching even when the aperture feedback has an exact two-phase fixed point. The hypotheses and constants can be kept unchanged when the buried wall is varied within these bounds.

## 2. A local energy bound with no common boundary regularity

Extend $w$ by zero. Write $M=\|w\|_2$, $G=\|\nabla w\|_2$, so $G^2\le(k^2+\epsilon_*)M^2\le2k^2M^2$. For any point $P$ let $s=|X-P|$. Then
\[
       \int_Q\frac{|\nabla w|^2+k^2|w|^2}{s}
                                           \le6k^3 M^2.          \tag{P5}
\]
For clarity the three-dimensional Hardy bound $\|w/s\|_2\le2G$ follows by integration against $\operatorname{div}((X-P)/s^2)=1/s^2$ and Cauchy–Schwarz. Likewise $\int |w|^2/s\le M G$ by $\operatorname{div}((X-P)/s)=2/s$. These identities first hold for smooth compactly supported functions by removing a ball around $P$, and then for the zero extensions by density.

Use the smooth positive weight $V_\delta=(s^2+\delta^2)^{-1/2}$, for which $\Delta V_\delta=-3\delta^2(s^2+\delta^2)^{-5/2}\le0$. The weak equation with test $V_\delta w$, integrated by parts in the cross term, gives
\[
  \int V_\delta (|\nabla w|^2-k^2|w|^2)
       =\tfrac12\int |w|^2\Delta V_\delta
                                  +\operatorname{Re}\int r V_\delta\bar w .
\]
The integrations use global zero extension for the scalar $|w|^2$. Add twice the mass term and let $\delta\downarrow0$ by monotone convergence on the left. The bound $2k^2 M G+2\|r\|_2 G\le4\sqrt2 k^3M^2$ proves (P5).

## 3. An inward test with the reverse portions removed

Write
\[
   J=2\operatorname{Re}(\overline{w_x}\nabla w)
                      -e_x(|\nabla w|^2-k^2|w|^2),\qquad
   e=|\nabla w|^2+k^2|w|^2 .
\]
Thus $|J|\le3 e$, and on smooth portions $\operatorname{div}J=-2\operatorname{Re}(\overline{w_x}r)$. On a smooth Dirichlet patch $J\cdot n=n_x|\partial_n w|^2$, with local $H^2$ regularity from the $L^2$ source.

For each ball use a smooth $\chi_j$ equal to zero up to $r_j$ and one beyond $R_j$, with $0\le\chi_j\le1$ and
$|\nabla\chi_j|\le2/(|X-P_j|\log(R_j/r_j))$. Take a smooth transition in the rescaled logarithm with derivative bounded by two. Put $\chi=\prod_j\chi_j$. Then
\[
 \begin{split}
 \int_Q J\cdot\nabla(b\chi)
   &\le -2\|w_x\|^2+\operatorname{Re}\int_Q r\bar w
           +36 k^3 M^2\sum_j\left(R_j+\frac{D}{\log(R_j/r_j)}\right).
                                                                    \tag{P6}
 \end{split}
\]
In fact $\int J\cdot\nabla b=-2\|w_x\|^2+\operatorname{Re}\int r\bar w$. The cutoff loss is bounded by
$3\sum_j\int_{B_{R_j}} e+6D\sum_j\int_Q e/(|X-P_j|\log(R_j/r_j))$, which suffices by (P5).

Put $l=(1-\pi_0)b\chi$. This is nonnegative within the box and vanishes at all regular boundary points with $n_x<0$. If needed multiply by a smooth compact cutoff equal to one near the closed room. For sufficiently small $t>0$ the map $F_t(X)=X-tl(X)e_x$ is increasing on every $x$ line and sends $Q$ into itself up to null sets. To justify the last assertion, for almost every projected point $u$, the vertical line misses all edges and is transverse to the smooth faces, by the regular value theorem and Sard's theorem on each face. Every interval of that section has its lower endpoint at a face with $n_x<0$, so the endpoint is fixed. The upper endpoint can move only down. This proves the needed inclusion by slicing. In particular the zero-extended $w_t=w\circ F_t^{-1}$ belongs to $H^1_0(Q)$ by the Lipschitz zero-extension characterization. No assertion of transversality is made at an exceptional fiber.

For the real energy $\mathcal E(w)=\int_Q(|\nabla w|^2-k^2|w|^2)$, changing variables gives
\[
 \lim_{t\downarrow0}\frac{\mathcal E(w_t)-\mathcal E(w)}t
           =\int_Q J\cdot\nabla l
           \ \ge\ 2\operatorname{Re}\int_Q r l\overline{w_x}.     \tag{P7}
\]
Indeed $(w_t-w)/t\to l w_x$ in $L^2$ by integration along the maps and approximation by smooth functions, and the weak equation leaves an energy remainder $\mathcal E(w_t-w)\ge-k^2\|w_t-w\|^2\ge-Ct^2$ for the fixed test. This proves the inequality independently of any full-wall normal regularity.

On the support of $\pi_0$ the only boundary points are in the smooth open $\Sigma$. Thus
\[
 \int_Q J\cdot\nabla(\pi_0 b\chi)
   =\int_\Sigma\pi_0 b n_x|q|^2+
                     2\operatorname{Re}\int_Q r\pi_0 b\chi\overline{w_x}.
\]
Here $\chi=1$ on the observed boundary. This follows by integration by parts using local $H^2$ regularity and smooth approximation there. Add (P7), use (P6), and use $\|w_x\|^2\ge\alpha^2M^2$ by vertical Poincaré in the containing slab. The result is
\[
 \int_\Sigma\pi_0 b n_x|q|^2
 \le M^2\left[-2\alpha^2+(1+2\sqrt2Dk)\epsilon_*+
                   36 k^3\sum_j\left(R_j+\frac{D}{\log(R_j/r_j)}\right)\right].
\]
The chosen constants imply (P3). This argument allows arbitrary numbers of real room modes and retains all derivatives of the actual multiplier, including those of the logarithmic cutoffs.

## 4. A body with no linear interval direction, still exactly resonant

Start at one fixed finite tuned member of [rooms-bay-double.md](rooms-bay-double.md). Its entire real room eigenspace at $k^2=\lambda_\varepsilon$ has dimension two and is $J$-even. Here $J$ denotes reflection in the $y$ coordinate. Keep its $\Sigma,Q_-,I,O$ fixed. On a compact portion of the positive hidden graph away from the rim choose a point $P$ on $y=0$ and a small coordinate ball in $x>0$ about it. This ball can be kept away from all other walls, the observation cutoffs and the aperture. The corresponding region in $x<0$ is already in $Q_-$ and away from $\partial Q_-$. All positive fluid added here will therefore belong to the bounded common fluid after reflection. There is also room to keep the hidden chamber inside its original strict subcritical bounding slab of width $a/4$.

Take the positive chamber and attach a small bulb of fluid in the neighboring material through one narrow passage. The alteration can be made inside any sufficiently small $B_r(P)$ and $J$-even. For details use smooth local Euclidean coordinates based on the wall normal at $P$, directed into the material. Let $s$ be the coordinate along that normal and $v\in\mathbb R^2$ tangent coordinates. Locally the material is $s>f_0(v)$, $f_0(0)=0,\nabla f_0(0)=0$. For a small scale $\delta$ first flatten the wall to $s=0$ on $|v|<5\delta$ by multiplying $f_0$ by a cutoff which restores it outside $|v|<6\delta$. The change is $O(\delta^2)$ in height and $O(\delta)$ in slope. Remove a bulb about $P_\delta=(s=5\delta,v=0)$ of radius $\delta$ from the material and join it to the flattened chamber through a cylinder $|v|<\delta/8$ along $s$ reaching into the bulb. Round both circular joins smoothly inside arbitrarily small neighborhoods, keeping the entire core $B_{0.8\delta}(P_\delta)$ fluid and the sphere of radius $2\delta$ about $P_\delta$ material except in the narrow passage $|v|<\delta/4$. This can be done in the meridian by a smooth interpolation at each transverse corner, for instance by using local defining coordinates for its two intersecting curves, rounding the coordinate quadrant there with a turn flat at the joins, and revolving. The changed wall is a smooth disk with a single neck, without a sealed void or an extra boundary component. Its normal from the room has negative $x$ component on an open portion of the lower part of the bulb. In fact, at the lower sphere away from the passage the normal from the fluid points approximately opposite the old normal. One can choose $P$ on the almost flat central patch of the construction, or choose a sufficiently narrow passage and a point of the lower hemisphere with strictly negative $x$ component by continuity from the old inward direction. Smooth small perturbations preserving the indicated clearances are allowed. The flat and spherical pieces of this description are on the **buried positive wall only**. They need not be kept.

This modification preserves all the required connectedness properties. Locally the new passage and bulb are joined to the original fluid. The surrounding material remains connected to the rest through the sides of the small coordinate box around the change, and its smooth boundary disk replaces one disk. This also follows directly by taking the meridian of the attached bulb, with positive annular space around the passage inside the material. The displaced region stays strictly inside the filled housing. Since reflection of the entire positive coordinate ball is in $Q_-$, the additional fluid and its reflected portion enlarge the same hidden component and preserve the original visible opening. The sign conditions and contours at both rims remain unchanged. The actual fields still have four independent real quadratures in the bounded component by the slab estimate, the two real walls and the plane at infinity. In this last statement, just as for the graph case, a common real solution has zero trace on the whole hidden boundary since each face is a wall of one of the two materials.

For **every** unit direction $e$ there is a line parallel to $e$ meeting material, then fluid, then material. Take the line through $P_\delta+\frac12\delta\,v_*$ where $v_*$ is a unit tangent-plane vector perpendicular to $e$. The line hits the fluid core. Its tangent-plane projection has distance at least $\delta/2$ from the axis, so both intersections with the sphere of radius $2\delta$ lie in the material. This also holds with fixed small relative perturbations. Hence the altered body is not representable by parallel intervals in any direction. These inequalities permit changing the small buried pieces with smooth non-rotational perturbations. No open exposed surface or the associated pressure needs to change for this test.

Choose the outer cutoff radius $R_1$ small enough that its ball avoids the observed wall and fits half the budget in (P2). Then choose $r_1\ll R_1$ so the other term fits. Finally take $10\delta<r_1$ and small enough for the wall construction. These choices are positive constants for the selected finite member. All reverse-facing points lie inside $B_{r_1}(P)$ since the unchanged real wall is a graph. Subsequent motions below will be made away from the bulb on still forward-facing pieces.

To retain the exact double level choose three small $J$-even real normal controls on untouched parts of the positive wall, supported away from $P$ and from the rim. At the starting member their three independent projection rows exist by the last part of §5 and (D2) of the double-bay proof. Indeed for a real basis of the double eigenspace the ratio of the two wall pressures cannot be constant on any open patch where the first pressure is nonzero. Otherwise a nonzero mode would have zero Cauchy data there. Three distinct ratios and small symmetric bumps give an invertible three-row differential. On a small parameter ball the controls preserve positive $n_x$ on those supports, and they leave $Q_-$ and $\beta$ fixed.

As $\delta\downarrow0$ the room differs from the starting one only in a shrinking ball. Every compact interior subset is eventually retained, and every compact subset outside the closure is eventually absent. The extended inverse Dirichlet Laplacians thus converge in operator norm by the proof of §3 of the double-bay addendum, using the Lipschitz starting room in place of its reference box. In particular for bounded right sides the zero-extended solutions are uniformly bounded in $H^1_0$ of a fixed box, every strong $L^2$ limit has zero exterior values and is identified on the limiting room by compact interior tests. The same argument with converging small control diffeomorphisms gives uniform convergence of the isolated projections throughout the control ball. Use the projected three-coordinate matrix (D1) centered at this finite member and this exact frequency. Its derivative at the unperturbed center is invertible as just proved. The same small-ball Brouwer argument gives, for all sufficiently small $\delta>0$, controls restoring the double level exactly. The controls tend to zero, so the gap to the other eigenvalues is at least half the positive gap at the finite starting member. Both modes remain $J$-even.

Choose one such $\delta>0$ and the corresponding controls. The fixed-point space of $C_+C_-$ has complex dimension exactly two by trace gluing, since the positive chamber still has a smooth real wall and the aperture rim and all its neighborhoods are unchanged. Its two-phase returns are physically inadmissible at the outer face by (P4), even after allowance for **all** nearby spectral modes within the stated frequency tolerance. The negative operator $T$ and target $\beta$ have been kept fixed through the entire positive-wall change. No shape-independent upper bound on the size of the hidden wave was assumed. This excludes an overhanging family but leaves reverse portions outside the covering and orientation assumptions open.

## 5. All reverse walls in a terminal layer, without a covering hypothesis

There is a more direct alternative when the reverse walls can fill an entire layer of finite thickness. Fix $s\ge0$, let $D_s=s+A_0$ and assume
\[
  Q\subset\{-A_0<x<s+d\},\qquad n_x\ge0
        \quad\text{on the true wall below }x=s .
\]
Above $s$ there is **no orientation, surface area, slope or number-of-sheets restriction**. Use the same cutoff $\pi_0$, now supported below $s$, with $\pi_0=1$ wherever $\Sigma$ below $s$ has negative $n_x$. Test (P1) with $b_s=(s-x)_+$. If
\[
     k d<\frac\pi2+\arctan\frac{2}{kD_s},                        \tag{P8}
\]
all actual returns are impossible whenever this tested pressure is strictly positive. The conclusion still has a full near-resonance version.

Write $Q_<=Q\cap\{x<s\}$, $Q_>=Q\cap\{x>s\}$ and $G_<=\|w_x\|_{L^2(Q_<)}$. The inward motion in (P7) now uses $l=(1-\pi_0)b_s$. This function is Lipschitz, sufficing for the map, its change of variables and the weak energy calculation. One can also approximate $b_s$ by smooth nonnegative functions supported below $s$, converging uniformly with uniformly bounded derivatives and derivative convergence almost everywhere. All lower endpoints of section intervals are still fixed, either by vanishing of $b_s$ or by the cutoff at a backward artificial face. With the same residual $r$ and $M=\|w\|_2$ one obtains
\[
 \begin{split}
  \int_\Sigma \pi_0 b_s n_x|q|^2
   &\le -2G_<^2-\int_{Q_>}(|\nabla w|^2-k^2|w|^2)
                   +(1+2\sqrt2 D_s k)\|r\|_2 M ,                 \tag{P9}
 \end{split}
\]
assuming $\|r\|_2\le k^2 M$. Indeed $\nabla b_s=-e_x$ only below the cut, so the volume multiplier integral is $-2G_<^2+\int_{Q_<}(|\nabla w|^2-k^2|w|^2)$. Replace that last integral by the full residual pairing minus the energy of the upper part. No trace of $w_x$ on the cut is required.

At $kd\le\pi/2$ the upper energy is nonnegative by the single-ended Dirichlet inequality along the $x$ fibers, using the zero extension at $s+d$ only. To prove the strict near-resonance form under (P8), choose $K>k$ so close to $k$ that $Kd<\pi$ and
\[
         c_1=2+D_s\min(0,K\cot(Kd))>0 .
\]
Such a choice exists by (P8). For the zero extension write $g=w|_{x=s}$. Then
\[
 \int_{Q_>}(|\nabla w|^2-k^2|w|^2)
   \ge (K^2-k^2)\|w\|_{L^2(Q_>)}^2+K\cot(Kd)\|g\|_2^2 .
\]
For each line subtract the interpolant $g(u)\sin(K(s+d-x))/\sin(Kd)$ above $s$. The remaining function has two zero endpoints and nonnegative energy at $K$ because $Kd<\pi$. The cross term vanishes by the equation for the interpolant, whose energy is the stated trace term. Also $\|g\|^2\le D_s G_<^2$ and $\|w\|_{L^2(Q_<)}^2\le D_s^2 G_<^2$ by integration from $-A_0$. Hence the first two terms of (P9) are at most $-c_2 M^2$ with
\[
              c_2=\min(c_1/D_s^2,K^2-k^2)>0.
\]
Take $\|r\|_2/M\le\min(k^2,c_2/(2(1+2\sqrt2 D_s k)))$ for a nonzero field. This gives the analogue of (P3) with $-c_2/2$ in place of $-\alpha^2$ and thus (P4) with the new weight and $D_s$.

For the physical bay of [rooms-bay.md](rooms-bay.md) one can require this strict pressure sign at $s=0$ in **the same choice** of $\varepsilon,t$ and spectral tuning. Indeed use $\pi_0(-x)$ in the compact volume integral of (B10). The support of $\pi_0$ lies strictly below zero. The limiting boundary integral of the ground mode is multiplied by $a>0$ on its left face and the remaining cutoff contribution still vanishes. Thus (B10) and (B12) keep both signs strictly positive on the same sufficiently accurate finite members. The buried tuning does not change them. The selected double room level in the double-bay proof is at $k=k_\varepsilon<\sqrt{3/2}\,\pi/a$. The positive hidden wall in the initial experiment stays below $a/8$ for accurate fits. Even allowing **every** positive chamber filling with height $d\le\pi/(2k_\varepsilon)$ and the same lower and exposed geometry, including arbitrary reverse faces, the separation still holds. All the hidden branches and the exact middle-chamber multiplicity in the finite bulb example are retained.

For a useful direct lower-side test take $s=0$. If $Ta=\beta$ were attainable by a negative solution $w_-$ alone, with trace $g_I$ and same-direction derivative $h_I$ on $I$, then the sign at $s=0$ already forces
\[
 \operatorname{Re}\int_I h_I\overline{g_I}
      \ge \int_\Sigma \pi_0(-x)n_x|\beta|^2 + 2\|\partial_x w_-\|_2^2>0 .
\]
Indeed the motion used for (P9) now on $Q_-$ fixes $I$ pointwise since $b_0(0)=0$. The transported difference is in $H^1_0(Q_-)$ and the same variation proof applies, with the whole lower energy replaced by its Green pairing at $I$. One can first take smooth cutoffs of $b_0$ vanishing near $I$ and then pass by dominated convergence. A positive-chamber realization would have to pay the **opposite** signed aperture energy. This is the part of the pressure inequality available without already assuming a return.

There is also a replacement for (P8) without any small depth. Assume for almost every $x>s$ a transverse inequality
\[
 \int_{\{u:(x,u)\in Q\}} |\nabla_u w|^2
       \ge \nu\int_{\{u:(x,u)\in Q\}} |w|^2
\]
for the zero-extended slices, with $\nu\ge0$. It suffices that the sections be contained in open sets of first transverse Dirichlet level at least $\nu$, using the inequality first on compactly supported smooth approximations, then integrating in $x$. Their locations and shapes may vary with $x$. When $\nu<k^2$, apply the proof of (P8) to the upper energy with effective frequency $\sqrt{k^2-\nu}$ in place of $k$. In (P9) the residual coefficient still uses the original $k$. When $\nu\ge k^2$, the upper energy dominates the vertical derivative squared, hence at least $(\pi/(2d))^2\|w\|_{L^2(Q_>)}^2$ by the single-ended inequality for **every finite** $d$. Thus the same conclusion holds without any restriction on the number of wavelengths of vertical depth.

For example, in the finite double-bay family one may use $s=0$ and allow every positive-room section to fit in a translated planar square of side $a$, even with varying center, no orientation restriction and any height within the fixed housing. The inequality holds with $\nu=2\pi^2/a^2>k_\varepsilon^2$. The aperture, with initial radius $d_{\rm disk}\le a/4$ and sufficiently accurate fitting, fits strictly inside such a square. This includes the entire class of legal reshapes staying over that narrow aperture, subject only to preserving the same lower and outer geometry. The argument applies even to upper cross sections with many components.

For larger depths one can read (P9) as a constraint on the complete upper room. For example at $s=0$, if the tested real $2\times2$ pressure matrix for the two phases has an $r_+$-dimensional strictly positive subspace, a match needs at least $r_+$ directions of strict negativity for the real form
\[
 v\longmapsto \int_{Q_+}(|\nabla v|^2-k^2|v|^2)
                              +\frac2{A_0}\int_I |v|^2
\]
with zero trace on the wall away from $I$. Indeed the corresponding real combinations of the actual room field have strictly positive left side of (P9) and residual zero. The trace bound from below shows the displayed form is strictly negative on their restrictions, which must therefore be independent. This argument includes all physical quadratures and does not assume simplicity of any chamber spectrum. A negative upper direction alone does not prove that the aperture data can be returned.

## 6. Even a resonant upper chamber with an overhang can fail this physical test

Here is a separate use of (P8). One can put a full $J$-even double Dirichlet level in the **positive chamber itself** and still violate the physical test. The symmetric hidden chamber then also has a double level there. This is a different family from §4, where the double level is in the assembled room $Q$. We do not combine their two spectral conclusions.

First construct the positive chamber in its own units. Take the box
\[
       (0,1)\times(-\rho/2,\rho/2)\times(-1/2,1/2),
       \qquad \rho=9/10,\quad \lambda_b=\pi^2(5+\rho^{-2}).
\]
Its Dirichlet level $\lambda_b$ has exactly the modes $211,112$ and both are even in $y$. The symmetric doubled box over the aperture has $x$ length two. Its Dirichlet levels are $\pi^2(n_x^2/4+\rho^{-2}n_y^2+n_z^2)$. The same $\lambda_b$ there has just the modes $411,212$ in the order $x,y,z$, both odd in $x$. Indeed $n_y=1$ gives $n_x^2/4+n_z^2=5$. For $n_y=2$, the only possible $n_z=1$ would give $n_x^2/4=4-3\rho^{-2}$, which is not a quarter-square. Larger $n_y$ are impossible.

Approximate the base by smooth rounded rectangles symmetric in $y$ converging from inside. Use a smooth positive roof which is one off a shrinking collar and is the inward distance to the rounded edge in a still smaller smooth tubular collar. Connect the two values by a smooth convex cutoff, remaining at most one. The aperture is the whole open base at $x=0$. Attach the bulb of §4 at the center of the flat roof with scale tending to zero, contained in the vertical projection of the open base. All the reverse-facing points are now above $s_b=0.95$, and the height remains below $1.05$.

To keep precisely the level $\lambda_b$, take the three top controls as in (S4) of [rooms-seed.md](rooms-seed.md), rescaling to the present unit box. They can be placed away from the center, for instance on small disks about $y=0$ and three distinct nonzero values of $z$ in $(-1/2,1/2)$ with different $\sin(\pi z)$. The two top derivatives have ratio a nonzero multiple of that sine. Their three pressure products therefore yield the invertible matrix differential as in (D2) of the double-bay proof. Both the positive chambers and their symmetric doubles have interior compact inclusion and exterior compact exclusion in the respective box limits, also under converging control diffeomorphisms. The zero-extension inverse convergence and the same projection argument (D1)–(D2) give controls tending to zero which put the full positive-chamber cluster at $\lambda_b$, exactly, with no other levels there. The controls are graphs on their supports away from the bulb. The height and reverse-face bounds persist. Reflect each of the two positive Dirichlet modes oddly across the aperture. They extend to two independent weak Dirichlet modes of the symmetric double, by the zero traces on the aperture and the matching derivatives across its interior. The limiting doubled-box gap and norm convergence exclude any further modes at this level for sufficiently accurate finite choices. This gives the claimed double level of the hidden chamber with only odd parity.

Now take the finite visible housing and physical pressure of the bay proof at an $a$ small enough to fit this insertion. In choosing $\varepsilon$ and $t$ require the two strict signs described after (P9). Scale the entire new positive construction by
\[
                   b_*=\sqrt{\lambda_b}/k_\varepsilon
\]
and center its planar base at $u=(0,-7)$. Since $k_\varepsilon\to\sqrt{3/2}\,\pi/a$ for fixed $a$ as $\varepsilon\downarrow0$, the scaled shape can be held in a small fixed neighborhood, with its roof far below the back bound. Take the original tiny hidden disk inside this replacement neighborhood. Replace the old inner contour and positive wall there by the new aperture and scaled chamber. In the adjacent annulus extend its inward-distance graph smoothly across the rim by signed distance, then interpolate between strictly negative functions to rejoin the old buried graph away from the neighborhood. All changes can be made in the interior of the planar overlap region enclosed by the unchanged outer contour. The other material follows by reflection. For each point in the new positive chamber its reflection is in the clear negative fluid of the first material. Indeed all projections of the chamber lie inside the new aperture, over which the first material stays strictly in the positive half. Conversely the positive common fluid inside the housing consists precisely of this chamber. Thus the hidden common component is exactly the symmetric doubled chamber. Neither the exterior of the filled obstacle nor its physical pressure is changed. The operator $T$ is determined afresh by this negative room. The same connectedness and single-wall properties as in §4 hold because the bulb is attached through one opening and the new roof joins by a smooth graph.

Take $s=0.95 b_*$ and $d=0.10 b_*$. Then $k_\varepsilon d=0.10\sqrt{\lambda_b}<\pi/2$. The quantity in (P1) for $b_s$ is strictly positive, being the sum of the positive moment for $(-x)_+$ and $s$ times (B2). Thus (P4) excludes a whole neighborhood in pressure for all near-resonant assembled room modes on this actual geometry. In fact the exclusion holds throughout all alterations above $s$ obeying the same depth bound and preserving the other hypotheses, even if they destroy the tuned levels.

For completeness the positive modes have $L^2$ normal derivatives even at the aperture rim. Here is a direct bound. Near each rim point both smooth faces have normals with a common strictly positive projection onto a fixed unit vector $e$. Take a nonnegative smooth cutoff $\eta$ in this neighborhood equal to one on a smaller neighborhood. For any smooth $0\le\psi\le\eta$ supported away from the rim the inward test with velocity $-(\eta-\psi)e$ is admissible, by the same fiber argument as for (P7) along $e$. It gives $\int_{\partial Q_+}\psi (e\cdot n)|\partial_n w|^2\le \int_{Q_+} J_e\cdot\nabla\eta$ for this exact eigenstate, where $J_e$ is the stress vector with $x$ replaced by the $e$ direction. Indeed the tested derivative with $\eta-\psi$ is nonnegative and the $\psi$ term is integrated on smooth faces. Exhaust those faces, and use a finite cover to get the asserted bound. The resulting face traces give the weak conormal on the whole boundary by cutting out the rim in smooth Green tests with logarithmic cutoffs, as in the edge-density argument of §6 of [rooms-bay.md](rooms-bay.md). The cutoff gradients tend to zero in $L^2$ and the lost boundary integrals tend to zero by the established bound.

The isolated positive-chamber modes supply a two-dimensional complex fixed space of $C_+$ at this frequency. Use their outward derivatives as inputs on $I$, with zero trace there. Conversely a fixed input gives a Dirichlet mode and its normal trace determines it by Cauchy uniqueness. This statement does not give a fixed point of $C_+ C_-$. The two actual physical branches in the hidden component are distinct. Equality there would give an even field with Dirichlet data on all faces of the hidden chamber, whereas its complete eigenspace at the level is odd. Vanishing on the open chamber would contradict the true incident plane and continuation to infinity. No independence of all four real restrictions is inferred from that parity test in this resonant hidden chamber.
