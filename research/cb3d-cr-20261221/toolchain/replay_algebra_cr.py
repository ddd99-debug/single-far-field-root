from collect_cr_20261221 import *
sys.path.append("C:/Users/dell/src/Rethlas/agents/verification/.venv-win/Lib/site-packages")
import sympy,mpmath
out=P/'replay'
out.mkdir(exist_ok=True)
print(sys.version,sympy.__version__,mpmath.__version__,flush=True)
rows=[]
for f in sorted((P/'author').rglob('*.py')):
 if any(x in f.name for x in ['review','transport','response','recover','before']):continue
 res=subprocess.run([sys.executable,"-B","-X","utf8","-c", "import sys,runpy;sys.path.append("+repr(sys.path[-1])+");runpy.run_path("+repr(str(f))+",run_name='__main__')"],cwd=f.parent,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=290)
 data=res.stdout.replace(b'\r\n',b'\n')
 p=out/(f.stem+'.txt')
 p.write_bytes(data)
 rows.append([f.relative_to(P).as_posix(),sha(f.read_bytes()),res.returncode,p.relative_to(P).as_posix(),sha(data)])
 print(f.name,res.returncode,len(data),data[-125:].decode("utf8",errors="replace"),flush=True)
tab(out/'records.tsv', ('script','source_sha256','exit','output','output_sha256'),rows)
