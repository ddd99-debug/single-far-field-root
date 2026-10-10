# Reproduction and exact returns

All mathematical formulas and constants are in A003; shared-interface checks are in A004. The exact algebra uses small rational polynomials and fixed integer comparisons only, with no sampled geometries or PDE discretization.

`gaunt_moments_exact.js` and `hankel_recurrence_exact.js` were executed in the existing functions JavaScript evaluator with a caller-local `let output=[];`, then `eval(source);` and display of `output`. Initialize that array before evaluating either retained source. Their matching `.log` files retain the actual returned lines. BigInt fractions are normalized by gcd. The latter check proves polynomial identities for all variables by coefficient equality, not by finite samples.

`threshold_checks.json` records the actual exact comparisons `497664n*8n**108n > 10n**50n*3n**108n` and `110000n*3n**36n*2843730n < 72n*10n**27n`. These certify the displayed bounds under8/3<e<3; they do not instantiate a new n.

`integration_exact.js` records the exact final rational margin under pi>3; `integration_exact_return.json` records its actual arithmetic result. The forward mathematical modules, not this final addition, carry the PDE claims. No arithmetic log is called a proof-service response.

`bind_reads.ps1` only reads the enumerated workspace files and writes READ_SCOPE.json under this assigned directory. CHECKSUMS.sha256 binds this A packet; external module hashes are in READ_SCOPE. Old files and peer files were never written by A.
