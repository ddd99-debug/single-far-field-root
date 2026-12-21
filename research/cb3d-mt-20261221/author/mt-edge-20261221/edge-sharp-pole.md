# A finite Fourier wall profile near a circular seam forces a rotational exposed face

This argument handles genuine frequency cutoffs even if the coefficients are only flat, with no known rate and no open interval of vanishing at each fixed frequency. The statement concerns the **actual** graph in the specified coordinates, not a linearized graph or the angular Fourier content of a comparison field.

## 1. Result for the full-seam receiver

Use the legal mirror experiment $B=MA$, $M(x,y,z)=(-x,y,z)$ with the one fixed wave $e^{ikd\cdot X}$, $d\perp e_x$. Translate the coordinate origin in the mirror plane to the center of the circular crossing, retaining the induced constant phase of that same plane. Let $\rho=\sqrt{y^2+z^2}$, $\theta=\arg(y+iz)$ and suppose the seam is
$$
                  \Gamma=\{x=0,\ \rho=b\},\qquad b>0.
$$
Assume the open exposed $A$ face $\Sigma\subset\{x>0\}$ is connected with compact smooth closure bounded only by this one seam. The unbounded common exterior is assumed bounded on its finite side by this face, its reflected face and their common seam, with transverse intersection there. In particular each face belongs to the opposite own exterior and is visible. This is the one-seam configuration of the full-pressure receiver. No genus-zero assumption is needed on the cap.

Take
$$
          u=(x+\rho-b)/\sqrt2,\qquad v=(\rho-b-x)/\sqrt2 .
$$
Suppose a collar of $\Sigma$ is given by $v=H(u,\theta)$, for $0<u<\epsilon$, and for each such $u$ the actual height is a trigonometric polynomial in $\theta$. No uniform degree bound is assumed, and no behavior of its individual coefficients as $u\to0$ is required beyond the physical wall conditions. In particular a rotational reference term $f(u)$ and a perturbation with finitely many active modes at each positive $u$ are allowed.

**Theorem.** Matching forces $\Sigma$ to be a surface of revolution about the $x$ axis. In the physical full-seam experiment with $q=\partial_\nu U_A=0$ on the seam and nowhere vanishing transverse slope of nonzero winding number, matching is therefore impossible. This conclusion uses no arc value on a remote plate, sign restriction on a fixed real slope, elliptic remainder bound at the edge, or other measurement. Section 5 gives the version for general analytically continued meridian coordinates, including sufficiently small curved references with displacements measured in signed normal distance.

## 2. Transporting the finite spectrum to an axis point

At a true match $\Sigma$ is real analytic, by **edge-sharp-arc.md**, §1: the opposite total is analytic in its own exterior, vanishes on $\Sigma$ by equality on the visible fluid and has a nonzero real part as a solution by the plane incidence. The proof there uses the smooth zero graph, including at critical points. Hence on the collar the Fourier coefficients of $H$ are analytic in $u>0$ by the locally uniform analytic charts over the angular circle. There must be a **single** finite bound $N$ on their degrees. Otherwise infinitely many nonzero analytic coefficient functions would have countably many zeros in total and some positive $u$ would see infinitely many modes.

The compact cap must intersect the axis. Otherwise the closed one-form
$$
                        d\theta=\frac{y\,dz-z\,dy}{y^2+z^2}
$$
would be smooth on its closure and have boundary integral $\pm2\pi$ by the one circular seam, contrary to Stokes. It has only finitely many points on the axis. Indeed an accumulation point would be in the real analytic open face, since the seam stays away from the axis. Restricting a local analytic defining equation to the axis would then put an open axis interval in the surface. Such an interval continues along increasing $x$ by the same local argument at any finite endpoint, since the boundary lies at $x=0$. This contradicts compactness. Removing these finitely many points leaves a connected surface, as paths may be rerouted in punctured coordinate disks.

On this punctured analytic face let $\nu$ be the true oriented unit normal. Set
$$
      t=x+\rho,\qquad Y=\nu\times\nabla t,\qquad
      a=d\theta(Y),\qquad \mathcal T= a^{-1}Y
$$
where $a\ne0$, with vector fields acting as derivatives. On the regular coordinate patches $(t,\theta)$, $\mathcal T$ is differentiation in $\theta$ at fixed $t$. On the original collar the function $\rho=b+(u+H)/\sqrt2$ obeys
$$
          P_N(\mathcal T)\rho=0,\qquad
          P_N(w)=w\prod_{j=1}^N(w^2+j^2).                        \tag{P1}
$$
Multiplying by a sufficiently large power of $a$ makes the left side analytic everywhere on the punctured face: each further $\mathcal T$ costs at most two powers in the denominator by differentiation. By continuation this identity holds wherever $a\ne0$, regardless of any intervening folds of the meridian projection.

Fix one axis point $(x_0,0,0)$ and a local real analytic defining function $\Phi(x,y,z)$ of nonzero gradient. Put $t=x-x_0+\rho$ locally by a constant shift. Let
$$
            \Phi(x_0+t,0,0)=c\,t^m+O(t^{m+1}),\qquad c\ne0 .
$$
There is a finite $m\ge1$ because there is no axis interval in the surface. For any angular interval where
$$
       L(\theta)=\Phi_y\cos\theta+\Phi_z\sin\theta-\Phi_x
$$
is nonzero, all these derivatives being at the axis point, the analytic implicit equation
$$
        \Phi(x_0+t-R,\ R\cos\theta,\ R\sin\theta)=0
$$
has a common small solution $R(t,\theta)$ with $R(0,\theta)=0$ on a smaller interval. Some open interval and one sign of $t$ can be chosen with $R>0$ there: its first term is $-c t^m/L(\theta)$, and if $m>1$ then $\Phi_x=0$ so $L$ takes both signs. On that patch $(t,\theta)$ are valid coordinates, so $P_N(\partial_\theta)R=0$. Analyticity through $t=0$ gives the same identity for each Taylor coefficient. In particular $-c/L(\theta)$ must agree on the interval with a trigonometric polynomial of degree at most $N$, by the constant-coefficient ordinary differential equation (P1). The product of this polynomial with $L$ equals a nonzero constant as a Laurent polynomial in $z_*=e^{i\theta}$. A unit in the Laurent polynomial ring is a monomial, as follows from multiplication of the top and bottom powers. The real trigonometric function $L$ must consequently be constant. Thus $\Phi_y=\Phi_z=0,\ \Phi_x\ne0$.

In particular $m=1$ and $R(t,\theta)=t+O(t^2)$ holds analytically on the entire angular circle with a common positive radius. For positive small $t$ the radius $R$ is positive at every angle. For all signed small $t$ its Taylor coefficients are trigonometric polynomials of the same bounded degree $N$ by (P1).

## 3. Signed radius and the inverse identity

Changing the signed radius from $R$ to $-R$ and the angular variable from $\theta$ to $\theta+\pi$ preserves the same Cartesian point. The new meridian parameter is
$$
                     F(t,\theta)=t-2R(t,\theta).
$$
The implicit graph is unique for signed small $t$ at every angle. Applying the change twice therefore gives
$$
               F(F(t,\theta),\theta+\pi)=t .                      \tag{P2}
$$
Here $F=-t+O(t^2)$ and all of its Taylor coefficients in $t$ are real trigonometric polynomials of degree $\le N$.

For the algebraic step write $F=\sum_{j\ge1} F_j(z_*)t^j$ in Laurent notation. If there is a nonconstant coefficient, there is a positive angular exponent, by reality. Put
$$
          \sigma=\max_{j\ge2,\ F_j\ne0}
                        \frac{\deg_+ F_j}{j-1}>0
$$
where $\deg_+$ is the largest Laurent exponent. This positive maximum is attained and only finitely many indices attain it because the degrees are bounded. For each $j$ retain just the coefficient of $z_*^{\sigma(j-1)}$, zero if the exponent is not an integer, and form a polynomial in $t$ from these coefficients including the linear term. Call it $F^\sharp$. It has degree greater than one. For $G(t,z_*)=F(t,-z_*)$ the same procedure gives $G^\sharp$ of the same degree.

In the composition $G(F(t,z_*),z_*)$ a term from the $l$-th outer coefficient with inner degrees $j_1,\ldots,j_l$ totaling $j$ has angular degree at most
$$
              \sigma(l-1)+\sum_{i=1}^l\sigma(j_i-1)
                             =\sigma(j-1).
$$
Equality requires equality in each factor, hence the retained polynomial of the composition is exactly $G^\sharp(F^\sharp(t))$. By (P2) it must equal $t$, impossible by multiplication of polynomial degrees. This proves that $R$ is independent of $\theta$ locally. A nonempty open part of the actual surface is therefore rotational. The analytic rotation-tangency identity propagates throughout $\Sigma$ and the orbits remain on the face, since each has fixed $x>0$ and cannot reach the seam. This proves the first assertion.

## 4. The fixed plane and the physical winding

The other face is the mirror of this rotational face. The unbounded common fluid is therefore axisymmetric. Let $J$ denote reflection in the meridian plane through the axis parallel to $d$. It preserves both this fluid and the prescribed plane with its constant phase. The common solution coincides with its pullback by $J$: the difference is outgoing with zero trace on the whole boundary. Green on truncated exteriors gives zero imaginary flux, then zero far field by the outgoing expansion, and Rellich and continuation give the equality. The transverse seam is a Lipschitz edge, and the common solution is smooth to each wall from the fluid side, so this argument uses legitimate Dirichlet traces.

The pressure on the exposed face is read from this same solution. Its unit-arclength transverse derivative at the seam is carried to itself under $J$. For transverse coordinates with arbitrary positive speeds the normalized nonzero slope still has this property when $q=0$ along the entire seam. Indeed any tangential derivative along the seam vanishes, and the remaining speed factor is positive. The map to the unit circle of the normalized slope thus equals its composition with a degree $-1$ reflection, and has degree zero. This rules out the prescribed nonzero winding in (M1) of **../mt-cost-20261221/cost12-symbol.md** or (N1) of **cost13-kernel.md** whenever the geometry in the theorem is present. It also rules out (1), by the mirror equivalence in §2 of **edge-sharp-arc.md**.

In particular replacing a heat multiplier by a cutoff that leaves only finitely many modes at each positive $u$ cannot realize (1) on this one-seam receiver while maintaining the nonzero winding. The angular dependence can switch bands at arbitrarily many scales and every individual coefficient can be flat at the seam. The result does not apply to a cutoff scheme that leaves an infinite tail at every fixed $u$. A true open zero interval for each mode, as in **edge-sharp-band.md** §1, gives the simpler argument of that note with no continuation to the axis required.

## 5. Meridional coordinate changes

Here is a version for a curved reference, with the exact extra requirement on the chart. Replace the meridian variables by
$$
                 t=t(x,\rho),\qquad v=v(x,\rho)
$$
that are real analytic on a neighborhood of the meridian projection of the punctured exposed face. The functions need not give global injective coordinates. Near **one** of its axis points assume they admit analytic germs through $\rho=0$ in the signed variables and, at that axis point,
$$
      t_x t_\rho\ne0,\qquad J_0=t_x v_\rho-t_\rho v_x\ne0.         \tag{P3}
$$
Suppose the true wall near the seam is given by a finite Fourier graph $v=H(t,\theta)$ on an open band with the corresponding regular coordinates. Then the same conclusions hold.

Use the same finite-degree and differential identities as in §2, with the new $t$ defining $\mathcal T$ and with $v$ replacing $\rho$ in (P1). Near the chosen axis point subtract the value of $t$ there. Write $v=v_0(t)+w$, where $v_0(t)$ is the analytic height of $\rho=0$, possible since $t_x\ne0$. The local inverse gives $x=x(t,w)$, $\rho=\rho(t,w)$ with $\rho(t,0)=0$, $x(t,0)=x_0+t/t_x+O(t^2)$, $x_w=-t_\rho/J_0,\ \rho_w=t_x/J_0$ at the point. The defining equation now has the form
$$
       \Phi(x(t,w),\rho(t,w)\cos\theta,\rho(t,w)\sin\theta)=0
$$
with derivative in $w$ at zero
$$
           L(\theta)=\Phi_x x_w+
                      (\Phi_y\cos\theta+\Phi_z\sin\theta)\rho_w .
$$
Where this is nonzero the solution has leading term $-c' t^m/L(\theta)$ with $c'\ne0$ independent of angle, by the same axis contact computation. Some interval and choice of sign give positive radius: if $m>1$ then $\Phi_x=0$ and $L$ takes both signs, and for $m=1$ the sign of $t$ is free. Applying (P1) to $v$ gives the same Fourier bound on $w$. The Laurent-unit argument forces $\Phi_y=\Phi_z=0$ once again. The graph now extends to all angles for signed small $t$. Its linear coefficient is constant and $\rho$ on it has derivative $1/t_\rho$ at zero, because the tangent plane is perpendicular to the axis.

The signed reversal changes $t$ on this graph to
$$
 F(t,\theta)=\Lambda(t,w(t,\theta)),\qquad
       \Lambda(t,w)=t\big(x(t,w),-\rho(t,w)\big),
$$
using the shifted $t$ as the coordinate function on the right. The change has derivative $-1$ along the graph at zero and still satisfies (P2). At fixed $t$ one has $\Lambda_w(0,0)=-2t_\rho\rho_w\ne0$. Although $F$ need not have a uniform degree bound, the previous weighted proof applies. In fact if any Taylor coefficient of $w$ is nonconstant, define $\sigma>0$ from those of $w$ as in §3. A term in $\Lambda$ of total degree $p\ge2$ contributes to the coefficient of $t^j$ with angular degree at most $\sigma(j-p)$, strictly below the retained exponent. Thus the retained polynomial of $F$ has linear term $-t$ and its higher terms are exactly the retained higher terms of $w$ times $\Lambda_w(0,0)$. This polynomial is finite of degree greater than one. Its counterpart for the inverse has the same degree, again contradicting (P2). Hence the actual graph is locally rotational. This proves the version with (P3).

One way to verify the coordinate hypothesis for the normal displacement over $A_0=f(U_0)$ of **cost13-kernel.md** is as follows. Use $A_0=(\rho-b-x)/\sqrt2,\ U_0=(\rho-b+x)/\sqrt2$. Suppose their absolute values on the projection of the whole compact cap are less than a fixed $B>0$. Choose an analytic $f$ on a neighborhood of $[-3B,3B]$ with
$$
        |f|<B,\quad |f'|<1/2,\quad |f''|<1/(4B).
$$
This allows any sufficiently small prescribed nonzero polynomial terms at orders three and five on a fixed cap box. The foot parameter $t$ solves
$$
            t-U_0-(A_0-f(t))f'(t)=0.
$$
The left side has derivative $1+f'^2-(A_0-f)f''>1/2$ and opposite signs at the two endpoints. It defines an analytic foot over the box with
$$
             dt=\frac{dU_0+f'(t)dA_0}
                         {1+f'^2-(A_0-f)f''}.
$$
Both $t_x$ and $t_\rho$ are nonzero. The signed height $v=(A_0-f(t))\sqrt{1+f'(t)^2}$ completes a regular analytic meridian chart, since the inverse is $U_0=t-v f'/\sqrt{1+f'^2},\ A_0=f(t)+v/\sqrt{1+f'^2}$ and the foot is locally unique. Arclength in place of the foot is an increasing analytic reparametrization and does not change the Fourier condition. These sufficient bounds are an example only. An arbitrary reference analytic just at the seam is not assumed to admit the continuation in (P3). For a true Fourier pass band with an open zero interval at every fixed frequency the direct argument of **edge-sharp-band.md**, §§1,3 is available without that extension.
