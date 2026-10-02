# Root reading copy

Detailed native-relative links in this document resolve from `topology_T006/`; the complete original and referenced dependencies are preserved there.

# Exact incident-control chain and endpoint

For zero controls the differentiated exact state equation is

    L^0 h+s M R_z+epsilon M[(partial_lambda q_z) dotlambda]=e,
    ell(h_A)=0, R_z=partial_z q_z, dotz=s/epsilon.

This is the supplied necessary equation, not a new existence theorem. The actual source coordinate z must be locally absolutely continuous and finite for every t<1. Algebraic solvability of a bordered equation does not integrate it.

For permitted real finite controls alpha_j set H=q_z+sum alpha_j Q_j,z. The complete equation is

    L^0 h+s M[partial_z q_z+sum alpha_j partial_z Q_j,z]
      +epsilon M[(partial_lambda q_z+sum alpha_j partial_lambda Q_j,z)dotlambda]
      +epsilon sum dotalpha_j M Q_j,z = M(H-p).

Every column is evaluated using the actual geometry and the same actual field. Terms proportional to alpha vanish at the zero-control seed but may not be dropped elsewhere. Neither s nor an increment in alpha is an independently prescribed final source.

For the stated finite regular q0 family, epsilon q_z tends to zero in every fixed local analytic source norm as t tends to one, for arbitrary real z(t) and bounded lambda. This source fact is inherited in its exact proved scope from C100 and can be checked directly by the finite sin/cos formulas and a larger complex ball. It provides no shape compactness. With extra controls one must also prove epsilon sum alpha_j Q_j,z tends to zero. Bounded alpha is sufficient; no such bound is automatic.

The lead's exact amplitude test shows why a convenient additional column does not solve this obligation. Suppose an actual zero-control state at t0>0 is given. Fix its geometry, center and lambda and enlarge the source by beta q_z, where beta(t)=epsilon0 t/(t0 epsilon). Then g(t)=(t/t0)g(t0), the complete field scales identically, and both walls remain exactly zero with zero geometric cost. But epsilon beta q_z tends to (epsilon0/t0)q_z, not zero. The endpoint is not p. This conditional calculation does not construct the starting state and does not claim that beta q_z is one of the authorized Q1,Q2 controls. It rejects that enlarged amplitude strategy precisely because of its actual endpoint source.

No new incident-control strategy in this stage meets all source, geometry and physical endpoint requirements.
