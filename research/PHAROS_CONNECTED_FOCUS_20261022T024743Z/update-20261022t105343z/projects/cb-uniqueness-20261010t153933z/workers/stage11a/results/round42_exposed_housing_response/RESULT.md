# Result and scope

execution_backend: PHAROS. stage11a round42.
**AUTHOR_UNVERIFIED. No gate, no new accepted fact, no original CB pair.**

The exposed housing patch is an unsuppressed forward channel, but it
does not give a bounded correction of the actual fixed-outer-body
quadrature tail. A full response calculation and a source-specific
support argument establish the following author result.

* At fixed finite design, the actual exposed \(q_h\) converges smoothly
  to \(q=\partial_{\nu_C}(U_C+Hc)\). It is of order one on the patch.
  This is obtained from the accepted full aperture measures, not from
  the buried-cap \(t_h^{-1}\) conormal formula.
* The full outgoing response converges, in the same complex-collar
  plus FF4 norm, to
  \[
    -E_C^+[qf]-H(A_m-ikG)^{-1}\int_P fKq\,dS .
  \]
  Here \(K=\partial_{\nu_C}H|_P\); the displayed coefficient is the
  actual three-mode feedback. The full complementary solution,
  original-plane load, real Schur change, and complete Gram change
  are included and checked in P.md.
* Keeping the real Schur target fixed requires an actual six-real-
  control velocity of size \(O_m(t_h^2\|f\|_{C^2})\). Its field
  contribution is explicitly included. All six real control
  coordinates remain, and the negative range test even allows all
  three complex resonant columns freely.
* On an untouched open housing patch J, every such derivative has
  trace zero, but the actual target has trace \(g=W|_{\Gamma_C}\).
  The original toroidal layer and unit-plane source prove that this
  analytic g is nonzero on every open patch. Therefore exact full-Y
  matching is impossible for any supported f and any actual six
  cavity velocities, even with the free resonant columns added.
* For every fixed bound on \(\|f\|_{C^2}\), the actual target remains
  a positive Y distance away as h tends to zero, modulo those freely
  allowed resonant columns. Hence vanishing error requires
  \(\|f_h\|_{C^2}\to\infty\), whereas the actual residual tends to a
  fixed positive finite-design bias. This excludes the proposed
  \(C_m\) times residual exposed-shape budget in this control regime.
  The proof uses actual nonmembership before compactness; it does
  not infer a bound from density or finite rank.

For exact fixed-target matching, the missing trace is a nonzero
smooth function on untouched housing, not just a wrong finite
mouth coefficient. Altering finitely many point-mouth weights
still gives zero trace there. This probe stops at that limitation;
it does not replace the finite seed by an infinite source design.

The six-control remainder is not discarded. For a physical velocity
\(\dot u=t_h^2L_h^{-1}S\), its part outside the retained resonant
formula is bounded by \(C_mt_h^2h^{-2}|S|\). An approximate correction
with bounded exposed shape could only escape the printed argument
by reaching \(|\dot u|\gtrsim_m h^2\) (or a larger scale).
No impossibility of that approximate regime is claimed. Exact
matching at each h is still excluded by the untouched trace.
No numerical value or h rate for the bounded-cost separation is
claimed, and a fixed-fraction one-step decrease is not ruled out.

Allowing real motion of the outer wall changes the target equation.
The full outgoing field \(E_B^+[Q\sigma]\) would have to continue
to the housing with trace g on J, trace \(g+qf\) on P, and exactly
the mouth coefficients prescribed by the same Schur response.
Both \((Z_\sigma-g)/q\) on P and \(Z_\sigma/Q\) on the outer
wall must be real and smoothly divisible through all zeros.
The whole outgoing solution, the supported quotient, the actual
finite coefficients, and A36's scalar flux condition must hold
together. This independent two-sided compatibility and its
residual-scale cost have not been paid.

**Route worth continuing: no**, for the concrete proposal to
repair the fixed target by a uniformly bounded exposed patch plus
the paid resonant retuning. **Uncertain**, for the distinct joint
outer-wall problem: a new actual solution/obstruction for the
printed two-sided system is needed. Do not repeat N42's cap-only
finite phase Gram test or promote this range reformulation to a
solved inverse. No new ports, modes, quadrature design, or nonlinear
iteration are proposed.
