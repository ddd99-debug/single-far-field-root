# I-001: What survives a same-object difference

Author I, run 20261013T041641Z; RH_MODE=RETHLAS_ONLY, HISTORY_AWARE.
Requested gpt-6-astra / ultra, fork_context=false; effective backend and priority inheritance UNKNOWN. No descendants. FRESH_NOT_SUBMITTED; NOT_FORMALIZED.

## Statement and hypotheses

Use exactly J-U001: fixed k>0, d in S^2, p=exp(ik d.x) with coefficient one; two lawful smooth CB obstacles; their actual own-exterior Dirichlet fields U_j=p+s_j; equal full FF4 far fields. Let E be the unbounded common-fluid component. Normals nu_j point from material into own fluid and q_j=partial_nu_j U_j. No equality of fields outside E is assumed.

Let a_j be U_j on G_j and zero on the material, and V=a_1-a_2. Define the locally integrable zero-extended tensors and currents

    K = 1_G1 T(U_1) - 1_G2 T(U_2),
    J = 1_G1 Im(conj(U_1) grad U_1)
                      - 1_G2 Im(conj(U_2) grad U_2),
    T(u)=2 Re(grad u tensor grad conj(u))
                           -( |grad u|^2-k^2|u|^2 ) Id.

Then V, K, J have bounded support, and in distributions

    (Delta+k^2)V = q_1 delta_Gamma1 - q_2 delta_Gamma2,
    div J=0,
    div K=nu_1 |q_1|^2 delta_Gamma1
                                -nu_2 |q_2|^2 delta_Gamma2.       (1)

Thus every real smooth vector test X near that support satisfies

    integral_Gamma1 (X.nu_1)|q_1|^2
       - integral_Gamma2 (X.nu_2)|q_2|^2
                = - integral_R3 K:DX.                            (2)

The right side contains all material-discrepancy and hidden-common-fluid contributions. There is no sign conclusion in (2).

## Complete derivation

The zero Dirichlet trace implies a_j is locally H^1 and grad a_j=1_Gj grad U_j. Integration by parts on the smooth own exterior, whose inner outward normal is -nu_j, gives (Delta+k^2)a_j=q_j delta_Gammaj. Subtraction proves the first identity. For a smooth Helmholtz field, direct differentiation gives div Im(conj(U)grad U)=0 and div T(U)=0. At its Dirichlet wall, grad U=q nu, so its current is zero and T(U)nu=|q|^2 nu. Since grad 1_G=nu delta_Gamma, zero extension gives the last two identities. This argument is done on each smooth own domain separately; it requires no regularity or finite number of intersection cells.

Beyond an enclosing ball both points lie in E and Rellich equality gives U_1=U_2 with equal derivatives. Therefore all three differences vanish identically there. Testing the tensor identity with X times a cutoff equal to one on their support proves (2); no infinity term remains. The source equation also gives, for every entire smooth Helmholtz test phi,

    integral_Gamma1 q_1 phi = integral_Gamma2 q_2 phi.              (3)

Indeed choose a cutoff equal to one on the supports of V and the sources, and transfer Delta+k^2 to the test. Formula (3) is bilinear: no conjugation is implicit. For phi=exp(-ik theta.x), it is precisely the complete far-field source equality, with F_j(theta)=-integral_Gammaj exp(-ik theta.x)q_j. It is not extra measured incident data.

## Nonautomatic implication attempted, and exact first gap

One might try to keep a positive common collar contribution while subtracting the two full multiplier identities. This does not work for a common X and common scalar weight: the integrands on E agree pointwise, so every collar in E cancels together with the common exterior tail. The surviving signed bulk is

    integral_(D2 intersect G1) T(U_1):DX
     - integral_(D1 intersect G2) T(U_2):DX
     + integral_H [T(U_1)-T(U_2)]:DX,

where H=(G1 intersect G2)\closure(E), modulo boundary null sets. The complete own-wall terms on the left of (2) survive. A shared exposed wall patch with matching sides and identical actual Cauchy data can cancel, but no such identification is made on general contacts or hidden walls.

The first unsupported arrow is: this surviving signed expression has a sign or upper bound incompatible with the original-p source. Equations (1)--(3) supply no such bound. In particular J is not the positive-current or energy expression of V alone. With W=(a_1+a_2)/2,

    J=Im(conj(W)grad V+conj(V)grad W).

Dropping either polarized term changes the actual object. The analogous tensor polarization is also indefinite.

## Own-fluid, source and tail checks

Every U_j is evaluated only on G_j. The extension is a mathematical distribution, not a physical solution in a solid. Both original complete sources remain. No shell spectral component, hidden component or angular far-field mode has been truncated. There is no small-tail approximation: cancellation outside a ball is exact. CB connectedness has not yet been used; these necessary identities hold for the larger smooth scattering class too, and hence cannot by themselves certify CB uniqueness.

## Dependencies, scope and next executable deduction

Dependencies: the actual scattering contract and Rellich equality as explicitly supplied in J-U001, smooth own-wall traces, distributional integration by parts, direct differentiation. No foreign acceptance is a premise.

Next: reconstruct the transverse multiplier in foreign 06 part 3 using the full round34 proof, and determine its exact filled-domain and wall terms. In parallel bind all four staged foreign S/P byte strings to the indexes and distinguish locally available original returns from mere return-hash references.

Reproduction: differentiate the displayed T and current, use grad U=q nu at each own wall, and test the three distribution identities. No computation, fresh verification or formalization is claimed.

Verdict: CHECKPOINT. N/X/CB/SC remain OPEN.
