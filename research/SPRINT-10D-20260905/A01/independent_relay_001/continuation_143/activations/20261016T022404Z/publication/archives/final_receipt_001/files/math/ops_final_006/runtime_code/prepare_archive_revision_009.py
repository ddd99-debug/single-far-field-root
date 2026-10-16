from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,ast
A=Path(__file__).resolve().parents[1];P=A/'publication';M=A/'native/generation/results/c143'
p=P/'archive_nonmodel_004.py';b=p.read_bytes()
assert hashlib.sha256(b).hexdigest()=='c49dbe80c78349990e0ae325770c2bdd15db81cb4170a60f1fce4dd5f9ad0f75'
s=b.decode('utf8')
needle="    exact_public={\n"
extra="""      'ARCHIVER_IDENTITY_007.json',
      'computation/EXACT_IDENTITY_CHECK.json',
      'computation/LATER_GLANCING_028_EXACT_V2.json',
      'computation/LATER_GLANCING_028_EXECUTION_ERROR_001.txt',
      'logs/DOWNLOAD_REFUSAL_001.json',
      'logs/SIX_HOUR_SAVE_FAILURE_001.json',
"""
assert s.count(needle)==1;s=s.replace(needle,needle+extra)
s=s.replace("add('archiver/archive_nonmodel_004.py',Path(__file__))","add('archiver/archive_nonmodel_005.py',Path(__file__))")
ast.parse(s);new=P/'archive_nonmodel_005.py';assert not new.exists();new.write_text(s,encoding='utf8')
record={'at':datetime.now(timezone.utc).isoformat(),'new_helper':'archive_nonmodel_005.py','sha256':hashlib.sha256(new.read_bytes()).hexdigest(),'previous_helper_sha256':hashlib.sha256(b).hexdigest(),'purpose':'explicitly include six inspected safe artifact records, including exact identity outputs and exact saved refusals/failures; no transcript export','source_files_read_completely':True,'protected_exclusions_unchanged':True,'permission_or_shared_configuration_changed':False,'model_calls':0,'remote_mutations':0}
(M/'ARCHIVER_EXPORT_BINDING_008.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf8')
print(json.dumps(record))

