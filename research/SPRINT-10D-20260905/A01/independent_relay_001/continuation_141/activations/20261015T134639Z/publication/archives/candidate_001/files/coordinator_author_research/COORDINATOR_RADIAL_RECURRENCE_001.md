# C141 coordinator derivation: full-m outgoing construction

AUTHOR_RESEARCH, not a prior accepted dependency. Independently check before use.

Let m>=0, p_l^m(t)=N_lm P_l^m(t), N_lm=sqrt((2l+1)(l-m)!/[2(l+m)!]), with Condon-Shortley sign. Let alpha_l=sqrt((l²-m²)/[(2l-1)(2l+1)]), alpha_m=0. Multiplication by t has entries alpha_l,alpha_(l+1). Put

  w_l=i^l sqrt((2l+1)(l+m)!/(l-m)!),
  J_l(xi)=w_l h_l^(1)(q xi),
  D_m=partial_xi-m/xi,
  g_m=(sqrt(xi²-1)/xi)^m.

On the exterior |xi|>1, the ordinary spherical derivative and adjacent-degree recurrence give EXACTLY

  D_m J_l = i q [alpha_l J_(l-1)+alpha_(l+1) J_(l+1)],
  D_m² J_l = -q² sum_j (t²)_jl J_j.

Indeed D_m h_l=q[(l-m)h_(l-1)-(l+m+1)h_(l+1)]/(2l+1), and the ratios of w_l convert BOTH signs to +i. At l=m the lower coefficient vanishes. No missing negative degree is needed.

For L_lambda,m R=(P R')'+(q²xi²-lambda-m²/P)R, direct differentiation of g gives

  g'/g=m/(xi P),
  L_lambda,m(g H)/g
    =P H''+(2xi+2m/xi)H'+(q²xi²-lambda-m(m+1)/xi²)H
    =(l(l+1)-lambda)H-D_m² H  [when H=J_l].

Thus if Y_nm has associated-Legendre coefficients c_l solving
  l(l+1)c_l+q² sum_j (t²)_lj c_j=lambda c_l,
then g_m sum_l c_l J_l solves the exact radial equation, once normal convergence and derivative reindexing are paid.

The weights w_l grow only like l^(m+1/2) for each fixed m, times a fixed phase. A factorial-square c_l tail and the existing h_l polynomial bound therefore give a common exterior radius (e.g. >sqrt(8)) for every n,m; polynomial degrees depending on m are harmless ONLY for this individual analyticity step. They are NOT a joint estimate. The actual normalized derivative from the fixed physical inverse and scaled ODE may then give the uniform n,m amplitude bound on a common circle, extended to infinity by the maximum principle; this removes dependence on any unbounded w_l normalization constants.

Nonzero asymptotic constant: regular angular factor F_nm(t)=sum_l c_l N_lm (-1)^m d^m P_l(t)/dt^m is entire if the factorial-square coefficient tail is proved. Its endpoint value is nonzero by the regular Frobenius recurrence at t=1. Since P_l^(m)(1)=(l+m)!/[2^m m!(l-m)!], the infinity amplitude sum of c_l w_l (-i)^(l+1) is a nonzero constant multiple of F_nm(1). Prove normal convergence at this evaluation; do not infer it just from a formal asymptotic.

A possible simplification of single-valuedness: after constructing this outgoing solution single-valuedly on the full exterior circle, its continued germ around the generator of pi_1(C\[-1,1]) is unchanged. The analytic ODE has no singularities within that domain. Monodromy plus homotopy therefore gives the outgoing solution single-valuedly on the slit domain. This establishes only the needed outgoing solution, not automatically every radial solution. Odd-m individual endpoint branch behavior is not removed, and both endpoints remain deleted.

Public crosscheck (not supplying joint bounds): NIST DLMF 30.11.E3 contains (1-z^-2)^(m/2) times a spherical Bessel series; its j=3 expression applies for |z|>1. The algebra above seeks a self-contained normalization and convergence proof, not an inference of joint estimates from DLMF's fixed-index asymptotics.
