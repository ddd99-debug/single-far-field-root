# Independent proof verification

Terminal verdict: **PROVED**

Run_id: 20260908T143815Z_1f5a956a3189

RH_MODE=AUDIT_RH. Allowed history: the user-supplied statement and proof, verifier instructions, and independently retrieved primary source. Mathematical review roles used gpt-6-astra / ultra. This report is a local scoped audit, not a canonical project-state promotion.

## Theorem and hypotheses

# An exact reciprocal-unitary pair with the minimal common distributional inputs

Fix k>0, d in S^2 and alpha=k/(2*pi). Put H=L^2(S^2,dS), with inner product (h,v)=integral h*conjugate(v), linear in its first argument. Let (Jh)(theta)=conjugate(h(-theta)), extended to distributions, and let delta_d denote the Dirac distribution at d.

There exist two distinct operators F_1,F_2 on H with kernels K_1,K_2 and the following properties.
1. Each F_j is compact, normal and injective with dense range. Each K_j extends to an entire function on C^3 cross C^3 and obeys K_j(theta,eta)=K_j(-eta,-theta) for real unit vectors.
2. S_j=I+i*alpha*F_j is unitary and S_j^*=J*S_j*J. In particular F_j-F_j^*=i*alpha*F_j^*F_j=i*alpha*F_j*F_j^*.
3. The Hermitian real part Re F_j=(F_j+F_j^*)/2 is strictly negative: (Re F_j h,h)<0 for every nonzero h in H.
4. The prescribed d-columns agree and are nonzero: F_1 delta_d=F_2 delta_d=a!=0. Their (-d)-columns differ.
5. The common-input equality kernel on all distributions is exactly ker_(D'(S^2))(F_2-F_1)=span_C{delta_d,J*S_1*delta_d}=span_C{delta_d,delta_-d-i*alpha*Ja}. Consequently F_2-F_1 is injective on H: no nonzero L^2 incident density has the same response for both operators.

The construction is auxiliary. No F_j is asserted to be the scattering operator of any sound-soft obstacle. It shows that the listed full operator identities, kernel analyticity, injectivity, dense range and negative real part do not force any additional common input beyond the two distributional inputs required by reciprocity and unitarity. The original physical uniqueness/counterexample problem is unresolved.

## Evidence and decision

The sequential audit checked nine textual items, including six lemmas and the final theorem, with 82 recorded deduction checks. No mathematical critical errors or gaps were found. The verdict in verification.json is correct.

The proof is exact and analytic. No numerical truncation, floating-point agreement, model consensus, or unrecorded formal axiom is used as mathematical evidence. The two independent subaudits are advisory checks; the root verifier reconstructed all deductions before adjudication.

## Sequential deduction checks

### Statement and definitions

1. Frozen assumptions: k>0, alpha=k/(2*pi)>0, d real unit, H complex L2 on real S2 with surface measure and first-slot-linear pairing.
2. J is conjugate-linear, antiunitary and involutive; H_R=Fix(J) is a real Hilbert space and h=(h+Jh)/2+i(h-Jh)/(2i).
3. Distribution convention (u,v)=u(conjugate(v)) agrees with the H pairing; (Ju,v)=conjugate((u,Jv)) and J delta_d=delta_-d.
4. Symmetrizing any ambient representative by p(z) -> [p(z)+conjugate(p(-conjugate(z)))]/2 gives real even coefficients and imaginary odd coefficients without changing a J-real restriction.
5. All requested conclusions concern auxiliary operators only. Physical sound-soft realization is expressly excluded.
6. The cited physical identities are marked motivation only and are queued for independent external-reference audit; no previous audit is admitted as evidence.

Critical errors: none. Gaps: none.

### lem:polynomial-approximation

1. At fixed theta, dS integration of a function of t=theta dot eta is 2*pi times its integral on [-1,1]; integral of Q_N is 1.
2. For 0<rho<=2, theta dot eta=1-|theta-eta|^2/2 bounds the exterior mass by (N+1)*(1-rho^2/4)^N; it tends uniformly to zero. Larger rho has empty exterior.
3. Positivity, unit mass and uniform continuity split the approximation error into a small local modulus and a vanishing exterior contribution.
4. T_N h is a finite spherical polynomial since Q_N is a degree-N polynomial in theta.
5. Rotational invariance implies T_N U_g=U_g T_N; differentiating on smooth functions gives commutation with each rotation vector field and every finite word.
6. Applying the uniform approximation to each derivative word proves uniform convergence of those derivatives.
7. Rotation fields span tangent planes, so local coordinate derivatives are finite sums of rotation words with smooth coefficients; a finite cover proves convergence in every smooth seminorm.
8. Q_N is real and Q_N(-theta,-eta)=Q_N(theta,eta), hence T_N J=J T_N.
9. Finite-chart smooth approximation gives L2 density of smooth functions; uniform polynomial approximation then gives L2 polynomial density, including the J-real subspace.

Critical errors: none. Gaps: none.

### lem:entire-smoothing-cayley

1. Norm A<1 gives R=sum_(m>=0)(iA)^m on H; R commutes with A. Its adjoint is (I+iA)^-1, and all these bounded functions of A commute.
2. Multiplication of the Cayley factors gives S*S=SS*=I. Antilinearity and JAJ=A give JRJ=R* and JSJ=S*.
3. F=(2/alpha)AR is compact. Commutation with R*,A makes FF*=F*F. Injectivity of A and invertibility of R,R* prove ker F=ker F*={0}; ran F is dense.
4. Re F=(2/alpha)A(I+A^2)^-1=(2/alpha)R*AR. Since R is invertible and alpha>0, its quadratic form is strictly negative on nonzero vectors.
5. Expanding both unitarity products gives F-F*=i*alpha F*F=i*alpha FF* with the stated sign.
6. AR=A+iARA and R-I=iA-ARA hold because A commutes with R.
7. Entire K_A on C3xC3 gives locally holomorphic H-valued row and column functions by uniform local power-series convergence over the compact real sphere.
8. The bilinear, not sesquilinear, map (b,c)->integral b Rc is bounded by ||b|| ||R|| ||c||. Its application to the two H-valued entire functions proves joint holomorphy of formula (1).
9. Fubini or Bochner integration with bounded R identifies formula (1) with the ARA kernel on the real sphere.
10. Thus F and R-I have entire kernels; their restrictions are smoothing maps D'(S2)->C-infinity(S2).
11. Extending R=I+(R-I) to D' is continuous. Both inverse residuals with I-iA are smooth-kernel operators vanishing on H; testing smooth H functions forces their kernels to vanish pointwise, so both inverse identities hold on D'.
12. JSJ=S* and anti-linearity yield JFJ=F*. Comparing kernels conjugate(K(-theta,-eta)) and conjugate(K(eta,theta)) yields the asserted reciprocity.

Critical errors: none. Gaps: none.

### lem:base-operator

1. Finite harmonic decomposition of spherical polynomials and the preceding density lemma establish completeness of the orthogonal harmonic spaces.
2. The negative real diagonal -epsilon_l with finite-dimensional eigenspaces, epsilon_l>0 tending to zero, gives bounded self-adjoint compact injective A1 with strictly negative quadratic form and norm exp(-1)<1/2.
3. Each harmonic subspace is J-invariant, so real diagonal eigenvalues imply JA1J=A1.
4. Rotational invariance makes the projection kernel zonal of degree l; P_l(1)=1 and trace 2l+1 fix its multiplier (2l+1)/(4*pi).
5. For |s|<=M with M>=1, the Legendre recurrence and P0=1,P1=s imply |P_l(s)|<=(2M+1)^l.
6. On each complex compact set z dot w is bounded; exp(-(l+1)^2) dominates this geometric bound times 2l+1. The kernel series is locally uniformly convergent and entire.
7. The prior Cayley lemma applies. R1-I is smoothing, so f=delta_d+smooth and Jf=delta_-d+smooth.
8. d and -d are distinct for a real unit vector. A linear combination of the two distributions can vanish only when both distinct Dirac coefficients vanish, establishing independence.

Critical errors: none. Gaps: none.

### lem:two-annihilator-density

1. The normalized z_l has norm 1, z_l(d)=c_l, and parity (-1)^l; hence z_e and i*z_o are orthogonal J-real vectors for even e and odd o.
2. R1 is diagonal with eigenvalue 1/(1+i*epsilon_l). The first-slot-linear distribution pairing gives lambda(z_e)=c_e/(1+i*epsilon_e) and lambda(i*z_o)=-i*c_o/(1+i*epsilon_o).
3. The real-coordinate matrix is [[c_e/(1+epsilon_e^2),-epsilon_o*c_o/(1+epsilon_o^2)],[-epsilon_e*c_e/(1+epsilon_e^2),-c_o/(1+epsilon_o^2)]]. Its determinant is formula (5), nonzero, and its inverse gives both coefficients (6).
4. By Cauchy-Schwarz in R2, |u-epsilon_o*v|<=sqrt(1+epsilon_o^2)|lambda(p)| and |v+epsilon_e*u|<=sqrt(1+epsilon_e^2)|lambda(p)|. Each prefactor in (6) is below 2/c_l since epsilon_e,epsilon_o<1/2 and 1+epsilon_e*epsilon_o>=1.
5. The real correction cancels lambda exactly. Orthogonality gives distance sqrt(x^2+y^2); c_e,c_o tend to infinity, yielding approximation of every J-real polynomial in H.
6. Polynomial H-density gives N_R dense in H_R.
7. Fixing e=0,o=1 makes the coefficient maps continuous on J-real C-infinity because f is a distribution; Pi is a real-linear continuous projection into ker lambda, preserves polynomials and fixes that kernel.
8. Applying Pi to J-real polynomial smooth approximants proves smooth density in the J-real lambda-kernel.
9. For smooth h=p+i*q with p,q J-real, (f,h)=lambda(p)-i*lambda(q) and (Jf,h)=conjugate(lambda(p))-i*conjugate(lambda(q)); both vanish exactly when lambda(p)=lambda(q)=0.
10. Thus the complexified polynomial kernel N_C is dense in exactly the smooth joint kernel N.
11. Choose each degree's real harmonic basis to include its zonal vector; multiply odd degrees by i. This provides a countable J-real harmonic basis with the two required low-degree members.
12. Every p in N_R has a finite expansion in that harmonic list and p=Pi p, so the projected list spans N_R algebraically.
13. Real Gram-Schmidt with zero residuals discarded preserves the real algebraic span and J-reality, and every resulting vector remains a finite spherical polynomial.
14. Density proves completeness in H_R and then H, while the complex algebraic span is exactly N_C. Nonuniqueness of the permitted basis choice does not affect the existential statement.

Critical errors: none. Gaps: none.

### lem:negative-analytic-annihilator

1. Each C_n is finite and at least 1. Therefore 0<beta_n<=2^(-n-2), beta_n tends to zero, and sup beta_n<=1/8.
2. The real negative spectral diagonal in the complete J-real basis proves compactness, self-adjointness, injectivity, strict negativity and JBJ=B.
3. On any coordinate polydisc of radius r, for n>=max(1,ceil(r)) the absolute coefficient sum defining C_n bounds both phi_n(z) and phi_n^sharp(w).
4. Thus the kernel-series tail is dominated by sum 2^(-n-2), uniformly on every compact set; finitely many earlier terms are polynomials. The sum is jointly entire.
5. On real w, phi_n^sharp(w)=conjugate(phi_n(w)); uniform convergence identifies the integral kernel with the spectral operator on H.
6. Cauchy estimates on larger polydiscs prove smooth derivative convergence on the sphere. Smooth-kernel operators continuously send D' to C-infinity.
7. Self-adjoint kernel symmetry and distributional duality give (Bu,phi_n)=(u,B phi_n)=-beta_n(u,phi_n), with real beta_n and the stated conjugation convention.
8. If Bu=0 all these coefficients vanish; conversely, zero coefficients imply Bu=0 because Bu is smooth, hence in H, and phi_n is complete.
9. Continuity of u and smooth density of the algebraic span in N identify this condition with annihilation of N.
10. The complex test matrix has columns (a,conjugate(a)) and (b,conjugate(b)), where a=lambda(z0),b=lambda(i*z1). Its determinant a*conjugate(b)-b*conjugate(a)=-2i times determinant (5), hence is nonzero.
11. The conjugate-linear map T:h->((f,h),(Jf,h)) therefore has kernel N and is onto C2. Any conjugate-linear test functional vanishing on N factors through T by a complex-linear functional, so u=c*f+d*Jf.
12. Conversely f and Jf annihilate N by definition. This establishes exactly ker_D' B=span_C{f,Jf}; it is compatible with H-injectivity because no nonzero such combination is L2.

Critical errors: none. Gaps: none.

### lem:exact-common-inputs

1. A2=A1+B is compact, self-adjoint, J-real, strictly negative and injective; its kernel is entire and norm at most exp(-1)+1/8<1, so the Cayley lemma applies to both indices.
2. The noncommutative inverse identity gives R2-R1=R2[(I-iA1)-(I-iA2)]R1=i R2 B R1, with the stated factor order.
3. Since Aj Rj=(Rj-I)/i, subtraction gives F2-F1=(2/alpha)R2 B R1. Both identities extend to distributions via the established automorphisms and equality of smooth residual kernels.
4. R2 invertibility and ker B=span{f,Jf} imply ker(F2-F1)=R1^-1 span{f,Jf}=(I-iA1)span{f,Jf}.
5. The first vector maps to delta_d. Jf=(I+iA1)^-1 delta_-d by anti-linearity; the second maps to S1* delta_-d=J S1 delta_d.
6. The common d-column follows by applying the difference to delta_d; its degree-zero coefficient is (2/alpha)[-epsilon0/(1+i epsilon0)]c0, which is nonzero.
7. Applying J to S1 delta_d=delta_d+i alpha a gives J S1 delta_d=delta_-d-i alpha Ja with the required minus sign.
8. A combination of these two generators consists of Dirac masses at distinct points plus a smooth correction. It can be L2 only if both Dirac coefficients are zero, proving H-injectivity.
9. The same H-injectivity follows directly since R1,R2 are H-invertible and B is H-injective. In particular F2-F1 is nonzero and the operators are distinct.
10. If delta_-d were in the kernel span, its Dirac coefficients force the coefficients to be 0 and 1; the smooth remainder would give Ja=0, contradicting a nonzero. Thus the opposite columns differ.
11. The optional check f_- -Jf=2i A1(I+A1^2)^-1 delta_-d is the direct difference of commuting resolvents; it is smooth and has a nonzero degree-zero coefficient.
12. Since BJf=0 and B is injective on H, that optional difference implies B f_- nonzero and corroborates the opposite-column result.

Critical errors: none. Gaps: none.

### Scope, failure point and reproducibility

1. The construction is existential with explicit permitted choices of harmonic bases and polynomial representatives; after such choices every coefficient and operator is fixed by exact formulas.
2. The summable coefficient bounds establish actual infinite-series convergence; no floating-point residual, truncation or numerical certificate is used.
3. The difference between L2 density and codimension two in the smooth topology is proved, rather than assumed, in the two-annihilator lemma.
4. No obstacle boundary realization is constructed or inferred. The stated open physical arrow is outside the frozen auxiliary target and is not a gap in that target.

Critical errors: none. Gaps: none.

### thm:minimal-common-distributional-inputs

1. Dependency chain: polynomial approximation -> harmonic base and two-annihilator density -> negative analytic annihilator -> exact common-input lemma; entire-smoothing-cayley supplies operator properties for A1,A2.
2. Every property 1-5 is supplied with matching hypotheses and distribution conventions, including entire extension in both ambient complex variables, normality, dense range, strict sign, exact two-dimensional kernel and opposite-column difference.
3. Both k>0 and alpha=k/(2*pi)>0 supply scaling and sign; d in S2 supplies the zonal construction and d!= -d. The theorem needs no unstated hypothesis on k or d.
4. All identities are proved directly. The historical physical citation is not a dependency of this theorem.
5. Conclusion accepted locally subject to completion of the separately required reference audit and aggregation; no promotion of a physical scattering claim follows.

Critical errors: none. Gaps: none.

## External reference and dependency boundary

ArXiv theorem search was attempted first for the referenced formulas. Its returned theorems did not match the cited scalar obstacle setting; none was substituted for the cited result. Built-in web search then located the primary source.

The outgoing normalization is (2-7), p.71; reciprocity is (3-1), p.80; the optical identity is Lemma 3.3, pp.81-82; compactness and normality are Theorem 3.4, pp.82-83; unitarity follows on p.83. The source uses exterior Dirichlet acoustic scattering with a compact obstacle and C2 boundary. These statements are motivation only; the auxiliary operators' properties are proved directly. [Colton (2003)](https://library.slmath.org/books/Book47/files/colton.pdf).

The reference describes reciprocity through Green's theorem and a further reference, rather than displaying a complete derivation there. This audit verifies the formula and its context; it does not authenticate the submitted historical account of an earlier audit. That account is not a mathematical dependency.

## First unproved or false line

None within the stated auxiliary theorem.

The single first open physical arrow remains: same-column equality plus complete sound-soft obstacle realization excludes a distinct original admissible obstacle. It is outside this theorem's scope.

## Reproducibility

Read the supplied proof in its displayed order and compare every deduction against the checks above. Fix any J-real harmonic enumeration containing z0 and i*z1; form the degree-0/1 real projection, discard zero residuals during real Gram-Schmidt, choose the described ambient polynomial representatives, and use the exact C_n and beta_n formulas. The proof's Gaussian and geometric majorants establish the two entire kernels without finite numerical approximation. The Cayley identity and distributional inverse identities then determine the exact equality kernel.

Machine-readable evidence is in ../../memory/20260908T143815Z_1f5a956a3189/statement_checks.jsonl, reference_checks.jsonl, verification_reports.jsonl, failed_checks.jsonl, and events.jsonl. REFERENCE_RETRIEVAL.json records retrieval queries and source locations. CHECKSUMS.sha256 covers this run's result and memory files; paths are relative to the verification workspace.

To check the archive in PowerShell, run the following from the verification workspace:

```powershell
$auditManifest = Get-Content -LiteralPath 'results/20260908T143815Z_1f5a956a3189/CHECKSUMS.sha256'
foreach ($auditEntry in $auditManifest) {
    $auditFields = $auditEntry -split '  ', 2
    $auditActual = (Get-FileHash -LiteralPath $auditFields[1] -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($auditActual -ne $auditFields[0]) { throw ('Checksum mismatch: ' + $auditFields[1]) }
}
```

These checksums establish artifact integrity only; the mathematical evidence is the written proof and its deduction audit. The runtime-owned live log.md is excluded because the host keeps it locked; prompt.md is included as the preserved input artifact.
