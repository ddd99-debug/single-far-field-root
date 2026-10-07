# G-001 exact statement and proof typing

## Statement audit

### Fixed authority data

- Dimension: `\(\mathbb R^3\)`.
- Wavenumber: one already fixed `\(k>0\)`.
- Incident direction: one already fixed `\(d\in\mathbb S^2\)`.
- Incident field for both obstacles:
  `\(u^i(x)=e^{ikx\cdot d}\)`, with coefficient exactly one.
- Obstacles: bounded open `\(D_j\subset\mathbb R^3\)` with
  `\(C^\infty\)` boundary and connected exterior
  `\(G_{D_j}:=\mathbb R^3\setminus\overline{D_j}\)`, `\(j=1,2\)`.
- Scattered fields:
  `\(u_j^s:=u_{D_j}^s\in H^1_{\mathrm{loc}}(G_{D_j})\)` solve
  `\((\Delta+k^2)u_j^s=0\)` and are outgoing.
- Total fields: `\(u_j=u^i+u_j^s\)`.
- Data: the complete complex far fields in every observation direction.

No obstacle connectedness, boundary connectedness, nesting, symmetry,
analytic boundary, convexity, smallness, or eigenvalue multiplicity is
assumed.

### Frozen far-field convention

The packet freezes FF1:

\[
u_j^s(r\widehat x)
=\frac{e^{ikr}}{r}
 \left(u_j^\infty(\widehat x;d,k)+O(r^{-1})\right),
\qquad r\to\infty .
\tag{FF1}
\]

The precise consequence of (FF1) used below is
`\(r e^{-ikr}u_j^s(r,\cdot)\to u_j^\infty\)` in
`\(L^2(\mathbb S^2)\)`.  The Sommerfeld condition used below is

\[
r\bigl(\partial_r u_j^s-iku_j^s\bigr)\longrightarrow0
\quad\text{in }L^2(\mathbb S^2).
\tag{S}
\]

Uniform Sommerfeld convergence, when used as the direct-problem
formulation, implies (S).  No FF2 factor `\(4\pi\)` is introduced.

### Common domain

Set

\[
H:=G_{D_1}\cap G_{D_2}
=\mathbb R^3\setminus
  \bigl(\overline{D_1}\cup\overline{D_2}\bigr)
\]

and let `\(G_\infty\)` be its unbounded connected component.

Because `\(H\)` is open, each of its connected components is open: if
`\(x\)` lies in a component, a sufficiently small Euclidean ball about
`\(x\)` lies in `\(H\)`, is connected, meets that component, and hence lies
in it.  Thus `\(G_\infty\)` is an open connected set.

The phrase “the unbounded connected component” is unambiguous here.  Choose
`\(R>0\)` so large that

\[
\overline{D_1}\cup\overline{D_2}\subset B_R.
\tag{1}
\]

Then the connected unbounded set

\[
E_R:=\mathbb R^3\setminus\overline{B_R}
\]

lies in `\(H\)` and therefore in one component of `\(H\)`.  Every unbounded
component of `\(H\)` contains a point with radius greater than `\(R\)` and
therefore meets `\(E_R\)`.  Components cannot meet, so there is exactly one
unbounded component and

\[
E_R\subset G_\infty.
\tag{2}
\]

This proves the domain inclusion needed before Rellich is invoked.

## Exact theorem proved

Assume

\[
u_1^\infty(\widehat x;d,k)
=u_2^\infty(\widehat x;d,k)
\quad\text{for every }\widehat x\in\mathbb S^2.
\tag{3}
\]

Then

\[
u_1^s=u_2^s\quad\text{in }G_\infty.
\tag{4}
\]

Since the incident wave is literally the same function for both obstacles,

\[
u_1=u_2\quad\text{in }G_\infty.
\tag{5}
\]

## Decomposition G001-A--G001-F

Define on the common domain

\[
w:=u_1^s-u_2^s.
\tag{6}
\]

### G001-A — radiating Helmholtz solution

On `\(G_\infty\subset G_{D_1}\cap G_{D_2}\)`, both summands are
`\(H^1_{\mathrm{loc}}\)` Helmholtz solutions.  Therefore
`\(w\in H^1_{\mathrm{loc}}(G_\infty)\)` and, by complex linearity,

\[
(\Delta+k^2)w=0
\quad\text{in }\mathcal D'(G_\infty).
\tag{7}
\]

The analyticity lemma proved in `G001_UCP_COMPONENT.md` upgrades `\(w\)`
to a complex-valued real-analytic (hence smooth) function in
`\(G_\infty\)`.  On `\(E_R\)`, subtraction of the two Sommerfeld conditions
gives

\[
r(\partial_r w-ikw)\to0
\quad\text{in }L^2(\mathbb S^2).
\tag{8}
\]

Thus the difference is radiating; no reality assumption is made.

### G001-B — zero far field

Subtracting the two FF1 expansions gives

\[
w(r\widehat x)
=\frac{e^{ikr}}r
 \left(w^\infty(\widehat x)+O(r^{-1})\right),
\qquad
w^\infty=u_1^\infty-u_2^\infty.
\tag{9}
\]

Equation (3) is pointwise complete complex equality, hence
`\(w^\infty\equiv0\)` (and therefore also zero in
`\(L^2(\mathbb S^2)\)`).  This is ordinary complex linearity; there is no
phaseless or almost-everywhere substitution.

### G001-C — one exterior ball inside the right component

Equations (1)--(2) give

\[
\mathbb R^3\setminus\overline{B_R}\subset G_\infty.
\tag{10}
\]

### G001-D — Rellich outside that ball

The complete derivation in `G001_RELLICH_COMPONENT.md` applies to
`\(w|_{E_R}\)` using (7)--(10) and proves

\[
w=0\quad\text{in }E_R.
\tag{11}
\]

No boundary condition for `\(w\)` on `\(\partial B_R\)`, `\(\partial
D_1\)`, or `\(\partial D_2\)` is assumed or used.

### G001-E — interior UCP on the connected common component

The complete local-analyticity and connected-continuation derivation in
`G001_UCP_COMPONENT.md` applies to the connected open set
`\(G_\infty\)`.  Since (11) gives a nonempty open zero set inside that same
component,

\[
w=0\quad\text{throughout }G_\infty.
\tag{12}
\]

The continuation remains inside `\(G_\infty\)` and crosses no obstacle.

### G001-F — total-field equality

Using the same coefficient-one incident field only after (12),

\[
u_1-u_2
=(u^i+u_1^s)-(u^i+u_2^s)
=w=0
\quad\text{in }G_\infty.
\tag{13}
\]

## Exact scope not proved

The proof gives no equality in a bounded component of `\(H\)`, no
continuation through either obstacle, no equality `\(D_1=D_2\)`, no
strict-nested result, no multiplicity statement, no counterexample, and no
terminal uniqueness theorem.  G-002 and every downstream arrow remain
untouched.
