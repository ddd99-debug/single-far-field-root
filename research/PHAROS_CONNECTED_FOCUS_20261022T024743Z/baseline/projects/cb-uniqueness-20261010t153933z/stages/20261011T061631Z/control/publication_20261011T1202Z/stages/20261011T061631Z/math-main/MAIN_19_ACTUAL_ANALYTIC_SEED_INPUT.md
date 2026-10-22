# Actual analytic-wall fields supply an analytic seed input, in the exact model

Main exposed source audit and synthesis,2026-10-11T11:38UTC.
UNVERIFIED. No submission, novelty claim, new task or general-X assumption.
This addresses the input of the current X14 estimate only when an ACTUAL
pair has the exact analytic circular wall germs already printed in c3b.
It neither constructs a field from arbitrary formal data nor proves that
the general smooth CB walls are analytic. The existing X12 cyclic actual
field proof already avoids analyticity; its premise is not being changed.

## 1. Precise standard input and actual reading

Primary original source: Costabel--Dauge--Nicaise, *Corner Singularities
and Analytic Regularity for Linear Elliptic Systems, Part I: Smooth
domains*, preliminary author book, Theorem2.7.1(i), printedpp104--107,
especially finite estimate(2.68); analytic-class definition(1.16)--(1.19),
printedpp26--27. Author PDF:
https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf
The same local estimate is stated as Theorem1.1, printedp4, of the authors'
*Analytic Regularity for Linear Elliptic Systems in Polygons and Polyhedra*:
https://costabel.perso.math.cnrs.fr/publis/CoDaNi_2010_art1.pdf

The local theorem applies to a second-order elliptic system with analytic
coefficients, an analytic boundary patch, and analytic admissible boundary
operators satisfying the covering condition. On nested bounded patches,
an H2 solution obeys factorial derivative estimates in terms of the
analytic PDE/boundary data and its larger-patch H1 norm. In particular,
zero PDE and zero Dirichlet data imply

     |u|_(j;Omega1) <= A^(j+1) j! ||u||_(H1(Omega2)), j>=2.       (1)

Main read the entire Theorem2.7.1 statement and its printed proof, the
analytic-class definition and extension explanation, the entire shorter
Theorem1.1 statement, and the scalar/strongly-elliptic Dirichlet covering
discussion, ParticularCase2.2.8, printedp72. The book's preceding induction
Propositions2.6.4/2.6.7 and all other chapters were NOT read in full. The
proof of2.7.1 explicitly relies on them; this note invokes the standard
theorem, not a claim that main has reconstructed that complete theorem.
Downloaded is not read. PDFs/texts and hashes are in
literature/analytic_boundary_1137/. No withdrawn or secondary theorem is used.

## 2. Hypothesis check on the original own exterior

Use exactly the X12 circular model: Phi(theta,X,Y) is the analytic tubular
coordinate map around the full circle, and the COMPLETE own-wall germ is
t v_i+f_i(theta,t)w_i, with f1=a1 t^4 and
f2=a2 t^4+epsilon cos(r theta)t^5. These maps are analytic immersions at
t=0; the one-sided own exterior is a smooth analytic half-neighborhood.
No corner theorem is needed: use each G_i separately, not the common
intersection wedge as an artificial boundary-value domain.

For the ACTUAL field U_i, take L=-Delta-k^2. Its principal symbol is
|xi|^2, so it is strongly elliptic; its coefficients are constant analytic.
The scalar boundary operator D is the trace and T is absent. In flattened
principal coordinates the decaying solution for a nonzero tangential
frequency is c exp(-|xi'|n); its zero Dirichlet trace forces c=0. Thus the
covering condition holds, independent of the lower-order k^2 term.
U_i is H2 and smooth on the own-fluid local closure; its homogeneous
Dirichlet trace and Lu=0 are analytic zero data. There is no need for
nonresonance, global invertibility, a prescribed Neumann trace, a second
incident wave, or any condition on the artificial remote patch boundary.
The theorem is local, so the unbounded exterior is truncated only for its
local estimate, not replaced as a physical domain.

Applying(1) in finitely many overlapping patches around the compact circle
and using the stated analytic-class equivalence gives an analytic extension
of U_i across its own wall near the entire circle. Where F1=F2 gives actual
equality on the exposed common fluid sector, the two local analytic germs
coincide by identity, hence glue to a common germ. This uses the actual
exposure/own-fluid hypotheses of X12; it does not extend an arbitrary
formal series. The factor sqrt(1-kappa X) and Phi are analytic on a small
tube, so V has a holomorphic representative on some uniform complex
polydomain

    |Im theta|<tau, |X|<rho, |Y|<rho,    with |V|<=M,            (2)

after shrinking positive tau,rho. Periodicity glues consistently because
the representatives agree with the same real field on overlaps. M depends
on actual larger-patch H1 norms; no uniform bound over arbitrary obstacles
or over arbitrary formal seed inputs is asserted.

## 3. The actual canonical seed coefficients are directly observable in a jet

Assume additionally ALL strict-slope hypotheses of accepted c3b12ad171482057,
and an actual least degree n as in its statement. Write its coefficientwise
full seed expansion as

  V=sum_(p admissible,p>=n) (c_p^+ S_p^+ + c_p^- S_p^-),
  (S_p^+)_p=e^(i mu(p)theta) H_p(X,Y),
  H_p=Im(X+iY)^p.

At degree q, every earlier seed p<q has angular frequencies satisfying

  |ell| <= mu(p)+(r/3)(q-p) < mu(q),

by mu'(x)>=r/3+delta. This applies to BOTH signed cones, and to the
complete earlier-seed contribution, not merely its pure or harmonic part.
Thus the entire Fourier coefficient of the homogeneous polynomial V_q at
ell=+mu(q) equals c_q^+ H_q, and similarly at -mu(q). Since the coefficient
of X^(q-1)Y in H_q is exactly q,

 c_q^+ = (1/q) Fourier_(+mu(q)) [X^(q-1)Y] V_q,
 c_q^- = (1/q) Fourier_(-mu(q)) [X^(q-1)Y] V_q.                 (3)

This extraction does not invert an ill-conditioned triangular matrix or
discard free kernels; strict separation is exactly what removes all older
seed contributions at these two frequencies. It cannot be inferred when
the slope condition is dropped.

Cauchy's coefficient bound in(2), followed by shifting the Fourier contour
inside a smaller theta strip, gives for any tau0<tau and rho0<rho a finite
M0 with

          |c_q^+|+|c_q^-| <= (2M0/q) rho0^(-q) exp(-tau0 mu(q)). (4)

Consequently, for R<rho0 and 0<=tau'<tau0, the full input norm

          sum_(q admissible) R^q exp(tau' mu(q))
                               (|c_q^+|+|c_q^-|)

is finite, with an explicit geometric-series upper bound from(4).
The finite sum at each degree and coefficientwise decomposition used in(3)
are exactly the accepted formal theorem. No convergence of individual
normalized seeds was invoked in extracting the coefficients of an already
existing analytic field.

## 4. What this pays, and what it does not

This is a precise standard-source route to an actual analytic input bound
for the EXACT analytic-wall/strict-slope subclass. It is stronger there
than simply assuming that the physical pure data converge on an arc.
It is known boundary regularity plus accepted cone separation, not a new
N producer or general X bridge. X14's reverse map estimate from every
bounded seed input to a complete analytic field remains an independent
question; formal compatibility and analytic own walls alone do not prove
that reverse estimate for a nonexisting formal solution.

Even if the reverse estimate succeeds, no proper full residue set, fixed
closed angular restriction, local differential annihilator or actual-fluid
escape follows here. The physical source consumer still needs its own
missing relation. For general C-infinity CB walls, the analytic-boundary
premise above is unavailable and MUST NOT be silently inherited.
