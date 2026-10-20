# R013 coordinator — finite fiber to singleton: an executed interface test

Date: 2026-10-20. Same R013 activation and original problem. This note is an
author-level calculation, not an independent acceptance and not a second
count of the proposed finite-fiber theorem. The original native main is
separately reconstructing that theorem and testing complete closed loops.

## 1. What the finite-graph argument can actually decide

Fix one actual obstacle \(D_0\) and its original field \(U_0=p+s_0\).
The proposed finite-fiber proof uses the finite real nodal graph of
\(\operatorname{Re}U_0\) in a bounded part of its own exterior. It does not
claim that all of this graph is a complex zero graph. On an edge where
\(\operatorname{Im}U_0\) vanishes on an open interval, real analyticity in the
physical exterior extends that equality along the regular analytic edge.
This statement is only about the same connected exterior edge.

A competitor's exposed open wall arc can be assigned to such an edge.
The important continuation at an interior regular point is local: the
competitor's exterior field and \(U_0\) agree on a local common fluid patch;
unique continuation in the local one-sided graph region extends this
agreement up to the next point. Since the real zero is regular there, the
competitor's wall must remain on the same edge. This pays for assigning a
whole regular edge rather than counting arbitrarily many disjoint short
subarcs as if they overlapped.

If two competitors use the same material-side orientation of that edge,
their fields have an equal local germ. A separate common-germ wall lemma
is still essential: equality of this germ is not equality in every hidden
fluid component. The proposed proof propagates only through connected
local regions above the maximum of the two smooth wall graphs.

These steps, if established in the frozen review object, bound the number
of competitors not strictly contained in each reference material. They
do not rule out even one such competitor.

## 2. The positive annular cost has a legitimate, limited use

For a strict descending chain
\(\overline D_{j+1}\subset D_j\) in the same original far-field fiber, put
\(A_j=D_j\setminus\overline D_{j+1}\). The actual field of \(D_{j+1}\)
restricts to a nonzero member of
\[
 \ker(-\Delta_{A_j}^{D}-k^2)\subset H^1_0(A_j).
\]
The outer zero trace follows from equality in the exterior of \(D_j\);
the inner trace is the original Dirichlet trace. Nonzero follows from
unique continuation in the connected exterior of \(D_{j+1}\) and the
original unit plane wave at infinity.

For completeness a deliberately nonsharp area bound does not require a
simple eigenvalue. Extend any nonzero such \(v\) by zero to \(\mathbb R^2\).
With \(\widehat v(\xi)=\int e^{-ix\cdot\xi}v(x)\,dx\), Plancherel and
Cauchy--Schwarz give, for any \(\rho>0\),
\[
 \|v\|_2^2
 \le { |A_j|\rho^2\over4\pi}\|v\|_2^2
       +\rho^{-2}\|\nabla v\|_2^2.
\]
Choose \(\rho^2=2\pi/|A_j|\). Since
\(\|\nabla v\|_2^2=k^2\|v\|_2^2\), this yields
\[
 |A_j|\ge {\pi\over k^2}.
\]
All eigenspace multiplicities and both actual phases remain. The
annuli in a descending chain are disjoint subsets of the independently
fixed bounded \(D_0\); hence
\[
 N{\pi\over k^2}\le \sum_{j=0}^{N-1}|A_j|\le |D_0|.
\]
This excludes arbitrarily long descending chains. It is a valid use of a
cost lower bound because an independent total area upper bound is
present. It is not the frozen R012 inference that a single positive
compensation cost is already a contradiction. One annulus of sufficient
area is allowed by every displayed inequality.

## 3. Test a closed outer zero wall with the complete source

Suppose, just for this conditional test, that the actual \(U_1\) of
\(D_1\) has an additional complete smooth Jordan zero wall
\(\Gamma_2=\partial D_2\) with
\(\overline D_1\subset D_2\). Then the restriction of \(U_1\) to \(G_2\)
already has the original coefficient-one incident wave and an outgoing
scattered part. Exterior uniqueness identifies it with the actual field
of \(D_2\). This is a conditional realization statement for an outer
zero wall, not the discovery of such a wall and not a physical matching
search.

Write \(A=D_2\setminus\overline D_1\), \(v=U_1|_A\), and let
\(\widetilde v\) be its zero extension. With the project's material
normals and \(L=\Delta+k^2\),
\[
 L\widetilde v=q_1\delta_{\Gamma_1}-q_2\delta_{\Gamma_2}=:\mu,
 \qquad \widetilde v=W_1-W_2.
\]
The signs can be checked directly: the annular outward normal is
\(-\nu_1\) at the inner wall and \(+\nu_2\) at the outer wall, while
zero extension from a Dirichlet domain contributes
\(-\partial_{\nu_A}v\,\delta_{\partial A}\).
Here both \(q_j\) are actual original normal derivatives. No density has
been chosen independently.

Since \(L\Phi_k=-\delta\), the full source representation is
\[
 \widetilde v=-S\mu,\qquad
 \int e^{-ik\theta\cdot y}\,d\mu(y)=0\quad(\theta\in S^1).
\]
The first identity follows because
\(\widetilde v+S\mu\) is an entire outgoing homogeneous field and thus
zero. The second is precisely the equal-far-field condition. Both
retain the full inner and outer wall sources. They leave the nonzero
interior \(v\) untouched. Replacing this compact resonant field by zero
would delete the full annular kernel and would beg the question.

Consequently the finite graph supplies a finite list of possible loops;
the complete source equations above do not, by themselves, eliminate
one admissible loop from that list. This explicit test does not add a new
source contradiction to the R012 identities.

An inward zero loop is different: the original \(U_1\) is not initially
defined throughout the exterior of that smaller loop, which includes
old material. One cannot manufacture additional same-data obstacles by
declaring every drawn loop to be a legal new wall.

## 4. Why no infinite orbit has been obtained

A finite fiber would rule out a *proved* construction of infinitely many
different legal same-data materials. No such construction follows from
two members:

* translating or rotating a material changes the fixed directional
  complex data in general;
* choosing pieces of two crossing walls produces corners or otherwise
  unproved geometry, not automatically a legal smooth Jordan material;
* a local reflection or analytic continuation does not by itself
  preserve the complete original source or define an entire new
  exterior with the required radiation;
* local isolation of the fiber precludes treating a hypothetical rival
  as the start of an automatic same-data deformation.

These are boundaries of the present argument, not claims that every
possible additional mechanism is impossible. In particular, no
reflection-correction route from R009 is being restarted under an
orbit name.

## 5. Current keep/drop decision and exact unpaid step

Keep the finite original-fiber candidate for full fresh reconstruction.
Keep the annular area cost only in its finite-depth role. Drop the
inference from finite ambiguity to a singleton and the idea that the
displayed complete source representation alone excludes a remaining
loop.

The first unpaid step toward original uniqueness is still an actual
original-source restriction that excludes a second isolated member (or
an independently proved mechanism that turns such a pair into a
forbidden infinite family). This note does not register that need as a
research result. Its executed source calculation explains precisely why
the most immediate attempted continuation of the new geometric
candidate does not supply it.

Status: author-level interface test; no new individual original pair is
excluded by this note. M, X0, N2, X2, and the original CB2D uniqueness
claim are not proved here.
