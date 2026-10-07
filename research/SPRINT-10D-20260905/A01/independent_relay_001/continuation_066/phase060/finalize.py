from pathlib import Path
import json, hashlib, datetime

OUT=Path(__file__).resolve().parent
ROOT=Path.cwd().resolve()
assert OUT == ROOT/'results/c018_original/C018_NATIVE_LEAD_001/phase_060'
sha=lambda b: hashlib.sha256(b).hexdigest()

resume='''# Final finite phase060 handoff

Terminal verdict CHECKPOINT. Same UUID01a09429-b8f7-78d0-977a-047ebcf47f70 and problem c018_original/C018_NATIVE_LEAD_001. Original input unchanged. Explicit lead and independent reviewer gpt-6-astra / ultra; hidden backend UNVERIFIED. No061 or second lead launched. Original full problem UNRESOLVED, formalization NOT_COVERED.

## Accepted exact result

For the fixed original unit plane, coaxial rotational A/B with strict compact nesting and connected smooth nonempty shell cannot have equal full complex far fields after adding the SAME one separated ball C=B_r(c) with dist(c,ell)>r. Require all original admissibility and connected exteriors for A,B,A union C,B union C. The actual U_(A union C) has nonzero whole trace on boundary(B). The aligned case is covered with no invariant-sector multiplicity restriction. No uniform bound, arbitrary C, multiple common components, h merely positive or full-class uniqueness is claimed.

New proof: use the exact059 finite annihilator; recover coefficients at the safe phi=pi section; propagate on the complete connected fluid arc; prove the full transverse PDE and Cartesian axis regularity; match the sphere Cauchy data; identify the filled field with actual U_A; only then invoke aligned symmetry and the open toroidal sweep of sphere zeros. Normal source cancellation on C is derived from actual matching, while every A source is retained. No equality is continued through A or B.

## Evidence to read for reuse

Read S.md and P_CORE.md for the new proof. P.md/SUBMITTED_PROOF.md contains the complete exact059 S/P plus F; EXACT_INPUT_BINDING.json gives offsets and hashes. ATTACK contains executed hostile checks, not an additional theorem. SOURCE_MAP, DEPENDENCY_GRAPH and REPRO locate all evidence. Targeted native/public searches and actual primary PDF extraction are preserved. Borges-Lai Theorem3.1 was contextual only and no new paper theorem was imported.

One actual mature req1 started2026-09-19 21:37:33 UTC and returned21:48:42 UTC: correct0critical0gaps. Read the entire exposed resp1_structured.json/RETURNED_REPORT.json and ACCEPT for scope. Author read all exposed statement/report/verdict/repair fields; no private verifier files claimed read. Returned S is byte-identical, exposed text and structured object agree, and the request's full P is saved; return has no proof string. No mathematical rejection, repair, duplicate call, service failure or pending verification. Historical rejections and all predecessor bytes remain untouched.

The post-verdict archive patch failed preflight on duplicate RESUME operations before applying. FINALIZATION_ERROR and FAIL preserve it. The pending RESUME was retained byte-exactly in RESUME_PENDING.md before this final update. This was an archival repair, not a proof change or mathematical rejection. Exact candidate/response bindings and selected dependency bytes are rechecked by finalize.py; CHECKSUMS.sha256 covers the final phase files except itself.

## First open original arrow and ONE recommendation

First open original arrow: exclude or realize an exact admissible whole second zero boundary outside the selected phase060 family. No reduction from arbitrary original competitors to this family is proved. The selected family's aligned/high-multiplicity branch is now excluded, but full original terminal reachability remains unestablished.

Recommended next task, NOT dispatched: test aligned rotational strict nesting with C empty and dim_R E0>=2, preserving the actual same-plane response and both complete Cauchy traces. This is a future user decision; do not automatically start061.

## Operational closeout

Current instruction authorized one finite phase only. User reported the outer Goal ACTIVE for this instruction and root will pause after archival closeout. This lead did not operate Goal state, Git/GitHub, policy, publication, accounts, quotas, model settings, permissions or services. No install/upgrade, paid API, reset, B/WEB/support dispatch or formalization occurred. All new task files are under phase_060 and native memory is append-only under the same problem. Root handles publication and actual pause; this record does not claim either has happened.
'''
pending=OUT/'RESUME_PENDING.md'
if not pending.exists():
    pending.write_bytes((OUT/'RESUME.md').read_bytes())
(OUT/'RESUME.md').write_bytes(resume.encode('utf-8'))

req=json.loads((OUT/'req1.json').read_bytes().decode('utf-8'))
exact=json.loads((OUT/'EXACT_INPUT_BINDING.json').read_bytes().decode('utf-8'))
obj=json.loads((OUT/'resp1_structured.json').read_bytes().decode('utf-8'))
wrapper=json.loads((OUT/'resp1.json').read_bytes().decode('utf-8'))
status=json.loads((OUT/'REQUEST_STATUS.json').read_bytes().decode('utf-8'))
checks={}
for field,name,copy in [('statement','S.md','SUBMITTED_STATEMENT.md'),('proof','P.md','SUBMITTED_PROOF.md')]:
    data=(OUT/name).read_bytes()
    assert data==(OUT/copy).read_bytes()==req[field].encode('utf-8')
    assert len(data)==exact[field]['bytes'] and sha(data)==exact[field]['sha256']
    checks[field+'_exact_unchanged']=True
proof=req['proof'].encode('utf-8')
for key in ['dependency_statement','dependency_proof']:
    entry=exact[key]
    data=(ROOT/entry['path']).read_bytes()
    assert sha(data)==entry['sha256'] and len(data)==entry['bytes']
    assert proof[entry['offset_in_proof']:entry['offset_in_proof']+len(data)]==data
    checks[key+'_exact_unchanged']=True
assert sha((OUT/'P_CORE.md').read_bytes())==exact['new_core']['sha256']
assert obj['statement']==req['statement']
assert wrapper['structuredContent']==obj
for block in wrapper['content']:
    if block.get('type')=='text': assert json.loads(block['text'])==obj
assert obj['verdict']=='correct'
assert obj['verification_report']['critical_errors']==[] and obj['verification_report']['gaps']==[]
assert status['fresh_requests_executed']==1 and status['pending'] is False
checks.update(return_statement_exact=True,exposed_representations_equal=True,correct_zero_critical_zero_gaps=True,one_request_no_pending=True,new_core_unchanged=True)
record={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'checks':checks,'proof_sha256':exact['proof']['sha256'],'statement_sha256':exact['statement']['sha256'],'pending_resume_sha256':sha(pending.read_bytes()),'terminal_verdict':'CHECKPOINT','original_problem':'UNRESOLVED','new_claim_scope':'exact S only','predecessor_check_scope':'selected staged059 carrying S/P only; no whole-history audit claimed','no_phase061':True}
(OUT/'FINAL_CHECKS.json').write_bytes((json.dumps(record,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
files=sorted(p for p in OUT.rglob('*') if p.is_file() and p.name!='CHECKSUMS.sha256')
lines=[sha(p.read_bytes())+'  '+p.relative_to(OUT).as_posix() for p in files]
(OUT/'CHECKSUMS.sha256').write_bytes(('\n'.join(lines)+'\n').encode('utf-8'))
for line in lines:
    digest,name=line.split('  ',1)
    assert sha((OUT/name).read_bytes())==digest
print(json.dumps({'checks':checks,'checksum_entries':len(lines),'files_including_manifest':len(lines)+1,'manifest_sha256':sha((OUT/'CHECKSUMS.sha256').read_bytes()),'pending_verification':False,'original':'UNRESOLVED'},ensure_ascii=True,indent=2))
