# NFL34-1. Both critical parabolic sequences with the actual outgoing prescription

Use $d=e_3$ by rotation and let $c d$ be any axial focus off the complete wall of an axial legal body $D$. Put $z=d\cdot X-c$, $r=|X-cd|$ and, for **each** $\sigma=\pm1$,
\[
 x=r+\sigma z,\quad v=r-\sigma z,\quad
 p=e^{ikc}e^{i\sigma k(x-v)/2},\qquad
 A_x=\partial_x x\partial_x+k^2 x/4 .
\]
Thus $\rho=\sqrt{xv}$ and physical volume is $(x+v)dx\,dv\,d\varphi/4$. Extend the true total by zero through the material and put $s=U_D^0-p$. Its genuine outgoing part outside a housing has coefficient $F/(4\pi)$ in the usual convention. Let $q=\partial_{\nu_D}U_D$ with normal into fluid. In the closed quadrant,
\[
 (A_x+A_v)s=\mu,\qquad \mu=(2\pi)^{-1}(x,v)_*(q\,dS).              \tag{1}
\]
This follows from the full Helmholtz equation of the zero extension using the volume factor above. The equation is weak against smooth tests through $x=0$ and $v=0$. The only tip is the focus, where excision leaves vanishing error by the locally bounded gradient of the pulled-back tests. The axial endpoints have the true regular condition, without a logarithmic source. In a nested equal-column pair the outer body is axial by the standard rotation argument at the dense nonzero pressure set, so (1) applies separately on each wall.

Write $L_j(t)=\sum_{l=0}^j\binom jl(-t)^l/l!$,
\[
 \lambda_j=ik(j+1/2),\qquad
 \phi_j(x)=e^{ikx/2}L_j(-ikx),\qquad j=0,1,2,\ldots.
\]
Then $A_x\phi_j=\lambda_j\phi_j$ by the Laguerre equation. Define measures and functions
\[
 \mu_j(dv)=\int\phi_j(x)\,\mu(dx,dv),\qquad
 W_j(v)=\lim_{\epsilon\downarrow0}
                \int_0^\infty e^{-\epsilon x}\phi_j(x)s(x,v)\,dx . \tag{2}
\]
The transform is bilinear in the eigenfunction and the field, with **no conjugation**. There is no assignment of a real spectral atom to the imaginary points.

## Genuine outgoing prescription

The limits in (2) exist locally uniformly for $v\ge0$ and satisfy
\[
 (A_v+\lambda_j)W_j=\mu_j,\qquad
 W_j=O(v^{-j-1}),\quad W_j'=O(v^{-j-1})\quad(v\to\infty).             \tag{3}
\]
Each $W_j$ is the unique continuous, regular-at-zero, square-integrable solution, with no wall ignored in the projection. The full crossed identities are
\[
 \int \overline{W_l}\,d\mu_j-\int W_j\,d\overline{\mu_l}
              =ik(j+l+1)\int_0^\infty\overline{W_l}W_j\,dv.       \tag{4}
\]

Here are detailed justifications. At large $x+v$ the compact physical outgoing layer gives
\[
 s=e^{ik(x+v)/2}a(x,v),\qquad
 |\partial_x^u\partial_v^w a|\le C_{u,w}(x+v)^{-1-u-w}.             \tag{5}
\]
Indeed it is $(x+v)^{-1}$ times a smooth profile of $\sigma(x-v)/(x+v)$ and $(x+v)^{-1}$, by expansion of the compact layer and ordinary axis regularity. For bounded $v$ and large $x$ that profile is even analytic near the endpoint of its angular argument. To see this directly expand the physical kernel at infinity using the convergent binomial square root for the distance divided by $r$, retaining the exponential after removing $e^{ikr}$. The expansion is holomorphic near each real spherical direction and inverse radius zero. Rotational averaging removes odd transverse powers and makes the result holomorphic in the axial angular coordinate near the poles. This also justifies all required real derivatives. On compact $x,v$ the zero extension is continuous, with the actual value $-p$ for $s$ inside material.

For bounded $v$ the large-$x$ tail in (2) is an oscillatory integral with phase $kx$ and symbol of order $j-1$. Repeated integration by parts first against $e^{(ik-\epsilon)x}$ gives the limit, as well as uniform boundedness for arbitrary fixed polynomial weights at infinity. Applying (1) with $e^{-\epsilon x}\phi_j(x)$ times a test in $v$ therefore leaves no commutator in the limit, because its terms are such bounded integrals multiplied by $\epsilon$ or $\epsilon^2$. This proves the equation in (3).

For $v$ beyond the housing use Rodrigues' identity
\[
 e^{ikx}L_j(-ikx)=\frac1{j!}\partial_x^j(e^{ikx}x^j).
\]
After $j$ integrations by parts the terms differentiated on the damping vanish in the limit by the same oscillatory integral estimate. The endpoint at zero vanishes by the factor $x^j$. Thus
\[
 e^{-ikv/2}W_j(v)=
 \frac{(-1)^j}{j!}\int_0^\infty e^{ikx}x^j\partial_x^j a(x,v)\,dx .\tag{6}
\]
Integrate by parts $j+2$ times. At zero all derivatives of the amplitude below order $j$ vanish, its order $j$ derivative is $j!\partial_x^j a(0,v)$, and the next term is $O(v^{-j-2})$. The absolute integral of the derivative of order $j+2$ is $O(v^{-j-2})$ by (5), using $x=v t$. The same argument after one $v$ derivative gives (3) and in fact
\[
 e^{-ikv/2}W_j(v)=
       (-1)^j(i/k)^{j+1}\partial_x^j a(0,v)+O(v^{-j-2}).             \tag{7}
\]

The measure $\mu_j$ has no atom at $v=0$, since the preimage there is on the axis and has physical area zero. By (3), $vW_j'$ has locally bounded variation away from zero and finite limiting value at zero. A nonzero limiting value would contradict continuity by logarithmic growth. Green's formula on compact intervals, valid for the continuous functions with measure derivatives of their fluxes, now gives (4) by the endpoint bounds. For uniqueness use the same argument or the following cutoff version on the homogeneous difference $f$. On a far annulus $R<v<2R$, the equation tested against a smooth enlarged cutoff times $\bar f$ bounds $\int_R^{2R} v|f'|^2$ by $C R\int_{R/2}^{4R}|f|^2$. Testing the imaginary part against a cutoff equal to one up to $R$ and zero after $2R$, with derivative $O(1/R)$, gives $k(j+1/2)\|f\|_2^2=0$ in the limit by Cauchy-Schwarz. This also shows that the choice of prescription in (3) is unambiguous.

## Increment over N48. Fixed-slice growth, the two orientations and the exterior coefficients

The one-sided homogeneous/inhomogeneous prescription above is the absorbed version of N48, N-Laguerre.md, in its positive orientation. The purpose here is to compare the **two** orientations at a single fixed real slice, including the reversed plane subtraction, and to keep the crossed Gram. N48 already detects the correction by a one-sign all-order infinity prescription or by varying focus.

For every compact interval of $v$ including zero and either sign,
\[
                          |W_j(v)|\le C e^{C\sqrt{j+1}} .          \tag{8}
\]
Use the generating function
\[
 G(t,v)=\frac1{1-t}\int_0^\infty
       \exp\left(\frac{ikx}{2}\frac{1+t}{1-t}\right)s(x,v)\,dx .
                                                                        \tag{9}
\]
In $|t|<1$ take the real interval to a fixed large $R$, then $x=R+iu$ for $u\ge0$. The holomorphy in (5) applies on the vertical end uniformly for bounded $v$. The total exponential there includes $e^{ikx/(1-t)}$ and is bounded by $e^{kR/|1-t|}e^{-ku/2}$ since $\Re(1/(1-t))>1/2$. Thus (9) is holomorphic and bounded by $C|1-t|^{-1}\exp(C/|1-t|)$. Its Taylor coefficients are the integrals with $\phi_j$ on this contour by the Laguerre generating series. For each $j$ rotate with $e^{-\epsilon x}$ first so the remote quadrant arc vanishes, then remove $\epsilon$ on the vertical end to identify (2). Cauchy's estimate at radius $1-1/\sqrt{j+1}$ gives (8).

In (5) write the leading coefficient by
\[
 H_\sigma(t)=
 \frac{ e^{ikc\,\sigma(t-1)/(t+1)}
            F(\sigma(t-1)/(t+1))}{2\pi(1+t)} .
\]
The axisymmetric pattern as a function of axial cosine is entire by rotational averaging of the compact physical layer (expand the transverse Bessel factor). Formula (7) gives
\[
 \lim_{v\to\infty}v^{j+1}e^{-ikv/2}W_j(v)
                  =(-1)^j(i/k)^{j+1}H_\sigma^{(j)}(0).             \tag{10}
\]
The Taylor radius of $H_\sigma$ is exactly one. Removing its only possible finite singularity at $-1$ would give a function holomorphic on the sphere with a zero at infinity, contradicting the nonzero far field. For $\sigma=-1$, $F(1)\ne0$ by the optical theorem. For that sign all the derivatives in (10) are nonzero simultaneously outside a countable set of axial foci. Indeed after dividing by $e^{ikc}$ each is a polynomial of exact degree $j$ in $c$. The functions $W_j$ are then independent already on the tail by distinct leading powers, so the matrix in (4) divided entrywise by $ik(j+l+1)$ is strictly positive definite on every finite block.

## Pure subtraction and mixed countertest

Before subtracting $p$ its damped contribution to (2) is respectively
\[
 \begin{array}{ll}
 \sigma=+1:& e^{ikc-ikv/2}\,
              \epsilon^j/(\epsilon-ik)^{j+1},\\[2mm]
 \sigma=-1:& e^{ikc+ikv/2}\,
                  \epsilon^{-1}(1+ik/\epsilon)^j .
 \end{array}
\]
This follows by integrating the finite polynomial. Thus at one end the plane survives as the finite value $i e^{ikc-ikv/2}/k$ only for $j=0$, and at the other it must be removed before taking the limit.

Consider the additional illumination $Hh=\int_{\mathbb S^2}e^{ik\theta\cdot X}h(\theta\cdot d)d\theta$ with $h$ smooth supported in a compact subinterval of $(-1,1)$, including R998. Form (2) after subtracting only $p$ from the mixed physical total. Split $U^0-p$ into the outgoing correction $U^0-p-Hh$ and $Hh$. The first part satisfies (3), (4) and (8) with the actual new conormal. The second adds exactly
\[
 e^{-ikv/2}L_j(ikv)\,C_{\sigma,j},\qquad
 C_{\sigma,j}=\frac{4\pi i}{k}
      \int_{-1}^1\frac{e^{ikct}h(t)}{1+\sigma t}
             \left(-\frac{1-\sigma t}{1+\sigma t}\right)^j dt .   \tag{11}
\]
Indeed the angularly averaged plane for fixed $t$ is $e^{ikct+i\sigma tk(x-v)/2}J_0(k\sqrt{1-t^2}\sqrt{xv})$. Use (9) with damping before taking Taylor coefficients. The integral of $e^{-b x}J_0(a\sqrt x)$ equals $b^{-1}e^{-a^2/(4b)}$ for $\Re b>0$ by the Bessel series. After removing damping the germ at generating parameter $z=0$ equals, up to $e^{ikct}$,
\[
 \frac{2i}{k(1+\sigma t)}e^{-ikv/2}
 \frac{\exp\{ikv\,q z/(1+q z)\}}{1+q z},\qquad
 q=(1-\sigma t)/(1+\sigma t).
\]
The germ limit is uniform since $1+\sigma t$ is bounded below. This proves (11) by the generating series and azimuthal factor $2\pi$.

For $h\ne0$ let $R_\sigma$ be the maximum of $q$ on its support. Then
\[
                    \limsup_j |C_{\sigma,j}|^{1/j}=R_\sigma .
\]
Indeed the coefficients up to sign are moments of a smooth density in $q>0$ with support ending at $R_\sigma$. A smaller upper rate would extend its Cauchy transform at infinity by the moment series through a terminal interval of support. The upper and lower boundary values would coincide there, impossible since their difference is up to sign $2\pi i$ times the density by the Poisson approximate identity. The reverse bound is immediate. Also
\[
                         1\le |L_j(ikv)|\le e^{2\sqrt{kjv}}
\]
by the series and the product over positive real zeros. The zeros follow by Rodrigues orthogonality to lower degrees with weight $e^{-t}$ on $(0,\infty)$, since fewer than $j$ sign changes would contradict this orthogonality.

At least one $R_\sigma>1$ for any nonzero smooth density in this class. The mixed total violates (8) on every fixed slice in at least one sign. For the forward belt of R998 the additional term in the plus sign decays exponentially on any compact slice, while in the minus sign its limsup root exceeds one. No characterization of arbitrary distributional mixtures is inferred.

In a nested match the sequence differences are exact finite integrals of the compact shell field, vanish outside its complementary projection, and satisfy (3)–(4) with signed loads. Those facts including (8) hold also for any zero-extended smooth shell mode. The term (11) cancels identically on subtraction. Keeping only the crossed Gram of the outgoing corrections on each wall is insufficient as well. The individual wall zeros must be used.
