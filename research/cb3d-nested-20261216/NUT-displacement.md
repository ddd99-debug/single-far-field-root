# NUT. High transverse null translations of the complete shell resonance

This is a partial investigation for strict nesting at one fixed real \(k>0\). Use the physical axis, coordinates \(x,y,z\) with \(z=d\cdot x_{\rm physical}\), and \(\rho^2=x^2+y^2,\ t=\rho^2/2\). The transverse coordinates are centered on the common axis. In the hypothetical pure match the symmetry of the outer body follows from the rotation argument of R191 and R2467. In the arguments below both bodies are coaxial. They can meet or avoid the axis. The full three-dimensional measure in these coordinates is \(dt\,dz\,d\varphi\), and regularity on the axis is inherited from the three-dimensional fields.

Write \(\Omega=B\setminus\bar A\), \(E\) for the complete complex axial Dirichlet eigenspace at \(k^2\), \(R_D=\max_{\bar D}\rho\), and \(\Gamma_D=\partial D\). For \(\phi\in E\) take \(q_D=\partial_{\nu_D}\phi\) in the material-outward direction on each complete wall. Put
\[
 S_D q(x)=\int_{\Gamma_D}\frac{e^{ik|x-y|}}{4\pi|x-y|}q(y)\,dS_y,\quad
 P=\phi^0+S_A q_A=S_B q_B\quad\hbox{in }B .
\]
Here \(\phi^0\) is the compact zero extension. Distributionally \((\Delta+k^2)\phi^0=q_A\,dS_A-q_B\,dS_B\), so the layer identity follows by whole-space outgoing uniqueness. In particular \(P\) is a regular Helmholtz solution in \(B\), smooth up to the wall from the inside. It need not be entire. The linear map \(\phi\mapsto P\) is injective. If \(P=0\), the single layer on \(A\) is zero in \(A\) and has zero trace, hence it vanishes in the connected exterior by outgoing uniqueness, giving \(\phi=0\).

Use \(D=\partial_x+i\partial_y\), the generator of a complex null translation. On an axial function \(P\),
\[
             D^mP=(x+iy)^m\partial_t^m P,
\]
where this formula is local on \(\rho>0\). Let \(\mathcal T\) take Dirichlet data on \(\Gamma_A\) to the trace on \(\Gamma_B\) of its ordinary outgoing exterior solution. All maps here are on the fixed physical bodies. Define the pressure-dependent mismatch
\[
 d_m(\phi)= (D^m\phi)|_{\Gamma_B}
                  -\mathcal T\big((D^m\phi)|_{\Gamma_A}\big),\qquad m\ge1 .
\]
These traces use derivatives from the shell. By differentiating the wall-zero relation and the equation, the derivatives are determined by the actual pressures and wall geometry. More directly they can be computed from the single layers. We never assume an analytic motion through the inner wall. The pole tests in NOB-3 and NOB-5 concern related finite-order oblique systems. Here we estimate the actual two-wall mismatch at arbitrarily large order.

## NUT-01. Uniform recovery of the regular interior derivative

There are \(C_j,c_j>0\), independent of \(\phi\) and large \(m\), such that for \(V_m=D^mP\),
\[
 d_m=V_m|_{\Gamma_B}-\mathcal T(V_m|_{\Gamma_A}),\qquad
 \|d_m-V_m|_{\Gamma_B}\|_{C^j(\Gamma_B)}
                  \le C_j e^{-c_jm}\|V_m\|_{C^0(\Gamma_B)}.                \tag{1}
\]
In particular a *single* zero \(d_m=0\) at sufficiently high order already implies \(D^mP=0\) throughout \(B\). The converse holds at every order. The first conclusion also holds for every \(m>kR_B\), without increasing the threshold to absorb the constants in (1).

Indeed \(D^mS_A q_A\) is outgoing on the full exterior of \(A\), so its two traces cancel in the mismatch, proving the identity. In the interior of \(B\) the physical angular mode of \(V_m\) is \(m\). Thus
\[
 \Delta |V_m|^2=2|\nabla V_m|^2-2k^2 |V_m|^2
       \ge 2(m^2/R_B^2-k^2)|V_m|^2.
\]
This extends to the axis by smoothness. For \(m>kR_B\) the maximum principle gives the bound by the boundary maximum. On every ball of fixed small radius \(r>0\) centered in a compact neighborhood of \(\bar A\) inside \(B\), compare with the radial solution of \((\Delta-\alpha^2)w=0\) with that squared maximum as constant boundary data, where \(\alpha=\sqrt{2(m^2/R_B^2-k^2)}\). Its central value is the boundary constant times \(\alpha r/\sinh(\alpha r)\). Local fixed-frequency interior estimates on a smaller neighborhood give exponential smallness also of any fixed number of derivatives. The trace transfer \(\mathcal T\) is bounded from \(H^{1/2}(\Gamma_A)\) into every fixed \(C^j(\Gamma_B)\) by exterior well-posedness, strict separation and interior estimates. This proves (1).

For the exact threshold, if \(d_m=0\), the solution \(V_m\) in the shell and the outgoing solution with its trace on \(\Gamma_A\) differ by a homogeneous Dirichlet shell solution of angular order \(m\). It is zero by the energy inequality using \(m^2/\rho^2>k^2\). The regular interior field and the outgoing exterior solution now agree on an open overlap, producing an entire outgoing solution, necessarily zero.

For any \(m\) with \(D^mP=0\), the interior function on a small off-axis product neighborhood is a polynomial of degree \(<m\) in \(t\). The exact weighted equation is
\[
 2(tP_t)_t+P_{zz}+k^2P=0.
\]
It extends the polynomial coefficients by a triangular system of constant-coefficient ordinary differential equations to entire functions of \(z\). The resulting entire Helmholtz solution agrees with \(P\) throughout the connected \(B\) by uniqueness. Equivalently it is spanned by the first \(m\) latitude jets at each of the two poles of \(e^{ik\mu z}J_0(k\rho\sqrt{1-\mu^2})\). The jet of order \(j\) at either pole has a nonzero multiple of \(e^{\pm ikz}\) at degree \(t^j\), so descending induction on degree proves this assertion. In this case \(P-S_Aq_A\) is a genuine exterior total vanishing on both walls for this entire incidence and with the indicated outgoing correction, since \(S_Aq_A=S_Bq_B\) outside \(B\). The result does not single out the required \(p=e^{ikz}\) among these incidences.

## NUT-02. Exact type measured by the two actual banks

Set
\[
 \Theta(\phi)=\limsup_{m\to\infty}
        \big(m!\,\|d_m(\phi)\|_{C^0(\Gamma_B)}\big)^{1/m}.
\]
Then \(\Theta(\phi)<\infty\) if and only if \(P\) extends to a holomorphic Helmholtz solution on all of \(\mathbb C^3\) of exponential type, meaning a bound \(C e^{C\|X\|}\). When this holds write
\[
 P(t,z)=\sum_{n\ge0} a_n(z)\frac{t^n}{(n!)^2}.
\]
For **any** fixed \(z_0\in\mathbb C\),
\[
 \Theta(\phi)=R_B\,L(P),\qquad
 L(P)=\limsup_n\big(|a_n(z_0)|+|a_n'(z_0)|\big)^{1/n}.                   \tag{2}
\]
This covers type zero and uses no extension assumption on the original walls.

### Proof

If \(\Theta<\infty\), (1) gives the same value upon replacing the mismatch by \(V_m|_{\Gamma_B}\). For any real point \((\rho_*,z_*)\) in the interior with \(\rho_*>0\) and any \(H>\Theta\), the maximum principle and the interior estimate for \(\partial_zV_m\) give
\[
 m!\,\big(|\partial_t^mP(t_*,z_*)|
   +|\partial_t^m\partial_zP(t_*,z_*)|\big)
         \le C_{*,H}(H/\rho_*)^m,\qquad t_*=\rho_*^2/2 .               \tag{3}
\]
Absorb finitely many low indices into the constant. Both Cauchy data in \(t\) therefore extend to entire functions with expansions at \(t_*\) having denominators \((m!)^2\). Translating their expansions to \(t=0\) preserves the exponential bound on the normalized coefficients. Indeed for any such data \(F\) with \(b_n=n!F^{(n)}(t_*)\),
\[
 n!F^{(n)}(0)=\sum_{j\ge0}
        b_{n+j}\frac{n!}{(n+j)!}\frac{(-t_*)^j}{j!} .
\]
If \(|b_n|\le C L_0^n\) this is bounded by \(C e^{L_0|t_*|}L_0^n\) for every \(L_0>0\) to which the hypothesis applies.

Now solve \(a_n''+k^2a_n=-2a_{n+1}\) with these data at \(z_*\). With \(L_0=H/\rho_*\), use the sequence norm \(\sup_n |a_n|/L_0^n\) and the same norm for the first derivatives. The index shift has norm at most \(L_0\), so the constant-coefficient first-order system on this Banach space has an entire solution of norm \(O(e^{C|z-z_*|})\) by the exponential series. Its \(t\) expansion converges locally uniformly and gives a holomorphic solution of the exact axial equation. Since
\(\sum_{n\ge0}u^n/(n!)^2\le e^{2\sqrt u}\) for \(u\ge0\), substitution \(t=(x^2+y^2)/2\) gives an entire three-variable Helmholtz solution of exponential type. The initial values and axial derivatives agree in a real open annular patch on the plane \(z=z_*\); analytic Cauchy uniqueness and connectedness of \(B\) identify the result with \(P\). This proves the extension claim and \(L(P)\le H/\rho_*\) at every complex base height. Taking \(\rho_*\uparrow R_B\) and \(H\downarrow\Theta\) gives \(R_B L(P)\le\Theta\).

Conversely an entire axial solution of the stated type is entire in \((t,z)\). Expand in \(x+iy,x-iy\) at the origin and use rotational invariance to retain only equal powers. At any fixed complex height its value and first axial derivative are \(O(e^{C\sqrt{|t|}})\) by evaluating at \(x=\sqrt{2t},y=0\) and using a unit circle in \(z\) for the derivative. Cauchy estimates on radius \(n^2\) and \(n!\le n^n\) give \(L(P)<\infty\). At any height \(z_0\) take \(L_0>L(P)\). The same bounded-shift evolution gives bounds \(|a_n(z)|\le C L_0^n\) uniformly on the finite height range of \(B\). Indeed the sequence solution has the same two entire initial data and the Helmholtz recurrence gives identical analytic functions. Translation in \(t\) as above yields
\(m!|\partial_t^mP(t,z)|\le C' L_0^m\) there for bounded \(t\). Thus (1) gives \(\Theta\le R_B L_0\). Combining both directions proves (2) and its independence of base height. Replacing \(C^0\) in \(\Theta\) by any fixed \(C^j\) norm gives the same answer. The lower bound follows at once, and the upper bound for finite type follows from the convergent series, bounded axial evolution on a slightly larger compact range, and differentiating \((x+iy)^m\partial_t^mP\) at most \(j\) times. The resulting fixed powers of \(m\) do not affect the root.

## NUT-03. The exact cost of a smooth angular correction and its reversal

Suppose a genuine match has axial incident
\[
 I(t,z)=\int_{-1}^1 e^{ik\mu z}J_0(k\sqrt{2t(1-\mu^2)})\,d\alpha(\mu),
\]
with a finite complex measure \(\alpha\). The prescribed plane alone is \(\alpha=\delta_1\); a smooth correction \(h\) on the sphere contributes \(2\pi h(\mu)d\mu\). For its shell restriction \(\phi\), \(P=I\) by the physical single-layer formula. Then
\[
 \Theta(\phi)=\frac{k^2R_B}{2}
                \max_{\mu\in\operatorname{supp}\alpha}(1-\mu^2).          \tag{4}
\]
Use value zero for the zero measure. A smooth correction nonzero away from the poles makes every \(d_m\ne0\) for \(m>kR_B\), even though the actual defects go to zero faster than any fixed exponential. The same assertions hold for finite-order angular distributions on the latitude interval, allowing derivatives at its endpoints.

### Proof

Write \(s=1-\mu^2\), and let \(\alpha_0,\alpha_1\) be the pushforwards of \(\alpha,\mu\alpha\) respectively under this map. The initial coefficients in (2) are
\[
 a_n(0)=(-k^2/2)^n\langle\alpha_0,s^n\rangle,\qquad
 a_n'(0)=ik(-k^2/2)^n\langle\alpha_1,s^n\rangle.
\]
For a distribution with compact support in the interval, the same identities hold by differentiating its test profile. The whole incidence is of exponential type by standard finite-order estimates applied to the entire latitude profile. To see the endpoint bound directly, the Bessel series is entire in \(t,s\); on a fixed complex neighborhood of the latitude interval its modulus is at most \(e^{C\sqrt{|t|}}\), so the exponential factor in \(z\) and Cauchy estimates for finitely many latitude derivatives give the claim.

For every compact distribution \(\zeta\) supported in \([0,1]\), the root limsup of the absolute moments equals the right endpoint of its support, with zero assigned to the empty support. The upper bound follows by a cutoff of arbitrarily small support enlargement and finite-order bounds. If the root limsup were smaller, the Laurent series of \(\langle\zeta,(w-s)^{-1}\rangle\) at infinity would extend through a real interval containing that right endpoint. The two one-sided values agree there by continuation from the exterior on each side. Their difference in distributions is \(-2\pi i\zeta\), by convolution with the Poisson approximate identity; hence \(\zeta\) would vanish on that interval, a contradiction.

The union of the two pushforward supports has the same right endpoint as the image of the original support. Away from \(s=1\) the lifts \(\mu=\pm\sqrt{1-s}\) are separate and the two weights \(1,\mu\) have invertible two-by-two matrix. If an interval around \(s=1\) has both pushforwards zero, then the original distribution there can only be supported at \(\mu=0\). Such a distribution is a finite jet. Testing by powers of \(\mu^2\) and by \(\mu\) times those powers, cut off near zero, annihilates every one of its coefficients. This proves (4) without any positivity or absence of angular cancellations.

For the nonvanishing assertion, \(D^m I\) is the regular field for the angular illumination multiplied by \((ik\omega_+)^m\), where \(\omega_+=\omega_x+i\omega_y\). The multiplier does not vanish off the poles, so this entire field is nonzero by Fourier injectivity. The high-order conclusion of NUT-01 proves the claim. In fact \(d_m\) is exactly the trace on \(\Gamma_B\) of the actual inner total for this multiplied input, by (1). No extra measured data are being postulated.

For the R998 experiment \(p+Hh\) let \(\mu_0=\min\operatorname{supp}h>0\). Then
\[
 0<\Theta(\phi)=\tfrac12 k^2R_B(1-\mu_0^2)<\tfrac12 k^2R_B .
\]
By contrast, for a hypothetical genuine pure match all \(d_m(\phi)\) vanish. Its conjugate shell mode has incident measure \(\delta_{-1}\) plus the smooth reversed outgoing pattern with the usual nonzero normalization, by time reversal. The far pattern is analytic and nontrivial and therefore has support the full interval. This gives \(\Theta(\bar\phi)=k^2R_B/2\). For R998 this same maximal reversed type follows because the reversed smooth belt misses a neighborhood of the equator and the analytic nonzero outgoing pattern has full support. Thus the high-order size distinguishes the two orientations even though smallness without the factorial normalization would not exclude the mixed example.

## NUT-04. Exact finite triangular operator for an inner-only complex translation

Here use \(\mathscr E=\ker(-\Delta_{\Omega,D}-k^2)\) in **all** physical angular orders and its orthogonal splitting \(\mathscr E=\bigoplus \mathscr E_n\), where order \(n\) means \(e^{in\varphi}\). Thus \(\mathscr E_0=E\). Use a smooth real axial cutoff \(\chi\) equal to one near \(\bar A\) and zero near and beyond \(\Gamma_B\). For a small real transverse displacement \(\xi=(\xi_1,\xi_2,0)\), the diffeomorphism \(X\mapsto X+\chi(X)\xi\) pulls the Dirichlet Laplacian on the moved shell back to \(H(\xi)\) on \(H^2(\Omega)\cap H^1_0(\Omega)\) in a fixed \(L^2(\Omega)\). This is the scalar pullback, without density conjugation. Its coefficients are holomorphic functions of complex \((\xi_1,\xi_2)\) near zero, since the Jacobian is a perturbation of the identity and the coefficient formulas are algebraic with nonzero denominators. Set \(H_z=H(z,iz,0)\).

The cluster of \(H_z\) at \(k^2\) has a holomorphic trivialization \(J(z):\mathscr E\to\operatorname{ran}\Pi_z\) of its finite-dimensional spectral subspace, \(J(0)=I\), and in these coordinates
\[
 J(z)^{-1}(H_z-k^2)J(z)
       =K(z)=\sum_{j=1}^{2N} z^j K_j,\qquad
 K_j\mathscr E_n\subset\mathscr E_{n+j},\quad N=\lfloor kR_B\rfloor .   \tag{5}
\]
In particular the cluster remains at exactly \(k^2\) for small complex \(z\) with its algebraic multiplicity. Possible failures to preserve eigenvectors occur only through the finite triangular matrix, including genuine off-axis resonances. No analyticity of the physical wall is required.

To prove this, integrate the resolvent on a small circle about the isolated eigenvalue. The pullback is a holomorphic perturbation in operator norm from the fixed \(H^2\) domain into \(L^2\), so the resolvent exists on that circle for small parameters by a Neumann series, the Riesz projection \(\Pi_z\) depends holomorphically into the domain, and its rank is constant by closeness of projections. For example take \(J(z)=\Pi_z|_{\mathscr E}(\Pi_0\Pi_z|_{\mathscr E})^{-1}\); the left inverse is \(\Pi_0\) on its range. Let \(Q_\theta f(X)=f(R_\theta X)\) for axial rotation \(R_\theta\). Rotation covariance of the real family and continuation give \(Q_\theta H_z Q_\theta^{-1}=H_{e^{i\theta}z}\) because \(R_{-\theta}(1,i,0)=e^{i\theta}(1,i,0)\). The same covariance holds for the projection and intertwiner, restricting rotations to \(\mathscr E\) when necessary. Thus the \(j\)th Taylor coefficient of \(K\) raises angular order by \(j\). No \(\mathscr E_n\) with \(|n|>kR_B\) exists by the weighted energy inequality. This proves (5), including nilpotency.

For \(\phi\in E\), a holomorphic eigenvector branch \(v(0)=\phi,\ (H_z-k^2)v(z)=0\) exists precisely when one can choose \(b_n\in\mathscr E_n\) with \(b_0=\phi,\ 1\le n\le N\) for the other indices, satisfying
\[
                \sum_{j=1}^n K_j b_{n-j}=0\qquad(1\le n\le N).          \tag{6}
\]
In fact the order-\(n\) angular projection of the degree-\(n\) coefficient of \(K(z)\Pi_0v(z)\) gives (6), and conversely \(J(z)\sum_{n=0}^N z^n b_n\) is a branch by (5)–(6). In particular every axial seed admits such a branch when the only room resonance is axial, irrespective of the multiplicity there.

For the first obstruction one has, with \(e=(1,i,0)\),
\[
 \langle\psi,K_1\phi\rangle
   =\int_{\Gamma_A}(e\cdot\nu_A)\overline{q_{A,\psi}}q_{A,\phi}\,dS
   =\int_{\Gamma_B}(e\cdot\nu_B)\overline{q_{B,\psi}}q_{B,\phi}\,dS,
       \qquad \psi\in\mathscr E_1.                                     \tag{7}
\]
Indeed differentiation of \(J(z)\) contributes zero after compression at the scalar cluster. In the interior \(H_0'=[\chi D,H_0]\) by differentiation of the pullback, and on \(\phi\) this is \(-(H_0-k^2)(\chi D\phi)\). Green's identity with \(\psi\) leaves the inner trace in (7), since the fluid normal there is \(-\nu_A\). The second equality follows from the same identity with the homogeneous solution \(D\phi\). This is the null-component form of the real translation differential used in R855.

### Important distinction

The displacement in (5) is a complex parameter in a fixed-domain analytic family of operators. The matrix in (5) does not give a real shell deformation preserving an eigenfrequency, and it does not produce a continuing entire incidence, much less the prescribed one. For example, if \(v(z)\) is a branch as above, its first Eulerian coefficient \(v'(0)-\chi D\phi\) solves the shell equation with boundary values \(-D\phi\) on \(\Gamma_A\) and zero on \(\Gamma_B\). At a pure endpoint, the actual inner-only displacement with the incident field fixed has Eulerian derivative \(-D\phi\) throughout the shell, obtained from the ordinary real translation formula by complex linearity. It has outer trace \(-(\nu_B\cdot e)q_B\), nonzero on some open patch since \(\nu_\rho\ne0\) there and the pressure cannot vanish on a patch. The branch and the physical inner-only motion already differ at first order even if (6) holds. This is consistent with the exact *common* translation invariance of R296.

## NUT-05. A full wall cannot support two angular orders of nonscattering pole jets

For one real smooth axial body \(C\) in the problem, let \(F_C g\) denote the far field of the actual scattering solution for the incident
\(H g(X)=\langle g(\omega), e^{ik\omega\cdot X}\rangle\),
with the linear distribution convention. A nonscattering profile satisfies \(F_Cg=0\) precisely when \(Hg\) has zero trace on the complete wall, by exterior uniqueness. Among nonzero distributions supported on the two poles \(\{\pm d\}\), there is **at most one nonnegative angular order** \(\ell\) for which such a nonscattering profile exists on \(C\). This assertion allows jets at both poles of arbitrary finite order. It does not preclude a single exceptional angular order.

Indeed a pole-supported distribution is a finite sum of point jets. Its entire field of angular order \(\ell\ge0\) has the form
\[
 (x+iy)^\ell\{ e^{ikz}P_+(t,z)+e^{-ikz}P_-(t,z)\}
\]
with polynomials \(P_\pm\) because derivatives of a plane wave on the sphere are polynomial multiples of that plane. Projection to one angular order acts separately on the polynomials. Helmholtz gives, separately for \(\sigma=\pm1\),
\[
 2tP_{\sigma,tt}+2(\ell+1)P_{\sigma,t}
               +P_{\sigma,zz}+2\sigma ik P_{\sigma,z}=0 .
\]
If \(P_\sigma\ne0\) has total degree \(J\) in \(t,z\), its leading homogeneous term is
\[
 C z^J L_{J,\ell}(\sigma ikt/z),\qquad
 L_{J,\ell}(X)=\sum_{j=0}^J\binom{J}{j}\frac{(-X)^j}{(\ell+1)_j},
                                                                  \tag{8}
\]
where \((\ell+1)_j=(\ell+1)\cdots(\ell+j)\), \((\ell+1)_0=1\). Indeed the coefficient of \(t^j z^{J-1-j}\) in the top-degree equation gives
\((j+1)(j+\ell+1)C_{j+1}=-\sigma ik(J-j)C_j\) and \(C_0\ne0\). All zeros of \(L_{J,\ell}\) are positive real numbers. By expanding the derivative, the polynomial equals a positive constant times
\(X^{-\ell}e^X (d/dX)^J(e^{-X}X^{J+\ell})\).
Integrating by parts gives orthogonality to every polynomial of degree \(<J\) for the positive weight \(X^\ell e^{-X}\) on \((0,\infty)\). Fewer than \(J\) sign changes there would contradict orthogonality by multiplying by the polynomial of the sign-change roots.

Consequently the leading homogeneous parts for opposite signs have no common linear factor, since the nonzero roots for \(t/z\) lie on opposite imaginary half-rays, and \(z\) is not a factor. The corresponding nonzero polynomials \(P_+,P_-\) are coprime. A nonzero \(P_\sigma\) and its coefficient conjugate are likewise coprime. There is a smooth positive-radius wall subarc \(t=t(z)\) with \(z\) varying on an open interval, by regularity and the nonconstant height range. A single nonzero term cannot vanish on this arc. Otherwise \(P_\sigma\) and its conjugate would vanish there, impossible since Bézout over the field \(\mathbb C(z)\) after clearing denominators would force a nonzero polynomial in \(z\) to vanish on an interval.

If both polynomials occur and the field vanishes on this arc, no nonzero polynomial \(R(t,z)\) can vanish there. To see this, regard \(w\) as an indeterminate. In \(\mathbb C(z,w)[t]\) the two polynomials \(R\) and \(P_-+wP_+\) are coprime. A common root of positive-degree \(R\) would be algebraic over \(\mathbb C(z)\), hence both \(P_-\) and \(P_+\) would vanish at that root, impossible. Clearing denominators in the Bézout identity and substituting the supposed wall arc gives a nonzero polynomial \(Q(z,w)\) satisfying \(Q(z,e^{2ikz})=0\) on the interval. This contradicts the identity theorem and exponential growth of the highest exponential power along \(z=-is,\ s\to+\infty\), after collecting the nonzero polynomial coefficients.

If a second angular order had such a field, with polynomials \(\widetilde P_\pm\), the polynomial \(P_+\widetilde P_--P_-\widetilde P_+\) would vanish on the same arc, and hence would be identically zero. Coprimeness of each pair implies the pairs agree up to one nonzero constant multiple. Some polynomial has positive degree, since a combination of the two constant-amplitude planes cannot vanish on an interval in height. For that polynomial the ratio of the \(t z^{J-1}\) and \(z^J\) coefficients in (8) determines \(\ell\) uniquely. This proves the claim. In particular a nonzero pole jet \(g\) of nonnegative angular order annihilated by multiplication by \(\omega_+=\omega_x+i\omega_y\) is never nonscattering: \(DHg=ikH(\omega_+g)=0\) makes the remaining radial factor constant in \(t\), leaving only the two axial planes times \((x+iy)^\ell\).

## NUT-06. No analytic compensation of a genuine relative transverse translation

Let \(a(\tau),b(\tau)\in\mathbb R^3[[\tau]]\) be two formal translation series with zero constant term. The constant terms of the bodies are \(A\Subset B\) as above, and assume
\[
 v=(b'(0)-a'(0))_\perp\ne0 .
\]
Suppose a formal angular series \(g(\tau)=\sum_{j\ge0}\tau^j g_j\) with \(g_0\ne0\) an axial distribution satisfies exact agreement of the two translated far fields to **all** orders, namely
\[
 e^{-ik a(\tau)\cdot\theta}\,F_A(e^{ik a(\tau)\cdot\omega}g(\tau))(\theta)
 =
 e^{-ik b(\tau)\cdot\theta}\,F_B(e^{ik b(\tau)\cdot\omega}g(\tau))(\theta).
                                                                      \tag{9}
\]
This is the actual translation identity for real motions, extended coefficientwise. The \(g_j\) need not be axial for \(j>0\). For every fixed integer \(r\ge0\) use the distribution norm dual to \(C^r(S^2)\), with infinite value if not finite. Then
\[
 \boxed{\displaystyle
 \limsup_{j\to\infty}
   \left(\frac{\|g_j\|_{(C^r)^*}}{j!}\right)^{1/j}
     \ \ge\ \frac{2|v|}{k(R_A^2+R_B^2)} .}                            \tag{10}
\]
In particular a holomorphic family of angular measures or of distributions of fixed order cannot compensate an inner-only transverse displacement even if the incident direction, smooth background and every extra angular mode may vary simultaneously. A formal complex translation with \(a(\tau)=\tau(1,i,0)\), \(b(\tau)=0\) has the stronger constant \(4/[k(R_A^2+R_B^2)]\). The same proof works for any complex formal velocities with the corresponding nonzero raising coefficient below.

### 1. The highest surviving angular orders

Use the angular projections \(\Pi_l\) corresponding to \(Q_\theta\) in NUT-04, on the sphere as well as in space. In particular \(H\Pi_l\) gives an incident field of physical angular order \(l\), and \(\omega_+\) raises the order by one. Axisymmetric scattering commutes with these projections.

For \(|l|>N=\lfloor kR_B\rfloor\), \(F_A-F_B\) is injective on profiles of order \(l\). Indeed a coincidence gives a shell Dirichlet solution of that order, hence zero by the centrifugal energy bound. Unique continuation in the inner exterior and the impossibility of a nonzero entire outgoing wave force the incidence to vanish; Fourier injectivity then gives a zero distribution. Similarly each \(F_D\) is injective on profiles of order \(|l|>kR_D\) by the interior Dirichlet energy bound. These statements are for the complete walls and allow arbitrary resonances of lower order.

Every degree-\(n\) factor of a translation exponential raises order by at most \(n\). Comparing coefficients in (9) therefore gives by induction
\[
                       \Pi_l g_j=0\qquad(l>j+N).
\]
In fact the only possible contribution there after all lower degrees have been handled is \((F_A-F_B)\Pi_l g_j\). Let
\[
 h=\max\{l-j:\Pi_l g_j\ne0\},\qquad u_j=\Pi_{j+h}g_j .
\]
This maximum exists in \([0,N]\) by the axial nonzero constant term. Define
\[
 \alpha=\tfrac{ik}{2}(a'_x(0)-i a'_y(0)),\qquad
 \beta=\tfrac{ik}{2}(b'_x(0)-i b'_y(0)),\qquad c=\beta-\alpha .
\]
Only the raising part of the **first** derivative of each motion can contribute to order \(j+h\) at degree \(j\). All higher velocity coefficients and longitudinal terms cost more in power of \(\tau\) than they can raise the angular order. Thus with \(u(\tau)=\sum u_j\tau^j\) and
\[
           p(\tau)=e^{\alpha\tau\omega_+}u(\tau),\qquad
           q(\tau)=e^{\beta\tau\omega_+}u(\tau)
\]
the selected part of the full identity (9) is
\[
 q=e^{c\tau\omega_+}p,\qquad
     F_B q(\theta)=e^{c\tau\theta_+} F_A p(\theta).                      \tag{11}
\]
Here \(\theta_+=\theta_x+i\theta_y\). In particular nothing in this selection discards resonant sectors.

### 2. The selected common amplitude cannot vanish identically

Suppose \(F_Ap=F_Bq=0\) coefficientwise. Each coefficient has order \(j+h\), so injectivity of the individual high orders shows that \(p,q\) are polynomials in \(\tau\). On any open patch of the sphere off the poles, the relation \(q=e^{c\tau\omega_+}p\) forces \(p=q=0\) there. Indeed take more derivatives in \(\tau\) than the degree of \(q\), remove the exponential, and use the highest-degree coefficient in \((\partial_\tau+c\omega_+)^M p=0\) successively downwards. Multiplication by \(c\omega_+\) is invertible on the patch. All coefficients are consequently supported on the two poles.

At the first nonzero degree \(j\), \(p_j=q_j\ne0\) is nonscattering on both walls. The next two coefficients \(p_{j+1},q_{j+1}\), individually nonscattering on their respective walls, have angular order \(j+h+1\). By NUT-05 each must be zero. The first equation of (11) now implies \(c\omega_+p_j=0\), impossible by the last assertion of NUT-05. Thus (11) has a nonzero common scattering series.

### 3. Two centrifugal factors and the shifted Borel disks

For \(D=A,B\), a profile \(f_l\) of nonnegative order \(l\), and an observation direction with \(s=|\theta_+|>0\), the estimate
\[
 |F_D f_l(\theta)|\le C_r(1+l)^{C_r}
    \frac{(k^2R_D^2s/4)^l}{(l!)^2}\,\|f_l\|_{(C^r)^*}                   \tag{12}
\]
uses two independent factors. First the order \(-l\) projection of \(e^{ik\omega\cdot X}\) in the angular variable \(\omega\) is
\[
 e^{ik\omega_z z}\frac{(ik\omega_-(x+iy)/2)^l}{l!}
 \sum_{j\ge0}
   \frac{l![-k^2(1-\omega_z^2)\rho^2/4]^j}{j!(l+j)!},
       \qquad \omega_-=\omega_x-i\omega_y .
\]
This follows by expanding the two transverse exponentials. Its \(C^r_\omega\) norm with up to two spatial derivatives on the wall is bounded by a fixed polynomial in \(l\) times \((kR_D/2)^l/l!\), since the series and any fixed number of differentiated terms are uniformly bounded after extracting the displayed power. The projected expression is smooth also at the axis. The physical pressure has \(L^2(\Gamma_D)\) norm bounded by a constant times this incident trace and derivative bound, by the fixed smooth exterior Dirichlet problem. Second, in the far-field integral of that pressure against \(e^{-ik\theta\cdot X}\), only angular order \(-l\) of the test on the wall contributes. The same expansion now supplies the additional factor \((kR_Ds/2)^l/l!\), proving (12).

Let \(L\) denote the left side of (10), assuming it is finite. The angular projections are bounded by a uniform constant on the distribution space, by the integral over rotations with a character. For every \(M>L,\ M>0\), after absorbing finitely many initial coefficients,
\(\|u_j\|\le C_M M^j j!\) when the whole sequence has finite norm. More generally, if finitely many initial terms are of higher distribution order, enlarge \(r\) to that finite order, which can only decrease the limsup, and use the enlarged norm throughout this estimate. The same upper bound applies to \(\|p_j\|+\|q_j\|\), because multiplication by \(\omega_+^n\) on distributions costs at most a fixed polynomial in \(n\), and its exponential coefficient carries \(1/n!\). In (12) now take \(l=j+h\). For fixed \(\theta\) each of the two scalar series \(f(\tau)=F_Ap(\tau)(\theta)\), \(g(\tau)=F_Bq(\tau)(\theta)\) has a Borel transform
\[
               \mathcal B f(w)=\sum_{j\ge0} j!\,[\tau^j]f\,w^{-j-1}
\]
holomorphic outside the disk of radius \(L k^2R_D^2s/4\) for its own body. Here use \(M\downarrow L\), or the possibly smaller limsup for an enlarged norm.

Take an observation direction off the poles at which \(f\) is nonzero as a series, possible by part 2 and continuity. By (11), near infinity
\(\mathcal B g(w)=\mathcal B f(w-c\theta_+)\), by binomial expansion. If the excluded disks centered at \(0,c\theta_+\) were disjoint, their exterior domains have connected overlap, so these two functions would glue to an entire function tending to zero at infinity. This would force all coefficients to vanish. Consequently
\[
                  |c|s\le L\,k^2(R_A^2+R_B^2)s/4.
\]
The real velocity case gives \(|c|=k|v|/2\), and the stated null translation gives \(|c|=k\). This proves (10).

### Scope

The bound concerns the Taylor **coefficients**, so the corresponding derivative growth includes a second factor \(j!\). It does not prohibit exact common translations: when the two velocities agree, \(c=0\). It does not require that either original shell have simple spectrum. It applies also to the actual mixed R998 pair when taking its given nonzero axial incident as initial datum. In particular normalizing away the translation kernel by asserting an analytic profile compensation for a nonzero relative transverse displacement fails even for real mixed double walls. Conversely a single match at one placement does not imply such a compensating curve exists.

## NUT-07. At each small nonzero complex null translation the entire distributional coincidence space disappears

This is a fixed-parameter result and does **not** assume that a compensating curve exists. For the same real coaxial pair and any sufficiently small \(z\in\mathbb C\setminus\{0\}\) the operator
\[
      g\ \longmapsto\
        e^{-ikz\theta_+}F_A(e^{ikz\omega_+}g)(\theta)-F_Bg(\theta)           \tag{13}
\]
has zero kernel in \(\mathcal D'(S^2)\). The constants defining the allowed neighborhood depend on the physical domains and \(k\). Complex displacement here means exactly the holomorphic continuation of the rigid translation formula. It does not specify a new real obstacle.

### Proof

Suppose there is such an input \(g\). Write \(e=(1,i,0)\), \(f=e^{ikz\omega_+}g\), and \(U_A^f=Hf+s_A^f\) for the genuine physical field for \(A\) with that input. On the exterior of \(A\) use the pulled field
\[
       V_z(X)=U_A^f\big(X+(\chi(X)-1)ze\big).                              \tag{14}
\]
Near \(A\) the argument is exactly \(X\). Where \(\chi\ne1\) the distance to \(\Gamma_A\) is uniformly bounded below, so for all sufficiently small \(z\) the outgoing single-layer representation of \(s_A^f\) extends to these arguments using the branch of the complex distance close to the positive real distance. Indeed perturbing a real difference of length \(r\) by a vector of norm \(o(r)\) changes its squared bilinear length by \(o(r^2)\) uniformly. The incident \(Hf\) is entire for every distribution on the compact sphere. Formula (14) is smooth up to the wall from the exterior, vanishes there and satisfies the pulled equation \(H_z V_z=k^2V_z\) in the shell by the chain rule or continuation of the real formula in the two displacement coordinates.

Near and outside \(\Gamma_B\) one has \(\chi=0\). The incident part of (14) is then exactly \(Hg(X)\) and the scattered part is outgoing with far pattern \(e^{-ikz\theta_+}F_A f\). This follows by expanding the complex-shifted free kernel at real infinity; all shifts of the compact source remain bounded and the chosen branch has leading distance \(|X|-\theta\cdot(Y+ze)+O(|X|^{-1})\). Thus (13) and the ordinary exterior uniqueness theorem give \(V_z=U_B^g\) on the connected exterior of \(B\). In particular its shell restriction is a Dirichlet eigenvector of \(H_z\) and its outer normal derivative is the full physical pressure \(q_B^g\).

By NUT-04 this eigenvector belongs to \(\operatorname{ran}\Pi_z\). If the original cluster is empty, the same resolvent argument simply gives a zero space. Otherwise each Taylor coefficient of \(J(z)\) raises angular order by its degree, and every vector in the original cluster starts at an order \(\ge-N\). It follows that \(V_z\) in the shell, and therefore its trace of the outer normal derivative, has no angular order below \(-N\). Traces commute with the rotations here since the diffeomorphism is the identity near the outer wall. The map \(g\mapsto q_B^g\) commutes with the angular projections and is injective: both zero Cauchy data would give zero exterior total, and the entire incident would be outgoing. Thus \(g\) itself has no order below \(-N\).

If \(g\ne0\), let \(l\) be its least angular order and put \(u_j=z^{-j}\Pi_{l+j}g\). These coefficients are bounded by \(C|z|^{-j}\) in one fixed distribution norm. Extracting angular order \(l+j\) in (13) and dividing by \(z^j\) gives exactly (11) in the formal variable \(\tau\), now with \(h=l,\ \alpha=ik,\ \beta=0\). Indeed the exponentials only raise orders and hence each projected coefficient uses a finite sum. This extraction uses one fixed \(z\), independent of \(\tau\).

Parts 2 and 3 of the proof of NUT-06 apply also with a fixed negative starting order. For part 2, reflect \(y\mapsto-y\) if necessary to convert any negative-order nonscattering profile to its absolute order. The absolute values of consecutive integer orders always differ, so NUT-05 still rules out both adjacent exceptional orders on the same body. A negative-order field with \(DHg=0\) must be zero: on \(\rho>0\) its radial factor is proportional to \(\rho^l\), impossible for a regular entire field at the axis unless the proportionality function vanishes. For part 3, \(l+j\) is nonnegative for all sufficiently large \(j\), and a fixed negative shift in a factorial changes the bound only by a polynomial in \(j\). Thus the same Borel-disk bound requires
\[
        \limsup_j(\|u_j\|/j!)^{1/j}\ \ge\ 4/[k(R_A^2+R_B^2)]>0,
\]
contradicting their exponential bound. This proves (13).

### What this does and does not rule out

Even if (6) admits an exact analytic shell branch, that branch cannot represent any distributionally illuminated common scattering solution at a sufficiently small nonzero complex null shift. This conclusion includes a seed such as the genuine mixed double wall R998. The distinction between the fixed pure plane and its smooth correction is measured at the undisplaced pair by (1)–(4), while the loss of the entire coincidence space in (13) is shared by both. Injectivity for all nearby nonzero complex parameters does not imply injectivity at zero. In particular no stability through zero is available by counting the preserved shell eigenvalues.
