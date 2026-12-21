from serve_review import O,stage
from pathlib import Path
C=O.parent/'mt-cost-20261221'
S=O.parent/'mt-spectrum-20261221'
R=Path('data/cb3d/mt-20261221.refs')
def read(name):
 f=(C if name.startswith("cost") else S if name.startswith("sp5") else R if name.startswith("HT-") else O)/(name+'.md')
 z=f.read_text('utf8')
 if name=='cost2-normal':z=z[:z.index('## 6.')]
 if name=='cost2-difference':z=z[:z.index("## 5.")]
 if name=='cost5-sector':
  z=z[z.index('## 2.'):z.index('## 4.')]+z[z.index('光滑固定图之间的变换'):z.index('镜像情形若只有 (9)')]
 if name=='HT-author-spectrum-germ':
  z=z[:z.index('## 6.')]+z[z.index('## 7.'):]
 if name=='cost5-null':
  z=z.replace('在镜像情形若未预设匹配，(9)、(10) 由 HT spectrum-endpoint II 的实投影版本推出真实匹配，见 cost5-sector 第 6 节，因而也被排除。','镜像单体条件 (9)、(10) 的独立排除直接见下文 cost5-one 第 1 节。')
 return '\n\n# Chapter '+name+'\n\n'+z.strip()+'\n'
def prepare(tag='review-null'):
 st=(O/'null-statement.md').read_text('utf8')
 p='# theorem thm:mt-null\n\n## statement\n'+st+'\n## proof\n'
 p+='The two principal proof chapters are cost5-null and cost5-one at the end. The preceding chapters supply the dependencies in full or as excerpts. Only prove the claims in the statement. In cost2-normal we use the boundary finite-order proof, comparison propagation and Jensen step. In cost2-difference and cost5-formal we use the quantitative comparison and its version after subtraction of a small boundary trace. In the HT chapter we need only the proof of the uniform real/complex cap bounds, analytic propagation estimate and the wave-disk justification for varying directions, not any other physical consequence. In cost5-sector we use only the shifted coefficient calculation and the excerpt from §6 converting the remainder to the graph discrepancy with the exponent specified in cost5-null. The symbols E,V0,W there are the ones from sphere-arc. No Mellin proof on an actual corner or historical real matching theorem is required. The sp5 proof of finite angular spectrum and the actual one-sided continuation rule from sphere-arc are part of this chain. The sp5-local counterexample mentioned as context is not a premise. Labels are local to chapters.\n'
 p+=''.join(read(n) for n in ('cost2-normal','cost2-difference','HT-author-spectrum-germ','sp5-circle','sphere-arc','cost5-formal','cost5-sector','cost5-null','cost5-one'))
 stage(tag,'Single-point formal sphere obstruction for a fixed true real projection and for arbitrary exposed crossings with the stated remainders; characteristic-line and Mellin estimates, full physical chain',st,p)
