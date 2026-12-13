# A volume lower bound for actual fixed-phase scattering crossings of arbitrary pairs

## Statement

Let \(A,B\) be any two fixed original smooth sound-soft obstacles in three dimensions, with the complete connected material, wall and own exterior conditions. The bodies may cross, either may surround hidden common fluid, and there is no dynamical assumption. In FF4 normalization let \(S_D(t)=1+i c_t\mathcal F_D(t)\), \(c_t=t/(8\pi^2)\), and fix any \(\zeta=e^{i\phi}\ne1\) on the unit circle. Count the actual positive real frequencies at which \(S_B(t)h=\zeta S_A(t)h\) for a nonzero common angular input, with full complex eigenspace multiplicity:
\[
 C_\zeta(K)=\sum_{0<t<K}\dim\ker(S_A(t)^*S_B(t)-\zeta).
\]
Then
\[
        \liminf_{K\to\infty}\frac{C_\zeta(K)}{K^3}
             \ \ge\ \frac{\big||B|-|A|\big|}{6\pi^2}.                \tag{1}
\]
Here \(|D|\) is material volume. For unequal volumes there are consequently arbitrarily high *real* frequencies having exact maximal operator separation for \(\zeta=-1\). At each frequency counted for any \(\zeta\), of multiplicity \(m\), at least one genuine unit incident plane has full FF4 difference norm at least \(|\zeta-1|\sqrt m/(c_t\sqrt{4\pi})\) in \(L^2(S^2)\). The direction need not be fixed across frequencies. An explicit finite-frequency two-sided variational count on two ordinary bounded punctured balls is given in the proof. The volume coefficient for the determinant scattering phase is classical (Melrose, https://doi.org/10.1080/03605308808820582); here the count concerns attained nontrivial eigenvalues of the noncommuting relative pair. This assertion does not rule out equality of a prescribed column at a prescribed frequency.

## Proof

Choose a fixed ball of radius \(L\) strictly containing both solids, with sphere \(\Gamma\), let \(\Omega_D=B_L\setminus\bar D\), and set \(V_D=\{u\in H^1(\Omega_D):u|_{\partial D}=0\}\). Both domains are connected by the connected-own-exterior assumption and the free spherical collar. Put \(R(t)=(\Lambda^++\Lambda^-)/2,\ I(t)=(\Lambda^+-\Lambda^-)/(2i)\) on the common sphere, where these are outgoing and incoming exterior Dirichlet-to-Neumann maps for the material-outward radial derivative. These are selfadjoint in boundary duality. On degree \(\ell\), using \(x=tL\),
\[
 R_\ell=\tfrac t2\,\partial_x\log|h_\ell^{(1)}(x)|^2,\qquad
 I_\ell=\frac{t}{x^2|h_\ell^{(1)}(x)|^2},\qquad R_\ell\le-1/L,\quad 0<I_\ell\le t.
\]
Indeed \(x^2|h_\ell^{(1)}(x)|^2=\sum_{p=0}^{\ell}c_{\ell p}x^{-2p}\), \(c_{\ell0}=1\), with nonnegative coefficients. The finite spherical Hankel formula and its radial ODE give \(c_{\ell,p+1}/c_{\ell p}=(2p+1)(\ell(\ell+1)-p(p+1))/(2p+2)\). This also gives \(R_\ell(0)=-(\ell+1)/L\), \(I_\ell(0)=0\). The spherical maps are continuous down to zero and real analytic locally on the positive axis as \(H^{1/2}\to H^{-1/2}\) maps. For example truncate from the explicit spherical expressions or use outgoing and incoming layer potentials, invertible by the exterior Dirichlet problem, locally at positive real parameters. Near zero the Laplace single-layer operator is invertible on a sphere and hence can be used directly. Each \(R(t)-R(0)\) and \(I(t)\) is compact as \(H^{1/2}\to H^{-1/2}\). For the former, subtract the harmonic exterior solution at the same trace and use zero-trace boundary \(H^2\) estimates for the difference on a fixed collar, whose Laplacian is bounded in \(L^2\). The same argument comparing the two time directions treats the latter.

Use each positive static form \(\int_{\Omega_D}|\nabla u|^2-\langle R(0)g,g\rangle\) as Hilbert norm squared on \(V_D\), \(g=u|_\Gamma\), equivalent to \(H^1\) by Poincaré. Write
\[
 b_{D,t}[u]=\int_{\Omega_D}(|\nabla u|^2-t^2|u|^2)-\langle R(t)g,g\rangle,
 \qquad \psi=\cot(\phi/2).
\]
There is a bounded selfadjoint form \(Q_t\) on \(V_A\oplus V_B\). Its diagonal interior part is \(b_{A,t}-b_{B,t}\); add the boundary form on the two traces with the Hermitian matrix
\[
             \begin{pmatrix}
                \psi I &-(\psi-i)I\\
               -(\psi+i)I&\psi I
             \end{pmatrix},\qquad I=I(t).                            \tag{2}
\]
At zero its operator is \(J=\mathrm{diag}(1,-1)\); for every fixed \(t\), \(Q_t-J\) is compact, by the compact boundary differences and volume embeddings above.

We verify \(\dim\ker Q_t=\dim\ker(S_A^*S_B-\zeta)\). The weak equations give true Helmholtz interior fields on the two \(\Omega_D\) with their zero walls and the respective outer normal derivatives
\[
 \begin{split}
 q_A&=(R-\psi I)g_A+(\psi-i)I g_B,\\
 q_B&=-(\psi+i)I g_A+(R+\psi I)g_B .
 \end{split}                                                        \tag{3}
\]
Given two such fields, solve in the exterior of the common sphere for a purely outgoing \(v^+\) of trace \(g_B-g_A\), and a purely incoming \(v^-\) of trace \((\zeta g_A-g_B)/(\zeta-1)\). Their combinations \(v^-+v^+/(\zeta-1)\) and \(v^-+\zeta v^+/(\zeta-1)\) have traces \(g_A,g_B\); taking the two corresponding derivatives using \(\Lambda^\pm=R\pm iI\) gives precisely (3). Thus they transmit to the two physical fields, with identical incoming datum \(h\) and outgoing data in the ratio \(\zeta\). The incoming coefficient, in sphere area-normalized plane-wave coordinates, is smooth by Green representation; after subtracting the incident Herglotz field of this input the rest is outgoing. If \(h=0\), both complete exterior Dirichlet states are outgoing without incidence and vanish. Conversely if \(S_Bh=\zeta S_Ah\), \(h\) is smooth by the identity-plus-smoothing property and \(\zeta\ne1\). For the two genuine scattering states their difference is purely outgoing; the combination \((\zeta u_A-u_B)/(\zeta-1)\) has zero outgoing coefficient and is purely incoming. This last statement follows from the usual enclosing-sphere decomposition into incoming and outgoing spherical Hankel modes; it can alternatively be obtained by subtracting the incoming solution at the indicated trace, then using unitarity for the common-sphere Dirichlet scattering problem. The states therefore satisfy (3). These constructions are inverse to each other. The crossings are isolated by local analytic Fredholm theory, since \(Q_t\) is an analytic compact perturbation of \(J\) and invertible near zero. There are finitely many in each bounded interval.

For \(\sigma=\pm\) let \(N_D^\sigma(t)\) be the number of strictly negative eigen-directions in the semibounded scalar form \(b_{D,t}+\sigma c\langle I(t)g,g\rangle\), with \(c=|\psi|+\sqrt{\psi^2+1}\). These counts are finite since each scalar operator in its static Hilbert norm equals identity plus compact. Call an endpoint regular if \(Q_t\) and the four scalar forms have zero nullity. The nonregular set is discrete by the same analytic Fredholm argument; the scalar forms start positive. At a regular endpoint the change \(M(t)\) in the negative index of \(Q_t\) relative to \(J\) satisfies
\[
 N_A^+(t)-N_B^-(t)\ \le\ M(t)\ \le\ N_A^-(t)-N_B^+(t),\qquad
 |M(t)|\le C_\zeta(t).                                               \tag{4}
\]
Here is a precise finite-dimensional justification. Take increasing finite-rank orthogonal projections in each \(V_D\) converging strongly to the identity, and use their direct sum \(P\), commuting with \(J\). The negatives of the compression of \(Q_t\) minus those of the compression of \(J\) stabilize at regular \(t\) (equivalently extend the compression by \(J\) on the complementary subspace). Indeed \(J+P(Q_t-J)P\to Q_t\) in norm by compactness, uniformly on every compact parameter interval. At an invertible endpoint all sufficiently close such approximants can be joined by a norm-small invertible segment and compared in the larger finite-dimensional space, where the complementary \(J\) indices cancel. This stabilized difference defines \(M(t)\). The matrix (2) is bounded below and above by \(\mp c\,\mathrm{diag}(I,I)\), using \(I\ge0\); the same inequalities hold under compression. Ordinary finite-dimensional negative inertia bounds then give the first inequalities of (4), since a negative eigen-direction on the second scalar space removes one from the background negative index. Finally the index is constant on invertible intervals and its jump at an isolated root is at most its kernel dimension. To see this without differentiating a multiple eigenvalue, isolate the finite spectral cluster near zero at the root by a small spectral interval; its rank is exactly the nullity there and is locally constant by norm continuity, while the complement remains separated from zero. The same comparison works for the uniformly close compressions on that neighborhood, bounding the endpoint jump by the cluster rank. Summing from the invertible initial \(J\) proves (4).

We establish the scalar asymptotics
\[
                    N_D^\sigma(t)=\frac{|\Omega_D|}{6\pi^2}t^3+o(t^3).
                                                                         \tag{5}
\]
All-Dirichlet test functions give the lower Weyl bound. For the upper bound use \(R\le0\), \(I\le t\) to dominate the scalar form from below by \(\int(|\nabla u|^2-t^2|u|^2)-ct\int_\Gamma |u|^2\). Split off the free exterior collar of fixed thickness \(\delta>0\) by imposing a free Neumann split at \(r=L-\delta\); independent inner and collar functions only increase the negative count. The inner ordinary Dirichlet/Neumann mixed Laplacian has Weyl leading term \(|\Omega_D\setminus{\rm collar}|t^3/(6\pi^2)\), by the classical mixed-boundary Weyl law or Dirichlet/Neumann bracketing for fixed smooth domains.

The collar \(L-\delta<r<L\), with \(\delta<L/2\), costs at most \(C_{L,c}(t^2+\delta t^3)\) for large \(t\ge C_{L,c}/\delta\), with the constant independent of sufficiently small \(\delta\). Here are details. On the radial interval of length \(\eta/t\) near \(L\), the fundamental theorem of calculus and Cauchy–Schwarz give \(|v(L)|^2\le 2t\eta^{-1}\int |v|^2+2\eta t^{-1}\int |v'|^2\). With fixed \(\eta>0\) sufficiently small in terms of \(c,L\), the weighted boundary loss \(ct L^2|v(L)|^2\) therefore costs at most half the radial gradient energy and \(C_{L,c}t^2\int r^2|v|^2\). Separation in ordinary spherical harmonics now excludes all degrees \(\ell>C_{L,c}t\) from the negative index. For a remaining fixed angular index, imposing Dirichlet at \(r=L\) costs a trace condition of complex codimension one and hence reduces the number of negative directions by at most one. In the restricted radial form drop the nonnegative angular energy. Comparing \(r^2\) on this interval to \(L^2,L^2/4\) bounds the remaining count by that of \(-d^2/dr^2\) with a Neumann–Dirichlet pair at level \(4t^2\), thus \(C(1+\delta t)\). Summing the \(2\ell+1\) angular multiplicities gives the collar estimate. After division by \(t^3\) take the upper limit at fixed \(\delta\), then let \(\delta\downarrow0\). This proves (5) without any trapping restriction or spectral assumption at \(t\).

The difference of the two volumes in (5) is \(|B|-|A|\). Both bounds in (4) give the same limit for \(M(t)/t^3\) along regular endpoints. The last inequality in (4) and monotonicity of the unsigned count extend (1) to all endpoints by choosing regular wavenumbers arbitrarily close below them. At each actual crossing the normal relative operator minus identity has singular value \(|\zeta-1|\) on an \(m\)-dimensional eigenspace. Its Hilbert–Schmidt norm equals that of \(S_B-S_A\), while the latter squared norm is \(c_t^2\int_{S^2}\|F_B(\cdot;e,t)-F_A(\cdot;e,t)\|_2^2\,de\). This gives the claimed pure-plane bound and the sharp operator norm 2 at \(-1\).
