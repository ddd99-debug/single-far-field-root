# Evaluated A05 tests and their exact failure mechanism

PHAROS. AUTHOR_UNVERIFIED. No general impossibility claim.

1. Full-source incident-preserving Poisson comparison.
   The tested strengthening was an independent
   |B_epsilon^(c_*/epsilon)|<=C epsilon^(n+m+2) bound.
   The complete Green calculation gives C_t=C_t^loc-V_t.
   V_t includes every smoothed relative-field piece, and is cancelled
   exactly by the full commutator. The remaining explicit cross-wall
   source integral has ell_AB epsilon^(n+m+2)log(1/epsilon), with
   all finite kernel corrections bounded. The original plane and wall
   traces cancel as equal products; they do not imply a zero trace.
   This implementation is dependent. The desired physical bound has
   not been refuted, and no physical pair with nonzero ell_AB is claimed.

2. Distinct radial Euler Green test on the original two phases.
   The test retains Lcal(E_rP)=-sum(a+2)Q_aP and both moving-wall
   fluxes. Its entire degree-2j+8 coefficient is Xi_j=-8G(j).
   Direct source extraction gives wall -8H9+12jH8 and cap
   -12(j+4)H8, hence -8(H9+6H8). The alleged extra condition is
   the complete existing transport row, with actual old constants
   and all their descendants included. There is no additional row
   for R_nm+p_nm or the eighth/ninth source from this test.

3. Unaccepted whole-pole simplification.
   No assumption Delta_j=0 is made. The simultaneous source rows
   include the explicit finite-prescription Delta_n,Delta_m terms
   in Proof (11.6). Suppressing those terms would use the old A07
   whole collapse as an unaccepted premise. Even conditional on that
   collapse, Xi_j=-8G(j) remains dependent and leaves the all-zero
   coefficient branch untouched.

These are complete evaluated implementations, not an assertion that
all original-source estimates fail. No arbitrary source columns,
physical counterpairs, donor/root/radius searches, positive norm
retest, new observed data, or extension of a physical PDE through
material was used. No helper, native verifier, Git or numerical
computation was invoked. Further work needs a genuinely additional
actual-source correlation acting on the retained full cross-wall
integral or complete source rows.
