# Complete conditional QTAIL composition

This is an independent author-side composition proof. B17 below is PROVISIONAL. Its native proof and kernel proof are supplied separately and are not silently accepted by this argument. No historical verification verdict is a premise. The unchanged actual M02 input and the precise source identities are mathematical dependencies; their required proofs and existing exact finite computation are byte-bound separately.

## 1. Fixed input and the actual forcing

Use r=k|x| and t=xhat dot d, rho=sqrt(1-t^2), chi=rho exp(i phi). The radial normalization is

    j_l(r)=r^l sum_(v>=0) (-r^2/2)^v/[v!(2l+2v+1)!!],
    y_0=-cos(r)/r, y_1=-cos(r)/r^2-sin(r)/r,
    y_(l+1)=(2l+1)y_l/r-y_(l-1), h_l=j_l+i y_l.

Let a<b be the first two positive zeros of j1. Thus 4<a<9/2, 77/10<b<8, alpha=a/b<3/5, c=alpha^2, gamma_r=b^2/r, and A_r=j1'(r)=cos(r) at the walls. In particular A_a<0<A_b. The seed U_seed=j1(r)chi is auxiliary; the selected incidence path is

    I_eps=(1-eps)U_seed+eps exp(irt).

Its first derivative is exp(irt)-U_seed and its second derivative is zero. This is not a replacement of the original physical endpoint illumination.

Here are the complete definitions of the forced input. For every relevant degree j put

    q_j=h_j(b)/h_j(a), delta_j=q_j-conj(q_j),
    d_j=conj(q_(j+2))-conj(q_j), kappa_j=j(j-1)/[2(2j+1)],
    p_j=kappa_j delta_j/d_j,
    t_j=-(kappa_(j+2)+1)delta_(j+2)/d_j,
    G_j=(-i)^j[j_j(b)-conj(q_j)j_j(a)]/2,
    f_j=(G_j-G_(j+2))/d_j.

The actual x has x_0=x_1=0 and is the unique bounded solution

    -p_(l-2)x_(l-2)+(1-t_(l-2)+p_l)x_l+t_l x_(l+2)
                                            =f_(l-2)-f_l.       (1)

Set e_l=x_l/h_l(a), X_l(r)=h_l(r)x_l/h_l(a), and

    conj(c_j)={-j(j-1)x_j+2(2j+1)sum_(l>=j+2, parity)x_l
                  -(2j+1)(-i)^j j_j(a)}/conj(h_j(a)),
    u(r,t)=exp(irt)+sum c_j h_j(r)P_j(t),
    v(r,t)=(1-t^2)E_r(t), E_r=sum X_l(r)P_l''(t),
    F=u+v exp(2i phi).

The c_j here are scattering coefficients, distinct from c=alpha^2. The exact identity

    (1-t^2)P_l''=-l(l-1)P_l
                    +2 sum_(j<=l-2, parity)(2j+1)P_j

follows from the Legendre ODE and the telescoped differentiated recurrence. Rodrigues integration gives the plane coefficients (2j+1)i^j j_j(r). Eliminating conj(c_j) between the two wall equations gives

    sum_(l>=j+2, parity)(q_l-conj(q_j))x_l
                                        =kappa_j delta_j x_j+G_j. (2)

Two parity differences give (1). Conversely Y_j=p_jx_j+t_jx_(j+2)+f_j satisfies Y_j-Y_(j+2)=x_(j+2). Its limit is zero by factorial bounds, so summation recovers the true parity tail. The residual in (2) is parity-constant with zero limit. The displayed c_j then restores v=conj(u) at BOTH walls, including j=0,1. This fixes the forcing and removes any free-head ambiguity.

For completeness, the actual existence input has a concrete finite/infinite boundary. Induction in the radial recurrence gives

    h_l=(-i)^(l+1)e^(ir)/r sum_(v=0)^l
                                (l+v)!/[v!(l-v)!](i/(2r))^v,
    |h_l|^2=r^-2 sum_(v=0)^l (l+v)!/(l-v)!
                                      (2v)!/[v!^2(2r)^(2v)].

Positivity and descending-term ratios yield, with B_l=(2l-1)!!,

    B_l/r^(l+1)<=|h_l(r)|<=B_l/r^(l+1) exp(r^2/(l+1)),
    |j_l(r)|<=r^l/(2l+1)!! exp(r^2/[2(2l+3)]).                (3)

For j>=128 let eps_j=2*8^(2j+1)/[(2j-1)!!(2j+1)!!]. These prove

    |q_(j+2)/q_j|<3/4, |d_j|>|q_j|/4,
    |p_j|<=4j eps_j, |t_j|<=4(j+6)eps_(j+2),
    eps_(j+1)/eps_j=64/[(2j+1)(2j+3)]<1/1000.

The complete supplied integer-interval M02 computation certifies the principal block 2..129 inverse norm <13 and d_0..d_131 nonzero. The norm is sup_l(|Re x_l|+|Im x_l|). Its code and exact raw report are supplied, not executed again in this composition audit. The analytic tail, including both joining couplings, obeys ||A-A_0||<=10^5 eps_128<10^-100, where A_0 is that head plus identity. Thus ||A_0^-1(A-A_0)||<13*10^-100<1; summing the geometric inverse proves bounded invertibility. The forcing is factorial by (3) and the lower d bound. Rearranging (1) then makes its bounded solution factorial, |x_l|<=C K^l/l!. Reconstruction gives factorial c_l h_l(a). These are full-system proofs conditional only on the explicit finite inequalities, not on a run verdict. They also give normal convergence of all needed derivatives on each compact annulus r>0. The new conditional conclusion below does not introduce a new unresolved analytic input at this step.

## 2. Literal quadratic source, outgoing scalar equations and QTAIL

Use the second-derivative convention

    U_eps=U_seed+eps W+(eps^2/2)V+o(eps^2), W=F-U_seed,
    r_eps=r+eps H+(eps^2/2)K+o(eps^2), H,K real.

At a wall the first equation gives

    H=-F/(A_r chi)=-rho[E_r^* exp(-i phi)+E_r exp(i phi)]/A_r.

Star conjugates the Taylor coefficients. This height extends smoothly through the poles since rho exp(+-i phi) are Cartesian angular coordinates and E_r is entire. The second equation is

    V+2H W_r+H^2(U_seed)_(rr)+K(U_seed)_r=0.

Here (U_seed)_r=A_r chi, (U_seed)_(rr)=-2A_r chi/r, and W_r=F_r-A_r chi. Divide by chi away from its poles and take imaginary parts: all height-only terms are real and

    Im(V/chi)=(2/A_r) Im(F F_r/chi^2).

The azimuthal average of the right side picks precisely u v_r+v u_r. If S(r,t)exp(i phi) is the m=1 component of V, its required imaginary trace is therefore

    Im S(r,t)=g_r(t),
    g_r=2 Im(u v_r+v u_r)/(A_r rho),
    G_r(t):=g_r/rho=(E_r^* B_r-E_r B_r^*)/(i A_r),
    B_r=v_r-(u_r)^*.                                       (4)

Radial differentiation precedes restriction. At the wall u=rho^2 E_r^*, so (4) follows exactly; its right side is entire in t and removes the apparent polar division. It is not a formal asymptotic source.

Expand G_r=sum_(l>=1)g_(r,l)P_l'. These are real factorial coefficients. To justify the last fact, G_r is an entire finite-type function by the actual factorial field bounds. A primitive J has finite type after enlarging a rate. Rodrigues integration bounds its Legendre coefficients by C K^l/l!, using a Cauchy estimate for J^(l) on circles of radius proportional to l. Differentiating its locally uniformly convergent Legendre series yields the claimed expansion of G_r.

Because the incident second derivative is zero, S must be outgoing:

    S=sum_(l>=1)(a_l^sc+i s_l)h_l(r)rho P_l'(t),
    y_l(a)a_l^sc+j_l(a)s_l=g_(a,l),
    y_l(b)a_l^sc+j_l(b)s_l=g_(b,l).                         (5)

The symbol s_l in (5) is the actual scalar coefficient, NOT the Q-difference denoted s_l in N9. We call that different quantity DeltaQ_l below.

All Q_l=y_l(b)/y_l(a), l>=1, are defined. Indeed sin a=a cos a, cos a<0 give y_1(a)>0, y_2(a)=-cos(a)(2/a+3/a^3)>0 and y_3(a)=-cos(a)(-1+9/a^2+15/a^4)<0, using a>4. Then y_4<0 and y_4/y_3>7/a>1. The recurrence propagates negative sign and ratio >1, since (2l+1)/a-1>1 for l>=4. No low y_l(b) nonvanishing is needed.

For l>=2 the determinant Delta_l=y_l(a)j_l(b)-y_l(b)j_l(a) is nonzero. Let Z=-rj1(r)>0 inside (a,b). The identity for compactly supported f

    integral (|f'|^2+(2/r^2-1)|f|^2)=integral Z^2 |(f/Z)'|^2>=0

extends as a nonnegativity assertion for the left quadratic form to H^1_0 by density. Replacing 2 by l(l+1)>2 makes it strictly positive on a nonzero f. If Delta_l=0, the nonzero function r[y_l(a)j_l(r)-j_l(a)y_l(r)] would solve the Dirichlet radial equation, contradicting that strict inequality after integration by parts. Its derivative at a is -1/a by the Wronskian, so it is nonzero. Consequently elimination in (5) gives exactly

    dgamma_l=g_(b,l)-Q_l g_(a,l),
    s_l=dgamma_l/[j_l(b)-Q_l j_l(a)]  (l>=2).              (6)

The resonant l=1 causes no high-tail issue. The divergence-free current Im(conj(F)grad F) on the shell gives b^2 A_b g_(b,1)=a^2 A_a g_(a,1). To see the normalization, its azimuthally integrated radial flux is pi A_r rho g_r and integral_(−1)^1(1-t^2)P_l' dt=(4/3)1_(l=1). Also r^2 A_r y_1(r)=-1 at either root. Thus (5) is compatible in that degree; one may take s_1=0.

The exact original condition is

    for EVERY integer N>=0,
    sum_(l>=2)(1+l)^N |s_l h_l(a)|<infinity.                (QTAIL)

It is equivalent to |s_l h_l(a)|<=C_N(1+l)^(-N) for every N, by using exponent N+2 for the reverse implication. Smoothness of an outgoing m=1 trace implies this condition: rho P_l' exp(i phi) is a spherical Laplacian eigenfunction, with squared L2 norm 4pi l(l+1)/(2l+1); repeated integration by parts gives rapid coefficients, and |s_l|<=|a_l^sc+i s_l|. Conversely (5), bounded h_l(a)/y_l(a), j_l(a)/y_l(a), and factorial g_(a,l) make the real part rapid too. Polynomial spherical-harmonic derivative bounds then give a smooth outgoing trace and all its derivatives. For the negative implication here only necessity is required. No sufficiency for all second-order modes or a nonlinear family is asserted.

## 3. The exact rotated full source, parity and finite heads

Write i^l X_l=U_l^act+i V_l and i^l[P_l]B_r=D_l^act+i T_l, with real sequences. Set S_l(w)=i^(-l)P_l(iw), and F_Z=sum_l Z_l S_l. We usually omit F in function names. Derivatives of a function are taken before evaluating at -w. Direct substitution gives

    E_r(iw)=-(U_r^act{}''(w)+i V_r''(w)),
    B_r(iw)=D_r^act(w)+i T_r(w),
    E_r^*(iw)=-(U_r^act{}''(-w)-i V_r''(-w)),
    B_r^*(iw)=D_r^act(-w)-i T_r(-w).

Insert these into (4) and take the even part, where even part means the AVERAGE (f(w)+f(-w))/2. The real-real and imaginary-imaginary products cancel. The exact answer is

    C_r^act(w)={V_r''(-w)D_r^act(w)+V_r''(w)D_r^act(-w)
              -U_r^act{}''(-w)T_r(w)-U_r^act{}''(w)T_r(-w)}/A_r,
    Psi_act=C_b^act-Q C_a^act.                             (7)

There is no extra factor two missing in (7): the source (4) already contains the 1/i difference of conjugates. Using Ev f=f(w)+f(-w), (7) is Ev[V''(-w)D^act(w)-U^act{}''(w)T(-w)]/A_r.

Since P_l'(iw)=i^(l-1)S_l'(w), (7) implies the precise spectral identity

    C_r^act=sum_(l odd>=1)i^(l-1)g_(r,l)S_l',
    Psi_act=sum_(l odd>=1)i^(l-1)dgamma_l S_l'.             (8)

Thus even Taylor n corresponds to ODD original degree l, not to even l. If Phi_odd(z)=sum_(l odd>=129)dgamma_l P_l'(z), then

    Psi_act(w)=Phi_odd(iw)+P_head(w),
    P_head=sum_(l odd<=127)i^(l-1)dgamma_l S_l', deg P_head<=126. (9)

This finite polynomial is retained literally. Its Borel transform is a finite sum of powers zeta^(-n-1), hence holomorphic near b>0. This differs from a finite polynomial radiation amplitude multiplied by exp(bw), whose Borel transform may have a pole at b; those terms enter the mixed error in Section 6.

Here Q is the COMPLETE spectral map Q(S_l')=Q_l S_l', all l>=1. The real radial bounds give |Q_l|<=M alpha^(l+1), after enlarging M over the finite head. Its complete Taylor formula is as follows. For lambda_l=l(l+1), let Delta_(n,j) be the divided difference of the values Q_(n+1),Q_(n+3),...,Q_(n+2j+1) at their lambda nodes. Then

    n![w^n]Qf=sum_(j>=0)(n+2j)! f_(n+2j) Delta_(n,j),
    |Delta_(n,j)|<=M alpha^(n+2)(1+alpha^2)^j/[(4n+10)^j j!]. (10)

For clarity, L=(1+w^2)D^2+4wD+2 diagonalizes on S_l', whereas Lw^N=(N+1)(N+2)w^N+N(N-1)w^(N-2). Its triangular resolvent has across j steps the product N!/(N-2j)! divided by the j+1 eigenvalue factors. Partial fractions prove the divided-difference formula on polynomials. The separation of nodes indexed by h,k is 2|h-k|(2n+2h+2k+3)>=(4n+10)|h-k|. The barycentric formula and |Q_l| bound prove the inequality in (10). Its j! denominator makes the infinite formula absolute for finite-type entire f. Agreement with the spectral action follows by Taylor approximation and Rodrigues integration of a primitive, which supplies a common factorial bound on spectral coefficients. This is not dilation and no radial index is dropped.

## 4. Precise small classes and the actual-to-comparison error

For real s>=1, write z in S_s if |z_l|<=C K^l/(l!)^s, and f in E_s if its Taylor coefficients satisfy that bound. Finite changes, fixed shifts, fixed derivatives, polynomial and geometric factors preserve these classes. Pointwise products of degree sequences add exponents. Polynomially weighted upper parity tails preserve S_s: use (n+j)!>=n!j! and absorb the polynomial into a geometric factor. Products of E_s functions stay in E_s since the coefficient convolution is bounded by C K^n sum_(m=0)^n binom(n,m)^s/(n!)^s<=C K^n(n+1)2^(sn)/(n!)^s.

The coefficients of S_l are nonnegative and S_l(1)<=3^l by its recurrence. Therefore z in S_s implies sum z_l S_l in E_s, since the coefficient at n is bounded by C sum_(l>=n)(3K)^l/(l!)^s. This includes EVERY lower Legendre coefficient and every fixed finite input entry. For every real s>=1 and nonnegative summable a_n, sum a_n^s<=(sum a_n)^s: bound each a_n^(s-1) by (sum a_n)^(s-1) and sum. Apply this with a_n=t^n/n!, t=(K|w|)^(1/s), to get |f(w)|<=C exp(s(K|w|)^(1/s)). Thus E_3 is a Taylor factorial-cubed entire class, with order at most 1/3; it is not a carrier-b stretched-exponential class.

Formula (10) preserves E_s. Indeed its nth coefficient for f in E_s is bounded by

    CM alpha^(n+2)K^n/(n!)^s
    * sum_(j>=0)[K^2(1+alpha^2)/(4n+10)]^j/j!
                         * [n!/(n+2j)!]^(s-1).             (11)

The sum is uniformly bounded. This is the full operator estimate.

Define Q_l and, in high degrees, eta_l(r)=j_l(r)/y_l(r), theta_l=eta_l(a)-eta_l(b), DeltaQ_l=Q_(l+2)-Q_l, R_l(r)=y_l(r)/y_l(a), lambda_l^0=y_l'/y_l, sigma_l^0=1/(r^2 y_l^2). The quantities eta,theta,sigma^0 belong to S_2. Uniform high radial estimates follow either from the normalized positive Hankel bound and j series or the reversed finite sum with its summed exponential-moment remainder. They give y_l comparable to -B_l r^(-l-1), Q_(l+2)/Q_l<3/4 for l>=128, and |lambda_(n+2s)^0-lambda_n^0|<=C(s+1).

For j>=128 define

    G_j^0=(-i)^j[j_j(b)-Q_j j_j(a)]/2,
    f_j^0=(G_j^0-G_(j+2)^0)/DeltaQ_j,
    x_l^0=f_(l-2)^0-f_l^0 (l>=130), zero below130,
    u_l^0=i^l x_l^0 real,
    U_l^0(r)=R_l(r)u_l^0 (l>=130), zero below130,
    D_n^0(r)=(2n+1)/(r^2 y_n(r))
       +2(2n+1)sum_(s>=1)(-1)^s
                      (lambda_(n+2s)^0-lambda_n^0)U_(n+2s)^0,
                                                    n>=130,
    D_n^0=0 below130.                                      (12)

Use U_r,D_r without an act superscript for these comparison entire functions. Keep V_r,T_r ACTUAL. Define C_r^0=Ev[V_r''(-w)D_r(w)-U_r''(w)T_r(-w)]/A_r and Psi_0=C_b^0-Q C_a^0. This is exactly the Psi^0 of complex_order Lemma5/Theorem6 and the Psi_0 of N6.

The exact radial identities, with theta_l(r)=eta_l(a)-eta_l(r), are

    [h_l(r)/h_l(a)]/R_l(r)
      =1-theta_l(r)eta_l(a)/(1+eta_l(a)^2)
                         +i theta_l(r)/(1+eta_l(a)^2),
    sigma_l=sigma_l^0/(1+eta_l(r)^2),
    zeta_l=lambda_l^0-eta_l(r)sigma_l^0/(1+eta_l(r)^2).       (13)

The Wronskian gives eta'=-sigma^0, so (13) is exact algebra, not differentiation of an asymptotic O-term. Rotating (1), z_l=i^l x_l and phi_j=i^j f_j satisfy

    z_l=-phi_(l-2)-phi_l-p_(l-2)z_(l-2)
                            +(t_(l-2)-p_l)z_l+t_lz_(l+2). (14)

The quotients in phi,p,t are analytic in the four small real variables eta_j(a),eta_j(b),eta_(j+2)(a),eta_(j+2)(b), after division of denominators by Q_j. Their constant denominator has modulus at least 1/4. A fixed small complex polydisk therefore gives uniform geometric Taylor remainder bounds, with only polynomial weights and S_1 forcing factors outside. Negating all four variables conjugates each quotient; real Taylor terms have even degree, imaginary terms odd. Consequently

    Re phi-phi^0 in S_5, phi-phi^0 in S_3,
    Re p,Re t in S_4; p,t in S_2.

First (14) gives z-u^0 in S_3 and hence Im z in S_3. A second pass through its real part gives Re z-u^0 in S_5, since Re p times Re z and Im p times Im z have exponents 4+1 and 2+3. Transport (13) proves U^act-U^0 in S_5 and V in S_3.

The full actual commutator is

    T_n=-2n(n-1)sigma_n U_n^act-(2n+1)j_n sigma_n
       +2(2n+1)sum_(s>=1)(-1)^s
         [(zeta_(n+2s)-zeta_n)V_(n+2s)
                    +(sigma_(n+2s)+sigma_n)U_(n+2s)^act],
    D_n^act=2n(n-1)sigma_n V_n+(2n+1)y_n sigma_n
       +2(2n+1)sum_(s>=1)(-1)^s
         [(zeta_(n+2s)-zeta_n)U_(n+2s)^act
                    -(sigma_(n+2s)+sigma_n)V_(n+2s)].       (15)

It follows by differentiating the wall commutator before restriction and applying j_l y_l'-j_l' y_l=1/r^2. Every tail is absolute. In (13), sigma-sigma^0 is S_6 and zeta-lambda^0 is S_4. Subtract (12) from (15); every term is S_5 or better, including the plane difference

    y_n(sigma_n-sigma_n^0)
                =-eta_n^2/[r^2 y_n(1+eta_n^2)] in S_5.

The weighted-tail argument covers factors at both the output and summation indices. Also (15) gives T in S_3. Finite low differences are retained in the constants, not set to zero. Thus the exact actual source difference is

    J_r=Ev[V_r''(-w)(D_r^act-D_r)(w)
                        -(U_r^act-U_r)''(w)T_r(-w)]/A_r,
    H_3=J_b-Q J_a,
    Psi_act-Psi_0=H_3 in E_3.                              (16)

This is the key map. Each product in J_r pairs E_5 with E_3. It does NOT pair an arbitrary E_3 error with a carrier of type gamma_r. Even the earlier weaker E_3 bound for the real differences would suffice. Formula (11) then proves (16) through the full Q.

## 5. Exact first radiation and its distinct mixed error

For complete identification of the explicit source, use j>=128 and define

    N_j=j_j(b)-Q_jj_j(a)+j_(j+2)(b)-Q_(j+2)j_(j+2)(a),
    e_j=Q_(j+2)theta_(j+2)-Q_jtheta_j,
    B_j^forcing=Q_jtheta_jj_j(a)+Q_(j+2)theta_(j+2)j_(j+2)(a),
    phi_j^0=N_j/(2DeltaQ_j),
    phi_j^1=B_j^forcing/(2DeltaQ_j)+N_j e_j/(2DeltaQ_j^2),
    P_j=2kappa_j Q_jtheta_j/DeltaQ_j,
    J_j^op=-2(kappa_(j+2)+1)Q_(j+2)theta_(j+2)/DeltaQ_j.

Here u_l^0=-phi_(l-2)^0-phi_l^0 in high degrees, and

    v_l^1=-phi_(l-2)^1-phi_l^1-P_(l-2)u_(l-2)^0
                     +(J_(l-2)^op-P_l)u_l^0+J_l^op u_(l+2)^0,
                                                   l>=132,
    V_l^[1](r)=R_l(r)[v_l^1+theta_l(r)u_l^0], l>=132.

Both are zero below132. Define, for n>=132,

    T_n^[1]=-2n(n-1)sigma_n^0 U_n^0-(2n+1)j_n sigma_n^0
       +2(2n+1)sum_(s>=1)(-1)^s
        [(lambda_(n+2s)^0-lambda_n^0)V_(n+2s)^[1]
                     +(sigma_(n+2s)^0+sigma_n^0)U_(n+2s)^0],

and zero below132. All factors have the same r. All infinite sums are kept. Write V_r^1,T_r^1 for their entire S_l transforms and

    C_r^1=Ev[(V_r^1)''(-w)D_r(w)-U_r''(w)T_r^1(-w)]/A_r,
    Psi_1=C_b^1-Q C_a^1.                                   (17)

These are exactly N9--N11,N15a,N18, including cutoffs. They match the final explicit_source definition term for term. In particular Q is not replaced by alpha^2 f(alpha w). Nor is Psi_1 replaced by its smaller model M1: the entire explicit N21 residual R1 is part of (17).

Here is the precise remainder proof needed from N1--N22. The first imaginary coefficients of phi,p,t in the uniform expansion used in Section 4 are exactly phi^1,P,J^op above: the normalized numerator of phi is N+i B^forcing to first order, and its denominator is 2(DeltaQ-i e). This fixes the PLUS sign on N e/(2DeltaQ^2). Odd/even Taylor parity gives Im phi-phi^1 in S_7 and Im p-P,Im t-J^op in S_6. Subtract the displayed v^1 from the imaginary part of (14). Its errors have exponents 7, 6+1, 2+5 or 4+3. Thus Im z-v^1 is S_7. Multiplication by the exact transport (13) proves V-V^[1] in S_7; its additional terms have exponents 4+3 or 6+1 or 2+5.

Subtract the first-radiation commutator from (15). Diagonal and sigma-tail errors have exponents 2+5 or 6+1; the zeta correction multiplying V has exponent 4+3; the lambda^0 tail acts on an S_7 difference. The same weighted-tail bound covers all s, and the plane error j(sigma-sigma^0) is S_7. Therefore T-T^[1] is S_7. All finite-head differences remain actual. Let v_r^7=V_r-V_r^1, t_r^7=T_r-T_r^1. Then exactly

    Z_r=Ev[(v_r^7)''(-w)D_r(w)-U_r''(w)t_r^7(-w)]/A_r,
    M_7=Z_b-Q Z_a,
    Psi_0=Psi_1+M_7.                                      (18)

The factors v_r^7,t_r^7 belong to E_7. The PRODUCT M_7 generally does not. The following sharp carrier bound is the one actually required:

    n!|[w^n]M_7|<=C b^n(n+1)^d exp(K n^(1/7)).             (19)

To prove it without type slack, the normalized radial comparison gives |U_l^0|<=C gamma_r^l/(2l-3)!!; (12) gives the same bound with a fixed polynomial weight for D_l^0. In the exact angular formula

    [w^n]F_Z=L_n sum_(s>=0)(n+1/2)_s Z_(n+2s)/s!,
    L_n=(2n-1)!!/n!,

the ratio (n+1/2)_s/(n-1/2)_(2s) is at most (n-1/2)^(-s), s>=1. Polynomial weights cost at most (n+1)^d(2s+1)^d. The remaining exponential series is bounded for high n. Derivatives retain the same base. Thus

    n!|[w^n]U_r''|+n!|[w^n]D_r|
                                <=C(n+1)^d gamma_r^n.     (20)

For B with this coefficient bound and G in E_s, convolution gives

    n!|[w^n]BG|<=C gamma_r^n(n+1)^d
                 sum_(m=0)^n(Kn/gamma_r)^m/(m!)^s
               <=C gamma_r^n(n+1)^d exp(C n^(1/s)).        (21)

The last inequality follows from sum a_m^s<=(sum a_m)^s with a_m=(Kn/gamma_r)^(m/s)/m!, valid for every real s>=1. This includes finite polynomial G multiplied by the carrier.

For a coefficient bound C gamma^n(n+1)^d exp(A n^p), 0<p<1, insert it into (10), use (n+2j)^p<=n^p+(2j)^p and (n+2j+1)^d<=(n+1)^d(2j+1)^d. The whole j sum costs the finite constant

    sum_(j>=0)[gamma^2(1+alpha^2)/10]^j
                           (2j+1)^d exp(A(2j)^p)/j!.

Consequently Q replaces gamma by alpha gamma without increasing p or A. Apply this to (18),(21) with s=7; gamma_b=b and alpha gamma_a=b give (19). There is no epsilon enlargement of b and no truncation. Combining (16) and (18), the final exact source identity is

    BOX: Psi_act=Psi_1+M_7+H_3.                            (22)

## 6. Exterior Borel comparison, including both kinds of finite head

For f=sum f_n w^n define Bf(zeta)=sum n! f_n zeta^(-n-1) where this converges. For H_3 in E_3 the series converges normally on the punctured plane. More explicitly, on |zeta|>=b/2,

    |B H_3(zeta)|<=2C/b sum_(n>=0)(2K/b)^n/(n!)^2
                   <=2C/b exp(2 sqrt(2K/b)).              (23)

Thus H_3 is not an uncontrolled type-b error. It has bounded Borel transform near the relevant nonzero point. Also its normalized coefficients are at most C_* b^n, since sup_n (K/b)^n/(n!)^2 is finite. It could therefore be included in (19), although (23) is sharper.

For the distinct mixed error M_7 satisfying (19), set zeta=b+iy and

    a_y=log(|b+iy|/b)=0.5 log(1+y^2/b^2),

so a_y is positive and comparable to y^2 for small y. Absolute summation gives

    |B M_7(b+iy)|<=C/|b+iy| sum_(n>=0)(n+1)^d
                                           exp(K n^(1/7)-a_y n).

For p=1/7, elementary maximization of Kx^p-a_y x/2 gives a bound C_K a_y^(-1/6). The remaining series sum(n+1)^d exp(-a_y n/2) is O(a_y^(-d-1)), as follows by comparison with its scaled integral. Therefore

    log max(1,|B M_7(b+iy)|)<=C' y^(-1/3)                 (24)

after increasing the constant for the logarithmic factors. This is an independent proof of the error part of B19. Unknown but finite constants from the actual forced head are allowed: for every fixed C', y^(-1/2) dominates C'y^(-1/3) as y decreases to zero.

A finite head of v^7 or t^7 can multiply D_r or U_r'' and make a fixed-order Borel pole at b. It need not be bounded there; for example B(exp(bw))=1/(zeta-b). Equation (24), not a false boundedness assertion, handles ALL those poles and all other mixed terms. By contrast the finite spectral mismatch polynomial in (9) and the entire H_3 have the bounded behavior (23). These two finite-head locations must not be conflated.

Now assume, explicitly and provisionally, the complete-source statement B17:

    B Psi_1(b+iy)=h kappa/(2 sqrt(pi)) delta^(-2)
                 lambda^(7/2) exp(2lambda)(1+O(sqrt(y))),
    delta=iy, lambda=sqrt(-tau/delta), tau=b^3/4,
    h=pi a^4/[b^5(1-c)^2]>0,
    kappa=2[-1/A_b+alpha^(-3)/A_a]/(1-c)<0.                (25)

The square root is in the right half-plane; along y>0 its argument is pi/4. The nonzero coefficient and the relative error imply

    log|B Psi_1(b+iy)|=sqrt(b^3/(2y))+O(log(2/y)).          (26)

This is a hypothesis about the FULL (17), including its R1, not a hypothesis solely about W1 or M1. Its complete proposed native proof is separately supplied. No assertion about the current independent-review result enters (25).

The entire functions in (22) have exponential type at most b, so their Borel series converge on |zeta|>b. For Psi_1 this upper bound follows directly from (20),(21) with s=3 and the full Q bound; (19) handles M_7, and H_3 has type zero. Since |b+iy|>b for y!=0, this path lies in their common original domain of convergence. Linearity is therefore legitimate without crossing a cut or importing analytic continuation. Equations (23),(24),(26) prove

    B(M_7+H_3)(b+iy)/B Psi_1(b+iy) ->0,
    B Psi_act(b+iy)/B Psi_1(b+iy) ->1.                     (27)

In particular B Psi_act is unbounded at this exterior approach to b. If limsup_n |n![w^n]Psi_act|^(1/n)<b, its defining Laurent series would converge normally in a neighborhood of b, a contradiction. The upper bound is b, so that limsup is exactly b. The elementary equivalence with exponential type follows in one direction by exponential-series majorants, and in the other by Cauchy on radius n/T and log n!=n log n-n+O(log n), for every T larger than the type. Psi_act is even, so the same positive limsup is realized along even n.

## 7. QTAIL forces an incompatible order bound

Suppose QTAIL holds. From (3),(6), for every N and every sufficiently large l,

    |dgamma_l|<=C_N l^(-N) a^(l+1)b^l
                                  /[(2l-1)!!(2l+1)!!].   (28)

Indeed |j_l(b)-Q_l j_l(a)|<=C b^l/(2l+1)!!: the second term uses alpha^(l+1)a^l<=C b^l and (3). Divide by the lower |h_l(a)| in (3) and use QTAIL's pointwise consequence. Every rapid weight is retained; (28) is only a necessary implication.

Here is an explicit entire growth consequence with the correct constant. The elementary inequality binom(2l,l)>=4^l/(2l+1) gives

    1/[(2l-1)!!(2l+1)!!]
                              <=(2l+1)/[4^l(l!)^2].      (29)

The Legendre integral bound and Cauchy's derivative estimate on a radius-one circle give, for |z|<=R,

    |P_l'(z)|<=[R+1+sqrt(1+(R+1)^2)]^l=:K_R^l,
    K_R=2R+O(1).

Using N large enough in (28) absorbs the factor 2l+1. Thus

    max_(|z|<=R)|Phi_odd(z)|
        <=C sum_(l>=0)[(ab/4)K_R]^l/(l!)^2
        <=C exp(2 sqrt((ab/4)K_R)).                      (30)

The last estimate follows from binom(2l,l)<=4^l and the even exponential series. The finite polynomial in (9) does not alter the limsup, so QTAIL implies

    limsup_(R->infinity) log max_(|w|=R)|Psi_act(w)|/sqrt(R)
                                                    <=sqrt(2ab). (31)

In particular Psi_act has order at most 1/2 and exponential type zero. Equivalently Cauchy with R proportional to n^2 in (31) gives |n![w^n]Psi_act|^(1/n)->0. Its Borel series then converges normally on every compact subset of zeta!=0 and is bounded near b. Either formulation contradicts (27). Hence, CONDITIONAL ON (25) and the explicit unchanged actual-input dependencies, QTAIL FAILS.

Nothing in this contradiction requires a lower bound on an individual dgamma_l, a numerical saddle, a chosen finite truncation, or a sign for the full sequence. It obtains the needed actual unbounded-degree obstruction from the exact complete source transform.

## 8. Central/overflow and the older mixed-path approximation

For compatibility with the earlier documents, let u_n,v_n,d_n,t_n denote Taylor coefficients of the ACTUAL transformed factors, and put

    J_r(m,q)=m(m-1)v_(r,m)d_(r,q)
                     -(q+2)(q+1)u_(r,q+2)t_(r,m-2),
    M_n(m)=1_(m<=n+2)J_b(m,n+2-m)/A_b
       -(1/A_a)sum_(j>=max(0,ceil((m-n-2)/2)))
                 (n+2j)!/n! Delta_(n,j)J_a(m,n+2j+2-m).

Then [w^n]Psi_act=2 sum_(m>=2)(-1)^m M_n(m) for even n. The central part restricts m<=n+2. Its infinite overflow is E_3: for k=n+2j, q=k+2-m>=0, the factorial/cubic input bounds give

    k!|J_a(m,q)|<=C H^k binom(k+2,m)/(m!)^2.

For m>n+2 replace the last denominator by ((n+3)!)^2 and sum the binomial terms by 2^(k+2). Formula (10) then bounds the overflow coefficient by C K^n/(n!)^3 after a uniformly convergent exponential j sum. The same bound without the m restriction proves absolute reindexing. Therefore Psi_central-Psi_act is E_3, has bounded Borel near b, and inherits the same conditional exact type b. No overflow is silently added a second time in (22).

The older retained-head path construction uses, for each output N, x^[N]_l=x_l below L=floor(N^(1/3)) and a finite recurrence-path expression above L. Its source Psi^[N] retains U^0,D^0 and replaces only V,T by their actual-path approximants. The complete mixed-transfer proof gives

    ||Psi_0-Psi^[N]||_(b+1/N)
          <=C_k exp(-k N^(2/3)log N), 0<k<1/12,
    ||f||_s=sum_m m!|f_m|/s^m.

This is a DIFFERENT approximation identity. The exact equation is Psi_act=Psi^[N]+(Psi_0-Psi^[N])+H_3. It does not insert a new unknown term in (22), whose Psi_1 is independently and explicitly defined by first radiation. The path theorem is not needed to infer the present conditional QTAIL failure. Moreover N varies: one must not treat that sequence of approximants as a single entire error without proof. Positive type alone need not dominate a carrier-b error exp(-k N^(2/3)log N), so we infer no new coefficientwise lower for Psi^[N]. The present Borel argument bypasses that potential wrong arrow by working with one fixed complete Psi_1 and its proved error (22).

## 9. Exact scope of the conditional obstruction

The only new unresolved theorem hypothesis in this composition is the proposed full-source lower (25), with the complete B17 kernel/radial proof needing its own fresh scrutiny. The actual existence certificate, source definitions, filtration and exact maps are supplied as full mathematical dependencies; a future complete fresh exclusion submission must include and review them, not cite earlier status labels. This audit is a composition check and not a new certificate run.

If (25) is established with those dependencies, the specified actual QTAIL fails, and the projected smooth outgoing m=1 second derivative required by the selected affine double-sphere continuation cannot exist. This is narrower than ruling out every local branch: other first derivatives, incidence paths or constructions are not covered. It says nothing about fixed-I3 QTAIL4, arbitrary C-infinity obstacles, either alternative of the original fixed-plane-wave inverse problem, or a physical equal-far-field pair.
