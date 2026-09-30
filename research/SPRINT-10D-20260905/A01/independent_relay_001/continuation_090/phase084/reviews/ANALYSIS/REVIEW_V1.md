# Independent nonauthor analysis review of the complete C090 V1 packet

Review status: COMPLETE_FOR_EXACT_V1_BYTES; two editorial corrections requested before final freeze.
This is an independent mathematical review, not a verify_proof_service return.
Original inverse problem: UNRESOLVED.
RH_MODE=RETHLAS_ONLY. HISTORY_AWARE_WITH_FROZEN_DEPENDENCIES.
Requested model gpt-6-astra/ultra; effective backend UNKNOWN.
No descendants, model sessions, verifier calls, numerical scattering solves, Git/Goal operations, or author-file edits occurred.

## Exact reviewed bytes and exposure

The complete DRAFT_STATEMENT_V1.md and DRAFT_PROOF_V1.md were read directly, then the complete proof chain was reconstructed. The actual SHA256 hashes computed independently by Get-FileHash are:

- DRAFT_STATEMENT_V1.md: a2f534c0735f87464bf91ee7c7ee5d2f81ea4c7b3c848a219bc9c074034711e7
- DRAFT_PROOF_V1.md: 064b98d08113e835916575b8de378b23bb1346b1c261c9fb034132ef61946131
- REVIEW_PACKET_V1_BINDING.json: 58ebd014e3203719933e3a94666ae1535977f8f6c85a1ab18492d8b1523f7a32

Earlier reads are in INITIAL_BOUNDED_ATTACK.md and native memory. Additionally, the complete designated C089 NONLINEAR_BOUND_RETURN_TEST.md, FINITE_FAMILY_ENDPOINT_FOLLOWTHROUGH.md, and POST_LOCAL_DECISION.md were read as historical AUTHOR_RESEARCH. They were not treated as fresh-accepted premises. No numerical array/certificate audit is claimed. No pending author or other reviewer conclusion is a premise.

## Exact supported scope

For any fixed nonempty smooth one-sided physical obstacle D0 with connected exterior, fixed k>0 and coefficient-one incident exp(ik x dot d), there is a sufficiently small finite C^{6,1/2} normal-graph ball consisting of smooth controls, with uniform bounds for its complete physical outgoing solutions. On every such smooth base graph the actual chart Hessian has its diagonal L2 far-field norm bounded by a common constant times the square of the fixed-wall H1/2 norm, for every real smooth direction. The constant is independent of the direction's wall oscillation frequency and unused higher derivatives, but may depend on D0, k and the fixed geometric construction. Actual smooth segments integrate this into the stated quadratic remainder. Subtracting two own-exterior instances gives the two-sided forward remainder.

The proof does not establish an H1/2-open set of admissible obstacles, a small numerical constant, a control inverse, a correction of the actual residual, cumulative safety, a distinct zero limit, or either original alternative.

## Reconstructed dependency chain

### 1. Safe geometry, Sobolev pullback and lifts

The extension Tg=Id+Eg is globally small in first derivative and linear in g. The global Lipschitz estimate follows by integrating D(Eg) on the straight segment in ambient R3, so it applies to points in different tube charts as well. Properness is immediate from compact support. The resulting smooth ambient diffeomorphism transports both D0 and its full complement, preserving connected exterior and every component; it does not require obstacle connectedness.

The reach argument uses fixed finite local charts and a separation of pairs that cannot be in one sufficiently small common chart. C2-smallness supplies a uniform local normal-coordinate inverse. This avoids a false inference from bounded curvature alone, which would not prevent distinct sheets from approaching.

In surface dimension two the order-1/2 Gagliardo denominator is distance cubed. Uniform bi-Lipschitz distortion plus the two positive area Jacobians proves the stated pullback equivalence; partition multiplication costs L2 terms. A Fourier half-space lift with exponential decay has H1 energy bounded by the H1/2 trace norm. Cutoffs keep it away from the artificial sphere; pulling through Tg preserves its bound. These ingredients give the actual needed lift, not a proposed extension to rough obstacles.

### 2. Complete fixed outgoing inverse

All spherical modes are retained. The Hankel Wronskian excludes a real positive zero of h_l(kR); the stated imaginary part of T_l is positive. The B_l estimate and Cauchy derivative estimate give T_l=-(l+1)/R+O(l^-1). The norm of the high-mode tail of T-T_0 as H1/2 to H-1/2 is therefore O(l^-2), giving compactness. The bounded-domain mass term is also compact by H1 to L2 compactness.

The reference gradient-plus-Laplace-sphere form is coercive: a normalized approximate null sequence converges to a constant with zero outer trace, hence zero. The physical Helmholtz form has Fredholm index zero. Its homogeneous solution has zero sphere trace by the positive imaginary flux; the exact outgoing boundary condition also supplies the matching zero normal trace for extension by zero across the sphere. The outgoing completion and continuation in the connected true exterior force zero. Thus the physical fixed operator A0 has a bounded inverse without an interior eigenvalue exclusion or star-shapedness.

The outer forcing F_p is essential and is present. It keeps the total field equal to the original plane plus an outgoing scattered field. Setting it to zero would be a different problem; the proof does not do that.

### 3. Uniform inverse and actual DtN

The pulled gradient coefficient is Jg DTg^{-1}DTg^{-T}; the outer sphere and its operator do not move. The L-infinity coefficient perturbation bounds the V-to-V* form perturbation. Relative to the physical A0, the explicit condition ||A0^{-1}|| C1 epsilon<1/2 yields a genuine Neumann-series bound throughout the chosen ball. No compactness of an infinite smooth family is used. The inverse identity proves norm continuity at every allowed basepoint.

The outgoing solution for arbitrary inner H1/2 data follows by subtracting the uniformly bounded collar lift. Testing its weak equation with another lift gives the material-outward normal trace with a minus sign, because the fluid-domain inner outward normal is -nu. This establishes the full DtN bound H1/2 to H-1/2 and does not discard remote walls or radiation.

### 4. Finite regularity is sufficient

Uniform W^{3,infinity} bounds on the pulled elliptic coefficients follow from the specified finite safety ball (the construction has surplus derivatives). In fixed flattened collar charts, homogeneous inner Dirichlet trace allows tangential difference-quotient testing without a boundary forcing. H2 uses first coefficient derivatives; H3 and H4 use coefficient derivatives through orders two and three, respectively. The zero-order term k^2 Jg u is bootstrapped using the preceding lower estimates. Normal-normal ellipticity recovers the missing normal derivatives from the equation. Fixed nested charts and cutoffs make the constants uniform.

Only collar H4 is needed, so no unproved high-order regularity of the artificial outgoing boundary operator is being demanded. The global inverse already provides the H1 term in the local estimates. H4 in three dimensions embeds into C^{2,beta} for beta<1/2. Differentiating the actual physical normal trace once tangentially uses at most two derivatives of U and one derivative of the normal coefficient. Thus q and the reciprocal testing normal traces have uniform C1 bounds. The entire testing-plane family is uniformly controlled because its fixed-sphere data are uniformly bounded for theta in S2. No theta derivatives are required for this L2 conclusion.

The finite-smooth-parameter differentiability assertion is also adequate: the variational coefficient map and inverse are C2 on each such slice; the local difference equations and the same finite-order estimates identify classical boundary traces for each fixed smooth direction. Dependence of intermediate derivative regularity constants on that fixed direction is permissible. The critical estimate is obtained separately and never substitutes such constants for a uniform H1/2 bound.

### 5. Reciprocity and pairing conventions

For normalization s=e^{ikr}f/(4 pi r)+O(r^-2), the signed exterior Green formula gives f_w=int[b partial_nu P_theta-P_theta partial_nu w]. The outgoing-outgoing bilinear Wronskian for w and the testing scattered field adds precisely the missing normal derivative and gives K=partial_nu U^{(-theta)}. There is no conjugation in this reciprocal kernel. Passing to complex Hilbert duality conjugates the test argument; the norm estimate is unchanged. Testing solutions are auxiliary forward solutions, not new physical measurements or substituted incidences.

### 6. Moving second trace and hostile identities

Independently differentiating U_t(X_t)=0 at a smooth current surface gives v=-wq and z=-2V dot grad v-D2U[V,V] for the affine material path. With V=w nu+tau, zero Dirichlet trace gives

D2U[nu,nu]=-Hq,
D2U[tau,nu]=tau dot grad_Gamma q,
D2U[tau,tau]=q II(tau,tau).

The sign of the tangential-tangential identity follows by differentiating U along a wall curve whose normal acceleration is -II(tau,tau)nu. Substitution gives exactly

z=2w Lambda(wq)+q(Hw^2+2tau dot grad_Gamma w-II(tau,tau)).

In particular the two terms involving w tau dot grad q cancel; neither is simply ignored. The fixed-graph velocity has w=a eta and tau=b eta, producing the displayed c and transport term. The acceleration is zero for the affine material graph; a nonaffine path would require the stated extra normal-acceleration term.

Two hostile identity checks were done analytically, without a numerical PDE computation:
- At a fixed-normal base b=0 and a=1, this reduces exactly to the previous complete normal Hessian 2h Lambda(hq)+Hh^2q.
- For an affine tangential motion at a sphere, the induced second normal displacement is +|tau|^2/R, so the second zero trace must be -q|tau|^2/R. The -q II(tau,tau) term gives that sign. Omitting it would fail this exact diagnostic.
These are consistency checks on the derived identity, not alternative physical-control theorems.

### 7. Critical estimate and Jacobian

The h grad h term is paired with the actual smooth reciprocal kernel before integration by parts. On every closed component the integral of Kqa b dot grad(eta^2) is minus the integral of div(Kqa b) eta^2. The provided fixed-wall formula puts the surface Jacobian inside the divergence and pulls the tangent vector with DXg inverse. Therefore no area derivative is lost.

The C1 multiplier bound on H1/2 follows from the fractional seminorm: the coefficient-difference term has an integrable distance^{-1} kernel in two surface dimensions. Duality estimates the full DtN term. Only first derivatives of q, K, a and b, plus bounded curvature, enter W. All have already been uniformly controlled. The lower term is bounded by the L2 norm squared. Taking the angular L2 norm introduces sqrt(4 pi) and no finite-angle approximation.

Real polarization with rescaling extends this symmetric Hessian form to the real H1/2 product. It does not extend the physical domain map. Since each allowed segment is an actual smooth C2 response curve, ordinary Banach-valued Taylor integration proves the claimed remainder for every segment basepoint.

### 8. Physical quantifiers

The field U always comes from the same fixed coefficient-one plane. Only Euler derivatives of its scattered component are outgoing. Directions are real smooth and unrestricted in wall frequency. A large direction is legitimate in the Hessian because its differentiating parameter can be chosen small for that fixed direction. The Hessian constant has no such directional dependence.

Each side in the residual corollary uses its own complete wall and outgoing exterior. The proof never evaluates an own-domain field inside the other obstacle and does not demand nesting or disjointness. Current-normal and original-chart normal speeds are distinguished by the a factors. The objective-Hessian warning is correct: a norm estimate alone gives no sign for its residual projection.

## Required editorial corrections and byte status

1. In section 2, a0 denotes the coercive zero-frequency reference form while A0 denotes the physical Helmholtz form. In section 3, the line ||a_g-a_0||<=C1||g|| must explicitly mean a_{g=0}=A0, not the earlier coercive a0. Read literally using the old a0 symbol, the displayed bound is false at g=0. This is a notation collision, not a missing PDE estimate: the proof already writes the physical pulled form and uses A0^{-1}. Rename/disambiguate before final freeze.
2. In section 7, replace the optional phrase positive separation of the two compact sets by positive Hausdorff separation. The displayed premise is a positive Hausdorff distance, and the triangle estimate preserves that. It does not make initially crossing obstacles disjoint.

These are editorial corrections, not reviewer-authored mathematical repairs. No new theorem or proof ingredient is proposed. Acceptance of a changed final packet requires checking its actual bytes/delta; the V1 hashes above do not bind future files.

## First unsupported implication

Within the scoped analytic theorem, after the explicit notation interpretation above, no substantive unsupported implication was found. The next unproved implication toward the original task is the existence of an actual residual-direction correction by real smooth physical controls with an adequate cost and persistent high-regularity safety. This forward remainder does not establish that implication.

## Source and reproducibility limitations

The actual native theorem search return is preserved in SEARCH_INITIAL.json; its results were not adopted. The full candidate is self-contained in the analytical dependencies reviewed here, using standard trace/Fredholm/elliptic mechanisms that it spells out. A web search located Costabel–Le Louer arXiv:1105.2474 as context, but I did not adopt any theorem from that paper or claim its proof was read. No novelty or literature-exhaustiveness conclusion follows.

Reproduce this review by reading the exact three hashed files, the complete original statement, the listed frozen C089 analytical dependencies, and reconstructing the eight steps above. There are no computational mathematical claims or hidden numerical outputs in this review. The SHA256 command is a file-binding check only.

