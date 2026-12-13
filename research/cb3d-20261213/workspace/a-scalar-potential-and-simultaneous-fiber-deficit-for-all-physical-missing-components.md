# A scalar potential on the complex value plane of every missing nonzero component

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0,d\in S^2\). If two distinct original obstacles have the same full complex column, then for one of them, say \(D\), its true total \(U\) has a bounded component \(W\) of \(\{U\ne0\}\) in its own exterior, disjoint from the unbounded common exterior. All the following assertions apply to **every** bounded nonzero component of this true field. No smoothness of the boundary of that component is required.

Allow any auxiliary, possibly complex, Helmholtz solution \(h\) on a neighborhood of \(\overline W\), nonzero there, admitting a smooth real phase there. It is a test, with no change to the measured experiment. Write
\[
 V=U/h,\quad V_1=\Re V,\quad V_2=\Im V,\quad
 \alpha=|h|^2,\quad J_h=\Im(\bar h\nabla h),\quad
 R=\max_{\overline W}|V|,\qquad
 E=\int_W\frac{|\Im(\bar U\nabla U)|^2}{|U|^2}\,dx.
\]
Use tests with \(V\) of real rank two at some point of \(W\). This last condition is automatic for all of the exponential tests specified below. Use the following data on the **same** regular fiber for every entry of a symmetric matrix:
\[
 \begin{split}
    C_z&=\{x\in W: V(x)=z\},\qquad
    D_V=|\nabla V_1\times\nabla V_2|,\\
    G_{ij}(z)&=\int_{C_z}\frac{\alpha\,\nabla V_i\cdot\nabla V_j}{D_V}\,ds,\qquad
    L(z)=\int_{C_z}\alpha\,ds .
 \end{split}
\]
For nonzero regular values these are finite unions of closed smooth curves, oriented by \(\nabla V_1\times\nabla V_2\). Empty fibers give zero. Define \(A\) uniquely by
\[
             (\partial_2 A,-\partial_1 A)_i
                    =V_*\big((J_h\cdot\nabla V_i)\,dx|_W\big),
       \qquad A=0\text{ outside a compact set},                       \tag{1}
\]
as a two-component distribution. Whenever \(\operatorname{curl}B=J_h\) on a neighborhood of \(\overline W\), this is simply
\[
                              A(z)=\int_{C_z} B\cdot dx
\]
almost everywhere. There is no global vector potential requirement in (1).

There is a compactly supported continuous real function \(\Phi\) on the value plane, in \(W^{2,1}\), with
\[
       D^2\Phi=\mathcal J^t(G+2A I_2)\mathcal J,\qquad
       \mathcal J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
       \boxed{\ \Phi(0)=E/(2\pi)>0\ } .                              \tag{2}
\]
The central value is independent of the test, including its amplitude. Write \(\lambda_1\le\lambda_2\) for the eigenvalues of \(G\), and \(t_+=\max(t,0)\). The quantitative consequence is
\[
 \begin{split}
 \int_{\mathbb C}(-2A-L)_+^2\,d^2z
   &\ \ge\ \int_{\mathbb C}(-2A-\lambda_1)_+(-2A-\lambda_2)_+\,d^2z\\
   &\ \ge\ \frac{E^2}{4\pi R^2}.                                    \tag{3}
 \end{split}
\]
In particular on a positive-area set of regular values,
\[
              -2 A(z)>
        \int_{C_z}\frac{\alpha|\nabla\Re(e^{-i\theta} V)|^2}{D_V}\,ds
                    \quad\text{for every real }\theta.              \tag{4}
\]
There is no choice of different values for different real quadratures in this inequality.

All tests \(h=e^{ik(a+i b)\cdot x}\) with **real** \(a,b\), \(a\cdot b=0\) and \(|a|^2-|b|^2=1\), are allowed. For \(b=0\), \(A\) is \(k\) times the total signed area with multiplicity in projection perpendicular to \(a\). For \(b\ne0\), set
\[
              c=(b\times a)/(|b||a|),\qquad \alpha=e^{-2k b\cdot x}.
\]
On the value set where the second integrand in (3) is positive the weighted directed lengths obey
\[
   \frac{\int_{C_z}\alpha(1+c\cdot T)\,ds}{L(z)}
                  <1-\frac{|b|}{\sqrt{1+|b|^2}},                    \tag{5}
\]
where \(T\) is oriented unit tangent. Thus the test can demand arbitrarily small weighted mean square deviation from one prescribed unit tangent. Moreover the set in (5) selected by that positive integrand carries
\[
              \int_{\{-2A>\lambda_2\}} L(z)^2\,d^2z
             \ \ge\ \frac{E^2}{4\pi R^2 (|a|/|b|-1)^2}.             \tag{6}
\]
Both the weighting and the fibers depend on the test.

These are restrictions on an actual possible hidden component. They do not identify its interior level curves from the measured column or by themselves exclude all two-wall eigenfields.

## Proof

### 1. A true bounded component and the test fields

Let \(D,D'\) be a distinct matching pair, labeled so \(D'\setminus\bar D\) is nonempty, possible by the smooth one-sided boundaries. Write \(O\) for the unbounded joint fluid. Equality in \(O\) follows from Rellich uniqueness and continuation. In the own fluid of \(D\) the relative frontier of \(O\) lies on the other wall and has \(U=0\) by the continuous limits. Indeed any point of the joint fluid has a connected neighborhood in it. A point of \(D'\setminus\bar D\) where \(U\ne0\) exists by unique continuation from the incident end. Its nonzero component cannot meet \(O\), and is bounded since all sufficiently distant points are in \(O\). This argument does not use equality in any bounded joint fluid.

Now take any bounded nonzero component \(W\). The zero extension of its restriction of \(U\) is Lipschitz with compact support, by local smoothness to the wall, bounded gradient on the relevant compact part of the closure and zero trace on the whole frontier of \(W\). One may use segments to a first exit to obtain the Lipschitz bound, including when a segment between points in \(W\) leaves it. The same holds for \(V\). Each restriction belongs to \(H^1_0(W)\): truncate the modulus from below by replacing a complex function \(f\) by \((1-\epsilon/|f|)_+ f\), extended by zero at its zeros. These Lipschitz functions have compact support in \(W\), and converge in \(H^1\) by bounded derivatives of the truncation and dominated convergence. In particular
\[
 \int_W |\nabla U|^2=k^2\int_W |U|^2,\qquad
 \int_W\Im(\bar U\nabla U)\cdot\nabla\psi=0                          \tag{7}
\]
for any smooth real \(\psi\) near the closure, using the test \(U\psi\) in the weak equation. If \(E=0\), the phase is locally constant on \(W\), so a fixed real quadrature is zero there and hence on the connected own fluid. This contradicts the coefficient-one incident plane plus a decaying scattered wave at infinity. Thus \(E>0\).

We verify the exponential rank assertion. Rank at most one throughout \(W\) would extend by real analyticity of all minors to the entire own exterior. At the incident end write
\[
       V=e^{k b\cdot x+ik(d-a)\cdot x}(1+\epsilon(x)),
           \qquad \epsilon=e^{-ikd\cdot x}s_D(x).
\]
Here \(\epsilon\) and its gradient are \(O(1/|x|)\). If \(b\ne0\), \(b,d-a\) are independent, since \(a\cdot(d-a)<0\) and \(a\cdot b=0\). Hence the two gradients of log modulus and local phase are independent for large \(|x|\). In the remaining case \(b=0\) we treat nonforward and forward real directions separately.

For \(a\ne d\) choose \(\omega\ne d\) with \(F_D(\omega;d)\ne0\) and \(\omega-d\) not parallel to \(d-a\). This is possible since the far field cannot vanish identically by the boundary condition and Rellich uniqueness. At \(x=t\omega\),
\[
 \nabla\epsilon=ik(\omega-d)\frac{e^{ikt(1-d\cdot\omega)}}{4\pi t}
                                    F_D(\omega;d)+O(t^{-2}).
\]
Choose a sequence of \(t\)'s tending to infinity making the real part of the scalar numerator nonzero with fixed magnitude. The log-modulus gradient and the phase gradient \(k(d-a)+O(1/t)\) are then independent. For \(a=d\) put \(s=t(1-d\cdot\omega)\) and vary \(s,\omega\) independently away from \(d\). Then
\[
     V=1+e^{iks}\big(f(\omega)/s+O(s^{-2})\big),\qquad
             f=(1-d\cdot\omega)F_D(\omega;d)/(4\pi).
\]
The expansion in parentheses differentiates termwise in angular coordinates and in \(s^{-1}\), locally away from \(d\), by the outgoing representation over a fixed sphere (after phase removal the compact-source kernel expansion converges for large radius). The modulus squared of \(f\) is nonconstant since it vanishes at \(d\) and is positive somewhere. Take an angular derivative \(\partial\) with \(\Re(\bar f\,\partial f)\ne0\). The leading two real-plane derivative vectors after rotation and rescaling are \(ik f,\partial f\), which are independent. This proves the rank assertion.

### 2. The equilibrium identity on the value plane

Under the rank condition the Jacobian is positive almost everywhere on \(W\), since a nontrivial analytic minor has a null zero set. Nonzero regular fibers are compact in \(W\), hence finite unions of smooth circles. The critical values are null by Sard's theorem. By coarea \(G\) is an integrable positive semidefinite matrix density, the pushforward of \(\alpha\,(\nabla V_i\cdot\nabla V_j)_{ij}\,dx\). Likewise the right side \(P\) in (1) is an integrable vector density, supported in \(\{|z|\le R\}\). It has zero divergence: for smooth tests \(f\),
\[
                \int P\cdot\nabla f=\int_W J_h\cdot\nabla f(V)=0
\]
since \(\operatorname{div}J_h=0\) and \(f(V)-f(0)\in H^1_0(W)\). For this last membership one can repeat the truncation argument above, using the zero-gradient property almost everywhere on a zero set.

Consequently (1) has a unique compactly supported distributional solution in \(W^{1,1}\cap L^2\). Indeed mollify \(P\) and use an ordinary smooth potential of the curl-free rotated field, normalized to vanish outside the enlarged support disk. The gradients converge in \(L^1\), and the potentials are Cauchy in \(L^2\) by the planar inequality
\(\|A\|_2^2\le\|\partial_1 A\|_1\|\partial_2 A\|_1\)
for compact smooth functions, obtained by integrating on each coordinate line and multiplying. The limit vanishes off the disk and is unique. For a smooth vector potential \(B\), integration by parts with \(f(V)-f(0)\) and \(\operatorname{curl}B=J_h\) gives
\[
 \int_W J_h\cdot\nabla V_i\, f(V)
    =\int_W B\cdot\big(\nabla f(V)\times\nabla V_i\big).
\]
To justify the identity, apply the curl integration formula to \((f(V)-f(0))\nabla V_i\) by approximating the scalar factor in \(H^1_0\) and using the smooth interior gradient and its zero curl. The omitted constant contributes zero on the left by \(V_i\in H^1_0\). Coarea now gives (1) for the stated circulation with its indicated sign, hence that representation by uniqueness.

The quotient equation reads
\[
   \operatorname{div}(\alpha\nabla V_1)=2J_h\cdot\nabla V_2,\qquad
   \operatorname{div}(\alpha\nabla V_2)=-2J_h\cdot\nabla V_1.
\]
Use the same scalar tests \(f(V)-f(0)\) and again \(\int_W J_h\cdot\nabla V_i=0\). With divergence taken rowwise this gives
\[
               \operatorname{div}G=-2\mathcal J P=-2\nabla A .
\]
In particular \(H=G+2 A I_2\) is integrable with compact support and has zero divergence. Its rotation \(\mathcal J^t H\mathcal J\) is the Hessian of a compactly supported continuous function. To see this, mollify. The two rows of the rotated matrix are curl-free, so after integrating once, setting the primitives to zero outside the enlarged disk, symmetry makes the vector of primitives curl-free as well. Integrate again with the same normalization. The first primitives converge in \(L^2\) as above and the second converge uniformly since for compact smooth functions on the plane
\(\|f\|_\infty\le\|\partial_1\partial_2 f\|_1\).
Thus the claimed \(\Phi\in W^{2,1}\) exists and vanishes outside \(|z|\le R\).

### 3. The exact height

In polar directions \(\hat r,\hat\theta\) about any value \(z_0\), integration gives
\[
 4\pi\Phi(z_0)=
     \int_{\mathbb C} \big(G_{\hat\theta\hat\theta}
                                    -G_{\hat r\hat r}\big)\,d^2z
   =\int_W\alpha\big(|\nabla V|^2-2|\nabla|V-z_0||^2\big)\,dx .       \tag{8}
\]
Indeed the first difference equals \(D^2\Phi[\hat r,\hat r]-D^2\Phi[\hat\theta,\hat\theta]\); the scalar \(A\) cancels. For smooth compact potentials the circular integral drops the angular second derivative, leaving the radial integral of \(r\Phi_{rr}-\Phi_r\) with the angular integration understood, giving \(4\pi\Phi(z_0)\). Mollification gives the first identity by \(L^1\) convergence of Hessians and uniform convergence of potentials. The second is coarea, and the value fiber can be ignored by the almost everywhere rank condition.

Write \(\rho=|U|,\ H_0=|h|,\ b_U=\Im(\nabla U/U),\ b_h=\Im(\nabla h/h)\). Then
\[
 \begin{split}
 \int_W H_0^2|\nabla(\rho/H_0)|^2
 &=\int_W |\nabla\rho|^2+(\Delta H_0/H_0)\rho^2\\
 &=\int_W \rho^2(|b_h|^2-|b_U|^2).
 \end{split}
\]
The first equality is expansion and integration by parts using \(\rho\in H^1_0\). The second uses \(\Delta H_0/H_0=|b_h|^2-k^2\) and (7). At zero the right side of (8) is the difference of the angular energy \(\int_W\rho^2|b_U-b_h|^2\) and that radial energy. The mixed term vanishes by (7) applied to the real phase of \(h\). We obtain exactly \(2E\), proving (2).

### 4. A simultaneous estimate at regular values

Let \(\Phi_\epsilon\) be the convolution with a nonnegative smooth approximate identity supported in a disk of radius \(\epsilon\), and \(G_\epsilon,A_\epsilon\) the same convolutions. On \(|z|\le R+\epsilon\), for every slope vector \(p\) with \(|p|<\Phi_\epsilon(0)/(R+\epsilon)\) the function \(\Phi_\epsilon(z)-p\cdot z\) has an interior maximum for small \(\epsilon\), by the boundary values and positivity at zero. There \(\nabla\Phi_\epsilon=p\) and its Hessian is negative semidefinite. The area formula for this gradient on the negative semidefinite set therefore gives
\[
 \pi\,\frac{\Phi_\epsilon(0)^2}{(R+\epsilon)^2}
 \le \int_{\mathbb C}(-2A_\epsilon-\lambda_1(G_\epsilon))_+
                        (-2A_\epsilon-\lambda_2(G_\epsilon))_+\,d^2z.
\]
Indeed the integrand there is the absolute determinant, and it vanishes elsewhere. The integrand converges almost everywhere by differentiation of integrals and continuity of eigenvalues. Because \(G_\epsilon\ge0\) it is dominated by \(4A_\epsilon^2\), which converges in \(L^1\) by \(A\in L^2\). Uniform integrability on the fixed larger disk gives convergence of the integrals. This proves the second inequality in (3).

Pointwise on regular fibers
\[
                       \tfrac12\operatorname{tr}G\ge L
\]
since \(2D_V\le|\nabla V_1|^2+|\nabla V_2|^2\). The arithmetic-geometric mean bound on the two deficits where both are positive proves the first inequality. The set on which both are positive must have positive measure, and (4) is the Rayleigh quotient bound there after omission of the null exceptional set.

For the exponential tests \(J_h=k a\alpha\). If \(b=0\) use \(B=k(a\times x)/2\). If \(b\ne0\) take
\[
                    B=\frac{\alpha}{2|b|^2}(b\times a)
\]
whose curl equals \(J_h\) by direct differentiation. Thus \(-2A=-(|a|/|b|)\int_{C_z}\alpha\,c\cdot T\,ds\). On the selected set \(-2A>\lambda_2\ge L\), proving (5), and there \(-2A-L\le (|a|/|b|-1)L\). The same arithmetic-geometric mean bound now gives (6) from the positive lower estimate in (3). This completes the proof.

