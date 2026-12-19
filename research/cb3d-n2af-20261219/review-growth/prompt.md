Run_id: 20261219T045942Z_11e5cd1c4074. Statement: Under the single-body hypotheses of Lemma 1 and its stated frozen R2467 estimates, all but at most $4(N-1)$ heights in $(a,b)$ have a neighborhood on which
\[
                    |U_*(\rho,z)|\le C(1+\log(1/\rho))
\]
for sufficiently small positive $\rho$, with N as in Lemma 2. The constant and neighborhood can depend on the height. No sign, crossing, spectral or matching hypothesis is required. This is a bound on the limiting field, with no assertion on the innermost moving tubes.. Proof:
# Lemma 1. Bounded-cost access to first large values

## statement
Scale to $k=1$. Let $D_n$ be smooth connected bounded open sound-soft solids in one fixed ball, with compact connected smooth embedded one-sided complete walls, connected own exteriors and rotational invariance around the z-axis. Use their true Dirichlet totals $U_n$ for $e^{iz}$ with Sommerfeld outgoing corrections. In an open cylinder $0\le\rho<r_0,\ a<z<b$ assume $\bar D_n$ lies in $\{\rho\le\epsilon_n\}$ with $\epsilon_n\to0$ (only the portion in the cylinder is constrained). Assume smooth local convergence to $U_*$ on the punctured cylinder. Fix a ball of radius S containing the cylinder closure and the housing strictly inside it. Use from frozen R2467 the uniform outer sphere bound and the reverse disk inequality (5) in its proof, for order zero. Precisely, for each real or imaginary part V on a free meridian disk of radius b' within the ball,
\[
 \sup_{D_{b'/2}}|V|\le C\big(\sup_{D_{b'/4}}|V|+\sup_{|x|=S}|V|\big),   \tag{G1}
\]
with C independent of the disk and body.

Fix a positive transverse radial function h smooth off the axis, $h\ge c_h>0$, $0\le Lh\le C_h$, $L=\Delta_3+1$, $Lh=0$ near the axis,
$h=\log(1/\rho)+O(1)$, $\rho h'\to-1$. Such h is obtained by reduction of order from the regular $J_0$ near zero and smooth convex flattening to a positive constant. Fix $I\Subset(a,b)$ a closed interval and finitely many disjoint closed subintervals inside its interior with positive mutual and endpoint margins. Suppose $|U_*|/h$ is unbounded arbitrarily near the axis in each subinterval. Put $Q=(0,r)\times I^\circ$, $S_r=\{r\}\times I$, $A_0=\rho h^2$.

For every sufficiently small fixed r, take T sufficiently large depending on r. For all sufficiently late n there are simple polygonal paths from $S_r$ to points with $|U_n|/h=3T$ in $Q\cap G_{D_n}$, one from a height in each subinterval. Except at the initial point each lies in that free rectangle. They start horizontally to the left, are disjoint, and stay within $r/8$ in height of their individual starts. On each such path
\[
 \frac{|U_n|}{h}\le3T,\qquad
 \int_{\rm path} A_0|\nabla(U_n/h)|\,dl\le C_1 T ,                     \tag{G2}
\]
where the planar gradient may be bounded using the sum of the two real gradient norms. $C_1$ is independent of r, T and n. We may require also
\[
 \sup_{S_r}|U_n|/h<T,\quad
 \int_I A_0|\partial_\rho(U_n/h)|(r,z)dz\le T,\quad
 T c_h>\sup_{|x|=S}|U_n| .                                          \tag{G3}
\]

## proof
Choose r so small that the expanded disks below stay within the cylinder and S, and the height tubes are disjoint with positive margins. Local convergence at fixed r, including on $r/2\le\rho\le 2r$ over I and a small height margin, and the outer bound allow (G3), $T\ge1$, and $|U_n|/h<T$ on that annulus. Choose in each subinterval one fixed punctured point $(s_*,z_*)$ with $s_*<r/4$ and $|U_*|/h>4T$. Only now take n large so the quotient exceeds $3T$ at each of these points and $\epsilon_n<\min s_*/4$. Nothing is inferred about convergence on a radius moving with n.

For each start $(r,z_*)$ decrease s from r toward $s_*$. Monitor the maximum of $|U_n|/h$ over the closed meridian disk of radius $s/8$ centered at $(s,z_*)$. It varies continuously. At the first hit of $3T$, say at $s=\sigma<r/2$, join the current center to a maximizing point by a straight segment. Include the preceding horizontal path of centers. If the maximum is at the center no extra segment is needed. A nontrivial final segment cannot overlap the preceding horizontal path since earlier centers had strictly smaller values. The path has the asserted geometry and value control, since the whole last disk has the bound.

For every used center, including the last, the larger disk of radius $s/2$ is free by the choice of n. On the disk of radius $s/8$ both real components are bounded by $C T h(s)$ by radial comparability. Apply (G1) with $b'=s/2$ to get the same type of bound on the disk of radius $s/4$. This is **one** application per center, with no multiplication of constants down the chain. The corresponding three-dimensional balls of radius comparable to s around the smaller disk are free with this bound by axial symmetry. The scaled interior gradient estimate gives $|\nabla U_n|\le C T h(s)/s$ there. Since $|\rho h'|$ is bounded near zero,
$A_0|\nabla(U_n/h)|\le C T h(s)^2$ on the small disk. Integrate on the centers and the last segment. The cost is at most
\[
 C T\left(\int_0^r h(s)^2 ds+\sigma h(\sigma)^2\right),
\]
bounded by $C_1 T$ uniformly. In particular no exponent from iterating (G1) is used.

# Lemma 2. Multiple contacts at a common level

## statement
Keep the fixed ball and h, writing
\[
 V_S=4\pi S^3/3,\quad d_0=(1+2C_h/c_h)^{-3/2},\quad
 H=\max(1,\lfloor V_S/d_0\rfloor),\quad m=\lfloor8V_S\rfloor+4,\quad
 N=H(m-1)+1.
\]
Take one of the bodies and choose $v=\Re(cU_n)$ with $c\in\{1,-1,i,-i\}$, $w=v/h$. Assume (G3). Suppose N of the paths described in Lemma 1 have $w\le-2T$ at their terminal points, have disjoint height tubes of radius $r/8$ about starts of fixed separation at least $\Delta$ from one another and the endpoints of I, and $r<\Delta$. Then
\[
 (\Delta/2)^2\le
 C_2 |I|\int_0^r\frac{d\rho}{\rho h^2} ,                              \tag{G4}
\]
where $C_2$ depends only on h, S and $C_1$. This applies even if paths repeatedly enter and leave a given sign or level.

## proof
In the free positive-radius meridian,
$\operatorname{div}(A_0\nabla w)=-\rho v Lh$.
Coarea by exhaustion and Sard give a regular level $-t$, $T<t<4T/3$, with
\[
 \int_{Q\cap G_{D_n}\cap\{w=-t\}}\frac{dl}{A_0|\nabla w|}
               \le\frac{4|I|}{T}\int_0^r A_0^{-1}d\rho .
\]
Choose it also transverse to every open straight path piece and different from vertex values, by the one-dimensional Sard theorem. The compact paths then have only finitely many contacts. The level is chosen regular on the whole open meridian fluid off the axis, not only in Q.

Every component of $\{w<-t\}$ in that fluid inside radius S containing an endpoint stays away from the axis, wall and sphere by individual boundedness, the zero trace and (G3). Its rotational volume is at least $d_0$. Indeed $Y=-v-th$ in that rotation has zero boundary values and supremum $K\ge 2T c_h/3$ and $t/K\le 2/c_h$. The equation $-\Delta_3Y=Y+t Lh$ and Newton comparison give
$K\le (K+t C_h)V^{2/3}$ for volume V, proving the count. Here the supremum of the Newton potential of a set of volume V is at most $V^{2/3}$, by splitting the kernel $1/(4\pi|x|)$ at $V^{1/3}$. This argument works on arbitrary bounded open components by continuity and the maximum principle.

Select m paths ending in the same such component O. On each path keep the prefix up to its **first** contact with $\bar O$. The contact is an entry into O, because it is transverse at a regular level, with the adjacent negative side locally belonging to O. These prefixes are disjoint and their interiors avoid O. They may cross the same level elsewhere on the boundaries of other components. Join the contacts by an embedded tree, except for those leaves lying entirely in O, with a small initial continuation along each path into O. To construct it take short disjoint continuations and connect their inner endpoints by polygonal paths in O. After subdivision at intersections and trimming cycles and redundant leaves, a finite tree remains, retaining a short initial part at each leaf since no other connecting path hits the leaf. One may choose the polygonal paths in general position to avoid overlaps. No tree edge meets $S_r$, where $|w|<T$, or the interiors of the prefixes. Attaching the prefixes makes a tree with leaves at the ordered starts.

For each consecutive pair take their tree path and the vertical interval between their starts, making a Jordan curve. Choose its side on the sphere with infinity added locally left of the vertical interval. Every other start lies on the other side, as a small detour to the right of the segment connects it to the right side without hitting the curve. Here compactness away from the starts and the initial leftward segments justify the detour even if the tree goes around the ends of $S_r$. No extra branch can enter the selected side, since it would have to end at another start there or form a cycle. No other interval lies there. Thus these are distinct faces of the embedded graph, with disjoint interiors. Drop at most one unbounded face. Bounded faces are contained in the positive-radius half-disk by convexity. The connected meridian projection of the closed material misses the graph by rotational invariance, so discard at most one more face. At least $m-3>8V_S$ faces remain, with disjoint rotational volumes. Some G has rotational volume $V<1/8$ and closure compactly inside the positive-radius fluid.

On its boundary $w\le3T$ by (G2), (G3) and the negative tree. The supremum K of $(v-3Th)_+$ satisfies $K\le (K+3T C_h)V^{2/3}$ by the same Newton comparison on the positivity set. Hence $v_+\le 3T(h+C_h)$. Integrate the divergence identity over $G\cap\{w>-t\}$. The level flux out is negative. The two prefixes cost at most $2C_1T$ in absolute value by (G2), and the vertical interval costs at most T by (G3). No other tree piece is above the level. Using $Lh\ge0$ gives
\[
 \int_{G\cap\{w=-t\}} A_0|\nabla w|\,dl
 \le T(1+2C_1+3B),\qquad B=\iint_{\rho^2+z^2<S^2,\ \rho>0}\rho(h+C_h)Lh\,d\rho dz<\infty .
\]
The integration uses a compact regular level with finitely many transverse boundary contacts and piecewise smooth boundary.

Each of the two prefixes contributes an **odd** number of contacts, including its last, because it starts above the level and continues across the last contact below it along the retained edge. No other boundary piece contributes contacts. The compact one-dimensional regular level in the closed face pairs boundary contacts by arcs. An odd count on each side forces at least one arc joining distinct prefixes. Both endpoint heights lie within $r/8$ of their respective starts. The arc avoids the axis and cannot exit Q on the right. It must have length at least $\Delta/2$ inside Q, whether it stays or leaves by a horizontal edge. Cauchy-Schwarz with the coarea and flux bounds proves (G4) with $C_2=4(1+2C_1+3B)$.

# Theorem. Logarithmic control off a finite set of heights

## statement
Under the single-body hypotheses of Lemma 1 and its stated frozen R2467 estimates, all but at most $4(N-1)$ heights in $(a,b)$ have a neighborhood on which
\[
                    |U_*(\rho,z)|\le C(1+\log(1/\rho))
\]
for sufficiently small positive $\rho$, with N as in Lemma 2. The constant and neighborhood can depend on the height. No sign, crossing, spectral or matching hypothesis is required. This is a bound on the limiting field, with no assertion on the innermost moving tubes.

## proof
If there are $4(N-1)+1$ bad heights choose disjoint compact windows about these heights with positive margins inside one compact interval I in the open interval. Badness gives the unbounded quotient required in Lemma 1 in every such window, arbitrarily near the axis, by comparability of h to $1+\log(1/\rho)$. Fix the positive separation $\Delta$ given by the windows and endpoints. For arbitrarily small fixed r apply Lemma 1 in all the windows, choosing T after r and n last. At each endpoint where the complex quotient has modulus $3T$, one of four fixed projections is at most $-3T/\sqrt2<-2T$. At least N paths have the same choice. Lemma 2 applies, contradicting (G4) as $r$ decreases since $\int_0^r A_0^{-1}=O(1/\log(1/r))$. This proves the claim.


Use AGENTS.md to verify the above proof for the statement.