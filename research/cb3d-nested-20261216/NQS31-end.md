# NQS31. The half-turn at the genuine outgoing end

Use NQS31-index, in particular its meridional positive orientation, spin connection $\mathcal A$, and projective Jacobian $\mathcal J$. For an actual single body $D_0$ in the axial pure experiment, let $N_i,N_w,N_a,N_c$ have the analogous meanings on its entire exterior. Then these counts are finite, and
\[
 \boxed{\displaystyle
 \lim_{R\to\infty}\int_{\text{exterior},\ r<R}\mathcal J\,d\rho\,dz
     =\pi(2\delta_{D_0}-3)+4\pi N_i+
                     2\pi(N_w+N_a)+\pi N_c .}                      \tag{1}
\]
This is the circular improper integral. We do not assume absolute integrability at infinity.

Use spherical angle $\vartheta$ increasing from the positive axis, and here write $R$ for distance, $c=\cos\vartheta,\ b_0=\sin\vartheta$, so the boundary orientation at infinity is **decreasing** $\vartheta$. The last formula of (4) of NQS31-index gives for increasing angle
\[
 2\mathcal A(\partial_\vartheta)
                = R\,\partial_R\log E + H_R/(E b_0).                 \tag{2}
\]
Set $t=1/R$, $s=u-p=e^{ikR}a(t,\vartheta)/R$ and $\mathcal U=R e^{-ikR}(Y,v)$. By the exact derivative formula of NTC31-2,
\[
  \mathcal U=ik a(b_0,c-1)+(-t^2a_t-t a)(b_0,c)+t a_\vartheta(c,-b_0),
   \qquad E=b_0|\mathcal U|^2/R .                                   \tag{3}
\]
All angular zeros are included. We give the extra relative bounds needed in (2), which do not follow from the undifferentiated leading amplitude alone.

We use the actual compact-source expansion of NTC31-2. In detail $a$ is analytic in $t$ and in $c$ near $t=0,-1\le c\le1$ by the outgoing Helmholtz kernel on compact sources and axial symmetry. Writing $a=\sum a_j t^j$ gives
\[
 (2ik)(j+1)a_{j+1}=
       (\partial_{\vartheta\vartheta}+\cot\vartheta\,\partial_\vartheta
                                                     +j(j+1))a_j.
\]
Rellich and the nonzero incident plane exclude an identically zero $a_0$, and the ordinary optical identity $\Im a_0(0)=k\int_{S^2}|a_0|^2\,d\omega/(4\pi)>0$ in this convention excludes a forward zero. The optical identity also follows by the current flux on the large sphere and the forward plane term of NGA-3.

**Interior angles.** The two principal vectors multiplying $ik a$ and $t a_\vartheta$ in (3) are linearly independent with determinant bounded away from zero near any fixed interior angle. At an angular zero of order $m$ in $w=\vartheta-\vartheta_*$ put $h=(w^2+t)^{1/2}$. The recurrence gives the leading weighted homogeneous part
\[
 a=a_* P_m(w,t)+O(h^{m+1}),\qquad
 P_m=\sum_{2j\le m}\frac{m!}{(2ik)^j j!(m-2j)!} w^{m-2j}t^j .
\]
The estimates can be differentiated in $w$ and $t$ at a cost of one and two weights, respectively, by analytic Taylor expansion. The polynomial $P_m(w,1)$ has no nonzero real roots. Indeed it is the coefficient polynomial of $\exp(wX+X^2/(2ik))$, multiplied by $m!$. Thus it is $(i/k)^{m/2}$ times the probabilists' Hermite polynomial at $w/\sqrt{i/k}$ by scaling $\exp(wX-X^2/2)$. The latter has all roots real simple, as follows from the Rodrigues formula $(-1)^m e^{x^2/2}(d/dx)^m e^{-x^2/2}$ and integration by parts against lower degree polynomials with Gaussian weight. A smaller number of real sign changes would contradict orthogonality by testing with the product of the sign-change factors. The zero at zero occurs exactly for odd $m$.

Consequently for even $m$, $|a|\gtrsim h^m$ and $|t\partial_t\mathcal U|\lesssim h^m$. For odd $m$, $P_m=w Q_{m-1}$ with $|Q_{m-1}|\gtrsim h^{m-1}$ by the same compact weighted homogeneity. If $|w|\ge C_* h^2$ with sufficiently large constant $C_*$, then
\[
 |a|\gtrsim |w|h^{m-1},\qquad
 |t a_t|+|t a_\vartheta|+|t^2a_{t\vartheta}|+
                 |t^2a_{tt}|\lesssim |w|h^{m-1}.
\]
In the complementary region $h^2\asymp t$, $\partial_\vartheta a$ has magnitude bounded below by a fixed multiple of $h^{m-1}$ by the simple zero of $P_m(w,1)$ at zero. The same sum of weighted derivatives in the last display is now $O(h^{m+1})$, since the leading polynomial is divisible by $w$. Thus the term $-t^2 a_t-ta$ is relatively negligible against $|a|+t|a_\vartheta|$ throughout. We have $|\mathcal U|>0$ and $|t\partial_t\mathcal U|\le C|\mathcal U|$. All estimates use fixed angular neighborhoods and are trivial away from leading zeros.

**Poles.** Near the forward pole the nonvanishing $a_0(0)$ and (3) give
\[
 |\mathcal U|\gtrsim b_0+t,\qquad
 |t\partial_t\mathcal U|\lesssim t,\qquad
 |\Re(\overline{\mathcal U_1}\mathcal U_2)|
                           \lesssim b_0(b_0^2+t^2).
\]
For the last bound use $\mathcal U_1=ik b_0 a+O(t b_0)$,
$\mathcal U_2=ik(c-1)a-tc a+O(t^2+tb_0^2)$ and cancellation in the real part of the product of the first term with $-t c a$. For the lower bound use the first component when $b_0\ge t$ and otherwise the second.

Near the backward pole let $q=1+c$ and $a_0=a_*q^m+O(q^{m+1})$, $m\ge0$. By the recurrence the homogeneous part in $(q,t)$ is
\[
     a_* \frac{m! t^m}{(ik)^m} L_m(-ik q/t),\qquad
     L_m(w)=\sum_{p=0}^m\binom mp\frac{(-w)^p}{p!}.
\]
This polynomial has no zeros for $q,t\ge0$ except possibly at the origin, since the zeros of $L_m$ lie on the positive real axis. As in NTC31-2, this last fact follows by the Rodrigues formula $e^w(d/dw)^m(w^m e^{-w})/m!$, orthogonality with weight $e^{-w}$ and the same sign-change test. Hence $|a|\gtrsim(q+t)^m$, and $|t a_\vartheta|\lesssim b_0(q+t)^m$ by angular differentiation. All terms retain their corresponding upper orders under $t\partial_t$. The second component of $\mathcal U$ therefore dominates by the nonzero factor $ik(c-1)$ for small enough backward neighborhood. The first has modulus $O(b_0(q+t)^m)$.

Together the estimates show the absence of common zeros of the two derivatives at every sufficiently large radius, also on the axis by their unweighted extension. They bound $R\partial_R\log E$ uniformly in the open angles. Moreover
\[
     H_R/E=b_0\frac{|\mathcal U_1|^2-|\mathcal U_2|^2}{|\mathcal U|^2}
            +2c\frac{\Re(\overline{\mathcal U_1}\mathcal U_2)}
                         {|\mathcal U|^2}
\]
is $O(b_0)$ at both poles. Away from the finitely many angular zeros and the two poles, (3) gives $R\partial_R\log E\to-1$ and $H_R/E\to0$. Bounded convergence in (2) proves
\[
              \int_{\text{positive outer semicircle}}\mathcal A
                              \longrightarrow\pi/2 .
\]
Apply Stokes as in NQS31-index, remembering the inward orientation of the physical wall as boundary of the exterior. This gives (1).

The single outgoing condition enters before taking the limit in (3). If a smooth incoming tail is present then $\mathcal U$ also has the leading term $ik e^{-2ikR} a_-(\vartheta)(-b_0,-c-1)$ on interior angles. Its radial derivative is of order one wherever $a_-$ is nonzero. In particular the bound $|t\partial_t\mathcal U|\lesssim|\mathcal U|$ used above fails there. The leading incoming and outgoing directional vectors are orthogonal, so the failure of that bound **alone** does not prove that a numerical value of the integral in (1) characterizes purity. The derivation as given is for the true pure field. No exclusion of the mixed physical pairs follows by asserting that the meridian identity (4) by itself detects incidence.

Subtracting the two formulas (1) in a match is compatible with NQS31-index (5). A common zero on the outer wall is an interior zero in the larger fluid and a boundary zero in the exterior of that wall. These have precisely the different weights required for the subtraction. At an axial wall corner the same comparison is between a free-axis count and a half-weight corner. Thus the index is an additional way to evaluate the currents, not yet a contradiction.