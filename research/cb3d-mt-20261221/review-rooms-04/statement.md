Use the original three-dimensional sound-soft problem with the single unit plane $e^{iz}$ and wave number one. A legal material $A$ is a nonempty bounded path-connected open set with compact connected embedded one-sided smooth ($C^\infty$) complete wall and connected exterior $G_A=\mathbb R^3\setminus\bar A$. The total $U$ satisfies $(\Delta+1)U=0$ throughout $G_A$, $U=0$ on the whole wall, $U-e^{iz}$ outgoing with leading term $e^{i|X|}F_A(\widehat X)/(4\pi|X|)$. Use $M(x,y,z)=(-x,y,z)$, $P=(0,0,b)$,
$$
 t=z-b,\qquad s=y,\qquad a=(t-x)/\sqrt2,\qquad u=(t+x)/\sqrt2.
$$
For $j=2^m(2i-1)$, $i\ge1$, define
$$
 \lambda_m=\pi/[12(m+1)],\qquad e_m=\cos\lambda_m\,e_z+\sin\lambda_m\,e_y,
 \qquad X_j^v=P+\frac{e_m}{D+(2j+v)^{1/3}}\quad(v=0,1).
$$



**Sharp regularity budget for the true real projection on an entire closed crossing circle.**
Let $\Gamma=\{x=0,\rho=b\}$ with $\rho=\sqrt{y^2+z^2}$, $z+iy=\rho e^{i\theta}$. In the rest of this statement set $t=\rho-b$, $a=(t-x)/\sqrt2$, $u=(t+x)/\sqrt2$. Assume the real wall is $a=H(u,\theta)$ on a tube around the entire circle, $H=H_u=0$ at $u=0$, the fluid above it, and the positive opening at $P$ in the unbounded common exterior. Require
$$
         \partial_t^j\partial_x\Re(\eta U)(0,0,\theta)=0
                              \quad(j\ge0,\ \text{every }\theta)
$$
for one fixed unit phase, in $(x,t,\theta)$ variables. Use the averaged costs $C_l^{\rm av}$ of (TC1),(TC10), and $C_l^{\rm circ}$ of (EB7)–(EB8) and their definitions, on fixed small intervals and disks.

Prove (TR4) and (TC11), in particular that **divergence** of
$\sum_{j\ge1}1/(j(C_{2^j}^{\rm av})^2)$ forces equality of the two complete complex far fields. Prove also the sufficient condition (TC2), its consequence (TC3), and the geometric comparison of (TC14). The latter has no assumption about the field rows. For positive arbitrary budgets $B_l$, $l\ge2$, define $I_N$ by (EB1). Prove the following sharpness.

* $I_\infty<\infty$ if and only if some legal material as above with unequal mirror far fields has $C_l^{\rm av}=O(B_l)$. In that case a **single** such material exists with $C_l^{\rm circ}=o(B_l)$ and (RG16) for all $\lambda>1$, with the following additional features.
* In the construction $b,D$ can be fixed first. Given any finite prefix length, the single material uses phase one, has $\partial_x U=0$ as complex equalities at both endpoints for every pair of the prefix, and the schedule points are visible. The complete walls meet just on the orthogonal circle, with positive symmetric difference volume and connected common exterior. The room $MA\setminus\overline A$ is connected and has the exact isolated Dirichlet eigenvalue one of full real multiplicity two. The true pressure has zero real part along the circle, with transverse arclength derivative of its real part one. At $P$ the complex pressure is zero and its linear term is $(1+i\epsilon)u$ for some $\epsilon>0$. At an exposed reflected-wall point $|U|>1/2$.
* Fix that prefix. There is a common smoothly precompact family of such examples, with legal limits, the additional features above and common disks, for which both choices $C_l=C_l^{\rm av}$ and $C_l=C_l^{\rm circ}$ satisfy
$$
   \inf_A \sup_{2\le l\le N} C_l(A)/B_l\asymp\sqrt{I_N}
$$
uniformly in the finite budget and $N\ge2$. Here the tail infimum defining $I_N$ stops at $N$.

The examples necessarily fail (TC2). There is no equality example or general uniqueness result. The construction does not prescribe the imaginary jet all around the circle.

**Local periodic obstruction and its removal.** Under the same smooth complete exposed crossing-circle geometry but without presupposing any symmetric field jets, prove the necessary dimension (PC3) of the periodic equations (PC2) for full mirror far-field equality. Include general smooth angular dependence in the wall. Prove (PC9), the strict physical exclusion (PC10), and the two-parameter generic obstruction in §1 of Physical consequences. For some $b^2>23/4$ the preceding sharp real constructions using (RG10) have exactly one actual real phase line with full symmetric jets on the whole circle. They lie in the strict exclusion.

Prove also that the same sharp-budget assertions for other actual materials hold with the comparison (PC11) instead. On these actual graphs an arbitrary smooth second leading function at degree two has a unique **formal** symmetric lift to all orders. For any fixed finite list as in §2 of Removing the fifth-order obstruction, with the three original pressure entries included, the corresponding pressure tests of that lift with $p_2=\epsilon\sqrt b\cos\theta/2$ and sufficiently small positive $\epsilon$ can be attained as **actual** imaginary pressure tests along with all the other claimed properties for the real construction. The fixed finite list and fixed observation prefix precede the compact-family assertion. There is no claim of a physical full second phase to all orders for this new construction.

**Simultaneous whole-circle second physical quadrature.** Prove the further variant (BR1) for any prescribed finite integer $k\ge1$ (an order, with frequency still one). Use (PC11), replacing the optional tests at finite sets by (BR1). Keep all the original sharp-budget claims, fixed prefix, strict mismatch, exact room doublet, volume and visibility and phase-one physical real jet constraints, with the original pressure tests included. The real mirror jet is symmetric to **every** order at **every** circle point. At the same time the other actual quadrature has symmetric jets to order $k+1$ at **every** circle point, and the true difference $\Im U-\epsilon\Re U$ has a strictly positive pressure coefficient at degree $k+1$. Fix this order before any compact-family assertion. Neither simultaneous all-order symmetry of both phases nor critical regularity is asserted for this variant.

**Nonparallel version on a further actual material.** In place of (BR1), prescribe the imaginary pressure of the formal lift with (CR1) for any fixed $N\ge3$ through degree $N$ on the *entire* circle, $\epsilon=1$ in (CR1). Prove the simultaneous version in §1 of Two nonproportional physical leading coefficients, including the failure test at or by the degree specified at the end. All the sharp-budget and other real claims remain in force. These are different constructions, each in the same one-plane physical problem. There is no claim of uniformity over $N$, of critical regularity with the all-real jet, or of a decision on general CB.

**Sharp simultaneous interpolation on moving whole circles.** Keep each of the preceding sharp physical versions, fixing all its preliminary finite choices first. There is an $s_*>0$ such that for any finite or countable list of distinct $0<s_i\le s_*$ and integer multiplicities $m_i\ge1$ with $\sum_i m_i s_i^2<\infty$, one may in addition impose
$$
       \partial_t^j\partial_x\Re U(0,s_i,\theta)=0
                    \quad(0\le j<m_i,\ \text{all }\theta,\ \text{all }i).
$$
The circles are visible with positive diagonal from the seam. For the common compact-family and minimax statements take a fixed finite upper bound on the mass of the list. Within each version one family can be used for every such list and every allowed regularity budget. Both the necessity of this mass condition and its simultaneous sharpness with the budget condition are claimed. Prove also the necessary quantitative bounds and finite sampling rules in the chapter Actual mirror zeros at positive distance from the seam, in particular (LV1), (LV3), (LV12). A finite mass alone does not imply that a given wall passes those observations. The physical materials with these extra tests are still strictly nonmatching. No uniformity in the fixed prefix or in the finite secondary pressure order is claimed.

**An actual chamber triple, higher angular tests, and a finite physical obstruction.** Prove the further version in the final chamber chapters. Use the isolation and triple in (CY1), **replacing** the preceding initial receiver and two-level cluster throughout this further construction. Use the updated $b$ of (CY2) for this version. Keep the sharp budget statements, the prescribed fixed complex prefix and moving real circles of bounded mass, the nonparallel (CR1) construction through any fixed $N\ge3$, and strict mismatch. Given a separate fixed integer $L\ge1$, at the same physical geometry require an invertible low coefficient map (constant and first harmonics) of the complete chamber eigenspace and zero angular detector entries of that space at orders 2 through $L$. Thus each of the two real exterior phases agrees in all its leading transverse angular moments through mode $L$ with a chamber eigenfunction, in the sense of (CM2), and the two chamber vectors are independent. Show that the constant-normalized chamber column can also be made to have a fixed sufficiently small nonzero cosine coefficient at order $L+1$ while the other entries there vanish. This gives a physical failure independent of the separate plate test. All finite orders and the mass bound are fixed before compact-family assertions. Prove also (ME2) under its indicated assumptions. There is no claim of full data matching or of any terminal CB theorem.
