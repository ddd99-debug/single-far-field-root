# Real-frequency crossings of every relative scattering phase below the Dirichlet spectrum of a true comparison shell

## Statement

Let \(\bar B\Subset A\) be any strictly nested pair of original smooth sound-soft CB obstacles and \(W=A\setminus\bar B\). Both bodies retain their connected complete smooth one-sided walls and own exteriors, with unrestricted topology. Let \(S_D(t)=I+i c_t\mathcal F_D(t)\), \(c_t=t/(8\pi^2)\), denote the genuine unitary scattering matrices at positive real wavenumber in the FF4 convention \(s=e^{itr}F/(4\pi r)+O(r^{-2})\); \(\mathcal F_D\) integrates the physical plane-wave pattern against the usual sphere area measure.

For each prescribed phase \(\zeta=e^{i\phi}\ne1,\ 0<\phi<2\pi\), and each \(k>0\), the actual two fixed objects satisfy
\[
 \sum_{0<t<k}\dim\ker(S_A(t)^*S_B(t)-\zeta I)
 \ \ge\ N^D_W((0,k^2]).
 \tag{1}
\]
Only the experiment wavenumber varies here; the two original bodies do not change. The sum counts dimensions at the individual isolated real frequencies. At any such frequency of multiplicity \(m\), at least one genuine coefficient-one incident plane has
\[
 \max_{e\in S^2}\|F_B(\cdot;e,t)-F_A(\cdot;e,t)\|_{L^2(S^2)}
 \ \ge\ {|\zeta-1|\sqrt m\over c_t\sqrt{4\pi}} .                 \tag{2}
\]
For \(\zeta=-1\) the operator discrepancy is the maximum possible value 2 in scattering-matrix norm. A hypothetical nested original equality at the given \(k,d\) requires at least three crossings counted with multiplicity below that \(k\) for *every* such phase. More generally the right side of (1) has leading Weyl term \(|W|k^3/(6\pi^2)\) at high \(k\).

If \(A\) is a ball, then for \(0<\phi\le\pi\) the complete real crossing list has exactly one frequency \(t_i(\phi)>0\) per ordered index of the energy-dependent selfadjoint boundary problem below, counting multiplicities. Always \(t_i(\phi)<\sqrt{\lambda_i^D(W)}\). This statement makes no high-frequency or small-hole approximation.

There is also a limiting consequence for the previously constructed strictly inner analytic bodies \(B_j\) inside one fixed ball \(A\), which preserve an exact isolated shell double \(k_*^2\) and whose measured columns approach that of \(A\) across a band at any prescribed finite number of incident angular derivatives at the given poles. For each fixed \(\zeta\ne1\) and each sufficiently small \(\varepsilon>0\), for all sufficiently large \(j\) there are at least two actual relative phase-\(\zeta\) crossings counted with multiplicity in \((k_*-\varepsilon,k_*)\). In particular at real frequencies approaching \(k_*\) **from strictly below**, some genuine plane distinguishes these two finite bodies by at least \(8\pi^{3/2}/t\) in the full column norm. The plane in this last conclusion may depend on the objects and frequency. This establishes a limit of all-direction broadband approximation for those true constructions. It does not resolve the single prescribed experiment.

## Proof

The open shell \(W\) is connected. Each of its points connects in \(G_B\) to infinity, and its path reaches the connected inside collar of the complete wall of \(A\) before exiting \(A\); this collar avoids \(\bar B\). Set \(\Gamma=\partial A\). Let \(\Lambda^\pm(t)\) be the exterior outgoing and incoming Helmholtz Dirichlet-to-Neumann maps at \(\Gamma\) with derivative in the material-outward direction of \(A\). At \(t=0\) use the exterior decaying harmonic map \(\Lambda_0\). Put
\[
  R(t)=(\Lambda^++\Lambda^-)/2,\qquad
  I(t)=(\Lambda^+-\Lambda^-)/(2i),\qquad
  L_\phi(t)=R(t)+\cot(\phi/2)I(t).
\]
Exterior Green's formula with outgoing/incoming conjugate cancellation gives \((\Lambda^+)^*=\Lambda^-\). Thus \(L_\phi\) is selfadjoint in boundary duality and \(L_\phi(0)=\Lambda_0\). On
\(V=\{w\in H^1(W):\gamma_{\partial B}w=0\}\) let \(\mu_i(t)\) be the ordered eigenvalues including multiplicity of
\[
 a_t[w]=\int_W|\nabla w|^2-\langle L_\phi(t)\gamma_\Gamma w,\gamma_\Gamma w\rangle ,
 \qquad \|w\|^2=\int_W|w|^2 .                                      \tag{3}
\]
The weak boundary condition is \(\partial_\nu w=L_\phi(t)\gamma w\) on the outer wall.

For completeness (3) is a semibounded closed form with compact resolvent, and each \(\mu_i\) is continuous down to zero. The exterior Dirichlet solution operators into a bounded exterior collar are locally norm-continuous from \(H^{1/2}(\Gamma)\) to \(H^1\) for \(t\ge0\): truncate on a larger sphere with its exact outgoing or incoming DtN. The truncated form is elliptic Fredholm with compact lower-order terms; injectivity is exterior Rellich/Dirichlet uniqueness for \(t>0\) and decaying harmonic Dirichlet uniqueness at zero. The spherical DtN is norm-continuous to its harmonic multiplier \(-(\ell+1)/R_{\rm sph}\); this follows from the standard spherical Hankel quotients, or the spherical single- and double-layer formula near zero with the Laplace single layer invertible in three dimensions. Invert locally by the bounded-inverse perturbation lemma. This also gives continuous boundary maps by Green's identity. More precisely \(\Lambda^\pm(t)-\Lambda_0:H^{1/2}\to H^{1/2}\) is bounded locally uniformly: the difference of the two solutions has homogeneous trace on \(\Gamma\), bounded collar \(H^1\) norm, and Laplacian bounded in \(L^2\) by the Helmholtz equation. Local boundary \(H^2\) estimates on a smaller smooth collar give the assertion for its normal derivative. Thus the difference of (3) from its static form is infinitesimally form-bounded relative to \(H^1(W)\), using the \(H^{1/2}\) trace estimate and compact \(L^2(\Gamma)\) trace with the \(L^2(W)\) lower norm. The static term \(-\langle\Lambda_0g,g\rangle\) equals the nonnegative exterior harmonic energy. Poincaré in the connected shell with a nonempty Dirichlet inner wall gives \(\mu_1(0)>0\). Compact embedding and the min–max principle now give the assertions about (3).

We claim a linear isomorphism at every \(t>0\) between the relative \(\zeta\) eigenspace and the eigenspace \(\mu=t^2\) of (3). For a nonzero eigenfunction let \(g=\gamma w\). If \(g=0\), the Robin condition gives also zero normal derivative and boundary uniqueness forces \(w=0\) in \(W\), impossible. Take the purely outgoing and purely incoming exterior solutions \(v^\pm\) with the *same* trace \(g\). With
\[
     a={\zeta\over \zeta-1}=\tfrac12-\tfrac i2\cot(\phi/2),
       \qquad 1-a=\bar a ,
\]
the exterior field \(v=a v^++(1-a)v^-\) has trace \(g\) and normal derivative \(L_\phi(t)g\). It therefore glues to \(w\) across \(\Gamma\) and supplies a true Helmholtz field in \(G_B\) with zero Dirichlet wall on \(B\). Its incoming data \(h\) are the nonzero incoming coefficient of \((1-a)v^-\), in the usual normalized sphere coordinates. They are smooth by a sphere representation and nonzero by incoming Rellich. The field \(v-v^+\) has zero trace on \(\Gamma\) and the same incoming data. Hence these fields are the two true scattering states for \(B,A\) at common incoming \(h\): subtract the Herglotz wave with that incoming coefficient and the remaining wave is outgoing, by the incoming/outgoing decomposition on an enclosing sphere. The normalization uses leading Herglotz coefficients \(2\pi/(it)\) multiplying \(h(\theta)e^{itr}-h(-\theta)e^{-itr}\) divided by \(r\). Their outgoing parts are in the ratio \(a/(a-1)=\zeta\), so \(S_B h=\zeta S_A h\). This map on eigenspaces is linear and injective: if the incoming part is zero, then \(v^-=0\), hence \(g=0\).

Conversely take such an \(h\), automatically smooth since \(\zeta\ne1\) and the scattering operators are identity plus smoothing. Denote the true fields by \(u_B,u_A\). The exterior difference \(v^+=u_B-u_A\) is outgoing with boundary trace \(g=\gamma u_B\). Take the incoming solution \(v^-\) with trace \(g\) and form \(v\) as above. The outgoing coefficient of \(v-v^+\) is precisely that of \(u_A\), since the outgoing coefficient of \(v^+\) is \((\zeta-1)S_Ah\) and \(a-1=1/(\zeta-1)\). Both \(v-v^+\) and \(u_A\) satisfy the true Dirichlet wall of \(A\), so invertibility of its unitary scattering matrix gives the same incoming coefficient and exterior uniqueness gives \(v-v^+=u_A\). Thus \(v=u_B\) on the matching outer side; \(u_B|_W\) is the desired eigenfunction. This establishes equality of multiplicities. Crossings are discrete on the positive real axis since the relative matrix minus \(\zeta\) is analytic Fredholm locally (use \(S_A^{-1}S_B\) to complexify near the real axis). It is invertible at sufficiently small \(t\) by (3) and the positive zero-frequency lower bound, so there is no identically singular interval. Compact subintervals meet only finitely many crossings.

For every \(i\) and every \(t\ge0\) we have the strict comparison
\[
                         \mu_i(t)<\lambda_i^D(W).                         \tag{4}
\]
The non-strict inequality follows by restriction to the all-Dirichlet subspace. If equality held, take a nonzero vector in the span of the first \(i\) all-Dirichlet eigenfunctions orthogonal to the mixed eigenvectors with eigenvalue strictly below \(\mu_i(t)\). It has Rayleigh quotient simultaneously at most \(\lambda_i^D\) and at least \(\mu_i(t)\). Equality and the spectral expansions in the two form spaces give an actual eigenfunction of both problems at that value. Its outer boundary value and normal derivative are both zero, so continuation in the connected \(W\) contradicts nonzero norm. Now for each \(i\) with \(\lambda_i^D(W)\le k^2\), \(\mu_i(0)>0\) and \(\mu_i(k)-k^2<0\). Continuity gives a crossing at \(0<t<k\). Distinct indices crossing at the same \(t\) are counted by its multiplicity, proving (1). The ordinary bounded smooth Dirichlet Weyl law gives the stated asymptotic for its right side.

A true equality at \((k,d)\) makes the total for \(B\) vanish on both walls of \(W\) by exterior continuation from \(G_A\) and its own boundary condition. Its two real quadratures are independent on \(W\); a nontrivial zero real combination on an open set would continue throughout \(G_B\) and contradict the nondecaying real incident quadrature at infinity. Both serve as real eigenfunctions at \(k^2\). The Dirichlet ground eigenvalue of a connected shell is simple, hence \(N^D_W((0,k^2])\ge3\). For (2), the difference of the two scattering matrices has singular value \(|\zeta-1|\) on an \(m\)-dimensional isometric-input subspace (equivalently use the normal relative unitary minus identity). The squared Hilbert–Schmidt norm is at least \(m|\zeta-1|^2\). Using \(S_B-S_A=i c_t(\mathcal F_B-\mathcal F_A)\) and the double sphere integral for this Hilbert–Schmidt norm gives (2). At \(\zeta=-1\) the unitary triangle bound is attained.

For a ball of radius \(L\), the exterior multipliers at \(x=tL\) give
\[
 R_\ell(t)=\tfrac t2\,\partial_x\log |h_\ell^{(1)}(x)|^2,\qquad
 I_\ell(t)={t\over w_\ell(x)},\quad
 w_\ell(x)=x^2|h_\ell^{(1)}(x)|^2
          =\sum_{j=0}^{\ell} c_{\ell j}x^{-2j} .
\]
The second identity for \(I_\ell\) is the spherical Bessel Wronskian. Here \(c_{\ell0}=1\) and all displayed coefficients are positive. For detail, \(v=xh_\ell^{(1)}(x)\) obeys \(v''+(1-\ell(\ell+1)/x^2)v=0\). The exact finite Hankel formula (https://dlmf.nist.gov/10.49) makes its squared modulus a finite even polynomial in \(1/x\) with constant 1. The third-order product equation \(w'''+4(1-\ell(\ell+1)/x^2)w'+4\ell(\ell+1)w/x^3=0\) gives
\[
 {c_{\ell,j+1}\over c_{\ell j}}
  ={(2j+1)(\ell(\ell+1)-j(j+1))\over2(j+1)}
 \quad(0\le j<\ell).
\]
Thus \(R_\ell=-(1+\mathbb E[j])/L\) for the weights \(c_{\ell j}x^{-2j}/w_\ell(x)\). As \(t\) increases this mean decreases (its derivative in \(\log x\) is minus twice its variance); \(I_\ell\) is increasing and \(0<I_\ell\le t\). For \(0<\phi\le\pi\), each multiplier of \(L_\phi\) is nondecreasing, so every \(\mu_i(t)\) is nonincreasing. Now \(\mu_i(t)-t^2\) is strictly decreasing and by (4) crosses once in the stated interval. The isomorphism counts all real crossings.

For the limiting assertion it suffices to state the precise elementary geometric conditions used. Within the same fixed ball \(A\), let the inner-body shells \(W_j\) eventually contain each compact subset of a fixed smooth cavity \(C\Subset A\), and \(|W_j\setminus C|\to0\). Assume two fixed consecutive Dirichlet indices of every \(W_j\) equal \(k_*^2\), and both limiting Dirichlet indices of \(C\) equal \(k_*^2\). The verified fixed-sphere and broadband constructions (runs 20261130T085124Z_19197adda0dd and 20261130T085903Z_6f5851083de6) have exactly these properties: the limiting ellipsoid is separated from the sphere, the exterior skin and the polar opening shrink to zero volume, the tuning scale converges to one and the final analytic perturbations can be chosen arbitrarily small at each index. Compact subsets inside the limiting open cavity remain inside the void.

For each fixed \(t\ge0\), all fixed-index eigenvalues of (3) on \(W_j\) converge to the corresponding all-Dirichlet eigenvalues of \(C\). For the upper bound use smooth interior test spaces compact in \(C\), with zero outer trace. For the lower bound extend eigenfunctions by zero across the inner material into the fixed \(A\). We have \(R_\ell\le-1/L\) and \(I_\ell\le t\) on the outer sphere; in particular the negative part of the *boundary form* is bounded uniformly by a constant times the squared outer \(L^2\) trace, including for \(\phi>\pi\). Compactness of this trace on \(H^1(A)\) gives uniform coercivity after adding a fixed volume \(L^2\) term, independently of \(j\). Orthogonal first eigenfunctions at bounded energy converge along a subsequence strongly in \(L^2(A)\) and in outer \(L^2\) trace, weakly in \(H^1(A)\). Their limits vanish off \(\bar C\) by the measure assumption and strong \(L^2\) convergence, and belong to \(H^1_0(C)\) since \(C\) is smooth and compactly inside \(A\). The outer traces converge to zero; the bounded negative part of the boundary form cannot affect the lower limit. The usual min–max argument on the limiting orthonormal spans gives the lower bound. At \(k_*-\varepsilon>0\) the two relevant mixed eigenvalues therefore eventually exceed \((k_*-\varepsilon)^2\), while at \(k_*\) both are strictly less than \(k_*^2\) by (4). Crossing with multiplicity and (2) finish the proof.
