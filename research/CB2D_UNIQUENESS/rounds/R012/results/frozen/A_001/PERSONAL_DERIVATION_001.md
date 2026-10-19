# R012 A001: the original plane-wave optical pairing and complete adjoint compatibility

RH_MODE=RETHLAS_ONLY. Fresh author A, not the main/coordinator. Requested model/reasoning: gpt-6-astra/ultra; backend weights UNKNOWN. History visibility: the supplied local R012 packet and frozen R001/R011 references, as recorded in READ_LEDGER_001.json. Activation CB2D-R012-20261019T132542Z-e359a6e3; T0=2026-10-19T13:25:42Z; HARD_END=2026-10-19T19:25:42Z. This is a first-stage author research return, not a round-closing decision.

Terminal verdict for this author return: **CHECKPOINT**.

The two attacks below were carried through to their exact obstructions. No full X0 incompatibility, new configuration exclusion, or complete original blueprint is claimed. In particular, an explicitly constructed full-kernel annihilator is not called a separating test without proving its pairing with the actual source is nonzero.

## 1. Fixed hypotheses, dependencies, and notation

The original problem is `data/cb2d/CB2D-R001-20261016.md`, SHA256 `6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876`. All its quantifiers remain: k>0 and d in S^1 fixed before the obstacles; p(x)=exp(ik d.x) with coefficient exactly one; bounded nonempty connected materials with complete embedded one-sided connected C-infinity Jordan walls and connected own exteriors; one full complex far-field column. No convexity, analyticity, size, simple spectrum, or nonresonance assumption is added.

For the primary attempted contradiction assume a distinct nonnested same-data pair and X0, G1 intersect G2=E. Let Omega be the exact filled envelope, Q_j=Omega minus cl(D_j), and C a complete component of Q_j. Write A_C for ALL its exposed envelope arcs and B_C for ALL its own-wall arcs, with their finite endpoints retained. Let n_C point out of C. On A_C, n_C=nu_* and the actual matching would be partial_n_C U_j=q_*; on B_C, n_C=-nu_j and partial_n_C U_j=-q_j. Every q is an actual conormal, never an adjustable physical loading.

Set L=Delta+k^2 and

    E_k(C)={phi in H^1_0(C;C): L phi=0 weakly}.

All of this finite-dimensional space is retained, irrespective of its dimension or spectral index. Pairings without a bar are complex bilinear. The bar is written explicitly wherever a Hermitian energy is used.

The local dependency chain actually read is:

* R001 `math/C/BOUNDARY_ORDER_AND_TRANSFER.md`, `EXPOSED_GEOMETRY_DRAFT.md`, `ACTIVE_FILLED_CELLS.md`, `math/ROOT_ERRATA_001.md`, and `DEPENDENCIES.md`: finite exposed graph, complete Lipschitz Jordan cells, actual weak traces, all kernels, and envelope source convention. The bridge text contains its own finite-order calculation; its historically cited external files were NOT accessed here.
* R001 `math/ROOT_FULL_SOURCE_RADIATION_001.md`: original source normalization and optical identity. The historical Pharos file mentioned there was NOT read here. The optical identity used below is independently recalculated in section 4.1, so no remote Pharos claim is imported.
* R011 `REPORT.md`, `PROOF_INVENTORY.md`, `REVIEW_SCOPE.md`, `CONTROL_AND_DELIVERY.md`; MAIN003 complete text, especially sections 2--5 and 7; A001 section 3 and sections 5--7. The old spectral/area result is preserved at its recorded limited review status, not re-audited or improved here. Its R1 reconstruction is not supplied locally and has NOT been read in this stage.

The analytic foundation used is exactly the ordinary weak Green formula, compact Dirichlet resolvent on a bounded Lipschitz domain, local boundary regularity on smooth open arcs, Helmholtz unique continuation, and existence/uniqueness of the outgoing exterior Dirichlet problem for a bounded Lipschitz Jordan obstacle with connected exterior. The latter is valid for every real k>0 and does not assume interior nonresonance. The finite-kernel compatibility argument needed here is proved below. No new paper theorem or search result is being imported.

## 2. Short calibration of the exposed-interface gluing criterion

If for EVERY cell of a fixed color one has phi_C in E_k(C) with partial_n phi_C=q_* on all A_C, form Wtilde_j=W_*+sum_C phi_C 1_C. Zero extension is H^1 locally because each phi_C has its complete zero Dirichlet trace. Its distributional interface source is q_*-partial_n phi_C on A_C and hence cancels there. Each exposed-interface endpoint belongs to the original Gamma_j, outside the open testing domain G_j; a compactly supported test in G_j stays away from it. The remaining original-wall boundary has zero weak value trace. Thus Wtilde_j on G_j satisfies the original homogeneous PDE, the complete original zero wall, and p plus the same outgoing scattered field at infinity. Original forward uniqueness identifies it with U_j, recovering q_j on B_C as -partial_n phi_C. This does not prescribe q_j independently.

Conversely actual same-data restrictions give these phi_C. This is the standard organizing equivalence under the supplied complete geometry, not a new exclusion or a substitute for C's independent calibration. Neither a pointwise test nor a finite collection of moments replaces the hypothesis on all A_C. The calculations below use this equivalence only to identify what a successful incompatibility would imply.

## 3. Attack I, first step: a genuine complete-kernel mathematical adjoint

### 3.1 Statement and precise trace space

Let C be a complete connected bounded Lipschitz cell. Start with chi in C_c^infinity(A_C), meaning a smooth function supported in the union of the open smooth arcs, extended by zero to the ENTIRE remaining boundary. More generally one can use a full H^(1/2)(partial C) trace zero on B_C whose zero extension to partial Omega is also H^(1/2). Endpoint compatibility is part of these conditions, not inferred from pointwise zero values.

The following are equivalent:

    (i) <partial_n phi,chi>_partial C=0 for EVERY phi in E_k(C);
    (ii) there is h in H^1(C) with Lh=0 and trace h=chi on partial C.       (3.1)

The solution h is unique modulo the ENTIRE E_k(C), not modulo just the two actual phases.

### 3.2 Proof, including resonance

Choose an H^1 lift H of chi and seek h=H+w, w in H^1_0(C). With a(u,v)=integral_C(grad u.grad v-k^2 uv), the equation is a(w,v)=-a(H,v) for every v in H^1_0(C). For phi in E_k(C), weak Green gives

    a(H,phi)=<chi,partial_n phi>.                                      (3.2)

This proves necessity. Conversely, diagonalize the compact Dirichlet resolvent. Its real eigenvalues lambda_r tend to infinity; every coefficient of w off lambda_r=k^2 is solved by division by lambda_r-k^2. On the full equality eigenspace the right side is zero by (3.2). The usual H^1_0/H^-1 spectral norms give a bounded inverse on the kernel complement: away from the finitely many modes near k^2, the denominators are comparable to 1+lambda_r. Thus w exists; the only freedom is the full equality eigenspace. This proves (3.1) without discarding any resonant mode.

On every nonempty smooth open subarc of A_C, the map phi -> partial_n phi is injective. If its value is zero there, phi has zero Cauchy data; local zero extension through that arc is a weak homogeneous solution, hence vanishes by interior unique continuation, and continuation in connected C finishes the argument. This gives no geometry-uniform inverse bound.

### 3.3 Exact connection to the original coefficient-one p

Extend chi by zero to the other envelope arcs. Let z_chi be the MATHEMATICAL outgoing solution of Lz=0 in E with Dirichlet trace chi on partial Omega; denote g_chi=partial_nu_* z_chi and its far field by F_chi in the problem's normalization. This is an adjoint test, not another measured illumination or a freely chosen actual q.

Then, for the original U_*=p+s_* and its actual q_*,

    <q_*,chi>_partial Omega
      = F_chi(-d)
      = integral_partial Omega (chi partial_nu_* p - p g_chi).         (3.3)

Proof: Green's bilinear identity on E intersect B_R has inner normal -nu_*, so

    integral_partial Omega chi q_*
      = integral_partial B_R (z_chi partial_r U_*-U_* partial_r z_chi).

The bilinear outgoing/outgoing term with s_* vanishes (equivalently use the equal outgoing Hankel Wronskians). The remaining p term is the far-field representation at observation direction -d. Explicitly the representation for an arbitrary outgoing exterior solution with value f and material-normal derivative g is

    F_z(theta)=integral_partial Omega
                  [-ik(theta.nu_*)f-g] exp(-ik theta.x).

Putting theta=-d gives precisely (3.3). This also fixes the sign: an outgoing fundamental solution with pole y has far field exp(-ik theta.y), and the corresponding outer Green pairing with p is p(y).

Even where chi=0, g_chi need not vanish. Thus the second integral in (3.3) is over ALL of partial Omega. Replacing it by an A_C-only integral would discard a genuine source term. For compactly supported chi the weak formula already includes the corner endpoints; no indicator is multiplied against a general H^(-1/2) conormal.

The original p is used here more strongly than through two-phase independence: it selects the exact value F_chi(-d), the exact boundary weight exp(ik d.x), and its derivative ik(d.nu_*)p. The full second wall enters (3.1) through chi=0 on all B_C and through the complete Dirichlet kernel for A_C union B_C.

### 3.4 The nonvanishing step, and a concrete challenge to an energy shortcut

To finish this attack one must construct an admissible chi for some cell, or a collection of them, with the independently established nonzero value in (3.3). This has NOT been achieved.

There is a precise reason total outgoing positivity does not finish it. The admissible space inside C_c^infinity(A_C) is infinite dimensional: (3.1) imposes only the finite number dim E_k(C) of linear conditions. The map chi -> F_chi(-d) is a complex linear functional on that space. Choose any two independent admissible traces. If both functional values vanish, either is already a nonzero vector in its kernel; otherwise a nontrivial linear combination has value zero. Its outgoing exterior solution is nonzero because its trace is nonzero, so Rellich gives F_chi not identically zero. Nevertheless F_chi(-d)=0. In particular,

    Im integral_partial Omega overline(chi) g_chi
      = ||F_chi||^2/(8 pi) > 0                                       (3.4)

does not imply the desired single-direction nonvanishing. Formula (3.4) follows by the imaginary part of the exterior Hermitian Green identity and the given two-dimensional outgoing normalization.

This is a mathematical-adjoint pressure test, not a same-data obstacle pair. It refutes the proposed implication from positive total radiation to nonzero prescribed-direction pairing; it does NOT refute the existence of some successful separating chi. No nonmembership assumption has been used to manufacture such a chi.

## 4. Attack I, second step: attempt to preserve the known nonzero optical pairing

### 4.1 An independently nonzero original-p quantity

For the actual envelope field, the source convention gives

    Q_* := integral_partial Omega overline(p) q_* = -F_*(d),
    Im Q_* = -||F_*||^2/(8 pi) < 0.                                  (4.1)

Here is a check of the optical constant and sign without importing any historic three-dimensional formula. On partial Omega, s_*=-p and partial_nu s_*=q_*-partial_nu p. For the outgoing s_* the imaginary exterior energy identity gives

    Im integral_partial Omega overline(s_*) partial_nu s_*
       = ||F_*||^2/(8 pi).

The left side is Im[-Q_*+integral overline(p) partial_nu p]. The latter integral is ik integral d.nu_*=0 on the complete closed envelope. This proves (4.1). F_* cannot vanish identically: otherwise Rellich gives s_*=0 and p would have zero trace on the nonempty boundary, contradicting |p|=1. All original regular source terms are retained in s_* and F_*.

This strictly nonzero scalar is stronger source information than two-phase independence. The attempted mechanism was to convert its weight overline(p) into full-cell annihilators without losing its nonzero pairing.

### 4.2 Endpoint obstruction to the naive weight

Setting chi=overline(p) on A_C and chi=0 on B_C does not generally define an H^(1/2) trace. At a meeting endpoint p has modulus one. In local arclength coordinates s>0 on A and t>0 on B, the fractional seminorm contains a multiple of

    integral_0^delta integral_0^delta (s+t)^(-2) ds dt = infinity.     (4.2)

Small variations of p do not remove the nonzero jump. Although integral_A overline(p) q_* may exist as an ordinary integral, it is not thereby boundary data of an H^1 adjoint satisfying (3.1). This is an actual trace defect, not an unproved uniqueness assertion.

Take smooth real cutoffs eta_C,epsilon that vanish near every endpoint, equal one outside epsilon endpoint neighborhoods on every A_C arc, and are zero on B_C. Set chi_C,0^epsilon=eta_C,epsilon overline(p). These are legitimate complete boundary traces. They have no uniformly bounded H^(1/2) norm as epsilon tends to zero: the cross-edge part from s between epsilon and delta already grows like log(1/epsilon) in the squared seminorm. No limiting finite-energy adjoint is asserted.

In the hypothetical actual same-data setting q_* vanishes at each exposed vertex and is O(arclength distance) along each adjoining smooth arc. Therefore the ordinary ORIGINAL-source pairings do converge:

    I_epsilon := sum_C <q_*,chi_C,0^epsilon>
               = Q_* + O(epsilon^2).                                (4.3)

The sum is over both colors. All exposed arcs partition partial Omega among these A_C, apart from the finite endpoints. Constants in (4.3) belong to the fixed geometry and actual field; no uniform cross-geometry estimate is asserted. Interior normal zeros are not removed or divided out.

### 4.3 Correcting the FULL kernel, explicitly

For each C choose a complete real basis phi_1,...,phi_N of its Dirichlet kernel; let h_b=partial_n phi_b on all A_C. The open-arc Cauchy uniqueness in section 3 makes these distributions independent. Consequently one can choose real psi_1,...,psi_N in C_c^infinity(A_C) with the matrix

    M_ba=<h_b,psi_a>                                                  (4.4)

invertible. Indeed, if the map from test functions to the N moments were not onto, a nonzero row vector would annihilate every test function, contradicting independence of the h_b. This is a finite-dimensional consequence of the COMPLETE kernel, not a two-mode approximation. If N=0 no correction is required; the actual same-data branch has N at least two, but no upper bound is imposed.

Define

    r_b^epsilon=<h_b,chi_C,0^epsilon>,
    c^epsilon=M^(-1)r^epsilon,
    chi_C^epsilon=chi_C,0^epsilon-sum_a c_a^epsilon psi_a.             (4.5)

Then every chi_C^epsilon satisfies (3.1). The construction uses the full geometry, full kernel, and original p, and does not choose an actual source density. Its original-source pairing is EXACTLY

    P_epsilon := sum_C <q_*,chi_C^epsilon>
       = I_epsilon - sum_C sum_a c_C,a^epsilon <q_*,psi_C,a>.          (4.6)

No bound or sign on the last sum has been established. The independent nonzero (4.1) does not survive for free.

To see exactly how the candidate can lose it, suppose the actual matching held on a cell, q_*|A_C=sum_b t_b h_b. Then

    sum_a c_a^epsilon <q_*,psi_a>
       = t^T M c^epsilon = t^T r^epsilon
       = <q_*,chi_C,0^epsilon>.                                     (4.7)

Thus every corrected pairing is zero, while the correction sum can carry the ENTIRE nonzero optical value (4.1). This is not an assertion that matching exists. It identifies the exact unpaid estimate in trying to turn (4.1) into a contradiction. An argument that assumed the correction could not do this would be assuming the needed source incompatibility.

For perspective, the uncut whole-boundary Green formula for any kernel element is

    integral_A_C overline(p) partial_n phi
       = -integral_B_C overline(p) partial_n phi.                    (4.8)

For the actual cell this becomes integral_A_C overline(p) q_*=integral_B_C overline(p) q_j. Thus it transfers, rather than eliminates, the original-p moment to the full second wall. Summing all cells gives the same nonzero original radiation moment on the surviving intersection sources described in R011 A001 section 3.3. Oppositely oriented buried coincident wall pieces retain both indexed sources; opposite normals do not justify deleting them.

### 4.4 Exact status of the first attack

Established author calculations: (3.1)--(3.4) and (4.1)--(4.8), with their stated trace assumptions. Failed shortcut: using (4.1) as though it were already a sum of annihilator pairings; the endpoint trace defect and complete correction are substantive. First unproved implication for this attack: an independent estimate or geometric argument showing P_epsilon is nonzero for at least one admissible construction for every surviving X0 configuration. Nothing here proves such an estimate or merely relabels its absence as a new constraint.

## 5. Attack II: large complex characteristic tests with every source term retained

This is different from the optical-energy attack: it seeks a separation by exponential growth and geometric support, not by positivity of the original optical scalar.

### 5.1 Complete cell identity and cutoff forcing

Let rho in C^2 satisfy rho.rho=-k^2 (complex bilinear dot product), and H_rho(x)=exp(rho.x). It is a mathematical homogeneous Helmholtz test. For every actual complete cell field v=U_j|C,

    integral_A_C q_* H_rho = integral_B_C q_j H_rho.                 (5.1)

This follows by Green's identity on the COMPLETE C and v=0 on its entire boundary. All arcs, endpoints, both phases and every normal zero remain. There is no positivity in this complex bilinear relation.

To force zero adjoint boundary data on B_C, take a smooth real cutoff eta defined near cl(C), zero near B_C and all its endpoints, and put G=eta H_rho. Its complete body forcing is

    f_rho=L G=(Delta eta+2 rho.grad eta) H_rho.                       (5.2)

For every phi in the full kernel,

    <partial_n phi,G|partial C> = -integral_C phi f_rho.              (5.3)

Hence a homogeneous correction with zero Dirichlet trace exists only when ALL moments on the right vanish. If P_k is the L^2 projection onto the ENTIRE kernel, the reduced-resolvent correction w with zero trace solves

    Lw=-(I-P_k) f_rho,       L(G+w)=P_k f_rho.                       (5.4)

The kernel residual cannot be discarded because rho is large. For the actual v, (5.3) says

    integral_A_C q_* eta H_rho = -integral_C v f_rho.                (5.5)

In particular the right side is not an arbitrary negligible error. With v=p+s_j and the ORIGINAL full source s_j=-S_Gamma_j q_j, it is exactly

    -integral_C p(x) f_rho(x) dx
      + integral_Gamma_j q_j(y)
          [integral_C Phi_k(x,y) f_rho(x) dx] ds_y.                  (5.6)

This includes the complete Hankel kernel, its regular part, the complete original Gamma_j source, and the cutoff-gradient and cutoff-Laplacian terms. For fixed rho these pairings are justified by local integrability of the logarithmic kernel; no singular asymptotic replacement is made. The unit p appears explicitly in the first term. Equations (5.2)--(5.6) are valid for arbitrary allowed curved/nonconvex cell geometry with a valid smooth cutoff; they do not assert an unavailable uniform large-parameter decay estimate.

### 5.2 Exact cap cancellation, including cut endpoints

Here is a sharper diagnostic in any geometric situation where a supporting cap can actually be cut off away from B_C. It is conditional on that cap geometry and is NOT imposed as a new hypothesis on X0.

Let w be a unit vector and choose a regular value h of x.w on the finitely many smooth boundary arcs, with h greater than its supremum on B_C. Put C_h=C intersect {x.w>h}, and let T_h be ALL artificial cut intervals at x.w=h, with n the outward normal of C_h. Its remaining boundary consists of ALL exposed cap arcs A_h. Regularity of the value makes the finitely many cut endpoints transverse and gives a finite Lipschitz decomposition. For

    rho=tau w+i sqrt(tau^2+k^2) w_perp,

Green's formula gives the exact identity

    integral_A_h q_* H_rho
       = integral_T_h (v partial_n H_rho-H_rho partial_n v).         (5.7)

It follows, for this fixed cap and actual field, that

    |integral_A_h q_* H_rho|
       <= e^(tau h) [|rho| ||v||_L1(T_h)+||partial_n v||_L1(T_h)].    (5.8)

Even if A_h contains a higher strict support maximum and q_* is nonzero there, its complex boundary integral can have the LOWER exponential rate h. Oscillation along the curved arc cannot be ignored. The cut intervals are not dropped. Their endpoints add no atoms: (5.7) is weak Green on the entire Lipschitz cap, not tangential integration on a lone open arc.

The original-source expansion of the right side is

    integral_T_h p[partial_n H_rho-ik(d.n)H_rho]
      - integral_Gamma_j q_j(y) integral_T_h
          [Phi_k(x,y) partial_n H_rho(x)
             -H_rho(x) partial_n,x Phi_k(x,y)] ds_x ds_y.            (5.9)

All Gamma_j sources remain. The cap is away from its own wall, so these cut integrals have no source-on-cut ambiguity. The second term is not known smaller than the first; replacing it by a discarded regular-source remainder would be the unsupported step.

### 5.3 An original-unit-plane-wave check of the proposed support-growth lemma

The tempting lemma was: a unique smooth supporting boundary point with nonzero ACTUAL source forces the complex characteristic transform of that source to grow at the geometric support rate. That lemma, without using an additional full-second-wall restriction, is false. The following exact one-obstacle computation tests it. It is not a physical same-data counterexample, an auxiliary illumination, or a search over a smaller target class.

Take a disk D={r<a}, centered at zero, with the SAME fixed k,d and coefficient-one p. Write z=ka>0 and d=(cos theta_d,sin theta_d). Separation of variables gives

    U_D(r,theta)=sum_(n in Z) i^n exp(-in theta_d)
       [J_n(kr)-J_n(z) H_n^(1)(kr)/H_n^(1)(z)] exp(in theta),

    q_D(theta)=sum_(n in Z) [-2i/(pi a)]
       i^n exp(-in theta_d) exp(in theta)/H_n^(1)(z),

    F_D(theta;d,k)=4i sum_(n in Z)
       [J_n(z)/H_n^(1)(z)] exp(in(theta-theta_d)).                    (5.10)

For real z>0, H_n^(1)(z) is nonzero: J_n and Y_n cannot vanish simultaneously since their Wronskian is 2/(pi z). Differentiating at r=a and using J_n H_n'-J_n' H_n=2i/(pi z) gives the stated q sign. The fixed-order asymptotic H_n^(1)(kr)=sqrt(2/(pi kr)) exp(i(kr-n pi/2-pi/4))(1+O(1/r)) and the problem's factor exp(i pi/4)/sqrt(8 pi k) give 4i in F. One can avoid interchanging a fixed-order far-radius asymptotic with the infinite sum: the q series converges uniformly by the factorial estimate below, and inserting it into -integral_boundary exp(-ik theta_obs.x)q gives the same far-field series directly. No Fourier mode is truncated.

For completeness the fixed-z large-order bound needed below is

    |J_n(z)/H_n^(1)(z)| <= C_z (z/2)^(2n)/(n!(n-1)!),  n>=1.       (5.11)

One can verify it directly from the defining Bessel series. The J_n series gives

    |J_n(z)| <= (z/2)^n exp(z^2/4)/n!.

For integer n>=1 the exact Y_n series has a finite principal part

    -(1/pi) sum_(m=0)^(n-1) [(n-m-1)!/m!] (z/2)^(2m-n),

plus (2/pi)log(z/2)J_n(z) and the infinite series

    -(1/pi) sum_(m>=0) (-1)^m [psi(m+1)+psi(n+m+1)]
                          (z/2)^(n+2m)/(m!(n+m)!).

Here psi(l+1)=sum_(r=1)^l 1/r-gamma. This series follows from the order-limit definition Y_n=lim_(nu->n)(cos(pi nu)J_nu-J_-nu)/sin(pi nu), differentiating the convergent power series for J_nu. All terms of the finite principal part have the same negative sign; its first magnitude is (n-1)!(2/z)^n/pi. The remaining terms have magnitude at most C_z(1+log(n+1))(z/2)^n/n!: use |psi(n+m+1)|<=C+log(n+1)+m and (n+m)!>=n!, then sum the convergent exponential series in m. This remainder is eventually less than half the first principal term. Therefore |H_n|>=|Y_n|>=(n-1)!(2/z)^n/(2pi) for all sufficiently large n. Enlarge C_z for the finitely many smaller orders to obtain (5.11). The negative orders have the same ratio by J_-n=(-1)^n J_n and H_-n=(-1)^n H_n.

Let the observation angle be complex, theta=phi+it, t>=0. Its direction vector is

    theta_obs=cosh(t)e_phi+i sinh(t)e_phi_perp,

so the source exponential exp(-ik theta_obs.x) has real growth vector k sinh(t)e_phi_perp. Set b=(z^2/4)e^t. Absolute convergence of (5.10), using ALL positive and negative modes, gives

    |F_D(phi+it)| <= C_z [1+sum_(n>=1) n b^n/(n!)^2]
                    <= C'_z [1+sqrt(b) exp(2 sqrt(b))].              (5.12)

For the last inequality set x=sqrt(b) and bound sum_(n>=1) x^(2n-1)/((n-1)!n!) by exp(x)exp(x). Equality of this holomorphic series with the complete boundary-source transform follows first for real observation angle and then by analytic continuation; the factorial bound gives local uniform convergence for all finite complex angles.

Consequently, with tau=k sinh(t),

    limsup_(t->infinity) log^+ |F_D(phi+it)| / tau = 0.              (5.13)

But the geometric support function of this disk is a>0 in every direction. Its actual q_D is real analytic on the circle by its factorially decaying coefficients and is not identically zero; thus one can choose a supporting direction whose unique support point has q_D nonzero. Equations (5.10)--(5.13) still hold in that direction. The proposed positive support-rate lower bound therefore fails even with a nonzero actual normal derivative at the unique smooth support point and the exact original p.

This check keeps the complete boundary source and its regular Hankel part. It is precisely their complex oscillatory cancellation, not an omitted physical input, that prevents a Laplace principle based only on the maximum real exponent. The disk is used to reject a general analytic inference, not to substitute a disk uniqueness task for X0.

### 5.4 Exact status of the second attack

Established author calculations: (5.1)--(5.13) under their individually stated hypotheses. The full cutoff body term and full-kernel projection remain; arbitrary allowed geometry is covered by (5.1)--(5.6). The optional cap estimate explicitly retains its geometric condition and is not used to narrow X0. The disk calculation refutes the proposed source-growth lemma without a second-wall input. It does NOT exclude a stronger mechanism that uses BOTH complete original walls to obtain a different lower bound. No such independently source-linked lower bound has been derived here.

## 6. Scope, failed implications, and exact reproducibility

There is no new nonlocal configuration exclusion in this return. The nonzero original optical scalar is standard and exactly known; the new work here is its fully corrected adjoint calculation and the actual-p pressure test of the attempted complex-growth mechanism. Both are failure diagnoses, not general uniqueness claims or claims of literature novelty.

The first attack fails at the proposed passage from (4.1) to nonzero (4.6), after full-kernel correction. The second fails at the proposed geometric-support lower bound; (5.10)--(5.13) show that its version using only a smooth support point and actual nonzero source is false. These are distinct findings: missing evidence for the actual X0 incompatibility is not evidence that X0 uniqueness is false.

The same adjoint compatibility lemma applies separately to a complete X2 cell, without identifying the two fields in hidden fluid. No sum of overlapping cell extensions is treated as one field there. In a strictly nested comparison annulus, an outer-A/inner-B trace has no common endpoint jump, but its full-kernel compatibility conditions and the unknown nonvanishing in (3.3) remain. Thus the endpoint defect alone proves neither N2 nor X0. M is not independently attacked here. Full X0, X2, N2, M and original CB2D all remain unproved.

Reproduction is analytic: check the weak Green sign in (3.2), the material/exterior normal reversal and the -d evaluation in (3.3), the two-dimensional flux coefficient in (4.1), the double-integral endpoint divergence in (4.2), the full matrix contraction (4.7), the cutoff derivatives and full projection in (5.2)--(5.6), then the cap orientations and BOTH terms of (5.9). For the exact method test, differentiate the disk series, check its Wronskian sign, and bound the complete integer-order Y series as above. There is no floating-point certificate, numerical optimization, finite-mode computation, or formal proof. Delivery scripts check file bytes/hashes and ledger structure only; their outputs are not mathematical evidence.

No nested model or new role was invoked. No nonauthor challenge or reconstruction is represented as completed by this author. The coordinator can use the separate challenge packet without being led to accept these calculations. Two fresh nonauthor full reconstructions would be required for a complete branch candidate; none exists here. A whole-problem verifier was not called. The inherited refused/absent memory and search operations were neither retried nor replaced by direct writes to their stores.

## 7. One first open arrow for the unchanged target

For the original fixed coefficient-one plane wave and an arbitrary surviving distinct nonnested legal pair satisfying X0, prove that the actual envelope q_* cannot simultaneously lie in the complete exposed conormal spaces R_C for EVERY cell of BOTH colors. In the tested adjoint formulation, this requires an independently established nonzero original-source pairing with an admissible full-kernel annihilator; neither (4.1) alone nor the rejected support-growth lemma supplies it.

This author return leaves that one arrow open and supplies the complete calculations and failures for coordinator confluence. It does not end the activation, pause a Goal, or authorize another round.
