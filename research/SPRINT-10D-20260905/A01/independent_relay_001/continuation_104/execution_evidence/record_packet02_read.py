"""Pin the root's actual full reading, including the recovered truncated paragraph.

Bookkeeping only: root is an author; no mathematical or service verdict is inferred.
"""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1]
G=Path(json.loads((A/'BOUNDARY.json').read_bytes())['native_workspace'])
P=G/'results/c018_topology/T009/submission02'
names=['STATEMENT.md','PROOF.md','DEPENDENCY_SCOPE.md','OLD_SECTION_APPLICATION.md',
       'VERSION_SCOPE.md','BINDING.json']
parts=[(P/name).read_text(encoding='utf-8').rstrip() for name in
       ('PROOF.md','DEPENDENCY_SCOPE.md','OLD_SECTION_APPLICATION.md')]
service=(P/'SERVICE_PROOF.md').read_text(encoding='utf-8')
assert service.rstrip()=='\n\n\n---\n\n'.join(parts), 'Read each unmatched supplement before asserting complete reading.'
names.append('SERVICE_PROOF.md')
rows=[{'path':'submission02/'+name,'bytes':len((P/name).read_bytes()),
       'sha256':hashlib.sha256((P/name).read_bytes()).hexdigest()} for name in names]
target=A/'runtime/ROOT_PACKET02_READ_001.json';assert not target.exists()
target.write_text(json.dumps({'schema':'c104-root-packet02-read-v1',
 'observed_utc':datetime.now(timezone.utc).isoformat(),
 'actual_tools':['aa13d2','2fd913','6b0c26','9fc864'],
 'truncated_display_recovered':'Submission02 uniform H2 paragraph reread completely in 6b0c26; unchanged complete section5 also read in packet01 91b260.',
 'service_proof_exact_normalized_text_composition_checked':True,
 'root_is_independent_reviewer':False,'root_contributed_mathematics':True,
 'mathematical_acceptance':'NOT_INFERRED','files':rows,
 'new_model_service_or_Git_requests':0},indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'packet_files_read_and_pinned':len(rows),'service_composition_equal':True,'mathematical_verdict':None}))
