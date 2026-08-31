# Hostile self-audit

## Quantifier freeze

The object under attack is the exact physical field for one preassigned \(k>0\), one preassigned \(d\in S^2\), and coefficient-one incidence. The obstacle is an arbitrary bounded open set with smooth boundary and connected exterior. The pocket is an arbitrary bounded connected open subset of that exterior and is assumed only to satisfy the \(H_0^1\) zero-extension condition. No equivalence with terminal uniqueness is asserted.

## Allowed outcome check

Exactly one issue-authorized outcome is selected:

\[
\boxed{\texttt{NEW_SCOPED_THEOREM_WITH_EXACT_GLOBAL_BLOCKER}.}
\]

The other outcomes are rejected:

- UA_GLOBAL_001_PROVED: rejected because no step forbids a compact slice-balanced, phase-twisting physical pocket.
- UA_GLOBAL_001_REFUTED_BY_EXACT_PHYSICAL_POCKET: rejected because no exact coefficient-one physical pocket was constructed.
- CHECKPOINT_NO_NEW_THEOREM: rejected solely because D1 is a genuinely new
  scope extension. B1 is a fully proved explicit corollary of the frozen
  current theorem, not a new theorem.

## Audit of corollary B1

### Attack B1-a — hidden boundary regularity

No normal trace on \(\partial G\) is used. Since \(u|_G\in H_0^1(G)\), multiplication by a smooth real \(\phi\) preserves \(H_0^1(G)\). The weak Helmholtz equation can be tested with \(\phi u\) under the standard conjugate convention. Its imaginary part is exactly

\[
\int_G\operatorname{Im}(\overline u\nabla u)\cdot\nabla\phi\,dx=0.
\]

The product \(J\) is in \(L^1\) by Cauchy--Schwarz, so zero extension and distributional divergence are legitimate for arbitrary \(G\).

### Attack B1-b — flux asserted on singular slices

Define the active set exactly by

\[
I_e=\left\{t\in\mathbb R:
\mathcal H^2\bigl(G\cap\{e\cdot x=t\}\bigr)>0\right\}.
\]

The corollary says “almost every \(t\),” never every \(t\). Coarea applies
to the \(L^1\) field. The sliced flux \(F_e\) is an
\(L_c^1(\mathbb R)\) distribution with derivative zero, hence an
almost-everywhere constant; compact support forces that constant to be zero.

### Attack B1-c — unjustified sign change

This sign conclusion is not part of the general weak-Helmholtz scope.  It is
made only after imposing the exact coefficient-one physical field, outgoing
radiation in the connected exterior, and the frozen uniform far-field
asymptotic. Then, for \(e=d\), \(d\cdot J\) is real analytic in the
connected exterior and is not identically zero because it converges uniformly
to \(k\) at infinity. A nonzero real-analytic function has a
three-dimensional measure-zero zero set. Fubini gives a
surface-measure-zero zero set for Lebesgue-almost every \(t\in I_d\). Zero
integral plus nonzero almost everywhere forces positive and negative subsets.
No sign assertion is made on exceptional or zero-area slices.

### Attack B1-d — slab argument uses the wrong norm

If \(d\cdot x=t>R_0\), then \(|x|\ge t>R_0\); the entire hyperplane slice lies in the region where \(d\cdot J>k/2\). Openness supplies a positive-measure interval of active slices after any offending point. This contradicts zero flux. The negative side uses \(|x|\ge|t|\). The radius is explicitly field-dependent, not universal.

### Attack B1-e — repackaging frozen progress

ROUND009 (7.52) already gives the distributionally divergence-free zero
extension of the current. Coarea yields the Radon-resolved conclusion
\(F_e(t)=0\), the longitudinal moments, and, after adding the physical
hypotheses, the almost-every-active-slice sign change and slab confinement.
Those consequences are a strict necessary-condition strengthening, but they
are an explicit corollary of the frozen theorem and not a new independent
mechanism.

B1_CORRECTNESS = CORRECT_AFTER_SCOPE_COMPLETION_AND_NOTATION_REPAIR

B1_NOVELTY = NEW_EXPLICIT_COROLLARY_OF_FROZEN_CURRENT_THEOREM

## Audit of Theorem D1

### Attack D1-a — constant phase versus sign

The hypothesis is \(q\in e^{i\theta}\mathbb R\), allowing arbitrary sign changes and zeros. It is precisely equivalent to \(\operatorname{Im}(e^{-i\theta}q)=0\); no continuous choice of argument is assumed.

### Attack D1-b — boundary UCP

The patch lies compactly inside \(X_D\), where \(u\) is analytic on both sides. The real solution \(w=\operatorname{Im}(e^{-i\theta}u)\) has zero Dirichlet and Neumann traces. On one side, zero extension across a \(C^2\) patch creates no delta or derivative-of-delta term, so it remains a weak Helmholtz solution and vanishes on an open set. Standard UCP makes it locally zero, then globally zero in connected \(X_D\).

### Attack D1-c — a globally real physical field might exist

If \(e^{-i\theta}u\) were real, then

\[
\sin(kd\cdot x-\theta)+O(|x|^{-1})=0
\]

uniformly at infinity. Choosing \(x_n=t_nd\) with the sine equal to one contradicts this. Thus the radiation asymptotic closes the last step.

### Attack D1-d — global overreach

D1 is stated only for a relatively open \(C^2\) patch compactly inside the
physical exterior. It does not regularize a capacitary wall and does not
exclude an everywhere phase-varying trace.

ROUND009, Theorem 7.1 already proves real-linear independence of
\(\operatorname{Re}q\) and \(\operatorname{Im}q\) on every nonempty open
subpatch of an exposed discrepancy wall arising from a two-obstacle collision.
D1 reuses exactly that Cauchy/UCP/plane-wave-asymptotic mechanism. Its genuinely
new content is the strictly larger hypothesis: any regular interior nodal-wall
patch of one physical field, not necessarily a collision wall. The shared
mechanism is not new, and the result remains inapplicable to wholly singular or
merely capacitary walls.

D1_CORRECTNESS = PASS

D1_NOVELTY = GENUINELY_NEW_SCOPE_EXTENSION

## Rejected proof routes

### Atomic Fourier route

The compact zero extension itself proves that the pocket source is divisible by the characteristic polynomial. Exact Bessel eigenfields show this kernel is nonzero. On-shell Fourier vanishing, Rellich, unitarity, reciprocity, and angular wavefront data cannot recover the compact field.

### Frequency derivative route

The first \(k\)-jet pairs strictly with pocket mass, but the datum is not part of one frozen fixed-frequency far-field column. Exact shrinking Bessel nodal balls satisfy the wall-velocity identity. No fixed-frequency contradiction follows.

### Streamline and weighted-energy route

Zero helicity, integer phase winding, and all exponential identities are obeyed by exact toroidal and spherical-harmonic Dirichlet fields. These are valid PDE countermodels even though they fail physical atomicity.

### Construction route

Radial, ball, spheroidal, toroidal, single-monopole, finite-mode, and natural differentiable homotopy candidates fail explicit gates. Their failure does not exhaust symmetry-neutral smooth obstacles, and no numerical residual was promoted.

### Local analytic/Fredholm route

Cauchy--Kowalevski permits arbitrary analytic complex normal data locally. Interior eigenfunction traces give exact single-layer kernels. The unresolved equation is affine, cross-wall, smoothing, and physically sourced; homogeneous Fredholm statements do not decide its membership.

## Prior-art hostile checks

- Stefanov--Uhlmann and Ikehata require explicit smallness or positive supersolutions.
- Alessandrini--Rondi requires flat cells and its corrigendum is included.
- Hongyu Liu is almost-sure under random parameters, not deterministic at the frozen column.
- Canzani--Sarnak freely chooses the entire incident spectrum.
- Genqian Liu's proof first fails by forcing a complex multiple-eigenspace element to be real.
- Ramm's proof first fails by analytically continuing through a layer source surface.
- The supplied half-wavelength manuscript is kept size-scoped and noncanonical.

No abstract, citation, or model consensus is treated as proof.

## Terminal-gate audit

Lemma C-FILL-IN shows that a smooth embedded closed physical wall compactly contained in the exterior would generate a distinct admissible obstacle with the same field. No such wall was found. The global UA hypothesis, however, permits singular capacitary pockets, so the lemma does not identify the two targets in full generality.

\[
\texttt{terminal_uniqueness_proved=false},
\qquad
\texttt{terminal_counterexample_constructed=false}.
\]

## Exact remaining implication

The first unsupported arrow is:

\[
\begin{gathered}
\text{coefficient-one physical provenance and outgoing radiation}\\
+\ \text{arbitrary }H_0^1\text{ pocket}\\
+\ \text{zero current flux on almost every affine slice}\\
+\ \text{backflow for a.e. }t\in I_d\text{ and field-dependent confinement}\\
+\ \text{nonconstant Neumann phase on every regular wall patch}
\end{gathered}
\Longrightarrow
G=\varnothing.
\]

Neither the present identities nor the audited literature proves it. A next attack should couple the affine physical cross-trace equation to the new slice tomography; no exact deterministic certificate is currently needed.

## Reproducibility and governance

No source code, numerical computation, random experiment, ZIP, or binary artifact was used. The standard-library JSON and repository policy checks suffice. Rethlas is neither used nor requested. All new files are under research/MATH-001-UA-GLOBAL/; protected and canonical paths remain untouched.
