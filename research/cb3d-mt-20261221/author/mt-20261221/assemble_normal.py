from assemble_arc import O,read,material,stage,digest,sp,lemma,cost
from assemble_airy import chapter

def prepare(tag="review-normal"):
 st=material('review-airy')[0].split('Use $M(x,y,z)')[0]+r"""Use $M(x,y,z)=(-x,y,z)$. Let the wall of $A$ in a full tube of the circle $x=0,\rho=b>0$ with $z+iy=\rho e^{i\theta}$ be the smooth graph $a=H(u,\theta)$, $H(0,\theta)=H_u(0,\theta)=0$ and fluid above, $u=(\rho-b+x)/\sqrt2,\ a=(\rho-b-x)/\sqrt2$. The small positive diagonal belongs to the unbounded common exterior.

Prove the necessary fifth-order periodic equation (PC2), dimension bound (PC3), and normal continuation (NC1) and its open-subarc variant for a physical mirror match (equality of complete complex far fields for $A$ and $MA$). In particular suppose whole circles of $G_A$ connect the positive diagonal to infinity as specified in normal-modes. A match with a rotational positive germ, or even with the positive pairwise agreement on just an open arc in §2 of Closing the parabolic case, forces the entire transverse Taylor series of the graph around the whole seam to be that of $\rho^2=b^2+2 b x$. Prove this at all orders including the degenerate cases and prove the formal sharpness in (PA3). If moreover $\partial A$ and $\partial(MA)$ do not meet in $x>0$, the common positive profile must have the nontrivial flat defect in §3 there. In particular the far fields are different if on just one open arc all transverse Taylor coefficients are independent of angle and the positive Taylor errors satisfy (PA10), under the stated global hypotheses. Include the local exclusions explicitly stated in normal-continuation, interpreted as local results under their graph and pressure hypotheses. No construction or general uniqueness theorem is assumed.
"""
 pr=read('mirror').split("For the present numerical")[0]+r"""

## Boundary nonflatness
"""+chapter('cost2-normal').split('## 3.')[1].split('## 4.')[0]
 pr+='\n**ring-pencil**\n\n'+read('ring-pencil')+r"""

For the special example in (PC11), $T$ denotes the real analytic angular-independent solution of the conjugated equation in that calculation, even in $x$, with the given values on $x=0$ and $T_x=0$ there. It exists near the seam by the analytic Cauchy theorem. Its leading term is $\sqrt b\,au$. For the trace sheet $h_0$ put $a=u^2 z$ and divide by $u^3$. At $u=0$ the resulting function has derivative $\sqrt b$ in $z$, so there is an analytic root $z(u)$ and $h_0=u^2 z(u)$. In the expansion the particular term at degree four is $-\sqrt b\,\nu_0(t^4-x^4)/24$, by the equation, and degree three is zero. The definition of the following local example is self-contained.

"""
 pr+=read('pencil-bypass').split("## 2.")[0].replace('Keep the **same** legal receiver, angular coordinates, one incident plane and root mechanism. The one deliberate change to (RG10) is','Use the Cauchy data')
 pr+=r"""
## The wave formula used in normal continuation

For a Helmholtz solution $G$ at a real center $X$ and an orthonormal frame $e,e_1,e_2$, write $Q=\omega_1 e_1+\omega_2 e_2$. The analytic continuation to $X+iqe$ is given by
$$
  \operatorname{avg}_{S^2}e^{q\omega_3}\big[
   (1+q\omega_3)G(X+qQ)+q(Q+i e)\cdot\nabla G(X+qQ)\big] .\tag{LV5}
$$
Here all real disks through radius $|q|$ must stay in the fluid. Indeed in the two tangential variables with one extra variable $v$, use the three-dimensional spherical mean on the initial data $e^vG$, $ie^v\partial_eG$. Differentiating the product of $q$ and the first mean and adding $q$ times the second gives the displayed expression. Directly its Taylor expansion is the desired one: the spherical mean in three dimensions of analytic data $g$ has coefficients $\Delta^m g/(2m+1)!$ at $q^{2m}$ by averaging the homogeneous expansion, as is also seen by testing exponentials. The tangential Laplacian plus $\partial_v^2$ here acts as $-\partial_e^2$. This proves the Cauchy–Riemann equations near $q=0$ with respect to the normal center coordinate and $q$. Real analyticity extends these equations as far as the real disks stay in the fluid. Apply the same formula to any derivative. This justifies (LV5) locally without assuming analytic extension of the physical wall.

"""
 s=read('normal-continuation').replace('It applies also to the actual three-level construction, which retains a positive comparison interval outside its displaced strip. ','')
 s=s.replace('This includes the leading data targeted in (CR1) and the winding data.','')
 pr+='\n**normal-continuation**\n\n'+s
 pr+='\n**normal-modes**\n\n'+read('normal-modes')+'\n**cost21-parabola**\n\n'+chapter('cost21-parabola')+'\n**normal-rigidity**\n\n'+read('normal-rigidity')
 p='# theorem thm:actual_plane_parabola_obstruction\n\n## statement\n'+st+'\n## proof\n'+pr
 stage(tag,"Actual pure-plane full angular spectrum, periodic compatibility at a circular crossing, parabolic necessity to all orders, arc to collar continuation, and exclusion for rapidly controlled positive profiles. No assertion of general uniqueness.",st,p.rstrip()+'\n')
if __name__=='__main__':prepare()
