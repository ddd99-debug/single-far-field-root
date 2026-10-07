# V2: Lowest postrotation flux on the complete component-level return space

Status: AUTHOR_RESEARCH. This is the lead-requested bounded follow-through after the initial B1 proof and PHASE_SENSITIVE_RETURN.md were frozen. Initially read in full: B2/STATEMENT.md, B2/PROOF.md, B2/HOSTILE_TESTS_AND_RETURN.md; then used the released STRATEGY/CONCENTRATION_COMPARISON.md only as a scoped task packet. Before this version was frozen, read B2/STATEMENT_V2.md, B2/PROOF_V2.md and B2/REPAIR_NOTE_V2.md in full. Only B2 V2 is a current dependency. Earlier B1 versions FIXED_GEOMETRY_RETURN_V1.md and FIXED_GEOMETRY_RETURN.md are preserved. This V2 repairs the finite-basis target-membership gap identified independently by the lead and PHYSICS; the infinite-hierarchy theorem for arbitrary analytic targets is unchanged. No author-level result is relabeled independently verified.

## 1. Exact fixed-geometry object and dependency boundary

Fix an actual admissible geometry D with m connected material components D_j and connected exterior G, together with the original k>0,d and p=exp(ikd·x). For λ∈C^m, let w_λ be the unique outgoing scalar Helmholtz field on G with the complete boundary value λ_jp on every part of ∂D_j. Define

q_λ=(∂ν−ikν·d)w_λ,
A_λ=w_λ^∞.

The B2 kernel result used here, with its full assumptions, is:

  for B_dq=T(νq)−∇Γq+Hνq+ikdq on the complete C∞ wall of a bounded nonempty obstacle with connected exterior, λ↦q_λ is a linear isomorphism C^m→ker B_d; its returned outgoing vector is (∇−ikd)w_λ. Original unit-plane sound softness is exactly λ*=(-1,...,-1).

Source identifier: local paper_id=C087-B2-static-return-V2, theorem=STATEMENT_V2 items 1–2, complete proof=B2/PROOF_V2 §§1–4. It is an author proof, not a fresh-service premise. Its topology repair uses a globally curl-free zero extension; its proof was read rather than inferred from a verdict. The calculations below can also be read directly for the explicitly defined family w_λ, without needing the converse kernel classification. V2 binds every pair compact-support conclusion to exact equality on the unbounded common exterior; a shared 1+O(1/r) asymptotic alone is insufficient. The present section 6 also expressly imposes the original same-data hypothesis where used.

The existing exterior Dirichlet solvability and outgoing uniqueness assumptions are stated and reconstructed in B2/PROOF_V2 §1, read in full. No interior nonresonance or simple exterior topology is imposed. The flux convention, far-field analyticity, Rellich step and hierarchy reconstruction are expanded independently in section 9 below.

## 2. Lowest nonaxial full-wall functional: exact matrix reduction

Let q^(j)=q_(e_j), w^(j)=w_(e_j), a_j=A_(e_j) for the standard coordinate vectors in C^m. Thus

q_λ=Σλ_jq^(j), w_λ=Σλ_jw^(j), A_λ=Σλ_ja_j.

For a real constant b define β=b·ν and

F_b(q)=βq,
G_b(q)=b_T·∇Γq−Hβq−ik(b·d)q.

These are the full trace and normal trace of T_bw_λ, even when λ has unequal levels. To see why no zero-wall premise is smuggled in, use w_λ=λ_jp tangentially on each component: (∇−ikd)w_λ has normal trace νq. The gauge equation for w_λ/p, whose tangential trace is constant, yields exactly G_b above. This is B2/PROOF_V2 §2, or follows by direct tangential differentiation and the wall Helmholtz equation.

For X=a×x with a arbitrary, put X_n=X·ν and X_T=X−X_nν. With S(t)=∂tν, set

F_ab(q)=X_nG_b(q)+X_T·∇ΓF_b(q),

G_ab(q)=X_n[-HG_b(q)−ΔΓF_b(q)−k²F_b(q)]
         +X_T·∇ΓG_b(q)
         +[(a×ν)−S(X_T)]·∇ΓF_b(q).              (2.1)

These are exactly the two traces of R_aT_bw_λ. All curvature and source terms are retained. Define the geometry-dependent complex m×m matrix

M_(e;a,b)[j,l]
 =(1/(2i))∫Γ[conj(F_e(q^(j)))G_ab(q^(l))
             −F_ab(q^(l))conj(G_e(q^(j)))]dS.     (2.2)

The lowest phase-sensitive wall functional on the entire B2 kernel is therefore

K_D(e;a,b;λ)=λ* M_(e;a,b) λ.                    (2.3)

Outgoing Green flux proves, with no restriction on λ,

M_(e;a,b)[j,l]
 =k³∫S² m_e conjugate(a_j)R_a^S(m_ba_l)dθ,      (2.4)

where m_b=b·(θ−d). This is the requested complete lowest-order reduction, not a list of higher operators.

There are two distinct residuals:

* The same-domain Cauchy residual T F_ab(q_λ)−G_ab(q_λ) is identically zero for every λ, since R_aT_bw_λ is already an actual outgoing field on G.
* The data-fitting residual λ*M_(e;a,b)λ−K_measured(e;a,b) need not be zero. Equation (2.4) alone does not set it to zero: its right side contains the candidate A_λ, not automatically the measured f.

Thus adding the homogeneous Cauchy identity cannot select physical levels, while imposing actual measured values can constrain them. A single chosen matrix is not claimed sufficient for arbitrary m.

## 3. Forward linear datum as a complete-wall row

The exact scalar return has the single-layer representation

w_λ=−S_kq_λ in G,
A_λ(θ)=−(1/(4π))∫Γexp(−ikθ·x)q_λ(x)dS.         (3.1)

To verify this representation for unequal levels, extend w_λ into D_j as λ_jp. This is a declared mathematical continuation of the auxiliary return, not the original physical field inside a solid. The trace is continuous, its normal derivative jump is q_λ, and therefore its whole-space Helmholtz source is q_λδΓ. Subtracting −S_kq_λ leaves an entire outgoing homogeneous field, which is zero. This proves (3.1) directly with all component sources retained.

Define the row

ℓ_j=a_j(d)=−(1/(4π))∫Γconj(p)q^(j)dS.

Then the measured forward condition is the linear equation

ℓ·λ=f_measured(d).                              (3.2)

It is already contained in the original full complex measurement. It is not a new incidence or an additional observation assumption.

## 4. Fixed-geometry determination including the global phase

### Claim

On this fixed D, let f be a nonzero analytic target far field with f(d)≠0. There is at most one λ whose complete phase-sensitive hierarchy from PHASE_SENSITIVE_RETURN.md agrees with that of f and whose forward value (3.2) agrees with f(d). If f is the actual original unit-plane response of this same D, that unique λ is λ*=(-1,...,-1).

### Proof

First the linear map L_D:λ↦A_λ is injective. If A_λ=0, outgoing uniqueness gives w_λ=0 on connected G. Its complete trace λ_jp then vanishes, and p never vanishes, so every λ_j=0. In particular the a_j are linearly independent analytic functions.

By the explicit hierarchy reconstruction in PHASE_SENSITIVE_RETURN §5, equal complete constant-coefficient and postrotation Gram values give A_λ=c f for a constant |c|=1. This argument uses the measured values, not the automatic Cauchy identities. The forward equation gives c f(d)=f(d), so c=1. Therefore A_λ=f. Injectivity of L_D gives uniqueness of λ.

For the actual same-geometry physical target, λ*=(-1,...,-1) is already a solution by definition. The optical theorem gives Im f(d)=k∫|f|²/(4π)>0, so the nonzero-forward condition holds, and uniqueness forces λ=λ*. QED.

This is a fixed-geometry return. The target f may come from an unknown different obstacle, in which case the claim says at most one λ fits on a given candidate D; it does not say a fit exists or that any fitting λ must equal (-1,...,-1). The latter equality remains the candidate's original sound-soft normalization check.

### Finite-dimensional consequence ONLY within the fixed response span

At fixed D every real or imaginary hierarchy entry is a Hermitian quadratic form in λ, by splitting matrices such as (2.2) into Hermitian real/imaginary parts. Their real linear span has dimension at most m². Choose a basis from those actual forms. If BOTH compared responses belong to the fixed space V_D=L_D(C^m), equality of this finite basis of quadratic values implies equality of their entire hierarchy, because the linear relations hold on that same response space. Together with their equal nonzero forward value, it therefore proves equality of the two coefficient vectors. In particular this applies to comparison with the actual original physical target of this same D.

For an arbitrary analytic target f not already known to belong to V_D, those geometry-specific linear relations need not hold among the target observables. Finite basis agreement with that target therefore neither certifies full hierarchy agreement nor establishes a complete fit. It yields only at most one candidate coefficient vector when combined with a nonzero forward anchor; the remaining target observables still need checking. The section 4 claim for an arbitrary analytic target uses the ENTIRE hierarchy.

This is only a geometry-dependent finite-dimensional algebraic reduction for two responses in the same fixed span, after D and its complete response basis are fixed. It gives no uniform differential-order bound, no stability estimate, and no replacement of the original complete far-field requirement by a finite-mode fit on unknown geometry. No finite truncation is used in the full reconstruction proof.

## 5. Exact hostile tests on the complete kernel

### Physical translated-ball test of the rejected arbitrary-target finite reduction

Take m=1 and an actual ball D. Let a=f_D be its original unit-plane response. Every candidate Hermitian quadratic form on its one-dimensional response span is a real multiple of |λ|². Choose the strictly positive form H(T_e,T_e)=k³∫[e·(θ-d)]²|A_λ|², for a unit e perpendicular to d, as a basis of that one-dimensional real space. Its positivity follows because a is nonzero analytic and the polynomial weight cannot vanish on an open patch.

Now use the actual physical target from the axial translate D_h=D+t d, t nonzero. Its far field is f_h=exp(ikt(1-θ·d))a. Hence the candidate physical coefficient λ=-1 on the original D and the external target f_h have the same chosen finite basis value and the same nonzero forward value, f_h(d)=a(d). Nevertheless PHASE_SENSITIVE_RETURN equation (4.3), rederived by substitution of this explicit translation phase, gives

K_Dh(e;d×e,d)-K_D(e;d×e,d)
 =-i k⁴t∫(e·θ)²(1-d·θ)|a(θ)|² ≠ 0.

Thus the finite chosen basis plus forward anchor fails to certify all hierarchy values for a target from a different geometry. This is an exact physical test, retaining the original coefficient-one plane, all modes and both true complete walls. It is not an original same-full-data counterpair: the full complex responses and the displayed mixed observable differ. In fact f_h is outside V_D, since its nonconstant translation phase cannot equal a constant on an open set where a is nonzero. This is the exact missing hypothesis repaired in the preceding subsection.

An independent analytic-target version is also explicit. Put W=|θ-d|², I_n=∫W^n|a|²>0 and f=(1-2(I_2/I_3)W)a. Then f(d)=a(d) and ∫W|f|²=I_1 exactly, but f is not a constant phase multiple of a; hence its complete hierarchy differs. This auxiliary analytic target is not asserted physically realizable. It isolates the same failure without using translated geometry.

### Unequal levels on B2's two-component geometry

Use exactly the B2 geometry D=B_(1/k)(0)∪B_(1/k)((4/k)e), e⊥d. Its auxiliary λ=(-1,0) satisfies every homogeneous differential Cauchy identity and (2.4). The physical original response of this same union has λ*=(-1,-1).

The two cannot have identical complete enlarged Gram data. If they did, section 4's projective step and injectivity would give (-1,0)=c(-1,-1) for |c|=1, which is impossible. Thus at least one measured hierarchy value differs, even though each candidate's identity residual is zero. No particular lowest-order matrix is claimed to distinguish this pair without calculation; the contradiction is for the proved complete data collection.

### Global phase on one component

For m=1, all homogeneous flux values scale by |λ|². Relative to the physical λ*=-1, any λ=-c with |c|=1 has the same complete homogeneous Gram hierarchy. It is a valid B2 kernel member, but U=p+w_λ has trace (1-c)p and is not physical sound soft unless c=1. The nonzero measured forward value forces c=1 exactly. Hence the linear anchor is necessary even on a connected obstacle.

The scalar optical theorem alone does not replace that measured complex anchor: PHASE_SENSITIVE_RETURN §8 shows its two algebraic phase choices when Re f(d)≠0. In the unequal-level kernel the original optical theorem is not an automatic physical identity at all, because U fails the complete zero-wall condition.

### Why a zero forward anchor cannot be claimed to work on all kernel members

For m≥2, the nonzero row ℓ has a nontrivial kernel. It is nonzero because its value at λ*=(-1,...,-1) is the nonzero physical forward amplitude. Choose λ0≠0 with ℓ·λ0=0. For m=2 one exact choice is (ℓ_2,−ℓ_1), and the general case is elementary linear algebra. Then λ0 and exp(iα)λ0 have the same full homogeneous Gram hierarchy and the same zero forward value for every α, despite being distinct return fields for nontrivial phase.

This is an exact auxiliary boundary-return test, not an original obstacle pair. It shows why the nonzero-forward hypothesis in section 4 is necessary. The original physical target satisfies it by the optical theorem.

## 6. Explicit lowest-order pair residual and the terminal boundary

Now let D^(1),D^(2) be two independent admissible candidate geometries, with their own kernels, bases and maps L_D1,L_D2. Let their returned outgoing far fields be f1,f2 and δf=f1−f2. For the lowest mixed observable,

K_1−K_2
=k³∫ m_e[conj(δf)R_a^S(m_b f1)
          +conj(f2)R_a^S(m_b δf)]dθ.            (6.1)

This is an exact factorization, obtained by adding and subtracting conj(f2)R_a^S(m_b f1). In wall-source terms set

μ=q1δΓ1−q2δΓ2.

Equation (3.1) gives δf(θ)=−(1/(4π)) μhat(kθ). Thus (6.1) is forced to vanish by the original full-complex same-data condition. It contains no leftover same-data pair residual after all terms are retained. It does not imply μ=0 or support coincidence.

For an original hypothetical pair, the two physical vectors are separately λ1*=(-1,...,-1) and λ2*=(-1,...,-1), with potentially different dimensions. The fixed-geometry theorem recovers each vector on its own geometry. What is left is exactly

L_D1(λ1*)=L_D2(λ2*)  ⇒  D1=D2.                 (6.2)

Injectivity of each individual L_D does not imply (6.2). They are different maps on different domains. Rellich identifies w1,w2 only on the unbounded common exterior; it does not supply w2 on the whole true exterior of D1, nor identify the two hidden-fluid fields. There is no common complete wall on which the fixed-geometry zero-trace proof can be repeated.

The compact source and the differentiated interface layer remain exactly those in PHASE_SENSITIVE_RETURN §9 and B2/PROOF_V2 §6. Compactness here uses exact same-data equality on the unbounded common exterior, which contains the exterior of a common enclosing ball. In particular no part of this finite-dimensional return removes any original wall load or turns the source difference into a homogeneous cavity mode.

## 7. Result and exactly one open physical arrow

The measured phase-sensitive values plus the nonzero measured forward datum determine the B2 levels on a FIXED geometry; the full source-preserving lowest functional has been reduced explicitly to a quadratic matrix form. The unequal-level and zero-forward tests were executed analytically on the complete return space. Across unknown geometries the same lowest residual factors entirely through the already vanishing characteristic Fourier trace of the signed wall source, so no new pair-specific coercive remainder survives.

First open arrow: prove injectivity of the joint physical map D↦L_D(-1,...,-1) using a new source-support or geometric comparison that does not already assume complete common-domain continuation.

Original status remains UNRESOLVED. This packet does not recommend generating more automatic differential identities as the next step.

## 8. Reproducibility and source scope

Reproduce (2.2)–(2.4) by substituting q_λ=Σλ_jq^(j) in the complete trace formula (2.1) and applying Hermitian Green flux. Reproduce (3.1) by the continuous piecewise extension and its normal jump. The fixed-geometry uniqueness then uses only outgoing uniqueness, the already written hierarchy phase-reconstruction proof, and the nonzero measured forward scalar. Reproduce (6.1) by one exact expansion; no numerical field evaluation is required.

The targeted native theorem query for this fixed-geometry return was actually run; its raw output is search_fixed_geometry_raw.json and its unrelated results are not used. The explicit B2 dependency above was read with its complete proof and remains author-level. No extra incidence, physical point source, full response operator measurement, numerical equality, or verifier result is assumed.

## 9. Complete analytic carrying steps for the phase reconstruction

This section makes the Green convention and analytic assumptions explicit so the fixed-geometry claim does not rest on an inferred review verdict. Exterior Dirichlet existence for smooth data is the precisely scoped input in B2/PROOF_V2 section 1. Its complete Fredholm/combined-potential proof segment was read. The remaining steps needed here are as follows.

**Outgoing uniqueness and entire-field uniqueness.** Outside an enclosing sphere, expand a smooth outgoing Helmholtz solution in the complete orthonormal spherical harmonics. Each radial coefficient solves the spherical Bessel equation; the outgoing condition selects a multiple of h_l^(1)(kr). Its far-field coefficient is that multiple times the nonzero constant (-i)^(l+1)/k. Thus zero far field implies every outgoing spherical coefficient is zero outside the sphere. Interior elliptic unique continuation in a connected exterior makes the solution zero there. For an entire outgoing solution, Green's first identity on a ball has real volume integral and hence zero imaginary spherical flux. Its outgoing limit is k times the squared far-field norm. The preceding zero-far-field argument and unique continuation make the entire field zero. For Helmholtz this continuation is analytic continuation: solutions are real analytic, as also follows locally from the harmonic lift u(x)exp(kt) in four variables and the analytic mean-value expansion for harmonic functions.

**Representation and analytic far fields.** The continuous extension in section 3 has complete distributional source q_λδΓ. Since (Δ+k²)Φ_k=-δ_0, the field -S_kq_λ has the same source and is outgoing outside a ball. Their difference is an entire outgoing homogeneous solution, hence zero by the preceding argument. Expanding its explicit integral gives

w_λ(rθ)=exp(ikr)A_λ(θ)/r+O(r^-2),
A_λ(θ)=-(1/(4π))∫Γexp(-ikθ·y)q_λ(y)dS_y.

The expansion and all fixed finite-order radial/angular derivatives are uniform on the sphere: y ranges over a fixed compact set, and the outgoing kernel has a uniformly differentiable expansion for r>2 supΓ|y|. Moreover the same integral with θ replaced by z∈C³ is entire in z, since its exponential power series and all derivatives converge uniformly on compact complex sets. Its restriction to the real analytic connected sphere is therefore real analytic. For the physical unit-plane field, A=f is nonzero: zero far field would make s zero in G, contradicting the complete trace s=-p. For nonzero λ the same argument shows A_λ is nonzero, since λ_jp cannot vanish on every component.

**Green sign and normalization.** For any two outgoing Helmholtz fields a,b on the same true G, apply the second Green identity to conjugate(a),b on B_R\cl(D). The domain's outward inner normal is -ν; hence

∫Γ[conjugate(a)∂νb-b∂νconjugate(a)]
 =∫S_R[conjugate(a)∂rb-b∂rconjugate(a)].

With a=exp(ikr)a∞/r+O(r^-2) and b likewise, the right side tends to 2ik∫conjugate(a∞)b∞. Division by 2i gives BΓ(a,b)=k∫conjugate(a∞)b∞, exactly the convention of (2.2)–(2.4). Both complete wall traces are required. Applying this to a=b=s with s=-p and ∂νs=q-ik(d·ν)p proves k∫|f|²=4π Im f(d), because ∫Γd·ν=0 on every complete closed material boundary. This proves the nonzero physical forward anchor.

**Complete hierarchy and its reconstruction.** Let I_d consist of complex polynomials P in three variables satisfying P(ikd)=0. For the original U, P(∂)U=P(∂)s is outgoing. For auxiliary w_λ use P(∂)w_λ. If A denotes either outgoing far field, the exact Gram observables are

H_A(P,Q)=k∫conjugate(P(ikθ))Q(ikθ)|A|²,
J_A(P,Q;a)=k∫conjugate(P(ikθ))conjugate(A)R_a^S[Q(ikθ)A].

They are computed from complete boundary traces of the displayed outgoing fields by the Green identity; none is another illumination. The source integral just proved justifies every fixed finite-order differentiated expansion. Rotations are purely angular and preserve radiation. The lowest H/J entries reproduce (2.4).

Suppose two analytic nonzero A,B have identical H and J for every P,Q∈I_d and a in a Cartesian basis. Put P_j(ζ)=ζ_j-ikd_j and Q_j=P_j r for arbitrary complex polynomial r. Sum the H differences over j; after removing the positive constant k³ this yields

∫|θ-d|² r(ikθ)(|A|²-|B|²)=0.

Restrictions of polynomials are dense in continuous functions on S²: they contain every spherical harmonic, whose complete span is dense (equivalently use the polynomial algebra's separation of points and constant function). Thus the continuous weighted difference vanishes; continuity across θ=d gives |A|²=|B|² everywhere. This is a full moment argument, not finite truncation.

In each J subtract the now known intensity term k∫conjugate(P)(R_a^S Q)|A|². The remainder is k∫conjugate(P)Q conjugate(A)R_a^S A. The same P_j,Q_j choice and density argument gives conjugate(A)R_a^S A=conjugate(B)R_a^S B at every θ. On a connected open patch where A≠0, put g=B/A. Equal moduli imply |g|=1; equality of the latter expressions gives |A|² conjugate(g)R_a^S g=0. The three rotational vector fields span each tangent plane, so g is constant, say c, on that patch and |c|=1. The real analytic identity principle on the connected sphere extends B=cA everywhere, including its nodal set. The measured nonzero value at d fixes c=1, and fixed-geometry outgoing uniqueness then fixes λ as in section 4.

Every use of analyticity here is on the sphere or within a single connected true exterior. It supplies no continuation across an unknown second obstacle and no missing pair-support comparison.
