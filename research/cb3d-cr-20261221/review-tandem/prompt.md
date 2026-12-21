Run_id: 20261221T111739Z_97538d45be66. Statement: Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.

Let $Z$ be the sound-soft total on $E$ for that same incidence, $\nu$ the outer normal of $Q$ and $g=(\Re q,\Im q)^t$ for $q=\partial_\nu Z$ from $E$ on $\Sigma$. Write $\gamma$ for trace on $\Sigma$. For real bounded symmetric $R,H$ on $L^2(\Sigma;\mathbb R)$ acting by complex linearity, $C=R+iH$, $H\ge c\,\mathrm{Id}$ with $c>0$, define
$$
 (\Delta+1)v_j=0\text{ in }Q,\quad v_j|_I=0,\quad
 (\partial_\nu+C\gamma)v_j=g_j\text{ on }\Sigma,\qquad
 V_{ij}=\int_\Sigma g_i\gamma v_j,\quad \Phi=-\Im\mathrm{tr}\,V .
$$
Prove well-posedness, independence of the two real inputs, $V^t=V$, $-\Im V\ge0$ and $\Phi=0$ exactly for equality of the two complete complex far fields, without restrictions on multiplicity. Give the shape derivative with $O$ fixed.

Use the following one fixed operator for descent. In a face geodesic collar of $\Sigma$ let $s$ be distance from the seam, $\theta$ arclength on it, $\chi$ a real smooth cutoff supported in the collar and equal to one near zero. Put
$$
 a_p=\chi s^{\alpha_p},\quad
 128\alpha=(34,35,38,44),\quad i(p)=(1,2,1,2)_p,\quad
 \zeta=(1,1,i,i),\quad
 C=i\,\mathrm{Id}+\epsilon\sum_{p=1}^4
 \zeta_p(a_p\otimes g_{i(p)}+g_{i(p)}\otimes a_p).
$$
Here $(a\otimes g)w=a\int_\Sigma gw$ and $0<\epsilon$ is sufficiently small as specified below. Show that every $\Phi>0$ admits a strict descent by a real smooth normal velocity compactly supported in $I$, preserving legality, and derive quantitative lower bounds in each $C^m$ velocity norm. Prove the actual curved-edge expansion through the powers $1+\alpha_p$ in $\partial_\nu v$ and a stronger bound near small mismatch if the leading real pressure vectors at the seam span $\mathbb R^2$. Give a nonlinear step with a second step on the updated body and specify what the resulting level estimates do and do not pay for. No existence of a zero or decision of general uniqueness is asserted.

## Descent while keeping the entire resonant eigenspace at one

Retain the physical hypotheses, coordinates, fixed $O$, fixed four-power operator and Robin loss $\Phi$ above. Suppose the **full** room Dirichlet eigenspace at one is nonempty, with orthonormal real basis $e_1,\ldots,e_m$. Put $p_i=\partial_{\nu_Q}e_i|_I$, $n_i=\partial_{\nu_Q}e_i|_\Sigma$, $N=\mathrm{span}_{\mathbb R}\{n_i\}$. Assume the full matrix map
$$
       h\longmapsto\left(\int_I h p_i p_l\right)_{i,l=1}^m           \tag{J1}
$$
on real compactly supported smooth speeds is onto the real symmetric matrices. This is automatic for $m=1,2$. Alternatively require symmetry under $J(x,y,z)=(x,-y,z)$ of the material and of all changes, with a parity basis. In this case require surjectivity just onto the two symmetric parity blocks on the invariant speeds, and a nonzero even eigenspace. This includes even multiplicity two plus odd multiplicity one whenever that four-entry map has full rank.

For every $0<\varepsilon<1$ there is a fixed real self-adjoint operator $D$ on $L^2(\Sigma;\mathbb R^2)$ with $\|D-\mathrm{Id}\|\le\varepsilon$ depending only on the fixed face and optional symmetry, such that for
$$
          \Psi=\min_{f\in N\times N}
                       \langle g-f,D(g-f)\rangle                    \tag{J2}
$$
the following hold. The operator $D$ is used only as a norm on the two residuals and is not part of either boundary condition. It remains fixed for all moves. We use $\varepsilon$ independently of the positive parameter of the Robin impedance.

* At every mismatch, a true smooth buried motion exists which strictly decreases **both** $\Phi$ and $\Psi$, with exact preservation of the entire eigenspace multiplicity at one, the parity dimensions if imposed, and all geometric conditions. If the optimal fit $f$ is nonzero, the two differentials on this constrained manifold are linearly independent. When $f=0$ the pressure improvement can be made strictly quadratic while the Robin improvement is linear.

* With nonzero fit there is an exact local motion $\Phi(t)=(1-t)\Phi(0)$ and $\Psi(t)=(1-t)\Psi(0)$ for small $t$, repeated at the updated point. There is a uniform small relative interval on compact smooth families on which the rank hypotheses persist, the full spectral gaps persist and the fit and the two losses stay away from zero. No uniform control near zero is assumed.
* If the ordinary unweighted pressure distance squared has nonzero constrained differential, the two independent differentials assertion also holds for this ordinary distance squared and $\Phi$. At other configurations the claimed general pressure assertion uses the fixed equivalent norm (J2).

In every case $\Psi$ is bounded above and below by $1\pm\varepsilon$ times the unweighted squared distance. Its zero would give an exact physical match. The theorem asserts no global path or terminal example.
. Proof:
# theorem thm:tandem_pressure_descent

## statement
Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.

Let $Z$ be the sound-soft total on $E$ for that same incidence, $\nu$ the outer normal of $Q$ and $g=(\Re q,\Im q)^t$ for $q=\partial_\nu Z$ from $E$ on $\Sigma$. Write $\gamma$ for trace on $\Sigma$. For real bounded symmetric $R,H$ on $L^2(\Sigma;\mathbb R)$ acting by complex linearity, $C=R+iH$, $H\ge c\,\mathrm{Id}$ with $c>0$, define
$$
 (\Delta+1)v_j=0\text{ in }Q,\quad v_j|_I=0,\quad
 (\partial_\nu+C\gamma)v_j=g_j\text{ on }\Sigma,\qquad
 V_{ij}=\int_\Sigma g_i\gamma v_j,\quad \Phi=-\Im\mathrm{tr}\,V .
$$
Prove well-posedness, independence of the two real inputs, $V^t=V$, $-\Im V\ge0$ and $\Phi=0$ exactly for equality of the two complete complex far fields, without restrictions on multiplicity. Give the shape derivative with $O$ fixed.

Use the following one fixed operator for descent. In a face geodesic collar of $\Sigma$ let $s$ be distance from the seam, $\theta$ arclength on it, $\chi$ a real smooth cutoff supported in the collar and equal to one near zero. Put
$$
 a_p=\chi s^{\alpha_p},\quad
 128\alpha=(34,35,38,44),\quad i(p)=(1,2,1,2)_p,\quad
 \zeta=(1,1,i,i),\quad
 C=i\,\mathrm{Id}+\epsilon\sum_{p=1}^4
 \zeta_p(a_p\otimes g_{i(p)}+g_{i(p)}\otimes a_p).
$$
Here $(a\otimes g)w=a\int_\Sigma gw$ and $0<\epsilon$ is sufficiently small as specified below. Show that every $\Phi>0$ admits a strict descent by a real smooth normal velocity compactly supported in $I$, preserving legality, and derive quantitative lower bounds in each $C^m$ velocity norm. Prove the actual curved-edge expansion through the powers $1+\alpha_p$ in $\partial_\nu v$ and a stronger bound near small mismatch if the leading real pressure vectors at the seam span $\mathbb R^2$. Give a nonlinear step with a second step on the updated body and specify what the resulting level estimates do and do not pay for. No existence of a zero or decision of general uniqueness is asserted.

## Descent while keeping the entire resonant eigenspace at one

Retain the physical hypotheses, coordinates, fixed $O$, fixed four-power operator and Robin loss $\Phi$ above. Suppose the **full** room Dirichlet eigenspace at one is nonempty, with orthonormal real basis $e_1,\ldots,e_m$. Put $p_i=\partial_{\nu_Q}e_i|_I$, $n_i=\partial_{\nu_Q}e_i|_\Sigma$, $N=\mathrm{span}_{\mathbb R}\{n_i\}$. Assume the full matrix map
$$
       h\longmapsto\left(\int_I h p_i p_l\right)_{i,l=1}^m           \tag{J1}
$$
on real compactly supported smooth speeds is onto the real symmetric matrices. This is automatic for $m=1,2$. Alternatively require symmetry under $J(x,y,z)=(x,-y,z)$ of the material and of all changes, with a parity basis. In this case require surjectivity just onto the two symmetric parity blocks on the invariant speeds, and a nonzero even eigenspace. This includes even multiplicity two plus odd multiplicity one whenever that four-entry map has full rank.

For every $0<\varepsilon<1$ there is a fixed real self-adjoint operator $D$ on $L^2(\Sigma;\mathbb R^2)$ with $\|D-\mathrm{Id}\|\le\varepsilon$ depending only on the fixed face and optional symmetry, such that for
$$
          \Psi=\min_{f\in N\times N}
                       \langle g-f,D(g-f)\rangle                    \tag{J2}
$$
the following hold. The operator $D$ is used only as a norm on the two residuals and is not part of either boundary condition. It remains fixed for all moves. We use $\varepsilon$ independently of the positive parameter of the Robin impedance.

* At every mismatch, a true smooth buried motion exists which strictly decreases **both** $\Phi$ and $\Psi$, with exact preservation of the entire eigenspace multiplicity at one, the parity dimensions if imposed, and all geometric conditions. If the optimal fit $f$ is nonzero, the two differentials on this constrained manifold are linearly independent. When $f=0$ the pressure improvement can be made strictly quadratic while the Robin improvement is linear.

* With nonzero fit there is an exact local motion $\Phi(t)=(1-t)\Phi(0)$ and $\Psi(t)=(1-t)\Psi(0)$ for small $t$, repeated at the updated point. There is a uniform small relative interval on compact smooth families on which the rank hypotheses persist, the full spectral gaps persist and the fit and the two losses stay away from zero. No uniform control near zero is assumed.
* If the ordinary unweighted pressure distance squared has nonzero constrained differential, the two independent differentials assertion also holds for this ordinary distance squared and $\Phi$. At other configurations the claimed general pressure assertion uses the fixed equivalent norm (J2).

In every case $\Psi$ is bounded above and below by $1\pm\varepsilon$ times the unweighted squared distance. Its zero would give an exact physical match. The theorem asserts no global path or terminal example.

## proof
### Three domains and the two quadratic forms

We use the standard elementary background of Helmholtz theory. On a bounded obstacle with Lipschitz boundary and connected exterior the zero Dirichlet scattering problem for an entire plane wave has a unique locally finite $H^1$ total (including up to the wall) with outgoing scattered part. Two outgoing solutions of the Helmholtz equation beyond a ball with the same full far field agree there by Rellich's lemma. One can obtain these facts by expansion in spherical harmonics outside a larger sphere. The outgoing components are multiples of $h_\ell^{(1)}(r)$ with nonzero leading coefficients. For the variational construction on the truncated exterior the exact outer Dirichlet-to-Neumann map at radius $L$ has multipliers $(h_\ell^{(1)})'(L)/h_\ell^{(1)}(L)$ with strictly positive imaginary part by the Wronskian and leading real part $-(\ell+1)/L+O(1)$ by the fixed-argument large-order Bessel formula. Thus its negative contributes a positive principal form on $H^{1/2}$ up to compact terms. The truncated form is Fredholm by adding a mass and using the compact embeddings, and the imaginary part and continuation give uniqueness. One imposes the inhomogeneous outer condition by applying $\partial_r-\mathrm{DtN}$ to the plane. The limiting amplitude convention follows from the same expansion or Green's formula. Throughout we use the usual Sobolev trace, compactness, local smooth-boundary elliptic estimates and interior analyticity for Helmholtz. The edge estimates needed in addition are proved below.

The two transverse one-sided walls give the exposed and buried faces in the statement, including
$$G_A=E\ \dot\cup\ \Sigma\ \dot\cup\ Q.$$
The second exterior is its mirror. In particular the chamber and the mirror chamber supply positive symmetric difference. The envelope is Lipschitz, $Z=Z\circ M$ by uniqueness, and off the seam it is smooth up to the faces. We prove below that $g=sG(\theta)+O(s^{2-1/16})$ with smooth coefficients and differentiated estimates. Any fixed real combination annihilating $g$ would give a real combination of the two totals zero along with its normal derivative on an open face. Zero extension through a subpatch is weak Helmholtz and hence analytic, so the combination vanishes throughout $E$. At infinity the same combination of $\cos z,\sin z$ would be $O(r^{-1})$. Taking fixed $z=0,\pi/2$ and going to infinity in a transverse direction gives both coefficients zero.

Use $X=\{v\in H^1(Q):v|_I=0\}$ with its full $H^1$ norm. The weak operator is represented bilinearly by
$$
 a(u,w)=\int_Q(\nabla u\cdot\nabla w-uw)+
 \int_\Sigma (C\gamma u)\gamma w .
$$
The load is $\ell_j(w)=\int_\Sigma g_j\gamma w$. Conjugation of the test is allowed. Relative to the coercive form with positive mass the two differences are compact by compact volume and $L^2$ trace maps. A null solution tested against its conjugate has zero trace on $\Sigma$ by the positive imaginary part. It has zero conormal there as well, hence vanishes by local continuation and connectedness. This gives the unique bounded inverse even at full Dirichlet resonances. Symmetry gives $V_{ij}=a(v_i,v_j)$. For real $\xi$ test the combination $\sum\xi_jv_j$ against its conjugate. With $K=-\Im V$ (entrywise imaginary part),
$$
 \xi^t K\xi=\|H^{1/2}\textstyle\sum_j\xi_j\gamma v_j\|_2^2,\qquad
 \Phi=\sum_j\|H^{1/2}\gamma v_j\|_2^2 .
 \tag{R1}
$$
Also $\|V\|_2\le \left(\sum\|g_i\|_2^2/c\right)^{1/2}\sqrt\Phi$, using the operator norm for matrices.

If $\Phi=0$ both traces vanish, the nonlocal terms are zero and both solutions are real by conjugation and uniqueness (the conjugate again has zero trace and the same real conormal). Glue $v_1+iv_2$ on $Q$ to $Z$ on $E$. This gives an $H^1_{\rm loc}$ field, also $H^1$ on bounded truncations of the fluid, by equality of the two traces on $\Sigma$. In the distributional equation the two outward fluxes $q$ and $-q$ cancel on the open face. The edge lies on the physical boundary and is avoided by compactly supported tests in the fluid. There is no interior edge source. On $I$ and $M\Sigma$ the trace is zero and the remainder of the wall has area zero. The scattered part is exactly the outgoing one at infinity. Thus it is $U_A$, and reflection gives $U_B$ with the same incident coefficient and the same field on $E$. Conversely equality of far fields gives equality on $E$ by Rellich and continuation, hence zero on both exposed faces and equality with $Z$ by exterior uniqueness. The restriction of $U_A$ to $Q$ has zero Dirichlet trace on both faces. Its real parts in the sense of the two quadratures have conormals $g_j$ on the open $\Sigma$ by interior smoothness there. To pass to weak tests up to the seam, one can first truncate boundedly the real and imaginary parts of an $X$ test and then cut out the edge by a logarithmic cutoff between radii $\delta^2,\delta$. The squared $L^2$ gradient cost is $O(1/|\log\delta|)$ and the cutoffs converge in this use in $H^1$. Integration away from the edge and density prove the mixed identities. Thus the two components are $v_j$, giving $\Phi=0$. At zero the chamber necessarily contains two independent real Dirichlet modes by independence of $g$. For any original $k,d$, the transformation $X=k^{-1}P X_{\rm mod}$, $P$ orthogonal with $P e_z=d$, preserves all the material conditions and sends the far field to $k^{-1}F(P^t\omega)$ by direct substitution.

### First variation and admissible graphs

Use normal speed $h\in C_c^\infty(I;\mathbb R)$ with the $Q$ sign, extend $h\nu$ smoothly by a vector field $Y$ supported near that compact set off $\Sigma$ and the seam, and use $\mathrm{Id}+\tau Y$. Near $I$ it changes the boundary of $A$, and its reflection changes $B$ on $MI$. Both are diffeomorphic motions preserving their exteriors. Supports can be taken inside $B\cap\{x<0\}$ and respectively $A\cap\{x>0\}$. This leaves $O,\Sigma$ fixed, preserving the partition, connectedness and the smooth joins. Pullback keeps the load and boundary form fixed. In the volume it replaces the identity by $J D^{-1}D^{-t}$ and mass by $J$, $D=\mathrm{Id}+\tau DY,\ J=\det D$. Inversion in bounded operators is analytic for small $\tau$. Thus $DV_{ij}=-a'(v_i,v_j)$ by symmetry. The differentiated form is the integral of the divergence of
$$
 Y(\nabla v_i\cdot\nabla v_j-v_i v_j)
  -(Y\cdot\nabla v_i)\nabla v_j-(Y\cdot\nabla v_j)\nabla v_i .
$$
This identity follows by differentiation and the equation on the support, where smoothness up to $I$ is local. The only flux is $-h b_i b_j$, $b_j=\partial_\nu v_j|_I$. Therefore with $b=(b_1,b_2)^t$,
$$
 DV_{ij}[h]=\int_I h b_i b_j,\qquad
 D\Phi[h]=-\int_I h\,\Im(b^t b).
 \tag{R2}
$$
The full nonlocal transpose has already been used in $a$. There is no Hermitian factor in (R2). For the specified finite sum it suffices to fix
$$0<\epsilon\le [4(1+\sum_{p=3,4}\|a_p\|_2\|g_{i(p)}\|_2)]^{-1}$$
since each rank-two summand has norm at most $2\|a_p\|_2\|g_{i(p)}\|_2$. This gives $H\ge\mathrm{Id}/2$. From here on we use that same fixed choice.

### Right angles with an edge variable

Here are details for the estimates used in the power extraction. Work on a small edge collar of either domain, with coordinates $(s,y,\theta)$ and $s=r\cos\varphi,\ y=r\sin\varphi,\ 0<\varphi<L=\pi/2$. The edge parametrization is denoted $P(\theta)$. Add the two face geodesic parametrizations and subtract $P(\theta)$ to get the collar map. In the chamber the positive $s$ axis lies in $\Sigma$ and the positive $y$ axis in $I$. In the exterior use $\Sigma,M\Sigma$ respectively. The differential is orthonormal at the edge. By smoothness, compactness and transversality these are valid charts for small $r$. In each such chart write $O_*(r^\lambda)$ for a bound by a constant times $r^\lambda$ also after any fixed number of $r\partial_r,\partial_\varphi,\partial_\theta$ differentiations (on faces use the tangential ones). Bounds at a given finite derivative order below only need finitely many smooth norms of the data. The leading transverse operator is $\Delta_\perp=\partial_s^2+\partial_y^2$. The difference $\mathcal D=\Delta+1-\Delta_\perp$ has smooth coefficients with pure transverse second order coefficients $O(r)$. It maps $O_*(r^\lambda)$ to $O_*(r^{\lambda-1})$. The outer derivatives on the two axes are respectively $-\partial_y$ and $-\partial_s$, each plus a first order smooth operator with coefficients $O(r)$. Thus these corrections take $O_*(r^\lambda)$ to $O_*(r^\lambda)$.

First, the local fields $u=Z$ or $u=v_j$ satisfy $O_*(1)$. We give the regularity argument for $Z$ first, and use the resulting estimates on $g$ before applying it to $v_j$. In the mixed case write the finite rank feedback as prescribed scalar multiples of functions on $\Sigma$, leaving only the local $i\gamma$ on the left. Each scalar is bounded by a fixed multiple of the $H^1$ solution norm. All edge-tangential derivatives of the resulting Neumann data are locally $L^2$ up to the edge and $O_*(1)$ off it. The DD case has zero data.

In the weak equation on the collar, local tangential differences in $\theta$ give $\partial_\theta^j u$ locally in $H^1$ up to the edge for every $j$. Explicitly one translates in the periodic coordinate, subtracts and divides by the increment, and tests by the conjugate difference times a squared radial cutoff. The principal form bounds the cut-off gradient by ellipticity, up to a multiple of the $L^2$ norm of the difference, bounded by the previous $H^1$ norm. The leading boundary term $i$ times the real translated density has zero real part in this test. Coefficient differences are bounded times earlier $H^1$ norms in the volume and earlier trace norms on the face. The data differences are bounded in $L^2$. Cauchy's inequality with absorption and the trace inequality $\|w\|^2_{L^2(\partial)}\le\eta\|\nabla w\|_2^2+C_\eta\|w\|_2^2$ bound the cut-off $H^1$ norm independently of the increment. Dirichlet conditions are preserved throughout. Passing to weak limits and iterating the differentiated equation with nested cutoffs gives the claim.

By one-dimensional Sobolev embedding this gives, uniformly at each $\theta$, bounded transverse $H^1$ norms of $\partial_\theta^j u$. Poincaré in the transverse angle, using at least one zero face, bounds the transverse integral of $|\partial_\theta^j u|^2/r^2$. On any physical coordinate box of side comparable to $r$ in a dyadic annulus the three-dimensional $L^2$ norm of each such derivative is therefore $O(r^{3/2})$. After isotropic scaling the $L^2$ norms are bounded. Cover by smaller boxes meeting at most one face and use ordinary local elliptic estimates there. For clarity, the estimates used on nested boxes for a smooth uniformly elliptic scalar equation bound the smaller $H^{l+2}$ norm by a multiple of the larger $L^2$ norm, the $H^l$ norm of its right side and, on a flat face, the $H^{l+1/2}$ conormal or $H^{l+3/2}$ Dirichlet data norm. A smooth bounded zeroth order term on a conormal face is allowed. Scaled coefficients have uniform smooth bounds and the conormal data acquire a factor $r$. For tangential derivatives the differentiated volume and boundary terms involve only lower tangential derivatives with bounded scaled coefficients applied to at most two and one scaled derivatives respectively. Induction in $j$, with all finite orders available for the preceding $j$, and Sobolev embedding give $O_*(1)$.

Use the following elementary improvement. If $u=O_*(1)$, $\Delta_\perp u=O_*(r^{\lambda-2})$ with zero upper Dirichlet and either zero lower Dirichlet or $-\partial_yu|_{y=0}=O_*(s^{\lambda-1})$, then for positive $\lambda$ outside the angular spectrum of degrees,
$$
 u=\sum_{0<\mu<\lambda} d_\mu(\theta)r^\mu e_\mu(\varphi)+O_*(r^\lambda).
 \tag{R3}
$$
The pairs are $(2j,\sin(2j\varphi))$ for DD, $j\ge1$, or $(2j+1,\cos((2j+1)\varphi))$ for ND, $j\ge0$. To prove this write $t=\log(r/r_0)\le0$. In the mixed case subtract a smooth angular multiple of $r$ times the given conormal on the lower axis, choosing the angular multiplier with derivative $-1$ there and zero near $L$. This subtracts $O_*(r^\lambda)$. Now $\partial_t^2+\partial_\varphi^2$ has right side $f=O_*(e^{\lambda t})$ and homogeneous boundary conditions. For a normalized angular component a bounded particular solution on $t<0$ is
$$
 -\int_{-\infty}^0 e^{-\mu|t-\tau|}f_\mu(\tau)\,\frac{d\tau}{2\mu}.
$$
The remaining bounded homogeneous solution is a multiple of $e^{\mu t}$. For $\mu<\lambda$ extract the $e^{\mu t}$ coefficient of the integral by extending the part with $\tau>t$ down to $-\infty$. The difference is $O(e^{\lambda t})$. For all higher modes together the angular $L^2$ bound follows by Minkowski, with kernel dominated by $e^{-\mu_+|t-\tau|}/(2\mu_+)$ for the least degree $\mu_+>\lambda$. Homogeneous coefficients at $0$ are square summable by the trace there and the integral bound. All these estimates hold also for each $\theta$ derivative. The local elliptic estimates on unit substrips with homogeneous Dirichlet or Neumann data recover all $t,\varphi$ derivatives of the remainder, including at the endpoints in $\varphi$. This proves (R3).

Set $\delta=1/16$. Apply (R3) to the exterior total with $\Delta_\perp Z=-\mathcal D Z$ successively at $1-\delta,2-\delta,3-\delta$. This gives
$$
 Z=d_2(\theta)r^2\sin(2\varphi)+O_*(r^{3-\delta}),\qquad
 g=sG(\theta)+O_*(s^{2-\delta}).
 \tag{R4}
$$
The direction into $E$ here gives $G=2(\Re d_2,\Im d_2)^t$. In particular the open-face derivative is $L^2$ and agrees with the full weak flux on the face (use the same edge cutoff or the vanishing first derivative bound). This justifies all uses of data regularity above.

### Two layers of nonintegral powers

Use $v=(v_1,v_2)^t$, $A_p=\int_\Sigma a_p\gamma v$, $W_p=\epsilon\zeta_p V_{i(p),:}^t$ and
$$
 D=G-\epsilon\sum_p\zeta_p G_{i(p)} A_p .
$$
The conormal of $v$ on $\Sigma$ near the seam is
$$
 -i\gamma v-\sum_p s^{\alpha_p} W_p+sD+O_*(s^{2-\delta}).
 \tag{R5}
$$
Here $|D-G|\le C\sqrt\Phi$ by (R1), as also for fixed numbers of $\theta$ derivatives of this difference. The transpose term in the operator contributes to $D$.

The estimate $O_*(1)$ and (R3) first give $v=O_*(r^{1-\delta})$. Put $\lambda_p=1+\alpha_p$ and
$$
 P_p=-\frac{r^{\lambda_p}\sin(\lambda_p(L-\varphi))}
                {\lambda_p\cos(\lambda_p L)},\qquad
 c_p=\frac1{\cos(\lambda_p L)}<0 .
$$
Then $P_p$ vanishes on $I$, its flat lower outer derivative is $-s^{\alpha_p}$, and its flat upper outer derivative is $c_p y^{\alpha_p}$. In fact those derivatives are $-r^{-1}\partial_\varphi$ and $+r^{-1}\partial_\varphi$ respectively. Subtract $\sum_p P_p W_p$. In the flat equation the right side is $O_*(r^{-\delta})$, and the remaining flat Neumann data are $O_*(s^{1-\delta})$, including the metric corrections. Use (R3) at $2-\delta$ to obtain
$$
 v=sB(\theta)+\sum_p P_p W_p+O_*(r^{2-\delta}).
 \tag{R6}
$$
For the next step expand the smooth coefficients of $\mathcal D$ and of the lower conormal correction. Keep their leading actions of degrees $d-1,d$ respectively on each displayed degree-$d$ term of (R6). These actions use only linear transverse Taylor coefficients times pure transverse second derivatives and constant coefficients times transverse first derivatives in the volume, and linear coefficients times transverse first derivatives on the face. Mixed transverse-edge second derivatives have coefficients zero at the edge, so cost an extra power. Include also $-i$ times each displayed trace and $sD$ in the lower data. For each degree $d=1,\lambda_p$ the correction $r^{d+1}F(\varphi,\theta)$ has zero upper value, prescribed lower $-F'(0)$ equal to the coefficient of the residual flat datum, and $F''+(d+1)^2F$ equal to the coefficient in $-\mathcal D v$. This angular ODE is uniquely solvable since $\cos((d+1)L)\ne0$. Its contribution from $D$ alone is $-sy D$, with flat upper derivative $yD$. The other contributions are smooth linear multiples of $B$ or of the respective $W_p$. After subtraction the volume and boundary errors are $O_*(r^{1-\delta})$ and $O_*(s^{2-\delta})$. Apply (R3) at $3-\delta$, noting that the old degree one has already been removed. In particular there is no resonant logarithm at any of the extracted degrees. Taking the true upper normal and including its leading metric corrections proves
$$
 \begin{split}
 b(y,\theta)&=b_0+\sum_p c_p W_p y^{\alpha_p}
           +y b_1 +\sum_p d_p W_p y^{1+\alpha_p}
           +O_*(y^{2-\delta}),\\
 b_0&=-B,\qquad b_1=D+d_0 B .
 \end{split}\tag{R7}
$$
Here $d_0,d_p$ denote smooth complex scalar multipliers from these linear operations, identical for the two components. These symbols are local to (R7). This derivation uses the actual metric and only drops terms after estimating their orders.

### Descent and the size of the signal

Use $f_T=\Im(b^t T b)$ for a real symmetric matrix $T$. The degree list for (R7) squared below $2-\delta$ is contained in
$$
 \mathcal S_0=\{0,\alpha_p,\alpha_p+\alpha_q: p\le q\}
 \quad\text{and}\quad 1+\mathcal S_0 ,
$$
where all four single exponents are included. The ten sums multiplied by $128$ are $68,69,70,72,73,76,78,79,82,88$, all distinct. At $\alpha_p+\alpha_q$ the coefficient is exactly
$$
 (2-\mathbf1_{p=q})\epsilon^2 c_p c_q\,
 \Im\big(\zeta_p\zeta_q (V T V^t)_{i(p)i(q)}\big).
 \tag{R8}
$$
Both quadratures are seen for every entry, also for equal indices by using the pair of copies of that row. Thus stationarity for $T=\mathrm{Id}$ gives $V^2=0$ and $\mathrm{tr}\,V=0$, hence $\Phi=0$. More quantitatively
$$
 \|V^2\|_2\ge\rho(V)^2\ge|\mathrm{tr}\,V|^2/4\ge\Phi^2/4,
$$
where $\rho$ is spectral radius. No conclusion about general symmetric nilpotents is needed. Even for any nonzero real positive semidefinite $T$, $f_T\equiv0$ implies $\mathrm{tr}(TK)=0$ by squaring $T^{1/2}VT^{1/2}$. In particular there exists a single velocity strictly decreasing the compression of $K$ to its positive spectral space when that space is nonempty. Otherwise the linear image of the velocities in the symmetric matrices of that space would miss the negative definite cone, so a nonzero positive semidefinite functional supported on the space would annihilate the image by finite-dimensional separation, a contradiction. This also strictly lowers the largest eigenvalue to first order when positive, by the variational characterization. Only the interpretation, the provenance of $G$ and the far-field equivalence use the incident plane. The local stationary test works for real loads satisfying the same expansion and regularity.

For uniform estimates consider any compact smooth family of the indicated geometries with the same $O,\Sigma$ and a fixed collar convention, with no limiting loss of the hypotheses. A single geometry is allowed. The estimates through (R7) are uniform, by finite charts, continuity of the mixed inverse under pullback, and the estimates just proved. The same bounds hold on families where the finitely many norms, inverse bounds and chart margins used at a given order are uniform.

For a fixed $m\ge0$, write $\mathfrak s_m$ for the supremum of $-D\Phi[h]$ over the indicated compactly supported speeds of $C^m$ norm at most one. For a selected exponent $e$ choose $\psi_e\in C_c^\infty(1,2)$ with moments $\int\psi_e(t)t^d\,dt=\mathbf1_{e=d}$ for the full finite list. Indeed the Gram matrix with a nonnegative bump weight positive on an interval is positive definite by independence of distinct exponentials after $t=\exp x$. Take a smooth real angular test $l$ from a finite list. Use velocities
$$
 h=\pm c_m r^m\psi_e(y/r)l(\theta)/J_I(y,\theta),
 \qquad dS_I=J_I\,dy\,d\theta ,
$$
where $c_m>0$ is uniformly small for the norm. The resulting maximum over signs is bounded below by
$$
 c_m r^{m+1+e}\left(\left|\int l(\theta)[y^e] f_{\mathrm{Id}}\,d\theta\right|-C r^{2-\delta-e}\right).
 \tag{R9}
$$
The Jacobian division is exact and the tests are supported a positive distance from the seam. Using (R8), $l$ of integral one, $E_0=88/128$ and $D_0=2-\delta$, one obtains for $0<\Phi\le1$
$$
 \mathfrak s_m\ge c'_m\Phi^2 r^{m+1+E_0},
 \qquad r=c'\Phi^{2/(D_0-E_0)}
 \tag{R10}
$$
with the constants chosen small. Indeed some entry has absolute value at least half the matrix operator norm, and some real or imaginary part at least $1/\sqrt2$ times its modulus. For $\Phi>1$ one can freeze the radius at $c'$ and use the same signal estimate. All constants may depend on the fixed impedance, including $\epsilon$.

If $G$ spans $\mathbb R^2$, take two real bump averages $l_1,l_2$ of unit integral on sufficiently small arcs around two independent values. The matrix with rows $\int l_a G^t$ has least singular value $\sigma>0$. For example it is enough to keep the norm of its difference from the two point matrix below half that matrix's least singular value. By (R6), $B$ tends to zero in $L^2(d\theta)$ as $\Phi$ tends to zero. Indeed on $s\in[r,2r]$, (R1) and (R6) give
$$
 \|B\|_{L^2}\le C\left(r^{-3/2}\sqrt\Phi+
                   \sqrt\Phi r^{\alpha_1}+r^{1-\delta}\right).
$$
Take $r=\Phi^{1/(5-2\delta)}$ for small $\Phi$. At order $1+\alpha_p$ the coefficient in $f_{\mathrm{Id}}$ is
$$
 2\Im\left(W_p^t(c_p b_1+d_p b_0)\right).
 \tag{R11}
$$
In either average this differs from $2c_p\Im(W_p^t G)$ averaged there by at most $C\epsilon\|V\|_2(\|B\|_{L^2}+\sqrt\Phi)$. Thus for small $\Phi$ one of these eight tests has signal at least $c\epsilon\sigma\|V\|_2$, by the two phases and the two independent rows. With $E_1=1+44/128$, (R9) now gives
$$
 \mathfrak s_m\ge c''_m\|V\|_2 r^{m+1+E_1},
 \qquad r=c''\|V\|_2^{1/(D_0-E_1)} .
 \tag{R12}
$$
One always has $\|V\|_2\ge\Phi/2$. This need not furnish a signal of order $\sqrt\Phi$.

There is a useful arbitrary-order form of these bounds. For every fixed $\eta>0$ on compact smooth families and $0<\Phi$ small,
$$
 \mathfrak s_m\ge c_{m,\eta}\Phi^{2+\eta},
 \qquad
 \mathfrak s_m\ge c^*_{m,\eta}\|V\|_2^{1+\eta}
 \quad\text{in the spanning case}.
 \tag{R13}
$$
Here are details ensuring that high orders in this assertion require no absence of logarithms. Iterate (R3) for $Z$ first. At a cutoff $N-\delta$ keep the sum of terms of degrees below it and the remainder $O_*(r^{N-\delta})$. Taylor expansion of smooth coefficients in the moved-to-right terms gives finite sums of powers times polynomials in $\log r$ through the next cutoff $N+1-\delta$ (subtract two in the equation and one at a Neumann boundary). The old remainder has precisely the required bounds at the new cutoff in these right sides, since the operators there lose at most one and zero degrees respectively. Degrees for $Z$ are integers, those for $g$ are reduced by one. For the chamber the same induction starts at (R6), with the additional degree classes $\alpha_p+\mathbb Z$, since (R5) exactly has the local trace term, fixed powers, and constant linear combinations of $g$ with its full expansion. The scalar multipliers are uniformly bounded. No products of unknown powers enter the linear equation.

To solve for a source $r^{d-2}P(\log r,\varphi)$ with corresponding conormal polynomial times $r^{d-1}$ if present, lift the latter as in (R3) and use the angular basis there. On the orthogonal complement of the possible degree $d$ eigenfunction solve downwards in polynomial order by inverting $\partial_\varphi^2+d^2$ and compensating $2d\partial_{\log r}+\partial_{\log r}^2$ at lower orders. This is the ordinary smooth two-point ODE on that complement. On the exceptional line solve the polynomial equation with operator $2d\partial_{\log r}+\partial_{\log r}^2$ by one extra degree, fixing its free constant at zero ($d>0$). Subtraction and (R3) recover the homogeneous terms and the new error. Coefficients at previous levels agree by uniqueness of finite power-log asymptotics. The same procedure gives uniform bounds at each fixed order. Thus the product has a finite power-log list below any sufficiently large integer minus $\delta$ with an $O_*$ error at that cutoff. Here the fractional parts of all exponents used are $0$, single $\alpha_p$ or their sums, so the cutoff avoids them. Use the entire list for the moments, including $t^d(\log t)^j$ down to $j=0$ for each degree. These functions are independent by the exponential polynomial identity (or successive constant-coefficient differentiation), and $\log(rt)=\log r+\log t$ kills every unwanted polynomial. The selected old coefficients carry no logarithms. Replace $D_0$ by the new cutoff in the corresponding proof of (R10) or (R12), choosing it large enough that the extra exponent is at most $\eta$. No assertion of uniformity as $\eta\downarrow0$ is made.

### Paying for actual motions

Start on a smooth wall with $\Phi_0>0$. Use a fixed tubular coordinate $X=P+n\nu(P)$ of the complete starting wall, with $P\in\bar I$ on its buried side. Fix a smooth positive $\ell(P)$ on $I$ equal to $y$ near the seam and comparable to the distance to the edge elsewhere. For some $a>0$ the normal interval $|n|<2a\ell(P)$ stays in $B\cap\{x<0\}$ and the tubular chart. Indeed at the seam the tangent into $I$ points strictly into $B$ and has strictly negative $x$ component by orthogonality and the two reflected faces (its $x$ component is $-1/\sqrt2$). Compactness suffices off the seam. Take $2a$ strictly below the infimum of the ratio of the smaller of tubular radius and distance to the complement of this open region, to $\ell$.

For $w$ smooth compactly supported in $I$ extend $w\nu$ by $Y_w=w(P)\nu(P)\beta(n/(a\ell(P)))$ with $\beta$ smooth supported in $(-1,1)$ and one at zero, and by zero beyond this tube. The maps use one reference graph, with norms on the original wall. There is a fixed $L\ge1$ with $\|Y_w\|_{W^{1,\infty}}\le L\|w\|_{C^1}$ by $|w|\le C\ell\|w\|_{C^1}$. For $L\|w\|_{C^1}<1/4$ the resulting identity plus extension is a global diffeomorphism by contraction of the inverse equation, and all the geometric checks in the setup of (R2) hold. In particular the image chamber has volume at least $(3/4)^3|Q|$. For fixed $m$ the graph-to-wall conversion of a reference increment to normal speed at $w$ is composition with the base projection times the dot product of the two normals, uniformly positive after shrinking the ball if necessary. On any smooth compact family this conversion and its inverse have bounded $C^m$ norms. Supports remain compact off the seam.

For an explicit operator budget let $N=\|a(0)^{-1}\|$ on the fixed space ($a(w)$ denotes the pulled-back operator). Choose $D_1,D_2\ge1$ bounding the first two derivatives of $a(w)$ with respect to the reference $C^1$ norm for $L\|w\|_{C^1}\le1/4$. One can take $1+L^j$ times the sum of supremum norms of the $j$-th derivatives of $\det D$ and $(\det D)D^{-1}D^{-t}$ on $\|D-\mathrm{Id}\|\le1/4$, enlarged by one. The form includes no moving face terms. Choose an open radius $R_*>0$ below $\min\{1/(4L),1/(2ND_1)\}$ and within the above chart margins. Then $\|a(w)^{-1}\|\le2N$. Twice differentiating the inverse gives a second derivative bound for $\Phi$ by
$$
 L_2=1+\sum_j\|\ell_j\|_{X^*}^2
 (2(2N)^3D_1^2+(2N)^2D_2).
$$
Let $L_1=1+\sum_j\|\ell_j\|_{X^*}^2(2N)^2D_1$. In a reference direction $h$ normalized to $\|h\|_{C^1}\le1$ with $u=-D\Phi(w)[h]>0$, the exact new value for
$$
 t=\tfrac12\min\{R_*-\|w\|_{C^1},u/L_2,\Phi(w)/(2L_1)\}
$$
lies between $\Phi(w)-L_1t>0$ and $\Phi(w)-ut+L_2t^2/2\le\Phi(w)-3ut/4$. The derivative stays negative along the segment. One may use the tests constructed above on the current chamber, transferring the speed and normalizing in the reference norm. In particular, starting at $w=0$, the updated smooth body is strictly inside the chart and still has positive error. Recompute $v,b,V$ there with precisely the same $C,g$ and use (R9) and this formula again. This proves two genuine successive descents, and by finite induction any prescribed finite number, with gain governed by the current signal and chart margin. Alternatively keep the first direction for two sufficiently short consecutive substeps inside the same derivative bound.

On a path inside a family giving uniform estimates, a bound by a slope $c\Phi^p$ would give a length allowance $\int_{\Phi/2}^\Phi x^{-p}\,dx/c$ for that level if one maintains that slope. With only $\|V\|_2\ge\Phi/2$, neither exponent in (R13) gives a summable sequence of such allowances. This says nothing about a lower bound on the necessary cost. In particular these step rules alone do not prove passage to every level, retention of a uniform chart or convergence to an admissible zero.


## G2. Boundary estimates used in the proof

Here are details of the analytic inputs, including the edge. All volume estimates in an unbounded domain are local up to its boundary on a prescribed large ball. One can use a larger concentric truncation enclosing all forcing and all cutoffs.

**Exterior solution operators.** The homogeneous Dirichlet outgoing problem on \(E\) or \(G_A\) has a bounded \(H^1\) solution operator for compactly supported \(L^2\) forcing and prescribed \(H^{1/2}\) boundary trace. To see this, truncate on a sphere of radius \(D\) strictly outside these sets of data. The outgoing Dirichlet to Neumann map on the sphere has multipliers \(h_\ell^{(1)\prime}(D)/h_\ell^{(1)}(D)\) in spherical harmonics. Their imaginary parts are strictly positive by the Bessel Wronskian, their real parts are nonpositive, and their moduli are bounded by \(1+(\ell+1)/D\). Indeed
\[
 |h_\ell^{(1)}(r)|^2=r^{-2}\sum_{j=0}^\ell
 \frac{(\ell+j)!(2j)!}{(\ell-j)!(j!)^2(2r)^{2j}} .
\]
For instance insert the finite radial polynomial expression for \(r h_\ell^{(1)}\) into \(u''+(1-\ell(\ell+1)/r^2)u=0\). Its squared modulus is a polynomial in \(1/r\) with constant term 1 and zero odd powers, since up to a constant phase and \(e^{ir}\) the polynomial is in \(i/r\) with real coefficients. It satisfies \(m'''+4(1-\ell(\ell+1)/r^2)m'+4\ell(\ell+1)m/r^3=0\), giving the displayed coefficients by recursion. Differentiate the log modulus and use the Wronskian to obtain the bounds.

Thus the truncated form with the sphere map subtracted is bounded on \(H^1\) and coercive after adding \(2\|u\|_2^2\). Lift boundary data, use compactness into \(L^2\), and use the imaginary part in the homogeneous problem to kill every sphere coefficient. The outgoing spherical continuation then vanishes and interior uniqueness gives zero. This proves invertibility and the stated estimate. The continuation used here is the standard outgoing expansion with radial factors \(h_\ell^{(1)}(r)/h_\ell^{(1)}(D)\). Convergence in \(H^1\) on bounded exterior annuli follows for \(H^{1/2}\) data by the integrated energy identity mode by mode, using the sign of the outer radial real part, the above derivative bound at \(D\) and the modulus bound \(D/r\). The outgoing condition and far field follow by Green representation on the sphere, first for finite sums and then by continuity of the layer integrals against the two sphere traces. In particular the kernel remains trivial when only the far field vanishes for an outgoing homogeneous solution outside a ball, by testing each outgoing mode at infinity. The incoming problem is obtained by conjugation. Total fields with the specified plane wave are obtained by solving for the scattered part. All uses of uniqueness from an open set below are for the constant coefficient Helmholtz equation on a connected open set, by analyticity in its interior.

**Right dihedron regularity.** On \(Q\) and \(E\), an \(H^1\) weak solution with \(L^2\) right side and zero Dirichlet trace is \(H^2\) locally up to the boundary, with norm bounded by a constant times the \(L^2\) right side plus the \(H^1\) norm on a larger neighborhood. Near the edge take normal distance coordinates to a smooth extension of the first face. The principal matrix in divergence form is block diagonal between normal and tangential variables, with a smooth positive density. The other face is a graph in one tangential variable over the normal distance and edge parameter. Its derivative in the normal distance vanishes at zero by orthogonality. Reflect evenly the two matrix blocks and density and oddly the solution and forcing through the Dirichlet face. The reflected graph is \(C^{1,1}\), and the coefficients become Lipschitz and uniformly elliptic. The equation holds weakly by testing the original equation against the reflected difference. A homogeneous Neumann condition on the second face would also reflect into a homogeneous Neumann condition by this same weak argument.

For clarity, the resulting local estimate on a flattened half patch follows by testing against \(-D_{-h}(\eta^2 D_h u)\) in either tangential direction, with \(D_h\) the difference quotient and \(\eta\) an interior patch cutoff allowed to reach the flat face. This test preserves zero Dirichlet trace and is admissible also for the homogeneous natural condition. The principal term bounds \(\|\eta\nabla D_h u\|_2^2\) from below up to an ellipticity factor. Terms from differentiating coefficients and the cutoff are bounded by \(K\|u\|_{H^1}(\|\eta\nabla D_hu\|_2+\|u\|_{H^1})\) by the Lipschitz bounds. The forcing term is bounded by the same expression with the first factor \(\|u\|_{H^1}\) replaced by its \(L^2\) forcing norm, since the difference quotient of the product is controlled by its first derivative. Absorb and pass to weak limits. Uniform ellipticity then recovers the second normal derivative in \(L^2\) from the equation. This works after \(C^{1,1}\) flattening, since that leaves coefficients Lipschitz. Smooth faces away from the edge require no reflection. In particular \(Z\) is \(H^2\) up to these faces on bounded sets, and \(q\in L^2(\Sigma)\).



## J1. The spectral chart

Work in finite collections of smooth normal speeds of compact support in the open buried face, with support allowed to vary between constructions. They are implemented by ambient diffeomorphisms supported at positive distance from the exposed face, with the reflected changes on the other body. In the symmetric case require invariant speeds and use equivariant extensions by averaging. All deformations used below are sufficiently small in such charts.

On a small circle in the complex spectral parameter isolating the eigenspace at one, the initial Dirichlet resolvent is bounded from the dual of $H^1_0$ to $H^1_0$ by the spectral theorem and the gap, since $|\lambda-z|/(1+\lambda)$ is bounded away from zero. On pullback to the initial room the mass and energy forms depend smoothly in operator norm on the parameters by change of variables. Thus the inverse remains bounded and smooth by Neumann series. Contour integration after composition with the mass form gives a smooth family of projections. Project the initial basis and mass-orthonormalize by inverse square root of its Gram matrix. In the parity case all these operations preserve the blocks. Subtract the identity from the restricted energy matrix. Its vanishing is the exact condition for preservation of the complete cluster at one in this chart.

At zero the frame derivatives in the energy-minus-mass matrix pair with a solution of the eigenvalue equation, so contribute zero. For a speed extended by $X$, and basis elements $u,v$, the differentiated integrand is the divergence of
$$
 X(\nabla u\cdot\nabla v-uv)-(X\cdot\nabla u)\nabla v-(X\cdot\nabla v)\nabla u
$$
by direct differentiation and $\Delta u=-u,\ \Delta v=-v$. Thus the differential is the negative of (J1). For $m=1,2$ without parity, no nontrivial quadratic form in the $p_i$ can vanish on an open subset of $I$. In the doublet case on a connected subpatch with $p_1\ne0$ a quadratic relation forces the ratio $p_2/p_1$ into a finite set, hence constant, contradicting boundary Cauchy uniqueness. The simple case follows directly from that uniqueness. This proves automatic surjectivity as stated.

Choose finitely many restoring speeds giving a basis for the range required in (J1). The implicit function theorem now realizes every finite family of speeds in its kernel as tangent coordinates, with exact nonlinear restoration by the fixed speeds, whose first-order coefficients vanish on these kernel directions. The gap and full rank persist by openness. The chamber modes in such a chart are smooth in energy and have normal traces smooth in parameters as $L^2(\Sigma)$ functions. Indeed near $\bar\Sigma$ the chart is fixed and the equation is homogeneous at the same frequency, so parameter differences and derivatives have the local $H^2$ estimate of G2. The ordinary smooth-patch estimates apply on each fixed compact subset of $I$ after pullback. The same norm-continuity arguments apply on approaching a base geometry in a compact smooth family in fixed common charts. In that case near the edge the equations on pullback can have varying coefficients. They converge smoothly and the zero boundary condition is fixed. The local $H^2$ estimates are uniform by G2 or by absorption of a small perturbation of the principal part on smaller boxes. More explicitly one may subtract the limiting solution in these estimates, placing coefficient differences times its derivatives through order two in the right side of the equation. This proves continuity in local $H^2$ including for derivatives in finitely many new compact speed parameters. Cutoffs require only the preceding $H^1$ convergence. The Robin solutions and shape derivatives are continuous by the pulled-back form argument in the first part.

The trace space $N$ has dimension $m$ by boundary Cauchy uniqueness. For any positive uniformly bounded and boundedly invertible $D$ as in the assertion, the minimizer in (J2) exists uniquely and varies smoothly in each spectral chart by the finite Gram equations. In the parity case we take $D$ commuting with $J$, so the minimizer is invariant by uniqueness, since $g$ is invariant by exterior uniqueness. Write $F_1,F_2$ for the real modes with normal traces $f_1,f_2$, and put
$$
                 r=g-f,\qquad b=D r.
$$
Each $b_j$ is orthogonal to all of $N$. By the physical gluing proof, $\Psi=0$ is equivalent to equality of the full complex far fields: restriction gives the modes, and conversely the two modes glue to the true exterior solution with the same value and normal derivative on $\Sigma$. This is the same equivalence as for $\Phi$.

## J2. Integer expansions and finite leading order in the chamber

Here and below $b$ is the prescribed pair of test traces in this part, unrelated to the Robin solution's buried conormal. Use the coordinates and $O_*$ convention of (R3), writing $\rho$ for transverse distance in those coordinates. Every Dirichlet mode $U$ in the cluster has a full expansion with smooth coefficients in $\theta,\varphi$, with terms of integer field degrees at least two times polynomials in $\log\rho$. Both face derivatives have the corresponding integer expansions starting at power one. The same holds for the actual exterior field $Z$ and its pressure since the calculation is local with homogeneous Dirichlet conditions on both faces.

By (R3)–(R4) applied on the room side the first term is $c(\theta)\rho^2\sin 2\varphi$. In the step with remainder $O_*(\rho^{j-\delta})$, $j\ge3$ and $\delta=1/16$, expand $\mathcal D$ acting on the known terms in transverse powers. The source of transverse Laplacian degree $j-2$ is polynomial in $\log\rho$, with error $O_*(\rho^{j-1-\delta})$. The lower terms have already been matched. To subtract a particular field term of degree $j$ solve
$$
 [\partial_\varphi^2+(j+\partial_\ell)^2]P(\ell,\varphi,\theta)
          =S(\ell,\varphi,\theta),\quad
          \ell=\log\rho,\quad P|_{\varphi=0,\pi/2}=0 .
$$
On the complement of the angular kernel solve downward in polynomial degree by the Dirichlet inverse of $\partial_\varphi^2+j^2$. In the kernel solve $2jP'+P''=S$ as polynomials. Now (R3) with exponent $j+1-\delta$ leaves only a possible homogeneous term of degree $j$ and the improved remainder, since lower degrees are excluded by the starting bound. This yields all finite expansions. Before the first nonzero degree there is no source, so such a degree is even and its term is precisely $c(\theta)\rho^j\sin(j\varphi)$.

A nonzero mode must have a first such degree somewhere on the seam. We spell out the boundary order argument, adapting the weighted frequency calculation of R1743 to **two** faces. If every coefficient vanishes identically, all ordinary derivatives decay to every order toward the edge by the above conormal bounds. Lift a real mode to a harmonic function $v(X,t)=e^t U(X)$ in the four-dimensional product with an interval. Center coordinates at a point of the lifted edge. For every small $r$ take an interior center $z$ displaced by $a_0=A r^2$ along the internal angle bisector. On **both** faces within distance $r$ of zero one has $(x-z)\cdot\nu\ge0$ if $A$ is fixed sufficiently large. Indeed $x\cdot\nu=O(r^2)$ by smoothness and the displacement has strictly negative dot product, bounded above by a negative constant times its length, with both outward normals.

Put $X=x-z$, $w=(s^2-|X|^2)_+$,
$$
 H_z=\int v^2w,\quad I_z=\int|\nabla v|^2 w^2,\quad
 K_z=\int (X\cdot\nabla v)^2w
$$
over the local domain for $0<s\le r-a_0$. Integration of the divergences of $v\nabla v\, w^2$, $Xv^2 w$ and $(|\nabla v|^2 X-2(X\cdot\nabla v)\nabla v)w^2$ gives in dimension $d_*=4$
$$
 I_z=4\int v(X\cdot\nabla v)w,\quad
 sH_z'=(d_*+2)H_z+I_z/2,\quad
 sI_z'=(d_*+2)I_z+8K_z+
                 \int_{\partial}(X\cdot\nu)|\nabla v|^2 w^2 .
$$
The sphere weights vanish and both faces contribute with the indicated sign by the Dirichlet condition. One can cut out the edge and pass to the limit using the assumed flatness. Thus $I_z/H_z$ is nondecreasing by Cauchy–Schwarz, and $\log H_z$ is convex in $\log s$. Positivity follows by interior continuation.

Use $s_1=r/4-a_0$, $s_2=r/2+a_0$, $s_3=r-a_0$. For $H_0$ centered at zero the triangle inequality compares these three weighted integrals from above, below, above by $H_0(r/4),H_0(r/2),H_0(r)$ respectively. For example $(s^2-|x-z|^2)_+\le ((s+a_0)^2-|x|^2)_+$ by expansion on the support, and conversely upon exchanging centers. Hence
$$
 \log\frac{H_0(r/2)}{H_0(r/4)}
 \le (1+C r)\log\frac{H_0(r)}{H_0(r/2)}
$$
since $\log(s_2/s_1)/\log(s_3/s_2)=1+O(r)$. Iteration on dyadic radii bounds the logarithmic decrements by a finite constant, contrary to infinite-order decay. This proves the assertion. In particular the first normal trace on the buried face is nonzero as a function of angle at the corresponding degree minus one, since the angular sine has a simple zero at $\pi/2$.

## J3. A fixed norm on the pressure residual

Work first in the real pair space on $\Sigma$, restricting to invariant functions in the parity case. Let $(\phi_l)$ be smooth real pair tests compactly supported inside the open face, chosen from a countable dense set with each test used twice, once with output coordinate $i(l)=1$ and once with output coordinate $i(l)=2$. Use consecutive positive integers $l$ to number the list. In the parity case take invariant tests by symmetrization, dense in the invariant space. With $\xi_i$ the two coordinate vectors put
$$
 \begin{split}
 \alpha&=3/4,\qquad z_l=\alpha+i l,\\
 A_l&=\xi_{i(l)}\,\chi(s)\Re(s^{z_l}),\\
 D&=\mathrm{Id}+\sum_{l\ge1}\delta_l
              (A_l\otimes\phi_l+\phi_l\otimes A_l).
 \end{split}                                                       \tag{J3}
$$
The cutoff is real and radial as before. Here tensor products use the real $L^2$ pairing. In the parity case the formula on the full space is identity on the anti-invariant subspace.

Take $0<\delta_l\le e^{-l^2}/(1+\|\phi_l\|_{C^l})$ with a common reduction so that $2\sum_l\delta_l\|\phi_l\|_2\|A_l\|_2\le\varepsilon$. The series converges in operator norm and is self-adjoint. Terms with $\phi_l$ as output sum in every smooth norm with all jets zero on the edge. Terms with $A_l$ as output converge in $H^1$ and satisfy bounds after any finite number of $s\partial_s,\partial_\theta$ derivatives by a constant times $s^\alpha$. This uses $\alpha>1/2$ and only polynomial losses in $l$ in differentiated powers. All these conclusions hold for an arbitrary fixed $L^2$ input.

For the actual residual the zeroth term $r$ is smooth on the open face and $O_*(s)$ at the edge by J2. Thus $b=D r$ has an $H^1$ trace lift into the room with zero data on $I$. In the edge collar one may multiply the boundary function of $(\rho,\theta)$ by a smooth angular cutoff equal to one at $\varphi=0$ and zero near $\pi/2$, and piece together with ordinary lifts elsewhere. Solve for a pair of real interior Helmholtz fields $Y$ with these traces. Subtracting a lift leaves the Dirichlet problem at one, with Fredholm solvability exactly by $b_j\perp N$ by Green's formula with all the modes. Fix the ambiguity by mass orthogonality to the full eigenspace. These solutions are invariant when that is required.

Their outward normal derivatives on $I$ satisfy
$$
 \partial_{\nu_Q}Y
   =\sum_l \delta_l\langle\phi_l,r\rangle\,\xi_{i(l)}
          \Re\!\left(-\frac{z_l}{\sin(z_l\pi/2)}y^{z_l-1}\right)
                            +O_*(y^{-\delta}),\qquad\delta=1/16 .
                                                                    \tag{J4}
$$
Indeed the transverse harmonic lifts of the nonintegral terms are the corresponding real parts of
$$
    \rho^{z_l}\sin(z_l(\pi/2-\varphi))/\sin(z_l\pi/2).
$$

All their conormal derivatives cost at most polynomial factors in $l$ after extracting $\rho^\alpha$, and they converge with the indicated weights. To see the error, first obtain $Y=O_*(1)$ by the difference and scaled estimates preceding (R3). For nonzero Dirichlet data subtract the above angular-cutoff lift in the weak tangential estimates. Its angular derivatives in $\theta$ are in $H^1$, and scaled open-face Dirichlet data and all scaled derivatives are bounded on the annuli. Now subtract the harmonic powers and a lift of the remaining $O_*(s)$ trace by an angular cutoff. The result has homogeneous DD traces, is $O_*(1)$ and has transverse Laplacian $O_*(\rho^{-1})$ by the coefficient error estimate preceding (R3). Apply (R3) at $1-\delta$. No homogeneous term occurs. The upper derivative there is $\rho^{-1}\partial_\varphi$ up to first derivatives times $O(\rho)$, giving (J4) with its sign. For the ordinary norm $D=\mathrm{Id}$ this proof gives just the error bound. All these normal derivatives are in $L^2$ on the two faces and agree with the weak conormals, by cutting away the edge with a radial cutoff and using the positive degrees just proved.

## J4. Differentiation on the exact cluster

Differentiate along an exact spectral chart with tangent $h\in\ker(\mathrm{J1})$. Each Eulerian derivative $F_j'$ is Helmholtz, has value zero on $\Sigma$ and $-h\partial_{\nu_Q}F_j$ on the buried face. This follows by differentiating in the interior and differentiating the pulled-back zero values on the moving wall. Near $\Sigma$ the pullback is fixed, so differentiation commutes with the conormal there. Contributions from derivatives of the coefficients of the fitted modes are allowed in this calculation. Bilinear Green's identity for $F_j'$ and $Y_j$ gives
$$
    D_h\Psi=-2\sum_j\int_\Sigma b_j\partial_{\nu_Q} F_j'
      =2\int_I h\sum_j\partial_{\nu_Q}F_j\partial_{\nu_Q}Y_j .       \tag{J5}
$$

There is a related formula at $f=0$. Now $b=Dg$. Let $L=(L_1,L_2)$ be any fixed nonzero pair of modes in the permitted subspace, varied in a smooth frame, and write $P_L=\sum_j\int_\Sigma b_j\partial_\nu L_j$ with $b$ held fixed. Then $P_L(0)=0$ and
$$
     D_h P_L=-\int_I h\sum_j \partial_{\nu_Q}L_j\partial_{\nu_Q}Y_j .
                                                                    \tag{J6}
$$
All formulas hold with full control of the spectral corrections because the matrix differential vanishes on $h$ and the correcting coordinates have zero first derivative.

We claim that for $r\ne0$ and any nonzero permitted pair $L$ the functional with density
$$
                   K_L=\sum_j \partial_{\nu_Q}L_j\partial_{\nu_Q}Y_j
$$
cannot vanish on $\ker(\mathrm{J1})$. Otherwise by finite dimensional linear algebra $K_L$ would be a linear combination of the products $p_i p_l$ on $I$. This is a pointwise assertion by using all compactly supported tests and smoothness on the open face. In the parity case both sides are invariant so averaging each test proves the same assertion with only within-block products.

Let $m_0\ge2$ be the smallest nonzero field degree of the two components of $L$, as established in J2, taking the smallest over the entire seam. Write
$$
 \partial_{\nu_Q}L=y^{m_0-1}a(\theta)+O_*(y^{m_0-\delta})
$$
where $a$ is not identically zero. By (J4)
$$
 K_L=y^{m_0+\alpha-2}
       \left[\sum_{l\ge1}\delta_l\langle\phi_l,r\rangle\,a_{i(l)}(\theta)
             \Re\!\left(-\frac{z_l}{\sin(z_l\pi/2)}e^{i l\log y}\right)
           +o(1)\right].                                           \tag{J7}
$$
The bracket apart from $o(1)$ is a continuous periodic function of $\log y$.

All constraint products have expansions with only integer powers times log polynomials. Equality would require all their combined terms below $m_0+\alpha-2$ to vanish, since a first nonzero such polynomial could not give a bounded quotient by this power. No integer equals that exponent. Thus the periodic function in (J7) must vanish identically at every angle by taking sequences with fixed log phase. Each positive Fourier coefficient is a nonzero constant times $\langle\phi_l,r\rangle a_{i(l)}(\theta)$. Choose a coordinate nonzero at one angle. Since every test occurs in that coordinate, density would give $r=0$, a contradiction. This proves the claim for the fixed metric (J3).

Moreover this functional and the Robin differential are linearly independent on that kernel. Indeed $K_L=O(y^{3/4})$ and every constraint product is $O(y^2)$. A dependence with nonzero Robin coefficient would make its density $O(y^{3/4})$. But all ten pair powers of the four-power operator lie below $3/4$, with largest $88/128$. The expansion and coefficient separation of the first part then give $VV^t=0$ and hence $\Phi=0$, contrary to mismatch. This proves independence. For $D=\mathrm{Id}$ the same comparison applies whenever the corresponding differential is nonzero on the kernel, because its density is $O(y^{1-\delta})$.

## J5. True joint moves

At a positive mismatch $r\ne0$. If $f\ne0$ take $L=F$. Two compactly supported kernel directions give full rank onto the pair of differentials by J4. On their two-coordinate chart with exact matrix restoration, use the inverse function theorem to prescribe both stated linear functions of time on a small interval. Both losses stay positive there, and the construction at the updated point uses the same data and metric. The small interval can be made uniform on the specified compact families by a finite cover. Indeed the finite directions and restoring controls in any one chart transport continuously to all nearby geometries. The Jacobians of the joint finite maps (matrix and two scalar rows) are invertible at the chart center and continuous together with the first derivatives in the speed parameters by J1. The local inversion radii are bounded below on a smaller neighborhood by the contraction proof with the center inverse. Use finitely many such neighborhoods, and boundedness of both losses on the family.

If $f=0$ use any nonzero permitted pair $L$, available by hypothesis, in (J6). Prescribe a negative Robin derivative and a nonzero $P_L$ derivative on the kernel by independence. In the restored chart the true pressure improvement is the squared $D$-norm of the projection of $g$ onto the new trace space (at zero parameter this projection vanishes). This is bounded below by
$$
 \frac{|P_L(t)|^2}{\langle n_{L(t)},D n_{L(t)}\rangle}
$$
by Cauchy–Schwarz, writing $n_{L(t)}$ for the varying pair of normal traces. The denominator is positive and bounded. The projection varies smoothly from zero, so the improvement is of exact quadratic order, with positive leading coefficient. The Robin decrease is linear to leading order. Thus after one sufficiently small actual step the nonzero-fit case applies. All assertions follow. There is no quantitative persistence claim when the residual tends to zero, the matrix map loses rank or the geometry leaves a compact smooth set.


Use AGENTS.md to verify the above proof for the statement.