Run_id: 20261215T004953Z_f3d98ed373de. Statement: Fix \(k>0,\ d\in S^2\) and measure the full complex far field at the single unit plane \(p(x)=\exp(ikd\cdot x)\) in three dimensions. The nonempty bounded connected open sound-soft materials each have smooth compact connected embedded one-sided complete boundary and connected own exterior. Their true totals satisfy Helmholtz and full Dirichlet data with outgoing corrections in the Sommerfeld sense, normalized by \(e^{ik|x|}/(4\pi |x|)\) in the far field. Assume \(A\) invariant under rotations about a line parallel to \(d\), and \(B\) unrestricted among these materials. Choose an origin on the line. Let \(E\) be the unbounded joint exterior and \(K\) the **closed meridian projection** of \(\mathbb R^3\setminus E\) in the half-plane \(\rho\ge0\), including every hidden common fluid.

**Theorem.** Given any \(R>0\), there is a constant \(c(k,R)>0\) such that if \(\bar A\subset B_R(0)\), \(A\ne B\) and their columns agree, then for every \(y\in K\), every \(0<L\le R\), and every affine line \(\ell\) in the meridian plane,
\[
        \sup_{w\in K\cap \overline B_L^{\,2}(y)}
                    \operatorname{dist}(w,\ell)\ \ge\ c(k,R)L.        \tag{N}
\]
Here \(B_L^{\,2}\) is a planar disk. In particular the closed outer material of any strictly nested distinct matching pair must satisfy (N), uniformly even for off-axis lobes, with \(R\) housing only one original material. The same test concerns the filled union in an exposed crossing. No regularity of a sequence of boundaries, resonance bound, analyticity of either wall, or common-fluid connectivity is assumed. This is a geometric exclusion for actual pairs. It leaves general axial uniqueness open.. Proof:
# Quantitative nonflatness of the whole filled meridian of a genuine axial match

## Statement

Fix \(k>0,\ d\in S^2\) and measure the full complex far field at the single unit plane \(p(x)=\exp(ikd\cdot x)\) in three dimensions. The nonempty bounded connected open sound-soft materials each have smooth compact connected embedded one-sided complete boundary and connected own exterior. Their true totals satisfy Helmholtz and full Dirichlet data with outgoing corrections in the Sommerfeld sense, normalized by \(e^{ik|x|}/(4\pi |x|)\) in the far field. Assume \(A\) invariant under rotations about a line parallel to \(d\), and \(B\) unrestricted among these materials. Choose an origin on the line. Let \(E\) be the unbounded joint exterior and \(K\) the **closed meridian projection** of \(\mathbb R^3\setminus E\) in the half-plane \(\rho\ge0\), including every hidden common fluid.

**Theorem.** Given any \(R>0\), there is a constant \(c(k,R)>0\) such that if \(\bar A\subset B_R(0)\), \(A\ne B\) and their columns agree, then for every \(y\in K\), every \(0<L\le R\), and every affine line \(\ell\) in the meridian plane,
\[
        \sup_{w\in K\cap \overline B_L^{\,2}(y)}
                    \operatorname{dist}(w,\ell)\ \ge\ c(k,R)L.        \tag{N}
\]
Here \(B_L^{\,2}\) is a planar disk. In particular the closed outer material of any strictly nested distinct matching pair must satisfy (N), uniformly even for off-axis lobes, with \(R\) housing only one original material. The same test concerns the filled union in an exposed crossing. No regularity of a sequence of boundaries, resonance bound, analyticity of either wall, or common-fluid connectivity is assumed. This is a geometric exclusion for actual pairs. It leaves general axial uniqueness open.

## Proof

Part II below includes the entire axial annulus argument and estimates used in this proof. References to numbered sections and Arabic-numbered equations refer to Part II. We first prove a second, off-axis obstruction, then combine both. Write \(K\) for the meridian set throughout Part I. In particular off-axis membership of \(E\) is independent of azimuth by Section 1.

### I.1. A collapsing strip away from the axis

Consider rescaled orthonormal meridian windows
\[
       (\rho,z)=p_n+s_n(x e_n+t e_n'),\qquad |x|<2,\quad |t|<2,
\]
where \(p_n=(\rho_n,Z_n)\) stay bounded, \(0<s_n\le s_{\max}\), \(\rho_n\ge 8s_n\), and \(e_n,e'_n\) are orthonormal. Choose \(s_{\max}\) small in terms of \(k,R\), always possible by taking smaller windows. Suppose there are distinct matches as in the statement, with
\[
   K_n\ \text{confined in the window to }\ |x|\le \delta_n\to0,
   \qquad K_n\ \text{crossing from }t=-1\text{ to }1
               \text{ in that strip}.                              \tag{W}
\]
By crossing we mean a continuous path within \(|t|\le1\) and the indicated strip. This persists on all shorter closed height intervals. We show (W) is impossible.

By Section 2 all actual bodies are in one fixed housing. For each \(n\) use \(u_j=a_n\Re U_j\) on the two own fluids with the same multiplier \(a_n>0\) for both. Normalize the largest modulus of this common field on the union of two fixed small closed test disks, one in each open half-window, to one. Take them symmetric in \(x=0\), away from the line. Choose the sign of \(e_n\) so that the right disk attains one. The free disk bound (2) gives local boundedness on **both** open halves even if their physical amplitudes have very different sizes. Write
\[
     D_n(x,t)=\rho/\rho_n,\qquad
     \operatorname{div}(D_n\nabla u_j)+(ks_n)^2 D_n u_j=0.
\]
This follows by the meridian equation in Section 1. Each \(D_n\) is affine and uniformly bounded above and below by positive constants. After extraction these coefficients converge smoothly and \(s_n\) has a limit, possibly zero. The common fields converge smoothly on compacts in each open half by interior estimates. The right limit \(v\) is nonzero.

Use the positive physical multiplier
\[
 h=1+\chi(\rho,z)(\cos(k(z-Z_n))-1),
\]
where \(\chi\) is a smooth rotational cutoff equal to one on all these bounded windows and zero outside a fixed larger housing, multiplied by a smooth cutoff in \(z-Z_n\), one for \(|z-Z_n|\le b\) and zero for \(|z-Z_n|\ge2b\) with \(2kb<\pi/3\). Take \(s_{\max}<b/5\). The spatial housing cutoff can just be a smooth radial cutoff in three dimensions. Thus \(h\ge1/2\), \(|(\Delta_3+k^2)h|\le C\) and \(h=1\) on the distant box cuts. In the window it solves Helmholtz. For \(f_j=u_j/h\) and \(A_n=D_n h^2\) we have
\[
                     \operatorname{div}(A_n\nabla f_j)=0,
                   \qquad 0<c_1\le A_n\le C_1 .                    \tag{F}
\]
We use Section 4's two physical volume estimates with this \(h\). For completeness, on \(\{\sigma u_j-Th>0\}\) the difference \(w=\sigma u_j-Th\) satisfies \(-\Delta_3 w\le k^2\sup w+CT\). Any component reaching \(\sigma f_j\ge2T\) has \(\sup w\ge T/2\), so has uniformly positive rotated volume unless incident to a strictly positive interval on the box cuts. There are uniformly few such intervals as in Section 2. At free axis points fill the strict positivity set. On any sufficiently small fluid face the same comparison for the positive part, absorbing the small volume term, gives \(\sigma f_j\le C M_0\) inside if \(\sigma f_j\le M_0\) on its boundary, \(M_0>0\).

### I.2. Control up to the first exposed wall

The marked arms in this proof begin at a vertical segment in the **scaled** coordinates. Apply the planar construction of Section 5 after the affine change of coordinates, with physical rotated volumes always computed using the actual radius \(\rho\). In addition to the discards there, we may discard the one face meeting a specified connected segment disjoint from the graph. The construction and count do not require the tree to stay inside the local window.

Fix \(q=1/2\). At many fixed distinct heights in \((-1,1)\) take horizontal arms from \(x=q\) to the first point of \(K_n\) to their left. There is such a point by (W). The open arms belong to \(E_n\), and their endpoints lie on at least one actual wall. Only a uniformly bounded number of arm maxima of the common \(|f|\) can tend to infinity after subselection into bounded and diverging cases. To prove this, if there are sufficiently many diverging ones, stop them at their first hits of \(2T_n\) in modulus for a common \(T_n\to\infty\). In the own fluid of label 1, one sign and one component of \(\{\sigma f_1>T_n\}\) contain as many of the selected endpoints as required, by the count after (F). Use the tree and first-contact truncation of Section 5 there. The tree misses the starting vertical segment and also the opposite one at \(x=-q,\ |t|\le1\) by boundedness on both. The arms miss the opposite segment as well. Select a bounded small fluid face, discarding also the one that might meet the opposite segment.

On this face \(g=\sigma f_1/T_n\) is bounded below uniformly by the small volume comparison, since \(g>1\) on the tree, \(g\ge-2\) on the arms and \(g\to0\) uniformly on the starting segment. In the central two thirds of the height interval of the face between its starts, use \(w=(1-g)_+\) in the face, zero outside it in \(-q<x<q\). The arms are horizontal, \(w\) vanishes near the tree and near the opposite segment, and its only possible nonzero boundary data in that strip are on \(x=q\). With the cutoff in Section 5, equation (F) gives
\[
        \int\psi^2 A_n |\nabla w|^2\,dx\,dt \le C                     \tag{G}
\]
by (8), since \(w\) is bounded, the vertical flux on the right is bounded and the heights have a fixed minimum separation. This estimate does not depend on the distance to the center line. For every fixed \(0<l<q\), local bounds in both halves imply that eventually the tree misses \(l\le|x|\le q,\ |t|\le1\). Thus on the middle third \(w(l,t)\ge1/2\) by continuation of face membership from the right, and \(w(-l,t)=0\) by exclusion of the opposite segment. Cauchy–Schwarz across the interval of width \(2l\) gives a lower bound \(c/l\) in (G) for each fixed \(l\) and all sufficiently late indices, impossible. This proves the count.

Take sufficiently many bounded arms ending on the same label's material. Pass to a subsequence with the selected heights fixed. Join their endpoints in the closed material by the tree in Section 5. All points are at positive physical radius. The open arms miss this tree. Keep a small bounded face between two such arms. On the fluid part of this face \(|u_j|\) is bounded for the selected label. On the two arms, the connecting starting interval and the material, this follows from the construction and the zero condition. Inside, compare either sign with the boundary bound plus the Newton potential of \(k^2|u_j|\) on the fluid part and absorb the small volume term. The comparison does not require the face to be entirely fluid. In the presence of a transverse contact on several arms their endpoints are still on the selected smooth own wall, which suffices.

### I.3. The actual right trace

In a fixed shorter height interval strictly between these last two starts, inside \(-q<x<q\), take the component of \(E_n\) restricted to this rectangle that contains \(\delta_n<x<q\). It lies entirely to the right of \(x=-\delta_n\) in the weak sense, by the top-to-bottom crossing of \(K_n\) in the shorter rectangle and planar separation. It lies in the chosen face, since it is incident to the starting vertical interval from the left and cannot cross the material tree, the arms or the starting segment in this rectangle. Thus the scaled common real field is uniformly bounded on it. At each internal boundary point it vanishes continuously by the traces from \(E_n\).

Extend just this restriction by zero elsewhere in the rectangle. Locally it belongs to \(H^1\), and compact cutoffs of it may be used as zero-boundary tests in the component. Indeed truncate at small absolute values, then approximate in the interior; the individual field has bounded gradient locally up to its own smooth wall, and gradients vanish almost everywhere on a zero set. The equation with coefficient \(D_n\) and a compact cutoff squared times the field gives a uniform local \(H^1\) bound by Caccioppoli, using the uniform sup bound. The weak limit is zero on the left and equals \(v\) on the right. In particular \(v\) has zero trace on a straight open interval at \(x=0\).

By smooth local Dirichlet regularity on this straight side the right solution is smooth up to it. Its normal derivative cannot vanish identically there. Otherwise zero extension would solve the limiting uniformly elliptic equation across the side, contradicting continuation and the nonzero right limit. The limiting coefficient is positive affine, so ordinary analytic interior regularity suffices for this continuation. Shrink to a closed interval of positive length and reverse the real sign if necessary to have \(\partial_x v>0\) throughout the interval on \(x=0\). Passing to a diagonal subsequence using the convergent smooth multipliers and the smooth convergence on every fixed positive line, we obtain \(q_n\downarrow0,\ q_n>\delta_n\) with
\[
                   |f|\le1/2,\qquad
                    0<c_2\le A_n\partial_x f\le C_2
                       \quad\text{on } x=q_n.                       \tag{B}
\]

### I.4. Two true continuations in the strip

There is a necessary normalization before using the flows. Denote by \(O_n\) the right-hand component used in I.3 in the fixed shorter rectangle. Our closed interval in (B) lies strictly inside that rectangle's height interval. On \(O_n\) the face bound and \(h\ge1/2\) give \(|f|\le C_0\) with \(C_0\) independent of \(n\). Multiply **both** real test fields by the same fixed positive constant at most \(1/(2+2C_0)\), and keep the notation \(u_j,f_j,f\). Then \(|f|<1/2\) everywhere in \(O_n\) and (B) still holds with a possibly smaller strictly positive lower flux bound. This rescaling only affects a real test of the given totals. The counts and face estimates following (F) are independent of that multiplier.

Use the two gradient flows of Section 7, separately for the two labels, in \(-q_n<x<q_n\) over this last interval. The Jacobian and the null endpoint arguments there apply verbatim to (F) and (B) with \(x\) in place of \(r\). In (11) the integral of \(1/A_n\) is now \(O(q_n)\). Thus almost all starts in an inner interval give short paths with no exit at horizontal ends and with no exceptional critical or simultaneous contact. Here and below “almost all” for the shortness assertion means outside sets of measure tending to zero. Before a first departure from \(E_n\) the two paths agree. A path to \(x=-q_n\) must leave \(E_n\) by (W). Crucially the target \(-3\) also **cannot** be reached before departure. The start belongs to \(O_n\) since \(q_n>\delta_n\). While the path stays in \(E_n\) within the flow rectangle, it stays in the same \(O_n\) by connectedness, since the flow rectangle is contained in the rectangle defining \(O_n\). Its absolute value there is less than \(1/2\). The first departure has value zero. Thus every terminal point at \(-3\) used below lies strictly after a departure. At a first departure one of the two paths continues in its own fluid through zero to strictly negative values. It cannot return to \(E_n\) since that requires passing again through zero. Hence it cannot exit at \(x=-q_n\), a line wholly in \(E_n\). This replaces the axial endpoint condition in Section 7. At least one label reaches \(-3\) as before.

Select many separated starts with a common label and the same component of \(\{-f_j>1\}\), using the uniform component count. This component is disjoint from \(E_n\) because it contains a point reached after departure and the own field vanishes on \(\partial E_n\) in its own open fluid. The tree thus misses both vertical segments. The short retained arms miss the opposite segment as well. Discard the face that might contain it, and keep a bounded small fluid face. With \(g=-f_j\), the lower bound on the face and the energy estimate (G) follow just as above with \(q=q_n\). The arms now move \(o(1)\) in height and the central cutoff stays clear of them. The right trace of \(w=(1-g)_+\) is at least \(1/2\), its left trace is zero. The energy lower bound is now \(c/q_n\), a contradiction. This excludes (W).

### I.5. From a line approximation to one of the two obstructions

Suppose (N) fails. There are \(y_n\in K_n\), \(0<L_n\le R\), and lines with the ratios in (N) tending to zero. We can make each line pass through \(y_n\), at most doubling its error. In coordinates translated by \(y_n\) and divided by \(L_n\), the portion of \(K_n\) in the unit disk then lies within \(o(1)\) of a line through zero. Pass to convergent line directions.

The material union has projected diameter bounded below by a constant \(d_0(k)>0\). Indeed if its meridian diameter is \(d_0'\), it lies in a vertical height interval of length at most \(d_0'\). The same holds for \(K_n\), since the half-spaces above and below are in \(E_n\). A nonempty bounded comparison region \(G_j\setminus\bar E_n\) as in Section 3 carries a nonzero Dirichlet solution at \(k^2\). Its membership in \(H^1_0\) follows by the same small-height truncation as in I.3, now in three dimensions. Testing against itself and applying the one-dimensional Dirichlet Poincaré inequality in height to its zero extension gives \(d_0'\ge\pi/k\).

There are points of the open material union within \(o(L_n)\) of \(y_n\) in the meridian. If needed move from \(y_n\) along a normal to the approximating line pointing into the half-plane (a direction parallel to the axis is allowed). At a distance slightly more than the strip error one is in \(E_n\), so a preceding point belongs to \(\partial E_n\) on an actual wall. Approximate by interior points. By Section 1 the open material union is connected, and its positive-radius meridian is path connected. Thus for a fixed \(\tau>0\) small enough that \(4\tau<1\) and \(4\tau R<\pi/k\), there is a path in the material starting near zero in the translated scaled coordinates and reaching the circle of radius \(\tau\). Stop at its first hit. Orient the line toward that hit and take another subsequence if needed. The tangential projection of the path covers \([\tau/4,3\tau/4]\) in line coordinates. Its distance from the line tends uniformly to zero.

The translated axis is at signed radial coordinate \(-\rho(y_n)/L_n\); take a limit in the extended half-line. If the limit is \(-\infty\), or if some interior point of the indicated limiting segment has positive distance from the limiting axis in the permitted half-plane, take a short fixed subinterval around such a point with clearance. Recenter on the corresponding line and choose orthonormal coordinates tangent and normal to it, with the normal coordinate \(x\). A sufficiently small fixed multiple of \(L_n\) as \(s_n\) places the whole window strictly in the original disk and gives \(\rho_n\ge8s_n,\ s_n\le s_{\max}\). The confined path has a subpath crossing the shorter height interval by first and last hits. The strip error divided by \(s_n\) still tends to zero. This is (W).

Otherwise that whole limiting segment lies on the axis, since it cannot enter the forbidden half-plane. The approximating lines are asymptotically parallel to the axis and \(\rho(y_n)/L_n\to0\). In a cylindrical window centered on the axis at the midpoint height of the approximating segment, with half-height and radius a sufficiently small fixed multiple of \(L_n\), the entire meridian rectangle lies in the original unit disk after scaling. All points of \(K_n\) there have radius \(o(L_n)\) by the line bound, and there are material points in its middle half by the crossing path. This contradicts (1) of Part II. The proof of (N) is complete.

The conclusion is deliberately local in the geometry of the matched pair. For example a filled disk can meet a uniform lower bound on distance from every line at every sufficiently small scale. No implication that all distinct pairs would have a flat window has been assumed.


---

## Part II. Supporting theorem with complete proof

### A scale-independent exclusion for actual double walls under one axial plane wave

### Statement of the annulus theorem

In three dimensions fix any \(k>0\), unit \(d\), and the single incident wave \(p(x)=\exp(ikd\cdot x)\) of coefficient one. Each obstacle is a nonempty bounded connected open material with compact connected smooth embedded one-sided full boundary and connected own exterior. In that exterior its total \(U=p+s\) solves \((\Delta+k^2)U=0\), vanishes on the entire boundary and has Sommerfeld outgoing correction \(s(r\omega)=e^{ikr}F(\omega)/(4\pi r)+O(r^{-2})\). Let \(A\) be invariant under all rotations about a line parallel to \(d\), and \(B\) any such legal obstacle, without a symmetry requirement. Write \((\rho,z)\) for meridian radius and height along this axis. Take the origin on the axis. Let \(E\) be the unbounded joint exterior, \(K=\mathbb R^3\setminus E\). Include all hidden common fluid in \(K\).

**Theorem.** For every \(R>0\) there is a number \(\eta=\eta(k,R)\in(0,1/4)\) with the following property. Suppose \(\bar A\subset B_R(0)\) and the two full complex far fields for this experiment agree. Then \(B\) has the same rotation symmetry. If \(A\ne B\), for every \(z_0\in\mathbb R\) and \(0<L\le R\),
\[
 \{\eta L<\rho<L,\ |z-z_0|<L\}\subset E
 \quad\Longrightarrow\quad
 \{0\le\rho<L,\ |z-z_0|\le L/2\}\subset E.                 \tag{1}
\]
All azimuths are included. There is no bound assumed on either true field near either wall. The assertion is uniform even as \(L\to0\), at arbitrary size parameter \(kR\). There is no hypothesis on accessibility of a limiting fluid, convergence or normalization of the unscaled fields, or existence of a limiting trace at the axis.

Thus an exposed axial projection of the filled pair into a cylindrical window with a sufficiently thin core and a completely clear surrounding annulus rules out a distinct match. In strict nesting \(K\) is just the closed outer material. In particular an outer body with such a projection has no strictly inner rival. The same exclusion applies to exposed crossings, using the actual \(K\) of the pair. The theorem does not assert uniqueness for all axial bodies.

### Proof of the annulus theorem

We give the dependency arguments here. Identifiers refer to the manuscripts in ddd99-debug/single-far-field-root at c6c6416a2a35d112d3bf56412c0e37d8910d69b1. We adapt the contact argument of R27, the true exterior and planar estimates of R2467 and the two separate gradient flows of R2470. The main additional steps are homogeneous doubling even in a trapped limit, a short line potential with a small global residual, a bound on radial segments up to the first material, and a local energy estimate on faces. They remove the free-side hypothesis in R2470 and permit shrinking windows.

### 1. Physical entrance

Translate and rotate coordinates so \(p=e^{ikz}\), removing a common constant phase if necessary, which is restored in the physical fields. Rellich uniqueness and continuation give equality on \(E\). The generator of rotations kills \(U_A\) by forward uniqueness. It commutes with Helmholtz, hence kills \(U_B\) in the whole connected exterior of \(B\) by continuation from \(E\). At the wall this means tangency wherever the normal derivative is nonzero. These points are dense by zero extension across a zero Cauchy patch and unique continuation, since the field cannot vanish near infinity. The full wall is invariant under the flow of the tangent field, hence so is its bounded material side. This uses no orbit of new incident directions. A real quadrature of a total is nontrivial for every nonzero phase multiplier by the plane at infinity. It satisfies
\[
 u_{\rho\rho}+\rho^{-1}u_\rho+u_{zz}+k^2u=0
\]
off the axis and is smooth in the three Cartesian variables at every free axis point.

Here are details ensuring that every simultaneous exposed contact of distinct bodies is transverse. Each real quadrature has finite order on its own smooth wall. In boundary normal coordinates reflect oddly across the zero trace, and reflect the block diagonal divergence coefficients and the bounded potential evenly. The reflected function is a weak solution by cancellation of conormal terms. The leading matrix is symmetric uniformly elliptic and Lipschitz locally. We use the classical strong unique continuation theorem in the form of [Armstrong and Silvestre, Proposition 2.1](https://intlpress.com/site/pub/files/_fulltext/journals/mrl/2011/0018/0005/MRL-2011-0018-0005-a009.pdf#page=3). A weak local \(H^1\) solution of a divergence equation with such a matrix and bounded first and zeroth order terms on a connected open set, vanishing to infinite order at an interior point, is identically zero. Flat smooth boundary jets would give precisely that infinite order after reflection. This contradicts continuation in the own exterior.

At a tangent contact take Cartesian coordinates \(y,w\) with one fluid above \(w=a(y)\), the other graph \(w=b(y)\), both functions vanishing to second order or higher. If on an open set accumulating at zero \(b>a\) and the first total vanishes at \(w=b(y)\), then for the real part of the first total the function
\[
 \int_0^1 u_w(y,a(y)+t(b(y)-a(y)))\,dt
\]
vanishes there. Use a smooth extension just for Taylor expansion. Its jets at zero must vanish by continuity. But if the leading field term is \(P_m\), the degree \(m-1\) term in this integral is \(\partial_w P_m(y,0)\). The nonzero harmonic homogeneous \(P_m\) vanishes on the tangent plane and cannot also have zero normal derivative there, by polynomial Cauchy uniqueness. With like normals the local common exterior above both graphs is connected and lies in \(E\) at an exposed contact. Thus any strict ordering accumulating there gives the contradiction, exchanging labels as needed. With opposite normals the projection of local \(E\) gives the offending open set since each incident open vertical fiber between the graphs belongs to \(E\). Like-normal exposed contacts therefore have local coincidence with common fluid side in \(E\). The set of such contacts is open and closed in each complete wall by continuity of the normals and this same local conclusion. Nonempty coincidence forces equality of both walls and materials.

Transverse exposed contacts form a compact smooth one-manifold for distinct bodies. In a transverse chart the entire common exterior quadrant is connected and incident to \(E\). Thus the exposed set is open locally in the intersection, and it is closed by the preceding exclusion. By rotation these contacts are finitely many off-axis circles, since at the axis smooth invariant walls have horizontal tangent plane. In particular the exceptional meridian points are finite. No condition is imposed at hidden intersections.

The closures must meet. Otherwise the joint exterior is connected by detouring around each solid in a disjoint connected outer collar (use paths transverse to the smooth walls). The two fields would glue on their open cover of space, giving an entire outgoing correction, necessarily zero, contrary to the traces. If there is no exposed intersection, each wall meeting \(\partial E\) is entirely exposed. Indeed that portion is closed and relatively open by a free chart off the other closed solid. At least one wall is exposed. Its own connected exterior then contains \(E\) with no further relative boundary unless the other wall is exposed too. In the latter case the whole walls are disjoint and each avoids the other closed material. Connectedness of each material, with its collar near the wall, would make the closures disjoint. Hence just one is exposed, \(E\) equals its own exterior, and the other closure lies strictly inside. If there are exposed intersections, a transverse quadrant gives actual material overlap. In both cases the material union is connected and open.

### 2. Uniform estimates and homogeneous doubling

The appendix proves the two estimates from R2467 needed below. In particular on the far end \(|s|+|\partial_zs|+|\partial_z^2s|\le C/|x|\) uniformly for housed axial obstacles at the given \(k\). A rival is housed uniformly too. At a point of maximal radius on a rival beyond a sufficiently large sphere the outward ray lies in \(E\), so the reference total, of modulus at least \(1/2\) there, could not vanish at that point. From now on both solids and \(K\) lie in a common fixed ball.

Choose a large fixed meridian box \(0<\rho<P,\ z_-<z<z_+\) containing this ball with ample margin, with \(\cos(kz_\pm)=1\). On the horizontal ends \(\Re U_j>0\). On the outer vertical segment the number of strict sign intervals for
\[
                    \sigma\Re U_j-c,\qquad \sigma=\pm1
\]
is bounded uniformly for every real constant \(c\). Indeed the cosine with an arbitrarily small fixed \(C^2\) perturbation has on a fixed finite partition either first or second derivative separated from zero, so Rolle's theorem applies. For either sign and \(c\ge0\) on the horizontal ends we only need the following convention. For superlevels of \(-\Re U_j\) use the stated ends, and for superlevels of \(+\Re U_j\) use ends with \(\cos(kz_\pm)=-1\) instead. For unshifted sign counts the original ends suffice. All boxes fit in a fixed larger one. Each sign interval on a cut can be incident to only one component having nonzero contact there.

For \(u=a\Re U_j\), \(a>0\) arbitrary, there is a uniform constant for every free meridian disk of radius \(b\) with closure in the fixed interior region of the box,
\[
             \sup_{D_{b/2}}|u|\le C\sup_{D_{b/4}}|u|.             \tag{2}
\]
We only need disks away from the axis. Unlike the inhomogeneous estimate of R2467 there is no term for the distant field. If the ratio diverges, let \(M(r)\) be the maximum modulus on concentric circles and maximize \(M(r)(b-r)^l\), \(0\le r\le b\), with \(l\to\infty\) so slowly that comparison with the half disk forces \(r_*>b/4\). With \(h_*=(b-r_*)/l\) this gives (A1) in the appendix with \(\epsilon=-1\). Every fixed multiple of \(h_*\) is available near the maximum, and \(h_*/r_*\to0\). By the appendix there are arbitrarily many alternating attachments to a slightly smaller circle. For their sign components outside that circle in the box, those meeting a strict sign interval at a box cut have uniformly bounded number by the preceding paragraph, regardless of \(a\). On all others the box boundary values are zero at contacts, so (A3) and the volume bound in the appendix give a uniform count independent of the sample fraction. The planar noninterlacing argument there is a contradiction. This proves (2).

### 3. Reduction to a crossing and choice of normalization

Suppose (1) fails for a sequence \(\eta_n\downarrow0\) and distinct matching pairs. In the central half of the height range there is a point of \(K_n\) at radius \(\le\eta_n L_n\). Moving out at that height to the last point of \(K_n\) before the clear annulus gives a point on \(\partial E_n\), hence on at least one wall. There is an open material point at positive radius \(\le\eta_n L_n\) with height within \(0.55 L_n\) of the center.

The material union cannot be confined to \(\rho\le\eta_n L_n,\ |z-z_{0,n}|\le 0.9 L_n\) for infinitely many indices. Otherwise \(K_n\) is in the same closed cylinder by connectedness of its outside. For distinct solids one of the open sets \(G_j\setminus\bar E_n\) is nonempty, where \(G_j\) denotes the own exterior. Indeed one material has a point outside the other closure by one-sidedness. The real part of that other body's total is nontrivial on this bounded open set by continuation and vanishes continuously on its boundary, by the own trace or agreement from \(E_n\). Comparison on a sign component with the Newton potential of \(k^2\) times its supremum times the component indicator gives a fixed positive lower volume as in the appendix. The proposed cylinder volume tends to zero.

Connect the initial material point in the open union to a point outside that smaller cylinder by a path missing the axis, possible by small polygonal perturbation. Before reaching either end it cannot exit radially through the free annulus. It therefore crosses one of the height intervals with offsets \([0.6,0.8] L_n\) or \([-0.8,-0.6] L_n\) while \(0<\rho\le\eta_n L_n\). Take the subpath between the appropriate last and first hits. By subdivision and recentering we obtain windows with center height \(Z_n\), scale \(s_n=\tau L_n\) for some fixed sufficiently small \(\tau>0\), and coordinates
\[
        r=\rho/s_n,\qquad t=(z-Z_n)/s_n .
\]
The centers are uniformly bounded. We can take \(s_n\le s_{\max}\) as small as needed in terms of \(k,R\), with
\[
  e_n<r<2,\quad |t|<2\quad\text{in } E_n,\qquad e_n=\eta_n/\tau\to0,       \tag{3}
\]
and a continuous crossing in \(K_n\) between \(t=-1\) and \(1\) in \(0<r\le e_n\). Crossings persist on any shorter closed subinterval. Enlarge the box margins in Section 2 beforehand to contain all these windows.

Pass to \(s_n\to s_*\ge0\). Multiply the real part of both actual totals by the same \(a_n>0\) so the maximum absolute value on one fixed closed meridian disk compactly contained in \(0<r<2,\ |t|<2\) is one for the common field. Normalization is possible by unique continuation. Write \(u_j=a_n\Re U_j\), with common value \(u\) in \(E_n\), suppressing \(n\). This is solely a real test on the given experiment. By (2) in a finite chain of free disks on each compact set, the rescaled common fields are locally bounded on this punctured cylinder. One can start with any sufficiently small disk interior to the normalization disk, then step by less than a quarter of each available radius. Interior estimates for the rotationally invariant three-dimensional equation with wave number \(ks_n\) give, by diagonal extraction, a smooth local limit \(v\) on the punctured cylinder, nonzero by normalization, with wave number \(ks_*\), possibly zero. Nothing so far allows continuation to the axis.

### 4. A short line potential

In physical variables put \({\cal L}=\Delta_3+k^2\). Choose a smooth cutoff \(0\le\chi\le1\) of distance, equal to one up to \(b\), zero beyond \(2b\), where \(2kb<\pi/3\). Let \(H(x)\) be smooth about the center \((0,0,Z_n)\), equal to \(\cos(k(z-Z_n))\) within distance \(b\) and one outside \(2b\), using a smooth convex interpolation. With \(s=s_n,\ Z=Z_n\) use
\[
 h(x)=s H(x)+\tfrac12\int_{Z-3s}^{Z+3s}
          \chi(|x-y_\zeta|)\frac{\cos(k|x-y_\zeta|)}{|x-y_\zeta|}\,d\zeta,
 \qquad y_\zeta=(0,0,\zeta).
\]
Take \(s_{\max}<b/10\). Off the closed axial segment \(h\ge c s\), \(|{\cal L}h|\le C s\); in the window (3) and all the way to the punctured axis there, \({\cal L}h=0\). The singularity is logarithmic and \(h\to+\infty\) on approach to any point of the closed segment, including the endpoints by a one-sided integral. Outside a fixed compact set \(h=s\). On every fixed housing
\[
             \int h\,dx\le C s,                                        \tag{4}
\]
by integrating the locally integrable kernel first. In scaled variables, writing \(h_n(r,t)\) for the same function,
\[
 h_n=\log(1/r)+O(1),\qquad r\partial_r h_n\longrightarrow-1
             \quad(r\downarrow0)
\]
uniformly for \(|t|\le 3/2\) and all \(n\). Indeed the singular integral with cosine replaced by one is half the sum of \(\operatorname{arsinh}((3\pm t)/r)\). The difference kernel in scaled distance \(d'\) is \(O((ks)^2 d')\) with bounded first derivative. The potentials converge smoothly off the axis in this window as \(s\to s_*\), with the same logarithm in the limit. In particular for \(A_n=r h_n^2\) and \(0<q<1/2\),
\[
 \sup_{|t|\le 3/2}\int_0^q A_n^{-1}\,dr\le C/\log(1/q),\qquad
 \sup_{|t|\le 3/2}\int_0^q A_n\,dr\le C q^2(1+\log^2 q).                \tag{5}
\]
For either label set \(f_j=u_j/h\) in its own fluid and \(f=u/h\) in the common end. In scaled coordinates in the narrow window
\[
                    \operatorname{div}(A_n\nabla f_j)=0.              \tag{6}
\]
Here divergence, gradient and area are planar. Each individual \(f_j\) vanishes continuously on its own wall and tends to zero on the axis of this window by smooth boundedness for that individual experiment.

The following two estimates are in physical space.

* For any \(T>0\), either label and either sign \(\sigma\), the number of components of \(\{\sigma f_j>T\}\) in its positive-radius meridian fluid cut by the box of Section 2, which contain a point with \(\sigma f_j\ge2T\), is bounded independently of \(n,a_n,T\). Use the indicated choice of ends for that sign, with \(h=s\) on the cuts. Components incident to a positive cut interval of \(\sigma u_j-Th\) are counted there. Otherwise on the solid of rotation of the component \(w=\sigma u_j-Th\) is positive with zero boundary values, filling regular free axis points with positive values. The singular segment is avoided for each individual problem. If \(M=\sup w\), then \(M\ge cTs\) and
\[
    -\Delta_3 w=k^2w+T{\cal L}h\le k^2M+CTs.
\]
Newton comparison gives \(M\le C'(k^2 M+CTs)\mathrm{vol}^{2/3}\), a uniform lower volume. Filling axis points makes sense because a strictly positive neighborhood there is connected in the open meridian.
* Let \(D\) be any bounded meridian face with compact closure in the positive-radius own fluid and sufficiently small volume \(V\) of its solid of rotation. If \(\sigma f_j\le M_0\) on its boundary with \(M_0>0\), then \(\sigma f_j\le C M_0\) throughout it. Indeed apply the same comparison to the positive part of \(\sigma u_j-M_0h\) to obtain
\[
 \sup(\sigma u_j-M_0 h)_+
 \le C V^{2/3}(k^2\sup(\sigma u_j-M_0 h)_++C M_0s).
\]
Absorb the first term and divide by \(h\ge c s\). No estimate of the other sign is required.

### 5. Planar faces and a local energy bound

We spell out a planar device used three times. From ordered points on a vertical segment in a fixed box draw disjoint simple arms going left into the open half-plane of positive radius. They meet the segment only at their starts. Suppose their other ends are joined by an embedded finite tree disjoint from the segment and the arm interiors. Trim all unnecessary branches. In applications to an open component one may first join the endpoints by a polygonal tree in it. Truncate each arm at its first contact with this compact tree, subdivide there and trim. The arms then attach at distinct points, even if some original endpoints have been lost. A tree in a closed smooth material can also be made by taking short disjoint inward segments and joining their inner ends in its open connected positive-radius section, then extracting a finite tree. This section is connected by paths avoiding the axis.

For consecutive retained starts the two arms, intervening vertical interval and tree path give a Jordan curve. The sides adjacent to their intervals from the left are pairwise disjoint on the sphere. In fact all other starts are on the opposite side of each curve by a detour just to the right of the segment. A remaining branch of the tree with arms cannot enter the selected side since it would have to end at a further start or form a cycle. The selected sides are faces of the graph and distinct intervals have their left neighborhoods on opposite sides of the first curve. Discard at most one unbounded side. The others lie in the box and at positive radius since the graph is compact there. In applications with the whole graph in an own fluid, the projection of the closed own material is connected and misses the graph, so it can meet at most one selected face. Discard that face. By starting with enough arms we get a remaining face of arbitrarily small fixed upper volume of rotation, since the total available physical volume is bounded. Its closure then lies in the own fluid. When the tree is in the material we instead allow material inside a face, and use the zero wall value.

Here is the estimate on a small fluid face used below. In scaled variables let the vertical starts lie at \(r=q\le1/2\), \(|t|<1\), with the two selected starts separated by at least a fixed \(\delta>0\). Suppose both selected arms stay within \(o(1)\) in height of their respective starts (or are horizontal). Let \(g=\pm f_j/T\), \(T>0\), satisfy
\[
 |g|\le 1/2,\quad |A_n\partial_r g|\le C\quad\text{on the vertical interval},\qquad
 g>1\quad\text{on the tree},\qquad g\ge-C\quad\text{on both arms}.   \tag{7}
\]
Constants can be uniform along a subsequence. The second face estimate gives \(g\ge-C'\) throughout. In the central portion of the interval, take the part of the face immediately left of the segment up to radius zero, meaning its intersection with \(0<r<q\) and those central heights. Set \(w=(1-g)_+\) on this intersection and zero elsewhere in that strip. Its only internal face boundary there is tree where \(w\) vanishes. For each individual index the face stays off the axis. With a height cutoff \(\psi\) supported in the middle two thirds and one in the middle third, \(|\psi'|\le C/\delta\), integration of (6) against \(\psi^2 w\) gives
\[
 \int \psi^2 A_n|\nabla w|^2\,dr\,dt
 \ \le\ 2\int_{r=q}\psi^2 w |A_n\partial_r g|\,dt+
         4\int A_n w^2|\psi'|^2\,dr\,dt\le C_\delta .              \tag{8}
\]
The test is supported away from the arms and vanishes near the tree, so the vertical line is the only boundary term. This also follows by the Sobolev chain rule and exhaustion. The last estimate uses (5) and the lower bound for \(g\). On every middle-third ray \(w(q,t)\ge1/2\). Consequently \(q\to0\) is impossible by radial Cauchy–Schwarz from zero and (5). Even for fixed \(q\), it is impossible that for each fixed sufficiently small \(0<l<q\) one eventually has \(w(l,t)\ge1/2\) on all those rays. Indeed (8) would be bounded below by a fixed positive multiple of \(\delta\log(1/l)\), by integrating from zero to \(l\). This local estimate does not require control along a return arc of a level in the remote parts of the face.

### 6. Regularity across a subinterval is forced

We work with just the first obstacle. For each of a large fixed finite number of distinct heights \(t_i\in(-1,1)\), use the horizontal arm from \(q=1/2\) to the left up to the first closed own material, or up to the axis if it comes first. All but the endpoint lie in the own fluid. The maximum of \(|f_1|\) on each arm is finite for each index. After subselection, for each marked height these maxima are either bounded or tend to infinity.

Only a uniformly bounded number can tend to infinity, independently of how many heights were marked. Otherwise choose \(T_n\to\infty\) so that on each of the diverging arms \(|f_1|\) reaches \(2T_n\). Truncate at the first such point. At the outer line the field and scaled first derivatives are bounded by local convergence in (3). By Section 4, for a sufficiently large group we have as many of these truncated arms as needed terminating with the same sign in one component of \(\{\sigma f_1>T_n\}\). Apply the tree construction there, retruncating as in Section 5, and choose a small fluid face. The constants deciding the required number of arms are independent of their separations. The minimum separation for the finite set chosen is positive.

Take \(g=\sigma f_1/T_n\). On the arms \(|g|\le2\), on the tree \(g>1\), and the outer data satisfy (7). At every fixed \(0<l<1/2\), the entire central slab \(l\le r\le1/2\) between the arms is eventually free and \(g\to0\) uniformly there by (3) and local convergence. It cannot meet the tree and is on the selected face side (away from the arms). Thus the fixed-\(q\) contradiction following (8) applies. This proves the asserted uniform count.

Start therefore with enough fixed heights to leave as many bounded arms as needed. On these \(|u_1|\le C h\) all along the arm with one constant after subselection. Either two reach the axis, or as many as needed end at positive radius on the closed material, passing to a subsequence to fix types. In the first case take the rectangle between the two arms and the axis, using the full rotated cylinder in space. In the second case use the material tree of Section 5 to select a bounded face between two consecutive starts with small physical volume. The arms are retained to first contact with the material. There is no need to remove material from the face except when solving in its fluid part. For the cylinder case its volume is small by taking \(s_{\max}\) small at the outset. The selected indices can be fixed by subselection. In either case the open strip
\[
              e_n<r<1/2,\qquad t_i<t<t_j
\]
is in the selected region, since the material tree cannot meet the strip and the strip is on the left side of the chosen vertical interval.

We need a better comparison here than \(O(h)\). Let \(x_i,x_j\) be the two physical axis points at the heights of these arms. On the rotated region's fluid boundary,
\[
      |u_1(x)|\le C\Psi(x),\qquad
      \Psi(x)=1+s/|x-x_i|+s/|x-x_j|.                              \tag{9}
\]
Indeed the logarithm along either arm is bounded by \(C(1+1/r)\), the outer segment is bounded and material traces are zero. In the full cylinder any interior free axis is filled and has no boundary condition. Both poles of \(\Psi\) are outside the open region or on its boundary. For the face case this follows from positive radius of its compact closure. For the fluid portion \(\Omega\) of volume at most \(V\), set \(M=\sup_\Omega|u_1|/\Psi\), finite for each index. Comparing both signs with the harmonic majorant in (9) plus the Newton potential of \(k^2|u_1|{\bf1}_\Omega\) gives
\[
 M\le C+C'k^2 M(V^{2/3}+s V^{1/3}).
\]
In fact \(\int_\Omega |x-y|^{-2}\,dy\le C V^{1/3}\) by splitting at radius \(V^{1/3}\), hence the mixed product of two inverse distances is controlled by Cauchy–Schwarz. Boundary poles can be excised and the radii taken to zero for each individual problem. Choose the fixed volume threshold to absorb the last term, possible since \(s\le s_{\max}\). Thus (9) holds inside with a uniform enlarged constant.

It follows that \(v\) is bounded in a punctured cylinder over a shorter open interval strictly between the two heights. It extends as a regular solution across the axis there. For detail, use a radial cutoff zero for \(r<\epsilon^2\), one for \(r>\epsilon\), linear in \(\log r\) between. Its gradient has squared three-dimensional integral \(O(1/|\log\epsilon|)\) on a bounded window. The local Caccioppoli inequality with this cutoff and a fixed compact cutoff gives locally finite gradient energy by boundedness. Testing the distributional first derivatives and the equation through the cutoff now removes the axis by Cauchy–Schwarz. Interior elliptic regularity yields the asserted smooth analytic solution. It is nontrivial there by connectedness of the original punctured cylinder and continuation. The axial trace cannot vanish identically on an interval. The even radial Taylor expansion of a smooth analytic rotational solution has coefficients satisfying
\[
                4(m+1)^2 v_{m+1}=-(\partial_t^2+(ks_*)^2)v_m .
\]
Identically zero \(v_0\) would kill all coefficients. We have thus proved the requisite axial regularity on a subinterval without assuming it.

### 7. The physical two-wall contradiction

Shrink to a fixed closed interval \(I\subset(-1,1)\) of positive length on which, reversing the common real sign if necessary, \(v(0,t)>0\). For fixed small \(q>0\) the scaled common functions and derivatives converge on that line. In the limit, as \(q\downarrow0\),
\[
       f(q,t)\to0,\qquad
       q(h_n\partial_r u-u\partial_r h_n)\ \longrightarrow\ v(0,t)
\]
in the iterated sense (first take the subsequential limit in \(n\), then \(q\downarrow0\)). This is uniform on \(I\) by Section 4 and regularity just proved. A diagonal subsequence gives \(q_n\downarrow0,\ e_n<q_n\) with
\[
           |f|\le 1/2,\qquad 0<c\le \lambda=A_n\partial_r f\le C       \tag{10}
\]
on \(r=q_n,\ t\in I\). The crossing in (3) persists inside \(0<r<q_n\) across \(I\).

We detail the two physical flows since an incorrect identification in a hidden fluid would change the problem. For each label separately, starting at \(y=(q_n,t)\), follow
\[
 \dot X=-\nabla f_j/|\nabla f_j|^2,\qquad f_j(X(\xi))=f(y)-\xi
\]
in its own open fluid inside \(Q_n=(0,q_n)\times\operatorname{int} I\). Stop at \(-3\), a critical point, the axis, an own wall or exit from the rectangle. By (10) entry is strict and return through the open right segment impossible. Up to stopping, trajectories of one label do not meet, by uniqueness and that entry condition. The flow map from \((t,\xi)\) has absolute Jacobian \(\lambda(y)/(A_n(X)|\nabla f_j(X)|^2)\), since (6) means the vector field preserves the area weight \(A_n|\nabla f_j|^2\) and the initial transverse factor is \(\partial_r f_j/|\nabla f_j|^2\). Cauchy–Schwarz in time (at most four units) and change of variables imply for scaled lengths
\[
              \int_I \lambda(y)\ell_j(t)^2\,dt
                  \le 4\iint_{Q_n}A_n^{-1}\,dr\,dt=o(1).            \tag{11}
\]
One may exhaust the open domain of smooth flow before stopping. Almost every path has finite length and therefore an endpoint, with continuation possible unless a stopping event occurs.

The set of entering parameters ending at an interior critical point is null. On small disks (6) gives a local stream function with gradient the quarter-turn of \(A_n\nabla f_j\), constant on these trajectories. Its critical values have measure zero by Sard. In a smooth flow chart at fixed time the derivative of that stream value in \(t\) has modulus \(\lambda(y)>0\) by the Jacobian. Use countably many disks and rational times on final portions to conclude. The same argument for a single value excludes termination at any prescribed interior point or prescribed smooth own wall point of positive radius. In the latter case integrate the stream form in a small flattened one-sided chart with continuous extension to the point. In particular discard the finitely many simultaneous exposed contacts for either label. These null sets can depend on \(n\).

On a fixed smaller interval, outside sets of length tending to zero, both lengths are uniformly \(o(1)\) by (10)–(11). Thus no horizontal end is reached. For every remaining start at least one label reaches \(-3\). Indeed the flows agree while in \(E_n\). A path going to the axis while staying in \(E_n\) up to the endpoint is impossible since a left-right crossing meets the given bottom-top crossing in \(K_n\) by planar separation. This holds for continuous crossings as well, by compact disjoint approximation by polygonal crossings if they missed. Any first departure before the target takes place on \(\partial E_n\), where the common trace is zero. Outside the discarded cases exactly one wall is present and the other label is in its open fluid. That trajectory continues past zero, after which its strictly negative value forbids an own wall or an axis endpoint. If no such departure occurs before the target, both flows reach the target. This is the step using a second genuine physical wall.

Select a sufficiently large but fixed number of mutually separated small height intervals in the smaller interval. In each choose a start satisfying the conclusions above. At \(-3\) we have, by Section 4 with \(T=1\), only a bounded number of components of \(\{-f_j>1\}\) available for the two labels together. The common sign reversal if used is handled by choosing the corresponding box ends. We get as many starts as required with one label and one component by pigeonholing. Join their endpoints by a tree in that component and truncate as in Section 5. The tree misses the selected vertical segment by (10). The arms are simple, disjoint, entirely in this label's own fluid and stay within \(o(1)\) of the respective starting heights. Keep a small bounded face free of that label's material.

For \(g=-f_j\) on this face all conditions of (7) hold by monotone descent along the arms and (10). Their initial separations have a fixed positive lower bound. But now \(q=q_n\to0\), contradicting (8). This proves (1).

Throughout the proof the only measured input was the prescribed coefficient-one plane. The real scaling estimates apply to its actual totals, without varying the incident data or requiring a continuation across an own wall. The argument excludes a stated class of actual pairs. For a general pair no such gap in the meridian projection of \(K\) has been proved.

### Appendix. Uniform far end and the local fast-change argument

The following proof is carried from R2470, Appendix, based on R2467, with a small-o typo corrected. It uses only the single housed rotational obstacle. The symbols in this appendix are local. In Section 2 the final planar count for the reverse application is modified as explained there.

#### Large nodal regions and planar order

Use meridian coordinates \((\rho,z)\), \(\rho\ge0\). A real amplitude \(f\) of fixed integer order \(m\) means that \(f(\rho,z)e^{im\phi}\) solves Helmholtz, is smooth across the free axis, and has zero trace on all material walls. Put \(f=0\) on the material. Off the axis in the fluid,
\[
            (\Delta_3+k^2)f=m^2\rho^{-2} f
\]
where \(f\) alone is interpreted as a rotationally invariant function. It vanishes at free axis points if \(m\ne0\). The same equation holds for its negative.

In a fixed bounded meridian region cut out by circles and the axis, take a connected component of \(\{\sigma f>0\}\), \(\sigma=\pm1\), in the region with \(\rho>0\). Suppose on all the artificial cuts bounding it \(\sigma f\le b\), \(b\ge0\), and its supremum \(M\) is positive and at least \(2b\). Its solid of rotation has volume at least \(c k^{-3}>0\), with \(c\) absolute. Indeed on that solid where \(\sigma f>b\), the function \(\sigma f-b\) has zero boundary values and \(-\Delta_3(\sigma f-b)\le k^2 M\). The free axis points with strict inequality \(\sigma f>b\) in the interior of the cuts are filled in when \(m=0\), since a positive neighborhood on the open meridian is connected there. Comparing with the Newton potential of \(k^2 M\) times the indicator of the solid gives \(M-b\le C k^2 M\,\mathrm{vol}^{2/3}\), by splitting the integral at radius \(\mathrm{vol}^{1/3}\). This maximum principle comparison only uses continuity up to the boundary. Distinct such components consume disjoint volumes, so their number in a fixed ball is bounded.

We use the following elementary planar observation. Suppose ordered points on a circle are attached by arcs of alternating strict signs to components on one side of the circle, with the attaching arcs in that same side except for their endpoints. No component of one sign can recur interlaced with a recurring component of the other sign. Joining two of the attachments inside one open connected component produces a crosscut, which separates the two other attachments by the Jordan curve theorem. For the exterior side use the sphere with infinity added. This works for a semicircle as well, with paths restricted to the meridian half-plane. If there are at most \(H\) components involved, there can be at most \(H^2\) consecutive disjoint pairs of signs \(+,-\), since no ordered pair of components can occur twice.

#### A local limit at a fast radial change

We give the scaling argument for the two uses below. In a free meridian annulus let \(M(r)=\sup|f|\) on the circle of radius \(r\) about a specified meridian center. Use the part of the circle in \(\rho\ge0\), even if its center is off the axis. Consider a sequence with \(m\) fixed, and points \(p\) of maximal modulus at radii \(r_*\) satisfying, in the scaled neighborhood described below,
\[
  |f(y)|/M(r_*)\ \le\
       (1+\epsilon(r(y)-r_*)/(a h))^{-a},\qquad
       a\longrightarrow\infty,\quad h\to0,\quad h/r_*\to0.          \tag{A1}
\]
Here \(\epsilon=1\) or \(-1\), \(M(r_*)>0\), and the annulus permits all fixed multiples of \(h\) about the maximizing point, after rotation into three dimensions. We always use (A1) where the base is positive. Flip sign to have \(f(p)>0\).

First let the distance of \(p\) to the axis divided by \(h\) tend to infinity. Rescale lengths by \(h\) about \(p\), and divide \(f\) by \(M(r_*)\). Use coordinates \(t\) in the direction of \(\epsilon\nabla r(p)\) and \(y\) in the meridian tangent direction. The meridian equation tends to the planar Laplace equation. The first order coefficient is \(O(h/\rho)\) and the order zero term \(k^2h^2-m^2h^2/\rho^2\) tends to zero locally smoothly. By (A1) and interior estimates a limit \(v\) is entire harmonic, with \(v(0,0)=1\) and \(|v(t,y)|\le e^{-t}\). Thus
\[
                          v=e^{-t}\cos y .                            \tag{A2}
\]
Indeed the bounded function \(e^t v\) satisfies \((\Delta-2\partial_t+1)e^t v=0\), where the operator acts on the whole product. Its distributional Fourier transform is supported on \(\xi_t=0,\ |\xi_y|=1\). A bounded function with that support is independent of \(t\) (test in the other variables and use the point-support theorem in one dimension). The resulting oscillator and the maximum at zero give (A2).

In the remaining case the distances to the axis in scaled units stay bounded after subselection. Place the scaled origin on the axis at the height of \(p\), and pass to limits \(\rho(p)/h\to s_0\) and \(-\epsilon\nabla r(p)\to(\alpha,\beta)\) in the meridian. We have \(\alpha\le0\): for \(\epsilon=1\) our center will be on the axis, and for \(\epsilon=-1\) the radial derivative with respect to \(\rho\) is at most \(\rho(p)/r_*\). Apply compactness in three dimensions to \(f e^{im\phi}/M(r_*)\), taking \(p\) at azimuth zero. With transverse radius \(s\) and scaled axial variable \(Z\), the nonzero entire harmonic limit satisfies
\[
                       |v|\le \exp(\alpha(s-s_0)+\beta Z).
\]
This follows by Taylor expansion of the meridian radius, whose scaled error on compact sets is \(O(h/r_*)\). If \(\alpha<0\), the bounded function \(e^{-\beta Z}v\) has Fourier transform supported on \(\xi_Z=0,\ |\xi_\perp|=|\beta|\) by its constant-coefficient equation (also when \(\beta=0\)). It is independent of \(Z\). Its exponential transverse decay then gives a continuous two-dimensional Fourier transform supported on a set of area zero, a contradiction. Thus \(\alpha=0,\ |\beta|=1\). With \(t=-\beta Z\) the same Fourier argument now gives
\[
      v=e^{-t}g(s)e^{im\phi},
            \qquad s=\text{scaled transverse radius}.
\]
Here \(g\) is real, solves \(g''+g'/s+(1-m^2/s^2)g=0\) for \(s>0\), and is nonzero somewhere. There are arbitrarily many alternating nonzero values at positive radii. In fact \(\sqrt{s}\,g\) satisfies the oscillator equation with coefficient \(1+(1/4-m^2)/s^2\ge1/2\) for large \(s\), so Sturm comparison and simplicity give the assertion.

In both cases pick as many alternating sample points as desired on the maximizing circle, using the indicated fixed scaled tangential displacements in (A2), or fixed positive transverse radii in the axial limit. The circle converges to the line \(t=0\) locally in this scaling, and the order can be taken along a single arc. Their absolute values are at least \(\eta M(r_*)\) for some fixed \(\eta>0\) after the number of samples is fixed. Choose a fixed \(T\) with \(e^{-T}<\eta/4\). Moving each sample radially from \(r_*\) to \(r_*+\epsilon T h\) stays of its strict sign by local convergence on these finitely many segments (in the axial limit the transverse radii change by \(o(1)\)). Yet everywhere on that last circle (A1) gives
\[
                            |f|<\tfrac12\eta M(r_*).                  \tag{A3}
\]
If the components containing these samples, cut at the last circle on the side containing the samples, are confined to a fixed housing and any other artificial boundaries also satisfy (A3), we have a contradiction. The volume estimate gives a fixed \(H\) **independent of \(\eta\)**, and the alternating radial attachments violate the planar observation. In uses with a second artificial boundary, its supremum divided by \(M(r_*)\) will tend to zero.

#### The true fields outside the housing

Write \(V_m=u_m(\rho,z)e^{im\phi}\) for the azimuthal projection of the total, \(P_m\) for the corresponding projection of the unit plane. Rotation invariance ensures that each \(V_m\) has zero full wall trace, \(V_m-P_m\) is outgoing, and each real quadrature of \(u_m\) is an amplitude as above. For smoothness across the axis this last assertion follows also by reflecting in a meridian plane and conjugating. We first show that for fixed \(m\), uniformly in all bodies and directions,
\[
                    \max_{|x|=S}|V_m(x)|\le C(m,S,k,R),\qquad S>R .   \tag{A4}
\]

Here are details on the fixed free sphere used below. On degree \(l\) the exterior outgoing Dirichlet-to-Neumann map \(\Lambda_S\) has multiplier \(H_l'(S)/H_l(S)\), with \(H_l(r)=h_l^{(1)}(kr)\). It has real part at most \(-1/S\) and modulus at most \((l+1)/S+k\). Indeed \(w=r^2|H_l(r)|^2\) is a polynomial in \(r^{-2}\) by the finite spherical Hankel formula ([DLMF 10.49.6](https://dlmf.nist.gov/10.49.E6)), with constant \(k^{-2}\). From the equation for \(rH_l\),
\[
  w'''+4(k^2-L/r^2)w'+4Lw/r^3=0,\qquad L=l(l+1).
\]
Thus coefficients of \(r^{-2j}\) satisfy
\[
            a_{j+1}/a_j=(2j+1)(L-j(j+1))/(2k^2(j+1))\quad(j<l).
\]
This proves the real-part bounds by logarithmic differentiation, and \(\Im(H_l'/H_l)=1/(kw)\) follows by the conserved radial flux and the end asymptotic. The free exterior Dirichlet solution operator sends bounded \(L^2\) traces on the sphere to a precompact family on compact subsets strictly outside it, with every derivative, also for their far fields. Indeed the map to Neumann data is bounded from \(L^2\) to \(H^{-1}\) by the multipliers. The two Cauchy layers have smooth kernels away from the sphere and in the far pattern. Their scattered fields, with all fixed Cartesian derivatives, are bounded by \(C/r\) on \(|x|\ge S+\delta\) for each fixed \(\delta>0\).

If (A4) fails, normalize by a sequence of these maxima \(L_n\to\infty\). The incident projections divided by \(L_n\) tend locally smoothly to zero, and by the sphere estimates a subsequential limit outside is outgoing. On every larger sphere the flux \(\Im\int\bar V_m\partial_r V_m\) vanishes by Green's formula and the hard wall. The limit therefore vanishes by its outgoing flux and Rellich uniqueness. In particular, for fixed \(S<S'<S''\) the supremum on \(S'\le|x|\le S''\) is \(o(L_n)\) before division.

At a maximizing point on \(|x|=S\) choose a real quadrature \(f_n\) of \(u_m\) attaining \(L_n\) there. Use its maximum modulus \(M_n(r)\) on each meridian half-circle about the origin. Maximize
\[
                           M_n(r)(r-R)^{a_n},\qquad R\le r\le S'' .
\]
Here \(a_n\to\infty\) sufficiently slowly that the maximum cannot occur in \([S',S'']\), by comparison with \(r=S\). It is attained at \(r_*>R\). This is (A1) with \(\epsilon=1,\ h=(r_*-R)/a_n\), with room for every fixed scaled neighborhood. The cut (A3) encloses the samples in the fixed ball of radius \(S''\), with no other artificial boundary. The contradiction proves (A4).

For the axial incident plane only order zero occurs. Applying (A4) on a fixed free sphere and the free-sphere layer estimates beyond a slightly larger radius therefore gives exactly the uniform \(O(1/|x|)\) exterior estimates for the unscaled scattered field with two derivatives used above.


Use AGENTS.md to verify the above proof for the statement.