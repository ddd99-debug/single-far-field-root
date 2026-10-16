# Testing the inner measure in the actual higher balance

AUTHOR_RESEARCH. This records the concrete calibration requested in local COORDINATOR_NOTE_005, read in full as preliminary input. It does not edit013's saved bytes and does not promote its density pairing to a coercive estimate.

## 1. Natural A pairing: the surface term is zero

In013 write B^2 F=Fourier(h+beta delta_GammaD), where h is the fluid part and beta=(x.nu)^2 q_D/P. The physical field corresponding to AF is V_D=P f. Hence, whenever the natural value pairing is defined with appropriate cutoffs, its surface component is

    integral_GammaD V_D overline(beta)=0.              (T1)

It is NOT integral bar(q_D) beta=-N_D. V_D is continuous with zero trace, so this particular measure-value product has an unambiguous zero value. The complete expression <AF,B^2F> is still not automatically an H^2 form pairing:013 proved B^2F is not L^2. Separate plane and scattered pieces cannot be given unrelated limits.

The unitary scaling gives the exact independent calibration

    a(U_t F,U_t F)=exp(4t) A4+exp(2t) A2-M0,
    second derivative at zero=16 A4+4 A2.             (T2)

Here A4=sum||F_ii||^2, A2=||grad F||^2, M0=||F||^2. In physical space (T2) is simply c_0 integral P(exp(t)x)|f(x)|^2 after a change of variables; the centered modulation has modulus one. This is automatic and does not make -N_D an extra term. In particular a formal split into <ABF,BF> and <AF,B^2F> must keep its cutoff/source terms rather than infer regularity from the smooth scalar scaling formula.

## 2. An L/normal test that really does pair with q_D

To test whether the signed density can help, use an ACTUAL normal derivative of f, with a compact collar. Strict nesting permits a positive tubular radius epsilon_0 whose exterior D collar lies entirely in K and has no Gamma_K point. Let r be outward signed normal distance from Gamma_D, v the footpoint, and J(v,r) the normal-coordinate Jacobian. Put

    b(v)=(v.nu(v))^2,
    h_0(v,r)=b(v) partial_r f(v+r nu(v)).

All these source germs are paid REAL germs of the same u_D/P. Choose a real smooth cutoff chi on [0,infinity), chi(0)=1, chi identically zero near and beyond 1. For 0<epsilon<epsilon_0 define in the fluid collar

    h_epsilon(v,r)=chi(r/epsilon) h_0(v,r),

and extend by zero past its outer collar edge. At the original wall,

    h_epsilon|GammaD=beta=b q_D/P.                    (T3)

The second Green identity on G_D, with Lu_D=0, now legitimately yields

    integral_GD u_D L overline(h_epsilon)
      = integral_GammaD q_D overline(h_epsilon)
      = integral_GammaD b |q_D|^2/P=-N_D.             (T4)

The normal on the inner boundary of G_D is -nu. No boundary at infinity or Gamma_K was discarded: h_epsilon and all its derivatives vanish outside the displayed compact collar, which is disjoint from Gamma_K. The actual original plane remains inside u_D=p+s_D in the volume integral. The test is not an independently loaded physical field.

## 3. All new terms in this derivative test

In normal coordinates, writing H_r=partial_r log J and Delta_Gamma_r for the tangential Laplacian on the parallel surface,

    L h_epsilon
      = epsilon^-2 chi''(r/epsilon) h_0
        +epsilon^-1 chi'(r/epsilon)(2 partial_r h_0+H_r h_0)
        +chi(r/epsilon)
           (partial_r^2 h_0+H_r partial_r h_0
                         +Delta_Gamma_r h_0+kappa^2 h_0). (T5)

Thus the L test has added a complete normal cutoff term, the curvature term, tangential derivatives and the kappa^2 term. None is removed by P<0 on the original wall. These are finite actual integrals for every epsilon>0.

Their leading thin-collar balance can be computed exactly. Smooth boundary regularity and the original Dirichlet condition give uniformly on Gamma_D

    u_D(v,r)=r q_D(v)+O(r^2),
    h_0(v,r)=beta(v)+O(r),  J(v,r)=1+O(r).

The first term in (T5) therefore contributes

    integral_GammaD q_D overline(beta)
           integral_0^1 t chi''(t) dt + O(epsilon)
       = -N_D+O(epsilon),                             (T6)

because integral_0^1 t chi''(t) dt=chi(0)-chi(1)=1 (the endpoint derivative at 1 is zero). The epsilon^-1 terms contribute O(epsilon), and the remaining terms O(epsilon^2). The signed source value in (T4) is consequently accounted for by the required normal cutoff contribution. It is not a new negative quantity left after a nonnegative bulk has been proved.

## 4. Outcome and first unpaid estimate

The coordinator's concrete calibration is confirmed: the natural A value test sees V_D=0, while the correct L/normal test reaches q_D and brings the extra terms (T5). Their actual leading value is precisely the nonzero signed density pairing. This gives no coercive estimate for the common correction and no contradiction; it explains exactly why using -N_D as an unexplained leftover sign would be wrong.

The first unproved step for this attempted estimate is a bound on the complete L-test volume expression that is stronger than (T4) and is incompatible with its negative value. The thin-collar limit cannot supply such a bound: its mandatory cutoff term already has that value. This does not rule out a different global source-aware test. It does rule out extracting a free sign from this particular localization.

No source face beyond005 is paid by this calculation. The principal target and first open transport arrow remain unchanged. Dependencies are the actual quotient/source formulas010/013, smooth real normal coordinates and the explicitly shown Green identity; no independent verifier, source replacement, external theorem or stronger entire consumer is used.
