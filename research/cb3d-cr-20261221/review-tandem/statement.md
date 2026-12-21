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
