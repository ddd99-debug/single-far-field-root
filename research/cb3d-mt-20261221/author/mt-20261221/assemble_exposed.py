from serve_review import O,stage,digest
def material(prev="review-sharp"):
 st=(O/prev/"statement.md").read_text("utf8")
 proof=(O/prev/"manuscript.md").read_text("utf8").split("## proof\n",1)[1]
 return st,proof
def append9():
 pieces=['\n\n**Global change of the finite construction.**\n\nKeep the target and arc margins. In the following chapters we also require analyticity of the entire exposed open side. They use the same estimates proved above with the listed changes in input, central pressure and the return map. All necessary antecedents are supplied in this manuscript. References to filenames indicate the corresponding chapters. The optional replacement in the last section is an interface for subsequent work.\n']
 for n,h in [('cost9-start','f0e7a70ffee2'),('cost9-ring','ee3716b7d0c5'),('cost9-close','028551246d0d')]:
  p=O.parent/'mt-cost-20261221'/(n+'.md')
  assert digest(p.read_bytes()).startswith(h)
  pieces.append('\n**'+n+'**\n\n'+p.read_text("utf8"))
 return ''.join(pieces)
def prepare(tag="review-exposed",prev="review-sharp"):
 st,pr=material(prev)
 st=st.split('Also prove the endpoint failure')[0].strip()+'\n\nIn the above converse construction require in addition that the entire connected open exposed side of the actual wall with $x>0$ be real analytic and contain no planar open patch. Preserve all the stated conclusions including the complex finite prefix and the strict outer arc. Analyticity at the seam is not required. The statement is about the family specified in the final three chapters.\n'
 p='# theorem thm:exposed-real-plane-logarithm\n\n## statement\n'+st+'\n## proof\n'+pr+append9()
 stage(tag,'One true physical body, full analytic open exposed side with no planar open patch, optimal logarithmic exponent of the pointwise real mirror criterion, doublet and prefix. Full standalone chain.',st,p.rstrip()+'\n')
if __name__=='__main__':prepare()
