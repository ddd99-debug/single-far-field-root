# A003: exact recurrence, paid uniform linear column, and ALL-root real elimination

Independent AUTHOR result. SAME immutable family SHA256 500d276383560727d92a3054051081084eddebe8529a1b254d09fee9a47c4009. No radius, degree, control, source, symmetry, or normalization change. No claim of Pi2 exclusion follows until the nonlinear L-output is paid. The incoming lead's formal coefficient was independently reproduced; the proof below does not assume it.

## Statement and scope

Put u=1/a, q=j(j+1), lambda=q/(2a), t_j=1/scriptH_j(a), epsilon_j=(-1)^(j+1), and L=H2+5H1+10H0. Define

    p36=36^4+21*36^3+135*36^2+258*36+90=2843730,
    C=e^36*p36/72,
    R=110000*C.

At the already frozen a, for EVERY integer j>=0 with lambda<=36,

    |D L[epsilon_j P_j] - (15/2)e^(-i lambda)
                           (lambda^2+8i lambda-8)/a^2| <= R/a^3,
    |D L[epsilon_j P_j]| <=12000/a^2.                 (A)

Thus (A) covers both the selected j<=J and every degree through 2J needed for f²; it is not restricted to the four chosen columns. The proof explicitly verifies that its new threshold is below the immutable a.

Define the real functional on the ACTUAL scaled low output C2 with norm |u0|+|v0|:

    ell(u0,v0)=60 Re(u0)+15pi Im(u0)+(5pi/2)Re(v0)-20 Im(v0).

Its operator norm is <77. For EVERY z in the complete Z1 of the task,

    Re( L(0)+D L(0) z ) <= -58/a^3.                 (B)

This is a statement about the constant-plus-linear part evaluated at every ACTUAL low-row root, using the complete old remainder in G. It is NOT the assertion Re L(z)<0: quadratic, cubic, quartic and actual whole-wall L correction must still be included. It does not assert uniqueness of Z1, a smooth branch, or a fake near-root.

## Dependencies and normalization

Complete staged old STATEMENT/PROOF/P2/P3/P4 and corrected one-Jacobian mass statement were read. Only their displayed exact physical formulas and paid whole-map bound are used, not their verdicts. A008 is an author-level source identity, independently simplified below. Full original-plane source, FF4 A_l=kF_l/(4pi), all angular modes, real controls and actual own exteriors are unchanged. In this proof D L denotes the true derivative at the undeformed inner sphere with the outer sphere held fixed.

## 1. EXACT neighboring recurrence, avoiding an unproved smooth remainder

Set w=-i scriptH_j'/scriptH_j and v=1+w. The exact recurrences are

    scriptH_(j-1)/scriptH_j=v-i*j*u,
    scriptH_(j+1)/scriptH_j=v+i*(j+1)*u.

Let E_l denote the positive Gaunt average for P_j P_l. Then

    E1(t_s)/t_j=v/D1,        D1=v²+i*v*u+q*u².

For l=2, the three weights are

    Cminus=3j(j-1)/[2(2j+1)(2j-1)],
    Czero=q/[(2j-1)(2j+3)],
    Cplus=3(j+1)(j+2)/[2(2j+1)(2j+3)].

The exact two-step denominators are

    Qplus=1-(2j+3)(j+1)u²+i(2j+3)vu,
    Qminus=1-j(2j-1)u²-i(2j-1)vu.

Algebraically E2(t_s)/t_j=N/D2, where

    D2=1+4ivu+[(4q-3)v²-(4q+3)]u²
           +i(4q-3)vu³+q(4q-3)u4,
    N=1+ivu+q(v²-5/2)u²+iqvu³+q²u4.            (1)

These identities are verified symbolically after clearing denominators by the retained exact rational script, not by testing j values. j=0 and j=1 use the zero weights above; any unused negative-index denominator cancels. The rational formulas remain valid and nonzero at the large a in question. In particular j=0 has v=1 and gives E2=t2 directly.

The ACTUAL signed column is exactly

    D L[epsilon_j P_j]=5 t_j F,
    F=t2*N/D2-3*t1*v/D1+2,
    t1=(1+iu)^-1, t2=(1+3iu-3u²)^-1.           (2)

This identity comes from the complete Gaunt-selected derivative, not an incident-wave cutoff.

## 2. Uniform expansion of w from the finite product, including its derivative

Write A(lambda)=lambda/2+i lambda²/6 and B(lambda)=i lambda-lambda²/2. P3's finite-product proof gives

    scriptH_j=e^(i lambda)(1+A/a)+r, |r|<=C/a².

In that same proof, before replacing q by 2a lambda, the approximate coefficient is (i lambda)^s/s! times [1-S_s/q], S_s=s(s-1)(s+1)/3. Since q is fixed when differentiating in a, multiplying each coefficient by -s/a differentiates it exactly. Weighting the displayed nonnegative remainder polynomial by s therefore gives

    |r'| <= C1/a³,
    C1=e^36*[(36+2)p36+36*p'(36)]/72 <=42 C.

Here p(x)=x4+21x3+135x²+258x+90; x p'(x)<=4p(x). There is no differentiation of an unknown O-term. This follows directly from the actual finite-series remainder and its convergent exponential majorant.

The all-degree positive squared-Hankel identity gives |scriptH_j|>=1. Since |A|<=234, |B|<=684, lambda<=36, division of the exact derivative expansion gives

    |w+lambda*u-B*u²|
       <=[42C+234*684+(36+684)C]u³
       <=1000 C u³.                               (3)

j=0 is exact and satisfies the same bound. This is the only high-band reciprocal-derivative estimate needed; no common unspecified second reciprocal coefficient is imported.

## 3. Paid rational remainder

Let w0=-lambda*u+B*u². Substituting q=2lambda/u in (1), the rational F is regular at u=0. Exact numerator algebra gives

    F(w0,u)=(-12+12i lambda+3lambda²/2)u²+O(u³).   (4)

More generally w0=-lambda*u+eta*u² gives coefficient -12+9i lambda+3lambda²+3eta. The retained exact polynomial computation verifies that the numerator minus this coefficient times u² times the denominator has no u0,u1,u2 terms. This is a full rational identity.

Here are explicit bounds on the remainder in (4). For complex |u|<=1/10000 and real 0<=lambda<=36, |w0|<0.003607, |D1-1|<0.015, |D2-1|<0.001, |N|<1.03, |1+iu|>0.999 and |1+3iu-3u²|>0.999. These follow directly by substituting (1), q=2lambda/u and |B|<=684; the potentially large u term in D2 is 8lambda(v²-1)u. Thus |F(w0,u)|<7 on this disk. Cauchy's coefficient estimate at radius1/10000 yields a tail <=14*10^12*u³ for real u<=1/20000.

For actual real u and the segment between w and w0, a>=1000C implies |w|,|w0|<=37u. On that segment the same denominators stay nonzero. Differentiating (2) as a rational function gives |partial_w F|<10: one can use |N_w|<=146u, |(D2)_w|<=583u, |D2|>=0.99, |N|<=1.03, and

    partial_w(v/D1)=(-v²+2lambda*u)/D1²,

with |D1|>=0.98 and |t1|,|t2|<=1. Consequently (3) adds at most10000C*u³. Since C>10^10, the sum is <=20000C*u³.

Also |t_j-e^-i lambda|<=234u+C*u²<=235u for a>=C, while |-12+12i lambda+1.5lambda²|<=2388. Multiplying (4) by5t_j in (2) proves (A) with R=110000C. For the magnitude use 5*2388+R/a<=11941<12000 once a>=R.

## 4. The new threshold FITS the preexisting immutable a

It suffices that a>=max(20000,R). The freeze has a>pi*8M>128 C_B, with

    C_B=9+3e36[(36e36+1)²+72]>3888e108.

Therefore a>497664e108. Elementary e>8/3 and the retained exact integer comparison prove a>10^50. Elementary e<3 and the retained integer comparison give R<10^27. Thus every threshold above already holds. No radius was selected or enlarged using (A).

The bound lambda<=36 covers j<=2J from the unchanged old degree bound. For the four selected columns, actual lambda_i lie in [0,6] and |lambda_i-lambda_i*|<2/sqrt(a), with lambda_i*=(0,pi/2,pi,3pi/2).

## 5. REAL low-row elimination valid at EVERY root

Let Jinf have the four exact limiting columns from the old proof. Define m_i=Re[(15/2)e^-i lambda_i*(lambda_i*²+8i lambda_i*-8)]. Direct real algebra gives

    m=ell composed with Jinf.

Indeed m=(-60,30pi,60-(15/2)pi²,-90pi). The exact inverse printed in the old proof yields the displayed ell; its norm is max(sqrt(3600+225pi²),sqrt(400+25pi²/4))<77 (e.g. pi<22/7).

Let E be the real row a² Re(D L)-ell composed with J_a. Equation(A), the rounding bound, and the old finite column estimate ||J_a-Jinf||<=Lold/a+56/sqrt(a) give

    ||E||_(real l1 -> real)
      <=delta=(R+77Lold)/a+5992/sqrt(a)<1.           (5)

For transparency the derivative norm of (15/2)e^-iλ(λ²+8iλ-8) on [0,6] is <=840; multiplying by2 gives1680, and1680+77*56=5992. The old C6<125000, K6<32*10^9 and Lold<4*10^11 follow using e<3 in their exact definitions. Together with a>10^50 and R<10^27 these prove (5) with a margin, without using the lead's sharper root enclosure.

At EVERY actual z in Z1, writing R_G=G(z)-G(0)-J_a z,

    J_a z=-G(0)-R_G(z),  |R_G(z)|<=M/a²,
    a³ Re[L(0)+D L z]
       =a³ Re L(0)-ell(aG(0))-ell(a R_G(z))+a E z.  (6)

The output norm is the sum of complex moduli and input is REAL l1 throughout. Equation(6) neither chooses a root nor assumes a derivative bound away from0. Since |z|1<=4/a, |a E z|<=4delta<4; since a>pi*8M and pi>3, |ell(aR_G)|<=77M/a<4.

## 6. Exact source payment

The actual source is G(0)=(0,3pi*a/[(a+i)(b+i)]) and the old exact estimate gives |aG(0)-(0,3pi)|<=132/a. The exact L source is

    L(0)=15pi*N0/[(a+i)(b+i)Q2(a)Q2(b)],
    N0=2i(a+b)(ab-6)-3(a²+b²)-11ab+12,
    Q2(x)=x²+3ix-3.

Let D0 denote this denominator divided by a6. Its modulus is>=1 by |x+i|>=x and |Q2(x)|>=x². For a>=100000, pi<4 gives |D0-1|<=24/a and |N0/a³-4i|<=42/a (expand b=a+pi). Hence

    |a³ L(0)-60i*pi|<=9000/a,
    |a³ Re L(0)-ell(aG(0))+(15/2)pi²|<=20000/a<1.

Inserting this and (5) into (6) gives

    a³ Re[L(0)+D L z] < -(15/2)pi²+1+4+4
                                  < -58,

using pi>3. This proves the narrowly stated (B).

## First open arrow and reproducibility

First unproved arrow for Pi2 exclusion: combine (B) with a full, paid bound or exact coefficient for Re[L(z)-L(0)-D L z] on ALL actual Z1, including the complete quadratic f S(fQ), cubic/quartic terms and physical correction. A bound strictly below58/a³ would suffice. This note supplies no verdict about that nonlinear arrow.

Reproduce all identities with hankel_recurrence_exact.js and its actual log (the caller initializes output=[] and prints it), or clear the denominators shown in(1)-(4). threshold_checks.json retains actual exact integer comparisons. The elementary complex-analytic Cauchy estimate is applied only to an explicit rational function on a proved pole-free disk, not to an unproved shape expansion. No numerical solve, source truncation, optimization, scan, new theorem service, Lean, or descendant was used.

Grade: author-level mathematical derivation; new cold review NOT_PERFORMED; service NOT_SUBMITTED. Finite-state contribution: exact linear-part sign on every actual Pi1 root. Full CB/SC contribution: neither uniqueness nor counterexample, both UNKNOWN.
