# Operator X derivation: short-arc observability and a precise source consumer

STATUS: UNVERIFIED_OPERATOR_DERIVATION; not a native fact; not a claimed new two-wall bridge. The native main's model request failed at authentication, so this file is not attributed to it. These checks refine an actual local-relation target, not a replacement of general X by a symmetric class.

## 1. Why finite cyclic frequencies do not supply C076's propagation mechanism
Fix an integer q>=1 and a connected angular interval I whose length is strictly less than 2pi/q. Put H_q={f in L2(S1): Fourier support subset q Z}. Choose a nonzero smooth function b on the quotient circle R/(2pi/q)Z supported in a small interval disjoint from the projection of closure(I), and lift it periodically to S1. Normalize ||b||_L2(S1)=1. Then b belongs to H_q and restricts to zero on I. Hence restriction H_q -> L2(I) is not injective and cannot have a bound ||f||_S1 <= C ||f||_I.

In fact the range is ALL of L2(I): represent I inside one period cell, extend arbitrary L2(I) data by zero on the rest of that cell, and lift periodically. Thus the condition “the observed arc lies in the restricted H_q space” has no content at all. The range happens to be closed in this short-arc model; closedness alone is plainly insufficient.

The failure persists as absence of a uniform lower bound even when each test function is real analytic: let b_N be its finite Fourier sums on q Z. Parseval gives b_N -> b in L2(S1), so ||b_N||_S1 ->1 while ||b_N||_I ->0. All b_N are trigonometric polynomials and therefore analytic. This is an auxiliary functional-analytic test, not a physical counterpair or a claim that C075's full general recurrence equals q Z.

C076 instead obtains increasing tail gaps, a lower restriction bound including the finite head, analytic reconstruction of a global representative, and then safe-fluid-box continuation. Its full proof does NOT license replacing those properties by “rational angle” alone. A genuine generalized X space must identify which additional coefficient/recurrence constraints eliminate the kernel or supply another nontrivial continuous annihilator. Formal all-order recursion without convergence, or merely making the local class analytic, does not provide that estimate.

## 2. A concrete constant-coefficient relation consumer, preserving the original full field
Suppose D is a nonempty bounded smooth original obstacle with connected true exterior G. Let U=p_d+s be its actual full sound-soft field, at the original fixed k,d and coefficient one. Let Q be a polynomial in three variables such that Q restricted to {ik theta:theta in S2} is NOT identically zero. If a nonempty actual open fluid box B subset G obeys
Q(partial_x) U=0 on B,
then no such physical field can exist.

Derivation:
(i) Constant coefficients commute with Delta+k^2. Q(partial)U is analytic on the ACTUAL connected G and vanishes on B, hence vanishes on G by analytic continuation through overlapping real fluid boxes. No wall/material crossing is used.
(ii) Outside a sphere enclosing the whole obstacle, the complete outgoing expansion and its finitely many Cartesian derivatives give
Q(partial)s(r theta)=exp(ikr)/(4pi r) Q(ik theta) F(theta)+O(r^-2).
Meanwhile Q(partial)p_d=Q(ikd) exp(ikd.x). Their sum can be zero only if Q(ikd)=0, since the outgoing term is O(1/r) uniformly and the incident exponential has modulus1.
(iii) Then Q(partial)s=0. Its far field satisfies Q(ik theta)F(theta)=0. The polynomial factor is nonzero on a nonempty open subset of the sphere, forcing F=0 there. The full far field F is real analytic by its original compact boundary representation, so F=0 on S2. Rellich then gives s=0 on the true connected G.
(iv) U=p_d cannot vanish on any nonempty original wall because p_d has no real zeros. Contradiction.

All full outgoing coefficients and the complete original wall are retained. No additional illumination or frequency is supplied. This is a source-end CONSUMER: a genuine two-wall producer for a nontrivial constant-coefficient relation would suffice. It is likely standard and may already be implied by old physical-source results. Do NOT submit it merely to inflate the fact graph before checking a real mathematical use and overlap.

## 3. What this does and does not give for general X
The local rational-angle jet equations have geometry-dependent coefficients and free resonant degrees. They currently do NOT yield the displayed constant-coefficient operator relation on an open fluid set. The relation cannot be inferred from boundary jets by assuming formal convergence or continuation through solid. The theorem above would be useless if Q vanished identically on ik S2 (e.g. Q=|z|^2+k^2); it then just restates Helmholtz.

The next exact producer question is: do the complete two-wall recursions yield a nontrivial differential ideal stable under true-fluid analytic continuation, with either a finite continuous annihilator or an injective controlled restriction map, whose leading symbol does not merely vanish on the Helmholtz characteristic sphere? If not, identify the first free resonant coefficient that destroys that implication. This is more precise than demanding “local jets propagate”; it is not a claim that such an ideal exists.

General X, N, CB and SC remain OPEN. No native fact has been submitted or accepted from this note.
