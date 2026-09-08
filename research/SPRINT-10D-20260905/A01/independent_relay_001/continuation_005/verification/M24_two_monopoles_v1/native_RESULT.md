# Independent verification result

Terminal verdict: **PROVED** (scoped proof audit). Native verifier verdict: `correct`.

Run: `20260908T165126Z_eb374a6767fb`. `RH_MODE = AUDIT_RH`.

## Theorem statement and hypotheses

For every k>0, real unit vector d, distinct real points a1,a2 in R^3, and nonzero complex c1,c2, the field

`U(x) = exp(ik d dot x) + c1 exp(ik|x-a1|)/|x-a1| + c2 exp(ik|x-a2|)/|x-a2|`

has no nonempty embedded C1 two-dimensional zero surface patch disjoint from the centers. The incident coefficient is one. There is no restriction on the center-axis orientation or the two nonzero complex amplitudes.

Consequently this exact ansatz cannot give zero Dirichlet data on the whole boundary of any bounded nonempty open C-infinity obstacle containing both centers with connected exterior. The obstacle and boundary may be disconnected. The complete frozen user input, including the proof and certificate, is preserved in `prompt.md`.

## Dependencies and evidence

The dependency boundary consists of the two supplied auxiliary lemmas, the four cited external statements below, standard Baire/analytic-continuation/inverse-function facts, and exact algebra. The auxiliary lemmas were reconstructed independently. Neither prior verdicts nor historical packets were used as premises.

The real Nash graph criterion is used only after a nontrivial semialgebraic analytic constraint is obtained. In each phase identity the required algebraic germs and nonzero denominators were checked.

## Sequential proof verification

### 1. Section 1: complete scoped statement and input hypotheses

- The proof input is usable mathematical markdown, with a complete inline exact-arithmetic certificate.
- k>0, real unit direction d, distinct real centers, and c1*c2 != 0 are fixed. The incident coefficient is exactly one, giving |p|=1.
- Only embedded C1 two-dimensional patches away from the centers and their smooth whole-boundary corollary are claimed. Prior one-center results, arbitrary many-center claims, and historical M1 remarks are not dependencies of this target.

Finding: no critical error or gap.

### 2. Section 2: Nash definition and Lemma 2.1

- The zero locus of a real analytic semialgebraic A is semialgebraic. A three-dimensional embedded stratum is open in R3; identity continuation on connected X would force A identically zero, contradicting the hypothesis.
- Each second-countable embedded analytic stratum is sigma compact. Compact subsets remain compact and closed in R3. Intersecting these sets with a compact C1 coordinate disk produces a countable closed cover of that disk.
- Baire yields nonempty relative interior in the disk. Such an open portion meets the disk interior, since the circle boundary has empty relative interior.
- Curves in the contained C1 subpatch have tangent vectors in the containing stratum, excluding strata of dimension below two. In equal dimension the inclusion has invertible derivative and is locally open by the manifold inverse function theorem.
- Choose a sufficiently small ambient ball inside a tangent-plane projection chart. The stratum portion is semialgebraic; the projection image and inverse graph are semialgebraic. Restrict to a coordinate ball. The analytic-semialgebraic graph criterion makes every coordinate Nash.
- The final chart can be shrunk into the open portion of the original surface. No initial analytic or semialgebraic regularity of that C1 surface is assumed.

Finding: no critical error or gap.

### 3. Lemma 2.2: algebraic exponential

- If H is a nonconstant holomorphic algebraic germ in several variables, choose a generic complex line so that its first nonzero homogeneous derivative restricts nontrivially and the polynomial identities for H and G do not vanish identically on the line.
- The one-variable algebraic germs generate a finite extension of C(t). Its projective normalization is a compact Riemann surface on which both germs become meromorphic.
- G=e^H makes G nonzero locally; differentiating gives dG/G=dH, which extends as an identity of meromorphic differentials on the connected normalization.
- Nonconstant meromorphic H on a compact surface has a pole of order m>=1. At that pole dH has order m+1>=2, whereas dG/G has at most a simple pole. Contradiction.
- Real analytic algebraic germs complexify with their polynomial identities. The real-open exponential identity complexifies by uniqueness. With H=ik h and k!=0, h is constant locally and hence throughout the connected coordinate ball.

Finding: no critical error or gap.

### 4. Section 3: necessary real rank condition (3.2)

- On any C1 zero patch, each real component of U has zero differential on its two-dimensional tangent plane.
- In ambient dimension three, the two real differentials thus span a space of dimension at most one. This is invariant under invertible real local coordinates.
- This is only a necessary condition and is always combined below with U=0 and |p|=1.

Finding: no critical error or gap.

### 5. Section 4: nonparallel exceptional plane and distance coordinates, (4.1)-(4.3)

- Nonparallel d and a2-a1 span a genuine affine plane Q through the centers. A two-dimensional C1 patch contained in Q is open in Q by the equal-dimension inverse function theorem.
- Q minus two points is connected. Real analytic continuation of both components of U would propagate zero from that plane patch to the whole punctured plane. Along a ray, the scattered terms are O(1/|x|) and the incident term has modulus one, a contradiction.
- A putative surface therefore contains an open subpatch outside Q.
- The determinant d dot ((x-a1) cross (x-a2))/(rs) vanishes precisely on Q, so (z,r,s) are local real coordinates off Q. Their complex derivatives are exactly U_z=ikp, U_r=(ik-1/r)u1, U_s=(ik-1/s)u2.

Finding: no critical error or gap.

### 6. Section 4: rank ratios and nontrivial algebraic constraint, (4.4)-(4.6)

- U_z is nonzero, so rank<=1 is equivalent to both U_r/U_z and U_s/U_z being real.
- (ik-1/r)/(ik)=1+i/(kr). With v1=X+iY and v2=-1-X-iY, the imaginary parts give exactly (4.4).
- If r=s, subtraction would force 1=0. If r!=s, solving gives X=r/(s-r), Y=-1/[k(s-r)], hence (4.5).
- Since |p|=1, |v1|^2=A/r^2. Clearing the nonzero denominators gives A(s-r)^2-r^2(r^2+k^-2)=0.
- Distances are positive analytic semialgebraic functions away from the real centers. X0 is connected. Reverse triangle inequality bounds |s-r| by L while r tends to infinity, proving the real analytic semialgebraic constraint is nontrivial.

Finding: no critical error or gap.

### 7. Section 4: Nash extraction and two independent phases, (4.7)

- Lemma 2.1 applies to the nontrivial constraint and the off-Q, r!=s subpatch. Shrinking preserves these open restrictions.
- The chart components, z, r and s are Nash. Positive square roots and rational operations preserve these local algebraic analytic germs.
- Multiplying (4.5) by r/c1 and s/c2 gives exactly (4.7); c1,c2 and s-r are nonzero.
- Complexification preserves these identities and makes each right side a holomorphic Nash germ. Lemma 2.2 forces r-z and s-z constant.
- The row vectors (-1,1,0) and (-1,0,1) in local coordinates (z,r,s) are independent. Their common level set has dimension one and cannot contain a two-dimensional embedded patch.

Finding: no critical error or gap.

### 8. Section 5: parallel geometry, rank and derivatives, (5.1)-(5.5)

- Relabeling the active centers permits a2-a1=Ld with L>0 and leaves the incident term unchanged. Expanding squared distances gives r^2-s^2=2L(d dot x-d dot m), proving (5.2).
- No two-dimensional embedded surface lies in the one-dimensional center axis. Off the axis, the two distance gradients are independent, and a local azimuth completes them to coordinates.
- Strict reverse triangle inequality gives |r-s|<L off the axis; equality would require collinearity with the centers.
- The field depends only on r,s. Rank<=1 therefore implies Im(U_r conjugate(U_s))=0.
- Differentiation of z gives z_r=r/L and z_s=-s/L. Substitution of p=-u1-u2 at zeros gives exactly (5.5).

Finding: no critical error or gap.

### 9. Section 5: independent expansion of (5.7) and positivity (5.8)

- Put alpha=k(1-r/L), beta=kr/L, gamma=ks/L, delta=k(1+s/L), a=-1/r+i alpha, b=-i beta, c=i gamma, d=-1/s+i delta.
- In Im[(a u1+b u2) conjugate(c u1+d u2)], the |u1|^2 coefficient is gamma/r, the |u2|^2 coefficient is beta/s, the Re(w) coefficient is delta/r-alpha/s, and the Im(w) coefficient is 1/(rs)+alpha*delta+beta*gamma.
- Scaling by Lrs/k gives s^2|u1|^2+r^2|u2|^2+M Re(w)+N Im(w), with M=r^2+s^2+L(s-r) and N=L/k+krs(L+s-r), exactly (5.7).
- Reverse triangle inequality gives L+s-r>=0 everywhere in X0. With L,k,r,s positive, N>=L/k>0, including on the axis.

Finding: no critical error or gap.

### 10. Section 5: real/imaginary elimination and nontriviality, (5.9)-(5.13)

- Taking |u1+u2|^2=|p|^2=1 gives Re(w)=(1-A/r^2-B/s^2)/2=R.
- The rank identity and N>0 uniquely determine Im(w)=-(A s^2/r^2+B r^2/s^2+M R)/N=I.
- The exact identity |w|^2=AB/(r^2 s^2) gives Bcal=R^2+I^2-AB/(r^2 s^2)=0 on the surface.
- All denominators r,s,N are nonzero globally on X0, so Bcal is analytic and semialgebraic there.
- On the perpendicular bisector plane, every t>L/2 can occur as r=s=t. M=2t^2; the numerator of -I equals A+B+2t^2R=t^2. Hence I=-t^2/(L/k+kLt^2) and Bcal tends to 1/4+1/(k^2 L^2)>0 for every A,B>0.

Finding: no critical error or gap.

### 11. Section 5: two phase constraints and final dimension contradiction, (5.14)-(5.16)

- Lemma 2.1 applies globally to nontrivial Bcal and gives a Nash subpatch while staying off the axis.
- From w=c1 conjugate(c2) exp(ik(r-s))/(rs), (5.14) follows exactly. Its right side is Nash and its constant coefficient denominator is nonzero. Lemma 2.2 makes r-s=v0 constant.
- Dividing U=0 by exp(ikr) yields (5.15) because exp(ik(s-r))=exp(-ikv0). Its right side is Nash, hence z-r=b0 is constant by the same lemma.
- Substituting s=r-v0 into (5.2) gives (5.16). Strict |v0|<L ensures v0/L-1 != 0, so r is constant, and then s is constant.
- Since dr and ds are independent off the axis, their common level set is one-dimensional (a local circle). It cannot contain the extracted two-dimensional patch. This covers parallel and antiparallel original center orientations.

Finding: no critical error or gap.

### 12. Section 6: Helmholtz, outgoing expansion and physical corollary

- For r>0, the radial identity f''+2f'/r+k^2 f=0 holds for f=exp(ikr)/r. The plane satisfies Helmholtz because |d|=1.
- With rho=|x|, |x-a|=rho-hat(x) dot a+O(rho^-1), uniformly in direction, and its reciprocal is rho^-1+O(rho^-2). These give (6.1).
- The exact radial derivative is (ik-1/|x-a|) exp(ik|x-a|)/|x-a| times (rho-hat(x) dot a)/|x-a|. The latter factor equals 1+O(rho^-2), so the Sommerfeld remainder is uniformly O(rho^-2).
- A bounded nonempty smooth open obstacle has nonempty boundary and every boundary point has an embedded smooth two-dimensional chart. Centers in the interior are disjoint from this boundary; U extends smoothly there.
- Whole-boundary zero Dirichlet data forces U=0 on any boundary chart, contradicting the proved local theorem. Neither obstacle connectedness nor boundary connectedness is used. Connected exterior is a genuinely redundant hypothesis for this stronger local contradiction.
- The historical one-center and M1 remarks are outside the target dependency graph; no prior packet or prior verdict is used to justify the two-monopole theorem.

Finding: no critical error or gap.

### 13. Section 7: exactness, limitations and hypothesis audit

- The proof establishes a nontrivial analytic semialgebraic constraint before extracting Nash parametrizations in each case, so it never assumes that an arbitrary zero patch is algebraic.
- The separate parallel proof repairs the failure of (z,r,s) to be coordinates there. The nonparallel exceptional plane and the parallel axis are both handled.
- Reality of centers and direction supplies real distances, reverse triangle inequalities and |p|=1. k>0 and L>0 supply nonzero derivatives and a positive N. Active coefficients supply A,B>0 and permit phase divisions.
- No many-center, higher-multipole, infinite-expansion, or unrestricted inverse-obstacle conclusion follows from these arguments. The code supplements the analytic proof and does not certify a geometric zero set.

Finding: no critical error or gap.

### 14. Complete exact algebra certificate

- The sparse Laurent-polynomial implementation represents coefficients by fractions.Fraction and exponent vectors over the declared variables.
- Addition, multiplication, conjugation and monomial inverses match the exact ring operations; all negative powers used are powers of nonzero monomials.
- The cross-term calculation checks the identity for unrestricted formal real/imaginary parts of u1,u2. Substitution of |u1|^2=A/r^2 and |u2|^2=B/s^2 is justified separately in the proof.
- The supplied Python fence was replayed with the installed Python 3.12.14 interpreter. Exit code 0; all nine reported Laurent residuals contain zero nonzero coefficients; stderr is empty.
- No sampling, floating-point residual, CAS, package installation or numerical boundary fit was used.

Finding: no critical error or gap.

## External reference verification

All citations were queried with the full referenced statement through `search_arxiv_theorems` first. Two searches did not return the cited item; built-in web search and direct inspection of the primary manuscripts resolved both. Retrieval nonmatches were not treated as false mathematical claims.

### Section 2 and Lemma 2.1: Zaitsev Proposition 3.2

Source: [Printed p. 3, Proposition 3.2; Definitions 3.1 and 3.3](https://arxiv.org/pdf/0912.1869).

Semialgebraic means finite Boolean combinations of real polynomial equalities and inequalities, with arbitrary real coefficients. The proposition supplies a finite partition into semialgebraic pieces that are connected embedded real-analytic submanifolds of Euclidean space.

The graph definition makes {A=0} semialgebraic. No rationality or algebraicity of the constant coefficients is required. Each stratum is an embedded, second-countable manifold, sufficient for the compact-exhaustion/Baire argument. Analyticity and connectedness of X rule out a full-dimensional stratum.

Finding: matched and applicable; no critical error or gap.

### Section 2 and Lemma 2.1: Zaitsev Theorem 3.4

Source: [Printed p. 3, Definition 3.3 and Theorem 3.4](https://arxiv.org/pdf/0912.1869).

In the cited theorem X and Y are semialgebraic sets and a semialgebraic map is one whose graph is semialgebraic. Its image is then semialgebraic. Coordinate and tangent-plane linear projections with arbitrary real constants satisfy this graph condition.

Apply to the local stratum portion inside an ambient ball and its tangent-plane projection. The image is semialgebraic; the inverse graph is obtained by swapping graph coordinates. A smaller coordinate ball supplies the required semialgebraic open domain.

Finding: matched and applicable; no critical error or gap.

### Section 2 and Lemma 2.1: Ishikawa-Yamashita Lemma 2.2

Source: [Printed pp. 4-5, Lemma 2.2, implications (i) and (ii)](https://arxiv.org/pdf/1509.08261).

The lemma assumes an analytic scalar real function on a semialgebraic open subset of R^n and equates polynomial algebraicity with semialgebraicity of its graph. Its actual statement does not require connectedness; the proof uses a connected coordinate ball, which is permitted.

Each real coordinate of the analytic inverse chart has a semialgebraic graph by projection. The definition P(x,f(x))=0 with P a nonzero real polynomial is the same Nash definition as in this proof. Arbitrary real coefficients are allowed. Subsequent complex-valued Nash quantities are formed from these real coordinates and fixed complex constants.

Finding: matched and applicable; no critical error or gap.

### Lemma 2.2 and phase identities in Sections 4-5: Huang-Yuan Lemma 2.2

Source: [Printed p. 3, definition of holomorphic Nash algebraic; printed p. 5, Lemma 2.2](https://arxiv.org/pdf/1410.3556).

On a connected complex open set, holomorphic functions H and H_j satisfying nonzero polynomial relations in their complex coordinates obey the cited rigidity result if exp(H)=product_j H_j^(mu_j), with real exponents mu_j. It concludes that H is constant.

Choose K=1, H_1=G and mu_1=1. A sufficiently small connected representative of each germ supplies the open set. G=exp(H) is nonvanishing, and the exponent one introduces no branch issue. For the real phases choose H=ik h after analytic complexification; fixed real k>0 is nonzero. No Hermitian-metric hypotheses from the surrounding application are imposed by this standalone lemma. The supplied compact-normalization argument also independently proves this special case.

Finding: matched and applicable; no critical error or gap.

## Exact computation and reproducibility

The inline certificate was extracted verbatim from the Python fence in this run input and executed using only the installed interpreter. The proof itself was read manually in textual order. All nine coefficient checks passed with exact rational Laurent-polynomial arithmetic. The root also derived the rank identity directly, independently of the code.

From the verification workspace, replay with:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260908T165126Z_eb374a6767fb/reproduce_certificate.py'
```

Expected result: exit code 0 and nine zero-coefficient residuals. `exact_algebra_certificate.py` is the supplied source; `exact_algebra_stdout.txt`, `exact_algebra_stderr.txt`, and `exact_algebra_replay.json` preserve the raw computation. Replaying rewrites these reproduction artifacts; run `assemble_audit.py` with the same installed interpreter afterward to refresh their checksum manifest.

Primary source URLs, theorem locators, exact search queries, raw search results and direct manuscript excerpts are in `references/` and `reference_checks.json`. Per-step records and all required memory channels are preserved in `memory_snapshot/`.

## First unproved or false line

None in the scoped theorem, auxiliary lemmas, or stated obstacle corollary.

## Scope limitations

This is an informal mathematical proof verification plus an exact algebra replay. No Lean formalization or axiom audit was claimed or performed. It establishes only the submitted two-distinct-active-real-monopole theorem. It does not establish claims for three or more active centers, multiple-center higher multipoles, complex centers, infinite expansions, or the unrestricted inverse-obstacle problem. Historical assertions about earlier one-center work and the M1 packet were identified as context outside the dependency chain and were not assumed.

## Role separation and completion

Allowed history was the current user proof/statement, current verifier instructions, and primary literature. The verifier configuration records gpt-6-astra/ultra, and both bounded mathematical helpers were explicitly launched with that pair. Their findings were checked by the root; consensus is not proof evidence. All generated artifacts remain in this isolated verification workspace. No installations, Git branch changes, B-side actions, publications, canonical-state edits, or Goal changes were performed.

The declared verification completion conditions are met: every proof item was checked, all cited statements were verified with the required retrieval sequence, the exact certificate was replayed, the strict report was validated, and the native output tool successfully wrote `verification.json`.

## Checksum scope

`CHECKSUMS.sha256` covers every file in this run directory except itself and the continuously appended native `log.md`. The immutable input, source code, evidence files, raw computation logs, memory snapshot, result, state delta, and dependency graph are included. The live memory directory is not part of this manifest; its captured snapshot is. No previous or rejected result was overwritten.
