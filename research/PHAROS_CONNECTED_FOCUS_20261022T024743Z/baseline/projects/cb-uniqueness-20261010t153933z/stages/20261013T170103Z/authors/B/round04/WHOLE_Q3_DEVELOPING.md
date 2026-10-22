# Whole developing proof: full arbitrary-Q3 pole cancellation and coefficient control

Stage11 B04. PHAROS. AUTHOR_UNVERIFIED; ZERO native submission authority.
One continuing source calculation, not a general original-pair theorem.
The distinct cubic candidate is preserved in STATEMENT.md and PROOF.md.

# Part 0. Original physical setting

Fix k>0 and d in the unit sphere before choosing two obstacles. The
incident field is p(x)=exp(ik d dot x) with coefficient exactly one.
Let D_i, i=1,2, be nonempty bounded open subsets of R^3 with connected
material, connected complete compact embedded one-sided smooth boundary
Gamma_i, and connected own exteriors G_i=R^3 minus closure(D_i).
Let U_i=p+s_i be their actual sound-soft Helmholtz fields on G_i, locally
H^1 up to the wall, with outgoing s_i and complete complex far fields
F_i defined by s_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^-2).
Let E be the unbounded component of G_1 intersect G_2.

Assume Gamma_1 intersect Gamma_2 intersect boundary(E) contains a smooth
embedded closed curve gamma with orthogonal material-outward normals
nu_1,nu_2. Orient its arclength s by T=gamma'=nu_1 cross nu_2. Put
e_1=nu_2,e_2=nu_1 and define x,y,tau by

    T'=x e_1+y e_2, e_1'=-x T+tau e_2, e_2'=-y T-tau e_1.

In the actual tube Phi(s,X,Y)=gamma(s)+X e_1(s)+Y e_2(s), write the
actual walls as (X,Y)=(r,f_1(s,r)) and (-f_2(s,r),r), respectively,
where f_i=sum_(a=2)^9 f_(i,a)(s)r^a+O(r^10). The coefficients contain
their Taylor factorials. All normal coefficients of order at least ten
remain unrestricted.

# Part I. Every complete operator column and both actual inverse states

## 1. Actual entrance and normalization

Use the full original fixed-unit-plane, CB, FF4, exposed closed
orthogonal curve, orientation, frame and actual wall definitions printed
in Part 0 below; no finite-jet matching to a reference is assumed. Only require
one simple zero t=0 with

    tau=t kappa(t), kappa(0)!=0,
    delta=f_(1,3)+f_(2,3), delta(0)/kappa(0)=-P/6,
    P positive odd, 3 not dividing P.

All x,y,kappa and wall coefficients through nine are arbitrary smooth
germs consistent with these conditions. Put

    mu=delta/tau+P/(6t), M(t)=integral_0^t mu,
    alpha_n=[P(n+1)/3-1]/2,
    h_n=t^alpha_n |kappa|^(-1/2)exp(-(n+1)M),
    ell_n=-tau'/(2tau)-(n+1)delta/tau,
    A_l=tau partial_t+2l delta, l=1,2,3,
    R(g)=Res_0[t^(-P)exp(6M)g/tau].

The quotients define finite Laurent-smooth germs, and mu is smooth.
Accepted facts e134fee5ad2d6fa8, 2c98210dc59fde04 and
352e15c5acb74e86 give the actual entrance: equality of the full far
fields supplies two distinct origins n,m in {2,8,14,...}; each leading
real section is a nonzero real multiple of h_n Im(X+iY)^n. Local real
constant elimination, finite full boundary order, and exposure are all
part of that entrance. No equality in hidden fluid is asserted.

For l=1,2 let I_l=A_l^(-1) be the unique inverse on finite Laurent-smooth
germs. Explicitly, if beta=lP/3 and g=t^r g0 with g0 smooth, then

    I_l g=t^r exp(-2lM) S_(beta-r)(exp(2lM)g0/kappa),

where S_b solves tY'-bY=g0 by subtracting its Taylor polynomial
through any integer N>b and integrating its remainder:

    S_b g0=sum_(j=0)^N [g0]_j t^j/(j-b)
       +t^(N+1)integral_0^1 u^(N-b)H(ut)du,
    g0=sum_(j=0)^N[g0]_j t^j+t^(N+1)H.

Here beta-r is noninteger, so all denominators are nonzero. Direct
differentiation proves the inverse, and a noninteger homogeneous power
cannot be finite Laurent-smooth. This proves uniqueness and independence
of r,N. In particular every I_l preserves t^r C-infinity for each
integer r, including negative r. The actual smooth states are obtained
by multiplying their normalized states by h_n; an excess negative
power is retained and would exclude actual smoothness, never discarded.

For any finite Laurent-smooth Z,

    R(A_3 Z)=Res_0[(t^(-P)exp(6M)Z)']=0.             (1.1)

This quotient can be applied to a COMPLETE operator word or a proved
complete combination. It does not permit deletion of a lower forcing.

## 2. Every n-independent bulk and wall atom

Use signed mode tags q for the cosine/sine pair of frequency n+q.
At relative degree j>=2 they are q=2-j,4-j,...,j; at degrees0,1
they are respectively q=0 and q=1. Signed duplicate polynomials are
combined only after evaluation at an actual n; sine frequency zero
is zero. This convention retains n=2 exactly.

Let J(c,s)=(-s,c), u=delta/tau, ellbar=-tau'/(2tau)-u, and define
diagonal operators on mode q by

    D0_q=partial_t+ellbar Id+q tau J,
    V=-u Id+tau J.

The h_n-normalized longitudinal derivative is EXACTLY D0+nV. For a
linear form bX+cY let L(b,c) be the fixed multiplication map

    q -> q+1: ((b C-c S)/2,(c C+b S)/2),
    q -> q-1: ((b C+c S)/2,(-c C+b S)/2).

Put Lrho=L(x,y), Lbeta=L(x'-tau y,y'+tau x),
Leta=L((x'-tau y)'-tau(y'+tau x),
       (y'+tau x)'+tau(x'-tau y)), and K=x^2+y^2.
Define three n-independent operators for every 0<=a<=6:

    Q_a^[2]=(a+1)Lrho^a V^2,
    Q_a^[1]=(a+1)Lrho^a(D0 V+V D0)
                            +a(a+1)Lrho^(a-1)Lbeta V,
    Q_a^[0]=(a+1)Lrho^a D0^2
       +a(a+1)Lrho^(a-1)Lbeta D0+(a+1)K Lrho^a/4
       +a(a+1)Lrho^(a-1)Leta/4
       +5a(a-1)(a+1)Lrho^(a-2)Lbeta^2/24+k^2 1_(a=0)Id.
                                                               (2.1)

Terms with zero prefactor are removed before reading a negative power.
Thus the complete bulk operator is sum_(v=0)^2 n^v Q_a^[v].
Operator order is printed order; D0 differentiates every coefficient
and state to its right. Variable curvature, variable kappa, the
potential, and all lower-state derivatives are included.

Here is an explicit finite formula for every wall coefficient of n.
For source degree j, mode q and shift multiplicity h, set
c=(j+q)/2, b=(j-q)/2 and

    d_(j,q,h,v)=sum_(l=v)^h (-1)^(h-l) binom(b,h-l)/l!
                        *e_(l-v)(c,c-1,...,c-l+1),              (2.2)

where e_s is the elementary symmetric polynomial of degree s in its
printed finite list, e_0=1 and e_s=0 outside 0<=s<=list length.
This is exactly the coefficient of n^v in

    sum_(l=0)^h (-1)^(h-l) binom(n+c,l)binom(b,h-l),

by expanding the finite falling factorial. Define, for i=1,2,

    a_(i,m,h)=sum_(a1+...+ah=m; a_l>=1) product_l f_(i,a_l+1).

For each target r>j and 0<=v<=r-j, define the fixed real row maps

    W_(1;rj)^[v] Z=sum_q sum_(h=1)^(r-j) a_(1,r-j,h)d_(j,q,h,v)
                       [cos(h pi/2)Z_q^c+sin(h pi/2)Z_q^s],
    W_(2;rj)^[v] Z=sum_q sum_(h=1)^(r-j) a_(2,r-j,h)d_(j,q,h,v)
                       [cos((q+h)pi/2)Z_q^c
                                         +sin((q+h)pi/2)Z_q^s]. (2.3)

Their polynomial sums W_(i;rj)(n)=sum_v n^v W_(i;rj)^[v] are the
COMPLETE wall shifts, with the common factor (-1)^(n/2) removed on
wall2. Every coefficient f_(i,a),2<=a<=9, appears wherever its degree
allows; no coefficient of normal degree>=10 can enter r<=8.

## 3. Explicit operator paths for all six source columns

The following finite formulas specify the source columns, rather than
leaving them as unspecified matrices or as Res(full E3).

At target degree r and nonharmonic tag q=2-r,...,r-2 let
E_(r,q) inject a pair at tag q. Let C_r,S_r inject its top cosine or
sine scalar. Put b=(r+q)/2, an integer in {1,...,r-1}. Define

    H_r E_(r,q)(C,S)=E_(r,q)(C,S)-C C_r
        -1_(r odd)sin(r pi/2)sin(q pi/2)S S_r.       (3.1)

This corrects the first ray and, at an odd degree, the second ray of
the particular solution. For 0<=j<r<=7 define the edge map

    T_rj(n)=-C_r W_(1;rj)(n)
       -1_(r odd)sin(r pi/2)S_r W_(2;rj)(n)
       -1_(j<=r-2)sum_(q=2-r,4-r,...,r-2)
          H_r E_(r,q) extract_q Q_(r-2-j)(n)
                                    /[2(r-q)(n+(r+q)/2)].       (3.2)

The denominator is the exact transverse Laplacian eigenvalue
(r-q)(2n+r+q), and is nonzero for every physical n>=2. Thus this is
the full polynomial recursion with the even free sine coordinate
zero, not an approximation to a physical field.

For an even initial degree h in {0,2,4}, define the path operator

    P_hh=S_h,
    P_jh(n)=sum_(h=i0<i1<...<ib=j)
                  T_(ib,i(b-1))(n)...T_(i1,i0)(n)S_h, j>h.       (3.3)

Only strictly increasing paths in {h,...,7} occur. This is a finite
explicit sum; there is no inverse of an unspecified matrix. Expansion
of the recursion V_j=sum_(p<j)T_jp V_p proves (3.3) by induction on j.

For r in {4,6,8} set

    Z_rj(n)=W_(1;rj)(n)-cos(r pi/2)W_(2;rj)(n)
       -1_(j<=r-2)sum_(q=2-r,4-r,...,r-2; r-q=2 mod4)
           extract_q^c Q_(r-2-j)(n)
                                      /[(r-q)(n+(r+q)/2)].      (3.4)

This is the complete boundary/PDE residual divided by n+r. The last
sum follows by integrating sin((n+r)theta)cos((n+q)theta) on
[0,pi/2]; the coefficient divided by n+r is
2/[(r-q)(2n+r+q)] when r-q=2 mod4 and zero otherwise.
All sine projections vanish, also for the signed modes at n=2.

The six explicitly defined source columns are

    B_lj(n)=sum_(p=2j)^(2l+1) Z_(2l+2,p)(n)P_(p,2j)(n),
    (l,j) in {(1,0),(2,0),(2,1),(3,0),(3,1),(3,2)}.              (3.5)

For example a change Z in the free sine at degree n+2j first gives
the entire next odd response

    -(n+2j)Z[a C_(n+2j+1)+e H_(n+2j+1)],
    a=f_(1,2), e=f_(2,2),

by the two wall terms of T_(2j+1,2j). Both coefficients are included.
The even forced cosine responses at every later degree are included
by H_r and the first-wall term; the second-wall residual is Z_rj.
Thus none of the sine, cosine, odd, or lower derivative responses is
removed when the six columns are assembled.

## 4. Full elimination: four finite operator words

Normalize every section by the SAME h_n. Let Z1,Z2 be its free sine
coordinates at relative degrees2,4, and set r1=(n+3)/(n+2),
r2=(n+5)/(n+4). Complete angular compatibility, including the next
odd response, gives

    Z1=-r1 I1 B_10(n)1,
    Z2=-r2 I2[B_20(n)1+B_21(n)Z1].                 (4.1)

For justification of the transport factor, a free unnormalized
z H_j changes the raw next compatibility by
j(j+2)/(j+1)[tau z'+(tau'/2+(j+1)delta)z]. Divide by the full row
degree j+2 and conjugate by h_n; at j=n+2l the result is
(n+2l)/(n+2l+1) A_l Z. This proves every factor in (4.1).
I1,I2 are unique, so no hidden constants can enter.

The complete last normalized load is B_30(n)1+B_31(n)Z1+B_32(n)Z2.
The final resonant condition for an actual phase is therefore C_n=0,
where the fully eliminated formula is

    C_n=(1/n)R[
        B_30(n)1-r1 B_31(n)I1 B_10(n)1
        -r2 B_32(n)I2 B_20(n)1
        +r1 r2 B_32(n)I2 B_21(n)I1 B_10(n)1].       (4.2)

The last free amplitude has exponent alpha_n+P. Its weighted source
must have zero residue. An arbitrary homogeneous solution at that
last degree and all later sections do not change (4.2).
The two original real phases require C_n=C_m=0 for distinct allowed
origins. No arbitrary-input tower or physical realization is used.

# Geometric coefficients in the complete first source

Here are all geometric quantities needed for the residue conclusion.
Set K=x^2+y^2, V0=k^2+K/4 and

    xi1=x'-tau y, xi2=y'+tau x,
    eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
    S=x xi2+y xi1, E0=x xi1-y xi2, T2=x eta2+y eta1.

Where tau is nonzero define

    ell0=-tau'/(2tau),
    Vstar=V0-tau^2-tau''/(2tau)+3(tau')^2/(4tau^2),
    Jop z=z''-2(tau'/tau)z'
             +[K-9tau^2-2tau''/tau+3(tau'/tau)^2]z,
    Gminus=xy(ell0'+ell0^2-tau^2)+S ell0+tau E0
             +Kxy/4+T2/4+5xi1 xi2/12,
    R=(v/2-ae)Vstar+[-a Jop x+e Jop y]/8
        +3tau(ay'+ex')/4-tau'(ay+ex)/8+Gminus/4,
    B=2(ag+ec)+(-2ae+3v)(a^2+e^2)-delta(a^2-e^2)/2
        +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
        -3delta(ay+ex)-delta(x^2-y^2)-tau^2xy/2
        +(delta^2/tau^2)[-2ae-ax+ey+v+xy/2]
        +(delta/tau)[-2(ae)'-a'x+e'y+v']+v tau^2.

# Part II. New full denominator and Green-current proof

# Complete local Q3 denominator cancellation by the actual Green flux

Stage11 B04. PHAROS. AUTHOR_UNVERIFIED developing whole proof.
No native submission is authorized. The full definitions of the six
columns B_lj, both unique inverses I_l=A_l^{-1}, and the residue R are
those reproduced in the accompanying WHOLE_Q3_DEVELOPING.md. This audit
uses every bulk Q0--Q6 and every actual wall coefficient through nine.
It applies to arbitrary smooth x,y,kappa and walls at a simple zero
with delta(0)/kappa(0)=-P/6, P positive odd and 3 not dividing P.
No model-wall condition is imposed.

## 1. The full first inverse has a much smaller denominator

Write u=delta/tau, a=f_(1,2), e=f_(2,2), b=f_(1,3), f=f_(2,3),
v=(f-b)/2, Q=d1-d2+B, Lambda=(a^2-e^2)/2, and V=V_aux.
B,R,V_aux are the COMPLETE geometric expressions in accepted
5c672a0e2a039ba2, not only their wall terms. In particular

 V=(ae)'/tau+(a'x-e'y)/(2tau)+(b'-f')/(4tau)
    +(delta/tau^2)[2ae+ax-ey+(b-f)/2-xy/2]
    +3(ay+ex)/2+(x^2-y^2)/2.

Set I=I1 Q and J=I1 R. The accepted first-row algebra, reproduced
pointwise on each punctured side and then as finite Laurent germs,
gives

 B_10(n)1=n[n A1 Lambda+Q+R/(n+1)+(A1 V-R)/(n+3)].       (1)

Here no period identity is used. Applying the UNIQUE entire inverse
I1, and using I1 A1 Lambda=Lambda and I1 A1 V=V, gives exactly

 Z1=-n^2(n+3)/(n+2) Lambda-n(n+3)/(n+2) I
       -2n/[(n+1)(n+2)] J-n/(n+2) V.                 (2)

The noninteger exponent P/3 makes both inverse identities valid even
when V has negative powers. Formula (2) retains I, J and all their
derivatives. Its denominator divides A1 A2, where from now on
A_b=n+b denotes a PARAMETER factor; the transport remains written
A_l^transport=tau partial_t+2l delta when needed to avoid ambiguity.

## 2. Complete second forcing and cancellation in the second inverse

Use the finite array recurrence, with the SAME h_n for every relative
section. The first forced sine is (2), while the second is initially
zero. The frequency-resolved bounds are

 section   offsets (in order)       particular denominator bounds
 V2        0                        A1
 V3        -1,1                     A1, A2
 V4        -2,0,2                   A1, A1 A2, A1 A2 A3
 V5        -3,-1,1,3                A1, A1 A2, A1 A2 A3, A1 A2 A4.

Their harmonic bounds are respectively A1 A2, A1 A2,
A1 A2 A3, A1 A2 A3 A4. Each new angular inverse at (j,q)
introduces only A_((j+q)/2); a multiplication by rho, beta or
zeta changes the signed tag by at most its transverse degree.
Derivatives in t do not change a parameter denominator. The full
wall shifts are polynomial in n and introduce none.

In the final relative-six wall sum the relative-five section enters
only through its two first transverse derivatives, multiplied by a
and e. Put d=n+5 and m=n+q. Combining a particular with its forced
harmonic correction multiplies its first-wall sine derivative by
m-d sin(5pi/2)sin(qpi/2). Division by (d-m)(d+m), for
q=-3,-1,1,3, gives -1/(2A1),1/6,-1/(2A3),1/2.
The corresponding second-wall cosine factors have the same parameter
poles. This cancels A4 before any residue is taken. The other wall
terms involve only V0--V4. The selected bulk tags -4,0,4 add the
factors A1,A3,A5, respectively. Therefore the ENTIRE E2/h_n has
pointwise denominator dividing

                  A1 A2 A3 A5.                    (3)

This repeats the finite algebra of accepted49bf Section6 at its
pointwise scope, not its periodic A2 cancellation. It remains valid
with the local inverse values I,J because the printed derivative
relations are A1^transport I=Q and A1^transport J=R; no choice of a
periodic primitive or free constant has been imported.

The actual second inverse is

        Z2=-(n+5)/(n+4) I2(E2/h_n).

I2 is independent of n and preserves every finite Laurent order.
The numerator n+5 cancels the LAST odd parameter factor in (3).
Consequently

              denominator(Z2) divides A1 A2 A3 A4. (4)

This cancellation uses the full lower-state response; omitting the
factor (n+5)/(n+4) would falsely predict repeated odd poles later.

## 3. Rebuild all sections and the final full source

After inserting (4), the nonharmonic V4 coefficients remain those
in Section2, while its harmonic sine has denominator A1 A2 A3 A4.
V5's nonharmonic coefficients also remain unchanged. Its new odd
response is -(n+4)Z2[a C_(n+5)+e H_(n+5)], and hence its new part
has denominator A1 A2 A3. The whole harmonic bound is still
A1 A2 A3 A4.

The complete last two nonharmonic rows obey

 section  offsets                  particular denominator bounds
 V6       -4,-2,0,2,4               A1; A1 A2; A1 A2 A3;
                                   A1 A2 A3 A4; A1 A2 A3 A4 A5
 V7       -5,-3,-1,1,3,5            A1; A1 A2; A1 A2 A3;
                                   A1 A2 A3 A4; A1 A2 A3 A4 A5;
                                   A1 A2 A3 A4 A6.

For instance V6's top particular can receive the entire Z2 only at
q=4, so its new inverse supplies A5, not a second copy of an old
factor. V7 at q=5 receives the harmonic V5 and V4 through Q0 and
Q1 respectively, each bounded by A1 A2 A3 A4; its inverse adds A6.
All lower offsets follow by the same tag bound just stated. The
harmonic bounds are A1...A5 and A1...A6, respectively. The final
free sine is zero ONLY in the source representative.

In the final relative-eight wall sum V7 enters only through its
first derivatives multiplied by a,e. Now sin(7pi/2)=-1. For
q=-5,-3,-1,1,3,5, the first-wall particular/harmonic derivative
factor after division is

        -1/(2A1), 1/10, -1/(2A3), 1/6, -1/(2A5), 1/2.

Indeed the numerator is m-d sin(7pi/2)sin(qpi/2), d=n+7,
m=n+q. For alternating tags it equals -(d-m), and for the others
d+m. The second-wall factors differ in fixed signs only and have
exactly the same denominators. The missing A6 is thus removed
POINTWISE from the complete last wall contribution.

The selected final bulk tags -6,-2,2,6 have predivision bounds
1, A1 A2, A1 A2 A3 A4, A1 A2 A3 A4 A5. Their final factors are
A1,A3,A5,A7. All remaining wall terms use only V0--V6. Therefore

 Dstar(n)=(n+1)(n+2)(n+3)(n+4)(n+5)(n+7)

clears the COMPLETE E3/h_n, with NO repeated parameter factor. This
is a pointwise density statement, before the local residue.

The apparent additional 1/n in f(n)=E3/(n h_n) is removable pointwise:
at n=0, H0=0; (2) vanishes; every nonharmonic inverse is regular;
the first two complete forced states and all their descendants
vanish after coincident signed modes are combined. Thus E3/h_n is
zero at n=0. No assumption about a physical zero-degree origin is
used. Consequently Dstar f is a polynomial in n with finite
Laurent-smooth geometric coefficients.

## 4. The full moving-wall Green identity, BEFORE taking the t residue

For n=2,8,14,... put m=-n-8. Form BOTH complete finite columns F,G
through relative degree seven, each with its own two unique forced
states and only its last free sine set to zero. All lower bulk and
both-wall equations hold. Their leading amplitudes satisfy

 h_n h_m=sign(kappa(0)) w,
 w=t^(-P)exp(6M)/tau,
 W=t^(-P)exp(6M),       w=W/tau.

For the exact real gauged operator
L=Delta_perp+D(h^(-2)D)+V, D=partial_t-tau J_rot,
put J_t=h^(-2)(G D F-F D G). Let theta1(t,R),theta2(t,R) be the
actual wall angles bounding the local quadrant sector. Define the
explicit finite coefficient

 K(n;t)=Res_R {R integral_(theta1(t,R))^(theta2(t,R)) J_t dtheta}.
                                                               (5)

Only total relative advance six contributes; the finite columns,
metric expansion and finite endpoint Taylor substitutions determine
(5) completely. No unknown higher section enters this definition.

The exact Green product rule is GLF-FLG=div J, with transverse
current G grad_perp F-F grad_perp G plus the D conormal contribution.
Integrate in the moving angular sector and take Res_R. A radial
derivative has zero Laurent residue. Leibniz differentiation in t
accounts exactly for the endpoint motion; the remaining two lateral
terms are the actual conormal fluxes. The first nonzero wall values
are at degrees n+8,m+8. Their products with the opposite leading
outward derivatives are the ONLY terms at radial degree -1; the
normal/measure corrections raise degree and the D conormal terms
raise degree by at least two. Both wall fluxes are therefore

 m h_m(S_n,1-sigma S_n,2)-n h_n(S_m,1-sigma S_m,2).

The volume coefficient is h_m Pi_(n+8)G8_n-h_n Pi_(m+8)G8_m.
Subtracting the lateral terms gives

 h_m Rraw_n-h_n Rraw_m = partial_t K(n;t).

Since Rraw_n=(n+8)n h_n f(n), this is the POINTWISE identity

 f(m)-f(n)=A3^transport Z(n),
 Z(n)=K(n;t)/[n m sign(kappa(0)) W].                (6)

All angular integrals in (5), after pairing the signed frequencies
and substituting m=-n-8, are rational in n on the even progression.
The endpoint corrections have the same property. Clearing a fixed
finite denominator and using infinitely many n proves (6) as a
rational identity with finite Laurent-smooth coefficient germs.
Equation (6), not just its integrated version, is the required
certificate modulo COMPLETE A3 derivatives.

Applying R gives C(n)=C(-n-8). No periodic total derivative is used:
R(A3^transport Z)=Res_t (WZ)'=0 for integer Laurent germs. The
weight, the two walls, both inverse states and both minus signs from
the negative-degree angular sine have all been retained.

## 5. Exact removal of the even poles and the surviving odd residues

At n=-2 the reflected f(m) is regular, because m=-6 and Dstar has
no factor m+6. Taking the coefficient residue of (6) therefore makes
the ENTIRE n=-2 pole an A3 derivative. At n=-4 the reflection sends
n+4 to -(n+4). The pointwise pole is at most simple, so (6) gives
minus twice its coefficient as an A3 derivative. These are explicit
primitives: respectively -Res_(n=-2)Z(n) and
-Res_(n=-4)Z(n)/2. They contain the whole Green current (5).

Thus the COMPLETE LOCAL RESIDUE C(n) has only the simple poles
n=-1,-3,-5,-7. Put lambda=(n+4)^2. Reflection then gives

 C(n)=P(lambda)+C9/(lambda-9)+C1/(lambda-1),          (7)

where P is a real polynomial. At this stage boundedness of P at
infinity has NOT been proved; (7) is not yet a three-dimensional
span claim or an original-pair exclusion.

Here are exact full-word prescriptions for the actual pole coefficients.
Put L(n)=Dstar(n) E3/h_n, using the four complete operator words,
with all scalar denominator cancellations made before evaluating.
Then

 C9= -R(L(-1))/24,        C1= -R(L(-3))/24.          (8)

For n=-1 the derivative of Dstar is 144 and the extra division by
n is -1, so Res_(n=-1)C=-R(L(-1))/144; multiply by
2(n+4)=6 to get C9. At n=-3 the derivative is 16 and n=-3,
giving -R(L(-3))/48; multiply by 2(n+4)=2 to get C1.
Equations (8) do not fit sampled origins. They are exact finite
geometric-word formulas, although expansion into short geometric
invariants and determination of their correlation are still unpaid.

The top wall coefficient f_(1,9)-f_(2,9) enters C as its residue
with coefficient one, because the leading H_n first-wall derivative
is n and the normalized second-wall derivative is also n. No such
coefficient enters either forced inverse or another term at this
normal degree. Hence it changes only the constant part of P. This
is coefficient dependence for the GIVEN source, not a permitted
wall deformation or an equal-data realization.

## 6. Precise remaining gap

The first unpaid identity is that every positive-degree coefficient
of P in (7) vanishes as an A3 derivative. Full finite-field Laurent
checks with all geometric/mixed terms at P=1 and P=5 support this,
but they are not a universal proof. A symbolic differential-jet
calculation is now extracting the top complete coefficients, keeping
I, J and the second inverse response. Even if P is constant, the
three scalar coefficients in (7) still need a proved correlation
or positive normalization before two physical origins can be excluded.
No such sign follows merely from (7), and no sixty-inequality condition
is being substituted for that missing physical argument.
