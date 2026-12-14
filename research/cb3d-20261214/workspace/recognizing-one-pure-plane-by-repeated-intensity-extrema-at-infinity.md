# Recognizing one pure plane by repeated intensity extrema at infinity

## Statement

Fix \(k>0\), \(d\in S^2\), \(p=e^{ikd\cdot x}\). Let \(D\) be a nonempty bounded connected open solid with compact smooth connected embedded complete one-sided wall and connected own exterior \(G\) of arbitrary topology. Write \(U=p+s\) for its sound-soft total and \(s(r\theta)=e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\) for its outgoing part.

Let \(V\) be any complex Helmholtz solution at \(k\) in \(G\), smooth up to the wall and zero there. Impose **no radiation condition and no incident class** on \(V\). The following two conditions together are equivalent to \(V=aU\) or \(V=a\bar U\), with a constant \(|a|=1\).

* Uniformly at infinity, \(|V|^2=1+O(|x|^{-1})\).
* For almost every \(\theta\in S^2\) there is a number \(m_\theta>0\). For every unit \(b\) with \(b\cdot(\theta-d)\ne0\) there is \(L<\infty\) such that for every fixed \(y\in\mathbb R^3\),
\[
 \begin{split}
 \lim_{R\to\infty}\max_{|t|\le L}R\big(|V(R\theta+y+tb)|^2-1\big)&=m_\theta,\\
 \lim_{R\to\infty}\min_{|t|\le L}R\big(|V(R\theta+y+tb)|^2-1\big)&=-m_\theta .
 \end{split}                                                       \tag{1}
\]
No amplitude, radial phase, positions of the extrema or rate of convergence in (1) are prescribed. The almost-everywhere set of directions is common to all the indicated lines.

In particular the conclusion holds if, on a far end,
\[
           |V(x)|^2=|U(\Phi(x))|^2+o(1/|x|)                         \tag{2}
\]
uniformly, where \(\Phi\) is **any continuous map of bounded displacement** there. The same implication holds using as the reference on the right the true unit-plane total for a *different* original solid with the same \(k,d\). If instead \(V=U\circ\Phi\) on the far end with the same body, still requiring the full Helmholtz and wall conditions on \(V\), then \(V=U\) or \(V=-U\) on \(G\). Thus any continuous path of such pullbacks starting at the identity preserves \(U\) exactly. Continuity of the path means in particular pointwise continuity of the pulled-back solutions, and displacement bounds need not be uniform along the path.

For strict nesting \(\bar A\subset B\) this gives a test for continuation of comparison modes. A nonzero shell Dirichlet mode has a continuation to the whole own exterior of \(A\) satisfying the two conditions after a constant rescaling, for **some** such mode, if and only if the two physical columns for the prescribed plane agree. The test concerns exact continuation and asymptotic extrema. No existence of the mode or of such a pair is claimed.

## Proof

### What is fixed by the excursion of the intensity

The true \(F\) is analytic by the compact surface representation, and not identically zero by Rellich uniqueness and the nonzero incident trace. Thus it is nonzero almost everywhere. For \(x=R\theta+y+tb\), with \(y\) fixed and \(t\) in a fixed bounded interval, write \(\Phi(x)=x+\delta(x)\), \(|\delta|\le C\). The true far expansion gives
\[
 R\left(|U(\Phi(x))|^2-1\right)
   =\frac{1}{2\pi}\Re\left[
    F(\theta)\exp\{ik(R(1-\theta\cdot d)+(\theta-d)\cdot(y+tb+\delta(x)))\}
                            \right]+o(1).                            \tag{3}
\]
The error is uniform on that interval. For the stated \(b\) choose \(L\) so that
\(2kL|b\cdot(\theta-d)|>2\pi+2k C|\theta-d|\).
By continuity the real phase runs through a whole period between the endpoints. This gives (1) with \(m_\theta=|F(\theta)|/(2\pi)\), also under the permitted uniform error in (2). The identity map proves necessity of the two conditions. We prove sufficiency next.

### A direction without a radiation hypothesis

We record some end facts with all Fourier exponentials for plane synthesis of the form \(e^{ik\omega\cdot x}\). Any bounded Helmholtz solution on a far end is there a smooth outgoing wave from a compact source plus a wave
\[
             H_h(x)=\langle h(\omega),e^{ik\omega\cdot x}\rangle
\]
for a distribution \(h\) on \(S^2\), with bilinear distribution pairing. Indeed cut the solution off to zero near the complementary ball and subtract the outgoing solution for the resulting smooth compact source. The entire bounded remainder is tempered, with Fourier transform killed by \(|\xi|^2-k^2\). Hence it is supported on the sphere and only the trace of a test function there is needed, since zero trace gives smooth divisibility near this sphere. This proves the representation, absorbing all constants into \(h\). The outgoing part and all its fixed derivatives are \(O(1/r)\), \(r=|x|\), with the usual differentiated expansion by the explicit kernel.

This applies to \(V\). Its derivatives of all fixed orders are bounded on the end by interior estimates. All derivatives of \(|V|^2-1\) there are \(O(1/r)\) too. For this last assertion subtract the terms with at least one outgoing factor. The entire remainder \(|H_h|^2-1\) is \(O(1/r)\) and has compact Fourier support by the distribution representation. Convolution with a Schwartz function whose Fourier transform is one near this compact support reproduces the remainder, giving every stated derivative bound.

Write \(V=A e^{i\phi}\) far away, \(A>0\), using simple connectedness outside a ball. Then
\[
 \operatorname{div}(A^2\nabla\phi)=0,\qquad
             |\nabla\phi|^2=k^2+\Delta A/A.                          \tag{4}
\]
In particular \(A-1=O(1/r)\) with all derivatives, and \(\nabla\phi\) and its fixed derivatives are bounded. We give the phase-gradient argument also used in the exact-intensity analysis of the single-plane problem. Extend \(\phi\) and \(B=(1-A^2)\nabla\phi\) smoothly into the ball by cutoffs. Now \(\Delta\phi=\operatorname{div}B+g\) with \(g\) smooth compactly supported. A Newton potential for this right side has gradient \(O(\log r/r)\). In detail, for the \(B\) term use the gradient of the fundamental solution of \(\Delta\), subtracting its value at a fixed base point in the target for large source distances to ensure absolute convergence. For the differentiated integral, in \(|x-y|<1\) subtract \(B(x)\) in the principal value kernel of degree \(-3\) with zero spherical mean. The integral and the local multiple of \(B(x)\) are \(O(1/r)\). In \(1<|x-y|<r/2\) the bound is \(O(\log r/r)\). In the rest of \(|y|\le2r\) use \(O(r^{-3})\) for the kernel and \(O(r^2)\) for the integral of \(|B|\). Beyond \(2r\) the product is \(O(|y|^{-4})\). The compact term has decaying gradient. The difference from \(\phi\) has bounded entire harmonic gradient, hence constant gradient. By (4) this gives, for some unit \(e\),
\[
                 \nabla\phi=ke+O(\log r/r).
\]
The squared norm in (4) then gives \(\partial_e\phi-k=O(1/r)\). Thus with \(Z=e^{-ike\cdot x}V\) we have
\[
 \nabla Z=O(\log r/r),\qquad
 W=(\partial_e-ik)V=e^{ike\cdot x}\partial_e Z=O(1/r).
                                                                    \tag{5}
\]
The direction \(e\) is not yet identified. For the intensity set \(J=|V|^2-1\). The exact equation is
\[
        \Delta J=2|\nabla Z|^2+4k\Im(\bar Z e^{-ike\cdot x}W).        \tag{6}
\]

### The two angular coefficients of the derivative

Using the preceding representation of \(V\), the field \(W\) is an outgoing term plus \(H_f\), where
\[
                       f(\omega)=ik(e\cdot\omega-1)h(\omega).        \tag{7}
\]
We show \(f\in L^2(S^2)\). For smooth \(g_0\) put
\[
 K_R g_0(\omega)=R^2\int_{S^2}
             e^{-k^2R^2|\omega-\nu|^2/2}g_0(\nu)\,d\nu .
\]
These operators converge on smooth functions in \(C^\infty\) to \(2\pi k^{-2}\mathrm{Id}\), by the total mass integral in polar angle, concentration, and commutation with all rotation derivatives. They are uniformly bounded on \(L^2\) by the two equal mass bounds. Gaussian integration gives
\[
 \frac1R\int_{\mathbb R^3}e^{-|x|^2/(2R^2)}
                   H_f(x)\overline{H_{g_0}(x)}\,dx
             =(2\pi)^{3/2}\langle f,K_R\bar g_0\rangle .
\]
This holds for distributions by differentiating the Gaussian integral. Since \(H_f=O(1/r)\) on the end by (5), its squared norm with this weight and normalization stays bounded as \(R\to\infty\). The same calculation with \(g_0\) in both slots and Cauchy-Schwarz prove the \(L^2\) bound for \(f\) by duality.

There are \(A_+,A_-\in L^2(S^2)\), with \(A_-(\theta)=-2\pi f(-\theta)/(ik)\), such that
\[
 \frac1R\int_{R<|x|<2R}
  \left|W(x)-\frac{e^{ikr}A_+(x/r)+e^{-ikr}A_-(x/r)}r\right|^2 dx
                  \longrightarrow0.                               \tag{8}
\]
For smooth \(f\) the plane synthesis has these outgoing and incoming coefficients \(2\pi f(\theta)/(ik)\) and \(-2\pi f(-\theta)/(ik)\) before adding the outgoing term. This follows by integrating twice by parts in \(s=\theta\cdot\omega\) after averaging \(f\) around the latitude circle. The average is smooth up to both ends, uniformly with two derivatives by Taylor expansion in polar coordinates (odd transverse powers average to zero). For arbitrary \(L^2\) densities approximate by smooth ones. The Gaussian bound controls normalized annular norms uniformly and the displayed spherical expressions are bounded in those norms by polar integration.

We need (8) on translated fixed balls. More precisely for almost every \(\theta\) there are radii \(r_j\to\infty\) such that on each bounded \(y\)-ball
\[
 r_j W(r_j\theta+y)
 =e^{ikr_j}e^{ik\theta\cdot y}A_+(\theta)
       +e^{-ikr_j}e^{-ik\theta\cdot y}A_-(\theta)+o_{L^2_y}(1).        \tag{9}
\]
To see this, first take the mean square error in (9) integrated over \(d\theta\,dr/R\) for \(R<r<2R\) and \(y\) in a fixed ball, with \(r\) in place of \(r_j\). For smooth density the error tends uniformly to zero by expansion on the translated ball. For a difference of densities the integral of the squared field term is bounded by a constant times the squared \(L^2\) density difference by translating \(x=r\theta\), enlarging the annulus, and using the Gaussian bound. The two coefficient errors have the same bound directly. Thus the integrated error tends to zero. Choose a sequence of such annuli with these integrals summable even for balls of radii increasing through the positive integers, and in each choose a radius with the angular and ball integral at most twice the mean. This proves (9) by summability.

### Identifying the direction and eliminating the incoming density

Fix a direction satisfying (1) and (9), distinct from \(\pm e,\pm d\). Pass to a subsequence so \(Z(r_j\theta)\) tends to a number \(z_*\) of modulus one and both \(e^{ikr_j}\), \(e^{ik r_j e\cdot\theta}\) converge. By (5), \(Z(r_j\theta+y)\to z_*\) uniformly on each fixed ball. The functions \(r_j J(r_j\theta+y)\) subconverge smoothly on compact sets to a bounded real function \(J_*(y)\), by the derivative bounds for \(J\). The bound is global since for each fixed ball the same end bound applies in the limit. Equations (5), (6), (9) give in distributions
\[
 \Delta J_*=\Re\left(C_+e^{ik(\theta-e)\cdot y}
                         +C_-e^{-ik(\theta+e)\cdot y}\right),
                   \qquad |C_\pm|=4k|A_\pm(\theta)|.
\]
The squared gradient term tends to zero even after multiplication by \(r_j\). Both frequencies are nonzero and mutually orthogonal. Subtracting the explicit bounded particular solution and using Liouville gives
\[
 J_*(y)=C+\Re\big(B_+e^{ik(\theta-e)\cdot y}
                           +B_-e^{-ik(\theta+e)\cdot y}\big),         \tag{10}
\]
where \(C\) is real and \(B_\pm=-C_\pm/(k^2|\theta\mp e|^2)\).

If \(e\ne\pm d\), choose such a \(\theta\) outside the plane spanned by \(e,d\), and take \(b\) perpendicular to \(e,\theta\). Then \(b\cdot(\theta-d)\ne0\) yet (10) is constant along \(b\), contradicting (1) by compact convergence. Thus \(e=\pm d\). Conjugating \(V\) if necessary, take \(e=d\), repeating (5)–(10) for this choice. Now take \(b=(\theta-d)/|\theta-d|\). The second oscillation in (10) is constant on every line in this direction. On **each** line the maximum and minimum are \(m_\theta,-m_\theta\), since (1) passes to every stated segment and bounds all points by taking all translates. The midpoint of the two extrema is therefore zero. By (10) that midpoint is \(C+\Re(B_-e^{-ik(\theta+d)\cdot y})\) at every base point \(y\). Thus \(B_-=0\). It follows that \(f(-\theta)=0\) almost everywhere.

Equation (7) now says that the entire-wave distribution \(h\) for \(V\) is supported at the single point \(d\). Such a distribution is of finite order and is a finite sum of point derivatives, so \(H_h\) is a polynomial times \(p\). Its boundedness makes the polynomial constant, and the intensity at infinity fixes its modulus to one. Exterior Dirichlet uniqueness gives \(V=aU\) in the chosen orientation. Undoing conjugation proves the criterion. In particular it rules out even singular extra incoming distributions, without assuming an angular density for the candidate.

### Exact pullbacks and comparison modes

For \(V=U\circ\Phi\) on the end, the conjugate possibility would give \(e^{ikd\cdot(\Phi(x)+x)}\to a\) uniformly there. On \(x=t d\) its continuous real argument before exponentiation is \(2kt+O(1)\), impossible. In the other case \(e^{ikd\cdot\delta(x)}\to a\), and \(|U\circ\Phi|^2=|U|^2\) exactly on the end. At any \(\theta\ne d\) with \(F(\theta)\ne0\), choose a sequence \(R\to\infty\) for which \(F(\theta)e^{ikR(1-\theta\cdot d)}=|F(\theta)|\). Formula (3) and equality of intensities imply \(e^{ik(\theta-d)\cdot\delta(R\theta)}\to1\) along the sequence. Hence \(|1-a^{-2}|\le k C|\theta+d|\). Taking such directions to \(-d\) shows \(a=\pm1\). A continuous path starting at \(U\) cannot change sign, by evaluation at a point where \(U\ne0\).

Finally for strict nesting, equality of the complex far fields gives identical physical totals in the outer exterior by Rellich uniqueness. The inner total vanishes on the whole outer wall and gives a nonzero shell mode by continuation. Conversely the criterion in the inner own exterior applied to the stipulated continuation gives, up to scalar and conjugation, the true inner total. Its full zero trace on the outer wall gives the outer total upon restriction by exterior Dirichlet uniqueness. This proves the application without assuming simple connectivity of either solid.
