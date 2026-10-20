# R015 MAIN001 — an actual nonlinear phase identity and a full-response finite step

2026-10-20 UTC. **CHECKPOINT; D.** Original main
01a142a8-a0ec-7a13-bc4a-d08725f2f8cf; original problem
cb2d/CB2D-R001-20261016. RH_MODE=RETHLAS_ONLY,
TERMINAL_DUAL_TRACK; requested gpt-6-astra/ultra, backend weights UNKNOWN.
The activation and hard end are the unchanged R015 binding,
CB2D-R015-20261020T191423Z-96ce6c64 and 2026-10-21T01:14:23Z.

This first-stage work computes two different interfaces. The first
is an exact nonlinear, actual-source phase reduction for nested
materials, including its singular behavior at a hypothetical root.
Its integrated content is an old flux identity, not a new exclusion.
The second computes a finite geometry change and the complete new
original-plane far field, with an outward integer-interval enclosure
and a same-output-norm inexact-step bound. The residual really
decreases while the two legal walls remain separated. An exact
translation invariant also proves that this particular continuation
cannot converge to equal data. No certified continuable near-root
or new original configuration exclusion is claimed.

## 1. Original objects, dependencies and evidence

The original \(k>0,d\in S^1\) are fixed before choosing any materials;
\(p=e^{ikd\cdot x}\) has coefficient one. Every endpoint used below
is the bounded interior of a complete embedded \(C^\infty\) Jordan
wall, with connected exterior. Only scattered fields are outgoing.
No actual density is varied independently of its original material
and p. Both phases and all Hankel modes, regular/logarithmic terms,
normal zeros and resonance spaces are retained.

Read completely in this stage: the original problem, current human
task/assessment/binding/clock/source map, and R014 REPORT,
REVIEW_SCOPE, PROOF_INVENTORY and CONTROL_STOP. Those last documents
describe the ended round, not current control state. Carrying proof
reads are R014 C001 §§1–2 and §9; R014 C002 §4.1; R014 R002 §4;
R013 MAIN002 §9; and the complete R001 FULL_SOURCE. Their precise
line ranges and hashes are in READ_LEDGER_001.json. Other sections
were indexed only, not represented as newly read.

The explicit J/Y series and Wronskian in C002 §4.1 are used below,
but none of its tiny-radius inverse or remainder estimates is
imported at radii 1 and 2. New bounds are proved here. MAIN005's
nonlinear inverse-phase/high-band claims are **not dependencies**;
its earlier author status is unchanged. No 2/6 certificate is rerun.
No external paper theorem, unpublished reviewer report, current
P/C draft, or full-DtN measurement is imported.

The direct-proving and construct-counterexamples skills are used
for screening and stress testing only. Current user instructions
replace their memory/API persistence provisions with these visible
fixed files. No refused operation is retried.

## 2. First attack: exact nonlinear phase reduction on actual nested walls

Let \(\overline D\subset D_\Sigma\), with a positive wall separation.
Write \(U=U_D\), \(U_+=U_{D_\Sigma}\), their actual sources
\(q_-,q_+\), and on \(\Sigma=\partial D_\Sigma\)
\[
 T=U|_\Sigma,\qquad b=\partial_{\nu_\Sigma}U|_\Sigma,\qquad
 r=F_D-F_{D_\Sigma}.
\]
The exterior difference \(w=U-U_+\) is outgoing on \(G_\Sigma\).
With the exact exterior trace-to-far-field map \(\mathcal B_\Sigma\)
and outgoing DtN \(\Lambda_\Sigma\),
\[
 w|_\Sigma=T,\quad r=\mathcal B_\Sigma T,\quad
 q_+=b-\Lambda_\Sigma T.                                  \tag{2.1}
\]
These are actual fields; \(U_+\) is not continued into the annulus.
The operators are mathematical outgoing solution operators, not
additional measured columns.

The annulus \(D_\Sigma\setminus\overline D\) has outward normal
\(-\nu_D\) at its inner wall and \(+\nu_\Sigma\) at its outer wall.
Green's identity for U gives
\(\Im\int_\Sigma\bar T b\,ds=0\), since U vanishes on the
complete inner wall and the volume energy is real. For outgoing w,
the original two-dimensional normalization gives
\[
 \Im\int_\Sigma\bar T\Lambda_\Sigma T\,ds
       =\frac1{8\pi}\|r\|^2_{L^2(d\theta)}.
\]
Indeed the outer flux is \(k\) times the squared coefficient
\(1/(8\pi k)\), with all angular directions retained. Consequently
\[
 \boxed{\quad
 \Theta(D,\Sigma):=\int_\Sigma\Im(\bar Tq_+)\,ds
       =-\frac1{8\pi}\|F_D-F_{D_\Sigma}\|^2_{L^2(d\theta)}.
 \quad}                                                   \tag{2.2}
\]

This proves the exact nonlinear equivalence
\[
 \Theta=0\ \Longleftrightarrow\ r=0\
 \Longleftrightarrow\ T=0.                                \tag{2.3}
\]
The middle-to-last implication uses outgoing uniqueness for w;
on a circle beyond the materials it follows mode by mode from the
outgoing Hankel expansion, followed by interior unique continuation.
No annular resolvent or nonresonance is used. In particular the
pointwise single-real equation \(\Im(\bar Tq_+)=0\) suffices for
the full complex zero trace, even where \(q_+=0\); no division
by q occurs. Conversely a root clearly satisfies it.
An actual complete zero trace then has the original physical
closure in R013 §9: restriction of U to \(G_\Sigma\) is exactly
the original \(p+s\) field of the outer material. This is conditional
closure, not construction of such a trace.

### 2.1 Full moving-source derivative

For normal velocities h on the inner wall and g on the outer
wall, let \(A h=W_h|_\Sigma\), where \(W_h\) is outgoing with
whole inner trace \(-h q_-\). In a normal parametrization,
\[
 \dot T=Ah+gb,\qquad
 \dot q_+=-\Lambda_\Sigma(gq_+)-\kappa_\Sigma gq_+,\qquad
 \dot{ds}=\kappa_\Sigma g\,ds.                            \tag{2.4}
\]
Here curvature is \(\operatorname{div}_\Sigma\nu_\Sigma\), positive
on a circle. Differentiating the zero outer-wall trace gives
the Eulerian trace \(-gq_+\); the PDE on that zero wall gives
\(U_{+,\nu\nu}=-\kappa_\Sigma q_+\). The tangential-gradient term
in differentiating the normal is zero because the complete
Dirichlet trace is zero. For a different parametrization its
tangential trace transport must instead be retained.

Thus curvature from source transport cancels the measure term,
but the outgoing term does not disappear:
\[
 \dot\Theta=
 \Im\int_\Sigma\left[
       \overline{Ah+gb}\,q_+
       -\bar T\Lambda_\Sigma(gq_+)\right]ds
 =-\frac1{4\pi}\Re(\dot r,r)_{L^2(d\theta)}.              \tag{2.5}
\]
Replacing b by \(q_+\), or holding \(q_+\) fixed off a root,
would change this formula. It retains precisely the
\(\Lambda_\Sigma T\) source correction.

For completeness, these differentiations are legitimate along
small smooth shape paths: cut the exterior at a fixed circle,
impose its complete outgoing DtN on \(s=U-p\), and pull back a
normal collar diffeomorphism that is identity near that circle.
Its Jacobian coefficients are C2 in a sufficiently strong
finite-smoothness chart. A Gårding shift and compact H1-to-L2
inclusion give a Fredholm form. Its kernel is zero by the positive
imaginary outgoing DtN flux and zero Cauchy data on the outer
circle. The local inverse follows by a norm Neumann series.
This is C001 §9's argument; smooth interior wall collars replace
its circular inner collar without changing the outer-circle
kernel argument. Local boundary regularity yields (2.4).
All endpoint materials considered here remain \(C^\infty\);
the finite-smoothness chart is only an analysis space. No bound
uniform over arbitrary geometries is asserted.

### 2.2 Why an apparently simpler nonlinear equation has not solved feasibility

At a hypothetical root, hold D fixed and move only the outer wall.
The pointwise phase equation has zero first derivative:
\[
 \frac{d}{dt}\Im(\bar Tq_+)\big|_{0}
       =\Im(g|q_+|^2)=0.
\]
Its integrated second derivative, however, is
\[
 \Theta''(0)
       =-\frac1{4\pi}\|\mathcal B_\Sigma(gq_+)\|^2_{L^2(d\theta)}
       <0\quad(g\ne0,\ g\hbox{ real smooth}).              \tag{2.6}
\]
The strictness keeps normal zeros. If \(gq_+\equiv0\) with g
nonzero, q vanishes on an open wall arc. Zero value and normal
trace let U extend by zero across that arc as a distributional
homogeneous Helmholtz solution. Local analyticity and connected
exterior continuation force U to vanish, contradicting the
coefficient-one incident plane and decaying scattered field.
Thus \(gq_+\not\equiv0\), and outgoing uniqueness makes its
far field nonzero. There is no uniform coercivity in a strong
shape norm: high-mode outgoing attenuation remains.

The reduction is root-equivalent, but its linearization loses
outer real directions. Equation (2.2) is exactly a negative
squared physical residual, not an independent inequality against
which positivity can be opposed. Equations (2.1) and the Green
steps are reused from R014 R002 §4; (2.4)–(2.6) are the present
nonlinear bookkeeping/conditioning calculation. I do not register
them as a new original configuration exclusion. This is the
first method's precise obstruction.

## 3. Different input: exact finite translation with the original response

The second attack uses a real finite geometry transformation whose
complete nonlinear response is known, avoiding inverse phase
continuation. Normalize \(y=kO^Tx,\ Oe_1=d\).
For any actual material D and real translation vector a,
\[
 U_{D+a}(y)=e^{ia_1}U_D(y-a),\quad
 q_{D+a}(y+a)=e^{ia_1}q_D(y),\quad
 F_{D+a}(\theta)=e^{i(e_1-\theta)\cdot a}F_D(\theta).       \tag{3.1}
\]
The incident part is exactly
\(e^{ia_1}e^{i(y_1-a_1)}=e^{iy_1}\), not a new illumination.
The scattered part remains outgoing. Alternatively substituting
the transported actual q into the full source integral gives
the last formula. Hence (3.1) recomputes the actual new response
exactly, with no freely chosen density.

Take ONE explicit pair, the disks of radii 1 and 2, initially
concentric. These are not new linear inverse seeds or a radius
scan. They provide an exactly soluble nonlinear response test.
Keep the radius-1 disk fixed and translate the radius-2 disk
by \(t e_1\). Let \(A=F_1,\ B=F_2,\ w(\theta)=1-\cos\theta\),
and use \(d\nu=d\theta/(2\pi)\). Then
\[
 \mathcal R(t)=A-e^{itw}B,\qquad
 J(t)=\|\mathcal R(t)\|^2_{L^2(\nu)},                    \tag{3.2}
\]
\[
 Z=\int wA\bar B\,d\nu,\quad J'(0)=-2\Im Z,\quad
 |J''(t)|\le8\|A\|_2\|B\|_2.                            \tag{3.3}
\]
These follow by differentiation of an everywhere convergent
exponential multiplier, not a truncated angular solve.

For a finite t the inexact linear residual and the exact remainder
in this SAME output norm are
\[
 e_t=A-B-itwB,\qquad
 N_t=-(e^{itw}-1-itw)B,
\]
\[
 \|N_t\|_2\le2t^2\|B\|_2,\qquad
 \|e_t\|_2^2=J(0)+tJ'(0)+t^2\|wB\|_2^2.                 \tag{3.4}
\]
The scalar Taylor remainder is bounded by \(t^2w^2/2\), since
the intermediate real phase has modulus one. No change of norm
or unbounded coefficient inverse appears.

## 4. Complete source calculation at the actual finite step

The full actual disk field is C001 (2.1), and its far-field
Fourier coefficients in the original normalization are
\[
 a_n=4i\frac{J_n(1)}{H_n^{(1)}(1)},\qquad
 b_n=4i\frac{J_n(2)}{H_n^{(1)}(2)},\qquad n\in\mathbb Z. \tag{4.1}
\]
For example this follows directly from its outgoing coefficient
\(-i^nJ_n(r)/H_n(r)\) and the factor \(-4i(-i)^n\).
The fields are even in angle but complex, and neither phase is
discarded. In particular
\[
 Z=\sum_n\left[a_n-\frac{a_{n-1}+a_{n+1}}2\right]\bar b_n. \tag{4.2}
\]
For a finite translation the complete cross term is
\[
 C(t)=\int A\bar B e^{-itw}\,d\nu
 =e^{-it}\sum_{n,m\in\mathbb Z}
       a_n\bar b_m\,i^{m-n}J_{m-n}(t),\qquad
 J(t)=\|A\|^2+\|B\|^2-2\Re C(t).                         \tag{4.3}
\]
The Jacobi–Anger formula here follows by multiplying the two
absolutely convergent exponential power series. Negative-index
terms obey \(i^{-j}J_{-j}(t)=i^jJ_j(t)\).
This is a whole-function evaluation, not point sampling.

### 4.1 Exact arithmetic and all omitted tails

TRANSLATION_CERTIFICATE_001.cjs uses only BigInt integer
operations for bounds, at scale \(10^{60}\), with outward floor
and ceiling at every operation. Complex division uses
\[
 4iJ/(J+iY)=4JY/(J^2+Y^2)+i\,4J^2/(J^2+Y^2).
\]
Intervals prove each denominator positive.

The explicit full integer-order series read in C002 §4.1 are
\[
 J_n(x)=\sum_{j\ge0}
       \frac{(-1)^j(x/2)^{n+2j}}{j!(n+j)!},
\]
\[
 Y_n(x)=\frac2\pi(\log(x/2)+\gamma)J_n(x)
 -\frac{(x/2)^{-n}}\pi
      \sum_{j=0}^{n-1}\frac{(n-j-1)!}{j!}(x^2/4)^j
 -\frac1\pi\sum_{j\ge0}
      (H_j+H_{n+j})\frac{(-1)^j(x/2)^{n+2j}}{j!(n+j)!}.  \tag{4.4}
\]
The finite sum is empty for n=0 and \(H_0=0\).
Thus neither the regular/logarithmic part nor the Y part is
removed. These formulas are the explicit identities in DLMF
10.2.2 and 10.8.1–2 as supplied in the fully read source.
No external inverse or convergence theorem is used.

For each finite n the series retain j=0,…,49. If \(t_j\)
is the positive unsigned J term and
\(\rho=(x^2/4)/(51(n+51))\), the remaining J sum is at most
\(t_{50}/(1-\rho)\). The harmonic-weighted remainder is at
most \((H_{50}+H_{n+50})t_{50}/(1-2\rho)\):
its harmonic multiplier grows by less than a factor two at
each subsequent index. These bounds apply also to (4.3)'s
small-argument Bessel factors.

The constants are independently enclosed by elementary series:
Machin's \(16\arctan(1/5)-4\arctan(1/239)\), 100 alternating
terms; \(\log2=2\sum_{j\ge0}3^{-(2j+1)}/(2j+1)\), 100
terms and its geometric tail; and
\[
 H_M-\log M-\frac1M<\gamma<H_M-\log M,\qquad M=32768.
\]
The last follows by upper/lower integral rectangles for
\(\sum_{j=M+1}^N1/j\) and \(N\to\infty\); \(\log M=15\log2\).
The intentionally coarse gamma interval is sufficient.

For the complete source tail, for r=1 or 2 and n≥4,
\[
 |J_n(r)|\le3(r/2)^n/n!,\quad
 |Y_n(r)|\ge\frac{(n-1)!}{2\pi}(2/r)^n,\quad
 |F_{r,n}|\le\frac{96}{n!(n-1)!}.                        \tag{4.5}
\]
Here the unsigned J sum is bounded by \(e^{1/(n+1)}<3\).
The regular/logarithmic Y terms relative to its leading
negative-power term have absolute value at most
\((3n+18)/[n!(n-1)!]<1/2\); use
\(|\log(r/2)+\gamma|<2\), \(H_j+H_{n+j}\le n+2j\),
and the first moment of the exponential majorant.
Every finite negative-power term has the same sign.
This proves the lower bound in (4.5), rather than assuming
that the finite part dominates.

With N=20 and \(n_0=21\), both Fourier signs give
\[
 \|F_r-(F_r)_{\le20}\|_{\ell^1}
 \le\tau:=
 \frac{192}{21!\,20!}
 \left(1-\frac1{21\cdot22}\right)^{-1}
 <1.54801\,10^{-36}.                                    \tag{4.6}
\]
Since \(|F_{r,n}|\le4\) for every real r, the retained L2
norms are bounded by the retained \(\ell^1\) bound
\(B_0=4(2N+1)\). The error of either cross pairing with a
unit-modulus multiplier is at most
\(2B_0\tau+\tau^2\). The weight w in (4.2) costs at most
another factor two. Parseval pays the norm-square tails
by \(\tau^2\). These are exactly the separate inflations
used in the program. Thus all unretained original source
orders and all translation-generated output orders are paid.

### 4.2 Actual output, same-norm step, and geometry

The exact program ran successfully, with its real public return
saved in TRANSLATION_EXEC_RETURN_001.json. It encloses
\[
\begin{array}{rl}
 \|A\|^2&\in(23.65215,23.65276),\\
 \|B\|^2&\in(41.81175,41.81292),\\
 J(0)&\in(37.20499,37.20676),\\
 J'(0)&\in(-37.62456,-37.62183).
\end{array}                                               \tag{4.7}
\]
Choose the single actual step \(t=1/256\); the sign is fixed by
the rigorously negative derivative, not a radius or shape scan.
Direct full-response evaluation (4.3), not just its linear model,
then gives
\[
 J(1/256)\in(37.05715,37.06038),\qquad
 J(0)-J(1/256)>0.14461,                                  \tag{4.8}
\]
\[
 \|N_{1/256}\|_2<0.000197336.
\]
All displayed decimal endpoints are rounded outwards from the
recorded intervals. This is author computer-assisted evidence,
not independent review, a service verdict or formal verification.
The JSON remainder entry encloses the explicit upper-bound
expression \(2t^2\|B\|_2\); its lower endpoint is not claimed as
a lower bound for the actual remainder. The quadratic-change
entry similarly encloses an upper-bound expression, not the
actual change itself; the latter is separately recomputed in (4.8).

A second, short exact-rational calculation uses (3.4) and (4.7)
to prove in the SAME complete norm
\[
 \|e_{1/256}\|_2\le\eta\|\mathcal R(0)\|_2,\qquad
 \|N_{1/256}\|_2\le\beta\|\mathcal R(0)\|_2,
\]
\[
 \eta=\frac{999}{1000},\quad\beta=\frac1{30000},\qquad
 \eta+\beta=\frac{29971}{30000}<1.                        \tag{4.9}
\]
For example the upper bound for the squared linear residual is
\(37.2068-37.6218/256+4(41.81292)/256^2\).
It is less than \(\eta^2(37.2049)\); the squared remainder
bound is less than \(\beta^2(37.2049)\).
INEXACT_JOIN_001.cjs and its exact return record these rational
comparisons. No equality of the linear Newton equation is required.

Return to original units. The outer center has moved by
\(d/(256k)\), both radii are unchanged, and the common core can
remain \(\overline B_{1/(2k)}\). The minimum wall gap is
\(255/(256k)\); closed-material Hausdorff distance is
\(257/(256k)\); each reach is its fixed positive radius.
Both materials lie inside \(B_{(2+1/256)/k}\).
Both endpoints are C∞ disks. Their area difference is \(3\pi/k^2\).
No diagonal collapse, vanishing material, escape, source leak,
or thin-neck degeneration accounts for (4.8).
There are no hidden-fluid identifications in this nested example.

In the original unnormalized \(L^2(d\theta)\) norm, all squared
residuals multiply by \(2\pi\); contraction ratios are unchanged.
The far-field normalization itself is unchanged under
\(x=k^{-1}Oy\).

## 5. Actual cross-connection and the second obstruction

For this same finite path the pair remains strictly nested.
Equations (2.2) and (4.8) therefore also compute the complete
original-source phase integral on the moving outer wall:
\[
 \Theta(t)=-\tfrac14J(t),\qquad
 \Theta(1/256)-\Theta(0)>0.0361525.                        \tag{5.1}
\]
This includes the transported actual
\(q_{+,t}(t e_1+2e_\theta)=e^{it}q_2(2e_\theta)\) and the
actual \(T_t=U_1(t e_1+2e_\theta)\), with ds=2dθ.
It does not identify T with a free boundary load. All changes
of q and the complete outgoing term in (2.5) remain.
Thus the scalar root-equivalent functional really increases
toward zero; this alone still supplies no root.

Here is an exact stress test of the tempting continuation inference.
For EVERY relative translation a, even outside the nested part
of the family, (3.1) preserves each far-field modulus. Hence
\[
 \|F_1-e^{i(e_1-\theta)\cdot a}F_2\|_2^2
 \ge(\|F_2\|_2-\|F_1\|_2)^2>2.56893.                    \tag{5.2}
\]
The last number is enclosed with the same complete source tails.
Therefore no iteration confined to this exact rigid-motion
family can reach zero, despite the rigorous safe step (4.9).
This is an actual original-plane example of finite nonlinear
decrease with a positive global residual floor. It is **not**
an original equal-data counterexample, and the elementary
reverse-triangle inequality is not claimed as novel.

The first method blocked because phase mean is precisely the
negative squared residual. The second provides a real full-field
increment but blocks at a different, exact intensity invariant.
Neither obstruction is a proof of general uniqueness, and the
new computation is not a reason to resume the frozen 2/6 inverse.

## 6. First unpaid arrow and one executable next decision

**First unpaid arrow toward a nonlinear construction:** leave
the intensity-preserving rigid-motion family by an actual
nonrigid source change, while maintaining same-norm nonlinear
control and positive geometric separation. Nothing above pays
a continuable scheme or removes (5.2) for unchanged shapes.

**Next decision: KEEP the original far-field difference as the
nonlinear working map for the first cross-confluence; test a
nonrigid, intensity-changing component before any new large
certification.** A concrete next calculation is the original
radius-2 outer response to the real quadrupole normal direction
\(g=\cos2\theta\), after factoring out rigid translation. At the
circle its complete actual first derivative has coefficients
\[
 \dot F_{2,n}
 =-\frac{4}{2\pi H_n(2)}
       \left(\frac1{H_{n-2}(2)}+\frac1{H_{n+2}(2)}\right),
\quad
 \frac{d}{d\epsilon}\|F_{D_{2,\epsilon g}}\|_2^2\big|_0
       =2\Re\sum_n\dot F_{2,n}\bar b_n.                  \tag{6.1}
\]
This follows from the actual source \(q_{2,n}\), real convolution,
and \(\dot F=-\mathcal B_2(gq_2)\); it is not free density control.
Unlike translation it can change the invariant in (5.2).
The moment and the complete new noncircular response/remainder
must actually be evaluated before claiming another safe step.
C001 §9 gives local existence/C2 dependence, not the numerical
constant needed for such a claim. This is an executable next
input for synthesis with the independently frozen P/C drafts,
not an assertion that it succeeds or authorization for a radius
sweep. Its linear formula alone is not counted as progress.

No new MAIN005 inverse-phase premise is needed. Current P/C/R
first drafts have not been used or anticipated. This stage
checkpoint does not end R015.

## 7. Classification, coverage and reproducibility

| Object | Status and exact limit |
|---|---|
| U / original CB2D | UNPROVED |
| B | No second legal equal-data material constructed |
| N | No certified continuable non-diagonal near-root |
| P | No new complete general branch or original physical exclusion |
| D | Nonlinear phase-conditioning calculation; actual full-response finite decrease, its complete error/geometry budget, and a positive orbit residual floor |
| General N2 / X2 / X0 / M | Each remains open; nested identities do not cover hidden X2 fields |
| Nonlinear residual of the tested final pair | Strictly positive, squared normalized L2 between 37.05715 and 37.06038 |
| Distinctness | Positive, explicit \(257/(256k)\) closed-material Hausdorff distance |

The original R005 same-source/S/original-mu conclusion is not used
or changed. R007/R008/R010/R011/R013 scopes are unchanged.
R014's fixed-seed theorem stays D; R009/R012 remain frozen.
All new proofs/computations here are author work.

Reproduce the calculation by inspecting the complete script and
these tail estimates, then running it in a fresh authorized copy
with a new output name; its current output uses exclusive creation.
The exact public returns are saved. The read ledger and checksum
JSON bind proofs, source identity, scripts and outputs separately.
No computation reads a live role draft or an outside workspace.
No memory/search retry, Goal, Git, service, nested model, whole
verifier, publication or control action has occurred.
