# Complete proof candidate: convex domain closure and its physical consumer

AUTHOR_UNVERIFIED; one integrated proof, not an accepted fact. All numbered
steps below are internal to this author proof. No internal step is promoted
to an independent fact or used as a verified predecessor. The statement,
quantifiers, physical class and notation are in S.md.

## 1. Capacitary space at every compact convex limit

Work first with real functions. All arguments apply separately to real and
imaginary parts, so no choice of a preferred physical phase is made.

We use the following elementary Sobolev facts with their precise meanings.
An \(H^1\) function has a quasi-continuous representative; representatives
are unique off a set of \(H^1\) capacity zero. Smooth approximation with
summably small \(H^1\) differences has a subsequence converging
quasi-everywhere. One way to see the latter assertion is the estimate
\[
\operatorname{Cap}_{1,2}\{|\widetilde f|>\alpha\}
       \le \alpha^{-2}\|f\|_{H^1(\mathbb R^3)}^2,
\tag{1.1}
\]
obtained by truncating \(|f|/\alpha\), followed by the capacity subadditivity
estimate on the tails of the exceptional sets. Smooth approximations
converge uniformly off these tails, which also constructs the
quasi-continuous representative. In a fixed compact interior region the
null sets for this capacity and for the stated Newtonian capacity agree.
Indeed one inequality is immediate by dropping the \(L^2\) term. Conversely
multiply Newtonian test functions by a fixed compactly supported cutoff
equal to one on the region; the Sobolev inequality
\(\|\eta\|_6^2\le C\|\nabla\eta\|_2^2\) controls their \(L^2\) norm on
the fixed support, and also the extra cutoff-gradient term.

These are the capacitary conventions behind Daners (2003), §7, (7.1),
paper_id Daners2003, DOI 10.1016/S0022-0396(02)00105-5. That formula
characterizes \(H^1_0(O)\) by quasi-everywhere vanishing outside the open
set \(O\). We do not impose a zero outer trace here and do not invoke his
withdrawn Proposition 7.3(2). The local argument that follows pays the
particular boundary identifications needed in this proof.

For a compact convex \(K\), its affine dimension is \(0,1,2,\) or \(3\).
We check density and traces in each case.

### 1.1 Capacity of edges, segments and points

A bounded Lipschitz arc \(E\) in three dimensions has
\[
|\{x:\operatorname{dist}(x,E)<r\}|\le C_Er^2,\qquad 0<r<r_E.
\tag{1.2}
\]
Partition a bounded Lipschitz parametrization into \(O(r^{-1})\) intervals
of parameter length \(r\), and cover each image by a ball of radius \(Cr\).
The resulting balls prove (1.2); finite unions have the same property.
A compact planar convex set with relative interior has a boundary covered
by finitely many Lipschitz arcs. To justify the required regularity,
choose a relative interior ball and at each boundary point a supporting
line. The cone joining a smaller interior ball to nearby boundary points
makes that boundary a graph over a line in a sufficiently small chart,
with finite slope bound. Compactness gives finitely many charts. This
argument also proves the corresponding local Lipschitz-graph property
of the boundary of a full-dimensional compact convex body. No chart
constant is claimed uniformly over different \(K\)'s.

Let \(\rho(x)=\operatorname{dist}(x,E)\). For small \(\epsilon\), take a
cutoff equal to one for \(\rho\le\epsilon^2\), equal to zero for
\(\rho\ge\epsilon\), and affine in \(\log\rho\) between those radii.
It has
\[
|\nabla\eta_\epsilon|\le
 \frac{1}{\rho\log(1/\epsilon)},\quad
\|\eta_\epsilon\|_2^2\le C_E\epsilon^2,\quad
\|\nabla\eta_\epsilon\|_2^2\le\frac{C_E}{\log(1/\epsilon)}.
\tag{1.3}
\]
For the last estimate, divide \((\epsilon^2,\epsilon)\) into dyadic
intervals and use (1.2) on each: the integral of \(\rho^{-2}\) on each
interval is bounded by a fixed constant, and there are
\(O(\log(1/\epsilon))\) intervals. Slightly adjusting the two radii
and mollifying supplies smooth cutoffs equal to one near \(E\), still
between zero and one, with the same vanishing bounds.

Consequently planar convex edges, line segments and points have zero
capacity. For a point the stronger tubular bound \(Cr^3\) also suffices.
If \(\dim_{\rm aff}K\le1\), the bounded-function approximation argument
in the next paragraph shows \(V(K)=H\).

Here is that argument, also used for screen edges. Truncate the real
and imaginary parts of \(v\in H\) at levels \(\pm M\); the results
converge in \(H^1\) as \(M\to\infty\). For a bounded such function,
\[
v^\epsilon=(1-\eta_\epsilon)v\longrightarrow v
       \quad\hbox{in }H^1(Q).
\tag{1.4}
\]
The term \(v\nabla\eta_\epsilon\) tends to zero by boundedness and
(1.3); the terms \(\eta_\epsilon v\) and
\(\eta_\epsilon\nabla v\) tend to zero by absolute continuity of the
integral on shrinking neighborhoods of the zero-volume set \(E\).
Thus a zero-capacity edge can be removed without retaining an
uncontrolled \(H^1\) cost.

### 1.2 A screen has two zero traces

Suppose \(K\) has affine dimension two; use rigid coordinates in which
its plane is \(z=0\), with planar coordinate \(y\). A global \(H^1\)
function has the same trace from the upper and lower half cylinders.
For example approximate it by smooth functions in a fixed cylinder;
the two continuous half-cylinder trace maps then have the same limit.
Denote this common trace by \(\gamma_0v\).

We claim
\[
V(K)=\{v\in H:\gamma_0v=0\text{ a.e. on }\operatorname{relint}K\}.
\tag{1.5}
\]
The forward inclusion follows from trace continuity. For the reverse,
first truncate \(v\) and use (1.4) to arrange that \(v\) vanishes on a
neighborhood of the entire edge \(E=\partial_{\rm rel}K\). For this
fixed approximation the portion of \(K\) not already removed is compact
in its relative interior. Choose a smooth cutoff \(\chi(y,z)\) equal
to one near that portion, supported in a finite union of cylinders
whose planar bases are compact in \(\operatorname{relint}K\) and whose
closures are in \(Q\).

Let \(\zeta_t(z)\) equal one for \(|z|\le t\), vanish for \(|z|\ge2t\),
and satisfy \(|\zeta_t'|\le C/t\). Then
\[
v_t=(1-\chi\zeta_t)v
\tag{1.6}
\]
vanishes near all of \(K\). It converges to \(v\) in \(H^1\).
All terms except the derivative of \(\zeta_t\) follow from absolute
continuity on the shrinking slab. For the remaining term, the
one-dimensional Hardy inequality on each vertical half interval,
\[
\int_0^h\frac{|v(y,z)|^2}{z^2}\,dz
       \le4\int_0^h|\partial_zv(y,z)|^2\,dz,
\quad v(y,0)=0,
\tag{1.7}
\]
and the corresponding negative half interval show that
\(|v|^2/z^2\) is integrable on these cylinders. Since
\(t^{-2}\le4z^{-2}\) on \(t<|z|<2t\), its integral on the shrinking
slab tends to zero. Formula (1.7) follows first for smooth functions
by integration by parts and Cauchy--Schwarz; its boundary term at \(h\)
has the favorable sign. Density gives it for these sliced \(H^1\)
functions.

Finally every \(H^1(Q)\) function vanishing on a neighborhood of \(K\)
can be approximated by members of the smooth defining class in (D1).
Extend across the smooth outer sphere, mollify, and multiply by a fixed
smooth cutoff zero on a slightly smaller neighborhood of \(K\).
The cutoff equals one wherever the original function is not zero.
This proves (1.5) and accounts for both faces and the edge.

### 1.3 A full-dimensional convex body

If \(\dim_{\rm aff}K=3\), then
\[
V(K)=\{v\in H:v=0\text{ a.e. in }\operatorname{int}K\}.
\tag{1.8}
\]
One inclusion is immediate. For the other, \(K\) is the closure of
its interior, and its compact boundary has the finite Lipschitz
chart cover described above. The global \(H^1\) trace from the interior
is zero and equals the exterior trace in each chart. Flatten a chart
as \(x_3=g(x_1,x_2)\), where \(g\) is Lipschitz. In the vertical
coordinate \(s=x_3-g(x_1,x_2)\), use (1.7) on the exterior side and
the zero interior function on the other side. Cut off the region
\(|s|<t\). The derivative costs are controlled by
\((1+\|\nabla g\|_\infty)|v|/t\) in \(t<|s|<2t\), and hence tend
to zero by (1.7). A finite smooth partition of unity, together with
the already zero interior part, produces approximations zero near
\(K\). Mollification with the final cutoff used after (1.7) proves
(1.8). This also proves (D2) for every individual smooth body.

The graph cover shows \(|\partial K|=0\), and each nonempty relatively
open boundary patch has positive two-dimensional Hausdorff measure.
Projection of a graph onto its planar base proves the latter assertion.

### 1.4 Precisely quasi-everywhere zero

The definition of \(V(K)\), quasi-everywhere convergence from (1.1),
and smooth approximation show that every \(v\in V(K)\) has
\(\widetilde v=0\) quasi-everywhere on \(K\). To check the converse in
the present convex cases, a capacity-zero set has zero volume. It
also has zero surface measure on any fixed compact planar patch:
apply the continuous planar \(H^1\)-to-\(L^2\) trace bound to capacity
cutoffs equal to one near that set. Smooth approximation, (1.1), and
that trace bound show that the quasi-continuous representative and
the planar trace agree almost everywhere on such a patch.

Thus quasi-everywhere zero implies the right side of (1.8) for a body,
the right side of (1.5) for a screen, and imposes no restriction for a
line or point. Equations (1.3)--(1.8) give the reverse inclusion.
This proves (A1), not just vanishing with respect to volume. A planar
screen with relative interior has positive capacity, since its trace
on a fixed positive-area patch cannot be one for a sequence of
cutoffs with \(H^1\) norm tending to zero.

## 2. Both Mosco conditions for arbitrary convex Hausdorff sequences

Write \(K_j=\overline{B_j}\), and let \(K_j\to K\) in Hausdorff distance.

### 2.1 Strong recovery

For \(v\in V(K)\), choose smooth \(v^{(n)}\) zero near \(K\) with
\(\|v^{(n)}-v\|_{H^1(Q)}\to0\). For each fixed \(n\), Hausdorff
convergence puts all of \(K_j\) in that zero neighborhood for sufficiently
large \(j\). Therefore \(v^{(n)}\in V(B_j)\) for those \(j\).
A diagonal choice \(n(j)\to\infty\) gives
\(v_j=v^{(n(j))}\to v\) strongly. No convexity or capacity comparison
between \(K_j\) and \(K\) is needed for this direction.

### 2.2 Weak closure: convexity at the screen

Let a subsequence, still indexed by \(j\), have
\(v_j\in V(B_j)\), \(v_j\rightharpoonup v\) in \(H^1(Q)\).
If \(K\) has dimension three, every compact subset of
\(\operatorname{int}K\) is in \(B_j\) eventually.
For completeness, the support functions obey
\[
 \sup_{|n|=1}|h_{K_j}(n)-h_K(n)|\le d_H(K_j,K).
\tag{2.1}
\]
If a compact set \(T\subset\operatorname{int}K\) has distance
\(\rho>0\) from \(\partial K\), then
\(h_K(n)-n\cdot x\ge\rho\) for every \(x\in T,|n|=1\).
A separating supporting plane for any \(x\notin B_j\) contradicts
(2.1) once the Hausdorff error is below \(\rho\). Consequently
\(v=0\) a.e. in \(\operatorname{int}K\), and (1.8) applies.

Suppose next that \(K\) is a screen in \(z=0\), and set
\(\epsilon_j=d_H(K_j,K)\). All of \(B_j\) lies in
\(|z|\le\epsilon_j\). Its orthogonal planar projection is an open
convex set, and the closures of these projections converge to \(K\).
The two-dimensional version of the support argument (2.1) shows that
every compact planar patch \(T\subset\operatorname{relint}K\) is in
that projection eventually. For almost every \(y\in T\), the vertical
fiber \(B_j\cap(\{y\}\times\mathbb R)\) is a nonempty open interval
contained in \([-\epsilon_j,\epsilon_j]\), and the absolutely
continuous sliced representative of \(v_j(y,\cdot)\) is zero throughout
that interval. Choose any point \(z_j\) in it. The fundamental theorem
of calculus and Cauchy--Schwarz give
\[
|v_j(y,0)|^2
 \le\epsilon_j\int_{-\epsilon_j}^{\epsilon_j}
                       |\partial_zv_j(y,z)|^2\,dz.
\]
Integration proves
\[
\|\gamma_0v_j\|_{L^2(T)}^2
       \le\epsilon_j\|\partial_zv_j\|_{L^2(Q)}^2\longrightarrow0.
\tag{2.2}
\]
The cylinder used here is inside \(Q\) for all large \(j\), since
\(K\subset\overline{B_R}\Subset Q\). The fixed trace map is continuous,
so the weak limit has \(\gamma_0v=0\) on every such patch \(T\).
Exhaust the relative interior and apply (1.5). The two faces have the
same zero trace; (1.3) pays the edge. No graph description or uniform
thickness of the \(B_j\)'s was assumed.

If \(K\) has dimension at most one, (1.3)--(1.4) give \(V(K)=H\),
so weak closure has no additional condition. These cases prove the
second Mosco condition for every subsequence. Applying the real proof
to both components proves complex Mosco convergence.

## 3. Full outgoing form, its actual kernel and strong recovery

### 3.1 All-mode bounds and the compact perturbation

Put \(z=kL>0\) and \(h_\ell=h_\ell^{(1)}=j_\ell+i y_\ell\).
The Wronskian \(j_\ell y_\ell'-j_\ell'y_\ell=z^{-2}\) shows that
\(h_\ell(z)\ne0\) and
\[
\operatorname{Im}\tau_\ell
       =\frac{1}{kL^2|h_\ell(kL)|^2}>0
       \quad\text{for EVERY }\ell\ge0.
\tag{3.1}
\]
We record useful bounds with no deletion of low or resonant modes.
For real \(z>0\),
\[
 |h_\ell(z)|^2
 =\sum_{m=0}^{\ell}
 \frac{(2m)!(\ell+m)!}{4^m(m!)^2(\ell-m)!}\,z^{-2m-2}.
\tag{3.2}
\]
For instance, the finite outgoing formula
\(h_\ell(z)=(-i)^{\ell+1}e^{iz}Q_\ell(i/z)/z\), with
\[
Q_\ell(w)=\sum_{m=0}^\ell
                 \frac{(\ell+m)!}{m!(\ell-m)!}(w/2)^m,
\]
follows from the radial recurrence and the \(\ell=0,1\) initial values.
In the modulus square, writing
\(|zh_\ell(z)|^2=\sum b_mz^{-2m}\), the radial ODE gives
\(b_0=1\) and
\[
b_m=\frac{(2m-1)[\ell(\ell+1)-m(m-1)]}{2m}\,b_{m-1}.
\]
This gives exactly (3.2). The same identity is explicitly carried in
the fixed C139 proof, §2.1, equation (6).

The coefficient of each common power in \(|h_{\ell-1}|^2\) divided
by that in \(|h_\ell|^2\) is \((\ell-m)/(\ell+m)\le1\).
Thus \(|h_{\ell-1}(z)|\le|h_\ell(z)|\) for \(\ell\ge1\).
The recurrence
\(h_\ell'=h_{\ell-1}-(\ell+1)h_\ell/z\) gives
\[
 \left|\tau_\ell+\frac{\ell+1}{L}\right|\le k.
\tag{3.3}
\]
For \(\ell=0\) this follows directly from
\(\tau_0=ik-1/L\). Also, logarithmically differentiating the positive
sum (3.2) gives
\[
\operatorname{Re}\tau_\ell\le-1/L.
\tag{3.4}
\]

Define \(\Lambda_0Y_{\ell m}=-(\ell+1)Y_{\ell m}/L\).
In spectral sphere norms, (3.3) shows that \(\Lambda_k\) is bounded
\(H^{1/2}\to H^{-1/2}\), and that
\(E=\Lambda_k-\Lambda_0\) is bounded \(L^2(S_L)\to L^2(S_L)\)
with norm at most \(k\).
Therefore
\[
a_0(u,v)=\int_Q(\nabla u\cdot\nabla\bar v+u\bar v)
                       -\langle\Lambda_0\gamma u,\gamma v\rangle
\tag{3.5}
\]
is Hermitian coercive on \(H\), and
\[
a-a_0=-(k^2+1)(u,v)_{L^2(Q)}
                         -\langle E\gamma u,\gamma v\rangle
\tag{3.6}
\]
is compact \(H\to H'\). Here the volume embedding
\(H^1(Q)\hookrightarrow L^2(Q)\) and the trace embedding
\(H^1(Q)\to L^2(S_L)\) are compact. The trace statement follows
from the continuous \(H^{1/2}(S_L)\) trace and the compact inclusion
of that space in \(L^2(S_L)\).
In addition (3.4) gives the convenient uniform inequality
\[
\|v\|_{H^1(Q)}^2
 \le \operatorname{Re}a(v,v)+(k^2+1)\|v\|_{L^2(Q)}^2.
\tag{3.7}
\]

The full outgoing extension of trace \(g\) is
\[
 \sum_{\ell,m}g_{\ell m}
          \frac{h_\ell(kr)}{h_\ell(kL)}Y_{\ell m}(\omega),
              \qquad r\ge L.
\tag{3.8}
\]
The normalization of \(Y_{\ell m}\) on \(S_L\) is continued along
radial rays. Formula (3.3), applied at every radius, gives on any
fixed exterior annulus
\[
\left|\frac{h_\ell(kr)}{h_\ell(kL)}\right|
 \le e^{k(r-L)}(L/r)^{\ell+1},\quad
\left|\partial_r\frac{h_\ell(kr)}{h_\ell(kL)}\right|
 \le\left(k+\frac{\ell+1}{r}\right)
                  e^{k(r-L)}(L/r)^{\ell+1}.
\tag{3.9}
\]
Integration in \(r\) bounds its \(H^1\) norm by the
\(H^{1/2}\) norm of \(g\), since the integrated square of the radial
power is \(O((\ell+1)^{-1})\). The finite polynomial formula for each
mode and (3.9) at one sphere \(L_1>L\) give exponential decay in
\(\ell\) for the far-region bounds on \(r\) times each mode.
Their differentiated polynomial bounds gain only powers of \(\ell\).
Consequently the series and the radiation calculation can be summed
uniformly away from \(S_L\); (3.8) is the full outgoing solution.
This also explains the weak normal trace \(\Lambda_kg\).

### 3.2 The limiting kernel is zero

A compact convex \(K\subset\overline{B_R}\) has connected complement.
For \(x\notin K\), let \(y\) be its nearest point in \(K\). Convexity
gives \((x-y)\cdot(z-y)\le0\) for every \(z\in K\), so the ray
\(x+t(x-y)\), \(t\ge0\), stays outside \(K\) and reaches a large
enclosing sphere. Paths on that sphere connect such rays. The same
construction, stopped at an intermediate enclosing sphere inside \(Q\),
shows \(Q\setminus K\) is connected.

Let \(v\in V(K)\) solve \(a(v,w)=0\) for all \(w\in V(K)\).
Using \(w=v\), the imaginary part and (3.1) give
\[
0=\sum_{\ell,m}\operatorname{Im}\tau_\ell
                            |(\gamma v)_{\ell m}|^2.
\tag{3.10}
\]
The series follows by boundedness of the DtN pairing and partial-sum
approximation; all its terms are nonnegative and each weight is
strictly positive. Hence \(\gamma v=0\). No positive lower bound
uniform in \(\ell\) was used.

There is also zero weak normal trace on \(S_L\): test the homogeneous
form with arbitrary smooth functions supported in a collar of \(S_L\),
which belong to \(V(K)\); the DtN term is already zero. Extend \(v\)
by zero outside \(Q\). Its zero Dirichlet trace makes the extension
\(H^1_{\rm loc}\), and the just established weak flux identity shows
that it solves Helmholtz across \(S_L\). Tests compactly supported
off \(K\) already lie in \(V(K)\), so this extension solves Helmholtz
on all of \(\mathbb R^3\setminus K\). It vanishes outside \(Q\).
Interior regularity and unique continuation on the connected complement
give \(v=0\) off \(K\). For a body, (1.8) gives zero also in its interior
and its boundary has zero volume. For a screen, line or point, \(K\)
itself has zero volume. Thus \(v=0\) as an entire \(H^1(Q)\) vector.

Restricting (3.5)--(3.6) to the closed subspace \(V(K)\) gives a
coercive isomorphism plus a compact operator. Fredholm index zero
and the zero kernel just proved give an inverse on the full \(V(K)'\).
This is the limit inverse required by the Mosco argument, now paid.

For the physical load, glue \(u_K\) to \(p\) plus (3.8) for the trace
\(\gamma u_K-\gamma p\). The load \(\ell_p\) is exactly what makes
the weak conormal traces match across \(S_L\). Hence the glued field
is \(H^1_{\rm loc}\), solves Helmholtz off \(K\), and has outgoing
scattered part. Its complete source is supported on \(K\).
For each smooth \(B_j\), the actual material-zero field satisfies the
same variational identity by integration by parts on its exterior
and its entire zero inner trace. Uniqueness therefore identifies
the variational vector with the original physical field.

### 3.3 Deriving, rather than assuming, the uniform inverse

We give the compactness proof, retaining the exact functional-analytic
input of Chandler-Wilde--Hewett--Moiola--Besson (2021), §2.3,
Lemma 2.5, arXiv:1909.05547v2, DOI 10.1007/s00211-021-01182-y.
Its precise content is: closed subspaces \(W_j\) Mosco-converging
to \(W\), and a bounded compactly perturbed coercive form invertible
on \(W\), imply eventual uniform invertibility on \(W_j\) and
strong convergence for every fixed ambient load. Its convex sets
are functional subspaces, not physical convex obstacles. Section 2
above supplies the independent physical-domain input.

Suppose the inverses on \(V_j=V(B_j)\) were unbounded along a
Hausdorff-convergent sequence. By their already established individual
invertibility there would be \(v_j\in V_j\) with
\[
\|v_j\|_H=1,\qquad
\sup_{\substack{w\in V_j\\\|w\|_H=1}}|a(v_j,w)|\longrightarrow0.
\tag{3.11}
\]
Pass to a weak subsequence \(v_j\rightharpoonup v\). The weak Mosco
condition gives \(v\in V(K)\); strong recovery \(w_j\to w\) for
each \(w\in V(K)\) gives \(a(v,w)=0\). The limiting inverse yields
\(v=0\). Compact volume embedding gives \(\|v_j\|_2\to0\);
(3.11) gives \(a(v_j,v_j)\to0\). Inequality (3.7) contradicts
\(\|v_j\|_H=1\).

For completeness, there is a single uniform bound over all smooth
convex \(B\Subset B_R\), as asserted in (A2). Otherwise choose a
sequence violating successively larger bounds. Nonempty compact
subsets of the compact ball \(\overline{B_R}\) have a Hausdorff
convergent subsequence: take finite \(2^{-n}\)-nets of the ball and
diagonalize the finitely many possible visited net cells. Convexity
passes to the Hausdorff limit by approximating the two endpoints of
each segment; nonemptiness passes by selecting one point per set.
Thus the preceding contradiction applies to that subsequence.

### 3.4 Strong whole-field and whole-source convergence

For a fixed ambient load \(F\in H'\), the bound just proved makes
the solutions \(u_j\in V_j\) bounded. The same weak-limit and recovery
test argument identifies every subsequential weak limit with the
unique \(u\in V(K)\) satisfying \(a(u,\cdot)=F|_{V(K)}\).
Thus \(u_j\rightharpoonup u\). For \(e_j=u_j-u\), expand
\[
a(e_j,e_j)
 =F(u_j)-a(u_j,u)-a(u,u_j)+a(u,u)\longrightarrow0.
\tag{3.12}
\]
Here \(a(u,u)=F(u)\), and every other convergence follows from weak
convergence and bounded sesquilinearity; no test \(u\in V_j\) was
asserted. Compact volume convergence and (3.7) give \(e_j\to0\)
in \(H\). Loads \(F_j\to F\) are handled by subtracting the solutions
for \(F_j\) and \(F\) on \(V_j\) and applying the uniform inverse.

For \(F=\ell_p\) these are the original physical fields. Let
\(\chi\in C_c^\infty(Q)\) be one on a neighborhood of
\(\overline{B_R}\). Each whole-space \(T_{B_j}\), and \(T_K\), is
supported there. For every \(\varphi\in H^1(\mathbb R^3)\),
\[
\begin{split}
\langle T_{B_j}-T_K,\varphi\rangle
 &=-\int_Q\nabla(u_{B_j}-u_K)\cdot\nabla(\chi\varphi)
       +k^2\int_Q(u_{B_j}-u_K)\chi\varphi,\\
|\langle T_{B_j}-T_K,\varphi\rangle|
 &\le C_{\chi,k}\|u_{B_j}-u_K\|_{H^1(Q)}
                              \|\varphi\|_{H^1(\mathbb R^3)}.
\end{split}
\tag{3.13}
\]
The distributional pairing is bilinear here; using conjugate test
functions gives the identical anti-dual norm bound. It follows that
the complete sources converge strongly in ambient \(H^{-1}\).
Neither side has been restricted to energy-domain tests. In a screen
chart away from the edge this distribution includes the sum of the
weak conormal reactions from both faces. At the edge the full
distribution (3.13) retains any reaction as well. No wall \(L^2\)
conormal norm or surface-measure representation was needed.

## 4. The exact sphere input and its nonsmooth consumer

We explicitly distinguish the material-zero reference field \(u_A\)
from its mathematical continuation \(\widetilde U_A\).

### 4.1 Exact accepted and historical input, at its original domain

The native fact f0504a2b98a31670, parts 1 and 5, says the following
in the present notation. For a fixed sphere \(A=B_{a_*}(c)\), its
actual complex nonzero exterior satisfies (W): every complete connected
component is unbounded. With \(\overline A\subset B_R\), \(L>R\),
there are positive response-and-volume tolerances such that every
legal known \(D\subset B_R\) meeting those tolerances and every
distinct legal same-FF4 competitor \(B\) satisfy
\[
                        \overline B\Subset D.
\tag{4.1}
\]
Its assertion also excludes the entire known-side filled region,
including all hidden common fluid. No initial confinement assumption
on \(B\) is present. Part 0 supplies known-side \(C^1\) continuity,
but the stronger squeeze continuity used in §6 below is proved here.
The sphere instance of (W) is paid there by the exact P1/P2 input.

Here are those precise inputs, carried in the accepted statement of
c9b870abbc056ca4 and read from the full fixed C139 proof.
Put \(A_*=ka_*\), \(t=k|x-c|\), and
\(\mu=(x-c)\cdot d/|x-c|\). With \(h_\ell=j_\ell+i y_\ell\)
and \(P_\ell(1)=1\), set
\[
 W_{A_*}(t,\mu)=\sum_{\ell=0}^{\infty}(2\ell+1)i^\ell
 \left[j_\ell(t)-\frac{j_\ell(A_*)}{h_\ell(A_*)}h_\ell(t)\right]
 P_\ell(\mu).
\tag{4.2}
\]
P1: this has a holomorphic realization on
\(\mathbb C^*\times\mathbb C\), its full series and every finite
derivative converge on compact punctured real sets, and
\[
 \widetilde U_A(x)=e^{ikd\cdot c}W_{A_*}
       \left(k|x-c|,\frac{(x-c)\cdot d}{|x-c|}\right),\quad x\ne c,
\tag{4.3}
\]
is real analytic, solves Helmholtz throughout
\(\mathbb R^3\setminus\{c\}\), agrees with the actual sphere total
field on its exterior, and is \(p+O(|x-c|^{-1})\) at real infinity.
The displayed phase is retained, so the incident field is exactly
the original coefficient-one \(p\).

Define on the whole product
\[
 W_{A_*}^{\sharp}(t,\mu)
       =\overline{W_{A_*}(\bar t,\bar\mu)}.
\]
P2: any nonconstant holomorphic disk germ \(\gamma\) into
\(\mathbb C^*\times\mathbb C\) satisfying
\[
 W_{A_*}\circ\gamma=W_{A_*}^{\sharp}\circ\gamma=0,
       \qquad t(\gamma(0))=b>0
\tag{4.4}
\]
has \(b=A_*\). This includes ramified germs, both axis values
\(\mu=\pm1\), all positive \(b\), and no hypothesis on an obstacle
or the location of its center. It does not assert removability at \(t=0\).

The exact source is paper_id local-C139, PROOF P1/P2 and §§2.1--2.6,
commit 7cc51ec9ce79bf19e49b0514fa8bfce5756096df, proof SHA-256
638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a.
Its §2.2 also supplies the elementary local analytic-set step:
if a proper common zero set of holomorphic functions in a complex
surface is nonisolated at a point, it contains a nonconstant
holomorphic disk germ through that point. In the stated source,
Weierstrass preparation gives finitely many local branches; a finite
power substitution resolves their finite local monodromy, and
restriction of the other defining functions retains whole branches
or isolated points. The source's proof was read at this fixed identity,
including its all-positive-radius scope and physical §§3--6.
We do not use smooth-obstacle uniqueness as a theorem about \(K\).

### 4.2 Off the reference sphere, the continuation has zero area of zeros

Consider real \((t,\mu)\) with \(t>0\), \(t\ne A_*\), and
\(\mu\in[-1,1]\), at which \(W_{A_*}=0\). Its reflected function
also vanishes there. The common complex zero set is proper, since
\(W_{A_*}\) is not identically zero by P1. If this common zero were
nonisolated in \(\mathbb C^*\times\mathbb C\), the local branch
statement just recalled would give a germ (4.4) at that same positive
radius, contradicting P2. Thus every such real zero is isolated in
the common complex zero set.

There are only countably many of these real pairs: a discrete subset
of a second-countable space is countable, by assigning to each point
a basis neighborhood containing no other member. The real inverse
image under \(x\mapsto(t(x),\mu(x))\) of each pair is a circle,
or a single axis point when \(\mu=\pm1\). Therefore
\[
\mathcal H^2\{x\notin\{c\}\cup S_{a_*}(c):
                         \widetilde U_A(x)=0\}=0.
\tag{4.5}
\]
Accumulation towards the center or towards the reference sphere
does not affect this countable-union conclusion. This proof uses
P2 only inside its original \(\mathbb C^*\times\mathbb C\) domain.
It does not require nonzero normal derivative, a regular zero,
or an analytic parametrization of a limiting wall.

### 4.3 Exact identification on a nonsmooth convex exterior

Suppose a compact convex \(K\subset\overline{B_R}\) has the
capacitary physical field \(u_K\) from §3, and this field agrees
with the sphere field on one far exterior annulus. Both \(U_K\)
and \(\widetilde U_A\) solve Helmholtz on
\[
                   (\mathbb R^3\setminus K)\setminus\{c\}.
\tag{4.6}
\]
This domain is connected. We already proved connectedness of the
complement of \(K\). A connected open subset of three-space is
polygonally path-connected, and removing a point preserves this:
replace the portion of a path through a small ball centered at
that point by an arc on its sphere, with the ball inside the
open set. If the point is outside the open set, nothing changes.
Consequently analytic unique continuation identifies
\[
                  U_K=\widetilde U_A\quad\text{on (4.6)}.
\tag{4.7}
\]
All three possible locations of \(c\) are covered; no trace or
extension is claimed at \(c\) itself.

If \(K\) is a full-dimensional convex body, consider a boundary
chart avoiding \(c\). Formula (1.8) gives zero trace of \(u_K\)
from its exterior. Formula (4.7) identifies its exterior restriction
with a function analytic across that chart. The trace of that
analytic function is its pointwise restriction to the Lipschitz
graph. Hence \(\widetilde U_A=0\) for \(\mathcal H^2\)-almost
every point of the chart. Continuity of \(\widetilde U_A\) and
positive area of every nonempty relatively open boundary patch
upgrade this to all points of that chart.

If a boundary point different from \(c\) were off \(S_{a_*}(c)\),
a small boundary patch separated from both the sphere and \(c\)
would now contradict (4.5). Nor can \(c\) be an isolated exceptional
boundary point: the Lipschitz boundary has nontrivial patches in
arbitrarily small neighborhoods of \(c\), disjoint from the reference
sphere, and such a patch minus one point still has positive area.
Thus
\[
                         \partial K\subset S_{a_*}(c).
\tag{4.8}
\]
This forces \(K=\overline A\). To verify the material step without
assuming its center is inside \(K\), take \(x\in\operatorname{int}K\).
Every line through \(x\) meets \(K\) in a closed interval with two
boundary endpoints. By (4.8) both endpoints lie on the reference
sphere, so that interval is the full sphere chord through \(x\).
In particular \(x\in A\), and every point of \(A\) belongs to one of
these chords. Thus \(A\subset K\subset\overline A\), as claimed.

If \(K\) is a screen, take any patch compact in its relative interior
and away from \(c\). Equations (1.5) and (4.7) give zero trace of
the same analytic \(\widetilde U_A\) from both half cylinders,
and therefore its pointwise zero restriction to the entire patch.
A planar set with relative interior has positive planar area,
whereas its intersection with a sphere has zero planar area.
There is a positive-area patch separated from that sphere and
from \(c\), contradicting (4.5). The screen alternative is excluded,
including screens through \(c\).

If \(K\) has affine dimension at most one, \(V(K)=H\).
Integration by parts for the entire plane wave shows
\(a(p,v)=\ell_p(v)\) for every \(v\in H\). Uniqueness in §3
then gives \(u_K=p\), with zero scattered field and zero source.
But the reference sphere's scattered field is nonzero. Otherwise,
its outgoing expansion (or Rellich's conclusion) would give
\(U_A=p\) on its exterior, and the zero sphere trace would contradict
\(|p|=1\) there. Thus it cannot agree on a far annulus with \(u_K=p\).

We have proved, with weak traces paid and without declaring \(K\)
a smooth obstacle:
\[
\text{a compact convex capacitary field agreeing outside with }U_A
                     \ \Longrightarrow\ K=\overline A.
\tag{4.9}
\]

## 5. Complete original matched-pair consumer

Suppose part B of S.md were false. For each positive integer \(j\)
choose a legal known \(D_j\) with closure in \(B_R\), such that
\[
\|u_{D_j}-u_A\|_{H^1(Q)}\longrightarrow0,\qquad
|D_j\triangle A|\longrightarrow0,
\tag{5.1}
\]
and a distinct convex legal \(B_j\) with \(F_{B_j}=F_{D_j}\).
All data are the same original \(k,d,p\). For large \(j\), the
accepted entrance (4.1) applies:
\(\overline{B_j}\Subset D_j\).
It is at this point, not as an a priori competitor restriction,
that \(\overline{B_j}\subset B_R\) is obtained.

Choose a Hausdorff convergent subsequence of \(\overline{B_j}\)
with nonempty compact convex limit \(K\). Parts 2--3 give
\[
u_{B_j}\longrightarrow u_K \quad\hbox{strongly in }H^1(Q),
\qquad T_{B_j}\longrightarrow T_K
                    \quad\hbox{strongly in }H^{-1}(\mathbb R^3).
\tag{5.2}
\]
This excludes a divergent response branch without any separately
assumed inverse or Rellich multiplier bound. It also specifies the
entire reaction in the bounded branch.

For each \(j\), full complex far-field equality gives equality of
the outgoing fields outside a large sphere by their complete
outgoing expansion. Because \(G_{D_j}\) is connected and
\(\overline{B_j}\Subset D_j\), unique continuation gives
\(U_{B_j}=U_{D_j}\) on all of \(G_{D_j}\).
In particular the two fields agree on the fixed annulus
\(B_L\setminus\overline{B_R}\).
Passing to (5.1)--(5.2) yields \(U_K=U_A\) on that annulus.
This is enough for (4.7) and (4.9). Therefore
\[
                              K=\overline A.
\tag{5.3}
\]
No containment of \(K\) in \(\overline A\) was assumed or inferred
merely from convergence of material volumes. The argument also
allows thin protrusions in the known \(D_j\)'s in part B.

It remains essential to exclude (5.3). Strong convergence could make
the field difference tend to zero; we do not claim a nonzero limit.
Define the actual shell and shell field
\[
\Omega_j=D_j\setminus\overline{B_j},\qquad
w_j=U_{B_j}|_{\Omega_j}.
\tag{5.4}
\]
Both complete boundary components have zero trace. The inner trace
is the physical Dirichlet condition. The outer trace is zero because
\(U_{B_j}=U_{D_j}\) just outside \(\partial D_j\) and \(U_{B_j}\)
is analytic across that wall, which is a positive distance from
\(\overline{B_j}\) for this fixed \(j\). Thus the zero extension of
\(w_j\) belongs to \(H^1_0(\Omega_j)\), and in the whole space is
exactly \(u_{B_j}-u_{D_j}\).

The field \(w_j\) is nonzero. If it vanished on the nonempty shell,
then it would vanish on a nonempty open part of the connected
exterior of \(B_j\); unique continuation would give \(U_{B_j}=0\)
throughout that exterior, contradicting \(p+O(1/r)\) at infinity.
The shell can be treated with all its components; no component
selection or uniform amplitude lower bound is used.

Testing its Helmholtz equation with \(w_j\) on the smooth shell gives
\[
\|\nabla w_j\|_2^2=k^2\|w_j\|_2^2.
\tag{5.5}
\]
The three-dimensional whole-space Sobolev inequality for its zero
extension, followed by Hölder, gives
\[
0<\|w_j\|_2^2
 \le|\Omega_j|^{2/3}\|w_j\|_6^2
 \le C_S|\Omega_j|^{2/3}\|\nabla w_j\|_2^2
 = C_S k^2|\Omega_j|^{2/3}\|w_j\|_2^2.
\]
Hence every actual shell satisfies
\[
                      |\Omega_j|\ge(C_Sk^2)^{-3/2}>0.
\tag{5.6}
\]
This is the actual-shell volume mechanism already present in C043;
it applies at each original amplitude, even when \(w_j\to0\).

Convex Hausdorff convergence to the full ball in (5.3) implies
\(|B_j|\to|A|\). Indeed, (2.1) gives
\(B_{a_*-\epsilon_j}(c)\subset B_j
\subset B_{a_*+\epsilon_j}(c)\), for Hausdorff error
\(\epsilon_j<a_*\). Also (5.1) gives \(|D_j|\to|A|\).
Strict nesting now yields
\[
                         |\Omega_j|=|D_j|-|B_j|\to0,
\tag{5.7}
\]
contrary to (5.6).

This contradiction proves the existence of the fixed positive
tolerances in part B. More explicitly, if no such two tolerances
existed one could take both proposed tolerances equal to \(1/j\),
producing exactly (5.1). The preceding argument excludes that
sequence. The constants therefore precede every known obstacle and
every convex competitor.

## 6. The ordinary geometric topology: a filled-core C0 squeeze

We finally prove the topology claimed in part C; this does not
require a boundary derivative estimate.
Let smooth legal \(D_j\) satisfy
\[
B_{a_*-\epsilon_j}(c)\subset D_j
       \subset B_{a_*+\epsilon_j}(c),\qquad \epsilon_j\downarrow0.
\tag{6.1}
\]
Choose once \(R,L\) with
\(\overline{B_{3a_*/2}(c)}\subset B_R\Subset B_L=Q\).
We show \(V(D_j)\) Mosco-converges to \(V(\overline A)\) directly.
Every defining smooth function zero near \(\overline A\) belongs
to \(V(D_j)\) eventually by the outer inclusion; diagonal recovery
proves the strong condition. If \(v_j\in V(D_j)\) converges weakly
in \(H^1(Q)\), each compact subset of \(A\) is in \(D_j\) eventually
by the inner inclusion. Its weak limit is zero a.e. in \(A\), hence
belongs to \(V(\overline A)\) by (1.8). This proves the weak condition.

The form is still the fixed full outgoing form. Its limit on
\(V(\overline A)\) is invertible by §3.2. The argument
(3.11)--(3.12), which uses just these two Mosco conditions,
gives
\[
                       u_{D_j}\longrightarrow u_A
                                  \quad\hbox{in }H^1(Q).
\tag{6.2}
\]
Each individual \(D_j\) has its unique actual solution; alternatively,
its connected complete exterior and the same kernel proof give
its variational inverse. No uniform regularity of the \(D_j\)'s
was used in deriving (6.2). Also
\[
|D_j\triangle A|
\le |B_{a_*+\epsilon_j}(c)\setminus
                         B_{a_*-\epsilon_j}(c)|\longrightarrow0.
\tag{6.3}
\]

Equations (6.2)--(6.3) imply a uniform positive squeeze tolerance for
the two tolerances in part B. If no such tolerance existed, choose
a violating \(D_j\) with squeeze width below \(1/j\); it would
contradict (6.2)--(6.3). Choose that tolerance below \(a_*/2\).
Part B then proves the complete convex-competitor conclusion.

A smooth radial graph with \(\|f\|_{C^0}<\delta\) has positive
radius and a smooth embedded boundary, connected material and
exterior, and satisfies the squeeze. No derivative of \(f\) needs
to be uniformly small. If instead \(D=\Phi(A)\) and
\(\sup|\Phi-I|<\delta\), its outer inclusion follows immediately.
For the inner inclusion, \(x=\Phi(y)\) implies
\(|y-x|<\delta\), so \(|x-c|<a_*-\delta\) entails
\(|y-c|<a_*\) and \(x\in\Phi(A)\). Thus this ambient \(C^0\)
neighborhood also satisfies the same squeeze, irrespective of
\(\|D\Phi-I\|\).

The proof has retained the original plane, all angular modes, the
entire sources, the two traces of a screen, center alternatives,
and the actual nonzero per-pair shell fields. The asserted conclusion
is limited to convex unknown competitors. No step supplies a Mosco
closure theorem for arbitrary varying nonconvex CB inner bodies.
