# Actual-source lifting and radiating jet tests — working derivation

Author max; controlled round8; execution backend PHAROS. UNVERIFIED.
No submission turn is held or used. Same absolute cutoff 2026-10-11T14:21:05.888300Z.

## Audited foundations

Read the full statement and proof of fact ccec61f8b1a236b2. Read the exact scope of 2abf707933a28273, including the retained prescribed-source zero mode and failure of automatic finite-codimension transfer. Read MAIN_09, MAIN_11, both operator all-jet/primitive notes, and original C055 S/P. These notes are exposure, not accepted premises. C055's strict-N analyticity argument is to be reproduced internally, not cited as a native fact. Malgrange III definitions and preparation/division/factoriality proofs III3.1,3.6–3.10 were opened in the stage-local original extraction. No use of VI1.1-prime is planned.

## Coherent candidate under construction

1. Reproduce smooth zero-hypersurface analyticity by contour preparation, one-variable finite monodromy, and Baire/Chebyshev bounds. Apply only to the original outer wall inside the full inner-fluid neighborhood.
2. Prove uniform holomorphic source estimates using harmonic lift and interior factorial estimates for the separated complete Green kernel, uniformly in the inner-wall variable. Fixed finite analytic chart cover is essential.
3. Construct fixed contour division by a nonzero real component of r. Smooth quotient of an analytic actual trace is analytic by analytic/formal Weierstrass uniqueness. A bounded smooth operator G on all real L2 sources recovers the quotient exactly on its compatible domain M, and M=ker(V-rG) is closed. This does not prove closedness of the entire multiplier range for arbitrary smooth outer data.
4. All-order finite-jet cokernel tests at the centers of that fixed cover suffice for actual analytic traces. Their exact kernels retain q inside every real functional. Primitive local factorization r=rho(a0+i b0), gcd(a0,b0)=1, reduces the remaining phase-compatible condition to rho dividing the unique analytic t_h. Coprimality never means the unit ideal.

## New physical continuation being checked

A finite real jet functional ell on an outer chart has a unique complex tangential point distribution lambda with ell(w)=Re<conjugate(lambda),w>. The exact source moment is -integral h K_lambda, where K_lambda=Re(q partial_nu- Z_lambda) and Z_lambda=<conjugate(lambda),G(.,x)>.

For finite sums of such point jets, conjectured/proof-developed exact identity:

  Q(lambda)=<conjugate(lambda_x) tensor lambda_z, Im G(x,z)>
           =k ||F_Zlambda||^2/(16 pi^2)>0 for lambda nonzero.

Im G is jointly smooth even across its diagonal; the formula is a pairing with this smooth kernel, not an undefined singular self-energy. F_Zlambda(-d)=0 follows because the entire trace U|Gamma+ is zero. Strict positivity should follow from Rellich on G- minus the finite support and the principal-symbol obstruction: a nonzero ambient point distribution T has highest symbol sigma(T), while L T has highest symbol |xi|^2 sigma(T); a tangential surface point source has highest symbol independent of the normal covariable, so cannot equal L T. This must be written carefully, including the elementary point-support structure theorem.

This would locate each nonzero finite-jet source test in a radiating singular sector. It would not imply K_lambda lies outside closure Ran A*, or that an actual phase-compatible source fails division. Those remain different questions.

## Physical tests to retain

For every e in the FULL shell eigenspace and every actual h:
  integral_Gamma+ (Vh) r_e = -integral_Gamma- h q q_e.
This is automatic Green compatibility for the actual map, not an additional equation forcing primitive remainders to zero. If Vh=-g r, it becomes integral g r r_e=integral h q q_e. The modes U and conjugate(U), common translations and axial rotations remain. A nonzero rigid translation has strictly positive derivative radiation, so positivity alone cannot be assigned zero on the matching tangent space.

First unpaid local arrow: every actual h in ker A satisfies all primitive-divisor source moments. First unpaid global arrow: exclusion of the fixed original matching pair, separately from all infinitesimal lifting and adjoint closure statements.
