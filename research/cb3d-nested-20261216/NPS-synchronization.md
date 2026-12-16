# N-PS. Joining the half-period comparisons as positive measures

Research note. This uses the actual weighted axial equation in N38. It does not turn the conductivity solutions themselves into regular solutions at the strip faces. It keeps the entire face contribution and synchronizes it with a single radial variation measure.

## Notation and the real cylindrical chart

Use the physical exterior solution $u=p+s_{\rm out}$, $p=e^{ikz}$, and set $w=u/p$. Initially work in fluid with $\rho>0$. The formulas apply to the shell of an assumed match. All differentials use ordered coordinates $(\rho,z)$ and $*dF=-F_z\,d\rho+F_\rho\,dz$. Choose any real $\beta,t$ and write
\[
 \alpha=k(z-t),\quad s=\sin\alpha,\quad c=\cos\alpha,\quad
 e^{-i\beta}w=L+ig,\quad
 f=\Im(e^{-i(kt+\beta)}u)=sL+c g .
\]
Let
\[
 Z=\rho w_\rho,\quad e^{-i\beta}Z=A+iB,\quad
 X=\rho f_\rho/s=A+B\cot\alpha,\quad
 P=c f-s f_z/k=g-(s^2 L_z+sc g_z)/k.
\]
Thus $B=\rho g_\rho$. The incident plane contributes zero to $X$ and a constant to $P$. On the true walls $f=0$ and
\[
 X=\rho\nu_\rho q_f/s,\qquad P=-s\nu_z q_f/k,
 \qquad q_f=\Im(e^{-i(kt+\beta)}q).
\]
N38 follows by differentiating the axial equation, including the radial weight:
\[
 dP=\frac{B}{\rho}\,d\rho+\frac{s^2*dA+sc*dB}{k\rho}
    =\frac{s^2}{k\rho}*dX,\qquad
 J(X,P)=\frac{s^2}{k\rho}|\nabla X|^2.
\]
In particular $P$ extends smoothly across the faces $s=0$ and is exactly $g$ there. For any $\lambda>0$ the compactified angle
\[
 \mathcal A=\arg(s+i\lambda\rho f_\rho)
\]
satisfies
\[
 d\mathcal A=\frac{\lambda k\rho}{s^2+\lambda^2\rho^2 f_\rho^2}
                       (P_z\,d\rho-P_\rho\,dz).
\]
This differential extends across a face where $f_\rho\ne0$. At a simple radial stationary point of $g$ in the face the index of $\mathcal A$ is $-\operatorname{sgn}g_{\rho\rho}$, by the determinant of the real and imaginary parts. The Hessian of $P$ at this point is $g_{\rho\rho}$ times the identity, by the preceding formulas. No simplicity assumption will be needed below.

## The entire face term

Let $H$ be smooth bounded nondecreasing with finite limits $H_\pm$ at $\pm\infty$, and $D$ any compact smooth test region in the fluid away from the axis. The following distributional identity is valid:
\[
 d\big(H(X)dP\big)
 = H'(X)\frac{s^2}{k\rho}|\nabla X|^2\,d\rho\wedge dz
 -(H_+-H_-)\sum_{j\in\mathbb Z}
   |g_\rho(\rho,t+j\pi/k)|\,d\rho\,\delta_{t+j\pi/k}(dz).          \tag{1}
\]
One may insert any smooth nonnegative weight $a(P)$ multiplying both sides, including replacing $dP$ by $a(P)dP$ on the left. In the face term this weight is $a(g)$. To prove (1), integrate off strips of width $\epsilon$ about the faces and take the limit. The one-sided jump of $H(X)P_\rho$ from below to above is $(H_+-H_-)|g_\rho|$. When $B=0$ the tangential coefficient $P_\rho$ vanishes there and boundedness of $H$ suffices. Dominated convergence applies to the face integrals. The bulk term is nonnegative, hence locally integrable by the same calculation with a compact nonnegative cutoff and monotone exhaustion. This argument also excludes a missing measure on any degenerate stationary subset of a face.

In particular the integral of the nonnegative bulk is the oriented boundary integral plus the face term with positive sign. One may use a real hard boundary in this calculation by taking the one-sided derivatives, with the face intersections transverse to the boundary. For averaging over $t$, exceptional tangencies are negligible by the one-dimensional critical-value theorem. Alternatively integrate first on compact interior domains, then exhaust a collar. If there is a free axis segment, perform this on $\rho>\epsilon$ with the artificial boundary term retained.

## Exact synchronization and a continuous family of shifts

Normalize the average over $t$ to total mass one in an interval of length $\pi/k$. The face measure in (1) now integrates to
\[
 (H_+-H_-)\frac{k}{\pi}|g_\rho|\,d\rho\,dz .
\]
For the unweighted formula take $H'=h$ a nonnegative smooth compactly supported function, $H_-=0$. Introduce a real shift $b$ and write
\[
 R_b^2=(A-b)^2+B^2,\quad
 \phi_b=\arg(A-b+iB),\quad
 F_b=1-|\phi_b|/\pi \quad (-\pi\le\phi_b\le\pi).
\]
Use local arguments only in derivatives, and define the bounded one-form, off $R_b=0$,
\[
 \omega_b=
 \frac{F_b B}{\rho}\,d\rho+
 \frac1{2k\rho}\left[F_b*dA+
 \frac{|B|}{\pi R_b^2}\{(A-b)*dA+B*dB\}\right].                  \tag{2}
\]
The values on $R_b=0$ do not affect averaging in $b$. Then
\[
 \begin{split}
 \pi k\int h(b)\oint_{\partial D}\omega_b\,db
   =\int h(b)\int_D\frac{|B|}{\rho}
       \left(|\nabla\phi_b+k e_z|^2-k^2\right)d\rho\,dz\,db .   \tag{3}
 \end{split}
\]
This holds without excluding any interior zeros of $Y=u_\rho$. In particular for each such $D$, the corresponding identity holds for almost every shift $b$. It holds for every $b$ when $R_b$ is bounded away from zero on $\bar D$. It is not asserted at all exceptional shifts by pointwise substitution.

Indeed for $B\ne0$ use $b=X=A+B\cot\alpha$ as variable at a fixed spatial point. Then $|d\alpha|=|B|\,|db|/R_b^2$, $s^2=B^2/R_b^2$, and the spatial gradient taken with $t$ fixed is
\[
 \nabla X=-\frac{R_b^2}{B}\,(\nabla\phi_b+k e_z).
\]
The positive term of (1) thus averages to $\int h(b)|B||\nabla\phi_b+k e_z|^2db/(\pi k\rho)$. The excluded $B=0$ set has area zero. In fact $B$ is real analytic in the open fluid. If $B$ vanished identically on a patch, $g$ would be independent of $\rho$ on the far exterior, hence constant by the transverse limit $w\to1$. The imaginary equation for $e^{-i\beta}w$ then gives $L_z=0$ and the far end forces $w=1$, impossible at a real hard wall. This argument uses the connected axial exterior and real analytic uniqueness, and works as well with a smooth Herglotz correction decaying at infinity. In a compact interior patch the integrability in $b$ of the formula also follows from
$\int_\mathbb R |B|/((A-b)^2+B^2)\,db=\pi$ for $B\ne0$.

For the boundary term calculate the averages of $1_{\{X>b\}}$, $s^2 1_{\{X>b\}}$, and $sc1_{\{X>b\}}$ on $0<\alpha<\pi$. They are, respectively,
\[
 F_b,\quad F_b/2+\frac{|B|(A-b)}{2\pi R_b^2},\quad
 \frac{B|B|}{2\pi R_b^2}.
\]
These give (2). Fubini and the face calculation prove (3). In case of a free axis cut the current is generally not zero there. For example for $b<0$ as $\rho\to0$ in a regular physical axis collar, $F_b\to1$ and the tangential $dz$ coefficient of $\omega_b$ tends to $\Re(e^{-i\beta}w_{\rho\rho}(0,z))/k$ since $A=\rho^2\Re(e^{-i\beta}w_{\rho\rho}(0,z))+O(\rho^4)$. For $b>0$ that coefficient tends to zero. Thus the axis may not be discarded indiscriminately.

The shift also has a direct field interpretation. The phase $\phi_b+kz$ is the argument of $\rho e^{-i\beta}u_\rho-bp$. This satisfies the same order-one radial equation after dividing by $\rho$, since $p/\rho$ is an exact order-one Helmholtz solution off the axis. It is used only as a test in the physical fluid.
