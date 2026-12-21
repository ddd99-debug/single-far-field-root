from assemble_live import build as live
from assemble_arc import O,read,material,stage,digest,sp,lemma,cost
def build(early="review-ring"):
 st,pr=live(early,True)
 st+=r"""
**An actual chamber triple, higher angular tests, and a finite physical obstruction.** Prove the further version in the final chamber chapters. Use the isolation and triple in (CY1), **replacing** the preceding initial receiver and two-level cluster throughout this further construction. Use the updated $b$ of (CY2) for this version. Keep the sharp budget statements, the prescribed fixed complex prefix and moving real circles of bounded mass, the nonparallel (CR1) construction through any fixed $N\ge3$, and strict mismatch. Given a separate fixed integer $L\ge1$, at the same physical geometry require an invertible low coefficient map (constant and first harmonics) of the complete chamber eigenspace and zero angular detector entries of that space at orders 2 through $L$. Thus each of the two real exterior phases agrees in all its leading transverse angular moments through mode $L$ with a chamber eigenfunction, in the sense of (CM2), and the two chamber vectors are independent. Show that the constant-normalized chamber column can also be made to have a fixed sufficiently small nonzero cosine coefficient at order $L+1$ while the other entries there vanish. This gives a physical failure independent of the separate plate test. All finite orders and the mass bound are fixed before compact-family assertions. Prove also (ME2) under its indicated assumptions. There is no claim of full data matching or of any terminal CB theorem.
"""
 pr+=r"""
For the triple version the cylinder length is local to **sp16-cylinder** and the angular order $L$ is local to the subsequent chapters. The angular label $L$ is unrelated to the far distances of the illumination proof. We use a mass-orthonormal frame for the spectral matrix, and the weak low-moment normalization only for the angular entries, changing frame by the invertible matrix of the first three Fourier coordinates. Equivalently in the latter frame one must use energy minus mass, not energy minus the identity. The order and labelling of the chamber requirements are in **room-rank**.
"""
 for n in ('sp16-cylinder','cost20-room','room-rank','room-return','room-readout'):
  s=sp(n) if n.startswith('sp') else (O.parent/'mt-cost-20261221'/(n+'.md')).read_text('utf8') if n.startswith('cost') else read(n)
  if n=='sp16-cylinder':s=s[:s.index('### Equivalent choice')]+s[s.index('## 5.'):]
  if n=='cost20-room':s=s.split('## 6. Green pairing')[0]
  pr+='\n**'+n+'**\n\n'+s
 return st,pr
def prepare(tag="review-rooms",early='review-ring'):
 st,pr=build(early)
 p='# theorem thm:physical_moving_circles_and_chamber_moments\n\n## statement\n'+st+'\n## proof\n'+pr
 stage(tag,"Physical joint realization including whole moving zero circles of finite mass, full sharp transverse real budget, arbitrary fixed global second-phase order, the exact room triple, arbitrary fixed angular matching and the first independent chamber failure. Standalone full proof with all the stated preliminary results. OPEN on general CB.",st,p.rstrip()+'\n')
if __name__=="__main__":prepare()
