# R1 addendum — submission03_TP_repaired

Review evidence status: **CORRECT** for the repaired complete scoped T/P/G/F theorem. The precision corrections are satisfactory. This is an incremental check by the same R1, not a new reviewer or an actual verifier-service result.

Terminal verdict: **CHECKPOINT**. CB = **UNRESOLVED**. SC = **UNRESOLVED**.

## Exact bindings

I independently hashed the three immutable files under results/c018_topology/T001/evidence/submission03_TP_repaired and retained byte copies under reviews/R1/addendum03/frozen.

| File | SHA256 | Bytes |
|---|---|---:|
| STATEMENT.md | e6e22f3a570cfc983cb152254141d750e07fba5ae60b0130f9f996ea2735e2ea | 3371 |
| PROOF.md | b79891465333682491bf56095e0af4477662ca0910bdcb6339e94e0da28fb319 | 42485 |
| BINDING.json | ef1f39d85e0324584c59d1927c1c6bd467a46420f9a0d4e5291abb5c018161c5 | 1042 |

The computed statement/proof hashes and lengths match the new BINDING.json. Its prior_proof_sha256 matches the actual R1 copy of submission01:

    d9a1ea3c3e4dd1cff95aa9085fda5205d2c9b29405167793c9505fd17c0c199a

The original R1 REPORT.md is unchanged:

    bee7a05f81c58359e1c3bb86a4404941453e19127055c4d7b8919ba5bbed6f89

The new directory name does not narrow the review to T/P: the statement still contains the complete T/P/G/F theorem.

## Exhaustive change check and unchanged proof

The local comparison found two changed statement paragraphs and nine proof hunks. The latter consist of the submission title, six body-level change hunks (the energy correction occupies two), and the two corresponding paragraphs of the reproduced final statement. There are no additional changed proof passages.

The script compared complete line strings with their original line endings, recorded every old/new hunk and every unchanged run, and reconstructed both complete documents exactly from those runs and hunks. Both reconstruction checks passed for each file. The new final theorem statement agrees with the new standalone STATEMENT.md after removing trailing whitespace at the end of each entire statement.

In particular, Component 1—from its heading through the separator immediately preceding Component 2—is byte-identical, 18,025 bytes, with SHA256 on both sides:

    00d0b3acd5ea18307757f931e218693e84ff6ac599dfb5d935a68d27763548ca

Thus the already reviewed topology, all-mode Rellich step, global transition chart, selected tangent-ball density estimate on physical normal segments, boundary regularity, full-flat-jet induction, harmonic lift, weak reflection, exact GL86 application and proof of T are unchanged.

The exhaustive remaining diff confirms that the interior resonance relations, all kernels and annihilator conditions, actual exterior plane-wave forcing, outgoing operator and flux normalization, full edge-energy gluing argument, equivalence with actual same-data fields, and the P emptiness argument are unchanged except for the explicit energy class and squared-norm wording. The geometry formulas, positive-radius attachments, proper-nesting witness and comparison-region locality are unchanged. The final proof paragraph is unchanged.

This preserves the binding to the *full* original R1 mathematical reconstruction; it does not replace it with a weaker collar claim or rely on any intervening review.

## Mathematical assessment of each correction

Line references below are to the new frozen PROOF.md.

| Correction | Location | Independent assessment |
|---|---|---|
| Squared quotient norm | 212–214 | Correct. The displayed sum is quadratic under v↦cv and is equivalent to ||v||_X². The trace space and its edge integrability condition are unchanged. |
| Explicit boundary-collar H¹ class | 242–246; final statement 346; standalone statement 7 | Correct. Together with interior H¹_loc(E), finite H¹ energy on bounded boundary collars supplies the energy traces, weak conormal and local H¹ gluing used in the proof. This makes the energy convention underlying the original R1 assessment explicit, without admitting edge-singular non-energy solutions or altering the physical scattering problem. |
| Delete global individual-material locality | 308–312 | Correct. The new text expressly limits the locality claim to D2\cl(D1). The identical remote cylinder/body cancels in that difference; no individual material is claimed confined near K. The comparison-region assertion is unchanged and was checked in the original report. |
| Reference-shell resonance only | 295 | Correct. For a=1/k and b=(1+2π)/k, φ(r)=sin(k(r-a))/r is a nonzero smooth radial function on a<r<b, satisfies -Δφ=k²φ, and vanishes at both endpoints. This proves the stated reference-shell eigenmode. The new text makes no resonance claim for the modified positive-ε domain. T/P/F do not need such a claim. |
| CB at every genus, SC iff m=0 | final statement 352; standalone statement 13 | Correct. The established genus-m handlebody has connected material/boundary/exterior for all m, while π1=F_m is trivial precisely for m=0. The ambiguity is removed; no topology hypothesis is changed. |
| Collar–Mayer–Vietoris complement argument; replace unused spectral phrase | 328 | Correct. Connected material with connected boundary has connected exterior by the unchanged MV proof. This does not require its complement to be a standard handlebody. The replacement refers to the already proved complete port obstruction, which applies to this remote completion by the unchanged finite-family hypotheses and the original R1 reconstruction. |

The title change is descriptive only. The P and G corrections occur consistently in both standalone and reproduced statements.

No first unsupported carrying implication is introduced by these changes. The original primary-source checks and the unchanged independent derivation in REPORT.md remain the basis for the core proof. I did not redo that source audit, and I read no other review or verifier output.

## Scope, evidence and reproduction

The review is still limited to the nested/shared-open-wall obstruction and its exact physical port application. The first open target arrow remains:

> Scoped nested/shared-wall rigidity and complete port obstruction -> resolution of unrestricted original CB or SC.

The original report is not edited or superseded as a historical assessment of submission01. This addendum records that its specific wording concerns are repaired in the newly bound version and carries its scoped correctness assessment to those exact new bytes.

Reproduce the comparison from the workspace with:

    node results/c018_topology/T001/reviews/R1/addendum03/compare.mjs

The script reads only the specified old R1 freeze, original R1 report and new statement/proof/binding; it writes only under R1/addendum03. COMPARISON.json preserves all changed text, unchanged-run hashes and reconstruction checks. comparison_tool_response.json preserves the successful tool response. No tool error occurred in this incremental check. REQUEST.json and any fresh verification request/response were not read or audited.

No model, subagent, verifier, Lean, public search, Git/GitHub, Goal or canonical-state operation was performed. This remains the same R1 AUDIT_RH context with the original instructed gpt-6-astra / ultra pair; there is no new role or backend-identity attestation. Native verification_reports receives a role-R1 addendum entry only. The separate fresh check being launched by the lead is not a premise or an outcome claimed here.
