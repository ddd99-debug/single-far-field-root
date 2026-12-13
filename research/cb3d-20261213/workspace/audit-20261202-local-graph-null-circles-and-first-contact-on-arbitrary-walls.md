# A local graph marker in the single-plane Dirichlet problem

This verifies the local argument for a real analytic wall of arbitrary topology. On a chosen Cartesian graph patch write
\[
 Y(\lambda,\eta)=(\lambda,\eta,G(\lambda,\eta)),\qquad
 G=g+\epsilon H(\lambda),\quad 0<|\epsilon|\ll1 .
 \tag{1}
\]
The fixed real analytic \(g\) extends through the closed, small complex patch. The real-on-real \(H\) is holomorphic for \(|\Im\lambda|<\tau\), has bounded derivatives through an assigned order \(m\ge9\) up to both edges, and has no holomorphic continuation across any open subinterval of \(\Im\lambda=-\tau\) in the patch. Such functions are obtained by a lacunary series and its reflected conjugate. For example use \(\sum_{n\ge1} 2^{-(m+1)n} e^{-\tau 2^n}(e^{i 2^n\lambda}+e^{-i2^n\lambda})\). At dyadic angles on the lower edge the common-phase terms in its \((m+1)\)-st derivative diverge radially, whereas the other half extends past that edge. The same analytic shear \((X_1,X_2,X_3)\mapsto(X_1,X_2,X_3+\epsilon H(X_1))\) is defined on the whole real reference without restrictions on its topology. All observations below are in one patch or a compactly contained subpatch. The larger and smaller real patches have fixed positive margins.

## The genuine real collar

For the two signs choose \(L_\pm\) with
\[
 L_\pm\cdot Y_\lambda=1,\quad L_\pm\cdot Y_\eta=0,\quad L_\pm^2=0 .
\]
With consistent square roots their third components are
\[
 (L_\pm)_3 =
 \frac{G_\lambda\pm i\sqrt{1+G_\eta^2}}{1+G_\lambda^2+G_\eta^2},
 \qquad L_\pm=(1-G_\lambda(L_\pm)_3,-G_\eta(L_\pm)_3,(L_\pm)_3).
 \tag{2}
\]
Interchange the signs if necessary so that \(\Im L_+\) at the real wall points towards the exterior. The denominators stay nonzero on the given meridian strip and a fixed, independently chosen \(\eta\)-strip. In the parametrization \(Y(\lambda,\eta)+tL_\pm(\lambda,\eta)\), the dot products of \(L_\pm\) with the three coordinate derivatives in \(\lambda,\eta,t\) are \(1,0,0\), since \(L_\pm\cdot\partial_j L_\pm=0\). This parametrization is locally invertible near the real wall, since its first two vectors span the real tangent and its third has nonzero normal part. Wherever the label \(\lambda_\pm\) is locally defined, its physical complex gradient is exactly \(L_\pm\) on that ruling.

Prescribe two labels \(\lambda_+,\lambda_-\) and the Cartesian coordinate \(\zeta=X_2\). Solve
\[
  Y(\lambda_+,\eta_+)+t_+L_+(\lambda_+,\eta_+)
 =Y(\lambda_-,\eta_-)+t_-L_-(\lambda_-,\eta_-),\qquad X_2=\zeta
 \tag{3}
\]
for \((\eta_+,\eta_-,t_+,t_-)\). At coincident real labels its derivative in these four unknowns is invertible. Indeed in the homogeneous linearization \((\delta\eta_+-\delta\eta_-)Y_\eta+\delta t_+L_+-\delta t_-L_-=0\); multiplying by \(L_+\) and \(L_-\) gives both \(\delta t_\pm=0\), since \(L_+\cdot L_-=|L_+|^2>0\); the fixed second coordinate then forces both \(\delta\eta_\pm=0\). The complex implicit construction uses only \(\eta_\pm,t_\pm\) as the unknowns. Their analytic windows and a small parameter neighborhood for (3) are uniform from bounds in those variables and the compact base patch. The dependence on either prescribed meridian label in (1) is at that label itself, so it never evaluates \(H\) outside its strip. The solution is holomorphic in the open input strips and \(C^2\) up to each edge on the indicated small sets. This follows also by the uniform local contraction solution of (3) and differentiating it, using the uniform bounds in (1). Real conjugate labels and real \(\zeta\) give real points by uniqueness.

Use \(x_s\) for (3) at \(\lambda_\pm=\theta\mp is,\ \zeta\) real, \(0\le s\le\tau\). On this real coordinate patch \(\omega=\Im\lambda_+\) is a defining coordinate with \(\omega(x_s)=-s\); it increases towards the exterior. The parametrization \((\theta,\zeta,\omega)\mapsto x_{-\omega}\) is uniformly regular at its inner edge. Shrink fixed transverse boxes to ensure real injectivity and accommodate \(O(\tau)\) displacements. The real coordinate and inverse extend as \(C^2\) functions a short distance past the inner edge, with uniform bounds. For instance extend their \(C^2\)-small displacement from the solution for \(g\) by a bounded collar extension, retaining invertibility. This extension is only used for Taylor estimates.

For one compact positive band \(I\), the actual exterior solutions have a true single-valued local continuation to all \(x_s,\ s<\tau\). They obey uniformly
\[
 U(x_s;k,d)=-s\,H_1(\theta,\zeta;k,d)+O_I(s^2).
 \tag{4}
\]
Here \(H_1\) is the outward coordinate derivative of \(U\) on the real wall; it is a nonvanishing, bounded-away-from-zero geometric factor times the true conormal, since the tangential derivatives vanish.

For the required analytic estimates use compactly supported **real reparametrizations** on this very wall. In the graph coordinates replace \((\lambda,\eta)\) by \((\lambda+b_1\chi,\eta+b_2\chi)\), using a smooth real cutoff \(0\le\chi\le1\) compactly supported in the larger patch and equal to one near the tested smaller patch. For real small \(b\) these are wall diffeomorphisms; they are the identity off the patch. As maps into space obtained from (1), they extend holomorphically in \(b\) to \(|\Im b_1|<\tau,\ |\Im b_2|<B\) for fixed \(B>0\). Their dependence on \(b\) does not require \(\chi\) to be spatially analytic. Their \(C^5\) norm as displacements is uniformly small upon choosing \(B,\tau\) and the \(C^m\) perturbation small. A collar cutoff extends the displacements over a fixed housing annulus, identically at its outer sphere. Pull back the physical Dirichlet problem there with the actual Robin datum \((\partial_\nu-i)U\) on the outer sphere. On the compact band this fixed-domain boundary problem has a uniformly bounded weak inverse for small complex shifts, by operator perturbation about the real annulus. This uses uniqueness for the unperturbed homogeneous Robin problem, by imaginary flux and zero Cauchy data at the sphere, and compactness in \(k\). Uniformity across nearby real walls follows by ordinary smooth graph transport. Higher elliptic estimates give the pointwise true conormal and its first parameter derivatives, uniformly on the indicated closed strip after allowing one or more spare real derivatives in (1). They depend on the real forward norms on \(I\times S^2\) and the controlled finite geometric norms. In particular, differentiating the shifted coefficients in \(b_1\) uses bounded higher derivatives of \(H\) up to the edge, so the constant in the first-derivative bound does not require a meridian Cauchy estimate of order \(1/(\tau-|\Im b_1|)\). The outer Robin data are fixed in the shifts. For real shifts this solution is exactly the physical pullback, hence its conormal is the holomorphic extension of the true zero-wall data.

In the local labels of (3) the two pure second meridian derivatives of the Euclidean Laplacian vanish because \(\nabla\lambda_\pm\) are null, and the mixed coefficient stays away from zero. Use \(T=(\lambda_+-\lambda_-)/(2i)\) and the meridian coordinate \(S=(\lambda_++\lambda_-)/2\); to use the ordinary real wave Duhamel formula take the optical variables \(x=-i(\lambda_+-\theta)\), \(y=i(\lambda_--\theta)\) and the wave coordinates \((x+y)/2,(x-y)/2\). Their real diagonal at \((\theta-is,\theta+is)\) is \((-s,0)\). The wave operator has the form \(\partial_T(L_T P)+\partial_S(L_S P)+{\cal M}_kP\) on its right, with angular orders at most \(1,1,2\), respectively. The integration-by-parts identities (11) and the ordered-time estimate (12) in [the mixed-derivative proof](./audit-20261202-null-generators-mixed-angle-propagation-and-terminal-fibers.md) apply in these local windows. The straight subdiamonds use meridian labels with imaginary parts between \(-s\) and \(s\). The fiber derivatives cost only a fraction of the independent width \(B\). Thus the Neumann series converges normally for every \(s<\tau\), with bounds uniform all the way up to \(\tau\). The free term at \((-s,0)\) is \(-sH_1+O_I(s^2)\) by the uniform first derivative of the initial conormal. For the nonfree terms the initial trace is zero and the free term has size \(O_I(s)\) on each subcone. An edge step gains another power of \(s\), a double step two; applying the same word majorant (12) on a fixed angular buffer makes their total \(O_I(s^2)\). Analytic Cauchy uniqueness near the wall selects the physical branch. Slightly shifted real marking parameters amount to the same imaginary shifts in the two characteristic labels, and agree on overlapping real strips by uniqueness from the wall. This proves (4) throughout one real tube. The limiting real values need not be analytic in the inner-edge variables.

## Every circle clears the entire competing solid

On any preassigned open subdisk of the unperturbed wall every true conormal is nonzero somewhere, since zero trace and identically zero conormal there would continue the total as zero, contradicting the unit plane at infinity. Choose a closed subpatch with nonempty interior, still with fixed margins. By compactness of \(I\times S^2\), continuity gives a single \(a>0\) such that \(\max |H_1|\ge 4a\) on this subpatch for every experiment. Choose finitely many smaller open disks and experiment neighborhoods so that for every experiment at least one disk has \(|H_1|\ge 2a\), and its compactly chosen center has a positive margin to the disk's boundary. These properties persist in a sufficiently small real \(C^m\) neighborhood. They can alternatively be obtained directly from uniform real first derivative bounds. Set \(\tau\) small enough that the error in (4) is at most \(a s\). For any specified experiment, on its selected closed real disk and every \(0<s<\tau\), \(|U(x_s)|\ge a s\). All fixed geometric margins and estimates here can be chosen before the final small shear.

Suppose a matching competitor \(C\) has \(\bar C\Subset D\). Its field agrees near the physical wall by Rellich and continuation in the exterior of \(D\). A compact path in its own fluid starting at that wall therefore continues exactly the same total germ. Follow each of the above real curves from \(s=0\). If it first meets \(\bar C\) at \(s_*\in(0,\tau]\), the incoming one-sided value of the true \(U_C\) must tend to zero there by its ordinary continuous Dirichlet trace. The bound \(|U(x_s)|\ge a s\) up to that point gives a contradiction, including at \(s_*=\tau\). Hence the **closed** real tube of points in these curves is disjoint from \(\bar C\), without any assertion of physical analyticity at the limiting inner edge. Its small outward continuation is already outside \(D\).

Take a fixed meridian angle \(\theta\) and transverse label \(\zeta\) at the center of that disk. The marked complex wall point is \(Z_s=Y(\theta-is,\eta_+)\) from (3), and \(Z_s=x_s+tA\) where \(A=L_+(\theta-is,\eta_+)\), \(t=-t_+\). At the **real** \(x_s\), this \(A\) is exactly \(\nabla\lambda_+(x_s)\) by the ruling calculation. Write \(N=A\cdot\bar A\). Then
\[
 t=-2is/N+O(s^2)
 \tag{5}
\]
uniformly, including the edge. There is a derivation wholly inside the available strips. Taylor-expand both sides of (3) about \((\theta,\zeta,0)\) along their real segment of shifts out to \(\pm is\). Dot their difference with \(\bar A_0\), the minus null vector at this unshifted real wall point. The \(\eta\) terms disappear, \(\bar A_0\cdot Y_\lambda=1\), and the \(t_-\) term disappears since \(\bar A_0^2=0\). This gives \(-2is+ t_+|A_0|^2+O(s^2)=0\). Now \(N=|A_0|^2+O(s)\).

Put \(a_s=\Re(tA)\), \(b_s=\Im(tA)\), \(E_s=(a_s\times b_s)/|a_s\times b_s|\). For \(s>0\) small the null vectors have perpendicular real and imaginary parts of equal positive length. All the real characteristic points of \(Z_s\) are
\[
 y=x_s+(1-\cos\gamma)a_s+|a_s|\sin\gamma E_s .
\]
The vector \(E_s\) is tangent to the real fibers of \(\lambda_+\), so that \(\nabla\omega\cdot E_s=0\) exactly. Moreover \(\nabla\omega\cdot a_s=-N\Im(t)/2=s+O(s^2)\) and \(|y-x_s|^2=2|a_s|^2(1-\cos\gamma)\). Taylor expansion in the extended real defining coordinate gives
\[
 \omega(y)\ge -s+(s-Cs^2)(1-\cos\gamma)\ge-\tau .
 \tag{6}
\]
Its transverse labels move by at most \(O(\tau)\), so choose \(\tau\) smaller than the retained real disk margin. A point with \(-\tau\le\omega<0\) belongs to the cleared tube; points with \(\omega\ge0\) are on or outside the actual wall in this chart. At \(s=\tau\) only \(x_\tau\) meets its local inner edge, and this point also avoids \(\bar C\). Thus the entire compact swept set is a positive distance from \(\bar C\).

## The terminal field rules out the matching competitor

Use the competitor's own physical outgoing layer on \(\partial C\), with its actual smooth conormal and the given incident plane. By (6) all bilinear squared target-source distances along \(Z_s\) are nonzero, uniformly on the compact interval and source. The physical positive roots in the real starting germ continue with their signs along this path, by finitely many local target neighborhoods and compactness. The endpoint consequently has a holomorphic germ \({\cal U}\) in three complex variables, nonzero by transport back to the original physical total. Near \(s=0\) it vanishes on the physical real wall of \(D\) by exterior matching, hence on its whole local complexification (1) by analytic identity. As long as \(s<\tau\), \(Z_s\) is on that complex wall and the resulting **two-dimensional complex zero identity** propagates through successive overlapping neighborhoods on the wall. The label \(\eta_+(s)\) only needs to be continuous.

At the endpoint write
\[
 J(v,\lambda,\eta)={\cal U}(\lambda,\eta,g(\lambda,\eta)+\epsilon v).
\]
This is a nonzero holomorphic germ about \((H(\theta-i\tau),\theta-i\tau,\eta_+(\tau))\), because \(\epsilon\ne0\) and \(g\) is holomorphic throughout this neighborhood. On a small connected one-sided cap in \(\lambda\), times an open \(\eta\)-disk, \(J(H(\lambda),\lambda,\eta)=0\). Indeed the path brings an open piece of the complex wall into this terminal product before it reaches the inner edge, and \(H\) is continuous to the edge. Some fixed complex \(\eta_0\) gives a nonzero germ \(J(v,\lambda,\eta_0)\). Divide any common power of \(\lambda-(\theta-i\tau)\) out of this germ; Weierstrass preparation gives a monic polynomial in \(v-H(\theta-i\tau)\) with analytic \(\lambda\)-coefficients admitting the one-sided solution \(H(\lambda)\). At a nearby nonexceptional edge point the square-free part over meromorphic germs has no pole or multiple root, and continuity selects a simple root. This extends \(H\) holomorphically through a small edge segment, contradicting the defining property of (1). The strict inner competitor is impossible.

For the original uniqueness conclusion one first chooses an analytic reference within the open dense smooth set in which, for the whole prescribed compact band, all physical exterior nonzero sets are connected. The same holds for the final sufficiently small real shear. The previously proved strict-containment theorem then puts every different original competitor in the strict situation just excluded. The result gives analytic references identifiable at every experiment of that compact band in each smooth topology class. It does not assert this for an arbitrarily preassigned analytic reference or every frequency for the same constructed wall. [Stable connected nonzero sets, statement and dependencies](./stable-connected-nonzero-sets.md)
