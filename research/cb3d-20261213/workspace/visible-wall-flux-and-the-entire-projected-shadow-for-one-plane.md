# Visible boundary flux of one plane in the modified Helmholtz limit

## Statement

Let \(D\subset\mathbb R^3\) be any original sound-soft body. Its bounded material, complete smooth compact one-sided embedded wall \(\Gamma\), and own exterior \(G=\mathbb R^3\setminus\bar D\) are connected. Let \(d\in S^2\), \(\Pi_d\) be orthogonal projection onto \(d^\perp\), and \(K_d=\Pi_d\bar D\). Use unit incident plane \(e^{izd\cdot x}\), outgoing scattered wave and the amplitude \(F_D\) in the normalization \(e^{iz r}/(4\pi r)\). For complex frequency \(z=i\kappa\), \(\kappa>0\), denote its total by \(U_\kappa\) and put
\[
 h_\kappa=e^{\kappa d\cdot x}U_\kappa,\qquad
 j_\kappa(y)=\kappa^{-1}\partial_\nu h_\kappa(y),\quad y\in\Gamma.
\]
The normal points from material into fluid. For surface-almost-every \(y\), and in \(L^1(\Gamma)\),
\[
 j_\kappa(y)\ \longrightarrow\
 2(-d\cdot\nu(y))_+\,
 {\bf1}_{\{(y-\mathbb R_{>0}d)\cap\bar D=\varnothing\}}.               \tag{1}
\]
The density is uniformly bounded for \(\kappa\ge1\). Its projection onto \(d^\perp\) converges in total variation to twice ordinary area restricted to the actual projected material \(K_d\), including any holes in this projection.

Let \(\xi\in d^\perp\) be real, \(a=|\xi|\), and let \(\zeta(z)=\xi+\sqrt{z^2-a^2}\,d\), the square root with positive imaginary part for \({\rm Im}\,z>0\) and asymptotic to \(z\) at infinity. If \(a=0\), use \(\sqrt{z^2}=z\). Then
\[
 \lim_{\kappa\to\infty}
 \frac{F_D(\zeta(i\kappa)/(i\kappa);d,i\kappa)}{i\kappa}
       =2i\int_{K_d}e^{-i\xi\cdot b}\,db .                            \tag{2}
\]
For a fixed real nonforward observation \(\theta\ne d\), set \(v=\theta-d\) and \(H_D(v)=\max_{\bar D}v\cdot x\). Then
\[
 -F_D(\theta;d,i\kappa)
    \sim \kappa |v|\int_\Gamma e^{\kappa v\cdot y}\,dS_y,\qquad
 \lim_{\kappa\to\infty}\kappa^{-1}\log[-F_D(\theta;d,i\kappa)]=H_D(v).
                                                                        \tag{3}
\]
All statements allow arbitrary topology, trapping and nonconvexity. In particular if \(\bar C\subset D\) for two original bodies, (3) also holds with \(-F_D\) on the left replaced by \(F_C-F_D\), with positive sign for large \(\kappa\). Equations (1)–(3) concern the analytic frequency dependence of fixed candidates and a fixed incident direction.

## Proof

With standard Brownian motion (generator \(\Delta/2\)), start \(X_t=x+B_t-\kappa d\,t\) in \(G\). If \(\tau\) is its first contact with \(\bar D\), then \(h_\kappa(x)=\mathbb P_x(\tau=\infty)\). Indeed, for ordinary Brownian motion the exterior Yukawa Dirichlet solution with boundary values \(e^{-\kappa d\cdot y}\) and decay at infinity is \(\mathbb E_x[e^{-\kappa^2\tau/2-\kappa d\cdot B_\tau^{x}};\tau<\infty]\), where \(B^x\) starts at \(x\). This follows by stopping the Dirichlet solution first in a large ball and then at a finite time, or by the Dirichlet Feynman–Kac formula. The incident plane minus this solution is \(U_\kappa\). The exponential change of measure for the constant drift \(-\kappa d\), first on \(\{\tau\le T\}\) and then by monotone convergence, gives the formula. Thus \(0\le h_\kappa\le1\), \(h_\kappa=0\) on \(\Gamma\), and \(\Delta h_\kappa-2\kappa d\cdot\nabla h_\kappa=0\).

Fix \(y\in\Gamma\). In variables \(X=\kappa(x-y)\) the generator is \(\Delta_X/2-d\cdot\nabla_X\). On each fixed ball the dilated material converges in smooth boundary charts to the closed tangent half-space \(n\cdot X\le0\), \(n=\nu(y)\). On a unit chart the homogeneous boundary estimates for the fixed uniformly elliptic equation give a uniform \(C^{1,\alpha}\) bound on a smaller chart, for any fixed \(0<\alpha<1\). Constants are uniform for \(y\in\Gamma\), \(\kappa\) large, by compact smooth tubular charts. Finite remaining \(\kappa\ge1\) lie in a compact interval. The same compactness applies at moving centers \(y_\kappa\to y\), after identifying the tangent frames. In particular \(j_\kappa\) is bounded and the boundary normal derivative converges once the interior limits of all the rescaled solutions are identified.

For fixed positive time horizon \(T\) and fixed \(X\) in the open limiting half-space, the probability of avoiding the dilated material up to \(T\) tends to the corresponding flat probability. Restrict first to paths in a ball of radius \(L\) and squeeze the material there between half-spaces shifted by \(\pm\epsilon\). The running minimum of the normal component of the drifted Brownian path has no atom at zero for an interior starting point and \(T>0\), by the one-dimensional reflection formula or immediate crossing after first hit and the absence of a hit exactly at \(T\). Take \(L\to\infty\). If \(d\cdot n\ge0\), the normal component has nonpositive drift, hence eventually hits zero almost surely. Taking \(T\to\infty\) gives zero as the limit of the escape probabilities, also at tangential wall points of positive surface measure.

If the ray \(y-sd\) enters the open material at a time \(s>0\), the *unrestricted* process started at \(y+X/\kappa\) is in that material at time \(s/\kappa\) with probability tending to one. A continuous path there has already hit the obstacle. The limiting escape probability is again zero.

For \(d\cdot n<0\) and a completely clear open ray there is \(c>0\) with \({\rm dist}(y-sd,\bar D)\ge cs\) for every \(s>0\). Near zero this follows from transverse outward motion and a smooth local graph. A compact middle interval of the ray has positive clearance, and the bounded material gives the estimate for all sufficiently large \(s\). In variables \(X\), a hit at time \(t>T>2|X|/c\) requires \(\sup_{t>T}|B_t|/t\ge c/2\). Its probability tends to zero uniformly in \(\kappa\) by the Brownian strong law. Thus the limit over all time equals the escape probability in the flat half-space. That probability is \(1-\exp[-2(-d\cdot n)n\cdot X]\), as follows by solving the one-dimensional drift equation. Boundary \(C^1\) compactness now gives the asserted derivative at all these points.

The only transverse rays not covered by these cases touch \(\Gamma\) tangentially at a positive ray time. Their projections are critical values of \(\Pi_d|_\Gamma\), which have area zero by Sard's theorem. Near each transverse \(y\) the projection is a local diffeomorphism. Its countably many charts therefore make the remaining transverse points surface-null. Dominated convergence gives (1) in \(L^1\). Over every regular projected value in \(K_d\) the inverse image on the wall is nonempty, compact and discrete, hence finite. Ordered in the \(d\) direction, only the first point has an upstream free ray and negative \(d\cdot n\). The projection area Jacobian is \(|d\cdot n|\). The area formula and contraction of total variation under a push-forward give the projection assertion.

The outgoing layer representation is \(F_D(\zeta/z;d,z)=-\int_\Gamma e^{-i\zeta\cdot y}\partial_\nu U(z,y)\,dS_y\), continued in outgoing momentum \(\zeta\cdot\zeta=z^2\). At \(z=i\kappa\), the wall derivative is \(\kappa e^{-\kappa d\cdot y}j_\kappa\). For (2) the product of the two exponential factors is \(e^{-i\xi\cdot y}e^{(\sqrt{\kappa^2+a^2}-\kappa)d\cdot y}\), tending uniformly to \(e^{-i\xi\cdot\Pi_d y}\). The push-forward limit gives (2).

For (3), let \(S=\{y:v\cdot y=H_D(v)\}\) on the wall and \(n=v/|v|\). At every point of \(S\) the outward normal equals \(n\) and \(-d\cdot n=|v|/2>0\). The outward ray has at least distance \(s|v|/2\) from the supporting half-space after distance \(s\). For all wall centers sufficiently close to \(S\) the ray clearance estimate above holds with one positive \(c\): local transversality and a uniform tubular chart handle small \(s\), compactness and the strict support-plane gap at each positive \(s\) handle the middle range, and boundedness handles infinity. The same finite-time squeeze and uniform late-hit estimate show \(j_{\kappa_j}(y_j)\to |v|\) for every \(\kappa_j\to\infty,\ y_j\to S\) (pass to any limiting point). The probability measures on \(\Gamma\) proportional to \(e^{\kappa v\cdot y}\,dS_y\) concentrate in every neighborhood of \(S\). Each smaller sublevel outside has a strict exponent gap compared with a positive-area patch closer to the maximum. Boundedness of \(j_\kappa\) and the moving-center limit prove the equivalent in (3). The same comparison with such a patch gives the logarithmic formula without a curvature or uniqueness hypothesis at the support. For \(\bar C\subset D\) the distance \(\delta={\rm dist}(\bar C,\mathbb R^3\setminus D)>0\) implies \(H_C(v)+\delta|v|\le H_D(v)\); its exponential is negligible in (3).
