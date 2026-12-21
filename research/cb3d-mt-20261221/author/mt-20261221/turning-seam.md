# A prescribed winding of the transverse complex pressure slope

This refinement is for the complete physical seam calculation of cost11. It addresses the sign obstruction of cost10-sign on that receiver. It still has an explicit independent failure of the second sheet, identified below. Model frequency one, incident coefficient one, fixed mirror $M$. We do not use a moving projection in the mirror observations.

## 1. Claim and order of choice

Keep the cost10-zone tube and chosen smooth closed seam $\Gamma$ of length $\ell$. Let $p_0(S)$ be any fixed smooth map from the seam circle to the unit circle in $\mathbb C$, of **any degree**. There is no assumption of a periodic real lift. Keep the receiver and the full spectral controls of cost11. Prescribe the same finite prefix, both complex endpoints, and an accuracy $\epsilon_0>0$.

One can take a sufficiently large fixed real $G>0$ and a single physical body with all of the following properties:
* The closed seam is the specified one, with the right angle intact everywhere, on the same topological configuration of legal complete walls and connected difference room. The room at level one has multiplicity exactly two in its full real Dirichlet space. The finite endpoint equations are exact.
* Its **complex** pressure $q=\partial_\nu\mathcal U_{\rm phys}$ vanishes along the entire closed seam. In the graph chart with $U$ the physical signed transverse variable of cost10-zone and $S$ physical arclength on the seam,
$$
       \left\|\partial_U q(0,\cdot)-p_0\right\|_{C^1}<\epsilon_0,
       \qquad
       \left\|\tfrac12\partial_U^2 q(0,\cdot)-iG p_0\right\|_{C^0}
               <\epsilon_0 .                                    \tag{TW1}
$$
  In particular for small enough accuracy the transverse slope is nowhere zero and has the prescribed winding. For a degree one uniform rotation every constant real projection of the slope takes both signs. The four-point **common sign** contradiction is then unavailable.
* The complex far fields of this body and its reflection are different. This follows already from the second coefficient in (TW1) without appeal to a plate. No claim is made of all real mirror rows on this new body.

The sign test is not asserted to be the only spectral constraint. This result removes the constant-sign hypothesis in the construction for the complete seam pressure. It does not assert that the slopes agree exactly with the coefficients of a room eigenbasis. The prescribed map is fixed before $G$, the tube width $\delta$, the approximation accuracy and the actual finite array are chosen.

## 2. Local coordinates only

Set the desired **physical** pressure of the local comparison solution to
$$
                   p_0(S)(U+iG U^2) .                           \tag{TW2}
$$
The solution itself has zero trace. The formal transverse Cauchy polynomial and the exact small-tube Dirichlet repair of cost10-light give this local solution to the same arbitrary fixed order of accuracy, with bounded derivatives through every prescribed finite order. Use the Runge approximation, spectral coordinates, fixed finite correction columns and reserved opposite pairs of cost11 with this local solution in place of its original one. The constants for the local data may depend on $p_0,G$. The frequency and unique physical incident term were not changed by that choice of comparison solution. At the end one uses the same finite real plate realization.

In (K1)–(K5) use
$$
  \mathcal V=p_0(S)[F+i(W+\alpha F)],\qquad
  Y_{\rm rot}=\overline{p_0(S)}\,Y,\qquad
  \alpha=-G\delta^2(1-\chi)(D_s)d,
$$
and in the field output replace $\Re Y$ and $Y_*$ by $\Re Y_{\rm rot}$ and $\Im Y_{\rm rot}-\alpha\Re Y_{\rm rot}$. Here $Y$ itself is still the unrotated complex field in (K2) with the indicated trial $\mathcal V$. Apply the rotation only inside the tube. In particular no extension of a degree-one map to a disk or to the whole exterior is used. The support of the form difference lies strictly inside the tube apart from the actual wall. Divide the normalized second and third axis rows also by $G$. This is a fixed isomorphism on those two output spaces.

We check (K3) for this change. In the tube the original equation and the form difference have scalar real principal parts acting on complex components. Conjugation by $p_0$ introduces only commutators of order at most one. For the form difference with coefficients $L$ these terms are linear combinations, with smooth multipliers, of $\operatorname{div}(L \mathcal Z\nabla p_0)$, $L\nabla\mathcal Z\cdot\nabla p_0$ and terms of order zero, where $\mathcal Z=F+i(W+\alpha F)$. By (K1), $\mathcal Z$ vanishes to second order and its gradient to first order along the seam. The multiplication estimate (K4) thus puts the commutator source in $C^{m+2,\beta}$. Commuting the unperturbed smooth operator costs one derivative of $Y$, already in $C^{m+3,\beta}$ by the first regularity step for both components. The improved $C^{m+4,\beta}$ bound for the second projected component follows as in (K3). The source is still zero on the seam. Because $p_0$ depends on $S$ only and $Y$ has zero bottom trace, the same $AA$ relation and the exponential factor of (K3) still apply. The new bounded factors and their derivatives preserve the finite-power losses allowed in $\delta$. When the field equation vanishes, multiplication back by $p_0$ gives $\mathcal V=Y$ on the full tube. All exterior Cauchy data and the far field are evaluated in the original unrotated coordinates.


## 3. Quantitative inverse

Use the perpendicular coordinates of (D1); write $z=s'-s$ using a shortest lift for local estimates. In the differentiated equation (L4) the multiplier of the boundary datum $h$ is (TW2) at $S'$. For the real DN kernel in the two rotated components use
$$
 c+i b=\overline{p_0(\delta s)}p_0(\delta s'),\qquad
 \sigma(S)=\Im[\overline{p_0(S)}p_0'(S)] .
$$
Use the real kernels $k_0=(u^2+z^2)^{-3/2}/(2\pi)$, $k_1=3u(u^2+z^2)^{-5/2}/(2\pi)$ in the normalized coordinates. Thus in row 1 with $k_0$ replace the multiplier $u$ of $H$ by
$$
                  c u-G\delta b u^2,
$$
and in rows 2,3 with $k_0,k_1$ replace $u^2$ by
$$
                   c u^2 + b u/(G\delta).
$$
The additional third row from the low frequencies of $\dot\alpha$ is unchanged with the new normalization. At order three in the input jet to the last kernel the relative imaginary part of the real-kernel datum vanishes because $b=0$ on the diagonal. Thus the extra derivative uses a fourth-order vanishing exactly as in (L4)–(L5). One can justify this at each observation point by holding its rotation fixed when differentiating transversely. The $A$ and $AU$ derivatives of $h\partial_A T$ still have zero axis values. For the imaginary part of the outgoing DN kernel, before any rotation use the actual physical $L^1$ bound $O_G(\delta^4)$ in (L5); the same argument with the output multipliers gives $O_G(\delta)$ after normalization.

Here are details bounding the displayed changes to (J4). For the full periodic leading kernels unfold to the real $z$ line. The potentially large term is
$$
                  (\sigma(\delta s)/G)\, z u H k_i .
$$
Without the smooth prefactor this gives a uniformly bounded map into the corresponding row spaces. Indeed for each $H$ input with power $u^l$, $l=2,3$, the convolution symbol is the integral of
$z u^{l+1} \psi(u) k_i e^{-\mu u^2\xi^2+i\xi z}$.
On $|\xi|\ge1$, scaling $u,z$ by $1/|\xi|$ gives order $-(l+1-i)$ with the corresponding derivative bounds, since $\int |z k_i|\,dz\le C |u|^{-1-i}$ and differentiation after the scaling only affects the prefactor and cutoff. At low frequency one may compose a fixed smooth cutoff with the finite measure convolution itself, obtained by integrating tangential heat kernels against the absolutely integrable weights. Its low-frequency localized derivatives have bounded $L^1$ norm of any fixed order. The dyadic proof of (J4) now applies, including for the composed $\chi$. Multiplication by the prefactor costs at most $C(p_0)/G$.

The remaining leading-kernel changes cost $O_{G,p_0}(\delta(1+|\log\delta|))$. To verify it, allow any fixed number of simultaneous tangential shifts in scaled coordinates. For $|z|\le1/\delta$ use
$$
 |c-1|+|b|\le C\delta |z|,\qquad
 |b/\delta-\sigma(\delta s)z|\le C\delta |z|^2 .
$$
After $j$ derivatives in the output at fixed input, the same bounds hold with $|z|^a$ changed to $|z|^{a-j}$ on this range, by Taylor's formula and ordinary differentiation. Near zero, compared with the unmodified table in (L5), each coefficient change therefore gives an extra distance power (for the last change, $z^2 u$ replaces $u^2$). Consequently the worst singularity after the required extra derivatives is $C_G\delta (u^2+z^2)^{-1/2}$, integrable. For $1<|z|\le1/\delta$ with $|u|\le2$, the worst tail is $C_G\delta/|z|$. For $|z|>1/\delta$, the changes and required derivatives are bounded by $C_G(1+|z|)$ after removing the $u$ factors; integration against the kernel costs $O_G(\delta)$. As in (L5), all remaining derivatives and the Hölder comparison use simultaneous translation, and the heat kernels are contractions.

For the scaled remainder in (D2) and its transverse derivative one works on the circle itself. In the old estimates only the term with $b/\delta$ in place of one $u$ requires comment. Its derivatives satisfy the corresponding $C|z|^{1-j}$ bounds up to the fixed half period, with constants depending on $\ell,p_0$. This preserves the integrable local order and gives at worst the same logarithm in the far integral, since the $k_0$ remainder has decay $C\delta/|z|^2$. These are operator estimates, independent of the number of frequencies.

Therefore the projected differential equals (J4) up to
$$
    C(p_0)/G+C_{G,p_0}\delta(1+|\log\delta|)
                 +C_{G,p_0,N_0}\delta^{N_0-q}.
$$
The Schur correction from the finite rows obeys (L5) §4, since the physical boundary products are still $O_G(\delta^4)$ in $L^1$ and the room calculation is unchanged. First fix $G$ large enough for the term independent of $\delta$ to cost less than a quarter of the reciprocal inverse bound in (J4). The rest is small with the original choice order. The trial-field differential on $\ker\Pi_\delta$ and the lifting used there are unchanged. The proof after (L5), with $p_0$ among the fixed translated coefficients, now gives a true smooth finite body. Its local field and graph are arbitrarily close in physical $C^3$ to the comparison jet and the reference wall. On the wall the normal derivative of a zero-trace field is its graph-coordinate $A$ derivative times a smooth metric factor equal to one on the seam; the shape pullback is also arbitrarily close in $C^3$ to the identity. This gives (TW1), including the indicated tangential derivative. In particular the degree is preserved by a nonvanishing straight-line interpolation of the slopes.

## 4. The independent obstruction

Suppose the far fields agree. The physical exterior field then agrees with its reflection on the common exterior. At every seam point the full Taylor series is invariant under $A\leftrightarrow U$, by smooth one-sided differentiation from the visible sector. Write the wall as $A=\beta(S)U^2+O(U^3)$. The field is zero there and has zero gradient on the seam. Its expansion through transverse order three is
$$
 h A U+d(A^3+U^3)+e(A^2U+AU^2),\qquad d=-\beta h.
$$
Indeed there are no pure squares by the wall and symmetry. In the metric (D1), the coefficient of $A+U$ in the equation now gives $6d+2e+b_0 h=0$; all tangential terms are of order at least two. Thus $e=(3\beta-b_0/2)h$. Graph normalization of the normal derivative contributes a factor $1+O(U^2)$, and substituting the graph into the $A$ derivative yields $q=hU+eU^2+O(U^3)$. Consequently
$$
          \Im\!\left(\overline{\partial_U q}\,
                               \tfrac12\partial_U^2 q\right)=0
                             \quad\text{on }\Gamma .              \tag{TW3}
$$
But (TW1), with the approximation as accurate as necessary for fixed $G$, makes this expression strictly positive at every seam point. This is independent of any condition at a far plate or any choice of real projection. In particular the preceding winding construction alone cannot give a match.
