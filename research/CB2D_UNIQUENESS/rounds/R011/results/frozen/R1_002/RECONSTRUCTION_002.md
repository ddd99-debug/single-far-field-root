# R1_002: independent reconstruction of the frozen X0 count, spectrum, and area chain

Terminal verdict: **CHECKPOINT**.

This is a fresh nonauthor scoped reconstruction of `input/frozen/A_001/PERSONAL_DERIVATION_001.md`, principally sections 5–7, together with their actual original-problem prerequisites. It is not a whole-problem verification, a full-X0 reconstruction, or an acceptance of all A001 calculations. The original author argument was read before this reconstruction was developed. No mathematical repair or new hypothesis is required for the scoped conclusions below; reviewer expansions of compressed steps are identified explicitly in section 12. Those expansions have not themselves received a further independent review.

Problem: `cb2d/CB2D-R001-20261016`. Activation: `CB2D-R011-20261019T112534Z-f3360c5e`. T0: `2026-10-19T11:25:34Z`. HARD_END: `2026-10-19T17:25:34Z`. Role: fresh nonauthor R1_002, `RH_MODE=RETHLAS_ONLY`, supplied-file visibility only. Requested model/effort: `gpt-6-astra/ultra`; actual backend weights UNKNOWN. The stage does not reset or end the round.

The actual frozen author proof SHA256 is `f995fb4e282e81262a6b88f55e41558d67a7f1c70dba50eee1adf3000960f131`, with 32152 bytes. The frozen manifest SHA256 is `2f602f72e31a0d87ae42f72a6a7d4d27e8f1086f7f74f1fbbdcd0f12d4b2598d`. All 15 listed payloads were verified before reading the author proof; no unlisted payload was present. The immutable first report and JSON ledgers give the exact hash inventory and actual creation times.

## 1. Exact hypotheses and dependency boundary

Fix the original physical number $k>0$ and direction $d\in S^1$ before choosing the obstacles. The only incident field is $p(x)=e^{ikd\cdot x}$, with coefficient exactly one. Each $D_j$ is a nonempty bounded connected open subset of $\mathbb R^2$ with connected compact embedded one-sided $C^\infty$ boundary $\Gamma_j$ and connected own exterior $G_j=\mathbb R^2\setminus\overline{D_j}$. A connected compact embedded boundary component is a smooth Jordan curve. The material lies on its bounded side: its membership is locally constant off the boundary, its connectedness selects a side, and its boundedness excludes the unbounded side. Thus $D_j$ is exactly its Jordan interior. No assertion that the planar exterior is simply connected is needed.

The actual field $U_j=p+s_j$ satisfies $(\Delta+k^2)U_j=0$ on $G_j$, zero trace on the whole $\Gamma_j$, and the original two-dimensional outgoing condition on $s_j$. The full complex far fields agree for every observation direction, in the supplied normalization
\[
s_j(r\theta)=\frac{e^{i\pi/4}e^{ikr}}{\sqrt{8\pi kr}}F_j(\theta)+O(r^{-3/2}).
\]
The pair is distinct and nonnested: neither material contains the other. Let $E$ be the unbounded component of $G_1\cap G_2$. The extra branch hypothesis X0 is exactly $G_1\cap G_2=E$. Define
\[
K=\mathbb R^2\setminus E,\qquad \Omega=\operatorname{int}K=\mathbb R^2\setminus\overline E,
\quad X=\Gamma_1\cap\Gamma_2\cap\partial E,\qquad Q_j=\Omega\setminus\overline{D_j}.
\]
These definitions are the author's definitions. In particular, $Q_j$ is the complete active set for the own physical field, including any hidden common fluid when X0 is not imposed. It is not a collection obtained by deleting another wall or a source sheet.

The analytic foundation is limited to these standard precise inputs, also declared in the supplied R001 proofs:

* Smooth Dirichlet boundary regularity: a Helmholtz solution for the given smooth obstacle and smooth incident wave is smooth up to each own boundary from the fluid side, with bounded derivatives on compact pieces of the closed exterior.
* Interior regularity and UCP: a weak solution of $(\Delta+k^2)h=0$ is smooth and real analytic in its open domain; if it vanishes on a nonempty open subset of a connected domain, it vanishes throughout that domain. The constant-coefficient analyticity can also be obtained by the harmonic lift $e^{kt}h(x)$.
* Two-dimensional Rellich uniqueness: an outgoing homogeneous exterior Helmholtz field with zero full far field is zero in the unbounded exterior component. Interior UCP then propagates through the connected domain on which that difference is actually defined.
* Jordan separation and the crosscut form proved in section 5 below. No conclusion about intersection topology is included among the assumptions.
* For a bounded Lipschitz domain, $H^1_0$ is the kernel of the Sobolev trace and the closure of $C_c^\infty$; its embedding into $L^2$ is compact. The Dirichlet form has a complete orthonormal eigenbasis, with positive eigenvalues tending to infinity, counted with finite multiplicity, and the form expansion is valid on $H^1_0$.
* Plancherel, Bessel's inequality, and the strong interior minimum principle for a nonnegative superharmonic function. The area bound and first-eigenvalue simplicity are proved below rather than imported as additional specialized results.

These are the explicitly scoped classical foundation, not new source rigidity or formal proof certificates. No external paper is silently imported. The supplied local finite-order proof is reconstructed in section 3; its historical C033 source is not separately supplied or claimed read. The alternative B Carleman proof, old pde/physics first reports, and unrelated R010 proofs are not dependencies of this reconstruction.

## 2. Physical data, actual sources, and independence of the two real phases

### 2.1 What identical far fields actually imply

The difference $s_1-s_2$ is outgoing and has zero far field on $E$, hence is zero there by Rellich and UCP. Thus $U_1=U_2$ on $E$, initially nowhere else. X0 permits gluing on the actual open cover $O=G_1\cup G_2$, because its whole overlap is then $E$. This gives $V=U_j$ on $G_j$ and
\[
O=\mathbb R^2\setminus(\overline{D_1}\cap\overline{D_2}).
\]
It does not fill the material intersection and does not assert that this intersection is a smooth obstacle or has connected interior.

### 2.2 Two phases are independent before any cell spectral assertion

Let $C$ be any nonempty open subset of $G_j$. Suppose
\[
a\operatorname{Re}U_j+b\operatorname{Im}U_j=0\quad\hbox{on }C,
\qquad a,b\in\mathbb R.
\]
The left side is a real Helmholtz solution on the connected own exterior. UCP makes it zero on all of $G_j$. Choose a fixed unit vector $e\perp d$. For every real $t$, points $x=t d+R e$ belong to $G_j$ for all sufficiently large $R$. The original outgoing asymptotics imply $s_j(x)\to0$. Since $d\cdot x=t$, it follows that
\[
a\cos(kt)+b\sin(kt)=0\quad\hbox{for every }t\in\mathbb R.
\]
Taking $t=0$ and $t=\pi/(2k)$ gives $a=b=0$. In particular, each real phase is nonzero on every open subset, and the complex actual field cannot vanish on an open subset.

This is the original source-to-two-phase mechanism in R001 `ACTIVE_FILLED_CELLS.md` lines 77–87, made explicit. It uses the same $k,d,p$ at different spatial points, not different incident directions or frequencies. It precedes and does not assume any spectral multiplicity, phase energy, vortex statement, optical inequality, or adjustable density. Normal derivative zeros do not enter this argument.

### 2.3 Source retention screening

For a smooth own wall, the zero extension $W_j=U_j$ on $G_j$, $0$ on $D_j$, belongs to $H^1_{\mathrm{loc}}$. Testing against a compactly supported smooth function and integrating twice on the fluid side gives
\[
(\Delta+k^2)W_j=q_j\delta_{\Gamma_j},\qquad q_j=\partial_{\nu_j}U_j.
\]
The sign is positive because the outward normal of the fluid at the inner boundary is $-\nu_j$ and the Dirichlet trace is zero. With $(\Delta+k^2)\Phi_k=-\delta$, the representation is $W_j=p-S_jq_j$. This follows by applying the operator and then entire outgoing uniqueness to the difference; it is not a declaration that $W_j$ is source-free across the wall. The large-distance Hankel coefficient gives exactly $F_j(\theta)=-\int e^{-ik\theta\cdot y}q_j(y)\,ds_y$ in the stated normalization.

After the geometry in section 4 has been obtained, the same weak construction applies to the finite Lipschitz envelope with its actual field on $E$ and zero value inside. Its conormal trace is the original $q_j$ on each exposed edge. Finite vertices have no added point source; the field and its gradient have bounded own-side limits. Write that extension as $W_*=p-S\lambda_*$ and put
\[
Z=W_1+W_2-W_*,\qquad \Sigma=q_1\delta_{\Gamma_1}+q_2\delta_{\Gamma_2}-\lambda_*.
\]
Then $LZ=\Sigma$ and $Z=p-S\Sigma$. The incident coefficient is $1+1-1=1$, and the far field is $F+F-F=F$. This distributional definition includes every buried contact and coincident contribution, even without a finite decomposition of buried coincidences into arcs. Opposite normals alone do not cancel the two actual densities. Under X0, direct regionwise evaluation gives $Z=V$ on $O$, and zero on the material intersection. This is an inhomogeneous distributional extension, not homogeneous filling.

For the normalization check in the supplied `ROOT_FULL_SOURCE_RADIATION_001.md` lines 54–71, the outgoing cross flux is $i(4\pi)^{-1}\int F_v\overline F$. Its complete Green identity with $v=s$, boundary value $-p$, gives
\[
\overline{F(d)}=F(d)-\frac{i}{4\pi}\|F\|_2^2,
\quad \operatorname{Im}F(d)=\frac{\|F\|_2^2}{8\pi}.
\]
Moreover $F\ne0$: otherwise Rellich gives $s_j=0$ in the own exterior and the wall condition would force the nowhere-zero plane wave to vanish. Consequently
\[
\operatorname{Im}\langle\Sigma,\overline p\rangle=-\frac{\|F\|_2^2}{8\pi}<0.
\]
This screens the author's source bookkeeping. No source is removed or selected freely. The optical identity and the rest of the R001 radiation-Gram theorem are not needed for sections 5–10 below. No new pointwise source inequality is claimed.

## 3. Reconstruction of the supplied smooth-wall finite-order proof

Dependency: R001 `math/C/BOUNDARY_ORDER_AND_TRANSFER.md`, especially lines 15–85. This is the actual bearing proof, not its acceptance label or the unprovided historical C033 text.

### Statement

A nonzero real Helmholtz solution, smooth up to a $C^\infty$ Dirichlet wall from one side and zero on that wall, has a finite nonzero boundary Taylor order. Its first nonzero homogeneous polynomial is harmonic and vanishes on the tangent line. No analytic wall or nonzero normal derivative is assumed.

### Weighted harmonic proof

First let $v$ be harmonic and smooth to the zero wall in an $n$-dimensional chart $O=\{x_n>f(x')\}$, where $f(0)=Df(0)=0$ and $\|D^2f\|\le M$. It does not vanish on an interior open set. Set $z=x-y$, $w=s^2-|z|^2$, and integrate on $O\cap B_s(y)$:
\[
H=\int v^2w,\quad I=\int|\nabla v|^2w^2,\quad J=\int(z\cdot\nabla v)^2w.
\]
Here $H>0$. The wall contribution to the first integration vanishes because $v=0$, and the spherical one because $w=0$. Integrating $\operatorname{div}(v\nabla v\,w^2)$ gives
\[
I=4\int v(z\cdot\nabla v)w.
\]
Next $\operatorname{div}(zv^2w)$ integrates to zero, yielding
\[
2s^2\int v^2=(n+2)H+\tfrac12 I,
\qquad H'=\frac{n+2}{s}H+\frac{I}{2s}.
\]
For $R=|\nabla v|^2z-2(z\cdot\nabla v)\nabla v$, one has $\operatorname{div}R=(n-2)|\nabla v|^2$. On the zero wall, $\nabla v$ is normal and $R\cdot\nu=-(z\cdot\nu)|\nabla v|^2$. Integrating the weighted identity gives
\[
(n-2)I=-B+4s^2\int w|\nabla v|^2-4I-8J,
\quad B=\int_{\partial O\cap B_s(y)}(z\cdot\nu)|\nabla v|^2w^2.
\]
Since $I'=4s\int w|\nabla v|^2$, this is
\[
sI'=(n+2)I+8J+B.
\]
The identities hold at regular radii and extend in the absolutely continuous integrated form. The displayed factor and boundary sign are the ones used by the original proof. Cauchy–Schwarz gives $I^2\le16HJ$, so, if $B\ge0$,
\[
N'=\left(\frac IH\right)'=\frac{B+8J}{sH}-\frac{N^2}{2s}\ge0.
\]
It follows that $\log H$ is convex as a function of $\log s$.

The wall need not be star-shaped about the boundary point. For each small $r$, take $a=Ar^2$, $y=ae_n$, with fixed $A>M+1$. At a wall point of $B_r(0)$,
\[
(x-y)\cdot\nu=\frac{x'\cdot Df-f+a}{\sqrt{1+|Df|^2}}\ge0,
\]
because $|x'\cdot Df-f|\le M|x'|^2/2$. Thus the monotonicity holds for $s\le r-a$. Put
\[
G(r)=\int_{O\cap B_r(0)}v^2(r^2-|x|^2).
\]
For two centers at distance $a$, the positive-part weights satisfy
\[
(s^2-|x-y|^2)_+\le((s+a)^2-|x|^2)_+,
\]
and also the interchanged-center version. Choose $s_1=r/4-a$, $s_2=r/2+a$, $s_3=r-a$; these are ordered and positive for sufficiently small $r$. Then
\[
H_y(s_1)\le G(r/4),\quad H_y(s_2)\ge G(r/2),\quad H_y(s_3)\le G(r).
\]
Convexity and these inequalities give
\[
\log\frac{G(r/2)}{G(r/4)}\le L(Ar)\log\frac{G(r)}{G(r/2)},
\quad L(\epsilon)=\frac{\log[(1/2+\epsilon)/(1/4-\epsilon)]}{\log[(1-\epsilon)/(1/2+\epsilon)]}.
\]
Near zero $L(0)=1$ and $0<L(\epsilon)\le1+C\epsilon$. For $r_j=2^{-j}r_0$ and $F_j=\log(G(r_j)/G(r_{j+1}))$, this implies
\[
F_{j+1}\le(1+CAr_j)F_j,\quad F_j\le F_0\exp(2CAr_0).
\]
Summation gives a polynomial lower bound $G(r)\ge c r^\beta$ with finite $\beta$. Infinite-order flatness of $v$ at zero instead gives, for every integer $N$, $G(r)\le C_N r^{2N+n+2}$, a contradiction.

### Transfer to the original two-dimensional field

For a real Helmholtz phase $h(x_1,x_2)$ use $v(x,t)=e^{kt}h(x)$. Then $\Delta_{x,t}v=0$. The original graph times a short $t$ interval is still a smooth one-sided graph with a bounded Hessian. Infinite boundary flatness of $h$ would imply that of $v$, so the preceding proof at $n=3$ applies. By section 2.2 each relevant actual real phase is nonzero on every interior open set.

A smooth extension of $h$ across the wall is used solely to name jets. The real-side PDE and derivatives extend continuously to the wall. If $P_m$ is the first nonzero homogeneous term, then $\Delta P_m=0$ (automatic for degree one), and the zero trace on a graph tangent to $y=0$ gives $P_m(s,0)=0$. Nothing asserts a physical Helmholtz continuation through solid material. This completes the finite-order prerequisite used below.

## 4. Exposed graph, Lipschitz cells, and all buried geometry

Dependencies: R001 `EXPOSED_GEOMETRY_DRAFT.md` sections 3–8 and `ACTIVE_FILLED_CELLS.md` sections 3–7, reconstructed here using section 3 rather than historical labels.

### 4.1 Tangent zero curves cannot enter the actual fluid

Let the own wall be $y=f(s)$, fluid above it, and let another smooth graph $y=g(s)$ have the same point and tangent at zero. Suppose an open set $A$ accumulates at zero, with $g>f$ and $h(s,g(s))=0$ on $A$. For any smooth extension used just for jets, define
\[
T(s)=\int_0^1\partial_y\widetilde h(s,f(s)+t(g(s)-f(s)))\,dt.
\]
On $A$ the segment is in the actual closed fluid and $0=(g-f)T(s)$, hence $T=0$. Every derivative of $T$ vanishes on $A$ and therefore at its limit point zero. But the degree $m-1$ part of $T$ is $\partial_yP_m(s,0)$. Along with $P_m(s,0)=0$, this would give zero Cauchy data on a line for a nonzero homogeneous harmonic polynomial. To see the contradiction without a new continuation theorem, write $P_m=\sum y^a p_a(s)$; $p_0=p_1=0$ and $(a+2)(a+1)p_{a+2}=-p_a''$ force all coefficients to vanish.

At a same-side exposed tangent contact, the common fluid above both graphs is connected locally and lies in $E$, since it meets $E$ arbitrarily near the contact. Equality of the actual fields there makes either protruding second graph a zero curve of the first field. The preceding argument forces the graphs to agree locally. Such same-side exposed agreement propagates along the original connected curve by an open-and-closed argument: at a limit point the normals agree, the upper common collar is in $E$, and any new separation would violate the same tangent lemma. Thus an exposed common arc would force the two complete curves, and hence their Jordan interiors, to agree.

At an opposite-side exposed tangent contact, the local common fluid consists of strips $f_1<y<f_2$. Retain just the open intervals whose strips are in $E$. Since the contact is on $\partial E$, these intervals accumulate there. On their upper edge $U_1=0$ by the $E$-side trace. The same tangent lemma gives a contradiction. This does not assume that any hidden strip belongs to $E$.

Therefore every point of $X$ for a distinct pair is transverse. The set $X$ is compact and every transverse intersection is locally isolated, so $X$ is finite. This says nothing about finiteness of the buried intersection set or all normal zeros.

### 4.2 Single Jordan envelope and nonempty exposed crossing set

On each connected arc of $\Gamma_j\setminus X$, membership in $\partial E$ is both relatively closed and relatively open. For the open direction, a point of that arc on $\partial E$ is not on the other wall, so its local common-fluid collar is connected and lies in $E$. Hence the whole arc is exposed or the whole arc is nonexposed.

At a transverse exposed crossing the two fluid sides meet in a single curved sector. Exactly one half-arc of each original wall borders that sector. The finite graph $\partial E$ thus has degree two, is locally embedded without self-crossing, and consists of disjoint piecewise smooth Jordan curves. A wholly exposed circle in the case $X=\varnothing$ is included in this statement.

The closures of the two materials cannot be disjoint under the same-data hypothesis. If they were, their common exterior would be connected (use disjoint exterior collars to detour paths around the two compact Jordan disks). The actual fields would glue on $G_1\cup G_2=\mathbb R^2$. Their glued difference from $p$ would be an entire outgoing Helmholtz solution. Green's imaginary flux and Rellich make this difference zero; the whole-wall zero trace would then force $p=0$ on a wall, impossible.

Thus $\overline{D_1}\cup\overline{D_2}$ is connected. Adding all bounded common-fluid components, each of whose closure meets this set, preserves connectedness, so $K$ is connected even if the hidden components were not initially known finite. Since $E$ is connected and unbounded, it lies on the unbounded side of each of its Jordan boundary components. Such components cannot be nested: the inner one would not be approached by $E$. The complement consists of their closed interiors, so connectedness of $K$ leaves exactly one boundary component. Consequently $\Omega$ is a bounded Jordan interior with finite smooth arcs and nonzero corner angles, hence a connected Lipschitz domain.

If $X$ were empty, this entire envelope would be one of the original curves. The other material would be contained in its Jordan interior; touching its outer wall would be an excluded exposed tangency. This contradicts nonnesting. Therefore $X\ne\varnothing$ for the pair reviewed here.

### 4.3 Complete cell boundaries and traces

At an exposed vertex choose tangent-sector angles so that
\[
E:(0,\alpha),\qquad G_1:(0,\pi),\qquad G_2:(\alpha-\pi,\alpha),\quad 0<\alpha<\pi.
\]
The two active sectors are $Q_1:(\alpha,\pi)$ and $Q_2:(\alpha+\pi,2\pi)$; each has angle $\pi-\alpha\in(0,\pi)$. The material-intersection sector is opposite $E$, with angle $\alpha$. These are tangent sectors; the smooth curved geometry is retained. No orthogonality is needed. The finite-order zero polynomial also gives the old rational-angle necessity, but its rationality is not used in the count or spectrum.

On an exposed arc of its own wall, $Q_j$ is absent locally; the interior of the envelope there is material. On an exposed arc of the other wall, $Q_j$ occupies the envelope side, and $U_j=0$ by its equality with the other field on $E$ and continuity. Every nonexposed arc of its own wall is an internal smooth boundary edge of $Q_j$, with the original zero trace. At vertices the continuous trace is zero. Another wall's buried contacts do not change this definition or add any boundary condition for $U_j$.

This gives a finite locally embedded boundary graph for $Q_j$ with a smooth half-neighborhood at ordinary points and a genuine wedge at each vertex; thus its components are Lipschitz. To see they have no holes, note that
\[
\mathbb R^2\setminus Q_j=(\mathbb R^2\setminus\Omega)\cup\overline{D_j}
\]
is connected: both sets are connected and meet along nonempty exposed original arcs. For a simple polygonal loop inside a component of $Q_j$, this connected complement contains infinity and avoids the loop, so lies on its exterior side. The bounded interior of the loop is in the same component of $Q_j$. Finite polygonal approximation and splitting at finitely many self-intersections contract any loop there. The finite boundary graph then cannot have a second boundary curve enclosing a hole. Thus every component is a bounded connected Lipschitz Jordan cell. Section 5 gives its exact count.

On a bounded cell $C\subset Q_j$, the physical field and its gradient are bounded up to the own wall, while the remaining boundary edges lie in its own fluid. Consequently $U_j\in H^1(C)$ and its entire trace is zero; the Lipschitz trace characterization gives $U_j\in H^1_0(C)$. The interior equation, first tested against $C_c^\infty(C)$ and then extended by density, is
\[
\int_C\nabla U_j\cdot\nabla\overline\phi=k^2\int_C U_j\overline\phi
\quad(\phi\in H^1_0(C)).
\]
The two real phases are independent by section 2.2. This is the precise physical basis for the spectral trial spaces below.

## 5. Arbitrary-m crosscut count, including buried contacts

This reconstructs the original Lemma 5.1 (author lines 237–249) without replacing its proof.

At each point of $X$, the local common-fluid sector makes exactly one half of a given original wall exposed and the other half nonexposed. Together with the arc classification in section 4.2, exposed and nonexposed intervals therefore alternate around the entire embedded circle $\Gamma_j$. There is an even number $|X|=2m$, $m\ge1$, with $m$ intervals of each kind. This is alternation of **exposure status**, not a claim that the whole nonexposed arc stays on one side of the other material when hidden common fluid is allowed.

Every point of $D_j$ is in $\Omega$, because a small ball contained in $D_j$ is disjoint from $E$ and its closure. Every point of $\Gamma_j$ is in $K$; if it is not on $\partial E$, it is in $\Omega$. The closure of each nonexposed interval is therefore an embedded proper crosscut of the Jordan disk $\Omega$, with its interior in $\Omega$ and its two endpoints on $\partial\Omega$. The endpoints are distinct even for $m=1$. Different crosscuts of this same wall have disjoint interiors and distinct endpoints: they are separated on the original embedded circle by nonempty exposed intervals. Nothing about contacts with the other wall can identify points of this one embedded curve.

A proper simple crosscut splits a Jordan disk into two Jordan regions: its union with either boundary subarc between its endpoints is a Jordan curve, and Jordan separation gives the two sides. Insert the $m$ crosscuts in sequence. After any number of insertions, each remaining crosscut has connected interior disjoint from all previous cuts, so that interior lies in a single complementary region. Its two endpoints, distinct from previous endpoints, lie on that region's boundary, and the new crosscut divides this Jordan region into two. Induction gives exactly $m+1$ connected regions after all cuts.

Inside $\Omega$, the only pieces of $\Gamma_j$ are these crosscuts. Furthermore
\[
\Omega\setminus\Gamma_j=D_j\,\dot\cup\,Q_j.
\]
The own material is one connected component of this set: it is connected, and a path from it to $G_j$ must cross its Jordan boundary. Hence the other $m$ regions are exactly the components of $Q_j$. Thus
\[
|\pi_0(Q_1)|=|\pi_0(Q_2)|=m.
\]
Each is a complete Jordan cell as above. This count uses no bound on the number or order of buried contacts and remains true without X0 under the previously proved same-data exposed geometry. A buried coincident piece of the other wall is not an extra cut in this single-wall argument. There is no perturbation of either material or of the measurement.

## 6. The additional X0 inclusions and the omitted open core

The placement needed by the original Theorem 6.3 is a separate use of X0, not a consequence of the count alone.

For $x\in Q_1$, there is a ball about $x$ in $G_1\cap\Omega$. If $x\in G_2$, X0 puts $x$ in $E$, impossible. If $x\in\Gamma_2$, the smooth one-sided wall has fluid points in that ball, hence points of $G_1\cap G_2=E$ inside $\Omega$, again impossible. Therefore $x\in D_2$. Similarly
\[
Q_1\subset D_2,\qquad Q_2\subset D_1,\qquad Q_1\cap Q_2=\varnothing.
\]
The last conclusion also follows because $Q_2$ is disjoint from $D_2$. These arguments do not remove a measure-zero source wall from a comparison set. Without X0 a bounded common-fluid component lies in both active sets, and the above spectral placement would fail.

At any exposed transverse vertex, the two material sides overlap in the curved open sector opposite the common-fluid sector. Its angle is $\alpha>0$, so it contains an interior point and a sufficiently small open ball $B\Subset D_1\cap D_2$. Thus one ball lies in each of $D_1,D_2,\Omega$ and is omitted by every cell. No global regularity or connectedness of the intersection is inferred.

Under X0, a transverse buried crossing is impossible: its local common-fluid sector would belong to $E$ and expose the vertex. Buried opposite-side tangencies and coincident pieces can remain. They neither identify two open cells nor change the own-wall crosscuts; trial functions on adjoining cells can have touching supports. The argument only needs disjoint open cells and an omitted open ball, not positive distances between all cell closures.

## 7. Complete spectral spaces and strict packing, including equality kernels

This reconstructs original Lemma 6.1. Let $T$ be bounded, connected, Lipschitz, and let $C_1,\ldots,C_s\subset T$ be pairwise disjoint bounded Lipschitz open domains. Suppose a nonempty ball $B\subset T\setminus\bigcup_l C_l$ exists. Write $N_<(T;\mu)$ and $N_\le(T;\mu)$ for the complete Dirichlet eigenvalue counts, with multiplicity.

For each $C_l$, take its entire real spectral space with eigenvalues at most $k^2$. If $h\in H^1_0(C_l)$, approximate it by functions in $C_c^\infty(C_l)$. Their zero extensions are in $C_c^\infty(T)$ and preserve the $H^1$ norm on the support. Hence the zero extension of $h$ is in $H^1_0(T)$, with weak gradient equal to the zero-extended gradient. No property of the union boundary or the complement of the cells is needed.

Let $S$ be the direct sum of all these zero-extended spaces. Pairwise disjoint cells give orthogonality in both the $L^2$ product and the gradient form; the finitely many Lipschitz boundaries have planar measure zero. Therefore
\[
\dim S=n=\sum_lN_\le(C_l;k^2),\qquad
a_T(w,w)=\int_T(|\nabla w|^2-k^2|w|^2)\le0\quad(w\in S).
\]
All members vanish on $B$ almost everywhere. Nothing asserts at this stage that a zero-extended cell eigenfunction solves the homogeneous ambient PDE; its interface flux is not discarded.

If $r=N_<(T;k^2)<n$, the $r$ orthogonality constraints against a complete basis of the ambient subspace below $k^2$ leave a nonzero $w\in S$. Expand $w=\sum a_\nu\psi_\nu$ in the ambient eigenbasis. Since the below-threshold coefficients vanish,
\[
a_T(w,w)=\sum_{\lambda_\nu\ge k^2}(\lambda_\nu-k^2)|a_\nu|^2\ge0.
\]
The cell inequality forces equality. All coefficients with $\lambda_\nu>k^2$ vanish; the whole equality eigenspace is retained. It follows, now legitimately, that $w$ is an ambient weak eigenfunction at $k^2$ (or is already zero if that eigenspace is empty). Interior regularity and UCP on connected $T$, applied to its zero values on $B$, give $w=0$, a contradiction. Thus
\[
N_<(T;k^2)\ge\sum_lN_\le(C_l;k^2).
\]
The strict ambient count is the central point. It is not obtained by silently replacing $\le$ by $<$ in ordinary domain monotonicity. Resonances in the cells and in $T$ are all included in the proof. Connectedness of $T$ and the omitted ball are real hypotheses; both hold in the intended applications.

## 8. Why every actual connected cell contributes at least three modes

The full-cell weak equation and independence proved above give two independent real eigenfunctions at $k^2$. To show this eigenvalue is not the ground eigenvalue requires ground-state simplicity, not a simple-spectrum assumption at $k^2$.

For a bounded connected Lipschitz cell $C$, compactness gives a Rayleigh minimizer for the first eigenvalue. Replacing it by its absolute value preserves both norms. The resulting nonnegative minimizer $h$ satisfies the weak eigen-equation and is smooth inside. Poincare gives $\lambda_1>0$, and
\[
\Delta h=-\lambda_1h\le0.
\]
The strong interior minimum principle makes $h>0$ everywhere inside: an interior zero would force a nonnegative superharmonic function to vanish locally and then throughout the connected domain.

If the first eigenspace had real dimension at least two, take a nonzero first eigenfunction $g$ orthogonal to $h$. It must change sign. But $|g|$ is again a Rayleigh minimizer and hence strictly positive inside. Interior continuity of $g$ on a connected domain makes sign change impossible without a zero. This contradiction proves simplicity. The only connectedness used is that of the actual cell, already proved; no regularity of the material intersection enters.

Since the eigenspace at $k^2$ has dimension at least two, $\lambda_1(C)<k^2$. The ground mode and the two equality modes are distinct independent eigenmodes. Therefore
\[
N_\le(C;k^2)\ge3.
\]
All other eigenmodes are retained, and the exact packing bound can be stronger than this lower estimate. This reproduces the original Lemma 6.2 rather than replacing it by a different inequality.

## 9. Strict spectral crossing bounds on the original materials

Apply section 7 three times, always using the same ball $B\Subset D_1\cap D_2$ from section 6:

1. Ambient $D_1$, with all $m$ complete cells of $Q_2$.
2. Ambient $D_2$, with all $m$ complete cells of $Q_1$.
3. Ambient $\Omega$, with all $2m$ complete cells of both colors.

Each ambient domain is bounded, connected, and Lipschitz; each selected cell is inside it. Cross-color disjointness in the third application is exactly where X0 is needed. Thus the original full-space conclusions are
\[
\begin{aligned}
N_<(D_1;k^2)&\ge\sum_{C\in\pi_0(Q_2)}N_\le(C;k^2)\ge3m,\\
N_<(D_2;k^2)&\ge\sum_{C\in\pi_0(Q_1)}N_\le(C;k^2)\ge3m,\\
N_<(\Omega;k^2)&\ge\sum_{j=1}^2\sum_{C\in\pi_0(Q_j)}N_\le(C;k^2)\ge6m.
\end{aligned}
\]
Equivalently, $\lambda_{3m}(D_j)<k^2$ and $\lambda_{6m}(\Omega)<k^2$. No eigenproblem on $\overline{D_1}\cap\overline{D_2}$ has been used. All allowed exposed angles, original wall sources, buried contacts, coincident pieces, and normal zeros remain.

## 10. Fourier normalization, strict area bounds, and the nonorthogonal family

### 10.1 Independent check of the original Fourier calculation

For a bounded Dirichlet domain $T$ with $N_<(T;k^2)\ge n\ge1$, choose $n$ $L^2(T)$-orthonormal eigenfunctions with eigenvalues strictly below $k^2$. Extend by zero and use the unitary planar transform
\[
\widehat h_l(\xi)=(2\pi)^{-1}\int_{\mathbb R^2}e^{-ix\cdot\xi}h_l(x)\,dx.
\]
The zero extension is in $H^1(\mathbb R^2)$. With $f(\xi)=\sum_{l=1}^n|\widehat h_l(\xi)|^2$, Plancherel and the derivative transform give
\[
\int f=n,\qquad \int|\xi|^2f=\sum_{l=1}^n\lambda_l<nk^2.
\]
Bessel's inequality is applied in complex $L^2(T)$ to the vector $(2\pi)^{-1}e^{ix\cdot\xi}$, whose squared norm is $M=|T|/(4\pi^2)$. Therefore $0\le f\le M$. This Fourier transform is an auxiliary spatial transform of trial eigenfunctions; it does not replace the far-field data by finitely many Fourier observations.

Choose $R^2=4\pi n/|T|$, so $M\pi R^2=n$. For $g=M1_{\{|\xi|<R\}}$, the pointwise product
\[
(|\xi|^2-R^2)(f-g)\ge0
\]
holds inside and outside the comparison disk. All its integrals are finite and $\int(f-g)=0$. Hence
\[
\int|\xi|^2f\ge M\int_{|\xi|<R}|\xi|^2\,d\xi
=\frac{M\pi R^4}{2}=\frac{2\pi n^2}{|T|}.
\]
Combining with the strict upper inequality yields $k^2|T|>2\pi n$. Strictness is already guaranteed by the chosen eigenvalues being strictly below $k^2$; no additional unattainability assertion for Fourier equality is required.

Taking $n=3m,3m,6m$ in the respective ambient domains gives
\[
k^2|D_j|>6\pi m,\qquad k^2|\Omega|>12\pi m.
\]
Under X0, $K=\overline{D_1}\cup\overline{D_2}$. The difference between $\Omega=\operatorname{int}K$ and $D_1\cup D_2$ lies in $\Gamma_1\cup\Gamma_2$, a planar null set. Thus
\[
k^2|D_1\cup D_2|>12\pi m.
\]
Equivalently the constants are $3\pi|X|$ for each material and $6\pi|X|$ for the union. Equality in any stated area threshold is a violation of the necessary condition. These are standard Fourier spectral corollaries of the present count and strict packing argument; no global novelty is inferred.

### 10.2 Exact verification of the author's geometric application

Keep the physical $k,d$ fixed. Let $R>0$, $0<\delta<\pi/2$, $t=\tan\delta$, and let the integer $m>t$. Set
\[
\rho_2(\theta)=R\left(1+\frac{t}{m}\sin(m\theta)\right),\quad
D_1=\{r<R\},\quad D_2=\{r<\rho_2(\theta)\}.
\]
Positivity of $\rho_2$ gives a smooth embedded radial Jordan curve with connected interior and exterior. Both positive and negative values of the sine occur, so the materials are distinct and nonnested. The common fluid is exactly $r>\max(R,\rho_2(\theta))$, which is connected by radial paths and an outer circle; hence X0 holds geometrically.

There are exactly $2m$ crossings at $\theta=\ell\pi/m$. The circle tangent is $Re_\theta$; the second tangent there is $R e_\theta\pm Rt e_r$. Their tangent-line angle is $\arctan t=\delta$. Both fluid sides point outward, so their common-fluid opening is $\alpha=\pi-\delta$. Every crossing is exposed because the radially outer common fluid connects directly to infinity. For $\delta=\pi/3$ this gives nonorthogonal rational angles $2\pi/3$ with every integer $m>\sqrt3$.

The positive-part integrals over $[0,2\pi]$ are
\[
\int(\sin m\theta)_+\,d\theta=2,\qquad
\int(\sin m\theta)_+^2\,d\theta=\pi/2.
\]
The radial area formula therefore gives exactly
\[
|D_1|=\pi R^2,\qquad |\Omega|=|D_1\cup D_2|
=R^2\left(\pi+\frac{2t}{m}+\frac{\pi t^2}{4m^2}\right).
\]
If this geometric family had the same full far field for the original plane wave, the preceding necessary union-area inequality would apply. Thus any member for which
\[
k^2R^2\left(\pi+\frac{2t}{m}+\frac{\pi t^2}{4m^2}\right)\le12\pi m
\]
is excluded. Such integers $m$ exist for every fixed physical $kR$, since the left side tends to $\pi(kR)^2$ while the right side diverges. This is an analytic geometric family, not numerical examples or a search for physical matching. No claim is made that all other local compatibility conditions hold, that this family meets an optimal bound, or that no earlier method could exclude it.

## 11. Section 4 dependency screening only

The count/spectral/area chain uses the real-phase independence mentioned in author section 4.1, but that fact has a separate original-source proof in section 2.2 above. It does not depend on the new phase-energy identity, the existence/classification of vortices, the square-cell energy evaluation, or any limiting signed-vorticity measure.

The supplied stream proof and author section 4 were read to check the dependency boundary. The stream normalization rests on whole-plane zero-extended divergence-free currents, equality on $E$, and the exposed arcs joining the material constants to the envelope. The author explicitly retains a positive zero-set term and does not claim the complete walls force constant phase. Its abstract square example is not a physical same-data pair. Those features do not supply a missing premise to sections 5–7. This review makes no independent acceptance claim for all the new section 4 formulas or the value $8\pi/3$.

## 12. Original proof versus reviewer elaboration; findings and limits

### Original proof assessed

The frozen original already contains the alternating whole-wall crosscut argument, $m+1$-region count and removal of the one connected material region; the full spectral direct sum and equality-kernel/UCP contradiction; the first-eigenvalue simplicity proof; and the Fourier/Bessel second-moment calculation with the correct constants. These are the arguments reconstructed above. No missing hypothesis was added and no replacement proof was substituted to call the original correct.

Reviewer elaborations are the intermediate weighted-Rellich rearrangement in section 3, the explicit topological induction and exposure-status clarification in section 5, the two spatial evaluation values proving phase independence in section 2.2, the explicit ambient form expansion in section 7, and the tangent/positive-part integral calculation in section 10.2. They expand steps present in the supplied original proofs. The dependency distinction that isolates the old physical two-phase argument from the optical/phase-energy discussion is also made explicit here. These reviewer-written details are not independently reviewed merely because this context is nonauthor. No separate repair theorem or new mathematical assumption is proposed.

### First unsupported implication

No unsupported implication was found within the precisely scoped conditional count, strict spectral bounds, area bounds, or their geometric application, on the stated classical analytic foundation and the reconstructed R001 prerequisites. In particular, arbitrary buried contacts, coincident pieces, resonance equality kernels, and normal zeros do not leave a missing step in that chain.

The single first open arrow toward complete X0 is:

> Exclude the full original unit-plane Cauchy/source realization for every legal distinct nonnested X0 pair that satisfies all the surviving graph and spectral necessary conditions.

The scoped inequalities do not force any pair to violate them. Large area or many available low modes is not evidence that a same-data pair exists. Neither a full-X0 theorem nor general X2, N2, M, or the original uniqueness theorem is proved. This is not one of the required two full-X0/general-branch reconstructions, because no such full candidate has been supplied.

### Coverage and originality

Old prerequisites: physical same-data reduction on $E$; own-exterior two-phase independence; smooth-wall finite order; finite exposed graph and full Lipschitz Jordan cells; original complete source interfaces. The graph count is the present explicit elementary deduction. Strict spectral enlargement is a standard variational/UCP consequence made explicit for these cells, and the area estimate is a standard Fourier corollary with its calculation supplied. No global historical or literature novelty is claimed, and no new general pointwise source inequality is established.

### Reproducibility

Check the frozen inventory in `FIRST_REPORT_002.md` and `raw/HASH_CHECK_002.json`; the latter's reference-section scripting error is explicitly corrected by `raw/HASH_CHECK_002_CORRECTION.json`. Read the exact bearing files and ranges recorded in `READ_LEDGER_002.json`. Recompute the finite-order weighted identities, the one-wall crosscut induction for arbitrary $m$, the equality-kernel contradiction, and the two Fourier/radial integrals above. All mathematical conclusions are analytic; there is no floating-point evidence or computational certificate. Packet creation/validation scripts and raw file-integrity logs serve reproducibility of the artifacts, not a theorem prover.

Only `results/R011_R1/` is written. Old refusal/absence records remain as supplied; no memory/search retries, direct memory storage writes, nested model, Git/control/Goal/service/config operation, or whole verifier call occurs. This stage ends with its scoped report, without ending the round.
