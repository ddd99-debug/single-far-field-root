# C088 ANALYSIS independent nonlinear-rate review: first frozen version

Terminal verdict: CHECKPOINT.

RH_MODE=RETHLAS_ONLY. History-aware independent nonauthor review. Complete input read: `phase_082/tasks/R1/NONLINEAR_RATE_BARRIER_PROOF.md`, locally measured SHA256 `7e21de84175a94f136bbcbb5adcc0d73ea0bf247ff56678b11f3ecaf4758a3ec`. No verifier, model session, descendant, or author-file mutation was used.

## Selected statement and scope

At the specified actual auxiliary radial same-data seed, fix X=C^(m,alpha)(S²;R), m>=5 and 0<alpha<1. For I_epsilon=(1-epsilon)I0+epsilon p_d with real epsilon, the proposed theorem excludes exact full far-field matches among smooth real nested graph pairs satisfying delta<=C0|epsilon|^gamma, for every fixed gamma>2/3, C0<infinity, and sufficiently small nonzero epsilon. No path dependence is assumed. This is not original coefficient-one-plane uniqueness.

## First unsupported identification

Section 3 builds the material pullback u(f,epsilon) in V_j, whose complete inner trace is zero. Therefore D_f u(0,0)f also has zero inner trace. The later sentence identifying the first derivative in that expansion itself with an outgoing physical field whose inner trace is -f q does not follow literally and is false if it refers to that material derivative on the whole reference exterior. Before section 4's physical modal columns are used, the proof must explicitly identify the Eulerian derivative w=D_f u-Ef dot grad U0, show its homogeneous Helmholtz equation and boundary trace -f q, and observe that w=D_f u near the fixed outer sphere. This is a local proof-identification gap; the statement has not been refuted. PHYSICS independently reported the same distinction to root. A revised candidate must be reviewed at its own exact hash; this file preserves the finding against the first frozen version.

The primary Kirsch 1993 section 2 proof, including Theorem 2.1 and following Remarks (a),(b), was read in the local primary-source extraction. Its proof explicitly distinguishes the material and Eulerian derivatives. The source supports the needed distinction but does not change the literal identity made in the frozen candidate.

## Independently checked remaining analysis

The fixed-space inverse argument gives a genuine uniform operator-norm analytic family and quadratic remainder on a sufficiently small fixed Banach ball. Writing u(f,epsilon)=A(f)^(-1)L0+epsilon A(f)^(-1)L1 gives a shape remainder O(||f||²) and a separate mixed remainder O(|epsilon| ||f||), uniformly over that ball. The outer trace map H¹->H^(1/2) is bounded. No compactness of the infinite-dimensional parameter ball is required: the uniform inverse and derivative bounds follow directly from a fixed Neumann-series radius. This part remains valid, conditional on the physical derivative identification above for later modal use.

The positive Hankel polynomial is correct. For v=zH_l and w=|v|², the radial equation implies w'''+4(1-l(l+1)/z²)w'+4l(l+1)w/z³=0. The outgoing polynomial has degree 2l in z^(-1), is even, and has constant coefficient one. Matching the coefficient of z^(-2j-3) gives exactly c_(l,j+1)=(2j+1)(l-j)(l+j+1)c_(l,j)/(2(j+1)); its product gives the stated factorial coefficient and c_(l,l)=((2l-1)!!)^2. Hence the lower bound |H_l(z)|>=D_l/z^(l+1) holds for every positive real z, not only asymptotically.

The real-system determinant sign is correct: conjugate(H_A)H_B=S+i Delta, and conjugate(u)v=-Q_aQ_b/(S+i Delta). Thus its imaginary part is positive Q_aQ_b Delta/(|H_A|²|H_B|²). The first inverse-row norm is |v|/|det|=|H_A|²|H_B|/(Q_a|Delta|). The actual target coordinate is -Re(exp(iA)c_l conjugate(H_A))/Q_a, yielding formula (4.4), including its sign.

The high-degree determinant lower bound follows without resonance assumptions: -j_l(B)y_l(A) is positive of the displayed lower size; the absolute other product is smaller by at most 8K_B(A/B)^(2l+1). Thus Delta>0 above a fixed degree and the D_l³ upper sensitivity bound follows. All low degrees, including the complete shell resonant space, remain outside this selected inversion rather than being deleted from the nonlinear data.

The signed recurrence assertion for T_l is reconstructible exactly: T_(l+1)=T_l-a_l T_(l-1), a_l=A²/((2l-1)(2l+1)). Starting with 0<T0<=T1, strong induction and the telescoping sum give T_n>=T1(1-sum a_l)>T1/2>1/4 and T_n<=T1 for n>=1. This verifies the author's compressed induction, and the subsequent parity/cancellation estimate has a positive exact margin.

The actual outgoing remainder trace gives |eta_l|<=C(delta²+|epsilon|delta)(kR)^(l+1)/D_l. Its H^(1/2) bound is stronger than needed for the individual normalized L² coefficient bound. This is a genuine physical transfer gain, absent for a freely prescribed L² far-field residual.

On one parity choose the largest l with D_l<=eta^(-1/3). The next same-parity factorial gives eta^(-1/3)/((2l+1)(2l+3))<D_l. Since D_l>=l! and l tends to infinity, l=o(log(1/eta)); any fixed exponential times polynomial in l is eta^(-o(1)). Dividing the exact inequality by eta D_l yields the three powers gamma-2/3, 2gamma-4/3, and gamma-1/3, each up to o(1). All are positive for every gamma>2/3, including gamma>=1. The mixed term was retained separately, so no invalid domination delta²>=eta delta is used.

## Reproducibility and limitations

`nonlinear_rate_exact_checks.py` independently expands the Hankel polynomial over exact Gaussian integers and checks coefficients through degree 20, its recurrence, final coefficient, and rational exponent examples. It supports algebraic auditing; the all-degree argument is the mathematical recurrence above. Native theorem search was executed and returned no applicable theorem; no result from those search hits is imported. The source statement of Kirsch's theorem is for real C² deformations of bounded connected C² sound-soft obstacles in dimensions two or three with fixed k and plane incidence; its physical derivative is the outgoing field with trace -(deformation dot nu) partial_nu U. The full proof was read. The actual seed extension uses linearity in the incident field, and the stronger Taylor estimate is the candidate's direct Banach argument.

First open local arrow for this frozen version: explicitly connect the material Taylor derivative to the Eulerian outgoing field before applying the physical modal formulas. Independently of that repair, the first open original arrow remains an actual-plane static exclusion for arbitrary unchanged smooth obstacles without this auxiliary seed and rate hypothesis, or an exact admissible original counterpair.
