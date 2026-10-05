# Actual mathematical repair and affected scope

Lead004 identified the beta error in the original author secant. Root017
acknowledged that root steering002's endpoint coefficient was also wrong.
These are author-side findings, not independent review or service verdicts.
All original files in this directory remain unchanged. The lead separately
reports a frozen original snapshot; this role did not modify or independently
audit that snapshot directory. Original/current bytes are included in this
directory's final checksum manifest.

The complete controlling replacement is SECANT_REPAIRED_007.md, followed by
the bounded integration INTEGRATION_009.md. RESULT_REPAIRED_001.md is the current
author result. Original RESULT.md, STATE_DELTA.json and DERIVATION.md remain
historical uncorrected snapshots and must not carry the secant claims.

| Original object or claim | Actual error / scope | Complete replacement |
|---|---|---|
| C005 T1 beta=eps/(eps+q), C006 downstream | This equals 1-t; beta(0)=eps, contradicting the printed normalization | repaired007 R1: beta_true=1/(eps+q), beta_true(0)=1 |
| C005 T3 raw residual and T12/T13 finite return | Wrong beta makes the printed RHS eps times raw R | R3,R6,R16; integration I3-I5 |
| C005 T4 beta z<eps/D | The actual normalized factor has beta z<1/D | R8, derived with its positive derivative |
| C005 T6 real source coefficient eps^2 U/D | Underestimated true auxiliary h coefficient | R9 uses eps U/D |
| C005 T7 finite physical input | Its beta-dependent h term used the wrong multiplier | R10, direct comparison of physical source coefficients |
| C005 T9-T11 complex source bounds | beta<=1 is not valid on the complex tube; beta-z and eps factors were wrong | R12-R14 with B_beta and B_z explicitly retained |
| C005 C=0 and C006 A1 | Pole/removable-zero distinction survives; beta, beta-z and input constants were wrong | R15: beta<=2, beta-z<=eps, full repaired bound |
| C006 A2 real derivative | beta' was given the t' scale; t'=-eps beta' | R11 with beta' bounded by D |
| C005 endpoint and root002 | Correct limit is eps U/D, not eps^2 U/D | repaired007 section7; U=0 and C=0 exceptions retained |
| C005/C006 phase, t derivatives, radicand locations | Independent of beta normalization and survive after direct recheck | R4,R5,R12,R15 |
| C005 coverage crossing, C006 A3 geometry guard | t(z), xi(z) unchanged; guard remains unproved | R17, OPEN-R, integration I1-I2 |
| Old graph quadratic matching | Anchor zero could hide erroneous finite scaling; second raw coefficient must use beta_true(0)=1 | R5-R7 and integration V2 in I3 |
| Physical restoration and constant flux | Cannot silently rescale only residual or only inputs; omitted line changes when using numerator | repaired007 section6, particularly R18 |
| C001-C004 affine and mixed-correction equations | Their beta was already (1-t)/(1-t0); no beta_old substitution used | Unchanged, with current result limitations retained |
| Original DERIVATION/RESULT/STATE_DELTA | Their adoption of C005/C006 is withdrawn; original zero state increment remains true | Current repaired result and current-result pointer |

No mathematical script was executed by author C, before or after this repair.
There is no author-C PASS output. B's repair-gate text reports its own earlier
Python failure and its limited intended scope; that report is not C's execution
evidence and was not used to verify this repair. The mathematical checks here
are the complete substitutions/proofs printed in repaired007/integration009.
No independent acceptance or verifier-service outcome is claimed.
