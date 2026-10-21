"""Read-only diagnostic of an explicitly unvalidated C003 seed, not a certificate."""
from pathlib import Path
from decimal import Decimal as D,localcontext
import subprocess,json,hashlib,datetime
R=Path(__file__).resolve().parents[1];lib=R/'native/C/results/cb2d/CB2D-R001-20261016/dd_source_003.js'
raw=lib.read_bytes();snapshot=R/'runtime/external_local/dd_source_003_observed_011.js';assert not snapshot.exists();snapshot.write_bytes(raw)
code="const m=require(process.argv[1]);const rows=[1,8,16,17].map(x=>({x,...m.JYS(x)}));process.stdout.write(JSON.stringify(rows));"
p=subprocess.run([r'C:\Program Files\nodejs\node.exe','-e',code,str(snapshot)],capture_output=True,check=True)
rows=json.loads(p.stdout);out=[]
with localcontext() as ctx:
 ctx.prec=75
 pi=D('3.141592653589793238462643383279502884197169399375105820974944592307816406286')
 gam=D('0.577215664901532860606512090082402431042159335939923598805767234884867726777')
 for row in rows:
  x=D(row['x']);z=x*x/4;t0=D(1);t1=x/2;j0=t0;j1=t1;h=D(0);h1=D(1);S=D(0);S1=(1-2*gam)*t1
  for j in range(1,180):
   t0=-t0*z/(j*j);t1=-t1*z/(j*(j+1));h+=D(1)/j;h1+=D(1)/(j+1)
   j0+=t0;j1+=t1;S+=h*t0;S1+=(h+h1-2*gam)*t1
  lg=(x/2).ln();ys={'J0':j0,'J1':j1,'Y0':2/pi*((lg+gam)*j0-S),'Y1':(2*lg*j1-2/x-S1)/pi}
  out.append({'x':str(x),'seed_minus_high_precision_diagnostic':{key:str(D.from_float(row[key][0])+D.from_float(row[key][1])-value) for key,value in ys.items()}})
report={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source':'Current unfinished C003 seed only; no C003 certificate or conclusion audited','source_sha256':hashlib.sha256(raw).hexdigest(),'status':'NUMERICAL_DIAGNOSTIC_NOT_INTERVAL_VALIDATION','read_only_snapshot_local':str(snapshot),'rows':out,'rounding_warning':'Decimal reference is high precision but not an interval certificate; fixed decimal constants and all truncation errors would need bounds for certification.'}
dest=R/'results/COORDINATOR_DD_SEED_PROBE_011.json';assert not dest.exists();dest.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8');print(json.dumps(report))
