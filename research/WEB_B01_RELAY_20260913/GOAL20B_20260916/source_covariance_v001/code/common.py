"""GOAL20B round07 exact-input loader. No old research main is executed."""
from pathlib import Path
from fractions import Fraction as F
import sys, hashlib, json, importlib.util, math
sys.set_int_max_str_digits(0)
VERSION='source_covariance_v001'
CID='WEB-B01-GOAL20B-20260916'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def rat(o):return F(int(o['numerator']),int(o['denominator']))
def load(web, base):
    web=Path(web).resolve();paths={};hs={}
    for r in json.loads((Path(base)/'INPUT_FILES.json').read_text())['files']:
        p=web/r['web_relative_path']
        if not p.is_file() or p.stat().st_size!=r['bytes'] or sha(p)!=r['sha256']:
            raise ValueError('missing/changed input '+r['web_relative_path'])
        paths[r['alias']]=p;hs[r['web_relative_path']]=r['sha256']
    def imp(n,p):
        s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);sys.modules[n]=m;s.loader.exec_module(m);return m
    helper=imp('b1_scalar_only',paths['helper']);dy=imp('b6_dyadic_only',paths['dyadic'])
    dat={k:json.loads(paths[k].read_text()) for k in ['b2','b4','b5','finite']}
    if dat['b2']['source_intervals']!=dat['b5']['source_intervals'] or dat['b4']['source_intervals']!=dat['b5']['source_intervals']:
        raise ValueError('physical source identity')
    for a,n in [('X','schur_X.txt'),('xf','schur_xf.txt')]:
        if hs[next(r['web_relative_path'] for r in json.loads((Path(base)/'INPUT_FILES.json').read_text())['files'] if r['alias']==a)]!=dat['finite']['input_sha256'][n]:raise ValueError('finite trial binding '+a)
    for name in ['schur_X.txt','schur_inverse.txt','schur_Y.txt']:
        if dat['finite']['input_sha256'][name] not in dat['b2']['input_sha256'].values():raise ValueError('continuous row/trial binding '+name)
    if sha(paths['source192']) not in dat['b5']['input_sha256'].values():raise ValueError('old192 binding')
    if sha(paths['b4']) not in dat['b5']['input_sha256'].values():raise ValueError('previous result binding')
    return paths,hs,helper,dy,dat

def complex_file(p):
    t=Path(p).read_text().split();m,n=map(int,t[:2]);a=[F(x) for x in t[2:]]
    if len(a)!=m*n*2:raise ValueError('complex coefficient shape')
    return [[(a[2*(i*n+j)],a[2*(i*n+j)+1]) for j in range(n)] for i in range(m)]

def outdir(p):
    p=Path(p).resolve()
    if p.exists() and any(p.iterdir()):raise ValueError('output directory not empty')
    p.mkdir(parents=True,exist_ok=True);return p

def f2r(dy,o):
    if 'binary_scale' in o:return dy.from_record(o)
    if 'lower' in o:return dy.R(rat(o['lower']),rat(o['upper']))
    return dy.R(rat(o))
