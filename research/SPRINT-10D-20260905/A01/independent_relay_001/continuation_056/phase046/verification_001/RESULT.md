# Verification result

Terminal verdict: `PROVED`, restricted to the exact finite trial geometry claims (A)-(C) in the submitted statement. The verification API verdict is `correct`. This native verifier result makes no canonical claim-state promotion or original-problem completion claim.

Run: `20260918T011751Z_40d51058596b`. `RH_MODE = AUDIT_RH`. The local model configuration is `gpt-6-astra` with `ultra` reasoning; both bounded mathematical reviewers inherited this configuration. Allowed history was the submitted statement and proof, local verifier instructions, and this run's newly generated audit artifacts. No author solver files or prior-run mathematical history were read.

**Theorem statement.** For the exact 65 supplied rational coefficients and the exact definitions of T, a, b, rho, Gamma and Psi, the real radial graph bounds the stated positive analytic geometric obstacle with connected exterior. Both displayed holomorphic radial meridian maps have a collision at distinct reciprocal parameters in 1/4 < |lambda| < 4, hence also in a/b < |lambda| < b/a. The modulus of the radial Laurent polynomial has maximum greater than 1 on |lambda| = 4. These facts refute the asserted injective continuation of this particular formula.

**Hypotheses.** N=64; the Legendre normalization is fixed by the displayed recurrence; all h_n are exactly the supplied decimal strings interpreted as rational numbers; pi and the positive square roots define the exact a and b. Geometry-only admissibility is the expressly stated meaning of sound-soft-admissible here. No physical zero-wall or solver-convergence premise is used.

**Dependencies.** The proof uses the Legendre recurrence and its integral bound; exact rational inequalities; the positive radial graph construction; polynomial factorization and reciprocity; the explicitly proved unit-circle logarithmic average; and finite Fourier orthogonality. The external-paper citation inventory is empty. The named classical identities were independently reconstructed in their stated contexts. The separate reviewers supplied additional checks, but agreement is not treated as proof evidence.

**Proof and computation.** The 19 sequential audit records and three reference records are preserved in `audit_memory/`. The unchanged appended `geometry_test.py` was executed with the appended snapshot already present. It exited successfully, and the resulting certificate equals the submitted `GEOMETRY_CERT.json` in every field. An independent computation used different arctangent truncations and a different square-root grid and verified all rational inequalities again. Exact polynomial coefficient calculations verified the Laplace expression against the Legendre recurrence through n=64 and the signed extreme Laurent coefficients and reciprocity.

The reproduced exact inequalities are S < 10^-22, |h_64| > 3*10^-30, |ell|*4^64 > 1, 0.7 < a < 0.71, and b/a > 9. For orientation only, S is approximately 2.243088783881057e-24 and |ell|*4^64 is approximately 90961440.57641502; the acceptance uses exact fractions, not these rounded displays.

The radial graph argument proves (A). For (B), F=lambda^64*rho((lambda+lambda^-1)/2) has degree 128 with identical nonzero leading and constant coefficients ell. Reciprocity and absence of unit-circle roots give exactly 64 outside roots. If all of them had modulus at least 4, their logarithmic mean contribution would force the unit-circle mean of log|F| to be positive, contradicting 0<rho<1 there. The resulting distinct reciprocal zeros make both Gamma and Psi collide. The radius-4 inequality follows from the extreme Fourier coefficient. These deductions establish the restricted consequence (C).

**Scope limitations.** This audit does not authenticate the historical extraction from the original nonlinear solver. That origin claim is noncarrying provenance: the complete supplied exact table itself defines the mathematical object. It does not certify any PDE residual, actual-source singularity, exact physical wall, alternative parametrization, outgoing infinite tail, earlier theorem, physical counterpair, or formalization. The original inverse-scattering problem remains unresolved.

**First unproved or false line.** None within (A)-(C). The single first open physical arrow explicitly outside this theorem is: finite projected equations -> both exact whole zero-wall equations with the omitted outgoing response and geometry controlled sufficiently for continuation toward t=1.

**Reproduction.** From the verification workspace run:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260918T011751Z_40d51058596b/reproduce_certificate.py'
```

Only the existing interpreter and its standard library are required. The submitted certificate script is Windows-specific and was reproduced in that authorized environment. Its full source, exact input, stdout, stderr and generated certificate are in `certificate_reproduction/`; `independent_checks.json` records the second computation. `CHECKSUMS.sha256` binds the frozen input and audit artifacts, excluding the live runner log and the checksum file itself.

**Completion.** The scoped verification conditions are satisfied when the validated `verification.json` is written and the audit artifacts are sealed. No canonical control files, Git branches, other workspaces, device configuration or Goal status are changed.
