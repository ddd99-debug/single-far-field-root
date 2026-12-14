# Joint meridian exits on a true hard wall force analytic arcs

## Statement

Fix any \(k>0\) and any unit plane of coefficient one, choosing the third axis in its direction. Use the sound-soft Helmholtz total \(U=e^{ikz}+s\), with Sommerfeld radiation and leading scattered term \(e^{ikR}F(\theta)/(4\pi R)\). Suppose the bounded nonempty path connected material has a connected complete compact smooth embedded one-sided wall and connected own exterior, is rotational about this axis and meets it. Constant incident phase from an origin shift may be removed. Let \(K\) be the closed signed meridian disk in \(a=r+iz\) with signed radius \(r\). Use independent complex coordinates \(a,b=r-iz\) in the product of \(E=\mathbb C\setminus K\) and \(\bar E=\{\bar a:a\in E\}\). Continue the pair \((U,\overline U)\) from the physical diagonal on the two-sheeted cover in Appendix A. Both entries are continuations from a single experiment.

Consider an interval of joint contacts on this actual Dirichlet wall. In detail take regular smooth parametrizations
\[
       A(t)\in\partial K,\quad D(t)\in\partial\bar K,\qquad
       B(t)=\overline{A(t)},\quad C(t)=\overline{D(t)}
\]
where \(A,D\) are holomorphic on the upper side, smooth to the interval, and take the upper side into \(E,\bar E\), respectively. Require
\[
             (A+B)(C+D)(A+D)\ne0,\qquad
          \mathcal U(A(t),D(t))=0                                      \tag{1}
\]
on one locally fixed determination of the continued pair. This includes the positive-slope open joint exits of a common zero curve in exterior conformal coordinates whenever the comparison edge itself is this physical wall. Only (1) on the interval is needed.

**Conclusion.** There is a dense open subset of the interval on which both \(A,D\) extend holomorphically through the interval. In particular each subinterval contains simultaneous analytic arcs of the two physical meridians. There is no contraction hypothesis on the contact map, no second joint exit is required, and no independence or nonvanishing is assumed of the two gradients at the joint contacts.

An edge on which the physical Dirichlet trace is unknown does not meet this hypothesis just by being a boundary of continuation. The theorem does not prove that a pair has such an arc, or exclude analytic inner walls. General CB uniqueness remains open.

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

### 2. The real contacts and two independent motions

It suffices to find a simultaneous analytic subarc inside every open subinterval. Suppose an open subinterval contains none. We may shrink throughout the proof. We may take \(D\ne B\), since identity on an interval would already give extension by gluing the upper and lower holomorphic functions across their common smooth trace.

At a central point fix simple paths in the opposite variables from \(B\) to \(D\) and \(C\) to \(A\) respectively, each entering its open exterior immediately, ending at its other endpoint from inside, and avoiding the pole of (2) for the fixed other coordinate. Choose the paths so that continuations from the two physical corners reach the determination in (1). This is possible by Appendix A. On either exterior use paths just outside the two complementary boundary arcs with short end pieces, in smooth collars. Their concatenation with one orientation reversed winds once about the signed disk and gives the two choices for the pair. The possible pole on the boundary is avoided, as the endpoint sums are nonzero. Choose compatible signs of the additional square roots in \(Z\) to agree at the joint corner. On each narrow path neighborhood use the respective continued profile, with the physical determination at its real corner. Choices persist on a smaller interval. For nearby endpoints one can vary the simple paths inside the same thin neighborhoods by small changes at the ends. In particular the path on each side goes between two different boundary points.

Write the profiles at current \(t\) as
\[
 Y(b)=Z(A,b),\qquad X(a)=Z(a,D)
\]
along these respective neighborhoods, including small one-sided caps of both ends. They agree on the joint determination at \((A,D)\). In all derivative formulas \(B,C\) are prescribed functions holomorphic on the lower side by reflection. Both real corners are true Dirichlet contacts, so
\[
 Y(B)=X(C)=0,\qquad p_j=Y^{(j)}(B),\quad r_j=X^{(j)}(C),\qquad
                 p=p_1,\quad r_*=r_1 .
\]
Here \(p,r_*\) are two-component vectors, distinct from the scalar plane and meridian radius. We can arrange on our interval that
\[
                  \det(p,p_2)\det(r_*,r_2)\ne0 .                     \tag{6}
\]
Indeed the physical first vector is a nonzero scalar factor times the pair of normal derivatives \((q,\bar q)\), with the analogous description at the other real corner. The factor arises from the coordinate derivative and \(\sqrt r\), with \(r\ne0\) at the real contacts. The conormal cannot vanish identically on any open arc, and its phase modulo \(\pi\) cannot be constant on any open nonvanishing arc. Otherwise a real quadrature has both Cauchy data zero on a true wall patch. Zero extension and continuation imply its vanishing in the exterior, impossible for a traveling unit plane plus a decaying term. Rotational invariance here follows by exterior uniqueness. The relation \(Z_{ab}=0\) at either real root gives \(\dot p=p_2\dot B,\ \dot r_*=r_2\dot C\). Thus (6) follows by taking the intersection of two open dense conditions, using the derivative of the projective ratio wherever the pressure is nonzero.

Set \(u=\dot B,\ v=\dot C\). All four given coordinate speeds are nonzero. Differentiating the profiles with (2) and the real zero traces gives
\[
 \begin{split}
 \dot Y(b)&=-u p+\dot A\int_B^b V(A+\beta)Y(\beta)\,d\beta ,\\
 \dot X(a)&=-v r_*+\dot D\int_C^a V(\alpha+D)X(\alpha)\,d\alpha .      \tag{7}
 \end{split}
\]
We describe precisely a state containing these profiles on which all the equations can be used without evaluating an unknown function at a variable point outside its domain.

Use fixed thin simply connected tubes on the respective exterior sides of the paths with smooth boundaries containing short arcs of the true coordinate boundaries at the ends. Shrink to keep the poles uniformly away. The profiles live in the complex Banach spaces of holomorphic functions inside these tubes, \(C^6\) on their closures with the usual norm. The integrals in (7) are bounded primitives obtained by integration from a fixed interior point and subtraction of the evaluations at the lower endpoints. Bounded path lengths control the values, and differentiation controls the derivatives. Evaluations at \(B,C\) through order three are holomorphic functions of the state and holomorphic in lower-side time, \(C^1\) to the real interval, including in operator norm for the linear evaluations. For instance the next two derivatives are bounded in the chosen norm and paths joining nearby points in a smooth boundary chart have length bounded by a constant times their distance. On the lower side \(B,C\) enter the interiors of the tubes. All state formulas below use only these evaluations or fixed ones and ordinary evaluation of holomorphic functions in full disks.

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
All three vector fields are holomorphic in the state near the observed point with holomorphic lower-side time dependence, \(C^1\) up to the interval.

We record a consequence of the two frozen motions at any observed time. If \(A,D\) are varied to \(\alpha,\beta\) by \(P,Q\) at that time with no \(H\) contribution, the resulting \(J\) is a holomorphic function \(Z^*(\alpha,\beta)\) near \((A,D)\) satisfying (2). Its partial derivatives are the transported \(L,M\). On the line \(\beta=D\) it is exactly (3) with initial profile \(Y\), from \(B\) to \(D\), and similarly on \(\alpha=A\) with \(X\) from \(C\) to \(A\).

Here is a verification. At fixed time the profile evolves under \(P\) by (3) with its own real starting endpoint held fixed. In (8) append to the old \(f\)-path a path from \(A\) to \(\alpha\) carrying this evolved profile evaluated at \(b_*\). Likewise append to the \(g\)-path the \(Q\)-evolution at \(a_*\) less the fixed corner constant. Values agree at both joins. Integrating the state equations gives exactly the two resulting integrals. The iterated representation on the concatenated paths gives (2) on the new product, by differentiation in the new endpoints of the double primitive equation. When only the first path is lengthened, keep the other endpoint variable in its old cap with paths from \(b_*\). Along the join \(\alpha=A\) the new solution equals the old profile \(Y\), and along \(b=b_*\) it equals the new input from (3). The evolution (3) itself solves (2) and has exactly these traces. Uniqueness by the same double iteration on the new first path and the old second cap gives equality up to \(b=D\). The other assertion follows by interchanging paths. Thus \(Z^*\) describes the frozen evolution, with no supposition of analytic continuation of the observed solution through a true wall.

### 3. A free direction if no analytic subarc exists

Call a scalar identity any function \(G(t,s)\) holomorphic in state and holomorphic on the lower side in time, \(C^1\) up to the interval, vanishing along the observed real-time states. Work locally and allow further shrinking. We use this class with locally uniform bounds and continuity for the function and its first time derivative in a state neighborhood, so that state derivatives have the same regularity on smaller neighborhoods by Cauchy's formula. Components of \(J=0\) are examples. The rows
\[
                            (P G,Q G)                                  \tag{11}
\]
of all identities have rank at most one at any observed point. Otherwise differentiate two such identities on the interval. The system
\[
          (P G)\dot A+(Q G)\dot D=-G_t-HG
\]
solves for the two coordinate velocities by a nonvanishing determinant in a neighborhood. Inserting these formulas into (9) gives a Banach ordinary differential equation holomorphic in state, continuous up to the lower time boundary and holomorphic inside. It has a solution on a small closed lower half-disk with initial state at its real center, holomorphic inside. Indeed the right side is uniformly bounded and Lipschitz on a smaller state ball by the state Cauchy estimates. Integrate from the center by Picard iteration, using paths in the closed half-disk, for instance straight segments. Each iterate has a holomorphic primitive inside with continuous boundary values by approximation from inside, and the short radius gives contraction. Ordinary uniqueness on the real interval identifies the trace with the observed state. Gluing \(A,D\) to their upper-side functions gives holomorphic extension by Morera's theorem, contrary to the choice of interval.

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
The vectors are nonzero since the two arguments are nonzero real numbers. These formulas follow from differentiating the profile integral at the fixed real endpoint and using its zero trace. In particular a component gives a nonzero row.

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
All coefficient derivatives used here are lower-side holomorphic and smooth to the interval. Apply the same frozen directional derivative at the observed states to this identity and use (13) once more. It gives \(K_0(x)=K_0(y)\), where
\[
 K_0(z)=\frac{(V'/V)'(z)}{V(z)}
           =-8\,\frac{3k^2 z^2+1}{(k^2 z^2+1)^3}.
\]
On the nonzero real line this is strictly increasing as a function of \(z^2\), with nonzero derivative in \(z\). Thus \(y=\sigma x\) on a smaller interval for a fixed \(\sigma=\pm1\). Apply the row rule to \(y-\sigma x=0\), so \(\dot D=\sigma\dot A\). Equivalently,
\[
                 D=\sigma A+i\eta,\qquad C=\sigma B-i\eta            \tag{14}
\]
for real constant \(\eta\), where \(y=\sigma x\) gives the pure imaginary offset.

On the two real wall arcs this identifies signed positions by
\[
                (r,z)\longmapsto(\sigma r,-\sigma z-\eta).
\]
The correspondence carries the local fluid sides to one another. Indeed the upper-side functions in (14) agree also inside by reflection of their zero difference, with the upper sides going into \(E,\bar E\). For real meridian points use conjugation on the second image to return to \(E\). On revolution the spatial isometry may keep the actual transverse Cartesian coordinates fixed, since the total is invariant under signed-radius reversal. In complex coordinates the pulled-back second physical pair, with the chosen square root factor, has derivative in the first point's \(b\) variable equal to \(\sigma r_*\) at the real corner. The first has derivative \(p\). These sum to zero by \(T_0=0\) and \(v=\sigma u\). Both values are zero and both tangential derivatives vanish. Thus their normal derivatives sum to zero as well since \(\partial_b\) has a nonzero normal coefficient at a real curve. The ratio of the two meridian square roots on the real arcs is constant after shrinking, since their squared ratio is \(\sigma\). Consequently the original physical total and its isometric pullback agree up to a nonzero constant by boundary Cauchy uniqueness on a common same-sided wall patch.

Appendix B proves that such agreement propagates to equality of the two complete walls and bounded solids in the aligned coordinates. The two fields agree up to the same constant on the whole exterior by connectedness. If \(\sigma=1\), the axial direction in the pulled-back incident wave is reversed, so this is impossible by the two incident asymptotics at infinity. If \(\sigma=-1\), equality of the bounded solids forces the translation \(\eta\) to vanish, contradicting \(A+D\ne0\). This excludes the last case and proves the conclusion.

### Appendix A. Extension on the product of meridian exteriors

Here is the needed continuation argument from R1860, with the core equal to the indicated solid. Use \(\alpha,\beta\) for the two coordinates and \(A,B\) for kernel factors only within this appendix.

Use \(C\) for the given solid. Its signed section with its boundary is a smooth closed Jordan disk. In fact the quotient wall by rotations is a connected compact one-manifold, with boundary at the poles by the invariant horizontal tangent plane and smooth local graph there. Since the material meets the axis there are poles and the quotient is an interval. Its positive arc and its signed reflection give the smooth Jordan curve. In particular \(-\bar K=K\). Set \(R=\max_K|\Re\alpha|\).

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

### Appendix B. Propagation on the real wall

Suppose after a Euclidean isometry two actual total fields agree up to a constant nonzero multiplier near a common same-sided open patch of their true walls. The two incident directions may differ. Multiply the second field by that constant. Write \(E\) in this appendix for the component of the common fluid containing a small fluid half-chart at the patch. The agreement extends throughout \(E\). The common same-sided patches adjacent to \(E\) form a relatively open set in both walls. At any limit point the two normals still agree. In a small cylinder the walls are graphs \(z=f(s),z=g(s)\) tangent at the origin with common upper side. The open set above their maximum up to the top is connected and meets \(E\), hence belongs to \(E\). If the graphs differ arbitrarily near zero, for instance on an open set \(g>f\) accumulating there, the field on the \(f\) side also vanishes on that higher graph there. Use a nontrivial real quadrature \(u\) of this field and a smooth extension across its own graph. Then the smooth function
\[
                 \int_0^1 u_z(s,f(s)+t(g(s)-f(s)))\,dt
\]
is zero on that accumulating open set and flat at the origin. By the finite-order lemma below, \(u\) has a first nonzero homogeneous Taylor term \(P_m\) there. This is harmonic by its equation and zero on the tangent plane. The displayed expression has term of degree \(m-1\) equal to \(\partial_zP_m(s,0)\), since the graphs start at order two. Thus \(P_m\) has zero Cauchy data on a plane and vanishes identically, a contradiction. The other inequality is excluded in the same way. The graphs therefore agree in a neighborhood with the indicated common fluid side. The open set of patches is also closed in both walls. Connected complete walls then agree, giving equality of the bounded solids in those coordinates. This local form of exposed contact propagation uses the finite-order argument of R17, reproduced below.

#### finite boundary vanishing order, with a direct proof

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
