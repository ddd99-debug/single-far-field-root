# A necessary regularity condition on both walls of an exposed crossing

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix the prescribed \(k>0,d\in S^2\). Suppose two realizers \(A,B\) have the same full column. Take a regular open arc of transverse intersection of their walls, exposed in the sense that the local common fluid sector is in the unbounded common exterior. Suppose the tangent planes are not orthogonal. Use the arclength, transverse coordinates, leading coefficient \(A_0\), phase ratio \(\rho\) and twist \(\tau\) of Lemmas I and II below. We assume a fixed transverse vanishing degree \(m\) on this arc with nonzero coefficient throughout, and
\[
                         \tau(s)\rho'(s)\ne0 .
\]
At each compact subarc the following holds. On wall \(A\), choose the ray in its tangent plane normal to the rim forming an acute angle with the tangent ray of wall \(B\) into the \(A\) fluid. At every sufficiently small positive displacement along this first ray in the real normal section (return to the wall by a displacement along its normal at the rim), wall \(A\) and its actual total up to it are locally Gevrey of order 128. The identical assertion holds interchanging the two walls and recomputing the ray. This permits the offset point to be inside the other material. Uniform bounds as the offset tends to zero, regularity through the rim, and uniqueness are not asserted.

## Proof

We first detail the estimates invoked in Lemma I for the true complex continuations. Write the two components for \(A\) as \(U^+=U_A,\ U^-=\overline{U_A}\). They have smooth extensions to all real space with Helmholtz residuals flat on the wall and supported in \(\bar A\). In a compact collar extend the smooth normal Taylor jets to the inner side by summing their Taylor monomials with cutoffs equal to one at the wall and supported close enough that the \(j\)-th term and its derivatives through order \(j-1\) are bounded by \(2^{-j}\), then cut off farther inside. The planes plus outgoing and incoming volume potentials of the negative residuals equal these extensions by whole-space uniqueness. At a target \(Z=P+iV\) write its characteristic circle for the real points \(y\) with \((Z-y)^2=0\). It is the circle of center \(P\), radius \(|V|\) in the plane perpendicular to \(V\), a singleton if real. When the circle lies outside the closed material continue the volume representation from real points along paths of such targets, by the roots continued simultaneously over the compact source set. Its jets agree there with the corresponding genuine continuation by local identity.

For interior sources \(y\), writing \(l\) and \(r\) for signed component along \(V\) and perpendicular length of \(y-P\),
\[
 |(Z-y)^2|^2=(l^2+(r-|V|)^2)(l^2+(r+|V|)^2).
\]
Hence \(|(Z-y)^2|\ge\operatorname{dist}(y,\partial A)^2\) for all these targets and their contact limits. All fixed derivatives of the kernels on a bounded target set cost at most fixed inverse powers of this wall distance, absorbed by flatness. At \(Z=p+O(\delta)\) on lifts reached by paths of targets that stay \(O(\delta)\) from \(p\) starting at real points, the sources within wall distance \(C\sqrt\delta\) contribute \(O(\delta^N)\) to each fixed jet for arbitrary \(N\), also in the base Taylor coefficients. For the other sources the roots are near positive along the whole path since \((Z-y)^2/|p-y|^2=1+O(\sqrt\delta)\) there. Taylor expansion on the straight segment to \(p\) uses the same integrable dominations for those sources; the Taylor jets at \(p\) are the true smooth real ones by one-sided real approach. This proves the finite-order expansions on ordinary contacts and open sides used below. Uniformity on compact subarcs follows from the fixed smooth bounds and normal collars.

The two local computations below are included with their own notation. All assumptions about nonvanishing leading transverse order have been stated as hypotheses, so no density theorem for regular arcs is needed. The argument below uses only the varying-phase part.

### Lemma I. An entire circle of positive short roots at an actual nonorthogonal crossing

## statement

Let two original bodies \(A,B\) have equal full columns, and take an exposed transverse rim whose two tangent planes are not orthogonal. Choose a regular open subarc on which the first nonzero transverse degree \(m\) of the physical total is constant with nonvanishing coefficient.  Parametrize the arc by arclength \(s\), point \(p(s)\), tangent \(e\). Put \(e_2=\nu_A\) and choose \(e_1\) tangent to \(A\), orthogonal to the rim, so the \(B\) tangent ray pointing into the \(A\) fluid is \(\cos\alpha\,e_1+\sin\alpha\,e_2\) with \(0<\alpha<\pi/2\). The angle is locally constant as recalled below. Write \(a=\cot\alpha\). On \(A\) in the normal section take
\[
             y_\delta=p+\delta e_1+O(\delta^2)e_2,\qquad \delta>0.
\]
For all sufficiently small \(\delta\), **every** unit tangent \(v\) to \(A\) at \(y_\delta\) has a simple regular common root
\[
 Z=y_\delta+\delta L_\delta(\nu_A(y_\delta)+iv),\qquad
 L_\delta=\frac1{a-i(v\cdot e_1)}+O(\delta).
\]
Its circle touches \(A\) only at that foot with strict quadratic clearance, and \(\Re L_\delta\) stays bounded below by a positive constant. The common graph arrives there from the actual zero sheet on the \(B\) wall in the local \(A\) fluid. All statements are uniform on compact regular subarcs. They apply also after exchanging \(A,B\). The contacts are local to the seam and need not be global supports.

## proof

The two fields agree on the unbounded exterior sector by Rellich. Their smooth jets agree on the rim from that sector. Near it the fluid side of \(B\) adjoining the part of its wall inside the \(A\) fluid belongs to this sector. Thus \(U_A\) vanishes on that part of the \(B\) wall. This uses only local transversality and exposure. In coordinates \(p(s)+t e_1(s)+X e_2(s)\) put
\[
        H_j(t,X)=\frac{(t+iX)^j-(t-iX)^j}{2i},\qquad
        C_j(t,X)=\frac{(t+iX)^j+(t-iX)^j}{2}.
\]
The degree \(m\) transverse polynomial is harmonic since the transverse Laplacian is the only part lowering degree by two. Its two ray zeros give \(A_0(s)H_m\) with \(A_0\ne0,\ \sin(m\alpha)=0\). Thus the angle is locally constant. In all three fixed coordinates at \(p\), the homogeneous degree \(m\) term is the same: all lower transverse coefficients vanish on the subarc. For the reflected component use \(\overline{A_0} H_m\). 

We describe carefully the uniform complex blow-up being used. At targets \(p+\delta Z'\) with \(Z'\) bounded and the entire characteristic circle in the own fluid of \(A\), the continuation on the short physical lift has the ordinary Taylor expansions from \(p\) in complex variables, to every fixed order, also after each fixed derivative. For the applications here the lifts arise by real approaches or paths of bounded \(Z'\) from them. Use the smooth extension with flat residual above. Outside the inner wall collar of width \(C\sqrt{\delta}\) the radicals stay on the near-positive choice throughout such paths by comparison with \(|p-y|^2\) at each source \(y\). In that collar every fixed jet of the integral is \(O(\delta^N)\) for every \(N\) by flatness and the circle distance estimate. Taylor expansion off the collar uses the same integrable bounds as above on the straight interpolation to the base. This proves the stated expansions without assuming analytic wall coordinates. Limits also hold for the ordinary tangencies below, either by the flat densities or by integration by parts on the surface.

Write the scaled target in coordinates \(X,t,z\) along \(e_2,e_1,e\). Up to \(O(\delta)\), the scaled ruling has coordinates \(L,1+i v_1L,i v_3 L\), where \(v_1=v\cdot e_1,\ v_3=v\cdot e\). Its intersection with the leading \(B\) plane \(t=aX\) is \(L=(a-i v_1)^{-1}\). This is a simple zero of \(H_m\) along the ruling, with derivative bounded away from zero uniformly, since \(X=L\ne0\) and the different linear factors of \(H_m\) meet only at \(t=X=0\).

For \(L'\) on a small closed disk about \(L\), \(\Re L'>c>0\). The actual circles at \(y_\delta+\delta L'(\nu_A+iv)\) have their supporting point \(y_\delta\) in the tangent plane there. At every other point their outward normal height above that plane is bounded below by \(c'|y-y_\delta|^2/\delta\): on the circle \(2\delta\Re L'\) times the displacement along the normal projected into the circle plane, with the appropriate fixed normalization, gives a quadratic bound. More explicitly the vector from the foot to the center is \(\delta(\Re L'\nu_A-\Im L' v)\); the projection of \(\nu_A\) onto the circle plane equals \(\Re L'\) times this vector divided by \(\delta |L'|^2\). The displacement from the foot dotted with this vector is half its squared length. The wall departs from its tangent plane by at most a fixed multiple of that square, proving the assertion and nonfocality for small \(\delta\). Such circles are accessible by a small outward translation, then contraction of the imaginary displacement in the local fluid. Equivalently for fixed small positive translation use the short path keeping the scaled center fixed and shrinking the imaginary displacement, for which the planar clearance increases as the radius decreases. In the limiting planar contact chart the derivative of clearance along this contraction is strictly positive, and this persists near contact for the actual scaled wall.

On this complex \(L'\)-disk the field is holomorphic as a uniform limit of the translated germs. Its first component divided by \(\delta^m\) differs from \(A_0 H_m(1+i v_1L',L')\) by \(O(\delta)\) with derivatives. Thus the first root \(L_\delta\) exists with the stated expansion and is uniformly simple in scaled variables.

We verify the common-graph assertion, which does not follow from the two leading polynomials alone. Write \(Z_0=(L,aL,i v_3L)\) in scaled coordinates, allowing the \(O(\delta)\) variation of \(v\); along the limiting construction take its normalized tangent projection onto \(\operatorname{span}(e_1,e)\), changing coordinates by \(O(\delta)\). The segment
\[
                  \Re Z_0+i h\Im Z_0,\qquad 0\le h\le1
\]
lies on the leading \(B\) plane. Its circle has minimum normal height \((1-h)\Re L\) over the limiting \(A\) plane since \(\Im(t,z)=(v_1,v_3)\Re L\) there. Along the segment \(X\ne0\) and the derivative of the first polynomial in the ruling direction stays uniformly nonzero. For the true scaled problem start the segment at the real \(B\) point differing from \(\Re Z_0\) by \(O(\delta)\) (vary its \(t\) coordinate) and end it at the first root just found. The new straight interpolation differs in \(C^1\) by \(O(\delta)\), and has minimum clearance at least \(c(1-h)\) in scaled units for \(h<1\). Away from the end this follows by compactness, and near the end by the nondegenerate minimum defining the smooth clearance with negative \(h\)-derivative uniformly separated from zero, since the scaled real wall converges smoothly to its plane.

Along the interpolation the scaled first function has residual \(O(\delta)\) also in its first path derivative, hence \(O(\delta(1-h))\) by its end value. Correct along the fixed complex ruling direction by \(O(\delta(1-h))\) to solve the first equation, using the uniform simple derivative and bounded second derivatives on disks of radius \(c'(1-h)\) in the open chamber. This follows directly by the one-variable Taylor estimate and Rouché on disks of sufficiently large constant times \(\delta(1-h)\), using the initial simple zero when \(h=0\). The corrections stay on the open side and are unique near zero, so they join along the path. At its real start the first regular graph is common by the actual Dirichlet wall patch. The identity theorem follows along the regular graph to the end, and the local connected adjacent side is common by the transversality of the ruling derivative as detailed just below Lemma II. Taking limits proves the result for both components.

### Lemma II. The true phase separation of all short roots, including both end directions under twist

## statement

In Lemma I let \(\rho(s)=\overline{A_0(s)}/A_0(s)\), let \(\tau=e_1'\cdot e_2\), and put \(L=(a-i v_1)^{-1}\). Write \(\rho_A(\delta)\) for the true ratio \(\overline{q_A}/q_A\) at \(y_\delta\), and \(\rho_B(\delta,v)\) for the ratio of the second and first ruling derivatives on the arriving zero graph. Both are defined for small positive \(\delta\). Then
\[
          \rho_B(\delta,v)-\rho_A(\delta)
                     = i\delta\,v_3 L\,\rho'(s)+O(\delta^2).
\]
On each compact subarc with \(\tau\rho'\ne0\) there is a uniform \(c>0\) such that
\[
       |\rho_B(\delta,v)-\rho_A(\delta)|\ \ge\
                       c\delta (|v_3|+\delta)
\]
for the **whole** real unit tangent circle, at small \(\delta\).

## proof

Work at a fixed foot parameter \(s=s_0\). Use real tubular coordinates \(p(s)+t e_1(s)+X e_2(s)\) and their finite jets also for complex substitutions. Put \(A=A_0(s_0)\), \(V=U^- -\rho(s_0) U^+\). The transverse coefficients of \(V\) through degree \(m\) vanish at \(s_0\). Its degree \(m+1\) coefficient vanishes there as well. Indeed the transverse Laplacian of that coefficient is zero by the equation, since longitudinal terms have not yet entered and all lower transverse coefficients of \(V\) at the foot vanish. Both rays give zero values and \(\sin((m+1)\alpha)\ne0\).  The degree \(m\) coefficient of \(V\) as a function of \(s\) is \(B(s) H_m\), with
\[
 B(s)=\overline{A_0(s)}-\rho(s_0) A_0(s),\qquad B'(s_0)=A\rho'(s_0)=C.
\]
Thus the first possibly nonzero full homogeneous polynomial of \(V\) at degree \(m+1\) is \(C z H_m(t,X)\) in fixed coordinates. At the scaled endpoint the leading \(z\)-coordinate is \(i v_3 L\). The ratio of derivatives uses the simple derivative of \(H_m\) there and \(H_m=0\) at leading order. Since \(\rho_A=\rho+O(\delta^2)\), the first display follows. All uses of Taylor expansion follow from the flat-source estimates of Lemma I; the expansions do not require an analytic coordinate transformation across the rim.

For the second order let \(D=B''(s_0)\). The transverse degree \(m+2\) coefficient \(P\) of \(V\) at this foot satisfies
\[
           \Delta_{t,X} P=-D H_m+2m\tau C C_m .
\]
In detail, with curvature components \(\kappa_i=e'\cdot e_i\), \(h=1-\kappa_1 t-\kappa_2 X\) and \(J=-X\partial_t+t\partial_X\), the metric is
\[
 h^2 ds^2+(dt-\tau X ds)^2+(dX+\tau t ds)^2 .
\]
The Laplacian is \(\Delta_{t,X}-h^{-1}(\kappa_1\partial_t+\kappa_2\partial_X)+h^{-1}(\partial_s-\tau J)h^{-1}(\partial_s-\tau J)\), by substitution in divergence form. At degree \(m\) at \(s_0\) the only surviving inhomogeneity is \(D H_m-2\tau C J H_m\), giving the displayed equation. Wall shifts of lower terms contribute zero at that foot. With \(r_\perp^2=t^2+X^2\) and \(b_0=m\tau C/(2(m+1))\) we get
\[
 P=-\frac{D}{4(m+1)}r_\perp^2 H_m+
           b_0\big(r_\perp^2 C_m-C_{m+2}-\tan\alpha\, H_{m+2}\big).
\]
Indeed \(\Delta(r_\perp^2 H_m)=4(m+1)H_m\), and likewise for \(C_m\). The bracket vanishes on the second ray because \(1-\cos(2\alpha)-\tan\alpha\sin(2\alpha)=0\). The two ray values fix the harmonic correction since \(\sin((m+2)\alpha)\ne0\) by the nonright angle.

Differentiate in the polar angle at each ray and divide by the angular derivative of \(A H_m\). The coefficients of squared transverse distance in the two derivative ratios at fixed \(s_0\) are
\[
 d_1=-\frac D{4(m+1)A}-\frac{(m+2)\tau\rho'}{2(m+1)}\tan\alpha,\qquad
 d_2=-\frac D{4(m+1)A}+\frac{(m+2)\tau\rho'}{2(m+1)}\tan\alpha .
\]
The wall shifts of order two or higher and the higher terms of the denominator do not contribute at this order to the ratio for \(V\), which starts two transverse orders later at \(s_0\). On a regular graph the ratio is the same for any transverse differentiation.

Now let \(|v_3|=O(\delta)\), \(v_3=\delta h_0\), and \(\sigma=\pm1\) the limiting sign of \(v_1\). Then \(v_1=\sigma+O(\delta^2)\) and \(L=\sin\alpha\,e^{i\sigma\alpha}+O(\delta^2)\). At the foot
\[
         e\cdot\nu_A(y_\delta)=-\tau\delta+O(\delta^2)
\]
by symmetry of the normal derivative on tangent vectors, since \(e_2'\cdot e_1=-\tau\). The varying \(s\)-coordinate of the complex endpoint is
\[
        s_0+\delta^2 \sin\alpha\,e^{i\sigma\alpha}
                        (-\tau+i h_0)+O(\delta^3).
\]
Indeed the displacement along the fixed rim tangent has just this leading term, and changing to tubular longitudinal coordinate introduces a relative \(O(\delta)\) correction. Its complex transverse distance along the second ray to first order is \(\delta e^{i\sigma\alpha}\), meaning the coefficient of the unit vector \((\cos\alpha,\sin\alpha)\). These are finite Taylor coordinate calculations at a nonzero scaled root. For clarity the angular derivative in the transverse plane can be used there because it is transverse to the scaled graph. The values of the angular derivatives of \(V\) through degree \(m+2\) under this scaling come only from \(B'(s_0)(s-s_0)H_m\) and \(P\); the degree \(m+1\) coefficient vanishes at \(s_0\), and its variation contributes \(O(\delta^{m+3})\). Thus no analytic continuation of the real conormal along the smooth seam is being assumed.

Consequently the discrepancy divided by \(\delta^2\) is
\[
 \rho'\sin\alpha\,e^{i\sigma\alpha}(-\tau+i h_0)
                  +d_2 e^{2i\sigma\alpha}-d_1+O(\delta)
\]
uniformly for bounded \(h_0\). If \(\rho'\ne0\), then \(D/(A\rho')\) is real: \(D=\overline{A_0''}-\rho A_0''\) and \(A\rho'=\overline{A_0'}-\rho A_0'\) belong to the same real line. After division by \(\rho'e^{i\sigma\alpha}\) the real part is
\[
                 \frac{\tau\sin\alpha}{m+1}+O(\delta).
\]
This is nonzero under the twist assumption. It gives the desired bound for bounded \(h_0\); for \(|v_3|\ge K\delta\) with \(K\) sufficiently large the first-order estimate gives the bound directly.


### Passage to the physical patch

We apply the local theorem in the appendix below. For \(y_\delta\) the real conormal is \(m A_0\delta^{m-1}+O(\delta^m)\) by the transverse polynomial and the wall expansion. Its ratio with the reflected entry is therefore defined. The ruling derivative of the first component stays nonzero by Lemma I. The independence required in the appendix follows from Lemma II for the entire direction circle.

Here are details of availability and the determination. At an ordinary single contact, signed clearance is smooth by taking the minimum over the circle, by strict second variation and separation off the minimum. Its differential at the contact is \(\Re((\nu+i v)\cdot dZ)\) by differentiating \((Z-y_{\rm min})^2=0\). The two components are smooth up to this face, by the flat-density argument above (for each interior source the branch extends locally there, and the bounds are integrable at every order). Since the first field has nonzero derivative along \(\nu+i v\), the graph where it vanishes meets the face transversely: the clearance covector annihilates this complex ruling direction, so its restriction to the complex tangent plane of the graph is nonzero. A smooth local extension and the implicit function theorem give a connected one-sided graph on a smaller patch. Thus the common-graph conclusion in Lemma I extends from the constructed path to this adjacent side by analytic identity. Simplicity and these properties persist for small changes of frame by uniqueness on the interior and the same transversality.

Use a fixed sufficiently large positive conformal parameter in the local theorem, independently of the twist symbol. Its size can be chosen uniformly in the normal charts by compactness and bounded curvature. We have \(\Re(1/(\delta L_\delta))=a/\delta+O(1)\) uniformly. Hence all transformed ruling parameters have strictly positive real parts and are \(O(\delta)\). The complex quadratic-distance identity in the appendix preserves local circle avoidance on the open side, since the entire small circle and its small perturbations are in the real coordinate neighborhood. The short continuations here are on the determination from the actual local real exterior. In detail the inner sources at distance at least \(C\sqrt\delta\) from the wall have the near-positive roots along both the paths of Lemma I and a path in the transformed supporting side from a local real point (keep \(z\) real and use \(\Re a,\Re b>0\) in the transformed notation). These paths can stay \(O(\delta)\) from the rim point. For a common nearby open target the choices of roots agree on the entire closed material by connectedness, since the circle misses it and the two choices agree at a fixed interior source. Equivalently apply uniqueness to the flat volume integrals at that target. This also fixes the boundary limits. Outside the fixed source patch the layer is analytic on a uniform small complex ball, and the local transformed graph has uniform strict support there on its source chart. Consequently the circles and rectangles of the appendix can be chosen sufficiently small at each marked root. Its availability convention is met, including small frame changes: the simple root graph there for \(\Re a>0,z\) real is on the connected adjacent side just described. The local patch in the theorem can depend on the fixed offset, and compactness of its direction circle gives the finite cover there. This proves the result for \(A\).

Interchanging the walls changes the transverse orthonormal frame along the arc by a constant orthogonal matrix, because the angle is constant and the signs are locally fixed. The leading real polynomial in the new coordinates is again a real nonzero multiple of \(H_m\), by its two ray zeros, so the complex leading coefficient changes by a nonzero real constant and the phase ratio is unchanged. The twist changes at most by sign, as does the arclength derivative on reversing orientation. The hypotheses therefore hold on that side as well.

## Appendix. Complete local theorem and proof, with separate notation

# Local regularity from one positive complex root in each tangent direction

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0,d\in S^2\). At a point of the smooth wall of an arbitrary reference, use orthonormal coordinates centered there with outward normal \(n_0\), and choose a real constant \(\tau\). Use the special conformal coordinates
\[
 Z=\frac{x-\tau x^2 n_0}{1-2\tau n_0\cdot x+\tau^2 x^2},\qquad
 x=\frac{Z+\tau Z^2 n_0}{s(Z)},\qquad s(Z)=1+2\tau n_0\cdot Z+\tau^2 Z^2 ,
\]
where squares are bilinear. Only a local chart with positive real denominator is used. Assume the conormal of the physical total is nonzero at the point. Take \(\tau\) so that the transformed wall is strictly convex from the material side with positive principal curvatures on a small patch. This can always be done locally since the signed graph height has quadratic part decreased by \(\tau\) times squared tangent distance. Form the pair
\[
                    U(Z)=s(Z)^{-1/2}(U_H(x),\overline{U_H(x)})^t
\]
on the real exterior in the chart. Write \(q=\partial_\nu U\) on the transformed wall.

Use the following condition on a neighborhood of the point. In the transformed coordinates, at every wall point \(y\) of the neighborhood and every real unit tangent \(v\), there is an available simple common root of the two components at
\[
                        y+\lambda(\nu(y)+iv),\qquad\Re\lambda>0,
\]
with the two-vector of ruling derivatives independent of \(q(y)\). Use the definition in Appendix Q of availability, requiring persistence of the simple common graph on the open side in a neighborhood of frames. The roots are **local**: the parameter patches, the small circles in \(b=2\lambda\) in that definition and the nearby open sides lie in the complex neighborhood where the physical fields are given by their local layer integrals and the holomorphic remainder described below. In particular this holds for sufficiently short roots on the adjacent physical determination. No extension through a singularity to a different sheet is permitted. Only finitely many uniform contact charts are needed near one whole tangent circle, by compactness.

Then the physical wall and the physical field up to it are locally Gevrey of order \(128\) on a smaller patch. The same statement is valid about any point of such a neighborhood. The body may be nonconvex with arbitrary topology. At the chosen center the original ruling parameter \(\lambda_{\rm old}\) changes by
\(1/\lambda=1/\lambda_{\rm old}-2\tau\). Hence very short roots with uniformly large positive real part of \(1/\lambda_{\rm old}\) can be used even on a concave chart, provided the simple common graph and independence conditions hold. This conclusion is a local regularity restriction, not analyticity or uniqueness.

## Proof

Appendix Q gives the complete global constant-coefficient argument and defines its notation. We provide the localization and variable-kernel estimates here. The proof does not assume that material outside the patch lies below any of its tangent planes. All directional derivatives have their vectors frozen before any moving-frame evaluation.

### 1. Transformed local representation

The three-dimensional Kelvin formula gives
\[
                \Delta U=-V U,\qquad V=k^2/s^2 .
\]
This also follows by applying inversion twice with an intervening translation and the identity \(\Delta(|x|^{-1}f(x/|x|^2))=|x|^{-5}(\Delta f)(x/|x|^2)\). The derivative of the inverse coordinate map is \(s^{-1}\) times an orthogonal matrix at real points. In the local representation by the plane minus the true single layer split off a small source patch with smooth cutoff equal to one on a smaller chart. After transformation the pair is an analytic vector minus
\[
       \int \frac{\cos\sqrt{k^2 (Z-Y)^2/(s(Z)s(Y))}}
                         {4\pi\sqrt{(Z-Y)^2}}\, q(Y)\chi_0(Y)\,dS_Y.   \tag{1}
\]
Indeed squared distances acquire the factor \(1/(s(Z)s(Y))\); the surface element acquires \(s(Y)^{-2}\), and the conormal transforms to \(s(Y)^{-3/2}\) times the physical conormal because the trace is zero. The sine terms are analytic, and sources not kept in the local cutoff are separated. All formulas therefore hold on sufficiently small uniform chart neighborhoods with the analytic parts defined on full complex balls there, and the square root continued from the real exterior in the strictly separating tubes for the local sources. The transformed analytic terms can include contributions from any other portion of the original boundary. The conformal map preserves complex null lines locally, by the distance identity or direct substitution; its differential acts by a nonzero scalar times an orthogonal map at each real anchor, and the factor of the field is common to the two components. This verifies the parameter formula at the center and preservation of projective comparisons on the specified lifts.

Use nested relatively compact charts so that all sources in (1) satisfy in every relevant support frame
\[
 X_Y=n\cdot(Y-y(n))\le -c |Y-y(n)|^2
\]
with \(y(n)\) the local inverse Gauss map. Shrink the original patch and then choose a smaller normal chart if necessary. Here and below \(X\) denotes normal height, \(T\) the real tangent-plane coordinates. Use the harmonic leading spectrum
\[
              C(n,p)=\int q(Y)\chi_0(Y)
                 e^{r X_Y+i p\cdot(Y-y(n))}\,dS_Y,\qquad
                     r=|p|,\quad p\perp n .
\]
It is rapidly decreasing as in Appendix Q. Write \(C_A\) when inserting an analytic scalar coefficient \(A(Y)\), always holomorphic on a fixed complex neighborhood of the source patch and bounded by one there. Uniform estimates remain valid with an extra fixed constant when this bound is constant. Such a coefficient may depend on the normal and on auxiliary complex parameters, but in the estimates using the angle of \(p\) we take it independent of that angle.

### 2. Weighted records

Choose a smooth weight \(0\le d_0(n)\le1\) supported compactly in the small chart of available contacts, positive at the normal in question. Write \(d_x=d_0(n_x)\) at the normal of the closest wall point, \(s_x\) for the normal distance in a fixed exterior collar, and
\[
           p_j=2(j-B)_+,\qquad B=24,\qquad \sigma=128.
\]
Use a collar of fixed small thickness over a chart wider than the support of the weight, and set
\[
 \begin{split}
   S_j&=\| d_0(n)^{p_j}r^j C(n,p)\|_{L^2(dp\,dn),\ r\ge r_0},\\
   I_j&=\| d_x^{p_j}D_e^{j+1}U\|_{L^2(dx\,de)},\\
   M_j&=1+S_j+I_j .
 \end{split}                                                         \tag{2}
\]
Here \(e\) ranges over the real unit sphere, \(r_0>1\) is fixed sufficiently large, and low orders with power zero are on the fixed charts including their collars. All widths may be adjusted on fixed subcharts; outside the collar at fixed positive distance all field estimates have analytic bounds. Suppose the sequence in (1) of Appendix Q, with these \(M_j,\sigma,B\), is unbounded. On its record orders use exactly the weights \(w_j\) of that appendix. Thus \(M_m=w_m,\ M_j\le Cw_j\) for \(j\le m\). All uses of \(o(w_m)\) concern these records. We give estimates with extra polynomial slack.

Some details on the weighted bookkeeping will be useful. In the product estimate (3) of Appendix Q the same proof allows \(0\le d\le 1\) integral, the offset of the other factors up to 12 instead of 10, and the polynomial factors \((1+l)^{12}\) instead of sixth powers. It also allows replacing their \(w_{l+12}\) by \(w_{l+12} (l!)^2/((l-12)_+!)^2\), since this ratio is at most \((1+l)^{24}\). At the convolution step with sum \(N\) and added index \(l\le N/2\), the ratio relative to the main sequence \(A_N\) is bounded by
\[
                    C(1+l)^{36}\binom{N}{l}^{1-\sigma}.
\]
This follows by the same factorial comparison, with \(B=24\). Summation gives \(O(N^{1-\sigma})\): use the first index separately and \(\binom N2\) for the rest. One may instead include pure coefficient factors with divided Taylor bounds \(C^{l+1}(l!)^2\). They fit \(K(1+l)^{12}w_{l+12}/l!\) since a fixed geometric factor to the power of \(l\) is absorbed by the factorials at large \(l\) and by fixed constants at small \(l\). The same is true for a pure coefficient as largest factor with the main offset 0 or 1. For a product with \(h\) added factors a cost \((1+j)^{2h}\) at total \(j\) is allowed by multiplying the convolution at each partial sum \(N\) by \(C N^4\), by the partial-product bound in Appendix Q following (9). The resulting ratio sum is \(O(N^{5-\sigma})\); the ordered product induction and the last-step estimate remain valid with this change. Consequently for at least two factors the gain relative to the undivided main weight \(w_{j+d}\), after restoring \(j!\), is at most \(C(1+j)^{17-\sigma}\). We will also use the last-step version at \(j=m,d=1\), with bound \(C m^{18}w_m\) after restoring \(m!\). In using that version there is no estimate of an actual order above the record.

For weighted estimates with total index \(j\), distribute \(d^{p_j}\) at a common point to the factors with largest index using the main offset, others with offsets \(\le12\). The sum of the required powers is at most \(p_j\) for main offset zero, or \(p_{j+1}\) for offset one. This follows from \(\sum_i(l_i-a_i)_+\le(\sum_i l_i-\min_i a_i)_+\), with the sharper bound obtained by subtracting the sum of the shifts on the active indices. In particular if the main index is inactive and another is active, all other active factors have shift at least 12. For clarity when using main shift \(B\), a single non-main active index would have to have \(l_i>12\), so the inactive largest index is also at least 13. This supplies the missing shift; two active non-main indices supply at least 24. These observations apply also when shrinking the offsets of selected factors. Products in physical space for Section 3 of Appendix Q may use offset 5 instead of 12 on the smaller factors. Derivatives of a spatial weight cost at most \(C(1+j)\) and one power of \(d_x\) per derivative. In the spatial estimates an undifferentiated jet of order \(r\) costs \(w_{r-1}\) with power \(p_{r-1}\); a first derivative costs \(w_r\) with power \(p_r\). Thus a derivative falling on a weight is paid by the saved two powers per spatial order, with powers zero requiring no differentiation. The directional polynomial estimates of Appendix Q give for a jet of order \(r=l+1\) an \(H^1_x\) estimate with angular supremum and weight \(d_x^{p_{l+1}}\) costing \(C(1+l)^4 w_{l+1}\), and the corresponding \(C^1_x\) bound with weight \(d_x^{p_{l+4}}\) costing \(C(1+l)^6w_{l+4}\). Use (2), the spatial derivatives of the weighted functions and fixed \(H^2\) embedding for the latter. The same estimates allow mixed directions with a factor \(C^{1+a}\) for \(a\) exceptional slots among identical real directions, also for complex exceptional slots of bounded norm. Indeed expand the exceptional slots in a fixed real basis, or use polarization in those slots after the one repeated exceptional direction estimate of Appendix Q; the polarization cost is at most \(a^a/a!\). Low orders on fixed subcharts require only fixed smooth bounds.

### 3. A derivative to spare for analytic source multipliers

We need an estimate with **no exponential loss** for changing the local conormal by an analytic multiplier. For \(1\le j\le m\) we claim, uniformly in \(A\),
\[
 \|d_0^{p_j} r^{j-1} C_A(n,p)\|_{L^2(dp\,dn)}
 \le C \left[(1+j)^{32}\sqrt{w_j w_{j-1}}
             +C_1^{j+1}(j!)^6\right]=:E_j .                          \tag{3}
\]
In particular \(E_j\le C w_j\) and \(E_m=o(m^{-10}w_m)\). All spectral norms in this proof start at the fixed large \(r_0\) unless otherwise specified.

We may take \(j>4B\); finitely many small orders use smoothness and uniform Cauchy estimates on \(A\). For a fixed frame let \(d=d_0(n)>0\). On its supporting graph \(X=f(T)\) use a Gevrey-2 cutoff within \(|T|\le c d/j\), equal to one on the concentric half disk. Its derivatives of order \(l\) are bounded by \(C^{l+1}(l!)^2(j/d)^l\). Here \(c\) is small and fixed, so \(d_0(\nu(Y))\) and \(d\) can be interchanged to any power up to \(2j\) at bounded cost. On the complement, use \(l_0=2B+6\) integrations by parts along \(v=p/r\) with the tangential phase derivative, retaining the exponential bound and using smoothness of the fixed density. This gives
\[
      C(j/d)^{l_0}r^{-l_0}\exp(-c' r d^2/j^2).
\]
The \(L^2(r\,dr)\) cost after \(d^{p_j}r^{j-1}\) is bounded by
\(C^{j+1} j^{2j}(j!)^2 d^{\,l_0-2B}\)
by the substitution \(r d^2/j^2\). This is sufficient. All integrations are on a compact graph chart with the original cutoff.

On the inner cutoff use the phase
\[
                    \Phi=v\cdot T-i f(T).
\]
For fixed transverse coordinate \(u\cdot T,\ u=n\times v\), integration by parts \(j-1\) times in \(v\cdot T\) replaces the amplitude times \(r^{j-1}\), up to a unit constant, by
\[
  (\partial_v\Phi)
  \left((\partial_v\Phi)^{-1}\partial_v\right)^{j-1}
      \left(\frac{q\,A\,\chi_{\rm in}\sqrt{1+|\nabla f|^2}}
                  {\partial_v\Phi}\right).                          \tag{4}
\]
We use a common frame neighborhood where one fixed scalar component \(U_1\) has nonzero derivative in the \(n\) direction at all relevant points. The quotient in parentheses is an analytic function of the Cartesian point and first field derivatives, multiplied by the cutoff. Indeed \(f_l=-(\partial_l U_1)/(\partial_n U_1)\) for each tangent coordinate, and \(q\sqrt{1+|\nabla f|^2}=(n-\nabla f)\cdot\nabla U\). All denominators are uniformly separated from zero. Formula (4) is a differential identity on the real graph; its repeated derivatives are computed by formal inversion of the complex parameter \(\Phi\), which needs no analytic real wall.

We give details of this computation and the estimates. At a running graph point \(Y\) set
\[
       t_0=\frac{v+f_v n}{1-i f_v},\qquad \eta=n+i v.
\]
Then \(t_0\) is a unit **real** direction times a complex number of modulus one. In the complex formal increment \(s\) of \(\Phi\), at fixed \(u\cdot T\), the graph increment is \(s t_0+z(s)\eta\). The first vector has phase increment one, the second zero, and
\[
 z=L(s,z),\qquad
 L=-\frac{1}{\partial_\eta U_1}
              \sum_{l\ge1}\frac{D_{s t_0+z\eta}^{l+1} U_1}{(l+1)!}.
\]
The denominator is nonzero since it equals \(\partial_n U_1(1-i f_v)\). With \(\mathcal A(s,z)\) the formal expansion of the quotient in (4) at \(Y+s t_0+z\eta\), use
\[
 [s^{j-1}]\mathcal A(s,z(s))
  =[s^{j-1}]\mathcal A(s,0)
   +\sum_{h\ge1}\frac{1}{h}
      [s^{j-1}z^{h-1}]\mathcal A_z(s,z)L(s,z)^h .                      \tag{5}
\]
This is formal Lagrange inversion, as in Appendix Q. Multiplication by \((j-1)!\) gives the derivative in (4).

Here is an explicit accounting for (5) in the \(L^2\) norm on the graph. Expand the analytic function of first derivatives by its convergent Taylor coefficients at the base jet and expand the cutoff formally. Apart from fixed constants to the number of factors, each positive index \(l\) contributes one of the following before restoring the factorial:
* a field derivative of order \(l+1\) divided by \(l!\), from a first-derivative increment or an \(L\) factor;
* a bounded analytic coordinate coefficient of size at most \(C^{l+1}\), or the single cutoff coefficient of size at most \(C^{l+1} l! (j/d)^l\).

The positive indices sum to \(j-1\). In a term with \(h\) factors of \(L\) the total number of exceptional \(\eta\) slots is \(h\), counting the derivative on \(\mathcal A\). The differentiation of \(\mathcal A\) can be counted by multiplying its selected \(z^a\) coefficient by \(a\). Thus choosing exceptional slots costs at most \((1+j)^h\) times a polynomial \(1+j\), in addition to a geometric factor to the number of factors for distributions of slots. Indeed the number of distributions is bounded by \(2^{h+\#\mathrm{factors}}\), and each binomial is bounded by its top index to the number selected. The mixed estimate of Section 2 costs only \(C^{h+\#\mathrm{factors}}\) since all other slots are in \(t_0\). The analytic coordinate coefficients can be estimated in the same way by ordinary bounded Taylor coefficients in fixed coordinates, or directly by Cauchy estimates in \(s,z\). Differentiating (4) once with respect to the angle of \(v\) at fixed \(Y,n\) costs at most \(C^{1+\#\mathrm{factors}}(1+j)^3\) in these estimates: differentiate a vector slot or one bounded coefficient, and use one extra exceptional direction. The cutoff depends on the length of \(T\), not the choice of \(v\).

For a cutoff factor of index \(l\) assign \(l\) powers of \(d\), removing its denominator. For the remaining field factors use \(p_{l+1}\) for the largest field factor in the trace norm and \(p_{l+4}\) for the others in supremum norm. These powers fit within \(p_j\). If any field factor has positive weight exponent, this follows by choosing a largest field factor first (shift at least \(B-1\) on it if active); if only smaller field factors are active their shifts \(B-4\) together with a larger inactive index give the same inequality. If there is no active factor use \(j>4B\). In estimating a largest pure coordinate or cutoff factor first instead, the smaller field factors may all use \(p_{l+4}\): an initial non-field index largest among the other factors \(l_*\) then contributes at least \(l_*\) of slack from \(2l_*\), even when charged as a cutoff, and an active smaller field has \(l_*>B-4\). Raising the cutoff cost \(j^l l!\) to \(C^{l+1}(l!)^2\) is **not** automatic for small \(l\). In the ordered recursion put the largest index first as before. If the cutoff is at least half the total, \(j^l\le C^{l+1}l!\). Otherwise put it **last**, starting with a largest index among all the other factors, so the partial sum for that step is \(j-1\). The \(j^l\) factor can be estimated by
\[
               j^l\le C^{l+1} l!\binom{j-1}{l}\quad(l\le (j-1)/2),
\]
using the product of \(l\) descending consecutive integers. Its extra binomial reduces the corresponding gain in (3) of Appendix Q from exponent \(1-\sigma\) to \(2-\sigma\). Every added index is still bounded by the preceding sum. The partial-product estimate in Section 2 still holds (the number of factors times the initial index bounds half the total), and cyclic or ordered rearrangement keeping one marked factor last costs at most the square of the number of factors. There is only one cutoff factor since it is multiplicative before the analytic jet expansion. At an intermediate index between half the total and \(j/2\) use the first bound with an enlarged constant.

With one field factor of index \(j-1\) alone the trace norm of its weighted numerator is at most \(C(1+j)^5\sqrt{w_j w_{j-1}}\), using the multiplicative trace estimate on \(d_x^{p_j} D_e^j U\) and angular projection, including the weight derivative as in Section 2. A single pure cutoff term costs at most \(C^{j+1}(j!)^4\). With two or more factors use the largest in the trace estimate by \(H^1\), the others in supremum, or the bounded area and these suprema if the largest is pure coefficient. The product estimate of Section 2 with \(d=1\) there (main offset), total \(j-1\) and the possible extra binomial gives \(C(1+j)^{24-\sigma}w_j\) including the stated polynomial angle and differentiation costs. For use when \(H_*\) is unbounded note that the multiple terms also gain at least one power of \(H_*^{-1}\) for \(j>4B\). In fact their weighted indices in the \(H_*\) exponent sum either to zero or at most \(j-B-1\): if the main factor is active, any remaining index costs at least one unit of shift, and if only a smaller factor is active the initial inactive index is at least 13 unless the sole active added index is the final cutoff. Even in that case the earlier indices total at least the cutoff index, hence at least 13. Thus the multiple terms are within the first bound of (3), since \(w_{j-1}/w_j=H_*^{-1}(j-B)^{-\sigma}\). All these estimates are uniform in \(n\) by bounded graph coordinate changes on a fixed chart.

Finally the map from a function \(b(T)\) on the local patch to
\[
                       \int e^{i p\cdot T+r f(T)} b(T)\,dT
\]
is bounded on \(L^2\), uniformly in these charts. Its adjoint is, up to constants and reversal, the harmonic Poisson extension to height \(-f(T)\ge0\) evaluated over \(T\), bounded by the Hardy–Littlewood maximal function of the inverse Fourier transform by the dyadic annulus estimate for the Poisson kernel. Extend \(b\) by zero. For amplitudes depending on \(v=p/r\), expand in Fourier series in the angle of \(v\), apply the same bound term by term (the output angular factors have modulus one) and sum using Cauchy–Schwarz with one angular derivative. The preceding \(L^2\) estimates on (4) and its angular derivative thus prove (3).

### 4. Recovering the real-plane energy after the conformal change

For an independent complex parameter \(h\), the kernel \(\cos\sqrt{h Q}/(4\pi\sqrt Q)\), \(Q=(Z-Y)^2\), on a real supporting half-space equals its high Weyl part
\[
    \frac1{(2\pi)^2}\int e^{-ip\cdot(T-T_Y)}
       \chi(r)\frac{\exp(-\mu_h(X-X_Y))}{2\mu_h}\,dp,\qquad
                         \mu_h=\sqrt{r^2-h},                          \tag{6}
\]
plus an analytic function of the positions and \(h\) on each prescribed bounded position set and \(|h|<L\), for the high cutoff taken sufficiently far depending on \(L\). Here \(\chi\) is as in Appendix Q and \(r_0\) may be increased. To justify this identity, begin with real negative \(h\) and the decaying fundamental solution \(\exp(-\sqrt{-h}\sqrt Q)/(4\pi\sqrt Q)\). Its full Weyl formula follows by the normal ODE, while the difference to the displayed cosine kernel is entire in the positions on this branch, by the odd terms in the exponential. For the low part take first a sharp radial endpoint \(R_0>\sqrt{2L}+1\). After angular integration it is
\[
 \frac1{4\pi}\int_{\sqrt{-h}}^{\sqrt{R_0^2-h}}
   e^{-t(X-X_Y)}J_0\!\left(\sqrt{(t^2+h)(T-T_Y)^2}\right)dt .
\]
This is entire in the positions and holomorphic in \(\sqrt{-h}\) for \(|h|<L\), by the series and an entire primitive in \(t\). The smooth cutoff adjustment is analytic. The sum of the low part and the odd correction is even in \(\sqrt{-h}\) by the equality on \(X>X_Y\), since (6) and the cosine are even, and then by analytic identity in the positions. This proves the analytic remainder claim. The Weyl identity on the strict real side and its derivatives pass to boundary limits after integration with the smooth sources by the estimates below.

Take \(L\) so large that on the fixed complex position charts both the source and target factors in \(k^2/(s(Z)s(Y))\) are bounded with product \(<L/8\), and use a larger parameter disk for (6) if needed. Expand (6) by Cauchy's formula in \(h\) on \(|h|=L\), then substitute \(h=k^2/(s(Z)s(Y))\). The constant term gives the ordinary harmonic high layer. For the positive coefficients subtract the \(h=0\) integrand inside Cauchy's formula. On the real plane \(X=0\), after \(a\) frozen directional derivatives of the exponential before substituting the parameter, the symbol apart from the tangential exponential and \(e^{r X_Y}\) is
\[
  \frac{(-\mu_h n\cdot e-i p\cdot e)^a}{2\mu_h}
                 \exp((\mu_h-r) X_Y).
\]
For \(r\ge C(j+1)^2,\ 0\le a\le j+1\), its difference from the value at zero is bounded by \(C(1+j) r^{a-2}\) **in the supremum on a fixed complex source neighborhood**. Indeed \(|\mu_h-r|\le C/r\), \(|-r n\cdot e-i p\cdot e|\le r\); telescope the powers and use \((1+C/r^2)^a\le C'\). To separate the source variables completely, expand \(\exp((\mu_h-r)X_Y)\) in its ordinary series, with its constant term treated by the power difference. The remaining terms have the same bound with a summable majorant after including the suprema of the powers of \(X_Y\). Thus the estimates involve spectra \(C_A\) of (3) with fixed analytic factors, not a general frequency-dependent weight inside the integral. The Cauchy coefficients supply geometric summability in the order of the substitution. Derivatives of a target coefficient of order \(h_1\) cost at most \(C^{h_1+1} h_1!\) times its uniform complex bound by Cauchy's estimate on smaller charts. These assertions also justify differentiating on the plane from within, using rapid decrease of the \(C_A\) with uniform constants and the expansion just given (in the half-space there is an additional bounded factor \(\exp(-\mu_h X)\)). For \(r\le C(j+1)^2\) on the fixed high range an absolute estimate of the differentiated integral costs at most \(C_2^{j+1}(j!)^5\) on bounded target sets by the parameter circle, \(\Re\mu_h>0\) and the bounded real source norm.

It follows that on the fixed small supporting plane disks,
\[
 \left\|d_0(n)^{p_j}
 \left(D_e^{j+1} U-\text{the signed harmonic high part at order }j+1\right)
 \right\|_{L^2(dn\,dT\,de)}
           \le C(1+j)^3 E_j+C_2^{j+1}(j!)^6 .                        \tag{7}
\]
Indeed for \(h_1\) derivatives falling on the target coefficient, \(a=j+1-h_1\), use Plancherel on the remaining plane transform followed by bounded multiplication on the disk. The gain \(r^{-h_1}\) relative to \(r^{j-1}\) absorbs \(\binom{j+1}{h_1}C^{h_1} h_1!\) for \(r\ge C'(j+1)^2\) with \(C'\) large. The omitted analytic terms have geometric factorial bounds. The same disk captures the full \(L^2\) norm of the leading harmonic high term to within \(C_2^{j+1}(j!)^5\): its real layer is analytic uniformly away from the supporting point in bounded plane regions by the strict local quadratic gap and compact source support, the low frequencies are analytic there as well, and the far tail estimate of Appendix Q, Section 2 applies with \(\mu=r\). Formula (7) costs \(o(m^{-5}w_m)\) at the record. In using (7) one can enlarge \(r_0\) or include a fixed transition region at geometric cost.

We detail the passage to and from the physical collar. The integral over the supporting planes is compared by the density calculation of Appendix Q, Section 2 over the slightly larger Gauss chart. Every \(x\) in the inner collar with \(d_x>0\) and sufficiently small depth contributes the full small oval of plane normals, with density bounded below. All relevant plane points in the collar have density bounded above and
\[
                     |n-n_x|\le C\sqrt{s_x}.
\]
Plane disk points with normal in the support of \(d_0\) and outside this collar are a fixed distance from the local wall, in the local exterior if the disks were chosen small. The charts and collar can be nested in this order by the strict quadratic support gaps and compactness. In a weighted plane norm at order \(m+1\) one may replace \(d_0(n)^{p_m}\) by \(d_x^{p_m}\) at cost \(o(m^{-5} w_m)\) on this collar. The same holds with an extra fixed smooth row \(P(n)\) changed to \(P(n_x)\). Here is the proof.

If \(d_x<C_3 m\sqrt{s_x}\), both powers are bounded by \((C_4m\sqrt{s_x})^{p_m}\). At every depth bounded by the collar width,
\[
           s_x^{m-B}|D_e^{m+1} U|\le C^{m+1}(m+1)! .
\]
One way to see the fixed shift \(B\) is to use the interior analytic estimates for the original constant-coefficient field differentiated first \(B+1\) times, on balls of radius comparable to \(s_x\). Lower derivatives have the corresponding or stronger bounds, since fixed derivatives are bounded up to the wall. Under the analytic change of variables the estimates are preserved: in the Taylor composition at \(x\), an original derivative of order \(l\) has singular factor at most \(s_x^{-(l-B-1)_+}\); summing the analytic coordinate coefficients costs only a geometric factor after Taylor normalization. Thus this first region costs at most \(C^{m+1}(m!)^4\).

Else the powers are comparable and the difference of the two weighted rows is bounded by \(C m\sqrt{s_x}\, d_x^{p_m-1}\). The resulting error in norm is bounded by
\[
     C m\sqrt{I_m\,\|s_x d_x^{p_m-2}D_e^{m+1}U\|_2}.
\]
For the last norm a bound \(C(1+m)^3 w_{m-1}+C^{m+1}(m!)^5\) suffices. On \(s_x>d_x^2\) use the previous interior estimates. On \(s_x\le d_x^2\) use a cutoff \(s_x d_x^{p_m-2}\chi(s_x/d_x^2)\) supported on \(s_x\le2d_x^2\) with a fixed outer collar cutoff. Its gradient is bounded by \(C m d_x^{p_m-2}\) apart from a harmless outer term. Apply the weighted Caccioppoli identity to \(D_e^m U\). Its source \(D_e^m(VU)\) times \(d_x^{p_m-2}\) has \(L^2\) norm bounded by \(C(1+m)^2 w_{m-1}\) using the analytic derivative bounds on \(V\), (2) and the product comparison of Section 2. Explicitly the term with \(l\) derivatives of \(V\) costs at most \(\binom ml C^{l+1}l! w_{(m-l-1)_+}\); the sum is bounded by the stated quantity since the descending factorial of length \(l\) in the order is absorbed by the weight ratio, using a fixed geometric factorial bound for \(l>m/2\) times the remaining weight. Multiplication by the cutoff is therefore allowed. Integration by parts, or approximation from \(d_x>0\), now gives the asserted norm bound since \(D_e^{m+1}U\) is a component of the spatial gradient of \(D_e^m U\). This proves the replacement error by \(w_{m-1}/w_m\le(m-B)^{-\sigma}\).

In particular (5)–(6) of Appendix Q and (7) here give
\[
 \begin{split}
        I_m&\le C S_m+o(w_m),\\
 \|d_0^{p_m}r^m P(n)C(n,p)\|_2
            &\le C m^{1/4}\|d_x^{p_m} P(n_x)D_e^{m+1}U\|_2+o(w_m).    \tag{8}
 \end{split}
\]
We next show vanishing to the scale \(o(w_m)\) of the left side in the second line for \(Pq=0\) on the real wall.

### 5. The real estimate with a variable potential

Apply Section 3 of Appendix Q with \(R_j=d_x^{p_m} P D_e^j U\) for \(j=m,m+1\), using a fixed outer cutoff. The row \(P\) is smoothly extended from a slightly larger chart with \(P q=0\) there. This property can be imposed throughout since \(q\ne0\). The angular reconstruction, parity and formal Lagrange identity do not use the field equation. In (9) of that appendix multiply the entire expression by \(d_x^{p_m}\). For total \(m-1\) and main offset one the bounds of Section 2 here give an \(H^1_x L^2_e\) cost at most \(C m^{20-\sigma} w_m\), and for total \(m\) with main offset one at most \(C m^{21}w_m\) in boundary \(L^2\), allowing the extra factorial ratio and one weight derivative. For the latter, with at least two factors and a largest index at most \(m-1\), use the last-step estimate and the distribution of powers described in Section 2. In both cases the smaller factors use offsets at most 5, and the \(h_0-1\) extra binomial powers after (9) of Appendix Q are paid by the modified recursion. The Laplacian data are now
\[
            -j(j-1)d_x^{p_m}P D_e^{j-2}(VU).
\]
Their extensions have the needed bounds by the same Leibniz estimate as in Section 4, using one spatial derivative for the trace and \(H^1\) bounds. Thus (10) of Appendix Q holds with both occurrences of 16 replaced by 28. In the energy identity the term containing \(D_e^m(VU)\) is bounded by \(C(1+m)^2 w_{m-1}^2\) and the derivative of the matrix weight costs at most \(C(1+m) w_{m-1}w_m\), using \(p_m-1\ge p_{m-1}\). For the even boundary pairing use \(d_x^{p_m}P^* E_m\) as bulk test, with the weight included in the bound on the equation and gradient. If the derivative lands on \(d_x^{p_m}\) in this test, the apparent missing weight for \(D_e^{m+1}U\) can be supplied by the following spare-power observation. The even extension \(E_m\) just constructed has the same \(L^2\) bound \(C m^{28-\sigma}w_m\) **after division by \(d_x\)** on \(d_x>0\). Indeed all its equatorial products have total index \(m-1\) with at least two factors. In their \(L^2\) bounds the largest uses only \(p_{l_*}\), the others \(p_{l_i+4}\), leaving at least two powers; the Laplacian data have the same slack. The reconstruction at each \(x\) is linear. Hence this term costs at most \(C m^{29-\sigma}w_m^2\). The odd pairing uses the multiplicative trace bound \(C\sqrt{w_m w_{m-1}}\) for the weighted \(R_m\), including the harmless weight derivative. The energy is consequently \(O((m^{30-\sigma}+m^{29-\sigma/2})w_m^2)\). We have proved
\[
                   \|d_0^{p_m} r^m P C\|_2=o(w_m)
                              \quad\text{when }Pq=0.                  \tag{9}
\]

### 6. Positive contacts in the weighted problem

We give the corresponding changes to Section 4 of Appendix Q. In particular, differentiations of a variable coefficient in (1) do not enter the principal row. With \(d=d_0(n)\), the needed estimates on the null cone are
\[
 \begin{split}
   \|d^{p_m} r^m\nabla_p C\|_2
       &\le C\big(\sqrt{w_m w_{m-1}}+C_1^{m+1}(m!)^6\big),\\
   \sup d^{p_{j+2}} r^j |C| &\le C\big(w_{j+2}+C_1^{j+1}(j!)^6\big),\\
   \sup d^{p_{j+3}} r^j |C_A| &\le C\big(E_{j+3}+C_1^{j+1}(j!)^6\big)
                            \quad(0\le j,\ j+3\le m).
 \end{split}                                                         \tag{10}
\]
In the second line \(j+2\le m\). In all estimates of suprema one may take any source coefficient in the unit analytic class specified above. Use (12) of Appendix Q, now with \(\mu=r\), the center held fixed at the point being estimated, and likewise holding the analytic coefficient fixed **on the whole comparison ball**. The quadratic support estimate remains valid there on the larger chart. For differentiation take the radius \(c\sqrt r\), for the supremum a fixed radius, and let \(J\) be the index in the exponent \(p_J\). At \(r>C_2(J+1)^2\), \(d\ge C_3(J+1)/\sqrt r\), the weight is comparable on the ball to its value at the center since \(d\) is Lipschitz and normals there move by \(O(1/\sqrt r)\). In the first line the integrated bound after averaging uses the norm with \(d^{p_m}r^{m-1/2}\), bounded by the geometric mean in (10) by Cauchy–Schwarz. In the last line the pointwise cost \(C r\) in the fixed ball comparison is covered by (3) with \(j+3\) in place of \(j\). In the excluded range of \(r\) use the elementary bounds, and at smaller \(d\), \(J>B\), use \(d^{p_J} r^J\le (C_3(J+1))^{2(J-B)} r^B\) and uniform fixed-order rapid decay of the corresponding spectrum and first derivative. All fixed low orders can be bounded separately. This proves (10).

On one of the contact charts use the component basis, circle, rectangle and identity (13) of Appendix Q. For the kernel in (1) repeat the Gaussian computation of that appendix with independent squared wave number \(h\). The remainder is holomorphic also in \(h\) on bounded sets, by the same absolutely convergent series. Before integrating in \(Y\) set \(h=k^2/(s(Z)s(Y))\). Sources are on the locally supporting side, so that the same cone removal is analytic on smaller neighborhoods: on the omitted angular range the Gaussian decay has a uniform margin, and the extra exponential involving \(h\) is bounded. The leading symbol on putting \(a=it,\ z\) real is
\[
     D=-\frac{\chi_1(\lambda,\xi)}{8\pi^2\lambda}
                e^{-b\theta} C(n,p'),\quad
     \theta=\xi^2/(4\lambda),\quad p'=(\lambda-\theta)v-\xi u.
                                                                         \tag{11}
\]
We use the same synthesis and high cone cutoff as in Appendix Q; \(\lambda\) here is a Fourier variable. In the source integral for this symbol the correction factor is exactly
\[
 \exp\left(\frac{k^2 (b-b_Y)}{4\lambda s(Z)s(Y)}\right)-1,\qquad
          b_Y=X_Y-i v\cdot(Y-y).
\]
Consequently the corrections consist of terms at positive orders \(l\) with the symbol (11) modified by replacing \(C\) by \(C_A\) and inserting \(\lambda^{-l}\), then multiplied **after synthesis** by analytic target coefficients. For fixed \(l\) one may keep \(A\) independent of \(v\) at total coefficient cost \(C^{l+1}/l!\) in the uniform analytic norms. Indeed expand \((b-b_Y)^l\) in Cartesian monomials of \(Y-y\) and the constant \(b\) and divide by \(s(Y)^l\); the powers of components of \(v,n\) in the coefficients are bounded. The target factor contains \(s(Z)^{-l}\) on a smaller common complex neighborhood. All these representations and their smooth boundary limits are justified by rapid decay for the uniform analytic class, the exponential series and the small rectangles in the hypothesis.

At fixed \(\xi,b\), in \(L^2(d\lambda\,d\gamma_{\rm fr})\) on the patch, multiply the expressions in (15) of Appendix Q by \(d^{p_j}\) at order \(j\), including \(d^{p_m}\) for the derivative of \(D_m=\lambda^mD\). The first bound remains \(C w_j\) and the differentiated bound is \(o(w_m)\). Indeed \(|p'|=\lambda+\theta\ge\lambda\), with the same change of variables, and (10) applies. The factor \(r^{-1/2}\) from differentiated Gaussian multipliers is handled as in the first line of (10). For the modified symbol with \(l\ge1\), \(A\) normalized, the undifferentiated bound at \(1\le j\le m\) is at most \(C E_j\), since \(\lambda^{j-l}\le |p'|^{j-1}\) on the cone, with the same integration measure. For \(j=0\) a constant suffices. In particular it is \(o(w_m)\) at order \(m\), with no differentiation of this symbol needed.

For the smooth target coefficients allow \(h_1\) differentiations in \(t\), with \(C^6(t,z)\) cost at most \(C^{h_1+l+1}h_1!/l!\) in total at order \(l\), by Cauchy's inequality on smaller charts. Thus for a compactly supported coefficient \(G\) in the rectangle the estimate (17) of Appendix Q holds for \(d^{p_j}\partial_t^j U\), with bound \(C\sup\|G\|_{C^6}w_j\). At order \(m\) the extraction (18) is valid with \(d^{p_m}\) on both sides and \(o(w_m)\) in the same weighted Fourier norm. In detail, for the principal symbol use the same convolution and segment proof as there, since \(d\) is independent of the Fourier variables. For the correction terms with \(h_1=0\) use the preceding improved estimate. For \(h_1\ge1\) use the same convolution bound with the differentiated analytic multiplier included in \(G\), and with the residual order \(j-h_1\), whose smaller required \(d\)-power is available. Sum the costs using \(\sum_l C^{l+1}/l!<\infty\) and
\[
             \sum_{h_1=1}^j \binom j{h_1} C^{h_1+1} h_1! w_{j-h_1}
                         =o(w_j) \quad (j\to\infty,\ j\le m).
\]
This follows from Section 2 with main offset zero, allowing the single pure coefficient term, or directly by separating \(h_1\le j/2\) from its complement. The analytic remainders satisfy the same bounds by six integrations by parts. Also for \(0\le a_1\le m/2\),
\[
       d^{p_{a_1+12}}\|\partial_t^{a_1}U\|_{C^6(t,z)}
                              \le C w_{a_1+12}.
\]
For the undifferentiated multipliers use (10) at \(j=a_1+8\) as in (16) of Appendix Q. For \(h_1\) differentiations of a multiplier take \(j=a_1-h_1+8\) instead and sum by the same descending-factorial comparison with offset 12. The shifts are below the record for all sufficiently large \(m\).

Finally apply the differentiated quotient argument after (18) of Appendix Q to (13) there, with weight \(d^{p_m}\). Products with at least two positive orders totaling \(m\) are bounded by \(C m^{17-\sigma}w_m\): use the weighted version of (17) on a largest factor, the preceding \(C^6\) estimate on all others and the weight and product comparisons of Section 2 with main offset zero. The excess weight, a scalar in \(t,z\) of absolute value at most one, can be included in the coefficient. We obtain precisely the residue row of that appendix, since \(p'=L v,\ \theta=0\) at \((L,0)\). Thus on compact subpatches
\[
                \|d^{p_m}r^m\,\ell(n,v) C(n,rv)\|_2=o(w_m)
                                                                         \tag{12}
\]
in the original \(dp\,dn\) measure, with \(\ell\) annihilating just the line of the contact derivative. The derivative along the ruling and the \(b\)-derivative differ by a nonzero scalar.

### 7. Conclusion

At every frame above the support of the weight, (9) with the real-wall annihilator and (12) give two independent rows. They stay uniformly independent on smaller charts covering this compact set, by using finitely many of them. Summing gives \(S_m=o(w_m)\). Then (8) gives \(I_m=o(w_m)\), which contradicts (2) and \(M_m=w_m\to\infty\). Thus \(M_j\le C^{j+1}(j!)^{128}\) for all \(j\). On a smaller closed collar where \(d_x\) is bounded below by a positive constant, removing \(d_x^{p_j}\) costs only a geometric factor. The angular estimates, fixed Sobolev embedding, polarization and implicit majorant of Section 5 of Appendix Q give the asserted Gevrey bounds with 128 in place of 64. The same factorial composition inequality there handles the analytic inverse change and nonvanishing Kelvin factor. This proves the local result.


## Appendix Q. Original estimates with independent notation

# The real wall and one complex contact select the same high-moment polarization

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0,d\in S^2\), and suppose the reference \(H\) has strictly convex closure with strictly positive principal curvatures. No analytic regularity is assumed. Put \(U=(U_H,\overline{U_H})^t\), \(q=\partial_\nu U\) with the normal pointing out of the material. For \(n\in S^2\) let \(y(n)\) denote the unique supporting point, and use tangent-plane frequencies \(p\in n^\perp,\ r=|p|,\ \mu=\sqrt{r^2-k^2}\) at \(r\ge r_0>2k+2\). Form
\[
 C(n,p)=\int_{\partial H}q(x)e^{(\mu n+i p)\cdot(x-y(n))}\,dS_x,\qquad
 M_j^2=1+\int_{S^2}\int_{r\ge r_0}r^{2j}|C(n,p)|^2\,dp\,dn .
\]
These are the two evanescent spectra of the one given experiment. A frame is \((n,v)\), \(v\) any real unit tangent at the support point. Complete it by \(u=n\times v\), and in coordinates \(X,Y,z\) along \(n,v,u\) from the supporting point use \(a=X+iY,\ b=X-iY\).

Here an available complex contact means a point \(a=z=0,\ \Re b>0\) with the following properties. Continue the two actual fields together from the physical side, using \(\Re a,\Re b>0,\ z\) real and their local holomorphic germs. Take the smooth limits from that side. At the point the pair vanishes with \(R=\partial_b U\ne0\). For one constant linear component simple in \(b\), its nearby zero in \(b\) is common on the adjacent open side. Explicitly we require that on a fixed small parameter neighborhood this simple root persists and is common for \(\Re a>0,\ z\) real, also for all nearby real frames. This condition is local in the frame bundle; it makes no assertion from two point values alone. We do not require a second complex contact on the ruling.

Take \(\sigma=64,\ B=24\). Suppose
\[
               \sup_{m>B}\left(\frac{M_m}{((m-B)!)^\sigma}\right)^{1/(m-B)}
                      =\infty .                                        \tag{1}
\]
Along successive increasing records of this quotient with the displayed root, take any weak limit on the compact frame bundle of the positive matrix measures obtained by integrating
\[
                    M_m^{-2} r^{2m} C(n,p)C(n,p)^*\,dp\,dn              \tag{2}
\]
over radii, retaining \(v=p/r\). Their limiting trace has mass one. Almost everywhere for that trace measure the range of the matrix density is contained in the line of \(q(y(n))\) whenever \(q(y(n))\ne0\), and in the line of **each** available contact vector \(R\). In particular every frame where one available \(R\) and the real conormal vector are independent has a neighborhood of zero limiting measure. So does any frame where the real wall is analytic in a neighborhood of the support point.

Consequently if these two kinds of neighborhoods cover all frames, the entire regular part of the real wall (\(q\ne0\)) must be Gevrey of order 64. In fact the physical field has boundary derivative bounds of that order on the whole exterior collar. In particular for a nowhere critical wall with any failure of this Gevrey regularity, there is at least one nonanalytic supporting point and tangent direction where every available root, if present, has precisely the projective phase of the true conormal. This is a necessary condition for proposed common sheets of a rival. It is not a proof that such contacts cover the frame bundle, and does not decide the original conjecture.

## Proof

### 1. Norms and bookkeeping for the record sequence

Write \(d\gamma=dn\,dv\) for frame volume (circle measure on the fibers). The boundary is smooth and compact. The two scalar fields on the exterior equal the two opposite incident planes minus the outgoing and incoming single layers of the respective conormals. This follows from the Green representation, or extending the total by zero and using the distributional surface source and whole-space radiation uniqueness. The sign of both layers is the same. For all \(j\) the moments are finite: away from the supporting point the exponential decays uniformly on the complement of any fixed support chart. On that chart in tangent coordinates, differentiate the exponent in direction \(p/r\). Its imaginary part has derivative \(r\), and every positive-order derivative of the exponent is \(O_l(r)\) at fixed order \(l\). Arbitrarily many integrations by parts give rapid decay uniformly in frames, also after fixed frequency differentiations.

On a record \(m\) tending to infinity write \(H_*= (M_m/((m-B)!)^\sigma)^{1/(m-B)}\ge1\), and
\[
 w_j=H_*^{(j-B)_+}\big((j-B)_+!\big)^\sigma .
\]
Then \(w_m=M_m\), \(M_j\le Cw_j\) for \(0\le j\le m\), with only finitely many fixed low orders needing \(C\). Notation for real noninteger moments uses the same defining integral; in particular \(M_{m-1/2}\le\sqrt{M_m M_{m-1}}\). Constants below are independent of the records. Terms bounded by \(C^{j+1}(j!)^s\) at any fixed \(s<\sigma\) are bounded by a constant times \(w_j\), and are negligible compared with \(w_m\) even multiplied by fixed powers of \(m\) at order \(m\).

We specify a useful product estimate. For \(0\le d\le1\) integral put \(A_j=(1+j)^6 w_{j+d}/j!\) for \(j\ge1\) and \(B_l=(1+l)^6 w_{l+10}/l!\). For any fixed \(K\), the sum
\[
      \sum_{1\le l\le j/2} K B_l A_{j-l}
                      \le C_K j^{1-\sigma} A_j.                       \tag{3}
\]
Indeed the powers of \(H_*\) in each ratio are at most one, and the corresponding unpowered factorial ratio is bounded by \(C/\binom jl\). For the latter, \((j-B+d)!/(j-l-B+d)!\) is comparable from below to \(j!/(j-l)!\) since \(j-l\ge j/2\), with truncations at zero costing only fixed constants, and \((l+10-B)_+!\le l!\). Thus the sum is bounded relative to \(A_j\) by \(C_K\sum(1+l)^6\binom jl^{1-\sigma}\), of order \(j^{1-\sigma}\) by separating \(l=1\) and using \(\binom j2\) for the rest. Exactly the same estimate holds with \(A_j\) only defined through \(j=m-1\) for \(d=1\). No value \(M_j\) beyond the record is used.

For ordered products of positive indices with sum \(j\), put a largest index first and use \(A\) there and \(B_l\) on each other index, allowing fixed geometric factors \(K^{\#\text{indices}}\). Their sum is \(O(A_j)\), and for at least two indices it is \(O(j^{1-\sigma}A_j)\). Moving the largest to the front by a cyclic shift costs at most the number of factors, absorbed geometrically. Each subsequent index is no larger than the preceding sum. Thus the upper bound generated by starting with \(K A_j\) and recursively adding \(K\sum_{l\le j/2} B_l\) times the preceding bound at \(j-l\) has the asserted estimates by (3), induction for large \(j\), and fixed finite starting orders. Finally at total \(j=m\) with \(d=1\), if there are at least two indices, one may bound the sum by \(C B_1 A_{m-1}\), using the formal weights also at \(m+1\) solely for comparison. Indeed separate \(l=1\) in the final recursion; for \(2\le l\le m/2\), \(B_l A_{m-l}/A_{m-1}\le C(1+l)^6\binom{m-1}{l-1}^{1-\sigma}\) times at most a fixed polynomial in \(l\) by the same comparison with \(l-1\). Here \((l+10-B)_+!\le(l-1)!\). This last version uses no \(H_*\) loss.

### 2. Tangent planes measure the energy of real directional derivatives

Denote differentiation along a real unit vector \(e\) by \(D_e\), with the vector held fixed. For a fixed sufficiently small exterior collar \(\mathcal C\), we have for \(1\le j\le m+1\)
\[
 \|D_e^j U\|_{L^2(\mathcal C\times S^2_e)}\le C w_{j-1}.              \tag{4}
\]
Here and below integration over \(e\) is included in such a norm. We need also the reverse comparison at order \(m+1\). On the tangent plane at \(y(n)\), the high-frequency part of \(D_e^j U\) has tangential Fourier representation, with inverse convention using \(e^{-ip\cdot t}\),
\[
 -\frac{1}{(2\pi)^2}\int e^{-ip\cdot t}
     (-\mu n\cdot e-i p\cdot e)^j\,\frac{\chi(r) C(n,p)}{2\mu}\,dp . \tag{5}
\]
Take a fixed smooth Gevrey-2 high cutoff \(\chi=1\) on \(r\ge r_0\), supported above \(k+1\). Such cutoffs follow, for instance, by integrating and rescaling the bump \(\exp(-1/x-1/(1-x))\) on \((0,1)\) extended by zero (Cauchy disks of radius a small constant times endpoint distance give the derivative bounds). Formula (5) is the two-dimensional Fourier transform of the layer in the open supporting half-space and its smooth limit: the normal ODE for the free kernel gives \(e^{-\mu |X|}/(2\mu)\) for evanescent waves, from the decaying solutions with unit derivative jump in magnitude. Below threshold use the outgoing or incoming continuation of the square root, by first giving the wave number a small imaginary part of the appropriate sign and taking limits. The singularity at \(r=k\) is integrable. The bounded-frequency portion and the incident terms are \(O(C^{j+1})\) on bounded sets. For the high portion note
\[
 |\mu n\cdot e+i p\cdot e|\le r,\qquad
 \int_{S^2}|\mu n\cdot e+i p\cdot e|^{2j}\,de
                       \ge c r^{2j}/\sqrt j\quad(r\ge j+r_0).
\]
For the second bound integrate over \(|u\cdot e|\le 1/(2\sqrt j)\), using \(\mu^2=r^2-k^2\).

Tangent plane integration in \(n,t\) has density
\[
                 \int_{S^2}\delta(n\cdot x-h(n))\,dn ,
            \qquad h(n)=n\cdot y(n),
\]
in space. In a small open exterior collar this is bounded above and below by positive constants. Indeed for \(x=y(n_0)+s n_0\), \(s>0\) small, all zeros are near \(n_0\) by strict convexity, with \(|n-n_0|=O(\sqrt{s})\). The function has its maximum \(s\) there and uniformly negative definite Hessian, since the inverse Gauss map derivative is positive definite on the tangent plane. In polar coordinates at that maximum each ray has a single near zero of radial derivative comparable in magnitude to its distance from the center. The planar radial Jacobian cancels this magnitude. This proves the density statement by coarea, with the surface itself negligible. It gives (4) by (5) and Plancherel.

We detail the reverse use to avoid an estimate on infinite planes for the incident wave. The \(L^2\) norm of (5) outside a fixed large ball is bounded by \(C^{j+1}(j!)^4\) uniformly in \(n,e\). To see this insert the wall integral before taking the inverse transform. For one source the frequency factor apart from its tangential oscillation is
\[
   \frac{\chi(r)}{2\mu}(-\mu n\cdot e-i p\cdot e)^j
                     \exp(-\mu\, n\cdot(y(n)-x_{\rm source})).
\]
On complex disks of radius \(c r\) about each real high frequency the uncut factors have bound \(C^{j+1} r^{j-1}\), since \(\Re\mu>0\). Taking \(j+3\) derivatives by Cauchy, with the cutoff differentiated only on its fixed transition region, bounds their \(L^1\) norm by \(C^{j+1}(j!)^4\). Integration by parts along the tangential displacement now gives the bound with additional decay of order \(j+3\) in that distance. This argument is valid distributionally before restricting off the source projection, or by a high cutoff sent to infinity after differentiation. On bounded plane portions outside the collar the full derivatives are \(O(C^{j+1}j!)\) by interior analyticity, so the same bound holds for the high portion there after increasing constants. The same observation applies if \(n\) ranges over a compact set of supports with local real analytic continuation of the physical field, using compactness and uniqueness of the tangencies.

It follows at record order that any smooth bounded row \(P(n)\) on the support sphere satisfies
\[
 \left(\int r^{2m}|P(n)C(n,p)|^2\,dp\,dn\right)^{1/2}
 \le C m^{1/4}\left(\|P(n)D_e^{m+1}U\|_{\text{planes in }\mathcal C}
                          + C_1^{m+1}((m+1)!)^4\right).              \tag{6}
\]
The norm uses \(dn\,dt\,de\); integrals of the spectra in moment estimates always start at \(r_0\). Frequencies below \(m+1+r_0\) contribute at most \(C^{m+1}m!\) by \(M_0\). In this plane norm one may replace \(P(n)\) by \(P(n_x)\), at the normal of the nearest wall point, at a cost of at most
\[
                       C \sqrt{w_m w_{m-1}} .                         \tag{7}
\]
In fact the difference is \(O(\sqrt s)\). We have \(\|s D_e^{m+1}U\|_2\le C w_{m-1}\) on this collar. Apply the interior weighted energy inequality to \(D_e^m U\) with cutoff \(s\) times a fixed smooth outer cutoff equal to one on the collar, using (4) on a slightly larger collar. This follows by integrating its Helmholtz equation against the conjugate times the squared cutoff and absorbing the cross term. The cutoff vanishes on the wall. Cauchy–Schwarz with (4) proves (7).

### 3. Polarization at the real wall

Work on a wall chart where a scalar component \(U_1\) in a fixed basis has nonzero conormal. Let \(P\) be any smooth row supported inside that chart with \(P q=0\) there. Use the same row evaluated at the closest point on the collar, and a radial cutoff further away. We prove
\[
                 \|P\nabla D_e^m U\|_{L^2(dx\,de)}=o(m^{-1}M_m).     \tag{8}
\]
This only concerns a fixed chart, with all constants allowed to depend on it. We keep the angular variable because estimates of all Cartesian tensors by their largest component could cost an exponential factor in the order.

Here are elementary polynomial facts used in the proof. A homogeneous degree \(j\) polynomial restricted to the sphere has degrees \(j,j-2,\ldots\) in spherical harmonics. Its angular supremum is bounded by \(C(j+1)\) times its \(L^2\) norm by the addition formula, and its angular gradient in \(L^2\) by \(C(j+1)\) times that norm. Its ambient polynomial gradient on the sphere has the same \(L^2\) bound by homogeneity. In particular \(\|\nabla_x D_e^j U\|_2\le C\|D_e^{j+1} U\|_2\), by differentiating in the polynomial variable at degree \(j+1\) and dividing by \(j+1\). This repeats for any fixed number of extra derivatives. Mixed real derivatives with \(l\) copies of a unit normal and \(j-l\) of a perpendicular unit vector have bound \(C^{1+l}\sup_e|D_e^j U|\). Indeed the homogeneous polynomial at \(e+t\nu\) has the desired coefficient times \(\binom jl\). On \(|t|\le 1/4\), writing it as \((1+t^2)^{j/2}\) times the trigonometric polynomial evaluated at \(\arctan t\) gives a bound \(\exp(Cj|t|)\) times the real supremum by the Laurent polynomial maximum principle. Cauchy's formula at radius \(l/(4j)\) and \(\binom jl\ge(j/l)^l\) give the assertion. These bounds also apply to the corresponding spatial derivatives before evaluation in a smooth moving frame. Differentiating that frame once costs at most another factor \(C(j+1)\), by the product rule with at most one direction changed (or differentiate the rotation of the polynomial).

For a homogeneous polynomial \(R_j\) denote by \(R_j^{\rm ev}\) its even part under reflection of \(e\) across the tangent plane, in a fixed orthonormal frame with last axis \(\nu\). It can be reconstructed linearly from its equatorial values and the polynomial Laplacian \(\Delta_e R_j\). Indeed the lower harmonics are obtained by dividing the coefficients of \(\Delta_e R_j\) by \(j(j+1)-l(l+1)\) at degrees \(l\le j-2\). Subtract their trace on the equator. The remaining even degree-\(j\) harmonic is determined by its equator Fourier coefficients with \(|l|\le j,\ j-l\) even. The inverse has norm bounded by an absolute constant from circle to sphere in \(L^2\). To check, for the normalized spherical harmonic of azimuthal index \(l\) the squared absolute value at the equator in this parity is
\[
 \frac{2j+1}{4\pi}\,
     \frac{\binom{2a}a\binom{2b}b}{4^{a+b}},\qquad
        a=(j+|l|)/2,\quad b=(j-|l|)/2 ,
\]
by the associated Legendre formula at zero. It is bounded below since \(\binom{2a}a4^{-a}\ge c/\sqrt{1+a}\). Odd harmonics vanish on the equator. Thus the reconstruction in a fixed frame costs at most \(C(j+1)^2\) in the sum of the two input norms by the angular supremum bound. It also makes sense projecting arbitrary input onto the indicated modes. One spatial derivative in moving coordinates costs at most another \(C(j+1)\) from rotations, apart from derivatives of the data.

We apply this to \(R_j=P D_e^j U\) on the real wall, for \(j=m,m+1\). The Laplacian data there have the immediate extension
\[
                  -k^2 j(j-1) P D_e^{j-2} U .
\]
For equator data take a real tangent unit \(t\). At a wall point \(x\) write the curve of the wall in the normal section as \(x+s t+h(s)\nu\), with \(h(0)=h'(0)=0\). At this point write \(q_1=\partial_\nu U_1\). All series here are formal Taylor series, with each order using just finite jets. Set
\[
 L(s,z)=-\frac1{q_1}\sum_{r\ge2}\frac{D_{st+z\nu}^{r}U_1(x)}{r!},
 \qquad V(s,z)=P(x)U(x+s t+z\nu).
\]
The wall equations give \(h=L(s,h)\) and \(V(s,h)=0\). Lagrange inversion therefore gives
\[
 P D_t^j U=-j!\sum_{h_0\ge1}\frac1{h_0}
                 [s^j z^{h_0-1}]\big(V_z(s,z)L(s,z)^{h_0}\big).       \tag{9}
\]
For example this follows by solving \(h=\lambda L(s,h)\), expanding in \(\lambda\) by the ordinary formal Lagrange formula and setting \(\lambda=1\) degree by degree. The constant term of \(V_z\) is zero because \(Pq=0\). Extend the right side to the collar by using exactly the same jets of orders at least two there, with \(q_1\) and frame pulled from the foot point. Omit the zero term of \(V_z\) in this extension. All expressions can be supported in the chart by the row \(P\) and smooth cutoffs equal to one where required.

We give explicit bounds for (9). Each product has \(h_0+1\ge2\) factors of orders \(r_i=l_i+1\), \(l_i\ge1\), \(\sum l_i=j-1\). The sum of normal counts is \(h_0\) including the derivative in \(V_z\). Expansion, including the mixed derivative bounds above, costs at most
\[
            j!\,C^{h_0+1}(1+j)^{h_0-1}\prod_i(1+l_i)/l_i!
\]
apart from the sizes of the pure directional derivatives. Indeed the \(z\)-counts can be distributed in at most \(4^{h_0+1}\) ways. Charge one factor \(1+j\) per assigned \(z\) in the \(h_0-1\) extra normal counts. For \(V_z\) the differentiation contributes \(r_i/r_i!=1/l_i!\), and for the other factors \(1/r_i!\le1/l_i!\). This avoids a constant to the power of the largest derivative order.

For \(j=m\), take a largest factor in \(H^1\) on the collar, placing the others and their first derivatives in \(L^\infty\). By (4), the angular estimates and the fixed Sobolev embedding \(H^2\subset L^\infty\) in three dimensions, the first costs at most \(C(1+l_i)^3 w_{l_i+1}\), the others \(C(1+l_i)^3 w_{l_i+3}\). In detail for order \(r_i\), up to three spatial differentiations in fixed directions use (4) through \(w_{r_i+2}\); angular supremum can be taken before the Sobolev estimate by the polynomial bound or after using Hilbert-valued Sobolev embedding. For \(j=m+1\) take the largest factor instead in \(L^2\) on the boundary using its \(H^1\) norm from the volume, so the same \(w_{l_i+1}\) is sufficient. All remaining indices satisfy \(l_i\le(j-1)/2\). Differentiation of the smooth low coefficients and the choice of differentiated factors cost at most a fixed geometric factor in the number of factors.

Here is a precise way to absorb the extra \(j\) powers in this use of (3). In a term with \(h_0\) added indices, start with the largest \(l_*\) and add those indices successively. This works in every ordering with the largest first. At the \(a\)-th partial sum \(N\) we have \(N\ge l_*\) and \(N\ge a\), hence \(N^2\ge a l_*\). Since \((h_0+1)l_*\ge j-1\), the product of \(N^2\) over these steps is at least \((c j)^{h_0}\). This absorbs \((1+j)^{h_0-1}\) in every ordering at geometric cost by multiplying each recursion step of (3) by \(N^2\). Its relative bound is now \(C N^{3-\sigma}\), still summably small at high orders. The last-step estimate at \(j-1=m\) costs an extra \(m^2\). This proves, including the factorial \(j!\), that the extended equator data for \(j=m\) have \(H^1\) norm at most \(C m^{10-\sigma} w_m\), and those for \(j=m+1\) have boundary \(L^2\) norm at most \(C m^{10} w_m\): in the first case use \(m! A_{m-1}\,m^{3-\sigma}\), in the second \((m+1)! m^2 B_1 A_{m-1}\) with \(d=1\). These are angular \(L^2\) estimates, obtained even by taking the pointwise angular supremum in the product bounds.

Apply the even reconstruction, using the Laplacian data bounded from (4) and the same trace estimate. We obtain an extension \(E_m\) of \(R_m^{\rm ev}\) with
\[
       \|E_m\|_{H^1_x L^2_e}\le C m^{16-\sigma} w_m,\qquad
       \|R_{m+1}^{\rm ev}\|_{L^2(\partial H\times S^2)}
                                     \le C m^{16} w_m .              \tag{10}
\]
For the first Laplacian term \(w_{m-2}\) suffices with the displayed powers, and for the second \(w_{m-1}\) suffices. The extended even part may use projection of the extended equator expression onto the permitted Fourier modes off the wall. Nothing requires that expression to equal the physical equator away from the wall.

Integrate the Helmholtz equation for \(D_e^m U\) by parts with matrix weight \(P^*P\), also integrating over \(e\). The interior error terms besides the energy in (8) are bounded by \(C w_{m-1}(w_m+w_{m-1})\) by (4). In the boundary pairing between \(R_m\) and \(P\partial_\nu D_e^m U\), even and odd parts pair separately. The even term is bounded by \(C\|E_m\|_{H^1_x L^2_e}w_m\), using the volume Green identity with \(P^*E_m\) as test function supported in the outer collar. The odd part of the second factor equals
\[
                  (m+1)^{-1}\nu\cdot\partial_e R_{m+1}^{\rm ev},
\]
so its norm is bounded by the second estimate of (10). The first factor has trace norm at most \(C\sqrt{w_{m-1}w_m}\) by the multiplicative trace inequality, obtained by integrating its squared modulus on normal intervals with a cutoff. Thus the squared energy is at most \(C(m^{16-\sigma}+m^{16-\sigma/2})w_m^2\). This proves (8). Taking the collar narrower if needed, (6)–(8) imply
\[
                 \|r^m P(n) C(n,p)\|_{L^2(dp\,dn)}=o(M_m).            \tag{11}
\]
All such local rows are allowed, so (11) gives the real-wall line assertion in every noncritical chart.

### 4. A single available root gives a second linear constraint

We give the full spectral argument. It uses continuous, recentered tangential frequencies, with the frame chosen anew at the output. We first collect two estimates on the spectra. In the following estimates one can insert a fixed high cutoff above \(r_0\); changes on fixed bounded frequency sets contribute only geometric bounds in the order. For any integer \(j\ge0\) with the indicated moments available,
\[
 \begin{split}
 \sup r^j |C(n,p)| &\le C\big(M_{j+2}+C_0^{j+1}j!\big),\\
 \|r^m\nabla_p C\|_{L^2(dp\,dn)}
                     &\le C\big(M_{m-1/2}+C_0^{m+1}(m!)^2\big).
 \end{split}                                                        \tag{12}
\]
To see this set \(\zeta=\mu n+ip\) on the complex quadric \(\zeta^2=-k^2\). It has real dimension four. At a point of radius \(r\) use orthonormal complex tangent coordinates and the holomorphic implicit graph for the quadric in a ball of radius \(c r\), with uniformly bounded first derivatives by scaling (the gradient has size comparable with \(r\)). The induced Euclidean volume is comparable with \(r^2\,dp\,dn\). Indeed at fixed \(r\) the frame is scaled in all three rotation directions by factors comparable to \(r\) since the real and imaginary vectors are perpendicular and both comparable in length to \(r\); radial motion is perpendicular and of comparable length to the radius increment. In these coordinates the spectrum with the center \(y(n)\) **held fixed** is holomorphic. On balls of size \(D\le c\sqrt r\), its modulus differs from the modulus of the recentered spectrum by a factor between 1 and \(\exp(C D^2/r)\). This follows from the quadratic support gap \(n'\cdot(y(n')-y(n))=O(|n'-n|^2)\) and \(|n'-n|\le C D/r\). For a \(p\) derivative at fixed \(n\) the center is fixed as required. Use holomorphic mean-value and derivative bounds on such balls. With fixed unit size the pointwise estimate loses at most a factor \(C r\) from the volume comparison; \(r^j\) changes by a bounded factor for \(r\ge C(j+1)\). Below this threshold the real bound suffices. For the derivative squared take size \(c\sqrt r\), costing \(C/r\) times the average of \(|C|^2\). On \(r\ge C(m+1)^2\) the weight \(r^{2m}\) changes by a bounded factor on these balls. Integrating the averages costs a fixed constant by Fubini: any ball covering a point has comparable radius to the prescribed ball there, its center is in a fixed enlargement, and both the volume densities and ball volumes are comparable. Below this threshold use the elementary bounded derivative from the surface formula, giving a term bounded by \(C_0^{m+1}(m!)^2\). This proves (12).

Fix a frame with an available contact. In a constant invertible basis choose the first component simple, and take a fixed small positively oriented circle \(\gamma\) in the open right \(b\)-plane around the root. Shrink the frame patch. The first component on the circle stays bounded away from zero and has just one simple zero inside, and on \(a=it,\ z\) real in a small rectangle about zero we have
\[
                  \frac{1}{2\pi i}\int_\gamma U_2/U_1\,db=0 .         \tag{13}
\]
Indeed this holds on the adjacent open side by the common-root assumption and passes to the smooth limits. We use this basis for both \(U,C\) on the patch.

On this rectangle the two fields are, modulo uniformly analytic functions in \(t,z\), the Fourier integrals of
\[
 D(\lambda,\xi;b)=-\frac{\chi_1(\lambda,\xi)}{8\pi^2\lambda}
       e^{-b\theta} C(n,p'),\quad
 \theta=(\xi^2-k^2)/(4\lambda),\qquad
 p'=(\lambda-\theta)v-\xi u,                                         \tag{14}
\]
with synthesis \(e^{-i\lambda t+i\xi z}\,d\lambda\,d\xi\). Take a smooth cutoff zero below a large fixed positive \(\lambda\) and outside \(|\xi|\le c_0\lambda\), one for larger \(\lambda\) and \(|\xi|\le c_0\lambda/2\), with \(c_0>0\) small, and first derivatives \(O(1/\lambda)\). To check the integral, for a source put \(A=a-a_x,\ B'=b-b_x,\ Z=z-z_x,\ Q=AB'+Z^2\). For \(\Re A,\Re B'>0\) and \(Z\) real,
\[
 \frac1{8\pi^2}\int_{\lambda_0}^\infty \int_{\mathbb R}
 e^{-\lambda A-B'(\xi^2-k^2)/(4\lambda)+i\xi Z}\,\frac{d\xi\,d\lambda}{\lambda}
                =\frac{\cos(k\sqrt Q)}{4\pi\sqrt Q}+\mathcal H .
\]
Here \(\mathcal H\) is holomorphic in \(A,Z\) and \(\Re B'>0\). Integrate the Gaussian first to obtain \(\sqrt\pi/(4\pi^2\sqrt{B'})\) times the integral of \(\lambda^{-1/2}\exp(-\lambda Q/B'+k^2B'/(4\lambda))\). On expanding the second exponential the order \(j\) integral with \(s=Q/B'\) is
\[
        \Gamma(1/2-j)s^{j-1/2}
          -\sum_{l\ge0}\frac{(-s)^l\lambda_0^{l+1/2-j}}{l!(l+1/2-j)} .
\]
This follows by integration by parts from the Gaussian formula at \(j=0\). The double remainder series converges normally by the half-integer denominators, and \(\Gamma(1/2-j)=(-4)^j j!\sqrt\pi/(2j)!\) gives the cosine. The branch is \(\sqrt{B'}\sqrt{Q/B'}\) using the right half-plane roots, agreeing at the physical real end. The sine divided by the radius is entire in \(Q\). The source factor after integration over the wall gives the spectrum in (14) since \(\lambda+\theta=\sqrt{|p'|^2-k^2}\) for large \(\lambda\). Terms removed outside the cone are uniformly analytic by the real Gaussian bound \(\exp(-c\xi^2/\lambda)\) there. The rapid decrease established in Section 1 gives all smooth limits and differentiations, including in \(b\) on compact subsets of its half-plane.

We use the following direct consequences. For \(0\le j\le m\), let \(D_j=\lambda^j D\), extended by zero. Uniformly for each real \(\xi\) and \(b\in\gamma\), in the measure \(d\lambda\,d\gamma_{\rm fr}\) where \(d\gamma_{\rm fr}\) denotes frame volume, we have
\[
 \begin{split}
        \|(1+|\lambda|)^{3/2}D_j\|_2 &\le C w_j,\\
        \|(1+|\lambda|)^{3/2}\nabla_{\lambda,\xi}D_m\|_2
                        &\le C\big(\sqrt{w_{m-1}w_m}+m w_{m-1}
                                         +C_0^{m+1}(m!)^2\big).
 \end{split}                                                        \tag{15}
\]
Indeed \(|p'|^2=(\lambda+\theta)^2+k^2\ge\lambda^2\) by expansion. At fixed \(\xi\) on the cone, \(\lambda\mapsto |p'|\) has derivative bounded above and below by positive constants, and \(v\mapsto p'/|p'|\) is just a circle rotation depending on \(\lambda,\xi\). The derivatives of \(p'\) are bounded, and the multipliers outside \(C\) after factoring out \(\lambda^{j-1}\) are bounded. In the differentiated case their derivatives apart from the power are \(O(\lambda^{-1/2})\) by the Gaussian. Now use (12) and \(M_{m-1/2}\le\sqrt{M_m M_{m-1}}\). In particular the second bound is \(o(M_m)\). Also, for \(l\le m/2\), on the real rectangle
\[
       \|\partial_t^l U\|_{C^6(t,z)}\le C w_{l+10}.                  \tag{16}
\]
This uses (12) for the supremum in (14) with exponent \(l+8\), since the six derivatives cost at most \(C\lambda^6\), the cone has width \(O(\lambda)\), and the integrable remaining power is \(\lambda^{-2}\). The analytic remainder has the required bound.

For a compactly supported \(C^6\) coefficient \(G(t,z)\) in the rectangle, allowed to vary with frame and \(b\), its Fourier transform in these two variables is bounded by \(C\|G\|_{C^6}(1+|\tau|+|\eta|)^{-6}\). We use the convention that inversion has no constant. Convolution evaluated at \((L,0)\), \(L\) large and positive, now gives
\[
 \|L^{3/2}\widehat{G\,\partial_t^j U}(L,0)\|_{L^2(dL\,d\gamma_{\rm fr})}
                      \le C \sup\|G\|_{C^6} w_j,\quad j\le m ,          \tag{17}
\]
where the frame norm is restricted to the patch. Indeed use Minkowski with (15) at \(\lambda=L-\tau,\xi=-\eta\) and \(L^{3/2}\le(1+|\lambda|)^{3/2}(1+|\tau|)^{3/2}\). The analytic remainder is bounded by integration by parts six times with cost \(C^{j+1}(j+6)!\). Moreover for \(j=m\) we can replace the transformed expression by
\[
                  (-i)^m G(0,0)\,D_m(L,0;b)                            \tag{18}
\]
with weighted error \(o(M_m)\) for uniformly bounded \(C^6\) coefficients. Use the segment from \((L,0)\) to \((L-\tau,-\eta)\) and the derivative estimate in (15) at each point. The additional cost \((|\tau|+|\eta|)\) is integrable with the same shift weights and Fourier bound. This extraction does not require a Fourier decay assumption on the coefficient beyond those six derivatives.

Differentiate (13) \(m\) times in \(t\), multiply by a fixed smooth cutoff supported inside the rectangle and equal to one near the origin, and Fourier transform at \((L,0)\). In the differentiated quotient the principal term is the linear row
\[
                        (-U_2/U_1^2,\ 1/U_1)\,\partial_t^m U .
\]
All other terms have at least two factors of positive derivative orders \(l_i\) summing to \(m\). More explicitly expand the quotient at \(U(t,z;b)\) in the increments \(U(t+s,z;b)-U(t,z;b)\) and extract \(m![s^m]\). The coefficients, including the cutoff, have \(C^6\) norms bounded by a geometric constant to the number of factors because the denominator is uniformly separated from zero on the circle. Apply (17) to a largest factor, with the others in the coefficient estimated by (16). The \(C^6\) product norm costs at most another geometric factor. By (3) with \(d=0\), the total weighted norm of these multiple terms is at most \(C m^{7-\sigma}w_m\), including \(m!\). Thus only the principal term remains up to \(o(M_m)\).

Use (18) for that term and integrate over \(b\) on the circle. The output frequency is
\(p'=(L+k^2/(4L))v\). The row acting on this spectrum, ignoring a fixed scalar and the common power \(L^{m-1}\), is
\[
 \frac1{2\pi i}\int_\gamma
  e^{b k^2/(4L)}\left(-\frac{U_2(0,0;b)}{U_1(0,0;b)^2},
                            \frac1{U_1(0,0;b)}\right)\,db .
\]
Here \(0,0\) refer to \(t,z\). Omitting the exponential costs \(O(1/L)\) in the row and hence \(o(M_m)\) in the weighted estimate by the moment of order \(m-1\). By the residue theorem the remaining row is
\[
                   \ell(n,v)=\frac{1}{R_1}\left(-\frac{R_2}{R_1},1\right).
\]
It kills precisely the common root's projective direction in this component basis. We obtain
\[
               \int_{\rm patch}\int_{r_0}^\infty
                         r^{2m+1} |\ell(n,v)C(n,rv)|^2\,dr\,d\gamma_{\rm fr}
                                     =o(M_m^2).                       \tag{19}
\]
Indeed for \(L\ge m+r_0\) the powers of \(r=L+k^2/(4L)\) and \(L\) differ by bounded factors, and the derivative of the substitution is bounded away from zero. The smaller frequencies have contribution bounded in norm by \(C^{m+1}m!\). Changing the field basis back gives the same annihilator conclusion. No small separation scale between two different roots has been used.

### 5. The limiting measures and regularity consequence

The trace masses in (2) tend to one by definition of \(M_m\). On the compact frame bundle extract weak limits entrywise. They are positive matrix measures with positive semidefinite matrix densities of trace one with respect to their trace measures. Equations (11) and (19), tested on compactly supported subpatches, give the asserted line constraints by positivity and continuity of the testing rows. Even for an arbitrary collection of available roots the assertion follows using countably many local charts in the frame and complex root variables: each simple root has a neighborhood in that product where it is the unique such root for its chosen scalar component, and second countability gives a countable subcover. Analytic wall neighborhoods contribute zero by the plane estimate of Section 2 and analytic Dirichlet regularity. If the indicated alternatives cover the bundle, the nonzero limiting mass is impossible, so (1) fails.

In that case \(M_j\le C^{j+1}(j!)^{64}\) at all orders. The plane argument (4) and the fixed spatial Sobolev estimates of Section 3 give the same type of bounds on the closed exterior collar for pure directional derivatives, since shifts by finitely many orders and polynomial factors are absorbed in the geometric constant. Polarization of symmetric multilinear forms costs at most \(j^j/j!\le e^j\), so these are full Cartesian Gevrey bounds. At nonzero conormal the implicit wall graph has the same Gevrey order, using its one-sided jets. For clarity this last statement requires no two-sided extension theorem. At each point in a smaller graph chart use a real component with fixed transverse derivative bounded away from zero. Differentiate its zero trace formally, solve for the transverse displacement in the formal implicit equation, and majorize the Taylor coefficients of order \(j\) after division by \((j!)^{63}\). This reduces to the ordinary analytic implicit majorant with geometric coefficients: for a composition of order \(l\) with positive input degrees \(j_i\) summing to \(j\), \(l!\prod j_i!\le j!\), by the multinomial count or maximizing the product at \(j-l+1,1,\dots,1\). The linear transverse term is moved to the left before the recursion. Summing absolute coefficients in the two tangential variables only changes geometric constants. The convergent scalar implicit majorant therefore bounds the normalized coefficients geometrically, uniformly in the chart. This proves the claimed regularity.


