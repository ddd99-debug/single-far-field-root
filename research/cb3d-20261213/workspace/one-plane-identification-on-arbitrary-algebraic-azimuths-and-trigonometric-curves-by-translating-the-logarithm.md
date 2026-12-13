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

# One-plane identification at every fixed smooth reference body and every fixed positive frequency outside a pluripolar set of directions

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix **any** original reference \(A\) and **any** prescribed \(k>0\). Let
\[
 \mathcal E(A,k)=\{d\in S^2:\ \text{some original }B\ne A
                         \text{ has } F_B(\cdot;d)=F_A(\cdot;d)\}.
\]
Then \(\mathcal E(A,k)\) is contained in a locally pluripolar subset of the complex unit quadric. In particular it has surface measure zero. Moreover, for each fixed real algebraic curve on the sphere the exceptional directions on its regular arcs are locally polar in the complexified curve parameter. In particular this holds separately on **every** great circle and every nondegenerate latitude, including choices after \(A,k\) are fixed.

There are no assumptions of genericity of the shape, convexity, symmetry, analyticity, a priori bounds on the competitor, or a common competitor for different directions. Only the one complete complex column for the individual direction is used for identification. The result allows exceptional prescribed directions and therefore leaves the unrestricted CB question open.

Here is a stronger intermediate conclusion. Fix the full angular parameter surface, or the normalization of any irreducible algebraic angular curve carrying a real arc. Apart from a countable local collection of proper analytic zero sets in this parameter, every real open zero surface patch in the reference fluid at a real parameter is a zero patch for **all** parameters of the chosen family. On a curve the exclusions for this patch assertion are countable. We will need the same assertion on each of countably many common continued charts. The additional pluripolar exclusion in the main result permits transfer even between *smaller* competitors by detecting all continuable paths at once.

## Proof

### Parameter spaces and common charts

Let \(\mathcal Q=\{d\in\mathbb C^3:d\cdot d=1\}\). Use \(M=\mathcal Q\), or take the smooth connected projective normalization of an irreducible complex projective curve of directions with a real arc and remove the finitely many points over infinity, giving \(M\). In the second case write \(d(t)\) for its map to \(\mathcal Q\); it is meromorphic on the compact curve and has a pole in at least one coordinate at each deleted point. We use real points on the regular arcs, away from singularities and ramification, which lose only finitely many directions in the curve case. Conjugation lifts to the normalization because the irreducible curve carrying the real arc is invariant under conjugation. A general real algebraic curve is handled component by component, with the finitely many isolated or singular points immaterial.

Use the analytic family and path lemma proved in the appendix at this fixed \(k\). It applies also on \(M\) in the curve case since bounded-above subharmonic functions extend through the deleted points by removability and are constant on a connected compact Riemann surface. The factor in the appendix at fixed \(k\) is a harmless nonzero constant. We may start at a real point on the free end, using a small polydisk about it. There is one locally pluripolar set of parameters outside which continuation of a single total germ along any path implies continuation of the full family along the path, with jointly holomorphic dependence and simultaneous detection of branch agreements.

For real paths the charts in the proof of that lemma can use real rational centers, polydisks invariant by conjugation, and rational radii. This version suffices for all real paths by the same subarc argument, choosing rational centers near real transition points. Use only charts constructed from a real chain this way. On each we have the two holomorphic families
\[
       f(x,t)=U_A(x;d(t)),\qquad
       g(x,t)=\overline{f(\bar x,\bar t)}
\]
with continuation along the chain understood; on the full quadric \(d(t)=t\). On real points of the path and real parameters these are the total and its conjugate. Each chart is reached from the first through finitely many such charts. For every complex parameter neither spatial function is identically zero on a chart: otherwise it would vanish back to the real end, where a complex plane cannot be cancelled by a decaying outgoing wave. For a complex direction take a ray along which its modulus does not decay. Conjugation gives the corresponding assertion for \(g\). We also use ordinary overlapping spatial balls in the actual reference fluid, independently of the path lemma. They have joint holomorphy for the entire angular family by the physical layer formula and a countable cover by such balls with real centers suffices.

### No moving common hypersurface on an angular curve

We first prove the key assertion on a one-dimensional parameter, allowing **any** nonconstant meromorphic \(d(t)\) on a compact connected Riemann surface with values in \(\mathcal Q\) off its poles, and with those poles removed. It need not have a real arc for this argument. The two families are obtained by restricting the full pair on the end to \(d(t)\), then using a finite chain of common spatial charts. For a curve with real structure as above this is exactly the indicated conjugation, and later we will also restrict the full pair to complex affine lines on \(\mathcal Q\). In the latter case the second member means restriction of the reflected **full** family, without conjugating the parameter of the line itself.

There is no local common analytic hypersurface of \(f,g\) in a spatial chart times this parameter curve that projects onto a spatial open set. It suffices to exclude a patch which is a graph of the parameter over the spatial variables at an ordinary point. If a hypersurface projects dominantly it has such a point by the holomorphic rank theorem. We give the propagation and the obstruction on the free end separately.

On any connected spatial chart \(X\) times the parameter curve \(M\), let \(\mathcal H\) be the union of the codimension-one components of the simultaneous zero locus. This is a closed analytic hypersurface if nonempty, by the locally finite irreducible decomposition, and its germs are the common hypersurface germs. Choose a complex linear function \(l(d)\) which has a pole at each deleted point, by avoiding the finitely many leading-coefficient cancellations. Then \(l\) is proper to \(\mathbb C\) with finite fibers. Remove from \(X\) the zero sets of the finitely many \(f(\cdot,t)\) with \(l(d(t))=0\). The resulting \(X^*\) is open, dense and connected, as removal of proper complex analytic subsets does not disconnect a domain. There are no entire parameter fibers of \(\mathcal H\) over \(X^*\). On it put
\[
             u(x)=\sup_{(x,t)\in\mathcal H} -\log|l(d(t))| ,
                \qquad\sup\varnothing=-\infty .
\]
This function is plurisubharmonic or identically \(-\infty\). Properness of \(l\) and absence of zeros on the fibers ensure local upper bounds and upper semicontinuity, including at an empty fiber. At a finite maximum a local Weierstrass polynomial in the parameter gives finitely many moving roots. The maximum of the indicated pluriharmonic values over those roots satisfies the submean inequality on every small complex line disk through the base point. For example, take all roots coalescing at that maximizing point; their mean of log moduli is harmonic by the nonvanishing holomorphic product of their \(l\)-values. This gives the inequality for the supremum. At an empty fiber it is automatic.

Thus existence of a projected open set on one chart forces the same on any nonempty open subchart. Indeed \(u\) is then not identically minus infinity and cannot be minus infinity throughout any open set. A finite fiber point here means a point with finite \(l\), and its local Weierstrass roots project onto a neighborhood. Common hypersurface germs on chart overlaps are the same. Repeating, such a component would give an open projection in the free-end chart and then in every connected spatial chart reachable on the real free end, by the same argument. This does not track one particular root through its possible collisions.

For a real unit \(\omega\) and complex \(z\) near zero put \(x=\omega/z\), starting from positive real \(z\). On \(0<|z|<\epsilon\) the two families have the expressions
\[
 \begin{split}
    f(\omega/z,t)&=e^{ik d(t)\cdot\omega/z}
                     +z e^{ik/z} A_+(z,\omega,t),\\
    g(\omega/z,t)&=e^{-ik d(t)\cdot\omega/z}
                     +z e^{-ik/z} A_-(z,\omega,t),\\
    |A_\pm(z,\omega,t)|&\le C\exp(C |d(t)|).                         \tag{1}
 \end{split}
\]
Here the amplitudes are holomorphic through \(z=0\), locally also in the complex angular coordinate. This follows directly by the fixed-frequency combined layers in the appendix. The density bound follows from the bounded inverse and the complex incident trace on the compact wall. In the kernels take the distance to wall point \(y\) as \(z^{-1}(1-2z\omega\cdot y+z^2 y^2)^{1/2}\), using the root near one. Removing the indicated factors leaves uniformly bounded kernels and normal derivatives in the layer formula. The conjugate full family uses the opposite signs. No decay or growth bound in complex direction beyond (1) is required.

Take \(\omega\) outside the finite union of exceptional sets where the dot product with one of the leading pole vectors vanishes. There is a real open patch of such directions with uniform constants on a smaller patch. At any simultaneous zero as \(z\to0\), the product of the two plane-factor equations in (1) implies \(|d(t)|\to\infty\) uniformly, so \(t\) approaches the deleted set. Consequently
\[
 \begin{split}
     L&=(d(t)\cdot\omega-1)/z,\\
     |L|&\ge c |d(t)|/|z|,\qquad
     k|\Im L|\le \log(C |z|)+C|d(t)|,\qquad
     |\Re L|\ge c' |d(t)|/|z| .                                     \tag{2}
 \end{split}
\]
The middle inequality uses both signs of the equations \(e^{\pm ik L}=-z A_\pm\); the last follows on a sufficiently small disk. The pole estimate uses noncancellation of the leading term at every pole.

Now on this punctured disk times the angular parameter curve there can be **no** common one-dimensional analytic component. Otherwise take the union of such components and the fiber supremum
\[
                  v(z)=\sup -|\Re L|
\]
over that union, again \(-\infty\) on empty fibers. For small \(\epsilon\) no entire parameter fiber occurs, by the product equation at any fixed bounded parameter. At a maximum the sign of \(\Re L\) is locally fixed, so the term being maximized is harmonic on holomorphic roots. At the poles (2) sends it to minus infinity locally uniformly in the base. The same Weierstrass argument using the mean of the signed real parts shows \(v\) is subharmonic and upper semicontinuous with these conventions. But
\[
                              v(z)\le -c''/|z| .
\]
A subharmonic function on the punctured disk with this bound is identically minus infinity: on \(\delta<|z|<r<\epsilon\) dominate it by the harmonic radial function with boundary values \(-c''/\delta\) at \(\delta\) and zero at \(r\), and send \(\delta\downarrow0\) keeping the test point fixed. This contradiction proves the assertion about common curves.

If a common hypersurface from the spatial product reached any simultaneous zero on a real ray in this patch sufficiently far out, its restriction with \(\omega\) fixed to the two variables \(z,t\) would supply a common curve germ. Indeed a local defining equation of that hypersurface either restricts to a nonunit vanishing at the point or vanishes identically, the latter impossible by (1) and identity on the connected product. In the former case its local curve germ belongs to the codimension-one part of the global simultaneous zero locus of (1). Hence the common hypersurface locus misses an open set of **real** free-end points for all parameters. This contradicts the projection propagation, since the function \(u\) on a complex chart about this real open set cannot equal \(-\infty\) throughout a real open subset unless identically so. For this last fact use the totally real slice argument of the appendix, also for avoiding the finitely many deleted spatial zero sets. This proves the key assertion.

### Stationarity on common charts

On a one-dimensional parameter curve every common hypersurface near any point must now be spatial, independent of parameter locally. Indeed at an ordinary point where a reduced local defining function has nonzero parameter derivative, it would be a parameter graph as just excluded. If the parameter tangent is everywhere tangent to the hypersurface on the regular locus, its local flow preserves it there. Thus an ordinary patch is a product. By identity the two families vanish at each spatial point of that patch for every parameter in the connected parameter space, and by analytic continuation on the irreducible component this holds throughout the component locally. One may apply this to each irreducible germ separately.

For the full quadric the conclusion is identical. A nonzero derivative of a reduced defining function in the parameter tangent space at an ordinary point is nonzero on at least one of the two affine ruling directions of \(\mathcal Q\) through that point. These are the two null lines in the nondegenerate two-dimensional complex tangent plane, and they span it. Restricting to that affine line, which is parametrized by \(d_0+t m\) on the once-punctured sphere, gives a forbidden graph. Otherwise all parameter tangent fields preserve the sheet and the same product argument applies.

Exclude, on a given spatial chart, a countable union of proper analytic zero sets **in local parameter coordinates** as follows. At a simultaneous real zero where not every parameter gives zero at that spatial point, the two functions have no common hypersurface germ in the joint variables by the preceding conclusion. Each spatial function for that parameter is nontrivial. Choose a real spatial axis along which the two spatial germs both have finite order, and prepare in that coordinate by Weierstrass in a product neighborhood. The two monic polynomials have a resultant in the two remaining complex spatial variables and the parameters which is not identically zero. Otherwise they have a common factor over the fraction field of the convergent power series ring in the base variables and hence, by monicity and factoriality, a common hypersurface germ. In the neighborhood exclude the parameter zero set of one nonzero coefficient of the resultant as a series in the two remaining spatial coordinates. For other parameters the prepared polynomials cannot vanish together on any open real smooth surface patch in the neighborhood. Indeed projection to the two real coordinates has finite fibers there, so has a rank-two point on any such patch by the constant rank theorem at a point of maximal rank. The resultant would vanish on an open real set, hence identically for that parameter. Use a countable subcover of the indicated nonuniversal points. The neighborhoods and excluded sets can be chosen on complex coordinate charts, with the real structures respected. Proper analytic zero sets in local parameter charts are locally pluripolar; the countable collection can also be included in a locally pluripolar set across chart edges by the local-to-global pluripolarity theorem of Josefson in coordinate balls (or first restrict to countably many relatively compact subcharts). On a parameter curve the exclusions here are countable.

Thus outside the indicated exceptions, on any open real zero surface in that chart the total vanishes for **every** parameter at all points. Apply this to countably many actual-fluid charts for the intermediate assertion, and to all the real common continuation charts described earlier. This last assertion combined with the path lemma uses just one locally pluripolar exclusion independent of any prospective rival. The stationary statement does not require that the wall generating a patch be analytic.

### Comparing two different rivals of the same reference at different good directions

Call a real parameter good if outside the path and stationarity exclusions. Consider the collection of **all** original solids \(B_i\) realizing the column of \(A\) at at least one good parameter \(t_i\), with its direction \(d_i\). Different \(i\) may have different chosen directions. Include \(A\) itself. The free-end point can always be taken sufficiently far out for comparing any two given candidates: from the original base point first follow the same real path in the reference end to that point. Equality there with the corresponding physical germ of \(B_i\) is guaranteed by Rellich. For each \(i\), the entire chosen family of \(A\) continues as a single-valued family in \(G_i=G_{B_i}\), by the path lemma since the tested \(t_i\) does. At \(t_i\) it equals \(U_{B_i}(\cdot;d_i)\). No claim of a simultaneous Dirichlet trace on \(B_i\) has been made.

For \(i,j\) let \(E\) be the unbounded component of \(G_i\cap G_j\). On \(E\) the continued families agree from the end. At any \(x\in G_i\cap\partial E\), the smooth wall of \(B_j\) has a full local patch there in \(G_i\); its fluid side locally lies in \(E\) since that side is connected and meets \(E\). On this patch the \(G_i\) continuation at parameter \(t_j\) vanishes, by the true \(B_j\) trace approached through \(E\). It is a real open zero patch on a common continuation chart obtained via a path in \(G_i\). The stationarity result at \(t_j\) now makes it zero also for \(t_i\). In particular
\[
                    U_{B_i}(\cdot;d_i)=0\quad
                                \text{throughout }G_i\cap\partial E.    \tag{3}
\]
We use this on both sides, without ever identifying branches in hidden components. The transfer in (3) is local to the exposed portion in the other fluid. The fields of \(B_i,B_j\) at an arbitrary new direction need not agree.

Let \(W_i=G_i\setminus\bar E\). This is bounded. On any nonempty component \(W\) the restriction of \(U_{B_i}(\cdot;d_i)\) is a nonzero Dirichlet eigenfunction at \(k^2\). Indeed the boundary inside the fluid lies in \(\partial E\), with zero trace by (3), and on the own wall the trace is zero by its physical condition. Smoothness up to the own wall gives bounded function and gradient on the bounded region. The restriction is in \(H^1_0(W)\) even on an irregular component: cut off at small modulus by a Lipschitz cutoff zero below \(\epsilon\) and one above \(2\epsilon\), with derivative bounded by \(2/\epsilon\). The resulting fields are compactly supported in \(W\) and converge in \(H^1\) by dominated convergence and vanishing of the gradient almost everywhere on the zero set. Nontriviality follows by interior continuation in \(G_i\) to the incident plane at infinity. By the Euclidean Sobolev inequality applied to zero extension and the energy identity, every such \(W\) has volume at least \(c k^{-3}>0\) with an absolute constant.

There can only be countably many distinct \(B_i\). Here are details that exclude a thin but separating barrier from the compactness argument. In the space of pairs of compact sets \((\bar B_i,\partial B_i)\) with the product Hausdorff metric, any given pair in our collection is isolated. If others converge to it, choose a sufficiently small fixed outer tubular enlargement of its material. The exterior of the enlarged solid is connected by smooth collar isotopy, and lies in \(E\) for the comparison with each sufficiently late term. Moreover every compact subset of the original open material lies inside the later open materials eventually. Indeed the boundary convergence leaves uniformly positive clearance on the compact set, and convergence of the closed materials prevents any point of it being outside with such clearance. Thus the two omitted regions in this comparison are eventually both contained in a collar of arbitrarily small fixed volume. If the bodies differ, at least one omitted region is nonempty: one open material protrudes beyond the other's closure by regular openness of smooth one-sided solids, and this protrusion is disjoint from \(\bar E\). This contradicts the volume bound. The space of compact pairs is separable and second countable by approximation with finite rational sets, giving countability of its isolated subfamily.

Finally for a fixed \(B\ne A\) only finitely many real unit directions can match. Choose a nonempty omitted component for this fixed pair. At every matching direction the true total of the indicated side is a Dirichlet mode there by the same zero trace argument, now simply by equality on the unbounded joint exterior. These modes are complex linearly independent for distinct directions in every finite selection. A dependence would continue in the connected own exterior to infinity, where a finite sum of distinct incident planes would decay. Averaging its squared modulus on expanding spheres gives the sum of squared coefficients in the limit, impossible for a nonzero combination. The Dirichlet eigenspace is finite dimensional by zero extension into a bounded ball and compact Sobolev embedding. Thus among good parameters the directions allowing *any* different rival form only a countable set. Adding this to the exception proves the theorem. All families used in the proof range over possible single measurements; identification at one good direction assumes no other measured inputs.

### Appended analytic continuation lemma and physical family



# One plane tests all spatial continuation paths and branch coincidences of a fixed smooth scatterer outside a pluripolar set

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any such reference \(A\) without an analyticity or genericity condition on its shape. Only the measurement for a single plane is given. We make a statement about which paths and branches this datum detects, not about the numerical values for other illuminations.

Use one of the following sets of parameters:
* all positive frequencies and real unit directions;
* all directions at **any one prescribed** \(k>0\);
* all positive frequencies for **any one prescribed** \(d\).

For each choice there is an exceptional set \(P_A\), locally pluripolar in its own complexified parameters. It has real parameter measure zero. For the last choice it is polar in frequency. The set may depend on the choice. Fix any experiment outside that exceptional set.

1. Consider the analytic total-field germ at a fixed real point on the free end, determined by the single full complex column and the given plane. Along **every** spatial path from there in \(\mathbb C^3\) on which this germ continues, the germs for **all** the parameters in the chosen set continue. For any two such paths with the same endpoint, equality of the two resulting germs for the one experiment implies equality for every parameter. Both assertions are equivalences if stated as a test against the entire family, since the experiment belongs to it. They include arbitrary real paths, paths through zeros and all sheets reachable from the specified germ. On each lifted chart there is joint holomorphic dependence, with continuation to all complexified parameters after multiplication by one scalar entire pole-clearing factor in frequency. This factor can be chosen nonzero on the entire real frequency axis. No finite complexity or prescribed list of paths is required.
2. For either choice allowing variation of direction, the conclusions include incident angular distributions of every finite order at each available positive frequency. For the full parameter choice they include **all exterior harmonic Dirichlet responses to harmonic polynomial incidence** at frequency zero, using decaying scattered solutions. The fixed-direction varying-frequency choice also includes the capacitary experiment with incident constant one at zero. Coincidence of branches always refers to the corresponding family member on the two paths.
3. In particular if any original \(B\) matches this one column, the entire indicated family for \(A\) admits single-valued continuation from the free end throughout \(G_B\). In any hidden common-fluid chamber, agreement of the physical fields of this experiment is equivalent to agreement throughout that chamber of the two continuations of every family member of \(A\), one via \(G_A\), one via \(G_B\). There is **no** assertion of a zero trace of the other family members on \(B\).
4. Simultaneously at all real centers, the smallest exterior-ball continuation radii read from this one column equal the suprema of those radii for the family, allowing the auxiliary incidences of item 2 in the suprema. In particular the profile of radii for a fixed solid is the same outside a locally pluripolar exception in the chosen parameters. Likewise, for every connected real open set containing the end, single-valued continuation from infinity for this one experiment is equivalent to single-valued continuation for the whole family there.

This is conditional on the stated parameter exclusion, which is not imposed in the original CB problem. The result does not prove that one of the two obstacles in a hypothetical collision can be treated as generic at the prescribed experiment.

## Proof

### A continuation lemma for holomorphic families

Let \(M\) be a connected second countable complex manifold on which every bounded-above plurisubharmonic function is constant (allow also the identically minus infinity function). Consider a scalar function jointly holomorphic on \(M\times V\), with \(V\) a connected spatial neighborhood in complex Euclidean space, with a fixed spatial base point. We show that outside one locally pluripolar set of parameters, the corresponding spatial germ tests all continuable paths and all germ coincidences for the entire family.

First work at a point \(z_0\) of any already constructed common spatial chart, with a polydisk of fixed radius \(r_0>0\) there for **all** parameters and joint holomorphy. Take the homogeneous Taylor polynomials \(P_j(\lambda,h)\) of degree \(j\) in \(h=z-z_0\), with parameter \(\lambda\in M\). Put
\[
         u_j(\lambda)=j^{-1}\log\max_{\|h\|_\infty\le1}
                              |P_j(\lambda,h)|,\qquad j\ge1 ,
\]
with \(\log 0=-\infty\). These are plurisubharmonic by the submean inequality for a maximizing vector and upper semicontinuity. Cauchy estimates on compact parameter neighborhoods give local uniform upper bounds and
\[
             \limsup_j u_j \ \le\ -\log r_0
\]
locally in the sense of upper regularization of the limiting tails. Indeed for every smaller radius \(r\) one has \(u_j\le-\log r+(\log C)/j\) on each compact neighborhood by one-variable Cauchy along \(h\).

Let \(w_N=(\sup_{j\ge N}u_j)^*\) be the upper semicontinuous regularization. By the plurisubharmonic envelope theorem and the Bedford–Taylor theorem that negligible sets are pluripolar (e.g. Błocki, Theorem 3.1.2, https://academicweb.nd.edu/~jdiller/teaching/archive/spring11_80380/blocki1.pdf ), \(w_N\) is plurisubharmonic and equals the unregularized supremum off a locally pluripolar set. An identically minus infinity tail is harmless. These are local statements on coordinate balls, and we use the usual countable-union property of locally pluripolar sets there. The decreasing limit is plurisubharmonic or identically minus infinity and bounded above by \(-\log r_0\), so is a constant \(w\) on \(M\). Thus everywhere
\[
                       \limsup_j u_j\le w ,
\]
with equality off one locally pluripolar set. For every \(b>w\) and compact parameter set, all tails are eventually bounded by \(b\) there, by compactness and the decreasing upper semicontinuous \(w_N\). This also works for every finite \(b\) when \(w=-\infty\). Consequently the series converges normally jointly on \(M\) times the open polydisk of radius \(R=\exp(-w)\), possibly infinite, on all compact subsets. Off the exception this is the exact polydisk Taylor radius. Indeed any holomorphic extension to a larger concentric polydisk would contradict the Taylor growth formula by Cauchy's estimate. In particular the disk for all parameters extends as far as the disk for one parameter off the exception.

Now choose the initial common polydisk about the base point small enough to lie in \(V\). At every point with rational real and imaginary coordinates in that disk apply the preceding step. Make a new chart for each rational radius less than its common Taylor radius, keeping the history of the chart even when two polydisks intersect. Repeat over all finite generations. This is a countable collection with a countable union of exceptions. For every pair of charts with nonempty intersection, either the jointly holomorphic functions agree on the intersection for all parameters, or the set of parameters at which their spatial functions agree on it is contained in a proper analytic zero set. Indeed choose a fixed point of the intersection at which the difference is not identically zero in the parameter. Exclude those zero sets too. Polydisk intersections are connected, so agreement of spatial germs anywhere in one suffices.

This construction sees every path of the one tested member outside the resulting exception. For details, a continuation along a compact path interval is represented by successive spatial functions on finitely many open neighborhoods of successive subarcs, agreeing near their successive transition points. Subdivide further so that each subarc has diameter much smaller than its distance to the complement of its representing neighborhood, which is possible by compactness and uniform continuity. Starting with the initial chart, take a rational center in it arbitrarily near the initial path point in the overlap of agreement. The tested member has its Taylor disk there at least up to the distance to the complement of the next representing neighborhood. Hence a rational radius large enough to contain the subarc with margin, and small enough to stay in that neighborhood, occurs in the next generation. The chart agrees with the tested function along that subarc by Taylor identity. At its endpoint repeat using a nearby rational center in the overlap of agreement. This yields a simultaneous continuation through the final point. The same procedure for a second path uses the comparison of endpoint charts already made, and detects germ equality. This proves the lemma. All arguments concern spatial analytic elements, without global single-valued assumptions.

### An entire parameter space for the physical germ

Use \(M=\mathbb C\times\mathcal Q\), \(\mathcal Q=\{d\in\mathbb C^3:d\cdot d=1\}\), or \(\mathcal Q\) or \(\mathbb C\) for the two restricted choices. These have the Liouville property of the lemma. On each complex frequency line this follows by the subharmonic Liouville theorem. On the smooth connected affine quadric use the complex rotation flows \(d\mapsto\exp(tS)d\) for arbitrary complex skew-symmetric matrices \(S\), entire in \(t\in\mathbb C\). A bounded-above plurisubharmonic function is constant along each flow. The tangent vectors span since for \(b\cdot d=0\) one can use \(S=b d^t-d b^t\). The flow orbits are therefore open and the quadric is connected, so constancy follows.

We give details of the fixed spatial neighborhood for these unbounded parameter spaces. On the true wall use the outgoing kernel \(\Phi_k(x,y)=e^{ik|x-y|}/(4\pi|x-y|)\), with the Laplace kernel at zero, and take the combined double layer minus \(i\) times the single layer, using the normal into the fluid. The exterior trace is \(\tfrac12 I+K_k-i S_k\) in the usual double and single layer notation. On a smooth compact surface the last two terms are compact on continuous densities and depend holomorphically in operator norm on all complex \(k\). For instance off the diagonal this is immediate, and both kernels are bounded on compact frequency sets by \(C/|x-y|\) on the surface, using the quadratic vanishing of the normal chord for the double layer. Uniform smallness of the deleted diagonal part gives the assertions by approximation. We use the classical smooth-surface layer jump formulas and elliptic regularity for the Dirichlet problem. For the homogeneous integral equation the density is smooth by the order-minus-one smoothing of the two surface operators on a smooth surface, or by the standard weakly singular layer bootstrap. At real nonzero \(k\) the zero exterior trace gives a zero exterior field by uniqueness, with incoming uniqueness at negative \(k\), and at zero use decay and harmonic uniqueness. The interior trace is then minus the density and the interior normal derivative is \(i\) times that trace by the jump formulas. The imaginary part of Green's identity gives zero interior trace, so the density vanishes. The Fredholm alternative gives invertibility at every real \(k\), including zero.

By analytic Fredholm theory the inverse is meromorphic in the whole frequency plane with poles in a discrete set, of finite order at each pole. Choose an entire multiplier \(h(k)\) by the Weierstrass product theorem with zeros precisely there, of sufficient orders. It is nonzero on the real axis. The boundary data \(-e^{ikd\cdot y}\) are jointly holomorphic with values in continuous functions on the wall. Thus the densities multiplied by \(h(k)\) are jointly holomorphic on all \(M\). Near any fixed real free-end point, the complex distance roots to the whole wall have single-valued determinations positive on the real part of a sufficiently small common polydisk. The integral, plus the multiplied incident term, gives the required joint holomorphic function there. This works without any bound on the growth of the inverse as \(k\) tends to complex infinity. The physical parameter spaces are maximally totally real analytic submanifolds of these complex parameter spaces. Locally pluripolar sets meet them in measure zero. One can see this by straightening such a submanifold by holomorphic coordinates, then using one-variable polarity on real intervals and induction by slices: if a plurisubharmonic function is \(-\infty\) on a set of positive real measure, a positive measure of real base slices have positive length, hence are identically \(-\infty\) in the last complex variable; then for each fixed last complex coordinate apply induction. Use a countable local cover.

Apply the lemma and divide by \(h(k)\) at the real parameters. This proves item 1. In fact the multiplied family on the continued charts still satisfies the corresponding Helmholtz equation by analytic identity. Adding or subtracting an entire incident field does not affect paths or agreement of branches of any particular member.

### Auxiliary solutions and competitors

A distribution on the compact real sphere may act on the holomorphic family in direction on every common chart at any available real frequency, by derivative estimates on compact sets. The resulting continuations agree on all required overlaps and start as the true linear scattering response by the integral equation. For the full parameter choice let \(Y_m\) be any spherical harmonic of degree \(m\). Integrate the incidence with density \(Y_m(d)\) and take the coefficient of \(k^m\) at zero. This gives a nonzero constant multiple of the solid harmonic \(|x|^mY_m(\hat x)\) for \(Y_m\ne0\), by the spherical plane expansion or the harmonic addition formula. All lower coefficients vanish by orthogonality. The density of this integrated scattering solution likewise vanishes through degree \(m-1\) since the inverse is holomorphic at zero. Thus its coefficient of degree \(m\) is precisely the decaying Laplace scattered solution for that harmonic polynomial incidence, with the same constant multiple, directly by the zero-frequency layer formula. These coefficients exist on every continued chart by joint holomorphy and \(h(0)\ne0\). Harmonic polynomials are sums of such solid harmonics. For a fixed direction evaluation at zero directly gives the constant incidence. This proves item 2.

If \(B\) gives the tested column, the germ continues single-valuedly through \(G_B\) by Rellich and the true solution there. Every path in that connected open set from the free end has a spatial analytic continuation by interior analyticity. If needed, move the base point to a larger real radius along the fixed free end of \(A\), beyond both bodies, using that same initial path in all comparisons. The lemma gives the continuation of the entire family on \(G_B\) and path independence, since the tested germ has both properties. In any component of \(G_A\cap G_B\) compare paths through the two exteriors to an interior point. Apply the coincidence statement and unique continuation on that component. There is no use of connectivity of the common fluid. The same reasoning applies to every connected open set containing the end, including each strict exterior of a closed ball, even if chosen after the experiment. The infimum of the radii of these exteriors agrees with the supremum of the family infima: first the tested member belongs to the family, and every radius strictly larger than its infimum works simultaneously by restriction and the lemma. This proves items 3 and 4.



## Appendix II. Uniform finite tests for bounded nonzero components

# One compact subanalytic exceptional set without semialgebraic arcs, for all exterior rooms of a fixed reference

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Let \(A\) be **any fixed original smooth reference**, \(0<k_-\le k_+<\infty\), and write \(p=kd\) for the physical wavevector. In this closed band there is a compact globally subanalytic subset \(S\) of wavevector space with **no nonconstant semialgebraic arc** such that for every \(p\notin S\) in the band:

1. The nonzero set of the physical total \(U_A(p)\) in the entire own fluid \(G_A\) is connected.
2. Every different original competitor with the same one-plane column must have its closure strictly inside \(A\). The full wall of \(A\) must then be real analytic. In particular if \(A\) has even one nonanalytic wall germ this is identification against **all** original competitors.

The **same** \(S\) works for all curves and all possible competitors. In particular there is one finite upper bound depending only on \(A\) and the band for the number of exceptional wavevectors on **any** affine line. Similar bounds hold for circles and for any fixed semialgebraic family of semialgebraic sets of dimension at most one, with the additional dependence on the family. There is no degree restriction in the assertion that \(S\) contains no semialgebraic arc. Another consequence is \(O_{A,k_\pm,\epsilon}(H^\epsilon)\) rational wavevectors of naive height at most \(H\) in \(S\), for each \(\epsilon>0\), with height the largest absolute numerator or positive denominator of the reduced coordinates.

The set can be defined by connectivity tests on a finite union of open boxes compactly contained after closure in \(G_A\), using finitely many fixed starting points and one exterior endpoint. There is no a priori regularity or position condition on any competitor. The conclusion does not exclude a prescribed exception or resolve the case of arbitrary interior rivals of an analytic reference.

## Proof

### A finite list of starting points

Write \(P=\{p:k_-\le |p|\le k_+\}\). All fields for \(p\in P\) are nonzero outside one ball by the uniform \(O(1/r)\) outgoing bound on this compact parameter set. This follows directly from the physical layers below. Fix a point \(x_0\) strictly beyond this ball. Every other component \(V\) of \(\{U_A(p)\ne0\}\) in \(G_A\) is bounded within this ball and has volume at least a common constant \(v>0\). Indeed its field has zero trace at all frontier points, using the physical trace on the own wall, so the small-modulus cutoff and zero-extension Sobolev argument of the appendix applies at \(k\le k_+\).

Choose a compact subset of the fluid in this ball leaving fluid volume less than \(v/4\) uncovered, allowing a slight increase of ball size. On this compact set there is \(\eta>0\) such that the volume of \(\{|U_A(p)|<2\eta\}\) is less than \(v/4\) for all \(p\in P\). Otherwise a convergent parameter sequence would give a limiting analytic field with a positive-volume zero set by uniform convergence, impossible by connectedness, analytic identity and the plane at infinity. Thus each bounded component contains a point of this compact fluid core with field modulus at least \(2\eta\). Uniform continuity on a slightly larger compact core allows us to choose finitely many fixed fluid points \(x_1,\ldots,x_l\) such that each such component contains some \(x_i\) with modulus at least \(\eta\): take a fine net and keep the short segment to the point above inside the core enlargement with modulus at least \(\eta\).

Exhaust \(G_A\) by increasing bounded open sets \(D_j\), each a finite union of open boxes with closure in \(G_A\), containing all the fixed points. For instance enumerate rational boxes compactly inside and start with sufficiently many. Let \(S_j\) be the subset of \(P\) for which for some \(i\ge1\)
\[
 |U_A(p,x_i)|\ge\eta,\qquad
  x_i,\ x_0\ \text{are in distinct components of }\
                  D_j\cap\{U_A(p)\ne0\}.                             \tag{W1}
\]
These sets contain all parameters with a bounded nonzero component. Each \(S_j\) is compact by persistence of a compact nonzero path in \(D_j\) under small parameter perturbations. Each is globally subanalytic. Indeed the field on the indicated compact boxes is jointly real analytic in \(p,x\) in a neighborhood, by the physical layer formula with the positive square root. Use finite charts and restriction to boxes inside the analytic domains. Fiber connectivity is definable in the o-minimal structure of restricted analytic functions. For example, take a cylindrical cell decomposition with parameters first compatible with the family. Each fiber cell is connected, and incidence of any cell with the relative closure of another in the fiber is definable by quantifiers over real coordinates. Connectivity in the finite undirected graph of those incidences is equivalent to component membership, since each incidence joins connected sets and subunions with no incidences between them are relatively closed and open. See Coste, *An Introduction to O-minimal Geometry*, Theorems 3.9 and 3.12, https://arxiv.org/pdf/2611.32426 . On the open fibers here connectedness and path connectedness agree.

### A common zero set cannot block a path for a continuum of complex experiments

Fix any \(p_*\in P\). Take a small closed complex ball around \(p_*\) with a larger open ball on which \(\lambda(p)=(p\cdot p)^{1/2}\) is holomorphic on the physical branch and the true exterior problem admits its holomorphic family without poles. This follows from the regularity of the solution operators at positive frequency. In particular for compact real fluid sets we have joint continuous dependence and analytic fields. Each incident exponential is \(e^{ip\cdot x}\), and the real Dirichlet wall remains the fixed physical one.

For **every** nontrivial compact connected subset \(K\) of this ball containing \(p_*\),
\[
                G_A\setminus Z_K\text{ is connected},\qquad
         Z_K=\{x\in G_A: U_A(p,x)=0\ \text{for all }p\in K\}.        \tag{W2}
\]
The complement already contains the whole end by \(p_*\). Any additional component would be a bounded open set \(V\). Every one of the fields for \(p\in K\) would be a nonzero Dirichlet mode there, by the same small-modulus cutoff using analytic interior and smooth wall regularity. None vanishes identically: this would force the incident plane to be the negative of a radiating layer throughout the physical exterior by unique continuation. The end expression (V1) below, at complex frequency as well, makes this impossible. In particular \(\lambda(p)^2\) would have to be real and in the discrete Dirichlet spectrum of \(V\) for all \(p\), hence constant and equal to \(|p_*|^2\) by connectedness. The frequency then stays real and positive.

There are infinitely many distinct \(p\) in \(K\). Their restrictions as total fields to \(V\) are linearly independent for every finite selection. Indeed a dependence extends throughout the exterior. With the frequency now real it gives a finite sum of distinct complex plane waves decaying as \(O(1/r)\). On a real ray with generic unit direction \(e\), all the numbers \(p\cdot e\) are distinct. If any nonzero term has nonzero imaginary wavevector, choose the ray also making at least one such term grow exponentially. Otherwise take a generic ray. Divide by the greatest exponential growth factor on that ray, including the case of zero growth for real waves. The remaining leading finite trigonometric sum would tend to zero, contradicting its positive mean square. Thus one fixed Dirichlet eigenspace would be infinite dimensional, impossible by compact embedding on a bounded open set. This proves (W2).

### No semialgebraic arc survives a sufficiently large finite test

Suppose each \(S_j\) contains a nonconstant semialgebraic arc. Since (W1) is a finite union of closed conditions labeled by the starting points, we can restrict to subarcs with fixed \(i\) and pass to a subsequence with that same \(i\). Restrict further to a regular real algebraic curve parametrization of a subarc. Here one uses only the elementary semialgebraic arc property. On a smaller interval one coordinate is a parameter and the other coordinates are analytic semialgebraic functions of it. Each satisfies a polynomial relation, as is also seen by writing its graph by sign conditions and using its empty interior in the plane. Removing finitely many discriminant points makes the branches regular. Adjoin \(\lambda=\sqrt{p\cdot p}\) on the physical branch and take the connected complex projective normalization of that curve. The resulting family is one treated by the appended algebraic-parameter theorem.

Choose interior parameters \(p_j\) on these subarcs with \(p_j\to p_*\in P\) after passage to a subsequence. Use the fixed complex ball of (W2). In the normalization of each curve follow a continuous path from the chosen real point until its wavevector first reaches the boundary sphere of this ball. Such a path exists since the nonconstant meromorphic wavevector has a pole somewhere on the compactification. One can approach that point avoiding the finite deleted set. Along the initial path the lifted frequency must coincide with the fixed holomorphic branch of the ball by continuity. The compact images \(K_j\) of the initial paths have a Hausdorff convergent subsequence in the closed ball. Their limit \(K\) contains \(p_*\), is connected and meets the sphere. Thus it is nontrivial, even if all the original real subarcs were rapidly shrinking and their algebraic degrees unbounded.

Both \(x_i,x_0\) lie off \(Z_K\) by the lower bounds at \(p_*\). By (W2) join them by a path in \(G_A\setminus Z_K\). A connected open neighborhood \(O\) of this compact path can be chosen as a finite union of balls with closure in that complement. For large \(j\), \(\bar O\subset D_j\), and no point of \(\bar O\) is a universal zero for the complex parameter family of the \(j\)-th curve. Indeed \(\max_{p\in K}|U_A(p,x)|\) has positive minimum on \(\bar O\), and these maxima for \(K_j\) converge uniformly there by continuity and Hausdorff convergence. The pole-clearing multipliers used below do not affect this argument: one may take the complex ball so small they are nonzero there.

The stationary-patch conclusion of the appended theorem in the **actual fluid** says that outside a countable set of parameters of this individual curve every real open smooth zero surface is universal on its complex family. Hence for a physical parameter on our \(j\)-th subarc outside that countable set the zero locus in \(O\) has real dimension at most one. Indeed it is a real analytic set, has empty interior, and a two-dimensional stratum would give such a surface. It cannot disconnect \(O\). For an elementary verification use finitely many overlapping open balls along the path. From each fixed point off the zeros in one ball the union of rays through the zero set in that ball has three-dimensional measure zero by countable smooth stratification of dimension at most one and the extra ray parameter. Join any two nonzero points by two segments through a point off both exceptional families. Nonzero points are available in all needed overlaps. We obtain a nonzero path in \(D_j\) for this physical parameter, contrary to (W1) on the whole subarc. This proves the assertion with \(S=S_j\) for some finite \(j\).

### Returning to the original walls

If a rival \(B\) has an open material point outside \(\bar A\), take the unbounded common exterior \(E\). Then \(G_A\setminus\bar E\) contains an open set and the physical \(U_A(p)\) is zero on \(G_A\cap\partial E\) by the true trace on \(B\), Rellich and unique continuation from infinity. A nonzero point in that open set cannot be joined through the nonzero set to infinity. Hence \(p\in S\). Otherwise \(B\subset A\) by regular openness. Contact of the walls would force equality by the appended exposed-contact proof, since the exterior of \(A\) is connected, on the exterior side of both walls at contact, and their outward normals agree there.

In case \(\bar B\subset A\) the physical field of \(B\) is analytic through every point of \(\partial A\), with zero values there. We recall a direct argument for full analyticity of that smooth wall, including critical zeros. At any such point choose a nontrivial real quadrature of this analytic field. Choose a real vertical direction transverse to the wall and nonzero for the leading homogeneous polynomial. By Weierstrass preparation a monic polynomial in the last coordinate with real analytic coefficients in the two horizontal coordinates vanishes at the smooth graph \(\phi\) of the wall. The graph is analytic. In detail, on every straight line through the horizontal origin the Taylor series of the smooth root converges and represents it on a small interval by the one-variable Puiseux expansions of this monic equation. On each half-interval the finitely many distinct roots separate near zero after removal of repetitions, so a continuous choice uses a single branch, and smoothness removes nonintegral powers and matches the two Taylor series.

For completeness, let \(P_n\) be the homogeneous real Taylor polynomials of degree \(n\) of \(\phi\) at the origin, meaning the individual terms. The closed sets of real slopes \(t\in[-1,1]\) where \(|P_n(1,t)|\le M^{n+1}\) for every \(n\), for positive integral \(M\), cover the interval. Baire gives this bound on one interval of positive length. Interpolating the polynomials at \(n+1\) equally spaced points in that interval of length \(a\) gives exponential bounds on all coefficients: denominators have magnitude \((a/n)^n j!(n-j)!\), numerator coefficient sums are at most \(2^n\), and \(n^n/n!\le e^n\). Hence the two-variable series converges near zero to an analytic function. At every nearby base point obtained along such a line in **any** direction this series agrees with the graph, since the smooth root is locally analytic along the entire line segment by the same one-variable argument at each point, and agrees first near zero. The one-variable identity theorem now applies on the segment. This proves real analyticity without a regular-pressure assumption.

Finally the intersection of \(S\) with a fixed semialgebraic curve is definable, and an infinite such intersection would contain an open subarc of a regular semialgebraic branch by one-dimensional cell decomposition. In definable families the finite cardinalities are uniformly bounded by the uniform component theorem cited above. For the rational count apply the Pila–Wilkie counting theorem, *The rational points of a definable set*, https://ora.ox.ac.uk/ark%3A/29072/ora_e1acaa576cc0442eb7d5d27eda0bcf09 . The algebraic part is empty since every connected positive-dimensional semialgebraic set contains a nonconstant semialgebraic arc.

### Included proofs

We include the exposed-contact proof followed by the joint algebraic-parameter proof with its analytic dependencies. Of the latter, only stationarity for the true reference fluid and the fixed-operator analytic and end formulas are needed, with no hypothesis about a hidden common chamber.



# Complete carrying exposed-contact dependency

The following exact selected statement and full proof text are carried here, not an old verdict. Only assertions 1--3 are used. Historical new-content prose in the exact proof excerpt refers to its original phase.

# Exposed component rigidity for the original physical pair

Fix k>0 and d in S^2. For j=1,2 let D_j be any bounded open one-sided C-infinity obstacle in R^3 with connected exterior G_j=R^3\closure(D_j). No connectedness of the obstacle or its boundary is required. Let U_j=exp(ik x dot d)+u_j^s be its sound-soft total field: (Delta+k^2)U_j=0 in G_j, U_j=0 on ALL of Gamma_j=boundary(D_j), and u_j^s is outgoing. Suppose their FULL COMPLEX far fields agree for this same coefficient-one incident plane. Write E for the unbounded connected component of G_1 intersect G_2, and n_j for the outward normal of D_j.

Define C to be the set of q in Gamma_1 intersect Gamma_2 with a neighborhood in which the two boundaries coincide, their obstacle sides coincide, and their common exterior half-neighborhood belongs to E. Define T to be the set of q in Gamma_1 intersect Gamma_2 intersect boundary(E) where n_1(q) and n_2(q) are not parallel. Then:

1. Gamma_1 intersect Gamma_2 intersect boundary(E) is the disjoint union C union T. At an exposed contact with n_1=n_2 the boundaries coincide locally as in C. An exposed contact with n_1=-n_2 is impossible.
2. C is a finite union of entire connected components of EACH Gamma_j, with the same outward orientations. In particular any common relatively open boundary patch incident to E propagates to complete shared boundary components.
3. T is a compact smooth one-dimensional embedded manifold without boundary, thus a finite disjoint union of embedded circles (possibly empty). On each connected circle the angle arccos(n_1 dot n_2) is a constant in pi times Q intersect (0,pi).

# Complete proof closure for exposed component rigidity

## Hypotheses, definitions, and dependency boundary

The physical hypotheses and definitions are exactly those in the final statement below. A one-sided smooth obstacle has locally one interior half-chart and one exterior half-chart. Such an open set is regular open. Its compact boundary is a smooth embedded surface with finitely many connected components. Indeed the components of a manifold are open, and compactness gives a finite subcover of the cover by its components. Empty obstacles cause no difficulty in the assertions about intersections.

The only historical carrying argument imported is the FULL qualitative finite-boundary-order lemma immediately below, extracted verbatim from phase009 N.md Lemma1. Its self-contained proof, including the signed boundary frequency term, is part of this submitted proof; its historical verifier is not a premise. The no-cone argument from author-only phase014 TAN is proved again in the exact scope needed. The new content is its two-member application, global exposed-set decomposition, and physical replacement exclusion. Phase009's three-member geometry/fiber result and phase015's spectral or zero-free reference criterion are NOT dependencies.

We use the following elementary PDE facts in their exact usual constant-coefficient scopes. A physical exterior Dirichlet solution with smooth wall and smooth trace is smooth up to that wall locally. This follows by flattening a smooth boundary chart, tangential difference quotients for the uniformly elliptic equation with smooth coefficients and zero trace, solving for the second normal derivative, and iterating; Sobolev embedding after iteration gives all derivatives. All arguments below concern such local smooth functions and never demand analytic boundary. In the interior a Helmholtz solution is real analytic and has unique continuation on a connected domain: its harmonic lift exp(kt)u(x) is harmonic in one more variable, harmonic functions have convergent interior power expansions, and overlapping balls propagate a zero open set.

Equality of the outgoing full far fields implies U_1=U_2 on E, and only on E at this stage. One direct justification: outside a sphere containing both obstacles the difference of scattered fields has the outgoing spherical harmonic expansion sum_(l,m) a_lm h_l^(1)(kr)Y_lm(theta). Separation of variables and the radiation condition eliminate incoming Hankel terms. The far-field coefficient is (-i)^(l+1)a_lm/k in every mode; zero far field forces all a_lm=0 by spherical harmonic completeness. Analytic continuation through the connected E then proves equality. The same expansion (or the outgoing Green formula over a larger fixed sphere) gives u_j^s=O(1/r) uniformly as r tends to infinity. Consequently Re U_j is nonzero on every nonempty open subset of G_j: an open zero set would propagate through connected G_j, while on x=(2 pi N/k)d the asymptotic Re U_j=1+O(1/N) is nonzero for large N. This uses the actual fixed coefficient-one plane, not a replaced incidence or a normalized field.

For local Taylor arguments a function smooth up to a smooth one-sided chart has a smooth extension through the wall on a smaller chart. This elementary smooth extension fact can be obtained by flattening the wall, extending prescribed normal derivative jets across the halfspace with successively shrinking smooth cutoffs, and adding the remaining flat function by zero; the resulting extension has the original boundary jets. The extension is not asserted to solve Helmholtz on the other side. All PDE identities use true-side derivatives and their boundary limits only.

## Carrying finite-order lemma, reproduced in full

## Lemma 1: finite boundary vanishing order, with a direct proof

Let u be a real nonzero Helmholtz solution on a connected open neighborhood on one side of a C-infinity graph, smooth up to the graph and zero on it. At every point of the graph, at least one finite-order derivative of u is nonzero. No uniform order is claimed. This applies to a nonzero real component of each actual physical field, on a sufficiently small boundary chart.

First prove a harmonic version in dimension n. Translate and rotate the point to 0 and write the local domain as Omega={x_n>f(x')}, where f(0)=0, Df(0)=0 and ||D^2 f||<=M on the chart. Let v be smooth harmonic on this side, zero on the graph and nonzero on every nonempty interior open set. All balls below are contained in the chart, so artificial chart boundaries are absent from the integrals.

For a center y in Omega and radius s, put X=x-y, w=s^2-|X|^2 and

 H_y(s)=integral_(Omega intersect B_s(y)) v^2 w,
 I_y(s)=integral_(Omega intersect B_s(y)) |grad v|^2 w^2,
 J_y(s)=integral_(Omega intersect B_s(y)) (X dot grad v)^2 w.

These nonnegative quantities are finite and H_y(s)>0. The zero graph trace and the vanishing sphere weight justify integration by parts. Direct integration of div(v grad v w^2) gives

 I_y=4 integral v (X dot grad v) w.

Integrating div(X v^2 w), and differentiating H_y with respect to s, gives

 H_y'=(n+2)H_y/s + I_y/(2s).                         (1)

The Rellich identity

 div(|grad v|^2 X - 2(X dot grad v) grad v)=(n-2)|grad v|^2

is obtained by the product rule and Delta v=0. Multiplying by w^2 and integrating gives

 s I_y'=(n+2) I_y+8 J_y+B_y,
 B_y=integral_(boundary(Omega) intersect B_s(y))
             (X dot nu) |grad v|^2 w^2.             (2)

Here nu is the OUTWARD normal of Omega. On the graph grad v=(partial_nu v)nu, so the boundary flux of the displayed Rellich vector is -(X dot nu)|grad v|^2. This explains the plus sign of B_y in (2); it has not been dropped without a geometric sign check. The sphere flux is zero. One may first use regular radii at which the sphere meets the smooth graph transversely; the formulas then hold almost everywhere and extend in integrated form by absolute continuity of these weighted integrals.

Whenever X dot nu>=0 on that graph portion, N_y=I_y/H_y satisfies

 N_y'=B_y/(sH_y)+8J_y/(sH_y)-N_y^2/(2s)>=0,          (3)

because I_y^2<=16 H_y J_y by Cauchy--Schwarz. Thus log H_y(s) is convex as a function of log s, since its derivative in log s is n+2+N_y/2. In particular, for 0<s1<s2<s3 in the signed range,

 log(H_y(s2)/H_y(s1)) <=
 [log(s2/s1)/log(s3/s2)] log(H_y(s3)/H_y(s2)).        (4)

We now obtain such ranges uniformly at small scales about the original boundary point. Choose A>M+1, a=A r^2 and y=a e_n. For r small, y belongs to Omega. At x=(x',f(x')) with |x|<=r,

 (x-y) dot nu = [x' dot Df(x')-f(x')+a]/sqrt(1+|Df|^2)>=0.

Indeed |x' dot Df-f|<=M|x'|^2/2, by integration of t x'^T D^2 f(tx') x' over 0<=t<=1. Every graph point in B_(r-a)(y) lies in B_r(0). Hence (1)--(4) apply for every s<=r-a with this fixed y.

Define G(r)=integral_(Omega intersect B_r(0)) v^2 (r^2-|x|^2). It is positive and nondecreasing. The triangle inequality gives the POINTWISE weight comparison, for centers separated by a,

 (s^2-|x-y|^2)_+ <= ((s+a)^2-|x|^2)_+.

For verification when the left side is positive, |x|^2-|x-y|^2<=2a|x-y|+a^2<=2as+a^2. The reverse-center inequality is identical. Consequently, with

 s1=r/4-a, s2=r/2+a, s3=r-a,

all positive and ordered for r small,

 H_y(s1)<=G(r/4),  H_y(s2)>=G(r/2),  H_y(s3)<=G(r).

Insert these in (4). With epsilon=a/r=Ar and

 L(epsilon)=log[(1/2+epsilon)/(1/4-epsilon)] /
            log[(1-epsilon)/(1/2+epsilon)],

we get

 log[G(r/2)/G(r/4)] <= L(Ar) log[G(r)/G(r/2)].       (5)

The function L is smooth near 0, L(0)=1, positive, and bounded by 1+C epsilon on a fixed sufficiently small nonnegative interval. Fix a small r0 and let r_j=2^{-j}r0, F_j=log[G(r_j)/G(r_(j+1))]>=0. Equation (5) implies

 F_j <= F_0 product_(h<j) (1+C A r_h)
     <= F_0 exp(2 C A r0)=:C_*<infinity.

Thus G(r_j)>=G(r0) exp(-j C_*). Monotonicity interpolates a lower bound G(r)>=c r^beta for all sufficiently small r, with some finite beta>0 and c>0 (increase beta if necessary). If v vanished to infinite order at 0, smoothness would give, for every integer N, |v(x)|<=C_N |x|^N on the one-sided chart. It would follow that G(r)<=C'_N r^{2N+n+2}, contradicting this fixed power lower bound. This proves the harmonic assertion.

For the Helmholtz assertion in R^3, set v(x,t)=exp(kt)u(x). Then Delta_(x,t) v=0 in the four-dimensional product chart, its boundary graph is f(x1,x2) independent of t, and its trace is zero. The Hessian graph bound and all preceding arguments apply in n=4. The harmonic lift is nonzero on every interior open set by analyticity and connectedness (or restriction of any alleged open zero set back to u). Infinite vanishing of u would imply infinite vanishing of v, impossible by the proved harmonic case. This proves Lemma 1. The lift is only a local proof tool and does not change the physical k,d or incident amplitude.


## Lemma A: no tangent secondary sheet on any accumulating open set

Let u be a real nonzero Helmholtz solution smooth up to a graph z=f(s), s in R^2, with zero trace there and true solution side z>f(s). Suppose f(0)=g(0)=0 and Df(0)=Dg(0)=0 for another smooth graph g. There cannot be an open set A accumulating at 0 on which g(s)>f(s) and u(s,g(s))=0. No interior cone condition on A or positive gap lower bound is assumed.

Choose a smooth extension u_tilde through f and define on a full small s-disk

 F(s)=integral_0^1 partial_z u_tilde(s,f(s)+tau(g(s)-f(s))) d tau.

This is a smooth function. For s in A the entire open vertical segment is on the actual solution side, so the fundamental theorem of calculus gives F(s)=0. Every derivative of F is therefore zero at every point of the OPEN set A, and continuity of each derivative implies that every jet of F at 0 vanishes. This statement requires only 0 in closure(A), even for extremely thin or infinitely flat sets.

By the preceding finite-order lemma let m>=1 be the first nonzero boundary derivative order of u and P_m its nonzero homogeneous Taylor polynomial at 0. Since u is zero on the graph, P_m(s,0)=0. Differentiating the Helmholtz equation on the true side and taking limits to the boundary gives Delta P_m=0 (also automatic for m=1). In F the homogeneous term of degree m-1 is partial_z P_m(s,0): the inputs f,g are O(|s|^2), so substituting their values for z affects this term only in degree at least m. For m=1 the leading term is simply the constant normal derivative. Flatness of F implies partial_z P_m(s,0)=0. A harmonic polynomial with zero value and zero normal polynomial on a plane is zero: write P=sum_a z^a p_a(s); p_0=p_1=0 and (a+2)(a+1)p_(a+2)=-Delta_s p_a recursively force all p_a=0. This contradicts P_m!=0. All divisions in the fundamental theorem identity are by the strictly positive geometric gap at points of A, never by a normal derivative. This proves Lemma A.

## Lemma B: both possible parallel orientations at an exposed pair contact

Let q belong to Gamma_1 intersect Gamma_2 intersect boundary(E). If n_1(q)=n_2(q), translate/rotate so q=0 and both normals are e_3. In a small common cylinder, D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Shrink the horizontal disk so both graphs stay strictly below an interior common top height and above the bottom height. The local common exterior z>max(f_1,f_2), up to the cylinder top, is connected: raise each point vertically to a fixed height above both graphs, join horizontally, and descend. It meets E because 0 is in boundary(E), hence this entire local common exterior belongs to E.

For every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1 and is approached from that local common exterior. U_1=U_2 on E and the whole zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, apply Lemma A to u=Re U_1, f=f_1 and g=f_2 to obtain a contradiction. Nontriviality on the true-side chart follows from the physical PDE facts already proved. Interchanging indices excludes accumulation of {f_1>f_2}. If f_1 and f_2 differ arbitrarily near 0, a sequence of differences has an infinite subsequence of one of these two signs. Thus both sign sets must be absent in some neighborhood: f_1=f_2 there. The exterior half-chart remains in E, proving the claimed local coincidence and same sides.

If instead n_1(q)=-n_2(q), put q=0, n_1=e_3. Locally D_1 is z<f(s), D_2 is z>g(s), with both graphs tangent to z=0. The local common exterior consists of the vertical strips f(s)<z<g(s) where g>f. We do NOT assume that all such strips or all their connected components belong to E. Let A be the projection on the s-disk of the portion of E inside the small cylinder. Projection of this open set is open. Shrink the cylinder and disk as above so both graphs lie between its horizontal faces. Because 0 is in boundary(E), A has points arbitrarily close to 0. For s in A one point of the fiber (f(s),g(s)) belongs to E; that entire fiber is a connected subset of G_1 intersect G_2 containing that point, so the fiber belongs to E. Thus g(s)>f(s), and the limit to its upper endpoint yields U_1(s,g(s))=0, by equality on E and the Dirichlet trace of U_2. Lemma A with u=Re U_1 again contradicts this accumulating open A. This proves impossibility of opposite-normal exposed tangency while retaining the actual accessible strips only.

## Lemma C: propagation of a common exposed patch to components

Let C be the set defined in the final statement. It is relatively open in each Gamma_j by definition. To show it is closed in Gamma_1, take q_n in C tending to q in Gamma_1. Compact smooth Gamma_2 is closed, as is boundary(E), hence q is in Gamma_2 intersect boundary(E). The outward normals are continuous and n_1(q_n)=n_2(q_n), so n_1(q)=n_2(q). Lemma B supplies local equality, same sides and the exterior half-chart in E, hence q in C. The symmetric argument proves C closed in Gamma_2. Therefore C is a union of entire connected components of each compact boundary, and this union is finite.

If a relatively open patch of Gamma_1 agrees with a patch of Gamma_2 and contains an exposed point, their local sides must be the same: opposite sides at an interior point of such a common patch fill both halves with obstacles and leave no local common exterior to approach that point. A common exterior half-chart on the same side is connected and meets E, hence lies in E. Thus the patch has a point of C and propagates as claimed. Conversely every C component is wholly exposed by its definition and the clopen argument. No continuation of either field through a buried cavity was used.

## Lemma D: the remaining exposed set consists of closed transverse curves

Every exposed intersection not in C is transverse by Lemma B. At a transverse point q choose local smooth defining functions a,b for the two exterior sides, with independent gradients. Add a third coordinate t along their intersection. The inverse function theorem makes (a,b,t) a smooth coordinate system on a neighborhood of q, with common exterior corresponding to a>0,b>0. Choose a sufficiently small rectangular box in these coordinates. Its positive quadrant is connected and meets E, hence it belongs to E. Its intersection axis a=b=0 is consequently wholly in boundary(E). The two boundaries meet there in a smooth open interval and no other part of their intersection is present in this chart. Thus T is locally a smooth embedded one-dimensional manifold without boundary, open in the local intersection.

It is also closed in R^3. Indeed let q_n in T converge to q. Compactness of Gamma_1 intersect Gamma_2 and closedness of boundary(E) place q in their exposed intersection. If the limiting normals are nonparallel, q in T. If they are opposite, Lemma B is a contradiction. If they agree, Lemma B makes the two boundaries identical on a neighborhood of q, where there are no transverse intersection points; this contradicts q_n tending to q. Thus the limit lies in T. T is bounded, so it is compact. A compact smooth one-dimensional manifold without boundary is a finite disjoint union of circles: every component is an open submanifold, a finite coordinate cover gives finitely many components, and following the local interval parameter on each compact component closes into a circle. The inclusion is an embedding because T is already a subset with the induced local submanifold structure.

This proof also excludes accumulation of such transverse curves onto shared components or degenerate tangencies. It makes no assertion about intersection curves hidden from E, which are outside T.

## Lemma E: rational and constant angle on each transverse component

At q in T, choose smooth extensions of Re U_1 and Re U_2 through their own walls. All their derivatives agree on E within their common neighborhood, since the actual fields agree there. Taking a sequence in E to q proves equality of all boundary jets at q. Let m be the finite least nonzero order of this common jet, supplied by the boundary lemma for Re U_1, and let P_m be its nonzero leading homogeneous harmonic polynomial. The two actual zero traces make P_m zero on both distinct tangent planes. This last statement follows by substituting a smooth parametrization of each wall into its zero trace: the degree-m term is the restriction of P_m to that tangent plane.

Use orthonormal coordinates (x,y,z), with the z-axis the line of intersection of these tangent planes, and write P_m=sum_(a=0)^m z^a p_a(x,y). Choose the largest a for which p_a is nonzero. Harmonicity implies Delta_(x,y)p_a=0, because the possible term (a+2)(a+1)p_(a+2) is absent. Each of the two tangent planes is the product of a line in the (x,y)-plane and the z-axis. Since P_m vanishes on it, each coefficient p_a vanishes on that line. The nonzero p_a is homogeneous of degree n=m-a. It cannot have degree zero; in polar coordinates a real homogeneous harmonic polynomial of positive degree n has the form rho^n(A cos(n phi)+B sin(n phi)), obtained by writing Delta in polar coordinates. Rotating the first zero line to phi=0 makes A=0 and B!=0. If the second line has angle alpha in (0,pi), its vanishing gives sin(n alpha)=0, so alpha/pi is rational. The angle theta=arccos(n_1 dot n_2) is alpha or pi-alpha; thus theta/pi is rational as well, with 0<theta<pi. Distinct lines in fact imply n>=2; no uniform bound on n is needed.

The function theta on each connected component of T is continuous, and takes values in the countable set pi Q intersect (0,pi). Its image is a connected subset of the real line, hence an interval; an interval with two different endpoints is uncountable. Therefore theta is constant. This proves the assertion for arbitrary smooth, possibly nonanalytic transverse curves using finite jets only. It does not claim convergence of their boundary Taylor series, constancy of the vanishing order, or nonzero normal derivative on the curve.



# One-plane identification on every algebraic curve of physical wavevectors, including simultaneous changes of frequency and angle

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any original smooth reference \(A\). For a real wavevector \(p\ne0\) let \(k=|p|,\ d=p/k\), so the illumination is \(e^{ip\cdot x}\). On **each real algebraic curve of wavevectors** the set of points permitting even one different original competitor with the identical full complex column is locally polar in the complexified curve parameter on the regular real arcs. In particular its length is zero on every such curve. The competitors may depend arbitrarily on the point. This includes every displaced straight line, and permits both the frequency and incident direction to vary along a curve chosen after the reference has been fixed.

More precisely use a compact connected Riemann surface with meromorphic \(\lambda,p_1,p_2,p_3\), nonconstant \(p\), satisfying \(p\cdot p=\lambda^2\), and remove the finite set of their poles. On real arcs where \(p\) is real and \(\lambda>0\), the exceptional set is contained in a polar set of parameters (locally, including all the arcs at once). The algebraic formulation follows by taking projective normalization and adjoining the square root if necessary. Singular points of the original curves and isolated real points cost only a finite set. At a nonconstant parametrization ramification can likewise be discarded.

Only the one plane at the point in question is measured. This is an exceptional-set theorem. It leaves the original question at a single arbitrary prescribed point open.

## Proof

### The family and the free end

Denote the punctured parameter surface by \(M\), its points by \(t\). Bounded-above subharmonic functions on \(M\) are constant by removability at the punctures. We use the path lemma in the appendix for this \(M\). Write \(U_+\) for the true family with incident \(e^{ip\cdot x}\), continued with frequency \(\lambda\), and \(U_-\) for the family at \((-p,-\lambda)\). They are conjugate on real space at the physical parameters. Their meromorphic dependence, after clearing frequency poles by the factors \(h(\lambda),h(-\lambda)\) of the appended frequency proof, gives holomorphic spatial families on initial charts. In that proof the incident cutoff source is simply replaced by
\[
       f=(-\Delta-\lambda^2)(\psi e^{ip\cdot x})
\]
for the plus family, and with opposite signs for the minus family. The same meromorphic solution operators work on these sources. In detail, the zeros of \(h\) are chosen only in the lower half-plane to remove all possible poles of the localized solution operator of the fixed boundary problem, of sufficient orders, using the meromorphic Fredholm construction there. Upper half-plane and real regularity hold for arbitrary compact volume sources by the decaying resolvent in the upper half-plane, outgoing uniqueness and the layer construction on the real axis (including the static decaying solution). At negative real frequency use conjugation. Thus \(h(\lambda),h(-\lambda)\) never vanish simultaneously.

Use a real open patch of observation directions \(\omega\) chosen as follows. At each deleted point let \(m\ge1\) be the largest pole order of the entries of \(p\). The order \(q\) of a pole of \(\lambda\), taken as zero for finite \(\lambda\), satisfies \(q\le m\). Choose the patch with compact closure avoiding cancellation of the coefficient of order \(m\) in
\[
                              L(t)=\lambda(t)-p(t)\cdot\omega .
\]
This just avoids finitely many proper real analytic sets by the nonzero leading vector of \(p\). The end formulas for \(x=\omega/z\) are
\[
          U_\pm=e^{\pm i p\cdot\omega/z}
                     +z e^{\pm i\lambda/z} a_\pm(z,t).              \tag{V1}
\]
The \(a_\pm\) multiplied by the respective \(h\)'s are holomorphic through \(z=0\) locally in \(t\), on one fixed disk \(|z|<\epsilon\), also locally in complex angular coordinates. This follows by the compact-source formula in the appendix.

At fixed \(\omega\) let \(\mathcal C\) be the reduced union of common curve components of \(h(\lambda)U_+=h(-\lambda)U_-=0\) in \(0<|z|<\epsilon,\ t\in M\). They lie in
\[
             h(\lambda)h(-\lambda)
                 -z^2(h(\lambda)a_+)(h(-\lambda)a_-)=0 .            \tag{V2}
\]
There is no component with \(t\) constant. One of the factors \(h\) is nonzero, and dividing out its outgoing exponential would equate \(e^{\mp i L/z}\) to a function vanishing at zero, impossible even if \(L=0\). There is no component with \(z\) constant by (V2) at a fixed physical parameter for small \(\epsilon\). We assume a physical arc exists throughout the proof. As \(z\to0\), all points on \(\mathcal C\) escape compact subsets of \(M\). Indeed any finite limit must be a zero of one multiplier. In the nonconstant \(\lambda\) case these are isolated parameters. The constant case has none. Locally (V2) gives finitely many Puiseux branches in \(z\) about such a limit. Along each, after uniformizing \(z=w^a\), the equation for the sign with nonzero multiplier at the limit would equate an exponential of a meromorphic germ to a holomorphic function vanishing at zero. Neither a pole nor a removable exponent allows this. To apply the identity, decompose the reduced product equation into branches and use that every one-dimensional common component locally contains an open piece of such a branch. Thus, for small \(|z|\), the analysis can be done separately in each disjoint puncture disk with no points of the common curves near its outer circle.

### Counts and traces at a puncture

Use a local uniformizer \(u=0\) at a puncture. When \(q>0\) choose it so that \(\lambda=u^{-q}\) exactly. We record two polynomial bounds, with an exponent \(B<\infty\) which may be increased finitely many times.

1. For each \(z\) small and nonzero, on \(1/(2T)\le |u|\le 1/T\) the number of common curve points in that fiber with projection multiplicities is \(O(T^B)\), uniformly in \(z\), for \(T\) large.
2. On compact base disks in \(0<|z|<\epsilon\), in the same annulus, the area of that reduced curve for the metric \(|dz|^2+T^2 |du|^2\) is \(O(T^B)\).

Here are details for these assertions when no global bound on the multipliers has been assumed. Use the disk determinants of (5)–(6) of the frequency proof below, with frequency radius \(R_T=C T^m\) enlarged to cover the compact part of \(M\) and all puncture charts cut off at \(1/(8T)\) in their local coordinates, taking the maximum \(m\) over punctures for this purpose. On that region \(|p|+|\lambda|\le C' R_T\). Set
\[
  P_T=D_{R_T}(\lambda)D_{R_T}(-\lambda)
         -z^2 (D_{R_T}(\lambda)a_+)(D_{R_T}(-\lambda)a_-).
\]
It is holomorphic with \(\log |P_T|\le C T^b\) for some finite \(b\), on the indicated region times \(|z|<\epsilon\), by the same estimates as in (5) with the new incident norm at most \(\exp(C R_T)\). It vanishes on the common curve, by analytic continuation from parameters off the discrete poles. For constant \(\lambda\) one can take the determinants to be one and use directly the fixed physical solution operator. There is a fixed physical point \(t_0\) with
\[
                      \log |P_T(z,t_0)|\ge -C T^b
\]
uniformly in this \(z\)-disk after shrinking. In the nonconstant case choose \(t_0\) so \(I+K(\pm\lambda(t_0))\) of (6) are invertible, avoiding a discrete set by the invertibility at frequency zero. The finite determinant factor \(I+\Pi K V^{-1}=(I+K)V^{-1}\) at these two fixed frequencies has inverse of uniformly bounded norm, since \(V=I+(1-\Pi)K\) has bounded norm there. Its restriction to the finite projection space therefore has all singular values bounded below by a fixed positive number, and its rank parameter is at most polynomial in \(T\). At this point \(1-z^2 a_+a_-\) is bounded away from zero by (V1) on a smaller disk. This proves the lower bound.

For each \(z\) apply the submean inequality in the parameter coordinate to the nonnegative superharmonic deficit \(C T^b-\log |P_T(z,\cdot)|\), with the constant enlarged. From the bound at \(t_0\) we get integral bounds polynomial in \(T\) on a fixed compact core and then on the scaled annuli in each puncture. To spell out uniformity, cover paths from \(t_0\) to fixed puncture annuli by finitely many coordinate disks with smaller overlapping disks. An integral bound on a disk supplies a point of bounded deficit (up to a fixed factor) in any predetermined subdisk of a fixed relative radius. Use the mean inequality centered there on a larger disk still in the chart to get the next integral average bound. One can subdivide each path in equal small steps within coordinate charts with larger compact margins and change charts on a fixed overlap, with bounded area distortions. In the puncture chart repeat this on dyadic rings scaled to unit size. A fixed finite chain covers a ring and reaches a disk in the next one, using disks contained in a fixed enlargement away from zero. More explicitly, in each ring use radii at most one sixteenth of the inner radius, advance by at most one fourth of this disk radius and choose the averaging center within one fourth of the radius about the preceding center, using the mean inequality at up to twice that radius. The cost in integral averages is bounded by a fixed factor per ring. There are \(O(\log T)\) rings down to the desired annulus, including a fixed enlargement of it. Thus in the scaled coordinate \(Tu\) the integral of \(|\log|P_T||\) on an enlarged annulus is \(O(T^B)\) for a fixed finite \(B\), uniformly in \(z\).

The one-dimensional zero counting formula with a smooth cutoff on this enlarged annulus now gives assertion 1, since the common curve divides \(P_T\) locally and no fiber equation is identically zero. Integrating the log bound in \(z\) and applying Poincaré–Lelong with smooth cutoffs on a slightly enlarged compact base disk times the enlarged scaled annulus gives assertion 2 as in the appendix. Exponents can be uniform for the compact base disks, with constants depending on the disks.

We will use the following consequence. On an open region of the base consider the portion of the reduced curve at this puncture, possibly selected by angular inequalities with **no finite points on their cutting boundaries**, locally over the region. For any holomorphic weight bounded by \(C|u|^j\) there, \(j>B+2\), locally uniformly over the base, its sum over the fiber with multiplicities is holomorphic. This follows by summing the dyadic bounds and cutting off at \(|u|\simeq T^{-1}\): on the finite part use the Weierstrass trace, and the distributional \(\bar\partial\) of the sum with cutoff costs \(O(T^{B-j})\) because the cutoff has bounded differential in the stated scaled metric. Equivalently integrate by parts on the normalization against a compactly supported base test form as in the appendix. Uniform convergence on compact sets and the same argument apply for holomorphically varying exponents on compact subsets of the allowed range.
### A forbidden ray for a joint monomial

At the chosen puncture write \(L=c u^{-m}(1+O(u))\) with \(c\ne0\). We claim that for sufficiently small \(0<|z|<\epsilon\) the following monomial (multiplied by \(-i\) when \(q=0\))
\[
                             W=z u^{m-q}/c                            \tag{V3}
\]
on the common curve avoids the **positive** real ray. The case \(m=q\) is included. It is enough to argue for each fixed \(\omega\).

If \(q=0\), then the two signs of the fixed-obstacle resolvent at the finite limiting frequencies have at most meromorphic losses in \(u\). In case of constant frequency they are regular. Away from the puncture there are no other poles nearby, after shrinking. Both amplitudes are bounded by \(C |u|^{-b} \exp(C |u|^{-m})\) by the compact incident cutoff formula. Equation (V1) for both signs gives
\[
                   |\sin\arg(L/z)|\le C|z|
\]
on the common curve, since \(|L|\ge c'|u|^{-m}\). Thus the unrotated expression stays close in angle to the real axis. The unrotated expression avoids the positive imaginary ray, so the specified rotation gives the claim.

Let \(q>0\). Put \(z=e^{-x-iy}\), \(\theta=\arg u,\ \gamma=\arg c\). In particular \(\arg\lambda=-q\theta\). If \(|\Im\lambda|\ge e^{-x}\), use the sign with frequency in the upper half-plane. That multiplier is nonzero. The resolvent estimate proved in the appendix bounds that amplitude by \(\exp(C|u|^{-m}+2x+C)\), since \(|p|+|\lambda|\le C|u|^{-m}\). Thus on the common curve
\[
 \operatorname{sign}(\sin(-q\theta))\,
       \sin(\gamma+y-m\theta+\varepsilon(u))\le C(1+x)e^{-x},
                  \qquad |\varepsilon(u)|\le C|u|.                   \tag{V4}
\]
Indeed (V1) equates the modulus \(\exp(\pm\Im(L/z))\) to \(|z a_\pm|\). If \(|\Im\lambda|< e^{-x}\), we have instead
\[
                           |\sin(-q\theta)|\le e^{-x}.                \tag{V5}
\]
These estimates need no bound in the resonant half-plane.

Suppose \(W\) is positive real at points with \(x\to\infty\). By escape, \(u\to0\). Pass to limiting angles \(\theta_0,y_0\) modulo \(2\pi\). Then \(\gamma+y_0-m\theta_0\equiv-q\theta_0\), and (V4)–(V5) force \(\sin(-q\theta_0)=0\). There are just finitely many such pairs of angles. Fix one. We show the entire small angular box about that pair is empty for large \(x\).

Take a fixed integer \(j>B+2\), then \(\delta>0\) sufficiently small that \(j\delta<\pi/8,\ m\delta<\pi/8\). Put \(0<\sigma<\min(m\delta/4,\pi/8)\). Use the strip coordinate \(\xi=x+iY\) with \(y=y_0+Y,\ |Y|\le\sigma\) and the sector \(|\Theta|=|\theta-\theta_0|<\delta\). On its two cutting rays \(\Theta=\pm\delta\), the two sines in (V4) have the same sign and absolute values bounded below for large \(x\). This follows since after their common sign at the multiple of \(\pi\) is removed they are \(\sin(-q\Theta)\) and \(\sin(Y-m\Theta+\varepsilon(u))\). Thus the rays are free of the common curve, even with slight enlargement of the strip. On the upper horizontal edge \(Y=\sigma\) any \(\Theta<0\) gives these same equal signs with the second sine bounded away from zero. Only (V5) is then possible and \(\Theta\ge-C e^{-x}\) there. On the lower edge \(\Theta\le C e^{-x}\) by the opposite calculation.

Sum over the portion in the sector at this puncture:
\[
        T(\xi)=\sum \left(e^{-i\theta_0}u\right)^j
                                     \exp(-j e^{-\xi/2}) .           \tag{V6}
\]
By the trace assertion the sum is holomorphic through the horizontal edges. It tends uniformly to zero as \(x\to\infty\) by escape and the uniform dyadic bound. Every term has strictly positive real part. The additional angle \(j e^{-x/2}\sin(Y/2)\) makes every term have positive imaginary part on the upper edge and negative imaginary part on the lower edge, for all sufficiently large \(x\). Consequently
\[
       I(x)=\int_{-\sigma}^{\sigma}\Re T(x+iY)\,dY\ge0,\qquad
       I'(x)=\Im T(x+i\sigma)-\Im T(x-i\sigma)\ge0 .
\]
As \(I\to0\), there are no points in that sector over the open strip. This contradicts the sequence with limiting angles \(\theta_0,y_0\) and proves the slit claim.

### Complex powers remove all remaining sectors

In all cases sum over the puncture
\[
                          \sum u^j W^s,\qquad j>B+2
\]
with \(j\) an integer. Use \(0<\arg W<2\pi\) in the power, with the constant rotation specified above when \(q=0\). Every \(s\) with \(\Re s>0\) is allowed. The slit makes the summands single-valued and holomorphic on the curve even if its projection has infinitely many sheets. By the trace result these sums \(T_j(z,s)\) are holomorphic on the punctured base disk, jointly with \(s\). They satisfy
\[
                           |T_j(z,s)|\le C_{j,K}|z|^{\Re s}
                                \quad(s\in K\Subset\{\Re s>0\}),      \tag{V7}
\]
by \(m\ge q\) and the uniform count. Here the disk can be shrunk for this puncture but is independent of the exponent. Thus they extend at \(z=0\). The Taylor coefficient of each degree \(n\) is holomorphic in \(s\) by integration on a small fixed circle. By (V7) it vanishes on \(\Re s>n\), so vanishes identically. All traces are zero.

At \(s=1\) and fixed nonzero \(z\) it follows that \(\sum u^{j+m-q}=0\) for every integer \(j>B+2\). A discrete nonempty fiber with the given summability cannot have these vanishing moments. Indeed for a sufficiently large integer \(l\) the function \(\sum u^l/(1-wu)\) of \(w\) is meromorphic on the plane by normal convergence away from the locally finite reciprocals. At each reciprocal its residue is nonzero, since repeated points contribute identically. Its Taylor coefficients at zero would all vanish. Hence the fiber must be empty. This proves that no common curves occur for small \(|z|\), since there were only finitely many punctures.

### Propagation and the physical comparison

Choose a meromorphic linear combination \(\ell\) of \(p,\lambda\) plus a constant, having a pole at every deleted point, with finite zero set avoiding zeros of either multiplier. This is possible by avoiding finitely many linear constraints and countably many constant values. Then \(\ell:M\to\mathbb C\) is proper with finite fibers. The absence of common curves extends throughout one fixed punctured \(z\)-disk for the original observation patch, independent of \(\omega\). Indeed take the fixed small disk where (V2) is nonzero at the finitely many zeros of \(\ell\), using compactness of the closed angular patch. On that punctured disk the supremum of \(-\log|\ell|\) on common curve fibers, with empty value \(-\infty\), is subharmonic or identically \(-\infty\). Properness gives local upper bounds and upper semicontinuity, and the submean inequality at a maximizing root follows by taking the arithmetic average of the log moduli over its local Weierstrass cluster, harmonic by the nonvanishing product. The supremum is \(-\infty\) on an open punctured subdisk by the previous argument, hence everywhere.

On any spatial chart with both holomorphic multiplied families obtained from the end, form the union of the common hypersurface components of their zeros in the product with \(M\). Remove in the spatial base the zero sets of the plus family at the finitely many zeros of \(\ell\). Each is proper because the family there cannot vanish identically back at the end. In (V1), dividing out the outgoing exponential would give an exponential equal to a function zero at zero, which is impossible. The remaining spatial domain is connected. On it the very same fiber supremum is plurisubharmonic or identically minus infinity by the cluster argument. Thus a common hypersurface projecting dominantly to space gives roots over open subsets of every open spatial subchart. The conclusion propagates back along overlaps all the way to the free end. At a real spatial end point of the chosen open patch, any hypersurface root would give a common curve upon fixing \(\omega\) and restricting to \((z,t)\), since a single nonunit equation cuts out a curve there or vanishes identically. The latter case would imply both functions vanish throughout that product, already impossible. Thus over the real open patch there are no such roots. The plurisubharmonic supremum would be minus infinity on a real open set, impossible for a nontrivial such function by successive one-variable restrictions to coordinate disks. This excludes every dominant common hypersurface.

We finish exactly by the spatial resultant and competitor comparison arguments appended below, specifying the parameter changes. On a common chart every remaining common hypersurface projects to a stationary spatial zero hypersurface for all parameters: its projection has rank at most two, so at ordinary rank points it contains open parameter fibers, and analytic identity gives the assertion, extending by continuity. At any physical zero not universal in the parameter, use the spatial Weierstrass resultant in the appendix. One nonidentically zero spatial Taylor coefficient of that resultant as a function of the local curve parameter costs only a discrete exclusion. Countable charts and subcovers therefore give only a countable exclusion for open real zero surfaces to be stationary, including the charts of the physical reference fluid.

The path lemma applies simultaneously to the multiplied families on real continuation paths, since \(M\) has the bounded-above subharmonic Liouville property. At a physical parameter the conjugate continues along such paths together with the plus family, and both multipliers are nonzero there. Off a polar set all needed paths and branch equalities transfer as in the appended comparison. Thus for any two competitors at good parameters the true field on either side vanishes on every part of the boundary of the unbounded joint fluid lying inside that side's own fluid. Each nonempty omitted component gives a Dirichlet eigenfunction. With frequencies bounded above by an integer \(N\) its volume is at least \(c N^{-3}\), so again only countably many different competitors occur. For each different competitor a fixed nonempty omitted component for its pair with \(A\) has discrete spectrum. If \(\lambda\) is nonconstant this permits only countably many parameters. If \(\lambda\) is constant then the plane directions giving the same column for this fixed pair are finite: the true modes on the fixed component are independent for distinct directions by continuation to infinity and averaging squared sums of plane waves over large spheres, while the Dirichlet eigenspace is finite dimensional. Nonconstant meromorphic \(p\) has finite fibers on the compactification. This completes the countable enlargement of the polar exclusion.

### Included frequency and path proofs

The fixed-direction frequency proof provides the compact-source, determinant, spatial resultant and countability arguments used above. Its final appendix proves the path lemma.



# Every fixed reference and fixed incident direction have at most a polar set of exceptional positive frequencies

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any one such \(A\) and any prescribed real unit direction \(d\). The set of positive \(k\) allowing even one different original \(B\) with the identical full complex column at \(k,d\) is contained in a polar subset of the frequency plane. In particular it has length zero. Every competing solid may depend on the frequency. There is no symmetry, convexity, topology, analytic-boundary or a priori compactness requirement on the bodies. Only the single experiment at that \(k\) is given for identification. This leaves possible exceptional individual frequencies and does not resolve the unrestricted CB conjecture.

We prove a stationary-zero-patch assertion outside a countable set of frequencies in the actual fluid. The polar enlargement permits comparison of real continuation paths through different competitors. The argument below is for the frequency variable, which need not satisfy an exponential type bound for general complex frequencies.

## Proof

### Meromorphic dependence and two estimates on an end

Use complex frequency \(\lambda\). Write \(U(x,\lambda)\) for the continuation in frequency of the unit-plane total for \(A\), starting in the physical exterior. For real frequency the reflected family is \(U(x,-\lambda)\) for real \(x\), by uniqueness with the opposite radiation sign. We use the appended path lemma and its meromorphic layer argument. The physical family has no poles on the closed upper half-plane. Indeed at \(\Im\lambda>0\) the scattered wave can be calculated from the Dirichlet resolvent of the nonnegative exterior Laplacian at \(\lambda^2\), which is off its spectrum. More explicitly choose a smooth compactly supported real cutoff \(\psi=1\) near the closed solid. With \(p_\lambda=e^{i\lambda d\cdot x}\), the scattered wave is
\[
         s=-\psi p_\lambda+R_D(\lambda) f_\lambda,\qquad
         f_\lambda=(-\Delta-\lambda^2)(\psi p_\lambda).
\]
Here \(R_D\) inverts \(-\Delta-\lambda^2\) with zero boundary trace. This agrees with the meromorphic layer solution away from its integral-equation poles by decay and uniqueness, and removes any spurious poles there. Use a scalar entire multiplier \(h\) with zeros only at possible **lower** half-plane poles of that layer representation of sufficient orders. Any removals on the upper half-plane hold jointly in a fixed spatial end chart: the negative Laurent coefficients vanish on the real open end, hence identically by analyticity. Equivalently use the cutoff resolvent representation below. Then \(h\) has no zeros on the closed upper half-plane. The appended family lemma applies with this choice, since it requires only joint holomorphy on an initial end chart.

Fix a real open patch of unit directions \(\omega\) with \(\beta=1-d\cdot\omega>\beta_0>0\). Put \(z=1/r\) at \(x=r\omega\), with \(r\) initially real positive and large. For some fixed \(\epsilon>0\) the end expression is
\[
       U(\omega/z,\lambda)=e^{i\lambda d\cdot\omega/z}
                      + z e^{i\lambda/z} a(z,\omega,\lambda),         \tag{1}
\]
where \(a\) is holomorphic through \(z=0\) and meromorphic in frequency. The product \(h(\lambda)a\) is jointly holomorphic on \(|z|<\epsilon,\lambda\in\mathbb C\). These assertions follow by the layer expansion in the appendix or by the following free volume representation. Cut the scattered wave off to zero in a large ball and retain it near infinity. Its free source is supported in a fixed annulus in the true exterior, by applying \(-\Delta-\lambda^2\) to this cutoff wave. The free outgoing potential of that source agrees near infinity by uniqueness, first at positive frequencies and then meromorphically. The amplitude in (1) uses the kernel with
\[
           \text{distance}=z^{-1}(1-2z\omega\cdot y+z^2 y^2)^{1/2}
\]
on the branch near one, removing \(z e^{i\lambda/z}\) from the kernel. The difference of the distance and \(1/z\) stays bounded in this disk for the fixed source annulus. These formulas also hold in local complex \(\omega\)-charts of the quadric.

We need two estimates. The frequency in the second estimate is unrestricted.

* For \(\Im\lambda\ge1\),
\[
                  |a(z,\omega,\lambda)|\le C e^{C|\lambda|}.          \tag{2}
\]
The spectral theorem gives \(\|R_D(\lambda)\|\le(\Im\lambda)^{-2}\) since the distance of \(\lambda^2\) to \([0,\infty)\) is at least \((\Im\lambda)^2\). Use the compact source formula above, the bound \(C(1+|\lambda|)^2 e^{C|\lambda|}\) on the incident cutoff source, and local elliptic estimates on a slightly larger annulus to bound the cutoff commutator. This proves (2).
* For each fixed small nonzero \(z\), the number of points, counted with reduced component multiplicities of intersection with that \(z\)-fiber, on the common **curve part** of
\[
              h(\lambda)U(\omega/z,\lambda)=
              h(-\lambda)U(\omega/z,-\lambda)=0                     \tag{3}
\]
in \(|\lambda|\le L\) is bounded by \(C(1+L)^b\) for absolute finite exponent \(b\) independent of \(z\). Constants may depend on the body. Here the curve part is formed in the two variables \(z,\lambda\).

We prove the second estimate in detail to avoid a global growth hypothesis on a chosen pole-clearing factor. Any curve in (3) is contained in
\[
         h(\lambda)h(-\lambda)
          -z^2(h(\lambda)a(z,\omega,\lambda))
                       (h(-\lambda)a(z,\omega,-\lambda))=0.           \tag{4}
\]
It has no component \(\lambda\) constant. For a fixed nonzero \(\lambda\), at least one of the two multipliers is nonzero, and (1) for that sign would equate a nonconstant exponential in \(1/z\) to a function holomorphic at zero after division by its outgoing factor. At zero frequency the incident term is one and the scattered term \(O(z)\). No component has \(z\) constant either, by evaluation at zero frequency for \(\epsilon\) small. In particular every such curve is also contained in the product equation using **any** local holomorphic denominators clearing \(a\) and its reflected frequency, by restriction to frequencies off their zeros and then analytic identity.

Here is a polynomial count using finite-dimensional determinants on disks. Fix a large radius \(L\ge2\). We produce on \(|\lambda|<2L\) a scalar denominator \(D_L(0)=1\), holomorphic with
\[
          |D_L(\lambda)|+|D_L(\lambda)a(z,\omega,\lambda)|
                                  \le \exp(C L^b)                     \tag{5}
\]
for a possibly enlarged finite \(b\), uniformly for \(|z|<\epsilon\). Use the Hilbert space of \(L^2\) exterior sources in a fixed sufficiently large ball, supported by zero extension. Let \(R_D(0)\) solve the decaying exterior Poisson problem with zero Dirichlet data. It maps these sources boundedly into \(H^2\) on bounded pieces up to the smooth boundary. For instance use the free Newton potential and harmonic boundary correction, or the homogeneous Dirichlet energy space by Sobolev and Lax–Milgram followed by local boundary regularity. The latter solution has a decaying harmonic expansion on the end, since it belongs to \(L^6\) there. Take smooth compact cutoffs \(\chi_1,\chi\) equal to one near the obstacle, with \(\chi=1\) near \(\operatorname{supp}\chi_1\), supported well inside the source ball. Put
\[
 \begin{split}
       Ff&=-\Delta((1-\chi_1)R_D(0)f),\\
       {\cal P}(\lambda) f
          &= \chi R_D(0)f+(1-\chi)R_0(\lambda)Ff ,
 \end{split}
\]
where the first expression is on all space by zero extension and \(R_0\) is the free outgoing kernel. \(F\) maps boundedly to free compact sources inside the same ball. At zero, \(R_0(0)Ff=(1-\chi_1)R_D(0)f\) by harmonic uniqueness. Thus \({\cal P}(0)=R_D(0)\). Direct differentiation gives
\[
      (-\Delta-\lambda^2){\cal P}(\lambda)=I+K(\lambda),\qquad
      K(\lambda)=-\lambda^2\chi R_D(0)
              +[-\Delta,1-\chi](R_0(\lambda)-R_0(0))F .             \tag{6}
\]
In particular \(K(0)=0\); this is a holomorphic compact operator on the indicated source space. On the frequency disk the norm of \(K\) and the local \(H^1\) operator norm of \({\cal P}\) on fixed bounded sets are at most \(\exp(C L)\), directly by the kernel and its integrable first derivative, or local elliptic regularity.

There is one orthogonal projection \(\Pi_L\) of rank at most \(C L^b\) with
\[
                     \|(1-\Pi_L)K(\lambda)\|\le1/2
                         \qquad(|\lambda|<2L).
\]
In the closed upper half-plane the cutoff free resolvent maps into local \(H^2\) with polynomial norm: its kernel is bounded in modulus by the Newton kernel, then use the equation and interior estimates. Consequently the corresponding terms of (6) have \(H^1\) norm on the bounded source region at most \(C(1+L)^b\). The same holds with \(-\lambda\) in that half-plane. A fixed polynomial-size range approximating this bounded \(H^1\) family within \(1/4\) in \(L^2\) is obtained by bounded Sobolev extension to a box and cell averages on a grid of sufficiently small inverse polynomial mesh, by Poincaré on the cells. For the remaining free resolvent difference in the lower half-plane, the kernel of \(R_0(\lambda)-R_0(-\lambda)\) is a constant times \(\sin(\lambda |x-y|)/|x-y|\). On our bounded sets its Taylor sum through \(C_1 L\) terms, with \(C_1\) sufficiently large, approximates this kernel and its first spatial derivatives with arbitrarily small fixed error uniformly on the disk. This follows from the factorial tail using bounded distances and the polynomial derivatives of \(|x-y|^{2j}\), including at zero. It is a polynomial in \(x\) of degree \(O(L)\). Include the range of these polynomials acted on by the fixed commutator in the projection space, allowing for the bounded \(F\). This proves the assertion with a common space for both half-planes. Exponents denoted \(b\) can be enlarged finitely throughout these estimates.

Factor
\[
       I+K=(I+\Pi_L K V^{-1}) V,\qquad V=I+(1-\Pi_L)K .
\]
Here \(V^{-1}\) is holomorphic of norm at most two. Use \(D_L\) equal to the determinant of the first factor on the range of \(\Pi_L\), so \(D_L(0)=1\). By the adjugate formula and the triangular blocks with identity on the quotient, \(D_L(I+K)^{-1}\) is holomorphic with norm \(\le\exp(C L^b)\) for some fixed \(b\). The determinant has the same bound. Apply \({\cal P}\) to this cleared inverse on \(f_\lambda\) in the cutoff formula, with the original source ball chosen to include all fixed cutoffs. This agrees with the physical formula after multiplying by \(D_L\) by uniqueness for real frequencies near zero and analytic identity. It bounds the cleared field in local \(H^1\) on the source annulus. The free volume representation now proves (5).

Replace \(h(\pm\lambda)\) by \(D_L(\pm\lambda)\) in (4). This holomorphic function is bounded by \(\exp(C L^b)\), and at \(\lambda=0\) has modulus at least \(1/2\) by the static bound, on shrinking the fixed \(\epsilon\). Thus Jensen's formula on a circle of radius between \(3L/2\) and \(2L\) gives the second estimate. A reduced common curve contributes at most the fiber multiplicities of this equation by local divisibility. This explains why the bound has no positive power of \(1/|z|\).

### Escape of the common curves and a logarithmic strip

Fix \(\omega\) as above. On the union \(\mathcal C\) of common curve components of (3), one has
\[
                            |\lambda|\to\infty\quad(z\to0).           \tag{7}
\]
Indeed a bounded sequence on such curves has a limit over a zero \(\lambda_*\) of \(h(\lambda)h(-\lambda)\) by (4), necessarily nonzero. Near this point (4) has finitely many local Puiseux branches \(\lambda=\lambda(w)\), \(z=w^q\), holomorphic at zero since the limiting fiber is isolated there. After shrinking, off \(z=0\) the reduced branches are smooth and separate locally, with possible holomorphic repetition removed. A common curve there must give the identity of (3) on an open part of one branch and hence throughout its punctured parameter disk. Use the sign with multiplier nonzero at \(\lambda_*\). Removing the outgoing factor gives \(e^{\mp i\beta\lambda(w)/w^q}\) equal to a holomorphic function through zero. Its essential singularity is impossible. This proves (7).

Write \(r=e^\xi=1/z,\ \xi=x+i y\) and work for \(x\) sufficiently large in a strip \(|y|\le\theta\), where \(\theta>0\) will be small. By (7) we use only \(|\lambda|>1\). On the curve, for \(\Im\lambda\ge1\), (1)–(3) and (2) give
\[
                    \beta\,\Im(\lambda e^\xi)\le C|\lambda|.
\]
For \(\Im\lambda\le-1\) use the same bound with \(-\lambda\). Replace \(\lambda\) by \(\kappa=\lambda\) or \(-\lambda\) chosen with nonnegative real part, and write \(\alpha=\arg\kappa\in[-\pi/2,\pi/2]\). The two bounds together say that for \(|\Im\kappa|\ge1\),
\[
                     \operatorname{sign}(\alpha)\sin(\alpha+y)
                                                        \le C e^{-x}.
\]
For \(|y|\le\theta<\pi/8\) this means \(\alpha\) is between \(0\) and \(-y\), up to errors \(O(e^{-x})\) at the endpoints. To handle \(|\Im\kappa|<1\) **with the same exponential accuracy in \(x\)** we give the additional estimate. For \(0<|\Im\kappa|<1\) the upper sign resolvent bound in (2) gains a factor at most \(C|\Im\kappa|^{-2}\), by the identical spectral proof. If \(|\Im\kappa|<e^{-x}\), then \(|\alpha|\le C e^{-x}\). Otherwise the additional logarithmic cost is at most \(2x+C\), giving an error \(O((1+x)e^{-x})\). Real \(\kappa\) causes no error. We conclude uniformly that
\[
          \min(0,y)-C(1+x)e^{-x}\le \arg(1/\kappa)
                          \le\max(0,y)+C(1+x)e^{-x}.                 \tag{8}
\]
In particular no imaginary-axis ambiguity remains.

Choose an even integer \(j>b+2\) and \(0<\theta<\pi/(8j)\). Form the sum over \(\mathcal C\) at \(z=e^{-\xi}\), with fiber multiplicities,
\[
                T(\xi)=\sum_{\lambda} e^{-j e^{-\xi/2}}\lambda^{-j}.  \tag{9}
\]
The polynomial counting estimate and (7) bound the absolute sum uniformly and give convergence to zero uniformly as \(x\to\infty\) in this strip. The sum is holomorphic also locally across the horizontal edges, using (7) in the punctured disk. Indeed at any base point separate all roots up to a large circle missing the fiber. On a sufficiently small base disk the finite sum inside is holomorphic by the Weierstrass trace formula, with the remainder uniformly small by the polynomial count. For clarity, this local approximation with possibly shrinking disks can be justified by the following distribution argument. On a fixed compact base disk away from \(z=0\), use a smooth cutoff in \(\lambda/L\), one up to \(L\), zero beyond \(2L\), with derivative \(O(1/L)\). The trace is a continuous sum, by finite local Weierstrass charts and continuity of symmetric sums. Its distributional \(\bar\partial\) arises only from the cutoff. We verify that this tends to zero.

On each such base disk the area of the reduced common curve in the product of the disk and \(|\lambda|\le 2L\), using the metric \(|dz|^2+|d\lambda|^2/L^2\), is \(O(L^b)\), increasing the fixed counting exponent \(b\) if necessary **before** choosing \(j\). Indeed (4) with a disk denominator \(D_{4L}\) yields a holomorphic defining multiple in the coordinates \(z,\lambda/L\) on the product \(|z|<\epsilon,\ |\lambda/L|<8\), with log modulus bounded above by \(C L^b\) and bounded below at the origin by a constant. The logarithm has \(L^1\) norm \(O(L^b)\) on compact subsets by the submean estimate for plurisubharmonic functions, or by integration over centered product circles whose mean is at least the origin value. By the Poincaré–Lelong formula and a fixed smooth nonnegative test cutoff equal to one on the desired compact set, this bounds the area of its zero divisor with multiplicities, hence of the reduced subcurve. In the scaled metric the cutoff derivative is bounded. Testing the \(\bar\partial\) of the pushed-down trace against a compactly supported base form, or integrating by parts on the curve normalization, now gives \(O(L^{b-j})\) from the transition annulus, since \(|\lambda^{-j}|\le L^{-j}\). There is no inner boundary term because the curve avoids zero there, and the holomorphic prefactor in (9) is bounded on the test chart. Thus the uniformly convergent traces give a holomorphic sum. The argument is local in the base coordinate, hence applies in \(\xi\).

Every nonempty summand in (9) has strictly positive real part by (8) and the chosen angle, since \(j\) is even and the additional argument in units of \(j\) is \(e^{-x/2}\sin(y/2)\). On the upper horizontal edge every term has strictly positive imaginary part and on the lower edge strictly negative imaginary part, by dominance over the error in (8). Thus
\[
           I(x)=\int_{-\theta}^{\theta}\Re T(x+i y)\,dy\ge0,\qquad
           I'(x)=\Im T(x+i\theta)-\Im T(x-i\theta)\ge0 .
\]
Uniform decay gives \(I(x)\to0\), hence there are no roots on those curves in this open strip. In fact there are no common curves anywhere in \(0<|z|<\epsilon\) after shrinking \(\epsilon\) if needed. As in the projection argument below, the supremum of \(-\log|\lambda|\) on the common curve fibers is subharmonic, with value \(-\infty\) on empty fibers, since at zero frequency (4) is nonzero on the disk. It is already \(-\infty\) on an open subset, so is identically so. The initial disk for this last conclusion can be chosen uniformly for the original angular patch by the zero-frequency estimate. The onset of the empty strip itself did not need to be uniform.

### No moving zero surface in space and frequency

Use spatial charts and real continuation chains of the appendix with the multiplier \(h\). The second family is the first with \(\lambda\) replaced by \(-\lambda\), using its own multiplier \(h(-\lambda)\). For real \(\lambda\) their real spatial zeros coincide, and the multiplied germs extend jointly on the charts being considered. The same holds on charts of the actual fluid independently of the path lemma.

We claim there is no common local hypersurface germ projecting dominantly onto the spatial coordinates on any of these charts. On a connected chart \(X\) take the closed analytic union of the codimension-one components of the simultaneous zero set in \(X\times\mathbb C\). Omit the zero set in \(X\) of the first function at frequency zero, a proper analytic subset by continuation back to the end. On the resulting connected domain the fiber supremum of \(-\log|\lambda|\) on this union is plurisubharmonic or identically minus infinity. Indeed fibers do not contain zero, are discrete, and the supremum is upper semicontinuous and locally bounded above by compactness in bounded parameter disks. At a maximizing root take the Weierstrass cluster there. The average of \(-\log|\lambda|\) over the cluster is pluriharmonic by the product of the roots, giving the submean inequality for the maximum. This also proves the one-variable version used above.

If there were a dominant common hypersurface on any chart, the supremum would not be identically minus infinity. Every nonempty open subchart would then contain a point with a root, projecting locally with an open image by Weierstrass. Propagate this observation backwards on each chain of overlaps to the physical end, and then to charts around any sufficiently distant real free-end patch. This contradicts the preceding conclusion on radial curves. Indeed a common hypersurface passing over a real point in the indicated end patch restricts, with \(\omega\) fixed there, to a nonunit equation in \(z,\lambda\), giving a common curve of (3). An identically vanishing restriction would force the whole radial product to be common zeros, impossible at zero frequency. Thus over a real open end patch the supremum would be minus infinity throughout, impossible by the totally real slice argument in the appendix.

It follows that on each chart the only common hypersurfaces are spatial ones independent of frequency. At a regular point of a reduced equation a nonzero frequency derivative would give a forbidden graph. Otherwise the frequency tangent preserves the regular locus locally, giving product patches, and identity in frequency and then on each irreducible germ gives vanishing for all frequencies there. At a simultaneous real zero which is not such a universal zero there is no common hypersurface germ. For positive real frequency neither spatial function is identically zero by continuation to infinity. Prepare both by Weierstrass in a real spatial axis of finite order for both. Their resultant is nonzero as a holomorphic germ in the remaining two spatial coordinates and frequency, since a common factor would give a common hypersurface. Exclude the discrete set where one chosen nonzero spatial Taylor coefficient of that resultant vanishes in frequency, locally. For every other frequency a smooth real open surface patch of simultaneous zeros in that neighborhood is impossible: its projection in the two base coordinates has finite fibers by preparation, hence rank two somewhere by the constant rank theorem, forcing vanishing of the resultant on an open real set and thus identically in the spatial base. Take a countable subcover of the nonuniversal points and countably many charts. Thus outside a countable set every real open zero patch in any of the charts vanishes at all real frequencies. On the physical fluid alone this conclusion requires no path exclusion.

### From patches to all competitors

Also exclude the polar set of the appended path lemma. Use the countable charts there for real paths, with rational real centers, and the end germs of \(A\). For a good frequency \(k_i\), take any body \(B_i\) realizing the same complete column and put \(G_i=G_{B_i}\). The whole family of \(A\) continues single-valuedly on \(G_i\), since this is true at \(k_i\) and the path lemma transfers all paths and all branch identities. One may first move together along the reference end to a point beyond any chosen bodies. On that exterior the member at \(k_i\) is the actual \(B_i\) field. Given two such bodies at possibly different good frequencies, the families agree on the unbounded common component \(E\). At each point of \(G_i\cap\partial E\), the smooth wall of \(B_j\) has a patch in \(G_i\) with its local fluid side in \(E\). There the continued member at \(k_j\) vanishes by its true trace. By stationarity on the continuation chart the member at \(k_i\) also vanishes. Use this in both directions, without identifying hidden chambers.

Every nonempty component \(W\) of \(G_i\setminus\bar E\) thus has a nonzero Dirichlet mode at \(k_i^2\) given by that true field. Its restriction belongs to \(H^1_0(W)\) by cutting off at small modulus: use a cutoff zero up to \(\epsilon\), one above \(2\epsilon\), with derivative bounded by \(2/\epsilon\), and use the bounded field and gradient up to the smooth own wall, continuity with zero traces at every frontier point, and dominated convergence. Nontriviality follows by continuation to infinity. Sobolev on zero extension and the energy identity give volume at least \(c k_i^{-3}\) with a universal constant.

For each positive integer \(N\), only countably many distinct bodies can occur at good frequencies at most \(N\). The set of pairs of their compact closed materials and compact walls is discrete in the product Hausdorff metric. Otherwise take a sequence of different such bodies converging in this metric to a member of the set. Outside any sufficiently small outward tubular enlargement of that smooth limiting solid the exterior is connected by collar isotopy and belongs to each pair's unbounded common exterior eventually. Compact subsets of the limiting open material lie inside the approximating materials eventually by positive clearance from the walls and convergence of the closed materials. Thus both omitted regions are in an arbitrarily thin fixed collar for late terms. This is impossible since distinct smooth one-sided solids have at least one open protrusion beyond the other's closure and thus a nonempty omitted component of volume at least \(c N^{-3}\). The compact-pair space is second countable by approximation with rational finite sets, proving countability.

For a fixed \(B\ne A\), take one nonempty omitted component of this pair. At any matching frequency the same trace and cutoff reasoning supplies a nonzero Dirichlet mode on this fixed bounded open set. Its spectrum is discrete by compact embedding of \(H^1_0\) by zero extension into a ball. Only countably many frequencies can therefore occur for this \(B\). Taking the countable union over the bodies and bounds \(N\) and adding the polar exclusion proves the assertion.

### Appended continuation argument



# One plane tests all spatial continuation paths and branch coincidences of a fixed smooth scatterer outside a pluripolar set

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any such reference \(A\) without an analyticity or genericity condition on its shape. Only the measurement for a single plane is given. We make a statement about which paths and branches this datum detects, not about the numerical values for other illuminations.

Use one of the following sets of parameters:
* all positive frequencies and real unit directions;
* all directions at **any one prescribed** \(k>0\);
* all positive frequencies for **any one prescribed** \(d\).

For each choice there is an exceptional set \(P_A\), locally pluripolar in its own complexified parameters. It has real parameter measure zero. For the last choice it is polar in frequency. The set may depend on the choice. Fix any experiment outside that exceptional set.

1. Consider the analytic total-field germ at a fixed real point on the free end, determined by the single full complex column and the given plane. Along **every** spatial path from there in \(\mathbb C^3\) on which this germ continues, the germs for **all** the parameters in the chosen set continue. For any two such paths with the same endpoint, equality of the two resulting germs for the one experiment implies equality for every parameter. Both assertions are equivalences if stated as a test against the entire family, since the experiment belongs to it. They include arbitrary real paths, paths through zeros and all sheets reachable from the specified germ. On each lifted chart there is joint holomorphic dependence, with continuation to all complexified parameters after multiplication by one scalar entire pole-clearing factor in frequency. This factor can be chosen nonzero on the entire real frequency axis. No finite complexity or prescribed list of paths is required.
2. For either choice allowing variation of direction, the conclusions include incident angular distributions of every finite order at each available positive frequency. For the full parameter choice they include **all exterior harmonic Dirichlet responses to harmonic polynomial incidence** at frequency zero, using decaying scattered solutions. The fixed-direction varying-frequency choice also includes the capacitary experiment with incident constant one at zero. Coincidence of branches always refers to the corresponding family member on the two paths.
3. In particular if any original \(B\) matches this one column, the entire indicated family for \(A\) admits single-valued continuation from the free end throughout \(G_B\). In any hidden common-fluid chamber, agreement of the physical fields of this experiment is equivalent to agreement throughout that chamber of the two continuations of every family member of \(A\), one via \(G_A\), one via \(G_B\). There is **no** assertion of a zero trace of the other family members on \(B\).
4. Simultaneously at all real centers, the smallest exterior-ball continuation radii read from this one column equal the suprema of those radii for the family, allowing the auxiliary incidences of item 2 in the suprema. In particular the profile of radii for a fixed solid is the same outside a locally pluripolar exception in the chosen parameters. Likewise, for every connected real open set containing the end, single-valued continuation from infinity for this one experiment is equivalent to single-valued continuation for the whole family there.

This is conditional on the stated parameter exclusion, which is not imposed in the original CB problem. The result does not prove that one of the two obstacles in a hypothetical collision can be treated as generic at the prescribed experiment.

## Proof

### A continuation lemma for holomorphic families

Let \(M\) be a connected second countable complex manifold on which every bounded-above plurisubharmonic function is constant (allow also the identically minus infinity function). Consider a scalar function jointly holomorphic on \(M\times V\), with \(V\) a connected spatial neighborhood in complex Euclidean space, with a fixed spatial base point. We show that outside one locally pluripolar set of parameters, the corresponding spatial germ tests all continuable paths and all germ coincidences for the entire family.

First work at a point \(z_0\) of any already constructed common spatial chart, with a polydisk of fixed radius \(r_0>0\) there for **all** parameters and joint holomorphy. Take the homogeneous Taylor polynomials \(P_j(\lambda,h)\) of degree \(j\) in \(h=z-z_0\), with parameter \(\lambda\in M\). Put
\[
         u_j(\lambda)=j^{-1}\log\max_{\|h\|_\infty\le1}
                              |P_j(\lambda,h)|,\qquad j\ge1 ,
\]
with \(\log 0=-\infty\). These are plurisubharmonic by the submean inequality for a maximizing vector and upper semicontinuity. Cauchy estimates on compact parameter neighborhoods give local uniform upper bounds and
\[
             \limsup_j u_j \ \le\ -\log r_0
\]
locally in the sense of upper regularization of the limiting tails. Indeed for every smaller radius \(r\) one has \(u_j\le-\log r+(\log C)/j\) on each compact neighborhood by one-variable Cauchy along \(h\).

Let \(w_N=(\sup_{j\ge N}u_j)^*\) be the upper semicontinuous regularization. By the plurisubharmonic envelope theorem and the Bedford–Taylor theorem that negligible sets are pluripolar (e.g. Błocki, Theorem 3.1.2, https://academicweb.nd.edu/~jdiller/teaching/archive/spring11_80380/blocki1.pdf ), \(w_N\) is plurisubharmonic and equals the unregularized supremum off a locally pluripolar set. An identically minus infinity tail is harmless. These are local statements on coordinate balls, and we use the usual countable-union property of locally pluripolar sets there. The decreasing limit is plurisubharmonic or identically minus infinity and bounded above by \(-\log r_0\), so is a constant \(w\) on \(M\). Thus everywhere
\[
                       \limsup_j u_j\le w ,
\]
with equality off one locally pluripolar set. For every \(b>w\) and compact parameter set, all tails are eventually bounded by \(b\) there, by compactness and the decreasing upper semicontinuous \(w_N\). This also works for every finite \(b\) when \(w=-\infty\). Consequently the series converges normally jointly on \(M\) times the open polydisk of radius \(R=\exp(-w)\), possibly infinite, on all compact subsets. Off the exception this is the exact polydisk Taylor radius. Indeed any holomorphic extension to a larger concentric polydisk would contradict the Taylor growth formula by Cauchy's estimate. In particular the disk for all parameters extends as far as the disk for one parameter off the exception.

Now choose the initial common polydisk about the base point small enough to lie in \(V\). At every point with rational real and imaginary coordinates in that disk apply the preceding step. Make a new chart for each rational radius less than its common Taylor radius, keeping the history of the chart even when two polydisks intersect. Repeat over all finite generations. This is a countable collection with a countable union of exceptions. For every pair of charts with nonempty intersection, either the jointly holomorphic functions agree on the intersection for all parameters, or the set of parameters at which their spatial functions agree on it is contained in a proper analytic zero set. Indeed choose a fixed point of the intersection at which the difference is not identically zero in the parameter. Exclude those zero sets too. Polydisk intersections are connected, so agreement of spatial germs anywhere in one suffices.

This construction sees every path of the one tested member outside the resulting exception. For details, a continuation along a compact path interval is represented by successive spatial functions on finitely many open neighborhoods of successive subarcs, agreeing near their successive transition points. Subdivide further so that each subarc has diameter much smaller than its distance to the complement of its representing neighborhood, which is possible by compactness and uniform continuity. Starting with the initial chart, take a rational center in it arbitrarily near the initial path point in the overlap of agreement. The tested member has its Taylor disk there at least up to the distance to the complement of the next representing neighborhood. Hence a rational radius large enough to contain the subarc with margin, and small enough to stay in that neighborhood, occurs in the next generation. The chart agrees with the tested function along that subarc by Taylor identity. At its endpoint repeat using a nearby rational center in the overlap of agreement. This yields a simultaneous continuation through the final point. The same procedure for a second path uses the comparison of endpoint charts already made, and detects germ equality. This proves the lemma. All arguments concern spatial analytic elements, without global single-valued assumptions.

### An entire parameter space for the physical germ

Use \(M=\mathbb C\times\mathcal Q\), \(\mathcal Q=\{d\in\mathbb C^3:d\cdot d=1\}\), or \(\mathcal Q\) or \(\mathbb C\) for the two restricted choices. These have the Liouville property of the lemma. On each complex frequency line this follows by the subharmonic Liouville theorem. On the smooth connected affine quadric use the complex rotation flows \(d\mapsto\exp(tS)d\) for arbitrary complex skew-symmetric matrices \(S\), entire in \(t\in\mathbb C\). A bounded-above plurisubharmonic function is constant along each flow. The tangent vectors span since for \(b\cdot d=0\) one can use \(S=b d^t-d b^t\). The flow orbits are therefore open and the quadric is connected, so constancy follows.

We give details of the fixed spatial neighborhood for these unbounded parameter spaces. On the true wall use the outgoing kernel \(\Phi_k(x,y)=e^{ik|x-y|}/(4\pi|x-y|)\), with the Laplace kernel at zero, and take the combined double layer minus \(i\) times the single layer, using the normal into the fluid. The exterior trace is \(\tfrac12 I+K_k-i S_k\) in the usual double and single layer notation. On a smooth compact surface the last two terms are compact on continuous densities and depend holomorphically in operator norm on all complex \(k\). For instance off the diagonal this is immediate, and both kernels are bounded on compact frequency sets by \(C/|x-y|\) on the surface, using the quadratic vanishing of the normal chord for the double layer. Uniform smallness of the deleted diagonal part gives the assertions by approximation. We use the classical smooth-surface layer jump formulas and elliptic regularity for the Dirichlet problem. For the homogeneous integral equation the density is smooth by the order-minus-one smoothing of the two surface operators on a smooth surface, or by the standard weakly singular layer bootstrap. At real nonzero \(k\) the zero exterior trace gives a zero exterior field by uniqueness, with incoming uniqueness at negative \(k\), and at zero use decay and harmonic uniqueness. The interior trace is then minus the density and the interior normal derivative is \(i\) times that trace by the jump formulas. The imaginary part of Green's identity gives zero interior trace, so the density vanishes. The Fredholm alternative gives invertibility at every real \(k\), including zero.

By analytic Fredholm theory the inverse is meromorphic in the whole frequency plane with poles in a discrete set, of finite order at each pole. Choose an entire multiplier \(h(k)\) by the Weierstrass product theorem with zeros precisely there, of sufficient orders. It is nonzero on the real axis. The boundary data \(-e^{ikd\cdot y}\) are jointly holomorphic with values in continuous functions on the wall. Thus the densities multiplied by \(h(k)\) are jointly holomorphic on all \(M\). Near any fixed real free-end point, the complex distance roots to the whole wall have single-valued determinations positive on the real part of a sufficiently small common polydisk. The integral, plus the multiplied incident term, gives the required joint holomorphic function there. This works without any bound on the growth of the inverse as \(k\) tends to complex infinity. The physical parameter spaces are maximally totally real analytic submanifolds of these complex parameter spaces. Locally pluripolar sets meet them in measure zero. One can see this by straightening such a submanifold by holomorphic coordinates, then using one-variable polarity on real intervals and induction by slices: if a plurisubharmonic function is \(-\infty\) on a set of positive real measure, a positive measure of real base slices have positive length, hence are identically \(-\infty\) in the last complex variable; then for each fixed last complex coordinate apply induction. Use a countable local cover.

Apply the lemma and divide by \(h(k)\) at the real parameters. This proves item 1. In fact the multiplied family on the continued charts still satisfies the corresponding Helmholtz equation by analytic identity. Adding or subtracting an entire incident field does not affect paths or agreement of branches of any particular member.

### Auxiliary solutions and competitors

A distribution on the compact real sphere may act on the holomorphic family in direction on every common chart at any available real frequency, by derivative estimates on compact sets. The resulting continuations agree on all required overlaps and start as the true linear scattering response by the integral equation. For the full parameter choice let \(Y_m\) be any spherical harmonic of degree \(m\). Integrate the incidence with density \(Y_m(d)\) and take the coefficient of \(k^m\) at zero. This gives a nonzero constant multiple of the solid harmonic \(|x|^mY_m(\hat x)\) for \(Y_m\ne0\), by the spherical plane expansion or the harmonic addition formula. All lower coefficients vanish by orthogonality. The density of this integrated scattering solution likewise vanishes through degree \(m-1\) since the inverse is holomorphic at zero. Thus its coefficient of degree \(m\) is precisely the decaying Laplace scattered solution for that harmonic polynomial incidence, with the same constant multiple, directly by the zero-frequency layer formula. These coefficients exist on every continued chart by joint holomorphy and \(h(0)\ne0\). Harmonic polynomials are sums of such solid harmonics. For a fixed direction evaluation at zero directly gives the constant incidence. This proves item 2.

If \(B\) gives the tested column, the germ continues single-valuedly through \(G_B\) by Rellich and the true solution there. Every path in that connected open set from the free end has a spatial analytic continuation by interior analyticity. If needed, move the base point to a larger real radius along the fixed free end of \(A\), beyond both bodies, using that same initial path in all comparisons. The lemma gives the continuation of the entire family on \(G_B\) and path independence, since the tested germ has both properties. In any component of \(G_A\cap G_B\) compare paths through the two exteriors to an interior point. Apply the coincidence statement and unique continuation on that component. There is no use of connectivity of the common fluid. The same reasoning applies to every connected open set containing the end, including each strict exterior of a closed ball, even if chosen after the experiment. The infimum of the radii of these exteriors agrees with the supremum of the family infima: first the tested member belongs to the family, and every radius strictly larger than its infimum works simultaneously by restriction and the lemma. This proves items 3 and 4.

