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

