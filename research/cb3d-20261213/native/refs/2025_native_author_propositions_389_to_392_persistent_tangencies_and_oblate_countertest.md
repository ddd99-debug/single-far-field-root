# Proposition 389. Tangencies that can persist as the center varies

## statement

Take any **countable** family of reduced complex analytic surface charts \(S\) in three-space with no identically characteristic component. Thus on each component some regular point has a conormal with nonzero bilinear square. Use the real failures of Proposition 388, for the actual one-column data. For almost every center \(c\) with \(R=\mathcal R(c)>0\), simultaneously for every failure \(y=c+Rn\), every \(v\perp n\) real unit, and every
\[
            Z=y+\lambda m\in S,\qquad m=n+i v,\qquad |R+2\lambda|>R,
                                                                        \tag{389.1}
\]
the line meets \(S\) properly at \(Z\). Moreover either it meets the regular locus transversely, or the marked point and line are in a holomorphic family
\[
               Z=C(s),\qquad [m]=[m(s)],\quad m(s)^2=0,\qquad
      m(s)\cdot C'(s)=0,\qquad C'(s)\notin\mathbb C m(s).            \tag{389.2}
\]
Here \(C(s)\in S\) throughout and \(s\) is one complex parameter. Within the latter families any locally discrete exceptional parameters can be discarded, for any countable collection of such exceptional sets specified on a countable chart cover. The family of tangencies in (389.2) can be taken from countably many charts depending only on the given surfaces.

In particular the assertion controls the direction of Proposition 388 even if that direction is the only one at a real failure. It does not assert that the unknown wall has an analytic continuation to the point in (389.1).

## proof

Let \(K\) be the intersection of the closed limiting balls at all centers. Each real failure belongs to \(K\) by Proposition 388. For a fixed normal \(n\) there is only one possible contact \(y=Y(n)\) since the ball of radius \(R\) gives
\[
                n\cdot(x-y)\le -|x-y|^2/(2R),\qquad x\in K .        \tag{389.3}
\]
For a positive integer \(M\) restrict first to normals with such contact for \(R\le M\). One may enlarge their set to the compact set of normals with a point \(Y(n)\in K\) satisfying (389.3) with \(M\) in place of \(R\). Interchanging two such points gives
\[
 (n'-n)\cdot (Y(n')-Y(n))\ge |Y(n')-Y(n)|^2/M .
\]
In particular \(Y\) is Lipschitz there. Work in sphere charts, extending Lipschitzly in the chart, for instance by extending each scalar coordinate by the infimum of its Lipschitz cones. At almost every normal in this set we have a density point and a derivative \(D\) of the extension, by Lebesgue differentiation and the differentiability theorem for Lipschitz maps. For **each actual** \(R\) at such a normal,
\[
          D u\perp n,\qquad u\cdot D u\ \ge\ |D u|^2/R
                                   \quad(u\perp n).                \tag{389.4}
\]
For the second inequality it is useful to make the density-point choices simultaneously for the compact sets just defined with **all positive rational bounds** in place of \(M\), using the same extension on the subsets with smaller bound. Approach every tangent direction within each such subset containing \(n\), apply the last two-point estimate there, then decrease the rational bound to \(R\). Use the next larger integer for the initial extension if necessary. The first assertion follows also from (389.3) in the two directions, which bound the normal displacement by \(O(|n-n'|^2)\). A null set of normals loses only a null set of centers by the Lipschitz formula \(c=Y(n)-Rn\) on bounded radii times these charts. Thus we can work with normals.

The complex manifold of affine null lines has dimension three: locally choose a projective null direction and a position modulo that direction. Consider first any incidence chart of pairs \((Z,[m])\) whose map to this line space has constant rank and locally a smooth complex image \(J\). Suppose at an incidence there is a complex covector, written as a vector \(N\) by the bilinear dot product, annihilating the \(Z\)-derivatives of the chart and \(m\), with
\[
                N=A m+B e,\qquad e=n\times v,\qquad B\ne0.
\]
For a line based at \(y\) the functional on its variation given by \(N\cdot(\delta y+\lambda\delta m)\) annihilates \(T J\). Indeed the additional displacement from varying the line parameter is a multiple of \(m\), killed by \(N\). This expression is well defined at the indicated line in any local choice of representative and base point. A complex linear combination of local defining functions of \(J\) has this differential there.

Vary \(n,v\) by
\[
       \delta n=\alpha v+\beta e,\quad
       \delta v=-\alpha n+\gamma e,\quad
       \delta m=-i\alpha m+(\beta+i\gamma)e .
\]
The rotation \(\gamma\) is free at fixed \(n\). If \(D\delta n=P v+Q e\), the differential in question becomes
\[
                     iA P+B\big(Q+\lambda(\beta+i\gamma)\big).      \tag{389.5}
\]
It has real rank two. One may choose \(\beta=1\) and \(P=0\) by varying \(\alpha\). If the coefficient of \(\alpha\) in \(P\) is zero, (389.4) first gives \(Dv=0\) and then \(v\cdot De=0\) by considering \(v+t e\) for both signs of small \(t\), so the choice still exists. With \(P=0,\ \beta=1\) we have \(0\le Q\le R\) by (389.4). Now \(Q+\lambda\) and \(i\lambda\) are real independent, because
\(1+Q\Re(1/\lambda)>0\) by (389.1).

For precision on the projection in \(v\), take countable local defining systems for the images \(J\). Some scalar equation in a system has real rank two after this pullback, with nonzero derivative in the circle variable, by (389.5) and complex linearity. Indeed if each individual complex coordinate equation does not have that rank, use a countable dense set of complex linear combinations, since both rank conditions are open on the differential. Eliminate the circle variable by one real component using the smooth implicit function theorem with \(y,n\) treated independently. After substituting \(y=Y(n)\), the remaining real component is Lipschitz with nonzero differential at the point under consideration. Its zero set at such points has area zero by the density theorem: a differentiable function with nonzero derivative cannot vanish on a set of density one there. All local implicit charts can be chosen in a countable cover, so these incidences cost only a null set of normals. This argument eliminates an existentially chosen \(v\), not just almost every \(v\).

Here is the enumeration of the required incidence charts. On the regular noncharacteristic part of \(S\) a tangent null direction has the preceding \(B\ne0\) with \(N\) the conormal. The singular locus together with the regular characteristic locus is contained in an analytic set of complex dimension at most one by reducedness and the noncharacteristic hypothesis. Use its smooth curve pieces and points. At a point stratum choose \(N=e\). For a curve with tangent \(T\), if \(T\cdot m\ne0\), take \(N=e-(e\cdot T)m/(m\cdot T)\). If \(T\) is parallel to \(m\), take \(N=e\), working on the incidence chart over this curve. The only cases left have \(T\cdot m=0,\ T\notin\mathbb C m\). Then \(T\) is non-null since the radical of \(m^\perp\) is \(\mathbb C m\) and the quotient is one-dimensional nondegenerate. There are just two local holomorphic choices of projective null direction perpendicular to \(T\), giving (389.2).

The chart operations above require only countably many smooth pieces of analytic sets, each with constant rank for the indicated maps. For example one can first separate the regular part and its lower dimensional singular set, then on each smooth piece take the maximal-rank open sets for the line map and repeat on the lower dimensional locus of vanishing minors, working locally on irreducible components. Local finiteness of components and second countability give countable covers. In the curve case the map can first be taken on the whole product of the curve and the directions, since only annihilation of its position derivatives is needed when such an \(N\) exists.

A line locally contained in the surface and having any regular noncharacteristic point in the indicated open portion has already been excluded by tangency there. A line locally contained entirely in the exceptional analytic curve set is one of countably many lines, by its curve components. Each fixed projective null direction allows \(n\) only on one real great circle, the real plane of its real and imaginary parts. Thus these lines, and likewise locally discrete special parameters in the countably many remaining families, are removed at null cost. This proves the assertions.

# Proposition 390. Finite branching of the actual field at a persistent analytic contact

## statement

Use the family (389.2) near a contact (389.1), moving its parameter origin to that contact. Outside locally discrete parameter exceptions, suppose \(U\) of Proposition 387 on one exterior determination vanishes on a local branch of \(S\) reaching the line contact. More precisely, use the side (386.1) in the coordinates below and require vanishing on one of the root graphs there, or on a nonempty open part of that graph. No regularity of \(U\) is required at the contact. Then \(U\) continues to the contact as a holomorphic function on a finite branched cover with branch surface the characteristic ruled surface of (389.2). If the trace vanishes on **all** local determinations of this same root, the ambient field extends holomorphically without branching. Consequently the latter case is impossible on a singular line of Proposition 388.

## proof

Write \(m_0=n+i v\), take \(p=\overline{m_0}/4\), and use the local holomorphic representative \(m(s)\) with \(2m(s)\cdot p=1\). Use coordinates
\[
            \Psi(a,b,s)=C(s)+b m(s)+a p .
\]
Then \(\Psi(0,0,0)=Z\). Choose a local holomorphic \(E(s)\) perpendicular to \(m(s),p\), with \(E^2=1\). By (389.2),
\[
              C'(s)+b m'(s)=\kappa(s)m(s)+\eta(b,s) E(s),
                   \qquad \eta(0,0)\ne0 .
\]
Indeed \(m'\) is perpendicular to both \(m,p\). This proves local invertibility. The function \(m(Z)\) denoting minimum distance in Proposition 387, here calculated about \(c\), has differential \(\Re(m_0\cdot dZ)\) at each point of the nearby original line, by the strict gap \(|R+2\lambda|>R\). Thus on \(a=s=0\) the differential in these new coordinates is \(\Re(da)/2\), with zero transverse \(s\)-term, uniformly on a small \(b\)-disk. Taylor expansion gives a side (386.1) with \(s\) replacing \(z\).

The metric in these coordinates is
\[
                 da\,db+\kappa\,da\,ds+\eta^2 ds^2 .
\]
In the Laplacian the terms with an \(a\)-derivative are exactly \(4\partial_a\partial_b+2\eta_b\partial_a/\eta\), by inversion of the metric and the volume factor proportional to \(\eta\). Thus
\[
        Y=\sqrt{\eta}\,(U\circ\Psi),\qquad
        4Y_{ab}={\cal D}(b,s,\partial_b,\partial_s)Y                 \tag{390.1}
\]
with a linear differential operator of order at most two, with holomorphic coefficients. This conjugation removes the first \(a\)-derivative and requires only a fixed local square root.

The line intersection is isolated by Proposition 389. Use a monic Weierstrass polynomial in \(b\) for the reduced surface. Its discriminant is not identically zero by reducedness in characteristic zero. Locally factor it as \(a^j D_0(a,s)\) with \(D_0(0,s)\) not identically zero. At parameters with \(D_0(0,s)\ne0\), shrinking about that contact gives simple roots off \(a=0\). One may apply the argument on countably many charts along the family, separating the cluster at \(b=0\) if necessary. The discarded parameters are locally discrete in each such chart. On a cover \(a=t^q\) all these roots are holomorphic \(b=\beta(t,s)\): continuation off \(a=0\) only permutes finitely many roots around the puncture, and boundedness gives removal at \(t=0\) by the Laurent expansion in \(t\). Take a root carrying the assumed vanishing, with the determination chosen for \(t>0\) at small real positive \(a\). The old side can be chosen connected and simply connected, so the graph identity propagates on it.

We prove that \(Y(t^q,b,s)\) is holomorphic through \(t=0\), rather than just a formal solution in fractional powers. Use
\[
   t=\tau T,\qquad s=l\tau^{q/2}S_1,\qquad b=\beta(t,s)+h X ,
\]
where \(\tau,l,h\) are positive. Use \(W\) for the pullback of \(Y\), \(w=W_X\), and \(I_X w=\int_0^X w(T,\xi,S_1)\,d\xi\). The zero trace gives \(W=I_X w\). At \(T=1\) the old solution exists for \(|S_1|,|X|\le 2\) if \(l\) is chosen small for the side inequality, \(h\) small for the \(b\)-disk, then \(\tau\) sufficiently small. It is holomorphic also near these initial data.

After the substitution (390.1) becomes
\[
 w_T=\frac{\tau\beta_t}{h}w_X
      +\frac{q\tau^q T^{q-1} h}{4}
       {\cal D}\left(b,s,h^{-1}\partial_X,
          (l\tau^{q/2})^{-1}\partial_{S_1}
                      -h^{-1}\beta_s\partial_X\right) I_X w .       \tag{390.2}
\]
The differential substitutions include differentiation of coefficients, in particular the term containing \(\beta_{ss}\). All coefficient functions after expanding are holomorphic on \(|T-1|\le 4,\ |X|,|S_1|\le2\), and can be made uniformly as small as desired there. In fact for fixed \(l\) they are bounded by a constant times
\[
              \tau/h+\tau^q/h+\tau^{q/2}/l+h/l^2 .
\]
For the last term choose \(h\) small first, then choose \(\tau\) small. Derivatives of \(\beta\) in its original coordinates are bounded on a fixed smaller bidisk. The only second derivative not canceled by \(I_X\) is \(I_X w_{S_1 S_1}\).

Here is a convergent majorant for this longer time interval. In the variable \(t'=T-1\), use
\[
          V=M_0/(1-H),\qquad H=t'/2+2(X+S_1),
\]
with \(M_0\) chosen for the initial data, of unrestricted size. As in Proposition 386, \(I_X\partial_{S_1}^2 w\) is bounded coefficientwise by \(V_X\) under this majorization. All other terms before coefficient multiplication are bounded by a fixed multiple of \(V_X\), by integration of positive series and \(V_{S_1}=V_X\). Each coefficient with polydisk bound \(\epsilon\) is majorized by
\(\epsilon/(1-t'/4-(X+S_1)/2)\), dominated by \(\epsilon/(1-H/2)\). This last multiplier costs at most \(2\epsilon\) times \(V_X\) on \(V_X\). Since \(V_{t'}=V_X/4\), choosing \(\epsilon\) sufficiently small proves convergence by induction on time powers. In particular the solution crosses \(T=0\) at small \(X,S_1\). Recovering \(W\) by integration gives continuation of the old solution along the positive segment by uniqueness of its Taylor recurrence and then by identity. Undoing the changes yields the asserted holomorphic germ in \(t,b,s\).

Write it as \(\sum_{j\ge0}t^j Y_j(b,s)\). If \(j\) is the least index not divisible by \(q\) with \(Y_j\ne0\), then \(\partial_bY_j=0\) by (390.1) in the variable \(t\), since the right side of \(4Y_{tb}=q t^{q-1}{\cal D}Y\) uses only index \(j-q\). If all conjugate root graphs carry zero trace on the original determination, then
\[
       \frac1q\sum_{\omega^q=1}Y(t^q,\beta(\omega t,s),s)=0
\]
where \(Y(t^q,\cdot,\cdot)\) denotes the same continued germ on the chosen \(t\)-sheet throughout the sum. Terms of index less than \(j\) have only powers divisible by \(q\) after averaging. The coefficient at \(j\) is exactly \(Y_j(s)\), a contradiction. Consequently only integral powers of \(a\) occur and the ambient solution extends. This last step explicitly requires the other root traces on the same field determination.

# Proposition 391. A one-dimensional exceptional set for analytic wall contacts of all possible realizers

## statement

There is a set \(E_1\) in real space contained in a countable union of real analytic arcs and points, depending only on the input and the measured column, with the following property. For almost every center \(c\) in Proposition 388 use the real failure \(y\) and **any** direction \(v\) for which the measured total fails to extend on the whole lifted portion (387.1). At any point there, on either determination, consider any irreducible complex analytic surface germ \(S\) not everywhere characteristic. Suppose it gives a zero of the measured field on a local open-side branch reaching the point, in the sense of Proposition 390. Then

* \(y\in E_1\),
* the contact lies on a characteristic ruled surface as in (389.2), and the field admits the finite holomorphic branching of Proposition 390 with at least one genuinely fractional term,
* at least one other local determination of this root fails to give a zero on the same field determination.

In particular, vanishing on the entire exterior part of the analytic surface germ is impossible. The assertion includes analytic continuations of any genuine real wall patch whenever the indicated open-side zero identity holds. No a priori family of candidate walls has to be specified.

## proof

First there are only countably many charts required. The holomorphic germs obtained along paths from one regular germ at infinity can be covered by countably many analytic elements. Indeed use a countable basis of complex balls with rational centers and radii. Any continuation path is covered by a finite chain of overlapping such balls on each of which there is a holomorphic function, and the overlaps determine the functions uniquely from the initial germ by the identity theorem. Both determinations in Proposition 387 are included: the marking can be transported from the real exterior to any old-side point needed here. One way to see this is to write \(Z=X+iV\) relative to \(c\). A phase rotation \(e^{i\phi}Z\) preserves \(m(Z)\) and makes the real and imaginary parts perpendicular with the real part longer. Shrinking the imaginary part then increases the minimum circle distance to the origin, since it is the difference of the two lengths in this position. This reaches a real exterior point. A phase rotation by \(\pi\) of a real point followed by a real path back changes the radical sign. Thus no extra unrelated determination has been introduced.

On each such chart the nontrivial total has only countably many local irreducible zero sheets on a countable refinement. Analytic surface extensions of these sheets also need only countably many charts. In detail take a basis ball containing the proposed contact inside the domain of the proposed analytic surface. An irreducible component carrying the prescribed branch is determined there by any open piece of it in the old side. Two irreducible closed analytic hypersurfaces in this same ball sharing a relatively open piece agree by analytic identity. One can take the open piece at a common regular point of the reduced sheet and use a smaller basis ball there. This gives countably many choices. The same argument works for either physical sign. For a continuation from a smooth real open hypersurface the complex conormal there has nonzero square, so a component continued from such an analytic patch is not identically characteristic.

Apply Proposition 389 to this countable collection. The transverse alternative gives a holomorphic graph on which the trace vanishes, hence is impossible by Proposition 386. In the other alternative use Proposition 390, discarding its countably many chartwise discrete exceptions as in Proposition 389. Taking coordinates as in its proof gives the second and third assertions, since an unbranched extension would contradict the choice of the ruling.

It remains to localize \(y\) independently of \(c\). For each family (389.2) the real point \(y\) belongs to
\[
                    X(s,b)=C(s)+b m(s),\qquad b\in\mathbb C .
\]
Where this map has rank two its conormal is \(m(s)\), a nonzero complex null vector. Its real and imaginary parts are real linearly independent. The complex surface therefore meets real space in a real analytic curve locally at any real point of that chart, by the real implicit function theorem applied to the real and imaginary parts of a defining equation.

For rank loss use the normalization and frame of Proposition 390. The coefficient of \(E(s)\) in \(X_s\) is \(\eta_0(s)+b\eta_1(s)\), where \(\eta_0\ne0\) on a small chart. Its vanishing gives \(b=-\eta_0/\eta_1\) on \(\eta_1\ne0\), and along that graph the image has derivative proportional to \(m(s)\). A constant image contributes at most a point. At noncritical parameters of a nonconstant image the real points are isolated, since a nonzero complex null tangent has no nonzero real vector in its complex span. Explicitly the imaginary part of the image has injective real differential there. Critical parameters are discrete. Countable covers now give the asserted \(E_1\).

# Proposition 392. The single reached branch occurs for the preassigned physical unit plane

## statement

The exceptional curve and the distinction between one branch and all branches in Proposition 391 are necessary, even for a true total at the prescribed \(k,d\). A single smooth hard body gives, for almost every center, a singular ruling with an actual analytic wall tangent to it at multiplicity two, one reached zero trace and one missing trace on the same field determination. Its real failure points sweep a circle. This is a countertest of an attempted stronger exclusion and uses only one obstacle.

## proof

Use the hard oblate spheroid
\[
       \rho^2/A^2+x_3^2/H^2<1,\qquad
       A=\sqrt{a^2+H^2},\qquad a,H>0,\qquad \rho^2=x_1^2+x_2^2 .
\]
We need two facts of the native disk calculation 53-RP6, namely continuation of the scattered field off the whole focal disk \(K=\{x_3=0,\rho\le a\}\) with unequal banks on every open subdisk, and analytic dependence near its rim in the coordinates
\[
             \rho=a\sqrt{(1+\xi^2)(1-\eta^2)},\qquad
             x_3=a\xi\eta,\qquad \phi=\arg(x_1+i x_2).
\]
Here \(\xi>0\) off the disk. We recall the justification to specify why both facts hold for the fixed pure atom. Multiply the equation by \(a^2(\xi^2+\eta^2)\) in the orthogonal coordinates. With \(q=ka\) this gives
\[
 \partial_\xi((1+\xi^2)\partial_\xi)
   +\Delta_{S^2}-(1+\xi^2)^{-1}\partial_\phi^2+q^2(\xi^2+\eta^2),
\]
where \(\eta\) is the polar cosine. Diagonalize \(-\Delta_{S^2}-q^2\eta^2\) by azimuth \(m\) and parity in \(\eta\). Its ordered eigenvalues in the azimuth block differ from \(l(l+1)\) by at most \(q^2\) by the bounded perturbation estimate, \(l\ge |m|\). For normalized eigenfunctions \(\psi\) the spherical Sobolev norms of fixed order grow polynomially by iterating the Laplace equation. Their projection through \(j\le 3l/4\) has norm bounded by \(C l^{-2}\) times that through \(j+2\), using the spectral gap on those degrees and the bandwidth two of multiplication by \(\eta^2\). Iteration from \(j=\lfloor l/2\rfloor\) gives \(e^{-c l\log l}\) there. On \(\xi=H/a\) the scattered trace is minus the plane on a linear image of the sphere, hence its ordinary harmonic tail decreases faster than any exponential by Taylor truncation. Splitting at \(l/2\) gives the same property for its coefficients on these eigenfunctions.

Each normalized exterior radial response \(v\), with \(v(H/a)=1\), obeys
\[
    ((1+\xi^2)v')'+
      (q^2\xi^2+m^2/(1+\xi^2)-\lambda_{lm})v=0 .
\]
This follows by projecting the exterior solution for that one boundary eigenfunction. All other components with zero trace vanish by the outgoing flux or by exterior uniqueness of their separated solutions. The projection inherits the Sommerfeld condition since \(|x|=a\xi+O(1/\xi)\) and the real direction tends smoothly to the angular parameter. For the single mode the conserved flux \((1+\xi^2)\Im(\bar v v')\) is strictly positive by outward radiation and Rellich, since the trace is nonzero. In particular \(v(0),v'(0)\ne0\). The derivative at the hard wall grows at most polynomially in \(l\) by the exterior Dirichlet estimate from \(H^{1/2}\) to \(H^{-1/2}\) for the normal derivative, paired with \(\psi\) and the fixed smooth coordinate scale factor. On a fixed complex tube about the real interval from zero to the wall avoiding \(\pm i\), the system for \((v,v'/(1+l))\) has norm \(O(1+l)\), giving at most exponential growth on a smaller tube by integration. The separated angular equation has the same bound in interior \(\eta\)-charts avoiding \(\pm1\), using the real Sobolev bounds for initial data and the factor \(e^{im\phi}\). Thus the series for the plane response converges analytically near \(\xi=\eta=0\), and near the open real disk on its separate banks away from the axis. On the real angular sphere the Sobolev bounds give smooth convergence through the poles as well. This proves the indicated continuation using the actual exterior trace.

On the two banks put \(\eta=\pm u,\ u=\sqrt{1-\rho^2/a^2}\). Values are the values at \((0,\pm u,\phi)\), and the equally oriented first derivatives along \(x_3\) are \(\partial_\xi/( \pm a u)\) there. Matching values and normal derivatives on any open subdisk would by analyticity give even values and odd \(\xi\)-derivatives on the whole parameter sphere. The odd value coefficients and even derivative coefficients then vanish. Nonvanishing of \(v(0),v'(0)\) kills every boundary coefficient, contrary to the nonvanishing plane.

Now take a center \(c=-D e_\rho+c_3 e_3\) with \(D>0\) and horizontal unit \(e_\rho\). Put
\[
                y=a e_\rho,\qquad R=\sqrt{(D+a)^2+c_3^2}.
\]
The focal disk is in the closed ball and only \(y\) is at distance \(R\). The real continuation fails at \(y\): any through-germ would agree off the disk on both banks near the rim by local connectivity around the edge, contradicting the preceding jump test. Thus \(\mathcal R(c)=R\), by agreement on the joint ball exteriors. In particular these failures run over the whole rim. Put \(n=(y-c)/R\).

Any singular direction of Proposition 388 here must lie in the meridian plane of \(e_\rho,e_3\). Indeed if \(v\) has nonzero component \(v_\phi\) in the remaining horizontal direction, at \(Z=y+\lambda(n+i v)\), small positive real \(\lambda\), the holomorphic cylindrical coordinates satisfy
\[
                (\rho-a)^2+Z_3^2=\lambda^2 v_\phi^2+O(\lambda^3).
\]
The inverse map near the rim uses the two square roots since
\[
             (\rho^2+Z_3^2-a^2\ \pm 2iaZ_3)/a^2=(\xi\pm i\eta)^2.
\]
Their product of radicands is \(((\rho-a)^2+Z_3^2)((\rho+a)^2+Z_3^2)/a^4\), nonzero at these targets. The analytic expression in the rim coordinates therefore supplies ambient continuation on at least one determination. To check access, first move from \(y+\lambda n\) to \(y+\lambda n+i t\lambda v\), \(0\le t<1\). The minimum circle distance exceeds \(R\) by \(\lambda(1-t)\), and both radicands are nonzero along the path for sufficiently small \(\lambda\), since their linear coefficients are the two meridian projections \(n_\rho\pm i n_3\) perturbed by a term of modulus at most \(\sqrt{1-v_\phi^2}<1\). The exterior identity continues to the stated endpoint. This rules out such \(v\).

For either meridional sign write the line as \(y+t(e_\rho\pm i e_3)\). Its intersection with the wall is exactly the double root \(t=H^2/a\) by direct substitution. The corresponding \(\lambda\) in (389.1) has positive real part since \(n\cdot e_\rho>0\). Approach this point on the complex wall along
\[
              Z(\sigma)= A\cosh\sigma\, e_\rho
                             \ \pm i H\sinh\sigma\,e_3,\qquad
                     0\le\sigma<\operatorname{arsinh}(H/a).
\]
Its minimum circle distance to \(c\) is
\[
        \sqrt{(D+A\cosh\sigma-H\sinh\sigma)^2+c_3^2}>R .
\]
The starting point is the real equator, accessible along its exterior radial ray, and a neighborhood of the real wall there is outside the limiting ball. The true trace vanishes and hence vanishes on the complex wall locally by analytic identity. It continues along this path on the marked determination. At the endpoint the meridian equation has a simple fold: \(A\cosh\sigma-H\sinh\sigma\) attains its nondegenerate minimum \(a\), and the other null coordinate has nonzero derivative. Thus the arriving identity holds on one root graph in the exterior side. More explicitly the path has real displacement toward the exterior in the vanishing null coordinate before the fixed meridian phase rotation, with strictly positive real part after that rotation. It enters the side (386.1) in coordinates adapted to the characteristic family, which may here be taken by rotating the meridian through the azimuth. The local fold has two connected determinations over a smaller simply connected side. The continuation reaches the endpoint with the first identity. For a singular direction, guaranteed by Proposition 388, the other trace cannot vanish on this same field determination by Proposition 390 for almost every center. Hence the one-branch possibility is genuine even without any change to the incident atom or the boundary law.
