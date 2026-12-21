from serve_review import O,stage,digest
from assemble_couple import base
def prepare(tag="review-material"):
 a=(O.parent/'mt-edge-20261221/edge-plane-material.md').read_bytes()
 assert digest(a)=='9266f3e1bb1bd8da814b9118b91426cb2be311964271a2c6cc2cf38137782b0c'
 a=a.decode()
 st=(O/'couple-statement.md').read_text('utf8').split('For $j=')[0]+a.split("## 1. Statement")[1].split('Thus (A1)')[0].strip()+'\n'
 st+="""
The comparisons to exclusions are just context. Verify the construction and the stated physical properties through the two independent nonzero readings. No conclusions of the referenced separate balance or ratio papers need to be assumed or proved to establish this existence assertion. It does not give equality or general uniqueness.
"""
 front=base().replace('§3 of coupled.md','§2 of edge-plane-material.md')
 p='# theorem thm:physical-plane-ratio-example\n\n## statement\n'+st+'\n## proof\n'
 p+="The initial chapters provide the physical proof of the finite receiver and the precise input denoted by base() below. Earlier angular and geometrical calculations correspond to the indicated preliminary receivers. The final shape and the physical induction are specified in the last chapter. The references to a separate two-phase approach or other exclusions are for scope comparison only.\n"+front+"\n**edge-plane-material.md**\n\n"+a.strip()+'\n'
 stage(tag,'One physical pressure and complete real mirror jet with the relative wall offset tending to minus one, two-sided oscillation, genuine isolated double level and sparse exact blocks. Existence only. Includes full actual finite receiver proofs.',st,p)
if __name__=='__main__':prepare()
