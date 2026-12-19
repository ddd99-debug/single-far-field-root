Run_id: 20261219T025026Z_4871e8ab3a30. Statement: Under the geometric and standing-wave hypotheses of Lemma 1 suppose the scattered germ of the physical sound-soft problem on $B$ for the sole plane $e^{ikz}$ has a single-valued Helmholtz continuation outside $\bar A$. In particular this is necessary in the matched, calibrated real rank-one setting when the prescribed plane produces that standing projection. For every band in Lemma 1, one projected crossing as in Lemma 3 is required in $L_{\bar A}$. The real-radius footprint (2) must meet its boundary, with the stronger continuum test of Lemma 4 when a strictly interior carrier is available. Lemma 5 gives violations by legal geometries with standing-wave zero walls.

If the family of compact carriers of zero two-dimensional Hausdorff measure for that scattered germ is nonempty, **all** of them contain the same nondegenerate closed axis interval, contained in $\bar A$, with length at least the positive number $\delta_*$ from any one fixed band. In particular this applies to area-zero compact supports of distributional sources of the actual outgoing far field. No existence of such a carrier, or general decision of the matching problem, is asserted.. Proof:
# Lemma 1. A band of simple standing-wave zeros

## statement

Fix $k>0$ and take cylindrical coordinates with vertical direction of incidence, so the prescribed plane is $p=e^{ikz}$. Let $A,B$ be bounded connected nonempty open materials, invariant under rotations about this axis, with smooth compact connected embedded one-sided full boundaries, connected individual exteriors and $\bar A\subset B$. Put $R_D=\max_{\bar D}\rho$ for $D=A,B$. Let
\[
 W(\rho,z)=\frac{\alpha e^{ikz}+\bar\alpha e^{-ikz}}2
 -\int_{-1}^1 H(\mu)J_0(k\rho\sqrt{1-\mu^2})e^{ik\mu z}\,d\mu,
 \qquad |\alpha|=1,\quad H(-\mu)=\overline{H(\mu)}
\]
for a continuous density $H$, with $J_0(v)$ the circular mean of $\exp(iv\cos\varphi)$. Assume $W$ vanishes on the complete wall of $B$. These conditions alone suffice for this lemma.

Near any chosen maximum-radius wall point $(R_B,z_B)$ there are embedded closed rectangular bands on the complex zero set of $W$, with $W_z\ne0$ and $\Re\rho>R_A$. More precisely each band is an embedded copy of the square, with the left side on the real wall arc near that point, the right side on a real simple root graph continuing for all larger radii with bounded real height. The band is contained in a holomorphic simple graph on a neighborhood of its projected rectangle in the complex $\rho$ plane. Neither $a=\rho+iz$ nor $b=\rho-iz$ is constant on that graph. Bands can be chosen with central paths tending in the base to the real radius interval $[R_B,R_*]$ for one sufficiently large $R_*$, with strictly increasing real parts along these paths. The lifted heights stay in a fixed compact rectangle. Along any sequence on these central paths tending in radius to $R_B$ the heights tend to $z_B$.

## proof

We give details of the standing-wave rectangle construction (frozen review-source, Lemma 1) including the choice of a band. The function is entire in the two variables, real on the real plane and there the restriction of an entire three-dimensional Helmholtz wave by angular averaging. For real radius and $z=x+iy$ the sinusoid has modulus at least $\sinh(k|y|)$, while the integral has modulus at most $2\|H\|_\infty\sinh(k|y|)/(k|y|)$ for $y\ne0$. No real-radius fiber vanishes identically. At the maximum the smooth wall is locally a graph of radius over height. Its radius cannot be constant on a subarc by the fiber assertion. There are arbitrarily near subarcs with nonzero slope and $R_A<\rho<R_B$. On each, $W_z$ cannot vanish identically since the gradient is normal there and an open patch with zero Cauchy data forces vanishing by the Helmholtz equation, zero extension across that patch and analyticity. Take smaller arcs on which $W_z\ne0$. These are real simple height graphs and are analytic by the implicit function theorem.

Take horizontal cuts at $\pm M$ in imaginary height beyond the preceding bound on all zeros. In this strip the correction decays uniformly in $x$ as the real radius tends to infinity by dominated convergence and $J_0(v)\to0$ on the positive real ray (Riemann–Lebesgue after the cosine substitution). For bounded real radii the amplitudes in the Fourier integral in $x$ form a relatively compact set in $L^1[-1,1]$ by continuity in radius and imaginary height on compact sets. Thus the correction also tends uniformly to zero as $|x|\to\infty$ there. Choose two distant vertical cuts, with the relevant heights between them, at real extrema of the sinusoid where its modulus is at least one all along the cuts. This gives a fixed height rectangle whose boundary is free of roots for all real radii $>R_A$.

In the open complex base of radii with $\Re\rho>R_A$ where that boundary is root free take the component containing the real ray. The roots inside are counted by one monic polynomial with holomorphic coefficients. Indeed the count is constant, and integration of $z^j W_z/W$ around the boundary divided by $2\pi i$ gives the power sums, so Newton's identities apply. At large real radius every root in the rectangle is simple and real by Rouché on the rectangle and on disjoint small conjugation-invariant disks about its sinusoid zeros, using reality. Choose $R_*>R_B$ sufficiently far in that range. The polynomial discriminant thus vanishes only on a discrete set.

Choose a starting real graph point $(r,z_r)$ off that set, tending to $(R_B,z_B)$ through the indicated arcs. With $c=(R_*+r)/2,\ d=(R_*-r)/2$ take
\[
       \rho=c-(d+t)\cos(\pi s)+i\epsilon(d+t)\sin(\pi s),
       \qquad 0\le s\le1,\quad -\delta\le t\le\delta .
\]
For small positive $\epsilon,\delta$ with $\delta<d$ this is an embedded rectangle, and one can take a slightly larger open rectangle in the parameters, still embedded. There are only finitely many discriminant zeros in a fixed compact base neighborhood of the real interval under consideration. Choose the two short real sides in the chosen regular arcs avoiding the discriminant, and choose $\epsilon$ so small that the interior avoids all nonreal discriminant zeros. The whole rectangle then has a simply connected open thickening in the allowed base, also avoiding the discriminant. The simple roots give a finite covering there by local analytic graphs, hence a unique graph through $(r,z_r)$ on this thickening. Both sides at $s=0,1$ are on the stated real arcs, by real simplicity and continuation. The right arc continues along the real tail in the chosen height rectangle. On either real side $\Re a=\Re b=\rho$ varies, proving nonconstancy. Critical points of these maps need not be removed.

Take $\epsilon,\delta\downarrow0$ with the choices of $r\to R_B$. On the central paths $t=0$ the real part increases strictly. If the radius at some selected points tends to $R_B$, the whole initial pieces up to those points have radii tending uniformly to $R_B$. Any sufficiently small height disk about $z_B$ with no root on its boundary at $R_B$ retains this property for nearby complex radii. Those initial lifts stay in the disk by continuity, proving the final assertion.

# Lemma 2. Continuation through the ring complement

## statement

Suppose in addition there is a physical scattered germ $s$ at infinity for the sole plane $p$ on the sound-soft wall of $B$, with Sommerfeld radiation condition. Call a compact set a carrier if this germ has a single-valued Helmholtz continuation on its complement. Let $K\subset\bar A$ be any rotationally invariant carrier. Write
\[
 L_K=\{\pm u+ih:(u,0,h)\in K,\ u\ge0\}.
\]
Every path through a band of Lemma 1 from its left side to its right side meets
\[
                a^{-1}(L_K)\ \cup\ b^{-1}(\overline{L_K}),             \tag{1}
\]
where the bar on a complex set denotes conjugation.

## proof

Suppose a path avoids (1). We use the two periods of R1747, Appendix T §1 and the separate source markings in N-punctures §1, deriving the needed transport and estimates here. A compact path is meant, parametrized on $[0,1]$. For a source circle of radius $u$ and height $h$ the endpoint squared distances are
\[
 A'=(a-u-ih)(b-u+ih),\qquad B'=(a+u-ih)(b+u+ih),\qquad B'-A'=4\rho u .
\]
Their product stays away from zero on the path uniformly for circles in $K$. The same holds on the closure of a sufficiently small bounded rotationally invariant neighborhood $N$ of $K$, taken also so that all its source radii are strictly below the minimum of $\Re\rho$ on the path. The case of empty $K$ is impossible since an entire outgoing scattered wave is zero, whereas $p$ has no real zeros.

Average the continued field over axial rotations if needed. It agrees with the physical scattered wave in the exterior of $B$ by rotational invariance, exterior uniqueness and analytic continuation. Multiply by a smooth invariant cutoff vanishing near $K$ and equal to one outside a compact subset of $N$, extending by zero near $K$. Denote the resulting smooth field by $w$. Then $q=-(\Delta+k^2)w$ is a smooth compactly supported axial density in $N$. By uniqueness for entire outgoing solutions $w=\Phi^+*q$ with $\Phi^+=e^{ik|x|}/(4\pi|x|)$. The cutoff is chosen only after fixing the path. Near its left endpoint on the real wall we have $p+w=0$ along the wall, by continuity from the exterior. The wall here is part of the chosen real root graph. Hence the same zero identity holds holomorphically as a germ along that graph.

In meridian coordinates the integral for $w$ uses measure $2\pi u q(u,h)\,du\,dh/(4\pi)$ times the circular mean of $\exp(ik\sqrt Q)/\sqrt Q$, where
\[
 Q=(1-v_0)A'+v_0 B',\qquad v_0=(1-\cos\varphi)/2 .
\]
The sine quotient is entire in $Q$. For source radii bounded below by $u_0>0$, the three finite branch points $0,A',B'$ stay uniformly distinct. At a real start $0<A'<B'$. The physical cosine mean $C$ and a companion period $D$ have the formulas
\[
 C=\frac1\pi\int_{A'}^{B'}\frac{\cos(k\sqrt v)}{\sqrt{v(v-A')(B'-v)}}\,dv,
 \qquad
 D=\frac{2}{\pi i}\int_0^{\sqrt{A'}}\frac{\cos(kt)}{\sqrt{(A'-t^2)(B'-t^2)}}\,dt .
\]
The first formula follows by the angular change of variable to $Q$. Both are half closed-cycle periods with common normalization on the double cover of the sphere branched at $0,A',B',\infty$. Indeed double the arcs $[A',B']$ and $[0,A']$ by returning on the opposite sheet, taking $v=t^2$ in the second. Signs may be set by orientation. The differential with numerator $\cos(k\sqrt v)$ is regular at the finite branch points in square-root coordinates and holomorphic away from the single point over infinity. This double cover is a torus by the branch count (Euler characteristic $2\cdot2-4=0$). The two doubled arcs have intersection $\pm1$ as they meet only over $A'$ and are transverse in the local square-root coordinate. Thus they generate integral first homology, also after deletion of the one point over infinity. In fact deleting a disk from a torus leaves two generators and the boundary of that disk is homologous to zero. The integrals are therefore determined by these two periods on each real endpoint fiber.

For clarity, transport along the path can be done by moving the finite branch points in disjoint small disks, leaving infinity fixed. Local homeomorphisms inside the disks moving their centers can be made by small translations tapered to zero near the boundary. The resulting identifications lift to the double cover by preserving the sheet of a chosen regular base point continuously, since a loop changes sheets exactly by parity of its total winding around the finite branch points. Cycles can be represented away from the branch points, with projected contours then kept fixed on small parameter neighborhoods. The continuing square root on each such contour gives holomorphic periods in the target and continuous dependence on the real source. These local constructions transport the same homology classes on overlaps, by continuous deformation. For each fixed source a finite sequence of these neighborhoods covers the path in order, also valid for a neighborhood of that source after shrinking. Compactness of the source family $u\ge u_0$ gives a finite cover, and the path subdivisions may be refined in common. This gives local uniform bounds and continuation under the source integral, for instance by splitting the source family into finitely many measurable pieces subordinate to smaller neighborhoods with compact closure in the charts. At the right real endpoint each transported cosine cycle has coefficients $m,n\in\mathbb Z$ in the real segment basis. They are locally constant in source parameters by the transport just described, hence uniformly bounded on the compact family. No connectedness of that family or common marking is required. Along the real terminal graph $0<A'<B'$ persists and the real segment basis transports continuously, keeping those same coefficients.

There $A',B'\asymp\rho^2$ uniformly as $\rho\to\infty$ because the height stays bounded. The physical cosine mean and sine quotient mean are $O(1/\rho)$. With $t=\sqrt{A'}\sin\theta$, the absolute value of the other period is bounded by
\[
 \frac2\pi\int_0^{\pi/2}\frac{d\theta}{\sqrt{4\rho u+A'\cos^2\theta}}
      =O_{u_0}((1+\log\rho)/\rho)
\]
by the linear lower bound on $\cos\theta$ in $\pi/2-\theta$. This decays uniformly even for the transported periods.

For all sufficiently small $u$ in the source family one can instead keep every real angle. Indeed $|Q-A'|\le 4|\rho|u$ and $|A'|$ has a positive lower bound along the compact path. Choose $u_0$ so this works for $u\le u_0$. Continue each square root by multiplying the previous one by the root near one of the ratio of successive squared distances on sufficiently small charts, starting with the positive real root. A uniform finite subdivision is available by compactness, giving the same holomorphic integration justification. On the real tail the resulting roots are real with either sign and the integrands are uniformly $O(1/\rho)$. This argument does not assume that every individual angular square root avoids zero for the larger circles.

Thus $w$ continues along the path and then along each finite part of the real terminal graph. Its continued values tend to zero there. The identity $p+w=0$ must persist by holomorphic uniqueness along the graph, impossible because $|p|=1$ on the real tail.

# Lemma 3. A single crossing family and quantitative width

## statement

Under Lemma 2, in each of the bands one of the two closed sets in (1) contains a compact connected set joining the two long sides. On the parameter square let
\[
 \delta_*=\min_{C}\ \min\{\operatorname{diam}a(C),\operatorname{diam}b(C)\},
\]
where $C$ ranges over nonempty compact connected sets meeting both long sides, and $a,b$ denote the maps on the lifted band. Then $\delta_*>0$ depends only on that band of $W$. Thus $L_K$ contains the image of such a crossing by $a$ or by $\bar b$, of diameter at least $\delta_*$. If $K$ has zero two-dimensional Hausdorff measure, it contains a closed axis interval of length at least $\delta_*$.

## proof

The two closed sets in (1) are disjoint since $\Re(a+b)=2\Re\rho>2R_A$, whereas each signed section lies in the strip $|\Re w|\le R_A$. Their union blocks all left-to-right paths by Lemma 2. We give the required planar crossing argument. Tile the square by a fine square grid. Call a closed tile safe if disjoint from the union. Mark the safe tiles reachable from the left side by edge adjacency of safe tiles. None touches the right side since paths in a finite chain of closed safe squares are disjoint from the blocking set. Add a virtual marked column to the left and an unmarked one to the right. Consider grid edges separating the two labels. Every interior vertex has even degree in this edge graph by cyclic counting. There are no endpoints on the lateral extremes of the enlarged grid, and on each of the top and bottom rows an odd number of separating edges ends there by the different extreme labels. Therefore some connected component joins top to bottom, since each component has an even number of odd vertices. On the unmarked side of each separating edge is a true tile meeting the blocking set, by reachability and the absence of marked tiles on the right. Consecutive such tiles along an edge path meet at least at a vertex.

Pass to a subsequential Hausdorff limit of the resulting unions of tiles as their mesh tends to zero. We recall the elementary compactness being used. For compact subsets of a fixed compact metric space, successively record which balls in a finite $1/j$ net cover meet each subset. A diagonal subsequence with these records eventually fixed for every $j$ is Hausdorff Cauchy and converges to the compact set of its point limits by compactness. Connectedness survives since a disconnection into two nonempty compact pieces at positive distance would separate all sufficiently close sets. Meeting a fixed closed side also survives. The limit is thus a continuum meeting both long sides contained in the blocking set. Since the latter is a disjoint union of two compact sets the continuum lies in one of them.

The family defining $\delta_*$ is compact by the same argument, and both diameters vary continuously by uniform continuity of the maps. A zero diameter would give a continuum containing more than one point in a single fiber of a nonconstant holomorphic function on a neighborhood of the band. This contradicts isolated zeros, even if a critical point is present.

Finally, suppose $\mathcal H^2(K)=0$. For any continuum in $L_K$ the absolute horizontal coordinate is constant, since otherwise orthogonal projection of $K$ on the transverse plane contains a nondegenerate annulus by rotations. A constant positive absolute horizontal coordinate on a nontrivial continuum would give a full cylinder over a nondegenerate height interval, whose projection on a vertical plane contains a rectangle of positive area. Both are impossible since Lipschitz maps preserve Hausdorff nullity in the given dimension. Thus the crossing image is a nondegenerate interval on the imaginary axis, giving the claimed length in space.

# Lemma 4. Real-radius footprint on a thick inner body

## statement

Under Lemmas 1 and 2, suppose that $\bar A$ is a carrier. Define the signed planar section $L=L_{\bar A}$. The following footprint must meet $\partial L$:
\[
 \mathcal F=\{\,u+ih:\ u,h\in\mathbb R,\ |u|\le R_A,\ 
   W(r,h+i(r-u))=0\ \text{for some real }r>R_B\,\}.                 \tag{2}
\]
If there is an invariant carrier $K'$ compactly contained in $A$, then $\mathcal F\cap L$ contains a continuum meeting both $\partial L$ and $L_{K'}$. Its diameter is at least $\operatorname{dist}(L_{K'},\partial L)>0$. A physical match with analytic inner wall supplies such a $K'$.

## proof

Use the central paths from Lemma 1. Lemma 2 ensures a hit of $L$ by $a$ or $\bar b$. Take the first hit and pass to a subsequence with the same choice of map. The hit is on the planar boundary since both maps start with real part greater than $R_A$. Passing to the limit in the compact radius-height region gives a real radius $r\ge R_B$. Equality cannot occur by the last assertion of Lemma 1, since both limiting projected points would then have real part $R_B$. For real radius, if the hit is $a=u+ih$, then $z=h+i(r-u)$. If it is $\bar b=u+ih$, use $\bar z$ instead, also a zero by reality. This proves (2) at a boundary point. Such a point corresponds to an actual inner wall point by closedness and openness of the signed material section.

For the stronger assertion, apply Lemma 2 to $K'$ and choose one of the projections reaching $L_{K'}$ on each central path. After selecting a common choice by subsequence, on that path take the portion from the last hit of $\partial L$ before reaching $L_{K'}$ up to the hit of $L_{K'}$. This portion projects into $L$. The lifted portions lie in a fixed compact set, so take a Hausdorff limit as in Lemma 3. Every point of this continuum has real radius strictly greater than $R_B$ by exactly the preceding endpoint argument, since the projection lies in $L$. Its projected continuum thus has the asserted properties.

For a physical match, Rellich and connectedness identify the scattered germ with the scattered field for $A$. If $\partial A$ is analytic, use classical local analytic boundary regularity for the homogeneous Dirichlet problem (as in frozen review-companion, Lemma 4): a smooth solution of a scalar strongly elliptic equation with analytic coefficients and analytic right hand side at an analytic boundary patch with analytic Dirichlet data is analytic up to the patch. Applied to $-\Delta-k^2$ and the zero-trace total, the Taylor continuations yield a Helmholtz solution through the patch. Smaller patches times a common short normal interval cover a collar by compactness. The extensions agree there since each component of an overlap meets the exterior and the extensions agree on that side. Subtract the plane. This gives a carrier by taking $K'=\{x\in\bar A:\operatorname{dist}(x,\partial A)\ge\eta\}$ for sufficiently small $\eta>0$. It is invariant and compactly contained in $A$.

# Lemma 5. Nonempty violations at macroscopic inner radii

## statement

For each $k>0$ there are smooth nested axial bodies meeting the axis, with $k R_A$ and $k(R_B-R_A)$ both arbitrarily large, and a standing wave as in Lemma 1 vanishing on both walls, for which $\mathcal F\cap L$ is empty. They illustrate the geometric exclusion only. No spectral doublet, calibrated pure-plane density or physical match is claimed.

## proof

Use coordinates scaled by $k$, so $k=1$ in the construction. For large positive integers $m$ put $n=100m$, $R=(\rho^2+z^2)^{1/2}$ on real space and
\[
 W=\cos(z+\pi/4)+n^4 \frac{\sin R}{R}
     +n^{-4}\int_{-1}^{1}\mu^2 J_0(\rho\sqrt{1-\mu^2})e^{i\mu z}\,d\mu .
\]
Here $\sin R/R$ is half the same angular integral with $\mu^2$ replaced by one, by averaging over the unit sphere. Thus the wave has exactly the stated type with a polynomial density. The identity continues in both complex variables by the power series. In each interval $|R-j\pi|\le1/10$ for $j=m,n$, the radial term $n^4\sin R/R$ has opposite signs at the ends and absolute values there at least $c n^4/j$ for some fixed $c>0$. Its radial derivative has constant sign and absolute value at least $c' n^4/j$ by the formula $(R\cos R-\sin R)/R^2$ before multiplication. The remaining terms and radial derivatives are uniformly bounded on real rays by their plane averages. Hence along each ray there is a unique simple zero in each interval. These zeros form smooth positive radial graphs by the implicit function theorem, invariant about the axis. Their bounded insides satisfy all the stated geometric requirements including strict nesting, the open axis intersection and connected individual exteriors.

For $u+ih\in L$ and $r>R_B$, we have $\sqrt{u^2+h^2}\le m\pi+1/10$ and $r>n\pi-1/10$. Thus $|u|,|h|<0.011r$ for all sufficiently large $m$. Set $y=r-u$, $z=h+iy$. Then $y>0.98r$, and
\[
 |r^2+z^2|\le 2r|u|+u^2+h^2+2(r+|u|)|h|<r^2/16 .
\]
The radial term has modulus at most $n^4 e^{r/4}$ by the integral of $\cos(t\sqrt{r^2+z^2})$ from $t=0$ to $1$. The last term has modulus at most $2n^{-4}e^y$ since $r$ is real. Their sum in modulus is smaller than $\sinh y$ for all sufficiently large $m$ uniformly in $r>R_B$, whereas the first term has modulus at least $\sinh y$. This excludes (2) throughout $L$. Scaling back gives the claim.

# Theorem. Mandatory common axial interval and signed section tests

## statement
Under the geometric and standing-wave hypotheses of Lemma 1 suppose the scattered germ of the physical sound-soft problem on $B$ for the sole plane $e^{ikz}$ has a single-valued Helmholtz continuation outside $\bar A$. In particular this is necessary in the matched, calibrated real rank-one setting when the prescribed plane produces that standing projection. For every band in Lemma 1, one projected crossing as in Lemma 3 is required in $L_{\bar A}$. The real-radius footprint (2) must meet its boundary, with the stronger continuum test of Lemma 4 when a strictly interior carrier is available. Lemma 5 gives violations by legal geometries with standing-wave zero walls.

If the family of compact carriers of zero two-dimensional Hausdorff measure for that scattered germ is nonempty, **all** of them contain the same nondegenerate closed axis interval, contained in $\bar A$, with length at least the positive number $\delta_*$ from any one fixed band. In particular this applies to area-zero compact supports of distributional sources of the actual outgoing far field. No existence of such a carrier, or general decision of the matching problem, is asserted.

## proof

For a true match the exterior scattered fields agree in the connected exterior of $B$ by the Rellich lemma (an outgoing exterior Helmholtz field with zero far field vanishes outside a ball) and unique continuation. The field for $A$ supplies the assumed extension. The projection formula for $W$ is an explicit premise here. Taking $K=\bar A$ proves the crossing test, and Lemmas 4 and 5 supply the other geometric conclusions.

For the assertion about all thin carriers, the complement of any compact set $Z$ of zero two-dimensional Hausdorff measure is path connected, even locally in the following sense: removing $Z$ from a connected open set in three-space leaves it path connected. In a ball, from either of two points outside $Z$ the directions aiming at $Z$ have sphere area zero by radial projection, Lipschitz on that compact set. An intermediate point in the ball can be chosen off both forbidden cones by polar integration. The resulting two segments avoid $Z$. A finite chain of balls in the open set with successive overlaps gives the full assertion, since each open overlap has points outside $Z$.

Two area-zero carriers have area-zero union, so their continuations agree on the whole overlap by continuation from infinity. They glue to a single-valued continuation off the compact intersection $K_0$ of the nonempty family. The germ is axial by exterior uniqueness and invariance of both the plane and $B$, so rotations preserve the family and $K_0$. The continuation off $K_0$ agrees with the one off $\bar A$ on their overlap $G_A\setminus K_0$, connected by the preceding argument. Gluing again gives a continuation off $K_0\cap\bar A$, a rotation-invariant carrier of zero two-dimensional Hausdorff measure. Apply Lemma 3 to that carrier. The interval obtained is in the intersection and works simultaneously for the entire family. Finally an outgoing potential of a compact distributional source is a single-valued Helmholtz solution off its support, agreeing with the given scattered germ near infinity for identical far fields by Rellich. Its support is therefore a carrier.


Use AGENTS.md to verify the above proof for the statement.