# Complete incident geometric main-part test

AUTHOR_RESEARCH, lead-only continuation after the three authors returned normally. Root steering004 is the proposed entry, not a verdict. This file does not replace the actual plane response by an incident-only solution. It tests one explicit ordered main part and returns every remaining physical term.

## 1. Exact same-plane outer column

On the real full meridian write Phi(e^(i theta))=Z(theta)+i rho(theta), L=sqrt(J_1). The actual outward normal has nu_z=rho_theta/L. Also Z_mu=-Z_theta/sin(theta), and the exact common-meridian transport is D_B h=sin(theta) Hper C_D(h/L). For x=h_B/L, the pure incident contribution is therefore

    bP_inc h_B-fP_inc,mu D_B h_B
           =i k c p_B [rho_theta x+Z_theta Hper C_D x].   (1)

Here c=exp(-i chi*)/zeta*, p_B=exp(i k Z), and k=1 in normalized coordinates. The actual remaining contribution is c[s_n h_B-s_mu D_B h_B], with s=P_A[-p|A]. The true inner E term and other source/anchor terms have not been discarded.

Set C_D=I+R_Q on nonzero modes, R_Q(m)=2Q^(2m)/(1-Q^(2m)); Hper kills the mean. Define

    T_Phi x=rho_theta x+Z_theta Hper x.

If Phi(w)=sum_(n in Z) phi_n w^n with REAL coefficients, uniform convergence on the paid annulus and differentiation give exactly

    T_Phi cos(m theta)=sum_(n in Z) n phi_n cos((n+m)theta), m>=0. (2)

For m=0 the Hilbert term is zero and (2) still holds. Negative n can return arbitrarily high input to finite output; they are not suppressed. At the sphere Phi=bw, (2) is exactly b cos((m+1)theta). This confirms the root orientation/sign and shows why multiplication by nu_z alone is not the full geometric incident column. The coth remainder is the ordered term Z_theta Hper R_Q, not zero.

## 2. A precise geometric factorization, before any physical range claim

This paragraph states its additional checkable geometry hypotheses explicitly. Suppose Phi' is nonzero on the closed annulus e^-Hg<=|w|<=e^Hg, with an interior neighborhood; its winding on the unit circle is zero and Phi'(1)>0. These are the old anchor's meridian branch hypotheses, with winding fixed along its actual old path from Phi=bw. They are not conclusions about a new unknown geometry. If only endpoint embedding is known, the winding hypothesis must be checked separately.

There is then a single-valued holomorphic log Phi' on this annulus: the integral of Phi''/Phi' around its generator is zero, so its primitive has no period; choose the real value at1. Reflection symmetry makes its Laurent coefficients real. Write

    log Phi'=l0+sum_(n>=1) l_n w^n+sum_(n>=1) l_-n w^-n,
    A(w)=exp(l0+sum_(n>=1)l_n w^n),
    B(w)=exp(sum_(n>=1)l_-n w^n), W(w)=B(w)B(1/w).

A and B are zero-free analytic in |w|<e^Hg. On the unit circle W=|B|^2>0, and

    w Phi'=w A(w)B(1/w).

For a real even x=x0+sum_(m>=1)x_m cos(m theta), its analytic completion F=x+i Hper x=x0+sum x_m w^m has REAL Taylor coefficients. Since w Phi'=rho_theta-i Z_theta,

    T_Phi x=Re[(w Phi')F]
             =W Re[w A(w)F(w)/B(w)].                     (3)

It follows, with all negative Laurent coefficients included, that the exact range of T_Phi on this analytic real-even space is

    {g real even : mean(g/W)=0}.                         (4)

Indeed the analytic function w A F/B has zero constant term. Conversely, if (4) holds, form the analytic completion G of g/W and put

    F=(B/A)G/w,  x=Re F.                                (5)

G(0)=0 makes this division regular at zero. The Taylor coefficients remain real, so (3) proves existence. Uniqueness follows because an analytic function with zero real boundary part and zero constant term is zero (or directly because all its real Taylor coefficients vanish). This is a concrete range computation for the geometric incident main part; it is not a range theorem for the complete physical pencil.

## 3. Paid width and auxiliary sequence norm

Use the explicit cosine-coefficient norm ||x||_(H,p)^2=sum_(m>=0)e^(2Hm)(m+1)^(2p)|x_m|^2, p=1/4. This is an auxiliary representation; the exact same-width Legendre/Chebyshev conversion and the L multiplier must be restored to compare with the task's normal-coordinate norm. For zero-constant G, division by w has norm <=e^-H in these positive-coefficient weights. Thus (5) gives

    ||x||_(H,p)<=e^-H ||M_(B/A)||_(Hardy,H,p)
                            ||M_(1/W)||_(cos,H,p) ||g||_(H,p). (6)

No boundary-width analytic extension is assumed: choose H<H1<Hg. On the ACTUAL closed Hg annulus let m=min|Phi'|>0, M=max|Phi'| and K=max|Phi''/Phi'|. A path from1 to w of length <=1+(1+pi)e^Hg gives

    |log Phi'(w)|<=max(|log m|,|log M|)+[1+(1+pi)e^Hg]K=:Llog.

The positive and negative Laurent coefficients are bounded by Llog e^-Hg n. Their sums on H1 are consequently bounded by Llog q/(1-q), q=e^-(Hg-H1). This bounds A,B and their reciprocals explicitly by exponentials of these sums. The remaining H1-H margin bounds their complete weighted coefficient sums and hence both multipliers in (6). For a positive analytic power series multiplier h, the sufficient constant sum |h_n|e^(Hn)(n+1)^p follows directly from weighted Young's inequality. For 1/W use its full positive/negative Laurent series with the cosine-folding factor; analytic margin gives an absolutely summable weighted majorant. These are finite geometry-dependent constants, not a favorable numerical value or a new geometry domain.

The full coth correction satisfies ||R_Q||=2Q^2/(1-Q^2) in the same diagonal norm, with zero mean. It remains Z_theta Hper R_Q in (1). Its high tail is exponentially smaller, but the first modes and their return to the weighted condition (4) still occur. Any inversion of T_Phi+Z_theta Hper R_Q must pay those returns; a small numerical norm has not been established here merely from Q<1.

## 4. Complete physical comparison and where this attempt stops

For ell!=0, write the actual full upper pencil using h_B=L x:

    B_ell=-E[(a0+ell aP)h_A]+b0 Lx+C_*eta
       +ell i k c p_B T_Phi x
       +ell i k c p_B Z_theta Hper R_Q x
       +ell c[s_n Lx-s_mu D_B(Lx)]
       +ell fP_mu D_A h_A.                              (7)

Every term in (7) is from the same actual source and complete inner solve. Multiplication by 1/(i k ell c p_B) makes T_Phi real on the physical wall, but it also multiplies EVERY other term. The reflected analytic norm pays both p_B and p_B^-1, with their actual exp(k sup|Im Z|) growth. This is not a unitary operation in the critical analytic norm. The finite quotient removed by original P0 must be transported, exactly as B005 explains.

Equation (4) adds a genuine weighted-mean compatibility row when (5) is used. It is an auxiliary geometric row, not permission to delete the physical flux constant or one of the low source rows. The other real component of (7) still contains the anchor normals, true scattered response, actual inner transfer and four real finite columns. The original dc/t0, actual barycenter/shear, both Laurent means/modulus and all finite/infinite returns remain. No two-eigenfunction or free complex loading is introduced.

B005 supplies a source-specific scattered transverse reduction and explicit OLD-domain upper constants, but not a value placing the complete remainder of (7) below the margin (6), nor a signed alternative solving the other real row and mean/core conditions. Even a favorable isolated outer-column bound would not do so. The plane-following row transformation preserves the full high determinant up to a known nonzero scalar; it cannot manufacture contour separation. In particular the exact shift at the sphere is not an actual full-plane inverse at the nonspherical anchor.

The actual geometric main part is now identified with its range, missing mean, width costs and all physical remainders. The available bounds remain unevaluated or too indirect for a complete signed source-relative correction at ell=1 or a demonstrably new segment. This is the mechanism boundary of this attempt, not a physical impossibility theorem. No new attained state or original-p endpoint follows.

## Prior and evidence scope

The cosine/Laurent identity is standard algebra; the analytic factorization above is proved directly and is ordinary scalar boundary-factorization machinery. Nearest project inputs are C095's complete meridian realization, C113's full coth/csch transport and B003/B005's ordered main-part/phase-frame accounting. It is not counted as M3 or as a novel full physical theorem. No external source was imported, no numerical computation or new role was used, and no reviewer/service verdict is attached.
