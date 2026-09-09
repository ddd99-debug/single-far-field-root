# Second-pass research blueprint — original problem unresolved

This is an integrated research checkpoint, not a verified full proof. Definitions and auxiliary lemmas precede their resulting scoped theorems; the exact original mathematical target is reproduced last. The standalone candidates retain their own source bindings and hypotheses. Numerical diagnostics are not proof premises.

The common entire-incidence radius is undecided. The physical contact theorem is the strongest fresh original-target necessary condition. All original quantifiers remain unchanged, including disconnected obstacles/boundaries and unrestricted hidden contacts. No original alternative is claimed.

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

---

# A tested complex-collision route for the actual highest channel

RH_MODE=RETHLAS_ONLY; Device A; configured mathematical model gpt-6-astra / ultra. This is fresh second-pass work. The supplied current input, its complete references, the allowed exact old seed, and public primary literature are the dependency boundary. All statements about the annular family are auxiliary to the unchanged fixed-plane obstacle problem. No full original proof is claimed.

## Exact starting point and a second coordinate form

The audited highest series is D(r,u,w)=sum_(n>=0) H_n(r,u)w^n. On its actual identity band it satisfies

    D_rr+2D_r/r+D
      +r^(-2){partial_u[(1-u^2)D_u]-(w partial_w+1)^2 D/(1-u^2)}=0.   (1)

Its two boundary identities are the germs D(R+B_R(w,u),u,w)=0, R=a,b, with the exact cubic B_R from the current input. These identities are initially germs, not assertions about all complex r,u,w.

An independent coordinate calculation gives a useful check. Put xi=x_1+i x_2, eta=x_1-i x_2, p=xi eta, v=x_3. A holomorphic azimuth-(n+1) term has the form xi^(n+1) a_n(p,v), locally away from the axis. Since Delta=4partial_xi partial_eta+partial_v^2, its Helmholtz equation is

    4p a_(n,pp)+4(n+2)a_(n,p)+a_(n,vv)+a_n=0.

For F(q,p,v)=sum q^n a_n(p,v), q=t xi, this becomes

    4p F_pp+8F_p+4q F_pq+F_vv+F=0.                         (2)

The summation is valid on a common local convergence domain, or coefficientwise formally. This is an exact reformulation, not a global entire bound. In particular the coefficient n in the first-order p derivative is not permission to discard latitude dependence.

## A conditional large-radius collision mechanism

Set s=(1-u^2)^(1/2) on a local branch away from u=+-1, A_R=-K_R/kappa_R, and let e_a(u)=ec s^2, e_b=0 be the actual quadratic controls. The full canonical cubic profiles are

    b_(R,1)=s A_R,
    b_(R,2)=s^2(e_R^constant+A_R^2/R),
    b_(R,3)=s^3(C_R A_R^3+2A_R e_R^constant/R),
    C_R=(R^2+4)/(6R^2),

where e_a^constant=ec and e_b^constant=0. Thus the difference of the two graph radii is

    a-b+s(A_a-A_b)w+s^2 G(u)w^2+s^3 F_3(u)w^3,            (3)
    G=ec+A_a^2/a-A_b^2/b,
    F_3=C_a A_a^3+2A_a ec/a-C_b A_b^3.

**Conditional proposition.** Suppose the exact F_3 has a simple zero u_0 different from +-1 and b_(b,3)(u_0)!=0. Then the two exact cubic graphs have a complex intersection branch, for sufficiently large w,

    u(w)=u_0-G(u_0)/(s(u_0)F_3'(u_0)w)+O(w^(-2)),
    r(w)=b_(b,3)(u_0)w^3+O(w^2).                         (4)

**Proof.** Put tau=1/w and divide (3) by w^3. The resulting holomorphic equation is

    s^3 F_3+tau s^2 G+tau^2 s(A_a-A_b)+tau^3(a-b)=0.

At (u_0,0) its u derivative is s(u_0)^3 F_3'(u_0)!=0. The ordinary holomorphic implicit-function theorem gives u(tau) and its displayed derivative. Substitution into the outer cubic gives r. No Helmholtz continuation is asserted in this argument.

This mechanism was chosen because r grows cubically while w grows linearly. On a fixed compact u set, normalized Cauchy bounds for the outgoing highest series give a sufficient exterior convergence region of the form

    |r|>M_0 A,     A M_1 |w|/|r|<rho,                    (5)

with finite constants and a sufficiently enlarged angular constant A. Polynomial factors in n,l are harmless after strict inequalities. One obtains (5) by multiplying the outgoing jet bound by the fixed-r large-degree Hankel bound and the exponential-in-l spherical-harmonic bound on that compact u set, then summing l>=n+1 and n. The common factor exp(i r) in the integer Hankel formula is harmless at each finite r. The precise constants may be very poor; their values were not estimated here. Relation (4) eventually satisfies any such fixed region.

This observation addresses the *location of an endpoint* relative to outgoing analyticity. It does not establish the continuation of either boundary zero germ to that endpoint. That distinction is the central unresolved issue in this attempted route.

## The exact local obstruction at a reachable collision

For (1), the principal matrix at a point with rw(1-u^2)!=0 is

    g=diag(1,(1-u^2)/r^2,-w^2/[r^2(1-u^2)]).

For the two zero-graph normals n_R=(1,-B_(R,u),-B_(R,w)), use the complex bilinear form, without conjugation:

    S_RS=n_R^T g n_S
        =1+(1-u^2)B_(R,u)B_(S,u)/r^2
           -w^2 B_(R,w)B_(S,w)/[r^2(1-u^2)],
    chi=S_ab^2/(S_aa S_bb).                              (6)

**Local proposition.** Let a holomorphic solution of (1) be defined on a connected neighborhood of a transverse intersection of these analytic graphs, and vanish on both graph germs there. Suppose S_aa S_bb!=0 and S_aa S_bb-S_ab^2!=0. If chi is not cos^2(pi q/m) for any integers q,m with m>=1, the solution is identically zero in that neighborhood. In particular Im chi!=0 suffices.

**Proof.** If the solution is nonzero, let P_N be its first nonzero homogeneous Taylor polynomial at the intersection. The lowest-order PDE is the constant principal equation g:D^2 P_N=0, and P_N vanishes on the two tangent hyperplanes. The linear reflection

    R_i=I-2g n_i n_i^T/S_ii

preserves that principal equation. The polynomial P_N+P_N composed with R_i has zero value and zero conormal derivative on the i-th plane. Since S_ii!=0, the polynomial Cauchy recurrence in the noncharacteristic normal variable forces this polynomial to be zero. Thus P_N is odd under both reflections and invariant under their product.

The nondegenerate two-dimensional normal plane has product eigenvalues lambda,lambda^(-1), where lambda+lambda^(-1)=4chi-2. The one-dimensional common tangent space is fixed. If lambda is not a root of unity, an invariant polynomial in eigenvector coordinates can contain only monomials with equal exponents in the two normal coordinates. Each reflection interchanges those coordinates up to reciprocal factors and fixes their product and the tangent coordinate. It therefore fixes every invariant polynomial, contradicting the oddness of nonzero P_N. Hence lambda must be a root of unity, which gives chi=cos^2(pi q/m). This proves the assertion. The stated nondegeneracy excludes the exceptional Jordan case chi=1.

The technique was independently checked by the physical worker in `root_collision_review.md`. Public primary grounding was arXiv:1711.05520v2, Fernandez-Bertolin--Grochenig--Jaming, *From Heisenberg uniqueness pairs to properties of the Helmholtz and Laplace equations*, Theorem 4.1. Its complete relevant real statement is: in a domain of R^d, d>=3, two smooth hypersurfaces through a point whose unit normal angle is not in pi Q force any Helmholtz solution defined on that full domain and zero on both to be zero. The downloaded proof was read; it uses the first nonzero spherical-harmonic block and sin(m theta). That real theorem is not applied to complex points. The displayed reflection proof supplies the required complex version and its additional nondegeneracy hypotheses.

## Actual finite-seed tests and their limits

`root_collision_probe.py` uses the actual parity H systems, Y_l=S_l-S_(l+2), the complete K_R latitude sum, and the actual quadratic ec formula independently extracted in `highest_channel_test.md`. It uses the already installed flint runtime only; no software was installed. Both the infinite seed and the analytic graph were truncated only for exploration. Complex Newton steps and latitude evaluation use binary64 after a high-precision finite seed solve. This is not an interval certificate.

The two independent cutoffs L=40,Q=256 and L=64,Q=512 gave, for one selected root of F_3,

| quantity | L40/Q256 | L64/Q512 |
|---|---|---|
| Re u | 0.0763731263991115 | 0.0763731263991141 |
| Im u | -0.0860567602732334 | -0.0860567602732379 |

At the second cutoff G was approximately -3294.2500811+13887.1654539i, F_3' approximately 6.36714024e7-2.98528841e7i, and A_b approximately 2.50460984+1.34081818i. These values support the proposed simple-root and nonzero-cubic tests but do not certify them. High-l truncation creates additional apparent complex roots; the long root inventories must not be read as exact zero lists.

`root_collision_branch.py` then solved the *finite* collision equation at w=1,2,5,10,20,50,100,200. At w=1 it obtained r approximately 11.1118682+6.2839867i and chi approximately 0.99018484-0.01061867i. At w=100 it obtained r approximately 318676.767+4084486.600i, |r|/|w| approximately 40968.995, and chi approximately 0.98927373-0.00268223i. The relative graph residual there was about 7.1e-10; its growth reflects numerical cancellation and is not a bound on any mathematical error. Raw JSON retains every sample. No positivity, nonresonance or zero has been certified for the infinite actual functions by these floating-point outputs.

## Hostile check: why the route does not yet prove zero entire radius

Even granting exact counterparts of all the numerical zeros, the proposed proof still requires both identities D(a+B_a,u,w)=0 and D(b+B_b,u,w)=0 to hold for the *same holomorphic branch* near the far collision. Their known small-w germs lie at finite shell radii. The guaranteed region (5) can intersect a cubic graph in multiple components. It contains the far branch eventually because |r| grows like |w|^3, but it need not contain a path on that graph joining the original zero germ to that branch. The unknown analytic radius rho can be arbitrarily smaller than the scale needed for this joining argument. Endpoint membership in (5) is not a continuation proof.

The supplied translated outgoing dipole demonstrates the broader danger: a finite singularity of the total diagonal can be entirely outgoing while the incident field is zero. The new calculation does not erase that counterexample. The local proposition above only rules out a nonresonant collision if the total field is already known holomorphic there *and* both zero identities have reached it. Neither a formal substitution of large w into the boundary identity nor a chosen analytic branch is justified by the material pullback.

There is also a fresh exact counterexample to the proposed identity-theorem shortcut in a connected domain of precisely the linear-cone type. Let

    Omega={(r,w) in C^2: |r|>1+|w|},
    Gamma={r=2+w^3/1000}.

The domain Omega is connected: in coordinates (r,z=w/r) it is |z|<1, |r|>1/(1-|z|); first shrink z to zero at fixed r, then move in the connected exterior disk in r. Both (2,0) and (1002,100) are in Omega intersect Gamma. However no point of that intersection has |w|=4, because there |r|<=2+64/1000=2.064<5. Thus the two points belong to different components of the restricted graph.

For |z|<1 let R(z) be the unique root in |R-2|<1 of

    R-2-z^3 R^3/1000=0.

On |R-2|=1 the last term has modulus at most 27/1000<1. Rouche's theorem gives exactly one root counting multiplicity, hence a simple root, and the holomorphic implicit-function theorem and uniqueness give a single holomorphic R on |z|<1. Now

    V(r,w)=r-R(w/r)

is holomorphic on all of connected Omega. Near (2,0), a point on Gamma solves the defining equation for R and has |r-2|<1, so V vanishes on that graph germ. At (1002,100), |R(100/1002)|<3, so V is nonzero. This construction proves that connectedness of the ambient outgoing cone and membership of a distant graph point do not propagate the near zero identity. It is an analytic countertest of that particular inference; V is not asserted to solve the diagonal Helmholtz PDE. Extra PDE structure could in principle supply the missing connection, but none has been proved here.

The first unproved implication for this mechanism is therefore:

    the two canonical small-w boundary zero germs continue to the same
    nonresonant complex intersection inside a guaranteed outgoing
    holomorphy domain, under the hypothesis of entire incidence.

Certifying the selected finite-seed zero alone would leave this earlier analytic connection unresolved. That is why no unchanged seed certificate was rerun and no numerical root was promoted to a global obstruction.

## Reproduction

Use only the authorized existing interpreter. Run `root_collision_probe.py --L 40 --Q 256 --output <new allowed log filename>` and its L64/Q512 counterpart, then `root_collision_branch.py` after changing its output filename if preserving this frozen run. The source imports `highest_probe.py` only for existing radial/root/quadrature helper routines. `root_collision_branch.py` imports the new root probe. Checksums in the root packet bind all these dependencies. Outputs are explicitly EXPLORATORY_NONCERTIFIED. No verifier was called on this incomplete original-target route.

---

# Independent review: complex collision reflection obstruction

RH_MODE=RETHLAS_ONLY; configured gpt-6-astra / ultra. This is a separate bounded mathematical review, with no edits to the frozen physical packet and no verifier request. The reported approximate seed root and cubic collision branch were not treated as proof inputs. The local reflection implication is valid under the precise hypotheses below. Reach of the two zero germs is a separate unresolved issue.

## 1. Exact principal-symbol data at a graph collision

Order the complex coordinates as (r,u,w), and suppose r!=0, w!=0, u^2!=1, so the displayed principal-symbol matrix is holomorphic and nondegenerate:

    A = diag(1, (1-u^2)/r^2, -w^2/[r^2(1-u^2)]),
    det A = -w^2/r^4.

For the graph f_R=r-R-B_R(w,u)=0 its normal covector is

    n_R=(1,-B_(R,u),-B_(R,w)).

At a common point define the bilinear, not Hermitian, Gram entries

    S_RS = n_R^T A n_S
         = 1 + (1-u^2) B_(R,u) B_(S,u)/r^2
             - w^2 B_(R,w) B_(S,w)/[r^2(1-u^2)].

The needed noncharacteristic conditions are S_aa S_bb!=0. The needed nondegenerate normal-span condition is Delta=S_aa S_bb-S_ab^2!=0. Put

    C2 = S_ab^2/(S_aa S_bb).

No complex conjugates, absolute values, or Hermitian angles belong in this formula. Normal rescaling does not change C2. Under Delta!=0, C2!=1. Transversality can be checked directly from the two graph gradients, equivalently d_(u,w)(B_a-B_b)!=0; Delta!=0 also implies it.

## 2. A complete local lemma and proof

Let L be a scalar second-order linear PDE with holomorphic coefficients near 0 in C^3 and nondegenerate symmetric principal-symbol matrix A_0 at 0. Let M_1,M_2 be smooth holomorphic hypersurface germs through 0, with independent defining covectors n_1,n_2. Assume n_i^T A_0 n_i!=0 and the Gram determinant of n_1,n_2 is nonzero. Suppose a holomorphic germ V satisfies LV=0 and V=0 on both entire hypersurface germs.

Then either V=0 as a germ, or

    (n_1^T A_0 n_2)^2/[(n_1^T A_0 n_1)(n_2^T A_0 n_2)]
       = cos^2(pi q/m)

for some integers q,m with 1<=m<=N, where N is the finite order of V at 0. Thus the proposed nonresonance condition excludes a nonzero holomorphic solution.

Proof. If V is not the zero germ, holomorphicity gives a first nonzero homogeneous Taylor polynomial P_N. The lowest-order part of LV=0 is

    A_0 : Hess P_N=0.

Variable principal coefficients and lower-order terms contribute only higher Taylor degrees. Restricting V to the two smooth hypersurface germs shows P_N=0 on their tangent planes n_i^T X=0.

Define the complex linear reflections

    R_i X = X - 2 A_0 n_i (n_i^T X)/(n_i^T A_0 n_i).

They fix their tangent planes pointwise and preserve the frozen principal operator. To verify oddness, split C^3 as the tangent plane plus its nonisotropic normal vector A_0 n_i. In these linear coordinates the frozen operator has no mixed normal-tangential second derivatives and a nonzero normal-square coefficient. The polynomial P_N+P_N composed with R_i has zero value and zero first normal derivative on the plane. Successive coefficient comparison in the normal coordinate forces all its coefficients to vanish. Consequently

    P_N composed with R_i = -P_N.

Let B(X,Y)=X^T A_0^{-1}Y, E=span(A_0 n_1,A_0 n_2), and K=E^perp for this complex bilinear form. Nondegeneracy gives C^3=E direct-sum K, with dim E=2 and dim K=1. Each R_i fixes K. On E the product T=R_1 R_2 has determinant 1 and

    trace(T|E)=4 C2-2,
    eigenvalues lambda,lambda^{-1}.

The trace follows directly by multiplying the two rank-one reflection formulas: the full trace is 3-2-2+4C2=4C2-1, and the fixed K contributes 1. We have P_N composed with T=P_N.

If C2=0, it is already cos^2(pi/2); moreover N>=2 because P_N vanishes on two distinct planes. Suppose C2!=0. Since also C2!=1, lambda!=plus/minus1 and the two eigenlines in E are distinct. In coordinates (xi,eta,z) along these eigenlines and K, T acts as

    (xi,eta,z) -> (lambda xi,lambda^{-1}eta,z).

The identity R_1 T R_1=T^{-1} implies R_1 exchanges the two eigenlines. Hence for some nonzero a it acts as

    (xi,eta,z) -> (a eta,a^{-1}xi,z).

Every monomial xi^j eta^l z^h with nonzero coefficient in a T-invariant polynomial satisfies lambda^{j-l}=1. If all its monomials had j=l, the polynomial would be a polynomial in xi eta and z, both fixed by R_1. It would then be even under R_1, contradicting its oddness. Thus some nonzero coefficient has j!=l. Put m=|j-l|, so 1<=m<=N. Then lambda^m=1; write lambda=exp(2pi i q/m). The trace identity gives

    C2=(2+lambda+lambda^{-1})/4=cos^2(pi q/m).

This proves the lemma, without invoking any real positivity or an undefined complex angle.

In particular, a certified nonzero imaginary part of C2, or a certified real value outside [0,1], excludes every resonance simultaneously. Merely approximate failure to match finitely many rational angles is insufficient.

## 3. Why the hypotheses matter and what was stress-tested

The frozen polynomial reflection is legitimate; reflecting the full variable-coefficient PDE or the nonlinear hypersurfaces is unnecessary and would not in general preserve the equation. The polynomial proof avoids that possible false step.

Resonant angles are a real exception. For A_0=I and constant-coefficient Laplace operator, the nonzero harmonic polynomial Im(x+iy)^m vanishes on the planes phi=0 and phi=q pi/m. Analytic Helmholtz versions are obtained by multiplying this harmonic angular polynomial by its entire cylindrical Bessel radial series and exp(i eta z), with transverse frequency squared plus eta squared equal to k^2. Thus the local principal-symbol theorem cannot remove the listed resonance set.

Noncharacteristicity is needed for each reflection and the polynomial Cauchy recurrence. Nondegeneracy of E is used to split off the fixed line and diagonalize the two-dimensional product away from C2=0,1. This review makes no claim in omitted characteristic or degenerate cases.

The native theorem search was called for the complex statement. It returned a related real-plane result (arXiv:2108.13874 Theorem 3.10) and unrelated results; none was imported. Public web searches did not supply a needed complex theorem. The proof above is elementary and complete. The already downloaded and independently read Fernandez-Bertolin--Grochenig--Jaming arXiv:1711.05520v2 Theorem 4.1 is the real full-neighborhood analogue; its proof uses the corresponding sin(m theta) obstruction. It is contextual literature, not a theorem silently extended from real to complex geometry.

## 4. A useful conditional large-cubic asymptotic calculation

This calculation applies only if, on the proposed branch, B_R(w,u)=D_R(u)w^3+O(w^2), with corresponding differentiated expansions uniform near u_0, and u(w)->u_0, r/w^3->c=D_a(u_0)=D_b(u_0)!=0. It does not assert these premises for the actual seed.

Put p=D_a'(u_0), q=D_b'(u_0), v=(1-u_0^2)/c^2 and t=1-9/(1-u_0^2). Then the exact Gram formula gives

    S_aa -> t+v p^2,
    S_ab -> t+v p q,
    S_bb -> t+v q^2,
    Delta -> t v (p-q)^2.

Thus if u_0^2 is neither 1 nor -8, c!=0, p!=q and (t+v p^2)(t+v q^2)!=0, the needed nondegenerate/noncharacteristic conditions persist for large w. A limit of C2 with certified nonzero imaginary part would also ensure nonresonance for all sufficiently large w. This is a conditional algebraic simplification, not a certificate for the reported floating-point root.

## 5. Exact failure of an automatic zero-germ reach shortcut

Even global holomorphicity in a linear outgoing-type cone does not by itself propagate a zero identity from a local cubic graph germ to its remote graph component. Here is an exact countertest, with no PDE claim.

Let

    Omega={(r,w) in C^2: |r|>1+|w|},
    Gamma={r=2+w^3/1000}.

Omega is connected: for fixed r, shrinking w linearly to 0 stays in Omega, and the region |r|>1 at w=0 is connected. The points (2,0) and (1002,100) are in Omega intersection Gamma. However, whenever |w|=4, the graph satisfies |r|<=2+64/1000=2.064<5=1+|w|. Thus these two points lie in different connected components of Omega intersection Gamma.

For |z|<1 let R(z) be the unique root in |R-2|<1 of

    R-2-z^3 R^3/1000=0.

On |R-2|=1 the perturbation has modulus less than 27/1000<1, so Rouche's theorem gives exactly one root counting multiplicity. It is therefore simple, and local holomorphic implicit solutions patch uniquely to a holomorphic R on |z|<1. Moreover |R(z)|<3.

The globally holomorphic function

    W(r,w)=r-R(w/r)

is defined throughout Omega. Near (2,0), restriction to Gamma gives a root r near 2 of the same defining equation with z=w/r, so uniqueness gives W=0 on that graph germ. At (1002,100), however, |R(100/1002)|<3 and hence W!=0.

This explicitly refutes the pure holomorphic identity-theorem inference from the seed component to the large cubic component, even for the exact linear-cone geometry. It neither refutes Helmholtz continuation by a separately proved mechanism nor provides a physical obstacle counterexample.

## Independent verdict and first open arrow

The local complex reflection obstruction is sound, under a single common nonzero holomorphic solution defined near the collision and vanishing on both full graph germs, plus the stated symbol and Gram conditions. The one first unsupported implication for applying it to the reported remote branch is:

    the actual canonical local zero identities continue, as zeros of the same
    holomorphic PDE solution, to both graph germs at a certified nonresonant
    large-w collision point inside its legitimate continuation domain.

The approximate root or growth of r relative to w does not prove this implication. No original alternative A or B is established by this review.

---

# Physical second pass: boundary-contact rigidity for an equal-data pair

RH_MODE = RETHLAS_ONLY. History visibility: the new problem, expressly supplied retained references, public primary literature, and fresh work. Mathematical role: configured gpt-6-astra / ultra. Author candidate only; no verifier was invoked by this worker. Original fixed-plane alternatives A and B remain unresolved.

This packet gives a new geometric necessary condition on an actual hypothetical equal-data pair. It does not re-prove the retained phase-period or physical one-obstacle-vortex statements. Its proofs use neither simple eigenvalues nor any symmetry, analyticity, connected-boundary, or nesting assumption on the obstacles.

## Dependencies and notation

Keep exactly the original k>0, d in S^2 and incident p(x)=exp(ik x·d) with coefficient one. Let D_1,D_2 be bounded open C-infinity obstacles with connected exteriors G_i=R^3\closure(D_i). Let U_i=p+u_i^s be their physical sound-soft fields. Suppose their full complex far fields are equal. Write G_infinity for the unbounded connected component of G_1 intersection G_2.

Rellich's theorem used here is: an outgoing Helmholtz solution outside a ball whose full complex far field vanishes is zero outside that ball. Interior unique continuation used here is: a Helmholtz solution zero in an open subset of a connected open domain is zero throughout that domain. Applying these to u_1^s-u_2^s gives U_1=U_2 in G_infinity. Interior analyticity follows, for example, from the harmonic lift exp(ks)U(x). Smooth Dirichlet elliptic regularity gives U_i smooth up to its original C-infinity boundary locally. These standard statements do not assert smoothness of the boundary of G_infinity.

A contact is called visible in this packet precisely when p_0 belongs to boundary(D_1) intersection boundary(D_2) intersection boundary(G_infinity). This is an explicit definition, not an assumption that the entire common exterior is connected. The outward normals nu_i point from D_i into G_i.

The physical U_i is not identically zero: outside a sufficiently large ball u_i^s=O(1/|x|), whereas |p|=1. No field normalization or change of the given k,d is made anywhere in the physical statements.

# Lemma 1. Finite order at a smooth homogeneous Dirichlet boundary

## Statement

Let V be a nonzero complex Helmholtz solution on a connected domain G. Suppose that near a boundary point a, G is one side of a C-infinity hypersurface, V is C-infinity up to that surface, and V=0 on an open surface neighborhood of a. Then some finite-order derivative of V at a is nonzero. The first nonzero Taylor term P_N in physical Euclidean coordinates is a nonzero homogeneous harmonic polynomial. It vanishes on the tangent plane to the boundary at a. After orthonormal coordinates put that plane at t=0, the polynomial Q(y)=partial_t P_N(y,0) is not identically zero.

## External result, complete instantiated statement, and source

The boundary-frequency result used to establish finite order is the following specialization of Kenig--Zhao. Let n>=3, let B^+ be a half-ball with flat boundary t=0, and let A be a real symmetric uniformly positive C^1 matrix, smooth from the upper side, with A(0)=I, bounded first derivatives, and A_{nj}(y,0)=0 for j<n. Let w be a nonzero real solution of div(A grad w)=0 in B^+, smooth up to the flat boundary and zero there. For sufficiently small r put

    mu(X) = (A(X)X·X)/|X|^2,
    D(r) = integral_(B_r^+) A grad w·grad w,
    H(r) = integral_(partial B_r intersect {t>0}) mu w^2,
    N(r) = r D(r)/H(r).

There are r_0>0 and C<infinity for which H(r)>0 for 0<r<=r_0, exp(Cr)N(r) is nondecreasing, and

    H'(r)/H(r) = (n-1)/r + 2N(r)/r + E(r),  |E(r)|<=C.

Consequently H(r)>=c r^M for some c>0 and finite M and all sufficiently small r. In particular w cannot vanish to infinite order at 0.

Source identifiers: paper_id=Kenig-Zhao-2021; title="Boundary unique continuation on C^1-Dini domains and the size of the singular set"; arXiv id=2102.07281v1; theorem_id=Proposition 3.10, equations (3.12), (3.14), (3.16)--(3.17), and Corollary 3.28, particularly (3.30)--(3.31). Primary source: https://arxiv.org/pdf/2102.07281 . Local downloaded and extracted files are in data/relay001/continuation_010_second_pass.refs/physical_sources/kenig_zhao_2102.07281.{pdf,txt}. The actual proof on printed pp.10--18 was read, including the Rellich identity and the signs of its flat-boundary term.

Here is the specialization check and the elementary last implication, so the cited terminology is not a black box. In the source, the boundary sign assumption is A(X)X·n>=0. It is exactly zero on our flat boundary because t=0 and the mixed A entries vanish there. Its coefficient modulus assumptions hold with theta(r)=C_0 r. Thus its modified frequency is exp(Cr)N(r). The identity for H'/H is its (3.31). Fixing r_0 bounds N(r) above by a finite constant M_0 for all smaller radii; integrating H'/H<=(n-1+2M_0)/r+C from r to r_0 gives the asserted polynomial lower bound. H(r)=0 would force w=0 on the spherical part as well as the flat part of a half-ball. Testing the elliptic equation with w gives w=0 there; after undoing the coordinates, ordinary harmonic continuation excludes this for a nonzero lifted solution. Thus the denominator is legitimate. No theorem about arbitrary smooth boundary data vanishing just on a thin set is being applied.

## Proof

If all complex derivatives of V vanished at a, choose a nontrivial real component v=Re V or Im V; at least one is nontrivial. The lift W(x,s)=exp(ks)v(x) is harmonic in G times R, smooth up to the boundary, and has zero Dirichlet data on an open part of the product boundary. It too would have all derivatives zero at (a,0).

Use boundary normal coordinates for that product hypersurface in R^4, with orthonormal coordinate differential at the origin. The pullback w satisfies div(A grad w)=0, where A=|det DF| DF^{-1}DF^{-T}. Boundary normal coordinates have tangent-normal metric entries zero, so A_{4j}(y,0)=0 for j<4; A(0)=I; and A is smooth and uniformly positive in a sufficiently small half-ball. Its derivatives are bounded. The preceding frequency statement therefore forbids infinite-order vanishing. These coordinates are used only locally for a harmonic function; they do not rotate or scale the prescribed incident wave.

There is consequently a first finite nonzero Taylor degree N of V. The lowest-degree part of (Delta+k^2)V=0 is Delta P_N=0. Taylor expansion of the zero boundary data shows P_N=0 on the tangent plane. If also partial_t P_N(y,0)=0, writing P_N=sum_j t^j p_j(y) gives p_0=p_1=0 and

    (j+2)(j+1)p_(j+2)=-Delta_y p_j.

All p_j then vanish, contrary to P_N!=0. This proves the last assertion.

# Lemma 2. Equality of every boundary jet at a visible contact

## Statement

At a visible contact a, the Euclidean C-infinity jets of U_1 and U_2 agree. Their common first nonzero Taylor polynomial has finite degree N, is harmonic, and vanishes on both tangent planes.

## Proof

Choose a sequence in G_infinity tending to a. U_1=U_2 on this open set, so every fixed Euclidean derivative agrees there. Smoothness up to each original boundary lets us take the limit, proving equality of every jet. A local C-infinity extension of each field across its own smooth boundary may be used to speak of Taylor series; the jets just computed do not depend on the extension. Lemma 1 makes the common jet nonzero at a finite order. Restrict the leading Taylor polynomial to the two original boundary parametrizations to obtain the two tangent-plane zeros.

# Lemma 3. Finite-order tangential separation is impossible

## Statement

Suppose a visible contact is tangential. In boundary normal coordinates for D_1 write its boundary as t=0 and its exterior as t>0. Write the other boundary as t=h(y), with h(0)=0 and grad h(0)=0. Then the Taylor series of h at 0 is identically zero.

## Proof

Write V_i for the fields in these coordinates, using smooth local extensions when needed. The Taylor jets of V_1,V_2 are equal by Lemma 2. Since V_1(y,0)=0, Hadamard's elementary division formula gives

    V_1(y,t)=t a(y,t),
    a(y,t)=integral_0^1 partial_t V_1(y,s t) ds.

The exact boundary identity V_2(y,h(y))=0 and equality of jets give the formal power-series identity

    h(y) a(y,h(y))=0 in C[[y_1,y_2]].

Composition with h commutes with Taylor jets because h(0)=0. If h had a nonzero finite Taylor term, this integral domain would allow cancellation of h, giving a(y,h(y))=0 as a formal series. Let P_N be the common first nonzero Taylor polynomial. The coordinate differential at 0 is an orthogonal transformation, so P_N is still harmonic and vanishes on t=0. The leading term of a is P_N/t, of degree N-1. Since h has order at least two, the leading term of a(y,h(y)) is

    (P_N/t)(y,0)=partial_t P_N(y,0).

It is nonzero by Lemma 1. This contradicts the formal identity. Notice that no convergence of the Taylor series is assumed; this argument works for C-infinity graphs.

# Lemma 4. An infinitely flat accessible second zero graph forces infinite-order Cauchy data

## Statement

In the coordinates of Lemma 3, suppose h is flat at 0, and there is an open set E of y values with 0 in closure(E), h>0 on E, and V_1(y,h(y))=0 on E. Then all boundary jets of U_1 at a vanish, contradicting Lemma 1.

## Proof

Divide by the nonzero h on E to get a(y,h(y))=0 there. For each multi-index beta, differentiate this identity on E and approach 0 along E. In the chain rule, all terms that include a derivative of h tend to zero, because every derivative of h at 0 is zero. The remaining term tends to partial_y^beta a(0,0), hence this derivative is zero. Thus q(y)=partial_t V_1(y,0)=a(y,0) has all tangential jets zero at 0.

The jets of V_1(y,0) are zero already. In boundary normal coordinates the Helmholtz equation has a nonzero coefficient of partial_t^2, no mixed principal tangent-normal terms, and smooth coefficients. Successively differentiate that equation in t. At each step it determines the next normal derivative from lower normal derivatives and their tangential derivatives. Induction gives zero for every mixed derivative at 0. Equivalently, the formal elliptic Cauchy recurrence has only the zero solution when both value and first normal derivative have zero jets. This is the contradiction in Lemma 1.

# Lemma 5. Complete classification of visible tangential contacts

## Statement

At a visible tangential contact a, the two outward normals must agree and the two boundaries coincide in a neighborhood of a. Oppositely oriented visible tangencies cannot occur.

## Proof

By Lemma 3 the separation h is flat at 0. Shrink to a normal-coordinate cylinder. There are two cases.

If the outward normals agree, the two local exteriors are t>0 and t>h(y). Their intersection t>max(0,h(y)) in a sufficiently small cylinder is connected: choose a horizontal level above both graphs, move vertically to it, and connect horizontally. Because a is visible, this connected open region meets G_infinity and therefore is contained in G_infinity. At every y with h(y)>0, approach the upper graph t=h(y) from this region. Equality of the fields and the second zero boundary condition give V_1(y,h(y))=0. If h has positive values arbitrarily near 0, Lemma 4 gives a contradiction. If it has negative values arbitrarily near 0, interchange the two obstacles and use their boundary normal coordinates. Flat contact and nontrivial separation are invariant under this smooth coordinate change; the same argument applies. Unless h is identically zero in a neighborhood of 0, one of these two alternatives occurs. Thus h is identically zero locally.

If the outward normals are opposite, the local common exterior is the gap 0<t<h(y), where h(y)>0. Visibility gives points of this gap belonging to G_infinity and tending to 0. Let E be the projection to y of the part of G_infinity in the gap cylinder. It is open and accumulates at 0. For each such y, the whole vertical interval 0<t<h(y) is in the same connected component, so equality of the fields there gives V_1(y,h(y))=0 by taking its upper limit. Lemma 4 again contradicts nontriviality. If the graphs coincide locally there is no local common exterior at all, also contradicting visibility. This excludes the opposite-normal case.

Only local graph connectedness was used in the first case. In the second case the proof specifically uses the G_infinity-accessible gap projections; it does not identify a trapped common-exterior component with G_infinity.

# Lemma 6. Exact angle restriction for a harmonic polynomial

## Statement

If a nonzero homogeneous harmonic polynomial P_N in R^3 vanishes on two distinct planes through 0 with angle theta in (0,pi), then theta/pi=q/m for integers q,m with 1<=m<=N. In lowest terms its denominator is at most N.

## Proof

For a plane reflection R, P_N+P_N composed with R has both zero value and zero normal derivative on the plane, provided P_N vanishes on it. The polynomial Cauchy recurrence from Lemma 1 therefore gives P_N composed with R=-P_N. Two such reflections compose to a rotation by 2theta about their intersection line, so P_N is invariant under that rotation.

In cylindrical coordinates about that line, a polynomial of degree N is a finite azimuthal sum with integer frequencies m between -N and N. Oddness under the first reflection excludes the entire m=0 part. At least one nonzero frequency m must occur, and rotation invariance gives exp(2im theta)=1. Thus m theta belongs to pi Z. Taking |m| proves the assertion. The argument applies without change to complex coefficients.

Related literature, not a replacement for this proof: Fernandez-Bertolin--Grochenig--Jaming, paper_id=FBGJ-2019, arXiv:1711.05520v2, Theorem 4.1, states that for d>=3, two smooth hypersurfaces through 0 whose unit normals have angle outside pi Q form a uniqueness set for a Helmholtz solution defined in a full neighborhood. Its proof on printed pp.15--17 uses the spherical-harmonic expansion and nonzero sin(m theta). The primary text supplied in refs/root_sources/1711.05520.txt was read. Its full-neighborhood hypothesis is unavailable across either arbitrary smooth physical obstacle; Lemmas 1--2 supply finite one-sided boundary jets instead. No analytic continuation across an arbitrary original obstacle is imported from that theorem.

# Lemma 7. A visible shared tangent point fixes a whole boundary component

## Statement

Let M be a connected component of boundary(D_1). If M contains a visible tangential contact with boundary(D_2), then M is an entire connected component of boundary(D_2), with the same outward orientation, and every point of M is visible.

## Proof

In M consider the set S of points belonging to boundary(D_2) and boundary(G_infinity) at which the outward normals agree. It is closed in M: the two boundaries and boundary(G_infinity) are closed, and their normal fields are continuous. It is nonempty by Lemma 5. That lemma also gives local coincidence at every point of S. On such a common patch the local shared exterior is connected and belongs to G_infinity, so nearby points of M remain in S. Thus S is open as well as closed in connected M, and S=M. Local coincidence makes M open in boundary(D_2); compactness makes it closed there. It is consequently one full connected component of boundary(D_2).

# Exact countertests and scope of the new mechanism

## Rational angles cannot be replaced by an exclusion of all transverse crossings

For any integer m>=1 put eta=k/2, kappa=sqrt(3)k/2, rho^2=x^2+y^2, and H_m(x,y)=Im(x+iy)^m. Define the entire real scalar function

    F_m(t)=sum_(q>=0) (-kappa^2 t/4)^q/[q! (m+q)!],

and the entire complex field

    W_m(x,y,z)=exp(i eta z) H_m(x,y) F_m(rho^2).

Its transverse Laplacian is 4H_m[t F_m''+(m+1)F_m']=-kappa^2 H_m F_m, directly by the coefficient recurrence. Since eta^2+kappa^2=k^2, (Delta+k^2)W_m=0 exactly. The planes phi=0 and phi=q pi/m are zero planes. For coprime q,m the angle denominator m equals its order of vanishing at the axis. Away from zeros, exp(i eta z) supplies nonconstant phase. This is an exact local/entire countermodel to deleting the rational-angle exception, not the physical exterior field of a bounded obstacle. It has no coefficient-one prescribed incident plus outgoing decomposition.

## Strictly separated closed zero surfaces survive all the local restrictions

Let alpha be the unique root of tan alpha=alpha in (pi,3pi/2), and beta the unique root in (2pi,5pi/2). They exist by the endpoint limits and monotonicity of tan t-t (its derivative is tan^2 t, strictly positive away from isolated zeros). Set a=alpha/k, b=beta/k. Define

    j_1(t)=sin(t)/t^2-cos(t)/t,
    W(x)= [j_1(k|x|)/|x|] (x_1+i x_2),

with its smooth value at x=0. The Taylor expansion j_1(kr)/r=k/3+O(r^2) shows that W is entire real analytic; the spherical radial equation, or direct differentiation, gives (Delta+k^2)W=0. Both spheres r=a and r=b are entire zero surfaces. The balls B_a,B_b are distinct admissible obstacles as geometries, with connected exteriors and analytic boundaries. The complex field has nonconstant phase on every nonempty open subset.

Thus common-zero Helmholtz geometry, closed smooth boundaries, nonconstant phase, and the new contact restrictions are consistent with two different, strictly separated closed surfaces. This is not a physical equal-data pair: W=O(1/r) as r tends to infinity, whereas the original total field is exp(ikx·d)+O(1/r). More explicitly W-exp(ikx·d) cannot be outgoing. On x=-r d its Sommerfeld expression has the nondecaying contribution 2ik exp(-ikr), while the corresponding expression for W is O(1/r). No numerical roots, approximate matching, or hidden incident renormalization enter this countertest.

## First failed strengthening and the one remaining physical arrow

The attempted global inference "the contact restrictions force two admissible common-zero boundaries to be identical" is false in the auxiliary Helmholtz class by the two concentric zero spheres just exhibited. Even geometry alone permits intersecting smooth spheres at a constant rational angle, so a claim that arbitrary distinct smooth geometries must create a forbidden contact is also false.

The remaining physical arrow is exactly:

    coefficient-one fixed-plane incidence and outgoing scattering
    + two distinct admissible equal-data obstacles
    => exclusion of a pair whose unequal boundary components have no
       forbidden VISIBLE contacts, including separated components and
       components with only permitted visible rational-angle crossings.

Contacts hidden from boundary(G_infinity) are not classified by this theorem and remain part of the unrestricted residual problem. No proof of that arrow or exact physical counterpair has been obtained here. The local restrictions cannot change the incident field in order to discharge it. The new source retrieval and exact countermodels justify this impasse rather than an unsupported jump to A or B.

## Reproducibility and author provenance

This is an analytic proof packet; it contains no computational theorem or numerical certificate. Reproduce the proof by checking the displayed formal-series cancellation, differentiating the flat-graph identity, checking local graph accessibility, and applying the explicitly instantiated boundary-frequency result. Source download used PowerShell Invoke-WebRequest inside the new reference directory and the existing installed pdftotext binary. No package/runtime was installed or changed. A separate CityU PDF retrieval hit an access challenge and supplied no usable premise; that failed download was not converted into a mathematical negative finding. No Git, B-device, control-state, Goal-state, publication, or verifier mutation was performed.

The controller, not this worker, decides whether this complete scoped candidate merits a fresh verifier submission. Until a real verifier report exists it remains author-side proof reasoning. The original problem statement remains frozen in data/relay001/continuation_010_second_pass.md; this file is not a proposed full original blueprint_verified.md.

# Theorem. Visible-contact restrictions for the original physical equal-data problem

## Statement

Fix the originally specified k>0, d in S^2 and coefficient-one incident exp(ikx·d). Let D_1,D_2 be arbitrary bounded open C-infinity sound-soft obstacles in R^3, each with connected exterior, and suppose their full complex far-field functions at this k,d agree. Let G_infinity be the unbounded component of their common exterior.

At every a in boundary(D_1) intersection boundary(D_2) intersection boundary(G_infinity), the following hold.

1. If the boundaries are tangent, their outward normals agree and the boundaries coincide near a. Their two corresponding entire connected boundary components then coincide, with the same outward orientation, and are visible everywhere.
2. If the boundaries are transverse, the angle of their unit normals is a rational multiple of pi. In lowest terms its denominator is at most the common finite order N of the two total fields at a. The angle is constant on every connected subset of the visible transverse intersection.

These are necessary restrictions on any exact physical equal-data pair. They assert neither D_1=D_2 for every admissible pair nor the existence of a distinct equal-data pair.

## Proof

The fixed common incident and equal complex far fields give U_1=U_2 in G_infinity by the two standard scattering/continuation statements in the dependency section. The physical fields are nonzero and smooth up to their original boundaries. Lemmas 1--2 therefore apply at each stated visible point. Lemma 5 proves the tangential assertion, and Lemma 7 extends it to the whole corresponding boundary components. In the transverse case Lemma 2 gives a nonzero harmonic polynomial vanishing on the two tangent planes, and Lemma 6 gives the rational angle with denominator at most N. Finally the angle is a continuous function of the two smooth normal fields. The continuous image of a connected set is connected, whereas every connected subset of Q is a singleton. This proves angle constancy on each connected visible transverse subset. No additional global geometry hypothesis was introduced.

# Original target — unresolved

## statement

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## proof

No complete proof of alternative A or exact construction for alternative B has been obtained. The first open original-target implication is: The fixed coefficient-one plane wave and outgoing condition exclude a distinct admissible equal-data pair whose unequal boundary components have no forbidden visible contact; hidden contacts remain unrestricted by the new contact theorem. The preceding scoped results and finite calculations do not discharge it.

Terminal verdict: CHECKPOINT.
