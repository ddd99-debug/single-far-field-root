# Exact Green-amplitude replay

Run the local audit copy with the existing executable:

    & 'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe' 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_005\finite_multipole_independent_audit\check_green_amplitudes.py'

No PYTHONPATH or third-party package is required; the copied script
uses Python standard-library modules only. It writes
GREEN_AMPLITUDE_OUTPUT.txt in this audit directory, leaving the
author directory untouched.

Actual replay: exit code 0; all assertions passed. Script SHA-256:
d73f11c5754b75fe7588c67b41b665fdd1e547ef8ae6dfb800821152d51271dc.
The copied author output and independently replayed output have the
same SHA-256:
4b3a892b33a775e2bd5001331c897a78419df6796a3b918437eb1dca2e0fd83a.

The calculation is exact sparse integer polynomial arithmetic with
formal L=ik, through total derivative order four, over 35 multiindices.
It checks the low-order formulas, trace, leading term and alternative
derivative paths modulo the unit-sphere polynomial.
It does not check Ax, synchronization, arbitrary derivative orders,
or the full no-zero-surface theorem; those are mathematical proof
obligations reviewed separately in AUDIT.md.
