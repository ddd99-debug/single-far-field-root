# A003 — source-dependent cost: fixed band versus j of order sqrt(a)

AUTHOR derivation, no nonlinear acceptance. This stays within J037's actual axisymmetric radial graphs.

## Fixed band cost, both walls

For j<=J fixed, set c_j=j(j+1)/2 and t_j=1/H_j(a). Then

    t_j=1-i c_j/a-c_j(c_j+1)/(2a^2)+O_J(a^-3).

For real inner coefficients f_j and outer coefficients g_j define X_r=sum_j (-1)^j c_j^r f_j, Y_r=sum_j (-1)^j c_j^r g_j, and L=sum_j(|f_j|+|g_j|). The exact zero-monopole linear constraint gives

    X_0-Y_0=O_J(a^-2 L),
    X_1-Y_1=O_J(a^-1 L),

since b=a+pi. With B=H_1+3H_0, the tangent has

    delta B=-6i(X_0/a-Y_0/b)
            -9[(X_1+X_0)/a^2-(Y_1+Y_0)/b^2]
            +O_J(a^-3 L).

In particular Re delta B=O_J(a^-3 L), whereas Re H_1=3pi/a^2+O(a^-3). Thus any exact cancelling LINEAR correction in a fixed band satisfying delta H0=0 has L>=c_J a for all sufficiently large a. This covers fixed-band two-wall freedom, not controls with J growing with a, not nonlinear impossibility, and not all smooth walls.

## A specific source-correlated high-band tangent

Let j=j(a) with lambda_j=j(j+1)/(2a) in a fixed compact interval. The exact Hankel polynomial can be written

    H_j(a)=sum_(s=0)^j (i lambda_j)^s/s!
           product_(r=0)^(s-1) [1-r(r+1)/(j(j+1))].

Its uniform finite-lambda asymptotic is

    H_j(a)=exp(i lambda_j)[1+(lambda_j/2+i lambda_j^2/6)/a+O(a^-2)],
    t_j(a)=exp(-i lambda_j)[1-(lambda_j/2+i lambda_j^2/6)/a+O(a^-2)].

For lambda near zero the exact j=0 formula is used separately. Weighted neighbor expansion in the exact Gaunt formula gives

    D A0[P_j]=(-1)^(j+1) exp(-i lambda_j)+O(a^-1),
    a D(A1+3A0)[P_j]
      =3(-1)^j exp(-i lambda_j)(-2i-lambda_j)+O(a^-1).

Thus, after invertible complex row operations and real column signs, the limiting real map has columns

    (exp(-i lambda_j), lambda_j exp(-i lambda_j)) in C^2.

Take lambda values 0,pi/2,pi,3pi/2. The limiting four real columns are independent: the first and third separate the two real coordinates, while the second and fourth separate the two imaginary coordinates. Select integer degrees by rounding the positive roots of j(j+1)=2a lambda. Degree rounding changes lambda by O(a^-1/2), hence the true limiting matrix stays invertible for sufficiently large a. No numerical degree search is involved. Parities are absorbed into real control coefficients.

For G=(H0,a(H1+3H0)), the true anchor satisfies G(0)=(0,3pi/a+O(a^-2)). The bounded inverse of the LIMITING/SUFFICIENTLY-LARGE true tangent therefore gives a linear correction of coefficient size O(a^-1). This is genuinely different from fixed-band tuning and uses the actual residual. It is still NOT a solved nonlinear step.

## Exact nonlinear question now being investigated

Can the complete physical map satisfy, on the same four-mode coefficient ball |z|_1<=C/a,

    |G(z)-G(0)-DG(0)z| <= C1 |z|_1^2 + C2 a^3 |z|_1^5,

with constants independent of large a? A fourth-order complete outgoing Taylor construction plus a real star-shaped exterior error estimate could prove this. All finite Taylor low outputs involve only finitely many base q coefficients by Gaunt selection, but the own-wall error and its outgoing correction must retain the entire field. The estimate is not presently certified in this note. If true, it would place an exact finite degree0/1 root within O(1/a) of the anchor. Increasing N still has no same-K certificate.
