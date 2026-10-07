# An endpoint-preserving dipole-tilt repair, reduced exactly

Phase 002 author derivation. RH_MODE=RETHLAS_ONLY; original target UNRESOLVED. The support independently checked the algebra in support_second_order/DIPOLE_TILT_AUDIT.md. No nonlinear existence or obstruction is asserted.

## Changed method and exact endpoint

Instead of the affine incident path, allow

    q_t=(1-t)[q0+t j1(r)(c_x theta_x+c_y theta_y+c_z mu)]+t p,

where c_x,c_y,c_z are fixed complex constants. This is an actual entire Helmholtz incidence for each t, q_0 is the same original auxiliary base, and q_1=p is exactly the coefficient-one plane with the fixed k,d. It changes no obstacle endpoint requirement and introduces no new incident component at t=1. It is a finite-dimensional, endpoint-preserving physical repair to the continuation route, not a terminal counterexample.

The extra first field is the displayed regular l=1 field. It vanishes on both complete base spheres, so the first normal velocities are unchanged. Its radial derivative is gamma_R(c_x theta_x+c_y theta_y+c_z mu). The second incident derivative is -2j1(r)(c_x theta_x+c_y theta_y+c_z mu), also zero on both walls. Subtracting it from the second field leaves an outgoing field with the same wall traces. Thus the source-reproduction equation changes its prescribed second incidence explicitly, rather than silently treating it as zero.

## Exact self-phase correction

Use the first-order notation G, H_l=sum_(n>=l,n=l mod2)G_n, f_R=s^2g_R, and x_l=R_l/I_l for l>=2 from SECOND_ORDER_REDUCTION.md. Only c_z contributes to the self-phase m=1 forcing. The c_x,c_y terms occupy m=-2,0,2, which are paired sectors already covered by the smooth range inverse.

For the axial tilt the extra h_R/s is

    2mu Im[c_z conjugate(g_R)] = 2mu Im[c_z (T_R G)''],

where T_a is identity and T_b=T0. The exact derivative connection is

    mu P_n''=(n-1)P_n'+sum_(j<n,n-j even)(2j+1)P_j'.

Hence the extra self coefficient at a is -2Im(c_z Q_l), with

    Q_l=(l-1)G_l+(2l+1)H_(l+2).

At b replace G_l by t_lG_l and H by the corresponding weighted parity tail. Applying the original, undifferenced range row gives

    Q_l(b)-Re(t_l)Q_l(a)
      =i I_l[(l^2-1)G_l-(2l+1)H_(l+2)
                         +(2l+1)(-i)^l h_l(a)/2].

Therefore, for every l>=2,

    delta x_l=-Re[c_z(2l+1)(-i)^l h_l(a)]
              -2Re[c_z((l^2-1)G_l-(2l+1)H_(l+2))].            (T1)

The second term is rapidly decreasing. The j_l(a) part of the first term is also rapidly decreasing. The remaining correction modulo rapidly decreasing sequences is exactly two real sequences:

    delta x_(2n) = Im(c_z)(4n+1)(-1)^n y_(2n)(a),
    delta x_(2n+1) = -Re(c_z)(4n+3)(-1)^n y_(2n+1)(a).        (T2)

These equalities are modulo rapid decay, not literal equalities with omitted regular terms. The l=1 row remains the null flux row; division by I_1 is never used.

Consequently this enlarged incident path has a smooth second jet exactly when the base sequence x_l can be made rapidly decreasing by adding these two fixed real Hankel sequences. The paired second-order forcings remain entire of finite exponential type and reconstruct smoothly by the same proof as Section 4 of SECOND_ORDER_REDUCTION.md. Regular transverse tilts do not provide additional self-tail freedom. The radial outgoing homogeneous freedom still cannot change these higher rows.

## Executed hostile test and the unresolved infinite condition

TILT_REPAIR_PROBE.py was actually run using the previously executed N=80 nonlinear diagnostic and interval-enclosed radial functions. Its output is deliberately marked diagnostic because the N=80 numerator is not an all-tail enclosure. The even ratios x_l/[(2l+1)(-1)^(l/2)y_l(a)] include approximately

    l=16: 88.8; l=20: -2126; l=24: -15213;
    l=32: 432998; l=40: 1.96e7; l=48: 2.83e8.

A successful fixed tilt requires these ratios to approach a single constant with an error that is a rapidly decreasing sequence divided by the factorially growing Hankel sequence. The finite diagnostic does not show that behavior, but finitely many values cannot exclude it. No choice of c_z has been certified to repair the infinite system, and no proof rules out every c_z.

The new first open arrow is the same infinite tail question in an explicitly enlarged quotient: determine whether x belongs to the span of the two sequences in (T2) plus the rapidly decreasing sequences. This is more precise than proposing an unspecified change of incidence.

## An attempted asymptotic attack and its exact gap

The leading formal tail balance suggests

    H_l ~ [(-i)^l/(2(1-rho^2))]
               [rho^(1-l)j_(l-2)(b)-j_(l-2)(a)].

The first term has the scale L=b^2/a; the second has the scale a. Their opposite-conjugate products suggest a self-forcing exponential at L-a, and radial propagation gives a formal mismatch factor t1-1, which is nonzero. This could become a Borel-transform or exponential-type noncancellation proof.

It is not yet a proof. A coefficient asymptotic with an O(1/l) error at the larger scale does not resolve a smaller exponential endpoint. Such corrections may correspond to continuous transform support, and a subexponential radiative correction can dominate in a direction where a principal exponential decays. Isolating one cross product ignores other terms of the same indicator. Neither a rigorous transform class nor a local singularity expansion at both endpoints has been established. This is the precise failed implication, preserved rather than used as an unproved positivity claim.

All formulas concern this auxiliary local continuation only. Even a successful second-order tilt would not produce an actual nonlinear path of admissible obstacles reaching t=1.

## Amplitude and parametrization check

The large finite acceleration bound has the fixed normalization of q0 and the fixed affine parameter t; it is not an invariant obstruction. If the auxiliary amplitude is replaced by Mq0, M>0, the plane-response amplitudes A,B stay the same, v scales by M^-1, and the higher self forcing and forced x_l scale by M^-1. The higher mean acceleration scales by M^-2. This may reduce any finite magnitude, but multiplication by a nonzero scalar does not change rapid-decay membership. In projective incidence coordinates, M(1-t)q0+tp corresponds to q0+[t/(M(1-t))]p, so the pure-plane endpoint is still outside the small insertion neighborhood. This is an exact ineffective repair of an infinite-tail defect, not a claimed defect.

A path with a flat or nonsmooth insertion parameter at the base is also not excluded by these C2 tests. No assertion about such paths or about arbitrary physical obstacles is inferred from the local second-order equations.
