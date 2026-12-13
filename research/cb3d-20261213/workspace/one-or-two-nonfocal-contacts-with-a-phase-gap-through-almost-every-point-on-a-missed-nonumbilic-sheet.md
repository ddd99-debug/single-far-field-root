# One or two regular contacts through almost every point of a missed nonumbilic sheet

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0,d\in S^2\), and any original solid \(A\). Suppose that in \(G_A\) the physical total vanishes on a relatively open smooth real surface \(B_0\) with nonvanishing gradient. For example an exposed rival patch in the own fluid gives such sheets on its regular part by exterior equality, Rellich's theorem and boundary Cauchy uniqueness. Write \(U^+=U_A,\ U^-=\overline{U_A}\) on the real fluid and use holomorphic continuations of these two fields together. Write \(N=\nabla U^+\), \(Q_x(Z)=(Z-x)^2\) with bilinear squares, and \(\mathcal C_Z=\{x\in\mathbb R^3:Q_x(Z)=0\}\).

On the locus of distinct principal curvatures of \(B_0\) there is an open subset of full relative area with the following property. Near each of its points \(x\) there is a bi-Lipschitz family of true terminal targets \(Z\), parametrized by the two coordinates of \(x\) and a real parameter in an interval. Its circles pass through \(x\) transversely to \(B_0\), avoid the open material and touch \(\partial A\). They are reached on common holomorphic zero hypersurfaces continuing the real zero germ along targets with circles missing the closed material, with both fields marked from the real side. For almost every parameter triple, hence for almost every \(x\) and almost every remaining parameter in such charts, all the following hold.
* There are **one or two** touching points on \(\partial A\), each with strictly positive second variation of signed exterior distance on the circle.
* At each one, say \(y\), write \(Z=y+\lambda w,\ w=\nu_A(y)+iv\), with \(\nu_A\) pointing out of the material and \(v\) a real unit tangent. Then \(w\cdot N\ne0\), \(q_A(y)=\partial_{\nu_A}U_A(y)\ne0\), and the true one-sided ruling derivatives satisfy
\[
             \rho=\frac{w\cdot\nabla U^-}{w\cdot N},\qquad
                       0<|\rho|\ne 1 .
\]
In particular their vector is independent over \(\mathbb C\) of the conormal pair at each touching point. Also
\[
                       N\cdot(Z-x)\ne0.                              \tag{1}
\]
* At two contacts the two complex covectors \(w_j\cdot dZ\) restrict on \(\ker N\) to positive real multiples of each other. Here \(\ker N\) means the complex orthogonal complement for the bilinear dot product.

Moreover in any smaller open portion of the nonumbilic sheet there is a smooth three-dimensional open family of the above type with constant contact count, on which the conclusions hold everywhere. Each contact projects locally diffeomorphically to an open set of wall frames \((y,v)\). In the two-contact case the map between the two open frame sets preserves the contact planes \(\ker(v\cdot dy)\). The modulus gap can be taken uniform on smaller patches. This is a necessary condition for a missed sheet, not a proof that no such sheet exists. It uses no convexity or absence of hidden fluid components.

## Proof

The transverse-family step below incorporates the cone argument of native Proposition 289. We add regularity tests at the first terminal, analysis of both focal and ruling-tangent losses, and a simultaneous conclusion at the source contacts.

### 1. The physical side and nonvanishing tests

For a nonreal target \(Z=X+iV\) the characteristic circle has center \(X\), radius \(|V|\), and plane perpendicular to \(V\). At a real target take the singleton. Use the cover reached from the real end along targets whose circles avoid \(\bar A\). Continue both fields using the same simultaneous square roots over the material, initially positive on real points. A single root at any one \(c\in A\) specifies the marking at every target of this cover by connectedness. The following formulas also justify all limiting jets used here.

Extend the scattered term smoothly to the real interior, matching its exterior jets. For example in an inward collar sum the Taylor monomials in the normal coordinate with smooth cutoffs equal to one at zero and of radii decreasing fast enough for \(C^{j-1}\) norm below \(2^{-j}\) at degree \(j\ge1\), and cut off farther inside. Its negative Helmholtz residual \(g\) is supported in \(\bar A\) and flat on the wall. By whole-space radiation uniqueness the fields are the two planes plus volume potentials with densities \(g,\bar g\) and kernels \(\exp(\pm ik\sqrt{Q_y})/(4\pi\sqrt{Q_y})\). Along the cover, \(Q_y\ne0\) for \(y\in\bar A\), and for interior sources
\[
                |Q_y|\ge\operatorname{dist}(y,\partial A)^2 .
\]
Indeed the product of the largest and smallest distances to the circle from \(y\) is \(|Q_y|\), by squaring and maximizing and minimizing the scalar product with the radial vector in the circle plane. On any bounded target set every fixed jet of the kernels thus costs at most inverse powers of the wall distance. At limits the circle still avoids the open material, and the marked roots at all interior points have continuous limits by continuation along fixed paths in the interior from \(c\). Flatness and domination give continuous limiting jets of all orders, including at multiple and focal contacts. On the free set the cover is locally finite over the base, as the root assignments persist on neighborhoods by compactness and the sign at \(c\). We always keep that root at limits.

There is a uniform rolling radius \(\delta>0\) such that \(\bar A\) is the closed \(\delta\)-neighborhood of \(K_\delta=\{c\in A:\operatorname{dist}(c,\partial A)\ge\delta\}\), by the smooth compact normal collar. Put \(s=\operatorname{dist}(\mathcal C_Z,\bar A)\). On the free domain and at contacts
\[
 -\log(1+s/\delta)
  =\max_{c\in K_\delta,\ n,v\ {\rm real\ orthonormal}}
         \log\left|\frac{\delta(n+iv)\cdot(Z-c)}{Q_c(Z)}\right|.        \tag{4}
\]
In fact the minimum distance to \(K_\delta\) is \(\delta+s\), and the largest distance to the circle from \(c\) is
\[
 L(Z-c)=\left(|Z-c|^2+2|\Re(Z-c)\times\Im(Z-c)|\right)^{1/2}
          =\max_{n,v}|(n+iv)\cdot(Z-c)|.
\]
The last equality follows by projection of lengths and signed area onto the oriented plane of \(n,v\), with equality for a suitable orientation of a plane containing the two real parts (real and imaginary). The product formula gives (4). This maximum is continuous and subharmonic on every holomorphic disk in the domain, by the sub-mean inequality for a maximizing member.

The real surface is locally analytic by the implicit function theorem on a real component. Its complexification gives a common graph by analytic identity. Use the irreducible component \(\mathcal X\) of the analytic common zero set in the cover containing this germ, a relatively closed analytic surface. On it choose a fixed derivative \(f=\partial_e U^+\) with \(e\) real, and \(g_1=\partial_e U^-\), nonzero near a chosen real point. The holomorphic gradient ratio \(g_1/f\) cannot be constant on any real surface patch: a constant combination of the two fields would vanish there with zero first derivatives, impossible by Cauchy uniqueness and the independent planes at infinity. Thus the tangential differential of this ratio is nonzero off a relative area null set locally by real analyticity (a nonzero analytic scalar has null zeros, by finite-order one-variable slicing). Choose a nonzero component \(J_1\) of \(N\times(f\nabla g_1-g_1\nabla f)\) there.

Also at a real nonumbilic point, \(N^2\ne0\), and the complex Hessian \(D^2 U^+\) is nonzero as a quadratic form evaluated on either null line of \(\ker N\). This follows by twice differentiating the zero identity in principal coordinates: its restriction to the tangent is proportional to the second fundamental form and the two null directions have components \((1,\pm i)\). To preserve both evaluations use the following polynomial test. Put \(P=N^2 I-NN^t,\ H=P(D^2 U^+)P\) and use
\[
                     J_2=2\operatorname{tr}(H^2)-(\operatorname{tr} H)^2.
\]
In any complex orthonormal tangent basis with \(N^2\ne0\), this is the product of the evaluations of \(H\) on the two displayed null vectors. Retain the test
\[
                         L_0=f g_1 N^2 J_1 J_2\ne0 .
\]
We work in a real patch where this holds, and keep it at the terminals constructed below.

### 2. A transverse family

**A simple terminal on the cone.** At a nonumbilic \(x\), cut the initial complex surface by \(Q_x(Z)=0\), and write \(W=Z-x\). In coordinates on the complex tangent plane the surface is \(W=z+f(z)n\), with \(n\) a real unit normal and \(f=O(z^2)\). On the cone the equation is \(z^2+f(z)^2=0\), with two branches tangent to the two null directions. For example put \(z_2=t z_1\), divide by \(z_1^2\) and solve at \(t=\pm i\). In principal coordinates the quadratic of \(f\) on either of these directions is nonzero. The field gradient is a nonzero multiple of \(n-\nabla f\) on the initial graph near \(x\), so its dot product with \(W\) is a nonzero factor times \(f-z\cdot\nabla f\), nonzero on the punctured local branches sufficiently near \(x\).

On either continued irreducible curve one can reach a terminal satisfying (1) and \(L_0\ne0\). Here are details. Use a relatively closed irreducible curve of \(\mathcal X\cap\{Q_x=0\}\) issuing from a chosen branch, and a nearby interior point \(z_0\) on it where \(L_1=L_0\,N\cdot(Z-x)\ne0\). Such a curve exists by the local dimension theorem for the single nontrivial equation and analytic continuation of irreducible components. For \(c\in A\) put \(r_c=\operatorname{dist}(c,\partial A)\). On the free set \(|Q_c|\ge r_c^2\) and \(|Q_c|\ge r_c |Z-c|\) by the distance product formula. Thus \(|Q_c|\le R\) gives compact closure with the marking. Choose \(R>|Q_c(z_0)|\). For a sufficiently small \(\epsilon>0\) the continuous function
\[
            -\log |Q_c|+\epsilon\log|L_1|
\]
(with value minus infinity at zeros of the test) is strictly smaller on the artificial level \(|Q_c|=R\) than at \(z_0\), since the tests are bounded there. It is subharmonic on the normalization. Its maximum on the closure of the component below that level through \(z_0\) is attained at a true terminal, by the maximum principle. In the constant case take any boundary point, using noncompactness of the normalized component and local properness in the free domain. Indeed a component compact in the free domain without this level boundary is impossible by the maximum principle on target coordinates and the finite marking. No terminal can be real since \(x\) is the only real point of the cone and lies in the fluid. Thus both tests are preserved.

In the rest of this section a simple terminal means one with (1) **and** \(L_0\ne0\). These open tests persist throughout sufficiently small marked neighborhoods. We use only terminals reached on the fixed cone through the corresponding starting point.

Call a nonumbilic starting point bad if no such simple terminal on the fixed cone from \(\mathcal X\) is transverse to its real sheet at that point. For this definition one may use any component of the intersection with \(\mathcal X\), including components reached by varying the starting point. We will show the bad set has area zero.

**Local coordinates at a bad point.** Choose a terminal as above. Tangency means the real normal \(n\) belongs to the plane spanned by the real and imaginary parts of \(W\), so \(n\cdot W\ne0\). Use an oriented tangent frame \(e_1,e_2\), varying smoothly with the starting point. Write
\[
    Z=x+\lambda m,\qquad m=n+i v(\theta),\qquad
    v(\theta)=e_1\cos\theta+e_2\sin\theta .
\]
These are local complex cone coordinates with \(\lambda\ne0\). The terminal parameter \(\theta\) is real, since in the real two-plane just described the null direction is proportional to \(n+i v\) for a real unit tangent \(v\). Conversely, locally tangency is exactly reality of \(\theta\).

By (1) the first field solves for \(\lambda\) holomorphically in \(\theta\) on the open physical side. Here and below we always use the branch reached by continuation. The second field vanishes on the same graphs, since we start on the common surface with the first field simple, and this property continues in its regular first-field graph. Uniform bounds hold for the implicit derivatives of any fixed order, including in the real \(x\) parameters, in a sufficiently small marked neighborhood. Indeed the denominator \(\nabla U^+\cdot m\) is bounded away from zero, and the one-sided jets extend continuously by Section 1. The marked root at a fixed interior source stays nonzero. These bounds justify continuing along short paths until a terminal is encountered: the target and marking have limits at a finite first obstruction along such a path, and the implicit equation continues at every free limit. Shortness here keeps the graphs in the chosen larger chart by the first derivative bound.

Take a sequence approaching the chosen terminal on the open cone curve. After a small perturbation on that curve and passing to a subsequence, the angles are on one open side of the real axis. Write \(\theta=p+i\sigma t\), \(\sigma=\pm1,\ t>0\), for this side. At the fixed bad point the branch extends over a small full open half rectangle about the limiting \(p\), down to \(t=0\) by smooth limiting jets. Indeed within that half rectangle no termination is possible since it would be a simple transverse terminal. One can lift straight segments from a sequence point and the triangular homotopies between them with uniformly short paths by shrinking the rectangle. Equivalently, the straight segment lifts vary locally by the implicit function theorem along each compact interior segment. The uniform derivative bounds give continuous limits of all derivatives at the lower edge. We may choose the graph with the prescribed terminal at its central edge point: the lift to that edge from a sequence point has displacement tending to zero. More explicitly, if such a short lift ends at an interior point instead, it would give an interior continuation at the edge for that branch. To allow different branches as the sequence varies, take a subsequence of the half-rectangle graphs, as justified next.

At a fixed interior angle on this rectangle, for the fixed \(x\), the lifts from the sequence either have a free limiting point or a simple transverse terminal by compactness, the latter excluded by badness. In the former case the lifts eventually agree along the subsequence by the simple implicit equation and the marking. They then agree on the half rectangle and at its edge by continuity. Thus the original terminal really is reached there.

**A simultaneous inward derivative.** Write \(s=\operatorname{dist}(\mathcal C_Z,\bar A)\). On the open half rectangle the positive function \(\log(1+s/\delta)\) is superharmonic by the maximum formula (4). It vanishes at the central edge point. On an interior disk tangent there, comparison on the outer half of the disk with a positive multiple of \(\log(R/r)\), using the minimum on the circle of half radius, gives a lower bound \(c t\) along the inward radius. Hence \(s\ge c' t\) there.

Parametrize the nondegenerate real circles smoothly by an angle \(\alpha\) in a local moving frame, and test the signed distance of the circle point to \(\partial A\), positive outside. Use the smooth normal collar at every touching point. Each active gap function \(g_\alpha\) has inward derivative at least \(c'\), since it is zero at contact and dominates \(s\) inside. Inactive angles outside a neighborhood of the active compact set have uniform strict clearance. By shrinking the chart, on all nearby implicit branches in this marked neighborhood every potentially active gap has \(\partial_t g_\alpha\ge c'/2\). This uses continuity of the first implicit derivatives as functions of the marked target and parameters. In particular no unique contact, smooth minimum or positive second variation is needed.

**Moving starting points.** At a small fixed height above the central terminal, vary \(x\) in the real sheet and \(p\) in an interval. Continue downward at fixed \(x,p\). There is a first contact at a height \(t=R(x,p)\) near zero. Indeed start sufficiently close to ensure \(s\) there is small and choose parameter neighborhoods so this persists. Until contact, the minimum of the relevant gaps decreases at least at the uniform rate just obtained, and the chart is large enough to allow descent by twice the starting clearance divided by this rate. This also shows continuity of the stopping height: compact free paths persist under small perturbations, and near the stop the remaining distance in the parameter is at most the current clearance divided by the lower rate. All such stops are simple on the fixed cone from \(\mathcal X\).

In fact \(R\) is Lipschitz on a smaller patch. Along a straight segment of base parameters the maximum stopping height is attained. At a height just above that maximum the whole segment is free and every relevant gap has horizontal variation bounded by \(C\) times the segment length, by the implicit derivative bound. At the maximizing base point the minimum gap tends to zero as the height decreases to the maximum. At each endpoint it is bounded below by the lower rate times the height above the endpoint's own stop. These two bounds prove the Lipschitz assertion. The arrival targets and markings are Lipschitz as well, by moving vertically to just above the maximum, horizontally and back. The derivatives on the interior graph have continuous limits, by the same path bound on the next derivatives.

Every nearby bad \(x\) has \(R(x,p)=0\) for **all** \(p\) in our interval: any other height gives transversality. Let \(E\) be the relatively closed set of all \(x\) with this identity. We show \(E\) has area zero. Write \(Z(x,p)\) for the edge value on \(E\) and use derivatives of the interior implicit graph in \(x,p\) at fixed \(t=0\) by limits. These jets obey the ordinary first-order Taylor rule relative to \(E\) times the interval, at every order. Indeed, for two edge points at parameter distance \(\eta\), join them through height \(C\eta\) with \(C\) larger than the Lipschitz constant plus one. The interior path of length \(O(\eta)\) gives the Taylor formula with \(O(\eta^2)\) error for each jet by integrating its derivative, using the next two uniform bounds and passing to the endpoints. Thus identities on this set can be differentiated in **all** parameter directions at its density points. For a differentiable jet vanishing on such a set a nonzero linear differential would exclude a fixed cone of approach. The same reasoning applies successively on full-measure subsets of the density points.

At these parameters the three-real-variable derivative of \(Z(x,p)\) has rank at most two. Here are details. Its image lies in the real four-space
\[
                   T=\ker_{\mathbb C}\nabla U^+(Z).
\]
At \(\theta=p\) the real form \(L(V)=\Re(m\cdot V)\) kills that image since \(m\cdot dZ=m\cdot dx=i v\cdot dx\). The form \(L\) is nonzero on \(T\): the complex normal cannot be proportional to \(m\) since \(m^2=0\) and (1) holds. At each touching angle \(\alpha\) the ambient real differential \(d g_\alpha\) kills the image as well, since the gap is nonnegative on the edge and zero here, with the Taylor rule at a density point. These forms are independent on \(T\), since the inward vector \(Z_t\in T\) has \(m\cdot Z_t=0\) and \(d g_\alpha(Z_t)>0\). This proves the rank bound.

In fact the rank is two. The angle derivative is nonzero, since \(Z_p=\lambda_p m+i\lambda v_p\) with \(v_p\) independent of \(m\). A starting variation \(dx=v\) gives \(m\cdot dZ=i\), independent of \(Z_p\). Consequently the one-dimensional kernel projects onto the real tangent line perpendicular to \(v\), which is the direction tangent to the circle at \(x\). Denote by \(J\) positive rotation by \(\pi/2\) in the tangent plane, set \(T_0=-Jv\), and normalize the kernel variation to have \(dx=T_0\). Denote this derivative by \(D\). Its angle coefficient is a smooth expression in the limiting jets, obtained by real orthogonal projection of \(-Z_x[T_0]\) on \(Z_p\). It thus also has the relative Taylor rule. We have \(DZ=0\) on the density set.

**The forced circular jets.** Write \(X=\Re Z,\ V=\Im Z,\ r=|V|>0\). We have \(|x-X|^2=r^2,\ (x-X)\cdot V=0\), and \(T_0\) perpendicular to both \(x-X,V\). Differentiate the last orthogonalities along \(D\), using \(DZ=0\) and \(|T_0|=1\), to get
\[
                  D T_0=-(x-X)/r^2,\qquad D^2 T_0=-T_0/r^2 .
\]
The second equality follows by differentiating the first on the full-measure density set. This argument only uses jets; no real circular arc is assumed in the sheet.

For completeness take the second fundamental form \(\mathrm{II}(P,Q)= n\cdot \partial_P Q\) on tangent vectors, and let \(\nabla\) be the induced connection. Set
\[
 h=\mathrm{II}(T_0,T_0),\quad q=\mathrm{II}(T_0,JT_0),\quad
             D T_0=g JT_0+h n .
\]
Use \(D(JT_0)=-gT_0+q n,\ Dn=-h T_0-q JT_0\). The circular jerk just computed gives
\[
        Dg=h q,\qquad Dh=-g q,\qquad
           3g q=-(\nabla_{T_0}\mathrm{II})(T_0,T_0).                \tag{3}
\]
In the last identity we used the product rule for \(h\). Where \(q\ne0\), \(g\) is thus the explicit smooth quotient on the whole nearby bundle of directions, in the sense that its values and first derivatives agree with that quotient at almost all these density parameters. For derivatives, differentiate the equality on the full-measure density set once more. In the angular coordinate of a smooth oriented principal frame, write \(H_{T_0}\) for variation along \(T_0\) with its direction parallel transported. Thus \(D=H_{T_0}+g\partial_\phi\), where \(T_0=(\cos\phi,\sin\phi)\) in that frame.

If \(E\) has positive area, at some nonumbilic \(x\) the first identity in (3) with this explicit quotient holds for almost every direction in an interval by Fubini. It is a rational identity in sine and cosine, so after clearing denominators it holds for all angles. The denominator \(q=(\kappa_2-\kappa_1)\cos\phi\sin\phi\) has simple zeros at principal directions. A pole of \(g\) there would give a third-order pole of \(g\partial_\phi g\), whereas \(H_{T_0}g\) has order at most two and \(hq\) is bounded. Hence the homogeneous cubic numerator vanishes on both principal axes. More precisely this conclusion holds for almost every \(x\) in \(E\). Its coefficients of \(\cos^3\phi,\sin^3\phi\) therefore have zero spatial differentials at almost all those \(x\), by the density argument again. At such a point the quotient and its first spatial and angular derivatives for \(q\ne0\) agree with those of a linear form in \(T_0\) with smooth spatial coefficients, obtained by canceling the two mixed terms against the denominator. For this linear form \(H_{T_0}g+g\partial_\phi g\) has harmonics of order at most two. But \(h q\) has a nonzero fourth harmonic, since \(h=\kappa_1\cos^2\phi+\kappa_2\sin^2\phi\) and \(\kappa_1\ne\kappa_2\). This is a contradiction. Countably many of the preceding neighborhoods cover the bad set, proving its nullity.

**Open transverse patches.** Now take any simple transverse arrival, approached on the fixed cone. Use a general projective coordinate on the null conic and write \(Z=x+\lambda m(\theta)\) in that chart. This also works at either polar direction, with a local holomorphic nonzero null representative \(m\). Simplicity persists on a small neighborhood and all the circles there through their starting points are transverse. In the complex angle plane we can find an open graph on an interior disk tangent to a physical terminal: start at a nearby free point on the arriving branch and lift straight rays until first obstruction, truncating the rays at a fixed small chart radius. The infimum of these lengths is positive and gives an open disk of the graph by continuous dependence along free rays. The disk radii must tend to zero along the arriving sequence. Indeed, otherwise the uniform derivative bounds give a subsequential holomorphic limit on a fixed smaller disk after recentering. Its circles avoid the open material and it has contact at its center. The target is nonconstant with varying projective direction \(Z-x\), since the local parameter is just this direction and \(\lambda\) stays nonzero.

Such a disk cannot exist. Formula (4) still holds at contact. Choose a maximizing \(c,n',v'\) at the center, and write \(m'=n'+iv'\). The holomorphic fraction \(\delta m'\cdot(Z-c)/Q_c\) has modulus at most one throughout and attains one, hence is constant. In particular \(|m'\cdot(Z-c)|=L(Z-c)\) everywhere. Both real and imaginary parts of \(Z-c\) lie in the fixed plane spanned by \(n',v'\): in squaring the modulus, the sum of their squared projected lengths is at most the full sum, and the signed doubled projected area is at most twice the cross-product length. Equality requires both bounds sharp. In this plane \(Q_c=(m'\cdot(Z-c))(\bar m'\cdot(Z-c))\), so \(\bar m'\cdot(Z-c)\) is constant. The disk thus lies on an affine null line. An affine line containing an open subarc in the cone \(Q_x=0\) must pass through \(x\), since two orthogonal complex null vectors in three dimensions are proportional. This contradicts variation of the projective direction.

For a sufficiently small such disk a radius reaches a terminal at its end. Indeed a positive lower bound on clearance on the whole closed disk would allow a larger radius by compactness and the derivative bounds. The graph has limits on the closed disk by its derivative bound, so it reaches zero clearance somewhere on the boundary. Use local real coordinates in the angle plane along its tangent and inward normal. The same superharmonic comparison gives strictly positive inward derivatives of all active gaps. The preceding moving-point construction now supplies a Lipschitz graph of stopping heights for an open range of \(x\) and the tangential angle coordinate. Transversality persists. The starting point is recovered smoothly locally from the target by \(Q_x(Z)=0\) on \(B_0\): the derivative in the two real coordinates of \(x\) has rank two exactly by transversality. The projective angle, hence the extra real coordinate, is recovered as well. This gives the claimed local bi-Lipschitz patches.

### 3. The geometry at almost every terminal

Restrict to the bi-Lipschitz transverse patches obtained in Section 2. All tests there, including \(L_0\ne0\), persist. Work on small patches with a fixed marking. The three-dimensional parameter measure on the edge and \(\mathcal H^3\) on its image are mutually absolutely continuous. Also the four coordinates including the inward coordinate locally parametrize the interior graph with a smooth inverse given by the recovery of \(x\) and complex angle. Indeed \(Q_x(Z)=0\) solves for \(x\) as two real coordinates on the sheet by circle transversality, and the projective angle is then recovered from \(Z-x\). The interior differential identifies these four directions with \(T=\ker N\), also at the edge by limits of the left inverse and of the field identity. All ambient field jets admit relative Taylor expansions on the graph including the edge, with their usual complex derivatives: as in Section 2 use interior paths of length bounded by a constant times the separation, integrate the derivatives successively and take limits. In particular local \(C^2\) extensions of the field jets through order two on the closed graph exist by the Whitney extension theorem, using also the bounded third derivatives for the remainders. We use these only for differential arguments.

At almost every edge parameter, the Lipschitz edge map has a derivative of rank three by Rademacher's theorem and the Lipschitz inverse. Denote the real image by \(E\subset T\). At any contact \(y\), the tangent line of the circle is tangent to the wall. Thus \(Z-y=\lambda w\) as in the statement: the real and imaginary parts span the normal plane of the circle tangent, containing \(\nu_A(y)\), and one takes \(\lambda=\nu_A(y)\cdot(Z-y)\ne0\). Write \(w=n+iv\) with \(n=\nu_A(y)\). The signed distance differential for the circle point at that angle is \(\Re(w\cdot dZ)\), by differentiating \(Q_y=0\) as the circle point moves. This differential kills \(E\), by nonnegativity on the edge and equality at that point. It is strictly positive on the common inward variation constructed in Section 2. Therefore for every contact
\[
                     E=\{V\in T:\Re(w\cdot V)=0\}.                   \tag{5}
\]
For any two contacts the real functionals on \(T\) are positive multiples, and hence so are the complex-linear functionals (apply the real identity also to \(iV\)). All the \(w\)'s belong to a single two-dimensional complex vector space spanned by \(N\) and one of the \(w\)'s. Their projective lines are null, hence there are at most two, since \(N^2\ne0\). A line specifies the touching point uniquely: two real points differing by a complex multiple of a null vector would coincide. If \(w\cdot N=0\) the quadratic on that span has just one null line.

We now exclude that last tangency at almost every parameter, even without nonfocality. In \(T\) there are two null lines, locally represented by nonzero vectors \(m\) depending holomorphically on the normal \(N\) since \(N^2\ne0\). This follows by choosing a complex orthonormal frame of the orthogonal plane locally and taking the sum or difference with coefficient \(i\). On any measurable set of the tangencies just described, select the corresponding line, using countably many charts. All contact conditions here are measurable: one can project compact sets of contacts in relatively compact charts with closed conditions, exhausting strict inequalities by closed margins. At the points of this set
\[
             \ell=\frac{\Re m\times\Im m}{|\Re m\times\Im m|},
               \qquad \ell\cdot\Im Z=0 ,
\]
since \(Z-y\) is proportional to \(m\). At density points where the edge is differentiable, differentiate this identity in all edge directions. The complex line \(\mathbb C m\) lies in \(E\) by (5) and nullity. For any variation \(dZ=\sigma m,\ \sigma\in\mathbb C\) we have \(\ell\cdot\Im dZ=0\), and hence
\[
                          d\ell\cdot\Im Z=0.                         \tag{6}
\]
The differential \(dm\) in these variations is \(\sigma M\), with \(M\) its derivative in variation \(m\), by the relative Taylor rules for the ambient jets. Differentiating \(m^2=0,\ N\cdot m=0\) gives
\[
                 m\cdot M=0,\qquad N\cdot M=-D^2 U^+[m,m]\ne0
\]
by \(J_2\). Thus \(M\) is not proportional to \(m\). Since \(m^\perp=\operatorname{span}_{\mathbb C}(m,\ell)\), we have \(\ell\cdot M\ne0\). But \(d\ell\cdot m=-\sigma\ell\cdot M\) now ranges over all of \(\mathbb C\). The real vectors \(d\ell\) fill the real plane \(\ell^\perp\), on which dotting with \(m\) is an isomorphism onto \(\mathbb C\). This contradicts (6) since \(\Im Z\) is nonzero in that plane. The tangencies thus have zero parameter measure.

### 4. Focal points and the phase test

We can work where every contact has \(w\cdot N\ne0\). To project an incident contact to the frame bundle use the \(C^2\) extension of \(U^+\) above and solve
\[
                U^+(y+\lambda(n+iv))=0
\]
for \(\lambda\) near the contact, interpreting the equation off the graph by that extension. Its derivative in this complex variable at the incidence is invertible as a real derivative. All incident pairs near it are thus covered by a \(C^2\) map \(F(y,v)=y+\lambda(y,v) w\) of three real parameters. At an incidence its differential takes values in \(T\), and
\[
                          w\cdot dF=i v\cdot dy .
\]
Set \(u=n\times v,\ H_u=u\cdot dn[u]\). In directions with \(dy=t u,\ u\cdot dv=\theta\) the remaining coordinate is
\[
                          u\cdot dF=(1+\lambda H_u)t+i\lambda\theta .
\]
On \(T\), the two coordinates \(w\cdot dF,u\cdot dF\) determine the vector, since their joint kernel in the ambient space is \(\mathbb C w\) and \(w\cdot N\ne0\). It follows that rank three is equivalent to
\[
                         \Re(1/\lambda)+H_u\ne0 .                    \tag{7}
\]
The left side is exactly the second derivative of signed distance on the circle with respect to arclength: its acceleration at \(y\) is \(\Re(\lambda w)/|\lambda|^2\), and the wall contributes the tangential distance Hessian. The sum is nonnegative by clearance. The critical set of \(F\) has image of \(\mathcal H^3\) measure zero by the area formula. Countably many incidence charts cover all contacts under consideration, so even a single focal contact occurs only on a null set of terminal targets.

In a rank-three chart use local embeddings \(F\) and restrict to the measurable subset of actual incidences. Nullity on frames and on their target images is equivalent locally. We may discard the frames with \(q_A(y)=0\) by the following observation. The conormal cannot vanish on a set of positive area. At a density point of such a set all tangential jets of the conormal vanish since a first nonzero Taylor polynomial would preclude density one. The zero trace and the equation in normal coordinates then imply infinite vanishing order by recursively solving for the second normal derivative. This contradicts the finite-order lemma in the appendix for a nonzero real component of the total.

On the common graph the two gradients are proportional with ratio \(\rho=g_1/f\), also at the edge by continuous jets. The complex-linear differential of \(\rho\) on \(T\) is nonzero since \(J_1\ne0\). Suppose \(|\rho|=1\) on a positive measure subset of the incident frames. Write \(\Psi=\rho\circ F\) using a \(C^2\) extension of the ratio, available from the relative Taylor estimates through order two applied also to the first derivatives. At a density point the differential of \(\Psi\) takes values in a real line, by differentiating \(|\Psi|^2=1\). On \(\ker(v\cdot dy)\), \(dF\) is a real isomorphism onto the complex line \(T\cap w^\perp\). Hence \(d\Psi\) vanishes on that real two-plane. Let \(X\) rotate \(v\) towards \(u\) in its tangent circle, and \(Y\) be a smooth lift of the base variation \(u\). Thus \(X\Psi=Y\Psi=0\) at these density points. At almost every such point their differentials vanish too by taking density points again. In particular \([X,Y]\Psi=0\). But the bracket projects to \(-v\), so the three directions span. The nonzero complex-linear differential of \(\rho\) on \(T\) would then annihilate a real three-plane, impossible. Since \(g_1/f\ne0\), this proves the claimed phase separation up to null sets.

### 5. Open families

Near a transverse terminal good in all the above respects, all contacts are isolated strict minima. For nearby targets only the corresponding one or two small angle neighborhoods can give zero clearance, and the local minimum point in each is smooth by nondegeneracy. The strict tests persist for all contacts after shrinking. If there is a point with just one contact, shrink there to keep it unique; otherwise both remain active throughout. Here the edge is smooth. Indeed in the local four coordinates of Section 2 its height solves the zero equation for one smooth signed minimum on the target with strictly positive inward derivative. The implicit target map on the interior has continuous derivatives of all orders up to the Lipschitz edge and admits \(C^j\) extensions for every finite \(j\) by the same short-path Taylor estimates and Whitney extension in the parameter coordinates. The ordinary implicit function theorem gives \(C^j\) regularity of the edge for each \(j\). The projections to frames are smooth local diffeomorphisms by (7) and the local recovery of the minimizers. In the two-contact case on the edge \(w_j\cdot dZ=i v_j\cdot dy_j\) and the complex restrictions to \(T\) are positive multiples. The frame transition therefore preserves the indicated contact planes. Shrinking with compact margins gives uniform strict tests.

The neighborhoods giving the transverse families cover an open set of full relative area in the nonumbilic locus by Section 2 and the initial real tests. The later null sets in three variables have the claimed almost-everywhere interpretation by Fubini. Every smaller open portion contains a good triple, giving the stated smooth families. This proves the result.

## Appendix. Finite order at a smooth Dirichlet wall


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


