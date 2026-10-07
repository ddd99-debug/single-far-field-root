# C092 independent nonauthor PHYSICS review — frozen V2

Terminal verdict: CHECKPOINT.

Review decision: ACCEPT_SCOPED_ARGUMENT. No unsupported or false implication was found within the exact V2 statement and its complete carrying chain. This is an independent mathematical audit, not a native verifier verdict, formal proof, original-problem resolution or canonical-state promotion.

## Exact inputs, independence and foundation identity

This is the reactivated same NONAUTHOR_PHYSICS role /root/c092_physics, requested gpt-6-astra/ultra, effective hidden backend UNKNOWN. RH_MODE=RETHLAS_ONLY; exposure HISTORY_AWARE_WITH_SCOPED_DEPENDENCIES. The shared T0 remains 2026-10-01T09:07:47Z. No new role, descendant, model session, author repair or verifier invocation was created.

I read the complete frozen new V2 statement and all new proof sections 1–10. I checked the actual file hashes against BINDING_V2:

- Statement: dca54b50e5fbf03c8da1f3707875001b48429d533744824fe7c00a2b0d7d7b51.
- Proof: 6099caac5ed60b778314de8fa44b4374c4f5e4286256df06c62202d083b0da09.

Both match. The C090 standalone carrying appendix, from its exact title marker through EOF, is 27,317 bytes in both V1 and V2, with SHA256 558c36a711140730d7dfc07f5ffd36b13c487f0497ab969e9abcd9727418d4db. BYTE_AUDIT_V2.py and its actual JSON output establish byte identity, not merely textual similarity. I reuse only the independent reconstruction of those identical bytes recorded in FULL_REVIEW_V1.md. I do not inherit acceptance of the new V2 argument from V1's outcome.

The V1 review, status, hashes and checksums remain unchanged. The separately audited lead finite-step/translation-family-boundary file remains outside both frozen V1 and V2 unless separately nominated later; this V2 review does not silently generalize that file. No other reviewer's current draft was read.

## Exact theorem and changed scope

V2 uses two arbitrary fixed nonempty original-admissible seeds D1,D2 and their actual complete far fields f1,f2 for the same original coefficient-one plane, with the added physical hypothesis

c0 = Re[f1(d) conjugate(f2(d))] > 0.

For the actual translated comparison pair (D1,D2+td), sufficiently large finite t and every unit e perpendicular to d, it proves

|E_ee(td)-E_d(td)/(2t)+2πc0/t²|≤C/t³.

At axial translation criticality, E_ee(td)≤-πc0/t². At complete two-wall stationarity this is the full current-normal graph Hessian in direction (0,e·ν2), excluding complete semistability in the stated class. The class contains noncongruent seeds. It is still restricted by the actual acute-overlap condition and large longitudinal separation.

The original admissibility assumptions are preserved: bounded C∞ one-sided obstacles, connected own exteriors, arbitrary material/wall components, original fixed k,d, and coefficient-one incident plane. No generic nonzero-backscatter condition or spectral exclusion is added.

## Full independent proof reconstruction

### 1. The identical C090 carrying foundation

The previously reconstructed appendix gives complete own-exterior existence/uniqueness, angular smoothness, finite smooth shape dependence, reciprocal kernel and normal graph geometry. Its exact outgoing spherical DtN uses all modes, positive imaginary Hankel multipliers and a Fredholm inverse; no interior-frequency hypothesis enters. The forcing on the outer sphere remains the actual incident-plane forcing.

The pullback preserves the full geometry and is identity near the fixed sphere. Its coefficient/inverse continuity gives H1 control and continuity. The finite-order collar regularity supplies smooth q and reciprocal K. The weak DtN orientation, bilinear kernel and transport/density factors are correct. Smooth finite-parameter differentiability includes the paths used by V2. The critical-norm estimate is only a forward bound, and neither its proof nor its old status supplies an inverse-control or Hessian-sign premise.

The complete verification of those mechanisms, including all C090 sections and hostile checks, appears in FULL_REVIEW_V1.md. Exact appendix identity makes that dependency audit applicable without treating a changed dependency as inherited evidence.

### 2. Actual two-seed translation, complex correlation and derivative signs

On G_(D2+a), U_(2,a)(x)=exp(ikd·a)U2(x-a) uses U2 only on G_D2. Its incident part is exactly exp(ikd·x), all its own wall traces vanish, and its scattered part is outgoing. Complete uniqueness gives the physical field. Its far field is exp(ik(d-θ)·a)f2(θ).

Thus, with g=f1 conjugate(f2), Nj=∫|fj|² and B=(N1+N2)/2, expansion of the actual squared norm gives

E(a)=B-Re∫g(θ)exp(-ik(d-θ)·a)dθ.

The negative phase is essential here. V2 has the correct phase; it does not reuse the real-density expression in a way that would lose Im g. Differentiation at a=td gives

E_d=Re[ik∫(1-θ·d)g exp(-ikt(1-θ·d))],
E_ee=Re[k²∫(θ·e)²g exp(-ikt(1-θ·d))].

Both are real geometric derivatives of the full physical objective. No independent complex shape load is introduced.

### 3. Optical theorem and the explicit acute condition

Each nonempty seed has Nj>0: otherwise complete outgoing uniqueness gives sj=0, contradicting sj=-p on its nonempty wall. The full material-outward Green formula gives

f_j(d)=∫Γj conjugate(sj) ∂νj sj,

because the remaining plane term is ik∫Γj d·νj=0. Taking imaginary parts in the truncated own exterior, whose inner normal is -νj, and using the exp(ikr)/(4πr) expansion gives

Im f_j(d)=k Nj/(16π²)>0.

I rechecked the sign and 16π² coefficient. This proves each forward coefficient is nonzero. It does not prove their Hermitian real overlap is positive: Im z1>0 and Im z2>0 alone do not control Re(z1 conjugate z2) when their real parts have opposite signs. V2 explicitly acknowledges this and uses c0>0 as an additional hypothesis. No false implication from individual optical positivity is used.

### 4. Complex latitude smoothness and endpoints

For θ=(1-u)d+sqrt(u(2-u))ηφ, the complete surface measure is du dφ. W, M_e and V_e=u(2-u)M_e are genuinely complex. The smooth polar-average argument applies separately to their real and imaginary parts: odd transverse Taylor monomials average to zero, including under the even weight (ηφ·e)², while even terms are smooth powers of r²=u(2-u). Differentiated smooth remainders justify the required endpoint derivatives.

Quadratic dependence on the two real components of e yields uniform C^m bounds over all transverse unit e. No symmetry of either obstacle is assumed.

The exact endpoint data are

W0=2π f1(d) conjugate(f2(d)), W2=2π f1(-d) conjugate(f2(-d)),
V_e(0)=V_e(2)=0, V_e'(0)=W0, V_e'(2)=-W2.

The leading signed coefficient is b0=Re W0=2πc0>0. Neither W2 nor its real part is presumed nonzero or positive.

### 5. Complex integration by parts, including lower endpoints

Let K=kt, z=exp(-2iK), A=uW. Direct integration with antiderivative (i/K)exp(-iKu) gives

E_d=-(2/t)Re(W2z)+r1,

r1=(1/(kt²))Re{i[A'(2)z-A'(0)-∫A''exp(-iKu)]}.

The lower term A'(0)=W0 is complex. Its contribution need not vanish. The author retains it in the identity and absolute bound.

For the transverse derivative, three integrations yield

E_ee=-(1/t²)Re(W2z+W0)+r2,

r2=(1/(kt³))Re{-i[V_e''(2)z-V_e''(0)-∫V_e'''exp(-iKu)]}.

Again the lower term V_e''(0) is present with the correct sign. In the real V1 specialization its real-part contribution vanishes, but that simplification would be invalid for general V2. The proof does not make it.

The bounds C1/t² and C2/t³ use all lower/upper endpoint moduli and the complete derivative integrals. Their transverse supremum is finite. Eliminating Re(W2z) gives exactly

E_ee=E_d/(2t)-b0/t²-r1/(2t)+r2.

No division by the backward coefficient occurs. Therefore C=C1/2+C2 and T>2C/b0 give the claimed negative bound at axial criticality. This is a direct all-smooth calculation, not an inference from finite symbolic tests.

### 6. Large-t residual positivity does not assume inverse uniqueness

For two different seeds, the V1 nonzero-displacement proof cannot simply be reused: equal-data issues at finite relative translations are part of the original unknown problem. V2 instead uses one integration by parts in the actual complex correlation:

|∫W exp(-iktu)|≤C3/t,
C3=(|W2|+|W0|+∫|W'|)/k.

Since N1,N2>0, taking T>4C3/(N1+N2) gives

E(td)≥(N1+N2)/4>0.

This proves exact nonzero residual for all selected large t without any unknown uniqueness claim. It would apply even if the unshifted seeds hypothetically had the same far field.

The support projection separation is also correct: if M1=max_D1 x·d and m2=min_D2 x·d, then t>M1-m2+1 gives a strictly positive axial gap between all points of the two compact closures. Thus the large-t comparison pair is bounded for every fixed t, disjoint, distinct, smooth and individually has connected exterior. No common containing ball for the full unbounded translation family is claimed.

### 7. Actual adjoints, all own walls and the full shape derivative

Each Zj is constructed by integrating the complete reciprocal physical solutions against the same actual conjugate R. It has exactly incident I_R, vanishes on all own walls and Zj-I_R is outgoing. Its normal derivative is the complete reciprocal kernel integral. No field is evaluated inside the other obstacle, no component is dropped and no adjoint is chosen independently.

With the first-linear complex inner product, R'=F1(-h1q1)-F2(-h2q2) gives

DE[h1,h2]=-∫Γ1 h1 Re(q1ζ1)+∫Γ2 h2 Re(q2ζ2).

The bilinear kernel convention and opposite second-obstacle sign agree. Smooth real whole-wall tests make the stationarity condition equivalent to DE=0 in all paired shape directions. Nothing divides by q or ζ.

Whole-wall stationarity therefore implies axial translation criticality, because translating the second wall has normal speed d·ν2. The converse is neither proved nor asserted.

### 8. Full Hessian transfer and local descent

For each e the complete translated wall is, for small s, a normal graph g_s over the current full wall, with g'_0=e·ν2 and generally nonzero g''_0=a_e. C² dependence and the chain rule give

d²E(D1,D2+td+se)/ds²
=D²E_graph[(0,e·ν2),(0,e·ν2)]+DE_graph[(0,a_e)].

Only the true complete stationarity eliminates the acceleration term. The proof uses it at that exact point. At mere finite-dimensional translation criticality such removal would be unjustified.

The negative translation value then equals the full normal-graph objective Hessian. The positive first-response norm term, residual-dependent second response, DtN/radiation interactions and all wall components are included automatically in the exact full correlation objective. A negative allowed single-wall direction already contradicts nonnegativity in every paired real direction; no assertion about a truncated Hessian replaces the complete condition.

The resulting affine current-normal graph has actual decrease for both sufficiently small signs, by the C² Taylor expansion and DE=0. Ambient diffeomorphisms preserve each complete admissible obstacle, and sufficiently small perturbations preserve the positive initial separation. No cumulative convergence is inferred.

A translation-local minimum at td would require E_d=0 and nonnegative translation Hessian and is therefore excluded directly. This does not construct or identify a whole-wall critical point.

### 9. Noncongruent seeds: physical admissibility, volume and pointwise continuity

For any fixed nonempty admissible D, the constant outward normal graph x↦x+εν(x), realized by the complete tubular ambient diffeomorphism, remains admissible for small positive ε. All wall components participate. Its first volume derivative is ∫Γ1 dS>0, so its volume differs for every sufficiently small positive ε. Euclidean isometries preserve volume, proving noncongruence without a genericity assertion.

The forward overlap continuity is pointwise, not an invalid use of point evaluation on L²(S²). Fix an outer sphere containing every sufficiently small Dε. C090 inverse continuity and identity of the ambient transformation near that sphere give H^(1/2)(Σ) continuity of bε=sε|Σ. The exact outgoing sphere DtN T maps H^(1/2) continuously to H^(-1/2). For fixed θ,

fε(θ)=∫Σ[bε ∂r exp(-ikθ·x)-exp(-ikθ·x)T bε]

is therefore a continuous scalar Sobolev pairing against smooth fixed plane traces. Its sign and normalization agree with the exterior Green representation. In particular fε(d)→f_D(d).

Because f_D(d)≠0 by the optical identity, the actual overlap tends to |f_D(d)|²>0. Hence the acute condition holds for sufficiently small positive ε. Choosing one such fixed nonzero ε and then its own sufficiently large finite t gives noncongruent far-separated comparison obstacles. The proof does not pass a near-diagonal comparison family off as the main class and does not claim these examples are stationary.

## Hostile tests and evidence scope

- Purely complex endpoint test: both lower terms are indispensable; the independent exact checker detects deliberate omission of either one.
- Backward zero: no division appears, so W2=0 is included.
- Inactive sign condition: if c0≤0 the argument supplies no negative sign. Neither the conclusion nor its negation is inferred there.
- Identical-seed specialization: g becomes real |f|² and the complex formulas reduce to V1 with the correct signs.
- Diagonal minimum: at identical seeds and a=0 the exact translation Hessian is positive; there is no global concavity claim.
- Common translation: it multiplies R by one unit phase and leaves E unchanged. Signed directions move only the second obstacle.
- Different seed data: large-t positivity, not an unproved uniqueness property, provides R≠0.
- Components and zeros: full own-domain operators and wall integrals remain intact; there is no normal-trace division.
- Noncongruence is a statement about seed volume, not a claim of an attained stationary geometry.
- Constants depend on both fixed seeds. The statement does not supply uniform bounds as their shapes vary.

CHECK_COMPLEX_ALGEBRA_V2.py was actually executed using only the authorized installed interpreter and standard-library rational arithmetic. Its log records 36 new exact V2 polynomial identities (in addition to executing the preserved 18-check helper) and successful detection of both omitted-lower-endpoint errors. These are auxiliary algebra tests; no physical scattering, numerical residual certificate, or finite-mode equality is claimed.

Actual native theorem searches returned no needed carrying result. Related perturbation hits contained additional spectral assumptions and were not imported. The web fallback located the primary [On the Far Field in Obstacle Scattering](https://epubs.siam.org/doi/10.1137/S0036139997332257) publication record as background; its full text was not used. No external result supplies a missing line, and no literature-wide novelty claim is certified. Raw actual V2 search output is saved.

No new installation, runtime change, external workspace read, numerical scattering, verifier call, Git/Goal/service/config action, descendant or model session occurred. This reviewer has not originated a bearing mathematical repair.

## Decision and exact first open arrow

No unsupported line was found in V2's complete scoped proof. The exact packet is suitable, on this independent review, for the root's separate native verification gate.

This conclusion does not accept an unstated all-seed version without c0>0, an all-displacement-direction version, a P theorem, general S exclusion, an actual full-wall stationary example, an original uniqueness proof or an admissible equal-data counterpair.

The first open arrow is deriving a physically signed instability or P exclusion for arbitrary actual non-diagonal geometry outside the acute-forward-overlap large-longitudinal-separation class, with the same original unit plane and complete residual-generated own-exterior fields. Original alternative A/B remains UNRESOLVED.

