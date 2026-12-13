# Two Cauchy transforms on an exact comparison shell recover its phase winding and measured angular amplitude

## Statement

Suppose at an arbitrary prescribed \(k>0,d\in S^2\) two distinct original smooth sound-soft CB obstacles have the same complete complex FF4 for the single unit wave \(p_d=e^{ikd\cdot x}\), and \(\overline A\Subset B\). Allow arbitrary topology of both connected solids, their complete connected smooth walls and their connected own exteriors. Write \(W=B\setminus\bar A\), \(U=U_A|_{\bar W}\) for the actual physical total, and \(F(\theta)\) for the common measured column in direction \(\theta\), with \(s(r\theta)=e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). At **every observation direction** \(\theta\in S^2\) put
\[
       Z=e^{-ik\theta\cdot x}U,\qquad \Omega_\theta=Z(\bar W)\subset\mathbb C .
\]
For \(\lambda\notin\Omega_\theta\), follow any continuous real path in \(\bar W\) from the inner to the outer wall. Its \(Z\)-image starts and ends at zero. Its integer winding \(m=m_\theta(\lambda)\) about \(\lambda\) is the same for every such path and is zero in the unbounded complementary component. Both exact complex identities
\[
 \int_W\frac{\nabla Z\cdot\nabla Z}{Z-\lambda}\,dx=-2\pi i\,mF(\theta),\qquad
 \int_W\frac{\bar Z\,\nabla Z\cdot\nabla Z}{Z-\lambda}\,dx
                 =-2\pi i\,m\lambda\,\overline{F(\theta)}                 \tag{1}
\]
hold. The numerator dot product in (1) is bilinear. The associated real radial energy is
\[
 \int_W\!\left|\nabla |Z-\lambda|\right|^2 dx
          = k^2\!\int_W |U|^2dx-2\pi m\,\Im\{\bar\lambda F(\theta)\}.    \tag{2}
\]
In particular off the compact image, two different bounded gaps have equal normalized complex integral values in the first formula exactly when they have equal winding, provided \(F(\theta)\ne0\). In the unbounded gap the radial energy equals half of the full demodulated energy independently of the shift. All the complex moment conditions
\[
  \int_W Z^j\,(\nabla Z\cdot\nabla Z)\,dx=
  \int_W \bar Z Z^j\,(\nabla Z\cdot\nabla Z)\,dx=0,\qquad j=0,1,\ldots
\]
are included. On every nonempty open subset of the shell the image of \(Z_d=e^{-ikd\cdot x}U\) contains an open planar set.

There is also an expression using only a scalar weight fixed by the geometry. Let \(\eta\) be the harmonic condenser potential on \(W\), zero on the inner wall and one on the outer wall. Then
\[
 F(\theta)=-2ik\int_W e^{-ik\theta\cdot x}U(x)\,\theta\cdot\nabla\eta(x)\,dx,\qquad
 |F(\theta)|^2\le4k^2\|U\|_{L^2(W)}^2
              \int_W|\theta\cdot\nabla\eta|^2dx.                         \tag{3}
\]
At \(\theta=d,\lambda=1\), if \(s_A\) has no zero on the closed shell, (2) concerns the actual scattered amplitude \(|s_A|\), and the optical theorem gives \(\Im F(d)=k\|F\|_2^2/(16\pi^2)>0\). The formulas are necessary identities for exact strict nesting, with no assertion that a winding is nonzero or that a shell exists.

## Proof

The shell is connected. A path in the connected exterior of \(A\) from any shell point to infinity reaches a collar of \(\partial B\) before leaving \(B\); the inside collar of the connected \(\partial B\) can be chosen disjoint from \(\bar A\) and is connected. The outer exterior is the whole unbounded common fluid. Rellich and continuation identify \(U_A=U_B\) there. Since \(\partial B\) lies in the genuine open fluid of \(A\), its trace of \(U_A\) is zero and its derivative from the shell along the material-outward normal equals the true exterior conormal of \(U_B\). \(U\) is smooth on the closed shell and satisfies Helmholtz with zero values on *both* walls. The outward normal of \(W\) on its outer wall points out of \(B\). Zero extension of \(U_B\) into \(B\) and the outgoing free-space Green function yield
\[
       \int_{\partial B} e^{-ik\theta\cdot x}\partial_{\nu_B}U_B\,dS=-F(\theta)
\]
for every observation direction, also for the inner body's own outer conormal. This only uses the column actually measured for \(p_d\). The demodulation at \(\theta\) changes the expression being integrated, not the illumination of the shell. In \(W\)
\[
      Z|_{\partial W}=0,\qquad
      \Delta Z=-2ik\,\theta\cdot\nabla Z,\qquad
      \operatorname{div}(\nabla Z+2ik\theta Z)=0 .
\]
On the outer wall, \(\int\partial_\nu Z=-F(\theta)\); the divergence formula and the zero trace give its negative on the inner wall in the shell orientation. To obtain (3), integrate \(\eta\Delta Z\) by parts. The term \(\int\nabla\eta\cdot\nabla Z\) vanishes since \(\Delta\eta=0\) and \(Z=0\) on both boundaries. Integration with the constant vector \(\theta\) gives
\(\int_{\partial B}\partial_\nu Z
=2ik\int_W Z\,\theta\cdot\nabla\eta\), followed by Cauchy–Schwarz.

Extend \(Z\) continuously by zero on \(\bar A\) and off \(B\). For \(\lambda\notin\Omega_\theta\) we have \(\lambda\ne0\), and \((Z-\lambda)/(-\lambda)\) is a continuous map on all simply connected \(\mathbb R^3\) into \(\mathbb C^*\). Take its continuous complex logarithm \(L\), normalized to zero on the connected inner material. It equals \(2\pi i m\) on the connected outer fluid, with the integer precisely the path winding specified above. It is smooth up to the shell walls on their own side and \(\nabla L=\nabla Z/(Z-\lambda)\). The winding is locally constant in \(\lambda\) off the compact image and vanishes for all sufficiently large \(|\lambda|\). Both \(\int_W\nabla Z\) and \(\int_W\nabla L\) vanish by the divergence formula componentwise; each closed smooth boundary has zero total unit normal, and each boundary trace is constant.

Pair the divergence-free field \(\nabla Z+2ik\theta Z\) bilinearly with \(\nabla L\). Its integral equals \(-2\pi i\,m F(\theta)\) by the wall values. Moreover \(Z\nabla L=\nabla Z+\lambda\nabla L\) has zero integral. This proves the first formula in (1) with the stated sign. Conjugation gives a second divergence-free field \(\nabla\bar Z-2ik\theta\bar Z\) with outer flux \(-\overline{F(\theta)}\), thus
\[
     \int_W(\nabla\bar Z-2ik\theta\bar Z)\cdot\nabla L
                      =-2\pi i\,m\overline{F(\theta)} .                 \tag{4}
\]

The physical bilinear current
\[
    \bar U\nabla U-U\nabla\bar U=\bar Z\nabla Z-Z\nabla\bar Z+2ik\theta|Z|^2
\]
is divergence free and zero on the shell boundary. Its pairing with \(\nabla L\) therefore integrates to zero. Using \(Z/(Z-\lambda)=1+\lambda/(Z-\lambda)\) gives
\[
 \int_W \bar Z\,\frac{\nabla Z\cdot\nabla Z}{Z-\lambda}
 = \int_W (|\nabla Z|^2-2ik\bar Z\,\theta\cdot\nabla Z)
       +\lambda\int_W(\nabla\bar Z-2ik\theta\bar Z)\cdot\nabla L .
\]
The first integral on the right is zero by Green's identity for \(Z\) and its zero trace, and (4) proves the second formula in (1). Expanding both transforms in \(1/\lambda\) in the unbounded component at infinity, with uniform convergence for \(|\lambda|>\max|Z|\), proves the moment identities.

For nonzero \(\zeta=Z-\lambda\) the elementary pointwise identity is
\[
    |\nabla|\zeta||^2=\tfrac12|\nabla Z|^2+
             \tfrac12\Re\!\left(\frac{\bar Z-\bar\lambda}{Z-\lambda}
                                       \nabla Z\cdot\nabla Z\right).
\]
One has \(\int_W|\nabla Z|^2=2k^2\int_W|U|^2\). Indeed the physical Dirichlet eigenfunction has \(\int|\nabla U|^2=k^2\int|U|^2\), while the real current \(\Im(\bar U\nabla U)\) is divergence free, vanishes on both walls and has zero integral vector, by applying the divergence theorem to its product with each Cartesian coordinate. Substitution of both expressions (1) in the last pointwise identity now gives (2). On the actual plane direction, \(e^{ikd\cdot x}(Z-1)=s_A\); nonzero measured amplitude and the stated forward optical identity follow from the physical unitary normalization or exterior Green flux.

Finally \(Z_d=1+e^{-ikd\cdot x}s_A\) is real analytic on the connected actual fluid of \(A\). If its real differential into \(\mathbb C\) had rank at most one on an open subset, all its real \(2\times2\) minors would vanish everywhere there by analytic continuation throughout the fluid. Where \(F(\omega)\ne0\) and \(r\) is large, rank at most one would make the gradients of \(\log|s_A|\) and the local argument of \(e^{-ikd\cdot x}s_A\) parallel. On compact angular patches avoiding zeros, differentiating the actual compact-source expansion gives
\[
   r\nabla\log|s_A|(r\omega)=-\omega+\nabla_{S^2}\log|F(\omega)|+O(r^{-1}),
 \qquad
   \nabla\arg(e^{-ikd\cdot x}s_A)(r\omega)=k(\omega-d)+O(r^{-1}).
\]
The differentiated errors follow by expanding the free kernel on the compact wall in powers of \(1/r\); factoring \(e^{ikr}/r\) gives a smooth angular leading coefficient with a differentiable expansion. For \(\omega\ne d\) in such a patch, parallelism in the limit and the dot product with \(\omega\) force
\(\nabla_{S^2}\log|F|=\pi_{\omega^\perp}d/(1-d\cdot\omega)\).
Thus \((1-d\cdot\omega)^2|F(\omega)|^2\) is constant on a nonempty angular open patch. It is real analytic on the entire connected sphere, so must be constant everywhere, vanishing at \(\omega=d\). This contradicts \(F\not\equiv0\), which holds because an outgoing zero far field cannot cancel the unit plane on a nonempty wall. Full rank therefore occurs in every open fluid patch and gives the asserted planar interior by the submersion theorem.
