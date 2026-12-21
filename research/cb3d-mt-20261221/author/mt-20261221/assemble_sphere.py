from serve_review import O,stage
S=O.parent/'mt-spectrum-20261221'
E=O.parent/'mt-edge-20261221'
def read(name):
 f=(S if name.startswith('sp5-') else E if name.startswith('edge-') else O)/(name+'.md')
 z=f.read_text('utf8')
 if name=='edge-ray-reflection':z=z[z.index('## 1.'):z.index('## 2.')]
 return '\n\n# Chapter '+name+'\n\n'+z.strip()+'\n'
def prepare(tag='review-sphere'):
 st=(O/'sphere-statement.md').read_text('utf8')
 p='# theorem thm:mt-sphere\n\n## statement\n'+st+'\n## proof\n'
 p+='Chapter references are internal. In the first chapter only the local sphere formula with zero source on a short angular and radial patch is needed. Its k denotes the positive model frequency, with K there a Volterra kernel. Each later chapter uses K for the model frequency and has local formula labels. The local solutions in the last chapter are analytic-germ tests only.\n'
 p+=''.join(read(n) for n in ('edge-ray-reflection','sp5-circle','sphere-arc','sphere-close','sp5-local'))
 stage(tag,'Single exposed transverse spherical patch, other equal-radius sphere to infinite order and prescribed off-axis plane. Continuation, spectrum, physical exclusion and analytic local countertests',st,p)
