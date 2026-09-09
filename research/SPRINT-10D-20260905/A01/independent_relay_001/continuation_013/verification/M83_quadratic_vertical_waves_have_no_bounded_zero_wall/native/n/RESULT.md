# Fresh M83 verification

Run: `20260909T120652Z_46f5a9be1db2`. RH_MODE: `AUDIT_RH`.

Terminal verdict: **PROVED**, scoped to the exact frozen M83 T1 and T2. Native verification verdict: `correct`. This is an isolated verifier result; no canonical claim promotion or root acceptance was performed.

## Theorem statement and hypotheses

# M83 candidate: quadratic directional waves have no bounded zero wall

Candidate identifier: `M83_quadratic_vertical_waves_have_no_bounded_zero_wall`.
Status: author candidate, independently checked in this child task but not yet
submitted to or accepted by a fresh verifier.

Fix a real number k > 0 and a unit vector e in S². Directional derivatives use
physical orthonormal coordinates: write x = s + Y e with s in e-perpendicular,
so partial_e = partial_Y. By an entire Helmholtz field here we mean a
real-analytic complex-valued field on all of R³ satisfying

    (Delta + k²) W = 0.

In particular, the statements apply to fields holomorphic on all of C³ with
this equation, including the distributional spherical waves below.

## T1. Whole-boundary exclusion

If W is nonzero and partial_e³ W = 0, there is no nonempty bounded open set
Omega in R³ such that W(x) = 0 for every x in boundary(Omega).

No connectedness or boundary regularity of Omega is assumed. W need not be
real-valued. No saddle trace, hemisphere support, spectral multiplicity,
nondegeneracy of the zero set, or regularity of nodal-domain boundaries is
assumed.

## T2. Exact distributional formulation

Use the complex-linear distribution convention and define, for any
g in D'(S²),

    W_g(x) = <g(omega), exp(i k x dot omega)>.

The map g -> W_g is injective, gives an entire holomorphic Helmholtz field,
and satisfies the exact equivalence

    partial_e³ W_g = 0   iff   (omega dot e)³ g = 0 in D'(S²).

Consequently, every nonzero g satisfying this multiplication identity has
the whole-boundary exclusion in T1. The distribution g may have arbitrary
finite distributional order in directions tangent to the equatorial circle.
The hypothesis is the displayed multiplication identity, not merely set
support on {omega dot e = 0}; distributions of higher transverse order are
not included on the strength of their support alone.

The proof is analytic. No finite numerical experiment is offered as evidence
for its infinite-dimensional claims. The original fixed-k, fixed-incidence,
full-class sound-soft inverse-scattering question and the extension from a
physical exterior field to an entire field remain unresolved here.


## Verification result

PROVED within the exact M83 scope: T1, T2 and the distinction from mere equatorial support. All eight proof sections were checked sequentially, and all supplied accompanying files were read. No critical errors or gaps were found. The real-phase reduction and real-analytic identity principle yield a positive point, and the global positive nodal component is trapped inside the bounded open set using its entire pointwise zero boundary. Maximal positive vertical intervals force v=-u_YY>0, with v satisfying Helmholtz and independent of Y. Compact interior truncations establish u in H_0^1(N); their squared regularized quotients converge in H^1 and justify both weak tests without boundary regularity. The square identity has the stated signs. Dominated convergence on its right and Fatou on its nonnegative left force u=cv, contradicting u_YY=-v<0. For arbitrary distributions on the compact sphere, the per-distribution finite-order estimate justifies entireness and differentiation with factor (ik)^3. The Gaussian argument validly proves Fourier injectivity: both integral interchanges, convergence in the required derivative seminorms, and compact smooth extensions from the sphere are justified. Both directions of the annihilator equivalence follow. The local example gives t^3h=-6a delta(t), so equatorial support alone is insufficient; arbitrary finite tangential order is allowed. No external-paper theorem is cited. The actual read-only freeze check passed all five manifest rows, solely as byte-integrity evidence. Prior verdicts and provenance were not mathematical premises. This audit provides no result for higher directional degrees, general exterior fields, or the original full-class inverse-scattering problem, which remains unresolved.

Critical errors: none. Gaps: none. First unproved or false line within the candidate: none identified.

## Dependencies, proof checks and scope checks in textual order

### Statement / hypotheses and verification boundary

1. The proof is usable complete mathematical markdown in eight sections. T1 assumes a nonzero complex real-analytic global field, real k>0, a physical unit e, Helmholtz and third-directional-derivative identities; the contradiction assumes a nonempty bounded open set with pointwise vanishing on its whole topological boundary.

2. T2 assumes an arbitrary intrinsic complex-linear distribution on compact S², not a finite measure or a specified uniform order bound; its additional hypothesis is the exact multiplier annihilator.

3. The local attack, author provenance, previous candidates, and claimed freeze exit are supplied evidence to inspect, not mathematical premises. The original exterior inverse-scattering target is outside the theorem's conclusion.

### Section 1. A bounded global positive nodal component

1. Global real analyticity on connected R³ gives the identity principle for the real and imaginary parts. If W vanished throughout the nonempty open Omega it would vanish globally, so an x0 in Omega with W(x0) nonzero exists.

2. Choosing theta=arg W(x0) gives u(x0)=|W(x0)|>0. Since k is real and the operators have real constant coefficients, the constant-phase real part preserves Helmholtz and partial_Y³u=0 as well as boundary vanishing.

3. A component N of the open positivity set is open and polygonally path connected: sufficiently small balls inside the open set are path connected, so each path component is relatively open and its complement is relatively open.

4. Any path from x0 to outside Omega has an exit point on boundary(Omega). Positivity along a path in N precludes such an exit, proving N is contained in Omega. Nonemptiness, connectedness and boundedness follow.

5. At every boundary point of N, continuity gives u>=0. If u>0, a positive ball meeting N joins the same positivity component and contains that point, contradicting its being a boundary point of the open N. Hence u=0 on all boundary(N).

6. closure(N) is compact in R³ and u is smooth on all R³, so each derivative used in the proof is bounded there. No regularity, trace or connectedness condition on Omega has been added.

### Section 2. Bounded positive vertical intervals force a positive derivative

1. Integrating partial_Y³u=0 along every complete physical Y-line gives u(s,Y)=A(s)Y²+B(s)Y+C(s), with analytic coefficients A=u_YY(s,0)/2, B=u_Y(s,0), C=u(s,0).

2. For any (s,Y0) in N, the whole maximal component I of the one-dimensional positivity set through Y0 is joined to it by positive vertical segments and therefore lies in the same global N.

3. Boundedness of N forces both endpoints of I to be finite. Openness and positivity give distinct endpoints; continuity and maximality force zero values at both.

4. A polynomial of degree <=1 cannot have these two roots and positive interior values. A degree-two polynomial with these roots has sign opposite its leading coefficient between them, so A(s)<0.

5. This works for every s in the projection of N, without any projection or fiber regularity. Thus v=-u_YY=-2A(s)>0 on N.

6. Constant-coefficient differentiation preserves Helmholtz, and v_Y=0 follows from u_YYY=0. Continuity gives v>=0 on closure(N).

### Section 3. A boundary-free H_0^1 argument

1. Bounded N has finite Lebesgue measure, and bounded u and its gradient give u|N in H¹(N).

2. K_delta is a closed subset of compact closure(N). It has no boundary(N) points because delta>0 while u=0 there, so K_delta is compactly contained in N (or empty). The relative support of u_delta lies in it.

3. The positive-part Sobolev chain rule gives grad(u_delta)=1_{u>delta}grad u a.e.; on a level set the smooth function's gradient vanishes a.e., so the threshold causes no extra derivative term.

4. A compactly supported H¹ function in an arbitrary open N extends by zero as an H¹ function: localize inside N by a smooth cutoff equal to one near its support. Mollifying with support radii smaller than the distance to N's complement gives C_c^infty(N) convergence in H¹. This justifies u_delta in H_0¹(N) with the definition in the proof.

5. The value difference is at most delta. Since u>0 at every point of N, the gradient difference -1_{0<u<=delta}grad u tends to zero pointwise a.e. and is square-integrably dominated. Finite measure and dominated convergence give H¹ convergence.

6. H_0¹(N) is closed, hence contains u. The classical Helmholtz equation tested against compact interior smooth functions has sign int grad u·grad phi=k² int u phi. Both functionals are continuous in H¹, allowing the test phi=u and proving (3.1).

### Section 4. Legitimacy of the regularized quotient test

1. For fixed epsilon>0, v>0 on N implies |b_epsilon|<=1/epsilon and |grad b_epsilon|<=||grad v||_infinity/epsilon². Thus b_epsilon is a bounded H¹ multiplier; no epsilon-independent bound or boundary ratio is required.

2. u_delta is bounded in value by bounded u; its square belongs to H¹ with gradient 2u_delta grad u_delta. Its quotient by v+epsilon has support contained in K_delta and hence lies in H_0¹ by the already established compact-interior approximation.

3. The L² convergence of the squares follows from |u_delta²-u²|<=2||u||_infinity|u_delta-u|. The gradient difference splits exactly as stated: the first term is bounded in L² by 2delta||grad u_delta||_2, and the second by 2||u||_infinity||grad u_delta-grad u||_2.

4. Multiplication by b_epsilon preserves this H¹ convergence for each fixed epsilon. Closedness of H_0¹ yields the actual phi_epsilon=u²/(v+epsilon) in H_0¹.

5. Inside N the quotient is smooth and its gradient is exactly (4.2), with the negative derivative of the reciprocal and squared denominator.

### Section 5. The exact Picone-type identity and its limit

1. v and grad v are bounded on bounded N, so v belongs to H¹(N). Its classical Helmholtz equation yields the weak equation on C_c^infty(N), and both sides are H¹-continuous, giving it on all H_0¹(N).

2. Testing with phi_epsilon is therefore justified. Subtracting its left-hand side from int|grad u|² produces |grad u|²-2u grad u·grad v/(v+epsilon)+u²|grad v|²/(v+epsilon)², exactly the displayed square.

3. The corresponding right-hand side is k² int[u²-vu²/(v+epsilon)]=k² int epsilon u²/(v+epsilon). All terms are finite for each fixed epsilon, and signs and coefficients in (5.1) match.

4. At every point of N, v>0 gives epsilon/(v+epsilon)->0 and bounds the ratio by one. Since k²u² is integrable, dominated convergence makes the right-hand side tend to zero.

5. The square on the left is nonnegative and converges pointwise to |grad u-(u/v)grad v|². Fatou along epsilon=1/n gives a nonnegative integral bounded above by zero; uniform integrability of the squares is not assumed.

6. The limiting integrand is continuous on open N, so integral zero implies pointwise zero: any positive value would give a ball of positive measure with positive integrand.

7. grad(u/v)=(grad u-(u/v)grad v)/v vanishes. Smoothness, positivity of v and connectedness of N give u/v=c throughout N, with c>0 since u and v are positive.

### Section 6. Contradiction and conclusion of T1

1. The equality u=cv holds on open N, so two derivatives in the physical Y direction are valid locally at every point of N, regardless of whether a complete vertical line stays in N.

2. Since v_Y=0, it implies u_YY=cv_YY=0. But v=-u_YY>0 on N, a contradiction. This proves the stated T1 for globally real-analytic complex fields.

3. No first-eigenvalue, simplicity, Hopf, boundary normal derivative, smooth-boundary Green identity, trace assertion, or Sard approximation enters any dependency. Only compact-interior H_0¹ tests and volume integrals were used.

### Section 7. Entire spherical distributions and injectivity

1. A distribution on compact S² is continuous on C^infty(S²); a finite chart cover and continuity bound its action by finitely many derivative seminorms, hence by derivatives through some finite order m depending on g. There is no uniform bound across all distributions.

2. The exponential's power series, each fixed complex-coordinate derivative, and all required omega derivatives converge uniformly for z in any compact subset of C³ and omega in compact chart patches. Pairing these series with g preserves local uniform convergence, proving entire holomorphic dependence.

3. Complex-linear pairing permits differentiation with no conjugation. Each physical directional derivative contributes ik(omega·e); each second coordinate derivative contributes -k²omega_j². Summing and using |omega|²=1 proves Helmholtz and (7.1) with the exact factor (ik)³.

4. The pushforward T is a continuous distribution on R³ because restriction to S² bounds intrinsic derivative seminorms by ambient ones near S². It has compact support contained in S², so action on arbitrary smooth functions is well-defined with a cutoff equal to one near its support.

5. With the negative sign in the Fourier kernel, Fourier(T)(xi)=W_g(-xi/k). Since k>0, xi ranges over all real frequencies when x does. Zero W_g on real R³ thus gives zero Fourier(T) pointwise.

6. The Gaussian Fourier representation has the correct constants: the inverse transform of exp(-t|xi|²) is (4pi t)^(-3/2)exp(-|x|²/(4t)).

7. For the first interchange, insert a fixed compact cutoff in the distribution variable y near support(T). Its derivatives through order m applied to exp(i xi·(x-y)) are bounded by C_m(1+|xi|)^m. This is integrable against exp(-t|xi|²) for each fixed t>0, so T can pass through the integral in its finite-order seminorm topology. This yields T*rho_t=0 as stated.

8. For the test-function identity, phi has compact support in x and the cut-off Gaussian kernel is smooth in y with all required derivatives uniformly integrable for those x. Thus the x integral passes through T. Evenness rho_t(x-y)=rho_t(y-x) identifies the inner integral with rho_t*phi; complex-linearity introduces no conjugates.

9. For every multiindex alpha, D^alpha(rho_t*phi)=rho_t*D^alpha phi. The smooth compactly supported derivative D^alpha phi is bounded and uniformly continuous on R³. Splitting Gaussian mass into a small ball and its complement gives uniform convergence to D^alpha phi as t->0. This holds in particular for the finitely many seminorms near support(T) needed by T (indeed, for every fixed derivative order).

10. The finite-order estimate therefore gives <T,phi>=lim_t <T,rho_t*phi>=0 for each compactly supported smooth phi, so T=0.

11. Every psi in C^infty(S²) extends as a compactly supported smooth function chi(|x|)psi(x/|x|), with chi supported strictly inside an annulus away from zero and equal to one near radius one. This proves T=0 implies g=0 and completes injectivity without a density or measure assumption.

12. If t³g=0 then (7.1) gives partial_e³W_g=0. Conversely this derivative's vanishing and (ik)³!=0 imply W_(t³g)=0, so injectivity gives t³g=0. A nonzero g gives a nonzero real-restricted entire Helmholtz field; T1 applies under this exact annihilator.

### Section 8. Why set support is not the multiplication hypothesis

1. The smooth function t=omega·e has nonzero intrinsic gradient at the equator (there it equals e), so it is a valid local transverse coordinate alongside theta.

2. Compact tangential support and a chart cutoff equal to one near supp(a)×{0} define a global intrinsic distribution h via the given local action. All transverse derivatives of the cutoff at the support vanish, so the extension does not change the asserted local action or multiplication calculation.

3. Multiplication is action on t³psi. Leibniz's rule at t=0 gives partial_t³(t³psi)=6psi(theta,0); the distribution's initial minus sign yields <t³h,psi>=-6 int a(theta)psi(theta,0)dtheta. A nonzero a admits a test with nonzero pairing, so equatorial support does not suffice.

4. If t³g=0, for any test supported off the equator, division by t³ is smooth on its compact support. Pairing with that divided test shows g vanishes there, proving support(g) is contained in the equator.

5. No restriction on tangential distributional order was introduced. Finite order is an automatic per-distribution property on compact S²; the proof does not replace D'(S²) by measures, point atoms or a uniformly bounded-order subclass.

### Complete accompanying files, scope and hypothesis audit

1. Read the five-row CHECKSUMS.sha256 and actual freeze_packet.py in full. BASE is the checker's own directory; the recursive inventory excludes the manifest, includes the checker, rejects symlinks, compares the full file-name set and each SHA-256, and rejects duplicate/self-referential or escaping manifest entries. --freeze opens the manifest with xb; --check only reads. On the actual supplied inventory, the read-only installed-interpreter run exited zero and matched all five rows.

2. Read LIMITS_AND_PROVENANCE.md in full. Its attribution is treated as supplied provenance, not as an independently authenticated history or accepted verdict. Its mathematical scope limits agree with the actual proof; no M74/M81/M82 or unpublished precheck result is a dependency.

3. Read RESUME.md in full. Its five-row inventory excludes only the manifest in the author's frozen directory. The separately supplied m83_attack.md is not a missing sixth manifest row. The source was preserved and no verifier outputs were added there.

4. Read all sections and all attack/scope bullets of the complete supplied m83_attack.md. Its real-phase, global-component, vertical-fiber, compact-truncation, quotient-test, limiting and contradiction arguments are consistent with the independently checked T1 proof. Its cutoff localization is legitimate because K_delta is compactly contained in N. It expressly leaves angular-spectrum injectivity to a later audit; this verification checked that proof directly in Section 7.

5. Historical claims about who ran or did not run previous tools, previously available high-order constructions, and pending acceptance are contextual provenance; they are not used to prove any supplied T1/T2 assertion or independently certified by this mathematical audit.

6. The global real-analytic hypothesis provides the identity principle and smooth bounded derivatives on compact sets. Boundedness provides trapped finite fibers, compact closure and finite volume. The full pointwise topological-boundary condition traps N and allows compact superlevels. Physical unit coordinates make partial_e=partial_Y. Real k preserves the real-phase PDE, and k>0 supplies the nonzero Fourier scaling in T2. The exact third derivative gives quadratic fibers and Y-independent v. Complex values are handled by a single constant phase.

7. No theorem conclusion was silently widened or target replaced. The accepted scope excludes general higher directional degrees, arbitrary equator-supported distributions, saddle-trace classification, strict-cap LG, and the original full-class fixed-incidence inverse-scattering question. No physical-exterior-to-entire or directional-polynomial extension was proved.

## External references

No theorem, lemma or definition from an external paper is cited. 'Picone-type' names the directly derived algebraic identity, not an imported theorem. The Sobolev approximation, identity principle and Gaussian injectivity steps are justified in the supplied proof and checked directly. There is no external reference query to instantiate. No arXiv or web retrieval was performed.

## Evidence and scope limitations

The actual named frozen source was read without modification. All five file hashes and the complete inventory passed the supplied checker with the installed interpreter. The tool's raw output and exact command are retained in logs. The supplied historical execution identifier is not treated as independently authenticated evidence; this audit records its own execution. The separate supplied m83_attack.md was read in full and is not part of the author's five-row manifest.

An additional gpt-6-astra / ultra helper independently checked T2 and Sections 7-8 and reported no error or gap. Its conclusion was supplemental: the main verifier independently reconstructed all eight sections, and no consensus or previous verdict served as a mathematical premise. No third-party theorem was imported, numerical calculation made, formal solver run, or Lean proof claimed.

The original full-class fixed-k, fixed-incidence sound-soft inverse-scattering problem remains unresolved. The first open arrow outside this candidate is the passage from a physical exterior total field to a global entire field satisfying the required third directional derivative identity. This audit does not supply that arrow, classify saddle traces, handle all polynomial degrees, exclude all equatorial distributions, or solve strict-cap LG.

## Reproducibility

Read the exact STATEMENT.md and all eight sections of PROOF.md in the unchanged source directory ../c013_quadratic_vertical_exploration relative to the verification workspace. The source hashes are recorded in logs/freeze_check.stdout.json. Reconstruct the deductions in the ten ordered statement-check records and inspect the single external-reference inventory record. These are analytic verification records, not a numerical proof program.

For byte integrity, from the verification workspace run:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -B '../c013_quadratic_vertical_exploration/freeze_packet.py' --check
```

Run the original checker at that source path: the copy in logs is a source archive and has a different directory base. Do not rerun --freeze on the source. The artifact assembler only formats and checks existing verifier records; it performs no mathematical calculation and uses exclusive creation for its report outputs. CHECKSUMS.sha256 covers the stable regular files in this output directory, excluding itself and the runtime-managed live log.md. The initial packaging attempts and manifest are preserved under logs; two corrected assembler errors and the live-log read limitation did not affect the mathematical verdict.
