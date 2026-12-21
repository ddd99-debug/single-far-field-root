from serve_review import O,stage,digest
from assemble_exposed import material
def read(n):return (O/(n+'.md')).read_text("utf8")
def common():
 a=read('hybrid-gain').split('## 2. Prior estimate')[0]
 head=read('hybrid-error').split('Let $E_1$')[0]
 head=head[head.index('This chapter and'):].replace('This chapter and the next use','The following chapters use')
 return head+'\n'+a+'\n'+read('direct-pole')
def back():
 tail=read('direct-return').replace('(P30) in the shifted-tail calculation','(P31) in the shifted-tail calculation')
 return read('direct-face')+'\n'+tail
def prepare(tag='review-direct',prev='review-exposed',sp=None):
 st,pr=material(prev)
 st=st.replace('in the final three chapters','in the three cost9 chapters')+'\n'+read('direct-scope')
 wall=O.parent/'mt-spectrum-20261221'/'sp10-shifted-tail.md'
 if sp:assert digest(wall.read_bytes())==sp
 shift=wall.read_text("utf8").replace('(D13)','(P28)')
 arc=read('arbitrary').split('Conversely for a smooth wall')[1].split('## 2. A way')[0]
 arc='Conversely for a smooth wall'+arc.replace('requires (U1)','requires the sum in condition 1 of the statement to be finite').replace('as in sector.md','by using the same factor estimate').replace('Use the real holomorphic projection described there','For the projection of the true derivative use the holomorphic half-sum of the continued derivative and the conjugate of its value at the conjugate argument')
 intro="""\n\n**New simultaneous endpoint construction.**\n\nWe use the physical result just proved with the high-order return replaced as in the cost9 interface. For the final construction the letter $l$ denotes $\\lambda$ and $D$ in a differential operator denotes the angular operator, distinct from the fixed scalar schedule shift. In the argument for the arbitrary tails there are no assumptions on the number or separation of sample points additional to the schedule and the stated sums. All constructions of auxiliary functions and corrections are given below.\n\n"""
 p='# theorem thm:direct-physical-sharp-tails\n\n## statement\n'+st+'\n## proof\n'+pr+intro+common()+'\n\n'+shift+'\n\n'+back()+'\n\n## Necessity of the separate sums\n\n'+arc
 stage(tag,'True physical realization of every separately summable endpoint tail up to separate finite starts, jointly with the optimally near-critical one-point real mirror construction on an analytic open exposed side. Full chain with the actual radiation problem.',st,p.rstrip()+'\n')
 print("shifted source",digest(wall.read_bytes()))
if __name__=='__main__':prepare()
