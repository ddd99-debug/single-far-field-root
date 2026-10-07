# Independent verification: scalar screen sign monodromy

Run: 20260908T133747Z_4565b5c95236

Terminal verdict: PROVED

Scope: the supplied auxiliary screen theorem only. Proof verdict: correct.

RH_MODE=AUDIT_RH. Allowed history: user-supplied Statement/Proof, audit instructions and required verification skills, and the cited primary mathematical source. No author-side verdict or canonical state was used as mathematical evidence. The local PDE helper inherited the required gpt-6-astra / ultra pair and reviewed only the supplied proof, conditional on the field lemma.

## Statement and hypotheses

# Scalar sign monodromy for a sound-soft planar screen

Fix the original k>0 and d in S^2 and p(x)=exp(ikx dot d). Choose a unit normal nu perpendicular to d and a>0. Let Gamma={x:x dot nu=0, |x|<a}, Sigma=closure(Gamma), C=boundary(Gamma) in that plane, and E=R^3 minus Sigma. There exists a scattered field v on E, solving Helmholtz, satisfying the outgoing Sommerfeld condition, and with finite H^1 energy in E intersect every bounded ball, such that the total field U=p+v has zero Dirichlet traces on both faces of Gamma.

The field can be specified exactly as v=S_pot phi, where phi is the unique element of tilde H^(-1/2)(Gamma) satisfying the bounded coercive single-layer integral equation S_k phi=-p|Gamma. Here S_pot uses the outgoing kernel exp(ik|x-y|)/(4pi|x-y|), and S_k is its common trace. The space tilde H^(-1/2)(Gamma) is the closure of C_c^infinity(Gamma) in H^(-1/2) of the whole supporting plane.

This nonzero U is even under reflection R(x)=x-2(x dot nu)nu. Its analytic germ from either side of each interior point of Gamma continues across the plane as minus the actual germ on the other side. For any unit e perpendicular to nu and any 0<epsilon<a, continuation along gamma(t)=(a+epsilon cos t)e+epsilon sin t nu, 0<=t<=2pi, returns the germ -U at the same base point. A second traversal returns U. The two germs are distinct. On the exterior of a containing ball, the returned total branch has the form -p-v, with incident coefficient -1 and outgoing part -v. Relative to the original coefficient-one incidence, its scattered remainder -2p-v is not outgoing.

Thus a local sound-soft trace condition, even with a fixed-plane incoming wave and an outgoing initial scattered field, does not force scalar analytic-continuation monodromy to be trivial. The local conserved current Im(conjugate(U) grad U) is identical for U and -U, so it cannot distinguish these two branches.

This is an exact auxiliary screen theorem. The zero-thickness disk with an edge is not an admissible bounded open C-infinity one-sided obstacle. The returned branch fails the original incidence normalization, and no distinct admissible physical equal-data pair is asserted. The original uniqueness/counterexample problem remains unchanged.

## Dependencies

The external mathematical dependency is Chandler-Wilde and Hewett, arXiv:1407.6863v2, especially Sections 2.1-2.3, Theorems 1.6, 1.7, 3.1 and Lemma 4.1. The exact imported statements are preserved in the input prompt and reference-check records. Standard functional analysis and PDE inputs are complex Lax--Milgram, the trace characterization and density of H1_0 on a Lipschitz half-ball, Weyl's lemma, and analyticity of harmonic functions. Their hypotheses are verified below.

[Primary source](https://arxiv.org/pdf/1407.6863v2). A fresh copy is saved in sources/1407.6863v2.pdf, with text extraction and rendered pages 11, 12 and 16. The original relative source path was unavailable from this audit directory; this caused no remaining evidence limitation.

## Sequential proof audit

### 1. Statement: hypotheses and scope

- Hypothesis: k is fixed, real and positive; d is a fixed unit vector; p(x)=exp(ik x·d) has coefficient one.
- Hypothesis: nu is a unit vector perpendicular to d; a>0; Gamma is the open planar radius-a disk, Sigma its closure, C its circular edge; E=R^3\Sigma.
- Hypothesis: For the stated loop, e is any unit in the plane and 0<epsilon<a.
- Hypothesis: The conclusion is confined to an auxiliary two-sided screen, not an admissible smooth three-dimensional obstacle or an equal-data pair.

1. A unit normal perpendicular to the fixed unit d exists; choosing it changes geometry, not incidence.
2. k>0 is needed for the weighted norms, outgoing kernel, and the final incoming-ray contradiction.
3. nu·d=0 is used exactly in reflection-evenness.
4. a>0 and 0<epsilon<a ensure the prescribed plane intersections are respectively outside and strictly inside the screen.
5. Coefficient one and |p|=1 supply nonvanishing and the normalization failure.

Final finding: no critical errors or gaps. All provisional source obligations were subsequently discharged.

### 2. Source definitions and exact imported statements



1. The given Fourier normalization is unitary on R^2, so the Sobolev norm and multiplier normalization are consistent.
2. For fixed k>0 the k-weighted norms are equivalent to the usual Sobolev norms, and X is a closed Hilbert subspace.
3. Closure of test functions implies support contained in Sigma, by continuity of distributions against tests off Sigma; the proof does not assert an unjustified converse.
4. The quotient restriction definition yields the stated duality: the annihilator of tilde H^(-1/2)(Gamma) consists of H^(1/2)(R^2) functions vanishing as restrictions on Gamma.
5. With the pairing linear first and antilinear second, a(phi,psi) and the right-hand side have the convention required for complex Lax--Milgram.
6. On |xi|<k, i/Z is positive imaginary; on |xi|>k, i/Z is positive real. Multiplication by exp(-i*pi/4) gives real factor 1/sqrt(2) for each.
7. For k>0, 1/sqrt(abs(k^2-|xi|^2)) >= 1/sqrt(k^2+|xi|^2). The singularity at the circle is locally integrable for smooth densities.
8. Continuity of a and density extend the rotated-real coercivity inequality (RC) to X without claiming a separate unproved singular-integral identity for arbitrary X.
9. The remaining primary-source obligations are the exact spaces, mapping/traces, continuity theorem, and Fourier representation.

Final finding: no critical errors or gaps. All provisional source obligations were subsequently discharged.

### 3. lem:exact-screen-field



1. A smooth compactly supported cutoff equal to one near the compact disk turns the planar incident wave into an H^(1/2)(R^2) extension, so the quotient trace belongs to H^(1/2)(Gamma).
2. Duality makes psi -> <-p,psi> a bounded antilinear functional on X.
3. SL continuity bounds b=exp(-i*pi/4)a; (RC) is exactly Re b(phi,phi)>=alpha||phi||^2, not merely a modulus estimate.
4. Lax--Milgram yields one and only one phi in X; cancellation of the nonzero phase and separating duality give S_k phi=-p|Gamma.
5. Conditional on the cited mapping/traces, v solves Helmholtz, has the asserted bounded-region H1 energy and outgoingness, and U has both traces zero. Smooth p itself needs only local H1.
6. A compactly supported distribution has finite order on a fixed compact cutoff. The far-field kernel expansion holds uniformly in theta and with every required finite y derivative, permitting distribution pairing.
7. The same expansion after (partial_r-ik) gives O(r^-2), uniformly in theta. Thus v=exp(ikr)F(theta)/r+O(r^-2), and F is bounded on the sphere.

Final finding: no critical errors or gaps. All provisional source obligations were subsequently discharged.

### 4. lem:reflection-evenness



1. For y in the plane, the distance identity holds as an identity of the kernel and all tangential y derivatives; pairing against any phi in X preserves it.
2. The unchanged plane wave satisfies p(Rx)=p(x) because nu·d=0.
3. Adding gives evenness on all E; no symmetry or pointwise regularity of phi is needed.

Final finding: no critical errors or gaps. All provisional source obligations were subsequently discharged.

### 5. lem:odd-continuation-through-the-dirichlet-face



1. A sufficiently small ball centered at any interior disk point has its whole planar section in Gamma and misses the edge.
2. Finite bounded-region H1 energy gives U|B_+ in H1(B_+); the trace is zero on the flat portion.
3. Odd extension of a zero-trace H1 function across the flat disk lies in H1(B). The two traces agree and equal zero.
4. Reflection of the lower weak integral, including the gradient reflection matrix, produces the upper test eta(x)-eta(Rx) with no sign error.
5. This upper test vanishes on the flat disk and near the curved boundary; the Lipschitz half-ball trace characterization puts it in H1_0(B_+). Density allows the interior distributional Helmholtz equation to be used.
6. For h(x,s)=exp(ks)V(x), Delta_(x,s)h=exp(ks)(Delta_x V+k^2 V)=0 in distributions. Weyl regularity and harmonic real analyticity apply separately to real and imaginary parts.
7. The analytic V agrees with the original solution on the upper open half-ball. Evenness gives V=-U on the lower half; exchanging sides gives the converse.

Final finding: no critical errors or gaps. All provisional source obligations were subsequently discharged.

### 6. lem:sign-return-along-the-meridian



1. The only plane intersections in [0,2pi] are 0,pi,2pi; the radius coordinate is a+epsilon at the endpoints and a-epsilon at pi.
2. Since 0<epsilon<a, none of these intersections lies on C, and the middle one lies in Gamma. The derivative of signed height at pi is -epsilon, so it is an upper-to-lower crossing.
3. Off the crossing the analytic single-valued U on E supplies continuation; inside one reflection ball it changes to -U, which then supplies continuation along the remaining path in E.
4. A sufficiently small parameter interval about pi is contained in the reflection ball; each of the remaining closed path segments is compact in E and has a finite cover by analytic balls.
5. Linearity applies the same crossing construction to -U on the next traversal and returns U.
6. E is connected: both half-spaces connect through the exterior planar region beyond radius a. Analytic identity continuation then implies that equality of the two germs would make U vanish everywhere in E.
7. The far-field bound and |p|=1 give |U|>=1-O(1/r)>0 for sufficiently large r, excluding that identity. Only the repeated specified meridian is claimed.

Final finding: no critical errors or gaps. All provisional source obligations were subsequently discharged.

### 7. lem:normalization-and-current-test



1. Linearity preserves outgoingness of -v, giving returned exterior branch -p-v with incident coefficient -1.
2. Relative to p the residual is -2p-v. On x=-rd, p=exp(-ikr), so (partial_r-ik)(-2p)=4ik exp(-ikr).
3. Multiplying the outgoing remainder bound by r yields r(partial_r-ik)(-2p-v)=4ikr exp(-ikr)+O(r^-1), whose magnitude diverges; even pointwise Sommerfeld outgoingness fails.
4. Both factors in conjugate(-U) grad(-U) change sign, so J is pointwise invariant.
5. For real k, div J=Im(grad conjugate(U)·grad U + conjugate(U) Delta U)=0.
6. Odd reflection supplies smooth extensions up to interior screen faces; U=0 there makes the normal current zero. No assertion is made at the edge.

Final finding: no critical errors or gaps. All provisional source obligations were subsequently discharged.

### 8. Scope limitations, first open physical arrow and reproduction



1. Lax--Milgram is an exact existence and uniqueness characterization; no computation, floating-point approximation or edge-density ansatz is substituted.
2. The planar closed disk has empty three-dimensional interior and cannot be the closure of a nonempty open three-dimensional obstacle.
3. The sign-return branch has a different incident coefficient and yields no asserted physical equal-data pair.
4. The identified original-problem question is explicitly left open and is not a missing premise for this auxiliary theorem.
5. The reproduction instructions enumerate the source checks and each logical step needed for the auxiliary result.

Final finding: no critical errors or gaps. All provisional source obligations were subsequently discharged.

### 9. thm:dirichlet-screen-sign-monodromy



1. The theorem restates the supplied Statement without altered hypotheses or quantifiers.
2. Its conclusions follow in displayed lemma order, conditional only on discharging the external screen reference obligations.
3. The claim remains scoped to scalar analytic continuation of the constructed screen field and does not promote the original physical problem.

Final finding: no critical errors or gaps. All provisional source obligations were subsequently discharged.

## Primary-source audit

The required arXiv theorem searches preceded the built-in web fallback for each referenced statement group. Returned unrelated results were rejected as matches, never interpreted as evidence of falsity. Direct inspection of the exact cited version resolved every source obligation.

### mapping

Source location: pp. 2-3 and Sections 2.1-2.3, pp. 8-11.

The source D excludes the closed screen. Its W1_loc definition quantifies over every bounded measurable subset, not only compact sets away from the screen. Both localized half-space Dirichlet traces define the same S_k. The radius-a disk meets even the source's Lipschitz BVP hypotheses.

The source and proof have identical kernel, density space and two-face trace conventions. Finite H1 energy on E intersect a bounded ball follows directly from the source W1_loc convention. Outgoingness is also independently established in the proof by the compact-distribution expansion.



### continuity

Source location: Theorem 1.6, p. 4; proof, p. 16.

Dimension is n=3, L=2a>0, k>0 and s=-1/2. H^s(Gamma) is the quotient restriction space, and tilde H^s(Gamma) carries the whole-plane norm.

The n=3 bound, constant independence, Sobolev gain and allowed screen geometry match. Specialization gives the bounded form used in Lax--Milgram.



### coercivity

Source location: Theorem 1.7, p. 4; Theorem 3.1, (33),(36), p. 12; (53), p. 16.

The paper uses the unitary plane Fourier transform and a pairing linear first. In (36) the second transformed density is conjugated. Z has the positive propagating root and positive-imaginary evanescent root.

All constants and phases used by the candidate match. Splitting the candidate's displayed integral directly gives its rotated-real equality and lower bound; continuity/density then gives the required coercivity on X.

The sentence immediately preceding (53) in arXiv v2 p. 16 prints Re(exp(i*pi/4)/Z)=sqrt(abs(k^2-|xi|^2))/sqrt(2), missing a reciprocal. This is a source typographical error, confirmed in the rendered page. Formula (36), inequality (53), and the submitted proof's independently derived (RC) use the correct reciprocal. The candidate does not import the erroneous sentence, so this is not an error or gap in the submitted proof.

### lemma41

Source location: Lemma 4.1, (40)-(41), pp. 13-14; n=3 proof pp. 14-15.

The lemma is uniform in k,L,xi and the height. The candidate uses only height zero and n=3. With the unitary transform, the convolution factor (2pi) converts the transformed kernel into the operator multiplier i/(2Z).

The diameter truncation, Bessel integration by parts, two frequency regimes, and one-order gain agree with the source. No two-dimensional logarithm or extra edge regularity has been transferred to the disk.



### definitions

Source location: Section 2.1, (26)-(30), pp. 8-9.

The source defines tilde spaces by whole-space closure, restriction spaces by quotient norm, and anti-duals through extension of the L2 pairing linear first.

All definitions, Fourier constants and exponent signs match. The candidate makes only the valid support inclusion and never silently identifies a rough-screen space with all supported distributions.



## Independent local review

A separate context reconstructed the four local PDE/continuation/current lemmas in textual order, finding no critical errors or gaps conditional on exact-screen-field. Root independently checked the same deductions and independently discharged the source prerequisites. Agreement is corroboration only, not a mathematical premise.

## Findings, scope and first open arrow

Critical errors in the supplied proof: 0. Gaps: 0. Unresolved references: 0.

First unproved or false line in the auxiliary theorem: none identified.

There is one recorded source-only typographical observation, explained above; the submitted proof contains the correct reciprocal identity and does not rely on the erroneous source prose.

The auxiliary theorem does not establish the original physical uniqueness claim or an admissible equal-data counterexample. The first open physical arrow remains whether complete smooth closed Dirichlet boundaries and individual exterior connectivity forbid such scalar branching in an original equal-data configuration. No control state, branch, goal status or original target was changed.

## Reproduction

Read prompt.md for the supplied input; read statement_checks.jsonl and reference_checks.jsonl in memory_snapshot for the ordered audit. Recheck source pages 8-12 for spaces and traces, page 4 for the two estimates, and pages 13-16 for their mechanism. Split (36) into propagating and evanescent regions, multiply by exp(-i*pi/4), and use continuity/density. Apply Lax--Milgram, verify odd reflection with eta-eta∘R, and compute the one crossing and the -rd radiation test. These are exact deductions, not numerical computations. No runtime or package installation is needed. Installed Poppler was used only for source extraction/rendering. CHECKSUMS.sha256 records this run's immutable audit artifacts and input prompt; the native mutable log.md is excluded.

