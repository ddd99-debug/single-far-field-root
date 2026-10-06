# C117 author C derivation 002 — actual-source flux margin through t=1/2

This develops 001 into a concrete sufficient scalar protection estimate for the SAME fixed-label, free-real-control family. It does not construct the augmented family or its real inverse, and its region is not reported as new attained coverage. All numerical inequalities below are exact rational bounds from the staged C095 seed, with no new floating computation.

## Statement at its precise scope

Let a,b be the exact old radii, b-a=2pi, .7<a<.71, 6.9<b<7; v=1/10, |u|<=9/100, chi real. Use the exact q0,Q1,Q2,p and any real control vector c. For an actual smooth outer material B in a source-independent paid forward neighborhood of the radius-b sphere, let

    U_B[J]=J+P_B[-J|B], b_B[J]=partial_n U_B[J],
    psi_B=T_B1, Phi_B(J)=integral_(boundary B) b_B[J]dS.

Take I=(1-t)q0+t p+sum c_j Q_j with 0<=t<=1/2. In this statement no matched inner wall is assumed and c is not governed by an imposed rate. If a legal actual comparison path B_s, 0<=s<=1, joins the sphere to B inside that forward neighborhood, its material-outward normal speed is h_s. Keep I fixed only during this comparison in s; s is NOT the physical continuation variable t.

For an actual inner A strictly within B and R=U_A[I]|B, define

    beta_A=Im[bar(zeta)e^(-i chi) integral_B partial_n U_A[I]dS].

Then beta_A is strictly positive whenever the two explicit errors below sum to less than beta_round:

    E_geom=|zeta| integral_0^1 integral_(boundary B_s)
                          |h_s b_Bs[I] psi_Bs| dS ds,
    E_res=|zeta| ||R||_L2(boundary B) ||psi_B||_L2(boundary B),
    beta_A >= beta_round-E_geom-E_res,
    beta_round > beta_min :=17181/71000 >0.             (1)

For example E_geom+E_res<beta_min/2 supplies beta_A>beta_min/2. This controls the weighted constant denominator only. It does not control b_R pointwise, the whole real inverse, or any matching equation.

## Nonautomatic actual-source calculation at the comparison sphere

The outgoing constant test on the sphere is

    P_B[1](r)=b exp(i(r-b))/r,
    psi_B=i-1/b.

For the degree-zero radial regular mode,

    j0'(b)-(i-1/b)j0(b)=exp(-i b)/b.

The complete plane has mean j0, hence

    Phi_sphere(p)=4pi b exp(-i b).

The monopole coefficient of q0 is -i exp(i chi)H0(a)
=-exp(i(chi+a))/a. Its degree-three term integrates to zero on the sphere, as do the *actual* two controls of degrees1,2. Therefore

    Phi_sphere(q0)=-4pi(b/a)exp(i chi),
    Phi_sphere(Q1)=Phi_sphere(Q2)=0,
    beta_round=4pi b[(1-t)v/a
                     -t(u sin(chi+b)+v cos(chi+b))].   (2)

This does not truncate the plane or claim the controls have zero flux on a deformed material. It computes one full angular integral using exact orthogonality at a round comparison geometry. The remaining response is still fully present.

Since sqrt(u^2+v^2)<=sqrt(181)/100<27/200 and v/a>10/71,

    beta_round > 4pi b[(1-t)10/71-t27/200]
                >=4pi b(83/28400)
                 >17181/71000                         (3)

for all 0<=t<=1/2, using pi>3 and b>69/10. This is a positive phase-uniform and control-independent SPHERICAL scalar margin at an auxiliary milestone. It follows from the actual source templates; no substitute matrix/load appears.

## Complete geometric perturbation, including all control terms

For any fixed entire Helmholtz source J, the actual outer zero-field shape derivative W has boundary -b_B[J]h and is outgoing. Differentiating the integral of its physical normal, curvature terms cancel against area variation, and tangential terms integrate to a surface divergence. Thus

    D_B Phi_B(J)[h]=integral_B partial_n W dS
                  =-integral_B h b_B[J] psi_B dS.      (4)

The second equality is the full outgoing bilinear reciprocity from 001. This proof uses the complete zero field U_B[J] for its OWN material B; it does NOT assume that the traces of U_A[q0] or U_A[V] on an opposing B vanish. For the actual incidence

    b_Bs[I]=(1-t)b_Bs[q0]+t b_Bs[p]
                         +sum c_j b_Bs[Q_j].          (5)

Integrating (4) on the comparison path yields E_geom in (1). In particular all source/geometry mixed terms and the deformed control fluxes are present. Combining with the actual A/B residual identity in 001 yields E_res and proves (1).

A convenient source-resolved bound, still involving full forward fields, is

    E_geom <= |zeta| L_B Psi_*
       [(1-t)N_q+t N_p+|c1|N_1+|c2|N_2],              (6)
    L_B=integral_0^1 ||h_s||_infinity ds,
    Psi_*=sup_s ||psi_Bs||_L2,
    N_J=sup_s ||b_Bs[J]||_L2.

The constants are finite on a fixed SMALL source-independent forward chart with the old actual variational inverse and controlled normal trace. This uses the forward linearity in J, not the complete REAL two-wall inverse or a small-incidence hypothesis. To see explicitly the whole-source budget, C095's input norm gives

    ||p||_L=sum_(l>=0) L^l/(2l-1)!! <= exp(L),
    ||q0||_L=1/a+|zeta H3(a)|L^3/105,
    ||Qj||_L=|gamma zeta| L^j /
                  (|alpha|v|Delta_j|(2j+1)!!),
    Delta_j=j_j(b)-E_j j_j(a)!=0.

The conventional (-1)!!=1 is used. The p estimate retains all degrees because (2l-1)!!>=l! termwise. For bounded real c this bounds the complete I on the fixed entire-input compact. Forward constants may therefore be bounded by actual source norms; their numerical values are NOT supplied here.

## Why this helps, and what it does not settle

The actual signed constant guard can be protected at t=1/2 on a sufficiently narrow geometric/residual tube, conditionally on a control bound, without requiring the whole source I to stay close to q0. This is stronger than merely recording beta'=a formal expression: the round signed source term has a definite rational positive margin for the specified real labels, and the geometry defect has a full-field comparison formula.

The forward chart itself is OLD C105/C095 coverage. The scalar estimate is not a new complete inverse on that chart and does not prove the free-control matching family enters this tube, let alone stays in it. C105 already has a whole complex state neighborhood and common section domain; C111's tau_old/root disks are smaller. No claim is made that this tube is outside that WHOLE old coverage or that t=1/2 is attained. A positive scalar guard cannot be promoted to positivity of b_R on the complex ellipse, a two-row Schur margin, or a nonlinear convergence radius.

First open arrow for integrating this mechanism into C117: prove the actual complete free-control response/geometry bound that keeps the candidate matched family inside the (6)+(1) tube while paying the OTHER real-inverse and geometry guards. Missing such a bound is not an impossibility theorem.

## Dependencies and reproduction

Uses C095 exact seed/source formulas and entire input space; C105 PartsIII--V for actual source-independent forward-domain operations; C112 off-zero exterior comparison and physical shape/area differentiation. None of their verdicts is a premise. Reproduce (2) by the explicit outgoing monopole and exact spherical angular means, (3) by rational arithmetic, (4) by differentiating the actual B-material zero problem and bilinear reciprocity, and (6) by Cauchy--Schwarz. No numerical scattering, optimization, continuation, new roles, or services are used. Old finite seed enclosures remain scoped dependencies, not fresh interval recertifications.
