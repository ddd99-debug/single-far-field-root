# Actual highest-channel recurrence: separation, direct computation, and remaining obstruction

Author role: highest_channel_second, configured gpt-6-astra / ultra.
RH_MODE=RETHLAS_ONLY. History visibility: the complete second-pass problem, its supplied highest-channel and Cauchy references, and the explicitly permitted first-pass `analytic_gauge.md` and its cited canonical seed proof. All old material is read-only. This is a scoped research packet, with no claim of a full fixed-plane proof and no worker verifier request.

## Inputs and exact dependency boundary

Frequency is one in this auxiliary calculation. Let a<b be the first two positive zeros of j_1, kappa_R=j_1'(R), E_l=(2l+1)!!, D_l=(2l-1)!!, h_l=j_l+i y_l, u=theta_z, s=sqrt(1-u^2), z=exp(i phi), and Psi=s z. The input canonical fields and graphs are exactly those in the supplied `HIGHEST_AZIMUTHAL_CHANNEL.md`, equations (3.2), (3.3), and (3.6); the actual analytic annular realization and outgoing Cauchy bound are the stated dependencies for the analytic conclusions below. No finite calculation supplies those dependencies.

The inspected first-pass seed definitions are in `results/relay001/continuation_010/analytic_gauge.md`, equations (D1)--(D6). Its referenced `data/relay001/continuation_010.refs/optional_complete_proofs/CANONICAL_ALL_FINITE_ORDERS_FULL_PROOF.md`, first-order proof Sections 3--8, defines the infinite operator H and the exact seed S=H^{-1}q, Y_l=S_l-S_{l+2}. Its existing infinite-tail proof is used only as the definition and established dependency for the exact seed. The unchanged finite certificate was not rerun.

The outgoing estimate used below is the complete supplied Cauchy proof, equation (6.2): on every smaller parameter circle of radius rho in the analytic disk, for some finite C,M,p,

    |d_(n,l,m)| <= C rho^(-n) (l+1)^p M^l/E_l.                 (I)

Here d=-i beta is outgoing, alpha is the standing j coefficient, and zeta=alpha-d is the incident coefficient. The symbol zeta avoids confusing this coefficient with the azimuth variable z. This estimate is a property of the actual annular Cauchy data, not an assumption of no cancellation.

## Independent recurrence audit

The support proof survives direct checking. Assign a field U_j maximum azimuth j+1 and a graph rho_k maximum azimuth k for k<=3 and at most two for k>=4. In a Taylor product with j+sum k_i=n the maximum is n+1. The difference between this upper bound and the actual azimuth is a sum of nonnegative integers. Therefore a term containing any graph k>=4 has difference at least k-2>0 and cannot enter m=n+1. Radial differentiation and spherical separation preserve azimuth. This also handles indirect contributions through lower fields by induction.

Thus [U_n]_(m=n+1)=z^(n+1)H_n(r,u) is governed by

    H_0=j_1(r)s,
    B_R(w,u)=b_(R,1)w+b_(R,2)w^2+b_(R,3)w^3,
    H_n(R,u)=-sum_(j<n) sum_(p=1)^(n-j)
                 (partial_r^p H_j(R,u)/p!) [w^(n-j)]B_R^p.  (R)

No degree-l tail is dropped in (R). The coefficients are the *whole* latitude profiles. Writing e_R for the m=2 profile of the earlier quadratic correction, direct extraction gives

    b_(R,2)=e_R+b_(R,1)^2/R,
    b_(R,3)=2b_(R,1)b_(R,2)/R-((8/R^2-1)/6)b_(R,1)^3.

The extra first-degree term in g_R has no highest quadratic mode; eta_R is quadratic and has no m=3 mode. At the outer sphere e_b=0, so the cubic coefficient is (b^2+4)b_(b,1)^3/(6b^2). In particular it is not zero.

For the fourth boundary load, powers B, B^2, B^3, B^4 give respectively

    b1 H3' + b2 H2' + b3 H1',
    (b1^2/2)H2'' + b1 b2 H1'' + (b1 b3+b2^2/2)H0'',
    (b1^3/6)H1''' + (b1^2 b2/2)H0''',
    (b1^4/24)H0''''.

Their negative sum is H4(R), agreeing with every term and multiplicity in the supplied formula.

The whole-series azimuthal limit was also checked. If the material Taylor coefficient W_n has support [1-n,1+n] and a C^k bound M_k rho^{-n}, write its azimuth as m=n+1-d, 0<=d<=2n. After z=w/epsilon and division by z the term is w^n(epsilon/w)^d. On compact annuli 0<w_min<=|w|<=w_max<rho, summing d>=1 is bounded by a geometric factor O(|epsilon|/w_min), and the n sum converges normally. Derivatives cost only polynomial factors and a smaller compact subdisk. The PDE in the supplied reference then follows on the identity band. This argument gives no general evaluation of a merely smooth material field at a complex radius; that caveat is necessary.

The companion translated outgoing dipole is a valid countertest: its incident field is identically zero, its total diagonal has the finite branch singularity shown there, and its normalized standing coefficients have zero nth-root limit. Nothing in this audit removes that countertest.

# Lemma 1: an exact stable radial separation of the actual recurrence

## statement

For a degree l>=n+1, let F_a,F_b be the *full* projected loads in (R), and suppose j_l(b)y_l(a) is nonzero. Put

    J_l=j_l(a)/j_l(b),   Y_l^rad=y_l(b)/y_l(a),
    Q_l=J_l Y_l^rad.

If Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a) is nonzero, then

    alpha_(n,l,n+1) j_l(b)=(F_b-Y_l^rad F_a)/(1-Q_l),
    beta_(n,l,n+1) y_l(a)=(F_a-J_l F_b)/(1-Q_l).              (S)

For all sufficiently large l these hypotheses hold, and at the fixed a,b,

    Y_l^rad=(a/b)^(l+1)(1+O(1/l)),
    Q_l=(a/b)^(2l+1)(1+O(1/l)),
    alpha_(n,l,n+1)/E_l
       = b^(-l)(1+O(1/l)) [F_b-Y_l^rad F_a].                (A)

The constants in the last factors depend only on a,b, not n or F. Formula (A) retains the cancellation inside the square brackets.

## proof

Writing A=alpha j_l(b) and B=beta y_l(a), the exact two trace equations are F_a=J_l A+B and F_b=A+Y_l^rad B. Solving these two scalar equations proves (S), including its signs.

For completeness the fixed-radius asymptotics needed in (A) can be obtained without an external asymptotic theorem. The convergent Bessel series gives

    E_l j_l(R)/R^l
       =sum_(q>=0) (-R^2/4)^q/[q!(l+3/2)_q]=1+O_R(1/l).

Indeed the absolute tail is at most exp(R^2/[4(l+3/2)])-1. The exact finite Hankel identity is

    i R^(l+1)h_l(R)/D_l
       =e^(iR) sum_(q=0)^l (-iR)^q p_(l,q)/q!,
    p_(l,q)=product_(v=0)^(q-1) 2(l-v)/(2l-v).

For q<=l, 0<=1-p_(l,q)<=q(q-1)/(2(l+1)), by 1-product(1-t_v)<=sum t_v. The difference between the finite sum and e^(-iR) is bounded by R^2 e^R/[2(l+1)] plus the exponential-series tail. Hence h_l(R)=-iD_l R^(-l-1)(1+O_R(1/l)); taking imaginary parts gives y_l(R)=-D_l R^(-l-1)(1+O_R(1/l)). The j values are positive and y values negative for large l. Substituting their ratios proves all displayed asymptotics and gives 1-Q_l bounded away from zero. Dividing the first equation of (S) by E_l j_l(b) proves (A). No estimate of either F was made. ∎

## scope and first unsupported inference

One cannot remove the term Y_l^rad F_a on the ground that Y_l^rad is small. The actual correlated F_a may be much larger than F_b; at first order their correlation produces an outgoing field. A lower bound based on F_b alone requires a proved bound on that ratio. This is a second cancellation, distinct from subtracting d from alpha.

# Lemma 2: outgoing cancellation is supergeometrically small in the normalized highest sector

## statement

Assume the actual analytic-family estimate (I). For every T>0 define

    O_n(T)=sup_(l>=n+1) T^l |d_(n,l,n+1)|/E_l.

Then O_n(T) is finite and

    limsup_(n->infinity) O_n(T)^(1/n)=0,
    O_n(T)^(1/n)=O_T(rho^(-1)n^(-2)).                       (O)

In particular, for any sequence l_n>=n+1, the two scalar sequences

    alpha_(n,l_n,n+1)/E_(l_n),
    zeta_(n,l_n,n+1)/E_(l_n)

have the same nth-root limsup, including the values zero and infinity.

## proof

From (I), O_n(T)<=C rho^{-n} sup_(l>=n+1) a_l, where

    a_l=(l+1)^p(TM)^l/E_l^2.

Increasing p to a nonnegative number is harmless. The consecutive ratio is

    a_(l+1)/a_l = TM ((l+2)/(l+1))^p/(2l+3)^2.

It is at most 1/2 for all l above a fixed threshold. For all sufficiently large n the supremum is therefore a_(n+1). Since E_(n+1)>=(n+2)!, this gives the bound in (O). One can avoid citing Stirling: the elementary integral comparison sum_(j=1)^N log j>=N log N-N+1 shows (N!)^(1/N)>=N/e. Taking nth roots of the displayed upper bound gives O(n^{-2}) with all polynomial factors tending to one.

The difference of the two scalar sequences is d/E, whose nth-root limsup is zero by T=1. For any q>0, eventually |d/E|<=q^n. Applying |alpha/E|<=|zeta/E|+|d/E| and its reversed version proves equality of root limsups by the scalar power-series root criterion, or directly by the maximum of these exponential upper bounds. This remains valid when either root limsup is infinite. ∎

## significance and limitation

For a normalized highest-mode lower bound, outgoing subtraction is now fully controlled: an exponential alpha lower bound cannot be destroyed by d. This does *not* turn a singularity of the total Hankel diagonal into a regular singularity. That diagonal contains factorially large h_l(r); Lemma 2 concerns d/E instead.

To make the common-radius implication explicit, assume the actual all-finite-jets gate and let gamma=limsup |alpha_(n,l_n,n+1)/E_(l_n)|^(1/n)>0 for some l_n>=n+1. For every T>1 the actual seminorm obeys

    C_n(T)>=T^(l_n)|alpha_(n,l_n,n+1)/E_(l_n)|.

Consequently limsup C_n(T)^(1/n)>=T gamma, and R(T)<=1/(T gamma). Letting T tend to infinity proves inf_T R(T)=0, even if every particular R(T) is positive. The argument is valid along the subsequence realizing gamma and does not require a bound at every order. The supplied dichotomy then rules out a positive-measure set of entire-incidence parameters. This is conditional on the new lower bound; finite positive values of the displayed roots are insufficient.

## Actual-seed finite computation

The new source `highest_probe.py` implements (R) directly. It solves finite parity blocks of the actual H system and uses the full prescribed cubic highest profiles; it does not insert arbitrary boundary forcing or a toy replacement seed. Let

    K_R(u)=sum_(l>=2) Y_l h_l(R)/h_l(a) P_l''(u),
    W0'_R(u)=i u exp(i R u)+sum_(l>=0) X_l h_l'(R)/h_l(a) P_l(u).

The actual quadratic correction is extracted without constructing all second-order fields:

    delta_minus=(3/4) int_(-1)^1 (1-u^2)
       [-conj(K_b) W0'_b/kappa_b
              +tau conj(K_a) W0'_a/kappa_a] du,
    e_a(u)=ec(1-u^2),   ec=5 conj(delta_minus)/(4 tau kappa_a),
    e_b=0,  b_(R,1)=-s K_R/kappa_R.                         (Q)

To verify (Q), the m=-1 part of f_R is -s conj(K_R)/kappa_R, and only its product with the m=0 part of Wp' can contribute to the m=-1 component of f_R Wp'. Projecting on bar(Psi) multiplies by Psi and divides by int|Psi|^2=8pi/3; the azimuth integral is 2pi, giving 3/4. The canonical formula for the quadratic control then gives ec. This derivation keeps the entire radial derivative of the plane and its outgoing m=0 correction.

For each n, normalized associated-Legendre integration computes the two F vectors. Equation (S) gives the two stable radial cardinal coefficients. All further radial Taylor derivatives are obtained from the exact ODE recurrence: if v(R+x)=sum_p v_p x^p, then

    R^2(p+2)(p+1)v_(p+2)
       =-2R(p+1)^2 v_(p+1)
        -[p(p+1)+R^2-l(l+1)]v_p-2R v_(p-1)-v_(p-2),

with negative subscripts zero. Thus the finite calculation does evaluate the complete polynomial Taylor load at each retained degree, including every B^p term.

`highest_probe_mp.py` is the same algorithm with Acb complex literals, 384-bit arithmetic and high-precision Gaussian nodes and normalized Legendre recurrence. Its midpoint resets are explicit: it is high-precision numerical exploration, not an interval certificate. The root approximations, finite H block, Gaussian quadrature, and spectral cutoff do not have propagated infinite remainder bounds. No output is designated CERTIFIED_NUMERIC.

The first binary64 calculation develops projection contamination. The first high-precision wrapper attempts also failed due to literal-type mismatch and interval wrapping in Newton/Legendre recurrences; their raw logs remain. The 192-bit v4 run eventually has wide balls and is unusable at late orders. The corrected 384-bit v5 computations enlarge the degree, quadrature and seed cutoffs, and the comparison must be reported before using their finite observations. In particular, L=160 and L=256 agree through order 15 to the displayed double precision, but differ by about 1.13 percent at order 18; the smaller calculation is not reliable there.

The computed ec is approximately -6535.830277642+27558.816346309i. At order one the incident highest coefficient cancels to numerical precision, providing a sensitive sign and normalization check. At orders two and four the normalized standing coefficients at l=m=n+1 are approximately 132.5228750-5.5511320i and -27069.3296113-16260.9219505i. These finite values do not yield a growth theorem.

The final retained comparison and numerical table are in `highest_probe_comparison.json`; its status is explicitly finite and uncertified. L=256, Q=640, seedL=80 and L=384, Q=896, seedL=96 give the same rounded minimum-degree coefficients through order 24. Selected root magnitudes are:

| n | abs(alpha_(n,n+1,n+1)/E_(n+1))^(1/n) | abs(d/alpha) |
|---:|---:|---:|
| 2 | 11.51690441 | 0.766 |
| 12 | 15.08218584 | 5.40e-5 |
| 18 | 17.16936247 | 3.40e-12 |
| 22 | 18.46839621 | 4.94e-18 |
| 24 | 19.06852872 | 3.38e-21 |

The n=24 ratio of the single last retained boundary coefficient to the largest retained boundary coefficient is approximately 4.10e-11 at L=384; this ratio is a diagnostic, not a bound for the whole tail. The finite observations favor growth over the sampled orders, but establish neither an asymptotic nor a positive limiting lower bound. The meaningful numerical conclusion is stable finite-order regular growth after full outgoing subtraction. No further cutoff escalation is used as a substitute for a mathematical all-order argument. Raw per-order complex values and outgoing contributions are in the named logs and JSON files.

## Failed inference and exact next step

The nonzero finite roots cannot prove a nonzero limsup. Given any finite list c_0,...,c_N, a polynomial and that polynomial plus w^(N+1)/(1-w/R) have the same list but infinite versus finite convergence radius. These are only countertests of inference from finite data, not alternative solutions of the actual canonical recurrence, which fixes every later coefficient.

The first open arrow in this packet is precisely:

**The actual correlated recurrence (R), with its fixed seed (Q), implies a nonzero nth-root limsup for alpha_(n,l_n,n+1)/E_(l_n) for some l_n>=n+1, or supplies a common entire majorant.**

An executable continuation should either prove an invariant for the radial difference F_b-Y_l^rad F_a, or certify an actual regular singularity with control of its full continuation domain. More finite orders alone cannot close this arrow. No positive common entire-incidence radius, zero radius, plane-wave endpoint, two physical equal-data obstacles, or unrestricted uniqueness theorem has been established here.

## Reproduction and source boundary

Run only the authorized installed interpreter, with new output filenames to preserve existing runs:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/relay001/continuation_010_second_pass/highest_probe_mp.py' --N 24 --L 384 --Q 896 --seedL 96 --output 'logs/relay001/continuation_010_second_pass/highest_probe_fresh.json'
```

Native theorem search was run twice on the recurrence-growth and outgoing-separation claims. Results did not provide an applicable lower-bound theorem. Web primary background identified boundary-perturbation and Rayleigh-singularity literature, but no external paper result was adopted as a premise. In particular no unread paper theorem, search summary, numerical remainder estimate, or verifier verdict is inserted into these proofs. No package was installed; no outside-workspace file was inspected; no old certificate was rerun; no Git, control, Goal, B-side or verifier mutation was performed.

# Theorem: exact outgoing separation leaves one actual highest-channel obstruction

## statement

For the exact canonical highest-channel recurrence and the actual analytic annular family satisfying (I), every fixed weighted normalized outgoing highest-sector jet has zero nth-root limsup as in (O). Consequently any nonzero nth-root lower bound for the actual standing coefficient alpha_(n,l_n,n+1)/E_(l_n), l_n>=n+1, survives in the physical incident coefficient zeta=alpha-d. The standing coefficient is exactly the radial correlated difference (S); its large-degree behavior is (A), with the difference retained in full.

## proof

Lemma 1 proves the exact radial formulas and their fixed-radius asymptotics. Lemma 2 proves outgoing supergeometric suppression and equality of the scalar normalized root limsups. The independent support audit identifies these formulas with the actual canonical highest channel, including every fixed cubic seed term and every angular degree. These conclusions do not assert that the needed standing-coefficient lower bound is true. ∎

Terminal lane verdict: CHECKPOINT.
