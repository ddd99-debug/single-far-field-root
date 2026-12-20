"""Assemble the independent manuscript in the generation workspace or from the archive."""
from pathlib import Path
import re
def doc(n):
 f=n+".md"
 import os
 if 'O' in globals(): primary=Path(globals()['O'])
 elif '__file__' in globals() and (Path(__file__).resolve().parents[2]/"author").is_dir():primary=Path(__file__).resolve().parents[2]/"author"
 else:primary=Path.cwd()
 p=primary/f
 if not p.exists():p=next(primary.parent.glob("hm-*/"+f))
 return p.read_text('utf8').strip()
def part(n,i=1,j=None):
 t=doc(n); a=t.index("## "+str(i)+". ");b=t.index("## "+str(j)+". ") if j else len(t)
 return t[a:b].strip()
def manuscript():
 s=doc("loops-theorem")+"\n"
 a=["# theorem thm:rim-loops","## statement\n"+s.rstrip(),"## proof",doc("loops-opening")]
 def put(n,t):
  a.extend(["### "+n+".md",t.strip()])
 g=part('mirror-tree')
 g=g[:g.index('### Primitive convention')]+g[g.index("## 4. Removing"):]
 g=g.replace('of guide-iteration.md §2','of the opening paragraph').replace('as in guide-smooth.md','as above').replace('of guide-control.md','below').replace('except $J$','(even $J$ may be omitted)').replace('One may','One may')
 g=g.replace('Keep these signs and slopes and $J$ symmetry in the completion.', 'Keep these signs and slopes. The extra $J$ symmetry in the optional version is not required here.')
 put('mirror-tree',g)
 put('focus',part('focus').replace('oblique.md §2','the opening spherical formula'))
 put('rooms-oblique-cloud',part('rooms-oblique-cloud').replace(' One may take the radial seed of guide-iteration.md.', '').replace(', as in oblique-edge.md §1',''))
 put('mirror-tree-stability',part('mirror-tree-stability',1,5).replace('oblique.md §2','the opening paragraph'))
 a.append(doc('loops-angular'))
 put('mirror-tree-angle',part("mirror-tree-angle",1,2).replace(' in guide-control.md',''))
 q=part('rooms-oblique-any').replace(' of rooms-oblique-two.md §2','').replace(', as for (W9) of rooms-oblique-two.md','').replace(', as in (W1)–(W3)','')
 put('rooms-oblique-any',q)
 a.append(doc('loops-columns'))
 z=part('helix-start')
 z=z.replace('guide-primal.md','rooms-oblique-any.md').replace('focus-two.md','the opening of the proof').replace('focus-edge.md','the preceding local comparison')
 z=z.replace(' See hm95-helical.md, which also verifies the interpolation and the analytic germ independently.', '')
 z=z.replace('applied to the character-one meridian equation','applied to the character-one meridian equation')
 z=z.replace('by the finite radial interpolation proof of hm95-focus-N.md applied to the character-one meridian equation','by the following finite interpolation argument')
 z=z.replace('The detailed proof uses the unique continuation of a nonzero singular combination and the analytic open face for moving the profiles to a smaller subcollar.','Additional details of this argument are given just below.')
 z=z.replace('## 3. Large relative orders',doc('loops-rank')+'\n\n## 3. Large relative orders')
 put("helix-start",z)
 a.append(doc('loops-close'))
 put("mirror-helix-local",part('mirror-helix-local',1,4).replace('guide-primal.md','rooms-oblique-any.md'))
 put("mirror-helix-transfer",part("mirror-helix-transfer",1,4))
 z=part("helix-limit",1,6).replace(' See also rooms-oblique-scale.md for the weak-load estimate.','')
 put("helix-limit",z)
 a.append(doc('loops-root'))
 z=part("helix-loops",1,5)
 z=z.replace('in either the original tree or the connected positive room construction','in the tree construction').replace('The checks (Y13) or (Y19) and (Y14) apply independently. ', '')
 z=z.replace(' The zeros on every fixed meridian obey the additional summability constraint of §5.', '')
 z=z.replace(' A separate choice of flat departures from this exterior graph can be used to exclude every infinitesimal rigid patch, as discussed below.', '')
 z=z.replace('guide-iteration.md §5','mirror-tree.md §4')
 put("helix-loops",z)
 a.append(doc('loops-finish'))
 t='\n\n'.join(a)+'\n'
 t=t.replace('guide-primal.md','rooms-oblique-any.md').replace('(F31)–(F34)','(F31) and (F33)').replace(' This is the precise mismatch underlying (R11).','')
 t=t.replace('This location-dependent projection is **not** used as (8).','This is a local graph projection only.').replace('solve (Y12)','give exact complex zero on the reflected graph')
 t=t.replace('The mixed domain, disk, room equations, physical lower bounds and complete-wall requirements are exactly those of the earlier proofs.', 'The mixed domain and disk are those of mirror-tree.md.')
 t=t.replace('This version drops $J$ symmetry.', 'This version drops $J$ symmetry.')
 t=t.replace('The companion induction addresses all orders on one geometry.', 'The next induction addresses all orders on one geometry.')
 return s,t
