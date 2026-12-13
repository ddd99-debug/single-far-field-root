# Proposition 287. A forced transverse circle through a prescribed cap point or an axial meromorphic end

## statement

Let \(x\) be a regular real zero surface point of the actual reference field in \(G_A\), with a real unit normal \(n\) and strict gap
\[
                    \Delta=n\cdot x-h_A(n)>0 .
\]
For example \(x\) may be a regular supporting point of a rival \(B\) in a direction with larger support. Consider an irreducible curve of the actual continued common hypersurface cut out by \(Q_x(Z)=0\), through the real germ. Such curves exist. Each such curve satisfies the following alternative.

1. A genuine physical terminal circle through **this** \(x\) touches \(A\) and crosses the real surface transversely at \(x\).
2. The line \(x+\mathbb R d\) misses the open material, meets its convex hull and is not parallel to the support plane. If \(n\) is not parallel to \(d\), the curve has an end parametrized on an entire punctured disk by
\[
 t=n\cdot(Z-x)=\zeta^{-m},\qquad
            Z=x+\zeta^{-m}W(\zeta),\quad W(0)^2=0,\quad n\cdot W(0)=1 ,
\]
where \(m\ge2\) is even, \(W\) is holomorphic at zero and \(d\cdot W\) vanishes to order at least \(m/2\). When \(n\) is parallel to \(d\) use instead \(t=(x-c)\cdot(Z-x)\) and \((x-c)\cdot W(0)=1\) for any fixed \(c\in A\). In either case, for **every** \(y\in A\), \(W(0)\cdot(x-y)\ne0\), and the marked source root has pole of order exactly \(m/2\) at this end. If the axial line misses the whole closed material, its transverse position belongs to a bounded complementary component of the projection of the wall along \(d\). The winding on every material loop about that axis must be zero.

In particular the first alternative is mandatory for \(n\perp d\), or if the axial line enters \(A\) or misses the projected convex hull. In these last two line cases there is a positive-capacity set of transverse terminal targets through \(x\), preserving any countably many holomorphic jet nonvanishings from \(x\) as in Proposition 286. The conclusion does not require strict nesting.

## proof

Near the starting regular point the complexified real surface is smooth with complex tangent the complexification of \(n^\perp\). The restriction of \(Q_x\) has leading quadratic form the sum of two squares in orthonormal tangent coordinates, not identically zero. Continue its curve as in Proposition 286. In what follows put \(W_*=Z-x\); thus \(W_*^2=0\) identically. All its nonreal circles pass through \(x\). At every finite terminal point the circle touches the wall but misses the open material, by the physical covering argument of Proposition 269. A real point of this cone is \(x\) itself and cannot be a terminal contact.

The tangent line of the circle at \(x\) is perpendicular to \(\Re W_*,\Im W_*\). Thus if the circle is tangent to the given real surface there, \(n\) belongs to their plane. The normal heights relative to \(x\) of the circle then range between 0 and \(2\Re t\), where \(t=n\cdot W_*\): indeed the half-width of the projection is \(|n\cdot\Re W_*|\) since the imaginary vector is normal to the circle plane. Consequently every tangent terminal has
\[
                          \Re t\le-\Delta/2.                         \tag{1}
\]

At every escaping sequence the limiting line of Proposition 256 goes through \(x\), by the identity \(Q_x=0\). This line must meet the convex hull. Its direction is perpendicular to both real and imaginary parts of the limiting normalized null vector. It cannot be parallel to the support plane, by the strict gap. Moreover its direction makes a uniformly positive angle with that plane since the convex hull is bounded. It misses the open material: near \(x\), the circles of increasing radius through \(x\) converge locally to that line, and they never enter the material. These observations persist for sequences of terminal points by taking sufficiently close approximants on the open curve. At a tangent terminal the tangent line at \(x\) is parallel to the support plane. Hence the set of all such terminals is bounded.

Suppose there is no transverse terminal. In the open cover the curve is relatively closed and its normalization locally proper with finite fibers. If the targets on it were bounded, (1) and the maximum principle for \(\Re t\) would give a contradiction, since \(t=0\) at the initial point. In the constant case a sequence leaving compact sets must still approach a terminal by noncompactness, and (1) is again impossible.

We verify comparability with \(t\) at infinity, taking care about the line direction. Write \(W_*=L(n_1+i v_1)\) with \(n_1,v_1\) orthonormal and \(L>0\). Then \(|t|/L\) is the length of the projection of \(n\) onto the plane perpendicular to the line direction. A priori it could tend to zero if the limiting line is **normal** to the support plane. We handle this issue by an auxiliary projection instead of assuming comparability. Choose \(c\in A\) and put \(b=(x-c)\cdot W_*\). At infinity \(|b|\) is comparable with \(L\): otherwise the limiting line through \(x\) would pass through the interior point \(c\). Equivalently use the distance product bound for \(Q_c=|x-c|^2+2b\) of Proposition 286. All terminals are bounded. Over a sufficiently large exterior disk in \(b\) the projection of the normalization is therefore proper, since bounded \(b\) bounds the targets and no terminal is possible there. It is nonempty and nonconstant, hence onto and finite by the open mapping property and compact fibers.

To obtain meromorphic ends we justify finite branching toward infinity. Write \(V=W_*/b\), a bounded holomorphic vector over this disk, lying on \(V^2=0,\ (x-c)\cdot V=1\). At each \(b\) take the monic polynomial whose roots are all values of a fixed linear component of \(V\), counted with the local projection multiplicities. The degree is a fixed finite number by properness, and coefficients are holomorphic by symmetric continuation over each isolated critical value, bounded near infinity. They extend through \(1/b=0\). Take their square-free parts over the field of meromorphic germs there. The resulting roots are simple away from zero on a sufficiently small punctured disk by the nonzero discriminant and isolated poles. Do this for the three components, and also for the marked \(r_c\), whose square is \(|x-c|^2+2b\). On intersecting the punctured neighborhoods all target and marking coordinates thus have holomorphic local graphs over the base. The actual curve follows these graphs by continuity; two branches with all coordinates equal are the same reduced graph in the cover. Hence the projection is unbranched there on the normalization. Going around the puncture permutes finitely many points. Each cycle of length \(m\ge1\) gives a parametrization \(b=\xi^{-m}\) and \(V(\xi)\) bounded holomorphic, extending to zero. The central square root shows \(m\) is even.

On each end the bound of Proposition 256 gives \(|\Im(d\cdot W_*)|=O(|\xi|^{-m/2})\). A meromorphic function with imaginary part so bounded on a whole punctured disk can have pole order at most \(m/2\), by taking a ray on which a higher leading term has nonzero imaginary coefficient. Hence \(d\cdot V(0)=0\), and the limiting line through \(x\) is parallel to \(d\). Each interior \(y\) is off the line, so \(Q_y=|x-y|^2+2(x-y)\cdot W_*\) has pole order \(m\), and its marked square root is meromorphic of order \(m/2\). The projected hull and bounded complementary component conclusions follow from Propositions 256 and 257. For a material loop the winding of the squared distance along it is zero at the real start and remains so by continuation. At the end uniform comparison with the leading linear function on the loop gives the same zero winding about the limiting line.

If \(n\) is not parallel to \(d\), then \(n\cdot V(0)\ne0\). The coordinate \(t\) thus has pole order \(m\), and taking a holomorphic \(m\)-th root of its unit factor gives the stated parametrization. If \(n\) is parallel to \(d\), \(t\) may have smaller pole order. In this case the preceding proof gives exactly the same parametrization with **the projection \(b\) in place of \(t\)** and normalization \((x-c)\cdot W(0)=1\), for any fixed \(c\in A\). This is the convention in the exceptional axial-normal case.

Finally suppose the axial line enters the open material or misses the projected convex hull. Then all sufficiently large points of the curve have \(|d\cdot W_*|\ge c_1|W_*|\) by the limiting line description. By Proposition 256 we get
\(\Re((d\cdot W_*)^2)\ge c_2 |W_*|^2\)
there. The same holds at large terminal limits. Thus the harmonic function
\[
                       h=\Re(t-\epsilon(d\cdot W_*)^2)
\]
is below \(-\Delta/4\) at all the bounded tangent terminals by (1) for sufficiently small \(\epsilon>0\), tends uniformly to minus infinity at infinity, and is zero at \(x\). Truncate by a large \(|Q_c|\) level on which \(h<-\Delta/4\), and take a boundary Jensen probability at \(x\) as in Proposition 286. It reproduces \(h\), so a positive part belongs to actual transverse contacts. Apply the logarithmic tests there and the finite-energy estimate of that proposition. This proves the last assertion.

# Proposition 288. A filled projection test on the actual square-root values of an axial end

## statement

Use an end of Proposition 287 with \(m=2h\), assuming the axial line through \(x\) misses \(\bar A\). Write \(s=1/\zeta,\ w=W(0)\) and let \(a\) be the coefficient of \(s^h\) in \(d\cdot(Z-x)\), allowed to be zero. On \(\bar A\) use the continuous **marked** root
\[
          \rho_y=\lim_{s\to\infty}r_y/s^h,\qquad
          \rho_y^2=2w\cdot(x-y).
\]
Then, with hats denoting filling bounded components in the complex plane,
\[
                 a\in \widehat{K},\qquad K=\{\rho_y:y\in\bar A\}.       \tag{1}
\]
In fact one may replace \(\bar A\) here by the wall. If \(m=2\), then
\[
                          a\in\operatorname{int}\widehat K.             \tag{2}
\]
More generally (2) holds if there is a local end parameter with
\(r_y=s^h\rho_y+O(1)\) uniformly and \(d\cdot(Z-x)=a s^h+O(1)\).
In particular that condition holds for \(a=0\) if \(d\cdot Z\) is bounded. These conclusions use the pure incidence on the end itself, without a contour deformation in the real source.

## proof

The end is disjoint from a whole tube of source collisions near infinity after division of squared distances by \(s^{2h}\). Indeed the limiting affine function on \(\bar A\) is nonzero there by compactness and the hypothesis on the line. Uniform binomial expansion about the leading factor gives the continuous marked limit and convergent series in \(1/s\) after division by \(s^h\). For the quotient \(r_y/r_c\) one may continue from any one interior point \(c\) along material paths. This gives uniformity on the compact solid and retains the same choice as the actual continuation. The regular projection \(y\mapsto \rho_y\) has real rank two. Each value on the open solid is realized on the wall by following the line parallel to \(d\) from the given point to its first exit: the squared value is constant and nonzero, so the marked root is constant too.

For the last assertion of the statement, normalize the leading transverse coordinate. Pick a null \(b\) perpendicular to \(d\) with \(b\cdot w=1\). Reparametrize so \(b\cdot(Z-x)=s^{2h}\), by taking a \(2h\)-th root of a holomorphic unit with value one in the old parameter. Put \(D=d\cdot(Z-x)\). Since \(Q_x=0\),
\[
             Z-x=s^{2h}w+Dd-\frac{D^2}{2s^{2h}}b .
\]
Thus always \(r_y=s^h\rho_y+O(1)\) in this parameter, with the same leading coefficient, since \(D=O(s^h)\). This suffices when \(D\) is bounded or \(h=1\). The additional condition in (2) only asks for both expansions in one coordinate.

Fix either sign \(\epsilon=\pm1\). Divide the exact layer identity on the end by its unit incident plane, put \(\tau=s^h\) and average over all \(h\) preimages of \(\tau\). We obtain
\[
       1=\int_{\partial A} e^{A_y\tau}B_y(\tau)\,dS_y,\qquad
                 A_y=\epsilon ik(\rho_y-a),\qquad |\tau|>R_0,            \tag{3}
\]
where \(B_y\) is the average of
\[
       \frac{q_\epsilon(y)}{4\pi r_y}
       \exp\{\epsilon ik[r_y-\rho_y s^h-d\cdot Z+a s^h]\}.
\]
In particular it is single-valued holomorphic on that exterior, continuous in \(y\), and for every \(\delta>0\) bounded there, after increasing \(R_0\) once, by \(C_\delta e^{\delta|\tau|}\) uniformly. Under the joint bounded-remainder hypothesis it is \(O(1/|\tau|)\) uniformly in **all** directions.

Choose \(R>R_0\). Integrating against \(e^{-\lambda\tau}\) from \(R\) to positive real infinity for large positive \(\Re\lambda\) gives
\[
       e^{-R\lambda}/\lambda=\int_{\partial A}
           L_y(\lambda-A_y)\,dS_y,\qquad
       L_y(z)=\int_R^\infty e^{-z\tau}B_y(\tau)\,d\tau.                 \tag{4}
\]
Along any compact path in the complement of the set of \(A_y\), the right side admits continuation. For each \(y\), start the integration at \(R\), take the circular arc of radius \(R\) to angle \(-\arg(\lambda-A_y)\) with the argument followed continuously, then the ray at that angle. At the initial point choose the argument between \(-\pi/2,\pi/2\). Locally in \(\lambda\) fix the integration angles at their current values. On a sufficiently small neighborhood all ray integrals decay exponentially with uniform margin by the subexponential estimate. Cauchy's theorem on the sectors between nearby rays makes the prescription consistent. Uniformity follows by a finite subdivision of the path with \(|\lambda-A_y|\) bounded below, so the total change of argument is bounded independently of \(y\). This proves continuation of the integrated function, with no assertion that the individual continuations are single-valued. If zero belonged to the unbounded complementary component, continuation to zero along such a path would contradict the simple pole on the left. This proves (1).

Assume now \(B_y=O(1/|\tau|)\). We give details to control even an approach to an irregular projected boundary. Write
\[
                    B_y(\tau)=\sum_{j\ge1} b_j(y)\tau^{-j},
                     \qquad |b_j|\le C R_1^j,\quad R_0<R_1<R.
\]
For \(I_j(z)=\int_R^\infty e^{-z\tau}\tau^{-j}d\tau\), \(I_1'(z)=-e^{-Rz}/z\) and
\[
                  j I_{j+1}=R^{-j}e^{-Rz}-z I_j .
\]
Consequently \(I_1=-\log z+\text{entire}\), and on continuation
\[
              L_y(z)=E_y(z)+H_y(z)\log z
\]
with entire coefficients, locally uniformly bounded in \(y\). Indeed the log coefficients for \(I_j\) are \(-(-z)^{j-1}/(j-1)!\), and after removing them the recurrence on each compact disk bounds the entire remainders by \(C_R'R^{1-j}\) there, increasing the disk-dependent constant to handle a finite initial interval. This proves the claim by summation. A large circuit in (4) gives
\(\int_{\partial A} H_y(\lambda-A_y)dS_y=0\)
first near a large \(\lambda\) and then identically by holomorphy, since the left side has no monodromy.

For any \(\lambda\) in the unbounded complement, the continued logarithm arguments on \(\bar A\) can therefore be shifted by the same integer multiple of \(2\pi\). After this shift they are uniformly bounded independently of \(\lambda\). Here is the geometric detail. A compact smooth one-sided solid of this kind admits a finite cover by relatively open pieces in each of which one can join any point to a fixed center by a segment in the solid. At a boundary point write the material above a graph of Lipschitz constant at most one in a box. For a small ball of radius \(r\) about the point take the center \(3r\) vertically above the point inside the box. The height gain along each segment dominates the possible graph increase. Interior pieces are balls. Compactness and connectedness now join any two points by a uniformly bounded number of such segments. Along each segment \(\rho_y\) is a continuous nonzero square root of a complex affine function of a real variable. Its translated and rescaled path \(\lambda-A_y\) avoids zero and has argument change bounded by an absolute constant. For instance its intersections with a generic line through zero are bounded by two, since the square root arc is contained in the inverse of a straight line under squaring, a real conic, with the straight-line case immediate. Thus one normalization at a fixed source suffices everywhere. The same logarithms are available over the solid by continuation from the initial half-plane since the image there equals the wall image.

Finally on bounded \(\lambda\)-sets,
\[
              \int_{\partial A}\big|\log|\lambda-A_y|\big|\,dS_y
\]
is uniformly bounded. At least one real component of the projection has a nonvanishing derivative on a wall coordinate in each of finitely many charts, since its ambient kernel is one-dimensional. Thus the area of \(|\lambda-A_y|<r\) is \(O(r)\) uniformly for small \(r\), giving the bound by integration. The continued right side of (4) is therefore bounded on bounded subsets of the unbounded complementary component, with no positive lower distance from its boundary required. If zero belonged to its boundary, (4) would be impossible along an approaching sequence. This proves (2).

# Proposition 289. Transverse physical terminal circles through almost every point of any missed real sheet

## statement

Let \(B_0\) be any regular real common zero sheet in \(G_A\) for the prescribed experiment, with \(\nabla U^+\ne0\). Use its continued irreducible ambient common surface \(\mathcal X\) of Proposition 286. Then for area almost every \(x\in B_0\) some nonreal terminal target \(Z\) of \(\mathcal X\) has a circle through \(x\) **transverse to \(B_0\) at \(x\)**, touching \(\bar A\) while avoiding \(A\).

On the nonumbilic part, there is an open set of full relative area on which these contacts can be chosen with
\[
               \nabla U^+(Z)\cdot (Z-x)\ne0.                         \tag{1}
\]
Locally at each such starting point, they sweep a bi-Lipschitz three-real-dimensional patch of true marked terminal targets parametrized by two coordinates of the starting point and one additional real coordinate. The open side of this patch within the common surface has a smooth implicit parametrization up to the Lipschitz edge in the sense of bounded, continuously limiting derivatives of all orders. Neither the support gap nor any restriction on the axial projection in Proposition 287 is required. No simplicity of tangency to \(A\) is assumed or concluded.

## proof

The sheet near each starting point is real analytic by the implicit function theorem on a real component, with its complexification contained in both zero sets. We may work with small patches.

**A simple terminal on the cone.** At a nonumbilic \(x\), cut the initial complex surface by \(Q_x(Z)=0\), and write \(W=Z-x\). In coordinates on the complex tangent plane the surface is \(W=z+f(z)n\), with \(n\) a real unit normal and \(f=O(z^2)\). On the cone the equation is \(z^2+f(z)^2=0\), with two branches tangent to the two null directions. For example put \(z_2=t z_1\), divide by \(z_1^2\) and solve at \(t=\pm i\). In principal coordinates the quadratic of \(f\) on either of these directions is nonzero. The field gradient is a nonzero multiple of \(n-\nabla f\) on the initial graph near \(x\), so its dot product with \(W\) is a nonzero factor times \(f-z\cdot\nabla f\), nonzero on the punctured local branches sufficiently near \(x\).

The Jensen argument of Proposition 286 on either continued irreducible curve therefore gives a terminal satisfying (1). To be precise, a nonvanishing test there need only be nonzero at the interior observing point \(z_0\) chosen in that proof. The test in (1) vanishes at \(x\) but is not identically zero on the curve, so we can and do avoid its discrete zeros when picking \(z_0\). A real terminal is impossible on this cone, whose only real target is \(x\in G_A\). We use only terminals that are limits on the fixed cone.

Call a nonumbilic starting point bad if no such simple terminal on the fixed cone from \(\mathcal X\) is transverse to its real sheet at that point. For this definition one may use any component of the intersection with \(\mathcal X\), including components reached by varying the starting point. We will show the bad set has area zero.

**Local coordinates at a bad point.** Choose a terminal as above. Tangency means the real normal \(n\) belongs to the plane spanned by the real and imaginary parts of \(W\), so \(n\cdot W\ne0\). Use an oriented tangent frame \(e_1,e_2\), varying smoothly with the starting point. Write
\[
    Z=x+\lambda m,\qquad m=n+i v(\theta),\qquad
    v(\theta)=e_1\cos\theta+e_2\sin\theta .
\]
These are local complex cone coordinates with \(\lambda\ne0\). The terminal parameter \(\theta\) is real, since in the real two-plane just described the null direction is proportional to \(n+i v\) for a real unit tangent \(v\). Conversely, locally tangency is exactly reality of \(\theta\).

By (1) the first field solves for \(\lambda\) holomorphically in \(\theta\) on the open physical side. Here and below we always use the branch reached by continuation. The second field vanishes on the same graphs, since we start on the common surface with the first field simple, and this property continues in its regular first-field graph. Uniform bounds hold for the implicit derivatives of any fixed order, including in the real \(x\) parameters, in a sufficiently small marked neighborhood. Indeed the denominator \(\nabla U^+\cdot m\) is bounded away from zero, and the one-sided jets extend continuously by Proposition 269. The marked root at a fixed interior source stays nonzero. These bounds justify continuing along short paths until a terminal is encountered: the target and marking have limits at a finite first obstruction along such a path, and the implicit equation continues at every free limit. Shortness here keeps the graphs in the chosen larger chart by the first derivative bound.

Take a sequence approaching the chosen terminal on the open cone curve. After a small perturbation on that curve and passing to a subsequence, the angles are on one open side of the real axis. Write \(\theta=p+i\sigma t\), \(\sigma=\pm1,\ t>0\), for this side. At the fixed bad point the branch extends over a small full open half rectangle about the limiting \(p\), down to \(t=0\) by smooth limiting jets. Indeed within that half rectangle no termination is possible since it would be a simple transverse terminal. One can lift straight segments from a sequence point and the triangular homotopies between them with uniformly short paths by shrinking the rectangle. Equivalently, the straight segment lifts vary locally by the implicit function theorem along each compact interior segment. The uniform derivative bounds give continuous limits of all derivatives at the lower edge. We may choose the graph with the prescribed terminal at its central edge point: the lift to that edge from a sequence point has displacement tending to zero. More explicitly, if such a short lift ends at an interior point instead, it would give an interior continuation at the edge for that branch. To allow different branches as the sequence varies, take a subsequence of the half-rectangle graphs, as justified next.

At a fixed interior angle on this rectangle, for the fixed \(x\), the lifts from the sequence either have a free limiting point or a simple transverse terminal by compactness, the latter excluded by badness. In the former case the lifts eventually agree along the subsequence by the simple implicit equation and the marking. They then agree on the half rectangle and at its edge by continuity. Thus the original terminal really is reached there.

**A simultaneous inward derivative.** Write \(s=\operatorname{dist}(\mathcal C_Z,\bar A)\). On the open half rectangle the positive function \(\log(1+s/\delta)\) is superharmonic by the maximum formula (4) of Proposition 282. It vanishes at the central edge point. On an interior disk tangent there, comparison on the outer half of the disk with a positive multiple of \(\log(R/r)\), using the minimum on the circle of half radius, gives a lower bound \(c t\) along the inward radius. Hence \(s\ge c' t\) there.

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

Such a disk cannot exist. Formula (4) of Proposition 282 still holds at contact. Choose a maximizing \(c,n',v'\) at the center, and write \(m'=n'+iv'\). The holomorphic fraction \(\delta m'\cdot(Z-c)/Q_c\) has modulus at most one throughout and attains one, hence is constant. In particular \(|m'\cdot(Z-c)|=L(Z-c)\) everywhere. Both real and imaginary parts of \(Z-c\) lie in the fixed plane spanned by \(n',v'\): in squaring the modulus, the sum of their squared projected lengths is at most the full sum, and the signed doubled projected area is at most twice the cross-product length. Equality requires both bounds sharp. In this plane \(Q_c=(m'\cdot(Z-c))(\bar m'\cdot(Z-c))\), so \(\bar m'\cdot(Z-c)\) is constant. The disk thus lies on an affine null line. An affine line containing an open subarc in the cone \(Q_x=0\) must pass through \(x\), since two orthogonal complex null vectors in three dimensions are proportional. This contradicts variation of the projective direction.

For a sufficiently small such disk a radius reaches a terminal at its end. Indeed a positive lower bound on clearance on the whole closed disk would allow a larger radius by compactness and the derivative bounds. The graph has limits on the closed disk by its derivative bound, so it reaches zero clearance somewhere on the boundary. Use local real coordinates in the angle plane along its tangent and inward normal. The same superharmonic comparison gives strictly positive inward derivatives of all active gaps. The preceding moving-point construction now supplies a Lipschitz graph of stopping heights for an open range of \(x\) and the tangential angle coordinate. Transversality persists. The starting point is recovered smoothly locally from the target by \(Q_x(Z)=0\) on \(B_0\): the derivative in the two real coordinates of \(x\) has rank two exactly by transversality. The projective angle, hence the extra real coordinate, is recovered as well. This gives the claimed local bi-Lipschitz patches.

Finally the umbilic locus on an analytic patch has area zero unless the patch is totally umbilic, by the zero-set property of nonzero real analytic functions (locally separate a nonvanishing order derivative and apply one-variable slicing). In the totally umbilic case \(dn=-\kappa\,dx\) gives \(d\kappa\wedge dx=0\) and constant \(\kappa\), so the patch is planar or spherical. Its complexified intersection with \(Q_x=0\) then lies in the tangent plane at \(x\), hence on the two null rulings through \(x\). The linear equation persists on each continued cone branch by analytic identity, and Proposition 286 gives true terminals there. Every nonreal target on either such ruling has circle tangent line at \(x\) normal to the sheet, hence transverse. No assertion of (1) is needed there.

# Original target

## statement

# 三维固定单位平面波声软障碍的 CB 唯一性问题

任意预先固定实数 \(k>0\) 和方向 \(d\in S^2\)。唯一物理入射是系数严格为一的 \(p(x)=e^{ikd\cdot x}\)。

障碍 \(D\subset\mathbb R^3\) 是非空、有界、路径连通的开集。它的整个边界是一侧嵌入的紧致连通 \(C^\infty\) 曲面，自身的完整外域 \(G_D=\mathbb R^3\setminus\overline D\) 连通。允许一切符合这些条件的嵌入和拓扑。两个物体的共同流体可以有有界分支。

在整个 \(G_D\) 上取声软总场 \(U_D=p+s_D\)，满足 \((\Delta+k^2)U_D=0\) 和 \(U_D|_{\partial D}=0\)。散射场 \(s_D\) 满足出射 Sommerfeld 条件。固定远场约定
\[
s_D(r\theta)=\frac{e^{ikr}}{4\pi r}F_D(\theta;d,k)+O(r^{-2}),\qquad \theta\in S^2 .
\]

解决以下数学问题。证明对于每对这样的障碍，在所有观察方向上 \(F_{D_1}(\theta;d,k)=F_{D_2}(\theta;d,k)\) 推出 \(D_1=D_2\)，或构造满足上述全部条件、在同一预设入射下有完全相同复远场的两个不同障碍。若使用标准化频率和方向，须给出返回给定 \(k,d\) 的精确变换。两种结论都要求完整论证和独立的全链核验。

## proof

**OPEN.** C023 (references 25–26) gives finite fibers. For a distinct pair, e069ec44db95bf21 (reference 27) gives strict nesting or exposed transverse crossings. The conormal condition in 9c6765dbbdd8695f (reference 29) removes the crossing case at its stated scope. References 31–32 prove a residual singleton fiber after perturbation in any prescribed wall patch, including the rank-one case. References 33–34 use C054(B) and 788781(T1) to produce a same-genus singleton by a localized change. The fixed exceptional pair in the target has undergone no such change. The comparison zero modes of reference 20 and the mixed incidence of references 15 and 24 retain their printed scopes. References 35–36 give sectorwise energy divergence for the toroidal limits under their stated hypotheses.

For fixed equal-data bodies, (26) constrains their two actual continuations even on hidden fluid. If the materials are disjoint above a level below \(b_F(n)\), a connected piece of one differing chamber must reach both physical walls there. In the strictly nested case reference 14 reduces equality to a complete shell eigenfunction reproducing \(p_d\) throughout \(D_+\). Proposition 14 shows that even exact interior and exterior agreement for all four real incoming and outgoing layer components can be realized by two displaced sheets. A single physical inner sheet still requires a complete zero wall of the actual continued field.

The complex-zero and focal constraints apply to fixed measured fields. They force the convex carrier to contain the centerline hull for round tubes around arbitrary space curves. Corollary 13a gives singleton data with arbitrarily many distinct cap heights passing the full paired-zero test. Formula (23) bounds the angular order of an exceptional match and allows an isolated zero at the prescribed incidence. The finite azimuthal spectrum theorem excludes that construction for a nonaxial body, while general scattered fields can have infinitely many modes. For a regular planar section, (27)–(28) determine the difference of the physical Cauchy data from the capped conormal transform. A full far-field match does not give this split. Proposition 22 obstructs a small deformation of the original integration cycle, and Proposition 23 exhibits a single atomic term acquired by continuation of a true unit-plane response. The visible-planar-patch result in Proposition 24 requires a reflecting patch on both candidates. The relative kernel in Proposition 25 loses its common output immediately for the stated mixed illumination. Proposition 26 excludes a finite real multipole representation, including at multiple centers, while leaving arbitrary physical conormals admissible. In Proposition 27 a continuation of a matched mixed-incidence field recovers the exact unit plane and the same outgoing field but loses both real wall traces. Proposition 28 does carry the zero hypersurface through a contact when the actual field extends through every real wall point touched by its circle. An arbitrary fixed pair need not supply those extensions. Propositions 29–30 distinguish the two signs at a nonreal contact without producing a physical continuation through it. The boundary jet in (32) applies on the accessible contact line, and rank two in the fluid allows exceptional zero surfaces. The nonumbilic case in Proposition 36 gives actual source area for every strictly nested hypothetical pair. Under a different illumination Proposition 37 has two radiating legal walls and distinct source and target phase ratios on an open grazing family. Proposition 38 excludes some continuously distributed source phases. A small shared material forces a discrepancy in a hidden chamber by Proposition 39; the data alone do not give equality in that chamber. The energy in Proposition 34 vanishes on a repeated level. Neither an unconditional uniqueness chain nor an exact distinct pair at the prescribed pure plane is available. No candidate has been submitted to the original verifier.
