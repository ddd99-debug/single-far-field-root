# Directional null asymptotics and a two-sign test at the vertex of a wall

## Statement

Use the following analytic hypotheses. They are written to isolate the asymptotic step from any inverse-problem reduction. Use the bilinear dot product and put \(Q(z)=z\cdot z\),
\[
                      V(a,b)=(a^2-b^2,i(a^2+b^2),2ab).
\]
Let \(m\ge1,\ \gamma=2m+1,\ k>0,\ d\in S^2\). Let the lifted equation on \(r^2=Q(z)\) be
\[
           F(z,r)=r^\gamma+\sum_{p,h}r^p B_{ph}(z)=0,
\]
where \(B_{ph}\) are nonzero homogeneous harmonic polynomials of degrees \(h\), \(p+2h<\gamma,\ p+h\ge m\), \(h\le m\), with \(H=B_{0m}\ne0\). The index \(p\) in this sum is a nonnegative integer; below \(p\in\mathbb C^2\) outside sums denotes a spinor. Put
\[
                  P(v)=(d\cdot v)H(v)^2 .
\]
For \(\sigma=\pm1\) suppose harmonic homogeneous polynomials \(H_\ell^\sigma\) of degrees \(\ell\) satisfy on each compact set
\[
             |H_\ell^\sigma(z)|\le (C/\ell^{1/\gamma})^\ell
                          \quad(\ell\ge1)                              \tag{1}
\]
and for every \(F(z,r)=0,\ Q(z)=r^2\ne0\),
\[
 \sum_{\ell\ge0} Z_\ell^\sigma(kr) H_\ell^\sigma(z/r^2)
             =-p_\sigma r e^{\sigma ikd\cdot z},\qquad |p_\sigma|=1,
 \quad Z_\ell^\sigma(y)= e^{\sigma i y}\sum_{j=0}^{\ell}
       \frac{2^j(\ell)_j}{(2\ell)_j}\frac{(-\sigma i y)^j}{j!}.         \tag{2}
\]
Use falling factorials and empty product one. In the application these signs come from an actual scattered wave and reflection of its conjugate, with the incident plane of coefficient one. They require no second illumination.

For \(v=V(p)\), \(H(v)\ne0\), take any local bounded holomorphic null \(u\) with \(2v\cdot u=1\), and let \(r_*(p,x)\) be the large branch of
\[
                 F(xr^2 v+x^{-1}u,r)=0,\qquad
                        r_*=-x^m H(v)(1+O(1/x)).
\]
Define \(\Psi(v,x)\) to be the polynomial part at infinity, including the constant term, of \(d\cdot v\, x r_*^2\). It is independent of the choice of \(u\) and has leading term \(P(v)x^\gamma\). Set \(b_\ell=4^{-\ell}\binom{2\ell}{\ell}\). Define two sums for \(x\ne0\), holomorphic in \(p,x\) there, by
\[
 \begin{split}
 A_\sigma(p,x)&=\sum_{\ell\ge0} H_\ell^\sigma(v)x^\ell,\\
 L_\sigma(p,x)&=\sum_{\ell\ge0} b_\ell^{-1}
                     Z_\ell^\sigma(k/x) H_\ell^\sigma(v)x^\ell.
 \end{split}
\]
For \(R=|x|\to\infty\), locally uniformly in the spinor, these satisfy
\[
 \begin{split}
 \log(1+|A_\sigma|+|L_\sigma|)
            &\le \max(0,\Re(\sigma ikP(v)x^\gamma))+o(R^\gamma),        \tag{3}\\
 A_\sigma(p,x)&\sim p_\sigma x^m H(v)e^{\sigma ik\Psi(v,x)},\\
 L_\sigma(p,x)&\sim
   \sqrt{\pi\gamma\,\sigma ikP(v)x^\gamma}\,
                      p_\sigma x^m H(v)e^{\sigma ik\Psi(v,x)} .          \tag{4}
 \end{split}
\]
The ratios in (4) tend to one uniformly on compacts with \(\Re(\sigma ikP(v)x^\gamma)\ge\epsilon_0 R^\gamma\) for fixed \(\epsilon_0>0\), using the principal root.

Here is a consequence for complex directions at small radius. Let \(\omega(t)=V(p(t))+V(q(t))\), \(Q(\omega)=1\), with bounded convergent Puiseux germs in \(t\) and
\[
                         F(t\omega(t),t)=0 .
\]
Let \(v_t(\theta)=V(p(t)\cos\theta+q(t)\sin\theta)\), with \(\theta\) on the cylinder of period \(\pi\). On a closed piecewise smooth contour (or a finite sum of such contours of total class homologous to the real circle), with total homology class that of the positively oriented real circle, suppose that, for some real \(\phi\), the function
\[
              \Re\{ik e^{i\gamma\phi}P(v_0(\theta))\}
\]
has positive maximum attained at only one or two distinct points. Assume each maximizing point is traversed exactly once in the whole cycle, with precisely one parameter preimage counting parameters modulo their respective periods, in the interior of a smooth regular arc. Assume each is a critical point of the complex polynomial composition \(P(v_0(\theta))\), has nonzero complex second derivative there and lies on a smooth regular contour arc with strictly negative second derivative of that real part in a regular real parameter. Then there must be two. At the two points \(\theta_j\), write \(v_j=v_0(\theta_j)\), \(P''_j=(d/d\theta)^2 P(v_0(\theta_j))\). One has
\[
       P(v_1)=P(v_2),\qquad
              (d\cdot v_1)P''_1=(d\cdot v_2)P''_2.                      \tag{5}
\]
Moreover the two stationary values of \(\Psi(v_t(\theta),1/t)\) continued from these points have identical polar parts in the Puiseux parameter. This is a necessary test. No saddle configuration is assumed to exist in the general inverse problem.

## Proof

### The large lifted branch

The map \(V\) parametrizes the null cone and \(V(p)\cdot V(q)=-2\det(p,q)^2\). Thus bounded holomorphic complements exist locally at every nonzero \(p\). In the branch equation put \(r=x^m y\) and divide by \(x^{m\gamma}\). The leading equation is \(y^{2m}(y+H(v))=0\). Indeed \(m(p+2h)+h\le m(2m)+m\) in the sum, with equality only at \(p=0,h=m\). The terms from the complement occur with an extra factor \(x^{-2m-2}=x^{-\gamma-1}\) or smaller near the nonzero root. Holomorphic implicit solution in \(1/x\) gives the claimed large branch with locally uniform estimates. Complement changes alter \(y\) by \(O(R^{-\gamma-1})\), proving independence of \(\Psi\). Substituting in the plane also gives
\[
       d\cdot(xr_*^2v+x^{-1}u)=\Psi(v,x)+O(1/R).
\]
The construction applies with \(v\) as variable on the nonzero null cone, so \(\Psi\) is holomorphic in \(v\) there wherever \(H(v)\ne0\).

### A weighted estimate on a segment

Fix a compact set of target spinors with \(H(V(p))\ne0\), and use closed spinor balls of common small radius \(a>0\) about each target \(p_0\), retaining this nonvanishing and uniform constants on slightly larger balls. We omit the sign in sums and write
\[
                  \Phi(p,x)=\sigma ik\Psi(V(p),x),\qquad
             W(p)=R^m\exp\{\max(\Re\Phi(p,x),\epsilon R^\gamma)
                                  +K|p-p_0|^2 R^\gamma\}.             \tag{6}
\]
Here \(0<\epsilon<1\) is arbitrary but fixed. Choose \(K\) large as specified below. The logarithm of \(W\) is Lipschitz on these balls with constant \(O(R^\gamma)\).

From (1), on any such fixed larger compact set, sums with factors \(x^\ell\) cost at most \(e^{C R^\gamma}\) for \(R\ge1\): maximize \(\ell\log(CR/\ell^{1/\gamma})\) and sum the geometric tail beyond a sufficiently large constant times \(R^\gamma\). The same holds with fixed polynomial factors in degree. Truncate at
\[
                    N=\lfloor c R^\gamma\rfloor,\qquad
                    J=\lceil C_1 R^\gamma\rceil
\]
keeping \(N\le\ell\le J\) in a sum denoted by a subscript \(B\). Use small \(c>0\), large \(C_1\). We detail the choices. First take \(0<s_0<1/2\) so small that the global estimate at \(|s_0 x|\) costs at most \(e^{\epsilon R^\gamma/8}\) on the larger compact sets. Then take \(c\) small so \(s_0^{-N}\le e^{\epsilon R^\gamma/8}\) and the absolute sums below \(N\) at radius \(R\) are bounded by \(e^{\epsilon R^\gamma/8}\) for large \(R\), using \(c\log(C/c^{1/\gamma})\to0\). Shrink \(c\) further as needed for the phase comparison below. Choose \(C_1\) so tails beyond \(J\) are bounded by \(e^{-2 R^\gamma}\), uniformly on the enlarged compact sets, and \(c\) with \(c\log(1/s_0)<1/2\). Bounds with a slightly enlarged exponent allow any fixed polynomial factors and \(e^{O(R^m)}\). In particular they permit factors \(Z_\ell^\sigma(kr_*)\) for \(s_0\le s\le1\) on the branch at \(s x\), since the defining sum gives \(|Z_\ell^\sigma(y)|\le e^{2|y|}\). They permit the change of evaluation to \(v+u/((sx)^2 r_*^2)\), using (1) on the corresponding fixed compact set of \(z\)'s. For \(s\le s_0\) the normalized segment bound for the band follows directly from absolute values at \(s_0\), since \(s^{-N}s^\ell\) increases there.

Use the finite norm
\[
      M=\max_{|p-p_0|\le a,\ 0\le s\le1}
                  \frac{|A_B(p,sx)|}{s^N W(p)}
\]
with the removable value at zero. The portion \(s\le s_0\) is \(o(1)\), and the portion \(|p-p_0|\ge a/2\) is \(o(1)\) by taking \(K\) large enough using the global bound. Constants for the following estimates may depend on these fixed choices.

On a band polynomial in \(X\) at a fixed \(p\), use the norm \(\sup_{0<s\le1}s^{-N}|f(sx)|\). A coefficient multiplier \(1/(\ell-h)\) with real \(h<N\) has norm at most \(1/(N-h)\) by integrating \(f(uX)u^{-h-1}\) for \(0<u<1\). For \(|y|\le C R^m\), the multiplier \(Z_\ell^\sigma(y)\) equals
\[
             \sum_{j=0}^{\lfloor N/4\rfloor}
                  \frac{y^{2j}}{2^j j!\prod_{h=1}^j(2\ell-2h+1)}        \tag{7}
\]
up to pointwise errors \(O(e^{-c_2 N\log R})\), with \(c_2>0\). Indeed its equation \(Z''-2\ell Z'/y+Z=0\), obtained from the finite formula or spherical Hankel equation, fixes the Taylor coefficients below degree \(2\ell+1\). Use the exponential bound on \(|y|=N\) for the remainder. The displayed multiplier differs from identity by \(O(R^{2m}/N)=O(R^{-1})\) in segment norm. In what follows, pointwise multiplier errors of this size \(O(e^{-c_2 N\log R})\) before summation are negligible even against the global \(e^{O(R^\gamma)}\) and the factor \(s_0^{-N}\).

For \(|p-p_0|\le a/2\) and \(s\ge s_0\), set \(v=V(p)\), \(r=r_*(p,sx)\), \(u=V(q)\) a bounded complement, and \(y=(s x r)^{-2}=O(R^{-\gamma-1})\). We freeze these parameters in multipliers. For homogeneous harmonic polynomials the exact angular identity is
\[
 [y^j]H_\ell^\sigma(v+yu)=
 \frac{\binom{\ell}j}{\binom{2\ell}{2j}}
                   [t^{2j}]H_\ell^\sigma(V(p+tq)).                    \tag{8}
\]
For proof it suffices to test \((V(w)\cdot z)^\ell\) by the determinant identity. These powers span: the restriction of homogeneous harmonics to the null cone is injective by Fischer decomposition, and the powers of the binary linear forms after restriction span all homogeneous binary forms of degree \(2\ell\) by Vandermonde. For \(1\le j\le N/2\), the prefactor in (8) is the multiplier
\[
          \frac{(2j)!}{4^j j!}\prod_{h=0}^{j-1}\frac1{\ell-h-1/2}
\]
of norm at most \((Cj/N)^j\). On the circle \(|t|=\delta j/R^\gamma\) with a fixed sufficiently small \(\delta>0\), \(W(p+tq)\le e^{Cj} W(p)\) by (6). Cauchy on that circle in (8) gives segment norm, after multiplying by \(y^j\), at most
\[
          M W(p)\left(\frac{C R^{2\gamma}|y|}{Nj}\right)^j .
\]
The sum over positive \(j\le N/2\) costs \(O(R^{-1}) M W(p)\). For \(j>N/2\), Cauchy in the \(y\)-variable itself on a fixed circle using (1) gives a bound \(e^{C R^\gamma}\sum_{j>N/2} (C|y|)^j\) for the summed evaluations in segment norm, since \(s^{\ell-N}\le1\). This is negligible. Applying (7) next to the modified band polynomial and evaluating at \(sx\) gives
\[
 \frac{\left|A_B(p,sx)+p_\sigma r
           \exp\{\sigma ikd\cdot(sx r^2 v+(sx)^{-1}u)\}\right|}
                  {s^N W(p)}
                 \le C R^{-1}M+o(1).                                  \tag{9}
\]
All finite-part and tail errors here decrease exponentially in \(R^\gamma\).

The second term in the numerator divided by \(s^N W(p)\) is uniformly bounded. To see this, if the leading real exponent \(\Re(\sigma ik P(v)x^\gamma)\) is below \(\epsilon R^\gamma/2\), its value at \(sx\) is at most \(\epsilon R^\gamma/2\) and \(O(R^{\gamma-1})\) corrections and \(s_0^{-N}\) fit within the cutoff. Otherwise the derivative of \(\Re\Phi(p,sx)\) in \(s\in[s_0,1]\) is at least \(c_3 R^\gamma\) for fixed \(c_3>0\), using the leading power. Take \(c\) so small that \(N/s_0<c_3R^\gamma\); division by \(s^N\) still leaves the maximum at 1. This proves the bound. By (9) and the outer portions of the supremum, \(M\le C\) for large \(R\). Now use \(p=p_0,s=1\), so the spatial penalty is zero. This proves (3) for \(A\) on the nonvanishing charts, with an arbitrarily small cutoff, and proves (4) there for \(A\) on strictly positive sectors by choosing \(\epsilon<\epsilon_0/2\). In fact its relative error is \(O(R^{-1})\).

### Circle weights and the upper bound near zeros

To pass to \(L_\sigma\), use the exact multiplier
\[
      b_\ell^{-1}=(\ell+1/2)\int_0^1 u^\ell(1-u)^{-1/2}\,du.           \tag{10}
\]
First discard \(Z_\ell^\sigma(k/x)\) from the band, temporarily. Thus the band sum with multiplier (10) is the integral of
\((X\partial_X+1/2)A_B(p_0,X)\) at \(X=u x\) against \((1-u)^{-1/2}du\). Its norm on the segment \(X=s x\), with the normalization \(s^{-N}\), is bounded by \(C R^\gamma W(p_0)/\sqrt N\). Indeed the weighted band estimate just proved applies also with base point \(x'\) satisfying \(|x'/x-1|\le R^{-\gamma}\), with the **same** band limits. All the choices of small and large cutoffs can be made with strict margins, so the estimates are uniform for this relative change of radius. The weights at the target differ by at most a fixed factor by the polynomial derivative bound. Thus on the circle \(X=s u x'\) the sum is bounded by \(C(su)^N W(p_0)\); Cauchy differentiation in \(X\) costs \(C R^\gamma\) for the Euler derivative, and \(\int_0^1 u^N(1-u)^{-1/2}du=O(N^{-1/2})\). Reinsert \(Z_\ell^\sigma(k/x)\) with (7), using its distance \(O(R^{-2}/N)\) to identity in norm and the negligible Taylor error. This proves the upper estimate for \(L\) on these charts. Low degrees and the high tail also cost negligibly by (1), since \(b_\ell^{-1}=O(\sqrt{1+\ell})\).

On the positive sectors the leading term of (10) can be found more precisely. Use \(p=p_0\) and \(\phi_0=\sigma ik P(v)x^\gamma\). The integrated part with \(u\le1-\eta\), for any fixed small \(\eta>0\), is negligible by the \(u^N\) bound, with cutoff chosen below \(\epsilon_0/2\). For \(u\ge1-\eta\) the estimate (4) for \(A\) applies at \(X=u x\) with a slightly smaller positive constant. Differentiating the relative asymptotic by Cauchy on a relative circle of radius \(R^{-\gamma}\), with the exponential varying by at most a constant factor and the omitted bands still negligible, gives
\[
 (X\partial_X+1/2)A_B(p,X)
   =(1+O(R^{-1}))\,\gamma u^\gamma \phi_0\,
                    p_\sigma (ux)^m H(v)e^{\Phi(p,ux)} .
\]
After factoring off \(e^{\Phi(p,x)}\), the exponent has real part bounded above by \(-c_4(1-u)R^\gamma\) for a fixed \(c_4>0\). With \(s=R^\gamma(1-u)\) the exponent difference is \(-s\gamma\phi_0/R^\gamma+o(1)\) uniformly for bounded \(s\). The dominating kernel is \(s^{-1/2}e^{-c_4 s}\). Its complex Laplace counterpart has integral \(\sqrt\pi(\gamma\phi_0/R^\gamma)^{-1/2}\) on the positive half-line, with principal root. This yields exactly the factor \(\sqrt{\pi\gamma\phi_0}\) in (4) with uniform relative error tending to zero. The reinstatement of \(Z_\ell^\sigma(k/x)\) above is negligible at this scale.

For \(H(V(p))=0\) the upper estimate with an arbitrarily small positive cutoff follows by the maximum principle in a complex line of spinors. At each such point choose a line on which the polynomial is not identically zero, and a small circle around the point avoiding its zeros and with \(|kP(V(p))|\) arbitrarily small. The same holds in a compact thin family of parallel translated circles. The upper bounds already proved on that family imply the same bound near the point. A finite cover of a compact spinor set using these neighborhoods and the nonvanishing charts proves (3). Normal convergence throughout the domains of the sums follows from (1).

### Exact angular mean and stationary values

For any homogeneous harmonic \(H_\ell^\sigma\) one has
\[
     \frac1\pi\int_0^\pi H_\ell^\sigma(V(p\cos\theta+q\sin\theta))\,d\theta
                       = b_\ell H_\ell^\sigma(V(p)+V(q)).
\]
For a power of a null form this is the elementary moment of \((A\cos\theta+B\sin\theta)^{2\ell}\), by the determinant identity; use the same spanning argument as in (8). By holomorphy and periodicity any indicated contour can be used. Put \(x=1/t\). Applying (2) at \(r=t\), \(z=t\omega(t)\), yields
\[
 \frac1\pi\int L_\sigma(p(t)\cos\theta+q(t)\sin\theta,x)\,d\theta
                         =-p_\sigma t e^{\sigma ik t d\cdot\omega(t)}. \tag{11}
\]
The right side is \(O(|t|)\) in modulus.

For \(\sigma=+1\), first use \(\arg x=\phi\). Near the indicated maxima (4) holds with a uniform sector constant. Away from small neighborhoods of the maxima (3) gives a strict exponential loss relative to the maximal leading real exponent, since that exponent is strictly positive. The stationary points of
\[
               x^{-\gamma}\Psi(v_t(\theta),x),\qquad x=1/t,
\]
continue as convergent Puiseux series \(\theta_j(t)\) by the implicit function theorem at the nondegenerate critical points. In taking these series fix an arbitrary local determination of the Puiseux parameter, continuing it when changing the argument of \(t\). The limiting polynomial composition and the limiting contour are the same on all determinations. Write \(\Psi_j(t)=\Psi(v_t(\theta_j(t)),1/t)\).

We detail the local asymptotic in (11). Move each small contour segment to the translated segment through its continued saddle, joining endpoints by small arcs in the strict-loss region. The exponent is holomorphic near the segment and the amplitude before approximation is holomorphic as well. For a regular real parametrization with tangent \(\tau_j\) at the limiting point, the real part of the exponent relative to the continued value is bounded by \(-c R^\gamma s^2\) in a fixed small interval of the centered real parameter \(s\). This follows by Taylor expansion and the strict negative second derivative, also after a small change of \(\arg x\). On scaling \(s=R^{-\gamma/2}y\), the exponential quotient tends on bounded intervals to the Gaussian with exponent \(\sigma ik e^{i\gamma\arg x}P''_j\tau_j^2 y^2/2\); here the argument is fixed. The rest is dominated by a fixed Gaussian times a bounded factor after removing the common powers of \(R,x\). Formula (4) is uniform on this segment; hence its relative error contributes \(o(1)\) on that scale. Consequently the contribution, including the factor \(1/\pi\), is
\[
      (D_{j,\sigma}+o(1))\,p_\sigma x^m e^{\sigma ik\Psi_j(t)},
\qquad
 D_{j,\sigma}
   =\frac{\tau_j H(v_j)}{\pi}\,
       \frac{\sqrt{\pi\gamma\,\sigma ik e^{i\gamma\arg x}P(v_j)}
                          \sqrt{2\pi}}
            {\sqrt{-\sigma ik e^{i\gamma\arg x}P''_j\tau_j^2}}.        \tag{12}
\]
Both square roots of complex numbers use the right half-plane determination. The coefficient is nonzero and its square is
\[
                          -2\gamma H(v_j)^2 P(v_j)/P''_j.            \tag{13}
\]

A single maximum is impossible by (11). If two complex values of \(P\) differ at the two maxima, rotate the argument of \(x\) slightly to make one real maximum strictly dominant. Both leading critical points stay stationary, the curvature inequalities persist and the rest of the contour stays strictly lower by compactness away from their neighborhoods. This is again impossible. When the two leading values agree, any nonzero polar term in \(\Psi_1-\Psi_2\) would also produce exponential dominance, by choosing the nearby fixed ray so the highest polar coefficient after multiplication by \(ik\) has nonzero real part there. A power \(t^{-a}\), \(a>0\) rational, permits such a choice on every open interval of angles. This proves equality of polar parts.

Let \(B\) be the constant term of \(\Psi_1-\Psi_2\) on this cover. To use \(\sigma=-1\) change \(\arg x\) to \(\phi+\pi/\gamma\). The leading real parts, curvature inequalities and constants in (12) are then identical to those for \(\sigma=+1,\arg x=\phi\), since \(\sigma e^{i\gamma\arg x}\) is unchanged. Both constant terms of the Puiseux expansions are unchanged by continuation, and the polar equality persists. Formula (11), divided by either diverging stationary contribution, implies for both signs
\[
                          D_{1,+} e^{\sigma ik B}+D_{2,+}=0 .
\]
Thus \(D_{1,+}^2=D_{2,+}^2\). By (13), \(P(v_1)=P(v_2)\ne0\), and \(P(v_j)=(d\cdot v_j)H(v_j)^2\), this is precisely (5). This proves the test.

