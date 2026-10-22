# Actual rank-one finite-type arc: source, response and full-resonance obstruction

N11, activation20261014T075449Z, worker stage11r2n. Execution backend PHAROS.
AUTHOR_UNVERIFIED. One whole conditional actual-source theorem, recovered from the frozen interrupted N10 object. ZERO fact_submit; no acceptance or general uniqueness claim. The proof includes the ell=2 leading minimum and the ell=3 lower bound. Sharp minima at general higher finite type are not asserted.

## 1. Unchanged physical and canonical setting

Fix k>0, d in S², p(X)=exp(ik d·X) with coefficient one. The original smooth connected-boundary obstacles D_-,D_+ have path-connected materials, connected complete own exteriors, and closure(D_-) compactly contained in D_+. Their actual sound-soft fields U_±=p+s_± have identical complete complex FF4 far fields, s_±(R omega)=exp(ikR)F_far(omega)/(4pi R)+O(R^-2). Set Omega=D_+ minus closure(D_-), L=Delta+k², U=U_-. Accepted facts ddd197d425ff2446, a47c11bc04d476f2 and ccec61f8b1a236b2 give the same smooth U on the closed shell, zero on both walls and equal to U_+ in its exterior. Write q=partial_nu- U, r=partial_nu+ U with material-to-own-fluid normals. The inner shell normal is -nu_-.

Put rho=|U|, J=Im(conjugate(U) grad U), a=|J|²/rho³ off Z={U=0}, a=0 on Z, and mu=rho a. Here mu is a function. Let E be the ENTIRE complex space {z in H_0¹(Omega):Lz=0}; its elements are smooth on the closed shell. For z in E write q_z=partial_nu- z and r_z=partial_nu+ z on the complete respective walls. Let H_a=L²(Omega,a dX), with inner product linear first, and use conormal duality linear in the conormal slot. Let P_a be conditional expectation onto its closed phase-function subspace T_a, where theta=arg U mod 2pi. Retain the unique accepted minimizer and original source

    e_a=argmin_(e in E)||(I-P_a)(p-e)||_a²,
    g=p-e_a, phi_a=P_a g, psi_a=g-phi_a, f_a=a psi_a,
    delta_a²=||psi_a||_a²>0, F_a(w)=integral a psi_a conjugate(w).

The phase representative is bounded; all representatives differing on circle null sets will give the same formulas. Let Q_a be projection onto (T_a+E)^perp, so psi_a=Q_a p. Let G_-(X,Y) be the complete outgoing inner-obstacle Dirichlet Green kernel with L_X G_-=-delta_Y. The ORIGINAL response is

    v_a(X)=integral_Omega G_-(X,Y) f_a(Y)dY,
    Lv_a=-f_a, Tr_-v_a=0, v_a outgoing.

It is continuous and locally H¹ in the full own fluid, with the accepted source-defined conormals. Write t_a=Tr_+v_a, A_a its FF4 far field, q_va its inner conormal, and r_va=Lambda_+^out t_a, where Lambda_+^out is the material-normal outgoing exterior Dirichlet-to-Neumann operator on the complete outer wall. No shell shift below replaces this response.

## 2. Additional actual finite-type entrance

Suppose a compact subarc of an embedded smooth common-zero arc lies strictly inside Omega and has rank d(Re U,Im U)=1 throughout a slightly larger arc C=gamma(I), parametrized by arclength s in an open interval I. Choose a smooth real phase alpha(s) so that

    e^(-i alpha(s)) grad U(gamma(s))=A(s)N_1(s), A(s)>0,

with N_1 a real unit normal. Let N_2 be a smooth unit normal perpendicular to N_1 and the tangent. The choice of N_2 fixes the orientation of y. Suppose that the imaginary part of e^(-i alpha(s))U, restricted to its ACTUAL real-zero sheet, has fixed finite order ell>=2 in the sheet direction N_2, with nonzero smooth leading coefficient b(s). This last condition is an EXTRA hypothesis, not a consequence of rank one alone.

There are smooth coordinates Xi(s,x,y), orthonormal to first order on the arc, in which EXACTLY

    e^(-i alpha(s))U(Xi(s,x,y))=A(s)x+i[B(s,y)+x c(s,x,y)],
    B(s,y)=b(s)y^ell, c(s,0,0)=0,
    Xi(s,x,y)=gamma(s)+xN_1(s)+yN_2(s)+O(x²+y²).

The sheet-coordinate normalization absorbs its nonzero higher-order unit. All smooth metric, Jacobian, longitudinal, mixed and higher terms remain in Xi and c. The only zeros in a sufficiently small such chart are x=y=0. All local assertions are uniform on compact subintervals of I.

## 3. Quantitative source and actual potential

For sigma=+1 or -1 put

    H_sigma(alpha)=integral_0^pi phi_a(alpha+sigma theta)sin(theta)dtheta,
    sigma_+=sign(b), sigma_-=sign(b)(-1)^ell,
    w_±(s)=A(s)[2g(gamma(s))-H_(sigma_±)(alpha(s))].

The H_sigma belong to W^(2,infinity) on the circle, hence C^(1,1). In general no smoothness is asserted. Let T(s)=gamma'(s). For a fixed s0, the frozen tangent measure in physical coordinates centered at gamma(s0) is

    m_s0=[w_+(s0)1_(y>0)+w_-(s0)1_(y<0)] delta_(x=0) dt dx dy,
    physical vector=tT(s0)+xN_1(s0)+yN_2(s0).

For every C¹ test K supported in a sufficiently small ball of radius R about gamma(s0),

    |integral K f_a dX - integral K dm_s0|
       <= C R³ (||K||_infinity+R||grad K||_infinity).       (3.1)

In the second integral the frozen plane is placed at gamma(s0). Thus the rescaled three-dimensional source R f_a(gamma(s0)+R·) converges to m_s0, and the analogous two-dimensional normal-source limit holds at fixed s. Equation (3.1), not weak convergence alone, pays the potential remainder. A useful actual bound in the chart is

    a(Xi(s,x,y)) <= C[ B²/(x²+B²)^(3/2)+1 ].             (3.2)

Define

    c_y(s)=-(w_+(s)-w_-(s))/(2pi).

In the original orthonormal Fermi normal coordinates X(s,h)=gamma(s)+h_1N_1(s)+h_2N_2(s), with r_h=|h|,

    v_a(X(s,h))-v_C(s)=c_y(s)h_2 log r_h+O(r_h),
    v_C(s)=v_a(gamma(s)).                               (3.3)

For even ell, c_y=0. For odd ell,

    c_y(s)=A(s)sign(b(s))/(2pi)
            integral_0^(2pi) phi_a(alpha(s)+theta)sin(theta)dtheta. (3.4)

All constants and signs use the declared orientation. Reversing N_2 changes the scalar coefficient and coordinate consistently.

The actual trace v_C is C¹, and on compact subintervals

    |v_C'(s+h)-v_C'(s)| <= C|h|(1+|log|h||).              (3.5)

In particular it is C^(1,beta) for every beta<1. This is the strongest curve regularity ESTABLISHED HERE, not a claim of optimality. No general H¹ curve-trace theorem or C-infinity conclusion is used.

The response is C¹ off the curve and

    |grad v_a(X)| <= C(1+|log dist(X,C)|).                (3.6)

In every fixed normal cone |h_1|>=tau|h|, tau>0,

    grad v_a(X(s,h))=N_2(s)c_y(s)log|h|+O_tau(1).        (3.7)

A uniform O(1) gradient remainder INSIDE the anisotropic sheet layer is not proved. Nor is bounded gradient for even ell proved. Differentiating the O(r_h) in (3.3) would not prove either assertion. Fixed smooth E additions leave (3.3)'s coefficient unchanged.

## 4. Actual regulator scale and the whole E

Choose a nonzero smooth compact arc cutoff eta>=0 and a nonnegative smooth compact normal cutoff zeta, equal to one near the arc, with chi(Xi)=eta(s)zeta(x,y), 0<=chi<=1. Extend chi by zero outside this chart. Let

    rho_epsilon=sqrt(rho²+epsilon²),
    V_epsilon=(Delta rho_epsilon+k²rho_epsilon)/rho_epsilon,
    E_epsilon^chi(w)=integral chi rho_epsilon²|grad(w/rho_epsilon)|²,
    P_epsilon^chi(w)=integral chi V_epsilon|w|²,
    I_ell=integral_0^infinity (1+t^(2ell))^(-1/2)dt,
    K_ell(s)=pi A(s)|b(s)|^(-1/ell) I_ell,
    dnu_ell=eta(s)K_ell(s)ds.

Define H_C={z|_C:z in E} as a finite-dimensional subspace of L²(nu_ell), and d_C²=dist²_(L²(nu_ell))(v_C,H_C). Let Pi_(H_C) be its orthogonal projection.

For every FIXED bounded continuous H¹ function w on a neighborhood of this compact tube,

    epsilon^(1-1/ell) P_epsilon^chi(w)
       -> integral |w(gamma(s))|² dnu_ell(s),
    epsilon^(1-1/ell) E_epsilon^chi(w)
       -> integral |w(gamma(s))|² dnu_ell(s).            (4.1)

This includes v_a+z for every fixed z in the entire E. The scale is a power, not the rank-two logarithm. No O(1) remainder or sharp minimum over varying z is inferred from (4.1).

For each epsilon>0 the minimum

    M_epsilon=min_(z in E) E_epsilon^chi(v_a+z)

exists uniquely. The following full-space boundedness criterion does hold:

    limsup_(epsilon->0) M_epsilon<infinity
      iff there exists one FIXED z in E with
          integral chi rho²|grad((v_a+z)/rho)|²<infinity. (4.2)

A bounded subsequence of M_epsilon is already sufficient for the right side. Therefore, if the right side fails, M_epsilon tends to infinity. No resonance coefficient is discarded and no bounded-coefficient assumption is made.

Any finite-energy fixed adjustment in (4.2) necessarily has v_C+z|_C=0 wherever eta>0. In addition, if ell is odd (therefore ell>=3), it necessarily has

    c_y(s)=0 wherever eta(s)>0.                         (4.3)

If c_y is nonzero at any point of this active interval, M_epsilon tends to infinity for the ENTIRE E. For ell=2, cancellation of the curve value is also sufficient for (4.2). For ell>=3, no sufficiency from curve cancellation and (4.3) is claimed: further sheet jets can matter.

For ell=2 the sharp LEADING minimum is

    epsilon^(1/2) M_epsilon -> d_C².                    (4.4)

This follows from a full matrix argument with a bounded positive invisible block and O(1+log(1/epsilon)) mixed blocks, including the actual response load. No O(1) error after the leading term is asserted. Its minimizing E vectors are O(1+log(1/epsilon)) in any fixed norm on E, and are bounded when d_C=0. This is an upper growth bound, not an assertion that growth occurs.

For ell=3 a quantitative lower bound holds without any curve-matching hypothesis. With L_epsilon=log(1/epsilon),

    liminf_(epsilon->0) M_epsilon/L_epsilon^3
       >= (pi/324) integral_I eta(s) A(s)/|b(s)| |c_y(s)|² ds. (4.5)

Every epsilon-dependent mode in E is retained. On any sequence with M_epsilon=O(L_epsilon^3), its minimizing E vectors have norm O(L_epsilon^(3/2)); no bounded-coefficient hypothesis is imposed. If additionally d_C=0, then M_epsilon=O(L_epsilon^3). The lower constant pi/324 is not asserted to be the exact minimum coefficient: the permitted E may not realize the freely optimized linear sheet jet used for the bound.

For ell>=3 the sharp asymptotic of M_epsilon remains OPEN, except for the lower estimate and conditional upper order just stated at ell=3. Trace-invisible modes need not have bounded energy. If a smooth comparison has leading sheet value y^j h(s), its basic cost involves integral |y|^(2j-ell)dy. This prevents importing accepted84ae's bounded positive invisible block for those orders. In particular (4.1) cannot simply be minimized to obtain a curve-distance coefficient. The general multiscale resonance matrix is not evaluated here.

## 5. Original canonical coefficient, both sources and radiation

The following global identities are reconstructed without a rank-two local assumption. Set

    kappa=(2pi)^(-1)integral_Omega mu>0,
    u(theta)=(cos theta,sin theta), b_phi=integral phi_a(theta)u(theta)dtheta.

Then theta_*(mu dX)=kappa dtheta and theta_*(a dX)=lambda(theta)dtheta with lambda>=kappa/||rho||_infinity. If m_g and n_g denote the full phase-fiber densities of a g dX and mu g dX, respectively, then phi_a=m_g/lambda and

    b_phi=kappa^(-1)integral_Omega mu(p-e_a)u(theta)dX.   (5.1)

For a real basis e_1,...,e_m spanning all of E over C, let h_j=(I-P_a)e_j, C_ij=(h_j,h_i)_a and beta_i=(p,h_i)_a. Then C>0 and

    e_a=sum_j(C^(-1)beta)_j e_j.                        (5.2)

For l=1,2 and B_l=Phi_k*(mu u_l(theta)), Phi_k(X)=exp(ik|X|)/(4pi|X|),

    kappa b_phi,l=integral_Gamma+ r B_l-integral_Omega mu e_a u_l
                =integral_Gamma- q B_l+integral_Omega mu(U-e_a)u_l. (5.3)

All layer pairings in (5.3) are bilinear. Their difference is the accepted original shell identity, not a new sign equation. For odd ell, (4.3) is exactly

    (-sin alpha(s),cos alpha(s))·integral mu(p-e_a)u(theta)=0. (5.4)

If two active alpha values differ modulo pi, this necessary condition forces the whole vector in (5.1) to vanish. Neither (4.2) nor this vanishing is asserted for the canonical response.

There is also a fully source-defined curve-value consumer at the new weight. Let h_*=v_C-Pi_(H_C)v_C, so d_C²=||h_*||². For h in L²(nu_ell), put

    k_h(Y)=integral_C conjugate(G_-(gamma(s),Y))h(s)dnu_ell(s),
    zeta_h=Q_a k_h, Y_h^in=Phi_k*(a conjugate(zeta_h)).

Then k_h belongs to H_a, and

    (v_C,h)=F_a(k_h)=(p,Q_a k_h)_a
           =integral_Gamma- q Y_h^in=integral_Gamma+ r Y_h^in. (5.5)

In particular (5.5) at the ACTUAL h_* gives d_C², with 0<=d_C²<=C delta_a². It is the curve-value distance and the leading minimum coefficient in (4.4) for ell=2; no such minimum-coefficient assertion is made for ell>=3. The trace regularity proved above suffices: h_* is bounded and C¹ on the active arc.

For bounded h, including h_*, define the complete outgoing line response Z_h^out(X)=integral_C G_-(X,gamma(s))h(s)dnu_ell(s), and let t_h,q_h,A_h be its outer trace, inner conormal and FF4 far field. It has a logarithmic line singularity and belongs to H_a; no H¹ membership across the line is asserted. With kappa_ff=k/(16pi²),

    F_a(Z_h^out)-(v_C,h)
       =-2i kappa_ff integral_S² A_a conjugate(A_h),       (5.6)
    integral_Gamma+ t_h conjugate(r_z)
       =integral_C h conjugate(z|_C)dnu_ell  (every z in E),
    <q_h,p|Gamma->=integral_C h conjugate(p|_C)dnu_ell-A_h(d).

Writing Y_h^out=Phi_k*(a conjugate(Q_a Z_h^out)), the left side of (5.6) also equals BOTH complete layer pairings integral_Gamma± (q or r)(Y_h^out-Y_h^in). The original response continues to satisfy

    integral_Gamma+ t_a conjugate(r_z)=0 (every z in E),
    r_va=Lambda_+^out t_a,
    <q_va,p|Gamma->=delta_a²-A_a(d).                    (5.7)

To display the retained global term, let R be the regular interior zero hypersurface locus of the same U, possibly empty, and a_R=partial_nR U for either unit normal on each such sheet. The accepted ddd197 whole-shell formula is

    lim_(epsilon->0) epsilon min_(z in E)
          integral_Omega rho_epsilon²|grad((v_a+z)/rho_epsilon)|²
      = (pi/4)[ integral_Gamma- |q||Tr_-v_a|²
                + integral_Gamma+ |r||t_a|²
                + min_(z in E) integral_R 2|a_R||Tr_R(v_a+z)|² dH² ]. (5.8)

The first displayed wall term is zero because the ORIGINAL response has zero inner value; its conormal in (5.7) remains present. There is no extra amplitude measure on the singular nodal remainder or wall-critical sets, by a47. The full signed shell inverse, every E component, both conormals and the outgoing trace relation are retained in the proof.

Formula (5.8) does not imply bounded local energy or an upper bound contradicting (4.5). The new conditional implication (4.3) is a change from rank two, where a nonzero first moment is compatible with finite adjusted local energy. The rank-one conclusion supplies no physical upper bound on M_epsilon, no value or sign of the prescribed moment/correlation, no outer nonradiation and no opposite inner return. Arc existence and general N/X/CB/SC remain OPEN.
