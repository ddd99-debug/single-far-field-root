# R013 R2_001 — full independent reconstruction

Scoped verdict: **correct within stated scope**. This reconstructs the finite-original-far-field-fiber proof in §§2–7 of the frozen candidate and independently checks its conditional source calculation in §9.

The immutable first report was saved before this document, with SHA256 `15d01c6fa4883f9848f45ddf00f022ab22974d6c971bfdea3707bad997a21578`. No defect requiring a repair was identified. The arguments below expand the supplied arguments rather than introduce a substitute theorem or a repair marked as accepted.

Review object: `input/review/MAIN002_FROZEN.md`, SHA256 `7e2308e8c48fc89308a53329821fe3b211259f79150c6ae2acc876d7a9e01f56`, 28659 bytes, lines 1–530 read. RH_MODE=`RETHLAS_ONLY`; original problem `cb2d/CB2D-R001-20261016`. This is one nonauthor reconstruction, not final root adjudication.

## 1. Original assumptions, notation, and permitted foundations

Fix \(k>0\) and \(d\in S^1\) before choosing any material, and keep
\[
 p(x)=e^{ikd\cdot x}.
\]
Its coefficient is exactly one. In particular, \(|p(x)|=1\) for every real \(x\).

Each material \(D\) is a nonempty bounded connected open subset of \(\mathbb R^2\). Its full boundary \(\Gamma_D\) is a compact, embedded, connected, one-sided \(C^\infty\) one-dimensional manifold. Its own exterior \(G_D=\mathbb R^2\setminus\overline D\) is connected. A compact connected embedded one-dimensional manifold without boundary is a circle; Jordan separation gives a bounded and an unbounded complementary component. Since \(D\) is bounded and has exactly this boundary, it is the bounded component. In particular, the full wall is one smooth Jordan curve. This does not assert that the plane exterior is simply connected, or that common fluid for two materials has no bounded components.

The actual total field \(U_D=p+s_D\) satisfies
\[
 LU_D=0\quad\text{in }G_D,\qquad U_D|_{\Gamma_D}=0,\qquad L=\Delta+k^2,
\]
and only \(s_D\) is outgoing. The fixed convention is
\[
 s_D(r\theta)=c_k\,r^{-1/2}e^{ikr}F_D(\theta)+O(r^{-3/2}),
 \qquad c_k=\frac{e^{i\pi/4}}{\sqrt{8\pi k}}.
\]
The expansion and the needed differentiated expansion are uniform in observation angle for the smooth compact obstacle. The material normal \(\nu_D\) points from \(D\) to fluid; \(q_D=\partial_{\nu_D}U_D\) is the actual full complex normal derivative.

The standard PDE inputs used here have the following precise scopes:

1. The exterior Dirichlet scattering problem for a bounded smooth material at any real \(k>0\) has a unique outgoing scattered solution for the given incident plane wave; it is smooth up to the smooth wall. This exterior uniqueness has no interior nonresonance hypothesis.
2. An outgoing homogeneous Helmholtz solution with zero far field vanishes outside a sufficiently large ball by the two-dimensional Rellich theorem.
3. A Helmholtz solution is real analytic in any open set where it solves the constant-coefficient equation. If it vanishes on a nonempty open subset of a connected such set, it vanishes throughout that set.
4. Therefore equal far fields imply \(U_1=U_2\) on the unbounded connected component \(E_{12}\) of \(G_1\cap G_2\). This statement alone says nothing about the other components.
5. Smooth compact embedded walls admit local smooth graph and normal-coordinate charts. The ordinary implicit-function theorem, Jordan separation, integration by parts, and the unitary Fourier Plancherel identity are also used.

The boundary finite-order input is not taken as an unexplained SUCP citation: it is reconstructed in §2 below from the supplied `C/BOUNDARY_ORDER_AND_TRANSFER.md`. The local tangency calculation is reconstructed from `C/EXPOSED_GEOMETRY_DRAFT.md`, then the candidate's stronger common-germ statement is checked separately. No historical acceptance label is a premise.

The dependency structure is:

| Output | Required inputs |
|---|---|
| Boundary finite order | Weighted harmonic frequency, shifted-center comparison, harmonic lift |
| Common enclosing ball | One actual scattered field's decay, \(|p|=1\), equality on \(E_{12}\) |
| Finite exterior nodal graph | Boundary finite order, smooth division by normal coordinate, interior analyticity, compactness |
| Common-germ propagation | Boundary finite order, tangential exclusion, UCP on one connected local overlap, connected full walls |
| Strict separation for distinct contained members | Original exterior equality, tangential exclusion, common-germ propagation |
| Finite noncontained-member count | Finite graph, actual accessible first contact, whole-edge occupancy, common-germ propagation |
| Actual minimal member | Strict separation, a nonzero actual annular Dirichlet field, Fourier area bound, finite total area |
| Finite fiber | Minimal member and finite noncontained-member count |
| Separate §9 source check | Actual exterior uniqueness, full Hankel layer representation, both full wall sources, Green's identity |

## 2. Boundary finite order: full reconstruction of the supplied proof

### 2.1 Weighted identities and their boundary signs

Work first in \(\mathbb R^n\). In a local chart let
\[
 O=\{x_n=f(x')\text{ or above}\}^{\circ}=\{x_n>f(x')\},\quad
 f(0)=0,\quad Df(0)=0,\quad \|D^2f\|\le M.
\]
Let \(v\) be a real harmonic function on the fluid side, smooth to the graph, zero on the graph, and nonzero on every interior open set. All balls used below lie within this chart. Write
\[
 z=x-y,\quad w=s^2-|z|^2,\quad \Omega_s=O\cap B_s(y),
\]
\[
 H(s)=\int_{\Omega_s}v^2w,\qquad
 I(s)=\int_{\Omega_s}|\nabla v|^2w^2,\qquad
 J(s)=\int_{\Omega_s}(z\cdot\nabla v)^2w.
\]
The centers chosen below are in \(O\), so \(H(s)>0\). A zero \(H\) would mean \(v=0\) on the open interior of the integration region.

Since \(\Delta v=0\),
\[
 \operatorname{div}(v\nabla v\,w^2)
   =|\nabla v|^2w^2-4v(z\cdot\nabla v)w.
\]
On the graph \(v=0\), and on the sphere \(w=0\). Hence
\[
 I=4\int_{\Omega_s}v(z\cdot\nabla v)w.                 \tag{B1}
\]
Similarly, integration of \(\operatorname{div}(zv^2w)\) gives
\[
 0=nH+2\int v(z\cdot\nabla v)w-2\int |z|^2v^2.
\]
Using \(|z|^2=s^2-w\), (B1), and \(H'=2s\int v^2\), this becomes
\[
 sH'=(n+2)H+\frac12I.                                 \tag{B2}
\]

For the Rellich vector
\[
 X=|\nabla v|^2z-2(z\cdot\nabla v)\nabla v,
 \qquad \operatorname{div}X=(n-2)|\nabla v|^2,
\]
one obtains
\[
 \int_{\Omega_s}\operatorname{div}(w^2X)
 =(n-2)I-4\int_{\Omega_s}w|z|^2|\nabla v|^2+8J
 =(n+2)I-sI'+8J.
\]
Here \(I'=4s\int w|\nabla v|^2\). On the graph, zero tangential derivatives give \(\nabla v=(\partial_\nu v)\nu\). Thus
\[
 X\cdot\nu=-(z\cdot\nu)|\nabla v|^2.
\]
The sphere contributes zero. Defining
\[
 B(s)=\int_{\partial O\cap B_s(y)}(z\cdot\nu)|\nabla v|^2w^2,
\]
we get
\[
 sI'=(n+2)I+8J+B.                                    \tag{B3}
\]
This checks the positive sign of \(B\) in the supplied proof. The formulas hold first at regular radii and then almost everywhere; the weighted integrals have the absolute continuity needed to integrate the identities.

For \(N=I/H\), equations (B2)–(B3) imply
\[
 N'=\frac{8J+B}{sH}-\frac{I^2}{2sH^2}.
\]
From (B1) and Cauchy–Schwarz, \(I^2\le16HJ\). Consequently \(N'\ge0\) whenever \(B\ge0\). Moreover
\[
 \frac{d\log H}{d\log s}=n+2+\frac12N.
\]
Thus \(\log H\), as a function of \(\log s\), is convex. For \(s_1<s_2<s_3\),
\[
 \log\frac{H(s_2)}{H(s_1)}
 \le
 \frac{\log(s_2/s_1)}{\log(s_3/s_2)}
 \log\frac{H(s_3)}{H(s_2)}.                            \tag{B4}
\]

### 2.2 The shifted center gives the needed sign

The outward normal of \(O\) on the graph is
\[
 \nu=\frac{(Df,-1)}{\sqrt{1+|Df|^2}}.
\]
Fix \(A>M+1\), let \(a=Ar^2\), and use \(y=ae_n\). On the graph with \(|x|\le r\),
\[
 (x-y)\cdot\nu
 =\frac{x'\cdot Df(x')-f(x')+a}{\sqrt{1+|Df|^2}}\ge0,
\]
because
\[
 |x'\cdot Df(x')-f(x')|\le\frac M2|x'|^2.
\]
For small \(r\), \(y\in O\). Also \(B_{r-a}(y)\subset B_r(0)\), so the sign holds for all \(s\le r-a\) used in (B4). The center lies on the fluid side; changing that sign would invalidate this argument.

### 2.3 Comparison with concentric boundary balls

Set
\[
 G(r)=\int_{O\cap B_r(0)}v^2(r^2-|x|^2).
\]
For two centers separated by \(a\),
\[
 (s^2-|x-y|^2)_+\le ((s+a)^2-|x|^2)_+.
\]
Indeed, where the left side is positive,
\[
 |x|^2-|x-y|^2\le 2a|x-y|+a^2\le2as+a^2;
\]
outside that support the inequality is automatic. The inequality with the centers exchanged is equally valid.

Choose
\[
 s_1=r/4-a,\qquad s_2=r/2+a,\qquad s_3=r-a.
\]
For sufficiently small \(r\), these radii are positive and strictly ordered. The weight comparisons give
\[
 H_y(s_1)\le G(r/4),\quad
 H_y(s_2)\ge G(r/2),\quad
 H_y(s_3)\le G(r).
\]
Substitution into (B4), in these directions, yields
\[
 \log\frac{G(r/2)}{G(r/4)}
 \le L(Ar)\log\frac{G(r)}{G(r/2)},                     \tag{B5}
\]
\[
 L(\varepsilon)=
 \frac{\log[(1/2+\varepsilon)/(1/4-\varepsilon)]}
      {\log[(1-\varepsilon)/(1/2+\varepsilon)]}.
\]
Both logarithms have positive arguments greater than one near \(\varepsilon=0\), and \(L(0)=1\). Smoothness gives \(0<L(\varepsilon)\le1+C\varepsilon\) for small nonnegative \(\varepsilon\).

Let \(r_j=2^{-j}r_0\) and
\[
 F_j=\log\frac{G(r_j)}{G(r_{j+1})}\ge0.
\]
Equation (B5) gives
\[
 F_{j+1}\le(1+CAr_j)F_j,\qquad
 F_j\le F_0\exp\!\left(CA\sum_{h<j}r_h\right)
 \le F_0e^{2CAr_0}=:C_*.
\]
Summing the logarithmic increments,
\[
 G(r_j)\ge G(r_0)e^{-jC_*}.
\]
Monotonicity of \(G\) interpolates this to \(G(r)\ge cr^\beta\) for some finite \(\beta\) and \(c>0\).

If \(v\) had every derivative zero at the boundary point, its smooth one-sided Taylor estimate would give \(|v(x)|\le C_N|x|^N\) for every \(N\). Therefore
\[
 G(r)\le C'_Nr^{2N+n+2},
\]
contradicting the preceding lower bound for large \(N\). This proves finite boundary order without an analytic-wall assumption.

### 2.4 The planar Helmholtz bridge and first polynomial

For a nonzero real planar Helmholtz solution \(h\), take
\[
 v(x_1,x_2,t)=e^{kt}h(x_1,x_2).
\]
Then \(\Delta_{x,t}v=e^{kt}(\Delta_xh+k^2h)=0\). The wall is the original graph times a \(t\)-interval, a smooth three-dimensional graph with a bounded Hessian in a small chart. Zero boundary values persist. Infinite-order vanishing of \(h\) would imply infinite-order vanishing of \(v\), so the preceding argument with \(n=3\) rules it out.

Let \(P_m\) be the first nonzero homogeneous planar Taylor polynomial. A smooth extension across the wall may be used to name derivatives, but is not asserted to solve a PDE there. Taking limits of the actual one-sided equation, or scaling it inside the fluid half-plane, gives \(\Delta P_m=0\). Substituting the wall graph \(y=f(s)=O(s^2)\) into the zero trace gives \(P_m(s,0)=0\). Thus in orthonormal tangent/normal coordinates
\[
 P_m(s,t)=c\,\operatorname{Im}(s+it)^m,\qquad c\in\mathbb R\setminus\{0\}. \tag{B6}
\]
For a complex nonzero field, a constant real phase projection can be chosen nonzero; the same proof applies to that real solution. For the actual fields used in the nodal graph, the unrotated real part is already nonzero, as checked below.

This completes the boundary-order dependency from the supplied proof itself. The historical ancestor references in its provenance table do not leave an unproved step in this derivation.

## 3. Uniform confinement of the whole actual fiber

For a prescribed full complex far field \(F\), let \(\mathcal F(F)\) denote its fiber of original materials. If the fiber is empty there is nothing to prove.

Choose \(D_0\in\mathcal F(F)\). Uniform outgoing decay permits \(R\) with
\[
 \overline D_0\subset B_R,\qquad |s_0(x)|<\tfrac12
 \quad (|x|\ge R).
\]
The reverse triangle inequality and the original unit plane wave give
\[
 |U_0(x)|\ge |p(x)|-|s_0(x)|>\tfrac12
 \quad (|x|\ge R).                                    \tag{C1}
\]

Suppose another actual member \(D\) has a point in its closure of radius at least \(R\). Compactness gives a maximum-radius point \(x_*\) with \(r_*=|x_*|\ge R\). It lies on the wall: a maximum of the nonconstant radial function at positive radius cannot occur in the open material. For every \(t>r_*\),
\[
 x(t)=t\,x_*/r_*
\]
lies outside \(\overline D\) and outside \(\overline D_0\). This ray is connected to infinity entirely through actual common fluid. Each of its points has an open fluid neighborhood in the same unbounded component. Thus \(U_D(x(t))=U_0(x(t))\).

As \(t\downarrow r_*\), smooth boundary continuity for \(U_D\) gives zero. The other field is smooth near \(x_*\), because \(\overline D_0\subset B_R\), so \(U_0(x_*)=0\), contradicting (C1). Therefore
\[
 \overline D\subset B_R\quad\text{for every }D\in\mathcal F(F). \tag{C2}
\]
Every such member has the same field as \(U_0\) on and outside this circle, since a neighborhood of that region is in the unbounded common component. The bound does not use a preassigned diameter bound for the family.

## 4. A finite graph for one fixed actual exterior field

Fix any member \(D\). Let \(u=\operatorname{Re}U_D\). Along \(x=tJd\) at sufficiently large \(t\), \(p(x)=1\) and \(s_D(x)\to0\); hence \(u\not\equiv0\). The graph below carries zeros of one real phase only. A competing wall must still be a zero wall for the entire complex field; using a larger real zero set only enlarges the finite collection of possible labels.

### 4.1 Boundary fan with uniform angular endpoint control

At a wall point take a smooth normal chart \(\Psi(s,t)\), \(t\ge0\) on the fluid side, whose derivative at the origin is orthonormal. Put
\[
 f(s,t)=u(\Psi(s,t)).
\]
The identity \(f(s,0)=0\) implies the exact smooth division
\[
 f(s,t)=t\,g(s,t),\qquad
 g(s,t)=\int_0^1\partial_tf(s,\lambda t)\,d\lambda.       \tag{N1}
\]
By (B6), the first homogeneous term of \(f\) is \(P_m=c\operatorname{Im}(s+it)^m\). Smooth coordinate changes with this orthonormal first derivative do not alter that first term. Thus
\[
 g(s,t)=Q_{m-1}(s,t)+O(r^m),\qquad Q_{m-1}=P_m/t,
\]
with the corresponding derivative estimates, where \(r^2=s^2+t^2\). The quotient \(Q_{m-1}\) is a polynomial. The remainder estimate is made for this smooth \(g\), not by dividing a Taylor remainder by a small \(t\).

For \(0\le\theta\le\pi\), define
\[
 B(r,\theta)=r^{1-m}g(r\cos\theta,r\sin\theta)
 =q_m(\theta)+O(r),\qquad
 q_m(\theta)=c\frac{\sin(m\theta)}{\sin\theta}.          \tag{N2}
\]
The error is uniform in the angular \(C^1\) norm, including the endpoints. Taylor's integral remainder also makes \(B\) smooth in the one-sided radial variable at zero. The endpoint values are
\[
 q_m(0)=cm,\qquad q_m(\pi)=(-1)^{m-1}cm,
\]
so fixed endpoint intervals are zero-free for all sufficiently small radii.

The interior zeros are exactly \(\theta_j=j\pi/m\), \(1\le j<m\), and
\[
 q_m'(\theta_j)=\frac{cm(-1)^j}{\sin(j\pi/m)}\ne0.
\]
Choose disjoint small intervals about these zeros, with nonzero derivative of fixed sign on each and opposite function signs at their endpoints. Uniform \(C^1\) closeness preserves these properties for small \(r\). Every such interval contains exactly one zero \(\theta_j(r)\), while the compact complement has none. The implicit-function theorem gives a branch \(\theta_j(r)\), smooth for positive \(r\) and extending to its limiting angle at zero.

Consequently every nearby exterior zero lies on exactly one of the actual arcs
\[
 r\longmapsto\Psi(r\cos\theta_j(r),r\sin\theta_j(r)),
 \quad 0<r<\rho.                                     \tag{N3}
\]
There are no other zeros in a thin tangent region, no extra branch between these arcs, and no arbitrarily small detached loop. At an interior point of one of these branches,
\[
 \partial_\theta f
   =t\,\partial_\theta g
   =r^m\sin\theta_j(r)\,[q_m'(\theta_j(r))+O(r)]\ne0.
\]
Thus \(\nabla u\ne0\) there. For \(m=1\), the list of interior arcs is empty.

On the wall,
\[
 \partial_tf(s,0)=cm\,s^{m-1}+O(|s|^m).               \tag{N4}
\]
At a zero of the real normal derivative this expression is nonzero for all sufficiently small nonzero \(s\). Every such zero is therefore isolated. The zero set is closed on the compact wall, hence finite. Complex normal zeros are retained: they are a subset of these real normal zeros, not removed by assumption.

### 4.2 Interior critical points and the artificial circle

At an interior nodal point, analyticity and nontriviality give a first nonzero homogeneous harmonic polynomial
\[
 r^\ell(A\cos(\ell\theta)+B\sin(\ell\theta)),\qquad A^2+B^2>0.
\]
Its \(2\ell\) angular zeros are simple. The same angular argument, without normal division, produces exactly \(2\ell\) regular radial half-branches in a small punctured disk. Thus an interior critical zero is isolated, and there is no other critical zero in a sufficiently small punctured neighborhood.

At a boundary point, §4.1 supplies a neighborhood without interior critical zeros. At a point of the artificial circle \(C_R\), the field is analytic on both sides of the circle, since \(\overline D\subset B_R\). A critical-zero sequence in the compact region cannot accumulate at a nonzero point, at a regular zero, at an interior critical zero, at the wall, or at the circle. These alternatives exhaust the closure, so there are finitely many interior critical zeros.

The function \(\theta\mapsto u(R\theta)\) is real analytic on \(S^1\). At either direction with \(d\cdot\theta=0\), \(p(R\theta)=1\) and the common scattered field has modulus below \(1/2\), so \(u(R\theta)>1/2\). Hence the circle restriction is not identically zero and has finitely many zeros. This includes tangencies. No transversality of the artificial circle is needed. Analyticity also excludes an entire arc of the circle from lying in the nodal set, since that would make its restriction identically zero.

### 4.3 From the local fans to finitely many edges

Consider the compact nodal set
\[
 Z_D=\{x\in\overline{B_R\setminus\overline D}:u(x)=0\}.
\]
Its relevant vertices comprise the finitely many critical wall zeros, interior critical zeros, and circle intersections. Choose disjoint small local fan neighborhoods of these points. The radial parametrizations allow their boundaries to cut each incident branch only finitely many times. At circle intersections the surrounding analytic fan and the isolated analytic circle intersections give the same finite-cut property.

Away from those neighborhoods, the remaining nodal set is compact and regular. At regular wall points it is just the wall locally, because (N1) has nonzero \(g\); at interior points it is a single implicit-function arc. With the finitely many cut endpoints retained as boundaries, the remainder is a compact one-dimensional manifold with boundary. It has a finite cover by connected interval or half-interval charts. Each component contains at least one such chart, and a connected chart lies in only one component, so it has finitely many components.

Adding back finitely many finite-valence fans gives a finite graph. Components that are regular closed loops without a vertex can be subdivided by one marked point each; there are only finitely many of them. Let \(\mathcal E_D\) denote the regular open edges lying in \(G_D\cap B_R\), and \(e_D=\#\mathcal E_D<\infty\). The original wall is not counted as a competing exterior edge. The circle serves only to truncate the graph.

This construction establishes actual branches and finite components, not merely finitely many asymptotic directions. It makes no assertion about a finite graph for arbitrary hidden intersections of two different walls.

## 5. Tangential exclusion and the possibly hidden common germ

### 5.1 The local tangential zero-graph exclusion

Put one wall at \(y=f(s)\), with fluid above, \(f(0)=f'(0)=0\). Let \(h\) be a nonzero real Helmholtz solution on that side, smooth to the wall and zero there, and let its first polynomial be \(P_m\). Suppose another smooth graph \(y=g(s)\), \(g(0)=g'(0)=0\), has
\[
 g(s)>f(s),\qquad h(s,g(s))=0
\]
on an open set of parameters accumulating at zero.

Take a smooth extension \(\widetilde h\) only to define a smooth function of all nearby \(s\):
\[
 H(s)=\int_0^1
 \partial_y\widetilde h(s,f(s)+t(g(s)-f(s)))\,dt.
\]
On each of the positive-gap intervals the whole vertical segment is in actual closed fluid, so
\[
 0=h(s,g(s))-h(s,f(s))=(g(s)-f(s))H(s).
\]
Thus \(H=0\) on that open set. Every derivative of \(H\) vanishes there, and continuity at an accumulation point gives \(H^{(j)}(0)=0\) for every \(j\).

Since \(f,g=O(s^2)\), the degree \(m-1\) term of \(H\) is \(\partial_yP_m(s,0)\). Terms with a positive power of the substituted height have higher degree in \(s\); the Taylor remainder has the same property. Hence flatness of \(H\) would give
\[
 P_m(s,0)=0,\qquad \partial_yP_m(s,0)=0.
\]
Writing \(P_m=\sum_a y^ap_a(s)\), harmonicity gives
\[
 (a+2)(a+1)p_{a+2}=-p_a''.
\]
The first two coefficients vanish, so every coefficient vanishes. This contradicts \(P_m\ne0\). Equivalently, (B6) gives \(\partial_yP_m(s,0)=cm\,s^{m-1}\ne0\).

This is the exact local calculation supplied in the exposed-geometry foundation. The only place the extension enters is naming jets; it has not supplied a physical field inside material.

### 5.2 Full-wall propagation from a local common field germ

Let \(D_1,D_2\) have their original smooth connected Jordan walls and connected exteriors. More generally than the actual scattering fields, let each carry a nonzero Helmholtz field smooth to its full zero wall, with the finite-order property just proved for its nonzero real phases.

Suppose their walls coincide on an open arc with the same material side, and their fields coincide on a fluid-side open collar. The collar need not belong to \(E_{12}\).

Let \(C\subset\Gamma_1\) be the set of points with a neighborhood possessing this same-side wall coincidence and equal fluid germ. It is nonempty and relatively open. For \(x_n\in C\), \(x_n\to x\in\Gamma_1\), closedness of \(\Gamma_2\) implies \(x\in\Gamma_2\). The material normals agree at every \(x_n\); their continuity gives agreement at \(x\).

Choose local coordinates in which both fluid sides are above graphs \(f_1,f_2\), with common value and derivative zero at \(s=0\). Shrinking the chart if needed, choose a common top \(b\) above both graphs. Then
\[
 O_{\rm loc}=\{(s,y):|s|<a,\ \max(f_1(s),f_2(s))<y<b\}
\]
is connected. For example, a horizontal line sufficiently close to its top connects the vertical segments above every parameter value. The set lies in both actual exteriors and contains a nonempty subset of the equal collar near some \(x_n\). UCP applies to the difference of the two fields on this actual connected open set, giving equality throughout \(O_{\rm loc}\).

If \(f_2>f_1\) on intervals accumulating at zero, take a limit to the second wall from this local upper region. The first field is defined at these second-wall points, which lie in its genuine fluid, and it is zero there. Choose a nonzero real phase of this field and apply §5.1 to obtain a contradiction. If \(f_1>f_2\) accumulates, exchange the fields. If the graphs do not agree on any neighborhood of zero, one of these two strict inequalities has such an accumulating open set. Thus they agree locally. Their common fluid collar is already in \(O_{\rm loc}\), where equality has been established, so \(x\in C\).

Therefore \(C\) is also relatively closed. Connectedness of \(\Gamma_1\) gives \(C=\Gamma_1\). It follows that \(\Gamma_1\subset\Gamma_2\), with local equality at every point. This subset is open in \(\Gamma_2\) and closed by compactness. Connectedness of \(\Gamma_2\) gives equality of the full walls. Both materials are their Jordan curves' bounded interiors, so \(D_1=D_2\).

The distinction from the older exposed-geometry statement matters: the older open/closed set included accessibility from infinity. Here equality is propagated on \(O_{\rm loc}\) using an actual local germ. It neither assumes nor proves equality on all bounded common-fluid components.

### 5.3 Weak containment cannot have touching walls unless the members coincide

Suppose same-data members satisfy \(\overline{D'}\subset\overline D\). Then \(G_D\subset G_{D'}\); equality at infinity propagates to all connected \(G_D\). Assume their walls touch at \(x\). Smooth one-sided containment forces the tangent lines and material normals to agree there. In graph coordinates with fluid above,
\[
 f_{\rm outer}(s)\ge f_{\rm inner}(s).
\]
At any positive-gap point the outer wall is in the true fluid of \(D'\). Equality from \(G_D\), followed by its boundary limit, makes \(U_{D'}=0\) on this outer graph.

If positive gaps accumulate at the contact, §5.1 contradicts boundary finite order for a nonzero real phase of \(U_{D'}\). Thus the walls agree on an open neighborhood of the contact. They also have equal fields on its common fluid collar, as already known from \(G_D\). Section 5.2 now implies \(D'=D\).

Consequently, for distinct same-data members,
\[
 \overline{D'}\subset\overline D
 \quad\Longrightarrow\quad
 \overline{D'}\subset D.                              \tag{T1}
\]
Compactness then gives positive separation of the two full walls. The annulus used later is genuinely smooth and separated; touching differences have not been treated as annuli.

## 6. Whole regular edges and the noncontained-member bound

Fix \(D\in\mathcal F(F)\) and its finite graph. Take \(D'\in\mathcal F(F)\) with \(\overline{D'}\not\subset\overline D\). Since \(G_D\) is open and \(D'\) is dense in its closure, \(D'\cap G_D\) contains an interior point.

Choose a path in the connected open \(G_D\) from a point beyond all materials to a point of \(D'\cap G_D\). Take its first meeting \(y\) with the closed set \(\overline{D'}\). This first contact exists by continuity, is on \(\Gamma_{D'}\), and still lies in \(G_D\), because the entire path lies there. The preceding path is in \(G_D\cap G_{D'}\) and joins infinity, so it lies in \(E_{D,D'}\).

Choose a sufficiently small smooth graph neighborhood of \(y\) contained entirely in \(G_D\). Its \(D'\)-fluid half-neighborhood is connected and contains points of that preceding path. Thus it belongs to \(E_{D,D'}\). Equality of the actual fields there gives \(U_D=0\) on its competing wall arc. Since there are only finitely many critical zeros in \(G_D\cap B_R\), the arc contains a regular subarc of an edge \(e\in\mathcal E_D\).

For this edge define
\[
 C_e=\{x\in e:\text{ locally }\Gamma_{D'}=e
 \text{ and the }D'\text{-fluid collar lies in }E_{D,D'}\}.
\]
It is nonempty and relatively open. Let \(x_n\in C_e\) tend to \(y\in e\). The competing wall is closed, so \(y\in\Gamma_{D'}\). There is a small neighborhood of \(y\), contained in \(G_D\), in which the real zero set of \(u\) is a unique regular implicit-function arc. Make the competing wall a graph in a still smaller neighborhood. Its local fluid side is connected and intersects an accessible collar from some nearby \(x_n\). It follows that this entire local fluid side is in \(E_{D,D'}\). Taking its wall trace shows that the competing local wall is contained in the real zero set. As both are regular one-dimensional curves, the local competing wall coincides with that unique arc. Thus \(y\in C_e\).

So \(C_e\) is closed in the connected edge \(e\), and \(C_e=e\). An arbitrary proper subinterval cannot be the entire occupancy set. Along this edge the material side is constant: a smooth one-sided wall cannot change sides while its tangent and material normal vary continuously.

Give each edge either choice of side as a label, producing \(2e_D\) oriented labels. If two members receive the same label, their walls coincide on the edge with the same material side. Near any interior point of the edge their fluid fields both equal the reference \(U_D\), because their respective collars are accessible relative to \(D\). They therefore share a same-side local field germ. The patch might be hidden for the pair of competitors, but §5.2 does not require pairwise accessibility. Hence those two materials are identical.

Each noncontained member has at least one such label. Fix an ordering of the finite label set and assign each member its first occupied label. The preceding uniqueness makes this an injection, proving
\[
 \#\{D'\in\mathcal F(F):\overline{D'}\not\subset\overline D\}
 \le2e_D.                                            \tag{E1}
\]
Normal zeros, other hidden intersections, and full complex traces have not been discarded by this counting argument.

## 7. The full annular kernel and a bounded descent

### 7.1 The actual annular field

Let \(D',D\) be distinct same-data members with \(\overline{D'}\subset D\), and set
\[
 A=D\setminus\overline{D'},\qquad v=U_{D'}|_A.
\]
Both walls are smooth and separated. The field is smooth on the closed annulus, zero on the inner wall by its original boundary condition, and zero on the outer wall by the boundary limit of equality with \(U_D\) on \(G_D\). Thus
\[
 v\in H^1_0(A;\mathbb C),\qquad Lv=0.
\]
It is nonzero. If it were zero on the nonempty open annulus, UCP in connected \(G_{D'}\) would make \(U_{D'}=0\) everywhere there, contradicting \(p+s_{D'}\) and its behavior at infinity.

There is no projection to a favored eigenfunction. The actual \(v\) may have every component permitted by the full complex Dirichlet kernel at eigenvalue \(k^2\); the following estimate uses only its equation and nonzero norm.

### 7.2 The Fourier area bound with all constants

Normalize \(\|v\|_{L^2(A)}=1\) and extend it by zero to \(\mathbb R^2\). The \(H^1_0\) condition makes this an \(H^1(\mathbb R^2)\) function, and the energy identity gives
\[
 \|\nabla v\|_{L^2(\mathbb R^2)}^2=k^2.
\]
Use
\[
 \widehat v(\xi)=\frac1{2\pi}\int_{\mathbb R^2}e^{-ix\cdot\xi}v(x)\,dx.
\]
Plancherel and Cauchy–Schwarz give respectively
\[
 \int|\widehat v|^2=1,\quad
 \int|\xi|^2|\widehat v|^2=k^2,\quad
 |\widehat v(\xi)|^2\le \frac{\|v\|_1^2}{4\pi^2}
 \le \frac{|A|}{4\pi^2}.
\]
The frequency mass outside the disk of radius \(\sqrt2k\) is at most \(1/2\). The disk has area \(2\pi k^2\). Therefore
\[
 \frac12\le\int_{|\xi|\le\sqrt2k}|\widehat v|^2
 \le\frac{|A|}{4\pi^2}\,2\pi k^2,\qquad
 |A|\ge\delta,\quad \delta=\frac{\pi}{k^2}.             \tag{A1}
\]
This bound does not need a first-eigenvalue assumption, a simple eigenvalue, a nonresonance condition, or a dimension count for the kernel.

### 7.3 Finite choice produces an actual minimal member

Starting at any actual \(D_0\), choose a distinct strictly contained fiber member whenever one exists. If \(N\) such choices have been made,
\[
 \overline{D_{j+1}}\subset D_j,\qquad
 A_j=D_j\setminus\overline{D_{j+1}}.
\]
The open annuli are pairwise disjoint and all lie in \(D_0\). Hence the independent finite upper bound
\[
 N\delta\le\sum_{j=0}^{N-1}|A_j|\le |D_0|<\infty       \tag{A2}
\]
holds. The finiteness of \(|D_0|\) follows already from its original boundedness; alternatively \(|D_0|<\pi R^2\).

If no minimal member were reached, one could make a finite number of choices exceeding \(|D_0|/\delta\), contradicting (A2). Thus some actual member \(D_{\min}\) has no distinct fiber member strictly contained in it. This is a bounded finite descent, not an assertion about existence of a smooth limit. No compactness, closedness, or continuity of the fiber in a Hausdorff topology is used.

By (T1), a distinct member weakly contained in \(\overline{D_{\min}}\) would also be strictly contained. Such a member does not exist. Consequently every remaining member is one of the noncontained members counted in (E1).

## 8. Separate check of the conditional closed-loop calculation

This section audits frozen §9. It is not a dependency required to establish finiteness and does not upgrade that conclusion.

### 8.1 Conditional physical realization with the same input

Assume exactly the stated condition: one actual member \(D_0\) has a smooth Jordan curve \(\Sigma\) in its true exterior, the entire complex field \(U_0\) vanishes on \(\Sigma\), and the bounded Jordan interior \(D_\Sigma\) strictly contains \(\overline D_0\).

Restriction of \(U_0\) to \(G_\Sigma\) satisfies the original equation, the complete zero trace on \(\Sigma\), and the same decomposition \(p+s_0\) with outgoing scattered part. Exterior uniqueness therefore implies
\[
 U_{D_\Sigma}=U_0|_{G_\Sigma},\qquad F_{D_\Sigma}=F_{D_0}.
\]
The quantity \(q_\Sigma=\partial_{\nu_\Sigma}U_0|_\Sigma\) is consequently that conditional member's actual density. Nothing here chooses a free loading or proves the condition occurs.

### 8.2 Zero extension, full layers, and all signs

Let \(W_D\) be \(U_D\) in fluid and zero in material. Its zero trace makes \(W_D\in H^1_{\mathrm{loc}}\). For a compactly supported smooth test \(\phi\), integration by parts in the exterior gives
\[
 \langle LW_D,\phi\rangle
 =\int_{G_D}U_D L\phi
 =\int_{\Gamma_D}q_D\phi,
\]
because the exterior region's normal on the material wall is \(-\nu_D\). Therefore \(LW_D=q_D\delta_{\Gamma_D}\).

Use the whole fundamental solution
\[
 \Phi_k(x,y)=\frac i4H_0^{(1)}(k|x-y|),\qquad L\Phi_k=-\delta_y,
 \qquad S_\Gamma q=\int_\Gamma\Phi_k(\cdot,y)q(y)\,ds_y.
\]
Then \(L(S_\Gamma q)=-q\delta_\Gamma\). The field \(W_D-p+S_{\Gamma_D}q_D\) is a globally homogeneous distributional Helmholtz solution and is outgoing outside a large ball. Global regularity followed by outgoing uniqueness and UCP gives
\[
 W_D=p-S_{\Gamma_D}q_D.                              \tag{S1}
\]
This retains all regular as well as singular terms in the Hankel kernel.

Put \(A=D_\Sigma\setminus\overline D_0\). Direct comparison of the two zero extensions gives
\[
 W_0-W_\Sigma=U_0\mathbf1_A.
\]
The annular outward normals are \(-\nu_0\) on \(\Gamma_0\) and \(\nu_\Sigma\) on \(\Sigma\). For a zero-trace annular function, its zero-extension source is \(-\partial_nU_0\) on each wall. Hence
\[
 L(U_0\mathbf1_A)=q_0\delta_{\Gamma_0}-q_\Sigma\delta_\Sigma. \tag{S2}
\]
Subtracting (S1),
\[
 S_\Sigma q_\Sigma-S_{\Gamma_0}q_0
 =\begin{cases}
 U_0,&x\in A,\\
 0,&x\in D_0\text{ or }G_\Sigma.
 \end{cases}                                         \tag{S3}
\]
The traces are continuous and zero on both walls; their normal jumps are exactly (S2). In particular,
\[
 S_\Sigma q_\Sigma=p\ \text{in }D_\Sigma,\qquad
 S_{\Gamma_0}q_0=p-U_0\ \text{in }A.
\]
The annular \(U_0\) cannot be identically zero by UCP in connected \(G_0\) and the original behavior at infinity. Its full resonant content has not been removed.

### 8.3 Bilinear source moments and the Hankel normalization

Testing (S2) gives, for every smooth \(\phi\) on a neighborhood of the closed annulus,
\[
 \int_{\Gamma_0}q_0\phi-\int_\Sigma q_\Sigma\phi
 =\int_AU_0L\phi.                                    \tag{S4}
\]
One can multiply \(\phi\) by a cutoff equal to one near the closed annulus to justify this directly as a distributional test. The pairing in (S4) is bilinear; no conjugation is implicit.

The Hankel asymptotic
\[
 H_0^{(1)}(kr)\sim\sqrt{\frac2{\pi kr}}e^{i(kr-\pi/4)}
\]
gives \(\Phi_k\sim c_kr^{-1/2}e^{ikr}e^{-ik\theta\cdot y}\) for bounded source \(y\). Thus (S1) yields the original sign and normalization
\[
 F_D(\theta)=-\int_{\Gamma_D}e^{-ik\theta\cdot y}q_D(y)\,ds_y.
\]
Taking \(\phi=\bar p\) in (S4) therefore gives
\[
 \int_{\Gamma_0}q_0\bar p
 =\int_\Sigma q_\Sigma\bar p
 =-F(d).                                             \tag{S5}
\]

For completeness the optical constant can be checked without inheriting the source foundation's label. Let \(v\) be an outgoing homogeneous field in the same exterior with wall traces \(f=v|_\Gamma\), \(g=\partial_\nu v|_\Gamma\), and far field \(F_v\). Its complete exterior representation gives
\[
 F_v(\theta)=\int_\Gamma[-ik(\theta\cdot\nu)f-g]e^{-ik\theta\cdot y}\,ds_y.
\]
Green's identity with \(\bar p\) on the exterior truncated by \(C_R\) consequently gives
\[
 \int_{C_R}(\bar p\,\partial_rv-v\partial_r\bar p)=-F_v(d).
\]
The outgoing-outgoing term has limit
\[
 \lim_{R\to\infty}\int_{C_R}
       (\bar s\,\partial_rv-v\partial_r\bar s)
 =2ik|c_k|^2\int_{S^1}F_v\bar F
 =\frac{i}{4\pi}\int_{S^1}F_v\bar F.
\]
Since \(U=0\) and \(\partial_\nu U=q\) on the original wall, Green's identity with \(\bar U\) gives
\[
 \int_\Gamma f\bar q
 =F_v(d)-\frac{i}{4\pi}\int_{S^1}F_v\bar F.           \tag{S6}
\]
For \(v=s\), \(f=-p\), the left side is \(\overline{F(d)}\). Hence
\[
 \operatorname{Im}F(d)=\frac1{8\pi}\|F\|_{L^2(S^1)}^2.
\]
For a nonempty original material \(F\ne0\): otherwise Rellich and connected-exterior UCP give \(s=0\), and its complete wall would force \(p=0\), impossible. Thus the two moments in (S5) are the same nonzero quantity. The annular outward normal sign has not turned them into opposite quantities.

### 8.4 The forcing in weighted plane-wave tests remains

For an arbitrary smooth mathematical multiplier \(h\),
\[
 L(\bar ph)=\bar p(\Delta h-2ikd\cdot\nabla h),\qquad
 L(ph)=p(\Delta h+2ikd\cdot\nabla h).
\]
Using the first in (S4),
\[
 \int_{\Gamma_0}q_0\bar ph-\int_\Sigma q_\Sigma\bar ph
 =\int_AU_0\bar p(\Delta h-2ikd\cdot\nabla h).
\]
For \(h=(x-o)\cdot d\), the right side is \(-2ik\int_AU_0\bar p\). The corresponding \(ph\) test has the positive transport sign. Neither right side is forced to vanish by finiteness of the nodal graph. All actual source terms and both complete walls remain in these equations.

Thus the conditional source calculation is correct and has the stated limitation. It cannot contradict a hypothetical complete complex zero loop merely by reusing source identities that the restricted actual solution already satisfies.

## 9. The scoped finite-fiber theorem and completed proof

**Statement.** Fix any original \(k>0\) and \(d\in S^1\), and use only the coefficient-one incident wave \(p=e^{ikd\cdot x}\). Among all nonempty bounded connected planar materials whose complete boundary is a connected compact embedded one-sided \(C^\infty\) curve and whose own exterior is connected, define
\[
 \mathcal F(F)=\{D:F_D(\theta;d,k)=F(\theta)\text{ for the complete complex far field}\}.
\]
For every \(F\), this set is finite, including the possibility that it is empty. If it is nonempty, there is an actual inclusion-minimal member \(D_{\min}\). For a common enclosing radius obtained from an actual member and the finite regular exterior nodal-edge count described above,
\[
 \#\mathcal F(F)\le1+2e_{D_{\min}}<\infty.
\]
No distance, size, convexity, analyticity, star-shapedness, finite-intersection, nonresonance, simple-spectrum, extra-incident-wave, multifrequency, or full-DtN hypothesis is added.

**Proof.** The empty case is immediate. Otherwise §3 supplies a ball containing the closure of every actual member. Section 2 supplies boundary finite order, and §4 constructs a finite nodal graph for any fixed actual member using that ball. Section 5 proves common-germ propagation and upgrades distinct weak containment to strict separation. Section 6 therefore bounds by \(2e_D\) the members not contained in a fixed \(D\). Section 7 obtains an actual inclusion-minimal member by the positive annular area cost and the independent finite area bound on a descending chain. Every other member is noncontained relative to this minimal member, so §6 gives the displayed bound. No family limit is taken. This proves the exact partial theorem.

## 10. Audit outcome, limitations, and reproducibility

First invalid or unsupported line in the reviewed §§2–7 proof: **none found**. The separate §9 source and radiation calculation also has no defect found. No extra condition was needed. The full boundary-frequency proof supplied is sufficient; no unseen historical ancestor is required to fill a step in the reconstruction above.

This review has not established:

- a bound by one, or the nonexistence of a second isolated original material;
- a uniform computable cardinality bound from \(k,R\) alone;
- the historical or literature novelty of the finite-fiber argument;
- independent acceptance of unsupplied author drafts mentioned in frozen §1;
- the external attribution and complete external theorem wording in frozen §8;
- unrelated radiation-Gram results from the supplied source foundation;
- completion of CB2D, N2, X2, X0, M, or the overall round.

The first open arrow for the original uniqueness target is precisely: finite actual fiber implies at most one actual original material. Section 8 explains why the tested annular source identities do not furnish it.

To reproduce this review, verify the frozen-input hashes in the reading ledger; rederive (B1)–(B5), including the shifted-center normal sign; check the angular endpoint and derivative controls in (N1)–(N4); track each UCP call's actual connected domain in §§3, 5, and 6; verify both bounds (A1)–(A2); and recompute (S1)–(S6) with the original Hankel coefficient. These are exact hand derivations. No numerical claim, truncated modal calculation, memory/search API success, formal proof-assistant result, or whole-problem verifier result is asserted.

Terminal project verdict: **CHECKPOINT**. The requested bounded review stage is complete and is ready for coordinator adjudication.
