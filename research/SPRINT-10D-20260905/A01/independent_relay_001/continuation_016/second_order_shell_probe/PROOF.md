# Proof of the scoped second-order statements

Status: CANDIDATE awaiting a fresh verifier. The exact implications below do not rely on the numerical tables. They do not assert existence or nonexistence of the original equal-far-field pair.

## 1. Geometric expansion and outgoing normalization

All coordinates are dimensionless, k=1. Let alpha,beta be consecutive first and second positive j_1 zeros. On a sphere r=r_i, U_0=0 and partial_r U_0=q_i s exp(i phi). The radial l=1 equation is

    j_1''+2 j_1'/r+(1-2/r^2)j_1=0.

Consequently partial_r^2 U_0=-2q_i s exp(i phi)/r_i on that sphere. Expanding U_epsilon at r_i+epsilon H_i+epsilon^2 K_i gives, in orders epsilon and epsilon^2,

    W_i+H_i partial_r U_0=0,
    V_i+H_i partial_r W_i+K_i partial_r U_0
                         +(H_i^2/2)partial_r^2 U_0=0.

This proves the two Taylor equations and the displayed G_i. There is no hidden factorial: the coefficients in the chosen expansions multiply epsilon^2 directly. Since the incidence is affine in epsilon, its second coefficient is zero. Thus an actual family's second coefficient V has no incoming component. The asserted smooth parameter dependence is needed here; no existence of such a family is inferred from a formal solution.

For any quantity Z let Z_1(t)=(2pi)^(-1) integral_0^(2pi) Z(t,phi) exp(-i phi) dphi. Multiplying the second Taylor equation by exp(-i phi) shows that its imaginary part vanishes pointwise because q_i,s,K_i are real. Averaging gives Im V_1=-Im G_{i,1}. This is only one necessary part of the real-height equation. Noncentral azimuthal equations and smooth division at the poles still have to hold.

Fix h_l=j_l+i y_l, the outgoing spherical Hankel function, and P_l^1=-s P_l'. Separation of the outgoing Helmholtz field gives V_1(r,t)=sum_{l>=1} v_l h_l(r)P_l^1(t). For a smooth trace at r=alpha these coefficients have rapid angular decay, and the trace and projections can be taken termwise. Legendre orthogonality and its differential equation give

    integral (1-t^2)P_l'P_m' dt
      =l(l+1) integral P_l P_m dt
      =2l(l+1)/(2l+1) if l=m, and zero otherwise.

Write this positive diagonal norm as N_l. Projecting Im V_1=-Im G_{i,1} gives Im(v_l h_l(r_i))=b_{i,l}. Since j_l,y_l are real at real radii, Im(v_l h_l)=y_l Re v_l+j_l Im v_l. This is exactly the real matrix in STATEMENT.md.

## 2. Nonresonant degrees and the l=1 equation

The Wronskian j_l y_l'-j_l' y_l=1/r^2 follows either from the radial ODE and the l=0 normalization or the explicit Hankel formula. It implies that j_l,y_l are independent and h_l has no positive real zero. At a j_1 zero,

    y_1(r_i)=-1/(r_i^2 q_i),   q_i!=0.

The l=1 matrix therefore has rank one; the compatibility b_alpha,1/y_1(alpha)=b_beta,1/y_1(beta) is precisely the oriented r_i^2 q_i b_i,1 identity in the statement. When it holds, Re v_1 is fixed and Im v_1 is free in this central equation. Dividing a tiny rounded numerical determinant at l=1 would be invalid; the code does not do so.

For completeness, D_l cannot vanish for l>=2. Put z=r j_1(r). It has no zero in (alpha,beta) and solves

    -z''+2z/r^2=z,  z(alpha)=z(beta)=0.

For a compactly supported test f, integration by parts gives

    integral [|f'|^2+(2/r^2-1)|f|^2] dr
        =integral z^2 |(f/z)'|^2 dr >=0.

By density the left side is nonnegative for every f in H_0^1(alpha,beta). For l>=2, increasing the potential adds

    [l(l+1)-2] integral |f|^2/r^2 dr
        >=[l(l+1)-2]/beta^2 integral |f|^2 dr.

Hence no nonzero l>=2 radial solution of eigenvalue 1 can have both zero endpoint values. If D_l vanished, independence of j_l,y_l would produce just such a solution r(A j_l+B y_l), a contradiction. This also explains why modal inversion at l>=2 is mathematically legitimate, although its numerical conditioning becomes severe.

## 3. The l=1 compatibility is automatic for an exact first derivative

This argument does not need the restricted m=0,1,2 ansatz or outgoing radiation. It holds for any smooth Helmholtz W on the closed shell that satisfies W_i=-q_i s exp(i phi)H_i with real H_i.

Because the Helmholtz equation has real coefficients,

    div Im(conjugate(W) grad W)=0.

The divergence theorem, with the minus radial normal on the shell's inner boundary, gives

    0=beta^2 integral_S2 Im(conjugate(W) W_r)(beta)
       -alpha^2 integral_S2 Im(conjugate(W) W_r)(alpha).

On each wall, substitute W=-q_i s exp(i phi)H_i. The term subtracted in G_i is a real multiple of exp(i phi), so

    Im(conjugate(W)W_r)=-q_i s Im(exp(-i phi)G_i).

Its spherical integral is -2pi q_i integral s Im G_{i,1} dt. By P_1^1=-s and N_1=4/3,

    b_{i,1}=(3/4) integral s Im G_{i,1} dt.

The two boundary fluxes are therefore -8pi q_i b_{i,1}/3. The oriented flux identity gives exactly beta^2 q_beta b_beta,1-alpha^2 q_alpha b_alpha,1=0. Thus this resonant compatibility cannot be promoted into an independent obstruction against a genuine smooth first derivative.

## 4. Central forcing for the selected ansatz and its finite defect

Write W=W_0+W_1 exp(i phi)+W_2 exp(2i phi), with W_1=-j_1 s. Let E=sum e_l h_l P_l'', E_rad=sum e_l h_l'P_l'', W_2=s^2 E, and W_r2=s^2 E_rad. The first-order boundary matching W_0=conjugate(W_2)=s^2 conjugate(E) leads to

    H_-= -s conjugate(E)/q_i,
    H=H_- exp(-i phi)+conjugate(H_-) exp(i phi).

For finite E this is smooth at both poles: s exp(plus/minus i phi) is the smooth coordinate x plus/minus i y on the unit sphere, while E is a polynomial in t. For infinite series, the assertion requires the corresponding smooth coefficient convergence; it is not licensed merely by matching finitely many degrees.

The central coefficient of H W_r is

    H_- W_r2+conjugate(H_-)W_r0
       =-s/q_i [s^2 conjugate(E)E_rad+E W_r0].

The W_r1 term contributes only azimuthal modes 0 and 2 and hence does not enter this expression. The central coefficient of H^2 q_i s exp(i phi)/r_i is 2s^3 |E|^2/(q_i r_i), which is real. Taking -Im G_1/s proves the stated F formula. Since -Im G_1=s F and P_l^1=-s P_l', projection gives b_l=-N_l^(-1) integral s^2 F P_l' dt, including its minus sign.

For any finite approximation define delta=W_0-s^2 conjugate(E). The azimuthal average of the boundary current is

    C_i:=integral Im(conjugate(W_0)W_r0+conjugate(W_2)W_r2) dt
        =q_i integral s^2 F_i dt
           +integral Im(conjugate(delta_i)W_r0) dt
        =-(4/3)q_i b_{i,1}+D_i,

where D_i is the latter defect integral. W_1 contributes zero radial current, since its radial factor is real, so the full shell current identity still yields beta^2 C_beta-alpha^2 C_alpha=0. Rearrangement proves

    beta^2 q_beta b_beta,1-alpha^2 q_alpha b_alpha,1
        =(3/4)(beta^2 D_beta-alpha^2 D_alpha).

The finite approximation's resonant residual is therefore explained by its actual first-order boundary defect. Small resonant residual alone does not certify small boundary defect or a physical derivative.

## 5. Exact amplification formula and the missing tail bridge

For l>=2 abbreviate j_l(alpha),y_l(alpha),j_l(beta),y_l(beta) as j_a,y_a,j_b,y_b. Solving the real matrix gives

    Re v=(b_a j_b-b_b j_a)/D,
    Im v=(y_a b_b-y_b b_a)/D,
    D=y_a j_b-y_b j_a.

Therefore

    Re(v h_a)=j_a Re v-y_a Im v
      =[(j_a j_b+y_a y_b)b_a-(j_a^2+y_a^2)b_b]/D
      =-|h_a|^2 (b_b-R b_a)/D.

This proves the exact eta formula. Smoothness on the inner sphere makes the spherical harmonic coefficients rapidly decreasing. The squared norm of P_l^1 exp(i phi) is 2pi N_l, which grows only polynomially in l. Repeated integration by parts with the spherical Laplacian then implies that v_l h_l(alpha), and hence A_l eta_l in absolute value, decays faster than every inverse power. There is no assertion here that eta fails that requirement for the genuine unknown infinite solution.

For an approximation eta_N=b_b,N-R b_a,N, the triangle inequality gives

    |eta| >= (|eta_N|-epsilon_b-|R|epsilon_a)_+.

Multiplication by A proves the conditional trace lower bound. With ||F-F_N||_infinity<=e, weighted Cauchy-Schwarz gives

    |b_l-b_l,N|
       <=N_l^(-1) e integral (1-t^2)|P_l'| dt
       <=e sqrt[(integral (1-t^2)dt)/N_l]
       =e sqrt[2(2l+1)/(3l(l+1))].

Here is an explicit route from first-order tails to such an e. Suppose, on either fixed wall,

    ||E-E_N||_infinity<=a_E,
    ||E_rad-E_rad,N||_infinity<=a_R,
    ||W_r0-W_r0,N||_infinity<=a_0.

Let M_E=||E_N||_infinity, M_R=||E_rad,N||_infinity, M_0=||W_r0,N||_infinity. Subtract the two quadratic expressions for F and use 0<=1-t^2<=1. The product identity (E_N+delta_E)(R_N+delta_R)-E_N R_N, also with conjugation on the first factor, yields

    ||F-F_N||_infinity
       <= [a_E(M_R+M_0)+(M_E+a_E)(a_R+a_0)]/|q_i|.

This bound is valid for actual uniform errors in the exciting polynomial factors and normal derivatives. A small L2 Dirichlet mismatch cannot replace a_E,a_R,a_0, and no normal-derivative error has been inferred from a trace residual in this package. If these errors and the finite eta_N arithmetic were enclosed rigorously, the displayed lower bound would transfer one finite computation to the whole physical derivative. To refute smoothness, one would additionally need control for an unbounded sequence l, not only a large finite number of modes. Both requirements remain open.

## 6. Exact identities used for the finite projection

The code uses rational Legendre coefficients. The identity

    U_l(t):=(1-t^2)P_l'(t)=l(l+1)/(2l+1)[P_{l-1}(t)-P_{l+1}(t)]

is checked independently against exact polynomial differentiation in every required degree. Rodrigues' formula and integration by parts give

    integral t^m P_n(t) dt = 0, if m<n or m-n is odd;
    integral t^m P_n(t) dt = 2 m!/[(m-n)!!(m+n+1)!!], otherwise.

Thus the polynomial part of integral U_l F is projected with exact rational monomial moments before Decimal coefficients are inserted. For the plane part write

    W_r0=it exp(irt)+S_r(t),
    Q(t)=(1-t^2)conjugate(E)E_rad+E S_r.

The real polynomial contribution is Im integral U_l Q, and the plane contribution is Im[i integral U_l t E exp(irt)]. Exponential moments are computed by the absolutely convergent Taylor formula

    I_m(r)=integral t^m exp(irt)dt
          =sum_(n>=0,m+n even) (ir)^n/n! *2/(m+n+1).

Uniform absolute convergence on [-1,1] justifies integration termwise. An independently evaluated integration-by-parts recurrence,

    I_0=2 sin(r)/r,
    I_m=[exp(ir)-(-1)^m exp(-ir)]/(ir)-m I_(m-1)/(ir),

checks the result but is not used as the primary numerical method because it amplifies roundoff at high m. A second independent audit expands the polynomial U_l t E in ordinary Legendre polynomials by exact rational moments and then uses integral exp(irt)P_n=2 i^n j_n(r). It agrees numerically with the monomial-Taylor projection, with maximum discrepancy about 2.14e-603 in the selected 640-digit checks. These agreements check implementation; they are not interval error bounds.

The normal derivatives in the code use h_0'=-h_1 and h_l'=h_(l-1)-(l+1)h_l/r for l>=1. These follow directly from the normalized spherical Bessel recurrences. The original 480-digit free-tail source is not otherwise altered: its exposed copy adds two raw-array return values. Every e_l,c_l from each run is retained in the output, including the two free tail entries.

## 7. Scope of the actual numerical evidence

The runs at N=16,24,32,36 solve only the original finite first-order equations through degree N. Their real heights are constructed from E, so they are smooth finite polynomials, but the complete plane trace is not matched. The first-order normalized inner L2 mismatch decreases from about 4.49 at N16 to 8.62e-11 at N36. This is not an inverse estimate for the missing infinite system.

At fixed degrees 12,16,20,24, the inner second-order outgoing trace magnitudes at N36 are approximately 9.8994e4, 3.1483e9, 3.5751e14, 2.6742e19. Their relative changes from N32 are respectively 1.19e-9, 2.24e-8, 3.17e-7, 2.50e-7. Degree 32 gives about 5.4128e29 with relative change 1.21e-4. Degree 36 changes by about 5%, and degree 40 and higher are not stabilized by this comparison. All degrees are retained in the raw files, including those unstable values; the latter are not evidence of an infinite obstruction.

Repeating N36 at 640 digits yields agreement in all 79 degrees l=2..80 at the 45-decimal scientific output precision in rhs, v, both complex traces, both trace magnitudes, determinant and condition number. This makes an ordinary floating-point noise explanation of the finite computations implausible, but it does not remove the finite-cutoff modeling error or prove a whole-system lower bound. The stable large coefficients are substantive diagnostics for the candidate first-order sequence, not a proof of nonsmoothness. Other first-order choices or azimuthal components have not been excluded.

No mathematical source beyond the two explicitly bound local native files was consulted for this task. No all_mode files were read, no package was installed, and no solver/verifier session was launched. Fresh verification of these scoped exact implications is still required.
