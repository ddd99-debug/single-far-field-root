# R26 actual covariance — whole-attempt advice

ADVICE_ONLY. Independent bounded reading by sub67, 2026-10-23 UTC. This is neither a fact nor a native verification verdict. The object reviewed is the complete R26 author attempt, not a proposed replacement theorem.

I found no substantive mathematical error in the partial results claimed by this packet. Its incomplete status accurately identifies the first missing quantitative input in its chosen argument: a real lower comparison for the actual signed three-order covariance. The complete incoming/outgoing inverse argument does address the earlier free-kernel-to-physical-solver gap. It does not establish a nonzero real shape pairing. Neither actual J0 nor actual Jminus is certified positive, and no physical noncontrollability result follows.

The only wording clarification I recommend concerns the distinction between global vanishing of the adjoint density and vanishing of one cutoff integral. It is explained below; it does not invalidate the achieved radiation estimates or create a purported flaw in an endpoint the author never claims.

**Object, native status, and complete reading.** The natural report is [20261023T061506Z.md](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/worker_report/stage11r2a/20261023T061506Z.md). The packet is [round26_actual_covariance](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11r2a/results/real_residual_closure_20261022/round26_actual_covariance/WHOLE.md). I read the entire natural report, S.md, P.md, RESULT.md, SOURCE_READINGS.md, FAILURES.json, SELF_AUDIT.md, STATE_DELTA.json, ARTIFACTS.md, SOURCE_BINDING.json, GM_BINDING.json, REPORT_BINDING.json, and the checksum manifest. In particular, P.md lines 1–548, including every lower-bound attempt in §7 and the final limitations in §8, were read. This was not a reading of S/RESULT alone.

A fresh native gm_get returned entry d7f6a705a8e185bb, authored by stage11r2a at 2026-10-23T06:13:54.062248+00:00, kind proof_attempt, status unverified, fact_id null. Its complete evidence string equals WHOLE.md exactly: 43,650 characters, 43,789 UTF-8 bytes, 917 lines. Each of the five embedded components—S.md, P.md, RESULT.md, SOURCE_READINGS.md, FAILURES.json—also equals its standalone file exactly between the wrapper markers. Thus the full 43,650-character author object, including its failure analysis, is covered by this reading. The native verifiable flag is not acceptance.

**Accepted-source scope.** Fresh native fact_get(with_proof=true) responses were obtained for affc6ad13adab66d, be009316fe50f7a8, and 9c6765dbbdd8695f. All six saved statement/proof snapshots in the packet equal those native strings with exactly one terminal LF added. Their historical AUTHOR headings do not supersede their presence in the accepted fact graph. My use and reading boundaries were:

| Accepted source | Reading in its bound snapshot | What carries R26 |
| --- | --- | --- |
| affc6ad13adab66d | Whole statement, lines 1–316; proof lines 1–82 and 304–353 | Original B/C, already fixed delta and theta_star, c_del≠0, r_D, L, exact master X and FF4, and the source scale. The proof passages confirm separated observer bounds and the exact leading residual. |
| be009316fe50f7a8 | Whole statement, lines 1–168; proof lines 1–193 and 325–404 | The actual continuation W on all G_C, axisymmetry, the physical-area Poisson/Green convention, separated kernel bounds, and the fixed exterior inverse. |
| 9c6765dbbdd8695f | Whole statement, lines 1–121; proof lines 161–414, 864–1005, and 2150–2193 | Complete fixed-domain inverse, full sphere operator, exact Hankel formula, Green/Poisson normalization, actual derivative -P_B(q_B f), and fixed-support ambient maps. |

The remaining portions of those large accepted proofs were retrieved and byte-bound, not newly read in full or independently reverified. Their cavity/transmission, generic transversality, and historical uniqueness conclusions are not additional premises of this review. I consulted R25 S.md lines 42–125 solely to identify the original cutoff tests and their conditional downstream interface; R25 is not treated as an accepted predecessor. N53, sub65 advice, and any other unverified author result are not predecessors here. No new literature premise was introduced.

**Fixed source and real phase band: supported at author scope.** The source remains

    theta0 = theta_star + pi,
    ybar = Y_C(theta0, pi),
    c = J_C(theta0) g(theta0) != 0,
    L = c P^C_ybar + r_D P_C g.

The affc statement fixes the orthonormal coordinates with e3=d before defining the observer. R26 therefore uses the same coordinates for its Cartesian derivatives. It retains the original unit plane, complete complex FF4, actual q_B, and the already fixed delta. There is no source or phase reselection.

P§1 correctly applies zero-Cauchy-data uniqueness to the real homogeneous field h=Re(conj(c)U_B). If both its zero Dirichlet trace and its normal derivative vanished on an open wall piece, the zero extension through a smaller piece would solve Helmholtz distributionally. Interior analyticity and connected-exterior continuation would give h=0. The original plane on x=td contradicts this, since Re(conj(c)e^(ikt)) attains |c| along an unbounded sequence and the scattered term is O(t^-1). Axisymmetry then excludes vanishing of a_c=Re(conj(c)q_B) on any nonempty meridional interval.

Consequently a smaller compact interval I inside the chosen meridional band can satisfy |a_c|≥a_*>0. This is a fixed-data qualitative constant, independent of n,h. It does not claim a favorable phase at the normal projection of ybar, replace g by -delta q_B, or prove a favorable phase for the covariance itself.

**Full inverse radiation transfer: supported at author scope.** P§§2–3 use the auxiliary sphere R=60/k, outside both bodies and the unchanged A_plus. The exact sphere difference is

    lambda_l^+ - lambda_l^- = 2i / (k R^2 |h_l(kR)|^2).

The finite Hankel factorization, the product-deficit bound, and the exponential-series tail give B_l(z)=exp(-iz)+O(1/l) at fixed z. Thus |h_l(z)| has the required double-factorial lower bound for large l, with all finitely many small orders retained. Taking the supremum over every l≥m, with the fixed Sobolev weights, yields the stated exp[-2m log(m+2)+A(m+1)] operator bound. No finite angular truncation or large-k asymptotic is substituted.

For each E=B,C, the reference Laplace form is coercive; the mass and sphere differences are compact; full outgoing flux and unique continuation remove the kernel. The incoming inverse follows by complex conjugation. Both are inverses of the entire fixed-domain weak operator, with constants allowed to depend on the actual body. Their sector preservation is a symmetry of the equations and auxiliary spaces, not an assumption that the master X norm is rotation invariant.

For smooth real data in the cosine sector, the sign and placement of the operators in P(15)–(16) are correct:

    u^+ - u^- = (A_E^+)^-1 gamma_R^*
                  (Lambda_R^+ - Lambda_R^-)
                  gamma_R E_E^- f.

Here the weak boundary brackets use the trace duality consistent with the displayed volume form, linear in the operator argument and conjugate-linear in the test trace, as in accepted 9c Part II.1. This is distinct from the first-conjugate X inner product. The identity contains the complete incoming solve and the complete outgoing inverse separately for B and C. It does not infer a physical estimate from the free Green kernel or assume a uniformly conditioned family of degenerating bodies.

**Distributional source passage: supported at author scope.** The source action

    mu^E_(m,theta)(test)
       = integral cos(m psi) test(Y_E(theta,psi)) dpsi

has total variation bounded independently of m. Its theta derivatives have fixed distributional order and corresponding uniform test-function bounds. Its boundary trace is delta(eta-theta)cos(m phi)/J_E(theta); the Jacobian belongs here because the kernel is normalized by physical surface area. The real mollifiers can be taken with this physical-area normalization and within the same cosine sector.

The separated Green/DtN representation gives smooth kernel bounds at every fixed source and observer derivative order on S_R and A_plus. Hence the sphere traces of the mollified incoming fields converge in the needed Sobolev spaces even though their singular-wall H^(1/2) norms need not remain bounded. Applying the bounded weak inverse to the right side of P(15) makes the DIFFERENCES converge in H^1 with zero whole inner trace. Local convergence of the individual Poisson representations identifies that limit with V_m^+−V_m^-. The proof does not apply an H^1 inverse directly to an unbounded sequence of point-source lifts. The same argument handles any fixed number of meridional source derivatives.

Interior estimates on the fixed annulus therefore give the stated two-factorial-scale upper bound for Im V_m. For the C columns the analogous collar estimate at Sigma is valid because the original positive separation delta is retained. Constants may be large and are not asserted uniform as delta changes.

**Full FF4 and exact Cartesian neighbors: supported at author scope.** The sphere trace-to-FF4 multiplier is 4pi(-i)^(l+1)/(k h_l(kR)), in the indicated common harmonic normalization. It supplies one exp[-m log(m+2)+A(m+1)] factor for each outgoing column in the far-field covariance. Their product has the claimed two-factorial-scale decay. R26 correctly does not assign an outgoing FF4 to the standing field Im V_m or identify conjugation of an outgoing field with preservation of its radiation condition.

I checked P(21) by substituting the displayed formulas for xx,xy,yy. For the once-counted mixed derivative the coefficients 3/16, 1/2, 1/16 are correct. The last pair of terms couples D_+^2 to D_-^2 and conversely, producing shifts ±4. The remaining volume terms and the full covariant sphere norm preserve azimuthal order. Reflection makes cosine and sine columns orthogonal in this exact norm. The positive-order exception n+m=4 remains at low order; it is excluded only from the formula explicitly restricted to odd m≥5.

The smooth source-circle expansion is convergent in the complete observation space, including the full far field and fixed source derivatives. Its physical-area normalization gives

    L_- = -(c/pi) sum_(n odd, n>=1) U_n,
    Gamma_m(theta) = sum_(n=m-4,m,m+4)
                        <U_n, V^B_m(theta)>_X.

The passive axisymmetric term cancels under the exact half-turn. The resulting m-th coefficient of <L_-,P^B_y> is -conj(c)Gamma_m/pi^2. No diagonalization of the master norm has been silently used.

For the volume covariance, Im<u,v>=<Re u,Im v>−<Im u,Re v>, so the full-inverse estimates bound every required derivative pairing. For FF4, the product of the two separate outgoing estimates bounds the entire pairing. Replacing m by m±4 costs only fixed polynomial factors and an enlargement of the linear exponential constant. This supports

    ||T_m||_C^j <= C_j exp[-2m log(m+2)+A_j(m+1)],
    Gamma_m = S_m + i T_m.

It remains an absolute upper estimate, with no lower denominator or relative phase control.

**Exact real pairing and first unpaid input.** With the first argument conjugate-linear and f real, P(26) gives

    (v,Kf)_R = integral_Sigma f b_v dS,
    b_v = Re(q_B <v,P^B_y>_X).

Writing conj(c)q_B=a_c+i b_c gives the precise coefficient

    [b_Lminus]_(cos mphi) = -beta_m/pi^2,
    beta_m = a_c S_m - b_c T_m.

The source conjugation, minus sign, and pi factors agree. On I, the reverse triangle inequality gives P(28), so the strict comparison

    a_* ||S_m||_L2(I)
       > ||b_c||_Linf(I) ||T_m||_L2(I)

would certify beta_m≠0. A fixed exponential real lower bound on an unbounded odd sequence would suffice against the proved factorial upper bound. No such lower bound has been established. This comparison is sufficient, not necessary: an independently established nonzero beta_m could also resolve this particular test without that asymptotic lower estimate. Neither kind of certificate is present.

Conditional on a nonzero beta_m, the proposed real profile f_m=−zeta beta_m cos(m phi) has the exact positive pairing

    (L,Kf_m)_R = (1/pi) integral J_B zeta beta_m^2 dtheta.

Its finite C^j bounds follow on the fixed torus, and its collar extension can be identity near C and outside |x|<44/k. The ambient diffeomorphism argument and the accepted shape derivative apply. This is a valid conditional conversion into a physical direction. It is not a constructed nonzero direction, a priced finite step, or a proof of positive J0/Jminus.

For wording precision, P§6 assumes b_Lminus vanishes globally when deriving

    S_m = (b_c/a_c) T_m on I.

That implication is correct. S.md's phrase “If Jminus vanished globally” should be read as this explicit density hypothesis. A single fixed Jminus=integral chi b_Lminus^2 equal to zero directly gives only vanishing on the positive core of chi. Promoting that to global density vanishing would require a further continuation argument or an explicitly global testing family; the smoothness statements alone do not supply it. Similarly, a nonzero full-circle Fourier coefficient gives the displayed global physical profile, but should not silently be equated with positivity for an arbitrary already-fixed pair of cutoff lobes. R26 claims neither positivity nor this promotion. The core missing real signal remains unchanged.

**The failed lower mechanisms are reported accurately.** In P§7.1 the identity integral J_B t_m D_m=||U_m||_X^2 is correct with no conjugate on t_m, because the second slot is linear. Taking real parts gives P(31) with the stated sign. Strict nonvanishing of U_m follows from its boundary distribution and exterior continuation. But positivity alone gives no lower rate against the factorial remainder and no lower propagation to I. Even after those additional steps, the actual coefficient has the two extra neighbor pairings. Integrating it yields the diagonal energy plus those two cross terms, not the diagonal alone. The attempted block summation does not pay its edge terms.

P§7.2 correctly isolates the limitations of the high-mode scalar positivity argument. Zero Dirichlet data on the auxiliary outer sphere define a different problem. The actual outgoing column differs by a real correction as well as an imaginary one, and P(16) estimates only the latter distinction. Moreover scalar positivity would not itself settle the signs of the derivative covariance. No false identification with Gamma_m is used as a premise.

P§7.3 correctly distinguishes L_-≠0 from nonvanishing of its REAL adjoint pairing with q_B. The C point singularities are separated from both observer and B; the composed adjoint boundary function is smooth. The relation Re(q_B conj(a_Lminus))=0 is one real product condition, not zero Dirichlet and Neumann data for a homogeneous solution. The zero-Cauchy argument that legitimately proves the phase-band statement cannot be reused on this product. The packet explicitly stops there.

**Supported progress and what is still unpaid.** R26 supplies a coherent author derivation of the full fixed-inverse radiation upper estimate, its passage through distributional sources, the exact three-order covariance reduction in the original norm, and a fixed-source phase band. Those are substantive improvements within this particular unfinished consumer. They are not newly accepted facts.

The missing bridge is still a certificate of actual real coupling: the stated signed lower comparison or another certificate within the original fixed problem. Jminus and J0 remain unpaid; the even component of J0 has not been ruled out. Failure of this sufficient minus mechanism is not noncontrollability. R26 adds no nonlinear angle, positive height, source/model-error comparison, net descent fraction, H qualification, first-reentry guarantee, or exact CB pair. This does not erase affc's already accepted two finite decreases; it says R26 supplies no new continuation beyond its actual scope. Another generic upper-bound pass would not fill the identified gap. This review makes no new research allocation or alternative-theorem proposal.

**Byte binding and reproducible evidence.** Primary SHA-256 values are:

| Input | SHA-256 |
| --- | --- |
| Natural report | 56ba032827e7316e5974c5fd39bba4c0b3d82fb829524717218d9a132474453e |
| WHOLE.md | 9963f8ab47de2f81141c74255be6b4d9ba9fc35f2b99d42646bbcf3ee3d8b80d |
| S.md | 8b3997f304f4fc5f716b61020dabaa9a48e3ba4922e030e0bc6ee0a630dd6c69 |
| P.md | 5959ce544b8af384455b24c7438fa5f92555e6edc9d37db512463de82b9996f6 |
| RESULT.md | ce4966dd804ba134527f0ac972ce1c25257fe0f1da6c61841d16b1914af92de3 |
| Original packet CHECKSUMS.sha256 | 658b07e117bc3683bf6f8c548d5c967d808e375cb4d9aa6dad62dafe17f53c2f |

All 18 entries in the R26 checksum manifest passed a fresh check from the packet directory. The natural report's 4,892 characters / 4,896 bytes and its recorded hash also match. The report's historical claim about all 19 R25 checks was not independently rerun as part of this bounded review.

The review-owned [INPUTS.sha256](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/subagents/sub67/provenance_r26_20261023/INPUTS.sha256) records every R26 packet and predecessor snapshot hash; run its check from sub67. [NATIVE_BINDING.json](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/subagents/sub67/provenance_r26_20261023/NATIVE_BINDING.json) records exact native evidence/component equality and all six native-source comparisons. The fresh native responses are saved there as gm_d7f6a705a8e185bb.native.json and fact_<id>.native.json. These are JSON serializations of the actual MCP results, not a claim to preserve transport-level wire serialization. The artifact manifest binds these independent snapshots and this advice.

Only this advice and its provenance files in the same sub67 home were written. There was no mathematical computation, native submission or verdict, actor launch, worker-local-memory access, Goal/model/account action, protected/frozen/source edit, or outward publication. This bounded return ends here.
