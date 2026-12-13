# Single incidence on transcendental direction curves for arbitrary smooth obstacles

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix **any** reference \(A\) and **any** \(k>0\). The following result concerns possible individual experiments on curves. We use no extra data at a tested direction.

Take a compact connected Riemann surface with a real structure and delete a finite nonempty conjugation-invariant set, obtaining \(M\). Let \(d:M\to\{d^2=1\}\subset\mathbb C^3\) be holomorphic and real under these real structures. Here \(d^2\) uses the bilinear dot product, while \(|d|\) denotes the Hermitian norm. Suppose that at each deleted point there is a local meromorphic function \(T\) with a pole there. Use \(x=\Re T,\ y=\Im T\) in the parameter estimates only. Allow different choices of \(T\) at different ends. Suppose

* \(|d|\to\infty\) at each end.
* There is a nonempty relatively open patch of **real** unit vectors \(\omega\) and constants \(Y,c>0,\ 0<a<1\) such that, sufficiently near every deleted point,
\[
\begin{array}{ll}
 |y|\ge Y:\quad & |d\cdot\omega-1|\ge c|d|,\qquad
                         \log |d|\ge c|y|,\\
 |y|\le 2Y:\quad & |d|\le C |T|^a .
\end{array}                                                        \tag{M1}
\]

On the real arcs of \(M\), except for a locally polar set of parameters, \(A\) is identified by its single full complex far field against **every** original smooth competitor. This includes strictly smaller competitors. In the actual fluid of \(A\), outside just a countable set every open smooth zero surface patch at a real parameter is a zero patch for the entire family. Both conclusions concern a fixed frequency, with any choice of the above family.

An explicit class is
\[
                 d=(h,\ g\cos T,\ g\sin T),\qquad g^2=1-h^2          \tag{M2}
\]
in any real orthonormal frame, where \(h,g,T\) are real meromorphic on the compact surface, \(h,T\) have exactly the same nonempty pole set, and the pole order of \(T\) is strictly higher at each pole. In particular one may take \(h=t,\ g=\sqrt{1-t^2}\) on the conic and \(T\) **any real polynomial of degree at least two** in \(t\). The real branches with \(-1<t<1\) in this example are genuinely nonalgebraic. Indeed the first coordinate is \(t\), and the other two in complex combination give \(g e^{iT}\), with an essential singularity at infinity persisting under every finite algebraic cover. An algebraic arc would imply algebraicity over \(\mathbb C(t)\) by the nonconstant first coordinate.

For (M2), \(|h|\to\infty\) and \(|g/h|\to1\) at the ends. Take a patch of vectors whose transverse length is at least \(1/2\). The transverse contraction divided by \(g\) is the transverse length times \(\cos(T-\phi)\) with real \(\phi\), of modulus at least \(\sinh |y|/2\). Thus for sufficiently large \(Y\) that contribution dominates the axial one and the constant, and \(|d|\) is comparable to \(|h| e^{|y|}\) there. In strips of bounded \(y\) the pole order ratio gives (M1).

There is also one uniform assertion. Fix \(A\) and a compact positive frequency band. In the physical wavevector space there is **one compact globally subanalytic set** \(S\) containing every parameter of every bounded nonzero component in the actual fluid of \(A\), hence every possible protruding rival as defined in Appendix II. It contains no nonconstant semialgebraic arc and no nonconstant arc \(k d(t)\) of the type (M1) at any fixed frequency in the band. The test does not need bounds on the pole orders, constants or genus. This uniform assertion is about bounded components and protruding rivals. The polar conclusion above for all competitors uses the continuation argument separately.

These statements do not rule out an individual exceptional direction.

## Proof

### Propagation to the free end

Use the two families \(f,g_0\) of Appendix I, the total and its reflected conjugate on common spatial continuation charts, now restricted to \(d\) on \(M\). On the physical end the second family uses the opposite exponential and the incoming layer. Holomorphy uses the real structure on \(M\). Bounded-above subharmonic functions on \(M\) are constant by removability at the deleted points and compactness. Thus the all-path continuation lemma in Appendix I applies unchanged. In particular a common spatial chart obtained in that argument has the full family for every parameter in \(M\). The same is true in the actual physical fluid, independent of that lemma.

We first rule out common analytic hypersurface germs which project dominantly to the spatial variables. The projection argument of Appendix I works here with a proper scalar holomorphic function \(l\) on \(M\). Choose one meromorphic on the compactification with poles at exactly the deleted points, for example by Riemann–Roch applied to large equal pole orders there, avoiding the finitely many proper subspaces where a leading coefficient vanishes. It is finite over compact subsets of the plane in the sense of a proper finite map. Remove the spatial zero sets of the finitely many \(f(\cdot,t)\) for \(l(t)=0\), which are nontrivial fields by continuation from the physical end. Indeed a complex incident exponential cannot be the negative of a radiating layer, by restriction to a real ray along which the exponential has modulus at least one.

On the remaining connected chart the supremum of \(-\log|l(t)|\) over the codimension-one part of the simultaneous zero set is plurisubharmonic or identically minus infinity, with the empty supremum minus infinity. This is exactly the local Weierstrass and upper semicontinuity argument of Appendix I. No full parameter fiber is possible after the removal. Thus a common hypersurface with open spatial projection forces such a projection through each overlapping chart back to the free end, and the projection there cannot miss an open set of real space by the totally real slice test. Only the scalar exhaustion in this step uses meromorphicity. The map \(d\) itself can have essential singularities.

### A barrier on common roots along a ray

Fix any \(\omega\) of (M1). Use a complex inverse radius \(z\), starting from positive \(z\), in the free-end expressions of Appendix I at \(\omega/z\). Write \(u=\log(1/|z|)\). Every joint root satisfies
\[
       e^{\pm ik L}=-z A_\pm,\quad
       L=(d\cdot\omega-1)/z,\quad
       |A_\pm|\le C e^{C|d|},\qquad
       u+k|\Im L|\le C+C|d| .                                      \tag{M3}
\]
Hence as \(|z|\to0\) all joint roots approach the deleted points uniformly, with \(|d|\to\infty\). For \(|y|\ge Y\), (M1) gives uniformly
\[
  |\Re L|\asymp |d|/|z|,\qquad
  r=\log|\Re L|=u+\log |d|+O(1)\ \ge\ c_1(u+|y|).
                                                                    \tag{M4}
\]
For \(|y|\le 2Y\) we have \(u=O(|T|^a)\), and on the overlap \(Y\le |y|\le 2Y\) also \(r=O(|T|^a)\). Constants may depend on the fixed family. All estimates below apply in a sufficiently small punctured \(z\)-disk.

Choose a positive **even** integer \(m\) satisfying \(am<m-1\). On the region of (M4) define
\[
       W_o=-\Re(T^m)+|\Im(T^m)|-B\,r^m,
\]
and on the bounded strip of (M1) define
\[
       W_i=-\Re(T^m)+\tfrac32 mY |x|^{m-1}.
\]
These are locally plurisubharmonic near the indicated roots. Indeed the first two terms of \(W_o\) give the maximum of two pluriharmonic functions. On each side with \(|\Re L|\) sufficiently large the function of the real variable \(v=\Re L\) given by \(-(\log|v|)^m\) is convex, since its second derivative is
\(m(\log|v|)^{m-2}(\log |v|-m+1)/v^2\). Also \(m\ge2\) and the absolute power in \(W_i\) is convex.

On the overlap, where \(|x|\to\infty\), uniformly
\[
          W_o-W_i=m(|y|-3Y/2)|x|^{m-1}+o(|x|^{m-1}).                \tag{M5}
\]
Indeed \(|\Im(T^m)|=m|y||x|^{m-1}+O(|x|^{m-2})\) there and \(B r^m=O_B(|x|^{am})\). Thus use \(W_i\) inside \(|y|<Y\), the maximum on the overlap, and \(W_o\) outside \(|y|>2Y\). At the seams the inequalities are strict in the required directions. Call the resulting function on the roots \(W\). Near each such point it is the restriction of a continuous plurisubharmonic function.

For a sufficiently large fixed \(B>0\), there is \(b>0\) such that at all roots
\[
                          W\le -b(|T|^m+u^m).                        \tag{M6}
\]
For \(W_i\) this follows from bounded \(y\), evenness and \(u=O(|T|^a)\). For \(W_o\), if \(|y|\le\delta |T|\) for a sufficiently small fixed \(\delta\), then \(-\Re(T^m)+|\Im(T^m)|\le-|T|^m/2\) by evenness and continuity on the unit circle. Otherwise \(r\ge c_1(u+\delta|T|)\) dominates both scales and \(B\) can be chosen to absorb \(2|T|^m\). Fix \(B\) first and then shrink the disk to enforce (M5).

If the two functions on this ray product had a common curve, take the supremum of \(W\) on the fibers of the union of their common one-dimensional components, using minus infinity for empty fibers. No entire fiber occurs by (M3) at a bounded parameter. This supremum is upper semicontinuous by (M6), closedness of the union and compactness away from the ends. Where finite it is attained. It is subharmonic. Indeed, at a maximizing point take a local branch of the curve with its normalization, where projection has the form \(z=z_0+\tau^j\) in a local parameter. The restriction of the local plurisubharmonic function is subharmonic in \(\tau\), and its circle mean is bounded by the circle mean of the supremum in \(z\), giving the submean test. At empty fibers the inequality is automatic.

But (M6) bounds the supremum above by \(-b(\log(1/|z|))^m\), with \(m>1\). Comparison on annuli with harmonic functions affine in \(\log|z|\), zero on a fixed outer circle and given by this bound on the shrinking inner circle, forces it identically minus infinity. Thus there is no common curve. As in Appendix I a local common hypersurface through a point over such a real ray would restrict to a common curve, since it cannot contain the full ray product locally by (M3) and identity. Uniform constants on the patch give a missed real open set. This contradicts propagation and proves the required exclusion.

### From the spatial exclusion to the two conclusions

The stationarity and comparison arguments of Appendix I now apply on \(M\) with this exclusion. Explicitly, a tangent field in parameter direction must be tangent to each regular common hypersurface, so its spatial patch is universal by identity. Weierstrass resultants in a spatial coordinate on countably many product charts give only countably many exceptional parameters for open real zero patches. The all-path lemma costs a locally polar set. For any two rivals occurring at remaining parameters we obtain zero on the exposed frontier in each respective fluid by transfer of open patches, exactly as in (3) of Appendix I. The positive volume lower bound and separability then give countably many bodies. Each different one has only finitely many matching real directions by Dirichlet multiplicity in an omitted component. Each direction has at most countably many preimages in \(M\), since \(d\) is nonconstant. This proves the polar conclusion for all rivals. In the physical fluid the proof of patch stationarity used no path exclusion.

For uniformity take the compact decreasing finite tests \(S_j\) of Appendix II. A sufficiently late test already contains no nonconstant semialgebraic arc. If arbitrarily late tests still contain arcs of the present type, pass to a sequence with a common starting point index in (W1). This can be done on subintervals by the finite closed cover property. Take real parameters interior to the subintervals with wavevectors approaching some \(p_*\) in the band. Use the same small complex ball about \(p_*\) as in (W2). In each corresponding \(M_j\) continue along a path until the complex wavevector first meets the boundary of that ball, possible by escape at a deleted point. The frequency branch on the ball is the positive chosen constant for that curve along the path, by the equation \(p^2=k_j^2\). The initial path images have a subsequential compact connected limit containing \(p_*\) and meeting the boundary. Its common zeros cannot disconnect the fluid by (W2). Thus as in Appendix II the starting point and endpoint are joined in a relatively compact connected open portion of the fluid with no universal zero for the \(j\)-th curve, for all sufficiently large indices. Use patch stationarity just proved in the physical fluid on this \(j\)-th curve. The subinterval contains a real parameter outside the countable exceptions. The zeros have dimension at most one in that portion and cannot disconnect it. This contradicts (W1), proving the assertion for one finite test. The return to actual protruding walls uses only the argument in Appendix II.

## Appendix I. Physical families, stationarity, all-path continuation and comparison

