# Weighted continuation of three-dimensional harmonic polynomials from a cut half-space

The missing angular wedge has opening \(\pi/2\). We use a **single complex line** in the direction \((1,-1,0)\). The two sloping sides of the relevant complex domain can be estimated from real balls in the two measured half-spaces. This gives the exponent \(2\) and the logarithmic threshold \(\lambda>1\), without a subharmonicity claim for the logarithm of a harmonic function in three real dimensions.

## 1. The estimate, including removal of low angular modes

Write \(X=(a,u,s)\in\mathbb R^3,\ R=|X|,\ a=\rho\cos\phi,\ u=\rho\sin\phi\), and let \(S(a,u,s)=(u,a,s)\). Use either pair
\[
\begin{array}{lll}
 \Phi(R)=R^2/\log^\lambda(e+R),&
 \Psi(R)=R^2/\log^{\lambda-1}(e+R),&\lambda>1,\\[2mm]
 \Phi(R)=R^\beta,&\Psi(R)=R^\beta,&1<\beta<2 .
\end{array}                                                       \tag{W1}
\]
Fix any \(\gamma>0\) and any \(L\ge0\). Let \(P\) be a finite sum of homogeneous harmonic polynomials, real or complex, with \(P\circ S=-P\). More generally the same estimates hold with either exchange sign. For \(\rho>L\) set
\[
         I_{\rho,L}=\{\phi\pmod{2\pi}:\rho\cos\phi<-L\}.
\]
At fixed \(\rho,s\) let \(\Pi_L\) be orthogonal projection on this interval in \(L^2(d\phi)\) onto the restrictions of \(1,e^{i\phi},e^{-i\phi}\). The operator is well defined on each such nonempty interval. We impose **no** uniform conditioning assumption on a basis as \(\rho\downarrow L\). Suppose that on the full circle \(P\) has zero modes \(0,\pm1\), at every \(\rho,s\). Put
\[
   E=P-\Pi_L P\quad(a<-L),\qquad
   N_{\gamma,L}(P)=
       \left(\int_{a<-L}|E(X)|^2 e^{-2\gamma\Phi(|X|)}\,dX\right)^{1/2}.
                                                                    \tag{W2}
\]
Here \(dX=\rho\,d\rho\,d\phi\,ds\); a convention with weight \(e^{-\Phi}\) in the squared norm corresponds to \(\gamma=1/2\). Write \(D=\Omega(\Omega^2+1)\) with \(\Omega=a\partial_u-u\partial_a=\partial_\phi\).

**Theorem.** For \(B\ge0\), \(h=B+L+5\) and every multi-index \(\alpha\),
\[
 \sup_{|X|\le B}\left(|\partial^\alpha P(X)|+
                          |\partial^\alpha DP(X)|\right)
 \le C_\alpha\,\exp(C\Psi(h))\,N_{\gamma,L}(P).                  \tag{W3}
\]
The constants depend only on \(\gamma\), the choice in (W1), and for \(C_\alpha\) also the specified derivative. In particular they are independent of the polynomial degree, \(L\) and \(B\). If no projection is subtracted in (W2), the estimate for \(P\) holds without the missing-mode assumption on \(P\). Control of \(DP\) without a missing-mode assumption follows as well by the same proof. For the estimate of \(DP\) in the projected version it is not necessary to assume the missing modes on the full circle. Their absence is used only to recover \(P\).

### Recovering a differentiated harmonic polynomial on the measured side

The angular vector field commutes with the Euclidean Laplacian and reverses sign under exchange of \(a,u\). Hence \(Q=DP\) is a harmonic polynomial with the opposite exchange parity. In the open set \(a<-L\) one has
\[
                             Q=D E                              \tag{W4}
\]
distributionally. Indeed \(D\) differentiates only the angular variable, and kills all three discarded harmonics on the interval. A test function compactly supported in this open set has no endpoint terms in those angular integrations. The projected function is locally square integrable by the slice contraction of the orthogonal projections, without estimates on its three coefficients. Fubini thus proves (W4) even near thin angular intervals. The polynomial \(P\) itself need not be replaced by a globally projected harmonic function.

Choose a fixed radial \(\psi\in C_c^\infty(B(0,1))\) of integral one. For \(X_a<-L-1\), the real harmonic mean identity and (W4) give
\[
 \begin{split}
       Q(X)&=\int Q(Y)\psi(Y-X)\,dY
               =-\int E(Y)D_Y\psi(Y-X)\,dY,\\
       |Q(X)|&\le C(1+|X|)^3
             \exp\!\left(\gamma\sup_{|Y-X|\le1}\Phi(|Y|)\right)
                                                  N_{\gamma,L}(P).
 \end{split}                                                       \tag{W5}
\]
The sign follows from \(\operatorname{div}\Omega=0\), so \(D^*=-D\). The cost of differentiating the translated smooth kernel is at most cubic in \(1+|X|\), by the linear coefficients of \(\Omega\). Reflection gives the same bound on \(X_u<-L-1\) because \(Q\) has definite exchange parity. In the unprojected estimate for \(P\) itself take \(Q=P\) in the mean identity and omit \(D\) on the right. This proves the real-side estimates in both versions. In what follows write \(N\) for the corresponding norm. We can assume \(N>0\) by the mean identity and positivity, or use the argument with any positive upper bound in place of \(N\) and then let that bound decrease to zero.

## 2. Real ball estimate for one complex direction

If \(Q\) is any harmonic polynomial and \(e_0\) any real unit vector, then for a real center \(C_0\), radius \(T>0\) and \(|\zeta|<T\),
\[
       |Q(C_0+\zeta e_0)|
           \le C(T-|\zeta|)^{-3/2}\|Q\|_{L^2(B(C_0,T))}.         \tag{W6}
\]
Here the left side uses the complex polynomial extension. To see this, expand about \(C_0\) in homogeneous degrees \(H_n\). Each is harmonic by degree comparison. Their restrictions to \(S^2\) are mutually orthogonal in different degrees by Green's identity on the unit ball, since the outward derivatives are \(nH_n\). For each degree, the squared norm of point evaluation on the sphere is constant by rotational invariance, and its integral is the dimension by expanding in an orthonormal basis. The dimension is at most \(2n+1\), because the value and normal derivative on one coordinate plane, homogeneous of degrees \(n\) and \(n-1\), determine a harmonic polynomial by the Taylor recursion. Therefore
\[
 |H_n(e_0)|^2\le\frac{2n+1}{4\pi}\|H_n\|_{L^2(S^2)}^2,\qquad
 \|Q\|_{L^2(B(C_0,T))}^2
      =\sum_n\frac{T^{2n+3}}{2n+3}\|H_n\|_{L^2(S^2)}^2 .
\]
Cauchy–Schwarz for \(\sum_n\zeta^n H_n(e_0)\) now gives (W6), using
\(\sum_{n\ge0}(n+1)^2 t^{2n}\le C(1-t)^{-3}\), \(0\le t<1\).
The one-real-direction condition in (W6) is essential for this simple ball argument.

## 3. A complex line whose boundary is controlled by those real balls

For a point \(X_0=(a_0,u_0,s_0)\), \(|X_0|\le B\), let
\[
 F(z)=Q(a_0+z,u_0-z,s_0)/N,\qquad z=x+i y,\qquad
              \mathcal W_h=\{|x|<h+|y|\}.
\]
On the left boundary \(z=-h-|y|+i y\), choose the real ball of center and radius
\[
          C_-=(a_0-h-2|y|,u_0+h+2|y|,s_0),\qquad T=2|y|+1 .
\]
The complex point of evaluation differs from \(C_-\) by
\((|y|+i y)(1,-1,0)\), hence by \(\zeta e_0\) with
\(e_0=(1,-1,0)/\sqrt2\) and \(|\zeta|=2|y|\). The gap in (W6) equals one. The **whole** real ball lies in \(a<-L-1\) since its largest first coordinate is at most \(a_0-h+1\le-L-4\). On the right boundary \(z=h+|y|+i y\) use
\[
          C_+=(a_0+h+2|y|,u_0-h-2|y|,s_0)
\]
and the same radius. The displacement is \((-|y|+i y)(1,-1,0)\) and the whole ball lies in \(u<-L-1\). Thus (W5)–(W6), including the ball volume factor, imply
\[
           \log^+ |F(x+i y)|\le C\Phi(h+|y|)
                                     \quad (|x|=h+|y|).           \tag{W7}
\]
For detail, on both balls and their unit neighborhoods the norm of the real argument is at most \(C_0(h+|y|)\) for an absolute \(C_0\). For \(t\ge5\), \(\sup_{r\le C_0t}\Phi(r)\le C\Phi(t)\). In the logarithmic case this follows by splitting at \(\sqrt t\) and comparing logarithms above it. All logarithms of the remaining polynomial factors are \(O(\Phi(t))\). The bound is thus uniform in the initial polynomial and \(B,L\). The equality of the complex-line distance with \(T-1\), made possible by the tangential shift of each center, is what gives slopes exactly \(1\) and \(-1\).

## 4. A shifted-sector maximum principle, with the global growth bound

In the upper part of \(\mathcal W_h\) put \(w=h-i z\), so that \(\Re w=h+y,\ |\Im w|<\Re w\). In the lower part put \(w=h+i z\), with \(\Re w=h+|y|\). Use a holomorphic function on this closed sector away from zero given by
\[
  H(w)=
  \begin{cases}
     w^2[\operatorname{Log}(A+w)]^{-(\lambda-1)},
                           &\text{in the logarithmic case},\\
     w^\beta,              &\text{in the power case}.
  \end{cases}
\]
Use principal branches and a fixed sufficiently large \(A>1\) depending only on \(\lambda\). There are constants \(c,C>0\) such that throughout \(\Re w\ge5,\ |\arg w|\le\pi/4\),
\[
            c\Phi(|w|)\le \Re H(w)\le |H(w)|\le C\Psi(|w|).      \tag{W8}
\]
For the power case use \(\cos(\beta\pi/4)>0\). For the other case let \(\mu=\lambda-1>0\), \(\theta=|\arg w|\), and \(\delta=|\arg\operatorname{Log}(A+w)|\). The two arguments have the same sign and \(0\le\delta\le\theta/\log A\), since \(|\arg(A+w)|\le\theta\) and \(\log|A+w|\ge\log A\). Take \(\log A\ge\max(1,\mu)\), so \(|\arg H|=2\theta-\mu\delta\) lies in \([0,\pi/2]\). For \(\theta\le\pi/8\) its cosine is bounded below by a positive constant. For \(\theta\ge\pi/8\), \(|\arg(A+w)|\) has a positive lower bound depending on \(A\) on this range because \(|w|\ge5\) and \(|\Im w|\ge |w|\sin(\pi/8)\). Consequently \(\delta\ge c_A/\log(e+|w|)\) by the arctangent formula. The angle of \(H\) stays at least \(\mu\delta\) away from \(\pi/2\) in absolute angle, and the cosine is at least \(c_{\mu,A}/\log(e+|w|)\). Since \(|\operatorname{Log}(A+w)|\) is comparable to \(\log(e+|w|)\), (W8) follows.

Let
\[
                  M=\max_{|x|\le h}\log^+ |F(x)|.
\]
On the base \(y=0,\ |x|\le h\) of either half-domain, \(2h\Re(1/w)=2h^2/(h^2+x^2)\ge1\). On the slanted boundaries (W7) and (W8) give a majorant \(C_1\Re H(w)\). Therefore throughout each half-domain
\[
          \log^+ |F(z)|\le C_1\Re H(w)+2h M\Re(1/w).             \tag{W9}
\]
Indeed the left side is subharmonic in this **one complex variable**. The right side is nonnegative harmonic and majorizes it on the indicated edges. On a remote horizontal cut \(y=\pm Y\), \(|w|\) is between \(h+Y\) and \(\sqrt2(h+Y)\). The lower bound in (W8) dominates the logarithm of any fixed polynomial there as \(Y\to\infty\). The cut height may depend on the polynomial, but \(C_1\) does not. Apply the maximum principle in the truncated half-domain and let the cut move out. This proves (W9).

On \(|y|=3h\) inside \(\overline{\mathcal W_h}\) the second term of (W9) is at most \(M/2\), and the first is at most \(C_2\Psi(h)\). On the slanted sides of the bounded region \(\mathcal W_h\cap\{|y|<3h\}\), (W7) likewise gives at most \(C_3\Psi(h)\). Apply the maximum principle once more, now across the base in this bounded region. It gives
\[
                      M\le C_4\Psi(h)+M/2 .
\]
Thus \(|F(0)|\le\exp(2C_4\Psi(h))\), yielding (W3) for \(Q\) without derivatives. In particular the constant at a fixed real point does not depend on the degree. The mechanism uses the logarithmic improvement on the angular sides of the sector, where the real part of \(w^2\) itself vanishes.

## 5. Inversion of the angular multiplier and all derivative bounds

At a full real circle the multiplier of \(D\) in mode \(m\) is \(im(1-m^2)\). Under the missing-mode hypothesis the inversion formula for the finite Fourier polynomial \(P\) gives
\[
      \|P(\rho,\cdot,s)\|_\infty
       \le \left(\sum_{|m|\ge2}\frac{1}{|m|(m^2-1)}\right)
                                  \|Q(\rho,\cdot,s)\|_\infty .   \tag{W10}
\]
Each circle lies on a sphere centered at zero. The estimate therefore recovers the supremum of \(P\) on the entire ball with a constant independent of degree. At the axis use continuity. In particular the inversion is **after** continuation of \(Q\) to full circles. Restricted-arc inversion with uncontrolled low-mode constants has not been used.

For any fixed derivative, use the harmonic mean identity on a real unit ball with the smooth kernel in (W5), now moving the derivative to the kernel. This uses the established supremum on the ball of radius \(B+1\). Since \(\Psi(h+1)\le C\Psi(h)\) for \(h\ge5\), (W3) follows. In particular it holds on the portions with \(a\le-2L\) as well as anywhere in the missing quadrant.

There is also a single bound for derivatives of all orders. For \(n=|\alpha|\ge1\) put
\[
  T_n=\begin{cases}
     \sqrt n\,\log^{(\lambda-1)/2}(e+n),&\text{logarithmic case},\\
     n^{1/\beta},&\text{power case}.
  \end{cases}
\]
For \(V=P\) or \(Q\) as permitted above, one has
\[
 \sup_{|X|\le B}|\partial^\alpha V(X)|
       \le C^{n+1} n! T_n^{-n}\exp(C\Psi(h))\,N.                  \tag{W11}
\]
Indeed (W6) on the real ball of radius \(2T_n\) about \(X\) bounds the complex polynomial \(V(X+\zeta e_0)\) on \(|\zeta|=T_n\) by a constant times its real supremum on that ball. The volume factor cancels \(T_n^{-3/2}\). Apply Cauchy's estimate in \(\zeta\), and use
\(\Psi(h+2T_n)\le C(\Psi(h)+\Psi(T_n))\), \(\Psi(T_n)\le C n\). These inequalities follow by comparing the larger argument to at most three times itself and, in the logarithmic case, using \(\log(e+T_n)\ge c\log(e+n)\). For mixed derivatives the polarization identity for a symmetric \(n\)-linear form bounds its norm on unit vectors by \(n^n/n!\) times its diagonal supremum. Indeed sum the diagonal values on \(\sum_{i=1}^n\epsilon_i v_i\), with signs \(\prod_i\epsilon_i\), over \(\epsilon_i=\pm1\), and divide by \(2^n n!\). The loss is at most \(e^n\) and is absorbed into \(C^{n+1}\).

In the logarithmic case one can thus replace \(n! T_n^{-n}\) by the larger quantity \(\sqrt{n!}\log^{-(\lambda-1)n/2}(e+n)\). Under the missing-mode hypothesis \(P\) and its first transverse derivatives vanish on the axis, by the constant and first angular Fourier coefficients of its Taylor expansion there. Hence on any ball of radius \(B\), \(|P(X)|\le C \rho^2\exp(C\Psi(h))N\), by (W3) for second derivatives.

## 6. Ordinary dilations and the small-radius form

For \(t>0\) let \(P_t(X)=P(tX)\). Dilation preserves both harmonicity and the angular frequencies. The interval \(I_{\rho,L}\) equals \(I_{t\rho,tL}\), so the projections transform exactly. Define the rescaled weight norm
\[
    N^{(t)}_{\gamma,tL}(P)^2
       =\int_{a<-tL}|P-\Pi_{tL}P|^2
                      e^{-2\gamma\Phi(|X|/t)}\,dX.
\]
Then \(N_{\gamma,L}(P_t)=t^{-3/2}N^{(t)}_{\gamma,tL}(P)\). For \(V=P,DP\), (W3) becomes
\[
      \sup_{|X|\le tB}|\partial^\alpha V(X)|
        \le C_\alpha t^{-3/2-|\alpha|}\exp(C\Psi(B+L+5))
                                       N^{(t)}_{\gamma,tL}(P).   \tag{W12}
\]
The same formula without any projection holds in the ordinary version. Conversely replacing \(t\) by \(1/t\) gives the precise relation in the opposite direction.

For \(0<t\le1\) one has the ordinary logarithmic-weight comparisons
\[
 \frac{t^{-2}}{(1+\log(1/t))^\lambda}\Phi(R)
       \le \Phi(R/t)\le t^{-2}\Phi(R),\qquad
 N_{\gamma/t^2,tL}(P)\le N^{(t)}_{\gamma,tL}(P)
       \le N_{\gamma/[t^2(1+\log(1/t))^\lambda],\,tL}(P).
                                                                  \tag{W13}
\]
Indeed \(\log(e+R)\le\log(e+R/t)\le\log(e+R)+\log(1/t)\). For the power weight the exact coefficient is \(\gamma t^{-\beta}\). In either case, as \(t\downarrow0\) the right side norm in (W12) can be bounded by the ordinary norm \(N_{\gamma_0,tL}(P)\) for any fixed \(\gamma_0>0\), once \(t\) is sufficiently small. If only ordinary unscaled weights are needed, applying (W3) directly with \(B,L\) replaced by \(tB,tL\) has constants uniformly bounded as \(t\downarrow0\), without the dilation prefactor in (W12). For a fixed weight the measured norm at a smaller cutoff dominates the one at a larger cutoff, since the squared residual on each arc is the minimum squared error over the three low harmonics and the larger arc contains the smaller one.

For clarity, shrinking a near-origin **inverted** region is a different operation. With \(Y=X/|X|^2,\ r=|Y|\), set \(\widetilde P(Y)=r^{-1}P(Y/r^2)\). The cutoff \(a<-L\) becomes \(Y_a<-Lr^2\), which for \(L>0\) is a ball of radius \(1/(2L)\) tangent to the origin. The exact ordinary weighted integral is
\[
 N_{\gamma,L}(P)^2
  =\int_{Y_a<-Lr^2}
          |\widetilde P(Y)-\Pi_{Lr^2}\widetilde P(Y)|^2
                       r^{-4}e^{-2\gamma\Phi(1/r)}\,dY .         \tag{W14}
\]
Here the projection uses the transverse radius of \(Y\) and the indicated cutoff at fixed transverse radius and axial coordinate, hence fixed \(r\). Inversion preserves the azimuth. The factor follows from \(dX=r^{-6}dY\) and \(P(X)=r\widetilde P(Y)\). Thus a tangent ball of radius tending to zero corresponds to \(L\to\infty\), with the factor in (W3) at fixed \(B\) bounded by \(C\exp(C\Psi(L+5))\). The logarithmic weight in (W14) is exactly \(\exp[-2\gamma/(r^2\log^\lambda(e+1/r))]\). Fixed algebraic powers of \(r\) can be absorbed near zero by changing \(\gamma\) by an arbitrarily small positive amount, because \(\Phi(1/r)/\log(1/r)\to\infty\). Such absorption does not change the logarithmic exponent \(\lambda\).

## Scope

The preceding result is an estimate for harmonic polynomials and their limits in the specified spaces. It cannot by itself substitute for an argument relating those polynomials to actual Helmholtz boundary data. Missing modes of \(P\) are necessary for the projected norm to control \(P\) itself: \(a-u\) is already an antisymmetric harmonic counterexample without that hypothesis. The estimates do not assert the logarithmic weight conclusion at \(\lambda=1\).
