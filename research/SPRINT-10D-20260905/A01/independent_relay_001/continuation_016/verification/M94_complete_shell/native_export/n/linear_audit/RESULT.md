# Scoped linear proof verification

RH_MODE=AUDIT_RH. Visibility: current supplied packet, its two explicitly supplied accompanying artifact paths, and fresh verifier work. Requested mathematical configuration: gpt-6-astra / ultra. Effective backend identity: UNVERIFIED.

Terminal verdict: PROVED.

This verdict is limited to continuation_016_all_mode PROOF.md, Definitions, Lemmas 1–5 and Theorem 6: the unique rapid solution of the complete forced m=0,2 first-order system, its actual smooth outgoing fields, and its smooth real wall heights. It is not an acceptance of the entire composite candidate and does not resolve the original obstacle problem.

## Statement and hypotheses

At the exact first two positive j1 zeros a,b, with fixed original k,d and auxiliary degree-one seed, the all-degree equations M with e0=e1=0 have exactly one coefficient pair satisfying R. The normalized coefficients reconstruct the stated forced first-order field and real heights. The necessary-deformation interpretation assumes differentiable real smooth walls and differentiable outgoing fields as explicitly stated in the input.

## Dependencies and checked proof

Detailed sequential records are in linear_checks.json and the run memory statement_checks channel. Every deduction from the explicit special-function definitions to the all-degree reconstruction was reviewed. The matrix reduction was derived independently, including both integrations back from the recurrence, their limits at infinity, and degree 0/1 equations.

The head is degrees 2 through 129. The tails include rows 130 onward and the two head upper couplings t128,t129; the lower couplings -p128,-p129 belong to rows 130,131. The analytically proved row bound is at most 8704 E128 in the coefficient l1 norm, below 10^5 E128. It controls the full infinite operator rather than a sampled tail. The exact rational comparison puts this below 10^-100. The finite inverse norm is below 13, with the proved weaker bound 10^6 used in the argument.

The resulting bounded inverse gives a bounded coefficient solution; its own recurrence gives rapidity in every weighted l1 norm. The two infinity conditions recover M. Positive Hankel modulus coefficients give uniform radial domination, and derivative recurrences give the polynomial factors needed for both smooth convergence and the Sommerfeld limit. The m=2 factor (1-t^2) removes the apparent polar division in the heights.

No critical error or gap was found in this scoped chain. No external-paper theorem is used as a black box in this part: the cited DLMF background and unrelated theorem-retrieval results are expressly excluded from its proof dependencies. Standard spherical harmonic calculus and elementary uniqueness are instantiated as stated.

## Exact computation

The unchanged supplied certify_linear.py was copied into results/relay001/continuation_016_all_mode beneath this verifier directory. Its relative output therefore went to this verifier directory's logs/relay001/continuation_016_all_mode. The author artifact was preserved in author_snapshot/linear_certificate.json.

The interval arithmetic, signed division, complex rectangle inversion, Taylor remainder indices, root branch uniqueness, exact use of j1(root)=0, complex tridiagonal LU and inverse row bounds were separately inspected. Rerun exit code was 0. The fresh certificate is byte-for-byte identical to the author artifact: 125293 bytes, SHA256 e96c7d1184a31b4c7c5fe6018558dd276548a58e64f015a4a74860be6205ea37. Every exact field and the interpreter metadata match. Script SHA256 is cf7b7c7916e1dafd6f2ce98f1df48f251573b750fd49a5b84f49c23362bfbcd5.

comparison.json records the provenance and comparison. logs/certificate_stdout.txt is the actual rerun stdout. No package or runtime was installed or modified.

## Limits and first open arrow

There is no unsupported line within the scoped linear chain. The next stated open arrow on the original affine interpolation is:

Actual quadratic scalar sources of the selected first derivative => QTAIL.

The separate nonlinear and physical proofs are outside this delegated audit. No large finite Decimal coefficient is used here as a nonsmoothness result. No nonlinear family, endpoint counterpair, original uniqueness theorem or Lean result is asserted.

## Reproduction

From this linear_audit directory, execute the existing interpreter on results/relay001/continuation_016_all_mode/certify_linear.py. Both results/relay001/continuation_016_all_mode and logs/relay001/continuation_016_all_mode must exist first. The unmodified script will replace only the verifier-owned fresh certificate. Compare its bytes with author_snapshot/linear_certificate.json.
