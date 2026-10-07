"""Assemble and freeze only the authorized second-pass output directories.
This is provenance/packaging code, not a proof verifier or numerical certificate.
Run once; existing primary artifacts and all first-pass bytes are read-only.
"""
from pathlib import Path
import hashlib,json,sys,datetime,flint

ROOT=Path.cwd().resolve()
PID='relay001/continuation_010_second_pass'
OUT=ROOT/'results'/PID
LOG=ROOT/'logs'/PID
MEM=ROOT/'memory'/PID
REF=ROOT/'data/relay001/continuation_010_second_pass.refs'
ALLOWED=(OUT,LOG,MEM,REF)
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()

def inside(path):
    p=Path(path).resolve()
    if not p.is_relative_to(ROOT):raise RuntimeError('Outside-workspace read denied')
    return p
def rel(path):return inside(path).relative_to(ROOT).as_posix()
def digest(path):return hashlib.sha256(inside(path).read_bytes()).hexdigest()
def write(path,text):
    p=inside(path)
    if not any(p.is_relative_to(a) for a in ALLOWED):raise RuntimeError('Outside allowed new output roots')
    if p.exists():raise RuntimeError('Preserve existing artifact: '+rel(p))
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(text,encoding='utf-8',newline='\n')
def js(path,obj):write(path,json.dumps(obj,indent=2,ensure_ascii=False)+'\n')

inp=ROOT/'data/relay001/continuation_010_second_pass.md'
input_text=inp.read_text(encoding='utf-8')
core=input_text.split('## Independent research protocol')[0].split('\n',2)[2].strip()
frozen_input=OUT/'ORIGINAL_INPUT_FROZEN.md'
if frozen_input.exists():raise RuntimeError('Already frozen')
frozen_input.write_bytes(inp.read_bytes())

# Reconstruct the immutable first-pass manifest without executing any old code.
old_manifest=ROOT/'results/relay001/continuation_010/CHECKSUMS.sha256'
old_rows=[]
for line in old_manifest.read_text(encoding='utf-8').splitlines():
    if not line.strip():continue
    expected,name=line.split(None,1); p=inside(ROOT/name.strip())
    observed=digest(p) if p.is_file() else None
    old_rows.append({'path':name.strip(),'expected_sha256':expected,'observed_sha256':observed,'match':expected==observed})
old_ok=all(r['match'] for r in old_rows)
js(LOG/'first_pass_preservation_check.json',{'checked_utc':NOW,'manifest':rel(old_manifest),'manifest_sha256':digest(old_manifest),'entry_count':len(old_rows),'all_match':old_ok,'entries':old_rows,'scope':'Every entry in the first-pass freeze manifest was rehashed. Live logs omitted by that original manifest are not covered by this hash comparison. No command in this second pass writes any first-pass path.'})
if not old_ok:raise RuntimeError('First-pass preservation mismatch; inspect genuine report')

sources=[
 {'paper_id':'Kenig-Zhao-2021','arxiv_id':'2102.07281v1','title':'Boundary unique continuation on C^1-Dini domains and the size of the singular set','url':'https://arxiv.org/pdf/2102.07281','theorem_id':'Proposition 3.10; Corollary 3.28; equations 3.12, 3.14, 3.16-3.17, 3.30-3.31','use':'Finite boundary order after a real harmonic lift and boundary-normal flattening; exact specialization and full application proof in physical_mechanism_v2.md. Primary proof read by author and root.','pdf':'physical_sources/kenig_zhao_2102.07281.pdf','text':'physical_sources/kenig_zhao_2102.07281.txt'},
 {'paper_id':'Fernandez-Bertolin-Grochenig-Jaming-2019','arxiv_id':'1711.05520v2','title':'From Heisenberg uniqueness pairs to properties of the Helmholtz and Laplace equations','url':'https://arxiv.org/pdf/1711.05520','theorem_id':'Theorem 4.1','use':'Real full-neighborhood nodal intersection analogue, proof read. Not directly applied to smooth one-sided obstacle fields or complex points; both new reflection arguments are proved independently.','pdf':'root_sources/1711.05520.pdf','text':'root_sources/1711.05520.txt'}]
for s in sources:
    for key in ('pdf','text'):
        p=REF/s[key];s[key]=rel(p);s[key+'_sha256']=digest(p)
js(OUT/'SOURCE_MANIFEST.json',{'created_utc':NOW,'adopted_or_contextual_primary_sources':sources,'search_tools':['native search_arxiv_theorems','web search'],
 'unadopted_diagnostics':['arXiv:1212.1565 boundary perturbation background; no theorem imported','Millar 1986 Rayleigh-singularity background; no theorem imported','arXiv:2108.13874 Theorem 3.10 real-plane analogue returned to complex search; no theorem imported','CityU source access challenge supplied no usable premise'],
 'local_context':[{'path':rel(p),'sha256':digest(p)} for p in sorted(REF.rglob('*')) if p.is_file() and p.suffix.lower() in ('.md','.txt')],
 'old_seed_dependencies':[{'path':str(p),'sha256':digest(ROOT/p)} for p in ('results/relay001/continuation_010/analytic_gauge.md','data/relay001/continuation_010.refs/optional_complete_proofs/CANONICAL_ALL_FINITE_ORDERS_FULL_PROOF.md')],
 'authority':'Local supplied proofs were read as mathematical context, not accepted from verdict labels. New conclusions are separated from original A/B.'})

first_arrow=('The fixed coefficient-one plane wave and outgoing condition exclude a distinct admissible equal-data pair whose unequal boundary components have no forbidden visible contact; hidden contacts remain unrestricted by the new contact theorem.')
js(OUT/'EXECUTION_PROVENANCE.json',{'problem_id':PID,'RH_MODE':'RETHLAS_ONLY','device':'A','created_utc':NOW,'working_directory':str(ROOT),
 'input':rel(inp),'input_sha256':digest(inp),'native_AGENTS_sha256':digest(ROOT/'AGENTS.md'),
 'model_policy':{'configured_model':'gpt-6-astra','reasoning_effort':'ultra','root':'existing configured pair','mathematical_workers':['highest_channel_second','physical_second'],'worker_spawn_configuration':'gpt-6-astra / ultra explicitly requested; no downgrade or fallback'},
 'history_visibility':'Full current second-pass input and supplied references; expressly allowed frozen first-pass analytic gauge and canonical seed; public primary literature; fresh second-pass work.',
 'native_memory':{'problem_id':PID,'initialized_before_reasoning':True,'preliminary_judgment_record':'immediate_conclusions.jsonl first entry at 2026-09-09T02:22:13.981742+00:00; before selected supplied old proof reading'},
 'runtime':{'interpreter':sys.executable,'version':sys.version,'python_flint':flint.__version__,'new_installs':False,'numerical_precision':'fresh high-precision recurrence 384 bits; explicit midpoint resets; not certified intervals'},
 'computations':['Actual full highest-latitude recurrence through order24, L256/Q640/seed80 versus L384/Q896/seed96','Actual cubic-difference seed probe L40/Q256 and L64/Q512','Finite cubic collision branch w=1,2,5,10,20,50,100,200','First-pass SHA256 manifest preservation'],
 'mutations':{'only_new_allowed_roots':[rel(p) for p in ALLOWED],'old_sources_modified':False,'first_pass_manifest_all_match':old_ok,'git_operations':False,'control_operations':False,'B_operations':False,'goal_operations':False,'publication':False,'install_or_upgrade':False},
 'verification':'No native verifier called; controller owns fresh scoped submission, and no full original proof was assembled.'})

write(OUT/'RESULT.md',f'''# Second-pass result

CHECKPOINT

The exact original alternatives A and B remain unresolved. The actual canonical family's common entire-incidence radius is also undecided.

The current input was read in full, new native memory was initialized, and an independent preliminary judgment was saved before selected old proofs. All {len(old_rows)} entries of the first-pass freeze manifest still match. New work is confined to the four authorized second-pass roots.

The strongest new original-target author candidate is [visible-contact and boundary-component rigidity](physical_mechanism_v2.md): at a visible tangency, the two corresponding whole boundary components coincide; opposite-normal visible tangency is impossible. Visible transverse intersections have a rational multiple of pi as their angle, constant on each connected visible subset. The complete proof handles smooth, infinitely flat contacts and inaccessible common-exterior components. It does not restrict hidden contacts or prove uniqueness for all admissible pairs.

The [actual highest-channel test](highest_channel_test.md) checks the full cubic recurrence and proves an O(n^-2) nth-root bound for normalized outgoing coefficients. Thus outgoing subtraction cannot erase an exponential lower bound for normalized standing coefficients. The remaining exact cancellation is F_b-(y_l(b)/y_l(a))F_a. Two large-cutoff calculations agree through n=24 at their reporting precision; the n=24 root is about 19.0685, with |d/alpha| about 3.38e-21. These are finite, uncertified observations, not an all-order lower bound.

The [complex-collision attempt](root_collision_attack.md) tests the actual cubic profiles, derives the precise complex reflection obstruction, and finds stable numerical candidate intersections. A new exact holomorphic counterexample shows why reaching a distant graph point inside the outgoing domain does not propagate the original zero germ. That route has not proved zero entire radius.

The first open original-target arrow is:

> {first_arrow}

No exact physical counterpair or full original proof was obtained. The complete scoped author candidates, failures, code, raw logs, source bindings, resume instructions and checksums are frozen. Native verification was not invoked: the current input assigns fresh scoped checking to the controller, and no full original candidate qualifies for the local full-proof service. There is no blueprint_verified.md and no fabricated verifier output.
''')

js(OUT/'STATE_DELTA.json',{'problem_id':PID,'RH_MODE':'RETHLAS_ONLY','terminal_verdict':'CHECKPOINT','original_alternative_A':False,'original_alternative_B':False,'original_done_when_met':False,'original_goal_mutated':False,'common_entire_radius':'undecided',
 'new_author_candidates':['visible tangent contact => whole corresponding boundary components coincide; no opposite visible tangency; rational visible crossing angles','normalized outgoing highest-sector nth-root O(n^-2), with exact correlated radial-load factorization','nonresonant complex nodal reflection criterion and exact analytic graph-reach counterexample'],
 'new_numerical_evidence':{'through_order':24,'large_cutoffs':[256,384],'certified':False,'all_order_growth_proved':False},'first_open_original_arrow':first_arrow,
 'strongest_original_candidate':'physical_mechanism_v2.md','preserved_predecessor':'physical_mechanism.md','scope_repair':'v2 clarifies that hidden contacts remain in residual problem; all seven lemmas and final scoped theorem unchanged.',
 'native_verifier_called':False,'controller_scoped_verification_pending':True,'first_pass_preserved_manifest_entries':len(old_rows)})

write(OUT/'DEPENDENCY_GRAPH.mmd','''flowchart TD
    I[Exact fixed-plane original input] --> R[Rellich and continuation in unbounded common exterior]
    K[Kenig-Zhao boundary frequency, correctly instantiated] --> F[Finite nonzero boundary jet]
    R --> J[Equal jets at visible common contact]
    F --> J
    J --> T[Formal tangent cancellation plus flat graph accessibility]
    T --> C[Whole common boundary component rigidity]
    J --> A[Rational angle at visible transverse contacts]
    C --> O[OPEN: exclude every remaining distinct physical equal-data pair]
    A --> O
    O --> G[Original A or B unresolved]
    S[Actual canonical seed and analytic annular gauge] --> H[Audited complete highest recurrence]
    Q[Supplied analytic Cauchy coefficient bound] --> D[Outgoing normalized root O n^-2]
    H --> X[Exact correlated radial difference]
    D --> L[OPEN: actual all-order lower bound or common majorant]
    X --> L
    N[Fresh finite n24 computations] -. diagnostic only .-> L
    H --> B[Actual complex cubic collision tests]
    B --> E[OPEN: both zero germs reach same legitimate collision]
    E --> V[Complex reflection obstruction]
    Z[Exact linear-cone graph countertest] -. blocks automatic reach .-> E
    L -. auxiliary global realization still not fixed-plane endpoint .-> G
''')

write(OUT/'RESUME.md',f'''# Resume the exact original problem

Frozen second pass: problem_id={PID}; RH_MODE=RETHLAS_ONLY; model gpt-6-astra / ultra. Original A/B remains unresolved. Preserve this packet and all first-pass bytes. New revisions need a newly authorized output boundary; do not overwrite the recorded raw runs or author predecessors.

Read ORIGINAL_INPUT_FROZEN.md and RESULT.md first. The strongest fresh physical candidate is physical_mechanism_v2.md, with complete proof and exact source instantiation. The older physical_mechanism.md and its physical_packet remain preserved; v2 only repairs residual-arrow visibility wording. The controller owns fresh scoped native verification. No real verifier receipt exists in this packet.

One first open original arrow: {first_arrow}

Three actual mechanisms were investigated: (1) highest-channel regular growth, (2) complex graph collision with outgoing-domain control, (3) physical visible-contact/component rigidity. The latter was the substantive original-target mechanism. Neither the retained phase argument nor the retained physical one-obstacle vortex was counted as new progress.

For mechanism 1, highest_channel_test.md contains the exact O(n^-2) outgoing suppression. The unresolved object is the correlated difference F_b-(y_l(b)/y_l(a))F_a. Finite data through n24 support growth but cannot establish limsup>0. A proof needs an n-uniform invariant/lower bound or a constructive common entire majorant. If a positive diagonal root is proved, letting T grow forces inf_T R(T)=0; every finite jet still must satisfy the supplied gate.

For mechanism 2, root_collision_attack.md and root_collision_review.md contain the exact complex criterion and the new graph-component counterexample. Numerical roots of the actual cubic difference are not certified, and even certifying them would leave continuation of both zero germs unresolved. No automatic large-w substitution or total-diagonal singularity inference is valid. Both conditions must refer to the same analytic branch.

For mechanism 3, tangency is settled at the author-candidate level, including infinitely flat co-oriented contact, opposite-oriented accessible cusp, and whole-component continuation. Visible rational crossings, disjoint components, and hidden contacts remain. A topology-only inference is defeated by the exact auxiliary examples. The next advance must use the original fixed coefficient-one plane and outgoing condition globally.

The installed interpreter was Python3.12.14 with python-flint0.7.1. No package installation, runtime replacement, B operation, Git change, publication, control edit or Goal mutation occurred. Reproduce finite experiments only under new log filenames. Read CHECKSUMS.sha256 and logs/.../first_pass_preservation_check.json before relying on a file's identity.
''')

status={'artifact_type':'verification_status_not_verifier_response','problem_id':PID,'native_verifier_called':False,'real_verifier_output':None,'blueprint_verified_created':False,'reason':'No full proof of original A/B exists. Current input explicitly assigns fresh scoped candidate checks to controller and forbids duplicate controller requests.','candidate_paths':['physical_mechanism_v2.md','highest_channel_test.md','root_collision_review.md'],'author_side_reviews':['root read and reconstructed physical proof and source instantiation','independent mathematical worker reconstructed complex reflection proof'],'final_independent_audit':False}
js(OUT/'verification_status.json',status)
write(OUT/'VERIFICATION_HANDOFF.md','''# Scoped verification handoff

No verification service was called. This is a truthful status and candidate index, not a verifier receipt. The current input says that the controller submits a stabilized scoped candidate to a fresh native verifier and that this worker must not duplicate that request. There is no full original A/B proof to submit to the local full-proof service.

The main fresh original-target candidate is physical_mechanism_v2.md. Submit its final stated visible-contact theorem with the entire preceding proof, especially Lemmas1-7 and the complete Kenig-Zhao specialization. Do not submit a shortened claim about all contacts or all obstacles being equal. The original version and its checksum packet are preserved; v2 explicitly keeps hidden contacts in the residual problem.

The separate auxiliary candidate highest_channel_test.md has a conditional analytic-family dependency (I), stated exactly and bound to the supplied Cauchy proof. Its theorem is outgoing normalized suppression plus exact radial factorization, not a positive lower bound or a decision of the common entire radius. Include the supplied Cauchy proof if testing that dependency as well.

The independent complex local lemma is complete in root_collision_review.md, Section2. Its noncharacteristic and Gram-nondegenerate hypotheses are necessary. No actual canonical collision is certified; no zero-germ reach is proved. Section5 gives the exact countertest to automatic reach.

All finite calculations remain numerical observations. No service output, expert certificate, Lean theorem, or terminal original result is inferred from author agreement. Append any future real verifier report in its actual controller-owned workspace; preserve these pre-reveal bytes.
''')

# Bind an integrated research blueprint to the exact full original mathematical statement.
parts=[]
for name in ('highest_channel_test.md','root_collision_attack.md','root_collision_review.md','physical_mechanism_v2.md'):
    txt=(OUT/name).read_text(encoding='utf-8')
    txt=txt.replace('Terminal lane verdict: CHECKPOINT.','').replace('Terminal verdict for the original problem: CHECKPOINT.','').replace('Terminal verdict: CHECKPOINT.','')
    parts.append(txt.rstrip())
head='''# Second-pass research blueprint — original problem unresolved

This is an integrated research checkpoint, not a verified full proof. Definitions and auxiliary lemmas precede their resulting scoped theorems; the exact original mathematical target is reproduced last. The standalone candidates retain their own source bindings and hypotheses. Numerical diagnostics are not proof premises.

The common entire-incidence radius is undecided. The physical contact theorem is the strongest fresh original-target necessary condition. All original quantifiers remain unchanged, including disconnected obstacles/boundaries and unrestricted hidden contacts. No original alternative is claimed.

'''
tail='\n\n# Original target — unresolved\n\n## statement\n\n'+core+'\n\n## proof\n\nNo complete proof of alternative A or exact construction for alternative B has been obtained. The first open original-target implication is: '+first_arrow+' The preceding scoped results and finite calculations do not discharge it.\n\nTerminal verdict: CHECKPOINT.\n'
write(OUT/'blueprint.md',head+'\n\n---\n\n'.join(parts)+tail)

js(OUT/'REVISION_RECORD.json',{'preserved_version':{'path':'physical_mechanism.md','sha256':digest(OUT/'physical_mechanism.md')},'current_candidate':{'path':'physical_mechanism_v2.md','sha256':digest(OUT/'physical_mechanism_v2.md')},'change':'Only residual-arrow wording now explicitly restricts new classification to visible contacts and retains hidden contacts. Lemma statements/proofs and final scoped theorem unchanged.','native_rejection':None,'failed_numeric_versions':'All first wrapper failures, reconstructed wrappers and raw output logs preserved; reconstruction labels are in highest_archive_rejected.py and associated logs.'})

js(LOG/'runtime_provenance.json',{'python':sys.version,'executable':sys.executable,'python_flint':flint.__version__,'captured_utc':NOW,'scope':'Runtime execution only; no installed runtime files manually read or changed.'})

checks={'original_statement_exact_text_present':core in (OUT/'blueprint.md').read_text(encoding='utf-8'),
 'original_input_byte_copy_equal':digest(inp)==digest(frozen_input),
 'first_pass_all_manifest_entries_match':old_ok,
 'no_blueprint_verified':not (OUT/'blueprint_verified.md').exists(),
 'preserved_physical_v1_hash':digest(OUT/'physical_mechanism.md')=='98601b88ab2b6960d97b5828d7e5b912dd39a81f123d658cd11d59d026103bb3',
 'all_json_artifacts_parse':True}
for tree in (OUT,LOG,MEM):
    for p in tree.rglob('*.json'):
        if p.name=='run_status.json':continue
        json.loads(p.read_text(encoding='utf-8-sig'))
js(OUT/'PACKET_CHECKS.json',{'kind':'mechanical_packet_checks_not_mathematical_verification','checks':checks,'all_pass':all(checks.values())})
if not all(checks.values()):raise RuntimeError('Packet check failed')

snapshot=LOG/'native_log_frozen_snapshot.txt'
if (LOG/'native.log').exists():snapshot.write_bytes((LOG/'native.log').read_bytes())
freeze_names=('ORIGINAL_INPUT_FROZEN.md','blueprint.md','physical_mechanism_v2.md','highest_channel_test.md','root_collision_attack.md','root_collision_review.md','SOURCE_MANIFEST.json','EXECUTION_PROVENANCE.json','verification_status.json')
js(OUT/'PRE_REVEAL_FREEZE.json',{'frozen_utc':NOW,'problem_id':PID,'original_status':'unresolved','terminal_verdict':'CHECKPOINT','real_verifier_output':None,'candidate_and_provenance':[{'path':rel(OUT/p),'sha256':digest(OUT/p)} for p in freeze_names],'native_log_snapshot':{'path':rel(snapshot),'sha256':digest(snapshot)} if snapshot.exists() else None,'live_files_excluded':['logs/'+PID+'/native.log','logs/'+PID+'/run_status.json'],'new_followup_outputs_policy':'Preserve frozen candidates; create new versions rather than overwrite.'})

files=[]
for tree in ALLOWED:
    for p in tree.rglob('*'):
        if not p.is_file():continue
        if p==OUT/'CHECKSUMS.sha256' or p in (LOG/'native.log',LOG/'run_status.json'):continue
        if '__pycache__' in p.parts:continue
        files.append(p)
files.extend((inp,old_manifest))
files=sorted(set(files),key=rel)
write(OUT/'CHECKSUMS.sha256',''.join(digest(p)+'  '+rel(p)+'\n' for p in files))
print(json.dumps({'verdict':'CHECKPOINT','packet':str(OUT),'old_manifest_entries_preserved':len(old_rows),'frozen_file_count':len(files),'blueprint_sha256':digest(OUT/'blueprint.md'),'all_packet_checks_pass':all(checks.values()),'native_verifier_called':False},indent=2))
