# C003-LAYER verification result

Terminal verdict: PROVED

Native verification verdict: correct

Run_id: 20260908T142621Z_c2d707f05cdd
RH_MODE: AUDIT_RH
History visibility: supplied statement and proof, verifier instructions, and primary reference material only.
Model policy: gpt-6-astra / ultra; the bounded independent reviewer was explicitly requested with this pair.

## Theorem and hypotheses

The theorem under review is exactly C003-LAYER in the supplied request, preserved in prompt.md. It fixes real k>0, d in S², coefficient-one incident plane wave, outgoing kernel exp(ik|x-y|)/(4π|x-y|), and unnormalized sphere measure. Physical obstacles are the smooth bounded sound-soft obstacles with connected exterior specified in the proof. The constructed surfaces are the concentric spheres with a=3π/(4k), b=3π/(2k).

## Verification conclusion

PROVED for the scoped C003-LAYER statement. Sequential checking found no critical errors or gaps. C003-L1 correctly derives the physical surface-source sign, whole-interior cancellation, and the exact interior Dirichlet eigenfunction gauge. C003-L2 has the correct k||F||² radiation normalization. C003-L3 correctly identifies the derivative jumps as the only sources and obtains Q=q by conjugation. C003-L4 gives exactly q(v₀)=-8πka²; for every ℓ≥5 its coercivity bound justifies minimizer existence, the regional Helmholtz equations, smoothness, and an infinite-dimensional positive subspace of smooth nonradiating densities. C003-L5 proves the split fields have the same nonzero far field with F(d)≠0, verifies the explicit optical-theorem scaling, and proves both complete sphere boundary conditions fail. The cited Theorems 2.19 and 2.20 match their hypotheses, definitions, and signs in the [primary paper, §2.4](https://centaur.reading.ac.uk/28187/1/Numerical-asymptotic%20boundary.pdf), checked after arXiv searches returned no matching citation. The connected-exterior representation theorem is not misapplied to the annulus. This verdict establishes only the supplied source-operator and auxiliary-field assertions; it does not establish a physical sound-soft pair or resolve the original uniqueness problem.

## Sequential deduction audit

### Statement: hypotheses and scope

1. Fix real k>0 and unit d; retain coefficient-one p and outgoing normalization e^{ikr}F/r.
2. Interpret physical U_D as the smooth sound-soft exterior total solution specified by the proof, on a smooth bounded obstacle with connected exterior; no connectedness of D itself is used.
3. Use unnormalized spherical measure, L=-Δ-k², continuous layer trace, and the B_b energy form exactly as supplied.
4. Separate source and auxiliary-field claims from a physical same-data sound-soft pair and the original uniqueness target.

Critical errors: none. Gaps: none.

### Definitions and dependencies

1. The outgoing Φ=e^{ik|x-y|}/(4π|x-y|) satisfies LΦ=δ with the stated sign.
2. Smooth surface densities have continuous H¹_loc layers, smooth traces on either face, compactly supported distributional source, and smooth outgoing expansions.
3. The entire-solution uniqueness argument has zero imaginary Green flux on a ball and limiting flux k||F||²; Rellich outside a ball followed by unique continuation applies at real k>0.
4. Spherical harmonic eigenvalues, orthogonality, and the one-dimensional axisymmetric line in each degree agree with the angular uses later in the proof.
5. The cited Green formulas are reserved for separate external reference checking; the proof's annular calculation is independently distributional and does not import connected-complement hypotheses there.

Critical errors: none. Gaps: none.

### lemma C003-L1: exact physical cancellation and the interior gauge

1. Zero Dirichlet trace makes the exterior solution's zero extension locally H¹; compactly supported test integration with exterior inner normal -ν gives LW_D=-∂νU_D δ.
2. Subtracting p and Sρ_D leaves a global distributional homogeneous Helmholtz solution, smooth by elliptic regularity and outgoing outside a ball, hence zero.
3. Whole interior cancellation implies zero exterior boundary trace by layer continuity. Exterior Dirichlet uniqueness with the same p and outgoing scattered part identifies the exterior with U_D.
4. The converse follows from the definition of W_D. Equality of surface-source distributions makes the cancelling density unique.
5. For a boundary-only solution, its interior h has homogeneous Helmholtz equation and zero trace; its zero extension has Lh_ext=+∂νh δ.
6. Subtracting the physical layer gives S(ρ-ρ_D)=h_ext, hence exactly ρ-ρ_D=∂νh. Conversely this normal derivative produces h_ext by global outgoing uniqueness.
7. Smooth elliptic boundary regularity applies componentwise, including at an eigenfrequency; no invertibility of the interior Dirichlet problem is assumed.

Critical errors: none. Gaps: none.

### lemma C003-L2: the radiation quadratic identity

1. For each real symmetric part of the kernel, swapping x,y conjugates the quadratic form, so the form is real even for complex σ.
2. The exact angular integral is ∫S² exp(ikθ·z)dθ=4π sin(k|z|)/(k|z|), including z=0 by continuity.
3. Multiplication by k/(16π²) gives Im Φ. Fubini is legitimate on compact smooth surfaces (the imaginary kernel is continuous).
4. The resulting integrand factors as the modulus square of ∫ exp(-ikθ·y)σ(y)ds_y, yielding precisely k||FΣσ||².

Critical errors: none. Gaps: none.

### lemma C003-L3: compact piecewise solutions are exact surface layers

1. Integration by parts over B_a and the annulus gives the inner source ∂rv(a-)-∂rv(a+) and outer source ∂rv(b-).
2. Continuity and zero exterior trace remove derivative-of-delta terms; regional Helmholtz equations remove all volume terms.
3. The difference v-SΣσ is distributionally homogeneous everywhere and outgoing outside B_b, so global outgoing uniqueness identifies it with zero.
4. Compact support then makes FΣσ=0 exactly.
5. Regional integration by parts gives q(v)=∑∫σ overline(v). Since q(v) is real, conjugation yields QΣ(σ)=q(v) with the proof's first-slot-linear convention.
6. The same identities hold for finite complex linear combinations; no numerical approximation or hidden volume source is involved.

Critical errors: none. Gaps: none.

### lemma C003-L4: one negative and infinitely many positive directions

1. For the radial mode sin(kr)/r has a smooth removable origin and the two formulas have trace one at a and zero at b; denominators equal sin(3π/4)≠0.
2. At a the derivatives are k cot(ka)-1/a and -k cot(k(b-a))-1/a; their jump is -2k. The zero outer trace makes the energy exactly 4πa²(-2k)=-8πka².
3. For normalized Yℓ the radial form follows from the spherical-coordinate gradient formula and angular eigenvalue ℓ(ℓ+1).
4. For ℓ≥5, (kb)²=9π²/4<30≤ℓ(ℓ+1). The angular energy bounds the L² mass by b²/[ℓ(ℓ+1)] times the gradient energy, giving a positive coercivity constant.
5. The fixed-Yℓ sector of H¹_0(B_b) is closed. The trace at the interior sphere is continuous, so prescribed trace Yℓ defines a closed affine set; the stated radial cutoff proves it is nonempty.
6. The Hermitian q-form is an equivalent Hilbert norm on this sector; projection onto the closed affine set supplies a unique minimizer.
7. Zero-interface-trace variations produce the radial weak Helmholtz equation in each region. Projection of arbitrary test functions onto Yℓ, using its angular eigenvalue, makes this the full weak PDE (including test functions near the origin).
8. Interior elliptic regularity and smooth Dirichlet boundary data give smoothness on each closed face and at the origin. The global H¹ field has matching inner trace and zero outer trace, as required by L3.
9. Distinct degrees give zero cross terms in both angular L² and angular gradient integrals. Thus every nonzero finite complex sum has strictly positive q.
10. The layer identity makes the density-to-mode map injective on these finite sums. This is an infinite-dimensional algebraic subspace of smooth densities in ker F; no infinite-series regularity is assumed.
11. The radial degree-zero negative direction is orthogonal to the positive degrees, proving indefiniteness on the same fixed Σ.

Critical errors: none. Gaps: none.

### lemma C003-L5: equal-data auxiliary exteriors and the exact boundary failure

1. The signed split w1=S_aσ_a, w2=-S_bσ_b gives w1-w2=v globally; each source is supported only on its own sphere, so each exterior is complete and source-free.
2. Since v vanishes outside B_b, w1 and w2 have identical far fields. Rotation invariance preserves both the angular degree and its zonal line.
3. For ℓ≥5, Rℓ(b)=Rℓ'(b)=0 would force zero on [a,b] by regular ODE uniqueness, contradicting Rℓ(a)=1; hence σ_b is nonzero.
4. If w2 had zero far field, Rellich would give zero outside B_b and continuity zero boundary trace. Its interior degree-ℓ Helmholtz solution lies in H¹_0(B_b); the same coercivity forces zero inside, contradicting its nonzero surface-source distribution.
5. The nonzero common F is proportional to the zonal Yℓ, and Yℓ(d)≠0 follows from Pℓ(1)=1. Nonzero F also ensures both split fields are nonzero.
6. For degree zero, σ_b=-ak/[b sin(k(b-a))] and direct angular integration gives F=-σ_b b² sin(kb)/(kb), nonzero because sin(3π/2)=-1.
7. With A=F(d)≠0 and N=||F||²>0, λ=4πi overline(A)/(kN) is nonzero and satisfies Im(λA)=4π|A|²/(kN)=k|λ|²N/(4π) exactly.
8. Adding only outgoing fields leaves the coefficient-one incident plane wave unchanged; the complex far fields coincide exactly. The global layer difference is λv and q scales by |λ|².
9. Each own-sphere trace of w_i remains a single degree-ℓ zonal harmonic. Complete cancellation of p would therefore force exp(itμ) into that eigenspace.
10. Its spherical Laplacian multiplier is -t²(1-μ²)-2itμ; for t=kR>0 its nonconstant imaginary part rules out the real constant eigenvalue -ℓ(ℓ+1). Thus the total fields fail both full sphere Dirichlet conditions for every scaling.

Critical errors: none. Gaps: none.

### theorem C003-LAYER; scope limitations and reproducibility

1. L1 proves assertion 1 with all boundary components and without assuming interior nonresonance.
2. L2--L4 prove assertion 2 with the exact stated normalization, radii, negative energy, smooth surface-only sources, and infinitely many positive angular degrees.
3. L5 proves assertion 3 for each specified mode, with explicit nonzero optical scaling and exact boundary failure.
4. The construction does not identify arbitrary layer differences with physical zero-extension differences; it expressly leaves the original equal-data physical uniqueness bridge open.
5. All calculations are exact analytic arguments. No numerical certificate, formal build, multi-agent consensus, or author-side verdict is used as mathematical evidence.
6. No unsupported line has been found in the scoped proof. External-paper matching remains a separate check before the final verdict.

Critical errors: none. Gaps: none.

## External dependencies

The explicitly cited Theorems 2.19 and 2.20 were each queried first with the native arXiv theorem search. Neither query returned the cited paper. Built-in web search located the exact primary paper. A direct HTTPS download from the University of Reading repository succeeded, and the installed Poppler extractor was used to inspect the formulas and context.

Theorem 2.19 is the claimed Green identity on printed p.116. Theorem 2.20 on the same page has precisely the interior representation and zero exterior value, with bounded Lipschitz interior, connected exterior, and the indicated interior traces. The source's k≥0 includes the proof's k>0. Kernel and normal definitions match equations (1.2), (2.19), (2.20), and Appendix A.5. General Sobolev boundary integrals use duality; the smooth applications here have classical meanings. The annulus is treated directly with both faces.

[Primary paper](https://centaur.reading.ac.uk/28187/1/Numerical-asymptotic%20boundary.pdf)

The other dependencies are the stated standard smooth layer regularity, elliptic regularity, outgoing uniqueness via flux/Rellich/unique continuation, spherical harmonics, trace continuity, Hilbert projection, and ordinary differential equation uniqueness. Their applicable hypotheses were checked in the sequential records.

## Scope limitations and first open arrow

No unproved or false line was found in the scoped theorem.

The single remaining original-problem arrow is:
whole-interior physical cancellation for both obstacles plus equal far fields → obstacle equality or an exact distinct admissible physical pair.

The supplied proof makes no assertion resolving this arrow. The auxiliary total fields fail the sound-soft boundary conditions. This native verifier report is a scoped audit artifact; it does not change canonical project claims, replace required root adjudication, or itself assert completion of the original problem.

## Reproducibility and artifacts

1. Read prompt.md for the exact supplied input.
2. Read verification.json for the actual validated native report.
3. Read audit/statement_checks.jsonl and audit/reference_checks.jsonl for persisted deduction and source comparisons. Raw retrieval results and resolved acquisition failures are retained in audit/events.jsonl.
4. Differentiate the radial formulas at a, apply the displayed angular coercivity estimate, and recompute the optical scaling algebra. These are exact analytic checks; no numerical certificate or fitted computation is asserted.
5. Re-extract references/chandlerwilde2012.pdf with the existing pdftotext tool and compare printed p.116, equations (1.2), (2.19), (2.20), and Appendix A.5.
6. CHECKSUMS.sha256 covers the fixed evidence files, including a snapshot of the runtime log. The live log.md is excluded because the native service may append to it after this response.

No runtime, package, model downgrade, Git branch, remote workspace, canonical control file, publication, merge, or Goal change was made.

