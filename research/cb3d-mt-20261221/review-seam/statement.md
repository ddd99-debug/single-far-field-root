Use the original three-dimensional sound-soft problem with the single unit plane $e^{iz}$ and wave number one. A legal material $A$ is a nonempty bounded path-connected open set with compact connected embedded one-sided smooth ($C^\infty$) complete wall and connected exterior $G_A=\mathbb R^3\setminus\bar A$. The total $U$ satisfies $(\Delta+1)U=0$ throughout $G_A$, $U=0$ on the whole wall, $U-e^{iz}$ outgoing with leading term $e^{i|X|}F_A(\widehat X)/(4\pi|X|)$. Use $M(x,y,z)=(-x,y,z)$, $P=(0,0,b)$,
$$
 t=z-b,\qquad s=y,\qquad a=(t-x)/\sqrt2,\qquad u=(t+x)/\sqrt2.
$$
For $j=2^m(2i-1)$, $i\ge1$, define
$$
 \lambda_m=\pi/[12(m+1)],\qquad e_m=\cos\lambda_m\,e_z+\sin\lambda_m\,e_y,
 \qquad X_j^v=P+\frac{e_m}{D+(2j+v)^{1/3}}\quad(v=0,1).
$$

Use a real projection with phase exactly one. For $\lambda\in\mathbb R$ denote by $\mathcal R_\lambda$ the following one-point Taylor estimate on the graph $a=H(u,s)$ over its tangent plane, with the exterior locally above, $Y=(u,s)$:
$$
   |H(Y)-T_{n-1}H(Y)|\le C^{n+1}[n!\log^{\lambda n}(e+n)]^{1/2}|Y|^n
             \quad (|Y|<c,\ n\ge1).
$$


Prove the following simultaneous **whole closed seam** construction and its independent disproof of matching. There are fixed $b,D>0$ such that for each finite prefix length $N$ and $\lambda>1$ a single legal material has all of these properties, in the coordinates of (D1) in cost10-zone, with the scaled variables there distinguished from the physical ones.

* $A,MA$ have positive symmetric difference in volume, common exterior connected, exactly one complete smooth transverse closed seam through $P$ with orthogonal tangent planes there and along the whole seam. The room $MA\setminus\overline A$ is connected with eigenvalue one of multiplicity exactly two in its full real Dirichlet space. The exposed open side $x>0$ of the true wall is analytic without a planar open piece.
* The real part of the physical pressure $\partial_\nu U$ is zero **on the whole seam** with transverse derivative in the wall coordinate $U_{\rm coord}$ positive, greater than $1/2$. The imaginary pressure is zero at $P$. The wall has $\mathcal R_\lambda$ there with quadratic Taylor term $c_2u^2$, $c_2>0$. All the real mirror rows $\partial_t^i\partial_s^j\partial_x\Re U(P)$ vanish.
* Every prescribed pair up through $N$ has both complex readings $\partial_x U(X_j^v)$ exactly zero. The following additional infinite list gives real zeros at both endpoints, with no further omissions.
Fix $0<\mu<\lambda-1$. Keep the constants and frame of (P20), in particular $L=20$, and put
$$
  c_m=\cos\lambda_m,\quad \gamma_m=\sin\lambda_m,\quad
  a_m=c_m/\gamma_m,\quad
  \alpha_m=\pi/\arccos(\gamma_m^2).
$$
Here $a_m$ is a scalar, not the physical normal coordinate. Choose a large integer $M_0$ and set
$$
   n\in\mathbb N,\quad n\ge e^{M_0^2},\qquad
   m\in I_n=\{0,\ldots,\lfloor(\log n)^{4/5}\rfloor\}.
$$
At $i=(n,m)$ choose the nearest positive index $j_i$ in progression $m$ to
$$
                   \tfrac12(\sqrt n/(\kappa\gamma_m)-D)^3
$$
using the smaller in a tie, with $\kappa=\delta r$ and $D$ the scalar positive shift of the schedule. For $v=0,1$ use
$$
       \rho_{iv}=\kappa[D+(2j_i+v)^{1/3}],\qquad
       w_{iv}=\gamma_m^2\rho_{iv}^2 .
$$
Writing $n_m=\lceil\exp(\max(M_0^2,m^{5/4}))\rceil$ and summing over $n\ge n_m$ on a fixed direction, we have
$$
 \begin{split}
  W_m&=\sum_{n\ge n_m} j_{(n,m)}^{-\alpha_m/3},\\
  0&<\inf_m W_m\le\sup_m W_m<\infty,\qquad
           \lim_{m\to\infty} W_m=2^{-1/3}\pi\kappa^2,\\
  \#\{n\ge n_m:j_{(n,m)}\le H\}
       &\sim 2^{2/3}(\kappa\gamma_m)^2 H^{2/3}
                                   \qquad(H\to\infty,\ m\ \mathrm{fixed}).
 \end{split}                                                        \tag{Z2}
$$

For some sufficiently large fixed $M_0$ and the fixed small $\kappa$, the selected indices are past the given finite prefix and every one has $\Re\partial_x U(X_{j_i}^v)=0$ for both $v=0,1$. Thus the squared physical distances have divergent sum on every direction, while the separate critical sums have the positive finite limit in (Z2). Unlike the complex conditions on the finite prefix, these simultaneous infinite endpoint conditions concern a fixed real component. 
Here the scales are the ones selected in the whole seam construction, with $\kappa=\delta r$, and $M_0$ sufficiently large. The readings are at actual visible points on an interior cone.
* The far fields are nevertheless **different**. Prove in particular the independent four-point obstruction for the selected chamber cluster. The construction has no prescribed strict lower bound on the real outer arc and does not require the imaginary pressure to vanish at other points of the seam.

Independently, on **other** single materials with the same finite prefix, right-angle full seam and chamber doublet, one can achieve zero **complex** pressure on the entire closed seam. Prove also the winding variation (TW1) and the obstruction (TW3) below. No infinite sample list, real Taylor jet or analytic open side is required for this separate two-phase conclusion.


Keep the cost10-zone tube and chosen smooth closed seam $\Gamma$ of length $\ell$. Let $p_0(S)$ be any fixed smooth map from the seam circle to the unit circle in $\mathbb C$, of **any degree**. There is no assumption of a periodic real lift. Keep the receiver and the full spectral controls of cost11. Prescribe the same finite prefix, both complex endpoints, and an accuracy $\epsilon_0>0$.

One can take a sufficiently large fixed real $G>0$ and a single physical body with all of the following properties:
* The closed seam is the specified one, with the right angle intact everywhere, on the same topological configuration of legal complete walls and connected difference room. The room at level one has multiplicity exactly two in its full real Dirichlet space. The finite endpoint equations are exact.
* Its **complex** pressure $q=\partial_\nu\mathcal U_{\rm phys}$ vanishes along the entire closed seam. In the graph chart with $U$ the physical signed transverse variable of cost10-zone and $S$ physical arclength on the seam,
$$
       \left\|\partial_U q(0,\cdot)-p_0\right\|_{C^1}<\epsilon_0,
       \qquad
       \left\|\tfrac12\partial_U^2 q(0,\cdot)-iG p_0\right\|_{C^0}
               <\epsilon_0 .                                    \tag{TW1}
$$
  In particular for small enough accuracy the transverse slope is nowhere zero and has the prescribed winding. For a degree one uniform rotation every constant real projection of the slope takes both signs. The four-point **common sign** contradiction is then unavailable.
* The complex far fields of this body and its reflection are different. This follows already from the second coefficient in (TW1) without appeal to a plate. No claim is made of all real mirror rows on this new body.

The sign test is not asserted to be the only spectral constraint. This result removes the constant-sign hypothesis in the construction for the complete seam pressure. It does not assert that the slopes agree exactly with the coefficients of a room eigenbasis. The prescribed map is fixed before $G$, the tube width $\delta$, the approximation accuracy and the actual finite array are chosen.

