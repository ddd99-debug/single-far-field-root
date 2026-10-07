# Bounded-spatial-source strengthening of the angular countertest

Status: REVIEWER_AUTHORED_PENDING_INDEPENDENT_CHECK. No candidate review verdict. This is an AUXILIARY ANGULAR/SOURCE MODEL, not an obstacle realization. The fixed original k>0 and prescribed d are retained throughout.

This strengthens Sections 2–3 of HOSTILE_ANALYSIS.md: even a compact-spatial-source factorization and its associated angular exponential-type bounds do not, by themselves, make the single-column-to-full-operator implication valid.

## Statement

For each prescribed k>0 and d in S² there are distinct compact normal injective reciprocal angular responses Q1,Q2 for which I+Qj is unitary and Q1 delta_d=Q2 delta_d=-2*1. Their kernels admit exact finite-measure Fourier representations, up to fixed endpoint polynomials, using sources supported in the product of the CLOSED balls of radius 1/k. In particular they extend to entire kernels and obey an explicit exponential-type estimate in both complex angular variables. The construction still does not supply two actual sound-soft obstacles.

## 1. A Gram kernel with exact bounded spatial support

Use mu=dS/(4pi), f(omega)=1-(omega dot d)², and normalized Lebesgue probability measure nu on the CLOSED ball B={x: |x|<=1/k}. Define

    (Hv)(x)=integral_(S²) exp(ik x dot omega) v(omega) dmu,
    K=M_f H* H M_f.

Its exact kernel is

    k(theta,omega)=f(theta) h(theta-omega) f(omega),
    h(z)=integral_B exp(-ik x dot z) dnu(x).

The kernel h is entire in the ambient complex vector z, real and even on real z. For real r=|z|,

    h(z)=3[sin r-r cos r]/r³,

with value one at r=0, or equivalently the everywhere-convergent power series

    h(z)=sum_(n>=0) 3(-1)^n (z dot z)^n / [(2n+3)(2n+1)!].

The integral definition already proves all facts used below and avoids ambiguity about a complex square root.

For real z, cos s>=1-s²/2 and the unit-ball second moment E(y_i y_j)=delta_ij/5 give h(z)>=1-|z|²/10. Thus h(theta-omega)>=3/5 on the real product sphere. Also |h(theta-omega)|<=1. The exact rational second-moment and resulting constants are checked by support_exact.py.

The operator K is positive because <v,Kv>=||H(fv)||²_L²(B,nu). It is strictly positive: if H(fv)=0 a.e. on B, continuity makes it zero throughout B. Its entire power series in x can be differentiated at zero; every derivative is a nonzero constant times a polynomial moment of fv. All these moments therefore vanish. Polynomial density on S², explained in HOSTILE_ANALYSIS.md Section 2, gives fv=0, then v=0 since f vanishes only at two measure-zero points. Thus K is injective on L².

The kernel is smooth and bounded; polynomial approximations to the exponential in the integral are finite-rank angular kernels converging uniformly. This proves compactness. The estimate |k|<=1 gives ||K||<=1. Real symmetry and simultaneous antipodal invariance prove reciprocity. The factor f(omega) gives K delta_d=0 exactly.

## 2. Exact unitarization preserving a common nonzero column

Set q=K1, c=<1,K1>, and A=K-q<q,.>/c. The same positive-inner-product proof as in HOSTILE_ANALYSIS.md gives

    A>=0, ker_(L²) A=span{1}, A1=0,
    ||A||<=1, A delta_d=0.

No new assumption is required for this step. Since f>=0, integral f dmu=2/3, and h>=3/5 on S²xS², the exact lower bound is

    c>= (3/5)(2/3)² = 4/15.

Let P be the orthogonal projection to constants, tau1=1/2, tau2=1/4, and

    Qj=-2P+[exp(i tau_j A)-I],  Sj=I+Qj.

The complete series-factorization argument in HOSTILE_ANALYSIS.md Section 3 applies with ||A||<=1. In detail: the exponential is unitary on constants-perpendicular and Sj=-I on constants; exp(i tau A)-I=i tau A B_tau with ||B_tau-I||<=1/2, hence ker(exp(i tau A)-I)=span{1}; this proves injectivity of Qj and ker(Q1-Q2)=span{1}. The two Qj are distinct, compact, normal, and reciprocal, and their smooth-kernel extensions give Qj delta_d=-2*1. This paragraph identifies the exact earlier proof used; no old author result or verifier verdict is a premise.

## 3. Compact support and exponential type survive the exponential series

Write F(x)=Hf(x). Since f and nu are even, F is real and even, and |F(x)|<=2/3. Let b1 be the finite signed measure on BxB defined by

    db1(x,y)=dnu_Diag(x,y) - F(x)F(y) dnu(x)dnu(y)/c,

where nu_Diag is the pushforward of nu under x -> (x,x). Then the kernel of A is exactly

    a(theta,omega)=f(theta)f(omega)
        integral_(BxB) exp(-ik theta dot x) exp(ik omega dot y) db1(x,y).

For the rank-one term, this follows from q(theta)=f(theta) integral_B exp(-ik theta dot x)F(x)dnu and evenness in the other endpoint. The total variation satisfies

    ||b1||_TV <= 1+(2/3)²/c <= 8/3.

Define the intermediate factor

    W(y,x)=integral_(S²) f(xi)² exp(ik xi dot (y-x)) dmu(xi).

It has absolute value at most integral f² dmu=8/15, in particular at most one. For each n>=1, the kernel of A^n has the same endpoint factors and a Fourier representation by a finite measure bn on BxB. Explicitly, take n copies of b1 on pairs (x_j,y_j), multiply their product measure by product_(j=1 to n-1) W(y_j,x_(j+1)), and push forward to (x_1,y_n). Repeated Fubini is valid because all measures have finite total variation and |W|<=1. This is exactly angular operator composition. It also gives

    ||bn||_TV <= (8/3)^n.

Consequently

    b_tau = sum_(n>=1) (i tau)^n bn/n!

converges in total variation to a finite complex measure supported in the same BxB, with

    ||b_tau||_TV <= exp((8/3)|tau|)-1.

The kernel of Qj therefore has the exact representation

    Qj(theta,omega)=-2 + f(theta)f(omega)
        integral_(BxB) exp(-ik theta dot x) exp(ik omega dot y) db_(tau_j)(x,y).

For all complex z,w in C³ this implies the explicit bound

    |Qj(z,w)| <= 2 + |f(z)f(w)|
       [exp((8/3)tau_j)-1] exp(|Im z|+|Im w|).

The source support radius is exactly the declared 1/k bound; it is not a limit of enlarging supports. The endpoint factors are degree-two polynomials. They can, if desired, be realized by applying the differential operators 1+k^(-2)(d dot grad_x)² and 1+k^(-2)(d dot grad_y)² to these compactly supported measures. Even-order distributional integration by parts gives the factors f(z),f(w) with the displayed Fourier conventions. The constant -2 is represented by -2 delta_(0,0). Thus the full response kernels really are transforms of compactly supported distributions of fixed finite endpoint differential order, not only functions satisfying an informal growth analogy.

## 4. What this tests, and what it does not

This countertest retains prescribed k,d, exact Dirac evaluation, a nonzero matching column, joint analyticity, reciprocity, normality, compactness, L² injectivity, scattering-operator unitarity, and bounded spatial source support with explicit whole-series bounds. It refutes an implication derived solely from that list.

It does not satisfy or assert the physical boundary realization for an obstacle: there are no two complete one-sided smooth walls, no obstacle-specific normal derivative densities, and no proof that the above operators are sound-soft responses for all incidences. Those are precisely additional hypotheses a valid terminal proof must use. No actual nonradiating difference for a hypothetical physical pair has been replaced by this auxiliary operator.

The first open physical arrow remains: show how the actual complete boundary/source realization forbids the shared prescribed column. Compact support and whole angular analyticity alone do not do so.

## 5. Sources, computation, and review status

The only related imported paper context is the completely read arXiv:1210.3194 proof, which motivates Herglotz/compact-source factorization but is not invoked as an obstacle theorem. Native search was actually repeated for Herglotz injectivity; the returned off-target results are archived in native_search_3.json and not used as premises. The mathematical proof here is direct.

support_exact.py checks exact rational ball/sphere moments, lower/upper constants, and the first eight Taylor coefficients of h against the sine-cosine formula. The complete integral and measure-series proof above, rather than the finite coefficient check, carries all infinite-dimensional assertions. No floating-point calculation or fitted physical data is used. All results here remain reviewer-authored pending independent checking.
