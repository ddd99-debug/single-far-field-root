# Sequential proof audit

Run: 20260908T201202Z_0f08ed0cdc47

RH_MODE = AUDIT_RH. Allowed history: submitted Statement/Proof, local verifier contracts/skills, and independent primary sources. Prior outcomes and author histories were excluded.

Entries preserve the root verifier's reading order. Each bullet records an independently checked deduction, not an executable mathematical test.

## 1. Input contract and theorem hypotheses

Status: checked; no critical errors or gaps.

- The provided proof is nonempty mathematical markdown and contains both complete carrying blocks and the combined theorem.
- The class is bounded one-sided smooth (C-infinity for the parameter/jet theorem) open obstacles in R^3, with compact closures and connected exterior; no obstacle/boundary connectedness is assumed.
- All experiments have real positive frequency, real unit incidence, coefficient-one plane wave, full homogeneous Dirichlet condition on the total field, and outgoing scattered field normalized by exp(iqr)/r.
- The first moment theorem allows identical pairs; the second theorem explicitly requires distinct obstacles and a containing cube, integer derivative orders, positive jet multiplicities, immersed curves, and a transverse rotation axis.
- Same-data equality is full complex far-field equality for every observation direction at the chosen event; it is not equality for all frequencies or incidences.
- Only the displayed scoped implications are targets. Exclusion or construction of an isolated matching pair is explicitly outside the completed theorem.

## 2. lem:physical-analyticity (first occurrence, scale carrying proof)

Status: checked; no critical errors or gaps.

- With outward obstacle normal and Phi_q=e^{iqr}/(4pi r), the exterior/interior double-layer jumps are +1/2 and -1/2; the single-layer normal jump is -mu. Thus the displayed combined-field operator is the correct exterior Dirichlet trace.
- On a compact smooth boundary, the weakly singular single/double boundary kernels are order -1, compact on C^{0,alpha}; cross-component kernels are smooth. Smoothness and compactness imply finitely many surface components.
- For homogeneous boundary data, exterior Dirichlet uniqueness makes the combined potential zero outside; jump subtraction gives v=-mu and ∂nu v=-i eta mu=i eta v inside.
- The interior energy identity has real left side and imaginary right side eta∫|v|²; both Cauchy traces vanish. Zero extension across a smooth boundary patch is distributionally Helmholtz and unique continuation kills v componentwise.
- Exterior uniqueness uses the zero imaginary boundary flux, outgoing expansion, nonzero leading coefficients of outgoing spherical Hankel modes, and connected-exterior continuation. The harmonic lift exp(qt)w has Δ_{x,t}=0 and supplies analyticity.
- Fredholm index zero plus injectivity gives invertibility for every real q0>0; no interior spectral exclusion was inserted.
- The compact-source kernels are locally analytic in q in the required operator norms; inverse analyticity and the coefficient-one incident datum give analytic density, field, and C(S²) far field.
- Smooth-layer bootstrap and local elliptic estimates justify differentiating the zero total-field trace and PDE, yielding (Δ+q0²)dot U=-2q0U and dot U=0 on the whole boundary.
- Kernel expansion gives the displayed far-field factor (-iq omega·nu_y-i eta)/(4pi), with uniform parameter/angular remainder control.

## 3. lem:rellich-and-relative-intensity

Status: checked; no critical errors or gaps.

- The outgoing scattered difference has zero far field outside a common ball; spherical modes and connected-component analytic continuation give equality on E only.
- Individual smooth-boundary regularity makes both zero extensions locally bounded; equality outside the ball gives a compactly supported, integrable squared-modulus difference.
- For D1⊂D2, G2⊂G1 and connectedness of G2 imply E=G2; partitioning the finite difference, ignoring smooth measure-zero boundaries, gives the asserted shell integral.
- Proper inclusion gives a nonempty open D2\closure(D1) because one-sided smooth open sets are regular open. Identical vanishing there would continue throughout connected G1 and contradict the coefficient-one incident asymptotics. Hence the shell integral is strictly positive.

## 4. lem:differentiated-difference-is-outgoing

Status: checked; no critical errors or gaps.

- Fixed incidence cancels the differentiated incident fields, and equality of undifferentiated total fields on E makes W homogeneous there.
- V(k) and its normal trace vanish on a containing sphere, so all frequency derivatives of the representation kernel multiply zero.
- The remaining differentiated representation is a fixed-k outgoing potential; differentiating its compact-sphere far-field integral gives a=dot F1-dot F2. Individual frequency derivatives are not incorrectly assumed outgoing.

## 5. lem:exterior-pairing

Status: checked; no critical errors or gaps.

- For the radially outward sphere normal, outgoing representation is W=∫(W∂nu Phi-Phi∂nu W); its far-field limit at d yields exactly 4pi a(d)=∫(W∂r conjugate(p)-conjugate(p)∂r W).
- Pairing outgoing W with incoming conjugate(u^s) has leading Wronskian -2ik a conjugate(F)/R²; uniform field and radial-derivative remainders produce O(1/R) after integration.
- Adding the exact plane term and the limiting scattered term proves the stated complex functional, including its sign and normalization.

## 6. lem:relative-mass-identity

Status: checked; no critical errors or gaps.

- The Green-form divergence is dot U Δconjugate(U)-conjugate(U)Δdot U=2k|U|², with the stated positive sign.
- Both total and frequency-differentiated total traces vanish on each obstacle's own whole boundary, so the inner integrals vanish.
- Subtraction at a common finite radius cancels the undifferentiated sphere fields and leaves W paired with the common U.
- The finite volume difference is exactly Q, with no divergent individual integral or assumption about hidden pockets. The preceding outgoing pairing gives L_F(A)=2kQ.

## 7. lem:fixed-frequency-common-dilation

Status: checked; no critical errors or gaps.

- For x=ty+(1-t)c, multiplying U_D(y;tk) by exp(ik(1-t)c·d) restores precisely exp(ikx·d), and scaling its PDE restores physical frequency k.
- The affine map preserves the entire boundary condition, outgoing radiation and admissibility for t>0.
- The far field is t exp(ik(1-t)c·(d-omega))F_D(omega;tk), including the amplitude t.
- At coincidence all differentiated-prefactor terms multiply ΔF(k)=0, yielding B_c=kA independent of c; complex linearity of L_F gives L_F(B_c)=2k²Q.

## 8. thm:relative-intensity-and-scale-separation and its scope/reproducibility paragraphs

Status: checked; no critical errors or gaps.

- The bound |L_F(a)|≤(4pi+2k||F||_1)||a||_infinity uses the correct sphere area convention and has positive denominator.
- For nested obstacles Q=E>0 gives the two stated derivative lower bounds. Banach-valued Taylor expansions give the half-leading-coefficient lower bounds near the matching event.
- These estimates assert conditional transversality, not impossibility of an isolated coincidence. No sign of Q is claimed for a general nonnested pair.
- The first unresolved uniqueness/existence implication is explicitly outside this separately scoped theorem; prior verification and auxiliary incidence examples are not used as premises.

## 9. lem:two-exterior-Green-pairings

Status: checked; no critical errors or gaps.

- At the inner boundary of the truncated exterior the normal is -nu, so the zero total-field trace leaves -∫V conjugate(q) (or -∫Vq); outer and inner forms sum to zero.
- The compact-sphere representation gives the exact plane-wave terms 4pi A(d) with conjugation and 4pi A(-d) without conjugation.
- Outgoing/incoming scattered pairing contributes -2ik∫A conjugate(F), while outgoing/outgoing pairing has cancelling leading ik terms and tends to zero.
- Both displayed boundary pairings follow on the individually smooth exterior, with no connectedness requirement on the obstacle or its boundary.

## 10. lem:plane-specific-normal-moments

Status: checked; no critical errors or gaps.

- (∂a-ik(a·d)) annihilates the coefficient-one incident plane; compact-source kernel differentiation gives outgoing far field ik a·(omega-d)F.
- The total-field zero trace implies ∇U=q nu on the entire boundary, so V_a=(a·nu)q.
- Substitution into the conjugated pairing kills the forward term and gives +2k²∫a·(omega-d)|F|²; arbitrary real a gives the first vector identity.
- In the unconjugated pairing, A_a(-d)=-2ik(a·d)F(-d), yielding -8pi ik dF(-d).
- For nonempty D, F≡0 would force s≡0 in the connected exterior and contradict p_d's nonzero boundary trace. Continuity of nonzero F makes ∫(1-omega·d)|F|²>0, even if its nonzero set contains d.

## 11. lem:stress-and-shell-transfer

Status: checked; no critical errors or gaps.

- Differentiating T_ij cancels Hessian terms and leaves Re(∂iU(Δconjugate(U)+k²conjugate(U)))=0; T is real symmetric.
- At a zero boundary ∇U=q nu and U=0, giving Tnu=|q|²nu/2.
- Divergence zero gives the translation moment; tensor symmetry cancels the angular-momentum interior term; div(Tx)=tr(T)=-|∇U|²/2+3k²|U|²/2.
- Testing the homogeneous Helmholtz equation against U on a smooth zero-boundary bounded domain gives ∫|∇U|²=k²∫|U|² and thus the 2k² dilation identity.
- The bilinear tensor without conjugation is divergence-free by the same product rule and gives the q² translation identity.
- For strictly separated nesting, the shell is smooth with normal -nu_D on its inner boundary; equality in connected G_H gives zero U_D trace on ∂H. All shell identities and the positive-energy sign follow.

## 12. thm:stress-screening-boundary and accompanying scope/source paragraph

Status: checked; no critical errors or gaps.

- The two vector identities concern arbitrary admissible obstacles; only the shell corollary in this embedded block requires strict separation.
- Equal far fields give equal translation moments without a contradiction, whereas the dilation moment difference involves additional energy/variation data.
- No claim is made that the zeroth-order far field globally fails to determine an obstacle. The named auxiliary countertest is not used in a carrying implication.
- P. A. Martin's paper is identified as context only; its bibliography will be checked in the reference phase. The submitted proof itself supplies the stress derivations.

## 13. Additional proof for arbitrary contacts and crossings: analytic regularity and spatial derivative details

Status: checked; no critical errors or gaps.

- The rearranged second-kind equation bootstraps the density analytically from C^{0,alpha} to every finite C^{m,alpha} using the smooth-layer regularity gain.
- Smooth traces and their parameter derivatives then follow from layer mapping and local Dirichlet regularity; no interior eigenvalue exclusion is introduced.
- Differentiating the compact-source kernel in x gives leading factor ik(a·omega) with a uniform O(r^-2) remainder, also after the source normal derivative.
- Thus the spatial derivative radiation claim used in the stress proof is established without differentiating an unspecified asymptotic error.

## 14. lem:relative-dilation-pressure

Status: checked; no critical errors or gaps.

- Each integration domain G_j∩B_R is smooth, with separate inner/outer boundary components, regardless of the mutual obstacle geometry.
- Divergence of T_j(x-c) integrates to the sphere flux minus P_j(c)/2, since the integration normal on ∂D_j is -nu_j.
- Subtracting identity j=2 from j=1 gives (P2-P1)/2 on the left; Rellich equality near S_R cancels the entire outer stress flux.
- Ordinary energy identities on the same separate exteriors cancel their common outer flux and give relative gradient energy k²Q.
- Substitution into (-relative gradient+3k²Q)/2 yields k²Q, hence P2-P1=2k²Q. No integration by parts on the symmetric difference or bounded-pocket equality is used.

## 15. thm:full-plane-moments-and-relative-dilation

Status: checked; no critical errors or gaps.

- Combining the checked vector identities, relative pressure identity and L_F(B_c)=2k²Q proves every displayed identity.
- Proper nesting supplies strict positivity and hence nonzero B_c; general pairs require no sign of Q.
- Identical pairs are harmless: Q=A=B_c=P2-P1=0. Arbitrary contacts, crossings and common-exterior pockets are genuinely covered by the separate smooth-domain arguments.
- References saying that complete blocks appear below are editorial direction slips; the blocks are present earlier in the submitted markdown and the dependencies are unambiguous.

## 16. Rotation V2 notation, scope, normalization, and foundations

Status: checked; no critical errors or gaps.

- M and J are consistently M_L(k) and floor(M_L(k)/2); inherited assertion labels are explained and map unambiguously to the final clauses.
- The fixed-frequency foundation uses the same 3D fundamental solution, coefficient-one plane wave, real k, full zero trace, and connected exterior as the first carrying block.
- The Colton–Kress and Kress references are expressly historical context, not borrowed proofs for the present geometry. Their stronger-data and 2D settings are not silently substituted; bibliography is deferred to reference checking.

## 17. lem:fixed-frequency-direction-dependence

Status: checked; no critical errors or gaps.

- The combined-field trace and jump identities agree with the already checked conventions. Compact smooth boundary implies finitely many components and order -1 boundary operators.
- The homogeneous combined-potential argument gives zero exterior solution, interior impedance ∂nu v=i eta v, and vanishing density, proving invertibility without an interior spectral restriction.
- For real unit e the constructed potential cancels exp(iky·e) on the full boundary and is outgoing, so physical uniqueness identifies it with the required scattered field.
- The boundary datum is entire in the complex vector e in every finite smooth norm; fixed inverse and the second-kind equation bootstrap norm-analytic smooth density dependence.
- The explicit compact-source far-field formula gives incidence analyticity and smooth angular dependence (indeed the observation kernel is itself analytic).
- Along real unit curves, differentiating the incident Helmholtz equation preserves frequency k; the differentiated total trace is zero. Derivatives of the fixed-k scattered density remain outgoing with O(1/r) fields and first spatial derivatives.

## 18. lem:one-geometry-for-all-matched-jets

Status: checked; no critical errors or gaps.

- Distinct regular open obstacles can be oriented as D,H with H not contained in D. Regular openness gives nonempty open H\closure(D), which is disjoint from closure(E) and lies in A.
- A=G_D\closure(E) is open. The connected exterior of a smaller containing cube lies in E, hence closure(A) is compactly contained in C.
- A boundary point outside G_D cannot lie in open D, so lies on ∂D. A boundary point in G_D lies on ∂E; it is neither in open H nor in G_H, because a small common-exterior ball meeting E would be contained in E. Thus it lies on ∂H.
- Matching scattered-field jets are homogeneous outgoing fixed-frequency fields. Rellich plus continuation gives equality only on E, and the common differentiated incident term gives total-field equality there.
- At ∂A∩G_D the D-field's interior continuity and the H-field's exterior zero trace give zero; at ∂A∩∂D its own zero trace applies.
- The D-field and its gradient are bounded on this bounded part of the smooth exterior, so it belongs to H¹(A). A nearest-boundary segment remains inside A until its endpoint, yielding |u(x)|≤B rho(x).
- rho is Lipschitz. The cutoff u_delta has compact support inside A and is approximable by smooth compactly supported functions. The extra gradient term is uniformly bounded on {rho<2delta}; these layers have volume tending to zero by dominated convergence within A.
- Consequently u_delta→u in H¹(A), establishing H_0¹(A) with no regularity of ∂A, separation of boundaries, or equality in bounded common-exterior pockets.

## 19. lem:explicit-cube-capacity

Status: checked; no critical errors or gaps.

- Zero extension of defining compactly supported approximations embeds H_0¹(A) isometrically for L² and gradient norms into H_0¹(C).
- The 1D sine norm on (-L,L) is sqrt(L), so the product normalization L^(-3/2) is correct and the eigenvalue is pi²|n|²/(4L²).
- Tensor-product sine completeness gives L² Parseval; odd periodic extension and derivative Parseval for smooth compactly supported functions give the gradient formula, then H_0¹ approximation extends it.
- If a nonzero vector has all coordinates with lambda≤k² zero, its quadratic form is strictly positive, even when k² is a cube eigenvalue. Hence projection to precisely M coordinates is injective on every nonpositive subspace.
- The argument applies over R or C because the basis is real. A weak H_0¹ Helmholtz solution may be tested against itself by density, so its entire solution space is a null space of the quadratic form.

## 20. lem:incident-jet-independence

Status: checked; no critical errors or gaps.

- Repeated differentiation yields exp(ikx·e)P_n(x), deg P_n≤n, with unique degree-n term (ikx·gamma'(0))^n. Nonzero combinations therefore retain the degree of their largest nonzero index.
- A real relation among Re/Im u_n is Re Σc_nu_n=0 with nonzero complex coefficients. It analytically continues throughout connected G_D, leaving Re(exp(ikx·e)P(x))=O(1/r).
- A ray direction with nonzero products against e and gamma'(0) exists, even though these vectors are perpendicular. On a phase-aligned sequence the real plane-polynomial term has nonzero leading r^n magnitude (constant when n=0), contradicting O(1/r).
- For distinct base directions, choose a ray outside all planes v·(e_i-e_j)=0 and v·gamma_i'(0)=0. All nonzero polynomial blocks retain their degrees and all real oscillation frequencies are distinct.
- After dividing by the largest degree, a nonzero finite sum of distinct exponentials would tend to zero. Its Cesaro mean-square limit is the positive sum of squared nonzero coefficients, contradicting convergence to zero.
- This proves 2m real independence for one curve and Σm_i complex independence for several directions; it never claims independent conjugates across antipodal blocks.

## 21. lem:matching-jet-capacity-and-lower-bound

Status: checked; no critical errors or gaps.

- Matched jets restrict to weak Dirichlet solutions on the same fixed A; real and imaginary parts satisfy the real-frequency equation.
- Single-curve independence supplies 2m real dimensions, and cube projection gives 2m≤M.
- If all derivatives through J vanished, m=J+1 would contradict 2(J+1)>M. With a matching zeroth term the first nonzero j is in [1,J]; m=1 already excludes J=0.
- C(S²)-valued Taylor expansion f(t)=t^j f^(j)(0)/j!+O(|t|^(j+1)) gives the stated two-sided positive norm lower bound.
- Several distinct directions give Σm_i complex dimensions in the same Dirichlet space. A choice of M+1 matched directions would contradict the bound, proving finiteness without a compactness argument.

## 22. lem:exact-rigid-motion-covariance

Status: checked; no critical errors or gaps.

- For y=Q^(-1)(x-b), exp(ikb·d)U_D(y;Q^(-1)d) has exactly incident exp(ikx·d), unchanged Helmholtz frequency, full transformed zero boundary and outgoing scattered part.
- Far-field expansion yields exp(ikb·(d-omega))F_D(Q^(-1)omega;Q^(-1)d), with no scale factor for a rotation.
- For rotations about c, b_t=c-R_tc and gamma(t)=R_t^(-1)d; gamma'(0)=-a×d is nonzero under the stated axis condition.
- The phase has modulus one and the observation map is a sphere bijection, so the supremum norm equals ||f_gamma(t)|| for every real t, exactly and independently of c.
- The vanishing lower-order direction jets, angular regularity and explicit analytic far-field kernel justify differentiating the composition. Its leading coefficient is unchanged at R_0=I and phase 1.
- The leading derivative and its order are independent of c. Uniform norm bounds and neighborhoods follow from the exact norm identity, rather than from the center-dependent Taylor remainder.

## 23. lem:physical-analyticity (second occurrence, Rotation V2 carrying proof)

Status: checked; no critical errors or gaps.

- This repeated complete block has the same hypotheses, combined-field operator, jump signs, invertibility argument and far-field normalization as the first checked occurrence.
- Its local frequency analyticity and smooth one-sided derivative traces justify (Δ+k²)dot U=-2kU and dot U=0, including at any positive interior Dirichlet eigenfrequency.
- No prior verifier result or external author packet is needed to supply a missing step; the complete mathematical derivation is embedded.

## 24. lem:all-pair-frequency-separation

Status: checked; no critical errors or gaps.

- The geometry A is fixed by the pair alone and nonempty; v=U_D restricted to A is nonzero by connected-exterior analyticity and the incident asymptotics, and belongs to H_0¹(A).
- Assuming A_infinity=0, differentiated equations make W homogeneous on E. On a containing sphere both undifferentiated difference Cauchy traces vanish, so kernel-frequency terms cancel in the differentiated exterior representation.
- The resulting W is outgoing at k with far field A_infinity; its assumed zero far field implies W=0 throughout E.
- w=dot U_D then has zero values on all ∂A by the same trace transfer; the cutoff proof requires only bounded smooth traces/gradient and hence also gives w∈H_0¹(A) for the inhomogeneous equation.
- Weak testing first on C_c^infinity(A), then by H_0¹ density, gives B_k(v,w)=0 and B_k(w,v)=2k∫|v|².
- Because k is real, B_k is Hermitian; since k>0 and v is nonzero, these two identities contradict one another. Thus the derivative is nonzero for every distinct matching pair, independently of Q.

## 25. lem:all-pair-common-dilation

Status: checked; no critical errors or gaps.

- The exact coefficient-one scaling formula agrees with the earlier checked formula and gives B_c=kA_infinity at coincidence.
- For every t>0 the common prefactor has modulus t, hence ||ΔF_{t,c}||=t||ΔF(·;d,tk)|| independently of c.
- The fixed-shape Banach-valued Taylor expansion with A_infinity≠0 gives a positive linear lower bound near k.
- Using h=k(t-1) and keeping t bounded below near 1 gives positive scale lower-bound constants and a neighborhood uniform over all centers.

## 26. lem:finite-frequency-direction-contact-budget

Status: checked; no critical errors or gaps.

- Every matched jet from the chosen oriented D restricts to the same H_0¹(A), with weak eigenvalue q_i².
- At each frequency, distinct base directions give the asserted complex independent jet space. Positive distinct frequencies have distinct squared eigenvalues.
- Testing eigenfunctions in both orders (and conjugating one identity) gives zero L² inner product between distinct frequency groups; their gradient inner product is then also zero.
- These mutually orthogonal groups form a direct sum of dimension Σm_i; its form at K is Σ(q²-K²)||z_q||²≤0.
- Cube projection at K bounds that dimension by M_L(K). If Z_K had more elements, a finite choice of M_L(K)+1 with m_i=1 would contradict this, without any need for compactness as q approaches zero.

## 27. lem:local-common-similarity-classification

Status: checked; no critical errors or gaps.

- For x=tRy+b, the factor exp(ikb·d) and parameters (R^(-1)d,tk) give exactly exp(ikx·d) and the correct physical PDE, boundary and radiation.
- Far-field covariance is t exp(ikb·(d-omega))ΔF(R^(-1)omega;R^(-1)d,tk); the positive amplitude and nonzero phase make vanishing equivalent to the transformed matching event.
- For K>k, the proved finite Z_K isolates (k,d) in an open product neighborhood contained in (0,K)×S².
- Continuity of (t,R)↦(tk,R^(-1)d) yields a neighborhood of (1,I) where the only matching transformed event is (k,d), independently of translation b.
- That equality is exactly t=1 and Rd=d; conversely these conditions return the original matching event, proving both directions for every b.

## 28. thm:finite-contact-dilation-and-rotation-separation and its scope

Status: checked; no critical errors or gaps.

- Every one of the five final clauses follows from the checked preceding lemmas with the specified real/complex counts and original coefficient-one incident wave.
- The first derivative frequency conclusion is independent of relative intensity; rotation requires precisely the stated nonzero tangent a×d.
- No pair-independent positive lower coefficient, arbitrary antipodal real doubling, or additional data at the original measurement is asserted.
- The theorem allows isolated matching events and does not establish or disprove existence of such a pair.

## 29. thm:complete-original-class-variation-constraints

Status: checked; no critical errors or gaps.

- The first component follows from the full plane-moment, relative-pressure, mass and dilation chain; the second follows from the geometric Dirichlet-space, jet independence, weak compatibility, contact and covariance chain.
- Their hypotheses agree with the supplied Statement. Connected exteriors are used for continuation; one-sided smooth compact boundaries for traces and regular openness; boundedness for common spheres/cube; real positive k for Hermitian compatibility and distinct squared eigenvalues; coefficient-one planes for independence and covariance; immersion and axis transversality only for perturbation claims.
- The combined conclusion retains the conditional scope and permits a nonnested zero-Q case while still proving the all-pair nonzero frequency derivative.
- No auxiliary finite-mode diagnostic, previous verdict, numerical residual, hidden eigenvalue assumption, smoothness of a symmetric difference, or unproved equality inside a bounded common-exterior pocket is a carrying dependency.
- No first unsupported mathematical implication has been found in the submitted scoped chain. The explicitly unresolved original uniqueness/existence arrow is outside that chain.
