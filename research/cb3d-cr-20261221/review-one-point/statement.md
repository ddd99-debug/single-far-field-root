In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. 

Use the mirrored physical room at the circular crossing. With the true exterior field and the real Dirichlet modes, prove PD and the additional conditional terminal theorem OP. In OP, only the local positive extension specified in (OP.1) is needed from the disk assumptions, along with actual open-face analyticity. Check all estimates through the true conormal including the full spatial cone, constants under order-dependent rescaling, the angularly localized deformations and the final series. No construction of data satisfying the divergent series is asserted.
# Continuation of both physical pressure tests in a tangent complex region

## PD1. A density test on the actual face

Use the circular mirror model in the question. In the **reflected** coordinates on $\Sigma$ put
$$
 u=(\rho-b-x)/\sqrt2,\qquad a=(\rho-b+x)/\sqrt2,\qquad
 z_{\rm phys}+iy_{\rm phys}=\rho e^{i\theta}.
$$
Thus $\Sigma$ has $a=H(u,\theta)$, $u>0$, and the other wall is $u=H(a,\theta)$ on both its signed arms. The signed graph is smooth with $H(0,\theta)=H_u(0,\theta)=0$. The two open sides of the test surface are $E$ and $Q$. Assume the connected open surface $\Sigma$ is real analytic. On its **positive** collar require that $H(z,\vartheta)$ is holomorphic and $|H|\le C|z|^2$ for some fixed $D,c,r>0$ on
$$
 0<|z|<r,\qquad \Re z>D|z|^2,\qquad
                  |\Im\vartheta|<c\,\Re z.                       \tag{PD.1}
$$
It is periodic in the real angular variable. No continuation on the buried arm is assumed. The larger sector with angular width $c\sqrt{|z|}$ in (S1) suffices. The complex variable $z$ denotes a continuation of $u$.

Let $Z$ be the actual exterior total for $e^{iz_{\rm phys}}$ and let $v_1,v_2$ be **any** real members of the full Dirichlet eigenspace of $Q$ at one. The modes are fixed throughout the test. Use
$$
      f_l(u,\theta)=\partial_\nu(Z_l-v_l)\big|_{a=H(u,\theta)},
                   \qquad Z_1=\Re Z,\quad Z_2=\Im Z ,
$$
with common direction $\nu$ from $Q$ into $E$, each derivative taken on its own side.

For each $l$ suppose on a set of real angles with an accumulation point on the circle the zeros on that meridian obey
$$
          \sum_i m_i u_i=\infty,\qquad u_i\downarrow0,           \tag{PD.2}
$$
where distinct radii are counted with any proved lower bounds $m_i\ge1$ for their orders of vanishing in $u$. The sets and radii may be different for different phases and angles; identity on a meridian counts. Then the two **full physical** complex far fields agree. In particular complete angular graphs of equality with $u_i(\theta)\asymp R_i$ and $\sum_i R_i=\infty$ suffice. No vanishing jets at the seam are needed.

Conversely if the pair does not match, for any choice of the two modes at least one of the discrepancies satisfies a uniform bound. Except for **finitely many** angular meridians of identity, the sum of the multiplicity-weighted radii of its positive zeros in a sufficiently small fixed seam collar is bounded by a finite constant independent of angle. The constant can depend on the fields and geometry.

The main issue is continuation of the **conormal traces** of the solutions, not only of the graph. They have a common complex region
$$
    0<|z|<r',\qquad \Re z>D' |z|^{3/2}                          \tag{PD.3}
$$
on every real meridian, with at most polynomial growth in $1/|z|$, uniformly in angle and also after each fixed number of angular derivatives. The exponent $3/2$ here retains precisely the power one in (PD.2). With the stronger bound $H=O(|z|^3)$ in (PD.1), one can replace $3/2$ by $2$ in (PD.3). The proof works separately in the exterior and chamber even at a multiple resonance. It requires no extension of the chamber modes across the buried face.

# One-point cost of an actual pressure match at all orders

## OP1. A terminal series for the signed wall

Use the physical model and notation of PD1 with one fixed room $Q$ and its two real modes $v_l$. The open interface $\Sigma$ is analytic and connected. In the reflected coordinates
$$
    u=(\rho-b-x)/\sqrt2,\qquad a=(\rho-b+x)/\sqrt2,\qquad
    y=b(\theta-\theta_0)
$$
use the **same** signed wall graph $H$ for $a=H(u,y)$ on the interface and $u=H(a,y)$ on the physical wall of $A$. It is smooth through zero, $H(0,y)=H_u(0,y)=0$. Require the positive extension of (PD.1) near this arc. Precisely, use fixed $D,c,d>0$ with $H(z,y)$ holomorphic for
$$
 \Re z>D|z|^2,\quad |z|+|\Re y|<d,\quad
      |\Im y|<c\Re z,\qquad |H(z,y)|\le C|z|^2 .               \tag{OP.1}
$$
The negative side is used on real arguments only. Assume the four Dirichlet fields from PD1 are smooth up to their respective closed quadrants near the point. Assume both discrepancies $f_l$ have **all mixed derivatives zero at the point**. These are the true exterior and chamber conditions.

Let $\mathcal X$ consist of the signed real arguments $|z|+|y|<d$ and, with **real** $y$, the region in (OP.1), omitting the origin in both sets. Use constants of (OP.1) with fixed margins inside a slightly larger such region. For $h=\partial_z^i\partial_y^j H$, $0\le i+j\le2$, use the real Taylor polynomial $T_{m-1}h$ of total degree at most $m-1$ at that one point. Put
$$
 B_N=\max\left\{2,\max_{h,\ 1\le m\le N}
       \left(\sup_{\mathcal X}
       \frac{|h(z,y)-T_{m-1}h(z,y)|}
       {(|z|+|y|)^m m!\,\log^m(e+m)}\right)^{1/m}\right\}.       \tag{OP.2}
$$
A value $+\infty$ is allowed. The hypothesis on the actual Taylor bounds below is additional to (OP.1).

**Theorem OP.** If
$$
                     \sum_{j\ge1}\frac1{j B_{2^j}}=\infty,        \tag{OP.3}
$$
then both pressure identities hold on $\Sigma$ and the two legal materials give a counterexample to complete CB. In particular a nonmatching member meeting the other hypotheses and all-order identities must have a convergent series. Where all terms are finite, $B_N/\log\log(e^e+N)\to\infty$ in this latter case.

This is conditional. The exponential scale tested by it is determined by the **radius**, not the radius squared. For example uniform remainders through degree $m-1$ bounded by $C^{m+1}m!\log^m(e+m)$ times the $m$th power of distance in (OP.2) suffice. Unlike a condition in one real tangent disk, we charge the complex positive graph too. No uniform high derivative bounds of factorial type are imposed on the fields.

The quantitative point is as follows. Set $A_N=B_N\log(e+N)$. On a fixed tangent disk the continued derivatives of the discrepancies of each fixed arclength order grow at most polynomially in $1/|z|$. After removing this polynomial by a fixed power of $z$, they are $O_l(\exp(-c_l N))$ on boundary arcs of length comparable to $1/(N A_N)$ of an interior tangent disk. The estimates are for one geometry, one plane and fixed modes.

