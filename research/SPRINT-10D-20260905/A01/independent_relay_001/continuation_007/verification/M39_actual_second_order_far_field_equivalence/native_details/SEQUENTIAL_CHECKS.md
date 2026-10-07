# Sequential verification checks

Run: 20260908T201443Z_caa4a6c42e23

## Main proof §1 — precise theorem

Status: checked_pending_dependencies

- The roots a<b are consecutive positive j_1 roots, k=1 and d=e_z are fixed.
- W_p and f_R are the specifically constructed full first derivative; their construction is a dependency to discharge, not an assumed previous verdict.
- C_l uses the m=1 coefficient of actual f_R partial_r W_p and l>=2; no unconditional decay is assumed.
- Condition (iii) uses the user's explicit based expansions in each C^m and independently existential real smooth g_R.
- Polynomial weighted sup, sum, and l2 rapid-decay formulations are equivalent because increasing the polynomial exponent absorbs the counting factor.

Critical errors: []
Gaps: []

## Main proof §2 — exact DtN and invertibility

Status: checked_pending_hankel_dependency

- With h=j+iy, the Wronskian has positive sign and Im(h'/h)=1/(S^2 |h|^2)>0.
- The positive Hankel-square expansion makes Re(h'/h) a weighted mean of -(m+1)/S; Im<=1 follows from the m=0 term S^-2.
- Harmonic Sobolev weights give T:H^(1/2)->H^(-1/2); strict positivity is valid for every nonzero trace, without a uniform positive lower bound.
- A_0+2 mass has Re form >= gradient norm squared plus L2 norm squared. Complex Lax–Milgram acts on the anti-dual of X.
- The mass factor through L2 is compact, so A_0 has index zero.
- Imaginary part of A_0(u,u)=0 gives zero outer trace; variational integration by parts gives zero outer normal trace; radial ODE uniqueness and unique continuation give zero kernel.
- A_0 inverse thus uses exterior uniqueness, without any nonresonance assumption for a bounded interior Dirichlet problem.
- F_v=partial_r v-Tv has the correct sign for outer normal, and outgoing Poisson extension of gamma u-gamma v yields the physical total solution; rough-trace details are supplied later.

Critical errors: []
Gaps: []

## Main proof §3 — real maps, operator inverse, and Eulerian coefficients

Status: checked_pending_supplement

- The cutoff radial map preserves theta and has positive radial derivative for small real epsilon; positive inner radius makes it a diffeomorphism on the annulus.
- The transformed gradient tensor is J DF^(-1) DF^(-T), uniformly positive elliptic; the mass multiplier is J>0.
- Smooth real parameter dependence in each fixed spatial norm yields smooth bounded-form operators on the fixed X; the Neumann inverse formula has the correct operator order.
- The incident right side is affine in epsilon, so u_epsilon has an H1 Taylor polynomial with O(epsilon^3) remainder.
- Local Dirichlet regularity for the recursively differentiated volume equations plus outer gluing makes coefficients smooth; the appended supplement details strong remainder estimates.
- For Taylor coefficients (not unscaled second derivatives), the boundary chain rule gives U_2+f partial_r U_1+g partial_r U_0+(f^2/2)partial_r^2 U_0.
- No angular derivatives of f enter this radial graph chain rule; the map is not a time flow.
- On open compact subsets Eulerian coefficients solve Helmholtz, and their smooth material expressions give boundary traces without an inward extension of formal Z.
- Near the fixed outer sphere incident coefficients are U_0, exp(iz)-U_0, and zero; hence U_2 is outgoing.

Critical errors: []
Gaps: []

## Main proof §4 — far-field Taylor map

Status: checked

- The outer normal is increasing r. The Green far-field kernel w partial_n exp(-i xhat.y)-(Tw) exp(-i xhat.y) has the outgoing convention's correct sign.
- All observation-direction derivatives of both kernels are smooth on the compact product. Dual trace norms give a bounded linear H^(1/2)->C^m map for every fixed m.
- The fixed outer trace of the H1 remainder therefore gives the claimed O(epsilon^3) or o(epsilon^2) far-field remainder.
- Full complex zero far field kills every outgoing harmonic coefficient; unique continuation applies on the connected common exterior.

Critical errors: []
Gaps: []

## Main proof §5 — equivalence

Status: checked_pending_complete_paired_and_first_order_dependencies

- Assuming the complete paired-block range theorem, (i) yields outgoing smooth Z and real smooth h_R, with the l=1 condition discharged by shell flux.
- At j_1(R)=0 the radial ODE yields j_1''(R)=-2 kappa_R/R.
- Substituting U_1=W_p-U_0 in the second boundary equation gives Z+f partial_r W_p+kappa_R Psi(g-f-f^2/R)=0, hence g=h+f+f^2/R.
- Uniqueness identifies the actual first outgoing coefficients with V and the second with Z. Zero-order scattering vanishes at both spheres, so their far-field difference is O(epsilon^3).
- Bounded f,g and b-a>0 preserve positive strictly ordered radial graphs for all sufficiently small positive and negative epsilon.
- Quadratic paths satisfy (iii). Conversely (iii) and the C2 expansion force equality of second far-field coefficients, after their equal zero and first coefficients are accounted for.
- Equality of outgoing Z_a,Z_b for r>b gives a common Z=Z_a, with equality of all traces at b by smoothness. It does not require extending Z_b inward.
- The real shift h=g-f-f^2/R makes the complete central necessity applicable with arbitrary additional azimuthal sectors.

Critical errors: []
Gaps: []

## Main proof §6 — scope

Status: checked

- This is only an equivalence for one fixed fully specified first derivative.
- Neither actual rapid decrease of C_l nor existence of the equivalent paths is established without its hypothesis.
- No exact nonzero-parameter agreement, coefficient-one endpoint continuation, or resolution of the original uniqueness question follows.

Critical errors: []
Gaps: []

## COLLAR_AND_STRONG_TAYLOR_SUPPLEMENT §§1–2 — rough outgoing extension and gluing

Status: checked_pending_positive_identity_source

- A1–A2 imply a quotient bound C(S/r)^(l+1) and radial derivative bound C(l+1)(S/r)^(l+1) on every finite exterior collar.
- Integrating (S/r)^(2l+2) gives at most S/(2l+1); radial derivatives and l(l+1) angular energy therefore cost the H^(1/2) weight l+1.
- Applying the H1 estimate to differences of finite harmonic sums proves convergence and trace recovery for arbitrary H^(1/2) phi.
- The multiplier bound passes weak normal traces to the limit in H^(-1/2). Smoothness away from S and outgoing harmonic coefficients identify the standard outgoing extension.
- The variational equation yields increasing-r derivative partial_r u=T gamma u+partial_r v-T gamma v.
- The two H1 pieces have the same trace and normal derivative in the same orientation; interface terms cancel in the distributional Helmholtz equation.
- Interior elliptic regularity across S then gives smoothness. The same reasoning handles smooth volume forcing supported away from S and coefficients equal to the identity near S.

Critical errors: []
Gaps: []

## COLLAR_AND_STRONG_TAYLOR_SUPPLEMENT §3 — coefficient equations

Status: checked

- A6 has the correct unscaled Taylor coefficient equations: A0u1=F1-A1u0 and A0u2=-A1u1-A2u0.
- Coefficient perturbations have smooth volume coefficients and vanish in a fixed S collar, with no extra outer boundary term.
- Dirichlet regularity at R and outgoing gluing through S give smooth u0,u1,u2 inductively; no purely formal exterior field is extended across a moving inner boundary.

Critical errors: []
Gaps: []

## COLLAR_AND_STRONG_TAYLOR_SUPPLEMENT §4 — strong remainder

Status: checked

- e_epsilon has zero inner trace and solves L_epsilon e_epsilon=-L_epsilon p_epsilon.
- All terms of orders zero, one and two cancel by A6; remaining volume forcing is O(epsilon^3) in every fixed H^m.
- This forcing vanishes near S, where the incident remainder also vanishes, so e_epsilon has the homogeneous outgoing DtN condition.
- Uniform ellipticity and fixed-order spatial coefficient bounds give uniform local Dirichlet/interior estimates. The H1 remainder supplies the lower norm in the estimates.
- Poisson extension bounds the outer remainder by the same H1 order; gluing permits interior regularity through S.
- A finite patch cover and Sobolev embedding yield O(epsilon^3) in every fixed C^m.
- For based C2 paths in every spatial C^m, the identical inverse and elliptic argument gives o(epsilon^2). No third parameter derivative or common bound over all m is used.

Critical errors: []
Gaps: []

## COLLAR_AND_STRONG_TAYLOR_SUPPLEMENT §5 — Eulerian coefficients and far fields

Status: checked

- On fixed compact subsets of the open base exterior, inverse coordinate maps give the Eulerian Taylor coefficients and Helmholtz equations.
- The radial graph composition gives A9 with f^2/2 and no angular derivative correction.
- For interpolation U1=W_p-U0, A9 becomes U2+f partial_r W_p+kappa Psi(g-f-f^2/R)=0.
- Real smooth h and g correspond bijectively through the displayed shift; polar boundary conditions are not discarded.
- The fixed-sphere Green map is bounded from H^(1/2) to every C^m, so H1 remainders suffice for far-field orders; strong regularity separately justifies the boundary formula.

Critical errors: []
Gaps: []

## Accompanying paired proof.md §1

Status: checked

- Entire A_R,B_R,M_R and smooth real h are the exact load/unknown classes; consecutiveness of a,b is used in the central denominator proof.

Critical errors: []
Gaps: []

## Accompanying paired proof.md §2

Status: checked

- Differentiated Legendre identities give E diagonal -(j-1)(j-2) and all lower parity entries 4(2j+1).
- P_l' weighted orthogonality has norm 2l(l+1)/(2l+1); arbitrary Cauchy radii prove exactly supergeometric coefficients for entire functions and conversely.

Critical errors: []
Gaps: []

## Accompanying paired proof.md §3

Status: checked

- Reality after division by Psi pairs azimuthal orders -2 and 2; at a X=E bar(Y)-f_a, and elimination/conjugation gives (E diag(tau)-diag(bar(tau))E)Y=bar(f_b)-diag(bar(tau))bar(f_a).
- Subtracting residuals yields the stated tridiagonal H with new d_j=(j-1)(j-2)/(4(2j+1)); d_1=d_2=0 preserves both lowest original rows once residuals tend to zero.

Critical errors: []
Gaps: []

## Accompanying paired proof.md §4

Status: checked

- The positive Hankel identity and Bessel integral give all-order transfer estimates; Im transfer bounds have the stated signs and constants.
- For j>=128, |e_j|>xi^(j-1)/5 and the delta/e bounds control the full absolute row sum of H-I.
- Independent replay of NEW source at 768 bits passed, checking e_j for 3..130 and the exact blocks 3,5,..129 and 4,6,..130 over entire root boxes.
- Every omitted row j>=131 is bounded by 30*130*H_128; only finite-to-tail entries are rows 129 and 130, each under that bound.
- Exact rational tail bound <10^-200 and finite inverse norm <1000 imply a Neumann inverse on l-infinity with norm <2000.

Critical errors: []
Gaps: []

## Accompanying paired proof.md §5

Status: checked

- Division by e costs only a geometric factor. HS=q and tail estimates upgrade bounded S to supergeometric S, Y, EY, X.
- Residuals tend to zero and the difference identity recovers every row, including 1 and 2.
- Modal reconstruction is smooth up to a and outgoing via the exterior Poisson solution.
- The paired trace is bar(Psi)|Psi|^2 V# + Psi^3 V=2Psi Re(Psi^2 V), giving real analytic h at both poles.
- Any homogeneous smooth paired solution has rapidly decreasing coefficients and bounded parity sums, so H invertibility proves uniqueness within the paired sectors.

Critical errors: []
Gaps: []

## Accompanying paired proof.md §6

Status: checked

- For l>=2, a zero Im tau would yield a nonzero Dirichlet radial eigenfunction. The positive l=1 ground state -r j1(r), H_0^1 density, and strictly larger l(l+1)/r^2 potential contradict it.
- For c=x-i q_a, Im(tau c)=(Im tau)x-(Re tau)q_a gives exactly x=C_l. The l=1 compatibility is separate because tau_1 is real.
- Smooth harmonics and derivative-normalized coefficients differ by polynomial factors. Rapid c defines smooth data and smooth quotient sum c_l P_l' at both poles; entireness of C_l is not imposed.
- For arbitrary extra sectors, the m=1 part of Psi h is Psi times its real m=0 component. Thus the necessity equations cannot be changed by additional modes.

Critical errors: []
Gaps: []

## Accompanying paired proof.md §7

Status: checked

- Multiplying f=-(Psi K+bar(Psi)K#)/kappa and partial_r W_p=P+Psi^2 L gives exactly the supplied A,B,M with Psi^2 bar(Psi)=Psi(1-t^2).
- The conserved current Im integral bar(W_p) partial_r W_p gives weighted shell flux; azimuthal and weighted Legendre orthogonality select only m=1,l=1.
- At a j1 zero, kappa=j0 and y1 kappa=-1/R^2; hence tau1=a^2 kappa_a/(b^2 kappa_b) and the scalar compatibility follows.
- For interpolating incidence Q shifts by -kappa Psi f. This is exactly absorbed by a real f shift; its m=0/2 contribution has no central m=1 component.

Critical errors: []
Gaps: []

## Accompanying paired proof.md §8

Status: checked

- The finite replay and analytic tail are both premises; no prior author-verifier status, floating residual, nonlinear equality, or unconditional central decay is used.

Critical errors: []
Gaps: []

## COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §§1–2

Status: checked

- g'=r sin r shows the isolated roots are the first two positive simple roots; the certificate alone is only local isolation.
- The Herglotz density integrates to j1(r)Psi. U0 is entire and transparent at both full spheres.
- The first material boundary equation is W+f kappa Psi=0 and the incident derivative is exp(iz)-U0. The physical differentiability is also independently proved in the main fixed-domain argument.

Critical errors: []
Gaps: []

## COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §3

Status: checked

- The all-degree Legendre identity gives B diagonal -j(j-1) and lower parity coefficients 2(2j+1).
- At a X=bar(BY)-p(a); conjugating the b condition gives the stated B transfer system with its exact right side.

Critical errors: []
Gaps: []

## COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §4

Status: checked

- The residual subtraction gives diagonal e_j+d_j*delta_j+d_(j-2)*delta_(j-2), lower -d_(j-2)*delta_(j-2), and upper -(1+d_j*)delta_j.
- d_0*=d_1*=0; after residual decay, the original rows zero and one are recovered.

Critical errors: []
Gaps: []

## COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §§5–6

Status: checked

- The exact positive-square and integral estimates control every angular degree; the transfer and row estimates have the stated constants.
- Independent replay of the distinct first-order certificate passed at 768 bits for blocks 2..128 and 3..129 with d_j*=j(j-1)/(2(2j+1)).
- Every tail row j>=130 and interface rows 128/129 is bounded by 30*130*H_128<10^-200; the exact finite inverse plus Neumann series proves the full inverse.

Critical errors: []
Gaps: []

## COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §7

Status: checked

- The forcing has bound C 16^j/(2j-3)!! using a/b>1/2; fixed finite scales are certified nonzero.
- Tail equations imply supergeometric decay of S,Y,BY,X; the entire K_R series and radial derivative series converge.
- Modal equality with the outgoing Poisson solution establishes radiation, and residuals tending to zero recover all original equations.

Critical errors: []
Gaps: []

## COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §8

Status: checked

- The exact Cartesian trace is |Psi|^2 K#+Psi^2 K=2Psi Re(Psi K); f=-2Re(Psi K)/kappa is real analytic and vanishes at both poles.

Critical errors: []
Gaps: []

## COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §§9–11

Status: checked

- Small real radial paths are positive and strictly nested with connected exteriors; outgoing uniqueness gives equal physical first derivatives.
- The full radial derivative factorization is P_R=it exp(iRt)+sum X_l h_l'(R)/h_l(a)P_l and L_R=sum Y_l h_l'(R)/h_l(a)P_l'', both entire.
- The first-order source is a distinct earlier operator and is not used as the NEW second-order certificate. The incidence normalization and original-goal limitations are preserved.

Critical errors: []
Gaps: []

## FAR_FIELD_TOPOLOGY_ADDENDUM.md

Status: checked

- The ambient deformation vanishes in a collar of a fixed enclosing sphere, where Eulerian and material derivatives coincide.
- Kirsch's H1 convergence extends to affine incidence through the same fixed-domain inverse; trace continuity yields an H^(1/2) outgoing remainder.
- The exact exterior DtN supplies H^(-1/2) normal trace without an interior-eigenvalue exception.
- The fixed-sphere Green kernel is bounded into every C^m by Sobolev duality and compact smooth kernels; subtraction yields o(|epsilon|) in each fixed norm.

Critical errors: []
Gaps: []

## Final dependency discharge in original textual order

Status: checked

- All provisional main-proof dependencies are discharged by the full checked collar supplement, paired proof, first-order proof, exact replays and primary references.
- Standard analytic tools used in the main proof are the anti-dual complex Lax–Milgram theorem for bounded coercive forms, compact H1-to-L2 embedding on the smooth bounded annulus, index-zero Fredholm alternative, bounded-operator Neumann inversion, fixed-order uniformly elliptic local Dirichlet/interior Sobolev estimates, trace continuity, and Sobolev embedding. Each applies on the fixed smooth annulus with the specified coefficient regularity; no interior spectral nonresonance is assumed.
- The manuscript-order audit and independent reconstruction leave no unsupported implication inside the scoped equivalence.
- The actual assertion that C_l is rapidly decreasing remains outside the equivalence's proof and is not promoted.

Critical errors: []
Gaps: []
