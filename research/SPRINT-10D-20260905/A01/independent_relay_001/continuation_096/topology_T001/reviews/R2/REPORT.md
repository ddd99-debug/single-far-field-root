# R2 independent nonauthor audit

Final T/P/G/F assessment, now bound to revised submission03_TP_repaired: **CORRECT**. See `TP_REVISED_ADDENDUM.md` for the exact revised hashes and independently checked changes. The reconstruction below preserves the original submission01 review and remains applicable to the unchanged core proof.

Separate assessment for frozen submission02_SC, including its separate limit L: **CORRECT**. The independently reconstructed SC chain is in `SC_REPORT.md`; its assessment is not a premise of the T/P assessment.

This is a scoped mathematical review, not verification-service acceptance or original-target acceptance. CB=UNRESOLVED and SC=UNRESOLVED. There is no claim of worldwide novelty. The review task is complete; the broader research terminal verdict is **CHECKPOINT**.

## Role, independence, and exact binding

Role R2, fresh NONAUTHOR reviewer 2, RH_MODE=AUDIT_RH, without Lean. Required/requested role specification: gpt-6-astra / ultra, fork none. Backend model identity is not independently observable from this context; no contrary identity or configuration change is asserted. No model, reviewer, or verifier was spawned. No R1, author verdict, previous verifier response, or consensus was read. No old project result was used as a premise. Direct filesystem writes were confined to `reviews/R2/`; expressly authorized native memory appends identify role R2. No Git, Goal, device B, installation, configuration, service, or outside-workspace file operation was performed.

The exact input statement and proof were copied without alteration to `frozen/`. SHA256 values, independently recomputed and matching BINDING.json:

| Input | SHA256 |
|---|---|
| submission01/STATEMENT.md | cc37a3f4b593dc5b3d3a39dfec53a6cd6b0635781a7954e36f55d693f8102cb9 |
| submission01/PROOF.md | d9a1ea3c3e4dd1cff95aa9085fda5205d2c9b29405167793c9505fd17c0c199a |
| submission01/BINDING.json | c594165647db3ea757b95b2236d27b39f4c0a90706a99e61573474ba47ae3aaa |

Line numbers below refer to the frozen submission01 PROOF.md. `INPUT_BINDINGS.json` additionally records the hashes and sizes of the consulted source files. `CHECKSUMS.sha256` binds the review artifacts.

## Exact hypotheses and conclusion audited

The objects are nonempty bounded connected open materials in R3 with smooth one-sided C-infinity boundaries and connected own exteriors. The incident field is the original p=exp(ik d.x), k>0 and |d|=1, with coefficient one. Each actual total field solves Helmholtz on its whole own exterior, has zero trace on its entire physical material boundary, and has an outgoing scattered field in the stipulated 1/(4pi r) normalization. Entire complex far fields are compared.

T requires nesting and a common relatively open wall patch and concludes equality of the materials from equality of those far fields. P adds proper nesting, equality of material near and outside a transverse partition sphere, and connected Lipschitz interior and exterior fluid partitions. It concludes emptiness of the full physical Cauchy-relation intersection, with all Dirichlet resonances retained. G classifies the stated smooth SC category and the finite tree of ball/torus handles. F supplies actual fixed-positive-radius SC and CB applications. Neither general single-plane uniqueness nor a legal original-target counterpair is asserted.

## Independent reconstruction of T

### 1. Global boundary connectivity is available

For M=closure(D), N=S3 minus D, use the two-sided smooth collar of the material wall to make an open cover of S3 retracting to M and N, with intersection retracting to the wall. Compactness and the manifold condition ensure finitely many components. If b is the number of boundary components and c the number of components of N, the low-degree Mayer-Vietoris sequence gives

    0 -> Z^b -> Z + Z^c -> Z -> 0.

Here H1(S3)=0 and H0(M)=Z. Thus b=c. Adding infinity does not change the connectedness of an exterior, and deleting one interior point from a connected 3-manifold does not disconnect it: paths can be rerouted inside a punctured coordinate ball. Thus a connected material with connected exterior has connected boundary. This is a global argument; it does not infer connectedness from the visible common patch.

### 2. A proper shared-wall transition exists

Put S_j=boundary(D_j), E=int_{S1}(S1 intersection S2). If closure(E)=S1, closedness of S2 gives S1 subset S2. Inclusion between these embedded surfaces is locally open (in local tangent graph coordinates, or by invariance of domain); compactness makes the image closed. Connectedness of S2 forces S1=S2. D1 is then open and relatively closed in connected D2, because its relative boundary is empty, hence D1=D2.

For a distinct nested pair, F1=closure(E) is consequently nonempty, proper, and closed in connected S1. At a boundary point of F1, the boundaries have the same tangent plane: restrict an outward defining function of D2 to S1; its maximum is zero. Nesting fixes the common outward orientation. The implicit function theorem in an embedded normal collar of S1 writes S2 as t=h(y), with smooth h>=0 and S1 given by t=0. The interior of the local zero set is precisely the local common open wall. The chart contains both common-wall interior and points outside its closure. No analytic boundary hypothesis is introduced.

### 3. The normal segments are real fluid segments

All outgoing spherical harmonic coefficients of U1-U2 vanish when the complete far fields agree. Specifically, a_lm=c_lm h_l^(1)(kr), with far-field coefficient 4pi(-i)^(l+1)c_lm/k. This uses every l and m, not a finite or axisymmetric subsystem. Analytic continuation along connected G2 gives U1=U2 throughout G2.

In the chart, t>0 is genuinely inside G1 for a uniformly small collar, so 0<t<h(y) is a fluid segment for U1, even though it is material for D2. At t=h(y)>0, equality approached from G2 and the actual D2 Dirichlet condition imply v(y,h(y))=0, where v=U1 composed with the normal chart. Also v(y,0)=0. Smooth homogeneous Dirichlet boundary regularity for U1 yields a uniform bound for v_tt on a smaller compact half-chart. Taylor's integral remainder gives

    0 = h g + h^2 integral_0^1 (1-s) v_tt(y,s h) ds,
    |g(y)| <= C h(y) when h(y)>0,

where g=v_t(y,0). No comparison-domain Lipschitz condition is needed; regularity is used on the smooth actual exterior G1.

### 4. The selected tangent ball resolves the flat-contact issue

Let F=closure_V(int_V{h=0}). Choose q outside F sufficiently close to the local transition that its nearest point p in F and its closed distance ball remain in the chart. B(q,dist(q,F)) is disjoint from F. The set {h>0} is dense in this ball; otherwise an open subball of zeros would lie in int{h=0}, a contradiction. Thus continuity extends |g|<=Ch throughout the ball.

Every derivative of h at p is zero, since p is approached by interior zero points. For every N, h(y)=O(|y-p|^N). With e=q-p, every ray p+t v satisfying e.v>0 lies in the distance ball for small t>0. Thus g(p+t v)=O(t^N) for all N on this open set of directions. If g had a least nonzero Taylor polynomial, that homogeneous polynomial would vanish on an open half-space of directions and hence identically. All g jets vanish. This argument selects p; it does not presume a cone of positivity at an arbitrary cusp tip, nor confuse the full zero set with the closure of its interior.

### 5. Boundary regularity and all mixed jets

Flattening the smooth boundary and using tangential difference quotients gives local Sobolev regularity of every order for homogeneous smooth Dirichlet data; ellipticity solves for the missing normal derivatives. Hence v is smooth up to this wall. In normal coordinates the metric has no tangential-normal block, and

    partial_t(J partial_t v)
      + partial_alpha(J G^{alpha beta} partial_beta v) + k^2 J v = 0.

All tangential derivatives of v(y,0) vanish. All tangential derivatives of v_t at p vanish by the preceding step. Solving the equation for v_tt and differentiating, induction on the number of normal derivatives gives every mixed jet at (p,0) equal to zero. Coefficient derivatives never introduce a derivative of v with as many normal derivatives as the one being solved for. Thus no finite-order regularity or finite-jet surrogate is substituted.

### 6. Four-dimensional lift, weak reflection, and exact GL86 application

Define W(y,t,z)=exp(kz)v(y,t). It solves the potential-free divergence equation in four real dimensions with

    A4 = diag(J G^{-1}, J, J).

The z derivative contributes +k^2 J W, so the sign is correct for the original Helmholtz equation. The original boundary condition is still W=0 at t=0. Extend W oddly in t and every displayed coefficient block evenly. Smoothness on the closed half-chart gives real symmetric Lipschitz coefficients after reflection, uniformly positive definite on a sufficiently small full ball. There are no tangential-normal cross terms. Odd W has matching zero traces; its t-conormal is even. Equivalently, testing on the full ball reduces on t>0 to testing against phi(y,t,z)-phi(y,-t,z), which has zero trace at t=0. This proves the reflected equation weakly without a surface source.

The complete flat jet gives pointwise decay of arbitrary order on both sides; integration gives infinite-order L2 decay in dimension four. GL86 Theorem 1.2(i), assumptions (1.1)-(1.3), applies separately to real and imaginary parts: connected open domain in R^n, n>=3; real symmetric uniformly elliptic Lipschitz A; H1_loc weak solution of div(A grad w)=0; infinite-order L2 vanishing at an interior point. There is no unaccounted lower-order term. A small coordinate ball can be rescaled to the source's local normalization. Both parts vanish near p.

Interior analytic continuation on connected G1 now gives U1=0 everywhere. Then s1=-p, impossible since s1=O(1/r) and |p|=1 along real rays. This establishes T for the exact stated hypotheses, including nonanalytic smooth seams and any interior resonances.

## Independent reconstruction of the true-port theorem P

### Energy traces and the edge

V_j consists of H1 functions on the actual interior fluid domain whose trace vanishes on all its material wall. The quotient trace space X=Tr_S V_j has kernel H1_0(Omega_j). Transverse smooth walls give Lipschitz partition boundaries, so the full trace map and a bounded lift are available. A boundary edge chart is bi-Lipschitz to two half-planes meeting along a line. For the extension by zero from the port to the wall, the cross part of the H^(1/2) seminorm has kernel integral

    integral_{opposite half-plane} |x-y|^(-3) dy comparable to 1/dist(x,Gamma).

Thus X is exactly H00^(1/2)(S), with the additional integral |v|^2/dist(x,Gamma). The same calculation on the partition sphere proves that extending v by zero onto the material cap is an H^(1/2) whole-sphere trace. A constant nonzero port trace up to the edge fails this condition. The two interior domains and exterior collar have the same trace set, with equivalent norms, because their edge geometry is transverse and they share the material collar. No multiplication by a discontinuous indicator on an arbitrary H^(1/2) function is used.

### All resonant modes and compatibility conditions

For a_j(u,w)=integral(grad u.grad conjugate(w)-k^2 u conjugate(w)), the full relation uses the weak conormal against a lift of X. Lift independence follows because differences of lifts belong to H1_0. Let H_j be the whole Dirichlet kernel and N_j its port conormal. Writing u=R_j v+z reduces the equation to a coercive-plus-compact Dirichlet form, giving exactly

    dom C_j = {v: <N_j h,v>=0 for every h in H_j},
    C_j(v) = Lambda_j^reg v + N_j H_j.

The annihilation condition has the correct complex conjugation: it is equivalent to a_j(R_j v,h)=0 because k^2 is real. Orthogonality to H_j picks the stated regular representative. All kernel multiplicities and all compatibility functionals remain. N_j is injective: if a Dirichlet eigenfunction has zero conormal on the open interior of S, zero extension across that smooth patch solves Helmholtz, and local Cauchy uniqueness plus connectedness forces the eigenfunction to vanish. Resonances therefore cannot be discarded as invisible modes.

### Exterior response, load, and outgoing modes

The exterior relation is affine because its witnesses have the fixed incident plane p. Decompose its solution as b_p+z_v, with b_p zero on the whole exterior boundary and b_p-p outgoing, and z_v outgoing with trace v on S and zero on every real exterior wall. The load eta_p is consequently fixed by p and the complete remote geometry. It cannot be zero: zero Cauchy data for b_p on an interior patch of S would force b_p=0, contradicting its unit-plane behavior at infinity.

The exterior variational justification is valid at all positive real k. On a containing sphere the outgoing multiplier k h_l^(1)'(kR)/h_l^(1)(kR) has no pole, by the j_l,y_l Wronskian. Its difference from -(l+1)/R is O(1/(l+1)), hence compact between the appropriate half-order trace spaces. Coercivity after a volume shift, compactness, and outgoing uniqueness give the Fredholm inverse for the fixed geometry. The outgoing flux and material-outward/exterior-outward normal choices give

    Im <Lambda_E^+ v,v> = -k ||f_{z_v}||^2/(16 pi^2).

There is no restricted azimuth or degree in this construction. Only scattered remainders and z_v are outgoing; the total incident-plus-scattered field is not required to be outgoing.

### H1 gluing and conormal cancellation

Given (v,eta) in E_p and (v,-eta) in both C_j, extend each interior witness by zero through its material inside the partition ball. Its zero material trace gives H1 membership on the ball. Do the same on the exterior collar. Across the whole sphere their traces are v on the actual fluid port and zero on the material cap, and belong to H^(1/2). Whole-sphere H1 gluing therefore cancels first-derivative interface terms. This is valid at the edge as well as away from it.

For the Helmholtz equation take a compactly supported smooth test in G_j. Its restriction to the port is supported away from the edge, since that edge is part of the true material boundary. Interior and exterior weak Green formulas contribute -eta and +eta, so the interface terms cancel. No assertion that the zero extension solves Helmholtz inside material is made. Real wall conormal distributions are not deleted; all real walls retain their zero traces. The resulting actual field is p plus an outgoing remainder on its entire exterior and is unique. Its common exterior part gives identical complete far fields.

Conversely, identical complete far fields imply equality on the connected common exterior partition E. Restrictions of the actual fields give the quotient trace v and both opposite conormals, including every resonant contribution. Thus the relation system is exactly equivalent to actual same-data fields. T makes that system empty for the proper nested pair. Equivalent variable elimination or a parameter change preserving the hypotheses cannot alter emptiness.

## G and F: topology and finite geometry, independently checked

For SC, the inward collar identifies the homotopy types of the material and its compact closure. Simple connectivity gives H1=0. Poincare-Lefschetz duality and the pair cohomology sequence give H1 of each boundary surface zero; orientable closed-surface classification makes every boundary component a sphere. Boundary connectivity gives one sphere. Smooth embedded Schoenflies then identifies its bounded side with a smooth ball. This does not use the false converse H1=0 implies simple connectivity. A solid torus retracts onto its core circle and is a CB example outside SC.

Attaching positive-radius handles according to a tree takes boundary connected sums. The overlap across each connecting handle is contractible, so van Kampen takes free products: m solid-torus nodes give F_m and ball nodes contribute nothing. Boundary genera add to m, and the handle decomposition has one 0-handle and m 1-handles. All are CB; precisely m=0 are SC. Knotting of the embedding does not invalidate the abstract handlebody classification or connectedness of the complement.

For the profile family, M>=max(s,1), is constant for s<=3/4, and equals s for s>=5/4. P is 1 for s<=5/4, equals s for s>=2, and lies between 1 and s in between. For sufficiently small fixed epsilon, the smoothing zones near the two distinct northern poles are disjoint. Where f1 is modified, the outer sphere radius is separated from zero; farther up f1=epsilon<=f2. Thus the materials are nested. The unchanged lower spherical poles are smooth despite the axial radius graph's square-root coordinate singularity; the material surfaces there are the original spheres.

Both materials agree on a positive-length cylinder through the partition sphere, giving both a common open physical wall and a transverse true port. The intersection curve has radius epsilon, with transverse cylinder and sphere normals. The fluid interior is connected by radial escape from the axial material and passage around its lower end. For the outer domain, adding the common truncated connector and remote ball or torus to the partition ball gives a ball or genus-one handlebody with connected boundary; the corner can be smoothed without changing the complement's connectivity. Thus the assumed connected Lipschitz partition domains are realized. The remote torus arc attaches through a transverse disk, and all roundings can be performed in disjoint small neighborhoods at positive epsilon.

Joining the central node to the remote ball gives a ball; joining it to the remote solid torus gives genus one. The equatorial point at radius (a+b)/2 lies strictly in D2 and strictly outside closure(D1), for every admissible fixed positive epsilon. No eigenvalue placement is needed. The comparison cusp is not used as a Lipschitz domain. Every connector, cap, and rounded surface is an actual sound-soft wall.

## Primary-source checks

* GL86, DOI 10.1512/iumj.1986.35.35015: original pp.245-246 assumptions, definition (1.7), and Theorem 1.2(i) checked against page images, not merely OCR. Sections 2-3 were read for the modified-frequency proof, doubling, and iteration to infinite-order uniqueness; pp.254-257 were rendered locally to resolve OCR loss. The relevant proof has no potential term and no analyticity assumption on coefficients. The metric reduction in Theorem 2.2 and iteration (3.6)-(3.7) support exactly the use above.
* Hatcher, Algebraic Topology: Theorem 1.20 and its loop-factorization/homotopy proof; Mayer-Vietoris pp.149-150 and its short exact chain sequence. The collar cover meets their open-cover hypotheses. The tree-handle overlaps are contractible, so the overlap relations in van Kampen vanish.
* Hatcher, Notes on Basic 3-Manifold Topology: the explicit C-infinity convention, Theorem 1.1, and the reverse-surgery/ball-attachment proof including Lemma 1.3. The category is smooth embedded spheres; no wild sphere is involved.
* arXiv:1110.5961, Lemma 2.3 and its full proof: the statement is for compact connected orientable 3-manifolds, not only Milnor fibers. The cohomology and duality hypotheses are satisfied.
* arXiv:1403.3167, Section 2, Proposition 4.1, relation (4.1), and Lemma 4.2, with their proofs: bounded Lipschitz domain, real L-infinity potential, weak conormal, full-boundary Dirichlet kernel annihilator and multivalued part. The partial-port result was separately reconstructed by the variational lift argument; this full-boundary theorem is not incorrectly restricted by a port indicator.

## Original-submission precision notes and limitations

The precision issues below are preserved as part of the original review record. The repaired freeze expressly resolves them, and also corrects the displayed trace quantity to the squared quotient norm; see the final addendum.

1. P's exterior witness notation H1_loc(E) is shorthand in an explicitly energy-trace discussion. For complete notational clarity it should say H1(E intersection B_R) for each sufficiently large finite R, or H1 locally up to the finite boundary. The weak trace/conormal and collar-lift definitions already require this class. This review does not admit arbitrary infinite-energy singular fields at the edge under that shorthand.
2. The geometry sentence localizing departures from spherical profiles near the segment K should be read as a claim about the central comparison shell. As a literal statement about the complete global materials versus two isolated balls it would be false, since the remote nodes and common long tube are far from K. The actual needed claim is D2 minus closure(D1) lies in the spherical shell and agrees with that shell away from a C epsilon neighborhood of K. It follows directly from the displayed profiles and the identical outer completion. No scoped T/P/G/F conclusion depends on the overbroad literal wording.
3. G's phrase about CB and SC should be punctuated to make explicit: CB for all m; SC exactly for m=0. This is also what its proof establishes.

These are precision edits, not a missing mathematical arrow in the scoped carrying theorem. No first unsupported implication was found in T/P/G/F under its stated physical energy semantics. The first open research arrow is **extension beyond the nested shared-open-wall class to exact original-plane matching or a general obstruction**. No hypothesis weakening, arbitrary port load, lost resonance, discarded wall, finite-mode closure, or zero-radius endpoint is accepted by this review.

## Reproduction

Rehash the frozen files and compare with the table, then follow the six T steps, the four P steps, and the G/F geometry checks above. Source statements and relevant proof passages are located as specified. The source PDF render commands and nonmathematical tool issues are in `OPERATIONS.md`. There is no numerical evidence or executable computation offered as a theorem. Do not promote the original CB/SC targets on the basis of this audit.
