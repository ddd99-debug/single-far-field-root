# Two actual nonzero ends of the second-dilation regularization

AUTHOR_RESEARCH. This continues the tested source-aware calculation013-014. It does not put -N_D into the natural A value pairing, which014 showed to be zero on the inner wall. The object here is explicitly a different quadratic form: the A form of a regularization of B^2F itself. Its complete inner and outer leading terms are computed to test whether a global cutoff can create the missing sign.

## Actual field and the two regularizations

Use013's B^2F=Fourier(h+beta delta_GammaD), with

    beta(v)=(v.nu(v))^2 q_D(v)/P(v),
    h=1_G g_2,
    g_2=(-x.grad-3/2+i xi_0.x)^2 f on G.

Choose a smooth real radial cutoff chi_R(x)=chi(|x|/R), with chi=1 on [0,1] and chi=0 on [2,infinity). R is larger than a fixed ball containing K and the normal collar of D. In the latter collar use the signed normal coordinate r, footpoint v and Jacobian J(v,r). Choose an even, real, compactly supported smooth rho on (-1,1), integral rho=1, and set

    beta_epsilon(v,r)=beta(v) rho(r/epsilon)/(epsilon J(v,r)),
    G_(R,epsilon)=Fourier[chi_R h+beta_epsilon].       (E1)

Take epsilon small enough that the whole two-sided normal collar lies in K. These are regularizations of the actual distribution, not independently loaded physical solutions. For every fixed R,epsilon, G_(R,epsilon) belongs to the form domain of A, and

    a(G_(R,epsilon),G_(R,epsilon))
       =c_0 integral P(x)|chi_R h+beta_epsilon|^2 dx. (E2)

## Inner contribution, including its cross term

Normal coordinates give

    integral P|beta_epsilon|^2
       =-(C_rho/epsilon) I_D+O(epsilon),
    C_rho=integral rho(t)^2 dt,
    I_D=integral_GammaD (v.nu)^4 |q_D|^2/(-P)>0.       (E3)

The odd Taylor term of P(v+epsilon t nu)/J(v,epsilon t) integrates to zero because rho^2 is even. Strict positivity follows as in013: v.nu is nonzero on an open patch and the actual q_D cannot vanish on an open boundary patch. Notice that I_D, with fourth power of v.nu, is the coefficient for THIS quadratic form; it is not013's N_D.

The mixed term has a finite, explicit limit. The fluid h is zero on the material side and has a smooth exterior trace h_ext. Since chi_R=1 on the collar,

    2 Re integral P chi_R h overline(beta_epsilon)
       -> Re integral_GammaD P h_ext overline(beta).  (E4)

The factor is correct because integral_0^infinity rho=1/2. Thus no uncomputed 1/epsilon mixed term cancels (E3).

## Outer contribution from the complete actual far field

Write P_4(omega)=sum omega_i^4, so P_4>=1/3 on S^2. The actual scattered field has the differentiable far-field expansion

    s_D(r omega)=exp(i kappa r) F_D(omega)/r+O(r^-2).

The centered physical generator annihilates the original plane's oscillation. Applied twice to f=(p+s_D)/P, it gives

    g_2(r omega)
      =-kappa^2 (1-delta.omega)^2 exp(i kappa r)
                  F_D(omega)/(r^3 P_4(omega))
        +O(r^-4).                                    (E5)

The O(r^-4) term includes the original plane component, whose leading coefficient is (5/2)^2 p/P. Thus the original plane has not been removed from the field. It contributes no term linear in R to (E2); its mixed terms are bounded by O(log R), which suffices for the leading balance.

Consequently

    integral P|chi_R h|^2
      =C_chi R I_out+O(log(2+R)),
    C_chi=integral_0^infinity chi(t)^2 dt,
    I_out=kappa^4 integral_S2
              (1-delta.omega)^4 |F_D(omega)|^2/P_4(omega) d omega
           >0.                                      (E6)

All angular modes are kept. F_D is not identically zero: otherwise Rellich would make s_D=0 in the connected exterior, contradicting the nonzero plane on Gamma_D. The angular weight in (E6) vanishes only at one direction, so I_out is strictly positive. Under the hypothetical same-data pair it is the same full far-field quantity for K.

## Complete leading two-end balance

Combining (E2)-(E6), with the finite mixed limit retained, gives

    c_0^-1 a(G_(R,epsilon),G_(R,epsilon))
      = C_chi R I_out-(C_rho/epsilon)I_D
        +O(log(2+R))+O(1)+O(epsilon).                 (E7)

The local O(1) bound is independent of large R because chi_R=1 on the fixed D collar. The incoming full-sharp calculation uses the conjugate actual source and the centered point -xi_0; it retains the incoming radiation prescription and yields the same real I_D and I_out. This is not pointwise conjugation of a complex endpoint.

For example, with epsilon=R^-2 the expression tends to negative infinity; with epsilon=R^-1/2 it tends to positive infinity. Both sequences are legitimate regularizations of the SAME distribution in (E1). Thus this quadratic form has no cutoff-independent finite sign obtained by simply taking both limits. This is an exact obstruction to omitting either the inner measure or the outer radiation term. It is not a contradiction for the actual field: A is not a positive operator on all of these regularized objects, and no equation making the displayed quadratic form zero was asserted.

## Scope and next unpaid step

The actual density sign and the actual nonzero radiation coefficient are now both explicit. They do not prove (D2), control the common smooth C correction, or create a successor. To use a higher global balance one must first derive an identity with its own prescribed regularization and show how all finite remainders and these two ends enter; choosing a relation between R and epsilon to force a desired sign would be arbitrary. This particular sign-extraction attempt has therefore not succeeded.

The calculation uses only the same original field, its actual q_D and complete F_D, strict P<0 on D, smooth normal coordinates, the displayed far-field differentiation and Plancherel. No new physical loading, floating-point search, spectrum restriction, or verifier acceptance is involved.
