# NHC. Holomorphic tests with the two real radiation coefficients retained

Research note for the fixed-pure strict axial problem, with no assertion of uniqueness. The primitive and far conventions are those of N78. Work on $\rho>0$ with meridian area $d\rho\,dz$. All angular amplitudes come from physical smooth three-dimensional fields. Let $p=e^{ikz}$, $U$ be the total field, $w=\bar p U$, and
\[
 C_\rho=\rho(w_z+2ik w),\qquad C_z=-\rho w_\rho.
\]
Normalize $C=0$ on the lower free axis. The upper free axis has $C=P$ with $P=F(d)/(2\pi)$ for the pure input in the N78 convention. Both axes refer to the branches reached on a remote semicircle. A toroidal exterior can require a cut with a finite endpoint on the axis. It is never assumed that $P=0$.

## 1. Two scalar coordinates with the same complete wall value

Use
\[
 H_\pm=C\pm i\rho w,\qquad D_\pm=\partial_\rho\pm i\partial_z,\qquad h=(2\rho)^{-1}.
\]
These are the two linear combinations of $C$ and $\rho\bar p^2 (pU)$ with variable coefficient. Direct differentiation gives
\[
 D_\pm H_\pm=(k\pm h)(H_+-H_-).
\]
On either true wall $H_\pm=C$, $\partial_\nu H_\pm=\pm i\rho \bar p q$, and $\partial_\tau H_\pm=\rho\bar p q$ with material normal and $\tau=(\nu_z,-\nu_\rho)$. This remains valid at pressure zeros and all turns.

Take a holomorphic function $f$ on a neighborhood of the reached arguments and put
\[
 A=\tfrac12(f(H_+)+f(H_-)),\qquad B=\tfrac1{2i}(f(H_+)-f(H_-)),
\quad
 \mathcal R_f=(B_\rho-B/\rho+A_z,\ B_z+2ikB-A_\rho).
\]
Here $A,B$ within formulas are scalar functions, independent of the names of the obstacles. The exact wall traces are
\[
 B=0,\quad \partial_\nu B=\rho\bar p q f'(C),\quad
 A=f(C),\quad \partial_\nu A=0.
\]
In particular $V_f=p B/\rho$ vanishes on the whole wall with normal derivative $f'(C)q$. On an axis the smooth parity of $C,w$ gives $B=O(\rho)$ with $B/\rho$ smooth even. These statements follow also at a pole by smooth one-sided even extensions in graph coordinates.

When $f$ is holomorphic on the segments $H_t=C+i t\rho w$ for $-1\le t\le1$, define
\[
 N=\tfrac12\int_{-1}^1 f''(H_t)\,dt,\qquad
 M=\tfrac12\int_{-1}^1 t f''(H_t)\,dt.
\]
There is the exact formula
\[
 \mathcal R_f=2\rho^2w^2\bigl(i(kN+hM),\ kM+hN\bigr).                    \tag{1}
\]
Indeed $B=\rho w\int_{-1}^1 f'(H_t)dt/2$. The half-difference of $f'(H_\pm)$ is $i\rho w N$ and its half-sum minus the segment mean is $i\rho w M$ by integration by parts. Insert these expressions into the sum and difference of the two $D_\pm$ equations after applying $f$. This proves (1) without division by $w$. In particular affine $f$ gives $\mathcal R_f=0$.

For every regular $X$ satisfying $\Delta_2 X+X_\rho/\rho-2ikX_z=0$,
\[
 \operatorname{div}\{X(A_z,-A_\rho)+B\nabla X\}
       =\mathcal R_f\cdot\nabla X.                                     \tag{2}
\]
This follows by the product rule. Also
\[
  (\Delta_{\rm ax}+k^2)V_f=(p/\rho)\operatorname{div}\mathcal R_f.
\]
On a matched shell we can use $X=p\phi$ for **every** axial shell Dirichlet mode $\phi$. In particular $X=\bar w$ is admissible. The wall flux in (2) is zero since both $X$ and $B$ vanish there. The axis flux is zero since $A_z=0$ there and $B=0$. It follows that the integral of (1) paired with $\nabla(p\phi)$ over the shell is zero if uncut. If cut, the exact right side is the sum over both cut faces of
\[
 \int \big\{X(A_z,-A_\rho)+B\nabla X\big\}\cdot n_{\rm face}\,d\ell.
\]
One can suppress these faces if $f$ is periodic for the actual period. None of the following end extractions depends on such periodicity.

## 2. A nonlinear Dirichlet family

For $\lambda$ sufficiently far below the image of $H_t$, use one branch $f(\xi)=\log(\xi-\lambda)$ and set $g=B$. Such a half-plane exists on the prescribed cut exterior: $C=ik\rho^2+O(1)$, $w=1+O(1/r)$ near infinity and there is a bounded choice of $C$ on compact portions of the slit surface. This holds also in the smooth mixed countertest of N78. Thus
\[
 e^{2ig}=\frac{H_+-\lambda}{H_--\lambda},\qquad
 g|_\Gamma=0,\qquad
 \partial_\nu(p g/\rho)|_\Gamma=\frac{q}{C-\lambda}.
\]
The same branch is used at both endpoints. The equations are
\[
 \begin{split}
 A_\rho-g_z&=ik\sin(2g)+h(1-\cos(2g)),\\
 A_z+g_\rho&=-ik(1-\cos(2g))+h\sin(2g).
 \end{split}
\]
Consequently
\[
 \Delta_2g+\partial_z\{ik\sin(2g)+h(1-\cos(2g))\}
 +\partial_\rho\{ik(1-\cos(2g))-h\sin(2g)\}=0.                          \tag{3}
\]
This is exact. Its linearization becomes the physical demodulated equation after $g=\rho v$. At each finite $\lambda$ this is a nonlinear solution, with no claim that $p g/\rho$ solves homogeneous Helmholtz. At bounded $\rho$ its lower and upper limits are respectively
\[
 g_\lambda^0(\rho),\quad g_{\lambda-P}^0(\rho),\qquad
 g_b^0=\frac1{2i}\log\frac{i(k\rho^2+\rho)-b}{i(k\rho^2-\rho)-b},
\]
where the logarithm is the difference of the chosen logarithms. This follows from N78 and regularity on the axis. On a fixed interior angular subinterval, the two side radiation coefficients can be recovered from
\[
 ik\rho^2(g-g_\lambda^0)/\rho=w-1+O(r^{-2})
\]
by expanding the logarithms as $\rho\to\infty$. Indeed $g/\rho=w/(C-\lambda)+O(\rho^{-4})$ there.

## 3. Critical growth of a holomorphic test detects the two radiation signs separately

Let $D$ be either physical body. For real $t\ne0$ choose a common $\gamma>0$ so large that $\operatorname{Re}(\gamma-i H_v/k)>1$ for all $-1\le v\le1$ on the chosen slit exterior. Use positive-real-part branches in
\[
 f_t(\xi)=(\gamma-i\xi/k)^{1/4}\exp\bigl(it\sqrt{\gamma-i\xi/k}\bigr).
\]
Write $A,B,\mathcal R$ for its transforms. For a housing semicircle of radius $R$ define
\[
 \mathcal I_D(t,R)=\int_{G_D^{\rm mer}\cap\{r<R\}}\mathcal R\cdot\nabla\bar w\,d\rho\,dz
 -\int_{\text{cut faces}}\{\bar w(A_z,-A_\rho)+B\nabla\bar w\}\cdot n_{\rm face}\,d\ell .
\]
Only radii above the body and the entire fixed cut are used. All integrals at a finite radius are ordinary. By (2),
\[
 \mathcal I_D(t,R)=\int_{\text{south to north arc}}\{\bar w\,dA+B\partial_r\bar w\,d\ell\}.       \tag{4}
\]
The measure in the second term is unsigned arclength. Thus the two slit integrals affect only a constant in $R$. At an exact match the two expressions coincide for all sufficiently large $R$ with compatible markings near infinity.

As in N78 allow for the countertest a smooth additional angular incidence. On $r=R$ use $\theta$ from the north pole, $\mu=\cos\theta$,
\[
 w=1+\frac1R\sum_{\sigma=\pm1}e^{ikR(\sigma-\mu)}
       \bigl(a_\sigma(\mu)+O(R^{-1})\bigr).
\]
The symbol and angular controls are those in N78. In the pure case $a_+=F/(4\pi)$ and $a_-=0$. Write
\[
 L=\sqrt{t^2+k^2},\quad \epsilon=\operatorname{sign}t,\quad
 \mu_*=\epsilon k/L,\quad s_*=|t|/L,\quad \beta=t/(2k),\quad
 D_\sigma(t)=t\mu_*\cos\beta+k(\sigma-\mu_*)\sin\beta.
\]
Then
\[
 \begin{split}
 \mathcal I_D(t,R)
  &= f_t(P)-f_t(0)\\
  &\quad-i e^{-i\epsilon\pi/4}\sqrt{2\pi s_*/L}
  \sum_{\sigma=\pm1}D_\sigma(t)\overline{a_\sigma(\mu_*)}
             e^{iR(\epsilon L-\sigma k)}+o(1).                           \tag{5}
 \end{split}
\]
For smooth additions $P$ is the actual period of the combined illumination, as specified by the two ends in N78.

To prove (5), remove $\int dA=f_t(P)-f_t(0)$ in (4). Uniformly on the arc with $\rho=R\sin\theta\ge1$,
\[
 \begin{split}
 H_\pm&=i(k\rho^2\pm\rho)+O(1),\\
 B&=\sqrt\rho e^{it\rho}\sin\beta+O_t(\rho^{-1/2}),\\
 \partial_\ell A&=-it\mu\sqrt\rho e^{it\rho}\cos\beta+O_t(\rho^{-1/2}),
 \end{split}
\]
where $\partial_\ell$ follows the south-to-north orientation. Indeed $C-ik\rho^2=O(1)$ by N78. Its first physical derivatives are bounded by the derivative equations, using $\rho\le R$ and $\nabla(w-1)=O(R^{-1})$. The same bounds hold for $\rho(w-1)$. Hence the square roots equal $\rho\pm 1/(2k)+O(1/\rho)$ with tangential derivatives $-\mu+O(1/\rho)$, which proves the displays. All needed quantities are bounded where $\rho\le1$. Those two small end pieces have bounded arclength and now contribute $O_t(1/R)$.

In the remaining integral use $\partial_r\bar w=\sum_\sigma -ik(\sigma-\mu)e^{-ikR(\sigma-\mu)}\bar a_\sigma/R+O(R^{-2})$. The integrated absolute errors are $O_t(R^{-1/2})$, since $\int_0^\pi(\sin\theta)^{-1/2}d\theta$ is finite. Restoring the small end pieces in the leading expression gives
\[
 -i\sqrt R\sum_\sigma\int_0^\pi
 \sqrt{\sin\theta}\,\overline{a_\sigma(\mu)}
 [t\mu\cos\beta+k(\sigma-\mu)\sin\beta]
  e^{iR(t\sin\theta+k\cos\theta-\sigma k)}\,d\theta.                       \tag{6}
\]
The common phase has one interior stationary point $(\sin\theta,\cos\theta)=(s_*,\mu_*)$ with value $\epsilon L$ before subtracting $\sigma k$ and second derivative $-\epsilon L$. The endpoint amplitudes have integrable derivative, so one integration by parts away from the stationary point gives $O_t(1/R)$ before the prefactor. Near the stationary point $\theta_*$ the exact phase is $\epsilon L\cos(\theta-\theta_*)$ before the constant. The change $v=2\sin((\theta-\theta_*)/2)$ reduces it to $\epsilon L(1-v^2/2)$. Subtract the amplitude at zero times a smooth cutoff equal to one there. The difference is $v$ times a smooth function, giving $O_t(1/R)$ by integration by parts. The cutoff Gaussian integral contributes $e^{-i\epsilon\pi/4}\sqrt{2\pi/(RL)}$ up to $O_t(1/R)$, by adding a positive real Gaussian damping and bounding the removed tails by one integration by parts. This yields (5).

The two nonzero frequencies in (5) are different. Multiply by the exponential of the negative desired frequency times $iR$ and take the mean in $R$ from any fixed housing radius to $T\to\infty$. Only the corresponding coefficient remains. For each sign the factor $D_\sigma$ is analytic on each half of the $t$-axis and does not vanish identically there, for example at $t=\pm\pi k$ its term with the sine is nonzero. The two angular hemispheres are therefore both recovered away from discrete exceptions, which are filled by continuity along with the poles and equator. In particular the incoming frequency means vanish for every $t\ne0$ precisely in the absence of any added smooth angular incidence. A correction supported away from both poles need not change the two fixed axial limits in Section 2 but cannot disappear from these means.

## 4. Why the calculation has not separated the two actual walls

For a homogeneous solution $X=p\phi$ the general divergence identity (2) pairs the whole nonlinear source with $X$. In a shell with two honest zeros it cancels between the banks, with the cuts retained. For $\phi=\bar U$ the end data determine the frequency means and both bodies see the very same end. The factor $D_-$ is not the obstruction: it can detect every smooth extra incoming part. The missing implication would force some nonzero incoming coefficient from the simultaneous existence of two compressions of (2) to zero-wall data, or otherwise rule out their coexistence. The integral density in (1) paired with $\nabla\bar w$ is complex, and the frequency extraction in (5) has no demonstrated monotonicity under removing the bounded shell. The calculation neither rules out a genuine pure pair nor constructs one.

## 5. The positive end norm and a sign obstruction for finite probe families

Let $M_\sigma(t)$ be the coefficient recovered at frequency $\epsilon L-\sigma k$ in (5). Changing variables on the two half-axes by $\mu_*=\epsilon k/L$ gives
\[
 \int_{-1}^1 |a_\sigma(\mu)|^2 d\mu
  =\frac{k}{2\pi}
   \int_{\mathbb R}\frac{|M_\sigma(t)|^2}{L |D_\sigma(t)|^2}\,dt .
\]
Indeed $|d\mu_*/dt|=k|t|/L^3$ and the squared prefactor in (5) is $2\pi|t|/L^2$. This proves integrability despite the denominator, interpreting the expression almost everywhere. For the prescribed pure wave the two integrals on the right before multiplying by $k/(2\pi)$ have values $0$ for the incoming sign and $2\pi\operatorname{Im}P/k^2$ for the outgoing sign. To see the normalization, integrate the imaginary flux of the total in the exterior. The plane self term integrates to zero. The scattered field contributes $k\int_{\mathbb S^2}|a_+|^2$. The mixed term is the imaginary part of the enclosing-sphere integral of $\bar p\partial_r u^s-u^s\partial_r\bar p$, equal to $-4\pi\operatorname{Im} a_+(d)$ by the outgoing representation. The physical wall contributes zero. Now $P=2a_+(d)$ and the spherical integral has factor $2\pi$ from azimuth. The outgoing value is strictly positive by nontransparency. Any nonzero smooth additional incident density produces a positive incoming integral.

Even on one true pure exterior, consider distinct positive $t_j$ with $D_+(t_j)a_+(\mu_j)\ne0$, freely available in an open interval by analyticity. No nonzero real linear combination of the real and imaginary parts of the corresponding finitely many $\mathcal I_D(t_j,R)$ can be eventually monotone, even after adding a term with a finite limit. Such a quantity would be bounded and converge. Its means against every nonzero frequency would vanish. Yet each distinct positive frequency $\sqrt{t_j^2+k^2}-k$ determines the two real coefficients of that probe by (5). Thus these combinations of the source densities cannot have a consistent sign over all large radial annuli. The quadratic positive norm above loses any contribution from a fixed bounded region, since such a term has zero means at every nonzero frequency. This is the remaining limitation of this end calculation.
