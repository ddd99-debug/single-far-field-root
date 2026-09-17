#!/usr/bin/env python3
"""Recreate the numerical generator's rational-center input. NOT a new exact wall."""
import argparse
from decimal import Decimal, localcontext
from fractions import Fraction as F
from pathlib import Path
from input_common import verify_inputs, read

def midpoint(x):
    if isinstance(x,dict):
        return F(int(x['lo_integer'])+int(x['hi_integer']),2**(x.get('binary_scale',512)+1))
    return F(x)

def decimal(x):
    with localcontext() as ctx:
        ctx.prec=100
        return str(Decimal(x.numerator)/Decimal(x.denominator))

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
    verify_inputs()
    co=read('constants_original.json')['constants'];ca=read('candidate_M256_original.json');jf=read('joint_fields_original.json')
    values=[midpoint(co[k]) for k in ['a','b','alpha','beta']]
    values.extend([F(ca['unknowns'][64])+F(jf['source_center_du_dx_dy'][0]),
                   F(ca['unknowns'][65])/10**17+F(jf['source_center_du_dx_dy'][1]),
                   F(ca['unknowns'][66])/10**17+F(jf['source_center_du_dx_dy'][2])])
    k=[F(x) for x in jf['geometry_center_rational']]
    for n in range(64): k[n]+=F(ca['unknowns'][n])
    values.extend(k)
    if args.out.exists(): raise FileExistsError(args.out)
    args.out.write_text('\n'.join(decimal(x) for x in values)+'\n')
    print('NUMERICAL_CENTER_INPUT_WRITTEN; PHYSICAL_ENDPOINT_UNCHANGED')
if __name__=='__main__': main()
