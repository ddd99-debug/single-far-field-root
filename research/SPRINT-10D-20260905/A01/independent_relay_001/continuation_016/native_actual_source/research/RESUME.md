# Resume this actual-source lane

Verdict: CHECKPOINT. RH_MODE=RETHLAS_ONLY. Device A author lane; required
gpt-6-astra/ultra, effective backend UNVERIFIED. No helper/verifier calls.

The authoritative task is data/relay001/continuation_016_actual_source.md.
Its original target was read and independently assessed in native memory
before opening its matching staged references. Do not import another
lane's results or pending audit verdict as mathematical authority.

Start with PROOF.md, especially (19), (24), (26)–(27), and Theorem 7.
The exact reindexing of both odd-sector conjugate terms is the new input:

    H_r(l;m,n)=K(l,n+2,m-2)U_(n+2)T_(m-2)-K(l,m,n)V_mD_n,
    M_l=H_b/A_b-Q_l H_a/A_a,
    dgamma_l=2(-1)^((l+1)/2) sum_s (-1)^s sum_(m+n=l+1+2s)(-1)^m M_l.

All m>=2,n>=0 and all s>=0 are present. On s=0 the actual matched summand
has the new asymptotic

    M_l=Q_l K(l,m,n)V_m(a)U_n(a)
             [2(b/A_b-b^4/(a^3 A_a))/m+O(m^-2+n^-1)].

Do not promote this to a nonzero dgamma_l. The exact positive-amplitude
factorial-cubed cancellation example in METHOD.md rules out that generic
inference. The active first open arrow is:

> Establish a nonzero lower bound on an unbounded sequence of the exact
> odd-degree sums (27), including all lower shells, that violates (40).

The next screened approach studies transforms of the exact shifted
sequences with relative control of signed sums; the volume identity (31)
is an equivalent form of the same arrow. QTAIL, QTAIL4 and the original
alternatives are undecided. No formalization boundary is frozen for an
endpoint theorem, and no Lean/formal proof is claimed.

## Reproduction with the installed interpreter only

Run from this isolated generation workspace. No packages are needed.
Use fresh output filenames or preserve existing reports before a repeat;
the diagnostic scripts refuse to overwrite their JSON output. Frozen
evidence/ files must remain unchanged.

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_actual_source/certify_blocks.py 02
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_actual_source/matched_source.py 100 400 full
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_actual_source/matched_source.py 450 500
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_actual_source/matched_source.py 452 500
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_actual_source/algebra_checks.py
```

N100 and N450 were originally run with archive/matched_source_v1.py's
bytes located at the main lane path. The current version additionally
records reindexed matched amplitudes; its N452 report contains the current
source hash. To reproduce the earlier bytes, use a lane-local copy with
the matching base module and adjust only its report destination to a new
lane-local path; retain the changed-source hash. The mathematical formulas
and old reports are preserved. No version has been independently verified
or rejected by a verifier; v1 is a diagnostic revision, not a rejected proof.

certify_blocks.py writes logs/.../block_02_certificate.json and currently
does not refuse overwrite; preserve or rename that live report before a
repeat. It uses exact integer intervals. The other numerical programs use
rounded Decimal arithmetic, with 10^-225 elementary-series and 10^-210
root stops even at larger context precision. They do not certify QTAIL.
quadratic_base.bessel is specialized to the root radii and sets j_1=0;
do not use that helper at an interior radius to test the volume identity.

## Packet and audit boundary

- PROOF.md: scoped mathematics, complete dependencies, and first unsupported line.
- blueprint.md: same proof draft followed by the full original target statement.
- METHOD.md: actual change of method, failure examples, diagnostics and limits.
- SOURCE_SCOPE.md: reference provenance and public retrieval.
- evidence/: frozen input derivations, exact and rounded computational JSON.
- archive/: previous diagnostic source bytes.
- logs/relay001/continuation_016_actual_source/: actual stdout and live reports.
- memory/relay001/continuation_016_actual_source/: native append-only records.
- STATE_DELTA.json: lane-local proposed delta, not canonical authority.

build_packet.py constructs the blueprint, copies identical evidence without
changing differing existing evidence, and creates the stable mathematical
manifest. packet_check.py checks hashes, statement preservation and artifact
presence; it is not mathematical verification. Its report is a live log
and excluded from CHECKSUMS.sha256, as are memory and operational status.

The input forbids native helper/verifier calls and delegates fresh
verification to root. Consequently blueprint_verified.md and real
verification JSON do not exist in this packet. They must not be fabricated.
