# Periodic phase-current trajectories for a single incident plane and a smooth sound-soft obstacle

## The result

For every \(k>0\) and \(d\in S^2\) there exists a bounded \(C^\infty\) solid of revolution \(A\), with connected material, connected wall and connected exterior, such that the true total field
\[
 U=e^{ikd\cdot x}+U^s,\qquad J=\operatorname{Im}(\bar U\nabla U)
\]
has a bounded open solid torus \(T\Subset\mathbb R^3\setminus\bar A\) invariant under \(J\). The core circle consists of regular complex zeros of \(U\). Every other point of \(T\) lies on a periodic, nonstationary trajectory of \(J\). The phase increases by \(2\pi\) on each positive circuit. The same curves are periodic trajectories of \(\nabla\arg U=J/|U|^2\) off the core. The physical solid has genus one.

This addresses a necessary condition for a hypothetical strict comparison shell. If \(\bar A\Subset B\) have the same far field, their common-exterior field gives \(U_A=0\) on both walls of \(W=B\setminus\bar A\). Its current is divergence-free, vanishes on both walls, and generates a volume-preserving flow of this bounded invariant shell. Almost every shell point is recurrent by Poincaré recurrence. The current is nonzero almost everywhere. Indeed a real-analytic current vanishing on an open set would force a constant phase on some nonempty open subset and then a vanishing real quadrature on the connected physical exterior, contrary to the incident plane at infinity. The construction below disproves an almost-everywhere escape principle for the actual single-plane field. The tori bounding the constructed periodic flows have nonzero field. The existence of a second sound-soft obstacle remains open.

## The two spherical apertures

Use \(k=1,d=e_3\), and write \(S_R=\{|x|=R\}\), \(p_\pm=\pm R e_3\). Fix \(R\) away from the Dirichlet frequencies of the unit-wavenumber interior problem. Two spherical caps \(D_\pm\) of geodesic radius \(\epsilon\) centered at \(p_\pm\) are removed from \(S_R\). Their complement \(\Gamma_\epsilon\) is a closed annular Dirichlet screen. Let \(U_B\) be the outgoing total field of the full solid ball illuminated by \(e^{iz}\), let \(q=\partial_r U_B|_{S_R}\), and set \(q_\pm=q(p_\pm)\). Let \(P_R(x,y)\) be the real interior Helmholtz Dirichlet Poisson kernel, normalized relative to surface measure.

If \(U_\epsilon\) denotes the outgoing total field of the screen, there are positive real numbers \(m_\epsilon\asymp\epsilon^3\) for which
\[
 \frac{U_\epsilon(x)}{m_\epsilon}
   \longrightarrow q_+P_R(x,p_+)+q_-P_R(x,p_-)
       \quad\hbox{in } C^j(K)                                      \tag{1}
\]
for every fixed \(j\) and compact \(K\Subset B_R\). We give the argument because the relative phases of the two coefficients matter.

Write \(T_i,T_e\) for the interior and outgoing exterior Dirichlet-to-Neumann maps on the full sphere, both using differentiation in the increasing radial direction. The common trace \(g\) belongs to the subspace \(X\) of \(H^{1/2}(S_R)\) supported on the closures of the two caps. Testing against arbitrary \(h\in X\), it solves
\[
 \langle (T_i-T_e)g,h\rangle=\int_{S_R}q\,\bar h.
                                                                    \tag{2}
\]
Indeed the interior solution has trace \(g\) and the exterior solution is \(U_B\) plus the outgoing extension of \(g\). Equation (2) matches the two radial derivatives across the openings. The zero trace on the screen and this transmission condition give the Dirichlet screen solution. For a smooth cap the supported space here is the closure of smooth tests inside the cap in the whole-sphere \(H^{1/2}\) norm. The smooth rim curves have zero \(H^1\)-capacity in three dimensions, as follows with logarithmic tubular cutoffs.

Let \(L\) be the same difference at wavenumber zero, with decaying exterior condition. In degree \(\ell\), \(L\) has eigenvalue \((2\ell+1)/R\), so it gives an equivalent \(H^{1/2}\) energy inner product. The difference \(K_0=T_i-T_e-L\) is bounded on \(L^2(S_R)\). In fact its eigenvalues are
\[
 \frac{j_\ell'(R)}{j_\ell(R)}
       -\frac{h_\ell^{(1)\prime}(R)}{h_\ell^{(1)}(R)}
       -\frac{2\ell+1}{R}=O_R(1/\ell).
\]
The derivative recurrence gives
\(j_\ell'/j_\ell=\ell/R-j_{\ell+1}/j_\ell\) and
\(h_\ell'/h_\ell=-(\ell+1)/R+h_{\ell-1}/h_\ell\).
Both adjacent ratios in these remainders are \(O_R(1/\ell)\) by their fixed-argument large-order series. The finitely many other degrees have finite multipliers by the choice of \(R\).

Decompose \(X=X_+\oplus X_-\) by smooth cutoffs separating the two caps. Give the sum the diagonal norm \(\|g\|_*^2=\sum_\pm\langle Lg_\pm,g_\pm\rangle\). For \(f\) supported in either cap, Hölder's inequality and \(H^{1/2}(S_R)\hookrightarrow L^4(S_R)\) give
\[
 \|f\|_2\le C\epsilon^{1/2}\|f\|_{H^{1/2}},\qquad
 \|f\|_1\le C\epsilon^{3/2}\|f\|_{H^{1/2}}.                       \tag{3}
\]
The off-diagonal pairings of \(L\) have smooth kernels on the separated caps. This also follows from \(L=2T_i^0+R^{-1}I\) and the ordinary ball Poisson kernel differentiated away from its diagonal. Thus they cost \(O(\epsilon^3)\) in the diagonal energy norm. The \(K_0\) pairing costs \(O(\epsilon)\) by (3). Consequently the form in (2) differs from the diagonal energy product by an operator of norm \(O(\epsilon)\) in \(X\to X^*\) and has a uniformly bounded inverse for small \(\epsilon\).

On each individual cap let \(w_\pm\in X_\pm\) solve
\(\langle Lw_\pm,h\rangle=\int\bar h\) for \(h\in X_\pm\). These solutions are real, and spherical symmetry gives
\[
 m_\epsilon=\int w_+=\int w_-=\|w_\pm\|_L^2
    =\sup_{f\in X_\pm\setminus\{0\}}
       \frac{|\int f|^2}{\langle Lf,f\rangle}\asymp\epsilon^3.
\]
The upper bound follows from (3). For the lower bound use a fixed nonnegative smooth bump rescaled to the cap. Its integral is of order \(\epsilon^2\), and its squared \(H^{1/2}\) norm is \(O(\epsilon)\) by the two-dimensional fractional seminorm scaling. Smoothness of \(q\) gives \(\sup_{D_\pm}|q-q_\pm|=O(\epsilon)\). The preceding operator estimate in (2) now yields
\[
 \left\|g-q_+w_+-q_-w_-\right\|_*=O(\epsilon^{5/2}).
\]
In particular the total \(L^1\) error is \(O(\epsilon^4)\) and \(\|w_\pm\|_1=O(\epsilon^3)\). In the Poisson representation in the whole ball, the kernel and each prescribed \(x\)-derivative differ from their values at the respective pole by \(O_K(\epsilon)\). This proves (1) with an \(O_{K,j}(\epsilon)\) error after normalization.

## A transverse common zero of the two real kernels

Put \(\mu=z/r\). The north-pole kernel has the expansion
\[
 H_R(r,\mu):=4\pi R^2P_R(x,p_+)
 =\sum_{\ell\ge0}(2\ell+1)\frac{j_\ell(r)}{j_\ell(R)}P_\ell(\mu).
                                                                    \tag{4}
\]
The south-pole expression is \(H_R(r,-\mu)\). Let \(R_0=2\pi\). Only \(j_0(R_0)\) vanishes. For degrees \(1\le\ell\le8\) this follows by the finite recurrence below. For \(\ell\ge9\), use the first two terms of the alternating spherical Bessel series,
\[
 \frac{x^\ell}{(2\ell+1)!!}
 \left(1-\frac{x^2}{2(2\ell+3)}\right)
 \le j_\ell(x)\le \frac{x^\ell}{(2\ell+1)!!},
 \qquad 0<x\le2\pi .
                                                                    \tag{5}
\]
The terms decrease because \( (2\pi)^2<40\) and \(\ell\ge9\). The same bounds hold with slightly increased upper radius in a fixed neighborhood of \(R_0\) if that radius still has square below \(40\).

Near \((R,r)=(2\pi,\pi)\), the expression \(j_0(R)H_R(r,0)\) extends smoothly across \(R=2\pi\) with value \(j_0(r)\). This follows termwise from (5), the ratio \(r/R<1\) staying uniformly below one, and the adjacent-order recurrences for differentiated terms. Since \(j_0'(\pi)\ne0\), there is a smooth radius \(r(R)\) near \(\pi\) with \(H_R(r(R),0)=0\) and \(\partial_r H_R(r(R),0)\ne0\) for nearby nonresonant \(R\). For transversality we need the angular derivative, whose degree-zero term vanishes identically. Its value at the limiting point is
\[
 D=\sum_{\ell\ {\rm odd}}(2\ell+1)
              \frac{j_\ell(\pi)}{j_\ell(2\pi)}P_\ell'(0)<0.        \tag{6}
\]

Here are explicit bounds for (6). In degrees \(1,3,5,7\) the summands belong respectively to \(\{-6\},(-18,-17),(2,3),(-1,0)\). For a reproducible rational check use \(p=314159265358979323846/10^{20}\in(\pi-10^{-20},\pi)\), \(p\le\pi\le p+10^{-20}\), the starting values \(j_0(c\pi)=0\), \(j_1(c\pi)=-(-1)^c/(c\pi)\) for \(c=1,2\), and \(j_{\ell+1}(x)=(2\ell+1)j_\ell(x)/x-j_{\ell-1}(x)\). The derivatives in these degrees are \(1,-3/2,15/8,-35/16\). The same recurrence encloses \(j_\ell(2\pi)\) for \(\ell=1,\ldots,8\) in order in
\[
 (-0.160,-0.159),\ (-0.077,-0.075),\ (0.098,0.100),\
 (0.185,0.187),\ (0.167,0.169),\ (0.107,0.109),\
 (0.054,0.056),\ (0.023,0.025).
\]
The bound on \(\pi\) follows for example from Machin's formula and the alternating series for arctangent. For every odd \(\ell\ge9\), (5) gives
\(0<j_\ell(\pi)/j_\ell(2\pi)\le21\,2^{-\ell}\), and
\(|P_\ell'(0)|=|\ell P_{\ell-1}(0)|\le\ell\).
The absolute tail of (6) is bounded by
\(21\sum_{\ell\ge9,\ {\rm odd}}(2\ell+1)\ell\,2^{-\ell}
=12607/1152<11\).
Together the bounds give \(D<-9\). Continuity therefore gives \(\partial_\mu H_R(r(R),0)\ne0\) for all sufficiently close nonresonant \(R\). The two reflected kernels have respective gradients \((H_r,H_\mu)\) and \((H_r,-H_\mu)\) at their common equatorial zero and hence independent differentials. The change to meridian coordinates \((\rho,z)\) is nonsingular there.

## The actual incident wave supplies independent complex weights

For every positive radius, including interior Dirichlet frequencies, the exterior full-ball conormal has the convergent series
\[
 q(\mu)=\sum_{\ell\ge0}(2\ell+1)i^\ell
                 \frac{-i}{R^2 h_\ell^{(1)}(R)} P_\ell(\mu).
\]
This follows from the spherical Wronskian in the full-ball partial-wave solution. The two pole values depend real-analytically on the positive radius. The series is locally normally convergent also in a sufficiently small complex disk around each positive radius: finitely many nonvanishing Hankel denominators persist there, and the large-order fixed-argument estimates are uniform on the closed disk. The first two degrees give
\[
 q_\pm=\frac{e^{-iR}}{R}\left(1\pm3iR+O(R^2)\right)
              \qquad (R\downarrow0).
\]
The degrees \(\ell\ge2\) have total size \(O(R)\) before factoring \(e^{-iR}/R\). Indeed for \(0<R<1\) the Neumann ratio \(y_1/y_0=1/R+\tan R\) is at least \(1/R\), and the recurrence propagates \(y_\ell/y_{\ell-1}\ge\ell/R\) to every degree. Hence \(|h_\ell(R)|\ge|y_\ell(R)|\ge\ell!\cos(R)/R^{\ell+1}\), which gives the claimed uniform tail. Thus \(\operatorname{Im}(\bar q_+q_-)=-6/R+O(1)\), and the zeros of this real-analytic determinant are isolated on \(R>0\). Choose a fixed nonresonant \(R\) sufficiently close to \(2\pi\) for the transverse intersection above and with this determinant nonzero. The two complex coefficients in (1) then give an invertible real-linear change of coordinates on the values of the two real kernels.

By (1) the screen field, divided by \(m_\epsilon\), has a regular zero in the meridional plane near \((r(R),0)\) for every sufficiently small fixed positive \(\epsilon\). The assertion follows from \(C^1\) stability of a transverse zero in two variables, using a closed small disk on whose boundary the limiting map has nonzero degree and on which the differential is uniformly invertible. Rotational invariance turns the meridian point into a regular zero circle.

## Positive thickness and the periodic trajectories

Fix one of these small openings. The screen can be approximated from outside by nested smooth solids of revolution \(K_h\) shrinking to it. For example use \(r,\mu\) as above, put \(c=\cos(\epsilon/R)\), and define \(\Phi(\mu)=0\) for \(|\mu|\le c\) and \(\Phi(\mu)=\exp(-1/(|\mu|-c))\) for \(|\mu|>c\). Take
\[
               K_h=\{(r-R)^2+\Phi(\mu)\le h^2\}
\]
at small positive \(h\) in the radial neighborhood \(R/2<r<3R/2\). Each level boundary is regular by differentiation in \(r\) except at \(r=R\), where \(\Phi'\ne0\). Choose \(h\) so small that the whole set avoids both polar axes. The meridional cross section is a smooth disk at positive cylindrical radius, so \(K_h\) is a solid torus with connected exterior.

On an enclosing ball impose the exact outgoing Dirichlet-to-Neumann condition on the scattered field. The \(H^1\) spaces of zero extensions from the exteriors of \(K_h\) increase as \(h\downarrow0\), and their union is dense in the corresponding screen space. To see the latter statement, define the Dirichlet screen space by the closure of smooth functions vanishing in a neighborhood of \(\Gamma_\epsilon\), with free outer trace. Each such function vanishes on \(K_h\) for small \(h\). Equivalently the space imposes zero trace on the two faces, since the rim is a smooth curve of zero capacity. The enclosing-ball variational forms on these subspaces have the same bounded coefficients and a common Gårding inequality. If the \(H^1\) norms of the total fields were unbounded, a sequence normalized by its norms would converge weakly in \(H^1\) and strongly in \(L^2\) along a subsequence. Testing first on the dense union gives a homogeneous outgoing screen solution in the weak limit. Exterior Rellich uniqueness and continuation in the connected complement of the perforated sphere give zero; the Gårding inequality contradicts normalization. Applying the same test argument to the bounded physical solutions gives weak \(H^1\) and strong \(L^2\) convergence to the screen field. Interior elliptic regularity gives \(C^j\) convergence on compact subsets disjoint from the screen. Thus sufficiently small positive \(h\) preserves the transverse meridional zero for an actual smooth obstacle \(A=\operatorname{int}K_h\). Uniqueness preserves exact axial symmetry at every stage.

At its zero \((\rho_0,z_0)\), set \(U=u+iv\) and \(\delta=u_\rho v_z-u_zv_\rho\ne0\). In a small meridian disk there is a real stream function \(\psi\) satisfying
\[
 \partial_\rho\psi=\rho J_z,\qquad \partial_z\psi=-\rho J_\rho .
\]
Its compatibility is precisely \(\partial_\rho(\rho J_\rho)+\partial_z(\rho J_z)=0\). At the zero, the meridian differential of \((J_\rho,J_z)\) is \(\delta\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\). Hence \(D^2\psi=\rho_0\delta I\), a definite matrix. By the Morse lemma, small adjacent levels are smooth circles bounding a disk about the zero. The current has no azimuthal component and is nonvanishing and tangent to each such circle. Every trajectory on one of them is periodic. Rotating this disk about the physical axis gives \(T\), whose regular trajectories each enclose exactly one transverse meridian zero. The local degree has absolute value one and \(d(\arg U)(J)=|J|^2/|U|^2>0\), so each positive period gains \(2\pi\). Rotations and Euclidean scaling recover the specified \(k,d\).

The earlier comparison-shell winding argument gives constraints on bounded components of the nonzero set. The torus here is a bounded invariant region of the current with a regular nonzero streamline boundary. The previous physical vortex construction produces closed zero curves under nonsymmetric approximations, which do not supply the meridional first integral used here. The compact Dirichlet-scatterer formulation used for the intermediate screen is also given by Caetano and coauthors. [Comparison-shell winding](./winding-cover-propagating-shell-bands-and-exterior-flux-splitting.md), [closed vortices in a physical single-plane field](./resume-closed-vortices-of-one-physical-soft-body-12.md), and [Caetano et al., *Integral equation methods for acoustic scattering by fractals*](https://arxiv.org/abs/2309.02184).

