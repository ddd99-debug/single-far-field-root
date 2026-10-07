# Reproduction of the finite interval certificate

The complete proof is in COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md.
The program checks the exact root intervals, two finite inverse matrices,
and the constants used in its analytic infinite-tail argument.
The program alone is not a proof of the infinite boundary problem.

The existing Windows interpreter used for the certificate is:

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe

It has Python 3.12.14 and python-flint 0.7.1. The script sets Arb precision
to 768 bits and does not use NumPy, SciPy, floating root estimates or the
earlier probe's outputs. No installation is needed.

From this directory, the following PowerShell command writes a new result
without changing the frozen original certificate:

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' '.\certify_complex_dipole.py' --output '.\fresh_complex_dipole_certificate.json'

Use a fresh destination that does not already hold preserved evidence.
Do not use Python's optimized mode, which disables the certificate's
assertions. Successful completion must have process exit code zero and
JSON status PASS. All 128 inverse row-sum enclosures and both rational
root brackets must be present. The replay performed before freezing
is retained separately, together with the actual execution metadata
and a byte comparison against the original result.

The recorded replay completed at 2026-09-08T18:41:22.395360+00:00,
with process exit code zero, status PASS and exact certificate byte
equality. Its evidence is CERTIFICATE_REPLAY.json,
CERTIFICATE_REPLAY.certificate.json, CERTIFICATE_REPLAY.stdout.txt and
CERTIFICATE_REPLAY.stderr.txt. The last file is empty. The original
certificate remained unchanged. The replay wrapper is
replay_certificate.py; use a fresh --prefix for another preserved run.

The finite computation uses only directed Arb/Acb ball arithmetic and
exact fmpq rational arithmetic. Acb inversion must succeed on the entire
root boxes, not only at their midpoints. Every inverse row sum must be
strictly below 1000. The exact rational tail estimate must be
30·130·H_128 < 10^−200. The manuscript supplies the all-order estimates
that make this one scalar bound control every omitted row and coupling.

Different compatible Arb releases may print different ball radii while
still proving the same inequalities. In that case a byte difference
must be reported; it is not automatically a failed mathematical check.
Revalidate all assertions and compare the enclosed quantities and scopes.

The exploratory probe uses a different, already installed interpreter:

    C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe

That runtime has NumPy 2.3.5. Its files complex_dipole_probe.py and
complex_dipole_probe.json are explicitly noncertified truncation evidence.
They are not loaded by the interval certificate. Their approximate
second radius differs slightly from the exact Arb-enclosed radius;
the exact proof and interval program use only rational root isolation.

CHECKSUMS.sha256 binds the frozen packet. The theorem concerns first
derivatives only, irrespective of a successful certificate replay.
