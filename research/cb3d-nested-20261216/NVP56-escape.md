# NVP56-5. Complete pure shape tests can concentrate the compact pressure slope while escaping even exponentially weighted far observations

Here the perturbations are tests at the *fixed* experiment, never a path of matched pairs. Let $V[\psi]$ be the outgoing Helmholtz field on $G_A$ with Dirichlet trace $-\psi q_A$ for a smooth real axial scalar $\psi$. These are the normal velocity data obtained by linearizing the zero wall with the prescribed plane left unchanged. Only the linear exterior problems are needed. In particular the forcing has no extra incident component.

Apply the slope formula of NVP56-1 with $V[\psi]$ instead of the differential polynomial probe, taking the difference on a hypothetical matched pair. The proof of the formula uses only smoothness, the Helmholtz equation and $O(R^{-1})$ decay. Thus $L_\Delta(V)$ is given by
\[
 \pi\left\langle\sum_{D=A,B}
   \int_{\Gamma_D}|\Im(e^{-i\alpha}V) q_{D,f}|\,dS+
   \int_{\Omega\cap\{U=0\}}|\Im(e^{-i\alpha}V)|\,d\sigma_f\right\rangle_\alpha .
 \tag{1}
\]
Choose any regular meridian point of $A$ with $\rho_0>0$, $q_A\ne0$. Such a point exists by Cauchy uniqueness. Choose signed arclength $s=0$ there and a smooth axial $\psi_0=s$ in a neighborhood. Define the symmetric derivative
\[
 G_0(V)=\lim_{\lambda\to0}
   \frac{L_\Delta(V[\psi_0]+\lambda V)-L_\Delta(V[\psi_0]-\lambda V)}{2\lambda}.
\]
This is real linear because the symmetric derivative of an absolute value is its sign, with sign 0 at the origin. Dominated convergence uses only the finite measures of N458. On the inner wall the two contributions for $V=V[\psi]$ are exactly
\[
 \frac{\pi}{2}\int_{\Gamma_A}|\psi|\,|q_A|^2\,dS,\qquad
 \frac{\pi}{2}\int_{\Gamma_A}\operatorname{sgn}(\psi_0)\psi\,|q_A|^2\,dS .
 \tag{2}
\]

For every integer $N\ge0$ there are smooth $\psi_\epsilon$ supported on a meridian interval of width $2\epsilon$ about this point such that, with $V_\epsilon=V[\psi_\epsilon]$,
\[
 \begin{split}
 \sup_{\omega\in\mathbb C^3:\ \omega\cdot\omega=1}
    e^{-kR|\Im\omega|}\,|V_\epsilon^\infty(\omega)|&=O_{N,R}(\epsilon^{N+1})
        &&(R>\max_{\bar A}|X|),\\
 \|V_\epsilon\|_{C^m(\Gamma_B)}&=O_{N,m}(\epsilon^{N+1})
        &&(m\ge 0),\\
 L_\Delta(V_\epsilon)&\longrightarrow c_1>0,\qquad
 G_0(V_\epsilon)\longrightarrow c_2\ne0 .
 \end{split}                                                       \tag{3}
\]
In particular a far-continuous linear representation of the polarized signal is impossible even on this genuine prescribed-wave family. The first estimate also controls every fixed number of angular derivatives by complex Cauchy estimates.

For the construction let $\varphi\in C_c^\infty(-1,1)$ be real with moments of degrees 0 through $N$ zero and $\int\operatorname{sgn}(s)\varphi(s)\,ds\ne0$. For example use the $(N+1)$-st derivative of a bump with nonzero $N$-th derivative at zero. Put $\psi_\epsilon(s)=\epsilon^{-1}\varphi(s/\epsilon)$ on the patch and zero elsewhere. Since $U=0$ and $\partial_{\nu_A} U=q_A\ne0$ on a small closed patch, a positive-width exterior collar of a smaller patch has no zeros of $U$ by Taylor expansion in the normal variable. Shrink the support of all speeds inside that smaller patch. Thus the closure of $\Omega\cap\{U=0\}$ and $\Gamma_B$ have a fixed positive distance from the speed supports. The same is true if there are pressure zeros or other sheets elsewhere. In (2) the limits are respectively
\[
  c_1=\pi^2 \rho_0|q_A(0)|^2\int|\varphi|,\qquad
  c_2=\pi^2 \rho_0|q_A(0)|^2\int\operatorname{sgn}(s)\varphi(s)\,ds .
\]
The other terms in (1) and its symmetric derivative tend to zero by the following bounds.

For clarity, use the usual exterior combined-potential representation $V=(D_k-i\eta S_k)\lambda$ with outgoing fundamental solution $e^{ik|X-Y|}/(4\pi|X-Y|)$ and $\eta>0$. The boundary equation is $(\frac12 I+K_k-i\eta S_k)\lambda=-\psi q_A$, with outward material normal. On a smooth compact surface $K_k,S_k$ are of order $-1$ or lower and smooth off the diagonal. Indeed in local coordinates their singular kernels start with homogeneous degree $-1$ in the two difference variables, since the normal in the double layer gains a quadratic zero in the numerator. Taylor expansion in those variables gives successively lower symbol orders. The equation has bounded inverse on each Sobolev space. This follows from Fredholm theory, regularity of a kernel vector by this one-order gain, exterior Dirichlet uniqueness and the interior impedance condition from the two jumps, which forces zero interior Cauchy data by taking imaginary parts. Write $E=K_k-i\eta S_k$. The inverse equals
\[
   2\sum_{j=0}^{J-1}(-2E)^j+(-2E)^J(\tfrac12 I+E)^{-1}
\]
for every $J$. These facts also give the off-diagonal smooth Dirichlet solution kernel all the way up to the wall.

More explicitly $-\psi_\epsilon q_A=O_N(\epsilon^{N+1})$ in $H^{-m_0}(\Gamma_A)$ for a large fixed integer $m_0>N+2$, by Taylor expansion in arclength against tests and Sobolev embedding into $C^{N+1}$. The density has the same bound. Localizing the inverse away from the support, its finite sum is smoothing there and the remainder gains arbitrarily many orders as $J$ increases. Thus away from a fixed neighborhood of the support the density is $O(\epsilon^{N+1})$ in every fixed smooth norm. Split the potentials into a part supported close to the speeds and its complement. The first uses only smooth kernels at all observation points in the separated compact set, the second uses the smooth exterior trace estimates for the two layers. This proves uniform $O(\epsilon^{N+1})$ estimates there including the other zero sets and their limiting points at the wall. In the far coefficient the density pairs with a constant multiple of
$(-ik\omega\cdot\nu_Y-i\eta)e^{-ik\omega\cdot Y}$.
Its $H^{m_0}$ norm is bounded by a polynomial in $|\omega|$ times $\exp(k|\Im\omega|\max_{\bar A}|Y|)$. On the complex unit quadric $|\omega|^2=1+2|\Im\omega|^2$, proving (3).

For any fixed finite list of continuous real linear far tests one can even impose exact zero values in the list. Choose finitely many smooth real speeds whose images span the finite-dimensional range of the list, and subtract a combination with coefficients $O(\epsilon^{N+1})$ by (3). This does not alter the two nonzero limits, by (1) and linearity. Exact vanishing of the full complex far field of any nonzero probe is **not** possible by Rellich uniqueness. Nor is $\psi_\epsilon$ assumed to be a velocity of a true matched path. Statement (3) rules out a quantitative bridge using far continuity of this compact pressure signal. It leaves open an unbounded reconstruction or an exact nonlinear incompatibility.