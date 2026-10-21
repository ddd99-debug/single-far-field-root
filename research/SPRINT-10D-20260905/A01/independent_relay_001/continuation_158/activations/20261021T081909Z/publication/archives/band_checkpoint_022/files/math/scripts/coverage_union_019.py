"""Exact closed-leaf band unions. Incomplete products remain explicitly unpaid."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib,sys,collections
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]))
O=ROOT/'results/c158';C=O/'certificate_013'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rat(v):return [v.numerator,v.denominator]
def load(p):return json.loads(p.read_text())

def main(revision):
    assert revision.isdigit()
    out=O/f'COVERAGE_LEDGER_{revision}.json';assert not out.exists()
    ledger=load(O/'COVERAGE_LEDGER_001.json');certs=[]
    for k in range(11,17):
        path=C/f'PHYSICAL_CERTIFICATE_018_{k}.json'
        if not path.exists():continue
        d=load(path)
        assert d['status']=='AUTHOR_NUMERIC_CERTIFICATE_PENDING_INDEPENDENT_REVIEW'
        assert F(*d['strict_margin'])>0 and not d['independently_accepted']
        assert [F(*v) for v in d['physical_use_kappa_interval']]==[F(2*k-1,2),F(2*k+1,2)]
        assert d['rho']==[[3,4],[5,6]]
        assert d['input_sha256']==sha(C/f'INPUT_{k}.json')
        for name,expected in d['binding'].items():assert sha(ROOT/name)==expected,(name,expected)
        certs.append(dict(id=f'C158_BAND_{k}',path=path.relative_to(O).as_posix(),sha256=sha(path),
            interval=d['physical_use_kappa_interval'],rho=d['rho'],margin=d['strict_margin'],input_sha256=d['input_sha256'],
            observation=d['observation'],independently_accepted=False))
    # This earlier complete physical certificate is recorded as useful partial
    # coverage only while the six-band family production is incomplete.
    if len(certs)<6:
        path=O/'certificate_006/PHYSICAL_CERTIFICATE_008.json';d=load(path)
        assert d['status']=='AUTHOR_NUMERIC_CERTIFICATE_PENDING_INDEPENDENT_REVIEW' and F(*d['strict_margin'])>0
        for name,expected in d['binding'].items():assert sha(path.parent/name)==expected
        certs.append(dict(id='C158_PARTIAL_006',path=path.relative_to(O).as_posix(),sha256=sha(path),
            interval=d['physical_use_kappa_interval'],rho=d['rho'],margin=d['strict_margin'],input_sha256=d['input_sha256'],
            observation=d['observation'],independently_accepted=False))
    certs.sort(key=lambda c:(F(*c['interval'][0]),F(*c['interval'][1])))
    rho=sorted(set([F(i,600) for i in range(450,501)]+[F(1881,2500),F(19,25),F(77,100)]))
    kvals=[F(j,4) for j in range(58,81)]
    expected={(a,b,c,d) for a,b in zip(rho,rho[1:]) for c,d in zip(kvals,kvals[1:])}
    seen=set();oldcounts=collections.Counter();newcount=0
    for leaf in ledger['leaves']:
        a,b=map(F,leaf['rho']);c,d=map(F,leaf['k']);tup=(a,b,c,d)
        assert tup in expected and tup not in seen;seen.add(tup)
        assert [F(v) for v in leaf['kappa']]==[a*c,b*d]
        role=leaf['responsibility'];oldcounts[role]+=1
        if role=='C155_RATIO':assert b<=F(1881,2500)
        elif role=='C155_ENERGY':assert F(157,50)**2/(1-a)**2+6-F(99,125)*d*d>=0
        elif role=='C157_ORIGINAL_BOX':assert F(19,25)<=a<=b<=F(77,100) and 16<=c<=d<=F(65,4)
        else:
            assert role=='UNCOVERED';L=a*c;H=b*d;pieces=[]
            for cert in certs:
                rlo,rhi=[F(*v) for v in cert['rho']]
                if not(rlo<=a and b<=rhi):continue
                x=max(L,F(*cert['interval'][0]));y=min(H,F(*cert['interval'][1]))
                if x<=y:pieces.append(dict(certificate=cert['id'],certificate_path=cert['path'],certificate_sha256=cert['sha256'],
                    intersection=[str(x),str(y)],endpoints='closed',rho_covered=[str(a),str(b)],input_sha256=cert['input_sha256']))
            pieces.sort(key=lambda p:(F(p['intersection'][0]),F(p['intersection'][1])))
            edge=L;gaps=[];used=[]
            for piece in pieces:
                x,y=map(F,piece['intersection'])
                if x>edge:gaps.append([str(edge),str(x)])
                edge=max(edge,y);used.append(piece)
            if edge<H:gaps.append([str(edge),str(H)])
            covered=bool(pieces) and not gaps and edge>=H
            leaf['original_responsibility']='UNCOVERED'
            leaf['certificate_intersections']=used
            leaf['coverage_status']='AUTHOR_CERTIFIED_WHOLE_LEAF' if covered else ('PARTIAL_ONLY' if pieces else 'UNPAID')
            leaf['uncovered_positive_length_intervals']=gaps if pieces else [[str(L),str(H)]]
            leaf['independently_accepted']=False
            if covered:
                newcount+=1;leaf['responsibility']='C158_AUTHOR_CERTIFICATE_UNION'
                margins=[F(*next(q for q in certs if q['id']==p['certificate'])['margin']) for p in used]
                leaf['physical_margin_lower']=rat(min(margins));leaf['observation']='r_star e2'
                leaf['union_proof']='sorted closed intersections cover the entire exact product interval; every certificate covers all leaf rho values'
    assert seen==expected and len(seen)==1122
    assert dict(oldcounts)==dict(C155_RATIO=44,C155_ENERGY=531,C157_ORIGINAL_BOX=6,UNCOVERED=541)
    unpaid_original=[p for p in ledger['leaves'] if p.get('original_responsibility')=='UNCOVERED']
    assert min(F(p['kappa'][0]) for p in unpaid_original)==F(54549,5000)
    assert max(F(p['kappa'][1]) for p in unpaid_original)==F(247,15)
    ledger['revision']=revision;ledger['certificates']=certs
    ledger['counts']=dict(collections.Counter(p['responsibility'] for p in ledger['leaves']))
    ledger['coverage_status_counts']=dict(collections.Counter(p.get('coverage_status','CARRIED') for p in ledger['leaves']))
    areas=collections.defaultdict(F)
    for p in ledger['leaves']:areas[p['responsibility']]+=(F(p['rho'][1])-F(p['rho'][0]))*(F(p['k'][1])-F(p['k'][0]))
    assert sum(areas.values())==F(11,24)
    ledger['areas']={k:str(v) for k,v in areas.items()}
    ledger['original_unpaid_kappa_envelope']=['54549/5000','247/15']
    ledger['author_all_leaf_certificates_complete']=newcount==541
    ledger['independent_acceptance']='NONE; root-managed review pending'
    ledger['base_ledger_sha256']=sha(O/'COVERAGE_LEDGER_001.json')
    ledger['union_checker_sha256']=sha(Path(__file__))
    out.write_text(json.dumps(ledger,indent=2)+'\n')
    (O/'COVERAGE_LEDGER.json').write_bytes(out.read_bytes())
    print(json.dumps(dict(revision=revision,counts=ledger['counts'],coverage=ledger['coverage_status_counts'],whole_new_leaves=newcount)),flush=True)

if __name__=='__main__':main(sys.argv[1])
