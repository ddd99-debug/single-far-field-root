from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1];P=A/'publication'
old=P/'archive_nonmodel_001.py';new=P/'archive_nonmodel_002.py'
raw=old.read_bytes();s=raw.decode('utf8').replace('\r\n','\n')
needle="    exact_public={\n"
assert s.count(needle)==1
s=s.replace(needle,needle+"      'MEMORY_TOOL_RECEIPT_001.json',\n      'SEARCH_TOOL_RECEIPT_001.json',\n",1)
s=s.replace("add('archiver/archive_nonmodel_005.py',Path(__file__))","add('archiver/archive_nonmodel_002.py',Path(__file__))")
needle="    # Full Goal objectives are never exported. Only selected metadata and hashes.\n"
extra="""    for name in ('BOOTSTRAP_FAILURES.json','resource_stop_relay_001.py','prepare_archive_revision_002.py'):
        p=RUN/'runtime'/name
        if p.exists():add('runtime_code/'+name,p)
    for folder in ('resource_stop_relay','deadline_archive'):
        for name in ('READY.json','CLOSED.json','TRIGGERED.json','FAILURE.json'):
            p=RUN/'runtime'/folder/name
            if p.exists():add('nonmodel_stop/'+folder+'/'+name,p)
"""
assert s.count(needle)==1;s=s.replace(needle,extra+needle,1)
assert not new.exists();new.write_text(s,encoding='utf8',newline='\n')
v={'at':datetime.now(timezone.utc).isoformat(),'activation':'C144_20261016T111533Z','old_script':old.name,'old_sha256':hashlib.sha256(raw).hexdigest(),'new_script':new.name,'new_sha256':hashlib.sha256(new.read_bytes()).hexdigest(),'changes':['narrow allowlist for two inspected public tool-refusal receipts','exact current script logical identity','public resource-relay/deadline startup and stop metadata'],'old_frozen_bytes_unchanged':old.read_bytes()==raw,'remote_mutation_performed':False,'no_credentials_or_private_transcripts_added':True}
(P/'ARCHIVER_IDENTITY_002.json').write_text(json.dumps(v,indent=2)+'\n',encoding='utf8')
print(json.dumps(v))

