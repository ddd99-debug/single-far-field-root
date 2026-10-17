# R005 main — exponential weighted moments without a bounded trace real part

Status: AUTHOR_RESEARCH. This is a main-derived extension of M_WEIGHTED_ACTUAL_SHEET_MOMENTS_002, preserved unchanged. It is a function-theoretic identity applied to the SAME actual S; it is not an actual-source small-value bound and does not close M. It removes the corner-only bounded-x premise from the moment identity only. The finite compact-cluster contradiction in 002 retains its own hypotheses.

## Statement and hypotheses

Let A be holomorphic on the unit disk, Re A>=delta>0, A(0)=a>0 real, with finite angular trace A_b=x+iy almost everywhere for the normalized angular probability mu. Let B be any bounded holomorphic disk function with its almost-everywhere finite angular trace B_b. For every m>0,

    lim_(t->infinity) integral [t y^2/(t^2+y^2)] exp(-m A_b) B_b dmu=0.    (E1)

No bound on x is assumed. Neither |y| nor a first sheet moment is assumed integrable. In the actual application A=R-2log rho, and for positive integer m the exponential exp(-mA_b) is the single-valued function rho^(2m)/[(z_b-a0)(w_b-conjugate(a0))]^m of the actual base. B may be a bounded holomorphic function on the SAME S pulled to its cover.

## Proof

Use Q_t(z)=t z^2/(z^2-t^2) and the holomorphically pole-cancelled

    G_(t,m)(z)=Q_t(z)(exp(-mz)-exp(-mt)).

Its removable value at z=t is -(m t^2/2)exp(-mt). For each fixed t,m it is bounded on Re z>=delta, exactly as in 002. Hence the bounded holomorphic mean gives

    integral G_(t,m)(A_b) B_b dmu=G_(t,m)(a)B(0)->0.         (E2)

We show that the difference between G_(t,m)(x+iy) and f_t(y)exp(-m(x+iy)) tends to zero in L1(mu), without splitting Q_t(A_b) into separate integrals near its pole.

First take x<=t/2. The derivative estimate of 002 gives
|Q_t(x+iy)-f_t(y)|<=16x and |Q_t(x+iy)|<=t+16x. Therefore

    |G_(t,m)(x+iy)-f_t(y)exp(-m(x+iy))|
       <=16x exp(-mx)+exp(-mt)(t+16x)
       <=16x exp(-mx)+9t exp(-mt).                       (E3)

This is bounded by a constant depending only on m, since x exp(-mx)<=1/(em). At each fixed finite x,y the difference tends to zero. Applying DCT to the difference times the indicator {x<=t/2}, and using its pointwise convergence, pays this region. There is no use of a uniform bound on x.

For x>t/2, f_t(y)exp(-mx)<=t exp(-mt/2), uniformly in y. To bound G, split according to distance from the removed pole.

If |z-t|>=1, then |z+t|>=|z| for x>0 and |z|<=|z-t|+t, so

    |Q_t(z)|<=t |z|/|z-t|<=t(1+t).

Also |exp(-mz)-exp(-mt)|<=2exp(-mt/2). Thus
|G_(t,m)(z)|<=2t(1+t)exp(-mt/2).

If |z-t|<1 and t>=2, the divided difference formula gives

    [exp(-mz)-exp(-mt)]/(z-t)
      =-m integral_0^1 exp(-m[(1-s)t+s z]) ds.

Its modulus is <=m exp(-m(t-1)). Since |z|<=t+1 and |z+t|>=t,

    |G_(t,m)(z)|<=m(t+1)^2 exp(-m(t-1)).

Both bounds tend to zero uniformly on their stated regions. Consequently the entire difference tends to zero uniformly on x>t/2. Combining with E3 proves the L1 claim. Multiplication by bounded B_b is harmless. Equation E2 now proves E1.

The trace set {A_b=t} causes no difficulty: G is evaluated by its removed value, and this set occurs only in the second-region argument. The proof never integrates the uncancelled pole Q_t(A_b) separately in the unbounded-x case.

## Actual scope and unpaid steps

For actual R this supplies all E1 identities simultaneously with the unchanged positive-harmonic defect D=a-integral x. It does not assert D>0 when mixed arrivals occur; R003 gives the exact subtraction by the Green values of the non-source coordinate. The compact finite-cluster obstruction in 002 remains applicable under corner-only, where x and the corner base are bounded.

For mixed arrivals the other coordinate can become arbitrarily large, and exp(-A_b) can tend to zero along bases. Thus these zero weighted moments do not by themselves force D=0 or eliminate positive mixed mass. To use them for M, a source-dependent restriction on the possible mixed trace support or on the complete mixed source equations remains necessary. We record this exact limitation rather than registering an abstract moment identity as an actual-source estimate.

Dependencies: bounded holomorphic means and dominated convergence; the explicitly proved resolvent estimates above. No external theorem or source formula is imported beyond the actual R/measure definitions for the application. Reproduce E3, the two removed-pole regions, and the use of the SAME angular measure.
