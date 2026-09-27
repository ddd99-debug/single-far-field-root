# C087 independent analysis/quantifier countertests

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE, NEW_CONTEXT. Configured gpt-6-astra/ultra, effective backend UNVERIFIED. Authoring role here: independent nonauthor reviewer. No current author draft has been read. These calculations are REVIEWER_AUTHORED_PENDING_INDEPENDENT_CHECK. No candidate review verdict is issued before a complete frozen candidate is supplied.

The original admissible smooth-obstacle problem is UNRESOLVED. Every constructed operator below is an AUXILIARY ANGULAR MODEL. No physical obstacle, matching physical pair, or actual complete zero wall is constructed.

## 1. Exact quantifiers being protected

The target fixes k>0 and d in S² before quantifying over every admissible pair. Equality is K_(D1,D2)(theta,d)=0 for every observation direction theta, where K is the difference of the two complete complex far-field kernels. The requested conclusion is equality of the complete original obstacles. The following weaker facts cannot be substituted:

1. For each fixed pair, almost every incident direction separates it.
2. The full response operators differ.
3. Their difference is injective on an L² density space.
4. Their angular kernels are jointly analytic, reciprocal, or constrained by a unitary scattering operator.
5. A family of L² Herglotz inputs approximates the plane wave after a normalization that changes its coefficient.

Each proposed bridge must retain the fixed d, coefficient one, the physical pair, and the exact domain of each response operator.

## 2. Analytic positive injectivity does not pass automatically to delta_d

### Statement

For any prescribed d in S² there is a compact, strictly positive, injective operator K on L²(S²,mu), mu=dS/(4pi), with a real, symmetric, jointly real-analytic kernel satisfying reciprocity K(theta,omega)=K(-omega,-theta), whose canonical smooth-kernel extension nevertheless satisfies K delta_d=0. Its kernel is the restriction of an entire function of (theta,omega) in C³ x C³.

### Complete construction and proof

Set f(omega)=1-(omega dot d)² and

    k(theta,omega)=f(theta) exp(theta dot omega) f(omega).

The function f is nonnegative and vanishes precisely at +/-d. Thus multiplication by f is injective on L²(mu). The kernel is real, symmetric, entire in the ambient variables, and unchanged by simultaneous sign reversal. These facts give the stated reciprocity identity. Its absolute value on the real product sphere is at most e, so ||K||<=e by two applications of Cauchy-Schwarz (mu has mass one).

The exponential series converges uniformly on the real product sphere. Each polynomial truncation is a finite sum of separated monomials, hence defines a finite-rank operator. Uniform kernel convergence bounds operator-norm convergence because mu has mass one. Therefore K is compact.

For v in L²(mu), expansion of the exponential gives exactly

    <v,Kv> = sum_(alpha in N³) (1/alpha!)
                |integral_(S²) omega^alpha f(omega) v(omega) dmu|².

The inner product is conjugate-linear in the first argument. The exchange of the sum and integrals is justified by absolute convergence: sum |theta^alpha omega^alpha|/alpha! = exp(sum |theta_j omega_j|)<=e, and fv is in L¹(mu). Every summand is nonnegative.

If this quadratic form vanishes, all polynomial moments of fv vanish. Restrictions of polynomials to S² are dense in L²(mu), so fv=0 and then v=0. For clarity, polynomial density here follows by extending a continuous function on S² continuously to a cube using a radial cutoff that vanishes near zero, approximating that continuous function by multivariate Bernstein polynomials, and restricting to S²; continuous functions are dense in L² of surface measure. Bernstein convergence follows directly from uniform continuity and the binomial second-moment bound, so no spectral completeness premise is being smuggled into the construction. This proves strict positivity and injectivity.

For a finite measure nu define (K nu)(theta)=integral k(theta,omega) dnu(omega). For delta_d this is identically zero since f(d)=0. This is the same canonical extension as evaluation of the smooth kernel against a distribution. There is no contradiction with L² injectivity because delta_d is not an L² density.

### Concrete nonzero jet

After choosing coordinates d=e3, theta=e1, and omega(t)=(t,0,sqrt(1-t²)),

    k(e1,omega(t)) = t² exp(t).

Thus the zero column and its first incident-direction derivative vanish, but the second derivative is exactly 2. Replacing f by f^m preserves the proof and makes the first 2m-1 derivatives vanish. No finite incident jet, and in particular no column alone, forces the full analytic kernel to vanish.

### Exact scope and first failed implication

This refutes the abstract implication “injective compact analytic response on L² => no Dirac input in the distributional kernel.” It does not refute injectivity of an actual physical difference on a properly specified distribution space, and it does not refute obstacle uniqueness. That stronger physical property would require its own proof.

## 3. A stronger countertest: two injective analytic reciprocal unitary responses share a nonzero prescribed column

### Statement

For every fixed d there exist distinct operators Q1,Q2 on L²(S²,mu) such that:

- each Qj is compact, normal, injective, and has a jointly entire angular kernel;
- each kernel satisfies reciprocity Qj(theta,omega)=Qj(-omega,-theta);
- Sj=I+Qj is unitary, so Qj+Qj*+Qj*Qj=0;
- the extended operators satisfy Q1 delta_d=Q2 delta_d=-2*1, a nonzero constant function;
- ker_(L²)(Q1-Q2)=span{1}, while delta_d also belongs to the distributional kernel of Q1-Q2.

These conditions include the usual abstract compactness, normality, reciprocal symmetry, and normalized scattering-operator unitarity constraints. They do not assert physical realizability by sound-soft obstacles.

### Proof

Use K from Section 2 and write 1 for the constant normalized unit vector. Let q=K1 and c=<1,K1>. Strict positivity gives c>0. In fact the alpha=0 term of the moment expansion gives c>=(integral f dmu)²=4/9.

Define

    Av = Kv - q <q,v>/c,
    Pv = 1 <1,v>.

The Cauchy-Schwarz inequality for the positive definite inner product [u,v]=<u,Kv> gives

    <v,Av> = <v,Kv> - |<1,Kv>|²/c >= 0.

Equality holds precisely when v is a constant multiple of 1. To see the equality condition without assuming coercivity, the usual Cauchy-Schwarz proof minimizes [v-a1,v-a1]; since [w,w]>0 for w nonzero, equality forces v=a1. Therefore A is positive, ker A=span{1}, A1=0, AP=PA=0, and 0<=A<=K. In particular ||A||<=e.

The kernel of A is a(theta,omega)=k(theta,omega)-q(theta)q(omega)/c. The function q is real and even, since f is even and integration commutes with antipodal reflection. It is entire in theta and contains a factor f(theta). Consequently a is entire, real symmetric, reciprocal, and contains f at both endpoints. It follows that A delta_d=0.

Let tau1=1/(2e), tau2=1/(4e), and define, by the norm-convergent exponential series,

    Sj = I - 2P + (exp(i tau_j A)-I),
    Qj = Sj-I = -2P + (exp(i tau_j A)-I).

On constants Sj=-I. On the perpendicular complement of constants Sj=exp(i tau_j A). Since A is self-adjoint and preserves that complement, multiplication of the absolutely convergent exponential series shows Sj*Sj=I=SjSj*. Thus Sj is unitary and Qj is normal. Expanding Sj*Sj also gives Qj+Qj*+Qj*Qj=0.

To prove injectivity and distinctness without invoking a spectral theorem, factor

    exp(i tau A)-I = i tau A B_tau,
    B_tau = sum_(m>=0) (i tau A)^m/(m+1)!.

For 0<tau||A||<=1/2, ||B_tau-I||<=sum_(m>=1) (tau||A||)^m/2<=1/2. Hence B_tau is invertible by the Neumann series and commutes with A. Therefore ker(exp(i tau A)-I)=ker A=span{1}. Decomposing v=a1+w, w perpendicular to 1, the equality Qjv=0 has orthogonal components -2a1 and (exp(i tau_j A)-I)w. Both vanish, so a=0 and w=0. Thus Qj is injective.

Similarly,

    Q1-Q2 = exp(i tau2 A) [exp(i(tau1-tau2)A)-I]

has L² kernel span{1}. Because the orthogonal complement of constants is nonzero, the difference is nonzero, so Q1 and Q2 are distinct.

Compactness follows because A is compact and its exponential minus the identity is an operator-norm limit of polynomials with zero constant term; P has rank one.

To justify actual analytic kernels rather than only norm convergence, complexify both endpoint variables. On every compact set of complex endpoints the entire kernel a is bounded. For n>=2, the kernel of A^n is an integral over n-1 real sphere variables. Bounding the first and last factors by a compact-dependent constant and all interior factors by a fixed real-sphere bound gives a bound C_R² M^(n-2). Since mu has total mass one, the series sum (i tau)^n a_n/n! converges normally on every compact complex endpoint set. It is therefore entire and represents the operator exponential minus I. Every a_n retains the factors f(theta)f(omega), so its delta_d column vanishes. P has constant kernel one. Thus Qj delta_d=-2*1 exactly.

Symmetry and simultaneous antipodal invariance of the kernels are preserved under powers of the real self-adjoint A, hence under their convergent exponential series. This proves reciprocity for Qj and completes the construction.

### Normalization note

For any positive convention constant gamma, Fj=Qj/(i gamma) satisfies Fj-Fj*=i gamma Fj*Fj and I+i gamma Fj is unitary. Thus a change of standard scattering normalization does not remove the countertest. No claim is made that this full list exhausts the constraints characterizing physical obstacle response operators.

### First unsupported physical arrow

Any terminal argument using only the properties listed above must add a proved obstacle-specific restriction that excludes this phenomenon. The missing statement is not “analyticity” or “unitarity”; it must connect the complete physical boundary/source realization to the exact selected Dirac column.

## 4. Exact cap approximation and the coefficient-one trap

Let d=e3, 0<t<1, Ct={omega: omega_3>=1-t}, and gt=(2/t)1_Ct. For normalized surface measure, mu(Ct)=t/2. Hence

    integral gt dmu=1,
    ||gt||²_L²=2/t,
    integral f gt dmu=t-t²/3,
    integral f² gt dmu=(4/3)t²-t³+t⁴/5.

These identities follow by integrating polynomials in z=omega_3, whose marginal measure is dz/2. They are checked in exact rational arithmetic by countertest_exact.py for t=2^-n, n=1,...,8. The symbolic formulas themselves prove them for every real t in (0,1).

The measures gt mu converge weakly to delta_d. Their Herglotz fields

    vt(x)=integral exp(ik x dot omega) gt(omega) dmu

satisfy, for |x|<=R,

    |vt(x)-exp(ik x dot d)| <= k R sqrt(2t).

Indeed |omega-d|<=sqrt(2t) on Ct and |exp(ia)-exp(ib)|<=|a-b| for real a,b. Thus coefficient-one plane-wave approximation is valid on every fixed compact spatial set, but its L² density norm diverges.

For K from Section 2,

    |Kgt(theta)| <= e f(theta) (t-t²/3),

so Kgt tends uniformly to zero although every gt is nonzero and K is L²-injective. Applying an unbounded inverse or arguing from injectivity across this limit is invalid.

If one instead normalizes ht=gt/||gt|| to have L² norm one, its total mass is sqrt(t/2), and its Herglotz field tends uniformly to zero on compact sets. That normalization has changed the incident coefficient. It cannot replace the original amplitude-one plane wave.

## 5. Genuine primary-source grounding and its limits

paper_id: Griesmaier-Hyvonen-Seiskari-2013-analyticity; arXiv id: 1210.3194; title: A note on analyticity properties of far field patterns; theorem_id: Theorem 2.2; supporting Lemma 3.1, Corollary 3.2, and their proofs. Source: https://arxiv.org/abs/1210.3194. The downloaded PDF and complete pdftotext extraction are retained here and were read, including the complete proof in Section 3.

Exact local setting: spatial dimension n=2 or 3; fixed k>0; incident exp(ik x dot theta); refractive index n(x) in L-infinity with Re n>=0 and Im n>=0 a.e.; compact support of n-1; total field solves Delta u+k²n u=0 on all space; scattered part satisfies Sommerfeld. Theorem 2.2 states that the resulting far-field pattern is jointly real analytic on S^(n-1) x S^(n-1).

The proof factors F=c_n A* T A. Here A maps an L² angular density to its Herglotz field on a bounded volume B containing the contrast; T maps f to k²(n-1)(f+v|B), where v is the unique outgoing solution of Delta v+k²n v=-k²(n-1)f. The proof extends A to negative Sobolev densities, explicitly inserts delta_theta in Corollary 3.2, and complexifies the two independent angular chart variables. Boundedness of T and Hartogs' theorem give joint analyticity.

This is a medium-scattering theorem under the stated assumptions. The paper says the approach extends to obstacle scattering, but that sentence is not a substitute for a complete obstacle-specific dependency chain in a candidate. The operator countertests above require no application of this medium theorem to an obstacle.

Diagnostic meaning: the paper's determination from one product point uses ALL mixed derivatives in BOTH angular variables. The original experiment gives values and observation derivatives along a fixed incident column; it does not supply the incident-direction derivatives. The primary proof also distinguishes bounded forward extension to distributions from any inverse on those distributions. Neither source fact bridges the single-input uniqueness gap.

Native theorem search was actually called twice. Its returned results were off-target and are preserved as native_search_1.json and native_search_2.json. No result from those hit lists is used as a proof premise. Web fallback found the directly relevant primary paper, retained as 1210.3194.pdf/.txt. Existing Python lacked pymupdf and pypdf; existing pdftotext succeeded without installation.

## 6. Obligations for the eventual frozen candidate

1. Bind exact S/P bytes and every carrying proof module. State fixed k,d and all original obstacle quantifiers before any genericity restriction.
2. For every analytic function, identify its complete domain and the subset on which equality is actually known. A column in S²xS² is not an open subset. The original full observation data do not become new incidence data by reciprocity.
3. Reciprocity transports K(theta,d)=0 to K(-d,-theta)=0: a fixed observation row. It does not create arbitrary zero columns.
4. For each operator/inverse, give domain, codomain, topology, kernel, range, and whether delta_d belongs to the domain. A compact injective infinite-dimensional operator has an inverse on its range that need not be bounded. Distributional forward extension does not extend an inverse or L² kernel classification.
5. If passing gt to delta_d, control the actual normalized input and response in the claimed topology. Inverse estimates must remain valid despite ||gt|| tending to infinity. The physical field coefficient must remain exactly one.
6. If claiming singular angular support forces or forbids matching, identify the angular object and prove its link to both complete physical boundaries. Scattering permits an unchanged singular incident component plus a smooth response, so preservation of singular support alone is not exclusion.
7. If using different full response operators, prove why their difference cannot annihilate this specified input. The exact auxiliary unitary construction in Section 3 attacks precisely that missing implication.
8. If proving separation for almost all d for each pair, do not interchange the quantifiers. The auxiliary family K_a has exceptional set {+/-a} for each a, but the union over a is all S². A pairwise measure-zero exception need not avoid the prescribed direction for every pair.
9. Do not equate an automatically nonradiating physical source difference with a zero source. Its complete wall terms and domain of definition must survive every angular representation and inverse step.
10. Any new geometry-to-operator exclusion must be checked against the full physical hypotheses, not only the properties built into a convenient response model. These countertests are auxiliary diagnostics and cannot be promoted to original-target counterexamples.

## 7. Reproducibility and present status

Run the installed interpreter on countertest_exact.py in this directory. It uses only fractions, math, and json from the standard library; expected archived output is countertest_exact_output.json. The finite checks validate exact cap integrals and a two-mode unitary-column calculation. They are not numerical evidence for the infinite-dimensional construction; that construction has the full proof above.

No complete frozen author candidate has been received. No nonauthor review verdict on a candidate has been issued. These independent countertests await separate checking. The one first open physical arrow is: derive an obstacle-specific complete-boundary/source restriction that excludes equality of the two actual response columns at the prescribed delta_d. The original problem remains UNRESOLVED.
