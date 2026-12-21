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

