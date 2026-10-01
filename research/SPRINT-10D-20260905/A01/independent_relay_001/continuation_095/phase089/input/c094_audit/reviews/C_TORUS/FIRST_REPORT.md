# C094 C_TORUS — immutable first independent report

Role: C_TORUS. RH_MODE: AUDIT_RH. Requested model: gpt-6-astra, ultra. Effective backend identity: UNKNOWN. Frozen author head: b4967d7ef36138eab49376563c45348ac0b0be41. This is an independent review of the submitted bytes, not an author replacement proof or a service verdict.

## Review conclusion and exact scope

**VERIFIED_IN_REVIEW:** Module III's axisymmetric actual-torus realization, including its diagonal estimates, full combined-field inverse, physical plane load, real-radius controls, and small response to central outgoing fields. I found no specific unsupported implication in this module after the reconstruction below.

**VERIFIED_IN_REVIEW, conditional on SECTION:** Module IV's conversion of the torus estimates to the full analytic sequence space, continuity, one-radius compact feedback, finite-projection passage, and physical same-field endpoint. The condition is exactly the continuous whole-wall section with bounded fixed-sphere outgoing Cauchy data and the two boundary windings in lines 1908–1921; it is not a weaker tangent or finite-mode assertion.

**NOT_REVIEWED as a complete proof:** The central C/N/R/J/K all-mode real-wall inverse, uniform nonlinear iteration, directed sign certificate, and Module II's claimed extension to all local analytic inputs. I read the full submitted proof and inspected their interfaces, but did not reconstruct every estimate or replay their interval certificates. Consequently this report does not certify that SECTION actually holds. There is no inference from the successful torus audit to the original counterpair theorem.

The first arrow not certified by this role is exactly: **Module I's central analytic construction, extended in Module II, supplies SECTION on the full small X_L ball with continuous actual outgoing output and the stated boundary winding.** This is an unreviewed dependency here, not a claim that the arrow is false or a newly identified gap.

Terminal verdict for the original problem from this role: **CHECKPOINT**.

## Input and exposure record

I first read BOUNDARY.json and my own INPUT_BINDING.json, then the original problem, submitted statement, ERRATA, and the frozen complete submitted proof. The proof was read in numbered blocks; initial truncations in tool output were followed by explicit reads of the omitted blocks, including lines 32–69, 1359–1374, and 1837–1898. All 2,034 proof lines were exposed before this report was frozen. Mathematical reconstruction concentrated on Module III and the downstream analytic/physical interfaces.

ERRATA was mandatory and contains prior-verdict metadata, including the assertion that an old request was correct with no critical errors or gaps. That assertion was seen before this report, ignored as a premise, and was not independently queried. The author proof also contains its own historical provenance and scope statements. This context is therefore **not pristine blind**. It is a new nonauthor context in a technically shared filesystem, with an explicitly bounded packet.

Before freezing this report I did not read any old return, ACCEPT file, other reviewer report, author RESULT, previous transcript, staged comparison, sibling review folder, or source outside the authorized workspace. No descendants, model sessions, verifier calls, service changes, Git/GitHub actions, Goal operations, installs, or package changes were made. The lead owns MCP memory; this role wrote only its own review directory. Public DLMF formula files and actual search responses were stored here.

| Input | Bytes | SHA-256 |
|---|---:|---|
| BOUNDARY.json | 1329 | a551b4807ce32739a9d08e2080e8be8f481eeb869d2996de1cf90ee31c19a031 |
| INPUT_BINDING.json | 447 | f81d0f3d51ef22d558cdf17f6f559dbea4fd6256861dedd65a8627cd73fbd0a7 |
| input/ORIGINAL_PROBLEM.md | 1970 | 842743f38b9623da11fbfd14577aced17d6bbc5c34be78e94111ab6fd5d26011 |
| input/SUBMITTED_STATEMENT_REQ1.md | 3402 | 1f75d9a389b32b2184de16ba1e7c84cca938ca51f04b5e5db164cf5f6e589a7d |
| input/SUBMITTED_PROOF_REQ1.md | 241988 | 77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f |
| input/ERRATA.md | 1499 | bc34be4d2cee95cd101802604f3303ac28a59a60ce450866fd920bba235dfd4a |

BOUNDARY.json is the file two levels above this role folder. The other paths in the table are relative to this role folder. The author proof hash agrees with the supplied binding. FIRST_REPORT_BINDING.json binds this report and the complete actual exposure after its bytes are written.

## C1 — exact outgoing ring kernel and logarithmic diagonal

Finding: **VERIFIED_IN_REVIEW**. Location: Module III §2, lines 1683–1708. Hypotheses: fixed k>0, fixed positive disk radius a, beta strictly between 0 and pi, rho=R sin(beta)+u>0, rho'=R sin(beta)+u'>0. The density is independent of azimuth and the kernel is taken with respect to cross-section arclength ds'.

For a target at azimuth zero, direct Euclidean subtraction gives

    r(phi)^2 = delta^2 + 4 rho rho' sin^2(phi/2),
    delta^2 = (u-u')^2+(v-v')^2,  b=sqrt(rho rho').

The actual three-dimensional surface measure is rho' ds' dphi. Taking twice the integral over 0<=phi<=pi and using t=2b sin(phi/2) gives exactly

    K_S = rho'/(2 pi b) J_b(delta),
    J_b = integral_0^(2b) e^(ik sqrt(delta^2+t^2))
          /sqrt(delta^2+t^2) /sqrt(1-t^2/(4b^2)) dt.

In particular the source circumference and the factor 4 pi in the three-dimensional fundamental solution have not been lost. For delta>0, t=delta sinh(s) identifies the infinite-line integral with

    J_infinity = integral_0^infinity e^(ik delta cosh(s)) ds
               = (pi i/2) H_0^(1)(k delta).

The real positive-argument formulas 10.9.9 were inspected at the primary DLMF source. Thus J_infinity/(2 pi)=i H_0^(1)/4 is the outgoing two-dimensional kernel with precisely the required logarithmic coefficient -1/(2 pi). There is no zero-frequency substitution or incoming branch.

Independent finite-part reconstruction: for fixed b>0,

    lim_(delta->0+) [J_b(delta)+log(delta)]
      = log(8b) + integral_0^(pi/2)
                    [e^(2ikb sin(theta))-1]/sin(theta) dtheta.

To obtain the constant, subtract 1/sqrt((delta/(2b))^2+theta^2) from the k=0 theta integrand. The limiting difference integrates to log(4/pi), whereas the comparison integral has finite part log(2 pi b). The oscillatory-minus-one part is nonsingular and converges by domination. This fixes the regularization and exposes the diagonal term used below.

Downstream: the diagonal norm estimates and the disk combined-field comparison depend on this normalization. No unsupported step was found at this interface.

## C2 — uniform E_b, delta derivative, and b derivative

Finding: **VERIFIED_IN_REVIEW**. Location: lines 1703–1723, equations (2.3)–(2.4). Hypotheses: k and D are fixed, b sufficiently large, 0<=delta<=D. The value at zero is the common logarithmic finite-part difference, and its delta derivative is the continuous one-sided extension.

Put L=sqrt(b), F_delta(t)=e^(ik sqrt(delta^2+t^2))/sqrt(delta^2+t^2), and w_b(t)=(1-t^2/(4b^2))^(-1/2). On 0<=t<=L,

    |w_b-1| <= C t^2/b^2,
    integral |F_delta| |w_b-1| dt <= C L^2/b^2 = C/b.

For the derivative,

    |partial_delta F_delta| <= C delta[(delta^2+t^2)^(-1)
                                    +(delta^2+t^2)^(-3/2)].

The first weighted near integral is at most C D L/b^2. The second is at most C delta log(1+L/delta)/b^2; this is uniformly bounded by C_D(1+log(1+L))/b^2 and tends to zero as delta->0 for fixed b. Thus the logarithmic diagonal does not destroy uniformity.

For the infinite tail t>=L, the phase derivative k t/sqrt(delta^2+t^2) has a uniform positive lower bound. One integration by parts controls the integral by C/L; the delta derivative is absolutely bounded by C_D/L. On L<=t<=b the weight and its variation are uniformly bounded and the same estimate applies. On b<=t<=2b, use t=2b sin(theta), pi/6<=theta<=pi/2. The amplitude 2b/sqrt(delta^2+4b^2 sin^2(theta)) is uniformly bounded with bounded variation. The phase has a nondegenerate endpoint stationary point: outside an interval of length b^(-1/2) its derivative is at least c b(pi/2-theta). The endpoint interval has integral O(b^(-1/2)); integration by parts on the complement gives the same bound. The weighted delta derivative is absolutely integrable and is bounded by C_D/L on the complete weighted tail. These estimates prove the first two bounds uniformly; they do not assume an infinitely smooth error kernel.

For the b derivative, differentiate the theta-coordinate expression, where the integration interval is fixed. Direct differentiation gives exactly

    partial_b J_b = integral_0^(pi/2) e^(ikr)
                    [2 delta^2/r^3 + 2ik(1-delta^2/r^2)] dtheta,
    r^2=delta^2+4b^2 sin^2(theta).

The first term has absolute integral at most C/b, using sin(theta)>=2theta/pi and integrating the resulting rational comparison over [0,infinity). On theta<=L/b the second term has integral at most C L/b. On its complement the amplitude 1-delta^2/r^2 is monotone and bounded by one, so its variation is uniformly bounded. The phase derivative is at least c b cos(theta); splitting the opposite endpoint and integrating by parts again gives O(b^(-1/2)). These estimates are uniform for every delta in the stated interval.

The hostile diagonal check is essential: the first term cannot be removed by substituting delta=0 inside the integral. With theta=delta u/(2b), its near-zero mass tends to

    (1/b) integral_0^infinity (1+u^2)^(-3/2) du = 1/b.

The tail away from theta=0 tends to zero, so this is the actual concentration mass. Differentiating the independently reconstructed finite part gives the identical answer

    partial_b FP(J_b) = 1/b + 2ik integral_0^(pi/2) e^(2ikb sin(theta)) dtheta.

The frozen proof explicitly retains this 1/b term. It is smaller than the permitted b^(-1/2) error, so its presence does not invalidate (2.3). Pointwise deletion of the term would be false, but that deletion is not in the frozen proof.

Downstream: these are the needed uniform first-derivative estimates for the source-normal kernel; no higher diagonal differentiability is used.

## C3 — double layer, source area, and C-to-C convergence

Finding: **VERIFIED_IN_REVIEW**. Location: lines 1725–1753, equations (2.5)–(2.8).

Differentiating the integrated single layer with respect to the source meridian variables also differentiates rho'. The true double layer differentiates the fundamental solution only. Therefore

    K_D = partial_(n') K_S - (n_u'/rho') K_S.

This follows directly from the three-dimensional area formula; it is not a convention-dependent optional term. Put A=rho'/b. Then

    partial_(n') A=A n_u'/(2rho'),
    partial_(n') b=b n_u'/(2rho').

For points on the same radius-a circle,

    ((s'-s) dot n') = delta^2/(2a),
    partial_(n') delta = delta/(2a).

Thus the leading two-dimensional normal derivative is bounded at the diagonal, while differentiating A and subtracting the area derivative leaves a coefficient of size O(1/R) multiplying the logarithm. The E_delta term is bounded by C R^(-1/2) times a bounded contact factor; the E_b term is bounded by C R^(-1/2) since partial_(n')b=O(1). Consequently both single- and double-layer differences have the claimed majorant

    C[R^(-1/2)+R^(-1)(1+|log(delta)|)].

The logarithm has a uniformly small integral on a short diagonal strip of the fixed circle. Absolute integration gives the C(Gamma)->C(Gamma) estimates; the same strip argument gives continuity of the output and compactness of the limiting weakly singular operators. The actual three-dimensional jump term remains +1/2 I and is common to the comparison. No operator norm on an unclaimed analytic density space is needed.

Downstream: this proves the diagonal blocks in the actual CFIE comparison.

## C4 — fixed positive disk inverse and all finite interactions

Finding: **VERIFIED_IN_REVIEW**. Location: lines 1755–1776.

For fixed a,k,eta>0, the disk operator A_2=1/2 I+K_2-i eta S_2 is identity/2 plus a compact operator on C(Gamma). The stated flux/jump injectivity argument is consistent with the exterior trace convention. An independent exact circle check avoids any regularity ambiguity in that argument: the exterior combined-potential eigenvalue on e^(in theta) is

    tau_n = (i pi a/2) H_n^(1)(ka)
                         [k J_n'(ka)-i eta J_n(ka)].

The first factor never vanishes for a positive real argument because J_n and Y_n have nonzero Wronskian. The bracket cannot vanish: its real and imaginary parts would force J_n=J_n'=0, contradicting the radial ODE and its nontrivial solution. The complete Bessel series give tau_n->1/2 as |n|->infinity. In particular every Fourier coefficient of a continuous null density is zero, hence the density is zero. Fredholm index zero then gives a bounded inverse. This concerns a single fixed positive radius; its constant is allowed to grow as that radius is chosen smaller.

For two distinct torus meridian centers of size R and separation >=cR, write the distance as R h(phi), with h and the required derivatives uniformly bounded, h>=c>0. The only stationary points are 0 and pi, and

    r''(0)=rho_i rho_j/r(0),
    r''(pi)=-rho_i rho_j/r(pi),

each comparable to R. After source area is included, both layer amplitudes and their needed azimuthal derivatives are O(1). Normal differentiation inserts (y-x) dot n'/r and ik-1/r, also uniformly bounded. The stationary neighborhoods of width R^(-1/2) and integration by parts on their complements give an O(R^(-1/2)) averaged kernel for every cross block, uniformly in both meridian variables.

For the fixed finite product of C(Gamma_j) spaces, summing these block bounds gives ||A_R-A_0||<=C R^(-1/2). The constant includes the already fixed torus count and all separation constants. With M=||A_0^(-1)|| fixed, choose R so that M C R^(-1/2)<1/2. The Neumann inverse gives ||A_R^(-1)||<=2M and the stated O(R^(-1/2)) inverse difference. Repeated scattering is retained by this full inverse. It is not omitted after estimating only pairwise kernels.

This argument certifies only the axisymmetric invariant sector. Since the original plane and all later central fields are axisymmetric, the sector solution is an actual three-dimensional outgoing Dirichlet solution. Exterior uniqueness identifies it with the physical one. No bound for other azimuthal sectors is asserted or needed.

## C5 — coefficient-one plane load and the exact full disk coefficient

Finding: **VERIFIED_IN_REVIEW**. Location: lines 1778–1835.

On a torus the actual incident trace is exactly e^(-ikR_j cos(beta_j)) e^(ikv). It has sup norm one; it is not an assigned density. The inverse comparison therefore gives the displayed complete coupled density, with the fixed disk density solving A_2 sigma^0=-e^(ikv).

For x in a fixed complex compact, use y=R v_phi+s, v_phi=sin(beta)e_phi-cos(beta)e_z. The outgoing square-root branch is near R and

    sqrt((x-y) dot (x-y))
       = R + v_phi dot s - v_phi dot x + O_K(1/R).

Thus the target phase is exp(ik omega_phi dot x), omega_phi=-v_phi. The source-normal derivative has leading factor ik v_phi dot n'. Source area R sin(beta), the kernel factor 1/(4 pi R), and the azimuthal integral give precisely sin(beta)/2, independent of the radial multiple c_j. Combining the incoming and outgoing radial phases gives exp(ikR_j(1-cos(beta_j))). The angular average is the entire B_beta of the proof, including all target modes. The density error is O(R^(-1/2)); separated evaluation is bounded from the density sup norm to the holomorphic target sup norm, so the same error holds there.

For the actual two-dimensional disk total normal derivative, the Wronskian gives

    q_n = -(2i/(pi a)) i^n e^(-in theta_d)/H_n^(1)(ka),
    theta_d=pi/2.

The exterior Green representation is s_B=-S_2 q_B: the incident entire-field representation contributes zero at exterior targets, and total Dirichlet data are zero. Integrating q_B against the outgoing directional factor and using theta_omega=pi/2+beta gives exactly

    C_(beta,a) = 2i sin(beta) sum_(n in Z)
                         [J_n(ka)/H_n^(1)(ka)] e^(in beta).

I independently checked the sign, sin(beta)/2 area factor, i^n times (-i)^n cancellation, and observation angle. None requires treating eta or a density coefficient as a physical control.

The small-radius nonvanishing proof is uniform in the infinite sum. The regular series gives |J_n(z)|<=(z/2)^n exp(z^2/4)/n!. In the exact integer Y_n series the leading finite negative term is -(n-1)!(2/z)^n/pi; all other finite terms have the same sign, and the log term is nonpositive for 0<z<=1 because J_n(z)>0. Bounding the digamma remainder by C(n+m+1) yields a relative error bounded uniformly by C' z^2 for all n>=1. Choosing z small once gives the displayed factorial majorant for |J_n/H_n|. Its sum over n!=0 is O(z^2). The n=0 reciprocal-log term dominates that tail. For the already fixed finite positive beta list, one positive disk radius therefore makes every coefficient nonzero. The endpoint geometry retains this fixed radius.

DLMF 10.2.2, 10.8.1–2 and 10.5.2 were fetched and read in their integer-order, positive-real-argument setting. The Y_n formula follows by taking the integer limit of the J_nu connection formula; the finite sum arises from reciprocal-Gamma zeros. These source formulas support the elementary calculation, not an imported thin-torus asymptotic theorem.

## C6 — continuous periodic real radii, finite geometry, and illumination

Finding: **VERIFIED_IN_REVIEW**. Location: lines 1837–1853 and 1869–1877.

Let C=m e^(i arg C) with m>0 fixed. For bounded continuous z(lambda), choose the finite integer N so that both coordinate magnitudes are strictly below 2Nm. The arccos arguments stay in (-1,1), and the identity

    z=Nm[e^(i alpha)+e^(-i alpha)
         +e^(i(pi/2+gamma))+e^(i(pi/2-gamma))]

holds with alpha=arccos(Re z/(2Nm)) and gamma=arccos(Im z/(2Nm)). No argument of the varying z is selected. All four phases are continuous and periodic whenever z is. Choose 4N distinct positive reference radial multiples before increasing R, round each to an exact multiple of 2pi/[k(1-cos(beta))], and add the bounded real phase offset in (6.2). Rounding changes a reference radius only by a bounded amount. For the one fixed final R, all radii are continuous in lambda; parameter periodicity is exact.

The centers remain separated by order R, the radii remain positive, and every meridian disk lies away from the axis for sufficiently large R. Cross-beta groups can use distinct reference meridian centers. The count and all tube radii are fixed before the final radius. Finite errors sum to O(R^(-1/2)) with a finite constant depending on that selection. A small positive beta enlarges a finite phase-offset constant; it does not change the limit order or require beta to tend to zero with R.

A fixed finite regular spherical-mode combination is a zonal Herglotz integral, as follows by angular integration of the full plane-wave expansion. Riemann quadrature on a fixed complex compact approximates this full analytic integral uniformly over bounded coefficient families. Endpoint contributions can be approached by interior beta nodes. The same continuity gives B_beta->p as beta->0 on that compact. The field to synthesize is q_lambda-p; the incident field in every scattering equation remains exactly p. Thus the proof approximates the required whole analytic local field, rather than finitely many moments or a substituted incident field.

The complement of finitely many pairwise disjoint solid tori of this construction is connected. In the meridian half-plane the disks are disjoint and away from the axis, so paths can pass around them; revolution gives exterior paths. Adding either sufficiently small central ball-like component preserves access to infinity. At the eventual selected parameters all components are finite, positively separated, and have analytic boundaries.

## C7 — actual central outgoing feedback and finite regular controls

Finding: **VERIFIED_IN_REVIEW**, given the exact SECTION output bounds. Location: lines 1855–1867 and 1948–1972.

The averaged free incident Green kernel from a complex local source has size O(1/R) on every remote torus. The axisymmetric inverse just proved gives density O(1/R); local combined-potential evaluation multiplies by O(R) area and O(1/R) kernel, so the regular local Green correction is O(1/R), holomorphically in both local variables. This concerns the regular correction kernel and does not claim to regularize the free source diagonal. It also does not control nonaxisymmetric modes.

More importantly, for an actual outgoing w on the exterior of a fixed enclosing sphere, use its exact Green representation from its two sphere traces. At a remote torus both Phi_3 and its derivative with respect to the fixed sphere normal are O(1/R), uniformly over target points. A bound M on the Cauchy data in, for example, L2 already gives ||w|C||_infinity<=C M/R by Cauchy–Schwarz on the fixed sphere. The stronger smooth Cauchy bounds asserted by SECTION suffice. No multipole truncation or analytic continuation of an arbitrary local input to infinity is being assumed.

Every Q_j(lambda) belongs to a common finite span of regular spherical modes with bounded coefficients. The finite-order j_l recurrence proves O(1/r) decay on real remote spheres, uniformly in lambda. Hence the complete actual torus density caused by w+cQ is O((M+|c|)/R). Evaluating its true outgoing layer potential on the selected larger complex compact gives

    ||S_C[w+cQ]||_holomorphic <= C(M+|c|)/R.

This estimate uses all interactions through A_R^(-1). It uses w and the finite regular controls at the tori, **never the arbitrary local g or v there**. The occurrence of local inputs with remote singularities therefore causes no failure in this feedback estimate.

## C8 — full X_(2L) control, exact tails, and continuity

Finding: **VERIFIED_IN_REVIEW**, conditional on the incoming section. Location: lines 1598–1604 and 1923–1972.

The normalized regular basis psi_l has leading solid zonal harmonic H_l. The integral identity in line 1932 yields |H_l(x)|<=(sqrt(2)||x||_2)^l for complex x; the Bessel series has a degree-independent exponential bound on each fixed ball. Thus the X_L coefficient norm controls the complete local field on the required smaller ball once L is chosen large enough.

For the converse norm estimate, either of the two supplied arguments works. On a real sphere r0 in (4L,5L), the normalized radial factor is at least r0^l/2 for all sufficiently large l, uniformly on that radius interval. Avoiding the finitely many remaining low-order zeros is possible. Legendre orthogonality bounds the coefficient by (2l+1) times the sphere sup norm. Division then gives |a_l|<=2(2l+1)M r0^(-l) for large l, with finitely many fixed low-order constants. Summing (2L/r0)^l gives the claimed X_(2L) bound. Alternatively the imaginary-sphere argument in Module II has a positive modified-Bessel factor at least one and avoids real radial zeros altogether. These are full coefficient estimates, not finite fits.

Consequently a torus field controlled on the complex ball of radius 6L has bounded X_(2L) norm. The required quadrature can be chosen on that same ball. The feedback term and illumination error therefore have one common X_(2L) bound for the entire parameter set and input ball. The exact projections satisfy

    ||(I-P_N)f||_L <= 2^(-N-1)||f||_(2L),
    ||P_N||_(X_L->X_L)=1.

This proves compactness of the actual feedback image in X_L and all tails needed later. It is stronger than pointwise control near the two walls.

For parameter continuity, in a fixed disk parametrization remove a diagonal strip of width epsilon. Its single- and double-layer absolute integrals are uniformly bounded by C epsilon(1+|log epsilon|), including the source-area term. The remaining kernels are uniformly continuous in the finite real radius parameters. Thus every actual CFIE block is continuous in C->C norm. The resolvent identity plus the uniform inverse bound gives norm continuity of the physical density. Separated target kernels depend uniformly continuously on those parameters on the larger complex ball. Central outgoing data are continuous on remote surfaces through their fixed-sphere representation. The coefficient estimate above then upgrades output continuity to X_(2L), hence X_L. No choice of a separate fixed point is made in this argument.

## C9 — one finite radius for all projections and the conditional endpoint

Finding: **VERIFIED_IN_REVIEW**, conditional on all of SECTION. Location: proof-map lines 10–17; Module IV lines 1974–2016; Module V lines 2023–2027.

The order of choices is mathematically sufficient. Enlarge L first; choose a positive small t and the section/winding margin; choose rho on the compact lambda annulus; fix quadrature, beta list, tube radii, finite counts and distinct radial multiples; only then choose one sufficiently large finite R. Constants in every torus estimate depend on these choices but not on the later projection dimension. Take R so that the exact illumination error is <rho/4 and the outgoing feedback is <rho/4 for the uniform section Cauchy/control bounds. This yields ||T||<=rho/2 on the full product.

For every P_N, its norm-one property already gives ||P_N T||<=rho/2. The stronger tail bound gives uniform approximation to the compact image. On the v boundary the first component of v-sP_NT cannot vanish throughout 0<=s<=1. On the lambda boundary the section coefficient map and its straight homotopy to c(0,lambda) stay nonzero by the fixed margin. The two homotopies therefore reduce the finite-dimensional map to (v,c(0,lambda)) without a boundary zero. The product rule follows from its block-diagonal derivative after smooth approximation; the planar degree is outer winding minus inner winding. Its nonzero value gives a zero for every sufficiently large projection (indeed the norm bound itself needs no large N).

At those zeros v_N=P_NT(v_N,lambda_N). The one fixed compact image and its uniform coefficient tails imply precompactness of v_N. A subsequence converges in X_L with lambda_N converging in the compact annulus. Continuity and vanishing projection error give the exact full-space equations v=T and c=0. There is one obstacle family at the already chosen finite R throughout this passage, not a different family C_N or a limiting obstacle at infinity.

At the root, the local identity is g=p+S_C[p+w]. The globally defined field U=p+w+S_C[p+w] has zero trace on the two complete central walls by SECTION and zero trace on every torus by the actual torus Dirichlet problem. Its scattered part is outgoing on the full exterior of A union C; restriction to the exterior of B union C gives the other solution. The materials are distinct because their central components remain nested and separated, while the common tori are disjoint and far away. This conditional endpoint has the prescribed coefficient-one plane and exact full complex far-field equality. Rotation/scaling in lines 19–21 transforms it to the originally fixed k,d, with the stated factor k^(-1) in far-field normalization.

This is a valid implication **from SECTION plus the audited torus construction**. Whether SECTION is established by the frozen central proof must be decided by its assigned independent reconstruction; this role supplies no substitute for that decision.

## Hostile tests, computations, and reproducibility

The main tests were analytic: retaining the delta=0 concentration mass, checking the source-area differentiation, rebuilding the disk Fourier coefficient, allowing a large but fixed finite torus count in all constants, forbidding remote evaluation of a local g, and forcing one R to precede every P_N.

The file exact_diagnostics.py independently implements rational dual-number and Gaussian-rational checks of the sensitive algebra. It was executed with the allowed installed interpreter. EXACT_DIAGNOSTICS_OUTPUT.json records 36 theta-derivative checks, 320 area-normal checks, 60 circle-contact checks, 24 Wronskian/load checks, 201 Fourier-phase checks, 9 four-phasor checks, and 9 concentration-primitive checks; all assertions passed. These are exact structural diagnostics, not a numerical scattering search, an interval certificate for SECTION, or evidence from a small floating residual. The universal identities and uniform estimates are justified analytically above; the finite checks do not replace them.

Replay from the generation workspace:

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'staged_continuation/continuation_094/reviews/C_TORUS/exact_diagnostics.py'

Only installed Python standard-library modules are used. The script does not read any other proof or artifact. No new package or runtime was installed.

The actual native theorem-search response is preserved in SEARCH_TORUS_RAW.json. The query concerned large-major-radius, fixed-cross-section axisymmetric Helmholtz CFIE limits. Its results did not supply this theorem. The closest result concerned shrinking electromagnetic tubes, a different PDE and scaling, and was not imported. Search failure was not used as evidence against the claim.

Primary-source access is recorded in DLMF_RAW.json. Browser access to the raw TeX content type failed, and that actual failure is preserved in DLMF_FORMULAS_RAW.json. Direct public downloads to this review folder then succeeded and were read: dlmf_j_series.tex, dlmf_y_integer.tex, dlmf_y_zero.tex, and dlmf_wronskian.tex. The exact URLs are https://dlmf.nist.gov/10.2.E2.tex, https://dlmf.nist.gov/10.8.E1.tex, https://dlmf.nist.gov/10.8.E2.tex, and https://dlmf.nist.gov/10.5.E2.tex. The outgoing integral normalization was read at https://dlmf.nist.gov/10.9, formulas 10.9.9 with x>0. No uninspected torus asymptotic paper was used.

## Unreviewed remainder and transfer boundary

The raw interval output and source in Module I were read but not reexecuted in this role. N's exact-width outgoing construction, R's real-wall operator, J's terminal-width and complex-modulus estimates, K's uniform winding family, and the extension in Module II require their own complete audits. This report treats their asserted SECTION output as an explicit hypothesis at the indicated interface. It does not import ERRATA's old verdict, author agreement, or any service result.

No SPECIFIC_GAP or COUNTEREXAMPLE_TO_CLAIM was found in the role's audited torus and conditional downstream estimates. That statement is scoped to the listed hypotheses and locations, and does not certify the original problem. The original input remains unresolved by this role until the exact SECTION arrow and the remaining independent review obligations are adjudicated.
