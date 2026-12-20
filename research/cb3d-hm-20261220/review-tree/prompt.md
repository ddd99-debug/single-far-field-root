Run_id: 20261220T191725Z_b9a86ea21265. Statement: Take the single incident plane $p(X)=e^{iz}$ with coefficient one in three dimensions at wavenumber one, $X=(x,y,z)$, $M(x,y,z)=(-x,y,z)$. Use the homogeneous Dirichlet condition on the complete physical wall, with the true outgoing scattered field and convention $e^{i|X|}F(\widehat X)/(4\pi |X|)+O(|X|^{-2})$.

**Theorem (testing both the disconnected and the reconnected positive chamber).** There are sequences of finite smooth mirror pairs $A,B=MA$ with the following properties. They have a fixed central housing with two crossing rims and one hidden chamber. A tree in $A$ connects $N\asymp R$ satellite balls at distances between $R$ and $2R$ on the negative side to this housing. The ball radius $a>0$ is fixed first. There is also a version with a thin bore in the central material, for which we take $a<\pi$. The ball description refers to the construction before arbitrarily small final smooth perturbations. The materials are distinct bounded nonempty path-connected open sets, with compact connected embedded one-sided smooth boundaries and connected individual exteriors. The walls can have no open rotational patch. Their genus is zero before boring and one after boring. In each case there is exactly one bounded common-fluid component, in addition to the unbounded one $E$. No second reflection symmetry is required.

Write $O=\mathbb R^3\setminus\overline E$, $Q=O\cap G_A$, $Q_\pm=Q\cap\{\pm x>0\}$, $I=Q\cap\{x=0\}$, $G_D=\mathbb R^3\setminus\overline D$. The open disk $I$ lies in hidden fluid. Let $\Sigma_\pm$ be the portions of the exposed $B$ wall in $G_A$ on the two respective sides. Write $\beta_\pm=\partial_n Z$ there for the pressure of the actual filled-envelope Dirichlet total $Z$ in $E$, for the same plane, using the normal $n$ pointing into $E$ for both traces.

1. Before drilling, $Q_+$ contains a separate satellite room $S$ with exposed wall $\Sigma_+$. For every sufficiently large member the distance in $L^2(\Sigma_+)$ of $\beta_+$ to the normal traces of the **entire complex** Dirichlet eigenspace of $S$ at one is at least $c\sqrt N$. The zero space is allowed. This works also for any fixed $a$ resonant on the isolated ball. In either version the actual fields satisfy
$$
  N^{-1}\int_{S^2}\psi|F_A-F_B|^2\longrightarrow
             2\int_{S^2}\psi|F_a|^2
$$
for each fixed smooth weight $\psi$, with the true unit-plane amplitude $F_a$ of a single ball centered at zero.

2. Drill from the real positive cap to the satellite room. At each fixed assembly the bore radius $\epsilon$ can be taken arbitrarily small, leaving $E,I,Q_-,\Sigma_\pm,\beta_\pm$ unchanged. Both rooms are now connected. For $b\in L^2(I)$ let $w_\pm[b]$ solve Helmholtz in the corresponding room, zero off $I$ on its boundary, $(\partial_{\nu_\pm}-i)w_\pm=b$ on $I$, with the room outward normal. Put $C_\pm b=b+2iw_\pm[b]|_I$ and $T_\pm b=\partial_n w_\pm[b]|_{\Sigma_\pm}$. At each fixed assembly
$$
  \|C_{+,\epsilon}-C_{+,0}\|\le C\epsilon^3,\qquad
  \|T_{+,\epsilon}\|_{L^2(I)\to L^2(\Sigma_+)}\le C e^{-c/\epsilon}.
$$
Here $C_{+,0}$ is the pre-bore connected cap operator. Use the $L^2(I)$ operator norm for the first estimate.

The three exact conditions for equality of the far fields are
$$
 T_-u=\beta_-,\qquad T_+(-C_-u)=\beta_+,\qquad C_+C_-u=u
 \quad(u\in L^2(I)).
$$
The middle condition has residual at least $c_1\sqrt N$ on a ball covering the actual aperture input of any possible match, from a forward estimate independent of sufficiently small $\epsilon$ at fixed assembly. The sum of the three $L^2$ residual norms has a positive lower bound even with no bound on $u$, uniform for small $\epsilon$ at fixed assembly.

3. In both versions let $U_A$ be the true total for the unit plane and $V_h$ the true outgoing shape derivative for any smooth real normal speed $h$. Suppose $\Re(\eta\partial_x(U_A+V_h))=0$ on any nonempty open visible plane patch in $E$, with a constant $|\eta|=1$. For each fixed positive integer $D$, with $R$ sufficiently large, this requires
$$
 \inf_{B'\cdot\nu=h}\|B'\|_{W^{1,\infty}(\mathbb R^3)}>R^D
$$
over smooth real ambient velocities, $\nu$ pointing from material to fluid. This is a necessary cost for an exact affine correction, without any claim of solvability.

All three tests use the same scale order. First take the geometry of the central housing, fixed ball radius and separation cone, then the cloud sequence satisfying (DC1) below. At each sufficiently large finite scale take thin connections, small smooth perturbations and finally, in the second version, a sufficiently thin bore. Select errors tending to zero as specified below. The thresholds for the affine estimate may depend on $D$ and admit diagonal choice. The statements persist for sufficiently small central controls in the reserved inner collar described in the proof. For the no-rotation property choose the final small perturbations appropriately. No uniformity as the chosen radius, the housing or the cloud-design constants vary is asserted. This excludes matches in these families only.
. Proof:
# theorem thm:physical-room-pressure

## statement
Take the single incident plane $p(X)=e^{iz}$ with coefficient one in three dimensions at wavenumber one, $X=(x,y,z)$, $M(x,y,z)=(-x,y,z)$. Use the homogeneous Dirichlet condition on the complete physical wall, with the true outgoing scattered field and convention $e^{i|X|}F(\widehat X)/(4\pi |X|)+O(|X|^{-2})$.

**Theorem (testing both the disconnected and the reconnected positive chamber).** There are sequences of finite smooth mirror pairs $A,B=MA$ with the following properties. They have a fixed central housing with two crossing rims and one hidden chamber. A tree in $A$ connects $N\asymp R$ satellite balls at distances between $R$ and $2R$ on the negative side to this housing. The ball radius $a>0$ is fixed first. There is also a version with a thin bore in the central material, for which we take $a<\pi$. The ball description refers to the construction before arbitrarily small final smooth perturbations. The materials are distinct bounded nonempty path-connected open sets, with compact connected embedded one-sided smooth boundaries and connected individual exteriors. The walls can have no open rotational patch. Their genus is zero before boring and one after boring. In each case there is exactly one bounded common-fluid component, in addition to the unbounded one $E$. No second reflection symmetry is required.

Write $O=\mathbb R^3\setminus\overline E$, $Q=O\cap G_A$, $Q_\pm=Q\cap\{\pm x>0\}$, $I=Q\cap\{x=0\}$, $G_D=\mathbb R^3\setminus\overline D$. The open disk $I$ lies in hidden fluid. Let $\Sigma_\pm$ be the portions of the exposed $B$ wall in $G_A$ on the two respective sides. Write $\beta_\pm=\partial_n Z$ there for the pressure of the actual filled-envelope Dirichlet total $Z$ in $E$, for the same plane, using the normal $n$ pointing into $E$ for both traces.

1. Before drilling, $Q_+$ contains a separate satellite room $S$ with exposed wall $\Sigma_+$. For every sufficiently large member the distance in $L^2(\Sigma_+)$ of $\beta_+$ to the normal traces of the **entire complex** Dirichlet eigenspace of $S$ at one is at least $c\sqrt N$. The zero space is allowed. This works also for any fixed $a$ resonant on the isolated ball. In either version the actual fields satisfy
$$
  N^{-1}\int_{S^2}\psi|F_A-F_B|^2\longrightarrow
             2\int_{S^2}\psi|F_a|^2
$$
for each fixed smooth weight $\psi$, with the true unit-plane amplitude $F_a$ of a single ball centered at zero.

2. Drill from the real positive cap to the satellite room. At each fixed assembly the bore radius $\epsilon$ can be taken arbitrarily small, leaving $E,I,Q_-,\Sigma_\pm,\beta_\pm$ unchanged. Both rooms are now connected. For $b\in L^2(I)$ let $w_\pm[b]$ solve Helmholtz in the corresponding room, zero off $I$ on its boundary, $(\partial_{\nu_\pm}-i)w_\pm=b$ on $I$, with the room outward normal. Put $C_\pm b=b+2iw_\pm[b]|_I$ and $T_\pm b=\partial_n w_\pm[b]|_{\Sigma_\pm}$. At each fixed assembly
$$
  \|C_{+,\epsilon}-C_{+,0}\|\le C\epsilon^3,\qquad
  \|T_{+,\epsilon}\|_{L^2(I)\to L^2(\Sigma_+)}\le C e^{-c/\epsilon}.
$$
Here $C_{+,0}$ is the pre-bore connected cap operator. Use the $L^2(I)$ operator norm for the first estimate.

The three exact conditions for equality of the far fields are
$$
 T_-u=\beta_-,\qquad T_+(-C_-u)=\beta_+,\qquad C_+C_-u=u
 \quad(u\in L^2(I)).
$$
The middle condition has residual at least $c_1\sqrt N$ on a ball covering the actual aperture input of any possible match, from a forward estimate independent of sufficiently small $\epsilon$ at fixed assembly. The sum of the three $L^2$ residual norms has a positive lower bound even with no bound on $u$, uniform for small $\epsilon$ at fixed assembly.

3. In both versions let $U_A$ be the true total for the unit plane and $V_h$ the true outgoing shape derivative for any smooth real normal speed $h$. Suppose $\Re(\eta\partial_x(U_A+V_h))=0$ on any nonempty open visible plane patch in $E$, with a constant $|\eta|=1$. For each fixed positive integer $D$, with $R$ sufficiently large, this requires
$$
 \inf_{B'\cdot\nu=h}\|B'\|_{W^{1,\infty}(\mathbb R^3)}>R^D
$$
over smooth real ambient velocities, $\nu$ pointing from material to fluid. This is a necessary cost for an exact affine correction, without any claim of solvability.

All three tests use the same scale order. First take the geometry of the central housing, fixed ball radius and separation cone, then the cloud sequence satisfying (DC1) below. At each sufficiently large finite scale take thin connections, small smooth perturbations and finally, in the second version, a sufficiently thin bore. Select errors tending to zero as specified below. The thresholds for the affine estimate may depend on $D$ and admit diagonal choice. The statements persist for sufficiently small central controls in the reserved inner collar described in the proof. For the no-rotation property choose the final small perturbations appropriately. No uniformity as the chosen radius, the housing or the cloud-design constants vary is asserted. This excludes matches in these families only.

## proof

The sections below, including their names ending in .md, are internal to this proof. Denote by $R$ the cloud scale and $\rho$ the tree tube radius. The bore radius is $\tau$ or $\epsilon$, with no joint limit prescribed. In the geometry sections $a$ denotes the smaller central rim radius, chosen as $1/2$. In the scattering estimates $a$ denotes the isolated ball radius. The argument uses $k=1$ throughout, leaving $k$ in some formulas. The two bodies need not be invariant under $J$. A control here is just a small smooth change of the lower face supported on the negative annular side of the outer rim inside a reserved collar. Require value and first derivative unchanged at the rim, the same signs and small $C^2$ norm. Nothing about solving any edge control problem is needed.

The central domains in the two scattering computations are the own exterior of the central material, or the unbounded common exterior of the original central pair with the hidden component filled. Their solution operators use the full sphere. A comparison involving a half-space mixed problem is unnecessary. Only the whole-space observation and the two bounded-room responses are used below.

### Original housing

We start with the geometry, giving the reference choices here to make all parameters explicit. Use any fixed $k>0$ (here $k=1$). At the end one can rescale. Write $r=\varrho$. Choose $0<a_0<1$ for the aperture radius (take $1/2$). For the lower central opening on $r<1$ choose a smooth radial function $f_*(u)$ of $r^2$, positive for $r<a_0$, negative for $a_0<r<1$, equal to $(a_0^2-r^2)/(2a_0)$ near the inner disk through a collar of its rim, and $(r^2-1)/2$ near 1. A convex cutoff in the strictly negative overlap gives this. Extend it smoothly and positively beyond 1. Keep $g>|f|$ by taking the upper graph sufficiently large in the middle, and for $r$ near 2 take the heights $c\pm c'\sqrt{4-r^2}$ with $c,c'>0$, $c$ large. Interpolate by convex cutoffs retaining the strict inequalities. The vertical affine image of a ball, using the center and positive half-difference divided by $\sqrt{4-r^2}$, is smooth through the fold and gives a smooth sphere bounding the body. The mixed domain before attachments is $x<f_*$ over the unit disk and $x<0$ outside it. Terms like radial seed in this proof refer to this elementary choice, with no spectral hypothesis on it.

We use FF4 amplitudes, with outgoing wave $e^{ik|X|}F(\widehat X)/(4\pi |X|)+O(|X|^{-2})$. For later use the exact spherical Dirichlet-to-Neumann multipliers at radius $b$ are $k h_l^{(1)\prime}(kb)/h_l^{(1)}(kb)$. The positive imaginary part follows from the Bessel Wronskian. For the large-degree bound one may use
$$
 h_l^{(1)}(z)=c_l z^{-l-1} e^{iz}
 \sum_{j=0}^l\frac{(-2iz)^j}{j!}
                      \prod_{m=0}^{j-1}\frac{l-m}{2l-m}
$$
with a nonzero constant. Substitution in the radial ODE and the outgoing leading term give the formula. The finite polynomial and its derivative converge uniformly on compacts to $e^{-iz}$ and its derivative, by factorial domination. This gives $-(l+1)/b+O(1)$ at fixed positive argument and uniform convergence of the multiplier difference from the static one to zero as $k\downarrow0$ by the same series near zero.

### mirror-tree.md

## 1. Setup and precise scope

Use $M(x,u)=(-x,u)$, $u=(y,z)$, $J(x,y,z)=(x,-y,z)$, $r=|u|$, $z+iy=r e^{i\ell}$, $p=e^{ikz}$. Begin with the fixed radial lower opening above. Complete it as above, with the upper face free to be changed inside the footprint. In particular,
$$
 A_0=\{r<2,\ f(u)<x<g(u)\},\qquad B_0=MA_0,\quad g>|f|.
$$
Both faces and their fold give a smooth embedded sphere. On $r<1$ the lower graph is $f_*$, with zeros at $a,1$, slopes $-1,1$ and negative sign precisely on $a<r<1$. It is exactly $(r^2-1)/2$ on a collar inside 1. Keep these signs and slopes in the completion. All material sets here are **open**, with their closures excluded from their own fluids. Put
$$
 H_0=\{r<a,\ -f(u)<x<f(u)\},\qquad
 \Gamma_-^0=\{a<r<1,\ x=f(u)\}.
$$
The other common-fluid component $E_0$ is unbounded. Indeed the outermost intervals at a given $u$ reach infinity vertically and the middle gap at $1<r<2$ reaches infinity through the plane $x=0$. The gap at $r<a$ is sealed by the overlap. The same intervals show that $E_0^-=E_0\cap\{x<0\}$ is connected. On the inner footprint one has $x<-g$, and for $1<r<2$ also $-f<x<0$. In the latter part one approaches the plane and moves radially out at a small negative level. At the fold itself omit the fold point on each fiber. The argument works as well in the section $y=0$ and in the open part $y>0$, joining the far pieces at large negative $x$.

Fix **any finite** family of mutually disjoint closed balls compactly in $E_0^-$, with positive clearances. In particular all the lower balls in focus.md qualify, however many are fixed. Take a $J$-invariant family when requiring $JA=A$. No assumption of a uniform clearance or length bound across a sequence of such families is needed. Small separated perturbations of individual balls by diffeomorphisms are permitted. A ball specified to intersect the base material or the original hidden chamber would not in general be an extra scatterer preserving that chamber. We use only actual exterior satellites. All of them will be attached to **the same material $A$**, not retained as free bodies inside $G_A$.

## 2. A rooted tree

Choose a point with $y=0,z=r_0\in(a,1)$ on $\Gamma_-^0$, a fixed positive distance from the two rims and outside the collar of the controls. It belongs to the interior of $B_0$. Start the tree at this point along the normal from $A_0$ into its own fluid. Continue in $y=0$ into the region $-g<x<f$ and then approximately parallel to the negative $x$ direction. Cross the wall $x=-g(u)$ once normally into $E_0^-$. These arcs may be taken smooth and embedded. For example use a short normal segment, turn to a vertical line in the same open annular band, and choose the last segment in a tubular normal chart of the bottom wall. Take an exit point near the chosen fiber. If desired make $g$ constant on a tiny disk there first by smooth radial cutoff about the exit projection and connect by an exactly vertical line through that disk. The change can be confined away from the fold and made as small in value as needed to preserve all clearances and $g>|f|$. It does not enter the lower mixed problem.

In $E_0^-$ attach the balls as leaves of a finite embedded tree with that exiting stem. Here are details including symmetry. A closed ball in the open region has a slightly larger ball there, and paths can be detoured through its outer collar. For $J$-fixed balls the same argument in the connected section $y=0$ detours around disks. The off-plane pairs do not meet that section by disjointness. Join the disks one at a time by simple smooth arcs in the section from a new disk to the previous tree, stopping at first contact. A small adjustment gives distinct incident directions at the attachment vertex and normal terminal segments. To keep all disks as leaves, avoid their collars except at the new endpoint. This is possible in the connected complement of the disks by the detour argument, taking first contact with the arcs already drawn. For one ball of each remaining pair work in $y>0$. Fixed disks now correspond to half balls abutting $y=0$, around which the same upper-hemisphere detour works. Join the new balls to the tree by arcs meeting the section from above at interior stem or branch points, avoiding all earlier arcs except at attachments. In the open three-dimensional region a polygonal path can be perturbed off finitely many smooth arcs, by choosing its vertices generically and then smoothing, retaining prescribed short end segments. Reflect these arcs under $J$. Without a symmetry requirement the same three-dimensional construction works throughout. The finite tree $K$ can be taken piecewise smooth with each edge straight near branching points and distinct directions there. It lies in $x<-\eta$ for some $\eta>0$. For distant satellites one may route everything after the exit at $x<-c$ with a fixed $c>0$, by continuing the stem down below the base first and then using the free region outside a large fixed ball, with the same detours. Thus a fixed neighborhood of the entire outer rim can be reserved. In the preceding planar construction the stem has positive length after the exit even when no leaf is fixed by $J$.

Thicken each edge by a small round normal tube. Use balls of radius $C\rho$ at branching vertices, with $C$ sufficiently large for distinct incident caps, and tube radius $\rho$. Continue ends slightly into the solid balls, hubs and the original material along the incident segments. At each attachment round the union outward in an $O(\rho)$ neighborhood, leaving all other surfaces unchanged. In signed-distance charts negative on the solids use
$$
        \tfrac12(d_1+d_2-\chi(d_1-d_2))<0
$$
near their crossing, with a smooth convex even smoothing of the absolute value from above equal to it outside a sufficiently small interval. Such a smoothing is given by convolution with an even compactly supported mollifier. The normals of the two intersecting faces are transverse, and the gradient is a convex combination of the normals, hence never zero in a small transition region. Locally in the two distances this replaces the corner by a single monotone rounded arc. Use the same choices on reflected pieces. This makes a smooth open material containing $A_0$ and the open balls, with excess contained in the $C'\rho$ neighborhood of $K$ including its endpoints. There are no other intersections if $\rho$ is small at the fixed finite configuration. Topologically each edge joins two previously separate vertex solids along disks by a handle, because the incidence graph is a tree. The boundary is the connected sum of their spheres. It is a smooth embedded sphere, and its bounded side is the connected material just built. The own exterior is connected by separation for an embedded sphere. The description applies to both reflected bodies.

In a normal chart across $\partial B_0$ at the one exit, take the tube locally to consist of normal segments over a small disk on $\partial B_0$. The resulting circle meets the other wall orthogonally. The simpler constant-height choice above gives a straight circular cylinder through the plane $x=x_c$. In that choice two independent formal Helmholtz germs with zero trace on both sheets are given near the circle of radius $\rho$ by
$$
  \sin(k(x-x_c))\log(R/\rho),\qquad
  \sin(k(x-x_c))(R-\rho^2/R)\cos\theta ,
$$
where $R,\theta$ are polar coordinates about the stem in the $u$ plane, measured from the positive $z$ direction. Indeed the transverse factors are harmonic. Perturbations flat along the crossing preserve these jets. The same applies at its mirror. The old exposed rim has the prescribed parabolic jets. Existence of local formal data does not provide a physical solution on the assembled material.


## 3. Common fluid and the mixed restriction

The new negative solid in $E_0^-$ is attached at exactly one disk on the old exterior wall of $B_0$. Its frontier relative to $E_0^-$ is connected. Indeed its closure is a thickened tree with balls and with one cut across the stem. Its boundary with the cut disk removed is a sphere minus a disk. It is disjoint from the old hidden chamber and from the mirror plane. Consequently deleting this new solid and its wall in $E_0^-$ leaves that region connected. To see this directly, join two surviving points by a smooth path in $E_0^-$ transverse to the relative frontier, using a small perturbation of a compact path. The crossings are finite. For each removed subarc join its entry and exit along a compact path on the connected open frontier and offset that path into its exterior collar. The joining arcs stay away from the cut circle, which is outside $E_0^-$. Perform the same operation in the positive half. The plane $x=0,r>1$ still lies between the surviving exterior parts, and is entirely visible. The interior gap $H_0$ was unchanged. Thus there is exactly one bounded common-fluid component. The material overlap persists, and $|A_\rho\triangle B_\rho|>0$ already on an unaffected inner subdisk at positive $x$. In particular these bodies cannot have a simultaneous positive radial graph representation about one center, since the common exterior of such graphs has an outward ray to infinity from every point.

## 4. Small perturbations

Use small normal changes of the whole first boundary, reflected for the second, flat on all their intersection curves. At the two central circles require also the zero and slope conditions of the setup. The topology is stable. Near a transverse intersection, the existing intersection curve remains by flatness and is the only local one by the implicit function theorem. Away from these neighborhoods use compactness. The two walls have a simultaneous ambient isotopy: solve for a field with the prescribed normal velocities in a chart of a transverse crossing using smooth extensions and inversion of the two-normal Gram matrix. Use a single normal away from the crossings and a partition of unity. Where the original crossings are in the mirror plane the changes vanish there, so extend the components after division by $x$ on the individual walls, then multiply by $x$. Elsewhere near the plane away from the walls take zero. Average under $M$ and integrate to preserve the mirror topology. The same reasoning works for a perturbation vanishing to first order on the original rims.

To exclude open rotational patches on a spherical member require in each basic open patch off the finite intersection curves six points with independent rows $(n,X\times n)$. This rules out every nonzero infinitesimal Euclidean motion tangent on any open patch. The requirement is open and dense among the allowed small smooth normal graphs. Indeed with independent variations of the first jets the possible normals at each fixed graph value fill an open set of directions. A vector annihilating all possible rows on a patch would define a rigid field vanishing pointwise throughout that patch and therefore identically. Choose six distinct points by continuity, then vary their first jets independently by smooth bumps avoiding the curves. The determinant is a real analytic function of those jets which is nonzero somewhere and hence nonzero on a dense subset. Intersect the open dense requirements over a countable basis using completeness of the closed space of smooth perturbations flat at the curves and the Baire property of its relatively open subsets. These perturbations can be taken after fixing the tree thickness, within the stability margins established below. The pressure and far-field estimates are uniform also for the specified small collar controls, which need not preserve this optional no-rotation assertion for arbitrary choices.

### ports.md

On the bounded rooms after drilling, as well as on the negative room and the positive cap before drilling, we use the following variational conventions. In this subsection $a$ is an impedance input. Work in complex spaces. For the trace estimates use a separate $\Sigma$ for either exposed piece, whenever present. For the positive cap before drilling there is no such piece. Chambers and filled envelopes have Lipschitz boundaries: at the finitely many transverse seams the sections are nondegenerate sectors, with a smooth coordinate along each edge. The true cap and the part across $I$ are smooth through the rim of $I$ in the joined room. The exposed surfaces are separated from $\bar I$.

## Weak and strong traces

On each connected chamber meeting the disk put $V=\{v\in H^1:v=0\text{ on the Dirichlet faces}\}$ with the inherited norm. For $a\in L^2(I)$ solve
$$
 \int(\nabla w\cdot\nabla\bar v-w\bar v)-i\int_I w\bar v=\int_I a\bar v \qquad(v\in V).
$$
Adding twice the volume mass makes the form coercive in real part. Volume compactness gives Fredholm index zero. The homogeneous imaginary part forces the $I$ trace to vanish, hence also its normal derivative by the equation. Zero extension across a smaller open subdisk is a weak Helmholtz solution. Analyticity and connectedness give zero. The same argument works with $+i$ or an additional $L^2$ volume load. Thus these inverses are bounded without any closed-chamber spectral condition. The trace on $I$ belongs to the space obtained by restricting $H^{1/2}$ traces which vanish on the rest of the boundary. No arbitrary discontinuous step across the rim has been prescribed. The weak outward derivative there is $a+iw$.

Here and below the following elementary Dirichlet estimate suffices. On a bounded Lipschitz domain $D$, for $u\in H^1_0(D)$ with $\Delta u\in L^2$, the whole weak normal derivative belongs to $L^2(\partial D)$ with bound $C_D(\|u\|_{H^1}+\|\Delta u\|_2)$. For clarity, exhaust by smooth inner domains with uniformly Lipschitz boundary graphs. To make these, smooth the signed distance positive inward at scale $\epsilon$, and cut at level $2\epsilon$ with mollifier supported at radius $\epsilon$. Near a smaller boundary chart the signed distance has derivative at least $c>0$ in the chart's upward direction a.e. Indeed at differentiability points its gradient is the inward direction perpendicular to a touching ball at a nearest boundary point. A cone above every graph point of slope larger than the Lipschitz bound is interior and its negative exterior, giving that bound by comparison with the ball tangent plane. This works on either side. The smoothed level sets are regular graphs with uniform slope on the smaller charts. An exhaustion in the sense of eventually containing every compact subset suffices.

A fixed smooth vector field $b$ built by a partition of unity from the chart outward directions has $b\cdot\nu\ge c'>0$ on every such approximant. Solve Poisson with the restricted load $\Delta u$ and zero boundary values there. The zero extensions converge strongly in $H^1$ by the Dirichlet energy projection and density of interior test functions. For the approximating $u_j$ integrate the divergence of
$$
 2\Re[(b\cdot\nabla\bar u_j)\nabla u_j]-b|\nabla u_j|^2.
$$
The flux is $(b\cdot\nu)|\partial_\nu u_j|^2$. The interior integral is bounded by $C(\|\nabla u_j\|_2^2+\|\nabla u_j\|_2\|\Delta u\|_2)$ by cancellation of the second derivatives. Smooth loads followed by an $L^2$ limit give the same estimate. For any fixed smooth ambient test the limsup of its squared boundary norm is bounded by a fixed constant times its squared norm on $\partial D$ by graph convergence and bounded slopes. Green's formula and the volume limit therefore give the claimed estimate by $L^2$ duality. In particular there is no edge measure. Local versions follow by cutoff. This proof also applies to a bounded truncation at a distant sphere.

The unique outgoing exterior Dirichlet total $Z=U_O[p]$ is taken in $H^1_{\rm loc}$ up to the wall. We recall the direct argument. On a truncating sphere use the exterior outgoing Dirichlet-to-Neumann operator, diagonal in spherical harmonics of degree $l$ with entries $h_l^{(1)\prime}(R)/h_l^{(1)}(R)$. The Wronskian makes the imaginary part strictly positive and the fixed-argument expansion gives $-(l+1)/R+O(1)$ as $l\to\infty$ (also from the finite spherical Hankel sum or recurrence). Thus the weak form with the negative sphere operator differs from a coercive form by compact mass and trace terms. The load on the sphere is $\partial_r p-\mathrm{DtN}\,p$. Uniqueness follows by the imaginary part and continuation, so existence and boundedness follow by Fredholm. Using the Dirichlet estimate on cutoffs gives
$$
 \beta=\partial_n Z|_\Sigma\in Y=L^2(\Sigma),\qquad
 T:L^2(I)\longrightarrow Y,\quad Ta=\partial_n w_-|_\Sigma,
$$
where $n$ points from the appropriate room to $E$ for **both** fields. The bound for $T$ holds also with volume loads included in the input norm. For the homogeneous equation this map is compact. Bounded sequences have subsequences Cauchy in volume $L^2$. A cutoff away from $I$ and the usual energy test of the differences give strong $H^1$ convergence near $\bar\Sigma$. A further cutoff and the displayed Dirichlet estimate give $L^2$ convergence of the derivatives. On inner compact patches one has all smooth estimates by local elliptic regularity. These are distinct from estimates through the edge.

## Scattering at the common disk

Write $C a=a+2iw|_I$. Since $\int_I\partial_\nu w\bar w$ is real, $\|Ca\|_2=\|a\|_2$. Solving with the opposite sign realizes every output. Green's formula without conjugation gives $\int_I b\,Ca=\int_I a\,Cb$ by cancellation of the symmetric volume form. This proves unitarity and bilinear reciprocity for both maps.

In applying this exterior argument to the central domain and the ball operators we call the truncation equation (DC4). More explicitly if $H$ is a Helmholtz germ in a ball $B_T$ enclosing the central obstacle, replace $p$ by $H$ on the truncation boundary. The form on functions zero on the obstacle is
$$
 \int(\nabla U\cdot\nabla\bar v-k^2U\bar v)-
 \int_{\partial B_T}\bar v\Lambda U
   =\int_{\partial B_T}\bar v(\partial_r H-\Lambda H).
$$
The trace and weak normal trace of the germ are bounded by $C\|H\|_{H^1(B_T)}$ in $H^{1/2},H^{-1/2}$ respectively. Subtract $H$ and continue the correction $W_b$ by the outgoing solution with the indicated trace, so the normal derivative matches. The energy bound and the bound of $W_b$ in $H^1$ on any fixed separated outer annulus are $C\|H\|_{H^1(B_T)}$, by the inverse and the free Green representation from the sphere. Call these bounds (DC5). No auxiliary volume load or central operator perturbation is in this notation.

### mirror-tunnel.md

## 1. Before the bore

Use $x$ normal to the mirror, $u=(y,z)$, $r=|u|$ and $M(x,u)=(-x,u)$. Write $A,B=MA$ for the material pair just before this operation. Let $E$ be the unbounded common fluid, $H$ the only bounded common fluid, $O=\mathbb R^3\setminus\bar E$, $G_A=\mathbb R^3\setminus\bar A$, and set
$$
   Q_\pm= O\cap G_A\cap\{\pm x>0\},\qquad
   I=\{x=0,\ r<a\},\qquad
   \Sigma_\pm=\partial E\cap\partial B\cap G_A\cap\{\pm x>0\}.
$$
Here $a$ denotes the **aperture radius**, unrelated to the satellite radius in helix-global.md. Thus $\Sigma_\pm$ are the two portions of the exterior screen across which the field for $A$ would have to glue to the exterior field. We distinguish these from the actual wall of $A$. The aperture $I$ is in $H$. The exterior plane $\{x=0,r>1\}$ lies in $E$.

Here are direct checks of the room decomposition. Initially the base is $f(u)<x<g(u)$ for $r<2$, as in mirror-tree.md. Its two rim radii are $a,1$, $g>|f|$, and $f<0$ just on $a<r<1$. Without the attachments the negative room consists over $r<2$ of the intervals
$$
     -g(u)<x<
     \begin{cases}
          0 & r<a,\\
          f(u) & a<r<1,\\
          -f(u) & 1<r<2 ,
     \end{cases}
$$
using the common endpoint values at $a,1$. This includes the negative part of the hidden fluid. It is connected by the positive lengths and the continuous midpoints. The sole alteration in this negative room from attaching the tree is a removed stem joining a disk of $\Gamma_-^0$ to a disk of the negative exterior face of $B$. Beyond that cut the tree is material of $A$ itself. The stem mantle in the room is a connected annulus, so the removal does not disconnect the room. Explicitly, a compact connecting path may first be made transverse to the mantle. Any portions in the removed part are replaced by paths on the open mantle, offset slightly to the surviving side. These detours use compact parts of the mantle away from the two endpoints. The same reasoning applies with the rounded joints.

On the positive side one has precisely
$$
                   Q_+=H_+ \ \dot\cup\ Q_{\rm sat},
             \qquad H_+=H\cap\{x>0\}.                             \tag{TU1}
$$
Indeed before attachments the positive room is $0<x<f$ over $r<a$. The mirror tree, now material of $B$, adds the part beyond its one exit through the **upper** wall of $A$. This part lies in $G_A$, has the topology of a thickened rooted tree with a cut across the stem, and is connected. Its outer wall is $\Sigma_+$, and its cut disk lies on $\partial A$ in the interior of $B$ except for the boundary circle. That circle is the additional exposed transverse crossing in $x>0$. Call the open cut disk $D_{\rm cut}$. On one side of it there is original $A$ material inside $B$, on the other $Q_{\rm sat}$. The tree outside that disk has no return into the old base or chamber. This proves (TU1). The screen $\Sigma_-$ is the old exposed negative $B$ face with the exit disk taken out. In particular $\Sigma_+$ was present already. The smooth symmetry-breaking deformations of mirror-tree.md with the stated clearances preserve this picture, by the common isotopy of the two walls or directly by keeping the stem normal collars and fixed separation margins. The later helical height controls act on a separate collar away from all the joints.

## 2. A core arc with just one interior crossing

Reserve angular sectors as follows. Take the original stem based over a compact subannulus of $a<r<1$ a positive distance from the two circles. In mirror-tree.md it can be taken close to one vertical fiber inside the overlap and up to its exit, except for short normal end pieces. Take those pieces so that the projection of the part from the root to the exit stays within a small sector and within this annulus. The fixed full angular chart used for subsequent height controls can be taken in a sufficiently thin radial collar at $r=1$, disjoint from the annulus. This choice uses just the base, before taking the remote cloud and tree thickness. The parts of the tree after the exit are in the old exterior and do not obstruct paths in the base interior.

Choose a point $P$ on the true positive half-cap $\Gamma_h$ of $A$ over $0<r<a$, strictly away from its edge. Pick a point $C$ on the upper boundary $x=-f>0$ of the **base** $B$ over the reserved annulus, at an azimuth different from the stem, away from the active collar, both rims and the attachment. This wall point is strictly inside $A$. In the graph geometry the relevant positive open regions are
$$
  \{|f|<x<g,\ r<1\}\quad\hbox{and}\quad
                  \{0<x<-f,\ a<r<1\}.                          \tag{TU2}
$$
The first is inside $A$ above the base $B$, and the second is their positive overlap. Use $P,C$ on the same meridian outside the stem sector. Enter the first region normally from $P$ into $A$, follow that region to the outside of $C$ and then pass normally through $C$ in the direction into $B$. There is such an arc because at intermediate radii the first interval has positive length, with a continuous midpoint, and the prescribed short normal end pieces lie strictly inside those intervals apart from their endpoints. Compact pieces of the midpoint path can be smoothed within the strict inequalities. In particular the passing of $r=a$ occurs away from $x=0$.

Inside the second region of (TU2) follow a compact path to the root of the positive mirror stem from within $B$. The region is connected by the same midpoint description over the annulus. At the root continue along the **interior** of the stem up to a point $P'$ at the center of $D_{\rm cut}$, crossing the wall of $A$ there normally into $Q_{\rm sat}$. To be explicit, the reflected edge tube in mirror-tree.md has a central line extended into the base $B$ at its attachment. A point slightly inside that attachment lies in the second interval region of (TU2). Its central continuation stays in $A\cap B$ up to the exit. There is a normal cylinder or normal-coordinate chart at the cut disk, with a small central cross-section strictly inside $B$ on both sides of the old $A$ wall. One may take the last short segment to be the central normal there. For a slightly perturbed disk use an interior point with the same clearance, adjusting that last segment. Endpoints and short normal pieces can first be prescribed with positive margins and the remaining arcs joined in the open regions. Polygonal approximation with vertices in sufficiently small open balls, followed by smoothing, yields an embedded path without self-intersections in three dimensions, keeping the prescribed pieces. For example nonadjacent segments of a finite polygon can be made pairwise disjoint by a generic small choice of the vertices. The parts in $B$ and outside $B$ meet only through the crossing at $C$.

All this can first be arranged on the elementary graphs, then transported by the small common isotopy of mirror-tree.md §4, with normal end adjustments in the three crossing charts. Equivalently the same strict margins permit choosing the arc after those deformations. The entire stem from its root through the cut was fixed before the final choice of the bore size. No clearance comparable to a length uniform over different clouds is required. Denote the arc from $P$ to $P'$ by $\gamma$. Its interior is in $A$, it starts in $G_B$, crosses $\partial B$ exactly once at $C$ and remains in $B$ thereafter. Extend it by a short normal segment past $P$ into $H_+$ and by another past $P'$ into $Q_{\rm sat}$. Both extensions are in $G_A$. Its compact extension lies in
$$
                  O\cap\{x>\eta\}
$$
for some $\eta>0$, because $P$ abuts only the old hidden chamber, the interior is in $A$, and the second end is strictly in $B$. It can be chosen a fixed positive distance from the entire controlling collar and the separate unused exterior collar.


## 3. Drilling and common-fluid topology

For $0<\tau\ll1$ take a smooth open tube of radius comparable to $\tau$ about the extended arc, using local product coordinates along it, capped within the two short extensions. Use boundary-normal coordinates of the relevant wall in each of the three crossing charts. There the tube may be taken to be the set of normal fibers over a surface disk of radius $\tau$. Smooth transverse frames and product charts can be joined along an interval. For instance take any smooth transverse frame along the arc orthonormal and tangent to the cross-section at the three normal crossings. Choose local coordinates on each wall with those first derivatives at the center. The difference between the corresponding tubular parametrizations and the frame parametrization has small first derivatives near each crossing after shortening the axial intervals and narrowing the tube. They agree on the central line if, in those intervals, it is parametrized by normal distance. Interpolating with cutoffs in the axial coordinate thus preserves an invertible differential after taking $\tau$ sufficiently small. Compact embeddedness away from these charts keeps all pieces disjoint except for their intended overlaps. The tube is contained in the reserved part of $O\cap\{x>\eta\}$, decreasing $\eta$ slightly if necessary. At the stem take $\tau$ much smaller than its fixed clearance to the outside of $B$.

Enlarge the own fluid $G_A$ by this tube. Round the union of the two **fluid** sets outward at $P,P'$ in small neighborhoods of the two circular seams, leaving the tube near $C$ unchanged. For example in signed distances negative on the two fluids replace the minimum by
$$
              \tfrac12(d_1+d_2-\chi(d_1-d_2))
$$
with a smooth even convex smoothing $\chi\ge|\cdot|$ equal to the absolute value outside a sufficiently small interval. Its gradient is a convex combination of transverse normals in each seam chart. In the two distance coordinates the rounded frontier is a smooth arc joining the two original half-axes. Use the unmodified union elsewhere. The rounding lies inside $G_B$ at the starting disk and inside $B$ at the terminal disk. It is local to the mouths, makes a single connected passage, and changes no part of the external screen.

Call the resulting fluid $\widehat G_A$, the complementary open material $\widehat A=\mathbb R^3\setminus\overline{\widehat G_A}$ and put $\widehat B=M\widehat A$. The frontier of $\widehat G_A$ is a smooth embedded two-sided surface. It is obtained from the old boundary sphere by deleting the interiors of two disjoint disks and inserting the connected annular mantle of the passage with its rounded rims. Thus the full new boundary is connected of genus one. The complementary side is bounded and is a connected open material. Indeed the old material minus the passage is path connected by the annular-frontier detour of §1, or by smooth separation since the new surface is connected and the fluid contains the unbounded side. It is nonempty by the positive clearances to unaffected parts. The smooth one-sided charts ensure $\widehat G_A=G_{\widehat A}$, and this own exterior is connected since the tube joins into the old fluid at both ends. Reflection gives all the same properties for $\widehat B$. The two changes have disjoint supports in opposite half-spaces. They leave positive overlap and positive material difference, for instance by keeping disjoint small test balls in the old open overlap and in the old open exclusive material away from the arc and its mirror. The same conclusion follows by the vanishing volume of the drilled sets as $\tau\downarrow0$ at this fixed assembly.

For the exact set argument let $D_\tau$ be an open passage region including both extensions and the rounding, so that
$$
             G_{\widehat A}=G_A\cup D_\tau,\qquad
             G_{\widehat B}=G_B\cup MD_\tau .
$$
One can use the tube plus the small rounding neighborhoods on the fluid side, keeping their closures inside the prescribed open sets at the mouths. Its intersection with $G_B$ is connected, consisting of the first segment up to the transverse cut at $C$, including its starting extension and rounding. Its other segment is inside $B$. In particular it is the first segment that joins $H_+$, not the entire tunnel. The new common fluid is exactly
$$
  E\ \cup\ H\ \cup\ (D_\tau\cap G_B)
                     \ \cup\ M(D_\tau\cap G_B).                  \tag{TU3}
$$
Here $D_\tau\cap MD_\tau=\varnothing$, and the two added pieces meet $H$ on opposite sides of $I$. Their closures are separated from $E$. Thus $E$ is unchanged and there is still exactly one bounded common-fluid component, obtained by enlarging $H$ by the two blind portions in (TU3). At $C$ the new intersection of walls is transverse, and with the normal charts it is orthogonal. This intersection circle and its mirror abut the **bounded** common fluid only. They supply no exposed-edge Cauchy condition. No port has been created on the plane and $I$ is the original positive-area aperture.


## 4. Rooms and invariant data

By (TU3) the filled set $O$ and its entire boundary are unchanged. There is a neighborhood of $\partial E$ on which neither material was changed. Thus the labels of the two exposed materials, all exposed crossing curves, their angles and jets, and the two open screens $\Sigma_\pm$ with their normals are unchanged. In particular
$$
       \widehat Q_-=Q_-,\qquad
       \widehat Q_+=H_+\cup D_\tau\cup Q_{\rm sat}.                \tag{TU4}
$$
These are exact set identities: intersect the expression for $G_{\widehat A}$ with the unchanged $O$ in the two half-spaces. The change to $B$ in $x<0$ does **not** remove points from $G_{\widehat A}$ there, and the added arm of the negative hidden fluid was previously already in $Q_-$. Both ends of $D_\tau$ have open overlaps with the indicated positive rooms. Thus the positive room is connected from $I$ through the full passage and through the stem to the actual satellite ends. Its portion beyond the new hidden crossing is in the **interior of the competing material**, still part of the own fluid of $\widehat A$. It is not common fluid there.

The operation replaces a small part of the old positive cap by a real passage. It keeps the actual aperture, without retaining the old cap disk at the mouth of the drill. The room boundary near $\bar I$ is unchanged and has the old smooth true $\widehat A$ wall, with the fixed angular edges on cutting by the plane. Each $\overline{\Sigma_\pm}$ is separated from $\bar I$. At the new hidden circles the artificial room boundary is the single smooth true wall. The other wall is immaterial to the definition $O\cap G_{\widehat A}$. At the old exposed circles the original transverse angles remain, including the stem exit. Smooth rounding at the two endpoints removes any new seam edges. Consequently the rooms are bounded Lipschitz domains, with identical local boundary charts off the new passage neighborhoods. In particular the usual screen and impedance arguments can use the original $I$ with its original normals.

For the specified fixed pure plane and frequency, write $Z$ for the exterior Dirichlet total of the filled obstacle with exterior $E$ as in ports.md. By uniqueness $\widehat Z=Z$. Consequently the **whole** datum $\beta_\pm=\partial_n Z|_{\Sigma_\pm}$, with $n$ directed from the chamber into $E$, is preserved. The variational spaces, form, source convention, trace on $I$, screen and its normal for the negative chamber have not changed. The Robin solution for each input $a_I$ is the same by uniqueness in the connected negative chamber. Therefore
$$
        \widehat\beta_\pm=\beta_\pm,\qquad
        \widehat C_-=C_-,\qquad \widehat T_-=T_- .                 \tag{TU5}
$$
This is equality of the negative operators on their complete input space, not only a finite measurement statement. It is asserted at **the same central heights** before and after drilling. It does not compare two independent changes of the exterior graph. In contrast, the positive solution now lives on the single enlarged domain in (TU4). It has the original input disk, the real positive $\widehat A$ wall and the exposed $\widehat B$ wall $\Sigma_+$. To restrict a putative match to the mixed domain consisting of the negative own fluid, $I$ and the positive room, impose the necessary zero on $\Sigma_+$ as well as the true zeros on the own wall. This uses equality on $E$ for the first of those conditions. No artificial zero may be put on a disk across the passage or on the hidden part of $\partial\widehat B$. Full derivative matching at $\Sigma_+$ remains an extra requirement.

## 5. Thin limit, perturbations and the original rim test

One may choose the rounded family with
$$
 G_A\subset G_{\widehat A},\qquad
 G_{\widehat A}\setminus G_A\subset
        \{X:\operatorname{dist}(X,\gamma)\le C\tau\}.             \tag{TU6}
$$
In fact the parts of the axial extensions well beyond the two original disks are already in $G_A$. Use smoothing of the distance minimum only within the seam charts at scale at most a small multiple of $\tau$. The fixed central arc has a tube of volume $O(\tau^2)$. For fixed outer geometry its closure, including its endpoints, lies in the interior of a fixed larger positive room made from $H_+,Q_{\rm sat}$ and a rounded bore of a small fixed radius. So all sufficiently small enlarged rooms fit in this one larger bounded Lipschitz domain and are identical off the $C\tau$ neighborhood of the arc. This also provides a fixed larger mixed domain upon adjoining $I$ and the negative own fluid. These facts justify use of a common ambient space and zero extensions for the variational comparison, without a uniform Lipschitz chart radius of the shrinking tube itself. In particular the old two components are included and their zero-trace functions extend by zero across their former Dirichlet disks. Compactness limits of the zero extensions vanish a.e. outside the two old pieces since the remaining core arc has volume zero. This support observation alone does not establish invertibility at a detached spectral value.

There is no need for a straight cylindrical patch on the finished own boundary. At fixed $\tau$ one can remove all infinitesimal rigid patches on the new portions by arbitrarily small smooth perturbations **outward from the fluid**, preserving (TU6). Use smooth normal displacements on the drilled boundary, pointing into the material, nonnegative and flat on the closed part of the old shared wall and on the new crossing circle. They are supported in the reserved interior region of $O$ at strictly positive $x$, within distance $C'\tau$ of the arc. Work in a sufficiently small relatively open neighborhood of zero in this closed cone of smooth functions, so that the surface is still embedded, and scale the value and derivative bounds with $\tau$ as needed at this fixed member. Compactness and the implicit function theorem maintain the transverse cut, with its location and jets fixed. To check density on a basic open patch in the changed part off the circle, first add a tiny nonnegative bump positive on a smaller subpatch. There the first jets at finitely many points can be varied freely on a sufficiently small open set. The determinant argument in mirror-tree.md §4 then realizes six independent rows $(n,X\times n)$ by arbitrarily small smooth changes preserving nonnegativity. More explicitly the possible rows at arbitrarily many points span $\mathbb R^6$, since independent small normal variations make any annihilating rigid field vanish on an open patch. Choose six distinct points and vary their jets independently. The determinant is real analytic in these first jets and is nonzero somewhere, so nonzero values are dense. Independent smooth bumps realize the variations. Intersect the resulting open dense requirements over a countable basis by Baire. Any open patch wholly on the untouched wall already has the original nonrotation property. The perturbation can be mirrored for the second body and need not affect any other component. The positive-room and common-fluid topology follows also along this small normal isotopy: near the fixed transverse cut choose the velocity tangent to the other surface by solving for the two prescribed scalar normal components, using its invertible normal Gram matrix. Away from the cut use the single-wall extension. Thus the old blind arm does not open through the side of the stem during the perturbation.

### rooms-oblique-cloud.md

Use $N=\lfloor C_0R\rfloor$ balls of fixed radius $a>0$ with centers $X_j=R t_j$, $1\le |t_j|\le 2$, $(t_j)_x\le-\delta$, where $C_0>0$, $\delta>0$ are fixed first. Include their reflected centers in the **index list** $(Y_i)_{i=1}^{2N}=(X_j,MX_j)_{j=1}^N$, in either ordering. Use the negative list for the own problem, and both lists for the filled exterior, before connection. For $i\ne j$ write $r_{ij}=|Y_i-Y_j|$ and $\omega_{ij}=(Y_i-Y_j)/r_{ij}$. Assume
$$
 \begin{split}
     \sum_{i\ne j}r_{ij}^{-2}&=O(1),\qquad
                     \sum_{i\ne j}r_{ij}^{-4}=o(1),\\
     \left\|\left[(1-\delta_{ij})
                  \frac{e^{ikr_{ij}}}{r_{ij}}\,g(\omega_{ij})\right]
                                    \right\|_{\ell^2\to\ell^2}&=o(1)
                         \qquad(g\in C(S^2)).
 \end{split}                                                      \tag{DC1}
$$
Diagonal entries are defined as zero. The second sum implies minimum separation tending to infinity. It suffices to check the last estimate for a uniformly dense countable family of $g$, by the first sum and the Hilbert–Schmidt norm. It also suffices to check direct and reflected lower-receiver blocks. The upper blocks follow by conjugating directions by $M$ and relabeling indices. In a reflected block the diagonal linking a ball to its own image must be included, but if omitted initially it has norm at most $\|g\|_\infty/(2\delta R)$ and contributes $O(N/(\delta R)^2)$ and $O(N/(\delta R)^4)$ to the sums. No quantitative rate of decay in the last estimate is assumed.

### focus.md

For completeness, the separation and cancellation assumptions are realizable without prescribing any extra illumination. Use $N=\lfloor C_0 R\rfloor$ independent draws from one fixed smooth probability density compactly supported on $1<|t|<2$, $t_x<-\delta$. Include the mirror images. In the following fourth-moment argument the labels refer to independent draws and the image group is $\{1,M\}$. Conditions of separation and square sums in (DC1) will also be called (F10), and the matrix condition (F11). Only existence of placements uses sampling. The estimates below apply to every sequence satisfying the stipulated bounds.

## 4. Why the same cloud has small interaction norm

For different independent labels the bounded density and integrability of $|s-t|^{-2}$ in three dimensions give an expected bound $O(N^2/R^2)$ for the sum of inverse squares, including all images. For the same label and distinct images the distances are at least $2\delta R$. Moreover the probability that any two distinct independent labels or their images are within $R^{1/5}$ in physical units is at most $C' N^2 R^{-12/5}=o(1)$. These facts imply the last two bounds of (F10) on an event of probability bounded away from zero with minimum separation tending to infinity, by fixing a sufficiently generous common bound for the inverse-square sum.

We prove (F11) in probability for any fixed smooth $b$. Treat one block from image $g$ to image $h$ at a time. Discard entries with the same independent label, a diagonal matrix of norm $O(1/R)$ or zero. For fixed small $\tau>0$ cut out all normalized distances $|h t_i-g t_l|<\tau$ with a smooth cutoff transitioning by $2\tau$. The discarded matrix has expected squared Hilbert–Schmidt norm at most $C_b\tau$ by integration of the same inverse square in a ball of radius $2\tau$. For the retained matrix $T_\tau$ consider
$$
  \|T_\tau\|^4\le\operatorname{tr}((T_\tau T_\tau^*)^2)
      =\sum_{i,j,l,m}(T_\tau)_{ij}
             \overline{(T_\tau)_{lj}}(T_\tau)_{lm}\overline{(T_\tau)_{im}} .
$$
Terms with repeated independent labels have sum of absolute values $O_\tau(N^3 R^{-4})=o(1)$. For four distinct labels use the product of the four fixed sampling densities. Apart from the factor $R^{-4}$ there are oscillatory integrals with fixed smooth compact amplitudes. Their phases are
$$
 k\big[ |h t_i-g t_j|-|h t_l-g t_j|
                     +|h t_l-g t_m|-|h t_i-g t_m|\big] .

$$
None can have a positive-measure critical set. In fact its mixed derivative matrix in $t_i,t_j$ comes from just the first distance and has rank two everywhere on the support, by the Hessian $(I-\widehat v\widehat v^T)/|v|$ of the norm. Near each critical point one first derivative therefore has a regular zero hypersurface containing the critical set. Delete an open neighborhood of the compact critical set of arbitrarily small volume by a smooth cutoff and integrate by parts off it. This proves that every integral tends to zero. The bound is identical for all distinct label choices, so their total expectation is $o(1)$ since $N^4/R^4$ stays bounded. Markov's inequality, first for fixed $\tau$ and then sending $\tau$ down to zero for the discarded part, proves the claim. There are only finitely many image blocks. 

Finally select a deterministic sequence by imposing the conclusion for the first $j$ members of a countable dense smooth family of direction functions with norm tolerance $1/j$ on successively large draws, as well as (F10). The intersection has positive probability by the preceding estimates. The fixed Hilbert–Schmidt bound from (F10) extends convergence to every continuous $b$ by uniform approximation.

### rooms-oblique-cloud.md, continued

Choose a fixed $r_a>a$ and let $\mathcal K$ be the Hilbert space of Helmholtz solutions in $H^1(B_{r_a})$ without a parity restriction. Given a local incident germ $G\in\mathcal K$, let $W_a(G)$ be the **outgoing correction** on $|\xi|>a$ with trace $-G$ at $|\xi|=a$. In this notation the subscript $a$ refers to the ball radius, and $W_b$ above is the central correction. To construct $W_a$, use the full-sphere version of (DC4) for the total in $a<|\xi|<r_a$, with $G$ in place of $H$ and no weak source or perturbation. The same energy proof applies. Subtract $G$ in the annulus, and extend the correction by the outgoing DtN at radius $r_a$. It has $H^1$ norm at most $C_a\|G\|_{\mathcal K}$ on any fixed annulus strictly exterior to $r_a$. This operator is valid also at interior Dirichlet eigenvalues of the ball.

For either exterior correction $W$, take a fixed radial cutoff $\chi$ equal to zero inside the truncation and one outside a slightly larger concentric sphere with transition in the free annulus. Extend $\chi W$ by zero on the inner side. The exact free-space identity on the outer side is
$$
     W=\Phi_k * F,\qquad
     F=-2\nabla\chi\cdot\nabla W-(\Delta\chi)W,\qquad
     \Phi_k(X)=\frac{e^{ik|X|}}{4\pi |X|}.                         \tag{DC6}
$$
Indeed $(-\Delta-k^2)\chi W=F$ on full space, including the annular transition, and the outgoing solution with this load is unique. Each source $F$ is supported in a fixed annulus and bounded in $L^2$ by (DC5) or its ball version. Denote the ball source map by $G\mapsto F[G]$. Its FF4 amplitude is
$$
               \int e^{-ik\omega\cdot\eta} F[G](\eta)\,d\eta .
                                                                    \tag{DC7}
$$
For $G=e^{ikd\cdot \xi}$ this is precisely $F_a(\omega;d,k)$. Neither (DC6) nor (DC7) changes the interior boundary conditions. The annular sources are mathematical representations only.

## 3. The interaction on the whole ball spaces

Use the Hilbert sum $\mathcal K_R=\ell^2(\{1,\ldots,2N\};\mathcal K)$. The off-diagonal transfer on these germs is
$$
      (\mathsf T_R\mathbf G)_i(\xi)
             =\sum_{j\ne i} W_a(G_j)(Y_i-Y_j+\xi)
                                     \qquad(|\xi|<r_a).
$$
The **exact** estimate is
$$
                      \|\mathsf T_R\|_{\mathcal K_R\to\mathcal K_R}
                                    =o(1).                        \tag{DC8}
$$
To prove this, for $\xi$ in that ball and $\eta$ in the fixed support of $F[G_j]$, the elementary expansion for $r\to\infty$ is
$$
   \Phi_k(r\omega+\xi-\eta)
       =\frac{e^{ikr}}{4\pi r}e^{ik\omega\cdot(\xi-\eta)}
                                  +O_{C^1_\xi}(r^{-2}).
$$
The error is uniform in the offsets and direction by expanding the distance around $r$ and differentiating. It also holds for any fixed larger observation ball and fixed derivative order there. Use the continuous family of bounded operators on $\mathcal K$
$$
      \mathsf A(\omega)G(\xi)=
        \frac{e^{ik\omega\cdot\xi}}{4\pi}
                 \int e^{-ik\omega\cdot\eta} F[G](\eta)\,d\eta .
$$
Continuity in operator norm follows from the fixed supports and the $L^2$ bound on $F[G]$. By (DC6) the $(i,j)$ entry of $\mathsf T_R$ differs from $e^{ikr_{ij}}\mathsf A(\omega_{ij})/r_{ij}$ by an operator of norm at most $C r_{ij}^{-2}$. Any matrix of such errors has operator norm at most $C(\sum_{i\ne j}r_{ij}^{-4})^{1/2}$, by comparison with the scalar matrix of entry norms.

For each $\eta_0>0$ approximate $\mathsf A(\omega)$ uniformly to within $\eta_0$ in operator norm by a finite sum $\sum_\beta g_\beta(\omega)\mathsf A(\omega_\beta)$ using a partition of unity on the sphere. The approximation error in the matrix is bounded by $\eta_0(\sum_{i\ne j} r_{ij}^{-2})^{1/2}$. Each term of the finite sum has matrix norm bounded by the product of the corresponding scalar norm in (DC1) and $\|\mathsf A(\omega_\beta)\|$. This follows by factoring the scalar matrix tensored with the identity on a Hilbert space and the same operator on each component. Thus the limsup of the norm is $O(\eta_0)$ for every $\eta_0>0$, proving (DC8). There is no truncation of the spherical response or assumption that a monopole describes the isolated ball.

Define $\mathsf C_R$ by summing $W_a(G_i)(X-Y_i)$ in $B_T$, and $\mathsf D_R$ by taking $W_b(H)(Y_i+\cdot)$ on each receiving ball. Then
$$
   \|\mathsf C_R\|+\|\mathsf D_R\|\le C\sqrt{2N}/R=O(R^{-1/2}) .   \tag{DC10}
$$
Indeed each individual transfer uses (DC6) with kernel and first derivatives bounded by $C/R$ on bounded supports and observation volumes. Sum by Cauchy–Schwarz toward the center and use the square sum toward the balls. These estimates and (DC8) are unchanged on sublists. We call the coupled equations displayed with (Y15) the system (DC11).

Here is the capacity calculation for the connection limit, also used in the affine estimate. The full Dirichlet energy form is on the subspace of $H^1$ on the large ball obtained by zero extension into the solid and with the exact sphere condition in the form (DC4). Its real part bounds the squared $H^1$ norm up to a compact volume and trace remainder. For a fixed finite union of smooth arcs the volume of a distance-$t$ tube is $O(t^2)$ by covering each arc by $O(1/t)$ balls. A cutoff zero at distances up to $C'\rho$ and one from $\sqrt\rho$ on can vary affinely in log distance between the two. The integral of its squared gradient is $O(1/|\log\rho|)$ by summing dyadic shells. Multiplication by this cutoff approximates bounded $H^1$ tests strongly, and arbitrary tests follow by truncation of real and imaginary parts and diagonal choice. Thus all limiting tests can be recovered in the shrinking-connection spaces. Conversely all weak limits are zero inside the original material. These are the comparison and compactness steps denoted by (TS1)–(TS3) below.

### helix-global.md

## 1. Result

Use focus.md and rooms-oblique-cloud.md, with $N$ denoting the number of **negative** satellites. Thus the complete list of $2N$ centers contains $X_j$ and $M X_j$ for $1\le j\le N$, $x(X_j)\le-\delta R$, $R\le |X_j|\le2R$, $N\asymp R$. Assume (DC1). The actual material $A$ has only the negative satellites. Use mirror-tree.md with a single stem exit, the unchanged hidden chamber, and sufficiently thin connections at each fixed finite configuration. Take fixed smooth central bodies as there, including the outer graph and the exit chart, and allow all sufficiently small central controls in the reserved collar. Smallness for the central controls here can be taken in $C^2$ independently of $R$. Use the exact pure incident plane. Take any fixed ball radius $a>0$, including one at which $k^2$ is an interior eigenvalue. 

Write $Q^{\rm sat}$ for the positive reflected appendage outside $A$, $S^{\rm sat}$ for its wall exposed to $E$ away from the cut, $\beta^{\rm sat}$ for the **true filled-envelope** pressure there, and $n$ for the direction from this appendage into $E$. The infimum below allows the entire complexified Dirichlet eigenspace at $k^2$ in this appendage (the zero space when off spectrum). There is $c>0$ such that
$$
  \inf_w\|\partial_n w-\beta^{\rm sat}\|_{L^2(S^{\rm sat})}
                                                  \ge c\sqrt N . \tag{Y13}
$$
It suffices to take subsets on the satellite ends strictly away from all ports. On the same sequence, for every smooth observation weight $\psi$ on $S^2$,
$$
  \frac1N\int_{S^2}\psi |F_A-F_{MA}|^2\,d\omega
               \ \longrightarrow\ 2\int_{S^2}\psi |F_a|^2\,d\omega ,
                                                                    \tag{Y14}
$$
where $F_a$ is the FF4 scattering amplitude of one ball at the origin for the prescribed plane. In particular every fixed open observation patch sees a discrepancy of order $\sqrt N$ in $L^2$. These are assertions on the true fields, with no division by the focusing gain.

For each $R$ first take connections sufficiently thin, then optional smooth perturbations sufficiently small for that fixed configuration, including removal of all rotational patches. Thresholds can be chosen for the whole allowed central control ball. In (Y14) make errors from connections and perturbations $o(\sqrt N)$, for example at most one in unscaled $L^2$.

## 2. The extra room and the reference pressure

In the positive half-space the original $A_0$ is unchanged by the attachment. The protrusion of $B=MA$ beyond this part of $A_0$ is joined to its old material inside $A_0$, crossing the exposed positive boundary of $A_0$ in just one disk of the stem section. The exterior part of the tree has no other contact. Thus the portion outside $A_0$ is a full **separate component** of $O\cap G_A$, closed off at the inside end by that disk on the real wall. This follows also by tracing the path argument for $E$ in mirror-tree.md §3. The puncture at the crossing is not an opening from this component to $I$. A putative matching total has zero trace on the disk by the real condition and on the remaining face by equality on $E$. Hence its restriction is among the $w$ of (Y13) and has precisely the pressure $\beta^{\rm sat}$. The central input $a_I$ at $I$ does not appear in this additional equation. Conversely we do not assert that (Y13) is a test of $T$ on the original negative face alone.

For an isolated ball let $q_a$ be the true total pressure and let $P_a$ be the complex space of all outward pressures of its Dirichlet modes at $k^2$. The pressure $q_a$ is outside $P_a$. Otherwise gluing an interior mode to that total with matched trace and pressure produces an entire Helmholtz solution equal to the plane plus an outgoing field. The correction is an entire outgoing solution, hence zero by the imaginary flux and Rellich. The plane does not vanish on the sphere. Both the pressure and the mode traces are real analytic as functions on the sphere. One elementary justification uses separation of variables. The interior modes involve only finitely many angular degrees by their Rayleigh quotient. For the plane the regular coefficients are the spherical Bessel factors $4\pi \mathrm i^l j_l(kr)$ times spherical harmonic evaluation at the incident direction. This expansion follows by the Legendre projection and integration by parts using Rodrigues' formula. At fixed radius the integral after $l$ integrations is bounded by $C(ka)^l/(2^l l!)$, with the same bound times a polynomial in $l$ for its first radial derivative. The scattered derivative at the sphere multiplies the negative value by the outgoing DtN coefficient growing at most linearly by the spherical calculation at the start of the proof. These series are analytic on the sphere, for example using the addition formula and the at-most-exponential growth of Legendre polynomials on a fixed complex neighborhood from their recurrence.

Consequently on each hemisphere $D$ of the sphere
$$
          \operatorname{dist}_{L^2(D)}(q_a,P_a)\ge c_a>0 .
$$
The bound is uniform in its pole. Indeed restriction to $D$ is injective on the finite-dimensional span including $q_a$, and the associated Gram matrices vary continuously over the compact pole set by dominated convergence. Choose on each reflected ball the hemisphere away from its terminal contact. We can keep a whole surrounding free margin at fixed $R$ before thickening the tree. Denote their disjoint union by $D_R$.

## 3. Scattering before the connections

First work with the disconnected cloud, for either the actual own problem (negative balls only) or the filled-envelope problem (both lists). Their central problems are the exterior Dirichlet problems of the original body and of the original filled envelope, respectively. The latter may have a Lipschitz rim. Both exteriors are connected. On a fixed truncation with full spherical radiation map, the same coercive shift, compactness and imaginary flux proof as (DC4) gives the bounded central response (DC5) without mirror parity. Small central graph perturbations in the own problem are covered by its inverse series in fixed coordinates. The protected inner collar controls on the negative wall inside the overlap leave the envelope unchanged. More generally one may keep the central domains in a compact family of bi-Lipschitz charts continuous in $W^{1,\infty}$ with connected exteriors. This includes closures of sufficiently small central $C^2$ graph balls in $C^1$ fixing the crossing and its first jet. For the folded choice of graph on either side of the circle use separate vertical charts in the sectors or a cutoff leaving the opposite side alone, with derivative cost bounded by the inverse distance to the circle and compensated by the vanishing height. Small changes in these charts give small changes of the weak form. Thus there is a common bound on the inverses.

For either list write $\mathbf G$ for the germs incident on each ball including secondary illumination and $H$ for the corresponding incidence at the center. Equations (DC6)–(DC11) work without the even subspace. Submatrices of the full transfer satisfy the same bounds. Explicitly the coupled equations at unit plane and zero auxiliary load give
$$
 H=p+\mathsf C_R\mathbf G,\qquad
 (1-\mathsf T_R)\mathbf G=\mathbf p+\mathsf D_R H,\qquad
       \mathbf p_j(\xi)=p(Y_j)p(\xi).
$$
Here $\|\mathsf C_R\|+\|\mathsf D_R\|=O(R^{-1/2})$, $\|\mathsf T_R\|=o(1)$. These follow by the separated outgoing kernel estimate, the finite operator-valued partition in (DC8) and (DC1). Eliminating one block gives
$$
 \|H\|_{H^1(B_T)}=O(1),\qquad
                  \|\mathbf G-\mathbf p\|_{\ell^2(\mathcal K)}
                                                    =o(\sqrt N). \tag{Y15}
$$
The norm is the Hilbert direct sum of the actual complex germ spaces. The estimates are uniform in the stated central family. Superposition solves the exterior problem by the exact zero traces and radiation, so (Y15) is not a one-scattering approximation.

For the envelope the map from a ball's incident germ to its total pressure is bounded into $L^2$ by the fixed-ball solution bound, smooth-wall $H^2$ regularity on a smaller annulus and the trace theorem. Thus on $D_R$ before connecting, the envelope pressure differs in $L^2$ by $o(\sqrt N)$ from the direct sum of $p(Y_j)q_a$ over the reflected balls, in their translated coordinates. Its distance from the sum of the translated $P_a$ restricted to those hemispheres is at least $(c_a-o(1))\sqrt N$ by §2.

## 4. Passage to actual material and arbitrary resonances

At fixed finite $R$ the tree connections on either side are supported in shrinking neighborhoods of fixed finite unions of smooth curves. The actual own exterior and the filled exterior in the truncation are obtained by removing these additions, with zero Dirichlet data. In the filled exterior the stem portions inside the original filling do not enter. The same capacity argument as (TS1)–(TS3) applies with full outer sphere and zero extension, even at the meeting circles. In detail, the fixed truncation gives a compact lower-order remainder for the real part. Cutting off at distance $\lesssim\rho$ from the tree costs $O(1/|\log\rho|)$ in squared gradient by the dyadic-shell estimate, with the cutoff one past $\sqrt\rho$. Bounded tests approximate all tests by truncation. Thus a weak limit of solutions satisfies the correct limiting problem by using the approximating tests. A normalized blow-up would give a weakly zero sequence and contradict the compact remainder estimate. Testing against the solutions and strong approximants to the limit gives strong convergence from that estimate. This also proves uniformity on the central family by extracting a convergent subsequence of its charts supported away from the tree, with the forms converging in norm there. We obtain convergence of the actual far fields by the free-annulus representation and of the envelope derivatives in $L^2(D_R)$ by local smooth regularity on the fixed unchanged wall.

Now extend by zero any family of modes in $Q^{\rm sat}$ normalized to unit volume $L^2$. Its gradient norm is $k$ and it has a strongly $L^2$ convergent subsequence in a fixed enclosing ball as $\rho\downarrow0$. The limit is supported in the reflected closed balls up to a null set, since the remaining tree tends to finitely many curves. It belongs to the direct sum of $H^1_0$ on the balls by the trace theorem and solves the eigen-equation in each by interior tests. It has norm one. Its pressures on $D_R$ are the strong limits of the respective pressures by uniform local smooth-wall estimates on slightly larger unchanged patches. Those limiting derivatives cannot all vanish by Cauchy uniqueness. In particular there is a positive lower bound for the pressure norm of every such normalized mode on $D_R$ for sufficiently thin connections at fixed $R$.

If the asserted lower bound with $c=c_a/2$ failed on $D_R$ along arbitrarily thin connections at a fixed sufficiently large $R$, the candidate pressures would be bounded there. Hence the modes have bounded volume norm by the preceding argument. Taking a subsequence as above contradicts the disconnected estimate of §3. This proves (Y13) including at resonances and without a multiplicity bound. After connecting, take additional smooth perturbations small in fixed charts. The same proof for perturbations tending to zero uses pullback on the fixed Lipschitz domains, compactness of bounded eigenfunctions, and boundary regularity on the selected smooth patches. Geometry changes and surface densities there tend to their original values in smooth norms. Thus one can retain $c=c_a/4$. At the stem cut keep the orthogonal models or use changes flat there to preserve the corner chart. Central changes in the reserved neighborhood are independent of this cut. The pressure is used only on compact smooth pieces. If taken on the whole exposed part, its $L^2$ norm dominates those pieces (or use the extended norm). This argument does not assume a uniform spectral gap or convergence of eigenvalue multiplicities.

## 5. The missing far field

For germs $g_j$ on the translated balls let $D(g_j)$ be their isolated scattered amplitudes at the local origin, bounded in each fixed $C^l(S^2)$ by (DC6)–(DC7). For the full $2N$ list put
$$
         \mathcal D\mathbf g=\sum_j e^{-ik\omega\cdot Y_j}D(g_j)(\omega).
$$
For any fixed smooth $\psi$ we claim
$$
 \int\psi|\mathcal D\mathbf g|^2
       =\sum_j\int\psi |D(g_j)|^2+o(1)\|\mathbf g\|^2.             \tag{Y16}
$$
For two distinct indices the angular integral has oscillation $e^{ikr\omega\cdot v}$ with $r=r_{ij}$ and $v$ the appropriate signed unit direction. For a smooth amplitude $b(\omega)$ write $B(t)$ for its integral over azimuth at latitude $\omega\cdot v=t$. The area element is $dt\,d\ell$. Two integrations by parts in $t$ give
$$
    \int e^{ikr\omega\cdot v}b(\omega)d\omega
       =\frac{2\pi}{ikr}\big(e^{ikr}b(v)-e^{-ikr}b(-v)\big)
                                   +O_k(r^{-2}\|b\|_{C^6}).
$$
The uniform $C^2$ bound on $B$ up to the endpoints follows by Taylor expansion in tangent Cartesian coordinates through degree five with differentiated remainders. Odd powers average to zero, and the other terms there are polynomials in $1-t^2$.

Apply this to $\psi D(g_i)\overline{D(g_j)}$. The remainder matrix sums to $o(1)\|\mathbf g\|^2$ by the fourth-power sum in (DC1). The leading terms are bounded sesquilinear forms on pairs of germ spaces continuous in $v$ in operator norm. Approximate each by a finite partition of unity in $v$ with constant form values on its sample points, as in (DC8). The error is bounded by the uniform approximation error times $(\sum r_{ij}^{-2})^{1/2}\|\mathbf g\|^2$. Each fixed summand has norm tending to zero by (DC1), the tensor product bound and complex conjugation for the negative exponential. This proves (Y16).

In particular $\mathcal D$ is uniformly bounded into $L^2$. Before connecting, the central amplitude is bounded by (Y15) and the fixed central free-annulus representation. The incident germs on the negative balls can be replaced by $\mathbf p$ at a total $L^2$ amplitude cost $o(\sqrt N)$ by (Y15)–(Y16). The same applies to the reflected body on the positive balls. Their difference therefore has, up to that error, the representation $\mathcal D\mathbf g$ with $g_j=p(Y_j)p$ on the negative list and its negative on the reflected list. The diagonal in (Y16) is exactly $2N\int\psi |F_a|^2$. Passing to the actual connections and smooth changes by §4 proves (Y14). The diagonal limit is positive on any open patch by analytic continuation and nonvanishing of the ball scattering, the latter following from Rellich and the nonzero incident trace. This proof tests the exact plane and both full outgoing fields, not only the even mixed experiment.

The bound also forbids using these remote ends at a sequence of resonant radii **fixed in advance of the cloud limit** to cancel the global cost. It has no asserted uniformity as the isolated radius, central body size or the gain parameter in the density design varies with $R$. In particular the angular aperture estimate does not use any inverse bound on testing (8) on a small near-field patch. Neither (Y13) nor (Y14) is an affine non-controllability assertion about arbitrary velocities in (10).

### rooms-tunnel.md

## 1. Geometric inputs and conclusions

Use the positive half-space $x>0$. Denote by $D$ the original positive half of the hidden chamber with planar port $I$ and smooth wall $\Gamma_h$ off $\bar I$. Denote by $S$ the **fixed** positive satellite component of the old filled-envelope difference, not the reflected half of the hidden chamber. These are bounded Lipschitz domains with disjoint closures, $D$ connected, $S$ disjoint from the mirror plane. The boundary of $S$ comprises the cut disk $D_{\rm cut}$ on a true $A$ wall and the entire exposed $B$ wall $\Sigma_+=\Sigma^{\rm sat}$ of the protruding tree. Their common edge is a transverse smooth circle. We use
$$
                           \lambda_1^D(S)> k^2 .                  \tag{TN1}
$$
Here $\lambda_1^D$ is the ordinary full Dirichlet eigenvalue. This is a proved choice at the earlier scale, not a hypothesis on an unspecified geometry. With fixed finitely many balls of radii $a_j$ satisfying $k\max a_j<\pi$, the thin tree limit is $\min_j\pi^2/a_j^2$, as follows. Indeed, before the optional perturbations, the protruding tree contains the open reflected balls and differs from their closures only in a shrinking neighborhood of a fixed finite union of curves. Zero extensions of normalized ground states are compact in $L^2$ on a fixed ambient ball. Their limits are supported in the balls up to a null set and have zero traces on their spheres. The variational lower bound and inclusion upper bound give the limit. At a fixed small thickness the strict gap persists under sufficiently small smooth wall perturbations by pullback of the Rayleigh quotient. No tree radius is subsequently sent to zero simultaneously with the passage radius.

Let $D_\epsilon$ be the connected **positive** room after drilling, as constructed in mirror-tunnel.md. In this note the small parameter $\epsilon$ is the passage radius. The following are the precise geometric inputs used.
 
* $D_\epsilon$ is a bounded connected Lipschitz domain contained in one fixed large upper half-ball. It meets the plane only on $\bar I$ and is unchanged near $\bar I$. Its boundary off $I$ carries zero Dirichlet data, including the whole exposed $\Sigma_+$. Near $\overline{\Sigma_+}$ it agrees with $S$ in a fixed neighborhood, since the terminal disk of the passage lies strictly inside $D_{\rm cut}$.
* The new fluid is obtained by drilling and smoothing the mouths. The limit away from the passage is $D\cup S$. Precisely, off an $O(\epsilon)$ neighborhood of a fixed finite smooth arc $K$ including its endpoints, the domains coincide with $D\cup S$. The arc joins the open $\Gamma_h$ to the interior of $D_{\rm cut}$, away from all edges. It is separated from $\bar I$, and has positive clearance from the two old closed rooms on a fixed interior subarc. No cuts are imposed on the new fluid where it crosses the mirror material. No additional opening to either hemisphere is made.

The following quantitative refinements use two elementary extra features of a usual smooth drilling.

* For the improved port rate take outward smoothing of the added **fluid**, so $D\subset D_\epsilon$ and the old wall $\Gamma_h$ opened into $D_\epsilon$ is contained in a surface patch of area $O(\epsilon^2)$ at the entrance. No monotonicity across different radii is required.
* For the exponential bound take a fixed segment of positive length inside the passage with a smooth arclength coordinate, in fixed tubular coordinates, on which the fluid is contained in cross sections of radius $C\epsilon$ with Dirichlet lateral walls. A cross cut separates the two sides, the distal side containing $S$ away from its mouth. A straight tube there suffices. A smooth tubular piece about a fixed embedded arc works as well. Only a fixed interior segment is needed. The two end roundings and the remote balls are outside it.

The convergence assertions of §§2–3 need only the first pair of inputs. This separation of hypotheses avoids using a rate at an unverified neck.

For $b\in L^2(I)$ solve on $D_\epsilon$
$$
 (\Delta+k^2)w_\epsilon=0,\qquad
      w_\epsilon=0\text{ on }\partial D_\epsilon\setminus\bar I,
       \qquad (\partial_n-i)w_\epsilon=b\text{ on }I .             \tag{TN2}
$$
Use the outward normal of the positive room, so $n=-e_x$ on $I$, and $n$ points into the unbounded common exterior $E$ on $\Sigma_+$. Denote by $w_0$ the same port solution in $D$, extended by zero on $S$. Write
$$
       C_{+,\epsilon} b=b+2i\,w_\epsilon|_I,\qquad
       T_{+,\epsilon} b=\partial_n w_\epsilon|_{\Sigma_+}.
$$
In particular the positive map to the exposed satellite faces is a derivative, not a Dirichlet trace. Use $C_{+,0}$ on $D$ alone. Extending all solutions by zero in the upper half-ball off their fluid, we prove
$$
 \begin{split}
 \|w_\epsilon-w_0\|_{L^2(I)\to H^1}&=o(1),\\
 \|C_{+,\epsilon}-C_{+,0}\|_{L^2(I)\to L^2(I)}&=o(1),\\
 \|T_{+,\epsilon}\|_{L^2(I)\to L^2(\Sigma_+)}&=o(1).
 \end{split}                                                        \tag{TN3}
$$
The first line denotes the norm of the linear solution difference. In fact, with the two respective quantitative features above,
$$
 \begin{split}
 \|w_\epsilon-w_0\|_{L^2(I)\to H^1}&\le C\epsilon^{3/2},\\
 \|C_{+,\epsilon}-C_{+,0}\|_{L^2(I)\to L^2(I)}
                                      &\le C\epsilon^3,\\
 \|T_{+,\epsilon}\|_{L^2(I)\to L^2(\Sigma_+)}
                                      &\le C e^{-c/\epsilon}.
 \end{split}                                                        \tag{TN4}
$$
All constants here may depend on the one fixed apparatus and the selected fixed passage path. The entire positive exposed wall, including approach to the cut circle, is covered in the last lines. The same estimates with the original $T_-$ and $C_-$ have the consequence for the true plane-wave budget below.

## 2. Uniform weak inverse and norm convergence

Choose one fixed large half-ball $B^+$ containing the closures up to its flat boundary and with margin from its outer hemisphere. Let
$$
      V_\epsilon=\{u\in H^1(D_\epsilon):
                    u|_{\partial D_\epsilon\setminus\bar I}=0\}.
$$
Extension by zero belongs to $H^1(B^+)$ and preserves the norm. Indeed the distributional first derivatives within the open half-ball acquire no jump across zero-trace faces. The port is on the boundary of that half-ball and is not crossed by the extension. In particular the trace to $I$ has uniform $L^2$ bound and is compact on bounded sets of these extensions by the fixed-domain trace theorem. Use the corresponding $V_D$ on $D$. The form is
$$
   \mathfrak a_\epsilon(u,v)=
      \int_{D_\epsilon}(\nabla u\cdot\nabla\bar v-k^2u\bar v)
                           -i\int_I u\bar v .
$$
The right side in (TN2) is $\int_I b\bar v$. For each fixed positive $\epsilon$ the form is Fredholm of index zero on $V_\epsilon$: subtract a compact volume and trace term from the positive $H^1$ form. For a null solution the imaginary identity forces zero trace on $I$ and then zero normal data on its interior. Zero extension through an interior port patch and continuation in the connected domain give uniqueness. The same argument works on $D$. No spectral assumption on $D$ itself is used.

We claim the uniform estimate
$$
       \|u\|_{V_\epsilon}\le C
           \|\mathfrak a_\epsilon(u,\cdot)\|_{V_\epsilon^*}
                      \qquad(\epsilon\text{ sufficiently small}). \tag{TN5}
$$
Otherwise take $\epsilon\downarrow0$ and normalized $u_\epsilon$ in $H^1$ with dual residual tending to zero. Up to subsequences the zero extensions converge weakly in $H^1(B^+)$, strongly in $L^2(B^+)$ and strongly in $L^2(I)$ to a limit $u$. Off $\bar D\cup\bar S\cup K$ the extensions vanish eventually on every compact set. The arc $K$ has volume zero, so $u=0$ almost everywhere outside the old rooms. The restrictions satisfy $u_D\in V_D$ and $u_S\in H^1_0(S)$ by equality of the inner and outer traces on their interior Lipschitz faces, since the closures are separated.

For testing the limiting equation one may take smooth interior tests in each room and smooth tests reaching the open port away from the rim. The latter tests are extended into a neighborhood contained in the old and new fluid up to the port. These tests pass to the limit and are dense in $V_D$ and $H^1_0(S)$ respectively. Here are details if a mouth rounding has removed part of an old room near its boundary. First truncate a test function in value. Near the smooth rim of $I$ use a cutoff between distances $\eta^2,\eta$ with logarithmic transition. Its squared gradient has integral $O(1/|\log\eta|)$ in the three-dimensional tube. Multiplication thus converges in $H^1$ for bounded tests and then by approximation for general tests. Away from the rim use a partition. At the Dirichlet boundary, zero-trace tests are approximated from the interior by the $H^1_0$ density theorem on Lipschitz charts. On the open port use reflection and smoothing. Thus limiting tests avoid both drilling endpoints. Equivalently in the outward case extend the old mixed test functions by zero across the old Dirichlet faces.

Consequently $u_D$ solves the homogeneous port problem and $u_S$ the full Dirichlet problem at $k^2$. Both vanish by uniqueness and (TN1). The real part tested with $u_\epsilon$ then gives
$$
          \|\nabla u_\epsilon\|_2^2
                     = k^2\|u_\epsilon\|_2^2+o(1)\longrightarrow0 ,
$$
contradicting the unit norm. This proves (TN5), including for compact divergence loads.

Next take **arbitrary** $\epsilon_j\downarrow0$ and unit-ball inputs $b_j$ in $L^2(I)$. Pass to a subsequence $b_j\rightharpoonup b$. By (TN5) and the same compactness and testing, $w_{\epsilon_j}(b_j)$ converges weakly in the fixed energy space and strongly on the port and in volume $L^2$ to the zero extension of $w_0(b)$. Taking real parts in the equation gives
$$
       \|\nabla w_{\epsilon_j}(b_j)\|_2^2
          =k^2\|w_{\epsilon_j}(b_j)\|_2^2
                    +\Re\int_I b_j\overline{w_{\epsilon_j}(b_j)} .
$$
The right side converges to the corresponding quantity at $b$ by strong trace convergence and weak input convergence. Thus the gradients converge strongly too. On the fixed domain the identical compact trace and energy argument gives $w_0(b_j)\to w_0(b)$ in $H^1$. This subsequence property for every unit-ball sequence proves the first **operator norm** limit of (TN3), which immediately gives the second. Pointwise convergence at each separately chosen input would not suffice for this assertion.

In particular
$$
       \sup_{\|b\|_2\le1}
                \|w_\epsilon(b)\|_{H^1(S\cap D_\epsilon)}=o(1).    \tag{TN6}
$$
No interface condition is imposed across the open passage through the old cut disk. The surviving disk portion on the actual wall retains its Dirichlet condition. Estimate (TN6) comes from the limit and the gap.

## 3. The pressure on the whole cut-tree wall

We first prove the following estimate on the **fixed** $S$, with its smooth walls meeting transversely along the cut circle:
$$
         \|\partial_n u\|_{L^2(\partial S)}
                \le C_S\|\Delta u\|_{L^2(S)}
       \qquad(u\in H^1_0(S),\ \Delta u\in L^2(S)).                 \tag{TN7}
$$
Locally at that circle $S$ is the intersection of two smooth sublevel sets $F_1<0,F_2<0$ with independent gradients. One is the interior of the reflected solid, the other the exterior side of the original solid. A smooth vector field $B$ defined near $\bar S$ can be chosen with $B\cdot n\ge c>0$ on each smooth face up to the circle. Indeed near each point of the circle take a constant vector with positive products against both outward normals, possible by independence. On single-face patches use a strictly outward vector there. A partition of unity retains both strict inequalities on the appropriate faces and, locally at the circle, on the two continued normals in a small neighborhood.

For a self-contained justification of the multiplier through the edge, round the corner inward using
$$
              \frac12\big(F_1+F_2+\chi_\eta(F_1-F_2)\big)<0
$$
near the circle. Here $\chi_\eta$ is convolution of the absolute value with a smooth even probability density supported in $(-\eta,\eta)$. It equals the absolute value off that interval, lies above it and has derivative of modulus at most one. Use the signed distances of the two smooth sheets as defining functions in a common small tubular neighborhood. The changed zero level is confined to $O(\eta)$ of the circle by independence of the gradients. There it is smooth, with gradient a nonvanishing convex combination of the two gradients. It agrees seamlessly with the old zero set outside that region. This gives smooth domains $S_\eta\subset S$ containing every fixed compact interior subset eventually. They have $B\cdot n_\eta\ge c'>0$ uniformly. The rounded boundary within distance $O(\eta)$ of the circle has area $O(\eta)$, for instance in coordinates $(F_1+F_2,F_1-F_2,\text{arclength})$ using the graph with slope bounded by one.

Solve $\Delta u_\eta=\Delta u|_{S_\eta}$ with zero Dirichlet data. Poincaré by zero extension in a fixed large ball gives $\|u_\eta\|_{H^1}\le C\|\Delta u\|_2$. On this smooth domain use the divergence of
$$
    2\Re[(B\cdot\nabla\bar u_\eta)\nabla u_\eta]
                                   -B|\nabla u_\eta|^2 .
$$
Its volume integral is at most $C(\|\nabla u_\eta\|_2^2+\|\nabla u_\eta\|_2\|\Delta u\|_2)$ by the equation, while the boundary integral equals $\int_{\partial S_\eta} (B\cdot n_\eta)|\partial_{n_\eta}u_\eta|^2$. Smooth domain regularity or smooth approximations of the load justify the identity. This uses no uniform second-derivative bound on the changing domains.

The zero extensions converge weakly in $H^1_0(S)$ to $u$ by testing on compact interior subsets and uniqueness of the Poisson problem. On every compact smooth subpatch off the circle the normal traces converge weakly in distributions by Green's formula and the uniform $L^2$ bound. Exhaust both open sheets and use weak lower semicontinuity to obtain the bound in (TN7). To see that it represents the entire weak normal, use arbitrary smooth ambient tests in Green's formula on $S_\eta$. The integral over a boundary strip of width $\delta$ at the circle is $O(\sqrt\delta)$ uniformly for small $\eta<\delta$, by the area bound and the multiplier estimate. Send $\eta$ to zero, then $\delta$ to zero. The volume terms converge by weak energy convergence and the load convergence. This excludes an additional edge distribution, and density gives the weak identity.

Choose a fixed smooth cutoff $\chi$ equal to one near $\overline{\Sigma_+}$ and vanishing near the center of $D_{\rm cut}$ and the passage mouth, with the part of its support on $S$ contained in a region where the old and new domains agree. Here the **whole** crossing circle is included in the region of agreement. Then $u=\chi w_\epsilon$ on $S$, taken zero where the cutoff vanishes, belongs to $H^1_0(S)$ and
$$
       \Delta u=-k^2\chi w_\epsilon+2\nabla\chi\cdot\nabla w_\epsilon
                                      +(\Delta\chi) w_\epsilon .
$$
By (TN6) the $L^2$ norm of this right side tends uniformly to zero for unit inputs. Apply (TN7). Its normal on $\Sigma_+$ is the actual outward normal pressure of $w_\epsilon$ measured into $E$. This proves the last line of (TN3), with no loss at the cut circle.

## 4. Quantitative change of the port operator

Suppose the old fluid $D$ is retained and enlarged at the mouth as above, and denote the old wall patch in $D_\epsilon$ by $P_\epsilon\subset\Gamma_h$. Its area is $O(\epsilon^2)$. The regularity of the old pressure $q_0(b)=\partial_n w_0(b)$ on a fixed neighborhood of this patch is that of a homogeneous zero-Dirichlet problem on a smooth wall separated from the port and the rim. In particular
$$
                        \|q_0(b)\|_{L^\infty(P_\epsilon)}
                                     \le C\|b\|_{L^2(I)} ,
$$
by the fixed energy bound, local $H^3$ regularity and three-dimensional embedding. This uses the smooth old wall only. Extended by zero from $D$, $w_0(b)$ lies in $V_\epsilon$. Integration by parts on $D$ gives
$$
 \mathfrak a_\epsilon(w_\epsilon(b)-w_0(b),v)
                         =-\int_{P_\epsilon}q_0(b)\bar v .
                                                                    \tag{TN8}
$$
For this identity localize the new trace of $v$ on the old wall by a fixed cutoff supported strictly inside the smooth wall patch. The other part is an admissible old test. Thus no regularity of pressure at the port rim is assumed.

The trace of $v|_D$ on the fixed wall has $L^4$ norm at most $C\|v\|_{V_\epsilon}$ by the three-dimensional trace theorem and $H^{1/2}\hookrightarrow L^4$ in two dimensions. The right side of (TN8) costs at most
$$
              C |P_\epsilon|^{3/4}\|b\|_2\|v\|_{V_\epsilon}
                                  \le C\epsilon^{3/2}\|b\|_2\|v\|_{V_\epsilon}.
$$
Use (TN5) for the first bound of (TN4).

To obtain the sharper port estimate use the symmetry of the **bilinear** form $\mathfrak a_\epsilon(u,\bar v)$. It includes the same term $-i\int_I uv$ in either order. For $g\in L^2(I)$ set $e_\epsilon(b)=w_\epsilon(b)-w_0(b)$ and use $\overline{w_\epsilon(g)}$ as test in (TN8). One obtains
$$
  \int_I g\, e_\epsilon(b)
       =-\int_{P_\epsilon} q_0(b)\, w_\epsilon(g)
       =-\int_{P_\epsilon} q_0(b)\, e_\epsilon(g).
$$
The last equality uses the old zero trace there. The right side is bounded by $C\epsilon^{3/2}\|b\|_2\|e_\epsilon(g)\|_{V_\epsilon}\le C'\epsilon^3\|b\|_2\|g\|_2$. Duality on $I$ and $C_{+,\epsilon}-C_{+,0}=2i\,e_\epsilon(\cdot)|_I$ prove the second bound of (TN4). This argument gives a power upper bound, without identifying a nonzero asymptotic coefficient.

## 5. Exponential attenuation to the distal room

Use a fixed tubular coordinate region about a compact interior subarc of $K$, with longitudinal coordinate $z_*$ running through $0<z_*<L_*$ and transverse coordinates $u_*$. All metric and volume comparabilities are independent of $\epsilon$. Take this segment strictly inside the thin part, separated from both rooms and the two roundings. It is a single passage, so a transverse slice separates proximal and distal ends. The straight tube and the normal-coordinate tube of mirror-tunnel.md §3 both have such a portion: choose a shorter interval of the fixed smooth core away from its finitely many crossing charts. The wall there has zero Dirichlet data in the positive-room problem regardless of the status of the reflected material. The bound below also applies to a small perturbation contained in the same fixed tubular neighborhood with widths at most $C\epsilon$ and the same separating product segment.

For any longitudinal subinterval $J$ let $P(J)$ denote the fluid in this tube section. For a function $w=w_\epsilon(b)$, zero extension in the transverse slices and the disk Poincaré inequality give
$$
      \|w\|_{L^2(P(J))}\le C_0\epsilon
                                     \|\nabla w\|_{L^2(P(J))}.    \tag{TN9}
$$
Indeed the zero-trace lateral extension belongs to $H^1$ in the product coordinates in every compact longitudinal interval. Almost every slice is supported in a transverse disk of radius $C\epsilon$ and may be tested on a slightly larger disk. No bound on a longitudinal derivative of the displacement of the cross sections is needed in (TN9).

Take $J'$ obtained by shortening $J$ by $h$ at each end. Use a longitudinal cutoff $\eta$ compactly supported in $J$, one on $J'$ and with physical gradient bounded by $C/h$. Test the homogeneous equation by $\eta^2 w$. The cutoff times $w$ has zero trace on the lateral wall and vanishes before both longitudinal ends. The real part and absorption of the cross term give
$$
   \int_{P(J')}|\nabla w|^2
          \le C(k^2+h^{-2})\int_{P(J)}|w|^2
          \le C'(k^2\epsilon^2+\epsilon^2/h^2)
                                      \int_{P(J)}|\nabla w|^2 .
$$
Choose $h=C_1\epsilon$ with $C_1$ fixed sufficiently large, then take $\epsilon$ small so the final multiplier is at most $1/2$. Starting in the fixed interval one can iterate at least $c_1/\epsilon$ steps while still containing its middle third. The original energy is at most $C\|b\|_2$ in norm by (TN5). Hence on the middle third, denoted $P_{\rm mid}$,
$$
                     \|w\|_{H^1(P_{\rm mid})}
                              \le C e^{-c/\epsilon}\|b\|_2 .        \tag{TN10}
$$

Cut the passage in the middle third slightly to the proximal side of its midpoint. Let $S_\epsilon^{\rm tail}$ be the distal domain consisting of the end portion of the tube and the satellite room with the opening at $D_{\rm cut}$. For its **auxiliary full Dirichlet** problem impose zero also on this transverse cut. There is a uniform number $\Lambda>k^2$ with
$$
                 \lambda_1^D(S_\epsilon^{\rm tail})\ge\Lambda
                                         \quad(\epsilon\text{ small}).
                                                                    \tag{TN11}
$$
Indeed, for normalized zero-extended states of bounded energy, compactness and the zero-volume arc give limits supported in $\bar S$ and of norm one in $L^2$. Their restrictions belong to $H^1_0(S)$ by the Lipschitz trace theorem. The variational lower limit is at least $\lambda_1^D(S)$, which suffices by (TN1). Conversely every fixed smooth compactly supported test on $S$ belongs to the tail eventually, proving the corresponding upper limit as well. In this second spectral limit the tree is no longer shrinking.

Take a fixed smooth spatial cutoff $\zeta$ on the distal domain, zero near the transverse cut, one beyond the middle third toward $S$, with its full transition in $P_{\rm mid}$. It is a smooth function of the fixed longitudinal coordinate there, with bounded derivatives. The function $v=\zeta w$ belongs to $H^1_0(S_\epsilon^{\rm tail})$ and
$$
       (-\Delta-k^2)v=-2\nabla\zeta\cdot\nabla w-(\Delta\zeta)w .
$$
By (TN10) the load costs at most $C e^{-c/\epsilon}\|b\|_2$ in $L^2$. The cut condition is imposed only on this already cutoff function, never on the physical $w$. By (TN11),
$$
         \int(|\nabla v|^2-k^2|v|^2)
                   \ge (1-k^2/\Lambda)\|\nabla v\|_2^2 .
$$
Hence the tail energy of $v$ is bounded by the same exponential order. The fixed-wall cutoff and (TN7) now give
$$
             \boxed{\displaystyle
             \|T_{+,\epsilon} b\|_{L^2(\Sigma_+)}
                            \le C e^{-c/\epsilon}\|b\|_{L^2(I)}.}
                                                                    \tag{TN12}
$$
This proof involves every tube mode and does not assume that a longitudinal approximation represents the three-dimensional solution.

The restriction and glue arguments use weak traces. For equal complex patterns, Rellich and analytic continuation give agreement on $E$ only. Both walls together give zero trace on its boundary up to an area-null set of seams, so the common field is the unique $Z$. Conversely $Z$ is even by the uniqueness and covariance of its problem. The outgoing correction and the incident plane are preserved under the reflection. Thus recovering $U_A$ with exterior part $Z$ suffices. All physical fields in bounded common fluid are kept separate.

For precision on unrestricted inputs in the connected geometry let $w_\pm$ have inputs $u,-C_-u$ and write $t_-=T_-u-\beta_-$, $t_+=T_+(-C_-u)-\beta_+$ and $e=u-C_+C_-u$. On $I$ the positive output is $-u+e$. If the negative traces in direction $+x$ are $g,h$, the positive ones are $g+e/(2i),h-e/2$. Let $W$ consist of the two room solutions and $Z$ on their respective pieces. For any $L^2$ load $b$ on a free annulus enclosing the whole assembly, take $V$ solving $(\Delta+k^2)V=b$ in $G_A$, zero on the true wall and outgoing. Bilinear Green on each part yields
$$
 \int(W-U_A)b
  =-\int_{\Sigma_-}t_-V-\int_{\Sigma_+}t_+V
       -\int_I\left(\frac{e}{2i}\partial_xV+\frac e2 V\right).
                                                               \tag{J4}
$$
Indeed on the true wall both values vanish, the outgoing terms at infinity cancel, and on the cuts one subtracts the two traces with opposite outward normals. The solution $V$ has ordinary smooth-domain regularity at the cuts, including near the aperture edge. Use the whole weak conormals on the separate pieces as established above. In particular there is no hidden edge source. If $t_-=t_+=e=0$, $W$ has matching values on every artificial cut, hence is locally $H^1$ by weak differentiation and trace cancellation. The weak equation and the true zero traces follow from the same Green identity with arbitrary compact tests. This proves the glue direction independently of any stability estimate.

### helix-tunnel.md

## 1. A different opening at fixed outer data

Keep the finite geometry of helix-global.md and choose $ka<\pi$ for the small end balls. Fix the tree sufficiently thin after the ball placement. Use the positive-side bore of mirror-tunnel.md, of radius $\epsilon$ sufficiently small **after** the tree and perturbations are fixed. Remove this tube of material between the original positive hidden face and the disk at the stem exit, and reflect the change for the other body. We use the smooth rounding described there. We retain one bounded hidden component and the same unbounded exterior $E$. The enlarged hidden branches need not coincide. Relative to any fixed central control the positive added fluid and its two end regions change $A$ only in $x>0$ away from the disk $I$ and its rim. The positive room is now connected through the passage, all the way from the original positive half-chamber to the reflected satellite ends. It has a true $A$ wall and an exposed $B$ wall. This last distinction is essential. Neither the reflected wall in the hidden fluid nor an arbitrary cut through the tube is a sound-soft wall for $A$.

Write $\Sigma_-,\Sigma_+$ for the entire exposed $B$ faces on the negative and positive sides. The latter consists of the protrusion side of §2 of helix-global.md, unchanged. There is a corresponding $T_+$, using the **positive** solution in (3) and normal from the positive room into $E$. Use $T_-$ for the original negative transmission. The full equations now read
$$
       T_-a_I=\beta_-,\qquad T_+(-C_-a_I)=\beta_+,\qquad
                            C_+ C_- a_I=a_I .                    \tag{Y17}
$$
They are necessary and sufficient under these geometric hypotheses. Indeed the chamber operators are defined by zero Dirichlet data on every face off $I$, including $\Sigma_+$. The opposite impedance input is still $-C_-a_I$. The last equality is exactly value and opposite-normal flux agreement by the two scalar trace formulas of ports.md. Gluing to $Z$ across both exposed pieces now uses both first equations. The weak forms cancel on the open faces and give the global equation by the $H^1$ gluing and Green identities of ports.md, with no measure on the edges. Conversely equality of the true far fields implies $U_A=Z$ in $E$, so forcing (Y17) by restriction. The Robin and trace proofs on both sides apply unchanged. The newly created hidden crossings are not edges of either artificial chamber along its smooth true wall.

## 2. A budget from the actual pure experiment

Fix the finite assembly and central graphs in the small $C^2$ ball with changes confined away from the bore, disk, stem and ports as above. There is a constant $M_0<\infty$ independent of the small bore radius and these graphs such that
$$
 \|(\partial_x-\mathrm i)U_A|_I\|_{2}\le M_0 .                   \tag{Y18}
$$
To prove this, truncate the **own exterior** on a fixed sphere with the exact radiation map. Extend totals by zero into the material on that ball. The forms act on closed subspaces of its $H^1$, with the sphere map as in (TS2) on the full sphere. A bounded sequence for shrinking bores has weak limits zero inside the old material since the center arc has volume zero. Such limits belong to the old admissible space by the trace theorem. Conversely the old space is contained in each new space for outward removal of material, by zero extension. If small end smoothings are made on both sides, one can instead use the logarithmic cutoffs of (TS3) along the fixed arc in the recovery tests. For varied central graphs first extract a subsequence converging in $C^1$, pulling back by the separated charts of helix-global.md. No uniform operator norm for the bore charts is needed. The compact lower-order terms in the real-part estimate and uniqueness in the limiting own exterior give a common inverse bound by the normalized-sequence contradiction of (TS3). Thus the actual plane load gives a uniform $H^1$ bound. A neighborhood of $\bar I$ has fixed smooth physical wall charts or interior balls with a uniform radius, separately covering the edge and disk interior. Local $H^2$ regularity with zero trace on the wall and the ordinary trace estimate there give (Y18). This uses no equality of far fields. The same compactness argument with convergence of sphere traces gives convergence of the far fields in $L^2$, uniformly in the central family. Consequently (Y14) persists after taking the bores sufficiently thin at each finite $R$.

For clarity the size in (Y18) can be specified entirely in terms of forward estimates. Take a common inverse bound $C_*$ on the above family from its coercive shift and compactness argument, multiply by $\|(\partial_R-\Lambda)p\|_{H^{-1/2}}$ and the sphere trace constant, then by the fixed local elliptic and disk trace bound for the sum of value and derivative. Add one. A number from a simulation of a candidate matched input is not needed.

## 3. Pressure test after reconnection

Let $D_R$ be the end patches of helix-global.md. They can be shrunk slightly, or identified by the small perturbations there. The estimate of rooms-tunnel.md gives, at this fixed assembly,
$$
       \kappa_\epsilon=\|T_+\|_{L^2(I)\to L^2(D_R)}
                                              \longrightarrow0.
$$
For these patches alone there is a short proof. The detached appendage has first eigenvalue above $k^2$ by the zero-extension limit at (TN1). For any weakly convergent sequence of unit inputs on $I$, extend the positive room solutions by zero across all Dirichlet walls in a fixed positive half-ball. Every weak limit belongs to the disconnected space (old half-room and detached appendage), since the joining arc has zero volume. Tests on these two old pieces are available by extension or the capacity cutoff of §2. The limit problem is invertible by impedance uniqueness in the first and the spectral gap in the second. The same normalized-sequence argument, now with compact volume embedding and the purely imaginary impedance term, proves boundedness. The limit vanishes on the appendage, so strong volume convergence there and local boundary estimates on the fixed end patches prove the operator limit. There is no dependence on the central collar controls since the positive room stays unchanged by them.

For the same apparatus (Y13) gives $\|\beta_+\|_{L^2(D_R)}\ge c\sqrt N$ uniformly. Thus for **every** $\|a_I\|\le M_0$,
$$
  \|T_+(-C_-a_I)-\beta_+\|_{L^2(D_R)}
                   \ \ge\ c\sqrt N-\kappa_\epsilon M_0
                   \ \ge\ c\sqrt N/2                              \tag{Y19}
$$
after choosing the bore. This uses the actual unitary $C_-$ and the normal from the chamber into $E$ on both sides. The dual test is simply the zero extension of $\beta_+|_{D_R}/\|\beta_+\|_{L^2(D_R)}$, with sign chosen for the support function. Its cost against the transferred inputs is at most $\kappa_\epsilon M_0$. By (Y18) every possible match is covered. This argument remains valid for the graphs **selected after** the bore radius.

There are two useful distinctions concerning unbounded inputs.

* For **fixed** central controls and fixed filled geometry as $\epsilon$ decreases, the negative equation alone determines at most one input by Cauchy uniqueness on the connected negative chamber. If it has a solution, that input is fixed and (Y19) with its finite norm excludes simultaneous satisfaction of the first two equations for sufficiently small $\epsilon$, even without the return. This last threshold need not be uniform on the whole control ball.
* For arbitrary inputs one can bound the joint residual of all **three** equations away from zero uniformly on the allowed central family for sufficiently thin bores at fixed large $R$. Indeed apply (J4) with both exposed faces in the sum, and with volume loads supported on a fixed free annulus enclosing the entire finite assembly. The reverse fields for unit $L^2$ loads have uniform local energy by the proof of (Y18). Their traces on $\Sigma_\pm$ are uniformly bounded by the $H^1$ trace estimate on the **fixed interior surfaces** after zero extension across the real wall. These surfaces, including their edges, have uniformly Lipschitz charts, independent of the bore, allowing the indicated central family. Their values and $x$ derivatives on $I$ have the bound of §2. Thus the $L^2$ norm of $Z-U_A$ on this annulus is bounded by a common constant times the sum of the three residual norms. The same is true of its far field by interior regularity and (DC6). Evenness of $Z$ yields $\|F_A-F_{MA}\|_2\le 2\|F_A-F_O\|_2$. Apply (Y14) with $\psi=1$. The uniform constant may depend on the whole fixed finite assembly. This joint bound does not give an unbounded-input first-equation distance.

For the last part let $\nu$ point out of $A$. On the visible plane, zero projected derivative for a constant phase gives zero Cauchy data for that real projection of $W-W\circ M$. Here $W=U_A+V_h$, where the outgoing Eulerian shape derivative has zero incident part and trace $-hq_A$ by differentiating the Dirichlet trace. Its variational justification is supplied in the last subsection. Real analytic continuation in connected $E$ and outgoing radiation imply $W-W\circ M=0$ there. Indeed the incident terms cancel. If one projection vanishes, the difference is a constant phase times a real solution, so its imaginary flux at infinity vanishes. Rellich then gives the assertion. For $X\in\partial A\cap\partial E\cap G_B$ one has $MX\in G_A$ and consequently $W(MX)=-h(X)q_A(X)$. We call these tests (8) and (10). The same proof for $h=0$ would characterize exact equality. It does not apply on the hidden disk.

### helix-affine.md

## 1. Statement

Use the assemblies of helix-global.md, including optionally the reconnection of helix-tunnel.md, with centers in the stated separated cone and (DC1). The central body, control region, cone margin, $k,a$ and cloud count ratio are as there. Use one of the small fixed radii in the reconnected case. There is a fixed $T$ enclosing all the central material and crossings of the original housing. Outside $|X|=T$ all the actual material $A$ lies strictly in $x<-c$ for fixed $c>0$, and the mirror appendage lies in $x>c$. Take $T$ also large enough to use a fixed free half-annulus on the positive side. These choices are possible by the routing in mirror-tree.md.

Write $q_A$ for the true pressure and $V$ for the outgoing Eulerian shape derivative with trace $-h q_A$ for a real smooth normal speed. Let $W=U_A+V$. For **every** fixed integer $D>0$, for all sufficiently large cloud scales $R$, sufficiently thin connections and sufficiently small subsequent smooth changes, any exact affine cancellation of (8) on an open visible patch for one fixed unit phase requires
$$
 \|W-p\|_{L^2(T<|X|<T+4,\ x>0)} > R^D,\qquad
      \inf_{B\cdot\nu=h}\|B\|_{W^{1,\infty}(\mathbb R^3)}> R^D .    \tag{Y20}
$$
Here take smooth real ambient velocity extensions $B$ on the whole space. The constants in this proof permit either inequality with an additional fixed factor on the right. As usual the bore is selected after the tree. The estimates hold uniformly in the central control family, including changes with very large higher derivatives. Thresholds can be imposed for successively larger finite $D$ along a diagonal sequence. This is not an infinite lower bound for a fixed member.

Both statements concern actual scattering. The second norm is a cost of smoothly moving the full physical material. It does not measure the size of the two unrelated complex inputs in a frozen wedge.

## 2. One sphere

Let $\xi$ be measured from the center of a single ball of radius $a$, let $p_0(\xi)=e^{ikd\cdot\xi}$ and let $q_0$ be the pressure for this true plane and that ball. Take $[u,v]=\Im(\bar u v)$. First,
$$
                           [p_0,q_0]\not\equiv0 .
$$
Indeed the outgoing solution is minus the single layer with density $q_0$ and kernel $e^{ik|\xi|}/(4\pi|\xi|)$. This follows by extending the total by zero in the ball and taking the distributional equation for the extended total minus the plane. With outward normal of the solid, the FF4 amplitude is $-\int e^{-ik\omega\cdot \xi}q_0(\xi)\,dS$. Alternatively Green's identity inside a large sphere for the scattered correction $v_0$ gives
$$
 \frac{k}{16\pi^2}\int |F_a|^2\,d\omega
    = \Im\int_{|\xi|=a}\overline{v_0}\partial_\nu v_0
    =-\Im\int_{|\xi|=a}\overline{p_0}q_0 .
$$
Here the plane has zero net imaginary flux. The left side is strictly positive by Rellich and the nonzero plane trace.

Fix $v\in S^2$ not parallel to $d$. For each finite degree $m$, let $\mathcal P_m$ be the complex polynomial restrictions to the sphere through that degree, with norm the surface $L^2$ norm. For real $\lambda$ and $P\in\mathcal P_m$ the real-linear map
$$
  (\lambda,P)\longmapsto
     [\lambda p_0+e^{ik v\cdot\xi} P(\xi),q_0(\xi)]
                          \big|_{\text{open hemisphere}}            \tag{Y21}
$$
is injective. Indeed all factors are analytic there and on the full sphere by helix-global.md §2. At any nonpolar latitude with $q_0\ne0$, this pressure and $p_0$ are constant around the axis $d$ by rotational covariance. Parametrize the longitude by $\zeta=e^{\mathrm i\ell}$ rotating the transverse frame toward $v$. The zero determinant says that the sum of a constant and the two exponentials
$$
               e^{\pm \mathrm i b(\zeta+\zeta^{-1})}
$$
multiplied by Laurent polynomials is zero, with $b\ne0$ real. These functions extend to the punctured complex plane and are independent over the Laurent polynomials. Let $\zeta$ go to infinity on the positive and negative imaginary rays and compare the growing exponential with the other terms. Thus $P$ vanishes on all such latitudes and hence identically. The flux identity gives $\lambda=0$.

On all hemispheres and all $v$ with $|v\cdot e_x|\ge\delta/2$ this map has a uniform positive lower bound on the unit sphere of the domain, by continuity of the Gram matrices and compactness. Multiplying both pressure and candidate field by the same unit scalar preserves the determinant. Also this bound persists when the pressure is close in $L^2$ on the hemisphere. Use a fixed basis of $\mathcal P_m$ at the original points and the perturbed pressure pulled back there. Replacing the field evaluated at the true points by its values at the original points is estimated separately below. This avoids a possible near-dependence among ambient polynomials vanishing on the exact sphere.

## 3. The field on a reflected free region

If $\mathcal L+\mathcal L'h=0$, the complete outgoing difference $W-W\circ M$ vanishes on $E$ by real Cauchy uniqueness there and outgoing flux at infinity as in (8). In particular it vanishes on a free strip about the visible plane outside the central ball. Reflect $W$ from the positive side to obtain a Helmholtz solution throughout $|X|>T$. Denote it by $\widetilde W$. Its difference from $p$ is outgoing by evenness on the free end. It agrees with $W$ in every part of $E$ outside the ball on the negative side, by the already proved equality. In particular on each exposed negative terminal patch
$$
                 [\widetilde W,q_A]=0                              \tag{Y22}
$$
by the actual trace (10), since reflection lands in the free positive own exterior. No assumption about $W$ inside an actual solid is used.

Suppose the first norm in (Y20) is at most $R^D$. Apply (DC6) with a radial cutoff changing in $T+1<|X|<T+3$ to $\widetilde W-p$. Its source on this fixed annulus has $L^2$ norm at most $C R^D$ by the interior gradient estimate and even reflection. For $X=X_j+\xi$, $|\xi|\le a+1$, set $r=|X_j|$, $v=X_j/r$. For any fixed integer $m'$ the free kernel has the expansion
$$
 \frac{e^{ik|X_j+\xi-\eta|}}{|X_j+\xi-\eta|}
 =\frac{e^{ikr+ik v\cdot(\xi-\eta)}}r
      \left(\sum_{l=0}^{m'}r^{-l}P_{l,v}(\xi-\eta)
                                      +O(r^{-m'-1})\right).
$$
Indeed expand the square root of $1+2r^{-1}v\cdot z+r^{-2}z\cdot z$ at $r^{-1}=0$, $z=\xi-\eta$. Removing the constant and linear distance terms in the exponential leaves an analytic series in $1/r$ with polynomial coefficients on bounded offsets. The expansion is uniform there with one fixed derivative. Take $m'=D+2$. After integration against the source, division by the phase $p(X_j)$, and restriction to the unperturbed local sphere this gives
$$
       p_0(\xi)+e^{ik v\cdot\xi}P_j(\xi)+o(1)
$$
in the uniform norm with $\deg P_j\le m(D)$ independent of $R,j$. We have made no smallness assertion for $P_j$. The full field gradient in the unit observation shell is $O(1+R^D)$ from the kernel. Hence the same formula holds pulled back from any perturbation with position error $\le R^{-D-2}$. Connections leave a hemisphere unchanged, and further perturbations can be made that small.

Use now (Y15) for the true **own** problem and the negative list. The $L^2$ pressure argument of helix-global.md §§3–4 applies to these negative hemispheres too. In the sum of squared norms the error from $p(X_j)q_0$ is $o(N)$, also after the connections and optional bore with sufficiently small thresholds. For the bore use the strong convergence on the unchanged leaf patches as in (Y18), followed by boundary regularity. In particular some negative hemisphere has pressure, after phase division, within $o(1)$ of $q_0$ in $L^2$. Apply the stable lower bound of (Y21) to that hemisphere with $\lambda=1$. The error from the omitted field is $o(1)$ in the determinant norm. This contradicts (Y22), even if $P_j$ has large coefficients. For uniformity one can argue by contradiction along any sequence $R\to\infty$ with the stated pressure and position errors. This proves the first assertion of (Y20).

## 4. Cost in a physical velocity norm

We show that on the positive half-annulus in (Y20)
$$
        \|U_A-p\|_{L^2}\le C,\qquad
        \|V\|_{L^2}\le C\|B\|_{W^{1,\infty}},                    \tag{Y23}
$$
where connection and perturbation thresholds may be further decreased at each fixed $R$. In the second bound normalize the extension to norm at most one. The need for a bound uniform in the thickness of the attachments is why we use an ambient derivative norm.

First use the disconnected own exterior. The incident germs have norm bounded at the center and $O(\sqrt N)$ in the direct sum at the balls by (Y15). Enlarge the central receiver to include a fixed annulus wider than the observation annulus, with an extra free margin. The same estimates hold on this larger fixed region since the separated source bounds are unchanged. Local smooth Dirichlet estimates give a bounded $H^2$ norm near the central wall and square sum $O(N)$ of squared $H^2$ norms near the balls. At the central wall use the small $C^2$ graph bounds. In particular the traces $-h q_A$ have bounded $H^{1/2}$ norm on the center and $O(\sqrt N)$ Hilbert sum on the balls. Indeed the unit ambient fields give uniformly Lipschitz scalar normal speeds on these original components and multiplication is bounded on $H^{1/2}$ by the difference quotient norm.

Solve the isolated outgoing Dirichlet problems for those traces on their respective components. Their free annular source norms of (DC6) have the same bounds, by trace lifting and the truncation inverses. Superpose these fields. Their **other-component** incident germs have size $O(1)$ at the center and $O(\sqrt N)$ on the ball list. To see this use (DC10) for the two central transfers. Between balls the same proof as (DC8) works for these arbitrary sources in a fixed annulus: use $L^2$ as source space, approximate the continuous operator-valued kernel by a partition of unity and apply (DC1). Even the Hilbert–Schmidt comparison with the scalar distances gives the needed boundedness here. To cancel the incident germs on all walls add the isolated scattering responses to them and their subsequent returns, solving the same two-block system as (Y15) with the new germ vector as the right side. The bounds remain $O(1)$ and $O(\sqrt N)$ by elimination. This gives exactly the outgoing solution with traces $-h q_A$ by uniqueness, bounded on the central free annulus. The proof also applies to Lipschitz $B$ by the same multiplier estimate.

For passage to the connected geometry fix $R$ first. Work on a fixed large ball with the full radiation map. By multiplying $B$ by a cutoff we may keep its values on all walls while setting it to zero near the outer sphere and on the positive observation half-annulus, increasing its norm by at most a uniform factor. This is possible because of the fixed separations. For a smooth motion $X\mapsto X+tB(X)$ the material derivative $\dot U$ of the pulled-back total solves, on the same fixed space with zero wall trace,
$$
 a(\dot U,v)=-\int
 \big\{[(\operatorname{div} B)1-DB-DB^t]\nabla U\cdot\nabla\bar v
                   -k^2(\operatorname{div} B)U\bar v\big\}.
$$
Here $1$ is the identity matrix, and $a$ is the unperturbed truncated form. This is direct differentiation of the determinant and inverse in the volume integrals. The incident load is unchanged. The Eulerian derivative is $\dot U-B\cdot\nabla U$, and equals $\dot U$ on the indicated observation set. For a limiting Lipschitz velocity on a fixed smooth member the formula still produces the stated Eulerian solution. Indeed smooth ambient mollifications converge uniformly and almost everywhere in first derivatives with a common bound. The right sides converge strongly for the fixed total by dominated convergence. The products with $\nabla U$ converge locally in $H^1$ up to the wall by the same argument and local $H^2$ regularity. The limiting Eulerian field therefore solves the equation with the stated trace and outgoing condition. The reasoning also holds for a $C^{1,1}$ limit graph using $H^2$ regularity and smooth ambient motions.

In each limiting step of helix-global.md §4 or helix-tunnel.md §2 the base totals converge **strongly** in the common truncated energy norm after zero extension and the separated chart changes. This follows from the real-part estimate by testing with the difference from strong recovery functions, since the right side is fixed and the limiting solution satisfies its limit equation. The inverses are uniformly bounded for this step at fixed $R$. Thus the pulled-back material derivatives are bounded there as well, uniformly in unit ambient velocities. On a subsequence the velocities converge uniformly on the truncation and weak-star in first derivatives. For each recovery test the integrals above converge to the ones at the limiting velocity: the product of the two gradients converges strongly in $L^1$ and the coefficient converges weak-star in $L^\infty$. When central charts vary in $C^1$, compose the velocities with these charts first and apply the chain rule, using convergence of the inverse Jacobians. It follows that every weak limit of the material derivatives solves the limiting material derivative equation. This implies strong volume convergence of the Eulerian fields on the observation half-annulus by compactness there.

Consequently the disconnected bounds with a fixed extra margin hold uniformly for sufficiently thin connections, by contradiction with a sequence violating those bounds at fixed $R$. The same conclusion holds at the next small smooth perturbation and bore steps, with one additional margin at each. Only the **limiting** estimate at the disconnected geometry needed to be uniform in $R$. This proves (Y23) and by the first assertion of (Y20) with $D+1$ proves the second.

The proof distinguishes two effects of the pure plane. Its amplitude in every local ball coordinate has modulus one and the same direction, so the true pressure is close on some leaf to the plane pressure there. A field reflected from the free side with only polynomial size would consist on that leaf of the original plane plus a bounded-degree polynomial times a wave in a direction outside its axis. The phase test excludes precisely this combination. Coherent additions from other prescribed incidences are not covered by that argument. This is a lower bound for exact affine cancellation, not a nonlinear inference from a failed Newton step.


Use AGENTS.md to verify the above proof for the statement.