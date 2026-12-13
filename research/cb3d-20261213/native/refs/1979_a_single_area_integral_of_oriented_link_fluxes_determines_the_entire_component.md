# What one area integral of the oriented flux determines

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0\) and \(|d|=1\). For a solid \(D\) write \(U=U_D\). Let \(W\) be any bounded connected component of \(\{x\in G_D: U(x)\ne0\}\). Distinct equal-data solids force such a component on at least one side. Write
\[
 I=1_W |U|^2,\quad J=1_W\Im(\bar U\nabla U),\quad D_0=1_W |U|^2|\nabla U|^2 .
\]
For \(t>0\) and orthogonal real unit vectors \(n,a\) put
\[
 b=\sqrt{k^2+t^2},\qquad h=e^{-t n\cdot x+i b a\cdot x},\qquad V=U/h.
\]
Use the oriented flux, with \(z\in\mathbb C\), \(f=U-zh\),
\[
 Q(z)=\frac1{2\pi}\int_W\Im(\bar f\nabla f)\cdot\Im\frac{\nabla V}{V-z}\,dx .
\]
Ignore the zero fiber in this integral. At almost every nonzero \(z\) this is the current flux of \(f\) through the entire preimage in \(W\) of a generic open ray from \(z\), with normal in the direction of increasing argument about \(z\).

For each fixed test form just the real scalar
\[
 M(t,n,a)=4\int_{\mathbb C} Q(z)\,d^2 z .
\]
Then
\[
             M(t,n,a)=\int_{\mathbb R^3}e^{2tn\cdot x}
                               [ D_0-b\,a\cdot IJ ]\,dx .              \tag{1}
\]

* The half-sum of \(M(t,n,a)\) and \(M(t,n,-a)\) is strictly positive, independent of the choice of \(a\) normal to \(n\). On any nonempty open set of \(tn\) it determines **both \(W\) and \(I\)** uniquely among all such physical components at fixed \(k\). In particular this determines all internal zeros removed in specifying the component, even when they are invisible in the closure.
* \(M\) itself on any nonempty open set of \((t,n,a)\) determines additionally \(J\) and \(U|_W\) up to one constant unit factor. The parameter set need not include opposite signs of \(a\) or any arbitrarily large tests.

These are exact uniqueness conclusions with auxiliary interior flux information. The full complex far field of the original experiment has not been shown to give these area integrals.

## Proof

### 1. The component and the flux

If two solids are distinct we can label them \(D,D'\) so that \(D'\setminus\bar D\) contains an open ball by the one-sided smooth assumption. Equal data give equal totals in the unbounded joint exterior by the radiation condition, Rellich uniqueness and continuation. On its relative frontier in \(G_D\), \(U\) vanishes since this frontier lies on \(\partial D'\). Some point of the ball has nonzero total by analytic continuation in the connected own exterior and the incident wave at infinity. Its nonzero component cannot reach the unbounded joint exterior and hence is bounded.

For any bounded \(W\) as stated, \(U\) and its derivatives up to order two are bounded up to its frontier from within it by smooth boundary regularity on the physical exterior. The field vanishes on the frontier. Its extension from \(W\) by zero is Lipschitz, by the gradient bound on segments in \(W\) and on the two end intervals up to first exit for segments which leave it. The same argument applies to \(J\), the zero-extended interior \(\nabla I\) and \(D_0\). Weak differentiation gives the interior derivatives and zero off \(W\) almost everywhere since a Lipschitz function has zero derivative almost everywhere on a constant level. In particular \(I\) is \(C^{1,1}\), and \(\operatorname{div}J=0\) distributionally. A Lipschitz function on \(\bar W\) vanishing on the frontier belongs to \(H^1_0(W)\), by truncating each real part and imaginary part towards zero by a small constant, then approximating the compactly supported results. Gradient convergence follows again from vanishing almost everywhere on the zero level.

For fixed parameters, the fibers have volume zero by real analyticity and nonconstancy (a nonzero constant would contradict the zero boundary value). The integrand of \(Q\) is bounded since \(f=h(V-z)\). For \(z\ne0\), coarea for \(\theta=\arg(V-z)\) away from the fiber shows that \(Q\) is the angular mean of absolutely integrable oriented ray fluxes. They are constant almost everywhere in angle. Indeed test the divergence-free current of \(f\) against \(g(\theta)-g(\arg(-z))\) for a smooth periodic function \(g\), multiplied by a smooth cutoff vanishing at \(|V-z|\le\epsilon\), equal to one at \(|V-z|\ge 2\epsilon\), of derivative bounded by \(C/\epsilon\). This test belongs to \(H^1_0(W)\) for small \(\epsilon\) by the preceding observation. The cutoff derivative term tends to zero since the current is \(O(|V-z|)\) and the fiber is volume null. Thus the fluxes annihilate every angular derivative, giving the assertion. Sard's theorem gives smooth level surfaces for almost every ray angle and smooth compact links for regular nonzero \(z\), with the empty link allowed. For \(|z|>\sup_W|V|\) there is an open set of empty rays, so \(Q(z)=0\).

### 2. Averaging and the cancellation

Set \(\alpha=|h|^2\), \(J_h=\Im(\bar h\nabla h)\). From the Helmholtz equations,
\[
 \operatorname{div}(\alpha\nabla V)=-2iJ_h\cdot\nabla V,\quad
 \Im(\bar f\nabla f)=\alpha\Im(\overline{V-z}\nabla V)+|V-z|^2 J_h .
\]
Use \(\bar V\in H^1_0(W)\) as a test in the first identity and take real parts. This yields
\[
 \int_W J_h\cdot\Im(\bar V\nabla V)=-\tfrac12\int_W\alpha|\nabla V|^2 ,
 \qquad \int_W J_h\cdot\nabla V=0 ,
\]
where the second identity follows from divergence freedom. Consequently
\[
 4\pi Q(z)=\int_W\alpha\left(|\nabla V|^2-2|\nabla|V-z||^2\right)
          =-\Re\int_W\alpha\,\frac{\overline{V-z}}{V-z}\nabla V\cdot\nabla V .
\]
Here the last dot product is complex bilinear. Integrate over a disk containing the image. Fubini applies since the quotient is bounded in modulus by one. At \(V\ne0\), on a circle of radius \(r\) centered at zero the angular mean of this quotient is
\[
            (\bar V/V)(1-r^2/|V|^2)_+ ,
\]
by expanding the denominator as a geometric series for \(r<|V|\) or \(r>|V|\). Its area integral over the disk is therefore \(\pi\bar V^2/2\). Substitution gives
\[
 \begin{split}
 2M&=-\Re\int_W\alpha\,\bar V^2\nabla V\cdot\nabla V\\
   &=\int e^{2tn\cdot x}
     \big[ |J|^2-\tfrac14|\nabla I|^2 +k^2 I^2
                         -t I\partial_n I -2b I a\cdot J\big] .
 \end{split}
\]
Indeed \(\bar U\nabla U=\nabla I/2+iJ\) inside, and \((tn-ib a)^2=-k^2\). Now
\[
 |J|^2=D_0-\tfrac14|\nabla I|^2,\qquad
 \tfrac14\Delta(I^2)=D_0-k^2I^2+\tfrac12|\nabla I|^2
\]
almost everywhere on all space, the latter also distributionally by the regularity established above. Inside \(W\) it uses \(\Delta I=2|\nabla U|^2-2k^2 I\). With the displayed exponential weight, \(-t I\partial_n I\) and \(\Delta(I^2)/4\) have the same integral, both equal to the weighted integral of \(t^2 I^2\) by integration by parts. This proves (1).

### 3. Recovering the open component from the even data

The half-sum gives the Laplace transform of \(D_0\), strictly positive on real parameters since \(U\) cannot be constant on any open ball in \(W\) by the equation. This transform is entire by compact support, so an open real set determines it everywhere by the identity theorem, then determines \(D_0\) by Fourier uniqueness. The support of \(D_0\) is precisely \(K=\bar W\), since it is nonnegative and cannot vanish on an open ball of \(W\).

Suppose two physical components give the same \(D_0\), with subscripts \(1,2\) on their other quantities. We first exhibit a one-sided analytic disk on \(\partial K\) in \(G_{D_1}\). To see that \(\partial K\cap G_{D_1}\) is nonempty, follow a path in \(G_{D_1}\) from \(W_1\) to beyond the compact \(K\). At every such boundary point \(U_1\) vanishes and has finite order by analyticity and nontriviality. Choose a point of minimal such order \(r\ge1\). Some real or imaginary partial derivative of order \(r-1\) has nonzero gradient there and vanishes on the whole relative boundary by minimality. Its regular analytic zero graph therefore contains the relative boundary locally. In a small graph box each open half is connected and lies either in the interior of \(K\) or outside \(K\). Both types occur, since the point is a frontier point of the closed set \(K\) and \(K=\bar W_1\). Thus the whole graph in the box is the boundary, giving the disk.

The disk is disjoint from the open material \(D_2\) because \(K=\bar W_2\). If it contains a point in \(G_{D_2}\), shrink it about such a point. Otherwise it is an open piece of the smooth second material wall, by equality of dimensions. In this case the wall is analytic there and its fluid is on the \(K\) side since \(W_2\) is dense in \(K\). In either case both totals vanish on the disk by continuity from their components and the zero frontier values. They are real analytic up to and through a smaller disk from the \(K\) side. For \(U_2\) on a material wall this uses local analytic boundary regularity for the elliptic Dirichlet problem with analytic boundary and zero data (the analytic elliptic boundary regularity theorem of Morrey and Nirenberg). The normal derivatives cannot vanish identically on any open subdisk by Cauchy uniqueness and continuation to the incident end in each connected own exterior. Shrink to a common subdisk where both are nonzero throughout. Each total is then nonzero in a small open half box on the \(K\) side by simple vanishing. This connected half box belongs to each \(W_j\) since it intersects each of them.

In local signed normal distance \(q\) positive on this half box, write
\[
       I_j=q^2 c_j,\qquad D_0=q^2 e
\]
there with real analytic coefficients extending across the disk, \(c_j,e>0\) on it. These assertions concern the interior expressions only. On the half box the analytic difference \(g=I_1-I_2\) satisfies
\[
         \Delta g+\left(2k^2+\frac{2D_0}{I_1 I_2}\right)g=0 .
\]
If it is not identically zero locally, let \(m\ge2\) be the first order with normal Taylor coefficient \(g_m\) not identically zero on the subdisk. In analytic normal coordinates the leading normal second derivative has coefficient one and the other terms of the Laplacian contain at most one normal derivative. Taking the term of order \(q^{m-2}\) therefore gives
\[
          \left[m(m-1)+\frac{2e}{c_1c_2}\bigg|_{q=0}\right]g_m=0 .
\]
The bracket is positive. This contradiction shows that the intensities agree on an open set and by analytic continuation on the connected component \(O\) of \(W_1\cap W_2\) containing it. Any limit point of \(O\) inside \(W_1\) has \(I_2=I_1>0\) by continuity of the zero extensions. It lies in the open intersection and hence in the same component \(O\). Thus \(O\) is also closed relative to \(W_1\), so equals \(W_1\) by connectedness. Interchanging the two indices gives \(O=W_2\), proving the even-data assertion.

### 4. Recovering the current

On a smaller product chart in the open parameter set, at fixed \((t,n)\) vary \(a\) on an open arc of its circle. The functions \(1,\cos\theta,\sin\theta\) are linearly independent there. Formula (1) therefore determines the even data on a real open set of \(tn\), and the transverse components of the transform of \(IJ\) there. For two candidates we now have the same \(W,I\). Put \(X=J_1-J_2\). For real \(p=2tn\) in that open set,
\[
                  p\times \int e^{p\cdot x}I X\,dx=0 .
\]
Entire continuation to imaginary vectors shows that the Fourier transform of \(IX\) is longitudinal at every nonzero frequency. That of \(X\) is transverse by distributional divergence freedom. Plancherel gives \(\int I|X|^2=0\), proving equality of the continuous currents. Since \(J/I\) is the phase differential in \(W\), the ratio of the two nonvanishing fields has zero derivative there and constant unit value by connectedness. This proves the last assertion.

