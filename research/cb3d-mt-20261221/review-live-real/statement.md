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

**Sharp simultaneous interpolation on moving whole circles.** Keep each of the preceding sharp physical versions, fixing all its preliminary finite choices first. There is an $s_*>0$ such that for any finite or countable list of distinct $0<s_i\le s_*$ and integer multiplicities $m_i\ge1$ with $\sum_i m_i s_i^2<\infty$, one may in addition impose
$$
       \partial_t^j\partial_x\Re U(0,s_i,\theta)=0
                    \quad(0\le j<m_i,\ \text{all }\theta,\ \text{all }i).
$$
The circles are visible with positive diagonal from the seam. For the common compact-family and minimax statements take a fixed finite upper bound on the mass of the list. Within each version one family can be used for every such list and every allowed regularity budget. Both the necessity of this mass condition and its simultaneous sharpness with the budget condition are claimed. Prove also the necessary quantitative bounds and finite sampling rules in the chapter Actual mirror zeros at positive distance from the seam, in particular (LV1), (LV3), (LV12). A finite mass alone does not imply that a given wall passes those observations. The physical materials with these extra tests are still strictly nonmatching. No uniformity in the fixed prefix or in the finite secondary pressure order is claimed.
