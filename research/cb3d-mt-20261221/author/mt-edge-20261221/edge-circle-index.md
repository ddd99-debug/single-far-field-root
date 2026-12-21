# Whole-circle missing mean: original author guide

Scope: the actual single-plane circular-seam construction of the current true-mirror stage. All notes here are original author arguments. No independent review, submission, or publication was made by this author. Previously frozen files are unchanged.

## Required chain

1. **edge-circle-resonance.md**, (C1)–(C10), supplies the scalar meridian recurrence. It uses (AR3a),(AR4) in **../mt-20261221/airy-collar.md** and (B1) in **arc-design.md**. The initial missing mean at degree 26 is automatic. At every subsequent block, the free imaginary mean pressure coefficient of field degree $j\equiv2\bmod4$, $j>2$, affects the resonant mean four degrees later, with the intermediate three rows held fixed. Formula (C7) includes the cubic wall coefficient $h_3=\lambda_0/24$ of the actual analytic comparison. Its nonzero spectral factor is $\Lambda=-9/(8b^4)-\lambda_0^2/4$. This supports the 104 initial scalar directions of **circle-start.md**.
2. **edge-circle-signal.md**, (D1)–(D10), controls a block $r+1,\ldots,r+4$ after $r\ge128$ is already imposed, $4\mid r$. Two transverse profiles multiplied by cosine and sine give four independent mean normal coefficients through the skew logarithmic pairing (D5). The proof handles arbitrary fixed finite linear restrictions on each of the two functions. A second displacement with modes $0,\pm2$ cancels the projected effects through the needed orders, including the already active degree $r$. These cancellations are exact in the unscaled selected rows for every sufficiently small **positive** width.
3. Read those assertions with **../mt-spectrum-20261221/sp16-first.md** (P1)–(P12) and **sp16-second.md** (P13)–(P26). In particular the rank proof in **signal** §2 applies to the restrictions at (P6),(P11), and (P21)–(P23) of **sp16-second** give the estimates in **signal** §4. Use **../mt-20261221/circle-return.md** (CS2)–(CS10) to put this term in the actual constrained trial. The local operator must be compensated at first order on the variable trial, not just at the fixed central solution. The material passage, simultaneous solution of the old rows, and smooth limit are in the parent chapters. The narrow shape alone is not small in the highest current norm.

## Additional checks

* **edge-circle-phase.md** computes the missing functional in the leading linear model when the assigned pressure slope has arbitrary nonzero magnitude and a variable phase speed. The resulting first-order scalar transport on the closed circle still has a cokernel. This diagnostic is separate from the quadratic argument.
* **edge-circle-cost.md** proves the exponential profile cost (P28) for the indicated support and moment choices. Its optional physical test (P29) uses the width freedom of the same induction. For any prescribed sequence of finite one-point Taylor remainder constants at selected increasing orders, one can require violations at **every** seam point on one final physical limit. This demonstrates how strongly smooth summability can fail to control the critical rate. No such loss is proved for all possible constructions.

The construction enforces full complex mirror symmetry of the jets along the entire seam. It leaves the unconstrained symmetric coefficients free. It does not set all true jets equal to one angular mode, does not imply identity on a visible open patch, and retains the strict distant mismatch. The unrestricted three-dimensional question remains **INCOMPLETE — OPEN**.

## SHA-256

~~~text
03c76047e46d6f774a16e6c14904e3b7c25663b9890d32dda054ef80df158024  edge-circle-cost.md
1988519e812ec6d90a57ddcd8daf78c65b4c05c7ccd3bfe1d9b6708d4dff10fa  edge-circle-phase.md
8dbdb35dc0fd3112e2d7162e9922831d29caca01a7c672d56c215d42b8605f0c  edge-circle-resonance.md
9d9cb9f7b1593fe43648c86db6dfcbd6464c40069df7fcdf5917fa06162181dd  edge-circle-signal.md
~~~
