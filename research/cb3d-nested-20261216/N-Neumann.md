# N78. The complementary Neumann primitive and an absorbing equation

Use $w=\bar p U$, $s=w-1$, $\rho>0$. In this note $s$ is the demodulated remainder, and $\nu$ refers to the material-outward normal unless a domain normal is written explicitly. The meridian measure is $d\rho dz$. Take
\[
 dC=\rho(w_z+2ik w)\,d\rho-\rho w_\rho\,dz,
 \qquad c=C-ik\rho^2.
\]
The form is closed by the actual weighted equation. It is the forward Wronskian form of NIT-01, and $C=b+ik\rho^2w$ with $b$ from NJG-06 up to a constant. It gives
\[
 C_{\rho\rho}-\rho^{-1}C_\rho+C_{zz}+2ik C_z=0,\qquad
 \partial_\nu C=0,\qquad \partial_\tau C=\rho \bar p q,
 \quad \tau=(\nu_z,-\nu_\rho).
\]
The last two identities are on the complete physical walls. The equation follows by differentiating both prescribed derivatives. These formulas apply on every branch. A cut-free assertion on a toroidal exterior would in general be false.

Normalize $C=0$ on the lower free axis, with $C$ continued along the remote half-circles from south to north. If the material meets the axis, this specifies a single branch on the positive exterior meridian. Otherwise slit from the body to the axis through the fluid along a finite arc. On axis intervals reached from the upper side the value is the period
$P=\int_{\Gamma}^{-\tau}\rho\bar p q\,d\ell$, with $-\tau$ denoting the orientation. Thus $P=F(d)/(2\pi)$ for the prescribed pure wave. For a torus the opposite cut traces differ by a period. All the claims below hold separately for either actual exterior. At a nested match use the same branch near infinity. If the meridian shell needs a cut, the formulas can also be used by dividing the shell and adding all one-sided boundary terms.

## A pure-end distinction and strict integrability

Take the axial origin strictly below the whole body and the cut. Use $r^2=\rho^2+z^2$, $\mu=z/r$, $x=r+z$, $y=r-z$. A constant incident phase after translation is incorporated in the amplitudes so that $w$ is unchanged. For an admission test allow a smooth additional axial angular illumination. Then
\[
 s=\sum_{\sigma=\pm1}\frac{e^{ikr(\sigma-\mu)}}{r} f_\sigma(r,\mu),
 \quad f_\sigma=a_\sigma(\mu)+O(r^{-1}),\quad
 \partial_r f_\sigma=O(r^{-2}).
\]
The remainders may be taken with any fixed finite number of angular derivatives in $\mu$ and the needed radial symbol bounds. This follows for the outgoing part by expansion of its compact layer kernel. For the extra smooth illumination, its spherical integral is a Fourier integral in the cosine of the angle about the observation direction with a smooth circular mean as density. Integration by parts gives the two endpoints, to arbitrary order with differentiated remainders. Smooth rotation invariance gives smoothness in $\mu$ up to both poles, also following from even Taylor expansion at a pole. Assign any rapidly small remainder to one of the terms. In the pure case $a_+=F/(4\pi)$ in coordinates with the original origin and $a_-=0$. An actual nonzero smooth axial correction has $a_-\not\equiv0$ since the incoming coefficient is a nonzero constant times that density evaluated antipodally.

At fixed $r$ one has $c_\mu=-r^2(s_r+2ik\mu s)$. Integration from $-1$ gives
\[
 c=\sum_{\sigma=\pm1}(\sigma+\mu)e^{ikr(\sigma-\mu)}a_\sigma(\mu)
       +2a_-(-1)+O(r^{-1}).
\]
Indeed differentiation of the displayed leading oscillatory terms supplies the order $r$ part. The error in the derivative is a sum of bounded smooth amplitudes with those phases and has an $O(r^{-1})$ primitive by integration by parts. In particular the period reads $2a_+(1)+2a_-(-1)$. Put $a=c-xs$. Then
\[
 I=\int_{G_D^{\rm mer}}\frac{\rho}{rx}|a|^2\,d\rho\,dz <\infty
\]
for the pure end, whereas the integral diverges for every nonzero smooth additional incidence. For the first assertion the sharper estimate $|a|\le C_0(1+\mu)/r$ follows by differentiating $a$ at fixed $r$ for the pure outgoing expansion. The derivative is $-e^{ikr(1-\mu)}(r\partial_r f_++(1+\mu)\partial_\mu f_+)$, and $a(-1)=0$. Integrate the first part directly, the second by parts. At infinity the weighted area element is $dr\,d\mu/(1+\mu)$. On compact parts the apparent singularity on the south axis causes no difficulty because $c=O(\rho^2)$ on this regular branch. At the focus $x=\rho^2/y$, $c=O(\rho^2)$, and $a=O(x)$ there. The other axis portions have $x>0$. In the mixed case on every compact subinterval of $(-1,1)$,
\[
 a=-2e^{-ikr(1+\mu)}a_-(\mu)+2a_-(-1)+O(r^{-1}).
\]
The radial average of its modulus squared is positive on some subinterval, proving the divergence. In particular the value of the period alone would miss corrections supported away from the poles.

## The complete transfer of this integral

Let $b'=c+ys$ where the prime is a name, not a derivative. From $c_x=-y(s_y-ik s)$, $c_y=x(s_x+ik s)$ we obtain
\[
 a_x+b'_y=ik(b'-a),\qquad y a_y=x b'_x .
\]
Differentiate the first identity in $x$ to get
$x a_{xx}+y a_{yy}+a_y+ik(x a_x-y a_y)=0$.
Thus $h=p a/\sqrt{x}$ satisfies
\[
  \left(\partial_x x\partial_x+\partial_y y\partial_y+
         k^2(x+y)/4-1/(4x)+ik/2\right) h=0
\]
where the initial derivatives are in divergence form. This is an integrated variable, distinct from the differentiated variables of NAD-whittaker. The imaginary part after multiplication by $\bar h$ in physical coordinates is
\[
 \operatorname{div}_{\rho,z} Q=-k\frac{\rho}{rx}|a|^2,\qquad
 Q=\frac{\rho}{x}\left(\Im(\bar a\nabla a)+k e_z |a|^2\right).
\]
Here $\Delta_{\rm ax}=(2/r)(\partial_x x\partial_x+\partial_y y\partial_y)$. Hence in a pure exterior
\[
 k I=\int_{\Gamma_D^{\rm mer}} Q\cdot\nu\,d\ell
               -\int_{\text{both cut faces}} Q\cdot n_{\rm slit}\,d\ell,
\]
where on the actual wall
\[
 Q\cdot\nu=\frac{\rho}{x}
 \left[\Im\{(\bar c+x)(-2ik\rho\nu_\rho+\partial_\nu x-x\bar p q)\}
                   +k\nu_z |c+x|^2\right].
\]
This uses $s=-1$ and $c_\nu=-2ik\rho\nu_\rho$. The far term vanishes by the preceding estimates, which also give $\partial_r a=O((1+\mu)/r)$ by differentiating the primitive. At the axes and small arc around the focus take the limits using $a=O(\rho^2)$ on compact south segments, $a=O(x)$ near the focus, and bounded derivatives there. The integral is positive for the true nontrivial scattered field. If $a=0$, then $b'_x=0$ and $b'_y=ikb'$ in the remote region, where $b'=(x+y)s$. Its decay at angular infinity along an outgoing expansion would require $a_+(\mu)$ to be constant. To handle this exception, observe that $s=C_1 e^{iky}/(x+y)$ on the large quadrant. The physical scattered wave would then be a point monopole at the chosen focus, which lies in the regular exterior. Continuation forces $C_1=0$, impossible for a hard body.

## What happens in the shell

Use $a_U=C-xw$ in place of $a$. The same PDE and flux with $a_U$ hold for the total, on a cut wherever necessary. Its wall flux is
\[
 -\rho\Im(\bar C\,\bar p q)+\frac{k\rho}{x}\nu_z |C|^2 .
\]
The coefficient of the positive density has the exact decomposition
\[
 \frac{\rho}{rx}|C-xw|^2
 =E-\widehat r\cdot J,\qquad E=\frac{|C|^2}{\rho}+\rho |w|^2,\quad
 J=(2\Re(\bar C w), |C|^2/\rho-\rho |w|^2).
\]
Direct differentiation gives $\mathrm{div}J=0$. On each wall $J=(0,|C|^2/\rho)$. Since $\rho/x=(r-z)/\rho$, the $r$ part of the wall flux is precisely the integration by parts term from $\widehat r\cdot J$. On any truncated piece bounded away from the axis the cancellation is literal after retaining the other faces. In particular one must not integrate $E$ and $J$ separately without truncation on an axis segment with nonzero $C$. The same decomposition with $c,s$ holds in the exterior. Moving the focus only changes the radial gradient term. This defeats an attempt at independent signs from varying that focus. Purity at infinity in the preceding integral does not force a conflicting inequality for the two finite wall integrals.
