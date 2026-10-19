# R010 B — full comparison sources, radiation matrix, and exact time reversal

Status: author-side working derivation; no independent acceptance. RH_MODE=RETHLAS_ONLY. UNIQUENESS_ONLY. Fresh author B; no A or main draft read. Same problem_id `cb2d/CB2D-R001-20261016`; activation `CB2D-R010-20261019T074408Z-a723e674`; original T0 `2026-10-19T07:44:08Z`, HARD_END `2026-10-19T13:44:08Z`. Requested model gpt-6-astra/ultra; actual backend weights UNKNOWN.

All new files are confined to `results/R010_B/`. No memory/search retry, direct memory write, nested agent/model, verifier, Goal, Git, service, permissions or shared-configuration operation is used. These are exact informal calculations, not computational certificates or a full-target blueprint.

## 1. Frozen assumptions and proof boundary

Use exactly the original smooth Jordan materials, fixed k>0 and d in S1, p(x)=exp(ik d·x) with coefficient one, U_j=p+s_j, full zero original walls, and outgoing s_j. Assume a different equal-far-field pair only to derive necessary consequences. Equality U_1=U_2 is used only on the common unbounded fluid E.

Write L=Delta+k^2, Phi=(i/4)H_0^(1), L Phi=-delta, q_j=partial_(nu_j) U_j with nu_j from material to fluid, and W_j the H1_loc zero extension through D_j. Thus

    L W_j = q_j delta_(Gamma_j),
    W_j = p-S_j q_j,
    F_j(theta) = -integral_(Gamma_j) exp(-ik theta·y)q_j(y) ds.

The R001 finite-order and exposed-geometry arguments, read in full, give the filled Jordan envelope Omega=R2\cl(E), its exterior source q_*, and W_*=U on E, zero on Omega. They also give the complete domains Q_j=G_j\cl(E), including every hidden common fluid component. In X2, Q_j has finitely many Lipschitz Jordan components V; U_j|V belongs to H1_0(V) and solves L U_j=0. We retain the complete eigenspace at k^2. W_* is an auxiliary Lipschitz envelope extension, not a new admissible smooth target material.

The underlying source interface and basic smooth regularity, interior UCP, outgoing Rellich, Sobolev traces/density, Jordan separation, and the J0 plane-wave average are precisely the foundational boundary of the supplied R001 proofs. No new external theorem is imported. The B Carleman proof supplies finite order without depending on an absent C033 original. Historical audit labels are not used in place of the proofs.

## 2. Full graph, orientations, and actual vertex jets

Up to the finite exposed vertices, put

    B_j = Gamma_j intersect partial(Omega)    (exposed open arcs),
    A_j = Gamma_j intersect Omega             (own nonexposed arcs).

There is no claim that hidden intersections of Gamma_1 and Gamma_2 are finite. On B_j, q_*=q_j and nu_*=nu_j. For a component V of Q_j, with outward n_V and g_V=partial_(n_V)U_j:

| Edge of V | Original field used | n_V | g_V |
|---|---|---|---|
| own nonexposed A_j | U_j | -nu_j | -q_j |
| other exposed B_l, l != j | U_j, continued within its own fluid to E | nu_l | q_l |

The second row follows from equality on E and actual smooth traces, not equality of hidden fields. A hidden arc of Gamma_l inside Q_j is not a Dirichlet boundary of U_j.

Here is the pointwise leading-jet sign check at a switch. Choose physical tangent angles so E is 0<theta<alpha, G_1 has tangent half-plane 0<theta<pi, and G_2 has alpha-pi<theta<alpha. The complete one-sided jets of U_1 and U_2 agree at the vertex: each derivative agrees in E and has a continuous actual-side limit. Their lowest nonzero common complex jet is

    P_m = a r^m sin(m theta),   a != 0,
    m alpha = ell pi.

The table below lists leading coefficients after division by m a r^(m-1):

| Ray | Source/normal | Coefficient |
|---|---|---|
| 0, exposed Gamma_1 | q_1, +e_theta(0) | 1 |
| alpha, exposed Gamma_2 | q_2, -e_theta(alpha) | -(-1)^ell |
| pi, hidden Gamma_1 | q_1, -e_theta(pi) | -(-1)^m |
| alpha+pi, hidden Gamma_2 | q_2, +e_theta(alpha+pi) | (-1)^(ell+m) |

For Q_1's sector alpha<theta<pi the outward conormals are therefore q_2 and -q_1; for Q_2's sector alpha+pi<theta<2pi they are -q_2 and q_1. Curved walls change higher terms, not these leading coefficients. After aligning the first actual q coefficient, the second real phase has some higher finite field order n, and the same calculation with n enforces n alpha in pi Z. This is the old gcd restriction, not a new exclusion. No phase monotonicity or nonzero degree is inferred. The global identities below use complete fields and q, not their leading jets.

## 3. Attack I: exact source relation on the complete graph

Define the two compact defects and their sources by

    eta_j = W_j-W_*,
    mu_j = q_j delta_(Gamma_j)-q_* delta_(partial Omega).

Then eta_j belongs to H1(R2), is supported in cl(Omega), and equals U_j on Q_j and zero on the rest of Omega. Its restriction to Omega lies in H1_0(Omega). In distribution form,

    L eta_j = mu_j,
    mu_j = q_j delta_(A_j)-q_l delta_(B_l),  l != j,              (I.1)
    eta_j = -S mu_j.

For each V, the zero extension of U_j|V has source -g_V delta_(partial V): indeed integral_V U_j L phi = -integral_(partial V) g_V phi. The sign table in section 2 proves (I.1) after summing every component. Zero field trace gives no derivative-delta; finite vertices produce no point masses. Coincident hidden arcs, if present, remain in the original signed measures.

Set

    h = eta_1-eta_2 = W_1-W_2,
    sigma = mu_1-mu_2 = q_1 delta_(Gamma_1)-q_2 delta_(Gamma_2).

Thus Lh=sigma and h=-S sigma. Almost everywhere its exact values are

| Region | h |
|---|---|
| E | 0 |
| D_1 intersect D_2 | 0 |
| D_2\cl(D_1) | U_1 |
| D_1\cl(D_2) | -U_2 |
| hidden common fluid H | U_1-U_2 |

For every homogeneous Helmholtz test v defined on a neighborhood of cl(Omega), distributional integration with a cutoff equal to one near that support gives

    <mu_j,v>=0,       <sigma,v>=0.                              (I.2)

In particular, for all real xi (and also their entire complex extensions),

    sigma_hat(xi) = (k^2-xi·xi) h_hat(xi).                      (I.3)

Here Fourier transforms use exp(-i xi·x), and xi·xi has no complex conjugation. Equality of far fields is the restriction to xi=k theta. This formula does not claim a support-function growth law for either original source.

### 3.1 The attempted fixed-p amplification, with every body term

To test whether multiplication by the one actual incident p creates an independent source condition, calculate on the whole plane:

    L(ph)=p sigma+2ik p d·grad(h)-k^2 p h.                     (I.4)

The last two terms are present. Pair against v with Lv=0 and integrate the derivative term by parts; compact support removes the exterior boundary term. The result is

    <sigma,pv> = integral h p (2ik d·grad(v)-k^2 v).            (I.5)

For v=exp(-ik theta·x), |theta|=1, this is exactly

    integral_(Gamma_1) p v q_1 - integral_(Gamma_2) p v q_2
       = k^2(2 d·theta-1) integral_(Omega) p v h.               (I.6)

At theta=d, the weight pv is one, and (I.6) becomes integral sigma=k^2 integral h, the zero Fourier frequency of Lh=sigma. At d·theta=1/2, both sides vanish because k(theta-d) lies on the original characteristic circle. In general (I.6) is precisely (I.3) evaluated at xi=k(theta-d). It is not an additional homogeneous orthogonality condition.

The body integral in (I.6) is explicitly

    integral_(D_2\cl D_1) pv U_1
      - integral_(D_1\cl D_2) pv U_2
      + integral_(H_all) pv(U_1-U_2).                          (I.7)

No hidden component is dropped, irrespective of its boundary intersection complexity.

### 3.2 Mixed source pairing and the hidden overlap

Weak integration by parts against the other compact defect gives

    <mu_1,bar(eta_2)>
      = -integral_(H_all) grad U_1·grad bar U_2
          +k^2 integral_(H_all) U_1 bar U_2
      = overline(<mu_2,bar(eta_1)>).                           (I.8)

Equivalently the left side is integral_(A_1) q_1 bar(eta_2), since eta_2 has zero trace on partial Omega. The right source side keeps the analogous original-wall trace. H_all=Q_1 intersect Q_2 up to zero-measure boundaries. Thus this is a Hermitian overlap pairing, not a modulus square or zero-pairing statement. If H_all is empty, both sides are zero and no contradiction follows. The diagonal identity is <mu_j,bar(eta_j)>=0, because every complete cell is a Dirichlet eigenfield. This zero is the indefinite Helmholtz energy; it is not a positive energy certificate.

### 3.3 First failure and exact abstract stress test

The first invalid proposed step would be to delete the RHS of (I.5), or to infer a sign for (I.8). Neither follows from the actual hypotheses. This is a completed failure diagnosis of this attack, not evidence against the original uniqueness statement.

For a strictly abstract check of the deletion, choose any nonzero real smooth compact bump b>=0 and set sigma_b=L b. There are no obstacles, no actual q, and no physical scattering claim in this example. It has compact support and sigma_b_hat(k theta)=0 for every theta, exactly. At theta=d the supposed extra zero moment would give integral sigma_b=0, whereas direct integration gives

    integral sigma_b=k^2 integral b>0.

The retained RHS in (I.6) gives exactly that value. This falsifies only the inference from compact-source nonradiation to the extra zero moment. The example is not an original-material counterexample or a density search.

The same failure survives in a surface-source example with two independent phases. Put a=k/sqrt(10), V=(0,pi/a)^2, X=ax, Y=ay, and

    U=sin(X)sin(3Y)+i sin(3X)sin(Y).

Then LU=0, U vanishes on the entire square boundary, and its two real phases are independent eigenfunctions. Extend U by zero and put sigma_V=-(partial_n U)delta_(partial V). Its entire far pattern is zero by Green's identity, whereas

    integral sigma_V=k^2 integral_V U=(40/3)(1+i) != 0.

This has only mathematical polygonal cell geometry and no original smooth materials or prescribed plane-wave exterior. It strengthens the abstract countercheck, but is not a physical instance.

### 3.4 A fully computed mixed-overlap challenge

Here is a separate abstract test of replacing (I.8) by a real quantity or modulus square. Let a=k/sqrt(5), L0=pi/a, b=L0/2,

    V_1=(0,L0)^2,  V_2=(b,L0+b) x (0,L0),
    Z(x,y)=sin(ax)sin(2ay)+i sin(2ax)sin(ay).

Let eta_1 be the zero extension of Z|V_1, eta_2 that of i Z(x-b,y)|V_2, and mu_j=L eta_j. Both cells have the same k, zero full boundary, and independent real phases. Each mu_j is a full boundary source with zero far pattern. On the right edge x=L0 of V_1,

    -partial_n Z=a sin(2ay)-2ia sin(ay),
    bar(eta_2)=-i sin(2ay).

All other edges contribute zero, and orthogonality of sin(ay) and sin(2ay) gives exactly

    <mu_1,bar(eta_2)>=-i pi/2,
    <mu_2,bar(eta_1)>=+i pi/2.                                (I.9)

This verifies the Hermitian relation and falsifies an abstract assertion of realness or nonnegative diagonalization. These translated square cells do not assert the complete original graph matching or a physical same-data pair. They are only a check on what the weak overlap calculation by itself can imply. No parameters were optimized.

Result of Attack I: full graph bookkeeping and a precise product-test failure, grade D only. The construction does not improve on the original Green/source balance and does not exclude an actual class.

## 4. Attack II: full radiation matrix, time reversal, and source rank

This attack adds a different input: the exact outgoing/incoming kernel difference, the complete smooth far-field correction, and the original plane-wave atomic incident part. It does not alter the physical experiment or solve another scattering problem. Only the already available U_j and their conjugates are used. Its aim is to test whether full-source radiation positivity and two-phase closure give a source restriction unavailable to Attack I.

### 4.0 The full three-source radiation matrix

Write lambda_1=q_1 delta_(Gamma_1), lambda_2=q_2 delta_(Gamma_2), lambda_*=q_* delta_(partial Omega). Retain two independent integration variables in

    R(lambda_a,lambda_b)
      = integral integral J0(k|x-y|) d(lambda_a)(x) d(bar(lambda_b))(y)
      = (1/(2pi)) integral_(S1) F_a(theta) bar(F_b(theta)) dtheta.

The last equality follows by the full-circle J0 average and Fubini. It is a legitimate positive kernel with two source variables, not a reflected-arc pairing or a contraction onto x=y. Since all three actual source patterns equal F, their exact matrix is

    [R(lambda_a,lambda_b)]_(a,b=1,2,*)
       = M [[1,1,1],[1,1,1],[1,1,1]],
    M=||F||^2/(2pi)=4 Im F(d)>0.                             (II.0)

On the actual X2 graph these three distributions are linearly independent. In fact a short nonexposed Gamma_1 half-arc adjacent to an exposed switch lies strictly inside D_2 and does not meet Gamma_2 or partial Omega. Its actual q_1 cannot vanish on the whole arc, by boundary finite order. Testing there isolates the coefficient of lambda_1. The analogous Gamma_2 half-arc isolates lambda_2, and a nonzero exposed arc then isolates lambda_*. This proof needs no claim about all hidden intersections. Consequently their three-dimensional source span contains precisely the two-dimensional nullspace generated by mu_1=lambda_1-lambda_* and mu_2=lambda_2-lambda_* for this radiation form.

The equality M=4 Im F(d) uses exactly the supplied two-dimensional optical normalization; the matrix formula itself does not need the optical theorem. The original incident pairing is also the same for all three: integral bar(p) d(lambda_a)=-F(d). It annihilates these two differences. Thus a strict source-positivity argument already fails at an exact, identified nullspace; the physical fixed-p term is not missing from the calculation. This is a necessary algebraic description under the hypothetical pair, not an existence claim or a new exclusion.

Write

    (C F)(theta)=overline(F(-theta)),
    H[a](x)=integral_(S1) exp(ik theta·x) a(theta) dtheta,
    c=1/(4pi).

On real physical points, the full kernel identity is

    Phi-bar(Phi)=(i/2)J_0(k|x-y|).                             (II.1)

The J0 average and the actual far-field source formula give, for each original j,

    integral_(Gamma_j) J_0(k|x-y|) bar(q_j(y)) ds
       = -(1/(2pi)) H[C F](x).                                (II.2)

Conjugating the complete zero-extension identity W_j=p-S_j q_j and using (II.1)-(II.2), with all regular terms retained, yields

    bar(W_j) = P^T-S_j bar(q_j),
    P^T = bar(p)-i c H[C F].                                  (II.3)

Its outgoing single-layer term has far field C F. The same P^T occurs for both j because F_1=F_2=F. Equation (II.3) is a mathematical decomposition of the conjugate original field. P^T is generally not the allowed physical incident p, nor the pure opposite-direction wave bar(p). No auxiliary physical scattering solution has been introduced.

The complete source transformation is therefore

    T:(p,F,q_1,q_2,W_1,W_2)
       -> (bar(p)-i c H[C F], C F, bar(q_1),bar(q_2),bar(W_1),bar(W_2)).  (II.4)

Its twice-applied incident term is

    overline(P^T)-i c H[C(CF)]
      = p+i c H[F]-i c H[F]=p.                               (II.5)

Here overline(H[C F])=H[F] after changing theta to -theta. Thus T^2 is exactly the identity, including the full incident term; q_j and W_j likewise return after two applications.

### 4.1 The rank-growth attempt is explicitly closed, not left speculative

The attempted route was: use global equal source data to generate more independent actual restrictions, repeat until exceeding the finite complete eigenspace of a cell, then contradict resonance. Calculation (II.5) prevents its first repetition. On every complete Q_j cell, the generated fields lie in the complex span of U_j and bar(U_j). This span has dimension exactly two, since a complex relation between U_j and its conjugate would make Re U_j and Im U_j real-linearly dependent; own-exterior continuation and the original p forbid that.

The two incident terms p and P^T are also independent. The needed fact H[C F](x)=o(1) as |x| tends to infinity has a direct proof: remove angular neighborhoods of size delta around the two stationary points of theta·x; their integrals have magnitude at most C delta because F is smooth. On the remaining circle, integration by parts gives O_delta(1/|x|), uniformly in x/|x|. First let |x| tend to infinity, then delta to zero. On x=t d+R e, e perpendicular to d and t fixed, a relation A p+B P^T=0 therefore implies A exp(ikt)+B exp(-ikt)=0 for all t, hence A=B=0. This is only independence of two constructed terms, not a new physical illumination or a third phase.

Linearity and repeated T therefore preserve the same two-dimensional span. There is no justified infinite ladder of independent resonant modes. The failure is algebraic T^2=Id, not lack of a dimension estimate, and it retains every cell and every resonance kernel.

### 4.2 Nonzero regular correction and its exact optical size

The correction cannot simply be removed. The original source formula gives for either j

    integral_(Gamma_j) bar(q_j(x)) overline(H[C F](x)) ds_x
       = -integral_(S1) |F(theta)|^2 dtheta.                   (II.6)

Since a nonempty original obstacle has F!=0, the RHS is strictly negative. Thus H[C F] cannot vanish on an entire original wall. This is the conjugated version of the old R001 full-source/J0 pairing, not a new source exclusion.

The same computation with mu_j or sigma gives zero, since the envelope and original sources have identical far fields. Also bar(eta_j)=-S bar(mu_j) and bar(h)=-S bar(sigma): their J0 correction vanishes exactly. On hidden common fluid this operation retains bar(U_1)-bar(U_2), not zero.

Including all six sources lambda_1,lambda_2,lambda_* and their conjugates gives a radiation matrix with every 3-by-3 block constant, determined by

    [[M,B],[bar(B),M]],
    B=(1/(2pi)) integral F(theta) overline(C F(theta)) dtheta.

Its rank is at most two; the compact differences and their conjugates stay in its kernel. No claim that |B|<M follows from the supplied two-phase independence, so even that possible strictness is not assumed. If one instead uses the R001 strictly positive derivative Gram generated by D_d and K_o, the full-source comparison repeats the same Gram in every source-color block. The diagonal-copy differences remain a nullspace. This recovers, rather than upgrades, the old strict-Gram scope.

Result of Attack II: an exact full-source involution and explicit failure of the repeated-rank route, grade D only. It uses information absent from the compact-support product calculation, but reduces its generated cell fields to the already required two phases. It provides no T/S/I promotion and no actual counterexample.

## 5. Remaining work and provenance boundary

This is a phase-one author artifact. Its only first open target arrow remains: the full fixed-p condition, together with the actual full-wall/source compatibility on the entire X2 graph, excludes a distinct original pair. Neither (I.6) nor (II.5) supplies that implication. In particular the failure of rank growth is exact; it should not be handed off as an unperformed search for a third time-reversed field.

One concrete input not used beyond first-order traces here is the entire tangential jet matching of the original conormals through all exposed vertices, with the same smooth original wall returning through A_j. Equations (I.1)-(I.8) use only weak conormals and equal far fields; (II.3) merely conjugates them. A useful next calculation would have to retain that higher wall-jet coupling or another independent actual-wall constraint, rather than reapply these identities or revive the frozen R009 correction closure. This records unused input, not an asserted missing theorem or a fresh branch launch.

No R009 source original was supplied in this author's reference directory. R009 restrictions are used only as instructions and explicitly attributed scope summaries in the supplied TASK/REVIEW/FAILURE files. No R009 proof, no absent R001 second report, and no external Pharos/C033 original is claimed read or independently reaudited. The present two attacks do not rely on those absent originals. Detailed source requests and read statuses are recorded in the read ledger.

Reproduction: check (I.1) by the two true conormal signs; test the compact distribution against exp(-i xi·x); expand L(ph) and integrate the derivative once; compute the off-diagonal weak pairing before dropping any hidden domain; then use H0^(1)+H0^(2)=2J0 and the complete source formula to reproduce (II.3), and conjugate a second time. These steps use no floating-point computations, free densities in the physical class, spectral truncation, or whole-target verification.
