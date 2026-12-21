from pathlib import Path
O=Path(__file__).parent
def read(name):return (O/(name+'.md')).read_text("utf8")
def put(name,s):
 p=O/(name+'.md')
 if p.exists():assert p.read_bytes()==s.encode()
 else:p.write_bytes(s.encode())
nodes=read("nodes")
part2=nodes[nodes.index('## 2.'):nodes.index("## 3.")]
last=nodes[nodes.index("## 4."):]
for k,v in [('(L6)','(L5)'),('R_{n_0}','i_0'),('n_0','i_0'),('C_0R_n','C_0 i'),('b_i Q_i^-+d_i',r'(b_i^-+b_i^+) Q_i^-+(\Delta_i b_i^+)'),('L14','L11'),('L15','L12')]:
 last=last.replace(k,v)
s=read("lattice-intro")+'\n'+part2+read("lattice-dual")+last
put('lattice',s)
st=read('kelvin-statement').replace("The connected room",r"""In addition there is an infinite selection of indices $j>N$ on that same schedule with
$$
 \partial_x\Re U_A\big(P+(D+(2j+v)^{1/3})^{-1}e_m\big)=0
                       \qquad(v=0,1),
$$
where $e_m=\cos\theta_m\,e_z+\sin\theta_m\,e_y$. For each fixed $m$ at least $C_m H_1^{1/3}$ of these indices in its progression occur through $H_1$, for all sufficiently large $H_1$, with $C_m>0$. The sum of the selected physical sampling lengths in every direction diverges, while for each fixed $\epsilon>0$ their $(1+\epsilon)$ powers are summable even over all directions. The selected reciprocals $1/j$ are summable. No bound at the divergent Blaschke threshold is claimed.

The connected room""")
put("lattice-statement",st)
