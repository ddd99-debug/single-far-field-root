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
