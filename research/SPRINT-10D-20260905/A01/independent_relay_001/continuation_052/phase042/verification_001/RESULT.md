# Independent verification result

Terminal verdict: **PROVED**

Run: `20260917T223502Z_c8d4fe324fc2`. This verdict concerns only the supplied theorem (A)–(C). The verifier JSON verdict is `correct`.

RH_MODE: `AUDIT_RH`. Model policy: configured `gpt-6-astra` / `ultra`, inherited by both mathematical audit helpers. The local configuration was checked without modification.

Allowed history: the current user-supplied Statement and Proof, including Appendix F; verification instructions, skills, local tool implementation/configuration, and primary literature for the named diagnostic references. No previous verdict, author history, control state, or another workspace was a mathematical premise.

## Theorem and hypotheses

The submitted result establishes the complete upward angular spectrum of the actual fixed-obstacle scattered field; separated active-source approximation of the entire regular nodal-sphere wave with the original coefficient-one incident plane; divergence of all such source norms; and divergence of the complete H^(1/2) old-wall trace for every fixed obstacle enclosing the source ball, including a positive L2(K) error infimum under any finite trace bound.

The hypotheses checked are the original k>0 and unit direction d, fixed coefficient-one p, outgoing fundamental-solution convention L Phi=-delta, fixed nonempty ball V compactly below z=-h, separated concentric target balls K compactly inside K_+, radius pi/k for K, and fixed smooth bounded original-admissible obstacles with connected exterior as used in the proof and Appendix F. Part C additionally requires closure(V) contained in D. The sign of d_3 is unrestricted.

## Dependencies and proof evidence

Every step was reviewed in textual order. Appendix F was reconstructed rather than accepted from an earlier audit. The following records give the concrete deductions; the dependency graph is in `DEPENDENCY_GRAPH.mmd`.

### 1. Statement and dependency/scope boundary

- The source and target closures are disjoint with positive separation.
- Connected complements of the balls V and K_+ support the later continuation steps.
- R=pi/k is used for the nodal sphere and mass integral; no assumption d_3>0 is introduced.
- LIT, Rathsfeld, Kusiak--Sylvester and NEXT_ACTION are not imported mathematical premises.

Critical errors: none. Gaps: none.

### 2. 1. Actual source sign and complete half-space spectrum: distributional extension and equation (1)

- **(Delta+k^2)(1_G U_D)=(partial_nu U_D) delta_boundaryD** — For a compactly supported test function, Green's formula over G has inner outward normal -nu. The zero trace kills U_D partial_n phi and leaves +phi partial_nu U_D.
- **s_D=-Phi*((partial_nu U_D) delta_boundaryD) in G** — The extended total field minus the entire p has that compact source and is outgoing outside a ball. The potential with a minus sign has the same distributional source because L Phi=-delta. Their difference is a whole-space homogeneous outgoing field, hence zero by the all-mode uniqueness proved in Appendix F.
- **Density smooth and integrable** — Fixed smooth-boundary elliptic regularity applies to the actual homogeneous Dirichlet solution, whose existence and regularity are checked in Appendix F; the boundary is compact.

Critical errors: none. Gaps: none.

### 3. 1. Transverse Fourier solution, limiting absorption and spectrum convergence

- **Phihat=i exp(i gamma |z|)/(2 gamma)** — The Fourier-transformed equation is (d_z^2+k^2-|xi|^2)Phihat=-delta(z). The outgoing or decaying homogeneous factors have jump 2i gamma; multiplying by i/(2 gamma) yields -1.
- **All evanescent modes are included** — For gamma=i alpha, the product exp(i gamma z)exp(-i gamma y_3)=exp(-alpha(z-y_3)) has z-y_3>z+h; every derivative introduces polynomial factors only.
- **Threshold is integrable, also after spatial differentiation** — In two transverse dimensions rho d rho /sqrt(|k^2-rho^2|) is locally integrable at rho=k; no spatial derivative increases the singularity.
- **Limit k+i eta has the claimed branch and is legitimate** — Away from rho=k ordinary dominated convergence applies. Near k, |((k+i eta)^2-rho^2)^(-1/2)| has annular integral bounded by C sqrt(epsilon), uniformly for eta sufficiently small. Compact source support and positive vertical separation give a common exponential high-frequency bound.
- **Signs, constants, and H_D agree with A** — Insert inverse transverse Fourier transform with factor (2pi)^(-2) into the minus single layer; z-y_3>0 factors into exp(i gamma z) exp(-i gamma y_3).

Critical errors: none. Gaps: none.

### 4. 1. Original incident plane and grazing case

- **No upward relabeling for d_3<0** — For |xi|=|k d'|<k, gamma=k|d_3|. The plane has vertical factor exp(ik d_3 z), which is the positive branch only for d_3>0; negative d_3 remains negative.
- **Grazing plane is separate** — When d_3=0 the Fourier support lies on |xi|=k, and its constant vertical factor is retained as a point-mass plane term rather than divided by gamma.

Critical errors: none. Gaps: none.

### 5. 2. Separated-source density: annihilator and continuation

- **A maps C_c^infinity(V) linearly into L2(K_+)** — The two compact regions have positive distance, so the kernel and all target derivatives are bounded there.
- **An annihilator g yields w=0 on V** — The L2 inner product integral (Af) conjugate(g) equals integral f(y) w(y) by Fubini and Phi(x-y)=Phi(y-x). Complex conjugation is already on g; no conjugation of the outgoing kernel is required. All complex-valued test functions f are available.
- **w=0 outside closure(K_+)** — w is a smooth homogeneous Helmholtz solution there, the complement of the closed ball is connected, and V is a nonempty open subset. Unique continuation applies.
- **w is H2_loc with Lw=-conjugate(g)1_(K_+)** — Local integrability of Phi and Young's inequality give L2_loc after compact cutoff; the remote part is smooth. Interior elliptic regularity applied to the L2 distributional source gives H2_loc. No normal-trace premise or false surface cancellation is used.
- **w has compact support** — Its vanishing on the entire exterior implies support in the fixed closed target ball.

Critical errors: none. Gaps: none.

### 6. 2. Distributional orthogonality (2) and closure of the source range

- **Every entire Helmholtz q is orthogonal to g** — Use a compact cutoff equal to one near closure(K_+). The formal transpose of Delta+k^2 is itself in the bilinear distribution pairing; all derivatives of the cutoff lie away from the support of w. Thus integral q conjugate(g)=-<Lw,q>=-<w,Lq>=0.
- **q belongs to closure(range A)** — The range is a complex linear subspace of L2(K_+), and the double-orthogonal-complement theorem applies. It is not necessary that the range be closed or that all source-free target solutions have an entire extension.

Critical errors: none. Gaps: none.

### 7. 2. Choice of q=v-p and the same sequence in every fixed C^m norm

- **v-p is entire and solves Helmholtz** — The displayed globally convergent power series removes the r=0 singularity of j_0; the radial Helmholtz equation for r>0 extends smoothly to c. p solves the same equation because |d|=1.
- **One can choose f_n with error <1/n on K_+** — This is the just-proved closure statement for q=v-p, with f_n in the specified original source class.
- **C^m(closure K) error <=C_m/n for each fixed m** — Every error is homogeneous on the fixed larger ball K_+. Nested-ball interior elliptic estimates, iterated to Sobolev order >m+3/2, and Sobolev embedding give the estimate. The sequence is chosen once in L2(K_+) and need not depend on m.

Critical errors: none. Gaps: none.

### 8. 2. Radiation, coefficient-one incident field, and limits J_n and M_n

- **Every scattered field is genuinely outgoing** — The kernel is outgoing and each source is compactly supported in the same bounded V. Uniform expansion of |x-y| gives e^(ikr)/r times (4pi)^(-1) integral exp(-ik xhat dot y) f_n(y)dy with the Sommerfeld derivative expansion.
- **The incident coefficient stays one** — The construction approximates q=v-p and always adds the original fixed p, without changing k or d.
- **J_n tends to zero** — v vanishes identically at r=pi/k; uniform convergence on closure K gives uniform convergence of the traces on its finite-area boundary.
- **M_n tends to 2pi^2/k^3** — L2 convergence gives convergence of the squared L2 norm. The exact radial integral is (4pi/k^2) integral_0^(pi/k) sin^2(kr)dr=(4pi/k^2)(pi/(2k)).

Critical errors: none. Gaps: none.

### 9. 3. Necessary divergence of every approximating sequence's source norms

- **A bounded subsequence has a weak L2(V) limit** — L2(V) is reflexive and all sources are zero-extended in the same fixed closed ball.
- **p+Phi*f=v on K** — For every x outside closure(V), Phi(x-.) lies in L2(V). Complex weak convergence tests against its conjugate, so the potentials converge pointwise; the prescribed C0 convergence on K identifies the limit.
- **The equality continues to all R3 minus closure(V)** — This complement is connected and the two fields are smooth homogeneous Helmholtz solutions on it.
- **Equality contradicts the incident amplitude** — The compactly supported L2 limit is in L1, so its potential is uniformly O(1/r). v is uniformly O(1/r) as well, whereas |p|=1. Thus no bounded subsequence exists.
- **The conclusion is norm divergence, not merely unboundedness** — A sequence of nonnegative norms fails to tend to infinity precisely when some finite bound is attained infinitely often, producing the forbidden bounded subsequence. The same argument rules out a single attained compact-source match on an open set.

Critical errors: none. Gaps: none.

### 10. 4. Nonzero boundary data and construction of E_D

- **A bounded collar lift exists for b in H^(1/2)(boundary D)** — The fixed smooth compact boundary has the standard H^(1/2)-to-H1 trace right inverse in finitely many smooth charts; a cutoff confines the lift away from the outer sphere.
- **Appendix F's inverse solves the remaining equation** — Write E_D b=ell_b+w, with w in the zero-inner-trace space. The extended form is bounded on H1 times that space, and a_k(w,psi)=-a_k(ell_b,psi) is a bounded functional with norm <=C||b||. Invertibility at the fixed real k supplies w and the H1 estimate.
- **The variational solution reconstructs a genuine outgoing field** — Testing interior functions yields homogeneous Helmholtz, and outer tests yield the full outgoing DtN condition. The all-mode extension of F matches the trace and normal derivative, giving a homogeneous solution across the outer sphere.
- **Uniqueness and bounded linearity hold** — The difference of two such fields has zero inner trace and lies in the kernel of the fixed a_k after truncation. That kernel is zero by F. No estimate uniform over D is used.

Critical errors: none. Gaps: none.

### 11. 4. Compactness and exact decomposition (4)

- **E_D restricted to K is compact H^(1/2)->L2(K)** — The fixed truncated exterior includes a neighborhood of closure K. The H1 bound and the compact Sobolev embedding on that fixed neighborhood give compactness.
- **U_f=U_D+E_D b_f on the entire exterior** — closure(V) is contained in D. Thus U_f-U_D is homogeneous on the whole connected exterior, is outgoing, and has trace b_f because U_D has zero trace. The previously proved exterior uniqueness applies.
- **All boundary values are used** — The boundary variable is the complete H^(1/2) trace, with no projection or moment truncation.

Critical errors: none. Gaps: none.

### 12. 4. Divergence of whole-wall norms and strict positive infimum

- **A bounded trace subsequence gives a limiting exterior field** — Weak compactness in H^(1/2) gives b_n weakly tending to b. Compactness and bounded linearity of E_D identify a strongly convergent L2(K) subsequence with limit E_D b.
- **v=U_D+E_D b on all G_D is impossible** — Equation (4) and L2 target convergence give equality almost everywhere on K, hence everywhere there by smoothness. Unique continuation on connected G_D gives global equality. U_D+E_D b is the fixed p plus an outgoing uniformly O(1/r) field; v is O(1/r), contradicting |p|=1.
- **||b_n|| tends to infinity** — The argument rules out every bounded subsequence, not only a bound on the full original sequence.
- **Every finite B has positive approximation infimum or empty feasible set** — If a nonempty feasible set had infimum zero, a sequence with L2(K) errors tending to zero and all traces bounded by B would trigger the same contradiction. Only L2 target convergence is needed in this step.

Critical errors: none. Gaps: none.

### 13. 5. Scope and the first open physical implication

- **B obstructs a source-uncontrolled geometry-only positive lower target-trace estimate** — Its J_n tends to zero while the local mass tends to an explicit positive finite value. The fixed geometry, fixed incident wave and fixed one-sided source support are retained.
- **It supplies no physical sound-soft approximating sequence for any one fixed D in C** — Such a sequence would have b_n=0, contradicting C. The assertion concerns the approximating sequence and eventual terms, not a prohibition on arbitrary finite initial terms.
- **The original physical conjecture remains unresolved** — No D-varying boundary control, smooth obstacle limit, same-data pair, attained active-source nodal wall, or actual normal-density estimate has been proved. These are scope exclusions rather than missing steps in A-C.

Critical errors: none. Gaps: none.

### 14. Appendix F: fixed-domain trace spaces, compactness and reference coercivity

- **The bounded trace and compact H1-to-L2 embedding apply** — X is a fixed bounded smooth domain. Finite chart flattening and extension reduce the claimed estimates to their usual Euclidean Fourier estimates. No parameter-varying geometry is involved.
- **X is connected** — D is enclosed with a positive obstacle-free collar. A path in the connected full exterior can have any excursion beyond the outer sphere replaced by a path in that connected collar.
- **a_0 is H1-coercive** — If normalized H1 functions had vanishing a_0 energy, their gradients and outer traces would vanish. L2 compactness gives a constant limit on connected X; continuity of the trace makes that constant zero. Together with vanishing gradients this contradicts normalization.
- **The upper form bound holds** — The weights (l+1)/R define the H^(1/2) outer trace energy up to fixed constants, bounded by the trace theorem.

Critical errors: none. Gaps: none.

### 15. Appendix F: explicit h_l and B_l formulas

- **The finite outgoing Hankel formula is correct** — Substitution of exp(iz) times an inverse-power polynomial into the displayed radial ODE yields the coefficients shown. Checks l=0,1,2 give respectively -i exp(iz)/z, -exp(iz)(1/z+i/z^2), and exp(iz)(i/z-3/z^2-3i/z^3).
- **Reindexing gives the displayed B_l** — Putting j=l-m relative to the final coefficient -i(2l-1)!! gives the exact multiplier (-iz)^m/m! times the stated product.
- **B_l=e^(-iz)+O_M(1/l)** — For m<=l each factor equals 1-h/(2l-h). The sum of its deficits is at most m(m-1)/(2l), and the product lies in [0,1]. For m>l the missing exponential coefficient has deficit one, bounded by m^2/l for l>=1. Sum the absolutely convergent m^2 M^m/m! bound.
- **Differentiated estimates and logarithmic derivative follow** — The estimate is uniform on the larger complex disk. Cauchy's estimates control each fixed derivative on the smaller disk. Since e^(-iz) has a positive minimum modulus on a compact disk, B_l is bounded away from zero for all sufficiently large l.

Critical errors: none. Gaps: none.

### 16. Appendix F: nonzero denominators and analytic full DtN

- **h_l has no positive-real zero** — With h_l=j_l+i y_l, the real Wronskian j_l y_l'-j_l' y_l=1/z^2 precludes simultaneous real zeros. Its normalization is correct already at l=0 and is preserved by the radial recurrence.
- **One complex neighborhood works for all modes** — Finitely many low-mode nonzeros persist near the fixed positive k; the uniform B_l lower bound treats every higher mode.
- **T_lambda,l=-(l+1)/R+lambda(i+B_l'/B_l)** — This is the logarithmic derivative of -i(2l-1)!! (lambda R)^(-l-1)exp(i lambda R)B_l(lambda R), multiplied by lambda.
- **The DtN is analytic H^(1/2)->H^(-1/2) and the correction is compact** — The principal diagonal has order l. The correction is uniformly O(1/l) on a common complex neighborhood; dividing by the Sobolev weight l+1 gives O(l^-2) operator tails. Uniform limits of finite-mode analytic operators yield operator-norm analyticity and compactness of the correction.

Critical errors: none. Gaps: none.

### 17. Appendix F: Fredholm construction and real-frequency uniqueness

- **a_lambda is a compact perturbation of a_0** — The volume perturbation factors through compact H1-to-L2 embedding, and the outer boundary perturbation factors through the bounded trace and compact DtN correction.
- **The associated operator has index zero** — After Riesz identification by a_0 it is I plus compact; finite-rank approximation gives index zero, while the stated compactness argument gives finite kernel and closed range.
- **The real-frequency kernel is zero** — The imaginary part of a_k(u,u)=0 gives sum_lm Im(T_k,l)|gamma u_lm|^2=0. The Wronskian gives Im(T_k,l)=1/(k R^2 |h_l(kR)|^2)>0, so every trace coefficient vanishes.
- **Zero outer trace implies zero field** — The full outgoing extension has zero coefficients outside the sphere, and its matching normal trace glues to the interior solution. Unique continuation annihilates the solution on connected X and on the full exterior.
- **The supplied unique-continuation justification is valid** — For (Delta+k^2)u=0, exp(kt)u(x) is harmonic in four real variables, since its t derivative contributes +k^2u. Local harmonic analyticity therefore gives real analyticity of u and continuation on connected open sets.
- **The local inverse is analytic** — Invertibility at k follows from zero kernel and index zero. For lambda sufficiently close to k the perturbation of the inverse has norm <1, so the usual Neumann series applies.

Critical errors: none. Gaps: none.

### 18. Appendix F: actual total solution, regularity and parameter dependence

- **The displayed variational forcing gives the physical solution** — For total U, the exact scattered boundary relation is partial_r(U-p)=T_lambda(U-p), hence partial_r U-T_lambda U=partial_r p-T_lambda p. The inner trace in V is exactly zero.
- **Local smoothness up to the fixed inner boundary holds** — The homogeneous Dirichlet condition permits tangential difference quotients in fixed smooth charts; uniform ellipticity determines normal second derivatives. Iteration yields every fixed Sobolev order on smaller patches.
- **Parameter derivatives have the asserted regularity** — The H1-valued analytic solution and the fixed local elliptic estimates can be combined with Cauchy's integral formula or parameter-difference equations. No global uniform resolvent estimate or changing boundary chart is being assumed.

Critical errors: none. Gaps: none.

### 19. Appendix F: convergence of genuine outgoing series, far field and Rellich

- **H^(1/2) outer traces reconstruct actual H1 outgoing fields** — On a compact radial collar the B_l estimates give |h_l(lambda r)/h_l(lambda R)|<=C(R/r)^(l+1) and a radial derivative bound with an additional factor l+1. Integrating in r produces the l+1 weight of the H^(1/2) trace norm. The trace and weak normal derivative match the prescribed DtN.
- **The series converges with angular derivatives away from the sphere** — For every rho>R the finite inverse-power formula and the denominator lower bound imply sup_(r>=rho)|r exp(-i lambda r)h_l(lambda r)/h_l(lambda R)|<=C_rho(R/rho)^l. Polynomial factors from spherical-harmonic derivatives preserve summability.
- **The far-field series and its derivatives are legitimate** — The leading j=0 radial term has coefficient (-i)^(l+1)/(lambda h_l(lambda R)). The reciprocal denominator decays factorially, uniformly near fixed k. The finite-polynomial remainder is uniformly summable away from the outer sphere, or equivalently can be expanded by Green representation on a larger smooth sphere.
- **The full far field is analytic and zero far field implies zero field** — Uniform mode bounds on a common complex neighborhood give analyticity into each fixed C^m angular space. Each harmonic far-field coefficient is a nonzero multiple of its outgoing expansion coefficient; hence a zero full far field kills every mode and continuation gives zero throughout the connected domain.

Critical errors: none. Gaps: none.

## External references

The named papers are diagnostic context, not black-box premises. Their exact supplied contextual phrases were queried in arXiv theorem search first. The returned results were unrelated and were rejected as matches. Web fallback identified primary sources and allowed the relevant definitions and domains to be checked. No lack of a search match was treated as a false theorem.

- **Dependency/scope boundary: Rathsfeld**: Proposition 8.1 concerns k>0 Helmholtz solutions on the whole upper half-space, continuous on its closure and C2 inside, with prescribed bounded continuous Dirichlet data on all of R2 and the paper's full HSRC. Definition 1.1 includes uniform local H1 control, a second-vertical-derivative representation, and a weak growth restriction. This is not a compact internal-sphere Dirichlet uniqueness theorem. The submitted proof expressly refrains from that substitution and obtains A directly from the full fundamental-solution transform. [Andreas Rathsfeld, On a half-space radiation condition, WIAS Preprint 2669, revision 10 June 2022](https://www.wias-berlin.de/preprint/2669/wias_preprints_2669_20220610.pdf).
- **Dependency/scope boundary: Kusiak--Sylvester**: For a fixed-frequency far field alpha, Definition 2 forms the intersection of convex hulls of the supports of all sources producing alpha. The far-field equivalence class, convex hull operation, and intersection over sources are essential to that definition. This object is not defined to be the actual obstacle or even the support of a particular source. The submitted argument neither identifies them nor transfers a theorem about incident Herglotz waves to volume-source density. [Steven Kusiak and John Sylvester, The Scattering Support](https://sites.math.washington.edu/~sylvest/papers/cscattsupp.pdf).
- **Appendix F and standard functional analysis**: Appendix F was checked in textual order. Its alternative Wronskian route makes the optional cross-reference to an unreproduced section-5 amplitude identity unnecessary. No unverified external-paper statement carries A-C. No additional boundary uniqueness or Runge theorem has been assumed.

## Independent audit cross-checks

A separate helper reconstructed Appendix F, including outgoing-series convergence. Another reconstructed Sections 2–5. Both reported no critical errors or gaps. The root reviewer independently checked and persisted the deductions above; agreement between reviewers does not substitute for proof.

## Scope limitations and first open arrow

No unsupported line was found within the submitted theorem (A)–(C). This verification is an expert mathematical audit, not a proof-assistant certificate or a numerical certificate. There is no claim of a uniform constant over varying obstacles, an attained active-source nodal wall, a physical counterpair, or original full uniqueness.

The single first open arrow beyond the accepted scope is: **actual physical source-wall compatibility -> the proposed physical half-space no-wall conclusion**. The submitted argument does not supply this implication.

The statement that approximants cannot be physical is read at the sequence level: no such approximating sequence can consist of fields of one fixed D, and eventually its boundary traces are nonzero. Divergence does not forbid an arbitrary finite initial prefix. The optional Appendix F cross-reference to a section-5 amplitude identity is unnecessary because its alternative Wronskian proof is present.

## Reproducibility and completion

1. Read the unchanged `prompt.md` for the submitted statement and proof.
2. Read the 19 sequential records in `../../memory/20260917T223502Z_c8d4fe324fc2/statement_checks.jsonl`, the three reference records, and the remaining run memory channels.
3. Reconstruct the source-sign and Fourier jump calculation; the distributional annihilator calculation; the exact radial mass integral; and the two bounded-subsequence contradictions. No floating-point or cutoff experiment is used.
4. Audit Appendix F's explicit mode formulas, high-mode bounds, Fredholm argument and outgoing reconstruction as recorded above.
5. Validate `verification.json` with the existing `validate_verification_output` tool. It was written using `write_verification_output` only after strict aggregation.
6. Verify `CHECKSUMS.sha256` against the listed files. The live outer process log is intentionally excluded because it can continue growing after this packet is sealed.

All requested run artifacts are inside the current isolated verification workspace. No canonical control file, branch, original proof, runtime, Device B workspace, or Goal status was changed.

