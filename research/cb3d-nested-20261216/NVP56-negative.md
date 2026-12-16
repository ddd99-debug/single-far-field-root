# NVP56-3. The same six-test detector has a strict negative slope at every physical zero wall

Keep the notation of NVP56-2. Define
\[
 \begin{split}
 a_\alpha&=\Im(e^{-i\alpha}v),\qquad
 b_\alpha=\Im(e^{-i\alpha}Tv),\qquad c_\alpha=\Im(e^{-i\alpha}T^2v),\\
 K(a,b,c)&=2|a|+|a+c|-|a-c|-2|c|-|a+b|-|a-b| .
 \end{split}
\]
For real $a,b,c$ the triangle inequality gives
\[
 K(a,b,c)\le -2(|b|-|a|)_+\le 0 .
\]
For each genuine smooth zero wall $\Gamma_D$ put
\[
 W_D=-\pi\int_{\Gamma_D}
       \left\langle|q_f| K(a_\alpha,b_\alpha,c_\alpha)\right\rangle_\alpha\,dS .
\]
Then $W_D>0$. In particular, on a single actual exterior $\mathscr D_D'(0+)\le -W_D<0$, and on a strict match
\[
       \boxed{\mathscr D_A'(0+)-\mathscr D_B'(0+)
                                     \ \le\ -W_A-W_B<0.}             \tag{1}
\]
The cubic coefficients from NVP56-2 are identical on such a pair, and zero for the pure illumination. No comparison of the *slopes* follows by subtracting those cubic coefficients.

Here is the proof of strictness. If $W_D=0$, continuity and the inequality for $K$ give $|b_\alpha|\le |a_\alpha|$ for all $\alpha$ at every point of positive radius with $q\ne0$ (the two angles where $q_f=0$ are included by continuity). For complex numbers this says precisely that $Tv$ lies in the real segment between $-v$ and $v$. In particular $(Tv)/v$ is real when $n_z=\nu_D\cdot d\ne0$ and $q\ne0$.

Use meridian arclength $\ell$, unit tangent $\tau$ and normal $n=\nu_D$. Write $\partial_\ell n=\kappa\tau$, $H=\operatorname{div}_{\Gamma_D} n$, and $q'=\partial_\ell q$. The wall Hessian of the physical field has entries
\[
 U_{nn}=-H q,\qquad D^2U(n,\tau)=q',\qquad D^2U(\tau,\tau)=\kappa q .
\]
The first follows from the full three-dimensional Helmholtz equation, retaining the second principal curvature. The others follow by differentiating $\nabla U=q n$ tangentially. Consequently
\[
 \frac{Tv}{v}=-1-\frac{i}{k}
     \left(\frac{\kappa\tau_z^2}{n_z}-H n_z+2\tau_z q'/q\right)
                           \qquad(n_z q\ne0).
\]
Reality gives, using $n_z'=\kappa\tau_z$,
\[
       \partial_\ell\log(|n_z|\,|q|^2)=H n_z/\tau_z
                               \qquad(n_z q\tau_z\ne0).            \tag{2}
\]
On a compact positive-radius neighborhood where $|n_z|<1/2$ the right-hand side is bounded. There is a positive-radius meridian point with $n_z=0$ approached by $n_z\ne0$. Indeed the top and bottom supports have opposite axial normals and arcs of positive radius realize both signs, including when a support is on the axis. The connected generating arc or loop connects such points off the axis. Choose one side with $n_z\ne0$ near the endpoint of a nonzero interval inside the neighborhood. It contains a point with $q\ne0$ by Cauchy uniqueness. Following its component of $n_z q\ne0$ toward the zero endpoint, either $q$ vanishes first or $n_z$ tends to zero. In both cases the logarithm on the left of (2) tends to $-\infty$ in finite arclength, impossible. Thus $W_D>0$. No hypothesis about the order of vanishing of $n_z$ or of $q$ was used.

Finally NVP56-1 expresses the slope as the linear wall tests on $\partial D$ and the interior common zero part of the nonnegative measures $\sigma_f$. Combining the six polynomials gives the factor $K$ pointwise on both. On the open shell the remaining interior zero term is nonpositive. The two real walls enter the difference with the same sign by (4) of N458, which works for every $P$ by the identical cut argument, or because a regular internal common wall contributes twice its boundary density and points with $\nabla f=0$ give no extra wall density. This proves (1). The strict wall argument applies to mixed fields as well. It is the large-$t$ limit of the **same** detector that separates the physical incoming branches.