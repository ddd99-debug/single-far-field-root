# N66. Longitudinal projection of the real wall loads

Let $u=U_A|_\Omega$ in a strict match, extended by zero, $M=\int|u|^2$, $e$ any real unit vector (a test, not a new incident direction), $w=e^{-ik e\cdot x}u$, and $h_D=e^{-ik e\cdot x}q_D\,dS$. The zero extensions have
$$(-\Delta-2ik\partial_e)w=h_B-h_A.$$
All gradients below are closed subspaces of $L^2(\mathbb R^3;\mathbb C^3)$ with the first argument conjugated. Write $P_O$ for projection onto gradients of $\dot H^1_0(O)$ functions extended by zero, $N_O$ for the corresponding zero-energy Dirichlet inverse on form duals. A surface load is continuous by the local trace and homogeneous Sobolev inequalities.

For $\Omega\subset G_A\subset\mathbb R^3$, the orthogonal splitting of $e w$ gives
$$
\begin{aligned}
P_\Omega(e w)&=\frac i{2k}\nabla w,\\
(P_{G_A}-P_\Omega)(e w)&=-\frac i{2k}\nabla N_{G_A}h_B,\\
(P_{\mathbb R^3}-P_{G_A})(e w)&=-\frac i{2k}\nabla\big[N_{\mathbb R^3}(h_B-h_A)-N_{G_A}h_B\big].
\end{aligned}
$$
Indeed $P_O(e w)=-\nabla N_O\partial_e w$, and the first, second and third domains see, respectively, neither wall, only the outer wall, and both. The first term has squared norm $M/2$ by $\int|\nabla w|^2=2k^2 M$. Here $\int\Im\bar u\partial_e u=0$ by integrating the divergence of $(e\cdot x)\Im\bar u\nabla u$ in the shell with zero traces. Thus
$$
0<\|\nabla N_{G_A}h_B\|_2^2
\le\|\nabla N_{\mathbb R^3}(h_B-h_A)\|_2^2<2k^2 M.
$$
The first inequality follows by testing at B where $q_B$ cannot vanish identically. For the strict last inequality a nonzero compactly supported $w$ cannot give a gradient $e w$, since both transverse distributional derivatives would vanish. In all of this calculation the same formulas apply to a mixed matched field, with its own loads. All identities are also valid for any single shell eigenfunction, using its two conormals.

The pure calibration arises on reintroducing one exterior. Put $e=d$, $v_D=U_D^0/p$, and $c_D$ the equilibrium potential equal to one on $D$, zero at infinity. Then for either $D$, 
$$
P_{\mathbb R^3}((v_D-1)d)=\frac{i}{2k}\nabla(v_D+N_{\mathbb R^3}h_D),\qquad
P_{G_D}((v_D-1)d)=\frac{i}{2k}\nabla(v_D+c_D)
$$
in the following sense only. The gradient is determined by $\Delta f=\partial_d(v_D-1)$ in the indicated open set and by potential zero at infinity plus zero on the wall in the exterior version. In the displayed potentials one subtracts the limiting constant before multiplying by $i/(2k)$. These are not claims of finite $L^2$ norms. They follow from $-\Delta v_D-2ik\partial_d v_D=-h_D$ and uniqueness of the decaying harmonic problem. In the whole space the sign before $N h_D$ is positive. In the exterior $v_D=0$ on the actual wall. Since $v_D-1$ is the demodulated outgoing spherical field, it tends uniformly to zero. **The very same decay holds after adding a smooth Herglotz admixture**. Thus decay alone discards the one-ended radiation calibration.

An exact capacity test follows. In the $G_A$ energy space $c_B-c_A$ has norm squared $\operatorname{cap} B-\operatorname{cap} A>0$ by harmonic orthogonality. On the shell it equals $1-c_A$. Hence
$$
\langle\nabla(c_B-c_A),\nabla N_{G_A}h_B\rangle
=\int_{\Gamma_B}(1-c_A)h_B.
$$
In particular the test is not $-F(d)$ alone. The charge induced on A is measured even in this static test. The positive capacity gap is independent of all the phase information in the two actual loads. No lower bound violating the upper endpoint follows.
