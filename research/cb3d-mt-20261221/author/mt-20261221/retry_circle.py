from assemble_circle import build,stage
def prepare(tag='review-circle-02'):
 st,pr=build()
 st=st.replace('There exist $b,D>0$ as above',r'Use the circle $\Gamma=\{x=0,z+iy=b e^{i\theta}\}$, and use arclength in the wall perpendicular to this circle. There exist $b,D>0$ as above')
 pr+=r"""
For strict index order one may take one added pair per successive four-order step, including the previous maximum among the new lower bounds. No assertion of order within an optional simultaneous group is needed. All statements about dephased fields are local to the tube where $\rho>0$. Analyticity off the circle concerns the actual material wall, not an extension of dephasing to either pole.
"""
 p='# theorem thm:physical_complex_closed_seam_all_orders\n\n## statement\n'+st+'\n## proof\n'+pr
 stage(tag,"Whole chain for the true plane-wave material. All complex jets at every point on an entire closed seam, zero pressure, winding derivative, exact full doublet, analytic open sides, exact sparse complex endpoint pairs, strict mismatch. Includes arc, pulse, resonance and closure.",st,p.rstrip()+'\n')
