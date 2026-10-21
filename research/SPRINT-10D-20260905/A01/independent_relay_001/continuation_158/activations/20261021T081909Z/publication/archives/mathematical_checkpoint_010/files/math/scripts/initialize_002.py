"""C158 input binding, isolated exact checks, and rational closed-cell ledger."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json,shutil,runpy
from datetime import datetime,timezone
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]))
OUT=ROOT/'results/c158'
REF=ROOT/'data/c158.refs'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(name,obj):
    p=OUT/name;p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists():raise RuntimeError('append-only output exists: '+str(p))
    p.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
def main():
    manifest=json.loads((REF/'task/SOURCE_BINDINGS.json').read_text(encoding='utf-8-sig'))
    records=next(v for v in manifest.values() if isinstance(v,list) and v and isinstance(v[0],dict) and 'restore_path' in v[0])
    bound=[]
    for r in records:
        p=REF/'dependencies'/r['restore_path']
        b=p.read_bytes(); h=hashlib.sha256(b).hexdigest()
        assert h==r['sha256'] and len(b)==r['bytes'],str(p)
        bound.append(dict(path=p.relative_to(ROOT).as_posix(),sha256=h,bytes=len(b)))
    task=[]
    for p in sorted((REF/'task').rglob('*')):
        if p.is_file():task.append(dict(path=p.relative_to(ROOT).as_posix(),sha256=sha(p),bytes=p.stat().st_size))
    a=REF/'dependencies/C157/fetched/math/PROOF.md'
    b=REF/'dependencies/C157/fetched/coordinator/review_packet_001/SUBMITTED_PROOF.md'
    assert b.read_bytes().startswith(a.read_bytes())
    write('INPUT_BINDINGS_001.json',dict(at=datetime.now(timezone.utc).isoformat(),bindings=bound,task=task,
          submitted_c157_author_prefix_exact=True,scope='Raw-byte identity only; mathematical reading recorded separately'))
    for name in ['check_c158_reduction.py','check_c158_transfer.py']:
        dst=OUT/'checks_001'/name;dst.parent.mkdir(exist_ok=True)
        if dst.exists():raise RuntimeError('existing check copy')
        shutil.copyfile(REF/'task/coordinator_audits'/name,dst)
        runpy.run_path(str(dst),run_name='__main__')
    rhos=sorted(set([F(i,600) for i in range(450,501)]+[F(1881,2500),F(19,25),F(77,100)]))
    ks=[F(i,4) for i in range(58,81)]
    leaves=[];counts={};areas={}
    for i,(a,b) in enumerate(zip(rhos,rhos[1:])):
        for j,(c,d) in enumerate(zip(ks,ks[1:])):
            energy=F(157,50)**2/(1-a)**2+6-F(99,125)*d*d
            tag='UNCOVERED';cert=None;margin=None
            if b<=F(1881,2500):tag='C155_RATIO';cert='C155 accepted Claim 2 plus strict rho_new>1881/2500'
            elif energy>=0:tag='C155_ENERGY';cert='C155 collision energy inequality';margin=str(energy)
            elif a>=F(19,25) and b<=F(77,100) and c>=16 and d<=F(65,4):
                tag='C157_ORIGINAL_BOX';cert='C157 accepted original closed box';margin='701/1000'
            leaves.append(dict(id=f'r{i:03d}k{j:03d}',rho=[str(a),str(b)],k=[str(c),str(d)],
                endpoints='closed',kappa=[str(a*c),str(b*d)],responsibility=tag,
                evidence=cert,margin=margin,source_family=None,observation=None,
                author_new_certificate=False))
            counts[tag]=counts.get(tag,0)+1;areas[tag]=areas.get(tag,F(0))+(b-a)*(d-c)
    assert sum(areas.values())==F(11,24)
    ledger=dict(schema='c158-closed-rational-cover-v1',activation='C158_20261021T081909Z',
       target='Original K, every 0<rho<1, 0<k<=20, six coordinate axes, coefficient-one incidence, complete complex far fields',
       rectangle=dict(rho=['3/4','5/6'],k=['29/2','20']),
       rhos=list(map(str,rhos)),ks=list(map(str,ks)),counts=counts,
       areas={k:str(v) for k,v in areas.items()},leaves=leaves,
       all_new_claims_independently_accepted=False,
       first_open_arrow='Every uncovered leaf -> actual continuous H1 source-family certificate and strict physical nonzero observation')
    write('COVERAGE_LEDGER_001.json',ledger)
    write('COVERAGE_LEDGER.json',ledger)
    print(json.dumps(dict(bindings=len(bound),task_files=len(task),counts=counts,areas=ledger['areas'])))
if __name__=='__main__':main()

