# Resume the actual-tail lane

Verdict: CHECKPOINT. The original fixed-plane endpoint remains unresolved.
RH_MODE=RETHLAS_ONLY; allowed history is original target first, saved
independent assessment second, then matching selected references and this
lane's outputs. Required gpt-6-astra/ultra; effective backend UNVERIFIED.

Start from data/relay001/continuation_016_tail_attack.md and preserve its
original-problem-first assessment requirement. Then read PROOF.md and
METHOD.md here. Do not accept the prior author higher-order claims or this
new author packet as independently verified merely because a process exited.

The lane selected original quadratic QTAIL, not QTAIL4. No incident path
change or additional finite wall jet was made. The selected first derivative
is exactly the forced M02 pair (2), uniquely reconstructed from the infinite
inverse and plane forcing. The previous I3/QTAIL4 route remains undisturbed
and unresolved; no conclusion about it follows from these new results.

The new precise input is:

    x0_l=f0_(l-2)-f0_l for l>=130, x0_l=0 below 130,
    f0_j=(G0_j-G0_(j+2))/(Q_(j+2)-Q_j),
    G0_j=(-i)^j[j_j(b)-Q_j j_j(a)]/2, Q_j=y_j(b)/y_j(a).

The actual x_l-x0_l has the sharp nonzero asymptotic (20)--(21), and the
angular correction has exact order 1/3 and type (23). This result is not a
nonlinear tail exclusion. Form the ACTUAL source through (30)--(31), then
the ACTUAL mismatch dgamma_l=g_(b,l)-Q_l g_(a,l). If QTAIL holds, all of
(36)'s rapid weighted bounds hold, and Phi in (33) satisfies (34).

The one first open arrow is:

> Prove an unbounded-sequence lower bound for the actual dgamma_l violating
> (36), after all nonlinear and two-wall cancellations in (30)--(33).

METHOD.md screens the next complex-angular approach and identifies the
directional estimate it still needs. Do not replace full comparison-field
coefficients by their leading asymptotic when bounding the opposite direction.
No bound for Phi itself is supplied by the order-1/3 theorem alone.

## Reproduction

Run from the isolated generation working directory. Use only the installed
interpreter; the programs need only its existing standard library:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_tail_attack/certify_blocks.py 02
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_tail_attack/tail_diagnostics.py 100 400
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_tail_attack/tail_diagnostics.py 160 500
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_tail_attack/radiation_split_diagnostics.py 240
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_tail_attack/commutator_diagnostics.py
```

Before repeating a diagnostic with the same parameters, rename its existing
live JSON report to a fresh filename within this lane's logs directory.
The diagnostic deliberately refuses to overwrite it. Keep all previous
reports and any failed executions. The immutable saved reports already
reside in evidence/ and must not be overwritten. Redirect repeated stdout
and stderr to new lane-local filenames as well.

The first program is an exact integer interval certificate for the M02
head; PROOF.md supplies the all-degree perturbation/reconstruction argument.
The other programs are rounded diagnostics. Their source hash fields and
all coefficients are retained in the JSON reports. The base's elementary
functions retain their 1e-225 series stopping threshold and 1e-210 root
tolerance even with a larger Decimal context. Zero subprecision outputs
must not be treated as exact cancellation. In the radiation diagnostic,
using the full low-degree y-comparison instead of cutoff 130 changes only
a finite polynomial, not the asymptotic or order/type result.

## Packet map

- PROOF.md: complete scoped author statements/proofs and first unsupported line.
- blueprint.md: proof packet followed by the exact original target statement.
- METHOD.md: failures, counterexamples, diagnostic scope and next proof input.
- SOURCE_SCOPE.md: selected reference authority and unused retrieval results.
- evidence/: frozen exact certificate and rounded JSON reports.
- archive/: first author draft before the radial-derivative remainder was clarified.
- logs/relay001/continuation_016_tail_attack/: actual stdout/stderr and reports.
- memory/relay001/continuation_016_tail_attack/: native append-only reasoning records.

CHECKSUMS.sha256 binds immutable mathematical inputs, proof text, source code,
dependency diagram, archive and frozen numerical evidence. It excludes live
logs, memory, RESULT/RESUME/STATE_DELTA, packet-check status, and itself.
STATE_DELTA.json is a proposed lane-local update only; no canonical control
file was modified.

No helper or verifier was called, as the task prohibits both. There is no
real verification JSON and no blueprint_verified.md. The root must independently
audit the complete scoped claims. Neither their potential acceptance nor an
eventual QTAIL exclusion would resolve original alternative A or B.
