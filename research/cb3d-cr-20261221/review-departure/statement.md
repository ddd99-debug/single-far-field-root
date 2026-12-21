In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$.


Here $\Phi=-\Im\operatorname{tr} V$ and we use only solutions in the usual energy space. In test 1 take (1) in its weak form. Include the energy identity used in the proof. The other two tests are independent of this auxiliary problem. Prove the following quantitative local estimate for arbitrary legal completions under the stated layer and exterior hypotheses. It asserts no existence of a sequence realizing small errors.
# Local cost where a smooth exposed limit leaves an analytic patch

## DP1. The departure test

Use the mirror model of the question, allowing a smoothly varying family $O_j$ of envelopes, including a constant family. Assume smooth convergence on both closed face charts to a fixed such envelope $O_*$, with uniformly smooth corner charts, and bi-Lipschitz identifications converging to identity in Lipschitz norm on bounded exterior truncations, fixed near a common enclosing sphere. Assume also that the exterior has a common local atlas of Lipschitz graphs with uniform slopes. These hypotheses hold in particular for smooth small perturbations of the two arms with their common right angle in the circular model. The exterior wedge is Lipschitz, and near the edge one identifies the two defining functions of the faces and the coordinate along the edge. Extend this small change by cutoffs, correcting the remaining smooth open parts by tubular charts with a partition of unity, or integrate a small time-dependent vector field transporting the faces of the interpolating geometry. In that construction solve the two normal speed equations simultaneously in the corner chart, then patch with single-face extensions away from the edge. The equations are affine linear in the vector field there. All resulting displacements are small in Lipschitz norm.

Work inside the open face $\Sigma_*$, away from the seam, in Euclidean coordinates $(y,t)\in\mathbb R^2\times\mathbb R$ in which the graphs are $t=h_j(y)$, $t=h_*(y)$, with $E_j$ above. Write $Z_j$ for the actual exterior field. There is a real analytic function $P(y)$ on a neighborhood of a closed planar disk $D$, of positive radius, such that
$$
 h_*=P\text{ on }D,\qquad p\in\partial D,\qquad
 p\in\overline{\{h_*\ne P\}}.
                                                        \tag{DP.1}
$$
One can use a small disk tangent to a first departure point. Only the discrepancy
$\delta_j=\sup_D|h_j-P|$
on this disk will be charged. Assume a fixed ball $V$ about $(p,P(p))$ is inside $G_{A_j}$, cut into the two indicated sides by the exposed surface. Equivalently here the room contains a common local layer of positive depth. Geometry of the buried part elsewhere is unrestricted.

Take $L=2+\|w\|_{L^2(Q_j\cap V)}$. Use any of the following $w,e$, with the complex field treated as two real components when convenient.

1. $w=v_1+i v_2$ from (1) and $e=\sqrt{\Phi}$, with impedance norms bounded above and a common strictly positive lower bound on the dissipative parts.
2. Any complex Dirichlet mode $w$ at one (including zero), $e=\|\partial_\nu w-q_j\|_{L^2(\Sigma_j)}$. The estimate also applies to any complex linear combination in the whole eigenspace.
3. $w=U_{A_j}|_{Q_j}$ and $e=\|U_{A_j}|_{\Sigma_j}\|_{L^2(\Sigma_j)}$.

Then for **each** $\gamma>0$, for all sufficiently large $j$,
$$
                e+\delta_j\ \ge\ c_\gamma L^{-\gamma},
                  \qquad c_\gamma>0.                    \tag{DP.2}
$$
The constants are uniform over the indicated choices of completions and fields with this local layer. The estimate also holds with any single fixed real projection of the *glued* complex field and its local mass in place of $w$ and $L$, with the same (unprojected) errors. The projection $\Re(e^{i\phi}\,\cdot)$ can even vary with $j$, uniformly in $\phi$. In particular it is insufficient to blow up one phase. For a constant envelope with (DP.1), the left side is just $e$.

