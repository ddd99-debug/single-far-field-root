"""Exact coefficient/source tests; no numerical PDE or same-data geometry claim."""
from fractions import Fraction as Q
from pathlib import Path
import json

def rref(rows,n=2):
    a=[[Q(x) for x in row] for row in rows]
    pivot=0
    for col in range(n):
        found=next((j for j in range(pivot,len(a)) if a[j][col]),None)
        if found is None: continue
        a[pivot],a[found]=a[found],a[pivot]
        fac=a[pivot][col]
        a[pivot]=[x/fac for x in a[pivot]]
        for j in range(len(a)):
            if j!=pivot:
                fac=a[j][col]
                a[j]=[x-fac*y for x,y in zip(a[j],a[pivot])]
        pivot+=1
        if pivot==len(a): break
    inconsistent=any(all(x==0 for x in row[:n]) and row[n]!=0 for row in a)
    return {'rref':[[str(x) for x in row] for row in a],'consistent':not inconsistent}

tests={}
# Mouth1 demands pure U2; mouth2 demands pure U1 for independent fields.
tests['independent_two_mouths']=rref([[1,0,0],[0,1,1],[1,0,1],[0,1,0]])
assert tests['independent_two_mouths']['consistent'] is False
for lam in [Q(1),Q(-1),Q(2)]:
    ans=rref([[1,lam,lam],[1,lam,1]])
    assert ans['consistent']==(lam==1)
    tests['proportional_lambda_'+str(lam)]=ans
tests['local_sine_jump']=[]
for b in [Q(-1),Q(0),Q(1,2),Q(1),Q(2)]:
    jump=1-b
    tests['local_sine_jump'].append({
       'b':str(b),'a=1-b':str(jump),
       'normal_jump_over_k':str(jump),
       'both_punctured_collars_nonzero':b!=0,
       'source_free_as_fluid':jump==0,
       'material_endpoint_exception':b==0,
    })
tests['one_field_reweighting']=[{'c':str(c),'passes_necessary_coefficient_test':c in (0,1)} for c in [Q(-1),Q(0),Q(1,2),Q(1),Q(2)]]
tests['scope']='Exact coefficient and local source identities; no constructed original physical pair.'
out=json.dumps(tests,indent=2)+'\n'
Path(__file__).with_name('followthrough_output.json').write_text(out,encoding='utf-8')
print(out,end='')
