"""Exact rational scalar checks for a full-source floor, not a terminal theorem."""
from fractions import Fraction as F
from pathlib import Path
import json,datetime
R=Path(__file__).resolve().parents[1]
rows=[]
def check(name,lhs,rhs,op):
 ok=lhs<rhs if op=='<' else lhs>rhs
 rows.append({'name':name,'lhs':str(lhs),'relation':op,'rhs':str(rhs),'pass':ok})
 assert ok,name
bl,bu=F('7.01558'),F('7.01559');pl,pu=F('3.14159'),F('3.14160')
# Squared comparisons enclose the exact half-angle constants.
sl,su=F('1.41421'),F('1.41422')
check('sqrt2 lower',sl*sl,F(2),'<');check('sqrt2 upper',su*su,F(2),'>')
cl,cu=F('.92387'),F('.92389');yl,yu=F('.38268'),F('.38269')
check('cos(pi/8) lower square',cl*cl,(2+sl)/4,'<')
check('cos(pi/8) upper square',cu*cu,(2+su)/4,'>')
check('sin(pi/8) lower square',yl*yl,(2-su)/4,'<')
check('sin(pi/8) upper square',yu*yu,(2-sl)/4,'>')
check('x-2pi positive',bl*cl-2*pu,F(0),'>')
check('x-2pi below .2',bu*cu-2*pl,F('.2'),'<')
check('pi-y positive',pl-bu*yu,F(0),'>')
check('pi-y below .47',pu-bl*yl,F('.47'),'<')
g0=(1-F('.2')**2/2+1-F('.47')**2/2)/2
speed=F('10.77');rmin=bl-F('1.61');rmax=bu+F('1.61')
check('speed upper squared',rmax*rmax+F('6.44')**2,speed*speed,'<')
check('small arc lower',g0-speed/F(100),F('.8'),'>')
check('radius lower',rmin,F('5.4'),'>')
check('chord coefficient',2*rmin/pu,F('3.44'),'>')
check('sqrt length upper',2*pu*speed,F('8.23')**2,'<')
check('log L2 row bound',4*speed/F('3.44'),F('3.54')**2,'<')
check('single layer row L2',F('.325')*F('8.23')+F('.1625')*F('3.54'),F('3.251'),'<')
check('single layer Schur upper',F('3.25')*F('8.23'),F(27),'<')
check('source lower norm squared',F('.8')**2*F('.02')*F('5.4'),F('.26')**2,'>')
check('full source distance lower',F('.26')/27,F('.009'),'>')
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'AUTHOR_EXACT_SCALAR_CHECKS_WITH_EXPLICIT_INHERITED_OPERATOR_PREMISES','paper_special_function_and_MAIN003_spectral_inputs':'Not proved by this scalar script','row_L2_precise_coefficient':str(F('.325')*F('8.23')+F('.1625')*F('3.54')),'checks':rows,'all_pass':all(x['pass'] for x in rows)}
p=R/'results/COORDINATOR_SOURCE_FLOOR_012.json';assert not p.exists()
p.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8');print(json.dumps(out))
