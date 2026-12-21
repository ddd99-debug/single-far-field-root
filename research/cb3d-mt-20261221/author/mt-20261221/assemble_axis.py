from pathlib import Path
from serve_review import O,stage
S=O.parent/'mt-spectrum-20261221'
C=O.parent/'mt-cost-20261221'
E=O.parent/'mt-edge-20261221'
def read(name):
 f=(S if name.startswith('sp') else C if name.startswith('cost') else E if name.startswith("edge-") else O)/(name+'.md')
 z=f.read_text('utf8')
 if name=='cost2-normal':z=z[z.index('## 3.'):z.index('## 4.')]
 if name=='cost3-cokernel':z=z[z.index('## 2.'):z.index('## 4.')]
 if name=='cost3-controls':z=z[z.index('## 3.'):z.index('## 4.')]
 if name=='lines-base':z=z[z.index('We give details of the thin-set'):z.index('First shrink the disjoint')]
 if name=='receiver':
  z=z[z.index('We detail the positive-width'):z.index('For the room, extend')]+z[z.index('Both convergence assertions'):z.index('For the room, use')]
 if name=='edge-ray-geometry':z=z[:z.index('## 2.')]
 return '\n\n# Chapter '+name+'\n\n'+z.strip()+'\n'
def prepare(tag='review-axis'):
 st=(O/'axis-statement.md').read_text('utf8')
 p='# theorem thm:mt-axis\n\n## statement\n'+st+'\n## proof\n'
 p+='The claim is exactly the real physical theorem in the statement. Local chapter references and labels are internal. The controlling geometry is the long disk and short contacts of edge-ray-base. Other geometric parameter examples and optional observations inside the component lemmas are not assumptions, and the earlier short disks are not used. The external vertex construction is not used. For the fixed forward estimate cited as sector or sp-screen see lines-base section 3 included below. The pressure tests are those in edge-ray-base, not the illustrative receiver list in illumination. We excerpt the required potential, thin limit, wall nonflatness, transposition and finite-complement arguments. We only use cost3-ball for the symmetric position, (R10)–(R11) and the pressure identity (R13); the comparison operator and the frequency transfer are in axis-frequency.\n'
 p+=''.join(read(n) for n in ('lines-base','illumination','receiver','cost2-normal','cost3-annuli','cost3-cokernel','cost3-controls','edge-ray-geometry','edge-ray-reflection','edge-ray-base','sp3-fold','sp3-symbol','sp3-cross','sp3-inverse','sp3-kelvin','sp3-linear','cost3-ball','axis-frequency','axis-close'))
 stage(tag,'Complete complex ray at two exposed transverse piercings of one true legal material, real opposite-direction check and far-field mismatch',st,p)
