# Source and computation provenance

The complete mathematical audit is `AUDIT.md`; the exact input manifest is `INPUT_SNAPSHOTS.json`.

## Primary sources actually read

During this review, the primary NIST DLMF pages were opened successfully:

* [DLMF 10.50.1](https://dlmf.nist.gov/10.50.E1), resolving to section 10.50: the spherical Wronskian is W{j_n,y_n}=z^-2. This fixes the determinant derivative sign and the root identity 1/y_1=-R^2 j_1'.
* [DLMF 14.7.8](https://dlmf.nist.gov/14.7#E8): the Ferrers/Condon–Shortley convention is P_n^m=(-1)^m(1-t^2)^{m/2} d^m P_n/dt^m. Its m=1 and m=3 cases agree with both manuscript conventions after the explicitly recorded sign conversion.

The exact positive spherical-Hankel square polynomial and recurrence were read directly in the immediately preceding complete first-order audit from [DLMF 10.49.17–18](https://dlmf.nist.gov/10.49#E17) and [DLMF 10.51](https://dlmf.nist.gov/10.51). The second-order proofs reproduce the all-order bounds and their elementary derivations; those derivations were independently checked here. No undocumented asymptotic remainder or finite sampling is used for the transfer-sign or small-denominator assertions.

The ground-state identity, compactly supported Sobolev extension, angular pairing, phase-energy sum, moment-map reduction, range criterion, growth test, and kernel robustness are direct arguments in the reviewed proofs. No literature theorem is used to infer nonlinear continuation.

## Exact supporting program replay

Executable already present on the host:

`C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe`

The copied script uses only the Python standard library and exact `fractions.Fraction` arithmetic. No PYTHONPATH override, installation, numerical matrix library or special-function package is required for this angular check.

The actual command used the full absolute path to the copied `AUTHOR_exact_angular_checks.py`. It can be reproduced from this review directory with:

```powershell
& 'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe' '.\AUTHOR_exact_angular_checks.py'
```

The script writes `exact_angular_checks.json` next to itself, inside this review directory. It exited zero and reported `PASS_EXACT_FINITE_TRANSCRIPTION_CHECKS`. The author JSON was preserved separately as `AUTHOR_exact_angular_checks.json`; the replay is byte-identical, SHA256 `4648cafe7c341a7c5ece95d6c5a29dfe9526d4dac3ca9a134bcc27e45281baed`.

The checked degrees are 3–64 for the associated-Legendre triangular identity and 1–64 for the derivative-Legendre norm. The exact scaled Gram leading principal minors are 3,3,8. These are finite transcription checks. All-degree identities and range claims rest on the complete analytic arguments, not an extrapolation from this program.

The earlier first-order finite Arb certificate was actually replayed in `../complex_first_order_hostile_review/`, including its final frozen CLI version, with outputs equal to its author certificate. Its full statement, proof, program and certificate are included in the current snapshots as the explicit commutator-injectivity dependency. The unchanged certificate was not run yet again in this audit. No earlier native verdict is used as a mathematical premise.

No actual quadratic-forcing probe was run by this review. Such finite probes do not enclose the entire first-order tail and therefore are exploration, not an infinite obstruction certificate.
