# A true pressure passing two full sign tests and failing the graph return

This author construction separates the necessary inequality (A4) of aperture-cone.md from the unweighted and upper-height pressure signs, including every constant real phase. It uses the stipulated coefficient-one plane and the actual exterior solution of one finite filled body. The fixed geometry is selected by successive strict inequalities. The limiting disconnected scatterers and the limiting screen are only used to select it.

## 1. Target

Use the notation $S,B,L$ of aperture-cone.md for a real projection of the measured pressure. Regard $S$ and $B$ as real quadratic forms on the two quadratures of the incident experiment. There is a finite mirror and half-turn pair with one genuine bounded common chamber and several exposed joining circles, satisfying the following conditions.

* The negative room has $-8<x<0$ and $n_x>0$ on the open real parts $\Gamma_-$. The hidden upper wall is a graph of maximum at least $4$. These dimensions are given in the auxiliary frequency units of rooms-bay.md.
* $S$ and $4S-B$ are positive definite. In particular all the full constant-projection unweighted signs and the signs obtained by the upper height pass.
* In one real projection $B>S$. Consequently **no** positive graph closure with these same negative faces, aperture and measured data can give the full match, even if the new height is not bounded by four.

We do not claim an exact solution of the pressure transfer on this example. The obstruction is to the two equations together. An independent pressure-only obstruction can coexist. The use of several exterior crossings allows us to modify the two pressure functionals at different orders without touching the prescribed upper return chamber.

## 2. Starting with the genuine resonant bay

Use rooms-bay.md §§2–6 including its small-disk calculation, in the unscaled $k_\varepsilon$ coordinates. We need two consequences on one smooth member. First choose a small $\varepsilon$ in the family (B8)–(B10) there. Project to the real phase given by multiplication by $\overline{A_\varepsilon}/|A_\varepsilon|$ followed by real part. Divide that real field by $|A_\varepsilon|$. The strong convergence (B9) now has the positive real first mode $\phi$ in the box $C$ as its limit. By (B10) the localized signed pressure is positive. The cutoffs include all negative contributions of $n_x$ and at most all positive ones, so $S<0$ on the approximating finite smooth members in this phase. This last inference is made after taking the limit to a fixed open disk as in §6 there.

Secondly the weighted form $B$ is **positive** on the same phase. For compactly supported $\zeta=1$ around the entire obstacle, the formula for this sign is
$$
       B=-\int_E \nabla\big((-x)_+\zeta\big)\cdot J(Z).
$$
Here $J$ denotes the momentum tensor column of aperture-cone.md on the indicated real projection. The weight is Lipschitz and vanishes on the plane, so it sees only the negative face. The identity follows by the same flux calculation as (B2), or by truncation and approximation. For the piecewise smooth envelopes used here the angle on the fluid side at a rim is $\pi/2$. For definiteness the flux identity through such corners is justified in §5 below. After the same normalization the volume expression converges to
$$
   \int_{C\cap\{x<0\}} J_x(\phi)
          =\int_{C\cap\{x<0\}}2|\partial_x\phi|^2>0
$$
because the box mode is even and the half-box energy has zero boundary work. Thus the two strict inequalities hold first in the volume calculations at a fixed sufficiently small disk and then on a sufficiently accurate smooth member. Choose the base graphs there with $g<7$, $g>4$ everywhere and $g>5$ near the center of $I$, possible in the explicit approximation. Within the hidden disk change $f$ in an interior neighborhood to have maximum $4$, keeping $f<g$. The filled obstacle and both exterior pressures remain unchanged. Use $e_1$ for this favorable real projection and $e_2$ for an orthogonal one in the two-dimensional real phase space. Write the starting forms $S^0,B^0$. Thus $B^0_{11}>0>S^0_{11}$.

## 3. A small additional crossing

Take the fixed auxiliary legal body $A_*$ given by the image of $t^2+|u|^2<1$ under
$$
               x=(t+c)\,d(u),\qquad 0<c<1
$$
with smooth positive $J$-even $d$ on the plane. Require $d=c/\sqrt{1-c^2}$ on $r=\sqrt{1-c^2}$. For example perturb this constant by a small multiple of $(r^2-1+c^2)z$ with a smooth cutoff. The two graph branches have $g>|f|$ inside the footprint and the single crossing has lower slope $+1$. The intersection is on the inside of this circle and there is no hidden opening here. The union with the mirror has a connected exterior and piecewise smooth wall, with $\pi/2$ fluid angle at the rim. Write $O_*$ for the filled union, $E_*$ for its open exterior.

Let $P$ be the harmonic exterior potential zero on $\partial O_*$ and tending to one. Its decaying correction is the negative equilibrium potential, and $P$ is even in $x$. On the negative face, in the orientation of the room normal pointing into $E_*$, the static sign is
$$
        s_*=-\int_{\Sigma_*} n_x|\partial_nP|^2
             =\int_{x=0,\ r>\sqrt{1-c^2}} |\nabla_u P|^2 >0.    \tag{A5}
$$
Indeed integrate the zero-frequency momentum on $E_*\cap\{x<0\}$. On the plane the derivative in $x$ vanishes and the large hemisphere term tends to zero by $O(|X|^{-2})$ gradient decay. The trace is not constant, since otherwise its Cauchy data force constant potential throughout the exterior.

Choose finitely many distinct points $P_j=(0,0,z_j)$ in the open visible plane away from the starting body. Insert copies $P_j+r A_*$ with their mirrors. At this stage the copies are disconnected from the main piece. Write $Z^0$ for the original filled exterior total and $v_j=(e_1 Z^0(P_j),e_2 Z^0(P_j))^\top$ where $e_i$ is applied as a real functional. As $r\downarrow0$ the actual pressure forms of the whole collection tend to
$$
                 S^0+s_*\sum_j v_jv_j^\top,\qquad B^0 .           \tag{A6}
$$
The cap pressure scales by $1/r$, its area by $r^2$, and its contribution to the weighted form has one more factor $r$.

Here are details validating this limit with the actual incident plane. Fix separated balls about the centers disjoint from the base and from each other. A single added obstacle in its scaled variables has frequency $rk_\varepsilon$ and outgoing solution operator bounded down to zero frequency from Dirichlet data of trace class $H^{1/2}$ to $H^1$ in fixed truncated neighborhoods. On an enclosing sphere the exterior DtN entries tend to $-(l+1)/R$ and the small-frequency forms converge in operator norm by the finite Hankel expansion, uniformly in degree after division by $1+l$. The static variational problem is coercive by its gradient and sphere trace terms. A lifting and small perturbation therefore give the bound and convergence.

For a Helmholtz field incident in a fixed center ball, the trace norm in the scaled coordinates is bounded by a constant times the $C^1$ norm of that field there. The outgoing correction on any other fixed separated ball or near the base has $C^m$ norm $O(r)$ times this bound for every fixed $m$, by Green on a sphere of fixed scaled radius. Indeed its scaled Cauchy data there are bounded by interior estimates, the physical normal derivative costs $1/r$ and the area gives $r^2$. Correct the incident trace of this outgoing field on the fixed base by solving the fixed original exterior boundary problem. The second correction is again $O(r)$ on all center balls, by the fixed-geometry inverse. Thus for the vector of local incident fields on the finitely many small copies the off-diagonal scattering contributions and all the base reflections together have operator norm $O(r)$ on the product of local $C^1$ Helmholtz spaces. The right hand side is the restriction of $Z^0$. For separated closed balls one can use interior solutions continuous with first derivatives up to the spheres and the supremum of these norms. Neumann series gives the exact solution and convergence of every incident field to $Z^0$ there. Summing the corrections satisfies all Dirichlet conditions and the prescribed radiation.

The scaled totals near the copies converge to $Z^0(P_j)P$ in local $H^1$ up to the wall. Near the original wall the total converges to $Z^0$. Each total has zero wall values, so a cutoff of their difference in the fixed charts has normal derivative converging in $L^2$ by the Dirichlet estimate of ports.md, including at the transverse edge. In scaled variables the small change of frequency contributes only a vanishing volume load. This proves (A6).

## 4. Choosing pressures and connecting the components

In (A6) we can approximate $v_j$ by any desired real unit vectors, independently, by taking the finitely many $z_j$ sufficiently large positive and well separated with prescribed phases. This uses $Z^0(0,0,z)=e^{ik_\varepsilon z}+O(1/z)$ on the visible plane. Set
$$
               T=B^0_{11}/2-S^0_{11}>0 .
$$
With enough pairs of unit vectors $(\cos\theta,\pm\sin\theta)$ we can add exactly $T$ to the first diagonal in the ideal matrix and nothing to its mixed entry. Take additional vectors parallel to $e_2$ until both the resulting $S$ and $4S-B^0$ are positive definite. This is possible by the determinant criterion, since the first diagonal entries are now $B^0_{11}/2$ and $B^0_{11}$. The strict opposite inequality $B^0_{11}>S_{11}$ holds as well.

Make the unit vector approximations sufficiently accurate, then fix sufficiently small positive copy radii by (A6), preserving the strict tests.

Connect the positive bodies in a tree by thin smooth tubes in $0<x<8$ away from the plane, the negative bodies by their reflections. The attachments on the positive side are to exposed patches of $A$, and similarly for the negative side to exposed patches of $B$. For clarity, the positive paths may be in $y=0$, starting on the back sheet of the main member near the high-$z$ end, going over it at $7<x<8$ and down to the first new copy. Between subsequent disjoint copies join separate top points by arcs passing above the bodies in the successive $z$ intervals. Use distinct ordered points, bend into the outward normals near the endpoints and keep a positive clearance from all other walls. This is possible since each added piece has a strict positive exposed cap at its axial center. The paths are pairwise disjoint up to the specified attachments. At fixed radii even the smallest clearance required from the plane is positive. Take round normal tubes of radius $t$ and smooth each join in a ball of radius $O(t)$ at its foot. In smooth normal coordinates at a foot this is the usual rounding of a disk attachment by joining a circular cylinder to the plane along a monotone meridional turn, flat to all orders at both ends of the turn. The bases are disks. The smoothing can include the old material and stay inside a fixed multiple of the $t$-tube around the path including its feet. It can be made $J$-invariant by symmetric coordinates.

Each individual solid is joined by a tree of ordinary handles between different ball components. It remains a connected ball with smooth connected one-sided wall and connected own exterior. The original two-graph main piece is a ball by its disk footprint and single regular fold. All new portions lie in the old unbounded common fluid and meet no mirror tube or opposite material. They do not enclose an additional common chamber. One direct check is to connect points in the old exterior by paths avoiding the finite arcs and then bypass any smaller tube along the outside of its cylindrical wall and rounded join. A slightly enlarged tube meeting the old wall in the two slightly enlarged attachment disks has connected lateral boundary in the old fluid, so every excursion through it can be bypassed. These neighborhoods are disjoint. Points in the intervening thin collars connect outward by the local product and turn coordinates. Thus the only bounded common fluid is the original $H$. The new negative tubes join the former negative rooms, with their exposed surfaces added to $\Sigma$. They make no change to $\Gamma_-$, the sign of its normal, the aperture or the hidden closure. There is one additional transverse outer rim for each new pair. All conditions of aperture-cone.md hold with $L=8$.

## 5. Passing the two full pressure integrals

We spell out the flux step. On each fixed exterior the circular or smoothly curved rims have transverse fluid angle $\pi/2$. For a solution $v$ with zero face values and any $\gamma\in(1/2,1)$ one has, in a small rim tube with transverse radius $\rho$,
$$
                \int \rho^{-2\gamma}
                    (|\nabla v|^2+\rho^{-2}|v|^2)<\infty .
$$
Indeed in normal-plane polar coordinates the available angular interval has length $\pi/2+O(\rho)$, with Jacobian $\rho(1+O(\rho))$. The angular Poincaré constant in the lower energy bound is $4-o(1)$ for the $\rho^{-2}$ mass. For $w=\zeta(\rho)\min(T,\rho^{-\gamma})$ with a fixed outer cutoff, test the equation by $w^2\bar v$. Then
$$
        \int|\nabla(w v)|^2=\int(k^2 w^2+|\nabla w|^2)|v|^2.
$$
The last term costs $\gamma^2$ times the weighted inverse-square mass in the inner tube and a bounded amount on the cutoff annulus. Absorb by the angular bound, shrink the tube for the ordinary mass term, and let $T$ grow. This also bounds the weighted gradient by expanding $\nabla(w v)$. Thus a cutoff of derivative $O(1/\delta)$ removing a $\delta$-tube costs $O(\delta^{2\gamma-1})$ in the stress identity. On open smooth faces the ordinary flux rule holds and the pressure is $L^2$ up to the edges by the Dirichlet estimate in ports.md. This proves the flux formulas, including (A5) and the weighted volume expression of §2. For a contact with the plane in (A5), finiteness of the plane gradient integral follows also by the same exhaustion. The plane term has one sign, and the cutoffs can be taken increasing to one. We need no regularity uniform in $t$ for this justification.

The exterior fields of the joined filled bodies, extended by zero in the filled material, converge strongly in $H^1$ on a fixed enclosing ball to the corresponding solution before the tubes. To see this, impose the same exact outgoing sphere condition. The closed subspaces of $H^1$ with zero extensions through the bodies are contained in the limiting space. Conversely smooth admissible tests vanishing in a neighborhood of the old obstacle are dense by its Lipschitz boundary. Multiply such tests by cutoffs vanishing on the tubes and tending to one in the sense of $H^1$ error on this fixed ball.
 The radial logarithmic cutoff from radius $Ct$ to $\sqrt t$ about a fixed finite smooth arc has energy $O(1/|\log t|)$, using spherical caps at its ends. Products for finitely many paths suffice. This gives strong approximation of tests. Uniform boundedness follows by normalizing any hypothetical unbounded sequence, passing to its homogeneous limit by those tests and using outgoing uniqueness. Strong volume $L^2$ and sphere trace $L^2$ convergence together with coercivity up to these compact terms contradict the unit normalization. The same argument after subtracting strongly approximated limit tests gives strong $H^1$ convergence of the actual solutions. The compact-perturbation estimate is on the fixed enclosing ball, by the DtN calculation of ports.md.

This proves convergence of $B$ by its volume expression. To pass $S$, use a smooth weight equal to one on all altered negative parts and zero near the plane and in the upper half-space, cut off at large radius. Its weighted contribution converges by the volume formula. The remaining unaltered wall patches stay a fixed distance from the changing parts, including their feet. Use finitely many cutoffs there and the same Dirichlet normal estimate applied to the field differences to pass the remaining $L^2$ pressure integrals. This proves convergence of the matrices including the mixed entry by polarization. Small finite $t>0$ therefore gives the three strict tests on a legal connected pair.

Upon rescaling the positions by $k_\varepsilon/k_{\rm phys}$ and rotating $e_z$ to the prescribed direction, $S$ is unchanged and $B,L$ and the height scale by the same length factor. The incident coefficient stays one, and the FF4 amplitude acquires that length factor. The actual geometry has positive asymmetry and a positive-area aperture. All pressure tests above use the true filled exterior. The return obstruction is global even though the additional components were connected in a small-capacity limit.
