# Lane D — analytic, free-boundary, and no-go analysis

## Scope

The global target allows an arbitrary bounded connected open \(G\) and only the capacity condition \(u|_G\in H_0^1(G)\).  Regular-wall arguments below therefore state their extra hypotheses explicitly.  Four distinct plans were attempted before synthesis.

## New Theorem D1 — local normal-phase variation (genuine scope extension)

`D1_CORRECTNESS = PASS`

`D1_NOVELTY = GENUINELY_NEW_SCOPE_EXTENSION`

**Statement.**  Suppose a hypothetical pocket boundary contains a relatively open \(C^2\) hypersurface patch

\[
\Sigma\Subset X_D
\]

on which the physical field vanishes classically.  Write \(q=\partial_\nu u|_\Sigma\).  There is no constant \(\theta\in\mathbb R\) for which

\[
q(x)\in e^{i\theta}\mathbb R
\quad\text{for every }x\in\Sigma.
\tag{D1.1}
\]

In particular, \(q\) cannot have constant phase modulo \(\pi\) on any such patch, and it cannot vanish identically on a patch.

**Proof.**  Assume (D1.1) and set

\[
w=\operatorname{Im}(e^{-i\theta}u).
\]

This is a real-analytic real-valued solution of \((\Delta+k^2)w=0\) in a neighborhood of \(\Sigma\).  Since \(u=0\) on \(\Sigma\),

\[
w|_\Sigma=0,
\qquad
\partial_\nu w|_\Sigma
=\operatorname{Im}(e^{-i\theta}q)=0.
\]

Local Cauchy uniqueness for the Helmholtz operator gives \(w=0\) near \(\Sigma\).  One elementary justification is to restrict to one side, extend by zero across the \(C^2\) patch, use the vanishing Dirichlet and Neumann traces to see that the extension solves the equation distributionally, and apply unique continuation from its zero side.  UCP in the connected exterior then gives \(w\equiv0\) on \(X_D\).

But the uniform far-field expansion implies

\[
0=w(x)=\sin(kd\cdot x-\theta)+O(|x|^{-1}).
\]

Along a sequence \(x_n=t_nd\to\infty\) for which the sine equals one, this is impossible.  Thus (D1.1) is false.  The case \(q=0\) is included.  \(\square\)

**What this excludes.**  The theorem eliminates every regular physical pocket whose complex Neumann trace lies locally in one fixed real line.  The frozen multiplicity-two result rules out a globally constant-phase eigenrestriction; D1 is the boundary-local strengthening obtained by Cauchy uniqueness.  It does not address an everywhere phase-twisting trace or a wholly singular/capacitary wall.

### Exact attribution and novelty boundary

ROUND009, Theorem 7.1 already proves that \(\operatorname{Re}q\) and
\(\operatorname{Im}q\) are real-linearly independent on every nonempty open
subpatch of an exposed discrepancy wall produced by a two-obstacle collision.
Its proof uses the same Cauchy-uniqueness, connected-exterior UCP, and
coefficient-one plane-wave asymptotic mechanism used above.  That shared
mechanism is frozen progress and is not new here.

D1 has a strictly larger hypothesis: it applies to any relatively open regular
interior nodal-wall patch of one physical field, whether or not the wall comes
from a collision with a second obstacle.  This scope extension, rather than the
proof mechanism, is why `D1_NOVELTY = GENUINELY_NEW_SCOPE_EXTENSION`.  D1 makes
no claim about a wholly singular or merely capacitary wall.

## Plan D2 — simplicity and constant phase

If \(k^2\) is a simple Dirichlet eigenvalue of a regular connected \(G\), then any complex eigenfunction is a constant complex multiple of a real one.  The preceding UCP/asymptotic argument makes that impossible for a physical total field.  Hence a physical regular pocket has complex multiplicity at least two.  This is exactly frozen ROUND009 progress and is not counted as new.

The attempted improvement from multiplicity to a sign contradiction fails: for a higher eigenvalue, two independent real eigenfunctions can have boundary normal derivatives with varying relative phase, so neither Hopf nor a ground-state transform supplies a sign.

## Plan D3 — analytic Cauchy jets

Let \(\Sigma\) be real analytic and use signed-distance coordinates \((s,t)\).  Prescribe

\[
u|_{t=0}=0,
\qquad
\partial_tu|_{t=0}=q(s).
\]

At the wall the Helmholtz equation gives, with the chosen sign convention for mean curvature \(H\),

\[
\partial_t^2u|_{t=0}=-Hq.
\tag{D3.1}
\]

Tangential differentiation of the equation recursively determines every higher normal jet from \(q\) and the geometry.  Conversely, Cauchy--Kowalevski supplies a unique local analytic Helmholtz solution for arbitrary analytic complex \(q\); local solutions glue by uniqueness.  Thus finite jets and local analyticity impose no coefficient-one provenance condition.

The exact countermodel is

\[
j_0(k|x|)=\frac{\sin(k|x|)}{k|x|},
\]

whose analytic zero sphere \(|x|=\pi/k\) bounds a Dirichlet eigenfield.  It fails only at the global incidence gate.  Therefore no purely local analytic/free-boundary argument can decide the target.

## Plan D4 — boundary integral and Fredholm structure

For a smooth pocket, Green representation makes its normal trace \(q_G\) a kernel vector of the exterior single-layer radiation map:

\[
S_{\partial G}q_G=u\quad\text{in }G,
\qquad
S_{\partial G}q_G=0\quad\text{in the unbounded exterior}
\tag{D4.1}
\]

up to the fixed orientation sign.  This is the standard interior-eigenvalue kernel, not a contradiction.  Coupling (D4.1) to the physical obstacle requires the affine equation

\[
p_d|_{\partial G}
-\gamma_{\partial G}S_{\partial D}q_D=0,
\qquad
V_{\partial D}q_D=p_d|_{\partial D}.
\tag{D4.2}
\]

The cross-wall operator in (D4.2) is smoothing at positive separation.  Fredholm theory describes its finite-dimensional homogeneous kernels but does not force the affine right-hand side out of the range.  Replacing (D4.2) by an on-shell annihilator loses exactly the coefficient-one information.

## Plan D5 — shape and spectral flow

For a regular simultaneous family \((D_t,G_t,u_t)\), the wall equation differentiates to

\[
\dot u+V_G\partial_\nu u=0\quad\text{on }\partial G,
\tag{D5.1}
\]

where \(V_G\) is real.  Hence

\[
\operatorname{Im}(\dot u\,\overline{\partial_\nu u})=0.
\tag{D5.2}
\]

At the physical obstacle, \(\dot u=-V_D\partial_\nu u\).  Substitution through the direct-problem shape derivative produces a compact phase-transverse cross-wall equation.  No injectivity, surjectivity, or properness statement is available, so IFT cannot create or exclude an isolated root.  The exact frequency transversality identity in Lane B controls smooth motion but permits inward motion and does not decide one frozen frequency.

## Singular-boundary stop

The target's \(H_0^1(G)\) hypothesis does not yield a globally smooth, embedded, or even classically traceable boundary.  Analyticity of \(u\) controls its interior zero set, but a connected open set selected from that zero set can have singular ownership seams.  D1--D5 may therefore be applied only after the stated regular-patch hypotheses are verified.

## Lane conclusion

`LANE_D_FINAL = NEW_SCOPED_THEOREM_WITH_EXACT_GLOBAL_BLOCKER`

The sole new scoped theorem is D1, with `D1_CORRECTNESS = PASS` and
`D1_NOVELTY = GENUINELY_NEW_SCOPE_EXTENSION`.  The exact global blocker is an
everywhere phase-twisting normal trace on every regular wall patch, coupled
through the nonlocal affine physical equation (D4.2), with
singular-capacitary pockets still included in the global quantifier.  No
physical pocket was constructed and no deterministic certificate is required.
