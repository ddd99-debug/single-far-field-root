Run_id: 20261221T134724Z_bb1ddf683edc. Statement: Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.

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

In addition prove DC and EQ below. In DC, $u$ denotes a real Dirichlet basis independent of the two Robin solutions. Letters reused in separately titled arguments have their local definitions. Verify the resonant extension of the oscillatory shape calculation, uniform sign, frame removal, openness and full-face conclusions including the exact simultaneous decreases. There is no claim of unconditional convergence or solution of CB.
# Full two-phase pressure steering on an exact resonant room

## DC1. The conclusion and the phases used for control

Work in the actual right-angle one-room mirror model at one, with fixed envelope $O$, actual incident wave $e^{iz}$ and its pressure pair $g$. All physical control takes place on a compact subset of the open buried side $I$ at positive distance from the edge. Suppose the **complete** Dirichlet eigenvalue one on $Q$ is double. Let $u=(u_1,u_2)$ be a real orthonormal basis, and let
$$
               P=\partial_\nu u|_I,\qquad B=\partial_\nu u|_\Sigma.
$$
These are actual Dirichlet mode pressures, not Robin pressures or exterior loads. Both normals are out of the room. On a patch in $I$ use a regular phase
$$
            P=p(\cos\theta,\sin\theta),\quad p>0,\quad
                        |\nabla_I\theta|>0 .
$$
The phase $\theta$ is local to this chapter. It is not a rim coordinate. Require one of the following, on a relatively compact smooth patch.

* A regular level has an embedded subarc on which some real $y$ of compact support satisfies
$$
           \int\big(|\partial_l y|^2-(1+\kappa_c^2/4)y^2\big)\,dl<0 .
                                                               \tag{DC.1}
$$
Here $l$ denotes arclength and $\kappa_c$ the ordinary space curvature. Length greater than $\pi$ suffices by the interval sine test and smoothing.
* There is a regular embedded **closed** level in the patch, with no length condition.

Use an open coordinate rectangle around the chosen arc, or a thin annulus foliated by the closed levels. Call this region $\mathcal P$. Shrink across levels to retain the strict condition. The regular phase of any other independent frame is a reparametrization on a small phase range, so the same level geometry works. Fix $0<\sigma<1/2$.

**Theorem DC.** Take any fixed target $Z_0\in L^2(\Sigma;\mathbb R^2)$ and any $\epsilon>0$. For every sufficiently small $\delta>0$ there is a physical room obtained by a real smooth graph motion supported in $\mathcal P$, with the **same** complete doublet at one and a real basis on it of pressure $B_\delta$ on $\Sigma$ such that
$$
     \|B_\delta-B-\delta Z_0\|_{L^2(\Sigma)}\le\epsilon\delta ,
     \qquad
     \|\mathrm{motion}\|_{C^m}\le C_m\delta^{1/2-\sigma}
                          \quad(m=0,1,\ldots).                    \tag{DC.2}
$$
Here the smallness threshold may depend on $Z_0,\epsilon,\sigma$ and the starting geometry. The same construction works with the indicated fixed loss of exponent for any prescribed finite list of norms, or with constants $C_m$ for all fixed orders as proved below. The basis need not remain orthonormal; its change relative to a smooth orthonormal frame is small. One can prescribe **exactly** the projected increment $\delta\Pi Z_0$ on any given finite-dimensional subspace, $\Pi$ its real orthogonal projection, still satisfying (DC.2). The statements hold from any initial real independent basis. No visibility or nondegeneracy of the first derivative of those observations is assumed.

In particular for the true full pressure experiment define
$$
             \Psi=\min_{D\in\mathbb R^{2\times2}}
                              \|BD-g\|_{L^2(\Sigma)}^2
$$
with pairs regarded as rows for the right matrix action. For $B$ with invertible $\int_\Sigma B^t g$ and positive $\Psi$, there are strict decrements of $\Psi$ by arbitrarily small motions preserving the **exact** full resonance. More precisely $\Psi_{\rm new}\le (1-\delta)\Psi$ for all sufficiently small $\delta>0$. This applies also after the update as long as $\Psi$ is positive and the update is small. No lower bound on a common allowed fraction over a trajectory is asserted. In particular the theorem is not obtained by imposing a small residual bound as an input.

The key additional steps relative to a negative second variation of one loss are cancellation of an entire unwanted distributed charge **before** observation, realization of a positive cone dense in the full trace space and a finite-dimensional restoration. A growing frequency parameter below makes the first-order response at the remote face negligible. Smoothness allows a slower-than-any-power choice by a diagonal argument. We will specify the parameters explicitly.



# Exact simultaneous response of the ordinary full pressure loss, the four-power loss and the entire doublet

## EQ1. Statement

Use DC with the regular-level test (DC.1) or its closed-loop alternative. Keep the **one fixed** impedance of (5), with the four indicated powers, profiles, actual exterior pressure and small constant. Keep $O$ fixed. The objective $\Psi$ is the ordinary squared $L^2$ pressure distance to the full doublet traces as in DC7, with no alteration of the metric. Assume the matrix $\int_\Sigma B^t g$ is invertible and the match fails, so that both losses are strictly positive.

Use any finite independent real $L^2$ tests $\ell_1,\ldots,\ell_b$ on pairs that are smooth and supported in the open face away from the edge, with the additional independence
$$
         E_*=2(BC_*-g)C_*^t\notin\operatorname{span}\{\ell_i\},
 \qquad C_*=(\int B^t B)^{-1}\int B^t g .                        \tag{EQ.1}
$$
The matrix and integrals use the orthonormal basis at the given room. The test list may be empty. In particular when $E_*$ does not vanish on any whole rim collar, the additional independence is automatic.

**Theorem EQ.** On a single finite-dimensional family of buried graph motions and real basis changes, fixed at the given room, the map to
$$
     \left(\Phi,\ \Psi,\ 
          \big(\langle\ell_i,\widetilde B\rangle\big)_{i=1}^b\right)
                                                                  \tag{EQ.2}
$$
on the exact doublet constraint fills a neighborhood of its current value. Here $\widetilde B$ is the pressure pair of the varying real basis and the two losses are basis-independent. For any target increment of Euclidean norm $d$ sufficiently small, the motion in every $C^m$ and the basis change relative to the moving frame can be taken at most $C_m\sqrt d$. In particular there are genuine finite steps with
$$
          \Phi_{\rm new}=(1-\eta)\Phi,\qquad
          \Psi_{\rm new}=(1-\eta)\Psi                           \tag{EQ.3}
$$
for every sufficiently small positive $\eta$, at unchanged prescribed finite observations. This can be done again at the new point. No assumption is made that the first derivative of $\Psi$ is nonzero. Only the current room needs to be fixed for the list-free conclusion. The estimate also holds locally uniformly in a sufficiently small smooth chart neighborhood of a given member, with transported finite choices as in the proof. The step size still depends on the room and on the observation space.

This result concerns actual exteriors at the given plane wave and actual doublets. It is a local pressure and motion assertion; it does not supply a uniform budget to continue to zero. The extra motions compared with DC can be arbitrarily near the seam but all have compact support in $I$.

. Proof:
# theorem thm:doublet_paired_true_losses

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

In addition prove DC and EQ below. In DC, $u$ denotes a real Dirichlet basis independent of the two Robin solutions. Letters reused in separately titled arguments have their local definitions. Verify the resonant extension of the oscillatory shape calculation, uniform sign, frame removal, openness and full-face conclusions including the exact simultaneous decreases. There is no claim of unconditional convergence or solution of CB.
# Full two-phase pressure steering on an exact resonant room

## DC1. The conclusion and the phases used for control

Work in the actual right-angle one-room mirror model at one, with fixed envelope $O$, actual incident wave $e^{iz}$ and its pressure pair $g$. All physical control takes place on a compact subset of the open buried side $I$ at positive distance from the edge. Suppose the **complete** Dirichlet eigenvalue one on $Q$ is double. Let $u=(u_1,u_2)$ be a real orthonormal basis, and let
$$
               P=\partial_\nu u|_I,\qquad B=\partial_\nu u|_\Sigma.
$$
These are actual Dirichlet mode pressures, not Robin pressures or exterior loads. Both normals are out of the room. On a patch in $I$ use a regular phase
$$
            P=p(\cos\theta,\sin\theta),\quad p>0,\quad
                        |\nabla_I\theta|>0 .
$$
The phase $\theta$ is local to this chapter. It is not a rim coordinate. Require one of the following, on a relatively compact smooth patch.

* A regular level has an embedded subarc on which some real $y$ of compact support satisfies
$$
           \int\big(|\partial_l y|^2-(1+\kappa_c^2/4)y^2\big)\,dl<0 .
                                                               \tag{DC.1}
$$
Here $l$ denotes arclength and $\kappa_c$ the ordinary space curvature. Length greater than $\pi$ suffices by the interval sine test and smoothing.
* There is a regular embedded **closed** level in the patch, with no length condition.

Use an open coordinate rectangle around the chosen arc, or a thin annulus foliated by the closed levels. Call this region $\mathcal P$. Shrink across levels to retain the strict condition. The regular phase of any other independent frame is a reparametrization on a small phase range, so the same level geometry works. Fix $0<\sigma<1/2$.

**Theorem DC.** Take any fixed target $Z_0\in L^2(\Sigma;\mathbb R^2)$ and any $\epsilon>0$. For every sufficiently small $\delta>0$ there is a physical room obtained by a real smooth graph motion supported in $\mathcal P$, with the **same** complete doublet at one and a real basis on it of pressure $B_\delta$ on $\Sigma$ such that
$$
     \|B_\delta-B-\delta Z_0\|_{L^2(\Sigma)}\le\epsilon\delta ,
     \qquad
     \|\mathrm{motion}\|_{C^m}\le C_m\delta^{1/2-\sigma}
                          \quad(m=0,1,\ldots).                    \tag{DC.2}
$$
Here the smallness threshold may depend on $Z_0,\epsilon,\sigma$ and the starting geometry. The same construction works with the indicated fixed loss of exponent for any prescribed finite list of norms, or with constants $C_m$ for all fixed orders as proved below. The basis need not remain orthonormal; its change relative to a smooth orthonormal frame is small. One can prescribe **exactly** the projected increment $\delta\Pi Z_0$ on any given finite-dimensional subspace, $\Pi$ its real orthogonal projection, still satisfying (DC.2). The statements hold from any initial real independent basis. No visibility or nondegeneracy of the first derivative of those observations is assumed.

In particular for the true full pressure experiment define
$$
             \Psi=\min_{D\in\mathbb R^{2\times2}}
                              \|BD-g\|_{L^2(\Sigma)}^2
$$
with pairs regarded as rows for the right matrix action. For $B$ with invertible $\int_\Sigma B^t g$ and positive $\Psi$, there are strict decrements of $\Psi$ by arbitrarily small motions preserving the **exact** full resonance. More precisely $\Psi_{\rm new}\le (1-\delta)\Psi$ for all sufficiently small $\delta>0$. This applies also after the update as long as $\Psi$ is positive and the update is small. No lower bound on a common allowed fraction over a trajectory is asserted. In particular the theorem is not obtained by imposing a small residual bound as an input.

The key additional steps relative to a negative second variation of one loss are cancellation of an entire unwanted distributed charge **before** observation, realization of a positive cone dense in the full trace space and a finite-dimensional restoration. A growing frequency parameter below makes the first-order response at the remote face negligible. Smoothness allows a slower-than-any-power choice by a diagonal argument. We will specify the parameters explicitly.



# Exact simultaneous response of the ordinary full pressure loss, the four-power loss and the entire doublet

## EQ1. Statement

Use DC with the regular-level test (DC.1) or its closed-loop alternative. Keep the **one fixed** impedance of (5), with the four indicated powers, profiles, actual exterior pressure and small constant. Keep $O$ fixed. The objective $\Psi$ is the ordinary squared $L^2$ pressure distance to the full doublet traces as in DC7, with no alteration of the metric. Assume the matrix $\int_\Sigma B^t g$ is invertible and the match fails, so that both losses are strictly positive.

Use any finite independent real $L^2$ tests $\ell_1,\ldots,\ell_b$ on pairs that are smooth and supported in the open face away from the edge, with the additional independence
$$
         E_*=2(BC_*-g)C_*^t\notin\operatorname{span}\{\ell_i\},
 \qquad C_*=(\int B^t B)^{-1}\int B^t g .                        \tag{EQ.1}
$$
The matrix and integrals use the orthonormal basis at the given room. The test list may be empty. In particular when $E_*$ does not vanish on any whole rim collar, the additional independence is automatic.

**Theorem EQ.** On a single finite-dimensional family of buried graph motions and real basis changes, fixed at the given room, the map to
$$
     \left(\Phi,\ \Psi,\ 
          \big(\langle\ell_i,\widetilde B\rangle\big)_{i=1}^b\right)
                                                                  \tag{EQ.2}
$$
on the exact doublet constraint fills a neighborhood of its current value. Here $\widetilde B$ is the pressure pair of the varying real basis and the two losses are basis-independent. For any target increment of Euclidean norm $d$ sufficiently small, the motion in every $C^m$ and the basis change relative to the moving frame can be taken at most $C_m\sqrt d$. In particular there are genuine finite steps with
$$
          \Phi_{\rm new}=(1-\eta)\Phi,\qquad
          \Psi_{\rm new}=(1-\eta)\Psi                           \tag{EQ.3}
$$
for every sufficiently small positive $\eta$, at unchanged prescribed finite observations. This can be done again at the new point. No assumption is made that the first derivative of $\Psi$ is nonzero. Only the current room needs to be fixed for the list-free conclusion. The estimate also holds locally uniformly in a sufficiently small smooth chart neighborhood of a given member, with transported finite choices as in the proof. The step size still depends on the room and on the observation space.

This result concerns actual exteriors at the given plane wave and actual doublets. It is a local pressure and motion assertion; it does not supply a uniform budget to continue to zero. The extra motions compared with DC can be arbitrarily near the seam but all have compact support in $I$.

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


# A phase-level term beyond the rank test in the buried shape Hessian

## HW1. Local wall and notation

This calculation is for the actual mirror room $Q$ at wave number one. Use the fixed local impedance $i\,\mathrm{Id}$ on $\Sigma$ and a compactly supported Dirichlet datum $f$ in a smooth open patch of $I$ at positive distance from $\bar\Sigma$. Write $w_f$ for the Helmholtz solution with that datum on $I$, zero elsewhere on $I$ and homogeneous Robin condition on $\Sigma$. The inverse with zero data on $I$ is bounded by the variational proof of (R1), irrespective of the whole Dirichlet spectrum. Set $\Lambda f=\partial_\nu w_f|_I$ with $\nu$ out of the room. Write $L=(\Lambda+\overline\Lambda)/2$ where $\overline\Lambda f=\overline{\Lambda\bar f}$. Green's identity gives transpose symmetry of $\Lambda$. Hence $L$ is real symmetric and
$$
   \mathcal E(f)=\Re\int_I \bar f\Lambda f
       =\int_I\bar f Lf=\int_Q(|\nabla w_f|^2-|w_f|^2).          \tag{HW.1}
$$
Complex conjugation of the datum leaves this energy unchanged. In estimates only the output on fixed compact patches is needed. The usual local Dirichlet estimates give $\|Lf\|_{L^2(\text{patch})}\le C\|f\|_{C^2}$ for the supported inputs. Indeed extend $f$ smoothly along a short normal collar, cut off and use the bounded variational inverse and local $H^2$ estimate away from the edge.

Use real smooth amplitude $\chi$ compactly supported in the patch and a real smooth phase $\phi$ with $g=|\nabla_I\phi|>0$ there. Use the following orthonormal frame on $I$,
$$
         e_1=\nabla_I\phi/g,\qquad e_2\ \text{tangent to the level}.
$$
Write $\mathbf n=-\nu$ for the inward normal and $S=D\mathbf n$ on tangent vectors, with matrix entries
$$
                     \begin{pmatrix}s&w\\w&v\end{pmatrix}
$$
in this frame. Let $\kappa_c$ be the ordinary space curvature of a level curve of $\phi$ and $l$ its arclength. We prove
$$
 \begin{split}
 \mathcal E(\chi e^{iN\phi})&=
             N E_{-1}(\phi)+E_0(\phi)+N^{-1}E_1(\phi)
                  +N^{-2}E_2(\phi)+N^{-3}E_3(\phi)+O(N^{-4}),\\
 E_{-1}(\phi)&=\int_I g\chi^2,\qquad
 E_0(\phi)=\frac12\int_I v\chi^2,\\
 E_1(\phi)&=\frac12\int d\phi\int_{\{\phi=\mathrm{const}\}}
       \left(\left|\partial_l(\chi/g)\right|^2+
               \left(w^2-\kappa_c^2/4-1\right)(\chi/g)^2\right)\,dl .
                                                                    \tag{HW.2}
 \end{split}
$$
The outer integral in $E_1$ is over level values. The higher coefficients need only be smooth local expressions with bounded fixed derivatives under the bounds given below. The mixed normal curvature $w$ and the last negative unit term will both matter.

All finite expansion and error estimates below hold uniformly under fixed sufficiently high **finite** derivative bounds on the wall charts and data, a positive gradient margin, fixed patch and collar margins and a uniform bound on the Robin inverse. The estimates hold as the phase and amplitudes vary under those bounds. They can also be differentiated once in a uniformly smooth finite parameter on taking a few extra expansion orders first. No assumption on uniform analytic geometry is needed.

## HW2. Boundary layer expansion

Use coordinates $(y,r)$ with $y\in I$ and $r\ge0$ inward normal distance. Put $t=Nr$. The Jacobian $J(r)=\det(1+rS)$ and tangential density matrix $G(r)=J(r)(1+rS)^{-2}$ have expansions
$$
 \begin{split}
   J&=1+Hr+Kr^2,\qquad H=s+v,\quad K=sv-w^2,\\
   G&=1+r(H\,1-2S)+r^2(K\,1-2HS+3S^2)+O(r^3).
 \end{split}                                                       \tag{HW.3}
$$
The tangential gradients and area below are for the base surface. We justify using a cutoff expansion
$$
        w_f\simeq e^{iN\phi(y)}
          \sum_{j=0}^{J_0} N^{-j} U_j(y,t),\qquad
        U_0=\chi e^{-gt},\qquad U_j(y,0)=0\quad(j\ge1),            \tag{HW.4}
$$
where every coefficient is $e^{-gt}$ times a polynomial in $t$ supported over the same patch. Indeed the equation in these coordinates is
$$
      -\partial_r(J\partial_r w_f)
                 -\operatorname{div}_I(G\nabla_I w_f)-Jw_f=0.
$$
After removing the exponential and dividing by $N^2$, the leading operator is $D=-\partial_t^2+g^2$. Taylor expand the coefficients in $r=t/N$. Each next equation has $D U_j$ equal to a known polynomial times $e^{-gt}$. It is solved uniquely with zero value at $t=0$ in this class by the polynomial equation $-P''+2gP'=F$. Thus all calculated terms depend smoothly on finitely many derivatives of the data and metric.

Multiplying by a fixed normal cutoff equal to one near zero costs exponentially small errors on its derivative support. Away from the cutoff derivatives the strong residual before division by $N^2$ is bounded by $C N^{1-J_0}(1+t)^A e^{-c t}$ for some finite $A$, using Taylor's formula in (HW.3) to the needed further orders. These estimates hold also with fixed spatial derivatives at the cost of fixed powers of $N$, and one finite parameter derivative of the original unmodulated expressions costs at most one extra power of $N$ if the phase varies. Taking $J_0$ sufficiently large makes the error between the approximate and true fields smaller than any requested fixed inverse power in $H^1$ by the homogeneous Robin inverse. Local $H^2$ and higher fixed estimates give the same conclusion on the compact patch and for the conormal there, using additional orders. The proof also applies to the conjugate operator with impedance $-i\,\mathrm{Id}$, with exactly the same local expansion. The finite estimates follow directly from this construction. In particular a differentiated expansion for a phase $\phi+\eta/N$ with a parameter-dependent $\eta$ has the same remainder after retaining one or more extra terms and then discarding the unnecessary ones.

For the energy, after removing the exponential use in the collar the integral in $dt\,dS_y$ of
$$
 N J |U_t|^2
  +N\,G\big(i\nabla\phi\, U+N^{-1}\nabla U,
                        \overline{i\nabla\phi\, U+N^{-1}\nabla U}\big)
  -N^{-1}J|U|^2,\qquad U=\sum_j N^{-j} U_j .
$$
All coefficient integrals may be extended to $0\le t<\infty$ by exponential decay. The justified energy expansion follows by substitution. We next compute its first three coefficients.

## HW3. Calculation through inverse first order

With the overall $N$ removed the first quadratic form is
$$
       F_0(U)=\int (|U_t|^2+g^2|U|^2).
$$
Its derivative at $U_0$ on zero-trace variations is zero. The coefficient of $N^{-1}$ in the form is
$$
 F_1(U)=\int\big( t H |U_t|^2+t g^2(v-s)|U|^2
                 +2\Im(\bar U\,\nabla\phi\cdot\nabla U)\big).
$$
Thus $F_0(U_0)=E_{-1}$ and $F_1(U_0)=E_0$ in (HW.2). For the next coefficient write $D=-\partial_t^2+g^2$ with zero boundary value. The real and imaginary linearized sources of $F_1$ at $U_0$, using the convention of dividing the first derivative by two, are
$$
 \begin{split}
   L_R&= (H g-2s g^2 t)\chi e^{-gt},\\
   L_I&= -\left(2\nabla\phi\cdot\nabla\chi+
             \Delta_I\phi\,\chi-2t\nabla\phi\cdot\nabla g\,\chi\right)e^{-gt}.
 \end{split}
$$
The first is obtained by integrating the $t$ derivative in $F_1$ by parts. For an imaginary perturbation $iV$ the cross term gives $2\int(U_0\nabla\phi\cdot\nabla V-V\nabla\phi\cdot\nabla U_0)$, giving the second source. The equation for $U_1$ is $D U_1=-L_R-iL_I$ by the same local expansion of the real Helmholtz equation. The net contribution involving $U_1$ to $E_1$ is therefore
$$
                  -\int\left(L_R D^{-1}L_R+L_I D^{-1}L_I\right).
$$
No $U_2$ term survives since its trace is zero. For $L=(B+Ct)e^{-gt}$ one obtains
$$
 \begin{split}
 D^{-1}L&=e^{-gt}\left[
        \left(\frac{B}{2g}+\frac{C}{4g^2}\right)t+\frac{C}{4g}t^2\right],\\
 \int_0^\infty L D^{-1}L\,dt
     &=\frac{B^2}{8g^3}+\frac{BC}{4g^4}+\frac{5C^2}{32g^5}.
 \end{split}                                                       \tag{HW.5}
$$
The direct term at the next order, from (HW.3) evaluated at $U_0$, is
$$
 \int\left[ t^2g^2(s^2+w^2)\chi^2 e^{-2gt}
                            +|\nabla U_0|^2-|U_0|^2\right] .
$$
In fact the $11$ entry of the quadratic tangential coefficient is $s^2-sv+2w^2$, and adding the normal $K$ gives the displayed coefficient. The curvature contribution after subtracting the $L_R$ cost in (HW.5) is $(2sv-v^2+2w^2)\chi^2/(8g)$ under $dS_y$.

For the rest write $\chi_j=e_j\chi$, $b_j=e_j\log g$ and $c=\operatorname{div}_I e_1$. The direct tangential term, after multiplying its density by $2g$, is
$$
      \chi_1^2+\chi_2^2-(b_1\chi_1+b_2\chi_2)\chi
                               +(b_1^2+b_2^2)\chi^2/2 .
$$
The $L_I$ cost in the same normalization is
$$
         \frac14\left[(2\chi_1+(c-b_1)\chi)^2+b_1^2\chi^2\right].
$$
Subtracting and integrating the term $-c\chi_1\chi$ by parts in measure $dS_y/g$ gives the full expression
$$
 E_1=\frac12\int_I\frac{dS_y}{g}
 \left[\chi_2^2-b_2\chi_2\chi+
   \left(\frac{b_2^2}{2}+\frac{e_1 c}{2}+\frac{c^2}{4}
         +\frac{2sv-v^2+2w^2}{4}-1\right)\chi^2\right].           \tag{HW.6}
$$
For this integration the divergence of $e_1$ in the indicated measure is $c-b_1$.

Use the tangential Levi-Civita connection. Symmetry of the Hessian of $\phi$ gives $\nabla_{e_1} e_1=b_2 e_2$ and by the definition of $c$, $\nabla_{e_2}e_1=c e_2$. The Gauss equation reads
$$
                      e_1 c-e_2 b_2+b_2^2+c^2=-K .
$$
This follows also by computing the $e_2$ component of $R(e_1,e_2)e_1$ from these connection coefficients. In measure $dS_y/g$ the divergence of $e_2$ is $-2b_2$. Substitute the Gauss equation into (HW.6) and integrate $e_2 b_2$ by parts. The result is
$$
       E_1=\frac12\int_I \frac{dS_y}{g}
                \left[(\chi_2-b_2\chi)^2
                     +(w^2-(c^2+v^2)/4-1)\chi^2\right].
$$
Since $\kappa_c^2=c^2+v^2$ and $\chi_2-b_2\chi=g\partial_l(\chi/g)$, the coarea formula gives exactly (HW.2).

## HW4. The cross term and its two possible negative orders

Suppose on the patch $P=p(\cos\theta,\sin\theta)$ is a real two-vector with $p>0$ and $\theta$ a smooth real phase. Write $J$ for the positive quarter turn of pairs in this part and let $a$ be a real smooth scalar. For the real carrier
$$
              h_N=\chi\cos(N\phi)/p
$$
consider the cross term
$$
         \mathcal B(h_N)=\int_I (a J P h_N)\cdot L(P h_N).
$$
Here $L$ acts on each component. For $D^j E_l$ denoting variation in the scalar phase $\phi$ in (HW.2), with $\chi$ kept fixed, one has
$$
 \begin{split}
     4\mathcal B(h_N)
       ={}&N^{-1}D^2 E_{-1}[\theta,a]+N^{-2}D^2 E_0[\theta,a]\\
          &+N^{-3}\left(D^2 E_1[\theta,a]
                     +\tfrac16 D^4 E_{-1}[\theta,\theta,\theta,a]\right)
                                    +O(N^{-4}).                    \tag{HW.7}
 \end{split}
$$
Indeed twice $\mathcal B$ is the derivative at $\delta=0$ of the sum of energies for the two real inputs
$$
              \chi\cos(N\phi)
             \big(\cos(\theta+\delta a),\,\sin(\theta+\delta a)\big).
$$
This sum equals the energy of $\chi\cos(N\phi)e^{i(\theta+\delta a)}$ because $L$ is real symmetric. Expand the cosine. The cross terms between opposite oscillations are smaller than any prescribed fixed inverse power by (HW.4) and integration by parts against $2N\phi$, also after one $\delta$ derivative. Hence the sum is one fourth the sum of the energies in (HW.2) for the two phases $\phi\pm(\theta+\delta a)/N$ up to these errors, using conjugation invariance. Taylor expansion in the phase shifts now proves (HW.7). This derivation retains the subprincipal term even where the leading test degenerates.

The first derivative test from the cross term is
$$
            D^2 E_{-1}[\theta,a]
                 =\int_I\frac{\chi^2}{g}(e_2\theta)(e_2 a).         \tag{HW.8}
$$


# Full two-phase pressure steering on an exact resonant room

## DC1. The conclusion and the phases used for control

Work in the actual right-angle one-room mirror model at one, with fixed envelope $O$, actual incident wave $e^{iz}$ and its pressure pair $g$. All physical control takes place on a compact subset of the open buried side $I$ at positive distance from the edge. Suppose the **complete** Dirichlet eigenvalue one on $Q$ is double. Let $u=(u_1,u_2)$ be a real orthonormal basis, and let
$$
               P=\partial_\nu u|_I,\qquad B=\partial_\nu u|_\Sigma.
$$
These are actual Dirichlet mode pressures, not Robin pressures or exterior loads. Both normals are out of the room. On a patch in $I$ use a regular phase
$$
            P=p(\cos\theta,\sin\theta),\quad p>0,\quad
                        |\nabla_I\theta|>0 .
$$
The phase $\theta$ is local to this chapter. It is not a rim coordinate. Require one of the following, on a relatively compact smooth patch.

* A regular level has an embedded subarc on which some real $y$ of compact support satisfies
$$
           \int\big(|\partial_l y|^2-(1+\kappa_c^2/4)y^2\big)\,dl<0 .
                                                               \tag{DC.1}
$$
Here $l$ denotes arclength and $\kappa_c$ the ordinary space curvature. Length greater than $\pi$ suffices by the interval sine test and smoothing.
* There is a regular embedded **closed** level in the patch, with no length condition.

Use an open coordinate rectangle around the chosen arc, or a thin annulus foliated by the closed levels. Call this region $\mathcal P$. Shrink across levels to retain the strict condition. The regular phase of any other independent frame is a reparametrization on a small phase range, so the same level geometry works. Fix $0<\sigma<1/2$.

**Theorem DC.** Take any fixed target $Z_0\in L^2(\Sigma;\mathbb R^2)$ and any $\epsilon>0$. For every sufficiently small $\delta>0$ there is a physical room obtained by a real smooth graph motion supported in $\mathcal P$, with the **same** complete doublet at one and a real basis on it of pressure $B_\delta$ on $\Sigma$ such that
$$
     \|B_\delta-B-\delta Z_0\|_{L^2(\Sigma)}\le\epsilon\delta ,
     \qquad
     \|\mathrm{motion}\|_{C^m}\le C_m\delta^{1/2-\sigma}
                          \quad(m=0,1,\ldots).                    \tag{DC.2}
$$
Here the smallness threshold may depend on $Z_0,\epsilon,\sigma$ and the starting geometry. The same construction works with the indicated fixed loss of exponent for any prescribed finite list of norms, or with constants $C_m$ for all fixed orders as proved below. The basis need not remain orthonormal; its change relative to a smooth orthonormal frame is small. One can prescribe **exactly** the projected increment $\delta\Pi Z_0$ on any given finite-dimensional subspace, $\Pi$ its real orthogonal projection, still satisfying (DC.2). The statements hold from any initial real independent basis. No visibility or nondegeneracy of the first derivative of those observations is assumed.

In particular for the true full pressure experiment define
$$
             \Psi=\min_{D\in\mathbb R^{2\times2}}
                              \|BD-g\|_{L^2(\Sigma)}^2
$$
with pairs regarded as rows for the right matrix action. For $B$ with invertible $\int_\Sigma B^t g$ and positive $\Psi$, there are strict decrements of $\Psi$ by arbitrarily small motions preserving the **exact** full resonance. More precisely $\Psi_{\rm new}\le (1-\delta)\Psi$ for all sufficiently small $\delta>0$. This applies also after the update as long as $\Psi$ is positive and the update is small. No lower bound on a common allowed fraction over a trajectory is asserted. In particular the theorem is not obtained by imposing a small residual bound as an input.

The key additional steps relative to a negative second variation of one loss are cancellation of an entire unwanted distributed charge **before** observation, realization of a positive cone dense in the full trace space and a finite-dimensional restoration. A growing frequency parameter below makes the first-order response at the remote face negligible. Smoothness allows a slower-than-any-power choice by a diagonal argument. We will specify the parameters explicitly.

## DC2. A real linear transfer of boundary pairs

Use column notation for vectors in the quarter turn $J(x_1,x_2)=(-x_2,x_1)$. For a smooth pair $f$ supported in $\mathcal P$ let $w=w(f)$ be the two real solutions, orthogonal in volume to the two modes, with boundary values $f$ on $I$ and zero on $\Sigma$, and
$$
          (-\Delta-1)w_j=\sum_i u_i A_{ij}(f),\qquad
                      A_{ij}(f)=\int_I P_i f_j .                  \tag{DC.3}
$$
Indeed a lifting supported near this patch exists; Green's identity gives precisely these coefficients and the remaining zero-Dirichlet equation is inverted on the orthogonal complement. Write
$$
  \mathcal T(f)=\big(\mathrm{sym}\,A(f),\partial_\nu w(f)|_\Sigma\big)
         \in\mathcal Y=\mathrm{Sym}_2(\mathbb R)
                               \oplus L^2(\Sigma;\mathbb R^2),
              \qquad \Lambda f=\partial_\nu w(f)|_I .
$$
Here $\mathrm{sym}\,A=(A+A^t)/2$. The scalar map acts separately on each coordinate. The comparison energy (HW.1) and symmetry hold with $\Lambda$ real and $L=\Lambda$, by Green's identity and orthogonality. The projected real inverse replaces the dissipative inverse in HW.

We give some regularity details for the transfers below. For the Dirichlet zero-boundary resolvent of $-\Delta-1$ on the orthogonal complement, $L^2$ volume inputs projected to this complement give $H^2$ outputs with a uniform bound at the fixed domain. Interior and smooth-face estimates apply. Near the edge take signed distance coordinates to the two sides and arclength of the nearest edge point. The symmetric weak gradient matrix $A_*$ is identity at the edge. Add to each coordinate $x_k$, $k\ne i$, near side $x_i=0$ the correction
$$
       -x_i\zeta(x_i/x_{3-i})\,
       (A_*)_{ik}(x|_{x_i=0})/(A_*)_{ii}(x|_{x_i=0}),\quad i=1,2,
$$
where $\zeta$ is one near zero and supported on $(-1/3,1/3)$. The collars do not overlap. The quotient is smooth and $O(x_{3-i})$, so first derivatives of the correction are $O(x_{3-i})$ on the collar and second derivatives bounded. The extension by zero is $C^{1,1}$ at the edge. This near-identity change preserves the sides, eliminating the mixed normal terms by conjugation with its derivative on that side. Reflect the solution and right side oddly across both planes, the density evenly and the matrix by reflecting both indices. It remains Lipschitz because of the zero mixed terms. Testing with the doubly odd part gives the equation across the planes. Interior difference quotients yield $H^2$, preserved back in the original coordinates. This also applies to the modes and locally to the exterior $Z$; all normal derivatives measured on $\Sigma$ are in $L^2$. We will use the same estimates after smooth variations supported far from the edge. On the patch smooth estimates hold to any fixed order for homogeneous solutions, and for (DC.3) with smooth lifted data. In particular $\mathcal T$ is continuous in the $C^2$ norm on that fixed compact support.

## DC3. Spectral chart and its true quadratic transfer

For real outward normal height $h$ supported in $\mathcal P$ use a smooth tubular extension with fixed transverse cutoff, moving by identity plus that extension. For small $C^1$ norm this is a diffeomorphism supported off $\Sigma$ and the edge, inside the original opposite material, with the reflected motion on the second obstacle. The envelope, incident field, wall joins and all topology are preserved. On pullback the Dirichlet forms and mass depend analytically on $h$ in a $C^1$ ball, using the Jacobian and inverse metric. Integrate the resolvent on a small circle enclosing just one double eigenvalue. The initial resolvent is bounded from $H^{-1}$ to $H^1_0$ there by spectral expansion, hence the projection after pullback is analytic by the inverse series. Project $u$ and mass-orthonormalize by the positive inverse square root, then rotate analytically so the Eulerian basis derivative is orthogonal in volume to both initial modes. Indeed its initial matrix of inner products is skew by normalization and zero boundary values, so the exponential of the negative of this linear matrix implements the choice. Use $S$ for the energy matrix in this frame minus identity. Thus $S=0$ preserves the whole doublet and excludes any added modes at one for small changes.

Write $\mathcal F(h,D)$ for $(S,B(h)(1+D))$ where $B(h)$ is the $\Sigma$ conormal in this frame and $D$ is a real two by two matrix near zero. The output is analytic into $\mathcal Y$. For example one may work with $C^3$ norm on the heights: the pulled strong equation is bounded from the zero-Dirichlet $H^2$ space to $L^2$ and the circle inverse acts in these spaces by DC2, so the resolvent series also gives $H^2$ analyticity. The fixed charts at $\Sigma$ give the trace. All fixed-order Taylor remainders are controlled by the corresponding powers of the parameter norm. For differentiations at smooth supported heights, local smooth regularity on the moving patch also follows by the same form inversion and the usual nested local estimates.

For a straight normal variation with scalar velocity $h$, the Eulerian derivative has trace $-hP$ on $I$, zero on $\Sigma$, and equation with source $u S'$. Differentiating at fixed points gives this equation from $(-\Delta-1)u(h)=u(h)S(h)$. The wall value follows by differentiating the moving zero and the derivative is orthogonal as above. Thus $u'=w(-hP)$, $S'=A(-hP)$ and
$$
       \mathcal F'(0)[h,D]=\mathcal T(-hP)+(0,BD).              \tag{DC.4}
$$
Here $P$ denotes the **pair** and $h$ is scalar. The first matrix component is onto $\mathrm{Sym}_2$: if a quadratic form vanishes on $P$ everywhere in the patch, it vanishes on an interval of directions. Fix three restoring speeds with invertible matrix derivative. Their use by the implicit function theorem exactly restores $S=0$ at cost $O(\|S\|)$ in each fixed order for nearby parameters.

At second order the Dirichlet value of $u''$ on $I$ is
$$
       -2h\partial_\nu u'-h^2\partial_{\nu\nu}u
                =2h\Lambda(hP)+H h^2 P,\qquad H=\mathrm{div}_I\nu,
$$
by the equation on the zero face. Its source is $u S''+2u'S'$. Orthogonality of $u'$ gives $S''=A(2h\Lambda(hP)+Hh^2P)$ by (DC.3). Consequently for $D=0$
$$
 \tfrac12\mathcal F''[h,h]
  =\mathcal T(G(h))+(0,B D_2(h))+\mathcal R(h),
 \quad G(h)= h\Lambda(hP)+\tfrac H2 h^2P,
 \quad \|\mathcal R(h)\|\le C\|u'\|_2\|S'\|.                    \tag{DC.5}
$$
Here $D_2(h)_{ij}=\frac12\int_Q u_i u_j''$ and its size is bounded by $C\|h\|_{C^3}^2$. The error bound uses the zero-Dirichlet reduced inverse on the orthogonal source $u'S'$ and its conormal estimate from DC2. The formulas do not require a smooth continuation of the eigenfunctions to the interior of the moving material. The Eulerian equations hold by differentiation on interior subsets, with derivatives given by subtracting transport from the fixed-domain pullbacks, smooth on the support and $H^2$ near the fixed corner.

## DC4. Oscillatory transfer and its two types of charges

The calculations of HW1–HW4 up to (HW.8) apply to the real reduced operator of DC2. We include those calculations below. To justify the change of inverse, take a wave packet with boundary value $\chi e^{iN\phi}$ supported on a regular phase patch. The coefficients $A$ in (DC.3) are smaller than every fixed inverse power by integration by parts tangentially. The approximate solution (HW.4) with the normal cutoff has the same property for its mass pairings against the two fixed smooth modes. Indeed tangential differentiation of the amplitudes produces fixed polynomials in $Nr$ times exponential decay in $Nr$, uniformly integrable. The remainder has zero boundary and its forcing has the bounds of HW2 plus the superalgebraically small terms of (DC.3). Its component in the kernel is the negative projection of the approximate solution. The reduced global estimates of DC2 and higher local estimates give the asserted expansion and remainders to arbitrary fixed order, including the conormal on the patch. On $\Sigma$ the approximate wave is zero near the entire face. Hence $\mathcal T$ on such boundary data, as well as $\Lambda$ on a separated patch, is smaller than **every fixed inverse power** in its indicated norm. The conclusions allow an additional fixed smooth phase of modulus one in the amplitude and differentiation in a fixed smooth phase parameter, by using additional orders. A finite cover and partition give the same expansion on an annulus with single-valued complex exponential and local lifts of the phase. The local construction of the coefficients commutes with patching by uniqueness of the polynomial transport problems, or can be used directly with the globally defined phase differential.

For a real carrier
$$
              h_N=\chi\cos(N\phi+\psi)/p
$$
with smooth compactly supported real $\chi$ and nonstationary $\phi$, $\mathcal T(-h_N P)$ is therefore superalgebraically small. The boundary expression $G(h_N)$ has an expansion on the patch in integer powers from $N^1$ down, with a smooth nonoscillatory part $m_N$ and oscillatory terms at twice the frequency. At any prescribed finite order this means a finite sum of smooth amplitudes times powers of $N$, with or without the exponential and its conjugate, and remainder $O(N^{-k})$ in $C^2$ for any prescribed $k$ by going far enough. This follows directly by taking the normal derivative in (HW.4) and multiplying by $h_N$. Thus in $\mathcal T(G(h_N))$ the oscillatory part is negligible to arbitrary order.

Decompose $m_N$ along $P$ and $JP$. Its component parallel to $P$ is removed by a **real first-order increment** via (DC.4). The remaining component is $(JP/p^2)\,m_N\cdot JP$. Its scalar charge is determined in each order by testing against any smooth $a$:
$$
  \int_I a\, JP\cdot m_N
             \ \sim\int_I h_N\,a JP\cdot\Lambda(h_N P).          \tag{DC.6}
$$
Here $\sim$ denotes agreement of the expansions; the curvature term is parallel and the twice-frequency terms integrate to negligible errors. The cancellation is made before pressure observation, so does not require any estimate on the cost of approximating a prescribed first-order output.

Take $\Phi_N=\phi+\psi/N$ in the calculation (HW.7), denoting a carrier phase here, not the Robin loss. It gives the following two types.

1. With $\psi=0$ all transverse coefficients in (DC.6) above order $N^{-1}$ vanish and the $N^{-1}$ charge $q_1$ has
$$
     4\int_I a q_1
       =\int_I\frac{\chi^2}{|\nabla\phi|}\,(e_2\theta)(e_2 a),
                       \qquad e_2\perp\nabla\phi,\ |e_2|=1 .      \tag{DC.7}
$$
2. Let $\phi=\theta$, write $e_1=\nabla\theta/g_0$, $g_0=|\nabla\theta|$, let $T$ be the unit tangent to the levels and $w$ the mixed curvature of HW in this frame. On an open rectangle take a smooth $\psi$ solving
$$
                              T\psi=w .                         \tag{DC.8}
$$
This is just integration along the arcs. On a closed-level annulus write $L(\theta)$ for level length, choose an integer $m$ and put
$$
     b(\theta)=\left(2\pi m-\int_{\{\theta\}}w\,dl\right)/L(\theta),
                      \qquad T\psi=w+b(\theta).
$$
Then $e^{i\psi}$ is smooth single-valued by integration starting at a smooth transverse section. For the following cancellation on the annulus take $\chi=g_0\,\xi(\theta)$, where $\xi$ is a smooth interval cutoff. On the open rectangle $\chi$ is arbitrary.

We compute (DC.6) through order $N^{-3}$ in case 2. In particular we must eliminate the whole order $N^{-2}$ charge for **arbitrary** $a$. The principal second variation from (HW.8) starts at zero. At $\Phi_N$ the perpendicular unit vector is
$$
       T_N=T-N^{-1} (T\psi)e_1/g_0+O(N^{-2}).
$$
Thus the first variation of (HW.8) in that small phase change contributes $-\chi^2(T\psi)(T a)/g_0$ to the integrand at order $N^{-2}$ in four times (DC.6). For $E_0=\frac12\int v\chi^2$ the first variation in direction $a$ is $-\int\chi^2 w(T a)/g_0$ by the variation of the unit tangent. The derivative of this in direction $\theta$ gives $+\int\chi^2 w(T a)/g_0$ since the gradient scales and the frame is unchanged. Their sum vanishes by (DC.8), or in the annular case by integration of
$$
                    -b(\theta)\xi(\theta)^2 (T a)\,d\theta\,dl
$$
over the closed curves. Thus the scalar charge begins at order $N^{-3}$. This cancellation for every $a$ is stronger than testing only functions of $\theta$. Denote the coefficient at that order by $q_3$.

To identify its pairing when $a=A(\theta)$, the first term in (HW.7) gives at order $N^{-3}$ the integral of $\chi^2 A'(T\psi)^2/g_0$. The second gives the integral of $-2\chi^2 A'w(T\psi)/g_0$: the Hessian on two directions parallel to $\nabla\theta$ stays zero at $\phi=\theta$, and at $\Phi_N$ each direction has perpendicular component $-(T\psi)/N$ times its scalar derivative in $\theta$. Explicitly for a gradient phase with length $g$, Hessian directions $v_1,v_2$ denoting variations of that phase, the cross entries multiplying $(e_1v_1)(e_2v_2)+(e_2v_1)(e_1v_2)$ in $D^2 E_0$ are $\chi^2 w/g^2$, and the parallel-parallel entry is zero by homogeneity. The fourth-variation term of $E_{-1}$ vanishes since it is affine under these parallel variations. From (HW.2), with $y=\chi/g_0$, the remaining term $D^2 E_1[\theta,a]$ is
$$
       \int A'(\theta)d\theta\int_{\{\theta\}}
         \big(|\partial_l y|^2+(w^2-\kappa_c^2/4-1)y^2\big)\,dl .
$$
Indeed replacing the central phase by $B_0(\theta)$ with $B_0'>0$ leaves its levels and frame unchanged and multiplies the integrand in the $\theta$ integral for $E_1$ by $1/B_0'$; take the two derivatives at identity. Combining and using $dS=d\theta\,dl/g_0$ gives
$$
  4\int_I a q_3
     =\int A'(\theta)d\theta\int_{\{\theta\}}\!
       \left(|\partial_l y|^2+
               ((T\psi-w)^2-\kappa_c^2/4-1)y^2\right)\,dl .       \tag{DC.9}
$$
The mixed curvature has been canceled on the arc, with a controlled winding error on a loop. On a closed level of length $L$ choose $m$ nearest to $\int w\,dl/(2\pi)$ on that level. Then $|b|\le\pi/L$. The unit tangent of a closed space curve has mean zero in arclength, so by periodic Fourier expansion $\int\kappa_c^2\,dl\ge 4\pi^2/L$. For $y$ constant along the level this leaves a strictly negative bracket for nonzero $y$, due to the last unit term. The same $m$ works with a strict negative integral on nearby levels by continuity. On arcs (DC.1) supplies the analogous sign for $y$ supported in the arc. Consequently if $A'>0$ on a subinterval, support the cutoff there to achieve strict negativity in (DC.9).

## DC5. Density of the cone of distributed second-order responses

Consider in $\mathcal Y$ the sum of the entire linear range (DC.4) with the finite nonnegative combinations of vectors
$$
           \mathcal T\big((JP/p^2)\,q_k\big),\qquad k=1,3          \tag{DC.10}
$$
for the respective types. Its closure is the entire Hilbert space. We give the separation proof, including the issue of merely $L^2$ pressure tests on the **whole** open face.

Suppose $(M,\ell)$ pairs nonnegatively with this cone, using the Frobenius pairing with a real symmetric $M$ and the real Hilbert pairing on pairs. It annihilates the linear range. The matrix directions imply $\int_\Sigma B_i\ell_j=0$ for every $i,j$. Let $Y_j$ denote the transposed Dirichlet solution with trace $\ell_j$ on $\Sigma$, zero on $I$, orthogonal to the modes. More precisely, with $R$ the zero-boundary reduced inverse on volume sources, defined to be zero on the eigenspace, define by Riesz
$$
                 (Y_j,f)=-\int_\Sigma \ell_j\,\partial_\nu R f .
$$
It belongs to $L^2(Q)$ by DC2. Consequently for every $\psi\in H^2\cap H^1_0(Q)$
$$
                  (Y_j,(-\Delta-1)\psi)
                         =-\int_\Sigma \ell_j\,\partial_\nu\psi  \tag{DC.11}
$$
since removal of the modal projection does not change the pairing. These solutions are homogeneous in the interior and smooth up to the control patch, with zero trace there. Indeed approximate $\ell_j$ in $L^2$ by smooth compactly supported data orthogonal to $B_i$, maintaining the constraints with two fixed tests. The two $B_i$ are independent on every open piece by Cauchy uniqueness. Solve with smooth lifted data and the reduced inverse, giving exactly (DC.11). The solutions converge in volume by the transposed estimate and in any fixed smooth order on smaller buried patches by local homogeneous estimates. In particular Green's identity, first for these smooth data and then by this convergence, gives
$$
             \int_\Sigma\ell\cdot\partial_\nu w(f)
                            =\int_I f\cdot\partial_\nu Y .
$$
In fact $\int Y_j(-\Delta-1)w_j=0$ by volume orthogonality and the only boundary terms are the two displayed pairings with opposite signs.

The dual pair therefore acts on $\mathcal T(f)$ by pairing $f$ with
$$
                        Q_*=P M+\partial_\nu Y
$$
on the patch. It vanishes on $-hP$, so $Q_*=a JP$ there for a real smooth $a$. By (DC.7) we must have $(v\theta)(v a)\ge0$ for every unit tangent $v$ on this patch: choose a phase whose gradient is perpendicular to $v$ at the point and use a localized $\chi$. Thus $da$ is a nonnegative multiple of $d\theta$, by allowing the component tangent to the level to vary with transverse component fixed. The connected levels imply $a=A(\theta)$ with $A'\ge0$. Equation (DC.9) excludes strict positivity anywhere by the choice of the patch. It follows $a$ is constant. This means that $Y+u M$ agrees in Cauchy data with $a Ju$ on an open patch, where $Ju$ means the quarter turn of the two entries. By zero extension and continuation these two solutions agree throughout $Q$. Orthogonality to the modes gives $Y=0$, then (DC.11) gives $\ell=0$ by arbitrary normal tests supported in the open face. Also $M$ is symmetric whereas a quarter turn is skew, so $M=0$ by independence. This proves the cone assertion by real separation.

## DC6. Physical realization of the cone

Here we keep the entire response in the strong $L^2$ norm. Fix a finite sum from the cone. It can also range over the convex hull of finitely many such sums. Write its linear part as $\mathcal T(-h_0 P)+(0,B D_0)$ and its other terms with nonnegative coefficients $\lambda_i$, types $k_i=1$ or $3$, and carriers from DC4. The choice can be made continuously in the convex weights by just taking the union of lists and combining the linear parts. Take
$$
           H_N=\sum_i \sqrt{\lambda_i}\,N_i^{k_i/2} h_{N_i}^{(i)},
                 \qquad N_i=c_i N .
$$
Choose distinct positive integers $c_i$ successively so large that the phases $c_i\phi_i\pm c_j\phi_j$ have gradient bounded away from zero on overlapping supports, by the individual lower and upper bounds. Thus the off-diagonal products in (DC.5) are all negligible after $\mathcal T$: expand the normal derivatives to sufficiently high order and use the transfer estimate of DC4 for the resulting nonstationary amplitudes, including remainders controlled in $C^2$. The same argument applies to twice-frequency terms. It follows that
$$
  \mathcal T(G(H_N))=
    \mathcal T(k_N P)+
       \sum_i\lambda_i\,\mathcal T((JP/p^2)q_{k_i}^{(i)})+O(1/N). \tag{DC.12}
$$
Here $k_N$ is the scalar projection coefficient of the retained nonoscillatory part on $P$. Retain through order zero after the powers $N_i^{k_i}$ are included. By DC4 no higher transverse terms survive. This is a finite polynomial expression in powers of $N$ with smooth compactly supported coefficients. The errors in (DC.12) and the arbitrary inverse-power smallness of $\mathcal T(-H_N P)$ are uniform on the convex hull. The first frame derivatives have volume norms bounded by a fixed polynomial in $N$, by the lifting estimate. Consequently $\mathcal R(H_N)$ in (DC.5) is negligible to arbitrary order.

Use the actual parameters
$$
   h=\sqrt\delta H_N+\delta(h_0+k_N),
                \qquad D=\delta\big(D_0-D_2(H_N)\big).
$$
Thus (DC.4) removes exactly the parallel part in (DC.12), and the frame part of (DC.5) is canceled. In the expansion of $\mathcal F(h,D)-\mathcal F(0,0)$ all higher remainders and mixed terms not yet counted are bounded by $C\delta^{3/2} (1+N)^C$ for parameters inside the fixed chart, by the analytic Taylor estimates of DC3. All parameter norms of each fixed order are bounded by $C_r\sqrt\delta (1+N)^{C_r}$, since the list is fixed.

Choose integers $N=N(\delta)$ tending to infinity with $\log N=o(|\log\delta|)$ and $\|\mathcal T(-H_N P)\|=o(\sqrt\delta)$ uniformly in the weights. For example for each integer $m\ge2$ the latter norm is $\le C_m N^{-2m}$, so using $N=\lceil\delta^{-1/m}\rceil$ makes it at most $\delta$ for sufficiently small $\delta$ depending on $m$. Pass successively through $m=2,3,\ldots$ at strictly decreasing positive thresholds tending to zero. Thus the output increment divided by $\delta$ converges in norm, with error tending to zero uniformly, to the prescribed sum in the sense of approximation by that sum for each choice of weights. Every fixed motion norm is $O_r(\delta^{1/2-\sigma})$ for the same choice, with a single sufficiently small chart threshold and order-dependent constants. For each fixed $\delta$ all the parameter choices are continuous in the weights, including at zero weights.

For the exact projection addendum, let $L$ be the given finite-dimensional observation space and take a small nondegenerate simplex about $\Pi Z_0$ in $L$. Use targets $(0,Z_i)$ in $\mathcal Y$ with $Z_i=Z_0-\Pi Z_0+$ the respective vertex. Take the size sufficiently small compared with $\epsilon$. Approximate the targets by cone sums within $\eta$ by DC5, where $\eta>0$ can be arbitrarily small for this fixed simplex. Apply the preceding construction to their convex hull. Its matrix component is $O(\eta\delta)+o(\delta)$, so DC3 restores it **exactly** with a change in the pressure of at most $C\eta\delta+o(\delta)$ by the fixed restoring map. The constant here is local to the base derivative and restoring speeds, independent of how the cone sums were chosen. The restoration depends continuously on the weights. At sufficiently small $\delta$ the projected increment divided by $\delta$ therefore differs from the point of the simplex with those weights by at most $(1+C)\eta+o(1)$. Taking this less than the inradius about $\Pi Z_0$, the image contains $\Pi Z_0$. Indeed on a closed ball about that point in the simplex the map sending $x$ to $\Pi Z_0+x-$ the projected output is a self-map and has a fixed point by Brouwer. The resulting full error is below $\epsilon$ after division by $\delta$. When $L=0$ use the single center and just restore the matrix. This proves (DC.2) with all levels of the Dirichlet operator accounted for. For a different initial basis postmultiply by its fixed invertible matrix; the proof works with the transformed observations, or one applies the simplex argument after postmultiplication in the full pressure space.

## DC7. The full physical objective and the missing uniformity

The least-squares matrix for $\Psi$ is unique since the two conormals are independent. It is invertible under the stated projection test. Use the corresponding initial basis, so its pressure is $B_*$ and $\|B_*-g\|=\sqrt\Psi$. Apply (DC.2) with $Z_0=g-B_*$ and error allowance $\sqrt\Psi/4$. The residual norm using this updated basis is at most $(1-3\delta/4)\sqrt\Psi$; reoptimizing cannot increase it. Squaring gives the claimed decrease for small $\delta$. The chosen regularity, level test and invertibility persist under sufficiently small motions in fixed finite orders by strictness and smooth dependence on the patch. For a closed regular level use a small tubular annulus and the implicit function theorem for the nearby loop. Thus the argument applies again when the new residual is nonzero. Neither full pressure fit nor the spectrum uses a second incident wave.

Zero of $\Psi$ gives two real Dirichlet modes with the exact same-direction real conormals of the actual exterior total $Z$. Glue their complex combination on $Q$ to $Z$ on $E$. Both value traces are zero; Green's formula on the open interface has no residual by the same-direction conormals. The result is locally finite energy up to the complete wall by trace gluing on the Lipschitz pieces, with zero physical trace there. Interior tests avoid the boundary seam. The scattered part remains outgoing and the incident coefficient remains one, giving $U_A$ by uniqueness. Reflection preserves the prescribed incidence and $Z$ is even by the symmetric exterior, so the two full complex far fields agree. Conversely at equal far fields Rellich and continuation in $E$ identify both actual totals there with $Z$ by the two zero faces and uniqueness. Restriction on the room then supplies the two modes and $\Psi=0$. For any fixed impedance of the model the imaginary part estimate after subtracting the chosen modes also gives $\sqrt\Phi\le C\sqrt\Psi$, without any monotonicity assertion about $\Phi$ along these pressure steps.

The estimate is infinitesimal in the target size on the **same** resonant member. It controls the full complement of the prescribed finite observations to arbitrary relative precision for that target. It does not promise a uniform threshold on the unit sphere of this infinite-dimensional space. In particular the cone approximation constants can grow without bound with changing targets. It has not been shown that consecutive choices pay enough total decrease to reach zero with a smooth limiting wall.


# Exact simultaneous response of the ordinary full pressure loss, the four-power loss and the entire doublet

## EQ1. Statement

Use DC with the regular-level test (DC.1) or its closed-loop alternative. Keep the **one fixed** impedance of (5), with the four indicated powers, profiles, actual exterior pressure and small constant. Keep $O$ fixed. The objective $\Psi$ is the ordinary squared $L^2$ pressure distance to the full doublet traces as in DC7, with no alteration of the metric. Assume the matrix $\int_\Sigma B^t g$ is invertible and the match fails, so that both losses are strictly positive.

Use any finite independent real $L^2$ tests $\ell_1,\ldots,\ell_b$ on pairs that are smooth and supported in the open face away from the edge, with the additional independence
$$
         E_*=2(BC_*-g)C_*^t\notin\operatorname{span}\{\ell_i\},
 \qquad C_*=(\int B^t B)^{-1}\int B^t g .                        \tag{EQ.1}
$$
The matrix and integrals use the orthonormal basis at the given room. The test list may be empty. In particular when $E_*$ does not vanish on any whole rim collar, the additional independence is automatic.

**Theorem EQ.** On a single finite-dimensional family of buried graph motions and real basis changes, fixed at the given room, the map to
$$
     \left(\Phi,\ \Psi,\ 
          \big(\langle\ell_i,\widetilde B\rangle\big)_{i=1}^b\right)
                                                                  \tag{EQ.2}
$$
on the exact doublet constraint fills a neighborhood of its current value. Here $\widetilde B$ is the pressure pair of the varying real basis and the two losses are basis-independent. For any target increment of Euclidean norm $d$ sufficiently small, the motion in every $C^m$ and the basis change relative to the moving frame can be taken at most $C_m\sqrt d$. In particular there are genuine finite steps with
$$
          \Phi_{\rm new}=(1-\eta)\Phi,\qquad
          \Psi_{\rm new}=(1-\eta)\Psi                           \tag{EQ.3}
$$
for every sufficiently small positive $\eta$, at unchanged prescribed finite observations. This can be done again at the new point. No assumption is made that the first derivative of $\Psi$ is nonzero. Only the current room needs to be fixed for the list-free conclusion. The estimate also holds locally uniformly in a sufficiently small smooth chart neighborhood of a given member, with transported finite choices as in the proof. The step size still depends on the room and on the observation space.

This result concerns actual exteriors at the given plane wave and actual doublets. It is a local pressure and motion assertion; it does not supply a uniform budget to continue to zero. The extra motions compared with DC can be arbitrarily near the seam but all have compact support in $I$.

## EQ2. A quadratic openness fact

Consider a smooth finite-output map $F$ into $\mathbb R^d$, defined on the finite-dimensional slices of a space of parameters at the origin, with consistent differentials. Suppose for every nonzero $\lambda$ annihilating the first derivative there is a subspace of dimension $d+1$ on which $\lambda\cdot F''$ is negative definite. Then on a **fixed** finite-dimensional slice the image contains every sufficiently close target $z$ with cost at most $C\sqrt{|z-F(0)|}$.

Indeed take finitely many parameters spanning the first image. Cover the compact unit annihilator by finitely many open sets of strict negativity on the given subspaces, and adjoin their bases. In this finite space take a Euclidean norm. On a sufficiently small closed ball minimize
$$
                    |F(x)-z|+\epsilon |x|^2 .
$$
There exist fixed $\epsilon>0$ and such a ball for which every sufficiently close target is attained at the minimum. To see this, on the unit annihilator some listed subspace has Hessian bounded above by $-\alpha$ times the squared norm with uniform $\alpha>0$ by compactness. Use the same statement with $\alpha/2$ near that annihilator and at nearby parameters. Away from this neighborhood $|F'(0)^t\lambda|$ has a positive lower bound for unit vectors; it stays bounded below on a small ball. Choose $\epsilon$ with $2\epsilon<\alpha/2$ and the ball so small that $2\epsilon|x|$ is below this lower bound. If the annihilator has no unit vector use just this latter argument. The minimizer is interior for sufficiently small target change, with $\epsilon|x|^2\le |F(0)-z|$. If the residual is nonzero its unit direction $\lambda$ satisfies $F'(x)^t\lambda=-2\epsilon x$. Thus it is near the annihilator. Some negative subspace must intersect $\ker F'(x)$ nontrivially by dimension. In such a direction the Hessian of the residual norm equals that of $\lambda\cdot F$ because the derivative vanishes. This contradicts minimality even with the penalty. The same finite choices work under small $C^2$ changes of the map with the origin value recentered.

## EQ3. The cokernel and the entire edge

Extend the outputs by $S(h)$ of DC3. In a neighborhood allowing splitting, use the two continued frame members for the least-squares formula and observations even when $S\ne0$. This defines a smooth map on each finite parameter space by DC3 and the Robin inverse. At $S=0$ the data have exactly their stipulated meaning. For the current derivative the functional of the trace increment in $\Psi$ is the pairing with $E_*$ by the normal equations of the minimization. In particular $E_*$ annihilates $BD$ for every matrix $D$.

Let a linear combination annihilate the derivative. Write its coefficients as $M$ on $S$, $\alpha$ on $\Phi$, $\beta$ on $\Psi$ and $c_i$ on the observations. The effective pressure test
$$
                       \ell=\beta E_*+\sum_i c_i\ell_i
$$
annihilates $BD$ for every $D$. The adjoint represented in DC5 is therefore available even before we prove $\alpha=0$. On $I$, in the distributional sense and classically off the seam,
$$
           -P\cdot(PM+\partial_\nu Y)
                     -\alpha\,\Im(b_{\rm R}^t b_{\rm R})=0 ,     \tag{EQ.4}
$$
where $b_{\rm R}$ is the pair of actual auxiliary Robin conormals on $I$. Every smooth compactly supported normal velocity can be used at this stage. No assumption of a local rank on a chosen strip was made.

Here $\partial_\nu Y\in L^4(I)$. We give the edge argument. By the double-Dirichlet expansion in the Robin proof (the local homogeneous Dirichlet calculation on the exterior applies equally to each chamber mode), the first terms of $g,B$ on the face in the same smooth distance chart are $s G(\theta)+O_*(s^{2-1/16})$ with differentiated remainders. The local equations have zero data on both sides and smooth coefficients, so this uses only the first Dirichlet extraction, regardless of later logarithms. Consequently $\ell$ has a lifting in $H^2(Q)$ vanishing on $I$. In simultaneous quadrant coordinates $X,Y$ take the leading term as $X G_0(\theta)$ with a smooth cutoff and lift the remaining term of order $2-1/16$ on $X>0$ by multiplication by a cutoff of $Y/X$, equal to one at zero and supported below two. Its derivatives through order two are square integrable since the second derivatives cost at most $C X^{-1/16}$ on that support. Smooth changes of tangential coordinates preserve the stated estimates. Use ordinary smooth lifts away from the rim. The orthogonality of $\ell$ to the conormals gives solvability by the reduced inverse, hence $Y$ is $H^2$. The derivative trace is in $H^{1/2}$ on each smooth side by local extension and the trace theorem, so in $L^4$ in dimension two.

Now $P=O(y)$ on $I$ where $y$ denotes distance to the seam. Thus the integral of the absolute value of the first term in (EQ.4) on $r<y<2r$ is $O(r^{7/4})$ by Hölder's inequality. With $\alpha\ne0$, the continuous coefficients of all powers of $\Im(b_{\rm R}^t b_{\rm R})$ through exponent $88/128$ must be zero: its first nonzero term of exponent $a$ would give an absolute integral bounded below by $c r^{1+a}$ on some angular interval. The four-power argument then gives $V V^t=0$ and $\Phi=0$, impossible. Hence $\alpha=0$. If $\ell=0$, independence (EQ.1) would imply $\beta=c_i=0$ and the rank of the three matrix entries gives $M=0$. For any nonzero annihilator we thus have $\ell\ne0$.

## EQ4. Negative index without a bound on the number of observations

Let $d=5+b$ be the total output dimension including the three matrix entries. On the steering patch the pair $Q_*$ for $(M,\ell)$ is $a JP$ by (EQ.4). Since $(M,\ell)$ is nonzero, DC5 supplies a carrier of type $k=1$ or $3$ with
$$
                              \int a q_k<0.
$$
In fact nonnegativity for every carrier would imply $a$ constant and then $(M,\ell)=0$. Use $d+1$ copies of this carrier, with the same amplitude and phase correction, at frequencies $jN$, $1\le j\le d+1$, and with basis parameters zero. Denote their velocities by $h_j$. For each fixed $j$ the contribution of (DC.5) to the Hessian of the given combination on $h_j$ equals
$$
                 2(jN)^{-k}\int_I a q_k+O(N^{-k-1}).
$$
Indeed $Q_*\cdot P=0$ pointwise eliminates the parallel part. The frame term vanishes by $\int B_i\ell_j=0$ and the error is superalgebraically small by DC4. This calculation uses the order $-2$ cancellation on the *entire* test $a$ in case 3. For distinct indices the mixed Hessian of this part is superalgebraically small by nonstationarity of the sum and difference, as in DC6 including the estimate on the source error. The other contribution, from the dependence of the optimizing pressure matrix on the frame pressures, is a bounded bilinear form on the two first conormal variations, by the least-squares formula with invertible Gram matrix. It too is superalgebraically small by DC4, even on the diagonal. The Robin Hessian contributes nothing since $\alpha=0$.

At sufficiently large **fixed** $N$ the resulting matrix is negative definite, which also gives independence of these $d+1$ parameter directions. This proves the hypothesis of EQ2 for every nonzero annihilator, without requiring that the same test carrier work for two different annihilators. Apply EQ2, prescribing zero for the spectral matrix, and use equivalence of norms on this finite slice to prove (EQ.2) and (EQ.3). The parameterized graphs have compact support in the open buried side, and the full cluster and all physical assertions persist as in DC3. If the initial pair is represented in a different basis, transport its matrix change to the observations and to their independence tests.

## EQ5. Repetition and its cost

One may center the same finite test motions in smooth normal charts of sufficiently nearby rooms, transporting their supports and multiplying by smooth nonvanishing normal factors if the common reference graph is used for the motions. Transport the initial frame by the spectral projection and orthonormalization, or carry along a nearby independent basis. The inverses and variations used in the proof, as functions of the finite motion parameters, are continuous through two derivatives under such changes. This follows for the Robin problem from the pulled-back weak operator and fixed face traces, and for Dirichlet spectra from the $H^2$ inversion in DC3. In the latter the coefficients up to one derivative converge uniformly on pulling back by smooth diffeomorphisms fixing $\Sigma$ pointwise. In an edge collar use simultaneous smooth quadrant coordinates of the two moving sides, straightening to the old quadrant with the same normalized tangential edge parameter and same coordinates on $\Sigma$. For example graph the moving buried side over the old one along a smooth vector transverse to it and tangent to $\Sigma$ on $\Sigma$, using its flow. Such a field is obtained by extending the inward face tangent transverse to the seam from $\Sigma$ and using the open condition of transversality in the collar. The graph height vanishes at the seam; extending it constantly along flow lines with a fixed cutoff gives the required change fixing $\Sigma$. The conormal there is transformed by a smoothly varying multiplier on the zero Dirichlet trace. These changes converge smoothly to the identity. Thus the uniform perturbation statement of EQ2 applies. The strict margins in DC7, (EQ.1) and positivity of both losses persist in a small neighborhood. In particular one can choose the first step small enough that a second step with the same fractional decrease is possible.

On a compact smooth family with all these strict margins, choose a finite cover. For as long as the iterates remain in that family (including the basis in the presence of observations), there is a common allowed positive fraction $\eta$, with successive costs in common smooth coordinates bounded by
$$
             C_m\sqrt{\eta(\Phi_0+\Psi_0)}(1-\eta)^{n/2}.
$$
Here we use the Euclidean cost estimate of EQ2 and $(\Phi^2+\Psi^2)^{1/2}\le\Phi+\Psi$. On a compact set of strictly positive losses an infinite such iteration is impossible by continuity. In particular the estimate does not place the iterates in a common safe family approaching zero, where the strict margins and the derivative estimates for the output map could degenerate. The simultaneous step controls two different losses at one member and at its nearby updates. It does not pay the infinite tail.


Use AGENTS.md to verify the above proof for the statement.