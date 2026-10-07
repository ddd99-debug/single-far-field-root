# Bounded full-text comparison of the native second-pass physical-family candidate

Author: finite_span_attack, GPT-6 Astra/ultra.
This is a comparison and independent mathematical check of the exact timed
snapshot identified below, not a native verdict, a claim of literature
novelty, or an original uniqueness proof.

## 1. Snapshot, comparison set, and status

The native file was still being produced when this task was assigned. The
read-only source is

    .runtime/generation/results/relay001/continuation_009_second_pass/PHYSICAL_FAMILY_ATTACK.md

relative to the relay root

    G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/

The complete byte-exact snapshot read for this comparison is

    PHYSICAL_FAMILY_ATTACK.snapshot.20260909T000841066Z.md
    captured UTC: 2026-09-09T00:08:41.0663036Z
    source last-write UTC then: 2026-09-09T00:03:11.8620576Z
    bytes: 24044
    SHA-256: bcee9ce654c8674e4fe62259fc925b3225840fe4d8330c61f900f894b58d1b38

FINAL_SOURCE_CHECK.json records the final read-time comparison. A matching
hash means only that the source had not changed as of that check. It does
not certify that the still-running native task will never change it.

The following relevant retained texts were read in full. Their exact hashes
and sizes are recorded in SOURCE_MANIFEST.json. No verdict is used as a
mathematical premise.

- [O1] verification/M2_finite_fiber_v2/proof.md, including its complete
  statement and continuous-normal-graph path theorem.
- [O2] continuation_002/pair_level_attack/PROOF.md.
- [O3] continuation_003/countability_attack/v2/PROOF.md and STATEMENT.md.
  The proof's title retains an old v1 label; the exact v2 directory and
  byte hashes, not that title, identify the compared version.
- [O4] continuation_005/research/native/FINITE_FIBER_TO_UNIQUENESS_TEST.md.
- [O5] continuation_005/verification/N_finite_envelopes_v1/proof.md.
- [O6] continuation_005/complex_envelope_refinement/PROOF.md and STATEMENT.md.
- [O7] continuation_008/log_radius_inverse_test/FRECHET_INVERSE_COUNTERMODEL.md.

Targeted text searches located these sources and tested whether the exact
Hilbert sine construction appeared in the selected diagnostic directories.
This was not a whole-repository novelty audit. An initial broader search
returned truncated matches, so it was not treated as a complete search
result; the relevant complete files were then individually read. A combined
tool display truncated part of O5, which was subsequently reread individually
and completely. The source set above is the scope of every overlap finding.

The native file attributes source reading to Kirsch 1993,
Stefanov--Uhlmann 2004, and Fellhauer 2016. Those attribution statements are
reported as native provenance. This comparison did not reread or export
those papers and does not independently certify their extraction histories.
The native elementary proofs and the retained proofs listed above are the
actual texts compared.

## 2. Exact claim-by-claim delta

| Native part | Complete retained counterpart | Actual delta in this compared set |
| --- | --- | --- |
| Lemma 1, normal derivative nonzero on a dense boundary set | O4, Conditional infinitesimal calculation, has the same zero-extension/UCP proof, including the fixed plane contradiction | Same mathematical argument |
| Lemma 2, zero normal kernel assuming the differentiated boundary problem | O4 has exactly w=-h partial_n U and h=0, explicitly conditional on differentiability | The kernel calculation itself is repeated |
| Lemma 2, existence of that derivative for the full finite-component class | O4 intentionally does not prove it | Native adds a truncated-DtN pullback justification and explains why connectedness of the obstacle is unnecessary; this is a proof-completeness/source-applicability addition |
| Lemma 2, every exact constant-data C1 family is constant | O1, entire-chart-bound-and-continuity, already proves this for locally continuous normal-graph interval families | No new physical path-rigidity conclusion; O1 needs only continuity |
| Lemma 3, compact injective derivative everywhere with an uncountable nondiscrete zero fiber | O4 has a proper polynomial immersion with a two-point fiber; O7 has a different Frechet inverse/entire-extension countermodel | A genuinely different exact method countertest within this compared set; full independent verification is in HILBERT_COUNTERTEST_AUDIT.md |
| Lemma 4, elementary volume constant c*=3 pi^2/(2 sqrt(2)) | O1/O3/O5 use spectral counts or collar Poincare estimates | An alternate explicit Fourier-volume estimate, not the sharp estimate and not a new obstacle-uniqueness mechanism |
| Lemma 5, rough discrepancy region carrying a nonzero H10 field | O2, Section 1 | Same region G_i minus closure(G_infinity), boundary argument and amplitude cutoff |
| Lemma 6, arbitrary smooth thin-volume envelopes | O3 proves actual local uniqueness via thin normal collars; native itself cites the established Stefanov--Uhlmann thin-envelope theorem | Its literal arbitrary-envelope quantitative statement is not identical to O3's graph statement; the geometric/spectral mechanism is established and the resulting unrestricted local uniqueness is already retained |
| Lemma 7, countable rational thin-envelope cover | O3, Sections 4--5, has a second-countable defining-function cover and countable fiber conclusion | Different countable-cover implementation, with no enlarged obstacle class or stronger cardinality result |
| Lemma 8, finitely many same-data outer competitors in a specified ball | O5, Theorem B, and O6, Section 8, give finiteness of the entire upper cone, after proving a common containing ball for the whole fiber | New stated finiteness conclusion is weaker in scope; the displayed volume-based numerical bound is an alternative estimate |
| Final theorem: local isolation and every continuous exact-data path constant | O3, Sections 1--5, and O1 path theorem | Already retained; O3 also proves compact-defining-function-family finiteness and a precise degeneration consequence |
| Final stress test using t maps to (cos t,sin t) | O4 gives a proper polynomial map with finite fibers, injective derivative and two identical images | The new circle example is a weaker diagnostic of the same global-injectivity failure |

This table separates equality of conclusions from literal equality of proofs.
In particular, neither the arbitrary-envelope lemma nor the rational-polynomial
construction is being called textually identical to O3.

## 3. What the old local theorem already proves

O3 fixes the same arbitrary k>0, direction d, and coefficient-one plane,
with bounded one-sided smooth obstacles and connected individual exteriors.
For every reference D0 it constructs a tube Phi(q,t), |t|<3 rho, such that
all smooth graph heights with sup |h|<rho are admissible and every equal-data
pair of those graphs is identical. It imposes no derivative bound on h.

The two geometric ingredients are explicit:

1. The union of two graph obstacles has height max(h,g), and a continuous
   monotone normal-fiber homeomorphism identifies its exterior with G_D0.
   Thus pairwise common-exterior connectivity is proved inside this chart;
   it is not assumed for arbitrary competitors.
2. The whole difference region lies in the thin collar, whose Dirichlet
   Poincare constant exceeds k^2. The rough-boundary amplitude cutoff supplies
   H10 before that inequality is applied.

O3 then uses C1 defining functions in each fixed ball. Its partition of a
second-countable fiber into relatively open classes of defining functions
representing one obstacle proves countability. The construction permits
all boundary topologies and any finite number of components. Its compact-family
conclusion is stronger than mere local isolation.

There is no new differentiability assumption needed to recover the native
C1 path conclusion from this old theorem. If T_t is a C1-in-C2 family of
ambient diffeomorphisms, then near any t0 the image of the compact boundary
is a continuous small normal graph over partial D_t0. This follows from
tubular projection: at t0 its restriction is the identity on the boundary,
and for nearby t it is a local diffeomorphism close to the identity; compactness
and normal-fiber uniqueness give the global graph. The domains are the
corresponding interior sides. The old actual local uniqueness therefore
makes any constant-data family locally constant. A locally constant map on
an interval is constant.

In fact O1 already states and proves precisely the locally continuous
normal-graph interval conclusion, using a finite collar-fiber bound.
Consequently even the path-rigidity conclusion predates O3 in this compared set.

The native derivative argument remains useful as a self-contained check of
the PDE's linearized kernel. It should be described as supplying the
differentiability bridge left conditional in O4, not as the first retained
proof of local uniqueness or of path rigidity. Local injectivity alone would
not imply derivative injectivity, and derivative injectivity alone would
not imply local injectivity. We do not reverse either implication.

## 4. Independent checks of the new elementary volume/envelope presentation

Normalize the zero extension of v in L2(R3), with
integral |grad v|^2=k^2. For the unitary Fourier transform,

    integral_(|xi|>sqrt(2) k) |vhat|^2 <= 1/2,
    |vhat(xi)|^2 <= |Omega|/(2 pi)^3.

Consequently

    1/2 <= |Omega| (4 pi/3) (sqrt(2) k)^3 / (2 pi)^3,

and the native c*=3 pi^2/(2 sqrt(2)) is correct. This proof works on an
arbitrary bounded open Omega because it starts with H10, not a boundary trace
assertion. Connectedness is unnecessary in this elementary lemma.

For a genuine discrepancy, O2 already proves all the required H10
hypotheses without Lipschitz regularity of its new boundary. The source's
phrase "D_i contains O-" in Lemma 6 should be understood as the stated
closure inclusion O- subset closure(D_i); its actual use is valid because
Omega subset G_i is disjoint from closure(D_i). There is no gap from this
minor change of notation.

Connectedness of the exterior of O+ places every point outside O+ in
G_infinity. Thus the discrepancy misses both outside O+ and O-, proving
the required volume estimate even with hidden common-exterior components.
No equality on all common-exterior components is used.

This arbitrary-envelope statement allows more than the particular graph
pairs in O3. However:

- the native report itself correctly identifies this mechanism as classical
  and cites its full thin-envelope source;
- the qualitative local uniqueness and global countability consequences
  are already covered by O3;
- the current spectral-delta packet M52 is separately prepared by the
  controller and must not be mistaken for an old verdict here. Its strict
  discrepancy-volume conclusions, if used through their complete proofs,
  would supply a larger admissible thin-shell threshold. This comparison
  neither alters M52 nor requests another check.

The elementary threshold is substantially below the sharp single-eigenregion
Faber--Krahn threshold: the exact ratio is

    [3 pi^2/(2 sqrt(2))] / [4 pi^4/3]
       = 9/(8 sqrt(2) pi^2) < 1.

This numerical comparison does not depend on a scattering theorem or a
floating-point calculation.

The rational-envelope construction is also internally consistent. Take a
saturated signed-distance defining function g, choose a small rational a,
and approximate it in C1 on an integer cube by a rational polynomial q.
The inequalities in the native proof force the q=+/-a levels into the
signed-distance region and give normal derivative at least 3/4. Hence every
normal fiber has exactly one such level, no extra level components occur,
and there are no cube faces in the boundary. The volume tends to zero with
a. Countability is then a countability of choices, with no claimed algorithm
for determining which choices meet the geometric conditions. This is a valid
different implementation of the old countable local cover.

## 5. Outer-competitor finiteness is already available without a given ball

O5 and O6 first prove a common ball for every obstacle in a fixed data fiber.
The proof uses a farthest boundary point of a hypothetical escaping obstacle:
the outward ray is in the unbounded common exterior, where the reference
field is nonzero, contradicting the escaping obstacle's zero trace. It uses
no extra bound imposed on the family.

O5 then encodes each unbounded common exterior by the bounded nodal
components of Re U_D; O6 uses complex nonzero components and proves two
independent real eigenfunctions per component. Their entire proofs include
rough-domain H10, energy identities, exact cube spectra, and relative
regular-open reconstruction. O6 gives

    number of same-data H containing fixed D <= 2^floor(M/2),

where the cube and M are fixed for the whole fiber. This is stronger in
scope than counting only H inside an externally specified ball. No comparison
of the numerical size of this cube bound with the native volume bound is
asserted; these bounds use different data and different component counts.

The native Lemma 8 reconstruction is sound on its own. A real nodal component
meeting E minus closure(D) cannot cross partial E inside G_D, because f is
zero there. Such a component is contained in E and hence in the given ball.
Nonzero f points are dense in the open shell, and regular openness gives

    E=int closure(D union selected nodal components).

This is the nested special case of the more general old common-exterior
encoding. It does not supply a common analytic field inside D or on a
hidden component of an arbitrary crossing pair.

The explicit native estimate

    N <= floor(k^3 |B_R minus closure(D)| / c*)

is a useful alternative volume bookkeeping formula. It is not a new
finiteness result for outer competitors, and it is not an injective coding
of the unrestricted physical fiber.

## 6. The genuinely different auxiliary countertest

Native Lemma 3 has the exact infinite-dimensional map

    F(x)_n=2^(-n^2)(sin(n x_n),1-cos(n x_n)),
    X=l2(R), Y=l2(R2).

Its derivative is compact and injective at EVERY point. Its zero fiber has
nonzero points tending to zero and contains a compact uncountable binary
subset; all its continuous paths are constant. These statements are
independently proved, with all Frechet derivative and compactness details,
in HILBERT_COUNTERTEST_AUDIT.md.

O4 refutes a later implication: it retains actual local injectivity,
properness and finite fibers but still has two preimages. The new Hilbert
map instead refutes the earlier implication from injectivity of the
derivative to even local discreteness. O7 is a third, different warning:
the identity right inverse of an all-growth Frechet nonlinear equation
does not guarantee an exact globally holomorphic solution with a common
parameter radius. Neither O4 nor O7 contains this Hilbert zero-fiber
construction.

Thus this is a new exact diagnostic relative to the explicitly compared
texts. It is not a physical scattering map. It cannot contradict O3's
actual nonlinear local uniqueness or create an uncountable physical
fiber. No global search or literature priority claim has been performed.

## 7. What merits a further check, and what does not follow

There is no newly proved exclusion of a second original equal-data obstacle
in this snapshot. The native report correctly states this limitation.
The following are the precise possible uses:

- Do not resubmit the entire local-uniqueness/countability/upper-cone
  package merely to recover results already present in O1/O3/O5/O6.
- If a new scoped check is desired for proof-method diagnostics, Lemma 3 is
  a compact, exact, self-contained candidate. Its mathematical contribution
  is the separation of derivative injectivity, path rigidity, and fiber
  discreteness, rather than a new physical obstruction.
- The actual shape-derivative existence paragraph can be retained as a
  source-applicability completion of O4. A fully self-contained future input
  would need the stated truncated-DtN differentiability proof (or the
  applicable complete source with its component extension), not just the
  assertion that the normal kernel is zero.
- The elementary volume/rational-envelope proof is a useful alternate
  explanation with a checked constant. It does not require another global
  uniqueness claim, and no new source search is needed for this comparison.

The exact remaining physical issue is two isolated, potentially nonnested
members of the same fiber. The newly compared argument provides no path
joining them, no compactness forcing them to meet, and no field extension
through the reference obstacle. Its Hilbert example makes it especially
important not to infer any of those facts from a zero linearized kernel.

No genuinely executable new original-target exclusion arises from these
arguments alone. Claiming one would require an additional PDE/geometric
input absent from both the snapshot and the retained proofs. This bounded
comparison therefore preserves the useful new countertest without
manufacturing a next theorem or treating scoped cardinality bounds as a
solution of the original goal.

No native process or verifier was called, and no existing scientific file,
Git state, root entrypoint, B action, or Goal state was changed.

