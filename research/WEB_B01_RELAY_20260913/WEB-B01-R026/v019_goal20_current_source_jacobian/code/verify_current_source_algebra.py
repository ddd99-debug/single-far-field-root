#!/usr/bin/env python3
"""Exact rational checks of identities; not a PDE or independent audit."""
from fractions import Fraction as Q
from pathlib import Path
import json, argparse

def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def scale(x,c):return (c*x[0],c*x[1])
def conj(x):return (x[0],-x[1])
def proj(x,u,v,al):return (x[0]-(u/v)*x[1])/al

def leg(n):
 p0=[Q(1)];p1=[Q(0),Q(1)]
 if n==0:return p0
 for k in range(1,n):
  p=[Q(0)]*(k+2)
  for j,c in enumerate(p1):p[j+1]+=(2*k+1)*c/(k+1)
  for j,c in enumerate(p0):p[j]-=k*c/(k+1)
  p0,p1=p1,p
 return p1

def value(p,x):
 s=Q(0)
 for c in reversed(p):s=s*x+c
 return s

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=False)
 tests=[]
 for j in range(1,49):
  u=Q(j,17);uc=Q(13,9);v=Q(1,10);al=-Q(4,7);be=Q(9,4);p3=Q((j%7)-3,5);m=Q(j-24,71)
  ar=(Q(j+19,11),Q(j%9-4,23));E=(Q(2*j-11,19),Q(3*j+2,31));du=Q(j%5-2,13)
  d=proj(ar,u,v,al)
  if not d:continue
  hc=al*v+be*v*(uc-u)*p3
  dh=-(proj(E,u,v,al)-du*m/al)/d
  direct=hc*(E[1]+ar[1]*dh)/v-be*v*p3*m*du
  reconstructed=hc/(al*v*d)*mul(conj(ar),E)[1]+(hc*ar[1]/(al*v*d)-be*v*p3)*m*du
  assert direct==reconstructed
  tests.append({'identity':'whole_source_and_root_derivative','case':j,'difference':'0'})
  U=mul((u,v),(m,Q(0)));t=Q(j-23,29)
  N=proj(add(U,scale(E,t)),u+t*du,v,al)
  N0=proj(U,u,v,al);Q1=proj(E,u,v,al)-du*U[1]/(al*v);Q2=-du*E[1]/(al*v)
  assert N==N0+t*Q1+t*t*Q2
  tests.append({'identity':'off_zero_source_projection_quadratic','case':j,'difference':'0'})
 for n in range(1,25):
  p=leg(n);dp=[(j+1)*p[j+1] for j in range(n)];pn1=leg(n-1)
  for mu in [Q(-4,5),Q(2,7),Q(3,2)]:
   assert (1-mu*mu)*value(dp,mu)==n*(value(pn1,mu)-mu*value(p,mu))
   tests.append({'identity':'full_tangential_moment_factor','degree':n,'mu':str(mu),'difference':'0'})
 # The Cauchy-Schwarz tail bound uses these two exact geometric moments.
 for n in [0,1,3,192]:
  for t in [Q(1,3),Q(4,5),Q(99,100)]:
   weighted=(2*n+1)/(1-t)+2*t/(1-t)**2
   cs_rhs=weighted/(1-t)
   assert cs_rhs==(2*n+1)/(1-t)**2+2*t/(1-t)**3
   tests.append({'identity':'full_geometric_moment_for_tail','N':n,'t':str(t),'difference':'0'})
 result={'arithmetic':'exact Python Fraction','count':len(tests),'checks':tests,'PDE_solved':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE'}
 (a.out/'current_source_algebra_checks.json').write_text(json.dumps(result,indent=2))
 print(json.dumps({'count':len(tests),'all_identities_exact':True,'independent_audit':'NOT_RUN'},sort_keys=True))
if __name__=='__main__':main()
