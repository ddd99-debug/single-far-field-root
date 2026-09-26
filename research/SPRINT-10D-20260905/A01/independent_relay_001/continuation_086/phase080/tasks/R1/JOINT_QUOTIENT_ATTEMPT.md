# Follow-through on a genuinely joint quotient comparison

This is a researched failed continuation, not an additional theorem or a replacement principal result. The original one-active pair, arbitrary retained C, rough K and all hidden branches remain unchanged. No new probe, measurement, perturbation or repair path is assumed.

## Proposed joint arrow

Let U_1,U_2 be the hypothetical actual same-data fields. On any connected open subset of G_1 intersect G_2 on which U_2 does not vanish, form r=U_1/U_2. In the unbounded common exterior E, full far-field equality and the same original plane give r=1 wherever defined, with zero derivative. The idea was to propagate this using a positive quotient energy into hidden common fluid, then control the mismatch on the two complete physical walls.

## Exact equation and attempted positive repair

Both fields solve the same constant-coefficient Helmholtz equation, so direct subtraction gives

    div(U_2^2 grad r)=0.                                      (1)

The complex coefficient U_2^2 is not an ordered positive weight. Writing U_2=rho exp(i theta) LOCALLY wherever U_2 is nonzero, (1) becomes

    div(rho^2 grad r)+2i J_2.grad r=0,
    J_2=Im(conjugate(U_2)grad U_2)=rho^2 grad theta.             (2)

This form needs no globally single-valued theta because J_2 is globally defined. On any compact smooth subdomain H avoiding zeros of U_2, multiplication by conjugate(r-1), integration, and taking real parts yields exactly

    integral_H rho^2 |grad r|^2
       = Re integral_(boundary H) rho^2 partial_n r conjugate(r-1)
           -2 Im integral_H J_2.grad r conjugate(r-1).          (3)

The incoming/outgoing condition supplies r=1 only on E. It does not remove the last bulk term on hidden components. Equation (3) is not a positive identity with zero right side. The actual sphere countertest rules out the proposed prior justification that its phase terms can be discarded by individual incident-demodulated positivity. No claim is made that the countertest alone disproves a stronger pair-specific cancellation.

## Whole-wall obstruction: the quotient energy is generally not admissible

There is a second failure before attempting any global sign. Consider a smooth patch of Gamma_2 lying in G_1 and adjacent to a hidden common-fluid component. If a=U_1|Gamma_2 is nonzero there, and q_2 is nonzero at a selected point, use the exterior normal coordinate t>0 for D_2. The actual smooth fields have

    U_2=q_2 t+O(t^2),  U_1=a+O(t),
    r=a/(q_2 t)+O(1).

Therefore the normal contribution to the putative positive energy is

    |U_2|^2 |partial_t r|^2 = |a|^2/t^2+O(1/t).               (4)

It is not locally integrable to the wall. Cutting at t=epsilon gives a leading bulk term |a|^2/epsilon. On that artificial cut, outward from t>epsilon is -partial_t, and the real boundary term in (3) has precisely the same leading +|a|^2/epsilon. Thus the positive divergent term is not an unexplained contradiction; it has the mandatory cut flux.

The hypotheses of the original comparison do not set U_1=0 on these hidden Gamma_2 pieces. Such a point is an interior point of G_1 and may lie strictly INSIDE Omega_1, rather than on its proved full zero boundary. Applying the rough Omega_1 Dirichlet theorem to this internal wall would be a domain error. The symmetric issue occurs on hidden Gamma_1 pieces. No bounded common-fluid branch is identified with E to evade it.

## Exact local Helmholtz hostile test of the omitted-cut step

For the same fixed k, on 0<t<L<pi/k choose the auxiliary exact local solutions

    v_2(t)=sin(kt),   v_1(t)=exp(ikt),
    r(t)=cot(kt)+i.

They solve the three-dimensional Helmholtz equation when constant in the other two coordinates. This is not a physical same-data pair: v_2 has standing-wave behavior and the model is used only to test the local quotient manipulation. Here J_2=0 and

    |v_2|^2 |r'|^2=k^2 csc^2(kt),
    integral_epsilon^L |v_2|^2|r'|^2 dt
       =k[cot(k epsilon)-cot(kL)].                            (5)

The boundary term from (3), per unit tangential area, is EXACTLY

    Re[k conjugate(r(epsilon)-1)-k conjugate(r(L)-1)]
       =k[cot(k epsilon)-cot(kL)].                            (6)

So even when the phase-current bulk term vanishes, dropping the cut term falsely proves a positive energy is zero. No numerical calculation or limiting residual is involved.

## Repair attempts and first remaining arrow

Requiring U_1 also to vanish on the entire hidden Gamma_2 would remove the leading pole, but it is a new joint whole-wall premise, exactly part of the physical realization question. It is not implied by equality on E. If that premise happened to hold, the indefinite phase-current term in (3) would still require a new argument.

Replacing U_2^2 by |U_2|^2 while omitting the added current term is algebraically false. Truncating away its zero set retains mandatory cut fluxes; smoothing the denominator must retain their equivalent defect terms. No ordered comparison or global propagation results from these repairs.

Exactly one first open arrow remains: derive a pair-specific static relation that controls both the phase-current contribution and the full hidden-wall data from the common forced outer Cauchy pair. The quotient calculation itself is an identity and is not counted as a principal mathematical advance.
