# G1: exclusive entrance patches and independent complete component sources

AUTHOR hostile reconstruction, not final review. Same original k,d,p,
actual CB materials and fields, FF4 normalization and role metadata as
DERIVATION_001. All original targets remain OPEN. No C044 conclusion is
needed for Sections 1-5. Its local chart conclusions enter ONLY Section 6.

## 1. Statement on the unchanged actual object

Let C_v denote ALL nonempty components of O_j=G_j\cl(E), with the color
j retained in v. Put w_v=1_(C_v) U_j, mathematically zero extended, and
mu_v=(Delta+k^2)w_v as a compact distribution. Then:

* Every v has a relatively open patch P_v on the OPPONENT original wall,
  with a small ball B_v contained in G_j, such that

      mu_v|B_v=-q_(3-j) delta_Gamma_(3-j)|B_v,
      mu_z|B_v=0 for every z != v.

  The source density on P_v has two independent real phases.
* For every finite selection of vertices, the real distributions
  {Re mu_v, Im mu_v} are linearly independent. In particular the complex
  distributions {mu_v} are linearly independent.
* Every one of those complete sources is nonradiating at frequency k.

Thus connectedness of a closure-contact graph does not turn vanishing
radiation into vanishing of its actual component sources. Under the
hypothetical pair, radiation already annihilates their full span, while
local source restriction distinguishes every vertex and both phases.
This is an exact necessary structure, not a physical example or an
incompatibility theorem. All hidden overlaps remain in each w_v.

## 2. Compact H1 fields and complete distributions

The own zero extension of U_j is locally Lipschitz. Every point of
boundary(O_j) is on its own zero wall, or on an exposed opponent wall
where continuity from E gives the other zero trace. For every component
C, boundary(C) is contained in boundary(O_j): a ball inside O_j meeting
C lies wholly in C. Thus the own extension vanishes on boundary(C), and
on a fixed enclosing ball

    |U_j(x)| <= L dist(x,boundary(C)), x in C.

Cutting off inside C at distances epsilon and 2epsilon, the derivative
error is bounded by a constant on an interior strip whose measure tends
to zero. The other H1 errors tend to zero by integrability. Mollifying
inside C proves U_j|C in H01(C). Its zero extension w_v is compact H1.
It solves Helmholtz away from boundary(C). This reconstructs the entrance
in M004/E1 without any regularity or finite cell count assumption for C.

For any entire smooth Helmholtz test h, choose a compact smooth cutoff
equal to one near supp(w_v). Distributional integration by parts gives

    <mu_v,h>=<w_v,(Delta+k^2)h>=0.

In particular this holds for EVERY h=exp(-ik theta.x), theta in S^2.
It also holds for the real and imaginary parts of mu_v, since L is real
and their potentials Re w_v, Im w_v are compact. No angular truncation,
freely chosen illumination, or omission of an interior kernel occurs.

## 3. The entrance is exclusive to one vertex, not a graph edge law

Fix x in C_v and a point y in E. Join them by a continuous path inside
connected G_j. Its compact image stays inside G_j. At the first exit z
from C_v, one has z in boundary(C_v) intersect G_j, hence z lies on
boundary(E) intersect Gamma_(3-j). A small wall chart B about z is wholly
contained in G_j. Its opponent-fluid half is connected, meets E and is
therefore entirely E. Its opponent-material half meets C_v and is
therefore entirely C_v. This proves a direct exposed entrance patch.

Consequently, on B, w_v is U_j in the opponent-material half and zero
in the opponent-fluid half. Every other SAME-color w_z is zero there.
Every OPPOSITE-color w_z is also zero there: its only possible own-fluid
half is E, removed in the definition of O_(3-j), and its material half
contains no physical own field at all. This is an exact local statement,
not an assumed equality in hidden fluid.

The outward normal of C_v on this patch is nu_(3-j). Equality on E and
the two-sided true-fluid collar for U_j give

    U_j=0, partial_nu_(3-j) U_j=q_(3-j).

The compact interior extension source is minus its outward derivative,
which proves the local formula mu_v=-q_(3-j) delta. All other mu_z vanish
as distributions on B. DERIVATION_001 proves real phase rank two of this
ACTUAL q_(3-j) on every open subpatch using the original unit plane.

## 4. Linear independence, with both real phases paid

Suppose a finite real linear combination

    sum_v [a_v Re mu_v+b_v Im mu_v]=0

vanishes as a distribution. Restrict it to B_v. It reduces to

    (a_v Re q_(3-j)+b_v Im q_(3-j)) delta=0.

The smooth density therefore vanishes on P_v, and its phase-rank theorem
gives a_v=b_v=0. Apply this to every vertex in the finite selection.
For complex coefficients c_v, restriction of sum c_v mu_v=0 instead
gives c_v q_(3-j)=0 on P_v, and q_(3-j) is not identically zero there,
so c_v=0. This proves the claimed source independence.

This reasoning does not divide by a source at a critical point. It uses
an open patch and accommodates all wall-source nodal and critical sets.
The full graph can contain buried contacts, hidden overlaps and any CB
handles; none alters the exclusive exposed patch for a vertex.

## 5. Global actual-source reading and the first unsupported implication

The component count is finite by the full two-phase Dirichlet bound in
M004. With all vertices included, the exact identities are

    V=sum_(color1) w_v-sum_(color2) w_v,
    mu_rel=sum_(color1) mu_v-sum_(color2) mu_v
          =q_1 delta_Gamma1-q_2 delta_Gamma2.

In hidden common fluid the first identity is U_1-U_2, not zero. In E it
is zero. Each summand already has zero radiation, so farfield cancellation
of mu_rel cannot force cancellation of the summands as distributions.
Indeed the preceding independence proves that mu_rel is a nonzero
distribution as soon as there is a vertex. Its source is nonzero while
its radiation is zero. This is a necessary consequence of the assumed
distinct pair, not a construction showing that such a pair exists.

First unsupported implication in the proposed uniqueness bridge:
vanishing of the whole radiation transform on this finite component
source system implies that a source coefficient vanishes or that two
hidden fields agree. The transform is already zero on EVERY component;
injectivity of local entrance restrictions is a different operator.
Graph connectedness changes neither statement. An actual new source
estimate or source-range exclusion is still required.

Neither establishing equality on all hidden common fluid nor eliminating
hidden fluid alone finishes all CB: strict nesting already has a common
entire exterior and no hidden common fluid, but retains the complete
two-phase shell resonance and original-source matching problem.

## 6. Conditional obstruction to scalar one-wall cancellation

This additional statement uses the conditional C044/E1 geometry from
DERIVATION_002 and its proved consequence that EVERY C_v has an open own
wall face. Also assume that Gamma_1 and Gamma_2 share NO nonempty open
wall patch. This is an explicitly restricted subclass, not general CB.
Then no nonzero finite scalar combination sum c_v mu_v can be supported
on just one of the two original walls.

For example, suppose support(sum c_v mu_v) is contained in Gamma_1.
Every color-1 entrance lies on Gamma_2 away from Gamma_1. Restriction to
its exclusive entrance gives c_v=0 for all color-1 vertices. For a
remaining color-2 vertex choose an open own-wall face A_v. Since there
is no shared open wall patch, A_v contains a smaller open patch in
Gamma_2\Gamma_1. On that patch the only remaining color-2 source is
c_v q_2: distinct same-color closures are disjoint under the assumed
geometry. Thus c_v=0 there too. Exchange colors for the other case.

Therefore the single-wall rigidity test in DERIVATION_002 cannot yield
a contradiction by merely assigning scalar coefficients to these compact
component sources in this subclass: the required nonzero one-wall
residual cannot be made that way. This is a method limitation, not a
uniqueness or nonuniqueness result. Buried shared wall patches are NOT
covered by this added argument and retain both actual densities.

If one instead uses spatial weights chi_v, the exact correction is

    L(chi_v w_v)=chi_v mu_v
             +2 grad(chi_v).grad(w_v)+(Delta chi_v)w_v.

The last two compact volume terms must be kept, including the actual
separate fields in hidden fluid. Omitting them converts the source test
into a different object. No impossibility is asserted for methods that
genuinely control these additional terms.

## Scope, dependencies and reproducibility

Sections 1-5 use only the fixed actual scattering object, smooth own-wall
regularity, connected own exterior, the direct-path argument, complete
M004 H01/spectral reasoning, and DERIVATION_001's phase-rank proof. They
do not invoke C044 or a finite exposed-circle decomposition. Section 6
is separately conditional on the full exposed-contact dependency and
no shared open wall patches. Its geometry is not silently generalized.

Reproduce by restricting all zero extensions to the one entrance ball
before taking L, then testing the proposed linear relations there. Test
nonradiation against all plane directions after applying L to the compact
field. The distinction between these two operations is the main point.
No public retrieval, floating computation, physical counterexample,
new incident measurement, hidden continuation, or verification request.

Verification: FRESH_NOT_SUBMITTED; NOT_FORMALIZED.
Terminal verdict: CHECKPOINT.
