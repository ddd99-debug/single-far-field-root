# R016 P001: plane-gauged nodal cells and the limits of scattering-operator continuation

Terminal verdict: **CHECKPOINT**.

RH_MODE=RETHLAS_ONLY; TERMINAL_DUAL_TRACK. Problem `cb2d/CB2D-R001-20261016`.
Independent P author, with the supplied historical packet only. No current C,
main or R derivation was received. Requested model/effort: gpt-6-astra/ultra;
backend weights UNKNOWN. No independent verification is claimed.

The inherited activation is `CB2D-R016-20261021T012725Z-67a3f6d6`.
Its T0 is 2026-10-21 01:27:25 UTC and its hard end is 07:27:25 UTC.
This author stage does not reset that clock or end R016.

## 1. Exact hypotheses, outcome and original-source contact

Fix the original k>0 and d in S1 before choosing either material, and put
p(x)=exp(ik d.x), with coefficient exactly one. Materials are the original
bounded, connected smooth Jordan interiors, with their own connected exteriors.
The actual fields U_j=p+s_j vanish on every original wall; only s_j is outgoing.
The measured output remains the complete complex far field with prefactor
exp(i*pi/4)/sqrt(8*pi*k*r). No additional physical incidence is used.

Starting from an arbitrary hypothetical distinct equal-data pair, the supplied
complete geometry proof gives either a strict nested annulus or the complete
bounded cells V of Q_j=G_j minus closure(E). On each nonempty V, the actual
U_j is nonzero, is in H0^1(V), has bounded first derivatives up to the finitely
many smooth sides and vertices, and solves (Delta+k^2)U_j=0. Hidden common
fluid stays in each appropriate Q_j; the two fields there are not identified.
The whole spectral kernel is retained. Its dimension is never set to two.

The new necessary condition derived here is

\[
 \min_V\Re(e^{-i\alpha}\bar p U_j)<0<
 \max_V\Re(e^{-i\alpha}\bar p U_j),\qquad \alpha\in\mathbb R.       \tag{1}
\]

Min/max mean existence of interior values of each sign, not attainment on
an open set. In particular, at some actual fluid point in every such V,

\[
 \Re(\bar p s_j)<-1,\qquad |s_j|>1.                              \tag{2}
\]

**The first step using nonautomatic information from the fixed unit plane**
is the equality Re(bar p U_j)=1+Re(bar p s_j). It turns the gauge oscillation
in (1) into the absolute, physically normalized interference threshold (2).
No incoming angular atom has been placed in L2. A variable or optimized
incident field would not give this fixed threshold. The PDE part of (1)
itself applies to all complete Dirichlet eigenfields and is not advertised
as a source exclusion.

The tempting next implication, that an actual scattered field always has
|s|<=1, is **false**. Section 4 and the exact rational certificate show it
fails already for the original plane scattering by the disk of radius 2/k.
That computation is a single-obstacle diagnostic, not B or a new disk-pair
research program.

A genuinely different second attack uses angular analyticity, reciprocity
and unitary scattering. Section 5 reconstructs their exact consequence for
the original directional atom. Section 6 gives an infinite-rank analytic
countermodel to the proposed continuation step, even with trivial far-field
kernel and the supplied strict single-column radiation-matrix property.
That countermodel is not asserted to arise from any obstacle.

Neither attack closes U, B, N2 or X2. They identify two concrete failed
implications and a general actual-cell necessity; they do not repackage the
old kernel/source distance as a new exclusion.

The gauge equation itself was already present in R015 P001. The different
step here is the sign test, its zero-conormal consequence and the transverse
quadratic distributional test, followed by an actual source countercheck.
Project-wide and literature novelty of these observations is UNKNOWN.

## 2. Dependencies actually reconstructed

All local paths and hashes are in READING_LEDGER_001.json. In particular:

* `R001_BOUNDARY_ORDER.md`, sections 2--4: the weighted harmonic frequency
  proof and the three-dimensional harmonic lift of the planar Helmholtz
  equation were read. The positive normal multiplier is obtained by the
  inward shifted center, and the dyadic product is bounded. This supplies
  finite nonzero boundary jets without analytic walls.
* `R001_GEOMETRY.md`, sections 3--8, with `R001_ERRATA.md`: finite boundary
  order excludes accessible tangency and propagates an exposed common arc;
  compactness then makes the transverse accessible graph finite. Disjoint
  closed materials would permit global physical gluing and contradict
  outgoing uniqueness. The filled hull has one piecewise smooth Jordan wall.
* `R001_ACTIVE_CELLS.md`, sections 3--8: no accessible switching gives strict
  nesting. Otherwise each full Q_j component is a bounded Lipschitz Jordan
  cell with angles in (0,pi). Its complement argument and finite arc graph
  give the full components, including hidden fluid. Actual-field regularity
  and zero traces give H0^1. These are the precise carrying geometric facts.
* `R001_FULL_SOURCE.md`, complete: the material-to-fluid source sign, Green
  identity, optical constant 1/(8*pi), and strict translation/rotation
  radiation argument were checked. The strict matrix is a single-field
  property, not a two-wall contradiction.
* `R015_P001.md`, `R015_P002.md`, `R015_MAIN003.md`, `R015_R004.md`, complete,
  after retrieving the portions truncated in initial tool output. The
  incoming Gram remains indefinite after atomic subtraction. The source
  criterion retains all modes and both hidden-fluid copies. The inner-wall
  pairing and the exact-kernel jump are not discarded. These are route
  exclusions and scope controls, not premises proving the new half-plane
  lemma. The circular source formula is reconstructed in section 4.

The R015 REPORT, PROOF_INVENTORY and REVIEW_SCOPE were read before these
targeted bodies. Their labels are not proof substitutes. R013 finite fibers
are not used or re-proved. R015 MAIN004 was not supplied/read as a proof body
and no new formula of that author-only stage carries this argument.

Basic analytic ingredients are Green's formula, the original forward
well-posedness, Rellich/UCP, and the supplied actual boundary regularity.
The displayed new implications are proved below. NIST definitions/series
used for the circular certificate are identified and derived in
DISK_CERTIFICATE_DERIVATION_001.md. No external research theorem is imported
from a search abstract or an uninspected paper proof.

## 3. First attack: a half-plane is impossible for a complete plane-gauged cell

### Lemma and hypotheses

Let V be a nonempty bounded connected domain with finitely many smooth boundary
arcs, with the smooth nested case or the finite corners described above. Let
0!=w in H0^1(V;C) solve (Delta+k^2)w=0, and suppose w and its first derivatives
are bounded up to the sides and vertices, as they are for the actual fields.
For every alpha, the real function

\[
 a=\Re g,\quad b=\Im g,\qquad
 g=e^{-i\alpha}e^{-ikd\cdot x}w
\]

takes both signs in V. In particular the compact set g(closure(V)) is not
contained in any closed half-plane through zero. Its convex hull contains
zero in its two-dimensional interior.

### Proof, including normal zeros and vertices

The exact equations are

\[
 \Delta a=2k\partial_d b,\qquad
 \Delta b=-2k\partial_d a,\qquad a=b=0\text{ on }\partial V.       \tag{3}
\]

Suppose a>=0. At every open smooth side the outward derivative satisfies
partial_n a<=0. Integrating the first equation, with the zero trace of b,
gives

\[
 \int_{\partial V}\partial_n a
       =2k\int_{\partial V}b(d\cdot n)=0.                         \tag{4}
\]

To justify (4) at a corner, excise radius-epsilon disks there. The added
arc length is O(epsilon) and both gradients are bounded; their flux tends
to zero. There is no point source. The nonpositive side derivative therefore
vanishes on every open side, including any original q-zero points by
continuity. We have not divided by q or assumed that it has a sign.

Extend a,b by zero to the plane, denoting the extensions by a0,b0. A zero
value trace gives no derivative-of-delta term; the zero normal derivative
just proved gives no surface term in Delta a0. The complete distributional
equation is thus

\[
 \Delta a_0=2k\partial_d b_0\quad\hbox{on }\mathbb R^2.           \tag{5}
\]

Choose e perpendicular to d, |e|=1, and test (5) with (e.x)^2 times a smooth
cutoff equal to one on a neighborhood of closure(V). Since Delta(e.x)^2=2
and partial_d(e.x)^2=0,

\[
                         2\int_V a=0.                            \tag{6}
\]

The cutoff creates no terms on the support of a0 or b0. Nonnegativity makes
a=0. The second equation of (3) now says Delta b=0, and testing it with
b in H0^1 gives b=0. This contradicts w!=0. Replacing a by -a excludes
nonpositivity. Rotating by alpha proves all directions. Separation of a
compact convex set gives the final convex-hull assertion. QED.

### Application and scope

Apply the lemma separately to the actual U_j on every complete V. A real
phase combination of U_j cannot be identically zero on an open fluid patch:
UCP and the original plane plus O(r^-1/2) asymptotic would make a fixed
nonzero combination of cos(kt) and sin(kt) decay along x=td. Thus the field
is certainly nonzero on each such cell; no kernel basis is selected.

For alpha=0, (6)'s contradiction gives an interior point where Re(bar p U_j)<0.
Using the actual p with |p|=1 proves (2). In fact the convex hull of the
values bar p s_j over closure(V) contains -1 as an interior point. This is
stronger than merely finding a point with |s|>1, but it is a necessary
condition, not an exclusion of any unbounded general geometry class.

A conditional exclusion follows: if a complete nonempty candidate cell of
an equal-data pair had |s_j|<=1 everywhere, it could not exist. An even weaker
assumption, Re(bar p U_j)>=0 there, suffices. Neither assumption is part of
the original problem, and neither is silently added to N2 or X2.

### First sign failure

An outgoing Helmholtz field has no relevant maximum-modulus principle.
The next proposed line

    actual full-wall scattering, |s|=1 on its wall, s->0 at infinity
       ==> |s|<=1 throughout its exterior

is tested, not assumed. The following complete actual disk calculation
refutes that line. The sign route therefore stops; it is not repaired by
deleting the interior oscillation or introducing a free normal source.

## 4. An actual original-plane disk disproves that amplitude bound

Rotate/scale coordinates only for this diagnostic: k=1,d=e1, D=B_2(0).
For arbitrary original k,d restore the physical disk radius 2/k and the
forward point (2/k)d. There is no incident-amplitude rescaling.

With m=|n| the exact actual exterior solution for a disk of radius a is

\[
 U_a(r,t)=\sum_{n\in\mathbb Z}i^{|n|}
 \left[J_m(r)-\frac{J_m(a)}{H_m^{(1)}(a)}H_m^{(1)}(r)\right]e^{int}.
                                                                    \tag{7}
\]

Every bracket vanishes at r=a and its second term is outgoing. Separation
and exterior uniqueness identify this as the original solution. The full
Fourier sum is used. From JH'-J'H=2i/(pi*r),

\[
 q_{a,n}=-\frac{2i\,i^{|n|}}{\pi a H_m^{(1)}(a)}.                 \tag{8}
\]

The actual source is determined by the original plane, not chosen. At a=2,
t=0 define

\[
 S=\frac1{H_0^{(1)}(2)}+2\sum_{n\ge1}\frac{i^n}{H_n^{(1)}(2)},
 \quad Z=\Re(e^{-2i}q_2(2,0))
       =\frac{\cos2\,\Im S-\sin2\,\Re S}{\pi}.                 \tag{9}
\]

Exact rational interval evaluation, with an analytic bound on every omitted
mode, returned

\[
       -0.04734456\ \le Z\le\ -0.04153556 < -0.04.              \tag{10}
\]

The decimal endpoints are outward rounded from rational bounds; the exact
fractions and all predicates are in DISK_OVERSHOOT_RAW_001.json. The source
code, derivation of the series, all tails, and the unsuccessful first
arithmetic attempt are preserved. No floating-point fit supports (10).

Since s=-p on the actual wall and partial_r s=q-ik(d.nu)p,

\[
 \left.\partial_r|s|^2\right|_{(2,0)}=-2\Re(\bar p q)=-2Z>0.    \tag{11}
\]

Smoothness therefore gives |s(r,0)|>1 for all sufficiently small positive
r-2. Also Re(bar p U) has negative inward-to-fluid derivative Z at that
point. The very overshoot required by (2) is compatible with a perfectly
legal original single obstacle. This is not a second zero wall, an exact
counterpair, or a near-root. It refutes the proposed universal sign input
and nothing stronger.

## 5. Different attack: can angular analyticity and unitarity propagate one column?

This attack changes from spatial amplitude to the full mathematical
scattering operator. Its extra input directions are analytical tests and
unknown forward solutions, never additional observed data.

For a legal obstacle let F_D(t,a) be its far-field kernel with incident
direction a, and let calF_D act by integration with measure da. For smooth
Herglotz test density g, the incident Fourier coefficient is pi*i^|n|*g_n
in each incoming Hankel channel, while the outgoing coefficient is

\[
 \pi i^{|n|}\left[g_n+\frac{i}{4\pi}(\mathcal F_D g)_n\right].
\]

The zero full-wall trace and the exact outgoing/incoming Wronskians make
the incoming and outgoing squared norms equal. Consequently

\[
 \mathcal S_D=I+\frac{i}{4\pi}\mathcal F_D,
 \qquad \mathcal S_D^*\mathcal S_D=I.                            \tag{12}
\]

Polarization gives this operator identity from norm equality. The kernel
is smooth, hence calF is compact on L2. Thus S is Fredholm of index zero;
the isometry is onto and unitary. Equivalently

\[
 \frac{\mathcal F_D-\mathcal F_D^*}{2i}
              =\frac1{8\pi}\mathcal F_D^*\mathcal F_D.           \tag{13}
\]

No delta is used in an L2 norm calculation. Equation (12) extends to
distributions as identity plus a smoothing operator. The physical unit
plane is precisely the distribution delta_d. Equal measured columns mean

\[
 \mathcal F_1\delta_d=\mathcal F_2\delta_d=f,
 \quad (\mathcal S_2^*\mathcal S_1-I)\delta_d=0.                 \tag{14}
\]

The equality is evaluation of smooth kernels at d, not a finite incoming
Gram or a square-summability claim.

The bilinear Green identity in the supplied full-source normalization is
integral_Gamma f_v q_alpha=F_v(-alpha) for outgoing v. Apply it to the
actual scattered field for direction beta, whose trace is -p_beta. The
source formula then gives

\[
                 F_D(t,a)=F_D(a+\pi,t+\pi).                      \tag{15}
\]

Here angles are understood modulo 2*pi. Thus (14) also fixes the reciprocal
row. Dependence on each direction is real analytic: the incident boundary
trace is analytic with uniform differentiated bounds on the compact wall,
and the fixed-frequency forward solution operator is bounded and linear.
The far-field integral has the same property in observation angle.

Locally in angular coordinates, a kernel difference T=F_1-F_2 that vanishes
on the column a=d and the reciprocal row t=-d factors as

\[
                  T(t,a)=(a-a_0)(t-t_0)\,G(t,a),                \tag{16}
\]

where a0 is the angle of d and t0=a0+pi. Analytic division proves this
in local angular charts; it does not make G zero. There is no global
angular polynomial assertion.

The attempted global step is that (12)--(16), compactness and analyticity
force T=0, and hence offer a route toward general uniqueness. The next
section tests that implication with all angular modes retained.

## 6. Exact infinite-rank countermodel to that continuation step

Set d=0 in angular coordinates. Use the real orthonormal basis

\[
 e_0=(2\pi)^{-1/2},\quad c_n(t)=\pi^{-1/2}\cos nt,
 \quad s_n(t)=\pi^{-1/2}\sin nt,\quad n\ge1.
\]

Define a unitary diagonal S_1 by eigenphases tau_0=pi/2 and
tau_(c,n)=tau_(s,n)=2^(-n^2-10). Define S_2 with exactly the same phases
except tau_(s,1) is doubled. Put F_j=(4*pi/i)(S_j-I).

These statements are exact, with no numerical parameter solving:

1. Each S_j is unitary. Its F_j is compact, normal and injective because
   every phase lies strictly between 0 and pi. In particular this is not
   a finite-rank model with an unphysical infinite-dimensional nullspace.
2. The full kernels are sums of coefficients A_l=-4*pi*i*(exp(i*tau_l)-1)
   times e_l(t)e_l(a). Their Gaussian decay in the index makes them analytic
   in both complex angular variables, uniformly on every bounded imaginary
   strip. There is no truncation or hidden angular tail.
3. Each basis function changes under t->t+pi by its parity sign. Thus each
   rank-one term, and hence the complete kernels, obeys (15). The phases
   also make (13) hold on the whole L2 space, not just in the measured column.
4. Since s_1(0)=0, F_1 delta_0=F_2 delta_0 exactly, although F_1!=F_2.
   The common column is nonzero. The input coefficient of delta_0 is one.
5. The common column is

\[
 f(t)=A_0/(2\pi)+\pi^{-1}\sum_{n\ge1}A_{c,n}\cos nt.           \tag{17}
\]

For every phase in (0,pi), both Re A_l=4*pi*sin(tau_l) and
Im A_l=4*pi*(1-cos(tau_l)) are positive. Write f(0)=A+B and f(pi)=A-B,
with A the constant plus even terms and B the odd terms. Both A and B
have strictly positive real and imaginary parts. Therefore

\[
                    |f(0)|^2-|f(\pi)|^2=4\Re(\bar A B)>0.       \tag{18}
\]

Even the supplied strict single-column translation/rotation condition
survives. For any center o let f_o=exp(ik theta.o)f, w=1-d.theta,
Aop=ik*w*f_o and Hop=partial_t f_o. A zero 2-by-2 radiation Gram would give
Hop=zeta*Aop. Periodic integration of Hop*conj(f_o) makes zeta real,
because integral w|f|^2>0. The resulting differential equation forces
partial_t|f_o|^2=0, contrary to (18). The two diagonal energies are positive
as well. Hence those known strict inequalities do not remove this model.

**Scope of the countermodel.** This is a counterexample to an operator-only
logical implication. No normal density q, smooth Jordan wall, complete
spatial Helmholtz field or interior source realization has been supplied
for either kernel. It is not B and not evidence that B exists. It does show
that analyticity, reciprocity, full unitarity, injectivity, all tails and
the known single-column strictness cannot by themselves propagate the
original column. A proof must use further spatial information from the
actual common walls. Finite fibers of physical obstacles would not apply
to this abstract family, and are not contradicted.

## 7. First open arrow, failures and precise status

The two executed attacks fail at distinct, explicit lines:

* The spatial route's proposed universal |s|<=1 bound is false for an actual
  unit-plane disk, by (7)--(11). The new oscillation lemma remains valid.
* The operator route's propagation of one atomic column from analyticity,
  reciprocity and unitary flux is false at that level of assumptions, by
  (12)--(18), even after the stated additional strictness checks.

**One first open arrow:** obtain an additional consequence of the *actual
complete spatial source and wall geometry* that excludes the phase-surrounding
cell in (1), despite the physical overshoot (11) and the operator nonuniqueness
mechanism (17). Neither discarded sign nor abstract angular continuation
supplies this consequence. It is not replaced by a renamed source distance.

| Object | State at this author freeze |
|---|---|
| U | OPEN: no complete original uniqueness proof |
| B | OPEN: no exact original-plane counterpair |
| certified near-root | NONE |
| general N2 | OPEN; (1)--(2) apply to the whole strict nested annulus |
| general X2 | OPEN; (1)--(2) apply separately to every complete actual cell |
| X0 | Unchanged; no new completion |
| M | Unchanged; no new completion |
| new scoped author result | Gauge half-plane exclusion / necessary original interference overshoot |
| exact computation | Single-disk sign certificate, not a paired endpoint |
| diagnostic | Infinite-rank analytic unitary countermodel, no physical realization |
| independent acceptance | None for this stage; no fresh nonauthor rebuild yet |
| whole-problem verifier / Lean | Not invoked; no complete blueprint exists |

No actual pair has been engineered, no representation coefficient has been
used as a physical load, and no local spectral tool is counted as main success.
There is no near-root radius, geometry iteration, cumulative cost certificate
or endpoint to claim. Nothing here deletes a volume forcing, an inner-wall
source, a normal zero or a hidden-fluid field.

## 8. Reproduction and freeze boundary

Reconstruct the supplied full geometry chain before applying section 3 to X2.
Check (3)--(6) with the actual normals and the transverse quadratic test.
Recompute (8) directly from the Wronskian, then run the exact interval source
and compare its saved JSON. The complete tail proof is in the companion
derivation. Reconstruct (12) from incoming/outgoing Hankel flux; check the
rank-one expansion and every phase in section 6 algebraically. No sampled
directional data or omitted-tail estimate is used in that example.

The result files are the authorized record. No native-memory success, Git,
Goal, service operation, permission change, nested model, global skill read,
control-state write, publication or round shutdown is asserted. This first
substantive draft was prepared independently before any current C/main exchange.
Stage completion is not round completion; further allocation and any two-fresh
full-chain review belong to the coordinator.
