# N225. A strict-shell countertest to an upper bound on the outgoing projection

This is a countertest to a proposed proof mechanism. It does not settle the fixed-plane question. Take any prescribed $k>0$ and $d=e_z$ in axial coordinates. Use the notation of NJR31-projection for the following Hilbert spaces on the actual shell:
\[
 E=\ker(-\Delta_{\rm Dir}-k^2)_{\rm ax},\quad
 V=\overline{\{(D-k)r|_\Omega:r\ {\rm axial,\ smooth,\ Helmholtz\ and\
 outgoing\ on}\ G_A\}}^{L^2(\Omega)},\qquad D=-i\partial_z .
\]
The physical measure includes the full $2\pi\rho$ weight. A match would give a nonzero $u\in E$, and $b=(D-k)u\in V$, $P_E b=-ku$, $\|b\|^2=k^2(1+t)\|u\|^2$ for $t=\|Du\|^2/(k^2\|u\|^2)\in(0,1)$. In particular $P_V$ captures at least $1/(1+t)>1/2$ of the squared norm of $u$.

We construct a sequence of legal co-axial strict shells with an exact two-dimensional axial kernel at this same $k$, for which
\[
  \inf_{0\ne u\in E_j}\frac{\|P_{V_j}u\|^2}{\|u\|^2}\longrightarrow1.
                                                               \tag{1}
\]
Moreover on each sufficiently late shell and for **every** $u\in E_j$ of unit norm there is an actual smooth outgoing derivative $b_*=(D-k)r$ with
\[
 P_{E_j}b_*=-ku,\qquad \|b_*\|^2=k^2+\|Du\|^2,\qquad
 \|b_*-(D-k)u\|\longrightarrow0                                      \tag{2}
\]
uniformly. These shells have no actual match for all sufficiently large $j$. Thus even both exact finite-dimensional constraints in (2) together with arbitrarily accurate bulk approximation do not supply the pure physical derivative and its entire wall traces.

## 1. An isolated axial crossing in a cavity

Let $a_1<a_2<\cdots$ be the positive zeros of $J_0$. Choose radius $R$ and height $H$ so
\[
 (a_1/R)^2+(2\pi/H)^2=(a_2/R)^2+(\pi/H)^2=k^2 .
\]
Equivalently $R^2=(4a_2^2-a_1^2)/(3k^2)$ and $\pi^2/H^2=(a_2^2-a_1^2)/(3R^2)$. In the cylinder $Q=\{\rho<R,0<z<H\}$ the two axial normalized real states are
\[
  f_1=c_1 J_0(a_1\rho/R)\sin(2\pi z/H),\qquad
  f_2=c_2 J_0(a_2\rho/R)\sin(\pi z/H).
\]
This follows by ordinary separation into the sine basis in $z$ and the Dirichlet radial Laplacian in the disk (only the regular Bessel branch), with positive simple radial zeros by uniqueness of the ODE at any positive radius. Every other index pair except $(1,1)$ is strictly higher, and $(1,1)$ is strictly lower. The two displayed functions are entire Helmholtz solutions.

Choose a concentric enclosing ball $C$ (center on the axis at cylinder midheight) with room around $\overline Q$, and a fixed smooth legal axial $B$ strictly enclosing $\overline C$ so that $k^2$ is absent in $B\setminus\overline C$. Such choices are available, for example by choosing an enclosing radius away from the countable radial resonances of a concentric annulus. Indeed for each spherical degree the inner Dirichlet radial solution with derivative one has isolated zeros at the outer endpoint by ODE uniqueness. The only use of this outer auxiliary gap here is to isolate the eigenspace in the construction and test against actual matching. The argument needs no symmetry of $B$ beyond axial symmetry. Write $O=B\setminus\overline C$.

## 2. Smooth connected materials and exact tuning

In $C$ take material outside the cavity $Q$ and connect the top center of the cavity by a straight round bore along the axis to the north pole of $\partial C$, radius $\epsilon_j\downarrow0$. Round all joining edges and both circular corners of the cavity at distances $o(\epsilon_j)$ to give a smooth body $A_j^0$. More explicitly in the closed meridian half-plane follow the outer circle from its bottom axis point to the bore side, the side downward to the top of $Q$, the top to its side, the side to its bottom, then its bottom back to the axis. At each transverse corner use local coordinates in which the two edges are positive coordinate rays. Replace their junction by a smooth monotone rounded arc in a box of side $o(\epsilon_j)$ agreeing with the rays near the box boundary. This can be obtained by smoothing the graph of the absolute value in the bisecting coordinate by a compactly supported even mollifier. The vertices have disjoint boxes off the axis. At the two axial endpoints keep the smooth sphere and horizontal disk. Rotation gives one smooth embedded closed wall, bounding connected material with connected exterior, the latter including the cavity and its opening. Every compact subset of $Q\cup O$ is eventually in the fluid and every compact set in the intervening open material away from the bore line is eventually in the material. In particular the separation from $\partial B$ is bounded below independently of $j$.

Use three real smooth axisymmetric deformations, supported in a common compact neighborhood of the open cylindrical side of $Q$, disjoint from the corners, the bore and $\partial C$. Let $\Psi_\lambda$ be their small diffeomorphisms with $\Psi_0=I$, for $\lambda\in\mathbb R^3$. They can realize arbitrary three chosen side normal velocities supported in an interior height interval, by smooth radial cutoffs. Use $A_j(\lambda)=\Psi_\lambda A_j^0$ and $Q(\lambda)=\Psi_\lambda Q$.

For precision, consider the inverse Dirichlet Laplacian operators pulled to the reference coordinates in $L^2_{\rm ax}(B)$ by the unitary change of variables (square-root Jacobian), with zero extension on all omitted sets. Denote them by $K_j(\lambda)$ and $K_\infty(\lambda)$, where the latter uses the disconnected limit $Q(\lambda)\cup O$. On every sufficiently small closed parameter ball
\[
                   \|K_j(\lambda)-K_\infty(\lambda)\|\to0
                         \quad\text{uniformly}.                       \tag{3}
\]
Here are details to accommodate the vanishing bore. For $\lambda_j\to\lambda$ and unit-bounded weakly convergent right sides, the pulled solutions are bounded in $H^1_0(B)$ by Poincaré and uniform equivalence under the smooth changes of variables. Any strong $L^2$ subsequential limit vanishes a.e. outside $Q\cup O$ since the omitted bore line has zero volume. The zero extension characterization on the two separated Lipschitz domains puts it in $H^1_0(Q\cup O)$. Tests compactly supported there are eventually admissible, and the weak equation with the pulled coefficients passes to the limit. Density gives precisely the limit solution. The same compactness proof works directly for $K_\infty(\lambda_j)$, so testing any putative norm gap with almost maximizing right sides proves (3). For fixed $j$ norm continuity in $\lambda$ follows from the pulled forms on their fixed domains.

Near the isolated eigenvalue $k^{-2}$ take the rank-two spectral projections using a fixed small contour. Apply them to $f_1,f_2$ (extended by zero) and orthonormalize by the positive inverse square root of the Gram matrix. This yields continuous real frames for all small parameters and large $j$, converging uniformly to the corresponding limit frames. Write $M_j(\lambda)$ for the real symmetric compressed matrices of $K_j(\lambda)-k^{-2}I$ in these frames. At zero $M_\infty=0$. Its derivative in a velocity $v$ is
\[
               k^{-4}\int_{\partial Q}v\,(\partial_n f_i)
                                      (\partial_n f_l)\,dS
                           \quad\text{in entry }i,l.                  \tag{4}
\]
Indeed the limit inverse is differentiable by inverting the pulled coercive forms and the contour gives differentiable frames. Frame derivatives drop out at the zero matrix. Before unitary normalization the derivative of the Dirichlet form minus $k^2$ times the mass form is the integral of
\[
 \operatorname{div}X(\nabla f_i\cdot\nabla f_l-k^2 f_i f_l)
       -\nabla f_i\cdot(DX+DX^t)\nabla f_l .
\]
This is the divergence of $X(\nabla f_i\cdot\nabla f_l-k^2 f_i f_l)
 -(X\cdot\nabla f_i)\nabla f_l-(X\cdot\nabla f_l)\nabla f_i$ by the equations. The wall flux is $-v\partial_n f_i\partial_n f_l$ and no corner is touched. The derivatives of the unitary density factors pair to zero in the form difference by the eigenfunction identity. Differentiating the inverse gives the factor $-k^{-4}$, proving (4).

On the cylindrical side these three products, after division by the common nonzero $\sin^2(\pi z/H)$ on the interior, are nonzero constants times $1,\cos(\pi z/H),\cos^2(\pi z/H)$. Choose the three velocities to make (4) invertible, for instance by pairing the three products against themselves with a positive bump on an interval. By (3) the continuous maps $M_j$ converge uniformly on a small parameter ball to $M_\infty$. They have zeros $\lambda_j\to0$: in coordinates of the invertible derivative the maps are $\lambda+o(|\lambda|)+o_j(1)$, so the maps subtracting them from the identity send the ball to itself and have fixed points. The isolated zero of the limit in this ball forces convergence. Take $A_j=A_j(\lambda_j)$. The exact axial multiplicity is two by the fixed contour and the zero compressed matrix. In physical coordinates the orthonormal states $f_{i,j}$ converge to $f_i$ extended by zero in $H^1_0(B)$. In fact we have strong $L^2$ convergence from the frames, weak $H^1$ convergence by boundedness, and equality of the gradient norms at the common eigenvalue.

## 3. Outgoing approximation without changing the aperture problem

For either $f=f_i$ take an entire regular axial Helmholtz solution $F$ with $(D-k)F=f$. In the two exponential terms with longitudinal frequencies $\pm j'\pi/H$ divide by $\pm j'\pi/H-k$, nonzero since the transverse wavenumber is positive. Also $f$ itself and $(D-k)f$ are entire solutions. Let $\chi$ be a smooth axial cutoff supported inside $C$ and one on a neighborhood of the closed cylinder. For $P=F$ or $P=f$ set
\[
       g=(-\Delta-k^2)(\chi P),\qquad
       r_j=\Phi_k^+*(\eta_j g).
\]
Use $\eta_j$ zero on $\rho\le 2\epsilon_j$, one on $\rho\ge 3\epsilon_j$, smooth with values between zero and one. Then $\eta_j g$ is compactly supported in $A_j$ for late $j$, since the other parts of the material boundary and the support of $g$ have a fixed separation. Thus $r_j$ is an actual outgoing smooth homogeneous field on the whole required exterior. It converges to $\chi P$ in $H^1(B)$: the loads converge in $L^2$, the local fundamental kernel and first derivatives are integrable, and the outgoing solution for $g$ is the compact function $\chi P$. This is no limiting assertion at the jump in the zero extension of a derivative.

For $P=F$ the derivatives $b_{i,j}=(D-k)r_j$ restricted to the varying shell, extended by zero as $L^2$ functions, converge to $f_i$ extended by zero. This follows from convergence of the indicators a.e. off the bore line and the two limit boundaries. For $P=f$ we similarly obtain $d_{i,j}\to(D-k)f_i$ on the cylinder, zero elsewhere. All four approximants are smooth outgoing derivatives in the defining class of $V_j$. The first pair proves (1) by the frame convergence.

The matrix of $P_{E_j}$ on the first pair tends to the identity, hence supplies a right inverse $J_j:E_j\to V_j$ with smooth outgoing derivative image and $\|J_j-I\|\to0$ in the ambient shell norm. For $u=\sum u_i f_{i,j}$ use $d_j=\sum u_i d_{i,j}$ and
\[
 b_0=-kJ_j u,\qquad c_j=d_j-J_jP_{E_j}d_j.
\]
Then $b_0\to -ku$, $c_j-Du\to0$ in the varying norm uniformly on the unit spheres. Indeed $P_{E_j}Du=0$ by the Dirichlet commutator with $z$, and the $H^1$ convergence gives the derivative approximation. Also $P_{E_j}c_j=0$, and $\|Du\|$ is bounded below uniformly by the limiting cylinder states. Consequently there is a real $a_j=1+o(1)$ with $\|b_0+a_jc_j\|^2=k^2+\|Du\|^2$. This follows from the positive root near one of the real quadratic, whose derivative there tends uniformly to $2\|Du\|^2$ in the sense of vanishing difference. This proves (2).

## 4. Failure at the physical wall

Suppose infinitely many members matched the fixed outer body for the prescribed unit plane. By Rellich and continuation on the common exterior of $C$, all their actual totals agree on that whole exterior. The common field there vanishes at every point of $\partial C$ except possibly the north pole, since every such point belongs to an unchanged wall patch for a sufficiently late matching index. It extends smoothly from the exterior to all these patches. At the north pole it instead extends through an open disk by **one** chosen matching member with open bore. Thus the value at that pole is zero too. On $O$ it has both zero traces, impossible by the choice of $O$ and nontransparency of the unit plane. In particular for all late $j$ the actual outer pressure is outside $\partial_{\nu_B} E_j$ by the two-wall gluing test.

There is a separate normalization failure in this construction. The outgoing extensions used for (2) have far patterns approaching zero, since all the limiting cut-off fields are compact and the loads converge in $L^1$. A physical match with the fixed $B$ has its prescribed nonzero far pattern and needs exact conormals on both walls. No field produced by the approximating argument is claimed to have those properties. The countertest explains why a universal estimate of the opposite sign in NJR31-3 would fail, even on the entire two-dimensional eigenspace. It does not exclude an argument using more physical information.
