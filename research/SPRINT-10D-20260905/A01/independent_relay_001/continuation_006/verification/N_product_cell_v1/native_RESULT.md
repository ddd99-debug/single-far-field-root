# Independent proof verification

Run_id: 20260908T185805Z_dc005ed30aab
RH_MODE: RETHLAS_ONLY
Terminal verdict: PROVED
Verification JSON verdict: correct

This terminal verdict concerns only the two statements in [statement.md](statement.md), with the complete submitted proof preserved in [proof.md](proof.md). It is a scoped mathematical audit, not a canonical-state promotion or a claim to solve the original inverse problem.

## Theorem and hypotheses

Fix k>0 and real unit d. D is a nonempty bounded one-sided C-infinity open obstacle in R^3; its exterior G is connected. U=exp(ik x dot d)+u^s is the actual coefficient-one sound-soft field, with u^s outgoing and continuous exterior U=0 on all boundary D.

For every real unit e and nonzero complex polynomial P, P(partial_e)U cannot vanish on a nonempty open subset of G. Consequently no bounded nonempty straight product C=A times (a,b), in an orthogonal frame with axis e, can lie in G and have continuous U=0 on its entire topological boundary. A is any bounded nonempty planar open set, a<b, with no boundary regularity or connectedness assumption. Contact with boundary D and translated coordinate frames are included.

## Verification in submitted order

1. **Background and all-order decay.** The identity Delta_(x,s)(exp(ks)f)=exp(ks)(Delta_x f+k^2 f) verifies the harmonic lift. On a fixed unit ball centered at (x,0), the lift of u^s is uniformly O(1/|x|). Harmonic interior derivative estimates give every fixed spatial derivative with constants independent of x. No uncontrolled asymptotic remainder is differentiated.
2. **Two-sided ODE lemma.** The exponential-polynomial formula covers all solutions, including repeated roots and the degree-zero case. Selecting maximal real part and polynomial degree isolates a trigonometric sum. Its normalized squared mean on [T,2T] tends to the sum of squared coefficients, whereas decay forces that mean to zero. This removes all nonnegative real parts. Applying the same argument to f(-t) removes the negative real parts.
3. **No local directional ODE.** Analyticity on connected G promotes local annihilation to global annihilation. The exact plane-wave calculation is P(partial_e)p=P(ik d dot e)p. Derivative decay and |p|=1 force that scalar to vanish. Complete lines with transverse distance larger than a containing-ball radius lie entirely in G and give decay at both ends. The ODE lemma eliminates u^s there; analytic continuation eliminates it throughout G. Nonempty D then gives an exterior boundary point where the unit-modulus plane wave cannot have the required zero trace.
4. **Rough zero-cell Sobolev membership.** Compact closure(C) does not enter D. Smooth exterior boundary charts and interior charts bound U and grad U on C. For fixed epsilon, the support of chi(|U|/epsilon)U lies in the compact subset {|U|>=epsilon} of closure(C), disjoint from boundary C by the continuous zero values. The cutoff is smooth even at zeros because it vanishes near them. Its gradients are dominated by a fixed multiple of |grad U|. The componentwise zero-set gradient property gives almost-everywhere gradient convergence; dominated convergence gives H^1 convergence. This proves the actual completion definition of H_0^1(C), without a rough-boundary trace theorem.
5. **Finite sine expansion.** The normalized coefficient map H^1(C)->H^1(A) is continuous with bound sqrt(2/ell), and compact smooth approximants give u_n in H_0^1(A). Product sine tests are justified by interval approximation. Longitudinal integration by parts follows directly through compact smooth approximants, with no lateral regularity. The exact energy identity is ||grad_y u_n||_2^2=(k^2-gamma_n^2)||u_n||_2^2. For gamma_n>=k, zero-extension Poincare on a containing square gives u_n=0, explicitly including equality. Completeness of the interval sine basis then gives a finite L^2 expansion with n<k ell/pi.
6. **Main theorem.** If the expansion is zero, analyticity and the far-field normalization contradict it. Otherwise the finite monic product of z^2+gamma_n^2 annihilates the expansion distributionally. Coefficients depending on y need no high-order y regularity because only longitudinal derivatives are taken. Smoothness of U turns distributional vanishing into a classical identity on C. The local rigidity result contradicts it. Orthogonal transformations and translations preserve the argument.
7. **Scope.** The last paragraph correctly identifies an unproved extension instead of using it: arbitrary curved components have not been shown to admit a finite constant-coefficient longitudinal ODE.

The complete deduction records and hypothesis-use audit are in logs/statement_checks.jsonl. All nine root statement records contain empty critical_errors and gaps arrays. The independent Sobolev helper used the required gpt-6-astra / ultra pair and a bounded packet containing only the physical setup and two assigned lemmas; its supporting reasoning is recorded separately. Root reconstructed the deductions independently; agreement is not treated as proof evidence.

## Dependencies and source checking

The input has no external-paper citations, so there is no cited paper to submit to the conditional arXiv-theorem matching procedure. Verifier-added background checks corroborate the standard assumptions:

- The physical exterior Dirichlet problem and three-dimensional outgoing representation/asymptotics match [Colton, Section 2, equations (2-3) and (2-5)-(2-7)](https://library.slmath.org/books/Book47/files/colton.pdf). Compact-boundary kernel bounds give the required uniform O(1/r) decay. No inverse-uniqueness result or finite point-source replacement is imported.
- Smooth local Dirichlet regularity applies to the one-sided smooth obstacle charts by [Simon, Lecture 9, Theorem 1 and its localized formulation](https://math.stanford.edu/~lms/lecs-on-pde.pdf). The operator has principal part -Delta and a smooth zeroth-order term. This regularity is used at boundary D only.
- Harmonic analyticity, the real-analytic identity principle on connected open sets, and fixed-radius derivative bounds match [Axler, Bourdon and Ramey, Theorems 1.27, 1.28 and 2.4](https://www.axler.net/HFT.pdf). The lift is checked in dimension four and applied to real and imaginary parts.
- The elementary scalar ODE solution formula, ordinary complete interval sine basis, weak differentiation/Fubini, and dominated convergence are used with their standard hypotheses. The two-sided consequence, zero-set gradient argument, rough-domain H_0^1 cutoff, coefficient mapping, and zero-extension Poincare application are justified within the supplied proof and the deduction records.

No missing literature search evidence has been classified as falsity. All four reference records contain no errors or gaps.

## First unproved or false line and limitations

First unproved or false line **within the submitted scoped proof**: none.

Exactly one first open arrow outside this scope: **arbitrary curved ambiguity-producing bounded zero component -> finite constant-coefficient longitudinal ODE**. The supplied argument does not establish that arrow, does not resolve the original inverse uniqueness target, and does not construct a distinct physical same-data pair.

No numerical computation, formal proof, Lean build, or axiom audit is claimed. No runtime was installed or changed. No B-side workspace, branch, frozen source, canonical control file, publication state, or Goal status was modified.

## Reproducibility

Read statement.md and proof.md, then inspect logs/statement_checks.jsonl in order and logs/reference_checks.jsonl. The checks use exact analysis, not numerical experiments. The five native memory channels are preserved in logs/, together with meta.json.

The final payload passed validate_verification_output, was written by write_verification_output to verification.json, and was reread and compared with the validated payload. Required done_when conditions for this scoped verification are met. CHECKSUMS.sha256 covers the thirteen verifier-delivered files, including the frozen native memory logs, but excludes itself and the harness-owned prompt.md and active log.md. Recompute SHA-256 for the listed relative paths to check integrity. The initial attempt to include the locked runtime log failed and is recorded as an operational event, not a mathematical finding. No executable mathematical artifact or computational claim requires source code or numerical logs.
