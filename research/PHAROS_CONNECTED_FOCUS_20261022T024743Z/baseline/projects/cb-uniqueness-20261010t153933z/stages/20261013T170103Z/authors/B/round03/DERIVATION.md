# Complete rational operator words and a finite all-origin sign test

Stage11 B03. PHAROS. AUTHOR_UNVERIFIED. Classifications NEW_IDENTITY,
NECESSARY_CONSTRAINT, and a developing SCOPED_PAIR_EXCLUSION condition.
This body is separate from the frozen evaluated finite-jet candidate.
All calculations below are included as one argument, not used as
unverified predecessor lemmas. No native submission is authorized.

## 1. Actual entrance and normalization

Use the full original fixed-unit-plane, CB, FF4, exposed closed
orthogonal curve, orientation, frame and actual wall definitions of
STATEMENT.md, but do NOT assume its finite-jet matching. Only require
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
smooth. The full filtration argument is reproduced in PROOF.md Part II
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
calculation in PROOF.md gives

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
are given in COEFFICIENT_DIAGNOSTIC.md. Its nonzero 1/D4(n) term shows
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
