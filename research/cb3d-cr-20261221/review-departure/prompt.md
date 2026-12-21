Run_id: 20261221T122738Z_7a08189eab35. Statement: In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$.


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

. Proof:
# theorem thm:open_arm_departure

## statement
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

## proof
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

For (1), use the closed subspace of $H^1(Q_j)$ with zero trace on the buried wall. The form
$\int(\nabla v\cdot\nabla\bar u-v\bar u)+\int_{\Sigma_j}\overline{\gamma u} C\gamma v$
is Fredholm by the compact volume and $L^2$ trace embeddings on the bounded Lipschitz domain and a coercive shift of its volume part. Testing with the solution and taking imaginary parts yields
$\langle\gamma v,H\gamma v\rangle=-\Im\int g\gamma v$
for real data $g$. Homogeneous data force zero trace and normal derivative on an open interface patch, hence zero solution by extension by zero there and interior uniqueness. This proves solvability, and summing the two identities proves the asserted trace control. Here as in the question the given pressures are in $L^2$; alternatively apply the Rellich estimate in DP2 to a compactly cut off exterior total solution, whose source is supported away from the wall.

## DP2. A true solution in the common ball

Fix a phase and take real projections, writing $Z_j^\phi$ for that of the actual exterior field. The exterior total solutions in the smoothly converging charts are uniformly bounded on bounded sets in energy and converge there after identification. Indeed truncate on the fixed sphere and use its outgoing Dirichlet-to-Neumann operator. The real part of this operator is nonpositive (also follows by differentiating the squared modulus of each outgoing spherical Hankel function, a positive sum of inverse powers of the radius). The truncated variational form is coercive after adding a large mass, and is invertible by compactness, the outgoing flux identity, Rellich and uniqueness in the connected exterior. For the assertion about the squared modulus, one may check it directly: $u(r)=r h_l^{(1)}(r)$ is $e^{ir}$ times a polynomial in $1/r$ of degree $l$ with successive coefficients of alternating real and imaginary type up to a constant phase, by the elementary radial recurrence. Thus $Y=|u|^2=\sum a_n r^{-2n}$ with $a_0=1$, and
$Y'''+4(1-\lambda/r^2)Y'+4\lambda Y/r^3=0$, $\lambda=l(l+1)$, gives $a_{n+1}=(2n+1)(\lambda-n(n+1))a_n/(2n+2)$. This proves the sign. Under the indicated identifications the forms converge in operator norm and the incident data on the sphere are fixed. Uniform local boundary estimates on smaller smooth open face charts give convergence of every finite derivative there. This also proves the corresponding assertion for the pressures off the seam.

In the first two alternatives join the fields in a smaller concentric ball $B$ as a piecewise solution $u$ given by the projected $w$ and $Z_j^\phi$. The value and common-normal derivative jumps $j_0,j_1$ (inside minus outside) have $L^2$ norms at most $Ce$: in case 1 the jumps before projection are $\gamma w,-C\gamma w$, controlled through the imaginary energy identity for the two real inputs. In case 2 only a derivative error occurs. Choose $B$ sufficiently small to have first Dirichlet eigenvalue larger than two. For $f\in L^2(B)$ solve $(-\Delta-1)b=f$ there with zero trace. The prescription
$$
              \int_B R f=\int_{\Sigma_j\cap B}(j_1 b-j_0\partial_\nu b)
$$
defines an $L^2$ function with norm at most $Ce$ by the ball $H^2$ estimate and uniform smooth trace estimates (extend from the ball before restriction). Testing with compactly supported smooth $b$ proves that $W=u-R$ is a genuine homogeneous solution on $B$. Thus, for $e\le1$,
$$
 \|W\|_{L^2(B)}\le C L,\qquad
 \|W-Z_j^\phi\|_{L^2(B\cap E_j)}\le Ce.                    \tag{DP.3}
$$

In case 3 set $W=\Re(e^{i\phi} U_{A_j})$. To verify (DP.3), use the outgoing exterior correction with boundary value $U_{A_j}|_{\Sigma_j}$ extended by zero to the other arm. It is globally in $H^{1/2}$ as the trace of the actual solution on the exterior side. The $L^2$ norm of the correction on the truncated exterior is bounded by $C e$. We include details for the edge. By duality the required estimate follows if the adjoint volume solve with homogeneous Dirichlet data has inner normal derivative bounded in $L^2$ by $C$ times its $L^2$ load. The adjoint uses the incoming sphere operator, so that the outer sphere terms cancel by adjunction. For smooth walls use a smooth vector field $X$ near the wall pointing outward from the fluid with $X\cdot n\ge c>0$, zero near the sphere. It can be chosen with uniform bounds by the common graph charts and a partition of unity. Integrate the divergence of
$$
        2\Re[(X\cdot\nabla\bar u)\nabla u]-X|\nabla u|^2 .
$$
Its boundary term is $(X\cdot n)|\partial_n u|^2$ and its integral is bounded by $C(\|u\|_{H^1}^2+\|f\|_2^2)$ by the equation. For a fixed $j$ smooth the corner by replacing the minimum of two signed defining functions, positive in the fluid, by their smooth minimum. For example replace the absolute value in the minimum formula by an even convex smoothing equal to it outside $(-\epsilon,\epsilon)$ with derivative bounded by one. Use this only near the seam, where the two gradients stay transverse; it already agrees exactly near the ends of the rounding region away from the edge. The gradients are convex combinations, bounded away from zero and uniformly transverse to the chart direction. One gets smooth smaller exteriors with the same graph bounds. The smoothings converge by exhaustion in the sense that every compact interior set eventually lies inside.

The adjoint truncated inverse bounds persist in this limit. Otherwise pass to unit energy solutions with loads tending to zero, extended by zero across the moving Dirichlet walls. Weak energy and strong volume compactness give a limiting solution with zero wall trace (zero extension), satisfying the equation and incoming sphere condition by testing away from the inner wall, including near the fixed sphere, then density. Uniqueness and coercivity after a mass shift contradict the normalization. This argument works with any simultaneous sequence of $j\to\infty$ and rounding widths tending to zero by the same zero-extension argument on the enclosing ball, so the bounds needed are uniform. Existence on each smooth truncation follows as for the original one. Restrict a fixed load to the smoothings and pass to the unique solution. On compact open wall patches away from the edge the normal derivatives converge distributionally by Green's formula, giving the asserted $L^2$ bound there and hence on the union. The weak conormal is in $H^{-1/2}$ on the entire Lipschitz boundary. It has no additional term supported on the edge: flatten a surface chart and use that an $H^{-1/2}(\mathbb R^2)$ distribution supported on a line vanishes. Indeed after localization its Fourier transform is a polynomial in the transverse frequency with distributional coefficients by the structure theorem on a hyperplane (equivalently Taylor expand tests in the transverse variable through the distribution order). For compact support the coefficients are smooth in the other frequency. Any nonzero polynomial violates the weighted square integrability. This proves the dual bound and (DP.3).

## DP3. Finite order of the true boundary pressure

Suppose toward a contradiction that for a subsequence and some fixed $\gamma>0$,
$(e+\delta_j)L^\gamma\to0$. Pass to a convergent subsequence of phases, with limiting projection $u_*=Z_*^{\phi_*}$ in the exterior. It cannot vanish identically since the unit incident real projection has modulus one on an unbounded sequence of planes and the scattered correction is $O(1/r)$. The smooth function
$$
             a_*(y)=\partial_t u_*(y,h_*(y))
$$
has a nonzero derivative of some finite order $m\ge0$ at $p$. Here is a proof of the finite-order assertion.

If all jets vanished, the zero boundary value and the equation solved for the second transverse derivative in flattened coordinates would make the whole solution flat. Lift to the harmonic function $e^\tau u_*$ in four dimensions and use smooth boundary normal coordinates on the product cylinder, orthonormal at the point. Odd reflection of the lifted function and even reflection of the density-weighted inverse metric $A$ give a weak divergence form equation across the plane, because the metric has zero mixed normal entries and the fluxes agree. The matrix is Lipschitz and $A(0)=1$ in matrix notation. Below are details of the elementary frequency bound so that no boundary analyticity assumption enters.

Use $v$ for this real reflected function, $n=4$, and set
$$
 \mu=\hat x^t A\hat x,\quad X=Ax/\mu,\quad
 H(r)=\int_{\partial B_r}\mu v^2,\qquad
 D(r)=\int_{B_r}\nabla v\cdot A\nabla v .
$$
Here $\mu=1+O(r)$ has bounded derivatives, $X=x+O(r^2)$ has derivative $\mathrm{Id}+O(r)$, and $X\cdot\hat x=r$. Neither $D$ nor $H$ can vanish at a small radius by the equation, oddness and nontriviality in the connected exterior. The identities
$$
 \begin{split}
 H'&=((n-1)/r+O(1))H+2D,\\
 D'&=((n-2)/r+O(1))D+2\int_{\partial B_r}(A\nabla v\cdot\hat x)^2/\mu
 \end{split}
$$
hold for almost all radii. For the first use $D=\int_{\partial B_r}v A\nabla v\cdot\hat x$ and integrate the tangential term by parts on the sphere; the tangential part of $A\hat x$ is $O(r)$ with bounded surface derivatives. For the second integrate the divergence of $X(\nabla v\cdot A\nabla v)-2(X\cdot\nabla v)A\nabla v$. The bulk term is $(n-2)D+O(rD)$ by the derivative estimates. These integrations hold on the two smooth halves with matching interface fluxes, or by local $H^2$ regularity. Weighted Cauchy gives $(\log(rD/H))'\ge-C$. Thus $rD/H$ is bounded above as $r\downarrow0$, and integration of the first identity gives $H(r)\ge c r^K$ for some finite $K$. This contradicts flatness.

Choose a fixed unit direction $\xi$ with $\partial_\xi^m a_*(p)\ne0$, by polarization (arbitrary for $m=0$). If $L$ remains bounded, (DP.3) yields a genuine limiting Helmholtz field across the ball agreeing with $u_*$ in the exterior by interior compactness. In this case the two graph identities already contradict the nonzero derivative as detailed in DP5.

## DP4. Analytic smallness on a continued comparison graph

Now $L\to\infty$. All ball and graph neighborhoods below are fixed and can be shrunk finitely often. Every derivative of $W$ of fixed order is bounded by $C_k L$ on a smaller ball. There are holomorphic bounds $C L$ on a fixed complex neighborhood of a still smaller closed ball. For example lift by $e^\tau$ and use the interior Poisson formula on four-dimensional balls of fixed radius, first bounding the real values by the volume norm. The Poisson kernel extends holomorphically on a fixed small complex ball about the center uniformly in the integration point.

On the exterior side up to its boundary, for every fixed $k$
$$
                  \|W-Z_j^\phi\|_{C^k}\le C_k L^{-\gamma/2}      \tag{DP.4}
$$
locally for large $j$. Interpolate the $L^2$ bound in (DP.3) with any fixed high Sobolev norm bounded by $C_s L$. Use smooth local graph charts and cutoffs, Sobolev interpolation up to the boundary and embedding to $C^k$. The weight of the high norm may be arbitrarily small by increasing $s$. In particular all fixed derivatives of $W$ remain uniformly bounded on the closed exterior side in the smaller charts.

Write $N=\log L$. This boundedness remains true for every fixed derivative on vertical segments extending **inwards** a distance $2N^{-3}$ from the actual graph. Use the fixed holomorphic neighborhood and Taylor approximate any such derivative in the vertical variable on a segment $[-a,a]$ centered at the graph, to degree $n=\lceil C_1 N\rceil$. Here $a>0$ is fixed sufficiently small, and the error is bounded by $C L 2^{-n}$, so it is small for large fixed $C_1$. On $[0,a]$ the polynomial is uniformly bounded. A polynomial $P_n$ with this bound is bounded at $-d$ by
$$
         C\exp(n\,\mathrm{arcosh}(1+2d/a)).
$$
Indeed after rescaling to $[-1,1]$ apply the maximum modulus principle to $\zeta^{-n} P_n((\zeta+\zeta^{-1})/2)$ for the rescaled polynomial on the exterior of the unit disk, including infinity. This proves the assertion since $n\sqrt d$ is bounded. All estimates are uniform in the base point. In particular each fixed derivative of $W$ at those inward points differs from its value on the actual graph by $O_k(N^{-3})$ by using the next derivative. The corresponding assertion in the outward direction follows directly from (DP.4).

On the comparison graph let $A_j(y)=W(y,P(y))$. It has a holomorphic bound $C L$ on a fixed complex neighborhood of $p$. On $D$ near $p$ it is bounded by $C L^{-\gamma/2}$ by (DP.4), the zero trace of $Z_j^\phi$ and the derivative bounds just proved since $\delta_j=o(L^{-\gamma})$. In fact on a fixed real neighborhood of $p$, **on both sides** of $\partial D$,
$$
                     |A_j(y)|\le C L^{-\gamma/4}.                 \tag{DP.5}
$$
Take short radial segments of the disk of a fixed length $a_1>0$ ending at boundary points near $p$. Take $a_1$ small enough that the Taylor estimates with base $2$ used above apply also to $A_j$ on these segments and their extensions of the same length. With $C_1$ now sufficiently large depending on $\gamma$ the Taylor error is at most $L^{-1-\gamma}$. The polynomial bound gives (DP.5) on a sufficiently short fixed extension of each segment, since $n\le 2 C_1 N$ and the inverse hyperbolic cosine tends to zero with extension length. These segments cover the desired neighborhood, using only analyticity of the **comparison** graph.

## DP5. Comparison with the actual wall

On the set where $|h_j-P|\le 2N^{-3}$ use
$$
 B_j(y)=\int_0^1 \partial_t W(y,h_j(y)+s(P(y)-h_j(y)))\,ds.
$$
There is a fixed smaller neighborhood of $p$ where
$$
                  |\partial_\xi^m B_j|\ge c_0>0                  \tag{DP.6}
$$
on this set for large $j$, with fixed sign. Indeed along any sequence tending to $p$ in this set the derivatives through order $m+1$ of $W$ at the intermediate points converge uniformly in $s$ to the exterior jets of $u_*$ by (DP.4), the vertical estimate and smooth chart convergence. All derivatives through order $m$ of the interpolated graph there converge to those of $h_*$ at $p$, since $h_*-P$ is flat there. The chain rule gives the nonzero limit from DP3. This sequential property gives (DP.6) on a fixed neighborhood by contradiction.

Inside it choose a fixed point of departure of $h_*$ as close to $p$ as necessary. On the straight path from $p$ to that point, for sufficiently large $j$ the difference $|h_j-P|$ attains $H=N^{-3}$, starting below $H/2$. Center a planar ball of radius $c H$ there, choosing $c>0$ sufficiently small by the uniform first derivative bounds so $H/2\le |h_j-P|\le 2H$ on the ball. By (DP.4) on the actual wall and (DP.5),
$$
           |B_j|\le C H^{-1} L^{-\gamma/4}.
$$
But (DP.6) implies $\sup |B_j|\ge c' H^m$ there, by taking the $m$-th forward difference with step $cH/(2m)$ in direction $\xi$ starting at the center and writing it as the iterated integral of the signed derivative. For $m=0$ use (DP.6) directly. This contradicts $H=N^{-3}$.

In the bounded-$L$ case use the limiting homogeneous field from DP3 for $W$. Its trace on the comparison graph vanishes identically near $p$ by analyticity since it vanishes on the disk. The actual graph trace also vanishes. The same integral defining $B_j$ on these limiting graphs has a nonzero directional derivative of order $m$ at $p$. Yet it must vanish on every open subset where the two graphs differ, with such points arbitrarily close to $p$. This contradicts continuity of that derivative. The proof of (DP.2) is complete.


Use AGENTS.md to verify the above proof for the statement.