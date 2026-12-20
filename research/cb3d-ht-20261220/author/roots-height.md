# What obstructs escape arbitrarily far in the forward direction for a true half-turn match?

## 1. A cost on every matched radius

Use the complete problem and normalization in [polar.md](polar.md). Write $O=A\cup B$, $Q=B\setminus\bar A$, $L=\max_{\bar O}|x|$, $W=\max|a-b|$ and $H=\max_{\bar O}(|x|-x_3)$ in dimensionless lengths. Assume actual equality of the two far fields for the coefficient-one plane $e^{iz}$. Use the actual $w=U_A|_Q$ and its reflected copy, both zero extended, and put
\[
  w^\#=w+w\circ\mathscr R,\qquad N=\int_Q |x|\,|w(x)|^2\,dx .
\]
Here $\mathscr R$ denotes the half-turn. The following estimate does not require a near-minimal width, a positive angular radius of the tip or any bound on wall slopes:
\[
                             L^{3/2}\le C W N .                     \tag{H1}
\]
In particular when $0<\epsilon=1-\pi^2/W^2\le\epsilon_*$ as in (P2), let $H_-$ denote the maximum radius on the *backward* hemisphere. Then
\[
                      L\le C\epsilon^{2/3} H_-^2
                              \le C\epsilon^{2/3} H^2 .             \tag{H2}
\]
The height in this statement is the actual height of the material, not the radius of an auxiliary data sphere. For example, combining with (228) in [aperture.md](aperture.md) if established gives $\log H_-\ge\frac12\epsilon^{-\gamma}-C$ for small $\epsilon$. Forward spikes outside that backward scale cannot by themselves pay for the radius required by (228). We use no part of (228) in the proof of (H1) or (H2).

## 2. The exact radial test

Let $Z$ be the true common exterior total extended by zero in $O$, and $\beta=(\Delta+1)Z$. We use
\[
 e^{iz}-Z(x)=\int\frac{e^{i|x-y|}}{4\pi|x-y|}\,d\beta(y),
 \qquad
 \int\varphi\,d|\beta|\le C\int |w^\#|[(\Delta+1)\varphi]_+
                                                       \quad(\varphi\ge0).
                                                                  \tag{H3}
\]
These are the true pressure representation and the positive-part test in (230). The first follows by the outgoing fundamental solution, and uniqueness of an entire outgoing homogeneous remainder. The open-face sources are the conormals of $w$ and its copy at their upper endpoints with the direction from the room to the common fluid. For each real or imaginary part the zero extension of its absolute value satisfies the positive-part distributional inequality for Helmholtz in the open room by convex regularization. The boundary term is the absolute conormal. Dropping the lower face and adding the two rooms gives the second bound. The actual fields are smooth up to the respective complete original walls at fixed geometry, so edge tube terms tend to zero. This proof uses matching to control the source density by a function supported on **only one radial interval of length at most $W$** in almost every direction.

Take a direction $\omega$ of maximum radius $L$ and $\chi\ge0$ smooth with compact support in $(1/2,3/4)$ and integral one. At $r\omega$ in this interval $Z=0$. Multiply the representation by $e^{-ir\omega_3}$ and average with $\chi(r/L)dr/L$. We obtain the exact equality
\[
       1=\int \Phi(y)\,d\beta(y),\qquad
 \Phi(y)=\int\chi(r/L)
      \frac{\exp(i|r\omega-y|-ir\omega_3)}{4\pi|r\omega-y|}\frac{dr}{L}.
                                                                  \tag{H4}
\]
Fubini at each fixed wall is legitimate since the segment lies in the open material. The unit right side in the demodulated trace comes from the prescribed plane. This argument has not analytically continued the original wave through an unknown wall.

Choose a smooth radial cutoff $\vartheta(D)$ vanishing at $D\le1$ and equal to one at $D\ge2$. Write $\Phi=\Phi_0+\Phi_1$ with this cutoff inserted in $\Phi_0$ at $D=|r\omega-y|$. We may suppose $L\ge\pi$ by the strict radial inequality (P3)–(P4). For $x=r\omega$ the local estimate
\[
   \int_{|x-y|\le2} |x-y|^{-1}d|\beta|(y)
                   \le C\|w^\#\|_{L^2(B(x,4))}
\]
follows from (H3) by a fixed cutoff and regularization $(|x-y|^2+\delta^2)^{-1/2}$ whose Laplacian is nonpositive. For $L\ge20$ integrate this estimate in $r$ and use Cauchy–Schwarz. Every ball is in $|y|\ge cL$, and each $y$ occurs in balls for a set of $r$ of length at most eight. Thus
\[
                    \left|\int \Phi_1\,d\beta\right|
                               \le C\sqrt N/L.                     \tag{H5}
\]
For $\pi\le L\le20$ the same bound follows instead by averaging the positive-part estimate **before** Cauchy–Schwarz. The resulting kernel is bounded by $C(1+|\log p_y|)$ near the segment with $p_y$ the distance to the whole line, and is bounded away from it. Its squared integral against $|y|^{-1}dy$ on $|y|\le20$ is bounded in polar coordinates by integrability of radial and angular logarithms. No lower bound on the inradius is needed.

## 3. The oscillatory kernel

Set $p_y=|y-(\omega\cdot y)\omega|$ and $\rho=(1+p_y^2)^{1/2}$. We claim on $|y|\le L$ that
\[
 |\Phi_0(y)|\le
 \frac{C}{L}
      \min\left(1+\log(1+L/\rho),\frac{\sqrt L}{\rho}\right)
      \le C B(y),\qquad
 B(y)=\frac1L\left[\frac{\sqrt L}{\rho}
                        (1+\log(1+L/\rho))\right]^{1/2}.            \tag{H6}
\]
The amplitude bound follows by integration of the absolute kernel on $D\ge1$. For $p_y\ge1$ use a smooth dyadic partition in $D$, with $D\asymp d_0$ on a piece. The amplitude without the $1/L$ factor has supremum plus variation in $r$ at most $C/d_0$. Indeed $D$ is monotone on the two sides of $r=\omega\cdot y$, and the two other cutoffs also have bounded variation. The second derivative of the phase is
\[
                  \partial_r^2(D-r\omega_3)=p_y^2/D^3 .
\]
On each of at most two intervals for this piece it is bounded below by $c p_y^2/d_0^3$. For a phase with second derivative $\ge\lambda>0$ discard $|\phi'|\le\sqrt\lambda$, an interval of length at most $2/\sqrt\lambda$, then integrate by parts on the two remaining monotone portions. This bounds the oscillatory integral by $C/\sqrt\lambda$ times the amplitude supremum plus variation. The resulting bound $C\sqrt{d_0}/p_y$ sums geometrically to $C\sqrt L/p_y$. For $p_y<1$ use $1+\log(1+L)\le C\sqrt L$ in the first bound. This proves (H6) uniformly even for $\omega=e_3$ or arbitrarily close to this direction.

The smooth function $B$ satisfies $|\nabla B|+|\Delta B|\le C B$ since $\rho\ge1$ has bounded first and second derivatives and the logarithmic factor has bounded relative derivatives. Use a nonnegative smooth cutoff equal to one near $\bar O$ to test (H3) with $B$. We get
\[
       \left|\int\Phi_0\,d\beta\right|
          \le C\sqrt N\left(\int_{Q\cup\mathscr R Q} B(y)^2
                                            |y|^{-1}dy\right)^{1/2}.
                                                                  \tag{H7}
\]
For $y=s\eta$ and $\sigma=|\omega\times\eta|>0$, the integral along one ray has integrand
\[
             s B(s\eta)^2
              = L^{-3/2}\frac{s}{\sqrt{1+s^2\sigma^2}}
                         [1+\log(1+L/\sqrt{1+s^2\sigma^2})].
\]
There is a logarithmic loss here for small $s$. To avoid it completely use in (H6) the smaller smooth majorant
\[
 B_*(y)=\frac1L
     \left[\frac{\sqrt L}{\rho}\,
       \left(1+\log\left(1+\frac{4(1+|y|^2)^{1/2}}{\rho}\right)\right)
                                                        \right]^{1/2}.
\]
It still dominates $|\Phi_0|$ up to a numerical constant. Indeed if $|y|\le L/4$ then $D\ge L/4$ throughout, so the absolute estimate improves to $C/L$. Otherwise $4(1+|y|^2)^{1/2}\ge L$. It satisfies the same derivative bounds. Now
\[
                  s B_*(s\eta)^2
       \le C L^{-3/2}\sigma^{-1}[1+\log(1+4/\sigma)] .
\]
This angular weight is integrable on the unit sphere. As the total occupied radial interval on each direction has length at most $W$, (H7) with $B_*$ gives $C\sqrt{NW}\,L^{-3/4}$. Together with (H4), (H5) and $W>\pi$, this proves (H1).

Finally (P2), including the two fixed fractions and comparability, gives
\[
           N\le C\int_{O\cap\{\omega_3<0,\ \sin\theta\le C\sqrt\epsilon\}}
                    (1-\omega_3+(1+r)^{-2})\,dx
                       \le C\epsilon H_-^3 .
\]
Apply (H1) with $W\le4$ to obtain (H2). The estimate does not exclude all forward escape, and the use of (P2) in this last consequence cannot be made at unrestricted $W$.
