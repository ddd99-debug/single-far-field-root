# Whole periodic third-period calculation and actual two-origin obstruction

Stage11 A06. Execution backend: PHAROS. AUTHOR_UNVERIFIED throughout.
Zero native submissions and zero helpers. This is one partial proof object,
not a new fact and not a claim that P identically zero has been excluded.
Accepted premises: aa913544e84338bb and ca96da6a801f83a9, at their stated
scopes. B04 is technique advice only. Its finite coefficient certificate
is included as arithmetic to be checked, not as an accepted mathematical
predecessor. All new material belongs to authors/A/round06.

## 1. Original setting and exact scope

Fix k>0 and d in S^2 before choosing two nonempty bounded open obstacles
D_i in R^3. Each material is path connected, each complete boundary
Gamma_i is connected, compact, embedded, one-sided and C-infinity, and
each own exterior G_i=R^3 minus closure(D_i) is connected. The prescribed
incident wave is p(x)=exp(ik d dot x), with coefficient one. The actual
total fields U_i=p+s_i solve (Delta+k^2)U_i=0 throughout their respective
G_i, have zero trace on their entire Gamma_i, and s_i are outgoing. Use
the complete FF4 convention s_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^-2).
Only the unbounded common exterior E is identified under F_1=F_2.

Assume the original walls have an exposed smooth embedded closed
orthogonal intersection curve gamma(s), s modulo L. Orient it by
T=nu_1 cross nu_2, where nu_i is the material-to-own-fluid normal.
Set e_1=nu_2,e_2=nu_1, and define the actual smooth real periodic functions
x,y,tau by

    T'=x e_1+y e_2, e_1'=-x T+tau e_2, e_2'=-y T-tau e_1.

Assume tau never vanishes. The original walls in gamma+X e_1+Y e_2 are
(t,f_1(s,t)) and (-f_2(s,t),t), with f_i=O(t^2). Write f_(i,r)=[t^r]f_i,
including factorials. Every original coefficient is retained; this row
uses all coefficients through r=9. Put

    a=f_(1,2), e=f_(2,2), b=f_(1,3), f=f_(2,3),
    c=f_(1,4), g=f_(2,4), d1=f_(1,5), d2=f_(2,5),
    delta=b+f, u=delta/tau, v=(f-b)/2,
    psi(s)=integral_0^s u, psi(L)=0, w=exp(2psi),
    h_j=sqrt(|tau(0)|/|tau(s)|)exp(-(j+1)psi),
    rho_l=w^l/tau, A_l=tau partial_s+2l delta.

The last h_j formula is used at arbitrary signed integer parameters only
as an algebraic testing convention. Actual origins are positive even.
Assume D0 of aa913544e84338bb and, in addition, that its entire second
polynomial P is identically zero. By ca96da6a801f83a9 this P-zero layer
is necessary for a hypothetical equal-data pair on D0. It is not known
to be empty.

The period in question is

    G(n)=integral_0^L rho_3 E_n^(3)/n,                    (1.1)

where E_n^(3) is the COMPLETE third raw residual divided by (n+8)h_n,
with both earlier forced functions inserted and last free sine zero.
Its normalization differs from the accepted K_n by
K_n=n(n+7)G(n)/(n+6). This matters in every constant-response formula.

The partial conclusion developed below is

    G(n)=A (n+4)^2+C0+C9/((n+1)(n+7))
                           +C1/((n+3)(n+5)),           (1.2)

with A RETAINED, and exact full-source prescriptions for all four
coefficients. The complete calculation given here does not show A=0.
It gives two explicit necessary equations at the two ACTUAL origins
and the precise additional terms in an off-diagonal Green test.

## 2. Complete finite row; no omitted source column

Set rho=xX+yY, Kc=x^2+y^2, Jrot=-Y partial_X+X partial_Y,
D=partial_s-tau Jrot, beta=D rho. For W=(1-rho)^(1/2)U the exact
accepted operator is

    Lcal=Delta_perp+D((1-rho)^(-2)D)+k^2+Kc/[4(1-rho)^2]
                  +(D beta)/[2(1-rho)^3]+5beta^2/[4(1-rho)^4].

For each 0<=q<=6 its entire degree-raising part is

    Q_q=(q+1)rho^q D^2+q(q+1)rho^(q-1)beta D
        +(q+1)Kc rho^q/4+q(q+1)rho^(q-1)D beta/4
        +5q(q-1)(q+1)rho^(q-2)beta^2/24+k^2 1_(q=0). (2.1)

Omit zero-prefactor terms before reading a negative power. Derivatives
act on the WHOLE expression to their right. In particular Q5 and Q6,
all derivatives of the two inverse states, and the k^2 potential remain.

Here is an explicit finite array version that fixes the entire object.
V_j has cosine/sine pairs (c_(j,q),s_(j,q)) at frequencies n+q, with
offsets q=2-j,4-j,...,j for j>=2; V0 has only (0,1) at q=0 and V1
only offset 1. The actual section has radial degree n+j and factor h_n.
Set ell=-tau'/(2tau)-(n+1)u. On a pair at q the longitudinal map is

    T_q(C,S)=(C'+ell C-tau(n+q)S,
              S'+ell S+tau(n+q)C).

Multiplication M(B,C) by BX+CY sends a pair (P,Q) at q to

    q+1: ((BP-CQ)/2,(CP+BQ)/2),
    q-1: ((BP+CQ)/2,(-CP+BQ)/2).

Replace rho,beta,D beta,D in (2.1) respectively by
M(x,y), M(x'-tau y,y'+tau x),
M((x'-tau y)'-tau(y'+tau x),(y'+tau x)'+tau(x'-tau y)), T.
This defines Qhat_q including its operator order.

For j<r, put

    d_(j,q,h)(n)=sum_(v=0)^h (-1)^(h-v)
        binom(n+(j+q)/2,v)binom((j-q)/2,h-v),
    a_(i,m,h)=sum_(a1+...+ah=m; a_l>=1)product_l f_(i,a_l+1),
    U_(1,r)=sum_(j<r,q,1<=h<=r-j) a_(1,r-j,h)d_(j,q,h)
                    [cos(hpi/2)c_(j,q)+sin(hpi/2)s_(j,q)],
    U_(2,r)=sum_(j<r,q,1<=h<=r-j) a_(2,r-j,h)d_(j,q,h)
          [cos((q+h)pi/2)c_(j,q)+sin((q+h)pi/2)s_(j,q)]. (2.2)

Binomials are finite falling-factorial polynomials. Empty sums vanish.
For j=1,...,7 construct the whole source

    G_j=-sum_(q=0)^(j-2)Qhat_q V_(j-2-q).

For offset p=2-j,4-j,...,j-2, divide its source pair by
(j-p)(2n+j+p), obtaining P_(j,p). Append the top cosine
-U_(1,j)-sum_p P_(j,p)^c. At odd j the top sine is
-sin(jpi/2)[U_(2,j)+sum_p sin(ppi/2)P_(j,p)^s]. Even top sines
are prescribed below. Every lower wall shift is rebuilt at each pass.

With sine j=2 temporarily zero, the first source is

    E1=U_(1,4)-U_(2,4)+G_(4,-2)^c/[6(n+1)]
                                      +G_(4,2)^c/[2(n+3)].

Restore the first sine Z1=z_n/h_n, temporarily set sine j=4 zero,
rebuild through j=5, and set

    E2=U_(1,6)+U_(2,6)+G_(6,-4)^c/[10(n+1)]
               +G_(6,0)^c/[6(n+3)]+G_(6,4)^c/[2(n+5)].

Restore the second sine Z2=y_n/h_n, set sine j=6 zero, and rebuild
through j=7. Finally

    G_8=-Qhat0 V6-Qhat1 V5-Qhat2 V4-Qhat3 V3
                        -Qhat4 V2-Qhat5 V1-Qhat6 V0,
    E3=U_(1,8)-U_(2,8)+G_(8,-6)^c/[14(n+1)]
       +G_(8,-2)^c/[10(n+3)]+G_(8,2)^c/[6(n+5)]
                                      +G_(8,6)^c/[2(n+7)]. (2.3)

These are complete homogeneous polynomials, not selected modes.
Coincident signed modes are combined at an actual even parameter and
zero sine modes vanish. At odd pole parameters keep the rational tags;
do not invent physical ray equations there.

## 3. Periodic inverses and BOTH old constants

For a smooth periodic g satisfying integral rho_l g=0 define

    T_l g=w^(-l) integral_0^s rho_l g.

Then A_l T_l g=g, T_l g is smooth periodic, ker A_l is span{w^-l}, and

    T_l A_l H=H-w^-l H(0).                              (3.1)

Equation (3.1) is the exact difference from the unique Laurent-smooth
inverse used in B04. It follows by differentiating w^l H. No uniqueness
of a periodic inverse is asserted.

For the accepted marked-interval constants C,C4, the raw states are

    Z1=C w^-1-(n+3)/(n+2) T_1 E1,
    Z2=C4 w^-2-(n+5)/(n+4) T_2 E2(C).                   (3.2)

On D0 and P=0 both inverse sources satisfy the required zero periods.
aa913544e84338bb gives the COMPLETE pointwise constant responses

    Delta_C E2=eta w^-1 E_(n+2)^(1),
    Delta_C Z2=eta z_(n+2)(0)/h_n,
    Delta_C E3=eta w^-1 E_(n+2)^(2)(0),
    Delta_C4 E3=eta w^-2 E_(n+4)^(1).                  (3.3)

In particular every right side is the full shifted source, including
its forced odd and even descendants. The period changes are

    Delta_C G=eta (n+6)D_(n+2)/[n(n+7)]=0,
    Delta_C4 G=eta (n+6)O_(n+4)^(1)/[n(n+7)]=0.        (3.4)

This permits parameter-dependent real constants for calculating G;
it does not permit changes to the actual physical field or its incident
wave. To keep the later actual-source test honest, Section 8 also allows
arbitrary old constants and the entire last forced state.

Here are the complete geometric first-source functions, fixing the
normalization used in the gauges. Put l=-tau'/(2tau),

    xi1=x'-tau y, xi2=y'+tau x,
    eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
    Vstar=k^2+(x^2+y^2)/4-tau^2+l'+l^2,
    Jop z=z''+4l z'+(x^2+y^2-9tau^2+4l'+4l^2)z,
    Gminus=xy(l'+l^2-tau^2)+(x xi2+y xi1)l
        +tau(x xi1-y xi2)+(x^2+y^2)xy/4
        +(x eta2+y eta1)/4+5xi1 xi2/12,
    R=(v/2-ae)Vstar+[-a Jop x+e Jop y]/8
                       +3tau(ay'+ex')/4+l tau(ay+ex)/4+Gminus/4,
    B=2(ag+ec)+(-2ae+3v)(a^2+e^2)-tau u(a^2-e^2)/2
      +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
      -3tau u(ay+ex)-tau u(x^2-y^2)-tau^2xy/2
      +u^2[-2ae-ax+ey+v+xy/2]
      +u[-2(ae)'-a'x+e'y+v']+v tau^2,
    Q=d1-d2+B,
    V=[(ae)'+(a'x-e'y)/2-v'/2
            +u(2ae+ax-ey-v-xy/2)]/tau
                        +3(ay+ex)/2+(x^2-y^2)/2,
    I=T_1 Q, J=T_1 R, Lambda=(a^2-e^2)/2.

These are the accepted functions in ca96da6a801f83a9. D0 gives the
zero periods of Q and R, hence I,J are periodic and A_1 I=Q,A_1 J=R.
Choose the first constant as in that fact, namely

    C(n)=-n^2(n+3)Lambda(0)/(n+2)-n V(0)/(n+2).

The complete first forced function, now with no dropped basepoint term,
is

    Z1=-n^2(n+3)Lambda/(n+2)-n(n+3)I/(n+2)
                   -2n J/[(n+1)(n+2)]-n V/(n+2).      (3.5)

Let H4=a^4-6a^2e^2+e^4. The accepted ca96 high coefficients of E2 are

    [n^4]E2=-A_2(H4/24),
    [n^3]E2=A_2(-I Lambda-5H4/24+aev),                (3.6)

and E2 has growth at most n^4 after its complete higher cancellations.
All brackets here and below are Laurent coefficients at parameter
infinity, never Taylor coefficients at n=0.

Set S4=H4/24, S3=I Lambda+H4/4-aev. Choose

    C4(n)=n^4 S4(0)+n^3 S3(0).                       (3.7)

Using (3.1), (3.2), (3.6) and (n+5)/(n+4)=1+1/n+O(n^-2) gives

    Z2=n^4 S4+n^3 S3+n^2 K2+n K1+O(1).             (3.8)

K2,K1 and every lower coefficient are the actual coefficients of the
ENTIRE expression (3.2), not free substitutes. The choice (3.7) removes
only the homogeneous discrepancies at powers four and three. It leaves
all lower forcing, both inverse integrations and their derivatives.

## 4. Exact simple parameter poles before and after the Green period

For this subsection write a_r=n+r, so these a_r are parameter factors
and have no relation to the wall coefficient a. Formula (3.5) has
denominator dividing a_1 a_2. Differentiation in s and T_l integration
introduce no parameter factor. Complete finite recursion (2.1)--(2.2)
gives the following denominators for the particular pairs, in offset
order. The listed bounds apply to the whole coefficient functions.

    V2, offsets 0:                 a1
    V3, offsets -1,1:              a1 ; a2
    V4, offsets -2,0,2:            a1 ; a1 a2 ; a1 a2 a3
    V5, offsets -3,-1,1,3:         a1 ; a1 a2 ; a1 a2 a3 ; a1 a2 a4.

Before restoring Z2 their harmonic bounds are respectively a1 a2,
a1 a2, a1 a2 a3, a1 a2 a3 a4. To check the table, a tag p in a degree-j
inverse adds only a_((j+p)/2). A transverse multiplication shifts the
tag by at most its own degree; s derivatives leave it unchanged.
The top sine injection occurs only at its top tag. This checks each
incoming term of the finite source, including the derivative terms.

The only possible a4 in the degree-six wall load is the first displacement
of V5. Pairing each particular with its forced odd harmonic multiplies
its first-wall sine derivative by

    (n+p)-(n+5)sin(5pi/2)sin(ppi/2).

After division by (5-p)(2n+5+p), the four resulting factors are
-1/(2a1),1/6,-1/(2a3),1/2. The other wall has the same pole factors.
All other wall terms use V0 through V4. The last projected bulk adds
only a1,a3,a5, at the three selected tags. Therefore

    denominator(E2) divides a1 a2 a3 a5.             (4.1)

The a5 in (4.1) cancels the numerator n+5 of the inverse in (3.2).
The polynomial constant (3.7) adds no poles, so

    denominator(Z2) divides a1 a2 a3 a4.             (4.2)

After rebuilding, the new V5 response is -(n+4)Z2 times its full
(a,e) odd harmonic pair. Its a4 cancels. The entire final particular
rows then have bounds

    V6, offsets -4,-2,0,2,4:
        a1 ; a1 a2 ; a1 a2 a3 ; a1 a2 a3 a4 ; a1 a2 a3 a4 a5,
    V7, offsets -5,-3,-1,1,3,5:
        a1 ; a1 a2 ; a1 a2 a3 ; a1 a2 a3 a4 ;
        a1 a2 a3 a4 a5 ; a1 a2 a3 a4 a6.

Their harmonic bounds are a1...a5 and a1...a6. The last first
displacement of V7 has derivative multiplier
(n+p)-(n+7)sin(7pi/2)sin(ppi/2). After the inverse its six factors are

    -1/(2a1),1/10,-1/(2a3),1/6,-1/(2a5),1/2.

Thus a6 cancels POINTWISE. The four final bulk tags have predivision
bounds 1, a1 a2, a1 a2 a3 a4, a1 a2 a3 a4 a5 and add respectively
a1,a3,a5,a7. Consequently

    Dstar(n)=(n+1)(n+2)(n+3)(n+4)(n+5)(n+7)
    Dstar(n) E3(n) is polynomial in n.              (4.3)

Every pole in this bound is simple. The factor 1/n in (1.1) is removable:
at n=0 the combined leading polynomial H0 is zero, (3.5) and (3.7)
vanish, all transverse inverses are regular, and the entire recurrence
is linear. It produces zero combined polynomials and zero E3. This is
an even-parameter algebra test, not a physical zero origin.

## 5. Complete signed Green reflection in the periodic problem

For positive even n put t=-n-8. Form both COMPLETE finite columns
A_n,B_t through relative degree seven with (3.5)--(3.7). Their whole
lower PDE and both wall equations hold. They hold at signed t because
the finite equations are rational parameter identities; clear their
denominators and use all positive even parameters. Their primitives
are periodic, since D0 and P=0 hold identically in the rational family.

Use polar variables X=r cos theta,Y=r sin theta, and the actual moving
wall angles theta_1(s,r),theta_2(s,r). Write h=1-rho. The product rule
for the FULL gauged operator is

    B Lcal A-A Lcal B=div J,
    J=B grad_perp A-A grad_perp B
           +(1,tau Y,-tau X)h^-2(B D A-A D B).        (5.1)

Every real multiplication potential cancels in (5.1), but it has already
entered every column. Integrate over the actual angular sector. The
coefficient of r^-1 in the radial integrand of the s-current is

    K_n(s)=Res_r {r integral_(theta_1)^(theta_2)
                                h^-2(B_t D A_n-A_n D B_t)dtheta}. (5.2)

Only total relative advance six contributes to (5.2). This is a FINITE
formula using the lower columns and actual endpoint expansions. It
retains both inverse states. It is periodic in s. Radial differentiation
has zero Laurent residue. Endpoint differentiation in s gives exactly
the moving-wall conormal terms; no wall is straightened or discarded.

The first unused wall values have degrees n+8,t+8. Only their products
with the opposite leading normal derivatives contribute at radial degree
-1. Corrections to normals and measures raise degree, and the D conormal
term is at least two degrees higher. The leading angular sine for t is
the negative of the one at degree n+8, and conversely. With R_n=(n+8)h_n
E3(n), R_t=(t+8)h_t E3(t), the resulting complete identity is

    h_t R_n-h_n R_t=K_n'(s).

Since h_n h_t=tau(0)rho_3, put f(n;s)=E3(n;s)/n. The POINTWISE result is

    f(-n-8;s)-f(n;s)=A_3 Z_n(s),
    Z_n=K_n/[n(-n-8)tau(0)w^3].                     (5.3)

Multiplication by rho_3 makes the right side (w^3 Z_n)', with zero
complete periodic integral. Therefore G(n)=G(-n-8). Clearing a finite
denominator extends this identity from the even progression to the
rational parameter family. The integrands are rational in n after the
signed angular products are combined. The s-period, rather than any
local Laurent residue in s, is the functional used here.

In (4.3) the only even poles are -2,-4. Reflection pairs -2 with -6,
where G is regular, so the -2 residue vanishes. Reflection reverses
the simple pole about -4, so its residue vanishes too. The only surviving
possible poles are the simple poles -1,-3,-5,-7. At this point

    G(n)=P3(lambda)+C9/(lambda-9)+C1/(lambda-1),
    lambda=(n+4)^2,                                 (5.4)

where P3 is some real polynomial. No boundedness of P3 has been used.

## 6. What the full high coefficients pay, and what they do not

The gauges give V_j=O(n^j), hence E3=O(n^8). Write e_j=[n^j]E3 at
infinity. Put H6=a^6-15a^4e^2+15a^2e^4-e^6. Expanding the finite
recurrence (2.1)--(2.3), with the complete states (3.5),(3.8), gives

    e8=e7=0,
    e6=A_3(H6/720),
    e5=A_3(7H6/360+I H4/24-ae(a^2-e^2)v/6)
                           -(5a^4/24)(A_1 I-Q).     (6.1)

The included ADVICE_HIGH_COEFFICIENT_CERTIFICATE.txt prints all separate
wall and projected-bulk coefficients at these four powers, with a1,a2,...
meaning derivatives of a, e1,e2,... those of e, I1=I', k2=k^2, l=-tau'/2tau,
V as in Section 3, and K2 as in (3.8). It is a finite written polynomial
certificate, not a claim that sampled geometry proves an identity.
At power seven its two entries are opposite values
ae(a^2-3e^2)(3a^2-e^2)(u^2-tau^2)/720. At power six the sum reduces to
tau(H6'+6uH6)/720. At power five grouping d1-d2+B yields exactly the
last line of (6.1); all occurrences of K2 cancel between the printed
wall and bulk entries. The equation A_1 I=Q is imposed only after that
grouping, so no inverse source is replaced by zero.

For a direct finite reproduction, retain powers n^p, p>=j-3, in each
degree-j section, use the finite binomials (2.2), and expand each inverse
as sum_(r>=0)(-1)^r(j+q)^r/[(j-q)2^(r+1)n^(r+1)] through that cutoff.
Only the first four powers of Z1 and the displayed terms of Z2 can
reach e8,e7,e6,e5. The transverse inverse increases growth by at most
one while increasing relative degree by at least two; a wall shift
from j to 8 increases growth by at most 8-j. Consequently lower discarded
powers cannot reach these four target coefficients. This is the finite
coefficient-generation certificate; the attached exact audit separately
checks the printed row sums against (6.1).

An additional independent recurrence-generation check was bounded at
180 seconds. It generated all seven lower rows but did not reach its
final coefficient comparisons before the cap. Its saved status is
BOUNDED_TIMEOUT, not a passed independent generation check. It is not
used as a premise for (6.1); that formula remains part of the displayed
AUTHOR_UNVERIFIED finite proof and certificate awaiting review.

Since A_1 I=Q, rho_3 e6 and rho_3 e5 are periodic derivatives. The
polynomial part of G is initially at most degree seven in n. e8=e7=0
and reflection leave degree at most four. The zero integral of e5
removes its n^4 coefficient. Reflection then leaves degree at most two,
so (1.2) follows with A not deleted. The e6 derivative also verifies the
intervening odd-power cancellation.

Here are exact full-source definitions, including the unpaid coefficient:

    A=integral rho_3 e3,
    C0=integral rho_3(e1-16e3),
    L(n;s)=Dstar(n)E3(n;s),
    C9=-(1/24)integral rho_3 L(-1;s),
    C1=-(1/24)integral rho_3 L(-3;s).                 (6.2)

All integrals are over the entire s circle. The definitions of e3,e1
are coefficient extraction from the EXPLICIT complete recurrence and
the entire inverse expressions, including K2,K1 and every lower state.
Thus these definitions do not hide an unspecified matrix or residual.
For example Dstar'(-1)=144 and Dstar'(-3)=16; division by n and the
derivatives of lambda at those poles give exactly the factors -1/24.
The n^0 coefficient of (1.2) is 16A+C0, proving the C0 formula.

A change of marked origin from 0 to s0 multiplies G, and hence all four
coefficients in (1.2), by exp(-6psi(s0))>0. To check this, the weight
w^3 acquires that factor, leading h_j normalizations cancel from each
raw normalized source, and moving both primitive basepoints changes
only the full old-constant columns in (3.3), whose periods are zero.
Thus (7.1) and the conditional ratio (7.2) do not depend on that choice.

This proof has NOT expanded e3 into a periodic derivative. It also
has not proved that A can be nonzero for admissible geometries.
Both assertions are left unpaid. In particular the local uniqueness
of the B inverse cannot be used to delete a periodic inverse constant.
The explicit gauges above repair that transfer, but do not prove A=0.

## 7. Immediate use on the TWO ACTUAL origins

Suppose F_1=F_2 for the original unit-plane pair. Accepted aa913544e84338bb
and ca96da6a801f83a9 give two independent actual real phases. After real
constant elimination their origins n<m are distinct positive even integers.
Each leading amplitude is a nonzero real constant times h_n or h_m.
Their actual lower coefficients are represented by (3.2) for their OWN
constants C_n,C4_n,C_m,C4_m. Their full last transported coefficients
are periodic, so G(n)=G(m)=0 by (3.4), irrespective of the computational
gauges used in (6.2).

Put lambda_n=(n+4)^2, lambda_m=(m+4)^2 and
D9=(lambda_n-9)(lambda_m-9), D1=(lambda_n-1)(lambda_m-1). The complete
necessary relations are

    A=C9/D9+C1/D1,
    C0=-C9(lambda_n+lambda_m-9)/D9
                       -C1(lambda_n+lambda_m-1)/D1.  (7.1)

To prove them, subtract the two zeros of (1.2), divide by the nonzero
lambda_n-lambda_m, and substitute back. Conversely (7.1) makes BOTH
these scalar equations zero; this converse is scalar algebra only,
not geometric or scattering realization.

If an additional proof establishes A=0, either all C0,C9,C1 vanish,
or the ACTUAL pair must obey

    C9 C1<0,
    -C1/C9=D1/D9,
    1<-C1/C9<=49/33,
    C0=8 C9/D9.                                    (7.2)

Indeed (lambda-1)/(lambda-9)=1+8/(lambda-9)>1 decreases strictly for
lambda>=36. The largest product at two distinct positive even origins
uses n=2,m=4: (35/27)(63/55)=49/33, with equality only for that pair.
There is no assertion that the intermediate real ratios are all
achieved: the actual values belong to the discrete set indexed by
distinct positive even n,m. Formula (7.2) is a necessary condition,
not a contradiction. If A is retained, neither this opposite-sign
conclusion nor this ratio bound follows; (7.1) is the applicable test.

This is an actual-origin restriction, not merely a count of formal roots.
No new physical phase, incidence, radius, free density or wall deformation
is used in deriving it.

## 8. The FULL off-diagonal Green pairing and its retained terms

There are two different operations that must not be conflated. Pairing
n with -n-8 produces the residue identity (5.3). Pairing the two distinct
actual origins against one another's signed test is off-diagonal and
retains a radial derivative. Here is its full finite formula.

Let n<m be as in Section 7, d0=m-n>0, t=-m-8. Construct a finite column
A_n and a signed column B_t, now THROUGH relative degree eight. At degree
eight add the whole harmonic-free PDE particular and its forced cosine
which kills the first-wall coefficient; the top sine may be arbitrary.
Initially keep the relative-six free sine zero, as in the period
representative. Every previous equation holds, the PDE holds through
degree n+6 or t+6, and the only first unused wall value is on wall two:

    A_n|wall2=-sigma_n h_n E3(n) r^(n+8)+higher,
    B_t|wall2=-sigma_t h_t E3(t) r^(t+8)+higher,
    sigma_j=(-1)^(j/2).                              (8.1)

Equation (8.1) follows by the angular Green compatibility: its raw
residual equals minus (j+8)sigma_j times that second-wall coefficient.
It includes all first-wall corrections at this last degree.

Define the exact finite radial pairing

    H_nm=[r^(-d0)] integral_0^L integral_(theta_1(s,r))^(theta_2(s,r))
                  r(B_t partial_r A_n-A_n partial_r B_t)dtheta ds,
    B_nm=H_nm/[sigma_n sigma_t n t tau(0)].            (8.2)

The coefficient (8.2) has TOTAL relative advance eight. Thus the specified
finite columns and finite endpoint expansions determine it completely.
No unknown higher-degree equation enters. The D current has no radial
component, because (tau Y,-tau X) dot (X,Y)=0. Its full s-component and
moving-endpoint terms are still retained in the Green formula.

Apply (5.1) on the moving sector and integrate in s. At radial degree
n+t+7=-d0-1 the volume term is zero, because the degree-eight PDE
particular has already been added. The radial derivative is
-d0 H_nm, and the lateral conormal coefficient, from (8.1), is

    sigma_n sigma_t integral h_n h_t[t E3(n)-n E3(t)].

All other boundary corrections raise the radial degree. Since
h_n h_t=tau(0)rho_3 exp(d0 psi), this yields the EXACT identity

    integral rho_3 exp(d0 psi)[f(n)-f(-m-8)]=d0 B_nm.  (8.3)

Using the full diagonal identity (5.3) for m, not just its zero period,
transforms (8.3) into

    d0 B_nm=integral rho_3 exp(d0 psi)[f(n)-f(m)]
                       +d0 integral u exp(d0 psi)w^3 Z_m. (8.4)

The sign in the last term follows from integrating
exp(d0 psi)(w^3 Z_m)' by parts on the circle. For the actual origins,
the unweighted periods G(n),G(m) vanish, so equivalently

    d0 B_nm=integral rho_3[exp(d0 psi)-1][f(n)-f(m)]
                       +d0 integral u exp(d0 psi)w^3 Z_m. (8.5)

Every f and Z_m in this identity contains both COMPLETE lower inverse
states and their actual source derivatives. The RHS is not zero merely
because G(n)=G(m)=0. The first term has a nonconstant weight in general;
the second is the full longitudinal Green-current correction. The radial
coefficient is present because d0 is nonzero. Treating this as another
Laurent residue would erroneously erase precisely that coefficient.

The formulas hold with arbitrary old constants in the three columns.
One may take the positive n,m constants to be the actual phase values;
the corresponding Z_m and B_nm then change with them, and the identity
still retains all changed terms. No convenient-gauge value of a current
is claimed to be the current of the actual physical field.

To include the last forced state explicitly, let chi_j(s) denote the
entire normalized relative-six sine of a column, including its arbitrary
homogeneous constant. Its full odd response is
-(j+6)h_j chi_j[a C_(j+7)+e H_(j+7)]. Rebuild degree eight as well.
Then replace f(j) EVERYWHERE in (8.1)--(8.5) by

    fhat(j)=f(j)+(j+6)/[j(j+7)] A_3 chi_j.           (8.6)

Also recompute the actual finite currents (5.2),(8.2), with this state.
Equation (8.6) is exactly the accepted full last transport of
aa913544e84338bb, divided by j(j+8)h_j. Its period is unchanged.
For the actual phase, chi_j is its actual coefficient and fhat(j)=0
pointwise. Its homogeneous constant is not zeroed.

For the signed column t, the same full transport has a periodic solution
iff G(t)=0. By reflection this is precisely the already used equation
G(m)=0. Thus it can be completed through degree eight with BOTH wall
values zero, retaining an arbitrary homogeneous constant. Using this
completed signed column and the actual n column in (8.3) gives

    Bhat_nm=0.                                      (8.7)

This is automatic from their completed equations and d0!=0. It cannot
be presented as an additional coefficient relation derived before the
completion: existence of the periodic completion already consumes the
same third-period equation at m. The arbitrary relative-eight top sines
make no contribution to (8.2) for n!=m, by orthogonality of the distinct
even sine frequencies on [0,pi/2]. No such constant has been discarded.

Equations (8.4)--(8.7) give the full-load obstruction to the proposed
off-diagonal shortcut. Before completing the last state one retains
weighted local forcing, a longitudinal Green current, and the radial
pairing. After completing it the pairing vanishes by the equations
already imposed. No independent sign or relation deleting A,C9,C1 has
been obtained. This does not prove that no DIFFERENT spatial argument
could ever correlate those coefficients.

## 9. Original full sources and the exact remaining debt

The normal sources remain q_i=partial_(nu_i)U_i on the COMPLETE Gamma_i.
The accepted companion in ca96da6a801f83a9 still says, with F=F_1=F_2,

    Fgap=k/(16pi^2)integral_S2[1-(d dot omega)^2]|F|^2>0,
    integral_Gamma_i (d dot nu_i) Im(bar(q_i)
        [d-(d dot nu_i)nu_i] dot grad_Gamma_i q_i)=-k^2 Fgap.

The entire complementary-wall current remains -k^2 Fgap minus the actual
collar current. There is no removal of it, identification of hidden-fluid
fields, PDE extension through material, or sign inference from the local
Green identities above.

The new precise debts are: (i) evaluate the COMPLETE weighted e3 in (6.2)
and either exhibit its periodic derivative or retain its nonzero source
content; (ii) derive an additional actual-source relation inconsistent
with (7.1), or with (7.2) if A=0 is separately proved. The off-diagonal
Green pairing tested here does not supply that independent relation.
Even proving A=0 would leave the opposite-sign two-pole option in (7.2).

All conclusions beyond the cited facts remain AUTHOR_UNVERIFIED.
The P-zero branch, the other X geometries, general N and general CB/SC
remain OPEN. This object is a bounded partial proof and a full-load
obstruction, not a finite-dimensionality substitute or an exclusion.
