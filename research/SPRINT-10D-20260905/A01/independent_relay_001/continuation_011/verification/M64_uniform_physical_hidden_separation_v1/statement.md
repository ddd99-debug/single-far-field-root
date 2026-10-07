# Uniform physical separation from the visible exterior

Fix k>0 and a real unit d, with the original coefficient-one incident p(x)=exp(ik d·x). Let D_1,D_2 be bounded open C-infinity one-sided sound-soft obstacles in R^3 with connected individual exteriors G_i=R^3\closure(D_i). Let U_i=p+u_i^s be their physical total fields, with zero Dirichlet traces on their complete boundaries and outgoing scattered parts. Suppose their full complex far fields at this same k,d agree.

Let G_infinity denote the unbounded component of G_1 intersection G_2 and H_all=(G_1 intersection G_2)\G_infinity. If H_all is nonempty, there exists eta_0>0, depending on the pair, such that

    dist(H_all,G_infinity)>=eta_0.

Equivalently, an entire neighborhood of the compact boundary of G_infinity contains no hidden common-exterior component. The assertion is uniform over all hidden components of this one pair, without assuming that their number is finite.

The proof consists of an elementary local-connectivity and compactness deduction and the complete retained visible-contact proof excluding opposite-normal visible tangencies, both supplied in PROOF.md. The latter is also supplied byte exactly as dependencies/M61_VISIBLE_CONTACT_PROOF.md. No verifier verdict is a premise.

This result does not classify hidden contacts, assert equality of fields on hidden components, bound their number, supply a uniform eta_0 over a family of pairs, or prove original obstacle uniqueness. All original quantifiers remain unchanged.
