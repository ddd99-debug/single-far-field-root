Run_id: 20261221T103701Z_992f1185e17e. Statement: Use the single three-dimensional plane, mirror materials, single right-angle chamber, fixed exterior pressure, trace notation and Robin objectives of the physical descent result below. Prove the following stronger theorem in addition to that result.

Suppose the real vectors $G(\theta)=\lim_{s\downarrow0}g(s,\theta)/s$ span $\mathbb R^2$. There is **one fixed bounded symmetric** (transpose symmetry) impedance $C_*$ with $\Im C_*\ge\mathrm{Id}/2$, given by adjoining two powers and countably many fixed interior moment tests to a sufficiently small four-power perturbation of $i\,\mathrm{Id}$. It depends on the fixed exterior and the collar, not on any moving buried face, unknown solution or error level. The zero equivalence and strict positive-error descent hold for this operator. For every integer $m\ge0$, every $\lambda>0$ and every compact smooth family of admissible buried faces with this same exterior, there is $c_{m,\lambda}>0$ such that at every positive error in the family
$$
 \sup_{h\in C_c^\infty(I;\mathbb R),\ \|h\|_{C^m}\le1}
              -D\Phi_*[h]\ \ge\ c_{m,\lambda}\,\Phi_*^{1/2+\lambda}.
 \tag{C1}
$$
Here $\Phi_*$ always uses $C_*$. The velocities attaining the estimate up to fixed constants can be chosen simultaneously for all fixed $m$ in the sense detailed in the proof. Give the nonlinear step and cumulative cost implications, including the dependence on smooth priors. The bound does not assume lower control of the trace by the two pressure projections. It makes no claim of an invariant compact family, a solution to CB, or a uniform inequality on an unrestricted $C^m$ ball.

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

Additionally prove (P1)–(P5) below. Despite (C1), the particular moment directions (C8) used with the specified small-remainder selection and nonlinear steps cannot repeatedly halve the loss at small levels while retaining the controls that justify them. In particular prove the stated four-halving obstruction. This concerns those steps, not all possible descents.. Proof:
# theorem thm:nonlinear_cost_obstruction

## statement
Use the single three-dimensional plane, mirror materials, single right-angle chamber, fixed exterior pressure, trace notation and Robin objectives of the physical descent result below. Prove the following stronger theorem in addition to that result.

Suppose the real vectors $G(\theta)=\lim_{s\downarrow0}g(s,\theta)/s$ span $\mathbb R^2$. There is **one fixed bounded symmetric** (transpose symmetry) impedance $C_*$ with $\Im C_*\ge\mathrm{Id}/2$, given by adjoining two powers and countably many fixed interior moment tests to a sufficiently small four-power perturbation of $i\,\mathrm{Id}$. It depends on the fixed exterior and the collar, not on any moving buried face, unknown solution or error level. The zero equivalence and strict positive-error descent hold for this operator. For every integer $m\ge0$, every $\lambda>0$ and every compact smooth family of admissible buried faces with this same exterior, there is $c_{m,\lambda}>0$ such that at every positive error in the family
$$
 \sup_{h\in C_c^\infty(I;\mathbb R),\ \|h\|_{C^m}\le1}
              -D\Phi_*[h]\ \ge\ c_{m,\lambda}\,\Phi_*^{1/2+\lambda}.
 \tag{C1}
$$
Here $\Phi_*$ always uses $C_*$. The velocities attaining the estimate up to fixed constants can be chosen simultaneously for all fixed $m$ in the sense detailed in the proof. Give the nonlinear step and cumulative cost implications, including the dependence on smooth priors. The bound does not assume lower control of the trace by the two pressure projections. It makes no claim of an invariant compact family, a solution to CB, or a uniform inequality on an unrestricted $C^m$ ball.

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

Additionally prove (P1)–(P5) below. Despite (C1), the particular moment directions (C8) used with the specified small-remainder selection and nonlinear steps cannot repeatedly halve the loss at small levels while retaining the controls that justify them. In particular prove the stated four-halving obstruction. This concerns those steps, not all possible descents.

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

### Encoding the full traces on a pair of arcs

The rest of the proof concerns a new fixed operator from the start of the experiment. It uses the same $Z,g$ throughout. Denote $t_j=\gamma v_j$, $t=(t_1,t_2)^t$ (column notation), and write $\tau=\sqrt{\Phi_*}$. The construction is independent of $\tau$. Constants in uniform bounds below refer to a fixed compact smooth family in the sense used for (R9).

Here is a convenient countable list of real tests. At each dyadic integer $n\ge n_0$ choose at most $C n^2$ centers in the closed subset of $\Sigma$ at distance at least $4/n$ from $\Gamma$, using a maximal $1/n$-separated set for intrinsic distance. Take nonnegative $\phi_{nl}\in C_c^\infty(\Sigma)$, $l$ indexing the centers at that scale, supported within $1/n$ of the respective center, with $L^2$ norm one, integral at least $c/n$ and $C^j$ norm at most $C_j n^{1+j}$. Fixed smooth radial bumps in small normal coordinate disks suffice. We use $n_0$ large. For a scalar or vector $w\in H^1(\Sigma)$ of zero boundary trace,
$$
 \|w\|_2^2\le C\sum_l \left|\int\phi_{nl}w\right|^2
                        +C n^{-2}\|w\|_{H^1}^2 .
 \tag{C2}
$$
Indeed the collar of width $4/n$ is controlled by the second term by normal integration. The disks cover the remainder and have bounded overlap by disjoint half-radius disks and area comparison. On each disk subtract the average and apply scaled Poincaré. The average times the square root of area is controlled by $C|\int\phi_{nl}w|$ plus a constant times the $L^2$ norm of the deviation, by the integral lower bound. This proves (C2).

Choose two disjoint small arcs such that every matrix whose two rows are separate probability averages of $G^t$, one on each arc, has least singular value at least $\sigma>0$. This choice follows by continuity and the two-point bound above. Inside each arc put mutually disjoint intervals of length $a n^{-3}$, one interval for each $(n,l)$, with $a>0$ fixed small. The dyadic sum of their lengths converges. Use smooth cutoffs $\xi_{nl}$ on the circle, one on the middle half of each of the two corresponding intervals and supported in them, real with $\|\xi_{nl}\|_{C^j}\le C_j n^{3j}$. Fix also two nonnegative smooth probability densities $L_{nl,1},L_{nl,2}$ in the respective middle halves, with $\|L_{nl,i}\|_{C^m}\le C_m n^{3(m+1)}$.

Take $128\alpha_5=52$, $128\alpha_6=57$, $\zeta_5=1,\ \zeta_6=i$, and write
$$
 A_{p,nl}=\chi(s)s^{\alpha_p}\xi_{nl}(\theta),\qquad
 C_*=C_4+\epsilon\sum_{p=5,6}\sum_{n,l}\zeta_p n^{-P}
       (A_{p,nl}\otimes\phi_{nl}+\phi_{nl}\otimes A_{p,nl}).
 \tag{C3}
$$
Here $C_4$ is the four-power operator above using the same $\epsilon$, and $P$ is a sufficiently large fixed integer specified by finite regularity below. The sums converge absolutely in operator norm already for $P>2$. Use
$$
 \epsilon=1/(4(1+\mathcal B)),\quad
 \mathcal B=\sum_{p=1}^4\|a_p\|_2\|g_{i(p)}\|_2+
      \sum_{p=5,6}\sum_{n,l} n^{-P}\|A_{p,nl}\|_2\|\phi_{nl}\|_2.
$$
Then $H_*=\Im C_*\ge\mathrm{Id}/2$. As in (R1) we have $\|t\|_2\asymp\tau$. The inverse, physical equivalence, graph budgets and bilinear derivative remain valid word for word with this one operator.

### Finite regularity for the perturbation, unlimited regularity for a fixed local problem

Write $\mathcal R$ for solution with only $i\,\mathrm{Id}$ in the Robin problem on the same chamber, and $J=C_*-i\,\mathrm{Id}$. The exact splitting on the current geometry is
$$
 v=v^0+v^a,\qquad v^0=\mathcal R g,\qquad v^a=-\mathcal R Jt .
 \tag{C4}
$$
The correction has $H^1$ norm at most $C\tau$. For $p=5,6$ put
$$
 m_{nl}=\int_\Sigma\phi_{nl}t,\qquad
 W_p(\theta)=\epsilon\zeta_p\sum_{n,l} n^{-P}\xi_{nl}(\theta)m_{nl}.
$$
These enter (R5) exactly as the first four powers. Their transpose contributions to the datum are sums of $-\epsilon\zeta_p n^{-P}\phi_{nl}\int A_{p,nl}t$. We explain why no new order at or below $1+\max\alpha_p$ is produced by these contributions.

Only finitely many derivatives are needed from the proof through (R7) to obtain the undifferentiated pointwise remainder there and the trace remainder of (R6) with one scaled spatial and one edge derivative. Indeed a strip improvement for a fixed number of derivatives uses finitely many derivatives on the right by the lift, angular $L^2$ argument and ordinary elliptic estimates in two variables. Producing those right sides uses at most two more differentiations and a Taylor expansion of smooth coefficients. The starting annular estimates at each requested finite order likewise require finitely many differentiated data by the finite induction after (R2). Fix a common sufficiently large integer $k_0$ for these finitely many bounds, including ordinary face estimates off the seam. It is independent of the geometry, of $m$ in (C1), and of any exponent requested there. Choose any integer $P>4k_0+20$. The angular coefficients $W_p$ are bounded by $C\tau$ in $C^{k_0}$. The new transpose sum is bounded by $C\tau$ in $C^{k_0+4}$ and vanishes at the seam with all those derivatives, since the individual $\phi_{nl}$ are compactly supported in the interior and $\sum_n n^{2+1+k_0+4-P}$ converges. Hence it is $O_*(\tau s^3)$ through the required finite orders. This argument needs no infinite smoothness of the summed kernel. The old transpose terms remain exactly as in (R5). The proof through (R7) applies to $v^a$ with all bounds of size $C\tau$ by linearity and the local inverse. In particular its trace has zero boundary value and $H^1(\Sigma)$ norm $O(\tau)$, using (R6) on the collar and local estimates elsewhere. Formula (R7) holds for $v$ with six powers and the same $D$ from (R5) using the first four transpose terms.

The zero-order stationarity test is unaffected. Besides the old ten sums, the new sums in units of $1/128$ are
$$86,87,90,96,91,92,95,101,104,109,114.$$
They have no collisions with each other or with the old list or single degrees. Thus (R8) still works with the original four rows. We also have $1+114/128<2-\delta$. Every radial moment used below can remove the full list in this range.

The local field $v^0$ and its trace have the arbitrary-order expansions used for (R13), here with integral degrees and possible logarithms. The bounds are uniform on compact smooth families. We have
$$
 \|\gamma v^0\|_2\le C\tau,\qquad
 \|\Im v^0\|_{H^1(Q)}\le C\tau .
$$
Indeed the first follows from (C4) and the trace theorem. The imaginary part has $i\,\mathrm{Id}$ Robin datum $-\overline{\gamma v^0}$ by the reality of $g$. The high orders in the next argument are required solely of this smooth-data local problem.

We detail the small-norm interpolation at the edge. Suppose a field $u$ in a collar has $L^2$ norm at most $C\tau$ ($0<\tau<1$), for measure equivalent to $r^{d-1}dr$ times the compact other variables, $d=1$ on a face and $2$ in the volume. Suppose it has uniformly bounded differentiated expansions at every positive integer minus $\delta$, in nonnegative integer powers with finite log polynomials, as for $\gamma v^0$ or $\Im v^0$. Fix a positive nonintegral cutoff $D$ of this type and a finite order of scaled differentiation. For any $\kappa>0$, all coefficients of degrees below $D$, with the fixed number of angular derivatives, and the differentiated remainder divided by $r^D$, are bounded in supremum norm by
$$
 C_\kappa\tau^{1-\kappa}.
 \tag{C5}
$$

To see this take $r_0=\tau^a$ with $a>0$ small and first work on $[r_0,2r_0]$. In the variables $s=r/r_0$ and the other coordinates, any prescribed finite $C^l$ norm is bounded by $C(\tau r_0^{-d/2})^{1-\kappa'}$ for arbitrarily small fixed $\kappa'>0$, by interpolation between $L^2$ and a sufficiently high uniformly bounded Sobolev norm, followed by ordinary Sobolev embedding on the fixed product. Here in both applications degrees start at one, so all scaled norms are bounded, even in the presence of higher logarithms. More generally this argument allows an extra fixed power of $|\log r_0|$ for a degree-zero logarithm. On this annulus expand to a fixed cutoff $N-\delta$ with $a(N-\delta)>2$. Extract the coefficients of $s^j(\log s)^i$ at that scale by finite-dimensional duality in $s$, with the other variables as parameters. The coefficient bounds with the requested angular derivatives are
$$
 C_N\big((\tau r_0^{-d/2})^{1-\kappa'}+r_0^{N-\delta}\big)
$$
up to logarithmic factors. Returning to $r$ for each $j<D$ costs at most $C r_0^{-D}$ and powers of the logarithm. For $0<r<r_0$, the terms with $j>D$ divided by $r^D$ cost at most $C_N r_0^{-D}$ times the same scale-coefficient bounds, since $(r/r_0)^{j-D}$ absorbs every log of this ratio. The final remainder costs $C_N r_0^{N-\delta-D}$. For $r\ge r_0$ use the same interpolation on each dyadic annulus and subtract the already controlled low terms, noting $r^{j-D}\le r_0^{j-D}$ for $j<D$ and using the individual coefficient cost $r_0^{-j}$ before division. The argument is unchanged for a fixed number of scaled derivatives. Choosing $a(D+d/2)<\kappa/4$, $\kappa'<\kappa/4$ and absorbing the fixed log factors proves (C5). Away from the seam ordinary interpolation suffices.

Apply (C5) at $D=2-\delta$ to $\gamma v^0$ and at $D=3-\delta$ to $\Im v^0$. The first has only a linear term below the cutoff, the second has only linear and quadratic terms, with no logarithms there. Thus for every $0<\kappa<1$,
$$
 t\in H^1_0(\Sigma),\quad \|t\|_{H^1}\le C_\kappa\tau^{1-\kappa},
 \qquad
 \Im b\text{ has all bounds of (R7) of size }C_\kappa\tau^{1-\kappa}.
 \tag{C6}
$$
For the latter, differentiate the local volume expansion with the true upper normal (one degree loss) and add the finite-order result for $v^a$. In the trace estimate, division by distance for an ordinary first derivative is harmless for the linear term and the remainder. These estimates do not assert very high smoothness of the full $t$. Since $\Im(b^t b)=2\Re b^t\Im b$, the undifferentiated error in the full product expansion below $D_0=2-\delta$ is bounded by $C_\kappa\tau^{1-\kappa}y^{D_0}$. This improvement is essential for (C1).

### Truncation, direction and gain

For small positive $\tau$ choose the first dyadic $n\ge\tau^{-2\kappa}$. Then (C2), (C6) and $\|t\|_2\asymp\tau$ give an index $l$ with
$$
 |m_{nl}|\ge c\tau/n.
$$
On the supports of both $L_{nl,i}$ the row $W_p$ for $p=5,6$ is exactly $\epsilon\zeta_p n^{-P} m_{nl}$. The only products contributing to $1+\alpha_p$ are the two in (R11). We have $b_0=o(1)$ uniformly, since $B$ is bounded with one angular derivative, and the proof after (R10) applies (or use (C5) for the linear trace coefficient). Thus $b_1=G+o(1)$ uniformly. Taking the two arc averages for each of the two phases, at least one of the four moments of the coefficient at $1+\alpha_p$ has absolute value at least
$$
 c\epsilon\sigma n^{-P}|m_{nl}|\ \ge\ c'\tau n^{-P-1}.
 \tag{C7}
$$
The uniform $o(1)$ errors here multiply the very same $n^{-P}m_{nl}$, since the supports are disjoint. This is why taking both readings for each individual test is useful.

Set $E_*=1+57/128$. For one successful pair $p,i$ form the real velocity on the **current** buried face
$$
 h=\pm\psi_{1+\alpha_p}(y/r)L_{nl,i}(\theta)/J_I(y,\theta),
$$
with the moment conditions for the six-power list below $D_0$ and the favorable sign. Then
$$
 \|h\|_{C^m}\le C_m r^{-m}n^{3(m+1)},\qquad
 -D\Phi_*[h]\ge r^{2+\alpha_p}
 \left(c'\tau n^{-P-1}-C_\kappa\tau^{1-\kappa} r^{D_0-E_*}\right).
 \tag{C8}
$$
There is no loss in the remainder from the angular density, whose $L^1$ norm is one. Take $r=\tau^\beta$ where
$$
 \beta>0,\qquad
 \beta(D_0-E_*)>(2P+3)\kappa>0 .
$$
The second term is then at most half the first for sufficiently small $\tau$. After normalization this gives
$$
 \sup_{\|h\|_{C^m}\le1}-D\Phi_*[h]\ \ge\
 c_m\tau^{1+\beta(m+1+E_*)+2\kappa(P+1+3(m+1))}.
 \tag{C9}
$$
Choose $\beta$ small and then $\kappa$ still smaller to make the extra exponent below $2\lambda$. On any remaining positive-error range bounded away from zero use the old ten moments and the uniform estimate (R9) with the enlarged list. The error is bounded above on the family. This proves (C1).

### A single direction per update and the remaining geometric issue

For any given compact smooth family we can use a common slow sequence of choices. For each positive integer $j$ choose $\beta,\kappa$ in (C8) small enough that before normalization the lower bound is at least $\tau^{1+1/j}$ and the norms for $0\le m\le j$ are at most $\tau^{-1/j}$ for all sufficiently small $\tau$. These statements follow by making each exponent loss strictly less than $1/j$ and then absorbing the finitely many constants. Choose nested thresholds decreasing to zero where these bounds hold, and use choice $j$ between successive thresholds. This gives a single direction at each such state with lower bound $\tau^{1+o(1)}$ and every fixed speed norm at most $\tau^{-o(1)}$ as $\tau\downarrow0$. The choice of operator has not changed. The directions can be transferred to any fixed reference graph chart with the uniform bounds described following (R13), and rescaled by $1/\max(1,\|h\|_{C^1})$ in that chart, retaining these assertions.

Here is a precise cost implication. Suppose current states are in such a family with a positive margin inside a safe chart as above. For a normalized reference increment put $u=-D\Phi_*[h]$. Uniformly $u\le C\tau$, since (R1) expresses $\Phi_*$ as a squared norm and the trace map of the solutions has bounded derivative from the reference $C^1$ norm by differentiation of the pulled-back inverse. Hence for small levels a segment of length parameter $t=c u$ with a fixed sufficiently small $c>0$ stays in the chart and satisfies
$$
 \tfrac12\Phi_*\le\Phi_*^{\rm new}\le\Phi_*-\tfrac12 c u^2 .
$$
Indeed the upper estimate follows from the same $L_2$ remainder, and the maximum loss is at most $(c+L_2c^2/2)C^2\Phi_*$. This is valid for the exact nonlinear solve after the motion.

In a dyadic level $x/2<\Phi_*\le x$ the gain per step is at least $x^{1+o(1)}$ up to fixed factors, and each step costs at most $x^{1/2-o(1)}$ in any fixed reference norm. Thus if the successive states continue to lie in the given family with margin, a level costs at most $x^{1/2-o(1)}$ in every fixed norm, including its last step, since the step count is at most $x^{-o(1)}$ up to fixed factors. Positive levels bounded away from zero use the finite step bounds with uniform margins. The small-level estimates are summable. A sequence with this control, tending to zero error inside the chart with positive limiting margin, gives a smooth graph flat to all orders at the edge by summability and the compact supports. Its extension $Y_w$ is smooth there by flatness and the formula for the shrinking support. The chart retains the diffeomorphism, topology and positive volume, while the variational inverse is continuous, so the physical conclusion at zero would apply.

The constants and thresholds above use higher smooth norms of the **current** solutions and geometries. In particular (C5) pays for a small loss in a low norm by first assuming bounds through a much higher order. The proof does not give a forward invariant family with these bounds, nor does it control the low-order travel from a prescribed finite starting error relative to a safe radius. It does not raise the conditional cost implication to the existence of a matching pair.

# A quantitative obstruction to iterating the encoded edge directions

This author calculation addresses the specific update (C8)–(C9) in the CR coding manuscript, with the fixed impedance (C3). It uses the setup and finite-order expansions in (R1), (R2), (R7), (C3), (C4), (C7). It does not require a smooth expansion of a normalized error or a lower bound for any fixed finite set of trace readings. The obstruction already applies over finitely many dyadic levels.

## P1. Result

Keep the same actual envelope, experiment, pressure and impedance \(C_*=i\,\mathrm{Id}+J\) as in (C3). Thus \(J\) is bounded with
\[
 \eta=\|J\|\le2\epsilon\mathcal B
        =\frac{\mathcal B}{2(1+\mathcal B)}<\tfrac12,\qquad
                  d=1-\eta>\tfrac12.
\]
At the current room put \(t=\gamma v\), \(\Phi_*=\sum_j\int\overline{t_j} H_*t_j\), \(\tau=\sqrt{\Phi_*}\). As in (C4) write \(v=v^0+v^a\) with \(v^0=\mathcal Rg\), using the same room, \(g\), and the local auxiliary condition \(\partial_n v^0+i\gamma v^0=g\). Define
\[
                    t_0=\gamma v^0,\qquad \Phi_0=\|t_0\|_2^2 .
\]
This is a simultaneous comparison quantity computed on the actual current room. The objective used for the step and for recording the decrease is always \(\Phi_*\). No gains from different objectives are added.

Assume the current states lie in a compact smooth family with positive margin in a common safe reference graph chart, as for the conditional cost implication following (C9). The argument only needs the finite-order uniform bounds identified below. Use at each positive small state the actual successful direction of (C8), with the following properties.

* The order is \(e=1+\alpha_p\), \(p=5\) or \(6\). The radial moment removes every other degree in the product expansion below \(D_0=2-1/16\), in particular the constant and linear terms. In current wall coordinates the unnormalized speed has the form \(\pm\psi_e(y/r)L_{nl,i}(\theta)/J_I\) of (C8), with \(\int |L_{nl,i}|=1\).
* Put \(E_*=1+57/128\). The scale satisfies \(r\to0\) and \(n^{P+1}r^{D_0-E_*}\to0\) as \(\tau\to0\). These limits hold for the displayed (C8) choices with fixed exponents. They hold also for varying positive \(\beta,\kappa\) satisfying the same strict exponent inequality and \(r\to0\). Indeed \(n\le2\tau^{-2\kappa}\), \(r=\tau^\beta\), and
  \[
     n^{P+1}r^{D_0-E_*}\le
       2^{P+1}r^{(D_0-E_*)/(2P+3)} .
  \]
  The estimate uses the small-state scale selection of (C8). An imposed minimum scale index \(n_0\) can be absorbed in the constant.
* Denote by \(M>0\) the signed leading gain from (C7) for the unnormalized speed, including \(r^{1+e}\). Thus \(M\ge c\tau n^{-P-1}r^{1+e}\) with \(c>0\) uniform. For the full directional gain the error in using \(M\) has absolute value at most \(\theta_0 M\), with \(\theta_0=1/2\) or smaller. This is exactly the small-remainder condition used for (C8), since the error estimate before taking the favorable sign is two-sided.
* Transfer to the common reference height and multiply by a positive scalar to have \(C^1\) norm at most one. Denote this reference increment by \(h\), \(u=-D\Phi_*[h]>0\). Make the actual step \(w\mapsto w+q h\) with \(0<q\le C u\) for a fixed finite \(C\). The step \(q=c u\) in the coding proof is included.

Then for any fixed
\[
                a>\frac{\theta_0}{1+\theta_0},\qquad a<d ,
\]
all sufficiently small such steps satisfy
\[
  \Phi_0(w)-\Phi_0(w+qh)
       \ \le\ a\big(\Phi_*(w)-\Phi_*(w+qh)\big),\qquad
              \Phi_*(w+qh)<\Phi_*(w).                                  \tag{P1}
\]
Consequently every finite stretch from a sufficiently small \(\Phi_{*,i}>0\) to \(\Phi_{*,f}\), on which these assumptions hold at each step, satisfies
\[
               \frac{\Phi_{*,f}}{\Phi_{*,i}}\ge
                        \frac{d-a}{d^{-1}-a}>0 .                       \tag{P2}
\]
In particular four successive halvings are impossible with the original half-remainder threshold. Indeed the right side tends as \(a\downarrow1/3\) to a number strictly larger than \(1/10\) since \(d>1/2\). If the full relative remainder tends to zero, any fixed small \(a>0\) is available at sufficiently small states. Then the lower bound tends as \(a\downarrow0\) to \(d^2>1/4\), so even two successive halvings are impossible. These conclusions apply equally to stretches crossing the indicated total factors in more steps.

The bounds do not exclude different velocities or choices for which an uncancelled contribution from the local problem is of leading size. They give no positive lower bound on \(\Phi_*\) over arbitrary geometries.

## P2. Uniform comparison without a geometry-dependent inverse norm

Let \(B=\gamma\mathcal R\) be the local Robin-to-trace operator, acting separately on each component. Use the complex inner product \(\langle x,y\rangle=\int\bar x y\), summed over components. The imaginary part of the local variational equation for arbitrary complex datum \(f\) gives
\[
                   \Im\langle Bf,f\rangle=\|Bf\|^2 .
\]
Thus \(S=\mathrm{Id}-2iB\) is isometric, by expanding the square and using \(\Im\langle f,Bf\rangle=-\|Bf\|^2\). From (C4), \(t_0=t+BJt\). Put
\[
                A=t-\tfrac i2 Jt,\qquad D=\tfrac i2 SJt.
\]
Then \(t_0=A+D\), \(\|D\|=\|Jt\|/2\), and
\[
 \|A\|^2-\|D\|^2=\|t\|^2+\Im\langle t,Jt\rangle
                       =\Phi_*\ \ge d\|t\|^2 .
\]
If \(\tau>0\), \(\rho=\|D\|/\tau\le\eta/(2\sqrt d)\). The triangle and reverse triangle inequalities place \(\|t_0\|/\tau\) between \(\sqrt{1+\rho^2}-\rho\) and \(\sqrt{1+\rho^2}+\rho\). Evaluating at the upper bound for \(\rho\) gives
\[
                         d\Phi_*\le\Phi_0\le d^{-1}\Phi_* .              \tag{P3}
\]
Both sides vanish together at \(\tau=0\). There is no dependence in (P3) on proximity to a Dirichlet eigenvalue, on the trace-to-solution operator norm or on the chamber shape.

## P3. What the moment direction actually changes

Write \(b=b^0+b^a\) for the buried normal derivatives in (C4). For clarity, (R7) for \(b^0\) has just constant and linear terms below \(D_0\) with remainder \(O(y^{D_0})\), uniformly on the indicated family. This is the local problem with real input \(g\), including its \(sG+O_*(s^{2-1/16})\) expansion and no fractional feedback. For \(b^a\), the six-power expansion and **all** its coefficient and remainder bounds at this finite order have size \(O(\tau)\) by (C4) and its finite-regularity estimates for \(Jt\).

By (R2) for the two problems, the integrand for \(-D\Phi_*+D\Phi_0\) is
\[
 \Im\big(2(b^0)^t b^a+(b^a)^t b^a\big).
\]
Every term has a correction factor. Hence the error of its finite expansion below \(D_0\) is bounded by \(C\tau y^{D_0}\), without a loss in the power of \(\tau\). Terms of higher degree from products of the displayed coefficients satisfy the same bound in a small collar. The coefficient of \(y^e\) for \(e=1+\alpha_p\) is precisely that of the full integrand, because the local product has no term there. Applying the very same moment and sign as in (C8), the unnormalized difference of directional gains therefore equals
\[
                   M+O(\tau r^{1+D_0}).
\]
The angular integral uses the unit \(L^1\) bound, and dividing by \(J_I\) in the speed removes the actual area density. Relative to \(M\) the error is at most \(C n^{P+1}r^{D_0-e}=o(1)\). No claim that the full integrand has remainder \(O(\tau y^{D_0})\) is needed here.

Under transfer to the reference increment both gains and the leading number \(M\) are multiplied by the same positive normalizing factor. Write the scaled leading number as \(\widetilde M\), and \(u_0=-D\Phi_0[h]\). We have
\[
   u-u_0=(1+o(1))\widetilde M,\qquad
   (1-\theta_0)\widetilde M\le u\le(1+\theta_0)\widetilde M.
\]
It follows, including when the local problem increases, that
\[
           u_0\le\left(\frac{\theta_0}{1+\theta_0}+o(1)\right)u .       \tag{P4}
\]
This is the key distinction between a positive instantaneous gain of the coded objective and the simultaneous decrease needed of its local comparison quantity.

## P4. Actual nonlinear step

Use the fixed chart and the tapered extension in the last part of the Robin proof. Both trace maps, written \(T(w)=t\), \(T_0(w)=t_0\), have uniformly bounded first and second derivatives from the reference \(C^1\) norm to \(L^2(\Sigma)^2\) on a neighborhood of the compact family. Indeed both pulled forms have the same smooth functions of the volume deformation matrix and unchanged boundary operators. Each has continuous inverse by the same coercive-plus-compact argument and imaginary uniqueness as in (R1). Operator inversion and compactness give the asserted derivative bounds on a common neighborhood. In particular \(u\le C_1\tau\), so \(q\to0\) and the entire segment is in this neighborhood.

In fact \(\|DT(w)h\|_2=o(1)\) uniformly for these normalized directions as \(r\to0\). The supports on the reference wall lie in a collar of size \(O(r)\) by uniform graph comparison. The tapered extension has uniformly bounded first derivatives and is supported in a volume tending to zero. In the pulled variational equation for the first derivative, the right hand side consists of differentiated bulk coefficients applied to \(v\), with zero boundary contribution. Its dual norm is bounded by a fixed constant times the \(H^1\) integral norm of the pulled field on this shrinking set. Those fields form a compact subset of \(H^1(Q_{\rm ref})^2\) by continuity on the compact family. Their integrals there tend uniformly to zero by a finite net and absolute continuity for each element. The uniform inverse and trace bounds prove the claim.

Taylor expansion of \(T\) in the fixed Hilbert trace space gives
\[
 \Phi_*(w+qh)=\Phi_*(w)-qu
    +O\!\left(q^2(\tau+\|DT(w)h\|_2^2+q^2)\right).
\]
Here the quadratic trace remainder is bounded by \(Cq^2\) and the change of trace has squared norm at most \(2q^2\|DT(w)h\|_2^2+2C^2q^4\). Since \(q\le Cu\) this yields
\[
                   \Phi_*(w)-\Phi_*(w+qh)=(1+o(1))qu .
\]
For the local quantity one needs only the lower tangent inequality for a squared norm. Expand \(T_0(w+qh)\) to first order, keep the nonnegative squared change or drop it for a lower bound, and use (P3). The result is
\[
                \Phi_0(w)-\Phi_0(w+qh)\le q u_0+C\tau q^2 .
\]
Together with (P4) this proves (P1). This one-sided estimate avoids any assumption that the local second derivative is positive.

Finally sum (P1) over the actual steps and use (P3) at the two endpoints. This gives
\((d-a)\Phi_{*,i}\le(d^{-1}-a)\Phi_{*,f}\),
proving (P2). All constants are uniform under the prescribed assumptions. The same differential comparison follows from (P4) alone for a piecewise smooth trajectory following such directions up to positive rescaling.

## P5. Variants, including bounded radii and high-frequency escape

The preceding proof allows the half-remainder condition exactly as used in (C8), with shrinking \(r\). There is a version that uses a slightly specified choice of the constants in (C8) and does not require \(r\to0\).

Suppose the absolute error bounds for the local integrand and the difference integrand in P3 are added before imposing the half-remainder threshold. This is legitimate in (C8). The local expansion remainder has size \(C_\kappa\tau^{1-\kappa} y^{D_0}\) by (C5) for \(\Im v^0\), and the difference remainder has size \(C\tau y^{D_0}\) by P3. After normalization this choice gives
\[
                  |u_0|+|u-u_0-\widetilde M|
                        \le\theta_0\widetilde M.
\]
For \(u_0>0\) we have \(u\ge(1-\theta_0)\widetilde M+2u_0\) and \(u_0\le\theta_0\widetilde M\), so \(u_0/u\le\theta_0/(1+\theta_0)\). For \(u_0\le0\) the bound is immediate. Without any shrinking-support estimate, choose the fixed upper step constant \(q/u\) small enough that the uniform second derivative bound of \(\Phi_*\) gives an actual decrease at least \(9qu/10\). The local lower tangent inequality in P4 remains valid. Thus (P1) and (P2) follow with any \(a>\tfrac{10}{9}\theta_0/(1+\theta_0)\) less than \(d\), at small enough levels. For \(\theta_0=1/2\) this still rules out four halvings, since at \(d=1/2,\ a=10/27\) the right hand side of (P2) is \(7/88>1/16\).

Under either comparison there is an additional obstruction for errors escaping to high frequencies. If along a sequence of such stretches both endpoint traces divided by their respective \(\tau\) tend weakly to zero in the fixed trace space, compactness of \(J\) gives \(\|Jt\|=o(\tau)\) at both endpoints. Indeed \(J\) is the operator norm limit of finite-rank sums in (C3). Then the identity of P2 gives \(\Phi_0/\Phi_*\to1\) at both endpoints, using \(\|D\|=\|Jt\|/2\). Summing (P1) with any fixed \(a<1\) as above forces \(\Phi_{*,f}/\Phi_{*,i}\to1\). Thus the proposed direction cannot even obtain a fixed relative decrease along stretches having this property.

For arbitrary alternative steps an exact necessary budget is also visible. Write \(D_{0,j}\) and \(D_{*,j}\) for the two actual decreases on step \(j\). Over a stretch with ratio \(\xi=\Phi_{*,f}/\Phi_{*,i}\) one necessarily has
\[
 \sum_j (D_{0,j}-aD_{*,j})\ \ge\
        \big((d-a)-(d^{-1}-a)\xi\big)\Phi_{*,i}.                        \tag{P5}
\]
At the moment steps of (P1) every summand is nonpositive. Replacing the failed steps therefore requires a quantitatively positive contribution from other motions if one seeks a much smaller ratio. In particular a summable geometric cost derived solely by iterating the displayed small-remainder directions cannot by itself give an invariant family. This conclusion is specific to those directions and bounds, even with a spanning \(G\). It is not a contradiction to stationarity exclusion, existence of some isolated descending steps or the possibility of an exact match.


Use AGENTS.md to verify the above proof for the statement.