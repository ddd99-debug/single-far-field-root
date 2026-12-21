from assemble_arc import O,read,material,stage,digest,sp
def edge(n):return (O.parent/'mt-edge-20261221'/(n+'.md')).read_text('utf8')
def build(early="review-arc"):
 old,pr=material(early)
 st=old.split('**Infinite order on an arc')[0]+r"""
**Infinite-order physical jet equality along a full closing circle.** There exist $b,D>0$ as above such that, for every finite prefix length $J_{\rm pre}\ge0$, any sequence of directions from the displayed list (repetitions allowed) and any prescribed lower bounds for the successive indices, there is a **single** legal material $A$ with the following simultaneous properties.

"""+old.split('simultaneous properties.')[1].lstrip().replace('At **each point of the given arc**','At **each point of the entire circle**')
 st=st.replace("arc, one physical material","circle, one physical material")
 pr+=r"""
# Passing from the arc argument to the full circle

The rest of the proof is needed to pass from the preceding proper-arc result to the theorem. In particular the choice of $\chi_*$ on the whole circle and the scalar rows (CS1) change the system. One cannot exhaust the circle by taking a limit of the preceding arc materials. We start the physical construction anew with a fixed larger finite system and use the previous lemmas with their respective hypotheses, including the regularity lift and the actual full field residual. The per-chapter labels in parentheses are local. The formulas (D1)–(D10) in **edge-circle-signal** are used only in the whole-circle construction. One may read its §4 as a list of requirements supplied by (P13)–(P26). The final step is **circle-return**. The finite observed prefix and the adaptive exact pair insertions in this entire construction are for the original displayed physical points.
"""
 for n in ('edge-circle-resonance','circle-start','sp16-first','sp16-second','edge-circle-signal','circle-return'):
  s=edge(n) if n.startswith('edge-') else sp(n) if n.startswith('sp') else read(n)
  print(n,digest(s.encode()),len(s))
  pr+='\n**'+n+'**\n\n'+s
 return st,pr
def prepare(tag="review-circle"):
 st,pr=build()
 p='# theorem thm:physical_complex_closed_seam_all_orders\n\n## statement\n'+st+'\n## proof\n'+pr
 stage(tag,"One legal coefficient-one plane-wave material with all complex mirror jets agreeing at EVERY point on an entire closed seam, zero pressure, winding derivative, exact full doublet, analytic open sides, exact sparse complex endpoint pairs, independent unequal-field test. Complete chain including physical arc, pulse corrections at a variable trial, order-four scalar resonance and closure.",st,p.rstrip()+'\n')
if __name__=="__main__":prepare()
