# N458. Absolute pressure, interior sheets, and both physical frequencies in the same phase variation

In the physical exterior $G_D$ take $u=p+s$, $p=e^{ikz}$ with its prescribed coefficient. For countertests allow $s=R^{-1}\sum_\pm e^{\pm ikR}a_\pm(\mu)+O(R^{-2})$, $\mu=z/R$, with smooth amplitudes and differentiated expansions. In the actual experiment $a_+=F/(4\pi)$, $a_-=0$. All integrals are three-dimensional with $2\pi\rho$ in the axial reduction. Write
\[
 g+if=e^{-i\alpha}u,\qquad q_f=\partial_{\nu_D} f,\qquad
 v=(\partial_z-ik)u,\quad V=P(-i\partial_z)v,\quad h=\Im(e^{-i\alpha}V),
 \qquad U_t=g+t h+if ,
\]
for any complex polynomial $P$ and real $t$. These auxiliary fields enter a test only. In particular $U_t$ generally has an incoming spherical part even in the pure problem. Set
\[
 J(W)=\Im(\bar W\nabla W),\quad E(W)=|J(W)|^2/|W|^2
\]
with zero value at a zero. In the open exterior let $\sigma_f=(\Delta+k^2)|f|$ as a distribution. It is nonnegative by regularizing the absolute value by $\sqrt{f^2+\epsilon^2}$, and supported on $f=0$. On regular surfaces it is $2|\nabla f|\,dS$ by the two one-sided normal derivatives. Use the measure itself without any regularity assumption on the other nodes.

## 1. A compact positive term and an exact exterior test

Put
\[
 \mathcal L_{\alpha,P}(t,R)=\int_{G_D\cap B_R}
         [E(U_t)+E(U_{-t})-2E(U_0)],\qquad
 C_{\alpha,P}(t)=\pi|t|\int_{\partial D}|h q_f|+
             \pi\int_{G_D} (|t h|-|g|)_+\,d\sigma_f .
\]
The latter integral has bounded support for each fixed $t$, uniformly in $\alpha$, since $|g|=|u|$ on $f=0$, $|u|\to1$ and $h=O(1/R)$. Define
\[
 b_\pm(\mu)=ik(\pm\mu-1)P(\pm k\mu)a_\pm(\mu),\qquad
 B_\alpha=(e^{-i\alpha}b_+-e^{i\alpha}\overline{b_-})/(2i).
\]
Then uniformly in $\alpha$ for bounded $t$ and fixed $P$,
\[
 \boxed{\displaystyle
  \mathcal L_{\alpha,P}(t,R)= C_{\alpha,P}(t)
          +2t^2\Re\left(ik e^{2ikR}\int_{\mathbb S^2} B_\alpha^2 d\omega\right)+O(R^{-1}).}      \tag{1}
\]

For the proof let $\beta$ denote $\arg W$ modulo $\pi$ in $(0,\pi)$, minus $\pi/2$, with $W=l+if$ and $l$ a real Helmholtz solution. Off $W=0$ one has distributionally
\[
             \operatorname{div}(\beta J(W))
                   =E(W)-(\pi/2)|l|\,\sigma_f .
\]
In fact near $f=0$, $l\ne0$, use $\arctan(f/l)-(\pi/2)\operatorname{sgn}(l)\operatorname{sgn}(f)$. The singular derivative follows from
$\operatorname{div}(\operatorname{sgn}(f)J(W))=l\,\sigma_f$ since the vector is $l\nabla |f|-|f|\nabla l$. The formula extends through $W=0$ by a cutoff in $|W|$ from $\epsilon$ to $2\epsilon$, whose gradient contribution is bounded by a constant times the integral of $|\nabla W|^2$ over that shrinking band. This argument never lifts a phase around a vortex.

Integrate up to the wall from inside the fluid. On the parallel cuts the outward normal of the truncated fluid tends to $-\nu_D$. At $q_f l\ne0$ the limiting flux of $\beta J(W)$ is $(\pi/2)|l q_f|$. At every other wall point $J(W)$ tends to zero. Bounded convergence justifies the wall term. The measure $\sigma_f$ has finite mass in a bounded collar uniformly in $\alpha$ by the divergence theorem for $\nabla |f|$ on truncated collars and the bounds on $f,\nabla f$ there. One may use the regularized absolute value, bound its nonnegative volume measure by the boundary and volume terms and exhaust. Equivalently take almost every parallel cut and then a limit. On any sufficiently large sphere $f$ is analytic and not identically zero by its plane leading term, uniformly in $\alpha$. The integrated symmetric difference also extends from almost every to every such radius by cancellation of the cut jumps near the remote nodes. Now
$|g+t h|+|g-t h|-2|g|=2(|t h|-|g|)_+$, giving exactly $C_{\alpha,P}$.

On the large sphere, the symmetric difference of $\beta J$ has a uniform expansion. At fixed $f$ the jump at $f=0$ is constant as $t$ varies and drops out of the symmetric difference since $|u|$ is bounded below and $t h$ uniformly small. Differentiating twice at 0 gives
\[
 2\frac{f^2}{|u|^2}\, h(\nabla h-h\nabla\log|u|).
\]
The integrated Taylor error is $O(R^{-1})$ or smaller since $h,\nabla h=O(R^{-1})$ and higher derivatives here are in the parameter. The log modulus has gradient $O(R^{-1})$. In the radial term $2 f^2/|u|^2=1-\cos(2kR\mu-2\alpha)+O(R^{-1})$, and
$R^2 h h_R=ik(B_\alpha^2 e^{2ikR}-\bar B_\alpha^2 e^{-2ikR})+O(R^{-1})$.
The cosine part integrates to $O(R^{-1})$ by integration by parts in $\mu$. This proves (1). All uses of $\partial_z-ik$ were on the exact total field, with the pure leading plane removed and both spherical branches retained.

## 2. Purity and the additional sheet in a strict match

Write $\langle\cdot\rangle_\alpha$ for normalized angular averaging. For $t\ne0$ the limit
\[
  \lim_{L\to\infty}\frac1L\int_L^{2L}
     e^{-2ikR}\langle e^{-2i\alpha}\mathcal L_{\alpha,P}(t,R)\rangle_\alpha\,dR
        =-\frac{ik t^2}{4}\int_{\mathbb S^2}\overline{b_-}^{\,2}d\omega       \tag{2}
\]
vanishes for every $P$ exactly when the incoming spherical branch vanishes. Indeed polarization of the polynomial squares and approximation on $[-1,1]$ give $(1+\mu)^2 a_-^2=0$ everywhere. This detects the smooth additive correction with the prescribed singular plane held fixed. In the pure experiment even the unweighted angular average of $\mathcal L$ has an ordinary radius limit $\langle C\rangle_\alpha$ because $\langle B_\alpha^2\rangle_\alpha=0$.

For $P=1$ the right slope of $C$ at $0$ is
\[
  C'_{\alpha,1}(0+)=\pi\int_{\partial D}|\nu_z|q_f^2+
                       \pi\int_{G_D\cap\{u=0\}} |h|\,d\sigma_f .        \tag{3}
\]
This follows by dominated convergence, with a fixed bounded support for the second term at small $t$. At an internal regular common wall the second term charges $2\pi|\nu_z|q_f^2\,dS$ because $h=\nu_z q_f$ at that wall. The conclusion as a lower bound holds on the entire smooth wall, since the omitted points $q_f=0$ contribute zero to this density. For an actual equal-field pair the **same** harmonic signal (2) occurs on the two exteriors. By (1) or by applying the cut calculation directly on $\Omega$,
\[
 C_{\alpha,1}^A(t)-C_{\alpha,1}^B(t)=
 \pi |t|\sum_{D=A,B}\int_{\partial D}|\nu_z|q_f^2+
 \pi \int_{\Omega} (|t h|-|g|)_+\,d\sigma_f.                            \tag{4}
\]
Here $q_f$ is taken at the corresponding wall. In particular the ordinary pure limits of the angular averages differ by at least
$(\pi/2)|t|\sum_D\int_{\partial D}|\nu_z|\,|q_D|^2>0$ for $t\ne0$. No zero of a pressure or singularity of a nodal set has been divided out. The strict inequality follows by Cauchy uniqueness on an open wall patch with $\nu_z\ne0$.

These formulas resolve an absolute-value wall contribution in addition to the signed pressure force. They do not give a contradiction. The full frequency test (2) and the positive terms in (4) occupy different coefficients. The shell identity itself holds for mixed matches including the smooth-correction mechanism of R998. One cannot assign the radius-independent part of (1) to the measured far amplitudes by dropping the finite-radius contribution.
