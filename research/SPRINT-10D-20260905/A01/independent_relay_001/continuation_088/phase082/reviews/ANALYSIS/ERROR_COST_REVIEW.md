# C088 ANALYSIS independent review of the actual error-cost law

Terminal verdict: CHECKPOINT.

RH_MODE=RETHLAS_ONLY. History-aware independent nonauthor review. No unsupported implication was found in the exact frozen selected theorem. This is an audit of a local auxiliary-incidence theorem, not external-verifier acceptance, a numerical PDE certificate, or the original plane-wave result.

## Exact inputs and selected scope

The complete candidate read was `phase_082/tasks/R1/ACTUAL_ERROR_COST_PROOF.md`, SHA256 `d69b49edd62117ab60c9c2db7980f55b094f0b27e672606e63749ca3201b9b02`.

The complete carrying return proof was then read: `phase_082/tasks/R6/NODAL_FULL_TAIL_RETURN_PROOF.md`, SHA256 `f58cc4ddfec017dcf1f9802e360da4ec9307513ba4d4020f6100831278e71ecf`. Its entire nodal construction, fixed forcing norm, exterior inverse and restored-tail argument were checked. Its historical provenance paragraphs are not independent premises of the present estimate. The candidate reconstructs the needed argument with the 4pi far-field normalization and its own literal-budget cutoff.

For the earlier E-family comparison, the complete previously read proof `ACTUAL_ONE_STEP_CONTRACTION_PROOF_V3.md` at `5a2f93fb9db582d1436a48bbc685299489da6a462c7f681dc4a43919aa9d32b3` supplies the actual graph and full residual bounds. The previously read `NONLINEAR_RATE_BARRIER_PROOF_V2.md` at `39ac33a6b4ca4ae8b407d7ccf260a464db2d6711564cbf0871e5913b8a593cff` provides context; the error-cost proof reproduces its carrying physical estimates rather than using its verdict.

Fix the specified radial same-data seed, k,d, actual incidence I_epsilon=(1-epsilon)I0+epsilon p_d, a fixed C^(m,alpha) real graph norm with m>=5 and 0<alpha<1, gamma in (2/3,1), and C0>0. The class consists of arbitrary real C-infinity graph pairs in the fixed small chart with total norm delta<=C0|epsilon|^gamma. The claim is a uniform lower bound c_tau |epsilon|^(3-2gamma+tau) for the complete actual residual and matching logarithmic upper witnesses in that same literal class. Its positive infimum has logarithmic exponent 3-2gamma. Neither a minimizer nor an exact equal-data pair is asserted. The full-error exponent of the earlier E family is 3/2.

## Fixed physical solution map and remainder

The enclosing-sphere DtN proof is valid for every fixed positive k. The exact positive Hankel modulus polynomial makes Re(H_l'/H_l) negative; the recurrence and fixed-radius upper/lower bounds give |H_l'/H_l|=O(l+1). Thus the DtN is bounded H^(1/2) to H^(-1/2). Adding the indicated positive mass term makes the real part of the variational form coercive, and the removed mass term is compact by the bounded-domain H¹ to L² embedding. The imaginary DtN eigenvalues are strictly positive for every degree. In a kernel vector their nonnegative weighted sum vanishes, so each outer trace coefficient vanishes; no uniform positive lower bound on those eigenvalues is needed. The weak outer normal trace then also vanishes, and zero extension plus constant-coefficient unique continuation proves a trivial kernel. Fredholm index zero gives the required inverse.

The collar map is the identity near the fixed outer sphere. Its coefficients are analytic in the real graph parameters as bounded multipliers, and the inverse Neumann series gives a common radius and uniform derivatives. The material derivative is correctly converted to the Eulerian field by subtracting E_j h dot grad U0; it has the physical boundary value -h q_j and agrees with the material derivative near the outer sphere. This identifies the same first variation in the actual modal equation and outer-trace Taylor estimate.

Consequently the subtracted difference is an actual outgoing remainder outside the enclosing sphere, with H^(1/2) trace bounded uniformly by C(delta²+eta delta), eta=|epsilon|. This is valid throughout the fixed graph ball before any degree is selected, including arbitrary nonaxisymmetric smooth graphs with only their stated X norm controlled. The bounded trace-to-far-field map follows from the reciprocal Hankel multipliers. No interior-shell inverse or spectral restriction is used.

## Unequal outgoing coefficients and the universal lower bound

The proof retains the complete actual discrepancy. In each selected normalized real zonal degree, the phase-normalized equation is

    u_l f_(a,l)+v_l f_(b,l)
      =epsilon z_l+exp(iA)(t_(Delta,l)-t_(E,l)).

The sign is correct for Delta=F_a-F_b. In particular t_(Delta,l) has not been set to zero. The two control coefficients are real because the graph functions and the chosen harmonic are real.

The real two-column determinant equals Q_aQ_b times the radial Bessel determinant divided by |H_A|²|H_B|². Its inverse first-row norm is exactly |H_A|²|H_B|/(Q_a|Delta_l^rad|). The large-degree determinant lower bound and Hankel upper estimates give C^l polynomial(l)D_l³. The explicit first target coordinate is -Re(exp(iA)c_l conjugate(H_A))/Q_a. One fixed parity has its Neumann contribution bounded below, with the regular j_l contribution strictly too small to cancel it. This gives |f_l*|>=cD_l. Low resonant systems are not inverted or excluded from the graph class.

The outgoing remainder trace supplies |t_(E,l)|<=C(delta²+eta delta)(kR)^(l+1)/D_l. In contrast, the actual full residual coefficient obeys |t_(Delta,l)|<=k||Delta||_2/(4pi). These are different estimates for different physical objects. Applying the real inverse row and combining them yields exactly

    c eta D_l <= C delta
      +C C2^l polynomial(l)D_l²(delta²+eta delta)
      +C C3^l polynomial(l)D_l³ R.

This necessary scalar projection of the complete physical equation is valid without data equality, without a finite incident truncation, and without controlling a Dirac Herglotz density in L².

For fixed gamma,C0,tau, choose 0<s<min((3gamma-2)/2,tau/4) and a_*=1-gamma+s. The largest surviving-parity degree with D_l<=eta^(-a_*) also satisfies D_l>eta^(-a_*)/((2l+1)(2l+3)). It tends to infinity with l=o(log(1/eta)); fixed exponential and polynomial factors are subpowers of eta. After division by eta D_l, the control, quadratic and mixed terms have the respective powers

    s,   3gamma-2-s,   2gamma-1-s,

up to a vanishing loss. All are strictly positive. Their constants and the degree depend only on the fixed budget and chart, not on the individual pair. They can therefore be absorbed uniformly over the entire class, leaving R>=c eta/(C3^l polynomial(l)D_l²). Since tau-2s>0, the subpower factor is eventually bounded by eta^(-(tau-2s)). The upper bound on D_l then gives precisely R>=c_tau eta^(3-2gamma+tau).

The strict margin at gamma>2/3 is essential. The proof makes no critical-endpoint assertion and does not replace a real graph by arbitrary complex wall loading. Either sign of real epsilon is allowed, since all uniform bounds use eta and the exact signed equation is retained until the absolute-value estimate.

## Actual nodal witnesses and restoration of the entire incidence

The finite field U0+epsilon V_N has a single constant phase and is real after multiplication by exp(iA). Direct subtraction writes it as the entire truncated incidence I0+epsilon(p_N-I0) plus a finite outgoing sum singular only at the origin. The l=0 subtraction is correctly retained. Both reference radial derivatives are nonzero.

Fixed collars avoid the origin. The spherical recurrences and finite angular derivative bounds give ||V_N||_(C^(m+1,alpha))<=C K^N D_N uniformly in N. For the real nodal graph equation, its graph derivative differs from the nonzero constant reference multiplication by at most C(||g||_X+eta||V_N||_(C^(m+1,alpha))). This is a genuine bounded operator estimate in the Hölder graph algebra. A fixed-point argument gives real graphs of norm at most C_G eta K^N D_N whenever that quantity is small. The finite smooth field has nonvanishing radial derivative on these graphs, so ordinary local implicit differentiation makes each graph C-infinity. The argument works for negative epsilon as well.

Smallness makes both whole walls positive, strictly separated and smooth, with connected exteriors, and places the origin inside both solids. The singularities of the finite outgoing field are thus inside the materials. Exterior uniqueness identifies this as the actual total field for the auxiliary truncated incidence and proves complete far-field equality for that incidence alone.

On the same graphs the restored actual difference is exactly epsilon times the difference of the two actual responses to t_N=p_d-p_N. The forcing of the full tail on the fixed outer sphere is (partial_r-Lambda)t_N. Its regular-mode multiplier is exactly -i/(kR²H_l(kR)), with all plane coefficients and Sobolev weights retained. Summing the complete series gives ||forcing||_(H^(-1/2))<=C K^N/D_N. No incoming-density norm is substituted.

The fixed-domain inverse identity gives a uniform geometry-response difference bounded by C||g_j||_(C¹)||forcing||_(H^(-1/2)). The total-field difference has outgoing continuation because its common incidence cancels. The reference-ball tail response has the stronger complete bound C K^N/D_N². Adding and subtracting both ball responses, and retaining the actual shape feedback, gives

    R_N<=C_R(eta K^N/D_N²+eta²K^N),
    delta_N<=C_G eta K^N D_N.

One fixed enlarged K>1 can dominate the several earlier exponential constants and their products in both inequalities. It is chosen before epsilon or the cutoff; no cutoff-dependent constant is introduced. These are actual responses to the full mixture I_epsilon, not equality under a retained finite incident expansion.

## Literal budget, infimum and logarithm signs

Choose N maximally with K^ND_N<=T=(C0/C_G)eta^(gamma-1). Since gamma<1 and C0>0, T tends to infinity and N is defined and tends to infinity for every sufficiently small eta. The construction is small enough because eta K^ND_N<=constant eta^gamma. It satisfies the literal bound delta_N<=C0 eta^gamma and eventually the strict chart bound delta_N<delta0.

Maximality gives

    T/[K^(N+1)(2N+1)]<D_N<=T/K^N.

It also gives N=o(log(1/eta)). Substitution into the actual tail term yields eta^(3-2gamma) times a fixed constant and K^(3N+2)(2N+1)². The second term eta²K^N is higher order because 3-2gamma<2. Hence, for every rho>0, these same literal-budget witnesses have R_N<=C_rho eta^(3-2gamma-rho). They attain the optimal logarithmic exponent, not necessarily the numerical infimum.

Let p=3-2gamma. The nonempty class contains the reference balls. The uniform lower bound and one actual witness give

    0<c_tau eta^(p+tau)<=E(eta)<=C_rho eta^(p-rho).

Thus the infimum is strictly positive for all sufficiently small nonzero epsilon, with no compactness or minimizer invoked. Since log eta is negative, the correct inequalities are

    p-rho+log(C_rho)/log eta
      <=log E/log eta
      <=p+tau+log(c_tau)/log eta.

Taking limits and then tau,rho to zero proves the stated exponent. The directions of both inequalities in the source are correct.

For the general nodal cutoff without the K factor, the cost is eta^(gamma-o(1)), so the lower bound is applied with each fixed smaller gamma' in (2/3,gamma), never directly with an unavailable literal gamma budget. Letting gamma' increase to gamma gives the exact full-residual exponent. Applying the same argument to the previously proved E-family graph and residual upper bounds gives its exact full-error exponent 3/2.

The witness-cost sharpness argument is also correctly directed. If delta<=eta^(gamma+t) on a sequence, with 0<t<1-gamma, the lower bound with exponent gamma+t and tolerance t/2 gives R>=c eta^(p-3t/2). The known witness upper bound with tolerance t/2 gives R<=C eta^(p-t/2). Their ratio would grow like eta^(-t), a contradiction. Thus eventually delta>eta^(gamma+t). Combined with the cost upper bound and the sign of log eta, this gives log delta/log eta tending to gamma. It concerns only the explicit witness families and asserts no universal minimum-cost pair.

## Exact checks, evidence history and limits

The referenced exact-check files were not yet present at the first attempted read. The reviewer reported that evidence issue immediately; R1 then saved and executed them without changing the frozen proof. They were subsequently read completely and replayed successfully before this final review.

Author script SHA256: `31d6715178de04ab40d8e50d1b7f7a8f3dbc165c58cae2e4fa66a19c473b2a4a`. The reviewer copy ERROR_COST_EXACT_CHECKS.py changes only the output log filename so writes remain within this assignment; its SHA256 is `991ae61405e35da54cd6a74df716b5d693ebcbc3373bcb5d2c56a03775375bf5`. The replay log matches the author's log byte for byte, SHA256 `23964d0e71dc13257c8c4686d99188154f92ce29be331850f5b0d495798bda41`. It checks forty unequal-data real inverse identities with nonzero discrepancies, exact exponent arithmetic, twenty-five literal-budget cutoffs and logarithmic cost-contradiction signs. These are finite exact algebra tests; the physical and uniform proofs above do not follow from those tests alone.

The complete previously read primary first-derivative source is Kirsch, *The domain derivative and two applications in inverse scattering theory* (1993), paper_id Kirsch1993DomainDerivative, theorem_id Theorem 2.1 and Remarks (a),(b), DOI 10.1088/0266-5611/9/1/005, no arXiv id: for a bounded connected C² sound-soft obstacle in dimension two or three, fixed positive k and plane incidence, real C² boundary deformations have the far-field derivative of the outgoing Helmholtz solution with trace minus normal displacement times the actual total normal derivative, with compact-exterior physical differentiation. Balls satisfy its assumptions, and the radial Herglotz seed follows by linear superposition. The stronger uniform inverse and nodal-tail estimates are explicitly proved in the candidate and R6 source. The fresh native lookup returned no carrying result; its raw output is preserved in ERROR_COST_SEARCH_RAW.json and none is imported.

No unsupported line is identified within this frozen selected theorem. The endpoints gamma=2/3 and gamma=1 and the zero budget C0=0 are outside its statement. No minimizing shape or finite-regularity relaxation is inferred. The first open original arrow remains an admissible complete-response result for the original coefficient-one plane, without the small auxiliary-activation hypothesis. The exact local error-cost law does not close that arrow. Original status: UNRESOLVED.
