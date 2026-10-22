# Physical downstream-radius control: first unpaid curvature range

Worker stage11r2a, continuation of the C045 connected-body work.
execution_backend: PHAROS.
Status: ADVICE_ONLY / unsuccessful physical construction probe.
No fact_submit, computation, certificate replay, or new actor.

This document specifies one actual connected family, its complete original-load
response, and the exact physical quantity that would have to reach a new value
to begin the requested second-wall construction. It supplies neither that range
theorem nor a second real wall. The concrete design is parked under TASK.md's
stop-loss. This is not a nonexistence theorem for the family or for general CB
pairs.

The old positive-width candidate ed94f40646303ef3 and its independent
reconstruction 98077ee02c8cb415 remain unverified. Their starting critical circle
is used here as the assigned candidate to investigate, not as a fact-graph
predecessor. All new identities below are conditional identities for the actual
fields of the explicitly defined bodies; they do not require accepting a
particular critical root.

## 1. One concrete physical family

Fix the original k>0 and d in the real unit sphere before choosing geometry.
Use y=kx, z=y dot d, and rho=|y-zd|. The only incident field in these coordinates
is p(y)=exp(iz), with coefficient one and wavenumber one.

Let
\[
 \kappa(s)=Z^{-1}e^{-1/(1-s^2)}\quad (|s|<1),\qquad
 \kappa(s)=0\quad (|s|\geq1),\qquad
 Z=\int_{-1}^{1}e^{-1/(1-s^2)}\,ds,
\]
\[
 f(t)=\int_{-1}^{1}\max\{t-s,1\}\kappa(s)\,ds .
\]
Then f is smooth, f=1 for t<=0, f=t for t>=2, f>=1,
and 0<=f'<=1. The identity f=t uses the evenness of kappa.

The controls are separation c and the downstream radius b:
\[
 7\leq c\leq9,\qquad 2\leq b\leq4,\qquad 0<h<1/100.
\]
The positive connector width h is fixed while testing the radius control.
Put
\[
 q_-(z)=9-(z+c)^2,\qquad q_+(z)=b^2-(z-c)^2
\]
and define, on -c-3<z<c+b,
\[
 g_{h,c,b}(z)=
 \begin{cases}
 q_-(z),&-c-3<z\leq-c,\\
 h^2 f(q_-(z)/h^2),&-c\leq z\leq0,\\
 h^2 f(q_+(z)/h^2),&0\leq z\leq c,\\
 q_+(z),&c\leq z<c+b .
 \end{cases}                                                   \tag{1}
\]
Set
\[
 \mathcal D_{h,c,b}=\{y:-c-3<z<c+b,\ \rho^2<g_{h,c,b}(z)\},
 \qquad D_{h,c,b}=k^{-1}\mathcal D_{h,c,b}.                       \tag{2}
\]
At b=3 this is exactly the prior connected two-lobe profile, with h in its
positive-width range. The new control expands or contracts the existing
downstream lobe; it adds no chamber, port, independently loaded mode, or
incident wave.

Here are the complete geometry checks needed for this probe. At z=+-c the
smoothed and spherical expressions agree on neighborhoods because the
corresponding q is much larger than 2h^2. At z=0 both expressions are the
same constant h^2 on a neighborhood, since c>b and c>3. The two outer poles
are exactly spherical. Thus the full boundary is a smooth one-sided embedded
surface of revolution with two smooth caps and one positive-radius profile
between them. It is connected. The axial segment joins all material
cross-sections, so the material is path connected. An exterior point can move
radially outward at fixed z without meeting the material, and all such points
can be joined in a sufficiently large exterior cylinder. Points beyond either
pole join the same cylinder. Hence the own exterior is connected. The material
is nonempty and bounded, and all these bodies lie strictly inside B_16 in y
coordinates.

Use the fixed upstream observation band
\[
 y=-cd+3\omega,\qquad \mu=\omega\cdot d\in
 K=[3/4,19/20].
\]
There q_-=9(1-mu^2)>=351/400, whereas 2h^2<1/5000.
Thus (1) is exactly the radius-three sphere on a larger open band.
The b control is identically absent on a neighborhood of this entire band.
In particular it preserves the original observation wall, not just its
tangent plane or a finite jet.

## 2. The complete outgoing response is fixed by the original load

For each geometry let U=U_{h,c,b}=p+s be its actual total field on the entire
own exterior G. Let Gamma be the entire wall, q=partial_nu U its
material-outward conormal, and alpha(c,mu,b)=q(-cd+3 omega) on K.
The latter is independent of azimuth by uniqueness and rotational symmetry.
Physical conormal is k alpha.

Here is an exact, all-mode description of the response for positive h.
Take R=16 and X=B_R minus closure of the complete material. On
\[
 \mathcal V=\{v\in H^1(X):v|_\Gamma=0\}
\]
the field U solves
\[
 \int_X(\nabla U\cdot\nabla\bar v-U\bar v)
 -\langle T_R(U|_{S_R}),v|_{S_R}\rangle
 =\langle \partial_rp-T_R(p|_{S_R}),v|_{S_R}\rangle
 \quad(v\in\mathcal V),                                        \tag{3}
\]
where the complete sphere outgoing Dirichlet-to-Neumann operator has eigenvalues
\[
 (T_R)_\ell=\frac{(h_\ell^{(1)})'(R)}{h_\ell^{(1)}(R)},
 \qquad \ell=0,1,2,\ldots .
\]
Every spherical harmonic is retained. If s_{\ell m} are the spherical harmonic
coefficients of (U-p)|_{S_R}, then outside S_R
\[
 s(r,\omega)=\sum_{\ell,m}s_{\ell m}
             \frac{h_\ell^{(1)}(r)}{h_\ell^{(1)}(R)}Y_{\ell m}(\omega).
                                                                    \tag{4}
\]
This is the complete outgoing extension, with its complete complex FF4 far
field; no angular projection is being substituted. In dimensionless units its
far-field coefficients are
4pi (-i)^{ell+1}s_{ell m}/h_ell^{(1)}(R). In physical units
F_phys=F_dimensionless/k.

Equation (3) is the same full-load formulation in accepted fact
9c6765dbbdd8695f, proof Part I, Sections 0--1. Its full exterior inverse retains
all interior resonances. The right-hand side is independent of c and b under
any deformation chosen to be the identity near S_R. Every neck and junction
reaction is included through the actual space and the whole wall. This exact
specification does not itself estimate the attainable values of alpha.

## 3. The radius control has a fixed, linked physical response

Write v_b for the scalar material-outward normal velocity when b increases at
fixed c,h. On a profile chart it is
\[
 v_b=\frac{\partial_b g}{\sqrt{4g+(\partial_zg)^2}}.             \tag{5}
\]
Indeed the defining function is rho^2-g(z), whose gradient has length
sqrt(4g+g_z^2) on the wall. Differentiating this defining equation gives (5).
On the downstream transition g_b=2b f'(q_+/h^2); on the downstream spherical
part g_b=2b and (5) equals one. At the pole this is understood in the smooth
spherical chart. On the cylindrical middle and the entire upstream part
v_b=0. It is a smooth real nonnegative velocity, with support separated from K.

Let P_D denote the full outgoing Dirichlet solution operator on G, and
Lambda_D=partial_nu P_D its whole-wall conormal operator, with the same normal.
Differentiation of U=0 on the moving wall gives trace -v_b q. Differentiation
of the fixed original plane is zero. Therefore the actual Eulerian derivative is
\[
 W_b:=\partial_b U=-P_D(v_bq),\qquad
 \partial_b\alpha=-[\Lambda_D(v_bq)]|_K.                       \tag{6}
\]
These are the scalar conventions of accepted 9c6765dbbdd8695f, proof
Part I, Section 1. The usual local curvature and material-transport terms
vanish on K because the deformation is exactly zero there. There is no choice
of a new complex trace: the source in (6) is the actual q multiplied by the
one prescribed real velocity (5).

For j=0,1,2 put
\[
 E_j(c,\mu,b)=\partial_\mu^j[\Lambda_D(v_bq)](-cd+3\omega).
                                                                    \tag{7}
\]
The supports are separated, so this is a smooth off-diagonal kernel moment:
\[
 E_j=\int_{\Gamma}\partial_\mu^j
       K_D(-cd+3\omega,y)\,v_b(y)q(y)\,dS_y.                  \tag{8}
\]
Here K_D is the full distribution kernel of Lambda_D; in (8) only its
off-diagonal smooth values occur. It includes the complete radiation response
and all feedback through the connector.

An optional exact check at the historical disconnected reference makes the
same missing column explicit. At h=0,b=3, let beta_+,ell=x_ell+i y_ell and
beta_-,ell=(-1)^ell(x_ell-i y_ell) be the original C045 coefficients and put
gamma_ell=i/[9 j_ell(3)h_ell^{(1)}(3)]. Let T_{+-},T_{-+} be the full
two-center translation blocks in the normalized outgoing bases
h_ell^{(1)}(r_i)P_ell(mu_i)/h_ell^{(1)}(3). In the notation a_{ell mn}
of C045 P(5),
\[
 (T_{+-})_{m\ell}=
 \frac{(2m+1)j_m(3)}{h_\ell^{(1)}(3)}
 \sum_n a_{\ell mn}i^{m-\ell+n}h_n^{(1)}(2c),\qquad
 (T_{-+})_{m\ell}=(-1)^{m+\ell}(T_{+-})_{m\ell}.              \tag{9}
\]
The complete outgoing coefficients t_+,t_- of the radius derivative satisfy
\[
 t_++T_{+-}t_-=-\gamma\,\beta_+,\qquad
 t_-+T_{-+}t_+=0,\qquad
 \partial_b\alpha_0=\sum_{\ell\geq0}\gamma_\ell t_{-,\ell}P_\ell(\mu).
                                                                    \tag{10}
\]
Multiplication by gamma is componentwise. Formula (10) follows from the
actual boundary derivative -q_+ on the expanding sphere, zero trace on the
unchanged upstream sphere, and the same Wronskian as C045. It is not a new
incident field or a truncated coefficient computation. The reviewed old
certificate did not evaluate (10), its mixed derivatives, or a radius interval.
Nor does (10) omit the positive-h connector in (3): it is explicitly only a
diagnostic at h=0. No h-to-zero transfer of b derivatives is asserted.

## 4. The exact new jet and range requirement

At an actual critical root alpha=0 define
\[
 A=\alpha_\mu,\qquad B=\alpha_{\mu\mu},\qquad
 \zeta=B/A,\qquad \chi=\operatorname{Im}\zeta,                \tag{11}
\]
assuming A is nonzero. A and B in this section are local complex numbers,
not obstacles. They retain the fixed latitude coordinate of the unchanged
spherical observation band.

First, there is a useful exact requirement not involving a continuation
parametrization. Choose any starting root with A_0 nonzero and
zeta_0=B_0/A_0, chi_0=Im zeta_0>3.87. At any other simple critical root where
chi=0,
\[
 \operatorname{Im}\frac{(B-B_0)-\zeta_0(A-A_0)}{A}
      =-\chi_0,\qquad
 |(B-B_0)-\zeta_0(A-A_0)|\geq\chi_0|A|.                    \tag{12}
\]
The proof is subtraction of B_0=zeta_0 A_0, followed by division by A.
Thus a large response amplitude or a common complex rescaling of the two
jets does not pay this change. The transverse combination in (12) must have
the required signed imaginary component relative to the actual endpoint A.
If A becomes small, one must retain that actual denominator; no uniform
lower bound along a prospective branch is silently imposed.

For a local regular root branch (c(b),mu(b)) put
\[
 J=\begin{pmatrix}
       \operatorname{Re}\alpha_c&\operatorname{Re}A\\
       \operatorname{Im}\alpha_c&\operatorname{Im}A
    \end{pmatrix}.
\]
If J is invertible, differentiation of alpha=0 and (6) gives
\[
 \binom{c'}{\mu'}=
 J^{-1}\binom{\operatorname{Re}E_0}{\operatorname{Im}E_0}.   \tag{13}
\]
Taking the total derivative of (11) gives the exact real scalar
\[
 \frac{d\chi}{db}=\mathcal R_b,\qquad
 \mathcal R_b=
 \operatorname{Im}\left(-\frac{E_2}{A}
                  +\frac{B E_1}{A^2}\right)
       +\chi_c c'+\chi_\mu\mu'.                            \tag{14}
\]
All quantities are evaluated at the same current physical root. The last two
terms retain the mixed c derivatives and the third latitude derivative of the
actual field. Keeping only E_2, or only a point-value control of E_0, is not
the derivative of the desired quantity along alpha=0.

Consequently a regular branch beginning at b=3 must satisfy
\[
 \int_3^{b_*}\mathcal R_b(c(b),\mu(b),b)\,db=-\chi_0          \tag{15}
\]
before it can reach phase-curvature degeneracy. The same signed change is
necessary along a more generally parametrized root path. A fold of (13)
does not prove that the root set ends; it requires a different continuation
argument, which is also absent.

Equations (12)--(15), with source (5)--(8), locate the first unpaid physical
range. There is no independently justified sign, lower cumulative magnitude,
opposite-sign endpoint, or three-equation degree for it in this probe.
In particular no actual point with alpha=0, A nonzero and chi=0 has been found.

## 5. Two direct tests and their precise failures

The first test was to use the old full inverse and continuity near b=3.
At the disconnected historical seed, C045 supplies its original degree
margin and chi>3.87; the positive-width candidate supplies the stated local
stability at b=3. At a fixed positive h, smooth shape dependence gives local
continuity in b. These mechanisms preserve the strict positive chi margin
in a sufficiently small neighborhood of a starting candidate root.
They supply exclusion there, not the finite change (12). A Neumann upper
bound for the variation also gives only a neighborhood in which the desired
change cannot occur.

The second test was to enlarge the same genuine radius control to 2<=b<=4
and use the linked boundary derivative (6), or the explicit full reference
column (10), to follow the critical set. The body and complete scattering
problem remain well defined on this entire range. But the old certificate
controls c in its narrow original disk and does not enclose this new column
or its radius dependence. It proves neither that a connected component of
alpha=0 reaches either endpoint nor that its chi values straddle zero.
Even local J nondegeneracy at positive h is not part of the previous
positive-width statement; granting it still leaves exactly (14)--(15).
No reproof of a local Jacobian is offered as progress on that range.

The derivative's physical loading cannot be replaced by an arbitrary complex
function: it is v_b q. Nonnegativity of v_b does not turn the complex
off-diagonal moments (8) into signed real quantities. The accepted radiation
identity for Lambda_D controls a Hermitian boundary work and its full
far-field norm. It does not furnish the signed, root-compensated scalar (14).
This is a missing implication, not a claim that the scalar has either sign.

The rank theorem inside accepted 9c6765dbbdd8695f concerns two real point-value
directions supported in a punctured neighborhood of a wall point, without a
uniform quantitative inverse. It asserts neither rank for this prescribed
nonnegative remote axisymmetric radius velocity, nor higher-jet control on
alpha=0, nor the range (15).

As a countercheck on the abstract inference, a real scalar chi_0 exp(t) has
nonzero derivative at every finite t but never reaches zero. This is only a
counterexample to “local rank gives the required endpoint”; it is not a
Helmholtz germ, a model for this physical response, or a counterexample to
any scattering theorem. The physical claim for (1) remains unresolved.

## 6. What a curvature crossing would still leave

At any simple critical circle on the unchanged band write n=r-3 and
U=nV on the actual fluid side. Smooth division and the boundary PDE give
V(0,mu)=alpha(mu), V_n(0,mu)=-alpha(mu)/3. At the root,
Re(V/A) has mu derivative one and n derivative zero. Its real zero set is
locally mu=phi(n) with phi(0)=mu_* and phi'(0)=0.

Every distinct real zero-wall germ entering the fluid through the circle
would have to satisfy the exact identity
\[
 \operatorname{Im}\{V(n,\phi(n))/A\}=0
 \quad\hbox{for an interval of }n>0.                         \tag{16}
\]
The actual spherical Helmholtz equation gives
\[
 \operatorname{Im}\{V(n,\phi(n))/A\}
       =-\frac{1-\mu_*^2}{54}\chi\,n^2+O(n^3).              \tag{17}
\]
This is the old C045 mechanism with its exact factor and with smooth
one-sided scope. It is a necessary obstruction, not a sufficiency test.
At chi=0 all the remaining terms in the actual function (16) must still
vanish identically; no finite list of its derivatives supplies that claim.

Because A is nonzero, the leading transverse term of U is A n(mu-mu_*).
Any second transverse sheet in this simple-root regime would therefore meet
the spherical sheet orthogonally: its meridional tangent is the radial
direction. Thus its proposed exposed-X angle is pi/2, the q=2 branch of
accepted 97a3c2ad3e87809a. The complete later resonance rows, every earlier
state and actual source compatibility remain necessary. No second field has
been assigned through material or hidden fluid.

Even (16) would supply only a local zero wall. A complete different embedded
CB material with connected full boundary and own exterior, a global legal
continuation of its field, and equality of the original full complex FF4
would still have to be constructed. None is supplied here.

## 7. Disposition

The requested new physical phase-curvature arrow has not moved: there is an
explicit legal family and exact linked response, but no attained range.
The exact first unpaid arrow is (15), or an equivalent connected-root-set
degree/sign result for (3), subject to (12). It precedes higher-jet wall
birth and global closure.

Route worth continuing: **no, for this concrete radius-control probe with the
present inputs**. This is the task's bounded stop-loss, not a claim that a
radius path or a different physical mechanism is impossible.

A useful reopening would supply a complete original-load certificate of
opposite phase-curvature signs on the same actual critical-root component,
with the branch kept legal and A nonzero, or a genuine degree theorem for
(Re alpha, Im alpha, chi). Merely adding shape parameters, proving point rank,
or making the field large does not meet that condition. No extra controls,
computation, gate, new actor, or autonomous successor is initiated.
# Source and action ledger for the bounded second-wall probe

Reader: stage11r2a, 2026-10-22 UTC. execution_backend: PHAROS.
This is this round's actual reading, not another reader's whole-source credit.

## Steering and continuity

Read TASK.md first; its exact copy is ASSIGNMENT.md. Read PROBLEM.md,
expert_guidance/GUIDANCE.md (current top and historical remainder in displayed
blocks), and the complete parallel6-advisory-20261022 START_HERE.md and
POLICY.json. Their current 3D counterexample focus supersedes the old
uniqueness-only and two-share text. The task expressly forbids a gate,
mathematical computation, new actors and an autonomous successor. It expressly
instructs a bounded return if the proposed physical family has no new range
control. That is this return's basis.

Read current ROUTES.md's top, including the advisory-six allocation and the
n36 early-return notice. The long remainder was truncated and is not claimed
read. Read the whole X_HISTORY_AUDIT.md and
HISTORY_X_C045_C050_SCREEN.md cards for deduplication. Their original-source
reading credit is not inherited. No C046 theorem is used as a new premise here.

Used the query-memory, obtain-immediate-conclusions, direct-proving and
construct-counterexamples procedures. The new family's geometry, physical
response, root-path test, logical countercheck and failed arrows are kept
together in PHYSICAL_PROBE.md; no routine identity was split into a fact.

Native gm_search and fact_search were used before the probe. Narrow followups
searched C045, phase curvature, critical circles, remote controls and relevant
verification/dead-end records. The targeted hits did not supply a paid
second-wall birth or a remote-radius curvature range theorem. A search is not
a claim that every project finding was read.

Read own old local_memory/notes.jsonl tail during initial recall. It concerned
older source-comparison tasks and was not a premise of this probe. No private
memory was edited, and no other worker's private memory was accessed.

## The previous positive-width candidate and independent scope

Read public/c045_cb_stability/STATEMENT.md, RESULT.md and SOURCE_READINGS.md in
full. Read its PROOF.md Section 1 and Section 6 (lines 1--99 and 566--626).
The latter explicitly claims parameter continuity, not a conormal c-derivative
limit or a unique root branch. The entire old proof was not reread this round.

Read stage11b/public/c045_cb_stability_independent/RESULT.md and the entire
SOURCE_READINGS.md. The task's name SOURCE_SCOPE.md did not exist there;
SOURCE_READINGS.md is the actual source/scope ledger.

Native gm_get retrieved 98077ee02c8cb415. Read its complete claim and evidence
prefix to identify its exact independent-reconstruction scope. The full long
reconstruction evidence was transported by the tool but not independently
reread in this round. Both that finding and ed94f40646303ef3 remain unverified.
No native acceptance or new review of either is claimed.

## Exact historical C045 reading and binding

Original fixed commit: 5afeef3da02a27edf671e3b35f90083fd504ec03.
Original prefix:
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_045/phase034/.
Original root review: 20260917T161254Z_4af9914d032e.

The following were directly read this round from the supplied public copies:

| Object | Actual scope |
|---|---|
| native_phase_034/S.md | All 17 lines |
| native_phase_034/P.md | Lines 1--210, the complete mathematical exposition, with a followup of 190--210 after an output truncation; lines 568--626, the original conormal/degree/ratio output |
| Root RESULT.md | Entire original review |
| physical_audit/AUDIT_NOTES.md | Entire 111-line conditional subaudit |
| sub58 READER_EVENT_DELTA.json | Entire provenance card; used to locate named original binding files |
| native_phase_034/BIND.json | Entire actual binding object |
| native_phase_034/resp1_body.json | Entire actual returned statement and verdict |
| original verification.json | Entire actual verdict object |

The last three were read from the exact named shared public files under
subagents/sub58/review_binding/c045_physical_stability/.
The actual verdict is correct with no critical errors and no gaps for the
original S(A--C). The physical subaudit was conditional; the root review
discharged its upstream infinite-system/arithmetic dependencies.

This round's two cmp calls returned exit zero for the preserved request
statement versus S and preserved request proof versus P. No new raw-request
extraction or private response-proof reading is claimed.
Recomputed SHA256 values:

- S: 4af9914d032e84042669df5ed4f3eb0f8b2d3917edf123f5cb2edd02fe734c63.
- P: f16c270413f9a0cdaae025340937acfa0c7895ca344f56cec05b1e61459d1d18.
- Root RESULT: 4bd2b5d93ccd332704e42e9f8982fa0964a2c2d6fa94f2a9457c8dbdc10289e2.
- Physical audit: e80884323e18ef2da255743f2580f0476b1b9f771e48f6b159252dde45e1c2e0.

The embedded program body P211--567, separate replay records, all machine
audit entries, and other C045 branches were not read in full or executed.
The original degree and phase-curvature margin retain their reviewed credit.
They were not recertified and are not extended to the new b interval.

## Native facts actually used

9c6765dbbdd8695f:

- fact_search located the accepted fact.
- Directly read the theorem and regularity scope, lines 71--114.
- Read its complete internal point-rank/shape statement, lines 194--302,
  the displayed full outgoing form and its context, lines 303--364, and
  the complete actual shape-derivative argument, lines 393--472.
- The proof's scalar pullback convention and full-load derivative, including
  the distinction from an area density and from tangential transport, are
  applied in the new probe. It supplies neither this radius-control rank
  nor a quantitative finite-amplitude range.
- The file contains historical AUTHOR_UNVERIFIED strings inside its accepted
  payload; those strings do not revoke its native fact identity.

97a3c2ad3e87809a:

- Read the full statement through fact_get.
- Used only to retain the exact rational-angle/full-forcing obligation after
  a hypothetical local sheet. The new simple-root observation gives the
  orthogonal q=2 case, not a new all-angle exclusion.
- Its long proof and predecessors were not reread.

The task-supplied e069ec44db95bf21 scope remains the original N/X context;
no new proof of its entrance theorem was attempted. f0504a2b98a31670 and
788781237016f43a were recalled through the old source ledger, not newly
reread or claimed as additional new proof inputs.

No new external theorem was needed or invoked. The old addition theorem and
elliptic literature retain their original source attribution; no fresh
external-paper reading or literature survey is claimed.

## Action and correctness boundaries

No fact_submit or retry; no mathematical computation or certificate replay;
no subagent, native helper, or actor launch; no external message or upload;
no change to controls, ROUTES, TASK, Goal, models, account or fact graph;
no private-memory or GM backing-file edit; no other-project access.

Only public documents in this worker's directory and the mandatory report
under worker_report/stage11r2a are written. Native gm_add/gm_get are used for
publication/readback. Source comparisons and SHA256 operations are document
checks, not mathematical computation.

The installed pharos CLI was invoked with --version; it returned exit 2 and
its command-usage message rather than a version. No installed-version value
is inferred from that failed query. Native Pharos memory/fact retrieval calls
are the actual execution-backend evidence.

The route result is failure to establish a finite physical curvature range,
not proof that the range is unattainable. No mathematical correctness
promotion has occurred.
# Natural return: the physical radius probe has no paid curvature range

execution_backend: PHAROS. Status: ADVICE_ONLY.

The actual proposed family keeps a positive-width connector and the complete
upstream spherical observation band, varies the existing downstream radius
over [2,4], and allows the original separation control over [7,9]. All bodies
are legal CB. The full outgoing variational response retains the fixed
coefficient-one plane, every wall and neck reaction, all modes and FF4.

The radius derivative has exactly the linked trace -v_b q, with explicit real
normal velocity v_b. PHYSICAL_PROBE.md identifies its full outgoing response,
the original two-ball all-mode reference column, and the scalar (14) that
changes Im(alpha_mumu/alpha_mu) along an actual critical-root branch.

No signed or cumulative attainable-range bound for that scalar was obtained.
The old degree/inverse and small-perturbation estimates preserve the positive
curvature margin; the point-value rank theorem does not pay the new range.
Even local nonzero derivative would not prove a zero endpoint.

The first unpaid arrow is a physical root path or degree reaching
alpha=0, alpha_mu nonzero, Im(alpha_mumu/alpha_mu)=0. Its endpoint must satisfy
the scale-sensitive necessary change (12). No such endpoint, second wall,
complete pair, new fact, or general exclusion is claimed. Higher-jet identity
(16), orthogonal q=2 resonance, and whole CB closure remain downstream.

Route worth continuing: **no for this concrete probe with current inputs**.
Park it under the explicit TASK stop-loss. No automatic successor.
