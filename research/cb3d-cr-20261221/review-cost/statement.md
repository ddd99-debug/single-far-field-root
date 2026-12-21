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