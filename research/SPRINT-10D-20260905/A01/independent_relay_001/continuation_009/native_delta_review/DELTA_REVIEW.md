# Comparison of the fresh continuation-009 native checkpoint with retained A proofs

Reviewer: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
This is a bounded source-bound comparison, not a new original-problem
verification, not a literature novelty judgment, and not a claim that
the native candidate is an original solution.

## 1. Material actually compared

The following four fresh files were read completely from the frozen
private native output directory, and their exact bytes are snapshotted
here under native_source_snapshots/:

- SCOPED_THEOREM_PACKET.md;
- NODAL_REGION_GEOMETRY.md;
- PHYSICAL_BRIDGE_ATTACK.md;
- RESULT.md.

The private source root is

    .runtime/generation/results/relay001/continuation_009/

relative to independent_relay_001. The same directory's INITIAL_JUDGMENT.md,
FAILED_TESTS.md and FREEZE.json were read for scope and evidence status.
The initial judgment records that it preceded old-proof exposure, and
the final records explicitly state no old project proof content was
read in that first run. This report does not independently attest
runtime model identity or every historical event. Independent
rediscovery is consistent with the recorded provenance and can be
useful, but does not itself make a mathematical conclusion new.

The directly relevant retained complete mathematical files read for
comparison are:

1. c002/pair_level_attack/PROOF.md and AUXILIARY_VORTEX.md;
2. c003/axisymmetric_node_attack/ROTATIONAL_NODE_OBSTRUCTION.md;
3. c003/verification/N2_time_reversal_v1/proof.md;
4. c005/verification/N_finite_envelopes_v1/proof.md;
5. c005/complex_envelope_refinement/PROOF.md;
6. c006/analytic_boundary_bridge/CLOSED_ZERO_SURFACE_CATALOG.md;
7. c006/shape_incidence_continuation/
   COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md.

Here c00j abbreviates continuation_00j. Additional source-audit files
were read only to identify earlier assertions, not used instead of
their mathematical proofs. The larger c004/c005 assembled global
packets were searched for relevant locators; their truncated tool
outputs are not represented as a complete rereading of those packets.
Targeted rg searches used --no-ignore after the first default search
missed ignored retained files. No whole-repository audit was attempted.

Every compared source is bound by actual byte length and SHA256 in
SOURCE_BINDING.json. No historical correct/PASS response is a premise.

## 2. Claim-by-claim comparison

| Fresh claim | Exact retained comparison | Actual delta |
|---|---|---|
| A distinct physical pair creates a bounded zero-trace region from G_j minus closure of the unbounded common exterior, with H10 despite a wild new boundary | c002 pair PROOF Section 1 gives this same region, boundary argument, bounded gradient and compact-amplitude-cutoff H10 construction | Same physical conclusion and same mechanism. Fresh real signed truncations give an equivalent proof of H10. |
| The physical field cannot have fixed phase on any nonempty exterior open set | c002 pair PROOF Section 2 uses the identical fixed-plane phase subsequence at infinity | Exact overlap. |
| An unbounded single-valued phase on a bounded Dirichlet region must be constant after amplitude cutoffs and phase truncation | c002 pair PROOF Section 3 proves it on every nonzero component, explicitly permitting unbounded lifts, irregular boundaries and infinitely many components | Exact overlap. Fresh eta_epsilon squared rather than a single cutoff only changes the Cauchy-Schwarz presentation. |
| Every complex nonzero component in the discrepancy region carries a nonzero integer phase period | c002 pair PROOF Section 4 uses the same path integral, zero-period lift and physical phase contradiction | Exact overlap. The fresh SCOPED_THEOREM_PACKET principal theorem does not need another duplicate fresh request to establish a new delta. |
| Exact coefficient-one plane plus outgoing monopole supports a vortex ring but no complete smooth zero boundary | c002 AUXILIARY_VORTEX fixes a=1/k, proves exactly one ring, constructs explicit linking loops and proves winding +1 for every epsilon in (0,a/4] | The fresh free radius R allows several latitude rings; the equatorial Jacobian and missing Dirichlet realization are the same countertest. Old loop statement is more quantitative for its chosen radius. |
| Re U and Im U are independent on every exterior open set, and bounded zero components contribute two real eigenfunctions | c002 phase rigidity and c005 complex-envelope Sections 2--5 already establish this and its full mixed-energy identity | Exact overlap in the physical mechanism. |
| lambda_1(Omega)<k^2, all nonzero real projections change sign, and lambda_3(Omega)<=k^2 | Old independence plus the standard positive/simple first eigenfunction imply these. c005 complex-envelope proof did not insert the positive first eigenfunction in its count | Useful explicit corollary/reformulation, with a small executable count improvement described in Section 4 and the separate complete proof. Not a new global physical exclusion. |
| Each real nodal domain has strict volume >4pi^4/(3k^3), hence the entire discrepancy region has volume >8pi^4/(3k^3) | Old c005 finite-envelope and c006 catalog prove rough-domain H10, energy identities and finite cube-spectral nodal counts, but do not give this displayed strict Faber--Krahn threshold in the compared complete texts | Concrete explicit strengthening relative to the compared complete files. Earlier source audits mention prior nodal-volume restrictions without locating a complete proof; therefore global priority or absence elsewhere is NOT asserted. |
| j_1(kr)(x_1+i x_2)/r has circulating current, multiple nodal spheres, and zero scattering from those balls for its own smooth Herglotz illumination | c006 complete M33 first-order construction starts with exactly this Herglotz base and the two first positive j_1 radii, proves exact zero scattered fields, then solves the full plane tangent | The auxiliary base and physical limitation are already retained; extending the displayed base to every positive root is elementary and does not give a new fixed-plane bridge. |
| Outgoing additions cannot change L2-Herglotz incoming data into the plane-wave incoming distribution | c003 complete time-reversal proof already separates incoming/outgoing components, treats the plane as a Dirac density, and proves its available singular-input span meets L2 only in zero | Same incoming-content obstruction. The fresh all-l identity sum_m |beta_lm|^2=pi(2l+1) and finite matching cost ||g||_2^2 >= (L+1)^2/(4pi) are explicit quantitative formulas not stated in the compared old proof. They are not a realization theorem. |
| No exact plane-plus-outgoing field can vanish on two complete concentric spheres | c003 rotational-node Sections 2--4 and 8 exclude any rotational annular H10 zero domain wholly in the connected source-free exterior by choosing an axis not parallel to d | The old theorem contains this physical configuration. The fresh l=0/l=1 determinants provide a shorter self-contained proof, not a larger covered class. |

The term fresh above means the independently written current native
candidate. It does not mean mathematically novel.

## 3. Detailed audit of the strict spectral/volume addition

Let Omega be one bounded region constructed by the native packet.
The real fields v=Re U and w=Im U are independent H10 eigenfunctions
at k^2. On connected Omega the first Dirichlet eigenfunction phi_1
is strictly positive and simple: a Rayleigh minimizer can be replaced
by its absolute value; its Euler--Lagrange equation and interior
strong minimum principle make that absolute value positive.
A two-dimensional first eigenspace would contain a nonzero
combination vanishing at one interior point, contradicting this
positivity. Therefore lambda_1<k^2. Orthogonality of phi_1 to v,w
gives the three-dimensional min-max space and lambda_3<=k^2.
It also forces every nonzero real phase projection to change sign.

For a real sign component N, signed truncation gives f|N in H10(N).
Its Rayleigh quotient is k^2. The exact three-dimensional Faber--Krahn
bound gives

    |N|>=4pi^4/(3k^3)=c_k.

The genuinely physical extra line in the fresh proof excludes equality.
At equality, N agrees with a ball B(c,pi/k) modulo a null set, by
the stated Faber--Krahn equality condition. The zero extension of f|N
is continuous and H1, vanishes outside B, and has first-eigenvalue
Rayleigh quotient on B. Hence inside B it equals a nonzero multiple of

    sin(k|x-c|)/|x-c|,

with the removable value at c. This is an entire Helmholtz field.
It agrees with f on a nonempty OPEN subset N intersect B; continuation
in the original connected exterior gives equality on that whole
exterior. The resulting O(1/r) decay contradicts a phase subsequence
of the coefficient-one incident field. Thus the strict sign is justified.

This reasoning neither replaces a wild N by a literally equal smooth
ball nor continues a physical field through an obstacle. Agreement
modulo null sets is sufficient because the continuous zero extension
is used before the equality eigenfunction is identified. The native
argument correctly avoids both potential gaps.

There are positive and negative nodal domains, so |Omega|>2c_k.
The numerical constants are

    c_k=4pi^4/(3k^3),     2c_k=8pi^4/(3k^3).

The principal RESULT.md uses the larger TOTAL-region constant 2c_k,
whereas c_k is the bound for EACH REAL nodal domain. These two claims
must not be conflated. No uniform positive margin above either
constant is obtained.

The classical Faber--Krahn/equality dependency remains explicit.
The native author read the stated Brasco--Franzina p=2,N=3 source.
This comparison checks the specialization and the complete written
argument; it does not claim a new independent primary-PDF review
or prove the isoperimetric equality theorem from scratch.

Earlier c002/M8_three_independence_v1/SOURCE_AUDIT.md explicitly
calls phase independence, eigenspace multiplicity and nodal-volume
restrictions known earlier context. Targeted searches here, and the
controller's separate targeted check, did not identify a retained
complete earlier proof of this strict equality-exclusion threshold.
The defensible statement is only: it is absent from the complete
comparison texts listed in Section 1, and the earlier reference
remains unidentified. Do not turn a search failure into novelty.

## 4. An executable retained-proof delta: three dimensions per component

The new first-eigenfunction observation can be used immediately in
the old complex-envelope proof. Each bounded connected complex
nonzero component contributes not just Re U and Im U, but those
two directions plus its own positive first eigenfunction. Their
Rayleigh quotients on the component span are <=k^2. Different
components remain orthogonal after zero extension. Therefore the
old cube low-mode count M gives

    3 N_bounded_complex <= M,

in place of 2 N_bounded_complex<=M. The separate
THREE_DIMENSION_COUNT.md proves the whole scoped substitution,
including all H10, cross-energy and encoding dependencies.

Thus the old upper bounds can use J=floor(M/3) in the complex
component, common-exterior, upper-cone, inclusion-chain and
finite-generator statements. This is a counting refinement under
the SAME physical assumptions, not singleton uniqueness in the
unrestricted class.

The zero-index corollary is formally M<=2 rather than M<=1.
For the original symmetric cube spectrum the small counts jump
0,1,4,..., so M=2 does not actually occur. It would be misleading
to present this formal threshold change alone as a new cube-based
size-uniqueness interval. For larger M the floor(M/3) improvement
is a real numerical tightening.

## 5. Why the two concrete physical bridge tests do not reach the target

For the concentric claim, a physical U on {|x|>a} with zero spheres
a,b has a bounded annular Dirichlet restriction. Smooth-sphere
regularity gives H10 of the annulus. It is invariant about every
axis through the center. Choosing one not parallel to d gives the
contradiction already proved in c003 ROTATIONAL_NODE_OBSTRUCTION.
A translation multiplies the coordinate plane wave by a nonzero
constant and changes none of that proof's growth contradiction.

The fresh determinant proof is independently coherent:

    F_0(x,y)=-sin(x-y)/(xy),
    F_1(x,y)=[(x-y)cos(x-y)-(1+xy)sin(x-y)]/(x^2y^2).

For x=kb>y=ka, F_0=0 forces x-y=n pi>0, while
F_1=n pi(-1)^n/(x^2y^2)!=0. Necessary low modes are enough
for this exclusion; no finite-mode approximation was substituted
for a positive construction.

For incoming coefficients, the fresh proof's normalization is also
coherent: beta_lm=2pi i^l conjugate(Y_lm(d)), so the addition theorem
gives pi(2l+1) per degree. If an L2 density g matched the plane through
degree L, Parseval gives (L+1)^2/(4pi) as its squared norm lower bound.
These formulas exclude an L2 replacement plus outgoing additions;
they do not show that a putative physical nodal-domain continuation
has L2 incoming density. The actual original field already has the
Dirac incoming data. Supplying that missing implication would be a
new hypothesis, not a conclusion of compact nodal geometry.

The native finite-grid physical ball probe has no rigorous angular
tail or interval error bounds and found no charged cells on only six
grids. It supplies no zero-free or no-vortex theorem. Its numpy import
failure and standard-library fallback are honestly recorded; nothing
here replays or promotes that numerical diagnostic.

## 6. Recommended mathematical disposition and remaining executable boundary

Preserve the independent first-run packet and its provenance.
Do not spend a duplicate fresh request on the principal phase-winding
theorem or the same monopole countertest as though they were new.
The strict physical Faber--Krahn equality exclusion and the explicit
finite incoming-norm cost can be retained with their exact scopes.
The three-dimensional counting substitution is a small complete
new retained-proof consequence, with its own proof file.

No new original-target resolving mechanism is supplied by this
comparison. The spectral necessities admit large, multiply-degenerate
bounded regions and cannot exclude the original class merely because
they are necessary. The nonspherical whole-boundary realization and
hidden continuation issue survives every test here.

One concrete original-class search boundary remains executable:
start from a fixed actual field's finite closed-zero-surface catalog
or one of the finite exposed envelopes already proved in c005/c006,
then test the FULL physical normal Cauchy data/continuation on the
remaining nonspherical hidden filling. The new L2 incoming test can
reject a proposed continuation only after its incoming regularity
is established, which is not supplied by the native packet.
This sentence identifies the exact missing datum; it is not a
claimed new method, nor an instruction to repeat finite multipole,
two-sphere or phase-lift calculations.

The present task ends with the bounded comparison and the explicit
count refinement. No native call, Git/GitHub operation, original
Goal edit, B action, installation, or frozen-source mutation occurred.

