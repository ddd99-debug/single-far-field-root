"""Exact polynomial checks and read-only inspection of the entire staged scan.
No new central coefficient scan, old source execution, or native verifier.
"""
from pathlib import Path
from hashlib import sha256
import json,argparse
from flint import fmpq,fmpq_poly,arb,ctx
ctx.prec=256
root=Path.cwd().resolve(); out=Path(__file__).resolve().parent
parser=argparse.ArgumentParser(); parser.add_argument('--output',default='ALGEBRA_AND_AUDIT.json'); args=parser.parse_args()
if Path(args.output).name!=args.output: raise ValueError('Simple output name required')
dest=out/args.output
if dest.exists(): raise FileExistsError(dest)
refs=root/'data/relay001/continuation_013_central_range.refs'
x=fmpq_poly([0,1]); M=fmpq_poly([1,0,-1]); zero=fmpq_poly([])
P=[fmpq_poly([1]),x]
for l in range(1,64): P.append(((2*l+1)*x*P[l]-l*P[l-1])*fmpq(1,l+1))
def der(q,p):
    for _ in range(p): q=q.derivative()
    return q
angular=0
for p in range(16):
    for l in range(p+2,65):
        lhs=M*der(P[l],p+2)
        rhs=-(l-p)*(l-p-1)*der(P[l],p)
        for j in range(p,l):
            if (l-j)%2==0: rhs+=2*(p+1)*(2*j+1)*der(P[j],p)
        assert lhs==rhs
        angular+=1
# Complex polynomials as exact pairs of rational polynomials.
def plus(a,b): return (a[0]+b[0],a[1]+b[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a): return (a[0],-a[1])
def scale(a,q): return (a[0]*q,a[1]*q)
def total(a):
    ans=(zero,zero)
    for v in a: ans=plus(ans,v)
    return ans
comm=0
for n in [3,4,7,12,20]:
    kval=[(fmpq((l+1)*(-1)**l,l+3),fmpq(l-2,2*l+3)) for l in range(n+1)]
    aa=[fmpq(l*l+3,2*l+1) for l in range(n+1)]
    bb=[fmpq(2*l+1,l*l+2) for l in range(n+1)]
    K=total((der(P[l],2)*kval[l][0],der(P[l],2)*kval[l][1]) for l in range(2,n+1))
    def Bcoeff(k):
        return [(-j*(j-1)*k[j][0]+2*(2*j+1)*sum((k[l][0] for l in range(j+2,n+1,2)),fmpq(0)),
                 -j*(j-1)*k[j][1]+2*(2*j+1)*sum((k[l][1] for l in range(j+2,n+1,2)),fmpq(0))) for j in range(n+1)]
    # Zero the nonexistent l=0,1 input coefficients.
    kval[0]=kval[1]=(fmpq(0),fmpq(0))
    B=Bcoeff(kval); Bbar=[(v[0],-v[1]) for v in B]
    lam=[(fmpq_poly([aa[l]]),fmpq_poly([bb[l]])) for l in range(n+1)]
    lam0bar=total(mul(lam[l],(P[l]*Bbar[l][0],P[l]*Bbar[l][1])) for l in range(n+1))
    L=total(mul(lam[l],(der(P[l],2)*kval[l][0],der(P[l],2)*kval[l][1])) for l in range(2,n+1))
    G=total((P[l]*fmpq(l+1,l+2),P[l]*fmpq(2-l,l+3)) for l in range(n+1))
    PR=plus(lam0bar,G)
    raw=plus(mul(K,PR),scale(mul(conj(K),L),M))[1]
    def Cop(k):
        return total((P[j]*2*(2*j+1)*sum(((aa[j]-aa[l])*k[l][0] for l in range(j+2,n+1,2)),fmpq(0)),
                      P[j]*2*(2*j+1)*sum(((aa[j]-aa[l])*k[l][1] for l in range(j+2,n+1,2)),fmpq(0))) for j in range(n+1))
    Cbar=Cop([(v[0],-v[1]) for v in kval])
    beta0bar=total((P[l]*bb[l]*Bbar[l][0],P[l]*bb[l]*Bbar[l][1]) for l in range(n+1))
    beta2=total((der(P[l],2)*bb[l]*kval[l][0],der(P[l],2)*bb[l]*kval[l][1]) for l in range(2,n+1))
    rhs=mul(K,Cbar)[1]+plus(mul(K,beta0bar),scale(mul(conj(K),beta2),M))[0]+mul(K,G)[1]
    assert raw==rhs
    comm+=1
# Reconstruct every staged audit checksum, without following historical paths.
audit=refs/'audit'; hashes=[]
for line in (audit/'CHECKSUMS.sha256').read_text().splitlines():
    if not line.strip() or line.startswith('#'): continue
    digest,rel=line.split(None,1); p=(audit/rel.strip().lstrip('*')).resolve()
    if not p.is_relative_to(audit): raise ValueError('Unsafe staged manifest path')
    actual=sha256(p.read_bytes()).hexdigest()
    assert actual==digest
    hashes.append({'path':rel.strip(),'sha256':actual})
scanfile=audit/'RESCALED_DEFECT_SCAN.json'
data=json.loads(scanfile.read_text()); rows={r['l']:r for r in data['rows']}
assert sorted(rows)==list(range(2,701))
for r in rows.values():
    for name in ['d_a','d_b','defect','regular_coefficient_v','inner_z_log10abs','defect_log10abs','inner_z_real','inner_z_imag']:
        assert arb(r[name]).is_finite()
    assert not arb(r['defect']).contains(0)
ratios=[]
for r in data['ratios']:
    l=r['l']; q=-(2*l+3)*(2*l+5)*arb(rows[l+2]['defect'])/arb(rows[l]['defect'])
    assert (q-arb(r['Q_signed_factorial_ratio'])).contains(0)
    if l%2: assert q>50 and q<100
    ratios.append({'l':l,'Q':q.str(24),'negative':q<0,'absolute_gt_one':abs(q)>1})
assert [r['l'] for r in ratios if r['negative']]==[560]
assert arb(data['tail_error_eta'])<arb('2e-1709')
assert all(arb(v)<arb('8e-1685') for v in data['central_sup_errors'])
result={'exact_general_angular_checks':angular,'exact_full_commutator_checks':comm,
        'audit_manifest_entries_checked':len(hashes),'audit_manifest_entries':hashes,
        'all_staged_scan_rows_read_and_parsed':len(rows),'all_two_step_ratios_reconstructed':len(ratios),
        'negative_Q':[r for r in ratios if r['negative']],
        'all_odd_saved_window_Q_between_50_and_100':True,
        'all_saved_window_abs_Q_gt_one':all(r['absolute_gt_one'] for r in ratios),
        'scan_sha256':sha256(scanfile.read_bytes()).hexdigest(),
        'scope':'Independent algebra and full stored-window inspection; relies on stated analytic bounds for the scan, does not prove an infinite tail.',
        'no_old_script_executed':True,'no_new_central_scan':True,'passed':True}
dest.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k!='audit_manifest_entries'},indent=2))
