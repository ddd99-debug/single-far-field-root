from serve_review import O,stage,digest
from assemble_direct import read,material
def component(n,h):
 p=O.parent/('mt-spectrum-20261221' if n.startswith('sp') else 'mt-cost-20261221')/(n+'.md')
 assert digest(p.read_bytes()).startswith(h),p
 return p.read_text('utf8')
def caps():
 a=component('cost7-rate','99bab753b5e54230')
 a=a.split('这里 \\(A_*\\) 是充分大的固定常数')[0]
 a=a.replace('第 5 节给两个物理前件，任一个即可保证所需的有限 \\(J_0\\) 和统一正下界。特别是可用 joint-close 的独立相位读数 (J14)，不必固定任何非零外弧。','此处只需导出 (R8)，其它分别讨论的应用不作为本章前件。')
 a=a.replace('以下使用 HT 的 spectrum-germ 第 2–4 节给出的解析帽估计','以下使用上文 edge-critical §§2–3 的解析帽和相邻差估计').replace('由 HT 该稿的 (G4)–(G6) 估计','由 edge-critical 的 (A4)–(A6) 估计').replace('据 HT spectrum-germ 的波盘论证','据下面直接写出的波盘论证')
 return a+'这里 \\(A_*\\) 是充分大的固定常数，使上述所有 \\(\\tau\\) 都在 (R7) 的盘中和所需可比尺度。各区间互不重叠。\n'
def prepare(tag='review-budget',prev='review-direct',bp='7d4ec437c537ec1b',bj='0c024fa38c1bf2f6'):
 st0,pr=material(prev)
 b=component('sp11-budget',bp)
 j=component('sp11-joint',bj)
 st=st0.split('Use a real projection')[0]+st0.split('$$\n\nUse a real projection')[-1].split('**The sharp physical threshold.**')[0]
 st=st.replace('$$\n\n with phase','$$\n\nUse a real projection with phase')
 st+='\n'+b.split('## 1. Statements')[1].split('## 2. One top interval')[0].strip()+'\n\n'
 d=read('direct-joint')
 st+='As an **alternative** to (BG4) each budget realization can use the common list below with the conclusions of (Z2) and both real endpoint readings zero, with no additional omissions. The two lists need not be realized together. In this paragraph (Z1)–(Z2) specify real physical sampling points and the measured angular weights. The positive scale $\\kappa=\\delta r$ and sufficiently large integer $M_0$ may be fixed uniformly across the budgets.\n\n'
 st+=d.split('## 1. The exact schedule and its weight')[1].split('In fact $j_')[0].strip()+'\n'
 st+='\nProve the sequence criterion and the two alternatives with the full physical construction. No uniqueness claim for general material pairs and no matched example are involved.\n'
 intro="""
**Uniform cost of all the orders.** 
The preceding construction supplies the auxiliary physical family and all lemmas used in the following chapters. The first alternative uses its separately summable tails. We first supply the joint-list linear construction at fixed weight for the second alternative, then the finite-cap estimate through (R8), then the full budget theorem and its extension to that joint list. The references to sharp-end and direct-return concern the sharp physical threshold and the above construction with arbitrary lists. The common schedule shift $D$ is distinct from the angular operator in the auxiliary variables.
"""
 p='# theorem thm:uniform-budget-true-mirror\n\n## statement\n'+st+'\n## proof\n'+pr+intro+'\n**direct-joint**\n\n'+d+'\n**cost7-rate through (R8)**\n\n'+caps()+'\n**sp11-budget**\n\n'+b+'\n**sp11-joint**\n\n'+j
 stage(tag,'Sharp necessary and sufficient sequence of one-point Taylor budgets for one real projection with true exterior fields, quantitative finite and infinite minimax, both alternative schedules including positive limiting angular weight. Complete chain.',st,p.rstrip()+'\n')
if __name__=='__main__':prepare()
