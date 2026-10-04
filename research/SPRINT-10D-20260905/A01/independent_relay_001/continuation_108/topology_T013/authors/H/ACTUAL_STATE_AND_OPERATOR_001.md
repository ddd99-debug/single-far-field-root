# H: actual state and operator, first frozen reconstruction

Role H; RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. Requested gpt-6-astra/ultra; backend UNKNOWN. Same Goal reference 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611; predecessor T012. This file is author research, not a review or a new acceptance.

## State origin and scope

Use C105 STATEMENT.md and PROOF.md, frozen commit 277867aac075f0a6a9f4a4e3110963e00f26f08a, staged under inputs/c108/C105. The exact proof SHA256 is f0fe52b6557902521c4fd0421d6ea13396ea38d63eda5383ad46387e1f1869c8. Parts III–VI construct the SAME selected augmented section and a ramified arc theta(s)=(t(s),u(s),chi(s)), c_sec(theta(s))=0, t(s)=kappa*s^m+O(s^(m+1)), m>=1, kappa>0. Part IX, lines 1368–1391, sets s0=s*/4 after its shrinkings, t0=t(s0)>0 and S0 to the actual section at theta(s0). This is an existentially specified attained state, not invented coordinates or a computed root. Its analytic annulus, parameter domain and source clearance are those established in that proof. No new interval is asserted.

Before centering, I=(1-t)q0(u,chi)+t*p, p=exp(ix3), and U=I+P_A[-I|boundary A]. Only the P_A term is outgoing. Phi,Q determine actual nested ball-like A,B. After the exact true-barycenter translation and compensating phase, I_z=(1-t)q_z+t*p with q_z=exp(-iz)q0(x+z e3). The original fixed plane is unchanged, but the incidence is not the plane for t<1. Original k,d are recovered by the source's rotation/scaling.

## Complete operator

At a real exact zero state set E=Tr_B P_A, Mf=f_B-E f_A, a=exp(-i chi)partial_nuA U, b=exp(-i chi)partial_nuB U. Both normals point out of their materials. E evaluates only in A's actual exterior. Let zeta=u+iv, v=1/10; Rf=Re f-(u/v)Im f, Sf=Im f/v; b_R=Rb, b_I=Sb, m=b_I/b_R, J_bf=Sf-m Rf, c0=v alpha/gamma. Then

    A_S h = c0 J_b E(a h),
    e_S(f) = c0 J_b M(exp(-i chi)f),
    G_j = e_S(Q_j),
    L_*(h,d) = P_{>=1}(A_S h - sum_j d_j G_j).

All products are reflected real products: at real state F#(mu)=conj(F(conj mu)); in complexified bookkeeping use both outgoing/incoming slots with the same geometry and coefficient reflection. No division by the individual complex normals a,b occurs. The reciprocal b_R^{-1} needs a bound on the full required complex ellipse.

In the unnormalized P_l basis, X_sigma has squared norm sum_l exp(2 sigma*l)(l+1)^(-1/2)|h_l|^2, equivalent to A_sigma^(1/4) in normalized harmonics. The raw target is P_{>=1}X_H, H=sigma+log(1/Q). Set D_n(Q,u)=(Q/Qbar)^(n+1)D_n(u), where D_n(u) is the exact full seed row n+3,column n denominator. The full normalized output is

    N_(Q,u) f = (f_1,f_2,{f_(n+3)/D_n(Q,u)}_(n>=0)).

Thus Ltilde=N_(Q,u)L_* maps X_sigma(real) x R^2 to R^2 x X_sigma(real). In a normalized harmonic matrix the row shift includes sqrt((2n+7)/(2n+1)); it is not dropped. The shape high block is B_S h={ (A_S h)_(n+3)/D_n(Q,u) }.

The old proof establishes invertibility by a norm-small difference from the full seed operator. No new compactness, index or non-small inverse has yet been proved here.

## Actual core, weighted constant, center and source interfaces

In the old invertible neighborhood,

    h(f)=B_S^{-1}N_Q P_{>=3}e_S(f),
    C_S(f)=(A_S h(f)-e_S(f))_(1,2),
    k(f)=-R[M(exp(-i chi)f)-E(a h(f))]/b_R.

C_S is real-linear. It is not c_sec, c_sec/t or a complex-linear compatibility map. K_Q=[C_S(Q_1),C_S(Q_2)] is the actual augmented source response, not two legal zero-control rates. At an exact two-wall zero, actual shell Green gives integral_B b_R(A_S h-e_S(f)) dS=0. If the high rows vanish, C0=-omega1 C1-omega2 C2 with omega_j=integral_B b_R P_(j,S)dS / integral_B b_R dS. The true area and transported profiles remain.

On the zero-control arc the centered true incident derivative is

    f_true = t_dot(p-q_z)+(1-t)(q_z,u u_dot+i q_z chi_dot+z_dot (partial3-i)q_z).

Its complete linearized wall equation is -E(partial_nuA U X_A)+partial_nuB U X_B+M f_true=0. The source-center term occurs once. It has zero compatibility core under the synchronized translation identity, but a nonzero coordinate/geometry cost. Differentiating the augmented section yields C_S(f0)+K_Q Dc_sec=0; along the exact arc Dc_sec=0, so both real core equations still have to hold. Invertible K_Q cannot replace this requirement.

## Structural test selected

Keep the exact meridian gauge y=e^(s/2)sqrt(M)w and its complete Green equation

    y=Dg-G(V_Phi y)+Z[(B_Phi-B0)y(0)].

Here s in [log Q,0], w(s)=sigma+s-log Q, V_Phi=e^(2s)(J-b^2)+(J/M^2-1)/(4(1-mu^2)), and B_Phi=1/2+M_s/(2M)+M_1^(-1/2)Lambda_X1 M_1^(-1/2). The meridian normal factor is (r sqrt J)^(-1), and dS=r^2 M sqrt J dOmega. This is the actual outer outgoing conormal, not a shell Dirichlet inverse. The next test is whether the volume Green term gains a polynomial order after the exact increasing-width normalization, and precisely what the boundary term would additionally require. Any compactness inference from a weaker angular width is rejected.

First unproved arrow: control the complete normalized reflected real operator at actual states outside the old small chart by a proved principal structure and remainder estimate.

## Source-read coverage so far

Entire T013.md and USER_TASK.md; root BOUNDARY_C108.json; relevant INPUT_MANIFEST_C108 entries; entire C105 STATEMENT and DEPENDENCY_SCOPE; C105 PROOF Parts I–IX and Part X through line 1399; full C095 infinite_inverse and analytic_foundations (including corrected finite-order Leibniz, weighted flux, actual-source continuation). C100–C104 ATTEMPTS_AND_FAILURES read as navigation only, not mathematical premises. Carrying certificate bodies and further targeted predecessor proofs are to be recorded separately if used.
