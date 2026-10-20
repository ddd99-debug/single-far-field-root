from audit_support import check

check('Embedded C154 candidate_002: final statement and symmetry lemma', [
 'The carried scope is the smaller open ratio interval and its angular frequency corollary. Its author labels do not certify the present proof.',
 'Signed permutations preserve the actual quartic, both walls, Helmholtz and outgoing conditions. Under collision the transformed total fields are zero on both walls.',
 'For two nonzero coordinates of d, odd-odd-even projection of the plane gives -sin(k d_i x_i)sin(k d_j x_j)cos(k d_h x_h), a nonzero entire function.',
 'No constant or linear spherical harmonic has odd parity in both chosen coordinates.',
 'For one nonzero coordinate of d, even projection followed by coordinate-swap difference gives cos(k x_i)-cos(k x_j), which is nonzero, even in each coordinate and has zero spherical average.',
 'If the projected shell field vanished identically, analytic continuation in the connected exterior of D would make the nonzero entire incident combination outgoing, contradicting entire-outgoing uniqueness.',
 'Thus the projected field is a nonzero member of the complete shell Dirichlet eigenspace. Zero extension is in H1 and respects the same symmetries.',
 'Fubini on polar coordinates away from zero gives almost-everywhere H1 angular slices, orthogonal to every degree zero and one harmonic, even where the shell intersects only part of a sphere.'
])
check('Embedded C154 candidate_002: retained angular energy and theorem', [
 'Expanding in the complete harmonic basis gives angular energy at least 6 times the angular L2 norm, with no dropped multiplicity.',
 'r<=Rmax gives E_ang>=6/Rmax^2 times the spatial L2 norm.',
 'The radial-only one-dimensional inequality gives E_rad>=integral pi^2 |w|^2/((1-rho)^2 R(theta)^2). Its strict comparison holds since R=Rmax only on eight rays.',
 'Adding radial and angular energies counts disjoint terms in the exact polar decomposition. For an eigenfunction this gives the strict collision inequality A3.',
 'The old ratio exclusion and A3 imply its closed frequency endpoint; Part D legitimately reuses A3 with the larger newly proved ratio interval.',
 'The strict full-space pairing uses only actual noncollision and the Green identities verified in Part B.6.'
])
check('Embedded C154 candidate_002: dependencies, scope and open boundary', [
 'The three listed elementary inputs (complete harmonics, zero extension, polar Fubini) apply on the smooth shell bounded away from the origin.',
 'The stated higher symmetry constant is only for a component forced by collision, not every shell function.',
 'No historical acceptance, research-only W or local-density assumption is imported.',
 'The earlier open-boundary notes refer to the earlier theorem and do not override the final C155 scoped statement.'
])
check('Embedded carried candidate_001: statement and Lemma 1', [
 'The real defining polynomial has positive definite Hessian diag(12x_j^2+2), compact sublevel, nonzero boundary gradient and strict convexity.',
 'Radial A lies between 1/3 and 1. Equality at its minimum requires all coordinate squares equal, so the eight maximal-radius directions are exactly those asserted.',
 'The same squared-coordinate critical-point argument proves smoothness of the complex wall.',
 'On the actual dilated wall, equality of the first two coordinates forces |tau|<=rho q, with equality only when the third coordinate is zero.',
 'The connected shell and exterior needed later follow from this strictly positive radial description.'
])
check('Embedded carried candidate_001: Lemma 2, global path and exact lower certificate', [
 'The path, stationary equations and unique root were independently checked at Part B.3; this repeated body uses the same exact formulas.',
 'All stationary points lead to the same positive u,v and b. Existence of an interior global minimum therefore establishes the asserted exact minimum, rather than merely a stationary value.',
 'Since v-prime(0)=-1, its minimum is strictly below q, giving rho_star<1.',
 'The polynomial identity for f(b) is recomputed exactly in exact_checks.py. Every term is nonnegative for b>=0 and the constant remainder is positive.',
 'The negative value of the quartic equation at a=b+9/20 lies strictly between the roots of its positive-leading quadratic in a^2. Thus the positive larger root satisfies a>b+9/20.',
 'Attainment of the minimum converts pointwise strictness to c_star>9/20.'
])
check('Embedded carried candidate_001: Lemma 3, true-wall source domain', [
 'The imaginary part of the source radicand is -2b(xi_1-xi_2), so for b>0 only equal-coordinate sources can reach the real axis.',
 'For such sources, rho<rho_star and the exact path minimum imply a-tau>b, making the real radicand strictly positive.',
 'At b=0 the target is on the outer wall and outside the strict dilate, so real squared distances are positive.',
 'The compact source image avoids the closed cut; this gives an open common target domain and locally uniform principal-root bounds.',
 'Signed permutations preserve the actual source surface, so all required paths use the same physical source domain.'
])
check('Embedded carried candidate_001: Lemma 4, source formula and continuation', [
 'The actual normal trace is smooth by the later supplied foundation, including at interior resonances.',
 'The exterior representation for u^s is D(-p)-S(gamma-partial_nu p); the interior entire-plane Green identity cancels Dp-S partial_nu p outside D.',
 'Therefore the total field is p-S gamma with the claimed sign. All source integrals retain the actual density.',
 'Compact-source bounds give a single holomorphic function on the cut-free domain.',
 'Full far-field collision forces the outer wall zero. A real wall patch generates a complex surface zero germ, then the connected component containing the path propagates it.',
 'No continuation beyond a source contact or unproved global connectedness of Q is used.'
])
check('Embedded carried candidate_001: Lemma 5, complete source tail', [
 'The leading squared path norm is strictly positive real, so its uniform radicand expansion fixes the same principal root as the earlier source domain.',
 'The root has modulus at least s0 b/2 eventually and bounded imaginary part. The full source potential is bounded by exp(kC)||gamma||L1/(2pi s0 b).',
 'The signed-permutation choice makes the original fixed plane grow exponentially along that same path.',
 'A complete source integral of order 1/b cannot cancel a coefficient-one exponential. This proves the earlier open ratio theorem, with no frequency asymptotic.'
])
check('Embedded carried candidate_001: Lemma 6, strict radial shell inequality', [
 'Set h=r w on each radial interval (rho R,R). Expanding |h-prime-h/r|^2 and integrating the cross term gives exactly integral r^2|partial_r w|^2=integral |h-prime|^2.',
 'The one-dimensional Dirichlet inequality applies because both radial endpoints have zero trace.',
 'Integrating directions proves the radial weighted inequality; compact smooth approximants extend it to H1_0 since the radial weight is bounded.',
 'The difference from the Rmax lower bound is strictly positive almost everywhere. A nonzero L2 function cannot be supported on the exceptional rays.',
 'Collision gives a nonzero shell eigenfunction: otherwise UCP would make the incident plane the negative of a decaying outgoing scattered field.',
 'The strict Rayleigh bound yields the open energy condition and the old closed all-ratio frequency endpoint.'
])
check('Embedded carried candidate_001: Lemma 7 and regional theorem', [
 'The shell and exterior Green signs reproduce those in Part B.6, with obstacle-outward normal at the outer wall and its negative as the exterior-domain inner normal.',
 'Orthogonality is to every eigenfunction. No moving spectral inverse, simple-eigenvalue condition or finite-dimensional truncation enters.',
 'The regional conclusion follows from the preceding source argument; the full-space strictness follows precisely in its exclusion ranges.',
 'The claimed remaining full-target estimate is explicitly unresolved and is not a hidden hypothesis of this regional result.'
])
check('Embedded carried candidate_001: dependency, scope and unproved documents', [
 'The immutable-file hash and commit labels are provenance statements, not mathematical premises; the complete foundation is embedded and checked directly below.',
 'The used analytic unique continuation follows from the harmonic lift exp(kt)u. The one-dimensional inequality follows from the complete sine expansion.',
 'The old-bound comparisons use q<5/8, r_star>3/4, Rmax<1 and c_star>9/20; their stated strict numerical orderings follow algebraically.',
 'At rho=rho_star the selected true-wall source radicand vanishes at the minimizer. This only diagnoses the old representation and does not contradict the new continued-sphere proof.',
 'Claims about broader CB, C153 high frequency or arbitrary measures are explicitly outside this proof and are not accepted as carrying theorems.'
])
check('Embedded fixed physical foundation.1: conventions and outgoing uniqueness', [
 'The fundamental solution solves (Delta+k^2)Phi=-delta with outgoing phase exp(ikr). Source-sphere representation gives the full differentiated far-field expansion.',
 'Projection on all spherical harmonics gives radial spherical Bessel equations; outgoing conditions select h_l^(1). Smooth sphere data and elliptic regularity justify the complete expansion beyond an enclosing sphere.',
 'Zero far field kills every outgoing coefficient; analytic UCP extends zero to the connected exterior.',
 'For zero Dirichlet data, the imaginary truncated-domain Green identity gives zero far-field norm and hence exterior uniqueness at all positive k.',
 'The harmonic lift exp(kt)u is harmonic in one higher dimension, establishing local analyticity and UCP.',
 'With both Cauchy data zero, zero extension across a smooth boundary solves the equation distributionally; elliptic regularity and UCP establish boundary Cauchy uniqueness.'
])
check('Embedded fixed physical foundation.2: combined-field existence and regularity', [
 'For outward obstacle normals the double-layer exterior/interior traces are +one-half+K and -one-half+K; single-layer normal traces are -one-half+K-prime and +one-half+K-prime.',
 'Smooth chart expansion yields order -1 symbols for S and K in dimension two: the double-layer normal chord vanishes quadratically. The local Fourier estimates give one Sobolev derivative of smoothing.',
 'Compact embedding makes the boundary operator one-half identity plus compact on H^(1/2) and also on L2 after smooth pullback.',
 'Its kernel vectors bootstrap to smoothness, allowing all jump relations.',
 'The exterior potential vanishes by uniqueness. Interior traces v=-phi and normal v=-i eta phi=i eta v give zero boundary norm through imaginary Green identity.',
 'Cauchy uniqueness removes the kernel; Fredholm index zero gives invertibility. Smooth incident datum bootstraps density and actual traces to all Sobolev orders.',
 'No interior Dirichlet inverse is introduced. These arguments validate the earlier real physical premises.'
])
check('Embedded fixed physical foundation.3-.4 and entire-outgoing clarification', [
 'On a fixed compact real wall, frequency Taylor series of exp(ik distance) converge in the stated layer norms; inverse analyticity holds near each real positive frequency by a Neumann series.',
 'The far-field combined-layer factor -ik theta.nu-i eta has the correct source-normal derivative sign.',
 'Changing x=rho y preserves the coefficient-one plane at frequency rho k; the far-field radial normalization yields its factor rho.',
 'A collision at one frequency cannot be iterated at successive frequencies without a new identity, as the text explicitly notes.',
 'For an entire outgoing field, a full-ball imaginary Green identity has no inner boundary term and forces zero far field; Rellich and UCP then force zero everywhere.',
 'This fully supplies the nonvanishing argument for the symmetry-projected shell component.'
])
check('Main scoped theorem and exact author arithmetic appendix', [
 'Claim 1 and its strict constant comparisons follow from Part A and the calibration argument. Independent exact fractions reproduce every submitted rational output.',
 'Claim 2 follows from the same-germ sphere proof and the independently reconstructed strict angular energy inequality, retaining both endpoints.',
 'Claim 3 cannot be accepted exactly as written until its missing test/coefficient definitions and the residual pairing convention are repaired.',
 'Claim 4 follows from the actual exclusion and the full-space Green pairing; its constants need not be uniform over experiments.',
 'The original full C155 remaining problem is not promoted or refuted. Under the required zero-error/zero-gap rule, the entire submitted proof cannot receive correct.'
], dependencies=['Part C definition gap', 'Part D residual identity error'])
print('Persisted the full embedded carrying-body audit and final theorem dependency check.')
