# Real wall control and uniqueness of the positive chamber for a fixed negative input

Author calculations for the original hidden-chamber experiment. The results below do not assert range membership for the physical exterior pressure.

## Setting

Use $k=1$ and $X=(x,u)$ with $u=(y,z)$. The bounded negative and positive rooms $Q_-,Q_+$ share an open planar interface $I$, with outward normals $e_x,-e_x$ there. Denote the non-aperture wall of the positive chamber by $\Gamma_h$. Work with connected Lipschitz chambers as in the task and with a smooth wall away from the aperture rim. We assume the union with $I$ is a Lipschitz room $Q$ whose wall is smooth through the inner rim. The examples in [the seed construction](rooms-seed.md) satisfy these conditions. We use $C_\pm$ from (3), including the stated outward signs, and the pairing $\operatorname{Re}\int_I f d$ of $f$ against an output $d$. There is no conjugation implicit in this pairing.

For completeness the mixed problem uses $H^1$ functions of zero trace on the remaining boundary and the form
\[
 \int (\nabla w\cdot\nabla\bar v-w\bar v)-i\int_I w\bar v=\int_I c\bar v .
\]
Compact interior and boundary embeddings into $L^2$ give a Fredholm problem of index zero by comparison with the coercive gradient plus mass form. The imaginary part kills the aperture trace in the nullspace, then the normal trace also vanishes. Extension by zero through an open subdisk and interior uniqueness finish the proof of invertibility. The boundary input $c\in L^2(I)$ therefore determines a unique $w_c\in H^1$, with norm controlled by $\|c\|_2$. Its output $Cc=c+2i w_c|_I$ has the same $L^2$ norm by the imaginary-part identity. Conjugating the solution gives $C\overline{Cc}=\bar c$, ensuring surjectivity. Bilinear Green pairing gives $\int f Cc=\int c Cf$. All these conclusions hold through Dirichlet resonances. They also hold on the $J$-even space when the chamber is invariant under $J(x,y,z)=(x,-y,z)$.

## Actual derivative and its real annihilator

Fix $c$ in the positive room. Let $b$ be any real $C^\infty$ normal displacement of compact support on a relatively open part $S$ of $\Gamma_h$ away from the rim, measured in the outward direction. Write $p_f=\partial_\nu w_f$ on the wall. Then
\[
             \int_I f\,(D C_+[b]c)=2i\int_S b\,p_c p_f .          \tag{R1}
\]
Indeed extend the normal velocity to a smooth vector field supported away from $I$. Pulling the mixed problem back by identity plus the field times $t$ leaves the aperture term fixed, with gradient coefficients $|\det DF_t|(DF_t)^{-1}(DF_t)^{-T}$ and mass coefficient $|\det DF_t|$. They are differentiable in the operator norm of the forms. Invertibility and the resolvent identity give a differentiable material solution. Subtracting the convective derivative, smooth on the support by local Dirichlet regularity, gives the Eulerian derivative $v$. It satisfies $(\Delta+1)v=0$, $v=-b p_c$ on the wall, $(\partial_\nu-i)v=0$ on $I$, by differentiating respectively on compact interior sets, on the pulled-back wall and in an unchanged aperture neighborhood. The derivative of the output is $2iv|_I$. The sum of boundary pairings $w_f\partial_\nu v-v\partial_\nu w_f$ is zero, namely $\int_S b p_c p_f-\int_I vf=0$. This also follows by subtracting a smooth lifting supported close to the moving patch and using the weak mixed equations. No rim regularity of general Lipschitz normal traces is needed.

Consequently the entire real annihilator in $L^2(I;\mathbb C)$ is
\[
 {\cal N}_c(S)=\{f:\ \operatorname{Im}(p_c p_f)=0 \text{ on }S\}.   \tag{R2}
\]
The same formula holds with even tests and even controls on an invariant $S$ for even $c$. If $c\ne0$, the set $\{p_c\ne0\}$ is dense on $S$ by local Cauchy uniqueness. On that set (R2) says precisely that $p_f/\overline{p_c}$ is real. It does **not** imply that this ratio is constant. The derivative on the real smooth velocities is injective for $c\ne0$. In fact a zero derivative gives zero Cauchy data of $v$ on $I$, hence $v=0$ inside, and $b p_c=0$ forces $b=0$ by density. For controls in a fixed compact subpatch the map into $L^2(I)$ extends compactly from real $L^2$ velocities. This follows from (R1), because $f\mapsto p_f$ on that subpatch is compact into $L^2$ by local smooth homogeneous boundary estimates and the $H^1$ solution bound. Injectivity gives no bounded inverse.

For the **actual** target $c=-C_-a$, $r=-a-C_+c$, each row can be evaluated without differentiating the chamber,
\[
 \operatorname{Re}\int f r
   =\operatorname{Re}\int a(C_-C_+f-f).
 \tag{R3}
\]
This uses bilinear reciprocity twice. One special row, $f_0=\overline{C_+c}$, always belongs to (R2) and
\[
 \operatorname{Re}\int f_0 r=-\tfrac12\|r\|_2^2,\qquad
 \inf_b\|r-D C_+[b]c\|_2\ \ge\ \frac{\|r\|_2^2}{2\|a\|_2}\quad(a\ne0). \tag{R4}
\]
Indeed $\|a\|_2=\|c\|_2=\|C_+c\|_2$. Thus even approximation of the *full* step by one real shape derivative fails for each nonzero residual. The missing radial component is quadratic and automatic from unitarity. It cannot defeat a nonlinear iteration on its own. For the tangential residual $r+\|r\|^2 C_+c/(2\|a\|^2)$ the remaining closure test is (R3) on those $f\in{\cal N}_c(S)$ with $\operatorname{Re}\int f C_+c=0$. This follows by real orthogonal projection along $f_0$. We have not proved a right inverse for these rows.

There is another automatic cancellation. If the fixed-point space of $C_+C_-$ comes from a real $m$-dimensional room eigenspace with orthonormal basis $\phi_j$, let $p_j$ be their real outward derivatives on $S$. For a return with $p_c=\sum\alpha_j p_j$, imposing first-order persistence of the entire resonance requires $\int b p_i p_j=0$ for all $i,j$ by (S4) of the seed construction. With these finite moment constraints, the complete annihilator is given by
\[
 \operatorname{Im}(p_c p_f)\in\operatorname{span}_{\mathbb R}\{p_i p_j\}.
\]
Indeed any linear functional vanishing on the common kernel factors through that finite moment map. For the input $f$ of a positive restriction of a room eigenmode, $C_- C_+ f=f$ by interchanging the two chambers in the matching calculation. Hence (R3) is zero **for every** $a$ on those rows. The moment conditions alone cannot separate a general target by these tests.

## Fixed negative input determines at most one returning hidden wall

Here $Q_-$, $I$ and their walls are fixed. Let $\Gamma_h$ be a smooth graph $x=F(u)>0$ over $I$, vanishing at its rim and smoothly continuing the fixed graph forming the adjoining negative wall. Assume the transverse crossing at that rim and the geometry of the prompt. For any fixed $0\ne a\in L^2(I)$ there is **at most one such graph** for which
\[
                         C_+ C_- a=a.                            \tag{R5}
\]
In particular this holds even at multiple resonances without smallness of the competing chambers. The same proof works for a fixed nonzero real quadrature of the negative room solution when its trace and same-direction normal derivative extend to real returning fields.

To check the premise, the negative solution has value and $e_x$ derivative $(C_-a-a)/(2i)$ and $(C_-a+a)/2$ on $I$. The positive input $c=-C_-a$ and output $-a$ give exactly this value and the opposite outward derivative. Thus the assembled field is in $H^1_0(Q)$ and solves the homogeneous equation there, by the trace gluing rule and cancellation in the weak form. Equivalently test first against smooth compactly supported functions, whose support avoids the boundary rim, then use density. Conversely every Dirichlet eigenfunction of $Q$ at 1 having $L^2$ aperture derivatives gives that fixed-point condition. This last regularity holds here by full local smoothness across the rim. The map from $a$ to the assembled field is injective by the negative mixed problem.

Suppose two such graphs $F_1,F_2$ return $a$. Their corresponding solutions $u_1,u_2$ coincide on the open connected overlap, since they coincide on $Q_-$ and the rest of the overlap lies beneath $\min(F_1,F_2)$ over $I$. The solutions have smooth one-sided extensions to their own walls through the rim, by smooth Dirichlet regularity on the **assembled** room. If $F_1\ne F_2$, extend the graphs into the adjoining common annular part. In the resulting connected parameter domain there is a point $u_*$ of the relative boundary of the interior of their equality set which is approached by points of strict difference. Here take the full connected domain of $I$ and a small outer collar. At every such point $u_*$ all derivatives of $d=F_2-F_1$ vanish. Choose a sequence of strict difference tending there, exchanging labels so that $d>0$ on the sequence. On the open positive set one has $u_2(F_1(u),u)=u_2(F_2(u),u)=0$, by continuity from the overlap. Taylor's formula gives
\[
 \partial_x u_2(F_2(u),u)=d(u)
   \int_0^1(1-t)\partial_x^2 u_2(F_2(u)-t d(u),u)\,dt .
\]
All tangential derivatives of the integral stay bounded near $u_*$, by smoothness up to the actual wall and the smooth graphs. Differentiating on the strict open set and taking the sequence to $u_*$ gives vanishing to all orders of $\partial_x u_2$ there. Dirichlet data and the equation then give vanishing of every jet at the smooth boundary point, since the graph is noncharacteristic. This is impossible for any nonzero real or imaginary part of the solution by the argument below. Hence the graphs agree.

For clarity, the boundary finite-order argument here repeats the method in frozen HT/author/edge.md §1. If a nonzero real solution $u$ were flat at a smooth boundary point, lift to the harmonic solution $e^\tau u(X)$ in one extra variable. Use smooth normal coordinates at the lifted wall, orthonormal at the point. The tangential-normal mixed metric coefficients vanish. Odd reflection of the function and even reflection of the tangential and normal density blocks yield a weak solution $w$ of $\operatorname{div}(G\nabla w)=0$ on a ball with $G$ symmetric uniformly positive Lipschitz and $G(0)=1_{\rm mat}$. The normal fluxes agree across the reflecting plane. Write $N=4$, $\mu=\nu\cdot G\nu$, $X_0=Gx/\mu$ with $x$ the local $N$-vector, $\nu=x/|x|$, $H=\int_{\partial B_r}\mu w^2$ and $D=\int_{B_r}\nabla w\cdot G\nabla w=\int_{\partial B_r}w\,G\nabla w\cdot\nu$. For a nonzero germ both integrals are positive at small radii by the energy identity and interior uniqueness on the original side. For almost every radius
\[
 H'=\big((N-1)/r+O(1)\big)H+2D,\qquad
 D'=\big((N-2)/r+O(1)\big)D+2\int_{\partial B_r}
                 (G\nabla w\cdot\nu)^2/\mu .
\]
For the first equation use $\partial_r\mu=O(1)$ and integrate the tangential discrepancy $G\nu-\mu\nu=O(r)$ by parts on the sphere, its tangential derivatives being bounded. For the second take the divergence of $(\nabla w\cdot G\nabla w)X_0-2(X_0\cdot\nabla w)G\nabla w$. Its volume term is $(N-2)(\nabla w\cdot G\nabla w)+O(r)|\nabla w|^2$ since $DX_0=1_{\rm mat}+O(r)$, and $X_0\cdot\nu=r$. The piecewise integrations agree across the plane because the reflected gradient and coefficients are continuous there. Cauchy–Schwarz yields $(\log(rD/H))'\ge-C$. Thus $rD/H$ stays bounded toward zero and the first equation gives a power lower bound for $H$, inconsistent with flatness.

The uniqueness in (R5) concerns a common input. Different negative inputs of two resonant rooms need not agree. For a fixed exterior shape and fixed negative geometry, a solution of $Ta=\beta$ would be unique by Cauchy uniqueness on the negative side, so (R5) would then allow at most one positive completion. Neither input existence nor wall existence follows.
