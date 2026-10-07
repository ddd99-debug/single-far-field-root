# Reproduction boundary

Run from the current isolated generation workspace using only the already
installed interpreter:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -B results/relay001/continuation_013_central_range/kernel_helper/check_algebra.py --output EXACT_ALGEBRA_REPLAY.json
```

Use a new simple filename for every run. The script writes only inside its
own helper directory and refuses to overwrite an existing output. It uses
only the Python standard library and does not import or execute any old
script. No installation or download is required. The original run used
the default output `EXACT_ALGEBRA.json`. Its original script is retained as
`check_algebra_v1.py`; that report counted 2,044 checks but omitted 100
successful reality assertions from its reporting counter. The corrected
run `EXACT_ALGEBRA_V2.json` reports all 2,144 successful assertions. No
algebra test failed in either run.

The exact finite checks cover p=0,...,16 and l through 45 for the angular
identity; 629 instances of the general parity residual subtraction with
conjugate radial variables deliberately independent; 500 identities in
the full quadratic load correction; and 403 identities in the exact
auxiliary radial family. Proofs for all indices are in `PROOF.md`.

These tests intentionally do not repeat the root's H_p inverse certificates,
full load computations, or native proof verification. The exact conditions
which those root-owned artifacts must establish are stated at the start
of `PROOF.md`. Only the helper artifact directory is sealed here.
