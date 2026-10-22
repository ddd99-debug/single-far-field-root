# Complete scalar expansion of the nearest inherited column

UNVERIFIED author algebra, part of TWO_ACTUAL_BLOCKS.md. All symbols
have the meaning defined there. This file expands its finite expressions
(27)--(28); it does not replace the handwritten derivation by a program.
Here p is a positive multiple of three, t=k^2, P_j=p+j, and

    W=P1 P2 P3 P4 P5 P7 P8,
    R=P1 P2 P4 P5 P7 P8=W/P3,
    Z=P1 P2 P3 P7 P8,
    D=a2-eta a1, zeta=sqrt(3)/2, eta^2=1.

Multiplication by g is denoted by the letter g inside an operator word;
the rightmost letter acts first. Thus LgL means F -> L(g LF), and
L^2g means F -> L^2(gF). The NORMALIZED ninth residual is

    Ncal_p=B_p(L)+m20 L^2g+m11 LgL+m02 gL^2
                         +m10 Lg+m01 gL+m00 g,
    B_p(xi)=beta4 xi^4+beta3 xi^3+beta2 xi^2+beta1 xi+beta0.   (C1)

Its actual contribution is sigma_p Ncal_p A_p, with
sigma_p=cos(p alpha). The absence of g^2 follows from degree counting:
two fifth displacements cost eight degrees and can only act on B1=0
at relative degree9; no PDE step costs one degree. No term is deleted
using compatibility.

The six variable-wall coefficients are

    m20=-3eta kappa p/[32 P5 P7 P8],
    m11=-eta kappa p(3p+5)/[64 P1 P2 P8],
    m02=eta kappa p/[16 P1 P2],

    m10=eta kappa p[kappa^2 P4 P11-3t]/[32 P5 P7 P8]
                        +zeta p P4(2a1+eta a2)/[2P5 P8],

    m01=-eta kappa^3 p(p-2)P5/[32 P1 P2 P4]
          +eta kappa t p(p+27)/[64 P1 P2 P8]
          +zeta a1 p(p-5)P5/[6P1 P4]-eta zeta a2 pP5/[6P1],

    m00=zeta p t a1(p^4+19p^3+69p^2-181p-904)/[6P1 P4 P5 P8]
             -eta zeta p t a2(p^3+15p^2+90p+188)/[6P1 P5 P8]. (C2)

The background coefficients are the following. The long numerators
listed below are only scalar polynomials, not additional operators.

    beta4=-zeta kappa p(p^2+6p+11)/(3072 W),

    beta3=zeta kappa^3 p(3p^3+68p^2+540p+1045)/(1536 W)
                            +3t beta4+pD(p^2+11)/(384 Z),

    beta2=-zeta kappa^5 p(p^4+39p^3+337p^2+465p-626)/(512 W)
       +zeta kappa^3 t p(5p^2+93p+226)/(512 W)
       +kappa^2 p(eta a1 F21-a2 F22)/(768 W)
                            +3t^2 beta4+pDt(p^2+11)/(128 Z),

    beta1=zeta kappa^7 p(p^4+18p^3+67p^2-126p+328)/(512 R)
       -3zeta kappa^5 t p(p^2+9p-1)/(256 R)
       +eta kappa^4 a1 p F11/(128 W)
       -kappa^4 a2 pP7(p^3+18p^2+79p+82)/(128 P1 P2 P3 P4 P5)
       +9zeta kappa^3 t^2 p/(512 R)
       +kappa^2 t p(eta a1 F12-a2 F13)/(128 W)+t^3 beta4
       +eta zeta kappa a1 a2 p(p^2+9p+22)/(8P4 P5)
       -zeta kappa a2^2 pP3/(16P1)+pDt^2(p^2+11)/(128 Z),

    beta0=pDt^3(p^2+11)/(384 Z)
       +eta pP1 P8 a1^3/3-eta pP2 P3 a1 a2^2/2
                                          +p(p-2)(p-1)a2^3/6, (C3)

where

    F21=9p^5+11p^4+615p^3+13409p^2+61944p+79532,
    F22=9p^5+227p^4+2253p^3+9953p^2+16134p-64,
    F11=p^6-227p^5-4971p^4-38969p^3-139710p^2-227492p-132088,
    F12=p^4+249p^3+2821p^2+10299p+11830,
    F13=p^4+42p^3+337p^2+732p-104.                          (C4)

The same finite calculation can be verified without Cartesian expansion
or software. In (27)--(28) use, for h=p+e and r>=0,

    I(T^r H_h)=T^(r+1)H_h/[4(r+1)(h+r+1)],
    I(T^r C_h)=T^(r+1)C_h/[4(r+1)(h+r+1)],

    d_i^m(T^r H_h)
       =m! sum_{j=0}^{floor(m/2)} binom(r,j) binom(h,m-2j)
                           sin(h phi_i+(m-2j)pi/2),
    d_i^m(T^r C_h)
       =m! sum_{j=0}^{floor(m/2)} binom(r,j) binom(h,m-2j)
                           cos(h phi_i+(m-2j)pi/2),             (C5)

where phi1=0,phi2=alpha. The binomial in h is the finite falling
factorial polynomial. Formula (C5) follows by differentiating
(1+u^2)^r(1+iu)^h at u=0. The identities for 2XH_h and 2XC_h
then specify every operation in (27)--(28), and collecting the eleven
operator words gives (C2)--(C4). In particular, t appears only from
the scalar part of J; each L stays in its original position relative
to g throughout this collection.

For the lowest p endpoints, any negative h occurs only in an entire
polynomial T^rH_h or T^rC_h with r+h>=0. If h=-m<0 these mean

    T^r H_-m=-T^(r-m)H_m,
    T^r C_-m= T^(r-m)C_m.

Both inversion and (C5) agree with these polynomial identities. This
retains the p=3 endpoint and all its denominators; no negative-index
standalone harmonic is assumed.

Two short checks of the full collection are useful. The t-only radial
terms group exactly as beta4 L J^3+pD(p^2+11)J^3/(384Z). At
kappa=t=0 the only degree-nine terms are three quartic displacements
of H_p and two quartic displacements of -p a1 C_(p+3), giving precisely
the three cubic wall terms in beta0. The principal terms and their
compatible-state reductions are proved in detail in the companion
NINTH_RESIDUAL_AND_RECONSTRUCTION.md.

Computational audit only: the independent sparse recurrence in
computation/max2_round13_ninth_residual.py, executed by pharos compute
DEFAULT, produced both eta cases and checked beta4,m20 against the
handwritten formulas. Its complete output and factored coefficient
ledger are copied beside this manuscript. They are evidence, not a
verified fact and not a substitute for (27)--(28),(C5).
