# The plane-wave gauge maximum-principle route fails for an actual disk

R002 X2. RH_MODE=RETHLAS_ONLY. This is an exact diagnostic of a proposed intermediate global inequality. It is NOT a same-data obstacle pair and does not refute the original uniqueness target. Terminal verdict for the original X2 task: CHECKPOINT.

## 1. Proposed global mechanism and the exact result

For the ORIGINAL prescribed k>0 and direction d, let p=exp(ik d dot x), with coefficient exactly one. For any actual obstacle put
\[
 v_D=p^{-1}U_D,\qquad f_D=p^{-1}S_Dq_D=1-v_D.
\]
The facts that p never vanishes and has modulus one on physical space give
\[
 \Delta v_D+2ikd\cdot\nabla v_D=0\quad\hbox{in }G_D,
 \qquad v_D|_{\Gamma_D}=0,\qquad v_D=1+O(r^{-1/2}),
 \tag{1.1}
\]
and f_D=1 throughout D while f_D tends to zero at real infinity. This uses the actual fixed source, not an independently chosen boundary load.

A global inequality Re v_D>0 in G_D would exclude EVERY additional zero wall in the same fluid, and hence all exposed switching arcs. It would therefore cross a real unpaid step of X2 if true. No maximum principle for (1.1) was assumed.

The proposed inequality is false even for the actual circular obstacle
\[
 D=\{|x|<R\},\qquad R=2/k.
\]
At the boundary point x=R d the actual conormal derivative satisfies the rigorous enclosure
\[
 -0.045054
 <
 \operatorname{Re}\frac{q_D(Rd)}{k\,p(Rd)}
 <
 -0.043829 .
 \tag{1.2}
\]
Both displayed decimal endpoints are rational numbers and safely enclose the stronger exact rational interval in raw/gauge_disk_certificate.json.

Since v_D is smooth to this original smooth wall and v_D(Rd)=0,
\[
 \operatorname{Re}v_D((R+t)d)
 =t\,\operatorname{Re}\frac{q_D(Rd)}{p(Rd)}+o(t)<0
 \quad(0<t<\epsilon).
 \tag{1.3}
\]
Thus Re f_D>1 immediately outside that point. The unit-plane-wave gauge does not supply the desired real maximum principle.

This conclusion holds for every preselected k and d after choosing the admissible radius 2/k and rotating coordinates. It does not claim that U_D itself has another zero curve. In particular it does not assert a counterexample to uniqueness.

## 2. Full actual circular source, with every signed mode retained

Rotate so that d=(1,0); then p=exp(ikr cos theta). The Jacobi-Anger series and the unique outgoing disk solution give
\[
 U_D(r,\theta)=\sum_{m\in\mathbb Z}i^m
 \left[J_m(kr)-\frac{J_m(kR)}{H_m^{(1)}(kR)}
 H_m^{(1)}(kr)\right]e^{im\theta}.
 \tag{2.1}
\]
It has the original unit incident wave, vanishes on the full circle, and only the second term is outgoing. The source density is
\[
 q_D(R,\theta)
 =-\frac{2i}{\pi R}
   \sum_{m\in\mathbb Z}\frac{i^m e^{im\theta}}{H_m^{(1)}(kR)}.
 \tag{2.2}
\]
Indeed the Wronskian is
    J_m(x) H_m'(x)-J_m'(x) H_m(x)=2i/(pi x).
Its x dependence follows directly from the Bessel ODE, and its constant follows from the defining small-x J_m,Y_m series (or, for m=0, J_0=1+O(x^2) and Y_0'~2/(pi x)); the adjacent-order recurrences preserve the same constant. Differentiating (2.1) therefore gives exactly (2.2), including its sign.

At x=kR=2, using H_-m=(-1)^m H_m, the signed series pairs as
\[
 S=\frac1{H_0^{(1)}(2)}
   +2\sum_{m=1}^{\infty}\frac{i^m}{H_m^{(1)}(2)}.
\]
Consequently
\[
 \frac{q_D(Rd)}{k p(Rd)}
 =-\frac{i}{\pi}e^{-2i}S,\qquad
 \operatorname{Re}\frac{q_D(Rd)}{k p(Rd)}
 =\frac1\pi\operatorname{Im}(e^{-2i}S).
 \tag{2.3}
\]
There is no unspecified plane-wave amplitude or arbitrary source normalization in this formula.

The computations use all modes m in Z. The finite partial sum below is only one part of a proved enclosure of (2.3), with an explicit infinite remainder.

## 3. Exact defining series used in the certificate

At argument 2,
\[
 J_n(2)=\sum_{\ell=0}^{\infty}
       \frac{(-1)^\ell}{\ell!(\ell+n)!}.
 \tag{3.1}
\]
Let H_\ell=sum_{j=1}^\ell 1/j. The logarithmic Bessel series already used in ACTUAL_SOURCE_HARDY_SPLIT_001.md gives
\[
 Y_0(2)=\frac2\pi\left[
    \gamma J_0(2)+
    \sum_{\ell=1}^{\infty}
     \frac{(-1)^{\ell+1}H_\ell}{(\ell!)^2}\right],
 \tag{3.2}
\]
\[
 Y_1(2)=\frac2\pi\left[
    \gamma J_1(2)-\frac12J_0(2)-
    \sum_{\ell=1}^{\infty}
     \frac{(-1)^{\ell+1}\ell H_\ell}{(\ell!)^2}\right].
 \tag{3.3}
\]
Equation (3.3) is minus the derivative of the full Y_0(x) series at x=2, using J_0'=-J_1. Higher orders are computed by the exact recurrence
\[
 Y_{n+1}(2)=nY_n(2)-Y_{n-1}(2).
 \tag{3.4}
\]
The displayed logarithmic series follows by the Frobenius construction for the second Bessel solution with the normalization of H_0^(1) already fixed in the problem. Substitution gives the harmonic numbers, and the constant term is the usual gamma+log(x/2). No unnormalized second solution is substituted.

For (3.1) the code sums through ell=32 and encloses the alternating remainder by the absolute value of the next term. The two harmonic-number series are summed through ell=32 and bounded by twice the first omitted absolute term. This is valid because the successive absolute-term ratios are at most 4/(ell+1)^2 once ell>=32, hence below 1/2. All harmonic numbers in this calculation are enclosed by directed rational arithmetic.

## 4. All transcendental constants are enclosed by rational series

No floating-point value of pi, gamma, sin(2), or cos(2) enters the certificate.

Pi is enclosed using
\[
 \pi=16\arctan(1/5)-4\arctan(1/239),
 \qquad
 \arctan t=\sum_{j=0}^{M-1}\frac{(-1)^j t^{2j+1}}{2j+1}
             +\hbox{remainder}.
\]
The alternating remainder is bounded by its first omitted term. The identity itself follows by the tangent addition formula:
    tan(4 arctan(1/5))=120/119,
    tan(4 arctan(1/5)-arctan(1/239))=1,
with the angle in (0,pi/2), so it equals pi/4. The code uses M=60 and 20 respectively.

For gamma use the elementary bounds, with N=4096,
\[
 H_N-\log N-\frac1N<\gamma<H_N-\log N.
 \tag{4.1}
\]
To verify them, the positive error H_N-log N-gamma is the sum over m>=N of
    log(1+1/m)-1/(m+1),
which is less than the telescoping sum of 1/m-1/(m+1), namely 1/N. This proves the stated bounds without an asymptotic approximation.

Here log N=12 log 2, and
\[
 \log2=2\sum_{j=0}^{M-1}\frac1{(2j+1)3^{2j+1}}+\tau_M,
 \quad
 0<\tau_M\le
 \frac9{4(2M+1)3^{2M+1}}.
\]
The code uses M=64. Sine and cosine at 2 are enclosed by their Taylor series through j=40 plus the first omitted absolute term. These tails are on their decreasing portions.

The intentionally loose gamma interval is sufficient for the strict negative sign; no apparent floating-point precision is used as a substitute for an enclosure.

## 5. Uniform bound for the complete omitted Hankel tail

Write a_n=-Y_n(2). The certificate proves the interval-separated base inequalities
\[
 0<a_1<a_2.
\]
By (3.4),
\[
 a_{n+1}=n a_n-a_{n-1}\ge(n-1)a_n\quad(n\ge2),
\]
and induction gives positive nondecreasing a_n for all n>=1. Therefore
\[
 \left|\frac1{H_n^{(1)}(2)}\right|
 \le\frac1{|Y_n(2)|}=\frac1{a_n}.
\]
For a cutoff N>=2 this implies
\[
 \sum_{n>N}\frac1{a_n}
 \le\frac{N}{(N-1)^2 a_N}.
\]
Indeed the first term is at most 1/((N-1)a_N), and each subsequent ratio is at most 1/N.

The contribution of ALL omitted positive and negative modes in (2.3) thus has absolute value at most
\[
 \frac2\pi\frac{N}{(N-1)^2 a_N}.
 \tag{5.1}
\]
The calculation uses N=12 and an outward-rounded LOWER bound for a_12. It returns
    tail < 0.000000004536853.
This also proves absolute convergence of the paired source series needed in (2.2)-(2.3).

## 6. Directed rational arithmetic and actual output

The standalone source is code/gauge_disk_certificate.cjs. It uses JavaScript BigInt integers and represents every interval endpoint as an integer multiple of 10^-60. Addition and subtraction are exact on this lattice. Every multiplication and division rounds its lower endpoint down and upper endpoint up, using explicitly implemented signed integer floor and ceiling. Denominator intervals are checked not to contain zero. All finite calculations therefore enclose their exact real values.

No numerical package, floating-point special function, randomized computation, or external executable is required apart from Node running the displayed integer program. The code's floating-free core uses BigInt throughout; the small integer loop counters only choose exact factorial/series indices.

The actual run produced:

- a_1 in (0.1069876,0.1070773);
- a_2 in (0.6173458,0.6174704);
- a_12 in (13916222.50,13925691.46);
- finite partial value in (-0.045053199,-0.043829732);
- full value in
  (-0.045053202761,-0.043829728231).

The complete decimal rational endpoints and the exact setup are in raw/gauge_disk_certificate.json. The program exits unsuccessfully unless the base recurrence inequalities, positive a_12 lower bound, and strict negative final upper bound are all certified.

Initial floating-point exploration is retained separately in raw/gauge_scout_*.json and code/gauge_scout.cjs. It is only a locator for the fixed disk test and is not evidence for (1.2). No physical same-data pair was optimized or claimed.

## 7. Where the proposed global proof fails

The exact gauge equation (1.1) has an imaginary first-order drift. Its real part is coupled to the imaginary part:
\[
 \Delta \operatorname{Re}v_D
       -2k d\cdot\nabla\operatorname{Im}v_D=0.
\]
The discarded coupling has no favorable sign. The actual disk certificate proves this is a real obstruction, not merely an absent proof of a maximum principle.

A weaker integrated consequence was also considered. If Re v_D>=0 held in G_D, its outward boundary derivative would satisfy Re(q_D/p)>=0, and the original source formula would imply
\[
 \operatorname{Re}F_D(d)
   =-\int_{\Gamma_D}\operatorname{Re}(q_D/p)\,ds\le0.
\]
Floating-point disk checks did not violate this integrated sign. That did not justify the pointwise inequality: (1.2) directly disproves the boundary sign at one actual point while its integral may still have the other sign.

The proposed positivity-to-graph-exclusion route is therefore stopped. The weaker assertion that U_D cannot have a second complete zero wall has NOT been proved or disproved by this calculation.

The first open arrow for complete X2 remains: the actual coefficient-one fixed-plane-wave envelope source cannot belong simultaneously to both complete conormal ranges on complementary exposed arcs. The compact source, every resonant kernel, and all hidden moving primitives remain retained in the source/cocycle drafts.

## 8. Search, reproduction, and scope

Native theorem search for this gauge/global-inequality subgoal is saved as raw/search_012.json; the returned physical-optics and unrelated source expansions are not imported. The exact circular series, Wronskian normalization, elementary rational-series bounds, and the complete Hankel tail are displayed above.

Run from the authorized workspace:
    node results/cb2d/CB2D-R001-20261016/lanes/X2/code/gauge_disk_certificate.cjs results/cb2d/CB2D-R001-20261016/lanes/X2/raw/gauge_disk_certificate.json

Inspect the emitted rational intervals and the sign assertions; reconstruct (2.2) before interpreting the output. All source files and raw output are included in CHECKSUMS.sha256. The final sign follows from exact integer arithmetic plus the proved infinite tail, not from a small residual.

This is an author-side exact diagnostic, not an independent whole-problem verification. No whole-problem verifier was called. Original target NOT_COVERED. Terminal verdict: CHECKPOINT.

