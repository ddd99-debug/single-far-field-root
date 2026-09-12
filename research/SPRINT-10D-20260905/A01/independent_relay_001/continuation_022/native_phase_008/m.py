from pathlib import Path
import json, hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
put('MAP0.md',r'''# Bounded phase008 research comparison, before verdicts

The completed phase006 historical map remains unchanged and is not reopened. This comparison is limited to the C015 clause that became relevant when I chose the finiteness attack.

| Exact assertion and source | Relation and proof status | Actual use |
|---|---|---|
| C015 exact supplied statement, staged_continuation/phase_003/f018.md, provenance e08bc68db9459223029c051b941d75ec139c69c1 continuation_015/data_radius/STATEMENT.md: a data-only containing radius, no infinite strict inclusion chain, and a volume bound on each filled-difference component for each pair; it explicitly does not bound nonnested antichains. | These assertions were read. Its carrying PROOF.md was not supplied in this packet and is not assumed from a status label. I do not count radius existence, plane nonvanishing at large radius, nested eigenvolume, or pairwise filled-difference topology as new. P rederives the ingredients it needs directly. No input request is necessary because no absent proof is being used. | Radius existence supplies a common bounded region in the new proof. The distinction between filled differences and symmetric differences is retained exactly. |
| Phase008 S1/P: relative to one ACTUAL physical anchor, the complete same-plane fiber has at most 2^M distinct unbounded common-exterior regions, coded by fixed bounded components of the anchor's complex nonzero set. The full upper fiber, including nonnested supersets of the anchor, is finite. The menu bound is uniform over anchors, implying an infinite fiber has an infinite subfamily with one fixed pairwise filled hull. | This is a stronger counting conclusion than the supplied C015 chain/per-pair statements, with a complete new carrying proof and fresh req1 pending. No global novelty priority is claimed. The phase-space inequality is classical; multiplicity-two and physical phase independence are not newly discovered principles. | Controls infinitely many possible outer-region geometries at once and creates one fixed actual hull for the downstream field test. It does not identify all obstacles that share a code. |
| Phase008 S2/P2: for any hypothetical infinite actual same-plane fiber, a homogeneous subfamily has normalized actual H_0^1 restrictions with a nonzero compact L2 limit, and EVERY pair has total bounded common-exterior cavity volume greater than 3pi^2/(32k^3). | Additional consequence of the finite-menu proof and a complete actual-field energy argument. Req2 is prepared, not yet submitted while req1 runs. It does not invoke an arbitrary perforated-domain field or infer an equation for a zero-extended limit. | Excludes infinitude when pairwise bounded common-exterior cavities are absent or all have volume at most the stated threshold. The remaining full-class possibility is actual macroscopic caging; it is not ruled out. |
| Liu--Zou 2006, DOI 10.1088/0266-5611/22/2/008, Theorem 2 and carrying Sections 2--3. | Primary author PDF and full relevant proof read. It proves fixed-plane uniqueness for polyhedral scatterers by reflection in affine hyperplanes. This theorem is not applied to arbitrary smooth walls. The normal-coordinate reflection defect in ATTACK explains why that proof step does not transfer. | Grounds the nodal/physical terminology and supplies a concrete test of a proposed full-uniqueness continuation step. No narrow polyhedral theorem replaces the target. |

The actual affine and exponential-gap canonical families remain as in phase007: full first field and stated finite-radius source domains established there, no fixed-nonzero-parameter entire incidence. Phase008 has not computed their all-mode tails and makes no accepted application of those results. Their useful construction is preserved by reference, with no new claimed closure.
''')
deps={
 'problem_id':'c018_original/C018_NATIVE_LEAD_001','phase':'008','original':'UNRESOLVED',
 'original_input':'data/c018_original/C018_NATIVE_LEAD_001.md',
 'new_route':'Full-class finite outer-region menus and actual macroscopic cavity necessary condition',
 'proof_closure':{'S1.md':['P.md'],'S2.md':['P2.md (contains all of P.md)']},
 'historical_mathematical_premises':[],
 'direct_basic_ingredients':['Fourier Plancherel and Bessel, with phase-space estimate proved','Local Helmholtz analyticity and outgoing spherical expansion, justified in P section 0','Physical C-infinity Dirichlet boundary regularity','Modulus cutoff H_0^1 restriction, proved','Regular-open topology, proved','Finite pigeonhole selection, proved','Cube sine-basis compactness, proved'],
 'sources':{'LZ':'Primary full relevant proof read; scope comparison only, no general smooth-obstacle uniqueness application','LY':'Original PDF unavailable; precise estimate proved directly, no abstract or inaccessible proof premise','C015 f018':'Statement-level comparison only; absent proof not imported'},
 'author_attacks_outside_requests':['ATTACK.md sections 1,2,5: no claimed carrying theorem; source and reflection defects retained'],
 'requests':{'req1.json':'pending actual native verifier','req2.json':'complete prepared, not submitted yet'},
 'first_open_arrow':'Exclude or exactly realize the homogeneous actual same-plane class with fixed pairwise filled hull and macroscopic bounded common-exterior cavities; the present source-bearing compact limit does not decide it.',
 'downstream_limit':'Even full-fiber finiteness would not exclude two distinct members.'}
put('DEPS0.json',json.dumps(deps,indent=2)+'\n')
put('DEPENDENCY_GRAPH.mmd',r'''flowchart TD
 O[Original physical plane and full obstacle class] --> A[Anchor actual total field]
 A --> R[Common radius from plane dominance]
 A --> C[Bounded complex nonzero cells]
 C --> H[Full H01 restriction and two independent real fields]
 H --> V[Fourier volume bound and finite cells]
 R --> M[Finite menu of unbounded common exteriors]
 V --> M
 M --> U[Finite actual upper fiber]
 M --> F[Infinite fiber implies fixed pairwise filled hull]
 F --> Z[Actual normalized source-bearing restrictions]
 Z --> L[Compact L2 limit and positive overlap mass]
 L --> Q[Macroscopic bounded common-exterior cavities]
 Q --> GAP[OPEN: exclude or realize actual homogeneous cavity class]
 GAP --> FIN[Possible whole-fiber finiteness]
 FIN --> GOAL[Still must exclude a distinct pair or construct one]
''')
bindings={}
for n in ['S.md','P0.md','S1.md','P.md','req1.json','S2.md','P2.md','req2.json']:
    data=(p/n).read_bytes(); bindings[n]={'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}
put('bind0.json',json.dumps(bindings,indent=2)+'\n')
print(json.dumps({'map':'MAP0.md','dependencies':'DEPS0.json','bindings':'bind0.json','requests_unchanged':True}))
