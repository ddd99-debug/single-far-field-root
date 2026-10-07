# Independent verification result

Terminal verdict: PROVED

Run: 20260913T090226Z_5242fcdf7504

RH_MODE: AUDIT_RH

Allowed history visibility: the supplied statement and full markdown proof, the current contract and required skills, cited primary sources, and this run's verification artifacts. Mathematical reviewers used gpt-6-astra with ultra reasoning. Root reconstructed the proof in its textual order; independent subaudits provide additional checks and are not proof by consensus.

## Theorem statement

# Fixed-plane exclusion of finite outgoing poles, with an actual infinite-tail test

Fix k>0 and d in S^2, and keep the coefficient-one incident field p(x)=exp(ik x dot d).

(1) For any c in R^3, finite L, and arbitrary complex coefficients a_lm, the field p(x)+sum_(l=0)^L sum_(m=-l)^l a_lm h_l^(1)(k|x-c|)Y_lm((x-c)/|x-c|) has no nonempty embedded C1 two-dimensional zero-surface patch in R^3 minus {c}. Here Y_lm are spherical harmonics and h_l^(1) are the outgoing spherical Hankel functions. In particular no choice of finitely many outgoing multipoles at one point produces even one nonempty original admissible sound-soft obstacle, and hence cannot produce a distinct same-plane pair.

(2) Consequently, for every NONEMPTY original admissible obstacle D and every center c, its actual full far field F has infinitely many nonzero spherical-harmonic degrees after multiplication by exp(ik hat_x dot c). No assumption on the topology, shape, size, nesting or spectrum of D is imposed. If its actual scattered field continues as an outgoing Helmholtz solution to ALL of R^3 minus {c}, then there are no finite constants C,M,epsilon>0 such that |s(x)|<=C|x-c|^(-M) for 0<|x-c|<epsilon. This last conclusion is conditional on that genuine punctured-space continuation, not an assertion that every obstacle has it.

(3) The absence of a finite-order point singularity cannot be used to exclude the actual infinite-tail repair. For every a>0, the coefficient-one plane scattered by the ball B_(a/k)(0) has the exact outgoing expansion s_a(x)=-sum_(l>=0) (2l+1)i^l [j_l(a)/h_l^(1)(a)] h_l^(1)(k|x|) P_l(d dot x/|x|). This series and its derivatives converge on every compact subset of R^3 minus {0}; it gives the actual outgoing field, has zero WHOLE total trace on that ball, and has nonzero far field. Every sufficiently large degree is nonzero. At 0 it violates every finite power bound. The proof includes full-degree radial bounds and convergence; no finite cutoff is evidence for these assertions.

These statements rule out a specified exact construction and establish a necessary actual source condition. They neither prove full-class obstacle uniqueness nor construct an original counterpair. Part (3) is a classical physical comparison and an executed test of the attempted extension, not a new discovery of ball scattering. No claim is made for finitely many distinct source centers or for the older nonradial auxiliary families.

## Hypotheses and scope

- k>0, unit real d, coefficient-one plane incidence
- one center c in R^3, finite nonnegative L, arbitrary complex multipole coefficients
- embedded real C1 two-dimensional local zero patch away from c
- physical application: nonempty original admissible bounded smooth sound-soft obstacle; actual outgoing scattered field and whole Dirichlet trace on its exterior boundary
- finite-power exclusion assumes actual outgoing continuation to all punctured space
- ball parameter a>0; no finite cutoff or numerical estimate used as infinite evidence

The physical exterior G_D is the connected exterior scattering domain. If the admissible obstacle description permits bounded complement cavities, one accessible smooth outer patch suffices. Such a patch can be obtained near a point maximizing a coordinate on the compact obstacle closure: its outward side reaches the exterior halfspace and infinity. Thus obstacle components, holes, and interior eigenvalues do not create an extra restriction for this argument. Boundary residual derivatives in Lemma 5 mean derivatives of the trace on the sphere.

## Dependencies

The proof uses polynomial algebra over C(C), implicit function theorems, the identity theorem, radial ODE uniqueness, harmonic orthogonality/completeness, Green identities and representation, and holomorphic compact-convergence/Cauchy estimates. Its specialized algebraic, scattering and radial uses were reconstructed below. There is no hidden numerical certificate, formal axiom, prior phase result or author-verifier premise.

The cited spherical Hankel normalization is an exact match to [DLMF 10.49.1 and 10.49.6](https://dlmf.nist.gov/10.49). The [DLMF definitions](https://dlmf.nist.gov/10.47) identify the same spherical functions and h^(1)=j+i y. The native arXiv theorem query came first; none of its five results matched the cited exact identity. One result concerned related asymptotics and was not imported. The subsequent primary-source check verified the coefficients, integer degree, nonzero argument, and outgoing convention. Hazard--Ramdani and the earlier route are explicitly excluded dependencies.

## Sequential proof audit

### Lemma 1: elementary exponential obstruction

1. Expand nonzero Q(C,E) by E degree; composition with exp(-ic) is entire, and real interval zeros imply global zeros.
2. At c=iR the highest E degree has factor exp(nR); after division all lower terms vanish despite polynomial factors.
3. Nonzero q_n(iR) cannot approach zero at positive infinity; n=0 is the ordinary polynomial identity case.
4. An X-independent nonzero polynomial cannot vanish along an interval. Otherwise square-free reduction in C(C)[X] preserves generic roots; specialization denominators, leading coefficient and discriminant exclude only finitely many points locally.
5. At a nonexceptional real point, continuity and the complex implicit function theorem identify x(c) with one simple holomorphic algebraic branch.
6. The chosen rational denominator is a nonzero germ on that branch. Its value belongs to a finite algebraic extension of C(C), so power dependence and denominator clearing produce a nonzero polynomial relation in c and R.
7. Replacing E by -E covers the negative exponential and contradicts the first obstruction.

Critical errors: none. Gaps: none.

### Lemma 2: decaying rational spherical amplitude

1. On a zero patch exp(ir) is nonzero, so A=-exp(i(z-r)) and A A#=1; real arguments justify coefficient conjugation.
2. Uniform decay implies B=A A#-1 is not identically zero on the positive radial sheet.
3. c=r-z>0 off the nonnegative z-axis; displayed rational map has inverse (x,y,r-z), positive r, and image precisely that open region.
4. A two-dimensional embedded patch contains a point off the axis. The transformed numerator P is nonzero, since otherwise B would vanish on the entire open coordinate image and by continuity on the sheet.
5. If dc restricts nontrivially, ambient cotangent rank forces independence of dc with dx or dy; the C1 inverse function theorem gives a graph over a rectangle.
6. At least one polynomial coefficient in y is nonzero; a generic y0 leaves a nonzero P(X,y0,C). The graph and nonvanishing rational denominator meet every hypothesis of Lemma 1.
7. The contradiction at any noncritical point forces dc=0 on a smaller connected patch; integration along coordinate-disk paths gives c=c0>0.
8. The embedded patch is locally open in the regular c-level paraboloid, with (x,y) coordinates. Rational equality to a constant on an open set is a polynomial identity.
9. All real paraboloid denominators remain nonzero and r grows as x tends to infinity, contradicting decay of the nonzero constant.

Critical errors: none. Gaps: none.

### Lemma 3: finite outgoing form and coordinate normalization

1. b_l0=1 and b_l,j+1/b_lj=(l-j)(l+j+1)/(2(j+1)); insertion into the radial ODE terminates at j=l and gives the stated outgoing finite series.
2. l=0,1 agree with -i exp(iz)/z and -exp(iz)(1+i/z)/z; highest inverse power is -i D_l z^(-l-1) since b_ll=D_l.
3. Each homogeneous harmonic polynomial supplies Y_lm(X/r)=H_lm(X)/r^l; finite summation gives exp(ir) times a rational amplitude with only powers of r in its denominator.
4. Each fixed spherical harmonic is bounded on the real sphere and each finite outgoing radial term is O(1/r), so the full finite amplitude meets Lemma 2 uniformly.
5. X=k R^T(x-c0) and multiplication by exp(-ik c0.d) yield exactly exp(iX3); rotation preserves each finite harmonic degree and the similarity preserves C1 embedded patches.
6. The inverse normalization retains the same physical k,d and coefficient-one incident field; arbitrary complex coefficients and the zero-scattered-field case are included.

Critical errors: none. Gaps: none.

### Lemma 4: physical continuation and necessary infinite tail

1. Spherical projections of a smooth exterior Helmholtz solution satisfy the radial ODE. For each fixed degree, the Sommerfeld condition eliminates the incoming solution.
2. Green representation with boundary sources on a fixed sphere gives uniform far-field and differentiated far-field expansions; projecting those expansions yields a_lm(-i)^(l+1)/k for each fixed mode.
3. If far field vanishes, every outgoing modal coefficient vanishes; spherical completeness gives zero outside the sphere. No simultaneous infinite-degree/large-radius limit is needed.
4. Local Green representation on a ball uses separated boundary and evaluation points, giving analytic kernels and hence local real analyticity. Analytic continuation propagates zero in the connected physical exterior.
5. For outgoing homogeneous Dirichlet v, real k and the whole zero boundary trace give zero imaginary Green flux on large spheres; the far-field expansion yields k times the squared far-field norm, so Rellich implies uniqueness.
6. Translation gives exactly exp(-ik hat_x.c); any finite phase-adjusted far field is represented by finite coefficients using the invertible factors (-i)^(l+1)/k.
7. Equal far fields imply equality near infinity and then in G_D minus one point. Removing one point from a connected open subset of R^3 preserves path connectivity by a local path detour.
8. An exterior-facing smooth boundary patch away from c remains available for a nonempty bounded smooth obstacle; equality on the exterior side and the whole Dirichlet trace make the analytic finite total field zero there, contradicting Lemma 3.
9. The argument includes zero far field and disconnected obstacle components, and needs no interior spectral assumption.
10. Under actual continuation to all punctured space, each spherical projection retains its outgoing radial coefficient for every r>0 by ODE uniqueness.
11. The uniform finite power bound gives |s_lm(r)| <= C sqrt(4pi) r^-M; fixing l with l+1>M and using the nonzero leading Hankel singularity forces a_lm=0.
12. All remaining degrees form a finite set; completeness then gives a finite multipole field, contradicting the already established physical exclusion. The punctured-space continuation hypothesis is used explicitly.

Critical errors: none. Gaps: none.

### Lemma 5: actual ball-scattering infinite tail

1. Substitution j_l=z^l sum c_n z^(2n) gives c_(n+1)=-c_n/[2(n+1)(2l+2n+3)], with c_0=1/(2l+1)!! from the explicit incoming/outgoing normalization.
2. Bounding each product factor below by 2l+3 proves (5.2), including removable z=0 values; at fixed real a>0 it implies eventual positivity of j_l(a).
3. Factorial cancellation gives b_(l,l-m)/D_l=(1/m!) product 2(l-h)/(2l-h); the factors are at most one and tend to one for fixed m.
4. The reverse phase is (-i)^m, so the factorization in (5.3) is exact. A common factorial tail and finite-head convergence give B_l -> exp(-iz) uniformly on complex compact sets.
5. At z=a>0, exp(ia) B_l(a) -> 1 proves the lower bound (5.4). For other degrees the ODE implies r^2 W is constant and the explicit leading sine/cosine terms fix W=1/r^2, precluding a real Hankel zero.
6. Rodrigues integration by parts gives integral exp(ir mu)P_l(mu)dmu=2 i^l j_l(r). Legendre norm 2/(2l+1) yields (5.5); the given integral representation proves |P_l|<=1.
7. The power-series estimate gives uniform plane-wave expansion convergence on bounded real radial intervals. Dividing upper j_l(a) by lower h_l(a), and increasing a constant for the finite head, gives (5.6).
8. On every epsilon<=r<=R, (5.3) gives the summand majorant (5.7). Its consecutive-term ratio is (a^2/epsilon)/(2l+1), tending to zero.
9. Near a compact real set away from zero, complex square-root branches exist with r bounded away from zero; the angular polynomial grows at most exponentially in l for bounded complex argument.
10. Double-factorial domination therefore gives uniform holomorphic convergence on finitely many such neighborhoods. Cauchy estimates imply uniform convergence of each local derivative, and termwise Helmholtz follows.
11. For r>=R0, positivity of b_lj and reverse coefficient bounds yield the first estimate (5.8). Applying (partial_r-i) adds (j+1)/r, bounded by (l+1)/r, and yields the second.
12. The coefficient-weighted bounds are summable for every R0>0. The second gives uniform O(1/r) decay of r(partial_r-i)s, and the first permits dominated convergence of the full far-field expansion.
13. At r=a, the convergent series cancels the whole incident trace exactly. The ball is admissible, and Lemma 4 exterior uniqueness identifies this outgoing solution with the actual field.
14. Zero scattered field would contradict its nonzero boundary trace; Lemma 4 then ensures nonzero far field.
15. Every sufficiently large degree is nonzero; fixing such a degree above any proposed power M contradicts the finite-growth bound at zero.
16. Rotation and scaling restore the original k,d and ball radius a/k. Boundary residual derivatives mean derivatives of the trace on the sphere; their convergence follows from compact derivative convergence and trace cancellation.
17. Only one physical ball is supplied; no equality of far fields for two distinct obstacles is inferred.

Critical errors: none. Gaps: none.

### Main scoped theorem, limits of use and reproducibility

1. Assertion (1) follows from Lemmas 1-3 with exact normalization.
2. Assertion (2) follows from Lemma 4, with genuine punctured-space continuation required only for its finite-growth clause.
3. Assertion (3) follows from the all-degree analytic estimates and exact physical identification in Lemma 5.
4. No argument promotes a finite diagnostic or a residual to infinite proof. The mentioned accompanying check.py was not provided in the proof and is not needed for any claimed identity or infinite conclusion; no execution or provenance claim about that file is certified.
5. The submitted scope explicitly leaves open the existence or exclusion of a distinct admissible pair for the same coefficient-one incident plane. The older route and its endpoint sequence are not premises of this proof.

Critical errors: none. Gaps: none.

## Independent review and adjudication

An independent algebraic reviewer checked Lemmas 1-2, then Lemma 4. An independent radial reviewer checked Lemma 5 with its displayed dependencies. Both reported no critical error or gap. Root separately checked every lemma and all interfaces. The topology/physical-exterior wording and interpretation of boundary trace derivatives were examined and found consistent with the proof, not missing mathematical steps.

## Scope limitations and first open arrow

No first unproved or false line was found in the submitted scoped theorem. The single first open arrow beyond its scope remains:

**The established one-center exclusion and admissible infinite tail -> existence or exclusion of a distinct admissible obstacle pair for the same coefficient-one incident plane and full outgoing field.**

That arrow is not asserted by this proof. No claim is made for multiple distinct source centers, automatic point continuation for every obstacle, an original counterpair, or full obstacle uniqueness. The historical provenance or execution of an accompanying check.py is not certified: that file is not needed as mathematical evidence. No computation or formalization was used to establish an infinite assertion.

## Reproducibility and artifacts

Read the original request in prompt.md, then the ordered statement_checks and reference_checks snapshots under audit_logs. Reconstruct the displayed exact deductions, without a finite-degree cutoff. Repeat the full native theorem query saved in reference_search_arxiv.json and, since it has no exact match, inspect the linked DLMF equations and definitions. The JSON verifier output is verification.json; STATE_DELTA.json records only a scoped audit result and makes no canonical-state changes. DEPENDENCY_GRAPH.mmd records the proof arrows and the excluded open problem. CHECKSUMS.sha256 covers the immutable report artifacts and the input prompt, excluding itself and the runtime-owned live log.md. No runtime or package installation, branch change, publication, Goal operation, control-state edit, or modification to a different workspace was performed.
