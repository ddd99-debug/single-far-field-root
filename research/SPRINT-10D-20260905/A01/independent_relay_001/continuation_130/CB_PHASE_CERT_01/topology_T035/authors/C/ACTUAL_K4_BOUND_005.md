# C005: an explicit actual quartic bound before low-mode phase integration

AUTHOR_RESEARCH. This supplements C004: the signed coefficient calculation remains unpaid, but a conservative NUMERICAL K4 can already be paid using the actual unitary radial relation and B's explicit high-mode denominator. No sign or near-root is claimed.

## Statement

For the same two actual J034/v1 responses, original p=exp(i y3), project convention s=exp(ir)F/(4pi r),

    K4=int_S2 theta1^4 |F1 F2| < 1000000000.

The number is conservative. Its purpose is to replace an unknown quartic constant by a concrete one, using actual full-response bounds. The sharper coefficient-based C004 interface should be used when the low-mode coefficient enclosures are integrated.

## Low modes: no radial division estimate is needed for this upper norm

Use the complete real unit-L2 spheroidal eigenfunctions S_n and their positive endpoints s_n=S_n(1). M002 and T025 give the actual identity

    f_jn=4pi i s_n [1-(-1)^n conj(H_n(a_j))/H_n(a_j)].

Since the quotient has modulus one,

    |f_jn|<=8pi s_n.

This estimates a norm only and carries no cross-response phase information. To bound s_n explicitly, let L e_l=l(l+1)e_l. The endpoint graph-norm bound follows from

    sum_(l>=0) (2l+1)/(2(1+l(l+1))^2)<=1.

The l=0 term is1/2; for l>=1 use (1+l(l+1))^2>=l^2(l+1)^2 and telescope (2l+1)/(l^2(l+1)^2)=1/l^2-1/(l+1)^2. Thus |v(1)|<=||(1+L)v||. Since (L+4mu^2)S_n=lambda_n S_n and ||S_n||=1,

    s_n<=lambda_n+5<=n(n+1)+9.

The smooth complete endpoint expansion justifies this evaluation. This is the same elementary endpoint functional used in A's fully read ANGULAR_CERTIFICATE_PROOF.md; no finite A eigenpair needs to be substituted. Therefore the complete n=0,...,17 head norm satisfies

    sum_(n=0)^17 |f_jn|^2 <=(176/7)^2 S,
    S=sum_(n=0)^17 [n(n+1)+9]^2,

using pi<22/7. This pays the entire finite head norm without assigning any unknown radial phase.

## High modes: reconstructed analytic dependency behind B's exact tail

B001, B002 and the full exact_bounds_v3.ps1 source and return were read. The part needed here is only B001's n>=18 denominator and its actual squared tail. The following reconstruction records all sign assumptions rather than adopting the returned passed flags as premises.

Normalize the actual angular coefficient u_n>0 in unnormalized Legendre coordinates. The lower block equation has a positive inverse because lambda-D_l>=4n-2 and the multiplication matrix 4mu^2 has nonnegative columns summing to4. Its single forcing coefficient from n to n-2 is less than1. Its Neumann inverse gives

    sum_(l<n) u_l <=u_n/(4n-6),  u_l>=0.

The upper compressed operator has diagonal gap at least4n+2. Its absolute inverse estimate gives sum_(l>n)|u_l|<=4u_n/(4n-2), and the positive-tail resolvent gives alternating signs (-1)^r u_(n+2r)>=0. The actual coefficients are absolutely summable by smoothness; all these are infinite-block statements. Hence for n>=18, |s_n|<(9/8)u_n. This s_n denotes the endpoint of the current rescaled angular eigenfunction within this paragraph; H is invariant under its scale.

Let L_l(z)=(2l-1)!!z^(-l-1). The exact negative-half-integer Bessel series can be written

    -y_l(z)/L_l(z)=sum_(m>=0) (-1)^m(z^2/4)^m/[m!(1/2-l)_m].

For 0<=m<=l its terms are positive. Starting at m=l, successive terms alternate and their absolute ratio is

    z^2/[2(m+1)|2m+1-2l|].

For l>=18 and z<=6, that ratio starts at most36/38<1 and decreases. Pairing the alternating remainder starting at m=l proves -y_l(z)>=L_l(z). This is an exact series identity obtained from the half-integer Bessel power series; it may equivalently be obtained from the finite y_l recurrence. No computed sign table is required for this n>=18 estimate.

The exact finite outgoing Hankel polynomial gives |y_l(z)|<=|h_l(z)|<=exp(z)L_l(z)<512L_l(z). The rational exponential enclosure in the read B script proves exp(6)<512. The ratios L_(l+2)/L_l=(2l+1)(2l+3)/z^2 increase with l, so the maximum below n within one parity is at an endpoint. At z<=6, the exact checks L8(6)>=L0(6) and L7(6)>=L1(6) show that maximum is no greater than L_(n-2)(z) for n>=18.

In the outgoing series, after factoring i^n, the upper Neumann terms including index n all have the same negative sign. The finite lower block can oppose them by at most

    512 u_n L_(n-2)(z)/(4n-6)
     <=u_n L_n(z) *18432/76230 < u_n L_n(z)/4.

The spherical-j part is in the perpendicular real component. Multiplying by the actual normalization 2/|s_n| yields

    |H_n(a_j)| >=(4/3)L_n(2a_j),  n>=18.

For a unit-L2 angular eigenfunction the actual incident projection obeys |I_n(a_j)|<=sqrt(2). Therefore

    |f_jn|<=6pi sqrt(2)/L_n(2a_j).

Its squared bound has successive ratio at most z^2/37^2 for n>=18. Hence

    sum_(n>=18)|f_jn|^2
       <=(34848/49) [z^19/35!!]^2/[1-z^2/37^2]
       <1/100000000,  z=5/2,6.

The last two exact rational comparisons are reconstructed in actual_k4_check.ps1, with output retained. This use of B does not depend on B's stronger n12..17 estimates or its ordinary-output tail.

## Actual K4 and scope

Completeness and orthonormality give the actual axial L2 norm

    ||F_j||_(L2(-1,1))^2 <= M2=(30976/49)S+1/100000000.

C004's exact azimuthal estimate then yields

    K4 <=(3pi/4) M2 < (33/14)M2 <1000000000.

All constants are explicit and all angular eigenmodes are included. The associated exact rational value of (33/14)M2 is saved by the script; the round integer merely simplifies subsequent steps.

This does not pay a gain: Theta's finite cross-mode phase is still unknown in this lane. Once an actual strict sign margin delta is certified, C004 immediately gives the correct signed finite change on 0<tau^2<=min(1,6delta/1000000000). A sharper integrated K should replace this conservative bound when available. No general real-control exclusion or CB/SC result is inferred.
