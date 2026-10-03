# Final bounded main test: optimize the actual legal source and whole correction

AUTHOR_RESEARCH. This is the requested final bounded test, with no numerical optimization or new context. It starts at an ACTUAL old selected full zero S0=(A0,B0,t,u,chi,z), 0<t<1/2, v=1/10. All old inverse and geometry hypotheses remain. It compares the original plane tau=1 first and fixed tau=1/2 second. It does not claim either target exists or is impossible after non-small geometry change.

## 1. Exact finite source normalization, including allowed u,chi,z

Put epsilon=1-t, H=q_(z,u,chi), K=partial_u H, D=partial_3-i. The source is EXACTLY affine in u and satisfies Dp=0. For real increments a=Delta u, theta=Delta chi, s=Delta z, the actual target source is

    g_new=(1-tau)e^(i theta)e^(s D)(H+a K)+tau p.       (1)

Only a values keeping u+a in [2/25,9/100] are allowed. Hence |a|<=1/100. v is fixed; no unproved varying-v inverse is invoked. The entire operator e^(sD) means e^(-is) times spatial translation by s e3, not a formal truncated jet.

For analysis, apply the SAME transformation e^(-i theta)e^(-sD) to the new total field and its geometry. It preserves both full zero walls and the outgoing scattered remainder. The transformed source is

    g_hat=(1-tau)(H+a K)+tau e^(-i theta)p.            (2)

The physical source remains (1); the phase in (2) is an analysis normalization, not a new complex source control. Its geometry is the actual new pair translated by +s e3. Since both physical inner barycenters are zero, the transformed target barycenter is s. Thus a large center shift cannot be removed at zero geometric cost: proximity of this transformed pair to S0 controls |s| by the true barycenter functional. Conversely first-order centering recovers s_dot rather than supplying a new compatibility column.

Since the actual source g0=epsilon H+t p has M0 g0=0, subtract its real multiple (1-tau)/epsilon in the linear source response. No division by 1-tau occurs, so the formula remains valid at tau=1. Exactly

    M0 g_hat=(1-tau)a M0 K+Z M0 p,
    Z=tau e^(-i theta)-t(1-tau)/epsilon.              (3)

The corresponding exact radiation equation uses the SAME actual geometry and q_B of B0:

    R0 g_hat=(1-tau)a R0 K+Z R0 p=S0 M0 g_hat.       (4)

Every angular mode of the plane and actual scattered responses remains in (3)-(4). No normal coefficient or Q control is adjustable.

## 2. Genuine finite optimization cannot make the old complete load small

For tau>t, both tau and t(1-tau)/epsilon are nonnegative and

    |Z|>=tau-t(1-tau)/epsilon=(tau-t)/epsilon.        (5)

The minimum over ALL real theta is attained when theta=0 modulo 2pi. Phase winding is therefore fully covered, not restricted to a small-angle Taylor test.

At an actual selected old state M0 K=O(t) in each fixed retained boundary norm: at the corresponding spherical seed the entire degree-three incident derivative has exactly zero double-wall mismatch, and the actual full outgoing map, source center, geometry and source parameters differ by O(t). This uses the genuine deformed response; it does not set it to zero or substitute the seed at positive t. Also ||M0 p||>=m_p>0 uniformly for sufficiently small selected t, by the complete old forward continuity and nonzero plane degree-one test. These are old-local constants, not computed new margins.

Consequently the exact finite, source-optimized load satisfies

    inf_(allowed a, all theta) ||M0 g_hat||
      >= [(tau-t)/epsilon] m_p -(1-tau)(1/100) C_K t.    (6)

For tau=1 the right side is m_p. For tau=1/2 it stays separated from zero when the existing old-local t neighborhood is sufficiently small. Thus optimizing u and ALL phase increments does not turn the finite target change into a small whole residual on these actual walls. Center changes have been included by their exact physical geometry translation, not dropped. The separate all-real-center result ACTUAL_FINITE_TARGET_GAP_004 covers target geometries close in the original centered gauge even when this transformed comparison is not close.

Equation (6) does not prove a large absolute required displacement or exclude nonlinear cancellation. A local changed-geometry estimate gives only a necessary displacement >=m/L in a protected C2alpha chart, with L and the radius scoped as in file 004. No cumulative lower bound along an arbitrary geometry path follows. This is a definite actual-state finite-source countertest to 'legal source tuning makes the fixed endpoint load small', not a new zero-control region.

## 3. Optimize the FULL infinitesimal correction, not just the spectral scalar

Let h_s(f) denote the complete inner high solution at this state, k_s(f) the complete outer real recovery, and C_s(f) its two real core coordinates. Define

    y_t=h_s(p-H), y_u=h_s(epsilon K), y_chi=h_s(epsilon iH),
    k_t=k_s(p-H), k_u=k_s(epsilon K), k_chi=k_s(epsilon iH),
    r=C_s(p-H), a_u=C_s(epsilon K), a_chi=C_s(epsilon iH).

The source response is real-linear, so these are ACTUAL full columns, not only a finite head. From M0 g0=M0(i g0)=0,

    y_t=h_s(p)/epsilon,
    y_chi=-t h_s(ip),
    r=C_s(p)/epsilon,
    a_chi=-t C_s(ip).                               (7)

The analogous identities hold for k. This removes the pure overall-phase component of the source exactly, so the test does not overcharge an artificial O(1) phase force. Differentiating the finite normalized formula (3) gives precisely the effective source modulo multiples of g0,

    f_eff=[1/epsilon-i t b]p+epsilon a K             (8)

for t_dot=1, a=u_dot, b=chi_dot. No complex b is allowed.

The legal zero-control condition is the COMPLETE real vector equation

    r+a_u a+a_chi b=0.                              (9)

Write y(a,b)=y_t+a y_u+b y_chi and k(a,b)=k_t+a k_u+b k_chi. The exact centered velocities and recovered source-center rate are

    hA^c=y(a,b)-tau_A ell(y(a,b)),
    hB^c=k(a,b)-tau_B ell(y(a,b)),
    z_dot=ell(y(a,b)),  ell(tau_A)=1.                (10)

These signs use L tau=+epsilon M0 H_z and h_s(epsilon H_z)=-tau_A. Thus z cannot repair the surviving core, but its actual cost remains. If (9) holds, the weighted constant row vanishes and Green gives the ENTIRE Hadamard matrix zero. If only W dot the left side of (9) vanishes, the remaining full radiation component is not controlled. Adding geometry-only spectral directions and then re-solving all high rows cancels those additions exactly, as already checked by A and B.

Define the true source-relative linear cost, in any fixed legitimate old analytic spaces and the corresponding meridian realization, by

    J_S = inf { ||(hA^c,hB^c)||_wall + |ell(y(a,b))|
                   : a,b real satisfying (9) }.               (11)

An empty feasible set has cost infinity. One may instead retain the actual norm of the realized common-meridian increment, including modulus; this changes neither (9) nor the need to estimate it. Equation (11) retains cancellations INSIDE the entire norm of the combination. Replacing it by a sum of column norms is only an upper bound, never an evaluation of the optimum. Large source rates must also fit the source interval, nonlinear source derivatives, chart and step budget; they are not excluded silently. There is no numerical optimization in (11).

## 4. Actual infinite tail of the optimized combination

Let f(a,b)=(p-H)+epsilon a K+epsilon b iH before the center term. Split the COMPLETE normalized high equations at any legitimate tail start N. Exactly

    y_T(a,b)=T_s^-1[e_T(f(a,b))-A_TH y_H(a,b)].      (12)

Every term is evaluated at the actual changed state. Equation (9) uses the head after substitution of (12), retaining both A_HT T_s^-1 e_T and A_HT T_s^-1 A_TH. The source-center subtraction in (10) removes its WHOLE actual translation-mode tail, not just P1 except at the seed. The old uniform T_s^-1 bound and the two-width estimate in PROOF (5.1) apply to each source column and hence the combination, but their triangle-inequality estimate grows with |a|+|b| and provides no estimate for the feasible optimum (11).

The original source-specific lower bound for y_t after centering does not by itself lower-bound (11), because genuine u and phase responses can cancel parts of that entire function. Conversely O(t) upper bounds for a_u,a_chi do not prove that (9) is solvable or that these cancellations yield a controlled small cost. For bounded rates, y_u,y_chi=O(t) and the original positive affine-shape lower bound persists; allowing rates of order 1/t or larger requires the ACTUAL combination (11) and source-interval/nonlinear analysis, which is not supplied by that observation.

## 5. Where the source optimization actually stops

For a nondegenerate actual matrix A_src=[a_u,a_chi], (9) has the unique candidate (a,b)=-A_src^-1 r. This is not an estimate or an attained new state. The exact earlier source decomposition H=H0+zeta K gives

    r_i=C_s(i(p-H)), m=C_s(H0/zeta),
    a_u=-epsilon {t[u r-v r_i]/|zeta|^2+m},
    a_chi=-epsilon t r_i,
    det(A_src)=epsilon^2 t {t u det(r,r_i)/|zeta|^2+det(m,r_i)}.

No source-relative lower bound for this denominator versus the ACTUAL numerators, nor a bounded feasible whole-wall norm in (11), has been established at the old selected zeros. If det=0, test actual rank and whether -r lies in the column range; division or an impossibility claim is invalid. Optimizing the spectral scalar W.C first merely triangularizes the same two real equations and may introduce a spurious W denominator near W=0. It does not supply the remaining equation or norm estimate.

Even if a legal finite (a,b) solves (9), a nonlinear step needs the real full source second derivatives and physical second shape response. In normal coordinates the complete term is

    Theta=E[-2hA partial_nuA W+H_A a_normal hA^2]
                    +2hB partial_nuB W-H_B b_normal hB^2,
    W=f+P_A[-f|A-a_normal hA],
    L k+M g_second+Theta=0.                         (13)

All actual mixed u/chi/z/source terms enter g_second; the finite exact source formula (1) supplies them without dropping translation or phase cross terms. The true barycenter second derivative, both normal changes, surface pullback and modulus remain required. In radiation variables the corresponding second derivative includes 2 S' F' unless the entire first residual vanishes, not merely its spectral moments. There is no new bound for these terms on a region beyond SECTION or for the finite optimized jump (3).

Thus the requested optimized alternative was actually defined and tested: use (9), (10), (11), (12) with true source normalization (1)-(8), then the full nonlinear equation (13). It reproduces the concrete unestimated physical core and whole combination cost. S^-1 and spectral elimination do not supply ANY proved better source-relative nonlinear step toward tau=1 or 1/2. No new construction family is opened.

### Final comparison with A004's determined actual monopole

Read A/LEGAL_SOURCE_JOINT_TEST_004.md after writing the equations above. Its explicit permitted large-rate test sharpens the boundary and is consistent with the full optimization. Put D0=u^2+v^2. Since u>0, the real rates

    u_dot=D0/(epsilon t u), chi_dot=v/(epsilon t u)

produce, by direct substitution in the ACTUAL source,

    f=g0/t-(1-i v/u)H0/t.

The first term has zero complete high response and zero core at the attained state. Thus the full centered wall pair and two-vector reduce to -D0/(t u) times the corresponding actual responses to H0/zeta. This monopole is determined by the legal source rates; it is not a free extra loading. It cannot be deleted. The old estimates X(H0/zeta)=O(t), C(H0/zeta)=O(t) give only O(1) after division by t, not a solved (9), a small optimized norm (11), or the nonlinear bound (13).

Even as a merely prescribed parameter law, before claiming any physical path, these rates imply

    (u^2+v^2)/(u0^2+v^2)=[t(1-t0)/(t0(1-t))]^2.

Remaining in the fixed u cylinder with v=1/10 therefore allows an odds-ratio increase at most sqrt(181/164). This does not permit following THAT cancellation law from an arbitrarily small old t0 to 1/2. It does not exclude different rates or a new proved geometry domain. The source-specific missing quantities are precisely the whole scaled monopole response and its surviving core, or a different feasible combination in (11), together with its true nonlinear budget. No computation or new source query was added for this comparison.

Exactly one first open arrow: obtain a complete source-specific zero-control correction on an actually attained state set beyond C095 SECTION, solving the residual after the full spectral/high feedback with both real core rows, true weighted constant row and positive cumulative nonlinear analytic/geometry margins.

## Old/new, evidence and reproduction

New within this bounded author work: exact finite legal-source optimization formula (3), its all-phase lower bound (5)-(6) on actual old states, and the explicit full-equation constrained optimization (9)-(13). These are scope-preserving diagnostics, not a new terminal bridge. The true constants/inverse remain old-local. C's full-source Gram cost supplies an independent necessary lower bound before the shape quotient; it does not evaluate (11).

Dependencies read: complete C095 local inverse and source/iteration proof; C102 B SOURCE_LAMBDA_CLOSURE_TEST; C103 B full second variation and corrected source-center sign; current A complete cancellation, affine cost and LEGAL_SOURCE_JOINT_TEST_004; current C full-source rigidity/cost; lead feedback and target diagnostics. These are author exposures where current. No independent review or verification acceptance is claimed.

Reproduce (1)-(8) by exact source linearity in u, exp(sD), Dp=0 and M0g0=0; (9)-(12) by the ACTUAL full inverse and true barycenter; (13) by twice differentiating both complete zero walls. No executable check, floating scattering, scan, optimizer, new public query or model call was used for this test. The seed load certificate remains unexecuted.
