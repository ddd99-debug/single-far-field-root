# C086 R2: exact full-Cauchy incoming map and the failed phase repair

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE; original UNRESOLVED. This companion tests the original unperturbed geometry. It uses the complete true defect eigenspaces, every original wall including C, the actual U and its conjugate, and no changed incident experiment.

## 1. Physical spaces; no unproved continuation

Fix a hypothetical original same-data pair in the C084 reduction, including all retained C and all shared material in K. Let G_j be the connected true exterior and Omega_j=int(K) intersect G_j. For each nonempty Omega_j, the exact carrying C085 proof establishes

    U_j|Omega_j in E_k(Omega_j),
    conjugate(U_j)|Omega_j in E_k(Omega_j),

where E_k is the COMPLETE complex Dirichlet eigenspace in H0^1(Omega_j), of finite complex dimension m_j. Its whole zero-boundary and H0^1 proof uses the own-wall Lipschitz zero extension and a distance cutoff; it assumes neither smoothness of boundary(Omega_j) nor continuation across solids. Hidden common fluid is never equated merely from exterior equality.

Define X_j to be the vector space of bounded global Helmholtz fields v on the TRUE G_j, smooth up to every original wall, zero on EVERY such wall, whose restrictions to Omega_j belong to E_k(Omega_j). This definition only includes continuations that really exist; it does not assert that an arbitrary Dirichlet eigenfunction extends. The restriction map X_j -> E_k(Omega_j) is injective by unique continuation on connected G_j. Consequently dim_C X_j<=m_j. The actual U_j and conjugate(U_j) belong to X_j. X_j is closed under conjugation.

Boundedness is sufficient for the actual fields and our auxiliary countertest. It is not used to assume an L2 angular density. The incoming data below can always be viewed simply as a sequence; a distribution is asserted only in cases where its explicit expression proves that fact.

## 2. Full Cauchy extraction on an outer sphere

Choose R enclosing BOTH complete obstacles and all C. Use a real orthonormal spherical-harmonic basis Y_lm. For a genuine global field v let

    f_lm = integral_S2 v(R theta) Y_lm(theta) dS(theta),
    g_lm = integral_S2 partial_r v(R theta) Y_lm(theta) dS(theta).

In r>R the radial coefficient solves the Bessel equation and therefore has the exact form

    v_lm(r)=A^-_lm h_l^(2)(kr)+A^+_lm h_l^(1)(kr).

This uses both Cauchy data, not an interior DtN map at resonance. The Wronskian

    h_l^(1)(z) h_l^(2)'(z)-h_l^(1)'(z) h_l^(2)(z)=-2i/z^2

gives

    A^-_lm=(ik R^2/2)
      [h_l^(1)(kR) g_lm-k h_l^(1)'(kR) f_lm].             (1)

Equivalently, with t_l=k h_l^(1)'(kR)/h_l^(1)(kR),

    A^-_lm=(ik R^2/2) h_l^(1)(kR)(g_lm-t_l f_lm).       (2)

The denominator is nonzero for real kR>0 by the real j_l,y_l Wronskian. Thus this is exactly the full exterior forcing g-Lambda_out f, coefficient by coefficient.

Define the incoming sequence mu_lm=A^-_lm/(2pi i^l). The standard plane-wave expansion, which follows by separation into regular spherical harmonics and normalization at the origin, is

    exp(ik x dot d)
      =4pi sum_lm i^l j_l(kr) Y_lm(theta)Y_lm(d).

Since j_l=(h_l^(1)+h_l^(2))/2, the original physical condition U_j=p_d+s_j, s_j outgoing, is exactly

    mu_lm(U_j)=Y_lm(d)                                  (3)

for EVERY l,m, not just finitely many. It is the coefficient sequence of delta_d.

The map X_j -> {incoming sequences} is linear and injective. If all A^- vanish, the exterior field consists of outgoing modes; the smooth sphere traces give the usual convergent outgoing spherical expansion outside a larger sphere, hence the Sommerfeld condition. The all-wall homogeneous exterior Dirichlet uniqueness then gives v=0 on G_j. Thus the finite interior space produces a finite-dimensional incoming image, but this argument says nothing about decay of its columns in l. Our exact countertest shows those columns can be atomic.

No free density occurs in (1): f and g are the actual Cauchy traces of a global field satisfying every physical wall. Prescribing an arbitrary eigenfunction or incoming column without constructing that global field would omit the main compatibility requirement.

## 3. Exact conjugation and the actual second phase

Write the actual outgoing far field as

    s_j(r theta)=exp(ikr) f_infinity(theta)/r+O(r^-2).

Its real spherical-harmonic coefficients obey

    A^+_lm(s_j)=k i^(l+1) f_infinity,lm,

because h_l^(1)(kr)~(-i)^(l+1) exp(ikr)/(kr). Conjugating turns h^(1) into h^(2); formula (1) therefore yields

    mu_lm(conjugate(s_j))
      =-(ik/(2pi)) (-1)^l conjugate(f_infinity,lm).

Consequently the ACTUAL conjugate total field has incoming distribution

    mu(conjugate(U_j))=delta_(-d)+g,
    g(omega)=-(ik/(2pi)) conjugate(f_infinity(-omega)).   (4)

The function g is smooth, indeed real analytic, by the outgoing Green representation on an enclosing sphere. Since the hypothetical pair has the SAME f_infinity, it has the SAME derived g.

For clarity, the conjugate field can be identified with a legitimate physical solution for the auxiliary incident function

    p_(-d)+H_g,   H_g(x)=integral_S2 exp(ik omega dot x)g(omega)dS.

Subtracting this incident function from conjugate(U_j) cancels every incoming coefficient, so the difference is outgoing. All actual wall values remain zero. Uniqueness identifies the solution. This is a mathematical consequence of the actual data, not an extra measurement or a freely chosen illumination.

It supplies exactly conjugate(U_j), already present in the real Dirichlet spectrum. Applying conjugation again returns U_j. It generates no third independent eigenmode. In particular one cannot subtract the term H_g and conclude that the pure opposite plane alone matches: equality for H_g by itself was never established.

Equations (3)-(4) immediately give independence of U_j and conjugate(U_j): a zero linear combination of their incoming distributions has atomic parts alpha delta_d+beta delta_(-d), while the remaining beta g is smooth. Since d and -d are distinct points of S2, alpha=beta=0. This recovers the carrying m_j>=2 condition using complete Cauchy data and the exact far-field normalization. It is not claimed as a new uniqueness theorem.

## 4. Hostile test and what survives

The complete construction STATIC_SPECTRAL_COUNTERTEST.md has m=1 and an entire actual continuation whose incoming measure is a finite positive atomic sum. Its all-wall Cauchy data satisfy (1), with the original fixed k, a nonempty genuine C, actual q on every wall, and zero scattering. Thus the proposed regularity conclusion fails even for a simple eigenspace and globally entire continuation.

It does not have the original two-phase rank, and it does not have the single atom delta_d as illumination. These two omissions are stated, not repaired by a formal complexification. Multiplying its real field by a complex scalar still gives one complex eigendirection and dependent real phases. Differentiating directions or translating the illumination would change wall traces and is not allowed to create further eigenfunctions.

The tested alternative was to add the complete Cauchy relation and conjugation. That repair yields (1)-(4), actual injectivity and the true two-dimensional phase reserve; it does not yield angular regularity or exclusion of delta_d. A finite-dimensional sequence space can contain a singular column. The exact auxiliary example establishes that this is a real PDE issue, not merely an abstract angular example.

## 5. Classical static consequence retained only as context

On EACH connected component V of a genuine Omega_j, the restrictions Re U_j and Im U_j are independent. A dependence on nonempty V continues to all of connected G_j and contradicts the coefficient-one traveling plane plus O(1/r) scattering. The same distance cutoff gives H0^1(V). Therefore k^2 is not the simple first Dirichlet eigenvalue of V; each nonzero real phase projection changes sign.

Applying the classical two-nodal-part Faber-Krahn/Krahn-Szego argument gives

    |V| >= 8 pi^4/(3 k^3),

and in particular a finite packing bound for the number of components in a fixed bounded K. This is the familiar second-Dirichlet-eigenvalue smallness mechanism, already acknowledged in Ikehata arXiv:1912.05139 and the earlier project route identified by the lead. It is NOT a new principal output, is not used in the countertest proof, and does not eliminate large original configurations. We did not promote it as a new result or expend a separate proof packet on it.

## Dependencies and exact first unsupported arrow

Exact inherited dependency: staged_continuation/terminal_stage_20260926f/carrying_inputs/C085_PROOF.md, module titled "Full author proof: actual common-background deformation obstruction", Lemma 1 (rough bounded defects and complete real eigenspaces) and Lemma 4 (actual traveling-plane reserve). The current argument reuses only their actual unperturbed conclusions and ordinary fixed-obstacle forward uniqueness/analyticity. No C085 perturbation or repair hypothesis is introduced.

First unsupported original implication:

    finite full E_k(Omega_j) + every actual wall + the full exterior
    Cauchy relation (1)  ==>  delta_d absent from the compatible incoming image.

We have no proof of that implication and no original admissible counterpair. The exact countertest rejects only its proposed shortcut through angular regularity absent the original phase/input restriction.

A useful next check is the lead/R4's genuinely static restrictions that use the specific finite set of incidence directions. Our construction gives a complete physical stress test against deleting the directional hypothesis; it should not be reused as a substitute for the original single-plane target.

