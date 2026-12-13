# A quantitative minimum outward overshoot for every smooth reference and every single-plane direction

## Statement

Let \(D\) be any original three-dimensional bounded sound-soft material with connected smooth complete wall \(\Gamma\), connected material and connected own exterior. Give its outward normal curvatures the convention positive on a sphere. Choose an exterior tubular radius \(b>0\) small enough that the closed collar has regular normal coordinates and every constant outer offset up to \(b\) has connected exterior. Fix any single \(k>0,d\in S^2\) and unit incident \(e^{ikd\cdot x}\). Let a different arbitrary original \(C\) have the same complete complex far field. If \(s=\max_{\bar C}\rho_D>0\), where \(\rho_D\) is the signed distance positive outside \(D\), either \(s\ge b\), or
\[
 k^2\ \ge\ \lambda_3(\Omega_s)\ >\ \pi^2/s^2-M_s^2,\qquad
 \Omega_s=\{0<\rho_D<s\},\qquad
 M_s=\max_{\substack{y\in\Gamma\\0\le t\le s}}
 \frac{|\kappa_1(y)-\kappa_2(y)|}
 {2(1+t\kappa_1(y))(1+t\kappa_2(y))}.
\]
Eigenvalues are real Dirichlet eigenvalues counted with multiplicity. In particular every such positive overshoot strictly exceeds \( \pi/\sqrt{k^2+M_b^2}\) if \(s<b\). At bounded positive frequencies this gives a uniform tolerance to outward overshoot for **every** reference, including references with high-order simultaneous conormal zeros. For a sequence of matches at \(k_j\to\infty\) one has \(\liminf k_j s_j\ge\pi\) for positive overshoots. A smooth family with a common positive tubular radius and bounded curvatures and uniformly positive Jacobian factors there has uniform tolerances on compact frequency bands, with no constraints on the competitors.

There is also a directional thickness constraint. For \(s<b\), set \(h(y)=\max(\{t\in[0,s]:y+t\nu(y)\in\bar C\}\cup\{0\})\). The three dimensional comparison chamber below supports a three dimensional real spectral subspace with all Rayleigh quotients at most \(k^2\). For each of its zero-extended members \(f\), whose support in each normal fiber is contained in \([0,h(y)]\),
\[
 \int_{\Omega_s} |\nabla f|^2
 \ \ge\
 \int_\Gamma\int_0^{h(y)}
       [\pi^2/h(y)^2-M_s^2]\, |f(y+t\nu)|^2
           (1+t\kappa_1)(1+t\kappa_2)\,dt\,dS(y).
\]
A zero-length fiber contributes zero. The bound uses the physical material of the competitor on the normal ray, and includes bounded pockets of the common exterior. It imposes no curvature requirement on \(C\). In particular, for a smooth reference with even one nonanalytic wall germ, any distinct matching material has a strictly positive outward overshoot meeting the above bound or \(s\ge b\). For this last statement we use the historical original-pair analytic-wall and exposed-tangency implications. The spectral estimates do not use those implications and include strictly enclosing, crossing and partial covering geometries.

## Proof

Let \(E\) be the unbounded component of the common fluid \(\mathbb R^3\setminus(\bar C\cup\bar D)\) and \(G=\mathbb R^3\setminus\bar D\). The whole exterior of the closed outer offset of width \(s<b\) is connected and is contained in \(E\). The open set \(G\setminus\bar E\) is bounded and nonempty: a material interior point of \(C\) has positive reference distance if the closed material does. Take any component \(W\). It lies inside \(\Omega_s\), since points of \(G\) with \(\rho_D>s\) belong to \(E\), and no point of the regular level \(\rho_D=s\) can be interior to \(W\). Within \(G\) its boundary lies in \(\partial E\), which away from \(\bar D\) belongs to \(\partial C\). At such a point the reference field \(U_D\) vanishes continuously by Rellich equality with the actual \(U_C\) on \(E\) and the genuine Dirichlet boundary value. At all other boundary points of \(W\) the reference field vanishes on \(\Gamma\). Thus the real and imaginary parts restrict to Dirichlet eigenfunctions of eigenvalue \(k^2\) on \(W\). This use of \(G\setminus\bar E\) fills any inaccessible pockets on the reference side; simply intersecting \(C\) with \(G\) would not establish the required zero on its hidden faces.

For the variational assertion even an irregular chamber boundary poses no problem. The compactly restricted exterior field is smooth up to the smooth reference boundary and Lipschitz after extension by zero into \(D\). Each real quadrature on \(W\) is Lipschitz locally with uniform bound in the fixed compact housing and vanishes continuously on \(\partial W\). Its zero extension is in \(H^1_0(W)\): truncate its positive and negative parts at absolute values \(\epsilon>0\), yielding compactly supported Lipschitz functions in \(W\), and let \(\epsilon\) decrease to zero using the Sobolev truncation identity (the gradient of a Sobolev function vanishes almost everywhere on each constant level). Interior testing and density give the weak eigenfunction identity. No nonzero real linear combination of the two parts vanishes throughout \(W\), for continuation in the connected whole \(G\) would give a fixed phase of the total throughout \(G\), contradicted along the far ray \(x=rd\) where \(U_D=e^{ikr}+O(r^{-1})\). The first eigenfunction on the connected bounded open \(W\) is simple and positive by the Dirichlet variational principle and interior strong maximum principle. Its eigenvalue is strictly below \(k^2\). It and the two real quadratures span a three-dimensional real space on which the Rayleigh quotient is at most \(k^2\). Extension by zero into \(\Omega_s\) gives \(\lambda_3(\Omega_s)\le k^2\).

If \(x=y+t\nu\in W\), its outward normal segment to the outer offset and a little farther must meet \(\bar C\) at or above its own \(t\). Otherwise that segment is in the reference fluid and avoids \(\bar C\), giving a path from \(x\) to \(E\) (if \(x\in\bar C\) it already furnishes this intersection). Therefore \(t\le h(y)\) throughout \(W\). The function \(h\) is measurable, since taking a maximum over fibers of a compact set with the adjoined zero is upper semicontinuous.

For a zero-extended function \(f\in H^1_0(W)\) use collar volume \(J\,dt\,dS\), \(J=(1+t\kappa_1)(1+t\kappa_2)\). On almost every normal fiber, the \(H^1\) slice lies in \(H^1_0(0,h(y))\) on that interval, since it is zero outside the housing and beyond \(h(y)\). Let \(v=\sqrt J\,f\). Integration by parts in the one-dimensional energy gives
\[
 \int J|\partial_t f|^2dt
 =\int\left(|v'|^2+
       [J''/(2J)-(J')^2/(4J^2)] |v|^2\right)dt.
\]
The bracket equals \(-(\kappa_1-\kappa_2)^2/(4J^2)\). The one-dimensional Dirichlet constant is \(\pi^2/h(y)^2\); dropping the nonnegative tangential energy proves the fiber estimate. The same computation on the whole collar, with \(h=s\), gives \(\lambda_1(\Omega_s)\ge\pi^2/s^2-M_s^2\). Since the collar is connected and its ground state is simple, \(\lambda_3(\Omega_s)>\lambda_1(\Omega_s)\), giving the claimed strict inequality. The high-frequency consequence follows by splitting off \(s\ge b\) and using \(M_s\le M_b\). Finally, a nested or inward-touching different match for a nonanalytic reference is excluded respectively by the original complete analytic-wall necessity and the original exposed tangent-contact theorem. The uniform estimate concerns positive protrusions and asserts no uniform closest inward clearance for an arbitrary smooth competitor.
