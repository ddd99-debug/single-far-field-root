# B002 — complete quadratic K output, including f S_a(fQ)

AUTHOR_RESEARCH, not a cold review or service verdict. Same immutable family SHA256 `500d276383560727d92a3054051081084eddebe8529a1b254d09fee9a47c4009`. No geometry, radius, degrees, incidence, frequency, control budget or PDE mode is changed.

## Statement and hypotheses

Work in the exact dimensionless coordinates of the old complete proof, with a=n0*pi as frozen, J=max(j_i)<=4 sqrt(a), a>=100000. Let f be the actual REAL signed four-mode height, Z=sum|z_i|<=4/a. Let W2 be the complete second Taylor comparison field, whose sphere trace is

    W2(a)=i f^2 Q+f S_a(fQ),
    S_a P_s=(scriptH_s'/scriptH_s)P_s,
    Q_s=(2s+1)(-1)^s exp(-ia)t_s/a,
    t_s=1/scriptH_s(a).

For any outgoing field W write K[W]=A2[W]+5A1[W]+10A0[W]. Then

    |K[W2]| <= C_Q Z^2/a^2,                                      (Q)

with the following explicit constants (x=exp(36)):

    C=(157985/4)x, D=234, K36=C+2(D+C)^2,
    C_N=468x+38,
    C_S=17532x,
    C_K=30(K36+50000),
    C_Q=C_K+800 C_N+450+30 C_S
       =4816210+(2222279895/2)x+(374388903375/4)x^2.

The additional reciprocal condition a>=2(D+C+1) is satisfied by the frozen a, as proved below. In particular C_Q<10^43, and the quadratic output at Z<=4/a is <16*10^43/a^4. It has no unpaid order-a^-3 coefficient capable of cancelling the proposed linear order-a^-3 signal.

This statement concerns the COMPLETE quadratic Taylor field, not the entire actual moving-wall response. Whole-wall correction and higher Taylor fields are distinct obligations.

## Exact source functional and output polynomial

Write <u,v>=(1/2)integral_-1^1 uv dmu, with no complex conjugation. For a polynomial h define

    L_a(h)=a exp(-ia)<Q,h>=sum_s (-1)^s t_s h_s,

using exp(-2ia)=1. Thus |L_a(h)|<=||h||_coef, where ||h||_coef=sum|h_s| in the Legendre basis, since |scriptH_s|>=1. This is an EXACT functional of the full original plane source; only the test is finite.

The low output of an outgoing field with sphere trace v is

    K[v]=a exp(-ia)<v,T>,
    T=5[t2 P2+3t1 P1+2],       ||T||_coef<=30.                   (1)

Consequently the physical first derivative satisfies

    DK(0)[h]=-L_a(hT).                                         (2)

The Gaunt coefficients are nonnegative and sum to one. Hence coefficient l1 is a multiplication algebra. The radial operator S_a is diagonal and symmetric for the bilinear pairing. These facts justify every transpose below without truncating Q or an outgoing field.

## Elementary one-factor source cancellation

For an integer j with j and its immediate neighbors in lambda_s=s(s+1)/(2a)<=Lambda, the exact finite-product inequality gives

    |t_j-exp(-i lambda_j)|<=E_Lambda/a,
    E_Lambda=exp(Lambda)*Lambda*(Lambda+3)/6.                    (3)

For completeness: in the finite Hankel polynomial the product deviation from one is at most S_q/[j(j+1)], S_q=q(q-1)(q+1)/3. Beyond the finite polynomial the product is zero and the same bound dominates one. Summing S_q lambda^q/q! yields (3), after division by |scriptH_j|>=1. The j=0 endpoint is exact.

By the exact Legendre three-term recurrence,

    L_a((1+mu)P_j)=(-1)^j[t_j-E_(1,j)t].

For the two signed neighbor shifts delta_+=(j+1)/a, delta_-=-j/a, E delta=1/a and E delta^2=2lambda_j/a+1/a^2. The elementary complex exponential second-order remainder therefore gives

    |L_a((1+mu)P_j)| <= [2E_Lambda+Lambda+2]/a.                (4)

For arbitrary polynomial h in the same degree range this gives

    |L_a((1+mu)h)| <= C_N ||h||_coef/a,                        (5)

at Lambda=36. Endpoints j=0,1 are included. Every test below has degree at most 2J+2; its immediate neighbors satisfy lambda<36 since a>=100000. No unproved smoothness of a degree-indexed remainder is used here.

## Exact DtN remainder

Let L=-Delta_(S2)/2, so LP_s=c_s P_s with c_s=s(s+1)/2. The complete outgoing DtN decomposition is

    S_a=-iL/a^2+R_a,
    |(R_a)_s| <= C_S/a^2    when lambda_s<=36.                 (6)

Here is a direct proof, which retains the imaginary outgoing part. At fixed s, a*scriptH_s' is the negative of the finite coefficient sum weighted by q. Subtract the corresponding infinite exponential identity. The same product defect as in (3) gives

    |scriptH_s'+i lambda_s scriptH_s/a|
      <= exp(lambda_s)(2lambda_s^3+9lambda_s^2+6lambda_s)/(6a^2).

Indeed sum(q+lambda)S_q lambda^q/q!=exp(lambda)(2lambda^4+9lambda^3+6lambda^2)/3. Divide by 2a^2 lambda, then by |scriptH_s|>=1. This proves (6), including s=0 directly. It is a bound only on the finite reverse test band; the forward field remains infinite.

## Paid a^-2 first-derivative gain for arbitrary test polynomials

For all j<=2J,

    |DK(0)[P_j]| <= C_K/a^2.                                  (7)

This bound needs only the first-order reciprocal expansion with controlled a^-2 remainder, not a second-order common smooth remainder. Old P3, with Lambda=36 and a>=2(D+C+1), gives

    t_s=exp(-i lambda_s)[1-A(lambda_s)/a+e_s],
    |e_s|<=K36/a^2,  A(lambda)=lambda/2+i lambda^2/6.

Let c=l(l+1)/2 for l=0,1,2. Exact Gaunt moments for l=2 are

    E delta=3/a,
    E delta^2=6lambda/a+9/a^2,
    E delta^3=48lambda/a^2+27/a^3,
    E delta^4=48lambda^2/a^2+246lambda/a^3+81/a^4.

For l=1 use the four moments printed in old P3. Taylor expansion of exp(-i delta) through degree three, retaining its signed third moment, gives uniformly

    |E exp(-i delta)-[1-c(i+lambda)/a]|<=10000/a^2.

For F(delta)=exp(-i delta)A(lambda+delta), bounds |A|<=234, |A'|<=25/2, |A''|=1/3 on [0,36] give

    |E F-A(lambda)|
       <=(493/2)*3/a+(778/3)*(6*36+9)/(2a)
       <30000/a.

All connecting neighbor intervals remain in [0,36]. Thus

    E_(l,j)t=exp(-i lambda)[1-(A+c(i+lambda))/a]+error,
    |error|<=(K36+40000)/a^2.

The exact low denominators give |t_l-(1-ic/a)|<=15/a^2, l<=2. Multiplication now yields

    t_l E_(l,j)t=exp(-i lambda)[1-(A+c(2i+lambda))/a]+error,
    |error|<=(K36+50000)/a^2.

In DK[epsilon_j P_j]=5[t2 E2t-3t1 E1t+2t_j], both displayed terms cancel. The sum of absolute weights is 30, proving (7). By coefficient linearity,

    |DK(0)[h]| <= C_K ||h||_coef/a^2,  deg h<=2J.             (8)

The exact Gaunt moments through order six were independently computed with rational arithmetic in exact_quadratic_algebra.js; the saved return gives ascending coefficients in c_j. No floating scattering calculation is involved.

## The full quadratic S term

From (1), diagonal transposition gives exactly

    K[f S_a(fQ)]=L_a(f S_a(fT)).                              (9)

Set T0=(15/2)(1+mu)^2 and deltaT=T-T0. The exact low Hankel denominators give

    ||deltaT||_coef<=45/a.                                   (10)

Using L=-[(1-mu^2)d^2/dmu^2-2mu d/dmu]/2, direct differentiation gives

 f L(fT0)=(15/2){(1+mu)^2[f Lf-2(1-mu)ff']
                          +f^2(1+mu)(3mu-1)}.                (11)

This is where the backward-pole zero is used with the ACTUAL source. The derivative expansion of P_j' has nonnegative Legendre coefficients summing to c_j, so ||f'||_coef<=c_J Z. Also ||Lf||_coef<=c_J Z. At the frozen a, c_J<=9a and c_(J+2)<=10a. Factoring ONE (1+mu) from (11), the remaining polynomial has coefficient norm at most

    (15/2)[2(9a+36a)+4] Z^2 <=800a Z^2.

Equation (5) therefore gives

    |L_a(f L(fT0))|<=800 C_N Z^2.

For the small low-polynomial correction, no cancellation is needed:

    ||f L(f deltaT)||_coef<=Z*(10a)*Z*(45/a)=450 Z^2.

Finally (6), ||T||<=30, and exact reverse transposition bound the R_a contribution by 30 C_S Z^2/a^2. Together,

    |K[f S_a(fQ)]|
      <=(800C_N+450+30C_S) Z^2/a^2.                           (12)

The other complete quadratic summand satisfies K[i f^2Q]=-i DK(0)[f^2], bounded by C_K Z^2/a^2 using (8). Adding proves (Q).

## Frozen finite-radius payment

The old frozen C_B=9+3x[(36x+1)^2+72]=9+219x+216x^2+3888x^3. The exact rational polynomial for C_Q above obeys

    C_Q<2*10^11 x^2, x>=1.

Since x=exp(36)>2^36 and 3888*2^36=267181325549568>2*10^13, C_Q<C_B/100. These integer comparisons are saved with the actual algebra return.

For an absolute bound use 8/3<e<11/4 (the upper follows by summing through degree three and bounding the factorial tail by a geometric series). Exact integer exponent comparisons give C_Q<10^43. The frozen definition gives a>128*pi*C_B>384*3888*(8/3)^108>10^50. Therefore the new reciprocal threshold 2(235+(157985/4)e^36) is far below the ALREADY frozen a; it does not select a new radius. These comparisons are checkable using integer powers only.

## Dependencies, scope and first open arrow

Dependencies: old full P2/P3/P4 and PROOF for the physical source, complete Taylor field and exact finite-product/Gaunt identities; the correct single-Jacobian mass clarification remains the continuity convention. This note derives the new l=2 reverse paths and cancellations explicitly. Source and output conventions are unchanged, and both poles are included by polynomial spherical identities.

The full quadratic coefficient cannot cancel an order-a^-3 leading term on Z<=4/a under this bound. This does not establish that the actual linear coefficient has the proposed sign, nor that cubic/quartic/whole-wall terms and all-root substitution are paid. First open arrow for a separation theorem after this note: combine a FROZEN-a controlled signed linear expansion with the remaining complete physical terms to obtain a strictly positive lower bound on all Z1. No verdict on Z2 follows from this note alone.

Reproduce (11) by direct differentiation; (3),(6) by the displayed exponential sums; (7) by exact neighbor moments; finite comparisons by integer arithmetic. No numerical continuation, geometry scan, service call or external retrieval was used.
