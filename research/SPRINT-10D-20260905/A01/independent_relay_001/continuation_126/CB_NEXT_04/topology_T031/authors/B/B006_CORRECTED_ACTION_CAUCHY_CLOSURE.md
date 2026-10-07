# B006 — independent squared-normal to actual-Cauchy reconstruction for M003

AUTHOR_RESEARCH, not a final review. Full object read: lead/M003_ACTUAL_INNER_SOURCE_WORK.md, SHA256 195b3b03442424a73045123f1ce7d6ceb0903ed00b40968717b922f0805c2b5d, lines1–24. A003/A004 were read FULL. This now supersedes the B005 expansion as B's active assignment; B005 remains a bounded author countertest.

## Exact hypotheses

Fix the coefficient-one p, k>0 and d. Take the SAME strict nested lawful subclass of J031, closure(D1) strictly inside D2 with positive separation, each material/entire boundary/own exterior connected and C-infinity. Put Omega=D2 minus closure(D1). Let U_j be the ACTUAL fixed-p fields on their own exteriors, q_j=partial_nu_j U_j. Keep the complete outer DtN equation with g=(partial_r-Lambda_out)p. Let v be a smooth complex Helmholtz field on closure(Omega), zero on BOTH complete walls. No eigenvalue simplicity, nonresonance, finite-mode ansatz, phase lift or nonzero-normal assumption is made.

Suppose both complex components of M003 are stationary under independent arbitrary smooth REAL wall velocities. Its checked source equations are

    b^2=q1^2 on Gamma1,     a^2=q2^2 on Gamma2,
    b=partial_nu1 v,        a=partial_nu2 v.

The sources q_j are already actual by the two complete original-p exterior problems, equivalently their entire internal-p layer identities. The auxiliary b,a are not prescribed loads.

## 1. The entire outer boundary really supplies shell connectivity

For x in Omega, connectedness of G1 gives a path in G1 from x to a point outside D2. Its first passage through Gamma2 joins x, while still inside Omega, to the inner tubular collar of Gamma2. This collar has uniform positive width by smooth compactness and strict separation from D1. It is connected because the ENTIRE Gamma2 is connected. Thus every x belongs to the same component of Omega. No assumptions about a finite intersection-cell decomposition or hidden-fluid components are used. The common fluid for this strictly nested object is G2; general nonnested J031 is not reduced to it.

## 2. A single inner patch determines the full shell field

The actual q1 cannot be identically zero on an open wall patch: zero value and zero normal would give a zero Helmholtz extension across that patch, hence U1=0 in connected G1, contrary to p+O(1/r). Hence there is a point q1!=0 and a connected small patch on which q1 remains nonzero.

On that patch, b^2=q1^2 makes the continuous quotient b/q1 take its values in {+1,-1}; it has one fixed value epsilon. The difference v-epsilon U1 is meaningful on the TRUE shell Omega, which is part of G1. It has zero value and zero normal on the inner patch. Zero extension through that small patch has no value or normal jump source, so local elliptic regularity and continuation give zero on an open shell set. Interior continuation through connected Omega yields

    v=epsilon U1 throughout Omega.                         (6.1)

This is not physical continuation of U2 through D2. It uses the inner obstacle's field only in its own fluid. No division at any q1 zero elsewhere occurred. Equation(6.1) consequently supplies the normal equality b=epsilon q1 on the ENTIRE inner wall, including all zeros.

## 3. The full outer matching follows, with the same sign

Because v=0 on all of Gamma2, equation(6.1) gives U1=0 there. U1 restricted to G2 is a complete fixed-p sound-soft solution for D2 with outgoing scattered part. Exterior Dirichlet uniqueness gives U1=U2 on all of G2, and all complex far-field modes agree.

Gamma2 lies strictly within the TRUE G1, so U1 is smooth across it. Taking the same oriented normal gives a=epsilon q2 on the entire outer wall. In particular the outer squared equality follows from the inner squared equality, shell PDE and both full zero walls. The two wall signs are NOT independent, and cannot jump across critical normal zeros.

The complete physical shell to glue to U2 is epsilon v. The auxiliary choices v and -v encode the same matched pair. The coefficient-one original p does not remove this auxiliary sign degeneracy because the action is even in v. There is no physical freedom to flip just one q_j while keeping p fixed.

## 4. Converse and selection consequence

An actual strict nested same-data pair has U1=U2 on G2. Its restriction U1|Omega is a smooth nonzero complete Dirichlet shell field, and v=+U1|Omega or -U1|Omega satisfies both squared equations and all field equations. Substitution in the full shape formula gives zero variation.

For any FIXED lawful nested geometries, the set of resonant shell fields satisfying the full squared-source equations is therefore either empty or precisely {+U1|Omega,-U1|Omega}. This holds even if the full Dirichlet eigenspace at k^2 has arbitrarily high multiplicity; no mode is discarded. It is an actual-source identification, not an existence or generic-transversality argument.

## 5. Exact remaining arrow and dependency scope

The squared-normal-to-Cauchy implication has no remaining sign/zero gap in this smooth separated nested object. What is not supplied is existence OR a new incompatibility of a lawful geometry at which that two-point selection is nonempty. M003 is equivalent here to the original physical return, not evidence for such a return.

Dependencies: complete current actual-source setup; the explicitly checked M003 variation; elementary smooth-boundary Cauchy uniqueness and full outgoing exterior uniqueness. The C033 original was read FULL for a subsequently suspended B005 extension, but is NOT needed by this proof. C084/C088/C097 originals and old verdicts are not premises. No norm/source positivity or finite-dimensional counting is used to assert incompatibility.

Reproduce by choosing one nonzero q1 patch, extending the zero Cauchy difference, then applying full exterior uniqueness on G2. Correctness: author reconstruction only. Targeted novelty: interface identification, no claim of a new CB mechanism. State/range: NONE. CB/SC terminal result: unresolved.
