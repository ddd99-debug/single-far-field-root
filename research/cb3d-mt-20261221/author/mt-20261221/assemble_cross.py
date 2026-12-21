from assemble_bridge import build as bridge
from assemble_arc import O,read,material,stage,digest,sp,lemma,cost
def build(early="review-ring"):
 st,pr=bridge(early)
 st+=r"""
**Nonparallel version on a further actual material.** In place of (BR1), prescribe the imaginary pressure of the formal lift with (CR1) for any fixed $N\ge3$ through degree $N$ on the *entire* circle, $\epsilon=1$ in (CR1). Prove the simultaneous version in §1 of Two nonproportional physical leading coefficients, including the failure test at or by the degree specified at the end. All the sharp-budget and other real claims remain in force. These are different constructions, each in the same one-plane physical problem. There is no claim of uniformity over $N$, of critical regularity with the all-real jet, or of a decision on general CB.
"""
 pr+=r"""
For the following nonparallel version the preceding chapters are used with the explicit changes in (CR1)–(CR2). The chapter **cost18-symbol** proves the whole additional symbol calculation including all needed Airy algebra. (AR4)–(AR5) and (AR9) are references to the local equation and Airy expansion rederived there. The rows (OS15) are taken on pulled-back conjugated fields in the fixed reference coordinates. The angular number and order letters of that chapter are local.
"""
 for n in ['cost18-symbol','cross-return']:
  s=cost(n) if n.startswith("cost") else read(n)
  pr+='\n**'+n+'**\n\n'+s
 return st,pr
def prepare(tag="review-cross",early='review-ring'):
 st,pr=build(early)
 p='# theorem thm:nonparallel_physical_second_phase_closed_seam_sharp_budget\n\n## statement\n'+st+'\n## proof\n'+pr
 stage(tag,"Full proof of simultaneous sharp full-circle real budgets and finite second quadrature on a true physical material. Includes revised chain monotonicity, periodic pencil, both parallel and nonparallel physical constructions, angular norm and symbols, strict mismatch. No terminal CB claim.",st,p.rstrip()+'\n')
if __name__=="__main__":prepare()
