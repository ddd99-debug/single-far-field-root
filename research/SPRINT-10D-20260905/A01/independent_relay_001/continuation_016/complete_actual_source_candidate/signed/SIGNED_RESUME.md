# Resume the exact signed-transform lane

CHECKPOINT. RH_MODE=RETHLAS_ONLY. Device A author lane; required model
gpt-6-astra/ultra; effective backend UNVERIFIED. Original-target-first
assessment is in memory/relay001/continuation_016_signed_transform/.

Read PROOF.md, especially (10), (12), (15)--(19), (21), (25)--(29).
The transform uses the actual forced M02 coefficients throughout.

The one first open arrow is PROOF.md (35): prove strictly positive
limsup |2 n! sum_(2<=m<=n+2)(-1)^m M_n(m)|^(1/n) over even n,
for the exact infinite M_n(m) in (25). The overflow has order <=1/3
by Theorem 5 and cannot cancel that positive exponential type. A proof
of this arrow would exclude actual QTAIL only for the selected auxiliary
route. It would not decide either original obstacle alternative.

Do not replace Q by dilation, replace Taylor coefficients by their leading
factorial terms, drop the t_0,t_1 or other low coefficients, or infer a
signed lower bound from Proposition 6. The all-orders perturbation example
in METHOD.md explains why coefficient asymptotics alone are insufficient.

No complete original-target proof exists here. The input prohibits native
helper/verifier calls and assigns fresh candidate verification to root.
No blueprint_verified.md or verification JSON is present or implied.
No rejected verifier version exists; archive/ preserves the staged source
bytes before destination adaptation, not rejected mathematical proofs.

## Reproduction

Run from this generation workspace with only the installed interpreter:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_signed_transform/packet_check.py
```

That command checks the immutable packet and exact statement preservation;
it does not perform mathematical verification. To repeat computations,
first preserve the existing output and use a newly versioned lane-local
destination in a preserved script copy. Most scripts refuse overwrites;
the inherited certify_blocks.py does not, so its existing certificate
must be preserved before rerunning. Never redirect into an older lane.
The commands originally executed were:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_signed_transform/prepare_sources.py
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_signed_transform/certify_blocks.py 02
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_signed_transform/radial_head_check.py
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_signed_transform/transform_checks.py
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_signed_transform/reduction_checks.py
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_signed_transform/transform_diagnostics.py 180 400
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_signed_transform/transform_diagnostics.py 300 500
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_signed_transform/transform_diagnostics.py 500 600
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_signed_transform/analyze_diagnostics.py transform_N180_P400.json transform_N300_P500.json transform_N500_P600.json
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_signed_transform/matched_transform_diagnostic.py
```

Exact raw reports, rounded finite vectors and stdout/stderr are in the
matching logs directory. Decimal tables have 1e-225 elementary-series and
1e-210 root stops even at 600-digit context precision. Only the separate
integer-interval reports are exact computational premises.

All new outputs stay within matching results, memory, logs and references.
No runtime was installed or changed; no Git, Goal, B, publication, purchase,
reset, merge, or canonical control operation was performed.

The checksum manifest covers stable lane code, proof documents, task input,
matching references, and raw logs. It excludes append-only live memory,
itself and packet_check.json, to avoid self-referential hashes. Any future
revision must preserve the current packet before regenerating a manifest.
