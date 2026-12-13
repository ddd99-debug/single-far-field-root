# Proposition 367. Exact real annihilators of the link variations in one missing component

## statement

For one \(W\) as in Proposition 364 use links from all nonzero regular values with nonempty fibers there of
\[
               V=U/h,\qquad
               h=e^{-t n\cdot x+i\sqrt{k^2+t^2}\,a\cdot x},
              \quad t>0,\quad |n|=|a|=1,\quad n\cdot a=0 .
\]
Take \(P_C,R_C\) from Proposition 366 with the indicated orientation. In \(C^\infty(S^2;\mathbb C)\) with real scalars, the closed real linear spans are exactly
\[
 \begin{split}
    \overline{\operatorname{span}_{\mathbb R}}\{R_C\}
       &=\{Y:Y(-d)=0,\ \Im\mathcal L(Y)=0\},\\
    \overline{\operatorname{span}_{\mathbb R}}\{R_C,P_C\}
       &=\{Y:\Im\mathcal L(Y)=0\}.
 \end{split}                                                          \tag{367.1}
\]
Only the original \(U\) is used to define the links and the varied physical channel. The formula classifies signed mathematical variations. Neither span asserts that its elements are produced by shape changes or by a single unsigned circulation.

## proof

The rank condition holds since at infinity the gradients of the log amplitude and a local phase of \(V\) tend respectively to \(tn\) and \(kd-\sqrt{k^2+t^2}\,a\), which are independent by the strict inequality \(\sqrt{k^2+t^2}>k\). Propagate by analyticity on the connected own exterior as in Proposition 364.

**Dual fields.** Every continuous real functional on this angular space is the real part of a unique continuous complex linear functional \(l\), by subtracting \(i\) times the real functional on \(iY\). Use its test solution \(v\) in \(G_D\), with zero Dirichlet trace and entire part \(l_\omega(e^{-ik\omega\cdot x})\), corrected by the ordinary outgoing Dirichlet solve. This is a mathematical adjoint test of the original body. We require no measurement of its scattering. The ordinary problem is solvable by the sphere form proof of Proposition 366, using this smooth entire part on a large sphere. The map from \(l\) to \(v\) is injective since an entire outgoing Helmholtz solution is zero and the entire part determines \(l\) by Fourier injectivity (or by differentiating at the origin and using smooth spherical harmonic expansions). The map includes \(v=U\) from \(l(Y)=Y(-d)\) and \(v=\bar U\) from \(l(Y)=-\mathcal L(Y)\). For the latter, the entire part is
\[
                 \bar p-\frac{ik}{8\pi^2}\int e^{-ik\omega\cdot x}
                                                  \bar F(\omega)\,d\omega .
\]
Subtracting it from \(\bar U\) leaves the outgoing layer with conjugated pressure, by the sine kernel identity, or by conjugating the regular term in Proposition 354 and reversing the radiation sign.

Put \(K_v=(v\nabla U-U\nabla v)/(2i)\), a divergence-free complex vector. Then
\[
       l(R_C)=2\int_W \eta_z\cdot K_v\,dx,\qquad
       l(P_C)=-2\pi\int_C Uv\,ds.                                    \tag{367.2}
\]
For this use the sphere Wronskian of the outgoing difference with \(v\), equal to \(-l(F_t-F)\), since two outgoing parts give zero and the plane kernel extracts the angular coefficient. In this Wronskian \(t\) denotes the circulation parameter of Proposition 366, independent of the exponential parameter. Repeat that proof with \(w\bar v\) as the second test in the first variational term and \(\bar v\) in the unperturbed term. Its residual bound still applies with \(v\) smooth on the tubes, by the same cancellation. The two quadratic radial costs polarize to \(2\pi\int_C Uv\) and the linear term to \(-2\int B\cdot K_v\) by expanding the covariant gradients. The ordinary terms linear in \(w-1\) vanish by the free equations. The two gauge subtractions integrate to zero against \(K_v\) by divergence freedom. These prove (367.2). It follows already that every indicated variation satisfies the optical condition and \(R_C(-d)=0\). If a regular level is empty, the right sides of (367.2) vanish: the global zero extension of \(V\) misses \(z\), so \(d\arg(1-V/z)\) is the gradient of a compactly supported real lift on \(\mathbb R^3\). Integrate by parts on \(G_D\) using also \(K_v=0\) on the wall.

**Odd annihilator.** Suppose \(\Re l\) annihilates the first family and put \(K=\Re K_v\), \(I=|U|^2,\ b=\Im(\nabla U/U)\) inside \(W\). For \(q=1,2\), integrate (367.2) against \(|z|^{2q-2}d^2z\) in any disk centered at zero containing the range. At each \(x\in W\) the angular mean of \(\eta_z\) over \(|z|=r\) is
\[
           {\bf1}_{r<|V|}\Im(\nabla V/V)
\]
away from equality, by the geometric series inside and outside. Interchange of integrals follows from the uniform integrability of \(1/|V-z|\) over a fixed value disk and bounded \(\nabla V,K\). Sard's theorem suffices to omit exceptional values. The resulting equations, after removing \(\pi/q\), are
\[
        \int_W e^{2qt n\cdot x} I^q
                      (b-\sqrt{k^2+t^2}\,a)\cdot K\,dx=0.              \tag{367.3}
\]
They are exact for every \(t>0\). Adding and subtracting the two signs of \(a\) gives
\[
                J_U\cdot K=0,\qquad
                \operatorname{curl}({\bf1}_W I^q K)=0
                      \quad(q=1,2).
\]
Indeed the Laplace transform of \(J_U\cdot K\) extended by zero vanishes on all nonzero real vectors by \(q=1\), and the transformed vectors in the second formula are parallel to the transform variable. Continue the entire identities to imaginary arguments and use ordinary Fourier uniqueness. In the interior the two curl equations imply \(\nabla I\times K=0\).

The product \(J_U\cdot\nabla I\) is nonzero on a dense open set of \(W\). Otherwise it vanishes identically in \(G_D\). At infinity use \(J_U=kd+O(r^{-1})\) and
\[
    \nabla I=2\Re\left(ik(\omega-d)
                 e^{ikr(1-d\cdot\omega)}\frac{F(\omega)}{4\pi r}\right)
                 +O(r^{-2}).
\]
Choose any nonforward \(\omega\) with \(F(\omega)\ne0\) and a sequence of radii maximizing the modulus of the leading scalar real part. The dot product cannot vanish identically. Thus \(K=0\) on \(W\), and throughout \(G_D\) by analyticity.

On a small ball where \(U=\rho e^{i\phi}\ne0\) and \(\nabla\phi\ne0\), the equation \(\Re K_v=0\) says that \(U^2\nabla(v/U)\) is real. Write \(\nabla(v/U)=e^{-2i\phi}b_0\) with \(b_0\) real. Taking the curl and its imaginary part after multiplication by \(e^{2i\phi}\) gives \(\nabla\phi\times b_0=0\). Thus locally \(v/U=f(\phi)\). Since \(\operatorname{div}(U^2\nabla(v/U))=0\) and \(\operatorname{div}(\rho^2\nabla\phi)=0\), one has \(f''+2if'=0\). This gives \(v=cU+c'\bar U\) there, hence everywhere. Since \(K_{\bar U}=J_U\), the coefficient \(c'\) is purely imaginary. This proves that the only real annihilators for the first family are the stated three real conditions.

**The logarithmic term.** The additional annihilation condition is
\[
                    \int_C \Re(cU^2)\,ds=0
\]
for every indicated regular link. Write \(g=\Re(cU^2)\). For real \(\sigma\) multiply this identity by \(|z|^{-2+i\sigma/t}\) and integrate over the value plane by coarea, initially away from zero. With \(b_t=\sqrt{k^2+t^2}\) the result after division by \(t^2\) is
\[
       \int_W g\,e^{i\sigma n\cdot x}|U|^{i\sigma/t}
          \frac{|(t n+\nabla\log|U|)\times(b-b_t a)|}{t^2}\,dx=0 .
\]
This uses \(D_V=|V|^2|\nabla\log|V|\times\nabla\arg V|\). The omitted small disk can indeed be removed, since \(|g|\le |c||U|^2\), and for \(t\ge1\) the integrand is bounded by \(C(|U|^2+|\nabla U|^2)\). As \(t\to\infty\) the ratio of the cross product to \(t^2\) tends to one at every point inside \(W\). Consequently the Fourier transform of \({\bf1}_W g\) vanishes. Real analyticity propagates \(g=0\) throughout \(G_D\), forcing \(c=0\) by the oscillating coefficient-one plane at infinity. The closed-span assertions now follow by real separation. This use of evanescent level sets is related to the diagonal flux inversion in reference 1973. Here two exact value moments of the odd derivative and a logarithmic Fourier weight for the even derivative test the full space of dual fields.
