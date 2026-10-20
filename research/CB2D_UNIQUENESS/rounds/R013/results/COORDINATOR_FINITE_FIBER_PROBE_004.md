# R013 coordinator cross-synthesis 004 — a finite-fiber candidate to reconstruct, not yet a theorem

2026-10-20. **AUTHOR_RESEARCH / UNREVIEWED CANDIDATE.** The complete CB2D uniqueness theorem remains open. This proposed consequence is stronger than countability but still permits two or more obstacles. It is supplied to the original main and A/C for actual proof or rejection. No claim of novelty or acceptance is made.

## 1. Candidate

For the original fixed \(k,d,p=e^{ikd\cdot x}\), every nonempty equal-far-field fiber of admissible smooth Jordan materials is finite.

The proposed proof uses two different actual inputs: the full nodal geometry of a *fixed original exterior field*, and the complete annular Dirichlet problem between nested members. It does not use a corrected point-pole moment or assume all fields agree in hidden common fluid.

## 2. A fixed reference field confines possible outward walls

Fix \(D_0\) in the fiber and its actual \(U_0=p+s_0\). Choose \(R\) so large that
\[
\overline D_0\subset B_R,\qquad |s_0(x)|<1/2 \quad (|x|\ge R).
\]
Thus \(|U_0|>1/2\) outside \(B_R\).

If another equal-data \(D\) has a point outside \(B_R\), take a maximum-radius point of \(\overline D\). It lies on its complete wall, and the outward radial ray avoids both materials and reaches infinity. Equality in the common unbounded fluid then forces \(U_0=0\) at that point, a contradiction. Hence every fiber member lies in \(B_R\). This uses the original unit plane wave, not merely an arbitrary entire incident field.

## 3. Finite exterior nodal graph: the first reconstruction obligation

Use \(u=\Re U_0\), which is nonzero by the original plane-wave asymptotics. Its exterior nodal set in \(\overline{B_R\setminus D_0}\) is the proposed finite graph containing every common complex zero wall arc outside \(D_0\).

The supplied boundary-order theorem says that at every original wall point the first nonzero jet of \(u\) has finite degree and is homogeneous harmonic, vanishing on the tangent line. A complete proof must turn that into a finite local fan, not just count tangent directions.

One proposed local argument is the following. In fixed normal coordinates, divide the zero boundary trace by the normal coordinate. Its leading homogeneous polynomial has no zero near either tangential ray. Away from those rays the leading harmonic polynomial has finitely many simple angular roots. Uniform control of the Taylor remainder and its angular derivative gives at most one zero at each radius in each such angular sector; these arcs run from the boundary vertex to the edge of the chosen local neighborhood. Interior critical zeros are isolated by analytic nodal structure. Compactness, together with the finite boundary neighborhoods, should then give finitely many graph edges.

The details concerning the one-sided domain, gradients of the divided remainder, possible loops, and the artificial circle must be supplied. A statement about finite order alone is not being declared a proved graph theorem here. The circle can be chosen so its restriction is nonidentically zero: for large \(R\), a point perpendicular to \(d\) has \(\Re U_0>1/2\). Analyticity near the circle then gives finitely many intersection points.

## 4. From graph edges to finitely many noncontained rivals: the decisive interface

If \(D\) is not contained in \(D_0\), an outward-most point relative to a tubular distance, or a suitable exposed support direction, should supply an open wall arc
\[
\Gamma_D\cap G_0
\]
exposed to the unbounded component of \(G_D\cap G_0\). On that arc \(U_D=U_0=0\). The arc lies on one of the finitely many regular nodal edges from §3.

A smooth zero wall cannot leave a regular nodal edge at an interior point where \(\nabla u\ne0\). Therefore the proposed assignment records a whole edge and the material-side orientation, not just one arbitrary point.

If two rivals occupy the same oriented edge, their actual fields agree with \(U_0\) on a common fluid patch next to it. One needs the following **common-germ wall propagation lemma**:

> Two original nonzero Helmholtz fields, on their own connected exteriors, with identical germs on one shared-fluid patch adjacent to a same-side common zero wall arc, force their complete connected walls to agree.

R001 establishes an accessible common-wall version. Here the shared patch might be hidden with respect to the *two rivals together*, although each rival's patch is accessible relative to \(D_0\). It is essential to prove that the local boundary-order propagation proof only needs this germ, or else to provide a genuine accessible-edge assignment. **One may not silently replace “same local germ” by equality on all hidden common fluid.**

If that interface is valid, each oriented edge labels at most one rival; there are finitely many rivals not strictly contained in \(D_0\). Tangential containment with touching walls also needs the exact R001 local contact argument; do not silently call it strict nesting.

These are the principal unpaid steps of this candidate. The finite assignment must also handle a wall arc ending at an original wall, its own vertices, and multiple original comparison components.

## 5. A finite-outward-rival theorem would rule out an infinite fiber

Suppose the finite-outward-rival conclusion of §4 is valid for **every** reference member of the same original fiber. If that fiber were infinite, discard the finitely many members not strictly inside \(D_0\), choose a remaining member \(D_1\), discard the finitely many not strictly inside \(D_1\), and continue. This gives an infinite descending chain
\[
\overline D_{n+1}\subset D_n.
\]

On each complete annulus \(A_n=D_n\setminus\overline D_{n+1}\), the actual field \(U_{n+1}\) is a nonzero member of the full Dirichlet eigenspace at \(k^2\). Nonzero follows by continuation in its own connected exterior and the original unit-plane-wave condition. No resonance mode is removed.

A two-dimensional Dirichlet Poincaré/Faber–Krahn bound supplies a fixed positive lower area bound, for example
\[
|A_n|\ge \pi/k^2
\]
using the weaker bound reconstructed in Stefanov–Uhlmann's paper. The exact constant is irrelevant to this argument; improving it is not an objective. The disjoint annuli all lie in \(D_0\), so an infinite chain is impossible.

This is a genuine logical use of the area lower bound with an independently available upper bound, namely \(|D_0|\). It is not the previously frozen mistake of declaring a cost lower bound contradictory without any upper bound.

## 6. What this candidate would and would not deliver

If the finite graph and common-germ assignment are proved, the result would give a global restriction on the actual original fiber for arbitrary allowed geometries, with no replacement of the incident density. It would **not** prove that the finite fiber has only one member. It gives no automatic N2/X2/X0/M closure.

The next source-specific question would still be exclusion of a second isolated member. Countability, finite dimensionality, and a finite ambiguity count are not substitutes for that step. The main should test whether the reconstructed graph information supplies anything further, rather than assume that it does.

This note is a concrete cross-synthesis of A_001's actual-wall germ argument, B_001's full-cell injection, the original plane-wave nonvanishing at infinity, and the standard annular area bound. It is not an inherited reviewed result and is not a complete branch candidate for whole-problem verification.
