from serve_review import O,stage,digest
from assemble_direct import read,material
def cost(names):
 chunks=[]
 for name in names.split():
  p=O.parent/'mt-cost-20261221'/(name+'.md')
  print(name,digest(p.read_bytes()))
  chunks.append('\n**'+name+'**\n\n'+p.read_text("utf8"))
 return '\n'.join(chunks)
def prepare(tag="review-seam",prev="review-djoint",turn=True):
 st0,pr=material(prev)
 st=st0.split('**The sharp physical threshold.**')[0]+r"""
Prove the following simultaneous **whole closed seam** construction and its independent disproof of matching. There are fixed $b,D>0$ such that for each finite prefix length $N$ and $\lambda>1$ a single legal material has all of these properties, in the coordinates of (D1) in cost10-zone, with the scaled variables there distinguished from the physical ones.

* $A,MA$ have positive symmetric difference in volume, common exterior connected, exactly one complete smooth transverse closed seam through $P$ with orthogonal tangent planes there and along the whole seam. The room $MA\setminus\overline A$ is connected with eigenvalue one of multiplicity exactly two in its full real Dirichlet space. The exposed open side $x>0$ of the true wall is analytic without a planar open piece.
* The real part of the physical pressure $\partial_\nu U$ is zero **on the whole seam** with transverse derivative in the wall coordinate $U_{\rm coord}$ positive, greater than $1/2$. The imaginary pressure is zero at $P$. The wall has $\mathcal R_\lambda$ there with quadratic Taylor term $c_2u^2$, $c_2>0$. All the real mirror rows $\partial_t^i\partial_s^j\partial_x\Re U(P)$ vanish.
* Every prescribed pair up through $N$ has both complex readings $\partial_x U(X_j^v)$ exactly zero. The following additional infinite list gives real zeros at both endpoints, with no further omissions.
""" +st0[st0.index('Fix $0<\\mu'):st0.index('The independent nonzero readings')]+r"""
Here the scales are the ones selected in the whole seam construction, with $\kappa=\delta r$, and $M_0$ sufficiently large. The readings are at actual visible points on an interior cone.
* The far fields are nevertheless **different**. Prove in particular the independent four-point obstruction for the selected chamber cluster. The construction has no prescribed strict lower bound on the real outer arc and does not require the imaginary pressure to vanish at other points of the seam.
"""
 follow=r"""
**Whole closed seam and joint list.** The preceding auxiliary constructions provide lemmas and conventions. The following chapters replace the low step, geometry and closure as indicated. Use the direct-joint linear return (D26)–(D27) in the last high step. Filenames denote chapters and equation numbers are scoped by their chapters, in particular (D1) now denotes the geometry.
"""
 pr+=follow+cost("cost10-zone cost10-light cost10-low cost10-pay cost10-sign")+r"""
**Application of the strong return.** On the fixed straight part at $P$ the transverse pressure, trace and analytic decompositions of cost10-pay §4 give exactly the input of (D24) with $D_3\le C'_B\delta^{3/2}$ and $C_E$ for the antisymmetric input bounded by $C\delta$ on the fixed smaller ball. Apply (D26), using direct-joint and its pole tests, to get (G3) with the constant of this return, uniform as $r,\delta$ decrease. This uses the same space and the same (H20), so none of the estimates on $V_x$ or the closed seam change. Choose $M$ for this enlarged constant before $\delta,r$. At fixed scales the list and its Hilbert subspace are fixed. Strong convergence for analytic inputs required in cost10-pay §5 follows from (D26) applied to differences on the smaller common complex ball, where the convergence follows from normal families and real convergence. Increase $M_0$ if necessary for visibility and to separate the prefix as in (Z1). Then (D27) at the fixed point proves all the claimed additional readings. The material is a single output of that fixed point, with the four-point sign conclusion of cost10-sign. In particular the extension has not adjusted the phase or any geometric scale as a function of the number of rows.
"""
 if turn:
  st+=r"""
Independently, on **other** single materials with the same finite prefix, right-angle full seam and chamber doublet, one can achieve zero **complex** pressure on the entire closed seam. Prove also the winding variation (TW1) and the obstruction (TW3) below. No infinite sample list, real Taylor jet or analytic open side is required for this separate two-phase conclusion.
"""+read('turning-seam').split('## 1. Claim and order of choice')[1].split('## 2. Local coordinates only')[0]
  pr+='\n\n**Separate complex pressure constructions.**\n'+cost('cost11-profile cost11-field cost11-real')+'\n\n'+read('turning-seam')
 p='# theorem thm:closed-seam-physical-pressure\n\n## statement\n'+st+'\n## proof\n'+pr
 stage(tag,'Closed seam one real pressure, jointly weighted infinite schedule, analytic exposed open side, sharp one-point weight and doublet with independent four-point sign failure.'+(' Separate full complex zero pressure seam with prescribed winding and independent quadratic failure.' if turn else '')+' Full chain.',st,p.rstrip()+'\n')
if __name__=='__main__':prepare()
