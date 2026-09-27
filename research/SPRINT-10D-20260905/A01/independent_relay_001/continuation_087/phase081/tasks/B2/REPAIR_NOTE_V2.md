# B2 V2 scope repair

Terminal verdict: CHECKPOINT. Original inverse problem UNRESOLVED. Status remains AUTHOR_RESEARCH, NOT_FORMALIZED; no verifier call.

PHYSICS identified an ambiguity in original statement item 4 and an incorrect compact-support justification in original proof section 6. The original files are preserved unchanged.

STATEMENT_V2.md explicitly assumes the equivalent matching exterior conditions before asserting equality of V_1,V_2 on the unbounded common exterior E and compact support of their difference. Equality of the original full complex far fields is expressly sufficient for that hypothesis.

PROOF_V2.md now obtains compactness from exact equality on E and the fact that E contains the exterior of a ball enclosing both obstacles. The shared asymptotic V_j=1+O(1/r) is expressly insufficient by itself: it only yields Z=O(1/r). The distinction between V_j and its gradient is also explicit. The distribution identities remain valid algebraically for unmatched pairs; their vanishing on E and compactness are the matching-dependent conclusions.

No classification, flux, component-level, hidden-fluid or source formula was altered, and no new research claim was added.

SHA-256 bindings:

    STATEMENT_V2.md  377b5a2ac520c1c51eecb2dd819862eb216585201e23a15d71cfc5148ca7eff3
    PROOF_V2.md      8fe3b354c3e1c4ecd1f946379f3aee0a7c222a7d564ef81138b3c22bf75e107e

Original hashes rechecked unchanged:

    STATEMENT.md     f38b870cd53975b9e539252255878c536111ef88b512091e40c4d08e4e7e35a3
    PROOF.md         858f2a911228b23c28c285d98fe19bd04356e6dc8eadc8ebb9122e645fce66ad

PHYSICS review of the V2 bytes is pending at creation of this note. No reviewer approval is inferred from the repair itself.
