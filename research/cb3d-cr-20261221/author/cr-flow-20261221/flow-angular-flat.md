# A finite angular space of flat buried displacements with a common confocal generator

## AF1. Statement

Use the physical one-room mirror setting of CP1 and the confocal coordinates \(s,t,\theta\) of (CP1). Only the buried side is prescribed. Suppose there is a fixed finite-dimensional real space \(\mathcal H\) of real analytic periodic angular functions, all vanishing at one fixed real \(\theta_0\), with
\[
          t=h(-s,\theta)\quad(s<0),\qquad
          h(r,\cdot)\in\mathcal H,\qquad
          \partial_r^m h(0,\cdot)=0\quad(m\ge0).                  \tag{AF1}
\]
In some real basis of \(\mathcal H\) assume each scalar coefficient of \(h\) has a bounded holomorphic continuation to
\[
                      0<|r|<r_*,\qquad |\arg r|<\delta_*
\]
for some \(\delta_*>0\), however small. Then a physical match is impossible. The positive arm is subject only to the original smoothness and geometry. The angular condition is on the **shape**, not on the field or the radiation. No finite angular expansion of the physical field is used.

There is no prescribed decay scale in (AF1) beyond flatness on the real ray. For example near zero one can take arbitrary finite sums of products of \(\sin(m(\theta-\theta_0))\) with \(e^{-\log^2 r}\cos(b_m\log r)\), with \(b_m\) fixed real numbers, or add independently chosen radial functions satisfying the stated hypotheses. Neither uniform one-sidedness nor an angular oscillation exponentially small in a power of \(1/r\) is required.

We use the finite Volterra transform and the Mellin estimates FB4–FB6. The new features are the angular differential operators on the unknown displacement, their possible resonances, and a case where even the first distinct pressure coefficient may be absent to every order. We include the changes to the characteristic construction because an individual angular projection no longer satisfies homogeneous Dirichlet conditions on the real negative arm.

## AF2. Characteristic data and the two pressure measurements

Each coefficient of \(h\) is flat also on a smaller uniform complex neighborhood \(|\zeta-r|<c r\) of each small positive \(r\), with scaled derivatives. To see this, take disks of radius \(4a r\) inside the sector for fixed small \(a>0\) and expand in \((\zeta-r)/(4a r)\). On the real interval of scaled length \(1/2\) centered at zero the Taylor polynomial of degree \(n\) differs from the function by \(O(4^{-n})\). A polynomial of degree \(n\) bounded by \(B\) on this interval is bounded by \(C B 2^n\) on a fixed sufficiently small complex disk about its midpoint. For instance rescale to \([-1,1]\), expand in Chebyshev polynomials using bounded cosine coefficients and the explicit formula in \(z\pm\sqrt{z^2-1}\). Take \(n\) a sufficiently large multiple of \(\log(1/r)\) for the desired power and use real flatness with a sufficiently high power. Derivatives follow by Cauchy's formula. The finite angular basis gives the same assertions on a fixed angular strip. In particular the negative arms in polar coordinates about the seam have angles
\[
             -\pi/2+\delta(r,\theta),\quad \pi-\delta(r,\theta)
\]
in \(\xi=s+it\), where \(\delta\) is flat with the same type of scaled analytic bounds. Indeed \(r\sin\delta=h(r\cos\delta,\theta)\) determines the small root uniformly by the analytic implicit equation, since the right side and its first scaled derivatives are flat. The sector between these angles is the exterior of the intersection near the seam.

The weighted physical field \(Y\) satisfies (FB1), is symmetric under interchange of \(s,t\), has the common smooth estimates at the seam from the two true fields, and is zero at both endpoints of this sector. It extends to a slightly larger **real** sector with a fixed complex angular strip and bounds for the scaled first derivatives as in DA2. We justify this use of DA2 without analyticity at the vertex. In polar coordinates straighten by the affine rescaling of the angular interval to \((-\pi/2,\pi)\) at each \(r,\theta\). It differs from the identity by a flat amount. The change of coordinates, its inverse and their first scaled derivatives are bounded analytic on uniform neighborhoods in \(\log r,\varphi,\theta\) on each annulus of bounded log width, by the preceding paragraph. On the full tube the coefficients of the weak equation in the polar energy frame \((\partial_r,r^{-1}\partial_\varphi,\partial_\theta)\) and volume \(r\,dr\,d\varphi\,d\theta\) have uniform angular analytic bounds. Even an inverse power of \(r\) multiplying the angular or radial variation of the angular correction is harmless by flatness. Uniform ellipticity holds for small \(r\). The zero boundary values are at fixed endpoints.

For clarity, the nested radial cutoffs for \(n\) angular differentiations on the full tube give the energy recurrence of DA2
\[
       B_j\le C n B_{j-1}
           +C\sum_{l=1}^j {j\choose l} K^{l+1}l!\, B_{j-l}.
\]
Here \(B_j\) bounds the value and gradient norms of the \(j\)-th derivative on the successively smaller tubes. Testing the differentiated equation with the derivative times a squared cutoff gives the first term by one fewer derivative and the angular gradient. Derivatives of the coefficients give the sum by the analytic bounds. These tests are valid by the actual smooth estimates and zero traces. The gradient term of the undifferentiated principal coefficient is absorbed by ellipticity. Thus \(B_j\le C(C_1 n)^j\) after choosing \(C_1\) sufficiently large. On a fixed-width log annulus about radius \(r_0\), the energy controls the derivatives in the frame \((\partial_{\log r},\partial_\varphi,r_0\partial_\theta)\) with unweighted cylinder measure, and the value by the endpoint Poincaré inequality. The same differentiated cutoff proof on nested log annuli gives the bound \(C(C_2 n)^j\) for all tangential derivatives of total order \(j\le n\) in \(\log r,\theta\), including one gradient. For pure angular derivatives start with the full-tube bounds. For a mixed derivative use a preceding log derivative in the first term and the product rule with both tangential derivatives in the sum. The remaining polar-angle derivatives are obtained by solving the equation for the second \(\varphi\) derivative. As in the analytic strip estimate of A, each term on the right has either at most one \(\varphi\) derivative with total order at most two, or a derivative of a coefficient with the corresponding lower order on the field. Induction through total order \(n\) and then increasing normal count bounds these norms by \(C(C_3 n)^j C_4^b\), where \(b\) is the number of \(\varphi\) derivatives. Indeed for fixed total order choose \(C_4\) large to absorb the terms with strictly smaller normal count at that order. In the coefficient sums absorb the factorials by \({n\choose l}l!\le n^l\) and choose \(C_3\) large for the resulting geometric series. The factors \(r_0\) on angular derivatives need no inversion since unscaled tangential estimates were already obtained. Sobolev embedding with a fixed number of extra derivatives gives the uniform Taylor neighborhoods and bounds claimed. Undoing the straightening loses only a fixed fraction of the neighborhood widths.

The scaled extension has the common power expansions at every fixed order on smaller sets. Here is a justification that avoids any analytic assumption on the Taylor series. On an interior real subbox of each scaled chart, subtract an arbitrarily high Taylor polynomial in \(s,t\) with real angular parameter. For angular analyticity of these coefficients, one can first extract the coefficients by interpolation from this interior subbox at the radii \(r_0, r_0/2,\ldots\). Use fixed finitely many real scaled points unisolvent for polynomials of total degree at most \(N\). A coefficient of degree \(m\) is approximated with real error \(O_N(r_0^{N+1-m})\) and strip bound \(O_N(r_0^{-m})\). Differences at successive dyadic radii are summable on a fixed half-strip by the three-lines bound if \(N>2m+2\). Thus every fixed coefficient is analytic on that same smaller strip. Now the subtracted functions are bounded on smaller complex boxes and \(O_N(r_0^{N+1})\) on the interior real subbox. Propagating smallness across a fixed finite chain of overlapping smaller boxes gives \(O_N(r_0^{c(N+1)})\) with \(c>0\) independent of \(N\). For the first box use the real interval polynomial estimate at the start of this section successively in each variable with truncation proportional to \((N+1)\log(1/r_0)\) and a sufficiently small fixed fraction of that exponent. This gives a fixed positive fraction in the resulting power at each step. For the subsequent boxes use the three-circle inequality along complex lines from an overlapping smaller ball. The scaled chart ranges have bounded size and uniform complex widths, so only finitely many boxes are required, independently of the radius. Taking \(N\) large for each desired order and using differentiated estimates on smaller sets proves the claim.

Consequently (FB2) and the double integral formula apply on a straight sector with a fixed margin beyond the two negative ideal rims, with the exponential angular bounds of FB2 for the full expansion. There is no \(\bar\partial\) error. Indeed the scaled first-derivative bounds just proved give the Fourier decay needed in (FB2), and subtracting the joint power expansions there gives the differentiated axis expansions, as in DA2. In particular the ideal trace \(W_{-1}(r)=Y(-r,0)\) in meridian coordinates obeys
\[
              W_{-1}(r)=-\pi(-r) h(r,\theta)
                               +O_M(r^M\|h(r,\cdot)\|_{\mathcal H}).
                                                                    \tag{AF2}
\]
Use enough terms of the formal pressure, the true zero at \(t=h(r,\theta)\), and integration at fixed \(s=-r\) in the meridian coordinate \(t\). These identities persist on a smaller angular strip by analyticity since \(|h|\ll r\) there. The norm can be any fixed coefficient norm. The exposed tests (FB6) hold without the error (FB4), by the two interior root arguments on this enlarged sector. The leading pressure orders for the two real components are finite. To see this apply the four-dimensional weighted frequency proof of CP2 directly to each **full** real component in the glued reentrant sector. Its two smooth faces have the required common transverse vector pointing into the fluid. The frequency identities require no rotational invariance. No real nonzero projection can vanish throughout the fluid by the fixed plane at infinity. Thus the common jets of each real component cannot vanish identically at the seam. Harmonicity of the leading transverse term, the two formal zero axes and symmetry give \(j_i=2\bmod4\) as in FB7.

## AF3. A finite-dimensional weighted equation

Use the real cutoff and notation of FB5, now with the coefficient vector \(h(r)\in\mathcal H\), its complex Mellin transform \(H_N(\lambda)\), \(z=N+i\lambda\) and \(F_N=\|H_N\|_2\). Use \(N\in\mathbb Z+1/8\) large and all its fixed integer shifts. Suppose \(h\) is nonzero arbitrarily close to zero. The conclusions of FB4–FB5 apply componentwise with exactly the same operators. In the rule following (FB12), for one input \(r^z H\), \(H\in\mathcal H_\mathbb C\), the first term is now \(-\pi_i(-r) H r^z\) for component \(i\). In particular angular operators differentiate the product with \(H\). The remainder bounds in (FB13) hold in the vector norm, since the fixed finite basis and all its required derivatives are bounded exponentially in Fourier order and (AF2) has the same estimate on a fixed strip.

The following argument describes precisely the use of a finite system of angular rows in (FB13). Denote
\[
   B_N^{(m)}=\|H_N/z^m\|_2,\qquad m\ge0 .
\]
For each fixed \(m\), these norms dominate every fixed exponential and
\[
                     B_{N-1}^{(m)}=o(B_N^{(m)}).                  \tag{AF3}
\]
For \(m>0\) they are the weighted norms of the \(m\)-fold primitive in \(\log r\) taken from \(-\infty\). This follows by integration by parts, since the primitives grow at most polynomially toward \(+\infty\) and are flat at the other end. The primitive is nonzero arbitrarily far to the left, so the proof of (FB9) applies.

Suppose the first relative shift in (FB13) is \(q\), with the following data.

1. The coefficient there is \(a_0(\lambda)D/z^\sigma+O(|z|^{-\sigma-1})\) on input \(z\), for \(\sigma=1\) or 2 and a real injective linear map \(D\) from the angular space into the finite row space. The next nonzero **constant** term in the expansions in \(1/z\) is at shift \(q+d\), \(d\ge1\), on input \(z-d\), with coefficient \(a_1(\lambda)A+O(1/|z|)\) and \(A\) real injective. All intervening coefficients are \(O(1/|z|)\). For \(\sigma=2\) require \(d=1\).
2. The scalar factors \(a_i\), possibly depending on \(N\bmod4\), have upper bounds and strictly positive lower bounds in modulus on the measured half-line. Use the negative imaginary endpoint on \(\lambda\ge0\). All angular maps have real matrix entries before multiplication by those factors. Use both endpoints or conjugate the positive-frequency formula to the other half. Later coefficients are bounded at each fixed shift.

Then
\[
                        B_N^{(\sigma)}\asymp F_{N-d}.              \tag{AF4}
\]
Indeed the two displayed leading norms at weight \(N+q\) bound each other by (FB13). The intermediate terms are \(o(B_N^{(\sigma)})\) by (AF3), since they can occur only for \(\sigma=1\). The higher terms are \(o(F_{N-d})\). The estimates for the remainder at either leading shift cost a factor \(O(1/N)\) there. This proves (AF4).

More generally for any fixed integer \(l\ge0\)
\[
                    B_N^{(l\sigma)}\asymp F_{N-ld}.                \tag{AF5}
\]
For the induction multiply the equation by \(z^{-l\sigma}\). The two terms being compared have norms equivalent to \(B_N^{((l+1)\sigma)}\) and \(B_{N-d}^{(l\sigma)}\). The same intermediate argument applies by (AF3). The finitely many further terms are now \(o(B_{N-d}^{(l\sigma)})\) by (AF3). Use the expansion through at least shift \(q+(l+1)d\) to bound the unexpanded remainder by \(O(F_{N-(l+1)d-1}+C_0^N)\) before multiplication, negligible compared to the second norm by the induction hypothesis. The denominators \(z\) and \(z-a\) for any fixed integer \(a\) are comparable uniformly on each line, with ratio \(1+O(1/N)\). This gives (AF5). In particular the following vector relation holds for every fixed \(l\):
\[
    \left\|\frac{A H_{N-d}-m(\lambda)D H_N/z^\sigma}{z^{l\sigma}}\right\|_2
             =o(F_{N-(l+1)d}),\qquad m=-a_0/a_1 .                \tag{AF6}
\]

Define complex subspaces of the complexified angular space by
\[
          V_0=\mathcal H_\mathbb C,\qquad
          V_{p+1}=\{u\in V_0: A u\in D V_p\}.
\]
They decrease and stabilize at some \(V_*\). For every fixed \(l,p\),
\[
          \|\operatorname{dist}(H_N/z^{l\sigma},V_p)\|_2
                                         =o(F_{N-ld}).            \tag{AF7}
\]
For \(p=0\) this is immediate. Given it for \(p\) and all fixed \(l\), use (AF6) and the result for \(p,l+1\). The distance of \(A H_{N-d}/z^{l\sigma}\) to \(D V_p\) is \(o(F_{N-(l+1)d})\). In finite dimensions this bounds the distance of \(H_{N-d}/z^{l\sigma}\) to \(V_{p+1}\) up to a fixed factor, by the quotient linear map and its kernel. Replacing \(z\) by \(z-d\) in that denominator and shifting \(N\) gives (AF7). Thus \(V_*\ne0\) by (AF5). Since \(A,D\) are injective and \(A V_*\subset D V_*\), the two images are equal there. The real map
\[
                           L_* = A^{-1}D\quad\text{on }V_*
\]
is invertible and has a complex eigenvector. Here \(V_*\) is the complexification of a real subspace since both maps are real.

We record also a sign exclusion for \(d=1\). Suppose
\[
        m(\lambda)=1-i+O(e^{-c\lambda})\quad (\lambda\to+\infty).
                                                                    \tag{AF8}
\]
For \(\sigma=1\), all the eigenvalues of \(L_*\) cannot be real. For \(\sigma=2\), they cannot all be strictly positive real numbers.

To verify this, the proof of (FB18) applies to \(H_N\) with its finite coefficient norm. Indeed, if a fixed fraction remains in \(|\lambda|\le N^{\delta_0}\) for all large \(N\) with \(0<\delta_0<1/2\), then \(F_{N-1}/F_N\asymp N^{-\sigma}\) by (AF4) since \(d=1\). Dyadic summation of the nonnegative second differences of \(\log F_N\) gives the very same variance bound along a subsequence, contradicting this low-frequency mass. Thus a positive fraction occurs on the positive high frequencies along a subsequence, also for \(H_{N-1}\) by reindexing. One may insert any fixed constant factor in the frequency threshold. Reality of the input vector ensures the equal masses on the two half-lines.

If all eigenvalues have the indicated type, project onto the real subspace \(V_*\) and take real linear coordinates there in which \(L_*\) is triangular, ordering so that coordinate \(k\) uses only the earlier coordinates besides itself. The projection errors cost \(o(F_{N-1})\) in (AF6) for \(l=0\) by (AF7), \(l=0,1\). Write \(H_N^k\) for a resulting coordinate. For the first one apply the sign proof of FB6 with
\[
              H_{N-1}^k-\gamma H_N^k/z^\sigma,\qquad
                \gamma=(1-i)\lambda_k
\]
where \(\lambda_k\) is its real diagonal entry. In detail use the same entire cutoff \(P_N\) in (FB20), so that (AF6), (AF8) give an integral against \(e^{i\alpha}P_N\overline{H_{N-1}^k}\) equal to \(o(F_{N-1}^2)\). For \(\sigma=1\) use the angle there. For \(\sigma=2\) use \(\alpha=-\pi/4\) since \(\lambda_k>0\), giving \(\Re(-e^{i\alpha}\gamma/(x+i\lambda)^2)\ge0\) for \(x>0,\lambda\ge0\). The half-unit contour shift is justified for the linear coordinates, and the analogue of (FB21) is bounded by
\[
              (N/(N-1))^{\sigma/2} B_N^{(\sigma)} F_{N-1}
\]
up to a fixed coordinate constant. Use the same analytic square root raised to the power \(\sigma\) in that proof. Thus the coordinate \(H_{N-1}^k\) has norm \(o(F_{N-1})\) on \(\lambda>N^{\delta_0}\). The same holds for \(H_N^k/z^\sigma\) there by (AF6) and the nonzero diagonal entry. For each next coordinate increase the threshold by a fixed factor eight, so the cutoff transition occurs above all earlier thresholds. Their contributions to the same integral are negligible by the bounds just proved and the exponentially small cutoff below the transition. This proves the same two estimates by induction. At a fixed final multiple of \(N^{\delta_0}\) all coordinates are negligible, contradicting (AF7) and the high-frequency property. This proves the sign exclusions.

## AF4. A case without a later constant term

We need one variant in which the first coefficient is \(a_0(\lambda)D/z\) to leading order with the same injectivity, and **all** later coefficients are \(O(1/|z|)\) at every fixed shift. This case too is impossible. Indeed by (AF3) and an arbitrarily far truncation in (FB13),
\[
                         B_N^{(1)}\le C_m F_{N-m}                  \tag{AF9}
\]
for every fixed positive integer \(m\) and sufficiently large \(N\). Each fixed later retained term is \(o(B_N^{(1)})\), so it can be absorbed.

Here is where we use the bounded radial sector of (AF1) a second time. In the variable \(t_0=\log r\) the uncut coefficient vector \(h(e^{t_0})\) is bounded analytic on a fixed strip for negative \(t_0\) sufficiently far to the left. For the cut function this implies
\[
          \|(\partial_{t_0}h)e^{-(N-1)t_0}\|_2
                              \le C N^p F_N+C_0^N                \tag{AF10}
\]
for some fixed \(p\). To prove it cover the negative tail by intervals of length \(1/N\). On each interval centered at \(t_c\), Taylor approximate \(h\) at the center through degree \(m_c=\lceil C_1 N(1+|t_c|)\rceil\) using the uniform complex disks. Both value and first derivative errors are at most \(C 2^{-m_c}\) for large \(N\), by the convergent power series on these disks. Choose \(C_1\) large so the weighted sum of squared errors, including any of the polynomial costs below, stays bounded. The polynomial derivative norm on such an interval is bounded by \(C N(1+m_c)^5\) times its \(L^2\) norm. Indeed on a unit interval the sup derivative is bounded by \(C(1+m_c)^3\) times the sup norm by Chebyshev expansion, the bounded cosine coefficients and \(|T_l'|\le l^2\). Hence at least half the sup norm is attained in modulus on an interval of length comparable to \((1+m_c)^{-3}\), giving the required bound after rescaling. The exponential weight varies by a bounded factor on the interval. In passing from weight \(N-1\) to weight \(N\) the factor \(e^{t_c}\) absorbs all fixed powers of \(1+|t_c|\). The part away from this negative tail costs only \(C_0^N\). This proves (AF10).

Let \(g\) be the primitive of \(h\) in \(t_0\) taken from \(-\infty\). Integrate by parts in the integral defining \(F_N^2\), replacing its first \(h\) by \(g'\). This gives
\[
      F_N^2\le B_{N+1}^{(1)}
                \big(2N F_{N-1}+\|e^{-(N-1)t_0} h'\|_2\big).
\]
The boundary terms vanish by flatness and the cutoff, and here the prime is in \(t_0\). By (AF9)–(AF10) and concentration this yields
\[
                     F_N\le C_m N^{p_1} F_{N-m}
\]
for every fixed \(m\) and some \(p_1\) independent of \(m\), using (AF9) with shift \(m+1\). Iteration in each of the finitely many residue classes modulo \(m\) gives
\[
                       \log F_N\le (p_1/m)N\log N+C_m' N.
\]
Consequently \(h\) is bounded on the real ray by \(C_B\exp(-r^{-B})\) for every fixed \(B>0\). For details, on \([\log r-1,\log r+1]\) its value norm is at most \((e r)^N F_N\). Take \(N\) on the grid nearest \(r^{-2B-1}\) and take \(m>2p_1(2B+1)\). The bound beats \(\exp(-4r^{-B})\). Real derivatives in \(t_0\) are bounded by analyticity, so the value at the center is bounded by a constant times the two-thirds power of this \(L^2\) norm, using the interval on which the value stays at least half its maximum at that point.

Such decay is impossible for a nonzero bounded analytic function on the indicated fixed sector. Choose \(b_*>0\) with \(\pi/(2b_*)<\delta_*\) and set \(r=(C+\zeta)^{-1/b_*}\) with \(C\) large. Each coefficient becomes bounded analytic on \(\Re\zeta>0\) and decays faster than every exponential on the positive ray. The half-plane comparison of DA4 forces zero. In fact after constant normalization its negative log modulus is superharmonic, nonnegative and at least \(mR\) on \([R,2R]\) for every fixed \(m\) and large \(R\). Compare off this slit with a positive constant times
\[
        mR\int_1^2 \log\left|\frac{\zeta+Rt}{\zeta-Rt}\right|\,dt .
\]
The integral is bounded on the slit, zero on the imaginary axis and tends to zero at infinity at fixed \(R\). The comparison principle, followed by \(R\to\infty\), bounds the negative log modulus below by \(c m\Re\zeta\) at every fixed interior point. Let \(m\to\infty\). This contradiction proves the variant.

## AF5. The first pressure coefficients with an angular displacement

Write \(j_i,\ell_i=j_i-1,C_i\) as in FB7. If necessary take a constant invertible real change of components so either \(j_1\ne j_2\) or \(j_1=j_2\) with the two leading angular functions independent. Set \(Q_i(r)=r^{-\ell_i}\pi_i(r)\) and use the determinant with entries \(Q_i(\epsilon i r)\) in the first column and \(r^{-\ell_i} W_{\epsilon i,i}(r)\) in the second. The estimates of (FB6) and (FB13) apply to this test. Use fixed real evaluation points where the first-phase coefficient is nonzero. The required angular maps below are functions on such arcs. Since only finitely many real analytic angular functions occur in each leading pair of operators, we may take a finite list of evaluations injective on the span of their images, by adding one point at a time until the kernel vanishes. Identities of those angular maps after this finite testing are therefore identities on the full circle.

Take the input \(r^z H\) of AF3. Put \(w=z+\ell_1\), \(M(w)=(2\cos(\pi w/2)-1)^{-1}\). Both \(\ell_i\) agree modulo four. At shifts two and three the common factors are
\[
                a_l(z)=e^{\epsilon i\pi w/2}(\epsilon i)^l
                      \big((-1)^l M(w+l)-M(w)\big).
                                                                    \tag{AF11}
\]
The determinant coefficient at shift two, divided by \(a_2(z)\), is exactly
\[
 \begin{split}
 A_2 H+\tfrac12\left(
            \frac{C_1 L(C_2 H)}{z+j_2}
                 -\frac{C_2 L(C_1 H)}{z+j_1}\right),\\
 A_2=-\tfrac12\left(
        \frac{C_1 L C_2}{j_2+1}
               -\frac{C_2 L C_1}{j_1+1}\right),                   \tag{AF12}
 \end{split}
\]
and at shift three the constant term divided by \(a_3(z)\) is
\[
         A_3 H,\qquad
         A_3=-\tfrac14\left(\frac{C_1 T C_2}{j_2+1}
                           -\frac{C_2 T C_1}{j_1+1}\right).
                                                                    \tag{AF13}
\]
The terms at zero and one cancel. Indeed the same calculation as (FB23) uses the pressure times the angular input \(H\) on the right of \(S_z^\circ\). Its shift-two term now acts as \(L(C_i H)/(2(z+j_i))\) before taking the determinant. The two pressure corrections are (FB22). This gives (AF12) and (AF13), including the differentiation of \(H\). By (FB24) both factors (AF11) are bounded above and away from zero on their respective half-lines at arbitrary integer shifts of the grid. For \(\epsilon=-1,\ \lambda\to+\infty\), \(a_2(z)\to2,\ a_3(z-1)\to-(1+i)\), with exponential accuracy. Thus the pair of shifts \(2,3\) gives (AF8).

If \(A_2\not\equiv0\), multiplication by \(A_2\) on \(\mathcal H_\mathbb C\) is injective. Now (FB13) with \(q=2\) and the bound on \(a_2\) contradict concentration, since the terms of order \(1/z\) cost \(O(F_N/N)\). Hence
\[
                              A_2=0 .                              \tag{AF14}
\]
Put \(\omega=C_1 C_2'-C_2 C_1'\), with primes denoting angular derivatives. The \(1/z\) coefficient inside (AF12) is
\[
                            D H=\omega H'+\tfrac12\omega'H .       \tag{AF15}
\]

## AF6. Different leading degrees

If \(j_1\ne j_2\), (AF14) and \(T=4b^2-2L\) give
\[
             A_3=-b^2 C_1 C_2
                      \left(\frac1{j_2+1}-\frac1{j_1+1}\right).
\]
This is nonzero as an analytic function. Take \(A\) in AF3 to be multiplication by \(A_3\), with \(d=1\).

If \(\omega\not\equiv0\), (AF15) is injective. Indeed \(D H=0\) implies \((\omega H^2)'=0\), and the constant vanishes by the common zero at \(\theta_0\). Use (AF3)–(AF8) with \(\sigma=1\). Any eigenvector in \(V_*\) obeys
\[
                         D H=\lambda_* A_3 H .
\]
At \(\theta_0\) let \(H\) have order \(k\ge1\) and \(\omega\) order \(m\ge0\). The left side has order \(m+k-1\) and leading coefficient the product of the leading coefficients of \(H,\omega\) times \(k+m/2\). The eigenvalue is nonzero. Therefore \(A_3\) must have order \(m-1\), impossible when \(m=0\), and comparing leading coefficients forces \(\lambda_*\) real in every possible case. The sign exclusion in AF3 gives a contradiction.

If \(\omega=0\) identically, \(C_1,C_2\) are constant multiples of a real analytic function \(C\), both nonzero as functions. By (AF14) and the distinct degrees, \(L C=0\). Absorb the two nonzero constants by real rescalings of the pressure components, so \(C_1=C_2=C\). The first nonzero operator in (AF12) is now at order \(1/z^2\), with
\[
                       D H=\tfrac12(j_1-j_2) C L(C H).
\]
This is injective on the given space. Indeed \(C\) is a nonzero real sinusoid of integer frequency \(n\ge1\) with \(n^2=b^2+1/4\). If \(L(C H)=0\), its solution vanishes at every zero of \(C\), so it is proportional to \(C\) by the ODE, forcing \(H\) constant and hence zero. Apply AF3 with \(\sigma=2\). An eigenvector satisfies
\[
             L(C H)=\mu C H,\qquad
             \lambda_*=-\frac{(j_1+1)(j_2+1)}{2b^2}\mu .
\]
The periodic eigenfunction \(C H\) has frequency \(m\ge0\) with \(\mu=n^2-m^2\), by Fourier expansion. Since it vanishes at all the \(2n\) real zeros of \(C\), one must have \(m\ge n\), and equality would give a forbidden constant \(H\). Thus \(\lambda_*>0\). This contradicts the second sign exclusion in AF3. It resolves all cases of unequal degrees.

## AF7. Equal leading degrees

Now \(j_1=j_2=j\). Write \(C=(C_1,C_2)\). By (AF14), \(\omega\) is constant, necessarily nonzero since the two leading components are independent. Thus \(LC=v C\) with \(v\) real analytic and
\[
                          D H=\omega H'
\]
is injective because of the common zero. We will either use AF4 or apply AF3 with \(\sigma=1\). In the latter case the leading coefficient at the later shift will be multiplication by a single nonzero real analytic function \(A_*\), times the scalar factor (AF11) for that shift. If so, the nonzero eigenvector from (AF7) would solve
\[
                          \omega H'=\lambda_* A_* H
\]
on the whole circle. Its value is zero at \(\theta_0\), so it vanishes by the ordinary uniqueness theorem for this first-order equation. No sign is required in this case.

We verify that these alternatives exhaust the possibilities. The constant terms of the transfer at any fixed relative shift \(l\) mean the terms in the absence of \(1/z\) corrections. All angular differentiations in \(S_z^\circ-1\) and its finite inverse correction cost at least one such power by FB4. Thus these constant terms come just from taking the bracket of the pressure polynomial with the diagonal multiplier \(\mathcal M_z\) applied to that same polynomial times \(H\), as in FB9. In particular at shift three there is no constant term since \(T C\) is parallel to \(C\). At shift four the constant term vanishes by the common multiplier at zero and four and the zero bracket of the pressure coefficient at two with itself.

If \(v\) is nonconstant, at shift five the constant term is
\[
                      a_5(z)\,\omega e v' H ,
           \qquad e=-1/(2(j+1)(j+3)),
\]
by (FB31)–(FB32). Indeed the shift-two and shift-three pressure corrections are both parallel to \(C\). This is the required later shift \(d=3\), and \(a_5\) is bounded above and away from zero by the odd case after (FB24).

If \(v\) is constant, use the recurrence described in FB8. If all free pressure coefficients are constant multiples of \(C\), then every coefficient has that property and *all* the constant terms in the transfer vanish. In this case one cannot discard other Fourier modes on the ground that their projected solutions have flat jets. The rotational boundary condition used in CP2 for an individual mode is absent here. Instead the variant in AF4 applies directly to the angular displacement, since the coefficient at shift two starts with \(a_2(z)D/z\) by (AF12). It yields a contradiction.

Otherwise let \(m\ge4\), \(4\mid m\), be the first free shift whose pressure coefficient \(D_*\) is not a constant multiple of \(C\). At preceding shifts all pressure coefficients are constant multiples. At shift \(m\) the new coefficient cancels by period four, and the next shift has no new constant term. At relative shifts \(m+2,m+3\), with \(k=j+m\), the two candidate constant terms are the respective factors \(a_2(z),a_3(z)\) times \(H\) and the following angular functions:
\[
 \begin{split}
       &-\frac{\det(C,L D_*)}{2(k+1)}
                           +\frac{v\det(C,D_*)}{2(j+1)},\\
       &-\frac{\det(C,T D_*)}{4(k+1)}
                           +\frac{(4b^2-2v)\det(C,D_*)}{4(j+1)} .
 \end{split}                                                       \tag{AF16}
\]
Indeed the new coefficient enters through its shifts by two and three in (FB22), and the other bracket is between \(D_*\) and the corresponding first corrections on \(C\). The equal multipliers at shifts \(m\) and zero give the displayed subtraction. If both functions in (AF16) vanish identically, use \(T=4b^2-2L\), \(k\ne j\), to see that \(\det(C,D_*)=0\). Write \(D_*=\alpha C\) with real analytic \(\alpha\). The first equation then gives \(2\alpha'\omega=0\), contrary to the choice of \(D_*\). Thus the first nonzero entry supplies the required later shift and the claimed injectivity.

This finishes the contradiction in every case. Hence the displacement in (AF1) must vanish identically on a collar. The exact confocal negative patch forces the same exposed continuation by DA, and compactness of the physical wall contradicts that continuation as in CP5. This proves AF1. The argument applies to shapes with a prescribed finite angular span and a common generator, and does not assert either of those restrictions for a general smooth wall.
