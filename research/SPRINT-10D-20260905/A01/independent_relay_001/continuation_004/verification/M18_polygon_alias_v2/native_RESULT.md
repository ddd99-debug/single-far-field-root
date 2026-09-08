# Independent verification of the first-alias obstruction

Terminal verdict: PROVED

Run: 20260908T153441Z_a425619be477

RH_MODE = AUDIT_RH. History visibility: supplied task packet, verification instructions and primary mathematical/software references. The configured root and both mathematical reviewers use gpt-6-astra / ultra. This is the independent verifier stage, not an author-side generation result. No formal proof assistant was run.

## Theorem and hypotheses

For each integer N>=4, let F(w,z) be a complex-valued real analytic field near (0,z0), with F(exp(2*pi*i/N)*w,z)=exp(2*pi*i/N)*F(w,z). Let A(z) be the coefficient of w and B(z) the coefficient of conjugate(w)^(N-1) in the transverse expansion. Under A(z0)=0, A'(z0)!=0 and B(z0)!=0, there is no embedded smooth two-dimensional surface patch through (0,z0) on which F vanishes. A' and B may be complex, and no symmetry of the surface is assumed.

For the exact regular-polygon Poisson field defined in section 3, let a and R_* be the first and second positive j1 zeros. For each fixed N=4,5,6 and each fixed 0<s<R_*, there is a radius neighborhood such that every nonresonant R in it has no smooth two-dimensional zero-surface patch through any axis point |z|<=s. The neighborhood may depend on N and s. For other N>=4, the same application is conditional on B_(N,R_*)(a)!=0.

## Decision and evidence

PROVED within the stated bounded scope. Sequential verification found the local theorem valid for every N>=4, including arbitrary embedded smooth surfaces and complex A'(z0), B(z0). The quadratic jet forces the horizontal tangent plane; finite-jet divisibility prevents cancellation of the first pure conjugate alias. The polygon coefficient formulas, removable axis limits, isolation of the second j1 pole, persistence of simple axis roots, and rank-two argument at other axis points are valid. The supplied certificate was replayed successfully at 768-bit precision using Python 3.12.14, python-flint 0.7.1 and FLINT 3.2.0. It reproduced B4=[-0.0006315525363408571 +/- 5.44e-20], B5=[0.000092128608348168 +/- 1.91e-19], and B6=[0.000002669255251053 +/- 8.56e-19], all excluding zero after the rigorously bounded infinite tails. Bessel conventions and ball interfaces match [DLMF](https://dlmf.nist.gov/10.47) and [python-flint documentation](https://python-flint.readthedocs.io/en/latest/arb.html); installed interface semantics were also checked. Thus, for each fixed N=4,5,6 and every fixed 0<s<R_*, all sufficiently close nonresonant R exclude a smooth zero-surface patch through the axis segment |z|<=s. The all-N polygon application remains conditional on nonzero alias; off-axis domains, physical realizability and unrestricted obstacle uniqueness remain unresolved. No Lean verification is claimed. Detailed checks, source and raw replay logs accompany results/20260908T153441Z_a425619be477/verification.json.

The computational certificate is an interval proof with a full analytic tail, not a residual test. The logical argument and interval enclosures are both required for the application. Independent reviewers reconstructed sections 1-2 and the certificate/tail block; the root independently reconstructed the entire dependency chain. Agreement itself is not evidence of correctness.

Critical errors: none. Gaps: none. First unproved or false line in the requested proof: none found.

## Sequential proof checks

### Statement and scope

1. Frozen target is the local no-surface theorem for each integer N>=4 under covariance, A(z0)=0, complex A'(z0)!=0, and complex B(z0)!=0.

2. The application is only for fixed N=4,5,6 at all sufficiently close nonresonant radii and each fixed compact interior axis segment. General N is conditional; off-axis and physical realizability are expressly open.

3. RH_MODE=AUDIT_RH; audit visibility is the supplied proof and required verification resources; no canonical-state promotion or formalization is authorized.

Critical errors: none. Gaps: none.

### Section 1, equations (1.1)-(1.3)

1. An invertible complex linear substitution (x,y) <-> (w,v), v=conjugate(w) on real points, gives a unique convergent expansion in w,v,t.

2. A monomial transforms by exp(2*pi*i*(p-q)/N); coefficient uniqueness imposes p-q congruent to 1 mod N.

3. At w=v=0 no character-one monomial exists, so F vanishes identically on the axis.

4. For transverse degree 1 only w is allowed, and its constant coefficient is zero by A(z0)=0. No transverse degree 2 is allowed when N>=4. All constant-transverse terms vanish.

Critical errors: none. Gaps: none.

### Section 1, equation (1.4) and tangent-plane reduction

1. The first potentially nonzero total homogeneous jet is degree two and equals A'(z0)*t*w; coefficient extraction identifies the mixed derivative correctly.

2. For any tangent vector v of a C2 surface there is a C2 surface curve gamma(s)=s*v+O(s^2). Since F has zero 0- and 1-jets, F(gamma(s))=s^2*A'(z0)*v_t*v_w+o(s^2), proving t*w=0 for every tangent vector.

3. A real plane contained in the union of the horizontal plane and the vertical axis is horizontal: if it contained a nonzero vertical vector and an independent vector, either that second vector or their sum would have both transverse and vertical components.

4. The projection of the surface to the horizontal plane has invertible differential, so the inverse function theorem yields a smooth graph t=h(x,y), h(0)=Dh(0)=0. Thus h=O(|w|^2). No surface symmetry is used.

Critical errors: none. Gaps: none.

### Section 1, equation (1.5) and contradiction

1. To compute any finite jet of the composition, only finitely many original monomials and finitely many Taylor coefficients of h enter; analyticity of h is unnecessary.

2. Every original term with p>=1 keeps its explicit factor w after substitution, even for arbitrary complex Taylor coefficients of the real function h.

3. For p=0, the character rule gives q=k*N-1 for positive integers k, hence the first is q=N-1. Positive t powers raise its substituted order by at least 2; later such aliases already exceed degree N-1.

4. The homogeneous degree N-1 jet is B(z0)*v^(N-1)+w*Q with Q homogeneous of degree N-2.

5. The polynomial substitution to x,y is invertible over C. If this jet vanishes as a polynomial on R^2 it is zero in C[w,v]; setting the formal variable w=0 leaves the nonzero polynomial B(z0)*v^(N-1), contradiction.

6. All three nonvanishing/vanishing coefficient assumptions are used. A finite jet suffices, so flat or nonanalytic smooth surface corrections are covered.

Critical errors: none. Gaps: none.

### Section 2, lower shape corrections and degenerate cases

1. Before the first alias the character-one transverse monomials have p=q+1, hence are w times radial powers; later w-divisible terms also preserve the factor under substitution.

2. A real displacement may solve some lower equations only when the relevant coefficient ratios permit it; the proof does not assume their solvability.

3. Any lower-equation failure is an earlier obstruction and cannot invalidate the final jet contradiction.

4. The argument makes no conclusion when B=0 or A'=0; that scope restriction is consistent with the theorem.

Critical errors: none. Gaps: none.

### Section 3, normalization, kernel and symmetries

1. Substituting y=k*x and L=k*R in the displayed spherical expansion changes 1/(4*pi*R^2) into k^2/(4*pi*L^2) and both Bessel arguments to unit frequency. This is an invertible spatial scaling with a nonzero field factor.

2. At a fixed real nonresonant R the denominators are nonzero, the kernel is real, and rotating the observation point replaces source j by source j-1. Reindexing the coefficients c_(j+1)=exp(i*theta)c_j yields character one with the stated sign.

3. Reflection in y sends j to -j and conjugates c_j while the real kernel is preserved; reflection in z leaves every equatorial dot product and radius fixed. Thus F(conjugate(w),z)=conjugate(F(w,z)) and F(w,-z)=F(w,z), giving real A,B and even dependence on z.

Critical errors: none. Gaps: none.

### Section 3, equation (3.1), coefficient extraction

1. Write rho*cos(phi-phi_j)=(w*exp(-i*phi_j)+v*exp(i*phi_j))/2. Summing c_j times this expression gives N*w/2, since sum exp(2i*phi_j)=0 for N>=4.

2. The linear coefficient of P_l((rho/r)cos(phi-phi_j)) is P_l'(0)*N*w/(2*z) at positive z, producing exactly the A prefactor N/(8*pi*R^2*z).

3. The pure v^m coefficient in the m-th angular power is 2^(-m)*sum exp(i*(m+1)*phi_j)=N/2^m because m=N-1.

4. If a lower angular degree contributes after radial expansion, each radial correction contains w*v. Thus it cannot contribute a pure v^m term. Higher angular degrees cannot reduce their degree. The Legendre Taylor factor is 1/m!, yielding precisely B in (3.1).

5. Legendre parity and degree imply P_l^(m)(0)=0 unless l>=m and l-m is even. Thus the V2 restricted sum contains no l=1 term.

6. The origin singularities are removable: contributing l are odd >=1 in A, or l>=m of the same parity as m in B, and j_l(z) is z^l times an entire even series. The coefficient functions are real and even as claimed.

Critical errors: none. Gaps: none.

### Section 3, compact interior convergence

1. The regular radial factors obey j_l(r)=r^l/(2l+1)!! times a normalized series tending uniformly to 1 on bounded r as l grows. Therefore ratios on r<=s<R are bounded by C*(s/R)^l for all sufficiently large l.

2. Legendre polynomials on real [-1,1] and any fixed-order derivatives supply at most polynomial factors in l. Fixed-order spatial derivatives are controlled on a slightly larger interior ball, using regular solid-harmonic expansions at the origin. Thus geometric decay dominates all fixed derivative orders.

3. The same regular solid-harmonic expansion has a local complex neighborhood of convergence about every compact interior real ball, establishing real analyticity, not just C-infinity regularity. There is no source singularity inside the observation ball.

Critical errors: none. Gaps: none.

### Section 4, roots and isolation of the degree-one pole

1. j_1(z)=(sin(z)-z*cos(z))/z^2 for z>0. Its numerator derivative is z*sin(z): it increases on (0,pi), decreases on (pi,2*pi), and increases on (2*pi,3*pi). The signs at pi,3*pi/2,2*pi,5*pi/2 identify a and R_* as the first two positive roots. Neither sine vanishes at those roots, so they are simple.

2. The submitted low-degree interval checks cover l=0,2,...,7. For l>=8, put u(r)=r*j_l(r). Near 0, u,u'>0; u''=(l(l+1)/r^2-1)*u. On r<=R_*<sqrt(72)<=sqrt(l(l+1)), a first loss of positivity is impossible because u''>0 while u>0. This proves the stated centrifugal no-zero bound.

3. A neighborhood of R_* retains R<sqrt(72), and all the finitely many l<=7 denominators other than l=1 stay separated from zero by continuity. Thus no other denominator has a pole near R_*. Low-degree certification awaits the replay block below.

Critical errors: none. Gaps: none.

### Section 4, equation (4.1) and persistence of simple roots

1. Separating l=1 in A gives the pole term (3*N/(8*pi*R^2))*[j_1(z)/z]/j_1(R) since P_1'(0)=1.

2. For each fixed s<R_*, restrict R to a neighborhood with R>s. The remaining finite denominator bounds and uniform geometric high-degree bounds give a uniformly bounded remainder in every fixed derivative norm. Multiplication by j_1(R)->0 then yields (4.1).

3. The even function j_1(z)/z extends with value 1/3 at zero; its only zeros in (-R_*,R_*) are +-a, both simple.

4. Because A is real for real z, C1 convergence gives a derivative bounded away from zero on sufficiently small neighborhoods of +-a. Outside them, the limit has a positive lower absolute bound on the relevant compact segment; uniform convergence excludes any other zeros.

5. For endpoints s=a one can choose neighborhoods in a larger compact interval inside (-R_*,R_*); the claimed exclusion does not require a zero to stay inside the segment. Thus every zero that occurs on the segment is simple, for either side of the pole.

Critical errors: none. Gaps: none.

### Section 4, continuation of B and zero-surface exclusion

1. Since m>=3 and only l>=m of matching parity enter B, its series never uses the vanishing l=1 denominator. The same compact convergence and nonresonance bounds extend B continuously (indeed analytically) through R=R_* near +-a.

2. B is even in z, so nonvanishing at a implies nonvanishing at -a and in joint neighborhoods of both points and R_*.

3. At every zero of A on the fixed segment the local theorem applies: A'=nonzero and B=nonzero. At all other axis points D_(x,y)F is complex multiplication by A, with real determinant |A|^2>0. The real implicit function theorem makes F^-1(0) locally 1D, excluding a 2D zero-surface patch.

4. For a bounded open domain intersecting the axis, the axis intersection is a nonempty bounded open subset of R; an interval component has an endpoint on its boundary. Compact containment in B_s places that axis boundary point in the specified segment. A smooth entire zero boundary would supply the prohibited local patch.

5. All-N application remains expressly conditional on B_(N,R_*)(a)!=0. The proof makes no uniform-in-N neighborhood claim.

Critical errors: none. Gaps: none.

### Section 5, root brackets and exact arithmetic

1. Fraction(lo), Fraction(hi) convert the decimal strings to exact rational endpoints; all 180 bisection midpoints are exact rationals. A(Fraction) converts through fmpq, avoiding binary floating-point approximations.

2. Arb certifies opposite initial endpoint signs and a strictly signed derivative z*sin(z) throughout each starting interval. Every midpoint sign is decisive, and the update branches maintain the enclosing bracket for the stated monotonicity.

3. The final arb(midpoint,radius) includes the exact midpoint and half-width with outward enclosure, so it contains the unique root. The pi interval checks correctly locate the first and second roots.

4. The installed interpreter replay exited 0 with assertions enabled, Python 3.12.14, python-flint 0.7.1, FLINT 3.2.0, and ctx.prec=768. All rational endpoints, low-degree intervals and reported certificate values agree with the supplied output.

Critical errors: none. Gaps: none.

### Section 5, equation (5.1) and finite sum

1. Expanding Rodrigues' formula gives P_l(x)=2^(-l)*sum_k (-1)^k*(2*l-2*k)!/[k!*(l-k)!*(l-2*k)!]*x^(l-2*k). Taking the m-th derivative at zero leaves k=(l-m)/2, producing exactly (5.1).

2. Python integer factorials and Fraction preserve that coefficient exactly before Arb conversion. range(m,L+1,2) includes precisely the nonzero-parity orders through L=100.

3. For positive a,R the formula j_l(z)=sqrt(pi/(2*z))*J_(l+1/2)(z) is real and branch unambiguous. z.bessel_j(order) uses the positive real argument z and order l+1/2.

4. Each denominator excludes zero before division. Arb arithmetic encloses simultaneous root uncertainty without requiring statistical independence; interval dependency may widen results but cannot invalidate containment.

Critical errors: none. Gaps: none.

### Section 5, equation (5.2), infinite-tail proof

1. Write j_l(x)=x^l/(2*l+1)!! times an alternating normalized series with initial term 1 and successive absolute-term ratio x^2/[2*(k+1)*(2*l+2*k+3)]. For x<=R_+ and l>=M=101 this is less than one from k=0 onward.

2. Hence 0<1-x^2/[2*(2*l+3)]<=normalized j_l(x)<=1. With a<=a_+ and R_*>=R_-, the positive quotient is <=(a_+/R_-)^l/[1-R_+^2/(2*(2*M+3))]=C*q^l.

3. For allowed parity, u=(l-m)/2 and v=(l+m)/2 satisfy u+v=l. Thus |P_l^(m)(0)|=[(l+m)!/l!]*binomial(l,u)/2^l <=(l+m)^m<=(2*l)^m since l>=m.

4. For l>=101, 2*l+1<=3*l. This yields the claimed summand bound 3*2^m*C*l^(m+1)*q^l; including both parities safely overestimates the omitted terms.

5. The successive ratio is q*(1+1/l)^(m+1)<=q*(1+1/M)^(m+1)<1 for each tested m. Summing the geometric majorant yields (5.2) with every omitted order included.

6. All constants derive from exact rational bracket endpoints and Arb encloses their arithmetic. tail.upper() is an upper bound for the positive majorant; arb(0,tail.upper()) is a symmetric enclosing error ball. The entire tail is added before multiplying by the bounded positive coefficient prefactor.

Critical errors: none. Gaps: none.

### Section 5, numerical conclusions and replay

1. The fresh replay reproduced N=4 B=[-0.0006315525363408571 +/- 5.44e-20], N=5 B=[9.2128608348168e-5 +/- 1.91e-19], and N=6 B=[2.669255251053e-6 +/- 8.56e-19]. All exclude zero.

2. The entire unscaled tails are bounded by 1.260e-14, 2.584e-12 and 5.302e-10 respectively. These are infinite-sum bounds rather than numerical residuals.

3. The code's assertions also certify nonzero finite-denominator intervals for all used l and low-degree nonresonance at the pole. The separate analytic centrifugal bound handles every l>=8.

4. This supplies exactly the nonzero-alias premise needed in section 4 for each of the three fixed N; no numerical inference about other N is made.

5. Source: results/20260908T153441Z_a425619be477/alias_certificate.py; JSON: alias_certificate.json; raw output: alias_replay.log. The copied source retains native_verifier_run=False as original author metadata; this audit's provenance is recorded separately.

Critical errors: none. Gaps: none.

### Section 6, scope and V2 clarification; complete source and supplied output

1. The conclusion remains the local all-N theorem and the N=4,5,6 axis-segment application. Freely prescribed polygon drives do not establish realizability from a coefficient-one physical incident wave.

2. No second obstacle, off-axis exclusion, or original unrestricted uniqueness result follows or is claimed. No Lean build or axiom audit is claimed.

3. The V2 clarification explicitly omits the identically zero l=1 coefficient from B; no value is assigned to a formal 0/0 term at R_*.

4. The included source and supplied output are usable, standalone computational evidence. Reproduction requires only the already installed interpreter/packages and creates outputs inside this run directory.

5. No external paper theorem is cited. The DLMF and FLINT/python-flint documentation references will be checked next for exact definitions and interface semantics, rather than treated as authority for the new theorem.

Critical errors: none. Gaps: none.

## External definitions and interface checks

The proof cites handbook and API documentation, not external-paper theorems. For the cited mathematical definitions/recurrences the required theorem-search tool was queried first; the direct primary documents resolved incomplete and irrelevant search results. A missing search match was not treated as a false mathematical statement.

### Section 6 citing DLMF 10.47; sections 3 and 5 Bessel normalization

Statement checked: DLMF 10.47: for nonnegative integer n and positive real z, the spherical Bessel function is j_n(z)=sqrt(pi/(2z)) J_(n+1/2)(z), and satisfies z^2 j_n''(z)+2z j_n'(z)+(z^2-n(n+1))j_n(z)=0.

DLMF uses the unmodified spherical Bessel function of the first kind j_n, n a nonnegative integer, defined by sqrt(pi/(2z))*J_(n+1/2)(z). These are exactly the function, order and positive real arguments used in the certificate. Its ODE gives u''=(n(n+1)/r^2-1)u for u=r*j_n; the independent positivity argument supplies the centrifugal consequence.

Definition only: arXiv 1704.01791, Definition 3.1, matches nonnegative integer order and positive real argument. Other hits are irrelevant. The combined ODE statement was not established by the retrieved definition.

Sources: [primary source 1](https://dlmf.nist.gov/10.47#E3), [primary source 2](https://dlmf.nist.gov/10.47#E1).

### Section 6 citing DLMF 10.51; section 4 root properties

Statement checked: DLMF 10.51 spherical Bessel recurrences: j_(n-1)(z)+j_(n+1)(z)=(2n+1)j_n(z)/z and j_n'(z)=j_(n-1)(z)-(n+1)j_n(z)/z.

The unmodified family f_n includes j_n. The displayed recurrences apply for n>=1 and nonzero z; the alternate derivative recurrence also allows n=0. Those hypotheses hold at the positive roots. No modified-Bessel or polynomial recurrence is substituted. Root simplicity was also checked directly from sin(z)-z*cos(z).

Retrieved Jacobsthal matrices and generalized Jacobi polynomial results have different definitions and were rejected as irrelevant.

Sources: [primary source 1](https://dlmf.nist.gov/10.51#E1), [primary source 2](https://dlmf.nist.gov/10.51#E2).

### Sections 4-5, direct check of the standard series and j1 formula

Statement checked: j_n(z)=z^n sum_(k>=0) (-z^2/2)^k/[k! (2n+2k+1)!!]; j_1(z)=sin(z)/z^2-cos(z)/z.

n is a nonnegative integer, k starts at zero, and the unmodified series has alternating sign. Normalizing by z^n/(2n+1)!! gives exactly the term ratio used in the proof. The j1 identity, with its removable origin, gives f'=z*sin(z), root indexing and simplicity.

Supplemental handbook formulas inspected to verify the derivations; no additional external-paper theorem was imported.

Sources: [primary source 1](https://dlmf.nist.gov/10.53#E1), [primary source 2](https://dlmf.nist.gov/10.49#E3).

### Section 6 citing FLINT hypergeometric and python-flint real-ball documentation; certificate source

Statement checked: The real-ball Bessel interface evaluates J_nu(z); arb uses outward-enclosed midpoint-radius balls; z.bessel_j(nu) has argument z and order nu; upper() rounds an upper endpoint upward.

The Python method makes self the argument and its parameter the order, consistent with the code. Midpoint-radius constructors and upper endpoints enlarge rather than shrink the intended intervals. Current online docs describe FLINT 3.7.0-dev and python-flint 0.9.0, not the executed versions; installed 0.7.1 docstrings were inspected separately, and the replay records FLINT 3.2.0. Documentation version drift was not mistaken for a runtime upgrade.

Software API documentation, not a mathematical theorem or external-paper reference.

Sources: [primary source 1](https://flintlib.org/doc/arb_hypgeom.html#bessel-functions), [primary source 2](https://python-flint.readthedocs.io/en/latest/arb.html#flint.arb), [primary source 3](https://python-flint.readthedocs.io/en/latest/arb.html#flint.arb.bessel_j), [primary source 4](https://python-flint.readthedocs.io/en/latest/arb.html#flint.arb.upper).

## Scope limitations

No all-N polygon alias nonvanishing assertion is verified. No statement about zero-boundary domains disjoint from the axis, physical realizability of the auxiliary polygon coefficients, or original unrestricted obstacle uniqueness is established. The bounded-domain corollary requires both smooth whole-zero boundary and axis intersection, as stated in the proof.

Historical claims about preservation of previous frozen author files are not mathematical dependencies and were not inferred from this audit. The certificate copy retains its original author metadata, including native_verifier_run=False; this audit's execution and result are recorded separately. No canonical control files, branches, other workspaces, Goal status, runtime installations or packages were modified.

## Reproducibility

From the isolated verification workspace, execute with assertions enabled:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260908T153441Z_a425619be477/alias_certificate.py'
```

The source writes alias_certificate.json next to itself. The completed audit's raw stdout is preserved in alias_replay.log; exit code was 0. The interpreter reports Python 3.12.14, python-flint 0.7.1, FLINT 3.2.0, and 768-bit precision. Source, output and log are preserved in this run directory. The independent certificate reviewer additionally retained interface_probe.py and interface_probe.log under tail_certificate_audit/.

The native memory channels contain all statement_checks, reference_checks, verification_reports, failed_checks and events for this run. CHECKSUMS.sha256 records produced files and the final memory snapshot. STATE_DELTA.json describes only this isolated verification result and makes no canonical-state edits. DEPENDENCY_GRAPH.mmd shows which exact and interval dependencies support each bounded conclusion.
