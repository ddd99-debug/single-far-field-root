"""Private, one-time byte snapshot and local exact-composition diagnostic.
Does not run upstream mathematical programs or contact a service.
"""
from pathlib import Path
from datetime import datetime,timezone
from fractions import Fraction
import hashlib,json,subprocess,sys,difflib
sys.dont_write_bytecode=True
B=Path(r'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001')
C=B/'continuation_016'
D=Path(__file__).resolve().parent
W=B/'.runtime/generation'
def sha(data): return hashlib.sha256(data).hexdigest()
def put(name,obj):
    p=D/name
    assert not p.exists(), str(p)
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_bytes((json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode())
def now(): return datetime.now(timezone.utc).isoformat()
sources=[
 ('QTAIL_SCALAR_REPAIR.md',C/'complete_actual_source_candidate/previous_packet/PROOF_002.md','FULL read 17fc3f; exact S1/S2/S3 and original weighted S10'),
 ('M02_COMPLETE_PROOF.md',C/'complete_actual_source_candidate/dependencies/M02_COMPLETE_PROOF.md','FULL read d74101; actual fixed input, finite/infinite joining proof; current block02 code/report supplies its finite inequalities'),
 ('TAIL_COMPLETE_PROOF.md',C/'complete_actual_source_candidate/dependencies/TAIL_COMPLETE_PROOF.md','FULL read 90350a; input and quadratic commutator, original order-1/2 necessary bound'),
 ('ACTUAL_SOURCE_COMPLETE_PROOF.md',C/'complete_actual_source_candidate/ACTUAL_SOURCE_COMPLETE_PROOF.md','FULL read 40d35c; forced actual source and all-shell map; individual-summand lower not imported'),
 ('SIGNED_COMPLETE_PROOF.md',C/'complete_actual_source_candidate/signed/SIGNED_COMPLETE_PROOF.md','FULL read 232dc3; exact even transform, full Q, central/overflow; no old verdict premise'),
 ('COMPLEX_ORDER_BLUEPRINT.md',C/'complete_complex_mixed_candidate/snapshot/native/mathematics/blueprint.md','Only complete Lemmas4-5/Theorem6 lines331..827 read 640477 in this audit; full original bytes preserved; unrelated complex-order or final-target sections are not new acceptance targets'),
 ('OLD_MIXED_PATH_TRANSFER.md',C/'complete_mellin_borel_candidate/snapshot/mixed/TRANSFER.md','FULL read 1fd883; comparison-map identification only; not required for conditional QTAIL exclusion'),
 ('N1_N22_PROOF.md',W/'data/relay001/continuation_016_explicit_source.refs/new/PROOF_NEW.md','FULL read b7ae09; complete first-radiation definitions, errors and exact actual map'),
 ('N1_N22_SOURCE_AUDIT.md',W/'data/relay001/continuation_016_explicit_source.refs/new/SOURCE_AUDIT.md','FULL read 266719; mathematical reconstruction only, no author verdict premise'),
 ('EXPLICIT_SOURCE_DEFINITION.md',W/'results/relay001/continuation_016_explicit_source/SOURCE_DEFINITION.md','FULL read 45eb86; exact proposed B17 target compared with N5/N9/N10/N11/N15a/N18'),
 ('PROVISIONAL_B17_KERNEL_PROOF.md',W/'results/relay001/continuation_016_explicit_source/PROOF_KERNELS.md','FULL read c2bcbd; supplied separately as proposed B17 proof, NOT accepted by the composition theorem'),
 ('PROVISIONAL_B17_BOREL_PROOF.md',W/'results/relay001/continuation_016_explicit_source/PROOF_BOREL.md','FULL read 690277; B17 explicitly provisional; error consequence independently proved in own PROOF'),
 ('M02_certify_blocks.py',W/'results/relay001/continuation_016_endpoint_residual/certify_blocks.py','FULL read 742143; unchanged original code supplied; NOT rerun; only mode02 needed'),
 ('M02_block_02_certificate.json',W/'logs/relay001/continuation_016_endpoint_residual/block_02_certificate.json','Complete raw report snapshot and parsed binding/inequality readback here; NOT a new interval-LU calculation'),
]
rows=[]
for name,path,scope in sources:
    raw=path.read_bytes()
    target=D/'sources'/name
    assert not target.exists(), str(target)
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_bytes(raw)
    assert target.read_bytes()==path.read_bytes()
    rows.append({'snapshot':str(target.relative_to(D)).replace('\\','/'),'original':str(path),'bytes':len(raw),'sha256':sha(raw),'read_scope':scope})
put('SOURCE_RECEIPT.json',{'classification':'PRIVATE_SOURCE_BYTE_BINDINGS_NOT_VERDICT','at_utc':now(),'sources':rows,'external_source_reads_this_audit':[],
 'live_output_reads':False,'source_mutations':False,'mathematical_scope':'Complete downstream conditional composition only; B17 provisional; no QTAIL4/global claim.',
 'original_problem_re_read':False,'original_problem_scope':'Unchanged original context known from parent; this audit reads only requested necessary stable mathematical sources.',
 'source_completeness':'All snapshots are full original files, including the complex blueprint whose actually read/used scope is explicitly limited. No text normalization or hidden redaction.',
 'references_not_imported':'Historical verdicts, unused source theorems, third-party retrieval texts and other live runs are not premises.'})

# Source-bind the existing exact report, inspect all stored rational bounds,
# but do NOT execute its generating program or recalculate interval LU.
code=(D/'sources/M02_certify_blocks.py').read_bytes()
raw=(D/'sources/M02_block_02_certificate.json').read_bytes()
cert=json.loads(raw)
assert cert['source_sha256']==sha(code)
assert cert['block']=='02'
q=int(cert['arithmetic_scale'])
assert q==10**110
assert cert['all_d_0_through_131_certified_nonzero'] is True
assert cert['finite_head_degrees']==[2,129]
assert Fraction(cert['sharper_inverse_bound_rational'])==13
assert int(cert['computed_inverse_bound_numerator'])<13*q
rows_n=[int(x) for block in cert['blocks'] for x in block['inverse_row_bound_numerators']]
assert len(rows_n)==128 and max(rows_n)==int(cert['computed_inverse_bound_numerator'])
assert all(x<13*q for x in rows_n)
degrees=sorted(n for block in cert['blocks'] for n in block['degrees'])
assert degrees==list(range(2,130))
tail=Fraction(*map(int,cert['tail_exact_rational']))
assert 0<tail<Fraction(1,10**100) and 13*tail<1
put('EXISTING_M02_BINDING_READBACK.json',{
 'classification':'EXISTING_REPORT_BINDING_AND_STORED_INTEGER_READBACK_NOT_RERUN',
 'code_sha256':sha(code),'raw_report_sha256':sha(raw),'exact_code_report_sourcehash_match':True,
 'mode':'02','degree_count':len(degrees),'all_stored_inverse_rows_below_13':True,
 'computed_inverse_numerator':cert['computed_inverse_bound_numerator'],'arithmetic_scale':str(q),
 'tail_exact_rational':cert['tail_exact_rational'],'tail_times_13_less_than_one':True,
 'recalculated_interval_LU':False,'scope':'Raw certificate and its exact generating source are complete; stored assertions are not a substitute for checking the code and analytic joining tail in a fresh proof audit.'})

start=now()
p=subprocess.run([sys.executable,'-Xutf8','-B',str(D/'exact_composition_checks.py')],cwd=D,capture_output=True)
finish=now()
for name,data in [('exact_composition.stdout.json',p.stdout),('exact_composition.stderr.txt',p.stderr)]:
    target=D/name
    assert not target.exists()
    target.write_bytes(data)
put('EXACT_COMPOSITION_EXECUTION.json',{'started_at_utc':start,'finished_at_utc':finish,'argv':[sys.executable,'-Xutf8','-B',str(D/'exact_composition_checks.py')],
 'cwd':str(D),'returncode':p.returncode,'stdout_sha256':sha(p.stdout),'stderr_sha256':sha(p.stderr),
 'prior_interactive_execution':{'tool_chunk':'5a2df6','exit_code':0,'checks':636,'classification':'Actually observed tool output; raw subprocess receipt here is the separately saved same-code run'},
 'scope':'Only the new exact finite diagnostic ran; no upstream source program, native/model/verifier or external API ran.'})
assert p.returncode==0 and not p.stderr
diag=json.loads(p.stdout)
assert diag['total_exact_checks']==636
assert diag['source_sha256']==sha((D/'exact_composition_checks.py').read_bytes())
for name in ['PROOF_before_integer_class_qualification.md','PROOF_intermediate_integer_classes.md']:
    old=(D/'archive'/name).read_text(encoding='utf-8')
    new=(D/'PROOF.md').read_text(encoding='utf-8')
    target=D/'archive'/(name+'.to_final.diff')
    assert not target.exists()
    target.write_bytes(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile=name,tofile='PROOF.md')).encode())
put('FAILURES_AND_REVISIONS.json',{
 'classification':'COMPLETE_ACTUAL_LOCAL_FAILURE_AND_REVISION_RECORD',
 'mechanical_lookup':[{'tool_chunk':'c9c096','exit_code':1,'result':'rg --files within ignored native directories produced no matches; no source absence inferred.',
                      'resolution':'Direct Get-ChildItem inventory 553c50 exit0 found the actual stable code/report. No native source changed.'}],
 'mathematical_draft_precision':[{'original':'archive/PROOF_before_integer_class_qualification.md','issue':'Class allowed general real s>=1 but explanatory s-fold diagonal argument was literally integer-only.',
 'intermediate':'archive/PROOF_intermediate_integer_classes.md','intermediate_change':'Qualified class parameter as integer; no actual application changed.',
 'final_change':'Restored real s>=1 and proved sum a_n^s <= (sum a_n)^s explicitly in Section4 and applied it in (21), following both own readback finding and parent independent readback suggestion.',
 'scope':'No other mathematical source-map or theorem claim changed; both original draft bytes and exact diffs retained.'}],
 'failed_math_runs':[],'new_model_or_verifier_calls':[],'B17_acceptance_claim':False})
print(json.dumps({'snapshotted_files':len(rows),'snapshot_bytes':sum(r['bytes'] for r in rows),'exact_checks':diag['total_exact_checks'],
 'code_report_binding_match':True,'root':str(D),'provisional_B17':True},indent=2))
