# Independent bound review: R4 actual finite-azimuthal rigidity v2

Role: C084 nonauthor GEOMETRY_TERMINAL; RH_MODE=RETHLAS_ONLY. Full author statement and proof read, with full phase059/P.md carrying proof and appendix. The current lead's separate extreme-root test and R1 application were not read before this review. No verifier return or author consensus is a premise.

## Exact binding

- R4 STATEMENT_v2.md: `53bb4474a960f8201c8a085af6df2fca22618bcd1eb49ab721bbf75ca575e9c4`.
- R4 PROOF_v2.md: `b217c6b95743419b19e5da999585e914dacd0eec883ddd455c3f9d9aaf4d57f3`.
- phase059/P.md: `75342ceeee5e6d196f5b34b30d151c6c7945b331d31c47d7e27e1fafd572daaf`.

Author bytes are preserved as BOUND_R4_STATEMENT_v2.md and BOUND_R4_PROOF_v2.md. See R4_BOUND_INPUT_HASHES.sha256 for exact paths.

## Decision, precision correction, and first open implication

No carrying gap was found in A--C. The proof supports the exact scoped theorem: a finite exact azimuthal annihilator of the actual total field forces incidence alignment and continuous rotational symmetry of the actual obstacle; a complete rotational zero chamber supplies that annihilator; the stated nested rotational pair with arbitrary nonsymmetric separated common background cannot have equal far fields.

One noncarrying wording correction is recommended in section 8: change “For any smooth exterior w with boundary trace g” to “For any smooth exterior HELMHOLTZ field w with boundary trace g.” For an arbitrary smooth w the displayed extension identity would also contain the exterior volume term (Delta+k^2)w. Every application in the actual proof is already a Helmholtz field, so this omission does not invalidate A--C or require a different argument. The reviewer has not edited the author bytes.

The first open original implication is realization or exclusion of a second complete zero wall outside the exact rotational-chamber class, including the aligned fully rotational class left undecided. There is no reduction of arbitrary original pairs to such chambers. This is a scope boundary explicitly retained by the author, not a selected-theorem gap.

## Independent reconstruction of A

1. **Actual differential identity.** The rotation generator has constant skew first derivative, hence commutes with Delta. P_J(L)U is an actual Helmholtz solution on connected G_D even if rotations do not preserve G_D. Interior analytic continuation propagates the assumed open identity without evaluating U through material. The highest plane-wave polynomial term in coordinates x-o is (ik beta)^(2J+1); outgoing angular derivatives stay O(r^-1). Thus an oblique incidence is impossible. Alignment gives Lp=0 with the original coefficient exactly one.

2. **Projectors and honest extreme degrees.** Lagrange interpolation at the distinct im yields U=sum v_m and Lv_m=im v_m as exact differential identities. Nonzero-index fields are outgoing, while v0=p+outgoing is nonzero. Removing only globally identically zero indices and using the true extreme M,N prevents spurious resultant roots caused by degree padding. Coefficients at interior missing modes may vanish freely.

3. **Intrinsic resultant.** The degree-K Sylvester resultant, K=M+N, is real analytic in x even when some coefficient vanishes locally, because it is a polynomial in v_m and their conjugates. Under a short fluid rotation, F changes by exp(-iNt)F(exp(it)z), H by exp(-iMt)H(exp(it)z). Their scalar weight exp(-iK^2t) cancels the variable-substitution weight exp(iK^2t). The identity extends through leading-coefficient degeneracies by polynomiality, so LR=0 needs no global angular coordinate or orbit completion.

4. **Whole physical wall use.** On a geometrically transverse smooth physical wall patch, z=1 is a common finite root because the actual whole Dirichlet trace is zero. Transversality of b=a cross(x-o), not nonvanishing of a field normal derivative, supplies the one-sided flow box in the actual fluid. LR=0 carries the resultant's zero wall value into an open fluid set. Its real analyticity then propagates R=0 on all connected G_D. The J=0/M=N=0 case is separately handled directly by LU=0 and the same flow box. Singular field Cauchy zeros cause no division or exception.

5. **Actual far-field extremes.** Each retained outgoing nonzero mode has a nonzero analytic far-field amplitude; otherwise Rellich plus continuation would erase the mode globally. A single direction theta can avoid the two extreme amplitude zero sets and theta=d. At that fixed theta the true normalized outgoing factor eta(r)=exp(ik r(1-theta dot d)-ik o dot d) visits every unit phase along unbounded sequences. The offset-axis phase exp(-ik o dot d) is retained, so no hidden amplitude normalization changes the incidence.

6. **All common roots included.** For large r both leading and constant polynomial coefficients are nonzero, so the zero resultant gives a finite nonzero common root. The Laurent polynomial tends uniformly to 1 on every fixed compact annulus. A subsequence of roots therefore tends to zero or infinity; unit-circle roots are not assumed. At infinity the first equation requires M>0 and z^M/r -> -eta^-1/a_M; the second requires N>0 and z^N/r -> -eta/conj(a_-N). Bounded ratios of the finitely many lower coefficients justify extreme-term domination. The moduli imply M=N=q, and the phases require eta^2=conj(a_-q)/a_q. At zero the reciprocal argument requires eta^2=conj(a_q)/a_-q. If M differs from N neither escape is possible. If they agree, choose a unit eta avoiding both fixed exceptional square values. Since the actual radial phase supplies arbitrarily large radii with that eta, the globally forced common root is impossible. No asymptotic expansion in angular degree, finite multipole approximation, or guessed remainder is used.

7. **Complete geometry conclusion.** Therefore b dot nu_D=0 on every physical boundary component; on the axis b=0 already. The restricted smooth vector field on the compact complete boundary has a global flow agreeing with ambient rotations. Boundary preservation prevents any interior orbit from crossing out of D, and reversing time gives R_t D=D. This works for all components and all admitted topology without finite wall-intersection decomposition. Only AFTER this conclusion does direct scattering uniqueness compare U(R_t x) with U(x), using aligned unchanged p, to obtain LU=0.

## Chamber and original-pair checks

The phase059 dependency is reproduced accurately: the complete Dirichlet k^2 eigenspace of bounded smooth rotational Omega is finite dimensional by compact H_0^1 inclusion. The unitary circle action has integer weights; the exact energy estimate |m|<=k R_perp bounds all weights, with all multiplicities retained. The actual U restricted to Omega has the whole zero trace and belongs to that space. Thus the finite annihilator is a consequence of the complete chamber problem, not an imposed numerical or modal surrogate. Boundary contact with D is allowed because regularity and all derivatives are taken on the true side; no homogeneous extension across the obstacle enters.

For C, Omega=B minus closure(A) lies in G_(A union C). Its whole boundary is the disjoint union of the complete A and B walls, and C is separated. A hypothetical zero trace on all boundary(B) gives B, hence D1 rotationally invariant and d parallel to a. Since A is invariant and C=D1 minus closure(A), C must itself be invariant. No obstacle-component permutation can evade that set identity. The assumed obliquity or nonsymmetry of C therefore forces a nonzero continuous trace, hence a positive L2 trace norm. Nesting and connected G_D2 justify comparison of the actual fields throughout G_D2 from equal far fields, forcing the contradicted boundary(B) trace. There is no comparison in a hidden component or in any solid.

## Hostile checks

- A bare resultant does NOT force a unit-circle root. For 0<epsilon<1/2, F(z)=epsilon z^2+z+epsilon equals its reciprocal-conjugate H and has two distinct negative reciprocal roots, neither on the unit circle. This attack would invalidate a proof stopping at resultant zero. R4 instead uses the varying radial phase.
- For the same equal real extremes at phase eta=i, F=i epsilon z^2+z+i epsilon and H=-i epsilon z^2+z-i epsilon. A common root would satisfy F+H=2z=0, contradicting F(0)=i epsilon. This exact calculation illustrates the permitted-phase exclusion. It is a diagnostic check of the author's all-degree argument, not a replacement proof or physical construction.
- Modes on only one side of zero are explicitly covered by the M=0 or N=0 contradictions; unequal positive and negative extreme orders cannot balance both equations.
- Nonsmooth unions, infinitely many original intersections, absent global azimuth coordinates, and field-normal zeros are immaterial to A: it uses only one complete original smooth boundary and intrinsic Cartesian derivatives.
- Finite spectral multiplicity is used only to obtain an exact finite circle representation of the WHOLE chamber eigenspace. No simplicity or multiplicity-two exclusion is smuggled into B/C.

## Sources, incidence, and terminal scope

No zero extension of v_m or other differentiated fields is used as a homogeneous solution. If such an extension were written, both its value/double-layer term and normal layer would be required. The outgoing Green representation retains both original Cauchy densities. The actual U has zero whole trace but retains normal sources on every component, including C. The chamber includes both whole walls without omitted caps. The unchanged nonhomogeneous outer incidence is visible in eta(r), not canceled as though the total field were outgoing.

This directly rules out exact equality for the specified ORIGINAL nested class with arbitrary nonsymmetric separated common C, including aligned incidence and unrestricted chamber multiplicity. It goes beyond the older off-axis single-ball obstruction without replacing C by a surrogate. It does not build a counterpair, settle the aligned fully rotational case, force a third candidate, or reduce all arbitrary original geometries to the rotational class. C083 is not a premise.

Reproducibility: compare bound hashes, read the complete proof and phase059 dependency, then independently check projector identities, resultant weights, the two extreme-root limits, boundary-flow invariance and the nested actual-field comparison. The audit does not rely on numerical tests, a formal axiom, or service acceptance.

Terminal verdict: CHECKPOINT.
