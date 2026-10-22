# Original primitive/source interface carried verbatim into A02

This file reproduces definitions and the conditional comparison from the
frozen A01 WHOLE_NEARFIELD_PAIRING.md, SHA256
4bbe5d6c645ff8bcb278b6c9c5217b344193766b0bddf0e3ff9023acd749256f.
These are AUTHOR_UNVERIFIED source-interface derivations, not new accepted
predecessors. A02 uses their explicitly defined fixed primitives as test
functions. Its asymptotic applies to ANY fixed smooth periodic A,B and
therefore does not require the old A07 rational collapse to be correct.
The whole third-row definition is the one in accepted aa913544e84338bb;
its carrying Sections 1--4 were reread this round. The conditional target
R_nm+p_nm=0 and D9 C0-8C9=0 retains exactly the status explained below.
The extraction preserves every lower-source definition and old constant.

## 2. Independent audit of the complete primitive substitution

All geometric functions in this section have the accepted definitions
of ca96da6a801f83a9, restated in Appendix A. Put

    A_j=tau partial_s+2j delta,  I_R=wJ,
    A_1 I=f_(1,5)-f_(2,5)+B, A_1 J=R,
    I_R'=rho_1 R.

These are the actual based periodic primitives; I_R(0)=I_R(L)=0.
The two P-zero scalar source equations are

    int rho_2 Q5=0, Q5=Vstar S5+4L5, S5=f_(1,5)+f_(2,5),
    int rho_2 Q7=0, Q7=S7+B6, S7=f_(1,7)+f_(2,7).

Here L5=H00-Hc R-2I*R, where I*R is the ordinary product of I and R.
The scalar H00 is defined by the complete
accepted four-row residue prescription, not an omitted error.

Define the ACTUAL periodic functions

    J5(s)=int_0^s rho_2 Q5,
    T7(s)=int_0^s rho_2 Q7.

Both vanish at 0 and L. Let R2=Res_(z=-3)E_z^(2),
K=-2 T_2 R2, where T_j g=w^(-j) int_0^s rho_j g.
The complete source formulas reconstructed in Appendix A are

    C1=(2/3) int rho_3 [Ps S5+K B-H3-2I R2],
    Ps=Ps0-(3/4)Vstar J,
    C9=C9low-(3/2)int rho_3 Vstar D7-12int rho_3 J S7,
    D7=f_(1,7)-f_(2,7),
    C0=C0low+6int rho_3[e f_(1,8)+a f_(2,8)]
                       +int rho_3[f_(1,9)-f_(2,9)].             (2.1)

The definitions of H3, Ps0, C9low, C0low and B6 are complete finite
coefficient extractions, given in Appendix A. In particular lower
source terms are never allowed to disappear under the label "low".

For an arbitrary smooth periodic real eta, integration by parts gives

    int rho_2 eta Q5=-int eta' J5.                              (2.2)

A nonconstant eta does not preserve the zero scalar equation without
this derivative cost. The corresponding formula for Q7 is
int rho_2 eta Q7=-int eta' T7.

Apply (2.2) with eta=I_R. Since rho_3 J=rho_2 I_R,

    int rho_3 Vstar J S5
       =-int rho_1 R J5-4int rho_2 I_R L5.

Therefore the FULL first two coefficients in (2.1) become

    C1=(2/3)int rho_3[Ps0 S5+K B-H3-2I R2]
                        +(1/2)int rho_1 R J5+2int rho_2 I_R L5,
    C9=C9low-(3/2)int rho_3 Vstar D7
                        +12int rho_1 R T7+12int rho_3 J B6.     (2.3)

There is no division by Vstar. Its zero set is unrestricted.

Put z_j=(j+4)^2 and

    D9=(z_n-9)(z_m-9), D1=(z_n-1)(z_m-1),
    J_nm=(D9/2)J5+12D1 T7,
    p_nm=int_0^L rho_1 R J_nm.                                 (2.4)

The precise full source identity is

    D9 C1+D1 C9 = R_nm+p_nm,                                   (2.5)

where

    R_nm=(2D9/3)int rho_3[Ps0 S5+K B-H3-2I R2]
            +2D9 int rho_2 I_R L5
            +D1[C9low-(3/2)int rho_3 Vstar D7
                                  +12int rho_3 J B6].          (2.6)

These are exactly the factors and signs in MAIN26(26.8). One additional
useful form, with every multiplier derivative paid, is

    p_nm=-int I_R rho_2[(D9/2)Q5+12D1 Q7]
        =(1/2)int [I_R' J_nm-I_R J_nm'].                       (2.7)

Thus p_nm is a skew primitive pairing, not a square.

The A07 assertion that the WHOLE third period is
C0+C9/((z+1)(z+7))+C1/((z+3)(z+5)) has no native acceptance.
Conditional on that full assertion, the two actual origins require

    R_nm+p_nm=0,  D9 C0-8C9=0.                                (2.8)

The second equation retains the eighth- and ninth-wall terms in (2.1).
The case C0=C1=C9=0 is retained in (2.8).
Our actual-source representation of p_nm below does not require the
unaccepted rational collapse: it applies to the defined actual
geometric primitives and to the accepted actual phase entrance.

## Appendix A. Complete finite source definitions and the pole audit

This appendix gives the exact source interface needed in Section 2.
It does not repeat A07's high-coefficient tables or claim its last
all-degree cancellation as a fact.

Set l=-tau'/(2tau), Kc=x^2+y^2, V0=k^2+Kc/4,
Vstar=V0-tau^2+l'+l^2, v=(f-b)/2 and

    xi_1=x'-tau y, xi_2=y'+tau x,
    eta_1=xi_1'-tau xi_2, eta_2=xi_2'+tau xi_1,
    Jop z=z''+4l z'+(Kc-9tau^2+4l'+4l^2)z,
    Gminus=xy(l'+l^2-tau^2)+(x xi_2+y xi_1)l
          +tau(x xi_1-y xi_2)+Kc xy/4
          +(x eta_2+y eta_1)/4+5xi_1 xi_2/12,

    R=(v/2-ae)Vstar+[-a Jop x+e Jop y]/8
              +3tau(ay'+ex')/4+l tau(ay+ex)/4+Gminus/4.        (A.1)

Let c4=f_(1,4), g4=f_(2,4), d1=f_(1,5), d2=f_(2,5).
The complete earlier functions are

    B=2(ag4+ec4)+(-2ae+3v)(a^2+e^2)-tau u(a^2-e^2)/2
      +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
      -3tau u(ay+ex)-tau u(x^2-y^2)-tau^2xy/2
      +u^2[-2ae-ax+ey+v+xy/2]
      +u[-2(ae)'-a'x+e'y+v']+v tau^2,

    V=[(ae)'+(a'x-e'y)/2-v'/2
                  +u(2ae+ax-ey-v-xy/2)]/tau
                         +3(ay+ex)/2+(x^2-y^2)/2,

    Q=d1-d2+B, I=T_1 Q, J=T_1 R, Lambda=(a^2-e^2)/2.          (A.2)

D0 says int rho_1 Q=int rho_1 R=0. The functions I,J and all their
derivatives are therefore periodic. Here T_j g=w^(-j)int_0^s rho_j g,
defined whenever the indicated full period is zero. Its exact identity is

    T_j A_j H=H-w^(-j)H(0), ker A_j=span{w^(-j)}.             (A.3)

The periodic kernels are not suppressed.

For a parameter zeta, let a normalized array V_j have pairs
(c_(j,q),s_(j,q)) at tagged frequency zeta+q, with offsets
q=2-j,4-j,...,j for j>=2; V_0=(0,1) at q=0, and V_1 has only q=1.
Put ell=l-(zeta+1)u and define

    T_q(C,S)=(C'+ell C-tau(zeta+q)S,
               S'+ell S+tau(zeta+q)C).

Multiplication M(B0,C0) by B0 X+C0 Y sends a pair (P,Q) at q to

    q+1: ((B0 P-C0 Q)/2,(C0 P+B0 Q)/2),
    q-1: ((B0 P+C0 Q)/2,(-C0 P+B0 Q)/2).

Let M_r=M(x,y), M_b=M(xi_1,xi_2), M_e=M(eta_1,eta_2).
The COMPLETE degree-raising array operators for 0<=a0<=6 are

    Qhat_a0=(a0+1)M_r^a0 T^2
       +a0(a0+1)M_r^(a0-1)M_b T
       +(a0+1)Kc M_r^a0/4
       +a0(a0+1)M_r^(a0-1)M_e/4
       +5a0(a0-1)(a0+1)M_r^(a0-2)M_b^2/24
       +k^2 1_(a0=0).                                      (A.4)

Zero-prefactor terms are omitted before negative powers are read.
Each derivative acts on the entire coefficient to its right.

For j<r and 1<=h<=r-j, set

    D_(j,q,h)(zeta)=sum_(v0=0)^h (-1)^(h-v0)
       binom(zeta+(j+q)/2,v0)binom((j-q)/2,h-v0),
    F_(i,m,h)=sum_(a1+...+ah=m; a_l>=1)
                                  product_l f_(i,a_l+1).

The binomials are finite falling-factorial polynomials. The two full
wall shifts are

    U_(1,r)=sum_(j<r,q,1<=h<=r-j) F_(1,r-j,h)D_(j,q,h)
                          [cos(hpi/2)c_(j,q)+sin(hpi/2)s_(j,q)],
    U_(2,r)=sum_(j<r,q,1<=h<=r-j) F_(2,r-j,h)D_(j,q,h)
          [cos((q+h)pi/2)c_(j,q)+sin((q+h)pi/2)s_(j,q)].       (A.5)

Construct G_j=-sum_(a0=0)^(j-2)Qhat_a0 V_(j-2-a0).
The particular pair at q<j is G_(j,q)/[(j-q)(2zeta+j+q)].
Append the top cosine -U_(1,j) minus all particular cosines.
At odd j append the top sine
-sin(jpi/2)[U_(2,j)+sum_(q<j)sin(qpi/2)p_(j,q)^s].
Even top sines are the complete forced states below.

In the same periodic gauge as A07,

    Z1=-zeta^2(zeta+3)Lambda/(zeta+2)
        -zeta(zeta+3)I/(zeta+2)
        -2zeta J/[(zeta+1)(zeta+2)]-zeta V/(zeta+2),

    Z2=C4(zeta)w^-2-(zeta+5)/(zeta+4) T_2 E2,
    C4(zeta)=zeta^4 H4(0)/24
              +zeta^3[I(0)Lambda(0)+H4(0)/4-a(0)e(0)v(0)],
    H4=a^4-6a^2e^2+e^4.                                    (A.6)

The choice of C4 is a scalar gauge for computing the period, not the
actual field's constant. On D0 and P=0 the complete constant-response
laws of aa913544e84338bb make the scalar period independent of the
two old constants. Their entire forced descendants, not just their
leading harmonic, are kept in (A.4)--(A.6).

For E2 construct through j=5 using s_(2,2)=Z1,s_(4,4)=0 and set

    E2=U_(1,6)+U_(2,6)+G_(6,-4)^c/[10(zeta+1)]
               +G_(6,0)^c/[6(zeta+3)]+G_(6,4)^c/[2(zeta+5)].

For E3 reconstruct through j=7 with s_(2,2)=Z1,s_(4,4)=Z2,
s_(6,6)=0 and set

    E3=U_(1,8)-U_(2,8)+G_(8,-6)^c/[14(zeta+1)]
       +G_(8,-2)^c/[10(zeta+3)]+G_(8,2)^c/[6(zeta+5)]
                                +G_(8,6)^c/[2(zeta+7)],       (A.7)

with the full G_8=-sum_(a0=0)^6 Qhat_a0 V_(6-a0).
These are precisely the complete finite prescriptions in aa913.
The signed odd parameter poles below are rational coefficient
extractions. Their tags are not combined into physical odd-origin
wall equations.

Write G(zeta)=int rho_3 E3/zeta. The pole coefficients have definitions

    C9=6 Res_(zeta=-1)G, C1=2 Res_(zeta=-3)G.                 (A.8)

For the constant coefficient use the A07 convention
C0=int rho_3(e1-16e3), e_j=[zeta^j]_(zeta=infinity)E3.
Its equality with int rho_3 e1 uses A07's unaccepted zero third-degree
period. Either convention has the same explicit eighth/ninth source
contribution in (2.1); those terms have no e3 contribution.

Here is an independent check of the small pole interface, without
re-expanding the high-coefficient tables. At zeta=-3 set
L_s=partial_s+l+2u. The complete regular input to the first residue is

    V0 at tag0=(0,1), V1 at tag1=(3a,3e),
    V2 at tag0=(3tau u/2,[Vstar-8tau^2+4lu+4u^2+2u']/8),
    V2 at tag2=(3(2ae-v),3(J-V)).

Consequently the first particular residue at relative degree four is

    (Pc,Ps)=-(1/4)[Qhat_0 V2+Qhat_1 V1+Qhat_2 V0]_(tag2,-3). (A.9)

Its top cosine is -Pc. The full second-state residue is
K=Res_(-3)Z2=-2T_2 R2, R2=Res_(-3)E2; by accepted ca96 the
complete E2 period has no pole at -3, so K is periodic and
A_2 K=-2R2. Its homogeneous kernel is retained by (A.3) and the
accepted zero constant-response law.

To make the local Ps0 coefficient explicit, let
Wc=2ae-v and put
Dloc=[Qhat_1 V1+Qhat_2 V0]^s_(tag2,-3), the sine component
of that pair, using (A.4).
Then

    Ps0=(3/4)[(L_s^2+V0-tau^2)V
                         +2tau L_s Wc+tau'Wc]
             -3[R'+(4l+2u)R]/(4tau)-Dloc/4.                (A.10)

Indeed L_s J=R/tau+lJ, so

    (L_s^2+V0-tau^2)J
                  =Vstar J+[R'+(4l+2u)R]/tau.

Only Qhat_0 acting on the tag2 input of V2 contains J in (A.9).
This proves Ps=Ps0-(3/4)Vstar J, including every multiplier derivative.

Let R3=Res_(-3)E3 and define

    H3=R3+Ps(d1+d2)-K(d1-d2).                               (A.11)

This definition is an explicit finite extraction from (A.4)--(A.7).
The first residue section occurs at relative degree four. Its only
single fifth-wall shift into the final wall row has tag2 derivative
factor -1 and tag4 derivative factor +1 at zeta=-3. The second-wall
sine signs are -1,+1. It contributes exactly
-Ps(d1+d2)+K(d1-d2).
Fresh later divisors at this pole have tag 6-j, unreachable from a
harmonic newly introduced by a fifth or higher wall coefficient.
Thus R2,K and H3 retain all lower terms, with no additional fifth or
higher source hidden in H3. The raw pole in E3/zeta has the factor
-1/3, proving the C1 formula in (2.1).
The identity A_3(KI)=K A_1 I+I A_2 K and complete periodicity give
the printed integration-by-parts form of C1.

For L5, take the entire Rminus=Res_(-1)E2 from (A.4)--(A.7).
Extract its term H0 independent of J,J',J'',J''' before making
primitive substitutions, and put H00=H0-Vstar(d1+d2)/4. Accepted
ca96da6a801f83a9 proves exactly

    Hc=-5a^2+2e^2-V-Vstar/16+tau^2/2-lu/2-u^2-u'/4,
    int rho_2[Vstar(d1+d2)+4(H00-HcR-2I*R)]=0.              (A.12)

This specifies every term of L5. It is not an independently adjustable
function.

Let g1=[zeta^1]_(zeta=infinity)E2 and set B6=g1-S7.
The complete sixth/seventh dependence is

    g1=S7+4(e f_(1,6)-a f_(2,6))+g1low.                    (A.13)

The coefficient 4 comes from the difference
zeta(zeta+5)-zeta(zeta+1) in the forced degree-five harmonic and the
direct first-odd displacement. The accepted full P-zero scalar is
int rho_2 g1=0. Thus (A.13) defines Q7 and T7 with all terms present.

The complete seventh source enters E2 as zeta S7 and hence Z2 as
-zeta(zeta+5)/(zeta+4) T_2 S7. Its propagated degree-four column is
regular at -1,-3. The direct degree-two displacement in E3/zeta is

    s20 D7+(zeta+2)Z1 S7/zeta,
    s20=-[ell'+ell^2-zeta^2 tau^2+V0]/[4(zeta+1)].

At -1 its two residues are -Vstar/4 and -2J. Multiplying by 6 in
(A.8) proves the C9 formula in (2.1).
Define C9low as the coefficient of this FULL formula independent of
both seventh-wall coefficients; equivalently subtract these two
explicit contributions from the fully defined C9.
The eighth/ninth contribution to E3/zeta is
6(e f_(1,8)+a f_(2,8))+f_(1,9)-f_(2,9).
The factor 6 is the difference
zeta(zeta+7)-zeta(zeta+1), including the complete odd response.
Define C0low by subtracting exactly these displayed terms from C0.
No bulk term at this degree contains eighth/ninth coefficients.

These are coefficient extractions from the fixed original finite
source. They are not deformations or independent physical variations.
They independently justify the small-source algebra used in (2.1)--(2.7).
They do not establish the unaccepted full A07 rational collapse.

