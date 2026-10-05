# Bounded final check: finite protection of beta without a shape-velocity bound

This responds to the lead's final requested check. No further counterexample is proposed. It gives a finite local scalar protection test. It does not provide a full real augmented inverse, a new state, or new protected t coverage.

## Answer and exact limitation

One CAN protect beta locally from actual finite geometry/source displacements plus an ordinary A-forward inverse bound, without first bounding the full real correction velocity W. The estimate below avoids differentiating the unknown correction. It is not a bound from the original plane coefficient alone: the entire auxiliary source, current controls, actual source-center transformation and actual A response must remain. It also does not say that an unsolved real correction has a small displacement. That latter cost is precisely what the missing full real estimate would have to supply.

## Exact finite flux identity

Take two actual trial states S0,S1 with A_i strictly inside B_i and actual total fields U_i=I_i+P_Ai[-I_i|Ai]. Work in one fixed physical coordinate frame. Choose a compact collar containing boundary B0 and the symmetric difference B1 triangle B0, wholly in the common fluid of A0 and A1. Such a collar is protected by the original positive gap and sufficiently small actual inner/outer displacements. All comparisons below are made only there.

Put

    J_i=integral_(boundary Bi) partial_nBi U_i dS,
    kappa_i=conjugate(zeta_i)exp(-i chi_i), beta_i=Im(kappa_i J_i).

For k=1, the divergence theorem on the oriented difference of the B domains gives

    J_1-J_0 = integral_(boundary B0) partial_nB0(U_1-U_0)dS
               -integral_(B1-B0 signed) U_1 dx.             (1)

For original k, multiply the volume term by k^2. To justify (1) when the B walls cross, apply the distributional divergence theorem to their indicator-function difference, supported in the stated common-fluid collar where Delta U1=-U1. This argument does not require transverse wall intersections. No value of U_i in its own material A_i is used. The fact that B1 is a material for its own positive problem does not prevent U_A1 from being defined in this collar: strict nesting places it in the actual A1-fluid. No B-forward field is evaluated inside B.

With A_B0 the area of B0, V_sweep=Vol(B1 triangle B0), and suprema taken on that collar/reference wall,

    |J_1-J_0|<=A_B0 ||partial_nB0(U_1-U_0)||_infinity
                                    +k^2 V_sweep ||U_1||_infinity.

Consequently

    |beta_1| >= |beta_0|-|kappa_1-kappa_0||J_0|
       -|kappa_1|[A_B0 ||partial_nB0(U_1-U_0)||_infinity
                                    +k^2 V_sweep ||U_1||_infinity]. (2)

This is an endpoint identity and bound. It contains no W. A pathwise version applies the same test at every intermediate state; an endpoint check alone does not protect the intervening path.

## Ordinary forward estimate for the two field quantities

Here is a complete operator accounting that makes (2) a physical-geometry/input test, rather than a hidden full-real-response assumption. Use the SAME full combined-field representation as the read C111 collar and C095 an:cfie. Pull both inner boundaries to the same reference sphere. Let

    T_i=1/2+K_Ai-i S_Ai, f_i=I_i composed with X_Ai,
    phi_i=-T_i^-1 f_i, K0=||T_0^-1||_(L2->L2), DeltaT=T_1-T_0.

These are ordinary complex exterior forward operators, unrelated to the real shape operator. At this S0 their bounded inverse is provided by the actual old physical construction. If

    theta=K0||DeltaT||<1,

then the Neumann formula gives ||T_1^-1||<=K0/(1-theta), and subtracting their exact density equations gives

    ||phi_1-phi_0|| <= K0/(1-theta)
                  [||f_1-f_0||+||DeltaT|| ||phi_0||],
    ||phi_0||<=K0||f_0||.                                (3)

The sign in the difference identity is T1(phi1-phi0)=-(f1-f0)-DeltaT phi0. Thus (3) does not use a derivative of the unknown walls.

Let L_i be actual separated combined-potential evaluation into the supremum norm on the common collar, and N_i its derivative in the FIXED normal n_B0 evaluated on B0. Their kernels include the true source normals and area densities. Positive inner-to-collar clearance bounds the kernels and all the displayed finite derivatives. In particular

    ||U_1||_infinity<=||I_1||_infinity+||L_1|| ||phi_1||,
    ||partial_nB0(U_1-U_0)||_infinity
       <=||partial_nB0(I_1-I_0)||_infinity
          +||N_1|| ||phi_1-phi_0||+||N_1-N_0|| ||phi_0||. (4)

All quantities in (3)--(4) are the actual incident traces, finite geometry/kernel differences, and an ordinary base forward inverse. Their finiteness and local continuity follow directly from the complete CFIE proof already read: near-diagonal pulled kernel differences are bounded by C||Delta X_A||_C2/|omega-omega'|, giving an L2 operator bound by the two Schur integrals; separated evaluation kernels and their normal derivatives are uniformly smooth. Their changes have finite Lipschitz bounds on a retained geometry/source compact. These estimates retain all degrees. No analytic critical-width inverse or two-row core estimate is used.

The source difference I1-I0 includes the full affine (1-t)q_z+t p, controls c_j Q_j,z, and the once-recovered center. On a fixed compact it is bounded by the actual parameter changes using the explicitly entire formulas and their finite derivatives in derivation002. If the frame is changed, both walls and field/phase must first be transformed by the exact map; one cannot keep the old incident while translating only the geometry.

Equations (2)--(4), with right-side variation at most |beta0|/2, prove |beta1|>=|beta0|/2. They require the actual initial nonzero beta0 (old proof supplies it), actual geometry/source displacement, and a paid ordinary forward neighborhood. They do not give a favorable new numerical radius, nor a guarantee based just on t or 1-t.

## What remains and what does not

It would be circular to derive a step-size bound by integrating (18) of derivation002 while assuming an unproved uniform bound for W produced by the desired real inverse. The finite estimate above avoids that circularity for the SCALAR beta test. It still needs bounds on the actual finite corrections before it can certify a proposed chart or predictor. Those bounds have not been obtained beyond OLD seed-smallness coverage in this author task.

Thus beta is not an additional demonstrated physical obstruction at S0. Inside the old domain both it and nonlinear closure already have full proofs. Outside the old premise, the first unsupported arrow remains the useful complete current-state real augmented inverse on the critical analytic scale. No further exploration is undertaken here; the author closes at this concrete mechanism boundary with accurate scope and pending-request accounting.
