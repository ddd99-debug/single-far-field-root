from serve_review import O, stage, digest
def prepare(tag='review-joint'):
 old=(O/'review-square/manuscript.md').read_bytes()
 assert digest(old)=='b6dd647c21536b71436b22b2f21ed50d79ac62e46364d724ecd75ea3c4bb253b'
 parts=old.decode().split("## proof\n",1)[1]
 def txt(n):return (O/n).read_text('utf8')
 c=O.parent/'mt-cost-20261221'
 for f,sha in [('cost6-joint.md','8ff456e7efc99b04ee6f35703029bc7678e52c3e071301187450af4ba7ec91be'),('cost6-singular.md','5626eab84bef35b1af5af7f83cb89416e66fd70c7995cbca8adfc395d12aee12')]:
  assert digest((c/f).read_bytes())==sha
 z=txt("arbitrary-statement.md")
 st=z[:z.index('There are fixed')]+txt("joint-extension.md")+'\n'+z[z.index('The walls of'):z.index(' For each $m$, **')]+z[z.index(' At an exposed'):z.index('The reverse implication')]+txt("joint-end.md")
 if not (O/'joint-statement.md').exists():(O/'joint-statement.md').write_bytes(st.encode())
 assert txt("joint-statement.md")==st
 intro="""First we give the full physical and analytic preliminaries, through square.md. These include preliminary constructions on their own materials. The final material uses the replacement node list in cost6-joint and joint-close and the finite arc prescription in the excerpt from arbitrary.md, with no exact target at the central point on that arc. In the arc excerpt (U1) means convergence of the separate critical sum, and the angles and associated exponents are as in the statement. In the final list a large integer M is the parameter M_0 in the statement, distinct from reflection. Equation numbers are local to the named chapters. In particular J11 through J14 in joint-close have separate meanings from J11 through J14 in cost6-singular. We supply tracks sections 1 and 2 for the half-plane and sector bounds at the end. The proof of the general obstruction uses these and the physical equivalence only, without any receiver assumptions. All constructions use the one specified incident wave.\n"""
 a,z=txt('arbitrary.md'),txt('tracks.md')
 e=[('arbitrary.md §1',a[a.index("## 1."):a.index("## 2.")]),('cost6-joint.md',(c/'cost6-joint.md').read_text('utf8')),('joint-close.md',txt('joint-close.md')),('tracks.md §§1–2',z[:z.index('## 3.')]),('cone.md',txt('cone.md')),('cost6-singular.md',(c/'cost6-singular.md').read_text('utf8'))]
 p='# theorem thm:simultaneous-critical-mass\n\n## statement\n'+st+'\n## proof\n'+intro+parts+''.join('\n\n**'+name+'**\n\n'+piece.strip() for name,piece in e)+'\n'
 stage(tag,'One physical pure-plane exterior realizes paired zeros with uniform positive angular critical mass, genuine spectral doublet, freely delayed second-phase obstruction, and optimal interior exponential decay. Universal cost on all angular coefficients and cone lower bound. Complete standalone theorem.',st,p)
if __name__=='__main__':prepare()
