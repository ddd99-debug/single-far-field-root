Run_id: 20261221T144925Z_ba2c5607de00. Statement: Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.

Let $Z$ be the sound-soft total on $E$ for that same incidence, $\nu$ the outer normal of $Q$ and $g=(\Re q,\Im q)^t$ for $q=\partial_\nu Z$ from $E$ on $\Sigma$. Write $\gamma$ for trace on $\Sigma$. For real bounded symmetric $R,H$ on $L^2(\Sigma;\mathbb R)$ acting by complex linearity, $C=R+iH$, $H\ge c\,\mathrm{Id}$ with $c>0$, define
$$
 (\Delta+1)v_j=0\text{ in }Q,\quad v_j|_I=0,\quad
 (\partial_\nu+C\gamma)v_j=g_j\text{ on }\Sigma,\qquad
 V_{ij}=\int_\Sigma g_i\gamma v_j,\quad \Phi=-\Im\mathrm{tr}\,V .
$$
Prove well-posedness, independence of the two real inputs, $V^t=V$, $-\Im V\ge0$ and $\Phi=0$ exactly for equality of the two complete complex far fields, without restrictions on multiplicity. 
In addition prove theorem WC below. Use $\rho=\sqrt{y^2+z^2}$, $z+iy=\rho e^{i\theta}$ and circular $\Gamma=\{x=0,\rho=b\}$. The function $H$ denoting the local graph is separate from the imaginary part of $C$. Unlike the impedance, the graph can vary with the completion. Check particularly the signs and regularity of the boundary estimate, all three choices of error including the physical solution, and the order of choosing the length of the annulus. The assumption of a continuation and failure (WC.1)–(WC.2) is explicit. No claim of existence of such a geometry, or of a theorem about every CB obstacle, is made in this review.
# The local price of a two-phase failure beyond all Taylor orders

## WC1. A barrier at an actual negative collar

Use the circular single-room reflection geometry of the question. Fix the entire envelope and its outgoing solution for the prescribed unit wave. Put $t=\rho-b$, $u=(t+x)/\sqrt2$, $a=(t-x)/\sqrt2$. Use transverse polar coordinates
$$
                  -u=r\cos\beta,\qquad a=r\sin\beta .
$$
Thus the negative arm of $A$ is tangent to $\beta=0$, the open interface $\Sigma$ to $\beta=\pi/2$, and the sector beyond that interface up to $\beta=3\pi/4$ belongs to the true exterior away from an arbitrarily small change of angles at the ends. Take a fixed small tube $V$ about the entire edge, with any smaller tube available for the argument.

Assume the actual physical $Z$ has homogeneous Helmholtz continuation in the real punctured collar
$$
       0<r<r_c,\qquad -\epsilon<\beta<3\pi/4+\epsilon
                                                                    \tag{WC.1}
$$
for all $\theta$, agreeing with the exterior field there on the open exterior. Write $Z^c$ for it. It can be complex and need have no bound here as $r\downarrow0$. Require the following genuine failure. For every sufficiently small $R$ there is a point $(r,\theta)$ with $|\log(r/R)|<1/2$ such that
$$
         \min_{|\beta|\le\epsilon/2}
                       |Z^c(r,\beta,\theta)|>0 .                  \tag{WC.2}
$$
We can always reduce $\epsilon$ when both requirements hold. Below we derive these conditions for a nonanalytic but all-orders compatible exterior using B, M, N, and for selected examples by a transform calculation.

Allow **any** completions with this same envelope and the circular one-room hypotheses, with a common signed collar in $V$ and a common $C^{1,1}$ bound on the signed graph $a=H(u,\theta)$ there. This includes a common tubular neighborhood on the fluid side with no other parts of the boundary. The fixed positive wall has $H(0)=H_u(0)=0$, as does the buried side. No uniformity of higher derivatives of the completions, spectral gaps, passage widths or the rest of the buried geometry is required. Take any of the following choices:
   
* $w=v_1+i v_2$, $e=\sqrt{\Phi}$ for the two Robin problems of the question, with common upper bound on $\|C\|$ and positive lower bound on the dissipative part.
* $w$ any complex Dirichlet mode of the room at one, including any linear combination, and $e=\|\partial_\nu w-q\|_{L^2(\Sigma)}$.
* $w=U_A|_Q$ and $e=\|U_A|_\Sigma\|_{L^2(\Sigma)}$ on the actual material.

**Theorem WC.** With $L=2+\|w\|_{L^2(V\cap Q)}$, for **every** $\gamma>0$ there is a constant $c_\gamma>0$ such that
$$
                         e\ \ge\ c_\gamma L^{-\gamma}.             \tag{WC.3}
$$
Consequently the required mass grows faster than every power of the reciprocal error, even inside any such fixed tube. No lower bound independent of the mass is claimed. The evidence is two-phase, without a claim for each single projection. The well-resolved fixed finite annulus used at one exponent can be extremely small. It is not changed as the error tends to zero.

. Proof:
# theorem thm:log_radius_angular_barrier_trace

## statement
Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.

Let $Z$ be the sound-soft total on $E$ for that same incidence, $\nu$ the outer normal of $Q$ and $g=(\Re q,\Im q)^t$ for $q=\partial_\nu Z$ from $E$ on $\Sigma$. Write $\gamma$ for trace on $\Sigma$. For real bounded symmetric $R,H$ on $L^2(\Sigma;\mathbb R)$ acting by complex linearity, $C=R+iH$, $H\ge c\,\mathrm{Id}$ with $c>0$, define
$$
 (\Delta+1)v_j=0\text{ in }Q,\quad v_j|_I=0,\quad
 (\partial_\nu+C\gamma)v_j=g_j\text{ on }\Sigma,\qquad
 V_{ij}=\int_\Sigma g_i\gamma v_j,\quad \Phi=-\Im\mathrm{tr}\,V .
$$
Prove well-posedness, independence of the two real inputs, $V^t=V$, $-\Im V\ge0$ and $\Phi=0$ exactly for equality of the two complete complex far fields, without restrictions on multiplicity. 
In addition prove theorem WC below. Use $\rho=\sqrt{y^2+z^2}$, $z+iy=\rho e^{i\theta}$ and circular $\Gamma=\{x=0,\rho=b\}$. The function $H$ denoting the local graph is separate from the imaginary part of $C$. Unlike the impedance, the graph can vary with the completion. Check particularly the signs and regularity of the boundary estimate, all three choices of error including the physical solution, and the order of choosing the length of the annulus. The assumption of a continuation and failure (WC.1)–(WC.2) is explicit. No claim of existence of such a geometry, or of a theorem about every CB obstacle, is made in this review.
# The local price of a two-phase failure beyond all Taylor orders

## WC1. A barrier at an actual negative collar

Use the circular single-room reflection geometry of the question. Fix the entire envelope and its outgoing solution for the prescribed unit wave. Put $t=\rho-b$, $u=(t+x)/\sqrt2$, $a=(t-x)/\sqrt2$. Use transverse polar coordinates
$$
                  -u=r\cos\beta,\qquad a=r\sin\beta .
$$
Thus the negative arm of $A$ is tangent to $\beta=0$, the open interface $\Sigma$ to $\beta=\pi/2$, and the sector beyond that interface up to $\beta=3\pi/4$ belongs to the true exterior away from an arbitrarily small change of angles at the ends. Take a fixed small tube $V$ about the entire edge, with any smaller tube available for the argument.

Assume the actual physical $Z$ has homogeneous Helmholtz continuation in the real punctured collar
$$
       0<r<r_c,\qquad -\epsilon<\beta<3\pi/4+\epsilon
                                                                    \tag{WC.1}
$$
for all $\theta$, agreeing with the exterior field there on the open exterior. Write $Z^c$ for it. It can be complex and need have no bound here as $r\downarrow0$. Require the following genuine failure. For every sufficiently small $R$ there is a point $(r,\theta)$ with $|\log(r/R)|<1/2$ such that
$$
         \min_{|\beta|\le\epsilon/2}
                       |Z^c(r,\beta,\theta)|>0 .                  \tag{WC.2}
$$
We can always reduce $\epsilon$ when both requirements hold. Below we derive these conditions for a nonanalytic but all-orders compatible exterior using B, M, N, and for selected examples by a transform calculation.

Allow **any** completions with this same envelope and the circular one-room hypotheses, with a common signed collar in $V$ and a common $C^{1,1}$ bound on the signed graph $a=H(u,\theta)$ there. This includes a common tubular neighborhood on the fluid side with no other parts of the boundary. The fixed positive wall has $H(0)=H_u(0)=0$, as does the buried side. No uniformity of higher derivatives of the completions, spectral gaps, passage widths or the rest of the buried geometry is required. Take any of the following choices:
   
* $w=v_1+i v_2$, $e=\sqrt{\Phi}$ for the two Robin problems of the question, with common upper bound on $\|C\|$ and positive lower bound on the dissipative part.
* $w$ any complex Dirichlet mode of the room at one, including any linear combination, and $e=\|\partial_\nu w-q\|_{L^2(\Sigma)}$.
* $w=U_A|_Q$ and $e=\|U_A|_\Sigma\|_{L^2(\Sigma)}$ on the actual material.

**Theorem WC.** With $L=2+\|w\|_{L^2(V\cap Q)}$, for **every** $\gamma>0$ there is a constant $c_\gamma>0$ such that
$$
                         e\ \ge\ c_\gamma L^{-\gamma}.             \tag{WC.3}
$$
Consequently the required mass grows faster than every power of the reciprocal error, even inside any such fixed tube. No lower bound independent of the mass is claimed. The evidence is two-phase, without a claim for each single projection. The well-resolved fixed finite annulus used at one exponent can be extremely small. It is not changed as the error tends to zero.

## proof
### Three domains and the two quadratic forms

We use the standard elementary background of Helmholtz theory. On a bounded obstacle with Lipschitz boundary and connected exterior the zero Dirichlet scattering problem for an entire plane wave has a unique locally finite $H^1$ total (including up to the wall) with outgoing scattered part. Two outgoing solutions of the Helmholtz equation beyond a ball with the same full far field agree there by Rellich's lemma. One can obtain these facts by expansion in spherical harmonics outside a larger sphere. The outgoing components are multiples of $h_\ell^{(1)}(r)$ with nonzero leading coefficients. For the variational construction on the truncated exterior the exact outer Dirichlet-to-Neumann map at radius $L$ has multipliers $(h_\ell^{(1)})'(L)/h_\ell^{(1)}(L)$ with strictly positive imaginary part by the Wronskian and leading real part $-(\ell+1)/L+O(1)$ by the fixed-argument large-order Bessel formula. Thus its negative contributes a positive principal form on $H^{1/2}$ up to compact terms. The truncated form is Fredholm by adding a mass and using the compact embeddings, and the imaginary part and continuation give uniqueness. One imposes the inhomogeneous outer condition by applying $\partial_r-\mathrm{DtN}$ to the plane. The limiting amplitude convention follows from the same expansion or Green's formula. Throughout we use the usual Sobolev trace, compactness, local smooth-boundary elliptic estimates and interior analyticity for Helmholtz. The edge estimates needed in addition are proved below.

The two transverse one-sided walls give the exposed and buried faces in the statement, including
$$G_A=E\ \dot\cup\ \Sigma\ \dot\cup\ Q.$$
The second exterior is its mirror. In particular the chamber and the mirror chamber supply positive symmetric difference. The envelope is Lipschitz, $Z=Z\circ M$ by uniqueness, and off the seam it is smooth up to the faces. For both the exterior pressure and the conormal of every chamber Dirichlet mode used below we have $L^2$ on the entire faces, including near the edge. Here are details. In $Q$ use $u=w$ for a Dirichlet mode, in a large bounded exterior truncation use $u=\chi Z$ with a smooth cutoff one near the inner boundary and zero near the outer sphere. In either case $u\in H^1_0$ and $f=(-\Delta+1)u\in L^2$ by the equation (in the first case $f=2w$). Use the same interior roundings, transverse vector field and stress identity as in DP2 below, now on the given bounded domain with the **coercive** operator $-\Delta+1$ and zero boundary. The roundings replace a minimum of the two signed distances positive into the domain by a smooth minimum in a fixed edge collar, applicable on both right angles. Solve on each rounded domain with the restriction of $f$. Zero extensions have energy bounded by $\|f\|_2$ by testing the equation. Their weak limits in $H^1_0$ solve the equation on compact interior tests and equal $u$ by density and coercivity. The stress estimate of DP2 bounds the normal derivatives uniformly in $L^2$, since $\Delta u_{\rm round}=u_{\rm round}-f$ is bounded there in volume $L^2$. On compact open boundary patches the traces converge distributionally by the local Green identity. Exhaust the faces and exclude a residual edge distribution exactly as at the end of DP2. This proves the required trace assertions independently of any choice of eigenbasis or of a Dirichlet inverse at energy one.

 Any fixed real combination annihilating $g$ would give a real combination of the two totals zero along with its normal derivative on an open face. Zero extension through a subpatch is weak Helmholtz and hence analytic, so the combination vanishes throughout $E$. At infinity the same combination of $\cos z,\sin z$ would be $O(r^{-1})$. Taking fixed $z=0,\pi/2$ and going to infinity in a transverse direction gives both coefficients zero.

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


### DP2. Fixed exterior Poisson bound

Use the following argument for the fixed envelope $O_j=O$. Its input is the trace of $U_{A_j}$ on $\Sigma_j$, extended by zero on the other face.

It is globally in $H^{1/2}$ as the trace of the actual solution on the exterior side. The $L^2$ norm of the correction on the truncated exterior is bounded by $C e$. We include details for the edge. By duality the required estimate follows if the adjoint volume solve with homogeneous Dirichlet data has inner normal derivative bounded in $L^2$ by $C$ times its $L^2$ load. The adjoint uses the incoming sphere operator, so that the outer sphere terms cancel by adjunction. For smooth walls use a smooth vector field $X$ near the wall pointing outward from the fluid with $X\cdot n\ge c>0$, zero near the sphere. It can be chosen with uniform bounds by the common graph charts and a partition of unity. Integrate the divergence of
$$
        2\Re[(X\cdot\nabla\bar u)\nabla u]-X|\nabla u|^2 .
$$
Its boundary term is $(X\cdot n)|\partial_n u|^2$ and its integral is bounded by $C(\|u\|_{H^1}^2+\|f\|_2^2)$ by the equation. For a fixed $j$ smooth the corner by replacing the minimum of two signed defining functions, positive in the fluid, by their smooth minimum. For example replace the absolute value in the minimum formula by an even convex smoothing equal to it outside $(-\epsilon,\epsilon)$ with derivative bounded by one. Use this only near the seam, where the two gradients stay transverse; it already agrees exactly near the ends of the rounding region away from the edge. The gradients are convex combinations, bounded away from zero and uniformly transverse to the chart direction. One gets smooth smaller exteriors with the same graph bounds. The smoothings converge by exhaustion in the sense that every compact interior set eventually lies inside.

The adjoint truncated inverse bounds persist in this limit. Otherwise pass to unit energy solutions with loads tending to zero, extended by zero across the moving Dirichlet walls. Weak energy and strong volume compactness give a limiting solution with zero wall trace (zero extension), satisfying the equation and incoming sphere condition by testing away from the inner wall, including near the fixed sphere, then density. Uniqueness and coercivity after a mass shift contradict the normalization. This argument works with any simultaneous sequence of $j\to\infty$ and rounding widths tending to zero by the same zero-extension argument on the enclosing ball, so the bounds needed are uniform. Existence on each smooth truncation follows as for the original one. Restrict a fixed load to the smoothings and pass to the unique solution. On compact open wall patches away from the edge the normal derivatives converge distributionally by Green's formula, giving the asserted $L^2$ bound there and hence on the union. The weak conormal is in $H^{-1/2}$ on the entire Lipschitz boundary. It has no additional term supported on the edge: flatten a surface chart and use that an $H^{-1/2}(\mathbb R^2)$ distribution supported on a line vanishes. Indeed after localization its Fourier transform is a polynomial in the transverse frequency with distributional coefficients by the structure theorem on a hyperplane (equivalently Taylor expand tests in the transverse variable through the distribution order). For compact support the coefficients are smooth in the other frequency. Any nonzero polynomial violates the weighted square integrability. This proves the dual bound and (DP.3).



# The local price of a two-phase failure beyond all Taylor orders

## WC1. A barrier at an actual negative collar

Use the circular single-room reflection geometry of the question. Fix the entire envelope and its outgoing solution for the prescribed unit wave. Put $t=\rho-b$, $u=(t+x)/\sqrt2$, $a=(t-x)/\sqrt2$. Use transverse polar coordinates
$$
                  -u=r\cos\beta,\qquad a=r\sin\beta .
$$
Thus the negative arm of $A$ is tangent to $\beta=0$, the open interface $\Sigma$ to $\beta=\pi/2$, and the sector beyond that interface up to $\beta=3\pi/4$ belongs to the true exterior away from an arbitrarily small change of angles at the ends. Take a fixed small tube $V$ about the entire edge, with any smaller tube available for the argument.

Assume the actual physical $Z$ has homogeneous Helmholtz continuation in the real punctured collar
$$
       0<r<r_c,\qquad -\epsilon<\beta<3\pi/4+\epsilon
                                                                    \tag{WC.1}
$$
for all $\theta$, agreeing with the exterior field there on the open exterior. Write $Z^c$ for it. It can be complex and need have no bound here as $r\downarrow0$. Require the following genuine failure. For every sufficiently small $R$ there is a point $(r,\theta)$ with $|\log(r/R)|<1/2$ such that
$$
         \min_{|\beta|\le\epsilon/2}
                       |Z^c(r,\beta,\theta)|>0 .                  \tag{WC.2}
$$
We can always reduce $\epsilon$ when both requirements hold. Below we derive these conditions for a nonanalytic but all-orders compatible exterior using B, M, N, and for selected examples by a transform calculation.

Allow **any** completions with this same envelope and the circular one-room hypotheses, with a common signed collar in $V$ and a common $C^{1,1}$ bound on the signed graph $a=H(u,\theta)$ there. This includes a common tubular neighborhood on the fluid side with no other parts of the boundary. The fixed positive wall has $H(0)=H_u(0)=0$, as does the buried side. No uniformity of higher derivatives of the completions, spectral gaps, passage widths or the rest of the buried geometry is required. Take any of the following choices:
   
* $w=v_1+i v_2$, $e=\sqrt{\Phi}$ for the two Robin problems of the question, with common upper bound on $\|C\|$ and positive lower bound on the dissipative part.
* $w$ any complex Dirichlet mode of the room at one, including any linear combination, and $e=\|\partial_\nu w-q\|_{L^2(\Sigma)}$.
* $w=U_A|_Q$ and $e=\|U_A|_\Sigma\|_{L^2(\Sigma)}$ on the actual material.

**Theorem WC.** With $L=2+\|w\|_{L^2(V\cap Q)}$, for **every** $\gamma>0$ there is a constant $c_\gamma>0$ such that
$$
                         e\ \ge\ c_\gamma L^{-\gamma}.             \tag{WC.3}
$$
Consequently the required mass grows faster than every power of the reciprocal error, even inside any such fixed tube. No lower bound independent of the mass is claimed. The evidence is two-phase, without a claim for each single projection. The well-resolved fixed finite annulus used at one exponent can be extremely small. It is not changed as the error tends to zero.

## WC2. Repair and the actual observed region

We use $e\le1$. In a smaller tube there is a genuine solution $W$ in the fluid of $A$, with zero values on its physical wall, for which
$$
    \|W\|_{L^2}\le C L,\qquad
           \|W-Z\|_{L^2\ {\rm on\ the\ exterior\ portion}}\le C e .
                                                                    \tag{WC.4}
$$
The constants are uniform. We supply details so only the displayed wall assumptions are needed.

For the first two choices put $w$ and $Z$ on opposite sides of $\Sigma$. In the direction $\nu$ out of $Q$ the value and derivative jumps $j_0,j_1$, room minus exterior, have combined $L^2$ norm at most $C e$. For the Robin problem use the individual trace bounds from the imaginary part of the tested equations, then the derivative jump $-C(\gamma v_1+i\gamma v_2)$, with the operator applied on the **entire** face before restriction. For a mode this is the definition of $e$ with zero value jump. One can use a single small cap around the entire circle. Start in $(u,a-H(u,\theta))$ with the upper half of a small transverse disk times the circle, rounded at its two artificial corners retaining a smaller flat base and an inner half disk. Use the indicated graph chart to map it into the physical fluid. This gives smooth caps $P$ of uniform $C^{1,1}$ character. The first Dirichlet level exceeds two by taking the transverse diameter small, using the one-dimensional Poincaré inequality along vertical segments after zero extension. The cylindrical density is bounded above and below. The smaller common fluid-side tube lies in these caps up to the physical wall.

For $f\in L^2(P)$ let $(-\Delta-1)\psi=f$ with zero boundary values. Its $H^2$ norm is bounded by $C\|f\|_2$ uniformly: use the Dirichlet energy bound, flatten the boundary with the uniform charts, estimate first tangential difference quotients in energy by the Lipschitz coefficient bounds, and recover the second normal derivative by the equation. Thus the traces of $\psi,\nabla\psi$ on the cut have the required $L^2$ bounds, by extension in the fixed-size boundary charts and the trace estimate on the fixed smooth cut. Define an $L^2$ correction by bilinear transposition
$$
            \int_P D f
                  =\int_{\Sigma\cap P}(j_1\psi-j_0\partial_\nu\psi).
$$
Its norm is $O(e)$. Subtract it from the piecewise field. Testing with smooth functions of zero trace supported away from the artificial boundary gives the homogeneous equation in the cap with zero values on the physical patch by Green's formula. This testing is allowed by the weak mixed equations, extending tests by zero past the artificial boundary. For the term integrating onto the test, the value on the buried side is zero. There is no line distribution. For the boundary estimate, multiply the corrected field by a smooth cutoff supported off the artificial boundary. Its transposition equation has zero boundary and right side bounded in $H^{-1}$ by a constant times its original $L^2$ bound, by the commutator with the cutoff. The energy inverse gives this cut-off field by testing with the Dirichlet inverse of smooth data. Thus it is in $H^1$ with zero wall trace, and ordinary smaller-patch estimates give $H^2$ with the stated uniform geometry. We have (WC.4).

For the last choice use $W=U_A$ and the exterior Poisson bound on the fixed envelope with datum $U_A|_\Sigma$ extended by zero on $M\Sigma$. It is an energy trace because it is the trace of the actual field on the exterior side. The exterior difference is outgoing. The transposition proof in DP2, included with this argument, gives the bound on bounded sets, using only the fixed right-angle envelope for this application. Thus (WC.4) holds in this case too.

In (WC.1) on the fluid side of the individual wall set $D_0=W-Z^c$. It is homogeneous even across $\Sigma$. On every fixed closed radial annulus of the smaller tube, in the angular region needed below, its $L^2$ and smaller-patch $H^1$ bounds are $C_{\rm ann} L$ up to the buried wall by (WC.4) and the fixed continuation. In the angular band from $5\pi/8$ through $7\pi/10$ the bounds are $C_{\rm ann} e$ by interior estimates on the exterior. One takes the original radius small enough so the indicated closed band is strictly inside the exterior sector.

## WC3. A three-dimensional boundary estimate

The goal is to give the observed band bounded positive weight while giving the two artificial radial boundaries arbitrarily large **negative** weight. Work on
$$
       |\ell|<T+2,\quad \ell=\log(r/R),\qquad
                    \beta_0(r,\theta)<\beta<3\pi/4 ,
$$
where $\beta_0$ is the actual buried graph. Choose $T$ finite but as large as needed first, $R>0$ small afterwards, and keep the annulus fixed. The graph exists by the small first derivative and the implicit equation
$$
                r\sin\beta_0=H(-r\cos\beta_0,\theta).
$$
Uniformly, $|\beta_0|\le C r$. As a function constant in $\beta$, $\beta_0$ has Euclidean gradient $O(1)$ and Hessian $O(1/r)$. Indeed the first derivatives of $H$ in $(u,\theta)$ are $O(r)$ by the common bound and vanishing at zero. In the implicit equation the divisor is comparable with $r$, the two first derivatives of the root in $(r,\theta)$ are bounded, and its second derivatives are $O(1/r)$ by a further differentiation. The orthonormal meridian polar connection adds a term $O(1/r)$ and the azimuthal metric radius $\rho$ stays bounded below.

Take $\chi(\beta)=(e^{20\beta}-1)/20$, $P=\chi'(\beta)$. Choose $D>0$ arbitrary. Use a nonnegative smooth penalty $p(\ell)$ zero on $[-1,1]$, with $|p'|+|p''|\le1/100$, and
$$
                  p\ge D+H_0+2\quad (T\le|\ell|\le T+2),
$$
where $H_0$ exceeds the maximum of $\chi(\beta)-\chi(\beta_0)$ on the indicated angles for $|\beta_0|<1/100$. This is possible by increasing $T$, for example by smoothing a piecewise linear function. Put
$$
            f=\chi(\beta)-\chi(\beta_0(r,\theta))-p(\ell).
$$
We have $f\le0$ on the graph, where $\partial_n f<0$ for the outward normal of the region, since the gradient of the difference points inwards with size comparable to $P/r$ there and the penalty has derivative at most $1/(100r)$.

Here is a direct Carleman estimate, with ordinary Euclidean volume and derivatives:
$$
 \tau^3\int e^{2\tau f}|z|^2
       \le C_{\rm ann}\int e^{2\tau f}|(\Delta+1)z|^2
                        \quad(\tau\ge\tau_{\rm ann}).             \tag{WC.5}
$$
Use $H^2$ functions supported off the artificial boundaries and zero on the graph. Constants may depend on the fixed annulus but are uniform in the buried walls. To check the geometry, set $G=\nabla f$, $K=\nabla^2 f$ and $h=(20+6)P/r^2$. In the orthonormal meridian polar frame followed by the azimuthal vector, upon reducing the upper radius,
$$
 \left|\,rG/P-(0,1,0)\,\right|\le 1/20,\qquad
 \left\|\frac{r^2}{P}K-
 \begin{pmatrix}0&-1&0\\-1&20&0\\0&0&0\end{pmatrix}\right\|\le1/10 .
                                                                    \tag{WC.6}
$$
Indeed the meridian block for $\chi$ is exact. Its remaining entry comes from the cylindrical connection of size $O(P/r)$, and the graph term has the bounds above. The penalty contributes at most $1/100$ before division by $P$ to the scaled meridian block, with entries $p''-p'$ and $p'$, and a bounded multiple of $r/100$ to the remaining scaled entry. We have $P\ge e^{-1/5}$ for the small angle allowance. These inequalities imply, for a fixed $c>0$,
$$
 \begin{split}
  4K+2(h-\Delta f)\,\mathrm{Id}&\ \ge c P r^{-2}\,\mathrm{Id},\\
  4K(G,G)-2(h-\Delta f)|G|^2&\ \ge c P r^{-2}|G|^2.
 \end{split}                                                       \tag{WC.7}
$$
For example $(h-\Delta f)r^2/P$ lies between 5 and 7, the normalized Hessian is bounded below by $-2\,\mathrm{Id}$ and its quotient in the gradient direction exceeds 15.

Set $v=e^{\tau f}z$, $A=\Delta+\tau^2|G|^2$, $B=-2\tau G\cdot\nabla$. Integration by parts gives
$$
 \begin{split}
 2\Re(Av,Bv)={}&-2\tau\int_{\partial}\partial_n f\,|\partial_n v|^2\\
  &+\tau\int (4K-2\Delta f\,\mathrm{Id})(\nabla v,\nabla\bar v)\\
  &+\tau^3\int [4K(G,G)+2\Delta f |G|^2]|v|^2 .
 \end{split}
$$
The boundary term is nonnegative. Use
$\|Av\|^2\ge-2\tau\Re(Av,hv)-\tau^2\|hv\|^2$
and integrate the mixed term by parts too. This adds $2\tau h$ to the gradient coefficient and $-2\tau^3 h|G|^2$ to the mass coefficient inside the integrals, up to terms bounded by $C_{\rm ann}\tau\int|v||\nabla v|$ and the displayed square cost. Only $\nabla h$ is needed, with no third derivative of the graph. By (WC.7) and compact annular bounds, $\|(A+B)v\|^2$ controls $\tau\|\nabla v\|^2+\tau^3\|v\|^2$ for large $\tau$. The omitted part of the conjugated operator is multiplication by $1-\tau\Delta f$ and is absorbed by increasing this threshold. This proves (WC.5).

## WC4. Handling the actual nonzero boundary value

Choose a cutoff $\eta$ in $\ell,\beta$ equal to one for $|\ell|\le T,\ \beta\le 5\pi/8$, with derivatives supported in the two radial strips $T\le|\ell|\le T+1$ or the angular band $5\pi/8\le\beta\le7\pi/10$ on the region. Its support avoids the artificial boundaries. Use in (WC.5)
$$
         z=\eta\,[D_0+\zeta(\tau(\beta-\beta_0)) Z^c]
$$
with a smooth cutoff $\zeta$ equal to one at zero and zero above one. Indeed $D_0=-Z^c$ on the wall since $W$ has zero trace. The thin lift has derivatives through order two bounded by $C_{\rm ann}\tau^2$, support volume $O_{\rm ann}(1/\tau)$ and $e^{\tau f}\le C_{\rm ann}$ on that support. Its **squared** contribution on the right is at most $C_{\rm ann}\tau^3$. The commutator contributions involving $D_0$ use $f\le-D$ on the radial strips and $f\le H_0$ in the observed angular band. By (WC.4) and the estimates following it, this yields
$$
       \int e^{2\tau f}|\eta D_0|^2
          \le C_{\rm ann}
             \left[1+\tau^{-3}\left(e^{-2\tau D}L^2+
                                     e^{2\tau H_0}e^2\right)\right].
                                                                    \tag{WC.8}
$$
Here exponentials use Euler's number and the final $e^2$ denotes the squared data error. The lift on the left was removed by the triangle inequality. The use of a plateau in $\ell$ is important. On $|\ell|<1$ the weight on the entire actual wall is zero, and $f\ge c(\beta-\beta_0)$ up to the observed band.

If (WC.3) fails at a fixed $\gamma>0$, take $e L^\gamma\to0$, so $e\to0$. Choose $D$ with $D\gamma>2H_0$ and then the fixed annulus above with (WC.2). Use
$$
                \tau=\frac{\log(1/e)}{2H_0}.
$$
Zero errors can be replaced by arbitrarily small positive upper bounds with the same limit property. Since eventually $L\le e^{-1/\gamma}$ in terms of the error, the right side of (WC.8) stays bounded. Thus $W$ has a uniform $L^2$ bound on the fixed smaller annulus in the fluid, right up to the moving wall. On every part there with $\beta-\beta_0\ge d>0$ below the observed band, $D_0$ tends to zero in $L^2$ exponentially in $\tau$.

Fix the point $(r,\theta)$ of (WC.2) and take a converging subsequence of the actual wall angles there with limit $\beta_* \in[-\epsilon/2,\epsilon/2]$. At the point with angle $\beta_*+d$ for any small fixed $d>0$, the interior estimates give $D_0\to0$ pointwise by the preceding decay, using a smaller ball where the angular distance is at least $d/2$ for late members. The uniform $L^2$ bound and zero wall values of the homogeneous $W$ give a uniform $C^{0,1/4}$ bound up to the nearby physical walls by the local $H^2$ bound and Sobolev embedding on the uniform charts. In particular $|Z^c(r,\beta_*+d,\theta)|\le C_{\rm ann}d^{1/4}$ by passage to the limit. Sending $d$ down to zero contradicts (WC.2). This proves (WC.3).

The proof only needed the real continuation in (WC.1) and absence of a common zero on one angular segment in each of the prescribed radial ranges. Even the latter may be relaxed to a sequence of such radii tending to zero, since $R$ can be taken on that sequence after the choice of $T$. We have not assumed any smooth extension of the unknown physical fields through a moving physical wall.


Use AGENTS.md to verify the above proof for the statement.