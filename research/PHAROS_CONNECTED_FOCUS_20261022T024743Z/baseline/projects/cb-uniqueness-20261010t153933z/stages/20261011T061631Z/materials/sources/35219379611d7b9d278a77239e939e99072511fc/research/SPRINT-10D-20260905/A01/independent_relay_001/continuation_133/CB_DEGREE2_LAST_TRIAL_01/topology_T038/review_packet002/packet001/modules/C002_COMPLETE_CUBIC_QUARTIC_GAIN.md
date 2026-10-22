# C002 — complete cubic gain and quartic payment at the frozen radius

AUTHOR_RESEARCH. Same immutable family SHA256 500d276383560727d92a3054051081084eddebe8529a1b254d09fee9a47c4009. This is an analytical estimate for the actual full Taylor comparison, not a Pi2 verdict. No extra Taylor field, geometry parameter, radius choice, model role or service call.

## Statement

Let f be the actual signed four-mode height, Z=sum|z_i|<=4/a, and let u_m, m=1,...,4, be the complete outgoing Taylor fields of old P2, without factorials. Denote by K_m the normalized output A2(u_m)+5A1(u_m)+10A0(u_m). Then at the SAME frozen a,

    |K_3| <= 40000 exp(80) Z^3/a,
    |K_4| <= 30 R4 Z^4,    R4=8*48^4=42467328.               (1)

In particular,

    a^3 |K_3| < 10^-8,
    a^3 |K_4| < 15/(28pi).                                  (2)

Together with C001's exact current-wall correction e,

    a^3 |K_3+K_4+K(e)| < 10^-8+51/(56pi) < 1/3.             (3)

The bounds hold on the WHOLE frozen parameter ball, hence on every component and boundary point of Z1. They need no uniqueness or root selection. They concern cubic, quartic and correction contributions ONLY; quadratic and linear/root/anchor contributions are separate obligations.

## Full source, outgoing multipliers, exact reverse paths

Use dimensionless frequency one and the original coefficient-one plane. Let

    Q_s=-(2s+1)i^(s+1)/(a^2 h_s(a)),
    Q=sum_{s>=0}Q_s P_s,
    scriptH_s(a)=sum_{r=0}^s (s+r)!/[r!(s-r)!] (i/(2a))^r,
    t_s=1/scriptH_s,
    T_s=h_s'(a)/h_s(a)=i-1/a+S_s,
    S_s=scriptH_s'(a)/scriptH_s(a),
    L_s=s(s+1),    L=-Delta_S2.

The exact positive Hankel squared-polynomial identity in P4 gives

    |scriptH_s|>=1,    |Q_s|/(2s+1)<=1/a                    (4)

for EVERY s. The low outgoing transfer has modulus

    |(-i)^(l+1)/h_l(a)|=a|t_l|<=a.                         (5)

For a word with m copies of the multiplier f, transposing a fixed output l across the real Legendre pairing only reaches indices s<=l+mJ. This is exact Gaunt triangle support; the original fields and Q remain infinite series. Nonnegative Gaunt coefficients sum to one, and detailed balance gives

    |(f v)_l|/(2l+1) <= Z sup_s |v_s|/(2s+1).

To see the latter, write C_{i s}^l/(2l+1)=C_{i l}^s/(2s+1) and sum the positive C_{i l}^s over s. For a diagonal multiplier only its values on the finite REVERSE path are bounded. Thus a word with total m heights and diagonal bounds d_1,...,d_r contributes at most

    (2l+1) Z^m product d_j                                (6)

to A_l after (4) and (5). This estimate acts on the complete source, not a finite PDE surrogate. For the combination K the sum of the three output weights is 5+15+10=30.

For cubic terms l<=2 and J<=4sqrt(a), every path has

    s<=2+3J<=2+12sqrt(a),
    lambda_s=s(s+1)/(2a)<=72+30/sqrt(a)+3/a<80

because a>=100000. Direct differentiation of the finite Hankel polynomial and |scriptH_s|>=1 give

    |S_s| <= lambda_s exp(lambda_s)/a <= W/a,
    W=80 exp(80),       |L_s|<=160 a.                       (7)

The s=0 endpoint is exact S0=0. No real-part-only DtN was substituted: its outgoing i term is retained in the calculation below.

## An elementary first-order K gain on the entire cubic height band

This section proves the modest O(1/a) gain needed by the leading cubic term; it does not assume a second-order reciprocal expansion.

For 0<=lambda_j=j(j+1)/(2a)<=Lambda and every allowed neighbor, the elementary finite-product estimate is

    |t_j-exp(-i lambda_j)|<=E/a,
    E=exp(Lambda)*Lambda*(Lambda+3)/6.                      (8)

Proof: for j>=1 the exact coefficient product is
prod_{r=0}^{m-1}(1-r(r+1)/[j(j+1)]). Up to m=j its difference from one is bounded by the sum m(m-1)(m+1)/(3j(j+1)); for m>j the coefficient is zero and that sum is >=1. Sum the resulting absolute exponential series. It equals exp(lambda_j)*lambda_j*(lambda_j+3)/(6a). Finally divide by |scriptH_j|>=1. The j=0 identity is exact. Thus (8) does not presume a smooth unknown remainder or an extra lower threshold.

Let E_l denote the Gaunt average in P_j P_l. The exact physical first derivative is

    D K[P_j]=-5(-1)^j B_j,
    B_j=t2 E2(t_s)-3t1 E1(t_s)+2t_j.                        (9)

Here K refers to inner A2+5A1+10A0; the fixed outer contributes zero to the derivative. Formula (9) follows directly from the full source (4), the outgoing transfer (5), parity, and detailed balance. This is the same actual derivative as in the task.

The first two exact central moments, c_j=j(j+1)/2, are

    E1(c_s-c_j)=1,       E1(c_s-c_j)^2=1+2c_j,
    E2(c_s-c_j)=3,       E2(c_s-c_j)^2=9+6c_j.              (10)

They follow from the two coefficients j/(2j+1),(j+1)/(2j+1) for l=1 and, for l=2,

    C_{j2}^{j-2}=3j(j-1)/[2(2j+1)(2j-1)],
    C_{j2}^{j}=j(j+1)/[(2j-1)(2j+3)],
    C_{j2}^{j+2}=3(j+1)(j+2)/[2(2j+1)(2j+3)],

with negative-index terms absent. These formulas include the endpoints j=0,1. Substitution yields (10), retaining signed first moments.

Use |exp(-i delta)-1+i delta|<=delta^2/2, (8), and (10). At a>=1,

    |E1(t_s)-t_j| <= [2E+Lambda+3/2]/a,
    |E2(t_s)-t_j| <= [2E+3Lambda+15/2]/a.                   (11)

Also |t1-1|<=1/a, |t2-1|<=6/a, and |t_s|<=1. Writing (9) as differences from t_j gives

    |D K[P_j]| <= C_D/a,
    C_D=40E+30Lambda+105.                                 (12)

This holds for every height degree j<=3J with Lambda=80, because the neighbors are <=3J+2. Since f^3 has degree<=3J and coefficient l1 norm<=Z^3 by positive Gaunt multiplication,

    |D K[f^3]| <= C_D Z^3/a.                              (13)

## Exact complete cubic trace; curvature terms cancel algebraically

Write b_m=u_m(a). The old complete recurrence is

    b_m=-sum_{q=1}^m f^q/q! partial_r^q u_{m-q}(a),
    u0=U0,   partial_r U0=Q,
    partial_r^2 U0=-2Q/a,
    partial_r^3 U0=(-1+(L+6)/a^2)Q.

For any outgoing field, its second radial derivative at a is

    D2=-2T/a-1+L/a^2.

Hence b1=-fQ, b2=fT(fQ)+f^2Q/a and

    b3=-fT b2 -(f^2/2)D2 b1 -(f^3/6)(-1+(L+6)/a^2)Q.

Substitute T=i-1/a+S, preserving the order of S,L and f. Collecting terms gives the EXACT identity

    b3=(2/3)f^3Q
       -i[f^2 S(fQ)+f S(f^2Q)]
       -f S(f S(fQ))
       +f^2 L(fQ)/(2a^2)-f^3 LQ/(6a^2).                 (14)

In particular, all scalar curvature terms cancel, including the apparent pure a^-2 f^3Q term. No commutation of S or L with f is allowed or used. The source angular derivative LQ and the noncommuting L(fQ) both remain. The tiny exact noncommutative check is retained as check_cubic_identity.js and CUBIC_IDENTITY_ACTUAL_RETURN.json; it compares six times both sides using integer arithmetic and returns an empty difference. Its purpose is algebra verification, not PDE certification.

The first term in (14) has output -(2/3)D K[f^3], paid by (13). The two one-S terms cost at most 60W Z^3/a by (6). The double-S term costs at most 30W^2 Z^3/a^2. The two L terms together cost at most 40Lambda Z^3/a by (6)-(7).

The frozen a satisfies a>W, as proved below. Therefore

    |K3| <= [(2/3)C_D+90W+40Lambda] Z^3/a
          <= 40000 exp(80) Z^3/a.                         (15)

For Lambda=80 the bracket is exactly

    (330400/9) exp(80)+4870 <40000 exp(80).

This gives the complete cubic gain while retaining every physical source coefficient and the outgoing imaginary DtN.

## Complete quartic recurrence and its fixed-output bound

For l<=2, m<=4, the largest reverse path is 2+4J. On it 1+s/a<6. The exact radial ODE bound from P2,

    |partial_r^q h_s(a)/h_s(a)|<=8^q q!(1+s/a)^q,

is therefore bounded by 48^q q!. The four full source derivatives divided by Q are

    1, -2/a, -1+(L+6)/a^2, 4/a-(8L+24)/a^3,

and obey the same conservative bound for q=1,...,4 on these paths. Transposing each term of the COMPLETE recurrence, using (4)-(6), gives

    |A_l(u_m)| <= (2l+1) R_m Z^m,
    R0=1,    R_m=sum_{q=1}^m 48^q R_{m-q}=2^(m-1)48^m.

The input plane and u_m still contain all degrees. Only the exact scalar output functional has finite reverse support. For m=4 the combination norm costs 30 R4 Z^4. This proves the second bound in (1), without invoking any flat outgoing approximation for the quartic field.

## Every new constant is paid by the immutable freeze

No symbolic sufficiently-large a is substituted. The freeze gives

    a=pi(ceil(T)+1)>8pi M,
    M>=16 C2,    C2>=3 exp(36)*(36 exp(36))^2=3888 exp(108),
    M>=1792 R4,    M>=1024000 C_*.

In particular

    a>497664 pi exp(108)>80 exp(80)=W.

Using Z<=4/a, (15) yields

    a^3 |K3| < 2560000/[497664 pi exp(28)]
               < 2560000/[497664*3*2^28] <10^-8.            (16)

Only pi>3 and exp(1)>2 are used in the last rational check. The retained exact return records denominator400771988324352.

Likewise

    a^3 |K4| <=7680 R4/a <7680/(14336pi)=15/(28pi).         (17)

C001 gives a^3|K(e)|<3/(8pi). Summing (16)-(17) gives (3), since pi>3 already implies 51/(56pi)+10^-8<1/3. Thus the fourth-order comparison is enough for the cubic/quartic/current-wall part; no fifth field is necessary for this interface.

## Scope, dependencies, first unsupported arrow

Theorem truth claimed here is ONLY (1)-(3) for the stated complete Taylor fields and actual outgoing correction. Author grade only; no independent review or verification-service acceptance is claimed. Full CB and SC remain unresolved. The proof depends on the complete P2 source/collar/graph trace construction and P4 outgoing inequality, re-used with the exactly stated source, normalization and geometry. It does not import an old verdict as a premise.

The first remaining arrow for a finite-family separation is the complete joint anchor+linear+quadratic estimate on ALL Z1; (3) provides the cubic/quartic/tail budget for that separate integration. No Pi2 existence or infeasibility follows from this file alone. No new construction trial is recommended.
