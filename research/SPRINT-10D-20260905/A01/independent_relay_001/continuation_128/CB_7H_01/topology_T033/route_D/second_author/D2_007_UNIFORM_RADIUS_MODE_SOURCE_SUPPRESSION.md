# D2/007 — uniform actual-source suppression over the paid radius mode

AUTHOR_RESEARCH, continuation003. This is a new quantified continuation, not an edit of D2_005 or D2_006 and not independent acceptance. The question is whether the SAME backward-ray layout, under the single real radius mode b_i=m(R+ih)/N, can recover a fixed fractional pair-residual gain by varying m over its whole paid positive cap as N grows. Each m has its own exact complete matrix and original-plane source. No density is a physical control.

## 1. Fixed hypotheses, constants, and what the paid cap means

Fix the two actual bounded smooth sound-soft backgrounds D_1,D_2 with connected own exteriors, the original k>0, d in S², and the coefficient-one plane p(x)=exp(ik d·x). Write U_j=p+s_j and F=F_1-F_2, with s_j=exp(ikr)F_j/(4pi r)+O(r^-2). No nonzero assumption on F is needed for convergence; the fractional-gain consequence will assume ||F||>0.

Use the full spaces X=H^(-1/2)(S²), Y=H^(1/2)(S²) with squared harmonic weights (2l+1)^(-1), (2l+1), respectively, and [f,v]=integral f conjugate(v), linear in the first entry. S0:X->Y is an isometry. Sequence norms are l². Every harmonic degree is retained.

Freeze an admissible cap bar_beta, bar_b=h bar_beta, bar_a=pi bar_beta, h=pi/k, and a sufficiently large R_0>=h, as paid in D2_001. In particular bar_a<=1/4 and the complete coercivity margin satisfies

    c0=1-4 bar_a²-2 bar_beta log 2 (1+2 bar_a²/3)
         -C_sum bar_beta²(1+bar_a)-C_D bar_b/(hR_0)>=1/2. (1.1)

The source and old-return constants are bounds of the fixed actual old forward problems, uniform beyond R_0 and for radii <=bar_b. R_0 also ensures that all new closed balls lie in true common remote fluid. Fix ONCE a finite R>=R_0, and a positive m_cap with 2m_cap<=bar_beta. These quantities do not subsequently change with m or N.

This condition on m_cap is substantive: a cap paid only for invertibility of the isolated S_a, as in the OLD small-interaction argument of D2_006, is not by itself a full-array cap. The theorem below uses precisely the existing full-array cap (1.1). It does not assert a result for an arbitrary larger cap. No cap is retuned as m varies.

For every real 0<m<=m_cap and integer N>=max(3,R/h), define

    L=log N, r_i=R+ih, x_i=-r_i d,
    b_i=m r_i/N, beta_i=b_i/h=m(i+R/h)/N,
    a_i=pi beta_i, y_i(xi)=x_i-b_i xi.                (1.2)

Then 0<beta_i<=2m<=bar_beta. These are actual separated finite sphere walls. The material D_j union these N balls is disconnected, and its own fluid is connected. The radii depend on m, while the centres and original backgrounds do not.

All unspecified C below may depend on k, the fixed backgrounds and their full forward bounds, R, the fixed cap and c0, but NOT on m or N. The displayed factors 1/m will never be incorporated into such a C. Dependence on R is permitted because R is fixed in the statement.

## 2. The full physical system and uniform dependencies

For each j use its complete Dirichlet Green kernel G_j=Phi+R_j, with Phi(z)=exp(ik|z|)/(4pi|z|). The exact total field is represented by

    U_(j,N,m)(y)=U_j(y)-sum_i b_i integral G_j(y,y_i(eta))tau_(j,i)(eta).

Set v_(j,i)=(-1)^i sqrt(b_i)tau_(j,i) and

    g_(j,i)=(-1)^i sqrt(b_i)U_j(y_i),
    A_j(m,N)v_j=g_j.                                (2.1)

For each positive m this diagonal change of variables is invertible on the full finite product space. Its inverse is not claimed uniformly bounded as m goes to zero. All estimates are in the SAME fixed weighted-coordinate space l²X; no conversion to an unweighted density estimate is used.

The complete decomposition is

    A_j=diag S_ai+K+iJ+E^op+B_j,                     (2.2)

where K and J are the Hermitian real and imaginary parts of the free leading cross block. K has kernel

    K_il=sqrt(b_i b_l)/(4pi h|i-l|)(c_i tensor c_l+s_i tensor s_l),
    c_i(xi)=cos(a_i xi·d), s_i(xi)=sin(a_i xi·d), i!=l,

and zero diagonal. A tensor f tensor q here acts by v -> f integral q v, without conjugation. Rephasing exp(ik|i-l|h)=(-1)^(i+l) is exact for ALL m because the centres have not changed. Surface phases a_i are retained in c_i,s_i and S_ai.

D2_001 supplies, for both backgrounds and every radius vector below the paid cap,

    ||A_j^(-1)||_(l²Y->l²X)<=c0^(-1),
    ||E^op||<=C_sum bar_beta²(1+bar_a),
    ||B_j||<=C_D S_N, ||B_1-B_2||<=C_12 S_N,
    S_N=sum_i b_i/r_i².                             (2.3)

These estimates were derived from the full scaled kernels with separate surface derivatives, the finite Toeplitz lower bound, and both actual old-wall solution maps. They are not a monopole inverse. No m log N smallness is imposed.

D2_004 supplies the complete discrete-Hilbert bound

    ||J||<=2pi bar_beta bar_a sqrt(1+2bar_a²/3),

and the exact flux identity

    Im[A_j v,v]=k/(16pi²)||Q_j v||²_L²(S²),
    ||Q_j||<=C_Q,                                   (2.4)

with C_Q independent of m,N. Indeed the full imaginary diagonal is bounded by 3bar_a, and E^op,B_j are bounded by (2.3), with S_N<=bar_b/(hR_0). The flux pairing is Hermitian; the potential output and tensor formulas are bilinear. All imaginary radiation and old-wall returns remain present.

The plane source and complete old scattered source are

    (g_plane)_i=sqrt(b_i)exp(-ikR)exp(-ia_i xi·d),
    ||g_j-g_plane||<=C_src sqrt(S_N),
    ||g_1-g_2||<=C_W sqrt(S_N).                      (2.5)

All constants in (2.3)-(2.5) are uniform on the cap and in the specified remote region. They apply separately to the two actual old backgrounds. They do not use the fixed-m density conclusion of D2_005 or extend its unspecified constants to m=0.

## 3. Full local inverse, parity, and the exact trial

Put kappa=1-4bar_a²>0. The full local sphere maps satisfy, for 0<=a<=bar_a,

    Re[S_a q,q]>=kappa||q||_X²,
    ||S_a||<=1+4bar_a²+3bar_a, ||S_a^(-1)||<=kappa^(-1).

The kernel derivative S_a'=i exp(ia|xi-eta|)/(4pi) is uniformly bounded with separate first surface derivatives. The kernel-to-trace estimate of D2_001 therefore gives a uniform operator derivative and

    (S_a^(-1))'=-S_a^(-1) S_a' S_a^(-1).

Let c_a=cos(a xi·d), s_a=sin(a xi·d), and define the full bilinear moments

    M_c(a)=integral c_a S_a^(-1)c_a,
    M_s(a)=integral s_a S_a^(-1)s_a.

Antipodal parity commutes with S_a and its inverse, so both mixed moments vanish. For a real profile f and q=S_a^(-1)f, the precise convention is

    [S_a q,q]=conjugate(integral f q),
    Re M_f>=kappa||q||_X²>=kappa||f||_Y²/||S_a||².

Consequently, with positive constants fixed on the cap,

    Re M_c>=c_c>0, |M_c|+|M_c'|<=C,
    Re M_s>=c_s a², |M_s|<=C a², |M_s'|<=C a.       (3.1)

For the last derivative bound use ||s_a||_Y<=Ca, ||s_a'||_Y<=C and the uniform inverse derivative. The positive lower bound for s_a follows from sin(at)/(at)>=sin(bar_a)/bar_a and its L² norm. These estimates remain valid at a=0 by continuity; none involves 1/a or 1/m.

Set lambda_i=beta_i L/(2pi) and define the mathematical trial

    tauhat_i=exp(-ikR){S_ai^(-1)c_i/(1+lambda_i M_c(a_i))
                       -i S_ai^(-1)s_i/(1+lambda_i M_s(a_i))},
    vhat_i=sqrt(b_i)tauhat_i.                        (3.2)

The exact local identity is

    {S_ai+lambda_i(c_i tensor c_i+s_i tensor s_i)}tauhat_i
          =exp(-ikR)(c_i-i s_i).                    (3.3)

This is an identity using the FULL S_ai inverse, not a restriction of the density to two harmonics. The trial does not assert a physical choice of charges. It is inserted into the exact physical system only to estimate its complete residual.

By (3.1), denominators have magnitude at least 1+c beta_i L and 1+c beta_i³L. Thus

    ||vhat||²<=C sum_i [beta_i/(1+c beta_i L)²
                           +beta_i³/(1+c beta_i³ L)²]. (3.4)

The C and c here are uniform for the entire m interval.

## 4. The arithmetic grid: expose rather than hide the factor N/m

The two nonnegative majorants in (3.4), denoted G_c(beta),G_s(beta), are unimodal, and each has supremum <=C/L. For any translated arithmetic grid of step Delta=m/N in [0,bar_beta], a nonnegative unimodal function G obeys

    sum_i G(beta_i)<=Delta^(-1) integral_0^bar_beta G(beta)d beta
                                      +2 sup G.     (4.1)

Proof: compare the rectangles to adjacent intervals on the increasing and decreasing sides of the maximum. At most the two rectangles adjoining the turn or ends are unpaired. The translation mR/(hN) changes neither the spacing nor this inequality. No grid is replaced by a sampled integral.

Direct changes of variable give

    integral_0^bar_beta G_c<=C L^(-2)log(2+L),
    integral_0^bar_beta G_s
        <=L^(-4/3) integral_0^infinity z³/(1+c z³)² dz
        <=C L^(-4/3).                               (4.2)

The latter integral converges at both endpoints. Hence the EXACT finite-sum bound is

    ||vhat||²<=C (N/m)[L^(-2)log(2+L)+L^(-4/3)]+C/L
             <=C (N/m)L^(-4/3).                     (4.3)

For the last line, log(2+L)/L^(2/3) is bounded on L>=1. The grid error is absorbed since (m/N)L^(1/3)<=m_cap(log N)^(1/3)/N is bounded for N>=3. This explicitly pays its possible small-m dependence; the constant is independent of the actual m.

Write H_(N,m)=sqrt(N/m)L^(-2/3). Equation (4.3) gives ||vhat||<=C H_(N,m). This is deliberately loose as m tends to zero, but is a valid bound on the same full trace-space trial.

## 5. Full long-range residual, including both endpoint rows

For fixed L, define on the WHOLE cap interval

    f_c(beta)=beta M_c(pi beta)/(1+beta L M_c(pi beta)/(2pi)),
    f_s(beta)=-i beta M_s(pi beta)/(1+beta L M_s(pi beta)/(2pi)).

For z(beta)=beta M_c(pi beta), (3.1) gives Re z>=c beta, |z|<=C beta, |z'|<=C. For z=beta M_s(pi beta) it gives Re z>=c beta³, |z|<=C beta³, |z'|<=C beta². Since

    d/d beta [z/(1+Lz/(2pi))]=z'/(1+Lz/(2pi))²,

we obtain, uniformly in beta and L>=1,

    |f_c|+|f_s|<=C/L, |f_c'|+|f_s'|<=C.             (5.1)

Here f_s carries only the displayed factor -i. Positivity is used for the denominator of z, not falsely for -iz. On the actual shifted grid,

    |f(beta_l)-f(beta_i)|<=C min(m|l-i|/N,1/L)
                               <=C min(|l-i|/N,1/L), (5.2)

where the final C absorbs at most the fixed max(1,m_cap). It never absorbs 1/m. These beta derivatives are derivatives of the explicit trial amplitude. They are NOT derivatives of the actual physical field with respect to a wall motion.

The exact real leading action is

    (K vhat)_i=exp(-ikR)sqrt(b_i)/(4pi)
       [c_i sum_(l!=i) f_c(beta_l)/|l-i|
         +s_i sum_(l!=i) f_s(beta_l)/|l-i|].          (5.3)

The local term in (3.3) has the same factor and replaces each sum by 2L f(beta_i). This equality checks the h, 2pi and phase factors explicitly: b_l/h=beta_l and lambda_i=beta_i L/(2pi).

For the difference-of-values part, split the exact finite sum at N/L to get

    sum_(n=1)^N min(n/N,1/L)/n<=C log(2+L)/L.        (5.4)

The first part is at most 1/L; the remaining harmonic range contributes at most C log(2+L)/L. Each side of i costs only a factor two.

For the remaining endpoint part write

    e_i=H_(i-1)+H_(N-i)-2log N, H_0=0.

The bound |H_(q-1)-log q|<=C for q>=1 yields

    |e_i|<=C+|log(i/N)|+|log((N+1-i)/N)|.

Since log²x decreases and is integrable on (0,1),

    sum_i log²(i/N)<=N integral_0^1 log²x dx=2N,
    sum_i |e_i|²<=C N.

Crucially b_i<=2hm, so

    sum_i b_i |e_i|²<=C mN,
    B_N=sum_i b_i=m[R+h(N+1)/2]<=2hmN.              (5.5)

This includes i=1,N; their logarithmically large individual errors have not been discarded. The uniformly bounded Y norms of c_i,s_i, (5.1), (5.4), and (5.5) now prove

    ||K vhat-(local term)||_l²Y
                <=C sqrt(mN) log(2+L)/L
                <=C H_(N,m).                       (5.6)

The ratio of the first right side to H_(N,m) is exactly m log(2+L)/L^(1/3), bounded by a fixed multiple of m_cap. Thus this absorption also introduces no hidden inverse power of m.

## 6. Actual complete sources and the uniform solved-density bound

The other blocks in (2.2) have uniform norms by (2.3)-(2.4); in particular all imaginary radiation, the full complex cross-kernel remainder, and the complete old Green return act on vhat with norm <=C H_(N,m). S_ai is already solved completely inside (3.3); its imaginary part is not discarded or counted twice.

The elementary source sums, valid for every allowed m,N, are

    S_N=(m/N)sum_i 1/(R+ih)
       <=m/(Nh)log(1+Nh/R)<=2mL/(Nh),
    T_N=sum_i b_i/r_i^4=(m/N)sum_i 1/(R+ih)^3
       <=m/(2NhR²).                                (6.1)

Here R>=R_0>=h. The bounds follow by integration of decreasing r^(-1), r^(-3); no asymptotic grid limit is used. The scattered source in (2.5) obeys

    ||g_j-g_plane||<=C sqrt(mL/N)<=C H_(N,m),        (6.2)

because its ratio to H_(N,m) is m L^(7/6)/N, bounded by the fixed cap times a bounded function of N>=3.

Combining the EXACT plane identity (3.3), the complete residual (5.6), all the other blocks, and (6.2), gives

    ||A_j vhat-g_j||<=C H_(N,m).

The full coercive inverse (2.3), not a Neumann-small assumption, yields

    v_j=vhat+A_j^(-1)(g_j-A_j vhat),
    ||v_j||_l²X<=C sqrt(N/m)L^(-2/3), j=1,2.        (6.3)

Every constant here is independent of m,N. Undoing the finite positive-radius conjugation and using the complete Green representation enforces zero trace on EVERY new sphere and EVERY old wall. The correction is outgoing; the incident plane remains exactly p. Exterior uniqueness identifies this solution with the actual physical response for EACH m. No uniform bound for the inverse conjugating map and no value at m=0 are needed.

## 7. Exact paired output, uniform over the entire positive interval

Define Q_j and the ACTUAL solved coefficient as in D2_004:

    (Q_j v)(theta)=sum_i (-1)^i sqrt(b_i)
                       integral U_j(y_i(eta);-theta)v_i(eta),
    t_(N,m)=exp(ikR)/(4pi)sum_i sqrt(b_i)/r_i
                                  integral exp(ia_i eta·d)v_(2,i).

The auxiliary incident directions occur only in the reciprocity representation of the output, not as changed physical forcing. The complete actual difference U_1(y_i;-theta)-U_2(y_i;-theta) has leading term exp(ikr_i)exp(ia_i eta·d)F(theta)/(4pi r_i) and a remainder bounded by C_ret/r_i² in L²_theta Y_eta. This bound is uniform on the fixed cap, derived from the fixed old forward family and its radial expansion. It is not a uniform bound in positive angular-derivative norms; the D006 angular erratum remains in force.

Thus the exact physical identities, retaining both background responses, are

    v_1-v_2=A_1^(-1)[g_1-g_2-(B_1-B_2)v_2],
    (Q_1-Q_2)v_2=t_(N,m)F+E_(N,m),
    F_N(m)=(1-t_(N,m))F-Q_1(v_1-v_2)-E_(N,m),       (7.1)

with ||E_(N,m)||<=C_ret sqrt(T_N)||v_2||. By (6.1)-(6.3), duality and (2.3),

    |t_(N,m)|<=C sqrt(S_N)||v_2||<=C L^(-1/6),
    ||E_(N,m)||<=C R^(-1)L^(-2/3),
    ||v_1-v_2||<=C[sqrt(mL/N)+sqrt(m/N)L^(1/3)]
                   <=C sqrt(mL/N).                 (7.2)

The factors sqrt(m) in sqrt(S_N),sqrt(T_N) cancel the displayed 1/sqrt(m) in (6.3) exactly. They do not multiply an unspecified m-dependent constant. The first term in the paired density bound is the complete actual old-source difference, and the second is the full reflected-kernel difference acting on the solved v_2.

Use the uniform FULL L² radiation bound (2.4) in (7.1). For all allowed m,N,

    ||F_N(m)-F||_L²
       <=C[||F|| L^(-1/6)+R^(-1)L^(-2/3)+sqrt(mL/N)]
       <=C_*[L^(-1/6)+sqrt(L/N)].                   (7.3)

C_* depends only on the frozen objects listed in section 1, and is independent of m,N. This establishes convergence uniform on the open-at-zero, closed-at-cap interval, not merely pointwise convergence for each fixed m. As a check, the exact identity with ||Q_1-Q_2||<=C sqrt(S_N) gives the same leading L^(-1/6) bound directly.

If f=||F||>0 and delta>0 is fixed, choose N_delta so that the right side of (7.3) is <delta f. Then for EVERY N>=N_delta and EVERY 0<m<=m_cap,

    ||F_N(m)||>(1-delta)f.                           (7.4)

For physical reuse at the SAME N, this also compares any two positive settings m,m0. Put epsilon_N=C_*[L^(-1/6)+sqrt(L/N)]. From (7.3),

    ||F_N(m)-F_N(m0)||<=2epsilon_N,
    ||F_N(m0)||>=f-epsilon_N.

Once epsilon_N<f and 2epsilon_N<delta(f-epsilon_N), no choice m in the paid interval can give

    ||F_N(m)||<=(1-delta)||F_N(m0)||.                (7.5)

This is a comparison of separately solved actual physical fields, not a derivative or freely prescribed loading argument. It permits m0,m to depend arbitrarily on N within this one-dimensional interval.

## 8. Attack findings, limitations, and first unpaid physical arrow

The proposed chain survives with the explicit full-array cap condition (1.1). The only inverse powers of m required are the displayed grid factor N/m and its square root. The profile derivative, shifted grid, endpoint rows, source remainder, full inverse and output map introduce none beyond them. The finite endpoint calculation and normalization (5.3) rule out the suggested endpoint or phase failure. No derivative of an actual physical wall response has been inferred from f'(beta).

D2_006 remains unchanged and consistent: m_N=(log N)^(-2) eventually lies in this interval and produces a shrinking positive finite gain while F_N(m_N) tends to F. Equation (7.3) rules out a fixed positive fractional gain persisting at arbitrarily large N, even after choosing m_N anywhere in the whole paid interval. It does not rule out useful isolated finite-N gains, including the gain proved in D2_006.

The result covers ONLY simultaneous scaling b_i=m(R+ih)/N, fixed centres, fixed R, fixed old backgrounds and the original plane. It makes no claim for arbitrary positive radius vectors, other real wall motions, centre changes, arbitrary loadings, larger caps, different backgrounds varying with N, or all finite N. In particular it is not a general obstruction to physical reuse or to a different complete-source construction.

Every array is finite and disconnected from its background. Its common exposed walls remain incompatible with using them unchanged in a distinct exact whole-CB same-data endpoint. Support grows with N; no infinite material or bounded-support limit is asserted. This is a layout-specific design boundary, not CB completion or an independently accepted theorem. M retains the connection and cumulative geometry work.

First unpaid physical arrow: realize a useful whole-CB correction with its complete added-wall and connection response cost below the actual paid gain. No such realization or cumulative geometric control follows from this radius-mode countertest.

Reproducibility: verify the cap inequality (1.1) using the actual fixed old forward constants; read D2_001 for full trace-space coercivity and kernel remainders, D2_004 for the flux and pair identities, and reconstruct sections 3-7 above. All sums and integrals are exact estimates. No numerical experiment, service call, descendant, formalization, or acceptance is used.

## 9. Scoped author theorem (last)

For the fixed actual pair and original coefficient-one plane, choose a fixed full-array admissible cap and R as in (1.1), and fix 0<m_cap<=bar_beta/2. There are constants C,C_* independent of m,N such that for EVERY real 0<m<=m_cap and EVERY integer N>=max(3,R/h), the exact two disconnected sphere-augmented physical problems with centres -(R+i pi/k)d and radii m(R+i pi/k)/N satisfy the full-density bound (6.3), the coefficient and pair bounds (7.2), and

    sup_(0<m<=m_cap) ||F_N(m)-F||_L²
                <=C_*[(log N)^(-1/6)+sqrt(log N/N)] ->0.

Proof: sections 2-7. If F is nonzero, the quantified no-fixed-fraction conclusions (7.4)-(7.5) follow, including reuse between any two settings in the paid radius interval at the same sufficiently large N. This is an AUTHOR-only complete-source statement for the specified one-parameter layout. Independent review NOT_RUN; fresh NOT_SUBMITTED; formalization NOT_FORMALIZED. Terminal lane verdict CHECKPOINT; original CB/SC target unchanged.
