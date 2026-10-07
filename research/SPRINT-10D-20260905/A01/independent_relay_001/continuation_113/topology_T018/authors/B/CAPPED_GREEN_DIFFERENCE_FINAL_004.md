# Last bounded follow-through: actual C109 Green differences on U002

AUTHOR_RESEARCH, not an accepted theorem or a new protected region. This supplements, and does not erase, coefficient001, forward002 and follow-through003. The C109 STATEMENT and entire PROOF have now been read. Its far logarithmic level is denoted Bfar below, to distinguish it from the fixed dimensional seed radius b0=b. S* remains exactly the C111 positive-phase state at t0=tau/4. All widths, sources, real controls, common centering and original t are those of U002.

## 1. The available annulus DOES fit a far level

Take the already allowed collar 0<delta<=eta/4, and set

    Bfar=Hc+eta, epsilon=eta/4,
    hcap=Bfar+epsilon=Hinf-11eta/4 < Hg=Hinf-eta.

Then Bfar-Hc-2delta>=eta/2>0. The C109 annulus from exp(-Hc-epsilon) to exp(Bfar+epsilon) is strictly inside the actual Hg annulus. No extension beyond closed Hinf, width reset, different anchor or new candidate is used. For a=log Q or a=0, put

    T=Bfar-a, theta(s)=min(Hc+s,Bfar-s), a<=s<=Bfar.

It has theta(a)=Hc+a, theta(Bfar)=0, and equals Hc+s through the requested short collar. Both meridian arguments on the epsilon-wider ellipses are in the above annulus. Thus lack of complex domain is NOT an automatic obstruction to this route.

What the candidate's definition alone does not guarantee is that ALL intermediate real levels through exp(Bfar), rather than only X_Q and X_1, have the required nesting and remain regular. This is a separate, checkable condition on the SAME Phi. The enclosing sphere for the ordinary forward representation must contain this entire real shell. It can be enlarged as a representation of the same outgoing field, retaining its full DtN; this changes neither k nor the source nor a zero wall.

## 2. A sufficient actual far-geometry test and its coefficient bound

Write ePhi=||Phi-b0 w||_(Hg,12), d=Hg-hcap and

    Dmap=2 exp(hcap) exp(-d)/(1-exp(-d))^2,
    z=Dmap ePhi, m=b0-z, M=b0+z.

The complete Laurent divided-difference argument of 003(K1) gives |Phi'-b0|<=z and |M_r-b0|<=z throughout the whole far lens, including both poles. Impose the explicit sufficient test

    z<b0,  ePhi<b0 Qmin, Qmin=min I.                    (G1)

The second condition is merely a convenient winding check; it is not silently assumed for U002. For any two points w,v in the compact annulus, summing the positive and negative Laurent monomial divided differences gives

    |Phi(w)-Phi(v)-b0(w-v)|<=z |w-v|.

Thus Phi is injective there. On a real circle, real symmetry and M_r>0 send its upper semicircle to the upper meridian half-plane. The winding check makes each entire circle enclose zero, and injectivity makes the resulting Jordan curves nested as r increases. Revolving their upper arcs gives nested embedded ball-like levels with connected exteriors. Phi' does not vanish; at each pole its real derivative is positive. The meridian conformal Jacobian and the azimuthal Jacobian are positive, so this is an outward regular foliation with the actual shell in the inner exterior. Quantitative inverse metrics follow from |Phi'|,|M_r|>=m and Qmin<=r<=exp(Bfar). These checks can be replaced by direct stronger information about the actual Phi; failure of (G1) is not failure of the foliation.

For a pair Phi,Phi*, use eMax=max(ePhi,ePhi*) and the corresponding z,m,M. Put dz=Dmap||Phi-Phi*||_(Hg,12). Exact product differences give

    |Delta J|<=2M dz,
    |Delta(J/M_r^2)|<=2M dz/m^2+2M^3 dz/m^4=:dRatio.

The actual C109 potential, in the normalized physical k=1 variables, is

    W=e^(2s)J+(J/M_r^2-1)/(4(1-mu^2)).

Both polar quotients are holomorphic: their numerators vanish at mu=+1 AND -1. At the boundary of an ellipse of width theta+epsilon, |1-mu^2|>=sinh^2(epsilon). The maximum principle, including the removable poles, therefore proves the actual full-lens bounds

    BW=exp(2Bfar) M^2+(M^2/m^2+1)/(4 sinh^2(epsilon)),
    dBW=exp(2Bfar) 2M dz+dRatio/(4 sinh^2(epsilon)).     (G2)

The second expression vanishes at the anchor. No singular pole estimate or hidden field constant occurs here. For either p=1/4 or p=17/4 set

    Ceps(p)=2/(1-exp(-epsilon))
            *sum_(j>=0)(2j+1)^2(j+1)^p exp(-epsilon j),
    Mp=Ceps(p) BW, dMp=Ceps(p) dBW.                    (G3)

These bound multiplication by W and Delta W at every capped and uncapped lens weight. The sum is complete and convergent. Unlike 003(K2), W includes the seed b0^2 e^(2s); it is not supposed small. In particular its majorant grows at least with exp(2Bfar), a material cost of this route.

Neither (G1) for the actual positive-t anchor nor favorable numerical sizes of (G2) are supplied merely by the existential old tau. This is not a reason to discard the method: these are the exact additional checks it requires on U002, without redefining U002 to have them automatically.

## 3. Exact Green DIFFERENCE and a quantitative critical-width estimate

First fix the same a in both fields. For inner-A transfer this means Q=Q*. For the outer conormal take a=0; then this entire calculation is INDEPENDENT of Q, since the outer material X_1 depends on Phi alone. The latter observation directly addresses the conormal gap in 003(K7), without an unproved modulus transport.

Let y,y* be the actual gauged outgoing fields, g,g* their actual inner traces, and h,h* their actual traces at Bfar. No far trace is freely assigned. With A_l=l+1/2 use the full C109 kernels

    La,l(s)=sinh(A_l(Bfar-s))/sinh(A_l T),
    Lb,l(s)=sinh(A_l(s-a))/sinh(A_l T),
    G_l(s,r)=-sinh(A_l(min(s,r)-a))sinh(A_l(Bfar-max(s,r)))
                                      /(A_l sinh(A_l T)).

The exact difference identity is

    dy=La dg+Lb dh-integral G [W dy+dW y*].             (G4)

This is a difference of the SAME physical forward equation, with every degree retained. It is not an assertion that a shell Helmholtz Dirichlet inverse exists. The elementary reference inverse has A_0=1/2 and no zero mode.

Let cT=(1-exp(-T))^-1. Suppose actual ordinary differences have been bounded by

    sup_s ||dy(s)||_H^(1/4)<=FDelta,
    ||dh||_H^p<=HDelta,p,
    sup_s ||y*(s)||_(A_theta(s)^p)<=Ystar,p.

Sections 4 and 5 below specify what these ordinary quantities cost. They are not presumed new joint inverses. Choose a finite integer L with

    L+2>=2 cT T Mp,
    thetaMax=(Hc+Bfar)/2.

For p=1/4, apply C109's bounded capped exponential weights before splitting HIGH OUTPUT degrees l>L. Their W dy term is <=cT T Mp/(L+2) times the capped unknown. All lower output degrees are bounded by exp(thetaMax L) Mp FDelta. The dW y* term is bounded in its entirety by cT T dMp Ystar,p. Absorb only the displayed high-output half, and then pass monotonically through the caps. This proves

    sup_s ||dy(s)||_(A_theta(s)^p) <= Dp,
    Dp=2 cT [||dg||_(A_(Hc+a)^p)+HDelta,p
       +T (L+1)^(p-1/4) exp(thetaMax L) Mp FDelta
       +T dMp Ystar,p].                               (G5)

Here (G5) also holds at p=17/4, with the following explicit qualification and proof. Cap BOTH the polynomial gain and the exponential: on H^(1/4) use

    (min(N,K)+1)^(p-1/4) exp(theta(s) min(N,K)).

A degree-j multiplier changes this combined weight by at most (j+1)^p exp(theta j), including the underlying H^(1/4) ratio. Thus the same complete multiplier bound (G3) and the same high-output absorption apply. On l<=L the polynomial cap costs at most (L+1)^(p-1/4). The far lift requires the ACTUAL H^p trace dh, as stated. For every finite K the capped norm is finite by the ordinary H^(1/4) bound. Monotone convergence gives the claimed higher polynomial norm without assuming an H^(17/4) solution throughout the shell. The identical argument gives Ystar,p from g*, its actual H^p far trace and its ordinary H^(1/4) field. This is a specific extension of the C109 proof, whose declared theorem had p=1/4; it is not an attribution of that stronger theorem to C109's statement.

At fixed Q the exact ordered identity W_sigma Q^-N=W_Hc turns Dp into a bound for the actual normalized transfer difference K-K*. It does not commute multipliers through Q^-N. Coefficient001 retains their order. For variable Q the moving inner trace, interval and weights still need their own comparison; a fixed-Q formula is not a certificate for that whole coordinate.

## 4. The actual ordinary inputs: what C_Delta pays and what it does not

Apply forward002(F5) to the actual inner wall for A-forward work, and SEPARATELY to the actual outer wall X_1 for the own-B conormal work. All its chord, area, curvature and displacement constants are finite real quantities of those particular walls. It proves

    ||T_S-T_*||_(L2->L2)<=C_Delta,
    ||phi-phi*||_2<=M_CFIE*/(1-M_CFIE* C_Delta)
                            [||f-f*||_2+C_Delta||phi*||_2], (G6)

when the displayed denominator is positive. No sphere inverse bound from inner radius a is reused at outer radius b0. The outer old ordinary inverse has to be supplied in its own right. The source/data difference f-f* includes both evaluation geometry and gauge. For actual I its finite source coefficient difference is EXACTLY coefficient001(C1), and its real boundary evaluation is bounded by forward002(F7) with its declared source margin. For the pure operator test with a common gauged datum g,

    f=e^(-a/2) M_(e^a)^(-1/2) g.

Thus (G6) includes the nonzero difference of this boundary multiplier even when dg=0.

C_Delta is an L2 boundary-operator estimate. It must NOT simply be relabeled an H1 volume or uniform shell trace difference. Here is an explicit ordinary-energy way to pay that remaining input, using the old physical inverse only.

Construct an actual smooth real pullback Psi from the anchor truncated exterior to the current one, equal to the meridian identification on the whole real shell and the identity near the enclosing sphere. A collar extension beyond the far surface and its transition derivative are part of this construction. Its existence with small derivative follows only after the quantitative foliation and common collar checks, not from the complex width alone. Put

    q=||D Psi-I||_infinity<1,
    dd=3q+3q^2+q^3,
    dA=[dd+q(2-q)]/(1-q)^2,
    VDelta=dA+dd.                                      (G7)

Indeed det(D Psi) differs from 1 by at most dd, and
det(D Psi)(D Psi)^(-1)(D Psi)^(-T) differs from I by at most dA. The full outgoing sphere term is unchanged. Therefore the actual pulled variational forms obey ||a_S-a_*||<=VDelta in H1 x H1, at physical k=1. Let K_* be the OLD ordinary zero-trace variational inverse, C_E a fixed trace lifting bound and L_* the anchor full form bound. If K_* VDelta<1, put

    K_S=K_*/(1-K_* VDelta), L_S=L_*+VDelta.

For the full pulled solutions, the exact inverse-difference equation gives

    ||U_S o Psi-U_*||_H1
       <=C_E(1+K_S L_S)||df||_H^(1/2)
                             +K_S VDelta ||U_*||_H1.    (G8)

These are explicit determinant/metric perturbation coefficients. This is an ordinary FORWARD estimate using the retained old inverse, not a generic assertion that a new real shape inverse exists. C_E can be paid by the exponential collar lifting and the actual metric bounds in C109 Part III; it cannot be dropped from the numerical budget.

For clarity, (G8) pays FDelta without omitting the gauge derivative. On the reference shell let v=(M_S/M_*)^(1/2) and let G_* be the explicit anchor energy-conversion constant in C109 equation(2). Define C(v)=sup|v|+sup|gradient_(s,S2) v|, and similarly C(v-1). Multiplication in cylinder H1 is bounded by C(v). With Ctr=sqrt(2(1+1/T)), a valid expression is

    FDelta=Ctr G_* [ C(v){right side of (G8)}
                                  +C(v-1)||U_*||_H1 ]. (G9)

All derivatives of v are actual meridian quotients; their denominators are bounded by m in (G1). The source/data H^(1/2) difference can be bounded by the full coefficient multiplier sum, at polynomial order 1/2, with the same spare-width method (G3). Thus no critical analytic inverse is being assumed in (G9). A quantified construction of Psi, q, C_E and the old K_* on the enlarged real truncation is nonetheless required for a uniform U002 bound. The existence of their names is not their payment.

## 5. Farther traces, high polynomial order, and the source class

The far trace in (G5) remains the response of the same density in (G6). It can be paid by ordinary separated layer estimates at this REAL far level. One may use a genuinely small complex angular collar around that far level to bound all polynomial orders. This does not require a separated kernel on the CRITICAL outer ellipse that failed in forward002(F8).

For example, choose a collar of width epsilon_f>0 still inside the retained meridian annulus. Check for every far evaluation point and real source point on the particular own wall that |r|>=d_f>0, |r|<=R_f, |Xfar-Xwall|<=R_f, with one square-root branch; include the continuous interpolation to the anchor when taking differences. Real positive separation and sufficiently small epsilon_f can provide this, but its quantitative value must be computed from these actual bounds. If Jwall<=J_f, |Nwall|<=N_f, the complete combined kernel is bounded by

    K_f=exp(R_f)/(4pi)
                   [J_f/d_f+N_f R_f(1+R_f)/d_f^3].

For a comparison along such a nonsingular interpolation, let kappa bound |r-r*|, j bound |Jwall-Jwall*|, dA bound the exact normal-dot-displacement difference, A_* bound that anchor dot product, and m_f a common lower bound for the interpolated r. Direct scalar differentiation gives

    dK_f=exp(R_f)/(4pi) [j/m_f+J_* (1+R_f)kappa/m_f^2
       +dA(1+R_f)/m_f^3
       +A_* (R_f^2+3R_f+3)kappa/m_f^4].                (G10)

These quantities are obtained by the same squared-distance and area-vector differences as forward002(F5), without a singular diagonal at this separated level. Include the far gauge h_f=exp(Bfar/2)sqrt(M_far). The supremum of the actual far gauged trace difference is at most

    B_h= sqrt(4pi) [ ||h_f|| K_f ||dphi||_2
              +(||h_f|| dK_f+||dh_f|| K_f,*)||phi*||_2 ].

All suprema here are on the epsilon_f ellipse. A convenient conversion is

    P(epsilon_f,p)=4sqrt(pi)/(1-exp(-epsilon_f))
        *[sum_(l>=0)(2l+1)(l+1)^(2p)exp(-2epsilon_f l)]^(1/2),
    HDelta,p<=P(epsilon_f,p) B_h.                       (G11)

It follows by the full Laurent/Chebyshev approximation and normalized Legendre coefficients. This bounds p=17/4 with no finite spectral truncation. The identical estimate pays the anchor/current far trace needed to obtain Ystar,p and the ordinary undifferenced C109 bound.

For a TOTAL response to one of m,h,r1,r2,p, add the actual incident trace and its difference to (G10)-(G11). Those five inputs are entire and their exact source amplitudes are in coefficient001. They are NOT arbitrary independently selectable far data. A proof using the old X_L-to-complex-ball bound at the huge far radius would require 3(Rfar+s)<L, which is not supplied by the old frozen L and cannot be silently imposed. For these particular finite regular waves and the plane, use their entire series directly at Rfar (and its collar), so there is no such radius-of-definition restriction, but their possibly large exponential norms must be included. For a generic pure forward datum, only the outgoing layer is present and no entire-source evaluation is needed.

## 6. The former critical conormal gap has a concrete difference formula

Use the OWN outer-material forward problem with a=0, g=g*, and T=Bfar. Its geometry does not depend on Q. Differentiating the actual Green representation at its inner endpoint gives exactly C109(D5), with C=B_gauged(0)+A0:

    C g=-2A0/(exp(2A0 T)-1)g
        +A0/sinh(A0 T) h+integral_0^T La(r) W(r)y(r)dr.

Subtract the anchor identity. The first diagonal term cancels identically. Let epsFar=T-Hc>0 and

    Afar=2cT exp(-T/2)exp(epsFar)/(exp(1) epsFar).

For unit g in A_Hc^p, the actual difference therefore satisfies

    ||B_S(0)-B_*(0)||_(A_Hc^p->A_Hc^p)
       <= Afar HDelta,p+cT T [Mp Dp+dMp Ystar,p].      (G12)

Here FDelta,HDelta,p,Dp,Ystar,p are their unit-input uniform versions from (G5)-(G11), with dg=0. Every term tends to zero with the geometric change if the explicit ordinary bounds remain controlled. This is an ORDER-ZERO critical-width difference, stronger than the p to p-1 conormal slot identified in 003(K7). It uses actual far traces and all modes. It does not use a new inverse of the normalized real wall operator. A coefficient-reflected counterpart follows with the conjugated complete kernels; on the real candidate the bounds agree.

The physical conormal is recovered, at s=0, from the exact D3 identity

    B=alpha_g+M^(-1/2) Lambda M^(-1/2),
    alpha_g=1/2+M_s/(2M),
    Lambda=M^(1/2)(B-alpha_g)M^(1/2),
    T_normal=Lambda/(M sqrt(J)).

For inner levels retain the additional exp(-s) in B and the actual area exp(2s)M sqrt(J). Differences of every multiplier and alpha_g must accompany (G12); they are bounded by the same complete Laurent sums and one s derivative with the retained margin. Nothing identifies Lambda with the physical normal before the area is divided out. Centering then uses the shared single translation/phase and actual tangential and barycenter transports. This recovers the relevant normal inputs, rather than deleting them by a choice of projection.

## 7. What this settles, and what it does NOT settle

The critical-conormal obstruction recorded in 003 was specific to its short outgoing-boundary integral implementation. It is not a proof that critical propagation is unavailable. Equations (G1)-(G12) give a concrete alternative using the full C109 capped Green method on the SAME U002. The width reserve is sufficient. Actual geometry, own-A/own-B ordinary response differences and far traces are the extra quantitative inputs. Their resulting constants contain T, exp(2Bfar), a possibly very large output threshold L, and exp(thetaMax L); they are not a favorable smallness estimate merely because they are finite.

No values or upper bounds have been supplied that verify (G1), (G6)-(G11) uniformly on a radius vector reaching outside the WHOLE frozen C095/C105 sufficient set. Even if those tests are paid, a uniform full-joint old-anchor defect still needs the ordered real reflected products, all source/normal coefficients, weighted constant recovery and the complete finite-head/high-tail feedback. Those are not bounded below by complex outgoing uniqueness or by the pure complex transfer inverse. No parameter 2x2 replacement is made.

In particular (G12) controls actual response variation but creates no automatic t factor in

    D_geom[(1-t) M_response m+t exp(-i chi)M_response p]/zeta^2.

The derivative of M_response m is -E(a_m H_A)+b_m H_B plus the actual transport. Its normalized bound still pays 1/t. The original candidate has t>=t0/2, so a valid coarse bound pays 2/t0; it does not erase this cost. Likewise q_m/t requires BOTH eta_A/t and eta_B/t as in coefficient001 and the lead S2-S3. These costs survive the legal frozen row operation on F+DF. The dynamic projection residual-times-derivative attack does not refute that frozen operation and is not the reason for this checkpoint.

As a separate normalization check only: with the literal unscaled lower row c/t, the c coordinate of J_*^-1 J is (t0/t)c. At the INCLUDED endpoint t=t0/2 its defect on this quotient has eigenvalue 1, so a literal uniform norm <1 is impossible for that unrescaled formulation. Legal current-t row normalization can remove this elementary artifact; the lead's simultaneous preconditioning must specify that operation. This observation is not a failure of the physical joint derivative or a restriction of U002.

Old coverage is unchanged: coefficient001(C2)-(C3) compares the full old source cylinder/input ball and the whole old small complex state neighborhood, not just the C111 graph. No smaller tau, new root, altered L, or recentered source has been selected. No new protected point, exact zero, interval endpoint, original-plane solution, or physical exclusion has been established.

## 8. First open arrow and reproduction

First open arrow: pay the explicit actual U002 far-geometry/ordinary-forward difference budgets (G1),(G6)-(G11), with all input normalizers and modulus/transport terms, strongly enough that (G5),(G12) and the complete physical source products yield a strict FULL JOINT old-anchor defect on a region demonstrably exceeding the whole frozen old sufficient coverage. The first currently unevaluated numerical/inequality inputs of this arrow are the actual far-foliation bound at Phi* and the independent old own-B ordinary forward/energy bounds on that real shell. A conditional finite Green constant is not completion of the arrow.

Reproduce by the exact Laurent divided differences, the removable-pole maximum argument, full C109 elementary Green kernels, bounded exponential AND polynomial caps, actual CFIE kernel differences, and the displayed real pullback determinant calculation. Keep all outgoing modes, true far traces, source coefficients and once-only centering. No floating computation, model subcall, memory/search/verification service or external literature is used. This author does not accept its own findings.
