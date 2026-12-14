# A nonzero separated outgoing source has exponential growth on the other characteristic cone

## Statement

Let \(k>0\), \(n\) be a real unit vector and \(y\) a real point. Consider
\[
            Z=p+s_-+s_+,\qquad
       s_\pm(x)=\left\langle\mu_\pm(b),
                    \frac{e^{ik|x-b|}}{4\pi |x-b|}\right\rangle .
\]
Here \(p=e^{ik d\cdot x}\) for a fixed real unit \(d\), and the \(\mu_\pm\) are compactly supported complex distributions strictly in the respective open half-spaces \(\pm n\cdot(b-y)>0\). A source may be absent. For \(v\) on the unit circle of \(n^\perp\) take the actual continuation
\[
            G_v(r)=(Z-p)\big(y+r^2(v+i n)\big),\qquad r\ge0,
\]
reached from \(r=0\). If \(s_+\) is nonzero as a germ at \(y\), then there is a constant \(c>0\) such that for all but finitely many \(v\),
\[
                     \limsup_{r\to+\infty}r^{-1}\log|G_v(r)|\ge c .
\]
More precisely any positive \(c\) strictly less than
\[
 k\min_{b\in\operatorname{supp}\mu_+,\, |v|=1,\,v\perp n}
       \left|\Im\sqrt{2(v+i n)\cdot(y-b)}\right|
\]
works. Thus even an infinite set of directions with subexponential upper growth detects absence of a nonzero germ from the other side. If the positive source has zero germ, all the traces decay exponentially as \(r\to+\infty\), uniformly in \(v\).

The conclusion concerns the total radiation from each side. It allows arbitrary cancellations inside a side. It gives a distinction from a model with a separated external control field when testing for an exact second wall in the source-free part of a strict nesting.

## Proof

Use
\[
                 D_b=|y-b|^2,\qquad a_b=2(v+i n)\cdot(y-b).
\]
The square root in the kernel at \(r\ge0\) is \(\sqrt{D_b+r^2a_b}\), continued with positive real part. It is nonzero and remains on that branch since \(\Im a_b\) is strictly negative for the positive source and strictly positive for the negative one. Each real interval has a complex neighborhood on which this defines a holomorphic function of \(r\) after pairing. For large \(r>0\) use
\[
              R_b(r)=r\sqrt{a_b}\,(1+D_b/(a_b r^2))^{1/2}.
\]
The first square root has positive real part. The last uses its convergent Taylor expansion about one. This formula is single valued and holomorphic in the entire exterior of a large disk in \(r\). It continues the physical determination on the positive ray, and on the negative ray it gives the other sign.

The support gaps allow all estimates in small compact neighborhoods of the two supports. For either sign, on that disk exterior the paired function
\[
             f_{\pm,v}(r)=\left\langle\mu_\pm(b),
                                       e^{ikR_b(r)}/(4\pi R_b(r))\right\rangle
\]
has modulus at most \(C e^{C|r|}\). Derivatives of any fixed order in the source variables only cost polynomial factors before enlarging the constant in the exponent. For \(r\to+\infty\) one has \(f_{-,v}(r)=O(e^{-c_-r})\) for some \(c_->0\) and \(f_{+,v}(-r)=O(e^{-c r})\) with the \(c\) of the statement. Indeed \(R_b(r)=r\sqrt{a_b}+O(1/r)\), and one can use a slightly larger decay rate on a sufficiently small support neighborhood before absorbing those polynomial factors.

We recall a fact for the exterior of a disk and include its proof. A holomorphic \(f\) there with \(|f(w)|\le C e^{C|w|}\) cannot be nonzero and satisfy \(f(x)=O(e^{-\delta |x|})\) on both ends of the real line for some \(\delta>0\). In the upper right quadrant multiply by \(e^{\delta w+i A w}\) for \(A>C\). The product is bounded on the two rays and on the fixed inner circle. Multiply further by \(\exp(-\epsilon e^{-i\pi\rho/4}w^\rho)\) with \(1<\rho<2\), taking arguments from zero to \(\pi/2\). This multiplier has modulus at most one and dominates every exponential of linear type at large radius in the quadrant. Apply the maximum principle on truncated annular sectors and let \(\epsilon\) decrease to zero. For the upper left quadrant use \(-\delta w\) instead of \(\delta w\) and center the multiplier at argument \(3\pi/4\). Thus
\[
                     |f(x+iY)|\le C' e^{-\delta|x|+A Y}
\]
above the inner disk in the upper half-plane. On a fixed horizontal line \(Y=Y_0\) above the disk the Fourier integral of \(f(x+iY_0)\) is holomorphic in a strip about the real frequency axis. Using the kernel \(e^{i\xi x}\) and real \(\xi>A\), moving the line upward gives zero by the displayed estimate. The vertical sides vanish by the same estimate for each finite height. Hence the transform is identically zero by analytic identity, and Fourier uniqueness and holomorphic continuation give \(f=0\).

If the asserted limsup were smaller than \(c\), the positive-ray upper rate of \(f_{+,v}=G_v-f_{-,v}\) would be smaller than \(c\). Pick a positive \(a<c\) strictly above this upper rate. Multiplication by \(e^{-a r}\) now gives exponential decay at both ends, so the preceding fact makes \(f_{+,v}\) identically zero. Continuing down the physical positive ray gives a zero trace germ at \(r=0\).

Only finitely many directions can have zero trace germ when the field germ is nonzero. Indeed the lowest nonvanishing homogeneous Taylor term \(P\) of \(s_+\) at \(y\) is harmonic by the Helmholtz equation. The restriction \(P(v+i n)\) is a trigonometric polynomial. If it vanished identically, complexifying the angular parameter by its Laurent polynomial would give zero on the whole conic \(v_1^2+v_2^2=1\) in complex transverse coordinates. Homogeneity then gives zero on the null cone with nonzero normal coordinate. Equivalently, dividing \(P\) by \(X_1^2+X_2^2+X_3^2\) in the normal coordinate \(X_3\) gives a linear remainder vanishing at both distinct roots for generic transverse coordinates, hence zero. A homogeneous harmonic polynomial cannot have a factor \(X^2=\sum X_j^2\) unless zero. For instance in the positive polynomial inner product with monomials orthogonal and squared norms their multi-index factorials, multiplication by \(X^2\) is adjoint to the Laplacian. This proves the restriction is nontrivial and has only finitely many zeros. At any other direction the leading term of the trace is \(r^{2\deg P}P(v+i n)\), giving the claimed contradiction.

If \(s_+\) is the zero germ, continuation down each ray gives zero everywhere on it. The remaining negative contribution has the stated uniform decay.

## Application to the wall geometry

For a strict nesting \(\bar A\subset B\), a point just beyond a supporting plane of \(A\) can be chosen inside \(B\) by compact containment. In the pure physical problem of \(A\) the outgoing layer is supported entirely on the negative side, hence the exponential decay conclusion holds there. In a construction with additional obstacles strictly beyond that same plane through the vertex, their actual outgoing layers must be added. If their combined contribution as a germ is nonzero, the limsup becomes strictly positive except in finitely many directions. This test uses the complex continuation of the local field and needs no estimate of individual source strengths. It does not rule out an exact pair with all the sources on the negative side, and it does not apply to a separating plane intersecting the source.
