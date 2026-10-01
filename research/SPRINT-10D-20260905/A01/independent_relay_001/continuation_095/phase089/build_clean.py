from pathlib import Path
import subprocess,sys,json,datetime,hashlib,shutil,re,os
O=Path(__file__).resolve().parent
if os.name=='nt' and not str(O).startswith(chr(92)*2+'?'+chr(92)):O=Path(chr(92)*2+'?'+chr(92)+str(O))
source=O/'manuscript';dest=O/'build003'
dest.mkdir(exist_ok=False)
logs=O/'build_records';logs.mkdir(exist_ok=True)
tex=sys.argv[1] if len(sys.argv)>1 else 'pdflatex'
utc=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
runid=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'_clean'
source_hashes={}
for p in sorted(source.rglob('*.tex')):
 rel=p.relative_to(source);q=dest/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(p.read_bytes());source_hashes[rel.as_posix()]=hashlib.sha256(p.read_bytes()).hexdigest()
version=subprocess.run([tex,'--version'],capture_output=True)
(logs/(runid+'_version.txt')).write_bytes(version.stdout+version.stderr)
records=[];previous=None;stable=False
for n in range(1,6):
 command=[tex,'-interaction=nonstopmode','-halt-on-error','main.tex'];start=utc();p=subprocess.run(command,cwd=dest,capture_output=True);end=utc()
 (logs/(runid+'_pass'+str(n)+'.stdout.txt')).write_bytes(p.stdout)
 (logs/(runid+'_pass'+str(n)+'.stderr.txt')).write_bytes(p.stderr)
 log=(dest/'main.log').read_text(encoding='utf-8',errors='replace') if (dest/'main.log').exists() else ''
 (logs/(runid+'_pass'+str(n)+'.log')).write_text(log,encoding='utf-8')
 refs={name:hashlib.sha256((dest/name).read_bytes()).hexdigest() for name in ['main.aux','main.toc','main.out'] if (dest/name).exists()}
 unstable=bool(re.search(r'Label\(s\) may have changed|Rerun to get|undefined references|Citation.*undefined',log))
 records.append({'pass':n,'start_utc':start,'end_utc':end,'command':command,'exit_code':p.returncode,'reference_hashes':refs,'rerun_or_undefined_warning':unstable})
 if p.returncode:break
 if n>=2 and refs==previous and not unstable:stable=True;break
 previous=refs
pdf=dest/'main.pdf'
result={'run_id':runid,'clean_build':True,'version_exit_code':version.returncode,'source_hashes':source_hashes,'source_unchanged_during_build':all(hashlib.sha256((source/p).read_bytes()).hexdigest()==h for p,h in source_hashes.items()),'passes':records,'references_stable':stable,'successful':stable and all(r['exit_code']==0 for r in records),'pdf_exists':pdf.exists(),'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest() if pdf.exists() else None,'warnings':[x for x in log.splitlines() if re.search(r'Warning|Overfull|Underfull|undefined',x)]}
(logs/(runid+'_receipt.json')).write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
if result['successful']:
 for name in ['main.pdf','main.aux','main.toc','main.out','main.log']:
  if (dest/name).exists():shutil.copyfile(dest/name,source/name)
print(json.dumps(result,indent=2))
if not result['successful']:raise SystemExit(1)
