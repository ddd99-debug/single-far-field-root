# A real base with pairwise transverse angular integrations

This construction uses the same unit incident $p(X)=e^{iz}$, $M(x,y,z)=(-x,y,z)$. It is for paying the *whole trace* on many lines, with one important relaxation: the common vertex here is exterior. It is not a proof of the required critical sampling assertion at the exposed wall. The small size below serves only to give a simple independent physical check. The base inverse is not obtained by taking the final geometry to zero size.

## 1. The common region

Put the vertex at zero. Let $e_i=\cos\lambda_i e_z+\sin\lambda_i e_y$ for an arbitrary **finite**, nonempty list of distinct angles in $(0,\pi/12]$. Put $v_i=\cos\lambda_i e_y-\sin\lambda_i e_z$. Write $X=r\omega$, $w=(\omega_y,\omega_z)$, $u_i=e_i\cdot\omega$ and
$$
 \omega=u_i e_i+(1-u_i^2)^{1/2}(e_x\cos\phi_i+v_i\sin\phi_i).
$$
The solid torus $T_i$ has as its open meridional section the following *same* rounded rectangle $D$ in $(r,u_i)$. Start with $1/4<r<1/2$, $|u_i|<c=3/5$. Round only inside small corner rectangles. More precisely set $\chi(s)=e^{1-1/s}$ for $s>0$ and zero otherwise and take
$$
 D:\quad \chi((1/4+\delta-r)/\delta)+\chi((r-1/2+\delta)/\delta)
          +\chi((|u_i|-c+\delta)/\delta)<1.
$$
Here $\delta>0$ is small. The gradient at level one never vanishes. These sections are smooth disks, each also in the coordinates $(\rho_i,t_i)=(r\sqrt{1-u_i^2},ru_i)$ with $\rho_i>0$. Parametrize the boundary in the latter coordinates by arclength $s$. On the two circular radial extrema the plateau has $|u_i|\le c-\delta$.

Denote by $\mathcal D=\bigcap_i T_i$ the common open set. It is connected. At fixed radius in the allowed open interval, the $w$-disk intersected with all the open strips $|u_i|<c(r)$ is convex, where $c-\delta\le c(r)\le c$ is obtained from the section. Lift the disk to the two hemispheres, connected through the two available mirror bands, for instance around $\pm e_y$. This also shows that the $x>0$ part is connected. In particular one may route finitely many disjoint smooth connecting paths in the interior. We will use only one crossing path from the positive to the negative half, near $e_y$, meeting the mirror normally at a single point.

There are three distinct constant values of $\phi_i$ near zero for each $i$ with this property: on the three curves $(s,\phi_i)$ **all other** $|u_j|<c-3\delta$. In fact the bound
$$
 |u_j|\le c|\cos(\lambda_i-\lambda_j)|+
                         |\sin\phi_i|\,|\sin(\lambda_i-\lambda_j)|
$$
allows first choosing a sufficiently small common angular interval, then $\delta$. Thus at an interior meridional radius the other tori impose no contact, and near a common radial extremum their relevant boundary is part of the sphere of that radius. At the same $s$ the arguments of $p$ on different copies for $i$ have positive minimum separation modulo $\pi$ (minimum over the compact curves, for the fixed finite list and distinct offsets), because
$$
 z=r\left[u_i\cos\lambda_i-\sqrt{1-u_i^2}\sin\lambda_i\sin\phi_i\right].
$$
They lie in $[-1/2,1/2]$. The assumption $\lambda_i\ne0$ matters in this argument.

## 2. Disjoint short contacts and control supports

Contact arcs from different tori may intersect on the two common spherical plateaus. We first separate them. In the open $w$-disk the curves on a sphere have equations
$$
 w=u_i e_i+b_i\sqrt{1-u_i^2}\,v_i,\qquad b_i=\sin\phi_i.
$$
At offsets zero any two with different axes meet just once at zero and transversely. For all sufficiently small offsets they still have just one intersection on the compact ranges, near zero, by compactness and the implicit function theorem. These intersections are strictly inside the spherical plateaus. For each fixed $i$ choose the offsets so that on its three copies all intersections with other axes have **different** $u_i$ coordinates (on one plateau at a time). Indeed the linearization of the intersection abscissa is
$$
 u_i=(b_j-b_i v_i\cdot v_j)/(e_i\cdot v_j)
$$
where $b_i,b_j$ denote the two actual copies. Distinct pairs give different linear forms by their supports and nonzero coefficients. Avoiding finitely many equalities is possible by taking offsets along a generic line sufficiently close to zero. Arcs from different copies of the same axis do not intersect.

Delete small open subintervals around every such intersection, on both curves, with their projected closures in the $s$ circle disjoint among deletions for the same $i$. Add further cuts, also with disjoint closures for that $i$, so that every remaining closed piece has arbitrarily small length. For instance take disjoint slightly staggered finite meshes avoiding the original finitely many cut centers, then shrink all the cuts. Choose the length so the oscillation of $z$ on each piece is below $1/100$ of the positive argument separation for its axis. Each $s$ still belongs to the interiors of pieces of at least two copies. By a further sufficiently small shrinkage of these closed pieces the same holds. There are now finitely many disjoint short contact arcs. Thicken their parameter intervals slightly for the actual contacts and leave compact interior subintervals for control supports. One may arrange that *open* subintervals where cutoffs equal one give double coverage. All choices are made with strict margins. Include the $M$ images. No reflected arc meets a positive arc.

Work in $\mathcal X_i(s,z',y)=X_i(s,\phi_i+z')+y\,n_i(s,\phi_i+z')$, normal coordinates of $\partial T_i$, with positive $y$ outside the solid torus. Here $z'$ is an angular increment, not the physical height $z$. Make a disjoint narrow capsule inside each chart with wall
$$
             y=-{z'}^2 A_i(s,z'),\qquad A_i(s,0)>0
$$
on the whole required contact interval, passing smoothly to a positive clearance at the ends. For example take
$$
       (1+y/\epsilon)^2+({z'}/\epsilon)^2+\xi(s)<1,
$$
with $\xi$ zero on the contact interval and increasing smoothly to above one across each end, crossing one regularly. Extend the zero set a little beyond all control supports. This is a smooth topological ball. Its closure is inside all the closed solid tori: for others the transverse angular coordinates have the margin above and only the radial limits need checking, which are already imposed by $\overline{T_i}$. It meets no other observation surface except on the common radial caps. Where $r$ is near one of those limits, the observation surface of any $j\ne i$ near the contact is the corresponding sphere. For the coordinates of that observation on this sphere one has
$$
    \partial_{z'} u_j=\sqrt{1-u_i^2}\cos(\phi_i+z')\, e_j\cdot v_i
$$
on the parametrized $i$ meridian surface, hence the derivative stays nonzero on the sphere graph over that surface near all common contacts. In fact the same angular expression with a smoothly changed meridional latitude holds on the normal offset to the sphere, as the meridian normal flows preserve $\phi_i+z'$. The graph is $y=B(s)\ge0$, independent of $z'$, near such contacts. The sign is because $\overline T_i$ is between the two spheres and its outer normal has strictly positive inner product with the relevant spherical outward normal of that annulus there. Thus the cross observation in an active chart has a gap $B(s)+{z'}^2 A_i$. One can cut off in $s$ within these charts and retain a positive clearance everywhere else except in fixed inactive portions of the wall. The physical $\phi_j$ integration over a cross chart can use $s$ as variable at fixed $u_j$ because the indicated derivative is nonzero. This is the transversality used below.

## 3. Genuine complex pressure rank

We give details of the thin-set limit used twice. A finite union of smooth compact arcs in a bounded ball has $H^1$ capacity zero. For an arc of bounded length use a Lipschitz cutoff equal to one up to distance $a^2$, tapering linearly in log distance to zero at $a$. Its $L^2$ norm goes to zero and its squared gradient integral is $O(1/|\log a|)$ by the $O(t^2)$ tube volume estimate on dyadic shells. Taking a finite maximum works for unions. One may smooth these cutoffs with slightly adjusted inner and outer widths.

Consider exterior Dirichlet solutions on a fixed enclosing ball, zero extended through all solids and equipped with the exact outgoing boundary operator for the scattered field. Suppose the solids contain a fixed smooth solid (possibly a finite disjoint collection, or empty), the extra material lying in shrinking neighborhoods of fixed arcs. Assume the limiting exterior is connected. The closed subspaces of $H^1$ of functions zero in the solids have weak limits contained in the subspace for the fixed solid. Conversely every element of that limiting subspace can be approximated strongly by functions in the varying subspaces. First approximate by smooth functions vanishing near the fixed solid, by the smooth-boundary zero-trace property, then multiply by one minus a cutoff as above, using a diagonal sequence. These statements apply even if the extra material has little smooth junctions exterior to the fixed solid.

For completeness the boundary form on this ball is
$$
 a(f,g)=\int (\nabla f\cdot\nabla\bar g-f\bar g)
                 -\int_{\partial B}(\mathcal T f)\bar g,\qquad
 a(U,g)=\int_{\partial B}(\partial_n p-\mathcal T p)\bar g,
$$
where $\mathcal T$ is the outgoing Dirichlet-to-Neumann map. It is bounded from $H^{1/2}$ to $H^{-1/2}$ with nonpositive real part in the trace pairing. For example each spherical degree has eigenvalue $({h_l^{(1)}})'(R)/h_l^{(1)}(R)$ at radius $R$. The squared modulus of $h_l^{(1)}(R)$ is $R^{-2}$ times a polynomial in $R^{-2}$ with positive coefficients. To see this, $R h_l^{(1)}(R)$ is a unit-modulus constant times $e^{iR}$ times a polynomial of degree $l$ in $i/R$ with real coefficients and constant one, by the elementary spherical recurrence. For $f=|R h_l^{(1)}(R)|^2$ the radial ODE gives
$$
 f'''+4(1-l(l+1)R^{-2}) f'+4l(l+1)R^{-3} f=0.
$$
With $f=\sum c_m R^{-2m}$ this gives
$c_{m+1}/c_m=(2m+1)(l(l+1)-m(m+1))/(2(m+1))$ up to the terminating index. Hence the real part of the logarithmic derivative for $h_l^{(1)}$ is between $-(l+1)/R$ and $-1/R$, and the Wronskian gives imaginary part $1/f\le1$. This proves the stated bound.

The form gains coercivity by adding twice the mass. The limiting homogeneous outgoing problem has only the zero solution by the positive imaginary Wronskians and interior continuation in the connected exterior. This proves uniform boundedness of the total solutions: divide an unbounded sequence by its $H^1$ norms, take a weak limit and use the strong testing approximation just proved. The limit solves the homogeneous limiting problem and vanishes. Compactness in $L^2$ and the coercive estimate then contradict normalization. For the bounded solutions the same argument identifies the limit and gives strong convergence by testing with the difference from a strongly approximating sequence for it. The equation yields smooth local convergence away from the changing sets, including on fixed smooth boundary pieces where the geometry remains unchanged. This uses the ordinary interior and homogeneous Dirichlet local estimates with nested smaller patches.

First shrink the disjoint capsules to their finitely many separate arcs. All closures then lie in arbitrarily small disjoint smooth neighborhoods of those arcs, chosen so that the oscillation in incident phase in each neighborhood is still below $1/50$ of the corresponding separation. The limiting solution is $p$. Thus on **all** the enclosing boundaries the true total lies strictly inside the chosen sector of complex width below $1/5$ of the separation, centered at a reference incident argument of each arc. Both real projections defining the open sector have strictly positive outer values, and zero values on that component. The interior maximum principle and boundary point lemma give strictly positive derivatives into the fluid for both projections at every contact. Indeed the Helmholtz operator in these neighborhoods becomes a uniformly elliptic operator without zero-order term upon writing the function as $\cos(z)$ times a new unknown and dividing by $\cos(z)>0$. The neighborhoods may be chosen as elementary tubes with connected annulus outside the capsule. Thus fixing sufficiently thin **positive** capsules gives pressure vectors positively separated from collinearity at all required pairs of tips. This argument does not presume the pressure itself has the incident amplitude.

Connect the positive components by a tree of thin tubes and use its reflection for the negative ones. A single bridge crosses near $e_y$ as above. The paths attach on back sides with positive clearance from every observation surface. For explicit routing, inside the common open set first use a short inward path from each contact arc midpoint to a point a fixed small distance inside all tori, in its own disjoint chart. Join those points in the open connected $x>0$ part, also including one point for the bridge, by finitely many simple smooth arcs with disjoint interiors, possible by small general-position perturbations in dimension three. Use a straight short segment across the mirror near $r e_y$ and its half-connections. All compact subarcs off the initial paths have positive clearance from the contact arcs. This routing can be fixed before choosing the capsule radii. Junctions may be separated along the back of each capsule, or one can use interior tree junctions. For fixed capsules take the compact connecting arcs with ends normal to the wall and thicken them to much smaller radius. Use ordinary circular tubes away from junctions and small balls at interior vertices. Smooth transverse rims outward in arbitrarily small neighborhoods, preserving the fixed tips. For example in two local defining coordinates replace the minimum defining the union by its smooth concave regularization equal to the minimum outside a small neighborhood of equality and no bigger than the minimum. On the zero level here the coordinate gradients are independent. This adds only a vanishing neighborhood of the seams. The construction adds material and the graph of connections is a tree. The boundary remains connected, smooth, embedded and one-sided, since each tube joins separate components after deleting one disk from each sphere and inserting an annulus. This also shows the complement is connected, or one can use separation by the connected closed boundary. In the second thin limit the true pressure on the compact active tips converges smoothly to its fixed-capsule values. Choose fixed connecting dimensions small enough to retain the rank everywhere.

We may also arrange that $\Re U>1/2$ on the sphere of radius $3/4$, first for the capsules by convergence to $p$ ($\cos(3/4)>1/2$), then for the connections by the second limit. Consequently $\Re U>0$ in the fluid inside that sphere and $\partial_\nu\Re U>0$ on the whole wall, again by the quotient maximum principle and Hopf. The interior fluid in this ball is connected because paths in the exterior can be brought inside the enclosing sphere by radial truncation beyond all the material. This strict bound persists for small smooth perturbations by continuity. In particular it is an independent obstruction to a physical crossing match for these specific small shapes.

## 4. Auxiliary patches and the free sections

Choose two reflected small patches in the interior of the common open set on a tube away from all junctions and active tips. Flatten a disk and insert the smooth family of pits in the annulus lemma below, preserving reflection. The flattening on a sufficiently small patch is arbitrarily small in $C^1$ by using a cutoff of the quadratic remainder in tangent coordinates. Insert the pits with arbitrarily small $C^1$ size. The true solutions and pressure at the fixed tips depend continuously under this modification: the pullback of the bounded-ball form to the old domain changes arbitrarily little in operator norm on $H^1$ and is uniformly invertible by the old inverse, and the tips have unchanged charts. Local estimates likewise apply to the sphere at radius $3/4$. Keep the two strict margins. Finite additional normal controls supported on the flat annuli can later be chosen without any contact constraint.

In this construction we may keep the whole closed material away from the compact portions, $1/4\le r\le1/2$, of the following free sections for each $i$:
$$
 w=a e_i-\beta\sqrt{1-a^2}\,v_i,\qquad -1\le a\le1,\qquad x>0\quad (|a|<1).
$$
Take a common $\beta<1$ sufficiently close to one. Indeed the positive material is bounded away from $x=0$ except near the single bridge at $+e_y$, and near that bridge $w\cdot v_i>0$ for every $i$. At the limiting ends the axial directions themselves are away from the material by the strip bounds. These sections have open clearance for all finite radii. They allow analytic continuation of the independent ridge derivatives in the adjoint argument. Also for each boundary parameter of each torus there is a free open azimuthal interval with $\cos\phi_i\ne0$.

We now have one fixed symmetric legal base $A_0$. Its original plane response is symmetric so every first cosine integral vanishes. Near each active part the entries of the two-real-row principal matrix for its own observation are nonzero real multiples of the respective true pressures, and every point has rank two with a uniform bound for this fixed construction. These conclusions include the smooth modified base, not just the disconnected limit. No bound uniform in the number or separation of the axes is claimed.
