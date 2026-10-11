# Two actual blocks, their complete older state, and reconstruction

Author: max2. Stage20261011T061631Z, round13. **UNVERIFIED author
derivation; no fact submission is authorized or made.** This is one
finite calculation, not an analytic convergence theorem or general X.
The exposed operator note and X_AUDIT were read before this work; this
is not a blind reconstruction. Accepted premises are the complete
coefficient recurrence in **9186596065d1c965**, proof1--3, and its
canonical amplitude convention in **c3b12ad171482057**, proof1--2.

## 1. Definitions and the complete finite state

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha)=sqrt(3)/2, theta in R/(2pi Z), and

    L=kappa^2(partial_theta^2+1/4), J=k^2+L,
    v1=(1,0), v2=(cos alpha,sin alpha), wi=rotation_pi/2(vi),
    f1=a1 t^4, f2=a2 t^4+g(theta)t^5,
    D=a2-eta a1=-kappa^3 zeta b/8, b>0.

The numbers a1,a2 are real constants; g is real smooth periodic. The prescribed
cosine model is obtained by g=epsilon cos(r theta). For the finite
algebra no strict slope, infinite resonance family, or existence of a
new seed is needed. Exact fourth/fifth walls are MODEL assumptions.
Put z=X+iY,w=X-iY,T=X^2+Y^2 and
C_d=(z^d+w^d)/2,H_d=(z^d-w^d)/(2i). All amplitudes below are the
coefficients of the SAME actual compatible formal jet V, not independent
loads. This includes the Taylor jet of any actual field satisfying this
local model; no germ or physical field is constructed here.

The PDE is Delta_perp V+k^2 V+(1-kappa X)^(-2)LV=0. For a finite list Z
put negative-degree terms equal to zero, and define

    b_(i,d)[Z]=-
      sum_{h>=1,0<=u<=h, j=d-3h-u>=0}
      binom(h,u)/h! a_i^(h-u) g_i^u (partial_wi^h Z_j)(vi),       (1)
    g1=0, g2=g,
    F_d[Z]=-J Z_(d-2)
      -sum_{h=1}^{d-2}(h+1)kappa^h X^h L Z_(d-2-h),              (2)
    I_d(z^a w^c)=z^(a+1)w^(c+1)/[4(a+1)(c+1)],
    P_d=I_d F_d, c_d=b_(1,d)-P_d(v1).

Every sum is finite and transverse derivatives of excessive order are
zero. In (1) the theta multiplication by g_i^u occurs AFTER transverse
differentiation. Both monomial exponents are kept by I_d. Formula (1)
follows by expanding (a_i t^4+g_i t^5)^h and the degree-j Taylor
polynomial at t vi: the resulting exponent is j-h+4h+u=j+3h+u.
Thus repeated quartic and fifth displacements and all mixtures occur.

For sin(d alpha)!=0 use

    Z_d=P_d+c_d C_d+
       [b_(2,d)-P_d(v2)-c_d cos(d alpha)]H_d/sin(d alpha).        (3)

For d in3N use Z_d=P_d+c_d C_d+A_d H_d and retain

    E_d[Z]=b_(2,d)-cos(d alpha)b_(1,d)
                      -P_d(v2)+cos(d alpha)P_d(v1).             (4)

The sign in (4) is required value MINUS particular value. A compatible
jet has E_d=0. This continuation solves the full PDE and the first wall
even if an intermediate E_d is not zero; it does not project the PDE
source. Consequently it is not the arbitrary-input projected inverse
refuted by fact f86e3c9327b099ee.

For q in3N write

    sigma_q=cos(q alpha), U_q=(q+1)(q+2), Q_q=(q+4)(q+5),
    lambda_q=-kappa^2 b U_q, T_q=L-lambda_q,
    K_q=sigma_q kappa zeta q/(8U_q).                            (5)

In particular |K_q|~kappa zeta/(8q); normalizing a residual costs
8U_q/(kappa zeta q), not a constant.

## 2. Direct off-compatibility check of the clean column

Switch on A_q=F, keeping all earlier coefficients and all other resonant
amplitudes fixed. By linearity its increment has zero coefficients below
q. No equation T_qF=0 is used in this section. Denote its coefficients
by B_j, where the actual degree is q+j and B_0=F H_q. Equations (1)--(4)
give

    B_1=0,
    B_2=-JF T H_q/[4(q+1)],
    B_3=-kappa LF[T H_(q+1)/4(q+2)+T^2 H_(q-1)/8(q+1)]
                                          -q a1 F C_(q+3),     (6)
    B_4=J^2F T^2 H_q/[32(q+1)(q+2)]
      -3kappa^2 LF[T H_(q+2)/16(q+3)+T^2 H_q/16(q+2)
                                      +T^3 H_(q-2)/48(q+1)]
      -kappa^2 q LF H_(q+4)/[8(q+1)(q+3)]
      -q gF H_(q+4)/(eta zeta).                               (7)

Each displayed nonharmonic term is the canonical I inverse: its two
complex exponents are positive. The formulas follow from

    2XH_j=H_(j+1)+T H_(j-1),
    Delta_perp(T^a H_j)=4a(j+a)T^(a-1)H_j.                     (8)

At q+3 the particular second-ray value is
-sigma_q kappa zeta q LF/(8U_q), the required difference is
-sigma_q q D F, and therefore E_(q+3)=K_q T_qF. This residual is retained.
At q+4 the first three terms of (7), including its harmonic correction,
have zero values at both rays. To check the second ray use
sin(2alpha)=-eta zeta and sin((q+4)alpha)=sigma_q eta zeta.
The g term has exactly the remaining value -q sigma_q gF. No value
at q+3 was set to zero in obtaining (7).

Degree q+5 cannot enter E_(q+6): (2) uses degree at most q+4, and (1)
costs at least three degrees. The q+6 source is exactly

    -J B_4-2kappa XL B_3-3kappa^2 X^2L B_2-5kappa^4 X^4L B_0.  (9)

The required boundary values are

    b1=-a1 t1(L)F,
    b2=-a2 sigma_q cos(alpha)t1(L)F
                                  +q sigma_q gJF/[4(q+1)],
    t1(L)=-kappa q(3q+5)L/(8U_q).                             (10)

Two quartic displacements of H_q give zero here because its second
normal derivative on either ray is zero. The C_(q+3) term also has
zero first normal derivative on both rays.

For the background of (9), the coefficients of
T H_(q+2),T^3 H_(q-2),H_(q+4),T^4 H_(q-4) are, respectively,

    u2=3kappa^2 LJ/[16(q+3)]+kappa^2 L^2/[4(q+2)]
                              +3kappa^2 LJ/[16(q+1)]-5kappa^4 L/4,
    u_2=kappa^2 LJ/[4(q+1)]+kappa^2 L^2/[8(q+1)]-5kappa^4 L/4,
    u4=kappa^2 q LJ/[8(q+1)(q+3)]-5kappa^4 L/16,
    u_4=-5kappa^4 L/16.

Here subscripts _2,_4 denote the negative offsets. Apply (8) to each.
The H_q part, including J^3F, has zero ray difference. The remaining
difference divided by sigma_q eta zeta is

    Z_q(L)=-u2/[8(q+4)]+u_2/[16(q+2)]
                          +u4/[4(q+5)]-u_4/[20(q+1)]
      =kappa^2 q L[-6k^2+2kappa^2(q^2+6q-7)-3L(q+7)]
                                                       /(128U_q Q_q). (11)

For example, before J=k^2+L is substituted, the coefficients after
division by kappa^2 L and multiplication by 128U_q Q_q are
-6q for J, -3q(q+5) for the additional L, and
2q(q^2+6q-7) for kappa^2. These three scalar equalities verify (11)
without substituting lambda_q for L. At q=3 the entire polynomial
T^4 H_-1 means -T^3 H_1; its canonical inverse is -T^4 H_1/80.
It is kept in the last term of (11). Negative-index harmonics are not
being introduced as standalone polynomials.

The C source in (9) has particular ray difference
-3sigma_q kappa q a1(3q+13)LF/(16Q_q). Combining with (10) gives
sigma_q R_q(L)F, where

    R_q(xi)=-kappa q(3q+5)(a1+eta a2/2)xi/(8U_q)
      -eta zeta kappa^2 q xi[-6k^2+2kappa^2(q^2+6q-7)-3xi(q+7)]
                                                       /(128U_q Q_q)
      +3kappa q a1(3q+13)xi/(16Q_q).                         (12)

If optional seventh wall constants were present one would add
-q(d2-d1). They are zero in the EXACT model under examination.

The complete fifth-wall residual is

    sigma_q q/4 [gJF/(q+1)-J(gF)/(q+5)].                     (13)

Indeed the changed harmonic term in (7) contributes the particular
value sigma_q q J(gF)/[4(q+5)] and (10) contributes the first term.
This checks operator ordering rather than promoting an on-eigenvalue
formula to a polynomial by guesswork.

Write R_q(xi)=r2_q xi^2+r1_q xi+r0_q and set

    c_q=2q(q+4)/[kappa eta zeta(q+3)],
    f_q=-8Q_q R_q(lambda_q)/[eta kappa zeta(q+3)],
    Hcal_q=f_q I+c_q([L,g]-4(k^2+lambda_q)g/(q+1)),
    Scal_q=-8Q_q[r2_q(L+lambda_q)+r1_q]/[eta kappa zeta(q+3)]
                                                  -4c_q g/(q+1). (14)

Here [L,g]=kappa^2(g''+2g' partial_theta), with theta derivatives.
Polynomial division of R_q(L) by L-lambda_q, and
J(gF)-gJF=[L,g]F, now give

    E_(q+6)[clean F]=-K_(q+3)(Hcal_q+Scal_q T_q)F.             (15)

The separate clean increment with leading B H_(q+3) contributes
K_(q+3)T_(q+3)B. Thus both clean responses, their signs, the q=3
endpoint, and the complement normalization in the exposed note are
confirmed. No correction to its formulas (1)--(20) was found at this
scope. They do not yet describe cancellation on all older columns.

## 3. The two actual rows and exactly what their transform cancels

Fix the actual coefficients below q. Continue them by (1)--(4), with
A_q=A_(q+3)=0, through degree q+4; call this list barV. In particular
barV_q=W_q need not vanish. Define

    R_q^0=E_(q+3)[barV], C_q^old=E_(q+6)[barV].               (16)

An entirely explicit full-list form of the second quantity is

    C_q^old=b_(2,q+6)[barV]-sigma_q b_(1,q+6)[barV]
      +D_(q+6)[J barV_(q+4)
       +sum_{h=1}^{q+4}(h+1)kappa^h X^hL barV_(q+4-h)],
    D_dF=(I_dF)(v2)-cos(d alpha)(I_dF)(v1).                  (17)

All terms of barV are computed by (1)--(3); this is a finite expression
in actual lower coefficients, not independently prescribed forcing.
Adding (15) and the independent next-amplitude response gives

    K_q T_q A_q+R_q^0=0,
    K_(q+3)[T_(q+3)A_(q+3)
                    -(Hcal_q+Scal_q T_q)A_q]+C_q^old=0.     (18)

In particular the normalized equations, with the 1/q factor retained,
are

    T_q A_q=-R_q^0/K_q,
    T_(q+3)A_(q+3)=Hcal_q A_q
                       -Scal_q R_q^0/K_q-C_q^old/K_(q+3).   (19)

Let Delta_q=6kappa^2b(q+3)=T_(q+3)-T_q and
Atilde_(q+3)=A_(q+3)-Scal_q A_q. Since

    T_(q+3)Scal_q=Scal_q T_q+[L,Scal_q]+Delta_q Scal_q,

the WHOLE term -Scal_q R_q^0/K_q, with every older source inside it,
cancels. The exact remaining equation is

    T_(q+3)Atilde_(q+3)=Pcal_q A_q-C_q^old/K_(q+3),
    Pcal_q=Hcal_q-[L,Scal_q]-Delta_q Scal_q.                 (20)

For explicit coefficients write

    Scal_q=-a_q L+s_q I-gamma_q g,
    a_q=3kappa q(q+7)/[16(q+1)(q+2)(q+3)],
    gamma_q=4c_q/(q+1),
    s_q=3a1 q(5q^2+30q+37)/[eta zeta(q+3)(q+1)(q+2)]
     -kappa q{3k^2+kappa^2[(b-1)q^2+(18b-6)q+29b+7]}
                                         /[8(q+3)(q+1)(q+2)]. (21)

Then

    Pcal_q=a_q Delta_q L+(f_q-Delta_q s_q)I
       +(c_q+gamma_q)[L,g]
       +gamma_q[Delta_q-(k^2+lambda_q)]g.                    (22)

Its coefficient of partial_theta^2 is exactly

    9kappa^5 b q(q+7)/[8(q+1)(q+2)] ->9kappa^5 b/8.          (23)

Equation (23) is correct as an operator on the displayed new amplitude.
It is not yet the principal operator of a fully reduced older state.
The next sections expand that state rather than setting (17) to zero.

## 4. Every older harmonic column, with its actual coefficient

For each p in3N define U_(d,p) as follows: it is zero for d<p,
U_(p,p)F=F H_p, and for d>p it is continued by (1)--(4), setting all
later resonant harmonic amplitudes to zero while RETAINING their
residuals. This is a definition by a finite matrix of differential
operators at each cutoff. It uses no division by a Fourier multiplier.
Since I has no pure monomials, the resonant convention is exactly the
same as that of the actual A_d. Induction on degree gives the identity

    V_d=sum_{p in3N,p<=d} U_(d,p)A_p.                        (24)

For r,p in3N with p<=r put M_(r,p)=E_(r+3)[U_(.,p)]. Then

    M_(r,r)=K_r T_r,
    M_(r,r-3)=-K_r(Hcal_(r-3)+Scal_(r-3)T_(r-3)),
    R_q^0=sum_{p<q}M_(q,p)A_p,
    C_q^old=sum_{p<q}M_(q+3,p)A_p.                          (25)

These are identities in the ACTUAL amplitudes. In particular the
nearest inherited column p=q-3 is not an arbitrary H_(q-3) load.
It obeys K_pT_pA_p=-R_p^0 with every still earlier column present.
Equations (24)--(25) also retain every later periodic kernel parameter.
Linearity is used to compute coefficients of a state, not to declare
those coefficients independently compatible fields.

When q=3 the older sums are empty, since all degrees below3 vanish.
For q>=6, put p=q-3; the previously unexpanded coefficient in (25) is

    M_(p+6,p)=sigma_p Ncal_p.                               (26)

The following complete finite formulas specify Ncal_p and exhibit its
first surviving parts. They apply for every p in3N, including p=3.

Let B_0,...,B_4 be (6)--(7) with q=p. Define, for any polynomial P,

    e_i(P)=P(vi), d_i^j(P)=(partial_wi^j P)(vi).

The next needed particular polynomials and boundary values are

    P5=I[-J B3-2kappa XL B2-4kappa^3 X^3 L B0],
    b_i5=-a_i d_i^1(B2),
    B5=P5+(b_15-e1(P5))C_(p+5)
           +[b_25-e2(P5)-cos((p+5)alpha)(b_15-e1(P5))]
                                                   H_(p+5)/sin((p+5)alpha),

    P6=I[-J B4-2kappa XL B3-3kappa^2 X^2 L B2
                                             -5kappa^4 X^4 L B0],
    b_i6=-a_i d_i^1(B3)-g_i d_i^1(B2),
    B6=P6+(b_16-e1(P6))C_(p+6),

    P7=I[-J B5-2kappa XL B4-3kappa^2 X^2 L B3
                         -4kappa^3 X^3 L B2-6kappa^5 X^5 L B0],
    b_i7=-a_i d_i^1(B4)-g_i d_i^1(B3),
    B7=P7+(b_17-e1(P7))C_(p+7)
           +[b_27-e2(P7)-cos((p+7)alpha)(b_17-e1(P7))]
                                                   H_(p+7)/sin((p+7)alpha). (27)

The subscripts on I are the output degrees p+5,p+6,p+7. The omitted
repeated-displacement terms in b_i6,b_i7 are exactly zero:
d_i^2(H_p)=0 and B1=0. No resonant residual was imposed when defining B6.
Now set

    F9=-J B7-2kappa XL B6-3kappa^2 X^2 L B5
       -4kappa^3 X^3 L B4-5kappa^4 X^4 L B3
       -6kappa^5 X^5 L B2-8kappa^7 X^7 L B0,
    b_i9=-a_i d_i^1(B6)-g_i d_i^1(B5)
          -a_i^2 d_i^2(B3)/2-a_i g_i d_i^2(B2)
          -a_i^3 d_i^3(B0)/6,
    sigma_p Ncal_p F=b_29-eta sigma_p b_19
                       -(I_(p+9)F9)(v2)+eta sigma_p(I_(p+9)F9)(v1). (28)

The factor is cos((p+9)alpha)=eta sigma_p, not sigma_p. In contrast,
cos((q+6)alpha)=sigma_q=eta sigma_p when q=p+3; the conventions agree.
The source (28) keeps curvature indices 0,1,2,3,4,5,7; index6 multiplies
B1=0. The boundary terms exhaust one displacement, two displacements
and three displacements. Two fifth displacements multiply B1=0. Thus
(27)--(28), combined with (6)--(7), are a complete explicit expansion
of the nearest actual inherited column, including all older radial and
harmonic contributions of that column. There is no unspecified source.

Further scalar expansion, direct principal-term proofs, the complete
compatible-state elimination, and finite reconstruction estimates are
continued in NINTH_RESIDUAL_AND_RECONSTRUCTION.md. Both files form one
UNVERIFIED author derivation.
