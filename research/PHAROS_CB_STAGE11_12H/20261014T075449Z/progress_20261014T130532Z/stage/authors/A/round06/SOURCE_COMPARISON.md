# Actual two-origin consumer with every original residue source

PHAROS. AUTHOR_UNVERIFIED, one component of the A06 whole proof.
Use the complete original geometry, weights, primitive operators and
finite arrays defined in STATEMENT.md. G is the FULL third period,
not a selected contribution. The new whole derivation gives Delta=0;
its native status remains unverified. No wall or physical source is
varied in the following coefficient extractions.

## 1. Complete residue definitions, including both fifth-wall channels

The full Q=d1-d2+B, R, V, I=T1Q, J=T1R and Vstar are those in the
statement. Define I_R=wJ, so I_R'=rho_1 R and I_R(0)=I_R(L)=0.
At the algebraic parameter n=-3 set L_s=partial_s+l+2u and

    Vlead: tag0=(0,1),
    V1: tag1=(3a,3e),
    V2: tag0=(3tau u/2,M/8), tag2=(3(2ae-v),3(J-V)),
    M=Vstar-8tau^2+4lu+4u^2+2u'.

These are the regular full input arrays before the first -3 pole.
Their signs can also be checked directly from
c20=-n tau u/2 and c22=nv+n(n+1)ae. Put

    (Pc,Ps)=-(1/4)[Qhat_0 V2+Qhat_1 V1+Qhat_2 Vlead]_(tag2,n=-3),
    R2=Res_(n=-3)E2,
    K=-2T_2 R2,
    R3=Res_(n=-3)E3,
    S5=d1+d2, D5=d1-d2,
    H3=R3+Ps S5-K D5.                                  (1.1)

All operations in (1.1) are from the complete fixed recurrence. In
particular R2 is obtained with the degree-four top sine zero, and
R3 is obtained after propagating the whole second-state residue K
through every intervening row. The full second-period collapse in
fact ca96da6a801f83a9 has no pole at -3, so integral rho_2 R2=0.
Thus K is periodic and A2K=-2R2, with its based representative and
homogeneous kernel retained. Equation (1.1) is a finite definition
of H3; it is not a label for an unspecified discarded term.

Only Qhat_0 on the tag2 sine in V2 contains J. Put Wc=2ae-v and
Dloc=[Qhat_1 V1+Qhat_2 Vlead]^s_(tag2,n=-3). The local coefficient
independent of J is explicitly

    Ps0=(3/4)[(L_s^2+V0-tau^2)V+2tau L_s Wc+tau'Wc]
                            -3[R'+(4l+2u)R]/(4tau)-Dloc/4.

Indeed L_s J=R/tau+lJ, whence

    (L_s^2+V0-tau^2)J
                  =Vstar J+[R'+(4l+2u)R]/tau,
    Ps=Ps0-(3/4)Vstar J.                               (1.2)

The first residue section has relative degree four; its particular
tag2 is (Pc,Ps) and its harmonic tag4 is (-Pc,K). Its last possible
fifth-wall shift has derivative factors -1 at tag2 and +1 at tag4,
with second-wall sine signs -1,+1. It contributes

    R3|_(explicit fifth)=-Ps S5+K D5.                    (1.3)

Every descendant of that residue section is kept in R3. The next
fresh -3 pole has tag 6-r in relative degree r. A harmonic first
created by a fifth or higher wall coefficient cannot reach this tag:
the transverse raising degree bounds its tag displacement. Subsequent
wall shifts of a residue born at relative degree four have advance
at most four. This proves that H3 has no further explicit fifth-or-
higher wall term in this coefficient decomposition. I,J,K and all
the lower geometric functions remain the actual correlated ones.

The inner-pole normalization C1=2Res_(-3)G, including the factor
1/n=-1/3, yields the complete identity

    C1=-(2/3)integral rho_3[H3-Ps S5+K D5].             (1.4)

Use A3(KI)=K A1I+I A2K=K(D5+B)-2I R2 and integrate its
periodic derivative. This transforms, without deleting a source,

    C1=(2/3)integral rho_3[Ps S5+K B-H3-2I R2].         (1.5)

## 2. Accepted lower constraints and their legitimate weighted use

The accepted second-period P-zero residue in ca96da6a801f83a9 is

    integral rho_2 Q5=0,
    Q5=Vstar S5+4L5, L5=H00-HcR-2IR,
    Hc=-5a^2+2e^2-V-Vstar/16+tau^2/2-lu/2-u^2-u'/4.    (2.1)

For complete specificity H00 is obtained as follows: compute the
ENTIRE Rminus=Res_(n=-1)E2 by the recurrence of the statement. Extract
its coefficient H0 independent of J,J',J'',J''' before the primitive
substitutions and put H00=H0-Vstar S5/4. This is the complete four-row
residue prescription accepted in ca96, containing every remaining
curvature, wall and mixed-derivative term. It is not a free load.

The other full P-zero condition is integral rho_2 g1=0, where
g1=[n]E2. Its explicitly displayed highest wall part is

    g1=S7+B6,
    S7=f_(1,7)+f_(2,7),
    B6=4(e f_(1,6)-a f_(2,6))+g1low.                    (2.2)

Here g1low is exact coefficient extraction from the FULL g1 after
subtracting the two displayed contributions. Its complete expanded
expression is in the independently generated E2[1] certificate.
The factor 4 is n(n+5)-n(n+1), divided by n: the first product comes
from the complete degree-five harmonic response and the second from
the displaced degree-one section. Define

    Q7=S7+B6,
    J5(s)=integral_0^s rho_2 Q5,
    T7(s)=integral_0^s rho_2 Q7.                         (2.3)

Both based functions vanish at 0,L and are smooth periodic. J5 here
denotes this function, not the earlier scalar fifth-wall integral.
All weights and sources in (2.1)--(2.3) belong to the fixed geometry.

For any smooth periodic eta, the full integration by parts is

    integral rho_2 eta Q5=-integral eta' J5,
    integral rho_2 eta Q7=-integral eta' T7.              (2.4)

The endpoint terms vanish because the based full primitives vanish
at both endpoints. Thus an old scalar zero cannot be multiplied by
a nonconstant weight at no cost. With eta=I_R and rho_3J=rho_2I_R,
(2.4) gives

    integral rho_3 Vstar J S5
                 =-integral rho_1 R J5-4integral rho_2 I_R L5.

Inserting (1.2) in (1.5) therefore yields

    C1=(2/3)integral rho_3[Ps0 S5+K B-H3-2I R2]
                       +(1/2)integral rho_1 R J5
                                +2integral rho_2 I_R L5. (2.5)

This is a full expression with the old inverse, the second inverse
residue, both fifth-wall channels, and the actual weighted source.

## 3. Complete seventh, eighth and ninth contributions

The seventh coefficients enter E2 as nS7 and its second forced state
as -n(n+5)/(n+4)T_2 S7. In this SPLIT expression T_2 S7 means the
based INTERVAL primitive. Only the combined source Q7 has zero
period; S7 by itself need not. The propagated split column has only
possible parameter poles -4,-5,-6,-7, so it is regular at -1,-3.
This regularity needs no false periodicity for the split primitive.

The direct degree-two displacement into E3/n has coefficients

    s20 D7+(n+2)Z1 S7/n,
    D7=f_(1,7)-f_(2,7),
    s20=-[ell_n'+ell_n^2-n^2tau^2+V0]/[4(n+1)],
    ell_n=l-(n+1)u.

Their two -1 residues are -Vstar/4 and -2J. The outer-pole
normalization is six, so the COMPLETE source has

    C9=C9low-(3/2)integral rho_3 Vstar D7
                                     -12integral rho_3 J S7. (3.1)

C9low is the coefficient independent of the two seventh-wall labels
in the full rational recurrence, equivalently C9 minus the two exact
contributions displayed in (3.1). This coefficient includes the
complete earlier sources and inverse states. No bulk term at this
relative degree contains eighth or ninth coefficients. Fact
aa913544e84338bb's full ninth/eighth contribution, including the
odd response, is

    C0=C0low+integral rho_3[6(e f_(1,8)+a f_(2,8))
                                      +f_(1,9)-f_(2,9)]. (3.2)

The coefficient 6 is the difference n(n+7)-n(n+1), divided by n.
The constant definition is C0=integral rho_3(e1-16e3); the e3 part
has no eighth/ninth dependence and has zero integral in the completed
candidate proof. Thus (3.2) has not omitted a high-coefficient source.
C0low means subtraction of exactly these explicit contributions from
the full finite C0, not an unknown error.

Applying the full second identity (2.4) with eta=I_R to (3.1) gives

    C9=C9low-(3/2)integral rho_3 Vstar D7
            +12integral rho_1 R T7+12integral rho_3 J B6.  (3.3)

The signed seventh-wall difference and full B6 survive. In particular
one must not replace the last two terms by zero using integral rho_2Q7=0.

## 4. The retained A05(11.4) source and the actual simultaneous rows

Let n<m be the two ACTUAL positive even origins, z_j=(j+4)^2 and
D9=(z_n-9)(z_m-9), D1=(z_n-1)(z_m-1). Define

    J_nm=(D9/2)J5+12D1 T7,
    p_nm=integral rho_1 R J_nm,
    R_nm=(2D9/3)integral rho_3[Ps0 S5+K B-H3-2I R2]
             +2D9 integral rho_2 I_R L5
             +D1[C9low-(3/2)integral rho_3 Vstar D7
                                      +12integral rho_3 J B6]. (4.1)

These definitions retain exactly the A05(11.4) source, including every
lower term. Equations (2.5),(3.3) imply the full identity

    D9 C1+D1 C9=R_nm+p_nm.                              (4.2)

There is no division by Vstar, R, a primitive, or a possibly zero
residue. The source expression is valid at their zeros.

The newly reconstructed full collapse and the accepted actual-period
consumer give G(n)=G(m)=0. Consequently the restriction on the
ORIGINAL sources is exactly

    R_nm+p_nm=0,
    D9{C0low+integral rho_3[6(e f_(1,8)+a f_(2,8))
                               +f_(1,9)-f_(2,9)]}-8C9=0, (4.3)

with C9 the complete (3.3). These replace A05's Delta-corrected
equations because the whole remainder has now been paid in this
author proof. They do not replace R_nm by zero. All constants and
wall sources in (4.3) arise from the original fields and geometry.

The algebraic alternatives are exhaustive. If C9=0, (4.3) forces
C1=C0=0. If C9 is nonzero then

    C1=-(D1/D9)C9, C0=8C9/D9,
    C1 C9<0, C0 C9>0,
    1<-C1/C9<=49/33,

and the ratio must equal the discrete product
[(z_n-1)/(z_n-9)][(z_m-1)/(z_m-9)]. Equality at the upper endpoint
requires n=2,m=4. All denominators D9,D1 are strictly positive.
If C0=0 or C1=0 the same two undivided equations first imply
C9=0, and then the all-zero alternative. No zero-coefficient branch
was lost by forming a ratio.

## 5. Full all-zero test and the precise failed sign inference

On the all-zero branch the complete additional scalar restrictions,
in addition to D0 and the two accepted P-zero rows, are

    0=integral rho_3[Ps0 S5+K B-H3-2I R2]
                 +(3/4)integral rho_1 R J5
                               +3integral rho_2 I_R L5,
    0=C9low-(3/2)integral rho_3 Vstar D7
                 +12integral rho_1 R T7+12integral rho_3 J B6,
    0=C0low+integral rho_3[6(e f_(1,8)+a f_(2,8))
                                      +f_(1,9)-f_(2,9)]. (5.1)

These are precisely C1=C9=C0=0 after retaining their whole sources.
They are not equations setting any summand to zero. In particular
the full lower identity (2.1) used against the actual multiplier wPs
gives, for any real constant c0,

    (3/2)C1=integral rho_2[(wPs-c0 Vstar)S5
                         +wK B-wH3-2wI R2-4c0 L5].       (5.2)

By (1.2) the multiplier contains -(3/4)Vstar I_R. Its derivative
cost in (2.4) is exactly the retained term integral rho_1 R J5,
together with the displayed L5 contribution. This is a concrete
failure of that proposed scalar-substitution sign certificate: it
does not produce a nonnegative density whose zero forces a primitive
to vanish. The term is not merely an unnamed lower-order error.

For the combined residue the exact primitive expression is

    p_nm=-integral I_R rho_2[(D9/2)Q5+12D1 Q7]
         =(1/2)integral[I_R' J_nm-I_R J_nm'].             (5.3)

All endpoint contributions have been paid. Equation (5.3) is a skew
pairing, not a square. The full remainder R_nm in (4.1) compensates
it in (4.3). Moreover (3.3) separately retains
-(3/2)integral rho_3 Vstar D7. Neither accepted lower scalar gives
a sign for this actual difference. The complete weighted-source
substitution therefore supplies no further sign or pointwise rigidity
from (5.1). This is a conclusion about the specific operations
(2.4),(5.2),(5.3), not an impossibility theorem for other methods.

One cannot prove a physical sign claim by choosing the wall coefficients
or the primitives independently: they are correlated actual functions.
No such choice, physical counterpair, donor, or material alteration has
been made here. A deeper actual-source correlation might still imply
rigidity, and its truth is unresolved by this certificate.

For completeness the existing complete own-wall current also remains
intact. Fact ca96da6a801f83a9 gives, with q_i=partial_(nu_i)U_i,
delta_i=d dot nu_i, d_Ti=d-delta_i nu_i and the common full far field F,

    Fgap=k/(16pi^2)integral_S2[1-(d dot omega)^2]|F|^2>0,
    integral_Gamma_i delta_i Im(conjugate(q_i)
                                      d_Ti dot grad_Gamma_i q_i)
                           =-k^2 Fgap.

If Cwall_i is the signed original shrinking-collar contribution, the
ENTIRE complementary own-wall contribution is
Rwall_i=-k^2Fgap-Cwall_i. The accepted collar expansion gives
Cwall_i -> 0, so the complements tend to -k^2Fgap. Nothing in this
identity cancels one of the full terms in (5.1) or turns (5.3) into
a norm. A05's author-level Euler comparison is not imported as a
mathematical premise or counted as an additional source constraint.

The outstanding physical task is to derive an independent restriction
on the actual correlated quantities in (5.1) that rules out either
the discrete nonzero-residue alternative or the all-zero alternative.
The present complete finite identity does not supply that restriction.
General N/X/CB/SC and the P-zero source closure remain OPEN.
