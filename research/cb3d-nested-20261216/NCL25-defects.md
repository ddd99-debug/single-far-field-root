# NCL25. Both the low and high radial transmission defects at an actual cut

Use NCL25-faces and NCL25-positive. Take any fixed $m$, $T=L/m$, $Q=2\pi/T$. Fix $R_A<r<R_B$ and denote by $I(r)$ the union of the vertical intervals in the material of $B$ at this radius. These are true open shell intervals. Write $z_j(r)$ for all their endpoints and $\epsilon_j=+1$ at an upper endpoint and $-1$ at a lower endpoint. Use ordinary $r$ for which the endpoints are transverse, $\nu_\rho q_B\ne0$, and the $z_j$ are pairwise distinct modulo $T$.

Such radii omit at most a locally finite set. In fact the positive-radius outer meridian is a connected embedded analytic curve by the local nodal proof of N106, since $u$ is analytic throughout a neighborhood of the wall by strict inclusion. A height or radius constant on an arc is impossible by connected analytic continuation and the compact closed three-dimensional wall. The pressure has isolated zeros by analytic boundary uniqueness, and a nonzero vertical translation of the meridian cannot share an arc with it by N106. On each compact radial range under consideration the finitely many relevant translates and the isolated critical and pressure zeros therefore omit at most finitely many radii. Every selected section is nonempty since the connected outer material ranges from below $R_A$ to $R_B$.

Set $\xi_n=\beta+nQ$, $-k<\beta<k$, and
\[
 H_n(r,\beta)=\sqrt r\int_{I(r)} e^{-i\xi_n z}Y(r,z)\,dz ,
 \qquad H_n^{\rm ext}=F_n-H_n .
\]
The prime below differentiates $r$ and includes the motion of all endpoints. These quantities are the Fourier coefficients of the quadratic data formed by retaining the shell intervals and their complement, respectively. They are unaffected by the branch of any polar primitive. The cubic data after differentiating across $z$ have additional jumps. Specifically,
\[
 \sqrt r\int_{I(r)}e^{-i\xi_n z}(\partial_z-i\beta)Y\,dz
    =inQ H_n+\sqrt r\sum_j\epsilon_j e^{-i\xi_n z_j}Y_j,              \tag{9}
\]
where $Y_j=\nu_\rho q_B$ on the true outer wall. Neither side's jump can be suppressed separately.

## Every open propagating band requires compensation

Write $J=J_\beta$ of (4), and $D_0(H)=J H_0'-J'H_0$. For the compact interval trace,
\[
             D_0(H)(r,\beta)\ne0
\]
except on a discrete set of $\beta\in(-k,k)$. For a pure match,
$D_0(H^{\rm ext})=-D_0(H)$ pointwise. In particular their squared norms on any nonempty open interval compactly contained in $(-k,k)$ are equal and strictly positive. These assertions have no uniform positive lower bound over varying geometries here.

In fact $H_0$ and $H_0'$ at fixed ordinary $r$ are entire functions of $\beta$ by compactness, with $H_0$ nonzero as a function since $Y_j\ne0$. If the equality $D_0(H)=0$ held on any real interval, it would hold for the full open band by real analyticity. But $H_0'/H_0$ is meromorphic near $k$ and $J'/J$ is not. To see the latter put $a=\sqrt{k^2-\beta^2}$ and scale $s=ar$ in (3) on the zeroth mode. The normalized outgoing solution is a fixed solution of
$v''+(1-3/(4s^2))v=0$ evaluated at $s=ar$. The regular real solution is
$R(s)=s^{3/2}(1-s^2/8+O(s^4))$, with convergent series from the recurrence $c_\ell=-c_{\ell-1}/[4\ell(\ell+1)]$ in powers of $s^2$. Reduction of order gives
\[
  R(s)\int^s R(y)^{-2}dy
   =-\tfrac12 s^{-1/2}+\tfrac14 s^{3/2}\log s+O(s^{3/2})
\]
with differentiable expansion. This solution occurs with a nonzero coefficient because the outgoing Wronskian is nonzero. It follows that
\[
           J'/J=-1/(2r)-a^2r\log(ar)+O_r(a^2)
                         \quad(\beta\uparrow k).
\]
A bounded meromorphic function along this radius would be removable there, contradicting the nonzero logarithmic term. This proves the claim. The equality of the two opposite residuals uses exactly the pure condition (4). A smooth added illumination instead leaves the additional term $-2ia c_-$ in their sum, nonzero on the active belt of R998.

## High orders have a strict mean-square cost as well

For $n\ne0$ put $D_n(H)=H_n'+M(\xi_n^2-k^2)H_n$ with the true radial symbol at $r$ from NCL25-positive. At each ordinary radius and each $\beta$,
\[
 \lim_{N\to\infty}\frac1N\sum_{n=1}^N |D_n(H)|^2
          =r\sum_j\left|\frac{\nu_\rho q_B}{\nu_z}\right|_j^2>0 .
                                                                  \tag{10}
\]
The same holds for the exterior residuals. In fact they are exactly opposite on every nonzero mode of the full lattice both for pure and smooth mixed experiments.

Indeed two integrations by parts on the intervals give
\[
 H_n=-\frac{\sqrt r}{i\xi_n}\sum_j\epsilon_j
          e^{-i\xi_n z_j}Y_j+O_r(|\xi_n|^{-2}).
\]
The endpoint derivative in $H_n'$ contributes
$\sqrt r\sum_j\epsilon_j z_j'e^{-i\xi_n z_j}Y_j$ with residual
$O_r(|\xi_n|^{-1})$ by one integration by parts in the remaining integrals. The symbol bounds (6) give $M(\xi_n^2-k^2)=|\xi_n|+O_r(|\xi_n|^{-1})$. Hence
\[
 D_n(H)=\sqrt r\sum_j\epsilon_j e^{-i\xi_n z_j}Y_j
             (z_j'+i\operatorname{sgn}\xi_n)+O_r(|\xi_n|^{-1}).
\]
Distinct residues modulo $T$ remove every cross term in the Cesàro limit. Finally $z_j'=-\nu_\rho/\nu_z$ so $1+|z_j'|^2=1/|\nu_z|^2$. This proves (10). At exceptional coincidences the phase groups must be combined before squaring. No inference at a radial tangency is made by substitution.

Consequently either side alone violates the radial homogeneous law at infinitely many high modes, as well as on every open propagating band. In the complete field the two defects cancel identically, at high modes for both illumination classes and on the propagating band only for the pure case. The positive transfer has no proved mechanism for separating the supported pieces when this exact cancellation occurs.
