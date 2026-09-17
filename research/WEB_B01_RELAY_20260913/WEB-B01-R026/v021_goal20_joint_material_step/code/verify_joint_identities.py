#!/usr/bin/env python3
"""Exact finite algebra checks supporting, not replacing, the analytic proof."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,random,importlib.util
from exact_cheb_convolution_original import install_weighted
ap=argparse.ArgumentParser();ap.add_argument('--r6',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args();rnd=random.Random(821026)
def add(a,b):return [x+y for x,y in zip(a,b)]
def sub(a,b):return [x-y for x,y in zip(a,b)]
def mv(A,x):return [sum((a*b for a,b in zip(row,x)),F(0)) for row in A]
def ma(A,B):return [add(a,b) for a,b in zip(A,B)]
checks=[]
for j in range(30):
 mats=[[[F(rnd.randint(-20,20),rnd.randint(1,17)) for _ in range(3)] for _ in range(3)] for _ in range(4)]
 vecs=[[F(rnd.randint(-20,20),rnd.randint(1,17)) for _ in range(3)] for _ in range(7)]
 r0,e1,e2,e3,u0,u1,v2=vecs;E0,Ep,E2,E3=mats;E=ma(ma(E0,Ep),ma(E2,E3))
 true0=sub(u0,mv(E0,r0));dot=sub(sub(u1,mv(E0,e1)),mv(Ep,r0));true1=sub(add(add(u0,u1),v2),mv(E,add(add(r0,e1),add(e2,e3))))
 lhs=sub(sub(true1,true0),dot);rhs=sub(sub(sub(v2,mv(ma(E2,E3),r0)),mv(ma(Ep,ma(E2,E3)),e1)),mv(E,add(e2,e3)))
 assert lhs==rhs;checks.append({'test':'noncommuting_joint_material_identity','case':j,'pass':True})
for j in range(40):
 a,b,m0,m1,mp=[F(rnd.randint(-20,20),rnd.randint(1,17)) for _ in range(5)]
 assert (a-b)*m1-a*m0-(a*mp-b*m0)==a*(m1-m0-mp)-b*(m1-m0)
 checks.append({'test':'moving_source_phase_identity','case':j,'pass':True})
# Quantitative w-derivative bound for Laurent factors (the proof is uniform).
for n in range(1,201):
 t=F(997,1000);assert n*t**n<=1/(1-t)
checks.append({'test':'all_200_geometric_weight_checks','pass':True})
R=args.r6/'dependencies/WEB-B01-R026'
def mod(name,p):
 sp=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
ar=mod('ar',R/'v018_goal20_flux_bordered_step/inputs/interval_helpers_original.py');w=mod('wt',R/'v017_goal20_paired_complex_correction/weighted_trace.py')
for radius in ['1.003','9.92']:
 w.setup(ar,radius);slow=w.P.__mul__;examples=[]
 for n in range(20):
  aa=w.P([rnd.randrange(-(1<<80),1<<80) for _ in range(1+n%8)],rnd.randrange(100));bb=w.P([rnd.randrange(-(1<<80),1<<80) for _ in range(1+n%7)],rnd.randrange(100));cc=slow(aa,bb);examples.append((aa,bb,cc))
 install_weighted(w)
 for n,(aa,bb,cc) in enumerate(examples):
  dd=aa*bb;assert dd.a==cc.a and dd.e==cc.e
  checks.append({'test':'exact_weighted_convolution','radius':radius,'case':n,'pass':True})
 # Restore the genuine slow method before the next radius.
 w.P.__mul__=slow;w.P.__rmul__=slow
out={'arithmetic':'exact fractions and integers','checks':checks,'analytic_PDE_proof_replaced_by_tests':False,'independent_audit':'NOT_RUN'};args.out.parent.mkdir(parents=True,exist_ok=True);args.out.write_text(json.dumps(out,indent=2));print('JOINT_ALGEBRA_CHECKS',len(checks),'PASS')
