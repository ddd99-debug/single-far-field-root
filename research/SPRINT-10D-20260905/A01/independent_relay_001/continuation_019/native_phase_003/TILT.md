# Actual tilt defect: signed calculation in progress

Same fixed auxiliary base; original target UNRESOLVED. This file records a direct new calculation, not acceptance of the supplied M46 asymptotic.

Let h_l=j_l+i y_l, t_l=h_l(b)/h_l(a), I_l=Im t_l, and G_l be the phase-002 solution with parity tails H_l. In M46 the first-order coefficients Y_l equal G_l: its S_j equals H_j, its d_j=c_j/2, and its row j is exactly our row j-2 divided by e_j=t_j-conjugate(t_(j-2)). Thus its canonical first field is the same unique smooth m=0,2 field.

M46 expands the coefficient of epsilon squared, whereas phase 002 uses one half the second derivative. M46's Q=v W_r has the positive basis T_l=s P_l'; our H=-2Q has the negative basis P_l^1=-T_l. Therefore our h_(R,l)=2 q_(R,l), our x_l=-2 C_l, and the exact old entire defect is

    N(z)=-1/2 sum_(l>=2) I_l x_l P_l'(z).

For longitudinal tilt c, define D_l=(l²-1)G_l-(2l+1)H_(l+2). The exact supplied correction, independently recoverable from the original undifferenced row, is

    delta x_l=-Re[c(2l+1)(-i)^l h_l(a)]-2 Re(cD_l).

Consequently, with Re_# F=(F+F#)/2 and omission of finitely many degrees absorbed into a polynomial,

    delta N(z)=1/2 Re_#[-ic partial_z(e^(-ibz)-bar(T_0)e^(-iaz))]+E_3(z).

Here E_3 is entire with |E_3(z)|<=C exp(A(1+|z|)^(1/3)). Indeed I_l is A_2, D_l is A_1, and the remainder is their COEFFICIENTWISE product expanded in P_l'; no angular product closure is assumed. The exact identity I_l h_l(a)=-i[j_l(b)-conjugate(t_l)j_l(a)] fixes the sign.

Set nu_l=y_l(b)/y_l(a) at all sufficiently large degrees, with any fixed real finite extension. Since bar(t_l)-nu_l is A_2, its action on the regular plane coefficients is another E_3 term. Also |nu_l|<=C(a/b)^(l+1). The Legendre integral bound |P_l(z)|<=(|z|+sqrt(|z|²+1))^l and (2l+1)!!>=2^l l! then give

    |sum (2l+1)(-i)^l nu_l j_l(a)P_l(z)|
      <= C(1+|z|)^M exp((a²/b)|z|).

Cauchy's estimate gives the same type bound for its derivative. Hence on z=T exp(i(pi/2+theta)), where b cos(theta)>a²/b,

    |delta N(z)|+|delta N(-z)|
      <=C_c(1+T)^M exp(b T cos(theta))+C_c exp(A_c T^(1/3)).

If M46's COMPLETE actual asymptotic is established for this same N, its additional exp(3 Re (ib³z/4)^(1/3)) factor is larger than this tilt correction. Then N+delta N is not E_2 for every c, and the entire tilt family fails the necessary smooth second-order range condition. This last inference is presently CONDITIONAL on checking the actual M46 proof closure, now delivered as staged_continuation/phase_003/additional/m46.md, SHA256 33d77fd9d070692ce8db6bf64dad14e21c9c7d6d42216f9bc2eb66b9124a2464. A scoped old verdict is not used.

First unresolved line in this attack: acceptance or refutation of that full signed M46 asymptotic, including its endpoint/lower-angular/output-transfer estimates. Subsequent original nonlinear realization is still a separate obligation even if every tilt is excluded.
