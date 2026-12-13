# An order gap for scattering by a smooth sound-soft body with one prescribed plane

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any \(k>0\) and any \(d\in S^2\). Write \(F\) for the scattered FF4, \(I=F F^\#\) for the analytic continuation of its measured intensity to the complex unit quadric \(\mathcal Q\), \(F^\#(z)=\overline{F(\bar z)}\). Put
\[
     \rho(I)=\limsup_{R\to\infty}
       \frac{\log(1+\log^+\max_{\omega\in\mathcal Q,\ |\omega|\le R}
                       |I(\omega)|)}{\log R}.
\]
Then the only possible orders are \(1/2\) for a ball and \(1\) for every other body. In particular, if the order is less than one, the single **complex** column determines the entire body against all the original competitors. This is not a uniqueness assertion for order one. The intensity test alone does not supply position.

Equivalently, if there is any centre at which the degree-\(\ell\) spherical harmonic projections of the centred column satisfy
\[
                \|f_\ell\|_\infty\le C B^\ell/(\ell!)^{1+\eta}
                       \qquad(\ell\ge0)                              \tag{*}
\]
for some \(\eta>0\), the physical body must be a ball centred there.

## Proof

The three underlying results are stated below with their proofs. Their notation is local to each result. We spell out especially the changes of growth order and phase convention. By Result I, the complex angular order of the intensity is at most one, a ball gives exactly \(1/2\), and if the order is less than one there is a real centre \(o\) at which the amplitude after multiplication by \(e^{ik(\omega-d)\cdot o}\) has order less than one. This is exactly the change of origin to \(o\) and normalization of the incident phase to one. In that frame (3) of Result I gives (*) for some \(\eta>0\).

Now take any centre satisfying (*), without knowing the intensity order. Write \(f_\ell\) also for its homogeneous solid extension when evaluating off the sphere. The scattered field in coordinates about that centre, multiplied by positive radius \(t\), is given near real infinity by
\[
   \sum_{\ell\ge0} Z_\ell(kt)t^{-\ell} H_\ell(\omega),\qquad
   H_\ell=\frac{(2\ell-1)!!}{4\pi}\left(\frac{i}{k}\right)^\ell f_\ell .
\]
This follows by equating the highest inverse power in the finite outgoing Hankel formula in Result I with \(Z_\ell(0)=1\) as defined in Result II. The identity of the other coefficients follows by reversing that finite sum. In particular no \(\ell\)-dependent change to a different illumination has taken place. By homogeneity and real polarization (or (A) and the elementary sphere bound of Result II), one has
\[
            \sup_K |H_\ell|\le C_K^{\ell+1}/(\ell!)^\eta
\]
on each compact set of complex spatial arguments, since \((2\ell-1)!!\le 2^\ell\ell!\). The finite \(Z_\ell\) sum gives the bound \(e^{2k|t|}\), so the series converges normally on the entire punctured radial product. It therefore gives the required single-valued Helmholtz continuation in real space with the centre removed. Cutting this wave off near the centre produces equivalent compact smooth sources in arbitrarily small balls there.

In Result II's notation the order \(\gamma\) of the null series is finite since \(\sum_\ell B^\ell R^\ell/(\ell!)^\eta\le C e^{C R^{1/\eta}}\). If \(\gamma>1\), the physical wall must have a real algebraic patch by Result II. Result III then forces the ball by its uniform forbidden-ball theorem or by the point convex support conclusion.

If \(\gamma\le1\), Cauchy on the null series followed by (A) in the included integer growth argument gives \(\|H_\ell\|_\infty\le C_g^{\ell+1}\ell^{-\ell/g}\) for every \(g>1\), by using radius \(\ell^{1/g}\) and allowing \(\ell=0\) separately. Since \((2\ell-1)!!\ge\ell!\), this implies (*) for **each** \(\eta<1\) with \(0<\eta<1\). The angular amplitude then has order at most \(1/2\): evaluating \(f_\ell\) on the complex quadric of norm \(\le R\) costs at most \((C R)^\ell\) times its sphere sup norm by polarization, and summing gives order at most \(1/(1+\eta)\) for every such \(\eta\). The same bound holds for its reflected product. Translation phases cancel there. Result I at the endpoint gives the ball.

In either case the convex support is the centre in (*) since that centre admits sources in arbitrarily small balls and the support is nonempty. For the ball it equals its geometric centre by Result III. That result gives full complex uniqueness of the ball, without any a priori order, symmetry or topology constraint on rivals. This completes the proof.

