# B1 continuation03 — the complete second curved third-angle row

AUTHOR-UNVERIFIED. Same Stage08, original T0/account/model; the original
30-minute cutoff is cancelled, with no replacement. No Goal, descendant,
submission or physical construction is used. One DEFAULT-tier symbolic
general-n check through `pharos compute` is recorded below; it is not proof.
The original and continuation01/02 bodies are preserved.

## First saved formulas

Use the complete curved q=3 geometry of continuation01 and R2 continuation02.
Let n in 3N, m=n+3, j=n+6, zeta=sqrt(3)/2, epsilon=cos(3alpha),
sigma_n=cos(n alpha), and N_m=8(m+1)(m+2)/(m zeta). The conjugated actual
jet W=(1-rho)^(1/2)U obeys

    Delta_perp W + sum_(a>=0) Q_a W = 0,
    rho=kappa1 X+kappa2 Y, D=partial_s-tau J,
    J=-Y partial_X+X partial_Y, beta=D rho, gamma=D beta.

The ENTIRE bulk coefficient list needed at the second resonance is

    Q0=D^2+k^2+|kappa|^2/4,
    Q1=2rho D^2+2beta D+|kappa|^2 rho/2+gamma/2,
    Q2=3rho^2 D^2+6rho beta D+3|kappa|^2 rho^2/4
                                      +3rho gamma/2+5beta^2/4,
    Q3=4rho^3 D^2+12rho^2 beta D+|kappa|^2 rho^3
                                      +3rho^2 gamma+5rho beta^2,
    Q4=5rho^4 D^2+20rho^3 beta D+5|kappa|^2 rho^4/4
                                      +5rho^3 gamma+25rho^2 beta^2/2.

All products are ordered differential operators; D differentiates every
coefficient in the operand. The k^2 part is retained in Q0 at every use.
In scalar curvature components,

    beta=(kappa1'-tau*kappa2)X+(kappa2'+tau*kappa1)Y,
    gamma=(kappa1''-tau'*kappa2-2tau*kappa2'-tau^2*kappa1)X
          +(kappa2''+tau'*kappa1+2tau*kappa1'-tau^2*kappa2)Y,
    D^2 Q=Q''-2tau J Q'-tau'J Q+tau^2 J^2 Q.

These identities specify all coefficient derivatives in the displayed
bulk operators; later ordered products differentiate them as written.

Write each fixed wall as

    f_i=b_i t^2+c_i t^3+d_i t^4+u_i t^5+v_i t^6+w_i t^7+O(t^8).

Let A=A_n and let B=A_m be the free harmonic H_m coefficient in W_m,
using the canonical mixed-monomial inverse of Delta_perp defined below.
The degree-j compatibility has the exact form

    L_m B + R_m[A] = 0,
    L_m=P partial_s^2+(P'+2nu_m F)partial_s+C+nu_m F'+g_m H.

The older load is independent of B. Its seventh-wall-jet part is already
explicit, before expanding the rest:

    R_m[A] = epsilon*n*N_m*(w_2-w_1)*A + R_m^[<=6][A].       (S1)

The remainder uses both walls through degree six and all curvature/twist
and k terms. No w_i or derivative of w_i occurs in that remainder. The
coefficient epsilon*n*N_m is nonzero for EVERY n in 3N; it equals

    8epsilon*n*(n+4)*(n+5)/((n+3)*zeta).

For regular P and every periodic adjoint kernel psi_m, the forced row
therefore requires

    epsilon*n*N_m*int psi_m*A*(w_2-w_1)
                         = -int psi_m*R_m^[<=6][A].        (S2)

This is an actual necessary old-state/source pairing, not a homogeneous
replacement for B. The complete finite load and its quantitative comparison
are expanded below. No sign or nonvanishing of the displayed pairing
is inferred from general CB geometry.

## 1. Exact scope and the unchanged four coefficients

Fix the original k>0, d and coefficient-one incident plane before choosing
the two complete original Dirichlet obstacles. The geometric scope is an
entire exposed smooth closed transverse loop, with constant common-fluid
angle alpha=pi/3 or 2pi/3. Use arclength s modulo L and the periodic wall
frame of continuation01. Its curvature components are kappa1,kappa2 and
its normal-frame twist is tau. Neither planarity, zero twist, positive
curvature magnitude, analyticity, material nonresonance, nor a matching
condition on either wall is imposed.

The finite-jet calculation below is conditional on the actual common
one-sided jet entrance established as a CANDIDATE in continuation01 and
reconstructed in R2 continuation02. In particular it applies to any
existing real physical phase with least nonidentically zero section
W_n=A H_n, n in 3N. It does not assert existence of a field for prescribed
jets. No equality in hidden fluid or Helmholtz extension into material is
used. Both original phase components and all later free kernels remain.

For self-contained notation, all wall coefficients absorb their factorial
denominators. Write c_alpha=cos(alpha)=-epsilon/2 and

    r1=(c_alpha*b1-b2)/zeta, r2=(b1-c_alpha*b2)/zeta,
    K=-kappa1-2epsilon*zeta*kappa2,
    T=kappa2-2epsilon*zeta*kappa1,
    delta=2(b2-epsilon*b1)/zeta, e=b1+epsilon*b2,
    Lambda=24[(d2-epsilon*d1)-(c2*r2-epsilon*c1*r1)
                                         -(b2^3-epsilon*b1^3)],
    P=K-delta, F=delta'+tau(3T-8e),
    H=Lambda+3zeta[8tau e'-(K+delta)tau^2],
    C=(|kappa|^2 P+P''-delta'')/4-k^2 delta
                              -tau'T/4+4tau e'+(delta-9K/4)tau^2.

For every p in 3N set nu_p=p+3/2, g_p=(p+1)(p+2)/(3zeta), and

    L_p=P partial_s^2+(P'+2nu_p F)partial_s+C+nu_p F'+g_p H. (1.1)

These are exactly the unchanged curved coefficients, not a new model.
Here r1,r2 always mean the quadratic-wall combinations just defined;
v_i in a wall coefficient means the sixth coefficient, while bold
v_i below denotes a unit tangent ray.

## 2. Every bulk and wall coefficient through the required order

Let bold v1=(1,0), bold v2=(c_alpha,zeta), and bold w_i their positive
ninety-degree rotations. Let E_i evaluate a polynomial at bold v_i and
let partial_i=bold w_i dot grad_perp. The wall-shift functionals are

    B_i,1 Q=E_i[b_i partial_i Q],
    B_i,2 Q=E_i[(c_i partial_i+b_i^2 partial_i^2/2)Q],
    B_i,3 Q=E_i[(d_i partial_i+b_i c_i partial_i^2
                                      +b_i^3 partial_i^3/6)Q],
    B_i,4 Q=E_i[(u_i partial_i+(b_i d_i+c_i^2/2)partial_i^2
                   +b_i^2 c_i partial_i^3/2+b_i^4 partial_i^4/24)Q],
    B_i,5 Q=E_i[(v_i partial_i+(b_i u_i+c_i d_i)partial_i^2
             +(b_i^2 d_i+b_i c_i^2)partial_i^3/2
                  +b_i^3 c_i partial_i^4/6+b_i^5 partial_i^5/120)Q],
    B_i,6 Q=E_i[(w_i partial_i+(b_i v_i+c_i u_i+d_i^2/2)partial_i^2
             +(b_i^2 u_i/2+b_i c_i d_i+c_i^3/6)partial_i^3
             +(b_i^3 d_i/6+b_i^2 c_i^2/4)partial_i^4
                 +b_i^4 c_i partial_i^5/24+b_i^6 partial_i^6/720)Q]. (2.1)

The scalar w_i in the last line is the seventh wall coefficient, not the
bold vector. Derivatives of order above a polynomial's degree are zero.
Thus these formulas apply without exceptions also when n=3.

To derive (2.1), a homogeneous degree-l polynomial obeys

    Q(t bold v_i+f_i(t)bold w_i)
       =sum_(a=0)^l t^(l-a) f_i(t)^a E_i(partial_i^a Q)/a!.

Collect the six possible excess degrees. For example the coefficients
of excess six in (f_i/t)^2/2!, (f_i/t)^3/3!, and (f_i/t)^4/4! are
respectively b_i v_i+c_i u_i+d_i^2/2,
b_i^2 u_i/2+b_i c_i d_i+c_i^3/6, and
b_i^3 d_i/6+b_i^2 c_i^2/4. This proves every entry of the table.

The bulk list at the beginning follows by expanding the EXACT conjugated
operator

    Delta_perp+D((1-rho)^(-2)D)+k^2
       +|kappa|^2/[4(1-rho)^2]+gamma/[2(1-rho)^3]
                                      +5beta^2/[4(1-rho)^4].

Its homogeneous degree-a part after Delta_perp is, with terms of negative
rho-power omitted rather than evaluated,

    Q_a=(a+1)rho^a D^2+a(a+1)rho^(a-1)beta D
       +(a+1)|kappa|^2 rho^a/4+a(a+1)rho^(a-1)gamma/4
       +5a(a-1)(a+1)rho^(a-2)beta^2/24+k^2*1_(a=0).       (2.2)

Indeed D rho=beta, so differentiating (1-rho)^(-2) gives
2beta(1-rho)^(-3). Formula (2.2) gives exactly Q0,...,Q4 printed above.
In particular both gamma=D^2 rho and beta^2 now enter the actual load.
No derivative of curvature, wall coefficients or twist is frozen under
an ordered composition. The full k terms can generate k^4 and k^6 in
successive Q0 compositions; (2.2) does not remove them.

Degree n+6 uses PDE coefficients only through Q4 and wall coefficients
only through B_i,6. Higher jets cannot enter, since every wall shift raises
normal degree and every PDE inversion raises it by two.

## 3. An explicit complete older load, with no unknown lower sections

This section fixes the normalization of the resonant harmonic coefficient.
Put z=X+iY, bar_z=X-iY as independent polynomial variables. For a
homogeneous polynomial f=sum_(a+b=j-2) f_ab z^a bar_z^b define

    I_j f=sum_(a+b=j-2) f_ab z^(a+1)bar_z^(b+1)/[4(a+1)(b+1)]. (3.1)

Then Delta_perp I_j f=f, and I_j f has no pure z^j or bar_z^j part.
This is an explicit finite algebraic inverse, valid on real polynomials
by conjugation symmetry. Put C_j=Re z^j, H_j=Im z^j. For sin(j alpha)!=0
define the linear reconstruction

    S_j(f,g1,g2)=I_j f+(g1-E1 I_j f)C_j
       +[g2-E2 I_j f-cos(j alpha)(g1-E1 I_j f)]H_j/sin(j alpha). (3.2)

At a resonant j use instead

    S_j^0(f,g1,g2)=I_j f+(g1-E1 I_j f)C_j.               (3.3)

It satisfies the second ray precisely when the scalar compatibility
holds; the missing H_j coefficient is free and is kept separately.
No inverse of a periodic amplitude operator appears in (3.1)--(3.3).

Here is the complete five-section substitution for the older state.
Every symbol on the right is a displayed differential expression in A,
not an additional input. Let Y0=A H_n and

    f1=0,
    g_i1=-B_i,1 Y0,
    Y1=S_(n+1)(f1,g_11,g_21);

    f2=-Q0 Y0,
    g_i2=-B_i,1 Y1-B_i,2 Y0,
    Y2=S_(n+2)(f2,g_12,g_22);

    f3=-Q0 Y1-Q1 Y0,
    g_i3=-B_i,1 Y2-B_i,2 Y1-B_i,3 Y0,
    Y3=S_m^0(f3,g_13,g_23);

    f4=-Q0 Y2-Q1 Y1-Q2 Y0,
    g_i4=-B_i,1 Y3-B_i,2 Y2-B_i,3 Y1-B_i,4 Y0,
    Y4=S_(n+4)(f4,g_14,g_24);

    f5=-Q0 Y3-Q1 Y2-Q2 Y1-Q3 Y0,
    g_i5=-B_i,1 Y4-B_i,2 Y3-B_i,3 Y2-B_i,4 Y1-B_i,5 Y0,
    Y5=S_(n+5)(f5,g_15,g_25).                           (3.4)

The row for Y3 is compatible because L_n A=0 for the ACTUAL leading
amplitude. It is not assumed compatible for arbitrary off-equation A.
The formulas still define a differential operator on arbitrary A, which
is useful for recording the whole old load before imposing L_n A=0.

To spell out the actual free data, put B=A_m. Then

    W_(n+r)=Y_r (r=0,1,2),
    W_m=Y3+B H_m,
    W_(m+1)=Y4+B S_m,
    W_(m+2)=Y5+Z_m[B].                                 (3.5)

Here S_m and Z_m[B] are the ENTIRE first two corrections at origin m:

    S_p=-p b1 C_(p+1)+p r1 H_(p+1),
    J_p[B]=B''+(k^2+|kappa|^2/4-p^2 tau^2)B,
    Zp[B]=p(2tau B'+tau'B),
    t_i,p=-p c_i-p(p+1)b_i r_i,
    T1,p=-epsilon(t_2,p+t_1,p/2)/zeta,
    T_p=t_1,p C_(p+2)+T1,p H_(p+2),
    E_p=(X^2+Y^2)C_p-C_(p+2)+2epsilon*zeta H_(p+2),
    Z_p[B]=-J_p[B](X^2+Y^2)H_p/[4(p+1)]
                              +B T_p+Zp[B]E_p/[4(p+1)]. (3.6)

The two notations Zp and Z_p distinguish the scalar twist term and the
whole polynomial. Equation (3.5) is linear superposition of finite
coefficient equations, not a claim that a new physical field exists for
an arbitrary B. Its B-dependent parts use the full original geometry.

Define the degree-j trace functional

    D_m Q=E2 Q/sigma_m-epsilon E1 Q,
    sigma_m=epsilon*sigma_n.

Put

    f6^old=-Q0 Y4-Q1 Y3-Q2 Y2-Q3 Y1-Q4 Y0,
    c_i6=B_i,1 Y5+B_i,2 Y4+B_i,3 Y3
                              +B_i,4 Y2+B_i,5 Y1+B_i,6 Y0.

The ENTIRE normalized older load is the finite explicit expression

    R_m[A]=N_m{D_m I_j f6^old+c_26/sigma_m-epsilon*c_16}. (3.7)

Equations (2.1), (2.2), and all five lines of (3.4) are the expansion of
every term in (3.7). In particular no placeholder for an unspecified
lower PDE, lower wall composition, or inherited amplitude occurs.

There is also a nonrecursive finite-composition form. For 0<=l<r<=5 let

    f_(r,l)=-Q_(r-l-2) for r-l>=2, and 0 otherwise,
    K_(r,l)Q=S_(n+r)(f_(r,l)Q,-B_1,r-l Q,-B_2,r-l Q),

using S^0 only for r=3. For r>=1 define

    Ecal_r=sum_(0=i0<i1<...<it=r)
                  K_(r,i_(t-1)) ... K_(i1,0), Ecal_0=Id. (3.8)

The sum has exactly 2^(r-1) terms: Ecal_1=K_10;
Ecal_2=K_20+K_21 K_10;
Ecal_3=K_30+K_31 K_10+K_32 K_20+K_32 K_21 K_10.
Let

    T_l Q=N_m{D_m I_j[-Q_(4-l)Q]
                       +(B_2,6-l Q)/sigma_m-epsilon B_1,6-l Q},

where the bulk term is zero for l=5. Then the complete load is

    R_m[A]=sum_(l=0)^5 T_l Ecal_l(H_n A).               (3.9)

There are 1+1+2+4+8+16=32 displayed-rule finite operator paths. This
version contains no recursively unknown polynomial. Every denominator
is either the positive integer in (3.1) or sin((n+r)alpha), r=1,2,4,5,
whose absolute value is zeta. It is a formula for GENERAL n, not a table
of computed examples. Derivatives act on every coefficient to their right.

Substituting (3.5) into the degree-j compatibility yields

    L_m B=-R_m[A].                                     (3.10)

To check the normalization, the B-dependent part is exactly the first
q=3 calculation at origin m, with the same P,F,C,H and N_m. That full
first-row derivation is printed in continuation01 Sections 2--4 and
R2 continuation02 Sections 3--5; no planar accepted statement is being
used as a curved substitute. Once (3.10) holds, the cosine correction in
W_j is fixed and the entire smooth coefficient of H_j remains free.
Later equations constrain that new datum. It has not been set to zero.

All sections in (3.4) have finite differential order at most r, and (3.7)
has order at most six. This upper bound suffices below; no claim that its
sixth coefficient is nonzero is made. If scalar coefficient functions
are desired, replace D in the displayed ordered operations by
partial_s+xi-tau J, start with H_n instead of A H_n, and collect powers
of xi. First compute beta, gamma and every geometric coefficient with
the ORIGINAL D: xi shifts only the differential action on operands,
never those coefficient definitions. The result is the exact normal
symbol sum_(a=0)^6 r_a(s;n)xi^a.
This is a finite coefficient formula for the entire scalar operator,
including all product-rule derivatives, not an asymptotic prescription.

## 4. Expanded fifth, sixth and seventh wall-jet contributions

The preceding load can be split further without changing either actual
wall. Denote by R_m^[4] the subpolynomial of (3.7) containing only b_i,c_i,d_i
among wall jets. This is an algebraic grouping: compute (2.1)--(3.9) with
the u_i,v_i,w_i entries omitted, and then ADD all the contributions below.
No actual lower coefficient or physical wall is reset in the final sum.

Put

    Delta u=u2-u1, Sigma u=u2+u1,
    s1=-epsilon(u2+u1/2)/zeta, s2=epsilon(u1+u2/2)/zeta,
    V0=k^2+|kappa|^2/4,
    Gamma_n=epsilon*n*N_m=8epsilon*n(n+4)(n+5)/[(n+3)zeta].

Define the explicit second-order operator U_n=a_u partial_s^2+b_u partial_s+c_u:

    a_u=-Delta u/[(n+1)(n+5)],
    b_u=(Delta u)'/[2(n+5)]
               -2epsilon*zeta(n+3)tau*Sigma u/[(n+1)(n+5)],
    c_u=(Delta u)''/[4(n+5)]
       -[V0+(n^2+6n+4)tau^2]Delta u/[(n+1)(n+5)]
       +epsilon*zeta(n+4)tau*(Sigma u)'/(n+5)
       -epsilon*zeta(n+3)tau'*Sigma u/[(n+1)(n+5)]
       +2(c2*s2-c1*s1)+12(b1*r1*s1-b2*r2*s2).            (4.1)

Then the complete high-wall-jet expansion is

    R_m[A]=R_m^[4][A]+Gamma_n{
          U_n A+[w2-w1-4(v2*r2-v1*r1)]A}.              (4.2)

Thus fifth wall jets do carry longitudinal derivatives and k^2; sixth
jets enter a specific quadratic/sixth combination; seventh jets enter
the unweighted difference w2-w1. In particular none of these terms may
be inferred from P,F,C,H, which use only wall jets through degree four.
The full lower polynomial R_m^[4] is the complete 32-path expression
just specified, including every d_i, curvature/twist derivative and all
k terms. Formula (4.2) is exact, not its leading-degree approximation.

### Direct derivation of the high-jet expansion

No product containing two of u_i,v_i,w_i can reach excess degree six:
their first excess degrees are four, five, six. Thus all their
contributions are linear and can be isolated by superposition.

The seventh coefficient only occurs in B_i,6 Y0, where its value is
n*sigma_i*w_i*A, sigma1=1, sigma2=sigma_n. Equation (3.7) gives exactly
Gamma_n(w2-w1)A. This proves both its sign and its nonzero general-n
coefficient without using a large symbolic expansion.

For the sixth coefficient, Y5 has a harmonic contribution of degree n+5
with values -n*sigma_i*v_i*A. For any pair x1,x2 define

    r1(x)=(c_alpha*x1-x2)/zeta,
    r2(x)=(x1-c_alpha*x2)/zeta.

The two normal derivatives of that harmonic contribution, divided by
sigma_i, are -n(n+5)r_i(v)A. The only other surviving sixth-jet term is
v_i partial_i Y1, whose corresponding derivative is n(n+1)r_i A.
The candidate b_i v_i partial_i^2 Y0 vanishes on each ray. Hence the
sixth contribution divided by Gamma_n is

    -(n+5)[b2*r2(v)-b1*r1(v)]A
                         +(n+1)[v2*r2-v1*r1]A.

Both brackets equal v2*r2-v1*r1 by expansion. Their difference is
exactly -4(v2*r2-v1*r1)A, not an estimate.

For the fifth coefficient put N=n+4, M=n+5. Its contribution to Y4 is
the harmonic polynomial V4 with values -n*sigma_i*u_i*A. Its derivatives
are

    partial_i V4/sigma_i=nN s_i A,
    partial_i^2 V4/sigma_i=nN(N-1)u_i A.

The contribution V5 to Y5 is harmonic with values -n*sigma_i*h_i*A,
where h_i=N b_i s_i+(n+1)u_i r_i. Therefore

    partial_i V5/sigma_i=-nM r_i(h)A.

The old Y2 normal derivative, including its twist correction, is

    partial_i Y2/sigma_i=-n J_A/[4(n+1)]+(n+2)T_i A
                        +sign_i*epsilon*zeta(n+2)Z_A/[2(n+1)],
    J_A=A''+(V0-n^2 tau^2)A, Z_A=n(2tau A'+tau'A),
    t_i=-n c_i-n(n+1)b_i r_i,
    T1=-epsilon(t2+t1/2)/zeta, T2=epsilon(t1+t2/2)/zeta,
    sign1=1, sign2=-1.

Consequently the ENTIRE fifth-jet wall difference c_26/sigma_n-c_16,
divided by n, is

    -M[b2*r2(h)-b1*r1(h)]A+N(c2*s2-c1*s1)A
    +(n+1)M(b2^2*u2-b1^2*u1)A
    -Delta u*J_A/[4(n+1)]+(n+2)(u2*T2-u1*T1)A/n
                    -epsilon*zeta(n+2)Sigma u*Z_A/[2n(n+1)]. (4.3)

Here the b_i^2 u_i coefficient before division by n is
n[N(N-1)+2n(n+1)-(n-1)(n-2)]/2=n(n+1)(n+5).
This accounts for the second shift of V4, second shift of Y1, and third
shift of Y0. The c_i u_i partial_i^2 Y0 term is zero and no other
fifth-jet composition can occur.

The sole fifth-jet bulk contribution is -Q0 V4. Its canonical inverse
is -(X^2+Y^2)Q0 V4/[4M], since Q0 preserves harmonic degree N.
The trace identities are

    D_m V4=-epsilon*n*Delta u*A,
    D_m J V4=2nN*zeta*Sigma u*A.

Its contribution divided by Gamma_n is therefore

    [(Delta u*A)''+(V0-N^2 tau^2)Delta u*A]/(4M)
             +epsilon*N*zeta[2tau(Sigma u*A)'+tau'Sigma u*A]/(2M). (4.4)

Adding (4.3) and (4.4) gives (4.1). To check the large cancellations
without a computation oracle, put

    X=u1(r1^2-b1^2)-u2(r2^2-b2^2),
    Y=b1*r1*s1-b2*r2*s2.

Expansion using c_alpha=-epsilon/2, zeta^2=3/4 gives Y=-X/2.
Also b2*r2(h)-b1*r1(h)=-r1*h1+r2*h2 and
u2*T2-u1*T1=-s1*t1+s2*t2. Substituting these identities into the
algebraic part of (4.3) reduces it exactly to
2(c2*s2-c1*s1)+12Y. In the derivative terms the A'' coefficient is
1/[4(n+5)]-1/[4(n+1)]=-1/[(n+1)(n+5)]; the twist A' coefficient uses
(n+4)/(n+5)-(n+2)/(n+1)=-2(n+3)/[(n+1)(n+5)]. The tau^2 numerator is
n^2(n+5)-(n+4)^2(n+1)=-4(n^2+6n+4). These identities yield every
coefficient in (4.1), including the derivatives of u_i and tau.

A DEFAULT-tier `pharos compute` check in
computation/B1_continuation03_highjet_check.py verifies these polynomial
identities with symbolic general n for BOTH epsilon signs. It does not
prove the PDE/physical entrance or native acceptance. The first run
encountered an unevaluated symbolic `0*sqrt(3)` in its equality assertion;
after exact simplification was added, the same check passed. No numerical
degree table, root search, or heavy-tier computation was performed.

## 5. Exact periodic adjoint, its real multiplier, and retained kernels

Assume ONLY in this section and Sections 6--8 that P is nowhere zero.
Its sign is then constant. No assumption on drift, potential signs, or
kernel dimension is made until explicitly stated. The formal adjoint on
the periodic real pairing is

    L_m^* psi=P psi''+(P'-2nu_m F)psi'
                               +(C-nu_m F'+g_m H)psi.    (5.1)

Direct differentiation gives the exact Green identity

    psi L_m B-B L_m^*psi
       =[P(psi B'-psi'B)+2nu_m F psi B]'.                (5.2)

All functions and their derivatives in (5.2) are smooth on the whole
circle. Hence the ENTIRE row (3.10) has the necessary conditions

    int_0^L psi(s) R_m[A](s) ds=0
                 for EVERY psi in ker_per L_m^*.        (5.3)

This is also sufficient for a smooth periodic B solving this one forced
row. Here is an elementary proof without assuming a spectral inverse.
Write the first-order equation for Y=(B,B') as

    Y'=K_m Y+(0,-R_m[A]/P),
    K_m=[[0,1],[-(C+nu_m F'+g_m H)/P,-(P'+2nu_m F)/P]].

Variation of constants makes periodicity a two-dimensional linear
equation (Id-M_m)Y(0)=a prescribed vector. Such an equation is soluble
if and only if that vector pairs to zero with every left null vector of
Id-M_m. These left null vectors propagate to periodic solutions of
Z'=-K_m^T Z. The identification

    Z=(-P psi'+2nu_m F psi, P psi)

is an isomorphism between those periodic adjoint states and ker_per L_m^*.
Its pairing with (0,-R_m[A]/P) is -psi R_m[A]. This proves both directions
of (5.3). It also proves dim ker_per L_m=dim ker_per L_m^*.
Smooth periodic state values produce all higher periodic derivatives by
the smooth periodic equation. No elliptic Fredholm theorem is needed.

If compatible, the FULL set of solutions is

    B=B_particular+sum_(a=1)^(dim ker_per L_m) c_a B_a,   (5.4)

with arbitrary real constants c_a and every periodic kernel retained.
For complex fields use the complexification. The free H_(n+6) amplitude
from Section 3 is an additional later datum, still unconstrained here.

For explicit endpoint data put

    phi(s)=int_0^s F/P, I=phi(L),
    Q=C/P-F^2/(4P^2)-P''/(2P)+P'^2/(4P^2),
    W=H/P-3zeta F^2/P^2, V_m=Q+g_m W.

The gauge y=sqrt(|P|)exp(nu_m phi)B transforms the HOMOGENEOUS m equation
to y''+V_m y=0 with endpoint multiplier

    (y,y')(L)=exp(nu_m I)(y,y')(0).                     (5.5)

For the adjoint use instead

    psi=exp(nu_m phi)y_minus/sqrt(|P|),
    y_minus''+V_m y_minus=0,
    (y_minus,y_minus')(L)=exp(-nu_m I)(y_minus,y_minus')(0). (5.6)

Both endpoint multipliers are REAL positive. Their derivative conditions
hold because the logarithmic gauge derivatives are periodic. If I!=0
and ker_per L_m is nonzero, the determinant-one Hill monodromy has the
two distinct eigenvalues exp(nu_m I), exp(-nu_m I); hence (5.6) supplies
the unique real adjoint line. If I=0, all periodic Hill kernel solutions
are used; its dimension can be two. Equations (5.5)--(5.6) are never
continued through a zero of P in this argument.

For comparison the INHOMOGENEOUS gauge equation is

    y''+V_m y=-sign(P)*exp(nu_m phi) R_m[A]/sqrt(|P|).    (5.7)

This explicitly retains the old load. Multiplication of (5.7) by
y_minus gives exactly (5.3), up to the constant sign(P). Resetting (5.7)
to the homogeneous equation would erase the result of Section 4.

The obstruction does not depend on the chosen old harmonic splitting.
If a different particular choice replaces Y3 by Y3+h[A]H_m, with a
periodic smooth real linear differential expression h[A], then B is
replaced by B-h[A] and R_m by R_m+L_m h[A]. Equation (5.2) shows

    int psi(R_m+L_m h[A])=int psi R_m.                  (5.8)

Thus a normalization cannot remove the obstructing old state. The
coefficient expansion (4.2) fixes a particular canonical splitting;
the actual pairing (5.3) is invariant under all such lawful changes.

## 6. A quantified comparison of the nonzero old-state term

Let

    R_m^[<=6]=R_m^[4]+Gamma_n[U_n-4(v2*r2-v1*r1)],
    Delta w=w2-w1,
    R_m=Gamma_n*Delta w+R_m^[<=6]                       (6.1)

as scalar operators on A. This remainder has no seventh wall jet or
derivative of one, and includes EVERY term of the original lower state.
All its scalar coefficients are given by the finite formulas (2.1)--(4.2).

There is a useful exact reduction on the actual leading kernel, without
inverting L_n on any complement. Write

    bfrak_n=(P'+2nu_n F)/P,
    cfrak_n=(C+nu_n F'+g_n H)/P,
    A''=-bfrak_n A'-cfrak_n A.

Define real coefficient pairs for a=0,...,6 by

    chi_0=0, eta_0=1; chi_1=1, eta_1=0,
    chi_(a+1)=chi_a'+eta_a-bfrak_n chi_a,
    eta_(a+1)=eta_a'-cfrak_n chi_a.                     (6.2)

Induction by differentiation proves A^(a)=chi_a A'+eta_a A for EVERY
solution of the undivided leading equation (with P now regular).
If R_m^[<=6]=sum_(a=0)^6 r_a partial_s^a, put

    Uold_n=sum_(a=0)^6 r_a chi_a,
    Vold_n=sum_(a=0)^6 r_a eta_a.                       (6.3)

These are exact finite differential expressions in the unchanged
geometry and n, independent of A, B, and w_i. The coefficients r_a can
be extracted from the explicitly prescribed normal symbol in Section 3.
For the fifth-jet contribution alone, (6.3) replaces its coefficients
by b_u-a_u bfrak_n and c_u-a_u cfrak_n, respectively; in particular its
old forcing is not dropped when using L_n A=0.

The complete pairing becomes the explicit actual-source restriction

    Gamma_n int psi*A*Delta w
          =-int psi(Uold_n A'+Vold_n A)
          =-int A[psi Vold_n-(psi Uold_n)'].             (6.4)

Here A is the ORIGINAL leading coefficient, not an arbitrary new source.
In the stated wall orientation the first original unit-normal density
has q1(s,t)=n A(s)t^(n-1)+O(t^n); thus A is precisely its leading source
jet divided by n. The coordinate conjugation has constant term one and
does not change this leading normal derivative. Formula (6.4) imposes a
condition on that actual source and on both fixed original walls.

For a genuinely quantitative comparison use the leading equation in
divergence/skew form,

    L_n A=(P A')'+nu_n(2F A'+F'A)+(C+g_n H)A.

Taking the real part after multiplying by conjugate A and integrating
over the circle yields the exact energy identity

    int P|A'|^2=int(C+g_n H)|A|^2.                     (6.5)

The drift term is nu_n(F|A|^2)' and has zero periodic integral; it was
not assumed zero pointwise. Let sign_P=sign P, p_min=min|P|>0, and set

    Lambda_n=[ ||[sign_P(C+g_n H)]_+||_infty/p_min ]^(1/2).

Then

    ||A'||_2<=Lambda_n||A||_2,
    Lambda_n <=[(||C||_infty+g_n||H||_infty)/p_min]^(1/2). (6.6)

This is at most linear in n for fixed geometry. It requires no sign
assumption on the potential and remains valid for any actual kernel.

For every psi in ker_per L_m^* define the explicit lower-load bound

    Bcal_n(psi)=min{
       Lambda_n||psi Uold_n||_2+||psi Vold_n||_2,
       ||psi Vold_n-(psi Uold_n)'||_2 }.

Cauchy--Schwarz in the two versions of (6.4) gives

    |int psi*A*Delta w|
       <= [(n+3)zeta/(8n(n+4)(n+5))] ||A||_2 Bcal_n(psi). (6.7)

Every constant on the right is specified by finite coefficients and
periodic ODE data; no unknown B or new free resonant constant enters.
The explicit prefactor is O(n^(-2)); no smallness of Bcal_n, which can
grow with n, is claimed. This is a quantified comparison of the exact
nonzero older-state term, not a bound on an isolated principal derivative.

In particular if a fixed normalized a_n in ker_per L_n and a periodic
adjoint psi_m satisfy

    |Gamma_n int psi_m*a_n*Delta w|>Bcal_n(psi_m),
    ||a_n||_2=1,                                      (6.8)

then a_n CANNOT extend through the actual degree-n+6 row. This supplies
an explicit sufficient geometry/source mismatch test. It is often
stronger to evaluate the EXACT quantity

    Tcal_n(psi_m,a_n)=int psi_m R_m[a_n]                (6.9)

directly: nonzero (6.9), even without (6.8), forbids that leading
profile. No sign of psi_m*a_n or of Delta w is inferred from the physical
problem, so (6.7) is not converted into a universal contradiction.

## 7. Two possible origins: the exact new finite obstruction

Let K_p=ker_R,per L_p and K_p^*=ker_R,per L_p^*. For every n in 3N define
the now EXPLICIT linear map

    Theta_n: K_n -> (K_(n+3)^*)^*,
    (Theta_n a)(psi)=Tcal_n(psi,a),
    K_n^[2]=ker Theta_n.                              (7.1)

The map uses the entire expression (3.7)/(4.2), not merely a definition
of an uncomputed source. By Section 5, a_n belongs to K_n^[2] if and
only if its old source permits a smooth periodic A_(n+3) at this second
row. All solutions for that new amplitude are still (5.4). When the
target adjoint kernel is zero, Theta_n=0 and the row gives no obstruction;
this fact is retained, rather than assuming every later degree resonates.

For the original two-real-phase space, the same leading-order filtration
as in continuation01 now injects each degree-n quotient into K_n^[2],
because each actual phase has all the lower sections and a solution of
the second row. Thus the sharpened necessary condition is

    2 <= sum_(n in 3N) dim_R K_n^[2].                 (7.2)

This is a constraint on all actual leading origins. It does not claim
that every element of K_n^[2] extends to an infinite formal series or a
physical exterior field. No full series convergence is needed for (7.2).

For two adjacent possible origins n and m=n+3, if both K_n and K_m are
real lines, take nonzero generators a_n,psi_m. Then

    Tcal_n(psi_m,a_n)!=0  =>  K_n^[2]={0}.             (7.3)

Consequently an original lower phase of degree n and an independent
higher phase of degree n+3 cannot coexist under (7.3). This is the
promised relation between TWO possible phase origins; a per-degree
dimension-one statement alone could not give it. If the next surviving
origin is at n+6 or higher while K_(n+3)=0, the present row can always
solve for B and no such cross-degree exclusion follows. The next forced
row and its fully propagated source remain necessary in that case.

For higher-dimensional K_n or K_m, use the full matrix of pairings in
(7.1); its rank subtracts from dim K_n. Neither a particular adjoint
generator nor a single free resonant line is arbitrarily discarded.

There is an explicitly NONVACUOUS geometric restriction when these two
kernels are lines. Normalize their generators using only the regular
ODE coefficients, which depend on wall jets through degree four. The
actual pair must obey

    int (psi_m*a_n)(w2-w1)
             =-Gamma_n^(-1) int psi_m R_m^[<=6][a_n].    (7.4)

The right side is determined by the curve, twist, fixed k, and wall jets
through degree SIX. The weight psi_m*a_n is not identically zero: a
nonzero regular ODE solution cannot vanish on an open interval by initial
value uniqueness. Choose an interval on which a_n is nonzero; psi_m is
nonzero at some point there and thus their product is nonzero on a smaller
interval. Consequently the left side is a nonzero linear functional of
the seventh-jet difference. For example its pairing with the purely
mathematical test function chi*psi_m*a_n, where chi is nonnegative and
supported in that interval, is strictly positive. This tests a coefficient
functional, not a new wall, physical field, illumination, or measurement.

Thus for fixed lower jet data the TWO-origin requirement is a genuine
affine hyperplane condition on the actual seventh-jet difference; it is
not an identity forced by L_n a_n=0 and L_m^*psi_m=0 alone. No geometric
realization or deformation is asserted. The ACTUAL walls must still be
tested in (7.4), and they may satisfy it exactly. This is the precise
new geometry restriction; it is not a universal exclusion.

## 8. A precise new conditional original-geometry exclusion

This combines the new actual row with R2's balanced Floquet estimate,
whose complete differentiation and real multipliers were read in
R2 continuation02 Sections 8--10. It does not re-prove or re-submit that
already completed scalar part.

For regular P let I,Q,W be as in Section 5, g_*=20/(3zeta), and

    D0=W-max(-Q,0)/g_*,
    Vstar=int_0^L (|W'|+|Q'|/g_*)/D0.

Assume I!=0 and D0>0 everywhere. The balanced energy
(|y'|^2+(Q+g_pW)|y|^2)/sqrt(Q+g_pW), with the real endpoint multiplier,
gives

    4(p+3/2)|I|<=Vstar                               (8.1)

for any nonzero leading kernel. Also each real kernel has dimension
at most one. Hence the candidate degree set is finite:

    p=3ell, 1<=ell<=max(0,floor[Vstar/(12|I|)-1/2]).    (8.2)

Within this finite set the exact new source test is

    sum_p [dim K_p-rank Theta_p] <=1.                (8.3)

Whenever it holds, (7.2) excludes equal complete far fields for the
two fixed original obstacles, conditional on the inherited curved
physical entrance. All quantities in (8.3) come from the two periodic
ODEs and the full finite coefficient operator given here.

A simple useful printed scope is

    P nowhere zero, I!=0, D0>0, Vstar<42|I|.           (8.4)

Only p=3 and p=6 can then survive. If either kernel vanishes, the
two-phase contradiction is already immediate. If BOTH are nonzero,
let a3 generate K3 and psi6 generate K6^*. The additional condition

    int psi6 R_6[a3] !=0                              (8.5)

excludes the remaining two-origin possibility by (7.3). One fully
quantified sufficient replacement for (8.5), with ||a3||_2=1, is

    (224/zeta)*|int psi6*a3*(w2-w1)|>Bcal_3(psi6),      (8.6)

since |Gamma_3|=224/zeta. The EXACT load in (8.5) includes all the
fifth, sixth, seventh, lower wall, curvature/twist and k terms; (8.6)
uses the proved bound for all those other terms. The older threshold
Vstar<30|I| needed no second-row condition. Equations (8.4)--(8.6)
allow the interval 30|I|<=Vstar<42|I| under a new explicit condition on
the fixed original geometry/source jets. No example, realization,
genericity claim or physical construction is asserted.

More generally (8.2)--(8.3) keep every surviving degree and all ranks.
For separated surviving degrees the adjacent-row ranks may all be zero;
this manuscript does not conceal that limitation or infer an all-degree
bound from the number of formulas calculated.

## 9. Singular P: retain the undivided forced source

Equations (2.1)--(4.2) and (3.10) are polynomial identities in smooth
geometry and remain valid when P vanishes. Sections 5--8 do not apply
at those zeros: neither phi nor a regular periodic adjoint is asserted
there. At a SIMPLE zero s_j, set x=s-s_j and p(x)=P(s_j+x)/x. The actual
forced equation becomes

    x B''+b_m(x)B'+c_m(x)B=f(x),
    b_m=(P'+2nu_mF)/p,
    c_m=(C+nu_mF'+g_mH)/p,
    f=-R_m[A]/p, rho_mj=1-b_m(0)=-2nu_mF(s_j)/P'(s_j). (9.1)

Its full Taylor recurrence, with factorial-normalized coefficients, is

    r(r-rho_mj)b_r
      +sum_(l=1)^(r-1)(b_m)_l(r-l)b_(r-l)
      +sum_(l=0)^(r-1)(c_m)_l b_(r-1-l)=f_(r-1).        (9.2)

Here the b_r on the left are coefficients of B; (b_m)_l are the
coefficient function's Taylor coefficients. At a positive integral
rho_mj=h, the r=h row is an AFFINE compatibility, with b_h still free.
It cannot be replaced by the homogeneous obstruction from continuation02.
The same smooth jet realization and flat correction there apply once
the affine Taylor compatibility is satisfied: subtract a smooth jet
realization, and solve for its flat residual by the printed Volterra
construction. This is the sole passage input used here.

If ALL zeros of P are simple, each local solution set of (9.1) is empty
or an affine translate of the full homogeneous germ space. Its punctured
endpoint states have the form b_j^±+E_j^± c_j (with separate plus and
minus endpoint vectors). On a regular complementary interval the forced
transfer is Y_right=T_j Y_left+q_j, where q_j is the ordinary variation-
of-constants integral of (0,-R_m[A]/P). Thus the exact global cyclic
conditions are

    b_(j+1)^-+E_(j+1)^- c_(j+1)
                    =T_j(b_j^++E_j^+ c_j)+q_j.        (9.3)

They retain every local affine obstruction, high resonant jet, interval
forcing and wrap-around endpoint. A local empty affine space precludes
any global solution. This paragraph uses only the simple-zero passage
theorem already printed in continuation02; it does not assert passage
through multiple or flat zeros, zero arcs, or a general smooth zero set.
No singular-P physical subclass is claimed from the regular formula.

## 10. Evidence, natural boundary and first unpaid physical arrow

The new author candidate is the ENTIRE second curved q=3 row, not a
homogeneous re-labelling: (2.1)--(3.10) give all lower sections and loads;
(4.1)--(4.2) expand all higher wall jets; (5.1)--(5.8) retain the exact
periodic adjoint and free resonant kernels; (6.4)--(6.7) quantify the
nonzero old-state term; (7.1)--(8.6) give the precise two-origin consumer.
The old regular/simple-zero theorems are preserved rather than rewritten.

Native fact_search/get were used before new proving. Accepted f240 is
planar and e134 orthogonal; their statements were freshly scope-checked.
The general curved entrance and every new result above remain candidates.
R2's complete coefficient reconstruction and balanced estimate are exposed
advice, not native acceptance. The independent role owning the pending
whole wall-source review and its packet were not inspected or modified.

FIRST UNPAID EXACT FORMULA for the unrestricted regular branch is the
actual all-degree rank condition

    sum_(n in 3N) dim ker[Theta_n:K_n -> (K_(n+3)^*)^*] <=1, (10.1)

or a sufficient full-source estimate that enforces it. For one-dimensional
adjacent kernels the local unpaid quantity is now explicitly

    int psi_(n+3) {R_(n+3)^[4][a_n]
       +Gamma_n[U_n a_n+(w2-w1-4(v2*r2-v1*r1))a_n]}.     (10.2)

This work computes (10.2); it does NOT show that it is nonzero or small
for arbitrary original same-data geometry. The original unit plane makes
two real phases necessary but supplies no sign for this pairing. If
(10.2)=0, the free A_(n+3) must be solved from (3.10) and its full source
propagated into the degree-n+9 row, not discarded. When the surviving
origins are nonadjacent, that subsequent propagation is especially
unpaid. Singular P beyond simple zeros and other rational angles also
remain outside this result.

CONCRETE NEW INPUT for the next worker: the complete load (3.7)/(4.2),
the explicit finite right reduction (6.2)--(6.3), and the exact adjoint
pairing (10.2). A complete-source restriction on that pairing, or the
next complete forced row when it vanishes, is required. This is a
substantive finite-row mathematical boundary, not the cancelled deadline.
General N/X/CB/SC remain OPEN. No fact_submit, descendants, Goal change,
physical counterpair/root/donor search, material continuation, protected
file modification, or outward publication occurred.
