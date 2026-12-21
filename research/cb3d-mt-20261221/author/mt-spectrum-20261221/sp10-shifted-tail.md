# Exact cancellation on arbitrary separately summable tails in the shifted wedge

We now correct the Green test of (P20)–(P26), using the exact radial correction of (D13). The proof supplies the tube extension and the half-plane interpolation in full, with their shifted domains, the fifth angular derivative and the two radial variables in the Volterra operator. The choices of the retained tails are uniform over the target ball.

## 1. Uniform assertion and input hypothesis

Use
\[
 t=(a+u)/\sqrt2,\quad x=(u-a)/\sqrt2,\quad
 \Omega=t\partial_x-x\partial_t,\quad D=\Omega(\Omega^2+1)(\Omega^2+4).
\]
Fix \(L>0\), in particular \(L=20\), and put
\(\mathcal C_L=\{a,u\ge-L\}=\{t\ge |x|-\sqrt2 L\}\).
Write \(R=(t^2+x^2+s^2)^{1/2}\),
\(\Phi_h(R)=R^2/\log^h(e+R)\).
Let \(l>1,\ 0<\mu<l-1\), and fix any \(C_{\rm face}>0\). Define
\[
       \mathcal L_l(W)=\int_{\partial\mathcal C_L}
         (|W|+|\nabla W|)e^{C_{\rm face}\Phi_l(R)}\,dS .
\]
For \(m=0,1,\ldots\), write
\[
  \theta_m=\frac{\pi}{12(m+1)},\quad c_m=\cos\theta_m,\quad
  \gamma_m=\sin\theta_m,\quad h_m=\gamma_m/c_m,\quad
  \psi_m=\arcsin(c_m/\sqrt2),\quad
  \alpha_m=\frac{\pi}{2\psi_m},\quad
  e_m=(c_m,0,\gamma_m)_{t,x,s}.
\]
Then \(\cos(2\psi_m)=\gamma_m^2>0,\ 2<\alpha_m<3\). Set
\[
 B>\sqrt2 L+10,\qquad T_m=B/c_m,\qquad
 \mathfrak h(Z)=\frac{Z}{[\operatorname{Log}(C_0+Z)]^\mu},
             \qquad \mathfrak H(\zeta)=\mathfrak h(\zeta^2) .     \tag{P27}
\]
Use principal branches and a fixed sufficiently large \(C_0\) depending only on \(\mu\). The shift \(T_m e_m\) has the **same \(t\)-coordinate \(B\) for every direction**. This will prevent the extension to a later closed sector from missing its required domain.

For a function \(W\) harmonic where its readings are taken let
\[
 \begin{split}
   F_m[W](\rho)&=(\partial_x D W)(\rho e_m),\\
   q_m[W](\rho)&=\rho^3\mathcal R F_m[W](\rho),\\
   \mathcal R F(\rho)&=F(\rho)+\int_0^1 L_\rho(v)v^{-3}F(\rho/v)\,dv,\\
   L_\rho(v)&=\sum_{j\ge1}
          \frac{(-\kappa^2/(4\rho^2))^j}{j!(j-1)!}
                              v^{3/2}(1-v)^{j-1}.                \tag{P28}
 \end{split}
\]
Here \(0<\kappa\le\kappa_*\) with \(\kappa_*<\infty\) fixed. This is (D13), including its radial correction.

Fix numbers
\[
                 A_{-1}>A_0>A_1>\cdots>A_\infty>0,\qquad
                       \inf_{m\ge0} A_m\ge A_\infty .
\]
The initial real input \(W_*\) may have singularities in a fixed bounded region away from the faces, as long as the readings at large radii are defined. Suppose on each direction \(m\), for sufficiently large \(|\zeta|\), the function \(F_m[W_*](\zeta-T_m)\) extends holomorphically to the interior of \(|\arg\zeta|\le\psi_m\), with six continuous logarithmic derivatives up to the sides and the uniform bounds
\[
 \left|(\zeta\partial_\zeta)^j F_m[W_*](\zeta-T_m)\right|
       \le C_{m,\epsilon}(1+|\zeta|)^{C_{m,\epsilon}}
         e^{-(A_{-1}-\epsilon)\Re\mathfrak H(\zeta)}
                      \qquad(0\le j\le6) .                        \tag{P29}
\]
One fixed \(\epsilon\in(0,(A_{-1}-A_0)/2)\) suffices. The bounds are required uniformly over the input family and \(\kappa\); there is no requirement of uniformity as \(m\to\infty\). In the notation of (P26), \(\theta_m=\lambda_m,\ \gamma_m=d_m,\ \mathfrak h=H,\ \zeta=\sigma\). Thus (P26) with \(A=A_{-1}\) gives precisely the required input for \(W_*=W_X\), uniformly for \(|X|\le5\).

For each \(m\) let \(\mathcal J_m\) be any prescribed subset of its original progression with
\[
                 \sum_{j\in\mathcal J_m} j^{-\alpha_m/3}<\infty .
\]
For each fixed \(\kappa>0\) use both given nodes
\[
           \rho_j^v=\kappa\big(D_{\rm off}+(2j+v)^{1/3}\big),
                   \qquad v=0,1 .                               \tag{P30}
\]
Only a finite prefix of each \(\mathcal J_m\) will be removed. The prefix may depend on \(\kappa\), the family bounds and the lists. It is fixed **before** choosing an individual input or a finite set of nodes on which to test.

**Conclusion.** For any prescribed \(\varepsilon_*>0\), these prefixes can be chosen so that, for every finite collection of retained nodes and every input, there is a real, even-in-\(x\) harmonic correction \(W_{\rm cor}\) on a neighborhood of \(\mathcal C_L\) with
\[
  q_m[W_*+W_{\rm cor}](\rho_j^v)=0
                \quad\text{at the selected nodes},\qquad
  \mathcal L_l(W_{\rm cor})\le\varepsilon_* .                     \tag{P31}
\]
The correction is a finite sum, with no limit across infinitely many directions required. All fixed derivative norms on the wedge with a factor \(e^{c\Phi_{\mu+1}(R)}\) for some fixed \(c>0\) are bounded uniformly over the finite collections and inputs, with an additional interior estimate using \(e^{c'\Phi_\mu(R)}\) on \(|x|\le t/2,\ t\ge0\). One can require any fixed finite number of these derivative norms to be at most \(\varepsilon_*\) as well. All bounds are uniform for \(0<\kappa\le\kappa_*\) with the above convention on the starting indices. The correction adds no new singularities and no source in the open wedge.


## 2. A holomorphic function with prescribed values on one shifted sector

Fix a direction \(m\) for now. The following tube is in the **translated** variables
\[
       \tau=t+B,\qquad \sigma=s+B h_m,\qquad
       \mathcal T=\{\Re\tau>0,\quad
                  (\Re\tau)^2>(\Im\tau)^2+2(\Im\sigma)^2\}.
\]
Put \(Z=\tau^2+\sigma^2\), \(v=\sigma/\sqrt Z\). Then
\(\Re Z>|\sigma|^2,\ |v|^2<\cos(\arg Z)\).
On the new line \((t,s)=(c_m\rho,\gamma_m\rho)\), the variables become
\[
    (\tau,\sigma)=(c_m\zeta,\gamma_m\zeta),\quad
       \zeta=\rho+T_m,\qquad Z=\zeta^2,\quad v=\gamma_m ,
\]
and the open sector is exactly \(|\arg\zeta|<\psi_m\). On another direction \(l'\) (the index is denoted by \(l'\) to distinguish it from the weight exponent), use its own \(\zeta=\rho+T_{l'}\). The same translated coordinates of step \(m\) then read
\[
          \tau=c_{l'}\zeta,\qquad
          \sigma=\gamma_{l'}\zeta+B(h_m-h_{l'}).                 \tag{P32}
\]
The difference in the second coordinate is purely real, so the defining inequality of the tube is unchanged. In particular **the full closed sector** \(|\arg\zeta|\le\psi_{l'}\) lies in the closed tube. This property need not hold if all directions use the same radial translation length.

Suppose a scalar function \(f(\zeta)\) is holomorphic on the new open sector, with six continuous logarithmic derivatives on the two sides away from zero. Let \(F(w)=f(e^{w/2})\). Assume that on the closed strip \(|\Im w|\le\vartheta_m=2\psi_m\) the integrals in \(\Re w\) of the moduli of \(F\) and its derivatives through order six are at most \(M_f\), and these functions tend uniformly to zero at both ends. With Fourier convention \(\widehat F(\nu)=\int_\mathbb R F(y)e^{-i\nu y}dy\) one has
\[
             |\widehat F(\nu)|\le C M_f
                        e^{-\vartheta_m|\nu|}(1+|\nu|)^{-6}.
\]
Indeed shift the integral to the lower side for \(\nu>0\) and the upper side for \(\nu<0\), using the uniform end decay and then the continuous traces (the shift can equivalently be performed on each finite rectangle by continuity). Integrate by parts on the side six times for \(|\nu|\ge1\).

Use the following extension:
\[
 \begin{split}
       n_m(\nu)&=\lceil 2|\nu|\cot\vartheta_m\rceil,\\
       \mathcal E_m f(Z,v)&=
          \frac1{2\pi}\int_\mathbb R \widehat F(\nu)
                  e^{i\nu\operatorname{Log}Z}
                           (v/\gamma_m)^{n_m(\nu)}\,d\nu .         \tag{P33}
 \end{split}
\]
For \(\omega=|\arg Z|<\pi/2\) the bound \(|v|^2\le\cos\omega\) gives the exponent per unit \(|\nu|\)
\[
                 \omega+\cot\vartheta_m
                                  \log(\cos\omega/\gamma_m^2).
\]
Its derivative is \(1-\cot\vartheta_m\tan\omega\), so the maximum equals \(\vartheta_m\) at \(\omega=\vartheta_m\), using \(\cos\vartheta_m=\gamma_m^2\). The ceiling costs at most \(\max(1,1/\gamma_m)\). The integral is absolutely and locally normally convergent with size at most \(C_m M_f\) on the tube, and is continuous on its boundary wherever \(\Re Z>0\). It is holomorphic inside. On the new ray Fourier inversion gives \(f(\zeta)\), first for positive \(\zeta\), then on the sector by holomorphy and continuity. When \(f\) is real on the positive ray, (P33) is invariant under simultaneous conjugation of its inputs and output because the exponent \(n_m\) is even as a function of \(\nu\).

For every other fixed direction \(l'\), (P32) gives \(Z=\zeta^2+O_{m,l'}(|\zeta|+1)\) and \(v=\gamma_{l'}+O_{m,l'}(1/|\zeta|)\) uniformly throughout its closed sector at large \(|\zeta|\). The argument of \(Z\) differs from \(2\arg\zeta\) by \(O_{m,l'}(1/|\zeta|)\). The strict inequality
\[
          \vartheta_{l'}+\cot\vartheta_m
                        \log(\gamma_{l'}^2/\gamma_m^2)
                                     <\vartheta_m               \tag{P34}
\]
follows from the unique maximum just computed. Since \(\gamma_{l'}>0\), the integrand in (P33) retains an exponentially decreasing bound in \(|\nu|\) on slightly enlarged relative complex disks about the tangential coordinates of those ray points, including the sector sides. Explicitly take the disk radii \(\delta_{m,l'}|\zeta|\) small so \(Z\) avoids the logarithmic cut, \(v\) stays near \(\gamma_{l'}\), and the strict gap in (P34) loses at most half its size. This defines a continuation even where those disks leave the original tube. Cauchy's estimates give every fixed number of derivatives there, with constants depending on \(m,l'\), and with a factor \(|\zeta|^{-1}\) per ordinary derivative. No uniform positive gap between infinitely many directions has been used.

## 3. A harmonic correction with exact vanishing on all earlier directions

Define the nonzero real constant and the polynomial
\[
 \begin{split}
       C_m^*&=6!\,c_m^5(1+h_m^2)^3
                               \prod_{j<m}(\gamma_m-c_m h_j)^7,\\
       P_m(t,s)&=(s-h_m t)^6 \prod_{j<m}(s-h_j t)^7 .
 \end{split}
\]
An empty product is one. Put
\[
   G(t,s)=(C_m^*)^{-1}P_m(t,s)\,e^{-A_m\mathfrak h(Z)}
                                           \mathcal E_m f(Z,v),
  \qquad
   W(t,x,s)=-\partial_x\!\left[
                  x\,\operatorname{avg}_{\nu\in S^2}
                             G(t+i x\nu_1,s+i x\nu_2)\right].     \tag{P35}
\]
The average uses normalized area. The formula for \(W\) initially makes sense at small \(x\) and will be continued by a deformed contour throughout the shifted wedge. For real inputs it is real by the conjugation property, and even in \(x\). The expansion of the bracket at \(x=0\) is
\[
            \sum_{k\ge0}
               \frac{(-1)^k x^{2k+1}}{(2k+1)!}
                           (\partial_t^2+\partial_s^2)^k G .
\]
Indeed odd moments vanish, and the average of the \(2k\)-th power of a linear form on the sphere is the \(k\)-th power of the squared coefficient length divided by \(2k+1\), by rotation and the uniform one-coordinate distribution. Apply this polynomial identity to commuting derivatives. The expansion shows harmonicity and
\[
            \partial_x^{2k} W|_{x=0}
                     =(-1)^{k+1}(\partial_t^2+\partial_s^2)^kG,
                   \qquad \partial_x^{2k+1}W|_{x=0}=0 .
\]
In \(\partial_x D\) the top derivative at \(x=0\) is \(t^5\partial_x^6\), with all remaining terms of order at most five and polynomial coefficients. Consequently the trace \((\partial_x D W)|_{x=0}\) consists of
\(t^5(\partial_t^2+\partial_s^2)^3G\) plus derivatives of \(G\) of order at most five with polynomial coefficients. Along each earlier ray \(j<m\) every term is zero, because of the seventh power in \(P_m\), so even the full radial integrals in (P28) vanish there. Along ray \(m\) all six derivatives must fall on \((s-h_m t)^6\). The surviving multiplier is exactly \(C_m^*\rho^{5+7m}\). We obtain
\[
     F_j[W](\rho)=0\quad(j<m),\qquad
     F_m[W](\rho)=\rho^{5+7m}e^{-A_m\mathfrak H(\rho+T_m)}
                                                    f(\rho+T_m). \tag{P36}
\]
This holds on real positive radii and hence wherever the right side is continued. In particular no lower trace terms are being estimated by a high-frequency approximation.

### Continuation and estimates up to and beyond the shifted faces

For \(0\le x\le t+\sqrt2 L\) parameterize the first two spherical coordinates in (P35) as \(r(\cos\varphi,\sin\varphi)\), \(0\le r\le1\). The remaining scalar weight for \(r\) is \(r/\sqrt{1-r^2}\,dr\), integrable of mass one, and the angular measure is \(d\varphi/(2\pi)\). For each \(r\) move \(\varphi\) to \(\varphi+i\chi(\varphi)\) with \(\sinh\chi(\varphi)=\sin\varphi\), including \(1+i\chi'(\varphi)\) in the differential. This factor is bounded. With \(X=xr\) write
\[
   \tau'=\tau+i X\cos(\varphi+i\chi),\qquad
   \sigma'=\sigma+i X\sin(\varphi+i\chi).
\]
For real initial coordinates one computes
\[
 \begin{split}
   \Re\tau'&=\tau+X\sin^2\varphi,\\
   (\Re\tau')^2-(\Im\tau')^2-2(\Im\sigma')^2
        &=\tau^2-X^2+2X(\tau-X)\sin^2\varphi .                  \tag{P37}
 \end{split}
\]
Thus the deformed contour is strictly inside the tube since \(\tau-X\ge B-\sqrt2 L>10\). The same is true on complex disks about the real variables of sufficiently small **fixed** radii: the change in the second expression is at most \(C\epsilon(1+\tau)\) for radius \(\epsilon\), since it depends only on the real and imaginary parts of \(\tau'\) and the imaginary part of \(\sigma'\). The possibly large real part of \(\sigma'\) does not enter. The inequality at the initial real point has lower bound \((B-\sqrt2 L)\tau\).

For small \(x\) the contour deformation agrees with the initial formula by homotopy inside the tube, using periodicity. The deformed integral thereafter defines the analytic continuation, including the outside \(x\) derivative by holomorphic differentiation on smaller disks. For negative \(x\) use evenness, with agreement near \(x=0\). Harmonicity and reality continue by analytic identity. Throughout the deformed contours, uniformly also in \(m\),
\[
                  |(\tau')^2+(\sigma')^2|\asymp
                     (\tau+|\sigma|)^2\asymp (1+R)^2 .
\]
To check the first lower bound at real initial coordinates, normalize \(\tau+|\sigma|=1\), \(0\le X\le\tau\). On this compact parameter range a zero would give \(\sigma'=0\) by \(\Re Z'\ge|\sigma'|^2\), then \(\tau'=0\), contradicting \(\Re\tau'\ge\tau\) and the normalization. The constants persist on smaller fixed complex disks by continuity and the quadratic formula for \(Z'\). The last comparison uses the bounded translations, \(\tau\ge10\) and \(|x|\le\tau\).

For \(\Re Z'\ge0,\ |Z'|\) large,
\[
    \Re\mathfrak h(Z')\ge c\left(
           \frac{\Re Z'}{\log^\mu(e+|Z'|)}
             +\frac{|Z'|}{\log^{1+\mu}(e+|Z'|)}\right).
\]
Indeed if \(\omega=|\arg Z'|\), the absolute angle of \(\mathfrak h\) equals
\(\omega-\mu|\arg\operatorname{Log}(C_0+Z')|\) for large \(|Z'|\); the subtracted quantity is nonnegative and at most \(\omega\), and is at least \(c_\mu/\log(e+|Z'|)\) when \(\omega\ge\pi/4\). The remaining angles have positive cosine bounded away from zero. On \(|x|\le t/2,\ t\ge0\), (P37) yields the stronger \(\Re Z'\ge c(1+R)^2\), because its margin controls \(\tau^2\) and \(\Re Z'\) additionally contains \(|\sigma'|^2\), with \(|\sigma-\sigma'|\le C\tau\). These bounds and the uniform tube bound in (P33), followed by fixed-disk Cauchy estimates, yield for any multi-index \(\beta\)
\[
 \begin{split}
    |\partial^\beta W|&\le C_{m,\beta} M_f
                             e^{-c_1\Phi_{1+\mu}(R)}
                                       &&\text{on }\mathcal C_L,\\
    |\partial^\beta W|&\le C_{m,\beta}M_f e^{-c_1\Phi_\mu(R)}
                                  &&(|x|\le t/2,\ t\ge0),\\
    \mathcal L_l(W)&\le C_m M_f .
 \end{split}                                                       \tag{P38}
\]
The rate \(c_1>0\) can be fixed for all \(m\) by \(A_m\ge A_\infty\); the polynomial degree may increase with \(m\) but is finite at each step. The face estimate uses \(1+\mu<l\). The constants in (P38) may depend on the fixed weight and face parameters.

### Later-direction bounds

For \(l'>m\) and \(|\arg\zeta|\le\psi_{l'}\), \(\rho=\zeta-T_{l'}\), (P32) and (P34) give analytic extensions of the factors in (P35) about the large ray points. In (P32), \(\Re\mathfrak H(\zeta)\ge c_{l'}\Phi_\mu(|\zeta|)\) for large \(|\zeta|\), because \(\cos(2\psi_{l'})=\gamma_{l'}^2>0\). Moreover
\[
    |\mathfrak h(Z)-\mathfrak H(\zeta)|\le C_{m,l'}(1+|\zeta|)
\]
including on fixed small disks in the two tangential variables about these points. In fact \(Z=\zeta^2+O_{m,l'}(|\zeta|+1)\), and the derivative of \(\mathfrak h\) is bounded on the indicated segments at large radius. The trace formula used in (P36) involves only finitely many tangential derivatives. Applying fixed-disk Cauchy bounds to \(G\), and absorbing polynomial and linear-exponential losses into any stated fixed gap, gives
\[
  |(\zeta\partial_\zeta)^j F_{l'}[W](\zeta-T_{l'})|
       \le C_{m,l',j,\epsilon}M_f
                 e^{-(A_m-\epsilon)\Re\mathfrak H(\zeta)}
                     \qquad(0<\epsilon<A_m) .                    \tag{P39}
\]
This holds for any fixed \(j\), in particular \(0\le j\le6\), on the full later closed sector at large radius. The constants need not be uniform in \(m,l'\). The strict inequality (P34) is used before differentiating the extension, so iteration need not increase the number of input derivatives on the original sector.

## 4. Exterior data and exact half-plane interpolation

Use \(\zeta=\rho+T_m,\ w=\zeta^{\alpha_m}\); the shifted critical sector of \(\zeta\) maps to \(\Re w>0\). Let \(\mathcal N(b)\) be the norm
\[
       \max_{0\le j\le6}
          \sup_{\Re w\ge0,\ w\ne0}
                (1+|w|)^{-j}|(w\partial_w)^j b(w)| .             \tag{P40}
\]
The space consists of holomorphic functions with the indicated continuous derivatives on the two sides off zero. On an exterior part \(|w|\ge L_1\) use the same norm \(\mathcal N_{\rm ext}\) for holomorphic data on its interior with continuous derivatives on the indicated closure. These are complete by uniform convergence of derivatives on compact subsets of the stated regions, the holomorphic limit theorem and preservation of the weighted bounds. In this notation choose
\[
 \begin{split}
     f(\zeta)&=\zeta^6(1+\zeta)^{-50} b(\zeta^{\alpha_m}),\\
     H_m(\zeta)&=(\zeta-T_m)^{5+7m}\zeta^6(1+\zeta)^{-50}
                                            e^{-A_m\mathfrak H(\zeta)} .
 \end{split}                                                       \tag{P41}
\]
Then \(f\) satisfies §2 with \(M_f\le C_m\mathcal N(b)\). Indeed each of the six derivatives in \(\log\zeta\) costs at most a factor \(C_m(1+|\zeta|^{\alpha_m})\) in the bound from (P40), and \(6-50+6\alpha_m<0\). The power six gives integrable decay in \(\log|\zeta|\) at zero. By (P36) the new-direction static reading is
\[
                       F_m[W](\rho)=H_m(\zeta)b(w).              \tag{P42}
\]

Fix a sufficiently large \(L_0\), chosen before a particular input, and let \(L_1=L_0^{\alpha_m}\). Among both positive nodes (P30) of every pair of this direction retain a common tail for which the numbers
\[
            w_d=(\rho_j^v+T_m)^{\alpha_m},\quad d=(j,v),
         \qquad w_d>10L_1,\quad L_1\sum_d w_d^{-1}<1/100         \tag{P43}
\]
have the indicated bounds. This is possible after finitely many deletions since for fixed \(\kappa>0\) the sum over either endpoint is finite by the given hypothesis. If this leaves an empty list there is no constraint in that direction.

There is a real-structure-preserving linear interpolation operator \(\mathcal P\) from the exterior space to the full half-plane space with
\[
           (\mathcal P a)(w_d)=a(w_d),\qquad
                  \mathcal N(\mathcal P a)\le C\mathcal N_{\rm ext}(a)
                                                                    \tag{P44}
\]
uniformly over \(L_1\ge1\) and lists with (P43). To prove it, use
\[
              B_*(w)=\prod_d\frac{w_d-w}{w_d+w}.
\]
The product converges normally on compact sets away from its poles since \(\sum_d 1/w_d<\infty\). It has modulus at most one on the closed right half-plane. Its derivatives of each fixed order through six are uniformly bounded there. In fact the \(j\)-th derivative of one factor for \(j\ge1\) has magnitude at most \(2j!/w_d^j\); use the product rule and the bounded reciprocal sum. On \(|w|\le4L_1\) each denominator is nonzero and the product and its reciprocal are bounded by absolute constants using the sum in (P43), for instance by bounding the logarithms of its factors. Cauchy's estimates therefore bound the derivatives of \(1/B_*\) scaled by \(L_1^j\) on \(|w|\le3L_1\).

Take a real smooth radial cutoff \(\chi\) equal to zero up to \(L_1\), equal to one from \(2L_1\) onwards, obtained from a fixed scaled cutoff. Put
\[
   g=(\bar\partial\chi)a/B_*,\qquad
   \mathcal Cg(w)=\frac1\pi\int_{\mathbb C}
                                  \frac{g(z)}{w-z}\,dA(z),
           \qquad \mathcal P a=\chi a-B_*\,\mathcal Cg .          \tag{P45}
\]
Extend \(g\) by zero off the supporting right half-annulus. In the missing interior disk \(\chi a\) means zero. Since \(\bar\partial(1/(\pi w))=\delta_0\) distributionally, the expression is holomorphic in the open right half-plane. The kernel identity follows by integrating by parts outside a small disk and taking its boundary mean as the radius tends to zero. Local integrability of the Cauchy kernel gives continuity of \(\mathcal Cg\), and (P43) gives the claimed equality at every node.

Here are derivative estimates at the boundary, including across the ends of the supporting half-annulus. Write \(\mathcal D=w\partial_w+\bar w\partial_{\bar w}\), the real dilation generator. By changing variables under dilation,
\(\mathcal D^j\mathcal Cg=\mathcal C((1+\mathcal D)^j g)\) for \(0\le j\le6\). There is no transverse boundary derivative of the zero extension since dilations preserve the half-plane. The identity follows by differentiating the rescaled integrand, which on bounded changes of scale has common compact support and bounded radial derivatives, against the locally integrable kernel. The new densities have supremum at most \(C L_1^{j-1}\mathcal N_{\rm ext}(a)\), by the scaled cutoff, (P40) and the reciprocal estimates. The absolute kernel integrates on the supporting annulus to at most \(C L_1\) uniformly in \(w\), by scaling and the integrable point singularity. Thus the dilation derivatives of \(\mathcal Cg\) cost \(C L_1^j\mathcal N_{\rm ext}(a)\), with continuous boundary values. On \(|w|\ge L_1/2\) this suffices after the weights in (P40), including products with \(B_*\) whose \(k\)-th dilation derivative costs \(C(1+|w|)^k\). On \(|w|<L_1/2\) differentiate the separated kernel instead: each fixed dilation derivative is at most \(C/L_1\) on the support, so all these costs are at most \(C\mathcal N_{\rm ext}(a)\). The term \(\chi a\) satisfies the same weighted estimates immediately. On holomorphic functions \(\mathcal D=w\partial_w\), including its iterates. This proves (P44). The construction commutes with conjugation \(a(w)\mapsto\overline{a(\bar w)}\) by the symmetry of the cutoff, product and area integral. One could also enforce this by averaging the two conjugate operators.

## 5. The radial correction in the shifted sector

It would in general be invalid to evaluate \(b((\rho/v+T_m)^{\alpha_m})\) with \(v\) real as \(\zeta=\rho+T_m\) approaches a complex sector boundary. The variable \(\rho/v+T_m\) can leave the sector. We first change variables on the **real positive ray**. Put
\[
 u=\frac{\zeta}{\rho/v+T_m},\qquad
 v=v(\zeta,u)=\frac{u(\zeta-T_m)}{\zeta-uT_m},\qquad
       \frac{\partial v}{\partial u}
                =\frac{\zeta(\zeta-T_m)}{(\zeta-uT_m)^2}.         \tag{P46}
\]
Here \(u\) is only an integration variable. The interval \([0,1]\) is preserved in increasing order and the displaced argument is now \(\zeta/u\). For \(|\zeta|\ge L_0>4T_m\) in the closed sector, define
\[
 \begin{split}
     K_m(\zeta,u)&=L_{\zeta-T_m}(v(\zeta,u))\,v(\zeta,u)^{-3}
                                      \frac{\partial v}{\partial u},\\
    (\mathcal K_m b)(w)
         &=\int_0^1 K_m(\zeta,u)
                    \frac{H_m(\zeta/u)}{H_m(\zeta)}
                            b(w/u^{\alpha_m})\,du.               \tag{P47}
 \end{split}
\]
This gives the analytic continuation of the normalized integral in (P28) for input (P42). No continuation of the original integrand through a forbidden ray has been assumed. The ratio \(v/u\) stays in a fixed disk about one avoiding zero and the cut if \(L_0\) is sufficiently large. Use this branch for the fractional powers of \(v\). From (P46) and the absolute series of \(L\),
\[
     |(\zeta\partial_\zeta)^j K_m(\zeta,u)|
                      \le C_{m,j}\kappa^2|\zeta|^{-2}u^{-3/2}
                                   \qquad(0<u\le1,\ 0\le j\le6). \tag{P48}
\]
For detail, \(v/u,\ \partial_u v\), their fixed logarithmic \(\zeta\)-derivatives and the indicated inverse powers of \(v/u\) are bounded by the displayed rational formulas. The factor \(1-v=(1-u)\zeta/(\zeta-uT_m)\) has a uniform bound with each fixed derivative. In each differentiated \(L\)-term, powers of the summation index cost at most a fixed polynomial times a constant to that index, still summable against the two factorials and \(|\zeta-T_m|^{-2j}\) in the term of order \(j\). Factoring out \(\kappa^2|\zeta|^{-2}\) is valid uniformly up to \(\kappa_*\).

We give the growth estimates justifying division by \(H_m\) and differentiation. On this fixed closed sector, for large \(|\zeta|\),
\[
 \begin{split}
   \Re\mathfrak H(\zeta)&\ge c_m'\Phi_\mu(|\zeta|),\qquad
   \Re(\zeta\partial_\zeta)\mathfrak H(\zeta)
                                      \ge c_m'\Phi_\mu(|\zeta|),\\
   |(\zeta\partial_\zeta)^j\mathfrak H(\zeta)|
                                      &\le C_{m,j}\Phi_\mu(|\zeta|)
                                                      \quad(j\ge0).
 \end{split}
\]
The first two follow directly from \(\cos(2\psi_m)=\gamma_m^2>0\) and the derivative formula
\[
     (\zeta\partial_\zeta)\mathfrak H(\zeta)
       =2\mathfrak H(\zeta)
          \left(1-\frac{\mu\zeta^2}
              {(C_0+\zeta^2)\operatorname{Log}(C_0+\zeta^2)}\right).
\]
The remaining estimates follow by Cauchy on relative disks inside a slightly larger sector. Therefore, with
\[
        \Delta(\zeta,u)=\mathfrak H(\zeta/u)-\mathfrak H(\zeta),
           \qquad I(\zeta,u)=
                   \int_1^{1/u}\Phi_\mu(v'|\zeta|)\,\frac{dv'}{v'},
\]
we have \(\Re\Delta\ge c_m'I\) and every fixed logarithmic \(\zeta\)-derivative of \(\Delta\) is bounded by \(C_{m,j} I\), by radial integration. For large \(|\zeta|\),
\(I\ge \Phi_\mu(|\zeta|)(1/u-1)\), since \(\Phi_\mu(r)/r\) is eventually increasing. Polynomial factors in \(I\) from differentiating the exponential can thus be absorbed into half its decay rate. The elementary factors in \(H_m(\zeta/u)/H_m(\zeta)\) and their logarithmic derivatives cost only a fixed power of \(1/u\) depending on \(m\), since all denominators are separated from zero there. In particular, through six such derivatives the bound is
\[
        C_m u^{-C_m}
           \exp[-c_m''\Phi_\mu(|\zeta|)(1/u-1)] .                 \tag{P49}
\]
At \(u=1\) this is just a bounded estimate and the integral near one causes no singularity.

On \(b(w/u^{\alpha_m})\) the \(j\)-th logarithmic derivative costs at most
\(C_j(1+|w|)^j u^{-j\alpha_m}\mathcal N(b)\), since
\(\zeta\partial_\zeta=\alpha_m w\partial_w\).
Combined with (P48)–(P49), these inequalities provide local and boundary domination of the integrand through the required derivatives and prove
\[
              \mathcal N_{\rm ext}(\mathcal K_m b)
                    \le C_m\kappa^2 L_0^{-2}\mathcal N(b).         \tag{P50}
\]
The constants need not be uniform in \(m\), but do not depend on the selected nodes or on \(L_0\) once \(L_0\) exceeds the fixed thresholds. Every fixed inverse power of \(u\) is integrable after multiplication by \(\exp(-c_m''(1/u-1))\). This also proves holomorphy by local dominated convergence.

### The same radial correction on previously given data

Suppose \(F\) on the new ray has the holomorphic exterior bounds
\[
       |(\zeta\partial_\zeta)^j F(\zeta-T_m)|
                      \le C(1+|\zeta|)^C
                                    e^{-A'\Re\mathfrak H(\zeta)}
               \quad (0\le j\le6),\qquad A'>A_m.                \tag{P51}
\]
Use the same substitution (P46) in (P28). The normalized data for this input are
\[
        a(w)=\frac{F(\zeta-T_m)+\int_0^1 K_m(\zeta,u)
                                   F(\zeta/u-T_m)\,du}
                              {H_m(\zeta)} .                      \tag{P52}
\]
This expression is holomorphic on the exterior half-plane part, with
\[
                 \mathcal N_{\rm ext}(a)\longrightarrow0
                         \quad\text{as }L_0\to\infty             \tag{P53}
\]
uniformly for a common family bound in (P51). Indeed the inverse \(H_m(\zeta)^{-1}\) costs a fixed polynomial times \(e^{A_m\Re\mathfrak H(\zeta)}\) through its six logarithmic derivatives. The product in the integral has exponential bound
\[
      e^{-(A'-A_m)\Re\mathfrak H(\zeta)}
                  e^{-A'\Re\Delta(\zeta,u)}.
\]
The first factor absorbs all powers of \(|\zeta|\), uniformly tending to zero even on the sides of this fixed sector. The second absorbs all fixed powers of \(1/u\) as in (P49). The direct term is easier. These estimates prove (P53), without any uniform gap in \(m\) or loss of the shifted angular sector.


## 6. Exact solution and uniform choice of the retained tails

First fix one direction and an exterior input satisfying (P51). By (P44) and (P50) increase \(L_0\) so that \(\|\mathcal K_m\mathcal P\|\le 1/2\) in the exterior norm, uniformly for (P43) and \(0<\kappa\le\kappa_*\). For the normalized input (P52) solve
\[
      d_*=-\big(I+\mathcal K_m\mathcal P\big)^{-1}a,\qquad
      b=\mathcal P d_*,\qquad
               \mathcal N(b)\le 2C\mathcal N_{\rm ext}(a).        \tag{P54}
\]
The inverse is given by the norm convergent Neumann series. Real inputs retain the conjugation symmetry by (P45) and the real branches on the positive axis in (P46)–(P47). At every retained \(w_d\) we have
\[
     b(w_d)+(\mathcal K_m b)(w_d)
        =d_*(w_d)+(\mathcal K_m\mathcal P d_*)(w_d)
        =-a(w_d).
\]
Together with (P42), (P47) and (P52), this says exactly
\(\mathcal R(F+F_m[W_m])(\rho_j^v)=0\), where \(W_m\) is (P35) with the choice (P41), (P54). All terms were normalized by the same nonzero \(H_m(\rho_j^v+T_m)\). Thus both actual readings in (P28) for each retained pair are cancelled, with the Volterra term included.

We specify the order of choices. Fix a desired highest derivative order \(p\ge0\). For each \(m\), independently of the input and lists, choose a number \(\eta_m\in(0,1]\) so small that \(\mathcal N(b)\le\eta_m\) implies, by (P38) and (P41), a bound \(\varepsilon_*2^{-m-1}\) for the face integral and for each weighted derivative norm there through order \(p+m\), using the displayed rate \(c_1\) in both regions. These choices involve only the extension constants. For each fixed order above \(p\), the finitely many earlier directions still have uniform bounds at that order by (P38).

Now take the input on ray \(m\) to be
\[
              F=F_m[W_*]+\sum_{0\le i<m} F_m[W_i].
\]
For setting its thresholds one may allow every previous \(W_i\) of the form (P35), (P41) with \(\mathcal N(b_i)\le\eta_i\), including zero. The resulting family satisfies (P51) with an exponent \(A'_m>A_m\). For \(m=0\) use (P29) alone. For \(m\ge1\) choose \(A'_m\) strictly between \(A_m\) and \(A_{m-1}\), then take the losses in (P39) small enough for each of the finitely many \(i<m\). The constants, polynomial powers and exterior radius can be chosen uniformly over this whole family, by (P29), (P39) and the control of \(M_f\) in (P41). This procedure needs no uniform angular separation as \(m\) grows.

Consequently (P53) allows \(L_{0,m}\) to be fixed so large that both the contraction condition and \(2C\mathcal N_{\rm ext}(a)\le\eta_m\) hold. This choice precedes the node selection and is independent of \(\kappa\) in the specified range. For the given \(\kappa>0\) and lists, delete a finite prefix in each direction to obtain (P43) for these \(L_{0,m}\). Any additional prescribed finite lower radius in each direction may be enforced at the same time. No threshold depends on an individual input or on which finite collection will be tested.

Finally, for a finite collection run (P54) through its last direction, using the whole retained list at each selected direction and using zero for any skipped direction. The induction above ensures the required small bounds at every step. By (P36), subsequent corrections have zero static trace on every previous positive ray. Their Volterra contributions there vanish as well since \(\rho/v>0\) for \(0<v\le1,\ \rho>0\). The finite sum \(W_{\rm cor}=\sum_m W_m\) therefore satisfies (P31) and the stated derivative bounds by summation of (P38). In the empty case take the zero sum.

For \(W_*=W_X\) the corrected Green test has precisely the original distributional Laplacian of (P20), because every correction is smooth and harmonic on a neighborhood of the closed wedge. The constants are uniform for \(|X|\le5\). This is a cancellation theorem for the linear tests (P28), with the finite systems controlled independently of their size.
