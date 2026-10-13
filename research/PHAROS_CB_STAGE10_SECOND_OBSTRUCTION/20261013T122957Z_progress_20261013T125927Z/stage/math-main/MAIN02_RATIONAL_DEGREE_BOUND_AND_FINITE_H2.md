# Main02 — a finite denominator bound and a non-tautological H2

Main derivation, Stage10. UNVERIFIED; requires comparison against the integration author's complete row. This note supplies a concrete all-degree consumer, not an assumed sign of the unknown lower load.

## 1. Remove the origin exponential without deleting the forced state

Put A=h_n and ell=A'/A=ell0-(n+1)delta/tau. Define the geometry-only primitives, all based at the accepted origin0,

    U0(s)=int_0^s (w/tau)(d1-d2+B),
    UL(s)=int_0^s (w/tau)Lcal,
    US(s)=int_0^s (w/tau)S_der,
    UR(s)=int_0^s (w/tau)R.

On D0 all four primitives are periodic: U0(L)=J5+Z=0, UR(L)=Knew/4=0, and UL,US are primitives of the accepted exact weighted derivatives. The exact accepted solution becomes

    z_n(C)/A = w^(-1)[C
      - n(n+3)/(n+2) U0
      - n^2(n+3)/(n+2) UL
      - n/(n+2) US
      - 2n/((n+1)(n+2)) UR].                    (2.1)

Thus its dependence on n is rational; no exp(n psi) remains. All s derivatives of these primitives remain in the finite state. Only AFTER Main01's complete difference proof may C=0 be selected as a representative for calculating the period. Formula(2.1) with C=0 is not the zero particular solution.

## 2. Fixed-width complex representation and denominator accounting

For this estimate only, use zeta=X+iY and zbar=X-iY as polynomial variables. Represent each normalized section P_j=W_(n+j)/A by the SUM of two tagged finite bands

    c_(u,v)(n,s) zeta^(n+u) zbar^v,
    d_(u,v)(n,s) zeta^v zbar^(n+u),  u,v>=0, u+v=j.

Tags are bookkeeping. Coincident monomials at n=2 or4 are ADDED; they are not independent modes and are never deleted. Multiplication by rho,beta,D beta only increases u,v. On either band the normalized D is

    partial_s+ell - i tau(p-q),

whose n dependence is affine. Q_a raises degree a and increases a coefficient's numerator degree in n by at most2. It introduces no n denominator. The polynomial right inverse

    I(zeta^p zbar^q)=zeta^(p+1)zbar^(q+1)/[4(p+1)(q+1)]

in a row through n+6 divides by a positive fixed integer and one of n+1,...,n+5. This remains true for tagged coincident terms; no n-2 factor occurs.

Let d(n)=(n+1)(n+2)(n+3)(n+4)(n+5). Replacing a division by n+r with multiplication by d/(n+r) increases the numerator degree by4 and the power of d in the denominator by1.

For a source monomial, the exact even-degree angular integral is

    P_r(zeta^p zbar^q)=r/[2(p+1)(q+1)] if p,q even,
                         0 if p,q odd,

where p+q=r-2 and r is even. Its imaginary sine component integrates to zero. This follows directly by writing sin(r theta)exp(i(p-q)theta), with r±(p-q)=2(p+1),2(q+1). There is no angular zero-mode exception. After cancelling the common r=n+6 in the raw residual, projection has the same one-factor denominator accounting as I.

## 3. Wall substitution degree and absence of a mod4 split

For each section of offset l, extracting the wall coefficient at offset j uses at most j-l substitutions of a term beginning at t^2. The binomial coefficient in an exponent n+u is polynomial in n of degree at most j-l. All exact wall coefficients through7 are retained in this extraction.

At wall2 zeta=i(t+i f2), zbar=-i(t-i f2). Every tagged monomial has the common factor sigma_n=(-1)^(n/2), times an offset-dependent power of i. The odd-degree ray solver divides by sigma_n times ±1; this common factor cancels. At even degrees the raw residual includes sigma_(n+j)=sigma_n(-1)^(j/2), so it also cancels the common wall2 factor. Accordingly the normalized coefficients and final scalar form ONE rational function of n across all positive even n, not separate n mod4 formulas. This cancellation must be checked in the concrete row implementation but uses no assumed wall symmetry.

## 4. Conservative degree table

Use the canonical complex inverse I, fix the first ray by the C harmonic, and retain the even H harmonic as z_n at j2 and y_n at j4. The latter is set to zero ONLY when defining the load; its complete contribution is retained separately as L_(n+4)y_n. Formula(2.1) is used for z_n. The following bounds follow by the just-proved operations; they need not be sharp:

| section | denominator | numerator degree at most |
|---|---|---|
| P0 | 1 | 0 |
| P1 | 1 | 1 |
| P2 including z_n/A | d | 7 |
| P3, including the whole z response | d | 8 |
| P4 particular | d^2 | 14 |
| P5 | d^2 | 15 |

For P2 the normalized second-order transport has degree2 before division by n+1; the C coefficient has degree2; (2.1) has numerator degree at most7 over d. For P3 the inverse-PDE term has numerator degree at most7 over d, and shifting P2 by one wall degree gives8. For P4 the dominant inverse-PDE bound is P2:7+2+4=13 over d^2; boundary correction from P3 gives8+1+5=14. For P5 the inverse of Q0P3 gives8+2+4=14 over d^2, and the boundary shift of P4 gives14+1=15. Lower sections in each row obey no worse bound because their extra wall shifts or denominator clearing give the same or smaller totals.

Now divide the raw residual by n(n+6)A. The bulk part Q0P4 before angular projection has numerator degree at most16 over d^2. After cancelling its n+6 projection factor and adding one d denominator it has numerator degree at most20 over d^3. The wall part from P5 has degree at most16 over d^2, hence21 over d^3. Division by n gives the common positive denominator

    D(n)=n*d(n)^3,      deg D=16.                     (4.1)

Therefore the COMPLETE normalized density G_n=R_n^(2)/(n(n+6)A), including seventh-wall terms, has numerator degree at most21 over D(n). Its period weight w^2/tau is independent of n. If the explicit full construction in the author's proof is confirmed, then

    P(n)=D(n)[J7+B_n^(2)]                            (4.2)

is a real polynomial of degree at most21. This argument does NOT infer a polynomial from sampled values. It derives a uniform degree bound before any interpolation. All bounds survive exact small-n coincidences because the tagged polynomial identity is valid after addition.

## 5. A finite, explicit geometric coefficient test

Evaluate the COMPLETE finite formula, not an unspecified remainder, at n_l=2+2l, l=0,...,21. Put Y_l=D(n_l)[J7+B_(n_l)^(2)]. Define

    p_j=[t^j] sum_(l=0)^21 Y_l
                  product_(m=0,m!=l)^21 (t-2m)/(2(l-m)),
                       j=0,...,21.                 (5.1)

All quantities use only a fixed finite list of original wall/frame functions, their derivatives and the periodic geometry primitives(2.1). No unknown physical U occurs. Given(4.2), Lagrange interpolation proves exactly P(2+t)=sum p_j t^j. Formula(5.1), together with the FULL finite B formula, is an explicit finite coefficient prescription, not a zero-count definition.

A sufficient H2 is either

    (i) all p_j for j>=1 are >=0 and at least one is >0; or
    (ii) all p_j for j>=1 are <=0 and at least one is <0; or
    (iii) all p_j for j>=1 vanish and p0!=0.

In(i)/(ii) P is strictly monotone on[2,infinity): each positive power of t is strictly increasing for t>=0 and at least one nonconstant coefficient has the indicated strict sign. In(iii) P has no roots. Since D(n)>0 for positive n, there is at most one positive even root of J7+B_n^(2). Main01 then gives the original-pair contradiction from its two distinct actual origins. No sign of p0 is required in(i)/(ii).

## 6. D0 compatibility: levels must remain separate

The seventh-wall sum changes J7 but neither D0 nor the lower load. At the level of independent periodic coefficient data there is a simple consistency test: take x=y=0, tau a nonzero constant, every wall coefficient through6 zero, and f17+f27 a positive constant of the same sign as tau. Then delta=B=R=0, D0 holds, all lower normalized sections are radial multiples of H_n and contribute zero to the second compatibility, so B_n^(2)=0. J7>0 and P(n)=J7 D(n); every coefficient of D(2+t) is positive, and H2(i) holds.

This checks algebraic compatibility ONLY. A straight curve cannot be an embedded closed curve with this constant frame data. This example is explicitly NOT a closed-loop geometry, CB obstacle pair, physical field, counterpair or realizability search. It does not establish nonempty geometric/physical coverage. H2 on actual original geometries is a meaningful conditional implication if the full row and degree table survive review, but actual nonemptiness/genericity/density remains UNKNOWN. No expansion to arbitrary D0 or general X/CB/SC is claimed.
