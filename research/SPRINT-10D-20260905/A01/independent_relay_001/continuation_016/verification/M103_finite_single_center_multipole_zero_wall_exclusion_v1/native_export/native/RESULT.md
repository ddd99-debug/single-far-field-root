PROVED — scoped proof-verification result for run 20260910T203748Z_2c3a9f90eb0a.

The submitted proof establishes Statement T for every fixed real k>0, unit real d, finite L>=0 and unrestricted complex multipole coefficients. It excludes every nonempty compact smooth embedded boundaryless two-manifold avoiding the center, including disconnected manifolds. The translated-center version and the direct sound-soft boundary consequence follow with the exact nonzero incident scalar. The separately supplied S25 proof also establishes that the exact physical far field of every stated nonempty bounded smooth sound-soft obstacle with connected exterior is not a finite spherical harmonic sum about any origin.

RH_MODE = AUDIT_RH. Allowed history: the current supplied packet, its current-run literal prompt and selected snapshots, verifier instructions/runtime configuration, public primary references, and fresh review findings. The original author proof was read before its supplements. No author verdict, earlier no-gap report or sealing result was used as a mathematical premise. The local configuration explicitly selects gpt-6-astra with ultra reasoning for root and default helpers.

The mathematical verdict is `correct`: zero critical errors and zero gaps. First unproved or false line within the two scoped assertions: none found. This is an informal proof audit, with no numerical certificate or formal Lean proof claimed. Root acceptance and any canonical-state promotion remain outside this verifier's action. The original full fixed-incidence inverse-obstacle problem remains unresolved.

The full theorem signature is preserved in `source_binding_recovered_lf/S11_STATEMENT.md`; the full additional physical statement and proof are in `source_binding_recovered_lf/S25_PROOF.md`. All hypotheses were retained. Smoothness supplies manifold charts and continuous differentials in T and the one-sided boundary graph in S25; connected exterior is unused and unnecessary for T but used in S25's continuation. Finiteness is essential in both the amplitude algebra and highest-degree singularity argument.

Fresh sequential checks follow. These expand and assess the submitted deductions without replacing its reasoning or modifying its source.

Statement T: hypotheses and scope

1. k is a fixed positive real number, d a real unit vector, L a fixed finite nonnegative integer; every a_lm is an unrestricted complex scalar.
2. Each Y_lm is a degree-l spherical harmonic, represented by a homogeneous harmonic polynomial H_lm; normalization changes are absorbed in unrestricted coefficients.
3. M is nonempty, compact, smooth, embedded, two-dimensional, without boundary and avoids the expansion center; neither M nor an obstacle is assumed connected.
4. The direct all-x formula is distinct from continuation of a far-out physical expansion. S25 supplies a separate physical theorem with connected exterior; no general inverse uniqueness alternative is asserted.

Finiteness gives algebraic amplitude, finite decay bounds and finite highest degree; k>0 gives k nonzero and imaginary phase with real f; |d|=1 gives ray/paraboloid levels; center avoidance gives smooth nonzero radius; smooth embedding yields graphs/tangent continuity; compactness and no boundary yield final contradiction. Connected exterior is genuinely unnecessary for T, needed for S25.

Author proof Section 1, equations (1)-(3)

1. For x!=0, H_lm(x/r)=r^(-l)H_lm(x), by homogeneity, so the displayed substitution in (2) has radius power l+j+1 and k power j+1.
2. Equation (1) gives l=0: -i e^(iz)/z, and l=1: -e^(iz)/z-i e^(iz)/z^2; all phases and factorials agree with these bases. External identity check remains scheduled separately.
3. N=2L+1 satisfies N-(l+j+1)>=0 for every 0<=j<=l<=L. Therefore B=r^N A is a polynomial, including N=1 for L=0 and B=0 when every coefficient is zero.
4. For r=t>0 and x=t omega, each term of A is a fixed coefficient times H_lm(omega)t^(-j-1). Boundedness on the compact sphere and a finite sum give uniform O(t^-1). No bound uniform in L or coefficient size is claimed.

Author proof Section 1, conjugation, reduction and equation (4)

1. Coefficient conjugation is an involution fixing the real indeterminates; (BB#)#=BB#, so F=BB#-r^(2N) is real.
2. Division by the monic polynomial r^2-q gives a unique remainder U+rV in R[x][r] of r-degree at most one.
3. A zero remainder would imply F(t omega,t)=0 at all positive-radius real points, hence |A|^2=1 there; the preceding decay contradicts this.
4. In a nontrivial factorization of homogeneous degree-two q, lowest and highest homogeneous degrees add without cancellation of the extremal components in this domain. Both factors must be homogeneous linear forms.
5. The symmetric matrix of a product of linear forms has rank at most two, while q has rank three. Thus q is irreducible over R; UFD prime multiplicities imply it is not a rational square.
6. If V!=0, U^2-qV^2=0 would give q=(U/V)^2; if V=0 it forces U=0. Thus P0 is a nonzero real polynomial. This proves nonzero norm without ignoring the negative sheet.

Author proof Section 1, equations (5)-(6)

1. Dividing exp(ik d.x)+exp(ikr)A=0 by exp(ikr) gives exp(-ik(r-d.x))=-A, with the stated minus sign.
2. Since k and f are real on M, |A|=1. Hence F=0, U+rV=0 and its norm P0=0 at every M point.
3. A nonzero constant P0 has empty zero set and already contradicts nonempty M.
4. Otherwise the product of distinct nonconstant irreducible factors has the same real zero set as P0 and is square-free; zero coefficients cause no exception (indeed the plane wave itself never vanishes).

Author proof Section 2, Lemma 1: direction and coprimality

1. The regular set is relatively open by continuity of grad P. Failure of density supplies a nonempty relatively open patch W with P=grad P=0.
2. For each nonconstant irreducible factor Pj, v -> DvPj is a nonzero linear map into a finite-dimensional polynomial space; its kernel is proper in characteristic zero.
3. Vectors transverse to a fixed two-dimensional tangent plane form a nonempty open set. Avoiding finitely many proper linear kernels is possible there.
4. In the resulting orthogonal coordinates, partial_t Pj is nonzero of smaller total degree, so Pj cannot divide it.
5. Each distinct Pi has nonzero class modulo prime Pj, and so does partial_t Pj. Their product is nonzero in the domain R[x]/(Pj). Therefore no Pj divides partial_t P and gcd(P,partial_t P)=1.
6. All Pj have positive t-degree and are primitive over R[y1,y2]; otherwise a nonconstant content would factor Pj. Gauss's lemma/localization preserves absence of common nonunit factors in K[t].

Author proof Section 2, Lemma 1: Bezout identity and density

1. The Euclidean algorithm in the univariate polynomial ring K[t], K=R(y1,y2), gives bP+c partial_t P=1.
2. Multiplying by a common nonzero denominator in R[y1,y2] produces polynomial B1,C1 and nonzero D(y1,y2); this step makes no pointwise division on M.
3. Projection along the chosen transverse direction has invertible differential on M at p. The smooth inverse theorem supplies a smaller W graph over a nonempty open subset of R2.
4. Substitution of the graph into the polynomial identity forces D to vanish on that open set, contradicting polynomial identity on an open rectangle.
5. Thus every nonempty open surface patch meets the regular set; density holds independently of connectedness or semialgebraicity of M.

Author proof Section 2, regular graph and complexification

1. At grad P(p)!=0 choose a z-direction with partial_z P(p)!=0. Analytic implicit function theorem supplies the real analytic graph z=g(s,t).
2. Differentiating P|M=0 puts T_pM in ker dP; both have dimension two, so equality holds.
3. Projection onto (s,t) has invertible derivative on M; its local graph must coincide with the unique implicit graph. Hence an entire real open parameter rectangle is available.
4. The complex polynomial has the same nonzero z derivative at the base point, giving a holomorphic implicit graph.
5. At x(p)!=0 the physical radius r(p)>0 solves r^2-q=0 with derivative 2r(p)!=0. It extends to a nonzero holomorphic square-root germ after shrinking. No global branch is assumed.

Author proof Section 3, Lemma 2: algebraic fields

1. A nonconstant holomorphic germ cannot satisfy a nonzero polynomial with constant coefficients: on a connected representative this would restrict its image to a finite set, forcing constancy.
2. Clearing denominators of algebraicity over C(s) gives nonzero R(s,w) with R(s,f)=0. It must have positive s-degree.
3. Regarding R as a polynomial in abstract s with coefficients in C(f) preserves nonzeroness, because evaluation of each coefficient polynomial in w at f is injective.
4. Therefore s is algebraic over C(f); C(s,f)/C(f) is finite.
5. The nonzero polynomial for g over C(s) remains nonzero over C(s,f), so adjoining g is finite. The tower gives g algebraic over C(f).
6. Clearing denominators of its coefficients gives a nonzero polynomial Q(w,z) over C with Q(f,g)=0. The same injectivity ensures that clearing denominators has not produced the zero polynomial.

Author proof Section 3, Lemma 2: exponential contradiction

1. A nonconstant holomorphic representative has some point with f'!=0 in its domain; otherwise f' identically zero implies f constant.
2. The inverse theorem at that point gives an open subset in its image. Thus the entire function Q(w,exp(cw)) vanishes on an open set and hence identically.
3. Writing Q=sum qj(w)z^j, a nonzero J=0 case contradicts polynomial identity immediately.
4. For J>=1 and c!=0, w=T/c is a valid complex ray and exp(cw)=exp(T). Dividing by exp(JT) is legitimate.
5. Every lower polynomial term times exp(-(J-j)T) tends to zero, whereas nonzero qJ(T/c) tends to a nonzero constant or has polynomial growth. This contradiction proves f constant.
6. The abandoned compact-curve strategy is not invoked in this derivation; no global continuation, compactification or pole theorem is needed.

Author proof Section 4: holomorphic identity and specialized germ

1. On the small graph, f=r-d.x and A are holomorphic; all radius denominators remain nonzero.
2. The physical phase identity holds on a real open rectangle. First the s identity theorem at each real t extends it to complex s; then the t identity theorem at each such complex s extends it to the bidisc.
3. A nonzero real tangential differential gives a nonzero s or t parameter derivative. Relabeling and freezing the other parameter at its real value is legitimate.
4. P(s,t0,z) is not the zero polynomial because its z derivative at the selected point is nonzero; thus the graph germ is algebraic over C(s).
5. The ambient coordinates are affine polynomials in s,t0,z. Adjoining r adds an algebraic quadratic extension, so f and A are algebraic over C(s).
6. Lemma 2 applies to g*=-A and c=-ik!=0; equation (5) supplies exact equality. It contradicts the selected nonzero derivative. Hence every regular point has d(f|M)=0.

Author proof Section 5: singular points and components

1. The ambient f is smooth away from zero. In each M chart the coordinate derivatives of its restriction are continuous.
2. The regular subset is dense in each chart, and these derivatives vanish there. Continuity makes them vanish at singular points as well.
3. On a small coordinate ball, integration along straight parameter segments gives constancy. Thus f is locally constant and constant on each connected component.
4. Manifold components are open by local connectedness, hence are smooth boundaryless manifolds; components are also closed, so any chosen component K is compact as a closed subset of compact M.
5. Nonempty M supplies a nonempty component. No equal phase constants for distinct components and no finite-stratification assertion is used.

Author proof Section 6: phase geometry and contradiction

1. Cauchy-Schwarz for unit d gives f=|x|-d.x>=0.
2. At level zero and x!=0, equality forces x=t d, t>0. A surface contained in this ray would have inclusion differential of rank at most one, contradicting embedding rank two.
3. For c>0 write x=y+z d with y perpendicular to d. The equation sqrt(|y|^2+z^2)-z=c implies z=(|y|^2-c^2)/(2c).
4. Conversely this value has z+c=(|y|^2+c^2)/(2c)>0 and satisfies the unsquared equation, so the entire level is the stated smooth graph.
5. K's tangent plane lies in the graph tangent plane and has equal dimension. Projection to y has invertible differential at every K point.
6. The inverse theorem for the boundaryless surface makes pi(K) open; compactness of K makes it compact and closed. It is nonempty.
7. Connected R2 has no nonempty proper clopen subset, while R2 is noncompact. This contradicts the simultaneous openness and compactness and finishes T.

Author proof conclusion: translated center and direct physical scope

1. Setting x=x0+y factors the plane wave as exp(ik d.x0)exp(ik d.y). The scalar is nonzero; division changes only the unrestricted scattered coefficients.
2. A nonempty bounded smooth obstacle has nonempty compact smooth boundary. If the center lies strictly inside, the whole boundary avoids it.
3. An all-x displayed field satisfying its sound-soft condition would vanish on this forbidden M. No continuation or connected exterior is needed for this direct implication.
4. The conclusion is an exact exclusion of finite single-center sums; it does not cover multiple radial phases or infinite sums, and proves neither original full inverse alternative.

S16_PROOF_CHECKS.md, Section 1: independent Hankel recurrence

1. Combining the stated j0,y0 gives h0=-i e^(iz)/z; combining j1,y1 gives h1=-e^(iz)/z-i e^(iz)/z^2.
2. In h_(l+1)=(2l+1)h_l/z-h_(l-1), the j coefficient phases satisfy i^((j-1)-l-1)=i^(j-l-2), and -i^(j-l)=i^(j-l-2), producing the stated positive coefficient recurrence.
3. For 1<=j<=l-1 the common factorial factor leaves 2j(2l+1)+(l-j+1)(l-j)=(l+j+1)(l+j).
4. At j=0, C(l+1,0)=C(l-1,0)=1. At j=l, only (2l+1)C(l,l-1) remains and equals C(l+1,l). At j=l+1, only (2l+1)C(l,l) remains and equals C(l+1,l+1). These also cover recurrence start l=1.
5. Thus induction gives the exact finite formula at every nonnegative integer degree, for z!=0. Repeated algebraic amplitude and finite uniform decay checks agree with the original proof.

S16_PROOF_CHECKS.md, Sections 2-8

1. Section 2 reconstructs coefficient conjugation, nonzero physical-sheet modulus remainder, rank-three irreducibility, rational nonsquareness and nonzero norm, then exact square-free reduction; every step agrees with the preceding fresh reconstruction.
2. Section 3 correctly proves no open singular surface patch using a generic transverse direction, prime factors, primitive-polynomial localization and a nonzero cleared Bezout right side.
3. Section 4 proves open graph identification, local nonzero radius complexification, iterated identity theorem and nonvanishing specialized polynomial. No whole-boundary analyticity is assumed.
4. Section 5's field reversal, finite extension tower, nonzero Q and exponential dominance are valid. The notation F,G is distinct from the modulus polynomial and implicit graph functions.
5. Section 6 explicitly justifies openness/closedness of manifold components and propagation of the continuous differential; Section 7's level-set projection contradiction is correct.
6. Section 8 correctly separates globally displayed finite fields from merely far-out physical equality. Translation preserves the coefficient-one incident field after division by its nonzero scalar.
7. This supplement elaborates valid steps and supplies a recurrence derivation; its historical no-gap finding is not a premise and no repair of a false author step was needed.

S25_PROOF.md: hypotheses, phase convention and finite reconstruction

1. D is nonempty bounded open with smooth one-sided boundary, Omega=R3\closure(D) connected, k>0 and unit d fixed; u_s is the classical Helmholtz solution, outgoing and continuous up to boundary. These are the stated forward-problem hypotheses.
2. For x=o+r omega, |x|=r+omega.o+O(1/r) and x/|x|=omega+O(1/r). Smooth far field and the usual uniform expansion give F_o(omega)=exp(ik omega.o)F_0(omega), with positive sign.
3. The j=0 exact Hankel term is i^(-l-1)e^(ikr)/(kr); all other finitely many terms are O(r^-2). Thus a_lm=k i^(l+1) f_lm gives far-field coefficient f_lm exactly.
4. Each term solves Helmholtz off o: the harmonic has spherical eigenvalue -l(l+1), and h_l solves the corresponding radial ODE. Each term is outgoing, as is the finite sum v.

S25_PROOF.md, Section 1: zero-far-field implication

1. Choose R enclosing closure(D) relative to o and put w=u_s-v for r>R. The smooth outgoing Helmholtz solution w has uniform zero far-field remainder O(r^-2).
2. For b_lm(r)=integral_(S2) w(o+r omega) conjugate(Y_lm(omega)) d omega, differentiation under the integral is justified on compact r intervals by interior smoothness; integration by parts with Delta_S2 gives b''+2b'/r+(k^2-l(l+1)/r^2)b=0.
3. The ODE solution is alpha h_l^(1)(kr)+beta h_l^(2)(kr). Projecting the uniform Sommerfeld condition gives r(b'-ikb)->0.
4. For real positive r, the incoming term has nonzero constant-modulus leading r(b'-ikb)=-2i i^(l+1)beta e^(-ikr)+O(r^-1), while the outgoing contribution tends to zero. Therefore beta=0.
5. Projecting the uniform zero far field gives lim r e^(-ikr)b_lm(r)=0. The exact outgoing leading coefficient is alpha i^(-l-1)/k, so alpha=0.
6. Every spherical coefficient of w on every sphere r>R vanishes. L2 completeness gives w=0 almost everywhere there; smoothness gives pointwise equality. No convergence or boundary evaluation of an infinite radial series is assumed.

S25_PROOF.md, Section 1: punctured connectedness, continuation and all-zero case

1. If o is outside Omega, puncturing changes nothing. Otherwise choose a ball around o compactly contained in Omega.
2. Open connected subsets of R3 are polygonally path connected. Given endpoints different from o, choose the ball small enough to avoid them and replace any section of the polygonal path that traverses o by a path in the punctured ball, joining entry/exit points. A punctured 3-ball is path connected.
3. Hence Omega\{o} is connected. On it both u_s and v solve the constant-coefficient elliptic Helmholtz equation and are real analytic. Their difference vanishes on the nonempty far-out open set, so analytic continuation gives (C1) everywhere on this domain.
4. The analyticity hypothesis is legitimate for classical solutions; independently, e^(kt)w(x) is harmonic in one extra real variable when Delta_x w=-k^2w, giving the usual local harmonic-analyticity theorem.
5. When all coefficients are zero, (C1) gives u_s=0. If o belongs to Omega, interior continuity fills that one missing point. Boundary continuity then contradicts the nonzero plane wave at the nonempty boundary.
6. Otherwise finite nonempty support has a true maximal nonzero degree L. No connectedness of D or its boundary is introduced.

S25_PROOF.md, Section 2: exact singularity and exterior/boundary centers

1. The j=l coefficient in the terminating Hankel formula is i^-1 (2l)!/(2^l l! k^(l+1))=-i(2l-1)!!/k^(l+1), multiplying r^(-l-1). e^(ikr)->1 as r decreases to zero.
2. Multiplication by r^(L+1) kills all lower-degree leading terms and all smaller inverse powers. The limit is (C2), including l=L=0 with (-1)!!=1.
3. If o is in Omega, continuity on a small closed interior ball gives local boundedness of u_s.
4. If o is on boundary(D), the standard smooth-domain graph has D below x3=g(x') and exterior above. Since g(0)=0 and Dg(0)=0, for small r one has |g(r omega')|<=r/2 uniformly for |omega'|<=1.
5. The cap omega3>3/4 therefore has r omega3>g(r omega'), and all these points lie in the local exterior for a common epsilon. Continuity up to the boundary gives boundedness in a still smaller neighborhood.
6. By (C1) this bounds v along the cap, so the left side of (C2) is zero there. The nonzero scalar on the right makes the top harmonic sum zero on the cap.
7. Its homogeneous polynomial vanishes on the open cone generated by the cap, hence is identically zero; basis independence contradicts maximal nonzero L. Thus both exterior and boundary centers are excluded.

S25_PROOF.md, Section 3 and scope

1. For an open D, the remaining alternative after Omega and boundary(D) is o in D. Its nonempty compact smooth boundary avoids o.
2. The one-sided smooth boundary makes every boundary point accessible from Omega. Both u_s and v are continuous there, so (C1) extends to every point, with no continuation through D.
3. The sound-soft condition gives exp(ik d.x)+v=0 on the entire boundary. Translation by o and division by exp(ik d.o) recover exactly Statement T's plane wave and unrestricted coefficients.
4. Theorem T, reconstructed above, yields the contradiction; finite spherical harmonic far field is therefore excluded about every o.
5. The argument uses connected exterior only for continuation and finiteness only in the specified algebraic and highest-degree steps. It is exact, compatible with finite approximations, and does not solve inverse uniqueness.

S01_ADVERSE_CHECKS.md: items 1-8

1. Item 1's rational example (x1-i)/(x1+i) has unit modulus on all real x1 and does show why decay is needed; its denominator is nonzero there. The actual finite amplitude and norm arguments address both obstructions.
2. Item 2's P=x3^2 makes its gradient zero on the whole plane; square-free reduction removes that artificial multiplicity. Lemma 1 supplies the needed stronger assertion.
3. Items 3-4 correctly identify generic direction/denominator clearing and open implicit-graph identification as necessary, and the original proof supplies each.
4. Items 5-6 correctly restrict complexification to germs and preserve the specialized equation using partial_z P!=0.
5. Item 7 uses continuity of the differential, not the invalid inference from continuous values constant on dense pieces.
6. Item 8's same-dimension tangent argument precludes a projection fold, and zero phase is separately a ray.

S01_ADVERSE_CHECKS.md: items 9-12

1. At r=R,z=z0 and a=-ikR exp(ik(z0-R)), a h0^(1)(kR)=(-i)^2 exp(ikz0)=-exp(ikz0). Thus the claimed circle is an exact compact one-dimensional nodal subset. The entire nodal set may contain other components; the example asserts existence of this circle, not global equality to one circle.
2. For incident j0 and a=-j0(kR)/h0^(1)(kR), the denominator -i e^(ikR)/(kR) is nonzero, so the entire radius-R sphere is nodal. This different incident field lies outside the theorem.
3. All-zero coefficients give a nowhere-zero plane wave; unrestricted complex phases and every fixed finite L are allowed by the proof.
4. Infinite multipoles need not have a polynomial amplitude or highest nonzero degree; distinct centers have distinct radial phases. The supplied proof makes no extension to these cases or to inverse uniqueness.

S12_ADVERSE_REPORT.md: items 1-14 and outcome

1. Items 1-11 repeat the conjugation, decay, nonsquare norm, square-free, localization, open-graph, specialization, germ-transcendence, continuous-differential, component and projection checks already reconstructed, with matching formulas and assumptions.
2. Item 12 computes the monopole sign correctly since (-i)^2=-1. Item 13's changed spherical incident wave is outside the target.
3. Item 14 correctly requires connected-domain continuation for a far-out-only interpretation. S25 explicitly supplies it for the additional connected-exterior physical theorem.
4. The outcome's prior no-gap statement is a historical bounded assessment, not a premise or a new computational/formal certificate.

S03_INITIAL_ASSESSMENT.md and S10_SOURCES.md

1. The initial enclosing-boundary target is exploratory and narrower than final T; final T is not inferred from that expectation.
2. The initial compact-curve route explicitly flags the singular-locus and curve-choice work still to be done. It is preserved as exploration and replaced by the fully local elimination lemma.
3. The needed general fact for a completed compact-curve route is that a nonconstant meromorphic function on a compact Riemann surface has a pole and its exponential then has an essential singularity; it is not used in T.
4. S10 names DLMF as the used formula reference and Stacks tags only as unused initial-route background. Exact source checking follows the sequential review. Novelty and priority are not asserted.

S08_RUN_RECORD.md, S15_PRELIMINARY.md, S18_SCOPE.md and S05_ORIGINAL_PROBLEM.md

1. S08's execution chronology and S15/S18's historical limited read scope and absence of previous model calls are provenance self-reports, not proof premises or statements about this fresh verifier.
2. S15 lists the precise threats already addressed in the supplied complete S16 reconstruction; no preliminary opinion is substituted for proof.
3. S05 fixes the original same-k,d, coefficient-one physical inverse problem and forbids substitutions or approximate equality. Neither T nor S25 purports to discharge either original terminal alternative.
4. The saved read receipts and old no-gap declarations can be checked for internal binding consistency, but cannot independently establish historical execution facts from the current packet.

Later duplicate sources S11, S22, S23, S24 and repeated verification boundary

1. S11 and S24 repeat the exact Statement T and its dependency/scope description; S22 repeats the twelve adverse checks; S23 repeats the six-section author proof, all of which were read directly in the supplied markdown.
2. No new mathematical implication appears in these copies. Byte identity is a separate mechanical audit, not inferred from visual similarity.
3. The repeated verification boundary requires both the original theorem and the separate S25 corollary, all adverse arguments and provenance checks. Historical labels, no-error opinions, seals and hashes are not mathematical premises.

Primary reference checks

The mechanical assembly supplement also verifies 501 disjoint raw/normalized spans covering all prompt bytes, 121 path/structural checks and 473 classified JSON field/container/item occurrences. See `source_assembly_audit.json`; historical claims remain separate from fresh structural checks. The executable is `source_assembly_audit_v2.py`; its preliminary boundary-check failure and the unexecuted draft are preserved, with actual outcomes in `source_audit_execution_log.json`.

The required arXiv-theorem searches preceded the web fallback. None of the returned statements matched; in particular a large-degree asymptotic at fixed radius was not confused with the fixed-degree radius limits. Primary NIST pages confirm the exact terminating coefficient and outgoing identity, including their normalization. [DLMF 10.49.1](https://dlmf.nist.gov/10.49.E1), [DLMF 10.49.6](https://dlmf.nist.gov/10.49.E6), [recurrence](https://dlmf.nist.gov/10.51.E1).

The stated small-radius sign and large-radius outgoing coefficient agree with the primary limiting forms. The proof's stronger finite-sum remainder follows directly from its exact formula. [DLMF 10.52](https://dlmf.nist.gov/10.52).

The cited curve/function-field correspondence and compact-Riemann-surface background exist. They were inspected only to check the preserved initial exploration; no compactification is a dependency of the final proof. [Stacks 0BY1](https://stacks.math.columbia.edu/tag/0BY1), [Stacks 0BXX](https://stacks.math.columbia.edu/tag/0BXX), [Stacks 09IB](https://stacks.math.columbia.edu/tag/09IB).

Standard dependencies were instantiated explicitly: polynomial UFD/Gauss, Euclidean algorithm over a field, real and complex implicit/inverse function theorems at the stated nonzero derivatives, one-variable holomorphic identity theorem, sphere-harmonic completeness, classical Helmholtz analyticity and the given boundary continuity. The latter only supplies boundedness and trace equality. Analyticity can also be seen by extending w to the harmonic function e^(kt)w(x) in one extra real coordinate.

Provenance and reproducibility

The preserved local `prompt.md` is 147331 bytes with SHA256 585bf137e62444eefdcdeea77030c12fd950d47bdaa27f98357d7a51cf96fff5 and uses 2891 CRLF line endings. Its raw spans are therefore not literally the LF source bytes claimed in the embedded transport description. Explicit CRLF-to-LF recovery reproduces all 25 advertised byte lengths and SHA256 digests, with no mathematical text change. Complete recovered snapshots, both raw/normalized span bindings and the original raw input are retained. This is a transport qualification, not an unsupported mathematical implication. No external frozen source file was accessed or changed.

Historical timestamps, receipt IDs, old no-call declarations and old no-gap statements remain historical self-attestations. Fresh byte/JSON/code checks establish internal packet consistency, not that those historical actions occurred. Both supplied seal.py programs were inspected and parsed, never executed. No mathematical numerical program is present or required.

`source_binding_audit.py` contains the mechanical recovery/check procedure; its report lists every selected original, source span, hash, duplicate and JSON consistency check. It uses exclusive output creation and must not be rerun in place over its existing generated outputs. Read-only reproduction and output-check instructions are in `reproduce_verification_checks.py`; execute it with the installed interpreter `C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe`. No installation is required. Repeating a mathematical audit still requires reading the original proof and these deductions; checksums are not a proof checker.

`reference_retrieval_raw.json` retains actual retrieval results; memory channel snapshots retain the structured deductions, reference comparisons and resolved tool/transport findings. `corollary_audit.md` contains a separately reconstructed S25 component audit. `STATE_DELTA.json` records the scoped local outcome without changing canonical control state. `DEPENDENCY_GRAPH.mmd` displays the actual dependency boundary. `CHECKSUMS.sha256` binds the final local artifacts.

Complete source inventory (every listed text was read; all bindings freshly checked after recorded LF recovery)

| ID | Logical original | Bytes | SHA256 |
|---|---|---:|---|
| S01 | author/ADVERSE_CHECKS.md | 5709 | 3a1d192a637b43b3a06d87baa0d3c58851f5d36db07a89b4bca96c61002b8ade |
| S02 | author/CHECKSUMS.sha256 | 723 | 592cae12f3cf5d67aaf642ba318e6fc36e6ab894b7be24c39cbd31a82c31f937 |
| S03 | author/INITIAL_ASSESSMENT.md | 2472 | c531f0134e062574c689666759e7ad77895d9eade2a8a9e576523a8bc4bacfcc |
| S04 | author/MANIFEST.json | 1814 | 9850c2d58ff8a5a67f5757259532fd4df0f35ab3982d3b691b955c4c26bcc847 |
| S05 | author/ORIGINAL_PROBLEM.md | 3562 | a3dce1f6ee5e58e2d8a39dfbe625f27e3612517e48ca055b517552fb403dcce3 |
| S06 | author/PROOF.md | 13756 | b137b002390c8945300cc8b4ae583d6aabf514c897722dd141554f4c5f928ee0 |
| S07 | author/READBACK.json | 1648 | c4aba66502e71408f442b4bd1a63f84b288cd4fc97cf4f9e8b9f6cb71a972ed8 |
| S08 | author/RUN_RECORD.md | 1867 | 93f12c6bbd9f9301f83ff5ea13fb735e54d5be53a705ae533baee75262973c34 |
| S09 | author/seal.py | 2165 | 7b67bcdb2a2d73a3569edc9aa407cc57510e7a165d822e9916b8d54de32263b5 |
| S10 | author/SOURCES.md | 2350 | b7d17a760cdf7d8f37c1119f6b6c47b34faea3403be32b9668f7292375ac2b00 |
| S11 | author/STATEMENT.md | 2398 | d5c9b39c2fcdffbc65619e002f56dc860e92a33831f3f94513296d59bff1be24 |
| S12 | independent/ADVERSE_REPORT.md | 4687 | 215088f376e4ff5d8d6453064150abe122d0155c2b0aafdb29566f40a5f0f345 |
| S13 | independent/CHECKSUMS.sha256 | 904 | 6e0e97c18fa18d5561a4ccb655cd85837a0e3b6379958267df4a8c3f29c50f7a |
| S14 | independent/MANIFEST.json | 3515 | fec7bc231b429b34eae51acec6379225bd9df1dd71f1322acfd99fa12afc5760 |
| S15 | independent/PRELIMINARY.md | 1174 | ca6fb3f430af3c17ef8ddfda7c4910c436bc9adbb88185929cb56d01a4756c5a |
| S16 | independent/PROOF_CHECKS.md | 14177 | 24d7164606cf6bee99103023d16d8d9bd755eb3b40cffc5d91681234bc49079d |
| S17 | independent/READBACK.json | 1852 | ff061e3ed95a2d801f3bcf2447602d01f65232ee4d71803a17c95a84c899d775 |
| S18 | independent/SCOPE.md | 1073 | afe413f0beb87b38840e4adda95b7750cf66330ba2eb065983aa54835ff6c12b |
| S19 | independent/SEAL.json | 474 | 4a27345db41f399729b606a654950ee4ccd11a1e978897b439a9e18042678584 |
| S20 | independent/seal.py | 3978 | c424d6fe0d767ef975542ff412050fa147a8bb77d2378a65db7b10ff68349065 |
| S21 | independent/SOURCE_RECEIPT.json | 2385 | 1088ece53cbc6ad18469322a5dbf14e9f6243b33e11a930820e86a1599607ae6 |
| S22 | independent/sources/ADVERSE_CHECKS.md | 5709 | 3a1d192a637b43b3a06d87baa0d3c58851f5d36db07a89b4bca96c61002b8ade |
| S23 | independent/sources/PROOF.md | 13756 | b137b002390c8945300cc8b4ae583d6aabf514c897722dd141554f4c5f928ee0 |
| S24 | independent/sources/STATEMENT.md | 2398 | d5c9b39c2fcdffbc65619e002f56dc860e92a33831f3f94513296d59bff1be24 |
| S25 | root_corollary/PROOF.md | 7356 | aa8f41f06fe714c1690b923bd37faf3ea0f605f9f7911ce8ce4e4d0f79071232 |

SOURCE_BINDINGS.json and the two complete repeated review-boundary sections were also read. Source historical locations were not opened. Runtime instruction/configuration files are listed in SOURCES_READ.json.
