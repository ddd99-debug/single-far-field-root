# Proof of T_RN_transverse

AUTHOR_RESEARCH; independent review pending. The exact theorem is the accompanying STATEMENT_PACKET_001.md. This proof does not use the truth of T_QN, an analytic-D assumption, or an endpoint continuation premise.

## 1. Imported actual objects, and conventions

The complete physical foundation is local-C048, Appendix F section2, supplied in dependencies/C048_P.md. For a fixed smooth bounded obstacle with connected exterior and each fixed real kappa>0, its outgoing exterior Dirichlet problem is uniquely solvable, smooth boundary data give smooth traces, and the full differentiated radiation and Rellich implications hold. Interior resonances are allowed; no inverse uniform over obstacles is asserted. Complete C143 packet002 supplies the initial two-variable quartic zero germ, both full phases, and finite first incidence under its visible-start hypothesis. Strict nesting implies that hypothesis. Complete C143 packet005 supplies the actual output ball and the mixed-field identification described below. Its verdict is provenance, not a replacement for the carrying proof.

Write Phi_sigma(r)=exp(sigma i kappa r)/(4pi r), sigma=+1,-1; (Delta+kappa^2)Phi_sigma=-delta. Put p_+=p, p_-=p^-, q_D^+=q_D, q_D^-=bar(q_D). On the original physical exterior the COMPLETE scattered formula is

    s_sigma=-D_sigma p_sigma-S_sigma q_D^sigma
                                      +S_sigma partial_nu p_sigma.       (1)

The whole-plane identity gives D_sigma p_sigma-S_sigma partial_nu p_sigma=0 there. Hence the actual total germ is

    u_sigma=p_sigma-S_sigma q_D^sigma.                              (2)

Only this paid exterior reduction is continued. An interior pointwise source evaluation is never substituted. Both terms in(1) remain available and their norms are estimated below.

The005 first-disk geometry gives: the open planar disk C={x_3=0, |x-R|<b} is disjoint from closure(D); its points are in the actual connected D-fluid; every source of height zero satisfies

    |x-R|^2-b^2>=0.                                                  (3)

At a point (X,iT) of the strict cone

    H={0<T<b, |X-R|<b-T},                                           (4)

the entire source disk is inside C. For each real source of nonzero height, Im q=-2T x_3 is nonzero; a zero-height source has q>0. Thus every original q avoids zero and the negative real axis. Formula(2) has compatible principal roots throughout H and full complex neighborhoods of its points. Its label is actual: decrease T to zero at fixed X, then use the real path in C to R. These paths lie in the paid actual fluid/source-gap domain. C143 packet005 Part IV proves this same fact for the whole cone.

The005 output U_*^sigma is holomorphic on the fixed full ball B_* and agrees with(2) on a nonempty open exterior portion of H intersect B_*. This is the open mixed-problem identification from its Part XI, including both initial traces; it is not an equality of only scalar curve values.

## 2. Initial root and full-field match

The Wick-real set H is convex: |X-R|+T<b and 0<T<b. Its intersection with the Euclidean ball B_* on that real slice is convex and connected. Both U_* and the original source formula are real analytic there and have full holomorphic neighborhoods. Starting in the open matching portion supplied by005, join to any other point of this intersection by a segment. Every compact subsegment has a source-gap neighborhood; its roots are the unique continuations of the principal roots just specified. The real-analytic identity theorem along this connected set, followed by the iterated holomorphic identity theorem on full neighborhoods, proves agreement everywhere on this intersection. This is a connected open-overlap path with a paid root lift.

Let n=(R-a)/b and t as in the statement. In the null coordinates

    v=a+(zeta/2)(n+i e3)+(eta/2)(n-i e3)+w t,                       (5)

one has (v-a)^2=zeta eta+w^2 and

    L=Delta+kappa^2=4 partial_zeta partial_eta+partial_w^2+kappa^2.  (6)

For real zeta=2bh with h<1 near1, eta=epsilon>0 small, w=0, its Wick coordinates are

    X=a+(bh+epsilon/2)n, T=bh-epsilon/2.

Provided epsilon<2bh and bh+epsilon/2<b,

    |X-R|=b-bh-epsilon/2 < b-T=b-bh+epsilon/2.

This point is in H. Choose a fixed h_s<1 sufficiently near1 that v_(h_s) lies well inside the ORIGINAL B_*; then choose epsilon small enough that these positive-eta points and a full neighborhood stay inside B_*. The preceding connected-overlap argument identifies their roots AND full fields with U_*^sigma. No redefinition of B_* or source sheet is used.

For an arbitrary desired compact J inside(0,1), choose h_s above its upper endpoint and still in B_*. If some endpoint is already closer to1, increase h_s. Choose a compact interval I of real zeta containing [2b inf J,2bh_s] and a small enlargement, still strictly inside(0,2b). All constants below are fixed on this enlarged interval BEFORE any iteration radii are chosen.

## 3. Exact source geometry and a full complex side radius

Write an ORIGINAL real source as x=a+xi n+tau t+u e3. Direct expansion of(5) gives

    q_v(x)=xi^2+tau^2+u^2+zeta eta
          -(zeta+eta)xi-i(zeta-eta)u-2w tau+w^2.                   (7)

At eta=epsilon,w=0 and real zeta=2bh, a zero-height source obeys xi^2+tau^2-2b xi>=0 by(3). Consequently

    q_v(x)>=[1-h-epsilon/(2b)](xi^2+tau^2)+2bh epsilon.            (8)

For nonzero-height sources Im q=-(zeta-epsilon)u. This independently confirms the original nonincident physical side and its principal roots.

The explicit hypothesis nu_D(a).n>0 permits a smooth real graph xi=f(tau,u) for Gamma_D near a, with fluid on xi>f. The first disk lies on that side. At u=0 this implies

    f(0,0)=0, f_tau(0,0)=0,
    f(tau,0)<=b-sqrt(b^2-tau^2)<=tau^2/(2b)+C tau^4.              (9)

Set m=f_u(0,0). Smooth Taylor expansion gives

    f(tau,u)=f(tau,0)+m u+r(tau,u),
    |r(tau,u)|<=C|u|(|tau|+|u|),
    |xi|<=C(tau^2+|u|).                                         (10)

No analyticity of the graph is used. Put Q_R=Re q and Q_I=Im q at the real center eta=epsilon,w=0. Since Q_I=-(zeta-epsilon)u, |u|<=C|q| uniformly for zeta in I and sufficiently small epsilon. Moreover

    Q_R-m Q_I=xi^2+tau^2+u^2+zeta epsilon
                    -(zeta+epsilon)f(tau,0)-2m epsilon u
                    -(zeta+epsilon)r(tau,u).                    (11)

The positive distance of I from 0 and2b, (9), and a fixed sufficiently small graph patch imply

    Q_R-m Q_I >= c(epsilon+tau^2)
                          -C|u|(|tau|+|u|+epsilon).

Using |u|<=C|q| in this inequality yields

    |q|>=c_0(epsilon+tau^2+|u|).                                 (12)

The constants are finite and can depend on the actual graph and the chosen I. This is the off-slice estimate; it has not been inferred merely from the zero-height inequality.

At the real center, partial_zeta q=epsilon-xi-i u, whose magnitude is bounded by C(epsilon+tau^2+|u|). Hence a sufficiently small complex zeta displacement of FIXED size d_zeta preserves(12). A displacement |eta-epsilon|<c_eta epsilon changes q by a bounded coefficient times c_eta epsilon, including its cross term with the zeta displacement. A displacement |w|<c_w sqrt(epsilon) contributes w^2-2w tau; use 2sqrt(epsilon)|tau|<=epsilon+tau^2. Choose the three constants small in this order. One retains

    |q|>=c_1(epsilon+tau^2+|u|)                                  (13)

on the full complex product domains in the statement.

The complementary original sources have a fixed gap. At eta=w=0, direct expansion gives the exact identity

    q_(v_h)(x)=h q_(Y_*)(x)+(1-h)|a-x|^2.                        (14)

An incidence forces u=0 by the imaginary part. Both terms on the right are then nonnegative by(3), so x=a. A closed complement of the graph patch and the compact real interval I therefore have no incidence already at epsilon=0. Their positive minimum is used ONLY to control these already specified kernels. Decreasing d_zeta,c_eta,c_w,epsilon0 preserves that gap. It does not assert analytic arrival at an unknown target.

For each source, the target product disc is simply connected and q is nonzero. It has the unique square-root lift fixed by its value at the real positive-eta center. These lifts vary smoothly in the real source parameter and agree with the original principal-root formula on real-center overlaps. They pay the full holomorphic side field, separately from the later field continuation label.

## 4. Actual norms, including both complete Green terms

All targets and original sources in this construction stay in a fixed bounded set. For both sigma, complete kernel differentiation gives

    |Phi_sigma|<=C|q|^(-1/2),
    |grad_x Phi_sigma|<=C(|q|^(-3/2)+|q|^(-1)),                  (15)

where C includes exp(kappa R) and the bounded target-source vector. The real graph Jacobian and all actual p_sigma,q_D^sigma,partial_nu p_sigma densities on the compact wall are bounded. For fixed graph size d,

    integral_(-d)^d integral_(-d)^d
              (epsilon+tau^2+|u|)^(-1/2) du dtau <=C_d,

    integral_(-d)^d integral_(-d)^d
              (epsilon+tau^2+|u|)^(-3/2) du dtau
              <=8 asinh(d/sqrt(epsilon))<=C_d(1+|log epsilon|).  (16)

The first follows by comparison with |u|^(-1/2). The second follows by first integrating u, then (epsilon+tau^2)^(-1/2) in tau. The |q|^(-1) term has the same upper bound after increasing C. The complementary wall contributes a fixed finite bound.

Thus the complete expression(1) is O(1+|log epsilon|), retaining both layers, the original plane and every angular mode. The separately matched total expression(2), by the first integral in(16), satisfies

    ||A_sigma||<=C_A                                             (17)

on the full side product domains, uniformly in epsilon. The constant is an actual fixed-source norm; it is not a freely chosen density or an estimate uniform over all competitors. Direct first differentiation gives a logarithmic bound on the incoming side field gradient. For moved source data later in the construction both traces will instead be paid by explicit Cauchy margins. A bounded field value does not delete the derivative layer.

## 5. Constructive Goursat estimate and correct uniqueness

At a step starting at zeta=zeta_j, take A(zeta,w) from(2) on eta=epsilon, and B(eta,w) from the previously paid full germ on zeta=zeta_j. Their corner match will be verified in section6. Set

    D(zeta,eta,w)=A(zeta,w)+B(eta,w)-A(zeta_j,w).

For T=partial_w^2+kappa^2, equation(6) with these two characteristic traces is exactly

    U=D-(1/4) integral_(zeta_j)^zeta integral_epsilon^eta T U(s,t,w) dt ds.
                                                                    (18)

If D is bounded by M on the input product with |w|<rho, then for |w|<r<rho and d_w=rho-r the nth Volterra term has bound

    M (L_zeta L_eta/4)^n/(n!)^2
        sum_(j=0)^n binom(n,j) kappa^(2n-2j) (2j)!/d_w^(2j)
    <= M [L_zeta L_eta(1+kappa^2 d_w^2)/d_w^2]^n.                 (19)

The two n! factors are the two ordered integrations. Cauchy's derivative estimate supplies (2j)!; (2j)!<= (2n)!<=4^n(n!)^2 gives the final bound. Thus the Neumann series converges normally when Q=L_zeta L_eta(1+kappa^2 d_w^2)/d_w^2<1, solves(18), and has norm at most M/(1-Q). All PDE derivatives converge on smaller polydiscs by Cauchy's formula.

Uniqueness for comparison requires no claim that an arbitrary compared solution has the input w radius rho. Near the corner expand a zero-data holomorphic difference as sum c_mn(w)(zeta-zeta_j)^m(eta-epsilon)^n. The two zero traces give c_m0=c_0n=0; the PDE gives

    4(m+1)(n+1)c_(m+1,n+1)=-(partial_w^2+kappa^2)c_mn.

Induction gives every coefficient zero. The difference vanishes on a full neighborhood of the corner and then on each connected common domain by analytic identity. This formal Taylor argument is a uniqueness argument between already holomorphic solutions, not an assertion of convergence of a formal existence series.

Choose rho=c_w sqrt(epsilon), r=rho/2, L_eta=2epsilon. Fix Delta>0, no larger than the actual zeta strip margin, such that

    8 Delta(1+kappa^2 c_w^2 epsilon0/4)/c_w^2<=1/2.               (20)

Then the output has |zeta-zeta_j|<Delta, |eta-epsilon|<2epsilon, |w|<rho/2 and Q<=1/2. In particular it crosses eta=0. The longitudinal step Delta is independent of epsilon because the paid transverse radius SQUARED is proportional to epsilon. Omitting the (2n)!/(n!)^2 factor would not justify this conclusion.

## 6. Finite actual matching and the positive-eta corridor

Start at zeta_0=2bh_s. Section2 pays a full germ and an OPEN match with the original formula at every sufficiently small positive eta. Choose epsilon_0' sufficiently small that the first B input, including its eta disc of radius2epsilon_0' and its w disc of radius c_w sqrt(epsilon_0'), lies inside that paid germ. This choice uses its already supplied positive radius and bound.

At a step, assume the B germ agrees with the original formula near the corner. On a thin positive-eta collar both that formula and the constructed solution have the same two characteristic data. The Taylor uniqueness in section5 identifies them near the corner; analytic identity continues the match along the connected positive-side collar over the longitudinal step.

Move the next real zeta center downward by at most Delta/2. The preceding output has an eta neighborhood of radius epsilon_j about zero and w radius c_w sqrt(epsilon_j)/2. Choose

    epsilon_(j+1)=epsilon_j/64.                                  (21)

The new closed input eta disc lies in |eta|<=3epsilon_(j+1)<epsilon_j; its w radius is the previous input radius divided by8. Therefore its B data and their bounds are supplied by the previous output with strict margins.

The corner's FIELD LABEL must also be checked because epsilon changes. At the new real zeta center, the real eta segment [epsilon_(j+1),epsilon_j] lies in the preceding output domain. At each positive eta on it, the original source formula has a full neighborhood by(13), using that eta as its local positive parameter. The segment has strictly positive endpoints. These neighborhoods and the previous output contain a connected open corridor around it (with sufficiently small positive w and zeta width). The original roots are the physical lifts all along this corridor. The open match near eta=epsilon_j therefore propagates to eta=epsilon_(j+1) by analytic identity. This pays the new full corner match and closes the induction. No limit eta down to0 or compactness-based arrival is taken in this corridor.

At most

    N=1+ceiling(2 length(I)/Delta)                               (22)

steps cover the desired interval. Each epsilon_j is a finite positive product. From(17)-(20), with M_j the preceding supplied full-germ bound, a valid recursion is

    M_(j+1)<=2(M_j+2C_A),
    M_N<=2^N M_0+4C_A(2^N-1).                                  (23)

The initial M_0 is the actual005 bound on a smaller closed input neighborhood. It is not an unknown future norm. On any further smaller output polydisc, the first source derivatives are bounded by C M_j divided by the minimum of its explicitly retained coordinate margins. This pays both Green traces. The margins can deteriorate as h approaches0; the proof claims only a fixed compact interval.

Repeat this entire construction for sigma=-1 using the already supplied full-sharp label, its original p^- and bar(q_D). No conjugation of a value at a fixed nonreal target is used. Between successive charts the common starting B germ and open physical corridor identify the source-field label. Unrelated contact labels are not automatically glued.

## 7. Exact domain comparison and limitations

At every positive ray point, q_(v_h)(a)=0. Also Re v_h=a+hb n and |Im v_h|=hb=|Re v_h-a|. Since a is in closure(D), dist(Re v_h,closure(D))<=hb. Hence the original sufficient physical tube excludes the ray. This is a real comparison with the fixed-original-source domain; the theorem constructs a full germ there through the005 label, rather than declaring an incident kernel integral holomorphic.

For the UNCHANGED005 ball of radius r_*,

    ||v_h-Y_*||=sqrt(2)b(1-h).                                  (24)

This decides whether a specified output point is outside that actual ball. If(24)>r_*, the new chain covers a point outside it. There is no assertion that every possible005 ball misses some ray point, and no enlargement argument by artificially shrinking the ball.

There is also a comparison with the005 construction's one-sided real mixed domain. In the strict nesting setting,005's whole forward arc is outside K; hence every actual contact a is strictly backward and d=grad P(Y_*).(a-Y_*)<0. In the adapted Wick real polynomial,

    P(v_h)=(1-h)d+O((1-h)^2)<0

for h<1 sufficiently close to1. These ray points are on the material side, whereas the real mixed solution was constructed on the exterior side P>=0. They can of course lie in its already proved local holomorphic extension, including B_* or another paid collar. Thus this sign comparison is not a declaration of enlargement beyond every part of005. A claimed strict enlargement of a specified full input region requires its actual membership test. The substantive coverage theorem is the finite same-label continuation over any fixed positive-h compact interval, independently of how much of that interval an input ball happened already to contain.

The graph proof fails when nu_D(a).n=0; a slice quadratic bound alone does not give the off-slice estimate(12). That case is uncovered, not refuted. No h=0 endpoint is obtained. The new sources have no asserted zero value away from the complex quartic. No correctly charged forward source chain or finite endpoint estimate has been supplied by this theorem. Such a chain must still retain the original source pieces, two Green terms, compensating caps, sheet cuts, label overlap differences and all periods.

## 8. Reproducibility and conclusion

The calculation consists of expansions(6)-(8),(11),(14), the first-disk graph bound(9), the absolute integrations(16), the normally convergent series(18)-(20), and the explicit finite radius and norm recursions(21)-(23). All comparisons use the actual q_D and the actual005 mixed germ. There is no scattering numerical search, source-density replacement, new physical loading, abstract period hypothesis, or external characteristic-solvability theorem. Complete used predecessor texts and their fixed-source bindings are included in this packet. Coordinator notes are diagnostic inputs only.

These steps prove the exact scoped conclusion of T_RN_transverse as an author candidate. The first open arrow for the larger task is a complete actual relative Green transition from these charts to a genuinely new forward target region. T_QN remains unresolved. Independent review and any publication are outer-coordinator actions.
