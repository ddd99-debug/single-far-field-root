"""Read-only byte guards for frozen prior C122 inputs; no semantic-read claim."""

from pathlib import Path

from datetime import datetime,timezone

import hashlib,json,subprocess,sys

A=Path(__file__).resolve().parents[1]; E=A/'runtime'

G=Path(json.loads((A/'BOUNDARY.json').read_bytes())['native_workspace'])

REPO=A.parents[5]

sha=lambda b:hashlib.sha256(b).hexdigest()

arg=sys.argv[1]; out=E/('PRESERVATION_'+arg+'.json')

assert arg in ('INTERIM001','FINAL002') and not out.exists()

old=json.loads((E/'OLD_NATIVE_BOUNDARY_HASHES.json').read_bytes())['files']

fail=[]

for row in old:

 f=G/row['path']

 assert f.resolve().is_relative_to(G.resolve())

 if not f.is_file():fail.append({'path':row['path'],'status':'MISSING'});continue

 b=f.read_bytes()

 if len(b)!=row['bytes'] or sha(b)!=row['sha256']:fail.append({'path':row['path'],'status':'BYTE_CHANGED'})

configs=json.loads((E/'UNCHANGED_NATIVE_CONFIG_SOURCES.json').read_bytes())

cf=[]

for row in configs:

 b=Path(row['path']).read_bytes()

 if len(b)!=row['bytes'] or sha(b)!=row['sha256']:cf.append({'path':row['path'],'status':'BYTE_CHANGED'})

snap=json.loads((E/'publication/SNAPSHOT.json').read_bytes())

def git(*args):

 r=subprocess.run(['git','-c','core.fsmonitor=false',*args],cwd=REPO,capture_output=True)

 assert r.returncode==0,r.stderr.decode(errors='replace')

 return r.stdout

head=git('rev-parse','HEAD').decode().strip()

branch=git('branch','--show-current').decode().strip()

indexhash=sha(Path(snap['index_path']).read_bytes())

rec={'schema':'c122-prior-byte-preservation-v1','observed_utc':datetime.now(timezone.utc).isoformat(),

 'prior_native_file_count':len(old),'prior_native_mismatches':fail,'configuration_source_count':len(configs),'configuration_mismatches':cf,

 'local_head':head,'local_branch':branch,'local_index_sha256':indexhash,

 'HEAD_preserved':head==snap['local_head'],'branch_preserved':branch=='author/sprint10d-a01-independent-control',

 'index_preserved':indexhash==snap['local_index_sha256'],'old_sources_changed':bool(fail or cf),

 'scope':'Read-only content-byte guards, not a mathematical read or backend-model proof. No private configuration contents exported.'}

out.write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')

assert not fail and not cf and rec['HEAD_preserved'] and rec['branch_preserved'] and rec['index_preserved']

print(json.dumps(rec,ensure_ascii=False))

