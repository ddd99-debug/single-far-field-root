from serve_review import O,stage,digest
from assemble_direct import read,material,common
def prepare(tag='review-djoint',prev='review-exposed'):
 st,pr=material(prev)
 joint=read('direct-joint')
 s=joint.split('## 1. The exact schedule and its weight\n\n')[1].split('## 2. A weighted interpolator')[0]
 s=s.split('All statements hold')[0]+s[s.index('Writing $n_m'):s.index('In fact $j_')]
 s=s.replace('Writing $n_m','Writing $n_m')
 st=st.replace('in the final three chapters','in the three cost9 chapters')+"""
Additionally one can impose the following joint list, on the **same** physical body with the properties just stated. In this extra conclusion the material is obtained by replacing only the high-order return of the exposed-side construction, and the small scales $\\delta,r$ are those selected in that construction. Here $\\kappa=\\delta r>0$, in physical model coordinates $k=1$ throughout. The indices are selected without any further omissions.
"""+s+"""
For some sufficiently large fixed $M_0$ and the fixed small $\\kappa$, the selected indices are past the given finite prefix and every one has $\\Re\\partial_x U(X_{j_i}^v)=0$ for both $v=0,1$. Thus the squared physical distances have divergent sum on every direction, while the separate critical sums have the positive finite limit in (Z2). Unlike the complex conditions on the finite prefix, these simultaneous infinite endpoint conditions concern a fixed real component. The independent nonzero readings still hold. There is no general uniqueness or equal-field claim.
"""
 face=read("direct-face").replace('the uniform tests of (P20)–(P26) with their prescribed tail corrections','the modified tests in §4 of direct-joint satisfying (P20) with their prescribed corrections').replace('keeping as many directions as needed for the finite combination','keeping the full list')
 ret=read("direct-return").split('## 3. Fixed choice')[0]
 intro="""
**Strengthening with a positive limiting weight.**

Use the following chapters with $l=\\lambda$. The harmonic Green pole construction is given first in its basic form. Section 4 of direct-joint uses a stronger regularization at the same poles. Equations (D20)–(D27) below are applied with that strengthened test and the indicated list. $D$ used for an angular derivative operator is distinct from the positive scalar in the schedule. On each fixed material the physical coordinates of an endpoint relative to $P$ are $\\delta r e_i/\\rho_i$.
"""
 p='# theorem thm:sharp-log-positive-mass-physical\n\n## statement\n'+st+'\n## proof\n'+pr+intro+common()+'\n\n**direct-joint**\n\n'+joint+'\n\n'+face+'\n\n'+ret
 stage(tag,'Joint positive limiting angular mass, no omitted pairs, together with nearly critical sharp single-point Taylor remainder, entire real mirror jet, analytic exposed open side, isolated full doublet and strict independent checks, true plane. Full chain.',st,p.rstrip()+'\n')
if __name__=='__main__':prepare()
