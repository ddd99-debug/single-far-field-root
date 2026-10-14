# C135 cap countertest and actual mechanism selection

Author derivation, not independently accepted. Same T0 and cutoff as CHECKPOINT_001.

## Carrying question

The cap test settles only the proposed universal absence of atoms. Main work now concerns whether TWO independent compatible singular profiles can exist for one geometry, and whether a smooth correction for a (1,0) lift can belong to K_0.

## Complete cap test

Choose nonnegative smooth caps eta_(epsilon,d), total mass one, supported in geodesic distance epsilon from d, and reflect for -d. Put beta_epsilon=(eta_d+eta_-d)/2, alpha_epsilon=(delta_d+delta_-d)/2+1/(4pi)-beta_epsilon. These are even real distributions. Therefore f_epsilon=H alpha_epsilon is a real entire Helmholtz solution and is tempered. For |x|<=R and every multiindex beta of order n, the difference between the beta derivative of H eta_d and that of exp(ikd.x) is bounded by k^n(n+kR)epsilon (with the evident n=0 convention). This follows by adding the monomial difference and the exponential difference inside the integral. The reflected cap has the same bound. Consequently f_epsilon tends to j_0(k|x|) in every fixed compact C^m norm.

Let R_1=pi/k, R_2=2pi/k. The radial derivative at R_j is k(-1)^j/(j pi), nonzero. Choose disjoint closed radial annuli about these radii on which that derivative has constant sign, magnitude at least c>0, and the two endpoint values have opposite signs uniformly in direction. For sufficiently small FIXED epsilon>0, the C^1 estimate preserves derivative magnitude >=c/2 and the endpoint signs. Each radial ray has exactly one root in each annulus, by monotonicity and the intermediate value theorem. The implicit function theorem gives smooth radial graphs R_j^epsilon(omega). Their derivative bound is uniform, their full graphs are compact embedded spheres, and the annulus separation gives strict nesting. Define D_j by 0<=r<R_j^epsilon(omega). They are nonempty bounded path-connected smooth materials with connected complete walls and connected own exteriors. These are valid members of the allowed class; no claim that every allowed obstacle is star-shaped is made.

Let e=f_epsilon restricted to the complete shell. It is smooth, zero on both walls, nonzero (use a radius strictly between the annuli and compact convergence), hence belongs to H^1_0 and solves Helmholtz. Its two normals q,r are derivatives of the SAME f_epsilon. Green's identity on D_+ gives S_+r=f_epsilon in D_+, and S_+r=0 in G_+, since f_epsilon is zero on the complete outer wall. The corresponding inner identities hold too. Equivalently the actual sound-soft solutions for incident f_epsilon on both obstacles are f_epsilon itself, with scattered part zero, hence outgoing, complete far field zero, and actual normals q,r. This checks the full physical bridge for this CHANGED incident field.

The angular profile has two nonzero coefficients (1/2,1/2); subtracting a smooth function cannot remove either delta. Thus the universal claim 'every complete two-wall compatible angular distribution has no atoms' is false. This is NOT a counterexample to T_N, T_rank, or the charter: the incident field is not p. The family can in fact be chosen with f_epsilon of one sign in the shell; that observation is auxiliary and no new multiplicity theorem is claimed.

## Pharos applicability boundary

Read exact statements and bindings for ddd197d425ff2446 (including the proof-section correction) and 84ae5203b092dee7. The former constructs the source a psi_a and a positive separation delta_a^2, then computes a spatial regulator cost. The latter requires an actual rank-two interior zero arc and computes its curve projection d_C and coefficient b_phi. Neither statement proves arc existence, a nonzero d_C/b_phi, outer nonradiation, or an upper bound for angular G_L. Their two wall formulas are exact evaluations of one response, not two independent conditions. No accepted Pharos theorem is currently a premise of a new author result.

## Screened plans and first unpaid steps

P1: derive a skew/Hermitian wall pairing of two compatible fields, then use it to force the atom determinant to vanish. Paid: shell traces vanish and actual q/r are correlated. Unpaid: converting zero wall symplectic flux into an estimate on the *positive* critical angular Gram. Ordinary Green flux can cancel counterpropagating atomic contributions and smooth radiation terms; this must be tested explicitly, not deleted.

P2: work directly with a lift delta_d+h, analyze whether h can lie in K_0 using the outgoing source condition. Paid: the lift-independent coset criterion. Unpaid: an independent quantitative or sign restriction on the exact smooth correction. Merely defining the coset is no progress.

P3: use the two real phases and the actual nodal/current topology to constrain a pure plane total field. This plan avoids equating spatial epsilon with L. It must retain possible interior zeros and nontrivial shell topology. A real lift of phase, or absence of zeros, cannot be assumed for the original object.

No plan is closed. The next checkpoint must contain a new full derivation or a concrete failure of one of these mechanisms, beyond the cap/bridge/Gram calibration.
