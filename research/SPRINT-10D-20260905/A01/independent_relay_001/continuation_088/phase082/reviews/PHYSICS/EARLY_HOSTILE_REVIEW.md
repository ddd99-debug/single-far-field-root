# C088 early independent PHYSICS audit

Terminal verdict for this bounded early packet: **CHECKPOINT**.

RH_MODE=RETHLAS_ONLY. Role: independent NONAUTHOR PHYSICS reviewer. This is an independent hostile test of the proposed interface, not review or acceptance of an unwritten current author candidate. All reasoning uses the prescribed Astra/ultra configuration; effective backend identity is UNVERIFIED. No verifier, descendant, model session, service, Git, Goal, installation, or outside-workspace read was performed.

## 1. Exact audit objects, exposure, and dependencies

Original input: `data/c018_original/C018_NATIVE_LEAD_001.md`. The original fixed k>0, d and coefficient-one plane wave remain unchanged. The unrestricted problem is unresolved. This audit concerns arbitrary admissible smooth obstacles D1,D2, their physical responses to auxiliary smooth Herglotz densities, and the distributional limit to the original plane.

I read the original input, actually initialized native memory with exact id `c018_original/C018_NATIVE_LEAD_001`, read phase082 COMMON_INPUT, and saved INITIAL_JUDGMENT before reading the current staged attachment or prior proofs. I then read the staged current USER_ATTACHMENT/BOUNDARY, C087 RESULT/RESUME, and exact C087 REQ3 statement, interface proof, carrying Appendix A and actual structured return. This is history-aware exposure, not pristine blindness. The previous correct return is a scoped operational fact, not a mathematical premise in the calculation below.

Notation is fixed as follows. Gamma_j=boundary(D_j); nu_j points out of material. U_j^g=Hg+s_j^g is the physical total field, with only s_j^g outgoing. W_j^g equals U_j^g on G_j and zero on its own closed solid. q_j^g=partial_(nu_j)U_j^g is its actual exterior normal derivative on the whole original wall. H g(x)=integral_(S²)exp(ik x·omega)g(omega)domega. Scattered fields have expansion s_j^g(r theta)=exp(ikr)F_jg(theta)/(4 pi r)+O(r^-2). Let c=k/(8 pi²), S_j=I+icF_j, K=S_1^*(F_2-F_1), with inner products linear in the first slot.

Only standard original-exterior well-posedness, smooth-wall regularity, weak Green identities, the outgoing far-field expansion, and spherical radial ODEs are used. Their relevant steps are reconstructed below. No density/Runge theorem or unproved independent-control premise is imported.

## 2. Full mixed pairing: g need not equal h

Claim checked: for every smooth g,h,

    <Kg,h> = integral_Gamma1 W_2^g conjugate(q_1^h)
                 - integral_Gamma2 q_2^g conjugate(W_1^h).       (P1)

Let R contain both solids. Because U_j has zero own-wall value and smooth one-sided derivatives, W_j is locally H¹ and locally Lipschitz. Direct weak integration gives

    (Delta+k²)W_j^g=q_j^g delta_Gammaj.                         (P2)

The sign is positive with the stated outward-material normal. In the flat chart with solid z<0, W(z)=1_(z>0)sin(kz)/k has value jump zero, derivative jump +1, and (partial_z²+k²)W=+delta_0. There is no delta derivative.

Define a_R(v,w)=integral_B_R(grad v·grad conjugate(w)-k²v conjugate(w)). Integration on the original smooth G_2 truncated at R gives

    a_R(W_2^g,W_1^h)
      = integral_partialB_R partial_r U_2^g conjugate(U_1^h)
           - integral_Gamma2 q_2^g conjugate(W_1^h).

The conjugate of the corresponding identity on G_1 gives the same volume integral as

    integral_partialB_R U_2^g partial_r conjugate(U_1^h)
           - integral_Gamma1 W_2^g conjugate(q_1^h).

No smoothness of the union or transversality of the two walls was used. In particular, both volume expressions contain the whole common fluid, bounded hidden components included, with the two actual fields retained separately. Cancelling equal volume expressions does not declare the fields equal in hidden fluid.

For smooth angular density f, elementary stationary phase on the sphere gives

    U_j^f(r theta)
      = (-2 pi i/k) exp(ikr)S_j f(theta)/r
        + (2 pi i/k) exp(-ikr)f(-theta)/r + O(r^-2),

with the corresponding differentiated expansion. More explicitly, write any two leading fields as A_j exp(ikr)/r+B_j exp(-ikr)/r. In the boundary Wronskian partial_r U_2 conjugate(U_1)-U_2 partial_r conjugate(U_1), both exp(2ikr) and exp(-2ikr) terms cancel identically, for unrelated A_1,A_2,B_1,B_2. The surviving limit is 2ik(<A_2,A_1>-<B_2,B_1>). Therefore the outer flux here tends to

    (8 pi² i/k)(<S_2g,S_1h>-<g,h>)
      = (8 pi² i/k)<(S_1^*S_2-I)g,h>
      = -<Kg,h>.

The last equality uses S_1^*S_1=I and S_2-S_1=ic(F_2-F_1). Unitarity follows from zero imaginary total-field flux at every physical wall; the incoming and outgoing coefficients above show ||S_1f||=||f||, and I plus compact together with index zero yields surjectivity. This proves (P1) with the requested normalization. It is not necessary to infer sesquilinearity from a real diagonal identity: the direct mixed proof checks all signs.

Exact hostile computation: `exact_hostile_checks.py` uses noncommuting rational unitary matrices and genuinely distinct g,h, with first-slot-linear Gaussian rational arithmetic. It obtains <Kg,h>=294/5+462i/5, exactly equal to the negative reduced outer flux, and checks that both mixed Laurent coefficients vanish. This is an algebra calibration, not a finite-dimensional surrogate of physical uniqueness.

## 3. Coefficient-one cap limit and exact logical strength

Choose smooth nonnegative angular caps g_epsilon of mass one supported within distance epsilon of d. On every fixed compact x-set, each x derivative of H g_epsilon converges uniformly to the same derivative of p_d=exp(ik x·d), because the corresponding kernel and its derivatives are uniformly continuous in omega. This is mass-one convergence, with no angular L² bound claimed.

For each fixed smooth obstacle the incident-to-scattered exterior solution map is bounded from the boundary Sobolev data to high Sobolev norms on fixed collars after elliptic regularity. Thus q_j^(g_epsilon) converges smoothly on Gamma_j to q_j^d. The own-solid extensions converge locally in H¹, and in fact in the local Lipschitz norm available here, so their restrictions to the other fixed smooth wall converge in H^(1/2). Both boundary terms of (P1) therefore converge for each fixed h.

The kernel of F_2-F_1 is smooth in observation and incident direction. K=(I-icF_1^*)(F_2-F_1) is also a smooth-kernel operator. Consequently Kg_epsilon converges in every angular C^m norm to K delta_d, and

    B_d(h)=<K delta_d,h>

is meaningful without <delta_d,delta_d> or ||delta_d||_L². Since S_1^* is unitary and (F_2-F_1)delta_d is a smooth function,

    B_d(h)=0 for every smooth h
       iff K delta_d=0
       iff (F_2-F_1)delta_d=0.                              (P3)

Hence the whole testing condition remains exactly the original one-plane far-field equality. Varying h is a mathematical test, not an assumption that the two obstacles share data for h.

## 4. Crossings, diagonal and hidden-fluid tests

The trace pair

    T h=(q_1^h on Gamma1, W_1^h on Gamma2)

may be placed in H^(-1/2)(Gamma1) x H^(1/2)(Gamma2). For smooth h the first entry is much smoother. The dual pair has the reversed trace exponents, and (P1) is the corresponding sesquilinear pairing. Smooth original q_2^g may be integrated against the other extension's trace directly.

On every relatively open piece Gamma2 intersect D1, W_1^h is identically zero for all h. This is already an infinite-dimensional restriction when that piece is nonempty. It is a named zero extension, not a physical field evaluated through the solid. At a transverse crossing a local model is W_1=x_3,+ times a smooth nonzero factor. Its pullback to a crossing surface x_3=x_1 has an x_1,+ kink. It has a valid H^(1/2) trace but generally is not smooth and has no single classical derivative through the other wall. Any argument differentiating that trace as though it were the restriction of one smooth Helmholtz field must account for the source in (P2).

If D1=D2, both value traces in (P1) are zero and K=0. No contradiction arises. At coincident portions the same zero trace controls the pairing; no artificial double boundary or sign convention is introduced.

If G_1 intersect G_2 has bounded components separated from its unbounded component, Rellich equality at infinity does not supply equality on those components. The weak proof retains them and remains valid. Applying ordinary unique continuation across a intervening wall source, or filling hidden fluid by zero before using the identity, would be the first domain error.

## 5. Exact coupled obstruction: nested concentric spheres

This is a hostile test of independent joint density, not a proposed original counterpair.

Take D1=B_a, D2=B_b with 0<a<b. Let Y_lm be orthonormal spherical harmonics on the unit sphere and h_lm the coefficients of h. The complete exterior response is

    U_1^h(r theta)=4 pi sum_(l,m) i^l h_lm f_l(r)Y_lm(theta),
    f_l(r)=j_l(kr)-[j_l(ka)/h_l^(1)(ka)]h_l^(1)(kr).

The formula follows by separating the entire Herglotz incident wave and cancelling its boundary value with the unique outgoing radial mode. The radial ODE Wronskian j_l y_l'-j_l' y_l=1/z² implies

    f_l'(a)=-i/[k a² h_l^(1)(ka)] != 0.

Thus if a_lm and b_lm denote the unit-sphere pullback coefficients of q_1^h on Gamma1 and U_1^h on Gamma2, respectively,

    b_lm=t_l a_lm,
    t_l=k a²[j_l(ka)y_l(kb)-y_l(ka)j_l(kb)] in R.          (P4)

This is an exact relation for every angular mode, with no modal truncation. Each functional (a,b) -> b_lm-t_l a_lm is continuous on the above product of Sobolev spaces. These functionals are linearly independent, because each has a different nonzero b-coordinate. Therefore the closure of the actual joint trace range has infinite codimension in the unrestricted product, even for two perfectly smooth admissible concentric balls. No claim is made that the transfer multiplier is bounded from the full inner trace space to the outer trace space; Cauchy propagation can be ill-conditioned.

An explicit smooth annihilator family, with actual surface measures included, is

    A_lm(a theta)=(b²/a²)t_l Y_lm(theta),
    B_lm(b theta)=Y_lm(theta).

Then integral_Gamma1 A_lm conjugate(q_1^h) - integral_Gamma2 B_lm conjugate(U_1^h)=0 for all h, by (P4). In particular independent arbitrary approximation of both trace entries is false. Separate density of a marginal, if established elsewhere, would not repair this.

Calibration at the original fixed k: choose a=pi/k, b=2pi/k. Exact trigonometry gives

    t_0=0,  t_1=1/(4 pi k) != 0.                          (P5)

The normalized constant Herglotz illumination only excites l=0; its nonzero actual inner-wall normal trace coexists with zero outer trace, reproducing the permitted auxiliary resonance. For a coefficient-one plane, the degree-one coefficient vector cannot vanish: sum_m |Y_1m(d)|²=3/(4 pi). Since f_1'(a) and t_1 are nonzero, the outer total field has a nonzero degree-one trace, excluding full plane-wave equality for this specific ball calibration. No finite-mode equality is used to certify a full match; a single nonzero mode suffices to disprove this proposed ball match.

The script checks the spherical recurrence and Wronskian at pi and 2pi exactly in rational polynomials of 1/pi up to degree l=8, including (P5). The all-mode conclusion (P4) and infinite-codimension statement rely on the analytic derivation, not the finite arithmetic sample.

## 6. Actual normal density versus a free single-layer loading

Let Phi_k(x,y)=exp(ik|x-y|)/(4 pi|x-y|), and S_Gamma q its outgoing single-layer potential. For an actual full sound-soft response,

    s=-S_Gamma q in G_D,
    W=Hg-S_Gamma q on all of R³,
    S_Gamma q=Hg throughout D.                           (P6)

The first identity is the original-domain Green representation. To see the whole-space identity, both sides have distributional source q delta_Gamma, their difference is a whole-space homogeneous Helmholtz solution and is outgoing at infinity, hence zero. The last assertion follows because the actual W is zero in its own material. This uses all components and all original walls.

The boundary equation gamma S_Gamma q=gamma Hg alone is weaker at a material Dirichlet resonance. Indeed suppose a nonzero e in H_0¹(D) solves (Delta+k²)e=0 and is smooth up to Gamma. Extend e by zero. Green's formula gives

    S_Gamma(partial_nu e)=e inside D, and 0 outside closure(D).

Consequently q'=q+partial_nu e has exactly the same outgoing exterior single-layer field, same boundary field equation, and same far field as q. Nevertheless q' is not the actual exterior derivative of the resulting total field, because that exterior field is unchanged and its derivative is still q. The whole-space expression Hg-S_Gamma q' equals -e in D instead of the required zero extension.

This is an exact source-level failure of treating an unknown loading as an independently controllable physical q. It is not evidence that the physical exterior solution is nonunique. The ambiguity lies only in the free density representation. For the ball a=pi/k, e(r)=j_0(kr) has derivative partial_nu e=-1/a; its single layer is precisely e inside and zero outside. This is an admissible smooth solid at the given k, so a universal claim excluding this gauge requires proof or an explicit spectral assumption that the original problem does not permit.

## 7. Targeted primary source and failed retrieval

Native theorem searches were actually performed for the mixed identity and trace-density issue. They returned unrelated boundary identities and generic Herglotz approximation snippets, not a theorem proving independent joint physical control. The saved raw trace and sphere outputs are SEARCH_TRACE_RAW.json and SEARCH_SPHERE_RAW.json. None of the returned Herglotz-density statements is imported; they do not by themselves settle topology, physical scattering constraints or joint trace compatibility.

I downloaded the primary paper Ivanyshyn–Kress–Serranho, *Huygens' principle and iterative methods in inverse obstacle scattering*, DOI `10.1007/s10444-009-9135-6`, from the publisher and extracted it with installed pdftotext. Local files are under `downloads/`. Definitions, equations (1.1)–(1.7), Section 2, Theorem 3.1 and its proof, Theorem 3.3 and its proof, and Corollary 3.4 were read.

Relevant exact source statement (equations (1.5)–(1.7), paper_id=IvanyshynKressSerranho2010, theorem_id=equations_1.5_1.7, arXiv id not given): for a sound-soft obstacle with connected exterior and physical total field u, with normal into the exterior, its outgoing scattered field is minus the single layer of partial_nu u; its far field in the paper's normalization is -(1/4 pi) times the Fourier surface integral of that derivative; the layer value on the obstacle boundary equals the incident wave. The paper's far field must be multiplied by 4 pi to obtain the normalization of this audit.

Scope check: the paper's parameterized operators in Section 2 use a global sphere parameterization. Its inverse single-layer step in Section 3.1 assumes k² is not a material Dirichlet eigenvalue. Its Theorem 3.1 concerns the linearized shape-update operator and adds a Neumann-eigenvalue exclusion; Corollary 3.4 concerns a linearized coupled system at an exact solution under both exclusions. Reading the proofs confirms that they use interior spectral uniqueness to remove a layer/adjoint kernel. They do not prove global uniqueness at one fixed incidence or independent density of the present two-surface physical trace map. These distinctions, rather than an import of their theorem, are the source's use here.

The first repository-hosted PDF download failed with `unexpected EOF or 0 bytes from the transport stream`; publisher curl succeeded. This was a retrieval failure, not mathematical evidence. No tooling was installed.

## 8. First unsupported arrow and reproduction

The mixed identity, cap passage and source conventions pass these independent early tests. The first unsupported terminal arrow is:

    the actual paired densities (W_2^d|Gamma1, q_2^d|Gamma2)
    cannot lie in the annihilator of the actual joint trace range
    for every distinct admissible pair at the fixed original plane.

Neither polarization nor the complete zero functional proves this; by (P3) it is exactly the missing physical restriction. An independence argument fails already at (P4), while a free-loading argument can fail at (P6). No current author frozen candidate is accepted or rejected by this early packet.

Reproduce by reading the two original-domain integrations in Section 2, using unit-mass caps in Section 3, checking the spherical radial ODE and its Wronskian in Section 5, and applying the interior/exterior single-layer jump relation in Section 6. Run the installed interpreter on `exact_hostile_checks.py`; it writes EXACT_HOSTILE_OUTPUT.json and prints its exact checks. The checks require only Python standard-library rational arithmetic. All outputs are confined to this reviewer directory and the original append-only native memory.
