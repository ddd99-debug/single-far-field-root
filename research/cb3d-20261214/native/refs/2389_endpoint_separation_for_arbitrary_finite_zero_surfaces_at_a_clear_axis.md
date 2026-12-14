# Endpoint separation for arbitrary finite zero surfaces at a clear axis

## Statement

Fix \(k>0\) and a real unit vector \(d\). Use real orthonormal coordinates with third axis \(d\), centered transversely on the axis in question. The material \(A\) is nonempty, bounded, open and path connected in three dimensions. It has compact connected smooth embedded one-sided complete boundary and connected full exterior. The total for \(e^{ikx_3}\) vanishes on the boundary. Its scattered part is outgoing with leading term \(e^{ikr}F(\theta)/(4\pi r)\). No genus or joint-fluid condition is added.

Assume \(q=y_1+i y_2\ne0\) over the closed solid and that \(\sqrt{-q}\) admits a continuous choice there. This includes a possible bounded complementary projection component. The marking need not be single valued as a function on the projected image alone. Use the two genuine signed layers, from Green's formula for the zero extension and its conjugate,
\[
 V_\epsilon=e^{\epsilon ik w}-S_\epsilon,\quad
 S_\epsilon=\int_{\partial A}\frac{e^{\epsilon ik r_y}}{r_y}\,d\mu_\epsilon(y),
            \qquad \epsilon=\pm1,\quad r_y^2=(Z-y)^2.
\]
Here \(d\mu_+\) is the true conormal into the fluid times surface measure divided by \(4\pi\), and \(\mu_-=\overline{\mu_+}\). All complex squares are bilinear. Put
\[
    a=Z_1-iZ_2=t^2,\quad w=Z_3=tu,\quad c=Z_1+iZ_2,\quad b=c+u^2 .
\]
Take large complex \(t\) with small \(b,u\), using
\[
  r_y=t\sqrt{b-q-2u y_3/t+(|y|^2-(b-u^2)\bar q)/t^2}
\]
with the given leading choice at \(b=0\). Use one common marking for the signs.

Let \(h\ge1\) be integral, \(t=s^{-h}\), and suppose that \(P(s,u,c)\) is monic of degree \(D\ge1\) in \(c\), with coefficients holomorphic near \((s,u)=(0,0)\), satisfying
\[
                         P(0,u,c)=c^D.                              \tag{A}
\]
We test all roots at each parameter, requiring only the value at a repeated root. Consider one sign first. If its total vanishes at every root of \(P(s,u,\cdot)\) for all sufficiently small \(s\ne0\) and all small \(u\), then at the **same targets** it also vanishes for the opposite root marking. Consequently it is impossible for **both physical signs** to vanish on this finite family.

The assertion includes any one jointly holomorphic graph \(c=C(s,u)\) with \(C(0,u)=0\), with no rate restriction. One may also use a local analytic hypersurface equation \(L(s,u,c)=0\) for which \(L(0,u,c)=c^D\) times a holomorphic unit, by Weierstrass preparation. The multiple-root formulation does not require analytic root labels near the central parameter. No claim is made that a second real wall necessarily supplies such a family. The case of a central fiber containing a whole \(c\)-disk and the case of a nonclear axis are not resolved by this argument. General CB uniqueness is open.

## Proof

The spectral calculation and endpoint argument follow the native author notes 75-AXS1 through 75-AXS4. We give the details, extending the argument to symmetric traces of a finite family. The single-sign continuation step used below is reproduced in full in the appendix.

### Radial coefficients uniformly near the center

Fix the vanishing sign and suppress it in \(V,S,\mu\). In coordinates \(T=\epsilon ikt,b,u\), set
\[
 S=\sum_{n\in\mathbb Z} d_n(b,u)T^n,\qquad
 \mathcal F=\sum_{n\ge0} n!d_n(b,u)\lambda^{-n-1}.
\]
On a small \(b\)-disk through zero each \(d_n\) is holomorphic in \(b\) and entire in \(u\) by taking successively larger circles for the extraction. The initial transform is holomorphic for large \(|\lambda|\) and entire in \(u\) there since the leading root, and hence an upper bound on the exponential type, is independent of the fixed bounded \(u\)-set.

We need the graph in the appendix only at generic nonzero offsets. At any sufficiently small \(b_0\ne0\), choose a local branch \(g=\sqrt b\). Near \((0,b_0,g(b_0))\) in \((s,b,u)\) the function \(P(s,u,b-u^2)\) at \(s=0\) equals \((b-u^2)^D\). Prepare its **reduced** local zero hypersurface in \(u\), retaining its zero set. More explicitly, factor the local Weierstrass polynomial into distinct irreducible monic factors with multiplicities and take one copy of each. The product has nonzero discriminant as a holomorphic germ since it is square free over the fraction field in characteristic zero (the convergent power series ring in \(s,b-b_0\) is factorial). At \(s=0\) all roots locally are \(g(b)\). The first nonidentically zero \(s\)-coefficient of the discriminant has only isolated zeros as a function of \(b\). Thus outside a locally discrete exceptional set we have simple roots on a small punctured \(s\)-disk times a smaller offset disk, by factoring out the initial power of \(s\). A finite cyclic cover of \(s\) kills their permutation there. Boundedness removes the puncture with parameters, by the contour formula. Any one resulting graph
\[
                 u=G(t^{-1/H},b),\qquad G(0,b)=g(b)
\]
for some positive integer \(H\) satisfies \(S=e^{Tu}\) by hypothesis. The cover and the offset disk can depend on the point. In particular there are arbitrarily small full circles \(|b|=\rho>0\) covered by such charts. In each small closed annulus use finitely many relatively compact subcharts from the preparation, with only finitely many exceptional points on these compact subsets, and avoid their radii.

The single-sign continuation calculation in the appendix gives analytic continuation of \(\mathcal F\) from infinity at fixed such \(b\) along all finite piecewise smooth paths off \(0,\pm g(b)\), locally holomorphic also in \(b\) with all \(u\) available. Its local graph is \(G\), its cover index is \(H\), and its center parameter is zero. In particular we have single valuedness for \(|\lambda|>\sqrt{|b|}\) by monodromy from the exterior series. On \(|b|=\rho,\ |\lambda|=2\sqrt\rho,\ |u|\le1\) the determination is uniformly bounded by compactness. The local patches agree by uniqueness from infinity for each fixed offset. The estimate uses no matching of the graph branches.

Cauchy extraction in \(\lambda\), then the maximum principle in \(b\) on the original undisturbed coefficients, give
\[
         n!|d_n(b,u)|\le C_\rho (2\sqrt\rho)^n
             \quad (n\ge0,\ |b|\le\rho,\ |u|\le1).
\]
The negative tail is bounded for large \(|T|\) on this compact parameter set by a fixed large contour in \(T\). Hence
\[
            |S|\le C'_\rho e^{2k\sqrt\rho\,|t|}.                     \tag{1}
\]

### Axial spectra on one slit

From now on use the variables \(t,w,c\) with \(w\) fixed in Laurent extraction. Write
\[
 G_y=c-q,\qquad D_y=(w-y_3)^2-G_y\bar q,\qquad
 r_y^2=t^2 G_y+D_y,\qquad f_l(w,c)=[t^l]S .
\]
For small \(c\) and compact \(w\)-sets the marking uses \(t\sqrt{G_y}\) as leading root. Each \(f_l\) is entire in \(w\), holomorphic on one small \(c\)-disk. For \(l\ge-1\) we have
\[
\begin{split}
 (l+1)! f_l(w,c)
       &=\int_{-1}^1 e^{ikwz}(1-z^2)^{l/2} A_l(z,c)\,dz,\\
 A_l(z,c)&=\frac{(\epsilon ik)^{l+1}}{I_l}
     \int G_y^{l/2}e^{-ikz y_3}
           B_l(k^2 G_y\bar q(1-z^2)/4)\,d\mu(y),\\
 I_l&=\int_{-1}^1(1-z^2)^{l/2}\,dz,\qquad
 B_l(x)=\sum_{p\ge0}\frac{x^p}{p!(l/2+1)_p}.                         \tag{2}
\end{split}
\]
Here \((a)_p\) is the rising factorial, \((a)_0=1\). The powers of \(G_y\) use the specified determination. In particular \(|A_l(z,c)|\le C^{l+2}e^{C|z|}\) for complex \(z\), by restricting \(I_l\) from below to the middle half interval and using \((l/2+1)_p\ge 2^{-p}p!\).

Indeed the exponential term of index \(l+1+2p\) in the kernel, with binomial index \(p\) in the power of \(t^2G_y+D_y\), gives the coefficient in question. After removing \((\epsilon ik)^{l+1}G_y^{l/2}/(l+1)!\), sum over \(p\) to obtain
\[
              \sum_{p\ge0}\frac{(-k^2 D_y/4)^p}{p!((l+3)/2)_p}.
\]
The binomial numerator cancels \((l/2+1)_p\) in the duplication of the factorial. Expanding the plane with \(w-y_3\) in (2), the normalized even moments of \((1-z^2)^{l/2+p}\) divided by \(I_l\) at degree \(2j\) are \((1/2)_j(l/2+1)_p/((l+3)/2)_{j+p}\) by the beta integral. Odd moments vanish. The binomial theorem gives the displayed series. All series manipulations are normally convergent on compact sets, the initial Laurent extraction using a sufficiently large circle with \(|D_y/(G_y t^2)|<1\) uniformly with margin.

The negative even coefficients vanish because the even part of \(S\) in \(t\) uses \(\epsilon i\sin(kr_y)/r_y\), entire in \(t^2\). For \(l=-1-2r,\ r\ge1\), the kernel coefficient is
\[
     G_y^{-r-1/2}\binom{-1/2}{r} D_y^r
          \sum_{j\ge0}\frac{(-k^2 D_y/4)^j}{j!(r+1)_j}.               \tag{3}
\]
This follows from \(\binom{j-1/2}{j+r}=(1/2-r)_{j+r}/(j+r)!\) in the term of exponential degree \(2j\). The series in (3) is the normalized series for \(l'=2r-1\). Thus the same spectral representation uses weight \((1-z^2)^{r-1/2}\), with an entire amplitude now polynomial also in \(w\), holomorphic in \(c\) near zero.

For odd indices use a positively oriented ellipse around \([-1,1]\) and the branch agreeing with the real positive weight on the upper bank. The integral on the segment is \(-1/2\) times that on the ellipse, by shrinking to the slit. The exponent before transferring derivatives is greater than \(-1\), and the lower bank has the opposite sign. Extra powers \(w^m\) can thus be transferred to the kernel on this closed contour by \((-\partial_z/(ik))^m\) without endpoint terms. This never requires differentiated half-integer powers to be integrable at the endpoints.

### Uniform smallness of the spectral amplitudes

For every \(\eta>0\) and every finite \(R\) there are \(r_\eta>0,\ K_\eta<\infty\), also depending on \(R\), with
\[
              \sup_{|z|\le R,\ |c|\le r_\eta}|A_l(z,c)|
                         \le K_\eta\eta^l\quad(l\ge1).               \tag{4}
\]
To prove this use arbitrarily large \(K\) with \(\rho=2/K^2\) one of the circles used in (1). Take \(|t|=K l,\ |w|\le l,\ |c|\le K^{-2}\). Then \(|u|\le1/K,\ |b|\le\rho\), with the same root on the full \(t\)-circle, and for large \(l\) this circle computes \(f_l\). By (1),
\[
           (l+1)! |f_l(w,c)|\le M_K(C_0/K)^l\quad(|w|\le l)
\]
with \(C_0\) independent of \(K\), increasing \(M_K\) for finitely many initial indices. The moments through degree \(l\) of \((1-z^2)^{l/2}A_l(z,c)\) on \([-1,1]\) obey the same bound with a fixed enlargement of \(C_0\), by differentiating in \(w\) at zero in (2) and using \(j!l^{-j}\le1\) for \(j\le l\).

Truncate the Taylor series of \(A_l\) in \(z\) at degree \(l\), giving \(P_l\). The error on \(|z|\le R+2\) is bounded by \((C_R/l)^l\) for large \(l\), by the exponential bound following (2) on \(|z|=l\). The coefficients through degree \(l\) are bounded by \(C_1^{l+1}\) by the unit circle. Test the moments against \(\overline{P_l}\) on the real interval and absorb the error. Since the weight is at least \((3/4)^{l/2}\) on the middle interval, we obtain
\[
          \int_{-1/2}^{1/2}|P_l|^2\le M_K(C_2/K)^l+(C_3/l)^l
\]
with bases independent of \(K\). Passing from this \(L^2\) bound to the supremum on \(|z|\le R\) costs at most a fixed exponential after the square root. For example take the centers of \(l+1\) equal subintervals of \([-1/2,1/2]\), and within length \(1/(3(l+1))\) centered at each choose a point with value at most \(\sqrt{3(l+1)}\) times the \(L^2\) norm. In the Lagrange interpolation formula the denominators are at least \((2/(3(l+1)))^l j!(l-j)!\), \(0\le j\le l\). This proves (4) by choosing \(K\) large enough.

### Symmetric traces on a branched family

Write \(c_i\) for the unordered roots of \(P\), counted with multiplicity. For \(a_0=0,\ldots,D-1\) use
\[
        \mathcal T_{a_0}(f)=\sum_{i=1}^D c_i^{a_0} f(c_i).
\]
For any holomorphic \(f\) on a small disk containing all the roots this is holomorphic in \(s,u\) and any auxiliary holomorphic parameters of \(f\). Indeed it is the contour integral of \(c^{a_0}f(c)P_c/P\) divided by \(2\pi i\) on a surrounding circle. For a fixed sufficiently small closed \(u\)-disk, the roots tend uniformly to zero as \(s\to0\) by (A). In particular **only the \(s\)-disk has to shrink** when the disk in \(c\) is made smaller.

Fix \(a_0\) and an arbitrary integer \(N\). Extract \([s^N]\) from
\[
        \mathcal T_{a_0}\big(V(s^{-h},w,\cdot)\big)
                        \Big|_{u=ws^h}=0.                           \tag{5}
\]
At fixed \(w\) this is valid on a small punctured \(s\)-disk. The Laurent series in \(t\) converges normally on the fixed sufficiently small \(s\)-circles used for extraction, with \(w\) on any preassigned compact and \(c\) in a small fixed disk. The plane term gives \(e^{\epsilon ik w}\) times a polynomial in \(w\), possibly zero, since \(\mathcal T_{a_0}(1)\) is holomorphic at the central parameter. The \(l\)-th term in \(S\) uses \([s^{N+hl}]\) of the trace of \(f_l\) with the same substitution. In particular only finitely many negative indices occur, and all of them are retained.

For \(l\ge1\) expand
\[
    \mathcal T_{a_0}(A_l(z,\cdot))=\sum_{j,m\ge0}a_{ljm}(z)s^j u^m .
\]
On each fixed \(z\)-disk, by (4) and the uniform root inclusion,
\[
             |a_{ljm}(z)|\le K_\eta\eta^l D_\eta^j B^m,             \tag{6}
\]
with \(B\ge1\) independent of \(\eta\), and \(D_\eta\ge1\). Indeed the sum over \(D\) values costs at most a fixed factor and Cauchy's inequality uses the fixed \(u\)-disk. The terms extracted have \(j+hm=N+hl\). They carry \(w^m\), with the weight \(1/(l+1)!\) in (2).

View their contributions as functionals on a test function \(\phi\) holomorphic near \([-1,1]\), tested eventually at \(\phi(z)=e^{ikwz}\). In the even terms replace \(w^m e^{ikwz}\) by \((ik)^{-m}\phi^{(m)}(z)\), and integrate by parts retaining every endpoint term. The plane polynomial gives a finite combination of derivatives at \(z=\epsilon\). For odd terms transfer the derivatives on the ellipse as above, taking an ellipse inside the neighborhood of definition of the test. Keep the signs in (5). The result consists of

* a segment integral against an entire density \(E(z)\) from the even terms, and two point functionals at \(\pm1\) continuous in the uniform norm on any respective small neighborhoods,
* a contour integral against a kernel \(O(z)\) holomorphic off the slit, continuing on paths avoiding \(\pm1\) and changing sign around either endpoint.

Here are bounds for the infinite sums in these assertions. For the even density work on any fixed \(z\)-disk. For the odd kernel use compact branch charts off the endpoints. On slightly larger charts the factor \((1-z^2)^{l/2}\) costs at most \(C^l\). Cauchy estimates on the product with the amplitude cost at most an additional \(m! C^{m+1}\) for the transfer, including the powers of \(1/k\). The even endpoint terms involve complementary derivatives of the kernel and test, bounded on fixed neighborhoods with \(i!(m-1-i)!\le m!\). Absorb their count into the exponential. Thus the bounds for fixed \(N\) are majorized up to a fixed factor and \(K_\eta\) by
\[
       (C\eta)^l C^m \frac{m!}{(l+1)!}D_\eta^{N+h(l-m)}
                            \qquad (0\le m\le l+N/h),                \tag{7}
\]
with \(C\) independent of \(\eta\). Choose \(\eta\) small once for the chosen charts, then keep \(D_\eta\) fixed. For \(m\le l\), \(m!/l!\le1/(l-m)!\) makes the extra sum cost at most a constant depending on \(N,D_\eta\) times \(e^{D_\eta^h}\), after absorbing \(C^m\) into a fixed exponential in \(l\). For \(m>l\) there are only boundedly many terms with polynomial loss in \(l\) at fixed \(N\). This proves normal convergence. The finitely many \(l\le0\) use (2), (3) or vanish, and the extra polynomial in \(w\) in (3) just adds finitely many contour transfers.

### Separating the two parts

Testing the functional with \(e^{ikwz}\) gives zero for all complex \(w\), by (5). Hence it annihilates all polynomials by differentiation at zero, and therefore \(1/(\lambda-z)\) for large \(|\lambda|\) by its convergent power series. For one fixed positively oriented ellipse \(\gamma\) around the slit we obtain
\[
  0=P_*(\lambda)+\int_{-1}^1\frac{E(z)}{\lambda-z}\,dz
                    +\oint_\gamma\frac{O(z)}{\lambda-z}\,dz .      \tag{8}
\]
The point terms \(P_*\) are single valued holomorphic off their two points by continuity on arbitrarily small neighborhoods. No finite-order condition on the point functionals is used. Enter the ellipse from the exterior, staying off the slit. The last term continues to the integral on the fixed ellipse plus \(2\pi i O(\lambda)\), by the residue at \(z=\lambda\). The integral on the fixed ellipse is itself holomorphic throughout the interior. The segment term equals
\[
    E(\lambda)\log\frac{\lambda+1}{\lambda-1}
             +\int_{-1}^1\frac{E(z)-E(\lambda)}{\lambda-z}\,dz
\]
with entire last term. Two turns around just one endpoint inside the ellipse restore the odd term and add a nonzero constant times \(E(\lambda)\). Thus \(E=0\). One turn then gives \(O=0\) on the reached branch, hence also on the contour by continuation. In particular the total contribution of odd Laurent indices to (5) vanishes separately for every \(w\).

This holds for every \(N\), so for each \(a_0\) the trace of the odd part is zero as a Laurent germ. The result is joint for small punctured \(s\) and \(w\) on a fixed bounded disk by the normal convergence used in (5). At each such \(s\) it extends to all small \(u\) by the identity theorem applied to the holomorphic trace with \(w=s^{-h}u\). At a given parameter let the distinct roots be \(\lambda_i\) with positive multiplicities \(n_i\). The resulting trace equations are
\[
   \sum_i \lambda_i^{a_0} n_i\,S_{\rm odd}(t,w,\lambda_i)=0,
        \quad a_0=0,\ldots,D-1,\qquad
   S_{\rm odd}(t,w,c)=\tfrac12(S(t,w,c)-S(-t,w,c)).
\]
The Vandermonde matrix on the distinct roots has full column rank. Thus the odd part vanishes at every root. The opposite evaluation at fixed \(w,c\) reverses all distance roots while leaving the target fixed, proving the single-sign assertion. We never assumed that this evaluation obeyed the moving graph equation.

### The plane atom excludes a common surface of the regular parts

If both signs vanish, the single-sign conclusion gives zero at every root also for
\[
 H_\epsilon(Z)=V_\epsilon(t,w,c)+V_\epsilon(-t,w,c)
  =2e^{\epsilon ikw}-2\epsilon i\int
                        \frac{\sin(kr_y)}{r_y}\,d\mu_\epsilon(y).
\]
These are entire in the physical coordinates. By averaging a plane over the sphere the integral terms are regular spherical integrals with smooth angular densities, with \(H_-(Z)=\overline{H_+(\bar Z)}\).

We recall why they have no common complex surface. Project to \(X=(Z_1,Z_2)\in\mathbb C^2\). For \(\Im X\) bounded and \(\Im w\to-\infty\), divide \(H_+\) by \(e^{ikw}\). Its integral part tends uniformly to zero by dominated convergence since the angular measure has no point mass at the positive pole. Use \(H_-\) for \(\Im w\to+\infty\). When the imaginary parts are bounded and real parts tend to infinity the spherical terms decay uniformly. This follows by compactness of the family of weights and rotations, using latitude coordinates along the real direction and the Riemann–Lebesgue lemma. The common set thus projects properly with finite fibers, since even one function on a vertical line is not identically zero. Its image misses large real \(X\).

Locally enclose all common roots in a \(w\)-circle free of either function's zeros at the central base point and then in a neighborhood. Properness ensures that no common roots are missed on a sufficiently small neighborhood. The argument principle for the power sums gives two monic holomorphic polynomials of all respective roots inside this circle. The image is locally the zero set of their resultant, or empty if one has degree zero. An open part of the image would propagate across every boundary point of its interior by the identity theorem, filling the connected base. This is impossible.

Now choose \(s\ne0\) and \(u\) in a regular labeling chart for the reduced family of roots of \(P\), which exists by the same square-free argument as before. A selected holomorphic branch \(c=c(s,u)\) gives a complex surface since \((a,w)=(s^{-2h},s^{-h}u)\) has nonzero Jacobian. If its \(u\)-derivative in \(c\) is nonzero anywhere, the projection to \(X\), equivalently \((a,c)\), has interior. If it vanishes identically, a fiber contains an open set of \(w\)'s. Both are impossible.

### Supplement on the continuation used for (1)

The following appendix supplies the single-sign calculation. All its symbols and numbers are local. Its graph assumption, mentioned there as (2), is \(u=G(t^{-1/h},b)\) jointly holomorphic through zero parameter with \(g(b)=G(0,b)\ne0,\ g^2=b-P\), and \(S=e^{Tu}\) on the graph. Its \(P\) is a scalar center, here zero, unrelated to the polynomial of (A). Its cover index is the integer called \(H\) in the radial coefficient argument. Its \(S\) denotes the positive source integral, i.e. minus the scattered term in the total, and \(F\) there is the transformed Laurent series.

## Appendix. Continuation of the fixed-height transform from a graph

This part reproduces the needed local argument from the earlier work on one measured axis (R2324), with the projected center left at \(P\). Numbering and symbols in the appendix are local. Its \(F\) is \(\mathcal F\) above, not the measured pattern. Its \(p=b-\lambda^2\) is an offset, and the incident function on the graph is exactly \(\exp(T\gamma)\) in its rescaled variable. The determination used in this appendix has \(r_y^2/t^2=b-q-2u y_3/t+(|y|^2-(b-u^2)\bar q)/t^2\), in agreement with the main proof. The formula for \(G\) in the graph notation of the earlier proof means the original graph function in (2), unrelated to \(G_y\). The appendix is entirely about one sign.

Throughout this appendix work on one selected graph holomorphic jointly in the cover parameter and offset on a product neighborhood through zero, as proved in the main text. We denote this choice by \(G\) before rescaling.

### Transformation of the equation

For either sign \(\epsilon\), put \(T=\epsilon ikt\), write \(\gamma(T^{-1/h},b)=G(t^{-1/h},b)\) by this constant rescaling, and let \(S(T,b,u)\) be the negative of its potential term. For every relatively compact smaller parameter disk and each bounded \(u\)-disk it is holomorphic for all sufficiently large \(|T|\). Formula (2) gives
\[
                     |S|\le C_R e^{M|T|}\quad (|u|\le R)
\]
there with the **same** \(M\) for all finite \(R\) since the leading root does not depend on \(u\). All expansions below are at complex infinity in a full annulus. Write
\[
 S=\sum_{n\in\mathbb Z} c_n(b,u)T^n,\qquad
 F(\lambda,b,u)=\sum_{n\ge0} n!\,c_n(b,u)\lambda^{-n-1}.
\]
The coefficients are entire in \(u\) by the contour formula using successively larger circles, and \(F\) is holomorphic for \(|\lambda|>M+1\), entire in \(u\) there. Indeed choose radii \(n/M\) at large \(n\) with \(M>0\), and use Stirling's bound. Negative coefficients satisfy \(|c_{-n}|\le C_R A_R^n\) on compact sets by one fixed circle.

The equation \(4\partial_a\partial_c+\partial_{Z_3}^2+k^2=0\), applied to the potential, gives
\[
             2(T\partial_T+1+u\partial_u)\partial_b S
                    +\partial_u^2 S-T^2 S=0 .
\]
For example \(2t^2\partial_a=t\partial_t-u\partial_u-2u^2\partial_b\) at fixed \(c,Z_3\) and \(t\partial_{Z_3}=\partial_u+2u\partial_b\) at fixed \(a,c\). On transforming this equation the operator on \(F\) is
\[
           -2\lambda\partial_\lambda\partial_b
            +2u\partial_u\partial_b+\partial_u^2-\partial_\lambda^2 .
\]
Its right side is \(c_{-1}/\lambda^2+c_{-2}/\lambda\), since these two terms also enter the nonnegative powers of \(T^2 S\). Set
\[
       p=b-\lambda^2,\qquad r=u/\lambda,\qquad
       H(p,b,r)=\lambda F(\lambda,b,u),\quad E=r\partial_r .
\]
All continuations use the continuously chosen \(\lambda\ne0\). Direct differentiation gives
\[
 4(b-p)H_{pb}+(2+4E)H_b+
        \frac{\partial_r^2-(E+1)(E+2)}{b-p}H=J,                        \tag{5}
\]
with \(J=\lambda(c_{-1}/\lambda^2+c_{-2}/\lambda)\) evaluated at \(u=\lambda r\). For example before multiplication by \(\lambda\), in \((\lambda,p,r)\) coordinates the operator is \((2\lambda\partial_\lambda+2)\partial_p-(\partial_\lambda-r\partial_r/\lambda)^2+\lambda^{-2}\partial_r^2\). In particular (5) has only the mixed second derivative in the two variables \(p,b\), and has polynomial coefficients of degree at most the order of differentiation in \(r\).


### A calculus on finite covers

For any Laurent germ \(L\) with the same type of bounds as \(S\) write \(L_m^*=\mathcal B[T^{-m}L]\), \(m\ge0\), where \(\mathcal B\) is the nonnegative coefficient transform above. With \(\ell_n=[T^n]L\), we have
\[
    \partial_\lambda L_m^*=-L_{m-1}^*+\ell_{m-1}/\lambda\quad (m\ge1).
\]
The last term accounts for the deleted constant coefficient. From a sufficiently large starting value of \(\lambda\), all \(L_m^*\) continue along every finite piecewise smooth continuation path for \(L_0^*\) off zero. On compact charts along the path with the corresponding parameter neighborhoods they satisfy
\[
                            |L_m^*|\le C A^m/m!.
\]
Indeed at the start use \(|\ell_j|\le C D^j/j!\) for \(j\ge0\), \(|\lambda|>D\), and \(n!/(n+m)!\le1/m!\) in the series. On the path, integrate the recurrence and sum using the binomial theorem, since \(j\) ordered integrations cost at most length to the power \(j\) divided by \(j!\). This also applies to the residues since \(|\ell_{l-1}|\le C D^{l-1}/(l-1)!\) and their contributions use \(m-l+1\) integrations for \(1\le l\le m\). In particular, restarting at \(\lambda_0\) anywhere on the path, the only part depending on the new values of \(L_0^*\) for \(m\ge1\) is
\[
       \frac{(-1)^m}{(m-1)!}\int_{\lambda_0}^\lambda
                          (\lambda-\mu)^{m-1} L_0^*(\mu)\,d\mu.       \tag{6}
\]
Here \(b,u\) are fixed and the starting point can depend holomorphically on \(b\). The known terms use only residues and earlier initial values multiplied by the corresponding divided powers. These estimates are locally uniform, also for any fixed finite number of derivatives on smaller charts.

Split any germ on the \(h\)-fold cover into
\[
                       \sum_{j=0}^{h-1} T^{-j/h} L_j(T)
\]
with integer Laurent germs \(L_j\), using the finite root-of-unity projection. For \(S\) only component zero is needed. Set
\[
 \eta(T,b)=\gamma(T^{-1/h},b)-g(b),\quad
 W(T,b,u)=S(T,b,u+\eta(T,b)).
\]
Both \(W\) and its components have the required bounds on every fixed \(u\)-disk, with a possible fixed increase of \(M\). Write \(F^j=\mathcal B[W_j]\). A continuation of \(F\) gives one of all \(F^j\), and conversely a continuation of the full vector gives one of \(F\), locally along paths off \(\lambda=0\) on common parameter neighborhoods. Indeed expand the shift in divided \(u\)-derivatives. In a given component each term uses
\[
                \frac{a(b)}{l!}\partial_u^l L_m^* ,
    \qquad l\le hm+h-1,\qquad |a|\le C^{m+1},
\]
because \(\eta\) starts at degree one in \(T^{-1/h}\), its powers have geometric coefficient bounds, and the input index lies in \(0,\ldots,h-1\). The transformation can be done termwise first at large \(\lambda\) by expanding at large \(T\) on circles and using the factorial estimates just proved for the resulting series. On continuation use the same factorial estimates, with Cauchy's bound for the divided derivatives on a **fixed** smaller \(u\)-disk. The inverse is given by replacing \(\eta\) with \(-\eta\) and retaining component zero. These assertions use ordinary analytic identity along the paths. They do not estimate a variable number of derivatives as a bounded operator on a disk without shrinking it. When a path and its small base neighborhoods have all \(u\)-values available, the statements hold on every compact \(u\)-set. For local continuation the inverse construction is needed only with the paths at fixed \(b,u\) for (6), including a small open margin around them.

### Singularity of the known trace

The value of \(W\) at \(u=g(b)\) is exactly
\[
                   e^{Tg(b)}\,e^{T\eta(T,b)}.                                      \tag{7}
\]
The components of the second factor have subexponential growth, since \(T\eta=O(|T|^{1-1/h})\) (bounded when \(h=1\)). Write one component as \(L^++L^-\) in nonnegative and negative powers of \(T\). The nonnegative part is entire of exponential type zero by Laurent splitting at a large circle. Thus
\[
          \mathcal B[e^{Tg}L^+](\lambda)
                   =(\mathcal B L^+)(\lambda-g).
\]
This follows directly from the binomial series at infinity. The right side is holomorphic off \(g\) and cannot be holomorphic through \(g\) unless \(L^+\) is identically zero. The transform of \(e^{Tg} L^-\) is a sum with geometrically bounded coefficients of the primitives (6) and known terms for \(L=e^{Tg}\), \(m\ge1\), \(L_0^*=1/(\lambda-g)\). It continues along every path off \(0,g\). When \(g\ne0\) it grows at most logarithmically on a full slit neighborhood of \(g\) on any such branch. In fact use paths ending by one radial approach and a bounded angular turn there. The integral of \(1/|\mu-g|\) along these paths is \(O(1+|\log|\lambda-g||)\); bounded lengths give summability by the factorial kernels, and the initial and residue terms are regular there. These assertions hold with locally holomorphic dependence on \(b\) along paths avoiding the two exceptional values.

### Continuing all transverse values

We give two continuation facts for (5) to make the size of the domains in the proof precise.

First, whenever we have continued \(H\) locally along a path with a connected open set of \(r\)-values in successive overlapping charts, we still have an entire function of \(r\) on each resulting base neighborhood, shrinking it if needed. Here we start with an entire function of \(r\) on a nonempty open base. To see this on a new polydisk take the Taylor coefficients in \(r\) at a fixed point of the \(r\)-disk. On compact base subsets their moduli are bounded by \(C^{n+1}\), and on an initial smaller base ball the \(n\)-th roots tend uniformly to zero by Cauchy on arbitrarily large circles. This property propagates through overlapping base balls by the three-circles inequality on complex rays from a center, then taking the supremum. The series thus gives a joint entire extension in the \(r\)-variable. Identity on overlaps and (5) persist. This argument is for continuations in charts, with possible monodromy along paths retained.

Second, suppose \(p\) moves along a finite piecewise smooth path disjoint from the closure of a small disk \(B\) in the \(b\)-plane, the initial datum along \(p=p_i\) is known throughout this disk, and continuation has taken place along a prefix of the path at one \(b=b_0\in B\) with entire dependence in \(r\). Then it is available on that prefix throughout \(B\), with the same dependence. To prove this it suffices to work over compact subpaths with analytic neighborhoods and smaller concentric disks containing \(b_0\). Solve (5) by integrating in \(p\) from \(p_i\) and in \(b\) from \(b_0\), prescribing the two known traces, which agree at their intersection. Use a thin chain of parameter neighborhoods with the chosen path history if the path self-intersects. After division by \(4(b-p)\), the term involving \(H_b\) is integrated by parts in \(b\), leaving a single integral in \(p\) with an operator of degree at most one in \(E\) evaluated at the current \(b\), known terms from \(b_0\), and double integrals having \(r\)-order at most two. There is no unknown \(b\)- or \(p\)-derivative left.

Here are convergence details. Use coefficient norm \(\sum |a_j|R^j\) in \(r\) at any fixed \(R\ge1\). Each integral operator preserves the space of polynomials of degree at most \(n\). On these polynomials the respective norm bounds on the integrands are \(C(n+1)\) and \(C(n+1)^2\). For \(l\) single and \(m\) double integrations, the nested simplices contribute at most
\[
                 \frac{L^{l+m} D_B^m}{(l+m)!\,m!},
\]
where \(L\) bounds lengths along the path including small neighborhoods and \(D_B\) bounds the straight segments from \(b_0\). There are at most \(2^{l+m}\) orders. The sum of these estimates with the operator bounds is at most \(C'\exp(C'(n+1))\), using \((l+m)!\ge l!\,m!\). Expand the known data including integrated \(J\) and traces by monomials. Their coefficient norms decrease faster than each geometric rate on compact base sets. Thus the iterations converge normally with all finite \(R\), giving the asserted solution by holomorphic integration. This solution agrees with the old germs by uniqueness near the initial corner: the equation and the two traces prescribe the Taylor coefficients recursively in total \(p,b\) order, as functions of \(r\). Equality continues along the prefix. In particular the radius in \(b\) does not have to shrink when the available prefix increases toward a possible obstruction.

### Continuing in the \(p\)-direction from the trace

Fix any \(b_0\) in the offset disk and write \(g_0=g(b_0)\). Take any finite piecewise smooth path of \(\lambda\) from a sufficiently large point, with
\[
                          \lambda\notin\{0,g_0,-g_0\}.               \tag{8}
\]
In particular \(2\lambda^2g'(b_0)-g_0=(\lambda^2-b_0+P)/g_0\ne0\) on the whole path. Use the induced path \(p=b_0-\lambda^2\) and a small \(B\) about \(b_0\) as in the preceding paragraph, with \(\lambda=\sqrt{b-p}\) chosen throughout along the path. Take its initial modulus large enough for the initial data. The transformed trace surface is
\[
             r=\frac{g(b)}{\sqrt{b-p}},\qquad b=B_*(p,r)
\]
locally near the path over \(b_0\). The inverse exists by the nonvanishing just imposed.

We show that \(H\) continues along the whole path, including its endpoint. Suppose the first obstruction is at such a point, where the vector of transformed traces continues locally at \(b_0\) by the path. On every compact prefix up to there, that vector is holomorphic for \(b\) in a fixed small neighborhood of \(b_0\), after shrinking for that compact portion including the alleged obstruction. By the two continuation facts we can restart (5) at \(p=p_0\) on the path arbitrarily close before the obstruction, with the full \(b\)-disk and entire \(r\). The shift calculus then also supplies all \(F^j\) with their primitives up to this restart point, locally uniformly on every compact \(u\)-set. The domains of all these known data can be kept fixed even if their norms grow.

### Local crossing with the shifted equation

Write \(D_T=T\partial_T\). Instead of applying a possibly high order trace operator to the unknown in a shrinking neighborhood, use the shifted equation itself. It reads
\[
 2(D_T+1+u\partial_u+B_1\partial_u)
                      (\partial_b-\eta_b\partial_u)W
        +\partial_u^2W-T^2W=0,\qquad B_1=\eta-D_T\eta .                \tag{9}
\]
Relative to the original operator, the new terms are
\[
 2 B_1 W_{ub}-2\eta_b D_T W_u
      -2(D_T\eta_b+\eta_b)W_u-2\eta_b(u+B_1)W_{uu}.
\]
Their coefficients start in strictly positive degree in \(T^{-1/h}\) and are holomorphic there with geometric bounds. In the component equations for \(W_j\) the original operator contributes also \(-2(j/h)\partial_b W_j\) from \(D_T\). This is only first order.

Use the transforms \(F^j\) and \(H^j=\lambda F^j\), with \(p,b,r\) as before. In a new term of positive degree \(l\), input component \(i\) gives output \(j\) with \(i+l=hm+j\). Use the \(m\)-th primitive of \(F^i\) including residues, as in (6). The transformations of the derivatives \(\partial_b,\partial_u\) at fixed \(\lambda\) are by differentiation, and that of \(T^{-m}D_T W_i\) is \((-\lambda\partial_\lambda-1+m)(W_i)_m^*\). A factor \(T^{-i/h}\) differentiated in \(D_T W_u\) gives an additional scalar \(-i/h\) in this formula, with \(i\) here the integer index. Consequently:

* For \(m=0\) all additional second derivatives outside the original operator involve **strictly lower** input index \(i<j\). They use at most one \(p\)-derivative since the pairs are \(\partial_u\partial_b,\partial_u\partial_\lambda,\partial_u^2\).
* For \(m\ge1\) the corresponding terms are operators of order at most two on (6) plus known terms. In coordinates \(p,b,r\) they involve at most one \(p\)-derivative. All coefficients on fixed local charts are bounded by \(C^{m+1}\), absorbing the factor \(m\), and there are boundedly many terms per \(m\) for fixed \(h\).

The original principal part is (5) componentwise, including known Laurent residues computed from each \(W_j\). All the transformation identities hold at large \(\lambda\) and then on the available prefix by the factorial bound and analytic identity.

To cross the putative obstruction, use
\[
 x=p-p_0,\quad z=b-B_*(p,r),\quad y=r-r_0,\qquad
 r_0=g_0/\sqrt{b_0-p_0}.
\]
Write \(h_j(x,z,y)=H^j(p,b,r)\), reserving \(h\) without an index for the ramification degree. We have \(\partial_b=\partial_z\) at fixed \(p,r\), \(\partial_p=\partial_x-(\partial_pB_*)\partial_z\) at fixed \(b,r\), and the old \(\partial_r\) uses only \(\partial_z,\partial_y\). After division by \(4(b-p)\), the left side to solve for is \(\partial_x\partial_z h_j\). Its right side has the following terms:

1. known functions, and order at most two operators in \(z,y\) on \(h_j\), together with possible first derivatives in \(x\) from the component shift \(-2(j/h)\partial_b\) in the old \(\lambda,b,u\) variables;
2. order at most two operators with at most one \(x\)-derivative on lower indices;
3. the preceding \(m\ge1\) terms with (6), again with at most one \(x\)-derivative.

The data on \(x=0\) are known by the restart, and those on \(z=0\) are exactly \(\lambda\) times the transformed traces of the exponential, since \(u=g(b)\) there. They agree at the corner. Integrate this equation on straight segments in \(x,z\) from zero, adding the two data and subtracting their corner.

For details of convergence, use
\[
        \delta=\rho-N|x|-|z|-|y|,\qquad
        \|f\|=\sup_{\delta>0}\delta|f(x,z,y)|
\]
on the holomorphic functions of finite norm, a Banach space. Take small fixed \(\rho\le1\) with a margin in all known charts, then large \(N\). Cauchy's estimates give \(C\|f\|\delta^{-3}\) for up to two \(z,y\) derivatives, \(CN\|f\|\delta^{-2}\) for one \(x\)-derivative alone and \(CN\|f\|\delta^{-3}\) for one \(x\)-derivative with one \(z,y\) derivative. Double integration of a bound \(\delta^{-3}\) costs at most \(1/(2N\delta)\), since the margin at earlier points increases by \(N\) times the remaining \(x\)-length plus the remaining \(z\)-length. Since \(\delta^{-2}\le\rho\delta^{-3}\), the terms of type 1 on the unknown have norm at most \(C/N+C\rho\), and type 2 has norm bounded independently of \(N\). The constants do not increase on shrinking \(\rho\) in a fixed larger coefficient chart.

For type 3 consider the unknown primitive (6) itself as a function on the diamond. At fixed \(b,u\) integrate over \(p'=p_0+\theta x\), \(0\le\theta\le1\), using \(\mu=\sqrt{b-p'}\). Then \(r'=u/\mu,\ z'=b-B_*(p',r')\) satisfy
\[
       |z'-z|+|r'-r|\le C l,\qquad
       |\lambda-\mu|\le C l,\quad |d\mu|\le C |x|\,d\theta,\qquad
       l=(1-\theta)|x| .
\]
Thus the earlier margin is at least \(\delta+(N-C)l\). The primitive, including the factor \(1/\mu\) for \(F^i\), has norm at most
\[
                  C^{m+1}(\rho/N)^m\|h_i\|/m!.
\]
It is holomorphic there by path integration. Cauchy's bounds applied **to this primitive** and the same double integration therefore make the sum of all type 3 operator norms \(O(\rho/N)\). The known parts and their derivatives converge normally on the chart with margin by the estimates for the history in (6).

Use the vector norm \(\max_j \sigma^j\|h_j\|\), with fixed \(0<\sigma<1\) small so that all type 2 terms together have norm below \(1/4\) by strict triangularity. Then shrink \(\rho\) and increase \(N\) so types 1 and 3 together have norm below \(1/2\), allowing the fixed factor \(\sigma^{1-h}\) for the latter. The integral equation is a contraction with known part of finite norm. The solution agrees with the old germs on a smaller diamond by the same uniqueness there. All chosen domain sizes depend on coefficient bounds and available domains, independently of the sizes of the known data.

On a smaller diamond the inverse shift now continues \(F\): for nearby endpoints keep \(b,u\) fixed along the last portion of (6), with the preceding margin estimate and then a fixed small \(u\)-disk for Cauchy bounds on compact subdiamonds. Earlier paths have entire \(u\) available. Thus the factorial estimates in the shift calculus apply. The equation for \(H\) in (5) is preserved by identity. Its continuation has all \(r\)-values by the first continuation fact, and the full disk \(B\) by the second. Taking \(p_0\) close enough before the putative obstruction crosses it, since \(r=g_0/\sqrt{b_0-p}\) varies continuously and the sizes of the diamonds are uniform. This contradiction proves continuation along the entire path.
