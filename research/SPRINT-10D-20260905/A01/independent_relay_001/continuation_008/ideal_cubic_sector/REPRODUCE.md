# Exact finite countercheck

Executed once, successfully, using the already installed Python:

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe -B -X utf8 exact_watson_checks.py

Run with this directory as the working directory or pass the absolute
script path. Output is written next to the script as
exact_watson_checks.json. Only Python standard-library Fraction algebra
is used. Actual exit code was 0; all 277 checks passed. No flint or
floating asymptotic evaluations were used and no packages were installed.

Checks cover complete shifted angular polynomials for n=0..32,
triplication and beta generating moments, shifted coefficient identities,
formal ODE powers p=-12..12, endpoint rational corrections, and derivative
coefficients through order 12. They do not prove the infinite asymptotics
or any remainder bound; these are proved by the supplied integrals.
The exact source SHA and actual interpreter/version are in the output.
