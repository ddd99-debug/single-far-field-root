# G-002 — physical discrepancy eigendomain chain

## Exact setting

Fix the project data `\(k>0\)` and `\(d\in\mathbb S^2\)`.  Let
`\(D_1,D_2\)` be admissible sound-soft obstacles with equal complete complex
far fields for the same coefficient-one incident plane wave.  Put

\[
X_i=\mathbb R^3\setminus\overline D_i,
\qquad
\Omega_\infty=\operatorname{unb.comp}(X_1\cap X_2),
\qquad
K=\mathbb R^3\setminus\Omega_\infty,
\tag{G2.1}
\]

and

\[
A_i=K^\circ\setminus\overline D_i.
\tag{G2.2}
\]

Fix `\(i\in\{1,2\}\)` and a nonempty connected component `\(G\)` of this
specific `\(A_i\)`, with the physical side/index exactly as in ROUND009
Theorem 7.1.  No arbitrary symmetric-difference component is substituted.

## 1. Bounded open geometry and zero boundary values

The merged G-001 exterior-ball construction gives an `\(R\)` with
`\(\mathbb R^3\setminus\overline B_R\subset\Omega_\infty\)`.  Hence
`\(K\subset\overline B_R\)` is closed and bounded.  Therefore `\(A_i\)` is
open and bounded.  A connected component of an open subset of Euclidean
space is open: a small ball inside the open set is connected and must lie in
the component that it meets.  Thus `\(G\)` is nonempty, bounded, open, and
connected.

For a component of an open set,
`\(\partial G\subset\partial A_i\)`: otherwise a point in
`\(\partial G\cap A_i\)` would have a small connected ball in `\(A_i\)`
meeting `\(G\)`, and that ball would lie in `\(G\)`, contradicting that the
point is on its boundary.  From (G2.2),

\[
\partial G\subset\partial K\cup\partial D_i,
\tag{G2.3}
\]

Let `\(H=X_1\cap X_2\)`.  The same component argument gives
`\(\partial\Omega_\infty\subset\partial H\)`.  Since
`\(H=\mathbb R^3\setminus(\overline D_1\cup\overline D_2)\)`, this proves
the common-component boundary typing

\[
\partial K\subset\partial D_1\cup\partial D_2.
\tag{G2.4}
\]

Also `\(\Omega_\infty\subset X_i\)`, so `\(D_i\)` is an open subset of
`\(K\)` and hence `\(D_i\subset K^\circ\)`.  It follows that a point of
`\(\partial K\setminus\partial D_i\)` cannot lie in
`\(\overline D_i\)`.

The total field `\(u_i\)` has zero continuous value at every point of
`\(\partial G\)`:

- on `\(\partial D_i\)`, this is the sound-soft boundary condition;
- if `\(p\in\partial K\setminus\partial D_i\)`, then
  `\(p\notin\overline D_i\)` and `\(u_i\)` is a smooth Helmholtz solution in
  a full neighborhood of `\(p\)`.  By (G2.4), `\(p\)` is on the other
  obstacle boundary.  Approaching `\(p\)` from `\(\Omega_\infty\)`, the
  merged G-001 equality `\(u_i=u_j\)` and the zero boundary value of
  `\(u_j\)` give `\(u_i(p)=0\)` by continuity.

This reasoning remains on the appropriate physical exterior side and never
continues a solution through an obstacle.

## 2. The exact zero extension is globally Lipschitz

Near a point of `\(\partial D_i\)`, smooth-boundary direct-problem
regularity gives a local `\(C^1\)` representative up to the boundary and a
local `\(C^1\)` extension.  Near a point of
`\(\partial K\setminus\partial D_i\)`, `\(u_i\)` is already smooth in a full
neighborhood.  In the interior of `\(G\)`, it is a smooth Helmholtz
solution.  These are precisely the local pieces accepted by Issue #74.

The compact set `\(\overline G\)` has a finite boundary/interior cover by
such neighborhoods.  Taking smaller neighborhoods and a Lebesgue number
shows that sufficiently close pairs in `\(\overline G\)` share one local
Lipschitz bound.  For pairs farther apart, boundedness of the continuous
field supplies a Lipschitz bound after division by the positive Lebesgue
number.  Thus there is one `\(L<\infty\)` such that

\[
|u_i(x)-u_i(y)|\le L|x-y|,
\qquad x,y\in\overline G.
\tag{G2.5}
\]

Define the exact zero extension

\[
W(x)=E_G(u_i|_G)(x)=
\begin{cases}
u_i(x),&x\in G,\\
0,&x\notin G.
\end{cases}
\tag{G2.6}
\]

For `\(x\in G\)` and `\(y\in G^c\)`, choose a nearest
`\(p\in\partial G\)` to `\(x\)`.  The zero boundary value and (G2.5) give

\[
|W(x)-W(y)|=|u_i(x)|
=|u_i(x)-u_i(p)|
\le L\operatorname{dist}(x,G^c)
\le L|x-y|.
\tag{G2.7}
\]

Together with (G2.5) for two interior points and the zero difference for two
exterior points, this proves that `\(W\)` is globally Lipschitz.  Its support
is contained in the bounded set `\(\overline G\)`.  No line segment is used
to propagate a PDE.

H01-SELF-001 in `G002_H01_APPROXIMATION_LEMMA.md` now applies verbatim and
gives

\[
u_i|_G=W|_G\in H_0^1(G;\mathbb C).
\tag{G2.8}
\]

## 3. Weak Dirichlet eigen-equation

Because `\(G\subset X_i\)`, the total field solves

\[
(\Delta+k^2)u_i=0
\quad\text{in }\mathcal D'(G).
\tag{G2.9}
\]

Testing (G2.9) against the conjugate of any
`\(\phi\in C_c^\infty(G;\mathbb C)\)` and using the definition of the weak
derivative yields

\[
\int_G\nabla u_i\cdot\nabla\overline\phi\,dx
=k^2\int_Gu_i\overline\phi\,dx.
\tag{G2.10}
\]

If `\(\phi_n\in C_c^\infty(G;\mathbb C)\)` converges to
`\(\phi\in H_0^1(G;\mathbb C)\)` in `\(H^1\)`, Cauchy--Schwarz gives

\[
\left|\int_G\nabla u_i\cdot
\nabla\overline{(\phi_n-\phi)}\right|
\le\|\nabla u_i\|_2\|\nabla(\phi_n-\phi)\|_2,
\tag{G2.11}
\]

and the analogous `\(L^2\)` bound handles the right side.  Passing to the
limit extends (G2.10) to every
`\(\phi\in H_0^1(G;\mathbb C)\)`.

In this candidate, the statement

\[
(-\Delta_G^D-k^2)u_i|_G=0
\tag{G2.12}
\]

means exactly (G2.8) together with the all-`\(H_0^1\)` weak identity
(G2.10).  It does not import a classical boundary trace, `\(H^2\)`
regularity, or an unproved operator-domain statement.

## 4. Nonzeroity

Suppose for contradiction that `\(u_i|_G=0\)` in `\(H^1(G)\)`.  The
analytic representative supplied by merged AN-SELF-001 then vanishes on the
nonempty open set `\(G\)`.  The physical exterior `\(X_i\)` is open and
connected by admissibility, `\(u_i\in H^1_{\mathrm{loc}}(X_i)\)`, and the
same homogeneous Helmholtz equation holds throughout `\(X_i\)`.  Merged
UCP-SELF-001, applied only inside `\(X_i\)`, gives

\[
u_i\equiv0\quad\text{in }X_i.
\tag{G2.13}
\]

For all sufficiently large `\(t\)`, the point `\(td\)` belongs to
`\(X_i\)`.  The coefficient-one incident wave and the radiating scattered
field give

\[
u_i(td)=e^{ikt}+O(t^{-1}).
\tag{G2.14}
\]

Equation (G2.13) would imply
`\(0=e^{-ikt}u_i(td)=1+O(t^{-1})\)`.  Letting `\(t\to\infty\)` yields
`\(0=1\)`, a contradiction.  Thus

\[
\boxed{\ 0\ne u_i|_G\in H_0^1(G;\mathbb C),\quad
(-\Delta_G^D-k^2)u_i|_G=0\text{ weakly}.\ }
\tag{G2.15}
\]

This proves G-002 and nothing downstream of G-004.
