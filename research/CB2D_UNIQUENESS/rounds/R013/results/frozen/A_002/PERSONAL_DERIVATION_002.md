# R013 A_002 — finite nodal graph, common germs, and finiteness of the original fiber

RH_MODE=RETHLAS_ONLY. Existing author A, after the immutable independent 001 freeze. The coordinator's probe is a candidate being reconstructed, not an accepted premise. A_001 is an unreviewed author predecessor. B_001 was read in full after both first freezes. This is author research, not two fresh nonauthor reconstructions, final acceptance, a whole-problem blueprint, or whole-round completion.

Original binding: problem `cb2d/CB2D-R001-20261016`; task `0189b8a05b4befee0815f15774adde3c7fa23826`; baseline `6712d3bcddee230a72b7e1b225fa08d716cb8745`; activation `CB2D-R013-20261020T074014Z-06ec3192`; hard end 2026-10-20T13:40:14Z, not reset. Requested Astra/ultra; backend weights UNKNOWN.

**Author outcome.** The finite-fiber candidate has a complete argument below. Its two decisive interfaces are paid explicitly: a finite *one-sided nodal fan*, not merely finitely many tangent directions, and propagation from an actual shared germ without assuming that germ is in the two rivals' common unbounded fluid. A subsequent finite-graph surgery test does not reduce finiteness to cardinality one. No global uniqueness claim is made.

## 1. Original fields, read dependencies, and source boundary

Fix the original \(k>0,d\in S^1\) before selecting any materials and retain
\[
 p(x)=e^{ikd\cdot x},\quad
 U_D=p+s_D,\quad
 K_D=\overline D,\quad G_D=\mathbb R^2\setminus K_D,\quad
 \Gamma_D=\partial D,\quad q_D=\partial_{\nu_D}U_D .
\tag{1.1}
\]
Each \(D\) is the original nonempty bounded smooth Jordan interior with connected own exterior. The whole wall has zero Dirichlet trace. Only \(s_D\) is outgoing. The full complex far field has the original normalization
\[
 s_D(r\theta)=\frac{e^{i\pi/4}e^{ikr}}{\sqrt{8\pi kr}}F_D(\theta)
                 +O(r^{-3/2}).
\tag{1.2}
\]
Equal full far fields identify the two fields only on their common unbounded fluid component \(E_{AB}\), by Rellich and interior unique continuation. All further field identifications below name an actual connected open set.

The exact source interface remains
\[
 LW_D=q_D\delta_{\Gamma_D},\qquad
 W_D=p-S_{\Gamma_D}q_D,\qquad
 F_D(\theta)=-\int_{\Gamma_D}e^{-ik\theta\cdot y}q_D(y)\,ds_y,
\quad L=\Delta+k^2,\quad L\Phi_k=-\delta .
\tag{1.3}
\]
Here \(W_D\) is the mathematical zero extension. Green's formula with inner fluid normal \(-\nu_D\) gives the positive source sign. There is no derivative delta because the full value trace is zero. The difference \(W_D-p+S q_D\) is entire and outgoing, hence zero. On any common large physical circle the full condition is still
\[
 (\partial_r-\Lambda_{\mathrm{out}})U_D
       =(\partial_r-\Lambda_{\mathrm{out}})p.
\tag{1.4}
\]
No \(q_D\) is free, and no total field is declared outgoing.

Both real phases of each original \(U_D\) are nonzero and linearly independent on every nonempty open subset of \(G_D\). Indeed, unique continuation would carry a real linear relation to the whole connected exterior. For \(x=td+Re\), \(e\perp d\), \(R\to\infty\), it would give the same relation between \(\cos(kt)\) and \(\sin(kt)\) for every real \(t\), since \(s_D=O(R^{-1/2})\). This is a spatial evaluation of the same original field. In particular \(u=\Re U_D\) is an available nonzero real phase at every boundary point.

### Load-bearing local theorem

The complete supplied proof `R001/math/C/BOUNDARY_ORDER_AND_TRANSFER.md` was read in 001 and reread in this stage. Its statement used here is:

> A nonzero real Helmholtz solution on a connected planar domain, smooth up to a C∞ zero-Dirichlet boundary graph from one side, has a finite first nonzero Taylor term at every such boundary point. That term is a nonzero homogeneous harmonic polynomial vanishing on the tangent line.

Source identifiers: paper_id=`local-CB2D-R001`; theorem_id=`C/BOUNDARY_ORDER_AND_TRANSFER.md §§2–4`; arXiv_id=not applicable. The proof uses the weighted harmonic-frequency argument and the lift \(e^{kt}u\). It supplies finite order, not analytic continuation through the wall. No claim of reading the historical outside-workspace ancestors is made.

Smooth own-wall regularity, interior Helmholtz analyticity/unique continuation, the Jordan theorem, and basic smooth tubular coordinates are the other local foundations. Interior analyticity follows, for example, from the same harmonic lift. The common-germ theorem needed below is *proved here*; it is not obtained by silently deleting accessibility from the R001 statement.

B_001 §4's injection into the whole comparison-cell eigenspace motivates retaining the full actual annular problem. Its distribution-input regularity inference and all-input examples are not premises of this finite-fiber proof. No additional incident density is introduced.

## 2. The original plane wave confines the entire fiber

Fix one member \(D_0\) of a nonempty fiber and let \(U_0=p+s_0\) be its actual field. Choose \(R>0\) so large that
\[
 K_0\subset B_R,\qquad |s_0(x)|<\tfrac12\quad (|x|\ge R).
\tag{2.1}
\]
Then \(|U_0(x)|>1/2\) there.

**Confinement lemma.** Every originally admissible \(D\) with \(F_D=F_{D_0}\) satisfies \(K_D\subset B_R\).

If not, choose a maximum-radius point \(z\in K_D\), with \(|z|\ge R\). It lies on \(\Gamma_D\). The radial ray beyond \(z\) avoids both closed materials and reaches infinity, so it lies in \(E_{0D}\). On this ray \(U_D=U_0\). Taking the actual boundary limit at \(z\) gives \(U_0(z)=0\), contrary to (2.1). This also excludes a wall point exactly on the circle.

This step uses the original nondecaying, coefficient-one complex plane wave and the decay of its outgoing correction. It is not asserted for the nonoriginal inputs in B_001's diagnostics.

## 3. Finite boundary nodal fan with divided remainder control

### 3.1 Exact local statement

Let \(u\) be a nonzero real phase of an original field, and let \(x_*=0\) be any point of its complete smooth wall. In a sufficiently small one-sided neighborhood, the zero set of \(u\) consists of the wall and finitely many disjoint regular arcs issuing from \(x_*\). If the first nonzero boundary order is \(m\), exactly \(m-1\) such arcs enter the fluid. Each meets every sufficiently small normal-coordinate semicircle once, with limiting angle
\[
 \theta_\ell=\ell\pi/m,\qquad \ell=1,\ldots,m-1.
\tag{3.1}
\]
For \(m=1\) there is no entering arc. The punctured neighborhood contains no critical nodal point, no further zero component, and no closed nodal loop. The assertion does not make the wall or the arcs analytic at \(x_*\).

### 3.2 Exact division by the zero wall

Choose orthonormal tangent/normal axes at \(x_*\), with fluid normal upward, and smooth normal coordinates
\[
 \Psi(s,t)=\gamma(s)+t\nu(s),\qquad t\ge0,\qquad D\Psi(0,0)=I.
\]
Write \(\widetilde u=u\circ\Psi\). The boundary condition is exactly \(\widetilde u(s,0)=0\), not merely a finite-order approximation. The boundary-order theorem and \(D\Psi(0)=I\) give
\[
 P_m(s,t)=c\,\Im(s+it)^m,\qquad c\in\mathbb R\setminus\{0\}
\tag{3.2}
\]
as the first homogeneous Taylor term of \(\widetilde u\).

Define the smooth one-sided function
\[
 f(s,t)=\int_0^1\partial_t\widetilde u(s,\lambda t)\,d\lambda,
 \qquad \widetilde u(s,t)=t f(s,t).
\tag{3.3}
\]
Its Taylor polynomial of degree \(m-1\) is the polynomial quotient
\[
 Q_{m-1}(s,t)=P_m(s,t)/t .
\]
There is no singular division on \(t=0\): \(P_m\) is divisible by \(t\), and (3.3) is the definition of \(f\).

One-sided Taylor's theorem, or an arbitrary smooth extension used only for jets, gives
\[
 f=Q_{m-1}+{\cal R},\qquad
 |{\cal R}(s,t)|\le C r^m,\qquad
 |\nabla_{s,t}{\cal R}(s,t)|\le C r^{m-1},
 \quad r=(s^2+t^2)^{1/2}.
\tag{3.4}
\]
The estimates are uniform throughout a small closed half-disk, including \(t\ll |s|\). No extended function is claimed to solve Helmholtz on the material side.

In polar normal coordinates \(s=r\cos\theta,t=r\sin\theta\), define
\[
 A(\theta)=Q_{m-1}(\cos\theta,\sin\theta)
      =c\,\frac{\sin(m\theta)}{\sin\theta},\qquad 0\le\theta\le\pi,
\tag{3.5}
\]
using its polynomial endpoint values. In particular
\[
 A(0)=cm,\qquad A(\pi)=c(-1)^{m+1}m .
\tag{3.6}
\]
Thus the tangent directions are uniformly nonzero for the divided function.

Taylor's integral remainder also writes, for \(r\ge0\),
\[
 F(r,\theta):=r^{1-m} f(r\cos\theta,r\sin\theta)
     =A(\theta)+r B(r,\theta),
\tag{3.7}
\]
where \(B\) is smooth on a sufficiently small closed parameter cylinder. In particular
\[
 \|F(r,\cdot)-A\|_{C^1([0,\pi])}\le C r .
\tag{3.8}
\]
The angular derivative estimate follows directly as well from
\(\partial_\theta{\cal R}=\nabla{\cal R}\cdot(-r\sin\theta,r\cos\theta)=O(r^m)\).
This is the divided-remainder control required near the tangent; an undivided \(O(r^{m+1})\) estimate alone would not give it uniformly after an arbitrary division by \(t\).

### 3.3 Actual arcs and exclusion of extra components

The only zeros of \(A\) in \((0,\pi)\) are the \(m-1\) angles in (3.1), and
\[
 A'(\theta_\ell)=\frac{cm(-1)^\ell}{\sin\theta_\ell}\ne0.
\tag{3.9}
\]
Choose disjoint small angular intervals about these roots. On the remaining compact angular set \(A\) is bounded away from zero, including at both tangential ends. By (3.8), \(F\) has no zeros there for all small \(r\). On each chosen interval its angular derivative has a fixed nonzero sign; its endpoint values have opposite signs. Hence for every small \(r\ge0\) it has exactly one root \(\theta_\ell(r)\). The parameter implicit-function theorem applied to (3.7) makes \(\theta_\ell(r)\) smooth up to \(r=0\).

Consequently all fluid zeros in the half-disk are exactly
\[
 r\longmapsto \Psi(r\cos\theta_\ell(r),r\sin\theta_\ell(r)),
       \qquad 0<r<\rho,\quad \ell=1,\ldots,m-1.
\tag{3.10}
\]
At such a zero, differentiating \(\widetilde u=r^m\sin\theta\,F\) gives
\[
 \partial_\theta\widetilde u
       =r^m\sin\theta_\ell(r)\,\partial_\theta F(r,\theta_\ell(r))
       \ne0.
\tag{3.11}
\]
Thus these points are regular nodal points. Each arc runs through every radial level and reaches the boundary vertex as \(r\downarrow0\); none can close into a small loop or turn back in \(r\). Formula (3.7) exhausts all possible fluid zeros, so no extra small loops can be hidden between these arcs.

On the original wall,
\[
 \partial_t\widetilde u(s,0)
     =cm\,s^{m-1}+O(|s|^m),
\tag{3.12}
\]
which is nonzero for all sufficiently small nonzero \(s\). The vertex is therefore the only possible critical nodal point in this whole local half-neighborhood.

**Tangent-cone consequence.** There are zero-free fluid cones next to both tangential rays. In particular a second C¹ curve tangent to the original wall at \(x_*\) cannot have actual \(u=0\) points entering that fluid and accumulating at \(x_*\). In the normal coordinates such points have \(t>0\) and \(t=o(|s|)\), whereas (3.6)–(3.8) keep the divided factor nonzero there.

This local statement allows normal zeros at \(x_*\), any finite order \(m\), and nonanalytic C∞ walls. It does not assert the absence of regular closed nodal curves farther away.

## 4. The compact exterior really has a finite graph

Use the single fixed real phase \(u_0=\Re U_0\) and the compact annular region
\[
 K=\overline{B_R\setminus K_0}.
\]
The notation means the closed exterior annulus, including its two boundary curves. The whole \(\Gamma_0\) is part of its scalar zero set.

At any interior zero, real analyticity gives a first nonzero homogeneous harmonic term \(r^m(a\cos m\theta+b\sin m\theta)\). The same angular argument as above, now on a full circle and without division by a boundary coordinate, gives \(2m\) regular half-arcs and no other critical nodal point near the center. At original wall points §3 gives the required one-sided version.

The set
\[
 {\cal S}=\{x\in K:u_0(x)=0,\ \nabla u_0(x)=0\}
\tag{4.1}
\]
is closed and compact, with one-sided continuous derivatives on \(\Gamma_0\). Every point of it is isolated by these local fan arguments. It is therefore finite. In particular the fixed phase's zero normal derivatives on the entire original wall form a finite set; this is deduced, not assumed.

The restriction of \(u_0\) to \(C_R\) is a real-analytic periodic function. It is not identically zero: if \(e\perp d\), then \(p(Re)=1\) and (2.1) gives \(u_0(Re)>1/2\). Thus
\[
 {\cal T}=\{x\in C_R:u_0(x)=0\}
\tag{4.2}
\]
is finite. No generic perturbation of either material is used. Tangencies to the artificial circle are allowed: a local analytic nodal branch and the analytic circle have finite contact order unless they coincide on an arc; coincidence would make the restriction identically zero, which was excluded. Thus clipping at \(C_R\) creates only finitely many local half-edges.

Here is the compactness step from finite local fans to a finite graph. Take disjoint sufficiently small star neighborhoods of the finite set \({\cal S}\cup{\cal T}\), with their local nodal half-arcs cut once by transverse small coordinate boundaries. At original boundary vertices use the half-disk coordinates of §3. At circle vertices finite analytic contact determines which of the finitely many branches lie in \(K\). Removing the open stars leaves a compact regular one-dimensional manifold, with only finitely many boundary endpoints on the cuts. The regular portions of \(\Gamma_0\) have no additional fluid branch by §3.

A compact one-dimensional manifold has finitely many connected components: each point has a connected interval or half-interval chart, and a finite subcover rules out infinitely many components. Its components are circles or compact arcs. Reattach the finitely many stars, and put one artificial vertex on any remaining closed regular nodal circle. This gives a finite embedded graph
\[
 {\cal N}_0=\{u_0=0\}\cap K .
\tag{4.3}
\]
Its edges in \(G_0\) are regular analytic zero arcs; its wall edges can be merely C∞. All ordinary closed nodal loops are retained. The conclusion is stronger than counting tangent directions but weaker than excluding loops.

Let \({\cal E}_0\) be the finite collection of its open regular edges lying in \(G_0\cap B_R\), with the artificial vertices just described. On such an edge fix the continuous unit normal
\[
 N_e=\nabla u_0/|\nabla u_0|.
\tag{4.4}
\]
There is no uniform bound on the number of edges over all possible reference obstacles. Finiteness for each actual reference is all the later argument needs.

## 5. Propagation from an actual shared germ, without accessibility

**Common-germ wall theorem.** Let \(D_A,D_B\) be original admissible materials, and let \(U_A,U_B\) be their nonzero actual Helmholtz fields, smooth to their full zero walls. Suppose there is a nonempty same-side common open wall arc and a nonempty open fluid collar next to a subarc on which \(U_A=U_B\). This collar is not required to lie in \(E_{AB}\). Then \(\Gamma_A=\Gamma_B\), hence \(D_A=D_B\).

The nonzero-field and smoothness hypotheses ensure that the boundary-order theorem and §3's tangent-cone consequence apply to a nonzero real projection at every wall point. The original fields satisfy the stronger two-phase nondegeneracy of §1.

**Proof.** Let \(C\subset\Gamma_A\) consist of points with a local common same-side wall and equality of the two fields on its actual fluid collar. It is open and nonempty. Take \(x_n\in C\) tending to \(x\in\Gamma_A\). Compactness of \(\Gamma_B\) gives \(x\in\Gamma_B\), and continuity of both normals gives equal normals at \(x\).

In one sufficiently small rectangle write the two walls as \(y=f_A(s)\), \(y=f_B(s)\), with both fluids upward and with common tangent at \(s=0\). Choose its top above both graphs. The open set
\[
 V=\{(s,y): |s|<a,\ \max(f_A(s),f_B(s))<y<h\}
\tag{5.1}
\]
is connected and lies in both actual exteriors. For a sufficiently late \(x_n\), the defining equality collar at \(x_n\) intersects \(V\) in a nonempty open set. Interior unique continuation of \(U_A-U_B\) on the connected \(V\) therefore gives equality on all of \(V\).

If \(f_B>f_A\) at points approaching 0, the points \((s,f_B(s))\) lie in the actual fluid of \(A\). Boundary limits from \(V\) give \(U_A(s,f_B(s))=0\). This second curve is tangent to \(\Gamma_A\), so these zeros contradict the tangent-cone consequence of §3. If instead \(f_A>f_B\) occurs arbitrarily close to 0, apply the same argument to \(U_B\). Hence the two graphs agree in a neighborhood of 0. Equality on \(V\) supplies the required collar germ there, so \(x\in C\).

Thus \(C\) is closed as well as open on the connected complete \(\Gamma_A\), and \(C=\Gamma_A\). This inclusion makes \(\Gamma_A\) a nonempty open and closed subset of the connected \(\Gamma_B\), so the curves agree. Their bounded Jordan interiors agree.

The only continuation domain used at a new limit point was the explicit connected set (5.1). It can be contained in a bounded common-fluid component. No equality on other hidden components, no path from \(V\) to infinity, and no global Cauchy continuation through material were asserted. This reconstructs the exact additional germ interface requested by the coordinator.

**Touching containment.** If \(D_A\subset D_B\), the common unbounded fluid is \(G_B\). If their walls touch, their smooth tangents and material-to-fluid normals agree there. In local graph coordinates, the larger wall either separates tangentially into the actual fluid of the inner obstacle, contradicting §3, or the walls coincide on an open arc. The collar equality from \(G_B\) and the common-germ theorem then give equality of the whole obstacles. Consequently a distinct contained fiber member satisfies the strict relation \(K_A\subset D_B\). Touching containment is not counted as a strict annulus.

## 6. An exposed whole edge for every noncontained rival

### 6.1 Exposure obtained by an actual path

Let \(D\) be a same-data rival with \(D\not\subset D_0\). Then \(D\setminus K_0\) is nonempty: even a point of \(D\cap\Gamma_0\) has an open neighborhood in \(D\) containing points outside \(K_0\). Choose \(y\in D\setminus K_0\).

Since \(G_0\) is connected and open, choose a path in \(G_0\) from \(y\) to a point outside a ball enclosing both materials, and continue it to infinity outside that ball. The set of parameters for which this proper path lies in \(K_D\) is nonempty and compact. Its last point \(z\) lies on \(\Gamma_D\cap G_0\), and its subsequent tail avoids both materials and reaches infinity.

Take a small wall chart at \(z\) wholly contained in \(G_0\). The local fluid side of the smooth \(\Gamma_D\) is connected and meets the tail, hence is in \(E_{0D}\). A whole open \(\Gamma_D\) arc in that chart is exposed to \(E_{0D}\), and on it the actual Dirichlet limit gives
\[
 U_0=U_D=0.
\tag{6.1}
\]
The chart involves no bound on the competitor's curvature and no normal-graph assumption. Infinite or complicated wall contacts elsewhere do not enter this path argument.

Because the critical nodal points of \(u_0\) in the compact exterior are finite, this arc has a point in a regular edge \(e\in{\cal E}_0\). Near it the rival wall is exactly the regular zero curve of \(u_0\).

### 6.2 The assignment occupies a whole edge

On this edge choose the sign \(\sigma\in\{+1,-1\}\) such that the rival's outward normal is \(\sigma N_e\). Consider the subset \(S\subset e\) where:

1. the rival wall locally equals the edge;
2. its outward normal is \(\sigma N_e\);
3. its fluid collar belongs to \(E_{0D}\).

It is nonempty and open. If \(x_n\in S\) tends to an interior point \(x\in e\), closedness of \(\Gamma_D\) and continuity of its normal give \(x\in\Gamma_D\) with the same orientation. Choose a small rival wall chart at \(x\) wholly in \(G_0\). Its connected fluid half-neighborhood meets the known collars at late \(x_n\), so all of it is in \(E_{0D}\). Thus \(U_0=U_D\) there and \(u_0=0\) on its rival wall.

Since \(\nabla u_0(x)\ne0\), the local zero set of \(u_0\) is the single regular arc \(e\). Hence the rival wall agrees with that arc locally, with the same orientation and exposed collar. This proves \(x\in S\). Connectedness of \(e\) gives
\[
 S=e .
\tag{6.2}
\]
In particular the entire edge is a common complex zero edge, not just a scalar zero edge. Edges ending at vertices of the nodal graph or the original wall cause no gap: the label is the open edge, and propagation stops at its endpoints. A closed regular component was already cut at one artificial vertex. No claim about the unknown wall continuation past a vertex is needed for the finite labeling argument.

An edge reaching \(C_R\) cannot actually be occupied, since (2.1) and the confinement lemma exclude complex-zero wall points there. Such unused edges may simply remain in the finite list.

### 6.3 One oriented edge cannot label two rivals

Suppose \(D_A,D_B\) occupy the same oriented edge of \({\cal E}_0\). Near any interior point, their walls are the same curve with the same fluid side. Their fields both equal \(U_0\) on that fluid patch by the exposed-to-reference property in (6.2). Thus they have an actual common germ there.

This patch need not be in \(E_{AB}\). Section 5, whose proof did not assume that, still gives \(D_A=D_B\). Therefore assigning to each noncontained rival any one of its occupied oriented edges is injective. In particular
\[
 \#\{D:F_D=F_{D_0},\ D\not\subset D_0\}\le 2|{\cal E}_0|<\infty.
\tag{6.3}
\]

Together with touching-containment exclusion, every fixed reference member has only finitely many other fiber members that are **not strictly contained** in it. The argument does not identify two fields on arbitrary hidden common fluid and does not assume finite intersection geometry for every pair of hidden walls.

## 7. Complete actual annuli and the area bound

Let \(K_{D_-}\subset D_+\) be two distinct members of the original fiber. The complete region
\[
 A=D_+\setminus K_{D_-}
\tag{7.1}
\]
is a bounded smooth annulus. Its actual inner-obstacle field \(U_-\) is zero on the inner wall by its own boundary condition and on the outer wall by equality with \(U_+\) on \(G_+\) and the true outer-wall trace. Thus
\[
 U_-|_A\in H^1_0(A;\mathbb C),\qquad
 \int_A|\nabla U_-|^2=k^2\int_A|U_-|^2.
\tag{7.2}
\]
It is not zero on \(A\), since unique continuation in connected \(G_-\) would otherwise contradict \(p+s_-\) at infinity. Both real phases and the full eigenspace remain; no mode, harmonic, normal zero, or resonance kernel is removed.

The needed weak bound is
\[
 |A|\ge \pi/k^2.
\tag{7.3}
\]
Here is a full planar reconstruction, so a sharp Faber–Krahn theorem is unnecessary. Normalize any nonzero field in (7.2) to have \(L^2\) norm one and extend it by zero to \(f\in H^1(\mathbb R^2)\). For the unitary transform
\[
 \widehat f(\xi)=(2\pi)^{-1}\int_{\mathbb R^2}e^{-ix\cdot\xi}f(x)\,dx,
\]
Cauchy–Schwarz and support in \(A\) give
\[
 |\widehat f(\xi)|\le \frac{\sqrt{|A|}}{2\pi}.
\]
Plancherel and (7.2) give, for any frequency radius \(\rho>0\),
\[
 \begin{aligned}
 1&=\int_{|\xi|\le\rho}|\widehat f|^2+
          \int_{|\xi|>\rho}|\widehat f|^2\\
  &\le \frac{|A|\rho^2}{4\pi}
       +\frac1{\rho^2}\int|\xi|^2|\widehat f|^2
   =\frac{|A|\rho^2}{4\pi}+\frac{k^2}{\rho^2}.
 \end{aligned}
\tag{7.4}
\]
Set \(\rho^2=2k^2\) to obtain (7.3). The proof uses the full actual eigenfunction, not an assumed ground state or a projected subset of modes.

This is the planar weak constant appearing in the supplied Stefanov–Uhlmann Lemma 1. Source identifiers: paper_id=`Stefanov-Uhlmann-local_obst`; theorem_id=`Lemma 1`; arXiv_id=not established by the supplied source; primary URL `https://www.math.purdue.edu/~stefanov/publications/obst.pdf`. Its complete statement is: if \(k^2\) is a Dirichlet eigenvalue on a bounded \(G\subset\mathbb R^n\), then \(\omega_n\le k^n\operatorname{Vol}(G)\). The supplied proof applies the stated volume Poincaré inequality to a normalized eigenfunction. Equation (7.4) proves the required two-dimensional instance directly; no unread [GT] proof is claimed.

For a strictly descending chain \(K_{D_{n+1}}\subset D_n\), the complete annuli are pairwise disjoint, lie in \(D_0\), and each satisfy (7.3). For any finite initial length \(N\),
\[
 N\pi/k^2\le
       \sum_{n=0}^{N-1}|D_n\setminus K_{D_{n+1}}|
       \le |D_0|.
\tag{7.5}
\]
Thus an infinite strict descending chain is impossible. This lower bound has an actual independent upper bound, namely the area of the fixed original outer member.

## 8. Candidate theorem — global finiteness of the original fiber

**Statement.** For every original pre-fixed \(k>0,d\in S^1\), with exactly the original coefficient-one plane wave, every nonempty fiber
\[
 {\cal F}_{k,d}(f)=
   \{D:\ D\text{ is an original admissible smooth Jordan material},
                 \ F_D(\theta;d,k)=f(\theta)\ \forall\theta\in S^1\}
\tag{8.1}
\]
is finite.

**Proof.** Suppose the fiber is infinite and select \(D_0\) from it. By §6, only finitely many other members fail to be strictly contained in \(D_0\). Discard those and \(D_0\); an infinite family remains inside \(D_0\). Select \(D_1\) from the remaining family. Apply §6 with \(D_1\) as reference and discard its finitely many non-strictly-contained rivals and \(D_1\). Again an infinite subfamily remains, now strictly inside \(D_1\).

Continuing inductively constructs an infinite chain
\[
 K_{D_{n+1}}\subset D_n .
\]
All fields in this induction are the actual fields of the same original fiber. Equation (7.5) contradicts the existence of arbitrarily long finite initial segments of the chain. Hence the fiber is finite.

The proof is not “a discrete compact set must be finite”: neither compactness of the admissible class nor far-field continuity under arbitrary closed-set Hausdorff convergence was used. It is finite outward branching plus a bound on strict nesting depth. A_001's countability conclusion is not needed as a premise.

No uniform cardinality bound over all materials is asserted. In particular (8.1) has not been shown to have cardinality one.

## 9. Exact comparison with the supplied Stefanov–Uhlmann paper

The complete supplied three-page text was read, including both main proofs and the references. Its Theorem 1 is:

For fixed \(k_0>0,\theta_0\in S^{n-1}\), let \(O_-\subset O_+\) be compact C² obstacles with connected complements and
\[
 \operatorname{Vol}(O_+\setminus O_-)<\omega_n k_0^{-n}.
\]
If \(O_-\subset O_j\subset O_+\), \(j=1,2\), and their complete observation-direction amplitudes for this one \(k_0,\theta_0\) agree, then \(O_1=O_2\).

Identifiers: paper_id=`Stefanov-Uhlmann-local_obst`; theorem_id=`Theorem 1`, with `Proposition 1` and `Lemma 1`; arXiv_id=not established. Its Proposition 1 assumes that the complete filled comparison volumes \(\operatorname{Vol}(\Omega_{\mathrm{int}}\setminus O_j)\) are both below the same threshold. A nonempty complete comparison component would carry an actual nonzero Dirichlet eigenfunction, contradicting Lemma 1. In Theorem 1 the connected exterior of \(O_+\) ensures that hidden bounded common-fluid components also stay in \(O_+\setminus O_-\). This hidden-fluid inclusion is part of the proof, not an omission.

The normal-graph small-amplitude corollary is explicitly stated in the paper. A_001 instead claims local isolation for the Hausdorff distance of closed materials in the narrower **planar C∞ connected-Jordan-wall** class. Arbitrary closed-material Hausdorff proximity alone does not provide a fixed inner inclusion \(O_-\subset O_j\) or small filled-comparison volume. For example, thin smooth tubular neighborhoods of embedded serpentine \(h\)-nets in a disk can have tube width \(h^3\), length \(O(h^{-1})\), area tending to zero, and closed-set Hausdorff distance \(O(h)\) from the disk. Each tube is a smooth Jordan material with connected exterior. This is only a geometric scope diagnostic, not a same-data construction. It shows why the sandwich hypothesis cannot be silently inferred from that metric.

Accordingly A_001 is not justified merely by quoting Theorem 1; it needs its own regular-wall proof and remains unreviewed. Conversely local one-wave uniqueness is already a subject of the supplied primary result. Different proof wording is not evidence of novelty, and no novelty claim is made for either A_001 or the present finite-fiber theorem.

The source text has an apparent notation slip in its displayed far-field formula for the scattered \(v\), where an incident term is repeated. No normalization or conclusion here is based on that display. We retain the original PDE/decomposition (1.1)–(1.4) and use the paper's complete volume/eigenvalue arguments only in their stated scope.

## 10. A specific attempted bridge to cardinality one: maximal member and finite graph filling

Once the fiber is finite, choose a member \(D_{\max}\) of greatest area. A concrete proposed bridge is: filling the complete comparison cells for a distinct rival produces an admissible same-data member strictly larger than \(D_{\max}\), contradicting maximality. For a noncontained rival the filled envelope really does have strictly larger area: it contains \(D_{\max}\) and a nonempty open part of the rival outside its closure. The unpaid points are smooth admissibility and what happens for contained rivals. The following calculation tests precisely these points on the actual comparison geometry. It does not introduce an operator model or extra input.

### 10.1 All cell sources under filling

For a hypothetical distinct pair let \(E\) be its common unbounded fluid and \(\Omega=\mathbb R^2\setminus\overline E\) the filled envelope. The precise imported geometry statement is the following. Under the original two-obstacle hypotheses and equal full far fields, the pair is either strictly nested, with one complete smooth comparison annulus, or nonnested and intersecting. In the latter case \(\partial\Omega=\partial E\) is one finite piecewise smooth Jordan curve, its vertices are exposed transverse intersections of the original walls, and its open edges are original exposed wall arcs. Each \(Q_j=G_j\setminus\overline E\) has finitely many bounded Lipschitz Jordan components; every hidden common-fluid component lies in both \(Q_j\)'s. The actual \(U_j\) is nonzero and lies in \(H^1_0(C)\) on every component \(C\) of \(Q_j\). At an exposed vertex both actual \(q_j\)'s vanish, and the fluid angle is strictly between \(0\) and \(\pi\).

Source identifiers: paper_id=`local-CB2D-R001`; theorem_id=`C/EXPOSED_GEOMETRY_DRAFT.md §§3–8` and `C/ACTIVE_FILLED_CELLS.md §§2–8`, with the finite-order dependency supplied by `C/BOUNDARY_ORDER_AND_TRANSFER.md` and the scope corrections in `ROOT_ERRATA_001.md`; arXiv_id=not applicable. These full proofs were read in 001 and reread in 002. Their original-pair assumptions match this hypothetical pair. This imported statement is used only for the specific surgery test in this section; §§2–8's finite-fiber proof does not require the full two-color envelope theorem.

On a complete component \(C\subset Q_j\) put
\[
 v_C=U_j|_C,\quad b_C=\partial_{n_C}v_C,\quad
 Y_C=1_C v_C .
\]
Because \(v_C\in H^1_0(C)\), \(Y_C\in H^1(\mathbb R^2)\), and for compactly supported smooth tests
\[
 LY_C=-b_C\delta_{\partial C}.
\tag{10.1}
\]
Indeed \(\int_Cv_CL\varphi
=\int_{\partial C}(v_C\partial_n\varphi-\varphi\partial_nv_C)
=-\int_{\partial C}b_C\varphi\). The formula retains the whole conormal and has no vertex point mass.

Filling all complete cells of color \(j\) gives exactly
\[
 W_*=W_j-\sum_{C\subset Q_j}Y_C,\qquad
 LW_*=q_j\delta_{\Gamma_j}+\sum_C b_C\delta_{\partial C}
           =q_*\delta_{\partial\Omega}.
\tag{10.2}
\]
On an own buried wall part, \(n_C=-\nu_j,\ b_C=-q_j\), so the original wall source cancels there. On an other-wall exposed part, \(n_C=\nu_*,\ b_C=q_*\), so the true envelope source is supplied. Own exposed portions remain. Every complete cell and every hidden-fluid portion in \(Q_j\) is included; no cross-color field equality is needed.

The exact exterior/source outcome is
\[
 W_*=p-S_{\partial\Omega}q_*,
 \qquad F_*=F_j=F,\qquad
 F(\theta)=-\int_{\partial\Omega}e^{-ik\theta\cdot y}q_*(y)\,ds_y .
\tag{10.3}
\]
The original nonempty smooth obstacle has \(F\ne0\), since \(F=0\) would force \(s=0\) by Rellich and then \(p=0\) on its whole wall. Thus this operation has not removed the full original source. Equation (10.2) is reused full-cell bookkeeping, explicitly recalculated here for the proposed finite-graph bridge, not advertised as a new source exclusion.

### 10.2 The precise failed implication

For a nonnested pair the envelope boundary changes colors at the exposed transverse vertices. The two tangent directions are different. Switching between those two edges makes a corner. The actual zero normal derivatives at a vertex eliminate no geometric angle and provide no C∞ rounding of the wall. Section 3's fan is an exact zero-set description, not a permission to move an arc inside a sector while keeping its zero value. In particular a smooth replacement cannot switch between those two distinct tangent lines at the vertex.

Therefore the produced \(\Omega\) is generally a piecewise smooth filled material, **not** an admissible smooth Jordan member of the fiber (8.1). Its larger area does not contradict maximality within that fiber. Intersection-side pruning would face a similar smoothness issue, and connectedness and hidden-fluid field identification can also fail there.

For a strictly nested rival of \(D_{\max}\), maximality already places that rival inside \(D_{\max}\). Filling the complete annulus simply recovers \(D_{\max}\); there is no strict area increase. Thus even an admissibility repair confined to the nonnested case would leave the nested case open. The area bound gives a finite nesting depth, not a mechanism generating an extra wall.

This identifies the first unsupported line of this specific bridge:

> A distinct rival of an area-maximal fiber member necessarily yields, by complete graph filling, an **original admissible** smooth-wall member of strictly larger area.

That assertion does not follow. For nonnested rivals the source computation and strict area increase are exact, but smooth admissibility is missing; for nested rivals the strict increase fails. No claim that all possible graph surgeries are impossible is made.

### 10.3 Check against the targeted old proofs

The full targeted R011 B001 proof contains a scalar two-full-wall nonanalytic continuation diagnostic and the actual-phase quotient-defect calculation. The present nodal fan asserts smooth arcs and tangent-cone control only; it makes no analytic-extension claim at the boundary vertex and does not contradict that diagnostic. The common-germ proof uses local open-set equality and propagation of already common walls, not convergence of a boundary Taylor series. The quotient method is not restarted.

The full targeted R012 C002 proof retains the exact dilation relation
\[
 M_*(o)-M_j(o)=2k^2\int_{Q_j}|U_j|^2>0
\tag{10.4}
\]
when \(Q_j\ne\varnothing\), together with equal full radiation force on the complete walls. Finiteness of the fiber does not remove that stored-energy term or identify the wall moments. Neither (10.2) nor extremality of a finite list turns these paid balances into a zero-source contradiction. This is an explicit scope check against the old full proof, not a new stress claim.

## 11. Scope, first open arrow, and reproduction

The new author-level conclusion excludes an **infinite collection of original admissible obstacles sharing the same original \(k,d,p,F\)**. More locally it bounds noncontained rivals by the finite number of oriented reference-field edges and bounds strict nesting depth by (7.5). It does not exclude any one remaining arbitrary pair, close a general N2/X2/X0/M branch, or prove original CB2D. No numerical value for an actual ambiguity count is claimed.

The first open arrow toward original uniqueness is:

> The original unit-plane-wave source and complete actual walls exclude a second member of the now finite admissible fiber.

The tested extremal-member graph-surgery bridge does not supply that arrow, for the exact source/admissibility reasons in §10. Finite ambiguity is not uniqueness.

Reproduce the author proof in this order: check the one-sided division (3.3), the Taylor bounds and endpoint values (3.4)–(3.8), then the unique roots and no-loop conclusion; check the compact graph construction including the artificial circle and closed regular components; reconstruct the connected patch (5.1) without inserting accessibility; follow the last-contact path and the open/closed whole-edge assignment; retain touching containment; verify the complete annular energy and Fourier split (7.4); then perform the infinite-family descent and disjoint-area sum. Finally check the source signs and corners in (10.1)–(10.3).

All these are exact author derivations, not numerical or formal certificates. No two fresh nonauthor reviews or whole-problem verification have been performed. Novelty and final acceptance are UNKNOWN/pending; no canonical claim state is edited. All 001 bytes remain unchanged. New 002 artifacts are local fixed-file persistence only, with checksums serving byte identity rather than mathematical acceptance.
