# A signed vortex obstruction and its exact physical countertest in a blind annular chamber

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any prescribed \(k>0\) and direction \(d\). Use one incident plane \(e^{ikd\cdot x}\) of coefficient one, outgoing correction with coefficient \(e^{ikr}F/(4\pi r)\), and the full complex \(F\). All final bodies have bounded connected open material, connected complete smooth compact one-sided embedded wall and connected own exterior. In the theorem \(A\) is rotationally invariant about an axis parallel to \(d\), and **meets the axis in its material**. No symmetry, topology or joint-fluid connectivity is assumed for an original competitor.

Use meridian coordinates \((r,t)\), where \(r\) is cylindrical radius and \(t\) is oriented along \(d\). Extend the true total \(U=U_A\) by zero through the body, put \(J=\Im(\bar U\nabla U)\) in the fluid and zero elsewhere, and set
\[
                     S(r,t)=\int_0^r xJ_t(x,t)\,dx .
\]
Orient meridian loops counterclockwise in \((r,t)\).

* Any full-column rival protruding outside \(\bar A\) requires an **isolated** zero of the physical meridian total at positive radius, with strictly positive local winding and **strictly negative** \(S\) at that zero. It can be chosen at a global minimum of \(S\). Thus one only has to check the sign of \(S\) at the isolated positive-index meridian zeros to exclude protrusions. If some patch of the wall of \(A\) has no analytic subpatch, absence of such a zero proves uniqueness against every original rival.
* For each \(N\ge1\) there is a smooth axially symmetric original body diffeomorphic to a ball, meeting the axis, that is uniquely identifiable against all original rivals at the prescribed experiment and nevertheless has at least \(N\) regular meridian zeros of index \(+1\) with \(S<0\), alternating in height with at least \(N\) regular meridian zeros of index \(-1\) with \(S>0\). These generate whole regular vortex circles. The strict signs concern the true cumulative axial current, including the weight \(r\). No independent incident data are used to create either quadrature.

## Proof

**Stream sign at a missing face.** The total is axially symmetric by direct uniqueness. Its extended current has zero distributional divergence by the zero wall trace. It is continuous and piecewise smooth, and the formulas
\[
               S_r=rJ_t,\qquad S_t=-rJ_r                               \tag{1}
\]
follow by integrating the cylindrical divergence identity. In particular \(S=0\) on the whole closed material, by its connectedness and contact with the axis. At infinity \(J_t=k+O((r^2+t^2)^{-1/2})\) from the differentiated outgoing potential. For \(|t|\) sufficiently large \(S>0\) for all \(r>0\); for large \(r\) and bounded \(t\) it is \(kr^2/2+O(1+r)\). Thus negative infima are attained in the positive-radius fluid.

Let \(B\) be a protruding rival. By Rellich and continuation the two totals agree on the unbounded joint fluid \(E\). In particular \(U_B\) is annihilated near infinity by the axial rotation generator, which commutes with Helmholtz. This extends to all its connected own fluid. At its wall the generator is tangent wherever the normal derivative is nonzero, a dense set by Cauchy uniqueness. Thus the complete wall and material of \(B\) are invariant under the rotations. The corresponding streams agree on \(E\) by (1), with the constant fixed near infinity on the axis. The value of \(S_B\) on the material of \(B\) is a constant \(c\).

We justify \(c=0\), including a possible toroidal \(B\). If \(B\) contains \(\bar A\) or just \(\bar A\subset\bar B\), it meets the axis. Otherwise both solids protrude. Their closures must intersect. Indeed for disjoint closures the joint exterior is connected by bypassing each solid in disjoint connected exterior collars (perturb paths to meet the walls transversely). The fields would then glue to an entire field differing from the plane by an entire outgoing solution, impossible on either wall. Hence \(\bar A\cup\bar B\) is connected. In the one-point compactification the complement of \(E\cup\{\infty\}\) is connected since each bounded joint-fluid component has boundary on that union. Its intersection with the connected closure of \(E\cup\{\infty\}\) is the connected frontier \(\partial E\). Here we used unicoherence of the sphere; directly, if the intersection of the two closed connected sets covering \(S^3\) splits in two disjoint nonempty compact sets, map the first closed set constantly to 1 and the second by \(\exp(2\pi i f)\), with continuous real \(f\) equal to 0 and 1 on those two sets. A real lift on \(S^3\) must be constant on the first and differ from \(f\) by a constant on the second, a contradiction. Each wall has a relatively open exposed patch of \(\partial E\) outside the other closed solid: take a path in the other own exterior from the protrusion to infinity and the last exit from the closed protruding solid. Thus the connected frontier covered by the two closed walls has a point common to both. Equality of the continuous streams there gives \(c=0\).

On an exposed patch of \(B\) in the open fluid of \(A\), \(U_A=0\), \(S_A=0\). Use an off-axis subarc, arclength \(s\) and signed normal distance \(h\). We have \(U_A=h q(s)+O(h^2)\). On some smaller subarc \(\Im(\bar q q')\ne0\), since \(q\) cannot vanish on an open arc, and a constant phase there would give a real quadrature with zero Cauchy data, contradicting the plane at infinity. By (1) the normal derivative of \(S_A\) has leading term \(\pm r h^2\Im(\bar q q')\). Thus the stream changes sign.

In the open positive-radius fluid \(S\) is real analytic. Wherever \(U\ne0\) it satisfies
\[
        \operatorname{div}_{r,t}((r|U|^2)^{-1}\nabla S)=0
\]
by the local phase gradient equation (1). It cannot be constant on any open set by analytic continuation and the behavior at infinity. A negative global minimum can therefore occur only at \(U=0\). The minimum set is locally discrete: a nonisolated point of this real analytic set would give a regular arc of minima nearby by analytic stratification. On that arc \(U=0\), so the same cubic change in \(S\) across it rules out minimality. Likewise no analytic zero arc can accumulate at that minimum, by local analytic curve selection and constancy of \(S\) along the arc by (1). Hence the minimum is an isolated zero of \(U\). Take a small disk with just this minimum and zero; a regular sublevel just above the minimum around the point lies compactly inside. On the outer boundary of its component the counterclockwise tangent is the positive quarter-turn of the outward gradient direction. By (1) the phase derivative is \( |\nabla S|/(r|U|^2)>0\) along this orientation. This gives positive local winding.

For use here and below, a distinct nested pair with the same column cannot touch. Indeed at contact of the smaller and larger smooth graphs, their nonnegative gap is \(O(|x'|^2)\). The inner body's total vanishes on both. Take a nontrivial real quadrature; it has finite vanishing order at contact by boundary strong unique continuation. In normal coordinates reflect the solution oddly and the block diagonal divergence-form coefficients evenly; they are Lipschitz uniformly elliptic, with bounded lower-order coefficient. The Dirichlet condition gives the reflected weak equation, to which strong unique continuation for Lipschitz leading coefficients applies. Its leading Taylor polynomial on the fluid side is harmonic in orthonormal coordinates, zero on the tangent plane, with a nonzero polynomial normal derivative there by Cauchy uniqueness. In an open cone of tangent directions this derivative has one strict sign throughout the segments of positive gap close to contact, by Taylor expansion and the quadratic gap bound. Hence there is an open patch of coincidence. At any relative boundary point of the interior of coincidence the gap is flat. Divide the quadrature by vertical distance from the smaller graph by integrating its vertical derivative. Restricted to the larger graph this smooth quotient vanishes in the open positive gap, hence to all orders at the chosen point by accumulation. This contradicts its nonzero leading tangential term from the normal derivative just proved. Connectedness forces equality of walls, hence of the bounded solids. Strict inner rivals are impossible if a wall patch has no analytic subpatch: the smaller body's total is analytic through it and vanishes there; some real quadrature has nonzero gradient somewhere on the patch, giving an analytic subpatch.

**A blind annular chamber.** We now construct the opposite signs in a single identifiable body. The construction stays at the prescribed \(k\); take an orthonormal frame along \(d\) with origin on the chosen axis. Choose \(0<a<b\) so the one-dimensional Dirichlet operator
\[
                    -\partial_r^2-1/(4r^2),\qquad a<r<b,
\]
has eigenvalues \(\mu_1<k^2<\mu_2\), for instance \(b-a=3\pi/(2k)\) and \(a\) large. Use real orthonormal eigenfunctions \(\phi_j\), with \(\phi_1>0\) and \(\phi_2\) positive to the left of its unique interior zero \(r_*\). Write \(\gamma=\sqrt{k^2-\mu_1}\), \(\lambda_j=\sqrt{\mu_j-k^2}\) for \(j\ge2\). Choose \(L=(M+1/2)\pi/\gamma\), \(M\) a sufficiently large integer. In a filled smooth solid of revolution \(D\) diffeomorphic to a ball and containing the indicated part of the axis, take a flat top at \(t=L\) extending beyond \(b\), with a full solid cylinder underneath extending below \(t=0\). An ordinary rounded cylinder suffices. The chamber to be excavated has rectangular meridian
\[
                             Q=(a,b)\times(0,L).
\]
At first separate it from the exterior by a zero-thickness Dirichlet roof at \(t=L\) except for a single annular opening \(I_\epsilon=(c-\epsilon,c+\epsilon)\) in radial coordinate. The sides and bottom are Dirichlet. This intermediate problem will be approximated by genuine smooth solids. For axisymmetric fields the substitution \(\psi=\sqrt r\,U\) gives
\[
                   (\partial_r^2+\partial_t^2+k^2+1/(4r^2))\psi=0 .
\]
In the chamber the Dirichlet problem is nonresonant in this sector by the choice of \(L\). Its Poisson kernel at the roof is
\[
 P(r,t;s)=\sum_{j\ge1}\phi_j(s)\phi_j(r) f_j(t),\qquad
 f_1=\sin(\gamma t)/\sin(\gamma L),\qquad
 f_j=\sinh(\lambda_j t)/\sinh(\lambda_j L)\quad(j\ge2).
                                                                    \tag{2}
\]
For \(c\) take a point of a fixed closed nondegenerate interval \(I\Subset(a,b)\), chosen after \(L\) and \(D\), such that
\[
 q(s)=\sqrt s\,\partial_t U_D(s,L),\qquad
                 \Im(\overline{q(c)}q'(c))\ne0 .                     \tag{3}
\]
This choice always exists by the same nonconstant-phase Cauchy argument on any subinterval. The two real columns of the limiting chamber solution will be \(P(\cdot;c)\) and \(P_s(\cdot;c)\).

**Two independent orders at the opening.** We give the estimates for this assertion, since mere nonzero excitation of one real mode would not suffice. On the opening let \(g\) be the trace of the transformed field and use zero extension on the rest of the roof. Matching the two outward derivatives gives
\[
                      (T_{\rm in}+T_{\rm out})g=q\quad\text{on }I_\epsilon,
                                                                    \tag{4}
\]
where \(T_{\rm in}\) is the outward chamber DtN and \(T_{\rm out}\) is the outgoing exterior DtN with outward normal of the fluid, on transformed traces. The load comes from the filled-body true field; the exterior correction has no incident wave. The conjugation by \(\sqrt r\) introduces no vertical derivative term. This weak gluing of the two variational solutions gives the Dirichlet screen solution. Traces supported on the window belong to the zero-extension \(H^{1/2}\) space, equivalently the closure of smooth compactly supported traces there (use a slight rescaling into the interval followed by convolution). Uniqueness in the axial sector follows also by radiation, exterior Rellich and continuation through the open window.

On a fixed neighborhood of \(I\) the sum of the two maps has form \(2|D_s|+B\), where \(B\) localized on both sides is \(L^2\)-bounded and its imaginary part on real functions has a smooth kernel. These are local properties of the smooth flat boundary, away from all chamber edges. For detail, the decaying half-space Poisson factor with tangential frequency \(\xi\) has principal term \(\exp(-|\xi|h)\) at inward distance \(h\). The localized elliptic Dirichlet parametrix therefore has outward DtN principal symbol \(|\xi|\); the lower terms are of order at most zero. Alternatively the symbol of the decaying normal root satisfies \(\partial_h A+A\# A-\xi^2+k^2+1/(4s^2)=0\), with first term \(-|\xi|\). Recursive solution on the two high-frequency half-lines and cutoff gives the same local parametrix modulo smooth kernels. The local problem has real coefficients. The incoming and outgoing maps have identical local parametrices and differ by a smooth kernel, by interior and local boundary elliptic regularity on correcting the cutoff errors away from the input patch. For the chamber the map is real, and the same localization applies by (2) or the local parametrix. This uses only the classical local elliptic boundary calculus and boundedness of order-zero operators.

Put \(g(c+\epsilon y)=\epsilon h_\epsilon(y)\), \(|y|<1\). On the zero-extension space \(X=\widetilde H^{1/2}(-1,1)\), \(T_0=2|D_y|\) restricted by testing on \(X\) is coercive with bounded inverse \(X^*\to X\): the homogeneous seminorm controls \(L^2\) by its interaction with the exterior of \((-2,2)\). Under rescaling (4) becomes
\[
            (T_0+B_\epsilon)h_\epsilon=q(c+\epsilon y),\qquad
 \|B_\epsilon\|_{X\to X^*}=O(\epsilon),\qquad
 \|\Im B_\epsilon\|_{X\to X^*}=O(\epsilon^2).
\]
Indeed the unitary interval scaling gives the first bound with the trace factor \(\epsilon\); the bounded kernel gains another factor \(\epsilon\) from the integration interval. Invert by a Neumann series. Write \(h_i=T_0^{-1} y^i\) for \(i=0,1\) (subscripts here are the two fixed limiting functions). After division by \(q(c)\),
\[
 \Re(h_\epsilon/q(c))\to h_0,\qquad
 \epsilon^{-1}\Im(h_\epsilon/q(c))\to \Im(q'(c)/q(c)) h_1
                    \quad\text{in }X .
\]
The second limit follows by taking the imaginary equation first, with the bounded real part and the \(O(\epsilon^2)\) imaginary operator. Parity gives \(h_0\) even, \(h_1\) odd, and coercivity gives \(\int h_0>0,\ \int yh_1>0\).

Define complex moments \(A_\epsilon=\int g(s)\,ds,\ B'_\epsilon=\int(s-c)g(s)\,ds\). Then
\[
 \epsilon^{-6}\Im(\overline{A_\epsilon}B'_\epsilon)
 \longrightarrow \Im(\overline{q(c)}q'(c))\left(\int h_0\right)
                                      \left(\int yh_1\right)\ne0 .   \tag{5}
\]
In particular these are a real basis of \(\mathbb C\) for small \(\epsilon\). Express the actual chamber field in it as \(\psi=A_\epsilon X_\epsilon+B'_\epsilon Y_\epsilon\), with real coefficients. On compact chamber strips away from the roof and bottom, including the smooth vertical sides,
\[
           (X_\epsilon,Y_\epsilon)\to (P(\cdot;c),P_s(\cdot;c))
                         \quad\text{in } C^2.                       \tag{6}
\]
Indeed Taylor expansion of (2) in \(s\) gives remainder after the two moments of size \(O(\epsilon^4)\) in real part and \(O(\epsilon^5)\) in imaginary part after division by \(q(c)\), also with the indicated spatial derivatives. The columns \(A_\epsilon/q(c),B'_\epsilon/q(c)\) have real parts \(O(\epsilon^2),O(\epsilon^3)\) and imaginary parts \(O(\epsilon^3),O(\epsilon^4)\). Cramer's rule using (5) makes both errors tend to zero. The series and all needed derivatives on these strips converge by exponential damping in (2).

**The signs in the chamber.** For a real pair \(X,Y\) use
\[
  D(X,Y)=X_rY_t-X_tY_r,\qquad
  S(X,Y)(r,t)=\int_a^r (X Y_t-Y X_t)(x,t)\,dx .
\]
For the field in (6) both the Jacobian of \((\Re\psi,\Im\psi)\) and the stream are these expressions multiplied by \(\Im(\overline{A_\epsilon} B'_\epsilon)\). The stream formula uses the solid core up to \(a\) and \(\Im(\bar\psi\psi_t)=rJ_t\). At zeros the Jacobian of the untransformed total differs only by a positive factor.

Let
\[
 W(c)=\phi_1(c)\phi_2'(c)-\phi_1'(c)\phi_2(c)<0 .
\]
Indeed \(W'=-(\mu_2-\mu_1)\phi_1\phi_2\) and \(W\) vanishes at both endpoints, hence is strictly negative in between. Its magnitude is bounded below on \(I\). For each \(t_n=n\pi/\gamma,\ 1\le n\le2N\), take small fixed disjoint strips about \(t_n\). In (2) the terms \(j\ge3\) and their first two spatial derivatives, also after differentiating in \(s\), are \(O_N(e^{-\lambda_3 L})\) on these strips uniformly in \(c\in I\). This follows from the interval eigenvalue growth \(\lambda_j\asymp j\) and polynomial derivative bounds from the one-dimensional equation. Form the real pair \(P,P_s\). The first two modes have coefficient matrix with rows \((\phi_1(c),\phi_2(c))\) and \((\phi_1'(c),\phi_2'(c))\). After inversion of this matrix and multiplication of the second resulting function by \(e^{\lambda_2 L}\), the pair differs in \(C^1\) by \(o(1)\) from
\[
           \big(\phi_1(r)f_1(t),\quad 2\phi_2(r)\sinh(\lambda_2 t)\big).
\]
This last pair has a uniformly simple zero at \((r_*,t_n)\) for either parity of \(M\). Thus \(P,P_s\) have a simple zero \((r_n',t_n')=(r_*,t_n)+o(1)\) in each strip. Quantitatively, at this zero,
\[
\begin{split}
 D(P,P_s)&=-W(c)\phi_1(r_*)\phi_2'(r_*) f_1'(t_n) f_2(t_n)
                          +o(e^{-\lambda_2 L}),\\
 S(P,P_s)&=-W(c) f_1'(t_n) f_2(t_n)\int_a^{r_*}\phi_1(x)\phi_2(x)\,dx
                          +o(e^{-\lambda_2 L}).
\end{split}
\]
These follow by expanding the two determinants, in which a mode paired with itself cancels. Both leading magnitudes are bounded below by a positive constant times \(e^{-\lambda_2 L}\). The signs are opposite since \(\phi_2'(r_*)<0\), and alternate since \(f_1'(t_n)\) does. Fix \(M\) sufficiently large first, then the filled body and \(c\) as above, then a sufficiently small **positive** \(\epsilon\). Equations (5) and (6) preserve these strict conclusions, possibly reversing both sequences together. A simple positive Jacobian gives winding \(+1\), a negative one gives \(-1\).

**Passage to a legal smooth solid.** In the closed filled material remove the open chamber together with the window through its roof. Denote by \(K\) the remaining compact material, including the screen portions. Approximate \(K\) from outside by smooth closed solids of revolution \(K_j\) with \(K\subset K_j\subset\{\operatorname{dist}(x,K)<o(1)\}\). Concretely in the meridian thicken the entire roof by a small positive distance into the chamber except at a slightly shortened opening, move the two side walls and floor slightly into the chamber as well, and round all corners within still smaller disks, keeping the initial offsets as clearance from the removed region's boundary. The straight top can be retained outside small neighborhoods of the lips; at a lip one can thicken outward as well before rounding. Equivalently take a small outer parallel offset of the solid and screen in the meridian, then smooth its finitely many joins within smaller than half the offset. Away from the annular construction use the ordinary smooth exterior collar. For offsets smaller than the fixed window and side clearances the meridian material is one disk touching the axis on a single interval: a single indentation through the roof leads to the rectangle, with no enclosed hole. Its revolution has connected full exterior and connected smooth boundary, and is diffeomorphic to a ball. Near the axis the original smooth caps or their ordinary parallel offsets are used.

For detail on convergence, truncate in a fixed large ball with the exact outgoing DtN condition for the scattered field and the corresponding fixed load for the total. Extend the variational totals by zero. The subspaces in \(H^1\) with inner Dirichlet condition are the closures of smooth functions avoiding the compact material, with no constraint at the truncation sphere. For the limit screen this is also the trace-zero space used in (4): on smooth open faces this follows by ordinary local trace density on either side. The finitely many edge circles are removable for this density argument by logarithmic distance cutoffs with energy \(O(1/|\log\delta|)\) in tubular neighborhoods, first truncating real and imaginary values to bounded ones. The same reasoning covers the rectangular edges. Restrict to the invariant sector by rotation averaging. All approximating spaces are contained in the limit space, and every smooth test avoiding \(K\) belongs eventually to them. This gives the weak limit condition and strong approximation by a diagonal sequence. The common variational form satisfies a Gårding bound by a positive multiple of the \(H^1\) norm squared less a constant times the volume \(L^2\) norm squared, by the outgoing sphere DtN (its real part is nonpositive, also seen from the decreasing modulus of each spherical Hankel radial factor). A sequence with unbounded norm could be normalized to have unit norm; weak compactness, the test approximation and volume compactness would give a homogeneous limit, zero by exterior Rellich and continuation through the window. The Gårding bound then contradicts normalization. The same argument with the fixed load yields weak convergence to the unique screen total, and strong convergence by subtracting strong test approximants of that limit and using the Gårding bound. Thus we have smooth convergence in compact fluid neighborhoods of the simple zeros by interior estimates. The streams converge there too: strong \(H^1\) gives local \(L^1\) convergence of the zero-extended three-dimensional currents, hence \(L^1\) convergence of the radial integrals on compact meridian rectangles by Fubini with weight \(r\). Together with local uniform convergence of their gradients from (1) this gives uniform convergence near the selected zeros. For large \(j\) all zeros and strict sign tests persist on the smooth body.

Finally these finite strict tests persist under small smooth rotational graph perturbations, by the same local convergence of fields and streams, or ordinary domain perturbation. We include below the rotational variation argument giving arbitrarily close smooth profiles with no positive-radius common zero arc of their meridian total and with no analytic subinterval on a fixed wall subarc. The absence of common zero arcs gives connectedness of the nonzero set. A protrusion would give a bounded nonzero component: the total vanishes on the frontier of \(E\) in its own fluid, and a nonzero component meeting the protrusion cannot reach infinity. Thus only containment is possible. The contact and nonanalyticity argument above excludes every distinct contained competitor. This supplies the claimed genuine identifiable body.

**Rotational variation argument.** We reproduce the relevant derivation from the earlier rotational shape Hessian argument, using the no-arc conclusion here. The axis is fixed and the body ranges over small smooth rotational graphs supported on a fixed meridian patch with positive radius. The two signs below refer to incidence along the axis.

Use cylindrical variables \((r,\phi,z)\) and keep the axis fixed. For either axial plane the actual total \(U\) is invariant in \(\phi\). Fix two distinct positive-radius meridian receiver points in the fluid. Their rotation orbits are two disjoint compact circles. Write \(F=(U(x_1),U(x_2))\), evaluated at any representatives of the two orbits. Let \(G_i\) be the outgoing three-dimensional Dirichlet Green function averaged over the uniform probability measure on the \(i\)-th orbit as its first argument. These functions are smooth away from the rings and the wall has smooth Dirichlet traces. Their distributional Helmholtz sources are the two ring measures with a common nonzero normalization. The meridian exterior minus the two points is connected: the actual exterior minus the axis and both rings is path connected by a small path perturbation in an open three-manifold away from finitely many closed smooth curves. Project it to the positive-radius meridian. Write \(q=\partial_\nu U,\ P_i=\partial_\nu G_i\), with normal into the fluid. For real, axially invariant wall normal controls \(h\) supported on the movable subarc, differentiation in a straight normal graph gives
\[
 DF_i[h]=-\int hqP_i\,2\pi r\,ds,\qquad
 D^2 F_i[h,h]=\int P_i\{2h\Lambda(hq)+Hh^2q\}\,2\pi r\,ds .
\]
Here \(s\) is meridian arclength, \(\Lambda\) the outgoing normal derivative for invariant Dirichlet data and \(H=\operatorname{div}\nu\). These follow by differentiating the actual zero boundary value, using \(\partial_\nu^2U=-Hq\), and representing the derivative fields by Dirichlet Green's formula. Smooth dependence in a finite-dimensional smooth graph family, \(k>0\), and receiver positions away from the wall follows by a compactly supported change of variables and smooth inversion of the exterior boundary value problem on a truncated ball with the outgoing DtN boundary condition, followed by regularity.

Let a nonzero real covector \(l(Z)=\Re\sum c_iZ_i\) annihilate all first derivatives. Put \(P=\sum c_iP_i\). Then \(\Re(Pq)=0\) on the subarc. Both traces are nonzero on some common open subinterval because neither can vanish on an open subinterval. Zero Cauchy data on the associated open surface imply unique continuation, conflicting with the incident plane or the ring source. A nonzero ring is nonremovable even in the sense of distributions: its single layer has a nonzero logarithmic coefficient in distance to the ring; this follows by integrating the \(1/(4\pi |x-y|)\) kernel along a regular arclength parametrization locally. The remaining incident-plane and smooth Green corrections are bounded there. On a smaller interval write \(q=|q|e^{i\theta},\ P=ib\bar q\) with real smooth \(b,\theta\). Neither \(b\) nor \(\theta\) is constant on any subinterval. The former would equate the actual ring-field combination with a constant times \(\bar U\) by zero Cauchy data and continuation to a ring with nonzero weight. The latter would force a real quadrature of \(U\) identically zero by the same argument, conflicting at infinity with the true plane and decaying scattered field. Thus \(b'\theta'\ne0\) somewhere in the common interval.

We compute the singular part of the **restricted** Hessian. The meridian unknown \(\psi=\sqrt r\,U\) satisfies \((\Delta_{r,z}+V)\psi=0\), \(V=k^2+1/(4r^2)>0\). Localize on the subinterval away from the axis. Choose boundary conformal coordinates \((s_0,n)\), \(n>0\) in the fluid, with conformal length factor \(a>0\). They can be obtained by taking a positive harmonic function zero on this local boundary with nonzero inward derivative by Hopf's lemma and taking its harmonic conjugate in a small simply connected patch. The functions are smooth up to the smooth arc. Then the Euclidean normal derivative on the arc is \(a^{-1}\partial_n\), meridian arclength is \(a\,ds_0\) and the conjugated equation is \((\partial_n^2+\partial_{s_0}^2+W)\psi=0\), \(W=a^2V>0\). The normal derivative of the conjugating scalar contributes only a real multiplication term to the original map, which vanishes in the covector Hessian because \(\Re(Pq)=0\). The curvature term vanishes likewise. Consequently, up to a common positive factor, the Hessian form is
\[
  2\Re\int i b\bar Q\,h\,T(Qh)\,ds_0,\qquad Q=\sqrt r\,q,
\]
where \(T\) is the localized Dirichlet-to-\(\partial_n\) operator of the conjugated equation. Only the diagonal singularity will be used. Away from the arc endpoints and after local cutoffs, the imaginary part of its kernel is smooth; bilinear symmetry holds modulo smoothing by Green reciprocity, or exactly after taking corresponding cutoffs on both sides. These facts also follow by restriction of the symmetric outgoing three-dimensional kernel with the indicated surface weights, followed by conjugation. Outgoing and incoming boundary parametrices agree modulo smoothing for this real elliptic problem.

For clarity, the real symmetric part \(L\) has symbol in these conformal coordinates
\[
 -|\xi|+\frac{W(s_0,0)}{2|\xi|}+S^{-2}
\]
microlocally at nonzero frequency. Indeed the decaying normal root in the boundary elliptic factorization is \(-|\xi|\); at height \(n\) its tangential symbol \(A\) obeys \(\partial_n A+A\# A-\xi^2+W=0\) to all symbolic orders. The root has no position or height dependence, so the order-one equation gives zero term of degree zero. The order-zero equation gives the displayed degree-minus-one coefficient. This uses just the local elliptic parametrix: solve recursively on each half-cone and use the decaying root for the Poisson extension; interior and outgoing boundary conditions change a localized parametrix only by a smooth kernel. Tangential cutoffs can be taken identically one around the computation point.

Writing \(Q=u+iv\), the symmetric operator of the covector form modulo smooth kernels and a fixed nonzero scalar factor is
\[
  M_v[[M_b,L],M_u]-M_u[[M_b,L],M_v].
\]
This follows by expanding the two real quadratures and transposing multiplication and \(L\). On either one-dimensional half-cone the leading term \(-|\xi|\) is linear in \(\xi\), so its double commutators are smoothing locally. The next coefficient contributes the degree-minus-three symbol, up to sign,
\[
 W(s_0,0)|\xi|^{-3}\,b'(s_0)\,|Q|^2\theta'(s_0).
\]
Indeed \(\partial_\xi^2(1/(2|\xi|))=|\xi|^{-3}\) and \(uv'-vu'=|Q|^2\theta'\). Lower coefficients give order at most minus four. The displayed symbol is nonzero somewhere. A localized symmetric finite-rank form with smooth outputs on smooth inputs would have smooth finite-sum kernel (use a smooth orthonormal basis for its range and symmetry). Hence \(lD^2F\) has infinite algebraic rank on the available real controls. Its symmetric restriction has nonsingular subspaces of arbitrarily large finite dimension by successively selecting vectors of nonzero square in the orthogonal complement of the preceding subspace.

Here are the parameter counts to turn this computation into a simultaneous assertion. In the positive-radius meridian half-plane choose two parallel horizontal or vertical lines with distinct rational transverse coordinates, intersected with that half-plane; take one point on each. For each choice of axial sign the parameters \(z=(t_1,t_2,k)\) have dimension three, where \(t_i\) are receiver coordinates on those lines. Unit real covectors have dimension three. On compact configuration sets separated from the axis and the current wall and lying in the own fluid, at the base graph choose, for each \((z,l)\), either a control with nonzero \(lDF\), or seven controls on which \(lD^2F\) is nonsingular. A finite collection of the ensuing open tests suffices by compactness. Use all these controls in a single straight normal graph family of dimension \(N\); the tests persist near the base. For the seven-control tests the functions \(lD_aF[h_i]\) have full rank seven in the corresponding parameter directions. Their simultaneous zero set in \((a,z,l)\) has dimension \(N+6-7<N\), so its projection to \(a\) has measure zero locally, also over a countable cover. Together with the first-derivative tests this excludes any loss of rank of \(D_aF\) on the compact, for almost all small \(a\). On the open full-rank locus the equation \(F=0\) in \((a,z)\) has codimension four and projects to another measure-zero set. Thus one can avoid all simultaneous zeros on the compact with arbitrarily small controls. Use countably many bounded configuration sets with \(k\in[1/j,j]\), \(|t_i|\le j\), and both radii and distances to the closed body at least \(1/j\). To obtain density for the moving obstacle use the enlarged base compact with clearance \(1/(2j)\), valid for small graph perturbations by Hausdorff continuity and ambient isotopy; openness follows by compactness and smooth dependence. Intersect the open dense conditions, the line choices and the two signs. Any regular meridian zero arc would meet two rational parallel lines by a coordinate projection containing an interval. Thus none exists.

The meridian total is real analytic off the axis in the fluid. The local real-analytic zero set of its two real components in the plane is locally discrete if it contains no regular arc (local real analytic stratification, with two-dimensional strata excluded by unique continuation). Removal of such a set preserves path connectedness of the open meridian fluid. Lifting meridian paths and using rotations yields connectedness of the nonzero positive-radius fluid set. Any nonzero point on the axis joins it in a small fluid ball of nonzero values.

Finally one can intersect the residual conditions above with the residual local shape condition that a fixed off-axis meridian subarc has no real-analytic open subinterval. In a Cartesian graph chart this follows by excluding countably many bounds \(|f^{(n)}(s)|\le m^{n+1}n!\) for all \(n\) at prescribed dense interior centers \(s\): each closed bound set has empty interior by varying a higher jet with a compactly supported bump preserving the prescribed finite norms. If another realizer were strictly inside, its actual analytic total in a neighborhood of that arc's rotated wall would vanish there by Rellich. Its normal derivative cannot vanish on the whole open wall, by zero Cauchy data and continuation. On a smaller piece a real quadrature has nonzero normal derivative, so the zero wall is analytic by the implicit function theorem. Intersecting the wall with a transverse meridian gives a real analytic subinterval there. This contradiction proves the final claim.

