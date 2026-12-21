from assemble_arc import O,read,material,stage,digest,sp,lemma,cost
from assemble_circle import edge
def build():
 st=material("review-airy")[0].split("**Finite order")[0]+r"""
**Sharp regularity budget for the true real projection on an entire closed crossing circle.**
Let $\Gamma=\{x=0,\rho=b\}$ with $\rho=\sqrt{y^2+z^2}$, $z+iy=\rho e^{i\theta}$. In the rest of this statement set $t=\rho-b$, $a=(t-x)/\sqrt2$, $u=(t+x)/\sqrt2$. Assume the real wall is $a=H(u,\theta)$ on a tube around the entire circle, $H=H_u=0$ at $u=0$, the fluid above it, and the positive opening at $P$ in the unbounded common exterior. Require
$$
         \partial_t^j\partial_x\Re(\eta U)(0,0,\theta)=0
                              \quad(j\ge0,\ \text{every }\theta)
$$
for one fixed unit phase, in $(x,t,\theta)$ variables. Use the averaged costs $C_l^{\rm av}$ of (TC1),(TC10), and $C_l^{\rm circ}$ of (EB7)–(EB8) and their definitions, on fixed small intervals and disks.

Prove (TR4) and (TC11), in particular that **divergence** of
$\sum_{j\ge1}1/(j(C_{2^j}^{\rm av})^2)$ forces equality of the two complete complex far fields. Prove also the sufficient condition (TC2), its consequence (TC3), and the geometric comparison of (TC14). The latter has no assumption about the field rows. For positive arbitrary budgets $B_l$, $l\ge2$, define $I_N$ by (EB1). Prove the following sharpness.

* $I_\infty<\infty$ if and only if some legal material as above with unequal mirror far fields has $C_l^{\rm av}=O(B_l)$. In that case a **single** such material exists with $C_l^{\rm circ}=o(B_l)$ and (RG16) for all $\lambda>1$, with the following additional features.
* In the construction $b,D$ can be fixed first. Given any finite prefix length, the single material uses phase one, has $\partial_x U=0$ as complex equalities at both endpoints for every pair of the prefix, and the schedule points are visible. The complete walls meet just on the orthogonal circle, with positive symmetric difference volume and connected common exterior. The room $MA\setminus\overline A$ is connected and has the exact isolated Dirichlet eigenvalue one of full real multiplicity two. The true pressure has zero real part along the circle, with transverse arclength derivative of its real part one. At $P$ the complex pressure is zero and its linear term is $(1+i\epsilon)u$ for some $\epsilon>0$. At an exposed reflected-wall point $|U|>1/2$.
* Fix that prefix. There is a common smoothly precompact family of such examples, with legal limits, the additional features above and common disks, for which both choices $C_l=C_l^{\rm av}$ and $C_l=C_l^{\rm circ}$ satisfy
$$
   \inf_A \sup_{2\le l\le N} C_l(A)/B_l\asymp\sqrt{I_N}
$$
uniformly in the finite budget and $N\ge2$. Here the tail infimum defining $I_N$ stops at $N$.

The examples necessarily fail (TC2). There is no equality example or general uniqueness result. The construction does not prescribe the imaginary jet all around the circle.
"""
 pr=lemma().replace("The local comparison and its finite-order prescription are specified in the Airy chapters below.","The local comparison in this proof is (RG10) below.")
 pr+="""
**Reading conventions.** The preliminary material is used for the ordinary central geometry, separated source and plate lemmas only. The finite-order Airy construction is not used. The analytic comparison in (RG10) is real and uses angular frequency zero. The two-domain solution is an auxiliary equation up to (RG21). Each chapter uses local numbering. In particular ED uses minus the operator RG1, the letter T there denotes the outer radius, and its frequency is one. All estimates for an isolated material have the required finite priors by smoothness, compactness and interior accessibility. All uniform claims over the constructed family are for the same fixed finite prefix.
"""
 for n in ['sp16-transverse','sp16-transverse-cost','edge-dual-odd','ring-low','ring-wall','ring-pure','cost16-plate','ring-density','edge-dual-budget','ring-close']:
  if n.startswith('cost'):
   pr+=cost(n)
   continue
  s=edge(n) if n.startswith('edge-') else sp(n) if n.startswith('sp') else read(n)
  s=s.replace('Use the true physical coordinates of **arc-design** before any displacement','Use the true physical coordinates of the statement').replace('All complex mirror jets in **circle-return** imply (TR1).','Full complex reflection symmetry of the jets implies (TR1).').replace('This is (AC4) of **sp12-center-v2** with the corresponding frame. ','')
  print(n,digest(s.encode())[:10],len(s))
  pr+='\n**'+n+'**\n\n'+s
 return st,pr
def prepare(tag="review-ring"):
 st,pr=build()
 p='# theorem thm:physical_real_jets_closed_seam_sharp\n\n## statement\n'+st+'\n## proof\n'+pr
 stage(tag,"Sharp full-circle averaged transverse criterion, sparse degrees, all real mirror jets on a single pure-plane legal material, exact full doublet, prescribed finite complex prefix, common compact family with optimal budgets. Physical realizations fail open equality.",st,p.rstrip()+'\n')
if __name__=="__main__":prepare()
