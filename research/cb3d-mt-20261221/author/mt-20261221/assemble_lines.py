from pathlib import Path
from serve_review import O,stage
S=O.parent/'mt-spectrum-20261221'
C=O.parent/'mt-cost-20261221'
def read(name):
 f=(S if name.startswith('sp') else C if name.startswith('cost') else O)/(name+'.md')
 z=f.read_text('utf8')
 if name=='cost2-normal':z=z[z.index('## 3.'):z.index('## 4.')]
 if name=='cost3-controls':z=z[z.index('## 2.'):]
 return '\n\n# Chapter '+name+'\n\n'+z.strip()+'\n'
def prepare(tag='review-lines'):
 st=(O/'lines-statement.md').read_text('utf8')
 p='# theorem thm:mt-lines\n\n## statement\n'+st+'\n## proof\n'
 p+='The core claim is the theorem in the statement, with the finite low spherical-harmonic compatibility table of cost3-many. Local chapter references and labels are internal. The cost2-normal subsection is its local zero-wall lemma only, and cost3-controls is excerpted for the finite-dimensional argument only. The fixed-domain proof cited in the fold chapter is also included in lines-base section 3.\n'
 p+=''.join(read(n) for n in ('lines-base','cost2-normal','cost3-annuli','cost3-cokernel','cost3-controls','cost3-many','sp3-fold','sp3-symbol','sp3-cross','sp3-inverse','lines-close'))
 stage(tag,'Simultaneous whole-line complex readings, low harmonic dependencies, actual nonlinear inversion and factorial loss, exterior vertex',st,p)
