# Complete incident derivatives and endpoint scope

The plane coefficient and direction are fixed by the task. The actual source family is g=epsilon q_z(u,chi)+t p. Its source derivative on a differentiable path is

    dot g=p-q_z+epsilon[R_z dot z+(partial_u q_z)dot u+i q_z dot chi].

Every term is retained. Setting s=epsilon dot z gives the coupled equation in SOURCE_SPECIFIC_ESTIMATE; it must be accompanied by dot z=s/epsilon for every t<1. Real z may diverge at t=1, but it must be finite at each earlier t and locally absolutely continuous for the chain rule. The chi speed changes the prescribed auxiliary source, not the fixed plane phase.

If the task's optional controls are added, write

    qtilde=q_z+sum_j alpha_j Q_j,z,
    Rtilde=R_z+sum_j alpha_j (partial_3-i)Q_j,z,
    partial_lambda qtilde=partial_lambda q_z
                        +sum_j alpha_j partial_lambda Q_j,z.

Then the COMPLETE equation is

    L^0 h+s M Rtilde
       +epsilon M(partial_lambda qtilde)dot lambda
       +epsilon sum_j dot alpha_j M Q_j,z
       =M(qtilde-p),       dot z=s/epsilon.                    (E1)

Here the real normal factors inside L come from the actual total field for the augmented source. They are not the zero-control normals if alpha is nonzero. Formula (A8)'s sign and compact-parameter analysis applies only to the specified zero-control q0 family; it is not automatically retained after changing that source.

Endpoint incidence requires epsilon sum alpha_j Q_j,z ->0 in the chosen X_L. Bounded real alpha_j are sufficient because all these translated finite regular fields have uniform fixed-X_L bounds, but boundedness is not shown by their small instantaneous increments. For controls c_j without the epsilon factor, one needs the complete c_j Q_j,z contribution to vanish. The role has integrated no such control path.

For the basic family, epsilon q_z ->0 uniformly over all real z while u stays in its compact allowed interval, so the source does tend to p. This old source fact does not prove geometry compactness, both wall conditions at a limit, smoothness, positive separation, different materials, or convergence of the complete outgoing solution. Those physical endpoint obligations remain open. No original-plane far-field equality is asserted.
