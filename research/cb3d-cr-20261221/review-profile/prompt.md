Run_id: 20261221T123005Z_56ccb6a09c2b. Statement: In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$.


Here $\Phi=-\Im\operatorname{tr}V$. In this theorem the seam may be any smooth closed right-angle crossing in the one-room geometry of G1 unless more is specified. The only physical incident field is the one specified in the model. Interpret internal chapter references by their letter prefixes, including any reused notation defined anew. No uniqueness claim for all CB obstacles is made.

Verify the complete claims in D1–D6, E1–E5 of the anchor calculation, M1–M5 (fixed profiles) and H1–H5 (oscillatory controls on a whole ball), including all inputs actually used from the preceding chapters. Each chapter's extra hypotheses apply only there. These are conditional on the sequences, profile assumptions or hypothetical matched anchors specified separately. There is no assertion that a matched anchor or a controlled descent starting from any chosen geometry exists. Chapters concerning other classes of controls supply background for these estimates.
. Proof:
# theorem thm:profile_anchor_cost

## statement
In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$.


Here $\Phi=-\Im\operatorname{tr}V$. In this theorem the seam may be any smooth closed right-angle crossing in the one-room geometry of G1 unless more is specified. The only physical incident field is the one specified in the model. Interpret internal chapter references by their letter prefixes, including any reused notation defined anew. No uniqueness claim for all CB obstacles is made.

Verify the complete claims in D1–D6, E1–E5 of the anchor calculation, M1–M5 (fixed profiles) and H1–H5 (oscillatory controls on a whole ball), including all inputs actually used from the preceding chapters. Each chapter's extra hypotheses apply only there. These are conditional on the sequences, profile assumptions or hypothetical matched anchors specified separately. There is no assertion that a matched anchor or a controlled descent starting from any chosen geometry exists. Chapters concerning other classes of controls supply background for these estimates.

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

**Robin inverse.** On \(X_Q=\{u\in H^1(Q):u|_I=0\}\) use the sesquilinear form
\[
 a(u,z)=\int_Q(\nabla u\cdot\nabla\bar z-u\bar z)
        +\int_\Sigma (C\gamma u)\overline{\gamma z}.
\]
The trace into \(L^2\) is compact on this bounded Lipschitz domain, so the form operator is an invertible positive shifted bulk operator plus a compact perturbation. In its kernel the imaginary part forces trace zero on \(\Sigma\). The normal derivative vanishes there too, in the weak sense. Extension by zero across an interior piece of \(\Sigma\) solves the homogeneous equation weakly and is zero on an open set. Thus the kernel is zero. This proves the bounded inverse on the full dual, including at any Dirichlet resonance. In particular \(L^2(\Sigma)\) Robin data give an \(H^1(Q)\) estimate.

**A trace estimate and its transpose.** If \(z\) solves the room Robin problem with datum \(h\in L^2(\Sigma)\), its trace on \(\Sigma\), extended by zero on \(M\Sigma\), belongs to \(H^1(\partial E)\) with norm at most \(K\|h\|_2\). The outgoing and incoming exterior Dirichlet to Neumann maps \(T_+,T_-\), using direction \(n\) into the exterior on \(\Sigma\) and the analogous direction on \(M\Sigma\), satisfy
\[
 \|T_\pm u\|_{L^2(\partial E)}\le K\|u\|_{H^1(\partial E)}.               \tag{G4}
\]
Each is symmetric for the bilinear pairing by the second Green identity and the vanishing of the sphere pairing between two outgoing solutions or two incoming solutions. The same estimate holds for the smooth exterior \(G_A\).

Here is a proof of the regularity needed for these statements. On a bounded patch of the room use a real smooth vector field \(X\) chosen globally so that \(X\cdot N\ge c_0>0\) on \(\Sigma\) and \(X\cdot N\le-c_0\) on \(I\), with \(N\) the outward normal of the room. At the edge take the difference of the two extended unit normals and combine the local choices by a partition of unity. Integrate the divergence of
\[
 X|\nabla z|^2-2\Re\big((X\cdot\nabla\bar z)\nabla z\big).
\]
The volume integral is bounded in absolute value by \(K(\|z\|_{H^1}^2+\|\Delta z\|_2^2)\) by cancellation of the mixed second derivatives. On \(I\) the boundary integrand for zero trace is \(-(X\cdot N)|\partial_N z|^2\). On \(\Sigma\) it is
\[
 (X\cdot N)(|\nabla_\tau z|^2-|\partial_N z|^2)
 -2\Re((X_\tau\cdot\nabla_\tau\bar z)\partial_N z).
\]
Absorbing the cross term bounds the tangential gradient on \(\Sigma\) and the normal derivative on \(I\) in \(L^2\) by \(K(\|z\|_{H^1}+\|\Delta z\|_2+\|\partial_N z\|_{L^2(\Sigma)})\).

For the initially weak solution use \((-\Delta+1)z=2z\) with fixed right side and approximate the Neumann data \(h-C\gamma z\) by smooth functions supported inside \(\Sigma\). The shifted mixed problem is coercive, hence these solutions converge in \(H^1\). Each belongs to \(H^2\) by the reflected homogeneous mixed estimate above near the edge and a smooth local Neumann lift away from it. The divergence identity for \(H^2\) functions is valid by the trace theorem and integration by parts. Each approximating trace on \(\Sigma\) vanishes along \(\Gamma\), since \(H^2\) embeds in continuous functions on this three-dimensional Lipschitz room by Sobolev extension. Thus it admits the asserted \(H^1\) zero extension on \(\partial E\) by the surface trace theorem. The uniform bounds and weak compactness give the claim for \(z\).

In the exterior choose a compactly supported \(X\) with positive dot product against both outward domain normals on the two faces. Use their sum near the edge. Apply the same identity with the opposite sign to bound the unknown normal derivative by the tangential gradient and local bulk norms. First take restrictions of smooth ambient functions for boundary data, subtracting their lifts to obtain \(H^2\) by the Dirichlet estimate. Such restrictions are dense in \(H^1\) on the Lipschitz boundary. Indeed one may localize by ambient smooth cutoffs to Lipschitz graph patches, approximate in the graph base by smooth functions, then extend in the vertical direction with a cutoff equal to one on the relevant graph. The exterior \(H^1\) estimate and weak definition of normal derivative pass the bound to the limit. This proves (G4).

## G3. Exact zero, including the physical normalization

Symmetry of the bilinear form \(a(u,\bar z)\) yields \(V=V^\top\). Its sesquilinear version gives
\[
 \Phi=\sum_{j=1}^2\int_\Sigma\bar t_j H t_j
 \quad\text{and}\quad
 c\sum\|t_j\|_2^2\le\Phi\le\|H\|\sum\|t_j\|_2^2.
\]
Neither real pressure can be omitted. If \(a_1g_1+a_2g_2\) vanished on any open face patch with real constants, \(a_1\Re Z+a_2\Im Z\) would have zero Cauchy data and hence vanish in \(E\). Its asymptotic on a ray with \(z\) increasing is \(a_1\cos z+a_2\sin z+O(|x|^{-1})\) where \(|x|\) here means Euclidean distance to the origin. This forces both constants to vanish.

Suppose \(\Phi=0\). Then both \(t_j=0\). Across \(\Sigma\), \(w\) and \(Z\) have zero value and the same derivative \(q\) in direction \(n\). Consequently their union gives an \(H^1_{\rm loc}\) function in \(G_A\) with finite \(H^1\) norm up to the physical wall on every bounded region. This follows from the weak first derivative formula on the Lipschitz pieces, whose interface terms cancel. The weak Helmholtz identity follows by the normal derivative cancellation for tests compactly supported in \(G_A\). The edge belongs to the boundary of \(G_A\) and the wall trace is zero on \(I\) and \(M\Sigma\), hence zero as a full Sobolev trace. Density of zero-trace tests also gives the weak equation up to the wall. There is no additional edge term. The field has the prescribed incident part and outgoing scattered part by its exterior restriction. It is \(U\) by uniqueness. Since \(M\) fixes the incident field and \(E\), uniqueness gives \(Z\circ M=Z\) and \(U_B=U\circ M\) in \(G_B\). Therefore \(F_A=F_B\) everywhere.

Conversely that far-field equality makes the two totals identical on \(E\) by outgoing uniqueness outside a ball and continuation. On \(\Sigma\) the trace vanishes by the \(B\)-wall and on \(M\Sigma\) by the \(A\)-wall, so this common field is \(Z\). The two real parts in the sense \(U_1,U_2\) above then solve the room problems with zero trace, by smoothness across the open interface and Green's identity on the room. Uniqueness proves \(\Phi=0\). In particular the impedance contributes nothing at an exact zero. No condition is imposed on any hidden component by this proof, which specifically assumes the one-room partition.

For \(P\) orthogonal with \(Pe_z=d\), \(D_{\rm phys}=k^{-1}P D\), the transformed total is \(U_D(kP^\top X)\). The incident coefficient is one, and the transformed far field is \(k^{-1}F_D(P^\top\omega)\) by the factor \(1/(4\pi k|X|)\). No half-turn is asserted.

## G4. Two jumps and the quantitative direction from Robin to physical traces

Define the piecewise field
\[
 W_Q=w-U,\qquad W_E=Z-U .
\]
It is zero on the corresponding physical faces \(I,M\Sigma\), and outgoing outside a ball. On \(\Sigma\) the jumps are exactly
\[
 W_Q-W_E=f,\qquad
 \partial_n W_Q-\partial_n W_E=-Cf.                                   \tag{G5}
\]
These formulas use \(C\) complex linear and the same direction of differentiation on both sides. We only use the piecewise field in this calculation. It need not belong to global \(H^1\).

Let \(Y\) solve \(LY=h\) with zero physical Dirichlet trace on \(\partial A\), outgoing in \(G_A\), for smooth volume forcing supported inside \(G_A\cap B_R\). Green's identity on the pieces gives
\[
 \int_{G_A}W h=-\int_\Sigma(YCf+f\partial_n Y).                         \tag{G6}
\]
Indeed the two Green integrands are \(Y\partial_N W-W\partial_N Y\) for the respective outward domain normals. The sphere term vanishes since both fields are outgoing. Local \(H^2\) up to \(\partial A\) bounds the trace and normal derivative of \(Y\) on \(\Sigma\) by \(K\|h\|_2\), using restriction of the \(H^2\) estimate to \(Q\). Density and duality bound \(\|W\|_{L^2(G_A\cap B_R)}\) by \(K\|f\|_2\).

For a pointwise far-field version use the adjoint test \(Y=U_A(\cdot;-\omega,1)\) with incident factor \(e^{-i\omega\cdot x}\). This is a mathematical test in a known domain, with no extra observation. The outgoing part has zero sphere pairing. For the incident factor the limit of
\(\int_{\partial B_D}(Y\partial_rW-W\partial_rY)\)
equals \(-F_W(\omega)=F_A(\omega)-F_O(\omega)\). Indeed exterior Green representation of an outgoing field gives the coefficient
\(\int_{\partial B_D}(W\partial_r e^{-i\omega\cdot x}-e^{-i\omega\cdot x}\partial_r W)\)
when the outgoing fundamental solution is \(e^{i|x-y|}/(4\pi|x-y|)\). Thus
\[
 F_A(\omega)-F_O(\omega)=\int_\Sigma (YCf+f\partial_nY).
\]
The local \(H^2\) bounds of these tests are uniform in \(\omega\) by the bounded smooth incident lifts. Reflection doubles the resulting upper bound at most when estimating \(F_A-F_B\).

To recover the two phases separately, note that \(\Im v_j\) solves the same room equation, has zero trace on \(I\), and has Robin datum
\[
 \partial_n\Im v_j+C\Im t_j=-H\overline{t_j}.
\]
This follows by taking the imaginary part of the equation with real \(g_j\). The room inverse bounds \(\|\Im v_j\|_{H^1}\le K\|t_j\|_2\). Combining this with the volume estimate for \(w-U\) proves (G2).

We next justify the interface \(L^2\) estimate all the way to the edge. For \(h\in C_c^\infty(\Sigma)\) use the outgoing \(Y\) in \(G_A\) solving \(LY=h\,\delta_\Sigma\) with zero Dirichlet trace. Its value is continuous across the open face and
\(\partial_nY_Q-\partial_nY_E=h\).
We claim
\[
 \|Y\|_{L^2(\Sigma)}+\|\partial_nY_Q\|_{L^2(\Sigma)}\le K\|h\|_2,        \tag{G7}
\]
with \(K\) independent of the distance of the support to \(\Gamma\).

To prove (G7), put \(G(x,y)=e^{i|x-y|}/(4\pi|x-y|)\), and first take the free layer \(S h=\int_\Sigma G(x,y)h(y)\,dS_y\). The density extends by zero smoothly on \(\partial B\). The potential has the stated jumps. In detail, its distributional equation follows from the fundamental solution. Locally subtract a continuous piecewise smooth function with the same derivative jump, such as \(-h(y)t_+\) times a cutoff in signed distance \(t\) into the plus side \(E\). The difference has \(L^2_{\rm loc}\) forcing and is locally \(H^2\) by interior elliptic regularity. This proves the jumps and piecewise \(H^2\) traces for the smooth densities used here. The trace on \(\Sigma\) is bounded on \(L^2\) by the weak singularity \(|x-y|^{-1}\). The one-sided derivative is bounded too. At a small normal offset \(\tau\) from a point \(x\in\partial B\) the derivative kernel is bounded in local charts by
\[
 K\left(1+|x-y|^{-1}+
          \frac{|\tau|}{(|x-y|^2+\tau^2)^{3/2}}\right),
\]
since \(|n(x)\cdot(x-y)|\le K|x-y|^2\). Both surface integrals of this majorant, in either variable, are uniformly bounded in \(\tau\). Schur's inequality and the one-sided trace limit give the bound.

The transverse layer \(S h|_{\partial A}\) has \(H^1(\partial A)\) norm at most \(K\|h\|_2\). To check this use edge coordinates \((s,\theta)\) on \(\Sigma\), \(s>0\), and \((y,\varphi)\) on \(\partial A\), with \(y\) signed. In nearby charts transversality makes the squared distance comparable to \(s^2+y^2+(\theta-\varphi)^2\), with bounded area densities. The kernel and its first derivatives are bounded by \(K\) times the reciprocal of that expression. Integrating in the edge variable gives a multiple of \(1/(s+|y|)\). The weights \(s^{-1/2}\) and \(|y|^{-1/2}\) satisfy the two Schur inequalities by scaling the integral of \(t^{-1/2}/(1+t)\) on \((0,\infty)\). This argument works in both directions, and the remaining separated pieces have bounded kernels. In particular it controls even derivatives transverse to the target face.

Correct \(S h\) by an outgoing homogeneous Dirichlet solution in \(G_A\) with boundary value \(-S h|_{\partial A}\). This correction has \(H^1\) trace and \(L^2\) normal derivative on \(\partial A\) with the same bound by (G4). Its exterior representation consists of single and double layers on the closed smooth surface \(\partial A\). The single layer, its first derivatives, and the undifferentiated double layer obey exactly the transverse bounds just proved. For a first derivative of the double layer, write \(N(y)\) for either choice of unit normal on \(\partial A\), and sum in \(k\):
\[
 \partial_{x_i}(N_k\partial_{y_k}G)
 =-(N_k\partial_{y_i}-N_i\partial_{y_k})\partial_{y_k}G
     -N_i\Delta_yG.
\]
The bracketed vector field is tangent to the closed source surface. Integrate it by parts there onto the \(H^1\) density and include its bounded surface divergence. The remaining term has \(\Delta_yG=-G\) since the open target face is disjoint from \(\partial A\). This reduces every kernel to the transverse estimates. The correction therefore proves (G7) for the sum \(Y\).

Use the two Green identities again, now with zero volume forcing on each open piece. The interface term gives
\[
 0=-\int_\Sigma\left(YCf+f\partial_nY_Q+W_E h\right),
 \qquad W_E|_\Sigma=-f_A.
\]
This identity is valid also at the level of weak normal traces by density of tests vanishing on the other physical face and the variational Robin equation. In particular the test \(Y_Q\) vanishes on \(I\). No trace of a derivative concentrated on an edge is added to the prescribed weak data. Hence \(\|f_A\|_2\le K\|f\|_2\) by (G7) and density. Finally \(\|f\|_2\le(2/c)^{1/2}\sqrt{\Phi}\).

## G5. Reverse estimate for the physical trace

Let \(\widetilde{f_A}\) be \(f_A\) extended by zero to \(M\Sigma\). This is the trace of \(U-Z\) on \(\partial E\), belongs to \(H^1(\partial E)\) by smoothness of \(U\) and zero physical wall trace at the edge, and
\[
 d=\partial_n(U-Z)|_\Sigma=(T_+\widetilde{f_A})|_\Sigma .
\]
Take \(d_1=\Re d,d_2=\Im d\), \(f_{A,1}=\Re f_A,f_{A,2}=\Im f_A\). The problem for \(U_j-v_j\) has zero data on \(I\) and Robin data \(d_j+C f_{A,j}\) on \(\Sigma\). For arbitrary \(h\in L^2(\Sigma)\), let \(z\) solve the same homogeneous room equation with Robin datum \(h\) and zero trace on \(I\). Then
\[
 \int_\Sigma h(f_{A,j}-t_j)=\int_\Sigma (\gamma z)(d_j+C f_{A,j}).
\]
To estimate the \(d_j\) term, use the two combinations of
\(T_+\widetilde{f_A}\) and \(T_-\overline{\widetilde{f_A}}\)
giving the real and imaginary parts. Move each operator by bilinear symmetry to the zero extension of \(\gamma z\). Its \(H^1(\partial E)\) norm is at most \(K\|h\|_2\) by G2. Thus (G4) bounds the right hand side by \(K\|h\|_2\|f_A\|_2\). This proves \(\sum_j\|t_j\|_2\le K\|f_A\|_2\), and finishes (G1).

Consequently fixed bounded coercive choices of the auxiliary impedance on the same geometry give comparable \(\sqrt\Phi\) by comparison through \(\|f_A\|_2\). This does not justify adding slopes across different objectives without the constants.

## G6. Full spectral band and pressure estimates

Use the Dirichlet Laplacian on the bounded room, with its real orthonormal eigenbasis by compactness and self-adjointness of the shifted form inverse. The domain is \(H^2(Q)\cap H^1_0(Q)\) by G2. For arbitrary \(h\in L^2(Q)\) let \(Y\) be the Dirichlet inverse of \(L\) on the complement of the band, with forcing \((1-P_\delta)h\). Then
\[
 \|Y\|_{H^2(Q)}\le K\delta^{-1}\|h\|_2 .
\]
Indeed its \(L^2\) norm is at most \(\delta^{-1}\|h\|_2\) by expansion, its gradient is bounded using the energy identity, and the Dirichlet estimate applies. Green's identity gives
\[
 \int_Q v_j(1-P_\delta)h=-\int_\Sigma t_j\,\partial_nY .
\]
The \(L^2\) trace bound for this derivative proves \(\|(1-P_\delta)v_j\|_2\le K\delta^{-1}\sqrt\Phi\). Taking \(Y=P_\delta h\) instead, the same Green identity with left side \(\int_Q v_j LP_\delta h\) and \(\|P_\delta h\|_{H^2}\le K\|h\|_2\) gives \(\|LP_\delta v_j\|_2\le K\sqrt\Phi\).

For a real \(\Psi\in H^2(Q)\) vanishing on \(I\), subtract the Green identities for \(\Re v_j\) and \(e_j\):
\[
 \int_\Sigma (\gamma\Psi)(g_j-\partial_n e_j)
   =\int_\Sigma(\gamma\Psi)\Re(Ct_j)+\int_\Sigma(\Re t_j)\partial_n\Psi
      +\int_Q(\Re v_j-e_j)L\Psi+\int_Q\Psi L e_j .
\]
This proves the pressure bound and its complexified version. Using (G2) for the real parts gives the other claims of (G3).

Here are two lower bounds. Take any finite collection of real tests \(\Psi_a\) as above. Define \(G_{aj}=\int_\Sigma(\gamma\Psi_a)g_j\) and \(D_\delta e=(\int_\Sigma(\gamma\Psi_a)\partial_n e)_a\) for real \(e\) in the band. Denote by \(P_D\) the orthogonal projection onto the range of \(D_\delta\) in the finite test space. If \(K\) is the bound in (G3), then
\[
 \sqrt\Phi\ \ge\
 \frac{\delta\|(\mathrm{Id}-P_D)G\|_{\rm F}}
      {\sqrt{2}K(\sum_a\|\Psi_a\|_{H^2}^2)^{1/2}} .                      \tag{G8}
\]
Here \(\|\cdot\|_{\rm F}\) is Frobenius norm and at least one test is nonzero. If the band rank is at most one, the numerator norm is at least the smaller singular value of a two-column \(G\) of full rank. Such tests always exist. The smooth real functions supported inside \(\Sigma\) separate \(g_1,g_2\) by G3, and lift by normal extension and cutoff to smooth tests avoiding \(I\). This yields a positive lower bound whenever the band rank is too small. For a fixed room the same method detects failure of exact conormal membership even at arbitrary multiplicity by taking a narrow band containing only the eigenvalue 1, or no eigenvalue. Indeed smooth tests can be chosen injective on the finite real span of \(g_1,g_2\) and all conormals in that band. The numerical value of (G8) requires actual estimates of its operator constants and spectral projections.

A different lower bound uses a fixed subregion \(D\Subset Q\). Define the smallest singular value
\[
 \mu=\min_{a_1^2+a_2^2=1}\|a_1U_1+a_2U_2\|_{L^2(D)}>0
\]
for nonempty open \(D\), by continuation to infinity. Subtracting \(e_j\) from \(U_j\) in (G3) shows that, if \(\sqrt\Phi<\delta\mu/(2\sqrt 2 K)\), the two \(e_j\) span a plane with smallest singular value at least \(\mu/2\) in the room norm. Every unit vector of this plane has \(L\)-image of norm at most \(2\sqrt2 K\sqrt\Phi/\mu\). Hence at least two Dirichlet eigenvalues, counted with multiplicity, lie within this distance of 1. Otherwise a vector of the plane orthogonal to that smaller spectral subspace contradicts its norm bound by eigenfunction expansion. This uses both real phases of the *same* incident wave.

## G7. Consequences for a controlled family

All estimates hold locally uniformly over compact smooth families of nondegenerate one-room configurations. Here this means compact in common smooth ambient coordinate charts carrying all faces and seams and preserving the stated hypotheses, with parameters \(C\) continuous in pulled-back \(L^2\) operator norm and \(c\) uniformly positive. Indeed local ellipticity, chart bounds, partitions, trace estimates, the crossing kernel comparisons and the normal sign bounds in G2 and G4 are uniform on sufficiently small chart neighborhoods. After pullback by smooth ambient changes fixed outside a ball, the volume and surface coefficients of the variational forms vary in operator norm. The bounded inverses at each configuration stay bounded nearby by the Neumann series. The same proof applies to \(U\) and its local derivatives via smooth Dirichlet regularity and the prescribed incident lifts. A finite cover suffices. Thus one can also choose a uniform positive lower bound for \(\mu\) by local interior balls and continuity. Bounds need not persist if charts collapse or invertibility constants diverge. In particular the estimates do not infer compact geometry from small error.

Here is a direct test of a physical exterior logarithm. Fix \(O\) and a smooth edge arc with smoothly varying transverse coordinates \((a,u)\) vanishing at the edge and a longitudinal parameter \(\theta\). Work in a closed angular interval strictly inside \(E\), writing \((a,u)=d(\cos\varphi,\sin\varphi)\). Set \(d=r s,\ 1<s<2\). On the arc and interval assume the following actual expansion in \(L^2(ds\,d\varphi\,d\theta)\) as \(r\downarrow0\):
\[
 Z=\sum_{j=0}^{l} (rs)^j B_j(\varphi,\theta)
      +(rs)^l A(\varphi,\theta)\log(rs)+o(r^l),
 \qquad \|A\|_2>0,                                                     \tag{G9}
\]
with integer \(l\ge0\). One can use both fields multiplied by the same smooth positive weight instead. Assume a common bound for the transverse derivatives of \(U\) up to order \(l+1\) on the radial segments to the edge. This holds on the compact families specified above. Let \(\Pi\) project in \(L^2(1,2;ds)\) off all powers \(1,s,\dots,s^l\). Then
\[
 \|\Pi Z\|=r^l\|\Pi(s^l\log s)\|_2\|A\|_2+o(r^l),\qquad
 \|\Pi U\|\le K_l r^{l+1}.
\]
The first coefficient is positive by independence from the polynomial span. The second bound follows by one-sided Taylor expansion along each ray, whose interior lies entirely in \(E\). Hence for all sufficiently small \(r>0\) the volume norm of \(Z-U\) on the patch is at least
\(\tfrac12 c_0 r^{l+1}\|\Pi(s^l\log s)\|_2\|A\|_2\),
where \(c_0^2r^2\) bounds its physical volume density below in these variables. Equation (G2) yields
\[
 \Phi\ \ge\ \frac{c_0^2}{4K^2}\,r^{2l+2}
              \|\Pi(s^l\log s)\|_2^2\,\|A\|_2^2 .                        \tag{G10}
\]
One fixed small radius works for the controlled family. For an individual wall the same argument gives exclusion with a radius allowed to depend on it. This distinguishes the obstruction to exact matching from a uniform positive infimum. The assertion is conditional on an actual expansion of the specified exterior solution. No nonzero coefficient for a particular envelope follows from formal incompatibility tests on arbitrary leading data alone.

Finally, (G1) detects a nonzero reflected-wall reading at an interior point of \(\Sigma\). If \(|f_A(P)|\ge a>0\) and its tangential derivative is bounded by \(J\) on a surface disk of intrinsic radius \(r_0>0\) about \(P\), then
\[
 \sqrt{\Phi}\ge \frac{a}{2K^2}
       |\operatorname{disk}_{\Sigma}(P,\min(r_0,a/(2J)))|^{1/2}
\]
with the evident interpretation at \(J=0\) and with \(K\ge1\) enlarged as in (G1). This test requires the stipulated interface. It does not transfer a reading from another room or another material.


# Physical low readings from a shrinking buried collar, and the cost of a single coded level

Author calculation for CR Section VI. The physical transfer estimate below uses the true exterior and works for arbitrary signs and arbitrarily mixed scales of the displacements. The final application uses the specific directions in (C8) and the comparison in the accompanying encoded-step obstruction. No new measurement or auxiliary physical illumination is required. This is a restriction on a proposed algorithm, not a proof that a mirror match is impossible.

## S1. Endpoint statement

Use the same one-room hypotheses, true unit plane wave and auxiliary impedance as in the two-sided physical trace proof (G1)–(G5), at \(k=1\). Let \(\Sigma,E,\Gamma\) and the envelope be fixed. Use one safe reference graph chart on the buried face as in the last section of the Robin proof. Write \(w_i,w_f\) for two smooth heights in a compact smooth family with positive margin in this chart. Constants are uniform on such families. Use the same bounded auxiliary \(C=R+iH\), \(H\ge c\,\mathrm{Id}\), acting on \(\Sigma\), throughout. In this proof \(R\) as a real part of an operator is distinct from the collar radius used below.

Write \(U_i,U_f\) for the two true \(A\)-totals, \(F_i,F_f\) for their FF4 amplitudes, \(\chi_i,\chi_f\) for their traces on \(\Sigma\), \(t_i,t_f\) for the two-component Robin traces, and
\[
                 \tau=\max(\sqrt{\Phi_i},\sqrt{\Phi_f})>0 .
\]
Suppose the difference of the two reference heights can be decomposed as a finite sum
\[
  w_f-w_i=\sum_\mu h_\mu,\quad
  \operatorname{supp} h_\mu\subset\{0\le y_{\rm ref}\le r_\mu\},
  \qquad 0<r_\mu\le R\longrightarrow0,\qquad
  \sum_\mu r_\mu^p\|h_\mu\|_{C^1}\le C_0\tau                           \tag{S1}
\]
for a fixed finite \(p\ge0\), where \(y_{\rm ref}\) is distance to \(\Gamma\) on the reference buried wall. The summands are smooth and vanish at the edge. Only the endpoint geometries enter the estimate. There is no bound on the number of summands or ratios of their radii. The assertion concerns any sequence with \(R\to0\), including when \(\tau\to0\) arbitrarily fast.

Then for \(R\) small
\[
 \|F_f-F_i\|_\infty\le \frac{K\tau}{\sqrt{\log(1/R)}},\qquad
 \left|\int_\Sigma \psi(\chi_f-\chi_i)\right|
       \le \frac{K_\psi\tau}{\sqrt{\log(1/R)}}\quad
                        (\psi\in C_c^\infty(\Sigma)).
                                                                         \tag{S2}
\]
Furthermore
\[
 \frac{\chi_f-\chi_i}{\tau}\rightharpoonup0\ \text{in }L^2(\Sigma),
 \qquad
 \frac{t_f-t_i}{\tau}\rightharpoonup0\ \text{in }L^2(\Sigma)^2.           \tag{S3}
\]
The constants use the family, \(p,C_0\), the fixed physical data and the indicated smooth test. No inverse bound on a derivative of the measurement map is asserted.

The key is a physical test in the entire smooth fluid \(G_{A_i}\), with volume right hand side supported on the \(E\) side. We first give a local construction of such tests, including the cost of matching the edge data as functions of the edge variable.

## S2. Exact finite jets from exterior volume sources

In this section write \(G=G_{A_i}\), \(L=-\Delta-1\). Use coordinates \((s,y,\theta)\) at its smooth physical wall. Here \(\theta\) is periodic arclength on \(\Gamma\), \(y\) is signed geodesic distance in the wall from the edge, positive on the buried side, and \(s>0\) is normal distance into \(G\). Put \(d=(s^2+y^2)^{1/2}\). This coordinate system differs from a chamber quadrant chart. Its metric at \(s=y=0\) is the identity, with smooth coefficients and bounded derivatives in a fixed tube. Because \(\Sigma\) meets the wall orthogonally, a fixed compact angular sector strictly inside \(s>0,\ y<0\) is in \(E\) there for all sufficiently small \(d>0\). The geometric bounds are uniform by compactness.

Fix an integer \(J>p\). Consider the jet
\[
 \mathcal J Y=
    \left(\frac{\partial_y^j\partial_sY(0,0,\theta)}{j!}\right)_{0\le j\le J}
\]
of a field with zero Dirichlet trace on the wall. We prove the following construction. There are integers \(M,m,B\), depending on \(J\), and positive constants \(H_0,c_1,c_2\) such that for periodic \(g\in H^m(\Gamma)^{J+1}\) and \(0<H<H_0\), one can solve
\[
 LY_H=f_H\text{ in }G,\qquad Y_H|_{\partial A_i}=0,\qquad
 Y_H\text{ outgoing},\qquad \mathcal JY_H=g
\]
with
\[
 \begin{split}
 \|Y_H\|_{C^{J+2}(\text{tube})}&\le K H^{-M}\|g\|_{H^m},\\
 f_H&=\sum_{n\in\mathbb Z} f_{H,n},\qquad
       \|f_{H,n}\|_2\le K(1+|n|)^{-2}\|g\|_{H^m},\\
 \operatorname{supp}(f_{H,n})&\subset E\cap
      \{c_1 H(1+|n|)^{-B}\le d\le c_2 H(1+|n|)^{-B}\}.
 \end{split}                                                           \tag{S4}
\]
The sum is in \(L^2\). The total source vanishes almost everywhere off \(E\) but its support closure may touch the edge. It vanishes in a whole transverse sector next to the buried face, so that the derivatives of \(LY_H\) through order \(J\) vanish at the edge by continuity from that sector.

### S2a. Flat profiles

Use the two-dimensional half-plane \(S>0\), tangential variable \(Y\) in this paragraph. Choose \(J+1\) smooth compactly supported volume sources \(\psi_j\) in a fixed open patch of \(1<(S^2+Y^2)^{1/2}<2\) inside the above sector. Their zero-Dirichlet decaying half-plane potentials \(P_j\) for \(-\Delta_{S,Y}\) can be chosen with
\[
           \frac{\partial_Y^\ell\partial_S P_j(0,0)}{\ell!}
                        =\mathbf 1_{\ell=j}\qquad(0\le\ell\le J).
\]
Indeed the half-plane Green kernel is the fundamental logarithm \(-(2\pi)^{-1}\log|x-z|\) minus its value for the reflected source. Its inward boundary derivative for a point source at \((S',Y')\) is
\[
                     \frac{S'}{\pi((S')^2+(Y-Y')^2)} .
\]
The \(J+1\) Taylor coefficients at \(Y=0\) are linearly independent on the patch. They are homogeneous functions of the source with distinct degrees \(-1-j\) and nonzero real analytic angular parts. Nonvanishing also follows by differentiating the nonconstant rational kernel successively in \(Y'\). Separating powers on radial subintervals and using angular analyticity proves independence. Smooth compactly supported sources separate these functions, giving the stated choices by linear algebra. These potentials are smooth up to the boundary and satisfy \(|\partial^\ell P_j|\le K_\ell(1+(S^2+Y^2)^{1/2})^{-1-\ell}\) for each derivative order, by subtraction of the two logarithms at infinity.

### S2b. Approximate jets at one scale

For a vector of smooth periodic amplitudes \(a=(a_j)\), take the actual outgoing zero-Dirichlet solution \(W_h a\) in \(G\) for source
\[
             f^a_h=h^{-1}\sum_j a_j(\theta)\psi_j(s/h,y/h)
\]
in the tube, zero elsewhere. Its \(L^2\) norm as a source is at most \(K\|a\|_{C^0}\), because the transverse area is \(O(h^2)\). Let \(S_h\) multiply component \(j\) by \(h^j\). We claim that for every integer \(k\ge0\)
\[
 S_h\mathcal J W_h a=a+\mathcal E_h a,\qquad
      \|\mathcal E_h a\|_{C^k}\le K_k h^{1/2}\|a\|_{C^{k+q}},
              \qquad q=J+8 .                                          \tag{S5}
\]
In particular \(q\) does not increase with \(k\). Also, writing \(M=J+4\),
\[
                   \|W_h a\|_{C^{J+2}(\text{tube})}
                              \le K h^{-M}\|a\|_{C^M}.                  \tag{S6}
\]
For (S6), the global local-in-space \(H^1\) estimate of the exterior problem and ordinary smooth-wall estimates through \(H^{M+2}\) suffice, since the \(H^M\) norm of the source costs at most \(K h^{-M}\|a\|_{C^M}\). Sobolev embedding applies in the fixed tube.

To prove (S5), use the approximation
\[
               W_h^{\rm app} a=h\,\chi(d)\sum_j a_j(\theta)P_j(s/h,y/h)
\]
with a fixed smooth cutoff equal to one near zero and vanishing before the outer edge of the coordinate tube. Its scaled jet is exactly \(a\). Write \(R_h=LW_h^{\rm app}a-f^a_h\). In the physical coordinates \(L\) has transverse principal part \(-\partial_s^2-\partial_y^2\) up to coefficients \(O(d)\), with the remaining second derivatives involving at least one \(\theta\)-derivative and smooth bounded coefficients. The same order of the transverse coefficient errors holds for all pure \(\theta\)-derivatives. The profile estimates give, with \(z=d/h\),
\[
 |\partial_\theta^k R_h|
       \le K_k\|a\|_{C^{k+2}}\left((1+z)^{-2}+h(1+z)^{-1}\right).
\]
Indeed a transverse second derivative multiplied by \(d\) costs \(O(z(1+z)^{-3})\), a transverse first derivative costs \(O((1+z)^{-2})\), and terms with no transverse derivatives cost \(O(h(1+z)^{-1})\). Cutoff derivatives satisfy the same bounds. Hence
\[
       \|\partial_\theta^k R_h\|_{L^2}\le K_k h\|a\|_{C^{k+2}} .
\]
On physical coordinate boxes of diameter \(O(h)\) at the edge, scaled spatial derivatives of order \(\ell\) of \(\partial_\theta^kR_h\) are bounded by \(K_{k,\ell}\|a\|_{C^{k+\ell+2}}\), by the same formula and smoothness of the coefficients and profiles. Scaled derivatives here mean derivatives in all three variables after dividing coordinates by \(h\).

Let \(Z_h=W_h a-W_h^{\rm app}a\). This outgoing solution has zero Dirichlet trace and source \(-R_h\). Choose a smooth compactly supported vector field \(T\) agreeing with \(\partial_\theta\) on the cutoff support and near the edge, and tangent to the wall. By the exterior \(H^1\) bound and smooth-wall estimates,
\[
 \|T^k Z_h\|_{H^2(\text{fixed working ball}\,\cap\, G)}
             \le K_k h\|a\|_{C^{k+2}} .
\]
For the induction, the commutator \([L,T^k]\) is a sum of differential operators of order at most two with smooth bounded compactly supported coefficients applied to \(T^l Z_h\), \(l<k\). This follows by commuting \(T\) past the lower order-index terms, since a commutator of a smooth vector field with a second order operator has order at most two. All resulting functions for \(k\ge1\) have zero wall trace by tangency and vanish outside a fixed ball. The source estimates just proved apply to \(T^k R_h\). These arguments can be applied directly to the smooth solutions at fixed positive \(h\).

The \(H^2\) bound, three-dimensional \(C^{0,1/2}\) embedding and the zero wall trace give \(|T^k Z_h|\le K_k h^{3/2}\|a\|_{C^{k+2}}\) on boxes of scale \(h\) touching the edge. After rescaling, on smaller boxes the \(H^{J+4}\) norms of \(T^k Z_h\) in the scaled coordinates are bounded by \(K_k h^{3/2}\|a\|_{C^{k+q}}\). In detail, use the local Dirichlet estimate bounding \(H^{J+4}\) by the larger-box \(L^2\) norm and the \(H^{J+2}\) norm of the scaled right hand side. The latter includes \(h^2 T^k R_h\) and terms from the commutator. The first is bounded by \(K_k h^2\|a\|_{C^{k+J+4}}\) on scaled boxes. The commutator terms, after multiplication by \(h^2\), use at most two scaled derivatives of lower \(T^lZ_h\) with uniformly smooth scaled coefficients. Induction on \(k\) on nested boxes gives the assertion with the same \(q\) for all \(k\). The number of boxes and constants may depend on \(k\). Scaled Sobolev embedding controls all derivatives through \(J+1\) at the edge. Removing one power of \(h\) for the unscaled normal derivative while retaining the \(h^j\) for the \(j\) tangential derivatives proves (S5).

### S2c. Removing the jet error

Fix \(b=2J+1\) here as an iteration count. For smooth data \(g\) define
\[
       P_hg=W_h\sum_{\ell=0}^b(-\mathcal E_h)^\ell S_hg .
\]
Telescoping (S5) gives \(\mathcal J P_hg=g+D_hg\) and
\[
 \|D_hg\|_{C^k}\le K_k h\|g\|_{C^{k+Q}},\quad
 \|P_hg\|_{C^{J+2}(\text{tube})}\le K h^{-M}\|g\|_{C^Q},\quad
 \|L P_hg\|_2\le K\|g\|_{C^Q},\qquad Q=(b+1)q+M .
\]
For the first estimate the remainder contains \(S_h^{-1}(\mathcal E_h)^{b+1}S_h\) up to sign, with cost \(h^{-J}h^{(b+1)/2}=h\). The second and third estimates follow from (S6) and the source bound. All sources in \(L P_hg\) retain the same radial support at scale \(h\). The letter \(Q\) in the derivative count here is unrelated to the room.

Expand on the arclength circle in frequencies \(2\pi n/|\Gamma|\), with unit-modulus exponentials \(e_n\), and write \(\langle n\rangle=1+|n|\). Choose integers
\[
                B>Q+2,\qquad m>BM+Q+3 .
\]
For \(g=\sum_n g_n e_n\), define
\[
       \mathcal P_Hg=\sum_n P_{h_n}(g_n e_n),\qquad
                 h_n=H\langle n\rangle^{-B}.
\]
The \(C^{J+2}\) norms on the tube sum absolutely, bounded in sum by \(K H^{-M}\sum_n\langle n\rangle^{BM+Q}|g_n|\le K H^{-M}\|g\|_{H^m}\). Sources sum absolutely in \(L^2\) and the exterior solution converges locally in \(H^1\) by the bounded inverse. The defect \(\mathcal D_H=\mathcal J\mathcal P_H-\mathrm{Id}\) satisfies
\[
 \|\mathcal D_Hg\|_{H^m}
     \le K_m H\sum_n\langle n\rangle^{m+Q-B}|g_n|
     \le K'_m H\|g\|_{H^m}
\]
by (S5) with the finite correction and Cauchy–Schwarz. This estimates the full defect even though the output need not preserve the input frequency. Choose \(H_0\) so the last operator norm is below \(1/2\). Set \(Y_H=\mathcal P_H(\mathrm{Id}+\mathcal D_H)^{-1}g\). The inverse has \(H^m\) operator norm at most two. For each corrected input coefficient the source norm is at most \(K\langle n\rangle^{Q-m}\|g\|_{H^m}\). This proves all assertions of (S4).

## S3. From the jets to true readings

Let \(Y\) be a test solving \(LY=0\) near \(\Gamma\) on the smooth fluid side, with zero trace on \(\partial A_i\) there, smooth in that collar and having uniform bounds through the orders used in S2. Apply (S4) to \(g=\mathcal J Y\). Then \(Y-Y_H\) has all derivatives of total order at most \(J+1\) zero on \(\Gamma\). Indeed derivatives with no \(s\)-derivative vanish by the wall condition. Those with one are the prescribed jets and their \(\theta\)-derivatives. For two or more, differentiate the equation determining \(\partial_s^2\) from all other terms, whose principal derivatives involve at most one \(s\)-derivative. Induct on the number of \(s\)-derivatives, using the vanishing derivatives of \(L(Y-Y_H)\) through order \(J-1\) at the edge and the available \(C^{J+2}\) regularity. Consequently
\[
        |Y-Y_H|+|\nabla(Y-Y_H)|\le K_Y H^{-M}d^{J+1}                    \tag{S7}
\]
near the edge by Taylor's formula. This estimate holds without requiring the sources to vanish in a full neighborhood of the edge.

Put \(\gamma=(J+1-p)/(4M)>0\). Choose a geometric sequence of scales \(H\) between \(R^{2\gamma}\) and \(R^\gamma\), with fixed ratio strictly exceeding \(c_2/c_1\). There are \(N\ge c\log(1/R)\) of them for small \(R\). Average the solutions \(Y_H\) at those scales, obtaining \(\overline Y\). In this section the overline on \(Y\) denotes this average. For each fixed \(n\) the corresponding \(N\) source supports are disjoint by (S4), hence the \(L^2\) norm of the average at that \(n\) is at most \(K_Y N^{-1/2}\langle n\rangle^{-2}\). Summing in \(n\) gives
\[
  \|L\overline Y\|_2\le K_Y(\log(1/R))^{-1/2},\qquad
  |Y-\overline Y|+|\nabla(Y-\overline Y)|
                    \le K_Y R^{-2\gamma M}d^{J+1}.                     \tag{S8}
\]
All averaged sources lie on the \(E\) side up to measure zero.

To apply this construction, pull the two totals to the same initial smooth exterior \(G_{A_i}\). Use the map from the initial physical configuration to the final one obtained by composing the final reference deformation with the inverse initial deformation. It is the identity on \(E\) and \(\Sigma\) by the tapered support construction. Write \(\widetilde U_f\) for the pulled-back total and \(W=\widetilde U_f-U_i\). This difference has zero trace on the entire physical wall, is outgoing, and satisfies
\[
         \|W\|_{L^2(E\cap B_D)}\le K\tau                               \tag{S9}
\]
on a fixed working ball, by (G2) for the two physical totals and their common envelope total \(Z\). It has trace \(\chi_f-\chi_i\) on \(\Sigma\).

Truncate on a sphere strictly beyond the support of every deformation and source. Use the complex bilinear truncated Helmholtz form \(a_i\) for the true smooth exterior of \(A_i\), with the outgoing Dirichlet to Neumann operator subtracted on the sphere. With \(a_f^\#\) the pulled-back form from the final exterior, the exact weak identity is
\[
        a_i(W,V)=(a_i-a_f^\#)(\widetilde U_f,V)=:\ell(V)                \tag{S10}
\]
for every \(H^1\) test of zero physical wall trace. Indeed both inhomogeneous sphere functionals for the incident wave are identical. No linearization is used. The difference contains only volume gradient and mass terms. Its coefficient differences are bounded in modulus by
\[
                  K\sum_\mu \mathbf1_{\{d\le K r_\mu\}}
                                      \|h_\mu\|_{C^1}.                \tag{S11}
\]
To see this, in the reference chart the extension is linear in height and its first derivative is bounded by a fixed constant times the \(C^1\) height norm, using vanishing at the edge and taper width proportional to edge distance. The support for each summand is in the indicated tube, also in the initial coordinates by uniform bi-Lipschitz bounds. The derivative of the transition map minus the identity is the difference of the two reference deformation derivatives times the initial inverse derivative. The determinant and inverse matrix expressions defining the pulled-back coefficients are Lipschitz on the safe chart. This proves (S11), with no need for an estimate of individual intermediate shapes. The pulled-back final total has bounded \(H^1\) norm on the working ball by the compact-family bounds.

Take the test \(Y\) as above, defined also globally on the truncated fluid with zero physical wall trace. From (S1), (S8), (S10), (S11) and Cauchy–Schwarz,
\[
 \begin{split}
 |\ell(Y-\overline Y)|
    &\le K_Y R^{-2\gamma M}\sum_\mu r_\mu^{J+1}\|h_\mu\|_{C^1}\\
    &\le K_Y\tau R^{J+1-p-2\gamma M}
      =K_Y\tau R^{(J+1-p)/2}.
 \end{split}
\]
Since \(\overline Y\) is outgoing, the symmetry of the sphere operator gives
\[
     \ell(\overline Y)=\int_E W\,L\overline Y,\qquad
     |\ell(\overline Y)|\le K_Y\tau(\log(1/R))^{-1/2}
\]
by (S9). This proves the corresponding bound for \(a_i(W,Y)\).

For far-field readings take the mathematical test \(Y=U_{A_i}(\cdot;-\omega,1)\). It has uniform smooth bounds near the edge for all \(\omega\) by the smooth wall and bounded incident lifts. Integration by parts in \(a_i(W,Y)\) gives on the sphere \(\int(W\partial_rY-Y\partial_rW)\), since \(LY=0\) and \(W\) is outgoing. The outgoing part of \(Y\) cancels. The incident factor \(e^{-i\omega\cdot x}\) gives exactly \(F_f(\omega)-F_i(\omega)\) with the FF4 fundamental solution \(e^{i|x-y|}/(4\pi|x-y|)\). For a trace reading take the outgoing test \(LY=\psi\,\delta_\Sigma\), \(Y=0\) on the true wall. It exists by the truncated inverse with a bounded trace functional. It is uniformly smooth in a collar of the edge since \(\psi\) has compact support in the open face, and the weak identity gives \(a_i(W,Y)=\int_\Sigma\psi(\chi_f-\chi_i)\). This proves (S2). The first weak assertion in (S3) follows by density of such \(\psi\) and the uniform \(L^2\) bound from (G1).

## S4. Weak continuity for both Robin components

We detail the passage to the second assertion of (S3). Take any subsequence of endpoint pairs. Compactness permits a further subsequence along which both geometries converge smoothly, necessarily to the same limit because the changes are supported where \(y_{\rm ref}\le R\). The operators \(C\) and the face \(\Sigma\) are fixed. Let \(z\) solve the current room problem with Robin datum \(h\in L^2(\Sigma)\), zero on \(I\), for each of these configurations. For fixed \(h\), the pulled-back solutions converge in \(H^1\) to the limit solution by operator-norm continuity of the variational inverses. Their traces converge in \(L^2(\Sigma)\).

In fact these traces converge in \(H^1(\Sigma)\), with zero extension to the other face of \(\partial E\). To verify this, their Neumann data \(h-C\gamma z\) converge in \(L^2(\Sigma)\). Approximate the limiting data in \(L^2\) by a smooth function supported inside \(\Sigma\). In each room solve \((-\Delta+1)\widetilde z=2z\), using this approximating Neumann datum and zero on \(I\). The difference \(z-\widetilde z\) is small in \(H^1\) by coercivity for the shifted mixed equation, and its trace is small in \(H^1(\Sigma)\) by the mixed Rellich estimate in G2, uniformly for sufficiently late terms. For each fixed approximating datum the functions \(\widetilde z\) are bounded in \(H^2\) uniformly by the reflected mixed estimate in G2 near the edge and smooth Neumann lifts away from it. Hence their traces are precompact in \(H^1(\Sigma)\) by compact trace of first derivatives after smooth pullback to a common room. This proves precompactness of the original traces and therefore their convergence to the same limit. Their \(H^1\) zero extensions converge in the same way by vanishing on the rim.

For each component, write \(\chi^{(1)},\chi^{(2)}\) for the real and imaginary parts of the physical trace on the current geometry. The reverse pairing in G5 is
\[
 \int_\Sigma h(\chi^{(j)}-t_j)=
       \int_\Sigma (\gamma z)\big(d_j+C\chi^{(j)}\big),
 \qquad
 d_1+i d_2=(T_+\widetilde\chi)|_\Sigma .
\]
Here \(\widetilde\chi\) is zero-extended to \(\partial E\), and \(T_+\) uses the normal into \(E\). Separate real and imaginary parts by the outgoing and incoming maps \(T_+\widetilde\chi,T_-\overline{\widetilde\chi}\), and move each map bilinearly onto the zero extension of \(\gamma z\). By (G4) the resulting test functions converge strongly in \(L^2\) at both endpoints to the same limits. The term with \(C\) has the same property by boundedness and bilinear symmetry. Subtract the endpoint identities and divide by \(\tau\). Each normalized \(\chi\) is bounded in \(L^2\), and the normalized difference is weakly null by S3. This proves the desired weak limit of the normalized difference of the two \(t_j\), first on the further subsequence and hence on the whole sequence. It proves (S3) without claiming that either individual normalized endpoint trace is weakly zero.

## S5. A single dyadic level for the coded directions

Now use (C3), so \(J_c=C_*-i\,\mathrm{Id}\) is compact on \(L^2(\Sigma)\). We use \(J_c\) for the impedance correction to avoid confusion with the jet order in S2. On the same state write \(B=\gamma\mathcal R\) for the local Robin-to-trace operator and
\[
     \Phi_*=\|t\|^2+\Im\langle t,J_c t\rangle,\qquad
     \Phi_0=\|t+BJ_c t\|^2
\]
as in the encoded-step comparison. These formulas are for the simultaneous objective and monitor at one geometry. The forms for the local problem on a common reference room give operator-norm continuity of \(B:L^2(\Sigma)\to L^2(\Sigma)\) under the smooth convergence just used in S4. The difference of the two quantities is
\[
   \Phi_0-\Phi_*=2\Re\langle t,BJ_c t\rangle+\|BJ_c t\|^2
                                    -\Im\langle t,J_c t\rangle .
\]
It follows from (S3) that for any endpoints satisfying (S1) with \(\tau=\max(\sqrt{\Phi_{*,i}},\sqrt{\Phi_{*,f}})\),
\[
             (\Phi_0-\Phi_*)_f-(\Phi_0-\Phi_*)_i=o(\tau^2).              \tag{S12}
\]
Indeed normalize both \(t\)'s by \(\tau\), use boundedness from (R1), and pass to a subsequence on which both are weakly convergent to the same limit and both \(B\)'s converge in operator norm to the same operator. Compactness of \(J_c\) gives strong convergence of the corresponding normalized correction terms to the same limit. Each displayed scalar pairing therefore has equal limits at both ends.

Consider an attempted series of stretches of (C8) steps at initial \(\tau=\sqrt{\Phi_{*,i}}\to0\), with the hypotheses of P1 of the encoded-step comparison, including \(r\to0\), \(\beta(D_0-E_*)>(2P+3)\kappa\) and the favorable half-remainder bound. Use the stated normalization in the coding manuscript by \(1/\max(1,\|h_{\rm raw,ref}\|_{C^1})\) after transfer to the reference wall. Suppose all step starts are in a common compact smooth family with positive chart margin, as are the endpoints. Stop each stretch at the first fixed factor decrease
\(\Phi_{*,f}\le\xi\Phi_{*,i}\), \(0<\xi<1\).
We show this cannot occur for arbitrarily small initial \(\tau\).

At each step start \(\tau_{\rm cur}>\sqrt{\xi}\,\tau\). The raw speed norm in the reference chart is at most \(K r^{-1}n^6\) by (C8) and uniform transfer. Its normalized gain satisfies
\[
            u\ge c\,\tau r^{2+E_*}n^{-P-7}\ge c'\tau r^5 .
\]
Indeed \(n\le K r^{-2(D_0-E_*)/(2P+3)}\), and \(2+E_*+2(P+7)(D_0-E_*)/(2P+3)<5\) for the \(P>20\) in (C3). Constants may depend on \(\xi\). The arbitrary scales within a stretch need not be comparable. With step parameter \(0<q\le C u\), P4 of the encoded-step proof gives an actual decrease at least \(qu/2\) for sufficiently small starting levels. The reference increment has \(C^1\) norm at most \(q\) and is supported in \(y_{\rm ref}\le K r\). Thus summing the actual decreases gives
\[
               \sum_{\rm steps}(K r)^5
                         \|\Delta w\|_{C^1}\le K'\tau .
\]
The largest of the radii \(K r\) tends to zero by the shrinking-scale hypothesis. Consequently these endpoints satisfy (S1) with \(p=5\).

On the other hand, (P1) for some fixed \(a<1\) gives
\[
   (\Phi_0-\Phi_*)_f-(\Phi_0-\Phi_*)_i
       \ \ge\ (1-a)(\Phi_{*,i}-\Phi_{*,f})
       \ \ge\ (1-a)(1-\xi)\tau^2 ,
\]
contradicting (S12). This proves that even a **single fixed relative decrease** cannot be sustained arbitrarily near zero by the specified shrinking moment updates under their uniform prior assumptions. The result permits isolated successful steps, and says nothing against positive-error descent by other velocities. A path using other directions would have to account for the decrease of the local quantity as well as the coded one. The transfer calculation does not construct a path or a physical counterexample.


# Confinement of the full physical error and a necessary budget for one level

Work under (S1), with the same incident field, fixed envelope, room, reference chart and compact smooth family. Write $s$ for distance on $\Sigma$ from the seam, $\chi$ for the complex physical trace, or equivalently its real pair. All $L^2$ norms on faces use true area measure.

The following strengthens (S2). For every fixed $0<a<1$ and $0<\eta<1-a$,
$$
 \|F_f-F_i\|_\infty\le C_\eta\tau R^{(1-\eta)/2},
 \qquad
 \|\chi_f-\chi_i\|_{L^2(s>R^a)}
              \le C_{a,\eta}\tau R^{(1-a-\eta)/2}.                 \tag{K1}
$$
In the first estimate any $0<\eta<1$ works. The second estimate is in operator norm against the whole unit ball of $L^2$ tests on the indicated shrinking complement. Constants can depend on $p,C_0$. There is no lower bound required for the smallest active scale. 

If $C=i\,\mathrm{Id}+J_c$ with compact $J_c$, in particular for (C3), every level satisfying (S1) obeys
$$
 \Phi_i-\Phi_f
  =4\!\left(\|\mathbf1_{s\le R^a}\chi_i\|_2^2-
             \|\mathbf1_{s\le R^a}\chi_f\|_2^2\right)+o(\tau^2).
                                                                    \tag{K2}
$$
Thus for a fixed relative decrease $\Phi_f\le \xi\Phi_i$ with $0\le\xi<1$, at least $(1-\xi)/4-o(1)$ of the initial loss in units of $\Phi_i$ must already occur as squared physical trace inside **every** one of these collars. Equivalently, if even one such normalized squared trace stays below $(1-\xi)/4$ by a fixed amount, any decomposition achieving that relative decrease with maximum radius $R\to0$ must have $\sum_\mu r_\mu^p\|h_\mu\|_{C^1}/\sqrt{\Phi_i}\to\infty$ for every fixed finite $p\ge0$. These conclusions allow arbitrary signs and sizes of the individual changes within (S1), not just moment tests.

## K1. The dual gain on exterior volume sources

Use (S9)–(S11). If $f$ is supported in $E$ at distance at most $C H$ from the edge, then
$$
             \left|\int_E W f\right|\le C'\tau H^{1/2}\|f\|_2.     \tag{K3}
$$
In fact solve the outgoing Dirichlet problem on $E$ with forcing $f$ and zero trace. The $H^1$ norm of its solution $z$ in the working truncation is $O(H\|f\|_2)$. In the dual estimate a test with zero trace has $L^2$ norm in this collar bounded by $C H$ times its $H^1$ norm by integrating from a face in flattened quadrant coordinates. Apply the bounded inverse of the truncated form from G2 on the full dual space. By G2 the local $H^2$ bound up to the boundary is $O(\|f\|_2)$. The multiplicative trace estimate applied to the first derivatives gives $\|\partial_n z\|_{L^2(\partial E)}\le C H^{1/2}\|f\|_2$. Pair with $W$ by Green's identity using symmetry on the truncating sphere. The trace of $W$ is zero on $M\Sigma$ and equals $\chi_f-\chi_i$ on $\Sigma$, giving (K3) by (G1).

## K2. Uniform control of jets for tests approaching the edge

Take $l=R^a$ and $H=R^{1-\eta}$. We need (S4) uniformly on a new class of input jets. The label $L$ below still denotes $-\Delta-1$. The $l$-scaled angular norm is
$$
          |v|_{k,l}^2=\sum_{j=0}^k\|(l\partial_\theta)^j v\|_2^2
$$
on the arclength circle, with the same notation when the $L^2$ norm also includes $s,y$ of S2. Let $S_l$ multiply jet component $j$ by $l^j$. For an arbitrary integer $J$ we can prescribe $\mathcal JY_H=g$ as in S2 with
$$
 \|LY_H\|_2\le C|S_l g|_{m,l},\qquad
 \operatorname{supp}(LY_H)\subset\overline E\cap\{d\le C H\},\qquad
 \|Y_H\|_{C^{J+2}(\mathrm{tube})}\le C H^{-(J+4)}|S_l g|_{m,l},       \tag{K4}
$$
for some fixed integer $m$. Here $d$ and the tube use the physical coordinates of S2. Only small $R$ is needed. We give the rescaled construction because using the unscaled high angular norms of $g$ in (S4) would not suffice.

For $0<h\le H$ use $W_h v$ from S2b. It has right hand side of $L^2$ norm $\le C|v|_{0,l}$ supported in the exterior sector at $d\asymp h$. As before the approximation with profiles $P_j$ has exactly the requested scaled jet, but cut it off now at a fixed small multiple of $l$ by $\chi_0(d/l)$ with $\chi_0=1$ near zero. We claim for a fixed $q=J+10$,
$$
 |(S_h\mathcal J W_h-\mathrm{Id})v|_{k,l}
       \le C_k (h/l)^{1/2}|v|_{k+q,l}.                             \tag{K5}
$$

Indeed for the residual $R_h$ of this approximation,
$$
                  |R_h|_{k,l}\le C_k(h/l)|v|_{k+2,l}.
$$
Put $z=d/h$. Transverse principal errors and first order errors without angular derivatives are bounded by $C(1+z)^{-2}$ times the amplitudes, the mass term by $Ch(1+z)^{-1}$. Their transverse $L^2$ cost is $O(h)$. One angular derivative on the amplitudes costs $l^{-1}$ and the accompanying transverse first derivative has profile $O((1+z)^{-2})$. Two angular derivatives give $O(h l^{-2}(1+z)^{-1})$, at transverse $L^2$ cost $O((h/l)^2\sqrt{1+\log(l/h)})$. Differentiating the cutoff contributes at most $O(h^2/l^3)$ on $d\asymp l$, at cost $O((h/l)^2)$. Applying $(l\partial_\theta)^k$ preserves coefficient bounds and uses at most $k+2$ scaled derivatives. On $d\le C h$, for any fixed transverse order $i$, further scaled transverse derivatives $h\partial_s,h\partial_y$ of the residual preserve the bound $C_{i,k} l^{-1}|v|_{k+2,l}$ in $L^\infty_{s,y}L^2_\theta$. This follows from the profiles and the transverse principal block being constant on the edge for all $\theta$.

Write $Z_h$ for true solution minus approximation. As in S2b, with $T=\partial_\theta$ extended smoothly and tangentially,
$$
 \|(lT)^k Z_h\|_{H^2(\mathrm{working\ ball}\cap G)}
                 \le C_k(h/l)|v|_{k+2,l}.                           \tag{K6}
$$
This uses the smooth exterior estimate, commuting the compactly supported tangential field. Lower commutator terms involve at most two derivatives of lower powers with bounded coefficients since $l\le1$.

Fix $0<\epsilon<1$ so small that $h^{-\epsilon}\le(l/h)^{1/2}$ for all $h\le H$, possible since $1-\eta>a$. Apply the two-dimensional embedding $H^2\hookrightarrow C^{0,1-\epsilon}$ on a fixed half rectangle, first at each $\theta$, then integrate squares. Zero wall trace and (K6) give
$$
 \sup_{d\le Ch}\|(l\partial_\theta)^k Z_h(s,y,\cdot)\|_{L^2_\theta}
        \le C_k h^{1-\epsilon}(h/l)|v|_{k+2,l}.
$$
Rescale only the transverse variables by $h$. The scaled $L^2_\theta H^2_{\rm trans}$ norm of $(l\partial_\theta)^k Z_h$ is bounded by $C_k h^{1-\epsilon}(h/l)|v|_{k+2,l}$ by (K6) for second derivatives (gaining $h$), the last display for order zero and interpolation. Use the equation with transverse principal block on nested half disks at each $\theta$, then integrate in $\theta$. To pass to $H^{j+2}$ use the transverse $H^j$ norm of the scaled source. Its residual part costs $C_{j,k}h^2/l$ times $|v|_{k+2,l}$. The mixed terms use one extra scaled angular derivative and transverse order $j+1$, the pure angular terms two extra and transverse order $j$, with bounded factors since $h/l\le1$. Commuting $(l\partial_\theta)^k$ through the transverse coefficients also gives transverse order $j+2$ with strictly fewer angular derivatives. Induct on transverse order and within each order on $k$, shrinking disks finitely many times. At order $j+2$ the bound is $C_{j,k}h^{1-\epsilon}(h/l)|v|_{k+3+j,l}$, since for $j=1$ at most $k+4$ scaled derivatives occur and for $j\ge2$ the count is at most $\max(k+1+3+j-1,k+2+3+j-2,k+2)$ apart from the lower $k$ terms. Use order $J+3$ and transverse embedding for point derivatives through order $J+1$, losing a factor $h^{-1}$ in $S_h\mathcal J$. This proves (K5).

We also have $\|W_h v\|_{C^{J+2}(\mathrm{tube})}\le C h^{-M}|v|_{M,l}$, $M=J+4$, from the ordinary three-dimensional $H^{M+2}$ estimate as in (S6), since $h\le l$. Use $b=2J+1$ as in S2c, now with
$$
 P_h w=W_h\sum_{i=0}^b(-\mathcal E_h)^i S_h S_l^{-1} w,
 \qquad\mathcal E_h=S_h\mathcal J W_h-\mathrm{Id}.
$$
The residual of $S_l\mathcal J P_h-\mathrm{Id}$ has norm at most $C_k(h/l)|w|_{k+Q,l}$ in $|\cdot|_{k,l}$, by telescoping and $(l/h)^J(h/l)^{(b+1)/2}=h/l$, with $Q=(b+1)q+M$. The source of $P_h$ costs $C|w|_{Q,l}$ in $L^2$ and its $C^{J+2}$ cost is $\le C h^{-M}|w|_{Q,l}$.

Group angular Fourier modes into dyadic blocks $w_n$ where $2^n\le1+l|\xi|<2^{n+1}$, $n\ge0$, with $\xi$ the angular frequency. Use $h_n=H2^{-Bn}$ with $B>Q+2$ and $m>BM+Q+3$. The defect of $S_l\mathcal J\sum_n P_{h_n}w_n$ from $w$ has $|\cdot|_{m,l}$ norm at most
$$
  C_m (H/l) \sum_{n\ge0}2^{(Q-B)n}|w_n|_{m,l}
             \le C_m'(H/l)|w|_{m,l}.
$$
The bound uses scaled $L^2$ derivatives on whole blocks, so no factor for the number of frequencies enters. The inverse has norm at most two for small $R$. Use the corrected input for the target $S_l g$. Absolute summation by the choice of $m$ gives (K4). The source vanishes in the sector next to the buried face, so all derivatives of the equation needed for the zero-jet induction in S3 vanish at the rim.

## K3. Tests of the whole face outside the enlarged collar

In the smooth exterior of the initial material take the outgoing S3 test $Y$ with $LY=\psi\delta_\Sigma$, where $\|\psi\|_2\le1$ and $\psi$ is supported at face distances at least $l$ from the seam. Then
$$
 |S_l\mathcal JY|_{m,l}\le C_m l^{-1/2},\qquad
 \|Y\|_{C^{J+2}(d<c l)}\le C_J l^{-J-3}.                            \tag{K7}
$$
To see the first assertion split $\psi$ into dyadic pieces supported at face distances $D$ to $2D$ for $l\le D$ small, with a last piece away from the edge. Each corresponding solution $Y_D$ has $H^1$ norm on the working ball at most $C\sqrt D\|\psi_D\|_2$ for the near pieces. Indeed the dual test has zero wall values, so its $L^2$ norm in the tube of radius $C D$ is at most $C'D$ times the $H^1$ norm by transverse integration. The rescaled trace inequality there gives the factor $\sqrt D$ on this part of $\Sigma$. Use the bounded exterior inverse. On $d<c'D$ the field is homogeneous and has $L^2$ norm $\le C D^{3/2}\|\psi_D\|_2$ again by vanishing on the wall. Cover the edge by boxes of size comparable with $D$, bounded overlap also after a small enlargement. On these boxes, uniform smooth-wall estimates in rescaled variables bound each fixed derivative of the rescaled solution in supremum norm by $C D^{-3/2}$ times its physical $L^2$ norm in the enlarged box. Thus derivatives of order $j+1+k$ restricted to the edge cost $C D^{-j-1-k}D^{1/2}\|\psi_D\|_2$ in angular $L^2$ by squaring, integrating on the segments and summing. Multiplication by $l^{j+k}$ and geometric summation give (K7). The second bound follows by the same box estimates without integrating. The last piece uses fixed-scale estimates. For far-field tests of S3 both right sides in (K7) may be replaced by fixed constants.

Use (K4) with $g=\mathcal JY$. Put $A_l=l^{-1/2}$ for the face tests and $A_l=1$ for the far-field tests. From (K3) we have $|\ell(Y_H)|\le C\tau\sqrt H A_l$. In the whole tube $d\le K R<c l$ the jet argument of S3 gives
$$
           |Y-Y_H|+|\nabla(Y-Y_H)|\le C A_l H^{-M}d^{J+1}
$$
by (K4), (K7). Apply (S10)–(S11) as in S3 to get $|\ell(Y-Y_H)|\le C A_l \tau H^{-M}R^{J+1-p}$. Choose $J$ large enough that $J+1-p-(1-\eta)(J+4)\ge (1-\eta)/2$. This proves (K1) by duality and the S3 far-field identity.

## K4. Relative decrease

Use (D3), proved below, for the two physical quadratures at the endpoints. Pass to any subsequence, then a further subsequence where both normalized $t$'s have the same weak limit by (S3), and likewise the two normalized $\chi$'s. The normalized remainders $(t-2\chi)/\tau$ from (D3) are precompact in $L^2$ and therefore converge strongly to a common limit. The correction $J_c$ is compact. Expanding the squared norms and pairing weak and strong limits gives
$$
    \Phi_i-\Phi_f=4(\|\chi_i\|_2^2-\|\chi_f\|_2^2)+o(\tau^2)
$$
on every such subsequence, hence on the full sequence. The difference of the squared norms outside the enlarged collar is $o(\tau^2)$ by (K1) and (G1). This proves (K2) and the stated consequences by contradiction on a bounded-budget subsequence. The argument does not assume that the error of either endpoint has an asymptotic profile on one scale.

## D2. A compact remainder for the actual traces

In fact the comparison to the physical trace is stronger than norm equivalence for concentrating errors. With the real vector \(\chi\) included in the complex trace space,
\[
                    \|t-2\chi\|_{H^{1/2}(\Sigma)^2}\le K\tau.           \tag{D3}
\]
We prove this using (G2) and the jumps (G5). Write \(w=v_1+i v_2,\ F=t_1+i t_2\) and use physical complex quantities temporarily. The fields
\[
          W_Q=w-U_A,\qquad W_E=Z-U_A
\]
have combined local \(L^2\) norm \(O(\tau)\), zero physical wall values, and value and directional derivative jumps \(F,-CF\) on \(\Sigma\), with normal pointing from \(Q\) to \(E\). Write \(\chi_c=U_A|_\Sigma\).

Here are coordinates for reflection, also used below for the real increment. Extend the smooth face \(\Sigma\) across \(\Gamma\). Use its geodesic coordinates \((x,\theta)\) near the edge and signed normal distance \(y\) pointing into \(Q\). The physical wall is \(x=B(y,\theta)\), with \(B(0,\theta)=B_y(0,\theta)=0\) by orthogonality. Put \(s=x-B(y,\theta)\). Thus the true fluid is \(s>0\), the interface is \(y=0\), and \(y>0\) is the room side. On \(y=0\) the variable \(s\) agrees with the fixed face distance. The coordinates on \(s=0,\ y>0\) specify the \(y,\theta\) in (D1). The metric is the identity at \(s=y=0\), and the \(y\)-direction is orthogonal to the other two on the entire open face \(y=0\), with unit length there. Interior face patches away from the edge use ordinary normal coordinates to \(\Sigma\).

Reflect \(W_E\) into \(y>0\) by replacing \(y\) by \(-y\), denoting the result by \(Y\). Let \(A_+,A_-\) be the divergence-form principal matrices for \(W_Q,Y\), respectively, including the volume density, and \(m_+,m_-\) their mass coefficients. On reflection the normal-tangential entries change sign, and these entries vanish at \(y=0\). It follows that
\[
                    |A_+-A_-|\le K y .
\]
All coefficients are smooth up to \(y=0\) on their individual sides. The reflected field satisfies
\[
             \|y\nabla Y\|_{L^2(\text{smaller patch})}\le K\tau .
\]
Indeed test its homogeneous equation locally with \(y^2\eta^2\bar Y\), where \(\eta\) is a cutoff for the patch. This test vanishes on \(y=0\) and on the physical face \(s=0\) when present. Ellipticity, Cauchy–Schwarz with absorption and the \(L^2\) bound yield the assertion.

For \(S=W_Q+Y\) use \(A_+,m_+\) in the weak equation. Its right hand side consists of the interface term \(-CF\) with surface density, the bulk gradient term with \((A_+-A_-)\nabla Y\) and a mass term with \((m_+-m_-)Y\). The interface sign follows because reflection reverses the normal derivative from the \(E\) side. This weak identity follows by adding the two weak identities against reflected tests, zero on the physical wall. Thus the right hand side has local dual norm bounded by \(K\tau\) on \(H^1\) tests vanishing on the physical wall, by the weighted estimate, (R1) and the trace inequality. Test with a further cutoff squared times \(\bar S\). The cutoff-gradient and mass terms are bounded using \(\|S\|_2\le K\tau\) and absorption of the localized gradient. This gives an \(H^1\) bound \(K\tau\) on the smaller patch, including at the interface. Its trace is \(F-2\chi_c\). A finite cover proves the \(H^{1/2}(\Sigma)\) estimate for this complex trace difference. Finally each \(\Im v_j\) has \(H^1\) norm \(O(\tau)\) by (G2). Taking real and imaginary parts of \(F\) and adding those small traces proves (D3) for the two separate components.


# A real local descent step when the physical error concentrates at the seam

Author calculation for CR VI. This is an alternative to radial moments that kill the leading local response. It gives a fixed relative gain and all-order motion costs under a testable hypothesis on the actual physical traces. It also identifies which part of the error cannot be removed by a bounded finite collection of these increments. Existence of a family meeting the concentration hypothesis is not asserted.

## D1. Setup and statement

Use a compact smooth one-room family as in G7, the same fixed envelope \(O\), \(E,\Sigma,\Gamma\), one safe reference chart for buried heights and the same unit plane wave. Let \(C=i\,\mathrm{Id}+J\) with \(J\) compact and with the positivity and symmetry required for (G1)–(G3). In particular the single coded impedance of (C3) is allowed. Let \(t=(t_1,t_2)\) be the complex auxiliary traces, \(\Phi=\langle t,Ht\rangle\) the fixed objective, and \(\tau=\sqrt\Phi\). Here \(\langle a,b\rangle=\sum_j\int\overline{a_j}b_j\). The physical trace vector is
\[
            \chi=(\Re U_A|_\Sigma,\Im U_A|_\Sigma)\in L^2(\Sigma;\mathbb R^2).
\]
Use the actual exterior pressure \(g=sG(\theta)+O(s^{2-1/16})\) of (R4), with \(s\) the face distance to \(\Gamma\) in \(\Sigma\), \(\theta\) arclength on \(\Gamma\), and \(G\in\mathbb R^2\) smooth. No global nonvanishing or spanning assumption on \(G\) is required. Write \(dS_\Sigma=j(s,\theta)\,ds\,d\theta\), with \(j(0,\theta)=1\), in a small fixed collar \(0<s<s_0\).

Take any sequence of such configurations with \(\tau>0,\ \tau\to0\), and a scale \(r\to0\) with \(r=\tau^{o(1)}\), meaning \(\log r/\log\tau\to0\). Use the rescaling
\[
      \mathcal D_r f(x,\theta)=\sqrt{r\,j(rx,\theta)}\,f(rx,\theta)
          \quad(0<x<s_0/r)
\]
and zero outside the indicated interval. It preserves the \(L^2\) norm on the collar. By (G1), \(X_r=\mathcal D_r\chi/\tau\) is bounded, so pass to a subsequence where
\[
            X_r\rightharpoonup X
        \quad\text{in }\mathcal H=L^2((0,\infty)\times\Gamma;\mathbb R^2).
\]
All assertions refer to this subsequence. Let \(\Pi_G\) be pointwise projection onto the real span of \(G(\theta)\), zero where \(G=0\). Put \(a=\|\Pi_GX\|_{\mathcal H}\).

For every fixed smooth real profile \(P\) with compact support inside \((0,\infty)\times\Gamma\), use the actual buried normal speed
\[
 h(y,\theta)=\tau r^{-3/2}P(y/r,\theta),\qquad
 K_P(x,\theta)=\frac{G(\theta)}{\pi}\int_0^\infty
                     \frac{xy}{x^2+y^2}P(y,\theta)\,dy .                  \tag{D1}
\]
Here \(y\) on the buried wall is the smooth coordinate defined in D2, positive into the buried side. The speed is measured out of the room. Convert this speed to a reference height increment by the exact first-variation change of coordinates, and take the whole increment once, as a finite step in that chart. Denote the new objective by \(\Phi'\). Then
\[
 \begin{split}
 \|\Delta w\|_{C^m}&\le C_{P,m}\tau r^{-3/2-m}=\tau^{1-o(1)}
                    \ \text{as an upper bound for each fixed }m,\\
 \frac{\Phi'}{\Phi}
      &\longrightarrow 1-8(X,K_P)_{\mathcal H}+4\|K_P\|_{\mathcal H}^2\\
      &=1-4a^2+4\|\Pi_GX-K_P\|_{\mathcal H}^2 .                         \tag{D2}
 \end{split}
\]
The closure of the response profiles \(K_P\) is the range of \(\Pi_G\). Consequently \(a\le1/2\), the infimum of the limiting ratios is \(1-4a^2\), and a strict limiting gain is possible whenever \(a>0\). For \(a>1/(2\sqrt2)\) a single fixed profile suffices for an actual halving on every sufficiently late member of the sequence. This is a costed sufficient condition on an actual sequence, without a claim that the construction in the prompt supplies it.

## D2. A compact remainder for the actual traces

In fact the comparison to the physical trace is stronger than norm equivalence for concentrating errors. With the real vector \(\chi\) included in the complex trace space,
\[
                    \|t-2\chi\|_{H^{1/2}(\Sigma)^2}\le K\tau.           \tag{D3}
\]
We prove this using (G2) and the jumps (G5). Write \(w=v_1+i v_2,\ F=t_1+i t_2\) and use physical complex quantities temporarily. The fields
\[
          W_Q=w-U_A,\qquad W_E=Z-U_A
\]
have combined local \(L^2\) norm \(O(\tau)\), zero physical wall values, and value and directional derivative jumps \(F,-CF\) on \(\Sigma\), with normal pointing from \(Q\) to \(E\). Write \(\chi_c=U_A|_\Sigma\).

Here are coordinates for reflection, also used below for the real increment. Extend the smooth face \(\Sigma\) across \(\Gamma\). Use its geodesic coordinates \((x,\theta)\) near the edge and signed normal distance \(y\) pointing into \(Q\). The physical wall is \(x=B(y,\theta)\), with \(B(0,\theta)=B_y(0,\theta)=0\) by orthogonality. Put \(s=x-B(y,\theta)\). Thus the true fluid is \(s>0\), the interface is \(y=0\), and \(y>0\) is the room side. On \(y=0\) the variable \(s\) agrees with the fixed face distance. The coordinates on \(s=0,\ y>0\) specify the \(y,\theta\) in (D1). The metric is the identity at \(s=y=0\), and the \(y\)-direction is orthogonal to the other two on the entire open face \(y=0\), with unit length there. Interior face patches away from the edge use ordinary normal coordinates to \(\Sigma\).

Reflect \(W_E\) into \(y>0\) by replacing \(y\) by \(-y\), denoting the result by \(Y\). Let \(A_+,A_-\) be the divergence-form principal matrices for \(W_Q,Y\), respectively, including the volume density, and \(m_+,m_-\) their mass coefficients. On reflection the normal-tangential entries change sign, and these entries vanish at \(y=0\). It follows that
\[
                    |A_+-A_-|\le K y .
\]
All coefficients are smooth up to \(y=0\) on their individual sides. The reflected field satisfies
\[
             \|y\nabla Y\|_{L^2(\text{smaller patch})}\le K\tau .
\]
Indeed test its homogeneous equation locally with \(y^2\eta^2\bar Y\), where \(\eta\) is a cutoff for the patch. This test vanishes on \(y=0\) and on the physical face \(s=0\) when present. Ellipticity, Cauchy–Schwarz with absorption and the \(L^2\) bound yield the assertion.

For \(S=W_Q+Y\) use \(A_+,m_+\) in the weak equation. Its right hand side consists of the interface term \(-CF\) with surface density, the bulk gradient term with \((A_+-A_-)\nabla Y\) and a mass term with \((m_+-m_-)Y\). The interface sign follows because reflection reverses the normal derivative from the \(E\) side. This weak identity follows by adding the two weak identities against reflected tests, zero on the physical wall. Thus the right hand side has local dual norm bounded by \(K\tau\) on \(H^1\) tests vanishing on the physical wall, by the weighted estimate, (R1) and the trace inequality. Test with a further cutoff squared times \(\bar S\). The cutoff-gradient and mass terms are bounded using \(\|S\|_2\le K\tau\) and absorption of the localized gradient. This gives an \(H^1\) bound \(K\tau\) on the smaller patch, including at the interface. Its trace is \(F-2\chi_c\). A finite cover proves the \(H^{1/2}(\Sigma)\) estimate for this complex trace difference. Finally each \(\Im v_j\) has \(H^1\) norm \(O(\tau)\) by (G2). Taking real and imaginary parts of \(F\) and adding those small traces proves (D3) for the two separate components.

## D3. Physical normal data along the approaching sequence

Write \(b_A\) for the two real components of \(\partial_{\nu_Q} U_A|_I\). Uniformly for \(Y\) in a fixed compact subinterval of \((0,\infty)\),
\[
                        r^{-1} b_A(rY,\theta)\longrightarrow YG(\theta)
                                                                         \tag{D4}
\]
with any fixed finite number of \(Y,\theta\) derivatives. Indeed (G1) gives \(\|\chi\|_2\le K\tau\), and compact smooth geometry and smooth exterior regularity bound all fixed derivatives of this physical trace. Interpolation gives \(\|\chi\|_{C^k}\le K_k\tau^{1/2}\) for any fixed \(k\), using sufficiently many bounded derivatives. For example use scaled polynomial-reproducing averages as in (A7) of the angular proof on a two-dimensional box, with a one-sided box at the edge. The error at derivative \(k\) is \(O(l^{m-k})+O(\tau l^{-1-k})\), so \(l=\tau^{1/(m+1)}\), \(m\ge 2k+1\) suffice. At the edge \(b_A(0,\theta)=-\partial_s\chi(0,\theta)\), so division by \(r\) still leaves a quantity tending to zero in each fixed order.

To identify \(\partial_y b_A(0,\theta)\), take any smooth limit of a subsequence of the current geometries. Their true totals converge in smooth coordinates up to the physical wall on bounded sets by continuous exterior inversion after pullback and smooth-wall estimates. The limit coincides with \(Z\) in \(E\) by (G2). It therefore has zero gradient at the edge, since it vanishes on the two transverse physical and interface faces. The normal derivative on the open interface in these coordinates is \(-\partial_y U\), and its \(s\)-derivative at zero is \(G\) in the real two-component notation. The limiting derivative \(\partial_y b_A\) at the edge is \(-\partial_y\partial_s U\) there, since derivatives of the normal multiply the zero gradient. Hence it equals \(G\) for every subsequential limit, with all fixed angular derivatives by smooth convergence. Taylor expansion in \(y\) proves (D4). This argument uses the compact prior and a small-error sequence. It does not presume an independently specified continuation of \(Z\).

## D4. Actual change of the physical trace

On the reference graph use the increment \(\Delta w\) whose normal velocity at the current wall is (D1). It is obtained by composing with the graph parametrization and dividing by the dot product of the two normals as in the Robin proof. All conversion constants are uniformly bounded in each fixed order. Hence the estimate in (D2) for \(\Delta w\) holds. The finite update tends to zero in every such norm, retains the chart margin for sufficiently late members, and is supported at positive distance from the seam in each individual step. Its addition does not change any jet at the seam. The new geometries together with the starting sequence remain precompact in smooth coordinates with the same nondegenerate hypotheses. This conclusion concerns this particular sequence of single steps.

The true physical trace map has a quadratic remainder bounded by \(K\|\Delta w\|_{C^1}^2\) in \(L^2(\Sigma)\). Indeed pull back the true exterior Dirichlet problem using the reference taper and a fixed large sphere. The volume coefficients depend smoothly on the first derivative of the ambient map, with bounded first and second derivatives in the safe chart. The outgoing sphere functional is fixed. Invertibility on a neighborhood of the compact family gives uniform bounds on the first two derivatives by operator inversion. The trace to \(\Sigma\) is fixed. The remainder is \(O(\tau^2 r^{-5})=o(\tau)\). The derivative itself is the trace of the outgoing physical Eulerian derivative in \(G_A\) with wall datum \(-h b_A\) on \(I\), zero elsewhere, using complex notation for the two components of this datum. This follows by subtracting the transport derivative from the pulled derivative, differentiating on compact fluid subsets, and using the zero wall trace and normal speed at the boundary. The velocity extension is supported away from \(\Sigma\) for each increment. The outgoing condition applies to the complex derivative as a whole. Its real and imaginary parts individually need not be outgoing.

We compute that trace. Put
\[
              L_r(Y,\theta)=-P(Y,\theta)r^{-1} b_A(rY,\theta)
\]
as a complex datum via the two real components. It converges smoothly on its fixed compact support by (D4) to \(-Y P(Y,\theta) G(\theta)\) in the same notation. Let
\[
  B_r(S,Y,\theta)=\frac1\pi\int_{\mathbb R}
                  \frac{S}{S^2+(Y-z)^2}L_r(z,\theta)\,dz,\qquad S>0.
\]
This is the ordinary transverse harmonic extension. Its derivatives of transverse order \(\ell\) and any fixed angular order are bounded by \(K_\ell(1+(S^2+Y^2)^{1/2})^{-1-\ell}\), with constants also depending on the angular order. Away from the fixed support this follows directly by differentiation. On bounded sets smooth up-to-boundary bounds follow for instance by the one-variable Fourier representation with multiplier \(e^{-S|\xi|}\) and rapid decay of the transforms of the compact smooth data.

Use the approximation in \(G_A\)
\[
          V^{\rm app}=\tau r^{-1/2}\zeta(d)\,B_r(s/r,y/r,\theta),
           \qquad d=(s^2+y^2)^{1/2},
\]
with a fixed smooth cutoff equal to one near the edge and supported in the tube. It has exactly the prescribed derivative-problem boundary value for small \(r\). Since the true metric is Euclidean at the edge, the transverse principal error is \(O(d)\) times second derivatives, and the remaining terms have at most one transverse derivative with bounded coefficients. The transverse Laplacian of the uncut profile vanishes. With \(L=-\Delta-1\), this gives
\[
 |LV^{\rm app}|\le K\tau r^{-1/2}
       \left(r^{-1}(1+d/r)^{-2}+(1+d/r)^{-1}\right).
\]
Cutoff derivatives satisfy the same estimate. Therefore
\[
          \|s LV^{\rm app}\|_2\le K \tau r^{1/2}
                              (1+|\log r|)^{1/2}=o(\tau)
\]
by radial integration in the transverse plane. For an \(H^1\) test vanishing on the physical wall the norm of the test divided by \(s\) in this collar is controlled by its \(H^1\) norm, by the one-dimensional Hardy inequality along the \(s\)-fibers. One may localize first in the chart, using a cutoff on the outer part of a slightly larger collar. Thus \(LV^{\rm app}\) has dual norm \(o(\tau)\) on the physical Dirichlet test space. The outgoing inverse bounds the correction with zero wall trace in local \(H^1\) by \(o(\tau)\), hence also its trace on \(\Sigma\) in \(L^2\).

The trace of the approximation on \(y=0\), rescaled by \(\mathcal D_r\) and divided by \(\tau\), tends strongly to \(-K_P\) by (D4) and dominated convergence, using the integrable squared majorant \(K(1+x)^{-2}\). Off the collar its trace is zero for the cutoff chosen inside \(s_0\). Adding the exact nonlinear remainder proves
\[
       \mathcal D_r(\chi'-\chi)/\tau\longrightarrow -K_P
         \quad\text{strongly in }\mathcal H,\qquad
       \|(\chi'-\chi)|_{\Sigma\setminus\{s<s_0\}}\|_2=o(\tau).           \tag{D5}
\]
In unscaled \(L^2(\Sigma)\), this change divided by \(\tau\) is bounded and weakly null, by concentration in an arbitrarily small collar and the strong rescaled limit.

## D5. Simultaneous change of the fixed Robin objective

By (D5) and (G1) the new error is \(O(\tau^2)\) in the squared objective. The normalized change \((t'-t)/\tau\) is weakly null. This follows from S4 in the physical transfer proof applied to the endpoint geometries, because we have just proved the weak physical trace assertion required there. Equivalently the endpoint heights satisfy (S1) with a single term and \(p=3\), since its \(C^1\) norm is at most \(K\tau r^{-5/2}\), and \(\max(\sqrt{\Phi'},\tau)\asymp\tau\). Thus (D3) and compactness of \(H^{1/2}(\Sigma)\hookrightarrow L^2(\Sigma)\) yield the stronger estimate
\[
                     (t'-t)-2(\chi'-\chi)=o_{L^2}(\tau).              \tag{D6}
\]
Moreover \((t-2\chi)/\tau\) is precompact in \(L^2\) by (D3). Consequently its pairing with the normalized change of \(\chi\) tends to zero. With \(C=i\,\mathrm{Id}+J\), compactness of \(J\) gives
\[
               \Im\langle t',Jt'\rangle-\Im\langle t,Jt\rangle=o(\tau^2)
\]
by the weakly null difference and bounded normalized traces. Expanding the remaining squared norms with (D6) now gives
\[
                  \Phi'-\Phi=4(\|\chi'\|_2^2-\|\chi\|_2^2)+o(\tau^2).
\]
By (D5), the strong convergence of the rescaled changes and weak convergence of \(X_r\) give (D2), with the sign convention of (D1). All these equalities use the original fixed impedance for the actual update.

## D6. The attainable projection and the next step

We verify the real profile span. The map \(P\mapsto K_P\) is linear into \(\operatorname{ran}\Pi_G\). If \(Z\in\mathcal H\) is orthogonal to each \(K_P\), then for almost every \(\theta\)
\[
           \int_0^\infty
             \frac{x\, Z(x,\theta)\cdot G(\theta)}{x^2+y^2}\,dx=0
                         \quad\text{for every }y>0.
\]
Indeed first test against smooth functions of both variables supported away from \(y=0\). Fubini is justified by square integrability of the kernel in \(x\) uniformly on compact \(y\)-intervals. Continuity in positive \(y\) then gives the assertion for almost every \(\theta\). Write \(f(x)=Z(x,\theta)\cdot G(\theta)\) and take the finite signed measure \(d\mu=x f(x)(1+x^2)^{-1}dx\). At \(y=1\) its total mass vanishes. Using \((1+x^2)/(x^2+t)=1+(1-t)/(x^2+t)\) gives \(\int(x^2+t)^{-1}d\mu=0\) for all \(t>0\), by continuity also at \(t=1\). Differentiate at \(t=1\) to get vanishing of all positive powers of \((1+x^2)^{-1}\). The pushforward to \([0,1]\) annihilates polynomials and is zero by uniform polynomial approximation. Thus \(f=0\) almost everywhere. This proves the density claim. Nonnegativity of all actual limiting ratios then gives \(a\le1/2\).

If \(\ell^2=1-4a^2+4\|\Pi_GX-K_P\|^2>0\), the next rescaled weak profile at this same scale, with the new normalization, is exactly
\[
                 X_{\rm next}=(X-K_P)/\ell .
\]
This follows from (D5) and \(\sqrt{\Phi'}/\tau\to\ell\). In particular suppressing the parallel projection leaves a nonzero fraction \(1-4a^2\) when \(a<1/2\). More generally for any fixed finite sequence of profiles at this same scale, each step made with the current \(\tau\), if the intermediate ratios have positive limits, the total limiting ratio relative to the initial objective is
\[
     1-4a^2+4\left\|\Pi_GX-\sum_j\ell_j K_{P_j}\right\|^2 ,
\]
where \(\ell_j\) is the limit of the square root of the objective just before step \(j\), divided by the initial \(\tau\). This follows by summing (D5) in the initial normalization and the squared-norm changes of D5. The compact-family hypotheses hold for each such fixed finite number of motions by the smooth smallness in (D2). Thus a finite number of bounded profile choices at one scale cannot remove the orthogonal or unresolved part.

For example if \(a=1/2\), choosing profiles with \(K_P\) arbitrarily close to \(\Pi_G X\) gives arbitrarily small limiting ratios. One can also choose any fixed finite number of consecutive reductions by factors strictly smaller than \(1/2\) in the objective, with positive intermediate limits. Indeed when the current normalized parallel norm is \(1/2\), a profile with \(K_P\) sufficiently close to \(\tfrac12\Pi_G X_{\rm cur}\) gives a positive ratio near \(1/4\). The updated normalized parallel norm is again \(1/2\) by the displayed update formula. Repeat finitely. The selection is conditional on a sequence of actual starting geometries with this limiting property. It does not prove an infinite sequence of reductions from any one fixed starting geometry.

If an infinite trajectory were separately verified to have uniform halving steps with bounded profiles at scales \(r=\tau^{o(1)}\) and the stated chart margins, their height increments in every fixed \(C^m\) norm would be summable by (D2). The open issue is the existence and preservation of a sufficiently strong projected concentration of the actual errors along such a trajectory. No such concentration is inferred from small error alone.


# How a hypothetical exact wall responds to shrinking perturbations

Author calculation for CR Section VI. The question tested here is whether the localized real profiles necessarily generated from an exact physical solution contradict the motion budget. Under the explicit hypotheses below these perturbations have controlled nonlinear costs, including for angular oscillations with wavelengths of the order of their distance to the edge. No uniform high derivative bounds are assumed for the perturbed walls. The theorem starts at a hypothetical exact match and therefore cannot supply the missing first example.

## E1. The local assertion

Use the one-room physical geometry at \(k=1\) with its fixed envelope, true prescribed pressure and a fixed symmetric coercive-imaginary Robin operator \(C=R+iH\) as in (R1). Suppose that at a reference wall the objective is zero. Then the two initial room fields are the real phases of the true \(U_A\), by the physical equivalence. The true total is smooth up to its own wall, vanishes also on \(\Sigma\), and equals \(Z\) on the common exterior. In particular its gradient vanishes at the transverse edge. Denote by \(G(\theta)\in\mathbb R^2\) the linear coefficient of the pressure on \(\Sigma\), using edge arclength \(\theta\) and distance \(s\) into \(\Sigma\).

Use the coordinates of D2 in the physical profile proof, recalled here to set signs. Take the normal coordinate \(y\) to the extended face \(\Sigma\), positive into the room, with surface coordinates \(x,\theta\) on that face. Subtract the physical wall graph \(x=B(y,\theta)\) by writing \(s=x-B(y,\theta)\). The identities \(B=B_y=0\) at \(y=0\) follow by orthogonality. The true fluid is \(s>0\), the room locally \(s,y>0\), the buried wall \(s=0,y>0\), the interface \(y=0,s>0\). The metric is the identity on the edge and the \(y\)-direction is orthogonal to \(\Sigma\) with unit length there. Thus the outward room derivative on \(\Sigma\) is \(-\partial_y\). The real vector of outward room derivatives on \(I\) satisfies
\[
                        b(y,\theta)=y G(\theta)+O(y^2).                  \tag{E1}
\]
Indeed its value at zero vanishes. Its derivative at zero is \(-\partial_y\partial_sU_A\) in real components, since derivatives of the normal multiply the zero gradient. This is the derivative of the interface pressure. The expansion and all finite smooth bounds used at the base wall are consequences of regularity on the true smooth exterior.

Fix \(b_*>0\), finite \(K_*>0\) and \(\mu>0\). At scale \(0<r\ll1\) take a smooth real profile \(P_r(Y,\theta)\) compactly supported in \(0<Y<b_*\) and periodic in \(\theta\), satisfying
\[
  \|P_r\|_\infty+\|\partial_Y P_r\|_\infty+
           r\|\partial_\theta P_r\|_\infty\le K_*,
  \qquad \|Y G(\theta)P_r(Y,\theta)\|_{L^2(dY\,d\theta)}\ge\mu .          \tag{E2}
\]
The supports need not have a common positive clearance from \(Y=0\). Use the true reference height \(w=\epsilon h_r\), \(h_r=r P_r(y/r,\theta)\), positive out of the room, extended by zero elsewhere. Write \(t_r(\epsilon)\) for the two actual auxiliary traces on this graph and \(\Phi_r(\epsilon)\) for the same fixed objective. The actual physical trace on \(\Sigma\) is denoted by \(\chi_r(\epsilon)\) in real components.

There are constants \(r_0,\epsilon_0,c_0,K_0>0\) depending on the base configuration, operator and the fixed bounds in (E2) such that for \(0<r<r_0,\ |\epsilon|\le\epsilon_0\),
\[
 \begin{split}
 c_0 r^{5/2}\le\|t_r'(0)\|_2&\le K_0 r^{5/2},\\
 \|t_r''(\epsilon)\|_2+\|\chi_r''(\epsilon)\|_2
                                  &\le K_0 r^{5/2},\\
 \Phi_r(\epsilon)&=\epsilon^2 A_r+O(|\epsilon|^3r^5),\\
 \Phi_r'(\epsilon)&=2\epsilon A_r+O(\epsilon^2r^5),\qquad
                 c_1r^5\le A_r=\langle t_r'(0),Ht_r'(0)\rangle\le K_1r^5 .
 \end{split}                                                           \tag{E3}
\]
These estimates use only the scaled first derivatives in (E2) for the perturbations. For each fixed smooth perturbation the full motion towards \(\epsilon=0\) is legitimate. It has infinitely many successive halvings of the positive objective after reducing \(\epsilon_0\) if necessary. For each integer \(m\ge0\), the sum of the \(C^m\) norms of the reference increments along those halvings equals \(|\epsilon_{\rm start}|\|h_r\|_{C^m}\), finite for that fixed perturbation. This direction of the construction presupposes knowledge of the exact reference wall.

## E2. Uniform dual energy near the edge

Write \(d=(s^2+y^2)^{1/2}\) and use the fixed reference geometry. We need two test problems with \(L^2(\Sigma)\) datum \(f\). One is the room Robin problem for \(z\), zero on the buried face and datum \(f\) on \(\Sigma\). The other is the outgoing physical Dirichlet problem in \(G_A\) with volume distribution \(f\delta_\Sigma\) and zero physical wall trace. In a working ball containing the collar, each \(H^1\) norm is bounded by \(K\|f\|_2\) by the corresponding weak inverse and trace theorem, as in G2. For both tests we claim the stronger estimate
\[
              \|z\|_{H^1(d<r)}\le K r^{1/2}\|f\|_2 .                     \tag{E4}
\]
The actual integration regions here are the quadrant in the room and the half-plane section \(s>0\) in the physical problem.

Use polar angle measured from the positive \(s\) axis, hence the intervals \((0,\pi/2)\) or \((-\pi/2,\pi/2)\). The Dirichlet end at \(\pi/2\) in the first case and both Dirichlet ends in the second give angular Poincaré constant 1 in norm. For the first interval this also follows by even reflection at zero. Let \(I(r)\) be the integral of the flat energy \(|\partial_s z|^2+|\partial_y z|^2+|\partial_\theta z|^2\) over \(d<r\) using \(ds\,dy\,d\theta\). The volume norm of \(z\) is bounded by \(Kr\sqrt{I(r)}\). Its interface norm on \(0<s<r\) is at most \(K\sqrt r\sqrt{I(r)}\), by integrating the angular derivative from the zero end and then using \(d\le r\) in the radial integral.

Test with \(z\) times a radial cutoff approximating the indicator \(d<r\) and take real parts. The transverse metric errors including the density in the volume are bounded by \(Kr I(r)\), and in the radial flux by \(Kr^2 I'(r)\), since at the edge the metric is the identity. The main flux is bounded by \(rI'(r)/2\) by angular Poincaré and the product inequality between radial and angular energies. The interface source has \(L^2\) norm at most \(K\|f\|_2\), using \(f-C\gamma z\) in the room and \(f\) in the physical problem. For almost every small \(r\) this gives
\[
    (1-Kr-Kr^2)I(r)
       \le (r/2+Kr^2)I'(r)+K\|f\|_2\sqrt{r I(r)} .
\]
Where \(J=\sqrt I>0\) it follows that
\[
                J'(r)\ge(1/r-K)J(r)-K r^{-1/2}\|f\|_2 .
\]
Integrate after multiplication by \(e^{Kr}/r\) from \(r\) to a fixed small radius. The forcing costs at most \(K\|f\|_2 r^{-1/2}\) in that integral. The resulting estimate \(J(r)\le K r^{1/2}\|f\|_2\) is also valid on a possible initial interval where \(I=0\). This proves (E4).

## E3. Nonlinear terms in the actual graph chart

The reference taper of the Robin proof extends \(h_r\) times the wall normal with ambient derivative bounded by a constant depending on (E2), and with support inside \(d<K r\). Indeed \(|h_r|\le K y\) and the tube thickness is proportional to the edge distance there. The extension is zero near the interface for each fixed \(r\) because each profile has compact support in the open interval. Choose a uniform \(\epsilon_0\) giving a safe chart for the entire motion. The maps are ambient diffeomorphisms of the true exterior and leave \(\Sigma,E\) fixed. The partition, connectedness and room volume margins follow by this fixed chart.

For either the room problem or the true exterior problem pulled back to the base geometry let \(\mathcal A_\epsilon\) be the variational operator and \(v(\epsilon)\) the pulled field, subtracting a fixed incident lift if necessary to use a linear test space. For the physical total one can impose the fixed inhomogeneous sphere condition directly, so that the unknown has zero physical trace. For the room the load is fixed by the envelope. The only coefficient changes are in the bulk. Their sup norms for the first two parameter derivatives are bounded uniformly by the determinant and inverse formulas, and all are supported in \(d<Kr\). The starting inverses and the small operator norm change give uniformly bounded inverses on the whole parameter interval. These arguments only use uniform first derivatives of the ambient extensions.

By the vanishing value and gradient at the edge, the base solution has \(H^1\) norm \(O(r^2)\) on \(d<Kr\), since its gradient is \(O(r)\) and the tube volume is \(O(r^2)\). Subtraction of the variational identities yields a global \(H^1\) difference \(O(|\epsilon|r^2)\), using the working ball in the physical problem. Thus \(\|v(\epsilon)\|_{H^1(d<Kr)}\le K r^2\). Differentiating the inverse equation gives
\[
       \mathcal A_\epsilon v'=-\mathcal A_\epsilon'v,\qquad
       \mathcal A_\epsilon v''=-2\mathcal A_\epsilon'v'
                                         -\mathcal A_\epsilon''v ,
\]
whence the global \(H^1\) norms of \(v',v''\) are bounded by \(Kr^2\).

To estimate their traces, move \((\mathcal A_\epsilon-\mathcal A_0)v'\) or \((\mathcal A_\epsilon-\mathcal A_0)v''\) to the right. Every resulting functional is bounded on a test \(z\) by \(Kr^2\|z\|_{H^1(d<Kr)}\). Use the bilinear symmetry of the fixed base room form or physical truncated outgoing form, and use the corresponding tests in (E4). This bounds the trace pairings against arbitrary \(f\) by \(Kr^{5/2}\|f\|_2\). It proves the upper bounds in (E3), also for first derivatives throughout the interval. In particular the quadratic Taylor remainder in either trace is at most \(K\epsilon^2 r^{5/2}\), including when the profiles have large high derivatives.

## E4. Lower bound by rescaling one small angular patch

Suppose the first lower bound in (E3) fails along \(r\to0\). Let \(V_r\) be the room Eulerian derivative at the base in direction \(h_r\). It is obtained from the pulled derivative by subtracting the ambient velocity dotted with the gradient of the base fields. This gives \(\|V_r\|_{H^1(Q)}\le Kr^2\), since on the tube the velocity is \(O(r)\) with bounded first derivative and the initial fields have \(O(r)\) gradients and bounded second derivatives. The derivative solves
\[
    (-\Delta-1)V_r=0,\qquad V_r|_I=-h_r b,\qquad
    \partial_n V_r|_\Sigma=-C\gamma V_r,\qquad \gamma V_r=t_r'(0).
\]
Indeed differentiate on each compact interior set, use the material derivative of the zero wall value, and differentiate the unchanged interface variational condition where the ambient velocity vanishes. In particular these equations hold on all interior patches of the open faces. The hypothetical failure gives
\[
                 \|\gamma V_r\|_2=o(r^{5/2}),\qquad
                 \|\partial_n V_r|_\Sigma\|_2=o(r^{5/2}).
\]

For an edge center \(\theta_0\) define the scaled box field
\[
     \widehat V_r(S,Y,T)=r^{-2}V_r(r S,rY,\theta_0+rT),\qquad
     0<S,Y<b_*+1,\quad |T|<1 .
\]
The average in \(\theta_0\) of its squared gradient norm in this fixed box is bounded. Indeed the change of variables costs \(r^{-5}\) for the gradient integral, and each original angle is counted over an interval of centers of length \(2r\), which gives \(K r^{-4}\|\nabla V_r\|_2^2\le K\). The average squared trace norm on \(Y=0\) is \(o(1)\), by the factor \(K r^{-5}\|\gamma V_r\|_2^2\) after the same averaging. The outward normal derivative in the scaled metric on \(Y=0\) is \(r^{-1}\partial_n V_r\) in original coordinates. Its squared norm is at most \(K r^{-4}\|\partial_n V_r|_\Sigma\|_2^2=o(1)\), even without averaging.

By (E2) there is a set of centers of measure bounded below on which
\(\int_0^{b_*}|Y G(\theta_0) P_r(Y,\theta_0)|^2dY\)
is bounded below by a fixed positive constant. This follows by using the uniform upper bound on the integrand and the total lower bound. Choose centers from this set with bounded scaled gradient norm and vanishing scaled trace norm on \(Y=0\), using the average estimates and Chebyshev's inequality. Pass to a subsequence with the centers converging to \(\theta_*\). The functions \(P_r(Y,\theta_0+rT)\) have uniform Lipschitz bounds in the fixed box by (E2), so converge along a further subsequence uniformly on its closure to a continuous \(P_\infty(Y,T)\). On \(S=0\), (E1) gives uniform convergence of the scaled boundary data to
\[
                    -Y G(\theta_*)P_\infty(Y,T).
\]
This limit is nonzero as a function on the face by the center condition at \(T=0\) and continuity.

The bounded gradient and bounded \(S=0\) trace give a uniform full \(H^1\) bound on \(\widehat V_r\) by normal integration. Take a weak limit. The metrics converge smoothly in the scaled box to the Euclidean one, and the mass term has a factor \(r^2\). The limit is harmonic, with zero value and zero conormal on the open \(Y=0\) face, using the trace and normal derivative bounds in the weak equation on test patches meeting only that face. Extension by zero and interior analyticity imply that it vanishes in the entire box. This contradicts the nonzero trace on \(S=0\). The argument proves the uniform lower bound for the two-component norm, with no restriction on the angular pattern other than (E2).

## E5. Actual cost and compatibility with the profile test

Since \(t_r(0)=0\), the first two derivative estimates of (E3), positivity of \(H\), and the quadratic norm formula yield the two expansions in (E3), with the indicated uniform coefficient bounds. Shrinking \(\epsilon_0\) once more makes \(\Phi_r\) strictly increasing with \(|\epsilon|\) on each side of zero. Every positive level there has a unique halved level between it and zero. Repetition gives a sequence converging to zero by the uniform quadratic comparison at that fixed \(r\). The asserted height cost follows by telescoping the monotone scalar amplitudes times the fixed smooth function \(h_r\).

For a fixed profile \(P\) independent of \(r\) satisfying (E2), one can identify the leading shape explicitly. Take the same rescaling \(\mathcal D_r\) as in D1, and \(K_P\) as in (D1). Then
\[
 \frac{\mathcal D_r\chi_r'(0)}{r^{5/2}}\to-K_P,\qquad
 \frac{\mathcal D_r t_r'(0)}{r^{5/2}}\to-2K_P                              \tag{E5}
\]
strongly in \(L^2\), with the unscaled trace norms outside the collar \(o(r^{5/2})\).

Here is the computation for (E5). In the transverse half-plane \(S>0\) extend \(-P(Y,\theta)b(rY,\theta)/r\) at \(S=0\) harmonically by the Poisson kernel \(S/(\pi(S^2+(Y-z)^2))\), integrating in \(z\). For the physical derivative extend the datum by zero to \(Y<0\). For the room derivative extend it evenly to \(Y<0\), making the normal derivative at \(Y=0\) zero. Denote the resulting profiles by \(B_r\) in the respective problems. The smooth fixed support away from \(Y=0\) and (E1) give uniform smooth bounds, and each transverse derivative of order \(l\) decays as \(O((1+(S^2+Y^2)^{1/2})^{-1-l})\) by the half-plane formula. Use the approximation
\[
                     r^2\zeta(d)B_r(s/r,y/r,\theta)
\]
with \(\zeta=1\) near zero supported in the coordinate tube. It has precisely the Dirichlet data of the corresponding Eulerian derivative on the physical wall or the buried face. Its bulk Helmholtz residual is bounded by
\(K r\big((1+d/r)^{-2}+r(1+d/r)^{-1}\big)\)
by transverse harmonicity and the \(O(d)\) transverse metric errors. After multiplication by \(s\) its \(L^2\) norm is \(O(r^3\sqrt{1+|\log r|})\) by radial integration. Hardy's inequality along \(s\) therefore bounds the residual in the zero-wall or zero-buried-face test dual by this same quantity, since the tests vanish at \(s=0\) in the corresponding collar. The correction this induces in the trace is \(o(r^{5/2})\) by the bounded inverses.

On \(y=0\) the two approximate traces equal the one-sided and doubled Poisson integrals, respectively. The rescaled limits after division by \(r^{5/2}\) are \(-K_P,-2K_P\) by (E1) and dominated convergence with squared majorant \(K(1+S)^{-2}\). Hence these two approximate traces divided by \(r^{5/2}\) are weakly null in the *unscaled* \(L^2(\Sigma)\) by concentration. In the room the true normal derivative of the approximation on \(y=0\) is zero, because the coordinate derivative is the true normal there up to sign and the profile and cutoff are even. Its remaining Robin datum is \(C\) applied to its trace. After division by \(r^{5/2}\) this is bounded and weakly null. The fixed room Robin inverse followed by trace into \(L^2(\Sigma)\) is compact, so the added trace correction tends to zero in the same normalization. This proves (E5). All fixed-domain derivative computations concern the actual reference fields at zero.

In particular for \(C=i\,\mathrm{Id}+J_c\) with \(J_c\) compact, (E3) and (E5) give, as \(r\to0,\ \epsilon\to0\) through positive \(\epsilon\),
\[
           \frac{\Phi_r(\epsilon)}{\epsilon^2 r^5}\longrightarrow
                        4\|K_P\|^2,\qquad
           \mathcal D_r\chi_r(\epsilon)/\sqrt{\Phi_r(\epsilon)}
                      \longrightarrow-\frac{K_P}{2\|K_P\|}.
\]
The limit norm is nonzero by (E3) and (E5). Every such fixed profile saturates the \(a=1/2\) threshold in (D2). To also meet \(r=\tau^{o(1)}\) in that theorem one can take \(\epsilon=\exp(-1/r)\), in which case the actual graph changes tend to zero smoothly at all fixed orders. If \(G\) is nonzero on some arc, nonempty choices satisfying (E2) with suitable constants exist by taking a nonzero bump there. The density in D6 gives a dense set of normalized parallel responses by varying the profiles.

Thus the tested local profile mechanism is compatible with a hypothetical exact solution. This is a conditional check, with the compactness-free perturbation bounds referring to the fixed smooth base and (E2). It neither proves such a base exists nor reconstructs it from small error at an arbitrary unrelated starting shape.


# A moving-collar obstruction for fixed radial profiles

This author calculation addresses the prospect of iterating the local profile step on one actual material. The result is a restriction on the support and the permitted velocity library in one reference height chart. It permits arbitrary signed amplitudes, any speed of approach to the rim and arbitrarily many overlapping annuli. It is independent of the half-remainder condition of (C8). The primary hypothesis is that an exact limiting wall must agree with the starting wall on some collar. The analytic positive arm in the edge analysis supplies one concrete setting. Two constructions conditional on an exact wall show ways the restriction ceases to apply.

## M1. Statement for an actual trajectory

Fix one true envelope and the same pure plane wave, with one safe reference graph chart for buried heights, fixed genuine pressure and fixed coercive-imaginary symmetric auxiliary operator. Let \(s>0\) be a smooth transverse coordinate into the starting buried face and \(\theta\) a periodic edge coordinate on \(\Gamma\). All displacements below are **increments of reference height**. A prescribed function of a freshly reparametrized wall need not be of this form.

Assume that a smooth limiting exact match in the chart would have height zero on a possibly small full collar of the edge. For example, take the circular configuration of Theorem A in the CR analytic-edge proof, and suppose the initial full wall is real analytic in a neighborhood of the circle. That theorem, including its last section on the forced side, yields precisely the required agreement for a legal mirror match. The positive arm fixes the analytic germ at the circle and the initial buried germ is its real analytic continuation. The use of that theorem in this example requires its full edge hypotheses. Mere agreement with a finite jet would not give this conclusion. The statements below also apply directly whenever the collar agreement is known by other means.

Suppose the actual error is positive at every finite state and tends to zero. Suppose the successive reference graphs have a smooth limit inside the safe chart, with the full one-room hypotheses retained and convergence at least in \(C^1\). By continuity of the exact variational inverse the limit has objective zero, hence is a physical match by the two-way equivalence. In particular its height vanishes near the seam by the above assumption. Take a proposed tail of the trajectory with increments
\[
          u_n(s,\theta)=a_n(\theta)P(s/r_n),\qquad r_n\to0,             \tag{M1}
\]
where \(P\ne0\) is a fixed real \(C_c^\infty(0,\infty)\) profile. No fixed angular shape or sign is imposed on the smooth real amplitudes \(a_n\). Suppose
\[
                \sum_n r_n^{-m}\|a_n\|_\infty<\infty
                           \quad\text{for every integer }m\ge0 .        \tag{M2}
\]
This follows from the all-order summable cost condition of CR because \(\partial_s^m u_n=r_n^{-m}a_n P^{(m)}(s/r_n)\), and no derivative of a nonzero compactly supported smooth profile is identically zero. Finitely many earlier arbitrary compactly supported increments off the seam are allowed.

Then for every sufficiently small **distinct** radius \(r\) used on this tail,
\[
                         \sum_{n:r_n=r}a_n(\theta)=0
                               \quad\text{for all }\theta .             \tag{M3}
\]
In particular a nonzero increment at each step with all late radii distinct is impossible. If repeated occurrences of each late radius are consecutive, strict objective decrease at every step is again impossible. The whole block would return to its starting graph, with exactly the same envelope, impedance, experiment and objective. Nonmonotone revisiting of a radius at separated times is a real exception.

There is a second version with finitely many jointly specified profiles \(P_j(s,\theta)\), compactly supported in \(a<s<b\), \(0<a<b<\infty\). Use
\[
            u_n(s,\theta)=\sum_{j=1}^N a_{nj}P_j(s/r_n,\theta)          \tag{M4}
\]
with real scalar amplitudes. Suppose there are \(N\) fixed continuous linear readings \(L_k\) on continuous functions of the angular variable, complexified by linearity, such that the determinant of the matrix
\[
           B_{kj}(z)=\int_{\mathbb R}e^{zx}
                           L_k\!\big(P_j(e^{-x},\cdot)\big)\,dx
\]
is not identically zero as an entire function of \(z\). Then the same conclusion holds separately for every coefficient in (M4), with (M2) for each \(a_{nj}\). In particular this covers a single fixed nonzero signed profile in both variables. Under the determinant hypothesis, summable all-order motion costs again imply the required coefficient condition. Indeed the profiles are linearly independent, as are their \(m\)-th transverse derivatives, since a linear combination annihilated by \(m\) derivatives would be a compactly supported polynomial in that variable. The finite-dimensional sup norm of these combinations controls each scalar coefficient. Apply this to \(r_n^m\partial_s^m u_n\) in the rescaled variable.

For either version one can also verify (M2) directly from a uniform cost per dyadic level if \(r_n=\tau_n^{o(1)}\), \(\tau_n=\sqrt{\Phi_n}\to0\). For example assume, on each level \(2^{-l-1}<\tau_n\le2^{-l}\), that \(\sum r_n^p\|u_n\|_{C^1}\le C 2^{-l}\) for some fixed \(p\ge0\). The amplitude norm is bounded by \(Cr_n\|u_n\|_{C^1}\). On each sufficiently late level the remaining factor \(r_n^{1-p-m}\) is at most \(2^{l/2}\) for any fixed \(m\). Summing proves (M2). This check does not by itself guarantee that the limit stays in the chart.

## M2. A division argument with no separation between scales

We prove the elementary analytic fact needed here. Let \(b_n\in\mathbb C,\ x_n\to+\infty\) satisfy \(\sum_n|b_n|e^{m x_n}<\infty\) for all integers \(m\ge0\). Then
\[
                      M(z)=\sum_n b_n e^{z x_n}
\]
converges normally on compact sets. Suppose \(D(z)M(z)=F(z)\) with \(D,F\) entire, \(D\not\equiv0\), and both bounded by \(K e^{K|z|}\). We claim all sufficiently large atoms have zero total coefficient.

First, \(M\) also has an exponential bound. Divide out any common zero at zero due to \(D\) by replacing \(D,F\) with \(D/z^l,F/z^l\), where \(l\) is the order of \(D\) at zero. These retain exponential bounds, and the new denominator has nonzero value there. On a circle of radius \(R\ge1\) use
\[
 \log^+|M|\le\log^+|F|+\log^-|D|,\qquad
                    \log^-|D|=\log^+|D|-\log|D|.
\]
The normalized integral of the last logarithm is bounded below by \(\log|D(0)|\) by subharmonicity. Zeros on a circle cause only integrable logarithmic singularities, or one may take nearby radii. Hence the circle average of \(\log^+|M|\) is bounded by \(K'(1+R)\). Applying the disk Poisson majorant to this subharmonic function on a circle with \(2|z|+1\le R\le2|z|+2\) gives \(|M(z)|\le K''e^{K''|z|}\), since the Poisson kernel inside the half-radius is bounded by three times the normalized average kernel. For a family of numerators with common exponential bounds and a single fixed denominator, the constants are uniform. After division by \(z^l\) this follows on the unit disk by the maximum principle.

To recover an atom at \(x_0\), for \(\epsilon>0\) write
\[
 \sum_n b_n e^{-(x_n-x_0)^2/(4\epsilon)}
       =\sqrt{\epsilon/\pi}\int_{\mathbb R}
                   e^{-\epsilon t^2-it x_0}M(it)\,dt .
\]
The identity follows by the elementary Gaussian Fourier integral and absolute summability. Shift to \(t-iR\) for \(R>0\). The vertical edges disappear by the exponential bound just proved and Gaussian decay for fixed \(\epsilon,R\). With \(|M(z)|\le C e^{K|z|}\), the modulus of the shifted integral including its prefactor is at most
\[
              2C\exp\big(-R(x_0-K)+\epsilon R^2+K^2/(4\epsilon)\big),
\]
by completing the square separately on both half-lines. For \(x_0>2K\) take \(R=(x_0-K)/(2\epsilon)\). The bound tends to zero as \(\epsilon\downarrow0\). On the left dominated convergence gives exactly the grouped atom coefficient. This proves the claim.

## M3. Application to the moving heights

Discard a finite prefix so that all supports of the remaining terms lie in the coordinate collar. Put \(x=-\log s\), \(x_n=-\log r_n\), and extend each of the profiles by zero outside its support. The tail sum of the increments vanishes for small \(s\) since the limiting height vanishes there and the finite prefix was supported off the edge. It also vanishes for \(s\) above a fixed finite number since all supports obey the upper collar bound. In \(x\) it is therefore compactly supported, with a uniform bound over \(\theta\) by (M2). Its bilateral Laplace transform has an exponential bound uniform in \(\theta\).

For (M1) the transform is exactly
\[
         F(z,\theta)=
          \left(\int_{\mathbb R}e^{zx}P(e^{-x})\,dx\right)
                     \sum_n a_n(\theta)e^{z x_n}.
\]
Exchange of sum and integration follows from (M2) and the fixed compact support of \(P(e^{-x})\). The first factor is a nonzero entire function of exponential type, since otherwise all its polynomial moments would vanish and polynomial approximation would force \(P=0\). Use M2 with this common denominator. The cutoff \(x_0>2K\) in that argument is independent of \(\theta\), which proves (M3).

For (M4) apply the \(L_k\)'s before taking the transform. The resulting equation is \(F=B M\) with \(M_j=\sum_n a_{nj}e^{z x_n}\). Multiply by the cofactor transpose. Every component of the result is an entire numerator with an exponential bound, and the common denominator \(\det B\) has the same type of bound by finite products and sums. M2 again applies. This uses exact summation of heights in one reference chart. An unquantified first-order comparison between charts cannot replace that summation.

## M4. Two limits of this obstruction

The following sharpness tests **assume** one exact reference wall exists with \(G\ne0\) on an arc. In this section \(G\) is the actual linear pressure coefficient and we use the hypotheses of the physical profile and anchor proofs, including \(C=i\,\mathrm{Id}+J_c\) with \(J_c\) compact. The tests are conditional and provide no initial matching wall. We work in the graph chart of the hypothetical exact wall, using the transverse variable denoted \(y\) in (D1) in place of \(s\) in (M1).

Choose a fixed nonnegative smooth \(P(Y,\theta)\) supported in a compact subinterval of \(0<Y<\infty\) and in the indicated arc, with \(YG P\) nonzero. For a height \(A P(y/r,\theta)\) let \(A/r\to0\) while \(r\to0\). By (E3), (E5) and compactness of \(J_c\), the physical fixed objective satisfies
\[
              \Phi(A P(\cdot/r,\cdot))=
                   (4\|K_P\|^2+o(1)) A^2r^3 ,                         \tag{M5}
\]
where
\[
              K_P(x,\theta)=\frac{G(\theta)}{\pi}
                        \int_0^\infty\frac{xY}{x^2+Y^2}P(Y,\theta)dY .
\]
The sign of \(A\) is immaterial in (M5). We also use its version for linear combinations of a fixed finite number of such profiles with uniformly bounded real coefficients, in which the leading vector is the corresponding linear combination of \(K_P\)'s. Here \(o(1)\) is an additive error in the normalized objective. Indeed the first derivative is linear in the height and the upper derivative estimates of E3 use only scaled first-derivative bounds, without the nondegenerate lower bound in (E2). Equivalently the pulled forms for finitely many scaled directions have uniformly bounded first and second coefficient derivatives on a common small parameter ball, with support in the same \(O(r)\) tube. Applying the argument of E3 to the first and mixed second derivatives bounds the resulting trace derivatives by \(K r^{5/2}\). Thus after factoring the amplitude \(A/r\), Taylor expansion and (E5) give the asserted version also with the first derivative in a bounded coefficient parameter. For the assertion with a parameter derivative, the first derivative of the trace in a unit profile direction differs from its value at the base by \(O((|A|/r) r^{5/2})\) by the mixed second derivative bound.

**Two profiles with dependent angular transforms and strictly decreasing radii.** Fix \(0<\lambda<2^{-1/3}\). Write \(D_\rho P(Y,\theta)=P(Y/\rho,\theta)\). Use the two profiles
\[
                  P_1=D_\lambda P-P,\qquad P_2=D_{\sqrt\lambda}P .
\]
Their angular Mellin columns are scalar entire multiples of the same angular vector, so every determinant for two readings vanishes identically. Let
\[
       r_n=\lambda^n r_0,\qquad A_n=r_n e^{-1/r_n},\qquad
                    w_n=A_nP(y/r_n,\theta).
\]
From \(w_n\) take first the increment \(A_n P_1(y/r_n,\theta)\), reaching \(A_nP(y/r_{n+1},\theta)\). Then take \((A_{n+1}-A_n) P_2(y/(\sqrt\lambda r_n),\theta)\), reaching \(w_{n+1}\). The radii used are strictly decreasing, and all fixed-order height costs sum by the rapid decay of \(A_n\). From (M5) the two objective ratios tend to \(\lambda^3<1/2\) and zero respectively. Each step is strictly positive in error at its endpoint for sufficiently small fixed \(r_0\), by (M5).

In this two-profile example the objective also decreases along each linear segment for sufficiently small \(r_0\). For the first segment, the limiting trace response in its normalized units is proportional to
\[
                 (1-t)K_P+t K_{D_\lambda P},\qquad 0\le t\le1 .
\]
The two vectors at each \((x,\theta)\) are nonnegative multiples of the same \(G(\theta)\). Wherever the first vector is nonzero, the second has strictly smaller positive modulus. Indeed the kernel in the second integral, after changing variables, is \(\lambda^2 xY/(x^2+\lambda^2Y^2)\), strictly smaller than \(xY/(x^2+Y^2)\). The derivative of the squared norm is strictly negative even at \(t=1\), where that derivative is maximal. The uniform first derivative version of (M5) proves strict decrease for the actual segment. The second segment is a monotone amplitude reduction on a fixed scale, covered by (E3). Every state is a legal graph perturbation in the base chart and the limit is the initially assumed exact wall. Taking a reference chart with a different base surface may change the profile formulas. These tests use one chosen chart for all displacements.

**One fixed profile with separated revisits, in the discrete test.** Take \(r_n=\exp(-\sqrt{n+n_0})\), \(A_n=3^{-(n+n_0)}\) for a large integer \(n_0\). Write
\(w_n=(-1)^n A_nP(y/r_n,\theta)\).
From \(w_n\) add \(w_{n+1}\), then subtract \(w_n\). This gives the two states \(w_n+w_{n+1}\), \(w_{n+1}\) by single-profile moves. The radii used in the first and second steps are \(r_{n+1}\) and \(r_n\), so the order is not monotone. Each late radius is visited twice and its total coefficient is zero. All fixed-order costs sum.

Since \(r_{n+1}/r_n\to1\), on the \(r_n\) scale the profile of the intermediate height divided by \((-1)^n A_n\) converges smoothly to \(2P/3\) on a common compact support away from zero. The scaled upper trace derivative estimate of E3 applied to the difference of profiles makes its normalized contribution tend to zero. Hence (M5) gives ratios tending to \(4/9\) and \(1/4\) for the two moves. For sufficiently large fixed \(n_0\) these are strict discrete halvings with positive endpoint errors. There is no assertion of monotonicity throughout the second segment in this example. This shows the need to distinguish the consecutive-block hypothesis from arbitrary revisiting, even for an all-order summable sequence.

These tests do not evade the physical problem by a new source or a change of impedance. Their missing input is exactly the existence of the assumed reference wall. They demonstrate why the support obstruction for a prescribed dictionary cannot decide that existence.


# What a fixed-envelope descent estimate cannot promise

Author calculation for CR Section VI. These obstructions concern a full neighborhood of a hypothetical physical zero. They do not exclude a selected path, an estimate on a smaller constrained family, or existence of that zero. CB stays OPEN.

## H1. Statements and coordinates

Take the CR one-room geometry. The legal material \(A\) has smooth connected boundary made up of the open buried wall \(I\), an edge \(\Gamma\), and the exposed face \(M\Sigma\), where \(M\) reverses \(x\). The connected bounded Lipschitz room \(Q=MA\setminus\overline A\) lies in \(x<0\). Its two smooth faces \(I,\Sigma\) meet orthogonally at the smooth closed edge. The exterior of the envelope has boundary \(\Sigma\cup M\Sigma\cup\Gamma\), and \(G_A\) consists of that exterior, \(\Sigma\) and \(Q\). Fix the envelope and the two real inputs \(g_1,g_2\in L^2(\Sigma)\) from its actual unit plane wave \(e^{iz}\) at \(k=1\). At least one is nonzero, since if the exterior pressure and value both vanished on an open patch, extension and continuation would contradict the incident wave at infinity. Fix \(C=R+iH\) with \(R,H\) real symmetric bounded on \(L^2(\Sigma)\) and \(H\ge c\,\mathrm{Id}\), \(c>0\), using complexification.

Use normal graph height over \(I\), positive in direction of the outward normal of \(Q\). For each integer \(r\ge1\) let \(X_r\) be the real closure of \(C_c^\infty(I)\) in \(C^r(\partial A)\) by zero extension, with a fixed equivalent norm from a finite smooth atlas. Write \(Q_u\) for the room at graph \(u\). For small \(u\) solve in \(Q_u\)
\[
 (-\Delta-1)v_j=0,\quad v_j|_{I_u}=0,\quad
 \partial_n v_j+C\gamma v_j=g_j\ \text{on }\Sigma,
\]
where \(n\) points out of the room and \(\gamma\) takes the trace. Put
\[
 T(u)=(\gamma v_1,\gamma v_2),\quad
 Y=L^2(\Sigma;\mathbb C)^2\text{ as a real Hilbert space},\quad
 (a,b)_Y=\Re\sum_j\int_\Sigma\overline{a_j} H b_j,\quad
 \Phi(u)=\|T(u)\|_Y^2.
\]
The imaginary part of the weak equation gives \(\Phi=-\Im\operatorname{tr}V\) with \(V_{ij}=\int_\Sigma g_i\gamma v_j\).

Suppose \(T(0)=0\). On a sufficiently small ball in \(X_r\) the following hold.

1. There is no other zero, even in the \(C^r\) completion.
2. Smooth legal perturbations \(u_i\to0\) in every \(C^m\) can have \(\Phi(u_i)>0\) and \(T(u_i)/\sqrt{\Phi(u_i)}\rightharpoonup0\) in \(Y\). In particular
\[
 \frac{\|V(u_i)\|}{\sqrt{\Phi(u_i)}}\longrightarrow0,\qquad
 \frac{\|D\Phi(u_i)\|_{X_r^*}}{\sqrt{\Phi(u_i)}}\longrightarrow0.        \tag{H1}
\]
Any fixed finite list of bounded real-linear trace readings, including the real and imaginary parts of pressure projections, obeys the same first limit.
3. There is **no** full-ball dyadic lower bound for the slope with summable inverse cost in this same \(X_r\) norm. More precisely, fix \(s_0>0,\ s_n=2^{-n}s_0\). One cannot have numbers \(m_n>0\) with
\[
 \|D\Phi(u)\|_{X_r^*}\ge m_n
      \quad(s_{n+1}\le\Phi(u)\le s_n),\qquad
 \sum_{n\ge n_0}\frac{s_n}{2m_n}<\infty                               \tag{H2}
\]
for every smooth compactly supported graph in that ball and every \(n\ge n_0\). This remains false on any smaller open ball centered at the zero. The claim is about derivative per unit reference-chart height, as in the cost test. For a continuous curve the best directional rate per unit such height is no larger than this dual norm. A smooth neighborhood imposing only a finite number of derivative bounds contains some \(X_r\) ball intersected with smooth perturbations for sufficiently large \(r\). Thus requiring a bound of this type there simultaneously for every \(r\) also fails.

## H2. Fixed graph space and compact derivative

Here are details ensuring that the slope is computed on one space, including perturbations approaching the edge. Take smooth normal coordinates \((p,t)\) on a tube of the entire physical wall, \(p\in\partial A\), with \(t\) outward from the room on \(I\). The part of the tube over \(I\) can be tapered by a positive smooth width \(a(p)\) on \(I\), proportional to the intrinsic distance to \(\Gamma\) near it, with bounded first derivatives and small everywhere, so that \(|t|\le2a(p)\) meets neither \(\overline\Sigma\) nor \(x=0\) for \(p\in I\). Indeed orthogonality gives a positive transverse angle to \(\Sigma\), and reflection of the smooth wall sends the tangent of \(I\) across the mirror to the other wall at the edge. In a normal section to the edge the two tangent lines are perpendicular and reflected, hence at \(45^\circ\) to the mirror. Compactness gives the required linear distance bounds near the edge and positive separation away from it. Use \(I\subset\{x<0\}\) here, as follows for this one-room geometry from \(I\subset B\) and \(M\)-symmetry of the plane \(x=0\). The edge itself lies on the mirror because the reflected room is in \(x>0\) and the two rooms share the given edge.

For \(\eta\) smooth, supported in \((-1,1)\), equal to one near zero, use the ambient map
\[
 (p,t)\longmapsto (p,t+\eta(t/a(p))u(p)),
\]
equal to the identity elsewhere. This perturbation depends linearly on \(u\) in Euclidean tubular coordinates and has \(C^1\) norm of its difference from identity bounded by \(K\|u\|_{C^1}\). Indeed \(|u(p)|/a(p)\le K\|\nabla_\tau u\|_\infty\) near the edge, and the estimate first for smooth compact support passes by closure. For merely Lipschitz heights vanishing at the edge the same formula is Lipschitz, by the derivative bounds off the edge and continuity there. For small norm the fiber maps are strictly increasing and bi-Lipschitz with uniform constants. They carry \(Q\) onto the desired graph room and leave \(\Sigma\) pointwise fixed. For smooth compact support they preserve the true smooth material and its connected exterior by ambient diffeomorphism. The modified buried face stays inside \(B\) there, since the tube can also be chosen disjoint from \(\partial B\) by the same separation, and its reflection stays inside \(A\) on the opposite side. Thus the envelope really is fixed. The volume of the room remains positive.

The variational form on \(H^1(Q)\) with zero \(I\)-trace after pullback has bulk coefficients \(\det J\,J^{-1}J^{-T},-\det J\), \(J\) the ambient derivative, and unchanged boundary form \(\int_\Sigma(C\gamma v)\overline{\gamma z}\). At zero it is invertible. Indeed it differs from the shifted coercive bulk operator by compact terms using both bulk and boundary compactness into \(L^2\). In its kernel, the imaginary part makes the \(\Sigma\)-trace zero, and then the Cauchy data on any interior patch vanish. Extension by zero and Helmholtz continuation in the connected room prove uniqueness. This argument needs no spectral restriction. The pulled coefficients are analytic in a small \(X_1\) ball as \(L^\infty\) functions, by the matrix inverse series. The inverse form operator is analytic and bounded there by the Neumann series on a smaller ball. Explicitly if its value at the origin is denoted by \(A_0^{-1}\), it suffices to have \(\|A_0^{-1}(A_u-A_0)\|<1/2\). The pressure forcing after pullback is fixed.

It follows that \(T\) is real analytic on that ball. Each \(DT(u):X_1\to Y\) is compact, factoring through the bounded derivative into \(H^1(Q)^2\) followed by compact trace into \(L^2(\Sigma)^2\). In particular
\[
 \|T(u)-T(0)-DT(0)u\|_Y\le K\|u\|_{X_1}^2,\qquad
 \|DT(u)-DT(0)\|_{X_1\to Y}\le K\|u\|_{X_1}.                           \tag{H3}
\]
These bounds follow by differentiating the volume coefficients twice and using \(D A^{-1}=-A^{-1}(D A)A^{-1}\) under the above uniform inverse bound. They hold by restriction in each \(X_r\). No estimate here inverts \(DT\).

## H3. Uniqueness of the zero within the graph ball

Suppose two small heights \(u,v\) have zero cost. On \(\Sigma\) the two pairs of room fields have the same Cauchy data, with zero value and normal data \(g_j\). Their room intersection is the graph room for \(\min(u,v)\). This follows fiber by fiber in the tapered tube, where the room lies at \(t<u(p)\) or \(t<v(p)\), and elsewhere the rooms agree. The minimum is Lipschitz with small Lipschitz norm, so H2 gives connectedness and a Lipschitz graph room, also at the edge. Extension by zero across an interior \(\Sigma\)-patch applied to the differences gives equality on the entire intersection.

If \(u>v\) somewhere, take a component field \(z\) in \(Q_u\) with \(g_j\ne0\). It has zero trace on \(I_u\) and on the lower graph for \(\min(u,v)\). For the second assertion use equality of the fields on the intersection wherever \(v<u\) and the original zero trace elsewhere. More explicitly, along almost every normal fiber the \(H^1\) fields have continuous one-dimensional representatives. They agree below the lesser graph and vanish at their respective upper endpoints, proving the asserted value also at equality fibers. Define
\[
 D=\{(p,t):p\in I,\quad \min(u(p),v(p))<t<u(p)\}.
\]
We do not assume this lens has a Lipschitz boundary. Cut \(z\) to \(D\), extending by zero in the remainder of \(Q_u\), and denote the result by \(Z_D\). It is \(H^1(Q_u)\), with gradient \(\mathbf1_D\nabla z\). Indeed one can subtract from \(z\) its restriction to the Lipschitz intersection extended by zero, using the zero trace on the interior cut and the weak derivative formula for tests compactly supported in \(Q_u\). This also shows its trace on \(\Sigma\) is zero since every interior patch there has a common collar. Its trace on \(I_u\) is zero by the fiber values at the upper endpoints, using the graph trace formula. Consequently \(Z_D\) is admissible as a test in the variational equation and
\[
 \int_D|\nabla z|^2=\int_D |z|^2 .
\]
On each nonempty fiber the Dirichlet endpoint values and the one-dimensional fundamental theorem give
\[
 \int_D |z|^2\le K\|u-v\|_\infty^2\int_D|\nabla z|^2,
\]
where \(K\) is a uniform bound for the ratio of tubular densities. The graph radius can be chosen to make the multiplier less than 1. Then \(z=0\) in a nonempty open subset of \(Q_u\), contradicting \(g_j\ne0\) by continuation. Interchange \(u,v\) for the other sign. This proves uniqueness even when the comparison slice degenerates over an arbitrary contact set.

## H4. Oscillations invisible to any fixed finite trace list

Write \(L_0=DT(0)\). Its restriction to real \(C_c^\infty(J)\) for any nonempty open patch \(J\Subset I\) is injective. Indeed take a velocity \(h\) with support there. Let \(\dot v_j\) denote the derivative of the pulled-back field and \(X\) the ambient velocity from H2. The Eulerian derivative \(v'_j=\dot v_j-X\cdot\nabla v_j\) is in \(H^1\) since the field is smooth near this support by interior and smooth Dirichlet regularity. It satisfies the homogeneous Helmholtz equation in the room by differentiating on compact interior sets in the original coordinates. It has trace \(-h\partial_N v_j\) on \(I\) by the pulled-back zero trace. On a neighborhood of \(\Sigma\) the deformation is the identity, so the differentiated weak boundary equation has homogeneous Robin data with \(\gamma v'_j=(L_0h)_j\). Thus \(L_0h=0\) forces both \(v'_j=0\) by Cauchy uniqueness. If \(h\) were nonzero on a subpatch the original component with \(g_j\ne0\) would vanish with its normal derivative there, impossible by continuation. This proves injectivity and infinite rank.

Choose \(h_i\) smooth of compact support in \(J\), with \(y_i=L_0 h_i\) orthonormal in the real Hilbert space \(Y\). At each step impose orthogonality to previous vectors and, if desired, annihilation by a fixed finite list of real-linear trace functionals. Even restriction to a prescribed shrinking nonempty subpatch at each step leaves infinitely many choices by injectivity and finite codimension. Normalize the output. These are genuine concentrated perturbations. For disjoint subpatches, for instance, the previously imposed constraints are still just finitely many linear equations at each step.

Take \(a_i>0\) so small that \(a_i\|h_i\|_{C^i}\to0\) and \(a_i\|h_i\|_{C^1}^2\to0\). By (H3),
\[
 T(a_i h_i)=a_i(y_i+o_Y(1)),\qquad \sqrt{\Phi(a_i h_i)}=a_i(1+o(1)).
\]
Thus \(u_i=a_i h_i\to0\) smoothly and the normalized outputs are weakly null. Moreover
\[
 D\Phi(u)[h]=2(T(u),DT(u)h)_Y .
\]
The unit ball of \(X_1\) has relatively compact \(L_0\)-image. Pairing against the bounded weakly null outputs converges uniformly to zero on this image by finite nets. The derivative convergence in (H3) then proves (H1) first in \(X_1^*\) and by restriction for all \(r\). At this smoothly convergent sequence the change to normal velocities on the current graph has uniformly bounded constants at every fixed order. In fact a reference speed \(h\) gives current normal component \(h\,N_0\cdot N_u\) under graph identification. The dot product tends smoothly to one. For smooth compactly supported velocities the tangential part of a parametrization contributes zero to the shape derivative. Equivalently differentiate the inverse normal projection onto the reference wall to recover height speed from current normal speed by division by this dot product. Thus the slope obstruction in (H1) also holds for these current graph speeds.

## H5. Failure of every summable whole-ball slope bound

Here the distinction between the motion norm and stronger priors matters. Fix \(r\), and let a ball about zero in \(X_r\) be given, small enough for H2 and H3. Work inside a closed smaller ball of radius \(3b>0\) centered at zero. In fixed chart coordinates \(y\) around an interior point \(p_0\) of \(I\), take bumps
\[
 u_N(y)=c_N N^{-r}\rho(N(y-y_0)),
\]
where \(\rho\in C_c^\infty(\mathbb R^2;\mathbb R)\) has a nonzero derivative of order \(r\). Extend by zero. Choose \(c_N>0\) making \(\|u_N\|_{X_r}=b\), possible with \(c_N\) bounded above and below by fixed multiples of \(b\) for large \(N\). Then \(0<\Phi(u_N)\to0\).

Indeed the pulled coefficients differ from the original ones only over a tube of volume tending to zero, with uniformly bounded \(L^\infty\) difference. For each unperturbed component \(v_j\) the dual norm of \((A_{u_N}-A_0)v_j\) is bounded by a fixed constant times the \(H^1\) integral norm of \(v_j\) over that tube, which tends to zero by absolute continuity. Apply the uniform inverse bound in H2 and the trace theorem. This argument includes \(r=1\), when the coefficient sup difference need not tend to zero. Strict positivity is H3.

Suppose (H2) holds for all the smooth compactly supported heights in the ball. Define \(q>0\), continuous on \((0,\infty)\), with
\[
 q(s)\ge m_n^{-1}\quad(s\in[s_{n+1},s_n],\ n\ge n_0),\qquad
 \psi(s)=\int_0^s q(t)\,dt<\infty .
\]
For instance linearly interpolate the node values \(q(s_n)=m_n^{-1}+m_{n-1}^{-1}\) for \(n>n_0\), with \(q(s_{n_0})=m_{n_0}^{-1}\), and continue constantly above \(s_{n_0}\). Integrability at zero follows from (H2) since the adjacent dyadic lengths differ only by a factor of two. The continuous nonnegative function \(J(u)=\psi(\Phi(u))\) is \(C^1\) where positive and satisfies \(\|DJ(u)\|_{X_r^*}\ge1\) at every point of the open ball with \(0<\Phi(u)<s_{n_0}\). The estimate first holds on smooth compactly supported graphs by the chain rule and (H2), then on their completion by continuity of the derivative away from zero.

For completeness, on a complete metric space a continuous nonnegative function \(J\) and point \(x_0\) admit a point \(x_*\) with
\[
 J(x_*)\le J(x_0),\qquad
 d(x_*,x_0)\le 2J(x_0),\qquad
 J(y)\ge J(x_*)-\tfrac12 d(y,x_*)\quad\text{for every }y.
\]
To prove this set \(S(x)=\{y:J(y)+d(y,x)/2\le J(x)\}\). Choose \(x_{j+1}\in S(x_j)\) so that its value is within \(2^{-j}\) of the infimum on that set. The sets are closed and nested by the triangle inequality. The total distance is at most \(2J(x_0)\) by telescoping. The limit belongs to every set. Any \(y\in S(x_*)\) belongs to every earlier set, so \(J(y)\ge J(x_*)\) by the choices, forcing \(y=x_*\). This proves the asserted inequality directly.

Apply this on the closed \(X_r\) ball centered at \(u_N\) of radius \(b/2\), which contains no zero by H3. Start at \(u_N\). For large \(N\) the conclusion gives an interior point with \(0<\Phi<s_{n_0}\) since \(J(u_N)\to0\) and \(\psi\) is strictly increasing. Testing the last inequality in both directions gives \(\|DJ\|_{X_r^*}\le1/2\), a contradiction. This proves assertion 3.

There is a direct consequence for the proposed cost accounting. Any sequence from \(u_N\) remaining in this small graph neighborhood, having finite total \(X_r\)-length and \(\Phi\to0\), has limit zero if its closure remains in the uniqueness ball. Its length is therefore at least \(b\). More generally no such sequence can have length less than \(b/2\), since then it stays in the complete closed ball used above. Consequently a universal length budget tending to zero with the initial error fails. The obstruction applies even though there can be strict descent at every individual positive-error smooth point. It does not imply divergence of the cumulative cost on a specially chosen trajectory from one fixed starting wall.


Use AGENTS.md to verify the above proof for the statement.