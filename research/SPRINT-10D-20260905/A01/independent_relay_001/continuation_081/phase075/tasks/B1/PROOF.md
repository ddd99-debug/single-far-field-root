# C081 B1: global pocket Cauchy matching for an arbitrary actual pair

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Bounded support author; no verifier call.
The original theorem remains unresolved. This is a structural reduction and an
exact hostile test of the attempted spectral realization arrow.

## 1. Exact hypotheses and imported dependency

Fix the original k>0 and d in S² and p(x)=exp(ik x·d), with coefficient one.
Let D1,D2 be bounded open one-sided C-infinity subsets of R³, each with connected
exterior Gj=R³\closure(Dj). All allowed obstacle and boundary components are
retained. Let Uj=p+sj be their actual whole-wall sound-soft total fields, with
sj outgoing. Assume their full complex far fields are identical. Let E be the
unbounded component of G1∩G2. Rellich and unique continuation give U1=U2 on E;
write this common restriction U. Equality elsewhere is NOT assumed.

The single non-elementary carrying dependency is the exact exposed-contact
statement proved in full in
`results/c018_original/C018_NATIVE_LEAD_001/phase_033/P.md`, beginning
“Exposed component rigidity for the original physical pair.” Its full
finite-boundary-order, tangent-sheet, parallel-contact, component-propagation,
and transverse-circle arguments were read; the old verdict is not a premise.
In precisely the physical class just stated it says:

* Every point of ∂D1∩∂D2∩∂E either has locally identical walls with identical
  obstacle sides and exterior half-chart in E, or is a transverse intersection.
  Exposed opposite-normal tangency is impossible.
* The first set is a finite union of complete shared connected boundary
  components.
* The transverse set T is a compact smooth one-dimensional embedded manifold
  without boundary, hence finitely many circles. Each circle has constant
  angle in πQ∩(0,π).

Only the local contact alternatives and compactness of T are needed below.
In particular T is NOT assumed empty. The phase033 no-T nested reduction is
not used to delete this case.

The elementary PDE foundations used in the carrying proof are: smooth
Dirichlet solutions are smooth up to a smooth wall; Helmholtz solutions are
real analytic in their open domain; a zero open set propagates in a connected
domain; equality of full outgoing far fields implies equality in E; and
sj(x)=O(|x|⁻¹) uniformly at infinity. The spherical-harmonic/unique-continuation
proofs of these statements are included in the carrying proof and were read.

## 2. The filled union and ALL pockets have controlled local geometry

Define the compact filled union K=R³\E and its open interior O=int(K). For each
j define the bounded open set

    Pj = Gj \ closure(E).

Call the connected components of Pj its pockets Ωj,α. A pocket contains all
portions of the other obstacle and hidden common fluid that belong to that
component; it is NOT defined as a component of Dj'\Dj alone.

**Claim 2.1.** K=closure(O). The boundary of E is piecewise C-infinity
Lipschitz, with possible nonsmooth edges only on T. Each Pj is a finite disjoint
union of bounded connected Lipschitz pockets. Their boundaries are smooth
away from T and have ordinary two-face wedge charts at T. The closures of
different pockets for a fixed j are disjoint.

**Proof.** Any point of ∂E belongs to ∂D1∪∂D2: away from these walls a small
ball either lies inside an obstacle or in one common-fluid component, and
cannot contain a boundary point of E. At a point on only one wall, a smaller
chart is its smooth exterior half-chart, which is connected and meets E, and
therefore belongs to E. At an exposed common point with parallel normals, the
carrying result gives the identical-wall half-chart. At a transverse point,
take smooth defining functions a,b positive on G1,G2, respectively. Their
gradients are independent. With a third coordinate along the intersection,
the inverse function theorem identifies the local common exterior with
{a>0,b>0}. This quadrant is connected and meets E, so it is exactly the local E
side. Its complement is locally the union {a≤0}∪{b≤0}. The direction given by
the sum of the two unit positive gradients has positive derivative for both
functions. In a graph chart along that direction the E boundary is the maximum
of two smooth graph functions, a Lipschitz graph. Both sides have nonempty
interior up to their common boundary. These local descriptions prove regular
closedness of K and the asserted boundary geometry.

At a boundary point of Pj strictly inside K, the only defining wall is ∂Dj,
and the Pj side is its smooth exterior half-chart. At a point in ∂E∩Gj, the
point lies only on the other obstacle wall; locally Pj is the opposite smooth
half-chart to E. A point of ∂E belonging only to ∂Dj, or to a locally common
identical wall, has no Pj points in a small chart and is not on ∂Pj. Finally,
at a transverse point the local P1 side is {a>0,b<0}, and the local P2 side is
{a<0,b>0}. Each is a wedge intersection of two transverse half-spaces after a
smooth coordinate change, hence a Lipschitz domain. No opposite-face cusp is
present. These cases exhaust ∂Pj.

The aggregate boundary ∂Pj is compact and covered by finitely many such charts,
each of which has connected local Pj side. Each pocket has a boundary point
and therefore meets a chart. A chart can meet the boundary of only one pocket,
because its whole Pj side is connected. This proves finiteness. If closures
of two pockets met, a chart at a common limit point would again connect them,
which is impossible. Each component is therefore itself a bounded Lipschitz
domain. This argument allows every original component and every hidden
common-fluid component. ∎

For a pocket Ω=Ωj,α define its exterior interface

    A = ∂Ω ∩ ∂E ∩ Gj.

This is a relatively open smooth portion of the OTHER original wall and
contains neither common exposed wall pieces nor T.

**Claim 2.2.** Every nonempty pocket has a nonempty relatively open interface A.

**Proof.** Join a point of Ω to a far point of E by a path in connected Gj.
The path is compactly contained in Gj, so it stays a positive distance from
∂Dj and in particular from T and every common exposed wall. Perturb its
remaining crossings of the smooth ∂E patches transversely. Its first passage
from Ω to E crosses a point q∈∂E∩Gj, where the local two sides are precisely
Ω and E. This supplies an open interface patch. Equivalently, a connected
component Ω with no such patch would be both open and relatively closed in
Gj, contrary to the nonempty far exterior. ∎

## 3. Every actual pocket is a finite-dimensional spectral extension problem

Let V_k(Ω) be the real Dirichlet eigenspace

    {v∈H0¹(Ω;R): ∫Ω ∇v·∇φ = k²∫Ω vφ for all φ∈H0¹(Ω;R)}.

**Claim 3.1.** The actual v=Uj|Ω lies in V_k(Ω)+iV_k(Ω), and Re v, Im v are
linearly independent over R. In particular dim_R V_k(Ω)≥2.

**Proof.** On ∂Ω∩∂Dj the trace is the original zero Dirichlet trace. At a
boundary point in Gj∩∂E, Uj is a genuine two-sided solution; its values from E
equal the other physical field and tend to that field's zero trace on its
wall. Hence Uj is zero there too. At the seam the original zero trace applies.
The smoothness of Uj up to its own wall and the bounded pocket give H¹
regularity. The zero trace on this Lipschitz pocket means H0¹ membership. Its
interior equation yields the displayed weak eigenvalue equation by density.

If c Re v+s Im v vanished on Ω for real c,s not both zero, the same real
combination of the actual Uj would vanish throughout connected Gj by interior
unique continuation. On the ray x=rd it equals
c cos(kr)+s sin(kr)+O(r⁻¹). Choose an unbounded sequence of r where the first two
terms equal sqrt(c²+s²)>0. This contradicts the alleged zero solution. Thus the
two actual real eigenfunctions are independent. No new incidence or amplitude
normalization was introduced. ∎

The eigenspace is finite-dimensional. Indeed the eigenvalue identity gives
||∇v||²=k²||v||². An infinite L²-orthonormal sequence in V_k would be bounded in
H0¹. Extend by zero into one fixed box. The elementary compactness of bounded
H0¹ subsets in L² follows, for example, by approximation by averages on a
finite grid of cubes: the L² error is at most C h ||∇v||, while the averages
range in a finite-dimensional space. This contradicts the orthonormal
sequence's pairwise L² distance sqrt(2).

For A as above and νΩ outward from Ω, define the real linear trace map

    T_A: V_k(Ω) → C-infinity(A),     T_A v = ∂νΩ v|A.

Local boundary regularity gives the stated smooth trace away from seam
endpoints; equivalently one can use weak conormal traces.

**Claim 3.2.** T_A is injective, even after restriction to any nonempty open
patch A'⊂A.

**Proof.** If both Dirichlet and Neumann traces of an eigenfunction vanish on
A', extend it by zero across a small smooth wall patch. Green's formula shows
that this extension solves (Δ+k²)v=0 distributionally through the patch: both
possible boundary terms vanish. Elliptic regularity and interior analyticity
make it an analytic solution which is zero on the other open half-chart, so
it vanishes on an open subset of Ω. Interior unique continuation in connected
Ω gives v=0. This proof does not require an analytic boundary. ∎

Let νE point outward from E into K. The actual exterior Cauchy datum to be
matched is

    g_A = -∂νE U|A.

On A, νΩ=-νE, and the actual Uj is smooth through A. Consequently

    g_A ∈ T_A(V_k(Ω)) + i T_A(V_k(Ω)),                 (CM)
    T_A(Re v)=Re g_A,  T_A(Im v)=Im g_A.

The real and imaginary parts of g_A are independent on every nonempty open
interface patch, by Claims 3.1–3.2. The same single coefficient vector in a
real eigenbasis must match on ALL components of A. Separate local fits do not
constitute (CM).

This is a genuine finite-dimensional unknown with an infinite family of
whole-interface equalities. One may determine candidate eigenbasis
coefficients from one patch because of injectivity, but the rest of the
interface must still be checked. A finite projection or small residual is
not substituted for (CM).

## 4. The Cauchy condition is sufficient, in its exact auxiliary geometry

Here is the converse with its hypotheses visible. Start with a compact regular
closed K whose exterior E is connected and whose boundary has the piecewise
smooth local charts established in Section 2. Choose an ORIGINAL admissible
smooth obstacle D⊂K, and suppose G_D\closure(E) consists of finitely many
bounded Lipschitz pockets with exactly those local interface charts. Supply an
actual exterior Helmholtz field U_E=p+s on E, zero on its whole boundary and
with s outgoing. In the forward application U_E is the actual common
restriction; the converse does not permit arbitrary boundary control.

Assume for every pocket Ω there is vΩ∈V_k(Ω)+iV_k(Ω) with

    ∂νΩ vΩ = -∂νE U_E on the ENTIRE AΩ=∂Ω∩∂E∩G_D.

Set U_D equal to U_E on E and vΩ in each pocket. Values on the internal
interfaces are zero on both sides. The zero traces give an H¹_loc glued
function; on each smooth internal interface the conormal terms cancel by
the displayed identity. Every test function compactly supported in G_D stays
a positive distance from ∂D and therefore from all seam endpoints. The local
gluing calculation suffices to show (Δ+k²)U_D=0 throughout G_D. There is no
unexamined curve source in G_D. Elliptic regularity then gives a genuine
smooth Helmholtz solution there. Its trace on the original smooth whole ∂D is
zero: this holds on every wall face and hence in the H¹ trace sense; boundary
regularity upgrades it to the usual physical condition. Near infinity its
incident field is exactly p and its scattered field is the supplied outgoing
s. Exterior uniqueness identifies it with the actual sound-soft solution of
D. The usual proof integrates the imaginary Green identity on a truncated
exterior, obtains zero far-field norm for a difference of two such solutions,
then uses Rellich and continuation in connected G_D.

Apply this simultaneously to D1 and D2 with the same U_E. Therefore, for
geometries satisfying these charts, whole-interface condition (CM) on all
pockets is necessary and sufficient for the original smooth obstacles to
have the supplied full complex data. It is not sufficient merely to have
the right Dirichlet eigenvalue, its multiplicity, a local wall, or finite
angular agreement. K is an AUXILIARY hull and is not silently claimed to be
an admissible smooth obstacle when T is nonempty.

## 5. Hidden branches and common-core sources remain present

Let F0=1_E U, let Fj be the actual Uj extended by zero into Dj, and let
wj,α=1_Ωj,α Uj. All these are H¹_loc; the w's are compactly supported. Then

    Fj = F0 + Σα wj,α                                      (1)

holds as an exact function and distribution identity. Write L=Δ+k².
For a zero-trace field v on a domain Q its zero extension has

    L(1_Q v) = -(∂νQ v) dS_∂Q.                             (2)

This sign follows directly from Green's identity against a compact smooth
test. In the forward physical case all face gradients are bounded, so
removing a shrinking tube around a seam leaves a vanishing flux error; no
edge measure is suppressed. General weak conormal notation gives the same
identity for the converse.

Set μ0=-(∂νE U)dS_∂E. With nj outward from Dj, (1)–(2) give

    μj := (∂nj Uj)dS_∂Dj
        = μ0 - Σα (∂νΩj,α Uj)dS_∂Ωj,α.                    (3)

On each artificial exterior interface A, the pocket term cancels μ0 by
(CM). On a buried actual wall, νΩ=-nj, so the pocket contribution is the
PLUS physical source (∂nj Uj)dS. On an exposed own wall not facing a pocket,
μ0 remains the actual source. Thus the overlap core and common physical
sources have not been deleted.

Every bounded common-fluid component H lies inside one Ω1,α and one Ω2,β.
There F0=0, F1=v1,α, and F2=v2,β. The two eigenfields are not assigned equal
values or Cauchy data. Their difference is an actual hidden-branch difference.
Equation (3) remains valid whether it vanishes or not. In the interior of
D1∩D2 both actual zero extensions vanish; their surrounding core-wall sources
still occur in (3).

Each nonzero wj,α gives a nonzero compact nonradiating source Lwj,α. It is
nonzero because otherwise w would be an entire Helmholtz solution vanishing
near infinity. Its pairing with every entire Helmholtz test q is zero, by
inserting a cutoff equal to one on its compact support and moving L to q.
This cancellation is exact, but neither discards μ0 nor supplies (CM).

## 6. Exact hostile pair: multiplicity ≥3 but the physical Cauchy test fails

This construction uses genuine smooth obstacles and actual coefficient-one
plane-wave scattering in the test. The two obstacles are NOT claimed to have
the same data. Their exact inequality refutes the spectral-only implication.

Use dimensionless radii for a moment. Put

    δ=5π/4,
    a=(-δ+sqrt(δ²+4δ-4))/2,       b=a+δ.

Since δ>1, the radicand exceeds δ², so a>0 and b>a. Direct algebra gives
1+ab=δ. At the original k choose the balls D_in=B_(a/k)(0) and
D_out=B_(b/k)(0), with the ORIGINAL d and incident amplitude one.
Their shell Ω={a/k<|x|<b/k} is smooth and connected.

At k=1 the real spherical Bessel functions needed are

    j0(r)=sin(r)/r,               y0(r)=-cos(r)/r,
    j1(r)=(sin(r)-r cos(r))/r²,   y1(r)=(-cos(r)-r sin(r))/r².

Direct expansion yields

    ab [j0(b)y0(a)-j0(a)y0(b)] = -sin(b-a),                 (4)
    a²b²[j1(b)y1(a)-j1(a)y1(b)]
       = (b-a)cos(b-a)-(1+ab)sin(b-a).                     (5)

Since sin δ=cos δ=-sqrt(2)/2 and 1+ab=δ, (5) is zero whereas
(4)=sqrt(2)/2≠0. The nontrivial radial function

    R1(r)=j1(r)y1(a)-y1(r)j1(a)

vanishes at both a and b. It is nontrivial because j1,y1 have nonzero
Wronskian. Explicitly, for A=sin r-r cos r and B=-cos r-r sin r,
A'=r sin r and B'=-r cos r, so AB'-A'B=r² and
j1 y1'-j1' y1=1/r². Multiplying by each of the three independent real degree-one
spherical harmonics gives three real Dirichlet shell eigenfunctions at
eigenvalue 1. Scaling r→kr gives multiplicity at least three at k² for Ω.
Other accidental multiplicities, if any, do not affect the argument.

However Ω has no degree-zero eigenfunction at that eigenvalue, by (4).
Spherical averaging of any shell eigenfunction solves the degree-zero radial
equation with zero data at a and b, hence vanishes. Therefore the spherical
average of its outer normal derivative is zero.

The ACTUAL plane-wave field for the outer ball has spherical average

    M_b(r)=j0(r)-[j0(b)/h0^(1)(b)]h0^(1)(r),
    h0^(1)(r)=-i exp(ir)/r.

This follows directly by averaging exp(ir hat{x}·d), which gives j0(r),
and solving the outgoing degree-zero radial equation with M_b(b)=0.
The Wronskian j0 h0'-j0' h0=i/b² gives

    M_b'(b)= -i/[b² h0^(1)(b)] ≠ 0.                       (6)

Thus its true exterior Cauchy datum has nonzero spherical mean, whereas the
normal trace of every shell eigenfunction has zero mean. The full
trace-range condition (CM) fails EXACTLY; independent real shell modes do
not provide the missing incoming-plane phase profile.

The actual far-field inequality can be read even more directly. The outgoing
degree-zero Hankel coefficient for a ball of dimensionless radius R is

    B0(R)=-j0(R)/h0^(1)(R)=(exp(-2iR)-1)/2.

Consequently

    B0(b)-B0(a)=exp(-2ia)(-1-i)/2,
    |B0(b)-B0(a)|²=1/2.                                  (7)

The common nonzero coefficient-to-far-field factor cannot remove this
difference. At general k its outgoing Hankel asymptotic multiplies the
degree-zero coefficient by -i/k in the usual exp(ikr)/r normalization; in
any fixed normalization equality still fails. The plane's degree-zero
coefficient is one for every d, so no rotation or change of incidence is
needed. The equalities (4)–(5), the radical algebra for 1+ab, and the exact
coefficient norm in (7) were executed using rational polynomial arithmetic
in `hostile_shell_exact.py`. No numerical root fitting or residual is used.

## 7. Attempted stronger arrows and their exact failures

1. **Glue the two actual fields on all common fluid.** Rejected: equality is
   initially only on E. A hidden H carries two pocket restrictions in (1);
   the proof supplies no equality between them. The construction deliberately
   keeps this discrepancy as data rather than assigning it zero.
2. **Replace an arbitrary original pair by a smooth nested hull pair.**
   Rejected: K has genuine transverse edges when T≠empty. The carrying
   no-T theorem cannot be extended by rounding those edges while retaining
   exact zero walls. This report retains an auxiliary Lipschitz hull and
   returns to the original smooth members through exact Cauchy matching.
3. **Use multiplicity ≥2 to realize the missing pocket field.** Refuted by
   Section 6: the shell has multiplicity ≥3 while its entire Cauchy range
   misses the physical degree-zero component by an exact nonzero amount.
4. **Determine coefficients on one patch and stop.** Rejected: injectivity
   determines at most a candidate vector. All remaining interface equalities
   must still be checked; the current proof does not turn a partial fit into
   a whole-interface fit.
5. **Discard the overlap-core source after compact-source cancellation.**
   Rejected by the signs and supports in (3). The common hull source cancels
   only on the artificial interfaces; buried physical core sources survive.

## 8. First open arrow and terminal effect

The one first open arrow is:

> Decide whether the ACTUAL coefficient-one plane-wave Cauchy trace of an
> arbitrary candidate filled union can simultaneously satisfy all the finite-
> dimensional whole-interface conditions (CM) for two distinct admissible
> smooth original members, or prove that this is impossible.

The reduction gives neither a universal obstruction to those memberships nor
an exact nontrivial realization. The sphere test proves that spectral
multiplicity does not settle them. This is a full-class necessary-and-
sufficient Cauchy extension formulation with explicit geometry and sources,
not a resolution of alternative A or B. No global novelty claim is made.

## 9. Dependencies, sources actually read, and reproducibility

Local original input: `data/c018_original/C018_NATIVE_LEAD_001.md`.
Task index: `results/c018_original/C018_NATIVE_LEAD_001/phase_075/COMMON_INPUT.md`.
Carrying proof: the COMPLETE phase033/P.md, read after the saved initial
judgment; this includes its exact no-T theorem, which was not assumed here.
No current sibling author draft was read.

Primary contextual source: Rainer Kress, *Uniqueness and numerical methods
in inverse obstacle scattering*, Section 2, local phase033/K.txt, lines
201–257, from the primary PDF
https://num.math.uni-goettingen.de/bibi/preprintserie/preprints/kress/kress-sapporo1.pdf.
paper_id=Kress-kress-sapporo1; theorem_id=Theorem 2.1 (Schiffer), plus the
preceding unnumbered disjoint-obstacle argument; arXiv_id=not given.
The precise classical theorem says that two sound-soft scatterers with equal
far fields for infinitely many distinct plane-wave incident directions at
one wave number coincide. Its proof places total fields in H0¹(D*) and uses
finite eigenspace dimension. It requires infinitely many linearly independent
incidences; one fixed physical plane supplies only the two real components
used here. This result is contextual, not invoked to prove the original
single-incidence theorem. Its local definitions and complete proof were read.

Three actual native theorem searches were made for the global/common-fluid,
pocket-multiplicity, and Cauchy-extension claims. They returned off-scope
Maxwell, all-incidence, medium, and nonlocal results; none is imported.
The latest exact raw tool result is in `search_raw_latest.json`. Earlier
queries/results remain in the native tool transcript and are summarized in
memory. Built-in web search was used for primary background early in the
attempt. No retrieved claimed full-uniqueness theorem was used.

Run the existing permitted interpreter, without installing anything:

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe tasks/B1/hostile_shell_exact.py

The actual standard-library run is saved in `hostile_shell_exact.log`.
The initial SymPy source and its actual ModuleNotFoundError are preserved in
`hostile_shell.py` and `hostile_shell_sympy_failed.log`; the environment was
not changed. The code checks algebra, while the analytic PDE and scaling
arguments are given in Section 6. No independent verification has been run
by this support author and no acceptance is claimed.
