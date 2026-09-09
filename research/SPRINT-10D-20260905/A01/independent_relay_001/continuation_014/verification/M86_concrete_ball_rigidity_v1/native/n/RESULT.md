# Independent verification result

Run_id: 20260909T141218Z_7489759620f7

Terminal verdict: PROVED

Verification JSON verdict: correct

RH_MODE: AUDIT_RH

Model policy: gpt-6-astra / ultra; both mathematical helper roles were explicitly requested with this pair.

## Theorem and hypotheses

For every fixed real k>0, real unit d, and center c, take a=1/k, p(x)=exp(ik x dot d), and the all-positive-radius spherical Hankel continuation in the submitted equation (1). The incident coefficient and translation phase are retained exactly.

1. The complete scattered series has |s(x)|<19/20 whenever k|x-c|>=2.
2. A nonempty bounded smooth open Omega, with c not on its boundary and U zero on its entire boundary, equals B_a(c). Neither Omega nor its exterior is required to be connected.
3. Every bounded smooth sound-soft obstacle D with connected exterior and the same full complex far field for this p equals B_a(c). D and its boundary may be disconnected; c on its boundary is included. No a priori size restriction is used.

The particular cutoff source from the explicitly referenced cap construction has neither a different lower physical realization nor a complete smooth bounded upper zero domain.

## Audit boundary and outcome

The root read the submitted markdown in order and reconstructed every deduction below. The two independent helpers supplied separate checks of spherical identities and rough-set energy/topology. Their agreement is supporting review, not a mathematical premise. Previous verification labels, canonical claim state, and author summaries were not used as evidence.

The bounded energy helper left historical cutoff identification outside its subtask. The root resolved this by reading the explicitly cited cutoff definition and checking its formula directly. That subtask limitation is not an outstanding proof gap.

First unproved or false line in the submitted scoped proof: none detected.

First open arrow outside the declared scope: concrete-ball equal-data rigidity => uniqueness for an arbitrary admissible reference obstacle. This implication is neither proved nor claimed here. The general compact-source CLOSED question also remains outside this result; point, curve, and incomplete-sheet zeros remain unclassified.

No Lean build, proof-assistant axiom audit, numerical truncation, or numerical certificate was performed. No Git branch, frozen source, external workspace, or canonical control file was modified.

## Sequential statement checks

### Statement: hypotheses and scope

- k>0 and d in S^2 ensure real positive radial argument and |exp(ik x dot d)|=1.
- The chosen radius is a=1/k; c is arbitrary and the translation factor remains exp(ik c dot d).
- Zero-wall claim assumes a nonempty bounded smooth open Omega and c not on its boundary, but no connectedness assumptions.
- Physical claim is instantiated for bounded smooth sound-soft D with connected exterior; no size, symmetry, nesting, obstacle connectedness or multiplicity condition is introduced.
- Cutoff consequences concern the particular prior source with the stated exterior equality and support location; general CLOSED and general inverse uniqueness are outside scope.

Errors: none. Gaps: none.

### Section 1, equations (1)–(2): definition and alternating series

- Successive absolute j_l(1) terms have ratio 1/[2(m+1)(2l+2m+3)]<1 and tend to zero.
- Alternating-series lower bound first minus second is positive, while the full sum is strictly below the first term.
- Therefore 0<j_l(1)<1/(2l+1)!! for every l>=0; D_0=1 is compatible with (-1)!!=1.

Errors: none. Gaps: none.

### Section 1, equations (3)–(4): modulus and coefficient estimate

- The displayed positive finite identity has final coefficient (2l)!^2/[2^(2l)(l!)^2]=D_l^2.
- At x=1 this gives |h_l(1)|>=D_l>0, so all coefficients are defined.
- Each positive x^(-2m-2) term strictly decreases; hence |h_l(x)| strictly decreases on positive radii.
- (2l+1)/[(2l+1)!! D_l]=D_l^(-2), and strictness of the j_l bound yields |b_l|<D_l^(-2).

Errors: none. Gaps: none.

### Section 1, equation (5): finite outgoing formula bound

- For m=l-j, division by the final polynomial term yields (2x)^j/j! times product_(q=0)^(j-1)(l-q)/(2l-q).
- Every factor is <=1/2 because q>=0. For l=0 only j=0 occurs, so no zero denominator is used.
- The sum is <=sum_(j=0)^l x^j/j!<=exp(x), and the leading polynomial term is D_l x^(-l).
- Including the outside 1/x factor proves |h_l(x)|<=exp(x)D_l x^(-l-1) for all x>0.

Errors: none. Gaps: none.

### Section 1: full-series local convergence, Helmholtz and analyticity

- On any compact punctured annulus, the displayed majorant exp(kr_1)/[D_l(kr_0)^(l+1)] is uniform in angle.
- Its consecutive ratio is 1/[(2l+1)kr_0], tending to zero.
- Every finite sum solves Helmholtz since P_l is the zonal spherical harmonic of degree l and h_l its radial solution.
- Local uniform convergence implies distributional convergence, preserving the equation. Constant-coefficient elliptic regularity gives smooth real-analytic limit; interior estimates on slightly larger annuli give derivative convergence.

Errors: none. Gaps: none.

### Section 1: infinite-sum radiation, far field and exact ball cancellation

- For x=kr>=kR, the absolute sum of finite-polynomial terms is bounded by its value at kR, <=exp(kR)D_l/(kR)^l.
- After multiplication by |b_l|, the bound exp(kR)/[D_l(kR)^l] is summable with every fixed polynomial factor in l.
- Differentiating e^(ikr)/(kr) times the finite polynomial cancels ik; remaining factors have 1/r^2 and at most l+1 growth, summable by the preceding bound.
- The degree-zero polynomial coefficients give a uniformly convergent angular far-field amplitude; the terms of positive inverse-r degree give O(r^-2). Angular first derivatives are bounded by polynomial factors in l.
- Translation to the origin is valid using r=|x|-c dot xhat+O(|x|^-1), shifted directions differing by O(|x|^-1), and those angular derivative bounds.
- At r=a, the Rayleigh expansion has coefficients (2l+1)i^l j_l(1), exactly canceled by b_l h_l(1), with the required phase retained.
- U cannot be identically zero since its scattered part is O(1/|x|) while |p|=1; s itself has nonzero l=0 coefficient.

Errors: none. Gaps: none.

### Section 1: l=0,1,2 and complete l>=3 tail, equations (6)–(7)

- l=0: |b_0 h_0(x)|<=sin(1)/2 and sin(1)<101/120<17/20.
- l=1: |h_1(1)|=sqrt(2), |h_1(2)|=sqrt(5)/4, j_1(1)<1/3, giving sqrt(5)/(4sqrt(2))<2/5 since 125<128.
- l=2: |h_2(1)|=sqrt(13), |h_2(2)|=sqrt(37)/8, j_2(1)<1/15, giving sqrt(37)/(24sqrt(13))<3/40 since 59200<67392.
- For l>=3 the majorant is (e^2/2)2^(-l)/D_l. Its first summand before e^2/2 is 1/120, and consecutive ratios are <=1/14.
- The entire positive series is <=7/780; e<3 gives tail <21/520<1/20.
- The four upper bounds sum exactly to 19/20. Positive radial monotonicity transfers all bounds from x=2 to every x>=2.
- Since |p|=1, U cannot vanish there; the entire punctured zero set lies in the open ball E.

Errors: none. Gaps: none.

### Section 2, equations (8)–(9): positive Helmholtz function

- psi=sin(kr)/(kr) has a smooth even-power extension at c and solves Delta psi=-k^2 psi.
- Because 2<pi, psi is positive on a neighborhood of closed E and its reciprocal and first derivatives are bounded there.
- Expanding psi^2|grad(w/psi)|^2 and integrating the cross term for compact smooth complex w gives |grad w|^2+(Delta psi/psi)|w|^2 after integration.
- Density extends the identity to H1_0(E). Multiplication and division by psi preserve H1_0(E), not merely H1(E), by approximation.
- Zero energy implies w/psi has zero gradient, hence is constant on connected E; its zero trace forces the constant to vanish.

Errors: none. Gaps: none.

### Section 2: zero-extension lemma for rough V

- The hypotheses require bounded V with closure compact inside E; f smooth and Helmholtz on a neighborhood O of that closure; and f zero on every boundary point.
- A smooth cutoff supported in O yields a global smooth Lipschitz F agreeing with f near closed V.
- For points on different sides, the segment's first exit point q is on boundary V and F(q)=0; the global Lipschitz bound proves F 1_V is Lipschitz even if V is disconnected or irregular.
- The boundary is contained in finitely many compact C1 surfaces, so has 3-dimensional measure zero. Thus grad(F 1_V)=1_V grad f almost everywhere.
- Support is contained in closed V, a compact subset of E and O. Mollification gives membership in H1_0(E) and H1_0(O).
- The weak equation can be tested with conjugate w. The integral reduces to the energy of w because w and grad w vanish outside V almost everywhere; equation (9) gives w=0 and then f=0 on open V.

Errors: none. Gaps: none.

### Section 3: radial confinement and center outside closure Omega

- The compact smooth boundary avoids c, so (7) places every boundary point in open E; continuity and compactness give a strict positive margin.
- The maximum radius over compact closure Omega is attained on the boundary: an interior point of positive radius admits a short outward displacement, and c cannot maximize the radius of a nonempty open set.
- Thus closure Omega is compactly contained in E.
- If c is outside closure Omega, U is smooth Helmholtz on its neighborhood; the lemma makes U zero on nonempty open Omega.
- Real-analytic unique continuation on connected punctured R3 contradicts the incident-plus-outgoing behavior.

Errors: none. Gaps: none.

### Section 3: center in Omega; exclusion of excess and deficit

- V_plus=Omega minus closed B is open, compactly confined in E and uniformly separated from c by a.
- Its boundary is contained in boundary Omega union boundary B, and U vanishes on both; the zero-extension lemma and unique continuation imply V_plus is empty.
- An open subset of closed B cannot contain a sphere point without containing points outside closed B; hence Omega is contained in open B.
- If proper, choose y in B minus Omega. If y is outside closed Omega it is in V_minus; if y is on the smooth boundary, the local one-sided domain property supplies exterior points within B. Thus V_minus=B minus closed Omega is nonempty.
- Since c is interior to Omega, closed V_minus stays positively separated from c. Its boundary lies in the two zero walls and its closure stays compact in E; the same lemma contradicts nonempty open V_minus.
- The excluded c-on-boundary alternative is an explicit hypothesis. Multiple components and holes require no additional argument.

Errors: none. Gaps: none.

### Section 4.1: Rellich, punctured exterior and boundary traces

- The difference of scattered fields is outgoing Helmholtz outside a sufficiently large ball and has zero full complex far field, so Rellich yields equality there.
- G_D is open and connected by hypothesis, hence polygonally path connected. If c belongs to it, paths through c can be detoured inside a small punctured ball lying in G_D; deleting c preserves connectedness in dimension 3.
- Both fields solve Helmholtz on G_D minus {c}; unique continuation proves (10). No continuation through obstacle material or across c is used.
- At each boundary point distinct from c, U is analytic in a full neighborhood. Smooth up-to-boundary regularity of U_D and its zero Dirichlet trace make U vanish at that point.
- Every such point is in E by (7); c itself is also in E if it belongs to the boundary. The compact boundary therefore has a strict radial margin even if zeros approach c.
- The same radial-maximum argument puts all of closed D compactly inside E, deriving rather than assuming a size bound.

Errors: none. Gaps: none.

### Section 4.2: no part of D outside B

- V_plus=D minus closed B is separated from c and has closure compact inside E by (11).
- Boundary points lie on the two smooth original walls and have U=0; boundary D points in this set are never c since r>=a.
- The rough-set lemma gives an open zero set if V_plus is nonempty, contradicting unique continuation.
- Therefore V_plus is empty and openness gives D subset B, valid for each possible location of c relative to D.

Errors: none. Gaps: none.

### Section 4.3: physical zero extensions and H1_0(G_D) test

- Proper smooth D subset B leaves nonempty open V_minus=B minus closed D by the one-sided boundary argument.
- U_D is smooth up to every compact exterior collar; extending its zero Dirichlet trace by zero into D is locally Lipschitz with locally bounded first derivatives.
- Every point of boundary B is either on boundary D or in G_D (it cannot be in open D subset B). In the latter case it is distinct from c and (10) supplies U_D=U=0. Thus F vanishes on boundary B.
- Cutting this F to B and extending by zero produces compactly supported Lipschitz w in H1_0(E), with w=U_D and grad w=grad U_D on V_minus and zero almost everywhere elsewhere.
- For exterior x near boundary D, zero trace and Lipschitz continuity give |w(x)|<=C dist(x,boundary D). A compact smooth boundary has an exterior collar of volume O(epsilon).
- The distance cutoff gradient is O(1/epsilon); multiplied by w=O(epsilon), it is uniformly bounded. Both gradient error terms have squared L2 norm O(epsilon), while the value error also tends to zero.
- For each fixed collar cutoff the support is compact and separated from boundary D, permitting mollification in G_D. Hence w restricted to G_D belongs to H1_0(G_D); no trace statement on V_minus is needed.
- The physical weak Helmholtz equation tested with conjugate w has exactly the zero energy in E. Equation (9) makes w=0, so U_D vanishes on open V_minus.
- Connectedness of the physical exterior gives U_D identically zero there, contradicting U_D=p+O(1/|x|). The argument remains valid at c on boundary D because only the physical field is extended in this step.

Errors: none. Gaps: none.

### Section 5 and appended RESUME: exact cutoff-source connection

- Independently read the explicitly referenced frozen cap construction (c014_halfspace_test/STATEMENT.md and PROOF.md Section 3), without using its claimed status as evidence.
- It specifies chi=0 for r<=a/8 and chi=1 for r>=a/4, smooth and flat at both endpoints; w=chi s and g=-(Delta+k^2)w.
- The denominator in its eta cutoff never vanishes; w is smooth across the center because it is zero on a neighborhood. The product-rule source is smooth and supported in a/8<=r<=a/4.
- For c=(H-a/2)d, the source height is at most H-a/4. For x dot d>=H one has r>=a/2>a/4, so the cutoff scattered field equals s and its total field equals U throughout the closed upper half-space.
- Outside a compact ball w=s, so outgoingness and the complete far field agree exactly. w=Phi_k*g follows by subtracting the two outgoing solutions and entire outgoing uniqueness; no transition-annulus equality with U is used.
- The cap lies at r=a, so the cutoff leaves its exact zero trace intact. This independently verifies only the needed construction, not unrelated claims in the old package.
- An upper smooth nonempty bounded zero domain has its closure away from c; Section 3 excludes it. If 'above' allows boundary points on the plane, the same equality holds there.
- An equal-data lower physical obstacle would equal the original ball by Section 4; that ball reaches height H+a/2, so cannot lie wholly below H.

Errors: none. Gaps: none.

### Section 6; SOURCES.md; RESUME.md; original admissibility and unused assumptions

- Read the explicitly named ORIGINAL_PROBLEM.md input at continuation_014/inputs. Its admissible class is exactly bounded open smooth D with connected exterior, allowing disconnected D and boundary; fixed k,d and coefficient-one incidence and full complex far field match Section 4.
- SOURCES lists DLMF mathematical identities and a comparison with Ikehata, not a hidden substitute for the direct H1 proof. Source matching is completed separately.
- The historical execution statements about author-side work are not mathematical premises, and this fresh independent audit does not rewrite them.
- RESUME consistently states three scoped conclusions and does not equate the cutoff field with the punctured continuation inside the transition shell.
- No arbitrary-obstacle global uniqueness, general CLOSED resolution, classification of all lower-dimensional zeros, numerical certificate, Lean build, or formal axiom audit is claimed.
- k>0, real unit d and coefficient-one incidence enter the radial estimates and nonvanishing plane amplitude; smoothness enters one-sided topology and boundary regularity; connected exterior is used in physical continuation. No stated needed hypothesis has been silently dropped or newly imposed.

Errors: none. Gaps: none.

## Reference checks

The full stated references were queried through arXiv theorem search first. Nonmatching results were discarded; the built-in web fallback and primary equations/theorem contexts supplied the matches. A search miss was not classified as a false theorem. See reference_checks.jsonl and spherical_audit/REFERENCE_AUDIT.json for source-specific hypotheses.

- Sections 1,3,4: interior regularity and analytic unique continuation: matched_and_applicable. Sources: https://arxiv.org/pdf/2206.04954, https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf.
- Sections 1 and 4.1: Rellich lemma and exterior uniqueness: matched_and_applicable. Sources: https://ems.press/content/serial-article-files/47246, https://arxiv.org/pdf/2201.09721, https://arxiv.org/html/1912.05139.
- Sections 4.1 and 4.3: smooth exterior Dirichlet regularity: matched_and_applicable. Sources: https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf.
- SOURCES.md: Ikehata comparison and exact assumption boundary: comparison_accurate_not_a_hidden_dependency. Sources: https://arxiv.org/html/1912.05139.
- Section 5: entire outgoing uniqueness in the explicitly cited cutoff construction: verified_by_instantiation_and_short_derivation. Sources: https://ems.press/content/serial-article-files/47246.
- Section 1, equation (2): spherical j_l power series: matched_and_applicable. Sources: https://dlmf.nist.gov/10.53.E1.
- Section 1, equation (3): exact positive Hankel modulus identity: matched_and_applicable. Sources: https://dlmf.nist.gov/10.49.E17, https://dlmf.nist.gov/10.49.E18.
- Section 1, equation (5) and radiation: outgoing finite formula: matched_and_applicable. Sources: https://dlmf.nist.gov/10.49.E1, https://dlmf.nist.gov/10.49.E6.
- Section 1: Rayleigh expansion and normalized sphere cancellation: matched_and_applicable. Sources: https://dlmf.nist.gov/10.60.E7.

## Reproducibility

Read the submitted Statement, Proof, SOURCES and RESUME in the native prompt.md; then follow the numbered deductions in the run memory (../../memory/20260909T141218Z_7489759620f7/statement_checks.jsonl). Check every formula against the primary source links in ../../memory/20260909T141218Z_7489759620f7/reference_checks.jsonl. The needed local definitions are ../c014_halfspace_test/STATEMENT.md and its PROOF.md Section 3, and ../../continuation_014/inputs/ORIGINAL_PROBLEM.md, with paths measured from the verification workspace. These are read-only source references, not prior verdict evidence.

The computations are exact analytic inequalities recorded step by step; there is no computational mathematical claim requiring executable code. reference_searches/root_arxiv_raw.json contains actual root retrieval responses; the helper's REFERENCE_AUDIT.json explicitly labels its metadata as reconstructed. verification.json is written by the native output tool after schema validation. CHECKSUMS.sha256 records SHA-256 hashes of this lane's files and run memory. It excludes itself and the native runner's live log.md, which may continue to receive entries after the agent returns. The live log is preserved in place.
