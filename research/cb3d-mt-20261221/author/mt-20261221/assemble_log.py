"""Re-extract only the normal continuation, logarithmic law and the already written one-sided comparison. No modal theorem is assumed."""
from serve_review import stage,O
def prepare(tag='review-log'):
 old=O/'review-defect'
 s=(old/'manuscript.md').read_text('utf8').splitlines()
 def part(a,b):
  return '\n'.join(s[a-1:b]).strip()+'\n'
 st=(old/'statement.md').read_text('utf8').split('\n\nProve the necessary')[0]+r"""

Show that for a physical mirror match every nonempty open arc contains a nonempty open subarc on which the exposed graphs divided by $u^2$ have the bounded holomorphic continuation (NC1). Prove (ND1) there for each nonidentical difference of two such profiles or one profile and an analytic germ with the same zero tangent. Prove the physical far-field inequality and the geometric properties for (ND2) and the specific modification with slower buried side in the last section. Include the comparison with the explicit two-sided bound (G1) in this text. This does not assert disjointness from every previous exclusion, or any general CB decision.
"""
 pr=part(11,47)+'\n'+part(194,201)+'\n'+part(208,231)
 pr+=r"""
# Closing the parabolic case

Here (PC1) simply refers to the smooth orthogonal circular graph in the statement. At the least transverse degree $j$ on an open arc lower terms vanish as functions of the angle. Thus in the equation
$$
 \partial_x^2+\partial_t^2+(b+t)^{-1}\partial_t+
      (b+t)^{-2}\partial_\theta^2+1,\qquad t=\rho-b,
$$
only the first two terms contribute at degree $j-2$. In $(u,a)$ these give the ordinary planar Laplacian. The zero trace on $a=H=O(u^2)$ makes the leading harmonic polynomial vanish on $a=0$. This proves its indicated form, including at $j=1$ by linearity.
"""
 pr+='\n'+part(480,489)+'\n'+part(528,551)
 pr+=r"""
This applies to a difference of the indicated graphs by first using a common smaller disk. For an analytic comparison graph with vanishing constant and linear term its quotient by $u^2$ is bounded there as well. Write $H_{\rm par}$ for the graph through zero of $\rho^2=b^2+2bx$ in these coordinates, called (PA1) below. It exists by the implicit function theorem and has vanishing constant and linear term. In the radial graph, squaring $R=b+Rv=b+x$ and subtracting $x^2$ gives exactly this equation near the seam when $R=b/(1-v)$.
"""
 pr+='\n'+part(560,len(s))
 pr+=r"""
## Range of the two-sided estimate

For one wall at a seam point, take its graph $h$ over its own tangent plane with height into its own fluid. Write (G1) here for the existence of $C,r>0$ such that simultaneously for $m\ge1$ and $|Y|<r$ one has
$$
       |h(Y)-T_{m-1}h(Y)|\le C^{m+1}m!\log^m(e+m)|Y|^m.
$$
This comparison concerns the bound itself and uses no implication from any historical theorem. The reference for the reflected material is the reflected analytic germ.
"""
 t=(O/'normal-scope.md').read_text('utf8')
 pr+='\n'+t[t.index('For (ND2), either wall'):t.index('Neither the concrete')].strip()+'\n\n'+t[t.index('## Keeping the positive'):]
 p='# theorem thm:actual_normal_graph_logarithmic_law\n\n## statement\n'+st+'\n## proof\n'+pr
 stage(tag,'Exposed normal extension on a subarc, logarithmic law, explicit radial countertests to matching including the asymmetric regularity test. No general uniqueness assertion.',st,p.rstrip()+'\n')
if __name__=='__main__':prepare()
