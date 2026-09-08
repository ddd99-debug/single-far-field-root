# Polynomial incident paths in the fixed-domain proof

This independent clarification accompanies the complete new curved-incident proof and the full M39 fixed-domain/collar proof. It supplies the changes to the latter when its incident right side has degree two or three. It does not extend the small-parameter result to epsilon=1.

Fix either R=a or R=b and a fixed outer sphere S>b+1. Let X be the H1 space on R<r<S with zero inner Dirichlet trace. Use the actual smooth real radial graph map, equal to the identity near S. Denote the corresponding pulled-back Helmholtz form by A_epsilon:X->X*, including the unchanged exact outgoing DtN T at S. Its uniformly elliptic coefficients are smooth in epsilon in each fixed spatial norm. The complete M39 argument proves A_0 is invertible and, on one sufficiently small interval, A_epsilon is invertible with a smooth operator inverse. That argument does not use the incident field to establish invertibility.

Write coefficient, not derivative, expansions

    A_epsilon=A_0+epsilon A_1+epsilon^2 A_2+O(epsilon^3),
    v_epsilon=v_0+epsilon v_1+epsilon^2 v_2+epsilon^3 v_3,
    L_j(w)=<partial_r v_j-T v_j, trace w> on S.

For the quadratic path v_3=0. For the endpoint-preserving path v_3=-v_2. All four v_j are entire Helmholtz fields, and hence their fixed-sphere Cauchy traces are smooth. These define bounded anti-linear functionals on X. The actual material solution is

    u_epsilon=A_epsilon^{-1}(L_0+epsilon L_1+epsilon^2 L_2+epsilon^3 L_3).

Consequently it is smooth in epsilon with values in X, and its first three coefficients satisfy exactly

    A_0u_0=L_0,
    A_0u_1=L_1-A_1u_0,
    A_0u_2=L_2-A_1u_1-A_2u_0.

The only new term compared with the linear-incident version is L_2 in the last equation. The cubic L_3 does not change these three coefficients. Smooth Dirichlet regularity at the fixed inner sphere, and gluing across S to the outgoing part plus the corresponding incident coefficient v_j, prove that all u_j are smooth on a fixed closed extended annulus. The original homogeneous-kernel, coercivity and Fredholm argument are unchanged.

Set e_epsilon=u_epsilon-u_0-epsilon u_1-epsilon^2u_2. The operator Taylor formula gives ||e_epsilon||_H1=O(epsilon^3). Its inner trace is zero. Its volume equation has a smooth forcing O(epsilon^3) in each fixed spatial Sobolev norm, by subtracting the three exact coefficient equations. Near S, all deformation coefficients are identically those of the identity map. The correct outer condition on the remainder is

    partial_r e_epsilon-T trace e_epsilon
       =epsilon^3(partial_r v_3-T v_3).

Thus the incident remainder is zero for the quadratic path, but is generally **not zero** for the endpoint-preserving cubic path. No zero-incident-remainder sentence from the linear proof is being applied to that cubic path.

For the cubic case, extend e_epsilon across S as

    epsilon^3 v_3 + P_S(trace e_epsilon-epsilon^3 trace v_3),

where P_S is the bounded outgoing Poisson extension of the full M39 collar supplement. Its H1 norm in a fixed exterior collar is O(epsilon^3), since the trace term is O(epsilon^3) in H^(1/2) and v_3 is fixed smooth. The displayed boundary condition matches both traces and weak normal derivatives. The glued field solves the homogeneous Helmholtz equation near S, so interior regularity yields O(epsilon^3) in each fixed higher norm there. At the inner boundary the zero-Dirichlet remainder and uniformly elliptic local estimates give the same bound; a finite patch cover finishes the strong Taylor expansion. The quadratic case is the special case v_3=0.

The Eulerian coefficient formulas at the inner sphere therefore hold with the same exact factors:

    U_1+f partial_r U_0=0,
    U_2+f partial_r U_1+g partial_r U_0
                           +(f^2/2)partial_r^2 U_0=0.

Here U_1=W_p-U_0 and U_2=Z have incident coefficients v_1=p-U_0 and v_2. The formal second-order solution has those same incident coefficients and smooth boundary data. Their differences from the actual coefficients are outgoing with zero inner trace, so the physical outgoing Dirichlet uniqueness theorem identifies them. This is applied separately at R=a,b to identify one common V_p and one common Z^s; it does not identify the complete nonzero-epsilon scattered fields.

Finally the scattered trace on S is gamma(u_epsilon-v_epsilon). Its degree-two Taylor remainder is

    gamma e_epsilon-epsilon^3 gamma v_3=O(epsilon^3)

in H^(1/2). The fixed smooth-kernel far-field formula, with T applied to this trace, is bounded from H^(1/2) to every fixed C^m(S^2). Therefore the scattered far fields have O(epsilon^3) remainders for both paths. Constants may depend on m and on the fixed incident correction; neither boundedness of v_2 on all real space nor an L2 Herglotz density is needed.
