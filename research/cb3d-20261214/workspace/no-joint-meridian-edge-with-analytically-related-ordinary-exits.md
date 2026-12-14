# No joint meridian edge with analytically related ordinary exits

## Statement

Fix \(k>0\) and a prescribed unit plane, choosing the third axis in its direction. Use a true sound-soft total \(U=e^{ikz}+s\), with Sommerfeld radiation and leading scattered term \(e^{ikR}F(\theta)/(4\pi R)\). The original scatterer has bounded nonempty path connected material, a connected compact smooth embedded complete one-sided wall and connected own exterior. The following theorem concerns an axisymmetric continuation of the measured exterior germ. Constant incident phase due to a coordinate shift may be removed.

Assume the germ is rotational about that axis and has a single-valued real Helmholtz continuation outside a smooth bounded rotational core meeting the axis, smooth to its boundary from outside. The core has the same three connectivity and smoothness requirements. Assume the continuation is natural there: no real analytic Helmholtz germ across any core boundary point agrees with the exterior continuation nearby. **No boundary condition** is assumed on the core. Write \(K\) for its closed signed meridian disk, \(E=\mathbb C\setminus K\), and take \(a=r+iz,\ b=r-iz\) as independent complex coordinates, with \(r\) the signed radius. Use the continuation of \(\mathcal U=(U,\bar U)\) from the physical diagonal on the double cover of \(E\times\bar E\) explained in the appendix. Either determination may be used locally.

There is no open real interval with four regular smooth parameters
\[
 A\in\partial K,\quad D\in\partial\bar K,\qquad
 B\in\bar E,\quad C\in E
\]
satisfying all of the following:
* The functions come from the upper half of a neighborhood, holomorphic there and smooth to the interval, with \(A,D\) taking the upper half into the respective open exteriors. The two other values are strictly interior, and \(C=\phi(B)\) on the interval for a holomorphic germ with nonzero derivative through the interior value of \(B\).
* The three pairs avoid the exceptional sums, \((A+B)(C+D)(A+D)\ne0\). On individually specified local determinations,
\[
                \mathcal U(A,B)=\mathcal U(C,D)=\mathcal U(A,D)=0 .      \tag{1}
\]
The opposite-variable derivatives \(\mathcal U_b(A,B),\mathcal U_a(C,D)\) are nonzero vectors.

The conclusion does not require either partial derivative at the joint corner \((A,D)\) to be nonzero. The two regular ordinary exits at the ends of a joint contact can therefore never be linked even by a finite path of interior regular common zeros. Precisely, such a link means that the interior values \(B,C\) are connected along the interval by finitely many alternating interior coordinates, every consecutive pair in the correct order giving a simultaneous zero off the exceptional sum, continuously on fixed local determinations, with both partials of one entry nonzero there. Indeed the complex implicit function theorem on full neighborhoods would give the forbidden \(\phi\) by finite composition. This rules out a regular closed diagram with exactly two neighboring vertices on the boundary and all its other vertices interior. It does not assert that all diagrams have such a boundary arc. General CB uniqueness remains open.

## Proof

### 1. A characteristic experiment on a single complex arc

Off \(a+b=0\) put \(Z=\sqrt r\,\mathcal U\), with compatible local square roots, so each entry satisfies
\[
                    Z_{ab}=V(a+b) Z,\qquad
           V(z)=-\tfrac14(k^2+z^{-2}).                                 \tag{2}
\]
This follows directly from the axial Helmholtz equation. We first need a property of (2) which uses the inverse-square term.

Fix complex numbers \(a_0,b_0,b_1\) and a smooth simple compact regular arc \(\gamma\) from \(b_0\) to \(b_1\ne b_0\), avoiding \(-a_0\). For smooth scalar data \(Y\) on the arc with \(Y(b_0)=0\), evolve by
\[
       \partial_a L(a,b)=\int_{b_0}^b V(a+\beta)L(a,\beta)\,d\beta ,
                        \qquad L(a_0,b)=Y(b).                            \tag{3}
\]
Derivatives on an arc use its complex coordinate, dividing the parameter derivative by the nonzero tangent. We claim
\[
       L(a,b_1)=0\ \text{as a germ in }a
             \quad\Longrightarrow\quad Y'(b_0)=Y''(b_0)=0 .             \tag{4}
\]

Here are details of the Riemann function and its continuation. For endpoint \(a,b\) and source \(s,t\) write
\[
 T=(a-s)(b-t),\qquad \zeta=T/((a+b)(s+t)).
\]
Let \(h\) be the regular solution, \(h(0)=1\), of
\[
       \zeta(1+\zeta)h''+(1+2\zeta)h'+h/4=0.
\]
For \(n\ge0\) define
\[
 h_n(\zeta)=\frac{\zeta^{-n}}{n!}\mathcal I^n h(\zeta),\qquad
                 \mathcal I g(\zeta)=\int_0^\zeta g(v)\,dv .
\]
Then the Riemann function equal to 1 on \(a=s\) and on \(b=t\) is
\[
            R(a,b;s,t)=\sum_{n\ge0}(-k^2/4)^n T^n h_n(\zeta).
\]
In fact the coefficients of \(h\) are \((-1)^j((1/2)_j/j!)^2\), with rising factorials. Those of \(h_n\) have the additional factor \(j!/((j+n)!n!)\), so
\[
 \zeta(1+\zeta)h_n''+(n+1+2\zeta)h_n'+h_n/4=0,\quad
 n^2 h_n+n\zeta h_n'=h_{n-1}\quad(n\ge1).
\]
Applying \(\partial_a\partial_b+1/(4(a+b)^2)\) to \(T^n h_n\) gives the first left side times \(T^n/(a+b)^2\) plus the second left side times \(T^{n-1}\), with the latter term zero for \(n=0\). This proves (2) and the claimed data. The series converges locally normally at zero and along every fixed continuation off \(0,-1\), also with \(T\) in any compact set. Indeed for \(n\ge1\) the iterated primitive integrates \((\zeta-v)^{n-1}h(v)/(n-1)!\) along the continuation path, and \(1/n!\) is also present.

On every determination near \(\zeta=-1\), \(R\) is a holomorphic function plus a holomorphic multiple of \(\log(1+\zeta)\). The value of this multiplier at \(-1\) is nonzero, independent of \(T\) for that determination. To see this first use
\[
 h(\zeta)=\frac1\pi\int_0^1
      \frac{dv}{\sqrt{v(1-v)(1+\zeta v)}}
\]
on the initial interval \(-1<\zeta<0\), as follows by binomial expansion. The solution \(h(-1-\zeta)\) is regular with value 1 at \(-1\). Reduction of order, integrating \(1/[\zeta(1+\zeta)h(-1-\zeta)^2]\), gives the local logarithmic form for \(h\). The log coefficient is \(-1/\pi\) times the regular solution. Indeed near \(v=1,\ \zeta=-1+\delta\), the singular integral without the factor \(1/\pi\) differs by a bounded term from
\(\int_0^{1/2} [u(u+\delta)]^{-1/2}\,du=-\log\delta+O(1)\) for positive \(\delta\) tending to zero. Interchange the solutions for the behavior at zero. Loops based between these points around either puncture now act on the basis by adding \(\pm2i\) times the other solution to one solution and fixing the other. These loops generate the fundamental group. Thus the coefficient of \(h\) in its continuation back to this basis is 1 modulo \(2\mathbb Z[i]\) and cannot be zero. This proves the assertion for \(h\) on every branch. Each of its \(n\)-fold primitives for \(n\ge1\) has log coefficient vanishing to at least order \(n\) there. The series of both holomorphic parts and multipliers converge normally on a smaller disk. For example the multipliers of the primitives are the \(n\)-fold integrals of the log multiplier from \(-1\), bounded by \(C^{n+1}/n!\). Subtract their log terms and bound the regular parts on a fixed surrounding circle with one finite circuit using the path estimate, then use the maximum principle. The factors \(\zeta^{-n}\) cost at most a geometric factor there. This proves the assertion for \(R\).

By (2) with the two characteristic data for \(R\),
\[
 L(a,b_1)=\int_\gamma R(a,b_1;a_0,t)Y'(t)\,dt .                       \tag{5}
\]
Indeed using a variable upper endpoint \(b\) verifies (3) by differentiation, and uniqueness follows by iteration of the bounded linear evolution. Continue \(a\) from \(a_0\) off \(-\gamma\), approaching \(-b_0\) from the direction opposite to the tangent of \(-\gamma\) there. A simple smooth compact arc does not separate the plane. The path after departure can also avoid \(a_0\). In the kernel
\[
       1+\zeta=\frac{(a+t)(b_1+a_0)}{(a+b_1)(a_0+t)} .
\]
Thus the continuation in (5) is legitimate by compactness, keeping the regular small-\(\zeta\) germ for \(t\) sufficiently near \(b_1\) along this bounded path. Near \((-b_0,b_0)\) the kernel has the form \(H+K_1\log(a+t)\) with both coefficients holomorphic and \(K_1(-b_0,b_0)\ne0\). This is a uniform local form for \(t\) near the initial endpoint, by first continuing to a fixed point of the approach and then using the local log representation. Away from that endpoint the remainder of the integral is regular through \(a=-b_0\).

If the first nonzero order of \(Y'\) at \(b_0\) is \(m=0\) or \(1\), differentiate \(m+1\) times in \(a\) on the approach. The term with all derivatives on the logarithm diverges as a nonzero constant times the logarithm of the approach distance, up to bounded terms. In detail write \(t=b_0+\tau v+O(v^2)\) with \(v\ge0,\tau\ne0\), and \(a=-b_0+\tau\delta\). The leading integral is a nonzero multiple of \(\int_0^c v^m/(v+\delta)^{m+1}\,dv\). Relative errors of order \(O(v+\delta)\) are integrable uniformly, and all terms with fewer derivatives on the logarithm are bounded after integration. This contradicts a vanishing germ in (5) and proves (4).


### 2. Interior neighbors and the two independent motions

Suppose the stated interval exists. We can shrink it throughout. We use the continuation and smooth boundary values in the appendix. We first note that \(B\) cannot be holomorphic as a function of \(A\) across any subarc, and likewise for \(C\) as a function of \(D\). Indeed such an ordinary root \(B=\beta(A)\) gives a zero trace also inside by boundary uniqueness in the original upper parameter (extend zero by zero across the line). The regular first coordinate maps onto a one-sided neighborhood. On a common full small disk of opposite coordinates about the ordinary root, the profile \(Y(b)=Z(a,b)\) would satisfy
\[
 Y_a(b)=-\beta'(a)Y_b(\beta(a))+
                   \int_{\beta(a)}^b V(a+s)Y(s)\,ds .
\]
This is an analytic linear evolution across the first coordinate edge on the space of holomorphic profiles continuous on the closed disk, since the evaluation stays strictly interior. Picard iteration gives a holomorphic solution from the limiting profile, agreeing along an inward normal by uniqueness and then throughout a smaller one-sided neighborhood. This contradicts the fixed-neighbor nonextension in the appendix. In particular neither \(A+B\) nor \(D+C\) is constant on a subarc. We may work with \(V(A+B)V(C+D)\ne0\).

Use the complex time \(t=B\) on its regular smooth image arc, so \(B=t,\ C=\phi(t)\) are now prescribed holomorphic functions of time. Dots mean derivatives on the arc divided by the nonzero tangent of this time coordinate. No extension of the parameter change from the arc is used.

At a central time choose a simple compact smooth path of opposite coordinates from \(B\) to \(D\), in the open exterior up to the boundary endpoint, avoiding \(-A\). Choose it so that continuation from the prescribed ordinary determination gives the chosen determination at the joint point. Indeed a path from an interior point of the exterior of a Jordan disk to its boundary may be chosen with either parity around the disk: take an exterior annular coordinate and a simple spiral with radius strictly decreasing to one, using either of two consecutive winding numbers. Equivalently wind once more in a thin smooth collar after a simple access path to its outer rim. The omitted pole is on the boundary because \(-E=\bar E\); it is different from the endpoint. The two choices change the sign of the cosine term by the appendix. Do the same from \(C\) to \(A\) avoiding \(-D\), with the variables interchanged. Choose signs of the extra square roots so both weighted profiles match at the joint corner. The choices persist for nearby times, moving endpoints slightly and keeping each path in a thin neighborhood of the original one.

Write
\[
 Y(b)=Z(A,b),\qquad X(a)=Z(a,D)
\]
on the respective path neighborhoods with one-sided caps at the joint endpoints. Thus \(Y(B)=X(C)=0\). Put
\[
 p_j=Y^{(j)}(B),\quad r_j=X^{(j)}(C),\qquad p=p_1,\quad r_*=r_1.
\]
We may arrange
\[
                    \det(p,p_2)\det(r_*,r_2)\ne0 .                     \tag{6}
\]
In fact \(\dot p=p_2\dot B,\ \dot r_*=r_2\dot C\) by (2) at the zeros. Vanishing of a determinant on a subinterval gives a constant projective direction there. The corresponding nonzero constant scalar combination of the two field entries and its opposite derivative then vanish on the ordinary graph on the adjoining open side by boundary uniqueness in the initial upper parameter. In the open product this graph is noncharacteristic since both speeds are nonzero nearby. Analytic Cauchy uniqueness gives identically zero on a neighborhood, impossible since continuation back to the real end has two independent incident planes modulo decaying terms, on either determination. This proves (6) on a dense open subset.

Set \(u=\dot B,\ v=\dot C\). All four given coordinate speeds are nonzero. Differentiating the profiles with (2) and the ordinary zero traces gives
\[
 \begin{split}
 \dot Y(b)&=-u p+\dot A\int_B^b V(A+\beta)Y(\beta)\,d\beta ,\\
 \dot X(a)&=-v r_*+\dot D\int_C^a V(\alpha+D)X(\alpha)\,d\alpha .      \tag{7}
 \end{split}
\]
We describe precisely a state containing these profiles on which all the equations can be used without evaluating an unknown function at a variable point outside its domain.

Use fixed thin simply connected tubes on the respective exterior sides of the paths with smooth boundaries containing short arcs of the true coordinate boundaries at the joint endpoints and full small disks about the ordinary endpoints. Shrink to keep the poles uniformly away. The profiles live in the complex Banach spaces of holomorphic functions inside these tubes, \(C^6\) on their closures with the usual norm. The integrals in (7) are bounded primitives obtained by integration from a fixed interior point and subtraction of the evaluations at the lower endpoints. Bounded path lengths control the values, and differentiation controls the derivatives. Evaluations at \(B,C\) through order three are holomorphic functions of state and time, because these are interior points varying holomorphically with time. All state formulas below use only these evaluations or fixed ones and ordinary evaluation of holomorphic functions in full disks.

For the joint value use two more holomorphic functions in a small *full* bidisk with fixed center \(a_*,b_*\), the joint coordinate values at the central time. On the actual product of the one-sided caps, the Goursat formula has the form
\[
 \begin{split}
 Z(a,b)={}& f(a)+g(b)
      +\int_{a_*}^a K(a,b,\alpha) f(\alpha)\,d\alpha
      +\int_{b_*}^b N(a,b,\beta) g(\beta)\,d\beta ,\\
 f(a)={}&Z(a,b_*),\qquad
 g(b)=Z(a_*,b)-Z(a_*,b_*).                                           \tag{8}
 \end{split}
\]
The kernels are holomorphic on slightly larger full polydisks and vanish respectively at \(b=b_*\) and \(a=a_*\). To verify this, iterate \(Z=f+g+\int_{a_*}^a\int_{b_*}^b V(\alpha+\beta)Z(\alpha,\beta)\,d\beta\,d\alpha\). In the term with \(j\ge1\) integrations in each variable acting on \(f\), keep the innermost first variable fixed. The remaining ordered integrals in the kernel cost at most \(M^j L^{2j-1}/[(j-1)!j!]\) on bounded paths of length at most \(L\), for \(M\) bounding \(|V|\). They are analytic in all endpoints by integration in full disks. The same argument applies to \(g\), and the remainder tends to zero on actual paths by the two factorials. The argument also works on paths made of an old part carrying smooth data and a new part carrying holomorphic extensions chosen just along that part.

Use as states \(A,D,Y,X\) and the two integral terms of (8) as functions of the displayed first two slots \(a,b\) in a smaller full closed bidisk, with upper integration bounds replaced by \(A,D\) respectively. Take the uniform norm for holomorphic functions continuous there, keeping \(A,D\) strictly interior to the bidisk. Denote these states by \(I_1,I_2\) for the integrals. Their derivatives are
\[
 \dot I_1(a,b)=K(a,b,A)Y(b_*)\dot A,\qquad
 \dot I_2(a,b)=N(a,b,D)(X(a_*)-Z(a_*,b_*))\dot D.
\]
The joint value along the observed states is the following holomorphic function of the state
\[
                 J=Y(b_*)+X(a_*)-Z(a_*,b_*)+I_1(A,D)+I_2(A,D).
\]
This construction avoids a moving evaluation at an upper-side endpoint of an unknown profile.

Denote the full state by \(s\). The evolution just given is
\[
                   \dot s=H+\dot A\,P+\dot D\,Q ,                    \tag{9}
\]
with \(H\) the two constant-in-space profile terms of (7) and all its other entries zero. The two state vector fields \(P,Q\) change \(A,D\), respectively, at unit speed, with the corresponding profile integral and integral-state terms, all other entries zero. At frozen time these motions commute as they involve disjoint state blocks. Write \(P J,Q J\) for directional derivatives, and set
\[
           L=P J,\quad M=Q J,\quad T_0=u p+v r_* .
\]
Thus \(H J=-T_0\), and the observed identity \(J=0\) implies
\[
                       L\dot A+M\dot D=T_0 .                          \tag{10}
\]
All three vector fields are holomorphic in the state near the observed point with holomorphic dependence on complex time.

We record a consequence of the two frozen motions at any observed time. If \(A,D\) are varied to \(\alpha,\beta\) by \(P,Q\) at that time with no \(H\) contribution, the resulting \(J\) is a holomorphic function \(Z^*(\alpha,\beta)\) near \((A,D)\) satisfying (2). Its partial derivatives are the transported \(L,M\). On the line \(\beta=D\) it is exactly (3) with initial profile \(Y\), from \(B\) to \(D\), and similarly on \(\alpha=A\) with \(X\) from \(C\) to \(A\).

Here is a verification. At fixed time the profile evolves under \(P\) by (3) with its own interior starting endpoint held fixed. In (8) append to the old \(f\)-path a path from \(A\) to \(\alpha\) carrying this evolved profile evaluated at \(b_*\). Likewise append to the \(g\)-path the \(Q\)-evolution at \(a_*\) less the fixed corner constant. Values agree at both joins. Integrating the state equations gives exactly the two resulting integrals. The iterated representation on the concatenated paths gives (2) on the new product, by differentiation in the new endpoints of the double primitive equation. When only the first path is lengthened, keep the other endpoint variable in its old cap with paths from \(b_*\). Along the join \(\alpha=A\) the new solution equals the old profile \(Y\), and along \(b=b_*\) it equals the new input from (3). The evolution (3) itself solves (2) and has exactly these traces. Uniqueness by the same double iteration on the new first path and the old second cap gives equality up to \(b=D\). The other assertion follows by interchanging paths. Thus \(Z^*\) describes the frozen evolution, with no supposition of analytic continuation of the observed solution through the core.


### 3. A free direction

Call a scalar identity a holomorphic function \(G(t,s)\) of time and state vanishing on the observed states on an open subarc. The rows
\[
                         (P G,Q G)                                   \tag{11}
\]
of all such identities have rank at most one at an observed state. Otherwise differentiating two identities gives the system
\[
          (P G)\dot A+(Q G)\dot D=-G_t-HG .
\]
It solves for the two velocities by holomorphic functions on a state and time neighborhood. Equation (9) then has a holomorphic solution from the observed value on a full time disk, by local Picard iteration (holomorphic state functions are bounded and Lipschitz on small enough balls by continuity and the Cauchy estimates). Its restriction to the smooth time arc agrees with the observed states by uniqueness of the ordinary differential equation along the arc. The resulting \(A(t)\) has nonzero derivative. Its inverse would make \(B\) holomorphic through the first boundary as a function of \(A\), already excluded.

Suppose one row stays nonzero on a smaller interval. Take its perpendicular coefficients \(\lambda,\mu\) in the bilinear sense, so
\[
                          R_0=\lambda P+\mu Q
\]
uses holomorphic state functions with the same time regularity as above. For every identity \(G\), \(R_0 G\) is again an identity by (11). Thus at each fixed observed time the local holomorphic flow in the state of \(R_0\), with time frozen, preserves the vanishing of every such \(G\) as a germ. Indeed all its derivatives of all orders along the flow vanish at the observed state. We need this conclusion only for finitely many given identities. This argument uses no finite-generation assumption on the collection of all identities.

First consider an interval where \(T_0\ne0\). By (10) a nonzero row of \(J\) is available locally. Both \(L,M\) lie in \(\mathbb C T_0\) by (10) and rank at most one. That alignment persists along the frozen flow, since the two determinants expressing it are identities. Moreover \(p,r_*\) are constant along this flow. For instance \(Pp=V(A+B)Y(B)=0\) because \(Y(B)=0\) remains zero by (7) in the frozen motion, and \(Qp=0\). The other corner works the same way. Thus \(T_0\) is fixed, and we may project onto a fixed nonzero linear functional annihilating \(T_0\).

The corresponding scalar projection of \(Z^*\) vanishes together with its two first partial derivatives on the analytic curve of the flow in \((\alpha,\beta)\). At least one coordinate varies regularly at the starting point. If both coordinates are nonconstant, on a smaller arc both derivatives along the curve are nonzero. The curve is noncharacteristic for (2), so analytic Cauchy uniqueness implies vanishing of the projection in a neighborhood, hence throughout a smaller connected bidisk containing the starting point. Equivalently, in coordinates flattening the arc the coefficient of the second normal derivative is nonzero and all its Taylor coefficients follow recursively from zero Cauchy data. If one coordinate is constant, the projected value already vanishes on the corresponding coordinate line. In either case (4) on one of the two paths contradicts (6).

It remains to treat \(T_0=0\) on the interval. If \(L=M=0\) throughout a subinterval, any nonzero row (11) there yields the same argument: now both partial derivatives vanish along the frozen flow, and one may use any nonzero projection. Such a row exists. In fact differentiation of \(T_0=0\) gives the identity
\[
              T_1=u^2 p_2+\dot u p+v^2 r_2+\dot v r_*=0,
\]
and
\[
       P T_1=u^2 V(A+B)p,\qquad Q T_1=v^2 V(C+D)r_* .                  \tag{12}
\]
The vectors are nonzero by the choice of arc. These formulas follow from differentiating the profile integral at the fixed ordinary endpoint and using its zero trace. In particular a component gives a nonzero row.

### 4. The remaining aligned case

We can now choose a subinterval with \(T_0=0\) and \([L\ M]\) of rank one. By (10) its kernel is spanned by \((\dot A,\dot D)\). Hence every row (11) annihilates those actual velocities. Put
\[
                          x=A+B,\qquad y=C+D .
\]
Equation (12) gives
\[
                         u V(x)\dot A=v V(y)\dot D .                  \tag{13}
\]
Differentiating \(T_1=0\) along the observed states, the two velocity terms cancel by (12) and (13), while the constant profile variations in \(H\) have no spatial derivatives. Thus we have a further identity
\[
 T_2=u^3p_3+3u\dot u p_2+\ddot u p
             +v^3 r_3+3v\dot v r_2+\ddot v r_*=0 .
\]
Apply \(\dot A P+\dot D Q\) to it at observed states. Here
\[
       Pp_3=2V'(x)p+V(x)p_2,\qquad
       Qr_3=2V'(y)r_*+V(y)r_2.
\]
Using (13) and dividing by its common nonzero value leaves
\[
  u^2\left(2\frac{V'(x)}{V(x)}p+p_2\right)+3\dot u p+
  v^2\left(2\frac{V'(y)}{V(y)}r_*+r_2\right)+3\dot v r_*=0 .
\]
Substituting \(T_1=0,\ r_*=-up/v\) gives the scalar identity
\[
                   u\frac{V'(x)}{V(x)}+\frac{\dot u}{u}
                =  v\frac{V'(y)}{V(y)}+\frac{\dot v}{v}.
\]
All coefficient derivatives used here are holomorphic in complex time. Apply the same frozen directional derivative at the observed states to this identity and use (13) once more. It gives \(K_0(x)=K_0(y)\), where
\[
 K_0(z)=\frac{(V'/V)'(z)}{V(z)}
           =-8\,\frac{3k^2 z^2+1}{(k^2 z^2+1)^3}.
\]


At this point the arguments are complex. The derivative \(K_0'\) is nonzero at both on the chosen arc, since \(x,y\ne0\) and \(V(x)V(y)\ne0\). Shrink to write \(y=\Lambda(x)\) with a fixed analytic branch satisfying \(K_0(\Lambda(z))=K_0(z)\). The row rule applied to \(y-\Lambda(x)\) gives \(\dot D=\Lambda'(x)\dot A\). Actual differentiation of the identity along the time arc gives in addition
\[
                           \Lambda'(x)=v/u .
\]
Since \(v/u=\phi'(t)\) is analytic across the time arc, \(\Lambda'\) must be constant. Otherwise on a smaller arc \(\Lambda''(x)\ne0\), since \(x\) is nonconstant on every subarc. Analytic inversion then makes \(x\) holomorphic through the arc in \(t\), and likewise \(A=x-t\), impossible as before. The affine map \(\Lambda\) preserves the rational function \(K_0\), hence permutes its only two poles \(\pm i/k\). Thus \(\Lambda(z)=\sigma z,\ \sigma=\pm1\). We have obtained
\[
            D=\sigma A+c,\qquad C=\sigma B-c                         \tag{14}
\]
for a complex constant \(c\), since \(v=\sigma u\).

### 5. Using the one incident plane

Both relations hold also on the upper parameter side by boundary uniqueness. In a neighborhood of a point of the adjoining interior ordinary graph compare \(Z(a,b)\) near \((A,B)\) and \(Z(\sigma b-c,\sigma a+c)\) near \((C,D)\), using the determinations from the two paths. The two functions solve the same equation by evenness of \(V\), with both zero on the graph. Their \(b\)-derivatives sum to zero on the graph by \(p+\sigma r_*=0\), first on the arc and then inside by boundary uniqueness. The sum of the functions is therefore zero as a germ by analytic Cauchy uniqueness. For the unweighted pairs the resulting identity is equality up to a constant nonzero scalar, since the two sums of the coordinates have ratio \(\sigma\).

The map \(a\mapsto \sigma a+c\) must take \(E\) onto \(\bar E\). Indeed compare the germ with its opposite neighbor \(b\) fixed at an interior point. In the \(a\)-plane the domains are \(E\) and the inverse image of \(\bar E\). If unequal, one of these connected open domains contains a point outside the closure of the other (both are exteriors of smooth closed disks). Join the comparison point to this point in that domain avoiding \(-b\). This avoids the exceptional sum for both fields. At the first departure from the other domain, continuation of the germ equality along the path gives a fixed-neighbor analytic extension at its edge. This contradicts the appendix. Agreement on the local open side at departure follows by the one-sided chart and continuation along the final path segment.

Since \(\bar E=-E\), the negative sign in (14) forces \(c=0\) by boundedness of the complementary disk, contradicting \(A+D\ne0\). In the positive case comparing area centroids of the two complementary disks gives \(\Re c=0\), because each is symmetric with respect to reflection in the imaginary axis. Now (14) also takes \(\bar E\) onto \(E\) by the corresponding opposite-coordinate map. We may continue the two unweighted germs on matched paths to the real end, avoiding the exceptional sum. On a real meridian the transformation preserves signed \(r\) and takes \(z\) to \(-z-\Im c\). On both determinations the first entry at the real end is \(e^{ikz}\) up to \(O((r^2+z^2)^{-1/2})\): the second determination is twice the entire part minus the physical one, and the entire correction is an integral of the real sine kernel against a compact smooth density, with the same decay. Letting \(r\to+\infty\) at arbitrary fixed \(z\) on the same exterior end now equates \(e^{ikz}\) to a constant multiple of \(e^{-ikz}\) for every \(z\), impossible. This proves the theorem.


### Appendix. Meridian determinations and fixed-neighbor nonextension

We include the continuation argument using \(C\) for the rotational core within this appendix, \(\alpha,\beta\) for independent coordinates, and \(A,B\) for temporary kernel factors.

The signed section of the core with its boundary is a smooth closed Jordan disk. In fact the quotient wall by rotations is a connected compact one-manifold, with boundary at the poles by the invariant horizontal tangent plane and smooth local graph there. Since the material meets the axis there are poles and the quotient is an interval. Its positive arc and its signed reflection give the smooth Jordan curve. In particular \(-\bar K=K\). Set \(R=\max_K|\Re\alpha|\).

#### The two determinations

Write \(U=p+s\), with \(p=e^{ikz}\). Extend \(s\) smoothly into the core, invariantly (by smooth extension in boundary charts and averaging rotations). There is a smooth compact volume density supported in \(\overline C\), flat at the wall, whose outgoing potential gives that extension. In fact use \(-(\Delta+k^2)s\) for the extended function and whole-space outgoing uniqueness. In the signed source section its restriction is flat on \(\partial K\). Split the outgoing kernel into the cosine part \( \cos(k\sqrt Q)/(4\pi\sqrt Q)\) and the entire part \(i\sin(k\sqrt Q)/(4\pi\sqrt Q)\). For the reflected field \(\bar U\) use the conjugated density, opposite plane and opposite sign in the entire part, with the same cosine kernel. Denote the two-component field by \(\mathcal U\), and its entire part including the planes by \(\mathcal P\). All continuations are for this pair together. The two possible values will be \(\mathcal P+\mathcal C\) and \(\mathcal P-\mathcal C\), where \(\mathcal C\) comprises the two cosine potentials on a local determination.

For a source of radius \(u\ge0\) and height \(h\), and azimuth \(\phi\),
\[
 \begin{split}
 Q&=r^2+(z-h)^2+u^2-2ru\cos\phi=(1-t)A+tB,\quad t=(1-\cos\phi)/2,\\
 A&=(\alpha-u-ih)(\beta-u+ih),\qquad
 B=(\alpha+u-ih)(\beta+u+ih).
 \end{split}
\]
On the product with \(\alpha+\beta\ne0\), for \(u>0\) neither endpoint vanishes and \(A-B=-2u(\alpha+\beta)\ne0\). In the variable \(\zeta=e^{i\phi}\) the two roots of \(Q=0\) are distinct and in \(\mathbb C^*\). Along a compact path in this product transport the unit circle by deformations avoiding the roots and zero, carrying the square root along it. Subdivision and disk isotopies of two moving distinct points suffice. Locally one may fix the resulting contour to vary the target holomorphically. The same deformations work in an open source neighborhood by compactness along the path, and give continuation of the integral by a finite partition of unity in the source. At \(u=0\) the kernel has no angular dependence and the real contour works along any such fixed path for all small \(u\). These continuations agree on overlaps by uniqueness of continuation of the initial germ.

For a closed target loop based at a real exterior point, the terminal contour with its chosen square root is homotopic to the original one with possibly reversed square-root sign, uniformly as to sign over the sources. Indeed at that endpoint compare the transported lifted loop with the original lift and with its negative. Each homotopy class comparison is locally constant for \(u>0\), by local trivialization moving the two punctures, and the original real circle there always avoids the roots. For small \(u\) the claim holds with one sign by the preceding real-contour observation. The positive-radius source section is connected and reaches the axis in its closure. The comparisons thus hold throughout it. This proves the claimed sign monodromy, without assuming that a contour stays real along the loop. The product minus \(\alpha+\beta=0\) is path connected. One may work on the finite cover given by the physical square root for a single fixed axis source, which records this sign, or with the two local choices. The reflected pair at conjugate interchanged coordinates is obtained by conjugation and interchange of the components with the compatible sign.


We explain why the missing complex axis belongs to the same continuation. At \(\alpha+\beta=0\) one has \(Q=A=B\ne0\) at every source, uniformly for the fixed target. In a small ball about this target the real contour therefore works with a continuous choice of sign, holomorphically in the two target coordinates. To compare it with a determination reached off the axis, stop at a nearby point off the axis in the ball. There the transported loop is homotopic to this real loop on the root surface up to sign: just as for a loop based at a physical point, the comparison is locally constant in positive-radius sources, and for sources close enough to the axis the unchanged real contour works on the compact arrival path and at its endpoint. The argument is about that one path, so it does not require a uniform small-source neighborhood for all paths. The comparison sign is recorded by continuation for an axis source. More explicitly fix a point \((0,h_0)\) of the source section on the axis and take the cover
\[
                      \xi^2=(\alpha-ih_0)(\beta+ih_0)
\]
with positive root on the physical real diagonal. On a small ball the consistent real-contour square roots are specified by this sign because the source section is connected and at the central axis target the nonvanishing \(Q\) has a continuous root on the disk of sources (and then nearby uniformly on the real contour). The construction extends the pair holomorphically over the claimed product cover. This is an assertion about the original field, before any multiplication by \(\sqrt r\).

#### Boundary regularity, including near polar sources

Both branches are smooth up to a single characteristic boundary \(\alpha\in\partial K,\ \bar\beta\in E,\ \alpha+\beta\ne0\), with one-sided holomorphic jets. The analogous statement holds with coordinates interchanged. The estimates below also give growth bounds. For \(u>0\) let
\[
                  M_j=\langle Q^{j-1/2}\rangle
\]
denote the transported angular average with normalized \(d\phi\). The identities
\[
 M_{-1}=M_1/(AB),\qquad
 (2j+1)M_{j+1}=2j(A+B)M_j-(2j-1)AB M_{j-1}\quad(j\ge1)
\]
follow by integrating the derivative of \(\sin\phi\, Q^{j-1/2}\), with \(j=0\) giving the first. They hold by continuation from positive distances. Along a target path the pair \((M_0,M_1/A)\) satisfies a linear system with coefficient norm bounded by an absolute constant times
\[
          |dA/A|+|dB/B|+|d(A-B)/(A-B)|.
\]
Indeed writing \(D=A-B\), differentiation gives
\[
 2dM_1=M_1\,dD/D+M_0(dA-A\,dD/D),
 \qquad 2dM_0=-M_0\,dD/D+(M_1/A)(dD/D-dB/B).
\]
This bound has no negative power of the source radius.

For clarity, in a small target product chart ending at the boundary, take an interior base point on a normal collar at fixed small positive distance and use smooth short tangential paths there, then a straight inward approach to the boundary along the exterior normal coordinate at distance \(s>0\). Keep \(\beta\) in a compact chart disjoint from \(\bar K\) and \(\alpha+\beta=0\). Write \(\delta=\operatorname{dist}(u+ih,\partial K)\), also the distance for \(-u+ih\). Each factor \(|\alpha\mp u-ih|\) is at least \(s+\delta\), since any segment to the source crosses the wall. Other logarithmic derivatives are bounded on the path except for the same type if a second boundary is approached. On initial compact subsets uniform bounds follow from the contour construction. Gronwall's inequality gives bounds by a fixed power of \(1+1/\delta\) uniformly to the boundary. Each fixed number of target derivatives obeys such bounds by the rational differential system, which uses only logarithmic derivatives as above. The recurrence bounds \(M_j\) by
\[
 C (1+1/\delta)^N \,[C(1+|A|+|B|)]^j
\]
on compact charts, with fixed derivatives allowed after adjusting constants and powers (or differentiate the recurrence, increasing the geometric constant). The factorial series for the cosine and the entire sine quotient converge with these bounds. For each interior source the integrands continue locally to the edge, and flatness of the smooth density permits differentiation and passage to the boundary to every order. The same proof works at any double boundary point off \(\alpha+\beta=0\), since the two logarithmic estimates apply successively and the source distances for the two factors are the same by reflection. In particular it works at the simultaneous real corner \(\alpha=a,\ \beta=\bar a,\ a\in\partial K,\ \Re a\ne0\): use successive normal paths in both variables near that corner, keeping \(\alpha+\beta\ne0\). For the physical determination these corner values and derivatives are the physical ones on the real diagonal, by passage from the true fluid. This proves the asserted regularity and the needed corner version.

#### Extension of a fixed-neighbor trace would contradict naturality

Suppose the pair with the other coordinate fixed in its open exterior extends analytically through a point of the first boundary off the exceptional sum. We may take a nearby edge point \(a\) off the poles since the extension is through a full disk. The same extension holds for the weighted pair \(Z\). Transport along an interior path in the other variable avoiding \(-a\), to \(\beta_1\) close to \(\bar a\). For a short step starting at \(b_*\) use a fixed \(\alpha_1\) close to \(a\) in the open exterior and solve
\[
 Z(\alpha,b)=Z(\alpha,b_*)+Z(\alpha_1,b)-Z(\alpha_1,b_*)
       +\int_{\alpha_1}^\alpha\int_{b_*}^b V(s+t)Z(s,t)\,dt\,ds .
\]
On full small disks the integral is a contraction, the first trace is extended and the second available from the open exterior. Uniqueness by the same integral equation near the interior base point gives agreement. Finitely many steps suffice by compactness, choosing the first base point anew if needed. Near the real corner we may choose the physical determination, since changing the sign of the cosine term changes the unweighted pair to its negative plus a holomorphic correction. The same argument on a full first disk about \(a\) and a smooth-sided second half-chart containing \(\beta_1\) gives the extension for all nearby open second coordinates: use uniformly short integration paths and the boundary bounds just proved, keeping the sum off zero. Conjugating and interchanging now supplies both extended traces for interior base coordinates arbitrarily near \((a,\bar a)\). The double integral equation on two full small disks yields a joint extension, contradicting naturality on the physical diagonal. Interchange the variables for the other boundary.
