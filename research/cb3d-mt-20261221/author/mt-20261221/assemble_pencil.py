from assemble_arc import O,read,material,stage,digest,sp,lemma,cost
def amend(pr):
 pr=pr.replace("The examples below have increasing accuracy indices.",r"""All later examples have increasing accuracy indices. For the general assertion one can and does first replace $N_i$ by $\inf_{h\ge i}N_h$. This keeps $N_0$, the lower growth bound and the cap inequalities. It also keeps $K$ since the denominator in (TR3) increases and the new indices do not exceed the old ones.""")
 pr=pr.replace('In the Airy chapters $N$ denotes the top transverse pressure derivative, regardless of the number of sampled pairs. The pressure $P(U)$ in (AR6) belongs to the comparison field, and the true pressure will be matched to it through the specified finite order.','')
 return pr
def build(early="review-ring"):
 st,pr=material(early)
 st+=r"""
**Local periodic obstruction and its removal.** Under the same smooth complete exposed crossing-circle geometry but without presupposing any symmetric field jets, prove the necessary dimension (PC3) of the periodic equations (PC2) for full mirror far-field equality. Include general smooth angular dependence in the wall. Prove (PC9), the strict physical exclusion (PC10), and the two-parameter generic obstruction in §1 of Physical consequences. For some $b^2>23/4$ the preceding sharp real constructions using (RG10) have exactly one actual real phase line with full symmetric jets on the whole circle. They lie in the strict exclusion.

Prove also that the same sharp-budget assertions for other actual materials hold with the comparison (PC11) instead. On these actual graphs an arbitrary smooth second leading function at degree two has a unique **formal** symmetric lift to all orders. For any fixed finite list as in §2 of Removing the fifth-order obstruction, with the three original pressure entries included, the corresponding pressure tests of that lift with $p_2=\epsilon\sqrt b\cos\theta/2$ and sufficiently small positive $\epsilon$ can be attained as **actual** imaginary pressure tests along with all the other claimed properties for the real construction. The fixed finite list and fixed observation prefix precede the compact-family assertion. There is no claim of a physical full second phase to all orders for this new construction.
"""
 pr=amend(pr)+r"""
The above proof supplies the constructions and budget estimates before any restriction using a second phase. In the periodic chapters $d$ in (PC1) and following is a wall coefficient, distinct from transverse distance in the preceding chapters. In particular $u+ia$ is the initial complex transverse coordinate. For the unperturbed real construction one uses (RG10), and for the additional realization only, (PC11). The proof of boundary nonflatness used in the next chapter is included here first.

## Boundary nonflatness
"""+cost('cost2-normal').split('## 3.')[1].split('## 4.')[0]
 for n in ('ring-pencil','pencil-ring','pencil-bypass'):pr+='\n**'+n+'**\n\n'+read(n)
 return st,pr
def prepare(tag="review-pencil",early='review-ring'):
 st,pr=build(early)
 p='# theorem thm:periodic_local_separation_and_physical_passage\n\n## statement\n'+st+'\n## proof\n'+pr
 stage(tag,"Periodic compatibility pencil for the full phase space. Physical fifth-order exclusion, sharp full-circle real constructions both inside and outside the strict obstruction, formal lifting and actual extra finite tests. Entire chain.",st,p.rstrip()+'\n')
if __name__=="__main__":prepare()
