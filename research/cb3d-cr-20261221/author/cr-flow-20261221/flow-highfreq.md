# What a fixed-envelope descent estimate cannot promise

Author calculation for CR Section VI. These obstructions concern a full neighborhood of a hypothetical physical zero. They do not exclude a selected path, an estimate on a smaller constrained family, or existence of that zero. CB stays OPEN.

## H1. Statements and coordinates

Take the CR one-room geometry. The legal material \(A\) has smooth connected boundary made up of the open buried wall \(I\), an edge \(\Gamma\), and the exposed face \(M\Sigma\), where \(M\) reverses \(x\). The connected bounded Lipschitz room \(Q=MA\setminus\overline A\) lies in \(x<0\). Its two smooth faces \(I,\Sigma\) meet orthogonally at the smooth closed edge. The exterior of the envelope has boundary \(\Sigma\cup M\Sigma\cup\Gamma\), and \(G_A\) consists of that exterior, \(\Sigma\) and \(Q\). Fix the envelope and the two real inputs \(g_1,g_2\in L^2(\Sigma)\) from its actual unit plane wave \(e^{iz}\) at \(k=1\). At least one is nonzero, since if the exterior pressure and value both vanished on an open patch, extension and continuation would contradict the incident wave at infinity. Fix \(C=R+iH\) with \(R,H\) real symmetric bounded on \(L^2(\Sigma)\) and \(H\ge c\,\mathrm{Id}\), \(c>0\), using complexification.

Use normal graph height over \(I\), positive in direction of the outward normal of \(Q\). For each integer \(r\ge1\) let \(X_r\) be the real closure of \(C_c^\infty(I)\) in \(C^r(\partial A)\) by zero extension, with a fixed equivalent norm from a finite smooth atlas. Write \(Q_u\) for the room at graph \(u\). For small \(u\) solve in \(Q_u\)
\[
 (-\Delta-1)v_j=0,\quad v_j|_{I_u}=0,\quad
 \partial_n v_j+C\gamma v_j=g_j\ \text{on }\Sigma,
\]
where \(n\) points out of the room and \(\gamma\) takes the trace. Put
\[
 T(u)=(\gamma v_1,\gamma v_2),\quad
 Y=L^2(\Sigma;\mathbb C)^2\text{ as a real Hilbert space},\quad
 (a,b)_Y=\Re\sum_j\int_\Sigma\overline{a_j} H b_j,\quad
 \Phi(u)=\|T(u)\|_Y^2.
\]
The imaginary part of the weak equation gives \(\Phi=-\Im\operatorname{tr}V\) with \(V_{ij}=\int_\Sigma g_i\gamma v_j\).

Suppose \(T(0)=0\). On a sufficiently small ball in \(X_r\) the following hold.

1. There is no other zero, even in the \(C^r\) completion.
2. Smooth legal perturbations \(u_i\to0\) in every \(C^m\) can have \(\Phi(u_i)>0\) and \(T(u_i)/\sqrt{\Phi(u_i)}\rightharpoonup0\) in \(Y\). In particular
\[
 \frac{\|V(u_i)\|}{\sqrt{\Phi(u_i)}}\longrightarrow0,\qquad
 \frac{\|D\Phi(u_i)\|_{X_r^*}}{\sqrt{\Phi(u_i)}}\longrightarrow0.        \tag{H1}
\]
Any fixed finite list of bounded real-linear trace readings, including the real and imaginary parts of pressure projections, obeys the same first limit.
3. There is **no** full-ball dyadic lower bound for the slope with summable inverse cost in this same \(X_r\) norm. More precisely, fix \(s_0>0,\ s_n=2^{-n}s_0\). One cannot have numbers \(m_n>0\) with
\[
 \|D\Phi(u)\|_{X_r^*}\ge m_n
      \quad(s_{n+1}\le\Phi(u)\le s_n),\qquad
 \sum_{n\ge n_0}\frac{s_n}{2m_n}<\infty                               \tag{H2}
\]
for every smooth compactly supported graph in that ball and every \(n\ge n_0\). This remains false on any smaller open ball centered at the zero. The claim is about derivative per unit reference-chart height, as in the cost test. For a continuous curve the best directional rate per unit such height is no larger than this dual norm. A smooth neighborhood imposing only a finite number of derivative bounds contains some \(X_r\) ball intersected with smooth perturbations for sufficiently large \(r\). Thus requiring a bound of this type there simultaneously for every \(r\) also fails.

## H2. Fixed graph space and compact derivative

Here are details ensuring that the slope is computed on one space, including perturbations approaching the edge. Take smooth normal coordinates \((p,t)\) on a tube of the entire physical wall, \(p\in\partial A\), with \(t\) outward from the room on \(I\). The part of the tube over \(I\) can be tapered by a positive smooth width \(a(p)\) on \(I\), proportional to the intrinsic distance to \(\Gamma\) near it, with bounded first derivatives and small everywhere, so that \(|t|\le2a(p)\) meets neither \(\overline\Sigma\) nor \(x=0\) for \(p\in I\). Indeed orthogonality gives a positive transverse angle to \(\Sigma\), and reflection of the smooth wall sends the tangent of \(I\) across the mirror to the other wall at the edge. In a normal section to the edge the two tangent lines are perpendicular and reflected, hence at \(45^\circ\) to the mirror. Compactness gives the required linear distance bounds near the edge and positive separation away from it. Use \(I\subset\{x<0\}\) here, as follows for this one-room geometry from \(I\subset B\) and \(M\)-symmetry of the plane \(x=0\). The edge itself lies on the mirror because the reflected room is in \(x>0\) and the two rooms share the given edge.

For \(\eta\) smooth, supported in \((-1,1)\), equal to one near zero, use the ambient map
\[
 (p,t)\longmapsto (p,t+\eta(t/a(p))u(p)),
\]
equal to the identity elsewhere. This perturbation depends linearly on \(u\) in Euclidean tubular coordinates and has \(C^1\) norm of its difference from identity bounded by \(K\|u\|_{C^1}\). Indeed \(|u(p)|/a(p)\le K\|\nabla_\tau u\|_\infty\) near the edge, and the estimate first for smooth compact support passes by closure. For merely Lipschitz heights vanishing at the edge the same formula is Lipschitz, by the derivative bounds off the edge and continuity there. For small norm the fiber maps are strictly increasing and bi-Lipschitz with uniform constants. They carry \(Q\) onto the desired graph room and leave \(\Sigma\) pointwise fixed. For smooth compact support they preserve the true smooth material and its connected exterior by ambient diffeomorphism. The modified buried face stays inside \(B\) there, since the tube can also be chosen disjoint from \(\partial B\) by the same separation, and its reflection stays inside \(A\) on the opposite side. Thus the envelope really is fixed. The volume of the room remains positive.

The variational form on \(H^1(Q)\) with zero \(I\)-trace after pullback has bulk coefficients \(\det J\,J^{-1}J^{-T},-\det J\), \(J\) the ambient derivative, and unchanged boundary form \(\int_\Sigma(C\gamma v)\overline{\gamma z}\). At zero it is invertible. Indeed it differs from the shifted coercive bulk operator by compact terms using both bulk and boundary compactness into \(L^2\). In its kernel, the imaginary part makes the \(\Sigma\)-trace zero, and then the Cauchy data on any interior patch vanish. Extension by zero and Helmholtz continuation in the connected room prove uniqueness. This argument needs no spectral restriction. The pulled coefficients are analytic in a small \(X_1\) ball as \(L^\infty\) functions, by the matrix inverse series. The inverse form operator is analytic and bounded there by the Neumann series on a smaller ball. Explicitly if its value at the origin is denoted by \(A_0^{-1}\), it suffices to have \(\|A_0^{-1}(A_u-A_0)\|<1/2\). The pressure forcing after pullback is fixed.

It follows that \(T\) is real analytic on that ball. Each \(DT(u):X_1\to Y\) is compact, factoring through the bounded derivative into \(H^1(Q)^2\) followed by compact trace into \(L^2(\Sigma)^2\). In particular
\[
 \|T(u)-T(0)-DT(0)u\|_Y\le K\|u\|_{X_1}^2,\qquad
 \|DT(u)-DT(0)\|_{X_1\to Y}\le K\|u\|_{X_1}.                           \tag{H3}
\]
These bounds follow by differentiating the volume coefficients twice and using \(D A^{-1}=-A^{-1}(D A)A^{-1}\) under the above uniform inverse bound. They hold by restriction in each \(X_r\). No estimate here inverts \(DT\).

## H3. Uniqueness of the zero within the graph ball

Suppose two small heights \(u,v\) have zero cost. On \(\Sigma\) the two pairs of room fields have the same Cauchy data, with zero value and normal data \(g_j\). Their room intersection is the graph room for \(\min(u,v)\). This follows fiber by fiber in the tapered tube, where the room lies at \(t<u(p)\) or \(t<v(p)\), and elsewhere the rooms agree. The minimum is Lipschitz with small Lipschitz norm, so H2 gives connectedness and a Lipschitz graph room, also at the edge. Extension by zero across an interior \(\Sigma\)-patch applied to the differences gives equality on the entire intersection.

If \(u>v\) somewhere, take a component field \(z\) in \(Q_u\) with \(g_j\ne0\). It has zero trace on \(I_u\) and on the lower graph for \(\min(u,v)\). For the second assertion use equality of the fields on the intersection wherever \(v<u\) and the original zero trace elsewhere. More explicitly, along almost every normal fiber the \(H^1\) fields have continuous one-dimensional representatives. They agree below the lesser graph and vanish at their respective upper endpoints, proving the asserted value also at equality fibers. Define
\[
 D=\{(p,t):p\in I,\quad \min(u(p),v(p))<t<u(p)\}.
\]
We do not assume this lens has a Lipschitz boundary. Cut \(z\) to \(D\), extending by zero in the remainder of \(Q_u\), and denote the result by \(Z_D\). It is \(H^1(Q_u)\), with gradient \(\mathbf1_D\nabla z\). Indeed one can subtract from \(z\) its restriction to the Lipschitz intersection extended by zero, using the zero trace on the interior cut and the weak derivative formula for tests compactly supported in \(Q_u\). This also shows its trace on \(\Sigma\) is zero since every interior patch there has a common collar. Its trace on \(I_u\) is zero by the fiber values at the upper endpoints, using the graph trace formula. Consequently \(Z_D\) is admissible as a test in the variational equation and
\[
 \int_D|\nabla z|^2=\int_D |z|^2 .
\]
On each nonempty fiber the Dirichlet endpoint values and the one-dimensional fundamental theorem give
\[
 \int_D |z|^2\le K\|u-v\|_\infty^2\int_D|\nabla z|^2,
\]
where \(K\) is a uniform bound for the ratio of tubular densities. The graph radius can be chosen to make the multiplier less than 1. Then \(z=0\) in a nonempty open subset of \(Q_u\), contradicting \(g_j\ne0\) by continuation. Interchange \(u,v\) for the other sign. This proves uniqueness even when the comparison slice degenerates over an arbitrary contact set.

## H4. Oscillations invisible to any fixed finite trace list

Write \(L_0=DT(0)\). Its restriction to real \(C_c^\infty(J)\) for any nonempty open patch \(J\Subset I\) is injective. Indeed take a velocity \(h\) with support there. Let \(\dot v_j\) denote the derivative of the pulled-back field and \(X\) the ambient velocity from H2. The Eulerian derivative \(v'_j=\dot v_j-X\cdot\nabla v_j\) is in \(H^1\) since the field is smooth near this support by interior and smooth Dirichlet regularity. It satisfies the homogeneous Helmholtz equation in the room by differentiating on compact interior sets in the original coordinates. It has trace \(-h\partial_N v_j\) on \(I\) by the pulled-back zero trace. On a neighborhood of \(\Sigma\) the deformation is the identity, so the differentiated weak boundary equation has homogeneous Robin data with \(\gamma v'_j=(L_0h)_j\). Thus \(L_0h=0\) forces both \(v'_j=0\) by Cauchy uniqueness. If \(h\) were nonzero on a subpatch the original component with \(g_j\ne0\) would vanish with its normal derivative there, impossible by continuation. This proves injectivity and infinite rank.

Choose \(h_i\) smooth of compact support in \(J\), with \(y_i=L_0 h_i\) orthonormal in the real Hilbert space \(Y\). At each step impose orthogonality to previous vectors and, if desired, annihilation by a fixed finite list of real-linear trace functionals. Even restriction to a prescribed shrinking nonempty subpatch at each step leaves infinitely many choices by injectivity and finite codimension. Normalize the output. These are genuine concentrated perturbations. For disjoint subpatches, for instance, the previously imposed constraints are still just finitely many linear equations at each step.

Take \(a_i>0\) so small that \(a_i\|h_i\|_{C^i}\to0\) and \(a_i\|h_i\|_{C^1}^2\to0\). By (H3),
\[
 T(a_i h_i)=a_i(y_i+o_Y(1)),\qquad \sqrt{\Phi(a_i h_i)}=a_i(1+o(1)).
\]
Thus \(u_i=a_i h_i\to0\) smoothly and the normalized outputs are weakly null. Moreover
\[
 D\Phi(u)[h]=2(T(u),DT(u)h)_Y .
\]
The unit ball of \(X_1\) has relatively compact \(L_0\)-image. Pairing against the bounded weakly null outputs converges uniformly to zero on this image by finite nets. The derivative convergence in (H3) then proves (H1) first in \(X_1^*\) and by restriction for all \(r\). At this smoothly convergent sequence the change to normal velocities on the current graph has uniformly bounded constants at every fixed order. In fact a reference speed \(h\) gives current normal component \(h\,N_0\cdot N_u\) under graph identification. The dot product tends smoothly to one. For smooth compactly supported velocities the tangential part of a parametrization contributes zero to the shape derivative. Equivalently differentiate the inverse normal projection onto the reference wall to recover height speed from current normal speed by division by this dot product. Thus the slope obstruction in (H1) also holds for these current graph speeds.

## H5. Failure of every summable whole-ball slope bound

Here the distinction between the motion norm and stronger priors matters. Fix \(r\), and let a ball about zero in \(X_r\) be given, small enough for H2 and H3. Work inside a closed smaller ball of radius \(3b>0\) centered at zero. In fixed chart coordinates \(y\) around an interior point \(p_0\) of \(I\), take bumps
\[
 u_N(y)=c_N N^{-r}\rho(N(y-y_0)),
\]
where \(\rho\in C_c^\infty(\mathbb R^2;\mathbb R)\) has a nonzero derivative of order \(r\). Extend by zero. Choose \(c_N>0\) making \(\|u_N\|_{X_r}=b\), possible with \(c_N\) bounded above and below by fixed multiples of \(b\) for large \(N\). Then \(0<\Phi(u_N)\to0\).

Indeed the pulled coefficients differ from the original ones only over a tube of volume tending to zero, with uniformly bounded \(L^\infty\) difference. For each unperturbed component \(v_j\) the dual norm of \((A_{u_N}-A_0)v_j\) is bounded by a fixed constant times the \(H^1\) integral norm of \(v_j\) over that tube, which tends to zero by absolute continuity. Apply the uniform inverse bound in H2 and the trace theorem. This argument includes \(r=1\), when the coefficient sup difference need not tend to zero. Strict positivity is H3.

Suppose (H2) holds for all the smooth compactly supported heights in the ball. Define \(q>0\), continuous on \((0,\infty)\), with
\[
 q(s)\ge m_n^{-1}\quad(s\in[s_{n+1},s_n],\ n\ge n_0),\qquad
 \psi(s)=\int_0^s q(t)\,dt<\infty .
\]
For instance linearly interpolate the node values \(q(s_n)=m_n^{-1}+m_{n-1}^{-1}\) for \(n>n_0\), with \(q(s_{n_0})=m_{n_0}^{-1}\), and continue constantly above \(s_{n_0}\). Integrability at zero follows from (H2) since the adjacent dyadic lengths differ only by a factor of two. The continuous nonnegative function \(J(u)=\psi(\Phi(u))\) is \(C^1\) where positive and satisfies \(\|DJ(u)\|_{X_r^*}\ge1\) at every point of the open ball with \(0<\Phi(u)<s_{n_0}\). The estimate first holds on smooth compactly supported graphs by the chain rule and (H2), then on their completion by continuity of the derivative away from zero.

For completeness, on a complete metric space a continuous nonnegative function \(J\) and point \(x_0\) admit a point \(x_*\) with
\[
 J(x_*)\le J(x_0),\qquad
 d(x_*,x_0)\le 2J(x_0),\qquad
 J(y)\ge J(x_*)-\tfrac12 d(y,x_*)\quad\text{for every }y.
\]
To prove this set \(S(x)=\{y:J(y)+d(y,x)/2\le J(x)\}\). Choose \(x_{j+1}\in S(x_j)\) so that its value is within \(2^{-j}\) of the infimum on that set. The sets are closed and nested by the triangle inequality. The total distance is at most \(2J(x_0)\) by telescoping. The limit belongs to every set. Any \(y\in S(x_*)\) belongs to every earlier set, so \(J(y)\ge J(x_*)\) by the choices, forcing \(y=x_*\). This proves the asserted inequality directly.

Apply this on the closed \(X_r\) ball centered at \(u_N\) of radius \(b/2\), which contains no zero by H3. Start at \(u_N\). For large \(N\) the conclusion gives an interior point with \(0<\Phi<s_{n_0}\) since \(J(u_N)\to0\) and \(\psi\) is strictly increasing. Testing the last inequality in both directions gives \(\|DJ\|_{X_r^*}\le1/2\), a contradiction. This proves assertion 3.

There is a direct consequence for the proposed cost accounting. Any sequence from \(u_N\) remaining in this small graph neighborhood, having finite total \(X_r\)-length and \(\Phi\to0\), has limit zero if its closure remains in the uniqueness ball. Its length is therefore at least \(b\). More generally no such sequence can have length less than \(b/2\), since then it stays in the complete closed ball used above. Consequently a universal length budget tending to zero with the initial error fails. The obstruction applies even though there can be strict descent at every individual positive-error smooth point. It does not imply divergence of the cumulative cost on a specially chosen trajectory from one fixed starting wall.
