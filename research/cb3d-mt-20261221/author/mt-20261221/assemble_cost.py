from assemble_arc import O,read,material,stage,digest,sp,lemma,cost
def prepare(tag="review-cost"):
 intro=read("ring-low").split("By (RG1) this is exactly")[0]
 s=sp("sp16-ring-critical")
 st=r"""Use the following precise local source representation. This is an obstruction for a particular critical interpolation algorithm. It is not a conclusion about arbitrary physical materials.

"""+intro+r"""
In the estimate to be proved replace the indicated weight exponent by the full range $0\le\lambda\le2$. Use $R_1<b/2$. For a given homogeneous input, (RG8) on odd tests means the moments of the source response at the center cancel those of the input. For each meridional Fourier number, the best constant in the **odd version of (RG4)** means the best $C$ in $\|Y_D\|_{C^1(d=R)}\le C\|w_\lambda Y_D\|_{L^2(\mathcal H_r)}$ on the indicated odd test span, at fixed radii. Here both derivatives are included on the left. There is no assumed upper bound. Use only the odd rows.

"""+s.split("## 2.")[0]+r"""
Prove (RQ2), (RQ3), the residual estimate with (RQ4), the dual identity (RQ13), and the additional conclusions (RQ14)–(RQ17) of the manuscript under their indicated assumptions. In restrictions involving $b_0$ in a logarithm or denominator assume $b_0>0$. There is no claim that the odd input remains bounded below when a physical geometry is allowed to vary.
"""
 p='# theorem thm:cost_of_critical_circular_source_inverse\n\n## statement\n'+st+'\n## proof\n'+s
 stage(tag,"Truncated and all-order critical circular source costs. Odd homogeneous input estimate with residuals, fixed-frequency dual divergence and layer mass. This tests one representation only.",st,p.rstrip()+'\n')
if __name__=='__main__':prepare()
