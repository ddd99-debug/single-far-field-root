# A computed relative cut term from the same actual shell field

AUTHOR_RESEARCH. This is an exact real-Wick/distributional identity under the slice hypotheses below. It is NOT yet the required full holomorphic successor transport. No verification acceptance is asserted.

## 1. Actual data and the precise slice hypothesis

Use the real orthogonal X coordinates of packet005: X1=y1, X2=(y2-y3)/sqrt(2), X3=(y2+y3)/sqrt(2). This changes the incident direction by the same real orthogonal map, preserving its coefficient. Let E(v)=e(v) on A=K\closure(D), and E=0 on D and outside K. Because e is smooth up to both complete walls and zero there, E is compactly supported and globally Lipschitz. Its weak first derivatives are (partial_j e)1_A. With L=Delta+kappa^2 and both material-to-fluid normals,

    L E=q_D delta_GammaD-q_K delta_GammaK.                       (C1)

Proof: integrate E L phi on A and use e=0 on the whole boundary; the remaining term is -integral_(boundary A) phi partial_nA e, with boundary A=Gamma_K-Gamma_D. This fixes all signs and includes the complete actual shell eigenspace.

Write v=(V,h), V in R^2, and take target y=(X,a+i t), X in R^2, t>0. For the direct Fourier proof assume a is a regular value of height h restricted to BOTH original walls. This is an explicit extra slice condition for this calculation, not an extra hypothesis on T_QN. In particular the proof below does not silently assume that the original a=0 slice of an arbitrary D is regular. A source wall may have a planar patch or a critical height there. Limits to such a slice require the separate prescription discussed below.

Set F_a(X)=E(X,a) and G_a(X)=partial_3 E(X,a), with the actual a.e. traces. F_a is Lipschitz and compactly supported; G_a is bounded, piecewise smooth and compactly supported. The zero Dirichlet traces are crucial: no delta term occurs in the first derivative of E.

## 2. The specified root evaluation, not an actual continued branch

For a source with h != a, use the square root of

    q=|X-V|^2+(a+i t-h)^2

continued from the positive real distance at t=0. For all t>0 its imaginary part is 2t(a-h), so q never lies on the real cut and this is the principal square root. Define the two complete original-source evaluations with this prescription and put

    R_a(X,t)=S_K,+^sym q_K-S_D,+^sym q_D.                    (C2)

At a regular slice the sources with h=a have surface measure zero, so their values do not affect the single-layer integrals. The label sym records the symmetric lateral prescription if a limiting wall measure has a component on h=a. It is NOT a claim that (C2) is the post005 holomorphic branch. The same definition works with the incoming kernel phase; its relative difference is identical by the entire-J shell identity.

The single-layer form (C2) is used only AFTER the actual zero values on the two original walls and the full distributional Green identity (C1). No moved source trace is set to zero. The ensuing cut formula recovers both initial value and derivative traces of the same e.

## 3. Partial Fourier derivation including both traces

Use Fourier transform in X with convention hat f(xi)=integral exp(-i xi.X)f(X)dX. Put eta^2=kappa^2-|xi|^2, initially with the usual outgoing limiting value Im eta>=0. The partial transform of the outgoing Helmholtz kernel is

    g(h)=i exp(i eta |h|)/(2 eta),
    (partial_h^2+eta^2)g=-delta_0.                         (C3)

Indeed it solves the homogeneous ODE on both half-lines, is outgoing/decaying there, is continuous, and its derivative jump is -1. These properties fix the one-dimensional Green function. Transforming back gives the physical Helmholtz kernel by uniqueness; no mode is dropped, including eta=0, which is treated by its limiting distribution.

For the prescribed complex target, with h now measured from a, the two source half-line kernels are

    g_t(h)=i exp(i eta h+eta t)/(2 eta), h>0,
    g_t(h)=i exp(-i eta h-eta t)/(2 eta), h<0.             (C4)

This continuation is justified on each h != 0 by the nonzero root just specified. Equivalently both sides solve the tempered Wick wave Cauchy problem in (X,t) with the same initial kernel and its i partial_3 derivative. High-frequency factors in (C4) are oscillatory in t, not a falsely omitted growing high-frequency exponential.

Since R=-Phi*(L E), integrate by parts on the two source half-lines. All remote boundary terms vanish because E is compactly supported. At a regular slice, hat E and its first h derivative agree from the two sides. At h=0,

    g_+=i e^(eta t)/(2 eta), g_-=i e^(-eta t)/(2 eta),
    g_+'=-e^(eta t)/2,       g_-'=e^(-eta t)/2.

It follows exactly that

    hat R_a(xi,t)
      =(g_+-g_-) partial_a hat E(xi,a)
                             +(g_-'-g_+') hat E(xi,a)
      =cosh(eta t) hat F_a(xi)
                      +i sinh(eta t)/eta hat G_a(xi).            (C5)

Both functions of eta in the last line are entire in eta^2, so their limits at eta=0 retain the threshold modes. Formula (C5) is the Cauchy evolution

    (partial_t^2-Delta_X-kappa^2)R_a=0,
    R_a(X,0)=F_a(X), partial_t R_a(X,0)=i G_a(X).        (C6)

It is the ORIGINAL negative-mass Wick equation. The source derivative term iG_a is indispensable.

The calculation can be made distributionally by first localizing xi away from eta=0, performing the compact h integration, and then taking the displayed entire eta^2 limit. Regular height gives a smooth local pushforward in h of the wall densities, so the products and integration by parts in (C4) are defined. No holomorphic extension of the nonanalytic D wall or of q_D is used.

## 4. The complete cut kernel and its rim term

Let

    K_kappa(t,rho)=1_(rho<t) cosh(kappa sqrt(t^2-rho^2))
                                /(2 pi sqrt(t^2-rho^2)).

Its spatial Fourier transform is sinh(eta t)/eta: it solves the displayed wave equation for t>0 with initial value zero and initial derivative delta. One direct verification uses polar coordinates for the initial derivative and differentiation in the interior; the distributional cone boundary is obtained by differentiating the locally integrable kernel, not by dropping its rim. Consequently

    R_a=partial_t(K_kappa(t)*F_a)+i K_kappa(t)*G_a.       (C7)

Here partial_t is a DISTRIBUTIONAL derivative of the complete integral. Writing only the pointwise derivative of its integrand would omit the rim contribution.

The signs are independently visible on the actual source cut disk. Set tau=sqrt(t^2-|X-V|^2)>0. The two roots at h=a are r=-i tau on the h>a side and r=+i tau on the h<a side. Their kernel jump is -C(r=+i tau), independently of the outgoing/incoming sign. With source normal +e3,

    C(+i tau)=-i cosh(kappa tau)/(2 pi tau),
    partial_h C(+i tau)
        =t[kappa tau sinh(kappa tau)-cosh(kappa tau)]/(2 pi tau^3),
    alpha_C[e]|cut
        ={ t[kappa tau sinh(kappa tau)-cosh(kappa tau)] e/(2 pi tau^3)
                           +i cosh(kappa tau) partial_3 e/(2 pi tau) }dV.
                                                               (C8)

The first term in (C8) is precisely the interior derivative of the first convolution in (C7). The excised cone-rim boundary supplies its finite-part completion. Thus (C7), not the absolutely divergent bare integral of the first term at tau=0, is the complete signed relative C contribution. The J term cancels in the jump. No anti-invariant term has been discarded.

For a version that avoids a bare hypersingular integral entirely, substitute V=X+t w, |w|<1, into K*F and differentiate that integral. For Lipschitz F the result contains both F(X+t w) and w.grad F(X+t w), with weight cosh(kappa t sqrt(1-|w|^2))/sqrt(1-|w|^2); all these weights are integrable. This is an explicit definition of the completed rim term using the same actual source values and derivatives.

## 5. Actual bound and exact support consequence

The positive kernel has integral sinh(kappa t)/kappa. Differentiating after the preceding disk rescaling gives

    |R_a(X,t)| <= cosh(kappa t)||F_a||_infinity
          +sinh(kappa t)/kappa (||grad_X F_a||_infinity+||G_a||_infinity).
                                                               (C9)

The quantities on the right are finite norms of the same REAL shell field and its real gradient. They are paid by the fixed actual positive problem on the compact shell; they are not unknown complex continuation norms. For the full sharp, repeat the calculation with conjugate E and velocity i conjugate(G_a), rather than conjugating a value at the same complex target. The norms coincide.

Formula (C7) also gives the exact support statement

    R_a(X,t)=0 if dist(X,supp F_a union supp G_a)>t.       (C10)

The normalized K is contained in the real unit ball. Thus every such support lies in the planar unit disk. On the escape slice a=0, when that slice satisfies the stated regularity hypothesis, X=(Z,b(Z)), t=b(Z). Packet002's bound L=b/Z<89/100 gives

    |X|-t=Z/(sqrt(1+L^2)+L)>4Z/9.

Indeed sqrt(1+(89/100)^2)+89/100<9/4, by squaring positive rational quantities. Therefore R_0(Y(Z))=0 for Z>=9/4. This is a vanishing of the SPECIFIED RELATIVE cut evaluation, not a tail bound for the actual continued U. In fact the same region has no real-source incidence with either wall, so equality of their principal physical-source tails is also consistent with this statement.

## 6. What this computes after the paid005 output

Where the actual common germ U_sigma is already supplied by005, define the precisely labelled corrections to the specified cut evaluations by

    H_E,sigma=U_sigma-[p_sigma-S_E,sigma^sym q_E^sigma], E=D,K.

Their signed DIFFERENCE is now computed from the actual shell data:

    H_D,sigma-H_K,sigma=-R_a,sigma.                       (C11)

This is more specific than an unnamed relative period: (C5)–(C8) give its exact source Cauchy data, anti-invariant kernel, and rim completion. However it controls only the difference of corrections. Even where (C10) makes that difference zero, their common correction has not been bounded. A relative cancellation cannot supply the missing absolute two-phase budget.

At a contact, the cut evaluation or its correction need not be a holomorphic three-variable germ. Formula (C11) must not be promoted to the full holomorphic successor identity demanded by the task. Its actual common U is supplied only on the already paid target region. Past that region, writing the same symbol U would be circular.

## 7. Critical-height and planar-patch boundary

For a planar source atom at h=a, multiplying (C4) by that atom requires a prescription. The symmetric prescription is g_t(0)=(g_++g_-)/2. If hat E has one-sided first derivatives d_+,d_-, its second derivative has atom (d_+-d_-)delta_0. Including that atom in the integration by parts gives

    hat R=cosh(eta t)hat E(a)
                     +i sinh(eta t)/eta (d_++d_-)/2.     (C12)

Thus using only one derivative trace would change the formula. This elementary atom calculation does not prove existence of all one-sided pushforward traces at every arbitrary critical height of a C-infinity wall. A full extension to all such heights is not claimed here. The original T_QN includes them. They cannot be removed by assuming D analytic or generic. For the universal successor problem this remains part of the source evaluation obligation, although (C1) and the finite-chain Stokes identities of DERIVATION_001 remain valid without this extra slice hypothesis.

## 8. Scope and next arrow

Dependencies: actual e and full Green/plane signs from DERIVATION_001, packet002 and C048; the displayed partial Fourier ODE, integration by parts, and wave kernel calculation. No new external-paper theorem is imported. No scattering numerics or parameter scan was performed.

First unproved arrow: turn the computed relative cut correction into a PAID full holomorphic successor identity for the SAME U_+,U_- and control its remaining common C contribution. The current formula alone supplies neither that continuation nor b_Z^+ b_Z^-<1. It is saved as an actual-data calculation, not sent for a symbolic acceptance.
