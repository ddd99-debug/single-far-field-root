"""Independent finite-Hankel-polynomial matrix construction and every-row audit."""
from pathlib import Path
from math import factorial, prod
import json, hashlib, datetime, sys
from flint import arb, acb, acb_mat, fmpq, ctx
ctx.prec=1024
out=Path(__file__).resolve().parent
def read(rel): return json.loads((out/rel).read_text())
compact=read('submitted/COMPACT_INVERSE_CERTIFICATE.json')
roots=read('submitted/FIRST_ORDER.json')
def radius(key):
    rec=roots[key]; lo,hi=map(fmpq,(rec['left'],rec['right']))
    assert lo<hi
    def g(x): return x.sin()-x*x.cos()
    initiallo,initialhi=map(fmpq,rec['initial_rational_bracket'])
    box=arb(arb((initiallo+initialhi)/2),arb((initialhi-initiallo)/2))
    sign=rec['derivative_sign_on_initial_interval']
    assert sign*box*box.sin()>0
    assert g(arb(lo))*g(arb(hi))<0
    assert initiallo<=lo and hi<=initialhi
    assert hi-lo<fmpq(1,10**99)
    return arb(arb((lo+hi)/2),arb((hi-lo)/2))
a,b=radius('root_a'),radius('root_b')
assert arb(1)/2<a/b and a/b<arb(3)/5
ii=acb(0,1)
def hankel_polynomial(z,l):
    # Terminating exact formula; independent of author's radial recurrence.
    coeffs=[fmpq(factorial(l+k),factorial(k)*factorial(l-k)*2**k) for k in range(l+1)]
    value=acb(0)
    for coeff in reversed(coeffs): value=value*ii/z+arb(coeff)
    return (-ii)**(l+1)*(ii*z).exp()*value/z
ha=[hankel_polynomial(a,l) for l in range(132)]
hb=[hankel_polynomial(b,l) for l in range(132)]
tau=[hb[l]/ha[l] for l in range(132)]
delta=[v-v.conjugate() for v in tau]
e=[None,None]+[tau[l]-tau[l-2].conjugate() for l in range(2,132)]
assert all(not e[l].contains(0) for l in range(2,130))
assert compact['inverse_rows']==8253 and compact['blocks']==252
assert compact['finite_p_range']==[0,125]
assert [r['p'] for r in compact['records']]==list(range(126))
recorded_replay=read('audit/central_range/FAMILY_REPLAY.json')
rows=[]; blockcount=0; largest_recorded=0
for p,rec in enumerate(compact['records']):
    assert len(rec['blocks'])==2
    for parity,block in enumerate(rec['blocks']):
        first=p+2+parity
        indices=list(range(first,130,2))
        assert block['first']==first and block['last']==indices[-1]
        assert len(block['strict_integer_upper_bounds'])==len(indices)
        n=len(indices); matrix=acb_mat(n,n)
        def d(j): return arb(fmpq((j-p)*(j-p-1),2*(p+1)*(2*j+1)))
        for i,j in enumerate(indices):
            assert 0<=d(j) and d(j)<arb(j)/4
            matrix[i,i]=1+d(j)*delta[j]/e[j]+d(j-2)*delta[j-2]/e[j]
            if i>0: matrix[i,i-1]=-d(j-2)*delta[j-2]/e[j]
            if i<n-1: matrix[i,i+1]=-(1+d(j))*delta[j]/e[j]
        inverse=matrix.inv()
        residual=matrix*inverse-acb_mat([[1 if i==j else 0 for j in range(n)] for i in range(n)])
        assert all(residual[i,j].contains(0) for i in range(n) for j in range(n))
        for i,j in enumerate(indices):
            bound=sum((abs(inverse[i,k]) for k in range(n)),arb(0))
            recorded=block['strict_integer_upper_bounds'][i]
            assert isinstance(recorded,int) and 0<recorded<=1000
            assert bound<recorded,(p,parity,j,str(bound),recorded)
            replay_ball=arb(recorded_replay['records'][p]['blocks'][parity]['all_inverse_row_sum_bounds'][i])
            assert replay_ball<recorded,(p,parity,j,'submitted-source-replay',recorded)
            assert bound.overlaps(replay_ball)
            rows.append({'p':p,'parity_offset':parity,'first':first,'angular_index':j,'row_offset':i,
                         'strict_integer_upper_bound':recorded,'independent_row_sum_enclosure':bound.str(60),
                         'replay_row_enclosure':str(replay_ball),'independent_strict_comparison':True,
                         'replayed_strict_comparison':True,'enclosures_overlap':True})
            largest_recorded=max(largest_recorded,recorded)
        blockcount+=1
assert len(rows)==8253 and blockcount==252
(out/'ALL_8253_ROW_COMPARISONS.json').write_text(json.dumps({'construction':'1024-bit Acb finite Hankel polynomial, exact root boxes, independent matrix assembly; every p/parity/angular-index compared to its matching submitted integer','rows':rows},indent=2)+'\n')

comparisons=[]
for submitted,replayed,ignored in [
 ('submitted/FIRST_ORDER.json','data/relay001/continuation_013_central_range.refs/c006/complex_dipole_certificate.json',[]),
 ('submitted/SIDE_OPERATOR.json','audit/second_order/SIDE_REPLAY.json',[]),
 ('submitted/FULL_LOAD_FINAL.json','audit/second_order/FULL_LOAD_REPLAY.json',['elapsed_seconds']),
 ('submitted/EXACT_ALGEBRA_V2.json','audit/kernel_helper/EXACT_ALGEBRA_V2_REPLAY.json',[]),
 ('submitted/EXACT_ALGEBRA_v1.json','audit/kernel_helper/EXACT_ALGEBRA_V1_REPLAY.json',[]),
 ('submitted/GLOBAL_FAMILY.json','audit/central_range/GLOBAL_FAMILY_REPLAY.json',[])]:
    x,y=read(submitted),read(replayed)
    ignored_values={k:[x.pop(k,None),y.pop(k,None)] for k in ignored}
    assert x==y,(submitted,replayed)
    comparisons.append({'submitted':submitted,'replayed':replayed,'all_mathematical_fields_identical':True,'ignored_nonmathematical_fields':ignored_values})

extra_rows=[]
for kind,p,submitted in [('first_order',0,read('submitted/FIRST_ORDER.json')),('side',1,read('submitted/SIDE_OPERATOR.json'))]:
    for block in submitted['blocks']:
        first=block.get('first',block.get('first_index')); last=block.get('last',block.get('last_index'))
        indices=list(range(first,last+1,2)); n=len(indices); matrix=acb_mat(n,n)
        assert n==64
        def dd(j): return arb(fmpq((j-p)*(j-p-1),2*(p+1)*(2*j+1)))
        for i,j in enumerate(indices):
            matrix[i,i]=1+dd(j)*delta[j]/e[j]+dd(j-2)*delta[j-2]/e[j]
            if i: matrix[i,i-1]=-dd(j-2)*delta[j-2]/e[j]
            if i<n-1: matrix[i,i+1]=-(1+dd(j))*delta[j]/e[j]
        inverse=matrix.inv()
        for i,j in enumerate(indices):
            bound=sum((abs(inverse[i,k]) for k in range(n)),arb(0))
            assert bound<1000
            original=arb(block['inverse_row_sum_enclosures'][i])
            assert bound.overlaps(original)
            extra_rows.append({'kind':kind,'angular_index':j,'first':first,'independent_ball':bound.str(60),'strictly_below_1000':True,'overlaps_submitted_ball':True})
assert len(extra_rows)==256
(out/'FIRST_ORDER_AND_SIDE_ROW_COMPARISONS.json').write_text(json.dumps(extra_rows,indent=2)+'\n')

def D(l): return prod(range(1,2*l,2))
def H(l): return fmpq(8**(2*l+1),D(l)**2*(2*l+1))
def A(j): return fmpq(16**j,D(j-1))
def eps(j): return 30*j*H(j-2)
assert (arb(3)/5)**2*(arb(64)/129+arb(25)/127).exp()<arb(3)/4
assert (-arb(25)/127).exp()>arb(4)/5
assert (arb(64)/127).exp()<2
tail=30*130*H(128); high=30*128*H(126); side=30*131*H(129)
assert tail<fmpq(1,10**200) and high<fmpq(1,10**190) and side<fmpq(1,10**200)
assert 1000*tail<fmpq(1,2) and high<fmpq(1,2) and 1000*side<fmpq(1,2)
for j,majorant in [(128,tail),(129,tail),(129,side),(130,side)]:
    assert 15*(1+fmpq(j,4))*H(j)<majorant
J=449; eta=2000*(A(J)+eps(J)*10**6); B=10**6+1
assert eta<1
assert fmpq(15,256)*(1+fmpq(64,(2*J-1)*(2*J+1)))<1
weighted=[]
for p in range(6):
    ar=fmpq((J+1)**p,J**p)*fmpq(16,2*J-1)
    er=fmpq((J+1)**(p+1),J**(p+1))*fmpq(64,(2*J-3)*(2*J-1))
    assert ar<fmpq(1,2) and er<fmpq(1,2)
    mp=2*eta*sum(j**p for j in range(2,449))+4*J**p*(A(J)+eps(J)*B)
    weighted.append({'p':p,'A_ratio_exact':str(ar),'epsilon_ratio_exact':str(er),'M_p':arb(mp).str(60)})
report={'RH_MODE':'RETHLAS_ONLY','history_visibility':'current submitted packet only','requested_backend':'gpt-6-astra / ultra','effective_backend':'UNVERIFIED',
        'all_252_matrices_independently_inverted':True,'all_8253_corresponding_strict_integer_comparisons_pass':True,'largest_recorded_integer':largest_recorded,
        'row_construction_precision':1024,'complete_root_box_validation':True,'replay_comparisons':comparisons,'additional_first_order_and_side_rows_independently_checked':len(extra_rows),
        'all_finite_tail_constants_pass':True,'finite_family_tail':arb(tail).str(60),'high_p_tail':arb(high).str(60),'side_tail':arb(side).str(60),
        'eta':arb(eta).str(60),'weighted_ratios_and_bounds':weighted,'numerical_findings':[],
        'scope_limitation':'Does not independently assert the entire-load mathematical bridge merely from a passing script; that derivation is separately audited in RESULT.md. No full 699-row scan was supplied or inspected.'}
(out/'NUMERICAL_AUDIT.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k not in ['weighted_ratios_and_bounds','replay_comparisons']},indent=2))
