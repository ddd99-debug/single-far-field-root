from pathlib import Path
import json,importlib.util,sys,math,hashlib,os
VERSION=Path(__file__).resolve().parents[1]
RUN=Path(os.environ.get('GOAL20_RUN_DIR',str(VERSION/'run1')))
PATHS=json.loads(Path(os.environ.get('GOAL20_INPUT_PATHS',str(VERSION/'restored/paths.json'))).read_text())
# Every imported old input is locked before use. No old solver main is called.
for entry in json.loads((VERSION/'INPUT_FILES.json').read_text()):
 p=Path(PATHS[entry['root']])/entry['path']
 if hashlib.sha256(p.read_bytes()).hexdigest()!=entry['sha256']:
  raise RuntimeError('Frozen input hash mismatch: '+str(p))
D=Path(PATHS['r6']); O=Path(PATHS['r7']); V=Path(PATHS['r8']); R=D/'dependencies/WEB-B01-R026'; B0=R/'v018_goal20_flux_bordered_step'
def load(name,p):
 s=importlib.util.spec_from_file_location(name,p); m=importlib.util.module_from_spec(s);sys.modules[name]=m;s.loader.exec_module(m);return m
ar=load('r09arith',B0/'inputs/interval_helpers_original.py')
w=load('r09weight',R/'v017_goal20_paired_complex_correction/weighted_trace.py')
cv=load('r09conv',V/'code/exact_cheb_convolution_original.py')
I,C,S=ar.I,ar.C,ar.SCALE
iv=lambda x:I(int(x['lo_integer']),int(x['hi_integer']),raw=True)
ub=lambda x:I(x).upper()
cm=lambda x:ub(x.r.ab()+x.i.ab())
def setup(H):w.setup(ar,H);cv.install_weighted(w);return w.P,w.CP
co=json.loads((B0/'inputs/auxiliary_constants_certificate_original.json').read_text())['constants']
a,b,q,alpha,beta=[iv(co[x]) for x in ('a','b','q','alpha','beta')]
can=json.loads((B0/'inputs/candidate_M256_original.json').read_text());u=I(can['unknowns'][64]);uc=I('1.545345');v=I('.1');c=C(u,v)
z=C(I(can['unknowns'][65])/I('1e17'),I(can['unknowns'][66])/I('1e17'))
def read_cp(d):return w.CP(w.P(list(map(int,d['r']['a'])),int(d['r']['e'])),w.P(list(map(int,d['i']['a'])),int(d['i']['e'])))
def cp_dump(x):return {'r':{'a':list(map(str,x.r.a)),'e':str(x.r.e)},'i':{'a':list(map(str,x.i.a)),'e':str(x.i.e)}}
def cscale(p,x):return w.CP(p.r.scale(x.r)-p.i.scale(x.i),p.r.scale(x.i)+p.i.scale(x.r))
def cprod(p,x):return w.CP(p.r*x.r-p.i*x.i,p.r*x.i+p.i*x.r)
def fhash(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
