# Point kernels on a general analytic wall and the point-source columns of a fixed matching pair

**Independent audit, 2 December 2026.** The complex source variables on a general three-dimensional analytic wall distinguish a point kernel from finite target jets at all other points. A matched original plane supplies one fixed observation direction for point sources. For any unequal original matched pair the full point-source columns can in fact agree at only finitely many exterior sources. Their total orders of agreement are bounded by the Dirichlet multiplicity of every comparison chamber. A strict nested lossless boundary model on an arbitrary analytic body shows directly how the whole plane column can match while nearby point-source columns differ.

## 1. Two characteristic curves on the complexified wall

Let \(M\subset\mathbb R^3\) be a smooth real analytic embedded surface near \(a\in M\). Use the complexification of this germ. Put \(Q_c(y)=(y-c)\cdot(y-c)\), with bilinear dot product, for a target \(c\in\mathbb C^3\). Consider the source germ of the three-dimensional free outgoing Green kernel
\[
              \Phi(y,c)=\frac{e^{ik\sqrt{Q_c(y)}}}{4\pi\sqrt{Q_c(y)}}.
 \tag{1}
\]
Fix a physical branch for the diagonal real target \(c=a\), and any finite branch determinations at the other targets. On a real two-dimensional open sector of \(M\) near \(a\), the trace \(\Phi(y,a)\) cannot be a finite sum of target derivatives, of arbitrary finite orders, of kernels (1) with targets \(c_j\ne a\), plus a source remainder holomorphic on the complexified wall through \(a\). The same result holds with arbitrary single-valued holomorphic **source coefficients** on those derivatives and a nonzero holomorphic coefficient on the diagonal kernel. It therefore applies modulo the real analytic wall's complexified defining ideal. Subtraction of an analytic regular part of any of the kernels preserves the conclusion if its indicated finite target derivatives remain holomorphic in the source at \(a\).

**Proof.** A real tangent orthonormal graph \(y=a+(s,t,h(s,t))\), \(h(0)=0,\ Dh(0)=0\), gives \(Q_a|_M=s^2+t^2+h^2\). Its critical point on the two-dimensional complex wall has nondegenerate Hessian. Holomorphic Morse coordinates give \(Q_a|_M=uv\), after an invertible local complex linear change of the two squares. Its branches \(u=0\) and \(v=0\) have distinct tangent lines spanning \(T_aM_{\mathbb C}\). If \(Q_c\) vanished on both branches, its value and its derivative on both tangent lines at \(a\) would vanish. Hence \((c-a)^2=0\) and \(c-a\) is orthogonal to \(T_aM_\mathbb C\). The complexified normal line is spanned by a real unit vector and has no nonzero null vector. Thus \(c=a\).

Each other \(Q_{c_j}|_M\) is a nonzero analytic germ. Choose a base point in the complement of the union of their divisors and the two diagonal branches. Choose small meridian loops about smooth generic points on \(u=0\) and \(v=0\), with connecting paths to the base point in the same complement. The analytic components through a small neighborhood of the origin are locally finite. A generic point on either diagonal branch avoids all components that do not contain the branch, and their complement is locally path-connected away from those analytic curves. Changing a connecting path does not change a square-root sign. Write \(M_u,M_v\) for the two continuations.

The odd part \(\cos(k\sqrt{Q_c})/(4\pi\sqrt{Q_c})\) and all its finite target derivatives acquire the sign of the square-root covering on continuation. The other summand \(i\sin(k\sqrt{Q_c})/(4\pi\sqrt{Q_c})\), with its derivatives, is entire in the original coordinates. Holomorphic source coefficients are single-valued. For \(c\ne a\) at least one of the two loops acts trivially on its odd germ, because its divisor omits at least one branch. Both loops negate the odd germ of \(c=a\). The signs commute. Thus \((1-M_u)(1-M_v)\) kills the remainder and every off-diagonal term, while it leaves four times the diagonal odd germ with its source coefficient. This is nonzero. The real open sector provides the required complex germ identity by uniqueness on the maximally real part of \(M_\mathbb C\). The proof permits targets for which the complex cone is tangent to the wall or contains one whole characteristic branch.

## 2. What one plane actually says about real point sources

Use the original full complex far field at fixed \(k>0,d\in S^2\) for one coefficient-one incident plane. Let \(A,B\) be different original sound-soft bodies with the same column. Write \(X_j=\mathbb R^3\setminus\overline j\), \(j\in\{A,B\}\), and let \(E\) be the unbounded component of \(X_A\cap X_B\). Write \(G_j(x,y)\) for the outgoing total Dirichlet Green function of body \(j\). For every \(y\in E\), mixed reciprocity gives the scalar observation
\[
 G_A^\infty(-d,y)=G_B^\infty(-d,y).
 \tag{2}
\]
In the normalization with outgoing factor \(e^{ikr}/(4\pi r)\), the total Green far coefficient on the left equals \(U_A(y;d)\). This follows from symmetry of the Dirichlet Green function and the limit \(4\pi R e^{-ikR}\Phi(y,R\theta)\to e^{-ik\theta\cdot y}\) on bounded sets away from the remote source, also using continuity of the exterior Dirichlet solution in its boundary data. Rellich identifies \(U_A=U_B\) on \(E\). A common free term can be subtracted to obtain the scattered version of (2).

**A genuine complex-source identity from the one column.** For a strictly nested pair \(\bar A\Subset D\) put \(q_D=\partial_{\nu_D}U_D(\cdot;d)\) on the true outer wall and use the material-outward normal. In fact every such pair, even before imposing matching, satisfies
\[
 W(y):=\int_{\partial D}G_A(y,x)q_D(x)\,dS_x
   =
 \begin{cases}
   U_A(y;d)-U_D(y;d),&y\in \mathbb R^3\setminus\bar D,\\
   U_A(y;d),&y\in D\setminus\bar A .
 \end{cases} \tag{3}
\]
Extend \(U_D\) by zero inside \(D\). The extension is continuous with outer-minus-inner normal derivative jump \(q_D\), whence its distributional Helmholtz source is \(+q_D\,dS\). Subtract it from \(U_A\) in \(X_A\). The difference has source \(-q_D\,dS\), zero trace on \(\partial A\), and is outgoing in the far exterior. The Green representation or uniqueness for that forced problem proves (3). Thus equality of the single-plane data is equivalent to vanishing of the integral for all exterior \(y\), and hence on their holomorphic physical source germs. Evaluating the layer by the interior formula gives the nonzero true inner total. The zero exterior germ itself continues as zero. The finite-target assertion in section 1 gives no termwise conclusion for this integral over an entire real surface.

There is an exact description of the available orthogonality condition. For fixed nested \(A,D\), the \(L^2(\partial D;\mathbb C)\) densities \(h\) satisfying the bilinear conditions
\[
       \int_{\partial D} h(x)U_A(x;-\theta)\,dS_x=0
              \qquad\text{for all }\theta\in S^2
\]
are precisely the outer normal traces of the Dirichlet eigenspace of \(D\setminus\bar A\) at \(k^2\). Indeed these integrals are the far coefficients of the Green single layer with density \(h\), by mixed reciprocity. Vanishing gives zero field outside \(D\). Its inner trace is continuous across \(\partial D\), and its trace at \(\partial A\) is zero. Its shell restriction is therefore a Dirichlet eigenfunction. The distributional surface jump gives \(h\) as its outer conormal. Conversely, zero extension of every such shell eigenfunction supplies the same layer, by outgoing uniqueness. For \(h\in L^2\), the ordinary smooth-surface single layer has local \(H^1\) regularity and common Dirichlet traces, with the smooth Green correction near \(\partial D\) preserving this statement. The trace-to-density map is injective by Cauchy uniqueness at the outer wall on every shell component that reaches it. In the strictly nested case each component reaches it, as a real path in the connected \(X_A\) from a shell point to infinity must first cross \(\partial D\). The annihilator thus has complex dimension exactly the shell eigenvalue multiplicity.

In particular a strictly nested pair of true concentric Dirichlet spheres already permits complete exterior layer cancellation by a smooth nonconstant-phase density. At a degree-one shell eigenfrequency take a real radial Dirichlet factor times the complex spherical harmonic \(\omega_1+i\omega_2\). Its nonzero outer conormal has independent real and imaginary parts and zero exterior layer. Scaling the two radii gives such an example at any specified \(k>0\). This density comes from a shell eigenfunction. The additional condition on a matched experiment is that its density be precisely the prescribed outer plane conormal \(q_D\) in (3).

Consider instead the full point-source column difference
\[
              C(y)=G_A^\infty(\,\cdot\,,y)-G_B^\infty(\,\cdot\,,y).
\]
It is real analytic in \(y\in E\) with values in \(L^2(S^2)\), from the free-kernel analytic dependence of smooth boundary data on a source separated from each wall and the bounded exterior solution and far-field maps. Let \(y_1,\ldots,y_p\in E\) be distinct. For each \(i\) suppose that \(C\) and all its real spatial derivatives through an integer \(L_i\ge0\) vanish at \(y_i\). For every nonempty connected component \(V\) of either \(X_j\setminus\overline E\),
\[
        2\left(1+\sum_{i=1}^p (L_i+1)^2\right)
                 \ \le\ \dim_\mathbb R\ker(-\Delta^D_V-k^2). \tag{4}
\]
There is at least one such bounded \(V\). In the strictly nested case each component of the intervening shell can be used. Thus if \(m\) is the least chamber multiplicity, at most \(\lfloor m/2\rfloor-1\) distinct exterior point sources can have matching whole columns. At multiplicity two or three every exterior point source distinguishes the two bodies.

**Proof.** For unequal regular open materials some point in one open material lies strictly outside the other closed material. A neighborhood lies in that other body's own fluid and is disjoint from \(\bar E\). Every resulting component is bounded. On the boundary of any such \(V\), the restriction of a matched physical total field from body \(j\) vanishes. On its own wall this follows from the original condition. A point of \(\partial V\) in \(X_j\) lies on \(\partial E\) and on the other wall, since any common-fluid ball about such a point would be wholly in \(E\) or wholly outside its closure. Approaching from \(E\), the fields coincide by Rellich and give the other's zero wall value. This applies to the plane and all matched point multipoles. Their real sources lie in \(E\), a positive distance from \(\bar V\). Each quadrature is smooth up to the physical wall, bounded in \(H^1(V)\), continuous on \(\bar V\), and zero on \(\partial V\). Its positive and negative level truncations away from zero have compact support in \(V\) and converge in \(H^1(V)\). Thus it belongs to \(H^1_0(V)\), without any smoothness assumption on the chamber boundary. Each restriction is a real Dirichlet eigenfunction of eigenvalue \(k^2\). The bounded chamber has finite eigenspace dimension by compactness of the zero extension into an enclosing ball. [Comparison chamber and truncation proof](./absolute-capacity-singleton.md)

For each order \(\ell=0,\ldots,L_i\) take a real basis \(H_{\ell,h}\) of the homogeneous harmonic polynomials in three variables, of dimension \(2\ell+1\). The multipoles \(H_{\ell,h}(\partial_y)G_j(x,y_i)\) have matching far fields for the two objects by the hypothesis on \(C\). Their scattered corrections are regular in \(x\) near each real source since it has positive distance from the wall. The free monopole has real singularity \(1/(4\pi|x-y_i|)\) and its imaginary part is real analytic across the source. More generally, with \(r=|x-y_i|\), the leading real singularity of an order-\(\ell\) harmonic multipole is a nonzero constant times
\[
                   r^{-\ell-1} H_{\ell,h}\big((x-y_i)/r\big).
\]
Contracting the derivative tensor of \(1/r\) with its symmetric traceless coefficients cancels all trace terms and leaves the nonzero factor \((2\ell-1)!!\). The real error from \((\cos(kr)-1)/r\) is \(O(r^{1-\ell})\) at a fixed order. Every imaginary free multipole is analytic there because \(\sin(kr)/r\) is an analytic function of \(r^2\).

Propagate any real linear relation among the two plane quadratures and all real and imaginary multipole quadratures on \(V\) to the connected own fluid of \(j\) punctured at the finitely many \(y_i\), by unique continuation. At each \(y_i\) the highest real singular order first forces its real-quadrature coefficients to vanish by the independence of the harmonic spherical traces. Descend through the remaining orders there. At infinity every point multipole is outgoing and \(O(1/r)\), while the two plane quadratures have independent nondecaying oscillations along the incident direction. Both plane coefficients must vanish. The remaining relation says that a real-coefficient linear combination of outgoing total multipoles has identically zero imaginary part in the far exterior. A real outgoing Helmholtz wave has zero far field by the flux identity, and hence vanishes by Rellich and continuation on the punctured own fluid. At each source the preceding singular-order argument removes every remaining coefficient. This proves real linear independence and yields (4) since \(\sum_{\ell=0}^{L}(2\ell+1)=(L+1)^2\).

If all candidates are contained in a known \(B_R\) and the auxiliary sources are placed outside \(\overline B_R\), the right side of (4) is at most the ball's Dirichlet counting function \(N_{B_R}(k^2)\), including eigenvalues at the endpoint, by the variational principle. Thus a plane and fixed point-source jets whose left side exceeds this number exclude any unequal original pair. This is an auxiliary-data conclusion. A single prescribed plane does not provide those extra columns.

## 3. An exact strict nested lossless boundary example

Fix any original real analytic outer sound-soft body \(D\), including one with no nontrivial rigid symmetry. Let \(U\) be its actual total for the given unit plane at \(k,d\). Analytic boundary regularity for the Dirichlet Helmholtz problem and analytic Cauchy continuation extend \(U\) through its wall to a thin real collar. Local extensions agree by uniqueness. For sufficiently small \(\epsilon>0\) the inward parallel wall \(\Gamma_\epsilon=\{x-\epsilon\nu_D(x):x\in\partial D\}\) bounds a strictly nested smooth solid with connected own fluid. Use the continued solution on its full outer side. Put \(f=U|_{\Gamma_\epsilon}\) and \(q=\partial_{\nu_\epsilon}U|_{\Gamma_\epsilon}\), with the inner solid's outward normal. [Analytic collar argument for a physical Dirichlet field](./analytic-wall-uniform-equivalent-source-collar-review-02/prompt.md)

The real and imaginary parts of \(\partial_{\nu_D}U\) are linearly independent real functions on \(\partial D\). Otherwise a nonzero real quadrature of \(U\) would have both Cauchy traces zero on its wall, hence vanish throughout the own exterior, contradicting the oscillating plane at infinity. Pulling back to \(\partial D\) gives \(f=-\epsilon\partial_{\nu_D}U+O(\epsilon^2)\) uniformly. Positivity of the two-function Gram determinant therefore implies that \(f_1=\Re f\) and \(f_2=\Im f\) are independent on every sufficiently close inner parallel wall. With \(q_1=\Re q,\ q_2=\Im q\), integration of the flux on the shell between the two walls gives
\[
      0=\operatorname{Im}\int_{\Gamma_\epsilon}\bar f q\,dS
        =\langle f_1,q_2\rangle_{\mathbb R}-\langle f_2,q_1\rangle_{\mathbb R}.
\]
The outer flux is zero by the true outer Dirichlet condition.

On the real space \(L^2(\Gamma_\epsilon)\) let \(P\) be orthogonal projection onto \(V_f=\operatorname{span}_{\mathbb R}\{f_1,f_2\}\). Define \(B:V_f\to L^2\) by \(Bf_i=q_i\) and let \(S=BP\). Its compression \(PSP\) is self-adjoint by the flux equality. The real finite-rank operator
\[
                       T=S+S^*-PSP
\]
is self-adjoint and \(Tf_i=q_i\). Indeed \(S^*f_i=PSf_i\) by symmetry of the compression. Its range is spanned by the four analytic functions \(f_i,q_i\), and it extends by complex linearity to the complex trace space. Give the inner solid the boundary condition
\[
                    \partial_{\nu_\epsilon}u=T (u|_{\Gamma_\epsilon}).
 \tag{5}
\]
It conserves the integrated time-harmonic flux since \(\operatorname{Im}\langle Tu,u\rangle=0\). No sign condition on the real form of \(T\) is asserted. Uniqueness of a purely outgoing homogeneous solution follows by taking that flux in Green's identity, then using Rellich. Existence for any incident smooth near the wall follows from the usual exterior Neumann solution operator. Writing the scattered wave by its unknown Neumann trace leads to the identity plus a finite-rank map on the Neumann data, since \(T\) has finite smooth range. Its homogeneous null space vanishes by the uniqueness just proved, so the map is invertible. For the specified incident plane the exact continued \(U\) satisfies (5). Thus this strict nested model reproduces the whole true outer plane column.

At any \(x_0\in\partial D\), take real point sources \(y_t=x_0+t\nu_D(x_0)\) with \(t>0\) small. They remain uniformly separated from \(\Gamma_\epsilon\). The scattered corrections in model (5) stay uniformly bounded near \(x_0\), by the bounded exterior solution operator and smooth dependence of their incident boundary forcing on \(y_t\). Their total values at \(x_0\) have the divergent free term \(e^{ikt}/(4\pi t)\). The true outer Dirichlet Green value at \(x_0\) is zero for every \(t\). Hence their complete far fields differ for every sufficiently small \(t>0\), by Rellich and continuity of the exterior traces. The distinguishing feature of the model is its inner finite-rank nonlocal condition. It tests inferences from one incident, reciprocal conservative linear boundary response, and strict nesting. The original problem imposes zero Dirichlet trace on that entire inner wall.

## Scope

The diagonal branch in (1) distinguishes isolated target kernels after restriction to an analytic wall. In (2) the fixed observation is at infinity. In the exact identity (3) the diagonal singularity is integrated over the whole outer wall with the actual single-plane conormal. The same distributional argument using the Green function for (5) supplies that cancellation for the genuine outer plane conormal in the nested lossless example. Equation (4) shows why upgrading these identities to equality of full point-source columns on an open exterior set would already imply equality of the original bodies. General uniqueness for one prescribed plane remains open.

Status: AUDIT_FINDING_ONLY / NOT_LEAN_FORMALIZED.
