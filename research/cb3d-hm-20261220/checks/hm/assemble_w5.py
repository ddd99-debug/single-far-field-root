"""Reproduce the full physical countercheck manuscript. No service invocation."""
from pathlib import Path
import re
def document(n):
 name=n+'.md'
 if 'O' in globals():primary=Path(globals()['O'])
 elif '__file__' in globals() and (Path(__file__).resolve().parents[2]/'author').is_dir():primary=Path(__file__).resolve().parents[2]/'author'
 else:primary=Path.cwd()
 p=primary/name
 if not p.exists():p=next(primary.parent.glob('hm-*/'+name))
 return p.read_text('utf8').strip()
def cut(n,a,b=None):
 return '\n'.join(document(n).splitlines()[a-1:b]).strip()
def manuscript():
 s,b,c,d,e=map(str.strip,document('w5-links').split('%%%'))
 s+='\n'
 sections=['# theorem thm:unlimited-real-speed','## statement\n'+s.strip(),'## proof',b,'### wave-body.md']
 put=sections.append
 r=cut('wave-body',3,34).replace('As in geometry.md the hidden', 'The hidden')
 put(r)
 put(c)
 q=document('loops-opening')
 q=q[q.index('For later use the exact spherical'):q.index('In the construction of scatterers')].strip()
 put('Use $k=K$ in the following sphere formula. '+q)
 put(d)
 put(cut('rim-moments',115,137).replace('## 5. Finite order','### Finite order'))
 put('### turn.md')
 put('## 1. The physical implication')
 q=cut('turn',16)
 q=q.replace(', cf. mirror-transfer.md §1','').replace('as in mirror-full-real.md §6','as proved above')
 put(q)
 put('### turn-transfer.md')
 q=cut('turn-transfer',3,40)
 q=q.replace('the sphere calculation in oblique.md applies without parity','use the full sphere calculation above')
 q=q.replace('This argument is the moving-limit estimate of mirror-global-analytic-transfer.md, written here for general paths. ','')
 put(q)
 put('### Further details on the two characteristic functionals')
 put(cut('mirror-turn-check',7,9).replace('for either sine frequency','for the stated sine frequency'))
 put(cut('mirror-turn-check',13,18).replace('In (W5) and (W6)','In (W5)'))
 put('### mirror-turn-union.md')
 q=cut('mirror-turn-union',5)
 q=q.replace('The only input changed from (W6) is the positive-side oscillation. ','')
 q=q.replace('the large root variable called $u$ in (T8)','the large root variable')
 q=q.replace('On the remaining real interval the proof in §4 of turn-transfer.md now applies verbatim at the orders in (J9). In detail,','On the remaining real interval use (J9). In detail,')
 put(q)
 put(e)
 return s,'\n\n'.join(sections)+'\n'
