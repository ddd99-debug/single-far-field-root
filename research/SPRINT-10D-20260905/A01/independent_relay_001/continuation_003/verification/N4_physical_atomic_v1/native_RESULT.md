# C003-ATOMIC independent verification

Terminal verdict: PROVED

Run_id: 20260908T144105Z_bfeffe38035f
RH_MODE: RETHLAS_ONLY
Role: independent proof verifier; supplementary physical-interface reviewer requested as gpt-6-astra with ultra reasoning.
Allowed history: supplied statement, proof and contract, required verification skills, and artifacts inside this isolated verification workspace. No author history or other workspaces were consulted.

## Theorem statement

For every fixed k>0 there exist two disjoint nonempty bounded obstacles D_1,D_2 in R³, each with a real-analytic boundary diffeomorphic to S² and connected exterior, and a nonzero positive finite atomic distribution T on S², such that the physical sound-soft far-field operators satisfy F_{D_1}T=F_{D_2}T=0. More precisely, T can be chosen as (1/2)∑_{m=1}^M q_m(δ_{ν_m}+δ_{-ν_m}), where ν_m∈S²∩Q³, q_m are positive rational numbers and ∑q_m=1. Its entire incident field is P(x)=∑q_m cos(kν_m·x). The obstacles are exact translates under a period of P, and the physical scattered field for P is identically zero for both. In particular T is not an L² density, so the implication that the distributional kernel of F_{D_1}-F_{D_2} consists only of L² densities is false even for actual admissible smooth obstacle operators. The statement is an existence construction with exact inequalities, not a numerical certificate. The incidence P is a finite standing-wave sum and is not the prescribed coefficient-one plane wave exp(ikx·d), for any d∈S². The original full fixed-plane-wave uniqueness/counterexample problem is not resolved.

## Hypotheses and dependency boundary

The frequency k is an arbitrary fixed positive real number and the ambient space is R3. The incidence may be the stated positive finite antipodal atomic distribution. The physical sound-soft operators use full complex far-field columns with the same angular normalization. Every geometric property of the obstacles is established by the construction.

The proof uses compactness and rational density, differentiation of a bounded smooth integrand over the probability sphere, elementary trigonometric inequalities, the intermediate value theorem, the real-analytic implicit function theorem, linearity of scattering, and exterior Dirichlet uniqueness. For the latter, the needed assumptions are real k>0, a bounded smooth obstacle with connected exterior, and an outgoing homogeneous Helmholtz solution with zero Dirichlet trace. Green's imaginary flux identity, the outgoing far-field asymptotic, Rellich outside a ball, and unique continuation establish uniqueness. No interior nonresonance hypothesis is imported.

The submitted proof cites no external paper. Accordingly there is no external-paper statement to submit to the arxiv-first reference-search procedure. The standard results were checked with their exact hypotheses. A supplemental check of exterior uniqueness and the incident-field formulation agrees with [Scherzer, Inverse Problems, section 5.2.4, Theorems 5.23-5.24](https://www.csc.univie.ac.at/files/InverseProblems_SS15/InverseProblems_full.pdf). This is corroborating reference evidence; the proof already states the dependency and its justification.

## Sequential deduction checks

The following checks follow the supplied mathematical order. Each has zero critical errors and zero gaps.

### Statement: hypotheses and quantifiers

- Spatial dimension is three.
- k is an arbitrary fixed strictly positive real number.
- Existence is asserted for a finite positive atomic incident distribution, not for a prescribed single plane wave.
- F_D is the physical sound-soft full complex far-field operator, extended to atoms by its plane-wave columns.

The proof must use k>0 for scaling, nonzero translation and the single-plane-wave comparison; all geometric properties are to be constructed rather than assumed.

### Definitions and elementary dependencies

1. **The normalized surface measure and evaluation convention are consistent.** dμ=dS/(4π) is a probability measure; a Dirac distribution evaluates the exponential and has mass one independently of this normalization. An L2 density defines a distribution by integration against the same measure.

2. **Finite atomic superposition defines the operator on every input used.** For a finite sum of atoms, summing the physical plane-wave scattered fields solves the exterior equation with the summed Dirichlet boundary data and satisfies the outgoing condition; uniqueness identifies its far field with the sum of columns.

3. **The stated analytic implicit function theorem applies in sphere charts.** The unknown is the scalar radius; the parameters are local analytic coordinates on S2 and the required radial partial derivative will be verified.

4. **Exterior Dirichlet uniqueness has the correct hypotheses.** For real k>0, the difference of two radiating solutions has homogeneous Dirichlet data. Green's imaginary identity has zero obstacle-boundary contribution, the outgoing flux gives zero far field, Rellich gives vanishing outside a ball, and unique continuation on the connected exterior gives vanishing everywhere. No interior eigenvalue exclusion is needed.

### lemma C003-A1: spherical integral and rational quadrature

1. **J(y)=∫cos(ν·y)dμ(ν).** Rotation invariance reduces the normalized angular integral to (1/2)∫[-1,1] cos(|y|t)dt=sin(|y|)/|y|; the integral is one at y=0.

2. **The gradient identity holds, including at the origin.** The derivative of the integrand is -ν sin(ν·y); its norm is bounded by one on the finite measure sphere, allowing differentiation. The integral formula supplies the smooth extension at zero.

3. **Rational unit vectors are dense.** The displayed stereographic expression has squared norm one, is rational at rational (u,v), parametrizes the sphere minus one pole continuously, and the omitted pole is rational and is also approached by the image.

4. **A finite measurable partition with rational centers exists.** Compactness gives a finite subcover of open δ-balls centered at rational unit vectors. Assigning each point to its first covering ball is a measurable finite partition. Removing zero-measure cells preserves all integrals and total mass; every retained weight a_m is strictly positive.

5. **The value and gradient errors are bounded in Euclidean norm.** The mean value bound gives |cos(ν·y)-cos(ν_m·y)|≤|y||ν-ν_m|≤4δ. Splitting ν sin(ν·y)-ν_m sin(ν_m·y) gives ≤|ν-ν_m|+|(ν-ν_m)·y|≤5δ. Integrating and summing masses one preserves these bounds.

6. **Strictly positive rational probability weights approximate the a_m.** In a finite simplex with each a_m>0, approximate the first M-1 coordinates closely enough that their errors and their sum leave the last coordinate positive; set the last rational weight to the exact remainder. The total l1 error can be less than 1/1000. For M=1 the weight is already one.

7. **The rational-weight perturbation respects both required tolerances.** The cosine and the norm of -ν_m sin(ν_m·y) are each at most one, so the added error is less than 1/1000. With δ=1/2000, total errors are at most 3/1000 and 7/2000, respectively, strictly below 1/100.

8. **C is a fixed finite real-analytic entire Helmholtz solution with C(0)=1.** The chosen finite rational weights sum exactly to one; every real unit ν_m satisfies Δcos(ν_m·y)=-cos(ν_m·y). No limiting incidence is substituted.

### lemma C003-A2: exact analytic nodal sphere

1. **Both endpoint signs have exact margins exceeding 1/100.** j(5π/6)=3/(5π)>21/110>1/100 from π<22/7. Likewise j(7π/6)=-3/(7π)<-3/22<-1/100.

2. **The trigonometric shell bounds are correct.** For 5π/6≤r≤7π/6, cos r≤-√3/2<-4/5 since 3/4>16/25, and |sin r|≤1/2.

3. **The numerator of j' is strictly below -3/2.** r cos r-sin r≤-(4/5)r+1/2. Since r≥5π/6>5/2 using π>3, the right side is strictly below -3/2.

4. **The displayed quotient bound has the correct inequality direction.** 0<r≤7π/6<11/3, so r²<121/9. For the negative numerator N<-3/2 this gives N/r²<(-3/2)/r²<(-3/2)/(121/9)=-27/242.

5. **A1 transfers both endpoint signs and radial monotonicity to C.** The entire shell is in |y|<4. At y=rω, ∂r C=ω·∇C and ω·∇J=j'(r). The gradient error is therefore less than 1/100 in radial derivative, giving ∂r C<-27/242+1/100=-1229/12100<0. The endpoint value errors cannot reverse either strict sign.

6. **There is exactly one radial root in the specified interval for every ω.** C(rω) is continuous; opposite endpoint signs give a root by IVT and the strictly negative derivative on the whole interval gives uniqueness.

7. **The local roots define a global real-analytic R.** In every real-analytic sphere chart, (r,ω)↦C(rω) is real analytic and its radial derivative at the root is nonzero. The implicit function theorem gives local analytic branches. Since each branch is in the same open interval, the previously proved unique root makes branches agree on overlaps.

8. **The radial graph is an embedded real-analytic sphere.** R>5π/6>0. For a tangent vector v, d(Rω)[v]=dR[v]ω+Rv, whose tangential component is Rv; hence the derivative is injective. Directions distinguish points, and x↦x/|x| is the analytic inverse on the image, so the map is an analytic embedding and diffeomorphism to S2.

9. **D_* is nonempty, bounded and open, with exactly the displayed boundary.** It contains B_(5π/6) and lies in B_(7π/6). The origin is interior. Away from the origin, continuity of R makes |x|-R(x/|x|) a continuous defining function; points with strict negative/positive value are interior/exterior, and each zero is approached from both sides radially.

10. **The exterior is connected.** In each direction the exterior consists of radii greater than R(ω) (or at least R(ω) if the boundary is included). Any two exterior points can move radially outward to one common sphere of radius greater than their radii and 7π/6, and join on that sphere. All segments remain outside the obstacle.

11. **Additional interior zeros do not invalidate the constructed obstacle.** Only the exact trace on the outer analytic graph and connectedness of its exterior are required. The obstacle is defined by the radial graph, not by an assumed nodal domain.

### lemma C003-A3: exact periodic physical realization

1. **A common positive integer denominator L exists.** Only finitely many rational coordinates occur, so a positive common multiple of their denominators makes every coordinate of Lν_m integral.

2. **P solves the physical equation at the same prescribed k.** P(x)=C(kx) satisfies ΔxP=k²(ΔyC)(kx)=-k²P. Since k>0, scaling defines legitimate nonempty bounded obstacles.

3. **t is a nonzero exact period.** For t=(4πL/k)e1, kν_m·t=4πL(ν_m)1∈2πZ for every m. Hence each cosine and their sum are invariant under translation by t.

4. **Both geometric obstacles satisfy the stated hypotheses.** Positive dilation and translation preserve analytic spherical boundaries, openness, boundedness, nonemptiness and connected exteriors. Their bounding-ball center separation is 4πL/k with L≥1, greater than the sum of radii 7π/(3k), so even their closures are disjoint.

5. **P has exact zero trace on both boundaries.** On ∂D1, kx belongs to the exact root graph ∂D*. On ∂D2, write x=z+t with z∈∂D1 and use exact periodicity. Neither equality invokes a numerical root approximation.

6. **Zero is the physical scattered solution on each full exterior.** For the entire incident solution P, u^s=0 satisfies (Δ+k²)u^s=0, u^s=-P=0 on the boundary and the Sommerfeld outgoing condition. Uniqueness applies to the connected analytic obstacle exterior for k>0, including interior Dirichlet eigenfrequencies.

7. **The specified atomic T is an admissible nonzero positive finite distribution.** Every coefficient q_m/2 is a positive rational number. Evaluation at the constant function one gives mass ∑q_m=1. Repeated or antipodal duplicate directions merely add positive masses and do not cause cancellation.

8. **H[T] is exactly P with the stated normalization.** For each m, (e^(ikx·ν_m)+e^(-ikx·ν_m))/2=cos(kν_m·x). Summing with q_m gives P; H[δν] is exactly the exponential by definition.

9. **T cannot be an L2 density.** Any L2 function on the finite measure sphere is in L1 and defines an absolutely continuous finite measure. Equality as distributions would imply equality of these measures, but each support point of the positive finite atomic measure has positive mass while surface measure gives every singleton mass zero.

10. **The physical operator equalities and difference-kernel conclusion follow.** The finite linear combination of physical plane-wave scattered fields is an outgoing solution for incident P, hence equals the zero scattered solution by uniqueness. Its far field is precisely F_Dj T. Both values are zero, so (F_D1-F_D2)T=0 with T outside L2.

11. **The result does not produce the prescribed coefficient-one plane wave.** P is real on all real x and P(0)=1. For every unit d, k>0 makes x=πd/(2k) a valid point where e^(ikx·d)=i, which is nonreal. Thus P differs from every such plane wave.

### theorem C003-ATOMIC; scope limitations and reproducibility

1. **The conclusion uses the lemmas in established order without circularity.** A1 constructs a single finite rational incidence; A2 constructs its exact analytic zero boundary using strict inequalities; A3 scales at arbitrary fixed k>0, translates by a common period, and verifies the physical and distributional claims.

2. **All requested hypotheses and quantifiers are preserved.** The proof works for every prescribed positive real k. Rational directions and weights are selected before k-dependent scaling. Every required property of the two obstacles and T is proved; no numerical certificate or unproved object-existence premise is substituted.

3. **The regularization counterexample has the stated scope.** A common non-L2 atomic null input supplies a non-L2 input in the difference kernel. The proof makes no assertion about a single prescribed Dirac δd, and the real-valued incident-field check explicitly excludes the original plane-wave incidence.

4. **The existential reproduction instructions are sufficient for this existence theorem.** Finite rational nets and positive rational simplex approximants exist with the exact displayed margins. Once fixed, C, its implicit exact root graph, its rational common denominator and the scaled period define exact objects. No explicit list of atoms or numerical solver is needed by the statement.

### Supplementary independent physical-interface audit

No critical errors or gaps. Reviewer reconstructed normalization, finite-column superposition, fixed-k scaling, rational exact period, disjointness of closures, zero outgoing scattered field, uniqueness with no interior eigenvalue restriction, positive atomic non-L2 input and difference-kernel consequence.

The primary verifier independently derived the same conclusions. The report accepts the reasoning, not reviewer agreement as proof. The original prescribed-plane-wave question concerns the difference operator on δ_d; no membership of δ_d in the individual common nullspaces is asserted or inferred.

## Scope limitations

The accepted result is the exact existence of a positive finite atomic standing-wave input that scatters trivially from two disjoint analytic obstacles. This refutes the proposed universal distribution-to-L2 regularization of the difference kernel for the admitted physical operators. It is not a numerical certificate and it is not a formal Lean proof.

The original prescribed-plane-wave question concerns equality of two far fields, equivalently the difference operator on the single input delta_d. This construction supplies no such equality. Its common-nullspace input is a finite positive combination of antipodal atoms. No conclusion about delta_d in either individual nullspace is asserted or inferred.

## First unproved or false line

None in the scoped theorem C003-ATOMIC. No critical error and no gap were detected. The original fixed coefficient-one plane-wave problem remains outside this proved scope.

## Reproducibility and evidence

- The unmodified native input is [prompt.md](prompt.md); its statement and proof match the user-submitted text.
- The machine verdict is [verification.json](verification.json).
- Detailed structured checks are [audit_records.json](audit_records.json); native tool validation and write responses are [OUTPUT_TOOL_RECORDS.json](OUTPUT_TOOL_RECORDS.json).
- Run memory is ../../memory/20260908T144105Z_bfeffe38035f/, with statement_checks, reference_checks, verification_reports, failed_checks and events channels. The failed_checks channel contains no findings.
- Reproduce the argument by choosing any rational 1/2000-net, positive rational simplex weights with l1 error less than 1/1000, and the exact root R(omega) in (5pi/6,7pi/6). Verify the displayed value/gradient margins, derivative bound, rational common denominator and translation. An explicit atom list is not required by the existential theorem.
- No numerical experiment, executable mathematical claim, package installation or formalization was performed. There are consequently no computational proof logs or computational source code to supply.
- CHECKSUMS.sha256 covers the immutable input, generated report artifacts, and the run memory files. The native runner's live log.md is excluded because it may continue to be written after this verifier returns.
- No canonical control state, frozen input, Git branch, other workspace, publication state, or Goal status was changed.
