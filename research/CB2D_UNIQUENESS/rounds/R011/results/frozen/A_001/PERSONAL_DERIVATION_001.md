# R011 A — complete closed walls, phase energy, and spectral crossing count

Terminal verdict: **CHECKPOINT**.

Author A; `RH_MODE=RETHLAS_ONLY`; history visibility: supplied fixed task files and the specifically recorded R001/R010 references only. Problem `cb2d/CB2D-R001-20261016`, mathematical baseline `e09834271dda414b5171718e181b43a9f15e1150`. Activation `CB2D-R011-20261019T112534Z-f3360c5e`; T0 `2026-10-19T11:25:34Z`; hard end `2026-10-19T17:25:34Z`. Requested model/effort `gpt-6-astra/ultra`; actual backend weights UNKNOWN. This is an author derivation, without a new nonauthor reconstruction or whole-problem verification.

## 1. Target, hypotheses, and what this document establishes

Fix the original $k>0$, $d\in S^1$, and coefficient-one incident wave $p(x)=e^{ikd\cdot x}$, before choosing either obstacle. Each $D_j$ is a nonempty bounded connected open planar material with connected compact embedded one-sided $C^\infty$ boundary $\Gamma_j$, and connected own exterior $G_j=\mathbb R^2\setminus\overline{D_j}$. Thus each material is the bounded interior of its smooth Jordan curve. Retain every original boundary condition, both actual densities $q_j=\partial_{\nu_j}U_j$, the complete complex far field, and all resonant modes. Only $s_j=U_j-p$, not $U_j$, is outgoing.

The primary intermediate target is to exclude equal complete far fields for every distinct nonnested pair satisfying **X0**, $G_1\cap G_2=E$, where $E$ is the common unbounded fluid. It is not a replacement for general X2, N2, M, or the original target. Equal far fields are assumed below only to derive necessary conditions or contradictions within explicitly stated subclasses.

Two attacks have been carried out:

1. Closed-wall phase rigidity: an exact regularized phase-energy calculation identifies a positive zero-set contribution that survives the zero wall traces. This does **not** prove that the complete actual walls force constant phase. A supplied abstract cell field checks the missing term exactly.
2. A different whole-graph attack: count all active cells using the complete original Jordan curves, then use their actual two phases, their full Dirichlet spectral spaces, and strict variational enlargement into the original materials. This gives an explicit spectral/area restriction on the number of exposed crossings, and a scoped configuration exclusion when that restriction fails.

The second calculation is a rigorous author-level consequence of the old cell structure plus the newly written counting/enlargement argument. It is not a new proof of source rigidity, and no claim of literature novelty or exhaustive historical novelty is made. A full X0 candidate has not been assembled.

## 2. Read dependencies and their exact role

The complete problem file and operative `input/NEXT_TASK.md` were read, together with PROJECT_BINDING, EXACT_INPUTS, and FAILURE_AND_PERSISTENCE_LIMITS. R010 REPORT, PROOF_INVENTORY, and REVIEW_SCOPE were read before choosing proof dependencies. Full paths, byte hashes, line ranges, and manifest comparisons are in `READ_LEDGER_001.json`.

The mathematical dependency boundary is:

* R001 `math/C/BOUNDARY_ORDER_AND_TRANSFER.md`, all 91 lines: the self-contained weighted-frequency proof of finite own-wall order, including its Helmholtz-to-harmonic lift. Its historical external source was not fetched or counted as read; the supplied complete proof is the dependency.
* R001 `math/C/EXPOSED_GEOMETRY_DRAFT.md`, all 97 lines, with the preceding finite-order proof: exposed tangent/common-arc exclusion, finite transverse exposed intersection set, and the single Jordan outer envelope. The draft's historical missing-BO language is not treated as a current missing proof.
* R001 `math/C/ACTIVE_FILLED_CELLS.md`, all 120 lines: the full $Q_j$, their Lipschitz Jordan components, their actual zero traces and two real phases, and the filled-envelope source. Hidden fluid was retained in that theorem; X0 is imposed separately here.
* R001 `math/C/STREAM_VORTEX_PROPOSITION.md`, all 133 lines: actual global stream normalization and the explicit square-cell diagnostic. The new regularized energy calculation below is derived directly; a finite collection of vortices is not assumed for actual cells.
* R001 `math/ROOT_FULL_SOURCE_RADIATION_001.md`, all 96 lines, and `PLANAR_STARTING_IDENTITIES.md`, all 86 lines: complete original source and exact two-dimensional optical normalization. The strict radiation Gram is not converted into pair uniqueness.
* R010 `results/frozen/B_002/PERSONAL_DERIVATION_002.md`, all 256 lines, especially section 5: actual-cover gluing and the nonzero intersection source. This remains author-level evidence; the formulas used here are also reconstructed in section 3. No factorial continuation bound or local analytic filling is assumed.

R010 A001 section 9 and its R1 reconstruction are **not** carrying dependencies of either calculation here, and were not read. The exact limited acceptance stated in the fully read R010 scope files is retained. No C002 result, old reflected correction, unavailable proof, or historical acceptance label is used to complete a mathematical implication.

Basic analytic inputs are the same ones explicitly stated in the supplied R001 proofs: own-wall smooth regularity, interior elliptic regularity/unique continuation, outgoing Rellich uniqueness, Jordan separation, zero extension of $H^1_0$ functions, and compact Dirichlet spectral theory on bounded Lipschitz domains. The elementary Fourier estimate in section 7 is proved below. No new specialized external theorem is imported.

## 3. Full geometry and the same actual source

### 3.1 Definitions and the exposed graph

Let

\[
 K=\mathbb R^2\setminus E,\qquad
 \Omega=\mathbb R^2\setminus\overline E,\qquad
 X=\Gamma_1\cap\Gamma_2\cap\partial E,\qquad
 Q_j=\Omega\setminus\overline{D_j}.
\]

Under the same-data hypothesis, the fully read R001 proof gives a finite set $X$ of transverse crossings and a single finite piecewise smooth Jordan curve $\partial\Omega=\partial E$. Distinct pairs have no exposed tangency or exposed common open arc. A nonnested pair has $X\ne\varnothing$. Each complete $Q_j$ has finitely many Lipschitz Jordan components; $U_j$ has zero trace on the whole boundary of each such component.

For reference, the finite-order dependency is substantive: writing the wall as a graph in Euclidean coordinates, the weighted harmonic quantities satisfy

\[
 H'=(n+2)H/s+I/(2s),\quad
 sI'=(n+2)I+8J+B,\quad I^2\le16HJ.
\]

The shifted interior center makes $B\ge0$, yielding a polynomial lower bound against infinite-order flatness. The lift $e^{kt}h(x)$ transfers this to a real Helmholtz phase. The exposed tangency argument then applies the mean transverse derivative between two tangent zero graphs: if a second graph entered the actual fluid on intervals accumulating at the contact, that mean derivative would be flat, contradicting the nonzero leading harmonic polynomial. Exposed common arcs propagate by an open-and-closed argument on the original connected wall. These steps justify the finite crosscut geometry used below; boundary analyticity is not assumed.

At an exposed crossing choose tangent rays so that

\[
 E:0<\theta<\alpha,\quad G_1:0<\theta<\pi,
 \quad G_2:\alpha-\pi<\theta<\alpha,\quad 0<\alpha<\pi.
\]

Then the two active sectors have angle $\pi-\alpha$, while the missing material-intersection sector has angle $\alpha$, opposite the E-sector. The glued fluid has tangent opening $2\pi-\alpha$. These are tangent-sector statements, with the actual curved arcs retained. Both actual normal derivatives vanish at the vertex: $q_1=q_2=0$. No argument below divides by these normal derivatives. All allowable rational exposed angles remain; no orthogonality is used.

### 3.2 What X0 removes and what it retains

X0 gives ordinary gluing

\[
 V=U_j\text{ on }G_j,\qquad
 O=G_1\cup G_2
   =\mathbb R^2\setminus K_\cap,
 \qquad K_\cap=\overline{D_1}\cap\overline{D_2}.
\]

$O$ is connected because the two connected own exteriors meet in $E$. This is an old starting identity, not a contradiction. No field is filled into $K_\cap$. No regularity, connectedness of its interior, or legal-material status is assumed for $K_\cap$.

Under X0,

\[
 Q_1\subset D_2,\qquad Q_2\subset D_1,\qquad Q_1\cap Q_2=\varnothing. \tag{3.1}
\]

To check the first inclusion, take $x\in Q_1\subset G_1\cap\Omega$. It cannot lie in $G_2$, since then X0 would put it in $E$. It cannot lie on $\Gamma_2$, since the own-fluid side of $\Gamma_2$ in a small ball contained in $G_1\cap\Omega$ would again give points of $E\cap\Omega$. Hence $x\in D_2$. The other inclusion is identical. This proof also handles buried contacts; it does not silently replace $Q_j$ by an open set with a source sheet removed.

There is a nonempty open core

\[
 B\subset D_1\cap D_2, \tag{3.2}
\]

for example a small ball in the missing material sector next to any exposed transverse vertex. Only this one ball is needed later. The whole material intersection may have several interior components, tangential pinches, or thin coincident pieces.

A nonexposed transverse crossing is impossible under X0: its local common-fluid sector would belong to $E$ and make the crossing exposed. Nonexposed contacts are not thereby excluded. In particular, opposite-side tangencies and oppositely oriented coincident wall pieces can remain buried inside $\Omega$; the two physical fluid germs there need not have matching normal derivatives. Same-side coincident pieces with a common-fluid collar would be exposed and fall under the old exclusion. These distinctions are retained throughout the argument.

### 3.3 Source signs on every type of edge

Let $W_j$ be each original zero extension and $W_*$ the filled-envelope zero extension from R001. Put

\[
 Z=W_1+W_2-W_*,\quad
 \lambda_j=q_j\,ds_{\Gamma_j},\quad
 \lambda_*=q_*\,ds_{\partial\Omega},\quad
 \Sigma=\lambda_1+\lambda_2-\lambda_*.
\]

With $L=\Delta+k^2$, the original convention $L\Phi_k=-\delta$ gives

\[
 LZ=\Sigma,\qquad Z=p-S\Sigma. \tag{3.3}
\]

Under X0, $Z=V$ on $O$ and $Z=0$ on $K_\cap$. This follows region by region: in $E$, $U_1+U_2-U_*=V$; in $Q_1\subset D_2$, the expression is $U_1$; in $Q_2\subset D_1$, it is $U_2$; in both materials, all three extensions vanish. Boundary values follow from their continuous zero traces.

On an exposed open $\Gamma_j$-arc, the envelope normal agrees with $\nu_j$, and $q_*=q_j$, so that arc cancels in $\Sigma$. On a noncoincident $\Gamma_j$-arc lying in the other material, the normal from the intersection to its actual fluid side is $\nu_j$, and the surviving density is $q_j$, with a plus sign. On an oppositely oriented coincident piece the two original distributions are both retained; their sum is not declared zero by the opposite normals. The envelope has no arc there. Original endpoint/vertex normal zeros are retained. The $H^1_{\rm loc}$ distributional construction gives no additional vertex delta.

The complete exterior incident coefficient is $1+1-1=1$, and the far field is $F+F-F=F$. Consequently

\[
 F(\theta)=-\langle\Sigma,e^{-ik\theta\cdot x}\rangle,\qquad
 \operatorname{Im}\langle\Sigma,\overline p\rangle
       =-\frac{\|F\|_{L^2(S^1)}^2}{8\pi}<0. \tag{3.4}
\]

The strict inequality is essential: $F=0$ would imply $s_j=0$ by Rellich and own-exterior continuation, forcing the nowhere-zero $p$ to vanish on $\Gamma_j$. Thus the intersection construction preserves a nonzero original source. It is not an entire homogeneous field. The full Hankel kernel, every regular source remainder, and every coincident-wall multiplicity remain in (3.3).

## 4. First attack: does closure force real phase?

### 4.1 Exact regularized phase-energy identity

Let $C$ be any complete active cell, and write its actual field as $U=u+iv$. Define

\[
 \rho^2=u^2+v^2,\quad j=u\nabla v-v\nabla u,
 \quad \nabla\Psi=(-j_2,j_1).
\]

The actual stream normalization read in R001 gives one constant $c$ on the entire boundary of every nonnested cell. This includes both its original-wall edges and its envelope edges. It follows from global zero-extended divergence-free currents, normalization on $E$, and the exposed arc connecting each material's stream constant to the outer envelope. No phase degree is set to zero.

For $\varepsilon>0$, set

\[
 A_\varepsilon=\frac{j}{\rho^2+\varepsilon^2},\qquad
 \mu_\varepsilon=\operatorname{curl}A_\varepsilon
 =\frac{2\varepsilon^2\det(\nabla u,\nabla v)}
        {(\rho^2+\varepsilon^2)^2}.
\]

Here $\operatorname{curl}(a_1,a_2)=\partial_1a_2-\partial_2a_1$. To verify the last identity, use

\[
 \operatorname{curl}j=2\det(\nabla u,\nabla v),\qquad
 \nabla(\rho^2)\mathbin{\times}j
       =2\rho^2\det(\nabla u,\nabla v).
\]

The exact result is

\[
 \boxed{\quad
 E_\varepsilon(C):=\int_C\frac{|j|^2}{\rho^2+\varepsilon^2}
       =\int_C(\Psi-c)\mu_\varepsilon.
 \quad} \tag{4.1}
\]

Indeed, if $J(a_1,a_2)=(-a_2,a_1)$, then

\[
 \nabla\Psi\cdot JA_\varepsilon=j\cdot A_\varepsilon,
 \qquad \operatorname{div}(JA_\varepsilon)=-\mu_\varepsilon.
\]

Integrating the divergence of $(\Psi-c)JA_\varepsilon$ gives (4.1), since $\Psi-c=0$ on the whole boundary. For fixed positive $\varepsilon$, all quantities have the regularity needed for the Lipschitz-cell divergence theorem: the actual field has bounded derivatives up to its own smooth boundary, and the remaining edges lie in its own fluid. There is no division by $q$, and no normal zero is removed.

Moreover,

\[
 0<E(C):=\int_{C\cap\{U\ne0\}}\frac{|j|^2}{\rho^2}
   =\lim_{\varepsilon\downarrow0}
          \int_C(\Psi-c)\mu_\varepsilon
   \le\int_C|\nabla U|^2
   =k^2\int_C|U|^2. \tag{4.2}
\]

The upper bound follows pointwise from $|j|\le |U||\nabla U|$. Monotone convergence gives the limit. Strict positivity follows because $j\equiv0$ on an open cell would make $U$ have a constant real phase on a ball where $U\ne0$; unique continuation would propagate that real linear dependence throughout its connected own exterior. Taking $x=t d+R e$, $e\perp d$, $R\to\infty$, then contradicts the two independent real functions $\cos kt,\sin kt$ supplied by the original unit plane wave.

On a compact set where $U\ne0$, $\mu_\varepsilon\to0$. Thus (4.2) identifies a nonvanishing contribution near the full zero set. It does **not** assert that $\mu_\varepsilon$ always converges to a finite signed measure, that all actual zeros are isolated, or that only finitely many zeros approach a boundary point. Those assertions are unnecessary and are not proved here.

### 4.2 A complete exact check of the term that survives closure

Use precisely the abstract field already supplied in R001 STREAM_VORTEX, not a newly searched physical configuration. For the original fixed $k$, let $a=k/\sqrt5$, $C=(0,\pi/a)^2$, $X_1=ax$, $X_2=ay$, and

\[
 u=\sin X_1\sin(2X_2),\quad
 v=\sin(2X_1)\sin X_2.
\]

It solves $LU=0$, has both real phases, and vanishes on its entire closed cell boundary. Direct differentiation gives

\[
 U=2\sin X_1\sin X_2(\cos X_2+i\cos X_1),\qquad
 \Psi=-\frac43\sin^3X_1\sin^3X_2.
\]

There is exactly one interior common zero $z_0=(\pi/(2a),\pi/(2a))$. Its real Jacobian determinant is $-4a^2$, so its phase index is (-1), and $\Psi(z_0)=-4/3$. On the punctured cell,

\[
 A=\frac{j}{|U|^2}=\nabla\arg(\cos X_2+i\cos X_1),
 \qquad\operatorname{curl}A=0.
\]

This one-form is smooth all the way to the outer boundary, including its corners; the factor in parentheses is nonzero there. Integrate the same divergence identity on the cell with a small disk around $z_0$ removed. The outer boundary contribution is zero, while the clockwise inner boundary and its winding (-1) give

\[
 E(C)=2\pi\,(-1)\,(-4/3)=\frac{8\pi}{3}>0. \tag{4.3}
\]

The omitted small-disk energy tends to zero, since $U=O(r)$, $j=O(r)$, and $|j|^2/|U|^2$ is bounded near this nondegenerate zero. This verifies the sign and coefficient in (4.1) without a numerical approximation or a general vortex-measure theorem.

The example has one rectangular cell, not two complete original smooth Jordan obstacles, and has no unit-plane-plus-outgoing realization. It refutes only the weakened inference “closed zero cell boundary makes the phase-energy contribution zero.” It does not refute X0 or the stronger proposed actual-source rigidity statement.

### 4.3 First unpaid implication in this attack

Complete wall closure cancels the boundary term in (4.1), but leaves the strictly positive limit (4.2). No sign or vanishing relation has been derived between that limit and the nonzero actual source budget (3.4). The first unpaid implication for this route is therefore:

> The full same-$p$ Cauchy realization on both original walls makes the right side of (4.2) vanish, or gives an incompatible bound for it.

It is neither supplied by the stream constant nor contradicted by an abstract nonphysical cell. No claim that this stronger implication is false is made. After reaching this obstruction, the next attack uses a different input: spectral enlargement of all complete cells and the exact global crossing count.

## 5. Second attack, part I: exact count of the complete cells

### Lemma 5.1 — whole-wall crosscut count

Under the nonnested same-data geometry above, write $|X|=2m$. Then $m\ge1$, and **each $Q_j$ has exactly $m$ connected components**. This statement itself does not require X0.

### Proof

Every transverse exposed vertex changes which side of the other material a given original wall follows. Thus, on the complete circle $\Gamma_j$, exposed and nonexposed intervals alternate. Returning around the entire original curve shows that the number of vertices is even, and there are $m$ exposed intervals and $m$ nonexposed intervals.

Each nonexposed interval of $\Gamma_j$ has its entire interior in $\Omega$, has its two distinct endpoints on $\partial\Omega$, and is a simple proper crosscut of the Jordan disk $\Omega$. Its interior cannot touch $\partial\Omega$, by the exposed/nonexposed open-and-closed classification already proved in R001. The $m$ crosscuts have pairwise disjoint interiors and pairwise distinct endpoints, since they are separated by nonempty exposed intervals of the same embedded original circle.

A proper simple crosscut divides a Jordan disk into two Jordan regions: join it to either of the two boundary subarcs between its endpoints and apply Jordan separation. Add the $m$ crosscuts one at a time. Every further crosscut lies in one of the preceding regions and divides that region in two, since it meets none of the preceding crosscuts and its distinct endpoints remain on that region's boundary. The complement of all $m$ crosscuts therefore has exactly $m+1$ components.

Inside $\Omega$, these are precisely the components of $\Omega\setminus\Gamma_j=D_j\cup Q_j$. The original connected material $D_j\subset\Omega$ is one component, and all remaining components are the components of $Q_j$. Hence there are $m$ of them. No count of hidden intersections of the two different original walls was used. In particular, buried contacts on one of these crosscuts do not cut a $Q_j$ into smaller pieces or add a boundary condition. ∎

This sharpens the supplied statement “finitely many cells” to an exact whole-wall count. It is elementary Jordan topology, not a new analytic rigidity theorem.

## 6. Second attack, part II: strict spectral packing in the original domains

For a bounded connected Lipschitz domain $T$, let

\[
 N_<(T;k^2)=\#\{\text{Dirichlet eigenvalues of }-\Delta\text{ on }T<k^2\},
\]

counting multiplicities. Similarly $N_\le(T;k^2)$ counts eigenvalues at most $k^2$. There is no nonresonance assumption: the full eigenspace at $k^2$ is included in $N_\le$ and retained in the proof.

### Lemma 6.1 — strict packing with a missing open set

Let $C_1,\ldots,C_s\subset T$ be pairwise disjoint bounded Lipschitz domains. Suppose there is a nonempty open ball $B\subset T\setminus\bigcup_l C_l$. Then

\[
 N_<(T;k^2)\ \ge\ \sum_{l=1}^s N_\le(C_l;k^2). \tag{6.1}
\]

### Proof

Take the direct sum $S$ of the **entire** real spectral spaces on the $C_l$ with eigenvalues at most $k^2$, and extend all their members by zero into $T$. Zero extension belongs to $H^1_0(T)$ directly from its $C^\infty_c(C_l)$ approximation; no smoothness of the union or of its complement is needed. Disjoint supports give

\[
 \dim S=n:=\sum_lN_\le(C_l;k^2),\qquad
 a_T(w,w):=\int_T(|\nabla w|^2-k^2w^2)\le0\quad(w\in S).
\]

Every such $w$ vanishes on $B$. Suppose $r=N_<(T;k^2)<n$. There is a nonzero $w\in S$ orthogonal to all $r$ eigenfunctions below $k^2$. Expansion in the complete Dirichlet eigenbasis of $T$ now gives $a_T(w,w)\ge0$. Equality must hold, and all coefficients above $k^2$ vanish; thus $w$ is a full global Dirichlet eigenfunction at $k^2$. Interior regularity and unique continuation on connected $T$, together with $w=0$ on the open ball $B$, imply $w=0$, a contradiction. This proves (6.1).

Notice the role of the kernel: the equality case was explicitly kept and then excluded by the missing open set and UCP. It was not projected away by assuming $k^2$ was nonresonant. ∎

### Lemma 6.2 — every actual cell contributes at least three modes

For each complete active cell $C\subset Q_j$,

\[
 N_\le(C;k^2)\ge3. \tag{6.2}
\]

### Proof

The actual $u_j=\operatorname{Re}U_j$ and $v_j=\operatorname{Im}U_j$ belong to $H^1_0(C)$ and solve its weak Dirichlet eigenproblem at $k^2$. They are real-linearly independent by the original fixed-plane argument in section 4.1. Thus the eigenspace at $k^2$ has dimension at least two.

For completeness, the lowest Dirichlet eigenvalue of a bounded connected Lipschitz domain is simple and has a positive interior eigenfunction. Minimize the Dirichlet Rayleigh quotient using compact $H^1_0\hookrightarrow L^2$; replacing a minimizer by its absolute value preserves the quotient. The variational equation makes that nonnegative minimizer smooth inside and satisfy $-\Delta h=\lambda_1 h$. It is strictly positive inside: $h\ge0$, $\Delta h\le0$, and an interior zero of a nonnegative superharmonic function forces local, then global, vanishing. If the first eigenspace had dimension greater than one, choose a real eigenfunction orthogonal to $h>0$. Its absolute value is also a minimizer and hence strictly positive in the interior, so the eigenfunction has no zero and has one sign on the connected domain, contradicting orthogonality. This proves simplicity.

Consequently the eigenvalue $k^2$, whose multiplicity is at least two, is strictly above $\lambda_1(C)$. Count the ground mode plus those two actual independent modes to obtain (6.2). Every additional mode below or at $k^2$ remains included in the exact counts. ∎

### Theorem 6.3 — spectral crossing-count obstruction for X0

Assume all original hypotheses, distinctness, nonnesting, X0, and equality of the complete far fields. With $|X|=2m\ge2$,

\[
 \begin{split}
 N_<(D_1;k^2)&\ge\sum_{C\in\pi_0(Q_2)}N_\le(C;k^2)\ge3m,\\
 N_<(D_2;k^2)&\ge\sum_{C\in\pi_0(Q_1)}N_\le(C;k^2)\ge3m,\\
 N_<(\Omega;k^2)&\ge\sum_{j=1}^2\sum_{C\in\pi_0(Q_j)}N_\le(C;k^2)\ge6m.
 \end{split} \tag{6.3}
\]

Equivalently,

\[
 \lambda_{3m}(D_1)<k^2,\quad
 \lambda_{3m}(D_2)<k^2,\quad
 \lambda_{6m}(\Omega)<k^2. \tag{6.4}
\]

### Proof

Lemma 5.1 counts exactly $m$ cells of each color. Under X0, (3.1) puts all $Q_2$-cells inside the original $D_1$, all $Q_1$-cells inside the original $D_2$, and all $2m$ cells disjointly inside $\Omega$. The ball (3.2) is omitted by every trial function in all three applications. Apply Lemma 6.1 and then Lemma 6.2. The original materials are smooth connected domains; $\Omega$ is the connected Lipschitz Jordan domain furnished by the old full-geometry proof. No eigenproblem is posed on the possibly singular $K_\cap$. ∎

Thus a legal X0 configuration satisfying the requisite exposed-graph geometry but violating any inequality (6.3) cannot have equal full far fields for the original $k,d,p$. Contacts and normal zeros do not create a gap in this statement. This is a scoped author exclusion, not an accepted full-branch theorem.

## 7. A self-contained geometric consequence and a nonorthogonal test family

### 7.1 Area bound without importing a spectral estimate

For any bounded Dirichlet domain $T\subset\mathbb R^2$, if $N_<(T;k^2)\ge n\ge1$, then

\[
 k^2|T|>2\pi n. \tag{7.1}
\]

Here is the calculation. Extend $n$ orthonormal eigenfunctions $h_l$ with eigenvalues below $k^2$ by zero, and use the unitary two-dimensional Fourier normalization

\[
 \widehat h_l(\xi)=(2\pi)^{-1}\int e^{-ix\cdot\xi}h_l(x)\,dx.
\]

For $f=\sum_l|\widehat h_l|^2$, Parseval and Bessel's inequality in $L^2(T)$ give

\[
 \int f=n,\qquad 0\le f\le M:=|T|/(4\pi^2),\qquad
 \int|\xi|^2f=\sum_l\lambda_l<nk^2.
\]

Put $R^2=4\pi n/|T|$, so $M\pi R^2=n$. Pointwise,

\[
 (|\xi|^2-R^2)(f-M1_{|\xi|<R})\ge0.
\]

Integration and the equal masses imply

\[
 \int|\xi|^2 f\ge M\int_{|\xi|<R}|\xi|^2\,d\xi
       =\frac{2\pi n^2}{|T|}.
\]

Combine this with the strict upper bound $nk^2$ to prove (7.1). This includes all eigenvalues used in the argument and does not approximate a far-field operator.

Applying (7.1) to (6.3) yields the explicit necessary conditions

\[
 \boxed{\quad
 k^2|D_1|>6\pi m,\quad k^2|D_2|>6\pi m,\quad
 k^2|\Omega|>12\pi m.
 \quad} \tag{7.2}
\]

In terms of the actual exposed crossing count,

\[
 k^2|D_j|>3\pi|X|,\qquad
 k^2|D_1\cup D_2|>6\pi|X|. \tag{7.3}
\]

The last replacement uses X0: the filled union has no bounded common-fluid area to add, and the smooth original boundaries have area zero. The strict signs are preserved; equality violates the necessary condition.

These bounds are not advertised as optimal. They provide an explicit globally geometric sufficient exclusion condition. They do not add a smallness assumption to the target or claim that every legal pair satisfies that condition.

### 7.2 Applicability away from the exposed orthogonal class

The following is only a family of legal geometries to which the sufficient exclusion can be applied. There is no physical matching search and no same-data counterexample claim.

For the already fixed (k,d), choose $R>0$, $0<\delta<\pi/2$, and an integer $m>\tan\delta$. Let $D_1$ be the disk $r<R$, and $D_2$ the star-shaped interior of

\[
 r=R\left(1+\frac{\tan\delta}{m}\sin(m\theta)\right). \tag{7.4}
\]

Both original boundaries are smooth embedded Jordan curves. Their interiors and exteriors are connected. They are distinct and nonnested. The radial maximum describes their union, so its exterior is connected and X0 holds. Their (2m) intersections are transverse, with tangent-line angle $\delta$ and exposed common-fluid angle $\alpha=\pi-\delta$. Taking $\delta=\pi/3$ gives rational nonorthogonal exposed angles $2\pi/3$; the R010 exposed orthogonal criterion is not invoked.

Write $t=\tan\delta$. Elementary integration of the radial maximum gives

\[
 |\Omega|=R^2\left(\pi+\frac{2t}{m}+\frac{\pi t^2}{4m^2}\right),\qquad
 |D_1|=\pi R^2.
\]

For example, every integer $m>t$ for which

\[
 k^2R^2\left(\pi+\frac{2t}{m}+\frac{\pi t^2}{4m^2}\right)
       \le12\pi m \tag{7.5}
\]

is excluded from equal complete far fields by (7.2). Such integers exist for every prescribed $kR$, since the left side remains bounded as $m\to\infty$ while the right side grows. Thus the count-based condition can apply at arbitrarily large physical size $kR$, with sufficiently many crossings. It is not limited to a subwavelength normalization.

This geometric example makes no assertion that the surviving high-order local compatibility conditions hold, or that the class was not already excludable by another historical argument. Its purpose is to exhibit the quantitative whole-graph condition at nonorthogonal rational angles without a free density or an extra incident wave.

## 8. New information versus old identities; limitations

Old/reused, not counted as new: actual gluing under X0; $Z=p-S\Sigma$; the nonzero optical budget; finite exposed transverse geometry; two independent real phases and full cell kernels; existence of a cell vortex; and the square-cell field itself.

Newly written and fully derived in this packet: the regularized identity (4.1), its positive limiting term without assuming finitely many actual zeros, and its exact value $8\pi/3$ in the supplied diagnostic; the sharp complete-wall count $|\pi_0(Q_j)|=|X|/2$; the complete spectral packing inequalities (6.3), with an explicit proof retaining the equality eigenspace; and their geometric crossing-count consequence (7.3). These are deductions from supplied facts and elementary calculations, not claims of a new general fixed-source mechanism. Deduplication is restricted to the sources actually read.

The spectral obstruction does not exclude X0 configurations with enough low Dirichlet modes. It does not prove an open-set constant phase, fill any missing material sector, or make $K_\cap$ an admissible smooth obstacle. The original full source remains (3.4), and the derivation supplies no new incompatible estimate on it in the high-index remainder. A global graph identity by itself has not been presented as a solution.

All mathematical spectral functions introduced in the proof are trial functions of a Dirichlet quadratic form, not auxiliary physical illuminations or freely adjustable replacements for $q_1,q_2$. At no point is a physical density selected by solving a finite moment problem. No product forcing is dropped: if a real cell eigenfunction $h$ were tested through $ph$, its exact bulk term would be

\[
 L(ph)=p(2ik\,d\cdot\nabla h-k^2h),
\]

which is generally nonzero. Neither attack replaces it by zero. No modulus-square zero identity, local analytic continuation across a curved wall, or frozen R009 reflection correction is used.

## 9. First open arrow, reproducibility, and delivery status

There is no unpaid implication inside the author proofs of (4.1), Lemma 5.1, or the scoped necessary conditions (6.3)/(7.3), subject to the explicitly supplied R001 foundational geometry and analytic inputs. They have not undergone a new independent reconstruction.

The single first open arrow for the primary target remains:

> For a legal distinct nonnested X0 pair satisfying the full surviving graph and spectral conditions, show that the two complete original zero walls cannot realize the same original unit-plane Cauchy/source data (3.3)–(3.4).

The exact phase-energy term (4.2) is one unresolved candidate interface for this arrow, not an assumed vanishing quantity. High spectral index is not evidence of existence of a same-data pair.

Reproduction is entirely analytic: read the carrying files and ranges listed in the read ledger; check the four-region source signs in section 3; differentiate $A_\varepsilon$ and integrate its rotated divergence; evaluate the one interior winding in the supplied square diagnostic; cut each complete original Jordan curve at all exposed vertices; apply the full spectral-space contradiction in Lemma 6.1; verify the ground-state simplicity argument; and compute the two elementary radial/Fourier integrals in section 7. No numerical certificate, executable physical experiment, finite Fourier substitution, or external theorem download is involved.

Only files in `results/R011_A/` were written. No nested model/role, memory/search retry, direct memory storage write, Git/control/service/Goal operation, or whole-problem verifier call was made. Previous denial/absence records remain untouched. There is no complete X0/general-branch candidate for the required two fresh nonauthor reconstructions, and no complete original blueprint for coordinator-authorized whole verification.
