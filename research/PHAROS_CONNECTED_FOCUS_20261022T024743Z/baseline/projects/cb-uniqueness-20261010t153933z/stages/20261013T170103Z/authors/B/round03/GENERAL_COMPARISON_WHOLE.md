# Whole developing Q3 general-geometry comparison

Stage11 B03. PHAROS. AUTHOR_UNVERIFIED. No native submission.
This single reviewable body contains the complete rational operator-word
calculation, full divided differences and sign consumers, the developing
full-source reflection proof, and the explicit coefficient diagnostic.
The parts are internal steps of ONE developing comparison argument;
none is used as an unverified external fact. This is separate from the
frozen evaluated finite-jet STATEMENT.md/PROOF.md, now accepted as
2978768bbff6e4fe. No acceptance coverage transfers between the objects.

The original physical setup is as follows. Fix k>0 and d in S^2 and the
coefficient-one plane p(x)=exp(ik d dot x). D_1,D_2 are nonempty bounded
open subsets of R^3 with path-connected material, connected complete
compact embedded one-sided C-infinity boundaries Gamma_i, and connected
own exteriors G_i. Their actual sound-soft fields U_i=p+s_i solve
(Delta+k^2)U_i=0 throughout G_i, vanish on the full Gamma_i, and have
outgoing s_i with FF4 convention s_i(R omega)=exp(ikR)F_i(omega)/(4 pi R)
+O(R^-2). E is the unbounded component of G_1 intersect G_2. An exposed
smooth embedded closed curve gamma lies in both walls and boundary E,
with material-outward normals nu_1 dot nu_2=0 along it. Orient arclength
s by T=gamma'=nu_1 cross nu_2 and set e_1=nu_2,e_2=nu_1. Define x,y,tau
by T'=x e_1+y e_2, e_1'=-x T+tau e_2, e_2'=-y T-tau e_1. In the actual
tube gamma(s)+X e_1(s)+Y e_2(s), the walls are (r,f_1(s,r)) and
(-f_2(s,r),r), with real smooth coefficients f_(i,a) of r^a, a>=2,
including their factorial denominators. Higher coefficients are kept
where their degree permits. Select t=s-s0, tau=t kappa with kappa(0)!=0,
and delta=f_(1,3)+f_(2,3) satisfying delta(0)/kappa(0)=-P/6, where P is
positive odd and coprime to3. No reference finite-jet matching is assumed.

The accepted entrance inputs are e134fee5ad2d6fa8,2c98210dc59fde04,
352e15c5acb74e86. The local finite tube algebra of5c672a0e2a039ba2 is
reproduced. No nowhere-zero global theorem is carried through this zero.
General CB remains OPEN: the sign tests below are additional geometric
conditions, not consequences asserted for an arbitrary surviving pair.


# Part I. Complete operator words and all-origin comparisons

# Complete rational operator words and a finite all-origin sign test

Stage11 B03. PHAROS. AUTHOR_UNVERIFIED. Classifications NEW_IDENTITY,
NECESSARY_CONSTRAINT, and a developing SCOPED_PAIR_EXCLUSION condition.
This body is separate from the frozen evaluated finite-jet candidate.
All calculations below are included as one argument, not used as
unverified predecessor lemmas. No native submission is authorized.

## 1. Actual entrance and normalization

Use the full original setup stated at the start of this whole body. Do NOT
assume the frozen evaluated theorem's finite-jet matching. Only require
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

## 5. A finite rational basis with explicit geometric word coefficients

Expand each wall edge using (2.2)--(2.3), and each bulk edge using
(2.1). Thus every atomic edge has weight either n^v or n^v/(n+b)
times the fixed geometric operator printed in (3.2) or (3.4).
The remaining constant denominators, signs, ray factors and factorials
belong to that operator. A wall atom has v<=r-j; a bulk atom has
v<=2 and b in {1,...,7}. Expand the numerators n+3,n+5 of r1,r2
into two atoms each and keep their denominators n+2,n+4.

Let Omega be precisely the finite set of all such atomic choices in
the four path sums of (4.2), with the signs of those four terms.
For omega in Omega let a_omega be its total numerator power of n,
e_(omega,b) its number of denominators n+b, and O_omega its ordered
geometric operator word. O_omega contains at most I1 once and I2 once,
in their printed order; all other factors are explicitly (2.1)--(3.4).
Define the n-independent real scalars

    c_(a,e)=sum_(omega: a_omega=a, e_omega=e) R(O_omega 1).       (5.1)

This is an explicit finite expression for EVERY coefficient, solely
in geometric germs, the two fixed inverses, and the fixed residue.
No coefficient is fitted from sampled origins or left as an unknown
amplitude. A residue kills a total A3 derivative only after a complete
word combination has been identified as such by (1.1).

The entire functional, before any optional cancellation, is exactly

    C_n=sum_(a,e) c_(a,e) n^a /
                    [n product_(b=1)^7(n+b)^e_b].               (5.2)

Here 0<=a<=14 and sum_b e_b<=8. More precisely a-sum e_b<=12.
To verify these bounds, every path in B_lj has total degree advance
2l+2-2j. A bulk denominator consumes an edge advance at least2;
the numerator degree of an edge is at most its advance. The four
word families in (4.2) have respectively total column advances
8,10,10,12; the last three acquire respectively one,one,two extra
numerator factors and the same number of denominators from r1,r2.
Thus their denominator counts are at most4,6,6,8, their numerator
degrees at most8,11,11,14, and their numerator-minus-denominator
degrees at most8,10,10,12. This proves the bounds for all atoms.

Use the deliberately nonminimal positive denominator

    H(z)=z product_(b=1)^7(z+b)^8=sum_(j=0)^57 h_j z^j.

No degree reduction is claimed or needed. Formula (5.2) becomes

    C_n=p(n)/H(n), p(z)=sum_(i=0)^68 p_i z^i,        (5.3)
    p_i=sum_(a,e)c_(a,e)
            sum_(r1+...+r7=i-a; 0<=r_b<=8-e_b)
                product_(b=1)^7 binom(8-e_b,r_b)b^(8-e_b-r_b).
                                                               (5.4)

The same formula with e=0 and i replaced by j-1 defines h_j;
h_0=0. The bound68 is 56+12. It is a conservative common denominator
bookkeeping bound, not an exclusion or a claim of minimal degree.
Every p_i is now an explicitly given finite sum of the operator words
(5.1). No old source or geometric coefficient is omitted.

All these coefficients use only a finite geometric jet. The worst
normalized pole in the three complete passes is12, and matching the
geometric jets through N=P+13 changes that load by t^(N-12)C-infinity
and the weight by t^(N-P-1)C-infinity. Their product difference is
smooth. The full filtration argument is reproduced in Part IV, local Part II
Section9. It applies to each finite atom before sums as well; it does
not make a small-error claim uniform in n.

The two inverses are themselves finite triangular operations on the
jets needed for these coefficients. Write kappa=sum_(a>=0)kappa_a t^a,
delta=sum_(a>=0)delta_a t^a, g=sum_(r>=r0)g_r t^r, and
I_l g=sum_(r>=r0)z_r t^r. Coefficient comparison in A_l z=g gives

    z_r={g_r-sum_(a>=1)[kappa_a(r-a)+2l delta_a]z_(r-a)}
                         /[kappa_0(r-lP/3)].        (5.5)

The sum stops at a=r-r0; coefficients below r0 are zero. Every
denominator is nonzero for integer r and l=1,2. Thus evaluating any
word residue requires only finitely many Taylor coefficients and the
explicit rational operations in(5.5), including every negative r.
There is no unresolved differential equation hidden in the sign tests.

## 6. Explicit divided difference and a proved finite sign condition

Extend p_i,h_i by zero outside their stated ranges. For n!=m define

    Delta(n,m)=(C_n-C_m)/(n-m).

Direct subtraction of (5.3), followed by the finite geometric-sum
identity (n^b-m^b)/(n-m)=sum_(r=0)^(b-1)n^(b-1-r)m^r, gives

    Delta(n,m)=Rpoly(n,m)/[H(n)H(m)],
    Rpoly(n,m)=sum_(0<=j<i<=68)(p_i h_j-p_j h_i)
                    (nm)^j sum_(r=0)^(i-j-1)n^(i-j-1-r)m^r.
                                                               (6.1)

This is the requested entire divided difference: each p_i is the
explicit geometric word expression (5.4). In monomial form it is

    Rpoly(n,m)=sum_(a,b>=0)rho_ab n^a m^b,
    rho_ab=sum_(j=0)^min(a,b)
               [p_(a+b+1-j)h_j-p_j h_(a+b+1-j)].                (6.2)

Only a,b<=67 and a+b<=124 can contribute. Formula (6.2) follows by
putting r=b-j in (6.1); no interpolation is involved.

For a finite sign test suited to all allowed origins set

    Q(u,v)=Rpoly(2+6u,2+6v)=sum_(a,b>=0)q_ab u^a v^b,
    q_ab=6^(a+b)sum_(c>=a,d>=b)binom(c,a)binom(d,b)
                                  2^(c+d-a-b)rho_cd.            (6.3)

All sums are finite with the preceding bounds. The following is a
CHECKABLE sufficient condition on the full arbitrary geometry:

    There exists epsilon in {1,-1} such that
    epsilon q_ab>=0 for EVERY coefficient in (6.3),
    and epsilon q_00>0.                             (SIGN)

Under SIGN, epsilon Q(u,v)>=epsilon q_00>0 for all u,v>=0.
Since H(n)H(m)>0 for n,m>=2, equation (6.1) implies a strictly
nonzero divided difference for any two distinct allowed origins.
But the actual two real phases require C_n=C_m=0. This contradiction
proves a conditional exclusion for the original pair. This implication
is the consumer, not a conclusion inferred just from rationality or a
matrix rank definition. SIGN is an additional finite geometric test;
it is not asserted to follow from equal far fields.

## 7. Inclusion of the evaluated class and a complete remainder condition

For the exact finite-jet class of STATEMENT.md the integrated internal
calculation in Part IV gives

    C_n=A0+B0/d(n), d(n)=(n+1)(n+7),
    A0=-6D5 S/(P kappa0^2), B0=18k^2 xi S/(P kappa0^2).

If B0!=0, write G(z)=H(z)/d(z). It is a polynomial with nonnegative
coefficients. Equations(6.1)--(6.3) then give the COMPLETE expression

    Q(u,v)=-B0(12+6u+6v)G(2+6u)G(2+6v).            (7.1)

Every coefficient after multiplication by epsilon=-sign(B0) is
nonnegative, and its constant coefficient is 12|B0|G(2)^2>0.
Thus SIGN contains every xi S!=0 member of the evaluated finite-jet
class, without treating that class as an open neighborhood. If B0=0
and A0!=0, no origin is possible by the constant functional; this
separate zero-origin case is already part of the frozen candidate.

For a quantitative version fix any such reference with B0!=0 and
compute the actual p_i by (5.4). Let

    p_ref=A0 H+B0 G, delta p_i=p_i-[z^i]p_ref,
    g_ab=[u^a v^b](12+6u+6v)G(2+6u)G(2+6v).

Compute delta q_ab from delta p_i by the LINEAR formulas(6.2)--(6.3).
The exact full-geometry remainder test is

    epsilon delta q_ab>=-|B0|g_ab for every a,b,
    epsilon delta q_00> -|B0|g_00,
    epsilon=-sign(B0).                              (REMAINDER)

It implies SIGN directly. This includes EVERY curvature, kappa, wall
and inverse-state coefficient through the entire formula; none is
represented by an unspecified small term. An entirely absolute bound
is also available: let L_(ab,i) be the coefficient q_ab obtained from
(6.2)--(6.3) with p_i=1 and all other p coefficients zero. Requiring

    sum_i |L_(ab,i)| |delta p_i| <= |B0|g_ab

for every a,b, with strict inequality for (0,0), implies REMAINDER.
All constants in this bound are explicit finite integer/rational
combinations of h_j,2 and6; delta p_i are the explicit geometric words.

The high coefficient conditions are essential. Where g_ab=0, the
oriented test demands epsilon delta q_ab>=0, and the absolute bound
demands exact vanishing of its error bound. In particular no arbitrary
small finite-jet perturbation estimate implies these inequalities:
new high powers can dominate at arbitrarily large origins. This is
why a uniform norm-smallness claim is not made.

## 8. A smaller exact sign test on the actual origin progression

The full bivariate test can be replaced by a univariate test of the
consecutive allowed-origin difference, without bounding n or replacing
discrete origins by a continuum of physical modes. Put

    Kstep(z)=[p(z+6)H(z)-p(z)H(z+6)]/6,
    Kstep(2+6u)=sum_(a=0)^124 s_a u^a.              (8.1)

Here every coefficient is explicit. With binomial coefficients zero
outside their integer range, first put

    k_r=(1/6)sum_(i=0)^68 sum_(j=0)^57 p_i h_j 6^(i+j-r)
                        [binom(i,r-j)-binom(j,r-i)],
    s_a=6^a sum_(r=a)^124 binom(r,a)2^(r-a)k_r.     (8.2)

The degree125 terms in the numerator cancel. Thus124 is a valid
bound, and terms with i+j<r in (8.2) are zero. These are finite linear
combinations of the full geometric operator-word coefficients(5.4).

The sufficient condition is now only125 scalar inequalities:

    epsilon s_a>=0 for every 0<=a<=124,
    epsilon s_0>0 for one epsilon in {1,-1}.        (STEP)

Under STEP, for every n=2+6u with u>=0,

    epsilon [C_(n+6)-C_n]/6
       =epsilon Kstep(n)/[H(n)H(n+6)]>0.

For two actual origins m=n+6b, integer b>=1, the ENTIRE divided
difference has the exact telescoping representation

    (C_m-C_n)/(m-n)
       =(1/b)sum_(r=0)^(b-1)
          Kstep(n+6r)/[H(n+6r)H(n+6r+6)].          (8.3)

Every summand has the strict sign epsilon, excluding two zeros.
This pays the all-origin consumer without a claim based just on
polynomial degree or a defined matrix. It also gives an explicit
positive lower bound by replacing epsilon Kstep(n+6r) by
epsilon s_0 in the sum. The bound may decay as origins increase,
but its sign remains strict for every finite pair.

The reference class passes this test exactly:

    Kstep(z)=-2B0(z+7)G(z)G(z+6),
    Kstep(2+6u)=-2B0(9+6u)G(2+6u)G(8+6u).          (8.4)

Its coefficients have the sign -sign(B0), and its constant term is
nonzero. For a full actual geometry write s_a=s_a^ref+delta s_a,
where delta s_a is obtained from delta p_i by(8.2). The complete
remainder condition is epsilon delta s_a>=-epsilon s_a^ref for all
a, strictly at a=0, with epsilon=-sign(B0). No coefficient, including
the high-degree ones with zero reference margin, is omitted. An
absolute version uses the sum of |delta p_i| times the absolute
coefficient in(8.2), exactly as in Section7. The actual interval and
all allowed origins are unchanged by this normalization.

## 9. Complete adjoint cancellation of the second inverse in the residue

There is an additional normalization of the WHOLE four-word expression,
which pays a cancellation before any coefficient sign test. It is not
permission to remove the actual second forced state.

Let w=t^(-P)exp(6M)/tau be the full residue density and put

    sigma=w'/w=6delta/tau-tau'/tau,
    partial_t^*=-partial_t-sigma.

For finite Laurent-smooth real germs f,g, the zero residue of (wfg)'
gives R(f partial_t g)=R((partial_t^* f)g). Multiplication by any real
coefficient is self-adjoint for this BILINEAR pairing. Transpose the
finite angular maps and reverse operator order to define the adjoint
of each completely specified differential column B_lj(n). This is a
finite explicit operation on the atom formulas; no boundary term or
unknown state is suppressed. In particular

    A_l^*=-A_(3-l), l=1,2,
    R(f I2 g)=-R((I1 f)g),
    R(f I1 g)=-R((I2 f)g).                          (9.1)

For the second identity write f=A1 I1 f and g=A2 I2 g. The product
rule gives A3[(I1 f)(I2 g)]=f I2 g+(I1 f)g; applying(1.1) proves
it. The third identity is identical with indices interchanged.
This proof uses the COMPLETE inverse values, including negative powers.

Define the following explicitly determined scalar germs, at fixed n:

    f=B_10(n)1, h=B_20(n)1, b=B_30(n)1,
    a=B_31(n)^*1, g=I1[B_32(n)^*1], u=I1 f.

Applying(9.1) to the two COMPLETE terms containing I2 in(4.2) gives

    n C_n=R[b-r1 a u+r2 g h-r1 r2 g B_21(n)u]
         =R[b+r2 g h-r1{a+r2 B_21(n)^*g}u].         (9.2)

Every derivative in B21 and its adjoint still acts on the entire old
state. The two signs of the I2 terms have been reversed together by
the proved product identity. Thus the final scalar can be evaluated
using two applications of the SAME I1 and finite differential words,
while the physical reconstruction still has both original forced
states Z1,Z2. This is a concrete alternative cancellation method,
not a relabeling of Res(E3).

The resulting pairing is not automatically positive. Even for the
reference tau=t, M=0 and odd P, R(f^2)=[t^P]f^2. The smooth real
functions f=1+t^P and f=1-t^P give respectively +2 and -2. This is
only a minimal test of an abstract positivity shortcut; these f are
not asserted to be actual source states. Therefore(9.2) does not by
itself supply a sign for the correlated geometric words. Such a sign
requires the full coefficient tests or a new property of those words.

The actual additional coefficient and its complete lower-state table
are given in Part III of this whole body. Its nonzero 1/D4(n) term shows
that reducing all n dependence to the evaluated reference's single
nonconstant factor is also unavailable as a general algebraic identity.

## 10. Exact remaining gap

The complete conditional chain is

    original equal-data pair -> two distinct actual origins and C=0
    -> full formula(5.2) and divided difference(6.1)
    -> contradiction IF SIGN, REMAINDER, or STEP holds.

The first unpaid general arrow is from the surviving original geometry
and full physical source to SIGN, REMAINDER, STEP, or another proved
nonvanishing property. Arbitrary geometry has no assigned signs for
the residues(5.1). A nonzero polynomial or finite basis does not itself
exclude two origins. The separate developing coefficient diagnostic
will test which actual terms prevent a simpler sign argument.
Other reduced denominators, flat zero sets, nonorthogonal X and N
remain outside this calculation. General CB uniqueness is OPEN.

# Part II. Full-source formal Green reflection

# Full-source reflection by a formal Green pairing

Stage11 B03. PHAROS. AUTHOR_UNVERIFIED. This developing whole argument
is separate from the frozen evaluated finite-jet candidate. No native
acceptance or reviewer coverage is asserted for it.

This is an attempted structural cancellation of the complete general
Q3 functional in Part I of this whole body. All wall terms, variable curvature and
kappa, both forced states, and their lower derivatives are retained.
The negative-degree column used below is a mathematical coefficient
test, not an incident field, a physical origin, or a material PDE
extension. It is never required to be a smooth scattering solution.

## 1. Rational continuation and its dual normalization

Retain the original geometry and all definitions of Part I of this whole body.
For a fixed P positive odd with 3 not dividing P, its complete
rational-word expression defines a rational function C(n), including
at nonphysical arguments away from its finitely many printed poles.
At actual origins n=6r+2 it equals the necessary full residue C_n.
For this argument first take any such positive origin integer n and put

    m=-n-8.

Then m<=-10, so none of the denominators m+b,0<=b<=7, is zero.
The exponent alpha_m=[P(m+1)/3-1]/2 is an integer, generally negative.
The normalized generator h_m=t^alpha_m |kappa|^(-1/2)exp(-(m+1)M)
is therefore a finite Laurent-smooth germ. The SAME two normalized
inverses I1,I2 still have noninteger exponents P/3,2P/3 and are well
defined on this Laurent class. No smooth homogeneous freedom is added.

The complete finite recursion through relative degree7 makes sense at
m. A term of homogeneous degree m+j and signed angular frequency m+q
means R^(m+j)cos((m+q)theta) or its sine, where R>0 is the transverse
radius. Negative degrees define smooth functions on the punctured
transverse plane. The harmonic inverse denominator remains
(j-q)(2m+j+q), nonzero. The falling factorial wall substitutions also
remain valid: for a negative integer exponent, Taylor expansion of
(1+iu)^a through the required finite power gives the same generalized
binomial coefficient. Thus the algebra is the SAME complete recursion,
not a new reflection hypothesis.

Put A=h_n, B=h_m, with their fixed real normalizations. Their product is

    AB=t^(-P-1)|kappa|^(-1)exp(6M)
       =sign(kappa(0))*w,
    w=t^(-P)exp(6M)/tau.                            (1.1)

This is exact on both punctured t halves and as Laurent germs.

## 2. Two complete finite columns and their first residuals

Let F be the column at n and G the column at m, each built through
relative degree7. In both columns solve the first two COMPLETE forced
transports with I1,I2. Set only the last free coordinate at relative
degree6 to zero, thereby defining the named final load. Both of its
forced cosine/odd responses are still built by the same recursion.
Their leading terms are

    F=A R^n sin(n theta), G=B R^m sin(m theta).

Here and below an equality of a leading term includes the higher
relative-degree sections just specified. The finite columns satisfy
all bulk equations through degree n+5 and m+5 respectively, and both
wall substitutions through degree n+7 and m+7. At the first unused
degrees define the actual lower wall residuals S_(n,1),S_(n,2) and
S_(m,1),S_(m,2) by

    F|wall_i=S_(n,i) R^(n+8)+higher powers,
    G|wall_i=S_(m,i) R^(m+8)+higher powers.           (2.1)

Replacing the graph parameter r by the polar radius R changes neither
leading coefficient: R=r(1+O(r^2)), and every lower wall residual is
zero. This remains true for negative integer degrees.

Let G8_n be the full source used to solve the next transverse Laplacian,
namely -sum_(a=0)^6 Q_a F_(n+6-a), and similarly G8_m. For the exact
gauged tube operator L,

    L F=-G8_n+terms of degree at least n+7,
    L G=-G8_m+terms of degree at least m+7.          (2.2)

The complete raw compatibility residuals are

    Rraw_n=Pi_(n+8)G8_n+(n+8)(S_(n,1)-sigma S_(n,2)),
    Rraw_m=Pi_(m+8)G8_m+(m+8)(S_(m,1)-sigma S_(m,2)),
    sigma=(-1)^(n/2)=(-1)^(m/2),
    Pi_j Q=integral_0^(pi/2)sin(j theta)Q(theta)dtheta.
                                                               (2.3)

They equal (n+8)E3_n and (m+8)E3_m, including for the negative
argument m, by the same integration-by-parts identity. Put

    f_n=E3_n/(nA), f_m=E3_m/(mB),
    C(n)=Res_t(w f_n), C(m)=Res_t(w f_m).            (2.4)

These are the normalized quantities of the complete rational formula.

## 3. The exact divergence identity and both lateral walls

Use the coordinates (t,X,Y), with flat volume dt dX dY AFTER the
real tube gauge. Put v=(1,tau Y,-tau X) in these coordinates and
h=1-xX-yY. The gauged operator is

    L=Delta_perp+D(h^(-2)D)+V,
    D=v dot grad, div v=0,
    V=k^2+(x^2+y^2)/(4h^2)+(D beta)/(2h^3)+5beta^2/(4h^4).

The coefficient V is real multiplication and cancels in the following
EXACT identity, which follows by product differentiation:

    G L F-F L G=div J,
    J_perp=G grad_perp F-F grad_perp G
                 +v_perp h^(-2)(G D F-F D G),
    J_t=h^(-2)(G D F-F D G).                        (3.1)

No division by tau occurs in this identity. Its coefficients include
the full variable geometry. Only the finite degrees already described
can contribute to the residue used next.

Take the coefficient of R^(-1) after integrating over the actual local
fluid angular sector and multiplying by R, and then the coefficient
of t^(-1). Equivalently, use the formal residues Res_t Res_R of the
divergence identity. All expansions involved are finite Laurent
expansions with smooth coefficient remainders; differentiating an
integer-power Laurent expansion has zero residue. This is coefficient
extraction, not an assumption of analytic continuation or convergence.

The radial and t derivative terms give zero residues after integration
by parts. The moving angular endpoints supply precisely the two
lateral wall conormal fluxes of(3.1). This can also be obtained first
on a truncated annular sector, where the classical product rule and
parameter differentiation apply, then by comparing the finite powers.

Only the first residuals(2.1) multiplied by the opposite leading normal
derivative contribute to their R^(-1) coefficient. All lower wall
values are zero; multiplying a higher residual or a higher derivative
raises the power. Corrections to the transverse normal/measure are
O(R), and the extra conormal term from v is O(R) times a degree-
preserving derivative, whereas the leading transverse derivative
lowers degree by one. Those terms cannot reach R^(-1) here.
Wall tangential motion has the same higher-order property because
f_i(t,r)=O(r^2). Therefore the required leading flat-wall normal
derivatives, with normals OUTWARD FROM THE FLUID SECTOR, are

    wall1: partial_out F=-n A R^(n-1),
           partial_out G=-m B R^(m-1),
    wall2: partial_out F= n sigma A R^(n-1),
           partial_out G= m sigma B R^(m-1).        (3.2)

Both walls contribute. Their combined coefficient in
G partial_out F-F partial_out G is

    m B(S_(n,1)-sigma S_(n,2))
       -n A(S_(m,1)-sigma S_(m,2)).                 (3.3)

This is the complete lateral boundary term; omitting either part
would change the reflection identity.

## 4. Volume coefficient and the reflection identity

By(2.2), the only volume products contributing to the transverse
residue pair the first bulk residual with the opposite leading term.
The angular endpoints may now be replaced by0,pi/2: their difference
is O(R), while the first integrand times R has degree-1, so moving
them affects higher powers only. Since

    m=-(n+8), n=-(m+8),

the angular coefficient of G L F-F L G is

    B Pi_(n+8)G8_n-A Pi_(m+8)G8_m.                 (4.1)

In particular both minus signs from L F=-G8_n and
sin(m theta)=-sin((n+8)theta) are retained.
Equating the residue of(4.1) to that of(3.3), and using
m=-(n+8), n=-(m+8), gives

    Res_t[B Rraw_n-A Rraw_m]=0.                     (4.2)

From(2.3)--(2.4), the expression inside this residue is

    AB[(n+8)n f_n-(m+8)m f_m]
       =nm AB(f_m-f_n).

The factor nm is nonzero, and(1.1) converts the remaining residue
to a fixed nonzero real factor times C(m)-C(n). Consequently the
complete source obeys

    C(n)=C(-n-8)                                   (REFLECTION)

for every positive allowed n. Both sides are the rational functions
defined by the full operator words. They have no poles at these
arguments. Clearing their fixed denominator gives a polynomial that
vanishes at infinitely many distinct allowed n. Successive polynomial
division, or induction on its degree, implies it is identically zero.
Thus REFLECTION is a rational identity, not a finite-sample inference.

The entire argument retained the two forced states of BOTH columns,
the whole PDE and both wall residuals. The negative-degree column is
used only inside this finite coefficient calculation. No second
physical incidence, hidden-fluid equality, or material PDE extension
has been introduced.

## 5. A smaller full-geometry basis and its actual two-origin consumer

This section is an internal consequence of the preceding attempted
proof, not an accepted downstream fact. Let p,H be the full polynomials
of Part I of this whole body, so C(n)=p(n)/H(n), deg p<=68 and

    H(n)=n product_(b=1)^7(n+b)^8.

Write z=n+4 and lambda=z^2. Then

    H(n)=n E(lambda),
    E(lambda)=lambda^4(lambda-1)^8(lambda-4)^8(lambda-9)^8.       (5.1)

The reflection n -> -n-8 is z -> -z, leaving E invariant. It follows
that p(n)/n is an even polynomial in z. To check that it is a
POLYNOMIAL, a possible pole at n=0 would be carried by reflection
to n=-8; the original rational expression has no pole at -8. Therefore
p(0)=0. After division by n, its degree is at most67; evenness in z
makes the degree at most66. Hence

    C(n)=S(lambda)/E(lambda), deg S<=33.             (5.2)

If p_i are the explicit full geometric word coefficients, those of S
are explicitly

    S_j=sum_(i=2j+1)^68 p_i binom(i-1,2j)(-4)^(i-1-2j),
                         0<=j<=33.                 (5.3)

All odd coefficients of p(z-4)/(z-4) vanish by the proved reflection.
This is a consequence of the FULL Green pairing, not deletion of
individual n-dependent terms or an assumed symmetry of the geometry.

For two allowed positive origins n,m, put lambda_n=(n+4)^2 and
lambda_m=(m+4)^2. The full divided difference is now

    (C_n-C_m)/(n-m)
       =(n+m+8)[S(lambda_n)E(lambda_m)-S(lambda_m)E(lambda_n)]
            /[(lambda_n-lambda_m)E(lambda_n)E(lambda_m)].        (5.4)

Define the degree-at-most60 polynomial

    T(lambda)=S'(lambda)E(lambda)-S(lambda)E'(lambda),
    T(36+u)=sum_(a=0)^60 t_a u^a.                   (5.5)

Every coefficient is an explicit finite convolution of(5.1),(5.3).
If some epsilon in {1,-1} obeys

    epsilon t_a>=0 for ALL 0<=a<=60,
    epsilon t_0>0,                                 (REFLECTED SIGN)

then epsilon (S/E)'=epsilon T/E^2>0 on lambda>=36. Since the actual
lambda_n are strictly increasing with n>=2, (5.4) is nonzero for
distinct actual origins. This contradicts their necessary C_n=C_m=0.
Thus REFLECTED SIGN is a complete additional geometric sufficient test,
using61 scalar coefficient inequalities and the full general geometry.
It is not asserted to follow automatically from the original source.

For the evaluated finite-jet class C=A0+B0/(lambda-9),

    T(lambda)=-B0[E(lambda)/(lambda-9)]^2.

All coefficients of the square after lambda=36+u are nonnegative,
and its constant coefficient is positive. Taking epsilon=-sign(B0)
shows exact inclusion when B0!=0. A complete coefficientwise remainder
test is obtained by adding delta T_a to these reference coefficients
and requiring epsilon delta T_a>=-epsilon T_a^ref, strictly at a=0.
This condition includes every coefficient, also those with zero
reference margin; it is not an unspecified smallness assertion.

The nonzero extra D4(n) coefficient in Part III of this whole body is
consistent with this identity: D4=(lambda-9)(lambda-1). Reflection
therefore preserves the genuinely additional origin dependence; it
does not revive the disproved two-function simplification.

Here is a more quantitative all-origin condition, with EVERY additional
coefficient explicitly accounted for. For a selected reference B0!=0
put epsilon=-sign(B0) and define the strictly positive numbers

    b_a=[u^a](36+u)^8(35+u)^16(32+u)^16(27+u)^14,
                                        0<=a<=54.              (5.6)

Every factor has positive coefficients and positive constant term,
so b_a>0 throughout this entire range. The reference signed derivative
coefficients are |B0|b_a for a<=54 and zero for55<=a<=60. For the
ACTUAL fully computed coefficients t_a in(5.5), let
delta t_a=t_a+B0 b_a for a<=54. It suffices to check

    eta0=max_(0<=a<=54) |delta t_a|/(|B0|b_a)<1,
    epsilon t_a>=0 for EVERY 55<=a<=60.             (DOMINANCE)

There is no unlisted remainder. This condition gives the actual bound

    epsilon T(36+u)>=(1-eta0)|B0|
          (36+u)^8(35+u)^16(32+u)^16(27+u)^14

for all u>=0. Division by E^2 yields

    epsilon dC/dlambda >= (1-eta0)|B0|/(lambda-9)^2,
                                      lambda>=36.              (5.7)

Integrating between the two physical lambda values proves the COMPLETE
uniform divided-difference bound, for all distinct allowed n,m:

    epsilon (C_n-C_m)/(n-m)
       >=(1-eta0)|B0|(n+m+8)
                /[((n+4)^2-9)((m+4)^2-9)]>0.       (5.8)

Thus this sufficient test has the same quantitative all-origin shape
as the paid reference mechanism, while covering every additional
coefficient by either an explicit low-coefficient error bound or one
of the SIX high-coefficient signs. It is one-sided in those six
directions and is NOT an open-neighborhood claim for arbitrary jets.

Those high signs are concrete. For example, writing S_j for the
coefficient of lambda^j in S and using E_28=1,E_27=-112,E_26=5880,
the three highest coefficients after the shift lambda=36+u are

    t_60=5 S_33,
    t_59=4 S_32+10128 S_33,
    t_58=3 S_31+7936 S_32+10083432 S_33.             (5.9)

The other three high coefficients follow from the same finite
convolution(5.5). Every S_j is the explicit geometric word expression
(5.3), so these are actual finite geometric tests, not unknown field
constants. No claim is made that these highest coefficients are
nonzero for some realizable geometry, or that original equal-data
hypotheses fix their signs. Their exact values are the next structural
cancellation/sign question. The additional D4 coefficient already
evaluated in the diagnostic must also remain in the low coefficients.

## 6. Precise current status

The formal Green calculation and reflected sign test are author
mathematics awaiting independent/native scrutiny. The key proof
obligation to scrutinize is the two-variable residue Green identity
with moving original-wall boundaries in Section3 and its exact
normalization in Section4. All leading lateral terms are printed.
The frozen evaluated theorem is unchanged and does not cite this
developing result. No new fact_id is asserted.

Even if REFLECTION is verified, the general physical implication
forcing REFLECTED SIGN or another exclusion remains unpaid. The
61 inequalities are a checkable sufficient condition, not a proof
for arbitrary CB pairs. General CB and all other open branches
remain OPEN.

Two supplementary DEFAULT-tier exact checks used variable kappa,
nonzero x,y, and nonzero wall coefficients at every order2 through9.
The complete three-pass calculation gave C(2)=C(-10) exactly both
for P=1,kappa(0)=+1 and for P=5,kappa(0)=-1, with all lower rows and
Laurent guard bounds recorded in computation/INDEX.json. These are
coefficient audits only; Sections1--4 are the proposed general proof.

# Part III. Complete additional coefficient and failed simplification

# An actual additional n-dependent cubic-wall coefficient

Stage11 B03. PHAROS. AUTHOR_UNVERIFIED. This is a minimal logical
test of a candidate algebraic simplification, not a bounded obstacle
construction, source prescription, root search, or physical counterpair.

The proposed simplification under test is that the ENTIRE general-Q3
geometric functional always has the two-function form

    C_n=A+B/((n+1)(n+7)),                            (0.1)

with geometric constants A,B independent of n. This would make the
evaluated reference mechanism universal. The coefficient below shows
that (0.1) cannot be an identity on all the full geometric germs.
It does not show that any such germ is an actual equal-data pair.

## 1. Exact coefficient question and finite arithmetic

Use the normalized full finite recursion of Part I of this whole body, in the
coefficient-level specialization

    x=y=0, tau=t, delta=-1/6, P=1,
    f_1(t,r)=(-1/12-eta t)r^3+O(r^10),
    f_2(t,r)=(-1/12+eta t)r^3+O(r^10),              (1.1)

all other wall coefficients through nine being zero. The symbol eta
is a bookkeeping parameter; [eta] means its coefficient in the full
finite expression. All n are treated algebraically and the actual
allowed values remain n=2,8,14,... . Put lambda=k^2 and alpha=(n-2)/6.
Normalize by A=t^alpha. Its constant normalization factor is one here.

The exact tube operator has only Q0=(partial_t-t Jrot)^2+lambda.
All odd sections vanish because the original wall functions are odd
in r and the bulk operator preserves even normal degree. This is a
parity conclusion from the full recursion, not an angular truncation.
At even relative degree j only tags q=0,2,...,j occur, by induction
from Q0 and the harmonic additions. In particular no negative tag is
silently omitted; those tags are identically absent in this specialization.

For every occurring pair V_q=(c_q,s_q), put nabla=partial_t+alpha/t.
The complete Q0 action is

    Q0 V_q=(nabla^2 c_q+[lambda-(n+q)^2t^2]c_q
                              -(n+q)(2t nabla s_q+s_q),
             nabla^2 s_q+[lambda-(n+q)^2t^2]s_q
                              +(n+q)(2t nabla c_q+c_q)).        (1.2)

At target degree r, the particular pair at q is the negative of
Q0 V_(r-2,q) divided by (r-q)(2n+r+q). The harmonic cosine is minus
the SUM of that particular's first ray value and the complete first-wall
lower shift. The sine is the free even coordinate. For a lower degree j
the only possible wall multiplicity is h=(r-j)/2; its wall coefficient
is b_i^h, with b_1=-1/12-eta t and b_2=-1/12+eta t. The complete shift
on a tag q is

    D_(j,q,h)=sum_(v=0)^h(-1)^(h-v)
          binom(n+(j+q)/2,v)binom((j-q)/2,h-v),
    wall1: b_1^h D_(j,q,h)
                     [cos(h pi/2)c_q+sin(h pi/2)s_q],
    wall2: b_2^h D_(j,q,h)
              [cos((q+h)pi/2)c_q+sin((q+h)pi/2)s_q].             (1.3)

The second wall has already had its factor (-1)^(n/2) removed.
These finite polynomial formulas specify every entry in the calculation.
For checking the coefficient eta, use exactly

    [eta]b_1^h=-h(-1/12)^(h-1)t,
    [eta]b_2^h= h(-1/12)^(h-1)t.                    (1.4)

The normalized inverses at the two intermediate steps send t^r to
t^r/(r-1/3), respectively t^r/(r-2/3), for EVERY integer r. All
negative powers are retained. In (1.2), nabla t^r=(alpha+r)t^(r-1).
Thus the calculation is finite rational arithmetic in an indeterminate
n, without sampled interpolation or an unknown differential solution.

## 2. Both entire intermediate free states at the required coefficient

Let Z1,Z2 be the normalized free sines at degrees n+2,n+4. Their
full transport factors are -(n+3)/(n+2) and -(n+5)/(n+4), as in the
three complete passes. To coefficient order one in eta, the first
state is

    [1]Z1=0,
    [eta]Z1=
       -n(n-2)(5n+14)t^(-1)/[48(n+1)(n+2)]
       -3lambda n t/[2(n+1)(n+2)]
       -3n(n^2+4n+2)t^3/[8(n+1)(n+2)].              (2.1)

Here [1] means parameter coefficient eta^0. It follows either by
inserting(1.2)--(1.4) in the n+4 row or from the explicit first full
row with v=eta t, B=v/(36t^2)-v'/(6t)+v t^2,
R=v(lambda-t^2+3/(4t^2))/2, and
Sder=(t partial_t-1/3)(-v'/(2t)+v/(6t^2)). That row divided by n is
B+R/(n+1)+(Sder-R)/(n+3); inversion gives exactly(2.1).

For the second state, complete substitution of(2.1) yields

    [eta]Z2=0.                                      (2.2)

The independent part, which MUST NOT be dropped from the final row,
is the following whole five-term Laurent polynomial. Set
T=(n+1)(n+2)(n+3)(n+4). Then

    [1]Z2=
       -n(n-20)(n-14)(n-8)(n-2)t^(-4)/(41472 T)
       -lambda n(n-8)(n-2)t^(-2)/(576 T)
       -n[54lambda^2-35n^4-464n^3-1558n^2+596n+3912]/(1728 T)
       +lambda n(2n^2+5n+6)t^2/(16 T)
       +n^3(3n^2+20n+24)t^4/(32 T).                 (2.3)

Equations(2.2)--(2.3) can be verified without any residue argument:
construct the degree n+2 and n+4 particulars by(1.2), their cosines
by(1.3), and compare the n+6 compatibility coefficient. It is
-(n+4)/(n+5)(t partial_t-2/3) times the printed Z2, separately at
eta^0 and eta^1. Since every displayed monomial has a nonzero
eigenvalue, there is no missing inverse constant. This describes
the entire lower state to the parameter order under examination.
At n=2 the factors n-2 make any prohibited leading negative powers
in(2.1)--(2.3) vanish. The formal algebra never declares them smooth.

## 3. Complete final residue coefficient table

The fixed residue is R(g)=[t^1]g. Thus [eta]C_n is the coefficient
of eta t^1 in the COMPLETE last load E3, divided by n. Let W_j denote
the final lower wall1-minus-wall2 contribution from relative degree j,
already divided by n and after that coefficient extraction. Let B_q
denote the corresponding bulk contribution from tag q in -Q0 V6,
with the final angular factor 1/[(8-q)(n+(8+q)/2)]. There are exactly
the following six contributions; the other angular projections vanish
by the full sine-cosine integration, not a mode cutoff:

    W_0=0,
    W_2=-lambda(7n-24)/3456,
    W_4=lambda(7n^2+5n+16)/[1152(n+1)],

    W_6=lambda[360lambda^2 n+1656lambda^2
          -231n^5-3041n^4-15240n^3-40902n^2-79124n-95040]
                    /[27648(n+1)(n+3)(n+4)(n+5)],

    B_2=-lambda[360lambda^2 n+1656lambda^2
          -119n^5-1913n^4-13616n^3-46454n^2-76244n-56192]
                    /[27648(n+1)(n+3)(n+4)(n+5)],

    B_6=-lambda[59n^4+1029n^3+6378n^2+15296n+6648]
                    /[3456(n+1)(n+3)(n+4)(n+7)].                (3.1)

For a direct way to reproduce this table, use h=4,3,2,1 in(1.3)
on V0,V2,V4,V6 respectively, insert(1.4), and apply nabla t^r from
Section1 to their particulars. For the bulk entries retain precisely
q=2,6 after applying(1.2); q=0,4 have zero final projection. The free
coordinate at degree n+6 is zero only in the named load column; its
full undivided transport is the final unknown whose residue is being
tested. All forced cosines and both inverse states remain present.

The lambda^3 terms cancel BETWEEN W6 and B2. Their combined entry is

    W6+B2=-lambda[14n^5+141n^4+203n^3-694n^2+360n+4856]
                   /[3456(n+1)(n+3)(n+4)(n+5)].                 (3.2)

Multiply W2+W4+(W6+B2)+B6 by
3456(n+1)(n+3)(n+4)(n+5)(n+7)/lambda. The four numerator terms are

    -(7n-24)(n+1)(n+3)(n+4)(n+5)(n+7),
     3(7n^2+5n+16)(n+3)(n+4)(n+5)(n+7),
    -(14n^5+141n^4+203n^3-694n^2+360n+4856)(n+7),
    -(59n^4+1029n^3+6378n^2+15296n+6648)(n+5).

Their coefficients at degrees6,5,4 vanish. Their degree3,2,1,0
coefficients are respectively -1244,-14928,-49056,-36992. Hence their
sum is -4(n+4)(311n^2+2488n+2312). This verifies for ALL n the identity

    [eta]C_n=-k^2(311n^2+2488n+2312)
               /[864(n+1)(n+3)(n+5)(n+7)]
       =-(311k^2/864)/((n+1)(n+7))
          +(2353k^2/864)/((n+1)(n+3)(n+5)(n+7)).                 (3.3)

All denominators are nonzero at every positive allowed origin,
including n=2. This is an evaluated coefficient of the entire geometric
functional; the six displayed source contributions pay for the
cancellations instead of inferring the result from numerical samples.

## 4. What this refutes, and what it leaves open

If(0.1) were an identity for every germ(1.1), its eta coefficient would
also be A1+B1/((n+1)(n+7)). Formula(3.3) tends to zero as n tends to
infinity along the allowed progression, forcing A1=0. Multiplication
by (n+1)(n+7) leaves a nonconstant function

    -311k^2/864+2353k^2/[864(n+3)(n+5)],

so no constant B1 works. Therefore the two-function simplification is
refuted as a general algebraic identity. The concrete obstruction is
the nonzero coefficient 2353k^2/864 of the additional denominator.

Its own two-origin difference can also be evaluated. Put z=n+4,w=m+4
and D4(n)=(n+1)(n+3)(n+5)(n+7). Then

    {1/D4(n)-1/D4(m)}/(n-m)
       =-(n+m+8)[z^2+w^2-10]/[D4(n)D4(m)].          (4.1)

This follows by subtracting z^4-10z^2+9 and w^4-10w^2+9. Thus the
coefficient has an explicit additional full-source divided-difference
component; it cannot be absorbed into a common wall constant.

The method is consequently changed to the complete rational word
basis and coefficient tests SIGN/STEP in Part I of this whole body, which retain
this and every other coefficient. No universal sign of all those
coefficients has been proved. A probe with eta t^5 instead of eta t
gave, as supplementary symbolic evidence,

    [eta]C_n=5k^2(n^2+8n+34)/(72 D4(n)).

Both probes have substantial cancellations and decay as n^-2. They
DO NOT prove the anticipated growing-power obstruction, and they
DO NOT prove that general curvature and variable-kappa coefficients
have the same favorable decay. A blanket uniform small-perturbation
claim remains unsupported. The full sign/remainder tests explicitly
include high coefficients with zero reference margin.

## 5. Computation and status

Default-tier pharos compute collected the exact symbolic coefficient
and its source table using n as an indeterminate. Scripts and outputs
are copied exactly under round03/computation/ and indexed there.
Parameter truncation used the quotient by eta^2 only to extract [eta];
it did not truncate angular modes or Laurent terms. The lower
compatibilities were checked to vanish after BOTH complete inverses.
The written finite recurrences and coefficient table above supply the
checkable algebra; the machine output is supporting evidence only.

The whole result remains AUTHOR_UNVERIFIED. It does not enter the fact
graph, does not assert a realizable scattering pair, and does not
change the fixed physical problem or the UNIQUENESS_ONLY direction.

# Part IV. Complete internal reference evaluation and finite-jet proof

The following complete source is reproduced inside this whole argument.
Its own Part I/Part II numbering is local to this appendix. It supplies
the reference evaluation and exact finite-jet comparison; no unverified
external lemma is used for the inclusion claimed in Parts I and II.
The separately frozen source remains unchanged and has a separate audit.

# Whole proof: evaluated delayed denominator-three residue and uniform finite-jet exclusion

Stage11 author stage11b, controlled round03. PHAROS.
AUTHOR_UNVERIFIED. ONE integrated candidate for STATEMENT.md.
No native submission, no new fact_id, no authority to submit yet.

The accepted carrying inputs are e134fee5ad2d6fa8 (common exposed
one-sided jets and undivided leading transport), 2c98210dc59fde04
(finite full boundary order and two actual real phases), and
352e15c5acb74e86 (the finite-order-zero arithmetic and actual distinct
local origins). The exact tube calculation in 5c672a0e2a039ba2 is
reproduced below at its local finite-algebra scope; its nowhere-zero
periodic theorem is not applied across a zero.

This manuscript includes all internally needed delayed-Q3 algebra.
Part I gives the complete Q0--Q6, wall coefficients through nine,
three finite passes, both unique inverses, Laurent residue, and
actual two-origin consumer. Its later mixed-wall and total-derivative
calculations are included for audit, not used as external facts.
Part II evaluates the entire functional and proves the uniform
finite-jet extension N=P+13. Section numbers are local to each Part.
Every reference to Part I below points INSIDE THIS PROOF. No round02
unverified result or exposed main advice is a premise. The original
round02 source files are preserved byte-for-byte.

Part II Section1 first states the exact reference-germ calculation;
Part II Sections8--9 prove the stronger finite-jet theorem stated in
STATEMENT.md. The exact reference calculation is an internal comparison
and never replaces the actual finite-jet geometry or actual field.
All formulas are identities of finite smooth one-sided jets. Coefficient
notation for infinitely many normal degrees always means the finitely
many degrees currently used; no convergence is asserted.

# Part I. Complete raw source and both local inverses

## 1. Actual geometry, simple-zero units, and both intermediate inverses

Fix the original k>0, d in S^2 and unit incident plane exp(ik d dot x).
Let D_1,D_2 be the original nonempty bounded smooth CB obstacles with
connected own exteriors, actual sound-soft fields U_i=p+s_i and full
FF4 far fields F_i. Let E be their unbounded common exterior component.
Suppose an exposed smooth closed curve gamma lies on both complete
walls and the normals nu_1,nu_2 are orthogonal along it. Orient arclength
s by T=nu_1 cross nu_2, put e_1=nu_2,e_2=nu_1, and define

    T'=x e_1+y e_2, e_1'=-x T+tau e_2, e_2'=-y T-tau e_1.

In Phi(s,X,Y)=gamma(s)+X e_1+Y e_2 the actual walls are

    (X,Y)=(r,f_1(s,r)), (-f_2(s,r),r),
    f_i(s,r)=sum_(a>=2) f_(i,a)(s) r^a,

where the notation means finite Taylor expansions whenever used, with
factorials included. Write a=f_(1,2),e=f_(2,2),b=f_(1,3),f=f_(2,3),
delta=b+f. All wall coefficients through9 will enter; none is dropped.

Select a simple twist zero at s0 and put t=s-s0. Suppose

    tau=t kappa(t), kappa(0)!=0,
    delta(0)/kappa(0)=-P/6,

where P is a positive odd integer not divisible by3. This is the
reduced denominator Q=3 allowed by the accepted simple-zero arithmetic.
Set, by removable division,

    mu=delta/tau+P/(6t), M(t)=integral_0^t mu,
    alpha_j=[P(j+1)/3-1]/2,
    m_j(t)=|kappa(t)|^(1/2) exp((j+1)M(t)).            (1.1)

Here j is an even positive integer and m_j is a smooth nonzero unit,
whether or not alpha_j is an integer. The undivided transport is

    T_j z=tau z'+[tau'/2+(j+1)delta]z,
    K_j=j(j+2)/(j+1).

Direct differentiation, without a fractional power across zero, gives

    T_j z=f0  <=>  t(m_j z)'-alpha_j(m_j z)=m_j f0/kappa.           (1.2)

For a real number beta which is NOT a nonnegative integer, define
S_beta on a smooth germ g by the following explicit formula. Choose
an integer N>=0 with N>beta and write
g=sum_(r=0)^N g_r t^r+t^(N+1)H(t). Then

    S_beta g=sum_(r=0)^N g_r t^r/(r-beta)
                +t^(N+1)integral_0^1 u^(N-beta)H(ut)du.            (1.3)

All denominators are nonzero. Every t derivative of the integral
converges. Integration of the u derivative of
u^(N+1-beta)H(ut) proves (t d/dt-beta)S_beta g=g.
A homogeneous solution on each side is a constant times |t|^beta.
Unless beta is a nonnegative integer it cannot have a nonzero smooth
extension at zero. Thus (1.3) is the UNIQUE smooth solution and is
independent of N. When beta<0 is an integer the same uniqueness holds.
For the two uses below beta is nonintegral and positive.

For nonintegral alpha_j define the complete smooth inverse

    I_j^sm f0=m_j^(-1) S_(alpha_j)(m_j f0/kappa).      (1.4)

It solves the full T_j equation. No right-side term is omitted and
there are no free smooth constants in this inverse.

If the actual far fields agree, accepted jet entrance and finite order
give a nonzero leading section A H_n, with H_n=Im(X+iY)^n, for every
nonzero real phase. The undivided leading equation gives

    n=6r+2, r>=0, alpha_n=Pr+(P-1)/2 in Z_{>=0},
    A=c t^alpha_n/m_n, c a nonzero real constant.       (1.5)

The smooth homogeneous kernel across the zero is one-dimensional:
the two side constants must match their alpha_n-th derivatives.
This also proves that the generator is nonzero on both punctured
halves. We normalize c=1 in the calculation below, restoring it by
linearity for an actual phase. This does not change the physical
incident coefficient. At n+2,n+4 the exponents are alpha_n+P/3 and
alpha_n+2P/3, both nonintegers, so (1.4) applies uniquely. At n+6
the exponent beta_n=alpha_n+P is a nonnegative integer.

## 2. Full smooth polynomial recursion through degree n+8

Put rho=xX+yY, h_tube=1-rho, Kc=x^2+y^2,
Jrot=-Y partial_X+X partial_Y, D=partial_s-tau Jrot,
xi1=x'-tau y, xi2=y'+tau x,
eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
beta=D rho=xi1 X+xi2 Y and Dbeta=eta1 X+eta2 Y.
The real unit W=h_tube^(1/2)U preserves both actual wall zeros.
The metric calculation in accepted5c, with no division by tau, gives
the exact gauged operator

    Delta_perp+D(h_tube^(-2)D)+k^2+Kc/(4h_tube^2)
                        +Dbeta/(2h_tube^3)+5beta^2/(4h_tube^4).

Its normal-degree-a term outside Delta_perp is

    Q_a=(a+1)rho^a D^2+a(a+1)rho^(a-1)beta D
        +(a+1)Kc rho^a/4+a(a+1)rho^(a-1)Dbeta/4
        +5a(a-1)(a+1)rho^(a-2)beta^2/24+k^2 1_(a=0).              (2.1)

Zero-prefactor terms are removed before negative powers are read.
This follows by expanding the three smooth powers of 1-rho. In
particular the full two new degrees, in addition to Q0--Q4 from (2.1),
are

    Q5=6rho^5 D^2+30rho^4 beta D+(3/2)Kc rho^5
            +(15/2)rho^4 Dbeta+25rho^3 beta^2,
    Q6=7rho^6 D^2+42rho^5 beta D+(7/4)Kc rho^6
            +(21/2)rho^5 Dbeta+(175/4)rho^4 beta^2.                 (2.2)

No higher operator degree can enter the final degree n+6 PDE source.
Write H_j=Im(X+iY)^j and C_j=Re(X+iY)^j for all j>=0; H_0=0.

Use UNNORMALIZED real arrays V_j for the homogeneous section W_(n+j).
On the unit transverse circle its value is

    sum_q [c_(j,q)cos((n+q)theta)+s_(j,q)sin((n+q)theta)].

For j=0 use q=0 with pair (0,A); for j=1 only q=1; for j>=2 allow
q=2-j,4-j,...,j. The homogeneous extension has degree n+j. A missing
pair is zero. Equal signed modes are added as polynomials, and a zero
sine mode is zero. This is the complete polynomial at that degree,
not a truncation in physical angular modes.

Because the arrays are unnormalized, D acts on a pair by

    T_q(c,s)=(c'-tau(n+q)s, s'+tau(n+q)c).             (2.3)

There is NO A'/A in (2.3), and every array stays smooth at the zero.
Multiplication by uX+vY acts by

    q+1: ((u c-v s)/2, (v c+u s)/2),
    q-1: ((u c+v s)/2, (-v c+u s)/2).                (2.4)

Let Qhat_a be (2.1) with rho,beta,Dbeta replaced by these multiplication
maps for (x,y),(xi1,xi2),(eta1,eta2), respectively, and D by (2.3).
The printed operator order is retained; derivatives act on all lower
forced functions and every coefficient to their right.

For integers j<k and 1<=h<=k-j define the following FINITE wall sums:

    D_(j,q,h)(n)=sum_(v=0)^h (-1)^(h-v)
          binom(n+(j+q)/2,v) binom((j-q)/2,h-v),
    A_(i,m,h)=sum_(a1+...+ah=m; a_l>=1) product_l f_(i,a_l+1),
    U_(1,k)=sum_(j=0)^(k-1)sum_q sum_(h=1)^(k-j)
       A_(1,k-j,h)D_(j,q,h)
       [cos(h pi/2)c_(j,q)+sin(h pi/2)s_(j,q)],
    U_(2,k)=sum_(j=0)^(k-1)sum_q sum_(h=1)^(k-j)
       A_(2,k-j,h)D_(j,q,h)
       [cos((q+h)pi/2)c_(j,q)+sin((q+h)pi/2)s_(j,q)].              (2.5)

Binomial coefficients mean the finite falling-factorial formula; an
empty composition sum is zero. The two actual wall shifts are U_(1,k)
and sigma_n U_(2,k), sigma_n=(-1)^(n/2). For all k<=8 this includes
all actual wall coefficients needed through9.

Given the lower sections and specified even free sine coordinates,
construct each next section by

    G_j=-sum_(a=0)^(j-2) Qhat_a V_(j-2-a),
    (p^c_(j,q),p^s_(j,q))=(G^c_(j,q),G^s_(j,q))
                              /[(j-q)(2n+j+q)], q=2-j,...,j-2,
    (c_(j,q),s_(j,q))=(p^c_(j,q),p^s_(j,q)), q<j,
    c_(j,j)=-U_(1,j)-sum_(q<j)p^c_(j,q),
    s_(j,j)=-sin(j pi/2)
         [U_(2,j)+sum_(q<j)sin(q pi/2)p^s_(j,q)], j odd.          (2.6)

For j=1 its source and particular lists are empty. At even j its
sine coefficient is the stated free coordinate; the compatibility
is imposed by the corresponding later transport below.

To verify every denominator and wall sign, set zeta=X+iY. A mode of
degree n+j and frequency n+q is the real or imaginary part of
zeta^Aexp conjugate(zeta)^Bexp, with
Aexp=n+(j+q)/2, Bexp=(j-q)/2. On a particular mode these exponents
are positive and 4Aexp Bexp=(j-q)(2n+j+q). Delta_perp=4 partial_zeta
partial_conjugate(zeta), so (2.6) is its harmonic-free right inverse.
On wall1 the complex factor is (1+iu)^Aexp(1-iu)^Bexp;
on wall2 it has the extra factor sigma_n i^q, where u=f_i/r.
Expansion in u gives (2.5). The ray values at0 and pi/2 give (2.6).
At n=2 negative-frequency tags and the zero sine can occur; the
exponents remain nonnegative and the particular denominators remain
strictly positive. Combining duplicate real polynomials commutes
with this inverse, so nothing is dropped at the low origin.

## 3. Three complete passes with the unique smooth forced states

Pass1: construct V0,...,V3 using s_(2,2)=0, and form

    G4=-Qhat0 V2-Qhat1 V1-Qhat2 V0,
    E1=U_(1,4)-U_(2,4)
                   +G_(4,-2)^c/[6(n+1)]+G_(4,2)^c/[2(n+3)].      (3.1)

This is the entire source with the degree n+2 free sine omitted, not
a replacement for the actual section. Define its UNIQUE smooth value

    z1=-(n+3)/(n+2) I_(n+2)^sm(E1).                  (3.2)

The actual degree n+2 free coefficient is c times z1 for the general
leading scalar in (1.5). Its entire odd response is propagated below.

Pass2: REBUILD V0,...,V5 using s_(2,2)=z1 and s_(4,4)=0. Set

    G6=-Qhat0 V4-Qhat1 V3-Qhat2 V2-Qhat3 V1-Qhat4 V0,
    E2=U_(1,6)+U_(2,6)
          +G_(6,-4)^c/[10(n+1)]+G_(6,0)^c/[6(n+3)]
                                      +G_(6,4)^c/[2(n+5)],
    z2=-(n+5)/(n+4) I_(n+4)^sm(E2).                  (3.3)

Thus z2 is also fixed as a smooth germ by the COMPLETE load. This
contains z1 and all of its derivatives, not a homogeneous substitute.

Pass3: REBUILD V0,...,V7 using

    s_(2,2)=z1, s_(4,4)=z2, s_(6,6)=0.

In particular V5 is recomputed after z2 and V6,V7 retain all their
forced descendants. The final complete source is

    G8=-Qhat0 V6-Qhat1 V5-Qhat2 V4-Qhat3 V3
                               -Qhat4 V2-Qhat5 V1-Qhat6 V0,
    E3=U_(1,8)-U_(2,8)
          +G_(8,-6)^c/[14(n+1)]+G_(8,-2)^c/[10(n+3)]
          +G_(8,2)^c/[6(n+5)]+G_(8,6)^c/[2(n+7)].                 (3.4)

Every function on the right is specified by (1.1)--(3.4), including
the two full smooth inverses. No unspecified remainder or unknown
old constant is left in this definition.

For the residual normalization, for even r and a homogeneous degree-r
polynomial P_r one has

    integral_0^(pi/2)sin(r theta)Delta_perp P_r
                  =r[P_r(1,0)-(-1)^(r/2)P_r(0,1)].                (3.5)

For |m|<=r-2 of the same parity, the cosine projection is
2r/(r^2-m^2) if r-m is2 modulo4, otherwise zero; sine projections
are zero. This follows by product-to-sum integration, also at m=0
and at negative m. At r=n+8 this gives exactly the four terms of
(3.4), after division by r. Thus its raw residual is (n+8)E3.
Adding a free z3 H_(n+6) contributes its complete odd response
-(n+6)z3[a C_(n+7)+e H_(n+7)] and changes this raw residual by
K_(n+6)T_(n+6)z3. The cosine source and the two cubic wall shifts
give respectively K_j(tau z'+tau'z/2) and K_j(j+1)delta z;
the quadratic products cancel. Hence the full resonant equation is

    T_(n+6)z3=-(n+7)/(n+6)E3.                       (3.6)

The identical calculation at r=n+4 and n+6 proves (3.2),(3.3).
An arbitrary further free H_(n+8) section remains after this row;
it cannot change (3.6). Both original wall residuals are retained.

## 4. The delayed resonant functional, with no missing source

Let beta_n=alpha_n+P. Define the explicit real scalar

    Ob_n=(1/n)[t^beta_n](m_(n+6) E3/kappa),
                           n=6r+2, r>=0.             (4.1)

Coefficient extraction means a finite derivative of the smooth
function in parentheses. All lower quantities in it are fixed
by the three passes. If an actual phase starts at n, (1.2) and
(3.6) show that Ob_n=0: in tX'-beta_n X=g, the coefficient of
t^beta_n on the left is identically zero. Conversely this scalar
condition is sufficient for a smooth germ z3 in this ONE row:
expanding g through beta_n and integrating the smooth Taylor
remainder gives one particular solution and one real homogeneous
constant. This row-level statement neither constructs a full
physical field nor removes subsequent constraints.

There is an equivalent form useful for extracting actual coefficients.
Put A=t^alpha_n/m_n and define the finite Laurent-smooth function
E3/A on the punctured arc. It has a finite integer pole because E3
is smooth and A is an integer power times a smooth unit. Set

    W3=t^-P exp(6M),
    R3(g)=Res_0[(W3/tau)g].                          (4.2)

Then coefficient shifting, not a fractional-power convention, gives

    Ob_n=R3(E3/(n A)).                                (4.3)

The normalized operator for a free shift n+2l is

    L_l Z=tau Z'+2l delta Z,
    T_(n+2l)(A Z)=A L_l Z.                           (4.4)

For l=1,2 its homogeneous exponent is lP/3, independent of n and
nonintegral. Its inverse on finite Laurent-smooth germs is

    I_l(g)=exp(-2lM) S_(lP/3)(exp(2lM)g/kappa).       (4.5)

Here S_beta extends (1.3) to a germ t^-q G by
S_beta(t^-q G)=t^-q S_(beta+q)G. For noninteger beta every beta+q
is noninteger. Differentiation proves the formula, and uniqueness
of a finite Laurent-smooth homogeneous germ proves independence
of increasing q. In particular I_l sends smooth g to smooth germs.
This is an exact local inverse, never a periodic inverse divided
through tau=0.

The functions z1/A and z2/A in the passes are precisely the solutions
obtained by (4.5) with their complete normalized loads. Uniqueness
proves the equivalence; no independently chosen inverse constants
can enter. For l=3 the homogeneous generator is t^P exp(-6M),
so for every finite Laurent-smooth Z,

    R3(L_3 Z)=Res_0[(W3 Z)']=0.                      (4.6)

This identity will decide whether a propagated coefficient really
survives resonance, rather than merely appears in a raw row.

## 5. Evaluated wall terms beyond the highest ninth coefficient

Let D5=f_(1,5)-f_(2,5), S7=f_(1,7)+f_(2,7), and
D9=f_(1,9)-f_(2,9). They are the actual signed differences or sums.
The highest-wall contribution to E3/(nA) is D9, since only the first
shift of A H_n can contain a ninth coefficient and the final wall
sign is a difference. The COMPLETE eighth-wall contribution is

    6[e f_(1,8)+a f_(2,8)].                           (5.1)

For the latter identity the eighth coefficients first enter degree
n+7 as nA[-f_(1,8)C_(n+7)+f_(2,8)H_(n+7)]. Their final quadratic
shifts give n(n+7)A[e f_(1,8)+a f_(2,8)]. The first shifts of the
degree n+1 section give -n(n+1)A times the same bracket. The second
normal derivative of H_n on either ray is zero, so no other eighth
term occurs. Neither intermediate forcing contains an eighth wall
coefficient, nor does the final bulk source. Their difference proves
(5.1), and its contribution to Ob_n is 6R3(e f_(1,8)+a f_(2,8)).

A more informative surviving term uses BOTH intermediate inverses.
For a coefficient extraction only, replace D5 by u D5 and S7 by v S7
in the finite expression, holding their complementary wall sum and
difference, respectively, and all other geometric data fixed. Here
u,v are bookkeeping real parameters, not physical deformations.
Write [uv] for the coefficient in this expression. Define

    a_j=j(j+3)/(j+2), b_j=j(j+5)/(j+4),
    U=I_1(D5), V=I_2(S7).                            (5.2)

The part of z1/A linear in u is -a_n U, and the part of z2/A
linear in v is -b_n V. The first claim follows because the full
degree n+4 raw source has D5 coefficient n(n+4)A. The second follows
because the full degree n+6 raw source has S7 coefficient n(n+6)A.
Their exact transport denominators give a_n,b_n, with no omitted factor.

Let g3=-(n+7)E3/[(n+6)A] be the entire normalized right side of (3.6).
Its mixed coefficient is exactly

    [uv]g3=a_(n+4)b_n D5 V+b_(n+2)a_n S7 U.          (5.3)

Here is the degree accounting that makes (5.3) complete. The fifth
wall difference can multiply the S7-induced leading free section
at degree n+4, reaching n+8; this is the first term. The seventh
wall sum can multiply the D5-induced leading free section at degree
n+2, reaching n+8; this is the second term. A direct mixed shift
from the original H_n costs (5-1)+(7-1)=10 relative degrees and
cannot enter n+8. Direct nonleading fifth-wall columns start at n+4
and direct seventh-wall columns at n+6; combining them with the
other wall coefficient also exceeds n+8. The frame/PDE coefficients
contain neither D5 nor S7. There are no other mixed paths. In each
of the two remaining paths the higher-wall coefficient occurs only
in a first wall shift of the displayed leading sine, so (5.3) is
valid even though the old amplitude is forced, not homogeneous.

The product rule with (4.4) yields

    L_3(UV)=D5 V+S7 U.

Thus (4.6) gives R3(S7 U)=-R3(D5 V). The two coefficients in (5.3)
are NOT equal:

    a_(n+4)b_n=n(n+5)(n+7)/(n+6),
    b_(n+2)a_n=n(n+3)(n+7)/(n+6).

Their difference is 2n(n+7)/(n+6). After the normalization (4.3),
the complete surviving mixed contribution is therefore

    [uv]Ob_n=-2 R3(D5 I_2(S7)).                       (5.4)

This is not the highest-wall term and not an unspecified remainder:
it is an evaluated coefficient AFTER both forced-state propagation
and the resonant quotient. It includes the exact two local inverses.

For an explicit nonzero evaluation, take the coefficient-level germs
tau=kappa0 t, delta=-P kappa0/6, kappa0!=0, so M=0, and
D5=c0 constant, S7=s_P t^P. Then

    I_1(D5)=-3c0/(P kappa0),
    I_2(S7)=3s_P t^P/(P kappa0),
    [uv]Ob_n=-6c0 s_P/(P kappa0^2).                  (5.5)

The coefficient of c0 s_P is nonzero for every allowed P and n.
This is only evaluation of a local coefficient of the exact full
functional; it asserts no bounded scattering realization and does
not replace the original general geometry by this test germ.

## 6. A failed apparent obstruction: the full cubic fifth-wall cascade

The highest cubic coefficient in the fifth-wall difference alone
does NOT survive the final resonance. This calculation is saved
because merely counting the three forced transitions would suggest
a false new obstruction.

Scale only D5 by u. With U=I_1(D5), the degree n+2 normalized free
coefficient has first part -a_n U. The quadratic part of the degree
n+4 normalized free coefficient is

    [u^2](z2/A)=a_(n+2)a_n U^2/2.                   (6.1)

Indeed its forcing is a_(n+2)a_n D5 U and
L_2(U^2)=2D5 U. Noninteger homogeneous exponent for L_2 fixes this
solution uniquely. At the last row the cubic part is

    [u^3]g3=-a_(n+4)a_(n+2)a_n D5 U^2/2
            =-a_(n+4)a_(n+2)a_n L_3(U^3)/6.          (6.2)

The degree count excludes other cubic paths: three direct fifth
shifts cost12 degrees, and a double such shift on the first shifted
section already exceeds the final degree. Direct fifth-wall cosine
columns may contribute lower powers of u but not this cubic one.
Equation(4.6) therefore proves

    [u^3]Ob_n=0.                                     (6.3)

The cancellation is a consequence of the COMPLETE propagated functions,
not permission to set either intermediate state to zero. Unlike it,
the mixed fifth/seventh coefficient (5.4) survives because its two
transport coefficients differ.

## 7. Low origin and the actual two-phase effect

The construction includes n=2 without a limiting convention. For
P=1 its four homogeneous exponents are 0,1/3,2/3,1 at n,n+2,n+4,n+6.
The smooth inverses (1.4) fix the middle two entire germs, and the
last row tests the FIRST Taylor derivative of m_8 E3/kappa.
Here a_2=5/2,b_2=7/3,a_6=27/4,b_4=9/2. The difference of the two
mixed coefficients is 63/4-45/4=9/2, and the normalization yields
exactly -6c0 s_1/kappa0^2 in (5.5). All C_0/negative-mode tags are
already included by (2.5)--(2.6).

The physical consumer begins with V=span_R{Re U_1,Im U_1}, which has
real dimension2 by the original unit plane at infinity. Accepted
2c98 gives finite boundary order for each nonzero real projection.
At this simple zero every leading homogeneous germ in (1.5) is
one-dimensional. If two independent phases first start at the same
n, subtract the real ratio of their leading scalars; the remaining
nonzero phase has a strictly later finite origin. Thus a hypothetical
equal-data pair supplies distinct n,m in {2,8,14,...}, and NECESSARILY

    Ob_n=0, Ob_m=0.                                   (7.1)

These are genuinely new full delayed source equations, not tests
on arbitrary independent amplitudes: z1,z2 were uniquely determined
by their complete lower loads, and a final homogeneous constant does
not enter Ob_n. If the computed functional has at most one zero in
this admissible set, (7.1) excludes the original pair.

The evaluated terms explain both progress and the precise limitation.
The ninth-wall term, the eighth-wall term (5.1), and the surviving
mixed term (5.4) are all independent of n AFTER normalization.
They shift every equation in (7.1) by the same geometric quantity.
They can contribute a nonzero obstruction for a particular origin,
but they CANCEL on subtracting Ob_n-Ob_m. A nonzero value of (5.5)
alone does not exclude a pair because the other complete terms can
cancel it. The cubic cascade gives no contribution at all.

The first unpaid arrow is therefore a controlled evaluation or sign/
monotonicity relation for the remaining n-dependent part of the fully
defined (4.1), sufficient to show that two admissible origins cannot
both satisfy it, or a different actual-field constraint. No such
property is assumed or proved here. The formulas do supply the exact
full finite source, two unique intermediate germs, one explicitly
nonzero lower-wall mixed coefficient, its normalization and its
actual two-origin limitation. General Q=3 and general CB remain open.

# Part II. All-origin evaluation and exact finite-jet extension

## 1. Precise original-pair proposition

Fix k>0 and d in S^2, and keep the coefficient-one plane exp(ik d dot x).
Let D_1,D_2 be nonempty bounded open obstacles in R^3 with path-connected
material, connected complete compact smooth one-sided embedded boundaries
Gamma_i and connected own exteriors G_i. Let U_i=p+s_i be the actual
sound-soft Helmholtz fields in their whole G_i, with outgoing s_i and
complete FF4 far fields F_i. Let E be the unbounded component of G_1
intersect G_2. Suppose an exposed smooth embedded closed curve gamma
lies in Gamma_1 intersect Gamma_2 intersect boundary(E) and the
material-outward normals nu_1,nu_2 are orthogonal along it.

Use arclength s with T=gamma'=nu_1 cross nu_2, the swapped normal frame
e_1=nu_2,e_2=nu_1, and coefficients

    T'=x e_1+y e_2, e_1'=-x T+tau e_2, e_2'=-y T-tau e_1.

In the actual tube gamma(s)+X e_1+Y e_2 write the two original walls
as (X,Y)=(r,f_1(s,r)) and (-f_2(s,r),r). Assume that on SOME open arc
about s0, with signed arclength t=s-s0, the following additional
geometric identities hold for constants kappa0!=0, xi, D5, S and
a positive odd integer P not divisible by3:

    x=y=0, tau=kappa0 t,
    f_1(s,r)=(-P kappa0/12-xi)r^3+(D5/2)r^5
                                      +(S/2)t^P r^7+O(r^10),
    f_2(s,r)=(-P kappa0/12+xi)r^3-(D5/2)r^5
                                      +(S/2)t^P r^7+O(r^10).      (1.1)

Remainders mean smooth actual wall expansions with fixed tangential
derivatives on compact subarcs. In particular the coefficients of
r^2,r^4,r^6,r^8,r^9 are zero on this arc, and all coefficients of
r^10 and higher are arbitrary and remain present. No condition is
imposed on the rest of the curve or the complete walls. The curve
is straight on this arc; it is NOT assumed straight globally.
The signed cubic sum is delta=-P kappa0/6 and its imbalance is xi.

**Candidate proposition.** Under (1.1), if

    S!=0 and (xi,D5)!=(0,0),                           (1.2)

then F_1 and F_2 cannot be identical on S^2.

More precisely, normalize an actual nonzero real phase's leading
amplitude by a nonzero real scalar. Its only possible origins are
n=6r+2 with r>=0, with leading A=t^alpha/|kappa0|^(1/2), where
alpha=Pr+(P-1)/2. Its COMPLETE first delayed Q=3 resonant functional,
as computed from the degree n+8 row, is

    Ob_n=S/(P kappa0^2)
                [-6D5+18 k^2 xi/((n+1)(n+7))].       (1.3)

An actual phase requires Ob_n=0. If xi!=0, (1.3) has at most one
positive admissible n; if xi=0 and D5!=0, it has none. The actual
two independent real phases require two distinct such origins,
which proves the proposition.

The assumptions (1.1)--(1.2) are an explicit restricted local class.
This result claims neither nonemptiness of a global equal-data class,
nor that general Q=3 geometry satisfies these identities. Its purpose
is to evaluate a genuine delayed n-dependent coefficient and its
original-pair consumer with the complete intervening forcing intact.

## 2. Accepted entrance and exact un-divided operator

Facts e134fee5ad2d6fa8 and 2c98210dc59fde04(1),(4) supply equality
only on E, the common full one-sided jets on the exposed curve,
and a nonzero finite full jet for every nonzero constant real phase
of the original plane-wave field. Exposure identifies the local
common-fluid quadrant; no hidden fluid is identified and no PDE
is extended into material. The real space span{Re U_1,Im U_1} has
dimension2 because a nontrivial real incident sine cannot be canceled
by the O(R^-1) scattered field on the ray R d.

With x=y=0, the tube gauge is one and the EXACT operator is

    Delta_perp+L0, L0=(partial_t-tau Jrot)^2+k^2,
    Jrot=-Y partial_X+X partial_Y.                   (2.1)

All Q_a for a>=1 are zero by the exact metric calculation, not an
angular truncation. Write H_j=Im(X+iY)^j, C_j=Re(X+iY)^j and
r2=X^2+Y^2. The polynomial identities are

    Jrot H_j=j C_j, Jrot C_j=-j H_j,
    Delta_perp(r2 H_j)=4(j+1)H_j,
    Delta_perp(r2 C_j)=4(j+1)C_j.

The leading common normal section is A H_n with n even and n>=2.
Put

    T_j z=tau z'+[tau'/2+(j+1)delta]z,
    K_j=j(j+2)/(j+1).

The complete first compatibility gives T_n A=0. Here
T_j=kappa0(t partial_t-alpha_j), alpha_j=[P(j+1)/3-1]/2.
A nonzero two-sided smooth homogeneous germ requires alpha_j to be
a nonnegative integer, with matching constants on the two sides.
For even j this is equivalent to j=6r+2, r>=0. Thus the normalized
leading A and alpha in Section1 are exact, including n=2.

At n+2,n+4 the exponents differ from alpha by P/3,2P/3, respectively,
and are nonintegral. Every smooth inhomogeneous right side has the
unique smooth inverse given in Part I, formula (1.3)--(1.4); that formula
is proved there by direct integration. Equivalently, on any monomial
A t^q with integer q,

    T_(n+2l)(A t^q)=kappa0(q-lP/3)A t^q.             (2.2)

All monomial denominators used for l=1,2 are nonzero. Smoothness
precludes extra side constants. Actual low-order polynomial forcing
has zero coefficients at any formally negative monomial when alpha
is0 or1; no negative power is declared smooth.

## 3. Full first forced state, retaining cubic imbalance and k^2

For any even j and smooth amplitude Z define

    P_j[Z]=-[Z''+(k^2-j^2 tau^2)Z]/[4(j+1)],
    Q_j[Z]=j(2tau Z'+tau'Z)/[4(j+1)],
    N_j=(j+1)(j+3).

At origin n, the complete degree n+2 section is

    W_(n+2)=r2(P_n[A]H_n+Q_n[A]C_n)
                                     +n xi A C_(n+2)+Z1 H_(n+2). (3.1)

The odd sections are zero: (2.1) preserves even normal degree and the
wall functions in (1.1) are odd in r through all degrees in use.
The degree n+4 wall/PDE residual, with Z1 omitted, divided by n+4,
is exactly

    E1=nD5 A+n xi/N_n
                 [A''+k^2 A+(N_n-1)tau^2 A].         (3.2)

Here is the complete check. The lower wall difference is
nD5 A-2n xi P_n[A]. In the PDE source -L0 W_(n+2), radial
H_n,C_n terms have zero projection against H_(n+4). The harmonic
n xi A C_(n+2) contributes
-n xi[A''+(k^2-(n+2)^2 tau^2)A]/[2(n+3)]. The sum equals (3.2),
using (n+2)^2(n+1)-n^2(n+3)=2(N_n-1). This includes every k^2 term.

Adding the entire Z1 contribution gives the full equation

    T_(n+2)Z1=-(n+3)/(n+2)E1.                       (3.3)

No odd response is missing in this class because a=e=0. Let
a_n=n(n+3)/(n+2), d_n=n/((n+1)(n+2)). By (2.2), the terms of Z1
having the SAME t power as A are exactly

    Z1_same=3/(P kappa0)[a_n D5+d_n xi k^2] A.        (3.4)

The other terms have powers A t^-2 and A t^2. Their full values are

    Z1_other=-(n+3)/(n+2) * n xi/(kappa0 N_n)
       [alpha(alpha-1)A t^-2/(-2-P/3)
                           +(N_n-1)kappa0^2 A t^2/(2-P/3)].       (3.5)

Equations (3.4)--(3.5) are the entire unique first forced germ.
When alpha=0 or1, the first summand in (3.5) is the zero function;
thus the low-origin inverse stays smooth. This is not a homogeneous
approximation and no old free constant has been chosen.

## 4. Isolating the complete seventh-wall response

The dependence of the full degree n+8 construction on S is linear.
Its first forcing occurs in the degree n+6 row, where the raw seventh-
wall coefficient is n(n+6)A S t^P. It therefore induces in the free
degree n+4 sine the UNIQUE smooth amplitude

    Y=-3b_n S/(P kappa0) A t^P,
    b_n=n(n+5)/(n+4),
    T_(n+4)Y=-b_n A S t^P.                           (4.1)

The rest of the degree n+4 forced state, independent of S, is
retained by the full recursion. It will be eliminated from the
resonant coefficient only by the parity argument in Section5,
not by being set to zero.

Put j=n+4. The ENTIRE S-dependent degree n+6 section is

    W_(n+6)^S=r2(P_j[Y]H_j+Q_j[Y]C_j)+j xi Y C_(j+2).             (4.2)

This formula needs the inhomogeneous part of (4.1). Indeed the first
wall value for the cosine coefficient B is

    B=-j b Y-(n/2)A S t^P-Q_j[Y],
    Q_j[Y]=j T_jY/[2(j+1)]-j delta Y/2
                    =-(n/2)A S t^P-j delta Y/2.

The direct seventh-wall term cancels the displayed forcing term,
leaving B=j(delta/2-b)Y=j xi Y. Dropping T_jY or replacing Y by a
homogeneous solution would destroy exactly this cancellation.
The second wall is compatible because (4.1) is its full row.

The final S-dependent residual, divided by n+8, is consequently

    E3^S=jD5 Y+j xi/N_j
               [Y''+k^2Y+(N_j-1)tau^2Y]+(n+2)S t^P Z1.          (4.3)

All sources in this identity can be accounted for directly. From
Y H_j and (4.2), the fifth-wall difference and cubic imbalance give
the same two terms as (3.2) at order j. The last term in (4.3) is the
first seventh-wall shift of the full Z1 H_(n+2) in (3.1). The radial
P_n[A]H_n part of (3.1) cancels between the two equal seventh-wall
coefficients; cosine first derivatives on the rays are zero. A
direct cubic/seventh mixed shift of A H_n has second normal derivative
zero on the rays. No other S-dependent lower section exists. In the
final PDE projection the radial frequencies j=n+4 have difference4
from n+8 and project to zero, whereas C_(j+2) has difference2 and
gives exactly the factor used in (3.2). These observations prove
(4.3) from the full original row.

A second S factor cannot enter: the first S-induced free section
starts at n+4, and a further seventh-wall shift would enter at n+10.
The tube/PDE coefficients contain no S. Thus (4.3) is the FULL
S-dependent expression, not just its linearization at zero.

## 5. Exact resonant coefficient and the retained S-independent state

The last unknown satisfies

    T_(n+6)Z3=-(n+7)/(n+6)E3,

and its exponent is alpha+P. A necessary condition for its smooth
germ is vanishing of the coefficient at that power. With the chosen
leading normalization define

    Ob_n=(|kappa0|^(1/2)/(n kappa0))[t^(alpha+P)]E3.                (5.1)

This is the same complete functional as Part I, formula (4.1).

First keep ALL terms independent of S. Their coefficient functions
have parity alpha in t. To check this, start from A=t^alpha divided
by a constant. The operator D=partial_t-kappa0 t Jrot reverses
t parity, so D^2 and k^2 preserve it. All S-independent wall jets
are constant in t; the finite polynomial inverse, ray values and
wall substitutions preserve parity. The unique nonresonant inverses
of kappa0(t partial_t-alpha_j) preserve each monomial exponent and
hence parity. Induction through all three complete passes proves
that the entire S-independent E3 has parity alpha. Since P is odd,
its coefficient at alpha+P is ZERO. This argument concerns the
fully retained forced states; it is not their deletion.

It remains to extract that coefficient from (4.3). The Y'' term has
power alpha+P-2 and the tau^2Y term power alpha+P+2. The two terms
(3.5), after multiplication by S t^P, have the same two offset powers.
None contributes to (5.1). The exact resonant part of (4.3) is

    jD5[-3b_n S/(P kappa0)]A t^P
      +j xi k^2/N_j[-3b_n S/(P kappa0)]A t^P
      +(n+2)S t^P *3[a_n D5+d_n xi k^2]A/(P kappa0).              (5.2)

For its D5 coefficient use

    (n+2)a_n-jb_n=n(n+3)-n(n+5)=-2n.

For its xi k^2 coefficient use

    (n+2)d_n-jb_n/N_j
       =n/(n+1)-n/(n+7)
       =6n/[(n+1)(n+7)].                            (5.3)

Multiplying by 3S/(P kappa0), then by the normalization in (5.1),
proves exactly (1.3) for every admissible n. No finite sampling or
unproved rational interpolation enters the argument. This also
evaluates the n-dependent coefficient
18 k^2 xi S/[P kappa0^2(n+1)(n+7)] of the general delayed source
on this coefficient class.

## 6. Two physical origins and the resulting exclusion

Choose two independent real phases of the original field. Each has
a least nonzero local normal section germ by accepted finite boundary
order. Its leading amplitude is a real scalar multiple of the
generator A in Section2. If their origins coincide, eliminate the
real scalar ratio. The resulting nonzero original real phase has
a strictly later finite origin. Thus a hypothetical equal-data pair
requires distinct n,m in {2,8,14,...} with Ob_n=Ob_m=0.

If S xi!=0, subtract (1.3) at those origins. The result is

    18 k^2 xi S/(P kappa0^2)
       [1/((n+1)(n+7))-1/((m+1)(m+7))]=0,

which is impossible since k>0, n!=m, and the denominator is strictly
increasing for positive n. If S!=0, xi=0 and D5!=0, (1.3) is a
nonzero constant and no origin is possible. These are exactly (1.2).
The remaining arbitrary homogeneous constant at degree n+6 and all
subsequent sections cannot change the necessary condition already
derived from its raw source. Both real phases and both complete
original walls have been used throughout.

## 7. Computational evidence and limits

After deriving the complete finite recursion, default-tier pharos
compute checks were run as supplementary evidence. With P=kappa0=1,
the full polynomial recursion gives Ob_n=-6uv for D5=u,S=v,xi=0 at
n=2,8. With D5=0,xi=u,S=v and symbolic k^2 it gives respectively
2k^2uv/3, 2k^2uv/15, 2k^2uv/35 at n=2,8,14. These match (1.3).
The proof of all n is Sections2--6, not those finite checks.

This evaluated local class is a concrete delayed Q=3 pair exclusion
candidate. The general full functional of Part I remains necessary
outside (1.1), with additional curvature, wall and source terms. No
claim is made that those terms preserve the monotonicity in (1.3).
The next unpaid general-geometry arrow is precisely control of those
additional terms while retaining the two unique intermediate states.
General N, X, CB and SC uniqueness are not established.

## 8. Stronger statement using only finitely many geometric derivatives

Retain the complete original-pair and exposed orthogonal-curve hypotheses
of Section1, but replace its exact identities on an arc by the following
finite conditions at the single point t=0. Fix kappa0!=0, xi,D5,S, and
P positive odd with 3 not dividing P as before, and let

    N=P+13.

Let x^0=y^0=0, tau^0=kappa0 t, and let f_(i,a)^0 for 2<=a<=9
be exactly the coefficient functions in (1.1). Thus

    f_(1,3)^0=-P kappa0/12-xi,
    f_(2,3)^0=-P kappa0/12+xi,
    f_(1,5)^0=D5/2, f_(2,5)^0=-D5/2,
    f_(1,7)^0=f_(2,7)^0=(S/2)t^P,

and the coefficients2,4,6,8,9 are zero. Assume that for each of the
finitely many functions

    x, y, tau, f_(i,a),  i=1,2 and 2<=a<=9,

its difference from the printed reference function has derivatives
of every order0 through N equal to zero at0. These are conditions on
the actual fixed arclength/tube jets, not on freely chosen wall sources.
Higher tangential derivatives, all wall coefficients10 and above, and
geometry away from this point are unrestricted.

**Stronger candidate conclusion.** If S!=0 and (xi,D5)!=(0,0), equality
of the original complete far fields is impossible. The necessary full
delayed functional is STILL (1.3) for every admissible origin n=6r+2.
In particular actual curvature may be nonzero arbitrarily close to0;
the curve need not contain a straight arc. Only its specified finite
jet agrees with the reference calculation.

The following proof is included inside this same whole Q3 candidate.
It does not cite an unverified finite-jet invariance assertion as a fact.

## 9. Proof of uniform finite-jet dependence for the complete block

For every integer r define F_r=t^r C-infinity to be the space of real
finite Laurent-smooth germs of that order or higher. Negative r are
allowed. Then partial_t maps F_r into F_(r-1), products send
F_r times F_s into F_(r+s), and multiplication by a smooth function
preserves F_r. Smooth Taylor division proves each of these statements
on both sides of0. Saying the reference and actual geometric jets
agree through N means each geometric difference belongs to F_(N+1).

The leading simple-zero arithmetic and exponents agree exactly, since
the value of delta and the first derivative of tau agree. Write
tau=t kappa. The hypotheses give

    kappa-kappa0 in F_N,
    delta+P kappa0/6 in F_(N+1),
    mu=delta/tau+P/(6t) in F_(N-1),
    M=int_0^t mu in F_N.                              (9.1)

In particular the actual normalized leading generator h_n has

    ell_n=h_n'/h_n=-tau'/(2tau)-(n+1)delta/tau,
    ell_n-ell_n^0 in F_(N-1), ell_n^0=alpha_n/t.       (9.2)

The constants multiplying these bounds may depend on n; the ORDER
bounds do not. Both ell_n and ell_n^0 belong to F_-1.

Normalize all arrays of Part I by the SAME h_n. Their initial
pair becomes (0,1). The derivative operator on any angular pair is
partial_t+ell_n minus the real rotation by tau times its frequency.
It maps F_r into F_(r-1), its square into F_(r-2). By (9.2) its
difference from the reference derivative maps F_r into F_(r+N-1),
and the square difference into F_(r+N-2). The latter follows either
by applying the two operators successively or by expanding the
derivative of their coefficient difference; that derivative loses
one further order and no more.

Every normalized Qhat_a for 0<=a<=6 is the full polynomial operator
in Part I, formula (2.1)--(2.4), and consequently

    Qhat_a: F_r -> F_(r-2),
    Qhat_a-Qhat_a^0: F_r -> F_(r+N-2).                (9.3)

For completeness, rho has smooth coefficients x,y, beta has coefficients
x'-tau y,y'+tau x, and Dbeta has at most two derivatives of x,y and
one derivative of tau. Their differences from the reference have orders
at least N+1,N,N-1, respectively. Multiplied by at most two normalized
derivatives, every term in (2.1) meets (9.3). Kc and k^2 introduce no
worse term. This accounts for the full frame and potential contributions,
not only the longitudinal principal term.

All transverse harmonic inverses and angular projection denominators
are nonzero numbers depending on n and degree, never on t. They
preserve F_r and its difference order. Each wall sum is a finite
polynomial in the wall coefficients times a lower state. A coefficient
difference lies in F_(N+1), so the wall operation preserves any already
proved improvement by N in its state difference. No tangential
derivative is hidden in a wall substitution.

The two normalized forced inverses are also controlled uniformly.
For l=1,2 put A_l=tau partial_t+2l delta. Its indicial exponent
lP/3 is noninteger. The explicit Laurent inverse in Part I, formula (4.5)
shows that A_l^(-1) maps EACH F_r into F_r: writing Z=t^r Y
reduces to a smooth equation with noninteger shifted exponent.
There is no homogeneous Laurent-smooth freedom. Moreover

    (A_l-A_l^0): F_r -> F_(r+N).                     (9.4)

Indeed (tau-tau^0)Z' is in F_(N+1+r-1) and the delta difference
term is in F_(N+1+r). If actual and reference loads differ by
F_(r+N), subtract their two full equations and apply the actual
inverse. Formula (9.4) then shows that their solutions also differ
by F_(r+N). This pays for the COMPLETE unique forced states; it
does not discard negative powers or impose arbitrary inverse constants.

Here is an explicit conservative pole accounting for all three passes.
It avoids using any cancellation or small-origin assumption. Lists
below give lower bounds for the orders of normalized V_j:

| Pass | V0 | V1 | V2 | V3 | V4 | V5 | V6 | V7 | Final load |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Before first inverse | 0 | 0 | -2 | -2 | — | — | — | — | E1/h_n at least -4 |
| After first inverse, before second | 0 | 0 | -4 | -4 | -6 | -6 | — | — | E2/h_n at least -8 |
| After second inverse | 0 | 0 | -4 | -4 | -8 | -8 | -10 | -10 | E3/h_n at least -12 |

Each two-degree PDE step loses at most2 by (9.3); each wall step
loses none relative to the worst lower state; each normalized inverse
preserves the order by (9.4). These observations prove the table
successively, including the rebuilding of every later state after
each inverse. They also prove, by the same induction, that each
actual/reference difference improves its printed lower bound by N.
For the final FULL normalized load this gives

    E3/h_n in F_-12,
    E3/h_n-E3^0/h_n^0 in F_(N-12).                   (9.5)

The algebraic coefficients in n do not change any F_r membership.
Thus these bounds hold for EVERY positive even admissible n, including
n=2, with the SAME N. If a constructed normalized state has excess
negative powers when multiplied back by h_n, it cannot be an actual
smooth phase; allowing it for this necessary comparison does not
create a false physical origin. Actual states are the unique ones
and satisfy all their smoothness requirements automatically.

Finally the fixed residue weight is

    W3/tau=t^(-P-1) exp(6M)/kappa.

It belongs to F_(-P-1), and its difference from the reference
t^(-P-1)/kappa0 belongs to F_(N-P-1) by (9.1). Combining this
with (9.5), the difference of the two COMPLETE weighted loads
in the definition of Ob_n belongs to

    F_(N-P-13)=F_0,                                  (9.6)

because N=P+13. A smooth germ has no t^-1 coefficient. The two
residues are therefore identical for every admissible n. Section5
evaluated the reference residue, so (1.3) applies to the actual
finite-jet geometry as well. The two-origin contradiction in Section6
then proves the stronger statement of Section8.

This last argument asserts equality of finitely determined necessary
functionals, not equality or realizability of the corresponding full
fields. The reference coefficient germ is only an algebraic comparison
object. No obstacle is modified, no physical source is prescribed, and
no assumption is added about the geometry outside the selected finite
jet. The substantial remaining general gap is control of the full
functional when these finite matching conditions also fail.

# Part V. Complete nonlinear cubic-wall calculation and new finite-jet consumer

# Complete nonlinear cubic-wall obstruction and a positive two-origin normalization

Stage11 B03. PHAROS. AUTHOR_UNVERIFIED whole proof attempt. This is
separate from accepted fact 2978768bbff6e4fe and is not covered by its
one-call release. It is one developing geometric exclusion proposition,
not a new accepted fact. Computation supports the written finite
identities; no computational result is a premise.

## Statement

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

At a selected point put t=s-s0. Suppose the derivatives of orders zero
through FOURTEEN of x,y,tau and every f_(i,a),2<=a<=9, agree at zero
with the following reference functions, for a fixed real eta!=0:

    x^0=y^0=0, tau^0=t,
    f_(1,3)^0=-1/12-eta t,
    f_(2,3)^0=-1/12+eta t,
    f_(i,a)^0=0 for a in {2,4,5,6,7,8,9}.

**Whole candidate proposition.** Under these hypotheses F_1 and F_2
cannot be identical. There is no smallness hypothesis on eta or k.
This is an exact finite-jet sufficient condition at one exposed simple
twist zero, not a general CB theorem or an open perturbation theorem.

The complete necessary delayed-Q3 functional used in the proof has,
for each actual allowed origin n=2,8,14,..., the exact value

    C_n=eta f1(n)+eta^3 f3(n),
    f1(n)=-k^2(311n^2+2488n+2312)/(864D(n)),
    f3(n)=[116n^4+1856n^3+10095n^2+21368n+13580-216k^4]
                                                        /(96D(n)),
    D(n)=(n+1)(n+3)(n+5)(n+7).                         (S1)

Every actual phase with origin n must satisfy C_n=0. To compare these
zeros put lambda_n=(n+4)^2, N(lambda)=311lambda-2664,
W(lambda)=116lambda^2-1041lambda+540-216k^4, and

    J_n=864D(n)C_n/N(lambda_n)
       =eta[-k^2+9eta^2 W(lambda_n)/N(lambda_n)].       (S2)

The multiplier is positive for all real n>=2. For distinct real n,m>=2,
put u=lambda_n-36 and v=lambda_m-36. The ENTIRE divided difference is

    (J_n-J_m)/(n-m)
       =9eta^3(n+m+8)
          [36076uv+989712(u+v)+27110052+67176k^4]
                       /[N(lambda_n)N(lambda_m)].     (S3)

Thus it has the strict sign of eta. This preserves all zeros of C_n
and excludes two distinct actual origins. In particular the constant
limit of the cubic coefficient does not defeat the comparison: the
complete functional is multiplied by the explicitly positive factor
in(S2), rather than an unproved claim about the sign of its raw slope.

## 1. Accepted physical entrance and the complete finite block

Accepted facts e134fee5ad2d6fa8 and 2c98210dc59fde04 give common exposed
boundary jets and two real physical phases under F_1=F_2, with finite
full boundary order. The original field is identified only on E; its
common one-sided jets vanish on both original walls. Applying real
constant elimination to the first leading coefficient produces a
second nonzero real phase with a distinct local origin. Accepted
352e15c5acb74e86 gives, for a simple zero with
delta(0)/tau'(0)=-1/6, delta=f_(1,3)+f_(2,3), precisely the allowed
even origins n=2,8,14,... and their one-dimensional local leading
kernels. The closed exposed curve hypotheses are the physical
entrance conditions of these facts; no equality in hidden fluid is
used. Here the indicial exponent is alpha_n=(n-2)/6.

For clarity we specify the full delayed block used below, including its
finite-jet comparison for actual curved geometry. Set rho=xX+yY,
h=1-rho, Kc=x^2+y^2, Jrot=X partial_Y-Y partial_X,
D_t=partial_t-tau Jrot, beta=D_t rho, zeta=D_t beta. Gauge an actual
field by v=h^(1/2)U. Its exact operator, from the tube algebra of
accepted 5c672a0e2a039ba2, is

    Delta_perp v+sum_(a>=0) Q_a v=0,
    Q_a=(a+1)rho^a D_t^2+a(a+1)rho^(a-1)beta D_t
          +(a+1)Kc rho^a/4+a(a+1)rho^(a-1)zeta/4
          +5a(a-1)(a+1)rho^(a-2)beta^2/24
          +k^2 1_(a=0).                              (1.1)

A zero prefactor is removed before interpreting a negative power.
The gauge does not change zero wall values. To construct through
relative degree eight from degree n, retain Q_0,...,Q_6, all original
wall coefficients through nine, and EVERY forced harmonic cosine and
odd harmonic sine. At a target absolute degree d the negative complete
lower bulk load is inverted under Delta_perp. On angular frequency q
in degree d its inverse divides by d^2-q^2, the particular having
zero degree-d harmonic part. Add the harmonic cosine to kill the
entire first-wall value. At an odd degree the second wall uniquely
fixes the harmonic sine. At an even degree retain the free sine and
the full second-wall compatibility. This determines the finite
triangular recursion without deleting any source or old state.

Write tau=t kappa(t), mu=delta/tau+1/(6t), M=int_0^t mu and

    h_n=t^alpha_n |kappa|^(-1/2)exp(-(n+1)M),
    A_l=tau partial_t+2l delta,
    R(g)=Res_0[t^(-1)exp(6M)g/tau].                  (1.2)

The normalized degree n+2l free sine is h_n Z_l. Its undivided
transport is (n+2l)/(n+2l+1) h_n A_l Z_l. The complete lower load
at the first, second and third such equations will be called E_1,
E_2,E_3, with normalization by h_n understood below. To get E_1,
set the free sine at n+2 to zero and construct the COMPLETE row at
n+4. Then solve

    Z_1=-(n+3)/(n+2) A_1^(-1)(E_1/h_n).

Rebuild the entire state with that Z_1 and free sine at n+4 zero;
construct the row at n+6 and solve

    Z_2=-(n+5)/(n+4) A_2^(-1)(E_2/h_n).

Rebuild the entire state with both forced values and free sine at n+6
zero, and compute E_3 at n+8. Define

    C_n=R(E_3/h_n)/n.                               (1.3)

These normalized inverses are unique on finite Laurent-smooth germs:
write Z=t^r exp(-2lM)Y. The equation A_l Z=g reduces to
 tY'-(l/3-r)Y=t^(-r)exp(2lM)g/kappa. Its exponent l/3-r is
noninteger for l=1,2 and integer r. A smooth right hand side is
inverted by subtracting a Taylor polynomial of degree H>l/3-r and
integrating the remainder; each Taylor coefficient is divided by its
nonzero difference from the exponent. Explicitly, for b noninteger,
g=sum_(j=0)^H g_j t^j+t^(H+1)g_* and H>b,

    (t partial_t-b)^(-1)g
      =sum_(j=0)^H g_j t^j/(j-b)
         +t^(H+1)integral_0^1 u^(H-b)g_*(ut)du.       (1.4)

Differentiation checks the equation; a homogeneous noninteger power
cannot be a finite Laurent-smooth germ. This proves uniqueness and
shows each inverse preserves every t^r C-infinity. There is no
discarded negative power or free intermediate constant. At l=3,

    t^(-1)exp(6M)(A_3 Z)/tau
             =(t^(-1)exp(6M)Z)'.                   (1.5)

The residue of this derivative vanishes. Every actual smooth phase
therefore satisfies (1.3)=0, with its complete two forced states.
The last unknown sine has not been set to zero in the physical
equation; it is set to zero only while computing that equation's
inhomogeneous load. Its entire remaining transport is paid by(1.5).

## 2. Exact polynomial recursion in the reference germ

For the reference x=y=0,tau=t,delta=-1/6, one has h_n=t^alpha,
alpha=(n-2)/6, A_l=t partial_t-l/3, and R(g)=[t^1]g.
Only Q_0=D_t^2+k^2 is nonzero. Put K=k^2 and nabla=partial_t+alpha/t.
Use a relative frequency tag q: (c_q,s_q) means the cosine/sine pair
at angular frequency n+q, already divided by h_n. The exact action is

    Q_0(c_q,s_q)=
       (nabla^2 c_q+[K-(n+q)^2t^2]c_q
                           -(n+q)(2t nabla s_q+s_q),
        nabla^2 s_q+[K-(n+q)^2t^2]s_q
                           +(n+q)(2t nabla c_q+c_q)).          (2.1)

At relative target degree r the particular at tag q is minus(2.1)
on the degree r-2 state divided by (r-q)(2n+r+q). Every odd state
is zero, because the walls are odd in their normal parameter and
the bulk changes normal degree by an even number. At even degree j
only q=0,2,...,j occur, by induction from Q_0 and the two harmonic
additions. This is an exact invariant support, not a modal cutoff.

Put b_1=-1/12-eta t and b_2=-1/12+eta t. At a target relative degree r,
the lower state of degree j has wall multiplicity h=(r-j)/2. Its
complete wall derivative coefficient is

    D_(j,q,h)=sum_(v=0)^h (-1)^(h-v)
          binom(n+(j+q)/2,v)binom((j-q)/2,h-v).       (2.2)

Its first and normalized second wall shifts are respectively

    b_1^h D_(j,q,h)
       [cos(h pi/2)c_q+sin(h pi/2)s_q],
    b_2^h D_(j,q,h)
       [cos((q+h)pi/2)c_q+sin((q+h)pi/2)s_q].         (2.3)

The original second-wall factor (-1)^(n/2) has been removed.
For a particular pair at degree r, add minus its complete first ray
value and the first lower wall shift as the degree-r harmonic cosine.
The free sine is Z_(r/2) when r=2,4, and zero at r=6 in the load
column. The resulting complete compatibility at even r is

    R_r=u_1-cos(r pi/2)u_2
          +sum_q[1-cos(r pi/2)cos(q pi/2)]p_(r,q,c), (2.4)

where u_i are(2.3) summed over all lower states and p is the bulk
particular. This formula fixes the signs of every table below.
Equations(2.1)--(2.4), together with nabla t^a=(alpha+a)t^(a-1),
are finite polynomial and rational formulas for all parameter powers.

## 3. Both complete forced Laurent states, with all eta powers

The first state is EXACTLY Z_1=eta A(t), where

    A(t)=-n(n-2)(5n+14)t^-1/[48(n+1)(n+2)]
          -3Kn t/[2(n+1)(n+2)]
          -3n(n^2+4n+2)t^3/[8(n+1)(n+2)].           (3.1)

There is no eta-independent or higher-eta part. To check(3.1), start
with sine coefficient one at degree n, use(2.1)--(2.4) to reach the
first row at n+4, and use (t partial_t-1/3)t^a=(a-1/3)t^a.
The full row with Z_1=0 equals
 -(n+2)/(n+3)(t partial_t-1/3)(eta A). This equality includes all
three displayed powers and no others.

The second state is EXACTLY

    Z_2=B_0(t)+eta^2 B_2(t).                         (3.2)

For T=(n+1)(n+2)(n+3)(n+4), the complete constant part is

    B_0(t)=
      -n(n-20)(n-14)(n-8)(n-2)t^-4/(41472T)
      -Kn(n-8)(n-2)t^-2/(576T)
      -n[54K^2-35n^4-464n^3-1558n^2+596n+3912]/(1728T)
      +Kn(2n^2+5n+6)t^2/(16T)
      +n^3(3n^2+20n+24)t^4/(32T).                  (3.3)

Put T_2=(n+1)(n+3)(n+4). Its ENTIRE quadratic part is

    B_2(t)=
      n(n-8)(n-2)(5n+14)(5n+32)t^-2/(4608T_2)
      +Kn(5n^2+76n+188)/(32T_2)
      +n[144K^2-59n^4-724n^3-3030n^2-5312n-3280]t^2/(128T_2)
      +9Kn(5n^2+36n+58)t^4/(80T_2)
      +9n(n^2+4n+2)(n^2+8n+14)t^6/(128T_2).        (3.4)

Here is a direct finite identity checking the second full inverse:
construct V_2,V_4 by(2.1)--(2.3) with Z_1 from(3.1), Z_2=0, and
form R_6 by(2.4). Its eta^0 and eta^2 coefficients are respectively
 -(n+4)/(n+5)(t partial_t-2/3)B_0 and the same expression on B_2.
Its eta^1 coefficient is zero. There is no eta^3 coefficient: in
the V_0 wall term the cubic wall factors occur as b_1^3+b_2^3;
for the q=2 cosine in V_2 they occur as b_2^2-b_1^2, multiplying
a state of eta-degree at most one; the q=0 cosine has degree zero
and is multiplied by b_1^2+b_2^2. The sine projections for these
quadratic wall shifts vanish. The sines in the particular V_4 have
degree at most one and enter with one wall factor. The bulk term
has degree at most two. These are all contributions to R_6.
Expanding(2.2)--(2.4) therefore checks the two five-term identities
by multiplication by their displayed nonzero denominators; applying
the unique inverse gives(3.2). This also checks the zero linear part,
rather than inferring it from an origin sample or from parity alone.

After these two values are inserted, the complete rows R_4 and R_6
are identically zero. In particular B_0 has not been removed from
the third source merely because it has no eta dependence. At n=2
every denominator above is nonzero. Factors n-2, and at later small
origins n-8,n-14,n-20, remove several leading poles; the argument
never drops a pole on an assumption of smoothness. Any actual phase
must satisfy all its smoothness conditions as well as the residue.

## 4. Why the entire residue has only eta and eta cubed

From(3.1)--(3.4), V_2 has eta-degree at most one, V_4 at most two,
and V_6 at most three: a bulk step preserves parameter degree and
a lower wall shift of multiplicity h raises it by at most h. The
harmonic cosine is fixed by the entire first-wall value. The last
free sine is zero only in the load column. The final wall terms
have degree at most four, and the final bulk term degree at most
three. Thus the COMPLETE last load has eta-degree at most four.

At eta degree a, every scalar coefficient in all these states has
Laurent t parity a modulo two. Initially it is even. Both terms of
the first longitudinal derivative change t parity, so its square
preserves parity; multiplication by K preserves it. Each eta wall
factor is eta t and changes parity once. The constant wall factors,
harmonic projections, scalar angular denominators and the two
diagonal inverses preserve the stated parity. This proves the claim
by induction throughout all three rebuilt passes. Since the final
residue extracts t^1, only odd a survive. Consequently

    C_n=eta f1(n)+eta^3 f3(n)                         (4.1)

EXACTLY, with no omitted higher term. No perturbation expansion in a
small eta is used.

## 5. Complete six-entry source table and its algebraic sum

Let W_j be the first-wall minus normalized second-wall contribution
from relative degree j=0,2,4,6 to R_8/n, after taking [t^1]. Let
B_q be the corresponding bulk contribution from tag q=2,6 in
-Q_0 V_6, after dividing by (8-q)(n+(8+q)/2)n and extracting t^1.
All other tags have zero projection in(2.4), not deleted bulk modes.
For the coefficient eta, the SIX contributions are

    W_0=0,
    W_2=-K(7n-24)/3456,
    W_4=K(7n^2+5n+16)/[1152(n+1)],
    W_6=K[360K^2n+1656K^2-231n^5-3041n^4-15240n^3
               -40902n^2-79124n-95040]
                       /[27648(n+1)(n+3)(n+4)(n+5)],
    B_2=-K[360K^2n+1656K^2-119n^5-1913n^4-13616n^3
               -46454n^2-76244n-56192]
                       /[27648(n+1)(n+3)(n+4)(n+5)],
    B_6=-K[59n^4+1029n^3+6378n^2+15296n+6648]
                       /[3456(n+1)(n+3)(n+4)(n+7)].           (5.1)

For the coefficient eta^3, they are

    W_0=0,
    W_2=-(n-2)(19n^2-6n+128)/1728,
    W_4=(n-2)(n+3)(19n^2+50n+112)/[576(n+1)],
    W_6=[432K^2n^2+6480K^2n+16416K^2-122n^6-1889n^5
              -11557n^4-36906n^3-74816n^2-115120n-101440]
                       /[4608(n+1)(n+3)(n+5)],
    B_2=0,
    B_6=-[1296K^2n^2+22032K^2n+75168K^2-62n^6-1503n^5
               -17017n^4-119162n^3-516624n^2-1212400n-1112832]
                       /[13824(n+1)(n+3)(n+7)].              (5.2)

The tables are reproduced directly as follows. Build V_2,V_4,V_6
with(2.1)--(2.3),(3.1)--(3.4). Use h=4,3,2,1 on V_0,V_2,V_4,V_6
in(2.3) for the four W entries. Expand b_i^h by the finite binomial
theorem and select eta^a t^1, for a=1,3. For the two B entries apply
(2.1), using nabla t^r=(alpha+r)t^(r-1), retain q=2,6, and divide
by the stated final factors. This specifies each entry by finite
polynomial operations and includes both forced cosines and all
derivatives of both forced sine states. In particular the K^3
terms in(5.1) cancel only BETWEEN W_6 and B_2.

For an explicit check of the final sums, in(5.1) one has

    W_6+B_2=-K[14n^5+141n^4+203n^3-694n^2+360n+4856]
                       /[3456(n+1)(n+3)(n+4)(n+5)].

After multiplying the total by
3456(n+1)(n+3)(n+4)(n+5)(n+7)/K, its four terms are

    -(7n-24)(n+1)(n+3)(n+4)(n+5)(n+7),
     3(7n^2+5n+16)(n+3)(n+4)(n+5)(n+7),
    -(14n^5+141n^4+203n^3-694n^2+360n+4856)(n+7),
    -(59n^4+1029n^3+6378n^2+15296n+6648)(n+5).

Their sum is -4(n+4)(311n^2+2488n+2312), proving f1 in(S1).
For(5.2), denote the printed numerator of W_6 by A_6 and the
numerator within the minus sign in B_6 by A_B. Multiplication by
13824D(n) gives the exact polynomial identity

    -8(n-2)(19n^2-6n+128)D(n)
    +24(n-2)(n+3)^2(n+5)(n+7)(19n^2+50n+112)
    +3(n+7)A_6-(n+5)A_B
       =144[116n^4+1856n^3+10095n^2+21368n+13580-216K^2].
                                                               (5.3)

All quantities in(5.3) are printed polynomials; expanding them proves
the all-n identity and hence f3 in(S1). No sampled interpolation is
needed. Equations(4.1),(5.1)--(5.3) evaluate the WHOLE last residue.

## 6. Positive normalization of the complete divided difference

For lambda=(n+4)^2, D(n)=(lambda-9)(lambda-1),
311n^2+2488n+2312=311lambda-2664, and
116n^4+1856n^3+10095n^2+21368n+13580
 =116lambda^2-1041lambda+540. This proves(S2).
For lambda,mu>=36 the quotient W/N satisfies

    [W(lambda)/N(lambda)-W(mu)/N(mu)]/(lambda-mu)
       =[36076lambda mu-309024(lambda+mu)+2605284+67176k^4]
                                      /[N(lambda)N(mu)].       (6.1)

To check this subtract the two cross products. The coefficient of
lambda mu is 116*311=36076, of lambda+mu is -116*2664=-309024,
and the constant is 1041*2664-311*540+311*216k^4.
Substituting lambda=36+u,mu=36+v gives exactly the strictly positive
bracket in(S3). Since lambda_n-lambda_m=(n-m)(n+m+8), (S3) follows.
No sign of f3 or of the unnormalized C_n derivative is assumed.

This also explains why the additional D(n) denominator found in the
linear coefficient is not an obstruction to this new normalization.
The full nonlinear functional can have at most ONE real zero with
n>=2, hence at most one allowed integer origin. The two physical
real phases from Section1 give two distinct allowed origins, each
having C_n=0, and produce the required contradiction for the exact
reference germ.

## 7. Exact fourteen-jet transfer with every geometric remainder

We now prove the same necessary C_n for the actual finite-jet geometry;
we do not apply an unproved openness statement. For an integer r let
F_r=t^r C-infinity be the finite Laurent-smooth germs of order at least
r. Derivatives map F_r to F_(r-1); products add orders. Write N=14.
Each actual/reference geometric coefficient difference is in F_(N+1).
Because delta^0=-1/6 and tau^0=t,

    kappa-1 in F_N, delta+1/6 in F_(N+1),
    mu in F_(N-1), M in F_N,
    ell_n-ell_n^0 in F_(N-1),
    ell_n=h_n'/h_n=-tau'/(2tau)-(n+1)delta/tau,
    ell_n^0=alpha_n/t.                              (7.1)

The constants may depend on n; these ORDER estimates do not. In the
normalized arrays the first longitudinal derivative maps F_r into
F_(r-1), its actual/reference difference into F_(r+N-1), and its
square difference into F_(r+N-2). In the complete Q_a of(1.1), rho,
beta,zeta have coefficient differences of orders at least N+1,N,N-1.
Thus every normalized Q_a,0<=a<=6, maps F_r into F_(r-2), and its
difference from the reference maps F_r into F_(r+N-2). This accounts
for ALL curvature, variable-twist and lower-order potential terms.

All transverse angular inverses divide by nonzero constants in n and
degree and preserve t orders. Every wall operation is a finite
polynomial in smooth f_(i,a),2<=a<=9, times a lower state, so geometric
differences add at least N+1 to its state order. No tangential
derivative is hidden in wall evaluation. Higher normal coefficients
cannot reach degree n+8.

For l=1,2, both A_l^(-1) preserve EACH F_r by(1.4), and
(A_l-A_l^0) maps F_r into F_(r+N). Subtracting the two complete
forced equations shows that if loads in F_r differ by F_(r+N),
their unique inverse images also differ by F_(r+N). This controls
the ENTIRE lower state, including every negative power and all its
rebuilt forced responses.

An explicit conservative pole table for the three passes is

| Pass | V0 | V1 | V2 | V3 | V4 | V5 | V6 | V7 | Final load |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Before first inverse | 0 | 0 | -2 | -2 | — | — | — | — | -4 |
| After first, before second | 0 | 0 | -4 | -4 | -6 | -6 | — | — | -8 |
| After both inverses | 0 | 0 | -4 | -4 | -8 | -8 | -10 | -10 | -12 |

At each bulk step there is a loss of at most two; wall steps lose
none relative to the worst lower state; inverses preserve orders.
Induction through the complete triangular recursion proves every
entry and, simultaneously, that each actual/reference state
difference has its printed order improved by N. Consequently

    E_3/h_n in F_-12,
    E_3/h_n-E_3^0/h_n^0 in F_(N-12).                 (7.2)

The actual residue weight in(1.2) is t^-2 exp(6M)/kappa. Its difference
from the reference weight t^-2 lies in F_(N-2). Multiplying(7.2)
therefore puts the complete weighted-load difference in F_(N-14)=F_0.
A smooth germ has no t^-1 coefficient. The two residues agree for
every allowed n with the SAME N=14, including n=2.

This proves(S1) for each actual physical origin under the finite-jet
hypothesis of the statement. Applying the full positive multiplier
and two-origin contradiction in Section6 proves the candidate
proposition. No exact straight arc or exact polynomial wall germ is
required, and no higher tangential or normal coefficient has been
declared zero in the actual geometry.

## 8. Verification status, computation and remaining scope

The full all-n symbolic collection is an independent arithmetic aid
under DEFAULT pharos compute, script
computation/stage11b_q3_variable_cubic_full.py, exec session83797.
It retained eta powers through six, every invariant angular tag and
every Laurent power, rebuilt both forced states, and checked the
two lower rows identically. Its output prints both complete inverse
states and all six entries at each eta degree. The written proof
above establishes why only degrees one and three can survive; it
does not cite the machine as a proof of omitted powers or signs.
Exact source/output copies and hashes are in round03/computation/.

The physical carrying inputs are accepted e134fee5ad2d6fa8,
2c98210dc59fde04,352e15c5acb74e86,5c672a0e2a039ba2. The already
accepted2978768bbff6e4fe inspired the pole accounting, but its
specific seventh-wall hypothesis is not applied to this new S=0
reference. The complete new calculation and finite-jet transfer
are written inside this one proof attempt. MAIN13 supplied an
unverified question and a linear-slope calculation; neither is used
as an external or accepted premise here.

This whole object remains AUTHOR_UNVERIFIED pending a separately
authorized whole review and native gate. It does not establish a
general sign for arbitrary curvature/wall jets, general denominators,
flat twist zeros, zero arcs, general N/X, CB or SC uniqueness.

# Part VI. Full general comparison after positive normalization

# Full-geometry comparison after the cubic positive normalization

Stage11 B03. PHAROS. AUTHOR_UNVERIFIED. This is an internal continuation
of the complete operator-word/Green-reflection/cubic argument, not a
separately accepted premise. The combined whole body reproduces all
three proofs before this section.

The raw complete functional for arbitrary simple-zero denominator-three
geometry was expressed as C(n)=S(lambda)/E(lambda), lambda=(n+4)^2,
deg S<=33, with every coefficient of S explicitly specified by the
finite geometric operator words, both unique forced inverses and
the residue. The developing Green proof, with both moving walls,
gives the reflection used in this expression. Here

    E(lambda)=lambda^4(lambda-1)^8(lambda-4)^8(lambda-9)^8.

To include the complete nonlinear cubic reference for EVERY eta!=0,
use the fixed positive multiplier discovered in that calculation:

    M(lambda)=864(lambda-9)(lambda-1)/(311lambda-2664),
    J(n)=M(lambda)C(n)=864S(lambda)/F(lambda),
    F(lambda)=(311lambda-2664)F0(lambda),
    F0(lambda)=lambda^4(lambda-1)^7(lambda-4)^8(lambda-9)^7.
                                                               (1)

For all n>=2, lambda>=36, so M and F are strictly positive. In
particular the necessary zeros at two actual phase origins are
unchanged. All full curvature, variable-twist, wall and lower-state
coefficients remain in S; this change deletes none of them.

Set

    V(lambda)=S'(lambda)F(lambda)-S(lambda)F'(lambda),
    V(36+u)=sum_(a=0)^59 v_a u^a.                    (2)

The degree bound is 33+27-1=59. Every v_a is an explicit finite
polynomial convolution of the complete geometric coefficients of S.
Because J'=864V/F^2, the sixty inequalities

    epsilon v_a>=0 for ALL 0<=a<=59,
    epsilon v_0>0, epsilon in {1,-1},                (3)

are a checkable sufficient condition excluding two actual origins.
They are not asserted to follow from the original equal-data geometry.
This test differs from the raw derivative test: it uses a known positive
multiplier and controls the ENTIRE new derivative, with all terms.

For the complete cubic reference, fix real eta!=0 and the same k>0.
The internally evaluated formula gives

    C_ref=eta[-k^2(311lambda-2664)
                +9eta^2(116lambda^2-1041lambda+540-216k^4)]
                         /[864(lambda-9)(lambda-1)],
    V_ref=eta^3 Q(lambda)F0(lambda)^2/96,
    Q(lambda)=36076lambda^2-618048lambda+2605284+67176k^4.
                                                               (4)

The derivative identity follows by differentiating the whole quotient
in(1); its numerator is the diagonal of the full two-origin expression
in the cubic proof. At lambda=36+u,

    Q(36+u)=36076u^2+1979424u+27110052+67176k^4.      (5)

All three coefficients are positive. Define, for EVERY 0<=a<=54,

    b_a=[u^a]Q(36+u)(36+u)^8(35+u)^14(32+u)^16(27+u)^14.
                                                               (6)

They are all strictly positive, because each factor has strictly
positive coefficients across its full consecutive degree range.
Take epsilon=sign(eta). The reference derivative coefficients satisfy
epsilon v_a^ref=|eta|^3 b_a/96 for a<=54 and are zero for55<=a<=59.
Thus(3) contains the full eta!=0 cubic class, without restricting eta.

An explicit uniform dominance condition for the ACTUAL full geometry is

    theta=max_(0<=a<=54)
           |v_a-eta^3 b_a/96|/(|eta|^3 b_a/96)<1,
    epsilon v_a>=0 for EVERY a=55,56,57,58,59.       (7)

There is no unspecified coefficient or omitted remainder. In particular
the FIVE highest coefficients with zero reference margin retain their
separate signs. Condition(7) is not a full open neighborhood in the
space of arbitrary geometric jets. It implies

    epsilon dJ/dlambda
       >=(1-theta)9|eta|^3 Q(lambda)/(311lambda-2664)^2
                                                     (lambda>=36). (8)

For any distinct allowed origins n,m put u=(n+4)^2-36 and
v=(m+4)^2-36. Integration of(8), using the complete reference divided
difference already evaluated inside the whole argument, gives

    epsilon (J(n)-J(m))/(n-m)
      >=(1-theta)9|eta|^3(n+m+8)
          [36076uv+989712(u+v)+27110052+67176k^4]
           /[(311(n+4)^2-2664)(311(m+4)^2-2664)]>0.   (9)

This is an all-origin bound for the ENTIRE transformed source. It
does not need a maximum origin or assume a favorable slope for each
individual raw rational coefficient. The positive multiplier in(1)
preserves the exact physical condition C_n=C_m=0, so(9) contradicts
two actual origins whenever the complete coefficient tests(7) hold.

The remaining general physical arrow is unchanged in kind but now
concrete for two different references: prove that a surviving actual
geometry satisfies a complete test such as(7), or find another positive
normalization with a source-forced sign. Neither the reflection nor
these signs have yet passed the native gate. The general CB theorem
remains open, as do non-simple zeros and denominators other than three.
