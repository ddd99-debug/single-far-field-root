from assemble_airy import lemma, read, material, O, stage, digest, chapter, cost
def sp(n):return (O.parent/"mt-spectrum-20261221"/(n+".md")).read_text("utf8")
def build(early="review-airy"):
 st=material(early)[0].split("**Finite order")[0]+r"""
**Infinite order on an arc, one physical material.** There exist $b,D>0$ as above. Prescribe any proper closed angular arc of positive length on the circle $x=0$, $\rho=\sqrt{y^2+z^2}=b$ containing $P$ in its relative interior. Prescribe a finite prefix length $J_{\rm pre}\ge0$ and a sequence of directions from the displayed list, with repetitions allowed, and any prescribed lower bounds for the successive indices. There is a **single** legal material $A$ with the following simultaneous properties.

* The symmetric difference with $MA$ has positive volume. The common exterior is connected. The complete walls intersect exactly on this circle, orthogonally, and are analytic off the circle. The room $MA\setminus\overline A$ is connected and its Dirichlet eigenvalue $1$ is isolated with multiplicity exactly two in the full real space.
* The true complex pressure $\partial_\nu U$ ($\nu$ into the fluid) vanishes on the entire circle, and its first transverse arclength derivative in the wall towards $x>0$ equals $e^{i\theta}$, $\theta$ measured from $e_z$ towards $e_y$. At **each point of the given arc**, the complete jets of $U$ and $U\circ M$ agree to **all orders** from their fluid sides. Thus in particular $\partial_t^a\partial_s^b\partial_x\Re U(P)=0$ in the displayed Cartesian frame at all orders, with no phase adjustment.
* The schedule points are visible. At both endpoints $\partial_x U=0$ as a complex equality for every pair of the finite prefix and for one new pair in each successive prescribed direction. The additional indices are strictly increasing above the given lower bounds and the prefix, and may be taken so sparse that the sum of their negative powers is finite for every positive exponent. One may group finitely many at each step, in which case the order inside a group is immaterial for prescribing the directions.
* The full far fields are **unequal**. An independent exposed point of the reflected wall has true $|U|>1/2$.

This is a statement about the physical jet and exact sparse sampling construction. It does not assert a uniform Taylor growth rate, equality on a visible open patch, or a divergent zero sum. No general CB conclusion is claimed. The model scales to every prescribed wave number and incident direction.
"""
 pr=lemma()
 pr+=r"""
**Local notation for the proof.** First derive the finite-order Airy lemmas from the physical receiver. These use equal real and imaginary orders. The analogous **rectangular** system and a different all-order construction are in arc-design, arc-multiplier, arc-low and arc-induct, with sparse endpoint insertions in sp15-arc-pairs. Only the lemmas of the finite-order proof are used. The trial spaces, projections, and allowed wall jets for the final theorem are the ones in the arc chapters. The transverse variables $a,u$ there use $\rho-b$, which agrees with the Cartesian $t$ on the central meridian. The letters $D,m,A,U$ have local meanings in estimates. Neither finite jets of different materials nor any auxiliary field are taken as jets of the final material.
"""
 for n in ["airy-rank","airy-collar","airy-return","airy-glue"]:
  pr+='\n**'+n+'**\n\n'+read(n)
 pr+=cost("cost14-price")
 for n in ["arc-design","arc-multiplier","arc-low","arc-induct"]:
  pr+='\n**'+n+'**\n\n'+read(n)
 pr+='\n**sp15-arc-pairs**\n\n'+sp('sp15-arc-pairs')
 return st,pr
def prepare(tag="review-arc"):
 st,pr=build()
 p='# theorem thm:physical_complex_arc_all_orders\n\n## statement\n'+st+'\n## proof\n'+pr
 stage(tag,"One legal pure-plane material, simultaneous complex mirror symmetry jets of all orders on an arbitrary proper closed seam arc. Closed zero-pressure seam, analytic sides, exact doublet, finite prefix and infinitely many actual complex endpoint pairs, strict exposed mismatch. Full proof including the angular inverse, nonlinear iteration and compact physical limit.",st,p.rstrip()+'\n')
if __name__=="__main__":prepare()
