# Universal leading term for an analytic reference pair

Round R002, role X1, RH_MODE=RETHLAS_ONLY. An operator lemma and a coefficient calculation; application to arbitrary actual curved domains remains conditional.

## Operator lemma

Let c>0, m<n, h=n-m, b_0!=0, delta=h/[(m+1)(n+1)], and sigma_1!=sigma_2. On a fixed star sector at zero, let f,g be holomorphic flat functions. Let S_j,R_j be analytic germs with

    S_j(z)=sigma_j z+O(z^2),
    R_j(z)=R_0(z)+c sigma_j b_0 delta z^(h+2)+O(z^(h+3)),
    R_0(z)=b_0 z^h+O(z^(h+1)).

Define T_(S_j) f=sum_{l>=0}(-c)^l S_j(z)^l I^l f(z)/l!, using primitives based at the vertex along legal paths in that star sector. Suppose the TWO EXACT equations

    T_(S_1) g=R_1 T_(S_1) f,
    T_(S_2) g=R_2 T_(S_2) f                           (1)

hold. Then f=g=0 on a sufficiently small sector.

### Proof

For the weighted order-N norm of draft 006,

    T_(S_j)=I-c sigma_j P+O(gain 3),  P=z I.

The remainder has bounded norm from order N to N+3; constants may depend on the fixed analytic germs and c. The first equation in (1) can be inverted for g. Substitution in the second gives

    0=c(sigma_1-sigma_2) K_h f+E f,
    ||E f||_(N+h+3,r)<=C_N ||f||_(N,r),

with the same K_h as draft 007:

    K_h f/[b_0 z^(h+2)]
      =delta f-integral_0^1(1-t^h)f(tz)dt.

The terms in R_0 beyond b_0 z^h contribute only to the displayed remainder. For N>m this leading operator has a strict weighted norm gap. Division by c(sigma_1-sigma_2)b_0 z^(h+2) leaves a remainder bounded by C r ||f||_(N,r). Shrinking r proves f=0; then g=0.

## Coefficient calculation for an analytic Helmholtz reference pair

Assume here that u_0,v_0 already are analytic Helmholtz germs on a full neighborhood of zero, with distinct finite orders m<n and two analytic transverse common zero curves. Normalize the tangent of the first curve to the real axis and the two leading real coefficients so that their holomorphic transmutation data begin

    f_0(z)=z^m+O(z^(m+1)),
    g_0(z)=z^n+O(z^(n+1)).

For each analytic curve, let w=S_j(z) be its Schwarz-function germ. Then S_j(z)=sigma_j z+O(z^2), with sigma_j^m=sigma_j^n=1 and sigma_1!=sigma_2. Define the complexification

    F_f(z,w)=sum_{l>=0}(-c)^l w^l I^l f(z)/l!,
    2i U_0(z,w)=F_(f_0)(z,w)-overline(F_(f_0))(w,z),

where the bar in the last expression conjugates coefficients. On the real section w=bar z, U_0=u_0. The derivative along a complexified zero curve is

    2i partial_z U_0(z,S_j(z))
      = f_0'(z)-c S_j(z) f_0(z)+c I(overline(f_0))(S_j(z))
        +O(z^(m+3))
      = f_0'(z)-c sigma_j m z^(m+1)/(m+1)+O(z^(m+2)).

The analogous formula holds for v_0 with n and g_0. Since both real gradients are normal to the common zero curve, their normal-derivative quotient has holomorphic extension

    R_j(z)=partial_z V_0(z,S_j(z))/partial_z U_0(z,S_j(z)).

Consequently

    R_j(z)=R_0(z)+c sigma_j (n/m) delta z^(h+2)
                         +O(z^(h+3)),
    R_0(z)=g_0'(z)/f_0'(z)=(n/m)z^h+O(z^(h+1)).      (2)

Thus the positive leading multiplication coefficient delta is universal: curvature and higher analytic jets contribute only one or more orders later in the eliminated flat equation. The leading coefficient is not a peculiarity of pure Bessel modes.

## Exact scope boundary

Equations (1) are NOT asserted for arbitrary actual switches. For flat variations about an analytic reference pair, one would first have to represent the variations by the same holomorphic transmutation on a common legal domain, then use complete-curve reflection to obtain (1). On a curved domain, radial paths from the vertex can leave the available fluid. Their legality must be proved or a different inverse-transform construction supplied. The actual original walls are only smooth, so their Schwarz-function germs at the switch are not available in the first place. Nor has an analytic reference pair with the same infinite jets been constructed.

The first unpaid endpoint step therefore remains nonlinear and geometric: establish the legal coupled operator equations for actual smooth complete wall germs, or construct an analytic reference germ and prove the needed domain/path control. The universal coefficient calculation supplies a potential estimate once that step is established; it does not establish that step.

## Dependencies and reproducibility

Only the transmutation series and norm estimates in drafts 006--007, plus elementary analytic complexification of the assumed reference germs, are used. Differentiate the l=0 and l=1 series terms to obtain (2); l>=2 first contributes at order m+3 to the derivative. Evaluate the leading integral norm as in draft 007. No outside theorem is imported.
