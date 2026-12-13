# Identification on trigonometric direction curves and unrestricted algebraic azimuths by translating the logarithm

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix **any** reference \(A\) and **any** \(k>0\). The following result concerns possible individual experiments on curves. We use no extra data at a tested direction.

Take a compact connected Riemann surface with a real structure and delete a finite nonempty conjugation-invariant set, obtaining \(M\). Let \(d:M\to\{d^2=1\}\subset\mathbb C^3\) be holomorphic and real under these real structures. Here \(d^2\) uses the bilinear dot product, while \(|d|\) denotes the Hermitian norm. Suppose that at each deleted point there is a local meromorphic function \(T\) with a pole there. Use \(x=\Re T,\ y=\Im T\) in the parameter estimates only. Allow different choices of \(T\) at different ends. Write \(D(T)=Y\log|T|\) near each end. Suppose there is a nonempty relatively open patch of **real** unit vectors \(\omega\) and constants \(Y,c,C,a>0\) such that, sufficiently near every deleted point,
\[
\begin{array}{ll}
 |y|\ge D(T):\quad & |d\cdot\omega-1|\ge c|d|,\qquad
                         \log |d|\ge c|y|,\\
 |y|\le 2D(T):\quad & |d|\le C |T|^a .
\end{array}                                                        \tag{R1}
\]
There is no upper restriction on the finite exponent \(a\). In particular \(d\) may be bounded along an approach to a deleted point.

On the real arcs of \(M\), except for a locally polar set of parameters, \(A\) is identified by its single full complex far field against **every** original smooth competitor. This includes strictly smaller competitors. In the actual fluid of \(A\), outside just a countable set every open smooth zero surface patch at a real parameter is a zero patch for the entire family. Both conclusions concern a fixed frequency, with any choice of the above family.

One class covered consists of real unit directions given on \(M\) by finite sums
\[
                         d=\sum_{\lambda\in\Lambda} V_\lambda e^{i\lambda T},
                                                                      \tag{R2}
\]
where \(\Lambda\) is a finite set of real frequencies containing a positive and a negative frequency. Here \(T\) is real meromorphic on the compact surface with poles exactly at the deleted points, the nonzero vector coefficients are meromorphic with poles allowed only at those points, and the sum is real under the real structures and has \(d^2=1\). Indeed at each end every nonzero coefficient has a fixed limiting projective direction and its size lies between fixed powers \(|T|^{-b}\) and \(|T|^b\) after increasing \(b\). Choose the observation patch so the scalar products with all the leading vectors at the finitely many ends of both extreme frequencies stay bounded away from zero after unit normalization. For \(Y\) large, in either outer region the extreme exponential dominates every other term uniformly by the positive gap of frequencies and dominates the constant, with logarithmic size at least a positive multiple of \(|y|\). On the doubled strip the entire sum has polynomial size.

In particular for real meromorphic \(h,g,T\) with \(h^2+g^2=1,\ g\not\equiv0\), with all poles of \(h,g\) among the poles of nonconstant \(T\),
\[
                          d=(h,g\cos T,g\sin T)
\]
is covered with no comparison of the pole orders. This includes \(h=t,\ g=\sqrt{1-t^2}\) on the conic and **any nonconstant real polynomial** \(T(t)\), including arbitrarily slow nonzero linear rotation. It also allows \(h=t^n\) and \(T=t\) on the normalized cover \(g^2=1-t^{2n}\), for every positive integer \(n\). Another case on the plane is \(d=(\cos t,\sin t\cos(\alpha t),\sin t\sin(\alpha t))\) for any irrational real \(\alpha\), by expansion into finitely many exponentials. Here the direction stays bounded on the entire real axis.

There is also one uniform assertion. Fix \(A\) and a compact positive frequency band. In the physical wavevector space there is **one compact globally subanalytic set** \(S\) containing every parameter of every bounded nonzero component in the actual fluid of \(A\), hence every possible protruding rival as defined in Appendix II. It contains no nonconstant semialgebraic arc and no nonconstant arc \(k d(t)\) of the type (R1) at any fixed frequency in the band. The test does not need bounds on the pole orders, constants or genus. This uniform assertion is about bounded components and protruding rivals. The polar conclusion above for all competitors uses the continuation argument separately.

These statements do not rule out an individual exceptional direction.

## Proof

### Propagation to the free end

Use the two families \(f,g_0\) of Appendix I, the total and its reflected conjugate on common spatial continuation charts, now restricted to \(d\) on \(M\). On the physical end the second family uses the opposite exponential and the incoming layer. Holomorphy uses the real structure on \(M\). Bounded-above subharmonic functions on \(M\) are constant by removability at the deleted points and compactness. Thus the all-path continuation lemma in Appendix I applies unchanged. In particular a common spatial chart obtained in that argument has the full family for every parameter in \(M\). The same is true in the actual physical fluid, independent of that lemma.

We first rule out common analytic hypersurface germs which project dominantly to the spatial variables. The projection argument of Appendix I works here with a proper scalar holomorphic function \(l\) on \(M\). Choose one meromorphic on the compactification with poles at exactly the deleted points, for example by Riemann–Roch applied to large equal pole orders there, avoiding the finitely many proper subspaces where a leading coefficient vanishes. It is finite over compact subsets of the plane in the sense of a proper finite map. Remove the spatial zero sets of the finitely many \(f(\cdot,t)\) for \(l(t)=0\), which are nontrivial fields by continuation from the physical end. Indeed a complex incident exponential cannot be the negative of a radiating layer, by restriction to a real ray along which the exponential has modulus at least one.

On the remaining connected chart the supremum of \(-\log|l(t)|\) over the codimension-one part of the simultaneous zero set is plurisubharmonic or identically minus infinity, with the empty supremum minus infinity. This is exactly the local Weierstrass and upper semicontinuity argument of Appendix I. No full parameter fiber is possible after the removal. Thus a common hypersurface with open spatial projection forces such a projection through each overlapping chart back to the free end, and the projection there cannot miss an open set of real space by the totally real slice test. Only the scalar exhaustion in this step uses meromorphicity. The map \(d\) itself can have essential singularities.

### A barrier on common roots along a ray

Fix any \(\omega\) of (R1). Use a complex inverse radius \(z\), starting from positive \(z\), in the free-end expressions of Appendix I at \(\omega/z\). Write \(u=\log(1/|z|)\). Every joint root satisfies
\[
       e^{\pm ik L}=-z A_\pm,\quad
       L=(d\cdot\omega-1)/z,\quad
       |A_\pm|\le C e^{C|d|},\qquad
       u+k|\Im L|\le C+C|d| .                                      \tag{R3}
\]

All joint roots approach the deleted points uniformly as \(|z|\to0\), since \(|d|\to\infty\) along the roots by (R3) and \(d\) is bounded on compact subsets. In the following all estimates hold for sufficiently large \(u\) and are uniform on the indicated observation patch. Increase \(a\) to a positive integer if necessary, choose an **even** integer \(m>\max(a,2)\), set \(p=m/a>1\), and use a logarithm \({\cal D}=\log\) with argument in \((-\pi/2,3\pi/2)\).

On the outer region \(|y|\ge D(T)\), by (R1) and (R3) we have
\[
    |L|\asymp |d|e^u,\qquad |\Im L|/|L|=O(e^{-u}),\qquad
            \log|L|\ge c_1(u+|y|).
\]
The logarithm \({\cal D}L\) is defined, away from its cut. On \(|y|\le 2D(T)\), instead write
\[
      S=i C_0(\sigma T)^a,\qquad \sigma=\operatorname{sign}x .
\]
The two sides have locally constant \(\sigma=\pm1\) since \(|x|\sim|T|\) there. The real part of \((\sigma T)^a\) is asymptotic to \(|T|^a\), while \(|\Im L|\le C'|T|^a\) by (R3). Take \(C_0\) sufficiently large to ensure \(\Im(L+S)\ge |T|^a\) at these roots. Even where \(L=0\), \({\cal D}(L+S)\) is defined holomorphically near the root. Write
\[
           E_o=\Re[({\cal D}L)^m],\qquad
           E_i=\Re[({\cal D}(L+S))^m].
\]
Both are pluriharmonic on their respective local neighborhoods. Since the imaginary parts of the logarithms are bounded, at the roots
\[
            E_o\ge c_2(u+|y|)^m,\qquad E_i\ge0 .
\]

The important estimate in the overlap \(D(T)\le|y|\le2D(T)\) is
\[
                  |E_o-E_i|=O((\log|T|)^m).                         \tag{R4}
\]
For \(u\le 2(a+1)\log|T|\) this follows from the upper bounds on \(|L|,|L+S|\) and the lower bounds just given. Otherwise \(|S/L|\le C|T|^a e^{-u}\le C e^{-u/2}\), since \(|d|\ge1\). The joining segment stays uniformly away in angle from the cut by the outer estimate. The two logarithms on this same branch differ by \(O(e^{-u/2})\) and have size \(O(u)\). The difference of powers is bounded by \(C u^{m-1}e^{-u/2}\), proving (R4). In particular no term of order \(u^{m-1}\) from a branch change has been discarded.

For \(B>0\) define the two local functions
\[
 \begin{split}
 W_o&=-\Re(T^m)+|\Im(T^m)|-B E_o,\\
 W_i&=-\Re(T^m)+\tfrac32 mY |x|^{m-1}\log |x|-B E_i .
 \end{split}
\]
These are locally plurisubharmonic. The absolute imaginary part is a maximum of pluriharmonic functions and the correction in \(x\) is convex where used. For fixed \(B\), in the overlap we have
\[
 W_o-W_i=m|x|^{m-1}(|y|-\tfrac32 Y\log|x|)
                       +o(|x|^{m-1}\log |x|).
\]
Indeed (R4) is lower order there, and the expansion of \(T^m\) uses \(|y|=O(\log|x|)\). Thus use \(W_i\) inside the inner seam, the maximum on the overlap and \(W_o\) beyond the outer seam. Since \(\log|T|/\log|x|\to1\) in the overlap, each seam has strict ordering in the required direction. The resulting \(W\) near every root is the restriction of a continuous plurisubharmonic function.

For sufficiently large fixed \(B\), at all the roots there exists a uniform \(b>0\) such that
\[
                         W\le -b(|T|^m+u^p).                         \tag{R5}
\]
For \(W_i\) this follows from \(|y|=O(\log|T|)\), evenness, \(E_i\ge0\) and \(u\le C'|T|^a\) there. For \(W_o\), if \(|y|\le\delta |T|\) with small enough fixed \(\delta\), the first two terms sum to at most \(-|T|^m/2\) by evenness and continuity on the circle. Otherwise \(E_o\) controls both \(u^m\) and \(|T|^m\), so \(B\) can be chosen to dominate the other terms. Here \(p\le m\). Fix \(B\) first and shrink the punctured disk to enforce the strict seam orders.

If the two functions on this ray product had a common curve, take the supremum of \(W\) on the fibers of the union of their common one-dimensional components, using minus infinity for empty fibers. No entire fiber occurs by (R3) at a bounded parameter. This supremum is upper semicontinuous by (R5), closedness of the union and compactness away from the ends. Where finite it is attained. It is subharmonic. Indeed, at a maximizing point take a local branch of the curve with its normalization, where projection has the form \(z=z_0+\tau^j\) in a local parameter. The restriction of the local plurisubharmonic function is subharmonic in \(\tau\), and its circle mean is bounded by the circle mean of the supremum in \(z\), giving the submean test. At empty fibers the inequality is automatic.

But (R5) bounds the supremum above by \(-b(\log(1/|z|))^p\), with \(p>1\). Comparison on annuli with harmonic functions affine in \(\log|z|\), zero on a fixed outer circle and given by this bound on the shrinking inner circle, forces it identically minus infinity. Thus there is no common curve. As in Appendix I a local common hypersurface through a point over such a real ray would restrict to a common curve, since it cannot contain the full ray product locally by (R3) and identity. Uniform constants on the patch give a missed real open set. This contradicts propagation and proves the required exclusion.

### From the spatial exclusion to the two conclusions

The stationarity and comparison arguments of Appendix I now apply on \(M\) with this exclusion. Explicitly, a tangent field in parameter direction must be tangent to each regular common hypersurface, so its spatial patch is universal by identity. Weierstrass resultants in a spatial coordinate on countably many product charts give only countably many exceptional parameters for open real zero patches. The all-path lemma costs a locally polar set. For any two rivals occurring at remaining parameters we obtain zero on the exposed frontier in each respective fluid by transfer of open patches, exactly as in (3) of Appendix I. The positive volume lower bound and separability then give countably many bodies. Each different one has only finitely many matching real directions by Dirichlet multiplicity in an omitted component. Each direction has at most countably many preimages in \(M\), since \(d\) is nonconstant. This proves the polar conclusion for all rivals. In the physical fluid the proof of patch stationarity used no path exclusion.

For uniformity take the compact decreasing finite tests \(S_j\) of Appendix II. A sufficiently late test already contains no nonconstant semialgebraic arc. If arbitrarily late tests still contain arcs of the present type, pass to a sequence with a common starting point index in (W1). This can be done on subintervals by the finite closed cover property. Take real parameters interior to the subintervals with wavevectors approaching some \(p_*\) in the band. Use the same small complex ball about \(p_*\) as in (W2). In each corresponding \(M_j\) continue along a path until the complex wavevector first meets the boundary of that ball, possible by taking a path to a large imaginary value of the local pole coordinate near a deleted point using (R1). The frequency branch on the ball is the positive chosen constant for that curve along the path, by the equation \(p^2=k_j^2\). The initial path images have a subsequential compact connected limit containing \(p_*\) and meeting the boundary. Its common zeros cannot disconnect the fluid by (W2). Thus as in Appendix II the starting point and endpoint are joined in a relatively compact connected open portion of the fluid with no universal zero for the \(j\)-th curve, for all sufficiently large indices. Use patch stationarity just proved in the physical fluid on this \(j\)-th curve. The subinterval contains a real parameter outside the countable exceptions. The zeros have dimension at most one in that portion and cannot disconnect it. This contradicts (W1), proving the assertion for one finite test. The return to actual protruding walls uses only the argument in Appendix II.

## Appendix I. Physical families, stationarity, all-path continuation and comparison

