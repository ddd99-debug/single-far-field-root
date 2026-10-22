# Proof of the sphere exterior weak-nodal bridge

Execution backend: PHAROS. Author: stage11b, round 7.
Status: **AUTHOR_UNVERIFIED**, conditional on the precise C139 P1/P2
in `STATEMENT.md`. The argument below is one integrated proposition;
its internal steps are not separately claimed as verified facts.

## 1. Extracting a common holomorphic germ without a regular-zero assumption

We first prove the local ingredient used below. Let \(f,g\) be
holomorphic in a neighborhood of a point \(q\in\mathbb C^2\), with
\(f(q)=g(q)=0\), and assume that the germ of \(f\) is not identically
zero. If \(q\) is not an isolated common zero, there is a nonconstant
holomorphic disk germ through \(q\) on which both \(f\) and \(g\) vanish.
We include the construction, adapting C139 `PROOF.md` §2.2, so that
no smooth real arc, regular gradient, or unquoted analytic-set
stratification theorem is needed.

Translate \(q\) to zero. The first nonzero homogeneous Taylor part of
\(f\) is a nonzero polynomial. Choose a complex line on which it does
not vanish, and make that line the \(v\)-axis in invertible complex
linear coordinates \((u,v)\). Thus \(f(0,v)\) has a zero of finite
order \(m\ge1\) at \(v=0\). Choose \(r>0\) small enough that this is
its only zero in \(|v|\le r\). For all sufficiently small \(|u|\),
\(f(u,v)\) is nonzero on \(|v|=r\). Its number of zeros in \(|v|<r\),
counted with multiplicity, is \(m\), by the argument principle and
continuity of its integer-valued contour integral.

For \(j=1,\ldots,m\), the contour integrals
\[
 p_j(u)=\frac{1}{2\pi i}\int_{|v|=r}
            v^j\frac{\partial_v f(u,v)}{f(u,v)}\,dv
 \tag{7}
\]
are holomorphic in \(u\) and are the power sums of those \(m\) roots,
with multiplicity. Newton's identities give holomorphic elementary
symmetric functions \(e_j(u)\): \(e_0=1\) and
\(j e_j=\sum_{i=1}^j(-1)^{i-1}e_{j-i}p_i\).
Consequently the monic polynomial
\[
 P(u,v)=v^m-e_1(u)v^{m-1}+\cdots+(-1)^m e_m(u)
 \tag{8}
\]
has, for each such \(u\), exactly the same roots as \(f(u,\cdot)\) in
the chosen disk, with multiplicity. At \(u=0\), \(P(0,v)=v^m\).
These roots all tend to zero as \(u\to0\): otherwise a convergent
subsequence of roots in the closed \(v\)-disk would limit to a
nonzero root of \(P(0,v)\), which is impossible.

To handle multiple roots, let \(K\) be the field of meromorphic germs
in the one complex variable \(u\) at zero. In \(K[v]\), put
\[
 Q=P/\gcd(P,\partial_vP),
 \tag{9}
\]
with a monic greatest common divisor. In characteristic zero this
is a monic squarefree polynomial of some degree \(s\ge1\), containing
each distinct irreducible factor of \(P\) once. In particular \(Q\)
divides \(P\), \(P\) divides \(Q^m\), and the discriminant of \(Q\)
is a nonzero meromorphic germ. All coefficients in these finitely
many polynomial identities are meromorphic germs. A nonzero such germ has
only a finite-order pole or zero at zero, if any. After shrinking
the \(u\)-disk, at every \(u\ne0\) these identities can be specialized,
the discriminant is nonzero, and the distinct roots of \(P(u,\cdot)\)
are precisely the \(s\) simple roots of \(Q(u,\cdot)\). These roots
still lie in \(|v|<r\) and tend to zero.

The implicit function theorem labels the simple roots holomorphically
on small subdisks of the punctured \(u\)-disk. Continuation along paths
permutes only these \(s\) roots: along any compact path there is no
collision, and no root escapes the chosen disk. Thus the root set is
a finite unbranched covering over the punctured disk. Its monodromy
around zero is a permutation of \(s\) letters. Choose a positive
integer \(N\) divisible by the orders of its cycles. On substituting
\(u=w^N\), continuation around the puncture has trivial monodromy.
The roots can therefore be labeled by single-valued holomorphic
functions \(v_1(w),\ldots,v_s(w)\) on a punctured \(w\)-disk.
They are bounded, so the removable-singularity theorem extends them
holomorphically across zero. Their limit is zero, as proved above.

Each map
\[
 \gamma_j(w)=(w^N,v_j(w)),\qquad j=1,\ldots,s,
 \tag{10}
\]
is holomorphic, sends zero to zero, is nonconstant, and lies in
\(\{f=0\}\). These maps cover all zeros of \(f\) in a sufficiently
small product neighborhood: for \(u\ne0\), choose any \(N\)-th root
\(w\) of \(u\); the listed values \(v_j(w)\) are all the distinct
roots. At \(u=0\) the only zero in the selected disk is \(v=0\).

Now \(g\circ\gamma_j\) is a holomorphic function of \(w\) vanishing
at zero. If none of these finitely many functions is identically
zero, each has no other zeros in a sufficiently small disk. Take
one common radius for all \(j\). The coverage just proved then
makes zero the only common zero of \(f,g\) in a smaller product
neighborhood. This contradicts the assumed non-isolation. Some
\(g\circ\gamma_j\) must therefore vanish identically. Undoing the
coordinate change proves the local claim. Ramification, including
\(\gamma_j'(0)=0\), causes no difficulty because (10) is nonconstant.

Only elementary one-variable holomorphic facts, polynomial algebra
over a meromorphic-function field, and the displayed finite-covering
construction have been used in this internal step. There is no
global finiteness or proper-projection assumption on the original
common-zero set.

## 2. Isolated meridional zeros, including the axis

Let \(q=(b,\eta)\in S_A\), so \(b>A>0\) and \(\eta\in[-1,1]\).
By P1, \(W_A\) and \(W_A^\sharp\) are holomorphic in a full complex
neighborhood of \(q\); in particular, \(\eta=1\) and \(\eta=-1\)
are not boundaries of their holomorphic domain. Since both coordinates
of \(q\) are real,
\[
 W_A(q)=0,\qquad W_A^\sharp(q)=\overline{W_A(q)}=0.
 \tag{11}
\]
The germ of \(W_A\) at \(q\) is not identically zero. Otherwise the
holomorphic identity theorem on the connected domain
\(\mathbb C^*\times\mathbb C\) would make \(W_A\) identically zero,
contradicting P1's actual far-region behavior.

If \(q\) were a non-isolated common zero of these two holomorphic
functions, Section 1 would give a nonconstant common holomorphic
germ through \(q\). Choose its representative in a neighborhood
where \(t\ne0\). Its initial \(t\)-coordinate is the positive real
number \(b>A\). P2 would give \(b=A\), a contradiction. Thus \(q\)
is an isolated point of the **complex** common-zero set, and hence
is isolated in its real subset \(S_A\).

Continuity of \(W_A\) makes \(S_A\) relatively closed in \(Q_A\).
A compact subset \(K\subset Q_A\) meets \(S_A\) in only finitely many
points: an infinite intersection would have an accumulation point
in \(K\), which closedness places in \(S_A\), contradicting its
isolation. The compact sets
\([A+1/n,A+n]\times[-1,1]\), \(n=1,2,\ldots\), cover \(Q_A\).
Therefore \(S_A\) is at most countable.

Consider the continuous orbit map
\[
 \pi:G_0\longrightarrow Q_A,\qquad \pi(x)=(t(x),\mu(x)).
 \tag{12}
\]
It is onto. P1 and the nonzero factor \(e^{ikd\cdot c}\) give
\[
 Z_0=\pi^{-1}(S_A),\qquad O_0=\pi^{-1}(Q_A\setminus S_A).
 \tag{13}
\]
The fibers of \(\pi\) are exactly (5). For \(|\mu|<1\) the fiber
is the circle in the plane \((x-c)\cdot d=t\mu/k\), centered at
\(c+(t\mu/k)d\), of radius \((t/k)\sqrt{1-\mu^2}>0\).
For \(\mu=\pm1\) its radius is zero and it is a single point.
Different \((t,\mu)\) have disjoint fibers. If \(K_0\subset G_0\)
is compact, \(\pi(K_0)\) is compact in \(Q_A\), so only finitely
many zero fibers can meet \(K_0\). This proves the zero-set assertion.

This classification allows higher-order and critical zeros of the
field; no inference from the rank of its real or complex gradient
was used. It rules out accumulations at any interior exterior point,
including an axis point. It imposes no global finiteness assumption
on components approaching the excluded sphere. The far-region bound
below in addition rules out zeros sufficiently far away, but global
finiteness is not needed.

## 3. Paths in the punctured meridional strip

Write \(Q_A^\circ=(A,\infty)\times(-1,1)\). We prove directly that
\(Q_A\setminus S_A\) is path connected.

First take two points in \(Q_A^\circ\setminus S_A\). If they agree,
use the constant path. Otherwise their straight segment is compact
and stays in the open convex strip \(Q_A^\circ\). It meets \(S_A\)
at a finite set of points \(z_1,\ldots,z_J\). Around each such point
choose a sufficiently small closed Euclidean disk, contained in
\(Q_A^\circ\), whose only point of \(S_A\) is its center. Choose the
disks mutually disjoint and disjoint from the two endpoints. This
is possible by local isolation and the finiteness of the list.
Replace the diameter of the original segment inside each disk by
one of the two semicircles on that disk's boundary. The boundaries
contain no points of \(S_A\). The resulting finite concatenation
of segments and semicircles is a path in
\(Q_A^\circ\setminus S_A\) between the two points.

Now take a point \((b,1)\in Q_A\setminus S_A\), if present. Since
\(W_A(b,1)\ne0\), continuity gives \(\epsilon>0\) such that the
segment \(\{(b,\mu):1-\epsilon\le\mu\le1\}\) has no zero and its
other endpoint is in \(Q_A^\circ\). The same argument, with
\(-1\le\mu\le-1+\epsilon\), works at a nonzero point \((b,-1)\).
Every nonzero boundary point of the real strip can thus be joined
to its interior. Combining these short segments with the preceding
construction proves the asserted path connectedness, including both
axis edges of the orbit space.

Each constructed path is compact and stays at \(t>A\). Thus it only
uses finitely many zero detours even if infinitely many other zero
fibers approach the excluded boundary or leave every compact set.
No statement about a selected component's boundary is part of this
argument.

## 4. Lifting the paths to the complete three-dimensional exterior

Fix a unit vector \(e\in d^\perp\). The map
\[
 \sigma_e(t,\mu)
   =c+\frac{t}{k}\big(\mu d+\sqrt{1-\mu^2}\,e\big),
       \qquad (t,\mu)\in Q_A,
 \tag{14}
\]
is a continuous section of \(\pi\), including at \(\mu=\pm1\).
It is only continuity that is required there; no nonsingular
coordinate chart on the axis is asserted. By (13), it sends
\(Q_A\setminus S_A\) into \(O_0\).

For any \(x\in O_0\), its fiber is either a circle on which \(U_0\)
is the same nonzero value, or an axis singleton. In the circle case
a rotation about \(c+\mathbb R d\) gives a path inside that fiber
from \(x\) to \(\sigma_e(\pi(x))\). In the singleton case these two
points already coincide. Given \(x,y\in O_0\), Section 3 gives a
path from \(\pi(x)\) to \(\pi(y)\) in \(Q_A\setminus S_A\).
Apply \(\sigma_e\), attach the fiber path from \(x\) at the start,
and attach the reverse fiber path to \(y\) at the end. This is a
path in \(O_0\) from \(x\) to \(y\).

Continuity of \(U_0\) makes \(O_0\) open in \(G_0\), and hence in
\(\mathbb R^3\). P1 supplies constants \(R_0>a\) and \(C<\infty\)
such that
\[
 |U_0(x)-p(x)|\le C/|x-c|\qquad (|x-c|\ge R_0).
\]
Choose \(R>\max\{R_0,2C\}\). Since \(|p(x)|=1\) for real \(x\),
\[
 |U_0(x)|\ge\tfrac12\qquad (|x-c|>R).
 \tag{15}
\]
Thus \(O_0\) is nonempty and unbounded and contains this entire far
region. The path connectedness just proved leaves it with one
connected component, so none is bounded.

This is the three-dimensional nonseparation proof. It does not
infer nonseparation merely from the absence of a smooth zero wall,
nor invoke a Jordan-separation theorem for a boundary that has not
been shown to be a manifold.

## 5. The full weak-fragment consumer

Let \(M,w\) have the precise hypotheses of part 3 of the statement.
Section 4 makes \(O_0\) a single connected component. Since \(M\)
selects **complete** components, \(M=\varnothing\) or \(M=O_0\).

Compact essential support of \(w\) means there is a finite \(R_w\)
such that \(w=0\) almost everywhere on \(\{|x-c|>R_w\}\). If
\(M=O_0\), the first identity in (6) and (15) give

\[
 |w(x)|=|U_0(x)|\ge\tfrac12
 \quad\text{for almost every }|x-c|>\max\{R,R_w\},
\]
contradicting this vanishing on a nonempty open region of positive
volume. Hence \(M=\varnothing\). The same identity in (6) now gives
\(w=0\) almost everywhere on all of \(G_0\), including its zero set.
By hypothesis \(w=0\) almost everywhere on \(B\) as well. The sphere
\(\partial B\) has three-dimensional measure zero. Therefore \(w=0\)
almost everywhere on \(\mathbb R^3\), which is precisely the zero
\(H^1\) element.

The given gradient identity is retained as part of the admissible
weak-fragment interface. Once complete component selection is given,
the final contradiction needs only the field identity and compact
support. No multiplication of a distributional interface source by
a discontinuous mask occurs, and no assertion that
\((\Delta+k^2)w=0\) across a weak boundary is made. In particular,
possible source contributions on the reference sphere or on zero
fibers have not been discarded to obtain the contradiction.

The condition \(w=0\) in the reference material is essential to the
scope of the conclusion as a whole-space statement: without it,
an arbitrary function supported only inside the ball would satisfy
the exterior equality with \(M=\varnothing\). Such a function is
excluded by the statement and is not an actual exterior nodal
fragment. Nonzero exterior mass is the relevant notion of a nonzero
fragment here.

## 6. Exact interface to the reviewed C043 mechanism

The C043 phase032 interface already supplies complete component
selection from its actual-field limits and gives the consumer
“no bounded complex nonzero component implies no nonzero compact
fragment.” This proof has supplied the missing independent sphere
input and included that consumer explicitly for the positive-volume
reference material in the stated domain. It does not reconstruct
phase032's masks, mass lower bounds, field convergence, or two-source
identities.

Consequently, **if** an actual larger-competitor limit has already
been justified to produce the \(w,M\) of part 3 with
\(\|w\|_{L^2(G_0)}>0\), the displayed contradiction excludes that
limit. The required passage to a fixed nonempty reference, material
vanishing, support bounds and nonzero exterior mass are still
premises of that application. In particular, the original
phase032 assumptions concerning a zero-volume limiting set have
not been silently replaced by a ball. The present proof establishes
no capacity perturbation theorem and uses no claimed conclusion of
the separately assigned one-body capacity candidate.

Every application of P2 above is to the same complete \(W_A\) and its
coefficient conjugate (3). Conjugate complexification supplies a
mathematical equation satisfied at real zeros of one known field;
it supplies no second physical illumination. The translation phase
in (2), the coefficient-one plane and all angular modes are preserved
throughout. This completes the conditional author proof.
