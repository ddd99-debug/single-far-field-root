from assemble_cross import build as cross
from assemble_pencil import amend
from assemble_arc import O,read,material,stage,digest,sp,lemma,cost
def build(early="review-ring",full=True):
 if full:st,pr=cross(early)
 else:
  st,pr=material(early)
  pr=amend(pr)
 pr=pr.replace("**cost18-symbol**\n\n\n**cost18-symbol**","**cost18-symbol**")
 st+=r"""
**Sharp simultaneous interpolation on moving whole circles.** Keep each of the preceding sharp physical versions, fixing all its preliminary finite choices first. There is an $s_*>0$ such that for any finite or countable list of distinct $0<s_i\le s_*$ and integer multiplicities $m_i\ge1$ with $\sum_i m_i s_i^2<\infty$, one may in addition impose
$$
       \partial_t^j\partial_x\Re U(0,s_i,\theta)=0
                    \quad(0\le j<m_i,\ \text{all }\theta,\ \text{all }i).
$$
The circles are visible with positive diagonal from the seam. For the common compact-family and minimax statements take a fixed finite upper bound on the mass of the list. Within each version one family can be used for every such list and every allowed regularity budget. Both the necessity of this mass condition and its simultaneous sharpness with the budget condition are claimed. Prove also the necessary quantitative bounds and finite sampling rules in the chapter Actual mirror zeros at positive distance from the seam, in particular (LV1), (LV3), (LV12). A finite mass alone does not imply that a given wall passes those observations. The physical materials with these extra tests are still strictly nonmatching. No uniformity in the fixed prefix or in the finite secondary pressure order is claimed.
"""
 pr+='\n\n**live-poles**\n\n'+read('live-poles')
 s=sp('sp16-live')
 s=s[:s.index('For example, when the second periodic gap')]+s[s.index('The mass \\(\\sum m_jt_j^2\\)'):]
 s=s.replace('the circular moving-pole calculation for (LP2)','the circular moving-pole calculation for (MV1)')
 pr+='\n**sp16-live**\n\n'+s
 s=read('live-return').replace('(LV1)','(MC1)').replace('(LV2)','(MC2)').replace('(LV3)','(MC3)').replace('{LV','{MC').replace('moving poles below','moving poles above').replace('estimate below','estimate above')
 if not full:s=s.replace('Any real analytic even comparison and any added free even function $J$','The analytic even comparison functions')
 pr+='\n**live-return**\n\n'+s
 return st,pr
def prepare(tag="review-live",early='review-ring',full=True):
 st,pr=build(early,full)
 p='# theorem thm:physical_sharp_whole_moving_circles\n\n## statement\n'+st+'\n## proof\n'+pr
 stage(tag,"Sharp joint interpolation of whole visible mirror circles with multiplicities and critical real seam costs on actual single-incident materials. Entire chain "+("including finite independent second-phase pressure to arbitrary fixed order." if full else "for the real construction."),st,p.rstrip()+'\n')
