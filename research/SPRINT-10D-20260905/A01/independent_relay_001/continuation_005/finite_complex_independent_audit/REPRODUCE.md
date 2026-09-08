# Exact certificate replay

Use the existing Python executable, with no PYTHONPATH setting:

    & 'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe' 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_005\finite_complex_independent_audit\check_complex_algebra.py'

    & 'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe' 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_005\finite_complex_independent_audit\check_complex_green_amplitudes.py'

Only Python standard-library modules are needed. The copied
programs write their named output files in this audit directory.
The author copies are retained separately with the AUTHOR_ prefix.

Actual independent run: both exit codes were 0 and every assertion
passed. The corresponding author and replay hashes match exactly:

    COMPLEX_ALGEBRA_OUTPUT.txt:
    b63acef324ae7e746c8b67e91a888c102a0ee14b9d9e76bda7ddd39426b37b44

    COMPLEX_GREEN_AMPLITUDE_OUTPUT.txt:
    530f225f93a8768a1f9e87c27bd7aaefc64eb6534581e29172d0e19c8cddf0fc

The first program checks finite polynomial identities, sizes
M=2,...,8 and representative conjugation involutions. The second
checks Green derivatives through total order four, covering
35 multiindices. Neither program verifies Ax, all-order or all-M
claims, analytic continuation, or the complete theorem.
Those obligations are separately assessed in AUDIT.md.
