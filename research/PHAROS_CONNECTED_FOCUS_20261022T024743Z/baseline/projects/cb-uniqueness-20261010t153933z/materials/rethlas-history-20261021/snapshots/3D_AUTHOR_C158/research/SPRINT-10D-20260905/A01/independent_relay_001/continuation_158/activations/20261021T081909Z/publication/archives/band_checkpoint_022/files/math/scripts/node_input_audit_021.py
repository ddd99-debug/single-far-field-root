"""Exact bounds for unchanged actual surface/point node and DCT-entry graphs."""
from pathlib import Path
from fractions import Fraction as F
import ast,json,hashlib,math
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]))
O=ROOT/'results/c158/certificate_013'
u=F(1,2**53);eta=F(1,2**1074);pi_hi=F(22,7);epi=F(1,2**51)
def rat(x):return [x.numerator,x.denominator]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def funcs(p):return {n.name:ast.dump(n,include_attributes=False) for n in ast.parse(p.read_text()).body if isinstance(n,ast.FunctionDef)}
def atan(x,n):
    s=sum(((-1)**j*x**(2*j+1)/F(2*j+1) for j in range(n)),F(0));v=(-1)**n*x**(2*n+1)/F(2*n+1)
    return min(s,s+v),max(s,s+v)

def main():
    out=O/'NODE_INPUT_AUDIT_021.json';assert not out.exists()
    old=ROOT/'data/c158.refs/dependencies/C157/fetched/math/certify_surface_002.py'
    fo,fn=funcs(old),funcs(O/'certify_surface_002.py')
    assert all(fo[n]==fn[n] for n in ['sincos','face_chart'])
    a,b=atan(F(1,5),30);c,d=atan(F(1,239),10);pl=16*a-4*d;pu=16*b-4*c
    pi2=F(float.fromhex('0x1.921fb54442d18p+0'))
    assert 3<pl<pu<pi_hi and max(abs(pi2-pl/2),abs(pi2-pu/2))<F(1,2**52)
    # All rational-to-float factorial constants in sincos are checked exactly.
    coefficient_checks=[]
    for n in range(18):
        exact=F(1,math.factorial(n));rounded=F(float(exact))
        assert abs(rounded-exact)<=u*exact
        coefficient_checks.append(dict(n=n,hex=float(exact).hex(),error=rat(abs(rounded-exact))))
    trig=42*F(1,2**52)+F(1,2**44)+40*u/(1-40*u)*4+20*u+F(787,1000)**18/math.factorial(18)+1000*eta
    assert trig<F(1,2**40)
    etheta=epi+u*(pi_hi+epi)*(2+u)+10*eta
    assert etheta<F(1,2**49)
    enode=etheta+F(1,2**40)
    # Surface centres and scales are exact dyadics. Conservatively pay both
    # the scale operation and final addition, as in refinement007.
    es=enode/16+u*(1+F(1,2**40))/16+u*(1+enode/16+u*(1+F(1,2**40))/16)+10*eta
    assert es<F(1,2**44)+F(1,2**51)
    # rho centres/halfwidths are rational; verify their actual binary inputs.
    rho_constants=[]
    for ir in range(8):
        centre=F(3,4)+F(2*ir+1,192);half=F(1,192)
        ec=abs(F(float(centre))-centre);eh=abs(F(float(half))-half)
        assert ec<=u and eh<=u*half
        rho_constants.append(dict(ir=ir,centre=rat(centre),centre_hex=float(centre).hex(),halfwidth_hex=float(half).hex()))
    h=F(1,192);ec=u;eh=u*h
    er_product=h*enode+eh*(1+enode)+u*(h+eh)*(1+enode)+eta
    er=ec+er_product+u*(1+ec+er_product)+eta
    assert er<F(1,2**42)
    # All six frequency centres and halfwidth1/64 are exact dyadics.
    kappa_constants=[]
    for key in range(11,17):
        for ik in range(32):
            centre=F(2*key-1,2)+F(2*ik+1,64);half=F(1,64)
            assert F(float(centre))==centre and F(float(half))==half
            kappa_constants.append(dict(family=key,ik=ik,centre_hex=float(centre).hex()))
    h=F(1,64);ek_product=h*enode+u*h*(1+enode)+eta
    ek=ek_product+u*(17+ek_product)+eta
    assert ek<F(1,2**42)
    # DCT entries: j*theta, explicit sincos, then exact scale1/16 or1/8.
    ep=15*etheta+u*15*(pi_hi+etheta)+eta
    ed=(ep+F(1,2**40))/8+u*(1+ep+F(1,2**40))/8+eta
    assert ed<F(1,2**41)
    assert 15*(pi_hi+etheta)*(1+u)+eta<64
    # Match the graph actually executed, for each unchanged producer.
    bindings={}
    for key in range(11,17):
        sp=ROOT/f'results/c158/scripts/surface_013_{key}.py'
        pp=ROOT/f'results/c158/scripts/point_013_{key}.py'
        s=sp.read_text();p=pp.read_text()
        assert 'P=16;n=40' in s and 'theta=(2*np.arange(n)+1)*PI/(2*n);nodes=sincos(theta)[1]' in s
        assert 'grid=((np.arange(P)+.5)*2/P-1)[:,None]+nodes[None,:]/P' in s
        assert 'n=16;' in p and 'theta=(2*np.arange(n)+1)*PI/(2*n);nodes=sincos(theta)[1]' in p
        assert 'Cmat=np.stack([sincos(j*theta)[1]*(1/n if j==0 else 2/n) for j in range(n)])' in p
        assert 'rho=float((ra+rb)/2)+float((rb-ra)/2)*nodes' in p
        assert 'kap=float((ka+kb)/2)+float((kb-ka)/2)*nodes' in p
        for q in [sp,pp,O/f'audit_{key}.py',O/f'point_audit_{key}.py']:bindings[q.relative_to(ROOT).as_posix()]=sha(q)
    for q in [O/'certify_surface_002.py',ROOT/"results/c158/scripts"/Path(__file__).name]:bindings[q.relative_to(ROOT).as_posix()]=sha(q)
    rec=dict(status='EXACT_RATIONAL_UNCHANGED_NODE_GRAPH_AUDIT',theta_error=rat(etheta),sincos_error=rat(trig),
        surface_node_error=rat(es),surface_adopted=rat(F(1,2**44)+F(1,2**51)),
        rho_node_error=rat(er),kappa_node_error=rat(ek),point_adopted=rat(F(1,2**42)),
        DCT_entry_error=rat(ed),DCT_entry_adopted=rat(F(1,2**41)),
        helper_AST_identity=True,factorial_conversion_checks=coefficient_checks,
        rho_constants=rho_constants,kappa_constants=kappa_constants,binding=bindings,
        diagnostic=dict(surface=float(es),rho=float(er),kappa=float(ek),DCT_entry=float(ed)),
        note='No nodes changed or rerun. This explicitly proves the existing conservative input and transform-entry allowances.')
    out.write_text(json.dumps(rec,indent=2)+'\n');print(json.dumps(rec['diagnostic']),flush=True)

if __name__=='__main__':main()
