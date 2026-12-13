# The sign of the continued Green root on an actual plane-wave zero wall

## Statement

Fix one original admissible sound-soft obstacle \(A\), its actual fluid field \(U=p+s\) for \(p=e^{ikd\cdot x}\), the material-outward conormal \(q=\partial_\nu U\) on its full connected boundary \(\Gamma\), and its FF4 far field \(F\). Define the entire function
\[
 E(z)=2e^{ikd\cdot z}+\frac{ik}{8\pi^2}\int_{S^2}F(\omega)e^{ik\omega\cdot z}\,d\sigma(\omega).
\]
The trace of \(E\) cannot vanish identically on any nonempty real smooth two-dimensional patch, including any open portion of the actual boundary of an original competitor. For a pair with equal data it is exactly the same function \(E\) for both.

Let \(M\subset\mathbb C^3\) be a connected smooth complex hypersurface carrying an open real-analytic surface patch \(P\subset M\cap G_A\), of real dimension two, on which \(U=0\). The real patch lies in \(\mathbb R^3\). Restrict \(M\) to the component through \(P\) of the region
\[
          (z-y)\cdot(z-y)\ne0 \quad\hbox{for every }y\in\Gamma .
\]
The dot is bilinear. A path in this restriction starting on \(P\) has well-defined analytic continuation of the actual Green roots and the vanishing wall trace. Any loop based on \(P\) has even winding of \((z-y)\cdot(z-y)\) around zero, for **every** \(y\in\Gamma\). More generally, if a path ends on a second real-analytic patch of \(M\cap G_A\) where the physical \(U\) vanishes, it returns the positive physical root there for every \(y\). Only real patches in the actual fluid are used for this path assertion. For a nested matched pair the enclosing wall supplies such patches at its regular analytic germs; an exposed patch of a crossing competitor can be used in the same way whenever it satisfies the hypotheses.

## Proof

The whole-space extension by zero of \(U\) gives in the original exterior
\[
  U(x)=p(x)-\int_\Gamma \frac{e^{ik|x-y|}}{4\pi |x-y|}q(y)\,dS_y,\qquad
  F(\omega)=-\int_\Gamma e^{-ik\omega\cdot y}q(y)\,dS_y .
\]
Indeed the distributional Helmholtz operator of the zero extension is \(q\,\delta_\Gamma\); the outgoing fundamental solution has right-hand side \(-\delta\). Subtracting the two representations leaves an entire outgoing solution and therefore zero. In the complex target write \(Q_y(z)=(z-y)\cdot(z-y)\). For a local branch \(r=\sqrt{Q_y(z)}\), write \(K_\pm=e^{\pm ikr}/(4\pi r)\). The difference \(K_+-K_-=i\sin(kr)/(2\pi r)\) is entire in \(Q_y\). The spherical integral formula for \(\sin(kr)/r\) extends by analyticity, giving
\[
  \int_\Gamma (K_+-K_-)q\,dS
       =-\frac{ik}{8\pi^2}\int_{S^2}F(\omega)e^{ik\omega\cdot z}\,d\sigma(\omega).
\]
Consequently the two root signs of the whole physical source give, near any real exterior point, the two holomorphic fields \(U\) and \(E-U\). This identity concerns a common reversal of every root.

For completeness, suppose \(E\) vanished on a smooth real surface patch. Divide by two to write \(H=p+H_g\), where \(g=ik F/(16\pi^2)\) is smooth. Write \(z=b+\lambda d\), \(b\in d^\perp\) real, \(\lambda=s+it\), and \(H^\sharp(z)=\overline{H(\bar z)}\). At \(t=-T\), the error from the atom after normalization by \(e^{-kT}\) is uniformly bounded by \(\int |g(\omega)|e^{-kT(1-\omega\cdot d)}d\sigma\to0\). Hence \(H\) does not vanish for \(t<-T_0\), and \(H^\sharp\) does not vanish for \(t>T_0\). On the bounded intervening strip the smooth angular integral decays uniformly as \(|b+sd|\to\infty\). For instance the weights \(e^{-kt\omega\cdot d}g(\omega)\) are compact in \(L^1\); approximate a finite net by spherical harmonics and use the fixed-order spherical Bessel decay. The plane is bounded away from zero on the strip. The simultaneous zero set of the two phases in \(\mathbb R^2_b\times\mathbb C_\lambda\) is compact.

Its projection is locally real analytic. At each real \(b_0\), neither whole \(\lambda\)-slice is identically zero. Choose a circle \(|\lambda|=R\) enclosing all the common roots over real bases and free of the individual zeros at \(b_0\). For \(b\) in a complex neighborhood the counts and power sums of individual interior roots are given by the argument principle. The associated two monic root polynomials have holomorphic coefficients. Their resultant, with a root-free polynomial equal to \(1\), cuts out exactly the common-root projection at real \(b\). If that compact projection contained an open set, every closure point of its interior would have an identically vanishing local resultant by the real analytic identity theorem. Its interior would be open and closed in the whole real \(b\)-plane, a contradiction. Thus any real zero patch would have \(d\) tangent everywhere and contain a straight segment parallel to \(d\). The corresponding entire slice would vanish identically, also impossible. This proves the claimed trace assertion.

Start the physical square roots with \(r_y=|x-y|>0\) at a base point \(x\in P\). The compact image of any one path and the compact source \(\Gamma\) give a positive lower bound on \(|Q_y|\) along that path. Finite local continuation discs and their root choices give a jointly continuous family of roots in \(y\), holomorphic locally in the target. Equivalently lift \(Q_y\) along the path using the double cover of \(\mathbb C^*\). Uniform local bounds allow the source integral to be continued under the integral sign. On the first complex germ the restricted trace vanishes because \(P\subset\mathbb R^3\) is totally real of the maximal dimension two in \(M\); in real-analytic parameters the identity follows by two successive one-variable continuations. The zero trace continues along \(M\) by the analytic identity theorem.

At a real terminal point, the returned root divided by the physical positive root is in \(\{1,-1\}\) continuously as a function of \(y\). Connectedness of the full source wall makes the sign the same for all \(y\). A negative return would make \(E-U\) vanish on the terminal real patch on which \(U\) also vanishes, contrary to the trace assertion. This rules out a negative return and, for loops, gives the asserted winding parity by the elementary square-root covering criterion. The argument selects the root along any of the stated paths. Existence of such a path to an incompatible end is a further geometric question.

The historical C143 packet001 gives the root reversal and entire defect for the corresponding original source convention and excludes a returned zero patch on one specified quartic using an explicit complex curve. The calculation above keeps FF4 and applies the two-phase projection argument to arbitrary smooth real patches.
