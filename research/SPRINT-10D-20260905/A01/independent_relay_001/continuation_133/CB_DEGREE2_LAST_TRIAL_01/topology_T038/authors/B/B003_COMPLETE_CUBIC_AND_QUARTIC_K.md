# B003 — complete cubic cancellation and fourth-order K budget

AUTHOR_RESEARCH, not a nonauthor review. Same frozen family/hash as B002. No new geometric or source parameter. Complete field coefficients below retain all source degrees and all outgoing modes. This note extends the B002 quadratic payment; it is not a whole actual Pi2 theorem.

## Statement and constants

At the frozen a>10^50, let Z=|z|1<=4/a and W_m be the exact complete sphere Taylor comparison fields of old P2. Then

    |K[W3]| <= C_3 Z^3/a,
    |K[W4]| <=30 R4 Z^4,
    C_3=(2/3)(15N80+45)+11000 <10^40,
    N80=2 exp(80)*80*83/6+82,
    R4=8*48^4.

Thus both are O(a^-4) with explicit constants at the already frozen a. Their combined bound is

    (64 C_3+7680 R4)/a^4.

Dependencies: B002 for the exact source functional, coefficient algebra, one-factor source cancellation and S expansion; old full P2 for the exact sphere Taylor recursions and outgoing radial ODE. No old verdict is a premise.

## Exact cubic trace identity

Use L=-Delta_(S2)/2, T_a=i-1/a+S_a and the exact full sphere identities

    partial_r^2 W=(-1-2T_a/a+2L/a^2)W(a)  for outgoing W,
    partial_r^3 U0=[-1+(2L+6)/a^2]Q.

The Taylor traces W1=-fQ and W2=i f^2Q+f S_a(fQ) give

    W3=-f T_a W2-(f^2/2)partial_r^2 W1-(f^3/6)partial_r^3 U0.

Substitution, retaining the order of multiplication and diagonal operators, yields the EXACT identity

 W3(a)=(2/3)f^3Q
        -i f^2 S_a(fQ)-i f S_a(f^2Q)
        -f S_a(f S_a(fQ))
        +(f^2/a^2)L(fQ)-(f^3/(3a^2))LQ.                       (1)

For clarity, the apparent i f^3Q/a terms cancel between -f T_a(i f^2Q) and the -2T_a/a part of partial_r^2 W1. The f^2 S_a(fQ)/a terms also cancel. The f^3Q/a^2 term from that outgoing second derivative cancels the +6 part of partial_r^3 U0. None of these operations discards the imaginary outgoing multiplier.

## All reverse bands and the full source

Transpose each low-output test using the bilinear functional of B002. A cubic term gives a finite test of degree at most 3J+2, even though its forward Q and field have all modes. Since J<=4sqrt(a), a>=100000, every test spectral parameter obeys

    c_s/a<=((12sqrt(a)+2)(12sqrt(a)+3))/(2a)<80.

For the one-factor cancellation of the leading f^3 term, the additional immediate neighbor is still below 80. Consequently the estimates below are valid uniformly on all four controls, not only their leading Newton values.

## Leading cubic source term

Write T=T0+deltaT, T0=(15/2)(1+mu)^2, ||deltaT||_coef<=45/a. B002's one-factor cancellation at Lambda=80 gives for deg h<=3J

    |DK(0)[h]|=|L_a(hT)|
       <=[(15/2)*2*N80+45] ||h||_coef/a
       =(15N80+45)||h||_coef/a.                              (2)

This weaker a^-1 gain suffices for the cubic term; it avoids importing an unnecessarily enormous second-order reciprocal constant on the wider band. The first summand in (1) therefore has K output bounded by (2/3)(15N80+45)Z^3/a.

## Remaining five terms

The exact B002 finite-polynomial argument gives on this reverse band

    |S_s+i c_s/a^2|<=S80/a^2,
    S80=exp(80)(2*80^3+9*80^2+6*80)/6.

The frozen a is larger than S80 (indeed S80<10^41). Thus |S_s|<=81/a, while |L_s|<=80a. Coefficient multiplication is contractive up to each height factor Z, and ||T||_coef<=30. Transposition against the COMPLETE Q therefore gives respectively for the remaining terms of (1):

    30*81 Z^3/a,
    30*81 Z^3/a,
    30*81^2 Z^3/a^2,
    30*80 Z^3/a,
    (30*80/3) Z^3/a.

Since a>=81, the sum is <=10490 Z^3/a<11000 Z^3/a. This proves the cubic claim. These are estimates of exact polynomial tests of the actual full source; no replacement loading or finite PDE is used.

## Fourth order

Repeat the exact old P2 reverse-path proof for final l=2 as well as l=0,1. There are at most four height factors, and all reverse degrees are <=2+4J. At a>=100000, 1+s/a<6 throughout this band, so the same safe radial multiplier bounds 48^q q! apply, including the explicit total-sphere derivatives relative to Q. Positive Gaunt coefficients, detailed balance and |Q_s|/(2s+1)<=1/a give

    |A_l[W4]|<=(2l+1)R4 Z^4, l=0,1,2.

Hence the K sum has coefficient 5+5*3+10*1=30. The use of final l=2 is explicitly paid by the band 2+4J; the complete forward field is unchanged.

## Frozen-a arithmetic and scope

The elementary bounds 8/3<e<11/4 prove S80<10^41 and C_3<10^40 by exact integer exponent comparison. B002 derives a>10^50 from the frozen OLD constants, not from these new estimates. Therefore every new threshold in this note fits that same a.

Together with B002, the nonlinear Taylor polynomial beyond degree one satisfies

 |K[W2]+K[W3]+K[W4]|
    <=[16 C_Q+64 C_3+7680 R4]/a^4.                             (3)

This has no order-a^-3 nonlinear leading coefficient on the full parameter ball. It does not bound the actual whole-wall correction by itself; that is a separate full physical estimate. It does not establish the sign or uniform remainder in the linear source-centered expression or all-Z1 substitution. Those remain the carrying interfaces for a complete separation theorem. No claim of full-CB or SC uniqueness, full farfield equality or finite Pi2 feasibility is made.

Reproducibility: substitute the four exact sphere identities into the Taylor recursion and retain operator order to verify (1); transpose each displayed term; reproduce finite comparisons using the saved exact arithmetic script/return B004. No numerical scattering, optimization, continuation, large degree enumeration, external search or service was used.
