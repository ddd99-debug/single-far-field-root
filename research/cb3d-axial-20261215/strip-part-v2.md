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

