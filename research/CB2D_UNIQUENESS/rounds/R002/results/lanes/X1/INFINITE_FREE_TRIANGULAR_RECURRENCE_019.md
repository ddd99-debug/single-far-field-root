# A uniformly invertible nonlinear formal recurrence with infinitely many free data

Round R002, role X1, RH_MODE=RETHLAS_ONLY. This sharpens the negative conclusion in draft 015: the recurrence is not finitely determined, but in the actual m=2 branch one identifiable sequence of coefficients is determined triangularly with a uniform high-order gap.

## Hypotheses and notation

Use the normalized order-two setup of draft 018, with any even higher order n>2 and kap=k^2. Write a_L for the free harmonic coefficient of Re z^L in u, and b_L for that of Im z^L. The full homogeneous jets are completed by (18.3). Thus a_2=0,b_2=1. The free even-degree Im coefficients in v are denoted tau_N, with tau_n=1.

Use exactly the degree-by-degree division algorithm in draft 018, including its convention that at an even degree the Re v_N coefficient first cancels x^N and the remaining y^N coefficient is the compatibility residual. As a purely algebraic diagnostic this algorithm can be run even before compatibility is imposed: remove the two axis monomials and divide the remaining polynomial by 2xy. This defines polynomial expressions in the data; on a compatible pair it is precisely ordinary formal division.

## Statement

For every even L>=4, the residual at total degree n+L, after the earlier compatibilities have been imposed, has the form

    kap [beta_(n,L) a_L + P_L],                         (19.1)

where P_L depends only on kap, u harmonic coefficients of degrees <L, and the free Im v coefficients of relative degree <L-2. It does not depend on b_L, on any higher u coefficient, or on the newly available free Im v_(n+L-2) coefficient. Its coefficient of a_L is

    beta_(n,L)=(-1)^((n+L)/2) n(n-2)/4
                [1/(3(n+1))
                    -1/((L+1)(n+L-1))].               (19.2)

In particular

    |beta_(n,L)| >= |beta_(n,4)| >0,
    lim_(L->infinity) |beta_(n,L)|
          =n(n-2)/[12(n+1)].                           (19.3)

Hence the exact formal hierarchy determines a_L=-P_L/beta_(n,L) successively for every even L>=4, once the infinitely many remaining free sequences are specified.

This is a nonlinear triangular statement about the formal compatibility algorithm, not merely a linearized equation at a fixed reference. The formula for its top coefficient is computed by linearization because weight excludes every nonlinear occurrence of that newest coefficient.

## Proof

Assign weights as in draft 018. At degree n+L the residual is a polynomial of weight L. At kap=0 it vanishes identically: for any harmonic u=Im F, the harmonic v can be built as the imaginary part of a real formal series in F, with its real coefficients successively realizing all the free even Im v coefficients. Thus the residual is divisible by kap at every degree, not only in the first calculation.

After division by kap the residual has weight L-2. A coefficient of u_j has weight j-2. Consequently no u coefficient above degree L can occur, and each degree-L coefficient can occur only linearly with a constant coefficient. A free Im v_N coefficient has weight N-n; hence none above relative degree L-2 can occur, and the one of relative degree L-2 also can occur only linearly with a constant coefficient.

The coefficient of b_L is zero: with only u_2 and b_L Im z^L present, the full radial completions vanish on both axes, as does the reference v_n. The coefficient of the newest free Im v_(n+L-2) is zero for the same reason, using u=u_2 and a sum of two axis modes for v. These observations are valid for arbitrary kap and so identify the corresponding polynomial coefficients exactly.

It remains to calculate the a_L coefficient. Linearize at the axis modes, now with perturbation delta u=Re z^L A_L. The x-axis trace condition gives

    delta v=(n/2)x^(n+L-2) A_n A_L/A_2.

After taking the leading harmonic coefficient (n/2) Re z^(n+L-2), the next required Re coefficient is

    t_(n,L)=(n kap/8)
       [1/3-1/(L+1)-1/(n+1)+1/(n+L-1)].

The same x/y sign comparison as in draft 018 makes the residual 2(-1)^((n+L)/2)t_(n,L). Factoring the bracket gives (19.2). The bracket is positive and increasing for L>=4, proving (19.3).

The earlier solved a_j have j<L and do not involve a_L, b_L or higher coefficients. Substituting them therefore preserves the top coefficient and the triangular dependence. It also introduces no negative power of kap, because each earlier residual had the displayed common kap factor before solving. This completes the induction.

## What remains free

The recurrence leaves, among other choices, both odd-degree harmonic u coefficients, every even-degree Im u coefficient, and the even-degree Im v coefficients free. Thus infinitely many scalar data remain. Their coefficients may be arbitrary formal numbers. Draft 015 supplies complete divergent formal examples, so the uniform lower bound (19.3) cannot by itself prove convergence.

Even if these free sequences happened to satisfy analytic coefficient bounds, convergence would still require an explicit estimate on the nonlinear polynomials P_L. The statement above does not substitute a geometric majorant for that missing estimate. For actual smooth original fields, analytic bounds for the free sequences have not been obtained from the true fluid union.

## Computation and reproducibility

src/check_triangular_coefficient_022.js executes the complete exact rational division algorithm for n=4,6,8 and L=4,6,8,10,12 with only the tested Re u_L coefficient nonzero. Every earlier residual is zero and every final residual agrees exactly with (19.2). The full return is raw/check_triangular_coefficient_022.json. Execute the file body as a JavaScript function. All arithmetic is BigInt rational arithmetic.

The computation verifies the coefficient formula on those cases; the weight and induction proof above establishes the general triangular statement. Native searches 015--016 were diagnostic and no external theorem is used.

## Scope and first unpaid line

This author result covers the m=2/right-angle branch and all even higher phase orders. It keeps the infinite free data exposed and is consistent with draft 015. It does not prove a finite-resonance theorem, convergence of actual jets, flat uniqueness, or endpoint analyticity. Higher m and other angles remain outside this recurrence.

The first unpaid line is an actual analytic bound on the free coefficient functions (followed by a nonlinear majorant and a separate flat-uniqueness argument), or another estimate on the complete intrinsic system that bypasses this formal decomposition.
