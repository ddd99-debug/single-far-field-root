# NWK44-3. A strict pressure order on every causal pair of the compact return, and three turning identities

Work on a real interval access $\mathcal I$ of N116. Set $x=z+H$, $y=z-H$ and $\mathbf V=(\Re V,\Im V)^t$. The two real entries are independent on every open part of $H\ge0$, by the actual opposite plane asymptotics on the chosen end, the interval representation and analyticity. Use a compact normalized simultaneous zero arc $C$ with two axis endpoints as in N117. It need not be embedded, a graph or everywhere regular.

Use arclength $s$ in the chosen orientation, $a=H'$, $b=z'$, and the real vector pressure $p$ defined by
\[
                       \mathbf V_z=a p,\qquad \mathbf V_H=-b p .
\]
Write $r=\det(p,dp/ds)$, including its actual amplitude. On ordinary pieces $a^2+b^2=1$. At isolated singularities there are one-sided analytic parametrizations before arclength normalization. Integrals below are understood piecewise with no jump contribution. In fact the tangent in an analytic parameter can be divided by its common vanishing order, then normalized up to a sign constant on each side. Products $p p^t$ and $\det(p,dp)$ are unchanged by this sign. A finite partition suffices by analyticity on the compact normalization, also for multiple coverings of a projected portion.

## 1. All subarcs with ordered characteristic endpoints

Define on the oriented arc
\[
                    S(s)=\int_{s_0}^s H\,a(a^2-b^2) p p^t\,ds ,
\]
where $s_0$ is the initial axis pole. Then

* $S$ equals zero at the second pole and is positive definite at every point with $H>0$.
* Whenever $H_2-H_1\ge |z_2-z_1|$ and $H_2>H_1$, $S(s_2)-S(s_1)$ is strictly positive definite. The order of the two parameters along the curve does not enter the comparison.
* In particular each pressure path segment with endpoints on a common characteristic has strict matrix order, even when other folds intervene. Equal projected points have identical matrices.

To prove this, for any real linear combination $u$ of the two entries use the closed form
\[
 dS_u=H\big((u_H^2+u_z^2+k^2u^2)dH+2u_Hu_z\,dz\big).                \tag{1}
\]
The equality of cross derivatives is the exact radial equation with the singular term $H^{-1}u_H$. The interval domain $x,y\in\mathcal I$, $H\ge0$, is convex. Normalize by zero on the axis. Restriction to $C$ gives the stated integral on the combination. In particular no multiplicity of a projected zero or area enclosed by the arc is relevant.

In the increasing $x$ direction with $y$ fixed, (1) has derivative $H(4u_x^2+k^2u^2)/2$, and in the decreasing $y$ direction with $x$ fixed the corresponding expression is $H(4u_y^2+k^2u^2)/2$. For a nonzero combination it is impossible for $u$ to vanish identically on any such segment of positive length. Indeed continue the segment to the axis by real analyticity. At that fixed axis endpoint the axial trace has a finite order $m\ge0$, since it is analytic and nonidentically zero on $\mathcal I$. Its first homogeneous term in N117 restricted to the characteristic has nonzero coefficient, a nonzero scalar times the average of $(1+\cos\varphi)^m$ or $(-1+\cos\varphi)^m$. Thus both nontrivial increments are strict. Joining ordered endpoints by the two null steps proves the conclusions by testing all nonzero real coefficients. This proves a subarc restriction and does not assume that $a(a^2-b^2)$ has one sign.

## 2. The pressure turns

The pressure does not have constant projective direction on any open arc. Otherwise a fixed real combination has both Cauchy data zero, impossible on a noncharacteristic subarc by analytic uniqueness. An identically characteristic open segment was just excluded. Zeros of $p$ have finite order in ordinary analytic parameters unless this same contradiction holds.

For every real polynomial $P$ of degree at most two,
\[
       \int_C H r\big[x'^2 P(y)-y'^2 P(x)\big]\,ds=0.              \tag{2}
\]
At every regular point the turn also has the factorization
\[
          r=(a^2-b^2)\det(p,\mathbf V_{Hz}).                        \tag{3}
\]
In particular a characteristic turn forces projective stationarity wherever the pressure is nonzero.

For proof write $A=\det(p,\mathbf V_{zz})$ and $B=\det(p,\mathbf V_{Hz})$. The equation at the zero and $\mathbf V_H=-bp$ imply $A=\det(p,\mathbf V_{HH})$. The derivatives along the curve give
\[
                       aB+bA=a r,\qquad aA+bB=-b r .
\]
Thus (3) holds by multiplication and subtraction, with no division at a fold. For a real vector solution $\mathbf W$ of fixed azimuthal order the form
\[
 J_{\mathbf W}=H\big(\det(\mathbf W,\mathbf W_z)dH+
                               \det(\mathbf W,\mathbf W_H)dz\big)
\]
is closed by its radial equation. In particular both $\mathbf V_H$ and $H\mathbf V_z+z\mathbf V_H$ solve the order-one equation
\[
             W_{HH}+H^{-1}W_H-H^{-2}W=W_{zz}+k^2W.
\]
The two mixed derivative contributions in the second assertion are $2\mathbf V_{Hz}$ and $-2\mathbf V_{Hz}$ and cancel. Both solutions are regular and zero on the axis. For $\mathbf W=\lambda\mathbf V_z+\mu\mathbf V_H$ the value of its form on the tangent is
\[
              H(\lambda a-\mu b)(-\lambda b+\mu a)\,r.
\]
Coefficient derivatives multiply a vector parallel to $p$ and drop from the determinant. Taking $\lambda=H$, $\mu=z-\tau$ for arbitrary real $\tau$, integrating from one pole to the other and using vanishing on the axis yields
\[
               \int_C H r
                \left[(y-\tau)^2 x'^2-(x-\tau)^2 y'^2\right]ds=0.
\]
Indeed the displayed bracket equals minus four times the product of the two factors in the tangent formula. Varying $\tau$ proves (2). No winding assumption on the two phases is involved.

As a consequence a proposed curve with a pressure whose turn has fixed weak sign cannot satisfy the test whenever some quadratic makes the bracket strictly signed except at finitely many points. For example, if $z$ increases and $H$ first increases and then decreases with its maximum at height $z_*$, the coefficient
\[
                  H(a^2+b^2)-2(z-z_*)ab
\]
is positive throughout the open arc. The coefficient of the linear polynomial in (2) then demands turns of both signs. These conditions use the true pressure, not just a number of projected contacts.

## Limitation

Even the strict all-subarc order and (2) apply to the pair in NWK44-2 §3. Its two scalar combinations are nonidentically zero on all intervals by independence. Thus positivity without a further use of the true axial end cannot complete the argument. Neither (1) nor (2) equates an axis primitive across an actual hole with its calibration on the other side of the obstacle.
