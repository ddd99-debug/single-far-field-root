from pathlib import Path
from fractions import Fraction as Q
import json,time
from width_kernel import S,rat,root
base=Path(__file__).parent;src=json.loads((base/'beta3_width_certificate.json').read_text())
bp=list(map(Q,src['exact_beta_plus']));bm=list(map(Q,src['exact_beta_minus']))
bp[0]+=Q(7,10);bp[1]+=Q(2,5);bm[8]-=Q(8,5)
assert all(Q(-1,5)<=v<=Q(9,5) for v in bp+bm)
started=time.time();bi=list(map(rat,bp));mi=list(map(rat,bm));rows=[];up=um=lp=lm=-100*S;jp=jm=None
for j in range(2001):
    eta=rat(Q(j-1000,1000));p=root(eta,2,bi);m=root(eta,-2,mi)
    if p[1]-m[0]>up:up=p[1]-m[0];jp=j
    if m[1]-p[0]>um:um=m[1]-p[0];jm=j
    lp=max(lp,p[0]-m[1]);lm=max(lm,m[0]-p[1]);rows.append([j,p[0],p[1],m[0],m[1]])
out={'case':'repair_plus_j0_7over10_j1_2over5_minus_j8_minus8over5','exact_beta_plus':list(map(str,bp)),'exact_beta_minus':list(map(str,bm)),'coefficients_in_old_box':True,'scale_denominator':S,'grid_count':2001,'radial_difference_Lipschitz':440,'nearest_grid_distance':'1/2000','positive_width_lower':str(Q(lp,S)),'positive_width_upper':str(Q(up,S)+Q(11,50)),'reverse_width_lower':str(Q(lm,S)),'reverse_width_upper':str(Q(um,S)+Q(11,50)),'positive_max_grid_index':jp,'reverse_max_grid_index':jm,'positive_axis_gap':str(4+bp[8]-bm[8]),'negative_axis_reverse_gap':str(4+bm[0]-bp[0]),'maximum_material_speed_integral':'8/5','sum_of_center_radial_Linfty_speeds':'23/10','response_claim':'NONE','seconds_noncertificate':time.time()-started,'rows':rows}
assert Q(out['positive_axis_gap'])>Q(22,7)
assert Q(out['negative_axis_reverse_gap'])>Q(22,7)
(base/'repair_width_certificate.json').write_text(json.dumps(out,indent=2));print(json.dumps({k:v for k,v in out.items() if k!='rows'},indent=2))
