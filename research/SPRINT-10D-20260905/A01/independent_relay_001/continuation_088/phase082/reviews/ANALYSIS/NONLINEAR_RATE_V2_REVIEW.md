# C088 ANALYSIS independent review: repaired nonlinear rate barrier

Terminal verdict: CHECKPOINT.

## Exact binding, statement and finding

Complete frozen author input read and locally hashed: `phase_082/tasks/R1/NONLINEAR_RATE_BARRIER_PROOF_V2.md`, SHA256 `39ac33a6b4ca4ae8b407d7ccf260a464db2d6711564cbf0871e5913b8a593cff`.

At the explicit auxiliary radial same-data seed and fixed real incidence I_epsilon=(1-epsilon)I0+epsilon p_d, the statement excludes exact full far-field equality for smooth real radial graph pairs with fixed C^(m,alpha) size delta<=C0|epsilon|^gamma, for every fixed gamma>2/3 and finite C0 as epsilon tends to zero through nonzero real values. No regularity of the pair as a function of epsilon is required. The graphs remain positive, nested and distinct; all shell resonances are retained. This is not the original arbitrary-obstacle coefficient-one-plane theorem.

No unsupported analysis implication was found in this exact revised proof. This is a nonauthor mathematical audit, not a native verifier acceptance, a formal proof, or a numerical PDE certificate.

## The V1 gap is repaired, not erased

The original input at hash `7e21de84175a94f136bbcbb5adcc0d73ea0bf247ff56678b11f3ecaf4758a3ec` remains separately reviewed in NONLINEAR_RATE_V1_REVIEW.md. Its material/Eulerian identification gap must not be relabeled as an accepted version or service rejection.

V2 explicitly writes dot u as the derivative of U_t composed with Id+tV, with zero reference inner trace, and w=dot u-V dot grad U0 as the Eulerian derivative. The compact-exterior H¹ composition argument is valid: reference U0 is smooth; pullback remainders are o(t) in H¹; composition by the uniformly regular diffeomorphisms is bounded and tends strongly to the identity on H¹ on smaller compact subsets. Thus the physical derivative exists in H¹ there and differentiating against fixed compactly supported test functions gives the homogeneous Helmholtz equation.

The explicit H¹ formula defines w up to the reference inner wall. Its trace is -f q because dot u has zero trace, V=f nu on that sphere and U0 has zero tangential boundary gradient. In a full outer collar V=0, so w equals dot u there. Differentiating the fixed transparent boundary equation at fixed incidence gives the homogeneous outgoing DtN condition. Exterior uniqueness therefore identifies the same physical outgoing derivative in both the fixed-outer Taylor estimate and the modal wall formulas. This resolves the local gap without altering the exponent or adding an assumption on a sequence of shapes.

## Uniform Banach remainder

On a sufficiently small fixed real X=C^(m,alpha) ball, the graph extension is bounded into C¹ and the Jacobian/coefficient matrix is analytic into L-infinity. The bounded variational operator maps the fixed zero-inner-trace H¹ space to its anti-dual. The reference outgoing Dirichlet operator is invertible: a Yukawa coercive reference form differs by compact volume and outer DtN terms; uniqueness eliminates its kernel. The DtN difference compactness argument uses H¹ forcing for a difference with zero spherical boundary trace and local H³ boundary regularity, and requires no shell spectral inverse.

The Neumann-series inverse has a common operator-norm radius. This explicitly yields uniform first and second shape derivative bounds on a smaller ball; no false appeal to compactness of an infinite-dimensional parameter ball occurs. Decomposing u(f,epsilon)=a_f^(-1)L0+epsilon a_f^(-1)L1 gives the exact remainder bound C(||f||²+|epsilon| ||f||). The outer trace is a bounded H¹ to H^(1/2) map and the chart is the identity on a collar, so the trace estimate concerns an actual outgoing physical remainder. Constants do not depend on angular degree or on a putative path.

## Exact modal algebra and positive Hankel estimate

With real controls u=-Q_a/H_A and v=Q_b/H_B, write conjugate(H_A)H_B=S+i Delta. Then Im(conjugate(u)v)=Q_aQ_b Delta/(|H_A|²|H_B|²), verifying the sign. The first row of the inverse real matrix has Euclidean norm |v|/|det|=|H_A|²|H_B|/(Q_a|Delta|). Its actual plane-target coordinate is -Re(exp(iA)c_l conjugate(H_A))/Q_a, exactly the author's formula. One fixed parity has Neumann coefficient at least 1/sqrt(2), while the regular Bessel part is bounded by a strictly smaller exact factor. Thus the selected actual real target grows at least c D_l.

The signed Neumann recurrence yields the asserted uniform lower bound: T_(l+1)=T_l-a_lT_(l-1), a_l=A²/((2l-1)(2l+1)), T0>0 and T1>=T0. Induction and sum a_l<A²/2<1/2 give T_n>=T1/2>1/4 and T_n<=T1 for n>=1. Combining this with the Rodrigues lower bound for j_l(B) shows the positive contribution -j_l(B)y_l(A) dominates the absolute other determinant term by a ratio at most 8K_B(A/B)^(2l+1). Hence Delta is positive above a fixed degree, and the inverse row has the stated C^l polynomial(l) D_l³ upper bound.

For v=zH_l and w=|v|², the radial ODE gives w'''+4(1-l(l+1)/z²)w'+4l(l+1)w/z³=0. The outgoing polynomial makes w a finite even polynomial in z^(-1), with constant term one. Matching coefficients gives the positive recurrence

    c_(l,j+1)=(2j+1)(l-j)(l+j+1)c_(l,j)/(2(j+1)).

Its exact product is the displayed factorial formula, with last coefficient D_l². Therefore |H_l(z)|>=D_l/z^(l+1) for all positive real z and every degree. Projecting the actual outgoing remainder at fixed radius R then yields the essential 1/D_l factor in its outgoing coefficient. The proof is uniform before the degree is selected; no arbitrary far-field error is silently treated as a bounded physical trace.

## Factorial selection and all exponent ranges

For eta=|epsilon| choose the largest degree on the fixed surviving parity satisfying D_l<=eta^(-1/3). The next same-parity degree gives the lower bound eta^(-1/3)/((2l+1)(2l+3))<D_l. The selected l tends to infinity and D_l>=l! implies l=o(log(1/eta)). Fixed exponentials and polynomial factors in l are consequently eta^(-o(1)). Dividing the exact mode inequality by eta D_l gives separate powers

    gamma-2/3,   2gamma-4/3,   gamma-1/3,

up to o(1). All three are strictly positive for every gamma>2/3. This includes gamma=1 and gamma>1; the mixed term eta delta is kept separately, so the proof does not incorrectly assume it is bounded by delta². Failure of a uniform epsilon0 for fixed C0 produces exactly a forbidden sequence, completing the quantifiers.

## Dependencies, reproducibility and limits

Kirsch, *The domain derivative and two applications in inverse scattering theory* (1993), paper_id Kirsch1993DomainDerivative, theorem_id Theorem 2.1 and Remarks (a),(b), DOI 10.1088/0266-5611/9/1/005, no arXiv id: for a bounded connected C² sound-soft obstacle in dimension two or three, fixed positive k and fixed plane incidence, every real C² boundary deformation has a far-field derivative given by the outgoing Helmholtz solution of boundary value -(deformation dot nu) partial_nu U; the physical derivative converges on compact exterior subsets. The complete section 2 proof and definitions were read from the local primary extraction. Balls meet the hypotheses, the radial Herglotz incidence follows by linearity, and V2 independently derives the needed fixed-outer quantitative remainder.

`nonlinear_rate_exact_checks.py` was executed with the installed interpreter; NONLINEAR_RATE_EXACT_CHECKS.log records success. It independently expands the Hankel polynomials with exact Gaussian integers through degree 20, checks every coefficient and recurrence, the final D_l² coefficient, and rational exponent examples both below and above gamma=1. The all-degree argument remains the mathematical recurrence; the finite checks are not a substitute. Native theorem search returned no applicable theorem and no retrieved hit was imported.

The theorem excludes no critical gamma=2/3 rate, slower approach, remote branch, arbitrary pure-plane pair, or nonsmooth limit by its stated smooth-graph quantifiers. No nonlinear iterative convergence is inferred. No unsupported line remains within the frozen selected theorem. The first open original arrow is an incidence-specific static restriction for arbitrary unchanged original smooth pairs without auxiliary-seed/rate hypotheses, or an exact admissible original-plane counterpair.
