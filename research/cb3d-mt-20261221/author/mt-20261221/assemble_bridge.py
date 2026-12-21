from assemble_pencil import build as pencil
from assemble_arc import O,read,material,stage,digest,sp,lemma,cost
from assemble_circle import edge
def build(early="review-ring"):
 st,pr=pencil(early)
 st+=r"""
**Simultaneous whole-circle second physical quadrature.** Prove the further variant (BR1) for any prescribed finite integer $k\ge1$ (an order, with frequency still one). Use (PC11), replacing the optional tests at finite sets by (BR1). Keep all the original sharp-budget claims, fixed prefix, strict mismatch, exact room doublet, volume and visibility and phase-one physical real jet constraints, with the original pressure tests included. The real mirror jet is symmetric to **every** order at **every** circle point. At the same time the other actual quadrature has symmetric jets to order $k+1$ at **every** circle point, and the true difference $\Im U-\epsilon\Re U$ has a strictly positive pressure coefficient at degree $k+1$. Fix this order before any compact-family assertion. Neither simultaneous all-order symmetry of both phases nor critical regularity is asserted for this variant.
"""
 pr+='\nIn the following chapters (RG10) is used with the change (PC11) at the same analytic receiver. References to the full doublet and the finite controls are to the proofs included above. The low-jet number M of the additional construction can always be taken larger than k+1. Local dummy variables and the label k in (BR1)–(BR17) are independent of earlier uses.\n'
 for n in ['bridge-seam','bridge-root','bridge-field','edge-phase-symbol','bridge-return']:
  s=edge(n) if n.startswith('edge-') else read(n)
  if n=='edge-phase-symbol':s=s.replace('from (RG10),','from (RG10) with (PC11),').replace('For any fixed integer $M\\ge0$','For any fixed integer $M\\ge k+1$')
  pr+='\n**'+n+'**\n\n'+s
 return st,pr
def prepare(tag="review-bridge",early='review-ring'):
 st,pr=build(early)
 p='# theorem thm:physical_second_phase_closed_seam_sharp_budget\n\n## statement\n'+st+'\n## proof\n'+pr
 stage(tag,"Full proof from the original physical plane. Sharp simultaneous whole-circle all-real jet budget and arbitrary full-circle finite order for the second physical quadrature. Includes periodic obstruction, formal passage, high-mode elliptic control, two actual exterior components, arbitrary budgets and failures.",st,p.rstrip()+'\n')
if __name__=="__main__":prepare()
