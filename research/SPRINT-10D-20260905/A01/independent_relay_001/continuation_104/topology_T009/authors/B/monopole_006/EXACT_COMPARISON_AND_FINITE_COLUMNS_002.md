# B006 refinement: explicit physical limits and the three real columns

AUTHOR_RESEARCH / NOT_SUBMITTED. PROOF.md and SHARED_RECONSTRUCTION_001.md remain unchanged. This refinement is after reading the FULL lead/MONOPOLE_LOAD_DRAFT_007.md and ROOT_MONOPOLE_LIMIT_ADDENDUM_003.md. It supplies two more elementary routes for the same source-specific assertions. It adds no normal-response norm bound.

## 1. Exact comparison fields: no derivative of SECTION or of the forward map is needed

Keep all definitions and actual old-state hypotheses in PROOF.md. For j=0,3 define on the complement of its explicit center

    V_j,z(x)=e^(-iz) phi_j(|x+z e3|)P_j((x3+z)/|x+z e3|).

For j=0 use P0=1. Its difference from h_j,z is the known outgoing multipole e^(-iz)i j_j(a)H_j(|x+ze3|)P_j(...). Its only singularity is at -z e3. Since |z|=O(t) and the actual inner radial graph has minimum radius greater than a/2 for small t, this point is strictly INSIDE A. Hence V_j,z is independently defined on the ENTIRE actual exterior of A, solves Helmholtz there, and differs from the stipulated entire incident by an outgoing field. We have not extended an unknown physical solution through any solid.

Uniqueness of the actual exterior Dirichlet problem gives the exact identity on that entire fluid, and hence on the actual B wall,

    U_A[h_j,z]=V_j,z+P_A[-V_j,z|A],
    M_S h_j,z=V_j,z|B-E_S(V_j,z|A).              (E1)

Let rho_i,n/t_n->h_i in C2 and z_n/t_n->Z. Set k_i=h_i+Z mu. The seed boundary values phi_j(a)=phi_j(b)=0 annihilate the first-order variations of the phase and angular factor. Ordinary Taylor of the EXPLICIT smooth formula near each seed sphere gives, on the whole reference sphere,

    V_0,z|A /t -> gamma k_A,   V_0,z|B /t -> alpha k_B,
    V_3,z|A /t -> gamma P3 k_A, V_3,z|B /t -> beta P3 k_B. (E2)

Here gamma=-a^-2, alpha=-(ab)^-1, beta=-1/(b^2E3). In particular the synchronized shift has the PLUS sign k=h+Z(mu,mu). The -i h_j part of the source derivative is present in the exact phase and produces zero first boundary term, because phi_j vanishes on the reference wall. Formula (E2) retains all angular modes of h_i.

The complete outgoing operator E_S, pulled with the actual surfaces to the two spheres, is uniformly bounded on L2 boundary data and converges in operator norm to E0. This is the C103 complete combined-field continuity proof: the pulled inner operator converges in L2 operator norm by the weak-singular kernel estimates, its full spherical inverse is bounded in ALL harmonics, and separated outer observation has a smooth kernel. Surface Jacobians converge uniformly. Applying this continuity to the NORMALIZED boundary data in (E2), which are bounded and converge, yields

    M_S h0,z/t -> L0 k=-gamma E0 k_A+alpha k_B,
    M_S h3,z/t -> L3 k=-gamma E0(P3 k_A)+beta P3 k_B. (E3)

It also yields ||M_S h_j,z||_L2<=Ct from the unnormalized O(t) boundary values. Multiplication by e^(i chi_n)/zeta_n is uniformly bounded and converges along parameter subsequences. No rate of convergence or derivative of chi_n,u_n is required. A unitary area pullback multiplies limiting outer functions by the same fixed factor b; one can divide that factor when writing (E3). Its variable density contributes no new leading term because the unpulled seed trace is zero. The inner Jacobian is already inside the complete E_S pullback.

Thus both the monopole trace limit and the full affine identity

    L0 k+zeta L3 k+e^(-i chi)M0p=0                 (E4)

follow from (E1)-(E3) and the actual full zero equation, with only ordinary explicit boundary Taylor and full forward continuity. They do NOT require a Frechet Taylor theorem for SECTION, a differentiable selected branch, or any generic shape second derivative. The t factor on the plane needs only M_Sp->M0p.

The trace contradiction in PROOF Section5 can now be read using (E3)-(E4). The entire monopole kernel forces k to degrees0,3, after which (E4) contradicts degree7. The optional Hadamard step can be omitted. Thus no additional normalized eigenbasis H2 convergence claim is needed as a premise of this proof. We do not certify such a claim merely because the root addendum proposes it; it is a separate spectral reconstruction if retained elsewhere.

## 2. Full real finite-column family and a uniform reconstruction estimate

Keep the EXACT actual high/real residual equation from PROOF Section2. Write

    psi_j,S=-(e^(i chi)zeta/c0)(Pj-omega_j P0),
    W_S=epsilon M_S H_z,
    T_S(C,s)=sum_(j=1,2) C_j psi_j,S-s W_S,
    M_S f+L_S X=T_S(C,s).                         (E5)

C_1,C_2,s are real. All actual weighted constant terms, angular pullbacks, surface areas and source-center terms are retained in (E5). Here C denotes the shape-only complete high-solve compatibility convention, not coefficients of an arbitrary added complex field. If an augmented-Q convention is used instead, its actual finite source-response columns must be kept and its coordinate transformation identified; it cannot silently replace (E5).

Use one fixed whole-wall L2 pullback. At the seed, omitting the harmless common pullback factor b,

    psi_j,0=-(e^(i chi)zeta/c0)Pj,
    W_0=e^(i chi){i H_0(a)Delta_1 P1
        -i zeta H_3(a)[(3/7)Delta_2 P2-(4/7)Delta_4 P4]}.

The coefficient of P4 in W_0 is

    w4=-(4/7)e^(i chi)zeta H_3(a)phi_4(b)/H_4(a) !=0. (E6)

Its modulus has a uniform positive lower bound on the compact old cylinder. For a vector T_0(C,s), its P4 coefficient equals -s w4. Boundedness of the degree4 coefficient functional on whole L2 first gives |s|<=K||T_0(C,s)||. Subtracting this bounded multiple of W_0 leaves C_1 psi_1,0+C_2 psi_2,0. Orthogonality of P1,P2 and the uniform bounds on |zeta|/c0 then give

    |s|+|C| <= K ||T_0(C,s)||_L2.                 (E7)

This is an exact finite-column estimate inside the whole function space, not a truncated scattering solve or a guessed rank. It proves uniform independence over the REAL coefficient space; no free complex source coefficient is introduced.

On the actual old states, the normals and their true surface measures converge uniformly to the seed ones, by the already retained full physical normal estimates. The weighted ratios omega_j therefore converge to zero with their denominators bounded away from zero. The transported angular basis converges to the spherical basis, and the outgoing trace/source continuity gives W_S->W_0. Actual area-unitary factors also converge. These facts imply T_S->T_0 in operator norm from finite-dimensional R3 to whole-wall L2, uniformly on the compact old cylinder. Choosing the old neighborhood small enough that the perturbation is less than half the seed lower bound in (E7) gives

    |s|+|C| <= K1 ||T_S(C,s)||_L2
              <= K1(||M_S f||_L2+K_L||X||_(L2 pair)). (E8)

The last constant K_L bounds the COMPLETE L_S from the two physical L2 wall spaces to outer L2. It follows from uniformly bounded actual normals and separated E_S. No estimate of the infinite high inverse is used in (E7)-(E8). Existence and the exact residual structure of that high solution still have their original full old-inverse hypotheses; these are not removed.

## 3. X-only lower bound without using a high-inverse norm estimate

Suppose, for the determined f=e^(i chi)h0,z/zeta, that X(f)/t->0 on actual old states. The exact comparison gives ||M_S f||=O(t), so (E8) gives C,s=O(t). Passing to subsequences yields c=lim C/t and A=lim s/t. Neither limit is forced to be zero.

Divide (E5) by t, insert (E3), retain the phase, then multiply the equation by zeta e^(-i chi). The limit is precisely

    L0 k+A zeta M0D(h0+zeta h3)
                     =-(zeta^2/c0)(c_1P1+c_2P2). (E9)

The weighted constant term was retained before the limit: omega_j->0 and C/t is bounded, so it disappears here. The complete source-center term has degrees1,2,4 by the explicit recurrence, not a freely chosen load. Thus L0 k has no degree l>=5. Reality of BOTH k_A,k_B and the nonzero imaginary multiplier in EVERY such degree imply that k has support<=4. This support statement concerns the limiting ACTUAL STATE wall velocities only.

In (E4), L0 k+zeta L3 k now has degree<=7; the unchanged complete plane has nonzero degree8, as proved by the full radial energy identity with 72-r^2>0 on the shell. Contradiction. Therefore the X-only lower bound (6.1) in PROOF.md holds under its old attained-state and complete reconstruction hypotheses, using (E8) instead of the high-inverse estimate (4.1). The conservative X+C conclusion follows immediately.

This refinement does not prove a lower bound for C alone. It does not give a new high inverse, nonlinear correction, finite-target region, numerical constant or cumulative upper budget. In particular it says nothing about a normal-radiation norm without a separately proved correct-order uniform inverse; no such bound is added.

## 4. Exposure and first remaining arrow

The finite-column suggestion and the exact comparison were received from the lead/root after the first B006 proof. Their FULL staged files were read and independently expanded above. These are shared author inputs, not accepted theorems or independent reviews. The source-center counterexample remains intact; neither refinement resurrects the rejected inference s/t->0 from centering.

The remaining joint arrow is unchanged: cancel both complete legal-source core rows with useful full nonlinear analytic/geometry budgets on attained states beyond old SECTION. The normalized specific monopole cost is non-negligible, but no new physical zero state follows.
