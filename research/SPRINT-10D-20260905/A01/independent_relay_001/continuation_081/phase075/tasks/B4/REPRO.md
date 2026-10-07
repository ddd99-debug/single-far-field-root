# Reproduction

Working directory is the isolated generation workspace. No installed packages are needed for the two exact computations.

Run the installed interpreter:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/c018_original/C018_NATIVE_LEAD_001/phase_075/tasks/B4/rough_cutoff_test.py'
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/c018_original/C018_NATIVE_LEAD_001/phase_075/tasks/B4/cusp_geometry_test.py'
```

Each script writes its complete exact-fraction JSON next to itself and prints the same object. These are geometric hostile tests, not numerical scattering certificates. The analytical all-parameter inequalities are stated in PROOF.md; the printed rational samples are independent arithmetic checks, not a substitute for those proofs.

For review, read STATEMENT.md, CARRYING_FOUNDATIONS.md and PROOF.md together. FAILED_ATTEMPTS.md preserves the abandoned routes; SOURCES_AND_EXPOSURE.md gives the actual reading order and scope. Public PDFs and their existing-Poppler extracted text remain in downloads/. Native memory uses problem_id `c018_original/C018_NATIVE_LEAD_001/phase_075/tasks/B4`.

No verifier was called. CHECKSUMS.sha256 hashes all files in this task directory except itself. Changing a file requires regenerating that manifest.
