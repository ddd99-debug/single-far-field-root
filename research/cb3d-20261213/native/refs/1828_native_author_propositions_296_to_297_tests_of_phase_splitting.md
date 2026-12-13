# Proposition 296. No local reparametrization of the physical phase splits into two null functions

## statement

Consider the actual prescribed-plane pair \(U^+,U^-\) from one original obstacle, on any connected holomorphic continuation from the real end. Off its zeros use any local phase
\[
                \varphi=\frac{1}{2i}\log(U^+/U^-).
\]
There are no holomorphic germs on any nonempty spatial open set satisfying
\[
       h(\varphi)=A+B,\qquad
        (\nabla A)^2=(\nabla B)^2=0                                  \tag{1}
\]
for a nonconstant one-variable holomorphic reparametrization \(h\). In particular the single fixed pair of profile functions in the two-face cancellation model of Proposition 293 cannot work even with arbitrary holomorphic null coordinates and arbitrary coefficients in the common scalar factor, as long as the quotient of a constant invertible recombination has that split. No freedom to vary the profiles or to use other physical incidences is needed.

## proof

We derive an algebraic condition for a direction in a phase level. A related fixed-potential calculation is the motivating comparison in P. Baird and M. Eastwood, *On Functions with a Conjugate*, paper_id and arXiv id 1205.6577v2, equations (3)–(12). We derive everything needed here, allowing complex directions and an unknown reparametrization. In particular a real sign test on the conjugate gradient would not suffice.

Write \(P=\nabla\varphi,\ M=DP,\ p^2=P^2,\ n=P/p,\ \Pi=I-nn^t\). These are locally holomorphic where the denominators are nonzero with \(p\) chosen by a local square root. The derivatives of the phase are single-valued meromorphic on the continuation, and \(P^2\) is generically nonzero since \(P\to k d\) on the real end. Restrict to a germ with \(p h'(\varphi)\ne0\).

Let \(H=h(\varphi)\), \(l=A-B\). From (1),
\[
          \nabla H\cdot\nabla l=0,\qquad (\nabla l)^2=-(\nabla H)^2 .
\]
Writing \(L=\nabla l,\ D=\nabla H\), differentiation gives
\(H''L+l''D=0,\ l''L+H''D=0\)
with spatial Hessians here. Pair the first identity with \(L\) and the second with \(D\), using symmetry of \(l''\), to get \(H''(L,L)=H''(D,D)\). Put
\[
                     e=\frac{L}{i h'(\varphi)p}.
\]
Thus \(e^2=1,\ e\cdot n=0\), and
\[
      \frac{h''(\varphi)}{h'(\varphi)}
                 =-\frac{M(e,e)+M(n,n)}{p^2},\qquad
           p\, e\cdot dZ\ \text{is closed on each phase level}.          \tag{2}
\]
The closedness follows by restriction of \(dl/(i h'(\varphi))\).

**Eliminating \(h\).** Set \(D_e=e\cdot\nabla\) and \(b=\nabla\log p\). The second condition of (2) gives
\[
       D_e e=\Pi b-(b\cdot e)e-\frac{M(e,e)}p n,\qquad
                         D_e n=\frac{\Pi M e}{p}.                      \tag{3}
\]
Indeed test the exterior derivative against \(e\) and any tangent vector orthogonal to \(e\); the derivative of the unit length contributes zero. The normal component follows by differentiating \(n\cdot e=0\). The first expression of (2) is constant along each level. Differentiate it along \(e\) using (3). The result is
\[
 \begin{split}
 0={}&(D_e M)(e,e)+(D_e M)(n,n)
       +2M\!\left(\Pi b-(b\cdot e)e-p^{-1}M(e,e)n,e\right)\\
    &+2p^{-1}M(\Pi M e,n)
              -2(b\cdot e)\big(M(e,e)+M(n,n)\big).                     \tag{4}
 \end{split}
\]
Here \(D_eM\) differentiates the tensor entries only. Each term has degree one or three in the tangent vector \(e\). Multiply all degree-one terms by \(e^2\), giving a homogeneous binary cubic on \(P^\perp\). Its coefficients are independent of the sign of \(p\), even before passing to the projective zero set. No jet of the unknown \(h\) or \(l\) remains.

Where the three projective roots are simple and nonisotropic, there are six locally holomorphic choices of unit \(e\) satisfying (4). We will exhibit such points. On the complement of the exceptional analytic sets, a choice of \(e\) and \(p\) can be continued along any path by local finite coverings. Indeed the discriminant and the resultant with the isotropic quadratic, computed in a local basis for \(P^\perp\), have zero sets independent of the chosen basis. The bad loci together with poles, zeros of the fields and \(P^2=0\) can be avoided in joining generic points on the connected continuation. One can work on connected chains of complex coordinate balls continuing the fields and clear the denominators in local bases, taking a basis on a fixed nonvanishing minor generically. A proper analytic zero set does not disconnect such a chain: in small convex balls use straight complex lines between points outside it and detour around the isolated zeros on those lines. Thus if (1) holds on an open germ, the identity
\[
                      d\varphi\wedge d(p\,e\cdot dZ)=0                 \tag{5}
\]
continues for at least one choice over any simply connected regular patch connected by such a path. This only continues a root of an algebraic equation and the identity on it, and does not presume continuation of \(h\).

**A large sector of one phase level.** Take \(d\) as vertical, \(e_r(\alpha),e_\alpha(\alpha)=e_r'(\alpha)\) the horizontal radial and angular unit vectors. Fix \(z_0>0\). In a small closed rectangle of real \(r>0,\alpha\), with both intervals of positive length, put
\[
     \xi=r e_r(\alpha)+z_0 d,\qquad \theta=\xi/|\xi|,
        \qquad s=\theta\cdot e_r,\quad c=\theta\cdot d .
\]
Choose the rectangle so \(s>0,\ 0<c<1,\ F(\theta)\ne0\) with uniform margins, where \(F\) is the physical far field. This is possible by real analyticity of the far field, its nonvanishing somewhere by exterior uniqueness, and the open upper hemisphere. Fix a positive constant \(C\) and let \(D_0\) tend to positive real infinity. Consider the targets
\[
           Z=D_0\xi+i C e_r(\alpha)+\eta d ,
                    \qquad \varphi(Z)=kD_0 z_0 .                     \tag{6}
\]
There is a smooth choice \(\eta=O(D_0^{-1})\) on this rectangle, with \(\partial_r\eta,\partial_\alpha\eta=O(1)\). These points use just the usual complex continuation within bounded distance of the real far end.

For clarity, uniformly for bounded complex \(v\) and \(Z=D_0\xi+v\), write
\[
 \begin{split}
   E_+&=F(\theta)\exp\big(ik[D_0(|\xi|-z_0)+(\theta-d)\cdot v]\big),\\
   E_-&=\overline{F(\theta)}\exp\big(-ik[D_0(|\xi|-z_0)+(\theta-d)\cdot v]\big).
 \end{split}
\]
Then
\[
        \varphi(Z)=k d\cdot Z+
           \frac{E_+-E_-}{8\pi i D_0|\xi|}+O(D_0^{-2}).                \tag{7}
\]
This follows by factoring the plane from each signed field and using the logarithms near one of the remaining factors. In the true compact layer the continued distance at a real source \(y\) is \(D_0|\xi|+\theta\cdot(v-y)+O(D_0^{-1})\) on these balls. Thus (7) holds also after up to three spatial derivatives with \(\xi\) fixed, by Cauchy's formula on slightly larger bounded complex neighborhoods. The equation in (6) is \(k\eta+O(D_0^{-1})=0\) with derivative \(k+O(D_0^{-1})\), so has the asserted solution by the implicit equation or contraction. Differentiating in the real parameters and using \(P=k d+O(D_0^{-1})\) gives the derivative bounds, since \(d\cdot d\xi=0\).

On (6) we have uniformly
\[
 \begin{split}
      M&=O(D_0^{-1}),\quad b=O(D_0^{-1}),\quad
             n=d+O(D_0^{-1})\quad\text{for }p\sim k,\\
      \nabla M&=\frac{\gamma}{D_0}(\theta-d)^{\otimes3}
                       +O(D_0^{-2}),\qquad
             \gamma=-\frac{k^3(E_++E_-)}{8\pi|\xi|}.
 \end{split}
\]
Crucially, \(|\gamma|\) is bounded below: the two exponential moduli differ by a factor tending uniformly to \(e^{2kCs}\) in the larger-to-smaller order. This is the purpose of the fixed imaginary displacement. No frequency or incident direction is changed.

Use a bilinear orthonormal basis of \(P^\perp\) differing by \(O(D_0^{-1})\) from \(e_r,e_\alpha\), obtained by projection and orthonormalization. Write \(e=u_1 E_1+u_2 E_2\) in that basis. Divide the cubic (4) by \(\gamma/D_0\). Uniformly in its coefficients it equals
\[
               s u_1\big(s^2u_1^2+(1-c)^2(u_1^2+u_2^2)\big)
                                      +O(D_0^{-1}).                   \tag{8}
\]
All terms in (4) other than the first two contribute only to the error. There are three simple nonisotropic projective roots in the limit with uniform margins. On normalizing to \(u_1^2+u_2^2=1\), the six limiting choices are
\[
   (0,\pm1),\qquad
           \left(\pm i\frac{1-c}{s},\ \pm\sqrt{\frac{2}{1+c}}\right)
\]
with independent signs in the second case. For all sufficiently large \(D_0\) the corresponding actual roots stay uniformly close to these labels by simple-root continuity and compactness. The separation of labels gives a coherent choice across the rectangle for each initial root. This verifies the generic nondegeneracy used in continuing (5).

**Closedness contradiction.** Continue (5) to one point of each such rectangle and then throughout it. One may use small complex neighborhoods along the rectangle, since every chosen root is simple there, with the labels fixing the same choice on overlaps. Pick a subsequence with a fixed limiting label, absorbing the sign of \(p\) into that label. The pullback of \(p e\cdot dZ/D_0\) is closed there, since \(\varphi\) is exactly constant and its differential nonzero. By (6) and its derivative bounds these forms converge uniformly on the real rectangle to
\[
             k\big(u_1(r)\,dr+r u_2(r)\,d\alpha\big).
\]
This limit has nonzero integral around the rectangle. Indeed the radial terms cancel and \(r u_2(r)\) is strictly monotone: it is \(\pm r\) or \(\pm r\sqrt{2/(1+c(r))}\) with \(c=z_0/\sqrt{r^2+z_0^2}\) decreasing. The integral must also be zero by uniform convergence and closedness. This contradiction proves the assertion.

For a quotient of an invertible recombination one takes \(h\) fractional-linear in \(e^{2i\varphi}\) locally away from its poles. Any single-variable holomorphic function of a null coordinate has null gradient, so the assertion covers the fixed additive split whether or not any other profiles solve a wave equation. It gives a restriction on the quotient on spatial open sets. It does not turn the mere existence of a common zero surface into such a split.

# Proposition 297. Two complete smooth zero walls need not produce the split of Proposition 296

## statement

At any \(k>0\) there is an entire complex Helmholtz field given by a smooth angular density, zero on two distinct concentric spheres with two independent real quadratures in the shell, for which **no** nonconstant local analytic reparametrization of the projective phase splits as a sum of two complex functions with null gradients. In particular this split does not follow just from the two homogeneous Dirichlet conditions and an exact real-frequency shell eigenspace. The illumination in this test is outside the original problem.

## proof

Write \(P=x^2-y^2,\ Q=2z^2-x^2-y^2\) on unit vectors \(\omega=(x,y,z)\). At a real spatial point \(R\omega\) use the field
\[
        U(R\omega)=j_2(kR)\big(Q(\omega)+iP(\omega)\big),\qquad
          j_2(s)=(3/s^3-1/s)\sin s-3\cos s/s^2 .
\]
Indeed the sphere average of \(e^{ik\theta\cdot X}\) is \(\sin(kR)/(kR)\) by polar integration, \(R=|X|\). Applying the constant trace-free second derivative polynomials \(Q(\partial_X)+iP(\partial_X)\) and dividing by \(k^2\) gives the formula by radial differentiation, so the angular density relative to normalized area is \(-Q-iP\). The field is entire. At \(s=m\pi,\ m\ge1\), \(j_2\) has alternating nonzero signs, giving distinct positive roots. Choose any two in increasing order and divide by \(k\) for the radii. Both balls meet the real geometric conditions and scatter this smooth illumination with zero scattered field. The real angular factors are independent.

It suffices to treat \(H=P/Q\), since any local phase is generically an invertible function of this quotient. Use \(\tau=\log R\). The metric is conformal to the product \(d\tau^2+g_{\mathbb S^2}\), so orthogonality and the null equations are identical for this product. The same formulas hold on their local complexifications. Write \(q^2=(\nabla H)^2\) in the angular metric, \(n=\nabla H/q\), and \(T\) for an angular unit tangent to the levels. Work on generic charts. If \(f(H)\) splits, the difference \(l\) of the two summands satisfies
\[
            dl\cdot dH=0,\qquad (dl)^2=-f'(H)^2 q^2 .
\]
As in (2) of Proposition 296, now using symmetric covariant Hessians for the product, write
\(\nabla l=i f' q(e_1\partial_\tau+e_2 T)\).
Then
\[
 e_1^2+e_2^2=1,\qquad
 e_2^2\nabla^2 H(T,T)+\nabla^2 H(n,n)+(f''/f')q^2=0.
\]
The angular coefficient \(\nabla^2 H(T,T)\) is generically nonzero by the formulas below. Hence the two squared components, and locally their values, are independent of \(\tau\). All components of \(dl\) in product charts are thus independent of \(\tau\), so \(l_\tau=C\) is constant by closedness. In the angular directions \(dl=\mu *dH\), where \(*\) rotates a one-form by a right angle. Consequently
\[
         \mu^2=-f'^2-C^2/q^2,\qquad
                   \nabla \mu\cdot\nabla H+\mu\Delta H=0 .
\]
Multiply the latter by \(\mu\) and differentiate the former to get
\[
                f'f''q^2+f'^2\Delta H+
                        C^2\frac{\nabla^2 H(T,T)}{q^2}=0 .              \tag{1}
\]
This uses \(\nabla H\cdot\nabla q^2=2q^2\nabla^2 H(n,n)\).

On an angular level \(H=h\), write \(s=z^2,\ Q=3s-1,\ D=1-h^2+(9h^2-1)s\). The three functions in (1) are
\[
             \frac{4D}{Q^2},\qquad
             \frac{48h s}{Q^2},\qquad
                -\frac{h(1-h^2)Q}{D^2} .                            \tag{2}
\]
To see this, \(P-hQ=\omega^t L\omega\) for \(L=\operatorname{diag}(1+h,h-1,-2h)\). On this level \(L\omega\) is tangential and \((L\omega)^2=D\), using \(x^2-y^2=h(3s-1)\). Thus \(\nabla H=2L\omega/Q\). The two quadratics have sphere Laplacian eigenvalue \(-6\), by homogeneity and harmonicity. Hence \(\Delta H=-2\nabla Q\cdot\nabla H/Q\), yielding the second formula. Also \(\nabla^2 H(T,T)=2 T^t L T/Q\). In the frame \(\omega,n,T\) the first diagonal value of \(L\) is zero and the trace is zero. The second diagonal value is \(\omega^t L^3\omega/D=\det(L)/D\) by the trace-free characteristic polynomial of \(L\). This gives the last formula of (2).

For generic \(h\), \(s\) varies on an open subarc of the level (one can use \(h,s\) as coordinates where \(xyzQ\ne0\)). Multiplication by \(Q^2\) makes the first two functions linearly independent affine polynomials and leaves a pole at \(D=0\) in the third, since the two linear denominators have distinct roots for generic \(h\). Thus (1) is impossible for \(f'\ne0\). This proves the test for complex as well as real local coordinates.
