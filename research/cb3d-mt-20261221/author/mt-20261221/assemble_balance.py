from serve_review import O,stage
C=O.parent/'mt-cost-20261221'
def read(name):
 f=(C if name.startswith('cost') else O)/(name+'.md')
 a=f.read_text('utf8')
 if name=='cost2-normal':a=a[a.index('## 3.'):a.index('## 6.')]
 return '\n\n# Chapter '+name+'\n\n'+a.strip()+'\n'
def prepare(tag='review-balance'):
 st=(O/'balance-statement.md').read_text('utf8')
 p='# theorem thm:mt-balance\n\n## statement\n'+st+'\n## proof\n'
 p+='The physical comparison is local to start. Chapter cost2-normal uses R to negate u, and its (3) means V=-V composed with R on a single initial component, which is supplied there as the input to its propagation and infinity argument. The two graph jets for this use both vanish by the present hypothesis; this is the only role of its reference to (1). Boundary finite order there applies without boundary analyticity. The sign lemma is included in full since its estimates are reused for the signed error. Formula labels are internal to chapters.\n'
 p+=''.join(read(n) for n in ('cost2-normal','signed','balance'))
 stage(tag,'Two-sided pressure-weighted sign moment laws at one true wall with formal real parity, exact angular estimates and curved sign lemma',st,p)
