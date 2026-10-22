# Verification result

Run: `20260917T170524Z_e73f5c11d6f8`  
RH_MODE: `AUDIT_RH`  
Terminal verdict: `PROVED`, restricted to the submitted statements S(A)-(C).  
Verification JSON verdict: `correct`.

The complete submitted proof passes the strict check: zero critical errors and zero gaps. The root verifier reconstructed the proof in written order and reconciled two separately scoped mathematical audits. The computational assertion was reproduced exactly and independently reconstructed for symbolic n. Agreement among reviewers alone is not evidence for this verdict.

## Statement and hypotheses

The frozen statement is the full statement in [prompt.md](prompt.md). S(A) concerns formal complex Taylor series for the exact supplied potential, K>0, integer m, and both complete formal line traces. It asserts only necessary resonance and dimension/reality conclusions. S(B) retains the equal spherical bands, full rotation-invariant local tube, either one-sided choice, smooth zero-trace Helmholtz fields and all-order matching ambient jets on the complete circle. S(C) retains the original k>0, unit d, coefficient-one incident plane, actual outgoing sound-soft fields, bounded smooth one-sided obstacles with connected exteriors, and accessibility from the unbounded common exterior.

## Dependencies and evidence

- [Sequential checks](statement_checks.json) contain 17 ordered records covering the assumptions, boundary lemma, sections 1-8 and appended source.
- [Formal audit](formal_audit/RESULT.md) checks the reduction, parity, complete recurrence, exact identity, formal dimension and real generator.
- [Analytic audit](analytic_audit/RESULT.md) independently derives the boundary lemma and checks the conditional implications from A through B and C.
- [Reference check](reference_checks.json) records the required theorem-search-first sequence and source-context comparison.
- [Dependency graph](DEPENDENCY_GRAPH.mmd) records the scoped proof chain. The contextual paper is deliberately not a mathematical premise.

## Proof and computation

The boundary lemma passes with the displayed plus sign of B in the weighted Rellich formula. The shifted center supplies the needed sign on the entire used radius interval. Pointwise weight inequalities have the correct directions, and the dyadic iteration gives a fixed finite power lower bound contradicting a flat smooth boundary jet. The Helmholtz-to-harmonic lift uses exp(kt), with the correct sign.

The Fourier equation retains -m^2/rho^2. The positive real gauge and conformal map give exactly the stated nonconstant potential and the two lines, without extending a physical field through its boundary. Both parity components satisfy the formal conditions. The recurrence accounts for all same-parity harmonic freedom through increment five, and no opposite-parity parameter is discarded. Coincident paired monomials at small n are counted additively.

The exact signed obstruction is

```text
n*K*(4*K+3*M-24*n^2-144*n-168)
--------------------------------------------------
16*(n+1)*(n+2)*(n+4)*(n+5).
```

The supplied [alg.py](formal_audit/alg.py) and [check.py](formal_audit/check.py) reproduced [check.json](formal_audit/check.json); the raw output is [submitted_reproduction.log](formal_audit/submitted_reproduction.log). A separate [implementation](formal_audit/independent_audit.py), using factored denominators, lcm and synthetic division instead of the submitted polynomial gcd, obtained the same all-n rational functions. Its [output](formal_audit/independent_check.json) and [raw log](formal_audit/independent_reproduction.log) also record exact unpaired-monomial checks for n=3,6,9,12,15,18. Those finite checks audit overlap/parity behavior; the all-n proof is the symbolic identity.

All specialization denominators are nonzero for positive n. K>0 allows cancellation of nK. Substitution M=1-4m^2 gives exactly relation (R). Strict monotonicity of its right side in positive n then proves the at-most-one-dimensional complex solution space and its real generator, without formal existence or convergence.

For actual modes, flat meridian jets lift to flat boundary jets of real Helmholtz components; the proved finite-order lemma makes those modes vanish. The same argument removes the imaginary part after a constant phase rotation. Full-circle Fourier uniqueness gives actual finite sums.

Far-field equality yields equality on the unbounded common exterior. The transverse local sides have a connected common quadrant times the full circle, and accessibility puts that quadrant in the same exterior component. Smooth one-sided limits give all required matching jets. The rotation generator commutes with Helmholtz as a local differential operator on an arbitrary exterior domain. Finite local angular support therefore continues as P(L)U=0 throughout the connected exterior. Its action on the outgoing field remains O(1/r) by the fixed-sphere Green representation. Nonparallel incidence contradicts the polynomial leading term of P(L)p. Parallel incidence reduces to the zeroth mode, whose constant phase contradicts the oscillating coefficient-one plane at infinity.

## Reference boundary

The required arXiv theorem search returned related results but no exact match for the cited theorem. This was treated as a retrieval miss. Built-in web search then located the [primary PDF](https://arxiv.org/pdf/1909.10174), preserved in [references/CDLZ_1909.10174.pdf](references/CDLZ_1909.10174.pdf). Definition 1.1, the angle quantifiers in Theorem 2.7 and its determinant agree with the contextual description. The paper's interior planar setting and its own vanishing-order convention are not substituted for the formal Taylor-degree argument here.

## First unproved or false line and scope

There is no first unproved or false deduction within S(A)-(C). The statement makes no existence or convergence claim for nonzero formal series, and no such claim is needed.

The prospective transfer from arbitrary same-data contact to these complete spherical bands is outside the statement and remains unsupported; it is not used. This audit does not settle the original full injectivity problem, partial spherical arcs, nonspherical contacts, inaccessible cavities or separated nested configurations. It does not claim Lean/Horizon formalization or amend canonical project state.

## Reproducibility

Read the preserved prompt in mathematical order and the 17 sequential records. From the `formal_audit` directory, use the already installed interpreter:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -B check.py
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -B independent_audit.py
```

Both certificate runs returned exit code zero. These scripts write only their own output JSON in that directory. Copy the scripts to a separate local reproduction directory if preserving existing output bytes is desired. No installation or additional package is required.

All new artifacts reside inside this isolated verification workspace. The root [checksum manifest](CHECKSUMS.sha256) covers the stable run artifacts, excluding itself and the harness-owned live `log.md`. Memory channels remain under `memory/20260917T170524Z_e73f5c11d6f8/`.

