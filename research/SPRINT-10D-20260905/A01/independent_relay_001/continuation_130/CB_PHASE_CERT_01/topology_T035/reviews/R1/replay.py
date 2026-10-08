from pathlib import Path
import hashlib, json, shutil, subprocess, sys
from datetime import datetime, timezone
R=Path(__file__).resolve().parent
P=R.parents[1]/'review_packet002'
def stamp(): return datetime.now(timezone.utc).isoformat()
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
binding=json.loads((P/'FROZEN_BINDING.json').read_text())
assert sha(P/'FROZEN_BINDING.json')=='ff1e627b0bffc2373875b7d44247460207560fe418774d2c28cfe4a211ad4321'
checks=[]
for f in binding['files']:
 p=P/f['path']; h=sha(p)
 assert p.stat().st_size==f['bytes'] and h==f['sha256'],f
 checks.append(dict(f,verified=True))
source=json.loads((P/'SOURCE_BINDING.json').read_text())
for f in source:
 p=P/f['packet']
 assert p.stat().st_size==f['bytes'] and sha(p)==f['sha256'],f
(R/'BINDING_CHECK.json').write_text(json.dumps({'time':stamp(),'frozen_sha256':sha(P/'FROZEN_BINDING.json'),'files':checks,'source_entries_checked':len(source),'source_originals_read':False},indent=2))
assert not (R/'replay_corpus').exists()
shutil.copytree(P/'corpus',R/'replay_corpus')
commands=[]
for name,rel in [('angular','authors/A/angular_certificate.py'),('extension','authors/A/angular_extension_12_17.py'),('integration','scripts/integrate_certificate_002.py')]:
 cmd=[sys.executable,str(R/'replay_corpus'/rel)]
 rec={'command':cmd,'cwd':str(R),'start':stamp(),'stdout':name+'.stdout.txt','stderr':name+'.stderr.txt'}
 print('START '+name,flush=True)
 with (R/rec['stdout']).open('w',encoding='utf-8') as out,(R/rec['stderr']).open('w',encoding='utf-8') as err:
  ret=subprocess.run(cmd,cwd=R,stdout=out,stderr=err)
 rec.update(returncode=ret.returncode,end=stamp());commands.append(rec)
 (R/'COMMANDS_AND_RETURNS.json').write_text(json.dumps(commands,indent=2))
 print('END '+name+' '+str(ret.returncode),flush=True)
 assert ret.returncode==0
matches=[]
for rel in [f'authors/A/MODE_{n:02d}.json' for n in range(18)]+[f'lead/certificate002/RADIAL_MODE_{n:02d}.json' for n in range(18)]:
 a=P/'corpus'/rel;b=R/'replay_corpus'/rel
 matches.append({'path':rel,'byte_identical':sha(a)==sha(b),'frozen_sha256':sha(a),'replay_sha256':sha(b)})
 assert sha(a)==sha(b),rel
a=json.loads((P/'corpus/lead/certificate002/RESULT.json').read_text());b=json.loads((R/'replay_corpus/lead/certificate002/RESULT.json').read_text())
for k in ['start_utc','end_utc']: a.pop(k);b.pop(k)
assert a==b
(R/'REPLAY_COMPARISON.json').write_text(json.dumps({'time':stamp(),'all_mode_files':matches,'result_all_non_time_fields_equal':True,'Theta_decimal':b['Theta_decimal'],'K4_decimal':b['K4_decimal']},indent=2))
print(json.dumps({'all_mode_files_identical':True,'result_non_time_fields_equal':True,'Theta':b['Theta_decimal'],'K4':b['K4_decimal']}),flush=True)
