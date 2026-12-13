# Real-frequency means of one incident column and its forward dispersion identity

## Statement

Let \(D\) be any original bounded smooth sound-soft obstacle in three dimensions with connected material, complete wall and own exterior. At real \(k>0\) use the unit plane \(e^{ikd\cdot x}\), \(d\in S^2\), and denote by \(F(\theta;d,k)\) the full complex far amplitude in the \(e^{ikr}/(4\pi r)\) convention. For real \(\xi\perp d\), \(a=|\xi|\), let \(K=\Pi_d\bar D\) be its projected material, \(\zeta(z)=\xi+\sqrt{z^2-a^2}d\) with the upper half-plane branch asymptotic to \(z\). For \(k>a\), \(\theta_\xi(k)=\zeta(k)/k\) is an ordinary real observation direction. For \(0<b<c<\infty\),
\[
 \lim_{T\to\infty}\frac1{(c-b)T}\int_{bT}^{cT}
          \frac{F(\theta_\xi(k);d,k)}{k}\,dk
       =2i\int_K e^{-i\xi\cdot u}\,du.                               \tag{1}
\]
With the total cross section \(\sigma(k)=\|F(\cdot;d,k)\|_2^2/(16\pi^2)\) and its even extension, the mean of \(\sigma\) in (1) tends to \(2|K|\). The latter also holds on \([0,T]\).

For \({\rm Im}\,z>0\), \(H(z)=F(d;d,z)/z\) satisfies \({\rm Im}\,H(z)>0\). If \(C_D\) denotes Newtonian capacity for the kernel \(1/(4\pi r)\), then
\[
 -\frac{F(d;d,i\kappa)}{\kappa}
    =\frac{C_D}{\kappa}+
      \frac1\pi\int_{\mathbb R}\frac{\kappa\,\sigma(k)}
                                      {k^2+\kappa^2}\,dk,\qquad\kappa>0. \tag{2}
\]
This is a statement about the dependence on frequency of each fixed candidate under the same incident direction. Equations (1) and (2) do not assume that extra frequencies have been measured in a single-frequency inverse problem.

## Proof

Write \(N_\xi(z)=-\int_\Gamma e^{-i\zeta(z)\cdot y}\partial_\nu U(z,y)\,dS_y\), with the material-outward normal and the physical total field. It is holomorphic in the upper half-plane. The standard exterior layer representation gives \(F(\theta_\xi(k);d,k)=N_\xi(k)\) for real \(k>a\). At \(z=i\kappa\) the visible-wall flux limit proved in the appended source gives \(N_\xi(i\kappa)/(i\kappa)\to L=2i\int_K e^{-i\xi\cdot u}\,du\).

We detail the growth needed for boundary values. For all real \(k\) with \(|k|\ge1\), all real observing and incident directions, one has \(|F(\theta;d,k)|\le C_D'(1+|k|)\). Indeed, outside a sufficiently large ball the outgoing wave is the outgoing free potential of a source supported on a fixed annulus with \(L^1\)-norm \(O(1+|k|)\). To see this, put \(P=-\Delta_G^{\rm Dir}\), choose an interior cutoff \(\chi=1\) on the body with its derivatives supported sufficiently far out, and solve \((P-k^2)w=[P,\chi]e^{ikd\cdot x}\), where \(w=U-(1-\chi)e^{ikd\cdot x}\) is outgoing and zero on the wall. Both the source and an observation annulus beyond \({\rm supp}\,\chi\) lie in the Euclidean end. The bound for the outgoing resolvent with these two exterior cutoffs is \(C/|k|\) by Cardoso and Vodev, Theorem 1.1, (1.5), *Ann. Henri Poincaré* 3 (2002), 673–691. Fixed smooth compact cutoffs in the far end absorb the radial weights of their theorem. Interior energy estimates bound the gradient of \(w\) on a smaller annulus by \(C(1+|k|)\). Cutting this outgoing field off to zero inward yields the claimed free source by a commutator. Negative real frequencies follow by conjugation. This argument allows trapping in the core. [Cardoso and Vodev](https://doi.org/10.1007/s00023-002-8631-8)

The function \(N_\xi(z)\) has tempered polynomial growth \(C(1+|z|+({\rm Im}\,z)^{-1})^m\) in the upper half-plane. Here is the role of propagation and the observation angle in that bound. Let \(q(t,y)\) be the retarded total conormal on \(\Gamma\) for the incident wave \(\delta(t-d\cdot x)\), using the time transform \(e^{izt}\). It is a tempered distribution on \(\mathbb R\times\Gamma\), supported in \(t\ge d\cdot y\). One construction takes the Dirichlet wave propagator for \(s+\chi\delta(t-d\cdot x)\), with the commutator source on a compact annulus used above. That source has compact space-time support. After sufficiently many causal time integrations the source and its required spatial and time derivatives have locally finite energy and grow at most polynomially for \(t>0\). Duhamel's formula and \(\|\sin(t\sqrt P)/\sqrt P\|\le |t|\) give polynomial energy bounds also after two more time derivatives, by taking the original number of integrations correspondingly large. The equation and local elliptic boundary regularity give polynomial bounds for the conormal after these integrations. Taking back the finite time derivatives gives temperedness. At each source point \(x\) no forcing occurs before \(d\cdot x\). A signal cannot reach \(y\) before \(d\cdot x+|x-y|\ge d\cdot y\), by finite propagation in the Dirichlet exterior. Near the wall the cutoff construction equals the total field. The Laplace transform for \({\rm Im}\,z>0\) selects exactly the decaying outgoing resolvent, so \(\widehat q(z,y)=\partial_\nu U(z,y)\).

Consequently \(Q(t,y)=q(t+d\cdot y,y)\) is tempered and supported in \(t\ge0\). We have
\[
 N_\xi(z)=-\langle\widehat Q(z),e^{i(zd-\zeta(z))\cdot y}\rangle_\Gamma .
\]
All fixed-order spatial derivatives of the exponential multiplier are uniformly bounded on the compact wall: \(|\sqrt{z^2-a^2}-z|\le a\). Indeed \(w=(z+\sqrt{z^2-a^2})/a\) for \(a>0\) has \(|w|>1\) in the upper half-plane, since \(w+1/w=2z/a\), it cannot cross the unit circle there, and it is large high on the imaginary axis. The difference is \(-a/w\). The Laplace transform of a causal tempered distribution against these bounded spatial tests has the indicated polynomial bound; in the defining distribution estimate cut \(e^{izt}\) off smoothly on the negative side on scale \((1+{\rm Im}\,z)^{-1}\). This bounds all required Schwartz seminorms by polynomials in the displayed quantities.

The exterior Dirichlet solution and conormal extend continuously through each finite real frequency, including the static point; locally they extend holomorphically in \(k\) before introducing \(\zeta\). For instance use a single- and double-layer combined exterior Dirichlet formulation with fixed nonzero imaginary coupling. The static exterior decaying homogeneous problem and the complementary interior impedance problem are unique, as at nonzero real \(k\). Fredholm inversion gives regularity near each real \(k\); negative frequencies also follow by conjugation, using conjugate coupling if desired. The branch \(\zeta\) is continuous at \(\pm a\). Thus \(M_\xi(z)=N_\xi(z)/(z+i)\) has continuous bounded real boundary values by the real-frequency estimate and compactness at the thresholds.

For clarity, these boundary bounds imply \(M_\xi\in H^\infty(\mathbb C_+)\). For a fixed \(z_0\) in the upper half-plane apply the subharmonic maximum principle to \(\log|M_\xi|\) in the upper half-disk of radius \(R>2|z_0|\). Subtract the logarithm of a positive real-axis bound. The harmonic measure of the arc at \(Re^{i\phi}\), with respect to \(d\phi\), is bounded by \(C(z_0)/R\); it is the difference of the two disk Poisson kernels for \(z_0,\bar z_0\) divided by \(2\pi\). The upper arc excess of the logarithm is bounded by \(C+m'\log(2+R)+m'\log^+(1/\sin\phi)\). Its contribution tends to zero. Continuity handles each finite disk endpoint; one may regularize the subharmonic logarithm at its zeros. Thus the real-axis bound holds throughout.

Now \(M_\xi(Tz)\) is uniformly bounded and its values at \(z=it\), \(t>0\), tend to \(L\) as \(T\to\infty\). Normal families and the identity theorem force local uniform convergence to \(L\) throughout the upper half-plane. Along any subsequence the \(L^\infty(\mathbb R)\) boundary functions have a weak-star convergent further subsequence, since \(L^1(\mathbb R)\) is separable. Their real and imaginary parts extend by the Poisson kernel. Test the limit against each of its translates and dilates to conclude its Poisson extension is \(L\); approximate identity convergence gives the constant boundary function \(L\) almost everywhere. This proves convergence on testing against the indicator of \([b,c]\) or \([0,1]\). For \(b>0\), replacing \(k+i\) by \(k\) in (1) costs \(O(T^{-1})\).

At real nonzero \(k\) the optical theorem in this normalization reads \({\rm Im}\,F(d;d,k)=k\sigma(k)\), by Green's identity on the exterior and the outgoing asymptotic. At zero, the total static solution is one minus the equilibrium potential, so \(F(d;d,0)=-C_D\), independently of direction. Thus \(G(z)=(F(d;d,z)+C_D)/z\) has a removable singularity at zero, a bounded continuous boundary function on the whole real line, and the same polynomial growth away from zero. The half-disk argument makes \(G\) bounded analytic. Its imaginary part is the Poisson extension of \(\sigma\). Adding the term \(-C_D/z\) proves strict positivity of \({\rm Im}\,H\) and (2). The mean cross section over \([bT,cT]\) follows from (1) at \(\xi=0\) and the optical theorem. The cross section is bounded also down to zero, so the mean on \([0,T]\) follows by taking \(b\downarrow0\).


# Appendix. Complete proof of the flux limit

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
