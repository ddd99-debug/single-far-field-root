from serve_review import O, stage, digest
from pathlib import Path
def prepare(tag="review-power"):
 old=(O/'review-sparse-02/manuscript.md').read_bytes()
 assert digest(old)=='322f7ddb4fad3cfe88dd03ab6eac6ae28c0e3dbf29dfd94cd20ff8da3340bd7f'
 parts=old.decode().split("## proof\n",1)[1]
 front,ind=parts.split("## The actual shape derivative and its scale")
 front=front.split('**tail.md**')[0]+'\n**illumination.md**\n'+front.split('**illumination.md**')[1]
 front=front.split('## Statement of the intermediate result')[0]+'\n## The independent rows in three dimensions\n'+front.split('## The independent rows in three dimensions')[1]
 front=front.replace("and the finite-block bound","").replace('The induction step applies also','The induction step applies also')
 front=front.replace("The differentiated exterior equation and boundary condition are derived in induction.md","The differentiated exterior equation and boundary condition are derived in edge-exact.md")
 front=front.replace('as shown in induction.md','as checked at the end')
 edge=(O.parent/'mt-edge-20261221/edge-exact.md').read_bytes()
 assert digest(edge)=='4be57231a87bb1039ca4d7ea9860d24815423df6824a492928ecd7500607004a'
 st=(O/'power-statement.md').read_text('utf8').strip()+'\n'
 p='# theorem thm:actual-power-control\n\n## statement\n'+st+'\n## proof\n'+front+'\n\n**edge-exact.md**\n\n'+edge.decode()+'\n'
 for name in ('probes','blocks'):
  p+='\n**'+name+'.md**\n\n'+(O/(name+'.md')).read_text("utf8").strip()+'\n'
 p+='\n'+ind[ind.index('In this proof (10) means'):ind.index('Neither the fixed-stage')]+'\nThe constants used to select the circle and the initial chart for $D$ belong to the central geometry before the finite prefix calibration. The uniform strict margin there persists under the later small perturbations. The preceding simultaneous construction is for the specified one physical experiment, and this proves the assertion.\n'
 stage(tag,"Power lower count on each direction, genuine jets of every order, quantitative wall regularity, double room eigenspace, nonmatch, continuous nonlinear inverse on growing clusters and simultaneous final calibration.",st,p)
if __name__=='__main__':prepare()
