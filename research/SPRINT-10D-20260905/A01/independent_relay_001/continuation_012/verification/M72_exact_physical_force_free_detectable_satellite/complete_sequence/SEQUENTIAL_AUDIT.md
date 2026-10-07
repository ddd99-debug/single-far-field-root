# Sequential verification audit

Run: 20260909T055544Z_8eeec7a37aa0

The main proof was read in textual order. Independent slice records are separately identified by reviewer. Initial pending-source statuses are resolved by the final dependency reconciliation record and completed reference checks.

## statement_checks

### Definitions and dependencies

```json
{
  "location": "Definitions and dependencies",
  "topic": "Normalized stress and forces",
  "status": "checked_locally_pending_external_source_comparison",
  "deduction_checks": [
    "For real k the tensor is real symmetric; with zero Dirichlet trace the tangential gradient vanishes and T nu = |partial_nu U|^2 nu/2.",
    "The minus sign in F=-integral T nu and the coefficient-one incident wave are held fixed throughout.",
    "Classical layer-potential assertions are reserved for direct source checking; prior M66 and other verdicts are not used.",
    "The supporting total-obstacle identity is explicitly not a satellite premise; its referenced proof will be checked separately."
  ],
  "critical_errors": [],
  "gaps": []
}
```

### Lemma 1

```json
{
  "location": "Lemma 1",
  "topic": "Conservation and source-free enclosure",
  "status": "checked_locally_pending_external_source_comparison",
  "deduction_checks": [
    "Differentiate each component: Hessian-gradient real parts cancel, leaving Re(partial_i V conjugate(Delta V+k^2 V)).",
    "Symmetry cancels the antisymmetric contraction in the angular momentum divergence.",
    "The complete closure of E must lie in the homogeneous field domain. Divergence theorem and Dirichlet tangential-gradient vanishing yield both identities.",
    "No extension through an original obstacle is used."
  ],
  "critical_errors": [],
  "gaps": []
}
```

### Lemma 2

```json
{
  "location": "Lemma 2",
  "topic": "Combined-layer inverse and Green function",
  "status": "checked_locally_pending_external_source_comparison",
  "deduction_checks": [
    "Compact S,K on C(Gamma) make B=I/2+K-i eta S Fredholm index zero. From phi=-2(K-i eta S)phi, L2 membership and one-derivative smoothing bootstrap every Sobolev order.",
    "Exterior uniqueness kills v^+. The stated jumps yield v^-=-phi and partial_nu v^-=-i eta phi, hence their boundary Green pairing equals +i eta |phi|^2.",
    "The volume Green form is real; eta>0 forces phi=0. This is independent of interior Dirichlet eigenfrequencies.",
    "On a compact smooth boundary, a finite connected chart cover implies finitely many components. Cross-component kernels are smooth; summing interior Green formulas is valid.",
    "Parameter differentiation commutes with the bounded inverse and potential representation off Gamma, establishing all required mixed x,y derivatives.",
    "If G infinity vanished, Rellich and unique continuation in connected G minus {y} contradict the local 1/(4pi distance) singularity."
  ],
  "critical_errors": [],
  "gaps": []
}
```

### Lemma 3, equation (4)

```json
{
  "location": "Lemma 3, equation (4)",
  "topic": "Full sphere operator estimate",
  "status": "checked_locally_pending_external_source_comparison",
  "deduction_checks": [
    "S0 has eigenvalues 1/(2l+1), making Hs to H(s+1) an isomorphism in spectral norms.",
    "Taylor remainder t^2 q F(tq) and its first weak observation tangential derivative are uniformly O(t^2); the bounded kernel gives an L2 to H1 estimate.",
    "Simultaneous rotational invariance gives X T=T X for every rotation generator, first on smooth functions. Commute products and apply L2 to H1 to derivatives; rotation Sobolev norms yield Hs to H(s+1) O(t^2) for all fixed integer s.",
    "This argument estimates the entire operator, not finitely many spherical harmonics."
  ],
  "critical_errors": [],
  "gaps": []
}
```

### Lemma 3, exact inverse and density

```json
{
  "location": "Lemma 3, exact inverse and density",
  "topic": "Fixed compact set uniformity",
  "status": "checked_locally_pending_external_source_comparison",
  "deduction_checks": [
    "Choose a slightly enlarged compact exterior neighborhood with positive clearance. Smooth H_D bounds its Taylor remainder uniformly on it.",
    "The coefficient of epsilon is beta M, beta=ik+4pi H_D(z,z); all 4pi factors agree with M=(4pi)^(-1) integral.",
    "After left composition by S0 inverse, the norm-small perturbation is O(epsilon) on Hs. Its convergent Neumann inverse is exact uniformly in z.",
    "S0 1=1 and S0(g dot omega)=(g dot omega)/3 give mu=U0+epsilon(3g dot omega-beta U0)+O_Hs(epsilon^2).",
    "Kernel/operator and input continuity in z, followed by inverse continuity, yields continuity of the exact density."
  ],
  "critical_errors": [],
  "gaps": []
}
```

### Lemma 3, representation and equation (1)

```json
{
  "location": "Lemma 3, representation and equation (1)",
  "topic": "Physical solution and scaled C1 control",
  "status": "checked_locally_pending_external_source_comparison",
  "deduction_checks": [
    "At every original boundary point G_D vanishes; the scaled sphere equation gives zero total trace on the entire new boundary.",
    "The added potential is outgoing and homogeneous outside the obstacles. Uniqueness identifies the exact coefficient-one physical solution.",
    "Positive compact clearance gives separated spheres. Removing the new closed ball preserves exterior path connectivity by detours on a larger concentric sphere inside the old exterior.",
    "At fixed scaled distance from the unit sphere, smooth observation kernels control C1_y of the density remainder.",
    "Free constant/dipole fields are U0/r and epsilon(g dot y)/r^3; constant Helmholtz correction ik epsilon U0 plus regular Green correction 4pi epsilon H_D(z,z) U0 combine into beta epsilon U0.",
    "Subtracting these terms gives exactly U0 A+epsilon[(g dot y)C-beta U0 A]+O_C1(epsilon^2), with no assertion about a shrinking-boundary derivative remainder."
  ],
  "critical_errors": [],
  "gaps": []
}
```

### Lemma 3, equations (2)-(3)

```json
{
  "location": "Lemma 3, equations (2)-(3)",
  "topic": "Strict full-data lower bound",
  "status": "checked_locally_pending_external_source_comparison",
  "deduction_checks": [
    "Taking the far field of the exact Green layer yields -4pi epsilon U(z) G_D infinity(.,z)+O_Cm(epsilon^2).",
    "Joint source smoothness yields L2 norm continuity. On compact K, nonzero U and nonzero Green far field give a strictly positive minimum of their product.",
    "Triangle and reverse-triangle inequalities, with a sufficiently small fixed-K radius threshold, give both bounds. No remote-interval uniformity is implied."
  ],
  "critical_errors": [],
  "gaps": []
}
```

### Lemma 4

```json
{
  "location": "Lemma 4",
  "topic": "Exact force transfer and torque",
  "status": "checked_locally_pending_external_source_comparison",
  "deduction_checks": [
    "Integrating div T=0 in the annulus transfers inner exterior-directed boundary flux to the outer scaled sphere with the stated force minus sign.",
    "The epsilon^(-2) leading stress and epsilon^(-1) beta cross stress are radial with angle-independent coefficients and have zero vector integral.",
    "The gradient cross tensor is P tensor Q_a+Q_a tensor P-(P dot Q_a) I. Since P=omega/r^2, multiplication by omega leaves Q_a/r^2.",
    "Its area integral is 4pi epsilon a, where a=Re(conjugate U0 g); force therefore equals -4pi epsilon a=-2pi epsilon grad |U|^2.",
    "C1_y error O(epsilon^2) becomes gradient error O(epsilon), producing stress remainder O(1) and force remainder O(epsilon^2). The k^2 value term has the same bound.",
    "Continuity on the fixed scaled sphere gives exact-force continuity. On the actual sphere (x-z) is parallel to nu; torque about z is zero pointwise, and Tau_o=Tau_z+(z-o) cross F."
  ],
  "critical_errors": [],
  "gaps": []
}
```

### Lemma 5

```json
{
  "location": "Lemma 5",
  "topic": "Nonzero backscatter and endpoint phases",
  "status": "checked_locally_pending_external_source_comparison",
  "deduction_checks": [
    "The empty-background exact operator gives mu_a=1+O(a) and f_ball=-a+O(a^2) uniformly in angle, so a fixed sufficiently small a has nonzero b=f(-d).",
    "Along the upstream ray the incident factor is e^(-ikt), while the outgoing term is b e^(ikt)/t. Differentiable O(t^(-2)) remainders give I'=-(4k/t) Im(b e^(2ikt))+O(t^(-2)).",
    "The displayed endpoint phases equal pi/2+2pi n and 3pi/2+2pi n; I'(t_-)<0<I'(t_+) for large n.",
    "Outgoing decay gives |U|>=1/2 on a whole remote tail, including each chosen compact interval. a is fixed before increasing n."
  ],
  "critical_errors": [],
  "gaps": []
}
```

### Failure diagnosis and attempted repair

```json
{
  "location": "Failure diagnosis and attempted repair",
  "topic": "Dilation and scope",
  "status": "checked_locally_pending_external_source_comparison",
  "deduction_checks": [
    "For an interior zero-boundary Helmholtz field, integration by parts gives integral |grad V|^2=k^2 integral |V|^2.",
    "The trace of T is -|grad V|^2/2+3k^2|V|^2/2; integrating div(T(x-o)) gives the stated positive dilation identity.",
    "No source-free extension, star-shapedness, vanishing dilation moment, equal-data pair, or reduction of arbitrary pairs is inferred.",
    "The proposed nonzero component-force assertion is a target of the later counterexample, not an accepted premise."
  ],
  "critical_errors": [],
  "gaps": []
}
```

### Theorem

```json
{
  "location": "Theorem",
  "topic": "Exact vector zero, quantifiers, detectability",
  "status": "checked_locally_pending_external_source_comparison",
  "deduction_checks": [
    "Rotations fixing d preserve both balls and the exact incident wave. Uniqueness implies rotational field invariance, hence stress covariance and force invariance.",
    "The only vectors invariant under this entire SO(2) stabilizer lie in span(d), so all transverse force components vanish exactly at every coaxial center.",
    "The chain rule d dot grad |U|^2(-td)=-I'(t) gives h_epsilon=2pi epsilon I'(t)+O(epsilon^2).",
    "For each fixed compact interval, choose one epsilon_* controlling inverse, separation, force endpoint signs and data bounds. Each 0<epsilon<epsilon_* has opposite exact endpoint signs.",
    "Continuity and IVT give an interior zero of exact h_epsilon, hence all three force components. No continuity or uniqueness of the selection epsilon->t_epsilon is required.",
    "Torque and the uniform positive far-field lower bound apply at that moving selected center. The original incident coefficient, k,d and background remain fixed."
  ],
  "critical_errors": [],
  "gaps": []
}
```

### Accompanying check_force_algebra.py and reproduction boundary

```json
{
  "location": "Accompanying check_force_algebra.py and reproduction boundary",
  "topic": "Exact arithmetic scope",
  "status": "checked_locally_pending_external_source_comparison",
  "deduction_checks": [
    "The sphere monomial mean formula uses odd moments zero and even moments product (p_i-1)!!/(sum p_i+1)!!, the correct normalized S2 formula.",
    "The Fraction script checks finite polynomial stress means at listed radii and basis directions plus radial torque identities.",
    "Such a calculation is supplementary only and does not prove operator bounds, PDE uniqueness, IVT premises or original inverse uniqueness.",
    "No original A/B completion follows from a detectable satellite."
  ],
  "critical_errors": [],
  "gaps": []
}
```

### Definitions and Lemma 1

```json
{
  "reviewer": "force_audit",
  "status": "checked",
  "critical_errors": [],
  "gaps": [],
  "location": "Definitions and Lemma 1",
  "steps": [
    "The tensor is real and symmetric. Direct differentiation leaves Re(∂iV·conj(ΔV+k²V))=0.",
    "The angular momentum divergence vanishes because contraction of the symmetric tensor with the antisymmetric cross-product tensor is zero.",
    "A smooth homogeneous Dirichlet trace implies tangential derivatives vanish; hence Tν=(1/2)|∂νV|²ν.",
    "The divergence theorem applies only when the entire enclosed solid is source-free, exactly as stated."
  ]
}
```

### Lemma 4

```json
{
  "reviewer": "force_audit",
  "status": "checked",
  "critical_errors": [],
  "gaps": [],
  "location": "Lemma 4",
  "steps": [
    "For the physical annulus, its inner normal is −ν; stress conservation therefore gives Fε,z=−∫outer Tω.",
    "Differentiating the scaled C1 expansion gives ∇xU=ε⁻¹U0P+Q−βU0P+O(ε).",
    "The ε⁻² leading stress and the ε⁻¹ cross term with −βU0P have constant angular coefficients and radial traction, so each integrated vector flux vanishes.",
    "For a=Re(conj(U0)g), the remaining cross stress is P⊗Qa+Qa⊗P−(P·Qa)I. Since P=ω/r², its traction is Qa/r².",
    "The identity ∫Qa=4πa follows from ∫ωiωj=(4π/3)δij; the force is −4πεa=−2πε∇|U|².",
    "The physical-gradient remainder O(ε), paired with the O(ε⁻¹) leading gradient and multiplied by area O(ε²), contributes O(ε²); the field term and other products do as well.",
    "Continuity follows from the exact representation on the fixed scaled observation sphere.",
    "On the actual satellite boundary x−z=εν, making every traction moment about z zero pointwise. Translation gives Tau_o=Tau_z+(z−o)×F."
  ]
}
```

### Lemma 5

```json
{
  "reviewer": "force_audit",
  "status": "checked",
  "critical_errors": [],
  "gaps": [],
  "location": "Lemma 5",
  "steps": [
    "The empty-background exact construction yields density 1+O(a); the common far-field formula gives f_Ba=−a+O(a²) uniformly, so a fixed sufficiently small nonzero a makes b=f_Ba(−d) nonzero.",
    "With the exact incident wave e^(−ikt), outgoing backscatter interferes at phase 2kt.",
    "The stated differentiated outgoing remainder gives I′(t)=−(4k/t)Im(be^(2ikt))+O(t⁻²).",
    "At the two stated phases, the leading derivatives are respectively −4k|b|/t_- and +4k|b|/t_+, and the t⁻² error is smaller for large n.",
    "The outgoing tail tends uniformly to zero on the upstream ray, yielding |U|≥1/2 on each sufficiently remote fixed interval."
  ]
}
```

### Failure diagnosis and dilation identity (7)

```json
{
  "reviewer": "force_audit",
  "status": "checked",
  "critical_errors": [],
  "gaps": [],
  "location": "Failure diagnosis and dilation identity (7)",
  "steps": [
    "The closed source-free zero-boundary lemma cannot imply nonzero force of a multiply illuminated component.",
    "For Dirichlet V on a bounded smooth source-free E, div(T(x−o))=tr(T). In dimension three tr(T)=−|∇V|²/2+3k²|V|²/2.",
    "Green's Dirichlet energy identity changes the integrated trace to k²∫E|V|², strictly positive when V is nonzero on E.",
    "The dilation identity supplies a nonzero energy moment and is compatible with zero translational and rotational resultants; it does not contradict a bounded nodal solid.",
    "The stated original equal-data/open-arrow limitations are logically preserved."
  ]
}
```

### Main satellite theorem

```json
{
  "reviewer": "force_audit",
  "status": "checked",
  "critical_errors": [],
  "gaps": [],
  "location": "Main satellite theorem",
  "steps": [
    "Rotations R with Rd=d preserve each coaxial ball and the exact coefficient-one incident field. Exterior uniqueness therefore implies U(Rx)=U(x).",
    "The stress and satellite boundary transform covariantly, making the exact force fixed by all axial rotations; hence F=hε(t)d exactly.",
    "The chain rule gives d·∇|U_D|²(−td)=−I′(t), so hε(t)=2πεI′(t)+O(ε²).",
    "For the fixed compact interval, the endpoint leading values are nonzero with opposite signs and the error constant is uniform. One ε_* works for every smaller fixed ε.",
    "Continuity and the intermediate value theorem supply an interior tε with exact scalar zero, and symmetry makes the full vector zero.",
    "Torque vanishes about every origin by Lemma 4.",
    "The Lemma 3 lower bound holds uniformly over the whole fixed compact center set, and therefore at any moving selected zero tε.",
    "The construction selects k,d; one fixed a; then a fixed remote interval; then ε; then tε. No global remote-interval threshold or continuous zero selection is used."
  ]
}
```

### Auxiliary momentum_identity/PROOF.md, Sections 1–3

```json
{
  "reviewer": "force_audit",
  "status": "checked",
  "critical_errors": [],
  "gaps": [],
  "location": "Auxiliary momentum_identity/PROOF.md, Sections 1–3",
  "steps": [
    "Smooth exterior Dirichlet regularity supplies all boundary traces; fixed-surface outgoing Green representation supplies differentiated far-field estimates uniformly.",
    "div j=0 and div T=0 by direct differentiation. The inner boundary normal of B_R minus D is −ν, so ∫S_R Tn=−F_D and ∫S_R j·n=0, including all components.",
    "The incident current kd and stress k²d⊗d have zero integrated flux.",
    "The outgoing Green representation s=∫(s∂nΦ−Φ∂ns) has the correct exterior sign. Its outer auxiliary-sphere integral tends to zero by the Sommerfeld estimates.",
    "Taking the far field at the fixed surface gives the exact pairing B_R=∫(conj(p)∂ns−s∂nconj(p))=−4πf(d)."
  ]
}
```

### Auxiliary momentum_identity/PROOF.md, Sections 4–5

```json
{
  "reviewer": "force_audit",
  "status": "checked",
  "critical_errors": [],
  "gaps": [],
  "location": "Auxiliary momentum_identity/PROOF.md, Sections 4–5",
  "steps": [
    "The mixed current integral has imaginary part Im B_R; outgoing scattered current tends to k∫|f|². Thus 4π Im f(d)=k∫|f|² with coefficient-one p.",
    "The mixed-stress formula (11) is precisely the polarization of the supplied stress tensor.",
    "Subtracting the proposed integrand in (12) gives n_j(∂i A_j−δij div A), A_j=conj(s)p_j; this identity uses Δp=−k²p.",
    "A smooth extension of A from a spherical collar into the ball exists by a cutoff. It is only a vector-field extension; no Helmholtz continuation through D is invoked.",
    "The tensor's divergence is identically zero by commuting derivatives, so the subtraction has zero integrated flux.",
    "Since ∂ip=ikd_i p, the exact cross flux is Re(ikd·conj(B_R))=kd Im B_R=−4πk d Im f(d)."
  ]
}
```

### Auxiliary momentum_identity/PROOF.md, Sections 6–9

```json
{
  "reviewer": "force_audit",
  "status": "checked",
  "critical_errors": [],
  "gaps": [],
  "location": "Auxiliary momentum_identity/PROOF.md, Sections 6–9",
  "steps": [
    "The uniform differentiated expansion gives scattered stress flux k²∫θ|f|².",
    "The fixed-degree spherical harmonic radial ODE, radiation condition, and outgoing Hankel asymptotic prove Rellich without interchanging a nonuniform degree asymptotic with an infinite series.",
    "Unique continuation on connected G_D and |p|=1 on the nonempty Dirichlet boundary imply f is not identically zero.",
    "The source-free closed-volume identities in Section 7 have precisely the required whole-volume hypothesis.",
    "The background local flux decomposition in Section 8 uses the joint physical field and leaves a mixed term for a non-plane background; no component sign follows.",
    "Combining exact total stress conservation, zero incident flux, mixed flux and optical identity gives F_D=k²∫(d−θ)|f|².",
    "The weight 1−d·θ is positive except at θ=d. Smooth/continuous nonzero f therefore gives F_D·d>0 for nonempty D.",
    "This auxiliary total-force theorem is independently sound and is not needed as a premise of the satellite construction."
  ]
}
```

### Complete proof, final dependency reconciliation

```json
{
  "location": "Complete proof, final dependency reconciliation",
  "status": "checked",
  "critical_errors": [],
  "gaps": [],
  "deduction_checks": [
    "Root verifier independently checked the main text sequentially and the explicitly cited complete momentum_identity/PROOF.md.",
    "The complete momentum proof's equations (11)-(13) reduce the integrated cross-stress difference to a divergence-free tensor of a smooth vector-field extension; no Helmholtz extension through D occurs.",
    "B_R=-4pi f(d), current conservation and outgoing stress flux yield exactly F_D=k^2 integral(d-theta)|f|^2. Rellich and |p|=1 show f is nonzero for any nonempty admissible D; continuity then makes the longitudinal weighted integral strictly positive.",
    "The supporting momentum identity has been verified as a separate assertion; it remains absent from the satellite theorem's dependency chain.",
    "External jump, compactness, regularity and smooth-boundary Sobolev mapping conditions have been checked against primary source formulas. The source typographical range problem has independent exact corroboration and leaves no unsupported deduction.",
    "All initially pending-source local records are now resolved. Auxiliary reviewer records supply independent deductions, not a vote-based premise.",
    "M66 has no imported mathematical statement remaining: all construction steps used here are present in the supplied proof. No M66 or M69/M70/M71 verdict was read or used.",
    "No first unsupported line was found within the submitted scoped results. The original additive nodal-boundary exclusion arrow remains open and is not part of the accepted theorem."
  ]
}
```

## reference_checks

### Definitions and dependencies, item 4

```json
{
  "location": "Definitions and dependencies, item 4",
  "referenced_statement": "For Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|) and a compact smooth boundary Gamma with normal from the interior, the single and double layer potentials have traces gamma^plus/minus S=S and gamma^plus/minus D=plus/minus I/2+K. Normal derivatives satisfy partial_nu^plus/minus S=minus/plus I/2+Kprime, and the double-layer normal derivative is continuous. On such a boundary S and K map H^s to H^(s+1) for nonnegative integer s and are compact on C(Gamma). Pedro Serranho, A Hybrid Method for Inverse Obstacle Scattering Problems (2007), Theorems 2.9--2.13 and Remark 2.14.",
  "search_sequence": [
    "search_arxiv_theorems full statement",
    "built-in web search same full statement",
    "direct open https://d-nb.info/988952734/34"
  ],
  "arxiv_match_found": false,
  "arxiv_results_disposition": "Five retrieved theorems are not the cited Serranho theorem suite. The planar fractal-screen theorem has K=K'=0 in a different geometry and is not a valid replacement. The Beltrami single-layer regularity result only covers a subset of the requested assertions. No negative mathematical conclusion follows from those retrieval mismatches.",
  "web_match_found": true,
  "web_source": "https://d-nb.info/988952734/34",
  "status": "primary_pdf_found_context_comparison_in_progress",
  "critical_errors": [],
  "gaps": []
}
```

### Definitions and dependencies, item 4 / Serranho source context

```json
{
  "location": "Definitions and dependencies, item 4 / Serranho source context",
  "status": "checked",
  "source": "https://d-nb.info/988952734/34",
  "arxiv_match_found": false,
  "web_match_found": true,
  "context_expansion": "Printed pp.16-17 use the exterior normal and the same three-dimensional fundamental solution. Theorem 2.9 and equations (2.16)-(2.21) give exactly the signed traces used here; source K* is proof K', an observation-normal derivative, not the complex Hilbert adjoint. Smooth densities meet the derivative-trace requirements. Theorems 2.10 and 2.13 give compactness on C and the same eta>0 combined-field inverse; no eigenvalue exclusion. The connected-boundary setup suffices for each local boundary component, and the submitted finite-component/smooth off-diagonal argument supplies the extension.",
  "source_note": "The printed p range in Theorem 2.11 is N intersect {0}; this typographical defect is not silently read as a union. The all-order smoothing fact is independently confirmed by the exact supplemental Proposition 3 below.",
  "critical_errors": [],
  "gaps": []
}
```

### Definitions and dependencies, item 4 / all-order Sobolev smoothing

```json
{
  "location": "Definitions and dependencies, item 4 / all-order Sobolev smoothing",
  "status": "checked",
  "referenced_statement": "For smooth boundary Gamma of a bounded domain in R^d, d=2 or 3, V_k and K_k are bounded H^s(Gamma) to H^(s+1)(Gamma) for every real s.",
  "search_sequence": [
    "search_arxiv_theorems full smoothing statement",
    "built-in web search same statement",
    "direct primary article Proposition 3 and operator definitions (9)-(12)"
  ],
  "arxiv_match_found": false,
  "web_match_found": true,
  "source": "https://www.math.uzh.ch/d.php/publication/371",
  "bibliography": "L. Banjai and S. Sauter, A refined Galerkin error and stability analysis for highly indefinite variational problems, author manuscript dated February 17, 2006, Proposition 3, p.6.",
  "context_expansion": "The source V_k is the proof's boundary S_k, not the volume potential. Its G_k=e^(ikr)/(4pi r) in three dimensions and source-normal K_k match the input. The smooth boundary assumption permits every fixed nonnegative integer s. This independently verifies the stated classical fact despite the set-symbol typo in Serranho; no new geometry or frequency restriction is introduced. Separated component blocks have smooth kernels.",
  "critical_errors": [],
  "gaps": []
}
```

### Definitions and dependencies, items 1-3

```json
{
  "location": "Definitions and dependencies, items 1-3",
  "status": "checked",
  "source": "https://d-nb.info/988952734/34",
  "arxiv_match_found": false,
  "web_match_found": true,
  "context_expansion": "Theorem 2.3 supplies the fixed-surface outgoing representation; Theorem 2.4 its far-field normalization; Corollary 2.8 and Theorem 2.12 give Rellich/Dirichlet uniqueness in their exterior context. The required differentiated remainders follow by differentiating the explicit kernel at a fixed enclosing sphere, rather than differentiating an unspecified big-O. Analyticity is local in the open homogeneous domain. The auxiliary proof independently supplies the fixed-degree spherical-harmonic Rellich argument and connected continuation, so disconnected obstacles cause no loss of exterior uniqueness.",
  "critical_errors": [],
  "gaps": []
}
```
