# M87 independent verification

Terminal verdict: **PROVED**

Native verification verdict: `correct`. This verdict is scoped to the complete combined supporting theorem supplied for this run; it does not adjudicate the original unrestricted inverse-obstacle problem.

Run: `20260909T153004Z_0cf835eb36c9`  
RH_MODE: `AUDIT_RH`  
Visibility: supplied complete statement, proof and accompanying source/notes packet, verifier-local contract/tools, and fresh primary-source retrieval only. Prior PASS labels, other runs, canonical control state and author workspaces were not mathematical evidence.

## Statement and hypotheses

For nonempty bounded one-sided C∞ sound-soft open D⊂R³ with connected exterior, fixed k>0 and d∈S², coefficient-one incident exp(ik x·d), and full complex far field F, all four Part A conditions are equivalent for real X(x)=ω×x+b with ω×d=0. The data generator is LωF+ik(b·η−b·d)F. Its continuous stabilizer space has real dimension at most one; a nonzero generator is a zero-pitch rotation about a unique line parallel to d.

For every nonzero C¹ complex F on S², A(F)=∫|F|²(I−ηηᵀ) is positive definite, v(F)=Im∫conjugate(F)∇SF is real, and c_k(F)=−A(F)^−1v(F)/k is scalar-invariant and equivariant under every orthogonal affine map with Rd=d. For physical F, the same-incidence equal-data rigid-orbit fibre is finite. An infinite stabilizer is the entire O(2) fixing c_k(F) and d, equals the geometric stabilizer, and gives one actual obstacle; otherwise the fibre size is [H_F:H_D].

All given hypotheses are retained. Nonemptiness excludes zero data and vacuous bounded-orbit arguments. Boundedness supplies compact source/boundary and excludes translations/screw pitch. One-sided smoothness supplies local trace/extension geometry and regularity. Connected exterior propagates vanishing. k>0 supports radiation, uniqueness and c_k. ω×d=0 or Rd=d preserves precisely the fixed incident direction. Full complex data preserve the phase needed by the conclusions. Connected D or connected boundary is never added.

## Dependencies

Part A uses standard direct sound-soft existence, Green representation, local boundary regularity, outgoing Rellich, analytic interior continuation and smooth ODE uniqueness/completeness. Their exact instantiations are recorded below. Part B depends on the Part A equivalence established earlier in this very submission, not an extra assumption of geometric symmetry. The remaining matrix, group and moment arguments were reconstructed algebraically.

## Sequential proof audit

Each numbered item below follows the supplied textual order. Its bullets record the individual checked deductions. No critical error or gap was found.

### 1. Input hypotheses and proof usability

- The proof is nonempty markdown and is audited in its supplied order, including appended comparison and countertest claims.
- Physical hypotheses frozen: R³; k>0; unit d; coefficient-one exp(ik x·d); full complex outgoing far field; nonempty bounded open one-sided C∞ obstacle; connected G=R³\closure D. Neither D nor ∂D must be connected.
- Killing parameters are real and satisfy ω×d=0. Part B algebra separately applies to arbitrary nonzero C¹ complex functions on S²; physical conclusions use the physical hypotheses and the jointly checked Part A.
- No uniqueness, arbitrary finite-symmetry converse, noncongruent-fibre finiteness, centroid/interiority, numerical or formal certification is among the targets.

### 2. Part A §1: physical field, full-boundary representation (1)

- A bounded one-sided smooth obstacle has compact smooth boundary, finite surface area, and a well-defined normal into G. Local Dirichlet regularity yields smooth exterior U and smooth q=∂νU on every component.
- For ν directed out of D, exterior Green representation is s=∫∂D(s ∂νΦ−Φ ∂νs). Substitute s=−p and ∂νs=q−∂νp on the boundary.
- For x∈G, Φ(x−·) and p both solve Helmholtz throughout D. Green's identity on D gives ∫∂D(Φ∂νp−p∂νΦ)=0, summed over components. Consequently s=−∫∂D Φq, with the asserted minus sign. No interior layer-operator invertibility is invoked.

### 3. Part A §1: exact kernel and differentiable expansion (2)-(3)

- Choose M bounding |y| and |z| sufficiently small that 1−2zη·y+z²|y|² stays uniformly positive for real z, η∈S² and y∈∂D. The square-root branch through 1 is smooth on that common neighborhood.
- Rationalization gives (σ−1)/z=(−2η·y+z|y|²)/(σ+1), including z=0. Thus all prescribed mixed z/angular derivatives of K are uniformly bounded on compact parameter neighborhoods.
- Bounded q and finite surface area justify differentiation under the integral to every order. For positive large r the kernel identity is exact, hence a(1/r,η), its smooth extension and F=a(0,η) are justified. Compact-source exponential also proves real analyticity of F.

### 4. Part A §1: Rellich, unique continuation, direct uniqueness and nonzero data

- The zero-far-field Rellich conclusion applies outside an enclosing ball to an outgoing homogeneous Helmholtz field. Analytic unique continuation extends vanishing through the connected open exterior G.
- For zero-Dirichlet outgoing differences, the imaginary boundary-flux Green identity gives k∫S²|F|²=0; k>0, Rellich and connectedness yield uniqueness. These are direct scattering statements only.
- U cannot vanish identically since s=O(1/r) uniformly and |p|=1. If F≡0, Rellich/UCP yield s=0 on G; trace p=0 on the nonempty boundary contradicts the nonvanishing plane wave.

### 5. Part A §2: incident annihilation and Helmholtz commutator (4)

- (ω×x)·d=x·(d×ω)=0, so X·∇p=ik(b·d)p. W=(X·∇−ikβ)s exactly, without residual incident term.
- Writing X_j=A_ji x_i+b_j, ΔX_j=0; the Hessian contraction 2Σij A_ji∂ij is zero because A is skew and the Hessian symmetric. Thus [Δ,X·∇]=0 and (Δ+k²)W=0 on G regardless of flow invariance.

### 6. Part A §2: exact outgoing coefficient (5)-(9)

- Ax=rω×η is tangential; polar differentiation yields X·∇=Lω+(b·η)∂r+r⁻¹b_T·∇S².
- From s=e^{ikr}r⁻¹a(z,η), ∂r s=e^{ikr}r⁻¹(ik a−z a−z²∂z a). Substitution gives every term of (6), including the minus sign of z²(b·η)∂z a.
- A_X is smooth up to z=0. Its leading value is T_XF. Direct radial differentiation gives (∂r−ik)W=e^{ikr}(−r⁻²A_X−r⁻³∂z A_X), uniformly O(r⁻²), hence genuine Sommerfeld radiation.
- Rellich and connectedness now give T_XF=0 ⇒ W=0 throughout G. Conversely W=0 forces its far-field coefficient to vanish. No differentiation of an uncontrolled asymptotic remainder occurs.

### 7. Part A §3: boundary Cauchy zero extension and dense nonzero q

- If q vanishes on a relatively open boundary patch, take a smaller smooth separating ball with all encountered boundary inside the patch; one-sidedness supplies nonempty D and G sides.
- Extend U by zero to the D side. Integration by parts against compactly supported tests has interface terms involving U and ∂νU, both zero. The extension therefore solves (Δ+k²)V=0 distributionally.
- Constant-coefficient elliptic regularity and analytic regularity apply to this locally bounded distribution, for real and imaginary parts. Vanishing on the D-side open set gives V=0 in the ball, then UCP in connected G contradicts nonzero U.
- Since q is continuous and its zero set has no relative interior, {q≠0} is open dense in the entire boundary. This includes all components and makes no measure-zero or pointwise-nonvanishing claim.

### 8. Part A §3: boundary trace implication (10)-(11)

- The smooth trace U=0 implies all tangential derivatives vanish; ∇U=qν and the boundary value of W is (X·ν)q.
- If W=0 on G, its smooth trace vanishes. Division is used only where q≠0, giving X·ν=0 there. Continuity and density then give tangency everywhere, including all nodes of q.

### 9. Part A §4: affine flow and complete boundary preservation (12)-(15)

- R_t=e^{tA} is orthogonal; a_t=∫0^tR_sb ds satisfies a'_t=R_tb=Aa_t+b, the affine group law and inverse identity, so φ_t is the complete ambient flow for every real t.
- A d=0 gives R_t d=d and a_t·d=tβ. No domain invariance has entered these identities.
- Tangency restricts X to a smooth vector field on compact ∂D. ODE continuation on a compact manifold makes its integral curves complete; ambient uniqueness identifies them with φ_t. Negative time supplies boundary equality.
- An orbit from D cannot hit its preserved boundary, since applying the inverse would place its initial point on that boundary. Continuity of the orbit implies it cannot leave D without such a hit. Applying inverse time gives φ_tD=D even if D is disconnected.

### 10. Part A §5: fixed-incidence covariance and reverse implication (16)-(20)

- For y=φ_−t x, y·d=x·d−tβ, so exp(iktβ)U_D(y) has exactly the original coefficient-one incident plane wave. Isometry preserves Helmholtz, zero trace and connected exterior.
- Transforming the compact layer source, or the exact expansion of §1, preserves radiation. Direct uniqueness identifies this field as U_{φ_tD}, with no inverse uniqueness assumption.
- |φ_−t(rη)|=|rη−a_t|=r−η·a_t+O(r⁻¹) and its direction is R_−tη+O(r⁻¹). These give exp(ik[tβ−a_t·η])F(R_−tη), including both phase signs.
- Differentiating at t=0 gives −LωF+ik(β−b·η)F=−T_XF. If φ_tD=D, uniqueness gives U_D(φ_t x)=exp(iktβ)U_D(x), whose derivative proves W=0. This closes the four-way equivalence.

### 11. Part A §5: integration of the infinitesimal data equation

- At ρ=R_−tη, dF(R_−tη)/dt=−LωF(ρ)=ik(b·ρ−β)F(ρ).
- The phase prefactor derivative is ik(β−a'_t·η) and a'_t·η=(R_tb)·η=b·ρ. Their sum is zero for every t, proving finite invariance, without inferring constancy from a derivative only at t=0.

### 12. Part A §6: translation/screw classification and centered phase (21)-(22)

- If ω=0 and b≠0, a point orbit x+tb is unbounded, incompatible with bounded nonempty invariant D. Independently, (b·η−b·d) cannot vanish on a nonempty sphere-open set unless b=0.
- For ω≠0, c=(ω×b)/|ω|² gives ω×c=−b_perp. Hence X=ω×(x−c)+b_parallel and φ_t x=c+R_t(x−c)+tb_parallel.
- The axial coordinate varies as t(b·e). Boundedness and nonemptiness force ω·b=0, leaving all rotations about c+Rω parallel to d. Transverse b is an axis displacement, not excluded.
- For any center of this axis, b=−ω×c and β=0. Lω exp(ikc·(η−d))=ik[b·η] times that phase, giving the asserted centered equation exactly.

### 13. Part A §6: one-dimensional real Killing stabilizer space

- The constraints ω×d=0 and T_XF=0 are real linear. Every nonzero member has ω=λd with λ≠0 by the translation exclusion.
- For two members, λ₀X−λX₀ has zero rotation and still annihilates F, so it is the zero translation. All nonzero members are scalar multiples, proving dimension≤1 and the unique continuous axis parallel to d.

### 14. Part A §7.1: cavity countertest and disconnected boundary scope

- The closed ball Q of radius 1/(4k) centered at (1/k,0,0) lies strictly inside B_{3/k}, since 1/k+1/(4k)<3/k. The shell with this removed cavity is bounded, nonempty and has two disjoint smooth one-sided boundary components.
- Its complement has Q and the unbounded outside-ball component. The ordinary ball field outside and U=0 in Q solve homogeneous Helmholtz and zero total boundary trace; in Q the scattered part is −p, with no infinity condition on this bounded component.
- Outer-ball direct rotational covariance makes the far field axisymmetric about e₃. Rotating around that axis moves the off-axis cavity, so the shell is not invariant. q=0 on the cavity component explicitly shows why connectedness was used. This is outside the admissible connected-exterior class.

### 15. Part A §7.2: translated-ball phase countertest

- For c=(a,0,0), d=ω=e₃, translation gives F_D=exp(−ikaη₁)F₀(η₃). Axial generator has b=(0,−a,0).
- Because L_e₃η₁=−η₂ and L_e₃η₃=0, L_e₃F_D=ikaη₂F_D; the b term is −ikaη₂F_D. They cancel. Omitting b or reversing the phase leaves a nonzero term on an open set, since F₀ is nonzero.

### 16. Part A §§7.3-7.4 and §8: limits and dependency boundary

- If ω×d≠0, the extra incident term ik(ω×x)·d p remains, so this outgoing argument does not apply. Equal modulus cannot replace full complex data because translation changes only the unit phase.
- Equality throughout an interval permits differentiation at zero and invokes the complete equivalence; isolated finite-time equality alone does not. Dense powers may instead provide a continuous symmetry by continuity.
- Identical F gives identical linear equations and therefore the same Killing stabilizers, but no identification of noncongruent obstacles follows. Trivial stabilizer and nonrigid families are expressly left open.
- Standard direct-PDE and ODE dependencies are identified rather than replaced by an author verdict. No analytic boundary, interior nonresonance, connected obstacle/boundary, or everywhere-nonzero q is introduced.

### 17. Part B §1: nonzero data, positive definiteness, scalar invariance

- Physical nonzero F and smoothness follow from the independently reconstructed Part A §1; C¹ nonzero sphere data suffice for the separate integral algebra.
- For every real z≠0, zᵀAz=∫|F|²(|z|²−(z·η)²). The second factor vanishes only at ±z/|z|, so a nonempty open set where F≠0 contains a positive-measure smaller set with both factors positive. Therefore A is positive definite.
- A is real symmetric and v is a real vector by componentwise imaginary part. Integrals are finite for C¹ data. A^-1 exists, and F↦αF scales A and v by |α|² for every α≠0, leaving c_k unchanged, without division by F.

### 18. Part B §2: exact orthogonal physical covariance and group action

- For all R∈O(3) with Rd=d, R⁻¹(x−a)·d=x·d−a·d. Multiplication of the pulled-back U by exp(ika·d) restores coefficient-one p, including det R=−1.
- Orthogonal isometry preserves the Laplacian, boundary condition and connected exterior; transforming the compact layer source proves outgoingness. Direct uniqueness identifies U_g with U_{gD}.
- The large-radius distance and direction expansions give the exact far-field coefficient exp(ik(a·d−a·η))F(R⁻¹η).
- For gh=(RS,Rb+a), the two phases in T_gT_h combine using (Rb)·d=b·d and b·R⁻¹η=(Rb)·η; the angular argument is (RS)⁻¹η. Hence this is an action on the same data space.

### 19. Part B §3: A, v and c transformations including reflections

- Under η=Rξ, Pη=RPξRᵀ, surface measure is unchanged, and |Q|=1. Thus A(T_gF)=RARᵀ.
- The ambient tangential chain rule is ∇S(F∘R⁻¹)(η)=R∇SF(ξ); ∇SQ=−ikQPηa. Both hold for all orthogonal R without a determinant sign.
- Multiplying Q[R∇SF−ikFPηa] by conjugate(QF) and taking imaginary parts gives R Im(conjugate(F)∇SF)−k|F|²Pηa. Integration yields v'=Rv−kA'a.
- Since (RARᵀ)⁻¹=RA⁻¹Rᵀ, c'=−A'⁻¹v'/k=Rc+a. Every data stabilizer therefore has a=c−Rc; no geometric location of c is implied.

### 20. Part B §4: stabilizer closedness and centered O(2) reduction

- The action law gives the subgroup property, and continuity in the parameters, using uniform continuity of F on compact S², gives continuity g↦T_gF in C(S²). Its level set at F is closed.
- The fixed point identity puts H_F inside L={x↦c+R(x−c):R∈O(3),Rd=d}. R acts identically on span(d) and orthogonally on d⊥, identifying L with O(2).
- The maps R↦(R,c−Rc) and projection back to R are continuous inverses, so K corresponding to H_F is genuinely closed and compact. No unqualified closed-projection argument is used.

### 21. Part B §4: elementary subgroup classification

- K_+=K∩SO(2) is a closed circle subgroup. Nonzero angles ε_n→0 and nearest integer multiples approximate any target angle to |ε_n|/2, hence closedness gives the full circle.
- If zero is isolated, an infinite subset would have an accumulation point by compactness; quotients of distinct nearby elements would contradict that isolation. Thus K_+ is finite.
- A nontrivial finite circle subgroup is cyclic via its least positive angle and division with remainder; the trivial group is the immediate order-one case.
- The determinant homomorphism has kernel K_+ and image of size at most two. Thus an infinite K is SO(2) or O(2), and a finite K is cyclic or dihedral (including trivial/degenerate cases).

### 22. Part B §5: infinite physical stabilizer and full O(2) strengthening

- Infinite H_F contains every centered rotation g_t about c+Rd. Smoothness of physical F permits differentiating its exact invariance. Generator ω=d and b=−d×c satisfies ω×d=0 and β=0; derivative is −T_XF.
- Part A, established before this section rather than assumed as geometric symmetry, gives invariance of D under the entire axial rotation group.
- For y=x−c, any R with Rd=d preserves z=y·d and r=|y−zd|. At r>0 its image lies on the same full circle orbit; at r=0 it fixes y. Therefore all of L preserve D, with inverse inclusion justified by the inverse motion.
- Covariance always gives H_D⊆H_F, while the fixed point identity gives H_F⊆L. The orbit argument gives L⊆H_D, proving L=H_D=H_F≅O(2). The strictly SO(2) abstract alternative cannot occur for this infinite physical stabilizer.

### 23. Part B §6: finite actual-obstacle fibre and excluded motions

- Covariance identifies the equal-data images exactly as {gD:g∈H_F}. For g₁,g₂∈H_F, equality of images is equivalent to g₂⁻¹g₁∈H_D, so the actual-image set is in bijection with left cosets gH_D. No normality is needed.
- In the infinite case H_D=H_F, giving a singleton. Otherwise H_F is finite and the number is the integer index [H_F:H_D].
- Every member fixes c. Nonzero translation and genuine nonzero-pitch screw have no fixed point, so are excluded. An irrational-angle rotation has dense powers in the circle, whose closure lies in closed H_F; the infinite-case conclusion then makes its image the same obstacle.
- A nonidentity determinant-positive member of finite K is a finite-order planar rotation, giving rotation about c+Rd. This neither constructs nor rules out finite-order counterpairs, reflections in finite groups, noncongruent pairs, or Rd≠d motions.

### 24. Part B §7: exact synthetic sign and moment checks; empty-data limit

- For F_a=exp(ik(a·d−a·η)), |F_a|²=1 and conjugate(F_a)∇SF_a=−ikPηa. Since ∫Pη=(8π/3)I, A=(8π/3)I, v=−k(8π/3)a, c_k=a for all three components.
- For F=1+itη₁, |F|²=1+t²η₁² and Im(conjugate(F)∇SF)=tPηe₁. Off-diagonal moments vanish by parity; the stated second/fourth moments give A11=(8π/3)(1+t²/5), A22=A33=(8π/3)(1+2t²/5), v=(8πt/3)e₁ and the displayed c_k.
- For F=η₁, the derivative product is real, so v=0, while A=diag(8π/15,16π/15,16π/15)>0. Zeros and missing global phase do not obstruct the definition.
- The synthetic functions are used only for algebra, not claimed physically realizable. Empty obstacle gives zero scattered data, distinguished from every nonempty member by the proved nonzero-data argument; c_k is undefined at zero.

### 25. Accompanying SOURCES.md, RESEARCH_NOTES.md, RESUME.md and fresh verification boundary

- All mathematical summaries in the notes and resume agree with the detailed Part A proof already checked; the older Part-A-only statement of non-overlap is provenance within the preserved appendices, not a denial that current Part B is supplied.
- The claims of prior author reading, file creation, checksums and tool nonuse are provenance statements, not premises for mathematical acceptance. This audit does not attest to unprovided historical artifact bytes.
- S1 explicitly confines Ha-Duong's group converse to all-incidence covariance; S2 explicitly confines the comparison paper to two dimensions and translation convention. Neither is used to infer the single-incidence or three-dimensional results without the supplied derivation.
- The complete combined dependency graph is acyclic: Part A proves continuous physical symmetry, Part B then derives the finite rigid-orbit theorem. The fresh strengthened infinite O(2) claim follows directly from B §5.
- External statement matches and instantiated standard facts are the next separate reference-validation stage.

## Reference checks

The two named papers were queried through `search_arxiv_theorems` first. S2 returned its exact Theorem 2.1; S1 did not match and was located through built-in web fallback. The combined PDE query also required web fallback. Nonmatches were inspected and rejected, not used as contrary mathematical evidence. Supplementary textbooks/lecture notes ground the explicitly named standard facts.

### SOURCES.md S1: Ha-Duong (1996), §§2-3, Eq. (12), Lemmas 2.1/3.1/3.2, Corollary 2.1 and Theorem 3.1

Required statement: T. Ha-Duong, An invariance theorem in acoustic scattering theory (1996), Theorem 3.1: Let O be a bounded sound-soft obstacle in R^3 with smooth boundary and connected exterior, and let a subgroup of O(3) act on space. The obstacle is invariant under the subgroup if and only if its acoustic far-field pattern satisfies u_infinity(R eta; R d)=u_infinity(eta;d) for every observation direction eta in S^2, every incident direction d in S^2, and every R in the subgroup at a fixed positive wave number. Corollary 2.1 is direct covariance; Lemma 3.1 uses vanishing total-field Cauchy data on a boundary patch and Lemma 3.2 uses all-incidence density.

Read the journal text in the cited author upload: R³, fixed k>0, bounded C² open obstacle, connected exterior, possibly disconnected obstacle; normal into exterior. Its mixed-boundary setup includes pure Dirichlet. Equation (12) requires simultaneous covariance for all observation and incidence directions and every subgroup element. Lemma 2.1/Corollary 2.1 give direct orthogonal covariance; Lemma 3.1 uses total-field Cauchy vanishing and infinity; Lemma 3.2 is the paper's all-incidence density argument. Journal pages say 1996 despite 1999 hosting metadata.

The supplied proof accurately describes these as bounded comparisons. It imports neither the global converse nor the density lemma, and independently proves boundary Cauchy uniqueness by zero extension. No all-incidence statement is specialized illicitly to one incidence. Comparison is matched; this audit does not certify every internal argument of the external paper.

[Primary source](https://www.researchgate.net/publication/231111093_An_invariance_theorem_in_acoustic_scattering_theory)

### SOURCES.md S2: Zhang–Zhang (2017), Eq. (1.9), Theorem 2.1 and proof

Required statement: Bo Zhang and Haiwen Zhang, Recovering scattering obstacles by multi-frequency phaseless far-field data, arXiv:1610.05879, equation (1.9) and Theorem 2.1: For a two-dimensional sound-soft obstacle Omega, its translate Omega_ell has plane-wave far-field u_infinity_ell(xhat;d,k)=exp(ik ell dot(d-xhat)) u_infinity(xhat;d,k), for every observation xhat and incidence d in S^1 and k>0. Consequently the modulus of the far-field is translation invariant.

The theorem search returned exact Theorem 2.1. The arXiv v2 full text defines a bounded planar C² obstacle with connected boundary, η,d∈S¹, k>0, coefficient-one exp(ikd·x), and a two-dimensional r^(-1/2) far-field normalization. Equation (1.9) is exp(ikℓ·(d−η)); Theorem 2.1 refers onward for the sound-soft translation proof. Its boundary alternatives and penetrable setup do not change that comparison.

The supplied source note states the two-dimensional limit and onward citation explicitly. Only the phase convention and modulus ambiguity are compared; the actual R³ orthogonal-affine covariance was independently derived from the physical field. No transmission-eigenvalue assumption from the separate two-plane-wave theorem enters.

[Primary source](https://arxiv.org/html/1610.05879)

### Part A §§1 and 3: local smooth Dirichlet regularity

Required statement: For a uniformly elliptic second-order operator with smooth coefficients on a smooth one-sided boundary patch, a weak H¹ solution with zero Dirichlet trace and smooth right-hand side is smooth up to that patch, with local estimates; no global invertibility or eigenvalue exclusion is required.

Leon Simon, Lectures on PDE, Lecture 9 Theorem 1 and following Remark (2), printed pp.88–89, give local boundary Sobolev regularity and the localized zero-trace version. Visual inspection confirms the smoothness/coercivity assumptions and allows arbitrary derivative order when coefficients and boundary are C∞.

Use m=1, the principal coefficients of −Δ and the smooth zeroth-order coefficient −k², zero forcing, and a compactly supported collar cutoff. The Gårding bound holds with the permitted L² lower-order term. Physical U is locally H¹ and has zero trace. Apply to real and imaginary parts at every derivative order and use Sobolev embedding. Disconnected boundary and interior eigenfrequencies do not affect this local result.

[Primary source](https://math.stanford.edu/~lms/lecs-on-pde.pdf)

### Part A §§1-2: three-dimensional Green representation and Rellich

Required statement: For a C² exterior Helmholtz solution with positive real k and Sommerfeld radiation, exterior Green representation with obstacle normal into the exterior is s(x)=∫∂D(s∂νΦ−Φ∂νs). If its entire far-field coefficient vanishes, it vanishes outside an enclosing ball; unique continuation extends through a connected source-free exterior.

David Colton, MSRI Publications 47 (2003), printed pp.70–73, Eqs.(2–3),(2–5)–(2–7), and p.80 Theorem 3.1. Downloaded institutional PDF and visually inspected pp.71 and 80. R³, outward obstacle normal, exp(ikr)/(4πr), coefficient-one plane incidence and the 1/r far field agree exactly.

U has the needed traces by smooth boundary regularity. Cancel the entire incident Green integral to obtain the claimed minus single layer, componentwise. W has already been proved C², Helmholtz and genuinely outgoing before invoking Rellich. Use Rellich only beyond a ball; use the submitted connected G for continuation. No inverse result or interior spectral assumption is imported.

[Primary source](https://library.slmath.org/books/Book47/files/colton.pdf)

### Part A §§1,3: distributional interior regularity and analytic unique continuation

Required statement: A locally bounded distribution V satisfying (Δ+k²)V=0 on an open set has a smooth real-analytic representative; if it vanishes on a nonempty open subset of a connected domain, it vanishes throughout that domain.

Simon, Lectures on PDE, Lecture 4, printed p.33 (Weyl's lemma and harmonic analyticity), visually inspected. Colton p.80 also explains analytic continuation for Helmholtz via the analytic fundamental-solution representation.

Independent reduction checks the exact constant-coefficient application: H(x,t)=e^{kt}V(x) is locally integrable and Δ_(x,t)H=e^{kt}(Δ_x+k²)V=0 distributionally. Weyl's lemma in four dimensions gives smooth harmonic H, hence real analyticity and real-analytic V. The supplied extension is zero on an open D-side set; the identity theorem then gives local zero, followed by propagation in connected G. This justifies the standard regularity fact, without an analytic-interface hypothesis.

[Primary source](https://math.stanford.edu/~lms/lecs-on-pde.pdf)
[Primary source](https://library.slmath.org/books/Book47/files/colton.pdf)

### Part A §1 and covariance §§A5,B2: direct sound-soft well-posedness

Required statement: For k>0 and a bounded Lipschitz open obstacle with connected Lipschitz exterior, the outgoing exterior Dirichlet problem has a unique solution for smooth plane-wave boundary data; classical and local-H¹ sound-soft scattering formulations agree.

Chandler-Wilde, Graham, Langdon and Spence, Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering, Acta Numerica 21 (2012), Theorem 2.12 and preceding definitions (2.15)-(2.16), printed p.107, independently read in the institutional primary PDF's indexed full-text excerpt. It specifies exp(ikx·â), bounded obstacle(s), Lipschitz exterior, and the common unique classical/Sobolev solution.

The frozen C∞ one-sided class with connected exterior satisfies the Lipschitz assumptions, also after any orthogonal affine map. The plane wave is entire and smooth. The submitted imaginary Green-flux/Rellich proof independently verifies uniqueness; no interior nonresonance condition is needed for exterior existence. No uniform high-frequency estimate or nontrapping assumption is used.

[Primary source](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf)

Full live PDF retrieval unavailable to helper; exact theorem and surrounding hypotheses inspected through primary indexed excerpts. This is a retrieval-mode limitation, not a missing mathematical premise.

### Part A §4: compact-boundary ODE existence, uniqueness and completeness

Required statement: A smooth tangent vector field on a compact smooth manifold has unique maximal integral curves defined for all real time; they agree with ambient integral curves when the vector field is the restriction of a smooth ambient field.

Brian Conrad, Integral curves, Theorem 5.5 and its local-existence/finite-subcover proof, printed pp.20–21; Definition 5.6 identifies completeness with full real-time domains. This is a supplementary source for the standard ODE fact, not an external-paper theorem cited by the submitted proof.

∂D is compact smooth without boundary, and tangency has been established everywhere. Ambient affine X is globally Lipschitz. Uniqueness identifies local curves, compactness extends them, and the explicit affine inverse flow supplies equality. No connectedness of ∂D is required.

[Primary source](https://math.stanford.edu/~conrad/diffgeomPage/handouts/intcurve.pdf)

## Independent challenge checks

Two bounded auxiliary audits used explicitly requested gpt-6-astra with ultra reasoning. One reconstructed Part A and the other Part B, both in textual order and without prior results. Their calculations were compared with the root's independently persisted checks. Neither agreement nor model confidence is a premise of acceptance. The Part A helper subsequently located additional primary PDE sources; the root re-read the relevant source statements.

## First unsupported line and scope

First unsupported or false line within the supplied combined theorem: none found.

The result does not prove unrestricted fixed-plane uniqueness, finiteness of the full noncongruent inverse fibre, finite-order symmetry uniqueness, changed-incidence uniqueness, or a claim about nonrigid families. It neither identifies c_k(F) as a geometric centroid nor places it inside D. The off-axis cavity deliberately violates connected exterior. Synthetic sphere functions test algebra only. Historical author-status and file-production assertions in the preserved appendices are provenance, not mathematical premises and not independently authenticated historical events.

No floating-point calculation, numerical certificate, Lean build or axiom audit was needed or claimed. There is no open arrow inside M87. The remaining original-problem question is outside this lane: equality of fixed-plane far fields ⇒ equality of arbitrary admissible obstacles.

## Reproducibility and artifacts

1. Read `prompt.md`, the current run's supplied input, then this report in order.
2. Inspect the timestamped original records in `audit_memory/statement_checks.jsonl` and `reference_checks.jsonl`; the latter includes exact assumptions and source locations.
3. Inspect the actual theorem-search responses in `audit_memory/events.jsonl`, and raw built-in web retrieval outputs in `web_retrieval_log.txt`. Access failures and unused candidates are recorded, without converting them into mathematical findings.
4. For source formula fidelity, compare the downloaded primary PDFs and selected page renders in `audit_sources/` with the source locators above. The handwritten Dyatlov candidate was not needed as a dependency; no successful text extraction is claimed.
5. Run the existing interpreter on `check_artifacts.py` from any working directory. It verifies every SHA-256 in `CHECKSUMS.sha256`, the native verdict contract, and agreement with the persisted findings. This is artifact integrity validation, not machine verification of the mathematics.

`STATE_DELTA.json` records only this isolated audit result and makes no canonical control changes. `DEPENDENCY_GRAPH.mmd` shows the proof dependency structure. No branch, frozen source, Device B, publication, merge or Goal mutation was performed.

