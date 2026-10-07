# Reproduction

Use the user-specified installed interpreter C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe. No package installation is needed. Numpy and mpmath were unavailable in this interpreter; the actual certificate uses only the existing Python standard library. No replacement runtime was used.

From this A3 directory, run in order:

1. decimal_binding_check.py
2. tail_inequalities.py
3. adjoint_certificate.py
4. freeze_bounds.py
5. assemble_packet.py

The first complete adjoint certificate took1630seconds. Its carrying input ADJOINT_PROBE.json is frozen; reproduction of the mathematical certificate does not require regenerating its numerical selection. adjoint_probe.py can reproduce the unvalidated selection and signed-pairing diagnostics from the workspace's exact phase074 second-endpoint arrays. nonlinear_tube_probe.py is explicitly a sampled diagnostic and is not a carrying dependency.

All exact arithmetic endpoints use denominator2^256. JSON decimal tokens used as rational inputs are checked independently against a Fraction JSON decoder. Display floats, elapsed times, optimizer convergence and wall samples do not certify a mathematical claim.

For independent verification use STATEMENT.md with FULL_PROOF_WITH_INPUTS.md, which embeds every carrying coefficient array, integer source and actual output. No verifier was invoked by this author role. PROOF_v0_prefreeze.md, PROOF_v1_presolid_harmonic.md and PROOF_v2_before_final_header.md preserve predecessor text; the corrected proof distinguishes analytic scalar fields from pointwise square roots at the poles. freeze_bounds_v0_encoding_failure.log preserves the harmless GBK output failure before the explicit UTF-8 repair.
