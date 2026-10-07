# C092 independent nonauthor PHYSICS review — frozen V1

Terminal verdict: CHECKPOINT.

Review decision: ACCEPT_SCOPED_ARGUMENT. This is an independent mathematical audit, not a native verify_proof_service verdict, formal proof, original-problem resolution, or authority to promote canonical state.

## Identity, exposure and immutable objects

Reviewer: /root/c092_physics, NONAUTHOR_PHYSICS. RH_MODE=RETHLAS_ONLY. Requested model gpt-6-astra with ultra reasoning; effective hidden backend UNKNOWN. The shared window began 2026-10-01T09:07:47Z. This review did not reset it.

I read the complete current USER_ATTACHMENT, BOUNDARY, exact original data input, COMMON_INPUT, BRIEF, STATEMENT_V1 and PROOF_V1, including the entire appended C090 carrying proof. The first broad tool display truncated part of that appendix; I subsequently read its missing sections in explicit line slices. Thus the audit covers the complete 446-line frozen proof, not its opening summary or old acceptance prose. I did not read another current reviewer's draft. This is history-aware scoped review, not pristine blindness.

Frozen input SHA256:

- STATEMENT_V1.md: 7ef5fa7ae269c6ca1aae872bd054f770b8141c99f3bd2aab873fd3e9a0014b53.
- PROOF_V1.md: 92c8ad5bf2c790b39a80cc73a00662466762e9f57d7de796f454d513d7a44a63.
- BINDING_V1.json: c249bd7b6c5c85c193081786bfa1fa55f4cae13a3e5efcf2a9023e1e42391516.

Both statement/proof hashes match BINDING_V1 exactly. A separate nominated author follow-through was then read in full:

- LEAD_FINITE_STEP_AND_FAMILY_BOUNDARY.md: abe7258ba26c9722947ad355ab630594f8c60b0b499b3859ed281b66acbeeb3c.

That follow-through is outside frozen V1 and outside any future service acceptance of V1. The parent subsequently mentioned a prospective two-seed V2; no unseen extension is assessed by this report.

## Exact reviewed theorem and hypotheses

For any fixed nonempty bounded smooth one-sided obstacle D with connected own exterior, at the original k>0, direction d and coefficient-one incident plane, let f be its full complex normalized far field. For the actual pair (D,D+a), the theorem proves a uniform-in-transverse-direction expansion at a=td:

E_ee(td) - E_d(td)/(2t) + 2π|f(d)|²/t² = O_D(t^-3).

For sufficiently large finite t, any axial translation criticality E_d(td)=0 implies E_ee(td)≤-π|f(d)|²/t²<0 for every unit e perpendicular to d. At complete two-wall shape stationarity, this is the actual full current-normal graph Hessian in direction (0,e·ν2). It excludes nonzero-residual complete second-order semistability in that stated longitudinal-translate subclass.

The seed is arbitrary within the original smooth physical class, including multiple material/wall components. The added restriction is the relation between the two geometries and the sufficiently large finite displacement. It is explicit, nonempty and independent of stationarity. There is no assertion that any full-wall stationary pair exists there. There is also no reduction from arbitrary pairs to this subclass.

## Independent reconstruction of the physical chain

### 1. Own-domain translation and full residual

For x in G_(D+a), x-a is in G_D. Therefore U_a(x)=exp(ikd·a)U_D(x-a) solves Helmholtz in exactly the correct own exterior, vanishes on all translated boundary components and has incident part exactly exp(ikd·x). Its outgoing part is the translated outgoing scattered solution. Uniqueness then gives the physical field, without continuation through either material body.

The far-zone phase is exp(ik(d-θ)·a), with the minus θ term from |rθ-a|=r-θ·a+O(r^-1). Thus the complete residual norm is exactly

E(a)=∫_(S²) |f(θ)|² [1-cos(k(d-θ)·a)] dθ.

Differentiation gives precisely the first and second translation derivatives in proof (2.3). It includes all angular content; no finite-mode or angular surrogate replaces the response.

Nonempty D implies f is not identically zero: Rellich plus connected-exterior continuation would otherwise give s=0, contradicting s=-p on the nonempty wall. Hence w=|f|² is positive on a nonempty spherical open set. If f_a=f, the continuous phase k(d-θ)·a is in 2πZ on that open set, so its tangential gradient vanishes there, forcing a=0. This proves the claimed nonzero residual for every nonzero displacement. A nonempty bounded D cannot be invariant under a nonzero translation, so distinctness is likewise exact.

### 2. Optical coefficient, orientation and 4π

The full Green representation uses the material-to-fluid normal:

f(d)=∫Γ [s ∂ν(conjugate p) - conjugate p ∂νs].

Since s=-p and |p|=1 on every wall, this equals ik∫Γ d·ν + ∫Γ conjugate s ∂νs. The first term is zero by the divergence theorem on the entire material. The own truncated fluid domain has inner normal -ν, so taking the imaginary part of its first Green identity yields

Im ∫Γ conjugate s ∂νs = Im ∫_(|x|=r) conjugate s ∂r s.

With s=exp(ikr)f/(4πr)+O(r^-2), the limit is k∫|f|²/(16π²). All signs and factors therefore agree:

Im f(d)=k||f||²/(16π²)>0.

In particular w(d)>0, without any assumption on f(-d), a normal trace q, symmetry, or a second incident measurement. This is the physical input that prevents the leading forward endpoint coefficient from vanishing.

### 3. Latitude endpoint regularity and constants

For θ=(1-u)d+sqrt(u(2-u))ηφ, surface measure is du dφ. The averages W and M_e are smooth at both poles because transverse odd Taylor monomials vanish after their angular averages, including the even weight (ηφ·e)². The remaining even powers are smooth powers of r²=u(2-u). The differentiated remainder argument is valid to arbitrary finite order since f, hence w, is smooth.

Uniformity over e follows either from the displayed three fixed quadratic angular averages or compactness of the transverse unit circle; it does not require rotational symmetry of D. In particular:

W0=2πw(d)>0, W2=2πw(-d)≥0,
V_e(0)=V_e(2)=0, V_e'(0)=W0, V_e'(2)=-W2.

I checked the π and 2π factors independently. Losing a factor two here would change the final bound; none is lost.

### 4. Exact integration by parts and backward cancellation

Writing A=uW and K=kt, direct repeated integration by parts gives

E_d(td)=-2W2 cos(2K)/t + r1,
r1=[A'(2)sin(2K)-∫A''sin(Ku)]/(kt²),

and

E_ee(td)=-(W2 cos(2K)+W0)/t² + r2,
r2=[-V_e''(2)sin(2K)+∫V_e'''sin(Ku)]/(kt³).

The lower endpoint sine terms are zero. I independently checked both remainder signs. Eliminating W2 cos(2K) gives exactly proof (5.4), with C_D=C1/2+C2. No division by W2 occurs. Consequently the backward-zero case is covered, rather than excluded by an unmentioned genericity assumption.

The chosen threshold t>2C_D/W0 yields the stated -W0/(2t²) bound. Increasing it beyond the d-projection width of D plus one gives disjoint compact closures and positive separation for every selected finite t. D remains fixed as t increases; no uniform fixed containing ball for the entire family is asserted.

### 5. Actual residual-generated adjoints and bilinear convention

The complete reciprocal kernel is K_j(θ,x)=∂ν U_j^(-θ)(x), and F_jb=∫Γj bK_j with no conjugation. The testing total field

Z_j=∫_(S²) U_j^(-θ) conjugate R(θ)dθ

therefore has precisely incident field I_R, zero trace on its own entire wall, and outgoing scattered difference Z_j-I_R. It is not a free adjoint and Z_j itself is not asserted to be purely outgoing.

With the complex Hilbert inner product linear in its first argument, differentiating E=||R||²/2 gives Re∫R' conjugate R. The first Euler boundary data -h_jq_j then give exactly

DE[h1,h2]=-∫Γ1 h1 Re(q1ζ1)+∫Γ2 h2 Re(q2ζ2).

The opposite sign for the second obstacle is correct. Smooth real test functions on every component imply equivalence with the complete wall stationarity conditions. No q or ζ division is used, including at their zeros.

### 6. Full Hessian transfer and genuine local descent

A rigid translation velocity e has whole-wall normal component e·ν2. Its tangential part is first-order reparametrization. Thus true complete wall stationarity implies axial translation criticality.

The translated surface is representable as a smooth graph g_s over the complete current wall for sufficiently small s. Projection along the current normal fibers is a local diffeomorphism at zero, and compactness/tubular injectivity gives the global small-s graph on all components. Its first derivative is h=e·ν2, but its acceleration a_e generally is not zero.

The proof retains the exact chain-rule term:

d²E(D1,D2+se)/ds² = D²E_graph[(0,h),(0,h)] + DE_graph[(0,a_e)].

Only complete stationarity removes the last term. Merely axial or three-dimensional translation criticality would not suffice for that removal. The proof makes no such substitution.

The directly differentiated complete E includes both ||J h||² and the residual-weighted second response. Thus the negative value is not obtained by discarding the positive first-response term, the DtN radiation, the other components, or an adjoint variation. A single allowed negative direction suffices to refute nonnegativity of the full paired Hessian, even though that direction moves only the second wall. It is not necessary to prove the entire finite-direction matrix negative.

C² dependence then gives genuine decrease for both small nonzero signs in the affine current-normal family. Ambient diffeomorphisms preserve connected own exteriors and all components; the initial positive separation persists for sufficiently small parameter. The proof claims only this local finite decrease. Independently, any translation-local minimum at td would have E_d=0 and a nonnegative translation Hessian, contradicting the computed transverse sign, even without full wall stationarity.

## Complete retained analytic foundation audit

I reconstructed the whole appended C090 proof, not merely the existence/shape-derivative statements it summarizes.

| Dependency | Independent check and use in V1 |
|---|---|
| Complete safe tubular neighborhood | The extension Tg-Id is linear in g and C1-small; the global Lipschitz lower bound and proper local diffeomorphism argument preserve the complete physical geometry. Uniform reach follows from local C2 graphs plus compact separated chart pairs. |
| Uniform traces/lifts | Two-dimensional fractional H1/2 changes of variables have the stated surface Jacobians and comparable distances; the Fourier collar lift has the correct H1/2-to-H1 order. |
| Exact spherical outgoing DtN | The Hankel Wronskian gives Im T_l=1/(kR²|h_l(kR)|²)>0. The factored polynomial B_l tends to exp(-iz), giving T_l=-(l+1)/R+O(l^-1). No spherical modes are truncated. |
| Complete outgoing inverse | The coercive reference form plus compact perturbation is Fredholm of index zero. Positive outgoing flux kills every outer trace coefficient in the kernel. Constant-coefficient unique continuation in the connected own exterior then yields injectivity. No material interior eigenvalue exclusion is inserted. |
| Actual plane forcing | ∂r p-Tp remains on the fixed artificial sphere. It is not replaced by a homogeneous total-field radiation condition. |
| Pulled inverse and finite regularity | The transformed coefficients and Neumann-series inverse estimate are valid in the stated small C1 neighborhood. The local H4 difference-quotient argument requires only the stated finite coefficient derivatives; trace/embedding suffices for C1 q and K. |
| Parameter dependence | Smooth coefficient/inverse differentiation and the fixed outgoing spherical extension provide the C² response needed for the main graph and rigid paths. The proof does not assert a rough-obstacle shape theorem. |
| DtN normal orientation | The weak definition has a minus sign on the inner boundary because the fluid-domain normal is -ν. The resulting operator is the complete physical material-outward DtN. |
| Reciprocal kernel | The outgoing-outgoing bilinear Wronskian at infinity vanishes; adding the scattered testing field yields F b=∫b ∂ν U^(-θ). Conjugation is added only when passing to the Hermitian target norm. |
| Moving second trace | Differentiating U=0 twice retains V tangential terms and acceleration. U_νν=-Hq, D²U(τ,τ)=q II(τ,τ) and the mixed derivative sign are consistent. The translation and tangential-reparametrization checks confirm the signs. |
| Density and critical estimate | The surface area factor stays inside the pulled divergence. The H1/2 multiplier estimate has an integrable |x-y|^-1 lower kernel in surface dimension two. The retained quadratic bound is a forward bound, never a signed target Hessian or control inverse. |
| Actual Taylor integration | The finite-parameter fundamental theorem yields the cited remainder. Its scope is local and does not supply cumulative reachability. |

I found no carrying analytic gap in these arguments. The uniform critical-norm theorem is stronger than what the new sign calculation needs, but its inclusion does not grant a hidden signed-Hessian or inverse-control premise. Elementary functional analysis, smooth geometry, integration by parts and unique continuation are used in their standard stated settings; no unavailable specialized paper theorem supplies a missing step.

## Separate audit of the nominated finite-step/family-boundary file

This part is author research outside V1. Its stated conclusions are also supported.

For the third derivative along td+se, the actual complete phase is exp(iktu)exp(-iks θ·e). The amplitude G contains (θ·e)^3. Near a pole this is r³ times an odd angular factor; its constant coefficient averages to zero. The first possible nonzero averaged term has degree four, hence G=O(r^4)=O(u²) near u=0 and O((2-u)²) near u=2. Smoothness and uniformity in bounded s and unit e justify G=G'=0 at both endpoints and a finite uniform third-derivative bound.

Three integrations by parts cancel the k³ against (kt)^3 and give exactly the stated C3/t³ bound. The Taylor remainder coefficient is C3|s|³/(6t³). With E_ee≤-W0/(2t²), t≥4C3s0/(3W0) leaves at least W0s²/(8t²) decrease after choosing the physical sign to make the actual linear term nonpositive. Under complete stationarity both signs work. The entire finite path is an exact translated physical solve, not a Taylor surrogate for the field. Transverse displacement preserves the chosen axial separation.

When W2>0, the leading axial derivative has alternating signs at sufficiently large cosine extrema because its remainder is O(t^-2), so there are unboundedly many actual axial critical t by continuity. These are not claimed to be full-wall stationary. When W2=0 no existence claim is made.

For arbitrary translation a=rv, averaging about v and using compactness of rotations gives the required uniform C1 latitude bounds. One integration by parts proves |H(a)|≤Cfar/r. The protected translation family consequently has E≥N/2 at large radius, while continuity and the exact nonzero-residual argument give a positive minimum on each compact annulus δ≤|a|≤R.

The claimed Hausdorff identity for a nonempty compact K is correct: d_H(K,K+a)≤|a| by translation; if x maximizes x·v for v=a/|a|, then y=x+a satisfies (y-z)·v≥|a| for every z in K, so dist(y,K)≥|a|. Hence any translation-only sequence with E(a_n)→0 has a_n→0. This is a family endpoint boundary, not a statement about arbitrary shape sequences.

The sentence about unchanged intrinsic outgoing inverse is valid under the natural translation pullbacks of the complete own-exterior operators. It should not be read as invariance of a particular fixed artificial-sphere variational inverse while the obstacle moves outside that sphere. No such interpretation is needed or used in the finite-step or endpoint proof.

## Hostile tests, actual computations and limits

- Backward zero: no division or omitted assumption; covered.
- Diagonal: direct complete E'' at a=0 is positive for any nonzero translation direction, consistently outside the large-t sign claim.
- Common translation: both far fields acquire the same unit angular factor, preserving E. The negative directions move only the second obstacle; no symmetry contradiction.
- Disconnected walls and q zeros: every field/map uses the whole own domain, and no division by q is made.
- General vs finite stationarity: full wall stationarity is not inferred from any finite collection of translation criticality conditions.
- Existence: no nonzero full-wall stationary point is constructed or claimed.
- Original target: an R=0 distinct pair outside the translate subclass remains entirely untouched.
- No higher theorem is inferred from the old C090/C091 acceptance labels. Literature-wide priority and complete historical novelty are not certified by this review.

A supplemental script CHECK_ALGEBRA.py failed immediately because sympy is absent in the authorized interpreter. The exact traceback is retained in CHECK_ALGEBRA.log; no installation or runtime change was attempted. A separate standard-library rational algebra checker then passed 18 exact polynomial identities checking the endpoint/IBP cancellation signs. Its source and actual output are preserved as CHECK_ALGEBRA_STDLIB.py/.log. Those finite polynomial checks are explicitly auxiliary; the all-smooth statement rests on the independent analytic integrations above, not a finite test family.

Actual native theorem search was performed and its full exposed result saved. Its related translation hit is a two-dimensional acoustic-elastic theorem, so it was not imported into this three-dimensional sound-soft proof. Web fallback located the primary [Colton–Coyle–Monk survey](https://epubs.siam.org/doi/10.1137/S0036144500367337), used only as bibliographic context. No new paper theorem is relied upon; exact normalization and all bearing signs were checked directly. Raw search output is preserved.

No verifier, model helper, descendant, Git/Goal/service/config mutation, package installation, external runtime inspection, numerical scattering or floating optimization was run. No repair bearing on the theorem was originated by this reviewer.

## First unsupported line and scope decision

Within frozen V1's precise scoped theorem: no unsupported or false implication found.

Within the separately hashed finite-step/family-boundary argument: no unsupported or false implication found. Its future acceptance cannot be inherited from V1 service verification.

The first open arrow for the original research objective is: obtain a physically justified signed instability or P exclusion for arbitrary genuinely different pairs beyond the proved subclass, while retaining the original plane and their actual complete residual-generated own-exterior fields. No implication from stationarity to translate geometry has been supplied, and neither this scoped S exclusion nor the translation family floor supplies original uniqueness.

Recommended handling: retain V1 as a sound scoped candidate for the root's independent verification gate; retain the follow-through separately as audited author work; keep the original alternative A/B UNRESOLVED. Any later V2 must receive its own frozen-input audit.

