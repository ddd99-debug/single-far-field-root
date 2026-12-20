# An exponential angular trace test for the full complex meridian product

## Statement

Let \(C\) be a bounded connected smooth open solid in \(\mathbb R^3\) with compact connected complete embedded one-sided boundary and connected exterior, rotational about an axis it meets. Use coordinates with that axis vertical, signed meridian radius \(r\), height \(z\), and azimuth \(t\). Write \(K\) for the closed signed meridian section in \(a=r+iz\), so it is a smooth Jordan disk with \(-\bar K=K\), and set \(E=\mathbb C\setminus K,\ E'=\bar E\). Let \(b=r-iz\). Choose an interior point on the axis of height \(z_0\).

Let \(s\) be a Helmholtz solution at any fixed \(k>0\) in the real exterior of \(C\), smooth to the boundary and outgoing in the Sommerfeld sense. Use the angular projections
\[
       s_m(x)=\frac1{2\pi}\int_0^{2\pi} e^{-im\gamma}s(R_\gamma x)\,d\gamma,
                         \qquad m\in\mathbb Z,
\]
where \(R_\gamma\) is rotation about the axis. There is a finite \(\Lambda(K)\ge0\), depending only on the meridian geometry, such that if
\[
           \|s_m\|_{L^2(\partial C)}\le M e^{-\sigma |m|},
                       \qquad \sigma>\Lambda(K),                      \tag{1}
\]
then the continued pair \((s,\bar s)\), continuing the physical conjugate holomorphically, is holomorphic on
\[
        a\in E,\qquad b\in E',\qquad \xi^2=(a-iz_0)(b+iz_0),\qquad
                         |\Im t|<\sigma-\Lambda(K).                   \tag{2}
\]
The physical values have \(b=\bar a,\ \xi>0\) and \(t\) real. The pair is smooth from inside to the finite closed product, including all corners and the complex axis \(a+b=0\), locally uniformly on the strip, with all derivatives. The sum of the two determinations is entire in the Cartesian target, composed with the cylindrical map. For both moduli sufficiently large the two markings are the two distance signs in the continued exterior Green representation with the same distance determination in the outgoing and incoming entries.

If \(\overline C\) is a union of closed balls with centers on the axis we can take \(\Lambda(K)=0\), with no restriction on the number of contacts of those balls. In general an explicit nonoptimal choice is given below. No power of the frequency or factorial in the angular index is required in (1).

For a physical total at the prescribed unit plane \(e^{ikd\cdot x}\), the statement applies to a continued scattered field and one then adds the opposite planes, unchanged on both markings. There is no implication that an arbitrary column has such a core or trace. No boundary condition on \(C\) is imposed.

## Proof

### 1. Uniform estimates for the real modes

A connected rotational wall meeting the axis has interval quotient with endpoints the two poles: away from the axis use transversality to the angular orbits, and at the poles use smooth invariant graphs over the horizontal tangent plane. Reflecting the interval gives the signed meridian oval, bounding the material disk.

Fix any \(\sigma'<\sigma\), positive. For any fixed \(p\), on every bounded closed exterior collar the \(C^p\) norms of \(s_m\) are at most \(C_{p,\sigma'} e^{-\sigma' |m|}\). Indeed all boundary Sobolev norms of the projections are uniformly bounded for each index of regularity by smoothness and rotation. Interpolate between (1) and a sufficiently high such norm to obtain any fixed finite Sobolev norm with exponent \(\sigma'\). Use the standard exterior Dirichlet solution estimate at fixed positive frequency and Sobolev embedding on a bounded collar. To recall why the continuity used here holds, the smooth exterior Dirichlet problem is uniquely solvable for all smooth boundary data, e.g. by the usual combined field method. Its map into \(C^\infty\) on compact exterior sets up to the boundary has closed graph: a convergent sequence of solutions has the limiting trace and equation, and the outgoing property persists by passing to the limit in the exterior Green representation on a fixed enclosing sphere. Fréchet closed graph continuity gives each output seminorm bounded by finitely many smooth boundary seminorms, hence by one finite Sobolev norm. The projections solve exactly this problem by rotational covariance. The incoming conjugate modes obey the same estimates.

For any integer \(N\) extend \(s_m\) across the wall to a \(C^{N+3}\) function on real space with the same estimates on compact sets for the derivatives through this order. Take a fixed finite reflection construction in a normal collar. In the inside distance \(h\) use a linear combination of values at exterior distances \(jh,\ j=1,\ldots,N+4\), whose constants match the derivatives through order \(N+3\) by the Vandermonde system for the nodes \(-j\), then cut off inside. This construction commutes with rotations. The negative Helmholtz operator on the extension gives a compact density supported in \(\overline C\) with the same character, bounded by
\[
                C_{N,\sigma'} e^{-\sigma'|m|}\delta^N,\qquad
                      \delta=\operatorname{dist}(y,\partial C)
                                                                        \tag{3}
\]
inside \(C\), by Taylor's formula and the zero exterior source. By whole-space outgoing uniqueness its volume potential recovers the mode. Use the incoming version for the other entry. These choices may depend on \(N\). The analytic continuations of the exterior germ will be unique on the connected cover (2).

Write the source as \((u\cos\phi,u\sin\phi,h)\), \(u\ge0\). Along its ring, after removing \(e^{imt}\), the kernel to be integrated for a single angular mode uses \(e^{im\theta}\) with \(\theta=\phi-t\) on the real problem. The squared distance is
\[
 Q=r^2+(z-h)^2+u^2-2ru\cos\theta
     =\tfrac12(A+B)+\tfrac12(A-B)\cos\theta ,
\]
\[
   A=(a-u-ih)(b-u+ih),\qquad B=(a+u-ih)(b+u+ih).
\]
Thus \(A-B=-2u(a+b)\). The cosine part of the outgoing or incoming kernel is \(\cos(k\sqrt Q)/(4\pi\sqrt Q)\); the remainder is entire in \(Q\) and independent of the sign of the square root. We must estimate the angular averages of the former part. The entire part with real angular contour is bounded on bounded target sets including every fixed derivative, independently of \(m\). The factor \(e^{imt}\) will be restored at the end.

### 2. Markings of individual ring integrals

Initially stay off \(a+b=0\) and take a source point interior to the section with \(u>0\). In \(\zeta=e^{i\theta}\) the roots of \(Q=0\) are distinct in \(\mathbb C^*\), since \(A,B,A-B\ne0\). Along a target path transport the initial unit circle by deformations avoiding both punctures and zero, carrying the square root along it. Such transport follows by subdivision and small disk isotopies moving the two distinct punctures. Locally the transported contour can be fixed, giving a holomorphic integral. On a compact path the same contour choices work in a neighborhood of the given source. At \(u=0\) the real angular contour works all along the path, uniformly also for sufficiently small nearby positive radii, because \(Q\) then tends to a nonvanishing angle-independent value. These arguments apply also to sources in the closed section if the target path is interior to the open product.

Consider a closed path based at a physical signed meridian point of nonzero radius in the open exterior. At return, comparison of the transported lifted loop with the initial one or its negative is locally constant as a homotopy comparison in the punctured square-root surface when the positive-radius source varies. Indeed locally trivialize the punctures by the disk isotopies, lifting the trivialization continuously with the square root; both loop families vary continuously. At the physical base the real contour has no puncture for any source. For sources close to an axis source one of the two comparisons gives homotopy by the unchanged real contour, and the sign is exactly that at the axis source by continuation. The positive-radius section is connected with the axial segment in its closure, and the sign along that segment is constant. Thus the same comparison holds for every source, with sign recorded by \(\xi\). The factor \(\zeta^m\) is single-valued on the punctured plane. The same argument works on an arrival path to the complex axis: at a point \(a+b=0\) one has \(A=B\ne0\), uniformly on the compact source section for this interior target. Near the point the real contour works for all sources. Compare at a nearby off-axis point of the arrival path with that contour and either sign. For small source radius the unchanged contour works along the compact path. Again comparison extends to the connected positive-radius section; a continuous choice of root on the comparison contour is available by continuity from the axis target where \(Q\) is angle independent and nonzero on the source disk. This proves extension across the complex axis with the same marking. The open product minus the complex axis is connected by paths, as is its two-sheeted cover since one coordinate can loop around the section. This gives the required ring germs independently of any singular limit.

We shall use in particular that on compact subsets of the open target product, including near its diagonal \(a+b=0\), the fixed-order ring moments used below are bounded uniformly over the closed source section. This follows from the preceding compact path construction and finite covering in the source and target variables. A uniform bound in large angular order on such compact subsets alone would not settle the closed-side problem.

### 3. When the endpoint squares are nearly equal

Use \(x=a,\ y=-b\), so \(x,y\in E\), and \(P=u+ih,\ P^*=-u+ih\). Write
\[
   H=\max(|A|,|B|),\quad \ell=2u,\quad
   |A-B|=\ell |x-y|,\quad |B|=|x-P^*||y-P|.
\]
The distance in (3) is the planar depth of \(P\) in the signed section and also of \(P^*\), by minimization in azimuth. Thus \(H\ge\delta^2\).

Choose \(C_0\ge1\) with these geometric properties:
1. Points \(x,y\) of \(E\) admit a joining path there of length at most \(C_0|x-y|\).
2. From either \(x\) there is a path to infinity along which the distance to any \(Q_0\in K\) is at least \(|x-Q_0|/C_0\).

Such constants exist by the exterior conformal map onto the exterior of the unit disk, normalized at infinity. It and its inverse are globally bi-Lipschitz in Euclidean distances on the finite closures. Indeed their derivatives and inverse derivatives are nonzero and bounded up to the smooth boundary (smooth Green function regularity, Hopf's lemma and harmonic conjugates). Local bi-Lipschitz bounds in smooth boundary charts and compactness handle bounded pairs by injectivity. At infinity use the linear term plus constant and convergent negative-power series, which is Lipschitz with arbitrarily small constant on sufficiently large pairs by factoring the differences of reciprocal powers. A bounded point and a far point follow directly from linear growth. In the disk exterior detour along a slightly enlarged circle for a chord crossing the unit disk, giving the first bound. For the second take inverse images of radial rays. The displacement from the initial point of a ray at a later radius is bounded by a fixed multiple of the later physical distance to \(K\). The triangle inequality gives the stated lower bound.

Set
\[
   T=128 C_0,\qquad \epsilon=\frac1{1024 C_0(T+1)^2},
      \qquad \Lambda(K)=\log(64/\epsilon).                            \tag{4}
\]
For \(u>0\) suppose \(|A-B|<\epsilon H\). We claim there is a deformation of \((x,y)\) in \(E\times E\) to the diagonal keeping \(|A-B|/|B|<1/2\) for this particular ring. At the start, writing \(p=|x-P^*|,\ q=|y-P|,\ d=|x-y|\), we have \(\ell d/(pq)<2\epsilon\).

If \(\min(p,q)\le T\ell\), the larger of \(p,q\) is at most \((T+1)\ell+d\). Thus
\[
 d/\ell\le2\epsilon T(T+1+d/\ell),\qquad
 d/\min(p,q)\le 2\epsilon(T+1+d/\ell)\le4\epsilon(T+1).
\]
Move \(x\) to \(y\) along the short path of property 1. The new \(p\) is at least \(p-C_0d\ge p/2\), and the distance to \(y\) is at most \(C_0d\), proving the claim. Otherwise send both points out along property 2 paths to a sufficiently large common circle and join them there. Throughout, \(p,q\ge T\ell/C_0\), making the ratio at most \(2C_0/T+(C_0/T)^2\) by the triangle inequality. This proves the claim in both cases.

The real angular contour is therefore valid throughout such a deformation since \(Q\) differs from \(B\) by at most \(|A-B|\) on it. At the diagonal it gives the actual ring value up to sign by Section 2. Continuing back **for this ring** shows the real contour with one sign gives the continued germ at the starting point. This argument avoids inferring the correct cycle just from closeness of the two endpoint values. It applies independently of the target path originally used. At \(u=0\) no deformation is needed. Since \(|Q|\ge |B|/2\ge c\delta^2\), the cosine kernel averages including every fixed number of target derivatives are bounded on bounded target sets by \(C_p(1+\delta^{-1})^{N_p}\) uniformly in \(m\), by differentiating at a fixed real contour. Near closed target faces the same conclusions for interior sources follow by limits or the same argument with a margin.

### 4. A mode bound on the rest of the product

Now take \(|A-B|\ge\epsilon H\) for an interior source and first work at open target points. Put \(D=A-B\) and let \(M_j\) be the continued **unmodulated** angular average of \(Q^{j-1/2}\), using the same root, with normalized angular measure. We record the estimates since bounding a deformed contour for each point separately could incur arbitrary losses in \(m\).

Off \(D=0\), integration of the derivative of \(\sin\theta\, Q^{j-1/2}\) on the initial physical circle and continuation give
\[
 M_{-1}=M_1/(AB),\qquad
 (2j+1) M_{j+1}=2j(A+B)M_j-(2j-1)AB M_{j-1}\quad(j\ge1).
\]
Writing \(dQ=Q\,dD/D+dA-A\,dD/D\) yields
\[
 \begin{split}
 2dM_1&=M_1\,dD/D+M_0(dA-A\,dD/D),\\
 2dM_0&=-M_0\,dD/D+(M_1/A)(dD/D-dB/B).
 \end{split}
\]
Hence the linear system for \((M_0,M_1/A)\) costs at most a fixed constant times
\(
 |dA/A|+|dB/B|+|dD/D|
\)
in norm.

To bound its solutions on bounded target sets, flow **both** \(x,y\) in \(E\) by the same smooth ambient vector field which equals the unit exterior normal along the short normal collar and is cut off outside a larger collar. Choose a fixed small positive time \(s_0\). At time \(0<s\le s_0\) both distances to the section are at least \(c s\) by the collar coordinates (take the field a nonnegative multiple of the normal in the larger collar). Thus every linear factor of \(A,B\) is at least \(c s+\delta\) in modulus, by the segment crossing the section boundary; speeds are bounded. Also \(|dD/D|\) per unit time is bounded uniformly, since \(D\) is a fixed nonzero source factor times \(x-y\) up to sign, and the vector field is Lipschitz. Distinct points stay distinct. At time \(s_0\) we have the uniform compact interior estimate of Section 2 even close to the diagonal and for small \(u\). Integrating the linear system back gives a bound \(C(1+\delta^{-1})^N\) for \(M_0,M_1/A\). At the original point, \(|A|,|B|\ge\delta^2\) and \(|D|\ge\epsilon\delta^2\), so repeated differentiation of the rational linear system gives the same type of bound for every fixed derivative, with its own constants and power. No inverse power of source radius independent of these depth bounds is used.

Fix a target and treat its value \(H\) as a **constant** during local differentiation. Put \(\widetilde M_j=M_j/H^j\). For each fixed derivative order \(p\), at that point
\[
                 |\partial^{\le p}\widetilde M_j|
                     \le C_p (1+\delta^{-1})^{N_p}4^j .               \tag{5}
\]
Indeed the two coefficients in the normalized recurrence have moduli at most \(2,1\) and their fixed derivatives cost only powers of \(1+\delta^{-1}\). The initial two bounds follow from the system using \(H\ge\delta^2\). Induct on the number of derivatives and then on \(j\); the top-order terms cost the fraction \(2/4+1/16<1\) of the next bound, and the lower-order terms fit by increasing constants and powers. Here \(\partial^{\le p}\) means any \(a,b\) derivative of total order at most \(p\).

By reflection of the initial real angular integral the exponential modulation can be replaced by \(\cos(m\theta)\), and this equality continues. With \(L=|m|\), write
\[
               \cos(m\theta)=T_L\left(\frac{2H w-A-B}{D}\right),
                         \qquad w=Q/H ,
\]
where \(T_L\) is the Chebyshev polynomial. Its coefficient sum in its own variable is at most \(3^L\) in absolute values by the three-term recurrence. The polynomial norm \(\sum|c_i|4^i\) in \(w\) is submultiplicative. The affine argument has this norm at most \(10/\epsilon\) and its positive fixed derivatives, keeping \(w,H\) formal and constant, cost at most fixed powers of \(1+\delta^{-1}\). By the product rule the polynomial after substitution therefore has norm, also for any such derivative of order at most \(p\),
\[
          C_p(1+\delta^{-1})^{N_p}(1+L)^p(30/\epsilon)^L .             \tag{6}
\]
For clarity the coefficient derivatives in this bound are taken before inserting the moments for \(w^i\). Multiplying the polynomial by \(Q^{j-1/2}\) and averaging uses precisely \(H^j\widetilde M_{j+i}\) on the term \(w^i\). Consequently (5) and (6) bound the modulated moment and its fixed derivatives by
\[
             C_p(1+\delta^{-1})^{N_p} (64/\epsilon)^L (4H)^j .
\]
The polynomial loss in \(L\) is absorbed by the fixed extra exponential. The argument is pointwise at any target, with constants uniform on bounded sets. Sum against \((-k^2)^j/(2j)!\) for the cosine series, normally convergent there for each interior source. The series indeed represents the continued germ by uniform convergence on each fixed transported contour with finite target parameters. Together with Section 3 we obtain the required mode bound on all bounded target sets of the open product.

For a fixed interior ring all these germs have smooth limits up to the closed sides and corners. To see this directly one may slightly enlarge the target domain for the individual ring, keeping \(A,B\ne0\). Off the diagonal the two punctures remain distinct and the germ extends locally by the same contour transport. In a small product chart at a diagonal limit Section 3 applies, since for that fixed source \(A=B\ne0\) at the limit; the real contour gives a holomorphic germ there with a consistent sign on the adjacent connected product chart. The depth estimates hence pass to the limits.

### 5. Summation, and the improvement for ball unions

On compact azimuth subsets \(|\Im t|\le\tau<\sigma-\Lambda(K)\), choose \(\sigma'\) with \(\tau+\Lambda(K)<\sigma'<\sigma\). For any desired finite number of derivatives choose \(N\) in (3) larger than the corresponding depth powers in the ring estimates. After restoring \(e^{imt}\), the integral and its derivatives on bounded target sets are bounded by a constant times
\[
              (1+|m|)^p\exp\big(-(\sigma'-\Lambda(K)-\tau)|m|\big),
\]
enlarging the fixed polynomial for transverse differentiations if needed. Dominated convergence gives closed-product smoothness to the requested order for each mode. The absolutely convergent sum is holomorphic inside and has continuous one-sided derivatives to that order on the finite closure. It agrees on the physical slice with the real angular Fourier series. For different orders the results agree by holomorphic identity from real open meridian and azimuth patches, which are totally real of maximal dimension, and then by continuity. This proves (2) and all the regularity assertions.

If the core is a union of axial balls the real angular contour suffices **throughout** for each interior source. Indeed for real target azimuth the characteristic circle in real space has the meridian diameter with ends represented by \(a,\bar b\) in the signed section. For any axial center the squared distance on the circle interpolates between the endpoint values with weights \((1\pm\cos\gamma)/2\), by parameterizing from one end with angular distance \(\gamma\): the perpendicular diameter is normal to the plane containing both endpoints and the center. This also covers coincident endpoints by a singleton. Thus every open-product circle avoids \(\bar C\), and at closed sides all circles avoid the open material. The root determination along open-product paths can be taken on the real source contour, so no large angular factor occurs. For a real source of depth \(\delta\) we have \(|(Z-y)^2|\ge\delta^2\) there, where \(Z\) is the complex Cartesian target at real azimuth. In fact the modulus is the product of distances to the nearest and farthest points of the circle (resolve along the imaginary axis of the target vector and its orthogonal plane). Each is at least the depth. This gives all fixed derivative bounds by powers of \(1+\delta^{-1}\), independently of \(m\), before restoration of the angular factor. It suffices to compute the mode at azimuth zero and restore that factor even for complex azimuth. The same summation works with \(\Lambda(K)=0\).

Finally, take the exterior Green representation on a fixed enclosing sphere centered on the axis at the coordinate origin. For both moduli sufficiently large the squared distance to every source on the sphere differs from \(ab\) by at most \(C(1+|a|+|b|)\) on the strip, by boundedness of the trigonometric functions there. Both root signs are then regular and the representation continues by these signs from the real end, including the source normal derivatives. The marked cover of that large product is connected since a loop of one variable switches the sign. Hence by identity these give exactly the recovered pair with both signs. Adding the two values cancels the cosine over distance, leaving only terms entire in the Cartesian target, also after source differentiation. Continue this unmarked sum by identity throughout the product and take limits. This completes the proof.

