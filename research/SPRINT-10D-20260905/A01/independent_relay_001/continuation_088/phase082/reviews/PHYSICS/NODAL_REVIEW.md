# Independent PHYSICS audit: full-incidence nodal return

RH_MODE=RETHLAS_ONLY. NONAUTHOR independent physical and analytic review. The complete immutable proof `tasks/R6/NODAL_FULL_TAIL_RETURN_PROOF.md` was read and bound to SHA256 `f58cc4ddfec017dcf1f9802e360da4ec9307513ba4d4020f6100831278e71ecf`. A byte-identical copy is under `NODAL_FROZEN_INPUT/`. The complete `SHAPE_ANALYTICITY_DEPENDENCY.md` was also read for source context. No prior verdict is used as a premise; the current proof's explicit operator argument is reconstructed below. Its historical narratives are not needed for the selected theorem.

Assessment: no physical or analytic gap was found in the scoped full-response upper estimate. The exact auxiliary equality and both full-incidence restoration operators are legitimate. No zero or nonzero conclusion for the restored residual follows from this audit. No author file, verifier, child agent, Git, Goal, service, or external model session was used or changed.

## Statement, hypotheses, and dependency boundary

Fix k>0, d in S2, A>0, n>=1, B>0, m>=5, and 0<beta<1. Let a=A/k and b=(A+n pi)/k, and let the two actual obstacles be the complete small real nodal graphs constructed from U0+eta V_N. The incident plane p=exp(ik x dot d) has coefficient one in its definition. The actual full incident family is I_eta=B j0+eta(p-B j0); it is the original plane only at eta=1.

For eta>0 small, N is minimal with D_N=(2N-1)!! >= eta^(-1/2). The selected conclusion is: for every tau>0 and all sufficiently small eta, the two graphs are distinct nested smooth admissible obstacles, their C^(m,beta) displacement norms are at most eta^(1/2-tau), and their complete actual far-field difference for I_eta is at most eta^(2-tau). They have exactly equal complete far fields for the auxiliary entire incidence I_(eta,N)=B j0+eta(p_N-B j0).

The carrying dependencies are elementary spherical expansions, the uniform nodal contraction, Sobolev trace and compact embedding on fixed smooth annuli, coercivity/Fredholm theory, constant-coefficient unique continuation, and the explicitly proved perturbation estimate for the two exterior operators. The separate real-analytic far-field source theorem is not needed to replace any of these steps. No interior nonresonance hypothesis is being imported.

## Exact incidence, degree zero, singularities, and normals

Write e^(iA)=c+i s and alpha_l=(2l+1)i^l-B delta_(l0). Direct algebra gives

    e^(-iA)[Re(e^(iA)alpha_l) j_l+Im(e^(iA)alpha_l) y_l]
      -alpha_l j_l
      =-i e^(-iA) Im(e^(iA)alpha_l) h_l.

Thus the right side is outgoing, and the entire incoming term is exactly p_N-B j0. In particular alpha_0=1-B. This is essential for B=sqrt(4pi): omitting the subtraction adds the unwanted incoming eta B j0. The independent exact test checks the identity coefficientwise in the arbitrary real symbol B, so it does not substitute B=1 or a floating approximation to sqrt(4pi).

The seed has U0-I0=-i B e^(-iA) sin(A) h0, and its normalized radial derivatives are B/a and (-1)^n B/b. Both are nonzero. The (-1)^n sign must be retained when n is odd; the candidate does retain it in its definition h_j^N=-V_N/U0'. Both obstacle material normals at the reference spheres point in the positive radial direction.

Each finite V_N is smooth on r>0; every singularity of its outgoing correction is at the origin. Small radial displacements preserve positive inner radius and strict separation. Hence the origin is inside both solids, and the finite field solves the homogeneous Helmholtz equation throughout each complete actual exterior. Its zero trace is imposed on the entire graph. The same outgoing correction therefore is the actual scattered field for the auxiliary entire incidence on both obstacles, by exterior uniqueness. This is exact auxiliary full-data equality, not projected boundary equality.

## Collar estimates and uniform nodal implicit argument

I checked the Neumann-series signs and ratios in section 1. With the leading factor -D_l z^(-l-1), the terms of the displayed sum through r=l are positive. The first negative coefficient is -1/[2^(l+1)(l+1)!D_l], and the next relative coefficient ratio is 1/[6(l+2)]. The positive-part ratio is at most z^2/(2l). These facts give both a fixed-interval upper estimate and the lower bound |y_l(z)|>=D_l/(2 z^(l+1)) for all sufficiently large l. Finitely many earlier orders are harmless for the upper estimates; lower estimates are only used after a threshold.

Finite radial derivatives use neighboring-order recurrences. Angular derivatives and one extra derivative for the Holder seminorm contribute only fixed polynomial powers of l. They are absorbed into fixed K^l. Summing to N yields M_N<=C K^N D_N in the required collar C^(m+1,beta) norm. The constants depend on fixed positive-radius collars, which may be chosen small enough that the seed derivative has no zero there.

For the real normalized nodal equation, the derivative with respect to h is multiplication by

    e^(iA) U0'(r_j+h)+eta e^(iA) partial_r V_N(r_j+h,omega).

On a fixed small C^(m,beta) ball, its difference from the invertible constant multiplier at h=eta=0 is bounded in operator norm by C(||h||+eta M_N). Composition and multiplication in that norm require at most the stated collar C^(m+1,beta) norm. Each finite V_N is smooth, so differentiation of this composition is valid; uniform bounds on higher orders are not silently assumed. Division by the constant multiplier produces a contraction on a ball of radius C eta M_N whenever eta M_N is small. This proves the claimed graph bound uniformly in N. Pointwise radial monotonicity in the chosen collars also identifies the whole nearby nodal surface with this graph. Its actual smoothness follows from the ordinary smooth implicit function theorem for each finite N.

Taylor expansion of the same equation gives the stated O(eta^2 M_N^2) difference from eta h_j^N. It does not provide a uniform o(eta) error at the selected growing cutoff, and the candidate does not use it that way.

There is one notation qualification in section 2: phase reality is stated for real eta, whereas the following smallness condition eta M_N<c and upper bound C eta M_N are meaningful as written for eta>=0. This is the domain explicitly used by the selected theorem in section 5. If those intermediate estimates were intended for negative eta too, they would require |eta| instead. I do not extend their scope to negative activation and do not treat this as a gap in the positive-eta theorem.

## Exact outer forcing and the two actual exterior operators

At S_R the outgoing normal convention is +partial_r and Lambda_R has multiplier k h_l'(kR)/h_l(kR). The Wronskian gives

    (partial_r-Lambda_R) j_l(kr)|R
      = k[j_l'-j_l h_l'/h_l]
      =-i/[k R^2 h_l(kR)].

The sign and physical k,R factors are correct. Multiplication by (2l+1)i^l gives every coefficient of the complete incident tail forcing g_N. The H^(-1/2)(S_R) norm is computed with the exact Legendre norm and its Sobolev weights; its entire infinite sum is bounded by C K^N/D_N. The small quantity is this actual outer forcing. The plane's incident angular measure is atomic, and no small angular L2 density or free source parameter is introduced.

For either reference annulus separately, the variational form has the boundary term -<Lambda_R u,v>. The finite positive Hankel modulus polynomial implies Re(h_l'/h_l)<0. The Wronskian implies Im lambda_l=1/[kR^2|h_l(kR)|^2]>0. Also |lambda_l|=O(l+1), by the fixed-radius estimates and a neighboring-order derivative recurrence. Adding (k^2+1) times the L2 pairing therefore yields a bounded coercive form on the zero-inner-trace H1 space. The original form is a compact perturbation and has Fredholm index zero.

For an element of its kernel, the imaginary identity is a sum of nonnegative outer modal trace terms and forces each coefficient to vanish. The weak equation then gives zero outer normal trace as well. Zero extension through the outer sphere and unique continuation imply zero throughout the annulus. This proves invertibility at every real positive k, without an interior eigenvalue exclusion.

The fixed collar pullback is the identity near S_R. Its interior coefficients differ by O(||h||C1), whereas the exact DtN operator and forcing are unchanged. A Neumann series supplies a uniform inverse and the resolvent estimate ||A_h^(-1)-A_0^(-1)||<=C||h||C1. To identify these solutions with physical scattering, subtract the entire incident t: the outer forcing relation says exactly that the normal trace of U-t equals Lambda_R times its trace. The outgoing extension therefore matches across S_R. No material derivative or arbitrary boundary loading is substituted for an actual incident response.

For the same entire incident t, the outer trace of the difference between the deformed and reference total fields is the trace of an outgoing field, because their incidences cancel. Its complete far field is a bounded linear image of that trace. This proves section 3's estimate (13) separately for the inner and outer obstacles. Both operators are retained in the restoration step.

## Full tail restoration, threshold, and rate

Exact auxiliary equality and incidence linearity give the exact identity

    Delta_(eta,N)=eta(F_(D_a)[p-p_N]-F_(D_b)[p-p_N]).

For a reference ball, multiplication of the scattered outgoing coefficient -(2l+1)i^l j_l/h_l by the Hankel far-field phase (-i)^(l+1)/k gives the candidate's +i(2l+1)j_l/(k h_l). Its complete tail is bounded by C K^N/D_N^2 in L2. Adding and subtracting both reference-ball responses then gives

    ||Delta|| <= C eta K_1^N/D_N^2
                  +C eta delta K_2^N/D_N
              <= C eta K^N/D_N^2+C eta^2 K^N.

The second term includes the feedback of the full infinite restored tail on both actual deformed obstacles. It is not set to zero or replaced by a free modal error.

Minimality of N gives D_(N-1)<eta^(-1/2)<=D_N and D_N<(2N-1)eta^(-1/2). The direction of this threshold is correct. From log D_(N-1)>=log((N-1)!), it follows that N/log(1/eta) tends to zero. Thus (2N-1)K^N=eta^(-o(1)), eta M_N tends to zero, and the uniform nodal construction is available at this moving cutoff. Substitution yields the graph and full-response bounds claimed for every fixed tau>0, absorbing the fixed constants by shrinking eta further.

These are upper bounds. They supply neither a lower displacement bound nor a zero/nonzero conclusion for the full restored residual. In particular delta^2=o(eta) is not established at this cutoff; no exclusion requiring that condition can be invoked from these estimates.

## Reproducibility, source evidence, and first open arrow

`NODAL_exact_checks.py` verifies the source SHA and preserves its bytes, then runs exact rational/Gaussian-rational algebra and integer tests. The saved output checks the degree-zero identity for arbitrary B, the Hankel modulus polynomial through degree 20, DtN signs and Wronskian scale, reference-ball far-field phase, Neumann-series coefficients, nine minimal cutoffs from eta=10^(-2) to eta=10^(-512), and exact threshold equality cases. These checks are supporting algebra, not a numerical scattering certificate. The all-N and operator arguments were independently reconstructed above.

The actual native theorem-search response is preserved in `NODAL_SEARCH_RAW.json`. It supplied no new applicable theorem and none was imported. The complete source-context audit supplied by R6 was read, but its verdict and the external analyticity theorem are not carrying premises of this review. No historical result or consensus substitutes for the explicit current proof.

No unsupported line was found within the selected bounded theorem. First open original arrow: control the coupled complete physical two-wall continuation to eta=1 with the entire restored tail and admissible actual obstacles. The current near-seed rate does not establish that continuation, a full-incidence exact pair, or original uniqueness. Original target unresolved.

Terminal verdict: CHECKPOINT.
