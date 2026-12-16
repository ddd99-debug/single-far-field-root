# NHP38-6. A test of the limits of the angular and one-projection arguments

The following is a **positive law on terminal variables only**. It is not a stopped process on a joint curve, an incident wave, or a pair of obstacles. It checks several tempting shortcuts in using NHP38-1–5, N247, and the weak angle law. In particular a sign-preserving low transport with the correct squared phase shift is possible simultaneously with the marked first bias in NHP38-2. We identify a precise physical martingale that the model fails.

Use a common level \(q\in[N,2N]\), \(h=(2q-\log N)/k\), and a disk \(K\) of radius \(d=e^{-\sqrt{\log N}}\). Any \(d\to0\), \(\log(1/d)=o(\log N)\), works. The exterior coordinate is \(z(x)=d/x\). Take any fixed conjugate start \((x_0,\bar x_0)\), with \(U_0^2=x_0,\ V_0=\bar U_0,\ r_0=|x_0|>0\). Put
\[
       \Lambda_q=\log(4h/(\pi d)),\qquad
       p=\log(|x_0|/d)/\Lambda_q.
\]
This is the desired mass on **each** high face. In particular \(p\to0\), \(p\sqrt{dh}\to\infty\). All estimates are uniform for starts in a fixed compact punctured annulus.

## 1. An exact magnitude contour in the high variable

Let \(A\) map the unit disk conformally onto the star-shaped smooth-arc Jordan domain
\[
             {\cal D}=\{Y:k|\Im Y|+\log |Y|<2q\},
             \qquad A(0)=0,\quad A'(0)>0,
\]
including zero. Indeed on each ray its defining quantity increases strictly from \(-\infty\) to \(+\infty\), with a continuous positive boundary radius. It has conjugation and central symmetry, and so does \(A\), extended to the circle. The boundary is in \(|\Im Y|\le h+C\), has \(|Y|\ge c h\), and \(\operatorname{sgn}\Im A(S)=\operatorname{sgn}\Im S\) on either open semicircle. These statements follow from the radial definition, the minimum radius on the imaginary axis, and symmetry plus injectivity. Define \(T(S)=(4/\pi)\operatorname{artanh}S\) on the disk. We have
\[
                     \|A-h T\|_{L^2(dm)}=O(1).                       \tag{1}
\]
In fact \(\Im(A-hT)=-\operatorname{sgn}(\Im S)\,k^{-1}\log(|A|/N)\) on the circle. Under Haar measure \(m\), \(\Re A/h\) has exponentially small tails because the harmonic measure at zero in \({\cal D}\) is the Brownian exit distribution and the enclosing strip has width \(O(h)\). Thus the displayed imaginary part has bounded second moment. The same is true of the real part by orthogonality of modes of an analytic function with center zero. The functions have finite second norm at each fixed \(N\), by boundedness of \(A\) and the log series for \(T\). This proves (1). In particular \(A'(0)=4h/\pi+O(1)\).

For \(M(S)=s(T(S)+\pi/(kh))\), a disk automorphism, one has
\[
                      \|A\circ M-A-\pi/k\|_2=O(1/N).                \tag{2}
\]
Indeed \(M\) preserves the semicircles and its angular density and inverse density are \(1+O(1/N)\), by its explicit real disk translation formula. First (1) and \(T\circ M-T=\pi/(kh)\) give \(\|A\circ M-A\|_2=O(1)\). The boundary formula for the imaginary parts then gives an \(O(1/N)\) difference, using \(|\log(|A\circ M|/|A|)|\le C|A\circ M-A|/h\). The center value after subtracting \(\pi/k\) is \((A-hT)(M(0))=O(1/N)\) by (1) and \(|M(0)|=O(1/N)\). Harmonic conjugacy as above proves (2).

Write \(A_*(w)=\sqrt{A(w^2)}\) on the odd analytic branch with positive derivative at zero. This map is conformal onto \(\{v:v^2\in{\cal D}\}\): injectivity follows from injectivity of \(A\) and oddness, and existence of both choices follows from the two square roots of the disk point. It preserves the four quadrants by symmetry and injectivity.

## 2. Positive high-face law with prescribed biases

Choose an odd integer \(l\ge3\), allowed to tend to infinity arbitrarily fast. On the face \(X\) contacting use a lifted angle \(\eta=e^{i\theta}\). Set
\[
        U=\sqrt d/\eta,\quad X=d/\eta^2,\quad
        V_{\rm lift}=A_*(\eta^l),\quad Y=A(\eta^{2l}),\quad
        \xi=\sqrt d/V_{\rm lift},\quad r=U V_{\rm lift}.
\]
Its density against Haar on \(\eta\) is
\[
 w_Y(\eta)=p+P_{\alpha}(\eta^l)-1
             +c\cos((l-1)\theta),\qquad
 \alpha=A_*^{-1}(V_0),\quad c=\frac{r_0}{\psi(0)\sqrt{dh}}.           \tag{3}
\]
Here \(P_\alpha\) is the disk Poisson kernel and \(\psi(0)=2/\sqrt\pi\). On the other face interchange the coordinates and use \(A_*^{-1}(U_0)\). From (1) on a small fixed subdisk, or the Taylor expansion with bounded normalized coefficients,
\[
               \alpha=V_0\sqrt{\pi/(4h)}+O(N^{-3/2}).
\]
Hence both densities are \(p+o(p)\), positive with total mass \(p\) each. There is only one high marked value over a given angle \(\zeta=\eta^2\): replacing \(\eta\) by \(-\eta\) reverses both lifts and leaves \(r\) unchanged.

In fact on this high face all the single-variable lifted moments are exact:
\[
                  \int V_{\rm lift}^{\,a}\, w_Y\,dm=V_0^a
                            \quad(a=1,2,\ldots).
\]
The constant offset contributes zero, the Poisson term evaluates the holomorphic function, and the added cosine has no frequency divisible by \(l\). The four-valued spin of N247 equals \(\operatorname{sgn}\cos(l\theta)+i\operatorname{sgn}\sin(l\theta)\) up to negligible extreme endpoints. The ideal sign uses the two fixed horizontal lines instead of the magnitude contour, but along every ray with nonzero imaginary part the continuation to the corresponding line preserves quadrants of the lifted root. The first Fourier pair of the square-wave statistic gives \(4\alpha/\pi+O(|\alpha|^3)\) under \(P_\alpha\); the cosine again contributes zero. Thus its mean times \(\sqrt{\pi h}/2\) tends to \(V_0\), and similarly on the other face.

On these contours choose the sign \(j=-\operatorname{sgn}\Im Y\), arbitrarily at endpoints. The absolute height error \(|q-p_j(Y)|\) is \(\frac12|\log(|Y|/N)|\) and has all fixed moments bounded under ordinary angular measure by §1. As the densities (3) have sup norm \(O(p)\), NHP38-1's averaged moment conclusion holds in this model. For \(S_*=s(\Re Y/h-ij)\), one has \(\|S_*-\eta^{2l}\|_2=O(1/N)\) by (1). In the positive bank law of NHP38-5, all odd-frequency terms of the Poisson kernel in (3) integrate to zero against functions of \(\eta^{2l}\); the remaining nonconstant part is \(O(1/N)\). The cosine integrates to zero as well. This proves (1) there for the model, also for independent jumps at the two ends, since the upper and lower semicircles are preserved.

For the relative sign in NHP38-2 the ideal variable is \(V=\eta^{l-1}+O_{L^1}(1/N)\), on this face. Here \(Q/(\sqrt{dh}\psi(t))=\eta^{-1}A_*(\eta^l)/(\sqrt h\psi(A(\eta^{2l})/h))\). In the comparison \(A=hT\) the expression is exactly \(\eta^{l-1}\) by the analytic square-root convention. For the actual \(A\) the perturbation is \(O(1/N)\) in first mean by (1), using the uniform lower bound on the modulus of both scaled bank coordinates, the same vertical sign and bounded derivatives of the chosen root of \(s\) in either closed bank band \(1/2\le|\Im t|\le 3/2\). The set outside these bands costs \(O(N^{-2})\) by (1); for the ideal choice use only that the assigned \(V\) has modulus one. Thus the same accuracy holds for the nearer root of \(S_*/\zeta\). For the moment computations one may work with \(\eta^{l-1}\) and \(\eta^{2l}\), since the errors after scaling and using \(N^{0.005}\) powers are \(o(1)\). The Poisson term \(P_\alpha-1\) again costs \(O(1/N)\) before the square-root scaling, by parity. The remaining two faces give exactly the cosine term of the model in NHP38-3, with \(\zeta=\eta^2\) and exponent \((l-1)/2\). Thus NHP38-2 and -3 hold for these tests. For NHP38-4 and arbitrary boundary functions of \(\eta^{2l}\), the frequency \(l-1\) times the cosine sees only the constant coefficient because \(2(l-1)\) is not divisible by \(2l\). This gives the asserted signed first moment on both whole banks.

There are even analytic angular tests \(C_j\) with the correct ideal weighted high phase:
\[
         C_j(\eta)= A_*(\eta^l)
                  \exp\{j i k A(\eta^{2l})/2-q\}.
\]
They are bounded by one by the defining contour. Exactly the winning sign has modulus one off the two ends. Its opposite is small in probability as \(N\to\infty\). On these large values
\( C_j^2=Y e^{jikY-2q}\) exactly. Inserting the extra factor \((1-X/Y)e^{jikX}\) of the high short relation NDT28-phase changes this by \(o(1)\) because \(X\) has modulus \(d\). The gates here are manufactured angular functions; no assertion about their being the true short tests of a Helmholtz solution is made.

## 3. Completing a positive low law, retaining all positive disk moments

For clarity, complete the uncontacted lifted parameter on each high face by its ordinary disk Poisson law. Each of the two completed laws has a density bounded by \(C p\) on the two-torus since the uncontacted parameter is \(O(\sqrt{d/h})\) there. Their sum is denoted by \(D_H\).

One low probability law \(\nu\) is given by uniform \(\eta\) and, conditionally on it, a uniformly selected \(2l\)-th root
\[
                         \xi^{2l}=M(\eta^{2l}).
\]
Use \(U=\sqrt d/\eta,\ V_{\rm lift}=\sqrt d/\xi\) and the corresponding two small physical coordinates. The \(\xi\)-marginal has density \(1+O(1/N)\) uniformly by the automorphism. All mixed positive moments \(\int\eta^a\xi^b\,d\nu\), \(a,b\ge1\), vanish exactly. If \(b\) is not divisible by \(2l\) use the root average, and otherwise use the analyticity of \(\eta^a M(\eta^{2l})^{b/(2l)}\) with zero center. Therefore for analytic moments including the axes \(\nu\) is indistinguishable from the product \(D_0\) of Haar and its second marginal.

Let \(D_*\) be the product of the two Poisson laws from \(\sqrt d/U_0,\sqrt d/V_0\), of density \(1+O(\sqrt d)\). For fixed sufficiently large \(C\) let \(\delta=C(p+\sqrt d+N^{-1})\). Use for the actual low submeasure
\[
                (1-\delta)\nu + \big[D_* - D_H-(1-\delta)D_0\big].
\]
The bracket denotes a nonnegative density by the uniform bounds and choice of \(C\). The whole law, with the two high faces before completion, is positive with total mass one. After completion every positive mixed moment, with the pure axes included, agrees with the corresponding moment at the starting point. Both marginals agree exactly with their starting Poisson laws. This gives the angular sweeping identities, including the low currents of N247 and NHP38-5 under their stated signed starts, by linearity. Both endpoints of low outcomes are on the circle, so there is no positive low Green slack.

On the mass \(1-\delta\) of the main low transport, the winning signs of the angular functions \(C_j\) agree at \(\eta,\xi\), and by (2),
\[
                  C_j(\eta)^2+C_j(\xi)^2=O_{\Pr}(1/N)
\]
for the winning sign. Indeed \(A\circ M-A=\pi/k+O_{L^2}(1/N)\), the ratios of the nonzero \(A\) factors are \(1+O_{\Pr}(1/N)\), and the exponential multiplier tends to \(-1\) with that same probability accuracy. The other sign is \(o_{\Pr}(1)\) at both points. These statements concern the squared bank comparison at typical low endpoints only. They give no assertion about an error on a rare competing record submeasure or about unsquared transports along actual paths.

## 4. A physical failure of this law

The law just constructed is incompatible even with one additional mandatory physical mixed moment. At a genuine short stop the physical process \(XY\) is a complex martingale through optional sampling, with mean \(x_0\bar x_0\) by the bounded moments of the path maximum in NHP38-1 §4. In this model the entire low contribution to the moment has modulus at most \(d^2\). On the first high face the integral is that of \(d\,\eta^{-2} A(\eta^{2l})\) against (3). The analytic expansion starts at degree \(2l-2>l-1\), so neither the constant nor cosine contributes. The Poisson frequencies are multiples of \(l\) and cannot cancel a degree \(2la-2\) for \(l\ge3\). The other high face gives the same zero. Thus the model's mixed moment tends to zero, contradicting the actual nonzero initial value.

In particular this calibration does not respect a complete holomorphic path law or all of its moments. It only explains why the scalar angular estimates, the first relative bias, the individual positive lifted moments and typical squared sign transfer are not by themselves a contradiction. The issue of retaining the entire physical marked path and both simultaneous equations remains open.
