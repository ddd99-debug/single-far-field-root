# Independent verification result

Terminal verdict: PROVED

Run_id: 20260913T091626Z_05dfb4bec015

RH_MODE: AUDIT_RH

Allowed history: supplied statement and complete proof, verification contract and required skills, directly retrieved mathematical normalization. Previous author verdicts and other runs were not read. Independent mathematical helpers inherited gpt-6-astra / ultra.

## Theorem and hypotheses

The accepted theorem is exactly the four scoped assertions in the submitted packet: finite one-center outgoing multipoles have no C1 two-dimensional zero patch for the fixed coefficient-one plane; a nonempty original admissible obstacle has an infinite phase-adjusted far-field degree tail and, conditional on genuine full punctured-space continuation, no finite power bound at the point; the actual ball response realizes the stated infinite tail with all local derivatives, whole trace and radiation properties; and at most two outgoing monopoles cannot yield a C1 total zero patch or an actual obstacle far field of that form.

The hypotheses k>0, d in the real unit sphere, real centers, arbitrary complex strengths, finite degree in assertion (1), a>0 in assertion (3), positive off-axis radii in the meridian argument, and the explicit continuation condition in assertion (2) are retained. Physical consequences use the bounded smooth sound-soft boundary and its connected radiating exterior. They do not require the obstacle itself to be connected, nor any nesting, shape, size or spectral condition.

## Dependencies and proof audit

This is a mathematical audit, with elementary exact reasoning. No numerical residual, finite cutoff, executable diagnostic, previous verifier result, formal build or multi-agent consensus is a premise. The two supplemental audits independently reconstructed the radial and two-center deductions; the root independently reconstructed the entire proof in textual order. The following records include the small deductions supporting the decision.

### Statement and definitions

- Hypothesis: Fixed k>0 and real unit d; coefficient-one plane incidence.
- Hypothesis: Finite degree L and arbitrary complex one-center multipole coefficients.
- Hypothesis: Nonempty original admissible sound-soft obstacle; physical use involves its bounded smooth boundary and connected scattering exterior.
- Hypothesis: The finite-growth implication expressly assumes genuine outgoing continuation to every point of punctured space.
- Hypothesis: Ball parameter a>0; all-degree and all-derivative convergence required.
- Hypothesis: Two arbitrary real monopole centers and complex weights, with degeneracies included.
- No stronger global obstacle uniqueness claim is made.
- The smooth zero patch is only C1; it need not be analytic.
- Finite source restrictions are on the proposed field and do not redefine the obstacle.

Critical errors: none. Gaps: none.

### Lemma1: exponential obstruction

- The identity on a real interval makes the exponential polynomial entire and identically zero.
- At c=iR division by exp(nR) suppresses every lower exponent times its polynomial coefficient.
- A nonzero leading polynomial q_n(iR) cannot tend to zero; n=0 is covered.
- Factoring over C(C), removing repeats and excluding finitely many coefficient/discriminant zeros preserves the relevant graph on a smaller interval.
- Continuity and simple-root implicit functions select a single analytic algebraic branch.
- The rational value belongs to its finite field extension, hence satisfies a nonzero polynomial in C,E; changing E to -E covers the negative exponential.

Critical errors: none. Gaps: none.

### Lemma2: rational spherical amplitude

- At a real zero, A=-exp(-i(r-z)), so AA#-1=0; uniform decay makes this rational function nonidentically zero.
- c=r-z>0 is a rational smooth coordinate off the nonnegative axis; a two-dimensional patch has a point there.
- Clearing nonvanishing denominators produces a nonzero polynomial P(x,y,c).
- If dc has nonzero restriction, dx or dy is independent of it on the tangent plane, giving a C1 graph over a rectangle.
- Specializing the independent y coordinate outside the finite zero set of one nonzero coefficient leaves a genuine polynomial equation for x(c), contradicting Lemma1.
- If dc vanishes throughout a small connected patch, c is constant and the patch is relatively open in its paraboloid.
- A rational identity on that open paraboloid extends by a polynomial identity, and its nonzero constant value contradicts decay along the paraboloid at infinity.

Critical errors: none. Gaps: none.

### Lemma3: finite radial form and normalization

- For h=e^(iz) sum c_j z^(-j-1), the radial ODE gives c_(j+1)=i(l-j)(l+j+1)c_j/(2(j+1)); the stated b_lj and powers of i satisfy this recursion.
- The leading far-radius coefficient is (-i)^(l+1), and the singular coefficient is -i(2l-1)!!.
- Spherical harmonics lift to homogeneous harmonic polynomials, making every finite multipole amplitude rational with denominator a power of r and uniform O(1/r) decay.
- X=k R^T(x-c0), R e3=d, and multiplication by exp(-ik c0·d) give incident exp(iX3) exactly, preserving zeros and arbitrary coefficients.
- Lemma2 proves assertion (1), including zero coefficients.

Critical errors: none. Gaps: none.

### Lemma4: scattering preliminaries

- Projecting a smooth Helmholtz solution on each harmonic gives its radial ODE; the outgoing condition removes the incoming radial solution.
- At fixed l,m, the far-field coefficient equals a_lm(-i)^(l+1)/k. Green representation on a fixed enclosing sphere gives uniform far-radius expansions and derivative expansions.
- Zero far field therefore kills each fixed outgoing coefficient without interchanging an infinite-degree limit; completeness gives zero outside the sphere.
- Separated boundary and evaluation points in local Green representation give real analyticity and connected-domain continuation.
- For a homogeneous outgoing Dirichlet difference the whole boundary removes inner imaginary flux, leaving k times the squared far-field norm equal to zero; Rellich then gives uniqueness.

Critical errors: none. Gaps: none.

### Lemma4: finite far fields and growth at the point

- Translating the center adds exactly exp(-ik hat_x·c) to the far field.
- A finite phase-adjusted spherical polynomial determines a finite multipole sum with the same far field.
- Rellich followed by analyticity identifies the two fields in the connected exterior minus the center; removing finitely many points preserves path connectedness in dimension three.
- A smooth physical boundary patch away from the center inherits the zero whole total trace, contradicting Lemma3.
- A uniform C r^(-M) bound gives the same fixed-degree harmonic bound, while any nonzero outgoing degree l has singular order l+1.
- Each l+1>M is eliminated separately by its nonzero leading radial coefficient. Completeness then leaves only finitely many degrees, already excluded.
- This argument expressly requires full punctured-space continuation and does not assert it for every obstacle.

Critical errors: none. Gaps: none.

### Lemma5: equations (5.1)–(5.4)

- Inserting z^l times an even power series into the radial equation gives successive ratios -1/[2n(2l+2n+1)] and the stated normalization 1/(2l+1)!!.
- Bounding each denominator factor below by 2l+3 gives (5.2), hence positivity of j_l(a) for all sufficiently large l at each fixed a>0.
- Reversing b_lj gives exactly (1/m!) product 2(l-h)/(2l-h), bounded by 1/m! and converging termwise to 1/m!.
- The common exponential tail proves compact-uniform B_l(z)→exp(-iz). At real positive a, e^(ia)B_l(a)→1, yielding (5.4).
- The real j,y Wronskian is 1/a^2 by the radial equation and leading real sine/cosine terms; thus no h_l^(1)(a) vanishes.

Critical errors: none. Gaps: none.

### Lemma5: plane wave and all-degree local convergence

- Rodrigues integration by parts gives integral exp(ir mu)P_l(mu)dmu=2i^l j_l(r); the stated Legendre norm yields the coefficient (2l+1)i^l.
- The Legendre integral representation has integrand modulus at most one for real mu in [-1,1], justifying the uniform real compact expansion.
- Combining the j_l upper bound and h_l(a) lower bound gives (5.6), with a finite constant enlarged for the finite head.
- For epsilon≤r≤R, the reversed h_l formula yields the summable majorant (5.7). The ratio of consecutive degree majorants tends to zero for every fixed epsilon>0.
- At each compact real set away from zero there are fixed complex neighborhoods with a holomorphic nonzero square root r and bounded mu=z/r.
- The explicit Legendre coefficients bound P_l by an exponential in l on those neighborhoods. All extra exponential factors are dominated by (2l+1)!!.
- Local uniform holomorphic convergence and Cauchy's formula give convergence of every spatial derivative and termwise Helmholtz validity.

Critical errors: none. Gaps: none.

### Lemma5: radiation, physical identification, and point growth

- For r≥R0, reversing the finite radial coefficients gives sum b_lj R0^(-j)≤D_l R0^(-l)e^(R0).
- Applying r(∂r-i) to each finite radial term adds (j+1)/r, bounded by (l+1)/r, giving (5.8).
- Both majorants remain summable after multiplying by (2l+1)|j_l(a)/h_l(a)|. The derivative bound proves uniform Sommerfeld radiation.
- The first majorant permits dominated passage to the far-field limit over all degrees.
- At r=a, the entire spherical trace cancels the plane wave exactly. Outgoing Dirichlet uniqueness identifies the series with the actual ball response.
- The response is nonzero because exp(ia mu) never vanishes; zero far field would imply zero response by Rellich.
- Every sufficiently large coefficient is nonzero, so the fixed-degree finite-growth argument excludes every finite power bound at zero.
- The inverse scaling makes the physical radius a/k and argument kr, with original incident coefficient one.

Critical errors: none. Gaps: none.

### Main scoped theorem and original limit of use

- Assertions (1)–(3) follow from the preceding deductions within their exact stated hypotheses.
- The all-degree ball example demonstrates a genuine punctured-space infinite tail and one whole wall, without supplying a second wall or any same-plane pair.
- The accompanying check.py is described as finite diagnostics only and is not a premise; no executable artifact was needed for the mathematical reasoning.
- The declared original same-plane distinct-obstacle problem remains unresolved and is not promoted by the scoped proof.

Critical errors: none. Gaps: none.

### Lemma6: algebraic arcs and phases

- A nonconstant embedded C1 arc has a nonzero coordinate derivative locally; square-free factorization and finite discriminant exceptions select an analytic irreducible algebraic branch.
- The curve function field is finite over a nonconstant coordinate field; adjoining algebraic f,Z remains finite with transcendence degree one.
- If f is nonconstant, it is transcendental over C, and a polynomial relation with the coordinate has positive coordinate degree, so the coordinate and then the entire extension are algebraic over C(f).
- On a subarc with df≠0, f is a local complex parameter. A polynomial relation for Z=exp(if) then gives an entire exponential-polynomial identity, impossible by Lemma1.
- A complex image arc suffices for the identity theorem; f need not take real values. If df vanishes identically on the branch, f is constant.

Critical errors: none. Gaps: none.

### Lemma7: exact quadratic elimination

- At a real zero, conjugating 1+AX+BY=0 uses |X|=|Y|=1 and coefficient conjugation only.
- Since BY=-(1+AX)≠0, substitution in the conjugate and multiplication by X(1+AX) are legitimate.
- The exact result is AX^2+(1+AA#-BB#)X+A#=0, with no dropped cross term.
- Delta is rational and tends to one for independently large radii, hence is nonidentically zero.
- Away from Delta=0, the two simple roots are local holomorphic algebraic functions; actual phase continuity selects one root on a smaller patch.
- A,B,X,Y and 2AX+C are nonzero on the selected patch.

Critical errors: none. Gaps: none.

### Lemma8: noncollinear centers

- The determinant of (r1,r2,z) is d·[(x-c1)×(x-c2)]/(r1 r2), with zero set precisely the plane through the centers parallel to d.
- A two-dimensional patch inside that plane is relatively open there. Analytic continuation on the punctured plane would force the field to vanish at plane infinity, contradicting plane modulus one and decaying monopoles.
- Off that plane the radial/incident coordinates form a local chart.
- At fixed r1,r2, ∂z U=i exp(iz)≠0, so no nonzero tangent vector of the zero patch can lie in the radial projection kernel.
- The patch is therefore a C1 graph over an open radial rectangle, which contains a point with Delta≠0.
- There X/Y is algebraic and equals exp(i(r1-r2)). A generic fixed r2 gives an algebraic function of the varying r1, contradicting Lemma1.

Critical errors: none. Gaps: none.

### Lemma9: collinear geometric reduction

- After midpoint translation the centers can be labeled ±h e3, h>0, with the incident translation phase absorbed into the arbitrary weights.
- The radial identity z=(t^2-s^2)/(4h) and meridian Jacobian 2h rho/(st) are exact.
- A zero patch has an off-axis point. Projection to (s,t) has kernel dimension one, ruling out rank zero on its two-dimensional tangent plane.
- Rank two would force the meridian field to vanish on an open set and then the connected meridian region, contradicting its behavior at infinity.
- Thus local constant rank one yields a nonconstant embedded C1 meridian zero arc.
- The physical off-axis region has s,t>0 and strict |t-s|<2h, used in the final contradiction.

Critical errors: none. Gaps: none.

### Lemma9: Delta-zero branch and regular-sheet wedge

- If Delta vanishes throughout the arc, clearing denominators gives a nonzero polynomial curve. X=-C/(2A) and Y=-(1+AX)/B are rational there, so Lemma6 forces both phases constant.
- Otherwise choose an open arc with Delta≠0 and its continuous analytic root sheet.
- On this sheet omega1=dX/X-i df1 and omega2=dY/Y-i df2 annihilate the arc tangent.
- A nonzero real tangent vector is also a nonzero vector of C^2; its annihilator is a one-dimensional complex cotangent space, so the wedge coefficient W vanishes along the arc.

Critical errors: none. Gaps: none.

### Lemma9: both-sheet nontriviality and norm

- At s=R sigma,t=R tau near (R,2R), C=1+O(R^-2), and sqrt(Delta) near one has a convergent expansion in R^-2.
- The small root is X=-A#+O(R^-3), with Y=-1/B+O(R^-1). The product X_small X_large=A#/A yields the large root -1/A+O(R^-1).
- For the large-X sheet, the next cancelling term in 1+AX gives Y=-B#+O(R^-3); the leading terms on both sheets are nonzero.
- Uniform holomorphic scaled remainders and Cauchy estimates give both logarithmic differentials coefficients O(R^-1).
- Direct calculation gives df1∧df2=[1+(s-t)/(2h)]ds∧dt. Cross terms are O(1) and the logarithmic wedge O(R^-2), so W(R,2R)=R/(2h)+O(1) on both sheets.
- Implicit differentiation expresses W rationally in s,t,X. Its product at both roots is a nonzero rational function by the asymptotic test, even if the quadratic splits.
- Clearing denominators gives a nonzero polynomial N vanishing on the regular zero arc. On s,t>0 and Delta≠0 both roots and both Y values are nonzero, so no sheet-pole degeneracy invalidates this use.
- The test ray is used only to disprove an algebraic identity and need not be physically accessible or connected to the physical patch.

Critical errors: none. Gaps: none.

### Lemma9: final algebraic-arc contradiction

- The arc lies on Delta's cleared polynomial or on N; restricting to a regular irreducible algebraic subarc and adjoining X,Y permits Lemma6 for each phase.
- If f1=u and f2=v, then delta=t-s=v-u and z=s-u.
- Substitution in 4hz=t^2-s^2 yields (2delta-4h)s=-4hu-delta^2.
- Strict |delta|<2h makes the coefficient nonzero, so both s,t are constant, contradicting the embedded nonconstant meridian arc.
- The excluded coefficient-zero case is exactly the off-axis triangle equality, already outside the chosen region.

Critical errors: none. Gaps: none.

### Final extended scoped theorem

- Coincident centers and zero amplitudes reduce to at most one monopole, covered by Lemma3; distinct nonzero centers are exhausted by Lemmas8 and9.
- Rotation, scaling, and translation only reparameterize arbitrary complex strengths and preserve the same coefficient-one physical incidence.
- A physical far field equal to at most two monopole far fields identifies the scattered field with that sum by Rellich and continuation in the connected radiating exterior minus the finite centers.
- A smooth whole-trace boundary patch can avoid the finite centers and contradicts the established zero-patch exclusion.
- Disconnected obstacles are covered through their radiating exterior; no obstacle connectedness or spectral condition is used.
- Three sources, two separated higher multipole fields, general infinite tails, and the distinct-obstacle same-plane problem remain outside this theorem.

Critical errors: none. Gaps: none.

## External reference check

The required theorem search was executed first with the full Hankel identity. It returned four nonmatching results and one matching formula candidate from arXiv:1907.09746, Definition 5.4, whose indexed notation was ambiguous. That secondary result is not used as authority. The cited official [NIST DLMF section 10.49](https://dlmf.nist.gov/10.49) directly confirms equations 10.49.1 and 10.49.6. The [definition context](https://dlmf.nist.gov/10.47) is spherical, unmodified, and has the outgoing sign used in the proof. The proof also independently derives the formula by the radial ODE. Raw search output is preserved in arxiv_search_raw.json.

The Hazard–Ramdani paper is explicitly excluded from the proof's premises, so its separate historical route is not a dependency. Failures of optional direct TeX and arXiv HTML endpoints did not prevent inspecting the exact official DLMF equations; these are retrieval limitations, not mathematical failures.

## First unproved or false line and scope limitations

No unproved or false line was identified within assertions (1)–(4). The first open original arrow is: decide existence or exclusion of a distinct original admissible obstacle pair for the same coefficient-one plane and its full outgoing field. This audit supplies no such arrow. It also does not exclude three monopoles, two separated higher-multipole fields, or general infinite tails. No canonical claim ledger, workflow, Git branch, Goal status or external publication has been changed.

## Reproducibility and completion

Read the supplied proof in its displayed order, compare it to statement_checks.jsonl, and reconstruct the exact deductions recorded above. Repeat the full-statement theorem query in arxiv_search_raw.json and inspect the two DLMF equations and their definitions. The full-degree convergence arguments use fixed positive epsilon and fixed-degree limits, not executable truncations. No computational theorem or formal proof is claimed; consequently no mathematical runtime installation, computation source or axiom audit is required.

The verifier output is verification.json. STATE_DELTA.json is a local audit record only. DEPENDENCY_GRAPH.mmd shows the scoped dependency graph. The five memory channels and metadata are copied into evidence/ after final persistence. CHECKSUMS.sha256 records all resulting files except itself.

