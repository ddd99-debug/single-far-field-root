# R014 MAIN003 — real two-field correction and its actual source curvature cost

Date: 2026-10-20 UTC. Original native main
`01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`; same problem
`cb2d/CB2D-R001-20261016`. RH_MODE=RETHLAS_ONLY;
TERMINAL_DUAL_TRACK. Requested gpt-6-astra/ultra; backend weights UNKNOWN.
Activation `CB2D-R014-20261020T150352Z-e3558c10`. Hard end
2026-10-20T21:03:52Z, unchanged.

Verdict for this stage: **CHECKPOINT**. All new mathematics below is
AUTHOR_RESEARCH. The rational calculation is an author exact-arithmetic
check, not a model/service/formal or independent certificate.
This file preserves and does not revise any 001/002 proof.

## 1. Exact objects, source conventions, and evidence boundary

Use coordinates \(y=kO^Tx\), \(Oe_1=d\). The fixed original incidence is
then \(p=e^{iy_1}\), still with coefficient one. Below radii and normal
speeds are in these dimensionless coordinates. A radius or speed is divided
by the original \(k\) on returning to physical coordinates. No frequency,
incident column, or source density is varied independently.

For a disk of radius \(r\), its **actual** total field and source are
\[
 U_r(\rho,\theta)=\sum_{n\in\mathbb Z}i^n
  \left[J_n(\rho)-\frac{J_n(r)}{H_n(r)}H_n(\rho)\right]e^{in\theta},
 \qquad
 q_{r,n}=-\frac{2i\,i^n}{\pi rH_n(r)},\quad H_n=H_n^{(1)}.       \tag{1.1}
\]
Every integer order is kept. The Wronskian
\(J_nH_n'-J_n'H_n=2i/(\pi r)\) fixes the signs. In particular
\(q_{r,-n}=q_{r,n}\); this is the reflection symmetry of this original
disk problem, not a replacement of conjugation by a mixed-point symmetry.

For outgoing Dirichlet data \(f\) on that circle, define
\[
 (\Lambda_rf)_n=\lambda_n(r)f_n,\quad
 \lambda_n(r)=H_n'(r)/H_n(r),\qquad
 (\mathcal B_rf)_n=-\frac{4i(-i)^n}{H_n(r)}f_n.                \tag{1.2}
\]
These are the complete outgoing DtN and original normalized far-field
operators. \(H_n(r)\ne0\) on \(r>0\), by the real-axis Wronskian.
No annular Dirichlet resolvent or nonresonance assumption occurs here.

New carrying bodies actually read in full:

| Object | Exact mathematical SHA256 | Use and status |
|---|---|---|
| C002 `PERSONAL_CONSTRUCTION_002.md` | `425cd4e4a54098f64aff52da59db3857d2b72849adc38df5be36b16b3f050f97` | Two different real equations, full inverse/tails and endpoint scope; author proof, scoped P reconstruction still pending |
| R002 `CROSS_CHALLENGE_002.md` | `2cba6ed83d6989c5393e1cbfdfac664f7ea2cc277c3456959c875927c460eafa` | Actual normal/source matching, current radial transport and real division; participating work |
| P002 `PERSONAL_DERIVATION_002.md` | `04dd91c0c89c0b32d3a8a6d3c09b491f8f8e905c76a7bb775ba34dbab144c730` | Complete optical/ray family proof read for disposition; its separate arithmetic certificate was not rerun here and is not a carrying premise of §§4–7 |
| MAIN002 `PERSONAL_CONFLUENCE_002.md` | `4e2857f19f3b05409f20d2d48731669541d1d49d526fc471151d0bb1fd30ebdb` | Same-session fully authored/read, identity checked; scalar optical restoration and its actual 1/4-trial limit |

The original source normalization and local twice-differentiable physical
shape map were fully read in MAIN001/002 and are reused at unchanged bytes:
R001_FULL_SOURCE and C001 §9. Their actual assumptions are smooth small real
graphs and exact exterior outgoing boundary conditions, not a two-sided
annular inverse. The original problem, R013 finite-fiber scope, and older
restricted conclusions remain unchanged. No hidden X2 fields are identified.

R002's frozen FIRST_REPORT concerns the 001 objects, not C002 or this file.
The separate later challenge of coordinator008/MAIN002 and P's C002
reconstruction have not been received here. No result is anticipated.

## 2. Personal reconstruction of the decisive C002 distinction

For strictly nested actual materials, with the second wall also used as a
trial zero wall for the first field,
\[
 T=U_-|_\Sigma,\quad b=\partial_\nu U_-|_\Sigma,\quad
 q_+=\partial_\nu U_+,\quad
 q_+=b-\Lambda T,\qquad F_--F_+=\mathcal BT.                \tag{2.1}
\]
The incoming term is exactly
\(q_+=(\partial_\nu-\Lambda)p\). It is not a freely chosen load.
If \(W_h|_{\Gamma_-}=-h q_-\), the distinct normal-chart equations are
\[
 T+W_h|_\Sigma+g b=0
 \quad\hbox{(moving trace)},                              \tag{2.2}
\]
\[
 T+W_h|_\Sigma+g q_+=0
 \quad\hbox{(two actual fields, complete far-field Newton)}. \tag{2.3}
\]
Thus (2.2) implies
\[
 \dot F_- -\dot F_+=-(F_--F_+)-\mathcal B(g\Lambda T),       \tag{2.4}
\]
whereas (2.3) cancels the actual far-field derivative exactly. Smallness of
the last term is a claim requiring a control/product estimate; it is not
an identity off a root.

C002 fixes \(a=e^{-10^6}\), outer radius \(2a\), and normalizes by
\(C_a=-2i/(\pi H_0(a))\). With real \(h=aH,\ g=aG\), its exact data are
\[
 Q_n=i^nH_0(a)/H_n(a),\quad T_n=Q_nA_n,\quad B_n=Q_nD_n,
 \quad E_n=H_n(2a)/H_n(a),\quad Q^+_n=Q_n/(2E_n).          \tag{2.5}
\]
Here \(A_n,D_n\) are the value and derivative at 2 of the real IVP
\[
 f''+s^{-1}f'+(a^2-n^2s^{-2})f=0,\quad f(1)=0,\ f'(1)=1.
\]
An IVP has retained every annular mode, including any zero \(A_n\).
The two complete equations are \(T-E(HQ)+GB=0\) and
\(T-E(HQ)+GQ^+=0\).

For the former, after the explicit mean rescaling, the limiting real
operator has positive-frequency recurrence
\[
 (Lz)_n=-\tfrac32z_{n-1}+\tfrac38z_{n+1},\quad n\ge1,
 \qquad
 \Pi f=\sum_{j\ge0}4^{-j}f_{2j+1}.                         \tag{2.6}
\]
The separate mean row does not change \(\Pi L=0\). Its actual normalized
right side has \(\Pi f_*=-\kappa\), with
\(\kappa=\frac52\log2-\frac32>1/6\). C's full operator/rhs errors are
less than \(1/100\); applying its bounded left inverse yields
\(\|Z\|<3/97\), while the two sides of the remaining equation have
moduli \(>11/75\) and \(<3/4850\). I checked the recurrence, the real
negative-index conjugacy and these inequalities. This is a whole-function
obstruction at that trial, not merely the solvable optical scalar row.

For (2.3), put \(c=\Im E_0>0\) and \(m_n=2^{|n|}E_n\). The exact leading
diagonal is instead
\[
 d_n=\frac{\Im(E_0m_n)}c,\qquad d_0=2\Re E_0,\qquad
 d_n=1+O(a^2(N+1)^2)\quad(n\ne0),\quad N=10^6.             \tag{2.7}
\]
The small outgoing mean phase \(c\) supplies the nonzero row at **every**
order. Deleting it because \(E_0\to1\) changes this problem.
C works in the real algebra \(\sum2^{|n|}|H_n|<\infty\);
conjugated multiplication consumes coefficients with weight \(4^{|n|}\).
The factorial source tails supply that extra \(\log2\) width. Its error is
bounded by \(2000\epsilon/c\), \(\epsilon=a[-\log(a/2)-\gamma]\);
the diagonal inverse is at most 2 and the full scalar inverse at most 4.
For the unnormalized phase this includes \(4/c\le40N^2\).
The Neumann series is an actual analytic real inverse for this specified
equation and space, not an inverse of arbitrary smooth full data.

Its means and controlled nonconstant tails give
\[
 H\simeq \frac{\log2}{2},\quad G\simeq-\log2,\qquad
 1+G-H<-\frac3{100}.                                    \tag{2.8}
\]
The two positive smooth graph walls are individually legal, distinct, and
strictly nested in the **reversed** order. Reversal is not illegality.
The old ordered path crosses the diagonal; the endpoint still has positive
distinctness. C's separate \(H^1_0\) estimate in a square of side \(6a\),
\(\|U\|^2\le36a^2\|\nabla U\|^2\), then rules out equality of their nonlinear
far fields. This last step is a size/spectrum scope check, not a new general
uniqueness claim. I find no conflict between its two linear outcomes or
between its inverse and its failed nonlinear endpoint. No independent
acceptance of the estimates is conferred by this confluence.

## 3. What is kept, dropped, and not repeated

P002's optical/ray argument and coordinator007/008 concern specified
two-monopole representations before a full first wall exists. Their full
walls must enclose both nonzero poles. Coordinator007 uses the unique
bisector zero; coordinator008 uses both forced bisector intersections,
the two first tangent equations, then the incompatible second tangent
conditions \(2(a^2/r^2)(t/r)\Im(H'/H)=0\).
These algebraic signs and the source-enclosure use check directly against
the full positive-integral modulus proof already read in C001 and again
in R002/P002. They do not describe arbitrary actual \(q\), and their new
topological/tangent argument has only author status here. I do not enlarge
that family or import the pending challenge. P's exact root-confinement
certificate is not separately re-executed in this stage.

R002 correctly retains, on a **current** radial graph,
\[
 \nu=(r e_r-r'e_\theta)/\sqrt{r^2+r'^2},\quad
 g=\frac r{\sqrt{r^2+r'^2}}\delta r,\quad
 t=\frac {r'}{\sqrt{r^2+r'^2}}\delta r,
\]
\[
 D_{\rm radial}T=W_h|_\Sigma+g b+tT_s,\quad
 \dot F_- -\dot F_+=-r_F-\mathcal B(g\Lambda T+tT_s)        \tag{3.1}
\]
for moving-trace Newton. The shape derivative of each actual far field
uses only its normal velocity; its zero wall has no tangential trace.
A circular Hessian below cannot be silently reused at a later nonconstant
graph. Zeros of \(q,b\), and all real-divisibility conditions survive.

The two supplied 1/4-disk numerical records are completely read as data.
They use two real sine/cosine controls and increased output modes and
coefficient precision, but float64 SVD and finitely checked tails. Their
huge controls fail the specified unit-step geometry neighborhood. They
prove neither infinite-range failure nor a tail certificate, and are not
used as mathematical premises below. No new numerical search is run.

The surviving construction trial is \(a=2,b=6\). Its two test functions
\[
 r^{-1/2}\sin(\pi(r-2)/4)\cos\theta,\qquad
 r^{-1/2}\sin(\pi(r-2)/4)\sin\theta
\]
have disjoint angular mass/energy cross terms, and their common Rayleigh
quotient is at most \(\pi^2/16+3/16<1\). Indeed the substitution
\(u=r^{-1/2}y(r)e^{i\theta}\) changes radial energy to
\(\int(|y'|^2+\frac{3}{4r^2}|y|^2)\,dr\); use \(r\ge2\).
This only removes the immediate two-component small-spectrum screen.
It does not put 1 in the spectrum or produce either original zero wall.
The new calculation is the source-dependent nonlinear cost below, not this
standard variational check.

## 4. The exact joint second derivative on the new actual trial

### 4.1 Statement, hypotheses and full source expression

For each actual disk radius \(r=2,6\), let its perturbed full wall be
\(\rho=r+t h(\theta)\), with \(h\) any real smooth function and sufficiently
small real \(t\). Use the same original \(p\) at every \(t\). Write
\(W=\partial_t U|_0,\ Z=\partial_t^2U|_0\) at fixed fluid points.
Only their scattered responses are outgoing. Directly differentiating the
complete zero boundary twice gives
\[
 W|_r=-h q_r,\qquad
 Z|_r=-2h\,\partial_rW-h^2\partial_r^2U_r
      =2h\Lambda_r(hq_r)+r^{-1}h^2q_r.                    \tag{4.1}
\]
The last equality uses \(\partial_r^2U_r=-q_r/r\) on the actual zero circle:
both \(U_r\) and its tangential second derivative vanish there in the PDE.
There is no omitted derivative of the incidence, since it is fixed in
Eulerian coordinates. There is no acceleration in this straight radial
path. With a radial acceleration \(a(\theta)\), one must additionally put
\(-a q_r\) on the right of (4.1).

Let \(F(D)\) have the original normalization and define
\(\mathcal R(h,g)=F(D_{2,h})-F(D_{6,g})\).
For straight paths the exact Hessian is therefore
\[
 D^2\mathcal R(0)[(h,g),(h,g)]
 =\mathcal B_2[2h\Lambda_2(hq_2)+\tfrac12h^2q_2]
  -\mathcal B_6[2g\Lambda_6(gq_6)+\tfrac16g^2q_6].         \tag{4.2}
\]
This formula uses two different actual original sources, not \(b\) of an
inner field at the outer wall. It has no annular inverse. All resonance
kernels therefore remain rather than being projected out. The complete
two-field first derivative is
\[
 D\mathcal R(0)[h,g]=-\mathcal B_2(hq_2)+\mathcal B_6(gq_6). \tag{4.3}
\]
Equations (4.2)–(4.3) are full outgoing-field identities at these disks.
For arbitrary functions they contain every convolution and mode.

### 4.2 A forced low mode from real high modes

Use all four real controls at one integer \(N\):
\[
 h=A\cos N\theta+B\sin N\theta,\qquad
 g=C\cos N\theta+D\sin N\theta.                           \tag{4.4}
\]
The subscript 0 below is the **exact integral average** of the far field
over \(S^1\), not its forward value, a spatial sample, or an optical row.
Since \(\lambda_{-N}=\lambda_N,\ q_{r,-2N}=q_{r,2N}\), multiplying the
Fourier series in (4.1) gives exactly
\[
 \begin{split}
 [D^2F_r(0)[h,h]]_0
 =-\frac{4i}{H_0(r)}
   \left(\lambda_N(r)+\frac1{2r}\right)
   \{(A^2+B^2)q_{r,0}+(A^2-B^2)q_{r,2N}\}.
 \end{split}                                             \tag{4.5}
\]
The same formula holds for \(g,C,D,r=6\).
No unlisted \(q\)-mode contributes to this coefficient: the whole product
has been integrated, and the input has exactly the modes \(\pm N\).
Every \(q\)-mode still occurs in the other outgoing coefficients.

Define, only for this calculation,
\[
 D_r=\frac8{\pi r^2H_0(r)^2},\qquad
 e_{r,N}=(-1)^N\,\frac{H_0(r)}{H_{2N}(r)}.                 \tag{4.6}
\]
The recurrence \(H_N'=H_{N-1}-NH_N/r\) and (1.1) turn (4.5) into
\[
 [D^2F_r[h,h]]_0
 =D_r\left(N-\tfrac12-r\frac{H_{N-1}(r)}{H_N(r)}\right)
  \{A^2+B^2+(A^2-B^2)e_{r,N}\}.                          \tag{4.7}
\]
In particular its leading term is \(N D_r(A^2+B^2)\).
This coefficient is not obtained by replacing Hankel functions by their
singular parts in the original equation; (4.7) is exact and the estimates
on its two retained remainders are paid next.

## 5. Actual constants, all-order control and a joint signed curvature bound

### 5.1 Certified rational bounds for the two original source phases

The convergent integer series give the following strict enclosures:
\[
 \begin{array}{c|cc}
 r&J_0(r)&Y_0(r)\\ \hline
 2&(22/100,23/100)&(50/100,52/100)\\
 6&(14/100,16/100)&(-30/100,-28/100).
 \end{array}                                             \tag{5.1}
\]
For reproduction, `EXACT_SOURCE_CURVATURE_003.cjs` and its JSON output use
only reduced BigInt rationals:
\[
 J_0(x)=\sum_{j\ge0}\frac{(-x^2/4)^j}{(j!)^2},\quad
 Y_0(x)=\frac2\pi\left[(\log(x/2)+\gamma)J_0(x)
       +\sum_{j\ge1}\frac{(-1)^{j+1}H_j(x^2/4)^j}{(j!)^2}\right].
                                                               \tag{5.2}
\]
Both sums are retained through \(j=28\), with intervals between that sum
and the next alternating partial sum. For all subsequent terms their
ratios are at most \(2\cdot9/29^2<1\), so these intervals enclose the
**whole** series, not a finite-mode experiment.
Machin's identity
\(\pi=16\arctan(1/5)-4\arctan(1/239)\), with alternating next-term bounds,
encloses \(\pi\). It follows by applying the tangent addition formula to
\(4\arctan(1/5)-\arctan(1/239)\): its tangent is 1 and the angle is in
\((0,\pi/2)\). The logarithms use
\[
 \log\frac{1+x}{1-x}
 =2\sum_{j=0}^M\frac{x^{2j+1}}{2j+1}+R,\quad
 0<R<\frac{2x^{2M+3}}{(2M+3)(1-x^2)}.
 \tag{5.3}
\]
Integral comparison gives
\(H_{128}-\log129<\gamma<H_{128}-\log128\).
For example the lower inequality follows from the monotone increasing
sequence \(H_n-\log(n+1)\), the upper from the decreasing
\(H_n-\log n\); both have limit \(\gamma\).
Thus no table of floating-point Bessel values is used.
The actual local Node run passed all nine stored rational checks.
This author arithmetic is not a fresh independent audit.

Writing \(J=J_0(r),Y=Y_0(r)\),
\[
 \Im D_r=-\frac{16JY}{\pi r^2(J^2+Y^2)^2}.
 \tag{5.4}
\]
Equation (5.1), \(3.14<\pi<3.15\), imply
\[
 -\Im D_2>\frac25,\qquad \Im D_6>\frac25,\qquad
 |D_2|<3,\quad |D_6|<3.                                \tag{5.5}
\]
These can also be checked directly with the four rational rectangles:
for \(r=6\) the lower numerator is \(16(0.14)(0.28)\) and the upper
denominator is \(36(3.15)(0.16^2+0.30^2)^2\).
Thus it is the **same** functional \(-\Im\) that is positive on \(D_2\)
and on \(-D_6\). This uses the actual source phases for the original plane
and the two actual radii. It is not Hermitian positivity of a reflection.

### 5.2 Uniform high-order error, not a truncated operator

For \(2\le r\le6\), \(n\ge127\), write
\[
 H_n(r)=-i\,\frac{(n-1)!}{\pi}(2/r)^n(1+\delta_n(r)).
 \tag{5.6}
\]
The complete integer \(Y_n\) series has a positive finite singular sum.
After its first term, successive normalized terms have ratio
\((r^2/4)/[j(n-j)]\le9/(n-1)\le1/14\).
Its excess is at most \(1/13\).
The \(J_n\) series is bounded by
\((r/2)^n e^{9/(n+1)}/n!\).
For the regular/logarithmic \(Y_n\) series, use
\(|\psi(j+1)+\psi(n+j+1)|\le n+2j+2\) and \(0\le\log(r/2)<2\).
After division by the leading singular term their combined bound is
at most
\[
 20(n+10)\frac{9^n}{n!(n-1)!}<\frac1{1000}\quad(n\ge127).
 \tag{5.7}
\]
To verify the loose last inequality, retain the last half of the factors
in each factorial, giving
\(n!(n-1)!\ge((n-1)/2)^{\,n-1}\).
Then the left side is bounded by
\(180(n+10)[18/(n-1)]^{n-1}\), already less than \(1/1000\)
at 127 and decreasing thereafter. Hence \(|\delta_n|<1/8\).
This pays the regular and logarithmic source tails, including the
imaginary parts; no finite cutoff is imposed on the field.

For \(r=2,6,\ N\ge128\), (5.6) consequently implies
\[
 \left|\frac{H_{N-1}(r)}{H_N(r)}\right|
 \le\frac{9r}{14(N-1)}<\frac r{N-1},\qquad
 |e_{r,N}|<N^{-2}.                                      \tag{5.8}
\]
For the second estimate, \(|H_0(r)|<1\) follows from (5.1), while
\[
 |H_{2N}(r)|\ge\frac{7}{8\pi}(2N-1)!3^{-2N}
              \ge\frac{7}{8\pi}(N/9)^N>N^2.
 \]
All inequalities hold at \(N=128\) with a large margin and strengthen
with \(N\).

Let \(S=A^2+B^2\). If \(S>0\), put \(t=(A^2-B^2)/S\), so \(|t|\le1\).
The factor in (4.7), divided by \(NS\), differs from \(D_r\) in modulus by
at most
\[
 |D_r|\left\{\frac1{2N}+\frac{36}{N(N-1)}
   +\frac{1+\frac1{2N}+\frac{36}{N(N-1)}}{N^2}\right\}
 <\frac3{100}.                                         \tag{5.9}
\]
If \(S=0\), its contribution is zero without any division. The two
estimates apply separately on both actual walls.

**Scoped author conclusion.** For every integer \(N\ge128\) and all four
real amplitudes in (4.4),
\[
 \boxed{\displaystyle
 -\Im\,[D^2\mathcal R(0)[(h,g),(h,g)]]_0
       \ge\frac N4\,(A^2+B^2+C^2+D^2).}                 \tag{5.10}
\]
Equations (4.1)–(5.9) are its full proof. No common far field is fixed during
these variations. There is no inverse hypothesis and no assumption that a
linear correction to the actual residual lies in this single frequency
subspace.

## 6. Contact with the actual right side, and the estimate this rules out

### 6.1 The actual seed moment points in the same direction

The original disk far field is
\[
 (F_r)_n=4i\,J_n(r)/H_n(r).
 \tag{6.1}
\]
Indeed its outgoing coefficient is \(-i^nJ_n(r)/H_n(r)\), whose complete
far-field multiplier is \(-4i(-i)^n\). Thus at the actual \(2/6\) seed,
\[
 \Im (F_2-F_6)_0
 =4\left\{\frac{J_0(2)^2}{J_0(2)^2+Y_0(2)^2}
          -\frac{J_0(6)^2}{J_0(6)^2+Y_0(6)^2}\right\}
 <-\frac1{100}.                                        \tag{6.2}
\]
Using (5.1), the bracket is less than
\(529/3029-196/1096=-13900/3319784\), which proves the displayed bound.
This is an angular mean of the **same actual residual**, not a freely
chosen target and not a claim about \(F(d)\).
The single-band quadratic response (5.10) therefore points in the same
negative-imaginary direction as this initial moment, rather than repairing
it. Lower-frequency controls and their cross terms can change this
conclusion; they have not been removed.

### 6.2 The complete first derivative is much smaller than the curvature

From (1.1)–(1.2), for \(h=A\cos N+B\sin N\),
\[
 [DF_r(h)]_n=\frac{4i(-i)^n}{H_n(r)}
        \big(h_Nq_{r,n-N}+h_{-N}q_{r,n+N}\big),
 \quad h_N=(A-iB)/2.                                   \tag{6.3}
\]
This retains both phases and the whole output. The complete Bessel
series imply, at each fixed \(r=2,6\), bounds
\[
 |H_n(r)^{-1}|+|q_{r,n}|
 \le C_r(|n|+1)\frac{r^{|n|}}{|n|!},\quad n\in\mathbb Z, \tag{6.4}
\]
enlarging \(C_r\) for finitely many small orders. These follow from (5.6)
for large order, and nonvanishing \(H_n(r)\) for the remaining orders.
For the middle range \(0\le n\le N\), convolution of the two factorial
sequences is bounded using
\(\sum_n {N\choose n}=2^N\).
For \(n=N+j\) or \(n=-j\), use
\((N+j)!\ge N!j!\) and sum the convergent series in \(r^{2j}/(j!)^2\).
Consequently the **entire** far-field derivative obeys
\[
 \|D\mathcal R(0)[h,g]\|_{L^2(S^1)}
\le K_*(N+1)^2\frac{12^N}{N!}
          (A^2+B^2+C^2+D^2)^{1/2}.                     \tag{6.5}
\]
Here \(K_*<\infty\) depends only on these fixed actual disks and normalization,
not on \(N\). This is not a lower bound on the cost of an arbitrary
full-function inverse; it describes the exact four-dimensional real band.
The factorial decay is derived from the full source, rather than read
from a truncated SVD.

One direct consequence is a rigorous failure of a tempting nonlinear
estimate at this **actual** seed. There is no finite \(C_{\rm data}\) and
neighborhood of zero real smooth graph pairs on which
\[
 \|\mathcal R(\xi)-\mathcal R(0)-D\mathcal R(0)\xi\|_{L^2}
       \le C_{\rm data}\|D\mathcal R(0)\xi\|_{L^2}^2       \tag{6.6}
\]
holds for every sufficiently small \(\xi=(h,g)\).
To prove this, fix a band direction, substitute \(t\xi\), divide by
\(t^2\), and let \(t\to0\). Local twice differentiability gives
\(\frac12\|D^2\mathcal R(0)[\xi,\xi]\|
 \le C_{\rm data}\|D\mathcal R(0)\xi\|^2\).
The mean-coefficient bound (5.10) makes the left side at least a positive
constant times \(N\|\text{amplitudes}\|^2\).
Equation (6.5) makes the right side factorially small relative to that
quantity. Let \(N\to\infty\), a contradiction.
For each fixed band, \(t\) can be chosen arbitrarily small in every
required \(C^m\) norm, preserving positive radii and separation. This is
not an unsafe finite Euler step disguised as a derivative.

The valid local bound remains one in **shape** norms, such as
\(C_{\rm shape}(\|h\|_{C^{m+2}}+\|g\|_{C^{m+2}})^2\), with its actual
domain/width constants. A weak far-field residual cannot replace those
norms, even though the same original disk residual may belong to an
analytic inverse's range. This is a concrete actual-source curvature
test, beyond a generic compactness warning.

## 7. Full nonlinear debt, current graphs, and the selected next calculation

There is no claim that (5.10) applies to arbitrary multi-frequency controls.
For such controls the exact zero-mode source before the outer multiplier is
\[
 \mathcal Z_{r,0}[h]
 =2\sum_j h_{-j}\lambda_j(r)\sum_\ell h_\ell q_{r,j-\ell}
       +r^{-1}\sum_{j,\ell}h_jh_\ell q_{r,-j-\ell}.        \tag{7.1}
\]
Both sums, all actual \(q_r\), and their complex phases must remain.
They contain frequency-mixing terms of no declared sign. In a smooth
analytic control space they converge absolutely after the requisite
derivative/width loss. The joint mean in (4.2) is
\[
 -4i\,\mathcal Z_{2,0}[h]/H_0(2)
       +4i\,\mathcal Z_{6,0}[g]/H_0(6).                  \tag{7.2}
\]
Real accelerations additionally contribute
\(-\mathcal B_2(aq_2)+\mathcal B_6(cq_6)\). A second-order response need
not be zero by itself, nor must its optical scalar be the only unpaid row.

### 7.1 A paid real correction of this mean, and its remaining full output

There is a useful additional calculation; the curvature bound must not be
misread as prohibiting its compensation. Let
\[
 d_r=[DF_r(1)]_0=\frac8{\pi rH_0(r)^2}=rD_r,\qquad
 \Delta=\Im(d_2\overline{d_6}).
 \tag{7.3}
\]
Here \(1\) is the real constant normal speed of the **actual** disk.
At these exact radii, \(\Delta>0\). To check this without a numerical
phase choice, (5.1) gives
\[
 A_*=J_0(2)J_0(6)+Y_0(2)Y_0(6)<0,\qquad
 B_*=Y_0(2)J_0(6)-J_0(2)Y_0(6)>0.
\]
Thus \(H_0(2)/H_0(6)=(A_*+iB_*)/|H_0(6)|^2\) has negative real and
positive imaginary parts. Its inverse square has positive imaginary
part. Since \(d_2/d_6=3[H_0(6)/H_0(2)]^2\), the assertion follows.
Both numerator signs were also included in the saved rational check.

For any real smooth first velocities \(h,g\), let \(Z_0\) denote the
exact joint mean (7.2). The **two real constant accelerations**
\[
 \boxed{\displaystyle
 a=-\frac{\Im(Z_0\overline{d_6})}{\Delta},\qquad
 c=-\frac{\Im(Z_0\overline{d_2})}{\Delta}}                 \tag{7.4}
\]
solve \(Z_0+a d_2-c d_6=0\). This follows by taking imaginary parts
against \(\overline{d_6}\) and \(\overline{d_2}\); the real \(2\)-by-\(2\)
determinant is nonzero. They obey the explicit cost
\[
 |a|+|c|\le\frac{|d_6|+|d_2|}{\Delta}|Z_0|.              \tag{7.5}
\]
These are legitimate shape accelerations for
\(\rho_-(t)=2+th+t^2a/2,\ \rho_+(t)=6+tg+t^2c/2\), not auxiliary
incidences or freely prescribed physical sources. For sufficiently small
\(t\), \(|t|\|h\|_\infty+t^2|a|/2<1\) and the analogous outer bound
preserve positive radii and radial separation greater than 2.
Smoothness and embedded Jordan geometry follow from the positive radial
graphs. This proves a local geometric realization of the stated **mean**
correction, not a nonlinear far-field root at \(t=1\).

For the high band (4.4), formulas (4.7), (5.8) give
\[
 a=-\frac{N}{2}(A^2+B^2)+O(A^2+B^2+C^2+D^2),\qquad
 c=-\frac{N}{6}(C^2+D^2)+O(A^2+B^2+C^2+D^2),             \tag{7.6}
\]
with finite constants fixed by the two actual radii. Thus the leading
curvature is compensated by an inward mean acceleration, with its real
geometric cost exposed. There is no inferred infinite-dimensional
inverse. The complete remaining second-order far field is exactly
\[
 \mathcal Z_{\rm rem}
 =D^2\mathcal R(0)[(h,g),(h,g)]
      +a\,DF_2(1)-c\,DF_6(1),\qquad
 [\mathcal Z_{\rm rem}]_0=0.                             \tag{7.7}
\]
All its other coefficients remain those of (4.2), (7.1) and the complete
radial-source responses. They are not asserted zero or small in the
inverse's required norm. This is a paid projected correction with a paid
cost and an explicit remaining function, not a renaming of the whole
control problem as a solved scalar equation. The original residual
\(\mathcal R(0)\) and first derivative are not removed by (7.4) either.

### 7.2 What the actual full Newton solution would still have to pay

For any **specific** full real Newton solution at this seed,
\(D\mathcal R(0)\xi=-\mathcal R(0)\), the exact next residual along its
straight safe path is
\[
\mathcal R(\xi)=\int_0^1(1-t)D^2\mathcal R(t\xi)[\xi,\xi]\,dt. \tag{7.8}
\]
One must bound the full integral in a topology strong enough for the
next inverse, not just its angular mean or the optical scalar. Formula
(7.2) is the immediately computable first term at the circular seed.
At \(t>0\) use the current physical fields, complete normal derivatives,
and the radial tangential transport (3.1); do not reapply (4.1) unchanged
to nonconstant circles. No \(ph\) product has been substituted for this
physical derivative; were it used, its Helmholtz body source would remain.

Thus C002's tiny inverse is neither rejected nor upgraded by this result.
It solved a specified analytic equation and had an independently paid
nonlinear endpoint failure. Here the new actual \(2/6\) source supplies
an explicit curvature cost and a nonzero residual moment. It does **not**
yet supply the proposed full real correction, a lower-frequency cancellation
of (7.2), the all-function remainder bound in (7.8), or a protected
non-diagonal root. A path allowed to move both walls and its common far
field is still allowed. No fixed-fiber argument forbids it.

**First unpaid arrow for the selected construction:** the actual \(2/6\)
full real correction, if it exists, must have enough quantitative
shape/analytic control to bound (7.1)–(7.8) and every other output mode
inside a geometry ball with positive distinctness; data-smallness or
scalar optical restoration does not pay that implication.

**One next decision:** continue the already assigned \(2/6\) complete
two-actual-field attack. When its actual controls/full operator bounds
are frozen, evaluate (7.1)–(7.2) on those controls and combine them with
the full remainder and geometry costs. Do not substitute another
two-monopole parameter enlargement, a higher truncation, or a weak
data-norm contraction for this test. The pending C/P/R outputs remain
pending evidence, not a reason to idle or to close R014 now.

## 8. Scope and reproducibility

Strongest newly paid relation: the exact source Hessian (4.5)/(4.7) and its
signed two-wall bound (5.10), coupled with the actual residual sign (6.2)
and whole-output estimate (6.5). The exact real mean repair (7.4) has a
paid cost (7.5) and leaves the whole function (7.7).
These disprove only the data-norm remainder claim (6.6), quantify a
restricted-band correction cost, and construct a projected correction.
They exclude
**zero new actual same-data material pairs**. It is not a general source
positivity theorem or an inverse-nonexistence theorem.

| Level/object | Status |
|---|---|
| U, complete original uniqueness | UNPROVED |
| B, exact original-plane counterpair | NOT_CONSTRUCTED |
| N, certified separated near-root with paid nonlinear restoration | NOT_ESTABLISHED |
| P, complete general branch exclusion | None new |
| D | Author calculations above; C002's two operator outcomes; fixed-trial diagnostics with their own limits |
| N2 / X2 / X0 / M | All general branches remain open |
| R005 C and original \(S,\mu\) | Prior exact same-source/same-object scope unchanged; no measure replacement |
| R013 finite fibers; R007/008/010/011 | Existing scopes unchanged; no singleton or new global consequence |
| R009/R012 default failed routes | Remain frozen |
| Rethlas / Horizon / two-fresh terminal review | Not run / not run / no candidate submitted |

Reproduction is by (1.1)–(7.8), the full Bessel series and remainder
inequalities, and the separately saved exact rational script/return.
Running the script again should use a fresh output path: its `wx` creation
mode deliberately refuses to overwrite the existing record. Source data,
actual first-order response and second derivative are explicitly given;
no optimization, external package, floating-point special function,
sampled boundary root, or auxiliary physical illumination is used.
All mathematical singular sources remain inside their own actual materials;
there is no claimed common-core endpoint needing a fictitious fluid source.

No memory/search retry, direct store edit, nested role, Git, Goal, service,
configuration, permission or control operation occurred. Fixed-file
persistence does not claim MCP success. This is a stage handoff, not
publication, a Goal pause, whole-round stopping or authorization of R015.
