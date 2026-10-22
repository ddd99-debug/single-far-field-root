# B003 — full Laurent recovery with exact Legendre/Fourier weights

AUTHOR_RESEARCH auxiliary estimate. This is a distinct alternative to B002's polynomial inverse lifting. It uses the unchanged ACTUAL response to F; no new inverse, preconditioner, finite head, section, or physical state is constructed. The estimate below sharpens a generic reconstruction majorant. It is NOT yet an improvement over the actual-source section-curvature baseline in lead003/C117 lead004.

## Statement and exact hypotheses

Use the actual S_b and canceled source F of B001. Let (h,j,k)=(X_A(F),X_B(F),k(F)) be the complete paid real response, so

    L(h,j)-Gamma k=-F.

Thus both current Q high returns, both low rows, every angular degree and the current physical weighted constant are already solved. At matching widths sigma,H=sigma+log(1/Q), suppose h in X_sigma, j in X_H, where

    ||g||_w^2=sum_(l>=0) exp(2w l)(l+1)^(-1/2)|g_l|^2,
    g=sum g_l P_l.

Use the actual paid multiplier branches to set g_A=h/(Q sqrt J_Q), g_B=j/sqrt J_1, and E_A=||g_A||_sigma, E_B=||g_B||_H. No derivative upgrade of the inverse is used. Let Phi have its old full twelve-derivative norm at width H. Choose 0<delta<min(1,sigma/2), h_out=H-delta, and 0<xi<=min(1,delta). Put tau0=sigma/2>0 and

    C0=1+sqrt(pi/[2(1-exp(-2tau0))]),
    S_r(delta)=[sum_(l>=0)(l+1)^(2r-1/2)exp(-2delta l)]^(1/2),
    K_Phi=||Phi||_(12,h_out+xi).

Every displayed series includes its full tail. Let A_n,B_n be the even Fourier coefficients of g_A,g_B. The exact old Laurent reconstruction gives the following bound:

    ||Xi(F)||_(12,h_out)
      <=K_Phi {xi^-1 |B_0|
        +[8 C0/(1-Q^2)] [S_12(delta)+xi^-1 S_0(delta)](E_A+E_B)}. (B3.1)

Here dot Q=Q(A_0-B_0), f_0=B_0, and Xi=D Phi f. Both means are retained. Constants use the FULL Phi norm, not only Phi-bw. Setting xi=delta/2 yields a safe generic bound

    ||Xi(F)||_(12,H-delta)
       <=C(Q,sigma_min) ||Phi||_(12,H) delta^(-49/4)(E_A+E_B), (B3.2)

on compact positive-width/modulus ranges, for delta<=1. The exact series B3.1 is preferable when comparing concrete constants. No constant in B3.2 is asserted to be smaller than a previously selected finite constant at a particular delta.

## Proof: exact coefficient conversion, not an inverse regularity assertion

Put a_k=binom(2k,k)/4^k. Multiplying the two binomial generating series gives

    P_l(cos theta)=sum_(k=0)^l a_k a_(l-k) exp(i(2k-l)theta). (B3.3)

Indeed their product is (1-2z cos(theta)+z^2)^(-1/2), whose z^l coefficient is P_l. Hence all Fourier coefficients of each P_l(cos theta) are nonnegative, even, supported in |n|<=l and sum to P_l(1)=1.

For tau>0, their exponentially weighted sum is at most 2P_l(cosh tau). The elementary integral identity

    P_l(cosh tau)=(1/pi)int_0^pi(cosh tau+sinh tau cos v)^l dv

follows by summing its generating series and integrating (a-b cos v)^-1 with the substitution tan(v/2); it gives the same Legendre generating function. Factor out exp(tau l). Since 1-cos v>=2v^2/pi^2 on [0,pi],

    cosh tau+sinh tau cos v
      =exp(tau)[1-(1-exp(-2tau))(1-cos v)/2]
      <=exp(tau) exp[-(1-exp(-2tau))v^2/pi^2].

Gaussian integration, and then l>=1 versus l=0 separately, give uniformly for tau>=tau0

    P_l(cosh tau)<=C0 exp(tau l)(l+1)^(-1/2).          (B3.4)

Define the complete Fourier moment

    L_r(g,tau)=sum_(n in Z)(1+|n|)^r |g_hat_n| exp(tau |n|).

Using B3.3–4, |n|<=l and Cauchy–Schwarz in the EXACT raw coefficient norm,

    L_r(g,w-delta)
      <=2C0 sum_l |g_l|exp((w-delta)l)(l+1)^(r-1/2)
      <=2C0 S_r(delta)||g||_w.                         (B3.5)

Absolute convergence justifies every exchange and the actual infinite Fourier series. There is no assumption that a deformed outer normal or either Q response is a polynomial. The gain over the deliberately coarse old strip bound is the factor (l+1)^(-1/2) in B3.4, retained before the coefficient norm is estimated.

## Exact two-wall reconstruction and the thirteenth derivative

Use the old formulas, independently substituting both circle conditions:

    f_n=2(B_n-Q^n A_n)/(1-Q^(2n)),
    f_-n=2(Q^n A_n-Q^(2n)B_n)/(1-Q^(2n)), n>=1,
    f_0=B_0, dot Q=Q(A_0-B_0), Xi=D Phi f.

They give Re f=g_B on the outer circle and Re f=g_A-dot Q/Q on the inner. The normal of Xi is r sqrt(J_r) Re f, and the inner modulus motion adds dot Q sqrt(J_Q). Consequently these are the SAME two actual normals, including both means. The source controls k are separate from those means.

The exact coefficient inequality is

    |f_n|+|f_-n|<=4(|B_n|+Q^n |A_n|)/(1-Q^2).

For the highest map derivative use the product rule on D^12(D Phi f). The term D^13 Phi f is bounded by xi^-1 K_Phi |f| via Cauchy on the genuinely larger annulus. The other terms for a monomial w^n sum to [(|n|+1)^12-1]K_Phi |f_n|exp(h_out|n|). Lower derivatives are dominated since xi<=1. Therefore

    ||Xi||_(12,h_out)
      <=K_Phi sum_(n in Z)[(|n|+1)^12-1+xi^-1]|f_n|exp(h_out|n|). (B3.6)

This is exactly the C118 C002 product-rule cost, with no omitted thirteenth derivative. Combine it with the preceding coefficient inequality and B3.5 at outer width H and inner width sigma. The exact identity

    Q^n exp((H-delta)n)=exp((sigma-delta)n)

matches the inner contribution. Dropping the harmless negative -1 in B3.6 proves B3.1. No artificial angular widening occurs.

For r=12 the summand exponent in S_r^2 is 47/2, so the elementary geometric-power/integral bound gives S_12(delta)<=C_12 delta^(-49/4). For r=0 the function (x+1)^(-1/2)exp(-2delta x) is decreasing, whence

    S_0(delta)^2<=1+int_0^infty x^(-1/2)exp(-2delta x)dx
                   =1+sqrt(pi/(2delta)),

and S_0(delta)<=C delta^(-1/4). With xi=delta/2, its derivative cost is O(delta^(-5/4)), not zero. The constant Fourier mean satisfies

    |B_0|<=C_H E_B,
    C_w=[sum_l exp(-2wl)(l+1)^(1/2)]^(1/2),

by B3.3 and Cauchy–Schwarz. This costs O(delta^-1) in B3.1. The r=12 term dominates these powers for delta<=1, proving B3.2. Also

    |dot Q|<=Q(C_sigma E_A+C_H E_B).                    (B3.7)

## Poles, current geometry, weighted constant, center and source payment

The g_i are even analytic functions of theta; near both 0 and pi their even power series are analytic in cos(theta) at the corresponding pole. The original nonzero M,J branches and the Laurent real symmetry remain. B3.1 is a norm estimate in those same charts, not a proof of new pole disks, embedding, reach, gap or material legality. A finite update must still remain inside each of their separately paid margins.

The actual full response used here contains the weighted constant fixed with the current b_R dS. B3.3 does not replace dS by reference area in the physical equations; it merely converts the already recovered normal functions' reference coefficients. For a projected split load the residual constant need not vanish, so no such split is independently called a physical full response.

Centering uses the actual quotient once:

    z_F'=Vol(A)^-1 int_boundaryA (y3-z)h dS.

Its bound uses the current area, volume and ordinary positive-width embedding constant on h. Subtract z_F' e3 from BOTH embeddings, adding its constant-map norm to the centered Xi bound. The synchronized source derivative includes z_F'(partial3-i)I_b, with ALL c_b Q terms and its actual source-compact bound. The original plane is invariant under this synchronization. No endpoint assertion I_b=p follows.

## Substitution of the actual source and comparison, with no new step claim

Let C_mult bound the two actual J multipliers, and C_resp bound the COMPLETE old response (including high/low/both-Q/flux) from this actual physical residual class at H. Then

    E_A+E_B+|k| <= C_mult' C_resp ||F||_H,
    F=E[Zvec_A.grad Dcal+J_A/t_b^2]
                              -[Zvec_B.grad Dcal+J_B/t_b^2].

The norm is of this whole canceled difference; it is NOT the norm of rbar plus a separately paid W. Thus B3.1/2 provide a legitimate bound for the requested Xi(F). If the only source substitution is C117 lead002's

    ||F||_H <= C_R[Z_A^2+Z_B^2+Z_A Z_B+(Z_A+Z_B)||V||_input],

with its actual stronger input/slack and corrected 17/4 ->13/4 conormal signature, the resulting source bound is STILL that old majorant. A sharper Laurent power has not created a signed source correlation.

At the SAME output width loss Delta, B3.2 has power Delta^(-49/4), while the coarse old recovery can be read as C_old(Delta/3)^(-15). This is an elementary generic reconstruction sharpening, with explicit new constants. It does not establish a smaller actual numerical bound without comparing constants and source norms. More importantly, lead003/C117 lead004 already bound this particular Xi(F) from the old section's Z_t,d_t in fixed smaller strong spaces. Those fixed composition constants pay spare width and D^13 Phi. B3.2 has not proved it is smaller than that actual-source baseline.

The old nonlinear delta^-40 remainder, cumulative 8delta0 iteration loss, actual off-zero DtN residual, normal/area/center/source derivatives and chart acceleration are UNCHANGED here. No improved nonlinear exponent, correction cap, step, new protected range or terminal pair is claimed. B3.1 is an auxiliary comparison tool; it does not satisfy the stage's main actual-source gain by itself.

## Dependencies, limitations and reproduction

Used full derivations: C118 C002 (Laurent/product rule), C105 III–V and VII (actual weak inverse/multipliers/physical flux), C095 infinite_inverse (coefficient conventions); exact local read paths are recorded in B's read scope. The coefficient estimate B3.3–5 is proved above from elementary generating/integral identities. No external theorem is imported and no global firstness claim is made. C107's staged corpus-scope index was read; the body claim shards are not present among the current manifest aliases, so an exhaustive prior search is NOT claimed.

Reproduce using B3.3, the displayed Gaussian bound, raw weighted Cauchy–Schwarz, and the unchanged exact Laurent coefficients; keep every infinite sum and the positive sigma reserve. No computation service or numerical scattering was used.

First still-unpaid implication: this complete actual-source bound (or a signed/correlated refinement of it) must beat the already paid actual-source strong baseline and fit the full finite-step margins. No such comparison has been established.
