#!/usr/bin/env python3
"""Offline exact-source verifier. Usage: VERIFY_SOURCES.py records.json report.json.
No network. records must contain exact fetched UTF-8 content and GitHub blob sha.
"""
import hashlib,json,posixpath,re,sys
from pathlib import Path
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parent
def h(x): return hashlib.sha256(x.encode('utf-8') if isinstance(x,str) else x).hexdigest()
def blob(x):
 raw=x.encode('utf-8'); return hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
m=json.loads((ROOT/'SOURCE_BINDINGS.json').read_bytes())
rr=json.loads(Path(sys.argv[1]).read_bytes())
records={}
for r in rr:
 key=(r['ref'],r['path'])
 assert key not in records or records[key]['content']==r['content'],key
 records[key]=r
assert set(records)=={(s['ref'],s['path']) for s in m['sources']}
lookup={}; checks=[]
for s in m['sources']:
 r=records[s['ref'],s['path']];raw=r['content'].encode('utf-8')
 assert len(raw)==s['bytes'] and h(raw)==s['sha256']
 assert blob(r['content'])==s['git_blob_sha1']==r['sha']
 lookup[s['id']]=r
 checks.append(dict(id=s['id'],ref=s['ref'],path=s['path'],bytes=len(raw),sha256=h(raw),git_blob_sha1=blob(r['content']),retrieval_class=s['retrieval_class'],exact=True))
def txt(k):return lookup[k]['content']
def js(k):return json.loads(txt(k))
tick=chr(96)
pat=r'^- \[([^]]+)\]\(([^)]+)\) — (\d+) bytes; SHA-256 '+tick+r'([a-f0-9]{64})'+tick
idx={}
for x in re.finditer(pat,txt('index'),re.MULTILINE):
 label,url,size,digest=x.groups()
 if url.startswith('https://github.com/ddd99-debug/single-far-field-root/blob/'):
  p=urlparse(url).path.split('/');ref,path=p[4],'/'.join(p[5:])
 else:
  assert not url.startswith('http');ref=lookup['index']['ref'];path=posixpath.normpath(posixpath.join(posixpath.dirname(lookup['index']['path']),url))
 idx[ref,path]=dict(bytes=int(size),sha256=digest)
assert len(idx)==m['terminal_index_entries']
indexed=0
for c in checks:
 expected=idx.get((c['ref'],c['path']));c['terminal_index_present']=expected is not None
 if expected:
  assert c['bytes']==expected['bytes'] and c['sha256']==expected['sha256'];indexed+=1
prior=js('ROOT149_BYTE_AUDIT')
assert prior['selected_C149_sources']==59 and prior['terminal_index_entries']==199
prior_native={x['review']:x for x in prior['native_binding_checks']}
native=[]
for n in ['001','002']:
 prefix='math/review_'+n+'/'
 request=js(prefix+'REQUEST.json');accepted=js(prefix+'COORDINATOR_ACCEPTANCE.json')
 statement=txt('review_'+n+'_STATEMENT')
 proof=txt(prefix+'PROOF.md') if n=='001' else txt('proof2')
 actual=txt(prefix+'ACTUAL_RESPONSE.json') if n=='001' else txt('actual2')
 assert request['statement']==statement and request['proof']==proof
 assert json.loads(actual)['verdict']==accepted['verdict']=='correct'
 assert h(statement)==accepted['statement_sha256']
 assert h(proof)==accepted['proof_sha256']
 assert h(txt(prefix+'REQUEST.json'))==accepted['request_sha256']
 assert h(actual)==accepted['actual_response_sha256']
 historical=prior_native[n]
 for key in ['statement_sha256','proof_sha256','request_sha256','actual_response_sha256','native_response_sha256','native_run_id']:
  assert accepted[key]==historical[key]
 if n=='002':
  assert [{k:v for k,v in d.items() if k!='proof_inline'} for d in request['dependencies']]==js('deps2')
  assert len(request['dependencies'])==11
 inline=[]; raw=proof.encode('utf-8')
 for d in request['dependencies']:
  assert len(d['proof_inline'].encode('utf-8'))==d['bytes'] and h(d['proof_inline'])==d['sha256']
  p=rb'SHA256: '+d['sha256'].encode()+rb'\r?\nConsumed scope: [^\r\n]*\r?\n\r?\n'
  offsets=[x.end() for x in re.finditer(p,raw) if h(raw[x.end():x.end()+d['bytes']])==d['sha256']]
  assert offsets,d['path']
  inline.append(dict(path=d['path'],bytes=d['bytes'],sha256=d['sha256'],proof_inline_exact=True,embedded_in_frozen_proof_exact=True,consumed_scope=d.get('consumed')))
 native.append(dict(review=n,native_run_id=accepted['native_run_id'],statement_exact=True,proof_exact=True,request_and_actual_hash_match_acceptance=True,native_response_hash_matches_prior_audit=True,native_raw_body_reverified_now=False,prior_actual_native_semantic_equal=historical['actual_native_semantic_equal'],accepted_scope=accepted['accepted_scope'],excluded_scope=accepted['excluded'],statement_sha256=h(statement),proof_sha256=h(proof),request_sha256=h(txt(prefix+'REQUEST.json')),actual_response_sha256=h(actual),native_response_sha256=accepted['native_response_sha256'],inline_dependencies=inline))
readback=js('readback');assert readback['remote_all_bytes_equal'] is True
assert len(readback['files'])==76 and all(x['exact'] is True for x in readback['files'])
checked={(c['ref'],c['path']):c for c in checks};overlap=[]
for item in readback['files']:
 c=checked.get((item['remote_commit'],item['remote_path']))
 if c:
  assert all(c[k]==item[k] for k in ['bytes','sha256','git_blob_sha1']);overlap.append(item['remote_path'])
report=dict(round='C150',selected_sources=len(checks),reused_exact_C149_records=22,fresh_C150_design_fetches=10,all_selected_bytes_sha256_and_git_blobs_match=True,terminal_index_entries=len(idx),selected_indexed_sources=indexed,full_199_object_reaudit_performed=False,prior_59_source_review_is_historical=True,byte_checks=checks,native_binding_checks=native,review002_inline_dependencies_verified=11,historical_final_readback_entries=76,selected_exact_readback_overlap=len(overlap),current_local_workflow_observed_or_started=False,new_native_verification=False,new_formal_proof=False,mathematical_acceptance_added=False)
Path(sys.argv[2]).write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k not in ['byte_checks','native_binding_checks']},ensure_ascii=False))
