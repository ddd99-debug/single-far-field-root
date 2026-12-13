# Local phase, phase speed and phase Laplacian in a true single-plane experiment

## Statement

Let \(D\) be any original smooth sound-soft obstacle, of arbitrary topology, and \(U=e^{ikd\cdot x}+s\) its total field in its connected exterior for the prescribed unit plane and the outgoing Sommerfeld condition. Where \(U\ne0\), choose any local real branch \(\psi=\arg U\). Fix any \(c\in\mathbb R^3\) and consider
\[
            X_c=\psi-c\cdot x,\qquad
            A=|\nabla\psi|^2-k^2,\qquad B=\Delta\psi .                 \tag{1}
\]
For every nonempty open set of the nonzero physical field, each of the three pairs among \(X_c,A,B\) has differential of rank two on a relatively open dense subset. The differential of the full triple has rank three on such an open dense subset except in the following exact case:
\[
       c\in\mathbb R d
       \quad\text{and}\quad
       D\text{ is invariant under rotations about an axis parallel to }d .
                                                                    \tag{2}
\]
In case (2) the full rank is at most two everywhere and equals two on an open dense subset. The zero vector and the specifically demodulated choice \(c=kd\) are included.

Suppose a proposed free-boundary construction produces an exact second original zero wall for this experiment. If the three quantities (1) depend smoothly on only two local real coordinates on any open fluid subset, then (2) holds, and both obstacles are bodies of revolution about the same line. Any local ansatz forcing *one pair* in (1) to have rank at most one is impossible, even with axial geometry. This includes harmonic phase on an open set, a phase speed depending just on the phase, or one scalar relation with nonzero differential between phase speed and phase Laplacian. No assumption on the behavior of the phase at vortices or on the topology of the region is needed.

These conditions test an open part of the true fluid, including the interior of a hypothetical strict comparison shell. A regular zero surface alone supplies the surface identities below. It does not force a rank deficiency of the triple in a surrounding open set. The unrestricted existence of an exact second wall remains open.

## Proof

**Propagation to the physical far field.** Set \(b=\nabla\psi=\operatorname{Im}(\nabla U/U)\). Its entries, \(A,B\), and their spatial derivatives are real-analytic rational expressions in \(U,\bar U\) and their derivatives, with denominators powers of \(|U|^2\). The Jacobian for the three functions and each component of a two-function Jacobian has the same property, because \(dX_c=b-c\). A fixed integer power of \(|U|^2\) makes each such expression real analytic on the entire connected own exterior. Vanishing on one true open subset therefore propagates to the far exterior, even through components separated by zeros of \(U\). This step does not continue a chosen value of the phase angle itself.

Write \(r=|x|,\ \omega=x/r,\ \mu=d\cdot\omega,\ \tau=kr(1-\mu)\). The physical compact-boundary Green representation gives for real \(r\) sufficiently large
\[
 U=e^{ikd\cdot x}\bigl[1+r^{-1}e^{i\tau}a(\omega,r^{-1})\bigr],
       \qquad a(\omega,0)=F(\omega)/(4\pi).
\]
The amplitude is smooth at \(r^{-1}=0\) with all angular derivatives. Indeed the Green distance is \(r(1-2r^{-1}\omega\cdot y+r^{-2}|y|^2)^{1/2}\) with \(y\) on a fixed compact wall. Subtracting \(r\) in the phase, expanding the positive root at \(r^{-1}=0\) and differentiating under the integral gives this assertion. The complete physical column \(F\) is nonzero by Rellich and the nonvanishing incident plane on the wall. It extends holomorphically to the complex quadric \(Q=\{z\in\mathbb C^3:z\cdot z=1\}\) by the Fourier integral of the compact conormal.

Let \(a_0(\omega)=a(\omega,0)\), \(H=2k^2(\mu-1)\), and \(Z=A+iB\). In distant directions on a compact angular chart with \(\mu\ne1,\ a_0\ne0\), take the branch asymptotic to \(kd\cdot x\). Direct differentiation of the logarithm gives
\[
\begin{split}
  \psi-kd\cdot x
     &=r^{-1}\operatorname{Im}(a_0e^{i\tau})+O(r^{-2}),\\
  b &=kd + k(\omega-d)\,r^{-1}\operatorname{Re}(a_0e^{i\tau})
                       +O(r^{-2}),\\
  Z &=r^{-1}e^{i\tau}H a_0+O(r^{-2}).                               \tag{3}
\end{split}
\]
For the last identity the squared speed has linear correction \(2k^2(\mu-1)\operatorname{Re}(a_0e^{i\tau})/r\), and \(\Delta\psi\) has correction \(-k^2|\omega-d|^2\operatorname{Im}(a_0e^{i\tau})/r\). All remainders after removal of their indicated powers are smooth bounded functions of \(\omega,\tau,r^{-1}\), periodic in the independent fast variable \(\tau\), with uniform bounds for any fixed derivatives in those arguments. This follows by differentiating the initial exact representation; spatial differentiation of the fast variable gives \(k(\omega-d)\).

**An angular transport law.** First take \(v=kd-c\ne0\). Suppose that the differential of the triple in (1) loses rank on an open set. By propagation the Jacobian vanishes in the far exterior. There \(Z\ne0\) on the chosen angular chart, so one can replace \(A,B\) by \(\arg Z,|Z|\) without changing rank. Writing \(L=|H a_0|\), (3) gives
\[
 |Z|=L/r+r^{-2}J(\omega,\tau,r^{-1}),\qquad
 \nabla\arg Z=k(\omega-d)+O(r^{-1}),
\]
where \(J\) and its derivatives in the independent variables are bounded. Hence
\[
  \nabla |Z|=r^{-2}
       [\,\nabla_{S^2}L-L\omega+k(\omega-d)J_\tau\,]+O(r^{-3}).
\]
Also \(\nabla X_c=v+O(r^{-1})\). In the determinant the fast remainder \(J_\tau\) has direction \(\omega-d\) and makes zero contribution in the leading row product. Multiplication by \(r^2\) and passage to infinity give
\[
          w\cdot(\nabla_{S^2}L-L\omega)=0,\qquad
                       w=v\times(\omega-d).
\]
Put \(s_0=w\cdot\omega=w\cdot d\), \(w_T=w-s_0\omega\). Since \(L\) is a positive constant times \((1-\mu)|F|\), and \(w_T\cdot\nabla_{S^2}(1-\mu)=-(1-\mu)s_0\), it follows that
\[
     w_T\cdot\nabla_{S^2}I=4s_0 I,\qquad I=|F|^2 .                  \tag{4}
\]
The real-analytic equation extends to all \(\omega\), including zeros of \(F\).

**Why the angular transport can only be a rotation.** Let \(u=-v\times d\), so
\[
      w_T=v\times\omega+u-(u\cdot\omega)\omega,\qquad s_0=u\cdot\omega .
\]
This is a conformal vector field of the sphere with divergence \(-2s_0\). Its flow is explicit using the real \(4\times4\) matrix
\[
       L_0=\begin{pmatrix}0&u^T\\ u&[v]_\times\end{pmatrix},
                         \qquad [v]_\times z=v\times z .
\]
The exponential preserves the Lorentz form \(-t^2+|x|^2\). Apply it to \((1,\omega)\) at time \(s\) and write the coordinates as
\((a_s+b_s\cdot\omega,\ c_s+D_s\omega)\). Division of the spatial vector by the positive time gives the direction map \(M_s\omega\); differentiation gives precisely \(w_T\). Its surface Jacobian is \((a_s+b_s\cdot\omega)^{-2}\). Indeed the Lorentz norm of \((0,h)\) for \(h\perp\omega\) is preserved, and its image decomposes as a multiple of the null output direction plus the time component times \((0,dM_s h)\), the latter Lorentz orthogonal to the null direction. Equation (4), integrated along this flow using its divergence, is
\[
 I(\omega)=(a_s+b_s\cdot\omega)^{-4}
       I\!\left(\frac{c_s+D_s\omega}{a_s+b_s\cdot\omega}\right).       \tag{5}
\]
If \(u\ne0\), then \(b_s=su+O(s^2)\ne0\) for a small nonzero fixed time. The physical intensity has the holomorphic extension \(I(z)=F(z)\overline{F(\bar z)}\) on all of \(Q\). Pick a real \(\omega_0\) where \(I\ne0\) that is not parallel to \(b_s\). Let \(h=e+if\) for orthonormal real tangent vectors \(e,f\) at that point. Then \(h\cdot h=h\cdot\omega_0=0\) and \(b_s\cdot h\ne0\). The whole line \(z(\xi)=\omega_0+\xi h\) lies on \(Q\). Equation (5) holds as a complex identity near \(\omega_0\) by uniqueness from the maximally totally real sphere and then along this line away from the one possible finite denominator zero. As complex \(\xi\to\infty\), the fractional argument tends to the finite point \(D_s h/(b_s\cdot h)\) of \(Q\). The right hand side therefore tends to zero as \(O(|\xi|^{-4})\). The left hand side is entire in \(\xi\); boundedness and Liouville's theorem force it to vanish identically, contradicting \(I(\omega_0)\ne0\).

Thus \(u=0,\ v\parallel d\), and \(w_T=v\times\omega\) generates an ordinary rotation around \(d\). Equation (4) says \(I\) is invariant under that rotation. The independently checked [finite-azimuthal-intensity symmetry theorem](./finite-azimuthal-scattering-intensity-and-symmetry-recovery.md) applied with \(e=d\) then makes the actual material a body of revolution about a line parallel to \(d\). This use requires only its azimuthal-degree-zero case. The proof and native conclusion are bound in [the original symmetry verification](./azimuthal-intensity-body-symmetry-review-01/binding.json).

**The incident phase subtracted exactly.** For \(c=kd\) the leading vector \(v\) vanishes, so (4) cannot be inferred from the preceding determinant. Work on \(-1<\mu<1\) using \((\tau,\mu,\varphi)\) as independent far coordinates, with azimuth \(\varphi\) around \(d\). Define
\[
 R=k(1-\mu)|a_0|>0,\qquad t=\tau+\arg a_0(\mu,\varphi).
\]
Equation (3) gives the leading vector for \((X_{kd},A,B)\) as
\[
      \tau^{-1}(R\sin t,\ HR\cos t,\ HR\sin t).
\]
The remainders and their first derivatives in these three coordinates are \(O(\tau^{-2})\) at fixed chart. In particular differentiating with respect to \(\mu\) here holds the fast phase \(\tau\) fixed. Multiplying the Jacobian by \(\tau^3\) gives, up to \(O(\tau^{-1})\), the Jacobian of the vector in parentheses without its common prefactor. The derivative of \(\tau^{-1}\) contributes only to the smaller error. Since its third entry is \(H\) times its first, its differential determinant, up to sign, is
\[
                  H H' R^2\sin t\,\partial_\varphi R .
\]
This follows by first taking the wedge in coordinates \(t,R,\mu\) and then using \(\partial_\tau t=1\). For any fixed direction the phases \(t=\pi/2\) modulo \(2\pi\) occur along a sequence tending to infinity. An identically vanishing Jacobian thus gives \(\partial_\varphi |F|=0\) throughout the nonzero charts, hence rotational invariance of \(I\) on the full sphere. The same symmetry theorem yields (2).

Conversely, if (2) holds, rotation around the actual axis preserves the imposed plane, so uniqueness of the exterior problem makes the total field rotation-invariant. Subtraction of \(c\cdot x\) with \(c\parallel d\) has the same invariance. On any physical patch off the axis the three functions depend on at most the axial and radial coordinates; local phase branches differ only by constants. The asserted rank bound extends to regular points on the axis by continuity.

**Independence of each pair.** If \(dA\wedge dB\) vanished on an open set, the triple would lose rank there for every \(c\), contrary to what was just proved for a \(c\) not parallel to \(d\). For \(v=kd-c\ne0\), choose a far direction with \(F\ne0,\ \omega\ne d\) and \(\omega-d\) not parallel to \(v\); such directions form a nonempty open set. To order \(1/r\), the gradients of \(A\) and \(B\) in (3) are real multiples respectively of
\(-(\omega-d)\sin(\tau+\arg a_0)\) and \((\omega-d)\cos(\tau+\arg a_0)\), with nonzero common magnitude factor. On suitable radial sequences each is transverse to \(\nabla X_c\to v\). By the earlier analytic propagation neither \(dX_c\wedge dA\) nor \(dX_c\wedge dB\) can vanish on an open set.

For \(c=kd\) fix a nonzero chart as before. The leading \((\tau,\mu)\) minor of \((X_{kd},B)\), after multiplication by \(\tau^2\), is \(H'R^2\sin t\cos t\) up to sign and \(O(\tau^{-1})\). For \((X_{kd},A)\) the normalized minor, on sequences with \(t=0\) and \(t=\pi/2\) modulo \(2\pi\), limits respectively to \(R(HR)_\mu\) and \(HR R_\mu\). Terms from the \(\mu\)-derivative of \(\arg a_0\) cancel in the determinant. The latter two limits cannot both vanish since \(R>0\) and \(H'=2k^2\ne0\). This proves pairwise independence also for this exceptional carrier. Real analyticity yields the relatively open dense assertions. When two true data columns coincide, the observed rotational intensity implication applies separately to both. The full complex data recover the same transverse axis location: for an axially symmetric body shifted by \(o_\perp\) its column is \(e^{-ik\omega\cdot o_\perp}\) times a function of \(\mu\), up to an irrelevant constant phase. Two distinct transverse shifts cannot give the same azimuthal dependence on a nonzero nonpolar latitude.

**The free surface and a check on the scope.** At a regular analytic Dirichlet sheet choose signed normal distance \(t\), with \(H_\Gamma=\operatorname{div}\nu\) and nonzero physical conormal \(q=\partial_tU|_{t=0}\). Dividing \(U\) by \(t\) gives a nonzero analytic germ and an extended local phase \(\vartheta=\arg(U/t)\). Its gradients and Laplacian are those of \(\psi\) on both sides. In normal coordinates the Helmholtz equation is \(U_{tt}+H_tU_t+\Delta_{\Gamma_t}U+k^2U=0\). The first two normal recursions give
\[
 U=tq-\tfrac12 H_\Gamma t^2q+
  \tfrac16 t^3\big[(H_\Gamma^2-\partial_tH_t|_0-k^2)q-\Delta_\Gamma q\big]
  +O(t^4).
\]
Writing \(\theta=\arg q\), one obtains on the sheet
\[
  \partial_\nu\vartheta=0,\qquad
  |\nabla\vartheta|^2=|\nabla_\Gamma\theta|^2,\qquad
  \Delta\vartheta=\tfrac23\big(\Delta_\Gamma\theta
                          -\nabla_\Gamma\log|q|\cdot\nabla_\Gamma\theta\big).
\]
Indeed \(\partial_{\nu\nu}\vartheta=-\operatorname{Im}(\Delta_\Gamma q/q)/3\). These are conditions on the sheet itself; the open-set rank conclusion requires more.

For an explicit double-wall check let \(P_1=x_1+i x_2\), \(P_2=x_1^2-x_2^2+i x_1x_3\). Both are homogeneous harmonic polynomials of their indicated degrees. Each free Helmholtz field \(j_\ell(kr)P_\ell(x)/r^\ell\) extends smoothly through the origin and vanishes on every positive zero sphere of its radial Bessel factor, with two independent real components on the shell between consecutive such spheres. For \(\ell=1\) the phase off the axis and radial zeros is the azimuth up to a constant, and its Laplacian is identically zero there. For \(\ell=2\), at \((1,1,1)\) the rows \(\nabla\arg P_2,\ \nabla|\nabla\arg P_2|^2,\ \nabla\Delta\arg P_2\) are
\[
                   (-2,2,0),\quad (-16,16,-16),\quad(20,-24,-4).
\]
They follow from \(\nabla\arg P_2=\operatorname{Im}(\nabla P_2/P_2)\) and \(\Delta\log P_2=-\nabla P_2\cdot\nabla P_2/P_2^2\). The determinant is \(128\). At \((a,a,a)\), \(a>0\), it is \(128a^{-7}\), so a point can be chosen strictly between any two consecutive positive radial zeros. Both are true two-sheet Helmholtz fields, illustrating that the geometric boundary conditions permit either rank behavior locally. Both decay at real spatial infinity and cannot be the prescribed coefficient-one plane plus an outgoing \(O(1/r)\) correction. The angular transport and its physical complexification are what enforce the additional classification for the original scattering problem.
