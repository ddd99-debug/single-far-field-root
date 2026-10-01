from pathlib import Path
import subprocess, sys, json, datetime, hashlib, re
root = Path(__file__).resolve().parent
src = root / 'manuscript'
logs = root / 'build_records'
logs.mkdir(exist_ok=True)
tex = sys.argv[1] if len(sys.argv)>1 else 'pdflatex'
utc = lambda: datetime.datetime.now(datetime.timezone.utc).isoformat()
runid = datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
version = subprocess.run([tex,'--version'],capture_output=True)
(logs/(runid+'_version.txt')).write_bytes(version.stdout+version.stderr)
source_hashes={str(p.relative_to(src)).replace('\\','/'):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(src.rglob('*.tex'))}
records=[]
for i in [1,2]:
    command=[tex,'-interaction=nonstopmode','-halt-on-error','main.tex']
    start=utc()
    p=subprocess.run(command,cwd=src,capture_output=True)
    end=utc()
    (logs/(runid+'_pass'+str(i)+'.stdout.txt')).write_bytes(p.stdout)
    (logs/(runid+'_pass'+str(i)+'.stderr.txt')).write_bytes(p.stderr)
    if (src/'main.log').exists():
        (logs/(runid+'_pass'+str(i)+'.log')).write_bytes((src/'main.log').read_bytes())
    records.append({'pass':i,'start_utc':start,'end_utc':end,'command':command,'exit_code':p.returncode})
    if p.returncode: break
pdf=src/'main.pdf'
log=(src/'main.log').read_text(encoding='utf-8',errors='replace') if (src/'main.log').exists() else ''
source_unchanged=all(hashlib.sha256((src/p).read_bytes()).hexdigest()==h for p,h in source_hashes.items())
result={'source_hashes':source_hashes,'source_unchanged_during_build':source_unchanged,'version_exit_code':version.returncode,'run_id':runid,'passes':records,'successful':len(records)==2 and all(x['exit_code']==0 for x in records),'pdf_exists':pdf.exists(),'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest() if pdf.exists() else None,'warnings':[x for x in log.splitlines() if re.search(r'Warning|Overfull|Underfull|undefined',x)]}
(logs/(runid+'_receipt.json')).write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
if not result['successful']:sys.exit(1)
