# Independent finite-certificate audit

Run: `20260908T184641Z_06546b8c20ae`.
RH_MODE: `AUDIT_RH`.
History visibility: submitted packet only, including this run's `prompt.md` for exact artifact comparison. No old verdict, exploratory computation, control file, branch, or other workspace was consulted or changed.
Model-backed mathematical role: inherited user-required `gpt-6-astra` / `ultra`.

Terminal lane verdict: **CERTIFIED_NUMERIC**.

The submitted finite certificate replays successfully. No critical error or gap was found in the assigned finite computation. This lane does not adjudicate the complete R/C/S statement; the infinite operator estimates, PDE construction, topology bridge, and remaining conclusions are assigned to the parent audit.

## Verified finite statement and hypotheses

For the unique roots `a` and `b` of `sin r-r cos r` in the two submitted rational intervals, all `e_j=tau_j-conjugate(tau_(j-2))` for `2<=j<=129` are nonzero. The two principal blocks of the submitted operator, on even indices 2 through 128 and odd indices 3 through 129, are invertible with infinity norm of their inverses strictly below 1000. The three finite exponential inequalities and the exact rational inequality `30*130*H_128 < 10^-200` hold.

Hypotheses and conventions audited: real positive radii, `h_l=j_l+i y_l`, `tau_l=h_l(b)/h_l(a)`, the submitted `delta_l`, and the scalar `d_j=j(j-1)/(2(2j+1))`. The code constructs the exact finite submatrices of equation (4.3), provided that analytic definition is the intended parent operator. It uses full root boxes, not approximate midpoint roots.

## Sequential code and arithmetic checks

1. The source sets `ctx.prec=768`. Every division requiring a rational value uses `fmpq` or Arb/Acb operands. No NumPy, machine-precision approximation, residual tolerance, or heuristic determinant enters the computation. `assert` statements were enabled: neither `-O` nor an optimized Python run was used.
2. With `g(r)=sin r-r cos r`, direct differentiation gives `g'(r)=r sin r`. The initial boxes produce derivative enclosures of fixed signs: approximately `[-4.39 +/- 0.00470]` and `[7.66 +/- 0.00282]`. Endpoint signs are opposite, hence continuity gives existence and strict monotonicity gives uniqueness. Every bisection is exact rational arithmetic; Arb certifies the midpoint sign before a side is discarded.
3. The two final rational brackets both have exact width `1/(1000*2^320)`, approximately `4.681676e-100`, hence below `10^-99`. Independent checks show that the constructed Arb root balls contain both exact rational endpoints. The final endpoint value balls retain opposite signs. The simplified derivative `j_1'(R)=sin(R)/R` at a zero is nonzero in both final boxes, approximately `-0.2172336282` and `0.1283745535`.
4. The initial `h_0` and `h_1` expressions agree with `j+i y`; the recurrence generates every required order through 131. For every degree used in either matrix block, `scale.contains(0)` is false. The diagonal and adjacent entries implement (4.3) with the stated signs. The lower entry is omitted precisely at each first row, where `d_0=d_1=0`; the upper entry is omitted precisely at each last row, as appropriate for a principal block. All other matrix entries remain exact zero.
5. Both 64 by 64 inversions return without error. Every one of the 128 absolute-entry row sums is enclosed by a real ball strictly below 1000. Independent parsing of the saved enclosures also verifies the stronger bound below 8 for every row. The largest even and odd enclosures occur at indices 2 and 3 and are approximately `7.8679979282` and `3.9958706756`.
6. The exponential expressions are enclosed near `0.7198756265 < 3/4`, `0.8213134978 > 4/5`, and `1.6552250937 < 2`. Exact rational evaluation of `30*130*H_128` is enclosed near `4.4102898739e-273`, far below `10^-200`. The exact ratio inequality `64/(255*257)<1/1000` also passes. These checks validate the finite constants only; their application to every tail index is a written-analysis obligation handled by the parent.

## Arb/Acb inverse semantics

Installed metadata identifies python-flint 0.7.1 and FLINT 3.2.0. The installed `acb_mat.inv` docstring was recorded. The [official python-flint 0.7.1 source](https://github.com/flintlib/python-flint/blob/0.7.1/src/flint/types/acb_mat.pyx) confirms that `inv()` uses `nonstop=False`, calls `acb_mat_inv`, and raises `ZeroDivisionError` when that routine reports failure. It does not choose an approximate-only routine.

The [official FLINT 3.2.0 documentation](https://github.com/flintlib/flint/blob/v3.2.0/doc/source/acb_mat.rst) specifies that successful `acb_mat_inv` certifies invertibility and encloses the exact inverse. Its ordinary matrix routines retain rigorous error bounds; the separate routines with `approx` in their name are those that discard input radii. Thus the successful return is a validated inverse, rather than an inverse of only the midpoint matrix.

Every exact matrix arising from any admissible root pair is contained entrywise in the Acb input matrix. Repeated appearances of a root or coefficient may widen an interval enclosure, but do not remove the exact correlated matrix from it. Consequently the success and row-sum bounds cover the true matrix at the exact roots. No independent residual test is needed as a missing premise once the successful routine's documented contract is checked.

The first attempted version tag `v0.7.1` returned an access failure; the correct official tag `0.7.1` was subsequently opened and read. The version-matched FLINT documentation also opened successfully. Those earlier URL failures are not mathematical findings.

## Exact reproduction and comparison

The recreated source was independently compared with the submitted Python file artifact extracted solely from this run's `prompt.md`. It matches after normalizing only line endings and the terminal newline. The entire replayed JSON is structurally equal to the submitted JSON. In particular, all 128 full row-bound strings and both complete rational bracket records match exactly. This supplements the initial direct inspection; no mathematical proof text was segmented or checked by a utility program.

Replayed certificate SHA256: `ddcd76c83290d9040506a19e98b72643d9a229f7ca634112bdfb5500b83f3436`.

Source SHA256: `43b9a184bff93eaf9b9305b1c1b50efc4f88727cb90b9b930415dd3c27532e00`.

The replay command used the already installed interpreter and exited zero. Raw stdout, empty stderr, metadata, source, the full certificate, independent detail checks, and the exact comparison are preserved beside this report. No runtime, package, library, browser, or replacement interpreter was installed or downloaded.

From the verification workspace, reproduce using PowerShell and a fresh output filename:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -X utf8 'results/20260908T184641Z_06546b8c20ae/certificate_audit/certify_complex_dipole.py' --output 'results/20260908T184641Z_06546b8c20ae/certificate_audit/reproduction_fresh.json'
```

The exact detail checker and artifact comparison scripts are also supplied. Their recorded outputs are `detail_checks.json` and `artifact_comparison.json`.

## Scope and first open arrow

No first unsupported implication was found inside the finite certificate. The assigned finite-audit done conditions are met. The next dependency outside this lane is the implication from the validated finite blocks and written all-order estimates to invertibility of the full infinite operator. The parent independently audits that implication and the physical conclusions; this finite result alone does not establish C, R, S, nonlinear equality, or any pure-plane obstacle pair.

Critical errors: none.
Gaps: none within the assigned finite scope.

