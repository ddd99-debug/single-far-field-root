# CB2D-R009 C — independent direct N2/X2 derivation 001

Terminal verdict: CHECKPOINT.
RH_MODE=RETHLAS_ONLY. Grade D only; AUTHOR_DERIVATION, no independent certification.

Activation: CB2D-R009-20261019T044601Z-54288054.
T0: 2026-10-19T04:46:01.745453+00:00.
HARD_END: 2026-10-19T10:46:01.745453+00:00.
Original problem_id: cb2d/CB2D-R001-20261016.
Mathematical baseline: a1d964c5e2ee721773036874f0d5c653997bcc5d.
Fixed task commit: 73ead2a2bb2603e27903e5c0a59ccc0a4a8166c0.
Requested gpt-6-astra/ultra; actual backend weights UNKNOWN.
History visibility: current workspace's root packet and selected frozen references only.

This complete assembled derivation preserves the three preceding numbered source files verbatim apart from Markdown heading depth. It is a research checkpoint, not a full original-target blueprint. No model, agent or verification service was started. No Goal, Git, service, permission, shared configuration or canonical control state was modified.

## What was actually attempted

The positive modified-Helmholtz source pairing is a quadratic test of the exact compact physical field difference. Its full remainder, including X2's separate hidden-fluid fields, prevents the proposed positivity closure. The second attack uses linear complex on-shell exponentials; a complete original-unit-plane disk calculation disproves the physical-support lower bound that would have made those tests exclude nesting. These are materially different calculations, neither requiring M's local lifting.

The local index also exposed earlier R006 phase-current/zero-set and R005 plane-annihilator work. Those mechanisms were read and screened out as old, not claimed as new attempts. Existing rank/area and pressure-stress results are not renamed as new R009 progress.

The symbol a is local to each attack: a>0 is a resolvent test parameter in Part II, and a>0 is a fixed disk radius in Part III. Neither changes the original physical k or d.

## Part 1


This is author reasoning on the original physical domains, not an independent audit of R008 C. The unchanged input problem has SHA256 6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876.

### Original fields, complete sources and compact difference

Fix the original k>0,d and p=exp(ikd.x), with coefficient exactly one. Each legal D_j has its own connected exterior G_j, actual U_j=p+s_j, complete zero wall Gamma_j and q_j=partial_(nu_j)U_j. Let E be the unbounded component of the common fluid.

Under equal far fields, U_1=U_2 on E. One can see the only propagation used here directly: outside a circle containing both materials, Fourier coefficients of the outgoing difference are c_n H_n^(1)(kr). Its zero far-field coefficients give every c_n=0. Interior analyticity of the constant-coefficient Helmholtz equation propagates that equality through the connected E. It does not propagate it into a different bounded common-fluid component.

Let W_j be U_j in G_j and zero in D_j. Smoothness of the original wall and the zero trace make W_j locally H^1 and locally Lipschitz. For a compact test function phi, the fluid-domain Green formula uses the fluid's outward normal -nu_j on Gamma_j and gives

    <(Delta+k²)W_j,phi>=integral_Gamma_j q_j phi.

Thus h=W_1-W_2 is compactly supported H^1 and

    sigma=(Delta+k²)h=q_1 delta_Gamma1-q_2 delta_Gamma2.

Equivalently W_j=p-S_jq_j with the COMPLETE original outgoing Hankel kernel. This representation preserves its logarithmic and regular content. The physical-plane calculations below do not expand, truncate or reset E/Ec/J/log data, cuts, layers or endpoint histories. They never regard p h as a homogeneous Helmholtz solution.

If D_1 differs from D_2, at least one difference D_l minus closure(D_j) contains an open ball, because smooth Jordan interiors are the interiors of their closures. On that ball h equals plus or minus the other actual U. If h were zero, unique continuation in that field's connected true exterior would make U identically zero, contradicting its coefficient-one plane plus decaying scatter. Hence a distinct original equal-data pair would have h nonzero. This is the quantity the direct N2/X2 mechanisms must exclude.

### Comparison-domain weak space, retaining hidden fluid

Set Omega_j=G_j minus closure(E), and let v_j equal U_j on Omega_j and zero elsewhere. These sets are bounded. Their boundaries lie on the two original smooth walls: a common-fluid ball meeting E belongs to E, and a material-interior point cannot be a limit of E. At a point of partial E on the other wall, actual E-side equality and continuity give the zero trace of U_j. On its own wall it is already zero. Hence W_j is zero on partial Omega_j.

Choose a compact enclosing region and a Lipschitz constant L for W_j there. Its restriction to Omega_j, extended by zero, satisfies |v_j(x)|<=L dist(x,Omega_j^c). The straight segment to the first exit point proves this estimate and the Lipschitz zero extension. Take a distance cutoff which is zero for distance<=epsilon and one for distance>=2epsilon. The cutoff error tends to zero in H^1: its gradient error is bounded on the shrinking interior strip, and |v_j|/epsilon<=2L there. Mollification inside Omega_j then gives compact smooth approximants. Thus v_j belongs to H_0^1(Omega_j), even for arbitrary wall contacts or infinitely many intersections.

Because the actual U_j is homogeneous in its own true fluid, testing by these approximants yields

    integral |grad v_j|²=k² integral |v_j|².

Almost everywhere h=v_1-v_2. The intersection Omega_1 intersect Omega_2 is exactly the union H of bounded common-fluid components, up to boundaries of measure zero. On H the two retained fields are v_1=U_1 and v_2=U_2; equality is not asserted. Products of their gradients and values are integrable by Cauchy-Schwarz, whether or not H has finitely many components. This justifies the full C_H term in POSITIVE_SOURCE_ENERGY_001.

For strict nesting Omega_- is the actual annulus and Omega_+ is empty. The genuine inner field is used throughout the annulus; the outer source's zero branch inside its material is never substituted for it.

### Historical authority and exact inherited scope

Newly read R008 DIRECT_N2X2_001 and its SCOPE_ADDENDUM are AUTHOR_RESEARCH. Their earlier jet FIRST_REPORT checks a different MAIN005 jet object and does not audit these physical-domain calculations. MAIN005 and its final ledger explicitly retain that separation. Reconstructing the weak-space argument above does not turn this author into an independent reviewer of it.

R005 C is inherited only at its original scoped AUDIT_FINDING_ONLY boundary: under hypothetical original strict N2, same actual q, same normalized S and original disk angular mu force positive Mixed mass. Its root adjudication was read for scope; its nineteen antecedents are not newly audited here. No corner-nullity conclusion is inferred.

R008 finite-base R boundedness does not mean proper coordinate projection, finite global branches or ordinary mu-nullity. Whole-open P_hist=0 remains a whole-open hypothesis. An existing nondegenerate actual mixed collar has the prior positive original-mu lower bound. None of the physical-plane calculations changes S or mu, proves such a collar absent, or turns continuation into zero mass.

There is no new A/B candidate in this role's input packet at this checkpoint. No audit of an unseen later A/B relation is claimed. The checks offered to the outer coordinator are the explicit original-source uses, the retained hidden cross term, and the actual-disk falsification of a proposed source-growth inference.



## Part 2


AUTHOR_DERIVATION; grade D. RH_MODE=RETHLAS_ONLY.

### Statement and hypotheses

Use the original fixed k,d and coefficient-one p. For a hypothetical equal-data pair let W_j be its physical zero extension and let

\[
h=W_1-W_2,\qquad \sigma=q_1\delta_{\Gamma_1}-q_2\delta_{\Gamma_2}
       =(\Delta+k^2)h.
\]

All full actual walls and their different actual densities remain. Equal data give compact support of h, not equality of the two hidden-fluid fields. We use h in H^1(R^2). For a>0 define the mathematical test operator R_a=(-Delta+a)^(-1), with Fourier multiplier (|xi|^2+a)^(-1). This a is a test parameter, not a new physical wavenumber or an illumination.

Then

\[
\mathcal E_a:=\langle\sigma,R_a\sigma\rangle
=\|\nabla h\|_2^2-(2k^2+a)\|h\|_2^2
 +(k^2+a)^2\langle h,R_a h\rangle.\tag{1}
\]

The pairing is Hermitian, conjugate-linear in its first slot. It is strictly positive whenever h is nonzero. Its source-side expression includes both self terms and BOTH cross terms. In particular equal far fields do not imply that this positive source energy vanishes.

### Proof

Take Fourier transform hhat(xi)=integral exp(-i xi.x)h(x)dx; Parseval has factor (2pi)^(-2). Since h is H^1 with compact support, sigma is H^(-1), R_a sigma is H^1, and the pairing is finite. Put t=|xi|^2. The exact polynomial division

\[
\frac{(k^2-t)^2}{t+a}=t-(2k^2+a)+\frac{(k^2+a)^2}{t+a}
\]

proves (1). The integrand on the left is nonnegative. If its integral vanishes, hhat vanishes almost everywhere off the circle t=k^2; since that circle has two-dimensional Lebesgue measure zero, hhat=0 in L^2 and h=0. Thus strict positivity is paid without simple spectrum, a geometric sign, or deleting a resonant kernel.

Writing sigma_j=q_j delta_Gamma_j gives

\[
\mathcal E_a=\langle\sigma_1,R_a\sigma_1\rangle
+\langle\sigma_2,R_a\sigma_2\rangle
-2\operatorname{Re}\langle\sigma_1,R_a\sigma_2\rangle.\tag{2}
\]

The surface pairings exist by the smooth-wall trace bound. They may equivalently be written with the full modified-Helmholtz kernel. No positivity of a density q_j, or separate pointwise source correlation, is asserted.

### Actual nested consequence

For strict nesting h is exactly U_- on A=D_+ minus closure(D_-), zero elsewhere. This is the original inner field; the zero interior branch of the outer source is not used. Both actual complete zero walls make h|A an H_0^1 Dirichlet eigenfunction, so ||grad h||^2=k^2||h||^2. Equation (1) becomes

\[
\mathcal E_a=(k^2+a)
 \big[(k^2+a)\langle h,R_a h\rangle-\|h\|_2^2\big]>0.\tag{3}
\]

This sign is compatible with resonance. Normalize |hhat|^2 dx to a probability measure. Its t-mean is k^2, and strict convexity of 1/(t+a), or the proved positive remainder itself, gives

\[
\langle h,R_a h\rangle>\|h\|_2^2/(k^2+a).\tag{4}
\]

Equality would require Fourier support on one circle and hence h=0. Thus a hoped-for opposite inequality is not supplied by Dirichlet resonance; it would contradict every nonzero compact Dirichlet eigenfunction. This is a method test, not a physical counterexample pair.

### X2: the hidden cross term remains

Use the genuine comparison sets Omega_j=G_j minus closure(E), and v_j=U_j there and zero elsewhere. The H_0^1 construction is reconstructed in the main derivation. Then h=v_1-v_2 and each v_j has Dirichlet energy k^2 times its squared L^2 norm. Their overlap is the union H of bounded common-fluid components. Define the convergent full-volume correlation

\[
\mathcal C_H=\operatorname{Re}\int_H
 (\nabla U_1\cdot\nabla\overline{U_2}-k^2U_1\overline{U_2}).
\]

No assertion U_1=U_2 on H is made. Expanding the norms gives

\[
\|\nabla h\|_2^2-k^2\|h\|_2^2=-2\mathcal C_H,
\]

and therefore

\[
\mathcal E_a=-(k^2+a)\|h\|_2^2-2\mathcal C_H
 +(k^2+a)^2\langle h,R_a h\rangle>0\quad(h\ne0).\tag{5}
\]

The hidden term cannot be discarded by testing the two Dirichlet equations against each other: v_2 need not belong to H_0^1(Omega_1), nor vice versa. No boundary regularity of H or finite hidden-component count is imposed.

### Fixed-plane test and exact failure

For every entire Helmholtz test v, compactness gives <sigma,bar v>=0 in the bilinear distribution convention. In particular the original p gives integral exp(-ikd.x) sigma=0. This remains true for R_a sigma: its exponential decay and (-Delta+a)bar p=(k^2+a)bar p give integral bar p R_a sigma=0. These are scalar linear tests; they do not set the quadratic expression (1) to zero.

The original plane actually enters through the same physical source realization W_j=p-S_jq_j, the cancellation of that same incident field in h, and the displayed original-plane test. Its stronger special content has NOT been used to force an incompatible bound on (2). The second true wall enters (2) in full and enters the nested energy identity in (3). No S, mu, source endpoint, deck integer or logarithmic branch has been altered; this is a physical-plane computation with the complete original distributional source.

First unsupported closure: equal fixed-frequency data => E_a<=0 (or E_a=0). Equations (3)-(5) instead retain positive/off-shell compact-field information. This is NOT an additional source exclusion or a renamed radiation matrix.

Next executable calculation: any proposed fixed-source estimate for the cross-wall pairing in (2) must be inserted into the COMPLETE right side, then tested against (3) and (5). An inequality forcing E_a<=0 would close this route; no such inequality is proved here. Repeating on-shell moments cannot supply it.

### Dependencies and reproduction

Original problem/source interface; R008 C comparison-domain construction (author-only, rebuilt in the main derivation); Fourier transform, Parseval and the displayed scalar polynomial division. No external paper theorem is imported. The output is an analytic derivation, not a numerical certificate. Reproduce the multiplier division, expand v_1-v_2 keeping C_H, and check the original-plane test independently from the Hermitian quadratic pairing.



## Part 3


AUTHOR_DERIVATION; grade D. RH_MODE=RETHLAS_ONLY. This is a second mechanism after the positive-resolvent route failed to close.

### 1. Candidate direct N2 mechanism and its precise burden

For the original hypothetical pair, equal complete far fields imply equality of the full entire complex-direction moments

\[
M_j(\beta)=\int_{\Gamma_j}e^{-ik\Theta(\beta)\cdot y}q_j(y)\,ds_y,
\qquad \Theta(\beta)=(\cos\beta,\sin\beta),\quad \beta\in\mathbb C.\tag{1}
\]

The extension follows by the identity theorem in beta from all real observations; it introduces no additional physical incident field. All actual densities remain those of the same original unit p. For beta=beta_0+i s, s>0,

\[
-ik\Theta(\beta)=\tau\omega-i\sqrt{k^2+\tau^2}\,e,
\quad e=(\cos\beta_0,\sin\beta_0),\quad\omega=Je,
\quad\tau=k\sinh s.\tag{2}
\]

Thus the test solves the original homogeneous Helmholtz equation, and its real exponential grows towards omega. The easy upper bound is |M_j|<=||q_j||_(L1) exp(tau h_(D_j)(omega)), with h_D the physical support function. A direct nested exclusion would follow if this also had a matching lower exponential indicator on an exposed outer wall whose support lies beyond the inner wall. Such a lower bound is the first unproved step, not a consequence of (1).

We now test that proposed lower bound on a SINGLE genuine original scattering problem. No second obstacle is matched, no input is optimized, and this is NOT a counterexample to original CB2D or N2.

### 2. Actual disk, unchanged k,d and unit coefficient

Fix any a>0 and the legal sound-soft disk D=B_a(0), with the already fixed k>0 and d=(cos alpha,sin alpha). Put t=ka. The actual field is p+s with p=exp(ikr cos(theta-alpha)). Take angular Fourier coefficients of this existing physical solution. The exponential product gives

\[
p(r,\theta)=\sum_{n\in\mathbb Z}i^nJ_n(kr)e^{in(\theta-\alpha)}.
\]

Indeed, expand exp((ikr/2)e^(i(theta-alpha))) and exp((ikr/2)e^(-i(theta-alpha))) and collect each coefficient. With the principal outgoing H_n=H_n^(1), the radial ODE, outgoing condition on s alone, and the zero trace at r=a give

\[
U_n(r)=i^ne^{-in\alpha}
 \left[J_n(kr)-\frac{J_n(t)}{H_n(t)}H_n(kr)\right].\tag{3}
\]

There is no missing resonant denominator: for every real t>0,
J_n(t)Y_n'(t)-J_n'(t)Y_n(t)=2/(pi t), so J_n and Y_n cannot vanish together and H_n(t) is never zero. This includes every integer n and every original k; no nonresonance is assumed for an interior Dirichlet problem.

The material normal is +partial_r. Differentiating (3), with the Wronskian sign retained, gives the COMPLETE actual normal density

\[
q(\theta)=\sum_{n\in\mathbb Z}q_ne^{in\theta},\qquad
q_n=-\frac{2i}{\pi a}\frac{i^ne^{-in\alpha}}{H_n(t)}.\tag{4}
\]

This is not an arbitrary smooth density. In particular q_0=-2i/(pi a H_0(t)) is nonzero. Its coefficients are fixed by the original plane, the complete wall, and the outgoing exterior field.

### 3. Full source moment, including the second phase

Expanding the test exponential and integrating ALL modes in (4) gives

\[
M(\beta)=-4i\sum_{n\in\mathbb Z}
 \frac{J_n(t)}{H_n(t)}e^{in(\beta-\alpha)}.\tag{5}
\]

The original far-field convention is F=-M on real beta, so its factor is 4i. For the actual conjugate density, without falsely making the conjugate scattered field outgoing,

\[
M_{\bar q}(\beta)=4i\sum_{n\in\mathbb Z}
 (-1)^n\frac{J_n(t)}{\overline{H_n(t)}}e^{in(\beta-\alpha)}.\tag{6}
\]

The two phases are different. Their coefficient absolute values have the same bound below. Negative orders are all retained, with J_(-n)=(-1)^nJ_n and H_(-n)=(-1)^nH_n.

### 4. Factorial-square coefficient bound, proved at fixed t

For n>=0 use the defining entire series

\[
J_n(t)=\sum_{m\ge0}\frac{(-1)^m(t/2)^{n+2m}}{m!(n+m)!}.
\]

For fixed t, dividing by (t/2)^n/n! bounds the absolute tail after m=0 by exp(t^2/(4(n+1)))-1. Hence

\[
J_n(t)=\frac{(t/2)^n}{n!}(1+O_t(n^{-1})),\tag{7}
\]

and J_n is positive for all sufficiently large n. This uses fixed t and large order; it is not a large-argument Hankel asymptotic interchanged with an infinite angular sum.

The standard derivative identities C_n'=n C_n/t-C_(n+1), for C=J,Y, and the Wronskian imply

\[
J_{n+1}Y_n-J_nY_{n+1}=\frac2{\pi t},\qquad
\frac{Y_{n+1}}{J_{n+1}}-\frac{Y_n}{J_n}
 =-\frac2{\pi t J_nJ_{n+1}}.\tag{8}
\]

These identities also follow directly by differentiating the defining series/second solution. For completeness, Abel's identity makes t(J_nY_n'-J_n'Y_n) constant. J_0~1 and the defining logarithmic Y_0~(2/pi)log t fix its value at 2/pi. The recurrences, starting Y_1=-Y_0', give Y_n~-(n-1)!(2/t)^n/pi at zero and the same constant for every n. Thus the order cross-product and its sign are fixed by the original Hankel normalization, not by a free choice of a second solution.

Choose N so that J_n>0 for n>=N. Put b_n=1/(J_nJ_(n+1)). Formula (7) gives b_(n-1)/b_n=J_(n+1)/J_(n-1)=O_t(n^(-2)), eventually at most 1/2. Consequently the positive sum sum_(j=N)^(n-1)b_j is bounded above and below by fixed positive multiples of its last term. Iterating (8), and absorbing its fixed starting value, gives

\[
-\frac{C_t}{J_{n-1}(t)}\le Y_n(t)
 \le-\frac{c_t}{J_{n-1}(t)}<0
\]

for all sufficiently large n. Together with (7), this proves

\[
\left|\frac{J_n(t)}{H_n(t)}\right|
 \le C_t\frac{(t/2)^{2n}}{n!(n-1)!},\qquad n\ge1,\tag{9}
\]

after increasing C_t to cover the finitely many small orders. It also proves, for all sufficiently large n,

\[
c_t\frac{(t/2)^{2n}}{n!(n-1)!}
\le\operatorname{Im}\frac{J_n(t)}{H_n(t)}
\le C_t\frac{(t/2)^{2n}}{n!(n-1)!}.\tag{10}
\]

Indeed Im(J/H)=-JY/(J^2+Y^2), which is positive in this tail, and J/|Y| tends to zero. Bound (9) proves normal convergence of (5)-(6) on EVERY compact complex-beta set. No finite Fourier truncation is used.

### 5. The physical source does not have the physical-wall support indicator

Set x=(t/2)exp(s/2). From (5), (9), and the equal negative-order ratios,

\[
|M(\beta_0+is)|+|M_{\bar q}(\beta_0+is)|
 \le C_t(1+x)e^{2x}.\tag{11}
\]

To check the summation, sum n x^(2n)/(n!)^2 <= x exp(2x): expand exp(x)exp(x), keeping the terms with factorials (n-1)!n!. The factor exp(-ns) is no larger than exp(ns). Constants cover order zero. The bound is uniform in beta_0 and in the fixed real incident angle alpha.

Since tau=k sinh s, (11) gives the exact consequence

\[
\lim_{\tau\to\infty}\frac1\tau
 \log\big(1+|M(\beta_0+is)|+|M_{\bar q}(\beta_0+is)|\big)=0.\tag{12}
\]

But h_(B_a)(omega)=a>0 for every omega. Thus a universal assertion that the on-shell complex source moment has exponential indicator equal to the physical wall support is false even for the actual original unit-plane density on a smooth strictly convex analytic disk.

The failure is not due to vanishing of the source at the exposed point. Since q_0 is nonzero, q is nonzero at some theta_*; choose beta_0=theta_*-pi/2. That point is the unique exposed maximum in omega, has strictly positive curvature and nonzero actual q, yet (12) still holds. This changes only the mathematical test direction; d and p remain fixed.

This is a SINGLE original physical scattering instance that refutes the proposed general source-growth lemma. It is NOT an equal-data pair, an N2 counterexample, an X2 counterexample, or a replacement of either density in the original hypothetical pair. No auxiliary incident physical problem has been solved.

### 6. A sharper check: information survives at the square-root scale

For beta=alpha+i s all factors exp(-ns) are positive real. The finite small-order part of Re M grows at most as a fixed power of exp(s). By (10) the sufficiently large-order part is positive. Take n=floor(x), x=(t/2)exp(s/2). The integral comparison for log(n!) gives log(n!)=n log n-n+O(log n). Thus the single n-th term in that positive tail has logarithm 2x+O_t(log x). It eventually dominates every finite-order term. Bound (11) supplies the other inequality. Therefore

\[
\log|M(\alpha+i s)|=t e^{s/2}+O_t(s),\qquad
\lim_{\tau\to\infty}\frac{\log|M(\alpha+i s)|}{\sqrt\tau}
   =a\sqrt{2k}.\tag{13}
\]

So the calculation has not asserted that the source moments contain no geometric information. It identifies the wrong growth scale in the proposed support argument. No universal version of (13) for arbitrary smooth obstacles is asserted, and no circle-subclass uniqueness theorem is counted as R009 progress.

### 7. Dependencies, applicability and the first failed line

Basic definitions and normalization were checked against NIST DLMF: paper_id=NIST-DLMF-Ch10; theorem_id=equations 10.2.1-10.2.5, 10.5.2-10.5.3, 10.6.2 and 10.12.1; arXiv_id=not applicable. Applicable hypotheses here are integer order n, positive real t=ka, principal outgoing H^(1), and complex beta only in the entire exponential test. Complete statements used are displayed above: Bessel ODE, J series, Wronskian/cross-product, derivative recurrence, and the exponential generating expansion. The Wronskian proof follows Abel plus the normalization at zero; the factorial bound and growth estimate are derived above. No external uniqueness, inverse-scattering or spectral theorem is imported.

Primary links: https://dlmf.nist.gov/10.2 ; https://dlmf.nist.gov/10.5 ; https://dlmf.nist.gov/10.6 ; https://dlmf.nist.gov/10.12 . These are formula references, not a retrieved paper used without reading its proof. The local text snapshot records the exact equations and proof cross-check. Native theorem retrieval was attempted first and supplied no relevant theorem.

The first false line of this attempted mechanism is the physical-support lower bound described in section 1. Original fixed-plane source implementation does not repair it, as (4)-(12) demonstrate. Both phases were kept. The full H_n retains the logarithmic and regular Hankel content; no source cuts or endpoints were moved, and no deck/branch return was inferred from a real circle.

Next executable calculation if this mechanism is revived: formulate a SPECIFIC lower indicator on the actual pair that survives the disk test (12)-(13), and connect it to the two actual walls. Equality of (1) alone gives the same analytic function and cannot create that lower bound. A physical-support claim without such extra structure must be rejected.

Status for M, general N2, X2 and original CB2D: unchanged and unproved. This is D-level method falsification and exact source analysis, not I-level reduction of the remaining physical hypotheses.


## Scope, target map and first open arrow

| Task layer | Actual output | Remaining status |
|---|---|---|
| T | No complete general theorem | None claimed |
| S | No previously open actual mixed-collar class excluded | None claimed |
| I | No new hypothesis-reducing source incompatibility | None claimed |
| D | Exact positive-resolvent remainder with hidden cross energy; actual single-disk falsification of a complex-support lemma; square-root growth computation | Author calculations, independently unaudited |
| M | Same S and original disk angular mu remain fixed | UNPROVED |
| General N2 | Full annular physical field remains; resonance retained | UNPROVED |
| X2 | Two hidden-fluid fields and their cross term retained | UNPROVED |
| Original CB2D | Original complete problem and all quantifiers unchanged | UNPROVED |

The single first open arrow for this direct physical branch is:

**The complete original fixed unit-plane realization on the two actual full walls forces h=W_1-W_2=0.**

This is not a claim that arbitrary X2 is equivalent to the old M obligation. For the nested M route only, the older same-source/S/original-mu witness remains at its exact R005 C scope. The narrower R009 collar incompatibility is also unpaid.

The mechanism-specific failures are explicit in Parts II and III. The resolvent attack needs a new actual-source inequality for its full cross-wall pairing; the complex-growth attack cannot use physical support as its lower indicator, even with nonzero q at an exposed point. Neither a new positive kernel nor another equality of the common source transform is progress on the open arrow.

## Reproduction and review boundary

Read the original statement and the six input files, then the exact R008 C draft/addendum and MAIN005 adjudication. READ_LEDGER_001.json distinguishes 25 new full reads from five index/partial reads and verifies the seven used R008 files against input/R008_EXACT_INPUTS.json. No old full read is falsely claimed as a new read, and no nineteen-premise R005 audit is claimed.

For the proof: reconstruct the physical zero-extension source sign and the comparison H_0^1 space; divide the Fourier multiplier exactly and expand the hidden cross term; derive the actual disk q_n from the outgoing radial coefficient and its Wronskian; keep all signed orders; prove the fixed-t coefficient bound before extending the observation angle; then check the positive tail for the square-root asymptotic. These are analytic proofs, with no numerical certificate, finite-mode simulation or parameter optimization.

The NIST references specify elementary Bessel definitions/normalizations and identities. Their full used statements and their applicability are in Part III; no retrieved inverse-scattering paper theorem is used. Source retrieval is supporting evidence, not a proof of either target.

The native memory calls recorded here concern new R009 work only. The rejected R008 final memory append is still unrepaired. The original supported interface is the only persistence route used; no fallback, direct database write, alternate model or old-record retry occurred.

No later A/B exact draft was supplied in this C packet, so none is certified or purportedly challenged. A mature full branch would still require the outer coordinator's two fresh nonauthor full-chain reconstructions. This local CHECKPOINT does not end the outer R009 window and does not authorize or begin another round.

