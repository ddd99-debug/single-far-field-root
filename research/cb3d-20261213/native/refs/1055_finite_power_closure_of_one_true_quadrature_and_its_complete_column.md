# Simultaneous closure of a physical quadrature and its complete far field at finite power

## Statement

Let \(K\) be a fixed original smooth housing in \(\mathbb R^3\) which contains three disjoint closed balls of radius \(\pi/k\) separated from one another and from its complete boundary by positive distances. Fix \(k>0,\ d\in S^2,\ p(x)=e^{ikd\cdot x}\) and a real phase \(\beta\). Use the FF4 convention \(s(r\theta)=e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\), spherical area, and \(b=k/(16\pi^2)\). Let \(\Sigma\) be any fixed smooth closed connected surface enclosing \(\bar K\) strictly. Write \(P=\Re(e^{i\beta}p)\). For a real exterior Helmholtz solution \(v\) on \(G_K=\mathbb R^3\setminus\bar K\) put
\[
 {\cal I}_\Sigma v(z)=\int_\Sigma\!
   \left[\Phi^+(z-y)\partial_\nu v(y)-v(y)\partial_{\nu_y}\Phi^+(z-y)\right]dS_y,
 \qquad \Phi^+(x)=e^{ik|x|}/(4\pi|x|),
\]
where \(\nu\) points out of the bounded side of \(\Sigma\). For \(F\in L^2(S^2;\mathbb C)\) define the entire Helmholtz field
\[
 H_F(z)=-ib\int_{S^2}e^{-ik\theta\cdot z}\overline{e^{i\beta}F(\theta)}\,d\theta .
\]
A pair \((v,F)\) belongs to the closure, in \(C^\infty_{\rm loc}(G_K;\mathbb R)\times L^2(S^2;\mathbb C)\) with strong angular norm, of
\[
       \big(\Re(e^{i\beta}U_C),F_C\big),\qquad \bar C\Subset K,
\]
over genuine smooth connected sound-soft CB bodies with connected entire boundary and connected own exterior, if and only if
\[
                {\cal I}_\Sigma v=P+H_F\quad\hbox{inside }\Sigma.                 \tag{1}
\]
Indeed it suffices to test (1) on any open ball on the bounded side. The same compatibility is necessary under only weak convergence of the columns in \(L^2\). For each \(v\) at most one \(L^2\) limit column is compatible. Consequently a real field approximable by genuine quadratures with uniformly bounded total scattered power admits an approximation with strong angular convergence to that unique column. The housing and the incident experiment remain fixed. The theorem concerns limiting pairs. Point evaluation of an arbitrary \(L^2\) column is not defined.

## Proof

For any outgoing field \(s\) smooth outside \(\bar K\), with FF4 pattern \(F_s\), apply Green's identity between \(\Sigma\) and a large sphere, placing \(z\) inside \(\Sigma\). The potential of an entire Helmholtz wave on the bounded side reproduces that wave. For outgoing \(s\) its interior potential vanishes because the Wronskian of two outgoing waves tends to zero at infinity. For \(\bar s\) the radial derivative of the incoming wave has leading factor \(-ik\), while that of the fundamental solution has \(+ik\). The product of their leading amplitudes is \(e^{-ik\theta\cdot z}\overline{F_s(\theta)}/(16\pi^2r^2)\). Thus the interior potential of \(\Re(e^{i\beta}(p+s))\) equals \(P+H_{F_s}\) with the factor displayed above. This argument requires only outgoing radiation, not passivity. Local \(C^1\) convergence and weak \(L^2\) convergence pass the identity to the limit. Entire continuation and injectivity of the Fourier transform of a finite measure on the sphere show that equal Herglotz germs have the same density, proving uniqueness of \(F\).

Now suppose (1) holds. Let \({\cal I}_\Sigma^{\rm out}v\) denote the same potential evaluated outside \(\Sigma\). The interior value minus exterior value of the potential is \(v\), and the difference of its normal derivatives is \(\partial_\nu v\), by the single- and double-layer jump relations for the displayed signs. Therefore the global exterior solution \(w=v-P-H_F\) agrees with \(-{\cal I}_\Sigma^{\rm out}v\) throughout the unbounded side of \(\Sigma\): the value and normal derivative agree on its exterior collar and uniqueness of elliptic Cauchy data and continuation apply. Thus \(w\) is an outgoing field on \(G_K\), with no boundary regularity imposed at \(\partial K\). In particular
\[
                  v=P+\Re w+\Re H_F.                                           \tag{2}
\]

We use two approximation facts with control of the outgoing pattern. First an arbitrary such \(w\) is a limit, locally smoothly on \(G_K\) and strongly in its far field, of finite complex linear combinations of outgoing point sources strictly inside \(K\). Take a small exterior smooth parallel surface \(\Gamma_\delta=\partial K^{+\delta}\). Traces on it of the point sources with poles in an interior ball of \(K\) span a dense complex subspace of \(H^{1/2}(\Gamma_\delta)\). An annihilating dual density gives a single-layer potential vanishing on that ball (conjugate the density if using the sesquilinear dual pairing). The kernel is symmetric in source and receiver, so the same outgoing potential vanishes throughout the connected bounded side by unique continuation. Continuity, exterior Dirichlet uniqueness and the normal-derivative jump give zero density. Approximation of the trace of \(w\) and continuous dependence for the fixed smooth exterior Dirichlet problem then give convergence in all desired compact seminorms outside \(\Gamma_\delta\) and in the far field. Let \(\delta\downarrow0\) along an exhaustion. The two bases of convergence can be met on the same diagonal.

Second the real Herglotz wave \(\Re H_F\) has, around any fixed point \(o\) strictly inside \(K\), a real regular expansion in \(j_\ell(kr)Y_{\ell m}\) with real square-summable coefficients \(a_{\ell m}^h\). Indeed symmetrizing the \(L^2\) plane density by conjugation and antipodal reflection preserves \(L^2\). Translation multiplies that density by a unit phase, and the plane-wave addition formula with real orthonormal harmonics multiplies each harmonic coefficient by \(4\pi i^\ell\). Conjugate antipodal symmetry makes the regular coefficients real. Partial sums converge with every derivative on bounded sets by Cauchy–Schwarz and the factorial decay of \(j_\ell\). For each truncation replace \(j_\ell\) by \(h_\ell^{(1)}=j_\ell+i y_\ell\), using exactly the same real coefficients. This gives finite outgoing multipoles strictly inside \(K\) whose real parts are just the required partial sums. Their FF4 patterns converge strongly in \(L^2\) because the angular coefficient map from outgoing spherical amplitudes to FF4 is \(4\pi/k\) times an isometry.

Combine the two approximations in the rotated field \(e^{i\beta}p+s_n^{\rm rot}\). By (2) its real parts tend to \(v\) locally smoothly, and the outgoing patterns of \(e^{-i\beta}s_n^{\rm rot}\) converge strongly to some \(F'\). The necessity identity, valid also for these source fields, and the uniqueness of the density give \(F'=F\).

It remains to ensure exact flux and realization by true materials. For each fixed \(n\) expand its rotated outgoing correction outside a sphere about \(o\) containing the sources, with coefficients \(c_{\ell m}\). They decay factorially for this fixed \(n\) by the fixed-radius Hankel trace bound. In real spherical harmonics with axis \(d\) the rotated incident coefficients are \(A_{\ell0}=e^{i(\beta+kd\cdot o)}i^\ell\sqrt{4\pi(2\ell+1)}\), with other orders zero. Its total integrated flux is \(k^{-1}D_n\) with
\[
        D_n=\sum_{\ell,m}(|c_{\ell m}|^2+\Re(\bar A_{\ell m}c_{\ell m})).
\]
This follows from the two Hankel fluxes and cancellation of the pure plane terms degree by degree. Choose an arbitrarily high degree \(l\) of the parity with \(|\Re A_{l0}|\ge\sqrt{2\pi(2l+1)}\). Add a real coefficient \(x\) to \(c_{l0}\) satisfying \(x^2+(\Re A_{l0}+2\Re c_{l0})x=-D_n\). One real root tends to zero as \(l\to\infty\), with \(n\) fixed. The cost in far-field norm is \(4\pi|x|/k\). Its addition to the real part on any prescribed compact is \(x j_l(kr)Y_{l0}\) and tends to zero with all fixed derivatives. Implement it by a multipole at \(o\), and choose this degree after \(n\) to obtain an exactly zero-flux sequence preserving both convergences.

Each individual unrotated model is the physical plane plus an outgoing correction smooth at \(\partial K\); all its singular sources lie strictly inside \(K\). Apply the three-room theorem and its compact near-field consequence, included in the dependency, to this trace. The weak convergence with bounded total variation of the physical boundary traces for a fixed model gives simultaneous convergence on the finite list of compact exterior observations and in the far field by their smooth kernels. Choose a single true body per model along the desired diagonal. This completes the sufficiency proof. A bounded sequence of physical columns has weakly convergent subsequences in \(L^2\); the uniqueness and sufficiency just proved give the last conclusion.

