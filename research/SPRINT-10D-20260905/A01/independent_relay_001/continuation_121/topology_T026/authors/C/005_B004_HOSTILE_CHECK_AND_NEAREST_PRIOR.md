# C005 — independent author-side check of B004, not final audit

Requested by lead after C004. FULL read of B/004_ALGEBRAIC_PHASE_OBSTRUCTION_DRAFT.md and then B/005_RADIATION_PHASE_RIGIDITY_AND_GENERATOR_TEST.md. This is a cooperating author check; it is not a fresh nonauthor context or acceptance.

## Direct reconstruction of B004's three potentially fragile steps

Write W=U/p=1+r^-1 exp(i a r)f+O(r^-2), a=k(1-d.omega), and P=sum r^j P_j(omega). The exact phase relation is Im(W conjugate(P))=0. Divide by r^N. The remainder is O(r^-1) on each direction, so Im P_N=0 on the sphere. Homogeneity then gives Im P_N(x)=0 on all real x; hence P_N has real coefficients. A nonzero homogeneous polynomial cannot vanish on an open spherical patch: scaling that patch gives an open cone, and the polynomial identity theorem would make it identically zero. Its nonzero directions are therefore open dense.

Subtract the identically real r^N P_N term and divide by r^(N-1). The actual expression is

    -Im P_(N-1)(omega)+P_N(omega)Im(exp(i a r)f(omega))+O(r^-1)=0.

For N=0 interpret P_-1=0; this is multiplication of the original residual by r after its real constant term is removed. Thus this endpoint is covered, not silently dropped. For a>0, the four phase subsequences stated by B force both components of f to vanish. The argument keeps the complete actual f; it is not a finite observation-direction test. Continuity extends zero from the dense complement of {P_N=0} union {d} to the whole sphere.

For R=P/Q, multiply Im(W conjugate(P)/conjugate(Q))=0 by |Q|² on a nonempty patch avoiding Q=0. This becomes Im(W conjugate(P)Q)=0. Set T=P conjugate(Q), with coefficientwise conjugation: conjugate(T)=conjugate(P)Q on real x. T is nonzero because the polynomial ring has no zero divisors. Clearing denominators is correct even if Q or P has zeros elsewhere. Analyticity continues the product identity, not a divided phase or a source-free field inside solid.

I find no carrying error in this argument WITH ITS RATIONAL statement. Zero scatter is excluded only at the last step using the nonempty complete soft wall and the nowhere-zero original plane. General geometry, multiplicity and complex zeros have not been assumed away.

## Wording needing qualification

B004's phrase 'also rejects fixed algebraic vortex factors' is broader than the proved polynomial/rational statement if 'algebraic' means arbitrary algebraic functions (for example multivalued radicals). The proof explicitly supplies denominator clearing for rational functions, not general algebraic branches. Read that phrase as polynomial/rational only, or prove a separate extension with its branch domain and continuation obligations. No broader theorem is used here.

## Nearest source comparison by actual proof content

C081 B4 OID 6732cfb7aca00c08ed38d11fc765c205435104c2 plus foundations 410a80c53423ad8ed4c5d318f5c8fcfefba83ac3: FULL reads. The phase-lift/current proof is different: it concerns bounded global nonzero components and rules out a lifted phase, not a rational phase template with retained vortices. Its outgoing F3 is the exact standard tail input B uses.

C082 A2 OID 0056ca470586723a45b06af3b1dc438a5540ef4b: FULL read. It supplies complete trace selection and time reversal with the correlated smooth incident part. Its singular-channel hostile test prevents a finite-dimensional/smoothing shortcut, which B004 does not use.

C087 C1 OID a364dd23b0f69128647225abf94ff32e373fe698, FULL_ARGUMENT_R1: complete text was requested but the first combined output was truncated. The opening through Lemma B and Lemmas B–F were reread in targeted spans, and Lemmas G–H/main/scope were visible in the first output; these spans together cover its complete proof. It excludes finite multipoles at one NONREAL center by proving algebraic logarithmic derivatives of the SCATTERED field divided by p, nonzero algebraic Jacobian, an algebraic zero-wall patch and an algebraic/exponential contradiction. This does not directly imply B004's arbitrary-physical-field TOTAL demodulated phase restriction. Conversely B004 does not automatically reprove that source-family no-wall result, since the TOTAL phase of p+q is not assumed rational there. The mechanisms and exact quantified premises differ, without a priority claim.

C087 two-source followthrough OID 04c026ac667826a159310815eaaf315be91cbc00: FULL read. It explicitly proves the algebraic logarithmic derivative premise fails for genuinely separated source sums. That warning forbids extending B004 to arbitrary full source superpositions merely by calling their coefficients algebraic.

C083 static-selection proof: FULL read, scoped in C003. C084 modules not read: UNREAD. C085 proof: FULL body read, but its separate fixed-domain appendix remains UNREAD. C086 only the exact complete C081 foundations copy has been read; other C086 arguments UNREAD. C088 proof bodies remain UNREAD. C093 torus file was partially displayed and remains PARTIAL; C095 physical realization remains UNREAD here. C096/C104 remain scope-only; C098 source/tail sections are being read for C006, with the unrelated certificate proof PARTIAL. This is targeted navigation, not semantic coverage of those stages.

The absence of B004's exact phrase from any source would prove nothing. Documented comparison is confined to the actual read statements and proof mechanisms above. Worldwide and whole-corpus novelty UNKNOWN. No geometry range, same-data endpoint, P1, or final CB/SC contribution follows from this author check.

## B005 brief exact check

Expanding Im((p+s)conjugate(p+t)) gives Im(exp(i a r)(f-g))/r+O(r^-2), since s conjugate(t)=O(r^-2). Its two subsequences give f=g away from d, then everywhere, and the outgoing DIFFERENCE is zero. This correctly needs a common connected lawful fluid domain reaching infinity and a three-dimensional OPEN phase-identity patch. The result does not follow from wall data alone. A real envelope around an exact same-plane outgoing core is consequently rigid only under the stated domain and phase hypotheses. A's unseen next construction is not declared excluded.

No verifier, fresh request, numerical computation or external search was invoked. Subsequent changed B bytes do not inherit this check without an explicit comparison.
