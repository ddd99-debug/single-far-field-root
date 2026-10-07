# Reproduction

Run from this generation workspace:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/c018_original/C018_NATIVE_LEAD_001/phase_081/tasks/C1/check.py'
```

The script uses only the standard library. `exact` output contains Fraction checks; `floating_diagnostics_not_certificates` is explicitly non-proof output. No plot, optimization, finite angular fit, numerical boundary solver or approximate Newton root underlies a claimed theorem.

`fetch_source.py` reproduces the public PDF download and invokes the already installed pdftotext executable. Re-fetching is unnecessary for mathematical checking because the PDF, extracted text and SHA256 receipt are present.

Read `FULL_ARGUMENT_R1.md` for the complete one-center finite-order argument and complete magnitude-wall barrier. Read `TWO_SOURCE_FOLLOWTHROUGH.md` for the exact separated-source mechanism and the complete two-ball error bound. `HOSTILE_CHECKS.md` records their first failure/limit checks. Independent review is still required before any promotion.
