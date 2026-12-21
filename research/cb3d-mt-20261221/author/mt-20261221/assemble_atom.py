from serve_review import O,stage,digest
from assemble_direct import read,material
from assemble_budget import component
def prepare(tag='review-atom',prev='review-budget'):
 st0,pr=material(prev)
 a=component('sp12-center-v2','f623ba7018a69ac0')
 b=component('sp12-critical-v2','68e882666959c01b')
 st=st0+r"""
**Sharp angular addition to the joint-list result.** Use the physical local right-angle geometry and any fixed phase satisfying (BG2) with unequal far fields. Put $f(\theta,\tau)=\partial_x\Re(\eta U_A)(P+\tau(\cos\theta\,e_t+\sin\theta\,e_s))$, where the notation at complex arguments denotes analytic continuation of the real reading. Use a sufficiently large fixed $D_1$ as in (AC1). Write $b(g)$ for the coefficient of $\Re z$ in the nonnegative harmonic remainder of $\log(M/|g(z)|)$ after accounting for the zeros in the right half-plane, as defined in (AC5), with $b(0)=+\infty$. Let
$$
 h^{[k]}(w)=\left.\frac{\partial_\theta^k}{k!}
             f(\theta,(D_1+\sqrt{w})^{-1})\right|_{\theta=0},
    \qquad b_k=b(h^{[k]}),\qquad b_*=\inf_k b_k.
$$
For any chosen zeros counted up to their multiplicity in the actual scheduled intervals of the respective directions (at most one count for a simple endpoint), let $W_m^\#=\sum_j k_{mj}j^{-\alpha_m/3}$ with $k_{mj}$ the chosen number of zeros in the $j$th interval. Show $2^{1/3}\limsup_m W_m^\#\le b_*$, including the full accounting (AC7), (AC10), logarithmic-scale zero law and strict finite-center bound (AC20). These are claims at nonmatch and require no imposed arc reading for a single fixed material.

For the **joint-list** alternative in the preceding existence result show that one may choose the common scales and the physical return so as to impose the following additional equality on that same material.
"""+b.split("## 1. Statement and normalization")[1].split("We recall the schedule")[0].strip()+r"""
The extra equality is not required for the arbitrary-tail alternative. The cost norms and the construction retain their respective quantifiers. No assertion of a nontrivial matched pair or general uniqueness is made.
"""
 p='# theorem thm:sharp-atom-physical-budget\n\n## statement\n'+st+'\n## proof\n'+pr+'\n\n**Exact angular contribution at infinity.** These chapters use the preceding lemmas and replace the high-order joint interpolator in the last existence conclusion. Formula labels are local to chapters.\n\n**sp12-center-v2**\n\n'+a+'\n\n**sp12-critical-v2**\n\n'+b
 stage(tag,'All-order sharp cost, exact angular atom accounting including logarithmic-scale complex zeros and saturation on actual physical unequal materials of the joint schedule with all the other physical constraints. Whole chain.',st,p.rstrip()+'\n')
if __name__=='__main__':prepare()
