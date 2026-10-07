# Artifact guide

Read STATEMENT.md and CERTIFICATE_PROOF.md for the exact intermediate claim. The executable certificate is `python -B certify.py`; it requires only existing NumPy plus the standard library and `dyadic_interval.py`. It takes about 45 seconds. The final actual output is certificate_output.txt. Exact JSON raw endpoints use denominator 2^1024 and make the certificate assertions reviewable independently of decimal display.

Earlier discovery: two_ball.py, search_output.txt, roots_diagnostic.json. Validation: validate.py, convergence.json, validate_output.txt; the initial looser Newton stopping output is also retained. Every one of these is DIAGNOSTIC_ONLY.

translation_budget.py and translation_budget_output.txt are early floating budgets, not a certificate. In particular, N12 has M*E>1 and its resulting negative algebraic error expressions are invalid as error bounds and were not used. The corrected integer certificate explicitly asserts M*E<1.

certificate_output_N64_failed.txt preserves the first true interval failure, caused by an overly wide Jacobian enclosure. certificate_output_N80_pre_audit.txt preserves an initial N80 run whose low-mode kappa_0 bound was subsequently corrected; do not use it as the proof object. The final run uses kappa_0^2=64 and explicit positivity/domain checks.

The sphere_normal_zero directory was not changed. This branch proves no equality of far fields between distinct obstacles. A physical critical circle is an intermediate obstruction to an isolated-critical-points shortcut; it need not support a second real zero boundary.
