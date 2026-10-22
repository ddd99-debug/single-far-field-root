# Independent hand reconstruction of the X24 carrying recurrence

Main, stage05, 2026-10-12. UNVERIFIED audit of the whole X24 candidate, not a separate submission or accepted prerequisite. I use its frozen exact model and the accepted c3b12 cone/recurrence interface. No mathematical computation was run.

Write p=q+3j, nu_j=m+jr, gamma=epsilon/2, Q=X²+Y², sigma_p=cos(p alpha), zeta=sin(alpha), eta=cos(3alpha). Denote the edge harmonic coefficient by u_j to keep the wall parameter a_1 distinct. Define

    tau_j=k²+kappa²(1/4-nu_j²),
    t_j=kappa²(mu(p)²-nu_j²),
    K_p=sigma_p kappa zeta p/[8(p+1)(p+2)].

The strict slope makes t_j positive for j>=1. The origin has u_0=1.

## Full PDE part

At frequency nu_j the coefficients at transverse degrees p,p+1,p+2 have the form

    u_j H_p,
    B_j H_(p+1),
    -tau_j u_j QH_p/[4(p+1)]+C_j H_(p+2).

The exact potential in the PDE is expanded only to identify which terms CAN reach this edge. At degree p+3 its only relevant sources are -tau_j B_j H_(p+1) and -2 kappa L_j X u_j H_p, where L_j=kappa²(1/4-nu_j²). Every higher potential coefficient multiplies a lower transverse degree whose complete cone misses nu_j.

The identities

    2XH_p=H_(p+1)+QH_(p-1),
    Delta(QH_(p+1))=4(p+2)H_(p+1),
    Delta(Q²H_(p-1))=8(p+1)QH_(p-1)

give the entire relevant particular solution

    -tau_j B_j QH_(p+1)/[4(p+2)]
    -kappa L_j u_j {QH_(p+1)/[4(p+2)]
                       +Q²H_(p-1)/[8(p+1)]}.

On ray2, sin((p+1)alpha)=sigma_p zeta and sin((p-1)alpha)=-sigma_p zeta. The second bracket therefore contributes -K_p L_j u_j. The first-wall cosine correction and the second-wall quartic displacement together contribute D p sigma_p u_j=-K_p kappa² b(p+1)(p+2)u_j. Their total is exactly -K_p t_j u_j. This checks the sign and retains the full k² term in tau_j.

## The two nonresonant characters and the cubic wall words

At degree p+1, a single quintic displacement of the previous edge gives

    B_j=-eta gamma(p-3)u_(j-1)/zeta.

At degree p+2, the next single displacement gives

    C_j=-eta gamma(p-2)B_(j-1)/(2zeta)
       =gamma²(p-2)(p-6)u_(j-2)/(2zeta²).

The possible double quintic displacement at this degree has zero second normal derivative because its source H_(p-6) vanishes on the tangent ray.

The two linear-in-gamma contributions to the degree p+3 compatibility are the tau_j B_j particular solution just displayed and the displaced earlier mixed particular solution. The normal derivative of Q is zero on a ray. Their sum is

    eta sigma_p gamma(p-3)/4
       [tau_j/(p+2)-tau_(j-1)/(p-2)] u_(j-1).

The remaining three quintic words are: one displacement of C_(j-1)H_(p-1); two of B_(j-2)H_(p-5); and three of u_(j-3)H_(p-9). Their combined coefficient, after factoring eta sigma_p gamma³(p-9)u_(j-3), is

    -(p-1)(p-5)/(4zeta²)
       +(p-5)(p-6)/2-(p-10)(p-11)/6 = -5.

Here zeta²=3/4. The quadratic and linear powers of p cancel, while the constant -5 survives. The signs follow from cos(alpha)=-eta/2, sin((p-5)alpha)=sigma_p zeta and cos((p-9)alpha)=eta sigma_p.

To check completeness, write a source degree as q+3i+s with s in {0,1,2}, and its angular offset as i-h with h>=0. Let A quintic displacements and B quartic displacements act, with v of the quintic cosine choices taking the negative frequency. Reaching degree p+3 and offset j requires

    3h+6v+s+A+3B=3.

For A+B>=1 this forces h=v=0. The only possibilities are (s,A,B)=(0,0,1),(2,1,0),(1,2,0),(0,3,0), exactly the terms above. Terms with no displacement are the current tangent-ray evaluation, already covered by its full PDE particular solution and cosine amplitude; its free sine harmonic vanishes on that ray. Thus the internal cone is not silently dropped.

## Recurrence and the exact consequence reviewed

Dividing the full compatibility by K_p yields

    t_j u_j=F_j u_(j-1)+G_j u_(j-3),
    F_j=2 eta gamma(p-3)(p+1)/[kappa zeta p(p-2)]
           [(p-2)tau_j-(p+2)tau_(j-1)],
    G_j=-40 eta gamma³(p-9)(p+1)(p+2)/(kappa zeta p).

For j>=3, p-9=q+3(j-3)>0, so G_j is nonzero. If three consecutive u_s,u_(s+1),u_(s+2) vanished with s>=1, the row s+2 would force u_(s-1)=0; backward iteration contradicts u_0=1. Nothing requires F_j or u_j to have a fixed sign. This supports the candidate packet count.

The further implications need the whole candidate's ACTUAL seed isolation, coefficient-span and finite-sum arguments, including MAIN03's two-sign single-field refinement. They do not follow from this formal recurrence alone. Main has read those arguments separately. This independent reconstruction found no missing edge source, but only the native verifier can establish the whole candidate. The exact analytic cosine geometry and strict slope are not consequences of general X or CB.
