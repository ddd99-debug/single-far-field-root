---
fact_id: ca96da6a801f83a9
problem_id: cb-uniqueness-20261010t153933z
author: stage11a
predecessors: [49bf9327e2f93d1d, edce6d1507222d53]
glossary_introduces: {}
external_refs: []
---

## statement
# Full second-period collapse and the remaining P-zero coefficient

Stage11 A05 corrected whole object. Execution backend: PHAROS.
Native status: AUTHOR_UNVERIFIED until an actual accepting fact_submit return.
This statement and WHOLE_PROOF.md are one proposed whole object. Its mathematical
inputs are accepted facts 49bf9327e2f93d1d and, for the separate source-current
test, edce6d1507222d53. The earlier B03 reflection draft is motivation only.

Fix k>0 and d in S^2 before choosing two original CB obstacles D_i: nonempty
bounded smooth one-sided embedded obstacles with path-connected material,
connected complete boundary Gamma_i and connected own exterior G_i.
Let p(x)=exp(ik d dot x) and U_i=p+s_i be their actual sound-soft
fields, locally H^1 up to their own walls, satisfying (Delta+k^2)U_i=0
throughout G_i and U_i=0 on the complete Gamma_i, with outgoing s_i.
Use the complete complex FF4 convention
s_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^(-2)), omega in S^2.
Let E be the unbounded connected component of G_1 intersect G_2.
Suppose Gamma_1 intersect Gamma_2 intersect boundary(E) contains
a smooth embedded closed orthogonal intersection curve gamma(s), of length L>0,
oriented by T=nu_1 cross nu_2. The material-to-fluid normals determine
e1=nu_2,e2=nu_1 and

 T'=x e1+y e2, e1'=-x T+tau e2, e2'=-y T-tau e1.

All coefficients are real smooth and L-periodic; tau is nowhere zero.
In the original tube gamma(s)+X e1+Y e2 write the actual walls as

 (X,Y)=(t,f1(s,t)), (-f2(s,t),t),   f_i=O(t^2).

Write a=f1,2, b=f1,3, c=f1,4, d1=f1,5 and
e=f2,2, f=f2,3, g=f2,4, d2=f2,5, where f_i,r=[t^r]f_i.
Every higher original wall coefficient is retained.

Use the COMPLETE second-period prescription of fact 49bf9327e2f93d1d,
with exactly its real tube gauge, full finite operators, both full wall
substitutions, complete forced function Z_n, and constant-response law.
Its symbols are fixed here by that accepted definition, rather than by
a proposed new expression. In particular

 delta=b+f, u=delta/tau, v=(f-b)/2,
 psi(s)=integral_0^s u, w=exp(2psi),
 h_j=sqrt(|tau(0)|/|tau|)exp(-(j+1)psi) for every integer j,
 ell0=-tau'/(2tau), rho2=w^2/tau,
 F(n)=integral_0^L rho2 E_n(0)/n.

E_n is the COMPLETE raw residual divided by (n+6)h_n, after solving
every lower row through n+5, with the full degree n+2 forced state and
the zero representative at degree n+4. Its definition is not only a
top-wall or bulk term. F(n) denotes its accepted rational extension;
negative arguments are algebraic tests, never physical origins.

Assume the entire D0 layer of the cited fact:

 psi(L)=0, K_new=0, J5+Z=0.

Here and throughout, primes mean s derivatives. The following explicit
functions also fix the entire D0 hypothesis and the coefficient in (E):
 
 Kc=x^2+y^2, l=ell0, Vstar=k^2+Kc/4-tau^2+l'+l^2,
 xi1=x'-tau y, xi2=y'+tau x,
 eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
 Saux=x xi2+y xi1, Eaux=x xi1-y xi2, T2=x eta2+y eta1,
 Jcal z=z''+4l z'+(Kc-9tau^2+4l'+4l^2)z,
 Gminus=xy(l'+l^2-tau^2)+Saux l+tau Eaux+Kc xy/4
                                      +T2/4+5xi1xi2/12,
 R=(v/2-ae)Vstar+[-a Jcal x+e Jcal y]/8
              +3tau(ay'+ex')/4+l tau(ay+ex)/4+Gminus/4,
 B=2(ag+ec)+(-2ae+3v)(a^2+e^2)-tau u(a^2-e^2)/2
    +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
    -3tau u(ay+ex)-tau u(x^2-y^2)-tau^2xy/2
    +u^2[-2ae-ax+ey+v+xy/2]
    +u[-2(ae)'-a'x+e'y+v']+v tau^2,
 Vaux=[(ae)'+(a'x-e'y)/2-v'/2
             +u(2ae+ax-ey-v-xy/2)]/tau
                      +3(ay+ex)/2+(x^2-y^2)/2,
 J5=integral_0^L(w/tau)(d1-d2), Z=integral_0^L(w/tau)B,
 K_new=4 integral_0^L(w/tau)R.

These agree with fact 49bf9327e2f93d1d. Define the periodic primitives

 I0(s)=integral_0^s (w/tau)(d1-d2+B),
 IR(s)=integral_0^s (w/tau)R, I=I0/w, J=IR/w.

Put H=a^4-6a^2e^2+e^4. Every derivative and primitive in these definitions
acts on the actual correlated geometric functions.

Proposed conclusion:

1. The complete rational function has the exact form

       F(n)=C0+Cminus/((n+1)(n+5)),                       (A)

   where
   Cminus=(315/8)[F(2)-F(4)],
   C0=[15F(4)-7F(2)]/8.
   It obeys F(n)=F(-n-6). No lower-state correction survives the complete
   periodic Green pairing on D0. Both constants scale by exp(-4psi(b0))
   when the marked origin is moved to b0.

2. For coefficient extraction choose the complete earlier homogeneous
   constant
   C(n)=-n^2(n+3)/(n+2) Lambda(0)-n/(n+2) V_old(0),
   where Lambda=w(a^2-e^2)/2 and V_old=w Vaux.
   Let e_j=[n^j]_(n=infinity) E_n(C(n)). This notation means the
   Laurent coefficient at parameter infinity; for j>=0 it is the
   coefficient of the polynomial part, never a Taylor coefficient at zero.
   The full high coefficients, before integration, are

       e6=e5=0,
       rho2 e4=-(w^2 H)'/24,
       rho2 e3=[-w^2 I(a^2-e^2/2)+I0 w a^2/2
                       -5w^2 H/24+w^2 a e v]'.          (B)

   The proof includes a finite coefficient certificate. These are
   periodic derivatives under D0, not nonnegative densities inferred
   from vanishing unsigned integrals.

3. PROOF.md gives a four-row finite residue prescription, using the full
   operators and all original coefficients through order five, for a
   function Rminus(s)=Res_(n=-1) E_n(C(n);s), with the same gauge as in part 2. Its complete scalar is

       Cminus=-4 integral_0^L rho2 Rminus.              (C)

   The exact fifth-wall contribution is

       -integral rho2 [Vstar(d1+d2)+8J(d1-d2)].         (D)

   All remaining terms are explicitly prescribed by the residue rows;
   none is an unspecified error. Equivalently, let H0 be the coefficient
   independent of J,J',J'',J''' in that same full residue expression and

       Hc=-5a^2+2e^2-Vaux-Vstar/16+tau^2/2
                                  -ell0 u/2-u^2-u'/4.

   Then the full expression modulo periodic derivatives is

       Cminus=-4 integral rho2 [H0-(Hc+2I)R].           (E)

   This contains a signed primitive pairing and a signed actual
   fifth-wall sum; no universal sign or P-zero rigidity is claimed.

4. If F_1=F_2 for the original unit-plane pair, its two actual real phases
   have two distinct positive even origins by the accepted entrance.
   Formula (A) then forces C0=Cminus=0. Consequently

       D0 and P not identically zero  ==> F_1 != F_2,  (F)

   where P(n)=(n+1)(n+3)(n+5)F(n) is the accepted second polynomial.
   Indeed P(n)=(n+3)[C0(n+1)(n+5)+Cminus].
   This closes the nonzero-P branch at AUTHOR_UNVERIFIED scope.
   It does not eliminate P identically zero.

5. The complete source companion, under the hypothetical equal-data pair,
   has the following exact normalization. Put
   q_i=partial_(nu_i)U_i on Gamma_i, delta_i=d dot nu_i,
   d_Ti=d-delta_i nu_i, and let F=F_1=F_2. Define
   Fgap=k/(16pi^2) integral_S2[1-(d dot omega)^2]|F|^2>0.
   Then on each COMPLETE own wall,

    integral_Gamma_i delta_i Im(conjugate(q_i)
                                d_Ti dot grad_Gamma_i q_i)=-k^2 Fgap.

   After a constant unit complex rotation of the same actual fields,
   write their first real and imaginary leading coefficients as alpha h_n
   and beta h_m, respectively, with n<m positive even, alpha>0, beta real
   nonzero. Put N=n+m, Delta=m-n, sigma_j=(-1)^(j/2), and
   D_T=d dot T, D_1=d dot e1, D_2=d dot e2. For each original signed
   collar |t|<epsilon define C_i(epsilon) as its contribution to the
   preceding wall integral. Define R_i(epsilon) as the contribution
   of its ENTIRE complementary own wall. As epsilon decreases to zero,

    C_1(epsilon)=2 alpha beta nm Delta epsilon^(N-1)/(N-1)
                       integral_0^L h_n h_m L_1 ds+O(epsilon^N),
    C_2(epsilon)=2 alpha beta nm Delta sigma_n sigma_m epsilon^(N-1)/(N-1)
                       integral_0^L h_n h_m L_2 ds+O(epsilon^N),

   where
    L_1=-(N+3)e D_1D_2+2a(D_2^2-D_1^2)-tau D_TD_1-u D_TD_2,
    L_2= (N+3)a D_1D_2+2e(D_2^2-D_1^2)+tau D_TD_2-u D_TD_1.

   Exactly R_i(epsilon)=-k^2 Fgap-C_i(epsilon), and
   R_1(epsilon)-R_2(epsilon)=C_2(epsilon)-C_1(epsilon).
   Thus each entire complementary-wall current tends to -k^2 Fgap<0.
   This supplies no contradiction on P identically zero.

No claim is made that the signed terms in (D)--(E) can be independently
assigned in an actual pair. No wall is modified, no physical counterpair
is constructed, no hidden-fluid field is identified across obstacles,
and no resonant component or source term is removed. All other X
geometries, general N, and general CB/SC remain OPEN.

## proof
# A05 complete corrected review proof

Execution backend: PHAROS. Native status: AUTHOR_UNVERIFIED pending acceptance.
This entire proof is one object with STATEMENT.md. It includes every carrying
appendix and the complete source companion. The earlier A04 source bytes are
preserved unchanged; CHANGELOG.md and exact unified diffs record the revision.
All source hashes below identify the standalone A05 file bytes.


<!-- BEGIN COMPLETE SOURCE: PROOF.md; SHA256 b432433bb08a02cb500b074778c924375aa9002cb4c1d4589e25812c549128ed -->

# Corrected proof: complete periodic reflection, cancellations, and source test

PHAROS. AUTHOR_UNVERIFIED pending native acceptance. This is one whole
argument. Its exact payload requires the separate main release before submission.
The carrying input is fact 49bf9327e2f93d1d at its entire D0 scope.
The source test additionally cites fact edce6d1507222d53 at its general
one-obstacle source/current scope, without importing its special circle
geometry. No external theorem is used.

## 1. Exact geometric notation and the full finite column

Use the original geometry in STATEMENT.md. Set

 Kc=x^2+y^2, V0=k^2+Kc/4, l=-tau'/(2tau), u=delta/tau,
 xi1=x'-tau y, xi2=y'+tau x,
 eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
 S=x xi2+y xi1, Eaux=x xi1-y xi2, T2=x eta2+y eta1,
 Vstar=V0-tau^2+l'+l^2.

The accepted first-forcing functions, written in this notation, are

 Jcal z=z''+4l z'+(Kc-9tau^2+4l'+4l^2)z,
 Gminus=xy(l'+l^2-tau^2)+Sl+tau Eaux+Kc xy/4
                                      +T2/4+5xi1xi2/12,
 R=(v/2-ae)Vstar+[-a Jcal x+e Jcal y]/8
              +3tau(ay'+ex')/4+l tau(ay+ex)/4+Gminus/4,

 B=2(ag+ec)+(-2ae+3v)(a^2+e^2)-tau u(a^2-e^2)/2
    +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
    -3tau u(ay+ex)-tau u(x^2-y^2)-tau^2xy/2
    +u^2[-2ae-ax+ey+v+xy/2]
    +u[-2(ae)'-a'x+e'y+v']+v tau^2,

 Vaux=[(ae)'+(a'x-e'y)/2-v'/2
             +u(2ae+ax-ey-v-xy/2)]/tau
                      +3(ay+ex)/2+(x^2-y^2)/2.

Put Q0scalar=d1-d2+B, I0'=w Q0scalar/tau, IR'=w R/tau,
with I0(0)=IR(0)=0. D0 says both primitives are periodic.
I=I0/w and J=IR/w obey I'=Q0scalar/tau-2uI and
J'=R/tau-2uJ. None is a free independently prescribed function.

For the exact real gauge W=h^(1/2)U, where
h=1-xX-yY, rho=xX+yY, D=partial_s-tau Jrot,
Jrot=-Y partial_X+X partial_Y, beta=D rho, the accepted operator is

 L=Delta_perp+D(h^(-2)D)+k^2+Kc/(4h^2)
                           +(D beta)/(2h^3)+5beta^2/(4h^4).       (1)

The entire raising-degree-a part is

 Q_a=(a+1)rho^a D^2+a(a+1)rho^(a-1)beta D
     +(a+1)Kc rho^a/4+a(a+1)rho^(a-1)D beta/4
     +5a(a-1)(a+1)rho^(a-2)beta^2/24+k^2 1_(a=0).               (2)

Zero-prefactor terms are omitted before any negative power.
Every derivative acts on its complete argument.

For reference, the finite coefficient construction uses real pairs
(c,s) at signed frequency n+q. Write T_n for

 T_n(c,s)=(c'+[l-(n+1)u]c-tau(n+q)s,
          s'+[l-(n+1)u]s+tau(n+q)c).

Multiplication by a linear form u0 X+v0 Y sends this pair to

 q+1: ((u0 c-v0 s)/2,(v0 c+u0 s)/2),
 q-1: ((u0 c+v0 s)/2,(-v0 c+u0 s)/2).

Denote that multiplication by M(u0,v0). In (2) replace rho,beta,D beta,D
by M(x,y),M(xi1,xi2),M(eta1,eta2),T_n, in the printed order, to obtain
Qhat_a(n). This definition includes the full k^2 potential, curvature
and mixed derivative terms.

Let V_0 have only offset zero, pair (0,1). At degree n+j, the source is
G_j=-sum_(a=0)^(j-2)Qhat_a(n)V_(j-2-a). Divide its pairs at
q=2-j,4-j,...,j-2 by (j-q)(2n+j+q). The resulting pairs p_(j,q)
are the harmonic-free particular. The complete lower-wall sums are

 U_1,k=sum_(j<k,q,1<=h<=k-j) A_(1,k-j,h) D_(j,q,h)(n)
                             [cos(hpi/2)c_(j,q)+sin(hpi/2)s_(j,q)],
 U_2,k=sum_(j<k,q,1<=h<=k-j) A_(2,k-j,h) D_(j,q,h)(n)
                 [cos((q+h)pi/2)c_(j,q)+sin((q+h)pi/2)s_(j,q)],

 A_(i,m,h)=sum_(a1+...+ah=m, a_l>=1) product_l f_(i,a_l+1),
 D_(j,q,h)(n)=sum_(v=0)^h(-1)^(h-v)
           binom(n+(j+q)/2,v) binom((j-q)/2,h-v).                 (3)

Binomial coefficients mean falling-factorial polynomials. Set
c_(j,j)=-U_1,j-sum_(q<j)p^c_(j,q). For odd j set

 s_(j,j)=-sin(jpi/2)[U_2,j+sum_(q<j)sin(qpi/2)p^s_(j,q)].

The even sine coefficients are the COMPLETE forced Z_n(C) at j=2
and the zero representative at j=4. Thus the last odd section j=5
is rebuilt with every forced term. The final scalar is

 E_n=U_1,6+U_2,6+G^c_(6,-4)/[10(n+1)]
                    +G^c_(6,0)/[6(n+3)]+G^c_(6,4)/[2(n+5)].     (4)

Equations (1)--(4) are the complete accepted prescription, not an
angular truncation of some larger row.

## 2. Formal signed columns and the full Green identity

First choose any positive even n and put m=-n-6. Construct both finite
columns through relative degree five using (1)--(4), initially with
C=0. At m none of m+1,...,m+5 vanishes. A mode of degree m+j and
frequency m+q means R^(m+j)cos((m+q)theta) or its sine on R>0.
It is a finite Laurent expression in the transverse coordinates.
Negative degrees are mathematical test functions only.

The Laplacian multiplier is still (j-q)(2m+j+q). Taylor substitution
of a negative integer complex power uses the same finite
falling-factorial coefficients in (3). All normalized lower PDE and
wall identities are rational coefficient identities in n, and hold
at every positive even n by fact 49bf. Clearing their denominators
extends these identities to m. Hence both columns solve EVERY lower
equation needed here, including the forced relative degree-four
compatibility. The entire Z_m is periodic because I0,IR,w are periodic.
The signed column has not been replaced by a homogeneous one.

Call the two columns A and B. Their leading terms are
h_n R^n sin(n theta) and h_m R^m sin(m theta). Put r_n=n+6=-m,
r_m=m+6=-n and sigma_j=(-1)^(j/2). Then
sigma_m=-sigma_n, sigma_(r_n)=sigma_m, sigma_(r_m)=sigma_n.
Let G_n,G_m denote the full NEXT bulk sources and S_n,i,S_m,i
the first unused wall coefficients. More precisely,

 L A=-G_n+terms of degree >=n+5,
 L B=-G_m+terms of degree >=m+5,

where G_n has degree n+4, and the wall residuals start at n+6 and
m+6 respectively. Their raw compatibilities are

 R_n=Pi_(r_n)G_n+r_n(S_n,1-sigma_m S_n,2)=r_n h_n E_n,
 R_m=Pi_(r_m)G_m+r_m(S_m,1-sigma_n S_m,2)=r_m h_m E_m,             (5)

where Pi_j means integration against sin(jtheta) on [0,pi/2].
The projection formula follows by angular integration by parts even
for the signed Laurent functions. The actual wall graph parameter
and polar radius differ by a factor 1+O(R^2); the first unused
wall coefficient is therefore unchanged.

In the coordinates (s,X,Y), set v=(1,tau Y,-tau X), so D=v dot grad
and div v=0. The REAL multiplication potential in (1) cancels in

 B L A-A L B=div J,
 J=B grad_perp A-A grad_perp B
                       +v h^(-2)(B D A-A D B).                  (6)

The transverse gradient has zero s component. Formula (6) is an exact
product-rule identity for the full tubular operator.

Integrate over the ACTUAL moving angular sector between the two walls
and the WHOLE periodic s circle, then take the coefficient of R^(-1)
in the radial integrand. This can be justified by applying the product
rule on a small annular sector and comparing its finite Laurent
expansion. There is no logarithmic term in any coefficient involved.
A radial total derivative has zero R residue. The complete s derivative
integrates to zero by periodicity, including the two forced primitives.
Differentiating the moving angular endpoints supplies exactly the
lateral conormal terms of the actual walls.

On the first wall the outward-fluid leading normal derivatives of A,B
are -n h_n R^(n-1),-m h_m R^(m-1). On the second they are
n sigma_n h_n R^(n-1),m sigma_m h_m R^(m-1).
The residue of the lateral flux is consequently

 m h_m(S_n,1-sigma_m S_n,2)
                 -n h_n(S_m,1-sigma_n S_m,2).                   (7)

No other lateral term contributes to this coefficient. Every wall value
of lower degree is zero. Corrections to the transverse normal or measure
raise degree. In the D conormal term, v dot normal is O(R), whereas a
leading transverse derivative lowers degree by one; that contribution
is at least two degrees higher. Corrections to wall tangential motion
also raise degree because f_i=O(R^2).

The first volume residuals paired with the opposite leading terms are
the only terms of degree -1 after multiplication by the polar measure R.
Since sin(mtheta)=-sin(r_n theta) and
sin(ntheta)=-sin(r_m theta), their angular coefficient is

 h_m Pi_(r_n)G_n-h_n Pi_(r_m)G_m.                              (8)

Moving the endpoints by O(R) changes only higher powers here.
Equating (7) and (8) and using r_n=-m,r_m=-n gives

 integral_0^L [h_m R_n-h_n R_m]ds=0.                           (9)

The exact normalization is

 h_n h_m=|tau(0)|/|tau| exp(4psi)=tau(0)rho2.

Inserting (5) into (9) gives
nm tau(0)[F(m)-F(n)]=0. The factor is nonzero. Thus F(n)=F(-n-6)
at all positive even n. Both sides are the accepted rational expressions;
clearing denominators gives a polynomial with infinitely many roots,
which is the zero polynomial. This proves the proposed rational reflection.

All lower-state terms, both wall orientations, and the full bulk operator
have appeared explicitly. There is no discarded correction on D0.
An arbitrary smooth periodic last representative adds the normalized
integral of a full transport derivative, which is zero by fact 49bf's
constant/representative law. An earlier integration constant contributes
the complete shifted first column and its accepted zero first period.
These facts permit arbitrary legal representatives in the pairing.

## 3. Highest COMPLETE coefficients and their exact derivative primitives

The accepted response to C is zero after the full period. We may therefore
choose the following rational, n-dependent constant for calculation:

 C=-n^2(n+3)/(n+2)Lambda(0)-n/(n+2)V_old(0),

where Lambda=w(a^2-e^2)/2 and V_old=w Vaux. This is an allowed homogeneous
constant for each physical n and an algebraic choice in the rational
extension. Write A2=(a^2-e^2)/2. The entire forced coefficient becomes

 Z_n=-n(n+3)/(n+2)I-n^2(n+3)/(n+2)A2
                       -2n/((n+1)(n+2))J-n/(n+2)Vaux.          (10)

In particular, through the powers required for the high coefficient,

 Z_n=-A2 n^2-(A2+I)n+(2A2-I-Vaux)
                        +(-4A2+2I-2J+2Vaux)n^(-1)+O(n^(-2)).
                                                                    (11)

This expansion keeps the primitive J even though it cancels from the
final high coefficients.

Every expression [n^j] in this proof and its coefficient certificate
denotes [n^j]_(n=infinity), the Laurent coefficient of the indicated
rational function at parameter infinity. For nonnegative j this is the
coefficient of its polynomial part, not a Taylor coefficient at n=0.
The separate Res_(n=-1) operation in Section 5 means the coefficient of
(n+1)^(-1) in the local Laurent expansion at that finite parameter pole.

Here is a finite algebraic way to check the expansion without inferring
anything from sampled n. For the relative section j retain powers
n^p with p>=j-3. Use

 [(j-q)(2n+j+q)]^(-1)
 =sum_(r>=0) (-1)^r(j+q)^r /
                       [(j-q)2^(r+1)n^(r+1)]                 (12)

through exactly the needed power, the finite polynomial (3), and the
differentiation rule tau'=-2l tau. Only (11) is needed from Z_n.
Every discarded term in a wall shift of degree 6 has degree at most 2
in n. A particular inverse increases n degree by at most one from its
input, while its relative degree increases by at least two. Thus a term
discarded in any earlier row also cannot reach [n^3]E_n through a later
bulk or wall step. This proves that the truncation is EXACT for e6,e5,e4,e3.

COEFFICIENT_CERTIFICATE.txt prints the separate complete wall and bulk
coefficients produced by these finite rules. In that certificate
a1,a2,... denote s derivatives (not the obstacle indices);
k2=k^2, l=ell0, I=I0/w, V=Vaux. It is a finite algebraic certificate,
not numerical evidence or an appeal to a computation being rerun.
For its two top rows the table is particularly short:

 power 6: wall=0, bulk=0;
 power 5: wall=-ae(a^2-e^2)(u^2-tau^2)/12,
          bulk= ae(a^2-e^2)(u^2-tau^2)/12.

At power four the terms containing I, all curvature terms, v, l,
u' and mixed derivatives cancel between the two printed columns.
Their sum is exactly

 e4=-tau[u(a^4-6a^2e^2+e^4)
                  +a^3a'-3aa'e^2-3a^2ee'+e^3e']/6
    =-tau(H'+4uH)/24.                                      (13)

For clarity the remaining power-three sum has the following fully
expanded numerator; a prime notation replaces the derivative suffixes
of the certificate:

 -12e3=
 36I a^2 tau u+12I aa'tau-24I e^2 tau u-12I ee'tau
       +12I'a^2tau-6I'e^2tau
 +12a^5e+13a^4tau u-18a^4v+4a^3a'tau+12a^3e^3
       +6a^3e tau^2+12a^3e u^2+12a^3e'u-12a^3g
 +18a^3tau u y+6a^3u^2x+12a^2a'eu+6a^2a'e'
       +6a^2a'tau y+6a^2a'u x-12a^2ce-6a^2d1+6a^2d2
 -63a^2e^2tau u-18a^2e^2v-24a^2ee'tau
       +18a^2e tau u x-6a^2e u^2y+6a^2e'tau x-6a^2e'u y
 -6a^2tau^2v+3a^2tau^2xy+6a^2tau u x^2-6a^2tau u y^2
       -6a^2u^2v-3a^2u^2xy-6a^2u v'
 -30aa'e^2tau-48ae tau u v-12ae tau v'
       -12ae'tau v-12a'e tau v+10e^4tau u+10e^3e'tau.        (14)

Substituting the displayed COMPLETE B in Section 1 reorganizes (14) as

 e3=-tau[(I(a^2-e^2/2))'+4uI(a^2-e^2/2)]
       +tau I(aa'+u a^2)+(a^2/2)Q0scalar
       +5e4+tau[(aev)'+4u aev].                            (15)

This is an equality before integrating. For example its d1,d2 terms
are a^2(d1-d2)/2; its c,g terms are a^2(ag+ec); the u^2 and u-derivative
groups are respectively the complete u^2 and u groups in a^2B/2.
The residual pure a,e groups are precisely 5e4 and the derivative of aev.
Equation (14), together with the full definition of B, checks every group.

Since w'=2uw and I0'=w Q0scalar/tau,

 w^2 I(aa'+u a^2)+w^2 a^2 Q0scalar/(2tau)
                         =(I0 w a^2/2)'.

Multiplying (13),(15) by rho2 yields exactly the derivative formulas
in STATEMENT.md. The second primitive can also be shortened to

             rho2 e3=[w^2(aev-A2 I-5H/24)]'.                (16)

Every function in (16) is periodic on D0. Therefore these terms have
ZERO complete periodic integral, with no sign assertion.

## 4. Exact rational form and its actual two-origin consumer

Fact 49bf gives a denominator dividing (n+1)(n+3)(n+5) and numerator
degree at most eight. Set z=n+3. Reflection says that F is even in z.
The denominator is z(z^2-4), an odd polynomial in z; its numerator is
therefore odd. It has the form z times a polynomial in z^2 of degree
at most three. Division gives

 F=A4 z^4+A2hat z^2+A0hat+Aminus/(z^2-4).                  (17)

The power-five cancellation of E_n proves that the n^4 coefficient
of F is zero, so A4=0. The complete power-three integral of E_n is
zero by (16), so the n^2 coefficient of F is zero, and A2hat=0.
The power-four derivative in (13) is consistent with, and independently
checks, the absence of an odd cubic term. Thus (17) is exactly (A).
Evaluating it at n=2,4 gives the constants in STATEMENT.md.

For n>=2, (n+1)(n+5) is strictly increasing and positive.
If Cminus is nonzero, (A) is strictly monotone there. If Cminus is
zero and C0 is nonzero it never vanishes. Hence every nonzero F has
at most one positive even zero.

More precisely, for any distinct n,m>=2,

 (F(n)-F(m))/(n-m)
   =-Cminus(n+m+6)/[(n+1)(n+5)(m+1)(m+5)].

This is an exact signed divided difference of the complete period.

The actual entrance of fact 49bf supplies two independent real phases,
each of finite positive even order. Their leading coefficients at a
fixed order are real constant multiples of the same h_n; eliminating
one leading coefficient yields two distinct origins. Both must be
zeros of the COMPLETE second period. They therefore force C0=Cminus=0.
This proves (F) within this author argument; it is not only a numerical
polynomial-degree observation.

All marked-origin scalings follow from the accepted exact constant-column
response and the common factor exp(-4psi(b0)) in F. In particular the
new two scalar zero conditions are independent of that choice.

## 5. The COMPLETE remaining pole coefficient

This section evaluates the coefficient that could still carry a P-zero
rigidity. It does not append a higher period.

Define Qhat_a^- by setting n=-1 in the complete coefficient operators
of Section 1. Thus T^- at offset q has l as its logarithmic derivative
and signed frequency q-1. This is parameter-residue algebra only;
n=-1 is NOT interpreted as a physical or signed even origin.
Keep the offset tags distinct throughout this parameter residue. At the
odd parameter -1 the normalized even-origin wall formulas are not actual
ray traces, so coincident positive/negative trigonometric functions must
not be used to impose an extra physical wall equation. Only the rational
coefficient prescription is continued at this pole.

Let Vlead have only offset zero, pair (0,1), and let A_0=A_1=0.
For j=2,3,4,5 define

 G_j^res=-sum_(a=0)^(j-2)Qhat_a^- A_(j-2-a),
 Edge_j=-Qhat_(j-2)^- Vlead.

For q=2-j,4-j,...,j-2 prescribe particular residue pairs

 p_(j,2-j)^res=(Edge_j)_(2-j)/[2(j-(2-j))],
 p_(j,q)^res=(G_j^res)_q/[(j-q)(j+q-2)]  for q>2-j.       (18)

At the first offset G_j^res is zero: every incoming residue begins at
relative degree two and has offset at least 4-j after the raising
operator. The only regular source that can reach 2-j is the origin
Vlead. Therefore (18) is the residue of its simple n+1 divisor.
There is no divided zero or omitted pole.

Define U_i,k^res by the complete finite wall sums (3), with the A_j
in place of V_j and D_(j,q,h)(-1) in place of D_(j,q,h)(n).
Append the cosine and odd sine harmonics by the SAME wall formulas
of Section 1. The even sine residues are

                 (A_2)^s_2=2J,   (A_4)^s_4=0.           (19)

For example the first particular is (A_2)^s_0=-Vstar/4 and
(A_2)^c_0=0. The latter zero uses 2tau l+tau'=0.
Equations (18)--(19) include all derivatives of J and all forced
odd responses; no pole state is made homogeneous.

Set

 G_6^res=-sum_(a=0)^4Qhat_a^- A_(4-a), Edge_6=-Qhat_4^- Vlead,

 Rminus=U_1,6^res+U_2,6^res
       +(Edge_6)^c_(-4)/10+(G_6^res)^c_0/12+(G_6^res)^c_4/8.   (20)

This is the entire Res_(n=-1)E_n. The rational denominator audit in
fact 49bf ensures all poles are simple. Formula (18) also proves this
directly at the pole in question. All quantities in (20) are finite
arithmetic operations and s derivatives on the original coefficients.

The residue of F at -1 is -integral rho2 Rminus, since 1/n=-1 there.
The residue of 1/((n+1)(n+5)) is 1/4. This proves (C).

Only residue sections starting at relative degree two can enter the
wall sums. Consequently sixth and seventh wall coefficients do not
enter (20). The fifth coefficients can enter only by the first wall
shift of A_2. Its two sine tags give

 Rminus|_fifth=Vstar(d1+d2)/4+2J(d1-d2).                 (21)

Indeed D_(2,0,1)(-1)=-1 and its sine residue is -Vstar/4;
D_(2,2,1)(-1)=1 and its sine residue is 2J. The latter tag has the
opposite second-wall sine sign. No earlier residue contains a fifth
coefficient. This proves the full contribution (D) without setting
any physical wall coefficient independently.

For a compact integration-by-parts version, expand the FINITE (20) as

 Rminus=H0+A0J+A1J'+A2J''+A3J''',

where H0,A0,...,A3 are obtained by ordinary coefficient extraction.
This extraction is from the formula, not a change to the original J.
The full expanded expression is printed in FULL_POLE_EXPANSION.txt.
For checking the highest derivative terms,

 A3=tau/16,
 A2=-ae/2-ax/4+ey/4-ltau/8+tau u/8+v/4+xy/8,

 A1=6a^2tau-3e^2tau+(ae)'-l ae
    -alx/2-ax'/4+a'x/2+9a tau y/4
    +ely/2+ey'/4-e'y/2+9e tau x/4
    +tau(k^2+l^2-l'-9tau^2)/16-ltau u/4+tau u'/4
    +(lv-v')/2+lxy/4+(xy)'/8+tau(49x^2-47y^2)/64.

Let Dstar z=-z'-(4u+2l)z; this is the exact adjoint of s
differentiation under rho2 ds. Substitution of (18)--(20) gives

 A0+Dstar A1+Dstar^2 A2+Dstar^3 A3
       =2Q0scalar+R/2+tau(Hc'+2uHc),                     (22)

 Hc=-5a^2+2e^2-Vaux-Vstar/16+tau^2/2-lu/2-u^2-u'/4.

The full polynomial in the appendix and the definitions of B,R,Vaux
make (22) a finite displayed differential identity. Its terms
in a'',e'',v'' cancel against -tau(Vaux'+2uVaux); its remaining
curve-only difference is

 -tau/32 [4k^2u+4l^2u+4ll'+72l tau^2+32lu^2+16lu'
   +20l'u+2l''-36tau^2u+64u^3+80uu'
                          +uKc+8u''+xx'+yy'],

which equals tau(D+2u)[-Vstar/16+tau^2/2-lu/2-u^2-u'/4].
This displays the final cancellation explicitly.

Now integrate (22) against rho2 J. Periodicity and the actual primitive
identities give

 integral rho2 J R=integral IR IR'=0,
 integral rho2 J Q0scalar=integral IR I0'
                                      =-integral rho2 I R,
 integral rho2 J tau(Hc'+2uHc)=-integral rho2 Hc R.

Combining these with (20) proves the complete formula (E).

## 6. What P identically zero actually requires, and the sign test

The exact remaining conditions are C0=Cminus=0. Write S5=d1+d2.
The second one has the explicit form

 0=-integral rho2 Vstar S5
       -4 integral rho2 [H00-Hc R]+8 integral I0 IR',       (23)

where H00=H0-Vstar S5/4 is defined by the full residue prescription
(18)--(20). There is no unspecified residual in this definition.

Equation (23) is NOT a signed-square identity. Its first term contains
the actual fifth-wall sum multiplied by

 Vstar=k^2+(x^2+y^2)/4-tau^2+l'+l^2.

The last term is the signed primitive pairing of the two earlier full
forcing states. Neither its sign nor that of the first term is prescribed
by D0. The middle term retains every curved, mixed, gauge and lower-wall
contribution through (18)--(20). A claim that any of these actual
functions can be chosen independently would be unjustified, and is not
used here. Likewise no pointwise vanishing follows from (23).

The specific attempted rigidity was: use a highest complete coefficient
of P=0 as a nonzero signed integral. The coefficients above the two
remaining scalars are periodic derivatives identically, even before
assuming P=0. They cannot give that rigidity. The remaining full scalar
exhibits the signed terms (23); no argument here makes it positive or
converts its vanishing into a geometric classification.

This is a concrete failure of that proposed SIGN DERIVATION, not a
counterexample to rigidity of an actual equal-data geometry. The
restricted logical test is inconclusive about the truth of a deeper
rigidity theorem. No physical counterpair or independently assigned
correlated wall data have been constructed.

## 7. Distinct original-source test and precise unpaid arrow

The full new local source calculation is SOURCE_CURRENT_TEST.md.
It combines the accepted strict whole-wall identity of
edce6d1507222d53 with the actual two-phase orders n<m, computes the
complete leading normal-source phase current on each original signed
collar, and keeps the whole remaining-wall integral. Its leading
geometric weights include tau, u, both quadratic wall curvatures and
the three components of the FIXED incident direction in the actual
frame. They have no proved sign.

For both original walls the exact remaining current tends, as the
collar shrinks, to -k^2 Fgap<0. Thus the collar calculation does not
contradict the original source. In particular the local cancellations
in Sections 2--6 do not justify deleting or assigning a nonnegative
sign to the rest of either original wall.

The useful advance is the entire nonzero-P exclusion (F), at author
scope. The P-zero assignment's final rigidity/source arrow is still
unpaid: derive a constraint on the ACTUAL correlated terms in (23),
or on the COMPLETE remaining-wall phase currents, that rules out the
two original physical phases. A symmetry identity, a polynomial degree
claim, or another unsigned necessary integral alone does not do this.

<!-- END COMPLETE SOURCE: PROOF.md -->

<!-- BEGIN COMPLETE SOURCE: COEFFICIENT_CERTIFICATE.txt; SHA256 b2c81230bca75bb7f8e4880df9c7abb8528a6d2b1bdaa2096e28ec1fde08043b -->

# Exact finite expansion certificate, AUTHOR_UNVERIFIED

# W_p=[n^p]_(n=infinity)(U1,6+U2,6), B_p=[n^p]_(n=infinity)(complete projected bulk)
# All coefficients are Laurent coefficients at parameter infinity, never Taylor coefficients at zero.

W6 = 0

B6 = 0

W5 = -a*e*(a - e)*(a + e)*(-tau + u)*(tau + u)/12

B5 = a*e*(a - e)*(a + e)*(-tau + u)*(tau + u)/12

W4 = (6*I*a*e*tau**2 - 6*I*a*e*u**2 - 2*a**4*tau*u - 2*a**3*a1*tau + 2*a**3*e*l*u + 9*a**3*e*tau**2 - 3*a**3*e*u**2 + a**3*e*u1 + 2*a**3*e1*u - a**3*tau**2*x + 2*a**3*tau*u*y + a**3*u**2*x + 6*a**2*a1*e*u + 12*a**2*e**2*tau*u + 6*a**2*e*e1*tau + 3*a**2*e*tau**2*y + 6*a**2*e*tau*u*x - 3*a**2*e*u**2*y + 3*a**2*tau**2*v - 3*a**2*u**2*v + 6*a*a1*e**2*tau - 2*a*e**3*l*u - 9*a*e**3*tau**2 + 3*a*e**3*u**2 - a*e**3*u1 - 6*a*e**2*e1*u + 3*a*e**2*tau**2*x - 6*a*e**2*tau*u*y - 3*a*e**2*u**2*x - 2*a1*e**3*u - 2*e**4*tau*u - 2*e**3*e1*tau - e**3*tau**2*y - 2*e**3*tau*u*x + e**3*u**2*y - 3*e**2*tau**2*v + 3*e**2*u**2*v)/12

B4 = -(6*I*a*e*tau**2 - 6*I*a*e*u**2 + 2*a**3*e*l*u + 9*a**3*e*tau**2 - 3*a**3*e*u**2 + a**3*e*u1 + 2*a**3*e1*u - a**3*tau**2*x + 2*a**3*tau*u*y + a**3*u**2*x + 6*a**2*a1*e*u + 3*a**2*e*tau**2*y + 6*a**2*e*tau*u*x - 3*a**2*e*u**2*y + 3*a**2*tau**2*v - 3*a**2*u**2*v - 2*a*e**3*l*u - 9*a*e**3*tau**2 + 3*a*e**3*u**2 - a*e**3*u1 - 6*a*e**2*e1*u + 3*a*e**2*tau**2*x - 6*a*e**2*tau*u*y - 3*a*e**2*u**2*x - 2*a1*e**3*u - e**3*tau**2*y - 2*e**3*tau*u*x + e**3*u**2*y - 3*e**2*tau**2*v + 3*e**2*u**2*v)/12

W3 = (-288*I*a**2*tau*u - 96*I*a*a1*tau + 96*I*a*e*l*u + 432*I*a*e*tau**2 - 144*I*a*e*u**2 + 48*I*a*e*u1 + 96*I*a*e1*u - 48*I*a*tau**2*x + 96*I*a*tau*u*y + 48*I*a*u**2*x + 96*I*a1*e*u + 192*I*e**2*tau*u + 96*I*e*e1*tau + 48*I*e*tau**2*y + 96*I*e*tau*u*x - 48*I*e*u**2*y + 48*I*tau**2*v - 48*I*u**2*v - 96*I1*a**2*tau + 96*I1*a*e*u + 48*I1*e**2*tau + 48*V*a*e*tau**2 - 48*V*a*e*u**2 - 96*a**5*e - 104*a**4*tau*u + 144*a**4*v - 32*a**3*a1*tau - 96*a**3*e**3 - 8*a**3*e*k2 - 8*a**3*e*l**2 + 32*a**3*e*l*u - 8*a**3*e*l1 + 192*a**3*e*tau**2 - 168*a**3*e*u**2 + 16*a**3*e*u1 - 2*a**3*e*x**2 - 2*a**3*e*y**2 - 16*a**3*e1*l - 64*a**3*e1*u - 8*a**3*e2 + 96*a**3*g - 16*a**3*l*u*x - 40*a**3*tau**2*x - 104*a**3*tau*u*y - 8*a**3*tau*y1 - 48*a**3*u**2*x - 8*a**3*u*x1 - 8*a**3*u1*x - 48*a**2*a1*e*l - 96*a**2*a1*e1 - 96*a**2*a1*tau*y - 96*a**2*a1*u*x - 24*a**2*a2*e + 96*a**2*c*e + 48*a**2*d1 - 48*a**2*d2 + 504*a**2*e**2*tau*u + 144*a**2*e**2*v + 192*a**2*e*e1*tau + 48*a**2*e*l*u*y + 120*a**2*e*tau**2*y - 24*a**2*e*tau*u*x - 24*a**2*e*tau*x1 + 48*a**2*e*u**2*y + 24*a**2*e*u*y1 + 24*a**2*e*u1*y - 96*a**2*e1*tau*x + 96*a**2*e1*u*y + 48*a**2*l*u*v + 24*a**2*tau**3*u + 192*a**2*tau**2*v - 48*a**2*tau**2*x*y - 24*a**2*tau*u**3 - 96*a**2*tau*u*x**2 + 96*a**2*tau*u*y**2 + 48*a**2*u**2*v + 48*a**2*u**2*x*y + 96*a**2*u*v1 + 24*a**2*u1*v - 48*a*a1**2*e + 240*a*a1*e**2*tau - 96*a*a1*e*tau*x + 96*a*a1*e*u*y + 24*a*a1*tau**3 - 24*a*a1*tau*u**2 + 96*a*a1*u*v + 8*a*e**3*k2 + 8*a*e**3*l**2 - 32*a*e**3*l*u + 8*a*e**3*l1 - 240*a*e**3*tau**2 + 72*a*e**3*u**2 - 16*a*e**3*u1 + 2*a*e**3*x**2 + 2*a*e**3*y**2 + 48*a*e**2*e1*l - 96*a*e**2*e1*u + 24*a*e**2*e2 + 48*a*e**2*l*u*x + 120*a*e**2*tau**2*x - 120*a*e**2*tau*u*y + 24*a*e**2*tau*y1 + 24*a*e**2*u*x1 + 24*a*e**2*u1*x + 48*a*e*e1**2 + 96*a*e*e1*tau*y + 96*a*e*e1*u*x - 48*a*e*tau**2*x**2 + 48*a*e*tau**2*y**2 + 384*a*e*tau*u*v + 96*a*e*tau*u*x*y + 96*a*e*tau*v1 + 48*a*e*u**2*x**2 - 48*a*e*u**2*y**2 - 24*a*e1*tau**2*u + 96*a*e1*tau*v + 24*a*e1*u**3 + 48*a*g*tau**2 - 48*a*g*u**2 + 12*a*tau**4*x - 12*a*tau**3*u*y - 48*a*tau**2*u**2*x + 48*a*tau**2*v*y + 12*a*tau*u**3*y + 96*a*tau*u*v*x + 12*a*u**4*x - 48*a*u**2*v*y + 16*a1*e**3*l - 32*a1*e**3*u + 48*a1*e**2*e1 + 48*a1*e**2*tau*y + 48*a1*e**2*u*x + 24*a1*e*tau**2*u + 96*a1*e*tau*v - 24*a1*e*u**3 + 8*a2*e**3 - 48*c*e*tau**2 + 48*c*e*u**2 - 80*e**4*tau*u - 80*e**3*e1*tau - 16*e**3*l*u*y - 40*e**3*tau**2*y - 40*e**3*tau*u*x + 8*e**3*tau*x1 - 8*e**3*u*y1 - 8*e**3*u1*y + 48*e**2*e1*tau*x - 48*e**2*e1*u*y - 48*e**2*l*u*v + 24*e**2*tau**3*u - 144*e**2*tau**2*v + 24*e**2*tau**2*x*y - 24*e**2*tau*u**3 + 48*e**2*tau*u*x**2 - 48*e**2*tau*u*y**2 - 24*e**2*u**2*x*y - 48*e**2*u*v1 - 24*e**2*u1*v + 24*e*e1*tau**3 - 24*e*e1*tau*u**2 - 96*e*e1*u*v + 12*e*tau**4*y + 12*e*tau**3*u*x - 48*e*tau**2*u**2*y + 48*e*tau**2*v*x - 12*e*tau*u**3*x - 96*e*tau*u*v*y + 12*e*u**4*y - 48*e*u**2*v*x + 3*tau**5*u - 10*tau**3*u**3 + 3*tau*u**5)/96

B3 = -(96*I*a*e*l*u + 432*I*a*e*tau**2 - 144*I*a*e*u**2 + 48*I*a*e*u1 + 96*I*a*e1*u - 48*I*a*tau**2*x + 96*I*a*tau*u*y + 48*I*a*u**2*x + 96*I*a1*e*u + 48*I*e*tau**2*y + 96*I*e*tau*u*x - 48*I*e*u**2*y + 48*I*tau**2*v - 48*I*u**2*v + 96*I1*a*e*u + 48*V*a*e*tau**2 - 48*V*a*e*u**2 - 8*a**3*e*k2 - 8*a**3*e*l**2 + 32*a**3*e*l*u - 8*a**3*e*l1 + 240*a**3*e*tau**2 - 72*a**3*e*u**2 + 16*a**3*e*u1 - 2*a**3*e*x**2 - 2*a**3*e*y**2 - 16*a**3*e1*l + 32*a**3*e1*u - 8*a**3*e2 - 16*a**3*l*u*x - 40*a**3*tau**2*x + 40*a**3*tau*u*y - 8*a**3*tau*y1 - 8*a**3*u*x1 - 8*a**3*u1*x - 48*a**2*a1*e*l + 96*a**2*a1*e*u - 48*a**2*a1*e1 - 48*a**2*a1*tau*y - 48*a**2*a1*u*x - 24*a**2*a2*e + 48*a**2*e*l*u*y + 120*a**2*e*tau**2*y + 120*a**2*e*tau*u*x - 24*a**2*e*tau*x1 + 24*a**2*e*u*y1 + 24*a**2*e*u1*y - 48*a**2*e1*tau*x + 48*a**2*e1*u*y + 48*a**2*l*u*v + 24*a**2*tau**3*u + 144*a**2*tau**2*v - 24*a**2*tau**2*x*y - 24*a**2*tau*u**3 - 48*a**2*tau*u*x**2 + 48*a**2*tau*u*y**2 + 24*a**2*u**2*x*y + 48*a**2*u*v1 + 24*a**2*u1*v - 48*a*a1**2*e - 96*a*a1*e*tau*x + 96*a*a1*e*u*y + 24*a*a1*tau**3 - 24*a*a1*tau*u**2 + 96*a*a1*u*v + 8*a*e**3*k2 + 8*a*e**3*l**2 - 32*a*e**3*l*u + 8*a*e**3*l1 - 240*a*e**3*tau**2 + 72*a*e**3*u**2 - 16*a*e**3*u1 + 2*a*e**3*x**2 + 2*a*e**3*y**2 + 48*a*e**2*e1*l - 96*a*e**2*e1*u + 24*a*e**2*e2 + 48*a*e**2*l*u*x + 120*a*e**2*tau**2*x - 120*a*e**2*tau*u*y + 24*a*e**2*tau*y1 + 24*a*e**2*u*x1 + 24*a*e**2*u1*x + 48*a*e*e1**2 + 96*a*e*e1*tau*y + 96*a*e*e1*u*x - 48*a*e*tau**2*x**2 + 48*a*e*tau**2*y**2 + 96*a*e*tau*u*x*y + 48*a*e*u**2*x**2 - 48*a*e*u**2*y**2 - 24*a*e1*tau**2*u + 24*a*e1*u**3 + 48*a*g*tau**2 - 48*a*g*u**2 + 12*a*tau**4*x - 12*a*tau**3*u*y - 48*a*tau**2*u**2*x + 48*a*tau**2*v*y + 12*a*tau*u**3*y + 96*a*tau*u*v*x + 12*a*u**4*x - 48*a*u**2*v*y + 16*a1*e**3*l - 32*a1*e**3*u + 48*a1*e**2*e1 + 48*a1*e**2*tau*y + 48*a1*e**2*u*x + 24*a1*e*tau**2*u - 24*a1*e*u**3 + 8*a2*e**3 - 48*c*e*tau**2 + 48*c*e*u**2 - 16*e**3*l*u*y - 40*e**3*tau**2*y - 40*e**3*tau*u*x + 8*e**3*tau*x1 - 8*e**3*u*y1 - 8*e**3*u1*y + 48*e**2*e1*tau*x - 48*e**2*e1*u*y - 48*e**2*l*u*v + 24*e**2*tau**3*u - 144*e**2*tau**2*v + 24*e**2*tau**2*x*y - 24*e**2*tau*u**3 + 48*e**2*tau*u*x**2 - 48*e**2*tau*u*y**2 - 24*e**2*u**2*x*y - 48*e**2*u*v1 - 24*e**2*u1*v + 24*e*e1*tau**3 - 24*e*e1*tau*u**2 - 96*e*e1*u*v + 12*e*tau**4*y + 12*e*tau**3*u*x - 48*e*tau**2*u**2*y + 48*e*tau**2*v*x - 12*e*tau*u**3*x - 96*e*tau*u*v*y + 12*e*u**4*y - 48*e*u**2*v*x + 3*tau**5*u - 10*tau**3*u**3 + 3*tau*u**5)/96

<!-- END COMPLETE SOURCE: COEFFICIENT_CERTIFICATE.txt -->

<!-- BEGIN COMPLETE SOURCE: FULL_POLE_EXPANSION.txt; SHA256 410079523bcde30b5ca47c2f9f47819741da684eb3a05598391eb07c1ea413cf -->

Res_(n=-1) E_n =
J*(-4*a**3*e + 13*a**2*tau*u + 6*a**2*v + 4*a*a1*tau - 4*a*e**3 - a*e*k2/2 - a*e*l**2/2 - a*e*l1/2 - 3*a*e*tau**2/2 - a*e*x**2/8 - a*e*y**2/8 + a*e1*l + a*e2/2 + 4*a*g - a*l**2*x/4 + a*l*tau*y/8 - a*l*x1/4 - a*l1*x/4 + 9*a*tau**2*x/16 + 9*a*tau*y1/8 - a*x**3/16 - a*x*y**2/16 - a*x2/16 + a1*e*l - a1*e1 + a1*l*x/2 - 5*a1*tau*y/4 + a1*x1/4 + a2*e/2 + a2*x/4 + 4*c*e + 2*d1 - 2*d2 - 7*e**2*tau*u + 6*e**2*v - 4*e*e1*tau + e*l**2*y/4 + e*l*tau*x/8 + e*l*y1/4 + e*l1*y/4 - 9*e*tau**2*y/16 + 9*e*tau*x1/8 + e*x**2*y/16 + e*y**3/16 + e*y2/16 - e1*l*y/2 - 5*e1*tau*x/4 - e1*y1/4 - e2*y/4 + k2*tau*u/8 + k2*v/4 + l**2*tau*u/8 + l**2*v/4 + l**2*x*y/8 - l*tau*u1/4 + l*tau*x**2/16 - l*tau*y**2/16 - l*v1/2 + l*x*y1/8 + l*x1*y/8 - l1*tau*u/8 + l1*v/4 + l1*x*y/8 - 9*tau**3*u/8 + 7*tau**2*v/4 - 143*tau**2*x*y/96 + tau*u*x**2/32 + tau*u*y**2/32 + tau*u2/8 + 71*tau*x*x1/96 - 71*tau*y*y1/96 + v*x**2/16 + v*y**2/16 - v2/4 + x**3*y/32 + x*y**3/32 + x*y2/32 + 5*x1*y1/96 + x2*y/32) + J1*(6*a**2*tau - a*e*l + a*e1 - a*l*x/2 + 9*a*tau*y/4 - a*x1/4 + a1*e + a1*x/2 - 3*e**2*tau + e*l*y/2 + 9*e*tau*x/4 + e*y1/4 - e1*y/2 + k2*tau/16 + l**2*tau/16 - l*tau*u/4 + l*v/2 + l*x*y/4 - l1*tau/16 - 9*tau**3/16 + tau*u1/4 + 49*tau*x**2/64 - 47*tau*y**2/64 - v1/2 + x*y1/8 + x1*y/8) + J2*(-a*e/2 - a*x/4 + e*y/4 - l*tau/8 + tau*u/8 + v/4 + x*y/8) + J3*tau/16 + 5*a**3*e*k2/2 + 5*a**3*e*l**2/2 + 5*a**3*e*l1/2 - 5*a**3*e*tau**2/2 + 5*a**3*e*x**2/8 + 5*a**3*e*y**2/8 + 3*a**3*l**2*x/2 - 3*a**3*l*tau*y/4 + 3*a**3*l*x1/2 + 3*a**3*l1*x/2 - 27*a**3*tau**2*x/8 - 9*a**3*tau*y1/4 + 3*a**3*x**3/8 + 3*a**3*x*y**2/8 + 3*a**3*x2/8 + 13*a**2*k2*tau*u/8 + 3*a**2*k2*v/4 + 13*a**2*l**2*tau*u/8 + 3*a**2*l**2*v/4 + 3*a**2*l*l1*tau/2 + 3*a**2*l*tau**3 + 13*a**2*l1*tau*u/8 + 3*a**2*l1*v/4 + 3*a**2*l2*tau/4 - 13*a**2*tau**3*u/8 - 3*a**2*tau**2*v/4 + 13*a**2*tau*u*x**2/32 + 13*a**2*tau*u*y**2/32 + 3*a**2*tau*x*x1/8 + 3*a**2*tau*y*y1/8 + 3*a**2*v*x**2/16 + 3*a**2*v*y**2/16 + a*a1*k2*tau/2 + a*a1*l**2*tau/2 + a*a1*l1*tau/2 - a*a1*tau**3/2 + a*a1*tau*x**2/8 + a*a1*tau*y**2/8 + a*e**3*k2/2 + a*e**3*l**2/2 + a*e**3*l1/2 - a*e**3*tau**2/2 + a*e**3*x**2/8 + a*e**3*y**2/8 + 3*a*e**2*l**2*x/2 - 3*a*e**2*l*tau*y/4 + 3*a*e**2*l*x1/2 + 3*a*e**2*l1*x/2 - 27*a*e**2*tau**2*x/8 - 9*a*e**2*tau*y1/4 + 3*a*e**2*x**3/8 + 3*a*e**2*x*y**2/8 + 3*a*e**2*x2/8 + a*e*k2**2/16 + a*e*k2*l**2/8 + a*e*k2*l1/8 - 5*a*e*k2*tau**2/8 + a*e*k2*x**2/32 + a*e*k2*y**2/32 + a*e*l**4/16 + 3*a*e*l**2*l1/8 - 9*a*e*l**2*tau**2/8 + 49*a*e*l**2*x**2/32 - 47*a*e*l**2*y**2/32 + a*e*l*l2/4 - 3*a*e*l*tau*x*y + 49*a*e*l*x*x1/16 - 47*a*e*l*y*y1/16 + 3*a*e*l1**2/16 - 3*a*e*l1*tau**2/8 + 49*a*e*l1*x**2/32 - 47*a*e*l1*y**2/32 + a*e*l3/16 + 9*a*e*tau**4/16 - 193*a*e*tau**2*x**2/32 + 183*a*e*tau**2*y**2/32 - 23*a*e*tau*x*y1/4 - 23*a*e*tau*x1*y/4 + 97*a*e*x**4/256 + a*e*x**2*y**2/128 + 25*a*e*x*x2/32 + 21*a*e*x1**2/32 - 95*a*e*y**4/256 - 23*a*e*y*y2/32 - 19*a*e*y1**2/32 - a*e1*k2*l/8 - a*e1*l**3/8 - 3*a*e1*l*l1/8 - 3*a*e1*l*tau**2/8 - a*e1*l*x**2/32 - a*e1*l*y**2/32 - a*e1*l2/8 - a*e1*x*x1/16 - a*e1*y*y1/16 - a*e2*k2/16 - a*e2*l**2/16 - a*e2*l1/16 + a*e2*tau**2/16 - a*e2*x**2/64 - a*e2*y**2/64 - 3*a*g*k2/2 - 3*a*g*l**2/2 - 3*a*g*l1/2 + 3*a*g*tau**2/2 - 3*a*g*x**2/8 - 3*a*g*y**2/8 + a*k2*l**2*x/32 - a*k2*l*tau*y/64 + a*k2*l*x1/32 + a*k2*l1*x/32 - 41*a*k2*tau**2*x/128 - 13*a*k2*tau*y1/64 + a*k2*x**3/128 + a*k2*x*y**2/128 + a*k2*x2/128 + a*l**4*x/32 - a*l**3*tau*y/64 + 7*a*l**3*x1/96 + 3*a*l**2*l1*x/16 - 109*a*l**2*tau**2*x/128 - a*l**2*tau*u*y - 33*a*l**2*tau*y1/64 - 2*a*l**2*v*y + 17*a*l**2*x**3/64 - 47*a*l**2*x*y**2/64 + 9*a*l**2*x2/128 - 85*a*l*l1*tau*y/64 + 7*a*l*l1*x1/32 + a*l*l2*x/8 - 267*a*l*tau**3*y/64 - a*l*tau**2*u*x/2 + 3*a*l*tau**2*x1/4 - a*l*tau*u*y1 - a*l*tau*v*x - 289*a*l*tau*x**2*y/256 + 95*a*l*tau*y**3/256 - 9*a*l*tau*y2/32 - 2*a*l*v*y1 + 307*a*l*x**2*x1/384 - 47*a*l*x*y*y1/32 - 281*a*l*x1*y**2/384 + a*l*x3/32 + 3*a*l1**2*x/32 - 85*a*l1*tau**2*x/128 - a*l1*tau*u*y - 53*a*l1*tau*y1/64 - 2*a*l1*v*y + 17*a*l1*x**3/64 - 47*a*l1*x*y**2/64 + 9*a*l1*x2/128 - 11*a*l2*tau*y/16 + 7*a*l2*x1/96 + a*l3*x/32 + 149*a*tau**4*x/128 + 9*a*tau**3*u*y/4 + 97*a*tau**3*y1/64 - 3*a*tau**2*u*x1/2 + 9*a*tau**2*v*y/2 - 861*a*tau**2*x**3/512 + 2211*a*tau**2*x*y**2/512 - 83*a*tau**2*x2/128 - a*tau*u*x**2*y/4 - a*tau*u*y**3/4 - a*tau*u*y2/4 - 3*a*tau*v*x1 - 1447*a*tau*x**2*y1/768 - 737*a*tau*x*x1*y/192 + 327*a*tau*y**2*y1/256 - 11*a*tau*y3/96 - a*v*x**2*y/2 - a*v*y**3/2 - a*v*y2/2 + 33*a*x**5/512 - 31*a*x**3*y**2/256 + 323*a*x**2*x2/1536 + 17*a*x*x1**2/48 - 95*a*x*y**4/512 - 23*a*x*y*y2/64 - 19*a*x*y1**2/64 - 115*a*x1*y*y1/192 - 277*a*x2*y**2/1536 + a*x4/192 + 3*a1*e*k2*l/8 + 3*a1*e*l**3/8 + 9*a1*e*l*l1/8 + 9*a1*e*l*tau**2/8 + 3*a1*e*l*x**2/32 + 3*a1*e*l*y**2/32 + 3*a1*e*l2/8 + 3*a1*e*x*x1/16 + 3*a1*e*y*y1/16 + a1*e1*k2/8 + a1*e1*l**2/8 + a1*e1*l1/8 - a1*e1*tau**2/8 + a1*e1*x**2/32 + a1*e1*y**2/32 + a1*k2*l*x/16 - 5*a1*k2*tau*y/32 + a1*k2*x1/32 + 3*a1*l**3*x/16 - 3*a1*l**2*tau*y/32 + 9*a1*l**2*x1/32 + 9*a1*l*l1*x/16 + 33*a1*l*tau**2*x/32 + a1*l*tau*y1/8 + 3*a1*l*x**3/64 + 3*a1*l*x*y**2/64 + 5*a1*l*x2/32 - 7*a1*l1*tau*y/32 + 9*a1*l1*x1/32 + 3*a1*l2*x/16 + 5*a1*tau**3*y/32 - 5*a1*tau**2*x1/16 - 5*a1*tau*x**2*y/128 - 5*a1*tau*y**3/128 - 3*a1*tau*y2/16 + 17*a1*x**2*x1/128 + 3*a1*x*y*y1/32 + 5*a1*x1*y**2/128 + a1*x3/32 + 3*a2*e*k2/16 + 3*a2*e*l**2/16 + 3*a2*e*l1/16 - 3*a2*e*tau**2/16 + 3*a2*e*x**2/64 + 3*a2*e*y**2/64 + a2*k2*x/32 + 3*a2*l**2*x/32 - a2*l*tau*y/32 + a2*l*x1/16 + 3*a2*l1*x/32 - 11*a2*tau**2*x/64 - 3*a2*tau*y1/32 + 3*a2*x**3/128 + 3*a2*x*y**2/128 + a2*x2/64 + 3*c*e*k2/2 + 3*c*e*l**2/2 + 3*c*e*l1/2 - 3*c*e*tau**2/2 + 3*c*e*x**2/8 + 3*c*e*y**2/8 + c*l**2*x/2 - c*l*tau*y/4 + c*l*x1/2 + c*l1*x/2 - 9*c*tau**2*x/8 - 3*c*tau*y1/4 + c*x**3/8 + c*x*y**2/8 + c*x2/8 + d1*k2/4 + d1*l**2/4 + d1*l1/4 - d1*tau**2/4 + d1*x**2/16 + d1*y**2/16 + d2*k2/4 + d2*l**2/4 + d2*l1/4 - d2*tau**2/4 + d2*x**2/16 + d2*y**2/16 + 13*e**2*k2*tau*u/8 - 9*e**2*k2*v/4 + 13*e**2*l**2*tau*u/8 - 9*e**2*l**2*v/4 - 3*e**2*l**2*x*y/4 + 3*e**2*l*l1*tau/2 + 3*e**2*l*tau**3 - 3*e**2*l*tau*x**2/8 + 3*e**2*l*tau*y**2/8 - 3*e**2*l*x*y1/4 - 3*e**2*l*x1*y/4 + 13*e**2*l1*tau*u/8 - 9*e**2*l1*v/4 - 3*e**2*l1*x*y/4 + 3*e**2*l2*tau/4 - 13*e**2*tau**3*u/8 + 9*e**2*tau**2*v/4 + 47*e**2*tau**2*x*y/16 + 13*e**2*tau*u*x**2/32 + 13*e**2*tau*u*y**2/32 - 17*e**2*tau*x*x1/16 + 29*e**2*tau*y*y1/16 - 9*e**2*v*x**2/16 - 9*e**2*v*y**2/16 - 3*e**2*x**3*y/16 - 3*e**2*x*y**3/16 - 3*e**2*x*y2/16 - 5*e**2*x1*y1/16 - 3*e**2*x2*y/16 + e*e1*k2*tau/2 + e*e1*l**2*tau/2 + e*e1*l1*tau/2 - e*e1*tau**3/2 + e*e1*tau*x**2/8 + e*e1*tau*y**2/8 - e*k2*l**2*y/32 - e*k2*l*tau*x/64 - e*k2*l*y1/32 - e*k2*l1*y/32 - 23*e*k2*tau**2*y/128 + 7*e*k2*tau*x1/64 - e*k2*x**2*y/128 - e*k2*y**3/128 - e*k2*y2/128 - e*l**4*y/32 - e*l**3*tau*x/64 - 11*e*l**3*y1/96 - 3*e*l**2*l1*y/16 + 125*e*l**2*tau**2*y/128 + e*l**2*tau*u*x + 31*e*l**2*tau*x1/64 - 2*e*l**2*v*x - 49*e*l**2*x**2*y/64 + 15*e*l**2*y**3/64 - 17*e*l**2*y2/128 + 91*e*l*l1*tau*x/64 - 11*e*l*l1*y1/32 - e*l*l2*y/8 + 285*e*l*tau**3*x/64 - e*l*tau**2*u*y/2 + 15*e*l*tau**2*y1/32 + e*l*tau*u*x1 + e*l*tau*v*y - 97*e*l*tau*x**3/256 + 287*e*l*tau*x*y**2/256 + 7*e*l*tau*x2/16 - 2*e*l*v*x1 - 299*e*l*x**2*y1/384 - 49*e*l*x*x1*y/32 + 265*e*l*y**2*y1/384 - e*l*y3/16 - 3*e*l1**2*y/32 - 67*e*l1*tau**2*y/128 + e*l1*tau*u*x + 55*e*l1*tau*x1/64 - 2*e*l1*v*x - 49*e*l1*x**2*y/64 + 15*e*l1*y**3/64 - 17*e*l1*y2/128 + 21*e*l2*tau*x/32 - 11*e*l2*y1/96 - e*l3*y/32 - 13*e*tau**4*y/128 - 9*e*tau**3*u*x/4 - 43*e*tau**3*x1/64 - 3*e*tau**2*u*y1/2 + 9*e*tau**2*v*x/2 + 2301*e*tau**2*x**2*y/512 - 771*e*tau**2*y**3/512 - 47*e*tau**2*y2/128 + e*tau*u*x**3/4 + e*tau*u*x*y**2/4 + e*tau*u*x2/4 + 3*e*tau*v*y1 - 333*e*tau*x**2*x1/256 + 737*e*tau*x*y*y1/192 + 1429*e*tau*x1*y**2/768 + e*tau*x3/48 - e*v*x**3/2 - e*v*x*y**2/2 - e*v*x2/2 - 97*e*x**4*y/512 - 33*e*x**2*y**3/256 - 307*e*x**2*y2/1536 - 127*e*x*x1*y1/192 - 25*e*x*x2*y/64 - 21*e*x1**2*y/64 + 31*e*y**5/512 + 245*e*y**2*y2/1536 + 25*e*y*y1**2/96 - e*y4/96 + e1*k2*l*y/16 + 5*e1*k2*tau*x/32 + e1*k2*y1/32 + e1*l**3*y/16 + 5*e1*l**2*tau*x/32 + e1*l**2*y1/32 + 3*e1*l*l1*y/16 + 3*e1*l*tau**2*y/16 + e1*l*x**2*y/64 + e1*l*y**3/64 + 5*e1*l1*tau*x/32 + e1*l1*y1/32 + e1*l2*y/16 - 5*e1*tau**3*x/32 - e1*tau**2*y1/32 + 5*e1*tau*x**3/128 + 5*e1*tau*x*y**2/128 + e1*x**2*y1/128 + e1*x*x1*y/32 + 5*e1*y**2*y1/128 + e2*k2*y/32 + e2*l**2*y/32 + e2*l1*y/32 - e2*tau**2*y/32 + e2*x**2*y/128 + e2*y**3/128 + g*l**2*y/2 + g*l*tau*x/4 + g*l*y1/2 + g*l1*y/2 - 9*g*tau**2*y/8 + 3*g*tau*x1/4 + g*x**2*y/8 + g*y**3/8 + g*y2/8 - k2**2*tau*u/64 - k2**2*v/32 - k2*l**2*tau*u/32 - k2*l**2*v/16 - k2*l**2*x*y/64 - k2*l*l1*tau/64 - k2*l*tau**3/32 - k2*l*tau*u1/32 - k2*l*tau*x**2/128 + k2*l*tau*y**2/128 - k2*l*v1/16 - k2*l*x*y1/64 - k2*l*x1*y/64 - k2*l1*tau*u/16 - k2*l1*v/16 - k2*l1*x*y/64 - k2*l2*tau/128 - 3*k2*tau**3*u/32 + 5*k2*tau**2*v/16 + 47*k2*tau**2*x*y/768 - k2*tau*u*x**2/128 - k2*tau*u*y**2/128 + k2*tau*u2/64 + 11*k2*tau*x*x1/384 + 17*k2*tau*y*y1/192 - k2*v*x**2/64 - k2*v*y**2/64 - k2*v2/32 - k2*x**3*y/256 - k2*x*y**3/256 - k2*x*y2/256 - 5*k2*x1*y1/768 - k2*x2*y/256 - l**4*tau*u/64 - l**4*v/32 - l**4*x*y/64 - l**3*l1*tau/64 + 5*l**3*tau**3/96 - l**3*tau*u1/32 - l**3*tau*x**2/128 + l**3*tau*y**2/128 - l**3*v1/16 - 11*l**3*x*y1/192 - 7*l**3*x1*y/192 - l**2*l1*tau*u/4 - 3*l**2*l1*v/16 - 3*l**2*l1*x*y/32 - 5*l**2*l2*tau/128 - 7*l**2*tau**3*u/32 + 9*l**2*tau**2*v/16 + 177*l**2*tau**2*x*y/256 - l**2*tau*u*x**2/128 - l**2*tau*u*y**2/128 + l**2*tau*u2/64 + 29*l**2*tau*x*x1/128 + 43*l**2*tau*y*y1/192 - 25*l**2*v*x**2/64 + 23*l**2*v*y**2/64 - l**2*v2/32 - 17*l**2*x**3*y/128 + 15*l**2*x*y**3/128 - 17*l**2*x*y2/256 - 77*l**2*x1*y1/768 - 9*l**2*x2*y/256 - 5*l*l1**2*tau/64 - 9*l*l1*tau**3/64 + l*l1*tau*u1/32 + 287*l*l1*tau*x**2/768 + 251*l*l1*tau*y**2/768 - 3*l*l1*v1/16 - 11*l*l1*x*y1/64 - 7*l*l1*x1*y/64 - l*l2*tau*u/8 - l*l2*v/8 - l*l2*x*y/16 - l*l3*tau/48 - 7*l*tau**5/32 + 5*l*tau**3*u1/32 + 85*l*tau**3*x**2/64 + 19*l*tau**3*y**2/16 - 3*l*tau**2*v1/16 + 7*l*tau**2*x*y1/64 - 9*l*tau**2*x1*y/16 - 3*l*tau*u*x*x1/64 - 3*l*tau*u*y*y1/64 - l*tau*u1*x**2/128 - l*tau*u1*y**2/128 + 3*l*tau*v*x*y/4 - 33*l*tau*x**4/512 + 3*l*tau*x**2*y**2/8 + 61*l*tau*x*x2/384 + 37*l*tau*x1**2/384 - 31*l*tau*y**4/512 + 9*l*tau*y*y2/128 + l*tau*y1**2/128 - 25*l*v*x*x1/32 + 23*l*v*y*y1/32 - l*v1*x**2/64 - l*v1*y**2/64 - 107*l*x**3*y1/768 - 307*l*x**2*x1*y/768 + 265*l*x*y**2*y1/768 - l*x*y3/32 + 89*l*x1*y**3/768 - 7*l*x1*y2/96 - l*x2*y1/16 - l*x3*y/64 - 5*l1**2*tau*u/64 - 3*l1**2*v/32 - 3*l1**2*x*y/64 - 5*l1*l2*tau/128 - l1*tau**3*u/8 + 3*l1*tau**2*v/16 - 11*l1*tau**2*x*y/256 - l1*tau*u*x**2/64 - l1*tau*u*y**2/64 + l1*tau*u2/64 + 31*l1*tau*x*x1/96 + 125*l1*tau*y*y1/384 - 25*l1*v*x**2/64 + 23*l1*v*y**2/64 - l1*v2/32 - 17*l1*x**3*y/128 + 15*l1*x*y**3/128 - 17*l1*x*y2/256 - 77*l1*x1*y1/768 - 9*l1*x2*y/256 - 25*l2*tau**3/384 + l2*tau*u1/32 + 245*l2*tau*x**2/1536 + 269*l2*tau*y**2/1536 - l2*v1/16 - 11*l2*x*y1/192 - 7*l2*x1*y/192 - l3*tau*u/64 - l3*v/32 - l3*x*y/64 - l4*tau/384 + 7*tau**5*u/64 - 9*tau**4*v/32 - 141*tau**4*x*y/256 - 3*tau**3*u*x**2/128 - 3*tau**3*u*y**2/128 - tau**3*u2/64 - 5*tau**3*x*x1/64 - 79*tau**3*y*y1/128 + 99*tau**2*v*x**2/64 - 89*tau**2*v*y**2/64 + tau**2*v2/32 + 3419*tau**2*x**3*y/3072 - 3109*tau**2*x*y**3/3072 - 31*tau**2*x*y2/768 + 139*tau**2*x1*y1/768 + 179*tau**2*x2*y/768 - tau*u*x**4/1024 - tau*u*x**2*y**2/512 - tau*u*x*x2/128 - tau*u*x1**2/128 - tau*u*y**4/1024 - tau*u*y*y2/128 - tau*u*y1**2/128 + tau*u1*x*x1/64 + tau*u1*y*y1/64 + tau*u2*x**2/256 + tau*u2*y**2/256 + 23*tau*v*x*y1/16 + 23*tau*v*x1*y/16 - 325*tau*x**3*x1/1536 + 905*tau*x**2*y*y1/768 + 1787*tau*x*x1*y**2/1536 - 3*tau*x*x3/256 - 23*tau*x1*x2/256 - 151*tau*y**3*y1/768 + 37*tau*y*y3/768 + 23*tau*y1*y2/256 - 49*v*x**4/512 - v*x**2*y**2/256 - 13*v*x*x2/64 - 11*v*x1**2/64 + 47*v*y**4/512 + 11*v*y*y2/64 + 9*v*y1**2/64 - v1*x*x1/32 - v1*y*y1/32 - v2*x**2/128 - v2*y**2/128 - 33*x**5*y/1024 - x**3*y**3/512 - 115*x**3*y2/3072 - 565*x**2*x1*y1/3072 - 323*x**2*x2*y/3072 - 17*x*x1**2*y/96 + 31*x*y**5/1024 + 245*x*y**2*y2/3072 + 25*x*y*y1**2/192 - x*y4/192 + 137*x1*y**2*y1/1024 - x1*y3/64 + 85*x2*y**3/3072 - x2*y2/48 - 5*x3*y1/384 - x4*y/384

<!-- END COMPLETE SOURCE: FULL_POLE_EXPANSION.txt -->

<!-- BEGIN COMPLETE SOURCE: SOURCE_CURRENT_TEST.md; SHA256 1c756de5951fcb86b595adb886a90c65cc33603d7c6758cb47c7cc4d41d8369b -->

# A distinct test on the original two-phase wall sources

PHAROS. AUTHOR_UNVERIFIED. This is a separate fallback calculation after
the complete P-zero coefficient failed to expose a sign. It uses the
accepted original-source identity in fact edce6d1507222d53, parts 1--3;
it does not rederive an angular-only closure model. No native submission.

Fix the actual equal-data pair and all of the orthogonal-loop hypotheses
of fact 49bf9327e2f93d1d, including the unchanged coefficient-one plane.
Let q_i=partial_(nu_i) U_i be its complete own-wall sources. Write

 D_T=d dot T, D_1=d dot e1, D_2=d dot e2,
 delta_i=d dot nu_i, d_Ti=d-delta_i nu_i,
 Fgap=k/(16pi^2) integral_S2 [1-(d dot omega)^2]|F(omega)|^2>0.

A05 correction: the definition of Fgap above is preserved exactly from
A04. Accepted edce6d1507222d53, statement part 3 and proof (5.5), gives
Fwd-E_D/k=k Fgap=-(1/k) integral_Gamma delta j_d.
Multiplication by -k gives the coefficient -k^2 Fgap below. A04 printed
-k Fgap at this point and in its remainder formula and limit; those
three occurrences are corrected here, without redefining Fgap.

The accepted identity, with every part of each original wall retained, is

 integral_Gamma_i delta_i Im(conjugate(q_i) d_Ti dot grad_Gamma_i q_i)
        =-k^2 Fgap<0.                                           (S1)

A unit complex rotation, used only to describe the same actual field,
makes its first nonzero transverse coefficient real. Its two real
projections then have distinct finite positive even origins n<m. Put
N=n+m and Delta=m-n. Their leading coefficients are alpha h_n and
beta h_m, with alpha>0 and beta a nonzero REAL number fixed by that
actual field. The physical phase current in (S1) is unchanged by this
unit rotation. No arbitrary real shear or new illumination is used.

All additional real coefficients below origin m remain in the real
projection. They cannot contribute to the two lowest powers of the
phase current: the imaginary projection starts at m.

The accepted complete first odd section, together with the real tube
gauge, gives the following own-normal derivatives for a real origin j:

 q_1[j]=j h_j t^(j-1){1+[x/2-(j+1)e]t}+O(t^(j+1)),
 q_2[j]=-j sigma_j h_j t^(j-1){1+[y/2+(j+1)a]t}+O(t^(j+1)),
 sigma_j=(-1)^(j/2).                                    (S2)

Here t is the actual signed graph parameter, separately on each wall.
To check the normals, the physical gradients of its defining functions
are

 grad(Y-f1)=e2-2at e1-tau t T+O(t^2),
 grad(X+f2)=e1+2et e2+tau t T+O(t^2).

Their lengths are 1+O(t^2). On a zero wall the derivative of the gauge
itself multiplies zero. Its remaining factors are 1+xt/2+O(t^2) and
1+yt/2+O(t^2). Substitution in
W_(j+1)=-j h_j(a C_(j+1)+e H_(j+1)) proves (S2), including the minus
sign on the second wall. This keeps all terms at the claimed order.

For real functions A_n t^(n-1)(1+b_n t) and
A_m t^(m-1)(1+b_m t), the imaginary current of their real/imaginary
combination has t derivative coefficient

 A_n A_m{Delta t^(N-3)
       +[Delta(b_n+b_m)+(b_m-b_n)]t^(N-2)}.

Its s derivative coefficient at the first possible order is
-Delta u A_n A_m t^(N-2), because
(log h_m-log h_n)'=-Delta u, u=delta/tau.

The induced wall metrics give

 wall1: d_T1 dot grad = (D_1+2at D_2)partial_t
                    +[D_T+O(t)]partial_s+O(t^2)partial_t,
        delta_1=D_2-2at D_1-tau t D_T+O(t^2),
        dS_1=(1-xt+O(t^2))ds dt;
 wall2: d_T2 dot grad = (D_2-2et D_1)partial_t
                    +[D_T+O(t)]partial_s+O(t^2)partial_t,
        delta_2=D_1+2et D_2+tau t D_T+O(t^2),
        dS_2=(1-yt+O(t^2))ds dt.

Thus for the complete symmetric collars |t|<epsilon, their contributions
C_i(epsilon) to the left side of (S1) are

 C_1(epsilon)=2 alpha beta n m Delta/(N-1) epsilon^(N-1)
             integral_0^L h_n h_m L_1 ds+O(epsilon^N),
 C_2(epsilon)=2 alpha beta n m Delta/(N-1) epsilon^(N-1)
             sigma_n sigma_m integral_0^L h_n h_m L_2 ds
             +O(epsilon^N),                              (S3)

where the COMPLETE leading weights are

 L_1=-(N+3)e D_1D_2+2a(D_2^2-D_1^2)
                       -tau D_TD_1-u D_TD_2,
 L_2= (N+3)a D_1D_2+2e(D_2^2-D_1^2)
                       +tau D_TD_2-u D_TD_1.             (S4)

Indeed the preceding odd power t^(N-3) integrates to zero on the actual
signed collar, and integral_-epsilon^epsilon t^(N-2)dt equals
2epsilon^(N-1)/(N-1). The h_n h_m factor is positive; the weights in
(S4) and the actual signed phase coefficient beta have no proved sign.
The source correlations are present in alpha,beta,n,m and h_n,h_m;
none of these has been independently selected.

Let R_i(epsilon) be the integral over the REST OF THE ENTIRE own wall,
including every component of that complement and all source zeros. The
original-source relation becomes exactly

 R_i(epsilon)=-k^2 Fgap-C_i(epsilon),
 R_1(epsilon)-R_2(epsilon)=C_2(epsilon)-C_1(epsilon).      (S5)

In particular R_i(epsilon) tends to the strictly negative number
-k^2 Fgap. This is a complete test of this proposed source transfer:
local P-zero data do not supply a nonnegative remainder, and its actual
remainder is negative for all sufficiently small collars. No hidden
fluid field, resonant response, boundary patch or incident term has
been deleted. No contradiction follows from (S1)--(S5).

This identifies the remaining concrete bridge: obtain an additional
relation on the COMPLETE remote own-wall phase currents, from the two
original wall/source correlations, that is incompatible with (S5).
The new local expansion is not such a relation, and repeating the
accepted strict global identity alone cannot supply it.

<!-- END COMPLETE SOURCE: SOURCE_CURRENT_TEST.md -->

<!-- BEGIN COMPLETE SOURCE: SOURCE_AND_HYPOTHESIS_ACCOUNTING.md; SHA256 9301e6c60e323f66ee4f1179c4d350ad61065358c45bf0a07ded6e1824fcf2e3 -->

# A05 source and hypothesis accounting

This accounting is part of the complete proof object. Native predecessors:
49bf9327e2f93d1d and edce6d1507222d53, and no others.

The first predecessor is used for its COMPLETE second-period prescription,
local forced Z_n including every s derivative, D0 periodicity, full response
to both earlier constants and periodic representatives, rationality with
denominator (n+1)(n+3)(n+5), and the actual two-distinct-origin entrance.
Its full native statement and proof were read in this round. The finite
coefficient and pole calculations in this object start from that exact
prescription; neither coefficient truncation nor an integrated cancellation
is substituted into a different pointwise equation.

The second predecessor is used solely at its general ONE-OBSTACLE scope:
smoothness of the actual own-exterior field and complete source density;
the FF4 force/translation-current identities in statement parts 1--3 and
proof Sections 0--5, in particular (4.12), (5.2), and (5.5).
These carrying portions were read from the native full proof this round.
Its special circular third-angle two-wall assumptions and conclusions are
not imported. The identity is applied separately to D_1 and D_2.

The original fixed k>0, fixed d in S^2, and unit plane are retained.
Each material is nonempty, bounded and path connected; its full boundary
is connected, compact, embedded, one-sided and C-infinity; its own exterior
is connected. The additional local hypotheses are the smooth embedded
closed EXPOSED orthogonal intersection curve, the specified oriented frame,
nowhere-zero tau, and the ENTIRE D0 condition psi(L)=0, K_new=0, J5+Z=0.
All actual wall coefficients remain; f_(i,6), f_(i,7) remain in the full
second-period recursion even though they cannot enter its residue at -1.

Equality of physical fields is used only in E, the unbounded common exterior,
and in the common finite one-sided jets on this exposed loop. Own-wall
currents are evaluated on each complete Gamma_i using its own U_i and q_i.
Neither an entire-field extension through material nor equality on a hidden
fluid component is assumed. All resonant responses and every free constant
of the complete finite transport remain.

The negative EVEN column m=-n-6 is a finite Laurent mathematical test
on a punctured sector. The ODD parameter -1 is only a coefficient pole,
where offset tags must remain distinct. Neither is an extra physical
origin. Coefficients [n^j] are Laurent coefficients at parameter infinity.
Every high-coefficient identity is an identity in the complete finite
rational prescription; integration uses full D0 periodicity.

The conclusion F(n)=C0+Cminus/((n+1)(n+5)) is used in this one whole
argument to exclude the entire P-nonzero branch via the actual two origins.
Its scope is not general X, N, CB, or SC. The P-zero signed primitive
pairing and fifth-wall sum are retained without treating either as freely
prescribed physical data. The companion full remaining-wall current is
-k^2 Fgap-C_i(epsilon), with the original definition of Fgap unchanged.

No external theorem is introduced or invoked directly in this object:
all analytic entrance, source, regularity and continuation facts used are
included at the stated scopes in the two native predecessors. Their own
provenance is inherited, not silently replaced by an unaccepted historical
packet. C044, B03, main16/main17 and checker sub42 are not proof premises.
The last three are exposed advice only; neither their opinions nor a
symbolic computation is a substitute for native verification.

The algebraic certificate contains every separate high wall/bulk coefficient.
The full pole expression contains every term of Rminus. The finite written
recursions and displayed identities, not rerunning software, are the proof.
A04's computational scripts and outputs remain unchanged historical
transcription checks. No new mathematical computation was needed to make
the source-normalization or coefficient-notation corrections.

<!-- END COMPLETE SOURCE: SOURCE_AND_HYPOTHESIS_ACCOUNTING.md -->
