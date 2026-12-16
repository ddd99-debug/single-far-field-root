# NTC54-5. Reciprocal convexity and the signed sum of the actual scattered stream

Let $\alpha=1+y/|y|^2$, $r=|y|$, $n=y/r$, $l=in$, $\beta=\alpha-1$, $t=1/r$. Write
\[
   \mathcal B_D(y)=r^2(D_D+\Phi)(\alpha),\qquad
   c_D=\mathscr B_D+\Phi(1).
\]
The vector $y$ here is the reciprocal with conjugation, so at a physical inverse it is $1/\overline{w-1}$. The correction $\Phi$ is exactly that of NFA53-5 and uses both pressure rays. Then, for some $0<\delta<1$ and all sufficiently large $r$,
\[
 \begin{split}
  \mathcal B_D(y)&=\mathscr P r^3+c_D r^2+O(r^{2-\delta}),\\
  \nabla\mathcal B_D(y)&=(3\mathscr P r^2+2c_D r)n+O(r^{1-\delta}),\\
  D^2\mathcal B_D(y)&\ \ge\
      (3\mathscr P r+2c_D-Cr^{-\delta}) I+c_*r\,nn^t,\qquad c_*>0 .
                                                                  \tag{1}
 \end{split}
\]
The gradient estimate is a.e. and the matrix bound is distributional on the full outer region, including all folds. In particular this physical reciprocal potential is strictly convex on every convex subset of that region with a quadratic modulus growing linearly in its minimum radius.

Use the primitive $S_1$ of the actual outgoing residual $U-p$ with all slit and axis conventions of N176a and NFA53-1. At ordinary inverse values off the images of the chosen cut and axis, with the corresponding phase determination $\Theta_\gamma(\alpha)$, the whole finite list satisfies
\[
 \boxed{\quad
  2\sum_{w(x_i)=\alpha}\operatorname{sgn}J_i\,S_1(x_i)
      =-\frac{3\mathscr P}{4\pi^2 t}
       -\frac{\mathscr B_D-\frac12\Re F+\Im F\,\Theta_\gamma(\alpha)}
                    {2\pi^2}+O(t^\delta).
 \quad}                                                            \tag{2}
\]
One may choose the cuts so the phase term is uniformly bounded here. Thus the signed sum of the true outgoing stream has a definite negative sign at every sufficiently distant ordinary reciprocal target, even when positive and negative orientations coexist.

## 1. The precise scalar and matrix bounds

Put $f=D_D+\Phi$ and $R_n=I-2nn^t$ for the orthogonal reflection reversing $n$. On the punctured plane,
\[
 \begin{split}
       \nabla_y\mathcal B_D &= 2y f+R_n\nabla_\alpha f ,\\
       D^2_y\mathcal B_D &= t^2 R_n D^2_\alpha f R_n
                              +2(f-\beta\cdot\nabla_\alpha f) I .
                                                                  \tag{3}
 \end{split}
\]
These follow from $D_y\beta=t^2R_n$ and the cancellation of the two first derivative products in the differentiated expression. They hold by local smoothing for a locally semiconvex $f$, with the ordinary pullback of a distribution for the composed Hessian. In particular a positive matrix measure remains positive with the corresponding positive Jacobian factor in any change of integration variables.

The first two claims in (1) follow immediately from NTC54-3. Also
\[
          2(f-\beta\cdot\nabla f)=4\mathscr P/t+2c_D+O(t^\delta).
\]
By NFA53-5 and NFA53-8, after reflection and the factor $t^2$ in (3), the negative scalar part of the first term is $-4\pi^2t^2 Z_D I=(-\mathscr P/t+O(t^\delta))I$. Ray terms are positive. The other terms are
\[
           4\pi^2 t^2 R_n\operatorname{cof}\mathcal E\, R_n
                              +B(\theta),
\]
where $B(\theta)$ has zero diagonal in the $n,l$ frame and bounded mixed entry coming from the trace-free angle term. To keep the constant term in the lower bound, use just the positive packet of NTC54-2 §1, discarding the remaining positive energy. The packet contribution has $nn$ entry at least $c/t$ by (4) there and the crossing estimate, mixed entry bounded by a constant by that same estimate, and $ll$ entry nonnegative. Adding $B$ and using the elementary inequality for a mixed product gives a lower bound $c/(2t)\,nn^t-Ct\,ll^t$. Combining the terms proves (1). This argument uses no estimate of a fold spike from above.

## 2. Stream transfer

In the cut-open meridian write $F_0=Kw-M$ for the action gradient of N176a, and $V=S_w$. At any inverse of $\alpha$,
\[
                S_1=V-\beta\cdot F_0+\tfrac12K t^2 .
\]
On a disk of ordinary target values avoiding the cut and axis images, the inverse sheets are smooth and $\nabla_\alpha V_i=F_{0,i}$ along each such sheet. The signed sum of $V_i$ is
\[
 -\frac{D_D-\frac12\Re F+\Im(\bar\alpha F)\Theta_\gamma}{4\pi^2}
\]
by NFA53-1. Consequently, with $A=D_D-\frac12\Re F+\Im(\bar\alpha F)\Theta_\gamma$,
\[
                 2\sum_i\operatorname{sgn}J_i S_1(x_i)
                 = t^2 Z_D-\frac{A-\beta\cdot\nabla A}{2\pi^2}.
\]
The actual phase increment is a determination of $\arg(\alpha/(\alpha-1))$, so $\beta\cdot\nabla\Theta_\gamma=\Im(\beta/\alpha)=O(t)$ on those disks. The term from $\Im(\bar\alpha F)\Theta_\gamma$ in $A-\beta\cdot\nabla A$ is exactly $\Im F\,\Theta_\gamma+O(t)$. Since $\Phi$ is Lipschitz near 1, the gradient estimate for $Q_D$ in NTC54-3 also gives $D_D-\beta\cdot\nabla D_D=2\mathscr P/t+\mathscr B_D+O(t^\delta)$, as a classical estimate on ordinary charts. Here $D_D$ itself is smooth on the specified charts even at a cut of $\Phi$. The signed bound on $Z_D$ now gives (2).

If the body meets the axis, the upper free axial path from infinity to the wall has bounded phase variation in the sense of a bounded net phase increment about all near-pole targets off its image. Its distant part is analytic in the inverse axial distance with nonzero leading forward coefficient. The compact middle portion is analytic and nonconstant, so the finitely many zeros of $w-1$ each have a real scalar derivative of finite order nonzero in a neighborhood. The derivative-box argument of NFA53-4 controls the net angular increment there. The rest stays away from the targets, including the wall end. For a torus take the slit along a horizontal radius at a height with a wall intersection, from the axis to the first wall point. It may be chosen transverse at the wall by taking a regular height. The axial and straight interior portions have the same finite-order argument, and neither can be identically 1 by its endpoint on the wall or the nontrivial forward coefficient. In both cases the last segment at the wall is smooth and a positive distance from the near-pole targets. This proves the bounded assertion without assigning one phase to the whole fluid.

## 3. Comparing a genuine matching pair

By (2) the leading terms cancel on subtracting the two physical experiments. In a toroidal case keep the combinations $2\sum\operatorname{sgn}J_i S_1+\Im F\,\Theta_\gamma/(2\pi^2)$ with their chosen branches on each body. The difference in the order $A-B$ is
\[
                 -D_\Omega(1)/(2\pi^2)+O(t^\delta).
\]
There is no inference that the uncorrected primitives agree on differently cut sheets. Also
\[
                   \mathcal B_A-\mathcal B_B=r^2 D_\Omega(\alpha).
\]
Even the strict lower bound (1) for both potentials leaves this quadratic-order difference free. It does not give convexity of the difference. In particular affine tests on one inverse sheet cannot be inferred from this aggregate coercivity. A smooth two-branch mixed illumination does not obey the radial expansion used to control the scalar and packet terms, as witnessed by the strict separation in NFA53-7.