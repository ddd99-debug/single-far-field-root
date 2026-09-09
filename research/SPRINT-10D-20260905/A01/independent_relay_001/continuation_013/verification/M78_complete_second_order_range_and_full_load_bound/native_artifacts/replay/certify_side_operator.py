"""Finite Acb certificate for the full quadratic side-sector operator.
The accompanying written tail argument supplies the infinite inverse.
"""
from pathlib import Path
import json, argparse
from math import prod
from flint import arb, acb, acb_mat, fmpq, ctx
ctx.prec=768
out=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('--output',default='SIDE_OPERATOR.json')
args=parser.parse_args()
if Path(args.output).name!=args.output: raise ValueError('Simple output name required')
dest=out/args.output
if dest.exists(): raise FileExistsError('Preserve previous certificate')
old=json.loads(Path('data/relay001/continuation_013_second_order.refs/c006/complex_dipole_certificate.json').read_text())
def root(key):
    l=fmpq(old[key]['left']); r=fmpq(old[key]['right'])
    return arb(arb((l+r)/2),arb((r-l)/2))
a,b=root('root_a'),root('root_b')
def hankel(z,n):
    s,c=z.sin(),z.cos()
    h=[acb(s/z,-c/z),acb(s/z**2-c/z,-c/z**2-s/z)]
    for l in range(1,n): h.append((2*l+1)*h[-1]/z-h[-2])
    return h
ha,hb=hankel(a,133),hankel(b,133)
tau=[hb[l]/ha[l] for l in range(134)]
delta=[x-x.conjugate() for x in tau]
d=[fmpq(0)]+[fmpq((j-1)*(j-2),4*(2*j+1)) for j in range(1,134)]
blocks=[]
for first,last in [(3,129),(4,130)]:
    inds=list(range(first,last+1,2)); n=len(inds); mat=acb_mat(n,n)
    for row,j in enumerate(inds):
        e=tau[j]-tau[j-2].conjugate()
        assert not e.contains(0)
        mat[row,row]=1+(arb(d[j])*delta[j]+arb(d[j-2])*delta[j-2])/e
        if row: mat[row,row-1]=-arb(d[j-2])*delta[j-2]/e
        if row+1<n: mat[row,row+1]=-(1+arb(d[j]))*delta[j]/e
    inv=mat.inv(); sums=[]
    for row in range(n):
        s=sum((abs(inv[row,col]) for col in range(n)),arb(0))
        assert s<1000
        sums.append(str(s))
    blocks.append({'first':first,'last':last,'dimension':n,'inverse_row_sum_enclosures':sums})
def H(l):
    D=prod(range(1,2*l,2)); return fmpq(8**(2*l+1),D*D*(2*l+1))
# d_j <= j/4 gives the same all-tail row majorant as c006.
# First omitted row is 131; largest omitted finite coupling is row129.
tail=30*131*H(129)
assert tail<fmpq(1,10**200)
assert 15*(1+fmpq(129,4))*H(129)<tail
assert 15*(1+fmpq(130,4))*H(130)<tail
assert 1000*tail<fmpq(1,2)
result={'claim_scope':'Finite side-sector blocks and exact tail constants; combine with complete analytic proof',
        'arithmetic':'768-bit Arb/Acb with exact root boxes','blocks':blocks,
        'finite_inverse_bound':1000,'full_infinite_inverse_bound':2000,
        'tail_norm_bound':'30*131*H_129 < 10^-200','assertions_passed':True,
        'not_claimed':'Central m=1 sequence smoothness, full second order or nonlinear continuation'}
dest.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'assertions_passed':True,'finite_inverse_bound':1000,'full_inverse_bound_after_tail_proof':2000,'output':str(dest)},indent=2))
