"""Exact directed origin-ray width certificates: actual beta3 and escape.
Uses a local copy of the already proved integer interval kernel.
No physical response claim and no use of diagnostic field coefficients.
"""
from pathlib import Path
from fractions import Fraction as Q
import json,re,time
from width_kernel import S,rat,root
base=Path(__file__).parent
statement=base.parents[1]/'A1'/'STATEMENT.md'
text=statement.read_text(encoding='utf-8-sig').replace('\u2212','-')
def array(label):
    raw=re.search(r'(?<![A-Za-z])'+re.escape(label)+r'=\[([^\]]+)\]',text).group(1)
    return [Q(x.strip()) for x in raw.split(',')]
bp2=array('beta+');bm2=array('beta-');ep=array('eta+');em=array('eta-')
bp3=[x+y for x,y in zip(bp2,ep)];bm3=[x+y for x,y in zip(bm2,em)]
bpe=bp3[:];bme=bm3[:];bpe[0]+=Q(1,2);bme[8]-=Q(8,5)
all_output={}
for name,bp,bm in [('beta3',bp3,bm3),('escape',bpe,bme)]:
    started=time.time()
    assert all(Q(-1,5)<=b<=Q(9,5) for b in bp+bm)
    bp_i=list(map(rat,bp));bm_i=list(map(rat,bm));rows=[]
    up=-100*S;um=-100*S;lp=-100*S;lm=-100*S;jp=jm=None
    for j in range(2001):
        mu=rat(Q(j-1000,1000));p=root(mu,2,bp_i);m=root(mu,-2,bm_i)
        pu=p[1]-m[0];mu_=m[1]-p[0];pl=p[0]-m[1];ml=m[0]-p[1]
        if pu>up:up=pu;jp=j
        if mu_>um:um=mu_;jm=j
        lp=max(lp,pl);lm=max(lm,ml);rows.append([j,p[0],p[1],m[0],m[1]])
    out={'case':name,'radius_semantics':'r=6+Bernstein about centers plus/minus2e3','exact_beta_plus':list(map(str,bp)),'exact_beta_minus':list(map(str,bm)),'coefficients_in_old_box':True,'scale_denominator':S,'grid_count':2001,'radial_difference_Lipschitz':440,'nearest_grid_distance':'1/2000','positive_width_lower':str(max(Q(0),Q(lp,S))),'positive_width_upper':str(max(Q(0),Q(up,S)+Q(11,50))),'reverse_width_lower':str(max(Q(0),Q(lm,S))),'reverse_width_upper':str(max(Q(0),Q(um,S)+Q(11,50))),'positive_max_grid_index':jp,'reverse_max_grid_index':jm,'positive_axis_gap':str(4+bp[8]-bm[8]),'negative_axis_reverse_gap':str(4+bm[0]-bp[0]),'seconds_noncertificate':time.time()-started,'rows':rows}
    (base/(name+'_width_certificate.json')).write_text(json.dumps(out,indent=2))
    all_output[name]={k:v for k,v in out.items() if k!='rows'}
    print(json.dumps(all_output[name],indent=2),flush=True)
out={'beta3':all_output['beta3'],'escape':all_output['escape'],'escape_added_center_radial_maximum_material_cost':'8/5','escape_added_sum_of_center_radial_Linfty_speeds':'21/10','scope':'Geometric necessity only; no full physical response claim'}
(base/'FOCUS_GEOMETRY_SUMMARY.json').write_text(json.dumps(out,indent=2))
