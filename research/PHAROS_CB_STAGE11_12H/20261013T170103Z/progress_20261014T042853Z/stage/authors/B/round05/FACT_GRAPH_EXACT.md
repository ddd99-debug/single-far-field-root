---
fact_id: f366476c1c676ab0
problem_id: cb-uniqueness-20261010t153933z
author: stage11b
predecessors: [e134fee5ad2d6fa8, 2c98210dc59fde04, 352e15c5acb74e86, 5c672a0e2a039ba2]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete cubic fourteen-jet exclusion for the original fixed plane wave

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

## proof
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
