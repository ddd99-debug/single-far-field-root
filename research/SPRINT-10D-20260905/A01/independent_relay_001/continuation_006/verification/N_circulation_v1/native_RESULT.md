# Independent verification result

Terminal verdict: PROVED

This verdict is restricted to the four conclusions of [the supplied statement](statement.md). It is an independent mathematical proof audit, not a promotion of the original uniqueness conjecture or canonical project state.

Run: 20260908T184137Z_83408304e5e8  
RH_MODE: AUDIT_RH  
History visibility: supplied statement and complete proof, applicable verification instructions and skills, current-run artifacts, and the supplementary standard-function source checks recorded below. No prior author verdict or hidden history was used.  
Required model configuration: gpt-6-astra / ultra, confirmed in the existing verification configuration and inherited by both bounded independent review tasks.

The machine verdict is `correct`. There are zero critical errors and zero gaps. [verification.json](verification.json) is the schema-validated final payload.

## Theorem and hypotheses

The complete statement is preserved in [statement.md](statement.md), and the existing [prompt.md](prompt.md) preserves the statement together with the entire proof. The object remains the coefficient-one sound-soft plane-wave field for fixed k>0 and d in S^2 in the exterior of a bounded, one-sided C-infinity open obstacle with connected exterior.

The asserted conclusions are nonzero integral phase circulation on every bounded nonzero component; continuous distributionally divergence-free zero extension of its current, zero total current and incident-normal plane flux, and the stated strict-sign reversals; the necessary bounded component for every appropriately oriented same-data pair; and the nested increment and family maximality conclusions.

## Scope and first open arrow

There is no unsupported or false line within the scoped theorem.

The single first open arrow toward the original uniqueness goal remains:

> Full physical plane-wave Dirichlet scattering admissibility implies absence of a bounded nonzero component with the circulation and incident-current reversal established here.

The proof does not establish that arrow. It does not exhibit a distinct same-data physical pair, prove original injectivity, or authorize an original-goal verified blueprint.

## Sequential verification

The following records follow the order of the supplied markdown. Every deduction was checked by the main verifier; the two independent review tasks were additional error searches, not evidence by consensus.

### 1. Statement / hypotheses and scope

Status: checked; critical errors: 0; gaps: 0.

1. k>0 and a fixed unit d; bounded one-sided C-infinity open obstacles, connected exterior, coefficient-one incident plane wave, sound-soft trace on the entire boundary, and outgoing scattered field are retained.
2. Omega always denotes a bounded connected component of the open nonzero set in G_D, not an arbitrarily chosen nodal subdomain or a substitute field.
3. Conclusions 3 and 4 require equality of the full complex far field for the same k,d; equality is needed only in the unbounded common exterior.
4. The task asks for a necessary condition and a maximal-family-member statement; neither full uniqueness nor existence of an ambiguous pair is a target conclusion.

### 2. Scope, dependencies, and conventions

Status: checked; critical errors: 0; gaps: 0.

1. Classical smooth boundary regularity for the specified sound-soft scattering solution provides smooth exterior traces; only fixed-obstacle compact C1 bounds are used.
2. For each real/imaginary part, exp(k s)U(x) has (Delta_x+partial_s^2) equal to zero, so harmonic analyticity gives interior real analyticity.
3. The scattered field and gradient O(1/r) estimates and uniform far-field expansion are the standard outgoing Helmholtz asymptotics outside a ball, with k positive.
4. The local precursor document is explicitly motivational; its mechanism is reproved below and no previous verdict is imported.

### 3. lem:physical-preliminaries

Status: checked; critical errors: 0; gaps: 0.

1. Analyticity and connected G_D extend b Re(U)+c Im(U)=0 from an open set to all G_D.
2. The two positive-radius subsequences on x=r d isolate b and c using the coefficient-one plane wave and O(1/r) scattered field.
3. For a large ball |U|>1/2 throughout its connected exterior; any unbounded component meets it, so exactly one component is unbounded and every other component is contained in this ball.
4. A boundary point of Omega in G_D with nonzero U would have a connected nonzero ball intersecting Omega, forcing it into the open component, a contradiction.
5. A boundary point outside G_D lies in closure(D) but cannot lie in open D, hence is on partial D and has the zero exterior trace.
6. Finite smooth boundary charts and compact interior coverage give bounded U and gradient on the compact exterior region; finite volume then gives finite gradient energy on Omega.
7. The zero extension of U into D is continuous across its zero Dirichlet trace.
8. j=v grad(w)-w grad(v) is analytic and div(j)=v Delta(w)-w Delta(v)=0.
9. Expansion of conjugate(p+O(1/r))(ik d p+O(1/r)) gives j=k d+O(1/r), and d unit yields j dot d -> k.

### 4. lem:modulus-cutoff

Status: checked; critical errors: 0; gaps: 0.

1. rho is smooth and strictly positive inside Omega; grad(rho)=(v grad(v)+w grad(w))/rho implies |grad(rho)|<=|grad(U)|.
2. The closed set closure(Omega) intersect {rho>=epsilon} is compact and disjoint from the boundary because the extended rho vanishes there; it is a compact subset of Omega.
3. chi(rho/epsilon) and its product with any smooth a therefore have compact support; no boundary control of derivatives of a is needed.
4. Each fixed x in Omega eventually lies outside {epsilon<rho<2epsilon}; dominated convergence with the finite gradient energy makes the transition-layer energy tend to zero.

### 5. lem:lift-rigidity-without-bounded-lift

Status: checked; critical errors: 0; gaps: 0.

1. A continuous phase lift differs locally from a smooth argument by a continuous 2pi-integer-valued function, hence is smooth.
2. Direct differentiation gives beta=d theta, j=rho^2 grad(theta), and |j|<=rho |grad(U)|.
3. The bounded smooth composition arctan(theta) times the modulus cutoff is an admissible compactly supported test even for an unbounded lift.
4. Expansion of integral j dot grad(arctan(theta) chi)=0 gives equation (1) with the stated sign and derivative 1/(1+theta^2).
5. The cutoff derivative is supported where epsilon<rho<2epsilon; |arctan(theta)|<=pi/2 and rho/epsilon<=2 yield exactly the bound pi C times the transition-layer gradient energy.
6. Fatou's lemma applies to the nonnegative left integrands along any epsilon sequence tending to zero and forces the limiting integral to zero without a prior global bound on theta.
7. The limiting integrand is continuous and rho>0, so grad(theta)=0 pointwise; connectedness makes theta constant.
8. A constant theta gives the nontrivial real relation -sin(theta) v+cos(theta) w=0 on open Omega, contradicting physical real-linear independence.

### 6. lem:period-detection

Status: checked; critical errors: 0; gaps: 0.

1. Local smooth arguments give beta=da, so beta is smooth, real and closed.
2. Continuation of arguments along finitely many overlapping path intervals makes a closed-path integral equal to 2pi times an integer.
3. Open connected subsets of R3 are polygonally connected; if all closed-path periods are zero, path integration from a fixed base argument defines a path-independent smooth real lift.
4. Local path integration shows exp(i theta)=U/rho; this contradicts the previous lemma, so some closed piecewise smooth loop has a nonzero integer period.
5. Polygonal paths already are piecewise C-infinity. Equivalently, local-primitive homotopy invariance permits smoothing without changing the period.
6. The local-primitive subdivision argument, with polygonal approximation within the open domain for continuous homotopies, shows a contractible loop has zero period. Thus Omega cannot be simply connected.

### 7. lem:current-extension-and-reversal

Status: checked; critical errors: 0; gaps: 0.

1. At every boundary point of Omega, rho tends to zero and the fixed-obstacle gradient is bounded; |j|<=rho |grad(U)| makes the zero extension continuous and compactly supported.
2. For any globally smooth real phi, phi chi(rho/epsilon) is a compactly supported test in Omega; phi and grad(phi) only need bounds on compact closure(Omega).
3. Expanding div(j)=0 gives equation (2). Its right side is bounded by 2 C sup|phi| times the shrinking-layer gradient energy, so tends to zero.
4. Dominated convergence applies on the left since j and grad(phi) are bounded on a finite-volume compact region. This proves orthogonality to all such gradients and distributional divergence zero.
5. Taking phi=x_l for each coordinate gives the zero vector integral of j.
6. If h=j dot d vanished on open Omega, analytic continuation in connected G_D would contradict h -> k>0. Thus h is nontrivial.
7. A continuous nontrivial one-signed h on open Omega has a strict nonzero integral of that sign; zero total current therefore forces both signs on nonempty open subsets.
8. For orthogonal coordinates x=y+t d, the zero extension is bounded with a common compact planar support, so its slice integral q(t) is continuous and compactly supported.
9. The already-proved identity for every smooth phi permits phi=eta(x dot d) despite its noncompact transverse support. Fubini gives integral q eta'=0.
10. Thus q'=0 as a distribution on R; continuity and compact support imply q(t)=0 for every real t, not merely almost everywhere.
11. The image I of nonempty connected open Omega under x -> x dot d is a nonempty open interval.
12. Choose a countable cover by boxes V_n times I_n contained in Omega. Analytic nontriviality forbids h from vanishing on an entire box.
13. A nonzero value in each box selects y_n such that t -> h(y_n+t d) is analytic and not identically zero on I_n. Its zeros are discrete and countable.
14. If t is exceptional and belongs to I_n, it is a zero on that selected line. Since the I_n cover I, the entire exceptional set is countable.
15. For every remaining t the slice contains a nonzero h value; continuity gives a planar open set of a strict sign, and its zero flux forces the other sign on another relatively open subset.

### 8. lem:exterior-matching-and-component-exclusion

Status: checked; critical errors: 0; gaps: 0.

1. Subtracting the fields cancels the identical coefficient-one incident waves. The difference is an outgoing Helmholtz solution with zero full complex far field outside a common ball.
2. Projection onto each spherical harmonic and angular integration by parts give the displayed radial ODE; smoothness justifies the projection and radial differentiation.
3. The two radial basis solutions are the spherical Hankel functions. The Sommerfeld condition annihilates the incoming coefficient: r(a'-ik a) for a nonzero incoming mode has nonvanishing leading modulus.
4. The outgoing h_l^(1)(kr) coefficient of exp(ikr)/r is (-i)^(l+1)/k; zero far field, or the projected uniform O(r^-2) remainder, makes every c_lm zero.
5. Completeness on each sphere gives zero difference there; smoothness upgrades L2 equality to pointwise equality. Analytic continuation is used only on connected E.
6. For q in partial E intersect G_D, q in G_H would give a connected common-exterior ball meeting E, hence contained in E, contradicting q being a boundary point.
7. A point of open H has a neighborhood disjoint from E and cannot be in closure(E). Therefore q lies on partial H.
8. Approaching q from E, equality with the smooth exterior zero trace of U_H and continuity of U_D at q give U_D(q)=0.
9. A path in a nonzero component cannot meet partial E; hence any component meeting E lies wholly in E. The far-exterior component is the unique unbounded one, so all excluded components are bounded.
10. One-sided smooth boundary implies D=int(closure(D)): each boundary chart contains an exterior side, so no boundary point is interior to closure(D).
11. If open H were contained in closure(D), it would lie in its interior D. Thus H not contained in D yields the nonempty open set H minus closure(D).
12. Analytic nonvanishing on open sets supplies x in that set with U_D(x) nonzero. Its component is disjoint from E because x belongs to H; it is the required bounded component.
13. No assumption is made on intersections of obstacle boundaries or on the bounded components of the common exterior.

### 9. lem:nested-increments-and-maximality

Status: checked; critical errors: 0; gaps: 0.

1. D subset H implies closure(D) subset closure(H), so G_H subset G_D. Connectedness of G_H makes E=G_H.
2. Each component A of open H minus closure(D) is nonempty open and bounded. Its closure is contained in closure(H).
3. If q in partial A intersect G_D were in H, a sufficiently small connected ball in H intersect G_D meeting A would be contained in A, contradicting q being a boundary point. Hence q lies on partial H.
4. For these q, matching on G_H and its boundary trace give U_D(q)=0. Any other boundary q lies in closure(D) but not in open D and therefore lies on partial D with zero trace.
5. The absence of an open zero set provides x in A with nonzero U_D. Path connectedness of its nonzero component and the zero boundary of A force the entire component to stay in A.
6. That component is bounded since A subset bounded H. The already-proved period and current conclusions apply, and their loop lies in A.
7. If all bounded nonzero components have zero periods, the period lemma forbids their existence. Any same-data H not contained in D would produce such a component, a contradiction.
8. Two same-data family members with this property each contain the other, hence coincide. This conclusion does not exclude a smaller member without the property.

### 10. thm:physical-ambiguity-circulation

Status: checked; critical errors: 0; gaps: 0.

1. Conclusion 1 uses the physical preliminaries, cutoff, lift rigidity and period detection with exactly the target hypotheses.
2. Conclusion 2 is the full current lemma, including zero flux on every plane and at most countably many exceptional incident-direction slices.
3. Conclusion 3 uses component exclusion whenever H is not contained in D. Distinct sets cannot both contain one another, so at least one orientation has the claimed bounded component.
4. Conclusion 4 is supplied for every nonempty nested increment component, with the separate family maximality conclusion and correct quantifiers.
5. The theorem explicitly leaves open whether the physical plane-wave scattering condition forbids the necessary trapped circulating component. No implication toward its impossibility or global injectivity is asserted.

### 11. Reproducibility and verification boundary / hypothesis-use audit

Status: checked; critical errors: 0; gaps: 0.

1. The proof is exact analytic reasoning; it contains no computational, floating-point, finite-mode, numerical-certificate, or formal-proof premise.
2. Bounded obstacle geometry is used for a common far exterior and compact boundary coverage. Boundedness of Omega is used for compact supports, finite integrals and compactly supported slice flux.
3. One-sided C-infinity boundary is used for regular openness, classical zero traces, and compact exterior gradient bounds; it is not transferred to the nodal boundary.
4. Connected exterior is used for analytic continuation and the h and real-imaginary nontriviality arguments; in the nested case it identifies E with G_H.
5. k>0 and the fixed incident field are used for real-linear independence and the nonzero positive far-field current; |d|=1 fixes the incident-current limit and orthogonal slice coordinates.
6. Full complex far-field equality is used to annihilate the outgoing difference coefficients. Equality of intensities alone would not supply this implication.
7. No boundedness assumption on a phase lift, regularity assumption on partial Omega, analyticity of obstacle boundaries, or equality in hidden pockets is introduced.
8. No first unsupported implication occurs inside the scoped theorem. The single first open arrow toward the original uniqueness problem is physical admissibility -> absence of the required bounded circulating/reversing component.

## Reference audit

There is no external-paper theorem, lemma, or definition cited as a carrying premise. The local precursor is expressly a source of motivation; no mathematical claim depends on its contents or its verdict. The mandatory arXiv-first procedure for cited external-paper statements consequently has no applicable item in this proof.

The supplementary normalization check uses [NIST DLMF 10.47](https://dlmf.nist.gov/10.47) and [NIST DLMF 10.49.6–7](https://dlmf.nist.gov/10.49#E6). For nonnegative integer degree l, the spherical Hankel leading term is h_l^(1)(z)=(-i)^(l+1) exp(iz)/z+O(z^-2) on the positive real axis; substituting z=kr yields the proof's coefficient (-i)^(l+1)/k. This is a check of spherical, rather than cylindrical, normalization. The opposite Hankel function carries the incoming exponential. The argument projects the uniform far-field expansion one coefficient at a time, so it requires no interchange of an infinite spherical-harmonic series with an asymptotic limit.

Standard dependencies are classical smooth-boundary Dirichlet regularity for the stated Helmholtz scattering solution, outgoing asymptotics, harmonic analyticity, the analytic identity principle, elementary local phase arguments, spherical-harmonic completeness, and the integration and convergence theorems identified in the proof. Their hypotheses and uses are checked above. The proof gives its own continuation, cutoff, lift-rigidity, component-separation, and slice arguments.

## Independent review record

- `audit_cutoff_phase`: independently checked physical bounds, modulus cutoff, unbounded-lift test, and polygonal phase periods; no errors or gaps.
- `audit_geometry_flux`: independently checked current extension, every-plane flux, countable slice exceptions, crossing and pocket separation, nested increments, and maximality; no errors or gaps.
- Both reviews used the same supplied statement and proof, not an author verdict. Their results corroborate the main verifier's recorded derivations.

## Reproducibility and artifacts

1. Read `prompt.md` in full, then the ordered records in `audit_memory/statement_checks.jsonl` and `audit_memory/reference_checks.jsonl`.
2. Reconstruct the displayed cutoff identities using compactly supported tests, verify the two transition-layer estimates, and check all limiting steps with the explicit finite-energy and compact-support bounds.
3. Reconstruct the equal-far-field radial-coefficient argument and the two boundary-separation arguments without continuing through bounded common-exterior pockets.
4. Compare the complete conclusions and hypotheses with `statement.md`.
5. Validate `verification.json` against the existing verification schema and check the digest of each listed artifact using `CHECKSUMS.sha256`.

The evidence is an exact analytic proof audit. No numerical experiment, numerical certificate, source-code computation, or Lean build is a mathematical premise. The native output validator checks the JSON contract only. Empty `failed_checks.jsonl` records that no failed mathematical checks were detected. The live runtime `log.md` is not sealed because the runner may update it after this turn; the audit records are preserved in the sealed `audit_memory` snapshot.

All new files are confined to this isolated verification workspace. Canonical control files, original sources, branches, B-side workspaces, and Goal status were not changed.
