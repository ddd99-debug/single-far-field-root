Run_id: 20261220T195449Z_ccaf4512bac2. Statement: Fix a physical wavenumber and a propagation direction in three dimensions. In suitably rotated length units write the single unit incident plane as $p=e^{ikz}$, $X=(x,u)=(x,y,z)$, $\varrho=|u|$, $M(x,u)=(-x,u)$, and $G_D=\mathbb R^3\setminus\overline D$. The actual total for a material is zero on its entire boundary and is this plane plus a Sommerfeld outgoing field on its entire own exterior.

There is a **single** finite smooth material $A$ and its distinct mirror $B=MA$ simultaneously satisfying the following assertions. Both are nonempty bounded open path-connected with compact connected embedded one-sided smooth boundaries of genus one, connected own exteriors, and can have no open rotational patches. There is exactly one bounded component $H$ besides the unbounded component $E$ of $G_A\cap G_B$. There is a transverse right-angle circle at $x=0,\varrho=1$ on the exposed boundary. The other crossings are allowed. Put $O=\mathbb R^3\setminus\overline E$ and $Q=O\cap G_A$. Both $Q_\pm=Q\cap\{\pm x>0\}$ are connected and communicate across the hidden disk $I=Q\cap\{x=0\}$. Each has a nonempty exposed part $\Sigma_\pm$ of the $B$ wall, facing $E$. In particular the positive side is reached through a genuine bore in the material.

* In the mixed problem take the entire negative own fluid of $A$, $I$ and the entire positive room, with Neumann on the exterior plane, zero on every true boundary and also on $\Sigma_+$, and the above plane plus an outgoing correction on the free end after even reflection. Write $U$ for this mixed total. The lower wall of $A$ near the distinguished rim is $x=f(u)$ with all jets of $(\varrho^2-1)/2$. On its reflection for $1<\varrho<1+\delta_0$ write $\ell=\arg(z+iy)$. The real part of $e^{-i\ell}U$ vanishes identically there. The imaginary part is flat at the rim. It has opposite signs arbitrarily close to the rim on every meridian. On the same graph there are infinitely many disjoint real analytic closed curves converging uniformly to the rim on which $U$ vanishes with real rank two. They are not an open zero face.
* On this same material, let $Z$ be the actual Dirichlet total in $E$ with the prescribed plane. Let $n$ point out of either room into $E$ on the exposed pieces, $\beta_\pm=\partial_n Z$ there. On each room take homogeneous Helmholtz solutions zero off $I$ with outward impedance input $(\partial_\nu-i)w=b$ on $I$, put $C_\pm b=(\partial_\nu+i)w|_I$ and $T_\pm b=\partial_n w|_{\Sigma_\pm}$. With $L^2$ norms, the infimum over all $a_I\in L^2(I)$ of
$$
 \|T_-a_I-\beta_-\|+\|T_+(-C_-a_I)-\beta_+\|+
                       \|C_+C_-a_I-a_I\|
$$
is strictly positive. Moreover the middle term alone has a strictly positive lower bound on a norm ball covering the true input $(\partial_x-i)U_A|_I$, where $U_A$ is the actual pure plane total in $G_A$. The two actual complete far fields differ.

Thus both the local mixed test and the separate global pressure obstruction occur on one connected positive room. No equality of fields in hidden fluid is assumed. This is an obstruction on a constructed example only.
. Proof:
# theorem thm:one-drilled-apparatus

## statement
Fix a physical wavenumber and a propagation direction in three dimensions. In suitably rotated length units write the single unit incident plane as $p=e^{ikz}$, $X=(x,u)=(x,y,z)$, $\varrho=|u|$, $M(x,u)=(-x,u)$, and $G_D=\mathbb R^3\setminus\overline D$. The actual total for a material is zero on its entire boundary and is this plane plus a Sommerfeld outgoing field on its entire own exterior.

There is a **single** finite smooth material $A$ and its distinct mirror $B=MA$ simultaneously satisfying the following assertions. Both are nonempty bounded open path-connected with compact connected embedded one-sided smooth boundaries of genus one, connected own exteriors, and can have no open rotational patches. There is exactly one bounded component $H$ besides the unbounded component $E$ of $G_A\cap G_B$. There is a transverse right-angle circle at $x=0,\varrho=1$ on the exposed boundary. The other crossings are allowed. Put $O=\mathbb R^3\setminus\overline E$ and $Q=O\cap G_A$. Both $Q_\pm=Q\cap\{\pm x>0\}$ are connected and communicate across the hidden disk $I=Q\cap\{x=0\}$. Each has a nonempty exposed part $\Sigma_\pm$ of the $B$ wall, facing $E$. In particular the positive side is reached through a genuine bore in the material.

* In the mixed problem take the entire negative own fluid of $A$, $I$ and the entire positive room, with Neumann on the exterior plane, zero on every true boundary and also on $\Sigma_+$, and the above plane plus an outgoing correction on the free end after even reflection. Write $U$ for this mixed total. The lower wall of $A$ near the distinguished rim is $x=f(u)$ with all jets of $(\varrho^2-1)/2$. On its reflection for $1<\varrho<1+\delta_0$ write $\ell=\arg(z+iy)$. The real part of $e^{-i\ell}U$ vanishes identically there. The imaginary part is flat at the rim. It has opposite signs arbitrarily close to the rim on every meridian. On the same graph there are infinitely many disjoint real analytic closed curves converging uniformly to the rim on which $U$ vanishes with real rank two. They are not an open zero face.
* On this same material, let $Z$ be the actual Dirichlet total in $E$ with the prescribed plane. Let $n$ point out of either room into $E$ on the exposed pieces, $\beta_\pm=\partial_n Z$ there. On each room take homogeneous Helmholtz solutions zero off $I$ with outward impedance input $(\partial_\nu-i)w=b$ on $I$, put $C_\pm b=(\partial_\nu+i)w|_I$ and $T_\pm b=\partial_n w|_{\Sigma_\pm}$. With $L^2$ norms, the infimum over all $a_I\in L^2(I)$ of
$$
 \|T_-a_I-\beta_-\|+\|T_+(-C_-a_I)-\beta_+\|+
                       \|C_+C_-a_I-a_I\|
$$
is strictly positive. Moreover the middle term alone has a strictly positive lower bound on a norm ball covering the true input $(\partial_x-i)U_A|_I$, where $U_A$ is the actual pure plane total in $G_A$. The two actual complete far fields differ.

Thus both the local mixed test and the separate global pressure obstruction occur on one connected positive room. No equality of fields in hidden fluid is assumed. This is an obstruction on a constructed example only.

## proof

We include both calculations and the order of choices. All references to files within this proof refer to internal sections, with numbering local to the respective calculation. Work with fixed $k>0$ with $k^2+1/4$ irrational (say $k^2=1/\sqrt2$) and in the geometry of Part A. Symbols local to individual section computations, such as the integer cutoff $K$, the aperture radius $a_0=1/2$, the satellite radius $a_s$ with $ka_s<\pi$, and the degree or length variables, retain their local meanings.

A. First the local construction is developed for the tree before drilling. The argument uses only the original smooth central mixed reference, the ability to reach prescribed accuracy for its plane replacement and the localized weak-load return, and the unchanged boundary charts on the reserved collar. In particular the topological conclusions in A about genus zero and the positive half-chamber refer to the intermediate step. The annular and limiting construction in A will be run **after** the change of topology using C. No unperturbed zero of a function on the drilled body is inferred from a zero on the undrilled one. Use the optional two-image version only, with no $J$ condition. The construction with a four-image sampling proof in A is specialized explicitly at (Y2).

B. The full physical calculation at the same $k$ is included separately. Its initial geometry describes the same housing. Only the two-image geometry is used. The determinant estimates and cloud design of A supply the deterministic cloud bounds required in B. In B we retain derivatives in dimensionless units, impedance parameter one, and the exact exterior maps at $k$. Any reference to the real shape derivative cost just indicates a different use of some estimates and is not needed. In estimates on a fixed $C^2$ family of central controls the family includes the positive outside collar as well as the negative one. We detail this point in C.

C. Lastly we verify the joint use of the arguments, in particular the convergence of the local mixed response, the two-sided control margin and the true pressure after completing the visible graph. All aperture data in a physical match must be traces of the physical solution, with both complex components retained.

### Part A. The finite local basis and all-order construction before the change of topology

We start with the geometry, giving the reference choices here to make all parameters explicit. Use any fixed $k>0$ with $k^2+1/4$ irrational. At the end one can rescale. Write $r=\varrho$. Choose $0<a_0<1$ for the aperture radius (take $1/2$). For the lower central opening on $r<1$ choose a smooth radial function $f_*(u)$ of $r^2$, positive for $r<a_0$, negative for $a_0<r<1$, equal to $(a_0^2-r^2)/(2a_0)$ near the inner disk through a collar of its rim, and $(r^2-1)/2$ near 1. A convex cutoff in the strictly negative overlap gives this. Extend it smoothly and positively beyond 1. Keep $g>|f|$ by taking the upper graph sufficiently large in the middle, and for $r$ near 2 take the heights $c\pm c'\sqrt{4-r^2}$ with $c,c'>0$, $c$ large. Interpolate by convex cutoffs retaining the strict inequalities. The vertical affine image of a ball, using the center and positive half-difference divided by $\sqrt{4-r^2}$, is smooth through the fold and gives a smooth sphere bounding the body. The mixed domain before attachments is $x<f_*$ over the unit disk and $x<0$ outside it. Terms like radial seed in this proof refer to this elementary choice, with no spectral hypothesis on it.

We use FF4 amplitudes, with outgoing wave $e^{ik|X|}F(\widehat X)/(4\pi |X|)+O(|X|^{-2})$. For later use the exact spherical Dirichlet-to-Neumann multipliers at radius $b$ are $k h_l^{(1)\prime}(kb)/h_l^{(1)}(kb)$. The positive imaginary part follows from the Bessel Wronskian. For the large-degree bound one may use
$$
 h_l^{(1)}(z)=c_l z^{-l-1} e^{iz}
 \sum_{j=0}^l\frac{(-2iz)^j}{j!}
                      \prod_{m=0}^{j-1}\frac{l-m}{2l-m}
$$
with a nonzero constant. Substitution in the radial ODE and the outgoing leading term give the formula. The finite polynomial and its derivative converge uniformly on compacts to $e^{-iz}$ and its derivative, by factorial domination. This gives $-(l+1)/b+O(1)$ at fixed positive argument and uniform convergence of the multiplier difference from the static one to zero as $k\downarrow0$ by the same series near zero.

In the construction of scatterers below the optional extra reflection $J$ is used only to display a four-image version of a sampling calculation. For the theorem keep just the identity and $M$, as specified at (Y2) below. The initial central choice is radial, but neither the apparatus nor the unknown displacements need that symmetry. Whenever one speaks of the upper positive graph near and outside $r=1$ in the construction, its final exterior continuation may be chosen **last**. For $r>1$ the positive lower and upper sheets do not occur in the negative mixed domain, whose positive part is just the original positive half of the hidden chamber. They do not obstruct the outer negative test graph near the rim. The final positive continuation can be changed by a flat adjustment with the same slope, inside an arbitrarily narrow reserved band and within the prescribed strict low-norm margins.

### mirror-tree.md

## 1. Setup and precise scope

Use $M(x,u)=(-x,u)$, $u=(y,z)$, $J(x,y,z)=(x,-y,z)$, $r=|u|$, $z+iy=r e^{i\ell}$, $p=e^{ikz}$. Begin with the fixed radial lower opening of the opening paragraph. Complete it as above, with the upper face free to be changed inside the footprint. In particular,
$$
 A_0=\{r<2,\ f(u)<x<g(u)\},\qquad B_0=MA_0,\quad g>|f|.
$$
Both faces and their fold give a smooth embedded sphere. On $r<1$ the lower graph is $f_*$, with zeros at $a,1$, slopes $-1,1$ and negative sign precisely on $a<r<1$. It is exactly $(r^2-1)/2$ on a collar inside 1. Keep these signs and slopes. The extra $J$ symmetry in the optional version is not required here. All material sets here are **open**, with their closures excluded from their own fluids. Put
$$
 H_0=\{r<a,\ -f(u)<x<f(u)\},\qquad
 \Gamma_-^0=\{a<r<1,\ x=f(u)\}.
$$
The other common-fluid component $E_0$ is unbounded. Indeed the outermost intervals at a given $u$ reach infinity vertically and the middle gap at $1<r<2$ reaches infinity through the plane $x=0$. The gap at $r<a$ is sealed by the overlap. The same intervals show that $E_0^-=E_0\cap\{x<0\}$ is connected. On the inner footprint one has $x<-g$, and for $1<r<2$ also $-f<x<0$. In the latter part one approaches the plane and moves radially out at a small negative level. At the fold itself omit the fold point on each fiber. The argument works as well in the section $y=0$ and in the open part $y>0$, joining the far pieces at large negative $x$.

Fix **any finite** family of mutually disjoint closed balls compactly in $E_0^-$, with positive clearances. In particular all the lower balls in focus.md qualify, however many are fixed. Take a $J$-invariant family when requiring $JA=A$. No assumption of a uniform clearance or length bound across a sequence of such families is needed. Small separated perturbations of individual balls by diffeomorphisms are permitted. A ball specified to intersect the base material or the original hidden chamber would not in general be an extra scatterer preserving that chamber. We use only actual exterior satellites. All of them will be attached to **the same material $A$**, not retained as free bodies inside $G_A$.

In fact, if the positive completion has not yet been fixed, it suffices that the disjoint closed balls lie in the open negative own fluid and avoid $\overline{H_0}$. To see this put $h=|f_*|$ on the unit disk and zero elsewhere. On every ball $-x-h(u)>0$: at $r<a$ use exclusion of the chamber closure, at $a<r<1$ use the own-fluid condition, and elsewhere use $x<0$. Choose $0<\epsilon<1$ less than the minimum of this gap. The continuous compactly supported radial $h$ has a smooth radial mollification differing from it by less than $\epsilon/16$, with support in $r<9/8$. For $r\le3/2$ take $g$ to be that mollification plus $\epsilon/4$. For $r>1$ continue the lower graph by the parabolic model on a very short interval and then smoothly level it to the constant $\epsilon/16$, keeping $0<f<\epsilon/8$ through $r=3/2$. On $3/2<r<7/4$ smoothly interpolate the two heights to
$$
                \epsilon/4\ \pm\ (\epsilon/32)\sqrt{4-r^2}
$$
respectively, using the same convex cutoff and keeping those formulas at the fold. The vertical affine map of a ball onto these intervals has positive scale, smooth through the fold since center and scale are constant there. This completion has $g>|f|$ and $g-h<\epsilon$ everywhere on the open footprint, leaving all the balls in $E_0^-$. The positive material thickness is allowed to depend on the fixed balls. For distant clouds one keeps the initial completion independent of the cloud instead. The fold and height formulas here are only initial choices, subject to the subsequent removal of rigid patches.

There is a family of smooth attachments of thickness $O(\rho)$ as $\rho\downarrow0$, disjoint from some fixed full collar of the outer circle. For a distant cloud the collar and control widths may be chosen **before** the cloud. We obtain bounded distinct $A_\rho,B_\rho=MA_\rho$, each with connected material, connected smooth embedded one-sided boundary of genus zero and connected own exterior. They preserve the original hidden chamber, the visible plane $x=0,\ r>1$, and the two old rims. In this construction there is an additional exposed transverse circle in each open half-space. It is possible to have orthogonality and compatible formal crossing jets there. The assembly remains valid under the later sufficiently small perturbations described below. Perturbing the hidden cap can of course move the boundary of the chamber.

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

Write
$$
 F(u)=f_*(u)\quad(r<1),\qquad F(u)=0\quad(r\ge1),\qquad
 L_*=\{x<F(u)\}.
$$
Before the attachments $L_*$ consists of all negative own fluid of $A_0$, the positive half of $H_0$ and their joint open aperture $x=0,r<a$. Afterwards use
$$
 L_\rho=L_*\cap G_{A_\rho}.
$$
This set contains the entire negative own fluid of $A_\rho$ and the full positive half of the old chamber joined by the same aperture. It is connected by the preceding path argument, now with the one attachment disk on $\Gamma_-^0$. Its boundary consists of the visible exterior plane (Neumann) and genuine $A_\rho$ walls (Dirichlet), meeting only at the old exposed rim. The disk cut out of $\Gamma_-^0$ is replaced by the entire new smooth appendage wall. There is no cut at $\partial B_0$ on this domain. In particular portions inside $B_0$ which are fluid for $A_\rho$ remain fluid. The new transverse circle in $x<0$ is on a **smooth single Dirichlet wall** for this mixed problem. After attachment the filled-envelope region on the positive side may also contain portions of the reflected appendage outside $A_\rho$. They are not part of the positive half chamber used here. One must not identify that half chamber with the entire positive filled-envelope difference.

If the physical far fields agreed, $U_{A_\rho}(MX)=U_{A_\rho}(X)$ on the unbounded common exterior by symmetry and Rellich. Hence its restriction to $L_\rho$ solves exactly the mixed Dirichlet and Neumann problem with sole input $p$, outgoing after subtracting $p$ and evenly reflecting at the far end. The same restriction holds on later small deformations with the obvious replacement of the graph and chamber. Conversely, testing that mixed solution on this domain gives necessary conditions only. Even after the first edge coefficient has been set to zero, one has not set the mixed field to zero on all the other exposed sheets, or matched the physical fields. In particular at the new negative transverse circle a physical match would impose the vanishing of the full own normal derivative, by vanishing traces on the crossing walls. This condition has not been imposed.

## 4. Removing every open rigid patch

Here is one choice allowing only local angular control, with no symmetry required of the remote apparatus (even $J$ may be omitted). Put $t=\sqrt2(1-r)$ and choose
$$
        0<\delta_0<\delta_1<\delta_2<\delta_3<\delta_4
$$
in the radial parabolic collar of the opening, taking it sufficiently thin that the stalk and all balls avoid the full reserved rim neighborhood through $\delta_4$. Take the synthesis columns below with support in $0<t<\delta_0$. On $0<t<\delta_3$ insert the passive term
$$
        \alpha L(r^2)e^z,\qquad 0<|\alpha|\ll1.
$$
Here $L$ is smooth positive on $(w_0,1)$ with $w_0=(1-\delta_3/\sqrt2)^2$, zero and flat outside, and $L'/L$ nonconstant on every subinterval. For example use $\exp[-(w-w_0)^{-2}-(w-1)^{-2}]$ there. Its angular translates on any bounded strip have all fixed smooth bounds. Completed smooth series of the synthesis columns have only finitely many angular frequencies on any compact interval of strictly positive $t$, because of the support $1<|m|t<2$ except for finitely many low modes. This is also true of the first derivatives. On any open patch the tangency of $B+\omega\times X$ to the graph is the identity
$$
 B_x+\omega_y z-\omega_z y
 -(B_y+\omega_z f-\omega_x z) f_y
 -(B_z+\omega_x y-\omega_y f) f_z=0
$$
with $f$ the changed height. On each fixed radius in an open interval this is a Laurent-polynomial combination of $1,e^z,e^{2z}$. They are independent by continuation in $\zeta=e^{i\ell}$ and growth at $\zeta\to+\infty$, with $z=r(\zeta+\zeta^{-1})/2$. The top coefficient forces
$$
 -2\omega_z y L'+\omega_y(2zL'+L)=0 .
$$
Thus $\omega_y=\omega_z=0$. The next coefficient forces
$2L'(B_y y+B_z z)+L(B_z+\omega_x y)=0$, whence $B_z=B_y=\omega_x=0$ by the choice of $L$. The constant term then gives $B_x=0$. This argument holds for the final heights, including all real controls.

On the rest of the boundary, including all ball and tube patches, take an arbitrarily small smooth normal perturbation before the passive term and the controls. Require it to vanish on the closed protected strip $0\le t\le\delta_3$ of the lower face and to be flat on its endpoints, on the two original crossing circles and on both new crossing curves. This defines a closed linear space in the smooth Fréchet space on the initial sphere. Such perturbations preserve all crossing jets, and for sufficiently small $C^1$ size give the same topology and signs. In detail, near the old circles the lower graph remains a graph with the original simple zeros. Near the two new circles transversality and the fixed intersections give exactly the old local intersection by the implicit function theorem. Elsewhere compactness away from these neighborhoods preserves positive separations. Along a small graph deformation the two walls admit a common ambient isotopy. One can see this by prescribing the normal speeds on both walls, solving for a vector with those two scalar products in charts of transverse intersection by smooth extension and inversion of the normal Gram matrix. Use the single normal away from the intersections and patch by a partition of unity. Include the plane $x=0$ as a preserved set: at the old rims the two speeds are zero there and the extensions can be chosen zero on the plane by extending their factors after division by $x$ on each wall. Near the rest of the plane use zero velocity off the walls. Average the field under the finite symmetries and integrate. This also gives stability of the chamber and mixed-domain topology. On compact portions of the hidden cap the chamber can vary by an arbitrarily small graph displacement, leaving its aperture fixed.

For each basic open patch off the protected strip and the finite curves, require six points $X_j$ with independent rows
$$
                   (n_j, X_j\times n_j)
$$
for the corresponding normals. This is open and dense. Indeed work in a small subpatch disjoint from its reflection, which exists since the fixed locus has empty surface interior. For arbitrary small first jets, the possible normals at each fixed graph value fill an open set of directions. If a rigid field annihilates all these rows it vanishes throughout the patch and hence identically. The rows therefore span $\mathbb R^6$ and one may take six distinct base points by continuity. The determinant is real analytic in their graph first jets, so nonzero determinants occur arbitrarily near the original jets. Realize those changes by disjoint fixed bumps and their reflected copies, arbitrarily small in any fixed finite smooth norm. The same proof starts from every small allowed normal graph. The fixed-locus assertion follows also from the local action of reflection on a connected invariant surface. An open fixed subset would make that induced isometry the identity throughout, forcing the compact sphere into the mirror plane. Countably many patch conditions and Baire's theorem finish the construction. No claim about the disappearance of discrete global $J$ symmetry is made.


If desired remove analytic **surface patches** as well. Choose $L$ above times a smooth positive factor nowhere analytic on an interval, more precisely nowhere analytic on any open subinterval of $(w_0,1)$. Such factors arbitrarily close to one exist by Baire: on each closed rational subinterval exclude each collection of bounds $|D^j b|\le m^{j+1}j!$ for all $j$, $m$ a positive integer. Every such collection is closed with empty interior by an interior bump small to a prescribed finite order and large at a higher order. This choice still excludes constant $L'/L$ on every interval. Any analytic graph patch in the protected strip would recover $L$ analytically by evaluating the finite Fourier sum plus the one exponential at finitely many fixed angular points of that patch. The evaluation matrix is invertible at one radius by the preceding independence and therefore nearby. Off the protected strip, impose the same type of countable exclusions on the norms of the covariant derivatives of the second fundamental form. An analytic surface has such factorial bounds on each sufficiently small compact subpatch: analytic coordinates give holomorphic metric, Christoffel symbols and second fundamental form on a smaller complex polydisk, and $j$ successive covariant differentiations on nested polydisks of spacing $c/j$ cost at most $(Cj)^j$, including the growing tensor rank. The closed bounds have empty interior as a jet of order $j+2$ of a normal graph enters the $j$th derivative with nonzero coefficient in a fixed coordinate direction. At an interior point away from the symmetry locus change only that high jet and localize in a tiny disk to leave any prescribed lower finite norms small. This can again be reflected. This optional assertion does not remove the circular intersection curves or angularly analytic individual arcs in the control strip.

The admissible size of these changes may depend on the **fixed** tube thickness. The arguments in mirror-tree-stability.md and mirror-tree-angle.md take these changes small after connecting and before solving the controlled equation. Perturbations outside $r=1$ of the original lower graph remain strictly in $x>0$ and have no effect on the negative mixed fluid near that circle. In particular the mixed wall throughout $0<t<\delta_3$ is unchanged by the Baire construction.

### focus.md

## 1. Design statement

Fix $k>0$, a fixed central ball $B$ about the origin, any finite integer $p_0\ge0$, any $A>0$ and tolerance $\epsilon>0$. Take the reflection group
$$
       \mathcal S=\{1,M,J,MJ\},\qquad
       M(x,y,z)=(-x,y,z),\qquad J(x,y,z)=(x,-y,z).
$$
Let $a>0$ be a sufficiently small fixed radius. There are constants $C>0,\delta>0$ and deterministic configurations, for arbitrarily large $R$, of $N=\lfloor CR\rfloor$ points $Rt_j$ with
$$
      1<|t_j|<2,\quad t_{jx}<-\delta,\quad t_{jy}>\delta .
$$
Use the full collection of centers $X_i=R g t_j$ for $g\in\mathcal S$. Only those with $x<0$ are actual satellite balls of the lower mixed domain. Include all four images in the formulas at the reflecting end. With $r_{il}=|X_i-X_l|$, they obey
$$
  \min_{i\ne l} r_{il}\to\infty,\qquad
  \sum_{i\ne l}r_{il}^{-2}=O(1),\qquad
  \sum_{i\ne l}r_{il}^{-4}=o(1).                                  \tag{F10}
$$
For every fixed continuous function $b$ of the direction on $S^2$, the off-diagonal scalar matrix
$$
   T_{il}=e^{ikr_{il}}r_{il}^{-1} b((X_i-X_l)/r_{il}),\qquad T_{ii}=0
       \quad\text{satisfies}\quad \|T\|_{\ell^2\to\ell^2}=o(1).      \tag{F11}
$$
Any of its receiver and source group blocks also has this property. Let $v_a$ be the actual outgoing correction for the ball of radius $a$ centered at zero, with incident $e^{ikz}$. Then along these choices for all sufficiently large $R$
$$
 \left\|\sum_i e^{ikX_{iz}}v_a(\cdot-X_i)
                         - A J_0(k\varrho)\right\|_{C^{p_0}(B)}
                                                   <\epsilon .     \tag{F12}
$$
The same scalar field occurs with both signs of $x$, and the construction is $J$-even. There is no upper bound imposed on the desired finite gain $A$. The order of choices matters. The cone of centers, count coefficient and ball sizes are fixed before sending $R$ large. In (F12) we ask for a specified positive tolerance, not convergence to a horizontal wave for a cone uniformly separated from horizontal.

## 2. The exact amplitude

Write $F_a$ in FF4 normalization. For sufficiently small fixed $a$ it has no zeros and is smooth in direction. For a proof rescale to a unit ball with wavenumber $\varkappa=ka$. The outgoing correction has Dirichlet value $-e^{i\varkappa z}$ and extends continuously to the static decaying problem as $\varkappa\to0$. Indeed on a fixed concentric annulus use the exact spherical radiation map. Its static coefficients are $-(l+1)/b$ on the outer sphere of radius $b$, and convergence in the trace operator norm follows from the terminating Hankel formula of the opening spherical formula (for small argument the series and its derivative are uniformly bounded and the constant term dominates). The static form is coercive for zero inner trace, so a lifting and inverse series give energy convergence to $-1/|X|$. On a fixed free subannulus the convergence holds with every fixed derivative by the interior equation. A cutoff there represents the exterior correction by convolution with its compact $(-\Delta-\varkappa^2)$ residual. Thus its FF4 amplitude is the Fourier transform of that residual at $\varkappa\omega$, tending uniformly to the mass $-4\pi$ of the static residual. Scaling gives $F_a/a\to-4\pi$. This argument is used only for nonvanishing. All coefficients below use the **exact** $F_a$ at the fixed $a$. Rotational covariance about $e_z$ gives $F_a(g\omega)=F_a(\omega)$ for our group, also for the reflections by uniqueness.

Uniformly for $1<|t|<2$ the translated single-ball contribution on $B$ is
$$
  e^{ikR t_z}v_a(X-Rt)=\frac{e^{iR\varphi(t)}}{R}
              B_0(t)e^{-ik\widehat t\cdot X}+O_{C^{p_0}(B)}(R^{-2}),
 \quad \varphi(t)=k(|t|+t_z),\quad B_0(t)=\frac{F_a(-\widehat t)}{4\pi|t|}.
                                                                    \tag{F13}
$$
This follows by the same compact-source representation and Taylor expansion in bounded offsets. The error estimate also holds with any fixed additional derivatives in $X$.

## 3. Sampling and coherence

Choose a smooth probability density $w(t)$ compactly supported in the displayed region of §1, with $\delta$ sufficiently small. Require
$$
   \left\|\frac14\sum_{g\in\mathcal S}
        \int w(t)e^{-ik(g\widehat t)\cdot X}\,dt -J_0(k\varrho)\right\|_{C^{p_0}(B)}
                   <\epsilon/(4A).                               \tag{F14}
$$
Such densities exist: approximate the uniform direction distribution on the semicircle $x=0,y>0$ by deleting short endpoint intervals, moving the remaining directions by an arbitrarily small angle into $x<0$ and smoothing there. Use any smooth radial distribution supported strictly between 1 and 2 with the volume factor accounted for. The finite list of derivatives is uniformly continuous in direction and observation point on compact sets, and the four images of the limiting distribution average to the full circle.

Take $c_0>0$ sufficiently small that $|c_0/B_0(t)|\le 1/2$ there. Set $C=A/(2c_0)$. Independently draw the $t_j$ with common density
$$
    w_R(t)=Z_R^{-1}w(t)
             \{1+\Re[(c_0/B_0(t))e^{-iR\varphi(t)}]\} .           \tag{F15}
$$
This is a real positive modulation on the support, not a change of any source amplitude. Since $\nabla\varphi=k(\widehat t+e_z)\ne0$ there, integration by parts gives $Z_R\to1$. The densities are uniformly bounded. In (F13) the factor $e^{iR\varphi}B_0$ times the bracket has constant term $c_0/2$. The other terms oscillate at phases $\varphi,2\varphi$ and tend to zero upon integration against $w$ with the smooth factors. The four images have the same modulation and phase. The limiting mean of the sum in (F12) is consequently
$$
             \frac{C c_0}{2}\sum_{g\in\mathcal S}
                        \int w(t)e^{-ik(g\widehat t)\cdot X}\,dt .
$$
This is within $\epsilon/4$ of the target. Independence across $j$ gives variance $O(N/R^2)=O(1/R)$ for each derivative at a fixed point. The derivatives one order higher are bounded deterministically on a neighborhood of the ball by (F13) and $N/R\le C$. A finite net proves uniform convergence in probability to the indicated mean in $C^{p_0}(B)$.

## 4. Why the same cloud has small interaction norm

For different independent labels the bounded density and integrability of $|s-t|^{-2}$ in three dimensions give an expected bound $O(N^2/R^2)$ for the sum of inverse squares, including all images. For the same label and distinct images the distances are at least $2\delta R$. Moreover the probability that any two distinct independent labels or their images are within $R^{1/5}$ in physical units is at most $C' N^2 R^{-12/5}=o(1)$. These facts imply the last two bounds of (F10) on an event of probability bounded away from zero with minimum separation tending to infinity, by fixing a sufficiently generous common bound for the inverse-square sum.

We prove (F11) in probability for any fixed smooth $b$. Treat one block from image $g$ to image $h$ at a time. Discard entries with the same independent label, a diagonal matrix of norm $O(1/R)$ or zero. For fixed small $\tau>0$ cut out all normalized distances $|h t_i-g t_l|<\tau$ with a smooth cutoff transitioning by $2\tau$. The discarded matrix has expected squared Hilbert–Schmidt norm at most $C_b\tau$ by integration of the same inverse square in a ball of radius $2\tau$. For the retained matrix $T_\tau$ consider
$$
  \|T_\tau\|^4\le\operatorname{tr}((T_\tau T_\tau^*)^2)
      =\sum_{i,j,l,m}(T_\tau)_{ij}
             \overline{(T_\tau)_{lj}}(T_\tau)_{lm}\overline{(T_\tau)_{im}} .
$$
Terms with repeated independent labels have sum of absolute values $O_\tau(N^3 R^{-4})=o(1)$. For four distinct labels multiply out the four sampling densities (F15). Apart from the factor $R^{-4} Z_R^{-4}$ there are finitely many oscillatory integrals with fixed smooth compact amplitudes. Their phases are
$$
 k\big[ |h t_i-g t_j|-|h t_l-g t_j|
                     +|h t_l-g t_m|-|h t_i-g t_m|\big]
                    +\sum_{q\in\{i,j,l,m\}}\sigma_q\varphi(t_q),
                \qquad \sigma_q\in\{0,\pm1\}.
$$
None can have a positive-measure critical set. In fact its mixed derivative matrix in $t_i,t_j$ comes from just the first distance and has rank two everywhere on the support, by the Hessian $(I-\widehat v\widehat v^T)/|v|$ of the norm. Near each critical point one first derivative therefore has a regular zero hypersurface containing the critical set. Delete an open neighborhood of the compact critical set of arbitrarily small volume by a smooth cutoff and integrate by parts off it. This proves that every integral tends to zero. The bound is identical for all distinct label choices, so their total expectation is $o(1)$ since $N^4/R^4$ stays bounded. Markov's inequality, first for fixed $\tau$ and then sending $\tau$ down to zero for the discarded part, proves the claim. There are only finitely many image blocks. This calculation keeps the coherence modulation of the one-body field during the interaction estimate.

Finally select a deterministic sequence by imposing the conclusion for the first $j$ members of a countable dense smooth family of direction functions with norm tolerance $1/j$ on successively large draws, as well as (F12) and (F10). The intersection has positive probability by the preceding estimates. The fixed Hilbert–Schmidt bound from (F10) extends convergence to every continuous $b$ by uniform approximation. The deterministic sequence is merely an existence proof. One sufficiently large **finite** member will be fixed, after the tolerance needed by the mixed Newton argument has been chosen. No infinite arrangement or limiting material is used as a counterexample.
## 5. More general targets and normalization to the unit plane

The identical argument gives, in place of $J_0$, **any fixed $M,J$-even entire Herglotz solution** $H$ from a finite complex measure on $S^2$. Approximate that measure in its fields on $B$ through the indicated finite derivatives by a smooth symmetric complex density supported away from the two mirror great circles. This is possible by first approximating by finite sums in the finite-derivative norm, displacing the finitely many directions off the mirrors, smoothing them, then averaging over the group. Equivalently choose a smooth complex function $w_1(t)$ compactly supported in the region of §1, so that
$$
        \sum_{g\in\mathcal S}\int w_1(t)e^{-ik(g\widehat t)\cdot X}\,dt
$$
approximates $H$ to the required tolerance. Use the negatives of the target directions and a smooth radial probability factor. Take a smooth probability density $w$ strictly positive on the support of $w_1$. In (F15) use $2A w_1(t)/(C w(t) B_0(t))$ in place of $c_0/B_0(t)$, extending it smoothly by zero. Choose $C$ sufficiently large that its modulus is at most $1/2$. The mean is then exactly $A$ times the displayed approximation in the limit. All estimates, including the fourth moment, are unchanged. Here $N=\lfloor CR\rfloor$ counts independent labels; there are $2N$ actual balls below the plane and $4N$ entries including their images. In the estimates of rooms-oblique-cloud.md one can use $2N$ in place of its count, since it is $O(R)$.

Given a desired small tolerance for the *normalized* central field, take $A$ sufficiently large to make $p/A$ small there. Then use (F12) or this generalization at the required tolerance after division by $A$. By (DC1)–(DC2) and the response estimates in rooms-oblique-cloud.md, in the exact mixed problem with all these Dirichlet balls and the unit plane, the total divided by $A$ approaches the central response to $H$ within the specified tolerance. At the same time the operator from compact central weak loads to central local energy approaches the isolated central operator in norm. Use the free enclosing sphere specified there and $C^{p_0}$ observations on a larger fixed ball, with $p_0\ge2$. All small central pullback perturbations are covered by the same statement. The use of $A$ rescales an already computed solution in the proof of homogeneous zero conditions. The applied physical wave is never multiplied by $A$ or supplemented by other waves.

### rooms-oblique-cloud.md

## 1. Assumptions and conclusion

Use $X=(x,u)$, $u=(y,z)$, $M(x,u)=(-x,u)$, $d=e_z$, $p(X)=e^{ikd\cdot X}$, $k>0$ fixed. The central reference domain $L_*$ is the subgraph $x<f_*(u)$ on a disk and $x<0$ off the disk, with $f_*$ extended by zero at the rim. It has the graph as Dirichlet face and the exterior plane as Neumann face. We only need a fixed bounded Lipschitz deformation of the lower half-space of this form, containing no other walls. Use the outgoing condition on the even extension at the free end. Central graph heights and all their small local changes remain in a fixed ball.

Take $s<T$ sufficiently large, with fixed free annuli between them and beyond $T$, and put
$$
      V_r=\{v\in H^1(L_*\cap B_r):v|_{\Gamma_*}=0\}
                              \qquad (r=s,T).
$$
Here and below $B_r$ without a center is the ball about zero. For an arbitrary $l\in V_s^*$ use the weak source $l(v|_{L_*\cap B_s})$. Dual functionals are antilinear on the tests. This allows arbitrary central compactly supported weak $H^{-1}$ loads acting on the mixed energy space, including weak divergence loads. We use the weak form of $-\Delta-k^2$. Allow **any** perturbation $b\in\mathcal L(V_s,V_s^*)$ of small norm added to that form, acting by the same restriction. In particular this includes small complex volume coefficient changes after a pullback equal to the identity outside the fixed central region. No derivative of a source with respect to a change of coordinates is required. Source coordinates are held fixed.

Use $N=\lfloor C_0R\rfloor$ balls of fixed radius $a>0$ with centers $X_j=R t_j$, $1\le |t_j|\le 2$, $(t_j)_x\le-\delta$, where $C_0>0$, $\delta>0$ are fixed first. Include their reflected centers in the **index list** $(Y_i)_{i=1}^{2N}=(X_j,MX_j)_{j=1}^N$, in either ordering. Only the lower $N$ balls are removed from $L_*$, and every one has zero Dirichlet data on its entire surface. For $i\ne j$ write $r_{ij}=|Y_i-Y_j|$ and $\omega_{ij}=(Y_i-Y_j)/r_{ij}$. Assume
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

For an $M$-even Helmholtz solution $H\in H^1(B_T)$ in $B_T$ define $\mathcal U_b(H,l)$ to be the central mixed solution with source $l$ and that local incoming datum, without balls, restricted to $L_*\cap B_T$. Here $U-H$ has outgoing even Cauchy data at the truncation, as specified in §2. Let $F_a(\omega;d,k)$ be the **FF4** amplitude of scattering by one ball at the origin in free space, with the given incident plane and scattered wave asymptotic to $e^{ik|X|}F_a(\widehat X;d,k)/(4\pi|X|)$. Define the explicit even incident wave
$$
    H_R^{(1)}(X)=p(X)+
       \sum_{i=1}^{2N}
        \frac{e^{ik(|Y_i|+d\cdot Y_i)}}{4\pi |Y_i|}
           F_a(-\widehat Y_i;d,k)\,e^{-ik\widehat Y_i\cdot X}.
                                                                    \tag{DC2}
$$
The two images appear with plus signs and there is no factor $1/2$. Equivalently sum over the lower centers using the pair of plane factors at $-\widehat X_j,-M\widehat X_j$. The equality of the two amplitudes follows from ball symmetry and $Md=d$.

**Claim.** For $R$ large and $\|b\|\le b_0$ with a fixed $b_0>0$ small, the full mixed problem with incident wave $\gamma p$ and source $l$ has a unique total $U_{R,b}$ in the sense that $U_{R,b}-\gamma p$ is outgoing at the free end. The following estimates use fixed reference variables:
$$
 \begin{split}
    \|U_{R,b}\|_{V_T}&\le C(|\gamma|+\|l\|_{V_s^*}),\\
    \|U_{R,b}-\mathcal U_b(\gamma H_R^{(1)},l)\|_{V_T}
           &\le \epsilon_R|\gamma|+\frac C R\|l\|_{V_s^*},
                                           \qquad \epsilon_R\to0 .
 \end{split}                                                      \tag{DC3}
$$
In these norms $U_{R,b}$ denotes restriction to the central truncation. In particular the map from an arbitrary central weak source to the local field converges in **operator norm**, with error $O(R^{-1})$. For the prescribed experiment take $\gamma=1$, $l=0$. The true central incident germ (the incident plane plus the fields radiated by the balls and their Neumann images) differs from $\gamma H_R^{(1)}$ by the second bound in (DC3) in the full-ball $H^1(B_T)$ norm. One can use any fixed smaller ball for $C^q$ norms of this difference for any fixed $q$. The complete central incident return from the central scattered field through the balls and back has norm $O(R^{-1})$ even including all subsequent returns. The assertions and error bounds extend holomorphically in $b$ on the indicated small complex ball, including estimates for every fixed number of derivatives on smaller balls. The constants may depend on $C_0,\delta,a,k,L_*,s,T$ and the fixed bounds in (DC1).

If $H_R^{(1)}$ approximates a chosen even local Helmholtz solution $H_{\rm tar}$ within $\epsilon$ in $H^1(B_T)$, then for the unit plane the central field is within $C\epsilon+\epsilon_R$ of $\mathcal U_b(H_{\rm tar},0)$ there. The local incident data may depend on $x$. Equating them to an $x$-independent wave without this separate approximation would be incorrect. The large distance limit always uses fixed $C_0,\delta,a$ first.

## 2. The isolated central and ball operators

Write $\mathcal H_T$ for the closed Hilbert subspace of $H^1(B_T)$ of even Helmholtz solutions. Use the even outgoing DtN $\Lambda^+$ on the hemisphere at radius $T$. The hemisphere pairing is half the full-sphere pairing of the outgoing DtN on evenly extended traces. The trace extension is bounded on traces of $V_T$ by reflection in the free annulus. The central equation is
$$
 \int_{L_*\cap B_T} (\nabla U\cdot\nabla\bar v-k^2 U\bar v)
       -\langle\Lambda^+U,v\rangle
       +\langle b(U|_s),v|_s\rangle
     =l(v|_s)+\langle(\partial_r-\Lambda^+)H,v\rangle
                    \quad(v\in V_T),                              \tag{DC4}
$$
where $|_s$ denotes restriction to the central $s$-truncation. The last functional is bounded by $C\|H\|_{\mathcal H_T}$ by the Helmholtz equation, the trace theorem and the weak normal derivative on a ball. For $b=0$ the standard truncated outgoing argument gives a bounded inverse. To recall the needed points, the spherical DtN multipliers in degree $n$ are $k h_n^{(1)\prime}(kT)/h_n^{(1)}(kT)$ with positive imaginary part by the Wronskian and real part $-(n+1)/T+O(1)$. The form is coercive modulo compact volume and trace terms. Imaginary flux forces a homogeneous solution to have zero spherical trace, hence to vanish by continuation from the free end. The same proof works with finitely many disjoint Dirichlet balls in the domain, using a larger hemisphere enclosing them and connectedness. For large $R$ these balls are disjoint from the fixed central geometry and the plane, and connectedness follows by paths detouring around each ball in disjoint annuli. For the isolated central problem a Neumann series now gives (DC4) a bounded inverse uniformly for small complex $b$.

Let $W_b(H,l)$ be the even outgoing exterior field on $|X|>T$ with trace $U-H$ continued evenly. Its normal on the hemisphere matches $\partial_r(U-H)$ by (DC4). The spherical outgoing extension is bounded in $H^1$ on fixed exterior annuli by the $H^{1/2}$ trace norm. For example on a separated annulus use the free Green representation with the trace and the outgoing DtN of that trace. Thus on a fixed free annulus strictly outside $T$,
$$
     \|\mathcal U_b(H,l)\|_{V_T}
            +\|W_b(H,l)\|_{H^1(\text{annulus})}
                   \le C(\|H\|_{\mathcal H_T}+\|l\|).
                                                                    \tag{DC5}
$$

Choose a fixed $r_a>a$ and let $\mathcal K$ be the Hilbert space of Helmholtz solutions in $H^1(B_{r_a})$ without a parity restriction. Given a local incident germ $G\in\mathcal K$, let $W_a(G)$ be the **outgoing correction** on $|\xi|>a$ with trace $-G$ at $|\xi|=a$. In this notation the subscript $a$ refers to the ball radius, and $W_b$ above to the central perturbation. To construct $W_a$, use the full-sphere version of (DC4) for the total in $a<|\xi|<r_a$, with $G$ in place of $H$ and no weak source or perturbation. The same energy proof applies. Subtract $G$ in the annulus, and extend the correction by the outgoing DtN at radius $r_a$. It has $H^1$ norm at most $C_a\|G\|_{\mathcal K}$ on any fixed annulus strictly exterior to $r_a$. This operator is valid also at interior Dirichlet eigenvalues of the ball.

For either exterior correction $W$, take a fixed radial cutoff $\chi$ equal to zero inside the truncation and one outside a slightly larger concentric sphere with transition in the free annulus. Extend $\chi W$ by zero on the inner side. The exact free-space identity on the outer side is
$$
     W=\Phi_k * F,\qquad
     F=-2\nabla\chi\cdot\nabla W-(\Delta\chi)W,\qquad
     \Phi_k(X)=\frac{e^{ik|X|}}{4\pi |X|}.                         \tag{DC6}
$$
Indeed $(-\Delta-k^2)\chi W=F$ on full space, including the annular transition, and the outgoing solution with this load is unique. Each source $F$ is supported in a fixed annulus and bounded in $L^2$ by (DC5) or its ball version. The central source is even, since $W$ in that construction is the even exterior correction. Denote the ball source map by $G\mapsto F[G]$. Its FF4 amplitude is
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

Let $\mathcal K_R^+$ consist of vectors with $G_{i'}(\xi)=G_i(M\xi)$ whenever $Y_{i'}=MY_i$. It is invariant under $\mathsf T_R$ by the ball symmetry. We will use only this subspace. Write
$$
 \begin{split}
   \mathsf C_R\mathbf G(X)&=\sum_i W_a(G_i)(X-Y_i)
                                               \qquad(|X|<T),\\
   (\mathsf D_{R,b}H+\mathsf E_{R,b}l)_i(\xi)
                          &=W_b(H,l)(Y_i+\xi)
                                               \qquad(|\xi|<r_a).
 \end{split}                                                       \tag{DC9}
$$
Here $\mathsf C_R:\mathcal K_R^+\to\mathcal H_T$, and $\mathsf D_{R,b},\mathsf E_{R,b}$ map from $\mathcal H_T,V_s^*$ respectively into $\mathcal K_R^+$. The separated sources and receivers in these two formulas give
$$
      \|\mathsf C_R\|+\|\mathsf D_{R,b}\|+\|\mathsf E_{R,b}\|
                         \le C\sqrt{2N}/R=O(R^{-1/2}).             \tag{DC10}
$$
Indeed each individual transfer uses (DC6) with kernel and first derivatives bounded by $C/R$, and bounded source and observation volumes. For $\mathsf C_R$ sum by Cauchy–Schwarz. For the other two take the sum of squares. No oscillatory cancellation at the center has been used.

## 4. Exact coupled solution and effective local wave

Set $\mathbf p_i(\xi)=p(Y_i+\xi)$. This vector lies in $\mathcal K_R^+$ and has norm $O(\sqrt R)$. Let $H$ be the full central incidence and $\mathbf G$ the full local incidences on the balls. Solve
$$
     H=\gamma p+\mathsf C_R\mathbf G,\qquad
     \mathbf G=\gamma\mathbf p+\mathsf T_R\mathbf G
                     +\mathsf D_{R,b}H+\mathsf E_{R,b}l .          \tag{DC11}
$$
Writing $\mathsf L_R=(I-\mathsf T_R)^{-1}$ on $\mathcal K_R^+$, we have $\|\mathsf L_R-I\|=o(1)$ by (DC8). The exact central equation is
$$
 \begin{split}
      \Pi_{R,b}&=\mathsf C_R\mathsf L_R\mathsf D_{R,b},\qquad
      \Sigma_{R,b}=\mathsf C_R\mathsf L_R\mathsf E_{R,b},\\
      H&=(I-\Pi_{R,b})^{-1}
         \big[\gamma(p+\mathsf C_R\mathsf L_R\mathbf p)
                         +\Sigma_{R,b}l\big].
 \end{split}                                                       \tag{DC12}
$$
By (DC10), $\|\Pi_{R,b}\|+\|\Sigma_{R,b}\|=O(R^{-1})$. This also bounds the sum of all repeated central returns, since $\|(I-\Pi_{R,b})^{-1}-I\|=O(R^{-1})$.

To check the solution, use $\mathcal U_b(H,l)$ on the central truncation. Outside it in the lower half-space with the lower balls removed, use
$$
           \gamma p+W_b(H,l)+\sum_i W_a(G_i)(X-Y_i).
                                                                    \tag{DC13}
$$
At the joining hemisphere the two values and weak normal derivatives agree by the first equation of (DC11) and (DC4). At each physical ball the other terms in (DC13) form exactly the incident germ $G_i$ by the second equation of (DC11). Their sum with the self correction vanishes on the entire sphere. The upper balls are outside the physical domain, and the paired sum gives Neumann zero on the free exterior plane. The exterior correction is outgoing on the even end. These facts give the full weak equation including $l$ and $b$. There is no imposed equality of fields inside a hidden chamber with the reflection of those fields.

Uniqueness for $b=0$ follows by the real mixed outgoing argument in §2. In this case (DC12)–(DC13) with $\gamma=0$ show that restriction of the solution to $V_s$ has norm at most $C\|l\|$, uniformly in large $R$. A homogeneous solution for small $b$ is a solution for $b=0$ with just the compact weak load $-b(U|_s)$. Hence $\|U|_s\|\le C\|b\|\,\|U|_s\|$ and it vanishes first there, then everywhere by the real uniqueness. Shrink $b_0$ accordingly. This proof avoids using unique continuation for arbitrary complex perturbed coefficients or assuming a uniform full-volume resolvent on balls of growing radius.

The true central incident germ obeys
$$
 \begin{split}
     \|H\|_{\mathcal H_T}
         &\le C\big(|\gamma|+R^{-1}\|l\|\big),\\
     \|H-\gamma(p+\mathsf C_R\mathbf p)\|_{\mathcal H_T}
         &\le C\big[(R^{-1}+\|\mathsf T_R\|)|\gamma|
                                        +R^{-1}\|l\|\big].
 \end{split}                                                       \tag{DC14}
$$
Indeed $\|\mathsf C_R\|\,\|\mathbf p\|=O(1)$ and $\|\mathsf L_R-I\|\le2\|\mathsf T_R\|$ eventually. Each $G=\mathbf p_i$ scatters as the unit plane times $e^{ikd\cdot Y_i}$. The expansion of (DC6) from §3 with propagation direction $-\widehat Y_i$ and (DC7) give
$$
       \|p+\mathsf C_R\mathbf p-H_R^{(1)}\|_{\mathcal H_T}
             \le C\sum_i |Y_i|^{-2}=O(R^{-1}).
$$
Combining this with (DC14) gives the incident assertion, and (DC5) gives (DC3) by linearity. Interior estimates for the homogeneous Helmholtz equation give the stated $C^q$ conclusions on smaller balls. One can take larger fixed truncations at the outset. In particular the scalar amplitude in (DC2) is the exact response of the isolated physical ball, and the error in (DC3) includes all subsequent scatterings.

## 5. Compact complex perturbations

All estimates in the proof for the central inverse and outgoing solution hold on a fixed small complex operator ball. Formulas (DC4), (DC9), (DC11)–(DC12) and their norm-convergent inverse series show that the central weak response in $\mathcal L(V_s^*,V_T)$, the central return operators and the local incident and total fields for the plane are holomorphic in $b$ there. The differences in (DC3) and (DC14) are holomorphic too. Cauchy estimates on a smaller ball preserve their respective orders for any fixed derivative. The proof never differentiates the centers, rotates the entire cloud, or analytically continues an outgoing far-field direction.

For example let $X\mapsto X+w(X)$ be a fixed-domain pullback with small $W^{1,\infty}$ displacement supported strictly inside the central $s$-truncation. For real parameters assume it identifies the Dirichlet and Neumann boundary pieces as required. Set $J=I+Dw$, $j=\det J$. Its contribution to the weak form of the **total** is
$$
    \int_{L_*\cap B_s}
       [(j J^{-1}J^{-T}-I)\nabla U]\cdot\nabla\bar v
                      -k^2(j-1)U\bar v .
$$
This formula uses the ordinary transpose and has a holomorphic extension for small complex $Dw$, with norm in $\mathcal L(V_s,V_s^*)$ at most $C\|Dw\|_\infty$. It covers compactly cut off rotations in a rim collar as well as graph motions. For composed changes the claim is applied to the final fixed-domain coefficients whenever they depend holomorphically on the parameters. A fixed rough source is a weak functional in these coordinates. If it also varies holomorphically, linearity and the uniform bounds apply. Holomorphy under translation of an arbitrary rough physical load is not asserted.

The only globally imposed incoming wave in the cloud experiment with $\gamma=1$, $l=0$ is $p$. The right side of (DC2) is a local comparison in (DC3). In particular this estimate alone gives neither exact edge cancellation nor a connected physical obstacle.

### mirror-tree-stability.md

## 1. Fixed finite assembly

Fix the frequency, one finite set of exterior Dirichlet balls and the corresponding finite tree $K$. Use $L_*$ for the base mixed fluid without satellites, $L_0$ for $L_*$ minus all the closed balls, and $L_\rho$ for the true connected-material mixed fluid before the optional small symmetry-breaking perturbations. By the outward rounding in mirror-tree.md,
$$
 L_\rho\subset L_0,\qquad
 L_0\setminus L_\rho\subset\{\operatorname{dist}(X,K)\le C\rho\}.
                                                               \tag{TS1}
$$
Every boundary point added to the mixed domain is on the Dirichlet side. In particular the crossing of the stem with the reflected body is not a boundary cutting this fluid in two. Choose a truncation radius $S$ enclosing all finite pieces with a free annulus outside them, and put $\Omega_j=B_S\cap L_j$, $j=0,\rho$. Let $X_j$ be $H^1(\Omega_j)$ with zero trace on all the Dirichlet walls, and use the full $H^1$ norm. The bounded domains are Lipschitz. The sphere trace on the lower hemisphere is denoted by $\gamma$. Impose the outgoing spherical DtN map $\Lambda^+$ of the **even extension** under $M$ on the free end, using a factor of one half in full sphere pairings. For the total problem the sesquilinear form and plane load are
$$
 \begin{split}
 a_j(u,v)&=\int_{\Omega_j}(\nabla u\cdot\nabla\bar v-k^2 u\bar v)
                    -\langle\Lambda^+\gamma u,\gamma v\rangle ,\\
 l_p(v)&=\langle\partial_R p-\Lambda^+\gamma p,\gamma v\rangle .
 \end{split}                                                     \tag{TS2}
$$
The exterior plane condition is the natural homogeneous Neumann condition. Write $T_j:X_j\to X_j^*$ for this form, with antiduals throughout.

Zero extension across the removed material identifies $X_\rho$ isometrically with a closed subspace of $X_0$ on which the form is the restriction of $a_0$. Indeed the zero trace on the added interior interfaces gives exactly the Sobolev gluing condition, and the old Dirichlet boundary remains zero, including the parts now behind solid. Even reflection of the hemispherical trace is bounded in $H^{1/2}$ by reflecting the volume in the free annulus. By the spherical expansion in the opening paragraph the DtN coefficients are $-(l+1)/S+O(1)$ and have positive imaginary part at real $k>0$ by the Wronskian. In particular for all the subspaces
$$
 \Re a_j(v,v)\ \ge\ \|v\|_{X_0}^2-C_S\big(\|v\|_{L^2(\Omega_0)}^2+
                         \|\gamma v\|_{L^2}^2\big).               \tag{TS3}
$$
Both lower norms are compact on $X_0$. Each form is Fredholm of index zero by coercive shift and compactness. The imaginary part with zero data forces the entire spherical trace to vanish, whence the outward derivative also vanishes. Continuation through the free end and connectedness give injectivity, hence invertibility. These arguments concern the mixed total, with no claim about invertibility of an oblique derivative problem.

## 2. Capacity limit

Every $v\in X_0$ admits $v_\rho\in X_\rho$ converging strongly to it in $X_0$. First take a bounded $v$. With $d=\operatorname{dist}(\cdot,K)$ use a cutoff $\eta_\rho$ zero for $d\le 2C\rho$, one for $d\ge\sqrt{\rho}$ and affine in $\log d$ between. The fixed finite union of smooth edges has tube volume $O(s^2)$ at distance $s$, for example by covering each edge by $O(1/s)$ balls of radius $2s$. On each dyadic shell $s<d<2s$ the squared gradient integrates to $O(|\log\rho|^{-2})$ by the Lipschitz bound of the distance. Summing gives $\|\nabla\eta_\rho\|_2^2=O(|\log\rho|^{-1})$. Thus $\eta_\rho v\to v$ in $H^1$ and belongs, after restriction and zero extension, to $X_\rho$. Truncate the real and imaginary parts of a general $v$ and take a diagonal choice. This works at both wall contacts and all junctions without an assumption on the curvature of the tubes.

For this finite configuration $\|T_\rho^{-1}\|$ remains bounded as $\rho\downarrow0$. Otherwise a normalized sequence $v_\rho$ has $T_\rho v_\rho\to0$. A subsequence converges weakly in $X_0$ and strongly in the two lower norms of (TS3). Testing against the strongly approximating functions just constructed gives a homogeneous limit for $T_0$. It is zero, contradicting (TS3). More generally, if loads on $X_\rho$ are restrictions of $l_\rho\rightharpoonup l$ in $X_0^*$, the solutions converge weakly to $T_0^{-1}l$. For strong convergence of the loads this is strong in $X_0$: approximate $T_0^{-1}l$ by the recovery functions and use the uniform inverse on their discrepancy. This proves in particular strong convergence for the plane drive in (TS2). At this step the uniform constant may depend on the entire finite assembly.


## 3. Operator norm in the shared collar

Choose bounded ambient rim neighborhoods $U\Subset U^+$ avoiding the balls and tree, entirely in the common region of the mixed geometries. This means $U^+\cap L_j=U^+\cap L_*$ and that the Dirichlet and Neumann labels there agree. They can be taken rotationally invariant, with the support of the twists and vertical motions strictly inside $U$, as detailed in mirror-tree-angle.md. Write
$$
 Y=H^1(U\cap L_*),\quad P_j:X_j\longrightarrow Y,\qquad
 R_j=P_j T_j^{-1}P_j^*,\quad b_j=P_j T_j^{-1} l_p ,
$$
where $P_j$ is restriction and $P_j^*$ composes a load with this restriction. Then
$$
             \|R_\rho-R_0\|_{Y^*\to Y}\longrightarrow0,\qquad
                            b_\rho\longrightarrow b_0\text{ in }Y.     \tag{TS4}
$$
Indeed, for any sequence of unit loads $l_\rho\in Y^*$ take a weakly convergent subsequence. The two solutions for $T_\rho$ and $T_0$ with this same restricted load have the same weak limit by §2. Their difference $w_\rho$ tends to zero strongly in $L^2(\Omega_0)$. On $U^+$ that difference solves the **homogeneous** weak problem, since the load, including any divergence or boundary terms, cancels exactly there. Take a smooth cutoff $\eta$ supported in $U^+$ equal to one on $\bar U$. The test $\eta^2 w_\rho$ is admissible in both forms. Taking real parts and absorbing the cross term gives
$$
 \int \eta^2|\nabla w_\rho|^2
      \le C\int (k^2\eta^2+|\nabla\eta|^2)|w_\rho|^2 .
$$
This also holds through the Dirichlet-Neumann edge because the Dirichlet traces agree. The contradiction to any positive lower bound on $\|P_0 w_\rho\|_Y$ proves norm convergence. The load for $b_\rho$ is fixed and the second convergence follows already from §2. This proof is local. An analogous assertion about the norm on the **whole** truncated energy space for arbitrary loads concentrated on a disappearing tube is neither needed nor deduced.

After $\rho>0$ has been fixed, every sufficiently small smooth normal perturbation off $U^+$ as in mirror-tree.md can be made to change both quantities in (TS4) by arbitrarily little. Use a diffeomorphism equal to the identity on $U^+\cap L_*$ and near the end, obtained by extending the normal graph in a tubular collar and preserving the exterior plane. In the lower opening the fixed strip separates this operation from $U^+$. Outside the unit disk the graph is above $x=0$ and is absent from the mixed problem, so changes of that graph do not require a mixed pullback near the outer rim. The form changes in operator norm by $o(1)$ as the $C^1$ size on the fixed material tends to zero. Apply the inverse series for this particular $T_\rho$. One may successively impose tolerances tending to zero, since there is no positive lower size required of the symmetry-breaking changes. The plane load is unchanged.

## 4. Complex control balls independent of the exterior inverse

Use $(R,b)$ for the final assembly, with $b$ optionally divided by a fixed positive scalar $A_{\rm gain}$ in the comparison. Let $D:Y\to Y^*$ be a perturbation inserted as $P^*DP$ in the global form. Whenever $\|R\|\,\|D\|<1$, the perturbed operator is invertible, the restricted total and the return to local weak loads being
$$
 b(D)=(I+RD)^{-1} b,\qquad R(D)=(I+RD)^{-1} R .                   \tag{TS5}
$$
Indeed apply the unperturbed inverse and restrict, solve the resulting equation on $Y$ and then substitute in the full equation. This proves the claim also for arbitrary global right sides. In particular the **radius** of this local perturbation result only uses the local norm of $R$. The unrestricted perturbed inverse need not have a bound independent of the exterior geometry.

The pullback of a real motion $X\mapsto X+w(X)$ supported in $U$, with $J_w=I+Dw$ and $j=\det J_w$, adds the form
$$
 \int_{U\cap L_*}
   [(jJ_w^{-1}J_w^{-T}-I)\nabla u]\cdot\nabla\bar v
                         - k^2(j-1)u\bar v.                       \tag{TS6}
$$
Here $Dw$ denotes the differential, distinct from the form perturbation $D$. The transpose is ordinary. For small complex $W^{1,\infty}$ displacements this is holomorphic, of norm $O(\|Dw\|_\infty)$. In particular a graph height change $h(u)$ flat at $r=1$, extended by zero, can be realized by a vertical displacement $\chi_V(x,r)h(u)$ with a fixed cutoff one near the graph. Its $C^1$ norm is bounded by a fixed multiple of $\|h\|_{C^1}$. The radial bands are chosen so that the entire support lies in $U$. The exterior plane is unchanged. All these formulas use the **total** field, leaving the incoming load at infinity unchanged. They also hold for additional local weak loads fixed in pullback coordinates, or holomorphically varying ones.


Only **active** heights in $0<t<\delta_0$ have to be supported in this way. The passive term of mirror-tree.md §4 extends to $\delta_3$, beyond the twist. For clarity, first take the small Baire perturbations off the protected strip. Then at that one fixed geometry pull back the passive vertical motion on its entire band $0<t<\delta_3$ by (TS6) with the integral extended over its support. Such a motion can be cut off in $x$ within a fixed collar of the original graph, free of the stem. Choose its real nonzero coefficient $\alpha$ as small as necessary by the full inverse series **at this fixed assembly**, so the new restricted $R,b$ in these coordinates still meet the stipulated tolerances. Use these as the new reference pair. All later perturbations are differences from the passive pullback and supported within $U$. This order avoids any need for a common positive separation between the endpoint of the passive term and the onset of a symmetry-breaking perturbation.

If $\|R\|$ and $\|b\|$ are bounded and two such reference pairs are close, (TS5) gives uniform closeness on a fixed smaller perturbation ball, also of all fixed derivatives by Cauchy's formula. This uses the same $D$, or ones uniformly close in operator norm. For convergence through a fixed finite tube family on the small ball one also has strong convergence of the **full** pulled-back totals in $X_0$ before the subsequent small geometry changes: write the global solutions with loads $l_p-P^* D b(D)$ in the unnormalized case. The local part of the load converges uniformly by (TS4)–(TS5). For a fixed deformation use §2 directly. For uniformity over a bounded $C^m$ control ball, $m>1$, the coefficient changes are relatively compact in $C^0$ by the extra derivative and fixed support. Approximate the resulting load set by finite nets and apply the uniform bounds of §2. For a merely $C^1$ ball, (TS5) still gives the stated uniform **local** operator result without requiring any compactness of the controls.

### Uniform local comparison and coordinate conventions

Here and below the germ of a solution on a chart means its restriction to that open chart. Fix a real positive gain and divide only the total used to extract coefficients by this number. Let $b_*,R_*$ be the isolated reference local total for the chosen target illumination and its local return to arbitrary weak loads, respectively. Let $b,R$ be the actual corresponding normalized drive and unnormalized return. Equations (DC1)–(DC3), the sampling result and (TS4) give
$$
       \|b-b_*\|_Y+\|R-R_*\|_{Y^*\to Y}<\epsilon                 \tag{TS7}
$$
for any required positive tolerance. The normalized incident germ in (DC2) differs from the target by the design error, $p$ divided by the gain, and the small separated-source expansion errors. Choose the gain first large enough, the design constants next, then the large distance, then the thin connections, and then fixed smooth perturbations and passive term. No infinite cloud is a material in this proof. For the strip argument use
$$
             (b(D),R(D))=(1+RD)^{-1}(b,R)                         \tag{F16}
$$
as in (TS5). Here (F17) denotes the compactly supported rotation $\Theta_s$ below. The order of choices allows us to prescribe a small but fixed positive disk of $s$ and a small fixed graph ball **before** the required accuracy in (TS7). On the collar, comparison will use estimates at the shifted graph directly. In particular the large exterior does not move under angular translation. We use $t$ as width on the inner wall and conformal distance in the sector, as specified in the next sections.

### mirror-tree-angle.md

## 1. Localized angular pullback

Write $T_s g(r,\ell)=g(r,\ell+s)$ for real rotations or complex translations when available. The shift $S_\tau$ is $T_{i\tau}$. Keep the ordered widths of mirror-tree.md §4. The reference chart has the original parabolic graph inside the disk and plane outside it up to a full neighborhood through $0\le t=\sqrt2(1-r)<\delta_3$. Take rotationally invariant open sets in successively smaller rim neighborhoods with the following inclusions:

* $U\Subset U^+$ of mirror-tree-stability.md lie within the region with this common mixed reference, away from the stem. All passive displacements have been pulled back. On $U^+$ the background form is that of a known passive vertical displacement $a=\alpha L(r^2)e^z$, with an $x$ cutoff equal to one near the actual control collar.
* A real axisymmetric cutoff $\chi(x,r)$ has support compactly in $U$, with $0\le\chi\le1$ and $\chi=1$ in a full inner neighborhood $U_c$ of the rim. It vanishes before $t=\delta_2$ and equals one near the graph through $t=\delta_1$. Here $t$ denotes the wall width, or its radial extension just for specifying bands.
* The active vertical displacement $\eta(x,r)h(u)$ is supported in a smaller set where $\chi=1$, with $\eta=1$ near the graph on the active band and near the rim. The height $h$ is supported in $0\le t\le\delta_0$ and flat through the rim. The cutoff for the passive term also equals one in the inner collar used for all sector estimates. The support of the model singular functions below is compactly in this collar. Take $\delta_0$ sufficiently small that the graph parts of all columns and slightly enlarged supports are within the collar used for the sector estimates.

These choices are possible by first reserving the common band and then shrinking the active band and its vertical support before choosing columns. The cutoffs are independent of the distant cloud. In what follows $t$ off the wall in sector formulas has the conformal meaning of rooms-oblique-any.md, agreeing with $\sqrt2(1-r)$ on the wall.

For real small $s$ use the diffeomorphism
$$
        \Theta_s(x,r,\ell)=(x,r,\ell+s\chi(x,r))
$$
of the reference domain. Here the reference is the assembled fluid in its fixed coordinates **before** the passive displacement. Within the support of $\chi$ it has the radial opening and plane, and outside that support the twist is the identity. The exterior end load and all remote geometry stay fixed. Denote the passive vertical cutoff by $\eta_p$. For the unknown use $H=T_s h$ in the rotated coordinates. The composite from reference coordinates to the changed physical opening, first twisting and then moving vertically, is given by
$$
 (x,r,\ell)\longmapsto
 \big(x+\eta_p(x,r)\alpha L(r^2)\exp(r\cos(\ell+s\chi(x,r)))
                         +\eta(x,r) H(r,\ell),\ r,\ \ell+s\chi(x,r)\big).
                                                               \tag{TA1}
$$
In particular this really is the physical displacement $h=T_{-s}H$ on the untwisted opening for real $s$. On the support of the active term $\chi=1$ identically. No evaluation of a rough height at a variable complex angle is needed. Off $U$ the formula reduces to the already fixed passive chart. The polar variables are used only away from the axis.

The difference $D(s,H)$ of the form from the passive pullback is supported inside $U$. Formula (TS6) defines it holomorphically for small complex $s,H$ independently, with
$$
           \|D(s,H)\|_{Y\to Y^*}\le C(|s|+\|H\|_{C^1}) .            \tag{TA2}
$$
This follows directly by differentiating (TA1) in real coordinates and using the positive real Jacobian at the reference. For complex angles use the sine and cosine coordinate expressions. There are no complex translations of a nonanalytic cutoff in $r,x$. In particular a fixed positive disk of $s$ and a fixed control ball are admissible once (TS7) and its assembled version hold with small tolerance, since (TS5) only requires a bound on the local return. All these choices use the isolated device. Use $b$ for the normalized drive in the same chart and write
$$
     u_{s,H}=(I+R D(s,H))^{-1} b,\qquad
          R_{s,H}=(I+R D(s,H))^{-1} R .                           \tag{TA3}
$$
The field and the operator are uniformly bounded and holomorphic on these balls. They are close to $b_*,R_*$ in the indicated local norms when the comparison tolerance, $|s|$ and $\|H\|_{C^1}$ are sufficiently small. The estimate for the field uses only the normalized local drive. The local return is not divided by the gain.

### rooms-oblique-any.md

## 1. Setup and conclusion

Use $\rho=|(y,z)|$, $x$ the vertical variable and $\ell=\arg(z+iy)$. In a fixed local collar of the unit circle the reference wall is $x_0=(\rho^2-1)/2$ on the inner side, Dirichlet. The outer plane $x_0=0$ has Neumann data. The mixed domain lies below these faces. The physical height in the chart is obtained from $x_0$ by a vertical translation $x=x_0+e(\rho,\ell)$ with $e$ flat at $\rho=1$ and extended by zero outside the disk. We use fixed finite smoothness and finite jet orders specified below. A local angular twist is allowed. It is a constant translation throughout the chart of all active supports and the singular cutoff, with its transition outside as in (F17). Interpret $e$ in the shifted coordinates. Take smaller open collars with fixed margins for all local estimates and cutoffs. The coefficients in complex parameters are holomorphic pullbacks on the fixed real domain, including the bilinear metric coefficients. Take $e$ small in the required fixed norms. Away from this patch the actual geometry need not be axisymmetric.

Assume the mixed outgoing inverse on compact energy-dual loads in the chart controls the energy on the chart, including its uniform continuation for the small complex changes, as in (F16). For real parameters it solves the physical mixed problem with homogeneous Dirichlet conditions on all actual walls and Neumann on the exterior plane. Use the true three-dimensional outgoing condition at the even free end. The symmetry needed in the Green pairing is bilinear symmetry of the equation and boundary conditions. For a real shape derivative the incident field is fixed and the derivative outgoing. In particular the large remote part of the body is not rotated, differentiated or replaced by an incident correction in these assertions.

Use the chart
$$
 \rho+i x_0=1+z_*+z_*^2/4,\quad z_*=t e^{-i\theta},\quad
 H^2=|1+z_*/2|^2,\quad
      0<\theta<\alpha=3\pi/4 .
$$
On the graph $\theta=\alpha$, $t=\sqrt2(1-\rho)$, and the Neumann ray is $\theta=0$. Write
$$
       \nu_j=(2j+1)2/3,\qquad
       \phi_j=\sqrt{2/\alpha}\cos(\nu_j\theta),\qquad
       \lambda=\nu_0 .
$$
The conjugate of a pulled-back field $Y$ in the sense of the cylindrical weight is denoted $\widehat Y=\sqrt\rho\,Y$. This hat does not denote complex conjugation. In the reference chart the equation for $\widehat Y$ is
$$
       (\Delta_{\rm tr}+B+A\partial_\ell^2)\widehat Y=0,\qquad
       A=H^2/\rho^2,\qquad B=k^2H^2+A/4.                          \tag{AC1}
$$
Here $\Delta_{\rm tr}$ is the flat transverse Laplacian in $z_*$. This follows by removing the cylindrical first derivative and using conformality. The weight preserves mixed conditions since its normal derivative on the plane is zero. The reference outward normal pressure on zero trace is $A_*(t)t^{-1}\partial_\theta\widehat Y$, $A_*=(H\sqrt\rho)^{-1}$. On the true graph multiply by $J_f/J_*$ with $J_f^2=1+\nabla f\cdot\nabla f$ and $J_*=J_{f_*}$. In particular $A_*(0)=1$. Write $A_r,B_r$ for the homogeneous Taylor polynomials of $A,B$ in the transverse real variables of degree $r$, with negative indices zero, and $A_r^\circ,B_r^\circ$ for their values at $z_*=e^{-i\theta}$. Thus $A_0=1$.

Fix $N\ge1$, $0\le j<N$, write $\nu=\nu_j$, and let $n\in\mathbb Z$ be the signed test frequency. The actual outgoing singular test $Z_{j,n}$ with angular carrier $e^{in\ell}$ is prescribed by the scaled construction below. Its first term after conjugation is $e^{in\ell}t^{-\nu}\phi_j$. Write $Q_{j,n}$ for its normal pressure on the open graph. Fix integers $K\ge1$, $d\ge0$. On the active wall we will prove
$$
 \begin{split}
  &(1+|n|)^{\lambda-\nu} M^{-1-\lambda}
            e^{-in\ell}Q_{j,n}(s/M,\ell)
        = Q^{\rm mod}_{j,n,M}(s)+O_{C^d_{s,\ell}}(M^{-K}),
             \quad 1\le s\le2,\quad M/2\le |n|\le3M/2,\\
  &Q^{\rm mod}_{j,n,M}(s)=\kappa_j\,K_\nu(s)/s+
                           O_{C^d_s}((1+||n|-M|)/M),\\
  &\kappa_j=2^{1-\nu}\phi'_j(\alpha)/\Gamma(\nu)\ne0.             \tag{AC2}
 \end{split}
$$
Here $M$ is a large scale and $K_\nu$ denotes the modified Bessel function. The model is **real**, independent of the remote geometry and the current perturbations, and given by a finite sum in (AC13) below. On $0<t<t_*$ in the active region the all-frequency estimate for fixed $a_0>0$, $M\ge1$ is
$$
      \|e^{-in\ell} Q_{j,n}\|_{H^d_\ell L^2(a_0/M<t<t_*)}
                    \le C_{a_0}(1+M^{\nu+1/2}).                  \tag{AC3}
$$
The exponents of the rough bound do not increase with $d$. All estimates hold for complex parameters, with derivatives and Lipschitz estimates on smaller balls. The Green pairing with the free coefficients at positive powers $\nu_h$, $h<N$, gives a real frequency-wise triangular matrix, with row $j$ using only $h\le j$ and diagonal one after division by $2\nu_j$. After conjugation by the weights in (AC2) this matrix and its inverse are uniformly bounded over all frequencies.

## 2. Strip recursion for ordinary solutions

Let $\tau=\log t$. For a real $q$ and a polynomial in $\tau$ with smooth angular coefficients, solve
$$
        [(\partial_\tau+q)^2+\partial_\theta^2]P=R
$$
with the same mixed angular endpoints. On the complement of the angular kernel of $q^2+\partial_\theta^2$, solve in descending polynomial degree by its bounded inverse. On the kernel, present only when $|q|=\nu_i$, solve by $\partial_\tau^2+2q\partial_\tau$ with polynomial right side, setting the constant in that line to zero. This is possible since $q\ne0$ at resonance. At $q=0$ the angular operator is invertible. We always use this convention for particular polynomials, denoting the solution map by $\mathfrak S_q$.

In azimuthal frequency $n$, the expansion from a positive free coefficient of index $h$ has leading angular function $\phi_h$ and subsequent polynomials
$$
 \begin{split}
       P^+_{h,0}&=\phi_h,\\
       P^+_{h,r}
       &=\mathfrak S_{\nu_h+r}
          \left(\sum_{b=0}^{r-2}
                (n^2 A_b^\circ-B_b^\circ)P^+_{h,r-2-b}\right)
                                                \qquad(r\ge1).
 \end{split}                                                       \tag{AC4}
$$
The power multiplying this polynomial is $t^{\nu_h+r}$. Empty sums vanish. The polynomials are real and even in $n$ of degree at most $r$. A term of degree exactly $r$ requires $r$ even and all steps to use $n^2 A_0^\circ=n^2$. It is therefore a constant multiple of $\phi_h$ without logarithms, since none of the shifted exponents on that same angular line is resonant. In physical azimuth use $-\partial_\ell^2$ in place of $n^2$ on the free function $C_h(\ell)$.

For clarity the expansion of a homogeneous energy solution holds through any fixed nonexceptional weight $\beta>\nu_{N-1}$ with a $t^\beta H^2(d\tau\,d\theta)$ remainder, also with any prescribed fixed number of azimuthal derivatives in $L^2(d\ell)$. Choose $\beta$ outside all $\nu_h+r$ with nonnegative integer $r$. To verify this, the localized tangential energy estimates and the single-face dyadic estimate first give the unweighted strip $H^2$ estimates. In detail, differences in $\ell$ preserve both face conditions in the weak formulation. Testing by the localized difference bounds the new energy by previous energy and the coefficient bounds. On annuli $t\asymp r_*$, scaling balls of radius $c r_*$ and using the equation for the normal second derivative on single-face balls controls $r_*D^2$ of these solutions by the local energy and $r_*$ times their volume loads. Summation and the angular Poincaré inequality for the Dirichlet endpoint give the strip estimate. The graph errors in the physical operator on the collar are
$$
       -2\nabla e\cdot\nabla_u\partial_{x_0}
       +(\nabla e\cdot\nabla e)\partial_{x_0}^2
                                  -(\Delta e)\partial_{x_0}.
$$
They vanish to any fixed required finite order given the corresponding jets. After multiplication by $t^2$ and change to strip variables, they can be put in $t^\beta L^2$ with the needed azimuthal derivatives using the initial estimates.

Cut off in $t$. Raise strip weights from zero to $\beta$ by a finite sequence of steps less than two avoiding the exceptional powers. At each step subtract the particular terms (AC4) needed below the new weight. Indeed the strip potential has a factor $t^2$, so previous remainders produce loads above the new weight. The remaining strip equation with load in $t^b L^2$ at new weight $b$ can be inverted by Fourier transform in $\tau$ and the mixed angular expansion with denominators $(b+i\xi)^2-\nu_i^2$ bounded below in modulus by $c_b(1+\xi^2+\nu_i^2)$. The difference from the cutoff solution is homogeneous. Energy excludes negative exponents at $-\infty$, the new weight excludes positive exponents above $b$ at $+\infty$, and the old remainder bound excludes already extracted exponents. This recovers the free terms with bounds by comparison on a finite strip. The same argument with $\ell$ derivatives commutes with the strip inversions. Allow two extra azimuthal derivatives per weight step and per potential factor in a retained term. This proves the expansion and that its coefficients are bounded by local energy for fixed orders. The proof uses finitely many local coefficient bounds, and it applies to the complex pullbacks without separating the actual global geometry into modes.

## 3. Real scaled profiles with all required negative powers

On the flat infinite mixed wedge in $v,\theta$ let
$$
  \begin{split}
      L&=-\Delta_{\rm wedge}+1,\qquad D_r=A_r-B_{r-2},\\
      z_0&=2^{1-\nu}K_\nu(v)\phi_j/\Gamma(\nu),\\
      L z_l&=-\sum_{r=1}^l D_r(v e^{-i\theta}) z_{l-r}
                                              \qquad(l\ge1).
  \end{split}                                                       \tag{AC5}
$$
The $z_l$ are independent of $n$ and of all geometric perturbations. We impose exponential decay at infinity and prescribe the expansion at zero by the following rule. Set $Q=\lfloor\nu\rfloor$, $\sigma=\log v$. Keep all powers $v^{-\nu+q}$ with $0\le q\le Q$, including the zeroth power when present. Define polynomials $P^-_{l,q}(\sigma,\theta)$ by
$$
 \begin{split}
 P^-_{0,0}&=\phi_j,\\
 P^-_{l,q}
 &=\mathfrak S_{q-\nu}
       \left(P^-_{l,q-2}
             +\sum_{r=1}^l
                 [ A_r^\circ P^-_{l-r,q-r-2}
                       - B_{r-2}^\circ P^-_{l-r,q-r}]\right)
                       \qquad ((l,q)\ne(0,0)).
 \end{split}                                                        \tag{AC6}
$$
Use $\sigma$ for the log variable in $\mathfrak S$, with all out-of-range terms zero. The recursion follows from multiplying (AC5) by $v^2$ and putting the strip Laplacian alone on the left. In particular $P^-_{l,q}=0$ unless $l\le q$ and $q-l$ is even. For $l=0$ these polynomials are constant multiples of $\phi_j$ with no logs, since the resonance $q=2\nu$ of that same angular line is beyond the retained powers. Negative resonances on other lines for $l>0$ are handled by $\mathfrak S$.

For each $l$ we claim
$$
   z_l(v,\theta)=
      \sum_{q=0}^Q v^{-\nu+q}P^-_{l,q}(\log v,\theta)
                     +O(v^{1/4})\quad (v\downarrow0),                \tag{AC7}
$$
where the error bound holds with any fixed number of scaled derivatives $v\partial_v,\partial_\theta$. For $l=0$ the real decaying solution is obtained from
$$
      \frac{2^{1-\nu}}{\Gamma(\nu)}K_\nu(v)
       = \frac{v^{-\nu}}{\Gamma(\nu)}
            \int_0^\infty s^{\nu-1}e^{-s-v^2/(4s)}\,ds .
$$
It solves the Bessel equation by differentiation and integration by parts. Expand the last exponential through order $b=\lfloor\nu/2\rfloor$ in $v^2/(4s)$. The coefficients are
$$
        \frac{(-1)^a\Gamma(\nu-a)}
                     {4^a a!\Gamma(\nu)}\qquad(0\le a\le b)
$$
at $v^{-\nu+2a}$, exactly (AC6). For the remainder take any $\eta$ with
$$
          (\nu+1/4)/2<b+\eta<\min(b+1,\nu).
$$
Such a number exists for the listed exponents. The Taylor error at $u=v^2/(4s)$, after any fixed number of $u\partial_u$ derivatives, is bounded by $C u^{b+\eta}$ on $u\ge0$, by Taylor at zero and polynomial bounds at infinity. Integration gives the desired scaled remainder. This covers integer $\nu$ without discarding possible logarithms at higher positive powers. The integral also gives exponential decrease with derivatives at infinity.

For $l\ge1$, subtract the displayed finite sum in (AC7) with a smooth radial cutoff equal to one near zero. By (AC6), in the equation for the remainder its load after multiplication by $v^2$ is bounded near zero by $C v^{1/3}(1+|\log v|)^c$ with fixed scaled derivatives. Indeed the first unretained integer step has exponent $Q+1-\nu\ge1/3$. Terms involving earlier remainders in (AC5) gain $v^2$ times a polynomial regular at zero. The load before multiplication belongs to the wedge energy dual by $v$ times this load in $L^2(v\,dv\,d\theta)$ and the angular Poincaré inequality. Use the coercive energy inverse of $L$ for the remainder. After cutoff the strip Laplacian of the remainder has load of weight $1/4$, also including its own mass term times $v^2$. The strip calculation of §2 now gives the remainder in $v^{1/4}H^2$ without free terms, since $1/4<\nu_0$. Embedding and the scaled single-face derivative estimates give (AC7) with derivatives. These estimates also justify the induction for the loads. At infinity the energy solutions are exponentially decreasing. Test outside a fixed annulus with the localized solution times $e^{2c\min(v,S)}$. Completing the square costs only $c^2$ times the weighted mass. Use $c>0$ small and decrease it at each of finitely many orders to absorb polynomial factors. Interior and single-face estimates on unit balls give exponential bounds for every fixed derivative. Existence and uniqueness of each $z_l$ with this singular convention follow, since the difference of two such solutions would be an energy null solution of $L$.

## 4. Normalization in physical coordinates and the exact Green map

For $m=|n|\ge1$, define the physical singular part in hatted coordinates by
$$
 \begin{split}
   \widehat S^-_{j,n}
      &=e^{in\ell}\sum_{q=0}^Q t^{-\nu+q}
                                     U^-_{q,n}(\log t,\theta),\\
   U^-_{q,n}(\tau,\theta)
      &=\sum_{l=0}^q m^{q-l}P^-_{l,q}(\tau+\log m,\theta).
 \end{split}                                                       \tag{AC8}
$$
These are the nonpositive powers of the scaled profiles after multiplication by $m^\nu$ and summation with factors $m^{-l}$. This prescription does not mix in any more singular free coefficient. It agrees with the local physical equation at every retained order. In fact in (AC6) the term without a sum rescales to $m^2 U^-_{q-2,n}$. The $A_r$ terms supply the other $m^2 A_r^\circ$ potential terms, and the $B_{r-2}$ terms supply $-B_{r-2}^\circ$ at their actual degrees. Thus
$$
 [(\partial_\tau+q-\nu)^2+\partial_\theta^2]U^-_{q,n}
       =\sum_{b=0}^{q-2}(n^2 A_b^\circ-B_b^\circ)U^-_{q-2-b,n}.
$$
There may be free components on less singular angular lines induced by changing the scale inside the logarithms. Keep them. For $n=0$ use this last recursion with $U^-_{0,0}=\phi_j$ and $\mathfrak S_{q-\nu}$ for $1\le q\le Q$, without logs of a frequency.

Cut off $\rho^{-1/2}\widehat S^-_{j,n}$ in the local chart. Its residual off the rim multiplied by $t$ belongs to volume $L^2$ for each fixed $n$. The strip residual starts at positive exponent $Q+1-\nu$ up to logs, and the graph errors have arbitrarily high fixed vanishing order as needed. Consequently the residual defines a bounded energy-dual load on graph-zero tests, without applying a distributional Laplacian through a nonintegrable negative power. Correct using the true outgoing inverse. This defines $Z_{j,n}$ uniquely modulo the prescribed singular part, since the difference of two constructions is energy and solves the homogeneous weak equation even through the rim. For the latter point cut bounded tests off logarithmically at distances $\epsilon^2,\epsilon$ with squared gradient cost $O(1/|\log\epsilon|)$, then use value truncation for general tests. The same construction and the angular derivative estimates work uniformly for any finite list of low $n$, with constants allowed to depend on that list.

Let $C_h$ be the free coefficients in the convention (AC4), and $q_U$ the outward pressure of the ordinary mixed total. For a height velocity $h_*$ compactly supported off the rim in the active chart,
$$
        [T_n (D_f C[h_*])_n]_j
           =\frac1{2\nu_j}\int h_* q_U Q_{j,-n}\,
                                               \frac{du}{2\pi}.    \tag{AC9}
$$
The subscript on the left denotes Fourier coefficient with $e^{-in\ell}d\ell/(2\pi)$. The matrix is determined by the following local rule. For entry $(j,h)$ use the formal positive series from (AC4) at signed order $n$ and the negative series from (AC8) at order $-n$, suppressing their opposite carriers. Denote them by $P$ and $S$. Then
$$
       (T_n)_{jh}=\frac{1}{2\nu_j}
           [t^0(\log t)^0]\int_0^\alpha
                         (S\,t\partial_tP-P\,t\partial_t S)\,d\theta .
                                                                    \tag{AC10}
$$
Only coefficients of $P$ through weight $\nu_j$ are needed.

Indeed the Eulerian derivative $Y$ is outgoing with trace $-h_* q_U/J_f$ on the support and all other conditions homogeneous. This follows by differentiating the ordinary weak pullback supported away from the rim and subtracting transport there. Its corner coefficients are the differentiated ones since the chart is fixed near the rim for this velocity. In Green's identity for $Y\partial_{\rm out}Z-Z\partial_{\rm out}Y$ the end term vanishes by the bilinear outgoing identity and all remote walls have homogeneous data. The graph term is $-\int h_* q_U Q_{j,-n}\,du$. The inner surface at $t=\epsilon$ has decreasing radius as outward direction. In the reference chart its term is exactly
$$
      \int(\widehat Z\,t\partial_t\widehat Y
                  -\widehat Y\,t\partial_t\widehat Z)\,d\theta\,d\ell .
$$
The conformal factors cancel, and the two weights remove $\rho$ from the area pairing with their derivatives canceling. The metric changes cost an arbitrarily high prescribed power of $t$ multiplying products of the fields and first scaled derivatives. Use a normalized average in $dt/t$ on $\epsilon<t<2\epsilon$. The energy correction of the singular test and its strip first derivatives have bounded $L^2$ norm there by the angular Dirichlet endpoint, as does $t\partial_\ell$ of the correction. The primal terms vanish with positive powers. The ordinary remainder at weight $\beta>\nu_j$ has strip norm $O(\epsilon^\beta)$ with first derivatives against at worst $\epsilon^{-\nu_j}$ times log powers. These estimates show that the remainder terms and sufficiently flat metric changes vanish in the average. In the finite expansion the angular integral in $\ell$ selects exactly order $n$. The averaged Green flux has a finite limit, so every negative-power polynomial and every term of positive log degree at power zero must cancel in the sum. Indeed averaging $t^a P(\log t)$ preserves the degree of the polynomial and multiplies its top coefficient by a positive number, for every real $a$. The surviving limit is exactly the constant in (AC10). This proves (AC9) for real parameters and hence for its holomorphic pullback.

There is no interaction from $h>j$. The equal-order entry is one by the leading powers and unit angular norm. For $h<j$ an entry requires $\Delta=\nu_j-\nu_h$ to be an integer, necessarily a positive multiple of four. Its factors have indices $q+r=\Delta$ from negative and positive powers. By (AC4),(AC6),(AC8), for $m\ge1$ the entry is a polynomial in $m^2$ and $\log m$ of degree at most $\Delta$ in $m$. A term of degree exactly $\Delta$ must use $l=0$ in (AC8) and the top term in (AC4). Both are log-free and on the original angular lines $\phi_j,\phi_h$. Their pairing is zero. Thus the actual degree in $m$ is at most $\Delta-2$. The matrix is real and the same for either sign of $n$. Let $D_n$ be the diagonal matrix with entries $(1+|n|)^{\lambda-\nu_j}$. For some finite $b$ depending only on the rows,
$$
 \begin{split}
       D_nT_nD_n^{-1}&=I+O((1+m)^{-2}\log^b(2+m)),\\
       D_nT_n^{-1}D_n^{-1}&=I+O((1+m)^{-2}\log^b(2+m)).
 \end{split}                                                       \tag{AC11}
$$
The second assertion follows by finite triangular elimination and the zero mode is harmless. This gives the exact normalized row change, including any lower free powers in the scaled convention. One should use (AC9) for the transformed outputs if one wants unmodified Bessel profiles through arbitrary orders.

## 5. The complete local model and its error

Fix the target precision $K$ and derivative order $d$ of (AC2)–(AC3). For all rows together let $L_0$ be an integer greater than $2\nu_{N-1}+K+2d+12$. Use a cutoff $\chi$ supported in the local translation chart and equal to one in a smaller collar. For $m=|n|\ge1$ put
$$
    S_{j,n}=\chi(t)\rho^{-1/2} e^{in\ell}m^\nu
                                 \sum_{l=0}^{L_0}m^{-l}z_l(mt,\theta).
                                                                    \tag{AC12}
$$
By (AC7)–(AC8) this has exactly the prescribed singularity modulo energy. For (AC2) the real reference profile is
$$
 \boxed{\displaystyle
    Q^{\rm mod}_{j,n,M}(s)=
        \frac{(1+m)^{\lambda-\nu}m^{1+\nu}}{M^{1+\lambda}}
        A_*(s/M)\sum_{l=0}^{L_0}m^{-l} g_l(ms/M),
             \qquad g_l(v)=v^{-1}\partial_\theta z_l(v,\alpha).
 }                                                                  \tag{AC13}
$$
The cutoff is one here for large $M$. The model is real since the recursion is real. In particular $g_0=\kappa_j K_\nu(v)/v$. Smoothness on compact positive intervals and $A_*(0)=1$ give the second assertion of (AC2), with the stated derivatives. Taylor expansion of (AC13) in $M^{-1}$ and $m/M-1$ is available through any chosen fixed order by taking $L_0$ sufficiently large.

We give explicit latitude for the regularity choices. For (AC2)–(AC3) take graph jets zero through order $P-1$ with $P>L_0+4$ and $C^{P+2d+12}$ bounds. For the strip expansions used in (AC4), enlarge $P$ to exceed $\beta+6$ if necessary and enlarge the number of controlled derivatives as in §2. For instance with $J$ shifts, one may start the initial energy estimates with $d+4J+4\lceil\beta\rceil+20$ angular derivatives and bound the graph through $P+d+4J+4\lceil\beta\rceil+30$ in addition to the first requirement. These are fixed finite choices. The graph jets hold pointwise along the whole rim; the indicated tangential derivatives of those identities also vanish.

Let $R_{j,n}$ be the classical local Helmholtz residual of (AC12) away from the edge, extended by zero outside the model chart. Then
$$
          \|\partial_\ell^b R_{j,n}\|_{L^2(\text{volume})}
                       \le C m^{\nu-L_0+b}
                          \qquad(0\le b\le d).                    \tag{AC14}
$$
For the reference equation the scaled potential is $A(z_*)-m^{-2}B(z_*)$, $z_*=(v/m)e^{-i\theta}$. Its Taylor expansion through $L_0$ is $1+\sum_{r=1}^{L_0}m^{-r} D_r(v e^{-i\theta})$, with remainder at most $C m^{-L_0-1}(v^{L_0+1}+v^{L_0-1})$. The scaled operator is $-\Delta_{\rm wedge}$ plus this potential. The equations (AC5) cancel terms through $L_0$. For remaining products $D_r z_l$ with $r+l>L_0$ the scaled area norm is finite. When $l>Q$ the profile is already in energy at zero. For $l\le Q$ the polynomial vanishes at least to order $L_0-Q-1>\nu$, which absorbs every singularity of (AC7). The Taylor remainder also absorbs them. At infinity use exponential decay for the fixed finite list. Thus the scaled reference residual is $O(m^{-L_0-1})$ in scaled area norm. Restoring $m^{\nu+2}$ and the norm volume factor $m^{-1}$ gives (AC14) at $b=0$. Derivatives of the cutoff cost only exponentially small terms in this estimate. This argument never estimates the unsubtracted singular test in volume $L^2$.

For the geometry error use the formula in §2. Its bound is a constant times
$$
                   t^{P-1}|D^2 S_{j,n}|+t^{P-2}|D S_{j,n}|.
$$
The same coefficient powers hold after the indicated angular derivatives. For $v\le1$, every physical derivative of fixed order $h$ on the model is bounded by $C m^{\nu+h} v^{-\nu-h}$ by (AC7). Logarithms there are multiplied by strictly higher powers than $v^{-\nu}$. For $v\ge1$ use $C m^{\nu+h}e^{-c v}$. The scaled worst factor at zero is therefore $v^{P-3-\nu}$, square integrable in scaled area by our choice of $P$. The volume norm costs $O(m^{\nu+2-P})$. Each additional angular derivative can cost at most one power of $m$, proving (AC14) for the full residual. Smooth bounded factors relating classical and weak volume loads do not change the estimates.

On a graph band where $v=mt$ belongs to a fixed compact positive interval, every derivative through order $d+3$ of this residual **in coordinates scaled by $m$** is $O(m^{\nu+1-L_0})$. This follows by the differentiated Taylor expansions on fixed scaled annuli and $m^{-h}|D^h e|\le C m^{-P}$ there for $h\le P$. All balls can be chosen so their doubles still have $v$ bounded above and away from zero and meet at most one boundary face.

Solve for $Y_{j,n}=Z_{j,n}-S_{j,n}$ by the outgoing inverse on the opposite load. Its local energy is $O(m^{\nu-L_0})$ by (AC14). This is the correct correction by (AC8) and energy uniqueness. On an $m^{-1}$-scale graph band as above, its rescaled $H^1$ norm in a unit ball is at most $C m^{1/2} m^{\nu-L_0}$ by local $H^1\hookrightarrow L^6$ before scaling. The rescaled load, now including $m^{-2}$ from the equation, is $O(m^{\nu-1-L_0})$ with its available derivatives. On a smaller ball the $H^{d+3}$ norm is bounded by $C m^{\nu+1/2-L_0}$ by the smooth homogeneous Dirichlet estimate. To see the uniformity, flatten the fixed face. In rescaled coordinates the coefficients and needed derivatives have uniform bounds and the real part of the principal form remains positive for the complex parameters. Tangential differences with a cutoff first give the second derivative estimate, recovering the normal second derivative from the equation. Induction on tangential differences and then on the number of normal derivatives gives the estimate through the stated order. The same estimate applies to the fixed finite low modes on compact patches away from the rim. By embedding, returning to normal pressure gives
$$
    m^{-1-\nu}\partial_{\rm out}Y_{j,n}
            =O(m^{1/2-L_0})
$$
in scaled derivatives through order $d$. Ordinary angular derivatives and removal of the carrier cost at most $C m^d$ altogether. Dropping $J_f/J_*$ from the demodulated model costs $O(m^{1-P})$ in this normalization with the indicated angular and scaled radial derivatives. Indeed the graph variation is flat to order $P$, and tangential derivatives leave the vanishing powers of its coefficients intact. The fixed chart pressure of (AC12) is thus (AC13) with the error in (AC2), using $m\asymp M$. This proves both parts of (AC2).

## 6. Control away from the diagonal

The demodulated model pressure on $0<t<t_*$ is bounded by $Ct^{-1-\nu}$ with its $d$ angular derivatives. Indeed for $mt\le1$ every profile has $|g_l(mt)|\le C(mt)^{-1-\nu}$ by (AC7), including possible log terms above the leading power. For $mt\ge1$ the exponential bounds are stronger. After removal of $e^{in\ell}$ the angular derivatives in the model meet only smooth coefficients. All constants apply also to the cutoff. Integration in $dt$ on $t>a_0/M$ gives the contribution $C_{a_0}M^{\nu+1/2}$ in (AC3).

For the correction the localized angular derivative estimates of §2 with (AC14) give
$$
     \|\partial_\ell^bY_{j,n}\|_{H^1(\text{inner chart})}
                      \le C m^{\nu-L_0+b}\qquad (b\le d).
$$
The differentiated loads are $L^2$ by (AC14), and derivatives of the coefficient matrix multiply previous energy derivatives in the weak estimates. Use cutoffs in successively smaller charts, all containing the active region with fixed margins. No derivative with respect to a global rotation of the apparatus is taken.

On $t\asymp r_*$ use balls of radius comparable to $r_*$ meeting the Dirichlet face alone. Scaled $H^2$ and the first-derivative trace bound give
$$
   \|\partial_\ell^b\partial_{\rm out}Y_{j,n}\|_{L^2(\text{wall annulus})}
                 \le C r_*^{-1/2}m^{\nu-L_0+b}\qquad(b\le d).
$$
Indeed the costs in the trace after scaling are $C r_*^{-1/2}$ times the sum of the first derivative norm, $r_*^{-1}$ times the volume norm and $r_*$ times the load norm on the enlarged volume annulus. Dirichlet Poincaré controls the middle term on face balls. The operator commutators require at most $r_*D^2$ of earlier angular derivatives, bounded on slightly larger annuli by the same scaled estimates and induction. The metric factors are smooth, and $dt\,d\ell$ is uniformly comparable to surface measure there. Bounded overlap gives the displayed bound. Demodulation costs at most the same power of $m$ by the product rule. Sum squares on dyadic annuli with $r_*\gtrsim a_0/M$, where the sum of $r_*^{-1}$ is $O_{a_0}(1+M)$. Since $\nu-L_0+d<0$, this proves (AC3) for nonzero orders. For $n=0$ use the fixed singularity from §4 and the bound $t R_{j,0}\in L^2$ with the needed angular derivatives in place of (AC14). Angular Poincaré then gives a bounded dual load for the angular energy estimates, and $r_*\|R_{j,0}\|_2$ is bounded on each annulus. The explicit finite singularity has the same $Ct^{-1-\nu}$ pressure bound. This proves (AC3) also at zero.

All coefficient estimates in the active region hold in the complex neighborhoods described above. The residuals are holomorphic in their asserted load spaces by the fixed-profile formulas. The operator inverse gives energy holomorphy of the corrections. For the stronger local norms, Cauchy integrals on smaller parameter balls satisfy the same estimates by the uniform local Hilbert estimates and weak compactness, giving holomorphy and then the corresponding estimates after Sobolev embedding. In particular differences are bounded by the stated orders times the size of the parameter difference on smaller balls. For any fixed finite set of test orders on compact patches off the rim, operator-norm comparison of the localized inverses also gives continuity of those pressures: use the cutoff of §4 and the local estimates on smooth faces, applying the difference equation in the presence of coefficient changes.

Under a real local rotation (F17) with constant shift $\eta$ near the cutoff and all active supports, the translated test normalized by $e^{in\ell}$ is the pullback of the original one multiplied by $e^{-in\eta}$ by (AC8) and uniqueness. For complex parameters solve with the same prescribed carrier in the shifted coordinates. There is no exponential cost in (AC2)–(AC3), as the estimates apply directly to those shifted problems. Holomorphic variation of the two real output components also uses the partner $\overline{Q_{j,-n}(\bar e,\bar\eta,\ldots)}$ at frequency $n$, conjugating all parameters. This is holomorphic by conjugation of Taylor coefficients and has the very same real model with carrier $e^{in\ell}$. This step changes no physical incident data.

All orders in this result are finite and fixed before choosing regularity and neighborhood bounds. The dependence of the constants and widths on these choices is not eliminated by triangularity or by angular demodulation.

### focus-jets.md, conventions and regularity for the helical comparison

We expand explicitly on the applications of the preceding estimates. The analytic parabolic variables used below are
$$
     t e^{-i\theta}=S+\mathrm i X_0,\quad
     \xi=1+(S+X_0)/2,\quad\eta=1+(S-X_0)/2,\quad
     \varrho=\xi\eta,\quad x_0=(\xi^2-\eta^2)/2.                 \tag{F28}
$$
They give precisely the stated conformal map. The vertical-translation chart applies in the smaller mixed collar, including at complex shifts. The flat heights are extended by zero past the rim. Inside the physical strip the conjugated meridian potential at integer character $n$ is $H^2(k^2+(1/4-n^2)/\varrho^2)$. All coefficients and pressure transformations in the proof use three-dimensional cylindrical volume. We use $(\mathrm{AC}4)$ throughout to specify the regular free coefficients.

Hereafter **focus-jets.md §3** means the regular strip expansion proved in rooms-oblique-any.md §2 together with the following consequences. For the comparison subtract the regular coefficients of the chosen exact local solution (Y1) from the coefficients of the normalized mixed field to get $a_j(\ell)$. The same expansion applies to the difference since the operator change on the germ is flat to every needed order. With all $a_j$ zero through index $K$ and $\nu_K<\beta<\nu_{K+1}$ avoiding the exceptional powers, the conjugated field difference is $O(t^\beta)$ in the strip norm. With arbitrary differences the explicit lower terms through that weight are linear combinations of the $a_j$ and their angular derivatives by (AC4). The pressure therefore splits as
$$
             q=q_{\rm germ}+q_a+e,\qquad
 \|e(su,\ell)\|_{H^d_\ell L^2(1<u<2)}\le C_d s^{\beta-1},\qquad
 |q_a|\le C t^{-1/3}\sum_{j=0}^K\|a_j\|_{C^b}.                    \tag{F30}
$$
For the last bound use the leading $t^{2/3}$ and the strict margins of all higher powers with logarithms. The pressure estimate follows by tracing the first derivatives on the translated strips and dividing by $t$. Flat metric changes times the finite terms may be included in the error. For a fixed smaller collar use smooth cutoffs for all expansions away from zero.

Higher fixed derivatives of remainders on a compact translated strip follow from the equation by tangential differentiation, recovery of the second normal derivative and Sobolev embedding, enlarging the initial regularity count. In detail, use the unweighted estimates on scaled single-face and interior balls to estimate all fixed derivatives of the original field with the corresponding scale factors. Boundary tangential differences preserve zero Dirichlet values, or one reflects evenly through the flat Neumann plane. Coefficients and their scaled derivatives are bounded on these balls. Thus all fixed differentiated flat errors are above the chosen weight by using sufficiently many vanishing jets. The equation for the remainder on translated strips has the fixed transverse Laplacian as principal part after putting those errors on the right. The remaining potential with two azimuthal derivatives gains two powers, so at each successive regularity step one uses two more azimuthal estimates from the same strip proof. Since all operations use finitely many inverses and bounded estimates on smaller charts, the coefficients and remainders have the corresponding bounds for nearby geometries and for small complex shifts. They vary holomorphically for holomorphic pullbacks: the energy solution is holomorphic by (F16), local estimates give the same bounds in the stronger spaces for Cauchy integrals on smaller balls, and extraction is by the fixed strip inversions. This argument requires a finite number of graph derivatives fixed before taking a sufficiently small radius. The later estimates at large higher norms use a polynomial bound proved separately in helix-limit.md §2.

For the high-frequency controls and just the finite initialization take the reciprocal normalization in (AC9)–(AC10). Use both real components of
$$
      \mathcal R_{j,n}=(1+|n|)^{\lambda-\nu_j}
                   [T_n(a_{l,n})_{0\le l\le K}]_j,\qquad
                   \lambda=\nu_0,                                \tag{F31}
$$
after the character shift described in helix-start.md. This transform and its inverse have at most polynomial growth in the absolute character $n$ by the finite triangular recurrence. At fixed lower order the coefficients converge under (TS7) and graph convergence on the indicated local balls. Indeed local energy converges on the larger chart by (TA3). A difference of local solutions after pullback satisfies the same local equation with a load from coefficient differences times the comparison solution. The differences of graph errors are flat to the required finite order and small in the corresponding weighted bounds. The localized angular differences, scaled estimates and strip calculation therefore give convergence on smaller charts. The same argument applies to the regular corrections of the singular tests at any fixed frequency. The explicit singular models agree up to changes of the local operator in their cutoff errors. Every such error has the stated local load bound, so (TS7) controls the energy correction.

**focus-jets.md §4** denotes (AC2)–(AC3) applied to the high columns. In (AC9) the projected area is $(1-t/\sqrt2)\,dt\,d\ell/\sqrt2$. For input $M^{1-\lambda}h(Mt)$ and leading pressure $\phi'_1(\alpha)t$ after character removal, the limit moment is therefore
$$
        L_j(h)=\frac{\kappa_j\phi'_1(\alpha)}{2\sqrt2\,\nu_j}
                              \int_1^2 h(s) K_{\nu_j}(s)\,ds .     \tag{F33}
$$
In (AC13) the first weight-adjusted profile for $z=|n|/M$ is $z^{1+\lambda}\kappa_j K_{\nu_j}(zs)/(zs)$ with an additional common smooth factor $1+O(M^{-1})$ for $z$ near 1. Hence relative character shifts of one unit must be retained even though estimates of the errors may use (AC3). We will use the analytic-in-$1/M$ model through relative order one only. The exact higher-order columns will act through a different signed-test convention; the two sets of rows are related by a triangular change with polynomial costs on finite blocks.

### helix-start.md

## 1. Prescribed germ and output coordinates

Normalize the circular rim to radius one, and take $k>0$ with $k^2+1/4$ irrational. As usual use $\ell=\arg(z+iy)$ and the coordinates and angular modes of rooms-oblique-any.md. Write $\nu_j=(2j+1)2/3$. We use the analytic local Helmholtz germ
$$
       U_b=e^{i\ell}(U^{(2)}+b U^{(6)}),\qquad b\text{ near } i,    \tag{Y1}
$$
where the two real meridian factors are regular at the rim, symmetric under $x\mapsto-x$ and vanish on both parabolas $\xi=1$ and $\eta=1$. For the conjugated meridian fields the first starts at order two with coefficient 1 and has zero free coefficient at six; the second starts at six with coefficient 1. We give a direct construction. For real $c$ let $F_c(1)=0,F_c'(1)=1$ solve
$$
        F_c''+s^{-1}F_c'+(k^2s^2-s^{-2}+c)F_c=0 .
$$
Symmetrize $F_c(\xi)F_{-c}(\eta)$ in the two variables. The product equation follows from the Laplacian in (F28) with the additional angular potential $-(\xi\eta)^{-2}$, since $(\xi^2+\eta^2)/(\xi^2\eta^2)=\xi^{-2}+\eta^{-2}$. The order-two term is independent of $c$. The difference from the product at zero has first homogeneous term, writing $X_1=\xi-1,X_2=\eta-1$,
$$
 c^2\left[\frac{X_1^5 X_2+X_1 X_2^5}{120}
                        -\frac{X_1^3 X_2^3}{36}\right]
$$
for the symmetrization by averaging. Indeed the first term of degree $j$ in the parameter occurs at order $2j+1$ in a factor with coefficient $(-c)^j/(2j+1)!$ by the ODE. Thus the degree-six difference is nonzero for $c\ne0$ and has angular factor $\phi_4$ in the straightened equation. Normalization and linear combination give the asserted basis. The free-coefficient convention at a resonance uses the polynomial particular solution with zero constant in its resonant angular projection, as in focus-jets.md §3.

Choose any fixed large integer $K\ge10$. Put $b=i$ in (Y1) once and for all. Extract coefficients through $j=K$ in the expansion of the mixed solution divided by its positive gain. From all coefficients subtract the corresponding coefficients of this fixed local solution. Call these differences $a_j(\ell)$. No row is omitted. The system of equations through a given index is unchanged on adding further equations of higher index. The local comparison uses every forced correction of the analytic model.

Use also the normalized output (F31) for the differences. Put the Fourier index of the output at $m=n-1$, that is, demodulate the complex coefficient by $e^{-i\ell}$ after the row transform. Take real and imaginary parts there. In particular at a nonzero relative order $m$ we use both the original row at $1+m$ and the conjugate row at $1-m$. This convention is crucial since there is no independent complex height on the two sides.

## 2. A reference with prescribed finite jets

Use the fixed smooth radial central graph of the opening of the proof and the isolated mixed scattering problem. Choose an $M$-even Herglotz illumination of angular character one about the $x$ axis to make its mixed total have the coefficients of $U_i$ in (Y1) through $K$. Such a wave is available by the following finite interpolation argument. For precision, the scalar angular potential changes by $-d^2/\varrho^2$ in the conjugated meridian. The negative-power construction and coefficient Green pairing are identical since this is analytic across the collar. Pair with tests of character minus one. The maps from whole even incident waves of character one to the coefficients are linear. A nonzero annihilator would give an outgoing singular test combination with nonzero most negative power and with zero far-field pairing against all such smooth densities. The far field is even in $x$, has character minus one, and is analytic by the compact-source representation. Vanishing of its pairings forces it to vanish, by varying smooth latitude densities on any open interval inside $0<\omega_x<1$ and then continuing. Rellich and continuation contradict the singular power. Thus the coefficient map is onto the finite complex target. In particular this argument makes no assertion of a real-frequency pole of the pure unperforated graph.

For every fixed relative order the real derivative onto these rows is surjective on profiles supported in any open inner parabolic subcollar. Briefly for $m\ne0$ use complex heights at $m$ accompanied by their conjugates at $-m$. The rows from absolute orders $1+m$ and $1-m$ after conjugation of the latter have conjugate primal meridian factors. A dependence with highest singular order $\nu_j$ must cancel its leading term. Through relative order two the primal factors coincide; in the two reciprocal terms the quadratic corrections differ by a nonzero multiple of $m/(1-\nu_j)$, so the cancellation cannot persist. For $m=0$ the projected phases in the primal start at $2,6$. At the first signed singular power $q=-\nu_j$ the reciprocal phases would need a gap of four also. The comparison of quadratic terms gives $(1+q)(5+q)=21$, with roots $2$ and $-8$, neither an allowed negative exponent. Here the quadratic potential $k^2-3/4$ is nonzero. This argument includes the full row at six. Integer shifts and resonance terms of relative order four or more do not enter this comparison. Additional details of this argument are given just below.

### Details for interpolation and rank

For interpolation take linear combinations of singular tests with carrier $e^{-i\ell}$ in the isolated radial problem. In the bilinear Green formula the inner boundary gives the same triangular map as (AC10), including the nonzero row constants. The outgoing-outgoing contribution at infinity vanishes. For an even incident plane pair the far-field evaluation rule follows by even reflection of the outer hemisphere with half the full integral. More explicitly if $Z$ is the outgoing correction being paired with an entire solution $H$, and equals $\Phi_k*F$ outside a ball by (DC6), then
$$
   \int_{\partial B_R}(H\partial_r Z-Z\partial_r H)
                                  =-\int H F .
$$
This is Green's formula for the cut-off correction on the full ball. For $H=e^{ik\omega\cdot X}$ the last expression is minus the FF4 amplitude in direction $-\omega$. Integrate against smooth complex densities of character one in the incident direction, even in its $x$ coordinate. Their plane integrals transform with character one by changing variables under rotations about $x$. They separate the opposite character because multiplication of the two azimuthal factors gives one up to a constant phase. Thus any annihilator of interpolation would force the singular combination's far field to vanish as claimed.

For the rank proof one can use the whole open interval $0<t<\delta_0$ for the compactly supported profiles, so that no boundary analytic-continuation theorem along the wall is necessary. Finitely many selected profiles are automatically supported in a common subinterval with positive lower endpoint. At fixed absolute order $n$ and signed starting exponent $q=\pm\nu_j$ the flat transverse normal derivative of the conjugated field, with common real metric removed, has relative coefficient $-v_n/(4(1+q))$ at order two, with $v_n=k^2+1/4-n^2$. This follows by (AC1), since the constant term of the potential is $v_n$, the relative-one term of the field is zero and the shift by two has denominator $(q+2)^2-q^2=4(1+q)$. Other free powers in the real or imaginary combination can occur at a relative gap of $4/3$, but do not contribute to order two, since none differs by two and the forced increments are integers at least two. There is no logarithm at this comparison order. For $m>0$ the two orders $1\pm m$ give difference $m/(1+q)$ at the same leading negative power. Both scalar inputs after conjugating one output use the same arbitrary complex profile. The comparison applies also at $m=1$, where one character is zero.

For the real input $m=0$ write the annihilator as $\Im(U_x Z_x)=0$ along the meridian wall, using $U$ and $Z$ now for meridian factors, and absorbing complex coefficients into the singular combination $Z$. The same identity holds after replacing both derivatives by the flat transverse derivatives just used. The leading coefficient of $Z$ at its most negative power $q$ must be real. Since $\Re U$ starts at order 2 and $\Im U$ at order 6, the imaginary derivative of $Z$ must have a nonzero leading term at signed field power $q+4$, with no earlier one. This follows by dividing the identity by the real derivative of $U$, nonzero sufficiently close to the rim. In particular no flat alternative for the imaginary part needs to be excluded separately. The expansion of this component follows from the signed negative series and the regular energy series: after subtracting the explicit signed terms through zero the remaining equation has real coefficients and a forcing given by the omitted positive powers. Equivalently continue the finite signed recursion past all powers needed for the comparison and apply the regular weighted proof to the resulting smooth-order remainder, taking the truncation high enough. As the recursion is real and a free angular mode has nonzero normal derivative, the first nonzero exponent in a component is free. Comparing order two relative to the leading product in the identity gives
$$
 -\frac{v_1}{4}\left(\frac17-\frac13\right)=
 -\frac{v_1}{4}\left(\frac1{5+q}-\frac1{1+q}\right).
$$
This gives the excluded roots in the text. These comparisons are unchanged by any real triangular normalization of the reciprocal basis. Absence of a nonzero real annihilator gives surjectivity onto the finite real target and lets one choose fixed smooth compactly supported inverse profiles, acting independently at each fixed signed relative frequency.

## 3. Large relative orders and a fixed low-row inverse

We give the control estimate also because a smaller fixed system of rows must remain controllable during the induction. Take signed order $m\ne0$, $M=|m|$ large. For the two character entries before taking real and imaginary parts, the main profile of the reference pressure has factor $e^{i\ell}$ and real meridian leading term $c_1t$, $c_1=\phi_1'(\alpha)\ne0$. The imaginary part of that meridian starts at $t^5$. Hence the scaled singular-test response to a real radial profile $M^{1-\lambda}h(Mt)$, in the notation of (F31) and (F33), has the two expansions
$$
          L_j(h)+M^{-1}\left(P_j(h)\pm\operatorname{sgn}(m)
                                      L_j^1(h)\right)+O(M^{-2}),   \tag{Y2}
$$
where $\lambda=2/3$, $L_j$ is as in (F33), $P_j$ real, and $L_j^1$ is the same moment with $K_{\nu_j}(s)$ replaced by $(\lambda+s\partial_s)K_{\nu_j}(s)$. In (Y2) the second response means the conjugate partner multiplied by the same input coefficient. To verify (Y2) use the real model of rooms-oblique-any.md at $|1\pm m|=M\pm\operatorname{sgn}(m)$. Its leading normalized function is $z^{1+\lambda}g_{\nu_j}(zs)$, $z=|1\pm m|/M$ and $g_{\nu_j}(s)=\kappa_j K_{\nu_j}(s)/s$. The remaining real terms of relative order one, including the change of row weight from $|n|$ to $1+|n|$, give the common $P_j$. Taylor expansion on $1\le s\le2$ proves the formula. Only the real reference term is used at these two orders.

The $2(K+1)$ real rows $L_j,L_j^1$ are independent. For the largest remaining $\nu_j>2$, the two negative powers $-\nu_j,-\nu_j+2$ of $K_{\nu_j}$ have nonzero coefficients and are not shared by any lower order through this comparison. This follows by the Frobenius recurrence, since the gaps between distinct ordered positive exponents are positive multiples of $4/3$ and none equals two. The statement about the second coefficient also follows by substituting the leading power in the ODE, giving $1/[4(1-\nu_j)]$ relative to it. For the integer two the second power is zero with the same nonzero coefficient, and $K_{2/3}$ has no such power. For $2/3$ alone the two functions are independent by the ODE. Comparing the highest remaining pair recursively proves the assertion. The nonzero leading coefficient follows from the normalized decaying Bessel solution or its positive integral.

Choose the strong profiles so $L$ gives successive unit vectors. For the weak profiles choose $b$ with $L(b)=0$, $L^1(b)$ the desired unit vector, then $b_1$ with $L(b_1)=-P(b)$. Use weak height $M^{2-\lambda}(b(Mt)+M^{-1}b_1(Mt))$. The half-sum of the two outputs from (Y2) then tends to zero for this column, and their difference divided by $2i$ tends to $\operatorname{sgn}(m)/i$ times the unit column. Multiply that input column at $m$ by $i\operatorname{sgn}(m)$ to obtain the real second component. The multipliers at opposite orders are conjugates. The strong columns already give identity on the first components and zero on the second in the limit.

For clarity, (Y2) computes the model part of the pressure, with height supported on $1<Mt<2$. For any nearby experiment split the actual pressure into this **fixed analytic** germ pressure, the correction from finitely many $a_j$, and the remainder of the weighted strip expansion of focus-jets.md. Take the weight between $\nu_K$ and $\nu_{K+1}$. The remainder on $t\asymp1/M$ is bounded by $C M^{1-\beta}$ in $L^2(dt/t)$ with fixed angular derivatives, $\beta>\nu_K$. The strong model multiplied by the real dual parametrix has only the indicated output character after demodulation. The dual errors and the primal remainder on comparable input and output orders have entries bounded by $C M^{-\epsilon}(1+|l-m|)^{-4}$ for some $\epsilon>0$, with $l$ the signed relative output order. Indeed the weak column costs only one extra power of $M$, the primal remainder is smaller by $M^{2-\beta}$, and the dual parametrix error can be made of any fixed inverse power. Remove the characters and integrate by parts four times. For noncomparable or opposite orders use the rough demodulated estimate and arbitrarily many fixed rotation derivatives as in §4 of focus-jets.md. This gives a summable tail with both row and column sums tending to zero on high columns. At low orders use §2 to choose compactly supported profiles giving identity at the reference. The columns are continuous in the two local inputs, including the full $\ell^2$ tail by the same demodulated estimates. Therefore the regular matrix is within $1/4$ of identity on every Fourier block, first choosing the high cutoff and then taking the two local errors and perturbation ball small enough. The contribution of the finite coefficient differences is bounded by (F35), now using the appropriate fixed orders.

For the localized rotation (F17), multiply the pulled-back normalized total by $e^{-i\tau}$ and its conjugate partner by $e^{i\tau}$ for real $\tau$, then continue these formulas holomorphically. This gives exactly the shift of the two real demodulated outputs. The reference illumination has angular character one, so the reference solution in the active chart after this adjustment stays unchanged on the shift disk, by continuation from real rotations. It need not be unchanged in the transition of the cutoff. The two local comparisons there remain valid for the deformed forms by (F16). In the finite apparatus this is a change of evaluation coordinates and multiplication of a test quantity. The incoming plane in the physical problem is unchanged.

Now implement the actual comparison of the preceding local comparison. In the sampling of focus.md §5 use just $\{1,M\}$, allow both signs of $y$ and use the negative half-space representatives of the even target measure. There are two terms instead of four. The general modulation $2 A w_1/(C w B_0)$ there is unchanged with $w_1$ representing the target via that two-term sum. The mixed Hessian and second-moment arguments hold verbatim with fewer images and fixed separation from $x=0$. Use the actual thin connections of the mirror-tree papers without $J$. The nonrotation modification and the single hidden component argument do not require $J$. Obtain the two local comparisons at the initial accuracy, and apply the analytic block iteration of focus-jets.md §5 at this fixed $K$ with the new columns. The same proof applies since the column norms grow at most polynomially, the residual contribution is (F35), and the two real component shifts conjugate the matrices exactly. We obtain an actual finite configuration with **all** differences $a_j=0$ through $K$. The controls are real and analytic in the azimuth in a fixed positive strip, smooth and flat at the rim. The translated norms at every fixed differentiability order are finite on a slightly smaller strip by the summable estimates of that iteration.

There is also a fixed controllability property for just the rows $0\le j\le9$, chosen on the same reference before the cloud and final iteration. Apply §§2–3 separately to that smaller list. Fix the resulting controls, the required finite graph regularity $P_0$, local comparison tolerance and small shift width **first**. Their high supports are $1<|m|t<2$ and the low ones are compact inside the parabolic collar. At every sufficiently close graph in these fixed norms, on every block of relative orders $|m|\le L$, the derivative matrix on these columns has bounded inverse on all allowed shifts provided
$$
     C(1+L)^{b_0}\sum_{j\le9}\|a_j\|_{C^{b_0}}\le1/4              \tag{Y3}
$$
there, for some fixed $C,b_0$. This is the preceding regular estimate plus the finite coefficient contribution, without using a strip loss when the coefficient norms are already bounded. Passing between (F31) and any other fixed triangular convention on these ten rows costs at most another polynomial in $1+L$. In particular one may take the canonical negative-test convention at every order, as used below. The synthesized heights for the inverse have every fixed $C^l$ norm bounded by a polynomial in $1+L$ times the block norm. Their support has $t\ge c/(1+L)$. All are in a fixed chart about the rim.

Only the required derivative counts for the ten rows are fixed before $K$. Choose $K$ as large as needed after these counts. The reference illumination through $K$ comes next, followed by the actual ten-row profiles, bounds and usable shift width, all before setting the cloud tolerance. See helix-limit.md §1. Require the initial construction for the larger list to stay inside a smaller neighborhood for these bounds, including on the common small strip. This is possible by taking the comparison errors and displacement sum small in all the specified finite norms. The exact lower coefficients satisfy (Y3) automatically. We do not claim the bound (Y3) from small shape displacement alone.

### focus-jets.md §5. Initial exact correction and shifts

We give the iteration used above and its shifted estimates. A holomorphic scalar field map $u(s,H)$ has a companion $\overline{u(\bar s,\bar H)}$ on the complexified real graph space. Taking the half-sum and the difference divided by $2\mathrm i$ defines the two holomorphic components. For the demodulated output include the fixed character and the rephasing of helix-start.md in this rule, conjugating the entire expression in the companion. A translated finite real height is inserted in (TA1) as $H=T_s h$, $T_s h(\ell)=h(\ell+s)$. Real rotations rephase the total by $e^{-is}$ near the edge, leaving the comparison germ unchanged after this operation. Hence each transformed output at relative order $m$ acquires exactly the factor $e^{ims}$ for the **same physical** unshifted height. The statement continues entrywise to complex $s$ by holomorphy. Matrix entries in relative row $l$ and input order $m$ acquire $e^{i(l-m)s}$. A block inverse in the shifted norms is therefore estimated by the ordinary matrix inverse at each shifted graph. One needs only imaginary shifts $s=i\tau$, $|\tau|\le\sigma$, on a disk fixed in advance. For any finite polynomial iterate whose translated norms are in the small ball, these identities follow by continuation along the imaginary segment (small open neighborhoods of that segment suffice). For limits they follow by continuity on the retained strip. Local angular differentiation for test estimates at a shifted chart can also be performed by an additional **real** rotation on a smaller region by the same change of variables. In particular no exponential character bound on the equation with the exterior rotated is needed.

Take $|\cdot|_\sigma$ to be the supremum of the $L^2$ norm of the two-component rows at these shifts, with the usual square sum over the finite coefficient list. For graphs use the analogous supremum of the indicated smooth norm. The end shifts bound positive and negative Fourier coefficients separately. Passing to width $\sigma-d$ bounds every fixed angular derivative by $C d^{-b}$ times this norm by summing the exponential series. It bounds the tail above $L$ in $L^2$ by $2e^{-Ld}$ times this norm by Parseval. The basis change (F31) costs only an extra fixed power of $d^{-1}$ in estimating unscaled coefficients on the smaller strip.

On the block through $|m|\le L$ the omitted lower coefficients in (F30) contribute to the synthesized derivative, at shifts through width $\sigma-d$, an operator of norm at most
$$
                  C(1+L)^b d^{-b}|\mathcal R|_\sigma .             \tag{F35}
$$
Indeed on these supports $t\gtrsim (1+L)^{-1}$, every individual height costs at most a polynomial in $1+L$ in fixed smooth norms by (Y2) and the fixed low profiles. Use (F30), (AC3), the polynomial row factors, and the same count for the number of entries. To justify the uniform bound for the complementary regular matrix in helix-start.md §3, first fix the finite list of rows, a nonexceptional weight $\beta>\nu_K$ below the next exponent, then the rough polynomial growth exponent from (AC3) and the height bound. For $|l-m|> |m|/3$ integration by parts in the demodulated coefficients more than this polynomial degree plus six times gives entries bounded by $C(1+|l-m|)^{-5}$ since $|l|+|m|\le 7|l-m|$ there. For smaller differences the diagonal estimates of (Y2) and the differentiated errors from (AC2), (F30) yield the summable bounds stated there. The column and row sums of the errors on columns above a sufficiently high fixed threshold are small, controlling the square-sum norm by Cauchy–Schwarz. Finitely many selected low columns converge in that norm by the same tail bounds. This applies at all shifts, using the two companion maps. The reference itself after rephasing has exactly its original target coefficients for all these shifts by continuation from real rotations in the constant part of (TA1). Its remote portion is not asserted to be invariant under the rephasing.

Choose the finite angular counts for these estimates, the graph norm $C^P$ needed for all their estimates and two shape derivatives, then the neighborhoods and shift disk. The coefficient map (F31) has bounded second derivative from this graph ball to the square-sum output by the local holomorphic bounds, shrinking the ball. The regular matrix error is at most $1/4$ before (F35). Choose a small fixed starting width $\sigma_0$, set $d_j=\sigma_0/(j+10)^2$, $\sigma_{j+1}=\sigma_j-2d_j$, $L_j=\lceil L_0(3/2)^j\rceil$.
 If $r_j=|\mathcal R_j|_{\sigma_j}\le e^{-L_j d_j}$, the total matrix error is at most $1/2$ at width $\sigma_j-d_j$ by (F35), for $L_0$ large. Use the inverse of the **projected** derivative on this block applied to the negative projected output. Synthesize the heights with the columns just constructed. The correction has norm at most $C(1+L_j)^{b'} r_j$ in shifted $C^P$ on the intermediate strip. This follows from the conjugacy of the matrices and the polynomial column norm there. The linearized update leaves only the tail beyond $L_j$, with intermediate norm at most the same polynomial times $r_j$ by the derivative bound. On the new strip this tail has the additional factor $2e^{-L_jd_j}$, and Taylor's formula bounds the nonlinear remainder by the square of the graph correction times a constant. Thus
$$
         r_{j+1}\le C(1+L_j)^{2b'+2}e^{-2L_jd_j}
                                     \le e^{-L_{j+1}d_{j+1}} .
$$
Here $L_{j+1}d_{j+1}\le(3/2+1/L_0)L_jd_j$, and $L_jd_j$ dominates the polynomial logarithms uniformly on increasing $L_0$. The increments are summable, arbitrarily small in the required finite graph counts by choosing $L_0$ large, and summable also in every fixed higher norm by the same column estimates with higher polynomial powers. Each increment vanishes near the rim and their smooth sum is flat. Take the comparison accuracy in (TS7) and the passive coefficient small enough for the initial bound **after** fixing $L_0$. This is possible by the local comparison at the exact reference with zero transformed residual throughout the starting disk. The limiting shape is real, all rows vanish by continuity on the smaller strip, and each radial slice away from the rim has locally finite angular spectrum in its control part by the support rule. The same proof of the regular matrix bound applied just to the ten initial rows gives exactly the conditional continuing estimate (Y3).

We next change to the fixed negative-power convention for each higher finite list, still at the same geometry. Use the following two local calculations. The estimates on complexified rotations in them are those of (TA1) above. The order-six parameter of (Y1) stays fixed.

### mirror-helix-local.md

## 1. Normalization

Use the conjugated meridian variables of rooms-oblique-any.md and helix-start.md,
$$
  \varrho+i x_0=1+t e^{-i\theta}+t^2 e^{-2i\theta}/4,
  \quad 0<\theta<\alpha=3\pi/4,\quad t=\sqrt2(1-\varrho)
                         \quad\hbox{on the Dirichlet ray}.
$$
Set
$$
 \nu_i=(2i+1)2/3,\qquad \phi_i(\theta)=\sqrt{2/\alpha}\cos(\nu_i\theta),
 \quad c_i=\phi_i'(\alpha)\ne0,\quad
 v_n=k^2+1/4-n^2,\quad a_n(q)=-v_n/[4(1+q)] .
$$
We need $v_1\ne0$. For a zero-trace field use the flat pressure
$t^{-1}\partial_\theta(\sqrt{\varrho}\,U)$ on that ray. The reference physical pressure adds the real factor $(d\sqrt{\varrho})^{-1}$ where $d=|1+t e^{-i\theta}/2|$. Thus in a pair of such pressures against a vertical height the real common measure factor relative to $dt\,d\ell/(2\pi)$ is
$$
               w(t)=1/(\sqrt2\,d^2)>0 .
$$
Indeed the projected measure is $\varrho\,dt/\sqrt2$ after taking absolute values. The metric correction for a flat change of graph has zero Taylor jets here. A constant normalization of either field or the $1/(2\nu_i)$ of the Green formula is absorbed in the row constants below.

Suppose the local flat pressure has the helical form
$$
        c_1 e^{i\ell} t \big( R(t)+ i b t^4 I(t)\big)
                                                              \tag{HL1}
$$
where $b$ is real, bounded away from zero and bounded above in absolute value. The real analytic functions have
$$
  R(t)=1+a_1(2)t^2+O(t^3),\qquad I(t)=1+a_1(6)t^2+O(t^3).
                                                              \tag{HL2}
$$
In (Y1) of helix-start.md take $b=(c_4/c_1)\Im b_{\rm(Y1)}$ and absorb the real part of the coefficient of the order-six field into $R$. An overall phase or nonzero scalar may be divided out before taking real components. The calculation below only needs the indicated Taylor polynomials through finitely many orders with real coefficients. In particular the order-six coefficient may vary.

For signed test frequency $n$ and leading power $-\nu_i$ take the purely local negative branch with character $e^{-in\ell}$. For **every** less singular negative resonance take zero free coefficient. Write its flat pressure without character, through the required finite order, as
$$
        c_i t^{-\nu_i-1} P_{i,n}(t),\qquad
        P_{i,n}=1+a_n(-\nu_i)t^2+
                     \sum_{r=3}^{L} t^r p_{i,n,r}(\log t).
                                                              \tag{HL3}
$$
One can take $L>\nu_N+2$ for a given final index $N\ge10$. The convention on free positive powers is immaterial for negative moments. For definiteness set all free coefficients of subsequent resonant powers to zero in this formal branch. All $p_{i,n,r}$ are real polynomials in $\log t$, with coefficients even polynomials in $n$ of degree at most $r$. Their log degrees are bounded in terms of $N,L$.

For the verification, the conjugated meridian equation at character $n$ is the flat sector equation with analytic potential $V_n=d^2(k^2+(1/4-n^2)/\varrho^2)$, whose constant is $v_n$. In the equation multiplied by $t^2$ the potential starts at relative order two. At signed power $q+r$ invert
$$
          (\partial_{\log t}+q+r)^2+\partial_\theta^2
$$
on polynomial data with angular Neumann and Dirichlet endpoints. On the angular kernel use $\partial_{\log t}^2+2(q+r)\partial_{\log t}$ and set the integration constant to zero. At $q+r=0$ the angular operator is invertible. This gives the degree bound by induction, since using a factor quadratic in $n$ costs at least two orders. There is no order-one correction. At order two a leading $\phi_i$ gives $-v_n\phi_i/[4(1+q)]$ since $q^2=\nu_i^2$ and no exponent $q=-1$ occurs. This gives (HL2) and (HL3), including their signs. The order-six imaginary field in (HL1) has no lower terms. In particular the common metric must not be built into just one of the two analytic correction formulas.


## 2. Simultaneous elimination of all negative low rows

Let $[\,\cdot\,]_{<0}$ retain **all** strictly negative powers and their logarithms in a finite polyhomogeneous expansion. Define
$$
     F_{i,n}(t)=\left[t^{-\nu_i}\big(R(t)+ i b t^4 I(t)\big)
                                      P_{i,n}(t)\right]_{<0}.     \tag{HL4}
$$
The normalized Green functional has the constants $c_1 c_i/(2\nu_i)$ removed. Its negative part at $n=1+m$ on a real height $h$ is the radial integral of $F_{i,1+m} w h_m$, with $h_m$ the coefficient at $e^{im\ell}$. The conjugate of the part at $n=1-m$ uses $\overline{F_{i,1-m}} w h_m$ by reality. In particular **one** complex input at positive $m$ must serve both complex rows. At zero the single input is real. We denote both radial kernels and their resulting scalar rows by the same letters for the following real-linear or complex-linear changes.

For $m>0$ put
$$
 \begin{split}
 S_{i,m}&=\tfrac12\big(F_{i,1+m}+\overline{F_{i,1-m}}\big),\\
 W_{i,m}&=\frac{1-\nu_i}{m}
                      \big(F_{i,1+m}-\overline{F_{i,1-m}}\big).
 \end{split}                                                     \tag{HL5}
$$
$S_{i,m}$ has leading power $t^{-\nu_i}$ and $W_{i,m}$ has leading power $t^{-\nu_i+2}$, both with coefficient one whenever retained. Indeed
$$
             a_{1+m}(-\nu_i)-a_{1-m}(-\nu_i)=m/(1-\nu_i).
$$
The imaginary term starts two orders later than this difference. The weak negative row is identically zero exactly for $i=0,1$. Thus use all $S$ and $W$ for $2\le i\le N$ together with the two $S$ for $i=0,1$. Their leading powers are mutually distinct: $2$ is not a multiple of $4/3$. The remaining powers in each row are at least one higher, with polynomial logarithms allowed.

For $m=0$ put $S_{i,0}=\Re F_{i,1}$. For $i\ge3$ form
$$
 \begin{split}
           V_i&=b^{-1}\Im F_{i,1}-S_{i-3,0},\\
           \mu_i&=v_1\left(\frac{1}{21}
                        -\frac{1}{(1-\nu_i)(5-\nu_i)}\right).
 \end{split}                                                     \tag{HL6}
$$
The two leading terms in the subtraction at power $-\nu_i+4=-\nu_{i-3}$ cancel. Neither factor has an order-one correction. At power $-\nu_i+6$ the coefficient before negative projection is exactly
$$
      a_1(6)+a_1(-\nu_i)-a_1(2)-a_1(4-\nu_i)=\mu_i .
$$
The relative order-two corrections here have no logarithms. The bracket can vanish only if $\nu_i=8$ or $-2$, neither allowed. For $i\ge5$ its absolute value is bounded below by
$\min(9/133-1/21,1/21-9/253)>0$, by the consecutive exponents $22/3,26/3$ and monotonicity for larger indices. Take
$$
                  W_{i,0}=\mu_i^{-1} V_i\qquad(5\le i\le N).
$$
It starts at power $-\nu_i+6$ with coefficient one. These powers and all $-\nu_i$ are mutually distinct because $6$ is not a multiple of $4/3$. For $i=3,4$ the subtracted row $V_i$ has no strictly negative term. For $i=0,1,2$ the original imaginary row has no negative term. Retain **every** real row $S_{i,0}$ including $S_{4,0}$, even if the actual coefficient at that index is left free. Thus the omitted low imaginary negative rows are zero or exactly $b S_{i-3,0}$. In particular dropping the unsubtracted $i=3,4$ imaginary rows without retaining $S_{0,0},S_{1,0}$ would not justify their disappearance.

We have described the complete negative-power system, including $i=0,\ldots,9$, for the model (HL1). All real changes of rows and their reconstructions on the retained range have norms bounded by $C_N(1+m)$, uniformly for $b$ in the indicated set. Whenever the low negative rows are set to zero, no information about their nonnegative terms is being imposed by (HL5) or (HL6).

## 3. Uniform annular inverse

Let $0<s\ll1$, $M\le(1+|\log s|)^A$ for a fixed $A>0$, and use real heights
$$
       h(t,\ell)=s\, w(t)^{-1}H(t/s,\ell),\qquad
       H(u,\ell)=\sum_{|m|\le M} H_m(u)e^{im\ell},
       \qquad H_{-m}=\overline{H_m}.                              \tag{HL7}
$$
All profiles will be compactly supported in a fixed compact subinterval of $1<u<2$. The harmless factor $w^{-1}$ can be regarded as part of the profile. Equivalently keep the original height convention and include $w$ in the radial moments. For a retained row with leading power $-\rho<0$, the normalizing factor on its functional is $s^{\rho-2}$, because the height and $dt$ each supply one $s$. Thus the scaled row on the profiles is
$$
           \int_1^2 \big(u^{-\rho}+E_{s,m}(u)\big) H_m(u)\,du,
       \qquad \|E_{s,m}\|_{C^d[1,2]}
           \le C_{N,d} s(1+|m|+|\log s|)^{B_N}                  \tag{HL8}
$$
for every fixed $d$. The exponent $B_N$ can be chosen independent of $d$. Indeed (HL2)–(HL6) are finite sums after projection, with every nonleading surviving term of relative order at least one. On this compact rescaled interval derivatives of $(\log(su))^r$ do not increase its log degree. For the two lists one has
$$
  \rho=\nu_i\quad(S),\qquad \rho=\nu_i-2\quad(W,\ m>0),\qquad
                         \rho=\nu_i-6\quad(W,\ m=0).             \tag{HL9}
$$

In each list choose fixed real dual profiles to the functions $u^{-\rho}$. For example, multiply these functions by a smooth compactly supported nonnegative bump strictly positive on some interval and use the inverse of their weighted Gram matrix. It is positive definite by independence of the exponentials in $\log u$. There are two fixed lists, one for $m=0$ and one for all positive $m$. On these profiles the scaled matrices of (HL8) differ from the identity by $O_N(s(1+M+|\log s|)^{B_N})$ in operator norm. Choose $s$ sufficiently small at the fixed $N,A$. Their inverses have norm at most two, over the reals at $m=0$ and over the complex numbers for the two-row system at every positive $m$. Restoring negative input frequencies by conjugation gives a real height. The solution is exact for the negative-power matrix, not just for its limiting leading powers.

In particular all normalized original complex targets for $10\le i\le N$, $|n-1|\le M$ can be imposed, while every negative low row $0\le i<10$ is identically zero. In changing the targets use the **same** subtractions as (HL6), including across $i=9,10$. If the original requested array $y$ is zero below $J\ge10$, the coefficient norm of the resulting profiles satisfies
$$
             \|H\|_{\rm prof}\le C_N s^{\nu_J-8}\|y\|_{\ell^2}.
                                                               \tag{HL10}
$$
Here the profile norm is the square sum of the coefficients in the fixed dual-profile bases. Indeed the worst factor is $s^{\nu_J-8}$ for the weak zero-mode row. If a target at index $j$ also enters the subtracted row at $j+3$ the latter factor is $s^{\nu_j-4}$, which is smaller. The weak nonzero-mode rows have the similarly smaller factor $s^{\nu_i-4}$ times a bounded multiple of $1/m$. The estimate holds in angular Sobolev weights, or with a common $e^{\sigma |m|}$ on both real components of each relative order, since the system is block diagonal there. In physical coordinates for each fixed $d$ this gives, for example,
$$
             \|h\|_{C^d}\le C_{N,d}(1+M)^{d+1}
                                s^{\nu_J-7-d}\|y\|_{\ell^2}.
$$
If a different polynomially bounded triangular normalization of the free coefficients is used, include the corresponding finite power of $1+M$ in the estimate. The condition of zero negative low rows includes the particularly useful exact moment
$$
                    \int_1^2 H_m(u) u^{-2/3}\,du=0
                           \qquad(|m|\le M),                     \tag{HL11}
$$
because the negative part of the first strong kernel consists only of that power.

One can optionally adjoin zero moments against $u^\gamma(\log u)^q$ with $\gamma=0,1/3,2/3$ and any bounded list of nonnegative integers $q$. Use dual profiles of the enlarged system. The additional functions are independent of the negative list and each other, as is seen by continuing in $\log u$ and successively separating the largest exponential times its polynomial at $+\infty$. This does not change (HL8)–(HL11). The extra moments are unnecessary for an $O(s^{2-\epsilon})$ low error when the height is as in (HL7). If the height is instead of order one, simply omitting all nonnegative powers would not give such an estimate.

### Scope

These are local linear moment statements with the prescribed signed-power convention. In particular $s$ can be chosen after $N$, and no uniform bound as $N\to\infty$ is implicit. Neither the finite rank assertion alone nor the small scale of the height proves convergence to an infinite-order zero or matching on any other physical wall.

### mirror-helix-transfer.md

## 1. Exact tests and the energy errors

Use fixed compactly cut off singular models (HL3) in the common sector coordinates with leading coefficient one for the field. Include all terms through a fixed $L>\nu_N+2$ in the recurrence there, and prescribe zero subsequent free coefficients in the model. The residual off the edge in the volume equation is in $L^2$, with norm bounded by $C(1+|n|)^B$ for an exponent depending on $N,L$. Indeed the first omitted strip power is $L+1-\nu_i$ before the loss of two powers to volume units. The azimuthal derivatives in the equation cost only the polynomial degree of the model and two additional powers of $n$. Graph errors vanish to arbitrarily high order at the rim for fixed differentiations, and the cutoff errors are away from zero. The cutoff taken in conformal distance preserves the homogeneous face conditions. Correct the residual by the outgoing energy inverse for the true mixed experiment. This defines the singular solution without applying an energy form to its nonenergy model. Its flat pressure, including the signed character and divided by $c_i$, is
$$
           e^{-in\ell}\big(t^{-\nu_i-1}P_{i,n}(t)
                                         + Z_{i,n}^{\rm rem}(t,\ell)\big).
$$
For each fixed $d$ and small $s$ the correction satisfies
$$
  \|Z_{i,n}^{\rm rem}(su,\ell)\|_{H^d_\ell L^2(1<u<2)}
                         \le C_d s^{-1}(1+|n|)^B .               \tag{HT1}
$$
The exponent $B$ need not increase with $d$.

Here are details for this rough bound. Before removing the character the energy correction has local $H^1$ norm bounded by the residual norm. On $t\asymp s$ the graph trace of its first derivatives has $L^2(dt\,d\ell)$ norm at most $C s^{-1/2}$ times the sum of its local gradient norm, $s^{-1}$ times its volume norm in a slightly larger annulus and $s$ times its volume load norm. This follows by rescaling single-face balls of radius $c s$ to unit size, using the tangential difference quotient $H^2$ estimate, taking the gradient trace, and summing with bounded overlap. The volume term divided by $s$ is bounded by the local energy by the Dirichlet angular Poincaré inequality. Changing to $du$ costs a second $s^{-1/2}$.

For demodulated derivatives, use a real angular change $\ell\mapsto\ell+\gamma\chi_1(x,\varrho)$ equal to translation on the entire model cutoff and working annulus, compactly in the larger chart. Pull back the singular field and multiply by $e^{in\gamma}$. The model then has the unchanged character and coefficients. The residual differentiated in $\gamma$ through order $d$ has the same polynomial bound, since only the smooth operator coefficients are translated there. The derivatives of the energy correction have the same bound by the local inverse series (TS5). Apply the rescaled trace estimate to the differentiated pullback equations. In unit coordinates the commutator terms involve only bounded coefficient derivatives times derivatives through order two of previous corrections. Use successively smaller patches to obtain the same bound for each scaled $H^2$ norm, with the zero trace on the fixed graph. In the translation region the $\gamma$ derivatives are exactly the derivatives after removal of the character, times that unchanged character. This proves (HT1). This argument is also valid at an already complexified small chart by a second **real** change as in mirror-tree-angle.md §1 (TA1) and focus-jets.md §5.

The shape row paired with this test is a real triangular transformation of the free coefficient derivatives, times the normalizing constants. More explicitly the output normalized as in (HL4) is
$$
      G_{i,n}=\frac{2\nu_i}{c_1 c_i}
                      \sum_{j\le i} T_{ij}(n)\,\dot a_{j,n},
                 \qquad T_{ii}(n)=1 .                             \tag{HT2}
$$
This is the Green identity of focus-jets.md §3. The height here is supported off the rim. For clarity, the edge flux of a free branch starts at power $\nu_j-\nu_i$ when paired with the signed test. A constant term is possible only for $j\le i$ and for $\nu_i-\nu_j$ an integer. Its factors are the signed and positive formal polynomials, their strip derivatives and the leading angular modes. Divide by the equal-index flux $2\nu_i$. The energy part of a reciprocal test contributes no constant because all ordinary solution powers are positive. Equivalently integrate the bilinear identity on a cut tube, expand past the last needed power and take the limit as in (F31), with the homogeneous outgoing flux at infinity canceling. The logarithms in that constant-power expression must cancel except for the finite part because the full flux has a limit. All entries are real and even in $n$ and polynomially bounded by the finite recursion. The same holds for the inverse by triangular elimination. This uses the unscaled negative-power convention of (HL3). The factor $2\nu_i/(c_1c_i)$ in (HT2) removes the $1/(2\nu_i)$ in the shape formula, along with both pressure constants.


## 2. All low outputs

Let $G^{<}_{i,n}$ denote the negative moment from (HL4) on (HL7), extended by zero when $|n-1|>M$. Set $M\le(1+|\log s|)^A$. The primal pressure, after dividing by $c_1 e^{i\ell} t$, has the form
$$
 R(t)+i b t^4 I(t) + t^{12}D(\ell)+r(t,\ell),\qquad
 \|r(su,\ell)\|_{H^d_\ell L^2(1<u<2)}
                            \le C_d s^{\beta-2} ,                \tag{HT3}
$$
where $\beta=89/6$, for example. Indeed $\nu_9=38/3$ and $\nu_{10}=14$, and the first possible discrepancy from the analytic local germ is the free term at $14$. The choice $14<\beta<\nu_{11}$, $\beta>2+\nu_9$ avoids all the strip powers at that weight. Apply the recursion of focus-jets.md §3 to the difference from the germ. There is no logarithm multiplying the first discrepancy. The pressure is the first strip trace divided by $t$, followed by the further division by $t$ in (HT3). In these estimates use sufficiently many initial angular derivatives for every fixed $d$. The extra flat change of the actual pressure and area factors can be absorbed into $r$ by taking enough jets. If agreement includes index 10 then $D=0$.

For every $i<10$ with $G^<_{i,n}=0$ at all $n$, the conclusion below uses also (HL11), which follows from the vanishing of the first negative strong row at all frequencies. Under these two conditions, for all fixed $q\ge0$,
$$
       \left(\sum_n(1+|n|)^{2q}|G_{i,n}|^2\right)^{1/2}
                    \le C_{q,N} s^2(1+M+|\log s|)^{B_q}
                                                \|H\|_{\rm prof}. \tag{HT4}
$$
In particular the right side is $O_\epsilon(s^{2-\epsilon})\|H\|_{\rm prof}$ at the allowed band sizes. This bounds the low physical linearized rows by (HT2) as well if all the low negative moments vanish.

To prove this, retain the full signed series in the model pressure rather than discarding its nonnegative powers. Against the helical part of (HT3) all its terms outside $G^<$ have powers $\ge0$, with at most fixed logarithms and polynomial frequency factors. Their integrals have the factor $s^2$ from (HL7), and occur only at $|n-1|\le M$.

For $t^{12}D$ paired with the signed series the only potentially negative exponent for $i<10$ is $12-\nu_9=-2/3$. Its integral is zero by (HL11) for every input character, regardless of the angular Fourier coefficients of $D$. All further terms have nonnegative powers. The last error in (HT3) costs a relative $s^{\beta-2}$, which dominates $s^{-\nu_i}$ in the product for $i<10$. Finally (HT1) against the whole primal pressure costs at most a polynomial in $n$ after the factor $s^2$, since the undivided primal pressure has scale $O(s)$ in the rescaled $L^2$ norm. These product bounds use Cauchy–Schwarz on the fixed annulus and the uniform $C^0$ bounds of its finitely many radial profiles.

For the possibly nonradial terms, remove the known two carriers and integrate by parts $d$ times in $\ell$. The estimates just given on the nonnegative contributions then bound the output at $n$ by
$$
 C_d s^2 (1+|\log s|)^B(1+|n|)^B
       \sum_{|m|\le M}(1+|n-1-m|)^{-d}\|H_m\|_{\rm prof} .
$$
For folded-in terms of compact support in frequency this bound also holds by direct orthogonality. The exponent $B$ is independent of $d$ by (HT1) and the fixed polynomial model. Taking $d>B+q+2$, distributing the frequency weight over the two convolution factors and using the $\ell^1$ kernel bound proves (HT4) with the stated logarithmic convention. Mere pointwise control at finitely many output orders would not justify this estimate.

## 3. Perturbing the high rows

For the high indices $10\le i\le N$ and $|n-1|\le M$ the same proof, without assuming any moment zeros, gives the rough individual estimate
$$
   |G_{i,n}-G^<_{i,n}|
       \le C_N s^2 (1+s^{12-\nu_i})
               (1+M+|\log s|)^B\,\|H\|_{\rm prof}.               \tag{HT5}
$$
Here increase $B$ to absorb the finite number of summed inputs. In the matrix of mirror-helix-local.md impose the **exact** negative low equations, but replace the high equations by the actual $G$ rows. When forming (HL6) subtract the corresponding high actual real row or the low negative real row according to its index. The normalization $s^{\rho-2}$ of (HL8) turns every entry of the change into $O(s^6(1+M+|\log s|)^{B'})$ or smaller: the weakest power is $\rho=\nu_i-6$, $\nu_i\ge14$. Subtracted lower rows satisfy a stronger bound. The same estimate with another fixed polynomial factor holds in matrix norm over the reals, since there are $O_N(1+M)$ rows and columns. In particular the matrix remains invertible with bounded normalized inverse for small $s$. This argument needs no frequency decoupling of the exact outgoing correction. A high target array supported at indices $i\ge J\ge10$ and zero low negative equations has again the bound (HL10), with an enlarged constant. Its actual low leakage satisfies (HT4).

One can prescribe the **free coefficient derivatives** rather than the $G$ rows on the high block. Write (HT2) there as $G_H=T_{HH}'\dot a_H+T_{HL}'\dot a_L$ with the scalar row factors included. First apply the preceding right inverse with high target $T_{HH}' y$, keeping the low negative rows zero. The output $\dot a_H$ then differs from $y$ by $-(T_{HH}')^{-1}T_{HL}'\dot a_L$. Its norm is at most
$$
                  C_N s^2 (1+M+|\log s|)^B\,\|H\|_{\rm prof}
$$
by (HT4) and finite polynomial bounds. The first right inverse from arbitrary high data has norm at most $C_N s^{\nu_{10}-8}(1+M)^B$ into the profile space. Thus the high error operator has norm $o(1)$. Summing the inverse series, with the same low negative zeros at each term, realizes $\dot a_H=y$ exactly on the retained band. For targets vanishing below $J$ the original triangular high multiplication preserves that condition. The first profile then has norm $O(s^{\nu_J-8}(1+M)^B)\|y\|$. The subsequent profiles have summable norms bounded by a small constant times that first norm, by the preceding error bound. This proves the same gain up to the finite polynomial factors for these output coordinates.

If the problem is in the uniform analytic angular chart of mirror-tree-angle.md, the argument also works on the smaller allowed shift strip with the two real components at relative frequency. For a real rotation $\gamma$ rephase the shifted primal total by $e^{-i\gamma}$ and the conjugate companion by $e^{i\gamma}$ as in helix-start.md. This keeps (HL1) unchanged on the inner collar. The actual demodulated output then transforms by translation, and the height by the same translation. For signed tests restore their prescribed character by the opposite scalar factor. The coefficient and matrix equalities continue entry by entry to complex angular shifts, using the two holomorphic real component maps. Estimates (HT1)–(HT5) hold with uniform constants when the underlying local inverse, primal bounds and necessary derivatives at those shifts are uniform. The matrix inverse bound in shifted norms follows by conjugacy at each shift, without a factor exponential in $M$. The angular integrations by parts for (HT4) use ordinary smooth derivatives of the shifted equations. This statement requires those chart bounds, not a holomorphic continuation of the remote geometry.

None of the preceding estimates supplies a choice of shrinking annuli and analytic widths in an infinite nonlinear construction. In particular constants in this file may depend on the finite prescribed negative list, the fixed graph and local inverse, and the fixed number of derivatives. The proof makes no assertion of vanishing on another wall.

### helix-limit.md

## 1. Fixed scales and derivative counts

Use $i$ as an integer subscript below, writing $\mathrm i$ for the imaginary unit when needed. Write $J$ also for the current upper **integer index** only in this proof. Fix the finite number $P_0$ of derivatives needed in (Y3), including the angular derivatives of its hypotheses and a margin for $C^2$ control. This number can be specified **before** choosing the size $K$ of the initial finite interpolation. Indeed for the ten-row estimate the strip calculations need only the first ten coefficients and a weight strictly between $\nu_9$ and $\nu_{10}$, and one finite integration-by-parts count from those ten dual tests. The count does not depend on the interpolating illumination. Take
$$
        \nu_K>200,\qquad \lfloor\nu_K/2\rfloor>P_0+50.
$$
Now select the isolated reference including its illumination through $K$. Fix the constants, profiles and tolerance of (Y3) for this reference before the final cloud and finite correction. The order of choices here distinguishes a derivative count from the numerical size of a bound. Use helix-start.md through this $K$ on one finite apparatus. Work strictly inside the allowed neighborhood, with a positive width of complex angular shifts still available. Keep the apparatus, reference, positive gain and all attachments fixed from now on. The only updates are real vertical heights on the central inner Dirichlet collar. The $P_0$ budget for the sum is chosen to retain (Y3) subject to its stated small-coefficient condition and to preserve every geometric strict inequality.

Use as outputs $y_i$ the triangular expressions (HT2) on $a_j$ (without the derivative dot), with the same Green signs for heights. Take the two real components after demodulating by $e^{-\mathrm i\ell}$. If the height parametrization gives the opposite overall sign, negate the synthesis. The output change uses exactly the fixed local model since all heights are flat at the edge. Both directions of this change cost finite polynomials in angular frequency for each fixed finite list. The angular shift of the two real components is obtained using two holomorphic maps as in helix-start.md. All norms on a strip below mean the supremum of the indicated norms on real variables at shifts $\tau=\mathrm i v$, $|v|\le\sigma$, inside the disk of (F17). In the chart the shift is a translation, and the unshifted graph and perturbations are real. The outgoing and conjugate calculations are shifted separately. On finite blocks of relative characters this means conjugation by the diagonal translation matrix acting on **both** components and on the real height. One must not conjugate the value of a holomorphic function at the same complex shift.

For $J=K+1,K+2,\ldots$, start with $y_i=0$ for $i<J$. We will add the equation $y_J=0$ while spending any prescribed positive budget in shifted $C^{d_J}$,
$$
                   d_J=\lfloor \nu_J/2\rfloor .
$$
Give each stage a positive strip loss with total less than half the starting width. At a fixed stage perform substeps $l\ge0$. Lose $\delta_l=\delta/(l+2)^2$ in width after each substep, where $\delta>0$ is within the stage allocation. Write
$$
        R_l=R_0^{B^l},\qquad s_l=R_l^{-1},\qquad
        L_l=\lceil(\log R_l)^3\rceil .                            \tag{Y4}
$$
Both $B>1$ and $R_0$ may depend on the stage. In one substep abbreviate $s=s_l,L=L_l$ and use the scaled output
$$
     D_i y_i,\qquad D_i=s^{10}\ (i<10),\qquad
                 D_i=s^{\nu_i}\ (10\le i\le J),                  \tag{Y5}
$$
projected to $|m|\le L$ with the ordinary square sum norm. All the angular norms and all equations refer to **functions** around the circle at the end of the stage. Projection is temporary.

## 2. The uniformity that is needed

At a current graph inside the small shifted $C^{P_0}$ ball the following additional dependence suffices for all finite-order linear estimates below, including after shifts:
$$
                     C_J(1+\|f\|_{C^{p_J}})^{b_J}                 \tag{Y6}
$$
for finite $p_J,b_J$ enlarged finitely often. Here $f$ denotes the current local departures from the model in the fixed chart, with norms on the current strip. Powers of the character index are displayed separately or included in fixed polynomials in $1+L+|\log s|$. The estimate includes unprojected $y_i$ through $J$ with any fixed number of angular derivatives.

Here is a verification of polynomial dependence. Use a fixed pullback chart with a cutoff in the angular variable of the sector to leave the Neumann side unchanged, translating vertically by the graph height near the Dirichlet side. Derivatives of the cutoff cost fixed powers of $t^{-1}$, compensated to any fixed order by Taylor's inequality for the flat height, increasing $p_J$. The coefficients are products of these quantities, fixed smooth coefficients and inverse determinants bounded by the small ball. Their derivatives of finite order have (Y6). The weak inverse and the normalized primal energy are uniformly bounded by the local inverse series (F16). Finitely many angular differentiations by local real rotations solve with that same inverse and differentiated coefficients times previous derivatives. The single-face annular second derivative and gradient trace estimates of (HT1) require only bounded rescaled first coefficient derivatives and the uniform small elliptic perturbation. Higher estimates use differentiated equations on finitely many nested balls of fixed relative radii with coefficient derivatives multiplying already estimated lower derivatives. One differentiates tangentially with zero boundary data and recovers the second normal derivative from the equation. The fixed strip inverses of focus-jets.md §3 involve only the selected weights, angular interval and fixed orders. Each shift in weight uses a finite sum of products with coefficient derivatives, plus the flat error bounded by Taylor's inequality and the preceding annular estimates. This proves (Y6) for the extracted coefficients and pressure remainders at any specified finite weight.

For the signed tests the explicit singular sums (HL3) are cut off in the fixed chart. The residual has (Y6) times a polynomial in $1+|n|$ by the same flat estimates, and its correction uses the uniform weak inverse. In particular on the chart at $t\ge u$, $0<u\ll1$, the $H^1$ norm of the signed test of index $i$ is bounded by
$$
     C_J(1+\|f\|_{C^{p_J}})^{b_J}(1+|n|+|\log u|)^{b_J}u^{-\nu_i}.
                                                                    \tag{Y7}
$$
This follows by direct integration of the finite singular sum and the energy bound on the correction. A cutoff at $u$ with first derivative $O(1/u)$ has the same bound by angular Poincaré or the explicit powers. Large higher derivatives never enter a new smallness criterion for inverting an operator on the full domain.

At the beginning of a substep arrange that factors of type (Y6) together with logarithmic polynomials, including products in each linear estimate, cost at most $s^{-1/4}$ there. For $l=0$ this follows from taking $R_0$ large. For $l>0$ we will have polynomial bounds in $R_{l-1}$ and take $B$ large. Also arrange for $l>0$ that all unscaled $y_i$ through $J$, in the finitely many required shifted angular norms, are bounded by
$$
                    \exp(-\delta_{l-1} L_{l-1}/3).                \tag{Y8}
$$
This absorbs every fixed power of $s^{-1}$ used at the stage. For $l=0$ all rows below $J$ are exactly zero, but the last one is only bounded. We verify this induction in §5.

## 3. A right inverse on the moving band

At the current graph apply the exact low inverse of (Y3) to rows $0,\ldots,9$. Its hypotheses hold by (Y8) or initial vanishing and the polynomial character transforms. For a unit scaled low target, the height costs $s^{-10}$ times a polynomial in $1+L$ in each fixed smooth norm. Its support has $t\ge c/(1+L)$. Each unscaled higher output costs the same times (Y6) and a finite polynomial in $1+L$. Indeed apply the differentiated weak equation with a vertical extension supported at comparable or larger distances and then (Y7), or integrate the two pressures there. In scaled higher outputs the cost is at most $s^{14-10-1/4}$ since $\nu_{10}=14$.

For a unit scaled high target use (HL7)–(HL10) to impose the desired **negative** moments at every high index and zero negative moments at all ten low indices. Carries in (HL6) are included. Applying (HL10) to each index separately gives
$$
                         \|H\|_{\rm prof}\le C_J s^{-8}.           \tag{Y9}
$$
This synthesis is diagonal in relative order. Its two real components and their holomorphic extensions have the same bounds at every shift.

For the omitted terms use (HT3)–(HT5). Specifically the model times the singular series beyond its negative part costs $s^2$ times logarithmic polynomials on unit profiles because of the height and width. The test energy correction costs the same by (HT1) and the primal pressure of size $O(s)$ on the scaled annulus, allowing (Y6). The first possible discrepancy in the primal at $l=0$ has exponent $\nu_J$. In particular its pressure divided by $t$ is $O(s^{12})$ in the rescaled trace norm, with (Y6), and the only possible negative term for $i<10$ from exponent 14 vanishes by (HL11). For $l>0$ the additional discrepancies below 14 are bounded by (Y8) times finite negative powers of $s$ by the strip recursion. Thus (HT4)–(HT5) on the block still hold with (Y6), using also the finite polynomial bounds for the inverse row transform. No assertion that a small nonzero low discrepancy is flat has been used.

By (Y9) the scaled low leakage is at most $s^{10+2-8-1/4}$. At high index $i$ the scaled error is bounded before absorption of constants by
$$
          s^{\nu_i+2-8}(1+s^{12-\nu_i})
$$
times (Y6) and a logarithmic polynomial. Its block norm is at most $s^{6-1/4}$. These estimates allow the harmless constants of the finite real row changes. Thus the combined synthesis followed by the exact derivative differs from identity by less than $1/2$ at every shift. Precompose by its Neumann inverse. The resulting right inverse $\mathcal B$ lands in heights supported at $t\ge s$, and satisfies for every fixed $p$
$$
           \|\mathcal B z\|_{C^p}\le C_{p,J}s^{-12-p}\|z\|_2.    \tag{Y10}
$$
Indeed high profiles cost at most $C_{p,J}(1+L)^{p+1}s^{1-p}$ per unit profile, and the fixed low columns have polynomial costs. The small power margin absorbs the finite polynomials for each $p$. At all shifts the inverse just constructed is the conjugate by translation of the same real right inverse. For the low columns use the square matrix of (Y3), for the high columns the diagonal synthesis with the same chosen radial bases, and for the final correction the inverse of the resulting square product. This avoids an arbitrary choice of a right inverse at each shift.

## 4. Exact solution of the finite equations

Use the current graph as the base. For the height $\mathcal B z$ extend the displacement vertically to the interior in the local pullback, identically zero for $t<c s$ with $c>0$ fixed. For example use the angular cutoff of §2 and a radial cutoff in the larger chart. The height depends on the wall parameter, extended by projection there, so on the support of the angular cutoff the extension uses only distances comparable to $t$. Thus the change in the local weak form has norm at most $C s^{-14}\|z\|_2$ by (Y10), allowing one further $s^{-1}$ in the extension. This estimate is valid on a complex ball $\|z\|_2\le s^{16}$ by the convergent determinant expansion. It is valid also at each shifted base in its own translated coordinates. By (F16) the pulled-back change of the field is holomorphic there, with the right side for the **old** operator equal to the form difference applied to the new bounded field. The gain and incident plane are fixed. The load norm is bounded uniformly and its support stays off $t<c s$.

For each projected $y_i$ the change is exactly the pairing of this load with the old signed test, up to fixed Green normalization. This is (HT2) for a forced field unchanged in its equation near the edge. It follows by cutting out a tube, using the bilinear Green identity and then the same triangular finite part on the tube as for a shape derivative. The two outgoing solutions have zero mutual limiting bilinear flux. A cutoff on the test equal to one on a neighborhood of the load support suffices, so the identity extends to the weak loads by continuity. It holds also in the complexified chart by continuation. By (Y7), after the weights (Y5) the worst power loss is $\nu_9-10=8/3$. Including the number of retained rows and the allowed polynomial factors, the projected scaled change has norm at most $s^{-5}$. Importantly this estimate uses the high derivatives only of the **old** graph.

Write $r$ for the scaled initial residual in the projected equations. The finite map thus has the form
$$
                 r+z+N(z),\quad N(0)=DN(0)=0,\quad
           \sup_{\|z\|_2\le s^{16}/2}\|D^2 N(z)\|\le s^{-40}.    \tag{Y11}
$$
The last inequality follows by Cauchy's formula on complex lines and polarization. At $l=0$ one has $\|r\|\le s^{\nu_J-1}$ and at $l>0$ one can use twice (Y8) by taking the prescribed finitely many angular norms sufficiently high. In either case $z\mapsto-r-N(z)$ is contractive on the ball of radius $2\|r\|$ for the choices below. Starting from zero the unshifted iteration gives a real solution. The iterates at every shift are exactly its translations by the finite character laws, which hold by analytic continuation for the pair of companion maps. One may first use the laws as identities of power series at zero, and continue along line segments where both translated arguments remain in their respective balls. Thus (Y10) costs at most $2 C_{p,J}s^{-12-p}\sup_\tau\|r\|_2$ in the entire current strip. No exponential translation factor has been put on a block inverse.

## 5. Summability and conservation of the equations

We make the simultaneous choices explicit. In (Y6) before a solve fix the largest input order and exponents for the finite list of linear estimates at $J$, including (Y7). For (Y8) require also enough derivatives for the finite lower expansion and (Y3). A bound just on the unprojected $L^2$ norms of the outputs **after** the solve will suffice for (Y8) after the strip loss. Enlarge the input order in (Y6) and its powers to allow that bound too. With $\|z\|\le1$, (Y10) implies for each of these input orders $p$ a crude increment $\le C_{p,J} R_l^{12+p}$. Summing this crude estimate up to and including substep $l$ gives a fixed polynomial bound in $R_l$ for the updated graph on the current strip. Consequently the updated unprojected outputs have a fixed polynomial bound there by (Y6), without a prior bound on their higher derivatives. The same estimates through $l-1$ give a fixed polynomial in $R_{l-1}$ for the next pre-solve constants. These polynomial degrees do not depend on $B\ge2$ or $R_0\ge2$.

Take $B$ large enough that these pre-solve polynomial factors, even in the finite products required, are absorbed by $R_l^{1/8}$. The remaining logarithmic factors fit within the allowance $R_l^{1/4}$ on increasing $R_0$. Since each projected equation holds exactly, in the next strip the tail of each output and its angular derivatives through the selected order $q$ are bounded by
$$
        C_J R_l^{b'_J}(1+\delta_l^{-1})^{q+2}
                                e^{-\delta_l L_l/2}.
$$
Indeed apply the two end shifts to bound each positive and negative Fourier coefficient separately and sum the resulting series. This proves (Y8) at the next substep by increasing $R_0$. To see all the comparisons simultaneously, note
$$
 \frac{\delta_l L_l}{\log R_{l+1}}\ \ge\
     \frac{\delta B^{2l}(\log R_0)^2}{B(l+2)^2}.
$$
In particular (Y8) beats $R_l^{-D}$ for any **specified** finite $D$ required at that step, uniformly in $l\ge1$ with large $R_0$, and for every fixed $D$ eventually as $l\to\infty$.

For $p\le d_J$ the first increment is bounded by $C_{p,J}s_0^{\nu_J-13-p}$. The sum of later increments is bounded by
$$
       C_{p,J}\sum_{l\ge1}R_l^{12+p}
                      \exp(-\delta_{l-1}L_{l-1}/3).
$$
Both can be made arbitrarily small in this finite list, closing all low-ball hypotheses by induction. The series also converges for every fixed $p$ beyond this list. Thus at stage end the graph is smooth and flat relative to its model at the rim with all fixed translated norms finite on the retained strip. All equations through $J$ hold there by (Y8) and continuity of finite coefficient extraction. For that continuity one can use the local inverse identity in (F16), the differentiated equations, and the finite sequence of fixed weighted inverses in §2. Flat errors tend to zero with their required weights by Taylor's inequality on differences.

Repeat with a summable sequence of stage budgets, for example a sufficiently small constant times $2^{-J}$. Require also $s_0<2^{-J}$ at stage $J$. Since $d_J\to\infty$ the double construction converges in every fixed $C^p$ on a positive strip. No uniform estimate of an inverse as $J\to\infty$ is being assumed. Each coefficient vanishes permanently at all sufficiently late **stage ends**, and hence at the limit by the same continuity. In focus-jets.md §3 use weights as large as desired, with the angular and physical derivative counts increased first. After subtracting (Y1) there is no term at any finite order. The remainder is therefore flat with all derivatives up to the closed sector, including its faces, in the sense of one-sided smooth jets. For instance on a dyadic annulus the physical derivatives of any preassigned order $p$ cost at most $C_p t^{-p}$ after rescaling and finitely many additional derivatives for Sobolev embedding. A weight greater than $p$ plus the desired order of decay plus a fixed embedding margin suffices. The coordinate change is flat relative to the model. This proves the asserted smooth jets in physical coordinates as well.

### From the jets to a unique projected sheet

For use after the final iteration write $\delta=\varrho-1$, $e_\ell=(\sin\ell,\cos\ell)$ and work at $x=\delta X$ for $X$ near $-1$. As in (Y24) below, divide the normalized mixed total by $\delta^2$ and its angular character. Denote the result by $F$. The field differs to arbitrarily high order, including all prescribed finite derivatives, from the analytic model by the preceding construction. Taylor's formula along this ray with parameters gives smooth division through the two vanished orders. The model starts with a real nonzero multiple of $(\varrho-1)^2-x^2$ after character removal. Thus
$$
       F(0,X,\ell)=c(1-X^2),\qquad c\in\mathbb R\setminus\{0\}.
$$
By the implicit function theorem $\Re F=0$ determines a unique smooth graph $X_*(\delta,\ell)$ near $-1$, with uniform interval in $\delta$ by compactness and with all the jets of the model root $-1-\delta/2$. Indeed the $X$ derivative has fixed nonzero sign and the two endpoint signs are opposite. These are the projected-root facts referred to as (LC1)–(LC3) below. Inside the open fluid the root is real analytic for positive $\delta$. The same monotonicity test works with finite low regularity on intermediate members.

### helix-loops.md

## 1. Statement and choices

At every fixed physical $k,d$, in the tree construction with the prescribed plane, one can obtain the full smooth helical jets and the following properties on a **single finite** apparatus. We use the mixed solution divided by its positive gain, with the original plane unchanged, and dimensionless rim radius one. Set $\delta=|u|-1$, $e_\ell=(\sin\ell,\cos\ell)$ and
$$
 F(\delta,X,\ell)=\delta^{-2}e^{-\mathrm i\ell}
           U_{\rm mix}(\delta X,(1+\delta)e_\ell),\qquad
 R(\delta,\ell)=\Im F(\delta,X_*(\delta,\ell),\ell),               \tag{Y24}
$$
where $X_*$ is the unique root of $\Re F=0$ near $-1$ from (LC1)–(LC3). The graph of the true unused outer face can be set to $f_{\rm ext}=-\delta X_*$ throughout a collar. Hence its reflection solves that real projection there, and $R$ is smooth and flat at $\delta=0$. This is a local graph projection only.

There are disjoint decreasing radial bands tending to zero, in each of which $R$ has a simple zero $\delta=\delta_j(\ell)$ for every $\ell$, with opposite nonzero signs on the two bounding circles. Each zero gives a closed real analytic loop of exact zeros of the complex mixed field on the reflected face. These zeros are regular of real rank two. On this apparatus **no** smooth choice of exterior graph with the prescribed first-order contact can give exact complex zero on the reflected graph on any full collar, even leaving all higher jets open. Indeed on the connected open collar of $X_*$ the real function $R$ is analytic away from the rim, has nonzeros at arbitrarily small radii on each meridian, and cannot vanish on any open subset.

The mixed domain and disk are those of mirror-tree.md. No other incoming wave is included. The tree is finite and fixed **before** the following iterations. This version drops $J$ symmetry. We do not require that the projected exterior sheet be nowhere analytic. It is analytic off the circle. The apparatus has no global rotational symmetry by the protected interior strip and geometry.

## 2. A finite target allowed by the annular estimates

Use the **free** coefficients $a_i$ relative to the model (Y1), before the triangular change. At a step with highest index $j>K$, instead of zero one can set $a_j$ to any specified bounded trigonometric polynomial while keeping all earlier coefficients at their current values, provided they too are prescribed trigonometric polynomials, zero through $K$. Only fixed finite lists are used in a step. As before the cost in shifted $C^{d_j}$ can be made arbitrarily small, with any positive summable strip allocation. The same is true of **resetting** $a_j$ to zero, whether or not higher indices have already been controlled. A reset makes no assertion on the higher rows.

Here is the check of this modification. Apply the same triangular map (HT2) without dots to the targets, and subtract the resulting target array from the outputs of (Y5). Through index $j-1$ these residuals initially vanish and at index $j$ they are bounded in every fixed norm on the strip. All ten low coefficients still have zero target. At later substeps (Y8) applies to the residuals. In the estimate (HT3) all allowed nonzero earlier targets start strictly above 14, so the estimate of §3 of helix-limit.md using the first ten low rows and (HL11) remains valid. The possible principal discrepancy at substep zero now starts at least at $\nu_{K+1}$, sufficient for that estimate. The polynomials in (Y6) can include the fixed finite target norms. Subtracting their shifted values does not change the derivative, (Y7) for changes, or (Y11). The tail bound is applied to the difference, both terms individually bounded before taking the tail. The same proof therefore gives the required correction. Moreover, if the starting graphs have common bounds at every fixed differentiability order on the retained strip, the choices and the final bounds in every such order can be made uniform for bounded coefficients in a fixed finite list of trigonometric polynomials. In (Y4) only finitely many starting norm bounds are needed to choose $R_0,B$. All higher fixed-order bounds follow afterwards by (Y10) and the super-polynomial decay (Y8). There is no need to differentiate the chosen inverse with respect to a target parameter.

## 3. Producing a stable loop

Choose large consecutive indices
$$
      a=3m+2>K,\qquad b=a+1,\qquad
      \nu=\nu_a,\qquad \nu_b=\nu+4/3,\qquad \gamma=4/3 .
$$
Here $a,b$ are indices only. Both exponents are nonintegral and both $\phi_i(\pi/4)\ne0$ for $i=a,b$. For each real $0<\epsilon\le1$ prescribe zero differences below $a$ and
$$
 a_a(\ell)=e^{\mathrm i\ell}\,
              \epsilon(\cos\ell+\mathrm i)/\phi_a(\pi/4),\qquad
 a_b(\ell)=-\mathrm i e^{\mathrm i\ell}/\phi_b(\pi/4).
                                                                    \tag{Y25}
$$
Begin with exact zeros up to $a-1$. Implement §2 twice with fixed small budgets independent of $\epsilon$. The resulting family has common finite-order bounds. Evaluate the fields along the original model zero surface
$$
                x=-(\varrho^2-1)/2,\qquad \varrho=1+\delta .
$$
In the coordinates of (F28) this is $\xi=1,\eta=1+\delta$, hence $t=\sqrt2\,\delta$, $\theta=\pi/4$. Indeed $S=\xi+\eta-2=\delta$ and the other straight coordinate $\xi-\eta=-\delta$. The model vanishes exactly here and the flat pullbacks change no asymptotic terms. Write $t_0=\sqrt2\,\delta$ and $X_0=-1-\delta/2$. The finite expansion of focus-jets.md §3 and (Y25) give
$$
 \frac{\delta^2}{t_0^\nu}F(\delta,X_0,\ell)
  = \epsilon(\cos\ell+\mathrm i)-\mathrm i t_0^\gamma
     +O\!\left(\epsilon t_0+t_0^{\gamma+\kappa}\right),           \tag{Y26}
$$
for some fixed $0<\kappa<1$, also with one $t_0\partial_{t_0}$ or angular derivative on the error. In detail the factor $\varrho^{-1/2}$ contributes relative $O(t_0)$; the straight potential starts at relative two, no step-one term or logarithm is forced. Take the strip weight strictly between $\nu_b$ and $\nu_{b+1}$, for example $\nu_b+1/4$. The uniform finite graph bounds just proved give uniform remainder estimates with the derivatives used here. No asymptotic term of an unprescribed lower order is being discarded. All constants in this step may depend on $a$.

These finite-stage fields already have a unique smooth-for-$\delta>0$ projected root near $-1$ on a common interval $0<\delta<\delta_0$: use the leading real quadratic term and Taylor bounds as for (LC2). Write
$$
 F(\delta,X_*,\ell)-F(\delta,X_0,\ell)
                         =(X_*-X_0)\,D(\delta,\ell)
$$
with $D$ the averaged $X$ derivative along the interval. Its leading term is a fixed real $c_*\ne0$, with error $O(t_0)$ and the same differentiated bounds. Indeed $F$ tends to $c(1-X^2)$ with that rate in fixed low derivative norms, and implicit differentiation gives $X_*+1=O(\delta)$ and the same bounds for the indicated derivatives. Thus
$$
 \begin{split}
 \frac{\delta^2 R}{t_0^\nu}
     &= \epsilon-t_0^\gamma+O(\epsilon t_0+t_0^{\gamma+\kappa}),\\
 \frac{\delta^2(X_*-X_0)}{t_0^\nu}
     &=-\epsilon\cos\ell/c_*+O(\epsilon t_0+t_0^{\gamma+\kappa}).
 \end{split}                                                     \tag{Y27}
$$
In the first equation the subtraction is $\Re F(\delta,X_0,\ell)\Im D/\Re D$ before the common scaling. All these operations preserve the stated error estimates with the indicated differentiations. On the band
$$
                 \tfrac12\epsilon\le t_0^\gamma\le2\epsilon
$$
the first scaled quantity divided by $\epsilon$ tends uniformly to $1-t_0^\gamma/\epsilon$ with its logarithmic radial derivative as $\epsilon\downarrow0$. Its derivative is strictly negative and the endpoint signs are opposite for small $\epsilon$. The second quantity has nonconstant angular values, e.g. compare $0,\pi$ at the middle radius. Choose such an $\epsilon$ after the uniform estimates. The simple zero curve exists by the implicit function theorem, is periodic by uniqueness and is analytic since the field is analytic at these interior points. Its rank as a complex zero of the original field is two by the nonzero real $X$ derivative and the nonzero derivative of the second component along the first zero graph. The change of coordinates for positive $\delta$, phase multiplication and normalization do not change this rank at a zero.

## 4. Preserving all the loops

Choose $a$ initially just above $K$ with the required residue, using zero steps for the intervening rows. Each successful band in §3 lies strictly off the rim. At that fixed band the inequalities for sign, derivative and angular nonconstancy have positive margins. All persist throughout some shifted $C^{P_0}$ graph neighborhood of the current graph in our chart. Indeed the mixed inverse varies continuously in the low norm by (F16) or (TS5), giving local energy convergence in the pulled-back chart. On compact subsets of the open fluid this gives convergence in all fixed derivative orders in physical coordinates by interior Helmholtz estimates. The projected root and its first derivatives then vary continuously wherever used in these strict conditions. The neighborhoods, and their radii, need not be uniform as the bands shrink.

After recording the band, reset row $a$ to zero, then row $b$ to zero (the latter may have changed arbitrarily during the first reset). Add the zero row $a+2$. Now apply §3 at $a+3$ with the new family, taking the next band inside half the preceding inner radius. After each recorded band require the sum of all future costs to be less than half its neighborhood radius. For example at step $n$ bound the shifted cost by $2^{-n-3}$ times the minimum of one and all the preceding radii and the initial low-ball margin. Choose summable shift losses and shrinking upper bounds for the first annulus scale at each step. This is permitted because §2 allows arbitrarily small costs at the specified order, including for resets. The sequence of required derivative orders still tends to infinity; each index is used only a bounded number of times. The convergence and flatness proof in helix-limit.md §5 applies. At the limit all coefficients vanish and every band has its strict inequalities. The angular dependence of the real projected root on each of these bands survives.

The projected exterior graph is smooth to the rim, has the prescribed jets by (LC1)–(LC3), and can be spliced into the unused collar with arbitrarily small low norms by restricting its width. It cannot have a nonzero infinitesimal rigid symmetry on any open patch in the projected part. Indeed its tangency identity extends by real analyticity to the whole connected thin open annulus. All jets of this identity at the rim then vanish for the model paraboloid as well. The model identity is analytic, hence holds on a model patch. Substituting $f=(y^2+z^2-1)/2$ in the tangency identity of mirror-tree.md §4, the cubic terms force $\omega_y=\omega_z=0$, the remaining linear and constant terms give all translations zero, leaving only rotation about $x$. Such a rotation would require angular independence throughout, which the bands rule out. In the splicing interval use arbitrary sufficiently small smooth changes away from the retained annulus, with the Baire construction of mirror-tree.md. These leave the mixed problem fixed. This gives the nonrotation option **without** moving the projected sheet itself.

The resulting exact loops are therefore present on the chosen actual reflected face in the mixed fluid, and the second component is nonzero on the two bounding circles of each retained band. Shrinking the splicing collar can drop finitely many outer bands. The selected loops do not exhaust the zeros. In fact the opposite signs in each band in the same radial order force at least one more zero on every meridian in each gap by continuity, without a simplicity assertion for those zeros. On any competing smooth face with the same edge and slope its rescaled $X$ tends uniformly to $-1$, so even a full local zero collar must equal the unique projected graph there. No such choice works. In particular the loops are not asserted to be nodal curves for the true solution of the complete single-obstacle problem.

### Part B. True exposed pressure and the connected positive chamber

The sections below, including their names ending in .md, are internal to this proof. Denote by $R$ the cloud scale and $\rho$ the tree tube radius. The bore radius is $\tau$ or $\epsilon$, with no joint limit prescribed. In the geometry sections $a$ denotes the smaller central rim radius, chosen as $1/2$. In the scattering estimates $a$ denotes the isolated ball radius. The argument uses the same fixed positive $k$ as in Part A. The two bodies need not be invariant under $J$. A control here is just a small smooth change of the lower face supported in a reserved collar on the two sides of the outer rim. Require value and first derivative unchanged at the rim, the same signs and small $C^2$ norm. Nothing about solving any edge control problem is needed.

The central domains in the two scattering computations are the own exterior of the central material, or the unbounded common exterior of the original central pair with the hidden component filled. Their solution operators use the full sphere. A comparison involving a half-space mixed problem is unnecessary. Only the whole-space observation and the two bounded-room responses are used below.

### Original housing

We start with the geometry, giving the reference choices here to make all parameters explicit. Use any fixed $k>0$. At the end one can rescale. Write $r=\varrho$. Choose $0<a_0<1$ for the aperture radius (take $1/2$). For the lower central opening on $r<1$ choose a smooth radial function $f_*(u)$ of $r^2$, positive for $r<a_0$, negative for $a_0<r<1$, equal to $(a_0^2-r^2)/(2a_0)$ near the inner disk through a collar of its rim, and $(r^2-1)/2$ near 1. A convex cutoff in the strictly negative overlap gives this. Extend it smoothly and positively beyond 1. Keep $g>|f|$ by taking the upper graph sufficiently large in the middle, and for $r$ near 2 take the heights $c\pm c'\sqrt{4-r^2}$ with $c,c'>0$, $c$ large. Interpolate by convex cutoffs retaining the strict inequalities. The vertical affine image of a ball, using the center and positive half-difference divided by $\sqrt{4-r^2}$, is smooth through the fold and gives a smooth sphere bounding the body. The mixed domain before attachments is $x<f_*$ over the unit disk and $x<0$ outside it. Terms like radial seed in this proof refer to this elementary choice, with no spectral hypothesis on it.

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
 \int(\nabla w\cdot\nabla\bar v-k^2w\bar v)-i\int_I w\bar v=\int_I a\bar v \qquad(v\in V).
$$
Adding $1+k^2$ times the volume mass makes the form coercive in real part. Volume compactness gives Fredholm index zero. The homogeneous imaginary part forces the $I$ trace to vanish, hence also its normal derivative by the equation. Zero extension across a smaller open subdisk is a weak Helmholtz solution. Analyticity and connectedness give zero. The same argument works with $+i$ or an additional $L^2$ volume load. Thus these inverses are bounded without any closed-chamber spectral condition. The trace on $I$ belongs to the space obtained by restricting $H^{1/2}$ traces which vanish on the rest of the boundary. No arbitrary discontinuous step across the rim has been prescribed. The weak outward derivative there is $a+iw$.

Here and below the following elementary Dirichlet estimate suffices. On a bounded Lipschitz domain $D$, for $u\in H^1_0(D)$ with $\Delta u\in L^2$, the whole weak normal derivative belongs to $L^2(\partial D)$ with bound $C_D(\|u\|_{H^1}+\|\Delta u\|_2)$. For clarity, exhaust by smooth inner domains with uniformly Lipschitz boundary graphs. To make these, smooth the signed distance positive inward at scale $\epsilon$, and cut at level $2\epsilon$ with mollifier supported at radius $\epsilon$. Near a smaller boundary chart the signed distance has derivative at least $c>0$ in the chart's upward direction a.e. Indeed at differentiability points its gradient is the inward direction perpendicular to a touching ball at a nearest boundary point. A cone above every graph point of slope larger than the Lipschitz bound is interior and its negative exterior, giving that bound by comparison with the ball tangent plane. This works on either side. The smoothed level sets are regular graphs with uniform slope on the smaller charts. An exhaustion in the sense of eventually containing every compact subset suffices.

A fixed smooth vector field $b$ built by a partition of unity from the chart outward directions has $b\cdot\nu\ge c'>0$ on every such approximant. Solve Poisson with the restricted load $\Delta u$ and zero boundary values there. The zero extensions converge strongly in $H^1$ by the Dirichlet energy projection and density of interior test functions. For the approximating $u_j$ integrate the divergence of
$$
 2\Re[(b\cdot\nabla\bar u_j)\nabla u_j]-b|\nabla u_j|^2.
$$
The flux is $(b\cdot\nu)|\partial_\nu u_j|^2$. The interior integral is bounded by $C(\|\nabla u_j\|_2^2+\|\nabla u_j\|_2\|\Delta u\|_2)$ by cancellation of the second derivatives. Smooth loads followed by an $L^2$ limit give the same estimate. For any fixed smooth ambient test the limsup of its squared boundary norm is bounded by a fixed constant times its squared norm on $\partial D$ by graph convergence and bounded slopes. Green's formula and the volume limit therefore give the claimed estimate by $L^2$ duality. In particular there is no edge measure. Local versions follow by cutoff. This proof also applies to a bounded truncation at a distant sphere.

The unique outgoing exterior Dirichlet total $Z=U_O[p]$ is taken in $H^1_{\rm loc}$ up to the wall. We recall the direct argument. On a truncating sphere use the exterior outgoing Dirichlet-to-Neumann operator, diagonal in spherical harmonics of degree $l$ with entries $k h_l^{(1)\prime}(kR)/h_l^{(1)}(kR)$. The Wronskian makes the imaginary part strictly positive and the fixed-argument expansion gives $-(l+1)/R+O(1)$ as $l\to\infty$ (also from the finite spherical Hankel sum or recurrence). Thus the weak form with the negative sphere operator differs from a coercive form by compact mass and trace terms. The load on the sphere is $\partial_r p-\mathrm{DtN}\,p$. Throughout this calculation $\Lambda=\mathrm{DtN}$ is this same outgoing operator at wavenumber $k$, at the corresponding sphere radius. In degree $l$ the exterior radial factor for a trace at $R$ is $h_l^{(1)}(kr)/h_l^{(1)}(kR)$, with radial derivative at $R$ exactly the given multiplier, in particular $ik-1/R$ in degree zero. We use it both in the truncated form and its incident load, and to continue the scattered correction into the exterior. At the radius $T$ below replace $R$ by $T$ in this formula. Uniqueness follows by the imaginary part and continuation, so existence and boundedness follow by Fredholm. Using the Dirichlet estimate on cutoffs gives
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

### Part C. On the same connected room

The labels (TS1)–(TS5) in this part refer to mirror-tree-stability.md in A. The negative aperture input in B is $a_I$ and all true exposed pressures are computed at the final geometry. The gain used to identify rim coefficients in A never rescales these pressures. At a fixed target accuracy the gain, modulated densities, radius and separation cone are fixed before the sample limit. Both the pressure and interaction bounds apply along the chosen realization. In particular the separation and norm bounds of (DC1) are unchanged by restricting the incident list to the actual negative balls.

Here is why the uniform real family in B can be taken on **both** sides of the lower graph near the outer rim. Use $C^2$-small perturbations zero with their first derivatives at the rim, supported inside the reserved chart. In the chart pull both signed walls to the reference walls by replacing $f(r,\ell)$ by the varied defining height and using the inverse radial function of the reference height, keeping $x,\ell$ unchanged. This works since $f_r$ is bounded away from zero and covers both signs of $x$ at once. Localize in $x$ with a cutoff equal to one on all moving parts, keeping the chart disjoint from the aperture, stem, new cut and bore. This gives uniformly bi-Lipschitz ambient changes close to identity in $C^1$, independent of the cloud radius. On the real family one has subsequential $C^1$ compactness with $C^{1,1}$ limits. The outgoing truncated central inverses for the real body and for the filled obstacle therefore vary by a small bounded perturbation of the forms, with no change near their truncating spheres. This leaves all bounds entering (Y15) uniform. The remote ball patches, distances there, and the positive appendage before drilling are unchanged. Neither the detached eigenfunction test in B nor the positive response estimates depend on the modified collar. The compactness passages at each fixed cloud and later at each fixed tree use these same changes on the central chart and identity near the shrinking tubes. The pressure and forward bounds on the remote patches and disk still hold by the separated local estimates. A sufficiently small auxiliary smooth change elsewhere at fixed tree or fixed bore can be made within the strict margins, using the controlled changes specified in B.

For $r>1$ in this chart both A wall heights are positive, and the corresponding part of the negative own fluid has no contribution from this positive material. The positive room in that chart is empty: the exposed positive boundary is A's own outer face there. Thus the exterior completion affects the actual envelope and own scattering **but not the mixed problem**, even after drilling. This is why it is enough to take a genuine uniform bound for the real exterior estimates, rather than expecting the outside pressure to stay fixed under those controls.

## 4. All edge orders on the reconnected apparatus

The appropriate mixed experiment now takes the whole negative own fluid, $I$, and **all** of the new positive room. On the exterior plane take Neumann, on $\Sigma_+$ impose the necessary Dirichlet zero, and on the other walls impose the real Dirichlet condition. There is no wall across the bore or $I$. This is an auxiliary experiment. No two solutions were set equal in the newly enlarged hidden chamber. Under actual equality the restriction of $U_A$ would solve this mixed problem, by the covariance and continuation argument of mirror-tree.md. The condition still missing at $\Sigma_+$ includes its full derivative.

At the fixed tree this mixed problem converges in both local senses (TS4) to the old one at the protected rim. In the disconnected limit one has the old mixed problem and the homogeneous Dirichlet appendage. The latter has no eigenvalue $k^2$. Here are details of compactness for the non-Dirichlet end. Take the old truncated mixed domain and the positive appendage, and adjoin one fixed open tubular neighborhood of the joining arc with rounded overlaps at its ends, of small fixed radius containing all the subsequent bores. It is disjoint from the visible plane and the truncating hemisphere. Extend the varying energy functions by zero within that fixed Lipschitz union across all new Dirichlet walls. The same support argument, now with the unchanged mixed face and outgoing hemisphere, gives the limiting energy space. Recovery tests are the two old domains' tests extended by zero or cut off as in §2. The lower-order terms in (TS3) are compact in the larger domain. The two limiting uniqueness statements give a uniform inverse by the preceding contradiction argument. For a sequence of unit weak loads on the fixed rim chart take a weakly converging subsequence. The solutions there for the new and old domains with the **same** loads differ by a function tending to zero in local volume $L^2$. The loads cancel on the common larger chart, so the cutoff energy inequality in (TS4) makes this difference go to zero in the smaller $H^1$. This proves norm convergence, and likewise convergence for the fixed plane. Localized complex shifts and subsequent small graph motions are handled by (TS5), with their supports well separated from the bore.

Choose the tolerance and shift estimates of helix-start.md, the finite cloud, then the tree with the above spectral gap and global estimates, then the bore with (Y19) and the additional local accuracy just proved. All auxiliary smooth perturbations can be made within the strict margins. Apply the finite initialization and the entire proof of helix-limit.md on this fixed reconnected apparatus. The mixed field has the two independent smooth germs there to every order while the actual aperture input belongs to the ball in (Y18). For every input in this ball the positive pressure residual is at least $c\sqrt N/2$ by (Y19), so the second matching equality of (Y17) fails. By (LC1)–(LC3) in A, the unique graph of the projected reflected zero can also be used in the exterior collar. Its jets agree with the parabolic model, so a cutoff on a sufficiently short collar fits in any required small $C^2$ margin. This choice does not affect the mixed problem as that exterior positive part is unchanged as a set of excluded mixed fluid. A projected nodal graph alone gives no assurance of nonrotation of that patch.

## 6. Simultaneous choice of the finite device

The potentially circular step is that the controls solving the edge equations will be determined after the remote geometry, whereas the pressure obstruction needs to apply to those very controls. The following ordering verifies compatibility.

1. Fix the central guide, smooth completion, old rim and port, disjoint future stem and bore regions, a reserved collar and a real central family. Use a small $C^2$ ball with the required zero jets and signs in that collar. The margin can be fixed before choosing a distant cloud. In particular the tree may leave the overlap along a stem whose contact and exit charts are a fixed distance from the collar. Mirror-tree.md §2 routes the rest into the free region below the base. Mirror-tunnel.md §2 uses a different sector for its new interior crossing.
2. For applying helix-start.md and helix-limit.md, fix the finite derivative counts required in the ten-row estimate first, then the large initial index, the reference illumination, profiles, comparison tolerances and angular shift width. Require all eventual height changes to fit strictly inside the real family in step 1. These conditions, including the finite-order high-norm requirements on the **local** graph, are chosen before the cloud. The comparison concerns the normalized mixed field and the local weak-source operator. No global uniform bound on the norm of an inverse in a growing region is asked for.
3. Fix one small $a_s$ with $ka_s<\pi$, the finite gain, and the sampling data for the specified tolerance. Use the same deterministic sequence satisfying (DC1) and the required focusing estimate. Increase $R$ until the two local errors before connecting are sufficiently small by (DC3), the disconnected pressure distance in §3 has its strict margin and the preconnection far-field discrepancy has the required positive margin by (Y14) at $\psi=1$. The latter global checks are uniform on the prechosen real central family. The focused sampling is only used for the mixed local comparison. No division by the gain enters (Y13)–(Y19).
4. At this large **finite** $R$ choose the tree and then one sufficiently small positive thickness $\rho$ so that the capacity estimates, the disconnected-to-connected pressure passage, the far-field margin, (TN1) with a strict gap, and the local operator estimate (TS4) all hold. Each is a requirement for all sufficiently small thicknesses at this fixed finite choice. Make any additional smooth tree perturbations sufficiently small at that thickness, including nonrotation modifications, retaining strict margins. A fixed passive term of the collar can be inserted with arbitrarily small nonzero coefficient by the pullback argument of mirror-tree-stability.md §4. When comparing in a common chart it is included in the reference pullback. Alternatively introduce it after choosing the bore, using the inverse at the fixed apparatus and the uniform pressure and budget estimates on the whole real collar family.
5. At the frozen tree choose the bore path with its positive clearances and establish the common forward constants of the aperture estimate (Y18) on a sufficiently small interval of positive radii. Require (Y19), preservation of the far-field margin and the needed additional local mixed tolerance. To check the latter, embed the old truncated mixed domain and separate satellite plus the new rooms in the fixed larger connected mixed domain of (TU6). Extend by zero through the new Dirichlet sides. A bounded weak limit is supported on the old mixed domain and the detached satellite up to the null arc, with the corresponding zero traces. The old tests recover by zero extension. Compact lower terms in (TS3), outgoing mixed uniqueness on the old connected domain and the strict satellite gap thus give the uniform inverse. For any sequence of unit local weak loads on the common rim chart, take a weakly convergent subsequence. The old and new solutions with the **same** load have equal limiting restrictions there. Their difference tends to zero in local volume $L^2$. On a larger shared chart the loads cancel exactly, so the test of their difference by its cutoff times itself as in (TS4) gives strong convergence in the smaller $H^1$ norm. This proves operator norm convergence for the localized weak-load response, as opposed to pointwise convergence for one incoming wave. The plane solution converges there as well. The operator with arbitrary loads concentrating on the shrinking passage is not being compared in norm on the whole larger domain.
6. All the step 5 requirements hold together at a sufficiently small **positive** $\epsilon$. One may make the bore-wall changes of mirror-tunnel.md §5 within these margins. At a fixed member this also follows by ordinary small pullbacks on unaffected charts and continuous dependence on the remaining fixed domains. If making changes while shrinking $\epsilon$, preserve (TU6), containment in the fixed larger room and agreement on all the protected charts. The compactness arguments above still apply. No common bound on derivatives in the shrinking bore charts is needed for those arguments.
7. Freeze the remote apparatus and bore. For all subsequent local angular and height perturbations use (TS5) with the common localized return $R_{\rm loc}$ and form difference $D$. The usable radius is governed by $\|R_{\rm loc}\|\|D\|<1$, and the perturbed return is $(I+R_{\rm loc}D)^{-1}R_{\rm loc}$. This follows by applying the global inverse first and restricting, then substituting the restricted solution into the global equation. It does not require the product of $\|D\|$ with the **global** inverse norm to be small. This distinction ensures the prescribed local comparison radius has not been invalidated by the choice of tree or bore. Now perform the finite initialization and the successive edge solves on this same connected geometry. Their real heights and limit remain inside the admissible $C^2$ margin. Any subsequent smooth unused exterior completion with the stated jets can be cut off sufficiently close to the old circle to stay in that ball. It preserves the drilled mixed domain, although $\beta$ itself can vary, so it is the uniform version of (Y19) that applies.

The order could also be carried out at every sufficiently large selected $R$, choosing the cumulative connection, perturbation and bore errors in the unscaled far fields at most a fixed constant. These errors then cost $o(1)$ after the normalization in (Y14), since the undisturbed differences are $O(\sqrt N)$ in norm. A **single** finite configuration is sufficient for passing every local edge equation and failing the global test. The local iteration does not take an infinite-cloud limit. In the disconnected case (Y13) supplies its own homogeneous satellite equation. In the connected case it supplies the unchanged prescribed exterior pressure lower bound, while the new interior response is tested by (Y19). These are distinct uses of the same external data.

### Conclusion on the fixed apparatus

In the last step of the order prescription use Part A's simple-root bands and summable precautions from helix-loops.md, including angular nonconstancy. Their finite coefficients, contour shifts, low rows, annular solves and preservation estimates use only the response on the shared chart and the same small local perturbations, available by Part C. They can be required to stay in any given sufficiently small real control ball by the accuracy choice, with the passive term and collar changes accounted for as in A. The physical input to the new mixed problem remains precisely the unit plane. Dividing by a positive gain affects neither the projected graph nor the sign and rank conclusions. Now use the analytic projected exterior graph, not a freely selected flat alternative. The graph has all its model jets, so (by cutting off its flat difference) it fits into the positive part of the family of B. It leaves the mixed solution fixed as shown above. The nonrotation argument at the end of A applies on that retained open collar and to the transition. The bore perturbations are chosen before the mixed controls as in B. This gives the stated single genus-one pair. The exterior pressure is the one for this final pair. In particular (Y18) and (Y19) apply to this very graph.

If the two complete physical far fields were equal, exterior uniqueness, covariance and continuation give $U_A=U_A\circ M$ on $E$ only. The actual total then restricts to the mixed problem of Part C including its boundary zero on $\Sigma_+$, by the zero trace of $U_B$ there. On the reflected outer graph it must also vanish, contradicting the opposite signs. Independently, restriction and gluing in B give exactly (Y17), precluded by (Y19). The stated joint lower bound also follows directly from (J4) and the far-field discrepancy on this fixed assembly.

To restore arbitrary physical $k_p,d$, take $Pe_z=d$ orthogonal, scale by $s=k/k_p$, and compose fields with $P^\top X/s$. The incident coefficient remains one, the FF4 amplitudes scale by $s$ with inverse rotation, and all open, topological and smooth properties persist. Use impedance $\partial_\nu\pm i/s$ after scaling. Both pressures and inputs then acquire a factor $1/s$ after composition, isometric for surface $L^2$. The auxiliary impedance is a trace convention and no physical interface has been added.


Use AGENTS.md to verify the above proof for the statement.