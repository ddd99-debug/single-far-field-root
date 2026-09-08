# Independent verification result

Terminal verdict: PROVED

Scope: the submitted theorem only. Native JSON verdict: correct.
Run_id: 20260908T142704Z_b63c43749fa8
RH_MODE: AUDIT_RH
Model policy: gpt-6-astra / ultra; both independent helpers were explicitly launched with that pair.
Allowed history: supplied statement and proof, local verifier contract and skills, current-run artifacts, and independently retrieved primary source. No historical author verdict is a premise.

## Theorem statement and hypotheses

# One-column time reversal closes without determining the operator
Fix the original real k>0 and d in S^2. With u^s(r theta)=exp(ikr)A(theta,eta)/r+O(r^-2), alpha=k/(2*pi), Fh(theta)=integral A(theta,eta)h(eta)dS_eta, S=I+i*alpha*F, Jh(theta)=conjugate(h(-theta)), H[h](x)=integral exp(ik x dot eta)h(eta)dS_eta. For two original admissible sound-soft obstacles at this fixed k,d with equal complete complex columns A_j(theta,d)=a(theta), q=p_-d-i*alpha*H[Ja] has total field conjugate(U_j) in the jth exterior and common far field Ja, with generalized density g=delta_-d-i*alpha*Ja. The operation Sf=w -> S(Jw)=Jf is an antilinear involution on incident data. Starting from S delta_d=delta_d+i*alpha*a, closure under that operation and complex linear combinations is exactly span_C{delta_d,g}, containing no nonzero L^2 density. This describes only the specified closure. Moreover for the same k,d there are distinct compact normal injective operators F_1,F_2 with dense range, jointly real-analytic reciprocal kernels A_j(theta,eta)=A_j(-eta,-theta), unitary S_j=I+i*alpha*F_j and S_j^*=JS_jJ, with same nonzero d-column but different (-d)-columns. Their common-input equality space in L^2 has codimension one and contains no dense incident family. The construction is auxiliary with no asserted obstacle realization; it refutes propagation from listed abstract properties and one column, and neither supplies a physical equal-data pair nor proves obstacle uniqueness.

The physical portion uses real k>0, d in S^2, alpha=k/(2*pi), coefficient-one incidence and the stated area-measure convention. Smooth sound-soft obstacles and connected exteriors supply the Dirichlet trace and continuation hypotheses. The abstract portion quantifies over every such fixed k,d and does not require obstacle realization. No injectivity of a physical far-field operator is assumed.

## Dependencies and ordered verification

The complete append-only findings are in the native statement_checks and reference_checks channels and their snapshots in audit_records/. Reference-dependent records were discharged by the final resolution record.

### 1. Definitions and primary-source input

1. The stated inner product makes J=CR an antilinear isometric involution; reflection preserves area measure and commutes with conjugation.
2. Reciprocity implies the adjoint kernel identity F*=JFJ: the kernel of JFJ is conjugate(A(-theta,-eta))=conjugate(A(eta,theta)).
3. Antilinearity changes i to -i, so JSJ=I-i alpha F*=S*. From unitarity SJS=J and JSJS=I.
4. Real k, sound-soft Dirichlet traces, connected exterior, and fixed far-field normalization are material physical hypotheses. Interior Dirichlet nonresonance is not used in the algebra; the cited source scope remains to be checked independently.

Final status: checked; no critical error or gap.

### 2. Generalized plane-wave densities

1. For a jointly smooth kernel on the compact sphere, pairing the eta-variable with a distribution defines a smooth theta-function continuously.
2. J acts on distributions by conjugation and pullback under reflection; delta_eta is taken to delta_-eta.
3. The adjoint expression I-i alpha F* and S extend on distributions. S*S-I and SS*-I are smoothing operators; vanishing on L2 implies their smooth kernels vanish identically. This proves the extension without applying an L2 norm to a mass.
4. The same composition and reflection arguments extend S*=JSJ and SJS=J.

Final status: checked; no critical error or gap.

### 3. lem:known-time-reversed-incidence

1. J(delta_d+i alpha a)=delta_-d-i alpha Ja by antilinearity.
2. SJS delta_d=Jdelta_d yields Sg=delta_-d.
3. Sg-g=i alpha Ja and S-I=i alpha F yield Fg=Ja since alpha>0.
4. Equal a for the two physical operators gives exactly the same g and outgoing far field.

Final status: checked; no critical error or gap.

### 4. lem:physical-field-meaning

1. In local oriented frames the surface element is dt dphi, so the angular integral b_theta has endpoint values 2pi rho(±theta). Taylor averaging removes odd tangent powers; the smooth remainder estimates justify smooth endpoint extensions and uniform bounds over finitely many theta charts.
2. Two integrations by parts in t give the displayed outgoing-minus-incoming expansion with coefficient 2pi/(ik r); applying this argument to ik t b_theta gives a radial derivative remainder O(r^-2), consistent with differentiating the leading expression.
3. For rho=Ja, rho(-theta)=conjugate(a(theta)). Since i alpha times 2pi/(ik)=1, the Herglotz incoming coefficient is minus conjugate(a), cancelling the incoming coefficient of conjugate(us).
4. The surviving outgoing coefficient is Ja. Radial derivative control gives the Sommerfeld condition; real k makes conjugate(U) a Helmholtz solution and sound-soft data make its trace zero.
5. Exterior radiating Dirichlet uniqueness identifies the constructed total field. Its Green-flux/Rellich justification and source scope are reserved for independent reference checking.

Final status: checked; no critical error or gap.

### 5. lem:two-cycle-closure

1. T=JS is antilinear and T²=I, and Tdelta_d=g, Tg=delta_d.
2. Every allowed operation preserves the complex span of these two inputs, and each generator is obtained from the initial pair, establishing exact algebraic closure.
3. Because d and -d are distinct sphere points, a combination b delta_d+c delta_-d is represented by an L2 function only if b=c=0; adding the smooth correction -ci alpha Ja does not change this conclusion. This also proves dimension two.
4. The adjoint row S*(Jdelta_d)=Jw follows from S*J=JS; applying S recovers S(Jw)=Jdelta_d, the same reversed direct pair.
5. Neither unitarity nor a known response w gives Sw; the specified closure makes no assertion about all physical consequences.

Final status: checked; no critical error or gap.

### 6. lem:finite-dimensional-reciprocal-block

1. h†h=1 makes I-2hh† a unitary reflection. P is real symmetric and unitary, so Q=P(I-2hh†) is unitary.
2. Ph=(i,-1,1)/sqrt(3)=-conjugate(h) yields Q=P+2 conjugate(h)conjugate(h)^T and exactly the displayed symmetric matrix.
3. h†(1,i,0)=0 and h†(1,-i,0)=-2i/sqrt(3), proving agreement on v and disagreement on its conjugate.
4. (0,1,1) is a Q eigenvector with eigenvalue 1. In the orthonormal complementary basis the diagonal entries are 1/3 and off-diagonal entries -2sqrt(2)i/3; the eigenvalues are (1±2sqrt(2)i)/3.
5. The eigenvalues of iP are ±i. The other iQ eigenvalues have imaginary part 1/3; together with i these exclude 1.

Final status: checked; no critical error or gap.

### 7. lem:analytic-sphere-embedding — basis and extension

1. An orthonormal real frame e1,e2,d exists for every d. v1 has norm one and v1 dot d=-1/sqrt(3).
2. Sphere second and fourth moments give norm one of psi1 and psi2. psi2 is a homogeneous harmonic quadratic because d dot e2=0; the three functions belong to harmonic degrees 0,1,2, respectively, and are orthogonal.
3. psi0,psi2 are real-even; psi1 is imaginary-odd. Each is J-fixed. K, the low-degree sum, and its orthogonal complement L inside that sum are J-invariant.
4. The coefficient of delta_eta on psi_r is conjugate(psi_r(eta)) for the linear-first inner product. Thus the two projections are b(1,±i,0) with the signs as written.
5. Spherical harmonics provide a complete orthogonal decomposition K ⊕ L ⊕ direct-sum_(l>=3) H_l. All blocks have norm one and are unitary, so the direct sum is a well-defined unitary operator.
6. A symmetric matrix in a J-fixed orthonormal basis satisfies S*=JSJ. On other J-invariant summands, conjugating the scalar phase proves the same identity.

Final status: checked; no critical error or gap.

### 8. lem:analytic-sphere-embedding — operator and kernel properties

1. F=(S-I)/(i alpha) is a polynomial in a unitary operator, hence normal. Antilinearity in J gives F*=JFJ. Expansion of both unitary products gives the complete optical identities with the positive i alpha sign.
2. All finite-block phases exclude 1, as do exp(-i/10) and exp(-i exp(-(l+1)^2)). Therefore no F eigenvalue vanishes and the complete spectral decomposition proves injectivity.
3. The high-degree F eigenvalues tend to zero and have finite multiplicities. Finite harmonic truncations converge in operator norm, proving compactness.
4. Every eigenvector lies in the range because its nonzero eigenvalue can be inverted individually. The complete eigenbasis has dense finite span, proving dense range without claiming surjectivity.
5. The finite-block kernels are polynomial restrictions. Rotational invariance, the one-dimensional zonal harmonic subspace, and the projection trace 2l+1 give the addition formula with coefficient (2l+1)/(4pi).
6. For C=2M+1, the recurrence gives |P_(l+1)| <= 2M C^l+C^(l-1) <= C^(l+1), because C²-2MC-1=2M>=0; the initial terms satisfy the bound.
7. The full tail is bounded on |z|<=M by (2l+1)/(4pi alpha) exp(-(l+1)^2)(2M+1)^l, a summable sequence. Uniform convergence on compact complex sets proves an entire function of z and joint real analyticity after z=theta dot eta.
8. On K a kernel written using its symmetric coefficient matrix and J-fixed functions obeys reciprocity by exchanging the two matrix indices. The low-degree complement projector is reciprocal because its J-invariant real form has a J-fixed orthonormal basis; the zonal tail is unchanged under (theta,eta)->(-eta,-theta).

Final status: checked; no critical error or gap.

### 9. lem:analytic-sphere-embedding — columns and equality space

1. Only K differs, and dividing i(Q-P) by i alpha yields exactly (2/alpha)conjugate(h)conjugate(h)^T.
2. The difference annihilates b(1,i,0), so the d-columns coincide pointwise as smooth functions.
3. The common K projection is b/(i alpha)(i-1,-i,-1), which is nonzero and cannot be cancelled by an orthogonal common complement contribution.
4. On b(1,-i,0) the difference is -4ib/(alpha sqrt(3))conjugate(h), proving the (-d)-columns differ.
5. The bounded nonzero rank-one difference has a closed kernel of complex codimension one. A subset of that proper closed subspace cannot be dense in H.

Final status: checked; no critical error or gap.

### 10. Scope and first unresolved physical implication

1. Fg=Ja expands to Fdelta_-d-i alpha F(Ja)=Ja. The pair supplies their combination and does not determine either summand by the specified operations.
2. The constructed operator pair refutes any universal dense-propagation inference using only the listed abstract properties and common column.
3. Additional constraints coming from actual sound-soft obstacle realization are not addressed. The stated first open physical implication is outside the scoped theorem, not an omitted premise in its proof.
4. Historical controller and author-audit reports are expressly not premises and are not relied upon by this verification.

Final status: checked; no critical error or gap.

### 11. Reproducibility

1. The symbolic matrix data, explicit harmonic embedding, entire-tail estimate, and rank-one formula suffice to reproduce the mathematical construction.
2. The referenced author script/output and historical records are supplementary provenance assertions; this verifier does not treat their claimed existence or success as proof evidence and does not require them to justify any theorem step.
3. No numerical residual, plot, model consensus, or hidden axiom is used as a mathematical premise.

Final status: checked; no critical error or gap.

### 12. thm:one-column-operator-boundary

1. The first two lemmas give exactly the prescribed q, its total fields and far field for both obstacles at the original k,d and normalization.
2. The closure lemma gives precisely the two-dimensional algebraic span and its trivial L2 intersection, with JS invariance.
3. The two construction lemmas supply all abstract properties simultaneously for every fixed alpha>0 and d, including a nonzero common d-column, a different (-d)-column, and codimension-one equality space.
4. The final theorem preserves the explicit nonrealization limitation and makes no original obstacle uniqueness or counterexample claim.

Final status: checked; no critical error or gap.


## External reference audit

Both full cited statements were submitted to search_arxiv_theorems before built-in web search. The returned theorems did not match the cited acoustic setting and normalization. The named primary PDF was then found, downloaded into this run, and inspected in extracted text and rendered pages. Reference comparisons and raw arXiv responses are preserved in source/ and audit_records/.

- Definitions and primary-source input — reciprocity, Lemma 3.3, Theorem 3.4, S identity: The source uses the coefficient-one plane wave, area measure on the unit sphere, and the stated far-field normalization. Its Dirichlet analysis supplies the two operator identities and unitarity; no interior nonresonance assumption occurs in these proofs. Theorem 3.2 concerns injectivity separately and is not imported. Analytic dependence is stated on p.72. Connected exterior is imposed in the submitted proof for continuation.
- Definitions and primary-source input; lem:physical-field-meaning — Rellich and exterior uniqueness: Theorem 3.1 eliminates a radiating Helmholtz field with zero far field. Its harmonic proof and continuation apply on the required connected exterior. The submitted Green-flux argument supplies the additional homogeneous Dirichlet uniqueness deduction.

Source: [Colton, MSRI Publications 47 (2003)](https://library.slmath.org/books/Book47/files/colton.pdf).

## Scope limitations and first open arrow

There is no first unproved or false line inside the submitted scoped theorem. The sole first open arrow for the original physical route is: actual complete sound-soft obstacle realizability supplies additional constraints that turn one-column equality into information sufficient to exclude the original physical pair.

This audit supplies neither a physical equal-data pair nor an obstacle uniqueness theorem. It makes no canonical control-state change or promotion of the original target. The author-side script and historical workflow claims are not used as proof evidence; the symbolic formulas were reconstructed directly.

## Reproducibility and audit evidence

Read the exact supplied proof in prompt.md, then statement_checks.jsonl and reference_checks.jsonl in audit_records/. Reconstruct the finite matrices and sphere embedding from the displayed formulas and use the summable bound (2*l+1)/(4*pi*alpha)*exp(-(l+1)^2)*(2*M+1)^l for the full kernel tail. No floating-point certificate is used.

source/colton_msri_2003.pdf is the independently downloaded source. Printed pages 70-72 and 80-83 correspond to PDF pages 4-6 and 14-17 (one-based). Installed pdftotext and pdftoppm were used; no package or runtime was installed. source/retrieval_log.json records the source and rendering commands. CHECKSUMS.sha256 covers the fixed delivered verification artifacts; the externally maintained live log.md is excluded.

The native output schema was validated before verification.json was written. The final JSON contains empty critical_errors and gaps and an empty repair_hints string, as required for correct.

