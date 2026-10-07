# Full independent verification of the v2 imaginary-translation countertest

Terminal verdict: PROVED
Verification JSON verdict: correct
Scope: the supplied finite countertest statement and all eight proof sections.

Run_id: 20260909T081842Z_9d286852dec5
RH_MODE: AUDIT_RH
History visibility: user-supplied v2 packet only. Prior verdicts, author audits,
repair assertions and M74 are not mathematical premises.
Required model preset: inherited gpt-6-astra / ultra. Backend identity and effort
are not independently attested by this audit. No model-backed helpers or
recursive agents were invoked.

## Statement and hypotheses

For fixed k>0, arbitrary fixed real v, a nonzero complex-linear angular
distribution supported in {omega·v>=a>0}, and a nonempty bounded smooth domain,
the hypothetical whole zero boundary gives H'(0)=0,
H''(0)=4||partial_v W||²>0, and the exact-a finite-order exponential estimate.
These scalar properties force a later maximum.

The two explicit three-atom fields prove that those properties, even with the
Helmholtz equation and spectral resonance of the second ball, do not exclude
such a maximum or imply log-convexity. Neither field has a bounded complete zero
boundary on any domain. The second ball independently has three linearly
independent Dirichlet eigenfunctions at k².

## Verification and dependencies

All eight proof sections were checked in their written order, with 94 records
in statement_checks.json. There are zero proof critical errors and zero gaps.
The general vector is never assumed unit: a<=|v|, n=v/|v| at a supporting point,
and fixed-v constants are handled correctly throughout.

FOUNDATIONS.md independently derives finite distribution order, entire
dependence, spherical Fourier injectivity through Gaussian convolution,
analytic continuation, the Green identities, distributional Helmholtz
analyticity, and smooth-patch Cauchy uniqueness. It also checks the radial
eigenfunctions, eigenspace comparison and normalization scaling.

Four reference records and both arXiv-first/web-fallback searches are preserved.
No external-paper theorem was cited by the submission, and no search snippet
was adopted as a dependency. The independent derivations meet the requested
foundation boundary without pretending that an unmatched search disproves a
standard fact.

The fresh independent Fraction-based executable passed 52 checks. They cover
the actual Gram quadratic forms, derivative energy, signed moments,
factorization, boundary polynomial, root brackets, exact direction geometry
and normalization checks. Analytic claims and exact root existence are proved
in prose; no floating root or numerical residual is a theorem certificate.

## Failure preservation

The verifier's first arithmetic run had one failure caused by its own
mistyped expected y^4 derivative-energy coefficient, 2945/8. The correct value
is 256+108(191/192)=5815/16. The submitted proof's asserted identities passed.
The failed script, raw stdout/stderr and JSON remain in the attempt1 files.
The corrected run is in audit_exact.attempt2.stdout.log and exact_checks.json.
The unsuffixed stdout/stderr also remain the original failed run and are not
represented as successful logs.

The first static-manifest check also detected that the patch had removed one
terminal blank line from the corrected verifier script. The complete byte diff
confirmed exactly that newline change plus the expected coefficient change.
The rejected finalizer and reproduced raw failure logs are preserved as
finalize_manifest.attempt1.py and manifest.attempt1.*. The finalizer now checks
both byte changes explicitly; neither changes the submitted proof.

The two incomplete foundation retrieval matches are recorded in failed_checks
as retrieval limitations resolved by independent derivation, not proof errors.
The old v1 wrong verdict is preserved as supplied history in INPUT_PACKET.md;
this audit neither overwrote that verdict nor audited its external hash/copy
assertions.

## First unsupported line and scope limitations

First unsupported line of the submitted scoped proof: none found.

Exactly one first open arrow outside this completed audit:
whole-boundary zero trace plus strict-hemisphere spectrum
=> a contradiction using information beyond the finite initial scalar identities.

This audit does not resolve that arrow or the original physical fixed-plane
inverse problem and its entire-extension gap. It makes no Lean claim and no
promotion of canonical project state.

## Reproduction and integrity

Read INPUT_PACKET.md, then statement_checks.json in index order and FOUNDATIONS.md.
Run from this verification workspace with the existing interpreter:

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260909T081842Z_9d286852dec5/audit_exact.py'

Observed interpreter: Python 3.12.14 at that exact installed path.
Only the Python standard library is used.

INPUT_PACKET.md is a byte-preserving copy of this run's supplied prompt.md;
its SHA256 at capture was
BD58FF0FBB835BA400C97FE89A2C993F033E1823DB594A1E193F3294F2AB27B4.
It contains the complete statement, proof and accompanying source records.

CHECKSUMS.sha256 includes the static evidence and final verification JSON.
MANIFEST_POLICY.md explicitly excludes live runtime-owned logs and the checksum
file itself. No installer, replacement interpreter, Git, Device B, Goal,
publication, merge, original-source edit or external paid API was used.
