# Exact current Bernstein endpoint contact screen

Status: AUDIT_FINDING_ONLY / independent nonauthor screen; new derivation and exact arithmetic have NOT received an independent-verifier verdict. No original terminal theorem is claimed.

Fix the original k>0, d in S², coefficient-one plane exp(ik x·d), and an orientation-preserving orthogonal R with Re3=d. Define the normalized obstacles exactly as the pair D±² in phase_074/SUBMITTED_STATEMENT_REQ2.md, using y=kRᵀx, centers ±2e3, and the exact rational degree-eight Bernstein coefficients beta±² printed there. The physical obstacles are k⁻¹ R D±².

**Claim of this screen.** These two exact obstacles cannot have identical full complex far fields for that fixed unit plane. This follows from the existing complete C033 exposed-contact theorem and a newly established exact geometric obstruction: the boundaries have an exposed transverse circle whose outward-normal angle θ has θ/π irrational.

This is only a screen of the exact second endpoint. It neither excludes the broad permitted family F nor establishes a neighborhood exclusion for nonzonal perturbations or arbitrary real controls. It does not prove original-class uniqueness, construct a counterpair, or change the original UNRESOLVED status. C080 already separately certifies a nonzero residual at this pair; the present claim identifies a geometric reason that exact equality is impossible.

The complete proof and executable arithmetic are in PROOF.md and contact_screen.py. Exact interval returns are in contact_screen.json and RUN_OUTPUT.txt. No float is used in a decision, and no angle is declared irrational merely because of its decimal display.
