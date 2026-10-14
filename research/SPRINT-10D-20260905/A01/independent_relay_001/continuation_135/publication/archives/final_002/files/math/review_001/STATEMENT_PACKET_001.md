# C135 packet 001: an exact compatible dipole countertest

Status: AUTHOR_CANDIDATE; frozen for external independent review. RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY. This packet contains no claim of native acceptance, formalization, or root adjudication.

## Scope

This theorem refutes only the stronger assertion that the **whole** singular angular quotient of a complete two-wall compatible space has dimension at most one, and the inference that a divergence-free two-field current with zero value and first normal derivative on both walls must vanish. The singularities constructed below are **first derivatives of Dirac masses**. They are not order-zero atoms plus a smooth density. This theorem does **not** refute T_rank, T_N, or uniqueness for the prescribed coefficient-one plane wave.

## Definitions

Fix any k>0 and d in S^2. Choose real orthonormal v_1,v_2 in d-perp, and write x_j=x dot v_j, z=x dot d, R=|x|, r=(x_1^2+x_2^2)^(1/2). Use standard sphere area dS and

    H alpha(x)=<alpha(omega), exp(ik omega dot x)>.

Let X_j be the tangent rotation vector field

    X_j(omega)=(omega dot d)v_j-(omega dot v_j)d,
    <X_j mu,phi>=-<mu,X_j phi>.

It has zero surface divergence. Thus this distributional definition agrees with ordinary differentiation X_j h for a smooth density h.

Choose nonnegative C-infinity caps eta_(epsilon,d), of total mass one, invariant under rotations fixing d, supported where dist_S2(omega,d)<epsilon; set eta_(epsilon,-d)(omega)=eta_(epsilon,d)(-omega). Here 0<epsilon<pi/4. Put

    mu=delta_d-delta_-d, mu_epsilon=eta_(epsilon,d)-eta_(epsilon,-d),
    beta_j=(i/(2k))X_j mu,
    alpha_(j,epsilon)=-i(omega dot v_j)/(4pi)
                       +beta_j-(i/(2k))X_j mu_epsilon.

Let j_0(t)=sin(t)/t and j_1(t)=sin(t)/t^2-cos(t)/t, with their regular values at zero. Define the real axisymmetric function M_epsilon by H mu_epsilon=i M_epsilon and set

    W_epsilon=[partial_z M_epsilon-z(partial_r M_epsilon)/r]/(2k),
    V_epsilon=j_1(kR)/R+cos(kz)-W_epsilon.

Both quotients have their smooth extensions at r=0 or R=0. Let t_1,t_2 be the unique roots of tan t=t in (pi,3pi/2) and (2pi,5pi/2), respectively.

## Theorem

For every sufficiently small, strictly positive, fixed epsilon, V_epsilon has two complete smooth radial zero graphs Gamma_- and Gamma_+ in disjoint small annuli about R=t_1/k and R=t_2/k. The enclosed regions D_-,D_+ are nonempty bounded path-connected open subsets of R^3 with connected compact embedded one-sided C-infinity boundaries, connected own exteriors, and closure(D_-) compactly contained in D_+.

Let Omega=D_+ minus closure(D_-), retaining the whole shell, and

    E={e in H^1_0(Omega;C):(Delta+k^2)e=0}.

For e in E use material-to-fluid normals nu_-,nu_+, correlated derivatives q_e=partial_nu- e and r_e=partial_nu+ e, the outgoing kernel Phi_k(x-y)=exp(ik|x-y|)/(4pi|x-y|), and single layers S_-,S_+. Let E_ent consist of those e for which (S_+r_e)|D_+ has an entire tempered Helmholtz extension H alpha_e, and put K={alpha_e:e in E_ent} and K_0=K intersection C-infinity(S^2).

The two fields

    f_j=H alpha_(j,epsilon)=x_j V_epsilon, e_j=f_j|Omega, j=1,2,

are real-valued, linearly independent, and belong to E_ent for this **one fixed geometry**. For each j and both obstacles the actual total field for incident f_j is exactly f_j; the scattered field is zero. In particular its complete far field is zero and the actual normals are

    q_j=x_j partial_nu- V_epsilon on Gamma_-,
    r_j=x_j partial_nu+ V_epsilon on Gamma_+.

Exactly, with all walls and all modes retained,

    S_-q_j=f_j in D_-, S_-q_j=0 in G_-,
    S_+r_j=f_j in D_+, S_+r_j=0 in G_+,
    e_j=S_+r_j-S_-q_j in Omega,
    S_+r_j=S_-q_j in D_- and G_+.

The classes of alpha_(1,epsilon), alpha_(2,epsilon) in K/K_0 are complex-linearly independent, so dim_C(K/K_0)>=2. More strongly, no nonzero combination of these two profiles belongs to span_C{delta_d,delta_-d}+C-infinity(S^2): the first derivative terms cannot be removed by either zeroth-order atoms or smooth terms.

Their real Wronskian current is

    J_12=e_1 grad e_2-e_2 grad e_1
         =V_epsilon^2(x_1 v_2-x_2 v_1) on Omega.

It is nonzero on an open subset, divergence free, and has zero value and zero first normal derivative on both entire walls.

## Limitations and first open arrow

The construction changes the incident field and uses distributions of order one. The full eigenspace E is not claimed to be exhausted by e_1,e_2. No assertion is made here about dim A_d(K_d). The unresolved arrow for the original task is whether exact correlated two-wall compatibility excludes the **order-zero** pure delta_d profile. Lowering the derivative order by differentiation or division does not preserve the zero-wall/PDE hypotheses, as shown in the proof.

The proof is PROOF_PACKET_001.md and the exact dependency boundary is DEPENDENCIES_PACKET_001.md. Epsilon is fixed before any geometry or compatible-space claim; there is no angular cutoff limit in this theorem.
