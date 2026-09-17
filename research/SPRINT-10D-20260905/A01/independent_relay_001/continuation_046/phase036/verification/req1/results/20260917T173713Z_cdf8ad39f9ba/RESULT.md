# Verification result: actual remote-ball descent

Run: 20260917T173713Z_cdf8ad39f9ba

RH_MODE = AUDIT_RH. Visibility: supplied statement/proof, current verifier instructions, and independently retrieved primary literature. Configured model and all mathematical helpers: gpt-6-astra / ultra.

Terminal verdict: PROVED.

Scope: the supplied claims (A)–(D), including their explicit conditional stopping boundary. The verification JSON verdict is `correct`. This is a scoped mathematical audit, not a promotion of the original full problem or a claim of formal verification.

## Statement and hypotheses

Actual remote-ball descent of a complete second-wall residual. Fix the original k>0, d in S2 and p(x)=exp(ik d dot x). O is nonempty bounded open one-sided C-infinity; A,C are bounded open one-sided C-infinity, possibly empty, closure(A) compactly contained in O, closure(C) disjoint from closure(O). D=A union C and Dplus=O union C have connected exteriors and are original admissible obstacles. U_D is the actual original-plane outgoing sound-soft total field, Sigma=boundary(O), f=U_D|Sigma, J=int_Sigma |f|^2. Phi_k=e^(ik|x|)/(4pi|x|) with (Delta+k^2)Phi_k=-delta; G_D is the outgoing Dirichlet Green function. Z(c)=int_Sigma G_D(x,c) conjugate(f(x)) dS with continuous single-layer extension. (A) J>0 implies Z^infinity not identically zero, with full distributional source and zero obstacle boundary retained. (B) At each fixed separated center c outside closure(D union O), actual addition of a sufficiently small sound-soft ball gives U_(D_epsilon)=U_D-4pi epsilon U_D(c)G_D(.,c)+O(epsilon^2) in every fixed C^m(Sigma), and J_epsilon=J-8pi epsilon Re[U_D(c)Z(c)]+O(epsilon^2). (C) If J>0 there are arbitrarily remote centers yielding strict descent for every sufficiently small positive radius, and also arbitrarily remote ascent centers, with unchanged incident plane and admissibility. (D) An actually attained J=0 produces distinct D and Dplus with the same full original-plane far field; any attained global minimizer in a class closed under adding separated remote balls must have zero value. No existence, zero infimum, compactness, or actual counterpair follows from descent alone.

The immutable submitted text is retained in `prompt.md`. The submitted formulation controls over this indexing paragraph. Fixed k, fixed unit incident direction, coefficient one, actual total fields, and all separation and connected-exterior hypotheses were retained. Connected individual solids, connected boundaries, interior Dirichlet nonresonance, and a uniform estimate over remote centers were not added.

## Dependencies and verification

The declared foundation consists of ordinary Sobolev traces, Green identities, spherical harmonics, Fredholm and Neumann inversion, and local elliptic regularity. The root checked the markdown in its written order. Separate bounded reviews reconstructed Lemmas 1–2 and Lemma 3; their agreement was supplemental rather than a proof premise.

### Lemma 1 — exterior uniqueness and far fields

- Truncated sesquilinear Green identity has zero obstacle flux for homogeneous Dirichlet data; its imaginary outer flux is k times the far-field squared norm.
- Outgoing spherical-harmonic radial factors are multiples of h_l^(1)(kr); their nonzero leading coefficients make zero far field force every radial coefficient to vanish.
- Connected exterior and local Helmholtz analyticity extend vanishing from outside an enclosing sphere to the whole exterior.
- An enclosing-sphere representation gives the stated outgoing far-field expansion and differentiated remainder; empty-obstacle entire-outgoing uniqueness is covered.

### Lemma 1 — combined-potential existence

- With source normal out of the solid, the exterior trace of D_k mu-i eta S_k mu is (1/2+K_k-i eta S_k)mu.
- On a smooth compact surface both S and K have at most O(1/q) kernels; truncated continuous kernels are compact and a Schur bound makes the near-diagonal remainder O(cutoff). Thus the trace operator is Fredholm with index zero.
- For a null density, exterior uniqueness gives v_plus=0; the jumps give v_minus=-mu and d_nu v_minus=i eta v_minus. The homogeneous weakly smoothing trace equation also bootstraps the density before using the classical energy identity.
- The interior imaginary energy identity gives eta times the total boundary squared norm equal to zero. Nonzero real eta forces both Cauchy traces to vanish on each solid component.
- Extension by zero, elliptic regularity, and unique continuation eliminate each interior solution and hence the density. Fredholm index zero gives existence without interior Dirichlet nonresonance.
- Smooth-data bootstrapping and the bounded inverse give boundary smoothness and local continuity.

### Lemma 1 — Green kernel, reciprocity, and sources

- Separated parameter data -Phi_k(.-y) and all derivatives are smooth on the old obstacle boundary; bounded response and local elliptic estimates give smooth H_D near (c,c).
- Bilinear Green identity for two source fields has zero obstacle term and vanishing outer term because leading ik terms cancel; the two small source-sphere terms give G_D(x,y)=G_D(y,x). No conjugation is introduced.
- For a layer on Sigma, H_D is smooth across Sigma and only Phi contributes the source. Hence LZ=-eta delta_Sigma, value continuity, and d_nu Z_plus-d_nu Z_minus=-eta.
- Reciprocity and zero obstacle trace ensure zero values on every old boundary component; separated smooth densities give smooth one-sided derivatives.
- Local analytic regularity and zero-Cauchy extension suffice for every unique-continuation use made here.

### Lemma 2 — actual residual nonradiation contradiction

- Positive separations from A and C make U_D smooth across every component of Sigma, so conjugate(f) is a legitimate smooth layer density.
- Reciprocity identifies the specified Z with this layer; all distributional and old-boundary statements follow with the stated signs.
- Zero Z far field implies zero Z outside an enclosing sphere; connectedness of G_(O union C) extends this to its entirety.
- Every outside side of Sigma lies locally in G_(O union C), so its exterior value and normal derivative are zero. Continuity and the jump yield Z_minus=0 and d_nuO Z_minus=conjugate(f).
- On Omega=O minus closure(A), both U_D and Z solve the homogeneous equation. Its boundary consists of Sigma and old A boundaries with opposite orientations on the latter.
- Both field values vanish on all A boundaries, so both inner Green terms are zero; on Sigma the remaining term is f conjugate(f). Summing componentwise gives 0=J.
- Thus J>0 forces a nonzero full Z far field. Positivity is special to the actual complete conjugate residual; no arbitrary-density injectivity is claimed.

### Lemma 3 — exact trace equation and operator perturbation

- Background Green layer is outgoing and identically zero on every old obstacle boundary; imposing its value -U_D on the new ball imposes the correct actual total-field trace.
- Rescaling y=c+epsilon eta and tau=epsilon sigma gives exactly T_epsilon tau=epsilon integral G_D(c+epsilon xi,c+epsilon eta)tau.
- T_0 has spherical-harmonic eigenvalues 1/(2l+1), hence is an isomorphism L2 to H1; T_0(1)=1.
- The free difference [exp(ik epsilon q)-1]/(4pi q) equals ik epsilon/(4pi)+O(epsilon^2 q); its first weak tangential derivative is uniformly O(epsilon^2), including at q=0 in the weak sense.
- The regular-background kernel epsilon H_D has value O(epsilon) and first tangential derivative O(epsilon^2) for the fixed center.
- Product-L2 bounds for the kernel and tangential derivatives imply an O(epsilon) operator perturbation L2 to H1 without truncating modes.

### Lemma 3 — inversion, physical reconstruction, and residual variation

- T_0^{-1}T_epsilon is I+O(epsilon) on L2, so a Neumann inverse exists uniformly for all sufficiently small positive epsilon at this fixed configuration.
- Smoothness of U_D near c gives -U_D(c+epsilon xi)=-U_D(c)1+O(epsilon) in H1. Inversion gives tau=-U_D(c)1+O(epsilon) in L2 and total charge -4pi U_D(c)+O(epsilon).
- The reconstructed layer has the exact required traces and outgoing condition; separation leaves an annular detour and thus a connected exterior even for the arbitrary fixed center of B.
- Exterior uniqueness and local boundary regularity identify U_D+v_epsilon with the actual original-plane sound-soft solution for D union B_epsilon.
- On Sigma, Taylor estimates in the source parameter hold for every fixed number of observation derivatives. Multiplication by the rescaling factor epsilon and bounded L2 density gives v_epsilon=-4pi epsilon U_D(c)G_D(.,c)+O(epsilon^2) in C^m.
- The exact quadratic identity for the full trace gives -8pi epsilon Re[U_D(c) integral G_D(x,c) conjugate(f(x)) dS]+O(epsilon^2), which is the asserted sign and conjugation.
- No constant is used uniformly over centers, unbounded backgrounds, or varying geometry.

### Lemma 4 — far-field signs and finite-radius strictness

- Nonzero continuous Z far field has a nonzero value at some theta distinct from -d. With real k>0 and unit d,theta, omega=k(1+d.theta)>0.
- Multiplying the plane-plus-outgoing U_D expansion with the outgoing Z expansion gives r^{-1} exp(i omega r) a+O(r^{-2}); the scattered-background product is included in the remainder.
- For a=|a|exp(i beta), the two stated phase sequences yield plus and minus |a|/r+O(r^{-2}), hence definite opposite signs at arbitrarily large radii.
- Each center is fixed before using B. A nonzero linear coefficient dominates the fixed-center O(epsilon^2) remainder for every sufficiently small positive epsilon.
- A slightly larger concentric shell disjoint from old obstacles supports path detours, preserving connected exteriors; separated union also preserves boundedness and one-sided smooth boundaries.
- The same ball belongs to the common background of D_epsilon and O union C union B_epsilon. No incident-wave parameter or coefficient is changed.

### Main physical application and exact stopping boundary

- J=0 and continuity imply zero trace on every component of Sigma.
- Restricting the same physical field to G_(O union C) preserves Helmholtz, the original incident plane, outgoing scattered part, and zero traces on both Sigma and all C boundaries.
- Exterior uniqueness therefore gives identical full scattered far fields for D and Dplus.
- Compact containment of closure(A) in nonempty O and separation of C leave nonempty interior in O minus closure(A), so the obstacles are distinct.
- A zero common scattered far field would force the Dplus scattered field to vanish by outgoing uniqueness; the unit-modulus plane cannot have zero trace on its nonempty obstacle boundary.
- A positive attained global minimum in a class closed under remote-ball addition contradicts the strict descent of C. Only conditional zero-attainment is concluded.
- No existence, zero infimum, compactness, limiting admissibility, or actual original counterpair is inferred. The first open implication beyond this theorem is existence of an admissible configuration attaining J=0.

### Exact physical countercheck

- For A=C=empty, U_D=p and integration of its unit squared modulus gives J=4pi b^2.
- With the specified free Green normalization, Z^infinity(theta)=(1/(4pi)) integral_{|x|=b} exp(-ik(theta+d).x)dS=b^2 sinc(kb|theta+d|).
- The continuous value at theta=-d is b^2; sufficiently nearby different directions retain a nonzero coefficient and positive phase frequency.
- This corroborates the normalization and conjugation without being used as a proof of equality, zero residual, or a general theorem.

## External reference

The required theorem search was queried first with the full capacity statement. Its five results did not match: they concern layered electromagnetic scattering, resonant transmission, a different low-frequency expansion, a sphere problem definition, and elastic inclusions. That absence was not interpreted as falsity.

The subsequent primary-source check found the same single-layer normalization and leading Dirichlet capacity formula in [Ramm, Section 2, equations (3), (14)–(15)](https://arxiv.org/pdf/math-ph/0011034). The PDF identifies itself as math-ph/0011034v1. Its small-body, locally frozen incident-field setting supports the cited background fact. Lemma 3 independently supplies the fixed-background estimate needed here. The source is not used to supply residual nonradiation or an actual counterpair. Detailed comparison and retrieval limitations are recorded in `reference_check.json` and the memory snapshot.

## Findings and scope limitations

Critical errors: none. Gaps: none. First unproved or false line within the submitted theorem: none.

The first open arrow beyond this theorem is existence of an admissible finite common background C attaining J=0. No existence of a global minimizer, zero infimum, compactness, admissible limit, or actual original counterpair has been established. No Lean/Horizon build, axiom certificate, or numerical theorem certificate was performed or claimed. Historical author download and tool-log statements were not mathematical premises and were not independently adopted as evidence.

## Reproducibility and artifacts

Read `prompt.md` in order, then `SEQUENTIAL_CHECKS.json`, `reference_check.json`, and `verification.json`. The copied `audit_memory` directory retains the raw structured check/event logs, including the exact native theorem-search response. Reproduce the mathematical verification by checking the jump signs, the componentwise Green identity, the exact scaled sphere operator, its L2-to-H1 perturbation bound, the fixed-center reconstruction, and the explicit phase sequences. No numerical code, installation, or model consensus is needed as a theorem premise.

`DEPENDENCY_GRAPH.mmd` records the proof dependencies and the explicit open boundary. `STATE_DELTA.json` records only this local audit outcome; no canonical project files or branches were changed. `CHECKSUMS.sha256` covers the retained input and generated audit artifacts, excluding itself and the native live `log.md`. Hashes can be reproduced with PowerShell `Get-FileHash -Algorithm SHA256 -LiteralPath <file>`.

