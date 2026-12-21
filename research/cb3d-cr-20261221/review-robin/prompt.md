Run_id: 20261221T102123Z_c1de4465b032. Statement: Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.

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
. Proof:
# theorem thm:physical_robin_descent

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


Use AGENTS.md to verify the above proof for the statement.