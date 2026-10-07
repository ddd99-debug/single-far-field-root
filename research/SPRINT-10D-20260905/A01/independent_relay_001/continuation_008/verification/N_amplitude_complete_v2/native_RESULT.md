# Independent verification of the original-plane amplitude countertest

Run: `20260908T214929Z_2e82e11926ed`  
RH_MODE: `AUDIT_RH`  
Terminal verdict: `PROVED` (the submitted scoped theorem only)  
Native verification verdict: `correct`

The full supplied markdown proof passes. No critical error or mathematical gap was found. The finite certificate was executed afresh using the installed interpreter; every field of its output matches the submitted output. The infinite-tail estimate and identification with the physical derivative were checked separately.

The theorem fixes arbitrary real `k>0` and real unit `d`, uses exactly the ball of radius `3/k`, and keeps the coefficient-one incident wave `exp(ik x.d)`. Its outgoing scattered field satisfies

\[
\left.\frac{d}{d\rho}|s((3/k+\rho)d)|^2\right|_{0+}>k/3.
\]

The resulting local exterior overshoot refutes the proposed universal amplitude bound. It does not produce another obstacle or an additional entire zero boundary.

Verification proceeded in the submitted textual order. The full deduction records are in `audit_memory/statement_checks.jsonl`; reference checks are in `audit_memory/reference_checks.jsonl`.

1. **Scope and radial foundations.** The actual exterior Dirichlet solution has smooth data on a smooth sphere. Classical local boundary regularity gives the one-sided derivatives used here. Exterior uniqueness applies at every positive real frequency, without an interior-eigenvalue exclusion. The initial radial functions and recurrence give the radial equation and `W_n=1/r^2`; hence `h_n(3)` cannot vanish. For the Wronskian induction at `n=1`, direct differentiation gives `j0'=-j1` and `y0'=-y1`; subsequent indices use the three-term recurrence. No negative-index function is needed.

2. **Finite exact arithmetic.** The Taylor remainder bounds at 3 and 6 are valid Lagrange bounds. Gaussian rational operations, signed interval scaling, and outward rounding are exact. The fresh replay confirms `0<b2<b3`, `b3>1/2`, and the stated exact value of `C`. Crucially, the final interval uses the unrounded trigonometric enclosures. It is enclosed by

   \[
   [368889621/10^9,\;369172127/10^9].
   \]

   The lower endpoint exceeds `1/3` by the exact positive amount `106668863/3000000000`. The arithmetic establishes constants only until the analytic tail and physical identity have been justified.

3. **Every remaining angular mode.** The recurrence preserves positive increasing `b_n` from `n=3` and yields `|h_n(3)|>(1/2)(2/3)^(n-3)(n-2)!`. The Legendre integral bounds `|P_n(t)|` by one uniformly, including both endpoints. The resulting majorant has ratio at most `81/550<1/6` for all `n>=12`. Therefore the entire omitted tail is strictly less than

   \[
   T=(6/5)t_{12}=81/1146880<1/1000.
   \]

4. **Exact physical boundary derivative.** Rotational uniqueness implies axisymmetry. Legendre projection gives the scalar radial equation; Rodrigues' identity supplies the incident coefficient `i^n(2n+1)j_n(r)`. Outgoing radiation selects `h_n`, and the zero trace fixes the scattered coefficient. Each projected smooth physical field can be differentiated at the boundary before any infinite-series recovery. The Wronskian gives exactly `a_n=-i i^n(2n+1)/(9h_n(3))`. The tail majorant gives a uniformly convergent continuous series. Its coefficients match those of `q`; Legendre completeness and continuity establish equality everywhere, including the pole.

5. **Sign, intensity, and original normalization.** From `z_n=3 exp(-3i)h_n(3)`, the prefix of `q(1)` is `exp(-3i)C`; thus the prefix of `exp(-3i)q(1)` is `exp(-6i)C`. The tail error in `-2 Re(exp(-3i)q(1))` is less than `2T`. On the boundary, `s=-exp(3i)` and `s_r=q-i exp(3i)`, so differentiating intensity gives precisely `-2 Re(exp(-3i)q(1))`. Dilation `y=kx` preserves the exact incident coefficient and radiation condition and multiplies this derivative by `k`. Continuity then gives a collar where the derivative exceeds `k/6`; integration from intensity one proves the stated strict overshoot.

No research-paper theorem is cited, so the skill's conditional arXiv-then-web paper-matching procedure has no applicable citation. Classical hypotheses were checked directly. As supplementary corroboration, the incident expansion matches [NIST DLMF 10.60.7](https://dlmf.nist.gov/10.60#E7), the radial identities match [DLMF 10.51](https://dlmf.nist.gov/10.51), and the Wronskian matches [DLMF 10.50.1](https://dlmf.nist.gov/10.50#E1). These checks introduce no new premise.

An independent analytic helper explicitly used `gpt-6-astra` with `ultra` reasoning and reconstructed the analytic dependency chain. Its conclusions agree with the root's deductions; agreement itself is not proof evidence. The root independently checked the submitted chain and replayed the exact arithmetic.

There is no first unsupported implication within the submitted theorem. The single first open arrow for the original problem remains: **exclude or exactly realize a second entire closed zero Dirichlet boundary of a coefficient-one single-plane physical field.** This audit makes no canonical project-state change and no claim that the original problem is resolved.

Reproduce the arithmetic from this verification workspace with:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260908T214929Z_2e82e11926ed/replay_certificate.py'
```

The replay reads the submitted `prompt.md` without changing it and writes the copied certificate, exact raw JSON, stdout/stderr logs, unrounded intervals, source hashes, and comparison results under `audit_replay/`. Only standard-library code is used; nothing is installed. `CHECKSUMS.sha256` covers the stable output artifacts and memory snapshots, excluding itself and the runtime-managed live `log.md`.
