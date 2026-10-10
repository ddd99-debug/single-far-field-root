# A008 — bounded next-output test in the SAME fixed four-mode family

AUTHOR calculation. This does not add controls, change n, replace K_four(a), or assert a degree-two zero. It uses the candidate finite root and complete Taylor comparison of A006--A007.

## Corrections incorporated in the carrying module

1. The universal exp(1000) / K^6 numerical ceiling in A006 section 5 is NOT relied on. It was an unnecessarily coarse asserted numerical majorization without a complete printed arithmetic ledger. Keep the finite, explicitly defined exponential-polynomial moments, radial recursions and source sums instead. The existence threshold for the one fixed n is defined by those actual constants. No previous review exists or is inherited.
2. A007's radial recursion is needed through order seven where the graph-composition bound calls it; its definition is for all finite d and supplies those values. The earlier phrase 'd<=6' is not a cap on the recursion.
3. Use the exact spherical Hessian bound below for K_four geometry, not A006's vague reference to a sharp derivative estimate. None of these corrections changes the original incident plane or geometry class.

## Exact Hessian bound for the finite geometry

For t=cos(theta), the Legendre ODE gives

    partial_theta^2 P_j=t P_j'-j(j+1)P_j,
    cot(theta) partial_theta P_j=-t P_j'.

These are the meridional and azimuthal Hessian eigenvalues, with their limiting values at the poles. Since |P_j|<=1 and |P_j'|<=j(j+1)/2,

    ||Hess_S P_j|| <=(3/2)j(j+1).

The derivative bound follows, for example, from the finite positive expansion of P_j' in lower Legendre polynomials, whose coefficients sum to j(j+1)/2. For J<=4sqrt(a), rho<=4/a, this gives ||f||<=4/a, ||grad f||<=40 and ||Hess f||<=120 once a is sufficiently large. Thus f/a has C2 norm O(1/a), explicitly, and the normal-chord reach proof in A004 applies after rescaling by a when a is chosen larger than the displayed constants. A safe geometric threshold a>=10^5 is more than enough for its rho_min>=.99, gradient<=.02 and Hessian<=.06 bounds. The physical reach is then at least a/(4k). All higher derivative bounds depend only on this fixed finite degree list, which is permitted for K_four(a).

## Exact anchor degree two

At any integer-pi radius x, A2(x)=-15x/[x^2+3ix-3]. Write Q2(x)=x^2+3ix-3. Therefore

    H2(0)=-15pi(ab+3)/[Q2(a)Q2(b)], b=a+pi,
    |H2(0)|<=60pi/a^2, a>=1.                      (1)

The inequality uses |Q2(x)|=x^2|H_2(x)|>=x^2; it does not delete any angular output from the forward solve.

## A uniform actual-source degree-two gain

For any j in the chosen degree band, write P_j P_2=sum_s C_(j2)^s P_s. These coefficients are nonnegative, sum to one, and vanish unless s=j-2,j,j+2 (with nonnegative indices). With c_s=s(s+1)/2, differentiation of this polynomial identity at t=1 gives

    sum_s C_(j2)^s(c_s-c_j)=3.

Also |c_s-c_j|<=2j+3. The finite-product inequality from A006 gives, uniformly for c_l/a<=L,

    |1/H_l(a)-exp(-ic_l/a)|<=E(L)/a,
    E(L)=exp(L)L(L+3)/6.                           (2)

For completeness, bound the finite product's deviation from 1 by S_s=s(s^2-1)/(6c_l); for terms beyond l the product is zero and S_s>=1. Sum S_s lambda^s/s! exactly. The l=0 case is exact. Thus (2) remains uniform at the small-degree endpoint.

Using |exp(-i delta)-1+i delta|<=delta^2/2, the exact first moment above, and j<=4sqrt(a), gives

    |sum_s C_(j2)^s t_s-t_j| <=[64+2E(32)]/a,
    t_l=1/H_l(a).

Here L=32 covers the whole j+2 band for a>=1. Since |t2-1|<=6/a and |t_s|<=1, the complete physical Gaunt formula

    D A2[P_j]=-5(-1)^j t2 sum_s C_(j2)^s t_s,
    D A0[P_j]=-(-1)^j t_j

implies

    |D(A2-5A0)[P_j]| <=5[70+2E(32)]/a.            (3)

This is a finite-output identity from the true full source. No third output is being solved or projected into the physics.

## Bound at any candidate Pi1 root in this same family

At a root with H0=H1=0 and rho<=4/a,

    H2(z)=H2(0)+[A2(z)-A2(0)-5(A0(z)-A0(0))].

The linear part is bounded by (3) times rho. The complete low Taylor coefficients of degrees 2,3,4 have the unscaled O(rho^m) bounds obtained by the reverse-path argument, now with final degree L=2. The actual outgoing comparison error has unscaled low-output size O(a^2 rho^5), by A007's WHOLE-boundary estimate. Thus

    |H2(z)| <=60pi/a^2+C rho/a
                 +C2 rho^2+C3 rho^3+C4 rho^4+C5 a^2 rho^5
             <=C_next/a^2.                         (4)

C_next is an explicitly defined combination of (3) and the same finite radial/source constants, enlarged to reverse-path index 2+4J. This test uses the fixed family and any of its Pi1 roots; it neither adds a new radius nor assumes a Pi2 root. It gives no sign, positive lower bound, zero value or calibrated leading coefficient for H2 at the nonlinear root.

In physical FF4 units, the only possibly nonzero degree<=2 residual at such a root is the degree-two axisymmetric coefficient, so its L2 norm is at most (4pi/k)sqrt(4pi/5) C_next/a^2. This is a LOW-projection bound only. The entire l>=3 residual remains; no full-field near-root is claimed. Letting a grow would change K_four and its support, so (4) is not a fixed-K limit argument.

The proposed sharper combination A2+5A1+10A0 is not needed here and is not used as a proved higher-order matching mechanism. The exact first unclosed continuation arrow is Pi2 feasibility, or a separating finite output, in this unchanged K_four(a).
