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
# N11 whole carrying proof — AUTHOR_UNVERIFIED

This is one continuing derivation for STATEMENT.md, with the interrupted N10 inputs preserved byte for byte in frozen_round10. All new arguments are internal to this unverified object. No new claim is cited as an accepted fact. The only accepted physical/source premises are ddd197d425ff2446, a47c11bc04d476f2 and ccec61f8b1a236b2. Accepted84ae5203b092dee7 supplies comparison and technique, but its rank-two local conclusion is NOT applied to rank one. The global phase calculation is reconstructed below rather than weakening that fact's hypotheses. MAIN27/30/31/32 are exposed author advice only. Sections 8A and 8B complete the ell=2 proof and reconstruct the MAIN32 cubic bound within this SAME whole source argument.

## 1. Actual coordinate entrance and the retained metric

Along an interval, the nonzero rank-one image line of dU has a smooth unit complex lift exp(i alpha). Dividing grad U by this lift gives a nonzero real normal vector, because the tangential derivative of the zero field is zero. Its length is A>0 and its unit direction is N_1. Choose N_2 to complete a smooth orthonormal normal frame. Compact subarcs have uniform lower bounds for A and, under the additional finite-type hypothesis, |b|.

Start from the physical Fermi chart gamma(s)+xi N_1(s)+y N_2(s). The derivative in xi of Re(exp(-i alpha(s))U) at xi=y=0 equals A(s). The inverse-function theorem applied to (s,xi,y)->(s,Re(exp(-i alpha)U)/A(s),y) therefore replaces xi by an EXACT real coordinate x, with identity normal differential at the arc. The resulting coordinate map is smooth and has expansion Xi=gamma+xN_1+yN_2+O(x²+y²). It changes neither the actual field nor its PDE.

On x=0 let the imaginary field be B_old(s,y). The extra entrance says B_old=b(s)y^ell u(s,y), u(s,0)=1, with u smooth and positive in a smaller tube. Replace y by y u(s,y)^(1/ell). Its derivative at zero is one and it is a smooth invertible change on a uniform smaller chart. After this replacement B=b(s)y^ell EXACTLY. The smooth division identity

    Im(exp(-i alpha)U)-B = x integral_0^1 partial_x Im(exp(-i alpha)U)(s,tx,y)dt

defines c. Rank one gives c(s,0,0)=0. Thus c=O(r), r=sqrt(x²+y²), with all ordinary smooth derivative bounds on the compact tube. These bounds, not a polynomial model for U, are used below.

Write j(s,x,y)=|det dXi| and g^{ij} for the inverse Euclidean metric in coordinates (s,x,y). Uniformly,

    j=1+O(r), g^{ij}=delta_ij+O(r),
    rho²=A²x²+(B+xc)² comparable to x²+B².             (1.1)

The first-order identity includes the longitudinal arclength coordinate. Coordinate derivatives of A and alpha are in the s direction; their physical gradients are obtained using this same metric. The zero set in the chart is exactly x=y=0. There has been no claim that every rank-one arc has the finite order or a nonzero unit needed here.

The inverse-function input is [Std1] in the source appendix below; its hypotheses hold because the actual coordinate map has invertible derivative on the arc. Taylor estimates and coordinate integrals use [Std2]. All divisions here are by A, a positive unit, or x in the displayed integral identity; there is no division by the actual field at its zeros.

## 2. Global circle measure and the full canonical first moment

The accepted amplitude input a47c11bc04d476f2 gives a in L¹, its complete nodal/two-wall measure, and integral a>0. Since rho>0 wherever a has positive mass, integral mu>0. Direct complex algebra off Z gives

    div J=0, J·grad theta=mu, 0<=mu<=|grad U|²,
    |J|<=rho|grad U|.                                  (2.1)

Take any smooth periodic H and a smooth cutoff chi_epsilon(rho) which is zero for rho<=epsilon and one for rho>=2epsilon. Its product with H(theta) is supported away from every zero and both walls. Testing div J=0 yields

    integral chi_epsilon H'(theta)mu
       =-integral chi_epsilon'(rho)H(theta)J·grad rho.

The absolute value of the right integrand is at most C_H |grad U|² on 0<rho<2epsilon. Dominated convergence sends it to zero. It follows that the finite pushforward theta_*(mu dX) annihilates every derivative of a smooth periodic function. Every smooth zero-mean function is such a derivative. Uniform periodic approximation extends the identity to continuous tests, so this measure is kappa dtheta, where 2pi kappa=integral mu>0.

If a phase-null set has zero mu mass, its preimage has mu=0 almost everywhere. Because rho>0 off Z and a=0 on Z, it also has zero a mass. Conversely mu<=||rho||_infinity a. Thus the a pushforward has density lambda with lambda>=kappa/||rho||_infinity. Its null sets and Lebesgue circle null sets agree. This proves the representative assertion before any rough-phase coordinate substitution.

For clarity, on every phase-submersion chart, use theta and two sheet coordinates as a smooth coordinate system. The scalar triple product of its three coordinate tangent vectors gives dX=dH² dtheta/|grad theta|. Since a=rho|grad theta|² and mu=rho²|grad theta|², the change-of-variables formula [Std2] gives the full densities

    lambda(theta)=sum_charts integral_fiber rho |grad theta| dH²,
    m_g(theta)=sum_charts integral_fiber rho |grad theta| g dH²,
    n_g(theta)=sum_charts integral_fiber rho²|grad theta| g dH².

A nonnegative partition on a countable chart cover retains every component. The omitted critical points have a=mu=0. Absolute integrability follows from bounded g and finite a,mu. Conditional expectation gives phi_a=m_g/lambda. The density of theta_*(mu psi_a dX) is n_g-kappa phi_a.

Both U and conjugate(U) belong to the entire E. The accepted normal equations F_a(E)=0 therefore give

    integral(n_g-kappa phi_a) exp(i theta)dtheta=0,
    integral(n_g-kappa phi_a) exp(-i theta)dtheta=0.

Taking their sum and difference proves (5.1). The full Gram formula (5.2) follows from minimizing on all of E: ddd197 proves E intersection T_a={0}; hence the Gram of (I-P_a)e_j is positive definite, and its normal equations are C times the coefficient vector = beta. No two-mode replacement of e_a occurs.

This proof uses no local rank-two hypothesis. It uses the accepted original canonical problem, and the strict amplitude phase term, in their actual scope.

## 3. A transverse bound for the actual source

Set V=B+xc, so exp(-i alpha)U=A x+iV. The physical current is exactly

    J=-A B grad x + A x grad B + A x² grad c
          -x(B+xc)grad A + rho² grad alpha.             (3.1)

For example grad(Ax)=A grad x+x grad A, and the two Axc grad x terms cancel. Thus the mixed x c terms, longitudinal phase and varying amplitude are all present. With B_y=ell b y^(ell-1), B_s=b' y^ell and (1.1),

    |J|² <= C[B²+x²|y|^(2ell-2)+x^4+rho^4].

After division by rho³, the second term is bounded by
C |y|^(2ell-2)/sqrt(x²+B²)<=C |y|^(ell-2), and the third by C|x|. This proves (3.2), including ell=2. Consequently, for every sufficiently small R and |y|<=R,

    integral_(-R)^R a j dx <= C,
    integral_(-R)^R |x| a j dx <= C(|B|+R²)<=C R².     (3.2)

These follow by integrating K_B(x)=B²/(x²+B²)^(3/2): its full mass is two and its absolute first moment is at most 2|B|. The bounded remainder contributes O(R) and O(R²), respectively. Every bound also holds for |f_a| with a fixed factor ||psi_a||_infinity. The exceptional slice y=0 can be omitted in integrations; the actual value a there causes no mass.

The accepted all-center estimate integral_(B_R)|f_a|<=C R² is retained from ddd197. The local estimate here explains its anisotropic concentration rather than replacing that result by a pointwise 1/r bound, which would be false in the layer.

## 4. Exact phase change, both signs of y and quantitative collapse

Fix s,y with 0<|y|<=R. Put sigma=sign B. Choose a fixed small h_0>0 so that

    h=h_0 sqrt(|B|)<=R,
    |x² c_x|<=|B|/2 for |x|<=h.                        (4.1)

Uniform bounds on b and c_x allow the same h_0 throughout the compact arc. Let beta be a continuous argument of A x+i(B+xc) on this x interval. Direct differentiation gives

    beta_x=A(x² c_x-B)/rho²,
    beta_y=A(x B_y+x² c_y)/rho².                       (4.2)

The first derivative never vanishes and has sign -sigma. The variable theta=sigma beta, with the appropriate 2pi lift, runs monotonically from pi+O(R) to O(R) as x goes from -h to h. At an endpoint, the ratio of the imaginary part to the real part is B/(A x)+c/A=O(sqrt(|B|)+R)=O(R), which proves these endpoint estimates.

We now estimate the transformed ACTUAL weight, without differentiating phi_a. Using the full metric,

    a j / |beta_x| = rho j |grad(alpha+beta)|²/|beta_x|.

Its principal x contribution is

    rho |beta_x|=A |B-x²c_x|/rho
               =A sigma sin beta+O(|x|+|c|)
               =A sin theta+O(R).                    (4.3)

The inverse-metric and Jacobian correction to this principal contribution is O(R), because rho|beta_x| is bounded. For the squared y contribution,

    rho beta_y²/|beta_x|
      <=C[ |x| |y|^(ell-2) + |x|³/|B| ]<=C R.         (4.4)

The first inequality uses rho>=c|x|, and (4.1) proves the last. Mixed metric contributions obey the same bound: rho|beta_y|<=C(|B_y|+|x|)<=CR, while rho|partial_s(alpha+beta)|<=CR. For the squared s contribution, its numerator is bounded by C rho^4 plus terms bounded by C(x²+|xB|)². Dividing by rho |B-x²c_x| bounds it by C[rho³/|B|+|x|³/|B|], which is O(R) on (4.1). Thus

    a j / |beta_x|=A sin theta+O(R)                    (4.5)

uniformly on the monotone interval, with an ordinary bounded error. This computation includes all longitudinal and mixed derivatives in (3.1).

The contribution outside |x|<=h, but inside |x|<=R, is at most

    C integral_(|x|>h) K_B dx + C R
       <= C B²/h²+C R <= C R.                         (4.6)

Since g(Xi(s,x,y))=g(gamma(s))+O(R), (4.5), the endpoint bounds and bounded phi_a imply

    integral_(-R)^R f_a(Xi(s,x,y))j dx=w_sigma(s)+O(R). (4.7)

All integrations of phi_a in this step are in the EXACT phase theta, including the small endpoint intervals; its Lebesgue null-set changes have zero contribution. No continuity modulus for phi_a has been assumed.

For a C¹ function K of the physical source point, first replace K(Xi(s,x,y)) by K(Xi(s,0,y)). Equation (3.2) bounds that error by C R²||grad K||_infinity. Equation (4.7) then gives the per-slice error

    C R (||K||_infinity+R||grad K||_infinity).           (4.8)

The extension to a supported test instead of a full interval follows by subtracting its value at x=0; (3.2) applies to the difference. Use an x interval of length comparable to R containing the support. All constants merely change by fixed factors.

It remains to freeze s and the physical geometry. For k_sigma(theta)=sin(theta)1_(0,pi)(theta), periodically extended with the appropriate orientation, its distributional second derivative is -k_sigma plus the two endpoint point masses. Consequently

    H_sigma''+H_sigma=phi_a(alpha)+phi_a(alpha+pi)

in distributions, and the right side is bounded. Its first derivative is the convolution with an L¹ derivative kernel. Therefore H_sigma is C^(1,1), with norm controlled by ||phi_a||_infinity. In particular w_±(s)-w_±(s0)=O(|s-s0|).

On |s-s0|,|x|,|y|<=C R, Taylor's formula gives

    Xi(s,x,y)=gamma(s0)+(s-s0)T(s0)+xN_1(s0)+yN_2(s0)+O(R²).

After integrating (4.8) over an (s,y) rectangle of area O(R²), freezing w and the chart adds at most C R³||K||+C R^4||grad K||. This proves (3.1) in the statement. Compactly supported tests eliminate artificial box-edge terms. Both signs of y are retained; changing y orientation exchanges the two half-rays exactly as stated.

## 5. The full three-dimensional potential value

The outgoing correction to the free potential is smooth near the compact interior arc by the accepted complete own-fluid Green construction. Remote source points are separated from the target. The difference Phi_k-N_0, N_0(X)=1/(4pi|X|), has bounded first derivative near zero. Each of these contributions has an O(r_h) value increment. We may therefore analyze the local Newton potential, retaining the smooth terms in the remainder.

Fix s0 and h=N_1 h_1+N_2 h_2, r_h=|h|. Split a local source ball into |X-gamma(s0)|<=C_0 r_h and dyadic annuli outside it. The actual all-center mass bound, and the same bound for the frozen plane measure, imply

    integral_(|X-Y|<b) |X-Y|^-1 d|f_a|(Y)<=C b.

The near increment for both actual and tangent source is thus O(r_h), including the displaced singularity. This is a potential estimate, not a bound on its derivative.

On an annulus of radius R>=C_0 r_h, apply (3.1) to a smooth annular cutoff times N_0(h-Y)-N_0(-Y). The test and its derivative are bounded by C r_h/R² and C r_h/R³. Its error is C r_h R. Summing the decreasing annuli is O(r_h). Taylor-expanding the remaining tangent-source increment to first order costs C r_h²/R³ times its O(R²) mass per annulus. The sum is O(r_h). Hence the only logarithmic term is

    h·integral_(C_0 r_h<|Y|<delta) Y/(4pi|Y|³) dm_s0(Y).

The t component vanishes by reflection. On the plane x=0, write t=R cos beta, y=R sin beta. The y angular integral is 2(w_+-w_-). The displayed expression therefore equals

    h_2 (w_+-w_-)/(2pi) log(delta/(C_0 r_h)).

This proves (3.3) with c_y=-(w_+-w_-)/(2pi). The sine integral over the entire circle is H_+-H_-, so the two parity formulas follow with exactly the sign of b in (3.4). This argument is in three dimensions and includes the full finite source remainder through (3.1).

The straight Fermi target and the normalized Xi target differ by O(r_h²). The accepted global modulus gives an O(r_h²(1+|log r_h|)) change, which is O(r_h). Thus either legitimate coordinate description gives the same coefficient and remainder.

## 6. Curve differentiation and the precise gradient boundary

Let N_epsilon be N_0 convolved with a nonnegative smooth radial unit-mass bump of radius epsilon. Ordinary differentiation and scaling give

    |D^j N_epsilon(Y)|<=C_j(|Y|+epsilon)^(-1-j),
    |D^j(N_epsilon-N_0)(Y)|<=C_j epsilon²|Y|^(-3-j)
       for |Y|>=2epsilon.                             (6.1)

The second estimate follows by Taylor's formula and the zero first moment of a radial bump. Let v_epsilon be the local source potential with this smoothed Newton kernel, plus the already smooth or twice-controlled remainder. Its curve restrictions converge uniformly to v_C, by the all-center O(R²) source bound.

At gamma(s0), the tangent derivative T(s0)·grad N_epsilon integrated against the frozen plane measure, with a fixed cutoff even in t, is zero for EVERY epsilon. For the actual-minus-tangent measure, apply (3.1) on each dyadic annulus. A tangent first-derivative kernel at radius R gives an error O(R), since its norm is O(R^-2) and its derivative O(R^-3). These errors are summable down to zero. For the difference of regularized derivatives, (6.1) gives errors O(epsilon²/R) on R>=2epsilon and O(R) on R<=2epsilon. Their sums are O(epsilon). The small regularized core obeys the same conclusion directly from (3.1) with a test of norm O(epsilon^-2) and derivative O(epsilon^-3). Separated cutoff terms are smooth. Thus

    ||(v_epsilon composed with gamma)' - D_C||_infinity<=C epsilon

on compact subarcs, for a continuous uniform limit D_C. Uniform convergence of the functions and their derivatives proves v_C is C¹ and v_C'=D_C. This is not a formal restriction of the ambient H¹ gradient.

For its modulus, differentiate the regularized curve potential twice. The principal term is T^T D²N_epsilon T. Against the frozen plane source it is bounded uniformly: integrate twice in t onto the fixed t cutoff, whose derivatives are separated from t=0. The actual-minus-tangent estimate (3.1) gives O(1) per annulus for this second-derivative kernel; summation gives O(1+|log epsilon|). The other curve term is gamma''·grad N_epsilon, bounded by the same logarithm using the O(R²) mass bound. Therefore

    ||(v_epsilon composed with gamma)''||_infinity
          <=C(1+|log epsilon|).

The Phi_k-N_0 remainder has locally bounded first derivatives and second derivatives bounded by C/|Y|; the latter are absolutely integrable against the source by the same mass bound. It obeys the asserted, weaker estimate too. Choosing epsilon=|h| and using the O(epsilon) first-derivative approximation proves (3.5). No derivative of phi_a enters this proof.

Away from C, (3.2) makes f_a locally bounded. The inverse-square kernel is locally integrable against a bounded density; splitting a small ball from its complement proves continuity of the gradient integral there. The accepted distributional derivative is this integral, so v_a is C¹ on the punctured tube.

At a point a distance r_h from C, all source points in a ball of radius c r_h have a<=C r_h^-ell. Indeed if |y| is comparable to r_h, then |B| is comparable to r_h^ell; otherwise |x| is comparable to r_h and K_B is bounded by C r_h^(2ell-3). Integrate the derivative kernel first on a ball of radius c r_h^ell: its contribution is O(1). On dyadic shells from this radius to a fixed delta, the all-center mass bound gives O(1) per shell. This proves (3.6).

If |h_1|>=tau|h|, the target is separated from the real-zero sheet at scale r_h, since the sheet's physical displacement from its tangent plane is O(r_h²). Near that target (3.2) is uniformly bounded; the rest of the source ball of radius C r_h is separated by c_tau r_h and has mass O(r_h²). Its gradient contribution is O_tau(1). On the far annuli (3.1) applies to the gradient kernel, giving summable O(R) errors. The tangent-source integral is the derivative coefficient already calculated in section 5. This proves (3.7).

Inside |x| on the order of |y|^ell, this near-gradient argument fails: the source height is on the order of |y|^-ell, not 1/r_h. An absolute derivative-kernel bound over the scales between |y|^ell and |y| can grow logarithmically. Tangential cancellation might improve it, but is not proved here. Thus (3.3) is not differentiated to claim a uniform bounded remainder, and an even-ell bounded-gradient conclusion remains unestablished.

## 7. Actual regulator measure and its power coefficient

We compute the regulator from the actual field before taking a limit. Direct differentiation, using LU=0, gives the nonnegative identity

    V_epsilon=(|J|²+epsilon²|grad U|²)/(rho²+epsilon²)²
                         +k²epsilon²/(rho²+epsilon²).  (7.1)

It is identical to the complete formula in ddd197, including the filled-core and k² terms. It is useful here because its numerator has no division by rho.

Put D²=B²+epsilon² and Q_0=A²x²+B². The principal expression is

    V_epsilon^0=A²(B²+epsilon²)/(A²x²+B²+epsilon²)².

It is derived from the normal component -AB grad x of J and the leading derivative of U, not from replacing U by a solution of a model PDE. By (1.1), rho²+epsilon² and Q_0+epsilon² are uniformly comparable and their relative difference is O(r). The smooth metric has the same relative error in the leading component.

Here are estimates which pay every omitted term. From (3.1), all nonprincipal current components have squares bounded by

    C[r² B²+x²|y|^(2ell-2)+x^4+rho^4],

where a term bounded by C r²B² absorbs the variation of grad x and A. The nonprincipal contribution to epsilon grad U has square bounded by C epsilon² r². The last assertion follows from grad U=exp(i alpha)A N_1+O(r). The terms rho^4/(rho²+epsilon²)² are uniformly bounded. For the y derivative, use

    integral_R x²/(x²+D²)² dx=pi/(2D),
    |y|^(2ell-2)/sqrt(b²y^(2ell)+epsilon²)
                                  <=C |y|^(ell-2).     (7.2)

Its integral in y is uniformly bounded because ell>=2. The x^4 term divided by (x²+D²)² is bounded on the fixed tube. The k² term is uniformly integrable, for example its x integral is at most C epsilon²/D<=C epsilon. Thus, apart from terms carrying r² V_epsilon^0, every squared error has uniformly bounded integral. Cross terms are controlled by Cauchy--Schwarz against the principal integral. Denominator/Jacobian errors carry O(r)V_epsilon^0.

The exact principal x integral is

    integral_R V_epsilon^0 dx=pi A/(2sqrt(B²+epsilon²)). (7.3)

Truncating to a fixed x interval changes its total y integral by a bounded amount. With y=(epsilon/|b|)^(1/ell)Y, the total principal mass in a transverse section is

    epsilon^(1/ell-1) pi A |b|^(-1/ell) I_ell+o(epsilon^(1/ell-1)).

The integral I_ell is finite because its integrand is O(Y^-ell) at infinity. The normalized principal measures concentrate at x=y=0: outside any fixed y neighborhood, (7.3) has bounded integral; outside any fixed x neighborhood the same follows directly. Hence their integrals against r or r² tend to zero after normalization. Their masses are uniformly bounded after multiplication by epsilon^(1-1/ell).

Now apply the error estimates preceding (7.3). The squared-error integral divided by the principal scale tends to zero; Cauchy--Schwarz shows the normalized cross terms also tend to zero. The O(r) denominator and volume errors vanish by concentration. This proves, against continuous compactly supported tests in the actual tube,

    epsilon^(1-1/ell) V_epsilon dX
         weakly tends to K_ell(s)ds delta_(x=y=0).     (7.4)

The same argument gives its uniform total-mass bound. No differentiated weak limit is being taken.

For a fixed bounded continuous H¹ w, (7.4) tested against chi|w|² proves the P limit. For fixed epsilon, expansion of the square and weak integration by parts gives

    E_epsilon^chi(w)-P_epsilon^chi(w)
       =integral chi(|grad w|²-k²|w|²)
           +integral |w|² grad chi·grad log rho_epsilon. (7.5)

This is valid first for smooth w, then by local H¹ approximation since epsilon is fixed and its multipliers are smooth. The cutoff has compact support in the actual shell, so no wall term is discarded. Moreover

    |grad log rho_epsilon|<=C/sqrt(x²+B²+epsilon²),
    integral_tube |grad log rho_epsilon|<=C.           (7.6)

To see the second inequality, first integrate x, obtaining C(1+|log(|y|^ell+epsilon)|), then integrate y on a fixed bounded interval; |log|y|| is integrable. The first term of (7.5) is fixed and finite, and the second is uniformly bounded by (7.6) and ||w||_infinity². Since epsilon^(1-1/ell) tends to zero, (7.5) proves the E limit in (4.1).

This argument proves a fixed-vector leading limit only. It has not produced an O(1) remainder: for larger ell, Taylor corrections may themselves have divergent lower powers. It also has not justified taking an infimum over epsilon-dependent resonance coefficients.

## 8. Entire-E boundedness, without a false invisible-block reduction

Fix a small open ball W in the active tube, separated from C, with chi>=c_W>0 and a>0 on W. Such a ball exists: on x=0, y nonzero sufficiently small, (3.1)'s -AB grad x term dominates its longitudinal O(B²) correction, so a>0, and continuity preserves positivity on a nearby ball.

The shell is connected. Indeed a point of Omega can be joined to infinity inside the connected own fluid G_-; the initial part of that path reaches the connected inner collar of the complete Gamma_+ without leaving Omega. This collar is disjoint from closure(D_-). Thus any two points of Omega can be joined through that collar. The finite-dimensional form

    B_W(z)=integral_W rho²|grad(z/rho)|², z in E,

is positive definite. If it vanishes, the smooth function z/rho is constant on W, hence z=C rho there. Since Lz=0 and Lrho=a>0 on W, C=0. Accepted interior continuation in the connected shell gives z=0. Consequently B_W(z)>=c||z||_E² for any fixed norm on E. Smooth convergence of rho_epsilon to rho on W makes the regularized forms uniformly positive definite there for sufficiently small epsilon.

For each fixed epsilon, the full form E_epsilon^chi is also positive definite on E. A zero vector of that form would satisfy z=C rho_epsilon on an active open set. The exact expression (7.1) gives Lrho_epsilon=rho_epsilon V_epsilon>0 there, since k>0 and epsilon>0. Thus C=0 and then z=0. A finite-dimensional positive-definite quadratic therefore has a unique minimizing vector for v_a+E.

Suppose M_(epsilon_n) is bounded along a sequence epsilon_n->0, and write its minimizers z_n. On W the triangle inequality for the quotient gradients gives

    E_(epsilon_n)^W(z_n)
       <=2c_W^-1 M_(epsilon_n)+2 E_(epsilon_n)^W(v_a)<=C.

The final term is bounded because v_a is H¹ and rho is bounded away from zero on W. Uniform positive definiteness implies ||z_n||_E<=C. Pass to a subsequence converging in every smooth norm on the compact tube to one z in E. Off C all integrands converge pointwise; Fatou gives

    integral chi rho²|grad((v_a+z)/rho)|²<infinity.

This is an argument for the ENTIRE E; it uses no trace-block decomposition and no a priori control of minimizing coefficients.

Conversely, suppose w=v_a+z has finite unregularized local quotient energy for one fixed z. Because grad w is L², the relation

    rho grad(w/rho)=grad w-w grad log rho

shows that w grad log rho is L² with weight chi. Off C,

    grad log rho_epsilon=[rho²/(rho²+epsilon²)]grad log rho,

so the regularized integrands are bounded by
2chi|grad w|²+2chi|w grad log rho|². Dominated convergence proves E_epsilon^chi(w) tends to its finite unregularized energy. This proves (4.2), and shows that any bounded subsequence of minima implies boundedness for all sufficiently small epsilon. Its contrapositive is M_epsilon->infinity when no fixed finite-energy adjustment exists.

Now consider a fixed smooth z. If w_C=v_C+z|_C is nonzero at an active point, continuity bounds |w| below on a smaller arc and normal tube. On strips

    x=t |B|/A, 1<=t<=2, 0<|y|<delta,

the exact expression for rho shows |partial_x log rho|>=c/|B|. Indeed its numerator is A²x+(B+xc)(c+xc_x)=A|B|t+O(|B|r); its denominator is comparable to B². The true metric preserves this lower bound for |grad log rho|. The x strip has width comparable to |B|. Therefore integral chi |w|²|grad log rho|² dominates a positive constant times integral_0^delta y^-ell dy, which diverges. Finite energy forces w_C=0 throughout the active interval.

If ell is odd and c_y is nonzero at an active point, choose a smaller interval on which |c_y| is bounded below. After the only possible curve cancellation, (3.3) and smoothness of z give throughout the same strip

    w(Xi(s,x,y))=c_y(s)y log|y|+O(|y|).

The coordinate normalization changes this by only lower-order terms, because x=O(|y|^ell) and the physical normal displacement is (x,y)+O(y²). Thus |w|>=c|y log|y|| for sufficiently small |y|. The preceding gradient lower bound implies

    integral chi |w|²|grad log rho|²
              >=c integral_0^delta y^(2-ell)log²y dy=infinity. (8.1)

Every odd ell under consideration is at least three. Since grad w is L², this divergence is equivalent to divergence of its quotient energy; it cannot be canceled by the ordinary H¹ derivative term. No smooth fixed E vector cancels a y log|y| term. Equations (4.2) and (8.1) prove the whole-E divergence claim and the moment necessity (4.3).

When ell=2, c_y=0. If w_C=0, (3.3) gives |w|<=C sqrt(x²+y²) in the normalized chart. By (1.1),

    |w|²|grad log rho|²<=C(x²+y²)/(x²+y^4).

Its integral in (x,y) on a bounded normal rectangle is finite: the x² part is bounded, and the x integral of y²/(x²+y^4) is at most pi. Together with w in H¹ this proves finite quotient energy. This establishes the exact ell=2 boundedness criterion. Its leading minimum is proved separately in section 8A below, with every mixed block and response load retained.

For ell>=3 the same upper test would involve integral |y|^(2-ell)dy, which is no longer finite. Thus zero moment and matched curve value alone do not pay higher sheet-jet conditions. A mode vanishing on C can still have a leading y^j sheet value, producing integral |y|^(2j-ell)dy. For ell=3 a first sheet jet is logarithmically costly; for ell>3 it has a power divergence. This is the concrete reason accepted84ae's bounded positive trace-invisible matrix cannot be reused.

For still higher ell, epsilon-dependent large coefficients can affect even the leading power. In the elementary transverse principal form, after y=(epsilon/|b|)^(1/ell)Y, an epsilon^(-j/ell) multiple of a y^j jet has nonzero limiting profile Y^j. Its squared integral against (1+Y^(2ell))^(-1/2)dY is finite precisely when 2j<ell-1. Even jets can correlate with the constant profile. This is a diagnostic of the missing multiscale Gram problem, not an assertion that an arbitrary such jet occurs in the actual E. Every actual E mode must be retained before a sharp minimum coefficient can be asserted.

## 8A. The quadratic case: the full matrix and the leading minimum

In this section ell=2. Write r=(x²+y²)^(1/2), lambda_epsilon=epsilon^(-1/2), L_epsilon=1+|log epsilon|, and

    D_epsilon w=grad w-w grad log rho_epsilon,
    B_epsilon(w_1,w_2)=integral chi D_epsilon w_1·conjugate(D_epsilon w_2).

This Hermitian form is linear in its first argument and B_epsilon(w,w)=E_epsilon^chi(w). Define the ENTIRE invisible space

    K={z in E:z|_C=0 in L²(nu_2)},

and choose any fixed linear complement H, so E=H direct-sum K. A vector z in K vanishes pointwise at every s with eta(s)>0, since its trace is continuous. Uniform Taylor bounds in the fixed finite-dimensional E imply, for all such s,

    |z(Xi(s,x,y))|<=C||z||_E r,
    |grad z|<=C||z||_E.                               (8A.1)

No vanishing is assumed on an inactive interval. All estimates below retain the factor chi and require (8A.1) only on its support. The same bounds hold at endpoints by continuity.

The actual metric estimate (7.6) gives

    |D_epsilon z|² <= C||z||_E²[1+r²/(x²+y^4)],

off the measure-zero curve. The right side is integrable, as checked at the end of section 8. Therefore the full K block converges, entry by entry and hence in matrix norm, to

    B_0(z_1,z_2)=integral chi rho² grad(z_1/rho)·conjugate(grad(z_2/rho)).

This limiting form is positive definite on K: it dominates the fixed off-curve form B_W from section 8, up to its positive cutoff constant. Thus the K block and its inverse are uniformly bounded for small epsilon. This is a positive limiting block, not a zero block removed from the problem.

We next bound EVERY mixed block and the load from the actual response. If w is a fixed bounded H¹ function, expand B_epsilon(w,z) into its four terms. The term involving grad w and grad z is bounded by C||w||_(H¹)||z||_E. The term involving grad w and z grad log rho_epsilon is bounded by Cauchy--Schwarz and the preceding integrable majorant. The term involving w grad log rho_epsilon and grad z is bounded by (7.6), ||w||_infinity and ||z||_E. For the last term use

    integral chi |w z||grad log rho_epsilon|²
       <=C||w||_infinity||z||_E
            integral_(|x|,|y|<delta) (|x|+|y|)/(x²+y^4+epsilon²) dxdy
       <=C_w ||z||_E L_epsilon.                       (8A.2)

For the x numerator its x integral is bounded by C(1+|log(y^4+epsilon²)|); this has a uniform y integral. For the y numerator, x integration is at most pi|y|/sqrt(y^4+epsilon²), whose integral for positive y is (pi/2)asinh(delta²/epsilon). This proves (8A.2) with no symmetry assumption on the cutoff. It applies to w=v_a and to each fixed basis vector of H. All actual metric/source errors are controlled by (1.1), (7.6), and the accepted H¹ and boundedness of v_a; no pointwise derivative of its O(r) remainder is used.

Choose bases h_i of H and k_j of K. Denote their energy matrices and load columns by

    S_epsilon,ij=B_epsilon(h_j,h_i),
    T_epsilon,ij=B_epsilon(k_j,k_i),
    C_epsilon,ij=B_epsilon(k_j,h_i),
    beta_epsilon,i=B_epsilon(v_a,h_i),
    gamma_epsilon,j=B_epsilon(v_a,k_j),
    c_epsilon=B_epsilon(v_a,v_a).

Formula (8A.2) gives ||C_epsilon||+||gamma_epsilon||=O(L_epsilon). The fixed-vector limits (4.1), polarized by applying them to w_1+w_2 and w_1+i w_2, give

    S_epsilon/lambda_epsilon -> G,
    beta_epsilon/lambda_epsilon -> beta_0,
    c_epsilon/lambda_epsilon -> c_0,                   (8A.3)

where G_ij=(h_j|_C,h_i|_C)_(nu_2), beta_0,i=(v_C,h_i|_C)_(nu_2), and c_0=||v_C||²_(nu_2). The matrix G is positive definite on H, since its trace kernel is exactly K. Every vector of E is still represented by the two coefficient columns xi,upsilon.

For a fixed xi, minimizing in upsilon completes an ordinary finite-dimensional square and gives

    upsilon=-T_epsilon^(-1)(gamma_epsilon+C_epsilon* xi),
    S_tilde=S_epsilon-C_epsilon T_epsilon^(-1)C_epsilon*,
    beta_tilde=beta_epsilon-C_epsilon T_epsilon^(-1)gamma_epsilon,
    c_tilde=c_epsilon-gamma_epsilon* T_epsilon^(-1)gamma_epsilon.

All three corrections are O(L_epsilon²), which is o(lambda_epsilon). By (8A.3), S_tilde/lambda_epsilon tends to G, beta_tilde/lambda_epsilon tends to beta_0 and c_tilde/lambda_epsilon tends to c_0. Consequently S_tilde is uniformly positive at scale lambda_epsilon, and its minimizing xi=-S_tilde^(-1)beta_tilde is bounded. The displayed formula then bounds upsilon by O(L_epsilon). Completing the remaining square yields

    M_epsilon/lambda_epsilon
       ->c_0-beta_0*G^(-1)beta_0
        =dist²_(L²(nu_2))(v_C,H_C)=d_C².               (8A.4)

The conventions when H or K is zero-dimensional are to omit that block and its square; the same formula follows. Thus no inverse of a singular trace Gram matrix has been taken. This proves statement (4.4), including its coefficient bound. If d_C=0, the finite-dimensional image H_C is closed, so one fixed z_0 in E matches -v_C. Section 8 then supplies a fixed finite-energy competitor. Its regularized energies are bounded, and the off-curve coercivity of section 8 bounds the ENTIRE minimizing vector uniformly. This proves the stronger bound in that case.

## 8B. The cubic case: a lower bound after minimizing over every resonance

In this section ell=3, epsilon<1, and L=log(1/epsilon). The value estimate already proved in sections 5–6, expressed in the normalized actual coordinates, is

    v_a(Xi(s,x,y))=v_C(s)+c_y(s)y log sqrt(x²+y²)+O(sqrt(x²+y²)). (8B.1)

Its remainder is uniform; it is not differentiated. The coefficient c_y is exactly the original-source coefficient in the statement. This section reconstructs the exposed MAIN32 argument using (8B.1) proved within this whole object, not as an external premise.

Consider any sequence epsilon->0 for which M_epsilon/L³ is bounded. If none exists, the asserted lower bound is automatic. Let z_epsilon be the unique entire-E minimizer. The SAME off-curve positive form in section 8 gives

    ||z_epsilon||_E²<=C(1+M_epsilon)=O(L³).           (8B.2)

Finite dimensionality bounds every fixed compact-tube C² norm of z_epsilon by O(L^(3/2)). This is the only coefficient growth estimate used. It was derived from the minimum, not assumed.

Fix K>3 and two constants 0<d_0<M_0. On both signs of y take

    epsilon^(1/3)L^K <= |y| <= L^(-K),
    x=|b(s)||y|³ u/A(s),  d_0<=|u|<=M_0.             (8B.3)

For small epsilon these strips lie where zeta=1. Their coordinate volume is O(L^(-4K)). Their metric and volume matrices equal the identity and one, respectively, up to O(L^(-K)). The exact field expression gives rho² comparable to y^6 there and epsilon²/rho²=O(L^(-6K)), uniformly in s. Differentiating the exact rho², with B=b y³, gives

    partial_x log rho_epsilon
     =[A/(|b||y|³)] [u/(1+u²)] [1+O_(d_0,M_0)(|y|+L^(-6K))],
    |partial_x log rho_epsilon|² dx
     =[A/(|b||y|³)] [u²/(1+u²)²] [1+o(1)]du.         (8B.4)

For specificity, its exact numerator before division by rho²+epsilon² is A²x+(B+xc)(c+xc_x). The second term is O(|y|^4), whereas A²x=A|b||y|³u. Since |u|>=d_0, this is a relative O(|y|) error; the denominator has the same relative estimate. The x-Jacobian is exactly |b||y|³/A. This pays the actual c, the regulator and both signs of y. A common uniform positive lower factor 1-o(1) can be used for the two strips, regardless of the size of z_epsilon's curve value.

Taylor's formula for the smooth z_epsilon and (8B.1) imply

    v_a+z_epsilon=a_0,epsilon(s)
             +y[c_y(s)log|y|+a_1,epsilon(s)]+R_epsilon(s,u,y),
    |R_epsilon|<=C|y|+C L^(3/2)|y|²<=C'|y|.          (8B.5)

Here a_0,epsilon=v_C+z_epsilon|_C and a_1,epsilon=partial_y(z_epsilon composed with Xi)(s,0,0). The x-linear Taylor term is O(L^(3/2)|y|³), already in the displayed remainder. Replacing log sqrt(x²+y²) by log|y| costs O(|y|^4) inside its coefficient. The final bound follows from |y|<=L^(-K). No bound or matching condition is placed on a_0,epsilon; the only bound on a_1,epsilon is the consequence of (8B.2).

Write w_epsilon=v_a+z_epsilon. Positivity of the full inverse metric bounds the energy from below by (1-o(1)) times the integral of eta|partial_x w_epsilon-w_epsilon partial_x log rho_epsilon|² over these strips. For tau=L^(-1/2), the elementary inequality |X-Y|²>=(1-tau)|Y|²-tau^(-1)|X|² implies that replacing this square by (1-tau)|w_epsilon partial_x log rho_epsilon|² costs at most

    C L^(1/2) integral_strips |partial_x w_epsilon|²
       <=C L^(1/2)||v_a||_(H¹(tube))²
                    +C L^(7/2)L^(-4K)=o(L³).         (8B.6)

All derivatives here are weak derivatives for v_a and ordinary derivatives for z_epsilon. Thus the concentrated quotient term cannot be erased by its ordinary derivative, without differentiating (8B.1).

Use the same inequality to remove R_epsilon from (8B.5) within the remaining positive square. By (8B.4), the error is bounded by C L^(1/2) times the integral of dy/|y| over (8B.3), hence by O(L^(3/2))=o(L³). The small actual metric errors are multiplicative positive losses, so they do not require an upper bound on a_0,epsilon.

At the same positive y and u, the retained polynomial parts on the two strips are a_0,epsilon plus and minus y F_epsilon, where F_epsilon=c_y log y+a_1,epsilon. For arbitrary complex numbers the exact identity

    |a_0+yF|²+|a_0-yF|²=2|a_0|²+2y²|F|²

makes the curve-value term nonnegative. Discard only that nonnegative term. Put J_(d_0,M_0)=integral_(d_0<=|u|<=M_0)u²/(1+u²)²du. Then

    M_epsilon >=(1-o(1)) 2J_(d_0,M_0)
        integral_I eta A/|b| integral_(epsilon^(1/3)L^K)^(L^-K)
                    |c_y(s)log y+a_1,epsilon(s)|² dy/y ds-o(L³). (8B.7)

Allowing the linear coefficient at each s to be any complex constant can only decrease the right side. With t=-log y the integration interval has length l_L=L/3-2K log L. Subtracting its midpoint and completing the complex square shows

    min_(a in C) integral_interval |-c_y(s)t+a|²dt
                           =|c_y(s)|² l_L³/12.

Divide (8B.7) by L³ and use l_L/L->1/3. Finally let d_0 decrease to zero and M_0 increase to infinity. Substitution u=tan t gives J_(d_0,M_0)->pi/2. The resulting coefficient is 2(pi/2)/(12·27)=pi/324. Every sequence with finite normalized liminf satisfies this bound, which proves statement (4.5) for the ENTIRE E, with no curve-matching assumption.

For the conditional upper order, suppose d_C=0. Closedness of H_C provides one FIXED z_0 matching -v_C on the active arc. Put w=v_a+z_0. Formula (8B.1) gives |w|<=Cr(1+|log r|), and w belongs to H¹. Directly from (3.1) and (7.1), retaining the actual metric, we have

    V_epsilon<=C[(y^6+epsilon²)/(x²+y^6+epsilon²)²
                  +x²y^4/(x²+y^6+epsilon²)²+1].       (8B.8)

The second term has a uniformly bounded transverse integral: its x integral is at most C y^4/sqrt(y^6+epsilon²)<=C|y|. The final term is bounded. For the first term, in |x|<=|y| use |w|²<=Cy²(1+log²|y|) and integrate x. Its y integral is bounded by

    C integral_0^delta y²(1+log²y)/sqrt(y^6+epsilon²)dy=O(L³).

The part y<epsilon^(1/3) is O(L²), by scaling; the rest is at most C integral_(epsilon^(1/3))^delta (1+log²y)dy/y. In |x|>|y| use r comparable to |x| and bound the principal kernel by C/(x²+y^6+epsilon²); the resulting product is bounded by C(1+log²|x|), which is integrable on the normal rectangle. Thus P_epsilon^chi(w)=O(L³). The fixed-function identity (7.5) and (7.6) give E_epsilon^chi(w)-P_epsilon^chi(w)=O(1). Taking this fixed competitor proves M_epsilon=O(L³). It does not assert that the actual E realizes the freely optimized linear jet or that pi/324 is sharp.

## 9. Both original wall evaluations of the coefficient

Define B_l=Phi_k*(mu u_l(theta)). The density is bounded, compactly supported in the closed shell. Accepted a47c11bc04d476f2 supplies the actual layer identities

    p=S_+r in ALL of D_+, p=U+S_-q in G_-.

Insert each separately into (5.1). The integral of the free kernel's absolute value over either compact smooth complete wall is uniformly bounded in the other variable. Bounded mu and smooth q,r justify Fubini. This gives the two expressions in (5.3). Their difference is exactly

    integral_Omega mu u_l(S_+r-S_-q-U)=0.

It does not eliminate integral mu e_a u_l. That term carries every coefficient in (5.2). No p amplitude or prescribed source is changed.

For odd ell, changing variables in the sine moment gives

    integral phi_a(alpha+theta)sin theta dtheta
                     =(-sin alpha,cos alpha)·b_phi.

Hence (4.3) is (5.4), with the full p-e_a. If two alpha values are distinct modulo pi, the two real row vectors are linearly independent. Their two complex equations force both components of the complex vector b_phi to vanish. This is conditional on finite adjusted local energy. Neither the canonical normal equations nor delta_a²>0 imply that energy hypothesis, or its negation.

## 10. Source-defined curve average and actual value distance

Use the new smooth positive weight dnu_ell=eta K_ell ds. Because its support is compact inside the larger arc, the accepted Green kernel obeys

    |G_-(gamma(s),Y)|<=C(1+|gamma(s)-Y|^-1).

Let R_C(Y) be distance to the curve in its tube, and choose w_0(Y) comparable to 1+log_+(1/R_C(Y)) there and bounded away from the tube. Integration along the smooth curve gives

    integral_C |G_-(gamma(s),Y)|dnu_ell(s)<=C w_0(Y).   (10.1)

The second Schur estimate is

    sup_s integral_Omega a(Y)|G_-(gamma(s),Y)|w_0(Y)dY<=C. (10.2)

Here is its anisotropic check. In the tube use a<=C(K_B+1), integrate x first, and bound the singular kernel by C/sqrt((t-s)²+y²). The logarithmic weight is at most C(1+|log|y||), because R_C is comparable to sqrt(x²+y²)>=|y|. The x integral of K_B is bounded by two. The t integral of the remaining kernel is at most C(1+|log|y||). The final integral in y is bounded by C integral_0^delta(1+|log y|)²dy<infinity. The bounded part of a causes no larger singularity. Outside the tube, the pole is separated and a is integrable. This proves (10.2) in the actual geometry.

Weighted Cauchy--Schwarz, followed by (10.1)--(10.2), yields

    ||k_h||_a<=C||h||_(L²(nu_ell)).                    (10.3)

The same positive-kernel calculation proves absolute convergence of the double integral defining (v_C,h), since psi_a is bounded. Fubini in the accepted literal Green formula gives (v_C,h)=F_a(k_h). Projection gives F_a(k_h)=(p,Q_a k_h)_a, with all of E retained in Q_a.

Put zeta_h=Q_a k_h. It is orthogonal to U in H_a because U is in E. The two original layer identities therefore give

    (p,zeta_h)_a=(p-U,zeta_h)_a
                =(S_-q,zeta_h)_a=(S_+r,zeta_h)_a.     (10.4)

The compact density a conjugate(zeta_h) defines an H^-1 source: use weighted Cauchy--Schwarz and the all-H¹-to-H_a bound of ddd197. Its free potential has the accepted local-H¹ meaning and complete-wall trace. The wall pairings also equal the iterated integral in (10.4), because integral a|zeta_h| is finite and the integrated absolute surface kernel is uniformly bounded. Approximation in H_a by bounded functions identifies the weak trace pairing with this literal integral. This proves all of (5.5).

The finite-dimensional image H_C is closed in L²(nu_ell). The actually defined h_*=v_C-Pi_(H_C)v_C satisfies (v_C,h_*)=||h_*||²=d_C². The curve regularity already proved and smoothness of E show h_* is bounded and C¹ on the support, sufficient for the subsequent line-source argument. No rank-two smooth trace has been inherited. By (10.3), |(v_C,h)|<=C delta_a||h||, hence d_C²<=C delta_a².

The difference of the two wall expressions in (10.4) is (U,zeta_h)_a=0. Their agreement is therefore fully accounted for by the original source relation, and supplies no new sign. In particular a nonzero Q_a k_h does not determine its correlation with the fixed p. The actual value distance d_C is necessary for bounded energy and is sufficient at ell=2, but is not the unproved general sharp coefficient of M_epsilon.

## 11. Line radiation, original returns and the entire shell reconstruction

For bounded h define Z_h^out and its incoming conjugate-kernel version Z_h^in=k_h. Their absolute singularities near C are at most C(1+|log R_C|). Equation (3.2) and integration first in x show their squares are integrable against a dX; thus both belong to H_a. They are not H¹ across the curve in general.

To justify Green pairing, smooth h along s if necessary, then replace its line source h dnu_ell by a smooth nonnegative unit-mass normal bump of radius epsilon in a physical tube, with the true Jacobian in the denominator. The volume sources tend to h dnu_ell. Their outgoing and incoming Green responses converge on separated compact sets, at both complete walls, and in far field. They converge also in H_a. Indeed integration of the absolute Newton kernel first in s bounds each response by C(1+log_+(1/(R_C+epsilon))), at most C(1+|log R_C|). This square is a dX-integrable by (3.2), so dominated convergence applies for bounded h. Smoothing h afterward, or before the normal regularization, has the same limit; for h_* bounded continuity suffices. The accepted outgoing correction is uniformly smooth here because the line is separated from the inner wall.

For the smooth volume approximants f_(h,epsilon), incoming reciprocity gives

    F_a(Z_(h,epsilon)^in)=integral v_a conjugate(f_(h,epsilon)).

The right side tends to (v_C,h) by continuity of v_a. For the two outgoing fields, Green's second identity on the COMPLETE own fluid truncated by a remote sphere gives

    -F_a(Z_(h,epsilon)^out)+integral v_a conjugate(f_(h,epsilon))
           =2i kappa_ff integral_S² A_a conjugate(A_(h,epsilon)).

Both fields have zero inner value. The sign is fixed by the sphere integrand partial_R v_a conjugate(Z)-v_a partial_R conjugate(Z), whose FF4 limit is 2ik/(16pi²) times the far-field pairing. Pass to the limit using H_a convergence and the accepted separated exterior mappings. This proves (5.6), including its radiation term. Replacing k_h by Z_h^out in (10.4) gives both q/r evaluations with Y_h^out, so the difference has the claimed full-wall value.

Applying the smooth shell Green identity to the same approximants and each z in the ENTIRE E gives in the limit

    integral_Gamma+ t_h conjugate(r_z)
                    =integral_C h conjugate(z|_C)dnu_ell.

Zero extension into D_- gives L(Z_h^out)^0=-h dnu_ell+q_h delta_Gamma-. Its free representation and FF4 evaluation in direction d give

    <q_h,p|Gamma->=integral_C h conjugate(p|_C)dnu_ell-A_h(d).

These are auxiliary mathematical source responses, not added illuminations or measurements. For the original canonical response, ddd197's full source-defined Green law gives exactly (5.7). Its inner value is zero, but its inner conormal is retained.

For completeness the full signed shell sector can be displayed without introducing a general curve trace on H¹ series. Let (e_n,lambda_n) be the complete real Dirichlet Laplace eigenbasis and I_E={n:lambda_n=k²}. Put f_n=F_a(e_n), so f_n=0 for every n in I_E. The accepted dual-energy inverse is

    w_D=sum_(n notin I_E) f_n e_n/(lambda_n-k²) in H_0¹(Omega).

It retains the negative denominators below k². With h_(t_a) the homogeneous lift of traces (0,t_a) chosen L²-orthogonal to E, the actual field has

    v_a=w_D+h_(t_a)+e_v, e_v in E,
    q_va=q_(w_D)+q_(h_(t_a))+q_(e_v),
    r_(w_D)+r_(h_(t_a))+r_(e_v)=Lambda_+^out t_a.

All compatibility conditions integral_Gamma+ t_a conjugate(r_z)=0 remain. The function w_D has a continuous curve value through the identity w_D=v_a-h_(t_a)-e_v; we do not restrict its H¹ series term by term to the curve. Pairing this identity with h retains its complete E component, which vanishes only at h=h_* by the actual projection. Likewise every canonical coefficient remains inside Q_a and e_a.

A variational addition z in E has global zero-extension source q_z delta_Gamma- minus r_z delta_Gamma+. It is not the outgoing response to f_a, and it cannot be used to alter t_a, A_a, or (5.7). Statement (5.8) is the direct application of accepted ddd197d425ff2446, part C, to the fixed H¹ response v_a. It retains the complete nodal Gram minimum, the outer trace and both wall terms; the inner value term vanishes for the stated boundary condition, while the inner conormal does not. Accepted a47c11bc04d476f2, part 5, identifies the full amplitude measure and excludes an additional critical-stratum mass. The local power epsilon^(1/ell-1) and the cubic logarithm are both smaller than 1/epsilon. Neither that comparison of scales nor (5.8) supplies a local bounded-energy hypothesis.

## 12. Completed local implication and the exact remaining source

The complete original source throughout this proof is

    f_a=a[p-sum_j(C^(-1)beta)_j e_j-m_g(theta)/lambda(theta)].

No part of its spatial residual, both-wall source or outgoing correction has been deleted. The half-ray calculation supplies its local value asymptotic and the anisotropic regulator calculation supplies the fixed-vector power coefficient. The full-space boundedness argument gives the conditional restriction that, for odd finite type, bounded adjusted local quotient energy forces the projected original first moment (5.4) to vanish. A nonzero moment forces the entire-E minimum to infinity. Section 8A completes the ell=2 leading coefficient d_C²; section 8B quantifies the ell=3 obstruction by (4.5) without assuming curve matching or bounded resonance coefficients. These are internal conclusions of this unverified whole author proof, not newly accepted facts.

The response value remains the literal whole-source correlation (5.5). At h_* the complete outgoing comparison is

    F_a(Z_(h_*)^out)=d_C²-2i kappa_ff integral_S² A_a conjugate(A_(h_*)).

Neither a sign for this expression, a value of b_phi, bounded local energy, nor outer nonradiation has been derived from the original pair. The accepted positive gap alone determines none of them. Thus the finite-energy necessity is a conditional source restriction with no physical estimate yet supplying its antecedent. The sharp varying-E coefficient for ell>=3, a full layer-uniform O(1) gradient remainder, higher finite-type sufficiency and any forced occurrence of the arc remain explicitly open. These are scope limits, not missing steps in (3.1)–(5.8). No general N, X, CB or SC conclusion is asserted.

## Appendix. Exact standard inputs and their use

[Std1] Janko Gravner, *Notes on inverse functions*, Math 125B, Winter 2015, Theorem 1, pp.1–4 (statement and proof): a C^r map, r>=1, between open subsets of R^n with invertible derivative at a point has a local C^r inverse, whose derivative is the inverse matrix. Section 1 checks the determinant condition for both actual coordinate changes. [Primary source](https://www.math.ucdavis.edu/~gravner/MAT125B/materials/inv.pdf).

[Std2] John K. Hunter, *Notes on Partial Differential Equations*, 18 June 2014: Theorem 1.27, pp.10–11, gives finite Taylor expansion with derivative-bounded remainder; Theorems 1.28 and 3.19, pp.12 and 55, give local L^p mollification convergence (1<=p<infinity) and commutation with existing weak derivatives; Theorem 1.44, p.17, transforms an integrable or nonnegative measurable function under a C¹ diffeomorphism using the absolute determinant; Theorem 1.46, pp.17–18, integrates the divergence of a C¹ vector field on a bounded C¹ domain as its outward boundary flux. These apply to smooth actual coordinates/kernels, to the local H¹ response at fixed epsilon, and to compactly supported tests. They never differentiate phi_a. [Primary source](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf).

[Std3] John K. Hunter, *Measure Theory*, 2011: Theorem 4.22, p.48, gives integral(liminf f_n)<=liminf integral(f_n) for nonnegative measurable functions; Theorem 4.24, pp.49–50, gives convergence of integrals for a.e. convergence dominated by one integrable absolute majorant. Theorems 5.18/5.21, pp.61–62, identify absolutely integrable product integrals with either iterated integral, and permit checking integrability by an iterated absolute integral. Theorem 6.27, p.75, supplies a density for a finite positive measure absolutely continuous with respect to a sigma-finite positive measure. Section 2 proves the required absolute continuity; sections 3–11 display the relevant majorants. The Fatou application in section 8 uses nonnegative energies converging off a volume-null curve. Section 8A's dominating function is explicitly integrable. [Primary source](https://www.math.ucdavis.edu/~hunter/measure_theory/measure_notes.pdf).

The existence and regularity of the physical outgoing Green operator, finite-dimensional smooth E, full Sobolev source domain, actual layer formulas, unique continuation and FF4 flux normalization are used through the three cited accepted facts, in their printed scope. The new anisotropic source, potential, curve derivative, matrix and strip estimates above are direct arguments, not imported theorems. The source ledger distinguishes fresh readings from inherited source locations and records the exposed MAIN31/32 advice. No external arXiv result is newly imported and no fact_submit is made.
