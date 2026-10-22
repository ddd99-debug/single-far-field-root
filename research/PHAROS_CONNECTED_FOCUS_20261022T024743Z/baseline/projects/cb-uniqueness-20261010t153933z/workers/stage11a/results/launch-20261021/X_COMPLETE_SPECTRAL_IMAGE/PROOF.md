# Proof of the complete spectral-image candidate

AUTHOR_UNVERIFIED. This is one integrated proof attempt. No assertion in this
file has been promoted to a new fact. Native predecessors used for the
physical/geometric entrance are e069ec44db95bf21 and 4cd51a75ed22d09d.
The statements of 2c98210dc59fde04 and 97a3c2ad3e87809a were read to preserve
their finite-jet and actual-domain limits; their stronger local formulas
are not needed here.

Throughout, every object and convention is as defined in STATEMENT.md.
The proof first constructs the full map, then audits its kernel and physical
vector, and only then uses the constant-norm constraint.

## 1. The exposed geometry is locally Lipschitz at every relevant point

By e069ec44db95bf21, a distinct CB pair has no common exposed wall patch.
At x in A_1 there is a ball not meeting Gamma_2 in which E is exactly
the G_1 side of Gamma_1; the other side is in O_2. The analogous statement
holds with labels exchanged. In particular A_j is relatively open in
Gamma_j, and its relative boundary is contained in T.

At a point of T the same fact supplies coordinates (a,b,t) with
Gamma_1={a=0}, Gamma_2={b=0}, G_1={a>0}, G_2={b>0}, and the ENTIRE local
quadrant {a>0,b>0} contained in E. There is no hidden common-fluid
component in this box. Thus
\[
 E=\{a>0,b>0\},\quad O_1=\{a>0,b<0\},\quad
 O_2=\{a<0,b>0\}
\]
locally, with the equalities understood inside the coordinate box.
The exclusive Euclidean tangent angles are theta=pi-alpha in (0,pi).
These are smooth curvilinear dihedra and are Lipschitz domains locally.
In particular Sigma is locally the boundary of a Lipschitz domain,
including its reentrant filled side. Compactness of Sigma gives a finite
atlas and finite surface area. T has zero surface area.

For either j, the same transverse box contains a relatively open part of
Gamma_j lying strictly inside the other material. It is disjoint from
Sigma and hence from overline A_j. Therefore overline A_j is a proper
closed subset of the complete Gamma_j with a nonempty open gap. This
argument is specific to X. It is not valid for the full outer wall of a
strictly nested pair.

All regularity assertions in this section concern Sigma and a collar of
its faces/edges. They say nothing about regularity, transversality or
component counts at hidden intersections.

## 2. The whole variational eigenspace has a legal exposed L2 trace

Here is the precise external regularity input. In Alano Ancona,
*A note on the Rellich formula in Lipschitz domains*, Publicacions
Matematiques 42 (1998), 223–237, DOI 10.5565/PUBLMAT_42198_12, Section 5,
the paragraph following Corollary 1 and Corollary 2 establish the following
specialization. If Q is bounded Lipschitz, v is real, v in H^1_0(Q), and
Delta v in L^2(Q), its weak normal derivative belongs to L^2(boundary Q);
the Rellich formula is valid for smooth compactly supported vector
fields. The weak derivative is the Green functional
\[
 \langle\partial_n v,\gamma\phi\rangle
 =\int_Q\nabla v\cdot\nabla\phi+\int_Q(\Delta v)\phi,\qquad
 \phi\in H^1(Q).
                                                               \tag{10}
\]
For the Laplacian and zero boundary value, the formula is
\[
 \frac12\int_{\partial Q}(X\cdot n)|\partial_n v|^2
 =\int_Q (X\cdot\nabla v)\Delta v
   +\int_Q \nabla v\cdot(DX)\nabla v
   -\frac12\int_Q(\operatorname{div}X)|\nabla v|^2.               \tag{11}
\]
A finite Lipschitz atlas supplies a smooth field X with X.n>=c>0 on
the boundary: choose the outward vertical direction in each graph
chart and combine with a smooth partition of unity. Consequently (11),
Cauchy–Schwarz and the inequality 2ab<=a^2+b^2 give
\[
 \|\partial_n v\|_{L^2(\partial Q)}
 \le C_Q(\|v\|_{H^1(Q)}+\|\Delta v\|_{L^2(Q)}).                \tag{12}
\]
Apply the real result separately to real and imaginary parts.

This uses Ancona with its principal operator equal to Delta; the positive
Helmholtz zero-order term is moved into the L^2 forcing. It does not import
a maximum principle for Delta+k^2 or global H^2 regularity. The source
paragraph prints an inconsistent boundary subscript on a forcing norm;
(12) is derived from (11), not from that printed norm.

For clarity about source reading: the journal's published 15-page PDF was
downloaded and read in full, including the definitions, local Lipschitz
approximation and strong trace convergence leading to Section 5. Its
proof constructs smooth level-set approximations with uniform Lipschitz
control, obtains strong L^2 conormal convergence, and passes the Rellich
identity; the weak functional is (10). The precise citation is
publisher paper_id DOI:10.5565/PUBLMAT_42198_12, theorem_id Section 5,
Corollaries 1–2 and the intervening conormal paragraph. No arXiv id was
found. Three Matlas searches, including one by exact title, did not return
this article; they are not represented as a successful arXiv grounding.

Now fix e_2 in the ENTIRE E_2. Cover overline A_1 by finitely many of the
smooth-face or dihedral charts from Section 1. In each chart choose a
bounded Lipschitz subdomain Q that agrees with O_2 near the portion in
question, and a smooth ambient cutoff eta which equals one on a smaller
portion and vanishes near the artificial boundary of Q. Such Q can be a
smaller truncated curvilinear coordinate box. Since e_2 is in H^1_0(O_2),
restriction and cutoff give
\[
 v=\eta e_2\in H^1_0(Q),\qquad
 \Delta v=-k^2\eta e_2+2\nabla\eta\cdot\nabla e_2+(\Delta\eta)e_2
          \in L^2(Q).
\]
The H^1_0 assertion follows, for example, by cutting off a sequence of
compactly supported smooth approximants in O_2. Equation (12) bounds its
normal trace on the whole boundary of Q, including both faces at an edge.
On A_1 the outward normal of Q is nu_1, and where eta=1 the trace is
partial_nu1 e_2. Different choices agree by the local weak Green formula;
away from T they agree with the smooth Dirichlet normal derivative.
Their finite cover gives a unique R_1 e_2 in L^2(A_1) and
\[
 \|R_1 e_2\|_{L^2(A_1)}\le C\|e_2\|_{H^1(O_2)}.              \tag{13}
\]
The other side is identical with the indices exchanged.

Because these are L^2 densities, their zero extension across the edge in
Sigma is canonical. More than just a choice of representatives is at
stake: the weak Green law for eta e_j on each whole local dihedron has
only its L^2 face fluxes. It contains no separate line measure at the
edge. Thus the construction does not ignore a source concentrated on T,
nor does it choose an arbitrary extension of a partial H^-1/2 trace.

Each global zero extension tilde e_j is compactly supported H^1(R^3), by
the definition of H^1_0 and boundedness of O_j. Thus L tilde e_j is compact
H^-1. Off Gamma_j, its only boundary within G_j is Sigma intersect G_j,
namely A_{3-j}; (10) and the zero Dirichlet value give the distributional
sign
\[
 (L\widetilde e_j)|_{G_j}
       =-r_{3-j,e}\delta_\Sigma .
\]
Inside D_j both terms vanish. Defining sigma_j by (1) therefore gives
support sigma_j contained in Gamma_j, with no assumption about hidden
boundary decomposition. This proves the asserted complete weak-source
bookkeeping.

## 3. Potentials and the whole kernel audit

For r in L^2(Sigma), r delta_Sigma belongs to H^-1(R^3): this follows
by pairing it with the H^1-to-L^2 trace on the compact Lipschitz surface.
The convolution v=Phi_k*(r delta_Sigma) is well defined as a distribution
and by the usual integral away from Sigma. It belongs to L^2_loc even
before using elliptic regularity: Minkowski's inequality bounds its
L^2 norm on any compact set by the L^1 surface norm of r times a uniform
local L^2 norm of |x-y|^-1. The latter is finite in dimension three.
The local elliptic estimate for L v=-r delta_Sigma then gives H^1_loc.
In particular its two Sobolev traces on each side of Sigma coincide.
This local elliptic estimate follows by localization and the Fourier
H^-1-to-H^1 estimate for the elliptic principal part; no boundary
regularity of O_j is involved.

Since Sigma is compact and r is integrable, expansion of Phi_k at
infinity gives, with the same 4 pi normalization,
\[
 v(R\omega)=\frac{e^{ikR}}{4\pi R}a_r(\omega)+O(R^{-2}),\quad
 a_r(\omega)=\int_\Sigma e^{-ik\omega\cdot y}r(y)\,dS_y,
                                                               \tag{14}
\]
and the differentiated outgoing expansion. It is analytic and solves
L v=0 off Sigma.

First audit R_2, including ALL components of O_1. Let C be any such
component and x in C. Since the original G_1 is a connected open set,
there is a path in G_1 from x to a point of E. The path is compact and
has positive distance from Gamma_1. At its first contact with overline E
it meets a point y of Sigma intersect G_1=A_2. Before that contact it is
still in C. A sufficiently small ball at y, disjoint from Gamma_1,
has precisely E on one side of Gamma_2 and O_1 on the other; the latter
half-ball lies in C. Thus C has a nonempty smooth relatively open
A_2 face. The same proof applies to every component, regardless of how
many there are.

If R_2 e_1=0, e_1 has both zero Dirichlet trace and zero normal trace on
that face. Its local zero extension across the face satisfies L e_1=0
distributionally, by (10), and vanishes on an open half-ball. Interior
Helmholtz regularity and unique continuation make it zero in the
half-ball in C and then on the connected component C. Doing this for
each component proves e_1=0 on all of O_1. It proves injectivity of R_2.
The identical argument proves injectivity of R_1. This is not an
identification of the two actual fields in a hidden component; each
argument concerns a single e_j on its own O_j.

Next suppose G(e_1,e_2)=0 on B and let v=v_e. An exposed source is
outside both material interiors. Hence v solves L v=0 on each connected
D_j. Since B is contained in both D_j, unique continuation gives v=0 on
both materials. At almost every point of A_j its filled-side trace is
therefore zero. The global H^1_loc property and the surface-area-null
edge T imply zero trace on all of Sigma from E.

For completeness, the exterior uniqueness step at this Lipschitz Sigma
can be checked directly. Apply the weak Green energy identity to v on
E intersect B_R for large R; the inner boundary term is zero because
its Dirichlet trace is zero. Its imaginary part gives
Im integral_{S_R} bar v partial_R v=0. Using (14) and letting R grow
yields k/(16 pi^2) integral_{S^2}|a_r|^2=0. The outgoing radial
projection of v onto each spherical harmonic outside a containing ball
is a multiple of the outgoing spherical Hankel function. Its
far-field coefficient is a nonzero constant times that multiple.
Thus a_r=0 makes every radial projection zero. Completeness of the
spherical harmonics and unique continuation in connected E give v=0
throughout E.

Now r=0 on each open face. Indeed, on a ball at a point of A_j the
potential is zero on both adjacent open half-balls: the filled one
lies in D_j and the other in E. It is locally H^1, so is zero as a
distribution throughout the ball. Its equation L v=-r delta_Sigma
therefore forces r=0 on the face. The two families of faces cover
Sigma up to the null edge T; r is L^2, so r=0 everywhere as a density.
Since its two supports are disjoint almost everywhere, R_1e_2=0
and R_2e_1=0. Their injectivity gives e_1=e_2=0.

This proves (2) and the direct-sum/dimension assertions about V. It
avoids assuming the filled interior connected or silently inverting a
nonradiating single-layer boundary operator. In particular the familiar
kernel for the EXTERIOR single layer at an interior eigenvalue is
irrelevant: the germ tested here lies inside both connected materials.

## 4. Identify the actual vector with the original coefficient-one plane

On A_1, the actual U_2 is defined smoothly on both sides of Gamma_1,
because this patch is contained in G_2. In E it equals U_1.
Its restriction to the O_2 side is u_2 and has outward normal nu_1.
Consequently R_1 u_2=partial_nu1 U_1=q_1 on A_1. Similarly R_2 u_1=q_2.

Define W_E by the common actual U on E and zero elsewhere.
It is locally H^1, with zero trace on Sigma. Facewise weak Green
integration gives
\[
 L W_E=r_u\delta_\Sigma.                                    \tag{15}
\]
There is no edge term. One can check this directly, independently of
the general trace result, by deleting tubes of radius epsilon around
the finite smooth circles T. The accepted common jets in
e069ec44db95bf21 give U=O(epsilon^2) and grad U=O(epsilon) there.
The tube area is O(epsilon), so all extra Green boundary terms tend
to zero. On each regular face the exterior normal of E is -nu_j;
the zero value of U gives the POSITIVE sign in (15).

Since L Phi_k=-delta_0, the distribution
H=W_E-p+v_u solves L H=0 on all of R^3 and is smooth there.
Outside a containing ball it is s+v_u and is outgoing with the
differentiated expansion (14). An entire outgoing Helmholtz field is
zero: apply Green's formula with Phi_k(x-.) on a large sphere around
any fixed x. The two leading outgoing terms cancel, and each remaining
integrand is O(R^-3); its integral is O(R^-1). Taking R to infinity
gives H(x)=0. This proves (4), and since B lies outside E, (3) follows.

Every hidden region is still present in u_j and in (1). Defining W_E
does not replace u_j, prescribe a PDE continuation through material,
or identify U_1 with U_2 on any hidden overlap.

## 5. A single exposed source side cannot produce a nonzero entire germ

Fix j and let K be the actual closed distributional support of a
density r_j delta_Sigma with r_j supported in overline A_j.
Then K is a closed subset of Gamma_j and misses a nonempty relatively
open patch, by Section 1. The same holds if K=overline A_j.

Here is a path proof of the required complement statement, not an
appeal to an unspecified support theorem. The open material D_j and
its open exterior G_j are both path connected. Choose a point z in
Gamma_j\K and a small ball disjoint from K in which the smooth original
wall has its two one-sided half-neighborhoods. The ball joins D_j to
G_j inside R^3\K. Every other point of Gamma_j\K has another such small
ball and joins this same connected set. Every point of R^3\K is in
D_j, G_j or Gamma_j\K. Thus R^3\K is path connected. If the source is
zero, the assertion is immediate with K empty.

Let h solve L h=0 on all of R^3 and suppose it equals a source-side
layer v_j on B. Both are analytic on the connected R^3\K.
Unique continuation gives h=v_j on that whole complement, including
near infinity. The layer is outgoing there, so h is an entire outgoing
field and the preceding Green argument gives h=0. Thus v_j is zero
off K. As v_j is locally H^1 and K has zero volume, it is zero as a
distribution everywhere, and L v_j=-r_j delta_Sigma gives r_j=0.
The trace-map injectivity then forces its eigenfield to vanish.

In particular V_j contains no nonzero entire Helmholtz restriction.
This reasoning uses the support of the ACTUAL layer density; it
does not fill a missing patch by fiat or assume finite hidden geometry.

## 6. Constant norm gives entire extension at every derivative order

Let F=A^{1/2}g on B. Every component solves L F=0 and (5) gives |F|^2=1.
For n>=0 define
\[
 S_n=\sum_{i_1,\ldots,i_n=1}^3
       |\partial_{i_1}\cdots\partial_{i_n}F|^2.
\]
All derivatives are ordinary real Cartesian derivatives. Differentiating
the Hermitian squared norms and using L on each derivative gives
\[
 \Delta S_n=2S_{n+1}-2k^2 S_n.                              \tag{16}
\]
Since S_0=1, induction in (16) proves S_n=k^{2n} on B. Commutativity of
the derivatives gives the multi-index form in (6), with weight n!/beta!.
In particular
\[
 |\partial^\beta F|\le k^n\sqrt{\beta!/n!},\quad|\beta|=n.
\]
For w in C^3, contraction of the ordered derivative tensor gives, by
Cauchy–Schwarz,
\[
 |(w\cdot\nabla)^nF(x_0)|\le k^n|w|^n,\qquad x_0\in B.       \tag{17}
\]
Here |w| is the Hermitian Euclidean norm; the directional derivative
itself is the complex multilinear contraction, without conjugating w.

For a fixed real x_0 in B consider
\[
 {\mathfrak F}(z)=
   \sum_{n=0}^{\infty}\frac{((z-x_0)\cdot\nabla)^nF(x_0)}{n!}.
                                                               \tag{18}
\]
The estimate (17) makes this series uniformly convergent on every
compact set in C^3, with norm at most exp(k|z-x_0|). It is holomorphic.
For real x in B, Taylor's formula along the segment from x_0 to x,
which stays in B, bounds the order-N remainder by
k^{N+1}|x-x_0|^{N+1}/(N+1)!. Thus (18) equals F on B.

Termwise differentiation, or the uniqueness identity for holomorphic
power series, gives sum_i partial_{z_i}^2 mathfrak F+k^2 mathfrak F=0.
The functions S_n-k^{2n}, formed from its real restriction and complex
conjugates, are real analytic on connected R^3 and vanish on B.
They therefore vanish on all of R^3. In particular |mathfrak F|=1
on real space. Applying (17) at an arbitrary real center x and summing
its entire Taylor series at x+iy yields
|mathfrak F(x+iy)|<=exp(k|y|). This proves every extension, bound and
domain claim in item 4. It extends only the auxiliary components of
A^{1/2}g; no assertion about continuation of actual U_j is made.

## 7. The effective range requires both full source sides

Because g is a basis, c^*g=0 implies c=0. The span of the components
of A^{1/2}g is exactly H_A={c^*g:c in Ran A}; indeed
Ran A^{1/2}=Ran A, and the rows of the Hermitian A^{1/2} correspond
to the adjoints of its columns. Hence dim_C H_A=rank A=r and every
member has the entire extension just proved.

Section 5 gives H_A intersect V_j={0} for j=1,2. In the direct sum
V_1 direct-sum V_2 the kernel of projection to V_1 is V_2, and vice
versa, so both projections restricted to H_A are injective. Their
dimensions give r<=min(m_2,m_1). Also r>=1 because (5) is nonzero.

For the exact block statement choose A=C C^*, where C is an M by r
matrix of full column rank, and split C into block rows C_1,C_2
according to the source-side basis. The projection injectivity says
each C_j has column rank r. Therefore C_j C_j^* has rank r and
C_1 C_2^* has rank r: C_2^* is onto C^r and C_1 is injective on it.
This proves (8). In particular a nonzero feasible A cannot be block
diagonal.

There is no contradiction with the actual source vector. Write
p=t^T g using (3). Taking c=bar t gives A=c c^*=bar t t^T, rank one.
Its effective function space is the span of p, and the argument only
says that its decomposed source images in both V_1 and V_2 are nonzero.
All multiplicities, cross terms and the fixed original direction remain.

## 8. The finite cone statement, with closedness paid explicitly

Every product in W is real analytic on B. Fix a nonzero chi>=0 in
C_c^\infty(B) and put
\[
 Q_\chi=\int_B\chi\,g g^*.
\]
For c!=0, c^*Q_chi c=integral chi |c^*g|^2>0. Otherwise the analytic
function c^*g would vanish on the nonempty open set where chi>0 and
hence on B, contradicting the basis property. Thus Q_chi is positive
definite.

Suppose f_n=g^*A_n g with A_n>=0 converges in the finite-dimensional W.
Its chi integral stays bounded, and
\[
 \lambda_{\min}(Q_\chi)\operatorname{tr}A_n
 \le \operatorname{tr}(A_n Q_\chi)=\int_B\chi f_n.
\]
The PSD matrices A_n consequently have a bounded subsequence, which
converges to a PSD A. Continuity gives f=g^*Ag. The image cone C is
therefore closed. This is the boundedness argument needed here; an
arbitrary linear image of a PSD cone need not be closed.

If 1 is not in C, choose any Euclidean inner product on W and a nearest
point f_0 in the closed convex cone C. The functional
ell(w)=<1-f_0,w> obeys ell(C)<=0, ell(f_0)=0 and
ell(1)=|1-f_0|^2>0; these follow by comparing f_0 with arbitrary cone
points and with its positive scalar multiples.

The pairing (v,w)_chi=integral chi v w is a positive definite real
inner product on W. Its definiteness follows from the same analytic
zero-set argument as for Q_chi. Therefore ell(w)=integral chi v w
for some real v in W. Set h=chi v, a real compactly supported smooth
function. For every c,
\[
 c^*\left(\int_B h\,g g^*\right)c
       =\ell(|c^*g|^2)\le0.
\]
Thus M_h=integral h gg^* is negative semidefinite. In the question's
entry convention H_ab=integral h bar g_a g_b, one has H=M_h^T.
Complex conjugation/transpose preserves the semidefinite sign for
Hermitian matrices, so (9) follows. Conversely, if (9) holds and
g^*Ag=1 with A>=0, then
\[
 0<\int_Bh=\operatorname{tr}(A H^T)\le0,
\]
a contradiction. The last inequality follows by taking the trace of
A^{1/2}H^T A^{1/2}<=0.

This proves only an exact finite-dimensional alternative for a FIXED
image. It supplies no reason that 1 lies outside that image cone for
arbitrary original X pairs. In fact a hypothetical matching pair
satisfies (3) and hence belongs to its feasible branch.

## 9. Historical stress test and the unproved consumer

In the complete historical C093–C095 endpoint,
D_1=A union C and D_2=B_c union C, with closure A compactly contained
in B_c and C a finite separated remote torus collection. The subscript
on B_c distinguishes that central material from the probe ball B.
The original p, the entire remote response, the actual combined-field
inverse, and the joint degree/compact-tail closure are all retained.

Its exposed boundary consists of the complete outer central wall and
the complete common remote walls. There is no opposite bounded
eigenfield supplying the common remote-wall conormal. The correct
exterior source representation is
\[
 p=S_{\partial B_c}q_{B_c}+S_{\partial C}q_C
 \quad\hbox{on the central material}.
\]
Deleting the common source would replace p by the local field
p-S_{\partial C}q_C, exactly the returned local illumination from the
remote material. R019 Module IV gives this illumination as
g=p+S_C[p+w^{out}] and the complete total field as
p+w^{out}+S_C[p+w^{out}]. The remote source is essential even though
its contribution cancels in the RELATIVE source between the two
obstacles.

The CB hypothesis was used before our construction: e069 propagates
a common exposed patch to a complete common boundary component, and
connected complete boundaries make that force equality of the
obstacles. In X there are therefore no such missing components.
The single-side complement argument separately uses connected
material and exterior, plus a nonexposed gap on each original wall.
The historical full central wall is a closed separating surface; it
cannot be treated as a nonseparating patch merely because some remote
components have been omitted. Thus the historical endpoint does not
refute this scoped interference proposition and does refute any
attempt to remove its full-source/connectivity hypotheses.

C084 already gives legal whole-filled-component recombination and
cutoff of the complete relative source. For the current CB pair there
is only one active filled component and only the two original endpoint
choices. No part of this proof derives hidden equality or extra
recombination from that historical result. T030's connected-support
and real-cutoff rigidity and C088's full-source criterion are likewise
not being submitted as new inputs.

The surviving consumer is modest but nonempty: the proposed full
spectral map is legal, its zero-image kernel is actually zero, and
any PSD constant representation needs two-sided interference with
the exact rank limitation (7)–(8). That condition still permits the
rank-one original plane. An independent exclusion of that mixed
possibility, or a universal certificate of infeasibility obtained
without assuming it, remains entirely unproved.
