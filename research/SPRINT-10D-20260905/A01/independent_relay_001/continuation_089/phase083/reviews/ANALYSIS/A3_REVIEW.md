# Independent analysis review of the full real-wall linear witness

NONAUTHOR; RH_MODE=RETHLAS_ONLY. This review addresses the exact fixed nonspherical pair in A3/STATEMENT.md, SHA256 a1db5b72ca58ef369812729a5c5880fa28c1c4e39e5e7f9baa6eaae1f0aa67ee, and the captured completed proof, SHA256 bc8d37565d78dea79e2d8f5e0fe1b974e2f6a35f450a92294e6b527c0b26bc93. Copies are retained as independent_a3/author_STATEMENT.md and author_PROOF.md. The full fixture, programs and outputs are part of the reviewed packet. The original all-obstacle problem is unresolved.

## Scoped finding

The author-owned repairs close the identified analytic gaps. The exact completed integer outputs and an independent rational reconstruction support A=190, B=150 and N=1001/1000. For every pair of real smooth complete-wall normal velocities, with physical H=max||h_j||_infinity and 190/k-150H>=0,

    ||R+Jh||_2 > (1000/1001)(190/k-150H).

Thus exact linear cancellation requires H>19/(15k), and H<=1/(2k) leaves residual norm strictly above 115000/(1001k). This is a linear amplitude-cost result at one fixed physical pair. It is not a nonlinear exclusion, impossibility of unbounded control, finite-step barrier, or original uniqueness theorem.

The complete independent adjoint-wall replay has finished on both 512-cell walls. Every mathematical field in the returned certificate is identical to the author output; only elapsed time differs. ADJOINT_RERUN_REVIEW.json records both hashes, the exact comparison and raw logs. This replay supports the computation; the pole-analyticity and full-PDE arguments were checked separately and are not inferred from successful execution.

## Complete physical adjoint and error bridge

With the inner product linear in the first variable, H_w(y)=integral exp(-i theta.y) conjugate(w(theta)) dtheta is only a reciprocal testing wave. Each testing total field solves the complete Dirichlet problem on its actual obstacle. The signed Green representation and the bilinear outgoing-outgoing identity give <F_j g,w>=integral g t_j. Real physical controls therefore produce the complete densities -Re(q_plus t_plus) and +Re(q_minus t_minus). No input symmetry or finite bandwidth assumption is imposed. Zeros of q require no division and no exception.

The complete normal-error bounds retain both primal and adjoint PDE corrections through the outgoing 8G+7q estimate. The density product error includes eps_q||t_trial||+eps_t||q_trial||+eps_q eps_t. The numerator correction uses the actual adjoint trace bound, giving sqrt(area)e0(||t_trial||+eps_t). The trial normal derivative formula contains the tangential derivative of its nonzero boundary residual; it does not pretend the trial is already sound-soft. The same fixed original plane appears throughout the physical response. A separate Herglotz incidence is never substituted as measured data.

The physical scaling was checked: both normal derivatives acquire k, surface measure acquires k^-2, so the integrated density bound B is invariant. The residual pairing acquires 1/k and physical velocity has length units. These factors give the displayed original-k bounds.

## Exact arithmetic, integration and all tails

The global polynomial witness has degree 24 and exact decimal-rational coefficients. Its norm is enclosed directly; exact unit norm is never assumed. All 696 decimal tokens independently agree with Fraction(str(parsed_value)). The local regular expansion keeps degrees through 60, and the omitted complete real value, composed-mu and radial derivative tails are explicitly added. The local translated density coefficients are integrated with a degree-110 exponential Taylor polynomial and its full remainder. No finite outgoing fit is treated as the true field.

Every meridian cell, both poles and all azimuths are covered. Cellwise outward intervals bound the actual trial normal derivatives, squared norms, and absolute real density product; area measure is integrated with full cell length. The trial far-field numerator is an exact translated polynomial/exponential integral with the omitted exponential tail. All carrying operations use integer/Fraction enclosures, not binary64 comparisons.

The finite regular sum's complex Cauchy bound needs more than the real tail. The author supplied the complete-field bound <32piW and an omitted complex local tail <4piW, yielding the code's finite-sum bound 36piW; the radial derivative is <100piW<3*36piW. tail_inequalities.py was independently executed and its exact rational comparisons pass. The outgoing derivative majorant includes the derivative of every terminating Hankel inverse power.

## Exact pole failure and author-owned repair

The preserved v0 proof contains a false literal claim of an analytic sqrt(1-z^2) chart at both poles (line 97, SHA256 77627a962a72001c36ea4db6655bd4f506fce02d74fc49a2d684709b4b45449e). ROOT_CONTROL prompted an explicit recheck after the initial modulus review. Neither numerical replay nor the square-root modulus inequalities establish pole analyticity.

The author repaired this with the explicit polynomial Z_n(Y,T) and entire regular quotient j_n(rho)/rho^n, T=rho^2. The global Herglotz sum is finite, so substitution of polynomial Y(z),T(z) proves scalar analyticity across both poles. The finite local sum is directly analytic and the infinite local series normally convergent by its factorial tail. The square roots are used only as pointwise values for the modulus bound. This closes the exact Cauchy premise without a holomorphic square-root chart. Both independent reviewers checked the author-owned replacement. A3_POLE_HOSTILE_INPUT.md preserves the failed line, its source bytes, and the repair scope. No repair was authored by this reviewer.

## Exact numerical recombination and semantics

ADJOINT_CERTIFICATE.json has SHA256 b32471096d4e8005852e5a0eccb2021aa484488ba169f458241cde552ff1d0e1. Its source hashes are recorded in ADJOINT_BOUNDS_REVIEW.json. check_adjoint_bounds.py independently reconstructs the normal-error, density-product and numerator-error upper bounds using Fraction, a fresh Machin pi upper bound, and a dyadic integer square root. Every author error upper endpoint dominates the independently computed quantity.

The exact numerator lower endpoint is approximately 190.4232479370616; the density upper endpoint is approximately 146.50124689799202; the exact witness norm upper endpoint is strictly below 1.001. The rigorous clean bounds use 190,150,1001/1000. The printed decimals are not carrying comparisons. The raw density_L1_sum lower endpoint is NOT an actual-density lower bound, because the raw expression adds an error budget. Only its upper endpoint is used; FINAL_BOUNDS.json separately subtracts errors for an actual lower bound. Raw budget intervals enclose lower-bound expressions, not two-sided residual norms. The final statement uses these one-sided semantics correctly.

## First unsupported extension

A uniform nonlinear remainder in the same unrestricted amplitude norm does not follow; the separately reviewed high-frequency theorem explains why it fails. The first open physical arrow is a useful stronger-norm remainder and attainable further real correction on a certified safe neighborhood, or a different complete physical argument. This review is not a fresh verifier-service result or a root claim promotion.
