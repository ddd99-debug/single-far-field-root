# Independent verification result

Terminal verdict: PROVED

Verifier JSON verdict: `correct`

Scope: the exact auxiliary theorem **Entire-wave increments from an outgoing Helmholtz branch** supplied for run `20260908T132621Z_40d561c64ead`.

RH_MODE=AUDIT_RH. Allowed history: the user-supplied statement and proof, this isolated verification workspace, and public primary mathematical sources. The local model configuration is gpt-6-astra / ultra; the independent bounded reviewer used the same pair. No author history, other workspace, Device B, Git branch, canonical control state or Goal was changed.

## Statement and hypotheses

The supplied compact disk potential, with the unchanged kernel exp(ik|x-y|)/(4pi|x-y|), is analytic and outgoing off the closed disk. Its plus-to-minus continuation adds H; the specified meridian therefore gives the distinct orbit v_H+mH. For H=p_d at the unchanged real k>0 and real unit d, only m=0 is outgoing, and the initial total field returns as v_H+(m+1)p_d.

The assumptions are exactly k>0; nonzero entire complex-valued classical Helmholtz H on real R^3; real unit nu; a>0; real unit e perpendicular to nu; and 0<epsilon<a. The plane-wave case uses d in S^2. The supplied input is preserved in `prompt.md`.

## Dependencies and primary source

The source check first queried arXiv theorem search with the full referenced statement, then used built-in web search when the named source was not returned. Similar statements were not substituted for the cited result.

Theorem 2.20, equation (2.47), and its supporting Theorem 2.19 were verified in Chandler-Wilde, Graham, Langdon and Spence, Acta Numerica 21 (2012), 89-305, DOI 10.1017/S0962492912000037. The source was independently downloaded from the [University of Bath repository](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf). Theorem 2.20 permits the bounded Lipschitz half-ball, with connected exterior, and the stated H^1 and C^2 hypotheses. Equation (1.2), equations (2.19)-(2.20), and Section A.5 confirm the kernel, potentials and outward normal. Printed pages 116 and 289 were also visually inspected.

Standard constant-coefficient elliptic analyticity and the real-analytic identity principle complete the non-paper-specific dependencies. The proof uses no open-screen jump theorem, numerical certificate or formal proof.

## Sequential reconstruction

1. Positive distance from the closed disk permits differentiation under the integral on every disjoint compact x-set. Each kernel solves Helmholtz, and the resulting field is single-valued and real analytic.

2. With rho=|r theta-y|, the exact normal derivative is Phi(ik-rho^-1)((y-r theta) dot nu)/rho. Its leading multiplier is -ik(theta dot nu), establishing the stated far-field sign. The identities rho=r-theta dot y+O(r^-1) and partial_r rho=1+O(r^-2), uniformly for the compact disk, also justify the differentiated expansions and O(r^-2) Sommerfeld residual.

3. The upper half-ball has outward disk normal -nu. Thus the signed full-boundary integral is A_H-v_H, equal to -H inside and zero outside. A small ball centered at any interior disk point misses the hemisphere and has its upper and lower halves on the required sides. A_H is analytic throughout that ball, giving v_H^+=A_H+H and v_H^-=A_H.

4. A_H+H continues the upper germ into the lower side as v_H+H; A_H continues the lower germ into the upper side as v_H-H. These equalities hold on open sets, so they are germ continuations rather than merely boundary jumps.

5. The meridian has height epsilon sin t. Its endpoints have radius a+epsilon and its only interior cut crossing is at t=pi, with radius a-epsilon. It avoids C and adds H once. Repetition and reversal give every integer increment. Equality of two such germs would make nonzero H vanish on an open ball, a contradiction.

6. At theta=-d, the plane-wave residual after multiplication by r is -2ikmr exp(-ikr)+O(r^-1). Its modulus diverges for m!=0. Linearity then gives the claimed total-field coefficients.

7. The final theorem uses exactly these lemmas and retains all scope exclusions. The hypothesis audit found no omitted necessary use. Detailed small deductions are recorded in `audit_records/statement_checks.jsonl`.

## Findings and scope limitations

Critical errors: none. Gaps: none. First unsupported or false line within the auxiliary proof: none.

The disk construction supplies neither a complete smooth Dirichlet obstacle boundary nor the original physical normalization on its nonzero-integer branches. It establishes no physical equal-data pair and no original global uniqueness result. The first unproved extension beyond this task is:

compact-screen branch construction -> a pair satisfying the complete admissible smooth-obstacle Dirichlet boundaries and the original coefficient-one incidence plus outgoing conditions.

This extension is outside the accepted auxiliary theorem and was not promoted.

## Reproducibility and completion

Read the supplied proof in order, reproduce the signed Green identity on the upper half-ball, differentiate the compact kernel expansions, and follow the single crossing of the exact meridian. Compare the source theorem and conventions at the locations above. Numerical experiments are unnecessary.

`verification.json` was validated and written with the required verification tools. The memory channels are snapshotted under `audit_records/`; source PDF, extracted text and inspected page images are under `sources/`. The failed author-site download is preserved as an HTML response. The mutable runtime transcript `log.md` is excluded from checksums. `CHECKSUMS.sha256` covers the frozen input and completed output artifacts. No computation or Lean certificate is claimed.
