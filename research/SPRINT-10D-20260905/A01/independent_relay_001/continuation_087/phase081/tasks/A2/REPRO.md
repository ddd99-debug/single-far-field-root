# Reproduction

1. Read PROOF.md and the exact complete phase080 physical F1-F4 module named there.
2. Run the installed interpreter, without installation or environment changes:

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe results/c018_original/C018_NATIVE_LEAD_001/phase_081/tasks/A2/exact_checks.py

3. The exact output should match EXACT_CHECKS_OUTPUT.json. The rational tensor examples are supplementary checks; the general identities are proved symbolically in PROOF.md.
4. Read Martin2017.txt for the primary-source background, with its axisymmetry restriction and far-field normalization retained. The current general matrix proof does not import the source's restricted theorem.
5. No physical scattering residual, finite-mode equality, or original pair is asserted.
6. For the bounded follow-through, read HIGHER_ORDER_FOLLOWTHROUGH.md and run the same installed interpreter on higher_exact_checks.py. Its exact output is HIGHER_EXACT_CHECKS_OUTPUT.json. The exact current identities, source terms and all-mode sphere proof remain the primary evidence; the finite algebra checks supplement them.
