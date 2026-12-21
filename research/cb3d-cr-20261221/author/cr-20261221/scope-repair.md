## Explicit common definitions for the sector and the true moving impedance

Throughout the analytic construction (S1) means that in the **positive** coordinate
$$
 0<|u|<r_0,\quad |\arg u|<\pi/2+\epsilon_0,\quad
               |\Im\theta|<c\sqrt{|u|},\qquad |H(u,\theta)|\le C|u|^2 .
 \tag{S1}
$$
All constants are positive, fixed for the chosen envelope. They can depend on that selection. The infinite series in S and V uses a common smaller domain once the initial analytic charts are fixed. Both the coordinate perturbation and graph there are of second order with a bounded second-order norm. To check reversion in V3, take strictly smaller angular and sector constants and small $r_0$. For a target $u$ the disk of radius $\delta|u|$ around it, with sufficiently small fixed $\delta>0$, stays in the original sector and retains the angular strip for that target since $|u'|\ge(1-\delta)|u|$. Cauchy on a smaller disk bounds the derivative of the perturbation by $C'|u|$. Thus a map $u'\mapsto u'+O((u')^2)$ can be inverted by contraction in that disk with holomorphic dependence and inverse $u+O(u^2)$. Fixed linear changes of units merely change the constants. In the rotational reference graph parameterization the angle is unchanged. The reverted graph still has the quadratic bound on this smaller domain. In particular at real angles $\Re u>D|u|^2$ lies inside for sufficiently large $D$, giving exactly the wall-disk requirement called (NC1) here. This does not assert that arbitrary deformed smooth graphs retain these complex estimates.

Here and in all four-power experiments use a real smooth cutoff $\chi$ equal to one near zero and vanishing outside the common small arclength collar of $\Sigma$ in MV4, with $s$ the actual intrinsic distance to the rim on the current face. In the actual surface measure set
$$
 \begin{split}
 (\alpha_p)&=(34,35,38,44)/128,\qquad
 (i(p))=(1,2,1,2),\qquad (\zeta_p)=(1,1,i,i),\\
 a_p&=\chi(s)s^{\alpha_p},\quad (f\otimes g)w=f\int_\Sigma gw\,dS,\\
 S_p&=a_p\otimes g_{i(p)}+g_{i(p)}\otimes a_p,\qquad
 C=i\,{\rm Id}+\epsilon\sum_{p=1}^4\zeta_p S_p .
 \end{split}                                                       \tag{5}
$$
Always take $g_1,g_2$ from the real and imaginary parts of the **new** true exterior conormal. The phase coordinates for the interior tests do not change these data. Choose
$\epsilon=[16(1+\sum_p\|a_p(0)\|_2\|g_{i(p)}(0)\|_2)]^{-1}$
once on the reference face, or a smaller fixed positive constant. For a motion of the buried face alone nothing changes here.

To detail the argument of MV4, write $P_u$ for the face map and $J_u$ for its area ratio. The isometry back to the old $L^2$ space sends $f$ to $J_u^{1/2} f\circ P_u$, conjugating each tensor into the tensor of the transported factors, by change of variables and reality of $J_u$. For $\delta=a^{-6}\|u\|_{C^2}=o(1)$, MV4 gives $J_u=1+O(\delta)$, and the true pressure estimate there gives $O(\delta)$ in $L^2$ for the change of either transported component. For distances where either cutoff is active the ratio of distances is $1+O(\delta)$ by metric comparison. Thus the change of the power factor including cutoff is bounded by $C\delta s^{\alpha_p}$ in old coordinates by the ordinary mean value estimate for the smooth cutoff and for $(1+x)^{\alpha_p}$ near zero. These bounds are square integrable since $2\alpha_p>-1$ and the reference area density in collar coordinates is bounded. They persist with the half-density factor. Each $S_p$ has norm at most twice the product of the two factor norms. Subtracting the transported tensors one factor at a time gives an operator norm change $O(\delta)$ and a uniform bound. In particular the sum of factor norm products on new faces is at most the reference sum plus one for late members, so $H=\Im C$ in real symmetric components is at least $\mathrm{Id}/2$ throughout. In a form pulled back without half-densities there are just the extra bounded multiplications by $J_u^{1/2}=1+O(\delta)$ on the two entries. The trace bounds in MV4 therefore give an $O(\delta)$ change of this term in the scaled form, with the same uniform bounds and coercivity in MV5. These are the specific impedance properties used there; there is no implication of continuity for an arbitrary family of coercive operators.
