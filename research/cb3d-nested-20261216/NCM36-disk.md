# NCM36-01. A uniform disk of values at a real double wall

Suppose a matching pair exists. Write $\Omega=B\setminus\bar A$, $G_D=\mathbb R^3\setminus\bar D$, $\Gamma_D=\partial D$, with $\nu_D$ outward from the material. The common exterior total field on $G_A$ is $U$. Let $q_D=\partial_{\nu_D}U$ and $J(v)=\Im(\bar v\nabla v)$. We use the ideas of 53-PH1 and 74-AEP1 from PH36.txt. A bounded winding argument is needed in addition to their identities.

For every compact family of $(\alpha,\beta)\in\mathbb R^3\times\mathbb R^3$ satisfying $\alpha\cdot\beta=0$, $K^2=|\alpha|^2=k^2+|\beta|^2$, put $H=e^{(i\alpha-\beta)\cdot X}$. There is a **common** $r>0$ for which every $0<|\lambda|\le r$ occurs as $U/H$ in the interior of $\Omega$, for every member of the family. In particular all azimuths of the small dephased amplitude occur for the actual incident $H=p$. The auxiliary exponentials here do not replace the incident wave.

Set $f=U/H$, $m=|H|^2$ and
\[
 D_H(\lambda)=\int_\Omega m\left(\tfrac12|\nabla f|^2-|\nabla |f-\lambda||^2\right).
\]
At $\lambda=0$ this equals $\int_\Omega |J(U)|^2/|U|^2>0$. In fact, where $W=f-\lambda\ne0$, put $\varphi=\arg W$ locally and $V=HW$. The equation $\operatorname{div}(m\nabla W)=-2im\alpha\cdot\nabla W$ gives
\[
 m(\tfrac12|\nabla f|^2-|\nabla |W||^2)
 =J(V)\cdot\nabla\varphi-\tfrac14\operatorname{div}(m\nabla |W|^2).
\]
This is valid a.e. also at $\lambda=0$, with the integrand $J(U)\cdot\nabla\varphi$ interpreted as $|J(U)|^2/|U|^2-\alpha\cdot J(U)$. The zero set has volume zero by analyticity. The divergence integrates to zero by Green's formula for $\bar H,U$, and the integral of $\alpha\cdot J(U)$ is zero by testing $\operatorname{div}J(U)=0$ with $\alpha\cdot X$. If the nonnegative integral vanished, $U$ would have constant phase on a ball. A real component after a constant phase rotation would vanish throughout the connected $G_A$, contrary to $U=e^{ikd\cdot X}+O(1/|X|)$ there. Dominated convergence and compactness of the parameter family give convergence of $D_H(\lambda)$ to this same positive number uniformly as $\lambda\to0$.

Now suppose $\lambda\ne0$ is omitted. Extension of $f$ by zero off $\Omega$ gives a continuous map on $\mathbb R^3$. Thus $\arg(f-\lambda)$ has a continuous real lift, with constant values on the two connected walls. Their difference in the order $B-A$ is $2\pi n$. Integrating the identity gives
\[
 D_H(\lambda)=2\pi n\Im\left(-\bar\lambda\int_{\Gamma_A}\bar H q_A\right).
\]
Indeed $J(V)\cdot\nu_D=\Im(-\bar\lambda\bar H q_D)+|\lambda|^2m\alpha\cdot\nu_D$ on each wall. The last term has integral zero and the first has equal integrals on both walls. The integer need not be zero a priori.

To bound this integer choose one fixed path from $\Gamma_A$ to $\Gamma_B$, with two straight normal segments in the collar starting at points where $q_D\ne0$, and a polygonal middle in $\Omega$ with $U\ne0$ at the vertices. Such endpoints exist by Cauchy uniqueness. For connectedness of the shell, any path in $B$ meeting a small closed outer parallel neighborhood of $\bar A$ may have its portion from first to last contact with the neighborhood replaced by a path along its connected outer parallel surface, taking the collar width smaller than the distances of the chosen endpoints to $\bar A$. Interior vertices can be perturbed since the zero set has empty interior. On each compact middle edge the analytic restriction of $U$ has just finitely many zeros of finite order. On each side of a zero $t_0$ of order $\ell$,
\[
 (U/H)'(t)=\ell c_H(t-t_0)^{\ell-1}+O(|t-t_0|^\ell),\qquad |c_H|\ge c_*>0,
\]
uniformly, also one-sided at the simple end zeros by smoothness. In a fixed sufficiently short one-sided interval the real projection along $c_H$ is strictly monotone. A lift of the argument of $f-\lambda$ changes by at most $2\pi$ there since it crosses the dividing imaginary line in this rotated coordinate at most once. The remaining compact subarcs have $|f|$ uniformly bounded below and first derivatives bounded above. The argument variation on those subarcs is uniformly bounded for small $|\lambda|$. Consequently $|n|$ is uniformly bounded. The right side of the last formula now tends uniformly to zero, a contradiction.

The conclusion concerns values in the shell. It gives neither a fixed interior zero of $U$ nor a nonvanishing global phase. A general complex shell mode with two independent real components also passes this test, including modes produced by mixed illuminations. This is not an exclusion of a matching pair.
