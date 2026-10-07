"""Rigorous NEW m=-1/3 paired-block certificate, with a separate all-tail proof.

Arb/Acb ball arithmetic only. Does not assert a nonlinear equal-data family.
The earlier numpy probe remains separate and is not a premise.
"""
from pathlib import Path
from math import prod
import json
import argparse
from flint import arb, acb, acb_mat, fmpq, ctx

ctx.prec = 768
out = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, default=out/"outer_m13_certificate.json",
                    help="Fresh JSON destination; use a new path when replaying a frozen packet.")
args = parser.parse_args()

def g(q):
    x = arb(q)
    return x.sin() - x*x.cos()

def sign(x):
    if x > 0:
        return 1
    if x < 0:
        return -1
    raise ArithmeticError("Unresolved sign")

def interval(left,right):
    return arb(arb((left+right)/2),arb((right-left)/2))

def isolate(left,right,expected_derivative_sign):
    left,right=fmpq(left),fmpq(right)
    original=[str(left),str(right)]
    box=interval(left,right)
    assert sign(box*box.sin()) == expected_derivative_sign
    sl,sr=sign(g(left)),sign(g(right))
    assert sl*sr == -1
    for _ in range(320):
        mid=(left+right)/2
        sm=sign(g(mid))
        if sm==sl:
            left=mid
        else:
            right=mid
    assert sign(g(left))*sign(g(right)) == -1
    return interval(left,right), {
        "initial_rational_bracket":original,
        "left":str(left),"right":str(right),
        "derivative_sign_on_initial_interval":expected_derivative_sign,
        "signs_at_final_endpoints":[sign(g(left)),sign(g(right))],
    }

a,abracket=isolate("4493/1000","4494/1000",-1)
b,bbracket=isolate("7725/1000","7726/1000",1)
assert 4 < a and a < 5 and 7 < b and b < 8
assert a/b < arb(3)/5

def hankels(z,n):
    s,c=z.sin(),z.cos()
    h=[acb(s/z,-c/z),acb(s/z**2-c/z,-c/z**2-s/z)]
    for l in range(1,n):
        h.append((2*l+1)*h[-1]/z-h[-2])
    return h

ha,hb=hankels(a,131),hankels(b,131)
tau=[hb[j]/ha[j] for j in range(132)]
delta=[v-v.conjugate() for v in tau]
d=[fmpq((j-1)*(j-2),4*(2*j+1)) if j>=3 else fmpq(0) for j in range(132)]
blocks=[]
for start,last in ((3,129),(4,130)):
    indices=list(range(start,last+1,2))
    size=len(indices)
    mat=acb_mat(size,size)
    for row,j in enumerate(indices):
        scale=tau[j]-tau[j-2].conjugate()
        assert not scale.contains(0)
        mat[row,row]=(scale+arb(d[j])*delta[j]+arb(d[j-2])*delta[j-2])/scale
        if row:
            mat[row,row-1]=-arb(d[j-2])*delta[j-2]/scale
        if row+1<size:
            mat[row,row+1]=-(1+arb(d[j]))*delta[j]/scale
    inv=mat.inv()
    row_bounds=[]
    for row in range(size):
        bound=sum((abs(inv[row,col]) for col in range(size)),arb(0))
        assert bound < 1000
        row_bounds.append(str(bound))
    # A simple finite certificate suffices; no tiny floating determinant is used.
    blocks.append({
        "first_index":start,"last_index":last,"dimension":size,
        "inverse_exists_for_entire_root_boxes":True,
        "inverse_infinity_norm_strict_upper_bound":1000,
        "inverse_row_sum_enclosures":row_bounds,
    })

# Written estimates apply to every j>=128, not merely tested values:
# |tau_j|/|tau_(j-2)| <= (3/5)^2 exp(64/129+25/127) < 3/4,
# and exp(-25/127)>4/5. Hence |e_j| >= q^(j-1)/5.
assert (arb(3)/5)**2*(arb(64)/129+arb(25)/127).exp() < arb(3)/4
assert (-arb(25)/127).exp() > arb(4)/5
assert (arb(64)/127).exp() < 2

def H(j):
    odd1=prod(range(1,2*j,2))
    odd2=odd1*(2*j+1)
    return fmpq(8**(2*j+1),odd1*odd2)

# All tail rows and both finite-to-tail entries are bounded by this number.
tail_bound=30*130*H(128)
assert tail_bound < fmpq(1,10**200)
assert 1000*tail_bound < fmpq(1,2)
# H_(j+1)/H_j = 64/((2j+1)(2j+3)); j H_(j-2) decreases thereafter.
assert fmpq(64,255*257) < fmpq(1,1000)

result={
    "status":"PASS",
    "arithmetic":"python-flint Arb/Acb directed ball arithmetic",
    "precision_bits":ctx.prec,
    "root_a":abracket,"root_b":bbracket,
    "a_ball":str(a),"b_ball":str(b),
    "blocks":blocks,
    "analytic_tail_row_bound":"30*130*H_128 < 10^-200",
    "block_diagonal_inverse_norm_upper_bound":1000,
    "neumann_product_bound":"1000*10^-200 < 1/2",
    "scope":"NEW paired m=-1/3 finite inverse: indices3..129 and4..130, d_j=(j-1)(j-2)/(4(2j+1)); requires complete written all-tail and pole proof.",
    "nonlinear_equal_data_family":"NOT_ESTABLISHED",
}
args.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps({k:v for k,v in result.items() if k not in ("blocks","root_a","root_b")},indent=2))
