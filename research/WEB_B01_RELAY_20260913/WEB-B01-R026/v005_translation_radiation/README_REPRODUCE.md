# Reproduction

Run `python verify_translation_radiation.py --out NEW_DIRECTORY` from any working directory. Python 3.10 or later and only the standard library are required. The program refuses to overwrite an existing raw file.

It verifies the frozen source identities, exact universal degree-six and degree-four source-density terms, the Legendre product, 26 finite normalization coefficients, four exact radial-centroid checks, and a finite left-inverse/projection model. It does not solve the scattering PDE or certify the actual field Gram numerically. General mathematical assertions are proved in RESULT.md, not by this script.

`run1/translation_radiation_checks.json` and `checks.txt` contain the original complete output; REPLAY.json records a separate-directory same-author byte replay. The model Gram is explicitly not the physical Gram.
