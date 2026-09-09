"""Finite certificates for EVERY remaining low azimuthal tangent pair.
Analytic all-p/all-j tail bounds are in the accompanying proof.
No native proof verifier is called. Outputs always stay in this namespace.
"""
from pathlib import Path
import argparse,json,hashlib,time
from math import prod
from flint import arb,acb,acb_mat,fmpq,ctx
parser=argparse.ArgumentParser(); parser.add_argument('--output',default='HOMOGENEOUS_FAMILY.json'); args=parser.parse_args()
out=Path(__file__).resolve().parent
if Path(args.output).name!=args.output: raise ValueError('Simple output name required')
dest=out/args.output
if dest.exists(): raise FileExistsError(dest)
source=Path('data/relay001/continuation_013_central_range.refs/c006/complex_dipole_certificate.json')
old=json.loads(source.read_text()); ctx.prec=768; started=time.time()
def root(key):
    lo=fmpq(old[key]['left']); hi=fmpq(old[key]['right'])
    return arb(arb((lo+hi)/2),arb((hi-lo)/2))
a,b=root('root_a'),root('root_b')
def hankel(z,n):
    s,c=z.sin(),z.cos()
    hh=[acb(s/z,-c/z),acb(s/z**2-c/z,-c/z**2-s/z)]
    for l in range(1,n): hh.append((2*l+1)*hh[-1]/z-hh[-2])
    return hh
ha,hb=hankel(a,132),hankel(b,132)
tau=[hb[j]/ha[j] for j in range(133)]
delta=[v-v.conjugate() for v in tau]
e=[None,None]+[tau[j]-tau[j-2].conjugate() for j in range(2,133)]
assert all(not e[j].contains(0) for j in range(2,130))
records=[]; rows=0; blockcount=0
for p in range(126):
    def d(j): return fmpq((j-p)*(j-p-1),2*(p+1)*(2*j+1))
    blocks=[]
    for first in [p+2,p+3]:
        inds=list(range(first,130,2)); n=len(inds)
        H=acb_mat(n,n)
        for row,j in enumerate(inds):
            H[row,row]=1+(arb(d(j))*delta[j]+arb(d(j-2))*delta[j-2])/e[j]
            if row: H[row,row-1]=-arb(d(j-2))*delta[j-2]/e[j]
            if row+1<n: H[row,row+1]=-(1+arb(d(j)))*delta[j]/e[j]
        inv=H.inv(); bounds=[]
        for row in range(n):
            bound=sum((abs(inv[row,col]) for col in range(n)),arb(0))
            assert bound<1000, (p,first,row,str(bound))
            bounds.append(bound.str(32))
        blocks.append({'first':first,'last':inds[-1],'dimension':n,'all_inverse_row_sum_bounds':bounds})
        rows+=n; blockcount+=1
    records.append({'p':p,'azimuth_pair':[-p,p+2],'blocks':blocks})
def Hstar(l):
    D=prod(range(1,2*l,2)); return fmpq(8**(2*l+1),D*D*(2*l+1))
finite_tail=30*130*Hstar(128)
all_high_p=30*128*Hstar(126)
assert finite_tail<fmpq(1,10**200)
assert all_high_p<fmpq(1,10**190)
assert 15*(1+fmpq(128,4))*Hstar(128)<finite_tail
assert 15*(1+fmpq(129,4))*Hstar(129)<finite_tail
assert 1000*finite_tail<fmpq(1,2)
# Radial nonresonance checks for the unpaired m=1 sector.
nonres=[]
for l in [0,2,3,4,5,6,7]:
    D=ha[l].real*hb[l].imag-hb[l].real*ha[l].imag
    assert not D.contains(0)
    nonres.append({'l':l,'annular_determinant':D.str(32)})
assert 72>b*b
result={'scope':'Entire homogeneous smooth physical tangent classification support: finite family plus exact all-tail constants, not fixed-plane uniqueness.',
        'arithmetic':'768-bit Arb/Acb; exact root intervals; exact rational tail checks',
        'root_certificate_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
        'finite_p_range':[0,125],'finite_blocks':blockcount,'finite_inverse_rows':rows,
        'uniform_finite_inverse_norm_bound':1000,
        'finite_p_full_inverse_bound_after_written_tail_proof':2000,
        'all_p_ge_126_full_inverse_bound_after_written_tail_proof':2,
        'finite_to_infinite_tail_bound':'30*130*Hstar(128)<10^-200',
        'all_high_p_tail_bound':'30*128*Hstar(126)<10^-190',
        'records':records,'unpaired_sector_nonresonant_low_degrees':nonres,
        'assertions_passed':True,'elapsed_seconds':time.time()-started}
dest.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k not in ['records','unpaired_sector_nonresonant_low_degrees']},indent=2))
