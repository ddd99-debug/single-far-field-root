# A08 whole intermediate check

**Verdict: scoped mathematical pass for the numbered necessary identities and their complete source comparison, with two required local prose corrections.** The literal manuscript should not receive an unqualified whole-object clearance until those two assertions are qualified. Neither correction changes a displayed formula or requires a new proof mechanism. This is nonauthor advice, not native acceptance or a reusable fact.

The checked object is the 80,179-byte A08 `WHOLE.md`, SHA256 `e9fa6bd3c8ff6caa07a589007c885ea62bc1fcfe74aea7895cc635b7072f6780`. Its statement, proof, source comparison, carried accepted definitions, failed tests, source ledger and result were all read. The nine advertised component hashes pass. Direct concatenation of the seven WHOLE components is byte-identical to WHOLE. My pre-proof reconstruction was frozen at **2026-10-14T15:38:42.195101642Z**, SHA256 `a83c0bd7eb2a3393d0683ff568f48801bb2683bb2934160e8eb794464ad74955`, before opening the prohibited author and overlap material. This was statement-exposed reconstruction, not blind discovery.

The two corrections are at PROOF line 330 and SOURCE_COMPARISON lines 386–387. The former must not claim universal nonvanishing of the nonlinear Green defect. The latter must condition its failure of an O(epsilon^(N+2)) bound on a nonzero logarithmic coefficient. Full details and replacement sentences are in GAPS.md. No other blocking mathematical gap was found in the assigned scope.

## 1. Original source and full modulus

The signs are correct with each normal pointing from material into its own fluid. The accepted own-fluid representation gives U_i^0=p-Q_i globally as an identity of zero extensions and actual layers, and therefore W=Q_2-Q_1 and LW=q_1 dS_1-q_2 dS_2. Compactness uses equality on the unbounded common fluid E only. In each hidden common-fluid component the value remains U_1-U_2; in the two one-material pieces it is U_1 or -U_2. There is no PDE continuation through material.

For r_e=(|W|^2+e^2)^(1/2), the exact chain identity is

    Delta(r_e-e)=Re(bar W S/r_e)
                 +( |J|^2+e^2|grad W|^2 )/r_e^3
                 -k^2|W|^2/r_e.

Testing by one near the fixed compact support bounds the positive middle measure by k^2 integral |W|+|S|(K). The source converges in total variation and the volume term in L^1. Hence the distributional limit is unique; the same uniform bound extends it to a positive functional on C(K). Compact Riesz supplies the finite positive measure and uniform approximation proves convergence of the full family. No monotone-convergence claim about the regularized densities or subsequence-only argument is needed. Its mass is exactly k^2 integral rho-integral B.

The positive-part construction uses a one-sided smooth convex approximation with derivative zero at zero, so the trace convention in 1_(u_phi>0)s_phi is fixed rather than guessed. Its bound is uniform in phi. For interior critical zeros, the gradient cutoff in PROOF (2.3) controls its derivative term by the integral of |D^2u| over delta<=|grad u|<=2delta. This tends to zero. The other surviving term vanishes because D^2u=0 almost everywhere on {grad u=0}, as follows componentwise on coordinate lines. This proves critical-set nullity without coarea, finite perimeter, or an assumed nodal stratification.

The bound mu_phi(B_r), Lambda(B_r)<=Cr^2 removes H^2-null sets, including transverse intersection curves. It does not remove positive-area contacts. The shrinking-normal-strip argument in PROOF §3 does identify the measure on arbitrary trace-zero subsets: bounded one-sided normal derivatives permit dominated convergence at each fixed surface point. For a second wall t=h(s), the same argument keeps exactly h=0; grad h=0 almost everywhere on that set supplies the common tangent plane and unit area conversion. It combines slopes before taking the jump. Thus a contact patch is counted once, and a nonopen contact set is not silently discarded.

The resulting densities agree with the reconstruction: at a complex zero trace they are |a_+|+|a_-|, while at a nonzero trace they are Re(bar v(a_+-a_-))/|v|. In particular, on Gamma_1 in G_2 the zero-trace density is |q_1-t|+|t|, not |q_1| in general. Common aligned normals give |q_1-q_2| and opposite normals give |q_1|+|q_2|. The corresponding real positive-part jump is (c_+)_++(-c_-)_+. Both slopes, not q_i alone, decide a critical zero.

## 2. Complete phase family and original-plane tests

The half-circle constants are correct:

    average T_phi=rho/pi,
    4 average e^(i phi)T_phi=W,
    3pi average e^(2i phi)T_phi=W^2/rho.

At W nonzero, the first harmonic of the signed indicator source reconstructs S; at W=0 it is zero and the kink measure supplies S. This yields the two separate identities in statement (5). Positivity of each mu_phi is not positivity of its complex Fourier coefficients.

F_2(z)=z^2/|z| is Lipschitz, and its differential at nonzero z has the stated radial/tangential factors 1 and 2. Direct differentiation in a local phase gives -3 omega^2 |J|^2/rho^3 in the interior. Averaging and restriction identify the complete K_2 on {W=0}, including the wall density F_2(a_+)+F_2(a_-) and the regular sheet density 2F_2(a_R). The critical and H^2-null exclusions established for mu_phi apply under the bounded phase average. There is no need to assert that all complex zeros are regular sheets.

Demodulation keeps the whole equation Delta Z+2ik DZ=S/p. Thus the real projection has load 2k Dg_phi, and J=j_0+kd rho^2 gives every term in statement (9), including k^2rho and the unsigned drift. The zero-set convention loses no volume contribution because weak first derivatives of a Lipschitz function vanish almost everywhere on its zero set.

For h=chi bar p the complete defect is bar p(Delta chi-2ik d.grad chi). The nonlinear weight g_e=bar W/r_e has the source and volume terms printed in PROOF (6.2); differentiating r_e verifies all powers and signs. The product identity L(bar p g_e)=bar p(Lg_e-k^2g_e-2ikDg_e) verifies (6.3). Its value is not shown nonzero, which is correction G1; the necessary conclusion is that it cannot be dropped by an entire-test argument.

The explicit cross-wall B_2 density in (6.3a), the buried/common-wall cases, and the one-material/hidden-fluid volume densities use the original p-Q_i and own-fluid derivatives. The signed nonzero-trace B and B_2 are confined to hidden-common-fluid interfaces by the local E argument; this is a location statement, not a sign estimate.

For the real cosine potential, compact distributional convolution gives C_k*(B+Lambda)=-rho and C_k*S=-W. The Cr^2 ball estimates imply a uniform O(r) contribution from the singular kernel inside a ball of radius r. They justify continuous potentials and all diagonal pairings by truncation and absolute convergence. Subtraction gives exactly statement (10), with the signed nonzero-trace source and every hidden value retained. The old nested calculation is not being used to assert positivity here. The additional physical phase tests PROOF (7.1)–(7.3) also have the correct signs, obtained by pairing the compact fields R,I with T_phi.

## 3. Exact P-zero entrance and every even pair n<m

The specialized claim is conditional on the exact accepted orthogonal, nowhere-zero-twist, D0/P-identically-zero geometry. It does not infer that entrance for arbitrary CB obstacles. The accepted actual-phase entrance and conormal formulas retain all forced states, later real origins and homogeneous constants. The first two coefficients in SOURCE_COMPARISON (1.1), including the area factors, agree with the carrying accepted interface.

On the full signed collars the local E quadrant supplies zero relative trace on the exposed halves and the other material supplies it on the opposite halves. The four one-sided slope pairs in §2 give (11), including the minus sign in wall 2's real projection. Thus these formulas are legitimate on both signed halves, without asserting zero trace on the complete global walls.

The exact quotient |q|-|Re q|=(Im q)^2/(|q|+|Re q|) gives (12) and its integrated coefficient (2.2). It is even in beta. The imaginary second-harmonic density 2ab/(a^2+b^2)^(1/2) gives (13) with wall parity sigma_n sigma_m. No expansion through a vanishing cos(phi) is used.

Write A_nm=1_Qocc sign(sin n theta)sin m theta. The bound |Im H_2(W)|<=2|Im W| proves the L^1 transverse limit V_nm=2beta h_m r^m A_nm despite all leading real nodal rays. It also controls neighborhoods of moved rays; higher forced terms are not deleted there. Moving L onto the scaled smooth test gives the source limit, since the transverse second derivative is leading, curvature costs one power of epsilon and the longitudinal and k^2 terms cost two. This avoids differentiating a singular phase.

At an internal ray theta_l=l pi/n the jumps of V_nm/r^m and its derivative give, respectively, the delta-prime and delta terms in (3.4). The axis terms agree independently with (13). Small-circle terms are O(r^m), so there is no origin source. These delta-prime terms belong only to the normalized distributional limit: there is no false assertion of delta-prime mass in an unscaled finite measure, or of uniformly bounded rescaled total variation.

The finite angular sum is correct for every positive even n<m. With n=2a, m=2b, the relevant sum has ratio -exp(i b pi/a). If a+b is even its numerator vanishes except when the ratio is one; if a+b is odd the nonexceptional geometric expression has zero real part. The exceptional case is b/a an odd integer and gives I_nm=2n/m; otherwise I_nm=0. This makes explicit the real-part step implicit in SOURCE_COMPARISON §4.

For n=2,m=4 there are no internal occupied-sector rays and the two wall parities cancel in angular mean. For n=2,m=6 there are again no internal rays; integral V_nm dtheta=4beta h_6/3 and the whole source mean is 48beta h_6. The radial identity integral v^(m+1)(chi''+chi'/v)=m^2 integral chi v^(m-1) pays exactly that coefficient. The full test includes the actual bar p(gamma(s)), and all plane, metric and longitudinal derivatives are retained at their later orders. Neither example yields an unaccounted positive source.

## 4. Polarized identity and uniform logarithmic remainder

The source column sigma_I=b_1-lambda b_2 is a SUM when lambda=-1. Its deletion would change the answer. Using LH_h=-h sigma_I and the skew adjointness of C_h=2grad h.grad+Delta h yields exactly

    B_e=integral Rrel(C_(a_e)H_(b_e)-C_(b_e)H_(a_e))=V_e.

The equal ab trace terms cancel algebraically. They are not assigned zero before cancellation. The first harmonic gives (5.4). The full representation (5.5) retains (1-lambda)p_I, Z_lambda, the imaginary kernel, and the product commutator. For lambda=-1, Z_lambda is not compact and includes its common-E part. Its hidden-fluid decomposition (5.6) is correct. All three multiplicative terms cancel in the skew, leaving the whole commutators; this is not characteristic annihilation of a nonlinear or SUM source.

The main pre-proof uncertainty was the remainder estimate. It is resolved as follows. All estimates here are for the fixed actual geometry, fields, n,m and test weights, uniformly in small epsilon and in s on the compact loop. No uniformity over all orders or all pairs is asserted.

* **Complete fiber moments.** The leading t^(j-1) is odd, the next power gives the epsilon^(j+1) monopole/dipole term, and the following power is odd again. Taylor's integral remainder is bounded by C epsilon^(j+3)||v||_(C^3), also after one s derivative. The actual cutoff has r=|t|(1+O(t^2)); its first correction is even and pairs to zero with the leading odd profile. The later odd correction has the extra power required. Thus every higher actual conormal coefficient is retained in the claimed error functional.
* **Near region, |h|<=C epsilon.** Midpoint freezing makes the exact weight skew odd in h and the radial kernel with its transverse profiles even in h. The apparent epsilon^(N+1) term integrates to zero. Unfreezing costs O(epsilon). Same-wall distances are comparable to epsilon sqrt(z^2+(v-v')^2), and cross-wall distances to epsilon sqrt(z^2+v^2+v'^2). These locally integrable majorants control the perturbed kernels too: smooth chart differences perturb same-wall differences relatively by O(epsilon), and orthogonality gives the corresponding cross-wall comparison. This bounds the whole near region by O(epsilon^(N+2)).
* **Middle region, C epsilon<|h|<h0.** One and two moment remainders require at most four and six kernel derivatives. Freeze the full transverse remainder functionals, not just their leading coefficients. They are even in h, so the odd skew cancels them. Coefficient variation costs |h|; frame displacement is O(epsilon |h|), and center linearization is O(h^2) or better, hence at most another relative O(|h|) after one kernel derivative because epsilon<=c|h|. Together with the skew's |h|, the errors are bounded by epsilon^(N+4) integral h^(-3)dh and epsilon^(N+6) integral h^(-5)dh, both O(epsilon^(N+2)). The one-longitudinal-derivative bound in the moment expansion controls the integral remainders under this unfreezing.
* **Far region and real-kernel correction.** Off a fixed diagonal neighborhood, compact embeddedness separates the curve and all kernels are smooth. The two moments then suffice. C_k-N_0=O(r), with derivative order l bounded by Cr^(1-l), improves the singular bounds by two powers; the near direct estimate is O(epsilon^(N+3)). It creates no extra logarithm at the claimed order.

For the two leading dipoles V_R=e_1+sigma_n e_2 and V_I=e_1-sigma_n e_2, V_R.V_I=0 and V_R.V_I'=2sigma_n tau. Normal chord projections are O(h), so the second term of the differentiated Newton kernel and every scalar/dipole term are integrable after the skew. The remaining term is 2sigma_n tau Omega_AB h^2/(4pi|h|^3). Both signs of h yield

    ell_AB=(sigma_n/pi) integral c_n c_m tau(A B'-B A').

Each cross-wall block contributes half this coefficient. Each same-wall block also has a possible amplitude-derivative logarithm; these are opposite copies of (1/(4pi)) integral Omega_AB(c_n c_m'-c_n' c_m) and cancel. Thus all four blocks and the complete higher-source errors are paid. The asymptotic is valid whether ell_AB is zero or nonzero. Only if ell_AB is nonzero does it preclude an O(epsilon^(N+2)) bound; this is correction G2.

## 5. Accepted endpoint, overlap and progress

The carried 19b530 statement is byte-identical to the extracted accepted statement after its carrying header. The full accepted source consumer was read; the 323KB algebra was acquired but not reread monomial by monomial. Substituting A=c I_R and B=c J_nm cancels c' and periodic integration by parts gives integral h_n h_m tau Omega_AB=-2 sign(tau)p_nm. This proves the coefficient in statement (14) without division by p_nm or a primitive.

The unchanged accepted restrictions are R_nm+p_nm=0 and D9 C0-8C9=0. The whole R_nm in (7.2), all based source periods, both old constants and their descendants remain. A08 neither separately zeros R_nm or p_nm nor excludes the accepted all-zero and discrete nonzero two-root alternatives.

The old A05 source comparison and its complete logarithmic sections were read after the freeze. They already contain this mixed logarithm, both cross blocks, same-wall cancellation and the source commutator payment. The older nested post-review note was also read completely; it already contains the signed cosine comparison and its lack of automatic sign. These are overlap, not new achievements or accepted predecessors for A08. The new content relative to those records is the full nonnested measure/trace classification and the complete second-harmonic nodal compensation for every actual even pair n<m.

Applying the progress skill: **modest but real progress in understanding this implementation**, supported by criterion 1 and the precise new nodal-layer evaluation. Criteria 2 and 3 show no demonstrated reduction of the decisive actual-source correlation/sign obstacle. Criterion 4 confirms that the earlier compensating-source obstruction survives. The first unpaid arrow is an independent restriction on the actual signed source quantities strong enough to contradict an accepted alternative. This check neither supplies that arrow nor proves it impossible. Acceptance counts and process activity contribute nothing to this grade.

The source audit and actual exposure limits are separate files. No submission, child/helper, worker dispatch, mathematical computation, Goal change, physical modification, Git operation, or automatic follow-up was performed. Main retains the decision on any later native call. General N/X/CB/SC remains open.
