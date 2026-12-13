# One shrinking opening on an arbitrary closed wall, including any simple Dirichlet resonance

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Use the prescribed single \(k>0,d\in S^2\), incident \(e^{ikd\cdot x}\) of coefficient one and complete complex outgoing coefficient in the normalization \(e^{ikr}F/(4\pi r)\). Let \(D\) be a bounded connected nonempty open material with smooth compact connected embedded one-sided complete boundary \(\Gamma\) and connected own exterior. Make two assumptions on the filled body.

1. The nonzero set of its actual total field \(U_D\) in its own fluid is connected.
2. The multiplicity of \(k^2\) for the Dirichlet Laplacian **inside** \(D\) is zero or one.

There is an exceptional set on \(\Gamma\) contained in a countable union of smooth regular curves. Fix any point \(s\) outside this set and any \(0<\eta<1\). Use boundary geodesic coordinates centered at \(s\) with orthonormal frame. For all sufficiently small \(\epsilon>0\) take any smooth open window
\[
       O_\epsilon=\exp_s(\epsilon E_\epsilon),\qquad
       B_\eta(0)\subset E_\epsilon\subset B_1(0)\subset\mathbb R^2 ,
\]
with smooth compact rim, for example one disk. There is no uniform rim regularity requirement. The actual sound-soft screen \(K_\epsilon=\Gamma\setminus O_\epsilon\), with finite-energy Dirichlet condition, has connected nonzero set of the total in its entire fluid.

For each such fixed window there is a positive \(\delta\) so that **every original smooth solid \(A\)** with
\[
  \bar A\subset\{x:\operatorname{dist}(x,K_\epsilon)<\delta\},\qquad
            |K_\epsilon\setminus\pi_\Gamma(\bar A)|_{\Gamma}<\delta       \tag{1}
\]
is uniquely determined by its single full column against every original competitor, allowing arbitrary topology and bounded joint-fluid components. Here \(\pi_\Gamma\) is the nearest wall projection in a tube. This includes genuine positive-thickness smooth thickenings of a once-punctured wall. The same conclusion with a common tolerance holds for experiments in a sufficiently small neighborhood of the prescribed one at that fixed window. The thickness tolerance may depend on the window.

## Proof

**Interior kernels.** Let \(L=\Delta+k^2\). Use real Dirichlet data to define a real interior Poisson operator \({\cal P}\), extended complex linearly. In the simple case let \(\phi\) be the real normalized eigenfunction and \(b=\partial_\nu\phi\) on \(\Gamma\), with \(\nu\) pointing outward from \(D\). Set
\[
          L{\cal P}g=-\phi\int_\Gamma bg,\quad
          {\cal P}g|_\Gamma=g,\quad \int_D\phi{\cal P}g=0 .
\]
Indeed Green's second identity gives \(\int_D\phi Lw=\int_\Gamma(\phi\partial_\nu w-w\partial_\nu\phi)=-\int_\Gamma bg\) for \(w|_\Gamma=g\); the chosen minus sign gives Fredholm compatibility and orthogonality fixes the solution. In the nonresonant case omit \(\phi,b\) and use the usual homogeneous solution. Write \(P(x;y)\) for the kernel against surface measure. For fixed interior \(x\) this is smooth on \(\Gamma\), and in \(x\) it is real analytic, including after boundary parameter derivatives, by the equation. It is smooth up to the spatial boundary away from the pole with zero trace there. These facts follow from the ordinary or reduced Dirichlet Green function, taking minus the outward normal derivative in the pole variable. For example the reduced inverse exists on the orthogonal complement of \(\phi\), and its equation differs from the free delta equation by the smooth eigenprojection kernel.

The following independence fact will be useful. Take a smooth curve of poles \(y(\tau)\) with nonzero velocity at \(\tau=0\).
* At nonresonance the successive derivatives of \(P(\cdot;y(\tau))\) of all orders \(l\ge0\) are linearly independent on every nonempty interior open set.
* At simple resonance, where \(b(y(0))\ne0\), the same holds for the derivatives of \(P(\cdot;y(\tau))/b(y(\tau))\) of orders \(l\ge1\).

Indeed each of the indicated functions is a homogeneous Helmholtz solution. A relation continues throughout \(D\). For smooth \(h\) with zero trace and \(Lh\) flat on the boundary, Green's formula gives
\[
              \int_D P(x;y)Lh(x)\,dx
               =\partial_\nu h(y)- b(y)\int_D\phi h,                  \tag{2}
\]
omitting the last term at nonresonance. With \(h=\phi\) the two right-hand terms cancel, as required. Dividing by \(b\) in the simple case makes the last term constant. The normal derivative of \(h\) can be chosen arbitrarily smooth: prescribe it and zero value in a boundary collar, determine all further normal derivatives recursively from \(Lh=0\) to infinite order, and use smooth Borel extension. Differentiation in (2) against a flat function is legitimate. Green sections are uniformly \(L^2\) in the pole variable as the interior point varies. For the positive Dirichlet Laplacian the zero-energy kernel is bounded by the free Newton kernel, which has that bound in three dimensions. The bounded reduced resolvent and the resolvent identity on the complement of the possible eigenprojection give the same bound at \(k^2\) (the ratio of the two spectral multipliers is bounded there). Scaled local boundary elliptic estimates on balls of radius a fixed fraction of \(\operatorname{dist}(x,\Gamma)\) then bound each fixed order of kernel derivatives by a power of inverse distance, since the eigenprojection term is smooth. The highest derivative of the arbitrary normal data along a curve with nonzero velocity cannot be canceled by lower orders. This proves independence.

At nonresonance \(P(x;s)>0\) sufficiently close to the boundary pole in \(D\). To justify this even in tangential approaches, use a smooth smaller domain \(D'\subset D\) agreeing near \(s\), of diameter sufficiently small that the first Dirichlet eigenvalue exceeds \(k^2\). Such domains are obtained by closing off a small boundary chart with a smooth cap. Its Helmholtz Poisson kernel dominates the Laplace one by positivity of the inverse of \(-L\) in \(D'\), first for smooth nonnegative data and then by approximation of the pole. The latter kernel has lower bound \(c\,\operatorname{dist}(x,\partial D')/|x-s|^3\) by the standard smooth-domain estimate [S. G. Krantz, Theorem 1](https://arxiv.org/pdf/math/0608648). The two Helmholtz kernels in \(D,D'\) differ near \(s\) by a smooth function vanishing on the common boundary, hence \(O(\operatorname{dist}(x,\Gamma))\). For example multiply the smaller-domain Green function in its spatial variable by a cutoff equal to one near \(s\) supported in the common patch neighborhood. The commutator source is supported away from the pole and smooth in both variables up to the boundary for poles near \(s\); correct it by the fixed Dirichlet inverse in \(D\) and take the pole normal derivative. This proves positivity. In the simple case \(\phi\ne0\) in an interior collar near \(s\) if \(b(s)\ne0\).

**Exceptional poles.** The following conclusion is simultaneous for all nonzero tangent vectors \(v\) at a pole \(s\) outside a countable union of smooth curves. The two real fields in the applicable row
\[
 \begin{array}{c|cc}
        &u&w\\ \hline
 \text{nonresonant}& P(\cdot;s)&\partial_vP(\cdot;s)\\
 \text{simple}&\phi&\partial_v(P(\cdot;s)/b(s))
 \end{array}                                                        \tag{3}
\]
have connected joint nonzero set \(\{(u,w)\ne(0,0)\}\) in \(D\).

Here are details. On a surface any countable set of smooth scalar functions on parameter patches has only flat zeros off a countable union of regular smooth curves: at a zero of finite order a derivative one order lower has a regular zero. We always use a countable atlas. We first exclude the zeros of \(b\) when present, the zeros of the true complex exterior conormal \(q=\partial_\nu U_D\), and the zeros of the tangential form \(\Im(\bar q\,dq)\). All lie in such a union. Flatness of a conormal for a nontrivial Dirichlet solution is impossible by boundary strong unique continuation. Indeed the equation determines every higher normal Taylor coefficient; flattening in normal coordinates and odd reflection across the wall with even block diagonal principal coefficients gives a weak divergence-form equation with uniformly elliptic Lipschitz leading coefficients and bounded zeroth order term, to which strong unique continuation applies. At \(q\ne0\), flatness of the form would make a local phase constant to infinite order and give a flat real quadrature of the conormal. Every nonzero real quadrature of the total is nontrivial by the plane at infinity. Use scalar components for the exclusions.

At nonresonance take countably many implicit graphs of the regular spatial zeros of \(P\), jointly in the pole parameter \(s\) and two spatial graph coordinates \(z\), with open product chart domains and connected graph bases. Sample each at a countable dense set of fixed \(z\)'s, getting smooth height functions \(g(s)\). At simple resonance take instead countably many regular spatial nodal graph charts of \(\phi\) and sample the functions \(g(s)=P(x;s)/b(s)\) at countably many dense fixed spatial points of each graph. Include the functions \(Xg\) in the flat-zero exclusion for every coordinate vector field \(X\) and every field \(X=(-\partial_2\tilde g,\partial_1\tilde g)\) obtained from any sampled function \(\tilde g\) in the same parameter coordinates. Use common coordinates on overlaps. This is countable.

If (3) has disconnected joint nonzero set, take a component \(W\) away from \(s\), which exists by the one-sided neighborhood of nonvanishing just proved. Its interior boundary in \(D\) has \(u=w=0\). Call a regular graph chart of \(u\) active when \(w\) vanishes identically on the spatial graph for this pole. At nonresonance implicit differentiation gives \(\partial_v g=0\) on every active sample. At simple resonance the same follows by definition. If one active differential is nonzero take the rotated gradient of that sampled function as \(X\); otherwise take a coordinate field. It is nonzero at \(s\) and kills all active differentials there, since they annihilate a common nonzero tangent. The flat-zero exclusions imply \(X^l g(s)=0\) for every active sample and \(l\ge1\). Along the local flow of \(X\), at nonresonance the graph equation now gives vanishing of all fixed-spatial-point derivatives of the kernel on each active graph by the chain rule and density. At simple resonance the positive-order derivatives of the quotient vanish on all those graphs directly.

The unaccounted part of \(\partial W\cap D\) is polar for \(H^1\). Indeed on an inactive graph it is contained in a proper real analytic zero set in two spatial coordinates. At singular points of \(u\) the simultaneous equations \(u=\nabla u=0\) likewise have dimension at most one by real analytic stratification and Cauchy uniqueness. Countably many smooth curve pieces and points have zero three-dimensional capacity by logarithmic cutoffs and countable subadditivity. The indicated derivatives already vanish on \(\partial D\) away from the pole. Hence their restrictions to \(W\) are in \(H^1_0(W)\): they are smooth with bounded gradients up to \(\bar W\); truncate each toward zero by \(\delta>0\) in value, then cut away the compact polar boundary set where its original magnitude is at least \(\delta\) by cutoffs of arbitrarily small \(H^1\) norm. Smooth the compactly supported remainder and let \(\delta\to0\). All these independent functions would now be in the same finite-dimensional eigenspace on a bounded open set, contradicting (2). This proves (3).

**Opening the screen.** Work on a truncated exterior ball with the exact outgoing DtN and incident load on its outer sphere. Dirichlet screen functions have equal traces from the two sides and zero trace on the screen. This is the closure in \(H^1\) of smooth functions avoiding the screen, leaving the outer trace free: locally on the smooth faces use ordinary trace density, removing the finitely many smooth rim curves by capacity cutoffs after first truncating to bounded functions. Equivalently one can glue the exterior and interior variational solutions with common trace \(g\) supported in the closed opening, by requiring cancellation of outward derivatives on the opening. The trace space is the closure in \(H^{1/2}\) of smooth functions compactly supported in the opening, extended by zero. For smooth rims, this follows also by moving the closed opening slightly inside itself by boundary diffeomorphisms tending smoothly to the identity, then smoothing. The screen complement is connected. Rellich and continuation give uniqueness; the usual Gårding estimate with compact volume remainder gives existence by Fredholm theory.

The exterior total is \(U_D\) plus the outgoing solution of trace \(g\); in \(D\) it is \({\cal P}g+c\phi\), omitting the last term at nonresonance. Let \(T\) be the sum of the two outward DtN maps on \(g\), using the reduced operator on the interior if needed. Thus the exterior contribution uses \(-\nu\). The exact equations are
\[
                  Tg+c b=q,\qquad \int_\Gamma b g=0                  \tag{4}
\]
tested on the opening, with the \(b\) terms and constraint absent at nonresonance.

Write \(y\in E_\epsilon\) for the scaled coordinates and \(J_\epsilon(y)\) for the chart area Jacobian at \(\epsilon y\), without the dilation factor \(\epsilon^2\). Let \(X_\epsilon\) be the closed zero-extension \(H^{1/2}\) trace space of \(E_\epsilon\) in the plane. In these coordinates set
\[
 g(\exp_s(\epsilon y))=\epsilon q(s)h(y),\qquad
 Q_\epsilon=J_\epsilon\, q(\exp_s(\epsilon y))/q(s),\qquad
 \beta=\Im(dq(s)/q(s))\ne0 .
\]
In the simple case put \(B_\epsilon=J_\epsilon b(\exp_s(\epsilon y))/b(s)\), \(C=c b(s)/q(s)\). Dividing (4) by \(q(s)\) and including \(J_\epsilon\) gives
\[
             T_\epsilon h+C B_\epsilon=Q_\epsilon,\qquad
             \int_{E_\epsilon}B_\epsilon h=0 .                         \tag{5}
\]
Again remove the constraint and scalar at nonresonance. Both right-hand coefficient functions tend to 1 with \(O(\epsilon)\) errors, \(B_\epsilon\) is real and \(\Im Q_\epsilon=\epsilon\beta\cdot y+O(\epsilon^2)\).

We use the estimates on \(X_\epsilon\to X_\epsilon^*\)
\[
           T_\epsilon=T_0+O(\epsilon),\qquad T_0=2|D_y|,\qquad
           \Im T_\epsilon=O(\epsilon^3).                              \tag{6}
\]
The imaginary part is taken on real inputs. For detail, the smooth boundary Dirichlet parametrix gives the sum principal symbol \(2\sqrt{g^{ij}(z)\xi_i\xi_j}\) in the unscaled chart, where \(g^{ij}(0)=\delta_{ij}\). This follows by the decaying normal root of the principal equation in boundary normal coordinates. Lower terms are of order at most zero and locally \(L^2\)-bounded; the reduced finite-rank correction does not alter the parametrix. The exterior outgoing and incoming parametrices agree modulo smooth kernels by localization and elliptic regularity, so the imaginary part has smooth kernel. Dilation with the trace factor \(\epsilon\) gives \(O(\epsilon)\) for the order-zero part by unitary \(L^2\) scaling, and \(O(\epsilon^3)\) for a smooth kernel by area scaling. For the principal term one can use the homogeneous symbol down to frequency zero, since removing the low-frequency cutoff changes the original localized operator by a bounded order-zero term. On the fixed scaled disk the difference of the scaled homogeneous symbol times \(J_\epsilon\) from \(2|\xi|\) has order-one symbol seminorms \(O(\epsilon)\) above unit frequency by smoothness; below unit frequency its integral kernel there is \(O(\epsilon)\) by direct Fourier integration. The order-one Sobolev bound gives (6) on the unit disk and restriction gives the same constants on every \(X_\epsilon\). Only the ordinary local elliptic boundary calculus on the **closed** wall is used here.

The form of \(T_0\) is uniformly coercive: the homogeneous half-order seminorm controls \(L^2\) by interaction with the exterior of the disk of radius two. Denote its real inverse on \(X_\epsilon\) by \(R_\epsilon\), write \((f,g)_*=\int f R_\epsilon g\) for real polynomials restricted to the opening, and put
\[
 m=(1,1)_*,\qquad \bar y_i=(y_i,1)_*/m,\qquad
 M_{ij}=(y_i-\bar y_i,y_j-\bar y_j)_* .
\]
The Gram matrix for \(1,y_1,y_2\) has uniform positive upper and lower bounds, by the variational supremum formula for the inverse on nested trace spaces between the fixed disks of radii \(\eta\) and 1. A nonzero affine function is nonzero on the smaller disk. In particular \(m\) and the Schur complement \(M\) have these bounds. Equation (5) is uniformly invertible by (6) and the scalar Schur complement in the constrained case.

**Two scales of the actual interior field.** All norm errors for the scaled traces below are in \(X_\epsilon\) with constants independent of the rim. Take a subsequence along which \(m\to m_*>0,\ M\to M_*>0\). At nonresonance (5) and its imaginary equation give
\[
           h=R_\epsilon 1+O(\epsilon),\qquad
           \Im h=\epsilon R_\epsilon(\beta\cdot y)+O(\epsilon^2).
\]
The total trace integral \(a_\epsilon=\int_\Gamma g\) equals \(\epsilon^3 q(s)(m+O(\epsilon))\). Divide the interior total by this complex number. On compact interior subsets its real part tends to \(P(x;s)\), and its imaginary part divided by \(\epsilon^2\) tends to
\[
                         \partial_{M_*\beta/m_*} P(x;s).
\]
Indeed the constant term in the Taylor expansion of the real kernel gives exactly \(P(x;s)\). The linear term uses
\[
 \Im\frac{\int y J_\epsilon h}{\int J_\epsilon h}
                       =\epsilon M\beta/m+O(\epsilon^2).
\]
This follows by expanding the quotient with the two trace estimates. The quadratic remainder contributes \(O(\epsilon^3)\) to the imaginary part because the normalized trace has imaginary part \(O(\epsilon)\) in \(L^2\).

At simple resonance \(h=O(\epsilon),\ C=1+O(\epsilon)\) by comparison with \(h=0,C=1\). The imaginary equation and constraint give
\[
        \Im(h/C)=\epsilon R_\epsilon(\beta\cdot(y-\bar y))+O(\epsilon^2).
\]
Indeed the first imaginary right hand side is \(\epsilon\beta\cdot y\), with its constant projection removed by the constraint, and division by \(C\) changes \(h\) by \(O(\epsilon^2)\). Divide the interior total by \(c\). Its real part tends to \(\phi\). In the correction \({\cal P}g/c\) subtract \(P(x;s)b(\cdot)/b(s)\) from the kernel using the exact constraint. Since \(g/c=\epsilon b(s)h/C\), the imaginary part of the normalized total divided by \(\epsilon^5\) tends to
\[
                    b(s)^2\,\partial_{M_*\beta}(P(x;s)/b(s)).
\]
The factor \(\epsilon^5\) comes from trace scale, area, first kernel difference and imaginary trace order. All these limits are locally smooth in \(x\) by interior kernel regularity. In both cases the limiting vector is nonzero by positivity of \(M_*\) and the phase condition at \(s\). The two normalizations are real-invertible changes of the quadratures of exactly one field. Connectedness in (3) is available **for every such limit**, even if the openings change shape with \(\epsilon\).

**Exclusion of a trapped component.** The exterior converges smoothly on compact subsets of the filled exterior to \(U_D\). Indeed the \(H^{1/2}(\Gamma)\) norm of \(g\) is \(O(\epsilon^{3/2})\) by scaling, and the exterior correction is a bounded outgoing solution operator on this trace space. Boundary representation on a fixed large sphere gives a common far region of nonvanishing by a uniform \(O(1/|x|)\) bound for the scattered waves.

Suppose there is a sequence tending to zero with bounded nonzero components \(C_\epsilon\) of the screen totals. Each carries **two** independent real Dirichlet eigenfunctions at \(k^2\). For clarity, the true real and imaginary parts restricted to the component have zero extensions in \(H^1_0(C_\epsilon)\) in the sense of approximability there. They are of finite energy in a common enclosing ball. One may truncate their scalar values to bounded ones, then truncate towards zero to remove a neighborhood of all ordinary boundary zeros away from the screen rim. On the smooth screen faces use the continuous zero trace from each side by local boundary regularity. Near the compact smooth rim first use a capacity cutoff for the bounded truncated values. The resulting functions have compact support in the component and converge in \(H^1\) by successively removing the cutoffs and truncations (the gradient of a Sobolev function vanishes almost everywhere on its zero level). Thus the weak eigenfunction test is valid. Dependence would give a vanishing real quadrature on an open set in the connected screen complement, impossible by the unit plane at infinity.

Choose two orthonormal real eigenfunctions from this span and extend them by zero. Their squared gradient norms are \(k^2\). On the common ball pass to strong \(L^2\) and weak \(H^1\) limits \(e_1,e_2\), retaining orthonormality. Every point of the nonzero filled exterior joins infinity through a compact nonzero path to the common far region. Neighborhoods of that point therefore miss \(C_\epsilon\) eventually. The exterior zero set is volume null by analyticity. Thus the limits are supported in \(\bar D\) and belong to \(H^1_0(D)\) by smoothness.

Inside \(D\) let \(Y\) be the connected joint nonzero set in (3) from the selected subsequence, open with null complement. Every compact path in \(Y\) lies in the screen nonzero set eventually, by the local two-scale convergence. Take a closed ball in \(Y\) with nonempty interior on which one limit has positive mass. For every late index this ball meets \(C_\epsilon\) and is wholly nonzero, so lies entirely in \(C_\epsilon\). By paths in \(Y\) the same is true eventually on every compact subset of \(Y\).

We justify that the two limits solve \(Le_i=0\) throughout \(D\), even across a possible slit of the joint zero set. Let \(u_\epsilon,w_\epsilon\) be the two normalized interior quadratures just obtained, with limits \(u,w\) as in (3), allowing the indicated nonzero scalar factors. These two limits are linearly independent. At nonresonance this follows from (2). At simple resonance a first derivative of \(P/b\) along a nonzero tangent cannot be proportional to \(\phi\): a second way to see this is to choose \(h\) as in (2), so \(\int_D \phi Lh=0\), whereas the derivative acts nontrivially on \(\partial_\nu h/b\). On the fixed ball in \(Y\) this independence holds by continuation. Each eigenfunction there is a linear combination of \(u_\epsilon,w_\epsilon\) with constant real coefficients, the **same** coefficients throughout \(C_\epsilon\cap D\) since the orthonormalization was global on \(C_\epsilon\). The two by two Gram matrix on the fixed ball converges to a positive definite one, hence these coefficients are bounded. Extract convergent coefficients. On all compact subsets of \(Y\) the limits are therefore the corresponding fixed combinations of \(u,w\). This holds almost everywhere in \(D\), proving the homogeneous equation across the whole interior. The two orthonormal Dirichlet eigenfunctions contradict multiplicity at most one. This proves connectedness for every sufficiently small window of the stated class. The argument uses no uniform connection path through the shrinking opening.

**Passage to physical materials.** Fix one small window. In a fixed enclosing ball, with free trace on its sphere, the hard \(H^1\) spaces for solids satisfying (1) with \(\delta\downarrow0\) converge to the screen space in the following sense. Smooth tests avoiding the screen eventually avoid the solids, giving strong approximation for the full space by density. For weak closure take a bounded sequence of functions zero extended through the solids. On almost every covered normal fiber of \(\Gamma\) the value at the wall is bounded in square by \(C\delta\) times the integral of the squared normal derivative in the tube. Indeed there is a zero on the fiber within \(\delta\) by (1) and the one-dimensional Sobolev estimate. The projection of the closure differs from the projection of the material at most by a null set here: projecting the smooth boundary under the normal tube map, any hit confined to the boundary must be a critical value of that restriction, by transversality and the one-sided wall. Sard gives the assertion. Integrate the estimate with the bounded coordinate Jacobians. On uncovered screen points the uniform \(L^4(\Gamma)\) trace estimate and vanishing uncovered area suffice. Thus the weak limit has zero trace on the screen.

For completeness the exterior variational form on a ball of radius \(R\) is
\[
 a_k(u,v)=\int_{B_R}(\nabla u\cdot\nabla\bar v-k^2u\bar v)
                   -\langle\Lambda_k\gamma u,\gamma v\rangle ,
\]
where \(\Lambda_k\) is the outgoing sphere DtN and the total load is \(\partial_\nu p-\Lambda_k p\) on the sphere. The form has a uniform Gårding bound by the \(H^1\) norm squared minus a constant times the volume \(L^2\) norm squared, since the real part of the sphere DtN is nonpositive by the outgoing spherical Hankel multipliers. These maps are norm-continuous \(H^{1/2}\to H^{-1/2}\) locally in positive \(k\) by the smooth dependence of the outgoing sphere problem. If the solutions were unbounded along experiments tending to the prescribed one, normalization to norm one, weak closure and strong test approximation would yield a homogeneous screen solution, zero by uniqueness. Volume compactness and the Gårding bound contradict the normalization. The same reasoning for the fixed limiting load gives weak convergence to the screen solution, then strong convergence by subtracting strong test approximants to that solution and using the bound. Interior estimates and representation on an outer sphere again give compact fluid convergence and uniform nonvanishing in a common far region.

Any bounded nonzero component of these solid totals would have volume bounded below by a fixed positive number from the Dirichlet eigenfunction test and Faber-Krahn. But the screen has connected nonzero set, so the same compact path argument as above excludes all such components: their indicators tend to zero almost everywhere in the common ball since the screen and the fluid zero set are volume null. This proves eventual connectedness, also along experiments converging to the prescribed one.

Finally equality with a protruding competitor would identify the two fields on the unbounded joint fluid by Rellich and continuation. The reference total is zero on the part of its frontier in the reference fluid, by the competitor's wall condition. Nonzero points of the open protrusion could not reach infinity through the reference nonzero set. A distinct contained competitor would conversely have a bounded nonzero component in its own fluid inside the reference closure, by the same argument with roles reversed. Indeed distinct smooth one-sided nested solids have a nonempty open material difference. But \(|A|\to0\) by confinement to the tube, inconsistent with the same uniform volume lower bound. This proves (1) gives uniqueness for some positive tolerance and neighborhood of the experiment, by contradiction with a sequence of thicknesses and experiment errors tending to zero.

For a single disk opening, the remaining surface is connected with one boundary circle. A sufficiently thin two-sided neighborhood joined and rounded along that rim gives a smooth bounded material with connected complete wall (the double along the rim), connected material and connected exterior by separation. It can contain the screen and satisfy (1) with arbitrarily small positive tolerance. The screen itself has served only as a limiting problem.

