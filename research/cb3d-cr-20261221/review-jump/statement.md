In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. 
Here the third coordinate denoted above by $z$ is $z_{\rm phys}$ in PJ. The prescribed jet means cubic $h_3=1/(4b^2)$, fourth coefficient $-\sqrt2/(192b^3)$ and fifth $1/(120b^2)$, all uniform around the circle. Prove PJ below under just its hypotheses, checking in particular the boundary angular arguments, the two null coordinates, continuation on the real slice to the independent endpoints and the one-sided jump at the other root. This is a local exclusion under additional assumptions, not a general CB theorem.
# A two-phase obstruction from the end of an analytic patch on the buried arm

## PJ1. Statement

Use the unit-frequency circular mirror problem with one connected room and no hidden common fluid. Write $t=\rho-b$, $z=t+ix,\ w=t-ix$ (independent complex meridian coordinates when extended), $z_{\rm phys}+iy_{\rm phys}=\rho e^{i\theta}$, $u=(t+x)/\sqrt2$, $a=(t-x)/\sqrt2$. The buried side of $A$ is $a=H(u,\theta)$ for $u<0$, with its fluid above. The other buried side is the mirror. Here require the prescribed five-jet, in particular
$$
            H=h_3u^3+O(u^4),\qquad h_3=1/(4b^2).
$$
Let $Y$ be the true total in the exterior of $D=A\cap MA$ for $e^{iz_{\rm phys}}$, and use the real and imaginary parts of $\sqrt{\rho/b}\,Y$ as two real fields. A constant phase rotation of the pair is allowed. If the mirror far fields agree, these are smooth to all orders on the reentrant fluid sector with a single system of ordinary Taylor coefficients. Indeed Rellich and continuation on the common fluid glue the two smooth physical totals on the union of the two own exteriors. The union equals the exterior of $D$, and the result is its Dirichlet total by uniqueness. On the overlap the jets at the rim agree. The two fields vanish on the buried arms and on the exposed arms. Write their leading coefficients as $2c_i(\theta)$ multiplying $ua$, and put $\omega=c_1c_2'-c_2c_1'$. These coefficients can equally be tested on the restriction of the actual $Y$ to the common exterior. Unless the ordinary expansion already fails, assume at some angle $\theta_*$ that
$$
                 c_1(\theta_*)\ne0,\qquad \omega'(\theta_*)\ne0 .
                                                               \tag{PJ.1}
$$
In particular a simple zero of $\omega$ with nonzero leading pair suffices after constant rotation.

Assume $H$ is holomorphic in the angular variable on a fixed strip on the buried collar, with bounded derivatives through each fixed order in the real meridian and the angle on smaller strips. Here is the additional condition on the real buried geometry. For a sequence $r\downarrow0$ there is a reference $p_r(s,\theta)$ analytic for $|s|<10$ and a fixed angular strip, real for real arguments, bounded there by $C r^2$. For real $s$ in a fixed open interval about 1,
$$
       H(-rs,\theta)/r=p_r(s,\theta)-\phi_r(s) k_r(s,\theta).
                                                               \tag{PJ.2}
$$
The real smooth $\phi_r$ is zero for $s\le1$, nonnegative and positive arbitrarily near 1 on the right. The real factor $k_r$ has a smooth holomorphic angular extension in a neighborhood of these parameters on a fixed strip. Its bounds can depend on $r$. Require $k_r(1,\theta_*)>0$ and $k_r$ bounded above and bounded away from zero for real parameters near that angle, with a uniform positive lower bound relative to its complex sup norm on the stated product. By rescaling the two factors one may assume $|k_r|\le1$ there and $k_r\ge c>0$ in the real neighborhood. Require this lower bound on the fixed real interval about 1. One may reverse the two sides of the departure, keeping the sign. Only a fixed angular neighborhood of $\theta_*$ is needed in (PJ.2).

**Theorem PJ.** Under these conditions no exposed completion gives equality of the two physical far fields. No complex sector bound for a prospective exposed face, nor an analytic meridian extension of the buried wall through the rim, is imposed. No assumption about the chamber spectrum is needed.

For instance the geometric condition allows the prescribed polynomial plus $u^6\cos\theta$ on the buried collar, with disjoint smooth nonnegative bumps subtracted at $-r_j$ of relative width $1/10$ on the side of increasing $-u$, rapidly decreasing in all derivatives and positive immediately after their starting points. Take $r_{j+1}<r_j/4$. This example illustrates only the geometry. The true phase test (PJ.1) is separate.

We prove the theorem by continuing one physical zero from the exposed side to a characteristic above the departure. The jump caused by the departure would have two different ratios of its real components. The angular term in the three-dimensional equation affects the answer already at the first separating order.

