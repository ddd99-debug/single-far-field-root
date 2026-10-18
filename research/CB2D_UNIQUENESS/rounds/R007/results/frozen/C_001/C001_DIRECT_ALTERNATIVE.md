# R007 C001 — ordered source evolution and a failed range-division mechanism

Date: 2026-10-18. problem_id=cb2d/CB2D-R001-20261016.
RH_MODE=RETHLAS_ONLY. AUTHOR_RESEARCH after the separate erratum first report
was saved and SHA256-frozen. This document has no independent acceptance.

**Terminal verdict: CHECKPOINT.**
The direct N2 attack considered here uses the original angular atom and
global source evolution, rather than a local mixed ratio or a signed Green
period. It produces an exact sufficient range criterion and an exact,
nonphysical refutation of the proposed generic way to establish it.
It does not prove M, N2, X2, CB2D, or any new actual-source exclusion.

## 1. Target, history screening, and what is genuinely being tested

The target remains the original fixed k>0, d, coefficient-one
p=exp(ik d.x), both complete original zero walls, and the actual q_- and q_+.
They are different source densities. Under the hypothetical strict nesting
the restriction of the same physical U to the annulus is an element of its
FULL Dirichlet eigenspace. No eigendirection, interior kernel, zero-set
contour, circulation, corner, sheet, or hidden-fluid possibility is removed.

Targeted native memory and the bearing originals ruled out repeating:

* finite-dimensional annular resonance => smooth angular incident data;
* unitary/reciprocal analytic kernels => no single-atom agreement;
* strict positive instantaneous generators => no endpoint atom return;
* minimal compatibility dimension two => an extra smooth common input.

The first two have complete relevant bodies in R005 M007–M009 and
M_UNITARY_ATOM_STRESS_006. Native memory also locates R002 N2
POSITIVE_PATH_STRESS and R002 A INDEPENDENT_MECHANISM_001. The latter
already has a stronger two-dimensional stress test than a construction
I initially derived in this session. That history collision is explicitly
saved as a failed path; it is not counted as new work here. Those two R002
files are not in the current bearing catalog and their full originals were
not imported; the memory records are used for route selection only.

A proposed improvement is more precise than positivity: divide the
time-ordered remainder by the integrated source Gram operator, and show
that its preimage is smooth. This would regularize a returning atom.
Sections 3–7 prove the sufficient statement and then challenge the actual
division operation. The challenge does not merely reassert that positive
phase flow can wrap around: its norm can be arbitrarily small, and the
obstruction already appears in the ordered second term.

The R005 range identity remains the physical interface:
\[
 {\cal K}=\{g:P_g|_{D_+}\in{\cal A}(E)\}
         =B_R^{-1}(C_R(E_R)),\qquad
 (B_Rg)_m=\frac{-2i\,i^m
 \langle e^{ik\omega\cdot o}g,e^{-im\beta}\rangle}
 {\pi R H_m^{(1)}(kR)},\quad m\in\mathbb Z.
 \tag{1}
\]
In the original problem g=delta_d. Neither the whole operator nor any
new measured incident column is inferred from the one-column data.

## 2. The actual one-wave source enters through a positive variation

This is a conditional mathematical device: suppose a smooth nested
deformation family D_t has been supplied, with positive material-normal
speed h_t, and suppose its usual Eulerian shape derivative exists.
No family is constructed or matched here, and no auxiliary illumination
is introduced. Keep p fixed, and let U_t=p+s_t and q_t be its actual fields.

Differentiating the complete zero-wall condition gives
\[
 \dot U_t|_{\Gamma_t}=-h_tq_t,\qquad
 (\Delta+k^2)\dot U_t=0,\qquad \dot U_t=\dot s_t
 \text{ is outgoing}.
\]
On a common enclosing circle, the full sesquilinear boundary identity is
\[
 \int_{\Gamma_t}h_t|q_t|^2\,ds
 =-\dot F_t(d)+\frac{i}{4\pi}
       \int_{S^1}\overline{F_t(\theta)}\,\dot F_t(\theta)\,d\theta.
 \tag{2}
\]
Here are the signs and constants. The material-normal inner boundary
Wronskian is
bar(U) partial_nu dot(U)-dot(U) partial_nu bar(U)=h|q|^2.
The incident contribution on the outer circle is -dot(F)(d).
The outgoing/outgoing contribution has leading factor
2ik times r times 1/(8 pi k r), namely i/(4 pi).
Differentiating the original optical identity makes the imaginary part
of the right side zero, consistently. For h>0 the left side is strictly
positive, since actual zero Cauchy data on the whole wall would force
the nonzero original total field to vanish.

This exact derivative is old mechanism input, not a new exclusion.
If F_T=F_0, integration of (2) retains the signed far-field path term
\[
 \int_0^T\!\int_{\Gamma_t}h_t|q_t|^2
 =-\frac{1}{4\pi}\operatorname{Im}
     \int_0^T\!\int_{S^1}\bar F_t\dot F_t.
 \tag{3}
\]
A closed path can have nonzero signed area. Thus (2) alone is not enough.

For the operator packaging only, use the original angular convention
S_t=I+i F_t^{op}/(4 pi), with ordinary angular measure. The right generator
i S_t^* dot(S_t) is the full source Gram N_t^* h_t N_t/(4 pi), whenever
the operator shape derivative is available. This is a conditional operator
hypothesis, not information obtained from the prescribed column. The
source map N_t is injective on angular distributions: zero total Neumann
and Dirichlet data imply zero field, and the every-signed-mode J/Hankel
Wronskian separates an entire incident field from an outgoing one.
R005 M007 gives this exact injectivity argument without a nonresonance
assumption.

To use a left evolution set
\[
 V(t)=S_tS_0^*,\qquad
 G(t)=i\dot S_tS_t^*,\qquad \dot V=-iG(t)V,\quad V(0)=I.
\]
G is the unitary conjugate of the right source Gram. For original
equal data the returning vector is
\[
 g_0=S_0\delta_d=\delta_d+\frac{i}{4\pi}F_0\,d\theta,
 \qquad V(T)g_0=g_0. \tag{4}
\]
It is exactly the original atom plus its smooth actual scattered
correction. It is not an L2 vector, and no incoming L2 norm is used.

The rest of this paper tests an abstract implication from this operator
structure. Its physical application would require proving every operator
hypothesis for an actual family; no such application is asserted here.

## 3. An exact sufficient criterion, including full resonance

Let G(t), 0<=t<=T, be a smooth uniformly smoothing self-adjoint operator
family on the circle. “Smoothing” means continuous D'(S1)->C-infinity(S1),
with the corresponding bounds uniformly on the compact t interval.
Let V solve the displayed left evolution. Define
\[
 A=\int_0^T G(t)\,dt,\qquad R=V(T)-I+iA. \tag{5}
\]
Assume A is injective on D'. Strict positivity of the distributional
quadratic form of each G(t) implies this: if Ag=0 then
integral <g,G(t)g>dt=0 contradicts positivity for g!=0.
The pairing is legitimate because G(t)g is smooth.

**Conditional criterion.** If R=A B with B a smoothing operator, then
every returning distribution is smooth:
\[
 (V(T)-I)g=0\ \Longrightarrow\ g\in C^\infty.
 \tag{6}
\]
Indeed A(-iI+B)g=0, so injectivity gives g=-iBg.
This excludes g_0 in (4). The weaker atom-specific premise
Rg_0=A r with r smooth also suffices: return implies
A(r-i g_0)=0, hence g_0=-i r.

These are actual proofs of sufficient statements. They do not prove
the premise from the original source. Smooth resonant return vectors are
allowed by (6); no eigenvalue or resonance kernel has been deleted.

The evolution and R extend to D' without a hidden finite-mode argument.
The ordered series is
\[
 V(T)=I+\sum_{r\ge1}(-i)^r
 \int_{0<t_1<\cdots<t_r<T}
       G(t_r)\cdots G(t_1)\,dt_1\cdots dt_r. \tag{7}
\]
For r>=2 the first applied factor controls H^{-N}->L2, the last applied
factor controls L2->H^M, and all middle factors have a uniform L2 norm.
The simplex factor T^r/r! makes the series converge in every such
smoothing norm. The r=1 term is covered separately. Thus V-I and R are
smoothing, but this says nothing yet about division by A.

**A nonempty sufficient class.** If G(s)G(t)=G(t)G(s) for all s,t, then
V(T)=exp(-iA), obtained by symmetrizing (7), and
\[
 R=A B,\qquad
 B=\sum_{r\ge2}\frac{(-i)^r}{r!}A^{r-1}. \tag{8}
\]
The latter is smoothing by the same estimates. Consequently a commuting
strictly distribution-positive family cannot return an atom plus a smooth
correction. This argument does not assume that eigenphases stay in a
principal interval: resonant smooth vectors can still return.
No commutation statement for arbitrary original obstacle families has
been proved.

## 4. The challenged closure claim

The tempting generalization of (8) is:

> Uniform analytic smoothing, strict positivity on every nonzero
> distribution, and injectivity of the integrated operator are enough to
> put the ordered remainder in the left range of A, with smooth preimage.

This is false. In fact even
\[
 R(C^\omega)\subset A(D')
 \tag{9}
\]
fails in the following explicit construction. It also fails on a single
angular point mass plus any smooth correction. This is a counterexample
to (9), not an endpoint-return example and not a physical obstacle pair.

The important distinction is between R being very regular and R having
a regular preimage under the infinitely smoothing A. The former follows
from (7); the latter is a separate range property.

## 5. Exact nonphysical all-mode construction

Use normalized measure dtheta/(2 pi) only in this abstract example.
Let c_n=sqrt(2) cos(n(theta-alpha)), s_n=sqrt(2) sin(n(theta-alpha)),
n>=1, together with the constant unit vector. Alpha is arbitrary.
Choose 0<eta<=1 and 0<c<1, for example c=1/2, and put
\[
 a_n=\eta e^{-n^2},\qquad b_n=\eta e^{-n^4},\qquad
 f(t)=\cos(\pi t/2),\quad 0\le t\le2.
\]
On span{c_n,s_n} define the real symmetric matrix
\[
 G_n(t)=\frac12
 \begin{pmatrix}
 a_n&c f(t)\sqrt{a_nb_n}\\
 c f(t)\sqrt{a_nb_n}&b_n
 \end{pmatrix}. \tag{10}
\]
On constants put G_0(t)=eta/2. All modes are retained. This is not
a truncation or a numerical approximation.

For any complex x,y,
\[
 (x,y)^*G_n(t)(x,y)
 \ge\frac{1-c}{2}(a_n|x|^2+b_n|y|^2).
 \tag{11}
\]
The same summed inequality is meaningful for distributions, whose Fourier
coefficients grow at most polynomially. It is strictly positive for every
nonzero distribution. Each G(t) is injective on D' by its invertible
blocks.

The kernels are entire periodic functions of both angular variables.
Indeed every coefficient is bounded by C exp(-n^2), while complex
trigonometric functions grow only exponentially on a fixed compact set.
Every time derivative has the same bound up to its fixed derivative
constant. Thus the series converges normally with all derivatives.

Because integral_0^2 f=0,
\[
 A_n=\int_0^2G_n(t)\,dt=
       \begin{pmatrix}a_n&0\\0&b_n\end{pmatrix},\qquad A_0=\eta.
 \tag{12}
\]
A is injective on D'. Its norm is eta. For c=1/2 the constant mode
dominates all the blocks, so integral_0^2 ||G(t)||dt=eta.
The obstruction below persists for arbitrarily small eta.
There is no hidden large eigenphase winding.

Let V_n be the exact two-dimensional unitary evolution
dot(V_n)=-iG_n(t)V_n, V_n(0)=I. The block sum defines a unitary V on L2
and I plus entire smoothing on D': for example
||V_n(t)-I||<=integral_0^t ||G_n||<=2a_n.
All G(t) have real symmetric and antipodal-invariant kernels.
The relative evolution need not have a symmetric kernel at every time;
endpoint reciprocity of an obstacle family is not asserted by this test.
This limitation is explicit: the target of refutation is the claimed
range inference from the listed positivity and smoothing assumptions.

## 6. The ordered term and a uniform exact error estimate

Write a=a_n,b=b_n and R_n=V_n(2)-I+iA_n.
Its first-order term is zero by definition. The (2,1) entry of a
two-factor product is
\[
 [G(t_2)G(t_1)]_{21}
 =\frac{c\sqrt{ab}}4\{a f(t_2)+b f(t_1)\}.
\]
The two elementary integrals are
\[
 \int_0^2t f(t)\,dt=-\frac8{\pi^2},\qquad
 \int_0^2(2-t)f(t)\,dt=\frac8{\pi^2}.
\]
Using (-i)^2=-1 in (7) therefore gives
\[
 (R_n)_{21}
   =\frac{2c}{\pi^2}\sqrt{ab}(a-b)
          +{\cal E}_n,\qquad
 |{\cal E}_n|\le C\sqrt{ab}\,a^2. \tag{13}
\]
Here is an explicit n-independent remainder bound. In a product of r
of the two-by-two matrices, a term contributing to entry (2,1) must
have an odd number of switches and hence at least one off-diagonal
factor. Each product term is bounded by
sqrt(ab) a^{r-1}/2^r; extra pairs of off-diagonal factors obey ab<=a^2.
There are at most 2^{r-1} such terms. Integrating over the simplex of
volume 2^r/r! gives
\[
 \left|\int [G(t_r)\cdots G(t_1)]_{21}\right|
 \le\frac{2^{r-1}}{r!}\sqrt{ab}\,a^{r-1}.
\]
For r>=3 and a<=1 the sum is at most
C sqrt(ab) a^2 with C=(e^2-5)/2. This proves (13), not just a formal
asymptotic expansion. Since a_n->0 and b_n/a_n->0, for all sufficiently
large n it follows that
\[
 |(R_n)_{21}|\ge C_c\sqrt{a_nb_n}\,a_n,\qquad C_c>0. \tag{14}
\]

Likewise
\[
 |(R_n)_{22}|\le C' a_nb_n. \tag{15}
\]
For r>=2, a product term that stays in the second index contributes at
most b^r/2^r<=b a^{r-1}/2^r. A term leaving and returning has at least
two switches, contributing ab and otherwise at most a^{r-2}, with the
same bound up to constants. Summation with the simplex volumes gives
(15). Its first-order part has already been subtracted in R.

These are exact infinite-series estimates. No floating-point calculation,
fitted residual, or finite spectral cutoff is used.

## 7. Division fails even for an analytic input and for an atom

First choose the entire periodic function
\[
 g(\theta)=\sum_{n\ge2}e^{-n^2}c_n(\theta).
\]
If there were a distribution h with Ah=Rg, its sine coefficient would
be forced by (12) to be
\[
 h_{s,n}=\frac{(R_n)_{21}}{b_n}e^{-n^2}.
\]
By (14),
\[
 |h_{s,n}|\ge C_{c,\eta}
   \exp\left(\frac{n^4}{2}-\frac{5n^2}{2}\right)
 \quad\hbox{for all sufficiently large }n. \tag{16}
\]
This exceeds every polynomial and is impossible for a distribution.
Although Rg is entire, it has no distributional preimage under A.
Thus (9) is refuted, before demanding a smooth quotient.

Now take any h_0 smooth and g_0=delta_alpha+h_0. In this basis,
(g_0)_{c,n}=sqrt(2)+o(1) and (g_0)_{s,n}=o(1), in fact with rapidly
decreasing errors. The forced sine coefficient of an A-preimage is
\[
 \frac{(R_n)_{21}}{b_n}(\sqrt2+o(1))
 +\frac{(R_n)_{22}}{b_n}o(1).
\]
The first term grows at least like
exp(n^4/2-3n^2/2), whereas (15) bounds the second by C'a_n o(1).
Cancellation is impossible. Hence
\[
 R(\delta_\alpha+h_0)\notin A(D')\quad
 \text{for every smooth }h_0. \tag{17}
\]
This is the exact angular type relevant to (4). It remains an abstract
range obstruction: this example does not assert V(2)g_0=g_0.
In fact endpoint return would automatically put Rg_0=iAg_0 in A(D');
what the proposed argument needs, and cannot infer, is a *smooth*
preimage under the original actual operators.

## 8. What changed, and what remains a real source question

The sufficient criterion is sound. The generic closure is not.
A positive analytic-smoothing operator can be injective on all
distributions while its range is too small to contain another analytic
output. Ordered products can have vastly different directional smoothing
rates; small L2 norm does not control division by A. Equation (13)
locates this obstruction in the first noncommuting ordered term.

This differs from the old endpoint-loop stress tests. Those demonstrate
that a positive path can return an atom. Here there is no return claim,
no large phase loop, and no need to posit a finite-dimensional comparison
kernel. The disputed line is the new proposed relative range estimate
that might have supplied an atom-specific no-return proof.

For the physical problem, a useful theorem would have to use the full
original wall/source structure to prove the atom-specific smooth-preimage
statement in §3, or a different exact incompatibility. The abstract
example has no actual q_-,q_+, original interior identities, annular
Cauchy/Calderon realization, or hidden-fluid geometry. Those missing
physical constraints are not declared irrelevant; they are precisely
where any repair would have to act.

The blanket factorization R=A B for arbitrary physical families would
also entail smoothness of every compatible incoming distribution,
which the archived range work explicitly warns is too strong.
No such universal smoothing theorem is proposed as the next target.
The original atom-specific restriction is strictly narrower.

**Exactly one first open arrow for this direct branch:**
the complete original two-wall source and Cauchy constraints exclude
the prescribed single-atom compatibility, beyond generic positive
smoothing evolution. Neither the new criterion nor its stress test
pays that arrow.

I recommend not spending another route on positivity, finite rank,
small operator norm, or an unqualified inverse of the source Gram.
A continuation of this branch is justified only by a specific original
PDE range comparison that survives (13)–(17), with its atom-specific
scope stated. Otherwise this mechanism should stay screened out.

No zero-set or circulation term has been canceled. The full annular
eigenspace remains in (1); the criterion permits smooth resonant return
vectors. X2 and hidden-fluid interfaces are untouched. The erratum
acceptance does not enter any proof in this document, and no correction
authored here receives independent review.

## 9. Dependencies, search boundary, and reproducibility

Bearing original bodies actually read in full for this route are R005
M007_ACTUAL_INCOMING_RANGE, M009_TEMPERED_EXTENSION_AND_FLUX,
M010_COMPLEX_ANNIHILATOR_INVERSE, and M_UNITARY_ATOM_STRESS_006.
The last two delimit previous operator and scalar-transfer mechanisms;
their open conclusions are not imported as proved source exclusions.
The native memory searches are historical route screens, not substitutes
for unseen proof bodies.

The local search-math-results workflow was used. Native theorem retrieval
returned polygonal/penetrable/elastic or Laplace statements, none supplying
the required fixed-one-plane annular range theorem. Web fallback located
monotonicity literature but no result was used. No external theorem is
imported and no paper result is treated as proved without its proof.
Search queries/returns and their non-use are recorded in SEARCH_LOG.json
and native memory. The direct proof above is self-contained operator
algebra and Fourier estimates.

Reproduce (2) from the complete original normalization, then keep (3).
For the new mechanism, expand (7), verify the criterion and commuting case,
compute the two time integrals before (13), bound every remaining ordered
term, and apply the polynomial Fourier-growth requirement for distributions.
Checking a finite matrix or a finite set of modes would miss (16) and (17).

The successful output is a rigorous authored method-boundary calculation,
not a uniqueness theorem. Its novelty relative to all unseen historical
files is not certified; the targeted searches found no prior occurrence
of this ordered-range construction. A nonauthor must review these new
proofs before any promotion.

