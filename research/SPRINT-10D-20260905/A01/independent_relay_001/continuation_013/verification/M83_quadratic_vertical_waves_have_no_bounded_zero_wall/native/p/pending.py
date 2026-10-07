"""Minimal M83 preterminal scaffold: frozen INPUTS only, no native output reads.

This script has no public-export or native-submit action. Final preparation
requires a separate explicit root terminal notice and actual writer inspection.
"""
from pathlib import Path
import argparse,json,sys
sys.dont_write_bytecode=True
from lossless_export_core import *
HERE=Path(__file__).resolve().parent
RELAY=HERE.parent.parent
assert HERE.name=='c013_m83_verifier_export_prepare'
CANDIDATE='M83_quadratic_vertical_waves_have_no_bounded_zero_wall'
SPEC='.runtime/c013_m83_spec.json'
SPEC_SHA='d59235aab99bb47e7261743b96be564fceca921924d9f66d17b32a1401594259'
REQUEST_SHA='e42838c224a04714637da5734a1dbb6bc285f3887d76335e4f2a32482457814d'
PUBLIC='continuation_013/quadratic_direction_wall'
READS={}
def raw(name):
 p=safe(RELAY,name);b=p.read_bytes()
 if name in READS:assert READS[name]==b,'Input drift during read'
 READS[name]=b;return b
def text(name):return raw(name).decode('utf-8-sig').replace('\r\n','\n').replace('\r','\n')
def read_inputs():
 assert digest(raw(SPEC))==SPEC_SHA
 spec=strict_json(raw(SPEC));assert spec['candidate']==CANDIDATE
 assert len(spec['append_complete_files'])==5
 core='.runtime/c013_m81_verifier_export_prepare/lossless_export_core.py'
 assert raw(core)==(HERE/'lossless_export_core.py').read_bytes()
 assert digest(raw(core))=='c31159b9dbb319d10f6acf20f8d48d75f869fb6b81e91bc9056c498a9f6b8377'
 validator='continuation_013/runtime/validate_continuation.py'
 assert digest(raw(validator))=='e1d2e0e8cb36ed636bd62d85ff47e4296ac798405786aee4a68d8b6d633de5f1'
 submitter='.runtime/submit_c013_complete.py'
 assert digest(raw(submitter))=='a675b91aa0a19c1604ca38ea3723ab42dfba0b7d56f4c0de4ff40078c11f7aea'
 root_export='.runtime/c013_m83_export.py';export_code=text(root_export)
 assert "DEST_REL = 'continuation_013/quadratic_direction_wall'" in export_code
 binding_name=PUBLIC+'/EXPORT_BINDING.json';binding=strict_json(raw(binding_name))
 assert binding['candidate']==CANDIDATE and binding['destination_relative_to_relay']==PUBLIC
 assert len(binding['files'])==7 and not binding['excerpts']
 whole=[]
 for row in binding['files']:
  a=raw(row['source_relative']);public=PUBLIC+'/'+row['export_relative'];b=raw(public)
  assert row['byte_exact'] is True and a==b and len(b)==row['bytes']
  assert digest(a)==row['source_sha256']==row['export_sha256']
  whole.append({'source_relative':row['source_relative'],'existing_public_relative':public,
    'bytes':len(b),'sha256':digest(b),'byte_exact':True})
 author=safe(RELAY,spec['author_source']).parent
 writer_name=relative(RELAY,author/'freeze_packet.py');writer=text(writer_name)
 assert 'BASE = Path(__file__).resolve().parent' in writer and 'path.relative_to(BASE).as_posix()' in writer
 manifest_name=relative(RELAY,author/'CHECKSUMS.sha256');raw(manifest_name)
 author_check=verify_manifest(RELAY,safe(RELAY,manifest_name),author)
 assert author_check['count']==5
 assert {p.relative_to(author).as_posix() for p in author.rglob('*') if p.is_file()}=={r['path'] for r in author_check['rows']}|{'CHECKSUMS.sha256'}
 pubmanifest=PUBLIC+'/EXPORT_CHECKSUMS.sha256';raw(pubmanifest)
 public_check=verify_manifest(RELAY,safe(RELAY,pubmanifest),safe(RELAY,PUBLIC))
 assert public_check['count']==8
 assert {p.relative_to(safe(RELAY,PUBLIC)).as_posix() for p in safe(RELAY,PUBLIC).rglob('*') if p.is_file()}=={r['path'] for r in public_check['rows']}|{'EXPORT_CHECKSUMS.sha256'}
 assert digest(raw(spec['statement_source']))==spec['statement_source_sha256']
 assert digest(raw(spec['author_source']))==spec['author_source_sha256']
 proof=text(spec['author_source']);fence=chr(96)*3
 for row in spec['append_complete_files']:
  name=row['path'];assert digest(raw(name))==row['sha256']
  assert any(r['source_relative']==name for r in whole)
  p=Path(name);proof+='\n\n# Complete accompanying file: '+p.name+'\n\n'+fence+('python' if p.suffix=='.py' else 'text')+'\n'+text(name)+'\n'+fence+'\n'
 proof+='\n\n# Fresh complete verification boundary\n\n'+spec['fresh_scope']+'\n'
 request={'statement':text(spec['statement_source']),'proof':proof}
 # Match submitter.write_text on this Windows host; do not read the live request.
 request_lf=json.dumps(request,ensure_ascii=False,indent=2)+'\n'
 saved=request_lf.replace('\n','\r\n').encode('utf-8')
 assert digest(saved)==REQUEST_SHA
 return {'candidate':CANDIDATE,'status':'PENDING_EXPLICIT_ROOT_TERMINAL',
  'root_reported_submit_tool':'66018a','root_reported_live_handle':57464,
  'root_reported_submit_time_utc':'2026-09-09T12:06:52.973932+00:00',
  'expected_saved_request_sha256':digest(saved),'expected_saved_request_bytes':len(saved),
  'assembled_LF_proof_bytes':len(proof.encode()),'assembled_LF_proof_sha256':digest(proof.encode()),
  'request_reconstructed_from_bound_sources_without_reading_native_outputs':True,
  'source_spec_sha256':SPEC_SHA,'existing_public_whole_bindings':whole,
  'author_manifest_check':author_check,'author_manifest_actual_writer_relative':writer_name,
  'public_manifest_check':public_check,'public_manifest_writer_relative':root_export,
  'input_reads':[{'relative':n,'bytes':len(b),'sha256':digest(b)} for n,b in sorted(READS.items())],
  'native_run_id_or_manifest_base':None,'native_files_or_status_read':False,
  'mathematical_acceptance_by_preparer':False,'native_or_solver_calls':0,'public_writes':0,
  'scope':'Pure analytic proof. No numerical program/replay is expected or invented. Existing public whole bindings avoid duplicate author appendix exports.'},spec['fresh_scope']

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--check-pending',action='store_true');args=ap.parse_args()
 observation,scope=read_inputs()
 if args.check_pending:
  assert strict_json((HERE/'PENDING_INPUT_BINDING.json').read_bytes())==observation
  assert (HERE/'FRESH_SCOPE.txt').read_bytes()==scope.encode()
  manifest=verify_manifest(RELAY,HERE/'PENDING_CHECKSUMS.sha256',HERE)
  assert {p.relative_to(HERE).as_posix() for p in HERE.rglob('*') if p.is_file() and p.name!='PENDING_CHECKSUMS.sha256'}=={r['path'] for r in manifest['rows']}
  print(json.dumps({'pending_inputs_unchanged':True,'native_outputs_read':False,'public_writes':0}));return
 for name,b in [('PENDING_INPUT_BINDING.json',encoded(observation)),('FRESH_SCOPE.txt',scope.encode())]:
  with (HERE/name).open('xb') as f:f.write(b)
 inventory=sorted(p for p in HERE.rglob('*') if p.is_file() and p.name!='PENDING_CHECKSUMS.sha256')
 with (HERE/'PENDING_CHECKSUMS.sha256').open('xb') as f:f.write(''.join(digest(p.read_bytes())+'  '+p.relative_to(HERE).as_posix()+'\n' for p in inventory).encode())
 verify_manifest(RELAY,HERE/'PENDING_CHECKSUMS.sha256',HERE)
 print(json.dumps({'pending_files':len(inventory),'request_sha256':REQUEST_SHA,
  'pending_manifest_sha256':digest((HERE/'PENDING_CHECKSUMS.sha256').read_bytes()),
  'native_outputs_read':False,'public_writes':0,'native_or_solver_calls':0},indent=2))

if __name__=='__main__':
 if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8')
 main()
