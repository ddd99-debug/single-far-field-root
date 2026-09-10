"""One-block full proof repair and private immutable byte evidence; no math replay."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,difflib
D=Path(__file__).resolve().parent
assert D.name=='c016_m105_endpoint_repair_001' and D.parent.name=='.runtime'
B=D.parent.parent
C=B/'continuation_016/complete_all_m_kernel_candidate'
T=B/'continuation_016/verification/M105_complete_all_m_kernel_and_conditional_affine_branch_v1'
N=B/'.runtime/verification/results/20260910T213953Z_72acfb11afe8'
sha=lambda b:hashlib.sha256(b).hexdigest()
def enc(o):return (json.dumps(o,ensure_ascii=False,indent=2)+'\n').encode('utf-8')
def put(rel,data):
 p=D/rel;assert p.resolve().is_relative_to(D)
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb') as f:f.write(data)
 assert p.read_bytes()==data
 return p
def rec(p):
 b=p.read_bytes();b.decode('utf-8',errors='strict')
 return {'path':p.relative_to(D).as_posix(),'bytes':len(b),'sha256':sha(b)}
sources=[];original_reads=[]
def copy(source,rel,role):
 b=source.read_bytes();b.decode('utf-8',errors='strict');p=put(rel,b)
 sources.append({'original_absolute':str(source),'snapshot':p.relative_to(D).as_posix(),
                 'bytes':len(b),'sha256':sha(b),'byte_exact':True,'role':role})
 original_reads.append((source,b));return b

old=copy(C/'PROOF.md','original/PROOF.md','complete_original_submitted_author_proof')
assert sha(old)=='55959cbd66a5f7874b1ae5844becb73788740485eccda0f15988ba7c16be1236'
oldblock=b'    kappa_j^(m)<=j(j-1)/[2(2j+1)]<j/4.              (11)\n\nThis comparison uses m>=0 and remains true at both zero cases. Equations (8)--(11) yield uniformly in all such m, for j>=128,'
newblock=b'''    0<=kappa_j^(m)<=j(j-1)/[2(2j+1)]<=j/4.           (11)

To include all endpoints, put h=j-m in {0,...,j}. The integer product h(h-1) is nonnegative, including h=0,1, and is at most j(j-1). Since m+1>=1, this proves the middle upper bound. The final difference is j/4-j(j-1)/[2(2j+1)]=3j/[4(2j+1)]. Thus the final comparison is strict for j>=1 and is equality at j=m=0. Both zero-numerator cases j=m and j=m+1 are included with their appropriate strictness. Equations (8)--(11) yield uniformly in all such m, for j>=128,'''
assert old.count(oldblock)==1
start=old.index(oldblock)
new=old[:start]+newblock+old[start+len(oldblock):]
assert new.count(newblock)==1 and oldblock not in new
assert new[:start]==old[:start] and new[start+len(newblock):]==old[start+len(oldblock):]
put('PROOF.md',new)
for name in ('STATEMENT.md','ALL_M_STATEMENT.md'):
 b=copy(C/name,'original/'+name,'complete_unchanged_statement')
 put(name,b)
assert sha((D/'STATEMENT.md').read_bytes())=='72acfb11afe8f10dab67f3ff2235ffcf19a45de08af9f5ecc22906ba77b2545e'
adverse=copy(C/'ADVERSE_CHECKS.md','original/ADVERSE_CHECKS.md','complete_original_adverse_checks')
assert sha(adverse)=='58c05c0df9b203b14ce61ac6973cd94de2863b505075e60e9fa331182d997dc8'
addition=b'\n18. The global endpoint estimate is 0<=kappa_j^(m)<=j(j-1)/[2(2j+1)]<=j/4 for all integers j>=m>=0. The final comparison is strict for j>=1 and equality holds at j=m=0; the zero-numerator cases are retained. PROOF equation(11) and its following paragraph prove these exact ranges, as does the complete endpoint supplement. The prior universal strict sign was false at (0,0) and is preserved in the original submission and actual wrong report. All subsequent analytic tail uses have j>=128 and all finite coefficients remain the original exact formula, so neither theorem scope nor finite certificate changes.\n'
newadverse=adverse+addition;put('ADVERSE_CHECKS.md',newadverse)
copy(B/'.runtime/c016_affine_composition_audit_001/ENDPOINT_NOTE.md',
     'original/ENDPOINT_NOTE.preterminal.md','complete_preserved_preterminal_independent_observation')
for name in ('exact_all_m_certificate.py','original_interval_source.py'):
 copy(C/name,'unchanged_finite/'+name,'unchanged_complete_finite_code_no_reexecution')
for name in ['CERTIFICATE.json']+[f'HEAD_M{m}.json' for m in range(5)]+['M5_ALL_FINITE_ROWS.json']:
 copy(C/'raw_reports'/name,'unchanged_finite/'+name,'unchanged_complete_raw_finite_report')
cert=json.loads((D/'unchanged_finite/CERTIFICATE.json').read_bytes())
assert sha((D/'unchanged_finite/exact_all_m_certificate.py').read_bytes())==cert['driver_sha256']
assert sha((D/'unchanged_finite/original_interval_source.py').read_bytes())==cert['arithmetic_source_sha256']
for r in cert['artifacts']:
 b=(D/'unchanged_finite'/r['path']).read_bytes()
 assert len(b)==r['bytes'] and sha(b)==r['sha256']
raw=copy(T/'response.raw.json','failure_original/response.raw.json','complete_original_wrong_raw_response')
assert sha(raw)=='046d6f58e0379a411fd1e67683e330f2578a12f4678948187682ba721940b20c'
transport=copy(T/'TRANSPORT.json','failure_original/TRANSPORT.json','completed_original_transport')
ver=copy(N/'verification.json','failure_original/verification.json','complete_original_native_wrong_report')
copy(N/'RESULT.md','failure_original/RESULT.md','complete_original_native_result')
o=json.loads(raw);assert o==json.loads(ver)
assert o['verdict']=='wrong' and len(o['verification_report']['critical_errors'])==1 and o['verification_report']['gaps']==[]
tr=json.loads(transport)
assert tr['state']=='FINISHED' and tr['response_sha256']==sha(raw)
assert tr['finished_at_utc']=='2026-09-10T21:53:46.939767+00:00'
put('ROOT_REPORTED_TERMINAL.json',enc({'kind':'ROOT_REPORTED_NOT_RAW_TOOL_CAPTURE',
 'outer_session':97186,'terminal_chunk':'4d1793','exit_code_reported':0,
 'observed_completed_transport':'failure_original/TRANSPORT.json',
 'transport_finished_utc':tr['finished_at_utc'],'original_verdict':'wrong',
 'critical_errors':1,'gaps':0,'no_new_verdict_claim':True}))
changes=[]
for name,before,after in [('PROOF.md',old,new),('ADVERSE_CHECKS.md',adverse,newadverse)]:
 diff=''.join(difflib.unified_diff(before.decode('utf-8').splitlines(keepends=True),
   after.decode('utf-8').splitlines(keepends=True),fromfile='original/'+name,tofile=name))
 put(name+'.diff',diff.encode('utf-8'))
 changes.append({'file':name,'original_bytes':len(before),'original_sha256':sha(before),
                 'repaired_bytes':len(after),'repaired_sha256':sha(after)})
put('EXACT_REPAIR_MAP.json',enc({'kind':'ONE_EXACT_PROOF_BLOCK_AND_ONE_APPENDED_ADVERSE_ITEM',
 'proof_original_byte_start':start,'proof_original_byte_end_exclusive':start+len(oldblock),
 'proof_repaired_byte_end_exclusive':start+len(newblock),
 'original_block_sha256':sha(oldblock),'repaired_block_sha256':sha(newblock),
 'all_proof_prefix_and_suffix_bytes_unchanged':True,'adverse_original_complete_prefix_unchanged':True,
 'complete_statements_unchanged':True,'finite_code_and_reports_unchanged':True,'changes':changes}))
for source,b in original_reads:assert source.read_bytes()==b,str(source)
put('SOURCE_BINDINGS.json',enc({'format':'c016-m105-endpoint-repair-sources-v1',
 'observed_utc':datetime.now(timezone.utc).isoformat(),'sources':sources,
 'all_source_bytes_unchanged':True,'normalization':'NONE'}))
put('READBACK.json',enc({'format':'c016-m105-endpoint-repair-readback-v1',
 'source_snapshots':len(sources),'complete_statements_byte_equal':True,
 'finite_code_files':2,'full_finite_reports':7,'all_bound_artifacts_exact':True,
 'original_raw_and_native_wrong_reports_parsed_value_equal':True,
 'proof_exact_single_block_replacement_checked':True,'adverse_exact_append_checked':True,
 'original_wrong_preserved':True,'new_math_driver_model_verifier_POST_Lean':False,
 'only_new_private_directory_written':True}))
rows=[rec(p) for p in sorted(D.rglob('*')) if p.is_file()]
put('MANIFEST.json',enc({'format':'c016-m105-endpoint-repair-author-package-v1',
 'status':'AUTHOR_REPAIR_NOT_FRESH_VERIFIED','files':rows,
 'excluded_controls':['MANIFEST.json','CHECKSUMS.sha256','SEAL.json']}))
allrows=rows+[rec(D/'MANIFEST.json')]
put('CHECKSUMS.sha256',''.join(r['sha256']+'  '+r['path']+'\n' for r in allrows).encode('utf-8'))
for r in allrows:
 b=(D/r['path']).read_bytes();assert len(b)==r['bytes'] and sha(b)==r['sha256']
seal={'format':'c016-m105-endpoint-repair-terminal-byte-seal-v1',
 'sealed_utc':datetime.now(timezone.utc).isoformat(),'status':'AUTHOR_REPAIR_NOT_FRESH_VERIFIED',
 'manifest_files':len(rows),'source_snapshots':len(sources),'proof':rec(D/'PROOF.md'),
 'statement':rec(D/'STATEMENT.md'),'adverse':rec(D/'ADVERSE_CHECKS.md'),
 'supplement':rec(D/'SUPPLEMENT.md'),'source_bindings':rec(D/'SOURCE_BINDINGS.json'),
 'repair_map':rec(D/'EXACT_REPAIR_MAP.json'),'manifest':rec(D/'MANIFEST.json'),
 'checksums':rec(D/'CHECKSUMS.sha256'),'all_readbacks_match':True,
 'original_failure_preserved':True,'finite_code_and_reports_reexecuted':False}
put('SEAL.json',enc(seal));print(json.dumps(seal,indent=2))
