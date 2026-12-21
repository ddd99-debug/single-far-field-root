Run_id: 20261221T153135Z_c4f08174ae25. Statement: In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. 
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


Prove also TM under the stated changed assumptions. In particular check the uniform scaled analytic neighborhoods for the two real phases, the bounds at a single contact, the continuation of the other root, the sign and integral estimate. There is no requirement in TM of a coincident boundary interval.
# An isolated contact suffices, with a uniform price for high finite contact

## TM1. Statement

Use PJ1 including (PJ.1) and its fixed angular and scaled chart assumptions. In (PJ.2) drop the requirement that the two walls agree on an interval. Suppose just that $\phi_r\ge0$ on the fixed interval and that it vanishes at 1. Keep the stated bounds for $k_r$. The factor $\phi_r$ can be nonzero on both sides arbitrarily near 1.

**Theorem TM.** In a match there are fixed $d>0$ and $C$ such that, for every sufficiently small selected $r$ and every positive integer $n$ with $\phi_r$ vanishing through order $2n-1$ at 1,
$$
          \int_{-d}^{d}
               \frac{\phi_r(1+x)}{|x|^{2n}}\,dx
                         \le C d^{\,1-2n}.                       \tag{TM.1}
$$
In particular for $0<q<1$ its mass on $|x|\le qd$ is at most $C d q^{2n}$. A flat contact at each selected radius forces coincidence on a fixed relative interval about that contact for all sufficiently small radii. Thus even isolated flat contacts from this side without coincident arcs preclude every completion. The same exclusion holds for finite orders tending to infinity whenever the mass violates this price for every choice of $d,C$.

. Proof:
# theorem thm:isolated_touch_true_phases

## statement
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


Prove also TM under the stated changed assumptions. In particular check the uniform scaled analytic neighborhoods for the two real phases, the bounds at a single contact, the continuation of the other root, the sign and integral estimate. There is no requirement in TM of a coincident boundary interval.
# An isolated contact suffices, with a uniform price for high finite contact

## TM1. Statement

Use PJ1 including (PJ.1) and its fixed angular and scaled chart assumptions. In (PJ.2) drop the requirement that the two walls agree on an interval. Suppose just that $\phi_r\ge0$ on the fixed interval and that it vanishes at 1. Keep the stated bounds for $k_r$. The factor $\phi_r$ can be nonzero on both sides arbitrarily near 1.

**Theorem TM.** In a match there are fixed $d>0$ and $C$ such that, for every sufficiently small selected $r$ and every positive integer $n$ with $\phi_r$ vanishing through order $2n-1$ at 1,
$$
          \int_{-d}^{d}
               \frac{\phi_r(1+x)}{|x|^{2n}}\,dx
                         \le C d^{\,1-2n}.                       \tag{TM.1}
$$
In particular for $0<q<1$ its mass on $|x|\le qd$ is at most $C d q^{2n}$. A flat contact at each selected radius forces coincidence on a fixed relative interval about that contact for all sufficiently small radii. Thus even isolated flat contacts from this side without coincident arcs preclude every completion. The same exclusion holds for finite orders tending to infinity whenever the mass violates this price for every choice of $d,C$.

## proof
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

## PJ2. Estimates for the actual field during rescaling

Suppose there is equality. The weighted components $W_i$ are symmetric in $z,w$ on the real slice and solve
$$
    4\partial_z\partial_w W_i+
       \left(1+\frac{\partial_\theta^2+1/4}{(b+(z+w)/2)^2}\right)W_i=0.
                                                               \tag{PJ.3}
$$
Here the derivatives on the real slice are Wirtinger derivatives. The two transverse walls give the zero value and gradient and the quadratic term. We use the expansion
$$
 W_i=\tfrac12 c_i(z^2+w^2)
      -\tfrac1{24}(L_0c_i)zw(z^2+w^2)
      +h_3 c_i(z^4+w^4)+O((|z|+|w|)^5),\qquad
              L_0=1+b^{-2}(\partial_\theta^2+1/4).               \tag{PJ.4}
$$
In fact $z^2+w^2=4ua$. The symmetric free pure cubics are a multiple of $z^3+w^3$ and the wall has no quadratic displacement, so their coefficient is zero. The mixed quartic is forced by (PJ.3). On $a=h_3u^3+O(u^4)$ one has $z^4+w^4=-2u^4+O(u^6)$ and $ua=h_3u^4+O(u^5)$, fixing the last coefficient. No analytic continuation has been used here.

On real meridian annuli at scale $r$ on the reentrant sector the fields are holomorphic in an angle disk of fixed radius in coordinates fixed relative to the buried graph. They have at most polynomial growth in $1/r$ for every fixed number of scaled real derivatives there. Near the arm in question one may use
$$
                    s=-u/r,\qquad h=(a-H(u,\theta))/r.
$$
Away from the two arms one may use the ordinary scaled meridian coordinates. To prove this translate the angle by a parameter in wall coordinates in a small fixed tube, using the translation in straightened quadrant variables. Specifically in reference Cartesian meridian variables $(U,V)$ add $H(U,\theta)$ to $V$ with a smooth transverse-direction cutoff equal to one near $U<0,V=0$, supported in a slightly larger sector about that ray, and use the reflected change near $V<0,U=0$. Since the graph begins at order three, this change is Lipschitz through the vertex with smooth uniformly controlled rescalings on annuli. Its real angular translations are analytic in the translation parameter as maps of the coefficients, since no translation is made in $U,V$.

Cut off the translation in reference variables away from the edge. For real parameter it is an actual self-map of the reentrant domain. The pullback weak coefficients have holomorphic dependence on a small parameter disk in $L^\infty$, by the angular hypothesis, since the cutoff is applied to the parameter before the chart map. The outer truncation with exact outgoing sphere term and zero inner Dirichlet trace has an invertible form by the sphere sign, compact embedding and exterior uniqueness, on this fixed Lipschitz domain. Thus a Neumann series gives a uniform energy bound on a smaller complex parameter disk with unchanged sphere datum. On each rescaled annulus all fixed derivatives cost at most a power of $1/r$ by local interior and smooth-side estimates. One can use patches also of angular diameter comparable to $r$ before isotropic rescaling. The pulled matrices are uniformly elliptic with positive real part in a sufficiently small parameter disk, and the rescaled smooth bounds are uniform. This gives the claimed angular holomorphy by evaluation on smaller annuli and uniqueness on real overlaps.

In these charts (PJ.4), divided by $r^2$, has a remainder $o(r^2)$ with any prescribed finite number of scaled derivatives on a smaller fixed angle disk. We spell out why it is legitimate to use the physical Taylor coefficients for complex angles. On the real angles all ordinary orders exist. In an unchanged interior subsector determine all Taylor coefficients through a high fixed order $m$ by finite unisolvent polynomial evaluation on a scaled fixed grid. At dyadic scales $r_j$ divide the respective rows by the corresponding powers of $r_j$. The differences of consecutive estimates are $O(r_j^{m+1-l})$ on the real circle for degree $l$ and at most polynomial on a fixed strip. Three-lines on the upper and lower half strips gives geometric summability on a smaller strip. This proves holomorphy of the finitely many physical coefficients. Subtract the Taylor polynomial on every needed patch with the analytic-in-angle chart substituted. For real angles the scaled error after division by $r^2$ is $O(r^{m-1})$ also for any fixed finite list of scaled derivatives by smoothness, taking additional Taylor orders if needed. For complex angles use the polynomial bound just proved. Three-lines again gives the assertion, taking $m$ large and then the retained strip sufficiently small. Terms of degree five and higher in the finite polynomial already cost $O(r^3)$.

## PJ3. Coordinates with null meridians

Put $v=a/r$. In $(s,v,\theta)$ the scaled operator for (PJ.3) is
$$
          \partial_s^2+\partial_v^2+
            r^2\rho^{-2}\partial_\theta^2+r^2(1+1/(4\rho^2)),
       \qquad \rho=b+r(v-s)/\sqrt2 .
$$
For the following changes use its complex bilinear principal symbol, writing $\nabla F\cdot\nabla G$ for the polarized expression. Choose analytic functions $\alpha,\beta$ with
$$
  \nabla\alpha\cdot\nabla\alpha=\nabla\beta\cdot\nabla\beta=0,\qquad
   \alpha=\beta=s\quad(v=p_r(s,\theta)),
 \qquad \alpha=s+iv+O(r^2),\quad\beta=s-iv+O(r^2).               \tag{PJ.5}
$$
They are conjugates on the real slice. Replace the angular coordinate by $\lambda$, solving
$$
             \nabla\alpha\cdot\nabla\lambda=0,\qquad
             \lambda=\theta\quad(v=p_r(s,\theta)).
$$
Then $\lambda=\theta+O(r^4)$, in general complex off the reference. These constructions are uniform, for example for $|\alpha|,|\beta|<2$ on a fixed smaller angular disk, with derivatives on smaller products. Here are details giving the domain. The initial covector for $\alpha$ has components $(1-p_s e,e,-p_\theta e)$ with $e=i+O(r^2)$ determined by the quadratic null equation. Use the Hamilton equations for half the symbol squared norm of the covector, that is for $\tfrac12(\xi_s^2+\xi_v^2+r^2\rho^{-2}\xi_\theta^2)$. At the limiting coefficients the forward map with initial variables $l,\theta_0$ is $(l+\tau,i\tau,\theta_0)$ at complex time $\tau$. Initial radius $|l|<5$ and $|\tau|<3$ give uniform existence on smaller sets for small $r$, by analytic ODE dependence or successive approximations on finitely many bounded time segments. The shifts in $(s,v)$ and their derivatives are $O(r^2)$, in angle $O(r^4)$ because $\xi_\theta$ is constant and $O(r^2)$. The inverse on the needed products is a contraction perturbation of the linear inverse, since for $|s\pm iv|\le 2$ the unperturbed $|l|,|\tau|$ are at most two. The initial variable $l$ is the required $\alpha$, since the action is constant along null characteristics and its differential is the propagated covector. This last identity also follows by differentiating the flow pairing the covector with an initial-data variation, whose time derivative is the variation of the Hamiltonian and hence zero. The second transported initial variable is $\lambda$. Use $-i$ for $\beta$.

By (PJ.5) and its angular transport, division by the mixed principal coefficient yields an equation of the form
$$
      U_{\alpha\beta}= A U_\alpha+B_1 U_{\beta\lambda}
             +B_0 U_\beta+\sum_{j=0}^2 C_j\partial_\lambda^j U .
$$
Initially $U=W_i/r^2$. The coefficients on the right and any fixed derivatives are $O(r^2)$ by the coordinate estimates. In particular there is no $U_{\alpha\lambda}$. Put $D_\beta=A$ with $D(\alpha,\alpha,\lambda)=0$ by ordinary integration in $\beta$, and replace the unknown by $e^{-D}U$. Use $U$ for this new unknown. The term $A U_\alpha$ disappears, and the remaining coefficients, denoted by the same letters, retain their estimates. Thus
$$
   U_\beta=P,\qquad P_\alpha=B P+C U,\quad
        B=B_1\partial_\lambda+B_0,\quad C=\sum_{j=0}^2 C_j\partial_\lambda^j.
                                                               \tag{PJ.6}
$$
The transformation and scalar multiplier are common to both phases.

For use in (PJ.6), we need the PJ2 estimates on the slice $\beta=\bar\alpha$ at fixed complex $\lambda$. Use a band about the unit quarter circle $1\to i$ and its reflection $-1\to i$ in the upper $\alpha$ half plane. At $1$ the band reaches the real line with the reference curve as its boundary and is confined there to the interval of (PJ.2); at $-1$ it extends on both sides. The band widths and the small endpoint neighborhoods can be fixed independent of $r$. Indeed in the first endpoint chart the real slice above the reference is fluid, and its $h$ is bounded below by a constant times $\Im\alpha+\phi_r(\Re\alpha)$ for real $\theta$. For this estimate $s-\Re\alpha=O(r^2\Im\alpha)$ since they agree on the reference, and $v-p_r(s,\theta)$ is comparable to $\Im\alpha$ there. The scaled physical graph has uniformly bounded first derivatives, so the same lower bound follows by comparing the departure at $s$ and at $\Re\alpha$. Outside that endpoint neighborhood we remain a fixed scaled distance in the fluid by the original sector and the small graph bound.

We justify angular evaluation in these coordinates, including the endpoint. At fixed conjugate $\alpha,\beta$ first use $\theta$ as angular parameter. Both $s$ and $v$ are real for real $\theta$. Their change for a small complex shift of $\theta$ is $O(r^2)$ times the shift. Near the first endpoint, their changes expressed in $(s,h)$ are bounded by a constant times the shift times $\Im\alpha+\phi_r(\Re\alpha)$, in the following precise sense. Hold the real central values $s_0,h_0$ fixed and compare the complex target with
$$
                s_0,\quad H(-rs_0,\theta)/r+h_0 .
$$
The change of $s$ costs $O(r^2\Im\alpha)$ times the shift. For the second coordinate subtract the analytic reference at $s_0$, then use (PJ.2) there. The remaining angular change costs at most $C(\Im\alpha+\phi_r(s_0))$ times the shift, by Cauchy on the fixed disk for $k_r$. This argument never evaluates $\phi_r$ at a complex point. At a point with $h_0=0$ we simply use the boundary chart. The farther band uses ordinary interior coordinates, or the same comparison away from the boundary.

Here is a useful interior justification when $h_0>0$ may be arbitrarily small. The translated solution at PJ2 extends in the **physical** meridian variables about the translated center to complex shifts of size $c r\min(h_0,1)$, uniformly in a smaller angular disk, with polynomial-in-$1/r$ bounds for every fixed scaled derivative, including as $h_0\to0$. To see this, take a ball in the real reference domain of comparable small radius $R$ about the original center, and use Green representation for the translated physical solution on the translated boundary of that ball. For real shifts this is the ordinary formula. For complex shifts the map of the ball, expressed in Cartesian coordinates, has derivative close to identity on a sufficiently small shift disk. The squared bilinear length from the moved center to a moved sphere point stays in a disk about $R^2$ of radius less than $R^2/2$, also for a smaller fixed fraction of $R$ as additional complex displacement. The kernel, normals times area and translated gradients therefore continue holomorphically, with differentiated kernel bounds $C_j R^{-1-j}$ for the fundamental solution. Values at the moved center and all physical derivatives agree with the pulled derivatives by continuation from real shifts.

For derivative bounds without a negative power of $h_0$, subtract a regular exact Helmholtz solution with matching finite Taylor jet at the moved center. Such a solution through order $m$ is obtained by prescribing the tangential Taylor polynomial of value and normal derivative on a Cartesian plane there, using the equation for the remaining coefficients. Its convergent normal Taylor series is given by the powers of the tangential Laplacian plus one divided by the corresponding factorials and has polynomial-in-$1/r$ bounds by PJ2. The input physical jet obeys the equation by continuation. The pulled difference on the moved sphere and its first derivatives thus cost at most a polynomial in $1/r$ times $R^{m+1}$ and $R^m$, by ordinary Taylor integration in the real reference ball. Green representation now bounds each derivative of order $j\le m$ of the difference by a polynomial times $R^{m+1-j}$, giving also continuity to the chart boundary. This argument uses the unweighted physical Helmholtz solution before multiplication by the analytic radial weight.

The preceding coordinate changes therefore fit the holomorphic evaluation by reducing the angle disk by a fixed amount. The evaluation can then be reparametrized by $\lambda$ by analytic inversion for fixed $\alpha,\beta$. All fixed derivatives used on the slice satisfy polynomial bounds there by the same argument. To transfer the little-oh estimate in (PJ.4), first do so with $\theta$ as parameter by the real Taylor bounds and the two-constants principle in an angle disk cut along its real diameter, shrinking to a thin neighborhood of an interior subinterval. The harmonic weight of the diameter tends uniformly to one there. Then substitute $\theta$ in terms of $\lambda$. The displayed equation on the slice holds by the chain rule, initially at interior germs. This proves the required angular estimates.

## PJ4. Reaching the two roots by the physical solution

For $\alpha$ in the open band of PJ3 and $\bar\beta$ in the same band, we use the actual holomorphic continuation of $U_i(\alpha,\beta,\lambda)$, including the limits of all needed fixed derivatives at the first endpoint. Here are details that do not require analytic wall data on the departure interval. Use a rectangle
$$
              0<\Re\xi<\pi+\delta,\quad |\Im\xi|<\delta,
                     \qquad \alpha=\exp(i\xi)
$$
inside that band, taking $\delta>0$ small and fixed. The portion at $\Re\xi=0$ is the reference boundary. For a pair of points join $\alpha$ to $\bar\beta$ by the path $\gamma$ obtained by linear interpolation in the rectangle. On the triangle of pairs $\alpha'=\gamma(l),\ \beta'=\overline{\gamma(m)}$, $0\le l\le m\le1$, prescribe the physical slice values on the diagonal. Use the unknown vector
$$
          (P,R,T)=(U_\beta,r U,r U_\lambda).
$$
Its first entry evolves along $\alpha'$ by (PJ.6), with $C U$ expressed as $C_0 R/r+C_1 T/r+C_2\partial_\lambda T/r$. The last two evolve along $\beta'$ by $rP,r\partial_\lambda P$. These are integral equations from the diagonal, the first along $l$ from $m$ and the others along $m$ from $l$. Each integrand is a matrix differential operator of order at most one in $\lambda$ with coefficients bounded by $C r$ on a fixed disk. The lengths have speed uniformly bounded. On losing a fixed angular margin $d$ the $n$-th iterated term is bounded by
$$
       \frac{(C r n/d)^n (m-l)^n}{n!}
$$
times the initial bound by Cauchy in $n$ equal losses and the nested subinterval lengths. This gives uniform convergence for small $r$ and uniqueness on smaller disks by applying the same bound to a difference. Recover $U$ directly by one integration of $P$ in $\beta'$ including its diagonal value.

For interior endpoints this formula is real analytic in their four real parameters on a smaller angular disk. Indeed the path is real analytic in them, and on each compact interior path the slice data have a common complex neighborhood by the interior argument of PJ3. The same convergent series works after a sufficiently small complexification of the endpoint parameters. At nearby endpoints the formula is the actual holomorphic germ by (PJ.6) and uniqueness on the triangle. The Cauchy–Riemann equations in $\alpha,\beta$ and (PJ.6) therefore hold everywhere by real analytic continuation in the connected product. The formula has smooth limits on the indicated closed sides. For any fixed finite number of derivatives differentiate the integral equations on the parametrized triangles. The path and its differentiated coefficients have uniform bounds. The same series with a polynomial factor in $n$ for the differentiated slots and the corresponding fixed slice derivatives converges on smaller angular disks. This proves the claimed continuation.

It retains the expansion (PJ.4) with error $o(r^2)$ after scaling, on these products. Indeed the scaled and transformed polynomial has that accuracy in the diagonal data, and substitution into the transformed equation has defect $O(r^3)$, since in physical coordinates all terms through degree two in (PJ.3) cancel. In the triangle system the additional source enters the $P$ equation without any division by $r$. The recovery integral for $U$ preserves $o(r^2)$, also for fixed derivatives on smaller products. These conclusions are local in the real angle near $\theta_*$.

The leading scaled fields are a common nonzero constant times $c_i(\alpha^2-\beta^2)$. For $\alpha$ close to the quarter arc from $i$ to 1, $\Re\xi>0$, there is a unique simple first-component root in a small disk about $\beta=-\alpha$. These disks in $\beta$ lie in the product just proved with a fixed margin, since $-\bar\alpha$ runs from $i$ to $-1$. The second component vanishes there identically. To see this, near $i$ the true exposed mirror wall $u=H(a,\theta)$, $a>0$, is an interior common zero surface of $Y$. It is analytic there by the implicit function theorem for the first component, whose normal derivative is bounded away from zero after scaling by (PJ.4). The complexification of this surface is a common zero surface by uniqueness on the real parameters. It gives the root graph in $(\alpha,\lambda)$ since $\partial_\beta U_1\ne0$ and the real surface has two independent real parameters spanning its complexified tangent space. The identity theorem on the connected arc of root neighborhoods proves the claim. Call these roots $\beta_o$. At the diagonal point $(\alpha,\beta)=(1,1)$ the reference and true buried surfaces coincide, so both fields vanish there also.

The two ratios of derivatives at $\alpha=1$ have different values at $\lambda=\theta_*$. More precisely, at either root the ratio of the two $\beta$ derivatives equals the ratio of the two $w$ derivatives in (PJ.4). At the diagonal this follows since both real gradients are conormal to the same physical wall and coordinate derivatives are complex-linear combinations of them, by limits. At the other root it follows since the two analytic functions vanish on the same simple hypersurface. The scalar gauge cancels. The corresponding $w$ derivatives are nonzero for the first component after the appropriate scaling. At the diagonal $w\sim-i z$, whereas at $\beta_o$ one has $w\sim+i z$. Differentiating (PJ.4) and dividing by $w$ gives at $w\sim\pm i z$
$$
       c_i\mp i z^2 (L_0 c_i)/12-4h_3 c_i z^2+o(r^2).
$$
Here the roots have $w=\pm i z+O(r^3)$, $z=-r e^{i\pi/4}(1+O(r^2))$, and the true angular variable differs from $\lambda$ by $O(r^4)$. The differentiated error is justified by the preceding derivative estimates and inversion of the scaled coordinates. Thus the two ratios (second divided by first) are
$$
       m_\pm=\frac{c_2}{c_1}\mp
               \frac{i z^2\,\omega'}{12 b^2 c_1^2}+o(r^2).
                                                               \tag{PJ.7}
$$
In particular the diagonal ratio $m_-$ and the other ratio $m_+$ are distinct for all sufficiently small selected $r$. Only after this separation do we freeze one such positive radius.

## PJ5. Reflecting across the reference and measuring the difference

Keep the actual branch $U^+$ of PJ4 up to $\alpha=s$ real near 1. Thus $\beta$ is in the lower band including the open disk about $-1$ and has limits to the real interval near 1. Construct $U^-$ for $\alpha$ in a small **lower** half neighborhood of 1, using the same $\beta$ range. In (PJ.6) impose
$$
         P^-(1,\beta)=P^+(1,\beta),\qquad U^-(\alpha,\alpha)=0.
                                                               \tag{PJ.8}
$$
These prescriptions are made on both components separately. The common angular coordinate and the absence of a mixed $\alpha,\lambda$ derivative are important here.

For completeness solve (PJ.8) with integrals
$$
 P^-(\alpha,\beta)=P^+(1,\beta)+
          \int_1^\alpha (B P^-+C U^-)(l,\beta)\,dl,\qquad
 U^-(\alpha,\beta)=\int_\alpha^\beta P^-(\alpha,m)\,dm.           \tag{PJ.9}
$$
Use logarithm coordinates on the lower band, a reflected rectangle as in PJ4. Integrations are straight in these coordinates, with uniformly bounded changes of variable. As before use $P,rU,rU_\lambda$. At the two boundaries the free entries are $P^+(1,\beta),0,0$. In logarithm coordinates write $A=\log\alpha$, $B_*=\log\beta$ with value zero for $\log 1$. The weight
$$
                       |A|+|A-B_*|
$$
does not increase on replacing $A$ by a point of $[0,A]$, but need not strictly decrease there. Use instead $2|A|+|A-B_*|$. This decreases at least by the traveled distance in each nested integration, whether $A$ moves toward zero or $B_*$ toward $A$. Thus the same two estimates, a bound $C r$ on first-order angular operators and the factorial for the integration lengths, prove convergence on a fixed smaller angle disk when $r$ is small. All constants here are uniform for the admissible rectangles chosen before fixing $r$. The coefficients extend holomorphically past the rectangle. Integrals touching the edge are continuous limits. Holomorphy in the open variables follows by ordinary integration from boundary values or by uniform convergence on compact subsets. The system for $rU_\lambda$ gives exactly the derivative of the integral for $rU$. Uniqueness by iteration holds also on real $\alpha$ segments with those same complex $\beta$ arguments. In estimating the unscaled $U$ one recovers it by its integral from $P$.

At $\alpha=1$ the two solutions agree throughout the $\beta$ region because the true diagonal value there is zero. On the initial real interval $s<1$ they agree for the same reason, by the just-proved uniqueness and the true zero diagonal on that segment. Therefore near the *other* simple root the holomorphic fields in $\alpha$ glue across the segment left of 1, by continuity and Morera (also for varying $\beta,\lambda$ by separate analyticity). The simple root graphs of the first components are defined on the two half neighborhoods by the implicit function theorem and continuity to 1, and they glue there on the left segment. The second component is zero on the plus root by PJ4. Hence it vanishes on the minus root by the identity theorem, and this remains true on approach to the real segment $s>1$. Only a small neighborhood at the fixed member is needed. Nothing so far identifies the two roots to the right of 1.

On this last segment put
$$
        D_i=U_i^+-U_i^-,\qquad
        t_i(s,\lambda)=U_i^+(s,s,\lambda).
$$
The difference problem has zero $P$ input on $\alpha=1$ and diagonal values $t_i(s,\lambda)$. In particular on the disk about the other root
$$
  D_i(s,\beta,\lambda)=t_i(s,\lambda)
             +O_r\left((s-1)\sup_{1\le v\le s}\|t_i(v,\cdot)\|_d\right)
                                                               \tag{PJ.10}
$$
on a smaller disk in $\lambda$, where $\|\cdot\|_d$ is an angular supremum with a fixed retained radius. Indeed use as free vector entries $0,r t_i,r\partial_\lambda t_i$, paying for the derivative by a fixed angular loss. The same convergent iteration bounds the full vector by the indicated sup times a constant. On a further narrowing use the first integral in (PJ.9) to bound the difference of $P$ by that quantity times $s-1$. Inserting this in the second integral proves (PJ.10). The leading term is exactly the diagonal value; in the ungauged equation it would be multiplied by a common nonvanishing factor.

On the diagonal $\lambda=\theta$ and the scalar gauge is one. On real angles use (PJ.2) and the true zero at the actual buried wall. The result is
$$
            t_i(s,\theta)=\phi_r(s)\,b_i(s,\theta),
$$
where $b_i$ is $k_r$ times the integral of the scaled $v$ derivative of the physical field between the buried and reference values, with the integral using the unit-interval parameter. These factors are bounded on a fixed smaller angular disk and continuous up to the departure. To verify this extension, translate in the same $(s,h)$ coordinates as PJ2. At fraction $l$ of the height the real distance is comparable to $l\phi_r(s)$, and the difference of the desired complex height from the translated center is at most a small multiple of it by the uniform complex to real bounds for $k_r$. Apply the translated interior-ball estimates of PJ3 and their boundary limits. In particular
$$
                  b_1(1,\theta_*)\ne0,\qquad
               b_2(1,\theta_*)/b_1(1,\theta_*)=m_-.
$$
Here the first fact follows also by the leading term $-2 c_1 s v$ of $W_1/r^2$. The ratio is the real conormal ratio at the actual buried wall.

Choose a decreasing sequence of right intervals shrinking to 1 and let $s_j>1$ attain the positive maximum of $\phi_r$ on each closed interval from 1. Along this sequence (PJ.10) gives
$$
  D_i(s_j,\beta,\theta_*)/\phi_r(s_j)\longrightarrow b_i(1,\theta_*)
$$
uniformly near the other root. Evaluate at the minus root. The difference there is the value of the plus field, and the plus field has a simple common zero at its own root. Division of the second component by the first thus has a removable value near these points and tends to $m_+$ at the limiting root. The first displayed limit is nonzero for component one, so the same quotient tends to $m_-$. This contradicts (PJ.7). If the side of departure is reversed, use the reverse real interval in (PJ.9) and the opposite side for the gluing. This completes the proof.

The proof has not converted arbitrary smooth buried walls into walls with departures of type (PJ.2). In particular a wall which varies nonanalytically on every open interval need not have even one of the reference segments used for the reflection.


# An isolated contact suffices, with a uniform price for high finite contact

## TM1. Statement

Use PJ1 including (PJ.1) and its fixed angular and scaled chart assumptions. In (PJ.2) drop the requirement that the two walls agree on an interval. Suppose just that $\phi_r\ge0$ on the fixed interval and that it vanishes at 1. Keep the stated bounds for $k_r$. The factor $\phi_r$ can be nonzero on both sides arbitrarily near 1.

**Theorem TM.** In a match there are fixed $d>0$ and $C$ such that, for every sufficiently small selected $r$ and every positive integer $n$ with $\phi_r$ vanishing through order $2n-1$ at 1,
$$
          \int_{-d}^{d}
               \frac{\phi_r(1+x)}{|x|^{2n}}\,dx
                         \le C d^{\,1-2n}.                       \tag{TM.1}
$$
In particular for $0<q<1$ its mass on $|x|\le qd$ is at most $C d q^{2n}$. A flat contact at each selected radius forces coincidence on a fixed relative interval about that contact for all sufficiently small radii. Thus even isolated flat contacts from this side without coincident arcs preclude every completion. The same exclusion holds for finite orders tending to infinity whenever the mass violates this price for every choice of $d,C$.

## TM2. A half disk

Apply PJ2–PJ4. Their estimates use only containment of the reference on the fluid side near $s=1$. The physical $U^+$ and the actual root at the other sheet have all the indicated estimates. Define $U^-$ by (PJ.8)–(PJ.9). We do not identify the two root curves or assume that the minus second component vanishes at its own first-component root.

Use the scaled fields with the common gauge of PJ3. On an angular disk about $\lambda=\theta_*$ set $m(\lambda)=c_2(\lambda)/c_1(\lambda)$. Denote the leading polynomials by $L_i$, a common fixed nonzero constant times $c_i(\alpha^2-\beta^2)$. Uniformly,
$$
 U_i^\pm=L_i+O(r^2),\qquad P_i^\pm=\partial_\beta L_i+O(r^2)
                                                               \tag{TM.2}
$$
on smaller products including the real interface. For the plus branch this follows from PJ4. For the minus branch subtract these polynomials in (PJ.9). They vanish on the diagonal, the initial error is $O(r^2)$ for $P$, and the added source is $O(r^2)$ by the size of $B,C$. Iteration and unscaled recovery of $U$ prove (TM.2). At $\beta$ near $-1$ these estimates hold also for fixed $\beta$ derivatives by Cauchy. There is a common half disk below $\alpha=1$ where the minus first component has a unique simple root $\beta_-(\alpha,\lambda)$ near $-\alpha$. Define
$$
       F(x)=-U_2^-(1+x,\beta_-(1+x,\theta_*),\theta_*) .
$$
This function is holomorphic for $\Im x<0$, $|x|<d_0$ and smooth up to the open diameter, by the differentiated integral equations in PJ5 (differentiate the free endpoint and the lower limit, using the smooth closed-side data of PJ4). It has modulus at most $C r^2$ there by (TM.2) since $L_2=m L_1$. The constants $d_0,C$ are independent of $r$.

For real $x$ the difference satisfies the sharpened version of (PJ.10),
$$
 D_i(1+x,\beta,\theta_*)=t_i(1+x,\theta_*)+
      O\left(r^2 \int_{[0,x]}\phi_r(1+l)\,|dl|\right),           \tag{TM.3}
$$
where the unoriented interval notation includes $x<0$. In the difference of the $P$ equations with zero initial value replace the $U$ difference by the diagonal $t_i$ plus the $\beta$ integral of the $P$ difference. The first forcing is $C t_i$, bounded by $C' r^2\phi_r$ on a smaller angular disk by angular Cauchy and the uniformly bounded factors $b_i$ in PJ5. Their bounds follow from the scaled derivative estimates in PJ3 applied at all fractional heights. Perform this first integration, giving the supremum bound over the subrange up to $1+x$ in (TM.3) without $t_i$. Use the same three-entry iteration with the diagonal data removed in the last two entries and this integrated forcing as first free entry. Its norm is bounded by a fixed multiple of that supremum by the decreasing weight in PJ5. Recover the difference in $U$ from its last integral. This proves (TM.3).

## TM3. Sign and moments

On the plus branch put $M=U^+_2/U^+_1$ near its simple other root, with the removable value. Uniformly near this root $M=m+O(r^2)$ and $\partial_\beta M=O(r^2)$ on smaller disks, by (TM.2), simple division and Cauchy. Both the minus and plus roots lie within $O(r^2)$ of $-\alpha$. At the minus root on the real diameter we have
$$
                   F=D_2-M D_1 .                                 \tag{TM.4}
$$
We compare the two ratios at $\alpha=s=1+x$. The upper branch ratio $M$ at the minus root is given by the plus sign in (PJ.7), with $z=-r e^{i\pi/4}s+O(r^3)$, to error $o(r^2)$ uniformly. Indeed the ratio at the plus root uses the actual common root and the difference between the two evaluations is $O(r^4)$. On the real reference the diagonal ratio $b_2/b_1$ is given with the opposite sign, regardless of whether $t$ vanishes there. To see this, along the whole segment between the two real heights $v=O(r^2)$ use (PJ.4) for the scaled $v$ derivative. At $v=0$ the derivative of $zw$ is zero since $zw=r^2(s^2+v^2)$, and the contribution of the mixed quartic relative to the leading derivative is $-r^2s^2(L_0c_i)/12$ in the coefficient multiplying $-2s$. The pure quartic is proportional to $c_i$. Moving to $v=O(r^2)$ changes these order-$r^2$ contributions by $O(r^4)$ and does not change the leading derivative. Hence the integrated ratio is
$$
       \frac{b_2}{b_1}=m-\frac{r^2 s^2\,\omega'}{12 b^2 c_1^2}
                      +o(r^2),\qquad
              M=m+\frac{r^2 s^2\,\omega'}{12 b^2 c_1^2}
                      +o(r^2),
$$
where all angular quantities are at $\theta_*$. The real $b_1$ is uniformly separated from zero with a fixed sign by the positive factor and leading derivative. Thus with one choice of sign and constants $c,C>0$ independent of $r$,
$$
    \pm\Re F(x)\ge c r^2\phi_r(1+x)
                  -C r^2 \int_{[0,x]}\phi_r(1+l)\,|dl| .         \tag{TM.5}
$$
In particular this step does not require a bound on the ordinary radial derivatives of the ratio of the two heights to their difference.

If $\phi_r$ vanishes through order $2n-1$, (TM.3)–(TM.4) and smoothness imply $F(x)=O_{n,r}(|x|^{2n})$ also from inside the half disk by Taylor's formula and the Cauchy–Riemann equations at the boundary. Integrate $F(x)/x^{2n}$ around the lower half disk of radius $d<d_0$ with a small semicircular indentation at zero and let the indentation shrink. The modulus of the integral on the diameter is at most $\pi C r^2 d^{1-2n}$. In the error of (TM.5), on the right half of the interval,
$$
    \int_0^d x^{-2n}\int_0^x\phi_r(1+l)\,dl\,dx
     \le\frac{d}{2n-1}\int_0^d \phi_r(1+l) l^{-2n}\,dl .
$$
The same estimate holds on the left. Choose $d$ fixed small enough to absorb both errors. This proves (TM.1). Applying it for unbounded $n$ at each flat contact gives coincidence by positivity and continuity. No estimates on the size of derivatives of order $2n$ enter the price.


Use AGENTS.md to verify the above proof for the statement.