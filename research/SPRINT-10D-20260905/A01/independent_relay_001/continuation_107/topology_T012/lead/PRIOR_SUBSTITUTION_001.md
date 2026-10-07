# Lead predecessor reconstruction, C107 gate

This is an author-side scope adjudication, not independent correctness review or a full-corpus first-proof certificate. Current C106 RESULT, STATEMENT, RESUME and complete PROOF lines 1–1296 were read. No historical verdict is a premise.

## B: separated-target response is an old corollary

Exact predecessor: C095 commit d7f9ef175a4f5cb9b2b5474d73e645a9c8bf7dd5, `research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_095/phase089/manuscript/appendices/torus_operator.tex`, blob a156dd1c2d5feed60974a9cd510d6848a174db1f, SHA256 86aefcd4b15e4bae957fe0d438740f36c02562945307febfdb8135f6a7ec5565. The complete source appears in the fully read C106 proof. Used blocks begin at original source lines45,96,220,267; full interaction/density consequences begin311,383. All angular meridian modes, fixed positive radii and the actual coefficient-one plane are retained.

Take its exact averaged single kernel K_R^S=(rho'/B)Phi2(delta)+(rho'/(2pi B))E_B(delta), B=sqrt(rho rho'). Source meridian is the radius-one circle, target the concentric radius-two circle. Thus 1<=delta<=3, rho in[R-2,R+2], rho' in[R-1,R+1], B comparable to R. The old bounds for E_B, its delta derivative and partial_B J_B are uniform on precisely this fixed compact (choose D=3). The prefactor differs from1 by O(R^-1).

The physical source-normal derivatives obey |partial_n' delta|<=1, partial_n' B=B n'_u/(2rho')=O(1), partial_n'(rho'/B)=(rho'/B)n'_u/(2rho')=O(R^-1). Since J_infinity is independent of B, partial_B E_B=partial_B J_B. The OLD source-area identity is K_R^D=partial_n' K_R^S-(n'_u/rho')K_R^S. Every error kernel is therefore O(R^-1/2), including the retained area subtraction, and integration over the fixed whole source circle gives ||B_R-B0||_{C(Gamma1)->C(Gamma2)}<=C_B R^-1/2. There is no jump or diagonal on the separated target; the same-circle contact identity is neither needed nor transplanted.

The old complete fixed-disk inverse, same-block bound and Neumann resolvent identity give ||sigma_R||<=2M and ||sigma_R-sigma0||<=2M^2 C_A R^-1/2 for the ACTUAL load -exp(iv). Hence

    ||B_R sigma_R-B0 sigma0||_C
      <=(2M C_B+2||B0||M^2 C_A) R^-1/2.

This is the full C106 B off-wall estimate, with the same norms, fixed parameters, existential large-R threshold and physical source. No new tail, range, physical controllability or moving-geometry theorem is used. Lead classification: OLD_COROLLARY (the particular target calculation is a new presentation/application of existing sufficient bounds, not a new estimate premise). This does not require the old small-tube beam coefficient, central inverse, degree, or multicomponent conclusion.

Separately, B unequal far fields are OLD_COROLLARY/calibration. In the actual toroidal shell1<r<2 the volume weight r(R+r cos theta) is between R-2 and2(R+2). Discard nonnegative angular energies and apply the interval Dirichlet inequality integral|partial_r u|^2>=pi^2 integral|u|^2 for each(theta,phi). Thus lambda1>=pi^2(R-2)/(2(R+2))>=pi^2/6>1 for R>=4. Equal data give the smaller actual field zero on both shell walls; the shell energy forces zero, then fluid unique continuation contradicts the original plane. No axial symmetry is required. This is independent of, and stronger in R than, the response calibration; it does not invalidate the latter's operator calculation.

## C068: exact useful scope, and the failed substitution to screens/whole connectivity

Predecessor min-locatable commit e9a39390b2ae859ecd8c63a39ee5e94dc10c8d3b (ancestor order is to be checked against COMMIT_PARENTS). Exact `continuation_068/root_checks/continuation_002__req2b/SUBMITTED_PROOF.md`, blob ee387c97ce5e4b202142b8331765d58909c66359, SHA256 da25a76780d913b7aa3f0f02ff477bd3b2aa9af07c8a296981c3dbc31432ade9; statement blob1b5fd7038d2a7173073c1f4664c1ed659d3cb2f4. Lead read complete statement, proof1–170 (initial output truncation recovered1–86), fixed-form259–303 and complete supplied sphere foundation962–1008. Remaining bundled shape-Hessian dependencies were not fully read and are not adopted here.

F1 connects a FIXED FINITE NONEMPTY peripheral ball collection in an annulus separated from A/B/C0. A tree with N balls and N-1 attaching handles has sphere boundary. Logarithmic cutoffs around finitely many curves yield energy O(1/|log delta|), ball-collar errors O(delta^1/2), and strong recovery in the old space. The actual complete outgoing compact-form argument PROVES a uniform inverse for this fixed tree and then both original-plane H1 response errors O(1/sqrt|log delta|). Full separated B-normal and far-field C^m outputs follow with m-dependent constants. No uniformity as N grows, no whole-material attachment to A/B/C0, no arbitrary shape-response inverse or exact endpoint is supplied.

C106 conical sheets retain nonzero H1 trace constraints. Thus F1's zero-capacity curve recovery to the old field does NOT cover their limiting spaces: the missing hypothesis is zero-energy recovery across a codimension-one sheet. Conversely the common fixed ambient form, compact perturbation, recovery-test contradiction and actual plane load were already used in C068. Those methods must not be counted as newly invented in C106. C106's particular retained-screen geometry/application still needs the complete relevant corpus comparison; this note does not certify its novelty.

## C033 and phase035: exact limits of exposed-contact ancestry

The complete C033 source `inputs/c107/C033/EXPOSED_COMPONENT_COMPLETE.md` (SHA afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c) was read. It requires own-side smooth boundaries and an exposed common patch/curve on the boundary of the UNBOUNDED common fluid. It propagates a shared exposed patch to entire boundary components and forces constant rational transverse angles. It does not let us identify fields in buried common fluid. Complete connected boundaries make an exposed common patch unusable for a distinct CB pair. No new C107 theorem is claimed.

Phase035 statement blob25cfd8512a57e8899fa74316149257eeae89f856 and full author argument blob6e1d5c58236195d7bf69aee3e6094678e72d9f7e were read (30 and157 lines; min-locatable commitee84ec46652a10a3aac414ba9bd8c18498471fd0). It derives finite azimuthal support from full contacting spherical bands at a special angle, then uses differential rotation continuation and the actual plane. Its appended boundary lemma/exact arithmetic corpus in P.md has NOT been audited by this lead here; no theorem is imported. C106 C has no such touching spherical bands: finite cap-angular support is instead forced by a full Dirichlet sector and its radial energy. The finite-support-versus-plane idea has clear ancestry, but this does not establish an old-theorem substitution or documented-corpus novelty. The exact missing contact hypotheses must remain in the comparison.

## H

Complete C106 author C DERIVATION_001 was read. Scalar normalization changes a,b and the shape block by eta; its inverse gain cancels the actual forcing scaling. The Q-control/core coordinates do not all scale as the shape inverse. On the same physical zero state the added eta_t I has M I=0 but retains eta_t U in the field derivative. These are algebraic old-local consequences, not a protected physical range. The complete C105 analytic branch proof was not independently re-audited here and no new existence/regularity conclusion is drawn from it.

## Coverage status

This note independently reconstructs the two conclusive B substitution chains and limits C068/C033/phase035/H use. N owns the broader13-item comparison and explicit read coverage. Enumeration/search of20709 blobs/92886 extracted units is not proposition-level adjudication. A/C first-proof novelty remains NOVELTY_UNRESOLVED pending that comparison, and cannot be inferred from a correct service verdict.
