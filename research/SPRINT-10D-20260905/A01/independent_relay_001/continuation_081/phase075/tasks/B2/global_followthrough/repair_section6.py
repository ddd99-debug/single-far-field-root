from pathlib import Path
import hashlib,json,datetime
root=Path('results/c018_original/C018_NATIVE_LEAD_001/phase_075/tasks/B2/global_followthrough')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
old={n:sha(root/n) for n in ['PROOF.md','RESULT.md']}
assert old['PROOF.md']=='8ba205b534ba5ba1ce745ae59f4e9a112ad57adf77720d58c3013965eecd10c7'
assert old['RESULT.md']=='9bee25be5554176114e70405be27add637335570a3291b83bd32cac3813000ae'
new_section='''## 6. REPAIRED complete-boundary compatibility and the first remaining arrow

This section supersedes Section6 of the preserved PROOF.md. The old phrase "a smooth closed nodal interface Sigma wholly in G" was insufficient for its Sigma-only representation: a closed OUTER interface can surround the original solid D, leaving physical-wall sources in the region. Independent review identified this author-side scope error. No verifier-service rejection occurred, and accepted B4/native A-C statements are unaffected.

### 6.1 Sigma-only formula: its exact additional assumptions

For the following surface formula assume ALL of:

- V is bounded with smooth ENTIRE boundary Sigma=boundary(V);
- closure(V) is a compact subset of the actual exterior G;
- U solves Helmholtz on a neighborhood of closure(V) and has zero trace on Sigma;
- n is the outward normal of V and q=partial_n U on ALL of Sigma.

The complete Green representation, with L Phi_k=-delta, is then

 f=U 1_V = integral_Sigma Phi_k(x,y)q(y)dS_y.                    (20a)

Its distributional source is Lf=-q delta_Sigma. Since f is zero outside closure(V), the complete Sigma layer is nonradiating:

 integral_Sigma q(y)exp(-ik hatx dot y)dS_y=0 for every hatx.     (21a)

No physical wall is present in boundary(V) under closure(V) subset G. Requiring only Sigma subset G would NOT guarantee this. If the boundary has several components, Sigma here means their COMPLETE union, not just an outer component.

### 6.2 Full formula when V abuts or surrounds the original obstacle

For this second surface display assume the ENTIRE boundary of V consists of smooth boundary components partitioned as

 boundary(V)=Sigma union Gamma_V,
 Sigma subset G, Gamma_V subset Gamma=boundary(D),

with no omitted nodal or physical-wall pieces. Let n be the outward normal of V on every component. Write q=partial_n U on Sigma, and retain h=partial_nu U on Gamma_V, with nu pointing out of D into G. Since V is on the exterior side of the physical wall,

 n=-nu and partial_n U=-h on Gamma_V.

Green's formula on the COMPLETE boundary therefore gives

 f=U 1_V
   = integral_Sigma Phi_k q - integral_Gamma_V Phi_k h,           (20b)
 Lf=-q delta_Sigma+h delta_Gamma_V.                              (20c)

The MINUS sign before the physical-wall layer in (20b) is essential; applying L Phi_k=-delta gives the PLUS physical-wall source in (20c). At infinity compact support of f yields only the full signed cancellation

 integral_Sigma q(y)exp(-ik hatx dot y)dS_y
   -integral_Gamma_V h(y)exp(-ik hatx dot y)dS_y=0                (21b)

for every observation direction. Neither summand is separately asserted to vanish. If an outer Sigma encloses the original D and V is the complete region between these walls, Gamma_V is the whole relevant original wall and MUST remain. Any additional inner nodal boundary belongs in Sigma as well. An outer-surface formula alone cannot represent this region.

The surface decomposition above is explicitly scoped to the stated complete smooth boundary. For the arbitrary B4 component, including partial wall contacts, irregular nodal boundaries or unproved surface-trace regularity, use only the already valid compact distribution zeta_V=Lf and equation(6):

 Lg=h delta_Gamma-zeta_V.

That formula already retains every old-wall contribution and requires no Sigma-only shortcut. The rough stress split (3)-(4) and its mass identity (7) are unchanged.

### 6.3 Acceptance limits after repair

The needed compatibility is the ENTIRE interior Cauchy data matching the outside actual field for the SAME plane and original obstacle. In the separated case6.1, the complete nodal normal layer is individually nonradiating. In the wall-contact/surrounding case6.2, only the complete signed combination in (20b) is nonradiating. This does not identify either density with the scattering density of the isolated new component under the plane. All original walls and their outgoing responses remain in the problem.

The unchanged stress and phase tests establish the exact missing terms in the tested contradictions; they do not show that every future stress or PDE argument must fail. No bounded physical component, second admissible wall, or original same-data pair has been constructed.

One first open arrow: exclude or realize the COMPLETE interior/exterior Cauchy matching, retaining every original physical-wall source, for a bounded GLOBAL zero-free Dirichlet eigencomponent of an actual fixed-plane total field. Original alternatives A/B remain unresolved.
'''
s=(root/'PROOF.md').read_text(encoding='utf-8')
assert '## 6. Genuine extra compatibility and the first remaining arrow' in s
s=s.split('## 6. Genuine extra compatibility and the first remaining arrow')[0]+new_section
(root/'PROOF_REPAIRED.md').write_text(s,encoding='utf-8')
r=(root/'RESULT.md').read_text(encoding='utf-8')
r=r.replace('The interior normal source must be nonradiating, but it is not the response of the isolated component to the original plane.', 'CORRECTED scope: an individually nonradiating nodal normal layer requires Sigma=ENTIRE boundary(V) and closure(V) compactly contained in G. If V abuts or surrounds old physical walls, the full representation is S_Sigma q-S_GammaV h, and only this signed combination is nonradiating. It is not the response of an isolated component to the original plane.')
r += '\nThis corrected result accompanies PROOF_REPAIRED.md and REPAIR.md. Original PROOF.md and RESULT.md are preserved unchanged. The change repairs an independent author-side dependency finding; it is not a verifier-service rejection and does not modify native accepted A-C/B4 claims.\n'
(root/'RESULT_REPAIRED.md').write_text(r,encoding='utf-8')
repair='''# Independent dependency finding and exact repair

Terminal verdict: CHECKPOINT.

The preserved PROOF.md Section6 overclaimed a Sigma-only layer representation from the insufficient condition that a closed nodal Sigma lies in G. Such an outer Sigma may enclose old obstacle walls. The omitted physical-wall source is a real scope error in that later author calculation, not a service rejection. The main rough distributional stress/source splits (3),(6), the phase tests and native accepted A-C/B4 statements are unaffected.

PROOF_REPAIRED.md replaces ONLY Section6. Formula(20a) now requires Sigma=ENTIRE boundary(V) and closure(V) compactly contained in G. Formula(20b) handles a complete smooth boundary split into nodal Sigma and physical Gamma_V:

    U 1_V=S_Sigma q-S_GammaV h,
    L(U 1_V)=-q delta_Sigma+h delta_GammaV.

Here n_V=-nu_D on the physical wall, so partial_nV U=-h. The complete signed far-field relation is Sigma moment minus physical-wall moment equals0. Neither moment is separately zero unless justified. For rough or partial-contact boundaries use zeta_V=L(U1_V), with every wall retained, exactly as in the unchanged equation(6).

RESULT_REPAIRED.md restricts the corresponding summary claim. Original PROOF.md and RESULT.md bytes remain untouched. REPAIR_BINDINGS.json gives their exact old hashes, all new document hashes, UTC construction time and explicit acceptance limits. REPAIR_CHECKSUMS.sha256 covers all repair files. No verifier, descendant, model session, service, Git or Goal action occurred.

First open arrow: complete interior/exterior Cauchy matching with all original-wall sources retained. Original target remains unresolved.
'''
(root/'REPAIR.md').write_text(repair,encoding='utf-8')
assert all(sha(root/n)==v for n,v in old.items())
new={n:sha(root/n) for n in ['PROOF_REPAIRED.md','RESULT_REPAIRED.md','REPAIR.md']}
b={'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'finding':'Independent R_DEPENDENCY author-side Section6 scope error','service_rejection':False,'old_bytes_preserved':old,'new_bytes':new,'changed_proof_region':'Section6 only; all preceding proof bytes as decoded text retained','accepted_native_A_C_B4':'unaffected','acceptance_limits':{'Sigma_only':'Sigma=entire boundary(V), closure(V) compactly contained in G, smooth complete boundary','physical_wall_case':'S_Sigma q-S_GammaV h with nV=-nuD; only complete signed combination nonradiating','rough_case':'Use zeta_V=L(U1_V) and unchanged full distributional split; no surface shortcut'},'verdict':'CHECKPOINT','original_target':'UNRESOLVED'}
(root/'REPAIR_BINDINGS.json').write_text(json.dumps(b,indent=2),encoding='utf-8')
files=['repair_section6.py','PROOF_REPAIRED.md','RESULT_REPAIRED.md','REPAIR.md','REPAIR_BINDINGS.json']
(root/'REPAIR_CHECKSUMS.sha256').write_text('\n'.join(sha(root/n)+'  '+n for n in files)+'\n',encoding='ascii')
print(json.dumps(b,indent=2))
