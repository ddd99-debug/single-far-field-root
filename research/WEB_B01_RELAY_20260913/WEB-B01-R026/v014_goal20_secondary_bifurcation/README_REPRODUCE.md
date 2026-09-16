# Reproduce the full infinite linear certificate

From this directory, with Python 3.11 or newer:

```sh
python certify_secondary_bifurcation.py --out replay_user
```

The verifier uses only the standard library. Do not reuse an existing output JSON path.
It reads data/approximants_200.json and data/preconditioner_128.json as untrusted rational data.
It validates the whole infinite operator, all source tails, the approximation error AND its
u derivative, and the two remaining low rows. Run1 and run2 contain the actual original outputs.
The decimal previews are display values; signed integer endpoints with scale 2^512 are authoritative.

To regenerate candidate approximation data (optional; not needed to verify the frozen certificate):

```sh
python generators/generate_approximants.py --out generated_data
python certify_secondary_bifurcation.py --inputs generated_data --out generated_check
```

The generator uses mpmath, NumPy and SciPy; the versions actually used are in INPUT.json.
Regenerated approximations can differ by environment; acceptance must still come from the verifier.
The two `*_original.py` generator files and their stdout preserve the exact original invocation;
those originals had experiment-directory paths. The portable generator removes that path dependence.

`diagnostics/exploratory_scan_original_stdout.txt` is NOT a certificate. Especially its large-u
sign changes can be numerical artifacts; no other candidate from that scan is accepted here.
It is not evidence of extra branches, source intervals, or a plane-wave endpoint.

The nonlinear branch is proved in RESULT §§6–8 using the original complete PDE graph. This script
does not numerically solve a nonzero-rho PDE point or estimate rho0. Its interval certificate and
the nonlinear analysis are separate obligations; both must be checked for the branch theorem.
No old solver, local RH or independent audit is part of these commands.
