# Main03 — direct audit of the author's full finite scalar row

Main read author/FIRST_FORMULA.md in full at12:56UTC. Exposed audit, UNVERIFIED; helper sub38 remains blind to this body. This is a direct comparison with the actual formula, not a review based on a RESULT summary.

## 1. Differential and wall conventions

For m=n+q, D(c C_m+s H_m) has coefficient pair (c'-tau m s,s'+tau m c). Dividing by h_n adds ell to each derivative, exactly the author's T_q. The two output pairs of multiplication by x cos(theta)+y sin(theta) follow separately from the four elementary trig products; the q+1 cosine coefficient is (xc-ys)/2 and q-1 is (xc+ys)/2. Thus the author's M convention and ordered Qhat_a preserve D on every coefficient, including ell,tau, wall functions and forced primitives.

The homogeneous polynomial with offset q is (X^2+Y^2)^((j-q)/2) times C_(n+q) or H_(n+q), with the usual sign for a negative sine frequency. Its Laplacian multiplier is

    (n+j)^2-(n+q)^2=(j-q)(2n+j+q).

The minimal q=2-j gives the strictly positive n-dependent factor2(n+1), including at n2. At zero/negative frequency these are polynomial identities, not discarded sectors.

On wall1 the complex polynomial is (1+iu)^(n+(j+q)/2)(1-iu)^((j-q)/2). Its u^h coefficient is i^h times precisely the finite binomial D_(j,q,h) printed by the author. On wall2 the factor is sigma_n i^q times the SAME expression. Hence the printed U1,U2 signs retain the actual wall2 direction -partial_X; sigma_n cancels before computing E_n. There is one formula across all even n, not independent parity subclasses.

Odd-degree cosine modes vanish at the second ray. Solving its value therefore gives exactly s_(j,j)=-sin(j*pi/2)[U2+sum sin(q*pi/2)p^s]. At even degrees the unfilled H mode is genuine; the lower compatibility is the accepted inhomogeneous row, not a homogeneous approximation. This confirms the five-row prescription.

## 2. Full angular projection

Let r=n+6. For each even frequency m=n+q in G6, all sine terms integrate to zero against sin(r theta) on[0,pi/2]. No m=±r occurs. For a cosine term,

    int sin(r theta)cos(m theta)
      =[1-cos((r+m)pi/2)]/[2(r+m)]
       +[1-cos((r-m)pi/2)]/[2(r-m)].

The nonzero offsets are exactly q=-4,0,4. Their coefficients divided by r are respectively1/[10(n+1)],1/[6(n+3)],1/[2(n+5)]. This verifies equation(8) including n2's m=-2 in the q=-4 sector. The m=0 case is included by the same expression. The raw second-wall sign is plus after division by sigma_n, because sigma_(n+6)=-sigma_n. Therefore

    E_n=U1_6+U2_6+Gc_(6,-4)/[10(n+1)]
                       +Gc_(6,0)/[6(n+3)]+Gc_(6,4)/[2(n+5)]

has raw normalization (n+6)h_n E_n. This agrees with the separate complex-monomial angular projection and with Main01's constant descent. Every W_(n+5) term is inside U1_6,U2_6.

## 3. Sharper denominator audit: d alone suffices

Let A1=n+1,...,A5=n+5. For the real arrays, frequency tracking improves Main02's deliberately coarse common denominator. Listed denominators divide the following products, not just asymptotically:

| row | particular offsets in increasing order | denominator bounds at those offsets | harmonic bound |
|---|---|---|---|
| V2 | 0 | A1 | A1 A2 (from Z_n), while its C part is polynomial |
| V3 | -1,1 | A1, A2 | A1 A2 |
| V4 | -2,0,2 | A1, A1 A2, A1 A2 A3 | A1 A2 A3 |
| V5 | -3,-1,1,3 | A1, A1 A2, A1 A2 A3, A1 A2 A4 | A1 A2 A3 A4 |

Each entry follows by selecting ONLY the source offsets which reach it under Q0–Q_a, then dividing by its exact (j-q)(2n+j+q). Derivatives do not alter n denominators. For example the V4 offset2 source can see the full harmonic V2, which has A1 A2, and its inverse divides by A3; offset0 only sees V2 offset0 and shifted lower rows, so introduces A2 after A1. This avoids a fictitious repeated factor.

In the final bulk projection the selected q=-4,0,4 terms after their angular division have bounds A1, A1 A2 A3, A1 A2 A3 A5. All wall terms are linear in the V_j (though their coefficients are nonlinear in wall geometry), so taking a common denominator only needs the least common multiple, not products between V_j. Thus

    d(n)=A1 A2 A3 A4 A5

clears E_n. Main02's larger D is unnecessary if this table is accepted.

The crude growth estimate V_j=O(n^j) follows by induction: normalized T^2 increases degree by at most2, inverse Laplacian reduces it by1, while a wall shift by j-l contributes at most j-l. The primitive Z_n is O(n^2). Hence E_n=O(n^6), and d E_n is polynomial degree at most11.

At the purely algebraic parameter n=0 every physical polynomial section vanishes. The initial H0 is zero, Z0(0)=0, every inverse denominator remains nonzero, odd ray equations have unique zero solutions, and the even H coordinate has been fixed to zero. Signed-frequency duplicates must be combined for this argument. Therefore E_0=0 and d E_n is divisible by n. This is algebraic continuation of finite formulas, not a new physical origin. Consequently

    d(n)[J7+B_n^(2)] has degree at most10.             (3.1)

This directly substantiates the author's stronger bound. The proposed additional cancellation of A4 is not yet relied on here; it should receive its own full derivative/sign table before use.

## 4. Updated finite H2

Replace Main02's denominator D by d, degree bound21 by10, and use nodes n_l=2+2l for l=0,...,10. With Y_l=d(n_l)[J7+B_(n_l)^(2)], define

    p_j=[t^j] sum_(l=0)^10 Y_l
                        product_(m=0,m!=l)^10 (t-2m)/(2(l-m)).

The SAME finite sign tests on p1,...,p10 give strict monotonicity, or the nonzero constant case gives no root. This needs only eleven finite evaluations of the complete printed scalar formula and a finite linear coefficient transformation. Its validity rests on the all-n proof(3.1), not on agreement at eleven samples. The two actual origins and C invariance are paid by Main01.

For algebraic compatibility only, the flat coefficient test in Main02 gives E_n=n(f17+f27), so d[J7+B2]=d J7 and H2 holds with J7>0. No embedded closed-loop or CB realization is inferred. An actual nonempty geometric exclusion class is not yet exhibited.
