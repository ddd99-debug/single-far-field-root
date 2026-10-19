# R009 C — complex source support test using the original plane on a disk

AUTHOR_DERIVATION; grade D. RH_MODE=RETHLAS_ONLY. This is a second mechanism after the positive-resolvent route failed to close.

## 1. Candidate direct N2 mechanism and its precise burden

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

## 2. Actual disk, unchanged k,d and unit coefficient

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

## 3. Full source moment, including the second phase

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

## 4. Factorial-square coefficient bound, proved at fixed t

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

## 5. The physical source does not have the physical-wall support indicator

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

## 6. A sharper check: information survives at the square-root scale

For beta=alpha+i s all factors exp(-ns) are positive real. The finite small-order part of Re M grows at most as a fixed power of exp(s). By (10) the sufficiently large-order part is positive. Take n=floor(x), x=(t/2)exp(s/2). The integral comparison for log(n!) gives log(n!)=n log n-n+O(log n). Thus the single n-th term in that positive tail has logarithm 2x+O_t(log x). It eventually dominates every finite-order term. Bound (11) supplies the other inequality. Therefore

\[
\log|M(\alpha+i s)|=t e^{s/2}+O_t(s),\qquad
\lim_{\tau\to\infty}\frac{\log|M(\alpha+i s)|}{\sqrt\tau}
   =a\sqrt{2k}.\tag{13}
\]

So the calculation has not asserted that the source moments contain no geometric information. It identifies the wrong growth scale in the proposed support argument. No universal version of (13) for arbitrary smooth obstacles is asserted, and no circle-subclass uniqueness theorem is counted as R009 progress.

## 7. Dependencies, applicability and the first failed line

Basic definitions and normalization were checked against NIST DLMF: paper_id=NIST-DLMF-Ch10; theorem_id=equations 10.2.1-10.2.5, 10.5.2-10.5.3, 10.6.2 and 10.12.1; arXiv_id=not applicable. Applicable hypotheses here are integer order n, positive real t=ka, principal outgoing H^(1), and complex beta only in the entire exponential test. Complete statements used are displayed above: Bessel ODE, J series, Wronskian/cross-product, derivative recurrence, and the exponential generating expansion. The Wronskian proof follows Abel plus the normalization at zero; the factorial bound and growth estimate are derived above. No external uniqueness, inverse-scattering or spectral theorem is imported.

Primary links: https://dlmf.nist.gov/10.2 ; https://dlmf.nist.gov/10.5 ; https://dlmf.nist.gov/10.6 ; https://dlmf.nist.gov/10.12 . These are formula references, not a retrieved paper used without reading its proof. The local text snapshot records the exact equations and proof cross-check. Native theorem retrieval was attempted first and supplied no relevant theorem.

The first false line of this attempted mechanism is the physical-support lower bound described in section 1. Original fixed-plane source implementation does not repair it, as (4)-(12) demonstrate. Both phases were kept. The full H_n retains the logarithmic and regular Hankel content; no source cuts or endpoints were moved, and no deck/branch return was inferred from a real circle.

Next executable calculation if this mechanism is revived: formulate a SPECIFIC lower indicator on the actual pair that survives the disk test (12)-(13), and connect it to the two actual walls. Equality of (1) alone gives the same analytic function and cannot create that lower bound. A physical-support claim without such extra structure must be rejected.

Status for M, general N2, X2 and original CB2D: unchanged and unproved. This is D-level method falsification and exact source analysis, not I-level reduction of the remaining physical hypotheses.
