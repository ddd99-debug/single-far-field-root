# Computation notes

The first attempted axial bracket [−1/2,1/2] did not straddle a contact; the exact sign assertion failed because both endpoint differences were negative. This is preserved as an unsuccessful bracket choice, not a failed mathematical exclusion. Exact evaluations at −1,−1/2,0,1/2,1 showed the sign change between 1/2 and 1. The final script therefore uses [1/2,1]. No coefficient or geometry was altered.

The successful script was then strengthened to bind the exact coefficients to the original frozen statement and to assert that the angle interval is narrower than the reciprocal of the exhaustive denominator bound. It was rerun successfully after those changes. All floats in its output are display-only. The proof-bearing outputs are the rational numerator/denominator strings, sign assertions, arithmetic degree argument, and exhaustive integer sieve.

The native installed interpreter used is C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe. No packages were installed or imported beyond the standard library. The Windows python alias was initially unavailable; the existing interpreter documented by the frozen phase074 REPRO.md was then used.
