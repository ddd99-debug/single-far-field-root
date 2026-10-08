# Fixed even-speed signed full moment: author candidate

This file records the substantive candidate promptly. A self-contained proof
and scope binding will follow in PROOF.md. No independent acceptance is claimed.

For every z=kR>0, let q be the COMPLETE normal of the coefficient-one plane
response on the sound-soft sphere B_R, and put H(t)=1/2-t^2. The candidate is

    integral_(partial B_R) H(t) Im[q(t)q(-t)] dS < 0.       (A)

It uses one fixed smooth real even wall speed at all radii. Define

    w_l=2l+1, L_l=l(l+1), Delta_l=w_l^2-4,
    T_l=|j_l(z)/h_l(z)|^2,
    W(z)=sum_(l>=0) w_l T_l/Delta_l,
    V(z)=sum_(l>=0) w_l T_l/Delta_l^2.

The exact contiguous identity in 001 simplifies to

    integral_wall H Im(q q_-) dS = 2pi [W'(z)-8z V(z)].   (B)

Here W' differentiates in z with k fixed; the derivative series is locally
uniformly convergent on (0,infinity). In particular the full off-diagonal
part is retained, rather than estimated by a finite truncation.

## Global all-degree bound paying the remainder

The finite outgoing-Hankel formula yields the POSITIVE polynomial

    z^2 |h_l(z)|^2
      =sum_(m=0)^l [(l+m)!/(l-m)!] binom(2m,m)/(4^m z^(2m)).

Thus z^2|h_l|^2 >=1+L_l/(2z^2), while

    |T_l'| <=1/(z^2 |h_l|^2).

For every z>0, the ENTIRE derivative tail obeys

    sum_(l>=1) [w_l/Delta_l] |T_l'| < (89/180) z.         (C)

Indeed 1/(1+L/(2z^2))<=z/sqrt(2L), and

    sum_(l>=1) [w_l/(Delta_l sqrt(L_l))]
      <=3/(5sqrt(2))+49/180.

The latter follows from
w/(Delta sqrt(L))<=2w^2/[(w^2-4)(w^2-1)], whose whole sum is 13/18,
with its l=1 bound 9/20 replaced by the exact 3/(5sqrt(2)).
Use 1/sqrt(2)<5/7 to obtain (C). Since the l=0 weight is -1/3,

    W'(z) <= -sin(2z)/3 +(89/180)z.                      (D)

## Analytic sign coverage, not radius sampling

For 0<z<=1 the actual Bessel series and the highest positive Hankel
coefficient sharpen the entire l>=1 derivative tail to <107z/700.
Concavity gives sin(2z)>=z sin(2)>9z/10. Hence W'<-103z/700<0.

For 1<=z<=pi/2, sin(2z)>=0 and
V>=sin^2(z)/9>=25/324, so 8zV>W' by (C).

For pi/2<=z<=2, sin z>=sin 2>9/10 and cos z<=0. The EXACT terms
T_0=sin^2 z and T_1=(sin z-z cos z)^2/(1+z^2) give V>1/10.
For 2<=z<=9/4, both z and z-arctan z lie between pi/4 and 3pi/4,
so T_0,T_1>=1/2 and again V>1/10. In both intervals (D) gives

    W'-8zV < 1/3 -(11/36)z <0.

For 9/4<=z<=3, pi/3<z-arctan z<2pi/3, so T_1>=3/4 and
V>=9/100. Thus

    W'-8zV <=1/3 -(203/900)z <0.

Finally the EXACT quadratic form in sin z, cos z gives

    T_0+T_1 >=1-1/sqrt(1+z^2),
    V>= (T_0+T_1)/9.

For z>=3, 1/sqrt(1+z^2)<=1/sqrt(10)<19/60. Equations (C)-(D) yield

    W'-8zV < 1/3 -(61/540)z <=-1/180<0.

These are interval inequalities covering every positive real radius, not
a radius scan. Lower-bounding a positive infinite sum by actual terms
T_0,T_1 is used only alongside the proven full-tail upper bound (C).
No field or moment is replaced by a finite-mode approximation.

## Immediate scope

If the checks hold, (A) excludes the entire identity q q_-=q^* q_-^*
for every actual sphere radius. S1/006-007 would then have its named sphere
condition paid, conditional on those separate proofs. This is not a proof
of the S1 source reduction, an actual pair residual, or a global CB result.
