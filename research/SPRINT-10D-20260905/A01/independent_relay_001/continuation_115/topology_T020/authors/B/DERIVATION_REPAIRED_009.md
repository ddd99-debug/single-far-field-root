# Corrected raw secant: complete signed return and bounded moving-wall follow-through

AUTHOR B, C115 / c018_topology/T020, HISTORY_AWARE, RH_MODE=RETHLAS_ONLY. Same parent native/Goal reference 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611. Requested model gpt-6-astra, effort ultra; backend UNKNOWN. This is an author derivation under stated old hypotheses, not independent acceptance or a new state. It supersedes the mathematical adoption of the original DERIVATION.md, whose bytes remain unchanged. In this file d=1-t0; the direction of the original plane is denoted d_plane to avoid collision.

## 1. Statement, scope and dependencies

At the unchanged actual old anchor X*=S(t0), t0=tau_old/4, the exact old real reduction implies the signs K D_xi R=0 and K D_lambda R=-t0 G. The corrected same real secant defined below has exactly

    R_sec(z)=beta(z)[Z(z)+z L(z)], beta=1/(d+q),
    G^-1 K R_sec(z)/t0=beta z^2[V2+(z/t0)E_ret(z)].       (1.1)

Here Z,L are complete changed-geometry responses, and V2,E_ret are defined and derived in sections 6–7. The source-only compatibility cancellation survives the scalar repair. The whole moving-wall return need not vanish. Sections 8–10 derive source-specific complete-tail bounds on a guarded physical domain, and give a signed enclosure of (1.1). They do not claim that the domain or a useful correction budget has been attained beyond old coverage.

Exact dependencies: shared ACTUAL_RESIDUAL_AND_FRAME.md; C114 topology_T019/review_packet002/{STATEMENT,PROOF,DEFINITIONS,DEPENDENCIES}.md; C111 topology_T016/packet001/{STATEMENT,PROOF,DEPENDENCIES}.md, its C095_infinite_inverse.tex and the explicitly read scopes of C105_PROOF.md and C095_analytic_foundations.tex; C110 review_packet002/math/CENTER_FRAME_MATH_REPAIR_007.md and ERRATA; the read off-zero/source portions of C113 packet002. Current A003–A006 and lead001/002/004 are author derivations whose relevant equations are checked here, not verdict premises. Full paths, hashes and reading scopes are in SOURCE_BINDINGS_REPAIR_012.json and READ_SCOPE.md. C114 packet001 is not substituted.

All OLD assumptions in C114 packet002/DEFINITIONS remain additional hypotheses at the anchor: the reciprocal of Im b0 on its stated analytic domain, bounded real multipliers and complete normalization F, the full real isomorphism T, the actual differentiable augmented section, and invertible real G. No new-domain inverse follows from these assumptions. The old recurrence and complex-neighborhood premises used in section 10 are separately stated there.

## 2. Exactly the shared raw physical object

Normalize y=k O^T x, Oe3=d_plane, p(y)=exp(i y3); restore x=Oy/k. The real geometry xi retains the entire conjugation-symmetric Laurent meridian Phi, Q, both means and the actual gauge. With w=exp(i theta),

    M_r=[Phi(rw)-Phi(r/w)]/(2ir sin theta),
    J_r=Phi'(rw)Phi'(r/w),
    Z_r=[Phi(rw)+Phi(r/w)]/2,
    X_r=(r M_r sin theta cos varphi,r M_r sin theta sin varphi,Z_r).

A=X_Q and B=X_1 satisfy the full regular embedded, outward nested, separated, ball-like material hypotheses, with 0<Q<1, connected own exteriors, nonzero analytic branches and both regular poles. The stipulated orientation is

    partial_log(r) X_r=r sqrt(J_r) nu_r,
    dS_r=r^2 M_r sqrt(J_r)dOmega.                         (2.1)

The normal is material-outward. No orientation is inferred from an unsigned metric. Define the actual outgoing Dirichlet solution P_A, W_xi[f]=f+P_A[-f|A] and M_xi f=Tr_B W_xi[f], pulled back by the current B meridian. Only the scattered part is outgoing. On an enclosing sphere the total field retains the complete incident right side. Every physical B evaluation is in its own A exterior.

Use the exact frozen regular entire templates

    m=-i H0(a)j0, h=-i H3(a)j3 P3,
    r_j=gamma j_j P_j/[alpha v0(j_j(b)-E_j j_j(a))], j=1,2,
    v0=1/10, zeta=u+i/10, zeta*=u*+i/10.

All radial modes use their entire solid-mode continuation at the origin. This finite number of incident controls does not truncate the plane or any response. The incident and fixed-denominator residual are

    I=(1-t)e^{i chi}(m+zeta h)+t p+e^{i chi}zeta sum c_j r_j,
    R=e^{-i chi} M_xi I/zeta*.

All main paths below have c=0; temporary augmented solves must also impose c/t=0. Thus

    R(X,t)=[(1-t)M_xi(m+zeta h)+t e^{-i chi}M_xi p]/zeta*. (2.2)

For fixed X, R_tt=0. No t, beta or ell output rescaling has been made. The complete trace includes its constant and belongs, where paid, to W=A_H^(1/4), regarded as a real space for the reduction. Analytic-width losses and stronger derivative inputs remain explicit domain obligations.

## 3. Full old inverse, both wall/source columns, and signs

Let V*=W_*[e^{-i chi*}I*/zeta*], a0=partial_nuA V*, b0=partial_nuB V*. Let E=Tr_B P_A and use exactly the old real normalization

    T0 g=Re_a g-(Re_a b0/Im_a b0)Im_a g,
    F=N P_ge1 T0,
    T(h_A,c)=F[-E(a0 h_A)+C_c c],
    K=pi_c T^-1 F.                                      (3.1)

Here Re_a,Im_a mean the real/imaginary analytic traces on the real slice. P_ge1 deletes only the real constant. N includes all old shifted rows and any declared flux normalization; neither is a harmonic cutoff. The actual source columns at c=0 are

    C_cj=M_*r_j,
    C_u=d M_*h/zeta*, C_chi=-i t0 P_*,
    P_*=e^{-i chi*}M_*p/zeta*.                            (3.2)

The whole C095 infinite inverse, including backward columns and all source tails, is the seed of the C105 ordered-product/companion-transfer perturbation and C111 actual section. No l-infinity inverse is silently substituted for its analytic Hilbert completion. Their current modulus, both low rows and both real controls remain. The old conditional domains do not propagate to the proposed new geometry merely by naming them.

To display both directions of the full feedback, write the already justified high block and its low return as

    T(h,c)=(Hh+B_H c,Lh+B_L c), S=B_L-L H^-1 B_H.

Then exactly

    Kg=S^-1[(Fg)_L-L H^-1(Fg)_H],
    h=H^-1[(Fg)_H-B_H Kg].                               (3.3)

H^-1 is infinite. High-to-low L H^-1, low-to-high H^-1 B_H, and their composition inside S are all retained. B_H need not vanish at a deformed anchor. Any further split inside H needs its own full Schur return, not a tail deletion.

At the zero anchor the full physical shape derivative is

    D_xi R=-E(a0 h_A)+b0 h_B.                            (3.4)

Differentiation of the inner Dirichlet trace gives the minus sign. Differentiation at B gives the plus sign. Tangential terms vanish here because the entire trace is zero; they do not vanish off zero. For real h_B, T0(b0 h_B)=0, so F D_xi R=T(h_A,0). Applying T^-1 and pi_c proves

    K D_xi R=0.                                         (3.5)

Let c_sec be the actual old augmented section and G=D_lambda(c_sec/t0)|*, lambda=(u,chi). Its true differentiated reduced equation is

    T(D_lambda h_A,D_lambda c_sec)+F C_lambda=0.

Consequently

    K D_lambda R=-D_lambda c_sec=-t0 G.                  (3.6)

This sign follows from the actual real section; G is not an arbitrary matrix. For a complete raw forcing g, the OLD reduced cancelling trial is

    delta lambda=G^-1 Kg/t0,
    (h_A,0)=-T^-1 F(g+C_lambda delta lambda),
    h_B=(Im b0)^-1[-Im g+Im E(a0 h_A)-Im(C_lambda delta lambda)].
                                                               (3.7)

Constant, gauge and physical recovery need their stated premises. This is an anchor trial, not a new-state inverse.

For the actual graph let v=X'(t0), a_X=X''(t0), J=D_XR|*. Differentiation of its full zero identity gives

    Jv+R_t=0,
    Q2=R_XX[v,v]/2+R_Xt[v],
    J a_X+2Q2=0,
    KQ2=(t0/2)G lambda''(t0).                            (3.8)

This is the actual whole coefficient, not JP x0 or a separately bounded K0. It is OLD calibration, not a state increment.

## 4. Finite source and changed-geometry decomposition before choosing a path

Put P_xi=e^{-i chi*}M_xi p/zeta*, H_xi=M_xi h/zeta*, and

    Z_xi=M_xi[d(m+zeta* h)+t0 e^{-i chi*}p]/zeta*.

For real phi=chi-chi*, delta u=u-u*, define beta=(1-t)/d and alpha=t e^{-i phi}-beta t0=a_alpha+i b_alpha. Direct substitution in (2.2) gives

    R=beta Z_xi+alpha P_xi+(1-t)delta u H_xi.             (4.1)

Only Z_* is zero. Since K is real-linear, the exact return is

    KR=beta KZ_xi+a_alpha KP_xi+b_alpha K(iP_xi)
                                    +(1-t)delta u KH_xi.

Equations (3.2),(3.6),(3.8) imply

    K(iP_*)=G e_chi, KH_*=-t0 G e_u/d,
    R_t|*=P_*/d, KP_*=t0 d G lambda'.                   (4.2)

For s=t-t0, Delta P=P_xi-P_*, Delta H=H_xi-H_* the whole finite return is

 KR/t0=G{[s+d t(cos phi-1)]lambda'
               -(t/t0)sin phi e_chi-beta delta u e_u}
       +[beta KZ_xi+a_alpha KDelta P+b_alpha K(iDelta P)
                                     +(1-t)delta u KDelta H]/t0. (4.3)

No i is moved through K. The second line is essential under source/geometry variation.

For any real row ell and legitimate finite test row psi on the complete normalized output,

    ell Kg=psi Fg+(ell pi_c-psi T)T^-1Fg.                (4.4)

Thus the error is at most ||ell pi_c-psi T|| ||T^-1|| ||Fg||, with full input-tail/control dual norm and complete physical forcing. The multipliers in F can bring high raw coefficients into a finite row. No finite signed certification is claimed from a truncated forcing.

## 5. Corrected same secant, checked coefficient by coefficient

Set U=u'(t0), C=chi'(t0), v_xi=xi'(t0), and

    J0=[d(m+zeta* h)+t0 e^{-i chi*}p]/zeta*,
    J1=[d U h+(d^-1-i t0 C)e^{-i chi*}p]/zeta*.

The path parameter z is not the barycenter. For real z>=0 set

    w=t0+(d^-1-i t0 C)z, q=|w|,
    t=q/(d+q), beta=1/(d+q),
    u=u*+Uz, phi=-arg w, chi=chi*+phi.                   (5.1)

The real part of w is positive. At z=0, d+q=1, so beta(0)=1 and t(0)=t0. Exactly,

    1-t=d beta, t e^{-i phi}=beta w.

In beta(J0+zJ1), the normalized m,h,plane coefficients are respectively

    beta d/zeta*, beta d(zeta*+Uz)/zeta*,
    beta e^{-i chi*}w/zeta*.

They equal all three coefficients in (2.2). Hence

    R(xi,lambda(z),t(z))=beta M_xi[J0+zJ1],
    I(z)=e^{i chi(z)}zeta* beta(J0+zJ1).                (5.2)

The plane coefficient in the physical I is beta e^{i phi}w=beta q=t, and the auxiliary factor is d beta=1-t. This independently repairs both the raw and physical sources.

The rejected beta_old=d/(d+q) equals 1-t, equals d at zero, and would multiply the correct entire residual by d. A zero-residual check hides that error. The beta repair changes finite residual and cost multipliers by 1/d relative to those old printed right sides; it changes no t,u,phi path.

The actual first jet is t'=1,u'=U,chi'=C. Since M_*J0=0, differentiating (5.2) at fixed walls and comparing with the old graph tangent gives

    M_*J1=-D_xi R v_xi.

Therefore

    R_frozen(z)=-beta z D_xi R v_xi,
    K R_frozen(z)=0.                                  (5.3)

This is an exact compatibility cancellation for frozen walls, not a full zero residual or a cancellation on moving walls.

## 6. S4: whole moving-wall integral and physical derivative contents

Use the SAME affine geometry xi_z=xi*+z v_xi, on its actual lawful domain. Set

    Z(z)=M_xi_z J0, L(z)=M_xi_z J1, Fsec(z)=Z(z)+zL(z).

These are complete re-solved inner exterior fields and current outer traces. Z(0)=0 and Z'(0)+L(0)=0. Twice using the fundamental theorem of calculus yields

    Fsec(z)=z^2 integral_0^1[(1-r)Z''(rz)+L'(rz)]dr,
    R_sec(z)=beta(z) Fsec(z).                         (6.1)

This is the full S4 integral. It retains the changed-geometry old-source response.

Let V^j=W_Az[Jj] for j=0,1. Let A_k,B_k denote actual kth embedding derivatives, including modulus evaluation. Eulerian derivatives at fixed spatial points obey

    V^j_1=P_A[-grad V^j . A_1],
    V^j_2=P_A[-2grad V^j_1 . A_1
                  -D^2 V^j[A_1,A_1]-grad V^j . A_2].

Consequently

    L'=Tr_B V^1_1+grad V^1 . B_1,
    Z''=Tr_B V^0_2+2grad V^0_1 . B_1
                       +D^2 V^0[B_1,B_1]+grad V^0 . B_2. (6.2)

Straight Phi,Q coordinates do not imply A_2=0. The complete contractions retain off-zero outer tangential transport and surface derivatives. All derivatives are fluid-side on current walls; normal/area branches and both poles remain (2.1).

For the remainder, differentiation of the same boundary identity gives

 V^j_3=P_A[-3grad V^j_2 . A_1-3D^2 V^j_1[A_1,A_1]
            -3grad V^j_1 . A_2-D^3 V^j[A_1,A_1,A_1]
            -3D^2 V^j[A_1,A_2]-grad V^j . A_3].

Z''' is its B trace plus the six outer terms with plus signs:
3grad V^0_2.B_1, 3D^2 V^0_1[B_1,B_1], 3grad V^0_1.B_2,
D^3 V^0[B_1,B_1,B_1], 3D^2 V^0[B_1,B_2], grad V^0.B_3.
L'' is the second formula (6.2) with superscript 1. The fixed sources have no z derivatives; the full raw derivatives additionally differentiate beta. In particular beta'(0)=-1/d, R_sec''(0)=Fsec''(0), and

    R_sec'''(0)=Fsec'''(0)-6 Qsec/d,
    Qsec=Z''(0)/2+L'(0).                             (6.3)

No incident-only third derivative replaces this PDE recursion.

## 7. Re-derived whole graph jet and signed finite return

From q^2=(t0+z/d)^2+t0^2 C^2 z^2,

    q'(0)=1/d, q''(0)=t0 C^2,
    T2:=t''(0)=t0 d C^2-2/d,
    u_z''(0)=0, chi_z''(0)=-2C/(t0 d).                (7.1)

For the last identity differentiate phi=atan[t0 C z/(t0+z/d)]. Compare with the actual graph X(t(z)), which has the identical full first jet and identically zero residual locally. Its geometric acceleration is xi''+T2 v_xi and source acceleration lambda''+T2 lambda'. The predictor's geometric acceleration in xi coordinates is zero and its source acceleration is (0,-2C/(t0 d)). All common second-chain-rule terms cancel. By (3.5),(3.6),

    KQsec=(t0/2)G[lambda''+T2 lambda'+2C/(t0 d)e_chi].

Equivalently,

    V2:=G^-1KQsec/t0
       =lambda''/2-U/d e_u+C/t0 e_chi
                                 +(t0 d C^2/2)lambda'. (7.2)

This is re-derived with beta(0)=1; it is not inherited from the wrong identity. All graph derivatives are actual, unevaluated quantities.

Subtract Qsec from the integral in (6.1). Define

 E_ret(z)=integral_0^1 r integral_0^1 G^-1K
             [(1-r)Z'''(theta r z)+L''(theta r z)]dtheta dr.

Then exactly

    delta lambda_lin=G^-1KR_sec/t0
                    =beta z^2[V2+(z/t0)E_ret(z)].        (7.3)

Every high/low term of (3.3) and physical derivative of section 6 remains in this expression. At z=rho t0,

 delta lambda_lin=beta rho^2[
       t0 C e_chi+t0^2(lambda''/2-U/d e_u)
        +(t0^3 d C^2/2)lambda'+rho t0^2 E_ret(rho t0)].  (7.4)

Thus C/t0 in V2 is not an unscaled physical divergence. Neither C, U nor the signed combination is asserted nonzero. Source-only cancellation (5.3) supplies no sign of (7.3).

## 8. Source bounds and complex/endpoint exceptions after repair

The entire regular-mode plane-integral representation gives |j_l(|x|)P_l(x3/|x|)|<=e^R on the complex Euclidean ball |x|<=R. This follows by integrating exp(i x.omega)P_l(omega3)/(4pi i^l) on the real sphere and using |P_l|<=1. It includes polar values. Hence for fixed R,

    M0(R)=e^R/|zeta*| [d(|H0(a)|+|zeta*||H3(a)|)+t0],
    M1(R)=e^R/|zeta*| [d|U||H3(a)|+D],
    D=sqrt(d^-2+t0^2 C^2),                            (8.1)

bound J0,J1 respectively. These are actual source coefficients, not assumed analytic response bounds.

For real z>=0, q>=t0+z/d, so beta<=1/(1+z/d). Consequently the corrected normalized incident obeys the uniform bound

    ||beta(J0+zJ1)||_ballR
       <=beta(M0+zM1)
       <=(M0+zM1)/(1+z/d)<=max(M0,d M1).              (8.2)

The physical incident bound is |zeta*| times this, since chi is real. This is a paid source inequality on a specified fixed ball, with symbolic actual constants. It gives no inverse, geometry clearance, u-coordinate compact or useful return budget.

For complex |z|<=r, the polynomial source J0+zJ1 is bounded by M0+rM1 without choosing a complex phase. Its geometry response can therefore be estimated on its guarded geometry disk independently of physical phase branches. To claim a complex bound for the RAW source itself requires a branch q(0)=t0 and a verified b_beta=inf|d+q|>0; then ||beta(J0+zJ1)||<=(M0+rM1)/b_beta. To bound the complex physical I additionally requires its actual e^{i chi} factor on that phase chart. No such phase factor is silently bounded by one off the real axis.

For C!=0 the two zeros of q^2 are distinct:

    z=-t0/(d^-1+i t0 C), -t0/(d^-1-i t0 C).

They are simple and q has branch singularities there. For C=0 the radicand is the PERFECT SQUARE (t0+z/d)^2. Its continuation from zero is q=t0+z/d; the zero at -t0 d is not a square-root singularity. Then phi=0 and beta=1/(1+z/d), with a possible pole at -d. None of these observations alone excludes a neighborhood of a finite positive real segment.

Direct differentiation gives phi'=t0^2 C/q^2 and |phi|<=atan(t0 d|C|) for z>=0. As z tends to infinity,

    beta z ->1/D, (1-t)u ->d U/D.                     (8.3)

The actual physical incident tends to p+e^{i chi_infty}(d U/D)h. Thus for U!=0 this particular source path retains an auxiliary load and leaves any bounded u compact. For U=0 that objection disappears. Neither exception proves lawful geometry or a zero at t=1. An unbounded uncentered affine coordinate by itself is also not a proof of physical degeneration, since a translation may be removed by the actual center.

## 9. Full Green tail and a signed finite-return enclosure

This section is conditional on one PAID complex geometry disk |z|<=r and its rotated forward neighborhood, with a strict retained angular width H. It does not infer such a disk from source bounds alone.

Choose h<H_infty and logarithmic-derivative E_h order 12 with the actual norm conversion. Put

    eps(r)=|| (Phi_*-bw)/(bw) ||_(12,h)
                         +r ||v_Phi/(bw)||_(12,h),
    Qmin=Q_*-r|v_Q|, Qmax=Q_*+r|v_Q|.

Keep Qmin>0,Qmax<1, 0<eta<L1<L0, H<H_e<h,
Qmin e^-L0>e^-h, Qmax e^L0<e^h, eps<=eps_bar<1/4 and
2[-log(1-eps_bar)]<L0-L1. The analytic inner radial inverse is obtained by solving

    v0=v+[log A_z(e^v)-log A_z(e^-v)]/2,
    A_z(w)=Phi_z(Q_z w)/(b Q_z w).

Its derivative correction has modulus <=eps_bar/(1-eps_bar)<1/3. The contraction on radius 2[-log(1-eps_bar)] stays in the annulus. Its even/periodic radial graph

    rho_z(J(e^v0))=b Q_z sqrt(A_z(e^v)A_z(e^-v))

descends through BOTH poles. With

    qrad(eps)=(2eps+eps^2)/(1+sqrt(1-2eps-eps^2)),
    B_rho=b(|Q_*-a/b|+r|v_Q|)+b Qmax qrad(eps),
    d_E=dist(E_eta,boundary E_L1),
    Crot=1+2e^eta/d_E+2e^(2eta)/d_E^2,

complex rotations have ||rho_z((R_beta .)_3)-a||_C2<=Crot B_rho. This must lie in the actual old COMPLEX variational inverse neighborhood, including its normal/area branches. Real exterior uniqueness is not a complex inverse bound. If that old neighborhood is paid, no additional CFIE guard is imposed here.

The exact outer identity is

    R_B=b sqrt(A(w)A(w^-1)),
    mu_B=J(w sqrt(A(w)/A(w^-1))), A(w)=Phi_z(w)/(bw).

It gives |R_B|>=b_-:=b(1-eps) and angular growth at most H_e-log(1-eps). Choose

    a+B_rho<A<b(1-eps)^2 exp(eta-H_e),
    nu=eta+log(b/A)-H_e+2log(1-eps)>0,
    Rsrc=2 max{A e^eta,b(1+eps)e^H_e}.                  (9.1)

All inequalities refer to the same disk. Put M_j=M_j(Rsrc+1) from (8.1); the extra unit pays entire-source gradients needed for traces.

For completeness the full tail mechanism is physical. The pulled old variational inverse with norm L_var, a trace lift and its conormal estimate give

    ||w_j||_H1<=C_lift(1+L_var C_form)||Jj|A||_H1/2,
    ||Lambda_A(-Jj|A)||_H^-1/2<=C_con ||Jj|A||_H1/2.

Lambda_A uses reference measure and is j_A partial_nu w on the real slice. The actual complete boundary Green representation gives the degree-l coefficient vector through

 c_lm=i[ integral_S2(-Jj|A) N_A.grad psi_lm dOmega
               -<Lambda_A(-Jj|A),psi_lm composed X_A> ],

where psi_lm=j_l(|x|) conjugate_coeff(Y_lm(x/|x|)); only its fixed polynomial coefficients are conjugated. This retains actual normals, areas and full conormal data. The entire regular radial series and one derivative, paired with the full degree-l addition identities, give a bound

    ||c_l(rotation)||_2<=C_G M_j(l+1)^3 A^l/(2l+1)!!.

Real rotational covariance extends holomorphically to the guarded rotations. The exact addition identity and the Laplace-integral lower bound for P_l(cosh(2eta)) then imply the deliberately enlarged bound

    |c_l|<=C'_G M_j(l+1)^4(Ae^-eta)^l/(2l+1)!!.        (9.2)

These are all degrees, including l=0, not an analytic output assumed from arbitrary L2 forcing. Constants refer to the fixed actual inverse, chart and source compact. The Hankel series on the compact nonzero R_B gives a single C_H for all degrees. Combining (9.1),(9.2) yields

    S_nu=sum_(l>=0)(l+1)^4 e^(-nu l)/sqrt(4pi(2l+1)),
    C_emb=sqrt(4pi)*2/(1-e^-H_e)
                  *[sum_(l>=0)(l+1)^(1/2)e^(-2(H_e-H)l)]^(1/2),
    B_j=C_emb[1+(C'_G C_H/b_-)S_nu]M_j.               (9.3)

The factorial ratio is exactly 1/(2l+1); poles and degree zero are retained. Subtracting the full Chebyshev tail before each zonal pairing proves the displayed embedding factor. Hence ||Z||_W<=B_0 and ||L||_W<=B_1 on the disk, and these response maps are holomorphic into that full W. Equality with the physical exterior field follows first at large radius and then by unique continuation on its own exterior.

Here is the bounded integration for the SAME corrected secant. For 0<=z<=S<r, Cauchy and the integral in section 7 give

    ||E_ret(z)||<=||G^-1K||[
                         B_0/(r-S)^3+B_1/(r-S)^2].     (9.4)

The factors are exact: int r(1-r)dr=1/6 cancels the third-derivative 6, and int r dr=1/2 cancels the second-derivative 2. A sharper alternative uses Fsec's double zero. With B_F=B_0+rB_1, its full coefficients satisfy ||f_n||<=B_F/r^n, so

    Fsec=z^2 Qsec+z^3 H3(z),
    ||H3(z)||<=B_F/[r^3(1-|z|/r)],
    E_ret(z)=G^-1K H3(z)                              (9.5)

on the real segment. The bounds apply to the holomorphic trace first; K is only applied as a bounded REAL map on the real segment.

For any real row ell on the actual two-dimensional source space, define

    E_ell(z)=beta z^3 ||ell G^-1K|| B_F/
                                  [t0 r^3(1-z/r)].

The complete source-specific signed enclosure is

    beta z^2 ell V2-E_ell(z)
       <=ell delta lambda_lin(z)
       <=beta z^2 ell V2+E_ell(z).                    (9.6)

It retains the entire physical tail and the signed actual quadratic return. No sign is certified because the actual coefficient/budget comparisons are unpaid. A sufficient source-clearance comparison would be

    beta z^2||V2||+
      beta z^3 ||G^-1K|| B_F/[t0 r^3(1-z/r)] < a_lambda(z), (9.7)

where a_lambda is a proved available correction allowance, not a chosen number. The complete wall corrections from (3.7), flux reserve and nonlinear/chart remainder still have to fit their joint allowances. This inequality is a sufficient trial, not a necessary condition for all continuations.

## 10. Substituting the actual old smallness budget: first unpaid arrow

This checks A006's recurrence algebra and applies it to the SAME secant geometry. Let T_old be C105's common complex t radius and U_old its fixed complex lambda neighborhood; neither is replaced by tau_old. Suppose on this precise old domain

    A_*=C_R delta0^-40 2^80, theta=A_* E0<1/2,
    delta_n=delta0 2^(-n-1),
    e_n<=A_*^-1 2^(-40n) theta^(2^n),
    ||Delta xi_n||<=C_xi delta_n^-15 e_n.

Summing at the retained full geometry norm and using 2^n>=n+1 gives

 B_xi <=(C_xi/C_R)delta0^25 2^-65 theta/(1-2^-25 theta)
       <(C_xi/C_R)delta0^25 2^-66/(1-2^-26).           (10.1)

The power 25 and dyadic factor are actual; they do not compare themselves with every admissible radius. Uniform holomorphic convergence on the common domain justifies differentiating the resulting section. Its exact factorization xi(t,lambda)=xi_seed+t W(t,lambda), combined with the maximum principle on t circles, yields ||W||<=B_xi/T_old.

If v_lambda=lambda'(t0) is nonzero, choose an ACTUAL interior directional complex clearance d_lambda such that

    lambda*+z v_lambda/||v_lambda|| belongs to U_old
    for |z|<=d_lambda.

Cauchy gives ||W_t||<=B_xi/[T_old(T_old-t0)] and
||D_lambda W v_lambda||<=B_xi||v_lambda||/(T_old d_lambda).
Thus for our unchanged affine geometry, for complex |z|<=r,

 ||xi*+zv_xi-xi_seed||
   <=(B_xi/T_old)[t0+r+r t0/(T_old-t0)
                              +r t0||lambda'||/d_lambda]
   =:B_pred(r).                                      (10.2)

If lambda'=0 the last term is zero. This uses the TOTAL derivative along the actual graph, not a partial derivative. Norm conversion to section 9's lower-width order-12 chart must use its true bounded map C_chart; equivalently define epsilon_geo in the norm of (10.2) so that the ball is contained in that exact common guarded neighborhood. No conversion constant is set to one by fiat.

For an original physical target T_tar in (t0,1), the nonnegative parameter reaching it is

 q_tar=d T_tar/(1-T_tar),
 z_tar=[-t0/d+sqrt(t0^2/d^2+D^2(q_tar^2-t0^2))]/D^2.   (10.3)

q and t are strictly increasing on z>=0. To test added coverage past the old zero-control interval, T_tar must exceed tau_old=4t0. We require r>z_tar, not merely r>3t0: this is a nonlinear source secant, not t=t0+z.

The first unpaid arrow of this bounded follow-through is the following ACTUAL simultaneous tube test:

 choose T_tar>tau_old and r>z_tar such that
    (B_xi/T_old)[t0+r+r t0/(T_old-t0)
                       +r t0||lambda'||/d_lambda] < epsilon_geo, (10.4)

with epsilon_geo tied to the SAME section 9 width/modulus/polar/rotated-variational/material neighborhood, or prove its individual guards directly for that r. In a differently normalized geometry norm the left side is multiplied by the actual C_chart. Equation (10.4) is not known true or false for the actual anchor.

C111's actual real estimates supply t0||lambda'||<=r_lambda/8, but do not by that statement alone supply a quantitative lower ratio d_lambda/r_lambda in U_old. Inserting a real ball radius as a complex directional clearance is the missing implication. Even under a generous additional complex inclusion, paying this forward tube would still leave (9.6)–(9.7), the whole wall correction and actual flux/nonlinear budget. Also T_old/tau_old is not fixed by these comparisons: exceeding tau_old is not automatically exceeding the old sufficient section domain. No new interval is claimed.

This is the concrete boundary reached by applying the repaired secant to the old delta^25 budget and the complete physical Green tail. It is not the generic L2-to-analytic failure, an isolated 1/t0 objection, or a new source variant.

## 11. Flux, means, once-only center and physical restoration

For the complete real normal reconstruction put g_A=h_A/(Q sqrt(J_Q)), g_B=h_B/sqrt(J_1), with even Laurent coefficients A_n,B_n. Retain

    Qdot=Q(A0-B0), f0=B0,
    f_n=2(B_n-Q^n A_n)/(1-Q^(2n)),
    f_-n=2(Q^n A_n-Q^(2n)B_n)/(1-Q^(2n)), n>=1,
    Xi=w Phi' f.                                      (11.1)

The actual centered barycenter row is Vol(A)^-1 int_A-boundary x3 h_A dS. In uncentered coordinates it is Vol(Ahat)^-1 int(y3-b_ctr)hhat dS. The C110 repair, including quotient and reparametrization terms at second order, governs both means and the gauge; no independent center variable is introduced. Center once by

    U_cen(x)=e^{-i b_ctr}U_unc(x+b_ctr e3).

Both walls and the true source are translated. The coefficient-one original plane is thereby preserved. On real current states the corresponding raw trace is multiplied by e^{-i b_ctr}; its whole norm is unchanged. A fixed real K must be transported as K_cen(g)=K_unc(e^{i b_ctr}g) at that fixed state; parameter derivatives also differentiate the center. All K formulas above are explicitly uncentered.

Let V_F=W_A[J0+zJ1] and Fsec=Tr_B V_F. On the real secant the normalized physical total field is beta V_F, so its normal derivative is beta partial_nu V_F and

    Im int_B conjugate(R_sec) partial_nu(beta V_F)dS
      =beta^2 Im int_B conjugate(Fsec)partial_nu V_F dS=0. (11.2)

The actual physical field e^{i chi}zeta* beta V_F adds the factor |zeta*|^2 to this identity. The sign follows from Green's identity in the actual shell, with zero inner trace and current material-outward B normal. A real constant left after reduction is recovered only when its actual flux coefficient is nonzero with a paid margin. The coefficient involving the raw normal scales by beta, not by the wrong d beta; old spherical reserves cannot be silently reused.

For a finite chart reconstruction Delta=Delta_lin+r_chart the full remainder retains R_x r_chart in addition to the Hessian and higher terms. C114 packet002 proof(9) corrects the initial C4.13 omission. No source normalization or signed pairing removes that term, nor the off-zero phase/normal/area transport.

## 12. Reproducibility, limits and terminal contribution

Coefficient comparison in section 5 and the algebraic exceptions/limits in section 8 are independently recorded by EXACT_REPAIRED_SOURCE_009.js and its actual JSON return: twelve exact rational identities, no numerical anchor, no PDE/domain/correction validation. The older optional Python call failed with exit 9009 and empty captured output; even its intended tests addressed path derivatives, not the raw coefficient equality. No service verification, public retrieval, model descendant or numerical scattering was performed.

Reproduce the mathematical claims by differentiating the physical traces (sections 3,6), differentiating the actual old zero graph (3,7), comparing each normalized incident coefficient (5), and using the complete guarded coefficient series before Cauchy (9). All actual source/read hashes and exposure scopes are separately bound.

Correctness contribution: a repaired exact raw/physical source identity, a full moving-wall signed return, and a conditional source-specific full-tail enclosure. Nearest-prior delta: explicit substitution of this same secant and its actual graph jets into the full return and the directional-clearance budget. Repair of the erroneous factor itself is no new mathematical state. Actual attained-state increment: none. Terminal CB/SC contribution: none; both remain unresolved. The single first open arrow is (10.4) with its stated common-domain guards, before any favorable assertion about (9.7).

Terminal verdict: CHECKPOINT.
