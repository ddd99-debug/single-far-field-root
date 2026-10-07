# Concrete ka=1 ball-field rigidity: normalized candidate

Author-side proof candidate, 2026-09-09. No independent native verifier or Lean run has been performed for this follow-up.

Fix the given k>0 and d in S^2. Let c be any center and a=1/k, and let B=B_a(c). The incident field is exactly p(x)=exp(ik x dot d), with coefficient one. Define the continued ball total field on R^3\{c} by

    U(x)=p(x)+s(x),
    s(x)=exp(ik c dot d) sum_{l>=0} b_l h_l^(1)(kr) P_l(t),
    b_l=-(2l+1)i^l j_l(1)/h_l^(1)(1),
    r=|x-c|,  t=d dot (x-c)/r.

This is the SAME all-positive-radius continuation used in the frozen cap package. It is distinct from the cutoff field inside the cutoff annulus. It is analytic and solves Helmholtz on the punctured space; s is outgoing; U=0 on partial B.

Candidate conclusions proved in PROOF.md:

1. **Global amplitude bound:** |s(x)|<19/20 whenever k|x-c|>=2. Consequently every point of the punctured zero set of U lies in B_{2/k}(c).
2. **All complete smooth zero boundaries of this continued field:** if Omega is a nonempty bounded open set with C^infinity boundary, c is not on partial Omega, and U=0 on all of partial Omega, then Omega=B. No sphere, convexity, nesting, connectedness, symmetry, or eigenvalue-multiplicity condition is placed on Omega. In particular there is no complete bounded smooth zero domain avoiding c, and no different complete zero boundary enclosing c.
3. **Physical arbitrary-competitor uniqueness for this concrete ball:** if D is any admissible obstacle from ORIGINAL_PROBLEM.md, with no size assumption, and its full complex far field under the same p equals that of B, then D=B. The proof includes the case c in partial D. Equal-data continuation and the global amplitude bound first force D inside B_{2/k}(c); direct zero-extension energy arguments then exclude the discrepancy. No regularity of a set-theoretic mismatch boundary is assumed.

For the earlier cap, choose c=(H-1/(2k))d. Its retracted smooth source cannot be replaced by a different admissible sound-soft obstacle below H under this same plane incidence: any such replacement would have the ball's far field and conclusion 3 would force it to be the original ball, which extends above H.

For that same retracted source, there is also no complete bounded smooth zero domain wholly above H: above H the cutoff field equals U, and such a domain cannot contain c. The cap survives, but it cannot close into any smooth bounded zero boundary entirely in the upper half-space.

This settles the concrete missing physical bridge negatively for the constructed ka=1 ball field. It does NOT prove uniqueness for arbitrary original obstacles, does NOT settle the general compact-source CLOSED question, and does NOT claim that the entire punctured zero set consists only of the sphere. Remaining point, curve, or incomplete-sheet zeros are not classified.
