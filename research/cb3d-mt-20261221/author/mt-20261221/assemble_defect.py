from assemble_arc import O,read,material,stage,digest,sp,lemma,cost
def prepare(tag='review-defect'):
 st,pr=material('review-normal')
 st+=r"""
Prove also the final chapter on (ND1) and the analytic-sided example (ND2). In particular for (ND2) and its indicated variants prove genuine physical inequality of the two complete far fields even without using rotational continuation or the chamber spectrum. The assertion about no rotation patch and the stated polar size concern the concrete example. There is no assertion about disjointness from all earlier exclusions.
"""
 pr+='\n**normal-defect**\n\n'+read('normal-defect')
 p='# theorem thm:actual_plane_parabola_and_logarithmic_obstruction\n\n## statement\n'+st+'\n## proof\n'+pr
 stage(tag,"Complete physical chain from mirror equality to a normal half-plane, parabolic all-order obstruction, exact logarithmic mean law and nonrotational analytic-sided exclusions. No general uniqueness assertion.",st,p.rstrip()+'\n')
if __name__=='__main__':prepare()
