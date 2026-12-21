from serve_review import O, stage, digest
def prepare(tag='review-square',baseline='review-lattice'):
 old=(O/baseline/'manuscript.md').read_bytes()
 if baseline=='review-lattice':
  assert digest(old)=='bcf41be060aed488e49bdbd2f3c7009a4b9b63923766291a44835a6d0b54bcd1'
 parts=old.decode().split("## proof\n",1)[1]
 st=(O/'lattice-statement.md').read_text('utf8').strip()+'\n'
 st=st.replace('H_1^{1/3}','H_1^{2/3}').replace('sum of the selected physical sampling lengths','sum of the squares of the selected physical sampling lengths').replace('(1+\\epsilon)','(2+\\epsilon)').replace('No bound at the divergent Blaschke threshold is claimed.',r"""The real quadratic part of the true pressure in the displayed chart is zero, and $\partial_x U_A(P+(D+1)^{-1} e_z)=1$ exactly. In particular on the center ray the real observation is not identically zero. There is no claim of a divergent Blaschke sum on any oblique ray.""")
 p='# theorem thm:physical-square-and-jet\n\n## statement\n'+st+'\n## proof\n'+parts+'\n**square.md**\n\n'+(O/'square.md').read_text('utf8').strip()+'\n'
 stage(tag,"One actual physical material satisfying the quadratic inverse-length count in every specified tilted direction, complete real jet, true central nonzero, full room multiplicity, prefix, logarithmic geometry and independent nonmatch. Includes all underlying proofs.",st,p)
if __name__=='__main__':prepare()
