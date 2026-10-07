"""Prepare explicit final mappings after root's terminal notice; no public writes."""
from pathlib import Path
import json,sys
sys.dont_write_bytecode=True
from lossless_export_core import *
H=Path(__file__).resolve().parent;R=H.parent.parent
require_terminal_authorization(H)
run='.runtime/verification/results/20260909T112223Z_ee1d43e01b91'
candidate='M81_quadratic_graph_distributions_and_physical_bridge'
mapping={};private={}
for p in sorted((R/run).rglob('*')):
 if not p.is_file():continue
 n=p.relative_to(R/run).as_posix()
 if n=='log.md':private[n]='Full native conversation includes raw third-party retrieval and input; exact operational excerpts separately bound.'
 elif n.startswith('sources/') and n!='sources/MANIFEST.json':private[n]='Complete primary PDF/text or raw theorem search JSON remains private; path-based classification, not only generic raw keys.'
 else:
  prefix='n/'
  if n.startswith('computations/'):prefix='c/'
  elif n.startswith('helper/'):prefix='h/'
  elif n.startswith('audit_memory/'):prefix='ms/'
  elif n.startswith('sources/'):prefix='src/'
  mapping[n]=prefix+p.name
request='continuation_013/verification/'+candidate
reqmap={p.name:'q/'+p.name for p in sorted((R/request).iterdir()) if p.is_file()}
assert set(reqmap)=={'statement.md','proof.md','request.json','TRANSPORT.json','response.raw.json'}
mem='.runtime/verification/memory/20260909T112223Z_ee1d43e01b91'
memmap={p.name:'m/'+p.name for p in sorted((R/mem).iterdir()) if p.is_file()}
cfg={'candidate':candidate,'run_id':'20260909T112223Z_ee1d43e01b91','run_relative':run,
 'memory_relative':mem,'request_directory_relative':request,'destination_relative_to_relay':request+'/native',
 'input_spec_relative':'.runtime/c013_m81_prepare/m81_spec.json',
 'input_spec_sha256':'2fbf8043f162ede60fb6ff2c59315d3a7a50ae109e44edd6b381015652784909',
 'request_sha256':'158f4fc228292b3dc6e812c742403a9194f981689eee2236dbd79d0ea375f7cc',
 'response_sha256':'94a6705e88dc9d246752e91b996d7554a8bac87aac0df5ce0cdcde440fcd02c1',
 'validator_relative':'continuation_013/runtime/validate_continuation.py',
 'validator_sha256':'e1d2e0e8cb36ed636bd62d85ff47e4296ac798405786aee4a68d8b6d633de5f1',
 'core_original_relative':'.runtime/c013_m79_verifier_export_prepare/lossless_export_core.py',
 'core_sha256':'c31159b9dbb319d10f6acf20f8d48d75f869fb6b81e91bc9056c498a9f6b8377',
 'run_mapping':mapping,'explicit_private_run_files':private,'memory_mapping':memmap,'request_mapping':reqmap,
 'manifests':[{'path':'CHECKSUMS.sha256','base_relative_to_run':'','rows':78,'writer':'seal_review_packet.py','exclusions':['CHECKSUMS.sha256','log.md']},
 {'path':'helper/CHECKSUMS.sha256','base_relative_to_run':'helper','rows':17,'writer':'actual helper session CommandExecution record','exclusions':['CHECKSUMS.sha256']}],
 'code_pairs':[
 ['check_graph_mechanisms.py','computations/check_graph_mechanisms.py'],
 ['check_graph_mechanisms_v1.py','computations/check_graph_mechanisms_v1.py'],
 ['check_paraboloid_integrals.py','computations/check_paraboloid_integrals.py'],
 ['graph_helper/check_polynomial.py','helper/check_polynomial.py'],
 ['support/check_exact_algebra.py','helper/check_exact_algebra.py'],
 ['root_seal_check/capture_check.py','computations/capture_check.py']],
 'author_binding_relative':'continuation_013/graph_trace/EXPORT_BINDING.json',
 'scope':'Mechanical lossless preparation only. All complete mathematical acceptance belongs to root.'}
with (H/'export_spec.json').open('xb') as f:f.write(encoded(cfg))
print(json.dumps({'run_whole_files':len(mapping),'run_private_files':len(private),'request_files':len(reqmap),'memory_files':len(memmap),'final_spec_sha256':digest((H/'export_spec.json').read_bytes())},indent=2))
