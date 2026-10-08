# A signed complete even shape moment of the actual sphere response

Author proof candidate. Independent review and verification: NOT_SUBMITTED.
This is a sphere theorem, not a theorem about arbitrary CB pairs.

## Hypotheses and precise conventions

Fix k>0 and R>0, with z=kR. The material is the actual ball D=B_R(0).
The incident field has coefficient one and is p(x)=exp(ik d.x), with fixed
unit d. Rotation of coordinates permits t=d.n=x_3/|x| without changing p's
coefficient or the physical problem. The normal points from material into
the fluid. U=p+s is the complete sound-soft exterior response; only s is
outgoing. Put q(t)=partial_nu U(R,n).

Let j_l,y_l be spherical Bessel functions, h_l=j_l+i y_l, and P_l the
Legendre polynomial normalized by P_l(1)=1. Set

    Q_l(z)=-ik/[z^2 h_l(z)],
    w_l=2l+1, L_l=l(l+1), Delta_l=(2l-1)(2l+3)=w_l^2-4,
    T_l(z)=|j_l(z)/h_l(z)|^2,
    d_l=w_l/Delta_l,
    W(z)=sum_(l>=0) d_l T_l(z),
    V(z)=sum_(l>=0) [w_l/Delta_l^2] T_l(z).

In particular d_0=-1/3; every d_l for l>=1 is positive. A prime below
means differentiation with respect to z. None of the sums is truncated.

# Lemma 1. Actual full response and elementary radial data

## Statement

The actual sphere normal is

    q(t)=sum_(l>=0) w_l i^l Q_l(z) P_l(t).                (1)

For positive real z, h_l(z) is nonzero, and

    T_l'(z)=-2 j_l(z)y_l(z)/[z^2 |h_l(z)|^4],
    Im(Q_l^2)=-(k^2/z^2)T_l'.                            (2)

## Proof

The elementary radial functions start with

    j_0=sin z/z, y_0=-cos z/z,
    j_1=(sin z-z cos z)/z^2,
    y_1=-(cos z+z sin z)/z^2,

and obey f_(l+1)=(2l+1)f_l/z-f_(l-1). Their Wronskian is
j_l y_l'-j_l' y_l=1/z^2, as follows from the radial ODE and these initial
functions. It excludes simultaneous real-axis zeros of j_l and y_l.

The complete plane expansion and the zero-wall radial solution give

    U(r,t)=sum_(l>=0) w_l i^l
       [j_l(kr)-j_l(z)h_l(kr)/h_l(z)]P_l(t), r>=R.

The first term is exactly exp(ikr t), and each second term is outgoing.
The plane expansion follows by projecting onto P_l, using Rodrigues'
formula and integration by parts. Differentiation at R gives
k[j_l'-j_l h_l'/h_l]=-ik/(z^2 h_l), proving (1).
The same Wronskian applied to T_l=j_l^2/(j_l^2+y_l^2) gives the first
identity in (2); squaring Q_l gives the second. The full-tail justifications
are supplied in Lemma 2. No field is continued into material.

# Lemma 2. Positive Hankel polynomial and full tails

## Statement

For every integer l>=0,

    z^2 |h_l(z)|^2
      =sum_(m=0)^l [(l+m)!/(l-m)!]
                         binom(2m,m)/(4^m z^(2m)).       (3)

Consequently

    z^2 |h_l|^2 >= 1+L_l/(2z^2),
    |h_l|^2 >= [(2l-1)!!]^2/z^(2l+2).                  (4)

All series used in this proof converge absolutely, locally uniformly in
z>0. The series defining W can be differentiated term by term. The angular
products and integrations used below retain all degrees.

## Proof

The finite outgoing formula is

    h_l(z)=(-i)^(l+1)e^(iz)/z
       sum_(a=0)^l [(l+a)!/(a!(l-a)!)] (i/(2z))^a.

It is verified by the radial recurrence and h_0=-i e^(iz)/z. Therefore
P(z)=z^2|h_l(z)|^2 is an even polynomial in 1/z, of degree at most 2l,
with constant term one. Since u=z h_l solves
u''+(1-L_l/z^2)u=0, its product with its conjugate satisfies

    P'''+4(1-L_l/z^2)P'+4L_l P/z^3=0.

If P=sum_m a_m z^(-2m), coefficient comparison gives

    a_0=1,
    a_(m+1)=[(2m+1)(L_l-m(m+1))/(2(m+1))]a_m.

This gives precisely (3). Every coefficient through m=l is positive,
the m=1 coefficient is L_l/2, and the last one is [(2l-1)!!]^2.
This proves (4), also for l=0 with (-1)!!=1.

The regular Bessel series is

    j_l(z)=z^l/(2l+1)!!
      sum_(a>=0) (-1)^a z^(2a)
            /[2^a a! product_(b=1)^a(2l+2b+1)].         (5)

On any compact positive z interval its absolute value is at most
C z^l/(2l+1)!!. Equations (4)-(5) show

    |Q_l| <= k z^(l-1)/(2l-1)!!,
    T_l <= C^2 z^(4l+2)
                 /[((2l+1)!!)^2 ((2l-1)!!)^2],
    |T_l'| <= 2 C z^(4l+1)
                 /[(2l+1)!! ((2l-1)!!)^3].              (6)

The last bound uses (2) and |y_l|<=|h_l|. These bounds are locally uniform.
They pay every infinite sum, derivative, index shift and terminal term in
this proof, including polynomial weights. On the physical interval |t|<=1,
|P_l(t)|<=1, so (1) and its needed products converge uniformly. In fact the
same factorial bound gives locally uniform convergence for complex t, but
no complex-angular growth argument is needed here.

# Lemma 3. Exact contiguous identity for one full physical moment

## Statement

For the single fixed real even speed H(t)=1/2-t^2,

    integral_(partial B_R) H(t) Im[q(t)q(-t)] dS
       =2pi [W'(z)-8z V(z)].                            (7)

## Proof

Use tP_l=[(l+1)P_(l+1)+lP_(l-1)]/w_l and
(1/2)integral_(-1)^1 P_l P_m=delta_lm/w_l. The phases in q(t)q(-t)
make the degree-difference-two terms negative for the t^2 moment. Thus

    (4pi R^2)^(-1) integral_wall H q(t)q(-t) dS
      =-1/2 sum_(l>=0) d_l Q_l^2
        +sum_(l>=0) [2(l+1)(l+2)/(2l+3)] Q_l Q_(l+2).   (8)

For clarity the diagonal coefficient is obtained from

    w_l/2 -(l+1)^2/(2l+3)-l^2/(2l-1)=-d_l/2.

The adjacent Wronskian and the radial recurrence give

    h_(l+1) conjugate(h_l)-conjugate(h_(l+1))h_l=-2i/z^2,
    h_l+h_(l+2)=(2l+3)h_(l+1)/z.

Set s_l=conjugate(h_l)/h_l. Then Re(s_l)=2T_l-1 and

    1/(h_l h_(l+1))=(i z^2/2)(s_l-s_(l+1)),
    Im(Q_l Q_(l+1))=-(k^2/z^2)(T_l-T_(l+1)),
    Q_l Q_(l+2)=z[Q_l Q_(l+1)+Q_(l+1)Q_(l+2)]/(2l+3). (9)

Put b_l=(l+1)(l+2)/(2l+3)^2 and c_l=b_l+b_(l-1), with
b_(-1)=0 and c_(-1)=0. For every l>=0, including the first two indices,

    c_l-c_(l-1)=2w_l/Delta_l^2.

Substitution of (9) into the imaginary part of the second sum in (8),
followed by summation by parts, gives EXACTLY

    -(2k^2/z)sum_(l>=0)c_l(T_l-T_(l+1))
        =-(4k^2/z)V(z).                                (10)

No sign is assumed for an individual difference T_l-T_(l+1). The endpoint
c_N T_(N+1) tends to zero by (6). By (2), the imaginary part of the first
sum in (8) is k^2 W'/(2z^2). Finally 4pi R^2 k^2/(2z^2)=2pi,
which proves (7) with the stated surface measure and normal convention.

# Lemma 4. A uniform bound on the complete derivative remainder

## Statement

For every z>0,

    sum_(l>=1) d_l |T_l'(z)| < (89/180)z,
    W'(z) <= -sin(2z)/3+(89/180)z.                      (11)

## Proof

By (2), 2|j_l y_l|<=|h_l|^2, and (4),

    |T_l'|<=1/(z^2|h_l|^2)
           <=1/[1+L_l/(2z^2)]<=z/sqrt(2L_l), l>=1.

The last step is 1+a^2>=2a with a=sqrt(L_l)/(sqrt(2)z).
Since w_l^2=4L_l+1,

    d_l/sqrt(L_l)
       <=2w_l^2/[(w_l^2-4)(w_l^2-1)]
        =(8/3)/(w_l^2-4)-(2/3)/(w_l^2-1).

The whole sum of this rational bound, for l>=1, is

    (8/3)(1/3)-(2/3)(1/4)=13/18,

by the telescoping identities

    sum_(l>=1)1/[(2l-1)(2l+3)]=1/3,
    sum_(l>=1)1/[4l(l+1)]=1/4.

Replace its l=1 bound 9/20 by the exact d_1/sqrt(L_1)=3/(5sqrt(2)).
It follows that the complete derivative sum is at most

    z/sqrt(2) [3/(5sqrt(2))+49/180]
       =z[3/10+49/(180sqrt(2))] < (89/180)z,

where 1/sqrt(2)<5/7. Finally T_0=sin^2 z and d_0=-1/3, proving (11).
This is an all-degree estimate; no unestimated angular remainder is present.

# Lemma 5. Strict sign for every positive radius

## Statement

For every z>0,

    W'(z)-8zV(z)<0.                                    (12)

## Proof

First suppose 0<z<=1. The alternating series (5) gives
|j_l(z)|<=z^l/(2l+1)!!. For l=1 use the exact
|h_1|^2=(1+z^2)/z^4, giving

    d_1 |T_1'| <= (2/5)z^5/(1+z^2)^(3/2)
                <=z/(5sqrt(2))<z/7.

The middle inequality follows because z^4/(1+z^2)^(3/2) increases on
(0,1] and its value at 1 is 1/(2sqrt(2)). For l>=2 use d_l<1 and (6)
with C=1. The terms

    a_l=2/[(2l+1)!!((2l-1)!!)^3]

have a_2=2/405 and a_(l+1)/a_l<=1/875 for l>=2. Therefore the ENTIRE
l>=2 derivative contribution is less than

    z (2/405)/(1-1/875) < z/100.

Concavity of sin on [0,2] gives sin(2z)>=z sin 2. The alternating sine
series gives sin 2>=286/315>9/10. Consequently

    W' < -3z/10+z/7+z/100=-103z/700<0.

Since V>=0 this proves (12) on this interval.

For all the remaining intervals use (11) and the EXACT two radial terms

    T_0=sin^2 z,
    T_1=(sin z-z cos z)^2/(1+z^2)=sin^2(z-arctan z),
    V>=T_0/9+3T_1/25.                                 (13)

Equation (13) is a lower bound for a positive infinite sum, not a replacement
of the actual response by two modes. Its use is always paired with the
complete derivative estimate (11).

* If 1<=z<=pi/2, then sin(2z)>=0 and sin z>=sin 1>=5/6.
  Thus 8zV>=50z/81>(89/180)z>=W'.

* If pi/2<=z<=2, then sin z>=sin 2>9/10 and cos z<=0. Hence
  T_0>81/100 and T_1>81/500. Therefore
  V>342/3125>1/10. By (11),

      W'-8zV <1/3-(11/36)z<0,

  since z>=pi/2>3/2.

* If 2<=z<=9/4, then z lies in [pi/4,3pi/4], so T_0>=1/2.
  The function delta(z)=z-arctan z increases. Also

      delta(2)=2-pi/4-arctan(1/3)>5/3-pi/4>pi/4,
      delta(z)<z<=9/4<3pi/4.

  Here only 3<pi<22/7<10/3 and arctan x<x for x>0 are used.
  Thus T_1>=1/2 and V>=26/225>1/10. The preceding strict bound
  1/3-(11/36)z again applies.

* If 9/4<=z<=3, monotonicity of delta and arctan x<x give

      delta(9/4)=9/4-pi/4-arctan(5/13)>97/52-pi/4>pi/3.

  The last comparison uses pi<22/7<291/91. At the other endpoint,
  arctan 3>pi/3, so delta(3)<3-pi/3<2pi/3 because pi>3.
  Hence T_1>=3/4 and V>=9/100. It follows that

      W'-8zV <=1/3-(203/900)z
                <=1/3-203/400<0.

* Finally let z>=3. The quadratic form in sin z and cos z gives

      T_0+T_1 >=1-1/sqrt(1+z^2).                       (14)

  To check (14), its real symmetric two-by-two matrix is

      [ (z^2+2)/(z^2+1), -z/(z^2+1) ]
      [ -z/(z^2+1),       z^2/(z^2+1) ],

  with eigenvalues 1+/-1/sqrt(1+z^2). It acts on the unit vector
  (sin z,cos z). Since 3/25>1/9, (13)-(14) yield

      8zV >=(8z/9)(1-1/sqrt(1+z^2))>(82/135)z,

  using 1/sqrt(10)<19/60. Therefore

      W'-8zV <1/3-(61/540)z<=-1/180<0.

These analytic intervals cover every z>0. No radius has been sampled or
chosen as an exceptional parameter. This proves (12).

# Theorem. A fixed physical even shape moment is strictly negative

## Statement

For every k>0, R>0 and fixed coefficient-one incident plane wave
p(x)=exp(ik d.x), let q be the outward material-normal derivative of its
complete sound-soft exterior response on D=B_R(0). With t=d.n,

    integral_(partial B_R) (1/2-t^2) Im[q(t)q(-t)] dS <0.

In particular Im[q(t)q(-t)] is not identically zero on the physical sphere
at any positive radius. Thus q(t)q(-t)=q^*(t)q^*(-t), with
q^*(t)=conjugate(q(conjugate(t))), cannot be an entire identity.

## Proof

Apply Lemma 3 and the strict inequality of Lemma 5. Nonzero integral
precludes pointwise zero imaginary part. Entire equality would imply such
pointwise vanishing on the real interval and is therefore excluded.
The speed 1/2-t^2 is one smooth real even speed for every radius. The
normal graphs r=R+epsilon(1/2-t^2) are lawful smooth sphere-like walls
for sufficiently small real epsilon. No division by q or exclusion of
normal zeros occurs anywhere in the proof.

## Dependency, scope and reproduction notes

This proof reconstructs the actual radial response and uses only the explicit
radial/Legendre identities proved or expanded above, elementary inequalities,
and exact convergent series. There is no imported paper theorem, external
search result, floating calculation, finite-mode approximation, or verdict
used as a premise. S1/006-008 motivated the target but are not premises of
the signed-moment proof. Source-to-general-CB reasoning is not used.

The physical total-cost derivative in M_SOURCE_DOMAIN_005, if used with its
stated normalization c=k/(16pi^2), is positive in this real direction because
J'[H]=-c^(-1)integral H Im(q q_-). That derivative interpretation is separate
from, and unnecessary for, the strict integral theorem proved here.

The local proof is complete as an AUTHOR candidate; independent review and
service verification have not been performed. The first unproved implication
beyond this local sphere statement is promotion of a sphere-receiver source
exclusion to a terminal theorem for arbitrary lawful actual CB pairs. That
link is M-owned, is not claimed here, and is not hidden in this proof.

Reproduce by checking (3), (9), the Legendre moment (8), the two telescoping
sums in Lemma 4, and the exact inequalities in Lemma 5. All constants are
rational or explicitly displayed radicals; all unbounded degree tails are
paid in Lemmas 2 and 4 and the first paragraph of Lemma 5.
