"""Root's scoped adjudication/delivery after actual native and Goal closeout."""
from pathlib import Path
from datetime import datetime, timezone
import json,hashlib

H=Path(__file__).resolve().parent;A=H.parents[1]
P=A/'native/generation/results/c018_topology/T001';E=A/'runtime/native_execution_002'
BASE='d7f9ef175a4f5cb9b2b5474d73e645a9c8bf7dd5'
OLD='01a080e3-282a-72b1-9b37-66bc1ef76205';NEW='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
def load(f):return json.loads(f.read_bytes())
def sha(raw):return hashlib.sha256(raw).hexdigest()
def write(f,text):
    assert not f.exists(),str(f)
    f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(text.rstrip()+'\n',encoding='utf-8',newline='\n')
def save(f,obj):write(f,json.dumps(obj,ensure_ascii=False,indent=2))
def copy(src,dst):
    assert not dst.exists(),str(dst)
    dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(src.read_bytes())

assert not (A/'ROOT_ADJUDICATION.json').exists()
exit_record=load(E/'PROCESS_EXIT.json');assert exit_record['exit_code']==0
old=load(E/'OLD_GOAL_FINAL_READBACK.json');new=load(E/'NEW_GOAL_FINAL_READBACK.json')
assert old==load(E/'OLD_GOAL_BEFORE.json') and old['goal']['threadId']==OLD and old['goal']['status']=='paused'
assert new['goal']['threadId']==NEW and new['goal']['status']=='paused'
process=load(P/'PROCESS_STATE.json');assert not process['pending_requests'] and not process['owned_native_helpers']['active_ids']
assert process['owned_native_helpers']['all_completed_and_closed']
frozen=P/'evidence/submission03_TP_repaired';sc=P/'evidence/submission02_SC'
returns=[]
for name in ('submission01','submission02_SC','submission03_TP_repaired'):
    d=P/'evidence'/name;q=load(d/'REQUEST.json');b=load(d/'BINDING.json');r=load(d/'RESPONSE_RAW.json')
    s=r.get('structuredContent') or json.loads(r['content'][0]['text'])
    assert s['statement']==q['statement'] and not r.get('isError')
    assert s['verdict']=='correct' and not s['verification_report']['critical_errors'] and not s['verification_report']['gaps']
    assert q['statement']==(d/'STATEMENT.md').read_text(encoding='utf-8') and q['proof']==(d/'PROOF.md').read_text(encoding='utf-8')
    assert all(sha((d/n).read_bytes())==v['sha256'] and len((d/n).read_bytes())==v['bytes'] for n,v in b['files'].items())
    returns.append({'submission':name,'statement_sha256':sha((d/'STATEMENT.md').read_bytes()),
      'proof_sha256':sha((d/'PROOF.md').read_bytes()),'request_sha256':sha((d/'REQUEST.json').read_bytes()),
      'raw_return_sha256':sha((d/'RESPONSE_RAW.json').read_bytes()),'actual_verdict':'correct',
      'critical_errors':[],'gaps':[],'return_statement_byte_equal':True})
reports=('reviews/R1/REPORT.md','reviews/R1/ADDENDUM.md','reviews/R2/REPORT.md',
         'reviews/R2/TP_REVISED_ADDENDUM.md','reviews/R2/SC_REPORT.md')
for n in reports:assert 'CORRECT' in (P/n).read_text(encoding='utf-8')
now=datetime.now(timezone.utc).isoformat()
save(A/'ROOT_ADJUDICATION.json',{'reviewed_by':'root_adjudicator','observed_utc':now,
 'manual_scope_review':'Complete T/P/G/F and both SC proofs read; R1/R2 original reconstructions and exact repair addenda read; root independently checked contact/normal-segment, reflection, all-mode propagation, edge traces, full resonance, affine forcing and H1 gluing. Exhaustive v1/v3 diff inspected.',
 'mathematical_result':'CORRECT_SCOPED_OBSTRUCTION','terminal_contribution':'DIRECT_BRIDGE_SCOPED_OBSTRUCTION',
 'original_targets':{'CB':'UNRESOLVED','SC':'UNRESOLVED'},'old_candidate':'FROZEN_NO_NEW_PROMOTION',
 'actual_fresh':returns,'independent_reports':{n:sha((P/n).read_bytes()) for n in reports},
 'fresh_actual_returns_reviewed':True,'independent_reports_reviewed':True,
 'source_privacy_reviewed':True,'complete_evidence_and_failure_history_reviewed':True,
 'minimal_historical_dependencies_reviewed':True,'canonical_write':False,
 'formalization':'NOT_FORMALIZED','worldwide_novelty':'NOT_ASSERTED',
 'not_closed':['strict nesting without shared open wall','nonnested pair and hidden common fluid',
               'full actual nonaxisymmetric matching outside the obstruction class'],
 'one_next_decision':'Retire nested shared-wall connector transfer; require a complete original-plane response construction outside that class before further topology surgery.',
 'SC_limit_feedback_scope':'Fixed separated central sphere; bounded compatible outgoing H^(1/2) x H^(-1/2) data; no moving-geometry/unbounded-data uniformity.'})
save(A/'FINAL_CONTROL_STATE.json',{'observed_utc':now,'T0':'2026-10-02T05:35:06Z',
 'hard_deadline_utc':'2026-10-02T17:35:06Z','old_goal_id':OLD,'old_goal':'paused',
 'old_goal_byte_equivalent_readback':True,'new_goal_id':NEW,'new_goal':'paused',
 'new_native_uuid':NEW,'new_problem':'c018_topology/T001','native_process_exit':exit_record,
 'owned_helper_roles_completed_closed':5,'owned_verification_requests_returned':3,
 'pending_owned_roles':0,'pending_owned_verifier_requests':0,'hidden_backend_queue':'UNKNOWN',
 'old_native_resumed':False,'new_native_math_turns':1,'execution_attempts':2,
 'first_attempt_math_started':False,'second_attempt_same_new_UUID':True,
 'actual_old_goal_receipt_sha256':sha((E/'OLD_GOAL_FINAL_READBACK.json').read_bytes()),
 'actual_new_goal_receipt_sha256':sha((E/'NEW_GOAL_FINAL_READBACK.json').read_bytes()),
 'pause_interface':'supported thread/goal/set; then thread/goal/get readback',
 'automatic_next_stage':False,'canonical_write':False})

copy(frozen/'STATEMENT.md',A/'STATEMENT.md');copy(frozen/'PROOF.md',A/'PROOF.md')
copy(P/'ATTACKS_AND_FAILURES.md',A/'ATTACKS_AND_FAILURES.md')
proof=(frozen/'PROOF.md').read_text(encoding='utf-8')
component2=proof.split('# Component 2: lead/PORT_BRIDGE_PROOF.md\n',1)[1].split('# Component 3: lead/GEOMETRY.md\n',1)[0]
write(A/'PHYSICAL_MATCHING.md','# Exact primary-proof excerpt\n\nByte-bound full proof is PROOF.md, SHA256 '+sha((A/'PROOF.md').read_bytes())+'. This excerpt contains the full true-port argument; the complete finite geometry follows as Component3 of that same proof. No new acceptance is asserted for an edited extract.\n\n'+component2)
copy(P/'TOPOLOGY_CERTIFICATE.md',A/'TOPOLOGY_CERTIFICATE.md')
write(A/'DEPENDENCY_SCOPE.md','''# C096 closed dependency and contribution scope

INPUT_MANIFEST.json pins 24 exact frozen inputs at d7f9ef175a4f5cb9b2b5474d73e645a9c8bf7dd5. Input/hash matches are not verdicts.

| Input | Actual use | Topology/regularity/uniformity boundary |
|---|---|---|
| C095 result, sections, correction, reports | Historical scope and interface navigation | Preserved frozen; no N/R/J/degree premise in new T/P/G/F; no old verdict inherited |
| C068 actual req2b proof and statement | Existing finite tree/sphere outgoing convergence | Fixed finite prefix, logarithmic cutoff; does not make a complete positive-width connected root; not counted new |
| Hatcher AT / 3M; Souza1110.5961 | Exact MV, VK, boundary-sphere and smooth embedded-ball statements checked | Full assumptions/proofs reproduced or applied explicitly in primary proof; standard input diagnostics |
| Garofalo–Lin1986 Theorem1.2(i) | New carrying boundary continuation step | Real symmetric Lipschitz uniformly elliptic potential-free divergence equation; harmonic lift in dimension4; no analytic-wall assumption |
| Behrndt–terElst1403.3167 | Whole-boundary resonance-relation reference | Actual edged-port quotient/lift and compatibility derived separately; complete kernels retained; no uniform geometry inverse |
| Hu–Liu reflection and Kirsch1993 sphere map | SC local reflection and exact outgoing background | Original coefficient-one plane; complete fields; changing-space limit separately proved, not inherited from a shape theorem |
| New selected-contact T and full true-port P | Main C096 direct bridge | Proper nesting + connected materials/exteriors + open common wall; actual positive geometry; all sources/modes and prescribed affine load |
| New finite SC cap theorem and limit L | Independent physical attack/auxiliary convergence | Exact named cap family; infinite tail at each positive width; fixed-geometry convergence does not supply matching or a connected multi-device endpoint |
| CB rank36 calculation / diagonal derivative | Exact author diagnostic / standard calibration | No nonlinear finite-radius inverse, off-diagonal seed, or general uniqueness; no inherited fresh |

Full private mathematical sources/review records are under topology_T001; local public full-paper corpus/renderings/logs are retained with hashes in ARCHIVE_CURATION.json. No F040/C033 or unsupplied fill/split proof is a carrying dependency. No worldwide-first or Lean claim.
''')

result=f'''# C096 / T001 — topology-restricted research result

**CB=UNRESOLVED; SC=UNRESOLVED.** This finite stage did not construct an exact pair or prove either complete target. It established a complete scoped physical obstruction with independent checks.

For the same fixed k>0,d and coefficient-one plane, bounded nonempty path-connected C∞ one-sided materials with connected own exteriors satisfy: if D1⊂D2 and their boundaries share a nonempty relatively open patch, then complete complex far-field equality forces D1=D2. No analytic wall, size, nonresonance or simple eigenspace assumption is used. The new contact selection handles arbitrary flat C∞ transitions on actual fluid normal segments; the potential-free lift and weak reflection meet the checked boundary-continuation theorem.

The finite cylinder/remote-node construction includes every new/old wall, the true edged fluid port, all interior kernels, and the fixed nonzero exterior plane load. Its full Cauchy-relation gluing is equivalent to actual same-data fields. For a proper nested connected pair retaining an open common wall this intersection is empty, even after spectral retuning. Therefore merely connecting the old separated pair while preserving those final hypotheses cannot transfer its equal-data property. This is the new terminal contribution; it is not a degree restatement or thin-tube limit.

Topology is proved in the actual smooth embedded category: SC is precisely the embedded-ball class and SC is a proper subset of CB. Tree joins of ball and m torus nodes are CB with π1=F_m and are SC exactly when m=0. A remote ball completion gives a finite SC test; a torus completion is CB and fails SC. Distinctness has a fixed equatorial witness.

The independent finite capped-ring SC test includes both cap disks and both rims with the actual unit plane. Varying its arc length cannot self-match, and each positive cut width has infinitely many nonzero azimuthal orders. Its separate slot-limit theorem gives genuine all-response convergence, but this is auxiliary: neither convergence nor spectral rank makes a finite exact root. The rank36 spectral diagnostic was replayed in exact arithmetic and remains author-level evidence. Standard topology and diagonal-derivative tools are not counted as new terminal breakthroughs.

**Evidence:** final exact primary proof `{sha((A/'PROOF.md').read_bytes())}`; actual fresh submission03 returned `correct`, errors/gaps empty. Original submission01 and all six precision corrections are preserved separately. Two fresh nonauthor contexts independently reconstructed full T/P/G/F and checked revised bytes; R2 separately checked the exact SC/cap/L submission02, whose actual fresh also returned `correct`. No actual mathematical rejection occurred; genuine wording defects, failed proposals and tool errors remain recorded. No formalization, external peer review or global-first claim. [Complete statement](STATEMENT.md), [complete proof](PROOF.md), [actual submission/return](topology_T001/evidence/submission03_TP_repaired/), [independent reviews](topology_T001/reviews/), [full native result](topology_T001/RESULT.md).

**Still open:** exact full original-plane matching outside the nested/shared-open-wall class, or a general obstruction there. Strict nesting without a common patch, nonnested pairs and hidden common fluid are not reduced to this theorem. No topology-compatible controlled near-root was obtained.

**One next decision:** retire the nested shared-wall connector transfer ansatz; establish a full original-plane response construction outside that class before further topology surgery. No next batch was started.

The old Goal `{OLD}` is unchanged and paused. The new actually created/bound Goal/native context `{NEW}` is now paused through the supported interface and read back; its native process exited normally0 at `{exit_record['at']}`. Three authors and two independent reviewers are closed; all three actual verification requests returned. Hidden backend queue/identity remains UNKNOWN. FINAL_CONTROL_STATE and exact lifecycle receipts separate Goal state from process state. C095 editing remains frozen; C064, local fork/index, canonical and PR91 merge status remain untouched. The private additive archive is prepared only after this mature checkpoint; remote commit/readback receipts are later operational observations, not predicted here or mathematical acceptance.
'''
write(A/'RESULT.md',result)
copy(A/'RESUME.md',A/'execution_evidence/ROOT_RESUME_ACTIVE_CHECKPOINT.md')
(A/'RESUME.md').write_text(f'''# C096 actual paused recovery point

Old Goal {OLD}: unchanged paused. New Goal/native {NEW}: actually paused and bound to c018_topology/T001. CB and SC UNRESOLVED. Native exit0 at {exit_record['at']}; all5 helper roles and all3 actual fresh requests returned. One mathematical turn followed same-UUID interface recovery; no new old-native turn. No C097.

Read RESULT.md, exact STATEMENT.md/PROOF.md, ROOT_ADJUDICATION.json, FINAL_CONTROL_STATE.json, topology_T001/TRANSFER_COROLLARY.md, both reviewers and their repair addenda. All original and revised submissions/returns remain separately hash-bound. The active root checkpoint is preserved under execution_evidence/ROOT_RESUME_ACTIVE_CHECKPOINT.md. Preserve old C093–C095 sources, C064, fork/index and canonical.

One next decision is retirement of nested shared-wall connection transfer, followed only on new authorization by a full original-plane response construction outside that class. No exact CB/SC pair or all-class uniqueness was achieved. Archive/readback receipts are under runtime/publication after actual publication; never infer a Git commit or acceptance from this recovery text. No autonomous wakeup/next batch is promised.
''',encoding='utf-8',newline='\n')
write(A/'PAUSE_HANDOFF.md',f'''# C096 supported pause and safe handoff

At {now}, exact supported Goal readbacks show old {OLD} paused unchanged and new {NEW} paused. New native process exit0 recorded at {exit_record['at']}. All3 authors and2 nonauthor reviewers completed/closed; actual3 fresh requests all returned. Raw native event completion is local and hashed; hidden backend queues UNKNOWN. No process was force-killed, old lead resumed, or database directly edited.

The mature theorem is scoped nested/shared-open-wall rigidity plus complete positive-geometry true-port obstruction, not full CB/SC resolution. Primary proof and all initial/revised real evidence are saved. The native process and Goal are distinct facts. Private curation/readback is an outer-root operation and does not launch mathematics. No C097, normal-service restart, canonical change, public release, expert mail or PR merge.

Recovery entry RESUME.md; maintain frozen old project and intentional local/remote divergence. Later publication receipts report their own real times.
''')
write(A/'ROUTE_SELF_REVIEW.md','''# C096 route self-review

The stage actually tested positive connector physics and a finite genus-zero cut-ring. It did not stop at topology pictures, generic log convergence, interface notation or spectral retuning. The selected-contact theorem followed by full edge-energy gluing rules out an entire nested common-wall transfer mechanism, including changed actual fields and all resonances. The cap response separately shows an exact infinite-angle burden; its true slot limit corrects an initially false screen suggestion but supplies no finite matching.

The initial T/P proof had an unused false global locality sentence and precision defects. They were exposed by a nonauthor, preserved, corrected without altering T, and checked independently by both same reviewers plus a new exact fresh. Mathematical correctness, terminal scope and archive are separate. No spectral rank, convergence, correct label or original candidate was promoted to a full new-goal result.

First remaining arrow: complete original-plane non-diagonal matching outside nested shared-open-wall geometry, retaining all physical walls and full response. One next decision: retire this connector ansatz and require that construction before more surgery. This stage does not begin it. Both original branches UNRESOLVED; old Goal/evidence unchanged.
''')
write(A/'ARCHIVE_GUIDE.md','''# C096 private exact source archive

Root STATEMENT.md and PROOF.md are byte-exact aliases of native submission03_TP_repaired. topology_T001 preserves the mathematical directory layout: complete initial/revised submissions, exact real fresh returns/bindings, two independent reconstructions/addenda, complete finite SC proof and its separate limit, standard-input topology, true physical bridge, actual geometry, author attacks and exact arithmetic diagnostic. Every later author application has its own scope; old verdicts are not inherited.

INPUT_MANIFEST.json pins the 24 already archived historical inputs at baseline d7f9ef175a4f5cb9b2b5474d73e645a9c8bf7dd5. They are not recast as new proof premises or duplicated wholesale. ARCHIVE_CURATION.json records byte-exact native copies and local-only omissions. Native checksums cover the larger local corpus, including public PDFs, screenshots and reading logs; these are not the curated remote allowlist. The same unchanged author policy excludes binaries. Public full papers, configuration, raw account/model event streams and duplicated inputs stay local, without an encoding workaround.

execution_evidence preserves supported Goal calls/readbacks, actual normal exits, initial interface failure and same-new-UUID recovery. Broad native thread/turn event dumps stay local; a concise completion identity is pinned to their real SHA256. Mathematical finite requests/returns remain literal. Original and new Goals were paused before Git curation. Later publication receipts cannot be self-included in their own commit; runtime/publication/REMOTE_READBACK.json and operation records give their actual later observations locally.

The existing alternate-index/commit-tree flow creates one additive commit with sole parent the clean remote baseline, never resetting or pushing the reserved local C064 ancestry. It preserves the original index, policy, excluded files, canonical, all old evidence, PR91 draft/unmerged status, Issue89 body and old comments. Per-file authenticated immutable remote reads compare actual bytes/hashes. Git blob OIDs and commit IDs differ from SHA256 file hashes. Archive/CI does not confer mathematical acceptance. No public release, specialist mail or automatic next batch.
''')
with (A/'GOAL_TRANSITION.md').open('a',encoding='utf-8',newline='\n') as out:
    out.write(f'\n## Actual final transition {now}\n\nOld Goal readback is exactly unchanged and paused. New supported Goal {NEW} is actually paused, not complete; native process exited0. Exact goal calls/readbacks are curated in execution_evidence; FINAL_CONTROL_STATE separates actual Goal and process states. No C097 or old-native turn.\n')
snapshot=load(H/'SNAPSHOT.json');write(H/'PR_TITLE.txt',snapshot['pr']['title'])
write(H/'PR_ADDITION_TEMPLATE.md','<!-- A01-C096-T -->\nC096: #89; CB/SC UNRESOLVED.')
write(H/'ISSUE_COMMENT_TEMPLATE.md',f'''<!-- A01-C096-T -->
C096/T001 private topology research checkpoint, commit `{{{{HEAD}}}}`, sole parent `{BASE}`. Old candidate/editing and all old evidence are frozen without promotion.

CB and SC remain **UNRESOLVED**. New complete scoped result: for the same fixed unit plane, two bounded connected C∞ smooth one-sided materials with connected exteriors, proper nesting and any open common material wall cannot share the entire complex far field. The selected-contact proof handles nonanalytic flat seams using only real fluid normal segments, full jets, a potential-free lift and checked weak reflection/SUCP.

The positive material connector crosses a genuine edged fluid port. The complete energy trace, every resonant kernel/compatibility constraint, original nonzero affine plane load, all walls and full outgoing response are retained. Full H1 value/conormal gluing is equivalent to actual same-data fields; hence the relation intersection is empty. This rules out transfer of the old nested separated pair by any admissible positive connection/retuning that preserves connectedness, nesting and an open common old wall. It does not exclude other CB/SC configurations.

SC is exactly the smooth embedded-ball class in the stated exterior category; tree joins of tori preserve handles and are CB but fail SC. The independently tested finite capped ring has both real caps/rims, injective arc-length data and an infinite azimuthal tail at every positive width. Its separately checked true slot-response convergence is auxiliary and does not supply finite matching. Rank36 spectral retuning was replayed exactly but is no nonlinear root evidence.

Final exact primary proof SHA256 `{sha((A/'PROOF.md').read_bytes())}`. Actual fresh for original primary, repaired primary and separate SC/L all returned correct with empty errors/gaps; requests and returns are literal and separately bound. Two fresh nonauthors independently reconstructed the full primary and its exact repair; R2 separately reconstructed SC/L. An unused false locality sentence and precision defects were exposed and fixed; original bytes/reviews remain. No actual wrong verdict, Lean, global-first or external peer-review claim. No controlled CB/SC near-root or exact pair was obtained.

First remaining arrow: full original-plane non-diagonal matching outside nested shared-open-wall geometry. One next decision: retire that connector transfer ansatz before further surgery.

[Result](https://github.com/ddd99-debug/single-far-field-root/blob/{{{{HEAD}}}}/{A.relative_to(A.parents[4]).as_posix()}/RESULT.md); [complete proof](https://github.com/ddd99-debug/single-far-field-root/blob/{{{{HEAD}}}}/{A.relative_to(A.parents[4]).as_posix()}/PROOF.md); [exact evidence and reviews](https://github.com/ddd99-debug/single-far-field-root/tree/{{{{HEAD}}}}/{A.relative_to(A.parents[4]).as_posix()}/topology_T001).

Old Goal `{OLD}` unchanged paused; one new supported Goal/native `{NEW}` actually created/bound and now paused. Same-new-UUID startup normalization recovery retained; one mathematical turn, all3 authors and2 reviewers closed, all3 actual fresh returned, native normalexit0. Hidden backend identity/queue UNKNOWN. C095 editing/C064/fork/index/canonical remain preserved; no PR91merge, public release, contact, purchase, installation, normal-service restart or C097. Remote byte readback and policy CI are later operational checks, never mathematical promotion.
''')
print(json.dumps({'root_adjudicated':True,'old_goal':'paused unchanged','new_goal':'paused',
                  'native_exit':0,'CB':'UNRESOLVED','SC':'UNRESOLVED','archive_not_yet_prepared':True}))
